#!/usr/bin/env python3
"""Rekenhulp GLP: wat betekent het plan voor een huishouden?

Vergelijkt het besteedbaar inkomen per jaar:
  - nu (regels 2026),
  - GLP na acht jaar (drie schijven zoals nu, drie kortingen en een kindbedrag, hypotheekrenteaftrek op bestaande hypotheken voor 40% afgebouwd),
  - GLP eindbeeld (zelfde tarieven, aftrekposten volledig weg; lagere tarieven pas als het tekort onder 1% zit).

Dit is geen doorrekening. Het is een open rekenvoorbeeld met versimpelingen,
die allemaal in README.md staan. Alle parameters staan bovenaan, met bron.

Gebruik:
  python3 rekenhulp.py                 # de voorbeeldhuishoudens
  python3 rekenhulp.py --markdown      # zelfde, als markdown-tabel
  python3 rekenhulp.py --json mijn.json  # je eigen huishouden (zie voorbeeld.json)
"""
import argparse
import json
from dataclasses import dataclass, field, replace
from typing import List, Optional

# ---------------------------------------------------------------------------
# Parameters 2026 (bron: Belastingdienst, Dienst Toeslagen, SVB; zie README)
# ---------------------------------------------------------------------------
NU = dict(
    schijf1_grens=38_883, schijf2_grens=78_426,
    tarief1=0.3575, tarief2=0.3756, tarief3=0.4950,
    tarief1_aow=0.1785,                      # AOW-gerechtigden betalen geen AOW-premie
    ahk_max=3_115, ahk_afbouw_vanaf=29_736, ahk_afbouw=0.06398,
    ahk_max_aow=1_556, ahk_afbouw_aow=0.03196,  # bouwt af tot 0 bij 78.426
    ouderenkorting=2_067, ouderenkorting_grens=46_002, ouderenkorting_afbouw=0.15,
    alleenstaande_ouderenkorting=540,
    iack_vanaf=6_239, iack_pct=0.1145, iack_max=3_032,  # combinatiekorting, kind < 12
    zelfstandigenaftrek=1_200, mkb_vrijstelling=0.127,
    aftrek_max_tarief=0.3756,                 # aftrekbeperking HRA en mkb-vrijstelling
    eigenwoningforfait=0.0035,
    zorgtoeslag_max_alleen=1_548, zorgtoeslag_max_partners=2_952,
    zorgtoeslag_drempel=29_736, zorgtoeslag_afbouw=0.1373,
    kgb_per_kind=2_580, kgb_12_15=724, kgb_16_17=964, kgb_alo_kop=3_416,
    kgb_grens_alleen=29_736, kgb_grens_partners=39_141, kgb_afbouw=0.076,
    kinderbijslag_0_5=1_180, kinderbijslag_6_11=1_433, kinderbijslag_12_17=1_686,
)

