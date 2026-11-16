#!/usr/bin/env python3
"""Wat levert één extra werkdag per week netto op, nu en in het GLP-stelsel?

Inclusief kinderopvang, belasting, kortingen en toeslagen. Nu: kinderopvangtoeslag 2026. GLP: de opvang
wordt rechtstreeks betaald, 96% van de maximumuurprijs voor alle werkende ouders (het plan van het kabinet
voor 2029, dat wij steunen, punt 2). GLP na acht jaar, zonder overgangsgarantie.

  python3 extra_dag.py             # tabel
  python3 extra_dag.py --markdown  # tabel voor README en de site

Bronnen: maximumuurprijs dagopvang 2026 11,23 euro en de kinderopvangtoeslagtabel 2026,
https://www.rijksoverheid.nl/onderwerpen/kinderopvangtoeslag/bedragen-kinderopvangtoeslag-2026
"""
import importlib.util
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("r", os.path.join(HIER, "rekenhulp.py"))
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
P, H = r.Persoon, r.Huishouden

MAX_UURPRIJS = 11.23      # dagopvang 2026, Rijksoverheid
UURPRIJS = 11.23          # aanname: de opvang rekent de maximumuurprijs; wat erboven zit, betaal je in beide stelsels zelf
UREN_PER_DAG = 11         # aanname: een hele opvangdag
WEKEN = 52                # dagopvang is het hele jaar open
GLP_PCT = 0.96            # directe financiering, 96% van de maximumuurprijs

# Kinderopvangtoeslagtabel 2026: (toetsingsinkomen tot en met, eerste kind, volgend kind).
KOT = [(56_412, .960, .960), (58_184, .955, .956), (59_957, .948, .956), (61_895, .939, .956),
       (65_695, .924, .956), (69_492, .916, .952), (73_292, .905, .946), (77_094, .882, .942),
       (80_891, .859, .939), (84_693, .837, .932), (88_491, .812, .927), (92_291, .789, .922),
       (96_091, .767, .915), (99_889, .743, .909), (103_694, .721, .905), (107_492, .696, .902),
       (111_290, .673, .895), (115_090, .651, .891), (118_963, .627, .886), (122_857, .606, .879),
       (126_747, .585, .874), (130_638, .564, .870), (134_527, .542, .867), (138_420, .523, .860),
       (142_312, .504, .854), (146_205, .485, .850), (150_092, .465, .844), (153_982, .445, .840),
       (157_877, .425, .833), (161_766, .405, .827), (165_657, .385, .817), (1e12, .365, .682)]


def kot_pct(toets, eerste):
    for grens, a, b in KOT:
        if toets <= grens:
            return a if eerste else b


def opvang_netto(dagen, kinderen, toets, glp):
    """Wat de ouders zelf betalen voor de opvang per jaar."""
    if not kinderen or dagen == 0:
        return 0.0
    uren = dagen * UREN_PER_DAG * WEKEN
    zelf = 0.0
    for i, _ in enumerate(kinderen):
        kosten = uren * UURPRIJS
        pct = GLP_PCT if glp else kot_pct(toets, i == 0)
        zelf += kosten - pct * min(UURPRIJS, MAX_UURPRIJS) * uren
    return zelf


def uitkomst(maak, dagen_voor, dagen_na, kinderen):
    rij = {}
    for stelsel in ("nu", "glp"):
        res = []
        for d in (dagen_voor, dagen_na):
            h = maak(d)
            netto = (r.nu_huishouden(h) if stelsel == "nu"
                     else r.glp_huishouden(h, dict(r.GLP_OVERGANG, garantie=False)))
            netto_ink = netto["netto"] - netto.get("kindtegoed", 0)
            toets = sum(p.loon + p.winst + p.pensioen + p.aow for p in h.personen)
            res.append((netto_ink, opvang_netto(d, kinderen, toets, stelsel == "glp"), netto, h))
        (n0, o0, x0, h0), (n1, o1, x1, h1) = res
        bruto = sum(p.loon + p.winst for p in h1.personen) - sum(p.loon + p.winst for p in h0.personen)
        rij[stelsel] = dict(bruto=bruto, opvang=o1 - o0, belasting=x1["belasting"] - x0["belasting"],
                            toeslagen=(x1["zorgtoeslag"] + x1["kgb"]) - (x0["zorgtoeslag"] + x0["kgb"]),
                            netto=(n1 - o1) - (n0 - o0))
    return rij


KIDS = [1, 3]
VOORBEELDEN = [
    ("Twee werkenden, kinderen van 1 en 3, laag inkomen (35.000 + partner 30.000 voltijds)", 3, 4, KIDS,
     lambda d: H("", [P(loon=35_000), P(loon=30_000 * d / 5)], kinderen=KIDS)),
    ("Twee werkenden, kinderen van 1 en 3, middeninkomen (55.000 + partner 45.000 voltijds)", 3, 4, KIDS,
     lambda d: H("", [P(loon=55_000), P(loon=45_000 * d / 5)], kinderen=KIDS)),
    ("Twee werkenden, kinderen van 1 en 3, hoger inkomen (90.000 + partner 75.000 voltijds)", 3, 4, KIDS,
     lambda d: H("", [P(loon=90_000), P(loon=75_000 * d / 5)], kinderen=KIDS)),
    ("Alleenstaande ouder, kind van 2 (35.000 voltijds)", 3, 4, [2],
     lambda d: H("", [P(loon=35_000 * d / 5)], kinderen=[2])),
    ("Zzp'er, extra klus van een dag per week (winst 45.000 bij vier dagen)", 4, 5, [],
     lambda d: H("", [P(winst=45_000 * d / 4, urencriterium=True)])),
]


def e(x):
    v = int(round(x, -1))
    return ("+" if v > 0 else "−" if v < 0 else "") + f"{abs(v):,}".replace(",", ".")


if __name__ == "__main__":
    md = "--markdown" in sys.argv
    if md:
        print("| Huishouden | Extra bruto | Extra opvang nu | Extra opvang GLP | Netto erbij nu | Netto erbij GLP | Per extra werkdag nu | Per extra werkdag GLP |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for naam, d0, d1, kids, maak in VOORBEELDEN:
        u = uitkomst(maak, d0, d1, kids)
        dagen = WEKEN * (d1 - d0)
        if md:
            print(f"| {naam} | {e(u['nu']['bruto'])} | {e(-u['nu']['opvang'])} | {e(-u['glp']['opvang'])} | "
                  f"{e(u['nu']['netto'])} | {e(u['glp']['netto'])} | {e(u['nu']['netto'] / dagen)} | {e(u['glp']['netto'] / dagen)} |")
        else:
            print(f"\n{naam}")
            for s in ("nu", "glp"):
                x = u[s]
                print(f"  {s.upper():4} bruto {e(x['bruto'])}, opvang {e(-x['opvang'])}, belasting {e(-x['belasting'])},"
                      f" toeslagen {e(x['toeslagen'])}, netto {e(x['netto'])} per jaar, {e(x['netto'] / dagen)} per extra werkdag")
    prijs = f"{UURPRIJS:.2f}".replace(".", ",")
    print(f"\nPer jaar, in euro's. Opvang {UREN_PER_DAG} uur per dag, {WEKEN} weken, uurprijs {prijs} euro "
          "(maximumuurprijs 2026). GLP na acht jaar, zonder overgangsgarantie. Statisch en indicatief.")
