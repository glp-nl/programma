# Samenhang: open keuzes en controles

Werkdocument van de redactie. Hier staat wat bij het bijwerken van het programma opviel en wat een keuze vraagt. Het programma zelf is niet aangepast waar een keuze nodig is.

## Voor de interne discussie

**Het verhaal: nu samen investeren, later gaat iedereen erop vooruit.** Voorstel van 16 november 2026. Wat de rekenhulp erover zegt (punt 1, tabel "En na die acht jaar?"):

- Klopt voor bijna iedereen: na het vervallen van de tijdelijke heffingen en de stap naar twee schijven gaat nog 2% structureel achteruit, tegen 8% in het eindbeeld met heffingen. Hoge inkomens en zzp'ers met een hoge winst gaan er dan juist het meest op vooruit.
- Bijgesteld op 16 november 2026 (laat): de rekenhulp hield de hypotheekrente zeventien jaar gelijk. Met aflossing, inflatie en WOZ-stijging komt het gezin uit de rekenhulp ook zonder aftrek op een plus (+1.070 in het eindbeeld, +2.010 na de stap naar twee schijven, zonder btw op horeca). Wie inlevert: alleenstaande kopers (een paar honderd euro), grote hypotheken (ruim 3.000 bij 770.000 euro) en nieuwe kopers. "Iedereen" blijft dus niet waar, maar de groep is kleiner dan gedacht. Eerst langs de econoom (`python3 rekenhulp/rekenhulp.py --hypotheek`).
- Voorwaardelijk: de stap naar twee schijven kost ongeveer 9,5 miljard per jaar en komt pas als het tekort onder 1% zit. In het middenscenario is het na acht jaar nog 1,2%. Alleen het vervallen van de zorgbijdrage en de AOW-bijdrage is zeker, want dat staat in de wet.
- Mogelijke formulering: "Iedereen draagt nu bij om de rekening te betalen. Daarna gaat de belasting omlaag, voor iedereen die werkt, en wie het meest bijdroeg, krijgt dan ook het meest terug." Te bespreken: hoe eerlijk we zijn over de woningbezitters en over de voorwaarde.
- Vragen voor de groep: willen we de hogere inkomens in de eerste acht jaar ontzien (zorgbijdrage schrappen kost 1,7 miljard, toptarief eerder omlaag kost meer), terwijl het middenscenario al circa 3 miljard tekortkomt?

**Tekortnorm: 1%, 1,5% of 2%?** Vraag van 16 november 2026: kan het structurele tekort omhoog, "altijd 2% of lager"? Schuldpad (`rekenhulp/schuldpad.py`, zelfde aannames als punt 6, zonder de oploop door vergrijzing na 2031):

| Structureel tekort | Schuld 2035 | 2040 | 2060 | Hoogste schuld | Geld vrij per jaar |
| --- | --- | --- | --- | --- | --- |
| 1% (nu) | 47,3% | 44,6% | 37,6% | 48,4% in 2032 | 0 |
| 1,5% | 49,2% | 48,6% | 47,0% | 49,3% in 2034 | circa 6,5 miljard |
| 2% | 51,0% | 52,5% | 56,4% | blijft stijgen, richting 60% | circa 13 miljard |

- 2% past niet bij de grens van 50% schuld: die moet dan los. Het kabinet raamt zelf al 2,2 tot 2,5% en de Studiegroep Begrotingsruimte adviseert 2%; met 2% onderscheiden we ons dus niet.
- 1,5% past op papier, zonder marge: een procentpunt minder groei of de vergrijzing na 2031 brengt de schuld boven 50%.
- Tussenweg: 1% structureel als doel houden en 2% vastleggen als harde bovengrens voor het feitelijke tekort, ook in slechte jaren. Dan klopt "altijd 2% of lager" en blijft het schuldanker staan. Het structurele gat van circa 3 miljard lost dat niet op.
- Of we beter zijn dan andere partijen, is niet onderbouwd; alleen te vergelijken met een bron zoals Keuzes in Kaart van het CPB.

**Hypotheekrenteaftrek.** Politiek het gevoeligste punt en de grootste enkele dekking: 6 tot 7 miljard in jaar acht, op een midden van circa 27. De aftrek kost 12,1 miljard in 2027 (Miljoenennota 2027, bijlage 4) en stijgt elk jaar. De overgangsgarantie geldt er bewust niet voor; het gezin met hypotheek uit de rekenhulp leverde in het oude model, zonder aflossing, 3.030 euro per jaar in; met aflossing komt het op een plus van ruim 1.000. Alleenstaande kopers en grote hypotheken leveren wel in. Al ingebouwd: afbouw pas vanaf jaar 3 in vijftien jaar, meeneemregeling bij verhuizen, opbouwrekening en startersvrijstelling.

