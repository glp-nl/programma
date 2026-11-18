#!/usr/bin/env python3
"""Wie betaalt het nieuwe stelsel? Bijdrage per inkomensklasse, gewogen met CBS-tabel 83931NED.

Per persoon met inkomen (CBS, persoonlijk inkomen 2024) rekenen we uit wat het stelsel verandert en
tellen we dat op per inkomensklasse en per groep: werknemer, zzp'er, dga, uitkering en pensioen.

  python3 verdeling.py               # wie betaalt en wie wint, werkhypothese (markdown)
  python3 verdeling.py --varianten   # varianten B, C en B+C naast de werkhypothese
  python3 verdeling.py --validatie   # de toets voor de opdracht 'eerlijker verdelen': draagt de top de helft?

Structureel = GLP na acht jaar zonder overgangsgarantie en zonder kindtegoed, zoals de rij 'nieuw
belastingstelsel' in punt 6 en zoals landelijk.py. Jaar 1 = dezelfde regels met de garantie: verliezen
worden bijgepast, de winsten blijven.

Alles hieronder is een eigen schatting op CBS-cijfers. Aannames (ook in README.md):
- CBS geeft acht inkomensklassen. Binnen een klasse verdelen we de personen met een dalende curve die
  past bij het gemiddelde van die klasse; boven 200.000 euro een Pareto-staart met het CBS-gemiddelde.
  Zo splitsen we 50 tot 100 duizend, 100 tot 200 duizend en 200 duizend en meer in kleinere klassen.
- Persoonlijk inkomen telt als bruto loon, winst, uitkering of pensioen. Inkomens zijn van 2024 en niet
  geïndexeerd naar 2026.
- De plaats in het huishouden komt per inkomensklasse uit 83931NED: zonder partner, met partner of
  inwonend (volwassen kind thuis of overig lid). Welk deel kinderen heeft, komt uit 83932NED en is voor
  elke klasse gelijk genomen.
- Bij een paar telt de eigen belasting voor de persoon zelf; zorgtoeslag, kindgebonden budget en
  kindbedrag tellen voor de helft. Heeft de partner geen inkomen, dan telt het hele huishouden.
- Zzp'er = 'zelfstandige ondernemer' bij het CBS, met winst en urencriterium. Dga's rekenen we als
  werknemer: zelfstandigenaftrek en mkb-winstvrijstelling gelden voor hen niet. Box 2 zit er niet in.
- Studenten, meewerkende gezinsleden en overige zelfstandigen (samen 1,5 miljoen personen, bijna
  allemaal onder 20.000 euro) zitten er niet in. Gedragseffecten ook niet.

Bron: CBS StatLine 83931NED (CC BY 4.0), zie data/README.md.
"""
import importlib.util
import json
import math
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("r", os.path.join(HIER, "rekenhulp.py"))
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
P, H = r.Persoon, r.Huishouden

DATA = os.path.join(HIER, "data", "cbs-83931NED-persoonlijk-inkomen-2024-2025.json")
JAAR = "2024JJ00"
CBS_KLASSEN = [("A028632", 0, 10), ("A028633", 10, 20), ("A028634", 20, 30), ("A028635", 30, 40),
               ("A028636", 40, 50), ("A043958", 50, 100), ("A028662", 100, 200), ("A028664", 200, None)]
GROEPEN = {"2017551": "Werknemer", "2017050": "Zzp'er", "2017000": "Dga",
           "2017553": "Uitkering", "2017554": "Pensioen"}
NIET_IN_MODEL = {"2017570": "(school)kind of student", "2017101": "meewerkend gezinslid",
                 "2017102": "overige zelfstandige"}
KLASSEN = [(0, 30, "tot 30.000"), (30, 50, "30.000 tot 50.000"), (50, 80, "50.000 tot 80.000"),
           (80, 100, "80.000 tot 100.000"), (100, 150, "100.000 tot 150.000"), (150, 200, "150.000 tot 200.000"),
           (200, 300, "200.000 tot 300.000"), (300, 1e9, "300.000 en meer")]
PUNTEN, PUNTEN_TOP = 40, 400      # rekenpunten per CBS-klasse; de open klasse krijgt er meer

