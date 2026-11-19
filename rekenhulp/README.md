# Rekenhulp: wat betekent het voor jouw portemonnee?

> Wil je alleen weten wat het plan voor jouw huishouden betekent? Gebruik de [rekenhulp op de voorpagina van de website](https://glu-nl.github.io/programma/#reken). Deze pagina is de technische uitleg: het model, de aannames en de bronnen.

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
- een algemene korting van 3.770 euro per volwassene, die vanaf 31.000 euro met 8,5% afbouwt tot nul. Wie alleen woont, krijgt 800 euro extra, die niet afbouwt. Een partner zonder inkomen krijgt 1.500 euro uitbetaald (het zorgdeel, ter vervanging van de zorgtoeslag) of 3.000 euro als er een minderjarig kind is;
- een werkkorting van 30% van het arbeidsinkomen, tot maximaal 5.250 euro, die vanaf 47.500 euro met 7% afbouwt;
- een ondernemerskorting van 1.000 euro voor zelfstandigen die aan het urencriterium voldoen, in plaats van de zelfstandigenaftrek;
- een ouderkorting voor de minstverdienende werkende ouder met een kind onder de 12, die meegroeit met het arbeidsinkomen: 25% van het deel boven 15.000 euro, tot maximaal 3.000 euro;
- een kindbedrag van 2.250 euro per kind, 1.500 euro extra vanaf 12 jaar en 4.500 euro extra voor alleenstaande ouders. Vanaf 30.000 euro (het hoogste inkomen in het huishouden) daalt het met 6 cent per euro, tot nul.

| Huishouden | Besteedbaar nu | GLP na 8 jaar | GLP eindbeeld |
| --- | --- | --- | --- |
| De starter (Sanne): verpleegkundige, fulltime, huurt; geen huurtoeslag | 34.874 | +808 per jaar (+67 per maand) | +808 per jaar (+67 per maand) |
| Het gezin (Mark en Fatima): twee werkenden, kinderen van 6 en 9, hypotheek van circa 320.000 | 82.765 | +733 per jaar (+61 per maand) | +1.060 per jaar (+88 per maand) |
| De zzp'er (Daan): ICT-consultant, eenmanszaak, huurt | 61.041 | +217 per jaar (+18 per maand) | −618 per jaar (−51 per maand) |
| De gepensioneerde (Wil): alleenstaand, AOW plus 15.000 pensioen, huis afbetaald | 34.178 | +7 per jaar (+1 per maand) | +7 per jaar (+1 per maand) |
| De student (Lisa): bijbaan van 8.000 per jaar; basisbeurs buiten beschouwing | 9.548 | +2.496 per jaar (+208 per maand) | +2.496 per jaar (+208 per maand) |
| Alleen AOW: alleenstaand, alleen AOW, huurt zonder huurtoeslag | 22.477 | +453 per jaar (+38 per maand) | +453 per jaar (+38 per maand) |
| Hoger inkomen: alleenstaand, loondienst | 62.711 | +145 per jaar (+12 per maand) | +145 per jaar (+12 per maand) |
| Hoog inkomen: alleenstaand, loondienst | 111.068 | +0 per jaar (+0 per maand) | −1.877 per jaar (−156 per maand) |
| Alleenstaande ouder: werkt, 30.000 euro, kind van 5, huurt | 38.668 | +1.463 per jaar (+122 per maand) | +1.463 per jaar (+122 per maand) |
| Eenverdiener: 50.000 euro, partner zonder inkomen, kinderen van 3 en 7 | 46.258 | +1.871 per jaar (+156 per maand) | +1.871 per jaar (+156 per maand) |
| Zzp'er met laag inkomen: 30.000 euro winst, huurt | 31.056 | +357 per jaar (+30 per maand) | +357 per jaar (+30 per maand) |
| Laag inkomen: alleenstaand, parttime, huurtoeslag 200 per maand | 27.211 | +396 per jaar (+33 per maand) | +396 per jaar (+33 per maand) |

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
| Alleenstaand | 36% (5%) | 36% (54%) | 46% (56%) | 46% (42%) | 53% (50%) | 53% (50%) | 53% (50%) | 45% (56%) | 56% (56%) | 56% (56%) | 50% (56%) |
| Alleenstaande ouder, kind 5 | 11% (0%) | 42% (21%) | 52% (63%) | 52% (50%) | 59% (58%) | 59% (58%) | 59% (58%) | 51% (64%) | 62% (64%) | 62% (56%) | 55% (56%) |
| Kostwinner, partner 20.000, kinderen 3 en 7 | 36% (26%) | 42% (62%) | 52% (50%) | 52% (50%) | 59% (58%) | 59% (58%) | 59% (58%) | 51% (64%) | 62% (56%) | 56% (56%) | 50% (56%) |
| Eenverdiener, kinderen 3 en 7 | 36% (5%) | 42% (54%) | 52% (63%) | 52% (63%) | 59% (72%) | 59% (58%) | 59% (58%) | 51% (64%) | 62% (64%) | 56% (56%) | 50% (56%) |

Tussen 35.000 en 45.000 euro is de druk meestal lager dan nu, behalve voor alleenstaande ouders rond 30.000 euro en kostwinners met een werkende partner. Daarboven is hij soms hoger: vanaf 30.000 euro bouwt het kindbedrag af, vanaf 31.000 euro de algemene korting en vanaf 47.500 euro ook de werkkorting. De hoogste druk is 62%, tussen 80.000 en 100.000 euro voor ouders. Die piek hangt samen met het toptarief van 49,5%. Dat gaat als laatste omlaag, naar 45%, als het structurele tekort onder de 1% zit. Onder de 25.000 euro is de druk hoger dan nu, omdat de werkkorting daar al vol is. Huur, hypotheek en eigen bijdragen in de zorg zitten er niet in.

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
| Mark en Fatima, hypotheek 320.000 | annuiteit uit 2026 | −2.600 | +950 | +1.280 | +1.110 |
| Mark en Fatima, hypotheek 320.000 | annuiteit uit 2019 | −2.600 | +1.220 | +2.270 | +2.100 |
| Mark en Fatima, hypotheek 320.000 | aflossingsvrij uit 2010 | −2.600 | +540 | +3.310 | +3.140 |
| Mark en Fatima, hypotheek 320.000 | koopt in 2028, na de invoering | −2.600 | −780 | +1.020 | +850 |
| Gezin, twee werkenden, hypotheek 360.000 | annuiteit uit 2026 | −2.940 | +1.830 | +2.060 | +1.890 |
| Gezin, twee werkenden, hypotheek 360.000 | annuiteit uit 2019 | −2.940 | +2.180 | +3.360 | +3.190 |
| Gezin, twee werkenden, hypotheek 360.000 | aflossingsvrij uit 2010 | −2.940 | +1.290 | +4.720 | +4.550 |
| Gezin, twee werkenden, hypotheek 360.000 | koopt in 2028, na de invoering | −2.940 | −590 | +1.730 | +1.560 |
| Eenverdiener, hypotheek 250.000 | annuiteit uit 2026 | −2.560 | +760 | +930 | +810 |
| Eenverdiener, hypotheek 250.000 | annuiteit uit 2019 | −2.560 | +1.000 | +1.830 | +1.710 |
| Eenverdiener, hypotheek 250.000 | aflossingsvrij uit 2010 | −2.560 | +390 | +2.780 | +2.660 |
| Eenverdiener, hypotheek 250.000 | koopt in 2028, na de invoering | −2.560 | −910 | +700 | +580 |
| Alleenstaand, hypotheek 250.000 | annuiteit uit 2026 | −3.250 | −200 | −290 | −390 |
| Alleenstaand, hypotheek 250.000 | annuiteit uit 2019 | −3.250 | −30 | +480 | +380 |
| Alleenstaand, hypotheek 250.000 | aflossingsvrij uit 2010 | −3.250 | −450 | +1.280 | +1.190 |
| Alleenstaand, hypotheek 250.000 | koopt in 2028, na de invoering | −3.250 | −1.860 | −490 | −590 |
| Gezin, hypotheek 770.000 | annuiteit uit 2026 | −11.050 | −3.170 | −3.270 | −3.520 |
| Gezin, hypotheek 770.000 | annuiteit uit 2019 | −11.050 | −2.700 | −1.250 | −1.500 |
| Gezin, hypotheek 770.000 | aflossingsvrij uit 2010 | −11.050 | −3.890 | +1.360 | +1.030 |
| Gezin, hypotheek 770.000 | koopt in 2028, na de invoering | −11.050 | −7.400 | −3.800 | −4.050 |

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
| Besteedbaar nu 25.000 tot 40.000 | 1,47 | 92% | 0% | 7% | 1.712 | 0% |
| Besteedbaar nu 40.000 tot 60.000 | 1,48 | 100% | 0% | 0% | - | 0% |
| Besteedbaar nu 60.000 tot 90.000 | 2,66 | 100% | 0% | 0% | - | 0% |
| Besteedbaar nu 90.000 en meer | 1,04 | 47% | 0% | 53% | 1.673 | 0% |
| Alleenstaand | 2,04 | 84% | 15% | 1% | 2.170 | 0% |
| Alleenstaand, AOW | 1,04 | 99% | 0% | 1% | 1.682 | 0% |
| Alleenstaande ouder | 0,29 | 99% | 0% | 1% | 1.505 | 0% |
| Ouder met volwassen kind | 0,30 | 86% | 0% | 14% | 1.057 | 0% |
| Paar zonder kinderen | 1,32 | 82% | 0% | 18% | 1.400 | 0% |
| Paar, AOW | 0,97 | 99% | 0% | 1% | 8.272 | 0% |
| Paar met kinderen | 1,21 | 74% | 0% | 26% | 1.307 | 0% |
| Paar met volwassen kind | 0,75 | 96% | 0% | 4% | 5.571 | 0% |
| Overig | 0,16 | 97% | 0% | 3% | 5.117 | 0% |
| Alle huishoudens | 8,09 | 88% | 4% | 8% | 1.641 | 0% |

Het landelijke model kent nog geen zzp'ers en geen eigen woning; die staan in de voorbeelden hierboven. De laatste kolom laat zien dat in de overgangsjaren niemand er netto op achteruitgaat. De gevoeligheid van de kosten voor de belangrijkste parameters staat in [GEVOELIGHEID.md](GEVOELIGHEID.md).

## Wie betaalt het nieuwe stelsel?

Stand 18 november 2026, na het besluit van die dag (zie De zoektocht hieronder). Eigen schatting op CBS-cijfers, geen doorrekening: een econoom en het CPB moeten dit nog narekenen. Gedragseffecten, zoals inkomen naar een bv verplaatsen, minder werken of vertrekken, zitten er niet in.

```
python3 verdeling.py               # wie betaalt en wie wint
python3 verdeling.py --varianten   # de varianten hieronder
python3 verdeling.py --validatie   # draagt een kleine groep de helft van de rekening?
```

De functie `verdeling(G)` weegt de rekenhulp met het aantal personen per inkomensklasse uit CBS-tabel [83931NED](https://opendata.cbs.nl/ODataApi/odata/83931NED) (persoonlijk inkomen 2024, 13,0 miljoen personen in het model), gesplitst naar werknemer, zzp'er, dga, uitkering en pensioen. De ruwe data staan in [data](data/README.md). Structureel is de stand na acht jaar zonder overgangsgarantie, zoals de rij "nieuw belastingstelsel" in [punt 6](../punten/06-begroting-en-rekensom/README.md).

**Wie betaalt en wie wint (structureel, werkhypothese).** Het stelsel kost per saldo +8,0 miljard per jaar: +9,4 miljard aan winsten en −1,4 miljard aan verliezen. Het grootste deel van de verliezen valt in de klasse tot 30.000: −310 miljoen, 22% van alle verliezen. Werknemers boven 200.000 euro en zzp'ers boven 150.000 euro (115.000 personen) dragen samen −418 miljoen, 29% van alle verliezen. De winst landt vooral in de klassen tot 30.000 (+5,5 miljard, 58%), 30.000 tot 50.000 (+2,0 miljard, 21%), 50.000 tot 80.000 (+1,4 miljard, 15%).

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 22% | 58% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 9% | 21% |
| 50.000 tot 80.000 | 2.840.300 | +390 | +1.118 | 20% | 15% |
| 80.000 tot 100.000 | 704.800 | +270 | +190 | 6% | 3% |
| 100.000 tot 150.000 | 524.400 | +200 | +104 | 7% | 2% |
| 150.000 tot 200.000 | 123.000 | −520 | −64 | 6% | 0% |
| 200.000 tot 300.000 | 62.400 | −3.810 | −237 | 17% | 0% |
| 300.000 en meer | 35.400 | −5.300 | −188 | 13% | 0% |
| **Alle klassen** | 12.997.200 | +610 | +7.983 | 100% | 100% |

| Groep en inkomensklasse | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Verliezen (mln) | Aandeel in alle verliezen |
| --- | --- | --- | --- | --- | --- |
| Werknemer, tot 30.000 | 1.528.300 | +1.350 | +2.066 | −121 | 8% |
| Werknemer, 30.000 tot 50.000 | 2.488.400 | +480 | +1.201 | −87 | 6% |
| Werknemer, 50.000 tot 80.000 | 2.065.500 | +330 | +682 | −250 | 18% |
| Werknemer, 80.000 tot 100.000 | 516.400 | +230 | +119 | −75 | 5% |
| Werknemer, 100.000 tot 150.000 | 358.600 | +150 | +54 | −76 | 5% |
| Werknemer, 150.000 tot 200.000 | 76.100 | −320 | −24 | −42 | 3% |
| Werknemer, 200.000 tot 300.000 | 40.700 | −3.430 | −139 | −140 | 10% |
| Werknemer, 300.000 en meer | 25.700 | −4.430 | −114 | −114 | 8% |
| **Werknemer, alle klassen** | 7.099.700 | +540 | +3.844 | −904 | 63% |
| Zzp'er, tot 30.000 | 359.900 | +3.070 | +1.104 | −2 | 0% |
| Zzp'er, 30.000 tot 50.000 | 269.100 | +850 | +229 | −9 | 1% |
| Zzp'er, 50.000 tot 80.000 | 234.500 | +500 | +117 | −21 | 1% |
| Zzp'er, 80.000 tot 100.000 | 78.200 | +280 | +22 | −10 | 1% |
| Zzp'er, 100.000 tot 150.000 | 87.400 | +220 | +19 | −10 | 1% |
| Zzp'er, 150.000 tot 200.000 | 29.100 | −1.160 | −34 | −37 | 3% |
| Zzp'er, 200.000 tot 300.000 | 13.600 | −5.190 | −71 | −71 | 5% |
| Zzp'er, 300.000 en meer | 5.800 | −9.700 | −57 | −57 | 4% |
| **Zzp'er, alle klassen** | 1.077.700 | +1.230 | +1.330 | −216 | 15% |
| Dga, tot 30.000 | 22.200 | +1.520 | +34 | −1 | 0% |
| Dga, 30.000 tot 50.000 | 32.100 | +490 | +16 | −1 | 0% |
| Dga, 50.000 tot 80.000 | 134.100 | +310 | +42 | −17 | 1% |
| Dga, 80.000 tot 100.000 | 44.700 | +220 | +10 | −7 | 0% |
| Dga, 100.000 tot 150.000 | 36.500 | +170 | +6 | −7 | 1% |
| Dga, 150.000 tot 200.000 | 9.100 | −380 | −3 | −5 | 0% |
| Dga, 200.000 tot 300.000 | 3.500 | −3.360 | −12 | −12 | 1% |
| Dga, 300.000 en meer | 1.400 | −4.430 | −6 | −6 | 0% |
| **Dga, alle klassen** | 283.600 | +300 | +86 | −57 | 4% |
| Uitkering, tot 30.000 | 911.900 | +100 | +95 | −186 | 13% |
| Uitkering, 30.000 tot 50.000 | 204.600 | +710 | +145 | −6 | 0% |
| Uitkering, 50.000 tot 80.000 | 64.400 | +760 | +49 | 0 | 0% |
| Uitkering, 80.000 tot 100.000 | 5.200 | +750 | +4 | 0 | 0% |
| Uitkering, 100.000 tot 150.000 | 2.500 | +610 | +2 | 0 | 0% |
| Uitkering, 150.000 tot 200.000 | 300 | −140 | 0 | 0 | 0% |
| Uitkering, 200.000 tot 300.000 | 200 | −3.270 | −1 | −1 | 0% |
| **Uitkering, alle klassen** | 1.189.100 | +250 | +294 | −194 | 14% |
| Pensioen, tot 30.000 | 2.009.200 | +940 | +1.895 | 0 | 0% |
| Pensioen, 30.000 tot 50.000 | 881.200 | +310 | +275 | −27 | 2% |
| Pensioen, 50.000 tot 80.000 | 341.800 | +670 | +228 | 0 | 0% |
| Pensioen, 80.000 tot 100.000 | 60.300 | +590 | +36 | 0 | 0% |
| Pensioen, 100.000 tot 150.000 | 39.400 | +590 | +23 | 0 | 0% |
| Pensioen, 150.000 tot 200.000 | 8.400 | −320 | −3 | −4 | 0% |
| Pensioen, 200.000 tot 300.000 | 4.400 | −3.380 | −15 | −15 | 1% |
| Pensioen, 300.000 en meer | 2.400 | −4.410 | −11 | −11 | 1% |
| **Pensioen, alle klassen** | 3.347.100 | +730 | +2.429 | −56 | 4% |

Jaar 1, met overgangsgarantie: niemand gaat erop achteruit, het stelsel kost dan +9,4 miljard per jaar (+1,4 miljard voor de garantie).
Eindbeeld, als ook de mkb-winstvrijstelling boven 50.000 euro winst weg is: +7,3 miljard, verliezen −2,0 miljard, waarvan 35% bij werknemers boven 200.000 euro en zzp'ers boven 150.000 euro.
Niet in het model: 20.500 meewerkend gezinslid, 92.700 overige zelfstandige, 1.384.300 (school)kind of student.

**Aansluiting op de doorrekening.** Dit model komt op 8,0 miljard per jaar. Het landelijke model op huishoudens (`landelijk.py`) komt ook op 8,0 miljard, plus 0,5 voor zelfstandigen. De rij in punt 6 is 7,5 tot 8,5.

**Aannames, allemaal eigen schatting.**

- Het CBS geeft acht inkomensklassen. Binnen een klasse verdelen we de personen met een dalende curve die past bij het gemiddelde van die klasse, en boven 200.000 euro met een Pareto-staart. Zo ontstaan de klassen 50.000 tot 80.000, 80.000 tot 100.000, 100.000 tot 150.000, 150.000 tot 200.000, 200.000 tot 300.000 en 300.000 en meer.
- Persoonlijk inkomen telt als bruto loon, winst, uitkering of pensioen. De inkomens zijn van 2024 en niet geïndexeerd naar 2026.
- De plaats in het huishouden komt per inkomensklasse uit 83931NED: zonder partner, met partner of inwonend, zoals een volwassen kind thuis. Tussen 50.000 en 100.000 euro woont 4% in, onder 20.000 euro 24%. Welk deel kinderen heeft, komt uit 83932NED en is voor elke klasse gelijk genomen. Wie inwoont, krijgt de extra korting voor alleenstaanden niet.
- Bij een paar telt de eigen belasting voor de persoon zelf en tellen zorgtoeslag, kindgebonden budget en kindbedrag voor de helft.
- Een zzp'er is hier een "zelfstandige ondernemer" volgens het CBS, met urencriterium. Een dga rekenen we als werknemer, zonder zelfstandigenaftrek en mkb-winstvrijstelling. Box 2 zit er niet in.
- Studenten, meewerkende gezinsleden en overige zelfstandigen zitten er niet in.

**Controle van de bovenkant.** Volgens CBS, Materiële welvaart in Nederland 2024, tabel 6.2.1 (2022, voorlopig, persoonlijk primair inkomen) had 1,7% van de werknemers (115.500) en 2,0% van de zzp'ers (21.400) een inkomen tussen 150.000 en 200.000 euro; de tabel stopt bij 200.000 euro. Ons model telt in 2024 76.100 werknemers en 29.100 zzp'ers in die klasse. Het primair inkomen bevat ook de premies van de werkgever en ligt daardoor hoger dan het persoonlijk inkomen.

**Mkb-winstvrijstelling tegen het toptarief (besluit 18 november 2026).** In het GLP-stelsel gaat de mkb-winstvrijstelling volledig af, ook tegen het toptarief van 49,5%. Nu telt die aftrek in de hoogste schijf tegen 37,56%. Dat is een bewuste keuze voor eenvoud en om loon en winst dicht bij elkaar te houden. Het scheelt een zzp'er met 150.000 euro winst na acht jaar ongeveer 1.500 euro per jaar en op termijn, als de vrijstelling boven 50.000 euro winst weg is, hooguit ongeveer 760 euro. De kosten, ruw 0,2 tot 0,3 miljard per jaar, zitten in de uitkomst van het model en zijn niet apart doorgerekend.

### Varianten

"Huidig" is hier de werkhypothese na het besluit van 18 november. 150.000 euro winst is niet hetzelfde als 150.000 euro loon. Een werknemer krijgt naast zijn loon pensioenpremie en verzekeringen tegen ziekte, arbeidsongeschiktheid en werkloosheid via de werkgever. Een zzp'er betaalt die uit zijn winst.

- **Variant B, breder spreiden (alleen ter vergelijking):** een extra afbouw van de werkkorting boven 80.000 euro, met 2% of 4%, en een zorgbijdrage boven 150.000 euro van 4,85%, 2,5% of nul, steeds met het maximum van 5.000 euro. De opdracht vroeg een afbouw van de kortingen vanaf circa 80.000 euro; in de werkhypothese bouwen ze al eerder af.
- **Variant C, zzp'er en werknemer gelijktrekken:** de mkb-winstvrijstelling boven 50.000 euro winst blijft.
- **B+C:** beide.

| Variant | Omslagpunt werknemer | Omslagpunt zzp'er | Aandeel 200k+ in de rekening | Aandeel 80k-200k | Hoogste marginale druk | Netto kosten stelsel, mld (verschil met nu) |
| --- | --- | --- | --- | --- | --- | --- |
| Huidig (werkhypothese) | 172.000 | 160.000 | 30% | 19% | 62% (ouder, 100k) **boven 60%** | +8,0 (+0,0) |
| B: werkkorting 2% extra af boven 80.000 euro, zorgbijdrage 4,85% | 103.000 | 112.000 | 27% | 27% | 64% (ouder, 100k) **boven 60%** | +7,7 (−0,3) |
| B: werkkorting 2% extra af boven 80.000 euro, zorgbijdrage 2,5% | 103.000 | 112.000 | 22% | 27% | 64% (ouder, 100k) **boven 60%** | +7,9 (−0,1) |
| B: werkkorting 2% extra af boven 80.000 euro, geen zorgbijdrage | 103.000 | 112.000 | 4% | 32% | 64% (ouder, 100k) **boven 60%** | +8,3 (+0,3) |
| B: werkkorting 4% extra af boven 80.000 euro, zorgbijdrage 4,85% | 93.000 | 102.000 | 25% | 33% | 66% (ouder, 100k) **boven 60%** | +7,5 (−0,4) |
| B: werkkorting 4% extra af boven 80.000 euro, zorgbijdrage 2,5% | 93.000 | 102.000 | 20% | 34% | 66% (ouder, 100k) **boven 60%** | +7,7 (−0,3) |
| B: werkkorting 4% extra af boven 80.000 euro, geen zorgbijdrage | 93.000 | 102.000 | 4% | 39% | 66% (ouder, 100k) **boven 60%** | +8,1 (+0,1) |
| C: mkb-winstvrijstelling blijft boven 50.000 euro winst | 172.000 | geen | 24% | 18% | 62% (ouder, 100k) **boven 60%** | +8,6 (+0,6) |
| B+C: 2% extra af, zorgbijdrage 2,5%, mkb-winstvrijstelling blijft | 103.000 | geen | 17% | 26% | 64% (ouder, 100k) **boven 60%** | +8,5 (+0,6) |
| B+C: 4% extra af, geen zorgbijdrage, mkb-winstvrijstelling blijft | 93.000 | geen | 0% | 38% | 66% (ouder, 100k) **boven 60%** | +8,7 (+0,7) |

Omslagpunt: bruto inkomen waarboven een alleenstaande er structureel op achteruitgaat. De rekening: alle verliezen samen. Marginale druk op 60, 80, 100, 120, 150 en 200 duizend euro, voor een alleenstaande en voor een ouder (eenverdiener met kinderen van 3 en 7). Boven 60% is een variant afgekeurd; de werkhypothese zit daar zelf al boven.

| Variant | Alleenstaande 60k | Alleenstaande 80k | Alleenstaande 100k | Alleenstaande 120k | Alleenstaande 150k | Alleenstaande 200k | Ouder 60k | Ouder 80k | Ouder 100k | Ouder 120k | Ouder 150k | Ouder 200k |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Huidig (werkhypothese) | 53% | 56% | 56% | 56% | 54% | 54% | 59% | 62% | 62% | 56% | 54% | 54% |
| B: werkkorting 2% extra af boven 80.000 euro, zorgbijdrage 4,85% | 53% | 58% | 58% | 50% | 54% | 54% | 59% | 64% | 64% | 50% | 54% | 54% |
| B: werkkorting 2% extra af boven 80.000 euro, zorgbijdrage 2,5% | 53% | 58% | 58% | 50% | 52% | 52% | 59% | 64% | 64% | 50% | 52% | 52% |
| B: werkkorting 2% extra af boven 80.000 euro, geen zorgbijdrage | 53% | 58% | 58% | 50% | 50% | 50% | 59% | 64% | 64% | 50% | 50% | 50% |
| B: werkkorting 4% extra af boven 80.000 euro, zorgbijdrage 4,85% | 53% | 60% | 60% | 50% | 54% | 54% | 59% | 66% | 66% | 50% | 54% | 54% |
| B: werkkorting 4% extra af boven 80.000 euro, zorgbijdrage 2,5% | 53% | 60% | 60% | 50% | 52% | 52% | 59% | 66% | 66% | 50% | 52% | 52% |
| B: werkkorting 4% extra af boven 80.000 euro, geen zorgbijdrage | 53% | 60% | 60% | 50% | 50% | 50% | 59% | 66% | 66% | 50% | 50% | 50% |
| C: mkb-winstvrijstelling blijft boven 50.000 euro winst | 53% | 56% | 56% | 56% | 54% | 54% | 59% | 62% | 62% | 56% | 54% | 54% |
| B+C: 2% extra af, zorgbijdrage 2,5%, mkb-winstvrijstelling blijft | 53% | 58% | 58% | 50% | 52% | 52% | 59% | 64% | 64% | 50% | 52% | 52% |
| B+C: 4% extra af, geen zorgbijdrage, mkb-winstvrijstelling blijft | 53% | 60% | 60% | 50% | 50% | 50% | 59% | 66% | 66% | 50% | 50% | 50% |

**Huidig (werkhypothese)**

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 22% | 58% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 9% | 21% |
| 50.000 tot 80.000 | 2.840.300 | +390 | +1.118 | 20% | 15% |
| 80.000 tot 100.000 | 704.800 | +270 | +190 | 6% | 3% |
| 100.000 tot 150.000 | 524.400 | +200 | +104 | 7% | 2% |
| 150.000 tot 200.000 | 123.000 | −520 | −64 | 6% | 0% |
| 200.000 tot 300.000 | 62.400 | −3.810 | −237 | 17% | 0% |
| 300.000 en meer | 35.400 | −5.300 | −188 | 13% | 0% |
| **Alle klassen** | 12.997.200 | +610 | +7.983 | 100% | 100% |

**B: werkkorting 2% extra af boven 80.000 euro, zorgbijdrage 4,85%**

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 20% | 59% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 8% | 21% |
| 50.000 tot 80.000 | 2.840.300 | +390 | +1.118 | 18% | 15% |
| 80.000 tot 100.000 | 704.800 | +110 | +78 | 9% | 2% |
| 100.000 tot 150.000 | 524.400 | −70 | −36 | 12% | 2% |
| 150.000 tot 200.000 | 123.000 | −520 | −64 | 6% | 0% |
| 200.000 tot 300.000 | 62.400 | −3.810 | −237 | 15% | 0% |
| 300.000 en meer | 35.400 | −5.300 | −188 | 12% | 0% |
| **Alle klassen** | 12.997.200 | +590 | +7.730 | 100% | 100% |

**B: werkkorting 2% extra af boven 80.000 euro, zorgbijdrage 2,5%**

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 22% | 59% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 9% | 21% |
| 50.000 tot 80.000 | 2.840.300 | +390 | +1.118 | 20% | 15% |
| 80.000 tot 100.000 | 704.800 | +110 | +78 | 11% | 2% |
| 100.000 tot 150.000 | 524.400 | −70 | −36 | 14% | 2% |
| 150.000 tot 200.000 | 123.000 | −70 | −9 | 3% | 0% |
| 200.000 tot 300.000 | 62.400 | −2.040 | −127 | 9% | 0% |
| 300.000 en meer | 35.400 | −5.080 | −180 | 13% | 0% |
| **Alle klassen** | 12.997.200 | +610 | +7.904 | 100% | 100% |

**B: werkkorting 2% extra af boven 80.000 euro, geen zorgbijdrage**

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 27% | 59% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 11% | 21% |
| 50.000 tot 80.000 | 2.840.300 | +390 | +1.118 | 25% | 15% |
| 80.000 tot 100.000 | 704.800 | +110 | +78 | 13% | 2% |
| 100.000 tot 150.000 | 524.400 | −70 | −36 | 17% | 2% |
| 150.000 tot 200.000 | 123.000 | +400 | +50 | 1% | 1% |
| 200.000 tot 300.000 | 62.400 | +170 | +11 | 2% | 0% |
| 300.000 en meer | 35.400 | −300 | −11 | 2% | 0% |
| **Alle klassen** | 12.997.200 | +640 | +8.270 | 100% | 100% |

**B: werkkorting 4% extra af boven 80.000 euro, zorgbijdrage 4,85%**

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 18% | 59% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 8% | 22% |
| 50.000 tot 80.000 | 2.840.300 | +390 | +1.118 | 17% | 15% |
| 80.000 tot 100.000 | 704.800 | −50 | −34 | 13% | 2% |
| 100.000 tot 150.000 | 524.400 | −220 | −113 | 15% | 2% |
| 150.000 tot 200.000 | 123.000 | −520 | −64 | 5% | 0% |
| 200.000 tot 300.000 | 62.400 | −3.810 | −237 | 14% | 0% |
| 300.000 en meer | 35.400 | −5.300 | −188 | 11% | 0% |
| **Alle klassen** | 12.997.200 | +580 | +7.540 | 100% | 100% |

**B: werkkorting 4% extra af boven 80.000 euro, zorgbijdrage 2,5%**

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 20% | 59% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 8% | 21% |
| 50.000 tot 80.000 | 2.840.300 | +390 | +1.118 | 18% | 15% |
| 80.000 tot 100.000 | 704.800 | −50 | −34 | 14% | 2% |
| 100.000 tot 150.000 | 524.400 | −220 | −113 | 17% | 2% |
| 150.000 tot 200.000 | 123.000 | −70 | −9 | 3% | 0% |
| 200.000 tot 300.000 | 62.400 | −2.040 | −127 | 8% | 0% |
| 300.000 en meer | 35.400 | −5.080 | −180 | 11% | 0% |
| **Alle klassen** | 12.997.200 | +590 | +7.714 | 100% | 100% |

**B: werkkorting 4% extra af boven 80.000 euro, geen zorgbijdrage**

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 24% | 59% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 10% | 21% |
| 50.000 tot 80.000 | 2.840.300 | +390 | +1.118 | 23% | 15% |
| 80.000 tot 100.000 | 704.800 | −50 | −34 | 18% | 2% |
| 100.000 tot 150.000 | 524.400 | −220 | −113 | 21% | 2% |
| 150.000 tot 200.000 | 123.000 | +400 | +50 | 1% | 1% |
| 200.000 tot 300.000 | 62.400 | +170 | +11 | 1% | 0% |
| 300.000 en meer | 35.400 | −300 | −11 | 2% | 0% |
| **Alle klassen** | 12.997.200 | +620 | +8.080 | 100% | 100% |

**C: mkb-winstvrijstelling blijft boven 50.000 euro winst**

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 25% | 56% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 11% | 20% |
| 50.000 tot 80.000 | 2.840.300 | +420 | +1.206 | 22% | 15% |
| 80.000 tot 100.000 | 704.800 | +400 | +278 | 7% | 4% |
| 100.000 tot 150.000 | 524.400 | +570 | +298 | 7% | 4% |
| 150.000 tot 200.000 | 123.000 | +380 | +46 | 4% | 1% |
| 200.000 tot 300.000 | 62.400 | −2.520 | −157 | 14% | 0% |
| 300.000 en meer | 35.400 | −3.230 | −114 | 11% | 0% |
| **Alle klassen** | 12.997.200 | +660 | +8.616 | 100% | 100% |

**B+C: 2% extra af, zorgbijdrage 2,5%, mkb-winstvrijstelling blijft**

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 25% | 56% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 10% | 20% |
| 50.000 tot 80.000 | 2.840.300 | +420 | +1.206 | 22% | 15% |
| 80.000 tot 100.000 | 704.800 | +240 | +166 | 11% | 3% |
| 100.000 tot 150.000 | 524.400 | +300 | +158 | 14% | 3% |
| 150.000 tot 200.000 | 123.000 | +830 | +101 | 2% | 1% |
| 200.000 tot 300.000 | 62.400 | −750 | −47 | 7% | 0% |
| 300.000 en meer | 35.400 | −3.010 | −107 | 10% | 0% |
| **Alle klassen** | 12.997.200 | +660 | +8.537 | 100% | 100% |

**B+C: 4% extra af, geen zorgbijdrage, mkb-winstvrijstelling blijft**

| Inkomensklasse (persoonlijk inkomen) | Personen | Gemiddelde verandering per persoon | Totaal (mln) | Aandeel in alle verliezen | Aandeel in alle winsten |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +5.193 | 27% | 56% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +1.866 | 11% | 20% |
| 50.000 tot 80.000 | 2.840.300 | +420 | +1.206 | 24% | 15% |
| 80.000 tot 100.000 | 704.800 | +80 | +54 | 18% | 3% |
| 100.000 tot 150.000 | 524.400 | +150 | +80 | 20% | 3% |
| 150.000 tot 200.000 | 123.000 | +1.300 | +160 | 0% | 2% |
| 200.000 tot 300.000 | 62.400 | +1.460 | +91 | 0% | 1% |
| 300.000 en meer | 35.400 | +1.770 | +63 | 0% | 1% |
| **Alle klassen** | 12.997.200 | +670 | +8.713 | 100% | 100% |

## Het stelsel eerlijker verdelen: de zoektocht

Stand 18 november 2026. Eigen schatting, werkhypothese: een econoom en het CPB moeten dit nog narekenen. Gedragseffecten zitten er niet in. Bij elke set blijft het risico dat hoge inkomens uitwijken naar een bv, minder gaan werken of vertrekken; een lagere bijdrage maakt dat risico kleiner, hoeveel is niet te zeggen.

**Besluit 18 november 2026: set 1, alles naar de top, met een marge van 100 euro.** Die set staat sindsdien in `rekenhulp.py`. Het script zoekt vanaf de werkhypothese van 16 november, zodat de uitkomst hieronder reproduceerbaar blijft.

```
python3 zoek_verdeling.py              # strikte eisen
python3 zoek_verdeling.py --marge 100  # eis 5 en 5b met een marge van 100 euro per jaar
```

Het script zoekt met een raster over acht knoppen (14.580 punten, daarna fijner rond de beste) naar een stelsel dat goedkoper is en de bijdrage van de top verkleint, zonder dat iemand anders meer gaat betalen. De eisen staan bovenin `zoek_verdeling.py`. Ze zijn op drie plekken bijgesteld ten opzichte van de opdracht: het startpunt is 8,0 miljard in plaats van 4, de knoppen liggen rond de werkhypothese en de marginale druk mag niet hoger worden dan toen (56% en 62%) in plaats van hooguit 55% en 58%. De parameters staan in `zoek_verdeling.json` en `zoek_verdeling_marge100.json`.

### Strikte eisen: geen geldige set

Raster: 14580 punten grof en 0 fijn. Geldig en goedkoper: 0. Werkhypothese: +8,0 miljard per jaar, verlies van de top −817 miljoen.
Punten die geld besparen maar een eis schenden: 12761. Per eis: eis 3: 6566, eis 4: 2184, eis 5: 12761, eis 5b: 12738.

Geen enkel punt in het raster bespaart geld zonder een eis te schenden.

### Dichtstbijzijnde ongeldige set

Bespaart +0,4 miljard, maar strandt op: eis 5: Het gezin (Mark en Fatima) (200 euro); eis 5: Paar zonder kinderen, twee werkenden 200k (83 euro); eis 5: Tweeverdieners, twee kinderen 200k (83 euro).

| Knop | Werkhypothese | Deze set |
| --- | --- | --- |
| Algemene korting (euro) | 3.770 | 3.770 |
| Afbouw algemene korting vanaf (euro) | 30.000 | 30.000 |
| Afbouw algemene korting | 8% | 8% |
| Werkkorting maximum (euro) | 5.400 | 5.400 |
| Afbouw werkkorting vanaf (euro) | 45.000 | **40.000** |
| Afbouw werkkorting | 7% | **6%** |
| Grens toptarief (euro) | 80.000 | 80.000 |
| Mkb-winstvrijstelling boven 50.000 euro winst, rest | 50% | 50% |
| Zorgbijdrage boven 150.000 euro | 4,85% | 4,85% (nu) |
| Basistarief | 35,75% en 37,56% | ongewijzigd |

### De gekozen set (18 november 2026)

Voldoet niet: eis 5 (Het gezin (Mark en Fatima)); eis 5 (Paar zonder kinderen, twee werkenden 200k); eis 5 (Tweeverdieners, twee kinderen 200k); eis 5b (Alleenstaande werknemer 25k); eis 5b (Paar zonder kinderen, twee werkenden 100k). Netto kosten +8,0 miljard (−0,0 ten opzichte van de werkhypothese), verlies van de top −418 miljoen (was −817), omslagpunt werknemer 172000 en zzp'er 160000 euro.

Geschreven: rekenhulp/zoek_verdeling.json

Elke knop die geld bespaart, raakt een voorbeeldhuishouden dat in de werkhypothese net op een plus staat of al inlevert. Onder de strikte lezing van eis 5 kan het stelsel dus niet goedkoper zonder nieuwe verliezers.

### Met een marge van 100 euro per jaar: drie sets

De rekenhulp noemt een verschil tot 100 euro per jaar al "gelijk gebleven" (`landelijk.py --verdeling`). Met diezelfde marge op eis 5 en 5b zijn er wel sets. Wie het meest won, levert een deel van die winst in, zodat niet een kleine groep de rekening draagt. Middeninkomens gaan er nog steeds op vooruit, alleen iets minder.

Met marge: bij eis 5 en 5b telt een verschil tot 100 euro per jaar per voorbeeldhuishouden als gelijk.

Raster: 14580 punten grof en 5184 fijn. Geldig en goedkoper: 56. Werkhypothese: +8,0 miljard per jaar, verlies van de top −817 miljoen.
Punten die geld besparen maar een eis schenden: 12758. Per eis: eis 3: 6566, eis 4: 2184, eis 5: 12746, eis 5b: 12657.

### Set 1

**Set 1, alles naar de top.** Voldoet aan alle eisen.

| Knop | Werkhypothese | Deze set |
| --- | --- | --- |
| Algemene korting (euro) | 3.770 | 3.770 |
| Afbouw algemene korting vanaf (euro) | 30.000 | **31.000** |
| Afbouw algemene korting | 8% | **8,5%** |
| Werkkorting maximum (euro) | 5.400 | **5.250** |
| Afbouw werkkorting vanaf (euro) | 45.000 | **47.500** |
| Afbouw werkkorting | 7% | 7% |
| Grens toptarief (euro) | 80.000 | 80.000 |
| Mkb-winstvrijstelling boven 50.000 euro winst, rest | 50% | 50% |
| Zorgbijdrage boven 150.000 euro | 4,85% | **4,85%, hooguit 5.000 euro** |
| Basistarief | 35,75% en 37,56% | ongewijzigd |

- Netto kosten stelsel: +8,0 miljard per jaar, −0,0 ten opzichte van de werkhypothese (+8,0).
- De knoppen besparen +0,5 miljard. Daarvan gaat +399 miljoen naar een kleinere bijdrage van de top en +40 miljoen naar een lager tekort.
- Verlies van de top: −418 miljoen (was −817).
- Omslagpunt werknemer 172.000 euro, zzp'er 160.000 euro.
- Hoogste marginale druk: alleenstaande 56% bij 120.000 euro, ouder 62% bij 102.000 euro. Haalt de 55% en 58% uit de oorspronkelijke eis niet, net als de werkhypothese.
- Een extra werkdag levert in elk voorbeeld iets op; het minst +90 euro per dag.
- Middeninkomens tussen 50.000 en 80.000 euro gaan er gemiddeld +390 euro per jaar op vooruit; in de werkhypothese was dat +430.

| Inkomensklasse | Personen | Gemiddelde verandering | In de werkhypothese | Totaal (mln) | Aandeel in alle verliezen |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +1.110 | +5.193 | 22% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +530 | +1.866 | 9% |
| 50.000 tot 80.000 | 2.840.300 | +390 | +430 | +1.118 | 20% |
| 80.000 tot 100.000 | 704.800 | +270 | +250 | +190 | 6% |
| 100.000 tot 150.000 | 524.400 | +200 | +180 | +104 | 7% |
| 150.000 tot 200.000 | 123.000 | −520 | −520 | −64 | 6% |
| 200.000 tot 300.000 | 62.400 | −3.810 | −4.110 | −237 | 17% |
| 300.000 en meer | 35.400 | −5.300 | −17.230 | −188 | 13% |

| Huishouden | 15.000 | 25.000 | 35.000 | 50.000 | 75.000 | 100.000 | 150.000 | 200.000 | 300.000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Alleenstaande werknemer | +2.470 | +120 (was +270) | +400 (was +490) | +810 (was +800) | +170 (was +280) | +420 (was +390) | +990 | −1.440 | −4.010 (was −6.290) |
| Paar zonder kinderen, twee werkenden | +3.730 | +3.540 | +2.340 (was +2.490) | +3.520 (was +3.600) | +880 (was +1.020) | +70 (was +230) | −370 (was −400) | −230 (was −160) | −2.620 (was −2.640) |
| Tweeverdieners, twee kinderen | +3.070 | +2.880 | +1.590 (was +1.740) | +3.510 (was +3.600) | +3.460 (was +3.600) | +1.810 (was +1.960) | −100 (was −130) | −260 (was −190) | −2.650 (was −2.670) |
| Eenverdiener, twee kinderen | +2.610 | +250 (was +400) | +230 (was +320) | +1.810 (was +1.800) | +1.730 (was +1.850) | +2.390 (was +2.360) | +3.190 | +760 | −1.810 (was −4.090) |
| Alleenstaande ouder, één kind | +2.910 | +2.590 (was +2.740) | +1.220 (was +1.310) | +1.880 (was +1.870) | +1.630 (was +1.740) | +2.280 (was +2.260) | +960 | −1.470 | −4.040 (was −6.320) |
| Zzp'er | +3.840 | +1.470 (was +1.620) | +300 (was +410) | +1.490 (was +1.440) | +170 (was +250) | +830 (was +800) | +580 | −2.660 | −6.860 (was −9.130) |
| AOW met pensioen | +1.540 | +60 | +110 (was +50) | +350 (was +370) | +490 (was +630) | +760 | +760 | −1.670 | −4.240 (was −6.520) |
| Uitkering | −90 | −90 |  |  |  |  |  |  |  |

**Set 1, helft naar de top, helft naar het tekort.** Voldoet aan alle eisen.

| Knop | Werkhypothese | Deze set |
| --- | --- | --- |
| Algemene korting (euro) | 3.770 | 3.770 |
| Afbouw algemene korting vanaf (euro) | 30.000 | **31.000** |
| Afbouw algemene korting | 8% | **8,5%** |
| Werkkorting maximum (euro) | 5.400 | **5.250** |
| Afbouw werkkorting vanaf (euro) | 45.000 | **47.500** |
| Afbouw werkkorting | 7% | 7% |
| Grens toptarief (euro) | 80.000 | 80.000 |
| Mkb-winstvrijstelling boven 50.000 euro winst, rest | 50% | 50% |
| Zorgbijdrage boven 150.000 euro | 4,85% | **4%** |
| Basistarief | 35,75% en 37,56% | ongewijzigd |

- Netto kosten stelsel: +7,7 miljard per jaar, −0,3 ten opzichte van de werkhypothese (+8,0).
- De knoppen besparen +0,5 miljard. Daarvan gaat +140 miljoen naar een kleinere bijdrage van de top en +310 miljoen naar een lager tekort.
- Verlies van de top: −678 miljoen (was −817).
- Omslagpunt werknemer 176.000 euro, zzp'er 162.000 euro.
- Hoogste marginale druk: alleenstaande 56% bij 120.000 euro, ouder 62% bij 102.000 euro. Haalt de 55% en 58% uit de oorspronkelijke eis niet, net als de werkhypothese.
- Een extra werkdag levert in elk voorbeeld iets op; het minst +90 euro per dag.
- Middeninkomens tussen 50.000 en 80.000 euro gaan er gemiddeld +390 euro per jaar op vooruit; in de werkhypothese was dat +430.

| Inkomensklasse | Personen | Gemiddelde verandering | In de werkhypothese | Totaal (mln) | Aandeel in alle verliezen |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +1.110 | +5.193 | 18% |
| 30.000 tot 50.000 | 3.875.400 | +480 | +530 | +1.866 | 8% |
| 50.000 tot 80.000 | 2.840.300 | +390 | +430 | +1.118 | 17% |
| 80.000 tot 100.000 | 704.800 | +270 | +250 | +190 | 5% |
| 100.000 tot 150.000 | 524.400 | +200 | +180 | +104 | 6% |
| 150.000 tot 200.000 | 123.000 | −360 | −520 | −44 | 4% |
| 200.000 tot 300.000 | 62.400 | −3.360 | −4.110 | −210 | 12% |
| 300.000 en meer | 35.400 | −14.260 | −17.230 | −505 | 30% |

| Huishouden | 15.000 | 25.000 | 35.000 | 50.000 | 75.000 | 100.000 | 150.000 | 200.000 | 300.000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Alleenstaande werknemer | +2.470 | +120 (was +270) | +400 (was +490) | +810 (was +800) | +170 (was +280) | +420 (was +390) | +990 | −1.010 (was −1.440) | −5.010 (was −6.290) |
| Paar zonder kinderen, twee werkenden | +3.730 | +3.540 | +2.340 (was +2.490) | +3.520 (was +3.600) | +880 (was +1.020) | +70 (was +230) | −370 (was −400) | −230 (was −160) | −2.190 (was −2.640) |
| Tweeverdieners, twee kinderen | +3.070 | +2.880 | +1.590 (was +1.740) | +3.510 (was +3.600) | +3.460 (was +3.600) | +1.810 (was +1.960) | −100 (was −130) | −260 (was −190) | −2.220 (was −2.670) |
| Eenverdiener, twee kinderen | +2.610 | +250 (was +400) | +230 (was +320) | +1.810 (was +1.800) | +1.730 (was +1.850) | +2.390 (was +2.360) | +3.190 | +1.190 (was +760) | −2.810 (was −4.090) |
| Alleenstaande ouder, één kind | +2.910 | +2.590 (was +2.740) | +1.220 (was +1.310) | +1.880 (was +1.870) | +1.630 (was +1.740) | +2.280 (was +2.260) | +960 | −1.040 (was −1.470) | −5.040 (was −6.320) |
| Zzp'er | +3.840 | +1.470 (was +1.620) | +300 (was +410) | +1.490 (was +1.440) | +170 (was +250) | +830 (was +800) | +580 | −2.230 (was −2.660) | −7.860 (was −9.130) |
| AOW met pensioen | +1.540 | +60 | +110 (was +50) | +350 (was +370) | +490 (was +630) | +760 | +760 | −1.240 (was −1.670) | −5.240 (was −6.520) |
| Uitkering | −90 | −90 |  |  |  |  |  |  |  |


### Set 2

**Set 2, alles naar de top.** Voldoet aan alle eisen.

| Knop | Werkhypothese | Deze set |
| --- | --- | --- |
| Algemene korting (euro) | 3.770 | **3.735** |
| Afbouw algemene korting vanaf (euro) | 30.000 | **31.000** |
| Afbouw algemene korting | 8% | **8,5%** |
| Werkkorting maximum (euro) | 5.400 | **5.250** |
| Afbouw werkkorting vanaf (euro) | 45.000 | **47.500** |
| Afbouw werkkorting | 7% | **6,5%** |
| Grens toptarief (euro) | 80.000 | 80.000 |
| Mkb-winstvrijstelling boven 50.000 euro winst, rest | 50% | 50% |
| Zorgbijdrage boven 150.000 euro | 4,85% | **4,85%, hooguit 5.000 euro** |
| Basistarief | 35,75% en 37,56% | ongewijzigd |

- Netto kosten stelsel: +8,0 miljard per jaar, −0,0 ten opzichte van de werkhypothese (+8,0).
- De knoppen besparen +0,5 miljard. Daarvan gaat +399 miljoen naar een kleinere bijdrage van de top en +18 miljoen naar een lager tekort.
- Verlies van de top: −418 miljoen (was −817).
- Omslagpunt werknemer 172.000 euro, zzp'er 160.000 euro.
- Hoogste marginale druk: alleenstaande 56% bij 127.000 euro, ouder 62% bij 102.000 euro. Haalt de 55% en 58% uit de oorspronkelijke eis niet, net als de werkhypothese.
- Een extra werkdag levert in elk voorbeeld iets op; het minst +90 euro per dag.
- Middeninkomens tussen 50.000 en 80.000 euro gaan er gemiddeld +430 euro per jaar op vooruit; in de werkhypothese was dat +430.

| Inkomensklasse | Personen | Gemiddelde verandering | In de werkhypothese | Totaal (mln) | Aandeel in alle verliezen |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.040 | +1.110 | +5.024 | 26% |
| 30.000 tot 50.000 | 3.875.400 | +450 | +530 | +1.732 | 11% |
| 50.000 tot 80.000 | 2.840.300 | +430 | +430 | +1.207 | 19% |
| 80.000 tot 100.000 | 704.800 | +460 | +250 | +322 | 3% |
| 100.000 tot 150.000 | 524.400 | +400 | +180 | +209 | 2% |
| 150.000 tot 200.000 | 123.000 | −520 | −520 | −64 | 7% |
| 200.000 tot 300.000 | 62.400 | −3.810 | −4.110 | −237 | 18% |
| 300.000 en meer | 35.400 | −5.300 | −17.230 | −188 | 14% |

| Huishouden | 15.000 | 25.000 | 35.000 | 50.000 | 75.000 | 100.000 | 150.000 | 200.000 | 300.000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Alleenstaande werknemer | +2.430 (was +2.470) | +80 (was +270) | +360 (was +490) | +790 (was +800) | +270 (was +280) | +680 (was +390) | +990 | −1.440 | −4.010 (was −6.290) |
| Paar zonder kinderen, twee werkenden | +3.660 (was +3.730) | +3.470 (was +3.540) | +2.270 (was +2.490) | +3.450 (was +3.600) | +820 (was +1.020) | +100 (was +230) | −130 (was −400) | −170 (was −160) | −2.350 (was −2.640) |
| Tweeverdieners, twee kinderen | +3.000 (was +3.070) | +2.810 (was +2.880) | +1.520 (was +1.740) | +3.440 (was +3.600) | +3.400 (was +3.600) | +1.830 (was +1.960) | +140 (was −130) | −200 (was −190) | −2.390 (was −2.670) |
| Eenverdiener, twee kinderen | +2.570 (was +2.610) | +220 (was +400) | +200 (was +320) | +1.790 (was +1.800) | +1.840 (was +1.850) | +2.650 (was +2.360) | +3.190 | +760 | −1.810 (was −4.090) |
| Alleenstaande ouder, één kind | +2.880 (was +2.910) | +2.550 (was +2.740) | +1.190 (was +1.310) | +1.850 (was +1.870) | +1.740 | +2.540 (was +2.260) | +960 | −1.470 | −4.040 (was −6.320) |
| Zzp'er | +3.810 (was +3.840) | +1.430 (was +1.620) | +270 (was +410) | +1.460 (was +1.440) | +280 (was +250) | +1.090 (was +800) | +580 | −2.660 | −6.860 (was −9.130) |
| AOW met pensioen | +1.510 (was +1.540) | +20 (was +60) | +70 (was +50) | +320 (was +370) | +460 (was +630) | +760 | +760 | −1.670 | −4.240 (was −6.520) |
| Uitkering | −130 (was −90) | −130 (was −90) |  |  |  |  |  |  |  |

**Set 2, helft naar de top, helft naar het tekort.** Voldoet aan alle eisen.

| Knop | Werkhypothese | Deze set |
| --- | --- | --- |
| Algemene korting (euro) | 3.770 | **3.735** |
| Afbouw algemene korting vanaf (euro) | 30.000 | **31.000** |
| Afbouw algemene korting | 8% | **8,5%** |
| Werkkorting maximum (euro) | 5.400 | **5.250** |
| Afbouw werkkorting vanaf (euro) | 45.000 | **47.500** |
| Afbouw werkkorting | 7% | **6,5%** |
| Grens toptarief (euro) | 80.000 | 80.000 |
| Mkb-winstvrijstelling boven 50.000 euro winst, rest | 50% | 50% |
| Zorgbijdrage boven 150.000 euro | 4,85% | **4%** |
| Basistarief | 35,75% en 37,56% | ongewijzigd |

- Netto kosten stelsel: +7,7 miljard per jaar, −0,3 ten opzichte van de werkhypothese (+8,0).
- De knoppen besparen +0,5 miljard. Daarvan gaat +140 miljoen naar een kleinere bijdrage van de top en +288 miljoen naar een lager tekort.
- Verlies van de top: −678 miljoen (was −817).
- Omslagpunt werknemer 176.000 euro, zzp'er 162.000 euro.
- Hoogste marginale druk: alleenstaande 56% bij 127.000 euro, ouder 62% bij 102.000 euro. Haalt de 55% en 58% uit de oorspronkelijke eis niet, net als de werkhypothese.
- Een extra werkdag levert in elk voorbeeld iets op; het minst +90 euro per dag.
- Middeninkomens tussen 50.000 en 80.000 euro gaan er gemiddeld +430 euro per jaar op vooruit; in de werkhypothese was dat +430.

| Inkomensklasse | Personen | Gemiddelde verandering | In de werkhypothese | Totaal (mln) | Aandeel in alle verliezen |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.040 | +1.110 | +5.024 | 21% |
| 30.000 tot 50.000 | 3.875.400 | +450 | +530 | +1.732 | 9% |
| 50.000 tot 80.000 | 2.840.300 | +430 | +430 | +1.207 | 15% |
| 80.000 tot 100.000 | 704.800 | +460 | +250 | +322 | 2% |
| 100.000 tot 150.000 | 524.400 | +400 | +180 | +209 | 2% |
| 150.000 tot 200.000 | 123.000 | −360 | −520 | −44 | 5% |
| 200.000 tot 300.000 | 62.400 | −3.360 | −4.110 | −210 | 13% |
| 300.000 en meer | 35.400 | −14.260 | −17.230 | −505 | 32% |

| Huishouden | 15.000 | 25.000 | 35.000 | 50.000 | 75.000 | 100.000 | 150.000 | 200.000 | 300.000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Alleenstaande werknemer | +2.430 (was +2.470) | +80 (was +270) | +360 (was +490) | +790 (was +800) | +270 (was +280) | +680 (was +390) | +990 | −1.010 (was −1.440) | −5.010 (was −6.290) |
| Paar zonder kinderen, twee werkenden | +3.660 (was +3.730) | +3.470 (was +3.540) | +2.270 (was +2.490) | +3.450 (was +3.600) | +820 (was +1.020) | +100 (was +230) | −130 (was −400) | −170 (was −160) | −1.930 (was −2.640) |
| Tweeverdieners, twee kinderen | +3.000 (was +3.070) | +2.810 (was +2.880) | +1.520 (was +1.740) | +3.440 (was +3.600) | +3.400 (was +3.600) | +1.830 (was +1.960) | +140 (was −130) | −200 (was −190) | −1.960 (was −2.670) |
| Eenverdiener, twee kinderen | +2.570 (was +2.610) | +220 (was +400) | +200 (was +320) | +1.790 (was +1.800) | +1.840 (was +1.850) | +2.650 (was +2.360) | +3.190 | +1.190 (was +760) | −2.810 (was −4.090) |
| Alleenstaande ouder, één kind | +2.880 (was +2.910) | +2.550 (was +2.740) | +1.190 (was +1.310) | +1.850 (was +1.870) | +1.740 | +2.540 (was +2.260) | +960 | −1.040 (was −1.470) | −5.040 (was −6.320) |
| Zzp'er | +3.810 (was +3.840) | +1.430 (was +1.620) | +270 (was +410) | +1.460 (was +1.440) | +280 (was +250) | +1.090 (was +800) | +580 | −2.230 (was −2.660) | −7.860 (was −9.130) |
| AOW met pensioen | +1.510 (was +1.540) | +20 (was +60) | +70 (was +50) | +320 (was +370) | +460 (was +630) | +760 | +760 | −1.240 (was −1.670) | −5.240 (was −6.520) |
| Uitkering | −130 (was −90) | −130 (was −90) |  |  |  |  |  |  |  |


### Set 3

**Set 3, alles naar de top.** Voldoet niet: eis 6 (omslagpunt zzp'er 164000 tegen werknemer 185000).

| Knop | Werkhypothese | Deze set |
| --- | --- | --- |
| Algemene korting (euro) | 3.770 | 3.770 |
| Afbouw algemene korting vanaf (euro) | 30.000 | 30.000 |
| Afbouw algemene korting | 8% | **8,5%** |
| Werkkorting maximum (euro) | 5.400 | **5.250** |
| Afbouw werkkorting vanaf (euro) | 45.000 | **50.000** |
| Afbouw werkkorting | 7% | 7% |
| Grens toptarief (euro) | 80.000 | 80.000 |
| Mkb-winstvrijstelling boven 50.000 euro winst, rest | 50% | 50% |
| Zorgbijdrage boven 150.000 euro | 4,85% | **3%** |
| Basistarief | 35,75% en 37,56% | ongewijzigd |

- Netto kosten stelsel: +8,0 miljard per jaar, −0,0 ten opzichte van de werkhypothese (+8,0).
- De knoppen besparen +0,4 miljard. Daarvan gaat +304 miljoen naar een kleinere bijdrage van de top en +23 miljoen naar een lager tekort.
- Verlies van de top: −513 miljoen (was −817).
- Omslagpunt werknemer 185.000 euro, zzp'er 164.000 euro.
- Hoogste marginale druk: alleenstaande 56% bij 122.000 euro, ouder 62% bij 102.000 euro. Haalt de 55% en 58% uit de oorspronkelijke eis niet, net als de werkhypothese.
- Een extra werkdag levert in elk voorbeeld iets op; het minst +90 euro per dag.
- Middeninkomens tussen 50.000 en 80.000 euro gaan er gemiddeld +470 euro per jaar op vooruit; in de werkhypothese was dat +430.

| Inkomensklasse | Personen | Gemiddelde verandering | In de werkhypothese | Totaal (mln) | Aandeel in alle verliezen |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +1.110 | +5.193 | 22% |
| 30.000 tot 50.000 | 3.875.400 | +410 | +530 | +1.580 | 13% |
| 50.000 tot 80.000 | 2.840.300 | +470 | +430 | +1.323 | 15% |
| 80.000 tot 100.000 | 704.800 | +430 | +250 | +301 | 3% |
| 100.000 tot 150.000 | 524.400 | +300 | +180 | +159 | 4% |
| 150.000 tot 200.000 | 123.000 | −170 | −520 | −21 | 4% |
| 200.000 tot 300.000 | 62.400 | −2.480 | −4.110 | −155 | 11% |
| 300.000 en meer | 35.400 | −10.770 | −17.230 | −382 | 28% |

| Huishouden | 15.000 | 25.000 | 35.000 | 50.000 | 75.000 | 100.000 | 150.000 | 200.000 | 300.000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Alleenstaande werknemer | +2.470 | +120 (was +270) | +310 (was +490) | +900 (was +800) | +310 (was +280) | +590 (was +390) | +990 | −510 (was −1.440) | −3.510 (was −6.290) |
| Paar zonder kinderen, twee werkenden | +3.730 | +3.540 | +2.340 (was +2.490) | +3.440 (was +3.600) | +970 (was +1.020) | +80 (was +230) | −100 (was −400) | −140 (was −160) | −1.520 (was −2.640) |
| Tweeverdieners, twee kinderen | +3.070 | +2.880 | +1.590 (was +1.740) | +3.430 (was +3.600) | +3.550 (was +3.600) | +1.810 (was +1.960) | +170 (was −130) | −170 (was −190) | −1.550 (was −2.670) |
| Eenverdiener, twee kinderen | +2.610 | +250 (was +400) | +150 (was +320) | +1.900 (was +1.800) | +1.880 (was +1.850) | +2.560 (was +2.360) | +3.190 | +1.690 (was +760) | −1.310 (was −4.090) |
| Alleenstaande ouder, één kind | +2.910 | +2.590 (was +2.740) | +1.140 (was +1.310) | +1.970 (was +1.870) | +1.770 (was +1.740) | +2.460 (was +2.260) | +960 | −540 (was −1.470) | −3.540 (was −6.320) |
| Zzp'er | +3.840 | +1.470 (was +1.620) | +260 (was +410) | +1.580 (was +1.440) | +260 (was +250) | +1.000 (was +800) | +580 | −1.730 (was −2.660) | −6.360 (was −9.130) |
| AOW met pensioen | +1.540 | +60 | +20 (was +50) | +270 (was +370) | +460 (was +630) | +760 | +760 | −740 (was −1.670) | −3.740 (was −6.520) |
| Uitkering | −90 | −90 |  |  |  |  |  |  |  |

**Set 3, helft naar de top, helft naar het tekort.** Voldoet aan alle eisen.

| Knop | Werkhypothese | Deze set |
| --- | --- | --- |
| Algemene korting (euro) | 3.770 | 3.770 |
| Afbouw algemene korting vanaf (euro) | 30.000 | 30.000 |
| Afbouw algemene korting | 8% | **8,5%** |
| Werkkorting maximum (euro) | 5.400 | **5.250** |
| Afbouw werkkorting vanaf (euro) | 45.000 | **50.000** |
| Afbouw werkkorting | 7% | 7% |
| Grens toptarief (euro) | 80.000 | 80.000 |
| Mkb-winstvrijstelling boven 50.000 euro winst, rest | 50% | 50% |
| Zorgbijdrage boven 150.000 euro | 4,85% | **4%** |
| Basistarief | 35,75% en 37,56% | ongewijzigd |

- Netto kosten stelsel: +7,8 miljard per jaar, −0,2 ten opzichte van de werkhypothese (+8,0).
- De knoppen besparen +0,4 miljard. Daarvan gaat +140 miljoen naar een kleinere bijdrage van de top en +225 miljoen naar een lager tekort.
- Verlies van de top: −678 miljoen (was −817).
- Omslagpunt werknemer 176.000 euro, zzp'er 162.000 euro.
- Hoogste marginale druk: alleenstaande 56% bij 122.000 euro, ouder 62% bij 102.000 euro. Haalt de 55% en 58% uit de oorspronkelijke eis niet, net als de werkhypothese.
- Een extra werkdag levert in elk voorbeeld iets op; het minst +90 euro per dag.
- Middeninkomens tussen 50.000 en 80.000 euro gaan er gemiddeld +470 euro per jaar op vooruit; in de werkhypothese was dat +430.

| Inkomensklasse | Personen | Gemiddelde verandering | In de werkhypothese | Totaal (mln) | Aandeel in alle verliezen |
| --- | --- | --- | --- | --- | --- |
| tot 30.000 | 4.831.500 | +1.070 | +1.110 | +5.193 | 20% |
| 30.000 tot 50.000 | 3.875.400 | +410 | +530 | +1.580 | 12% |
| 50.000 tot 80.000 | 2.840.300 | +470 | +430 | +1.323 | 13% |
| 80.000 tot 100.000 | 704.800 | +430 | +250 | +301 | 3% |
| 100.000 tot 150.000 | 524.400 | +300 | +180 | +159 | 4% |
| 150.000 tot 200.000 | 123.000 | −360 | −520 | −44 | 5% |
| 200.000 tot 300.000 | 62.400 | −3.360 | −4.110 | −210 | 13% |
| 300.000 en meer | 35.400 | −14.260 | −17.230 | −505 | 32% |

| Huishouden | 15.000 | 25.000 | 35.000 | 50.000 | 75.000 | 100.000 | 150.000 | 200.000 | 300.000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Alleenstaande werknemer | +2.470 | +120 (was +270) | +310 (was +490) | +900 (was +800) | +310 (was +280) | +590 (was +390) | +990 | −1.010 (was −1.440) | −5.010 (was −6.290) |
| Paar zonder kinderen, twee werkenden | +3.730 | +3.540 | +2.340 (was +2.490) | +3.440 (was +3.600) | +970 (was +1.020) | +80 (was +230) | −100 (was −400) | −140 (was −160) | −2.020 (was −2.640) |
| Tweeverdieners, twee kinderen | +3.070 | +2.880 | +1.590 (was +1.740) | +3.430 (was +3.600) | +3.550 (was +3.600) | +1.810 (was +1.960) | +170 (was −130) | −170 (was −190) | −2.050 (was −2.670) |
| Eenverdiener, twee kinderen | +2.610 | +250 (was +400) | +150 (was +320) | +1.900 (was +1.800) | +1.880 (was +1.850) | +2.560 (was +2.360) | +3.190 | +1.190 (was +760) | −2.810 (was −4.090) |
| Alleenstaande ouder, één kind | +2.910 | +2.590 (was +2.740) | +1.140 (was +1.310) | +1.970 (was +1.870) | +1.770 (was +1.740) | +2.460 (was +2.260) | +960 | −1.040 (was −1.470) | −5.040 (was −6.320) |
| Zzp'er | +3.840 | +1.470 (was +1.620) | +260 (was +410) | +1.580 (was +1.440) | +260 (was +250) | +1.000 (was +800) | +580 | −2.230 (was −2.660) | −7.860 (was −9.130) |
| AOW met pensioen | +1.540 | +60 | +20 (was +50) | +270 (was +370) | +460 (was +630) | +760 | +760 | −1.240 (was −1.670) | −5.240 (was −6.520) |
| Uitkering | −90 | −90 |  |  |  |  |  |  |  |


### De gekozen set (18 november 2026)

Voldoet aan alle eisen. Netto kosten +8,0 miljard (−0,0 ten opzichte van de werkhypothese), verlies van de top −418 miljoen (was −817), omslagpunt werknemer 172000 en zzp'er 160000 euro.

Geschreven: rekenhulp/zoek_verdeling_marge100.json

## Eén dag extra werken: wat levert het op?

```
python3 extra_dag.py --markdown
```

Wat houd je over als jij of je partner een dag per week meer gaat werken, nu en in het GLP-stelsel? Inclusief kinderopvang, belasting, kortingen en toeslagen. Nu geldt de [kinderopvangtoeslag 2026](https://www.rijksoverheid.nl/onderwerpen/kinderopvangtoeslag/bedragen-kinderopvangtoeslag-2026); in het GLP-stelsel wordt de opvang rechtstreeks betaald, 96% van de maximumuurprijs van 11,23 euro ([punt 2](../punten/02-toeslagen/README.md)). Per jaar, in euro's.

| Huishouden | Extra bruto | Extra opvang nu | Extra opvang GLP | Netto erbij nu | Netto erbij GLP | Per extra werkdag nu | Per extra werkdag GLP |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Twee werkenden, kinderen van 1 en 3, laag inkomen (35.000 + partner 30.000 voltijds) | +6.000 | −920 | −510 | +4.620 | +4.840 | +90 | +90 |
| Twee werkenden, kinderen van 1 en 3, middeninkomen (55.000 + partner 45.000 voltijds) | +9.000 | −2.970 | −510 | +3.720 | +4.840 | +70 | +90 |
| Twee werkenden, kinderen van 1 en 3, hoger inkomen (90.000 + partner 75.000 voltijds) | +15.000 | −5.860 | −510 | +1.620 | +6.700 | +30 | +130 |
| Alleenstaande ouder, kind van 2 (35.000 voltijds) | +7.000 | −260 | −260 | +6.740 | +5.740 | +130 | +110 |
| Zzp'er, extra klus van een dag per week (winst 45.000 bij vier dagen) | +11.250 | 0 | 0 | +5.880 | +5.930 | +110 | +110 |

Opvang 11 uur per dag, 52 weken, tegen de maximumuurprijs. GLP na acht jaar, zonder overgangsgarantie. Statisch en indicatief.

**Wat opvalt.** Voor middeninkomens en hogere inkomens levert een extra dag in het GLP-stelsel meer op, vooral door de goedkopere opvang. Voor de minstverdienende ouder met een laag inkomen levert hij evenveel op als nu, omdat de ouderkorting meegroeit met het arbeidsinkomen. Voor de alleenstaande ouder levert hij iets minder op dan nu: nu betaalt die over zo'n dag door de combinatiekorting vrijwel geen belasting. Meer werken loont in alle voorbeelden; hoe de ouderkorting werd gekozen, staat in [ouderkorting.py](ouderkorting.py).

## Wat dit model is, en wat niet

Een open rekenhulp per huishouden, [gevalideerd](VALIDATIE.md) tegen gepubliceerde bedragen en gewogen met CBS-data. Statisch: gedragseffecten, zoals meer werken omdat werken meer loont, zijn niet meegerekend. Btw zit er alleen in voor de horeca; de CO₂-prijs met terugsluis ([punt 24](../punten/24-energierekening/README.md)) en box 2 en 3 zitten er niet in. Het is geen model zoals dat van het CPB.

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
- kindtegoed van 150 euro per kind van 4 tot 18 ([punt 27](../punten/27-sport-en-gezond-leven/README.md));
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
