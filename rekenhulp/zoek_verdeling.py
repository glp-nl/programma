#!/usr/bin/env python3
"""Zoekt een parameterset die het stelsel goedkoper maakt en de bijdrage van de top verkleint, zonder
dat iemand anders meer gaat betalen.

  python3 zoek_verdeling.py            # zoeken; schrijft zoek_verdeling.json en print de uitkomst (markdown)
  python3 zoek_verdeling.py --snel     # alleen het grove raster, om te proberen
  python3 zoek_verdeling.py --marge 100   # eis 5 en 5b met een marge: tot 100 euro per jaar telt als gelijk,
                                          # de grens die landelijk.py ook gebruikt voor 'gelijk gebleven'

Werkwijze, in twee stappen. Stap 1: een raster over de knoppen die de winsten raken (kortingen, grens
toptarief, mkb-winstvrijstelling), met de zorgbijdrage zoals nu. Per punt toetsen we de eisen en rekenen
we de kosten met verdeling.py (grof, daarna de beste punten op volle resolutie en met een fijner raster
eromheen). Stap 2: wat stap 1 bespaart, gaat naar een lagere zorgbijdrage boven 150.000 euro, in twee
smaken: alles naar de top, of de helft naar de top en de helft naar een lager tekort.

Geen toeval: het raster ligt vast, dus de uitkomst is reproduceerbaar. Eigen schatting op CBS-cijfers;
gedragseffecten zitten er niet in. Een econoom en het CPB moeten dit nog narekenen.

Eisen (bijgesteld op 18 november 2026, zie SAMENHANG.md):
 1 goedkoper dan de werkhypothese in hetzelfde model
 2 werken loont: nergens een marginale druk van 100% of meer, en een extra werkdag levert altijd iets op
 3 marginale druk niet hoger dan in de werkhypothese (apart gemeld: haalt de set ook 55% en 58%?)
 4 werkenden tot 35.000 euro gaan er hooguit 1% van hun netto inkomen op achteruit
 5 geen nieuwe verliezers: elk voorbeeldhuishouden en elke inkomensklasse die in de werkhypothese
   vooruitgaat of gelijk blijft, gaat er niet op achteruit; wie al achteruitgaat, niet verder
 5a de top (werknemers boven 200.000, zzp'ers boven 150.000 euro) verliest minder dan in de werkhypothese
 5b wie in de werkhypothese vooruitgaat, houdt minstens de helft van die winst
 6 het omslagpunt van de zzp'er ligt hooguit 15.000 euro onder dat van de werknemer
 7 de bijdrage van de top blijft tijdelijk: geen nieuwe heffing, alleen een lagere zorgbijdrage
"""
import importlib.util
import itertools
import json
import os
import sys
from multiprocessing import Pool

HIER = os.path.dirname(os.path.abspath(__file__))


