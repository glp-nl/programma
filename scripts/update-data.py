#!/usr/bin/env python3
"""Haalt de open datasets op die de rekensom gebruikt en maakt er een overzicht van.

Bij een nieuwe Miljoenennota: pas JAAR en de bestandsnamen in BRONNEN aan, draai

  python3 scripts/update-data.py            # downloaden en overzicht maken
  python3 scripts/update-data.py --offline  # alleen overzicht uit de bestanden in data/

en vergelijk data/overzicht.md met de rekensom in punt 6. Alleen Python 3, geen extra pakketten.
Bronnen, datum en gebruik staan in data/README.md.
"""
import argparse
import csv
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "rijksfinancien"
BASIS = "https://www.rijksfinancien.nl/sites/default/files/bestanden/open_data/"
JAAR = 2027
BRONNEN = {
    "begroting": f"Budgettaire_Tabellen_{JAAR}_OW_incl.csv",
    "fiscaal": f"MJN-{JAAR}_Bijlagen_4_Fiscale_Regelingen.xlsx",
    "klimaat": "Tabellen_MJN_2026_12_INTEGRAAL_OVERZICHT_KLIMAAT.xlsx",
}

# Fiscale regelingen die de rekensom (punt 6) of het programma gebruikt, zoals ze in tabel 4.3.2 heten.
REGELINGEN = [
    "Hypotheekrenteaftrek",
    "Eigenwoningforfait",
    "Aftrek wegens geen of geringe eigenwoningschuld",
    "Aftrek financieringskosten eigen woning",
    "Innovatiebox",
    "Afdrachtvermindering speur- en ontwikkelingswerk WBSO",
    "Laag vpb-tarief",
    "Mkb-winstvrijstelling",
    "Zelfstandigenaftrek",
    "Herinvesteringsreserve",
    "Landbouwvrijstelling in de winstsfeer",
    "Schenk- en erfbelasting Bedrijfsopvolgingsfaciliteit",
    "MRB Verlaagd tarief bestelauto ondernemers",
    "MRB Kwarttarief en halftarief",
    "OVB Vrijstelling woning starters",
    "Arbeidskorting",
    "Giftenaftrek inkomstenbelasting",
    "Btw Verlaagd tarief voedingsmiddelen en water",
    "Btw Verlaagd tarief culturele en recreatieve goederen en diensten",
    "Btw Verlaagd tarief arbeidsintensieve diensten",
    "Btw Verlaagd tarief Personenvervoer",
    "Btw Verlaagd tarief Sierteelt",
]

# Begrotingshoofdstukken en fondsen die de rekensom gebruikt (romeins cijfer of letter zoals in de budgettaire tabellen).
# Let op: fondsen krijgen geld van de ministeries; optellen over hoofdstukken telt dus dubbel.
HOOFDSTUKKEN = ["X", "K", "VIII", "XVI", "XV", "XXIII", "M", "XIII", "VI", "XII", "A", "J", "XXII", "XX", "XVII", "B"]

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def download():
    DATA.mkdir(parents=True, exist_ok=True)
    for naam in BRONNEN.values():
        doel = DATA / naam
        try:
            with urllib.request.urlopen(BASIS + naam, timeout=60) as r:
                doel.write_bytes(r.read())
            print(f"opgehaald: {naam}")
        except Exception as e:
            print(f"niet opgehaald: {naam} ({e}); bestaande versie gebruikt", file=sys.stderr)


