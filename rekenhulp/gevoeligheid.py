#!/usr/bin/env python3
"""Gevoeligheid: hoe veranderen de kosten van het stelsel als de belangrijkste parameters schuiven?

Statisch, met het landelijke model (landelijk.py, CBS 83932NED). Kosten na acht jaar, zonder overgangsgarantie.

  python3 gevoeligheid.py            # tabel voor GEVOELIGHEID.md
"""
import importlib.util
import os

HIER = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("l", os.path.join(HIER, "landelijk.py"))
l = importlib.util.module_from_spec(spec)
spec.loader.exec_module(l)
r = l.r

BASIS = dict(r.GLP_OVERGANG, garantie=False)
VARIATIES = [
    ("Algemene korting", "korting", [-250, 250], "euro per volwassene"),
    ("Werkkorting, percentage", "werkkorting_pct", [-0.05, 0.05], "procentpunt"),
    ("Werkkorting, maximum", "werkkorting_max", [-500, 500], "euro"),
    ("Werkkorting, afbouw vanaf", "werkkorting_afbouw_vanaf", [-5_000, 5_000], "euro"),
    ("Ouderkorting", "ouderkorting", [-500, 500], "euro"),
    ("Kindbedrag", "kindbedrag", [-250, 250], "euro per kind"),
    ("Mkb-winstvrijstelling, grens", "mkb_klein_grens", [-10_000, 10_000], "euro winst"),
]


def kosten(G):
    return l.som(G)[0]["kosten"] / 1e9


def fmt(x, d=1):
    return f"{x:+.{d}f}".replace(".", ",").replace("-", "−")


if __name__ == "__main__":
    b = kosten(BASIS)
    print(f"Basis: het stelsel kost {fmt(b)} miljard per jaar (plus is wat huishoudens erop vooruitgaan).\n")
    print("| Parameter | Nu in het model | Variatie | Effect op de kosten (miljard per jaar) |")
    print("| --- | --- | --- | --- |")
    for naam, k, stappen, eenheid in VARIATIES:
        for st in stappen:
            G = dict(BASIS, **{k: BASIS[k] + st})
            waarde = BASIS[k]
            w = f"{waarde:.0%}" if isinstance(waarde, float) and waarde < 1 else f"{waarde:,.0f}".replace(",", ".")
            v = (f"{st * 100:+.0f} procentpunt" if eenheid == "procentpunt"
                 else f"{st:+,.0f} {eenheid}".replace(",", "."))
            print(f"| {naam} | {w} | {v.replace('-', '−')} | {fmt(kosten(G) - b, 2)} |")
    print("\nHet landelijke model kent geen zzp'ers; de grens van de mkb-winstvrijstelling verandert de kosten "
          "daarin dus niet. Gedragseffecten zitten er niet in.")
