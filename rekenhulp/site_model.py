#!/usr/bin/env python3
"""Maakt _data/rekenmodel.json: de parameters voor de rekenhulp op de website (rekenhulp/index.html).

De rekenregels staan in assets/rekenhulp.js, de getallen komen uit rekenhulp.py. Zo staan de parameters
op een plek. Draai dit na elke wijziging van de werkhypothese, en daarna de vergelijking:

  python3 rekenhulp/site_model.py
  python3 rekenhulp/tests/site_model.py
"""
import importlib.util
import json
import os

HIER = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("r", os.path.join(HIER, "rekenhulp.py"))
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)


def stadia():
    """De drie momenten uit punt 1: na acht jaar, later zonder belastingverlaging, later met twee schijven."""
    acht = dict(r.GLP_OVERGANG, garantie=False)
    later = dict(r.GLP_EIND, zorgbijdrage_pct=0.0, aow_bijdrage=0.0)       # tijdelijke heffingen vervallen
    twee = dict(later, tarief_laag=0.35, tarief=0.35, toptarief=0.45)      # twee schijven, 35% en 45%
    return dict(acht=acht, later=later, twee=twee)


if __name__ == "__main__":
    data = dict(nu=r.NU, arbeidskorting=r.ARBEIDSKORTING, hypotheek=r.HYPOTHEEK, stadia=stadia(),
                bron="rekenhulp/site_model.py; rekenregels in assets/rekenhulp.js")
    pad = os.path.join(HIER, "..", "_data", "rekenmodel.json")
    with open(pad, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("Geschreven:", os.path.relpath(pad))