Knoppen, niet gekozen:

- (a) Langzamer afbouwen, 1,5 in plaats van 2,5 procentpunt per jaar: kost in jaar acht 0,8 tot 1,5 miljard (12,1 miljard maal het aandeel oude hypotheken maal 16 procentpunt minder afbouw). De eerdere schatting van 2,5 tot 3 was te hoog: het meeste geld komt van nieuwe hypotheken. Scheelt het gezin uit de rekenhulp in jaar acht een paar honderd euro per jaar; de aftrek is dan pas na vijfentwintig jaar weg.
- (b) Alleen nieuwe hypotheken zonder aftrek, bestaande houden hem: politiek het makkelijkst, maar na acht jaar een fractie van de opbrengst en een groter verschil tussen starters en buren. Opbrengst nog door te rekenen.
- (c) Gekozen op 16 november 2026: het eigenwoningforfait verdwijnt in hetzelfde tempo als de aftrek, "geen aftrek, geen bijtelling". Dat stond al in punt 13 en in de rekenhulp, maar niet in de rekensom. De rij is nu 6 tot 7 in plaats van 6,5 tot 8: saldo 9 miljard (aftrek 12,1, forfait 3,4, aftrek bij geen of kleine schuld 0,3), waarvan na acht jaar 66 tot 76% binnen is. Het gat in het middenscenario gaat van circa 2,5 naar circa 3 miljard; het tekort blijft afgerond 1,2%.
- Nog te kiezen bij (c): geldt het ook voor eigenaren zonder hypotheek? Nu aangenomen van wel. Zij betalen in de huidige wet vanaf 2041 het volle forfait. Alleen voor wie een hypotheek heeft, kost minder, maar dan blijft het eigen huis in de aangifte.
- Niet meegeteld: de aftrek van financieringskosten eigen woning, 0,77 miljard in 2027 (bijlage 4). Vervalt die ook, dan levert dat in jaar acht ruwweg 0,4 tot 0,7 miljard op, vooral betaald door nieuwe kopers en wie oversluit. Eerst langs de econoom.

Elke verzachting kost geld bij een middenscenario dat al circa 3 miljard tekortkomt. Hangt daarom samen met de tekortnorm hierboven: wie de aftrek spaart, moet zeggen waar 3 tot 7 miljard vandaan komt, of een hoger tekort accepteren.

**Eenmanszaak of bv: het Estse model maakt de bv tot uitweg.** Opgemerkt op 17 november 2026, vraagt een keuze. Punt 1 belooft één regime voor werknemers en zelfstandigen. Punt 4 laat winst die in de bv blijft onbelast.

- Wat al geregeld is: uitgekeerde winst wordt belast als werk, privé-uitgaven en leningen via de bv tellen als uitkering en beleggen in de bv telt als beleggen privé.
- Wat ontbreekt: het programma noemt geen gebruikelijk loon voor de directeur en de buffer heet alleen "redelijk". Wie veel verdient en weinig nodig heeft, neemt een laag loon en laat de rest onbelast staan. Een eenmanszaak betaalt over dezelfde winst tot 49,5%. Punt 4 noemt dit onder de kritiek ("Uitstel zonder einde") en zegt dat de aansluiting tussen eenmanszaak, bv en holding nog niet is uitgewerkt.
- In de tijd: de eerste jaren wordt de bv minder aantrekkelijk, want het lage vpb-tarief verdwijnt eerder. Zodra het Estse model er is, slaat het om.
- Voorbeeld uit de rekenhulp (eigen aannames): twee zzp'ers met 150.000 en 100.000 euro winst, twee kinderen van 6 en 9, 28.000 euro hypotheekrente en een WOZ van 900.000 euro. Besteedbaar nu 176.759 euro, na acht jaar 170.833 (−2.177) en in het eindbeeld 162.764 (−6.891), zonder de latere stap naar twee schijven. Juist deze groep heeft dus een reden om naar een bv te kijken.
- Kiezen: (a) het gebruikelijk loon blijft en de buffer krijgt een grens, bijvoorbeeld een jaaromzet of een vast bedrag, (b) een bv die vooral de arbeid van de eigenaar verkoopt, wordt belast als eenmanszaak, of (c) zo laten en eerlijk benoemen dat ondernemers met een bv belasting kunnen uitstellen. Voorstel: a, en de grens van de buffer voorleggen aan de fiscalist. Die vraag staat al open in het dossier Vermogen.
- Raakt: punt 1, punt 4, dossier Vermogen en de vragen voor de jurist en de econoom in `toetsing/`.

## Besluiten 16 november 2026