# GLP-varianten. Tarief en korting zijn de voorbeeldgetallen uit punt 1;
# de echte bedragen volgen uit een doorrekening.
GLP_OVERGANG = dict(
    naam="GLP na 8 jaar",
    # Werkhypothese november 2026 (punt 1): drie schijven zoals nu, drie kortingen, waarvan twee afbouwen,
    # geen toeslagen en geen aftrekposten. Doorgerekend met landelijk.py: circa 3,8 miljard.
    tarief_laag=0.3575,     # eerste schijf, zoals nu ...
    grens_laag=38_883,      # ... tot 38.883 euro
    tarief=0.3756,          # tweede schijf, zoals nu
    korting=3_770,          # algemene korting per volwassene (vervangt ook de zorgtoeslag) ...
    korting_afbouw=0.085,   # ... bouwt vanaf 31.000 euro met 8,5% af (besluit 18 nov 2026, set 1 uit
    korting_afbouw_vanaf=31_000,  # zoek_verdeling.py; was 8% vanaf 30.000) ...
    korting_afbouw_vloer=0, # ... tot nul, zoals de huidige algemene heffingskorting
    alleen_extra=800,       # wie alleen woont: 800 euro extra algemene korting, bouwt niet af; betaald uit
                            #     een lagere korting voor iedereen (4.000 naar 3.770), dus kostenneutraal
    zorgdeel=1_500,         # deel van de korting dat de zorgtoeslag vervangt (de helft van de huidige
                            #     maximale zorgtoeslag voor partners); wordt altijd uitbetaald, ook
                            #     aan een partner zonder inkomen
    werkkorting_pct=0.30,   # werkkorting: 30% van het arbeidsinkomen ...
    werkkorting_max=5_250,  # ... tot maximaal 5.250 euro (besluit 18 nov 2026, set 1; was 5.400) ...
    werkkorting_afbouw=0.07,       # ... en bouwt vanaf 47.500 euro met 7% af (besluit 18 nov 2026, set 1; was 45.000
    werkkorting_afbouw_vanaf=47_500,  # sinds variant e van 16 nov), zodat modale werkenden er niet structureel op achteruitgaan
    ondernemerskorting=1_000,  # zzp'er met urencriterium: 1.000 euro korting in plaats van de zelfstandigenaftrek
                               #     (besluit 16 nov 2026, variant e)
    toptarief_grens=80_000, # derde schijf boven 80.000 euro ...
    toptarief=0.495,        # ... gelijk aan het huidige toptarief; blijft zo tot de begroting sluit
    ouderkorting=3_000,     # werkende ouder met kind onder 12 (minstverdienende partner of alleenstaande ouder); vervangt de combinatiekorting.
    ouderkorting_pct=0.25,  # Besluit 16 nov 2026 (variant E): groeit mee met het arbeidsinkomen, 25% boven 15.000 euro,
    ouderkorting_vanaf=15_000,  # tot maximaal 3.000 euro, zodat een extra werkdag ook voor lage inkomens loont
    kindbedrag=2_250,       # vervangt het kindgebonden budget, altijd uitbetaald (Deens model)
    kindbedrag_12plus=1_500,# extra per kind van 12 tot 18
    alo_bedrag=4_500,       # extra voor alleenstaande ouders
    kind_afbouw_grens=30_000,  # boven 30.000 euro (hoogste inkomen in het huishouden) ...
    kind_afbouw=0.06,          # ... daalt het kindbedrag met 6 cent per euro (hoger bedrag voor lage inkomens, zodat eenverdieners minder inleveren) ...
    kind_vloer=0,              # ... tot nul, zoals het kindgebonden budget nu
    korting_partner_kind=3_000,  # partner zonder inkomen met een minderjarig kind: 3.000 euro uitbetaald
    aow_premie_gat=0.179,   # AOW'ers betalen geen AOW-premie: 17,9 procentpunt minder ...
    premiegrens=38_883,     # ... over het inkomen tot de premiegrens, net als nu
    aow_bijdrage=0.10,      # tijdelijke AOW-bijdrage van gepensioneerden (tot de begroting sluit): 10% ...
    aow_bijdrage_vrij=30_000,  # ... over het inkomen tussen 30.000 euro en de premiegrens
    ouderenkorting=1_200,   # aanname: kleinere ouderenkorting blijft, zodat AOW'ers er niet op achteruitgaan
    zorgbijdrage_grens=150_000,  # boven 150.000 euro: zorgbijdrage zonder maximum
    zorgbijdrage_pct=0.0485,     # zelfde percentage als de huidige bijdrage voor zelfstandigen
    zorgbijdrage_max=5_000,      # hooguit 5.000 euro per persoon per jaar (besluit 18 nov 2026, set 1), zodat niet
                                 #     een kleine groep de rekening draagt; bereikt bij ruim 253.000 euro
    hra_rest=1 - 6 * 0.025 / 0.3756,  # punt 13: bestaande hypotheken, vanaf jaar 3 aftrektarief 2,5 procentpunt per jaar lager;
                            #     na acht jaar is nog 60% over. Nieuwe hypotheken krijgen geen aftrek (niet in de voorbeelden)
    mkb_rest=0.5,           # punt 6: mkb-winstvrijstelling stap voor stap weg boven de grens ...
    mkb_klein_grens=50_000, # ... maar over de eerste 50.000 euro winst blijft hij volledig,
                            #     zodat zzp'ers met een kleine winst er niet op achteruitgaan
    btw_horeca_stijging=1.21 / 1.09 - 1,
    garantie=True,          # punt 2: overgangsgarantie, niemand netto minder dan in het oude stelsel
)
# Hypotheek in de tijd. De voorbeelden geven de rente en de WOZ-waarde van 2026. Wie aflost, betaalt elk jaar
# minder rente, en dus valt er minder aftrek te verliezen. Alles in prijzen van 2026. Bronnen in README.md.
HYPOTHEEK = dict(
    basisjaar=2026,
    jaar_acht=2035,          # ons pad begint in 2028 (punt 6); na acht jaar is het 2035
    jaar_eind=2044,          # afbouw vanaf jaar 3 (2030), vijftien stappen van 2,5 procentpunt: aftrek weg in 2044
    looptijd=30,
    rente_bestaand=0.0289,   # ECB/DNB, gemiddelde rente op uitstaande woninghypotheken in Nederland, september 2026
    rente_nieuw=0.0390,      # idem, nieuw afgesloten, september 2026
    woz_groei=0.038,         # CBS, gemiddelde WOZ-waarde 2005 tot 2026: 200.000 naar 438.000 euro, 3,8% per jaar
    huur_groei=0.0277,       # CBS, gemiddelde huurverhoging 2006 tot 2026 (gevoeligheid: forfait volgt de huren)
    inflatie=0.023,          # ministerie van Financien, zelfde aanname als schuldpad.py
    hillen_2026=0.7187,      # aftrek bij geen of kleine eigenwoningschuld: deel van het forfait boven de rente
    hillen_stap=0.048,       #     dat wordt weggestreept; daalt 4,8 procentpunt per jaar, nul in 2041
    aftrek_jaren=30,         # renteaftrek hooguit dertig jaar; leningen van voor 2001 tellen vanaf 2001
)

# Eindbeeld: alle aftrekposten weg. Lagere tarieven en twee schijven komen pas als het tekort onder
# de 1% zit; die zitten hier bewust niet in, omdat ze afhangen van de ruimte op dat moment.
GLP_EIND = dict(GLP_OVERGANG, naam="GLP eindbeeld", garantie=False, hra_rest=0.0, mkb_rest=0.0)


@dataclass
class Persoon:
    loon: float = 0           # bruto loon per jaar
    winst: float = 0          # winst uit onderneming (zzp)
    urencriterium: bool = False
    aow: float = 0            # bruto AOW per jaar
    pensioen: float = 0       # aanvullend pensioen per jaar
    aow_leeftijd: bool = False


@dataclass
class Huishouden:
    naam: str
    personen: List[Persoon]
    kinderen: List[int] = field(default_factory=list)  # leeftijden
    hypotheekrente: float = 0
    woz: float = 0
    huurtoeslag: float = 0     # wat je nu krijgt; blijft in de overgang als woonbudget
    horeca_uitgaven: float = 0  # uit eten, hotels, bloemen per jaar
    toelichting: str = ""
    hypotheek_start: int = 2026        # jaar van afsluiten; 2026 is net gekocht, de voorzichtige aanname
    hypotheek_vorm: str = "annuiteit"  # of "aflossingsvrij"
    hillen: float = 1.0                # deel van het forfait boven de rente dat wordt weggestreept (2026: afgerond alles)


