# Rekenhulp: wat betekent het voor jouw portemonnee?

Een open rekenvoorbeeld dat per huishouden laat zien hoeveel er per jaar te besteden is: nu, na acht jaar GLP en in het eindbeeld. Iedereen kan de som nalopen en zijn eigen situatie invullen.

Dit is geen doorrekening door het CPB. Het rekent alleen de inkomstenbelasting en de toeslagen door, met de versimpelingen die hieronder staan. Gedragseffecten, zoals meer gaan werken, zitten er niet in.

## Zo gebruik je het

```
python3 rekenhulp.py                   # de voorbeeldhuishoudens
python3 rekenhulp.py --json mijn.json  # je eigen huishouden, zie voorbeeld.json
python3 rekenhulp.py --kalibreer       # welke korting is nodig zodat niemand erop achteruitgaat?
python3 rekenhulp.py --markdown        # uitkomst als tabel
```

Alleen Python 3 nodig, geen extra pakketten.

## Uitkomst (stand november 2026)

Voorbeeldgetallen uit [punt 1](../punten/01-belasting/README.md):

- tarief 37% tot 80.000 euro en 49,5% daarboven na acht jaar; in het eindbeeld 33%, en 49,5% boven 80.000 euro tot de begroting sluit;
- een algemene korting van 4.500 euro per volwassene, waarvan 1.500 euro (het zorgdeel, ter vervanging van de zorgtoeslag) ook wordt uitbetaald aan een partner zonder inkomen, en de hele korting als er een minderjarig kind is;
- een werkkorting van 30% van het arbeidsinkomen, tot maximaal 5.300 euro, zonder afbouw;
- een ouderkorting van 3.000 euro voor de minstverdienende werkende ouder met een kind onder de 12;
- een kindbedrag van 1.500 euro per kind, 1.500 euro extra vanaf 12 jaar, en 4.500 euro extra voor alleenstaande ouders. Naar Deens voorbeeld daalt het boven 80.000 euro (het hoogste inkomen in het huishouden) met 5 cent per euro, tot minimaal 1.000 euro per kind.

| Huishouden | Besteedbaar nu | GLP na 8 jaar | GLP eindbeeld |
| --- | --- | --- | --- |
| De starter (Sanne): verpleegkundige, fulltime, huurt; geen huurtoeslag | 34.874 | +1.254 per jaar (+104 per maand) | +2.934 per jaar (+244 per maand) |
| Het gezin (Mark en Fatima): twee werkenden, kinderen van 6 en 9, hypotheek van circa 320.000 | 82.765 | +1.463 per jaar (+122 per maand) | +4.071 per jaar (+339 per maand) |
| De zzp'er (Daan): ICT-consultant, eenmanszaak, huurt | 61.041 | +5.316 per jaar (+443 per maand) | +7.640 per jaar (+637 per maand) |
| De gepensioneerde (Wil): alleenstaand, AOW plus 15.000 pensioen, huis afbetaald | 34.178 | +0 per jaar (+0 per maand) | +844 per jaar (+70 per maand) |
| De student (Lisa): bijbaan van 8.000 per jaar; basisbeurs buiten beschouwing | 9.548 | +2.326 per jaar (+194 per maand) | +2.646 per jaar (+220 per maand) |
| Alleen AOW: alleenstaand, alleen AOW, huurt zonder huurtoeslag | 22.477 | +122 per jaar (+10 per maand) | +959 per jaar (+80 per maand) |
| Hoger inkomen: alleenstaand, loondienst | 62.711 | +7.314 per jaar (+609 per maand) | +10.514 per jaar (+876 per maand) |
| Hoog inkomen: alleenstaand, loondienst | 111.068 | +6.867 per jaar (+572 per maand) | +10.067 per jaar (+839 per maand) |
| Alleenstaande ouder: werkt, 30.000 euro, kind van 5, huurt | 38.668 | +318 per jaar (+27 per maand) | +1.518 per jaar (+127 per maand) |
| Eenverdiener: 50.000 euro, partner zonder inkomen, kinderen van 3 en 7 | 46.258 | +5.217 per jaar (+435 per maand) | +7.217 per jaar (+601 per maand) |
| Zzp'er met laag inkomen: 30.000 euro winst, huurt | 31.056 | +0 per jaar (+0 per maand) | +58 per jaar (+5 per maand) |
| Laag inkomen: alleenstaand, parttime, huurtoeslag 200 per maand | 27.211 | +76 per jaar (+6 per maand) | +1.036 per jaar (+86 per maand) |

**Wat dit laat zien:**