| Keuze | Besluit | Verwerkt |
| --- | --- | --- |
| Niemand structureel achteruit | Variant e: werkkorting bouwt af vanaf 45.000 euro, 1.000 euro extra werkkorting voor zelfstandigen met urencriterium. De formulering "niemand in één klap" blijft | Rekenhulp, punt 1, punt 2, punt 6, voor-jou, voorpagina |
| Extra werkdag, ouderkorting | Variant E: 25% van het arbeidsinkomen boven 15.000 euro, maximaal 3.000 euro (tweede besluit 16 november) | Rekenhulp, punt 1, punt 6, opiniestuk |
| Vergrijzing na 2031 | Eerst laten doorrekenen door de econoom, daarna kiezen | Vraag toegevoegd in `toetsing/econoom.md` |
| Schuld boven 50% | De schuldenrem werkt zoals in punt 6: bij overschrijding moet het tekort sneller omlaag | Geen wijziging nodig |
| WBSO-uitbetaling | Houden, uitleggen als verschuiving binnen bestaande regelingen | Punt 12 en het concept over de innovatiebox |
| Bewijzen of stoppen | Subsidies, regels en heffingen vijf jaar; fiscale regelingen tien jaar met een toets na vijf; altijd bewijzen, anders stoppen | Punt 5, punt 12 en het concept over de innovatiebox |
| Naam onder stukken | "De redactie" tot het besluit over namen; het opiniestuk is herschreven naar de wij-vorm | Opiniestuk |
| Gat van 2,5 miljard | (a) Zo laten: het middenscenario mist het doel net, en dat staat er eerlijk. De rekenvoorbeelden gaan nog langs de econoom en zijn voer voor interne discussie met andere aanhangers | Punt 6 ongewijzigd |
| Eigenwoningforfait | Verdwijnt in hetzelfde tempo als de hypotheekrenteaftrek en staat nu in de rekensom: rij 6 tot 7, gedekt 11 tot 42,5 (midden circa 27), gat circa 3 miljard | Punt 6, punt 13, dossiers Rekensom, Wonen en Koopkracht, schuldpad |
| Hypotheek in de tijd | De rekenhulp rekent bij een hypotheek met aflossing (annuïteit uit 2026), inflatie 2,3% en WOZ-stijging 3,8% per jaar, met bronnen van ECB, CBS en DNB. Aannames eerst langs de econoom voordat we er publiek op leunen | Rekenhulp (`--hypotheek`), punt 1, punt 13, voor-jou, dossiers Koopkracht en Wonen |
| Prioriteiten | Zes in plaats van vijf: bouwen is de derde prioriteit, omdat de wooncrisis iedereen raakt. Kost geen extra geld: het gaat om vergunningen, regels en grond, en het geld voor woningbouw was al beschermd in punt 6 | Punt 20, README, overzichten, programma-pdf |
| Reactietermijn | Vier weken | CONTRIBUTING |
| GitHub Discussions | Aanzetten zodra de site openbaar is | Nog te doen bij de lancering |
| Domein | Voorlopig github.io | Geen CNAME |
| Opvangplekken in punt 2 | Zin blijft staan; maatregel nog uitwerken | Zie Publicaties en dossiers |

**Gevolg van variant e en ouderkorting E voor de begroting.** Het stelsel kost nu 8,3 miljard in plaats van 4,5 (7,8 in het landelijke model plus 0,5 voor zelfstandigen); dat past in dezelfde rij. De rij in punt 6 is min 7,5 tot 8,5, gedekt 11,5 tot 43,5 (midden circa 27,5). Het middenscenario komt daardoor uit op 1,2% tekort in 2035 in plaats van 0,9%: er staat weer circa 2,5 miljard open. Hoogste schuld in het middenscenario 48,7% in 2032, bij 1 procentpunt minder groei 51,4%. Tegenvallend 2,5% tekort, schuld boven 50% vanaf 2032. Landelijk gaat nu 84% erop vooruit, 7% blijft gelijk en 8% gaat achteruit.

**Hoe dicht je die 2,5 miljard?** Besluit 16 november: (a), zo laten, met de kanttekening hierboven. Opties waren: (a) zo laten en eerlijk zeggen dat het middenscenario het doel net mist; (b) de stap naar twee schijven kleiner maken, want "eerst de werkkorting omhoog" is met variant e al deels gezet; (c) een rij in de rekensom aan de bovenkant van de bandbreedte ophogen, bijvoorbeeld de fiscale regelingen voor bedrijven (2 tot 4), met een bron.

## Begroting na de Miljoenennota 2027