# Plaats in het huishouden per CBS-inkomensklasse, uit 83931NED: hoofdkostwinner zonder partner, met partner
# (hoofdkostwinner of partner) en inwonend (kind van 18 jaar of ouder, overig lid). Zie mix_voor().
POSITIE = {"1016400": "zonder_partner", "1016410": "met_partner", "1016420": "met_partner",
           "1016460": "inwonend", "1016520": "inwonend"}
# Kinderen, uit 83932NED (2025, x 1000 huishoudens): eenouder 291 van 2.513 huishoudens zonder partner onder de
# AOW-leeftijd; paar met minderjarig kind 1.217 van 3.305 paren. Voor elke inkomensklasse gelijk genomen.
DEEL_EENOUDER, DEEL_PAAR_KIND = 0.116, 0.368
_MIX = None


def mix_voor(x):
    """Aandelen alleen, eenouder, paar, paar_kind en inwonend voor iemand met persoonlijk inkomen x."""
    global _MIX
    if _MIX is None:
        tel = {}
        for rij in json.load(open(DATA))["value"]:
            pos = POSITIE.get(rij["KenmerkenVanPersonen"].strip())
            if rij["Perioden"] == JAAR and pos and rij["PersonenMetInkomen_1"]:
                k = tel.setdefault(rij["Inkomensklassen"].strip(), {})
                k[pos] = k.get(pos, 0) + rij["PersonenMetInkomen_1"]
        _MIX = {}
        for code, _, _ in CBS_KLASSEN:
            k = tel[code]
            n = sum(k.values())
            zp, mp, inw = k.get("zonder_partner", 0) / n, k.get("met_partner", 0) / n, k.get("inwonend", 0) / n
            _MIX[code] = dict(alleen=zp * (1 - DEEL_EENOUDER), eenouder=zp * DEEL_EENOUDER,
                              paar=mp * (1 - DEEL_PAAR_KIND), paar_kind=mp * DEEL_PAAR_KIND, inwonend=inw)
    code = next(c for c, lo, hi in CBS_KLASSEN if hi is None or x < hi * 1000)
    return _MIX[code]


MIX_AOW = dict(alleen=0.35, paar=0.65)   # 1.058 alleenstaanden en 971 paren boven de AOW-leeftijd
PARTNER = [(0.15, 0), (0.425, 25_000), (0.425, 50_000)]   # aanname: 15% eenverdiener, zoals landelijk.py
AOW_ALLEEN, AOW_PAAR = 20_929, 14_500
KIDS_PAAR, KIDS_ALLEEN = [3, 7], [5]


def laad():
    """{groep: [(klassecode, aantal personen, gemiddeld inkomen)]} en de aantallen buiten het model."""
    v = json.load(open(DATA))["value"]
    uit, buiten = {}, {}
    for x in v:
        if x["Perioden"] != JAAR:
            continue
        s, k = x["KenmerkenVanPersonen"].strip(), x["Inkomensklassen"].strip()
        n, gem = x["PersonenMetInkomen_1"], x["GemiddeldInkomen_2"]
        if s in NIET_IN_MODEL and k == "T001226":
            buiten[NIET_IN_MODEL[s]] = n * 1000
        if s in GROEPEN and k != "T001226" and n and gem is not None:
            uit.setdefault(GROEPEN[s], {})[k] = (n * 1000, gem * 1000)
    return uit, buiten


def punten_in_klasse(lo, hi, n, gem):
    """Rekenpunten (inkomen, aantal personen) binnen een CBS-klasse, die samen het CBS-gemiddelde geven."""
    if hi is None:
        # open klasse: Pareto-staart vanaf lo met het gemiddelde van het CBS
        alpha = gem / (gem - lo) if gem > lo * 1.02 else 50.0
        m = PUNTEN_TOP
        xs = [lo * (1 - (i + 0.5) / m) ** (-1 / alpha) for i in range(m)]
        f = gem / (sum(xs) / m)      # de staart loopt door tot oneindig; schaal zodat het gemiddelde klopt
        return [(lo + (x - lo) * (f * sum(xs) / m - lo) / (sum(xs) / m - lo), n / m) for x in xs]
    L = hi - lo
    doel = min(max((gem - lo) / L, 0.02), 0.98)

    def gemiddelde(lam):
        if abs(lam) < 1e-9:
            return 0.5
        return 1 / lam - 1 / (math.exp(lam) - 1)      # gemiddelde van exp(-lam*t) op [0,1]

    a, b = -200.0, 200.0
    for _ in range(80):
        mid = (a + b) / 2
        if gemiddelde(mid) > doel:
            a = mid
        else:
            b = mid
    lam = (a + b) / 2
    uit = []
    for i in range(PUNTEN):
        u = (i + 0.5) / PUNTEN
        t = u if abs(lam) < 1e-9 else -math.log(1 - u * (1 - math.exp(-lam))) / lam
        uit.append((lo + t * L, n / PUNTEN))
    return uit