def xlsx(pad):
    """Lees alle bladen van een xlsx-bestand met alleen de standaardbibliotheek."""
    z = zipfile.ZipFile(pad)
    gedeeld = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            gedeeld.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
    namen = [s.get("name") for s in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", NS)]
    bladen = sorted((n for n in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n)),
                    key=lambda n: int(re.findall(r"\d+", n)[0]))
    uit = {}
    for naam, blad in zip(namen, bladen):
        rijen = []
        for r in ET.fromstring(z.read(blad)).iter(f"{{{NS['m']}}}row"):
            rij = []
            for c in r.findall("m:c", NS):
                v = c.find("m:v", NS)
                if v is None:
                    i = c.find("m:is", NS)
                    rij.append("".join(x.text or "" for x in i.iter(f"{{{NS['m']}}}t")) if i is not None else "")
                else:
                    rij.append(gedeeld[int(v.text)] if c.get("t") == "s" else v.text)
            rijen.append(rij)
        uit[naam] = rijen
    return uit


def getal(x):
    x = (x or "").strip().replace(".", "").replace(",", ".")
    try:
        return float(x)
    except ValueError:
        return None


def mld(x):
    return f"{x:.1f}".replace(".", ",")


def fiscaal():
    bladen = xlsx(DATA / BRONNEN["fiscaal"])
    blad = next(v for k, v in bladen.items() if k.startswith("Tabel 4.3.2"))
    kop = blad[0]
    gevonden = {r[0].strip(): r for r in blad[1:] if r and r[0].strip() in REGELINGEN}
    regels = ["| Regeling | " + " | ".join(kop[1:7]) + " |", "| --- |" + " --- |" * 6]
    for naam in REGELINGEN:
        r = gevonden.get(naam)
        if r is None:
            regels.append(f"| {naam} | niet gevonden in tabel 4.3.2 |" + " |" * 5)
            continue
        regels.append(f"| {naam} | " + " | ".join(
            mld(getal(x) / 1000) if getal(x) is not None else "-" for x in r[1:7]) + " |")
    return regels


def begroting():
    kolommen = ["OWBMin2", "OWBMin1", "StandOWB", "OWBPlus1", "OWBPlus2", "OWBPlus3", "OWBPlus4"]
    jaren = [JAAR - 2 + i for i in range(len(kolommen))]
    som = defaultdict(lambda: [0.0] * len(kolommen))
    namen = {}
    with open(DATA / BRONNEN["begroting"], encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f, delimiter=";"):
            # Alleen uitgaven op artikelniveau (IBOS-nummer jaar.hoofdstuk.artikel), anders tellen we dubbel.
            if r["VUO"] != "U" or r["IBOSnummer"].count(".") != 2:
                continue
            h = r["Hoofdstuknummer"]
            namen[h] = r["Hoofdstuknaam"]
            for i, k in enumerate(kolommen):
                som[h][i] += (getal(r[k]) or 0) / 1e6   # bedragen in duizenden euro's
    regels = ["| Hoofdstuk | " + " | ".join(str(j) for j in jaren) + " |", "| --- |" + " --- |" * len(jaren)]
    for h in HOOFDSTUKKEN:
        if h in som:
            regels.append(f"| {h} {namen[h]} | " + " | ".join(mld(x) for x in som[h]) + " |")
    return regels


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args()
    if not a.offline:
        download()
    uit = [
        "# Overzicht open data voor de rekensom",
        "",
        f"Gemaakt met `python3 scripts/update-data.py`. Bron en datum per bestand: [data/README.md](README.md). "
        "Bedragen in miljard euro.",
        "",
        f"## Fiscale regelingen (Miljoenennota {JAAR}, bijlage 4, tabel 4.3.2)",
        "",
        *fiscaal(),
        "",
        f"## Uitgaven per begrotingshoofdstuk (budgettaire tabellen ontwerpbegroting {JAAR}, inclusief premies)",
        "",
        "Som van de uitgaven op artikelniveau. Eerste kolommen zijn realisatie en vastgestelde begroting, "
        "daarna de meerjarenraming.",
        "",
        *begroting(),
        "",
    ]
    (ROOT / "data" / "overzicht.md").write_text("\n".join(uit), encoding="utf-8")
    print("geschreven: data/overzicht.md")


if __name__ == "__main__":
    main()
