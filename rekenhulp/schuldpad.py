#!/usr/bin/env python3
"""Schuldpad GLP: hoe loopt de staatsschuld als het tekort het pad uit punt 6 volgt?

Haalt de schuld en het tekort van het laatste jaar op bij het CBS (tabel 85968NED, OData-API).
Zonder internet gebruikt het de waarden in VASTE_START. Alle aannames staan hieronder, met bron.

Rekenregel: schuld volgend jaar = schuld dit jaar / (1 + groei in euro's) + tekort volgend jaar.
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

GROEI_REEEL = 1.1        # % per jaar, ministerie van Financiën, 2025-2035
INFLATIE = 2.3           # % per jaar, idem
TEKORT_JAAR1 = 2.9       # % bbp, raming tekort 2026 (punt 6)
JAREN_PAD = 8            # het tekort daalt in acht jaar naar het eindpunt van het scenario
NA_PAD = 1.0             # daarna structureel tekort hooguit 1% (punt 6)
GRENS = 50.0             # schuld nooit boven 50% bbp (punt 6)

RENTE_NU = 2.0           # gemiddelde rente op de staatsschuld, % (aanname, na te lopen)
RENTE_NIEUW = 3.0        # rente op nieuwe leningen, % (aanname, ongeveer de tienjaarsrente)
HERFINANCIERING = 0.10   # deel van de schuld dat elk jaar opnieuw wordt geleend (aanname)

SCENARIO = {             # tekort na acht jaar, % bbp (punt 6)
    "Gunstig": 0.8,
    "Midden": 1.4,
    "Tegenvallend": 3.0,
}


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


def pad(s, eind, groei_nom, jaren=12, extra_rente=0.0):
    """Schuld, rente en bbp per jaar. Tekort daalt lineair van TEKORT_JAAR1 naar eind in JAREN_PAD jaar."""
    bbp = s["schuld_mln"] / s["schuld_pct"] * 100 / 1000      # miljard euro
    schuld = s["schuld_pct"]
    rente = RENTE_NU
    rijen = []
    for t in range(1, jaren + 1):
        if t <= JAREN_PAD:
            tekort = TEKORT_JAAR1 + (eind - TEKORT_JAAR1) * (t - 1) / (JAREN_PAD - 1)
        else:
            tekort = eind if eind > NA_PAD else NA_PAD
        bbp *= 1 + groei_nom / 100
        rente += HERFINANCIERING * (RENTE_NIEUW + extra_rente - rente)
        rentelast = schuld * rente / 100                    # % bbp, op de schuld van vorig jaar
        schuld = schuld / (1 + groei_nom / 100) + tekort
        rijen.append(dict(jaar=s["jaar"] + t, tekort=tekort, schuld=schuld, rente_pct=rentelast,
                          rente_mld=rentelast / 100 * bbp))
    return rijen


def fmt(x, d=1):
    return f"{x:.{d}f}".replace(".", ",")


def toon(s, markdown):
    groei = (1 + GROEI_REEEL / 100) * (1 + INFLATIE / 100) * 100 - 100
    print(f"Start: {s['jaar']}, schuld {fmt(s['schuld_pct'])}% bbp. Groei in euro's {fmt(groei)}% per jaar.\n")
    for naam, eind in SCENARIO.items():
        r = pad(s, eind, groei)
        hoog = max(r, key=lambda x: x["schuld"])
        boven = next((x["jaar"] for x in r if x["schuld"] > GRENS), None)
        if markdown:
            print(f"**{naam}** (tekort na acht jaar {fmt(eind)}%)\n")
            print("| Jaar | " + " | ".join(str(x["jaar"]) for x in r) + " |")
            print("| --- |" + " --- |" * len(r))
            print("| Tekort | " + " | ".join(fmt(x["tekort"]) + "%" for x in r) + " |")
            print("| Schuld | " + " | ".join(fmt(x["schuld"]) + "%" for x in r) + " |")
            print("| Rente | " + " | ".join(fmt(x["rente_mld"], 0) for x in r) + " |\n")
        else:
            print(f"{naam:13} " + " ".join(f"{x['schuld']:5.1f}" for x in r))
        print(f"  hoogste schuld {fmt(hoog['schuld'])}% in {hoog['jaar']}"
              + (f"; boven {GRENS:.0f}% vanaf {boven}" if boven else f"; blijft onder {GRENS:.0f}%") + "\n")

    # Gevoeligheid voor het middenscenario
    m = SCENARIO["Midden"]
    basis = pad(s, m, groei)
    laag = pad(s, m, groei - 1.0)
    duur = pad(s, m, groei, extra_rente=1.0)
    j8 = JAREN_PAD - 1
    print("Gevoeligheid, middenscenario, jaar acht:")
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