# ---------------------------------------------------------------------------
# Huidig stelsel 2026
# ---------------------------------------------------------------------------
def box1_belasting(inkomen, aow):
    p = NU
    t1 = p["tarief1_aow"] if aow else p["tarief1"]
    b = min(inkomen, p["schijf1_grens"]) * t1
    b += max(0, min(inkomen, p["schijf2_grens"]) - p["schijf1_grens"]) * p["tarief2"]
    b += max(0, inkomen - p["schijf2_grens"]) * p["tarief3"]
    return b


# Arbeidskorting 2026 in stappen: (bovengrens, korting aan het begin van de stap, percentage over het meerdere).
# Staat als tabel, zodat de rekenhulp op de website (assets/rekenhulp.js) dezelfde getallen gebruikt.
ARBEIDSKORTING = [(11_965, 0, 0.08324), (25_845, 996, 0.31009), (45_592, 5_300, 0.0195), (132_920, 5_685, -0.0651)]


def arbeidskorting(a, aow):
    if a <= 0:
        return 0
    k, onder = 0, 0
    for grens, basis, pct in ARBEIDSKORTING:
        if a <= grens:
            k = basis + pct * (a - onder)
            break
        onder = grens
    return k / 2 if aow else k   # AOW-tabel is ongeveer de helft


def nu_persoon(p: Persoon, jongste_kind: Optional[int], alleenstaand: bool,
               hra_aftrek: float, iack_recht: bool = True):
    P = NU
    arbeid = p.loon + p.winst
    winst_belastbaar = p.winst
    aftrek_beperkt = 0.0
    if p.winst > 0:
        if p.urencriterium:
            winst_belastbaar -= P["zelfstandigenaftrek"]
        mkb = P["mkb_vrijstelling"] * max(0, winst_belastbaar)
        winst_belastbaar -= mkb
        aftrek_beperkt += mkb
    aftrek_beperkt += max(0, hra_aftrek)
    inkomen = p.loon + winst_belastbaar + p.aow + p.pensioen - hra_aftrek
    bruto_belasting = box1_belasting(max(0, inkomen), p.aow_leeftijd)
    # aftrekbeperking: aftrek in de derde schijf telt maar tegen 37,56%
    voor_aftrek = inkomen + aftrek_beperkt
    in_schijf3 = min(aftrek_beperkt, max(0, voor_aftrek - P["schijf2_grens"]))
    bruto_belasting += in_schijf3 * (P["tarief3"] - P["aftrek_max_tarief"])

    if p.aow_leeftijd:
        ahk = max(0, P["ahk_max_aow"] - P["ahk_afbouw_aow"] * max(0, inkomen - P["ahk_afbouw_vanaf"]))
        ok = max(0, P["ouderenkorting"] - P["ouderenkorting_afbouw"] * max(0, inkomen - P["ouderenkorting_grens"]))
        aok = P["alleenstaande_ouderenkorting"] if alleenstaand else 0
        extra = ok + aok
    else:
        ahk = max(0, P["ahk_max"] - P["ahk_afbouw"] * max(0, inkomen - P["ahk_afbouw_vanaf"]))
        extra = 0
    ak = arbeidskorting(arbeid, p.aow_leeftijd)
    iack = 0
    if iack_recht and jongste_kind is not None and jongste_kind < 12 and arbeid > P["iack_vanaf"]:
        iack = min(P["iack_max"], P["iack_pct"] * (arbeid - P["iack_vanaf"]))
    kortingen = ahk + ak + extra + iack
    belasting = max(0, bruto_belasting - kortingen)  # versimpeld: kortingen niet uitbetaald
    bruto = p.loon + p.winst + p.aow + p.pensioen
    return bruto, belasting, inkomen


def kinderbijslag(kinderen):
    P = NU
    t = 0
    for k in kinderen:
        if k < 6:
            t += P["kinderbijslag_0_5"]
        elif k < 12:
            t += P["kinderbijslag_6_11"]
        elif k < 18:
            t += P["kinderbijslag_12_17"]
    return t


def eigenwoningpost(h: Huishouden):
    """Aftrekbare rente min het eigenwoningforfait. Positief is aftrek. Is het forfait hoger dan de rente,
    dan is het een bijtelling, voor zover de aftrek bij geen of kleine eigenwoningschuld die niet wegstreept."""
    saldo = h.hypotheekrente - NU["eigenwoningforfait"] * h.woz
    return saldo if saldo >= 0 else saldo * (1 - h.hillen)


def restschuld(jaren, rente, looptijd):
    """Deel van een annuiteitenlening dat na een aantal jaren nog openstaat."""
    jaren = min(max(jaren, 0), looptijd)
    return (1 - (1 + rente) ** -(looptijd - jaren)) / (1 - (1 + rente) ** -looptijd)


def hypotheek_in_jaar(h: Huishouden, jaar, forfait_groei=None):
    """Hetzelfde huishouden in een later jaar, in prijzen van 2026: de rente daalt met de aflossing en de
    inflatie, de WOZ-waarde stijgt, de aftrek bij geen of kleine schuld bouwt af zoals nu in de wet staat,
    en na dertig jaar vervalt de renteaftrek. Inkomen, tarieven en kortingen blijven gelijk."""
    H = HYPOTHEEK
    t = jaar - H["basisjaar"]
    if t <= 0 or not (h.hypotheekrente or h.woz):
        return h
    start = h.hypotheek_start
    if h.hypotheek_vorm == "aflossingsvrij":
        deel = 1.0
    else:
        i = H["rente_nieuw"] if start >= 2022 else H["rente_bestaand"]
        deel = restschuld(jaar - start, i, H["looptijd"]) / restschuld(H["basisjaar"] - start, i, H["looptijd"])
    if jaar >= max(start, 2001) + H["aftrek_jaren"]:
        deel = 0.0
    groei = H["woz_groei"] if forfait_groei is None else forfait_groei
    return replace(h, hypotheekrente=h.hypotheekrente * deel / (1 + H["inflatie"]) ** t,
                   woz=h.woz * ((1 + groei) / (1 + H["inflatie"])) ** t,
                   hillen=max(0.0, H["hillen_2026"] - H["hillen_stap"] * t))