def laad(naam):
    spec = importlib.util.spec_from_file_location(naam, os.path.join(HIER, naam + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MARGE = float(sys.argv[sys.argv.index("--marge") + 1]) if "--marge" in sys.argv else 1.0   # euro per jaar

v = laad("verdeling")
r = v.r
P, H = r.Persoon, r.Huishouden
# Startpunt van de zoektocht: de werkhypothese van 16 november 2026, vóór het besluit van 18 november. Zo geeft
# het script dezelfde uitkomst, ook nu de gekozen set in rekenhulp.py staat.
REFERENTIE = dict(korting=3_770, korting_afbouw=0.08, korting_afbouw_vanaf=30_000, werkkorting_max=5_400,
                  werkkorting_afbouw=0.07, werkkorting_afbouw_vanaf=45_000, toptarief_grens=80_000, mkb_rest=0.5,
                  zorgbijdrage_pct=0.0485, zorgbijdrage_max=None)
BASIS = dict(v.BASIS, **REFERENTIE)
# De set die op 18 november is gekozen (set 1, alles naar de top), om hem tegen de eisen te houden.
GEKOZEN = dict(korting_afbouw=0.085, korting_afbouw_vanaf=31_000, werkkorting_max=5_250, werkkorting_afbouw_vanaf=47_500,
               zorgbijdrage_max=5_000)

# Knoppen van stap 1: (naam in de parameterset, waarden in het grove raster, stap voor het fijne raster)
KNOPPEN = [
    ("korting", [3_500, 3_600, 3_700, 3_770], 35),
    ("korting_afbouw_vanaf", [28_000, 30_000, 32_000], 1_000),
    ("korting_afbouw", [0.07, 0.08, 0.09], 0.005),
    ("werkkorting_max", [5_000, 5_100, 5_200, 5_300, 5_400], 50),
    ("werkkorting_afbouw_vanaf", [40_000, 45_000, 50_000], 2_500),
    ("werkkorting_afbouw", [0.06, 0.07, 0.08], 0.005),
    ("toptarief_grens", [75_000, 80_000, 85_000], 2_500),
    ("mkb_rest", [0.0, 0.5, 1.0], 0.25),
]
GRENZEN = {k: (min(w), max(w)) for k, w, _ in KNOPPEN}
# Stap 2: vormen van de zorgbijdrage boven 150.000 euro
ZORG = [("4,85% (nu)", {})]
for _p in (0.04, 0.035, 0.03, 0.025, 0.02, 0.015, 0.01, 0.0):
    ZORG.append((f"{_p * 100:g}%".replace(".", ","), dict(zorgbijdrage_pct=_p)))
for _m in (10_000, 7_500, 5_000):
    for _p in (0.0485, 0.035, 0.025):
        ZORG.append((f"{_p * 100:g}%, hooguit {_m:,} euro".replace(".", ",").replace(",000", ".000").replace(",500", ".500"),
                     dict(zorgbijdrage_pct=_p, zorgbijdrage_max=_m)))
for _m in (10_000, 7_500):
    ZORG.append((f"trap 2% tot 200.000, 3,5% tot 300.000, daarboven 4,85%, hooguit {_m:,} euro".replace(",", "."),
                 dict(zorgbijdrage_treden=[(150_000, 0.02), (200_000, 0.035), (300_000, 0.0485)], zorgbijdrage_max=_m)))

# ---------------------------------------------------------------------------
# Voorbeeldhuishoudens: de tabel uit punt 1, met kolommen tot 300.000 euro, plus de huishoudens van voor-jou
# ---------------------------------------------------------------------------
KOLOMMEN = [15_000, 25_000, 35_000, 50_000, 75_000, 100_000, 150_000, 200_000, 300_000]
RIJEN = {
    "Alleenstaande werknemer": lambda x: H("", [P(loon=x)]),
    "Paar zonder kinderen, twee werkenden": lambda x: H("", [P(loon=x * 2 / 3), P(loon=x / 3)]),
    "Tweeverdieners, twee kinderen": lambda x: H("", [P(loon=x * 2 / 3), P(loon=x / 3)], kinderen=[3, 7]),
    "Eenverdiener, twee kinderen": lambda x: H("", [P(loon=x), P()], kinderen=[3, 7]),
    "Alleenstaande ouder, één kind": lambda x: H("", [P(loon=x)], kinderen=[5]),
    "Zzp'er": lambda x: H("", [P(winst=x, urencriterium=True)]),
    "AOW met pensioen": lambda x: H("", [P(aow=min(x, 20_929), pensioen=max(0, x - 20_929), aow_leeftijd=True)]),
    "Uitkering": lambda x: H("", [P(pensioen=x)]),
}
WERKEND = {"Alleenstaande werknemer", "Paar zonder kinderen, twee werkenden", "Tweeverdieners, twee kinderen",
           "Eenverdiener, twee kinderen", "Alleenstaande ouder, één kind", "Zzp'er"}


def voorbeelden():
    uit = []
    for naam, maak in RIJEN.items():
        for x in KOLOMMEN:
            if naam == "Uitkering" and x > 25_000:
                continue
            uit.append((naam, x, maak(x)))
    for h in r.VOORBEELDEN:
        uit.append((h.naam, None, h))
    return uit


VB = voorbeelden()
VB_NU = [r.nu_huishouden(h)["netto"] for _, _, h in VB]


def vb_verschil(G):
    return [r.glp_huishouden(h, G)["netto"] - r.glp_huishouden(h, G)["kindtegoed"] - nu for (_, _, h), nu in zip(VB, VB_NU)]


VB_BASIS = vb_verschil(BASIS)
ALLEEN, OUDER, ZZP = v.ALLEEN, v.OUDER, v.ZZP
MARG_RASTER = list(range(20_000, 300_001, 2_500))


def marginaal_max(G):
    uit = {}
    for naam, maak in (("alleenstaande", ALLEEN), ("ouder", OUDER)):
        netto = [r.glp_huishouden(maak(x), G)["netto"] for x in MARG_RASTER]
        netto1 = [r.glp_huishouden(maak(x + 100), G)["netto"] for x in MARG_RASTER]
        m = [(1 - (b - a) / 100, x) for a, b, x in zip(netto, netto1, MARG_RASTER)]
        uit[naam] = max(m)
    return uit


MARG_BASIS = marginaal_max(BASIS)


# ---------------------------------------------------------------------------
# Kosten en verdeling, met het huidige stelsel vooraf uitgerekend
# ---------------------------------------------------------------------------
def bouw_cellen(punten, punten_top):
    v.PUNTEN, v.PUNTEN_TOP, v._CELLEN = punten, punten_top, None
    uit = []
    for groep, x, aantal, sits in v.cellen():
        top = (groep == "Werknemer" and x >= 200_000) or (groep == "Zzp'er" and x >= 150_000)
        for w, h, deel, extra in sits:
            nu = r.nu_huishouden(h)
            nu_eigen = nu["belasting"] if deel == 1.0 else nu["per_persoon"][0]
            uit.append((groep, v.klasse_van(x), top, aantal * w, h, deel, extra, nu_eigen, (nu["kgb"] + nu["zorgtoeslag"]) * deel))
    v.PUNTEN, v.PUNTEN_TOP, v._CELLEN = 40, 400, None
    return uit


def reken(cellen, G):
    """Totaal, verliezen van de top en per (groep, klasse): aantal, totaal, winst, verlies."""
    tot = top_verlies = 0.0
    per = {}
    for groep, klasse, top, n, h, deel, extra, nu_eigen, nu_posten in cellen:
        g = r.glp_huishouden(h, dict(G, **extra) if extra else G)
        d = nu_eigen - (g["belasting"] if deel == 1.0 else g["per_persoon"][0]) + g["kgb"] * deel - nu_posten
        tot += n * d
        c = per.setdefault((groep, klasse), [0.0, 0.0, 0.0, 0.0])
        c[0] += n
        c[1] += n * d
        if d > 0:
            c[2] += n * d
        else:
            c[3] += n * d
            if top:
                top_verlies += n * d
    return tot, top_verlies, per


GROF = bouw_cellen(8, 60)
VOL = None        # volle resolutie, pas gebouwd als het nodig is
GROF_BASIS = reken(GROF, BASIS)


def vol():
    global VOL
    if VOL is None:
        VOL = bouw_cellen(40, 400)
    return VOL


# ---------------------------------------------------------------------------
# De eisen
# ---------------------------------------------------------------------------
def toets_voorbeelden(G):
    """Eis 4, 5 en 5b op de voorbeeldhuishoudens. Geeft [(eis, omschrijving, tekort in euro)]."""
    mis = []
    for (naam, x, h), nu, basis, d in zip(VB, VB_NU, VB_BASIS, vb_verschil(G)):
        label = naam + (f" {x // 1000}k" if x else "")
        if naam in WERKEND and x and x <= 35_000 and d < -0.01 * nu - 1:
            mis.append(("4", label, -0.01 * nu - d))
        if basis >= -1:
            if d < -MARGE:
                mis.append(("5", label, -d))
            elif d < 0.5 * basis - MARGE:
                mis.append(("5b", label, 0.5 * basis - d))
        elif d < basis - MARGE:
            mis.append(("5", label, basis - d))
    return mis


def toets_klassen(per, per_basis):
    mis = []
    for sleutel, (n, tot, _, _) in per.items():
        if n < 50:
            continue
        d, basis = tot / n, per_basis[sleutel][1] / per_basis[sleutel][0]
        label = f"{sleutel[0]}, {sleutel[1]}"
        if basis >= -1:
            if d < -1:
                mis.append(("5", label, -d))
            elif d < 0.5 * basis - 1:
                mis.append(("5b", label, 0.5 * basis - d))
        elif d < basis - 1:
            mis.append(("5", label, basis - d))
    return mis


def toets_druk(G):
    mis = []
    m = marginaal_max(G)
    for wie in ("alleenstaande", "ouder"):
        if m[wie][0] >= 1.0:
            mis.append(("2", f"marginale druk {wie}", m[wie][0]))
        if m[wie][0] > MARG_BASIS[wie][0] + 0.0005:
            mis.append(("3", f"marginale druk {wie} {m[wie][0]:.1%} bij {m[wie][1] // 1000}k", m[wie][0] - MARG_BASIS[wie][0]))
    return mis, m


def stap1(wijz):
    """Een punt uit het raster: (besparing in het grove model, lijst van geschonden eisen)."""
    G = dict(BASIS, **wijz)
    mis = toets_voorbeelden(G)
    mis += toets_druk(G)[0]
    tot, _, per = reken(GROF, G)
    mis += toets_klassen(per, GROF_BASIS[2])
    return GROF_BASIS[0] - tot, mis


def _werk(wijz):
    besparing, mis = stap1(wijz)
    return wijz, besparing, [(e, o, round(t, 4)) for e, o, t in mis]


def gewijzigd(wijz):
    return {k: w for k, w in wijz.items() if abs(w - BASIS[k]) > 1e-9}


def raster(waarden):
    namen = [k for k, _, _ in KNOPPEN]
    for combo in itertools.product(*[waarden[k] for k in namen]):
        yield dict(zip(namen, combo))


def zoek(snel=False):
    grof = {k: w for k, w, _ in KNOPPEN}
    with Pool() as pool:
        uit = pool.map(_werk, list(raster(grof)), chunksize=64)
        geldig = [(b, w) for w, b, mis in uit if not mis and b > 1e6]
        ongeldig = [(b, w, mis) for w, b, mis in uit if mis and b > 1e6]
        fijn_uit = []
        if geldig and not snel:
            # verfijnen rond de beste drie punten: elke knop een stap omlaag en omhoog, binnen het bereik
            gezien = set()
            kandidaten = []
            for _, w in sorted(geldig, key=lambda bw: (-bw[0], len(gewijzigd(bw[1]))))[:3]:
                rond = {}
                for k, _, stap in KNOPPEN:
                    lo, hi = GRENZEN[k]
                    rond[k] = sorted({min(hi, max(lo, round(w[k] + s * stap, 4))) for s in (-1, 0, 1)})
                for c in raster(rond):
                    sleutel = tuple(sorted(c.items()))
                    if sleutel not in gezien:
                        gezien.add(sleutel)
                        kandidaten.append(c)
            fijn_uit = pool.map(_werk, kandidaten, chunksize=64)
            geldig += [(b, w) for w, b, mis in fijn_uit if not mis and b > 1e6]
    return len(uit), len(fijn_uit), geldig, ongeldig, uit


def kies(geldig, aantal=3):
    """De beste sets: grootste besparing, bij (bijna) gelijke stand de minste knoppen. Sets die alleen in
    de laatste tientallen miljoenen verschillen, tellen als gelijk."""
    uit, gezien = [], []
    for b, w in sorted(geldig, key=lambda bw: (-round(bw[0] / 5e7), len(gewijzigd(bw[1])), -bw[0])):
        knoppen = tuple(sorted(gewijzigd(w)))
        if knoppen in gezien:
            continue
        gezien.append(knoppen)
        uit.append(w)
        if len(uit) == aantal:
            break
    return uit


# ---------------------------------------------------------------------------
# Stap 2 en de volledige toets van een set
# ---------------------------------------------------------------------------
def extra_dag_minimum(G):
    ed = laad("extra_dag")
    oud = ed.r.GLP_OVERGANG
    ed.r.GLP_OVERGANG = dict(G, garantie=True)      # extra_dag zet de garantie zelf uit
    try:
        uit = []
        for naam, d0, d1, kids, maak in ed.VOORBEELDEN:
            u = ed.uitkomst(maak, d0, d1, kids)
            uit.append((u["glp"]["netto"] / (ed.WEKEN * (d1 - d0)), naam))
    finally:
        ed.r.GLP_OVERGANG = oud
    return min(uit)


def toets_volledig(G, basis_vol):
    tot, top_verlies, per = reken(vol(), G)
    mis = toets_voorbeelden(G)
    druk_mis, druk = toets_druk(G)
    mis += druk_mis + toets_klassen(per, basis_vol[2])
    if tot >= basis_vol[0]:
        mis.append(("1", "niet goedkoper dan de werkhypothese", tot - basis_vol[0]))
    if top_verlies <= basis_vol[1]:
        mis.append(("5a", "de top verliest niet minder", basis_vol[1] - top_verlies))
    dag = extra_dag_minimum(G)
    if dag[0] <= 0:
        mis.append(("2", f"extra werkdag levert niets op: {dag[1]}", -dag[0]))
    ow, oz = v.omslagpunt(ALLEEN, G), v.omslagpunt(ZZP, G)
    if ow is not None and oz is not None and oz < ow - 15_000:
        mis.append(("6", f"omslagpunt zzp'er {oz} tegen werknemer {ow}", ow - 15_000 - oz))
    return dict(totaal=tot, top_verlies=top_verlies, per=per, mis=mis, druk=druk, dag=dag, omslag=(ow, oz))


def smaken(wijz, basis_vol):
    """Stap 2: de zorgbijdrage die de top het meest ontziet binnen de besparing van stap 1."""
    zonder = reken(vol(), dict(BASIS, **wijz))
    besparing = basis_vol[0] - zonder[0]
    opties = []
    for naam, z in ZORG:
        G = dict(BASIS, **wijz, **z)
        tot, top_verlies, _ = reken(vol(), G)
        opties.append((naam, z, tot, top_verlies))
    uit = {}
    for smaak, ruimte in (("alles naar de top", besparing), ("helft naar de top, helft naar het tekort", besparing / 2)):
        past = [o for o in opties if o[2] - zonder[0] <= ruimte - 1e6 or not o[1]]
        uit[smaak] = max(past, key=lambda o: o[3])       # kleinste verlies voor de top
    return besparing, uit


# ---------------------------------------------------------------------------
# Uitvoer
# ---------------------------------------------------------------------------
NAMEN = dict(korting="Algemene korting (euro)", korting_afbouw_vanaf="Afbouw algemene korting vanaf (euro)",
             korting_afbouw="Afbouw algemene korting", werkkorting_max="Werkkorting maximum (euro)",
             werkkorting_afbouw_vanaf="Afbouw werkkorting vanaf (euro)", werkkorting_afbouw="Afbouw werkkorting",
             toptarief_grens="Grens toptarief (euro)", mkb_rest="Mkb-winstvrijstelling boven 50.000 euro winst, rest")


def waarde(k, w):
    if k in ("korting_afbouw", "werkkorting_afbouw"):
        return f"{w * 100:g}%".replace(".", ",")
    if k == "mkb_rest":
        return f"{w:.0%}"
    return f"{w:,.0f}".replace(",", ".")


def knoppentabel(wijz, zorgnaam):
    print("| Knop | Werkhypothese | Deze set |")
    print("| --- | --- | --- |")
    for k, _, _ in KNOPPEN:
        nieuw = waarde(k, wijz[k])
        oud = waarde(k, BASIS[k])
        print(f"| {NAMEN[k]} | {oud} | {nieuw if nieuw == oud else '**' + nieuw + '**'} |")
    print(f"| Zorgbijdrage boven 150.000 euro | 4,85% | {zorgnaam if zorgnaam == '4,85% (nu)' else '**' + zorgnaam + '**'} |")
    print("| Basistarief | 35,75% en 37,56% | ongewijzigd |")


def voorbeeldtabel(G):
    d = dict(zip([(n, x) for n, x, _ in VB], vb_verschil(G)))
    b = dict(zip([(n, x) for n, x, _ in VB], VB_BASIS))
    print("| Huishouden | " + " | ".join(f"{x:,}".replace(",", ".") for x in KOLOMMEN) + " |")
    print("| --- |" + " --- |" * len(KOLOMMEN))
    for naam in RIJEN:
        cellen = []
        for x in KOLOMMEN:
            if (naam, x) not in d:
                cellen.append("")
                continue
            nieuw, oud = v.eur(d[(naam, x)]), v.eur(b[(naam, x)])
            cellen.append(nieuw if nieuw == oud else f"{nieuw} (was {oud})")
        print(f"| {naam} | " + " | ".join(cellen) + " |")


def klassentabel(per, per_basis):
    tot_verlies = sum(c[3] for c in per.values())
    print("| Inkomensklasse | Personen | Gemiddelde verandering | In de werkhypothese | Totaal (mln) | Aandeel in alle verliezen |")
    print("| --- | --- | --- | --- | --- | --- |")
    for _, _, naam in v.KLASSEN:
        n = sum(c[0] for (g, k), c in per.items() if k == naam)
        tot = sum(c[1] for (g, k), c in per.items() if k == naam)
        verlies = sum(c[3] for (g, k), c in per.items() if k == naam)
        basis = sum(c[1] for (g, k), c in per_basis.items() if k == naam)
        print(f"| {naam} | {v.aantal(n)} | {v.eur(tot / n)} | {v.eur(basis / n)} | {v.mln(tot)} | {v.pct(verlies / tot_verlies)} |")


def midden(per, per_basis):
    sleutels = [s for s in per if s[1] == "50.000 tot 80.000"]
    n = sum(per[s][0] for s in sleutels)
    return sum(per[s][1] for s in sleutels) / n, sum(per_basis[s][1] for s in sleutels) / n


def rapport_set(nr, wijz, basis_vol):
    besparing, sm = smaken(wijz, basis_vol)
    resultaat = []
    print(f"\n### Set {nr}\n")
    for smaak, (zorgnaam, z, tot, top_verlies) in sm.items():
        G = dict(BASIS, **wijz, **z)
        t = toets_volledig(G, basis_vol)
        geldig = not t["mis"]
        print(f"**Set {nr}, {smaak}.** " + ("Voldoet aan alle eisen." if geldig else "Voldoet niet: "
              + "; ".join(sorted({f"eis {e} ({o})" for e, o, _ in t["mis"]})) + "."))
        print()
        knoppentabel(wijz, zorgnaam)
        naar_top = (basis_vol[1] - t["top_verlies"]) * -1
        naar_top = t["top_verlies"] - basis_vol[1]
        print(f"\n- Netto kosten stelsel: {v.mld(t['totaal'])} miljard per jaar, {v.mld(t['totaal'] - basis_vol[0])} ten opzichte van de werkhypothese ({v.mld(basis_vol[0])}).")
        print(f"- De knoppen besparen {v.mld(besparing)} miljard. Daarvan gaat {v.mln(naar_top)} miljoen naar een kleinere bijdrage van de top en {v.mln(basis_vol[0] - t['totaal'])} miljoen naar een lager tekort.")
        print(f"- Verlies van de top: {v.mln(t['top_verlies'])} miljoen (was {v.mln(basis_vol[1])}).")
        ow, oz = t["omslag"]
        f = lambda x: "geen" if x is None else f"{x:,}".replace(",", ".")
        print(f"- Omslagpunt werknemer {f(ow)} euro, zzp'er {f(oz)} euro.")
        d = t["druk"]
        print(f"- Hoogste marginale druk: alleenstaande {d['alleenstaande'][0]:.0%} bij {d['alleenstaande'][1] // 1000}.000 euro, "
              f"ouder {d['ouder'][0]:.0%} bij {d['ouder'][1] // 1000}.000 euro. "
              + ("Haalt ook 55% en 58%." if d['alleenstaande'][0] <= 0.55 and d['ouder'][0] <= 0.58 else "Haalt de 55% en 58% uit de oorspronkelijke eis niet, net als de werkhypothese."))
        print(f"- Een extra werkdag levert in elk voorbeeld iets op; het minst {v.eur(t['dag'][0])} euro per dag.")
        m, mb = midden(t["per"], basis_vol[2])
        print(f"- Middeninkomens tussen 50.000 en 80.000 euro gaan er gemiddeld {v.eur(m)} euro per jaar op vooruit; in de werkhypothese was dat {v.eur(mb)}.")
        print()
        klassentabel(t["per"], basis_vol[2])
        print()
        voorbeeldtabel(G)
        print()
        resultaat.append(dict(set=nr, smaak=smaak, geldig=geldig, knoppen={k: wijz[k] for k, _, _ in KNOPPEN},
                              gewijzigd=gewijzigd(wijz), zorgbijdrage=dict(naam=zorgnaam, **z),
                              kosten_mld=round(t["totaal"] / 1e9, 3), besparing_knoppen_mld=round(besparing / 1e9, 3),
                              verlies_top_mln=round(t["top_verlies"] / 1e6), omslagpunt_werknemer=ow, omslagpunt_zzp=oz,
                              marginale_druk=dict(alleenstaande=round(d["alleenstaande"][0], 4), ouder=round(d["ouder"][0], 4)),
                              geschonden=[dict(eis=e, wat=o) for e, o, _ in t["mis"]]))
    return resultaat


if __name__ == "__main__":
    snel = "--snel" in sys.argv
    n_grof, n_fijn, geldig, ongeldig, alles = zoek(snel)
    basis_vol = reken(vol(), BASIS)
    if MARGE > 1:
        print(f"Met marge: bij eis 5 en 5b telt een verschil tot {MARGE:.0f} euro per jaar per voorbeeldhuishouden als gelijk.\n")
    print(f"Raster: {n_grof} punten grof en {n_fijn} fijn. Geldig en goedkoper: {len(geldig)}. "
          f"Werkhypothese: {v.mld(basis_vol[0])} miljard per jaar, verlies van de top {v.mln(basis_vol[1])} miljoen.")
    # waarop stranden de punten die wel geld besparen?
    telling = {}
    for b, w, mis in ongeldig:
        for e in {e for e, _, _ in mis}:
            telling[e] = telling.get(e, 0) + 1
    print("Punten die geld besparen maar een eis schenden: " + str(len(ongeldig)) + ". Per eis: "
          + ", ".join(f"eis {e}: {n}" for e, n in sorted(telling.items())) + ".")
    uitvoer = dict(bron="rekenhulp/zoek_verdeling.py", werkhypothese_kosten_mld=round(basis_vol[0] / 1e9, 3),
                   werkhypothese_verlies_top_mln=round(basis_vol[1] / 1e6), raster=dict(grof=n_grof, fijn=n_fijn),
                   knoppen={k: w for k, w, _ in KNOPPEN}, sets=[])
    if geldig:
        for nr, wijz in enumerate(kies(geldig), 1):
            uitvoer["sets"] += rapport_set(nr, wijz, basis_vol)
    else:
        # geen geldige set: alleen de zorgbijdrage verlagen, en de dichtstbijzijnde ongeldige set tonen
        print("\nGeen enkel punt in het raster bespaart geld zonder een eis te schenden.")
        if ongeldig:
            licht = lambda bwm: (len({e for e, _, _ in bwm[2]}), sum(t for _, _, t in bwm[2] if t > 1) / max(bwm[0], 1) * 1e6)
            b, w, mis = min(ongeldig, key=licht)
            print(f"\n### Dichtstbijzijnde ongeldige set\n\nBespaart {v.mld(b)} miljard, maar strandt op: "
                  + "; ".join(f"eis {e}: {o} ({round(t)} euro)" for e, o, t in sorted(mis, key=lambda m: -m[2])[:8]) + ".\n")
            knoppentabel(w, "4,85% (nu)")
            uitvoer["dichtstbijzijnde_ongeldige"] = dict(knoppen=w, besparing_mld=round(b / 1e9, 3),
                                                         geschonden=[dict(eis=e, wat=o, tekort=t) for e, o, t in mis])
    uitvoer["marge_euro"] = MARGE
    naam_json = "zoek_verdeling.json" if MARGE <= 1 else f"zoek_verdeling_marge{MARGE:.0f}.json"
    # de gekozen set tegen dezelfde eisen
    tg = toets_volledig(dict(BASIS, **GEKOZEN), basis_vol)
    print("\n### De gekozen set (18 november 2026)\n")
    print(("Voldoet aan alle eisen." if not tg["mis"] else "Voldoet niet: " + "; ".join(sorted({f"eis {e} ({o})" for e, o, _ in tg["mis"]})) + ".")
          + f" Netto kosten {v.mld(tg['totaal'])} miljard ({v.mld(tg['totaal'] - basis_vol[0])} ten opzichte van de werkhypothese), "
          f"verlies van de top {v.mln(tg['top_verlies'])} miljoen (was {v.mln(basis_vol[1])}), omslagpunt werknemer {tg['omslag'][0]} en zzp'er {tg['omslag'][1]} euro.")
    uitvoer["gekozen"] = dict(knoppen=GEKOZEN, geldig=not tg["mis"], kosten_mld=round(tg["totaal"] / 1e9, 3),
                              verlies_top_mln=round(tg["top_verlies"] / 1e6), geschonden=[dict(eis=e, wat=o) for e, o, _ in tg["mis"]])
    with open(os.path.join(HIER, naam_json), "w") as f:
        json.dump(uitvoer, f, ensure_ascii=False, indent=1)
    print(f"\nGeschreven: rekenhulp/{naam_json}")
