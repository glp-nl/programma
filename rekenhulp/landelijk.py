"""Landelijk model (prototype): wat kost het nieuwe belastingstelsel voor heel Nederland?

Werkwijze: voor elke cel uit CBS-tabel 83932NED (huishoudtype x inkomensklasse, 2025) zoeken we het
brutoloon waarbij de rekenhulp in het huidige stelsel het besteedbaar inkomen van het CBS geeft. Daarna
rekenen we het GLP-stelsel door en tellen we het verschil op, gewogen met het aantal huishoudens.

Ijking: de inkomens zijn geschaald zodat de box 1-opbrengst nu circa 138 miljard is (CBS: 147 miljard
loon- en inkomensheffing in 2025, inclusief box 2 en 3). De zorgtoeslag komt dan uit op 4,9 miljard
(werkelijk circa 6,5): het model mist nog lage inkomens. Gedragseffecten zitten er niet in.

Gebruik: python3 landelijk.py            (vanuit de map rekenhulp)
Bron: https://opendata.cbs.nl/ODataApi/odata/83932NED
"""
import json, sys, importlib.util

import os
HIER = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('r', os.path.join(HIER, 'rekenhulp.py'))
r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
P, H = r.Persoon, r.Huishouden

INFL = 1.04 * 0.85  # geijkt op box 1-opbrengst
ZORGPREMIE = 1_900     # nominale zorgpremie per volwassene per jaar; zit in CBS-besteedbaar, niet in de rekenhulp
UITKERING_GRENS = 18_000  # besteedbaar per volwassene hieronder: vooral uitkering of studie, geen werkkorting
AOW_ALLEEN, AOW_PAAR = 20_929, 14_500
EV = 0.15              # aanname: aandeel eenverdieners onder paren onder de AOW-leeftijd
KLASSEN = ['A028632', 'A028633', 'A028634', 'A028635', 'A028636', 'A043958', 'A028662', 'A028664']
TYPES = {'A043011': 'alleen_jong', 'A043012': 'alleen_aow', '1017790': 'paar_jong', '1017800': 'paar_aow',
         '1017810': 'paar_kind', '1050195': 'eenouder', '1017880': 'paar_volw_kind',
         '1050200': 'eenouder_volw_kind', '1050220': 'overig'}

def kinderen(pers, volw):
    return [3, 8, 14, 6, 11][:max(1, round(pers - volw))]

def samenstellingen(t, pers):
    """(gewicht, aantal volwassenen, functie s -> Huishouden)."""
    if t == 'alleen_aow':
        return [(1, 1, lambda s, uk: H('x', [P(aow=AOW_ALLEEN, pensioen=max(0, s - AOW_ALLEEN), aow_leeftijd=True)]))]
    if t == 'paar_aow':
        def f(s, uk):
            pen = max(0, s - 2 * AOW_PAAR)
            return H('x', [P(aow=AOW_PAAR, pensioen=pen * .7, aow_leeftijd=True), P(aow=AOW_PAAR, pensioen=pen * .3, aow_leeftijd=True)])
        return [(1, 2, f)]
    def p(b, uk):
        return P(pensioen=b) if uk else P(loon=b)
    if t == 'alleen_jong':
        return [(1, 1, lambda s, uk: H('x', [p(s, uk)]))]
    if t == 'eenouder':
        return [(1, 1, lambda s, uk: H('x', [p(s, uk)], kinderen=kinderen(pers, 1)))]
    if t == 'eenouder_volw_kind':
        return [(1, 2, lambda s, uk: H('x', [p(s * .7, uk), p(s * .3, uk)]))]
    if t in ('paar_volw_kind', 'overig'):
        return [(1, 3, lambda s, uk: H('x', [p(s * .5, uk), p(s * .3, uk), p(s * .2, uk)]))]
    kids = kinderen(pers, 2) if t == 'paar_kind' else []
    return [(EV, 2, lambda s, uk: H('x', [p(s, uk), P()], kinderen=kids)),
            (1 - EV, 2, lambda s, uk: H('x', [p(s * 2 / 3, uk), p(s / 3, uk)], kinderen=kids))]

def zoek(f, doel, uk):
    lo, hi = 0.0, 5e6
    for _ in range(60):
        mid = (lo + hi) / 2
        if r.nu_huishouden(f(mid, uk))['netto'] < doel: lo = mid
        else: hi = mid
    return (lo + hi) / 2

d = json.load(open(os.path.join(HIER, 'data', 'cbs-83932NED-besteedbaar-2025.json')))['value']
cellen, overgeslagen = [], 0
for x in d:
    t = TYPES.get(x['KenmerkenVanHuishoudens'].strip()); k = x['Inkomensklassen'].strip()
    if not t or k not in KLASSEN or not x['ParticuliereHuishoudens_1']:
        continue
    n = x['ParticuliereHuishoudens_1'] * 1000; best = (x['GemiddeldInkomen_4'] or 0) * 1000 * INFL
    if best < 5000:
        overgeslagen += n; continue
    for w, volw, f in samenstellingen(t, x['PersonenPerHuishouden_2'] or 0):
        doel = best + ZORGPREMIE * volw
        uk = t not in ('alleen_aow', 'paar_aow') and doel / volw < UITKERING_GRENS
        s = zoek(f, doel, uk)
        cellen.append((t, n * w, f(s, uk)))

def som(G):
    tot = dict(n=0, bel=0, zt=0, kgb=0, kosten=0)
    pt = {}
    for t, n, h in cellen:
        nu = r.nu_huishouden(h); g = r.glp_huishouden(h, G)
        k = g['netto'] - g.get('kindtegoed', 0) - g.get('garantie', 0) - nu['netto']
        tot['n'] += n; tot['bel'] += n * nu['belasting']; tot['zt'] += n * nu['zorgtoeslag']; tot['kgb'] += n * nu['kgb']; tot['kosten'] += n * k
        pt[t] = pt.get(t, 0) + n * k
    return tot, pt

if __name__ == '__main__':
    print(f"huishoudens in model: {sum(c[1] for c in cellen)/1e6:.2f} mln, overgeslagen (besteedbaar < 5.000): {overgeslagen/1e6:.2f} mln")
    for naam, G in [('GLP na 8 jaar, zonder garantie', dict(r.GLP_OVERGANG, garantie=False)), ('GLP eindbeeld', r.GLP_EIND)]:
        tot, pt = som(G)
        print(f"\n== {naam}")
        print(f"controle belasting box 1 nu: {tot['bel']/1e9:.0f} mld (CBS loon- en inkomensheffing 2025: 147, incl. box 2 en 3)")
        print(f"controle zorgtoeslag nu: {tot['zt']/1e9:.1f} mld (bekend: circa 6,5)")
        print(f"controle kindgebonden budget nu: {tot['kgb']/1e9:.1f} mld")
        print(f"KOSTEN STELSEL: {tot['kosten']/1e9:+.1f} mld")
        for t, v in sorted(pt.items(), key=lambda kv: -kv[1]):
            print(f"   {t:20} {v/1e9:+.1f} mld")
