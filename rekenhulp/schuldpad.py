#!/usr/bin/env python3
"""Schuldpad GLP: hoe loopt de staatsschuld als het tekort het pad uit punt 6 volgt?

Haalt de schuld en het tekort van het laatste jaar op bij het CBS (tabel 85968NED, OData-API).
Zonder internet gebruikt het de waarden in VASTE_START. Alle aannames staan hieronder, met bron.

Rekenregel: schuld volgend jaar = schuld dit jaar / (1 + groei in euro's) + tekort volgend jaar.
Startpunt en groei tot 2031 komen uit de Miljoenennota 2027 (tabel 2).
Het tekortpad is het totale tekort, inclusief rente. Een hogere rente verandert dus niet het
schuldpad, maar wel hoeveel er bezuinigd moet worden om dat pad te halen. Dat staat apart.

Gebruik:
  python3 schuldpad.py             # drie scenario's
  python3 schuldpad.py --markdown  # als tabel
  python3 schuldpad.py --offline   # zonder CBS-API
"""
import argparse
import json
import urllib.request

# ---------------------------------------------------------------------------
# Aannames (bron in README.md)
# ---------------------------------------------------------------------------
CBS_URL = ("https://opendata.cbs.nl/ODataApi/OData/85968NED/TypedDataSet?"
           "$select=Perioden,OverheidsschuldEMU_4,OverheidsschuldEMU_15,Overheidssaldo_14")
VASTE_START = dict(jaar=2025, schuld_pct=44.7, schuld_mln=523_720, saldo_pct=-1.6)  # CBS, 2025

# Miljoenennota 2027, tabel 2 (budgettaire kerngegevens): EMU-saldo in % bbp en bbp in miljard euro.
# https://www.rijksfinancien.nl/miljoenennota/2027
MN2027 = {
    2026: (-2.3, 1224), 2027: (-2.9, 1278), 2028: (-2.5, 1332),
    2029: (-2.5, 1382), 2030: (-2.2, 1433), 2031: (-2.3, 1480),
}
MN2027_SCHULD = {2026: 45.6, 2027: 46.9, 2028: 47.4, 2029: 48.3, 2030: 48.9, 2031: 49.6}

GROEI_REEEL = 1.1        # % per jaar na 2031, ministerie van Financien, 2025-2035
INFLATIE = 2.3           # % per jaar na 2031, idem
START_PLAN = 2028        # eerste jaar van ons pad; 2026 en 2027 volgen de raming
JAREN_PAD = 8            # het tekort daalt in acht jaar (2028 tot en met 2035) naar het eindpunt
NA_PAD = 1.0             # daarna structureel tekort hooguit 1% (punt 6)
GRENS = 50.0             # schuld nooit boven 50% bbp (punt 6)

RENTE_NU = 2.0           # gemiddelde rente op de staatsschuld, % (aanname, na te lopen)
RENTE_NIEUW = 3.0        # rente op nieuwe leningen, % (aanname, ongeveer de tienjaarsrente)
HERFINANCIERING = 0.10   # deel van de schuld dat elk jaar opnieuw wordt geleend (aanname)

# Rekensom punt 6, miljard euro per jaar na acht jaar: opgave en wat het pakket dekt (laag, midden, hoog).
OPGAVE = {"Gunstig": 29.0, "Midden": 30.0, "Tegenvallend": 31.0}
GEDEKT = {"Gunstig": 47.0, "Midden": 31.05, "Tegenvallend": 15.1}
PROCENT_BBP = MN2027[START_PLAN][1] / 100   # 1% bbp in miljard, in het startjaar (13,3)

# Tekort na acht jaar = 1% plus wat nog open is, omgerekend naar % bbp.
SCENARIO = {k: round(NA_PAD + (OPGAVE[k] - GEDEKT[k]) / PROCENT_BBP, 1) for k in OPGAVE}


def start(offline):
    if offline:
        return VASTE_START
    try:
        with urllib.request.urlopen(CBS_URL, timeout=15) as r:
            rijen = json.load(r)["value"]
        jaren = [x for x in rijen if x["Perioden"].endswith("JJ00") and x["OverheidsschuldEMU_15"] is not None]
        x = max(jaren, key=lambda x: x["Perioden"])
        return dict(jaar=int(x["Perioden"][:4]), schuld_pct=x["OverheidsschuldEMU_15"],
                    schuld_mln=x["OverheidsschuldEMU_4"], saldo_pct=x["Overheidssaldo_14"])
    except Exception as e:  # geen internet of de API is veranderd
        print(f"CBS-API niet bereikbaar ({e}); vaste startwaarden gebruikt.")
        return VASTE_START


