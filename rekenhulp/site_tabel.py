#!/usr/bin/env python3
"""Maakt _data/rekenhulp.json: de bedragen voor de rekenhulp op de voorpagina.

Per huishouden en bruto inkomen het verschil in besteedbaar inkomen per jaar met nu, na acht jaar,
zonder overgangsgarantie (zoals de tabel in punt 1). Draai dit na elke wijziging van de werkhypothese:

  python3 rekenhulp/site_tabel.py
"""
import importlib.util
import json
import os

HIER = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("r", os.path.join(HIER, "rekenhulp.py"))
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
P, H = r.Persoon, r.Huishouden

HUISHOUDENS = [
    ("Alleenstaand", lambda x: H("", [P(loon=x)])),
    ("Stel, twee werkenden", lambda x: H("", [P(loon=x * 2 / 3), P(loon=x / 3)])),
    ("Twee werkenden, twee kinderen", lambda x: H("", [P(loon=x * 2 / 3), P(loon=x / 3)], kinderen=[3, 7])),
    ("Eenverdiener, twee kinderen", lambda x: H("", [P(loon=x), P()], kinderen=[3, 7])),
    ("Alleenstaande ouder, één kind", lambda x: H("", [P(loon=x)], kinderen=[5])),
    ("Zzp'er", lambda x: H("", [P(winst=x, urencriterium=True)])),
]
INKOMENS = [15_000, 25_000, 35_000, 50_000, 75_000, 100_000, 150_000]


def verschil(h):
    g = r.glp_huishouden(h, dict(r.GLP_OVERGANG, garantie=False))
    return int(round(g["netto"] - g["kindtegoed"] - r.nu_huishouden(h)["netto"], -1))


if __name__ == "__main__":
    data = dict(
        huishoudens=[n for n, _ in HUISHOUDENS],
        inkomens=INKOMENS,
        tabel=[[verschil(maak(x)) for x in INKOMENS] for _, maak in HUISHOUDENS],
        bron="rekenhulp/site_tabel.py, werkhypothese na acht jaar zonder overgangsgarantie",
    )
    pad = os.path.join(HIER, "..", "_data", "rekenhulp.json")
    with open(pad, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    for n, rij in zip(data["huishoudens"], data["tabel"]):
        print(f"{n:32}", rij)
