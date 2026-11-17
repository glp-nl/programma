#!/usr/bin/env python3
"""Rekent de rekenhulp op de website (assets/rekenhulp.js) hetzelfde uit als rekenhulp.py?

Maakt een paar honderd huishoudens, rekent ze door met Python en met Node, en vergelijkt de uitkomst
per huishouden. Tolerantie: 1 euro per jaar. Node.js is nodig.

  python3 rekenhulp/site_model.py          # eerst de parameters verversen
  python3 rekenhulp/tests/site_model.py
"""
import importlib.util
import json
import os
import random
import subprocess
import sys
import tempfile
from dataclasses import replace

HIER = os.path.dirname(os.path.abspath(__file__))


def laad(naam, pad):
    spec = importlib.util.spec_from_file_location(naam, pad)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


r = laad("r", os.path.join(HIER, "..", "rekenhulp.py"))
sm = laad("sm", os.path.join(HIER, "..", "site_model.py"))
P, H = r.Persoon, r.Huishouden


def huishoudens(n=400, zaad=2026):
    rnd = random.Random(zaad)
    uit = []
    for _ in range(n):
        def persoon(mag_nul=False):
            soort = rnd.choice(["loon", "loon", "loon", "winst", "pensioen"] + (["geen"] if mag_nul else []))
            bedrag = rnd.choice([8_000, 15_000, 24_000, 35_000, 50_000, 75_000, 100_000, 150_000, 220_000])
            bedrag += rnd.randint(-3_000, 3_000)
            if soort == "loon":
                return dict(loon=bedrag)
            if soort == "winst":
                return dict(winst=bedrag, urencriterium=rnd.random() < 0.8)
            if soort == "pensioen":
                return dict(pensioen=min(bedrag, 90_000), aow_leeftijd=True)
            return dict()
        personen = [persoon()] + ([persoon(mag_nul=True)] if rnd.random() < 0.6 else [])
        kinderen = [rnd.randint(0, 19) for _ in range(rnd.choice([0, 0, 1, 2, 2, 3]))]
        h = dict(personen=personen, kinderen=kinderen, hypotheekrente=0, woz=0, huurtoeslag=0,
                 hypotheek_start=2026, hypotheek_vorm="annuiteit")
        if rnd.random() < 0.6:
            schuld = rnd.choice([0, 120_000, 250_000, 360_000, 550_000, 800_000])
            h.update(hypotheekrente=schuld * rnd.choice([0.015, 0.028, 0.04]), woz=rnd.choice([250_000, 450_000, 900_000]),
                     hypotheek_start=rnd.choice([1998, 2010, 2016, 2021, 2026]),
                     hypotheek_vorm=rnd.choice(["annuiteit", "annuiteit", "aflossingsvrij"]))
        else:
            h.update(huurtoeslag=rnd.choice([0, 0, 1_800, 3_600]))
        uit.append(h)
    return uit


def python_uitkomst(d):
    h = H("", [P(**p) for p in d["personen"]], kinderen=d["kinderen"], hypotheekrente=d["hypotheekrente"], woz=d["woz"],
          huurtoeslag=d["huurtoeslag"], hypotheek_start=d["hypotheek_start"], hypotheek_vorm=d["hypotheek_vorm"])
    S, J = sm.stadia(), r.HYPOTHEEK

    def verschil(jaar, G):
        hj = r.hypotheek_in_jaar(h, jaar)
        g = r.glp_huishouden(hj, G)
        return g["netto"] - g["kindtegoed"] - r.nu_huishouden(hj)["netto"]

    acht = verschil(J["jaar_acht"], S["acht"])
    stelsel = verschil(J["jaar_acht"], dict(S["acht"], hra_rest=1.0))
    return dict(nu=r.nu_huishouden(h)["netto"], acht=acht, acht_stelsel=stelsel, acht_woning=acht - stelsel,
                later=verschil(J["jaar_eind"], S["later"]), twee=verschil(J["jaar_eind"], S["twee"]))


NODE = """
const fs = require('fs');
const api = require(process.argv[2]);
const model = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const hs = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
const m = api.maak(model);
process.stdout.write(JSON.stringify(hs.map((h) => m.bereken(api.huishouden(h)))));
"""

if __name__ == "__main__":
    hs = huishoudens()
    model = os.path.join(HIER, "..", "..", "_data", "rekenmodel.json")
    vers = dict(nu=r.NU, arbeidskorting=[list(x) for x in r.ARBEIDSKORTING], hypotheek=r.HYPOTHEEK, stadia=sm.stadia())
    opgeslagen = json.load(open(model))
    if any(json.loads(json.dumps(vers[k])) != opgeslagen[k] for k in vers):
        sys.exit("_data/rekenmodel.json loopt achter op rekenhulp.py. Draai eerst: python3 rekenhulp/site_model.py")
    with tempfile.TemporaryDirectory() as tmp:
        invoer, script = os.path.join(tmp, "hs.json"), os.path.join(tmp, "run.js")
        json.dump(hs, open(invoer, "w"))
        open(script, "w").write(NODE)
        js = json.loads(subprocess.run(["node", script, os.path.join(HIER, "..", "..", "assets", "rekenhulp.js"), model, invoer],
                                       capture_output=True, text=True, check=True).stdout)
    fout, grootste = 0, 0.0
    for d, j in zip(hs, js):
        p = python_uitkomst(d)
        for k in p:
            v = abs(p[k] - j[k])
            grootste = max(grootste, v)
            if v > 1:
                fout += 1
                if fout <= 5:
                    print("Verschil bij", k, round(p[k]), round(j[k]), d)
    print(f"{len(hs)} huishoudens, 6 uitkomsten elk: {fout} verschillen boven 1 euro; grootste verschil {grootste:.4f} euro.")
    sys.exit(1 if fout else 0)