def nu_huishouden(h: Huishouden, eigenwoning=None):
    P = NU
    alleen = len(h.personen) == 1
    jongste = min(h.kinderen) if h.kinderen else None
    hra = eigenwoningpost(h) if eigenwoning is None else eigenwoning
    # HRA bij de hoogste verdiener
    idx = max(range(len(h.personen)), key=lambda i: h.personen[i].loon + h.personen[i].winst + h.personen[i].pensioen)
    # combinatiekorting: alleenstaande ouder of de minstverdienende werkende partner
    arb = [p.loon + p.winst for p in h.personen]
    iack_idx = min(range(len(h.personen)), key=lambda i: arb[i])
    bruto = belasting = toets = 0
    per_persoon = []
    for i, p in enumerate(h.personen):
        b, t, ink = nu_persoon(p, jongste, alleen, hra if i == idx else 0, iack_recht=(i == iack_idx))
        bruto += b
        belasting += t
        toets += ink
        per_persoon.append(t)
    # zorgtoeslag
    zt_max = P["zorgtoeslag_max_alleen"] if alleen else P["zorgtoeslag_max_partners"]
    zt = max(0, zt_max - P["zorgtoeslag_afbouw"] * max(0, toets - P["zorgtoeslag_drempel"]))
    # kindgebonden budget
    kgb = 0
    if h.kinderen:
        kids = [k for k in h.kinderen if k < 18]
        m = P["kgb_per_kind"] * len(kids)
        m += sum(P["kgb_12_15"] for k in kids if 12 <= k <= 15)
        m += sum(P["kgb_16_17"] for k in kids if k >= 16)
        if alleen:
            m += P["kgb_alo_kop"]
        grens = P["kgb_grens_alleen"] if alleen else P["kgb_grens_partners"]
        kgb = max(0, m - P["kgb_afbouw"] * max(0, toets - grens))
    kb = kinderbijslag(h.kinderen)
    netto = bruto - belasting + zt + kgb + kb + h.huurtoeslag
    return dict(bruto=bruto, belasting=belasting, zorgtoeslag=zt, kgb=kgb, garantie=0,
                kinderbijslag=kb, huurtoeslag=h.huurtoeslag, btw_extra=0,
                kindtegoed=0, netto=netto, per_persoon=per_persoon)


