# Rekenhulp: wat betekent het voor jouw portemonnee?

Een open rekenvoorbeeld dat per huishouden laat zien hoeveel er per jaar te besteden is: nu, na acht jaar GLP en in het eindbeeld. Iedereen kan de som nalopen en zijn eigen situatie invullen.

Dit is geen doorrekening door het CPB. Het rekent alleen de inkomstenbelasting en de toeslagen door, met de versimpelingen die hieronder staan. Gedragseffecten, zoals meer gaan werken, zitten er niet in.

## Zo gebruik je het

```
python3 rekenhulp.py                   # de voorbeeldhuishoudens
python3 rekenhulp.py --json mijn.json  # je eigen huishouden, zie voorbeeld.json
python3 rekenhulp.py --kalibreer       # welke korting zou nodig zijn zodat niemand erop achteruitgaat?
python3 landelijk.py                   # wat kost het stelsel voor heel Nederland?
python3 rekenhulp.py --markdown        # uitkomst als tabel
```

Alleen Python 3 nodig, geen extra pakketten.

## Uitkomst (stand november 2026)

De werkhypothese uit [punt 1](../punten/01-belasting/README.md):

- de drie tarieven van nu: 35,75% tot 38.883 euro, 37,56% tot 80.000 euro en 49,5% daarboven;
- een algemene korting van 4.000 euro per volwassene, die vanaf 30.000 euro met 8% afbouwt tot nul. Een partner zonder inkomen krijgt 1.500 euro uitbetaald (het zorgdeel, ter vervanging van de zorgtoeslag) of 3.000 euro als er een minderjarig kind is;
- een werkkorting van 30% van het arbeidsinkomen, tot maximaal 5.000 euro, die vanaf 45.000 euro met 6% afbouwt;
- een ouderkorting van 2.500 euro voor de minstverdienende werkende ouder met een kind onder de 12;
- een kindbedrag van 1.500 euro per kind, 1.500 euro extra vanaf 12 jaar en 4.500 euro extra voor alleenstaande ouders. Vanaf 45.000 euro (het hoogste inkomen in het huishouden) daalt het met 6 cent per euro, tot nul.

| Huishouden | Besteedbaar nu | GLP na 8 jaar | GLP eindbeeld |
| --- | --- | --- | --- |
| De starter (Sanne): verpleegkundige, fulltime, huurt; geen huurtoeslag | 34.874 | +0 per jaar (+0 per maand) | −37 per jaar (−3 per maand) |
| Het gezin (Mark en Fatima): twee werkenden, kinderen van 6 en 9, hypotheek van circa 320.000 | 82.765 | +0 per jaar (+0 per maand) | −4.073 per jaar (−339 per maand) |
| De zzp'er (Daan): ICT-consultant, eenmanszaak, huurt | 61.041 | +0 per jaar (+0 per maand) | −2.335 per jaar (−195 per maand) |
| De gepensioneerde (Wil): alleenstaand, AOW plus 15.000 pensioen, huis afbetaald | 34.178 | +0 per jaar (+0 per maand) | −1.118 per jaar (−93 per maand) |
| De student (Lisa): bijbaan van 8.000 per jaar; basisbeurs buiten beschouwing | 9.548 | +1.926 per jaar (+160 per maand) | +1.926 per jaar (+160 per maand) |
| Alleen AOW: alleenstaand, alleen AOW, huurt zonder huurtoeslag | 22.477 | +0 per jaar (+0 per maand) | −117 per jaar (−10 per maand) |
| Hoger inkomen: alleenstaand, loondienst | 62.711 | +0 per jaar (+0 per maand) | −530 per jaar (−44 per maand) |
| Hoog inkomen: alleenstaand, loondienst | 111.068 | +0 per jaar (+0 per maand) | −2.677 per jaar (−223 per maand) |
| Alleenstaande ouder: werkt, 30.000 euro, kind van 5, huurt | 38.668 | +0 per jaar (+0 per maand) | −607 per jaar (−51 per maand) |
| Eenverdiener: 50.000 euro, partner zonder inkomen, kinderen van 3 en 7 | 46.258 | +1.141 per jaar (+95 per maand) | +1.141 per jaar (+95 per maand) |
| Zzp'er met laag inkomen: 30.000 euro winst, huurt | 31.056 | +0 per jaar (+0 per maand) | −1.463 per jaar (−122 per maand) |
| Laag inkomen: alleenstaand, parttime, huurtoeslag 200 per maand | 27.211 | +0 per jaar (+0 per maand) | −424 per jaar (−35 per maand) |