Stand 16 november 2026. Bron: [Miljoenennota 2027, tabel 2](https://www.rijksfinancien.nl/miljoenennota/2027), [budgettaire tabellen](data/README.md) en `python3 rekenhulp/schuldpad.py`.

**Wat veranderde.** Het startpunt is nu de raming van de Miljoenennota 2027: 2,5% tekort in 2028, het eerste jaar van ons pad. De stap naar 2,8% defensie in 2030 zit al in die raming (Defensie en het materieelfonds groeien van 29 naar 38 miljard tussen 2027 en 2031). De opgave voor de NAVO-norm is daarom alleen nog de laatste stap naar 3,5% in 2035: 9 tot 11 miljard in plaats van 16 tot 19. De totale opgave daalt van 36 tot 39 naar 29 tot 31 miljard. Het middenscenario haalt het doel van hooguit 1% daardoor net (0,9% in 2035), waar eerst 6,5 miljard openstond.

**Waarom dat met zorg gelezen moet worden.** De raming loopt tot 2031. Daarna lopen zorg en AOW door de vergrijzing verder op; zonder beleid kan het tekort in 2040 4,4% zijn. Die oploop staat niet als opgave in de tabel. Eerder ook niet, maar met een gat van 6,5 miljard was dat minder zichtbaar.

Besluit 16 november: (c). Eerdere opties:

- (a) Zo laten, met de kanttekening in punt 6 en het dossier Rekensom (zo staat het nu).
- (b) Een risicorij toevoegen, zoals bij de EU-afdracht: "Risico: oploop vergrijzing na 2031, min 0 tot 10" (ruwweg tot 0,7% bbp in 2035, af te leiden uit de lange-termijnraming van het CPB). Dan is het middenscenario weer een gat van enkele miljarden.
- (c) De lange-termijnraming van het CPB (CEP 2026) eerst laten doorrekenen door de econoom in `toetsing/` en daarna kiezen.

Eerdere aanbeveling was (b). Het past bij "eerlijk over de rekening" en voorkomt dat het programma rooskleuriger oogt door een nieuwe raming.

**Schuldpad tegen de grens van 50%.**

| Scenario | Tekort in 2035 | Hoogste schuld |
| --- | --- | --- |
| Gunstig | 0,0% | 47,6% in 2030 |
| Midden | 1,2% | 48,7% in 2032 |
| Midden, 1 procentpunt minder groei | 1,2% | 51,4% |
| Tegenvallend | 2,5% | boven 50% vanaf 2032, 56,4% in 2040 |

Stand na variant e en het eigenwoningforfait. Eerder (werkhypothese 15 november): gunstig 0,4% overschot, midden 0,9% en 48,3%, tegenvallend 2,2%.

De schuld komt in twee varianten boven de 50%. Besluit 16 november: (a), via de schuldenrem. Opties:

- (a) Een sneller tekortpad in de eerste jaren, zodat de schuld vroeger piekt en lager.
- (b) De schuldenrem tijdelijk op 52%, met een vast aflospad terug naar onder de 50%.
- (c) Investeringen faseren, met de beschermde posten (stroomnet, defensie, woningbouw) als laatste.

Aanbeveling: de schuldenrem werkt zoals hij nu in punt 6 staat (bij overschrijding moet het tekort sneller omlaag). Dat is optie (a) als automatisme. Optie (b) verzwakt het anker en ligt slecht uit te leggen.

**Correcties op officiële cijfers.** De bijlage fiscale regelingen bij de Miljoenennota 2027 geeft voor de herinvesteringsreserve 290 miljoen in 2027, niet de 739 miljoen uit de lijst van negatief beoordeelde regelingen. De rij is verlaagd naar 0,2 tot 0,3. Bedrijfsopvolging, bestelauto's, landbouwvrijstelling, lage vpb-tarief en hypotheekrenteaftrek verwijzen nu naar dezelfde bijlage.

## Eigen schattingen in de rekensom

Stand 16 november 2026: 31 regels in de tabel van punt 6 dragen (deels) het label eigen schatting, ook als er een officieel bedrag onder ligt. Gekoppeld aan de Miljoenennota 2027 (bijlage 4) zijn nu: btw, bedrijfsopvolging, bestelauto's, herinvesteringsreserve, landbouwvrijstelling, lage vpb-tarief en hypotheekrenteaftrek. Het aantal is niet gestegen.

Nog zonder officiële raming en als eerste te koppelen aan de ombuigingslijst, een IBO of Keuzes in Kaart: kleinere rijksdienst, subsidies doorlichten, nulbasis, fossiele regelingen, groene subsidies, cannabis, jeugdzorg, cultuur en omroep, waterschappen, leraren, politie en justitie, digitaal en Caribisch Nederland, sport, het Estse model, box 3 bij verkoop en de overgangsgarantie.

De opdracht noemde "Bouwstenen voor een beter belastingstelsel (2022)"; het rapport is van april 2020. In BRONNEN.md staat 2020.

## Rekenhulp: validatie en weging (opdracht 17)

- **Validatie:** 31 van 31 referenties binnen de tolerantie ([rekenhulp/VALIDATIE.md](rekenhulp/VALIDATIE.md)). Het besteedbaar inkomen van een heel huishouden is nog niet getoetst aan de koopkrachtplaatjes; dat moet met de hand.
- **Kosten:** het gewogen model kwam uit op 4,5 miljard, passend bij de rij "min 4 tot 5". Met variant e (besluit 16 november) is het 8,2 miljard en de rij min 7,5 tot 8,5.
- **Verdeling (werkhypothese 15 november):** structureel gaat 63% van de huishoudens erop vooruit, 21% blijft gelijk en 17% gaat achteruit, gemiddeld 2.295 euro per jaar. Achteruit gaan vooral huishoudens met een besteedbaar inkomen boven 90.000 euro (92% van die groep) en paren met volwassen kinderen thuis (52%). Tussen 40.000 en 60.000 euro gaat 18% achteruit, gemiddeld 234 euro. Zzp'ers en eigenaren van een woning zitten niet in het landelijke model.
- **Een extra werkdag:** voor de minstverdienende ouder met een laag inkomen levert een extra dag in het GLP-stelsel 60 euro op tegen 90 nu, en voor de alleenstaande ouder 80 tegen 130 nu. Reden: nu betalen zij door de combinatiekorting vaak geen belasting over die dag; in ons stelsel is de werkkorting al bij 18.000 euro loon op zijn maximum en de ouderkorting een vast bedrag. Voor midden- en hogere inkomens levert een extra dag juist meer op (90 tegen 70, 130 tegen 30). Dit botst met de belofte "wie meer werkt, gaat er aantoonbaar op vooruit" voor juist de groep waar de opiniestukken over gaan. Mogelijke richting, niet gekozen: de ouderkorting laten oplopen met het arbeidsinkomen van de minstverdienende ouder in plaats van een vast bedrag. Hoort bij de keuze in opdracht 18.

**Doorrekening ouderkorting (16 november 2026).** `python3 rekenhulp/ouderkorting.py`, GLP na acht jaar met variant e:

| Variant | Kosten stelsel (mld) | Extra (mld) | Landelijk achteruit | Extra werkdag: laag inkomen | Alleenstaande ouder | Middeninkomen | Verschil met nu, paar 35.000 + 12.000 | Verschil met nu, alleenstaande ouder 14.000 | Verschil met nu, alleenstaande ouder 21.000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Nu (2026) |  |  |  | +90 | +130 | +70 | | | |
| Vast 2.500 euro (werkhypothese tot 16 november) | 8,2 | 0,0 | 8% | +60 | +80 | +90 | +5.150 | +5.470 | +4.170 |
| A. 11,45% boven 6.239 euro, maximaal 2.500 (zoals de combinatiekorting nu) | 7,8 | −0,4 | 8% | +80 | +100 | +90 | +3.310 | +3.860 | +3.360 |
| B. 11,45% boven 6.239 euro, maximaal 3.000 | 8,0 | −0,2 | 8% | +80 | +100 | +100 | +3.310 | +3.860 | +3.360 |
| C. 15% boven 6.239 euro, maximaal 3.500 | 8,8 | 0,6 | 5% | +80 | +100 | +100 | +3.510 | +4.140 | +3.880 |
| E. 25% boven 15.000 euro, maximaal 3.000 (besluit 16 november) | 8,3 | 0,1 | 8% | +90 | +110 | +90 | +2.650 | +2.970 | +3.170 |
| F. 30% boven 15.000 euro, maximaal 4.000 | 9,1 | 0,9 | 5% | +100 | +120 | +100 | +2.650 | +2.970 | +3.470 |

Extra werkdag: wat één extra gewerkte dag netto oplevert, inclusief opvang (netto per jaar gedeeld door 52, zie extra_dag.py). Verschil met nu: per jaar, besteedbaar inkomen. Kosten: landelijk model plus de ondernemerskorting voor zzp'ers.

Bevindingen. Geen variant haalt voor de alleenstaande ouder de 130 euro van nu; de oorzaak is dat zij nu over die dag vrijwel geen belasting betalen. Variant E brengt de ouder met een laag inkomen terug naar het niveau van nu (90 euro), de alleenstaande ouder naar 110, en kost 0,1 miljard. Variant F komt dichterbij (100 en 120) en verlaagt het aandeel dat achteruitgaat naar 5%, maar kost 0,9 miljard. Prijs van elke meegroeiende variant: ouders met een klein deeltijdinkomen krijgen minder ouderkorting dan met het vaste bedrag, al gaan ze er nog steeds 2.650 tot 3.500 euro per jaar op vooruit ten opzichte van nu. Besluit 16 november: E. Doorgevoerd in `GLP_OVERGANG`, punt 1, de rekensom, de rekenhulp en het opiniestuk. Blijft over: de alleenstaande ouder houdt aan een extra dag 110 euro over tegen 130 nu. Meer werken loont dus wel, maar voor die groep iets minder dan nu.

## Niemand structureel achteruit: varianten (opdracht 18)

**Eerst een correctie op de opdracht.** De verliezen in de opdracht (alleenstaande −700 bij 25.000, eenverdiener −1.270, alleenstaande ouder −610) komen uit een eerdere werkhypothese. Sinds de besluiten van 15 november (hogere korting voor wie alleen woont, werkkorting tot 5.400, kindbedrag met afbouw) gaan onder modaal alleen nog zzp'ers en uitkeringen achteruit. De tabel op de referentie-landingspagina gebruikt nog de oude bedragen; op de site komen de huidige.

**Wie gaat nu nog structureel achteruit** (eindbeeld, zonder garantie): alleenstaanden rond 75.000 en 100.000 euro (−420 en −310), paren rond 100.000 (−470), zzp'ers vanaf 35.000 euro winst (−590 tot −2.470) en uitkeringen (ongeveer −90). Landelijk 17% van de huishoudens, gemiddeld 2.295 euro, vooral boven 90.000 euro besteedbaar ([rekenhulp](rekenhulp/README.md#wie-gaat-erop-vooruit-en-wie-achteruit)).

**Oorzaken.** Bij alleenstaanden en paren boven modaal: de werkkorting bouwt vanaf 35.000 euro af met 7%, bovenop het toptarief vanaf 80.000. Bij zzp'ers: de zelfstandigenaftrek verdwijnt, de mkb-winstvrijstelling verdwijnt boven 50.000 euro winst en de werkkorting bouwt af.

```
python3 rekenhulp/varianten.py
```

| Variant | Kosten stelsel (mld) | Extra t.o.v. nu (mld) | Landelijk achteruit | Voorbeelden nog meer dan 100 euro achteruit | Hoogste marginale druk |
| --- | --- | --- | --- | --- | --- |
| 0. Werkhypothese 15 november | 4,5 | 0,0 | 17% | Alleenstaande werknemer 75k −420; Alleenstaande werknemer 100k −310; Paar, twee werkenden 100k −470; Zzp'er 35k −590; Zzp'er 50k −260; Zzp'er 75k −2.170; Zzp'er 100k −2.470 | 62% (Eenverdiener, twee kinderen, 80k) |
| a. Werkkorting bouwt minder af (5% in plaats van 7%) | 7,3 | 2,7 | 11% | Zzp'er 35k −590; Zzp'er 75k −1.370; Zzp'er 100k −1.170 | 60% (Eenverdiener, twee kinderen, 80k) |
| a2. Werkkorting bouwt pas af vanaf 45.000 euro | 7,7 | 3,1 | 8% | Zzp'er 35k −590; Zzp'er 75k −1.470; Zzp'er 100k −1.770 | 62% (Eenverdiener, twee kinderen, 80k) |
| b. Algemene korting 250 euro hoger | 7,5 | 3,0 | 16% | Alleenstaande werknemer 75k −170; Alleenstaande werknemer 100k −310; Zzp'er 35k −340; Zzp'er 75k −1.920; Zzp'er 100k −2.470 | 70% (Eenverdiener, twee kinderen, 80k) |
| c. Ondernemerskorting van 1.000 euro (urencriterium) | 5,1 | 0,5 | 17% | Alleenstaande werknemer 75k −420; Alleenstaande werknemer 100k −310; Paar, twee werkenden 100k −470; Zzp'er 75k −1.170; Zzp'er 100k −1.470 | 62% (Eenverdiener, twee kinderen, 80k) |
| c2. Mkb-winstvrijstelling volledig tot 100.000 euro winst | 4,5 | 0,0 | 17% | Alleenstaande werknemer 75k −420; Alleenstaande werknemer 100k −310; Paar, twee werkenden 100k −470; Zzp'er 35k −590; Zzp'er 50k −260; Zzp'er 75k −730 | 62% (Eenverdiener, twee kinderen, 80k) |
| e. Combinatie a2 en c | 8,2 | 3,6 | 8% | Zzp'er 75k −470; Zzp'er 100k −770 | 62% (Eenverdiener, twee kinderen, 80k) |

GLP eindbeeld, zonder overgangsgarantie en zonder kindtegoed. Het landelijke model kent geen zzp'ers; de ondernemerskorting is daarom apart geteld voor ruwweg 530.000 ondernemers. De kosten van een ruimere mkb-winstvrijstelling (c2) zitten er niet in.

**Dekking per variant.** Geen hoger tekort en geen CO₂-opbrengst die bedoeld is voor de terugsluis. Twee bronnen passen:

- De belastingverlaging die al gepland is zodra het structurele tekort onder 1% zit, begint volgens punt 1 en 6 met "eerst de werkkorting omhoog". Variant a2 is precies die eerste stap. Dekking: die stap eerder in de volgorde, zodat de lagere tarieven later komen.
- Schuiven binnen de 55 negatief beoordeelde regelingen: de rij "slecht beoordeelde fiscale regelingen voor bedrijven" (2 tot 4 miljard) heeft ruimte aan de bovenkant; een ondernemerskorting van 0,5 miljard (variant c) past daar, omdat de zelfstandigenaftrek zelf op die lijst staat.

**Eenvoud.** a en a2 veranderen alleen een parameter. b raakt iedereen en verhoogt de marginale druk bij eenverdieners rond 80.000 tot 70%; afgeraden. c voegt een korting toe voor ondernemers; dat is geen aftrekpost, maar wel een extra regel. c2 is een bestaande regel ruimer houden.

**Besluit 16 november: e (a2 en c), circa 3,6 miljard. Doorgevoerd.** Landelijk gaat dan nog 8% structureel achteruit. Onder de voorbeelden blijven alleen zzp'ers met 75.000 en 100.000 euro winst over (−470 en −770). Dat eerlijk benoemen: wie veel winst maakt als zzp'er, levert iets in voor één regime voor werknemers en zelfstandigen. Samen met de bevinding over een extra werkdag (opdracht 17) is er een tweede keuze: de ouderkorting laten meegroeien met het arbeidsinkomen van de minstverdienende ouder.

Doorgevoerd op 16 november: tabel in punt 1, rekenhulp (`GLP_OVERGANG`), de rij "nieuw belastingstelsel" in punt 6, het schuldpad en de bedragen op de website.

## Publicaties en dossiers (opdracht 23)

- **Cijfers in "Werken moet weer lonen" nagelopen** tegen [KVK, belastingtarieven 2026](https://www.kvk.nl/geldzaken/belastingtarieven-2026/): 78.426 euro, 49,5%, afbouw arbeidskorting 6,51% tussen 45.592 en 132.920 euro (samen ongeveer 56%) kloppen. Het kabinetsplan voor de kinderopvang (2029, 96% van de maximumuurprijs) en 55 van de 124 regelingen staan zo ook in punt 2 en 6. Niets herschreven.
- **Spanning met de rekenhulp.** Het stuk zegt: "wie meer werkt, moet er aantoonbaar op vooruitgaan". De vergelijking van een extra werkdag (opdracht 17) laat zien dat dat in ons stelsel voor de minstverdienende ouder met een laag inkomen en de alleenstaande ouder minder oplevert dan nu. Voor middeninkomens, zoals het gezin in het stuk, levert het juist meer op. Opgelost met ouderkorting E: in alle voorbeelden levert een extra dag nu iets op, voor een laag inkomen evenveel als nu (90 euro). Het stuk noemt nu de bedragen uit de rekenhulp.
- **Auteur:** "De redactie" (besluit 16 november). Let op: het stuk is in de ik-vorm geschreven ("mijn vrouw", "ik werk zelf als zzp'er"). Onder de naam van de redactie leest dat vreemd. Besluit: herschreven naar de wij-vorm, met een voorbeeldgezin uit de rekenhulp (30 euro nu, 130 in ons stelsel) in plaats van eigen ervaring. Het invulvak is vervallen. Het stuk staat op `status: concept` en `published: false`.
- **Kinderopvang:** in punt 2 staat nu dat het alleen werkt met genoeg plekken en medewerkers, zoals in het stuk. Besluit 16 november: de zin blijft. **Nog uit te werken:** een concrete maatregel voor genoeg plekken en medewerkers, met kosten en een bron.
- **Reactietermijn** in CONTRIBUTING: binnen vier weken (besluit 16 november).
- **Op GitHub nog doen:** de labels uit `.github/labels.yml` aanmaken. GitHub Discussions gaat aan zodra de site openbaar is (besluit 16 november).
- **Concepten klaar, niet gepubliceerd:** achtergrond "De Miljoenennota 2027 in vijf cijfers", analyse "Wat levert het Klimaat- en energiefonds op?", beleidsvoorstel "De innovatiebox richten op onderzoek in Nederland", opinie "De volgende generatie verdient een huis, geen rekening", opinie "Je gegevens één keer geven en zelf zien wie meekijkt", opinie "Eerst de leraar, dan de rest", opinie "Een toeslag die je moet terugbetalen, is geen hulp", opinie "Politiek die je kunt narekenen", opinie "Eerst de rekening, dan de beloftes", opinie "Het gat zit bij de groeiers, niet bij de reuzen", opinie "Een prijs werkt beter dan een loket", opinie "Welkom wie vlucht, blijven verdien je", opinie "Zorg betaalbaar houden zonder iemand zorg af te nemen", sjablonen voor wonen en een opinie. Zolang er minder dan drie stukken gepubliceerd zijn, toont de voorpagina het blok publicaties niet.

## Eindcontrole samenhang (opdracht 24)

### a. Dubbelingen samengevoegd

- **AI in de uitvoering:** het kader van drie niveaus stond in punt 5 en punt 24. Uitgewerkt in punt 24; punt 5 verwijst met één zin.
- **Innovatie:** het innovatiedeel van het Klimaat- en energiefonds staat in punt 10 en verwijst naar de centra in punt 12; punt 12 verwijst terug. Geen tweede innovatieverhaal.
- **Stroomnet:** uitgewerkt in punt 11. Punt 10, 12, 13, 26 en 37 verwijzen.
- **Mentale gezondheid:** punt 14 (hulp dichtbij, nieuwe behandelingen); punt 30 alleen schermen en sociale media. Geen overlap.
- **Fraude:** uitgewerkt in punt 24; punt 8 verwijst; punt 2 noemt alleen dat het stelsel fraudegevoelig is.
- **Gemeenten:** uitgewerkt in punt 19; punt 22 (jeugdzorg) en 21 raken het en worden in 19 genoemd.

### b. Tegenstrijdigheden opgelost

- **Nul tekort:** nergens meer als doel; overal het schuldanker (hooguit 1% tekort, schuld onder 50%, op termijn richting 30%).
- **Inkomenstoetsen in de ouderenzorg:** één automatische berekening via de aangifte, geen aparte aanvraag (punt 15).
- **Prioriteiten:** innovatie hoort nu bij de vierde prioriteit, "groen, stroom en innovatie" (README en punt 20). Nog steeds vijf.
- **Lijstkomma's:** vier opsommingen met een komma voor het laatste "en" herschreven (punt 10, 12, 20, 31). De overige ", en" en ", of" (circa 280) staan tussen twee hoofdzinnen met een eigen onderwerp; volgens Onze Taal mag dat. Niet een voor een herschreven.
- **Rekensom:** elke regel verwijst nu naar een punt; elke maatregel staat er één keer in.

### c. Tegenstrijdigheden die een keuze vragen

1. **"Niemand gaat er structureel op achteruit."** De rode draad in opdracht 24 noemt dit als belofte, maar het programma belooft het sinds 15 november bewust niet meer: na de overgang gaat volgens het landelijke model 17% er structureel op achteruit. In de README staat nu "een overgang waarin niemand er in één klap op achteruitgaat". Kiezen: de belofte terug (dan variant e uit opdracht 18 of verder) of de huidige, eerlijkere formulering houden.
2. **"Meer werken loont altijd."** Geldt niet voor elke extra werkdag van de minstverdienende ouder met een laag inkomen (opdracht 17). Kiezen: ouderkorting laten meegroeien met het arbeidsinkomen, of de zin nuanceren.
3. **"Geen nieuwe subsidiepotten" tegenover de uitbetaling van de WBSO aan start-ups** (punt 12). Per saldo budgetneutraal, maar het is een nieuwe uitbetaling via RVO. Kiezen: zo laten en uitleggen als verschuiving binnen een bestaande regeling, of schrappen.
4. **"Bewijzen of stoppen na vijf jaar" tegenover "de innovatiebox ligt tien jaar vast".** Voor bedrijven is stabiliteit het argument. Kiezen: de tien jaar houden als uitzondering met evaluatie na vijf, of ook hier vijf jaar.
5. **Vergrijzing na 2031** buiten de opgave (zie boven): eerst door de econoom laten doorrekenen (besluit 16 november).

Besluiten over 1 tot en met 4: zie bovenaan, Besluiten 16 november 2026.

### Niet gedaan

- **Per punt één zin over groen, vrij of eerlijk.** Bij de meeste punten blijkt de bijdrage al uit "In het kort". Een standaardzin onder elk van de 37 punten leest als opvulling; daarom niet toegevoegd. Wil de redactie het toch, dan is het een kleine klus per punt.