def persoon(groep, x):
    if groep == "Zzp'er":
        return P(winst=x, urencriterium=True)
    if groep == "Uitkering":
        return P(pensioen=x)                      # geen arbeidsinkomen, zoals landelijk.py
    if groep == "Pensioen":
        return None                               # zie situaties()
    return P(loon=x)                              # werknemer en dga


def situaties(groep, x):
    """[(gewicht, huishouden, deel van de huishoudposten dat voor deze persoon telt, G-aanpassing)]."""
    if groep == "Pensioen":
        def gep(aow, inkomen):
            return P(aow=min(inkomen, aow), pensioen=max(0, inkomen - aow), aow_leeftijd=True)
        partner = P(aow=AOW_PAAR, pensioen=0.4 * max(0, x - AOW_PAAR), aow_leeftijd=True)
        return [(MIX_AOW["alleen"], H("", [gep(AOW_ALLEEN, x)]), 1.0, {}),
                (MIX_AOW["paar"], H("", [gep(AOW_PAAR, x), partner]), 0.5, {})]
    p = persoon(groep, x)
    MIX = mix_voor(x)
    uit = [(MIX["alleen"], H("", [p]), 1.0, {}),
           (MIX["inwonend"], H("", [p]), 1.0, dict(alleen_extra=0)),   # woont niet alleen: geen extra korting
           (MIX["eenouder"], H("", [p], kinderen=KIDS_ALLEEN), 1.0, {})]
    for w, y in PARTNER:
        for sleutel, kids in (("paar", []), ("paar_kind", KIDS_PAAR)):
            partner = P(loon=y) if y else P()
            uit.append((MIX[sleutel] * w, H("", [p, partner], kinderen=kids), 0.5 if y else 1.0, {}))
    return uit


def verschil(h, deel, G, garantie=False):
    """Netto verandering voor de eerste persoon in het huishouden, in euro per jaar."""
    nu, g = r.nu_huishouden(h), r.glp_huishouden(h, G)
    eigen = nu["per_persoon"][0] - g["per_persoon"][0]
    if deel == 1.0:      # alleen, of de partner heeft geen inkomen: het hele huishouden telt
        eigen = nu["belasting"] - g["belasting"]
    posten = (g["kgb"] - nu["kgb"] - nu["zorgtoeslag"]) * deel
    d = eigen + posten
    return max(0.0, d) if garantie else d


def klasse_van(x):
    return next(naam for lo, hi, naam in KLASSEN if lo * 1000 <= x < hi * 1000)


_CELLEN = None


def cellen():
    """Alle rekenpunten: (groep, inkomen, aantal personen, [(gewicht, huishouden, deel, G-aanpassing)])."""
    global _CELLEN
    if _CELLEN is None:
        data, _ = laad()
        _CELLEN = []
        for groep, per_klasse in data.items():
            for code, lo, hi in CBS_KLASSEN:
                if code not in per_klasse:
                    continue
                n, gem = per_klasse[code]
                for x, aantal in punten_in_klasse(lo * 1000, hi * 1000 if hi else None, n, gem):
                    x = max(0.0, x)
                    _CELLEN.append((groep, x, aantal, situaties(groep, x)))
    return _CELLEN


def verdeling(G, garantie=False):
    """Per (groep, inkomensklasse): aantal personen, totale verandering, totaal van de winsten en totaal
    van de verliezen (euro per jaar). G is een parameterset zoals r.GLP_OVERGANG."""
    G = dict(G, garantie=False)     # de garantie van rekenhulp.py telt het kindtegoed mee; hier rekenen we zelf
    uit = {}
    for groep, x, aantal, sits in cellen():
        v = uit.setdefault((groep, klasse_van(x)), dict(n=0.0, totaal=0.0, winst=0.0, verlies=0.0, n_verlies=0.0))
        v["n"] += aantal
        for w, h, deel, extra in sits:
            d = verschil(h, deel, dict(G, **extra) if extra else G, garantie)
            v["totaal"] += aantal * w * d
            if d > 0:
                v["winst"] += aantal * w * d
            elif d < 0:
                v["verlies"] += aantal * w * d
                v["n_verlies"] += aantal * w
    return uit