# ---------------------------------------------------------------------------
# GLP-stelsel
# ---------------------------------------------------------------------------
def glp_huishouden(h: Huishouden, G):
    P = NU
    # punt 13: de aftrek en het forfait verdwijnen in hetzelfde tempo, dus het saldo krimpt mee
    hra_basis = eigenwoningpost(h)
    hra = hra_basis * G["hra_rest"]
    idx = max(range(len(h.personen)), key=lambda i: h.personen[i].loon + h.personen[i].winst + h.personen[i].pensioen)
    ouder_idx = min(range(len(h.personen)), key=lambda i: h.personen[i].loon + h.personen[i].winst)
    bruto = belasting = 0
    per_persoon = []
    for i, p in enumerate(h.personen):
        winst = p.winst
        if winst > 0:
            # zelfstandigenaftrek weg; mkb-vrijstelling gefaseerd. De vrijstelling gaat volledig af, ook tegen het
            # toptarief (besluit 18 nov 2026): geen aftrekbeperking tot 37,56% zoals in het huidige stelsel
            vrij = P["mkb_vrijstelling"] * (min(winst, G["mkb_klein_grens"])
                                            + G["mkb_rest"] * max(0, winst - G["mkb_klein_grens"]))
            winst -= vrij
        inkomen = p.loon + winst + p.aow + p.pensioen - (hra if i == idx else 0)
        ink = max(0, inkomen)
        if G.get("tarief_laag") is not None:
            # drie schijven: een laag eerste tarief tot grens_laag, dan tarief, boven toptarief_grens het toptarief
            gl = G["grens_laag"]
            b = (min(ink, gl) * G["tarief_laag"] + max(0, min(ink, G["toptarief_grens"]) - gl) * G["tarief"]
                 + max(0, ink - G["toptarief_grens"]) * G["toptarief"])
        else:
            b = ink * G["tarief"] + max(0, ink - G["toptarief_grens"]) * (G["toptarief"] - G["tarief"])
        if i == idx and hra > 0:
            # aftrekbeperking, net als nu: aftrek in de toptariefschijf telt maar tegen 37,56%
            in_top = min(hra, max(0, ink + hra - G["toptarief_grens"]))
            b += in_top * (G["toptarief"] - P["aftrek_max_tarief"])
        if p.aow_leeftijd:
            b -= min(ink, G["premiegrens"]) * G["aow_premie_gat"]
            b += G["aow_bijdrage"] * max(0, min(ink, G["premiegrens"]) - G["aow_bijdrage_vrij"])
        # extra bijdrage hoge inkomens via de zorg, niet via het tarief
        totaal_inkomen = p.loon + p.winst + p.pensioen + p.aow
        if G.get("zorgbijdrage_treden"):
            # alleen in zoek_verdeling.py: een trap [(grens, percentage), ...], oplopend. Niet in assets/rekenhulp.js.
            treden = G["zorgbijdrage_treden"]
            zb = sum(pct * max(0, min(totaal_inkomen, treden[k + 1][0] if k + 1 < len(treden) else float("inf")) - grens)
                     for k, (grens, pct) in enumerate(treden))
        else:
            zb = max(0, totaal_inkomen - G["zorgbijdrage_grens"]) * G["zorgbijdrage_pct"]
        if G.get("zorgbijdrage_max") is not None:
            zb = min(zb, G["zorgbijdrage_max"])     # maximum per persoon per jaar; staat ook in assets/rekenhulp.js
        b += zb
        heeft_recht_op_uitbetaling = (p.loon + p.winst + p.aow) > 0 or p.pensioen > 0
        arbeid = p.loon + p.winst
        werk = min(G["werkkorting_max"], G["werkkorting_pct"] * arbeid)
        if G.get("werkkorting_afbouw"):
            # optioneel: werkkorting bouwt af boven een inkomensgrens, zoals de huidige arbeidskorting
            werk = max(0, werk - G["werkkorting_afbouw"] * max(0, arbeid - G["werkkorting_afbouw_vanaf"]))
        if G.get("werkkorting_afbouw2"):
            # alleen voor de vergelijking in verdeling.py (variant B): een extra afbouw boven een tweede grens.
            # Staat niet in de werkhypothese en niet in assets/rekenhulp.js.
            werk = max(0, werk - G["werkkorting_afbouw2"] * max(0, arbeid - G["werkkorting_afbouw2_vanaf"]))
        jongste = min(h.kinderen) if h.kinderen else None
        if jongste is not None and jongste < 12 and arbeid > 0 and i == ouder_idx:
            if G.get("ouderkorting_pct"):
                # optioneel: ouderkorting groeit mee met het arbeidsinkomen, zoals de combinatiekorting nu
                werk += min(G["ouderkorting"], G["ouderkorting_pct"] * max(0, arbeid - G.get("ouderkorting_vanaf", 0)))
            else:
                werk += G["ouderkorting"]
        if p.winst > 0 and p.urencriterium:
            werk += G.get("ondernemerskorting", 0)
        ouder = G["ouderenkorting"] if p.aow_leeftijd else 0
        # algemene korting, optioneel afbouwend boven een middeninkomen (standaard uit)
        alg = max(G.get("korting_afbouw_vloer", G.get("zorgdeel", 0)), G["korting"] - G.get("korting_afbouw", 0) * max(0, ink - G.get("korting_afbouw_vanaf", 0))) \
            if G.get("korting_afbouw") else G["korting"]
        if len(h.personen) == 1:
            alg += G.get("alleen_extra", 0)  # wie alleen woont, krijgt een hogere algemene korting
        t = b - alg - werk - ouder
        if G.get("uitbetaling_max") is not None and t < 0:
            # optioneel: hoeveel van de kortingen boven de verschuldigde belasting wordt uitbetaald
            t = max(t, -G["uitbetaling_max"])
        if t < 0 and not heeft_recht_op_uitbetaling:
            # partner zonder inkomen: alleen het zorgdeel uitbetaald, de hele korting
            # als er een minderjarig kind is (zorg voor kinderen thuis)
            jonge_kinderen = any(k < 18 for k in h.kinderen)
            t = max(t, -(G.get("korting_partner_kind", G["korting"]) if jonge_kinderen else G["zorgdeel"]))
        bruto += p.loon + p.winst + p.aow + p.pensioen
        belasting += t
        per_persoon.append(t)
    kids = [k for k in h.kinderen if k < 18]
    kindbedrag = G["kindbedrag"] * len(kids) + G["kindbedrag_12plus"] * len([k for k in kids if k >= 12])
    if kids and len(h.personen) == 1:
        kindbedrag += G["alo_bedrag"]
    hoogste = max(p.loon + p.winst + p.pensioen + p.aow for p in h.personen)
    kindbedrag = max(G["kind_vloer"] * len(kids),
                     kindbedrag - G["kind_afbouw"] * max(0, hoogste - G["kind_afbouw_grens"]))
    kb = kinderbijslag(h.kinderen)
    kindtegoed = 150 * len([k for k in kids if k >= 4])
    btw = h.horeca_uitgaven * G["btw_horeca_stijging"]
    netto = bruto - belasting + kindbedrag + kb + h.huurtoeslag + kindtegoed - btw
    garantie = 0.0
    if G.get("garantie"):
        # De garantie geldt voor het nieuwe stelsel, niet voor de afbouw van de hypotheekrenteaftrek
        # (punt 2 en 13). Vergelijk daarom met het oude stelsel bij dezelfde, al afgebouwde aftrek.
        oud = nu_huishouden(h, eigenwoning=hra_basis * G["hra_rest"])["netto"]
        garantie = max(0.0, oud - netto)
        netto += garantie
    return dict(bruto=bruto, belasting=belasting, zorgtoeslag=0, kgb=kindbedrag, garantie=garantie,
                kinderbijslag=kb, huurtoeslag=h.huurtoeslag, btw_extra=btw,
                kindtegoed=kindtegoed, netto=netto, per_persoon=per_persoon)


