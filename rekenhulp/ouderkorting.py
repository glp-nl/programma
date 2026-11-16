#!/usr/bin/env python3
"""Ouderkorting die meegroeit met het arbeidsinkomen van de minstverdienende ouder: varianten doorgerekend.

Per variant: kosten van het stelsel (landelijk model plus zzp'ers), aandeel huishoudens dat structureel
achteruitgaat, wat een extra werkdag per week oplevert (zie extra_dag.py) en het verschil met nu voor
ouders met een klein deeltijdinkomen. GLP na acht jaar, zonder overgangsgarantie.

  python3 rekenhulp/ouderkorting.py
"""
import importlib.util
import os

HIER = os.path.dirname(os.path.abspath(__file__))


def laad(naam, bestand):
    spec = importlib.util.spec_from_file_location(naam, os.path.join(HIER, bestand))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


v = laad("varianten", "varianten.py")
r = v.r
ed = laad("extra_dag", "extra_dag.py")
ed.r = r
P, H = r.Persoon, r.Huishouden

VARIANTEN = {
    "Vast 2.500 euro (werkhypothese tot 16 november)": dict(ouderkorting=2_500, ouderkorting_pct=None),
    "A. 11,45% boven 6.239 euro, maximaal 2.500 (zoals de combinatiekorting nu)":
        dict(ouderkorting_pct=0.1145, ouderkorting_vanaf=6_239, ouderkorting=2_500),
    "B. 11,45% boven 6.239 euro, maximaal 3.000": dict(ouderkorting_pct=0.1145, ouderkorting_vanaf=6_239, ouderkorting=3_000),
    "C. 15% boven 6.239 euro, maximaal 3.500": dict(ouderkorting_pct=0.15, ouderkorting_vanaf=6_239, ouderkorting=3_500),
    "E. 25% boven 15.000 euro, maximaal 3.000 (besluit 16 november)": dict(ouderkorting_pct=0.25, ouderkorting_vanaf=15_000, ouderkorting=3_000),
    "F. 30% boven 15.000 euro, maximaal 4.000": dict(ouderkorting_pct=0.30, ouderkorting_vanaf=15_000, ouderkorting=4_000),
}

DEELTIJD = [
    ("paar 35.000 + 12.000", H("", [P(loon=35_000), P(loon=12_000)], kinderen=[1, 3])),
    ("alleenstaande ouder 14.000", H("", [P(loon=14_000)], kinderen=[2])),
    ("alleenstaande ouder 21.000", H("", [P(loon=21_000)], kinderen=[2])),
]


def e(x):
    x = int(round(x, -1))
    return ("+" if x > 0 else "−" if x < 0 else "") + f"{abs(x):,}".replace(",", ".")


def f(x):
    return f"{x:.1f}".replace(".", ",").replace("-", "−")


if __name__ == "__main__":
    basis = dict(r.GLP_OVERGANG)
    nu = [ed.uitkomst(m, a, b, k)["nu"]["netto"] / 52 for _, a, b, k, m in ed.VOORBEELDEN[:4]]
    print("| Variant | Kosten stelsel (mld) | Extra (mld) | Landelijk achteruit | Extra werkdag: laag inkomen | Alleenstaande ouder | Middeninkomen | "
          + " | ".join(f"Verschil met nu, {n}" for n, _ in DEELTIJD) + " |")
    print("| --- " * (7 + len(DEELTIJD)) + "|")
    print(f"| Nu (2026) |  |  |  | {e(nu[0])} | {e(nu[3])} | {e(nu[1])} |" + " |" * len(DEELTIJD))
    k0 = None
    try:
        for naam, w in VARIANTEN.items():
            k, af = v.landelijk(dict(r.GLP_EIND, **w))
            k0 = k if k0 is None else k0
            r.GLP_OVERGANG.clear()
            r.GLP_OVERGANG.update(dict(basis, **w))
            dag = [ed.uitkomst(m, a, b, kk)["glp"]["netto"] / 52 for _, a, b, kk, m in ed.VOORBEELDEN[:4]]
            G = dict(r.GLP_OVERGANG, garantie=False)
            deel = [r.glp_huishouden(h, G)["netto"] - r.glp_huishouden(h, G)["kindtegoed"] - r.nu_huishouden(h)["netto"]
                    for _, h in DEELTIJD]
            print(f"| {naam} | {f(k)} | {f(k - k0)} | {af:.0%} | {e(dag[0])} | {e(dag[3])} | {e(dag[1])} | "
                  + " | ".join(e(d) for d in deel) + " |")
    finally:
        r.GLP_OVERGANG.clear()
        r.GLP_OVERGANG.update(basis)
    print("\nExtra werkdag: wat één extra gewerkte dag netto oplevert, inclusief opvang (netto per jaar gedeeld door 52, zie extra_dag.py). Verschil met nu: per jaar,"
          " besteedbaar inkomen. Kosten: landelijk model plus de ondernemerskorting voor zzp'ers.")