def tel(v, sleutels):
    t = dict(n=0.0, totaal=0.0, winst=0.0, verlies=0.0, n_verlies=0.0)
    for s in sleutels:
        for k in t:
            t[k] += v.get(s, {}).get(k, 0.0)
    return t


# ---------------------------------------------------------------------------
# Varianten (opdracht 'Wie betaalt het nieuwe stelsel?')
# ---------------------------------------------------------------------------
BASIS = dict(r.GLP_OVERGANG, garantie=False)


def variant_b(afbouw, zorg):
    return dict(werkkorting_afbouw2=afbouw, werkkorting_afbouw2_vanaf=80_000, zorgbijdrage_pct=zorg)


VARIANTEN = [("Huidig (werkhypothese)", {})]
for _a, _an in ((0.02, "2%"), (0.04, "4%")):
    for _z, _zn in ((0.0485, "zorgbijdrage 4,85%"), (0.025, "zorgbijdrage 2,5%"), (0.0, "geen zorgbijdrage")):
        VARIANTEN.append((f"B: werkkorting {_an} extra af boven 80.000 euro, {_zn}", variant_b(_a, _z)))
VARIANTEN.append(("C: mkb-winstvrijstelling blijft boven 50.000 euro winst", dict(mkb_rest=1.0)))
VARIANTEN.append(("B+C: 2% extra af, zorgbijdrage 2,5%, mkb-winstvrijstelling blijft",
                  dict(variant_b(0.02, 0.025), mkb_rest=1.0)))
VARIANTEN.append(("B+C: 4% extra af, geen zorgbijdrage, mkb-winstvrijstelling blijft",
                  dict(variant_b(0.04, 0.0), mkb_rest=1.0)))


def omslagpunt(maak, G):
    """Laagste inkomen vanaf 60.000 euro waarboven je er structureel op achteruitgaat (stappen van 1.000)."""
    for x in range(60_000, 1_000_001, 1_000):
        h = maak(x)
        if r.glp_huishouden(h, G)["netto"] - r.nu_huishouden(h)["netto"] < -50:
            return x
    return None


def marginaal(maak, x, G):
    f = lambda y: r.glp_huishouden(maak(y), G)["netto"]
    return 1 - (f(x + 100) - f(x)) / 100


ALLEEN = lambda x: H("", [P(loon=x)])
ZZP = lambda x: H("", [P(winst=x, urencriterium=True)])
OUDER = lambda x: H("", [P(loon=x), P()], kinderen=[3, 7])      # eenverdiener met twee kinderen, de hoogste piek
MARGINAAL_BIJ = [60_000, 80_000, 100_000, 120_000, 150_000, 200_000]
TOP = [("Werknemer", "200.000 tot 300.000"), ("Werknemer", "300.000 en meer"),
       ("Zzp'er", "150.000 tot 200.000"), ("Zzp'er", "200.000 tot 300.000"), ("Zzp'er", "300.000 en meer")]


# ---------------------------------------------------------------------------
# Uitvoer
# ---------------------------------------------------------------------------
def mln(x):
    v = round(x / 1e6)
    return ("+" if v > 0 else "−" if v < 0 else "") + f"{abs(v):,}".replace(",", ".")


def mld(x):
    return f"{x / 1e9:+.1f}".replace(".", ",").replace("-", "−")


def eur(x):
    v = int(round(x, -1))
    return ("+" if v > 0 else "−" if v < 0 else "") + f"{abs(v):,}".replace(",", ".")


def aantal(x):
    return f"{round(x, -2):,.0f}".replace(",", ".")


def pct(x):
    return f"{x + 0.0:.0%}".replace("-0%", "0%")


