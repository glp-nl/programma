#!/usr/bin/env python3
"""Varianten om structurele achteruitgang weg te nemen of te beperken tot hooguit 100 euro per jaar.

Per variant: kosten (landelijk model, miljard per jaar), aandeel huishoudens dat structureel achteruitgaat
(landelijk model), de voorbeeldhuishoudens uit punt 1 die nog meer dan 100 euro achteruitgaan, en de hoogste
marginale druk tussen 20.000 en 150.000 euro. GLP eindbeeld, zonder overgangsgarantie.

  python3 varianten.py
"""
import importlib.util
import os

HIER = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("l", os.path.join(HIER, "landelijk.py"))
l = importlib.util.module_from_spec(spec)
spec.loader.exec_module(l)
r = l.r
P, H = r.Persoon, r.Huishouden

# Vergelijkt met de werkhypothese van 15 november 2026; variant e is sinds 16 november de werkhypothese.
BASIS = dict(r.GLP_EIND, werkkorting_afbouw_vanaf=35_000, ondernemerskorting=0, ouderkorting=2_500, ouderkorting_pct=None)
# Aantal ondernemers met zelfstandigenaftrek: de aftrek van 1.200 euro kost 234 miljoen in 2027
# (Miljoenennota 2027, bijlage 4), bij een gemiddeld tarief van circa 37% is dat ruwweg 530.000 mensen.
ZZP_AANTAL = 530_000

VARIANTEN = {
    "0. Werkhypothese 15 november": {},
    "a. Werkkorting bouwt minder af (5% in plaats van 7%)": dict(werkkorting_afbouw=0.05),
    "a2. Werkkorting bouwt pas af vanaf 45.000 euro": dict(werkkorting_afbouw_vanaf=45_000),
    "b. Algemene korting 250 euro hoger": dict(korting=BASIS["korting"] + 250),
    "c. Ondernemerskorting van 1.000 euro (urencriterium)": dict(ondernemerskorting=1_000),
    "c2. Mkb-winstvrijstelling volledig tot 100.000 euro winst": dict(mkb_klein_grens=100_000),
    "e. Combinatie a2 en c": dict(werkkorting_afbouw_vanaf=45_000, ondernemerskorting=1_000),
}

RASTER = {
    "Alleenstaande werknemer": lambda x: H("", [P(loon=x)]),
    "Paar, twee werkenden": lambda x: H("", [P(loon=x * 2 / 3), P(loon=x / 3)]),
    "Tweeverdieners, twee kinderen": lambda x: H("", [P(loon=x * 2 / 3), P(loon=x / 3)], kinderen=[3, 7]),
    "Eenverdiener, twee kinderen": lambda x: H("", [P(loon=x), P()], kinderen=[3, 7]),
    "Alleenstaande ouder, één kind": lambda x: H("", [P(loon=x)], kinderen=[5]),
    "Zzp'er": lambda x: H("", [P(winst=x, urencriterium=True)]),
}
INKOMENS = [15_000, 25_000, 35_000, 50_000, 75_000, 100_000]


def glp(h, G):
    return r.glp_huishouden(h, G)["netto"]


def verliezers(G):
    uit = []
    for naam, maak in RASTER.items():
        for x in INKOMENS:
            d = glp(maak(x), G) - r.nu_huishouden(maak(x))["netto"]
            if d < -100:
                uit.append((naam, x, d))
    return uit


def marginaal_max(G):
    hoogste = (0, "", 0)
    for naam in ("Alleenstaande werknemer", "Tweeverdieners, twee kinderen", "Eenverdiener, twee kinderen", "Zzp'er"):
        maak = RASTER[naam]
        for x in range(20_000, 150_001, 2_500):
            m = 1 - (glp(maak(x + 100), G) - glp(maak(x), G)) / 100
            if m > hoogste[0]:
                hoogste = (m, naam, x)
    return hoogste


def landelijk(G):
    tot, _ = l.som(G)
    n = af = 0
    for t, w, h in l.cellen:
        d = r.glp_huishouden(h, G)["netto"] - r.glp_huishouden(h, G)["kindtegoed"] - r.nu_huishouden(h)["netto"]
        n += w
        af += w if d < -100 else 0
    zzp = G.get("ondernemerskorting", 0) * ZZP_AANTAL / 1e9
    return tot["kosten"] / 1e9 + zzp, af / n


def e(x):
    v = int(round(x, -1))
    return ("+" if v > 0 else "−" if v < 0 else "") + f"{abs(v):,}".replace(",", ".")


if __name__ == "__main__":
    basis_kosten = None
    print("| Variant | Kosten stelsel (mld) | Extra t.o.v. nu (mld) | Landelijk achteruit | Voorbeelden nog meer dan 100 euro achteruit | Hoogste marginale druk |")
    print("| --- | --- | --- | --- | --- | --- |")
    for naam, wijz in VARIANTEN.items():
        G = dict(BASIS, **wijz)
        k, af = landelijk(G)
        basis_kosten = k if basis_kosten is None else basis_kosten
        v = verliezers(G)
        vt = "; ".join(f"{n} {x // 1000}k {e(d)}" for n, x, d in v) or "geen"
        m, mn, mx = marginaal_max(G)
        f = lambda x: f"{x:.1f}".replace(".", ",")
        print(f"| {naam} | {f(k)} | {f(k - basis_kosten)} | {af:.0%} | {vt} | {m:.0%} ({mn}, {mx // 1000}k) |")
    aantal = f"{ZZP_AANTAL:,}".replace(",", ".")
    print("\nGLP eindbeeld, zonder overgangsgarantie en zonder kindtegoed. Het landelijke model kent geen zzp'ers;"
          f" de ondernemerskorting is daarom apart geteld voor ruwweg {aantal} ondernemers. De kosten van een ruimere"
          " mkb-winstvrijstelling (c2) zitten er niet in.")
