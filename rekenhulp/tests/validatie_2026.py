#!/usr/bin/env python3
"""Validatie: bootst de rekenhulp het huidige stelsel (2026) goed na?

Vergelijkt de uitkomst van rekenhulp.py met gepubliceerde bedragen. Tolerantie: 1% of 100 euro per jaar,
wat het grootst is. Schrijft de tabel voor VALIDATIE.md met --markdown.

  python3 rekenhulp/tests/validatie_2026.py
  python3 rekenhulp/tests/validatie_2026.py --markdown

Bronnen staan bij elke referentie en in rekenhulp/VALIDATIE.md.
"""
import importlib.util
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("r", os.path.join(HIER, "..", "rekenhulp.py"))
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
P, H = r.Persoon, r.Huishouden

KASSA = "Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst"
KVK = "KVK, belastingtarieven 2026"

# Zorgtoeslag per maand bij een toetsingsinkomen, zoals gepubliceerd (afgerond op hele euro's).
ZT_ALLEEN = {29_500: 129, 30_000: 126, 31_000: 114, 32_000: 103, 33_000: 91, 34_000: 80, 35_000: 69,
             36_000: 57, 37_000: 46, 38_000: 34, 39_000: 23, 40_000: 11, 41_000: 0}
ZT_PARTNERS = {29_500: 246, 30_000: 243, 32_000: 221, 35_000: 186, 38_000: 152, 40_000: 129,
               42_000: 106, 45_000: 72, 48_000: 37, 50_000: 15, 51_000: 3, 51_500: 0}


def zorgtoeslag(h):
    return r.nu_huishouden(h)["zorgtoeslag"]


def referenties():
    """(omschrijving, bron, verwacht per jaar, model per jaar)."""
    uit = []
    # Zorgtoeslag: toetsingsinkomen = loon (geen aftrekposten), alleen en met toeslagpartner.
    for ink, mnd in ZT_ALLEEN.items():
        uit.append(("Zorgtoeslag, alleenstaand, " + f"{ink:,}".replace(",", "."), KASSA, mnd * 12,
                    zorgtoeslag(H("", [P(loon=ink)]))))
    for ink, mnd in ZT_PARTNERS.items():
        uit.append(("Zorgtoeslag, met partner, " + f"{ink:,}".replace(",", ".") + " samen", KASSA, mnd * 12,
                    zorgtoeslag(H("", [P(loon=ink), P()]))))
    # Heffingskortingen 2026 uit een tweede bron dan de parameters (Belastingdienst).
    uit.append(("Arbeidskorting maximum, bij 45.592", KVK, 5_685, r.arbeidskorting(45_592, False)))
    uit.append(("Arbeidskorting nul, bij 132.920", KVK, 0, r.arbeidskorting(132_920, False)))
    uit.append(("Arbeidskorting afbouw per 1.000 euro boven 45.592", KVK, 65.1,
                r.arbeidskorting(45_592, False) - r.arbeidskorting(46_592, False)))
    ahk = lambda x: max(0, r.NU["ahk_max"] - r.NU["ahk_afbouw"] * max(0, x - r.NU["ahk_afbouw_vanaf"]))
    uit.append(("Algemene heffingskorting maximum", KVK, 3_115, ahk(20_000)))
    uit.append(("Algemene heffingskorting nul, bij 78.426", KVK, 0, round(ahk(78_426))))
    uit.append(("Box 1, belasting over 78.426 euro voor kortingen (controle op de tarieven)", KVK,
                38_883 * 0.3575 + (78_426 - 38_883) * 0.3756, r.box1_belasting(78_426, False)))
    return uit


def binnen(verwacht, model):
    return abs(model - verwacht) <= max(100, 0.01 * abs(verwacht))


def main():
    md = "--markdown" in sys.argv
    rijen = referenties()
    fout = 0
    if md:
        print("| Referentie | Bron | Verwacht per jaar | Model | Verschil | Binnen tolerantie |")
        print("| --- | --- | --- | --- | --- | --- |")
    for naam, bron, v, m in rijen:
        ok = binnen(v, m)
        fout += not ok
        f = lambda x: f"{x:,.0f}".replace(",", ".")
        if md:
            print(f"| {naam} | {bron} | {f(v)} | {f(m)} | {f(m - v)} | {'ja' if ok else 'nee'} |")
        else:
            print(f"{'OK ' if ok else 'NEE'} {naam:55} verwacht {f(v):>7} model {f(m):>7}")
    print(f"\n{len(rijen) - fout} van {len(rijen)} binnen tolerantie (1% of 100 euro per jaar).")
    sys.exit(1 if fout else 0)


if __name__ == "__main__":
    main()