def tabel_klassen(v, kop=True):
    alle = [(g, k[2]) for g in GROEPEN.values() for k in KLASSEN]
    tot = tel(v, alle)
    if kop:
        print("| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) "
              "| Aandeel in alle verliezen | Aandeel in alle winsten |")
        print("| --- | --- | --- | --- | --- | --- |")
    for _, _, naam in KLASSEN:
        t = tel(v, [(g, naam) for g in GROEPEN.values()])
        print(f"| {naam} | {aantal(t['n'])} | {eur(t['totaal'] / t['n']) if t['n'] else ''} | {mln(t['totaal'])} "
              f"| {pct(t['verlies'] / tot['verlies']) if tot['verlies'] else '0%'} | {pct(t['winst'] / tot['winst'])} |")
    print(f"| **Alle klassen** | {aantal(tot['n'])} | {eur(tot['totaal'] / tot['n'])} | {mln(tot['totaal'])} | 100% | 100% |")
    return tot


def tabel_groepen(v):
    alle = [(g, k[2]) for g in GROEPEN.values() for k in KLASSEN]
    tot = tel(v, alle)
    print("| Groep en inkomensklasse | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Verliezen (mln) "
          "| Aandeel in alle verliezen |")
    print("| --- | --- | --- | --- | --- | --- |")
    for g in GROEPEN.values():
        for _, _, naam in KLASSEN:
            t = v.get((g, naam))
            if not t or t["n"] < 50:
                continue
            print(f"| {g}, {naam} | {aantal(t['n'])} | {eur(t['totaal'] / t['n'])} | {mln(t['totaal'])} "
                  f"| {mln(t['verlies'])} | {pct(t['verlies'] / tot['verlies']) if tot['verlies'] else '0%'} |")
        t = tel(v, [(g, k[2]) for k in KLASSEN])
        print(f"| **{g}, alle klassen** | {aantal(t['n'])} | {eur(t['totaal'] / t['n'])} | {mln(t['totaal'])} "
              f"| {mln(t['verlies'])} | {pct(t['verlies'] / tot['verlies']) if tot['verlies'] else '0%'} |")
    return tot


def kern(v):
    alle = [(g, k[2]) for g in GROEPEN.values() for k in KLASSEN]
    tot = tel(v, alle)
    top = tel(v, TOP)
    return tot, top


def rapport():
    v = verdeling(BASIS)
    tot, top = kern(v)
    per_klasse = {naam: tel(v, [(g, naam) for g in GROEPEN.values()]) for _, _, naam in KLASSEN}
    zwaarst = min(per_klasse, key=lambda k: per_klasse[k]["verlies"])
    winst = sorted(per_klasse, key=lambda k: -per_klasse[k]["winst"])[:3]
    _, buiten = laad()
    print(f"**Wie betaalt en wie wint (structureel, werkhypothese).** Het stelsel kost per saldo {mld(tot['totaal'])} miljard "
          f"per jaar: {mld(tot['winst'])} miljard aan winsten en {mld(tot['verlies'])} miljard aan verliezen. "
          f"Het grootste deel van de verliezen valt in de klasse {zwaarst}: {mln(per_klasse[zwaarst]['verlies'])} miljoen, "
          f"{pct(per_klasse[zwaarst]['verlies'] / tot['verlies'])} van alle verliezen. "
          f"Werknemers boven 200.000 euro en zzp'ers boven 150.000 euro ({aantal(top['n'])} personen) dragen samen "
          f"{mln(top['verlies'])} miljoen, {pct(top['verlies'] / tot['verlies'])} van alle verliezen. "
          "De winst landt vooral in de klassen "
          + ", ".join(f"{k} ({mld(per_klasse[k]['winst'])} miljard, {pct(per_klasse[k]['winst'] / tot['winst'])})" for k in winst)
          + ".\n")
    tabel_klassen(v)
    print()
    tabel_groepen(v)
    print()
    v1 = verdeling(BASIS, garantie=True)
    t1, _ = kern(v1)
    ve = verdeling(dict(r.GLP_EIND))
    te, tope = kern(ve)
    print(f"Jaar 1, met overgangsgarantie: niemand gaat erop achteruit, het stelsel kost dan {mld(t1['totaal'])} miljard "
          f"per jaar ({mld(t1['totaal'] - tot['totaal'])} miljard voor de garantie).")
    print(f"Eindbeeld, als ook de mkb-winstvrijstelling boven 50.000 euro winst weg is: {mld(te['totaal'])} miljard, "
          f"verliezen {mld(te['verlies'])} miljard, waarvan {pct(tope['verlies'] / te['verlies'])} bij werknemers boven "
          "200.000 euro en zzp'ers boven 150.000 euro.")
    print(f"Niet in het model: {', '.join(f'{aantal(n)} {k}' for k, n in buiten.items())}.")