# ---------------------------------------------------------------------------
# Voorbeeldhuishoudens (de mensen van de pagina 'Wat betekent dit voor jou?')
# ---------------------------------------------------------------------------
VOORBEELDEN = [
    Huishouden("De starter (Sanne)", [Persoon(loon=42_000)], horeca_uitgaven=1_200,
               toelichting="verpleegkundige, fulltime, huurt; geen huurtoeslag"),
    Huishouden("Het gezin (Mark en Fatima)", [Persoon(loon=55_000), Persoon(loon=32_000)],
               kinderen=[6, 9], hypotheekrente=11_000, woz=450_000, horeca_uitgaven=2_000,
               toelichting="twee werkenden, kinderen van 6 en 9, hypotheek van circa 320.000"),
    Huishouden("De zzp'er (Daan)", [Persoon(winst=85_000, urencriterium=True)], horeca_uitgaven=1_500,
               toelichting="ICT-consultant, eenmanszaak, huurt"),
    Huishouden("De gepensioneerde (Wil)", [Persoon(aow=20_929, pensioen=15_000, aow_leeftijd=True)],
               horeca_uitgaven=800, toelichting="alleenstaand, AOW plus 15.000 pensioen, huis afbetaald"),
    Huishouden("De student (Lisa)", [Persoon(loon=8_000)], horeca_uitgaven=600,
               toelichting="bijbaan van 8.000 per jaar; basisbeurs buiten beschouwing"),
    Huishouden("Alleen AOW", [Persoon(aow=20_929, aow_leeftijd=True)], horeca_uitgaven=300,
               toelichting="alleenstaand, alleen AOW, huurt zonder huurtoeslag"),
    Huishouden("Hoger inkomen", [Persoon(loon=100_000)], horeca_uitgaven=2_500,
               toelichting="alleenstaand, loondienst"),
    Huishouden("Hoog inkomen", [Persoon(loon=200_000)], horeca_uitgaven=4_000,
               toelichting="alleenstaand, loondienst"),
    Huishouden("Alleenstaande ouder", [Persoon(loon=30_000)], kinderen=[5], horeca_uitgaven=400,
               toelichting="werkt, 30.000 euro, kind van 5, huurt"),
    Huishouden("Eenverdiener", [Persoon(loon=50_000), Persoon()], kinderen=[3, 7], horeca_uitgaven=800,
               toelichting="50.000 euro, partner zonder inkomen, kinderen van 3 en 7"),
    Huishouden("Zzp'er met laag inkomen", [Persoon(winst=30_000, urencriterium=True)], horeca_uitgaven=400,
               toelichting="30.000 euro winst, huurt"),
    Huishouden("Laag inkomen", [Persoon(loon=24_000)], huurtoeslag=2_400, horeca_uitgaven=300,
               toelichting="alleenstaand, parttime, huurtoeslag 200 per maand"),
]


def bereken(h):
    """Nu, na acht jaar en in het eindbeeld. Met een hypotheek vergelijken we in het jaar zelf: de rente
    en de WOZ-waarde van dat jaar, in het oude en in het nieuwe stelsel."""
    nu = nu_huishouden(h)
    h8 = hypotheek_in_jaar(h, HYPOTHEEK["jaar_acht"])
    he = hypotheek_in_jaar(h, HYPOTHEEK["jaar_eind"])
    a = glp_huishouden(h8, GLP_OVERGANG)
    b = glp_huishouden(he, GLP_EIND)
    a["verschil"] = a["netto"] - nu_huishouden(h8)["netto"]
    b["verschil"] = b["netto"] - nu_huishouden(he)["netto"]
    return nu, a, b


def eur(x):
    s = f"{abs(x):,.0f}".replace(",", ".")
    return ("min " if x < 0 else "") + s


def plus(x):
    s = f"{abs(x):,.0f}".replace(",", ".")
    return ("+" if x >= 0 else "−") + s


def tekst(h):
    nu, a, b = bereken(h)
    print(f"\n{h.naam}  ({h.toelichting})")
    rijen = ["bruto", "belasting", "zorgtoeslag", "kgb", "kinderbijslag", "huurtoeslag",
             "kindtegoed", "btw_extra", "garantie", "netto"]
    labels = dict(bruto="Bruto inkomen", belasting="Belasting (min = uitbetaald)",
                  zorgtoeslag="Zorgtoeslag", kgb="Kindgebonden budget / kindbedrag",
                  kinderbijslag="Kinderbijslag", huurtoeslag="Huurtoeslag / woonbudget",
                  kindtegoed="Kindtegoed sport en cultuur", btw_extra="Extra btw horeca",
                  garantie="Overgangsgarantie",
                  netto="Besteedbaar per jaar")
    print(f"  {'':34}{'Nu':>10}{'GLP 8 jr':>12}{'GLP eind':>12}")
    for r in rijen:
        print(f"  {labels[r]:34}{eur(nu[r]):>10}{eur(a[r]):>12}{eur(b[r]):>12}")
    print(f"  {'Verschil met nu, per jaar':34}{'':>10}{plus(a['verschil']):>12}{plus(b['verschil']):>12}")
    print(f"  {'Verschil met nu, per maand':34}{'':>10}{plus(a['verschil']/12):>12}{plus(b['verschil']/12):>12}")
    if h.hypotheekrente:
        print("  Verschil met het oude stelsel in datzelfde jaar: de rente daalt met de aflossing, zie --hypotheek.")


def markdown(hs):
    print("| Huishouden | Besteedbaar nu | GLP na 8 jaar | GLP eindbeeld |")
    print("| --- | --- | --- | --- |")
    for h in hs:
        nu, a, b = bereken(h)
        print(f"| {h.naam}: {h.toelichting} | {eur(nu['netto'])} | "
              f"{plus(a['verschil'])} per jaar ({plus(a['verschil']/12)} per maand) | "
              f"{plus(b['verschil'])} per jaar ({plus(b['verschil']/12)} per maand) |")