- in het eindbeeld gaat niemand met een laag of middeninkomen erop achteruit. Alleen zelfstandigen met een winst vanaf ongeveer 240.000 euro leveren iets in, tot ongeveer 2% van hun winst, omdat hun aftrekposten verdwijnen. Voor zzp'ers met een kleine winst blijft de mkb-winstvrijstelling over de eerste 50.000 euro bestaan, zodat ook zij er niet op achteruitgaan;
- in de overgangsjaren zou een aantal huishoudens er zonder garantie tijdelijk iets op achteruitgaan, zoals de zzp'er met een kleine winst en de gepensioneerde met een aanvullend pensioen. De overgangsgarantie uit [punt 2](../punten/02-toeslagen/README.md) past het verschil bij; zij komen dan op nul uit en gaan er in het eindbeeld op vooruit;
- werkenden met een laag of middeninkomen gaan er een paar procent op vooruit, zelfstandigen en studenten met een bijbaan meer;
- gezinnen met een hypotheek gaan er iets op vooruit: de ouderkorting vangt de snellere afbouw van de hypotheekrenteaftrek op;
- gepensioneerden gaan er iets op vooruit: ze blijven grotendeels vrij van AOW-premie, betalen een AOW-bijdrage van 10% over hun inkomen tussen 25.000 euro en de premiegrens, en houden een kleinere ouderenkorting;
- hogere inkomens gaan er naar verhouding wat meer op vooruit. Het toptarief van 49,5% blijft bestaan tot de begroting sluit, maar begint pas bij 80.000 euro en de werkkorting bouwt niet af. Boven 150.000 euro komt er een zorgbijdrage zonder maximum.

Wat het stelsel de schatkist kost, kan deze rekenhulp niet zeggen. Daarvoor is een doorrekening over alle huishoudens nodig.

Eerdere versies: met één tarief en één korting van 6.000 euro gingen middeninkomens er tot ruim 200 euro per maand op achteruit. Met één tarief en een afbouwende werkkorting ontstonden zones waarin je over een extra euro meer betaalde dan erboven. Daarom zijn het nu twee tarieven en kortingen die niet afbouwen.

**Welke algemene korting zou nodig zijn zodat niemand erop achteruitgaat?**

```
Algemene korting per volwassene (naast de werkkorting) waarbij het huishouden er niet op achteruitgaat
                                           na 8 jaar       eindbeeld
  De starter (Sanne)                           3.246           1.566
  Het gezin (Mark en Fatima)                   3.769           2.464
  De zzp'er (Daan)                                 0               0
  De gepensioneerde (Wil)                      5.093           3.656
  De student (Lisa)                            2.174           1.854
  Alleen AOW                                   4.378           3.541
  Hoger inkomen                                    0               0
  Hoog inkomen                                     0               0
  Alleenstaande ouder                          4.182           2.982
  Eenverdiener                                 1.891             891
  Zzp'er met laag inkomen                      5.490           4.442
  Laag inkomen                                 4.424           3.464
```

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

- twee tarieven (37% en boven 80.000 euro 49,5%; in het eindbeeld 33% en 49,5% tot de begroting sluit) met een algemene korting per volwassene, een werkkorting en een ouderkorting, uitbetaald aan wie werkt, een uitkering heeft of AOW krijgt; het zorgdeel van de algemene korting (1.500 euro) wordt aan iedere volwassene uitbetaald, de hele korting aan een partner zonder inkomen met een minderjarig kind ([punt 1](../punten/01-belasting/README.md));
- zorgtoeslag vervalt; het kindgebonden budget wordt een kindbedrag dat alleen boven 80.000 euro afbouwt, naar Deens voorbeeld ([punt 2](../punten/02-toeslagen/README.md));
- hypotheekrenteaftrek na acht jaar voor driekwart afgebouwd, daarna weg ([punt 13](../punten/13-wonen/README.md));
- zelfstandigenaftrek weg; mkb-winstvrijstelling blijft volledig over de eerste 50.000 euro winst, daarboven na acht jaar half en daarna weg ([punt 6](../punten/06-begroting-en-rekensom/README.md));
- gepensioneerden: geen AOW-premie over het inkomen tot de premiegrens, net als nu, maar wel een tijdelijke AOW-bijdrage van 10% over het inkomen tussen 25.000 euro en de premiegrens, tot de begroting sluit; plus een kleinere ouderenkorting van 1.200 euro (aanname) ([punt 17](../punten/17-aow-en-pensioen/README.md));
- boven 150.000 euro een zorgbijdrage van 4,85% zonder maximum ([punt 14](../punten/14-zorg/README.md));
- overgangsgarantie na acht jaar: wie lager uitkomt dan nu, krijgt het verschil; in het eindbeeld vervalt die;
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
