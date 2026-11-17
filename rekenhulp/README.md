# Rekenhulp: wat betekent het voor jouw portemonnee?

> Wil je alleen weten wat het programma voor jouw huishouden betekent? Gebruik de [rekenhulp op de voorpagina van de website](https://glu-nl.github.io/programma/#reken). Deze pagina is de technische uitleg: het model, de aannames en de bronnen.

Een open rekenvoorbeeld dat per huishouden laat zien hoeveel er per jaar te besteden is: nu, na acht jaar GLP en in het eindbeeld. Iedereen kan de som nalopen en zijn eigen situatie invullen.

Dit is geen doorrekening door het CPB. Het rekent alleen de inkomstenbelasting en de toeslagen door, met de versimpelingen die hieronder staan. Gedragseffecten, zoals meer gaan werken, zitten er niet in.

## Zo gebruik je het

```
python3 rekenhulp.py                   # de voorbeeldhuishoudens
python3 rekenhulp.py --json mijn.json  # je eigen huishouden, zie voorbeeld.json
python3 rekenhulp.py --kalibreer       # welke korting zou nodig zijn zodat niemand erop achteruitgaat?
python3 landelijk.py                   # wat kost het stelsel voor heel Nederland?
python3 rekenhulp.py --markdown        # uitkomst als tabel
python3 rekenhulp.py --marginaal       # marginale druk, nu en GLP
python3 rekenhulp.py --koopkracht      # koopkracht met huur, hypotheek en btw apart
python3 rekenhulp.py --hypotheek       # aftrek en forfait als de rente meedaalt met de aflossing
python3 schuldpad.py                   # hoe loopt de staatsschuld?
```

Alleen Python 3 nodig, geen extra pakketten.

## Uitkomst (stand november 2026)

De werkhypothese uit [punt 1](../punten/01-belasting/README.md):

- de drie tarieven van nu: 35,75% tot 38.883 euro, 37,56% tot 80.000 euro en 49,5% daarboven;
- een algemene korting van 3.770 euro per volwassene, die vanaf 30.000 euro met 8% afbouwt tot nul. Wie alleen woont, krijgt 800 euro extra, die niet afbouwt. Een partner zonder inkomen krijgt 1.500 euro uitbetaald (het zorgdeel, ter vervanging van de zorgtoeslag) of 3.000 euro als er een minderjarig kind is;
- een werkkorting van 30% van het arbeidsinkomen, tot maximaal 5.400 euro, die vanaf 45.000 euro met 7% afbouwt;
- een ondernemerskorting van 1.000 euro voor zelfstandigen die aan het urencriterium voldoen, in plaats van de zelfstandigenaftrek;
- een ouderkorting voor de minstverdienende werkende ouder met een kind onder de 12, die meegroeit met het arbeidsinkomen: 25% van het deel boven 15.000 euro, tot maximaal 3.000 euro;
- een kindbedrag van 2.250 euro per kind, 1.500 euro extra vanaf 12 jaar en 4.500 euro extra voor alleenstaande ouders. Vanaf 30.000 euro (het hoogste inkomen in het huishouden) daalt het met 6 cent per euro, tot nul.

| Huishouden | Besteedbaar nu | GLP na 8 jaar | GLP eindbeeld |
| --- | --- | --- | --- |
| De starter (Sanne): verpleegkundige, fulltime, huurt; geen huurtoeslag | 34.874 | +933 per jaar (+78 per maand) | +933 per jaar (+78 per maand) |
| Het gezin (Mark en Fatima): twee werkenden, kinderen van 6 en 9, hypotheek van circa 320.000 | 82.765 | +806 per jaar (+67 per maand) | +1.150 per jaar (+96 per maand) |
| De zzp'er (Daan): ICT-consultant, eenmanszaak, huurt | 61.041 | +248 per jaar (+21 per maand) | −643 per jaar (−54 per maand) |
| De gepensioneerde (Wil): alleenstaand, AOW plus 15.000 pensioen, huis afbetaald | 34.178 | +0 per jaar (+0 per maand) | −48 per jaar (−4 per maand) |
| De student (Lisa): bijbaan van 8.000 per jaar; basisbeurs buiten beschouwing | 9.548 | +2.496 per jaar (+208 per maand) | +2.496 per jaar (+208 per maand) |
| Alleen AOW: alleenstaand, alleen AOW, huurt zonder huurtoeslag | 22.477 | +453 per jaar (+38 per maand) | +453 per jaar (+38 per maand) |
| Hoger inkomen: alleenstaand, loondienst | 62.711 | +120 per jaar (+10 per maand) | +120 per jaar (+10 per maand) |
| Hoog inkomen: alleenstaand, loondienst | 111.068 | +0 per jaar (+0 per maand) | −1.877 per jaar (−156 per maand) |
| Alleenstaande ouder: werkt, 30.000 euro, kind van 5, huurt | 38.668 | +1.613 per jaar (+134 per maand) | +1.613 per jaar (+134 per maand) |
| Eenverdiener: 50.000 euro, partner zonder inkomen, kinderen van 3 en 7 | 46.258 | +1.861 per jaar (+155 per maand) | +1.861 per jaar (+155 per maand) |
| Zzp'er met laag inkomen: 30.000 euro winst, huurt | 31.056 | +507 per jaar (+42 per maand) | +507 per jaar (+42 per maand) |
| Laag inkomen: alleenstaand, parttime, huurtoeslag 200 per maand | 27.211 | +546 per jaar (+46 per maand) | +546 per jaar (+46 per maand) |

"Na 8 jaar" is inclusief de overgangsgarantie, die het verschil bijpast. De garantie geldt alleen voor het nieuwe stelsel, niet voor de afbouw van de hypotheekrenteaftrek. In het eindbeeld is die garantie weg en zijn ook de hypotheekrenteaftrek, het eigenwoningforfait en de mkb-winstvrijstelling boven 50.000 euro helemaal verdwenen. Bij een hypotheek vergelijken we in het jaar zelf, 2035 en 2044, met de rente die er dan nog is; zie [Hypotheek in de tijd](#hypotheek-in-de-tijd). De btw op horeca zit in beide kolommen.

**Wat dit laat zien:**

- werkende paren, gezinnen met kinderen en de meeste alleenstaanden gaan erop vooruit, studenten met een bijbaan ook;
- onder modaal gaan alleen mensen met een uitkering er iets op achteruit; boven modaal leveren zzp'ers met een hoge winst en alleenstaanden met een hoog inkomen in;
- woningbezitters leveren de hypotheekrenteaftrek in, maar wie aflost, heeft elk jaar minder rente om af te trekken; met een gewone hypotheek blijft het gezin van Mark en Fatima daardoor op een plus;
- de druk op een extra verdiende euro is tussen 30.000 en 45.000 euro lager dan nu, en daarboven soms hoger; zie de marginale druk hieronder.

Een overzicht per huishoudtype en inkomen staat in [punt 1](../punten/01-belasting/README.md).

**Welke algemene korting zou nodig zijn zodat niemand erop achteruitgaat?**

```
Algemene korting per volwassene (naast de werkkorting) waarbij het huishouden er niet op achteruitgaat
                                           na 8 jaar       eindbeeld
  De starter (Sanne)                           2.837           2.837
  Het gezin (Mark en Fatima)                   3.367           3.195
  De zzp'er (Daan)                                 0           4.535
  De gepensioneerde (Wil)                      3.818           3.818
  De student (Lisa)                            1.274           1.274
  Alleen AOW                                   3.317           3.317
  Hoger inkomen                                    0               0
  Hoog inkomen                                15.477          15.477
  Alleenstaande ouder                          2.157           2.157
  Eenverdiener                                 2.455           2.455
  Zzp'er met laag inkomen                      3.263           3.263
  Laag inkomen                                 3.224           3.224
```

De extra 800 euro voor wie alleen woont, zit er al in. Een 0 betekent dat het huishouden er bij elke algemene korting niet op achteruitgaat, omdat die bij dat inkomen al helemaal is afgebouwd of de garantie bijpast. Voor zzp'ers en gepensioneerden is dat meer dan de 3.770 euro van de werkhypothese. Een stelsel zonder toeslagen waarin niemand erop achteruitgaat, kwam in eerdere doorrekeningen met dit model uit op 24 tot 30 miljard per jaar. Dat geld is er niet.

## Marginale druk

Hoeveel lever je in van 100 euro extra loon? Belasting en de afbouw van kortingen of toeslagen samen. GLP eindbeeld, tussen haakjes nu.

```
python3 rekenhulp.py --marginaal
```

| Huishouden | 20.000 | 30.000 | 40.000 | 45.000 | 50.000 | 60.000 | 70.000 | 79.000 | 90.000 | 110.000 | 130.000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Alleenstaand | 36% (5%) | 44% (54%) | 46% (56%) | 53% (42%) | 53% (50%) | 53% (50%) | 53% (50%) | 45% (56%) | 56% (56%) | 56% (56%) | 50% (56%) |
| Alleenstaande ouder, kind 5 | 11% (0%) | 50% (21%) | 52% (63%) | 59% (50%) | 59% (58%) | 59% (58%) | 59% (58%) | 51% (64%) | 62% (64%) | 62% (56%) | 55% (56%) |
| Kostwinner, partner 20.000, kinderen 3 en 7 | 36% (26%) | 50% (62%) | 52% (50%) | 59% (50%) | 59% (58%) | 59% (58%) | 59% (58%) | 51% (64%) | 62% (56%) | 56% (56%) | 50% (56%) |
| Eenverdiener, kinderen 3 en 7 | 36% (5%) | 50% (54%) | 52% (63%) | 59% (63%) | 59% (72%) | 59% (58%) | 59% (58%) | 51% (64%) | 62% (64%) | 56% (56%) | 50% (56%) |

Tussen 35.000 en 45.000 euro is de druk meestal lager dan nu, behalve voor alleenstaande ouders rond 30.000 euro en kostwinners met een werkende partner. Daarboven is hij soms hoger: vanaf 30.000 euro bouwen de algemene korting en het kindbedrag af, en vanaf 45.000 euro ook de werkkorting. De hoogste druk is 62%, tussen 80.000 en 100.000 euro voor ouders. Die piek hangt samen met het toptarief van 49,5%. Dat gaat als laatste omlaag, naar 45%, als het structurele tekort onder de 1% zit. Onder de 25.000 euro is de druk hoger dan nu, omdat de werkkorting daar al vol is. Huur, hypotheek en eigen bijdragen in de zorg zitten er niet in.

## Schuldpad

Hoe loopt de staatsschuld als het tekort het pad uit [punt 6](../punten/06-begroting-en-rekensom/README.md) volgt?

```
python3 schuldpad.py
```

Het script haalt de schuld van het laatste jaar op bij het CBS, via de open [API van tabel 85968NED](https://opendata.cbs.nl/ODataApi/OData/85968NED). Zonder internet gebruikt het de cijfers van 2025. De rekenregel: de schuld van volgend jaar is de schuld van dit jaar, gedeeld door de groei van de economie in euro's, plus het tekort van volgend jaar.

Aannames, bovenaan in het script aan te passen:

- de groei na 2031 volgt de aannames van het [ministerie van Financiën](https://zoek.officielebekendmakingen.nl/blg-1229616.pdf);
- tekort en bbp tot en met 2031 uit de [Miljoenennota 2027](https://www.rijksfinancien.nl/miljoenennota/2027), tabel 2; ons pad begint in 2028 bij het geraamde tekort van 2,5% en daalt in acht jaar naar het eindpunt van het scenario: 0,0%, 1,2% of 2,5%. Dat eindpunt rekent het script uit de rekensom van punt 6;
- na 2031 groei 1,1% en inflatie 2,3% per jaar;
- gemiddelde rente op de schuld 2%, rente op nieuwe leningen 3%, en elk jaar wordt 10% van de schuld opnieuw geleend. Dit zijn eigen aannames die een econoom moet nalopen.

Het tekortpad is inclusief rente. Een hogere rente verandert dus niet het schuldpad, maar wel hoeveel er bezuinigd moet worden om het pad te halen. Het script laat dat apart zien, net als het effect van lagere groei.

Uitkomst: in het middenscenario stijgt de schuld tot 48,7% in 2032 en daalt daarna. Bij een procentpunt minder groei komt hij op 51,4%. In het tegenvallende scenario komt hij vanaf 2032 boven de 50%.

## Hypotheek in de tijd

De voorbeelden geven de hypotheekrente van 2026. Wie aflost, betaalt elk jaar minder rente, en dus valt er elk jaar minder aftrek te verliezen. Tot 16 november 2026 hield de rekenhulp de rente zeventien jaar gelijk; dat overschatte het verlies. Nu vergelijken we in het jaar zelf, 2035 en 2044, het oude en het nieuwe stelsel bij de rente en de WOZ-waarde van dat jaar.

```
python3 rekenhulp.py --hypotheek
```

| Huishouden | Hypotheek | Model zonder aflossen, aftrek weg | 2035 | 2044, aftrek weg | 2044, forfait volgt de huren |
| --- | --- | --- | --- | --- | --- |
| Mark en Fatima, hypotheek 320.000 | annuiteit uit 2026 | −2.510 | +1.030 | +1.370 | +1.200 |
| Mark en Fatima, hypotheek 320.000 | annuiteit uit 2019 | −2.510 | +1.300 | +2.360 | +2.190 |
| Mark en Fatima, hypotheek 320.000 | aflossingsvrij uit 2010 | −2.510 | +610 | +3.400 | +3.230 |
| Mark en Fatima, hypotheek 320.000 | koopt in 2028, na de invoering | −2.510 | −690 | +1.110 | +940 |
| Gezin, twee werkenden, hypotheek 360.000 | annuiteit uit 2026 | −2.790 | +1.960 | +2.220 | +2.050 |
| Gezin, twee werkenden, hypotheek 360.000 | annuiteit uit 2019 | −2.790 | +2.320 | +3.520 | +3.340 |
| Gezin, twee werkenden, hypotheek 360.000 | aflossingsvrij uit 2010 | −2.790 | +1.420 | +4.880 | +4.710 |
| Gezin, twee werkenden, hypotheek 360.000 | koopt in 2028, na de invoering | −2.790 | −440 | +1.880 | +1.710 |
| Eenverdiener, hypotheek 250.000 | annuiteit uit 2026 | −2.520 | +780 | +970 | +850 |
| Eenverdiener, hypotheek 250.000 | annuiteit uit 2019 | −2.520 | +1.030 | +1.870 | +1.750 |
| Eenverdiener, hypotheek 250.000 | aflossingsvrij uit 2010 | −2.520 | +410 | +2.820 | +2.700 |
| Eenverdiener, hypotheek 250.000 | koopt in 2028, na de invoering | −2.520 | −870 | +740 | +620 |
| Alleenstaand, hypotheek 250.000 | annuiteit uit 2026 | −3.240 | −200 | −280 | −370 |
| Alleenstaand, hypotheek 250.000 | annuiteit uit 2019 | −3.240 | −30 | +490 | +390 |
| Alleenstaand, hypotheek 250.000 | aflossingsvrij uit 2010 | −3.240 | −450 | +1.300 | +1.200 |
| Alleenstaand, hypotheek 250.000 | koopt in 2028, na de invoering | −3.240 | −1.850 | −470 | −570 |
| Gezin, hypotheek 770.000 | annuiteit uit 2026 | −10.990 | −3.110 | −3.210 | −3.460 |
| Gezin, hypotheek 770.000 | annuiteit uit 2019 | −10.990 | −2.640 | −1.190 | −1.440 |
| Gezin, hypotheek 770.000 | aflossingsvrij uit 2010 | −10.990 | −3.830 | +1.430 | +1.090 |
| Gezin, hypotheek 770.000 | koopt in 2028, na de invoering | −10.990 | −7.330 | −3.730 | −3.980 |

Per jaar, zonder overgangsgarantie en zonder btw op horeca, in prijzen van 2026. Rente als deel van de rente in 2026: annuiteit uit 2026: 66% in 2035, 36% in 2044; annuiteit uit 2019: 56% in 2035, 18% in 2044; aflossingsvrij uit 2010: 81% in 2035, 0% in 2044.

**Aannames, met bron**

- annuïteit van dertig jaar; rente 3,9% voor leningen vanaf 2022 en 2,89% voor oudere, de gemiddelde rente op nieuwe en op uitstaande woninghypotheken in Nederland in september 2026 ([ECB, MFI-rentestatistiek](https://data-api.ecb.europa.eu/service/data/MIR/M.NL.B.A22.A.R.A.2250.EUR.O?lastNObservations=3&format=csvdata));
- de WOZ-waarde stijgt 3,8% per jaar, het gemiddelde van 2005 tot 2026: van 200.000 naar 438.000 euro ([CBS 37610](https://opendata.cbs.nl/ODataApi/OData/37610) en [CBS 85036NED](https://www.cbs.nl/nl-nl/cijfers/detail/85036NED)). Van 2019 tot 2026 was het 8% per jaar; dat trekken we niet door;
- inflatie 2,3% per jaar, zoals in het schuldpad. Tarieven, kortingen en inkomens blijven in prijzen van 2026 gelijk; een vast rentebedrag wordt dus elk jaar minder waard;
- de aftrek bij geen of een kleine eigenwoningschuld bouwt af zoals nu in de wet staat: ruim 71% in 2026, elk jaar 4,8 procentpunt minder, nul in 2041 ([Wijzer in geldzaken](https://www.wijzeringeldzaken.nl/actueel/veranderingen-in-2026-op-het-gebied-van-wonen/dit-verandert-er-in-2026-op-het-gebied-van-wonen.pdf));
- renteaftrek hooguit dertig jaar; daardoor heeft een aflossingsvrije lening uit 2010 in 2044 ook zonder ons plan geen aftrek meer ([Belastingdienst](https://www.belastingdienst.nl/wps/wcm/connect/nl/koopwoning/content/hypotheekrente-aftrekken));
- bijna 40% van de hypotheekschuld is aflossingsvrij ([DNB, maart 2026](https://www.dnb.nl/algemeen-nieuws/persbericht-2026/verruiming-leennormen-voor-huizenkopers-onwenselijk/)); daarom staat dat profiel er apart bij.

**Wat dit laat zien.** Met een gewone hypotheek die wordt afgelost, komt een gezin ook zonder aftrek op een plus uit. Een alleenstaande die net kocht, levert een paar honderd euro in. Een hypotheek van 770.000 euro kost ruim 3.000 euro per jaar. De voorbeelden in de hoofdtabel gaan uit van een annuïteit uit 2026: net gekocht, de voorzichtige aanname.

**Wie na de invoering koopt.** Het laatste profiel in de tabel koopt in 2028 en krijgt vanaf de eerste dag geen aftrek en geen forfait. Het eerste jaar geldt nog het oude stelsel. Dan scheelt het een huishouden met een gewone hypotheek 3.700 tot 6.300 euro per jaar, en bij 770.000 euro 9.800 euro. Dat is meer dan de aftrek zelf, omdat een hoger belastbaar inkomen ook de huidige kortingen en het kindgebonden budget verlaagt. Na acht jaar is het door de aflossing en het nieuwe stelsel 400 tot 1.900 euro. In 2044 staan gezinnen op een plus en levert een alleenstaande nog ongeveer 500 euro in. De eerste jaren zijn voor nieuwe kopers dus het zwaarst.

**Wat er niet in zit.** Wie verhuist en bijleent, krijgt over het extra deel geen aftrek. Het effect op de huizenprijzen zit er ook niet in; voor nieuwe kopers is dat juist het tegenwicht. De rente bij een renteherziening kan hoger of lager uitvallen. Het percentage van het forfait wordt elk jaar bijgesteld; volgt de bijtelling de huren (2,8% per jaar, [CBS 70675ned](https://opendata.cbs.nl/ODataApi/OData/70675ned)) in plaats van de WOZ-waarde, dan scheelt dat 100 tot 350 euro per jaar, zie de laatste kolom. Dit is een eigen rekensom die een econoom moet nalopen.

## Wat kost het voor heel Nederland?

```
python3 landelijk.py
```

Het landelijke model rekent het stelsel door voor alle huishoudens, gewogen met CBS-tabel [83932NED](https://opendata.cbs.nl/ODataApi/odata/83932NED) (besteedbaar inkomen naar huishoudtype en inkomensklasse, 2025). Per cel zoekt het het bruto inkomen waarbij de rekenhulp het besteedbaar inkomen van het CBS geeft. Daarna telt het het verschil op. Uitkomst: het stelsel kost ongeveer 7,8 miljard per jaar. Zzp'ers zitten niet in de CBS-tabel; met de ondernemerskorting voor ruwweg 530.000 zelfstandigen erbij is het 8,3 miljard.

Het is een ruw model. De box 1-opbrengst is geijkt op circa 138 miljard. De zorgtoeslag komt uit op 4,9 miljard tegen 6,5 in werkelijkheid, dus het model mist nog lage inkomens. Gedragseffecten zitten er niet in. Verbeteringen zijn welkom.

### Wie gaat erop vooruit en wie achteruit?

```
python3 landelijk.py --verdeling
```

Structureel, na acht jaar zonder overgangsgarantie en zonder kindtegoed. Vooruit of achteruit betekent meer dan 100 euro per jaar.

| Groep | Huishoudens (mln) | Vooruit | Gelijk | Achteruit | Gemiddeld verlies wie achteruitgaat | Achteruit in de overgang, met garantie |
| --- | --- | --- | --- | --- | --- | --- |
| Besteedbaar nu tot 25.000 | 1,44 | 77% | 21% | 1% | 351 | 0% |
| Besteedbaar nu 25.000 tot 40.000 | 1,47 | 72% | 20% | 7% | 1.716 | 0% |
| Besteedbaar nu 40.000 tot 60.000 | 1,48 | 100% | 0% | 0% | - | 0% |
| Besteedbaar nu 60.000 tot 90.000 | 2,66 | 100% | 0% | 0% | - | 0% |
| Besteedbaar nu 90.000 en meer | 1,04 | 47% | 0% | 53% | 3.121 | 0% |
| Alleenstaand | 2,04 | 84% | 15% | 1% | 8.033 | 0% |
| Alleenstaand, AOW | 1,04 | 71% | 28% | 1% | 8.760 | 0% |
| Alleenstaande ouder | 0,29 | 99% | 0% | 1% | 7.160 | 0% |
| Ouder met volwassen kind | 0,30 | 86% | 0% | 14% | 1.493 | 0% |
| Paar zonder kinderen | 1,32 | 82% | 0% | 18% | 2.309 | 0% |
| Paar, AOW | 0,97 | 99% | 0% | 1% | 21.999 | 0% |
| Paar met kinderen | 1,21 | 74% | 0% | 26% | 2.089 | 0% |
| Paar met volwassen kind | 0,75 | 96% | 0% | 4% | 6.332 | 0% |
| Overig | 0,16 | 97% | 0% | 3% | 5.167 | 0% |
| Alle huishoudens | 8,09 | 84% | 7% | 8% | 2.816 | 0% |

Het landelijke model kent nog geen zzp'ers en geen eigen woning; die staan in de voorbeelden hierboven. De laatste kolom laat zien dat in de overgangsjaren niemand er netto op achteruitgaat. De gevoeligheid van de kosten voor de belangrijkste parameters staat in [GEVOELIGHEID.md](GEVOELIGHEID.md).

## Eén dag extra werken: wat levert het op?

```
python3 extra_dag.py --markdown
```

Wat houd je over als jij of je partner een dag per week meer gaat werken, nu en in het GLP-stelsel? Inclusief kinderopvang, belasting, kortingen en toeslagen. Nu geldt de [kinderopvangtoeslag 2026](https://www.rijksoverheid.nl/onderwerpen/kinderopvangtoeslag/bedragen-kinderopvangtoeslag-2026); in het GLP-stelsel wordt de opvang rechtstreeks betaald, 96% van de maximumuurprijs van 11,23 euro ([punt 2](../punten/02-toeslagen/README.md)). Per jaar, in euro's.

| Huishouden | Extra bruto | Extra opvang nu | Extra opvang GLP | Netto erbij nu | Netto erbij GLP | Per extra werkdag nu | Per extra werkdag GLP |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Twee werkenden, kinderen van 1 en 3, laag inkomen (35.000 + partner 30.000 voltijds) | +6.000 | −920 | −510 | +4.620 | +4.840 | +90 | +90 |
| Twee werkenden, kinderen van 1 en 3, middeninkomen (55.000 + partner 45.000 voltijds) | +9.000 | −2.970 | −510 | +3.720 | +4.790 | +70 | +90 |
| Twee werkenden, kinderen van 1 en 3, hoger inkomen (90.000 + partner 75.000 voltijds) | +15.000 | −5.860 | −510 | +1.620 | +6.600 | +30 | +130 |
| Alleenstaande ouder, kind van 2 (35.000 voltijds) | +7.000 | −260 | −260 | +6.740 | +5.740 | +130 | +110 |
| Zzp'er, extra klus van een dag per week (winst 45.000 bij vier dagen) | +11.250 | 0 | 0 | +5.880 | +5.810 | +110 | +110 |

Opvang 11 uur per dag, 52 weken, tegen de maximumuurprijs. GLP na acht jaar, zonder overgangsgarantie. Statisch en indicatief.

**Wat opvalt.** Voor middeninkomens en hogere inkomens levert een extra dag in het GLP-stelsel meer op, vooral door de goedkopere opvang. Voor de minstverdienende ouder met een laag inkomen levert hij evenveel op als nu, omdat de ouderkorting meegroeit met het arbeidsinkomen. Voor de alleenstaande ouder levert hij iets minder op dan nu: nu betaalt die over zo'n dag door de combinatiekorting vrijwel geen belasting. Meer werken loont in alle voorbeelden; hoe de ouderkorting werd gekozen, staat in [ouderkorting.py](ouderkorting.py).

## Wat dit model is, en wat niet

Een open rekenhulp per huishouden, [gevalideerd](VALIDATIE.md) tegen gepubliceerde bedragen en gewogen met CBS-data. Statisch: gedragseffecten, zoals meer werken omdat werken meer loont, zijn niet meegerekend. Btw zit er alleen in voor de horeca; de CO₂-prijs met terugsluis ([punt 26](../punten/26-energierekening/README.md)) en box 2 en 3 zitten er niet in. Het is geen model zoals dat van het CPB.

## Wat er wel en niet in zit

**Nu (2026):**

- box 1: 35,75%, 37,56% en 49,50%, met schijfgrenzen 38.883 en 78.426 euro; AOW-gerechtigden 17,85% in de eerste schijf ([Belastingdienst](https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/voorlopige-aanslag-tarieven-en-heffingskortingen));
- algemene heffingskorting, arbeidskorting en combinatiekorting volgens de tabellen 2026 ([Belastingdienst](https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/voorlopige-aanslag-tarieven-en-heffingskortingen)); voor AOW'ers ouderenkorting en alleenstaande-ouderenkorting ([Knab](https://bieb.knab.nl/inkomsten-uitgaven/ouderenkorting-en-alleenstaandeouderenkorting-zo-zit-het));
- zelfstandigenaftrek 1.200 euro en mkb-winstvrijstelling 12,7% ([Rabobank](https://www.rabobank.nl/bedrijven/eigen-bedrijf-starten/belasting/mkb-winstvrijstelling-voor-startende-ondernemers-zo-zit-dat)), met de aftrekbeperking tot 37,56%;
- hypotheekrenteaftrek min eigenwoningforfait (0,35% van de WOZ);
- zorgtoeslag, maximaal 1.548 of 2.952 euro, afbouw 13,73% boven 29.736 euro ([Kassa](https://www.bnnvara.nl/kassa/artikelen/zorgtoeslag-gaat-in-2026-omlaag-hoeveel-krijg-jij-per-maand-gestort), [AFAS](https://help.afas.nl/vraagantwoord/nl/se/Tax_Surtax_Care.htm));
- kindgebonden budget: 2.580 euro per kind plus leeftijdstoeslagen, afbouw 7,6% boven 29.736 of 39.141 euro ([AFAS](https://help.afas.nl/help/nl/se/Tax_Surtax_ChlBdg.htm));
- kinderbijslag: 1.180, 1.433 of 1.686 euro per kind per jaar, blijft in alle varianten gelijk ([SVB-bedragen](https://rekenmachinepro.nl/blog/kinderbijslag-2026-complete-gids/)).

**GLP:**

- de drie tarieven van nu met een algemene korting per volwassene, een werkkorting en een ouderkorting, uitbetaald aan wie werkt, een uitkering heeft of AOW krijgt; een partner zonder inkomen krijgt het zorgdeel (1.500 euro) uitbetaald, of 3.000 euro met een minderjarig kind ([punt 1](../punten/01-belasting/README.md));
- zorgtoeslag vervalt; het kindgebonden budget wordt een kindbedrag dat boven 30.000 euro afbouwt ([punt 2](../punten/02-toeslagen/README.md));
- hypotheekrenteaftrek op bestaande hypotheken vanaf jaar 3 2,5 procentpunt per jaar lager: na acht jaar nog 60%, na zeventien jaar weg; nieuwe hypotheken geen aftrek; het eigenwoningforfait daalt in hetzelfde tempo mee; de rente daalt met de aflossing, zie [Hypotheek in de tijd](#hypotheek-in-de-tijd) ([punt 13](../punten/13-wonen/README.md));
- zelfstandigenaftrek weg; mkb-winstvrijstelling blijft volledig over de eerste 50.000 euro winst, daarboven na acht jaar half en daarna weg ([punt 6](../punten/06-begroting-en-rekensom/README.md));
- gepensioneerden: geen AOW-premie over het inkomen tot de premiegrens, net als nu, maar wel een tijdelijke AOW-bijdrage van 10% over het inkomen tussen 30.000 euro en de premiegrens, tot het structurele tekort onder de 1% zit; plus een kleinere ouderenkorting van 1.200 euro (aanname) ([punt 17](../punten/17-aow-en-pensioen/README.md));
- boven 150.000 euro een zorgbijdrage van 4,85% zonder maximum, die na acht jaar in de wet vervalt ([punt 14](../punten/14-zorg/README.md));
- overgangsgarantie: wie door het nieuwe stelsel lager uitkomt dan nu, krijgt het verschil; vergeleken bij dezelfde, al afgebouwde hypotheekrenteaftrek; in het eindbeeld vervalt die;
- kindtegoed van 150 euro per kind van 4 tot 18 ([punt 30](../punten/30-sport-en-gezond-leven/README.md));
- btw op horeca, logies en bloemen van 9% naar 21%.

**Versimpelingen:**

- heffingskortingen worden nu niet uitbetaald als de belasting op nul staat; in werkelijkheid krijgt een minstverdienende partner soms een deel;
- de inkomensafhankelijke bijdrage Zvw blijft gelijk en zit er niet in;
- huurtoeslag vul je zelf in; die blijft tijdens de overgang gelijk als woonbudget;
- kinderopvang wordt onder het GLP rechtstreeks betaald; dat zit er niet in, omdat het per gezin sterk verschilt;
- de werkbonus in jaar 1 en 2 zit er niet in, omdat die tijdelijk is;
- box 2 en box 3, de basisbeurs, de energierekening en de CO₂-prijs zitten er niet in;
- alle bedragen in prijzen van 2026.

Klopt er iets niet? [Doe een voorstel](../CONTRIBUTING.md).