def kalibreer(hs):
    """Welke korting per volwassene maakt elk huishouden even rijk als nu?"""
    print("Algemene korting per volwassene (naast de werkkorting) waarbij het huishouden er niet op achteruitgaat")
    print(f"  {'':34}{'na 8 jaar':>16}{'eindbeeld':>16}")
    for h in hs:
        uit = []
        for G, jaar in ((dict(GLP_OVERGANG, garantie=False), HYPOTHEEK["jaar_acht"]), (GLP_EIND, HYPOTHEEK["jaar_eind"])):
            hj = hypotheek_in_jaar(h, jaar)
            nu = nu_huishouden(hj)["netto"]
            lo, hi = 0, 30_000
            for _ in range(60):
                mid = (lo + hi) / 2
                if glp_huishouden(hj, dict(G, korting=mid))["netto"] < nu:
                    lo = mid
                else:
                    hi = mid
            uit.append(hi)
        print(f"  {h.naam:34}{eur(uit[0]):>16}{eur(uit[1]):>16}")


def laad_json(pad):
    d = json.load(open(pad))
    personen = [Persoon(**p) for p in d.pop("personen")]
    return [Huishouden(personen=personen, **d)]


def koopkracht():
    """Koopkracht na acht jaar, opgesplitst in het nieuwe stelsel, de afbouw van de hypotheekrenteaftrek
    en de hogere btw op horeca. Zonder overgangsgarantie, want die loopt af."""
    G = dict(GLP_OVERGANG, garantie=False)
    P = Persoon
    hs = [
        Huishouden("Alleenstaand, huurt, huurtoeslag", [P(loon=24_000)], huurtoeslag=2_400, horeca_uitgaven=300),
        Huishouden("Alleenstaand, huurt", [P(loon=40_000)], horeca_uitgaven=800),
        Huishouden("Alleenstaand, koopt (hypotheek 250.000)", [P(loon=55_000)],
                   hypotheekrente=10_000, woz=300_000, horeca_uitgaven=1_200),
        Huishouden("Gezin, huurt, twee werkenden, kinderen 6 en 9", [P(loon=30_000), P(loon=15_000)],
                   kinderen=[6, 9], horeca_uitgaven=700),
        Huishouden("Gezin, koopt (hypotheek 360.000), kinderen 6 en 9", [P(loon=53_000), P(loon=27_000)],
                   kinderen=[6, 9], hypotheekrente=14_400, woz=450_000, horeca_uitgaven=1_600),
        Huishouden("Gezin, koopt (hypotheek 770.000), kinderen 4 en 7", [P(loon=110_000), P(loon=70_000)],
                   kinderen=[4, 7], hypotheekrente=30_800, woz=900_000, horeca_uitgaven=3_000),
        Huishouden("Eenverdiener, koopt (hypotheek 250.000), kinderen 3 en 7", [P(loon=60_000), P()],
                   kinderen=[3, 7], hypotheekrente=10_000, woz=320_000, horeca_uitgaven=900),
        Huishouden("Alleenstaande ouder, huurt, kind 5", [P(loon=32_000)], kinderen=[5], horeca_uitgaven=400),
        Huishouden("Zzp'er, huurt", [P(winst=45_000, urencriterium=True)], horeca_uitgaven=900),
        Huishouden("AOW met pensioen, huis afbetaald", [P(aow=20_929, pensioen=15_000, aow_leeftijd=True)],
                   horeca_uitgaven=800),
    ]

    def e(x):
        v = int(round(x, -1))
        return ("+" if v > 0 else "−" if v < 0 else "") + f"{abs(v):,}".replace(",", ".")

    print("| Huishouden | Besteedbaar nu | Nieuw stelsel | Hypotheekrenteaftrek | Btw horeca | Samen | Samen in % |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    for h in hs:
        nu_2026 = nu_huishouden(h)["netto"]
        h = hypotheek_in_jaar(h, HYPOTHEEK["jaar_acht"])
        nu = nu_huishouden(h)["netto"]
        stelsel = glp_huishouden(replace(h, horeca_uitgaven=0), dict(G, hra_rest=1.0))["netto"] - nu
        met_hra = glp_huishouden(replace(h, horeca_uitgaven=0), G)["netto"] - nu
        totaal = glp_huishouden(h, G)["netto"] - nu
        pct = f"{totaal / nu:+.1%}".replace(".", ",").replace("-", "−")
        print(f"| {h.naam} | {e(nu_2026).lstrip('+')} | {e(stelsel)} | {e(met_hra - stelsel)} | {e(totaal - met_hra)} "
              f"| {e(totaal)} | {pct} |")
    print("\nNa acht jaar (2035), zonder overgangsgarantie, in prijzen van 2026. Hypotheek afgesloten in 2026 en "
          "afgelost als annuiteit. Huurtoeslag blijft als woonbudget; zorgpremie en huur gelijk.")


def hypotheek():
    """Wat de afbouw van de aftrek en het forfait een huishouden kost, als de rente meedaalt met de aflossing.
    Per jaar, ten opzichte van het oude stelsel in datzelfde jaar, zonder overgangsgarantie en zonder btw."""
    H = HYPOTHEEK
    P = Persoon
    hs = [
        Huishouden("Mark en Fatima, hypotheek 320.000", [P(loon=55_000), P(loon=32_000)], kinderen=[6, 9],
                   hypotheekrente=11_000, woz=450_000),
        Huishouden("Gezin, twee werkenden, hypotheek 360.000", [P(loon=53_000), P(loon=27_000)], kinderen=[6, 9],
                   hypotheekrente=14_400, woz=450_000),
        Huishouden("Eenverdiener, hypotheek 250.000", [P(loon=60_000), P()], kinderen=[3, 7],
                   hypotheekrente=10_000, woz=320_000),
        Huishouden("Alleenstaand, hypotheek 250.000", [P(loon=55_000)], hypotheekrente=10_000, woz=300_000),
        Huishouden("Gezin, hypotheek 770.000", [P(loon=110_000), P(loon=70_000)], kinderen=[4, 7],
                   hypotheekrente=30_800, woz=900_000),
    ]
    profielen = [("annuiteit uit 2026", dict(hypotheek_start=2026)),
                 ("annuiteit uit 2019", dict(hypotheek_start=2019)),
                 ("aflossingsvrij uit 2010", dict(hypotheek_start=2010, hypotheek_vorm="aflossingsvrij")),
                 ("koopt in 2028, na de invoering", dict(hypotheek_start=2028))]
    nieuw = "koopt in 2028, na de invoering"   # nieuwe hypotheek: vanaf de eerste dag geen aftrek en geen forfait

    def e(x):
        v = int(round(x, -1))
        return ("+" if v > 0 else "−" if v < 0 else "") + f"{abs(v):,}".replace(",", ".")

    def verschil(h, jaar, G, groei=None):
        hj = hypotheek_in_jaar(h, jaar, groei)
        return glp_huishouden(hj, G)["netto"] - nu_huishouden(hj)["netto"]

    G8, GE = dict(GLP_OVERGANG, garantie=False), GLP_EIND
    print(f"| Huishouden | Hypotheek | Model zonder aflossen, aftrek weg | {H['jaar_acht']} | {H['jaar_eind']}, aftrek weg "
          f"| {H['jaar_eind']}, forfait volgt de huren |")
    print("| --- | --- | --- | --- | --- | --- |")
    for h in hs:
        vast = glp_huishouden(h, GE)["netto"] - nu_huishouden(h)["netto"]
        for naam, prof in profielen:
            hp = replace(h, **prof)
            g8 = dict(G8, hra_rest=0.0) if naam == nieuw else G8
            print(f"| {h.naam} | {naam} | {e(vast)} | {e(verschil(hp, H['jaar_acht'], g8))} "
                  f"| {e(verschil(hp, H['jaar_eind'], GE))} | {e(verschil(hp, H['jaar_eind'], GE, H['huur_groei']))} |")
    print("\nWie in 2028 koopt, het eerste jaar: nog het oude stelsel, maar zonder aftrek en zonder forfait.")
    for h in hs:
        hj = hypotheek_in_jaar(replace(h, hypotheek_start=2028), 2028)
        print(f"  {h.naam}: {e(nu_huishouden(hj, eigenwoning=0.0)['netto'] - nu_huishouden(hj)['netto'])}")
    print("\nRente als deel van de rente in 2026, in prijzen van 2026:")
    for naam, prof in profielen:
        hp = replace(hs[0], **prof)
        d = [hypotheek_in_jaar(hp, j).hypotheekrente / hp.hypotheekrente for j in (H["jaar_acht"], H["jaar_eind"])]
        print(f"  {naam}: {d[0]:.0%} in {H['jaar_acht']}, {d[1]:.0%} in {H['jaar_eind']}")


def marginaal():
    """Marginale druk: welk deel van 100 euro extra loon je kwijtraakt aan belasting en lagere
    kortingen of toeslagen. GLP eindbeeld, zonder overgangsgarantie en zonder aftrekposten."""
    typen = {
        "Alleenstaand": lambda x: Huishouden("", [Persoon(loon=x)]),
        "Alleenstaande ouder, kind 5": lambda x: Huishouden("", [Persoon(loon=x)], kinderen=[5]),
        "Kostwinner, partner 20.000, kinderen 3 en 7": lambda x: Huishouden(
            "", [Persoon(loon=x), Persoon(loon=20_000)], kinderen=[3, 7]),
        "Eenverdiener, kinderen 3 en 7": lambda x: Huishouden("", [Persoon(loon=x), Persoon()], kinderen=[3, 7]),
    }

    def druk(maak, x, f):
        return 1 - (f(maak(x + 100)) - f(maak(x))) / 100

    inkomens = [20_000, 30_000, 40_000, 45_000, 50_000, 60_000, 70_000, 79_000, 90_000, 110_000, 130_000]
    print("| Huishouden | " + " | ".join(f"{x:,}".replace(",", ".") for x in inkomens) + " |")
    print("| --- |" + " --- |" * len(inkomens))
    for naam, maak in typen.items():
        cellen = []
        for x in inkomens:
            nu = druk(maak, x, lambda h: nu_huishouden(h)["netto"])
            glp = druk(maak, x, lambda h: glp_huishouden(h, GLP_EIND)["netto"])
            cellen.append(f"{glp:.0%} ({nu:.0%})")
        print(f"| {naam} | " + " | ".join(cellen) + " |")
    print("\nGLP eindbeeld, tussen haakjes nu. Bruto loon van de (hoogst verdienende) werkende.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", help="eigen huishouden als JSON-bestand")
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--kalibreer", action="store_true",
                    help="toon per huishouden de korting waarbij het er niet op achteruitgaat")
    ap.add_argument("--koopkracht", action="store_true",
                    help="koopkracht na acht jaar, met huur, hypotheek en btw apart")
    ap.add_argument("--hypotheek", action="store_true",
                    help="afbouw van aftrek en forfait als de rente meedaalt met de aflossing")
    ap.add_argument("--marginaal", action="store_true",
                    help="toon de marginale druk (wat je inlevert van 100 euro extra loon), nu en GLP")
    args = ap.parse_args()
    hs = laad_json(args.json) if args.json else VOORBEELDEN
    if args.koopkracht:
        koopkracht()
    elif args.hypotheek:
        hypotheek()
    elif args.marginaal:
        marginaal()
    elif args.kalibreer:
        kalibreer(hs)
    elif args.markdown:
        markdown(hs)
    else:
        for h in hs:
            tekst(h)
        print("\nRekenvoorbeeld, geen doorrekening. Zie README.md voor alle aannames.")