def groei_nominaal(jaar):
    """Groei van het bbp in euro's: uit de Miljoenennota tot en met 2031, daarna de aanname."""
    if jaar in MN2027 and jaar - 1 in MN2027:
        return (MN2027[jaar][1] / MN2027[jaar - 1][1] - 1) * 100
    return ((1 + GROEI_REEEL / 100) * (1 + INFLATIE / 100) - 1) * 100


def pad(s, eind, jaren=15, groei_min=0.0, extra_rente=0.0):
    """Schuld, rente en bbp per jaar. Tot START_PLAN de raming, daarna lineair van het geraamde
    tekort in START_PLAN naar eind in JAREN_PAD jaar, daarna hooguit NA_PAD."""
    bbp = s["schuld_mln"] / s["schuld_pct"] * 100 / 1000      # miljard euro
    schuld = s["schuld_pct"]
    rente = RENTE_NU
    tekort_start = -MN2027[START_PLAN][0]
    rijen = []
    for jaar in range(s["jaar"] + 1, s["jaar"] + 1 + jaren):
        t = jaar - START_PLAN
        if jaar < START_PLAN:
            tekort = -MN2027[jaar][0]
        elif t < JAREN_PAD:
            tekort = tekort_start + (eind - tekort_start) * t / (JAREN_PAD - 1)
        else:
            tekort = eind if eind > NA_PAD else NA_PAD
        g = groei_nominaal(jaar) - (groei_min if jaar >= START_PLAN else 0)
        bbp *= 1 + g / 100
        rente += HERFINANCIERING * (RENTE_NIEUW + extra_rente - rente)
        rentelast = schuld * rente / 100                    # % bbp, op de schuld van vorig jaar
        schuld = schuld / (1 + g / 100) + tekort
        rijen.append(dict(jaar=jaar, tekort=tekort, schuld=schuld, rente_pct=rentelast,
                          rente_mld=rentelast / 100 * bbp))
    return rijen


def fmt(x, d=1):
    return f"{x:.{d}f}".replace(".", ",")


def toon(s, markdown):
    print(f"Start: {s['jaar']}, schuld {fmt(s['schuld_pct'])}% bbp. Groei in euro's tot 2031 uit de Miljoenennota 2027,"
          f" daarna {fmt(groei_nominaal(2040))}% per jaar.")
    print("Zonder nieuw beleid (Miljoenennota 2027): schuld "
          + ", ".join(f"{j} {fmt(v)}%" for j, v in MN2027_SCHULD.items()) + ".\n")
    for naam, eind in SCENARIO.items():
        r = pad(s, eind)
        hoog = max(r, key=lambda x: x["schuld"])
        boven = next((x["jaar"] for x in r if x["schuld"] > GRENS), None)
        if markdown:
            print(f"**{naam}** (tekort in {START_PLAN + JAREN_PAD - 1} {fmt(eind)}%)\n")
            print("| Jaar | " + " | ".join(str(x["jaar"]) for x in r) + " |")
            print("| --- |" + " --- |" * len(r))
            print("| Tekort | " + " | ".join(fmt(x["tekort"]) + "%" for x in r) + " |")
            print("| Schuld | " + " | ".join(fmt(x["schuld"]) + "%" for x in r) + " |")
            print("| Rente | " + " | ".join(fmt(x["rente_mld"], 0) for x in r) + " |\n")
        else:
            print(f"{naam:13} tekort {START_PLAN + JAREN_PAD - 1}: {fmt(eind)}%")
            print("  " + " ".join(f"{x['jaar']}:{x['schuld']:4.1f}" for x in r))
        print(f"  hoogste schuld {fmt(hoog['schuld'])}% in {hoog['jaar']}"
              + (f"; boven {GRENS:.0f}% vanaf {boven}" if boven else f"; blijft onder {GRENS:.0f}%") + "\n")

    # Gevoeligheid voor het middenscenario
    m = SCENARIO["Midden"]
    basis = pad(s, m)
    laag = pad(s, m, groei_min=1.0)
    duur = pad(s, m, extra_rente=1.0)
    j8 = next(i for i, x in enumerate(basis) if x["jaar"] == START_PLAN + JAREN_PAD - 1)
    print(f"Gevoeligheid, middenscenario, {START_PLAN + JAREN_PAD - 1}:")
    print(f"  groei 1 procentpunt lager: schuld {fmt(laag[j8]['schuld'])}% in plaats van {fmt(basis[j8]['schuld'])}%,"
          f" hoogste {fmt(max(x['schuld'] for x in laag))}%")
    print(f"  rente op nieuwe leningen 1 procentpunt hoger: rentelasten {fmt(duur[j8]['rente_mld'])} in plaats van"
          f" {fmt(basis[j8]['rente_mld'])} miljard; het verschil moet extra worden bezuinigd om het pad te halen")
    print("\nEenvoudig model, geen doorrekening. Eenmalige uitgaven en schommelingen in de economie zitten er niet in.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args()
    toon(start(a.offline), a.markdown)
