#!/usr/bin/env python3
"""Schrijft _data/bijgewerkt.json: de datum van de laatste wijziging per dossier en publicatie, uit git.

Draait in de workflow vóór het bouwen van de website (zie .github/workflows/pages.yml), en lokaal met
  python3 scripts/bijgewerkt.py
"""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
uit = {}
for map_ in ("dossiers", "_publicaties"):
    for f in sorted((ROOT / map_).glob("*.md")):
        pad = f.relative_to(ROOT).as_posix()
        datum = subprocess.run(["git", "log", "-1", "--format=%cs", "--", pad], cwd=ROOT,
                               capture_output=True, text=True).stdout.strip()
        if datum:
            uit[pad] = datum
(ROOT / "_data" / "bijgewerkt.json").write_text(json.dumps(uit, indent=1) + "\n")
print(f"{len(uit)} bestanden in _data/bijgewerkt.json")