def varianten():
    basis = None
    rijen, per_variant = [], []
    for naam, wijz in VARIANTEN:
        G = dict(BASIS, **wijz)
        v = verdeling(G)
        tot, top = kern(v)
        mid = tel(v, [(g, k) for g in GROEPEN.values() for k in ("80.000 tot 100.000", "100.000 tot 150.000", "150.000 tot 200.000")])
        hoog = tel(v, [(g, k) for g in GROEPEN.values() for k in ("200.000 tot 300.000", "300.000 en meer")])
        basis = tot["totaal"] if basis is None else basis
        druk = [(marginaal(m, x, G), n, x) for n, m in (("alleenstaande", ALLEEN), ("ouder", OUDER)) for x in MARGINAAL_BIJ]
        hoogste = max(druk)
        ow, oz = omslagpunt(ALLEEN, G), omslagpunt(ZZP, G)
        f = lambda x: "geen" if x is None else f"{x:,}".replace(",", ".")
        afgekeurd = " **boven 60%**" if hoogste[0] > 0.60 + 1e-9 else ""
        rijen.append(f"| {naam} | {f(ow)} | {f(oz)} | {pct(hoog['verlies'] / tot['verlies'])} | {pct(mid['verlies'] / tot['verlies'])} "
                     f"| {hoogste[0]:.0%} ({hoogste[1]}, {hoogste[2] // 1000}k){afgekeurd} | {mld(tot['totaal'])} ({mld(tot['totaal'] - basis)}) |")
        per_variant.append((naam, v, druk))
    print("| Variant | Omslagpunt werknemer | Omslagpunt zzp'er | Aandeel 200k+ in de rekening | Aandeel 80k-200k "
          "| Hoogste marginale druk | Netto kosten stelsel, mld (verschil met nu) |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    print("\n".join(rijen))
    print("\nOmslagpunt: bruto inkomen waarboven een alleenstaande er structureel op achteruitgaat. De rekening: alle "
          "verliezen samen. Marginale druk op 60, 80, 100, 120, 150 en 200 duizend euro, voor een alleenstaande en voor "
          "een ouder (eenverdiener met kinderen van 3 en 7). Boven 60% is een variant afgekeurd; de werkhypothese zit daar zelf al boven.\n")
    print("| Variant | " + " | ".join(f"{n} {x // 1000}k" for n in ("Alleenstaande", "Ouder") for x in MARGINAAL_BIJ) + " |")
    print("| --- |" + " --- |" * (2 * len(MARGINAAL_BIJ)))
    for naam, v, druk in per_variant:
        print(f"| {naam} | " + " | ".join(f"{d:.0%}" for d, _, _ in druk) + " |")
    for naam, v, _ in per_variant:
        print(f"\n**{naam}**\n")
        tabel_klassen(v)


def validatie():
    v = verdeling(BASIS)
    tot, top = kern(v)
    print("Structureel, zonder overgangsgarantie. Persoonlijk inkomen 2024 (CBS 83931NED), eigen schatting.\n")
    tabel_groepen(v)
    print()
    tabel_klassen(v)
    deel = top["verlies"] / tot["verlies"]
    print(f"\nWerknemers boven 200.000 euro en zzp'ers boven 150.000 euro: {aantal(top['n'])} personen, verlies "
          f"{mln(top['verlies'])} miljoen, {pct(deel)} van alle verliezen ({mln(tot['verlies'])} miljoen).")
    print(f"Netto kosten van het stelsel in dit model: {mld(tot['totaal'])} miljard per jaar.")
    print("Beslisregel 1 (top draagt meer dan de helft van de verliezen): " + ("JA" if deel > 0.5 else "NEE"))
    print("Beslisregel 2 (netto uitkomst binnen 1 miljard van 4 miljard): " + ("JA" if abs(tot["totaal"] / 1e9 - 4) <= 1 else "NEE"))


if __name__ == "__main__":
    if "--varianten" in sys.argv:
        varianten()
    elif "--validatie" in sys.argv:
        validatie()
    else:
        rapport()