"Na 8 jaar" is inclusief de overgangsgarantie, die het verschil bijpast. In het eindbeeld is die garantie weg en zijn ook de hypotheekrenteaftrek en de mkb-winstvrijstelling boven 50.000 euro helemaal verdwenen. De btw op horeca zit in beide kolommen.

**Wat dit laat zien:**

- werkende paren en gezinnen met kinderen gaan er vaak op vooruit, studenten met een bijbaan ook;
- alleenstaanden, zzp'ers, gepensioneerden en mensen met een uitkering leveren een paar honderd tot ruim 1.000 euro per jaar in;
- woningbezitters leveren daarnaast de hypotheekrenteaftrek in, zoals het gezin van Mark en Fatima;
- de belasting op een extra verdiende euro komt nergens boven die van nu: maximaal ongeveer 55%, tegen 56% nu.

Een overzicht per huishoudtype en inkomen staat in [punt 1](../punten/01-belasting/README.md).

**Welke algemene korting zou nodig zijn zodat niemand erop achteruitgaat?**

```
Algemene korting per volwassene (naast de werkkorting) waarbij het huishouden er niet op achteruitgaat
                                           na 8 jaar       eindbeeld
  De starter (Sanne)                           4.037           4.037
  Het gezin (Mark en Fatima)                   5.500           6.037
  De zzp'er (Daan)                             5.322           6.335
  De gepensioneerde (Wil)                      5.118           5.118
  De student (Lisa)                            2.074           2.074
  Alleen AOW                                   4.117           4.117
  Hoger inkomen                                6.130           6.130
  Hoog inkomen                                16.277          16.277
  Alleenstaande ouder                          4.607           4.607
  Eenverdiener                                 2.930           2.930
  Zzp'er met laag inkomen                      5.463           5.463
  Laag inkomen                                 4.424           4.424
```

Dat is voor de meeste huishoudens meer dan de 4.000 euro van de werkhypothese. Een stelsel zonder toeslagen waarin niemand erop achteruitgaat, kwam in eerdere doorrekeningen met dit model uit op 24 tot 30 miljard per jaar. Dat geld is er niet.

## Wat kost het voor heel Nederland?

```
python3 landelijk.py
```

Het landelijke model rekent het stelsel door voor alle huishoudens, gewogen met CBS-tabel [83932NED](https://opendata.cbs.nl/ODataApi/odata/83932NED) (besteedbaar inkomen naar huishoudtype en inkomensklasse, 2025). Per cel zoekt het het bruto inkomen waarbij de rekenhulp het besteedbaar inkomen van het CBS geeft. Daarna telt het het verschil op. Uitkomst: het stelsel kost ongeveer 3,8 miljard per jaar.

Het is een ruw model. De box 1-opbrengst is geijkt op circa 138 miljard. De zorgtoeslag komt uit op 4,9 miljard tegen 6,5 in werkelijkheid, dus het model mist nog lage inkomens. Gedragseffecten zitten er niet in. Verbeteringen zijn welkom.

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
- zorgtoeslag vervalt; het kindgebonden budget wordt een kindbedrag dat boven 45.000 euro afbouwt ([punt 2](../punten/02-toeslagen/README.md));
- hypotheekrenteaftrek na acht jaar voor driekwart afgebouwd, daarna weg ([punt 13](../punten/13-wonen/README.md));
- zelfstandigenaftrek weg; mkb-winstvrijstelling blijft volledig over de eerste 50.000 euro winst, daarboven na acht jaar half en daarna weg ([punt 6](../punten/06-begroting-en-rekensom/README.md));
- gepensioneerden: geen AOW-premie over het inkomen tot de premiegrens, net als nu, maar wel een tijdelijke AOW-bijdrage van 10% over het inkomen tussen 25.000 euro en de premiegrens, tot de begroting sluit; plus een kleinere ouderenkorting van 1.200 euro (aanname) ([punt 17](../punten/17-aow-en-pensioen/README.md));
- boven 150.000 euro een zorgbijdrage van 4,85% zonder maximum ([punt 14](../punten/14-zorg/README.md));
- overgangsgarantie: wie lager uitkomt dan nu, krijgt het verschil; in het eindbeeld vervalt die;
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
