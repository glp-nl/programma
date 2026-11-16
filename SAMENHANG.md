# Samenhang: open keuzes en controles

Werkdocument van de redactie. Hier staat wat bij het bijwerken van het programma opviel en wat een keuze vraagt. Het programma zelf is niet aangepast waar een keuze nodig is.

## Begroting na de Miljoenennota 2027

Stand 16 november 2026. Bron: [Miljoenennota 2027, tabel 2](https://www.rijksfinancien.nl/miljoenennota/2027), [budgettaire tabellen](data/README.md) en `python3 rekenhulp/schuldpad.py`.

**Wat veranderde.** Het startpunt is nu de raming van de Miljoenennota 2027: 2,5% tekort in 2028, het eerste jaar van ons pad. De stap naar 2,8% defensie in 2030 zit al in die raming (Defensie en het materieelfonds groeien van 29 naar 38 miljard tussen 2027 en 2031). De opgave voor de NAVO-norm is daarom alleen nog de laatste stap naar 3,5% in 2035: 9 tot 11 miljard in plaats van 16 tot 19. De totale opgave daalt van 36 tot 39 naar 29 tot 31 miljard. Het middenscenario haalt het doel van hooguit 1% daardoor net (0,9% in 2035), waar eerst 6,5 miljard openstond.

**Waarom dat met zorg gelezen moet worden.** De raming loopt tot 2031. Daarna lopen zorg en AOW door de vergrijzing verder op; zonder beleid kan het tekort in 2040 4,4% zijn. Die oploop staat niet als opgave in de tabel. Eerder ook niet, maar met een gat van 6,5 miljard was dat minder zichtbaar.

Keuze voor de redactie:

- (a) Zo laten, met de kanttekening in punt 6 en het dossier Rekensom (zo staat het nu).
- (b) Een risicorij toevoegen, zoals bij de EU-afdracht: "Risico: oploop vergrijzing na 2031, min 0 tot 10" (ruwweg tot 0,7% bbp in 2035, af te leiden uit de lange-termijnraming van het CPB). Dan is het middenscenario weer een gat van enkele miljarden.
- (c) De lange-termijnraming van het CPB (CEP 2026) eerst laten doorrekenen door de econoom in `toetsing/` en daarna kiezen.

Aanbeveling: (b). Het past bij "eerlijk over de rekening" en voorkomt dat het programma rooskleuriger oogt door een nieuwe raming.

**Schuldpad tegen de grens van 50%.**

| Scenario | Tekort in 2035 | Hoogste schuld |
| --- | --- | --- |
| Gunstig | overschot van 0,4% | 47,5% in 2029 |
| Midden | 0,9% | 48,3% in 2031 |
| Midden, 1 procentpunt minder groei | 0,9% | 50,6% |
| Tegenvallend | 2,2% | boven 50% vanaf 2032, 54,1% in 2040 |

De schuld komt in twee varianten boven de 50%. Opties, niet gekozen:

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
- **Kosten:** het gewogen model komt uit op 4,5 miljard. Dat past in de rij "min 4 tot 5" in punt 6. Geen afwijking.
- **Verdeling:** structureel gaat 63% van de huishoudens erop vooruit, 21% blijft gelijk en 17% gaat achteruit, gemiddeld 2.295 euro per jaar. Achteruit gaan vooral huishoudens met een besteedbaar inkomen boven 90.000 euro (92% van die groep) en paren met volwassen kinderen thuis (52%). Tussen 40.000 en 60.000 euro gaat 18% achteruit, gemiddeld 234 euro. Zzp'ers en eigenaren van een woning zitten niet in het landelijke model.
- **Een extra werkdag:** voor de minstverdienende ouder met een laag inkomen levert een extra dag in het GLP-stelsel 60 euro op tegen 90 nu, en voor de alleenstaande ouder 80 tegen 130 nu. Reden: nu betalen zij door de combinatiekorting vaak geen belasting over die dag; in ons stelsel is de werkkorting al bij 18.000 euro loon op zijn maximum en de ouderkorting een vast bedrag. Voor midden- en hogere inkomens levert een extra dag juist meer op (90 tegen 70, 130 tegen 30). Dit botst met de belofte "wie meer werkt, gaat er aantoonbaar op vooruit" voor juist de groep waar de opiniestukken over gaan. Mogelijke richting, niet gekozen: de ouderkorting laten oplopen met het arbeidsinkomen van de minstverdienende ouder in plaats van een vast bedrag. Hoort bij de keuze in opdracht 18.

## Niemand structureel achteruit: varianten (opdracht 18)

**Eerst een correctie op de opdracht.** De verliezen in de opdracht (alleenstaande −700 bij 25.000, eenverdiener −1.270, alleenstaande ouder −610) komen uit een eerdere werkhypothese. Sinds de besluiten van 15 november (hogere korting voor wie alleen woont, werkkorting tot 5.400, kindbedrag met afbouw) gaan onder modaal alleen nog zzp'ers en uitkeringen achteruit. De tabel op de referentie-landingspagina gebruikt nog de oude bedragen; op de site komen de huidige.

**Wie gaat nu nog structureel achteruit** (eindbeeld, zonder garantie): alleenstaanden rond 75.000 en 100.000 euro (−420 en −310), paren rond 100.000 (−470), zzp'ers vanaf 35.000 euro winst (−590 tot −2.470) en uitkeringen (ongeveer −90). Landelijk 17% van de huishoudens, gemiddeld 2.295 euro, vooral boven 90.000 euro besteedbaar ([rekenhulp](rekenhulp/README.md#wie-gaat-erop-vooruit-en-wie-achteruit)).

**Oorzaken.** Bij alleenstaanden en paren boven modaal: de werkkorting bouwt vanaf 35.000 euro af met 7%, bovenop het toptarief vanaf 80.000. Bij zzp'ers: de zelfstandigenaftrek verdwijnt, de mkb-winstvrijstelling verdwijnt boven 50.000 euro winst en de werkkorting bouwt af.

```
python3 rekenhulp/varianten.py
```

| Variant | Kosten stelsel (mld) | Extra t.o.v. nu (mld) | Landelijk achteruit | Voorbeelden nog meer dan 100 euro achteruit | Hoogste marginale druk |
| --- | --- | --- | --- | --- | --- |
| 0. Werkhypothese nu | 4,5 | 0,0 | 17% | Alleenstaande werknemer 75k −420; Alleenstaande werknemer 100k −310; Paar, twee werkenden 100k −470; Zzp'er 35k −590; Zzp'er 50k −260; Zzp'er 75k −2.170; Zzp'er 100k −2.470 | 62% (Eenverdiener, twee kinderen, 80k) |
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

**Aanbeveling: e (a2 en c), circa 3,6 miljard.** Landelijk gaat dan nog 8% structureel achteruit. Onder de voorbeelden blijven alleen zzp'ers met 75.000 en 100.000 euro winst over (−470 en −770). Dat eerlijk benoemen: wie veel winst maakt als zzp'er, levert iets in voor één regime voor werknemers en zelfstandigen. Samen met de bevinding over een extra werkdag (opdracht 17) is er een tweede keuze: de ouderkorting laten meegroeien met het arbeidsinkomen van de minstverdienende ouder.

Niet aangepast in het programma. Na de keuze: tabel in punt 1, rekenhulp (GLP_OVERGANG en GLP_EIND), de rij "nieuw belastingstelsel" in punt 6 en de bedragen op de website.

## Publicaties en dossiers (opdracht 23)

- **Cijfers in "Werken moet weer lonen" nagelopen** tegen [KVK, belastingtarieven 2026](https://www.kvk.nl/geldzaken/belastingtarieven-2026/): 78.426 euro, 49,5%, afbouw arbeidskorting 6,51% tussen 45.592 en 132.920 euro (samen ongeveer 56%) kloppen. Het kabinetsplan voor de kinderopvang (2029, 96% van de maximumuurprijs) en 55 van de 124 regelingen staan zo ook in punt 2 en 6. Niets herschreven.
- **Spanning met de rekenhulp.** Het stuk zegt: "wie meer werkt, moet er aantoonbaar op vooruitgaan". De vergelijking van een extra werkdag (opdracht 17) laat zien dat dat in ons stelsel voor de minstverdienende ouder met een laag inkomen en de alleenstaande ouder minder oplevert dan nu. Voor middeninkomens, zoals het gezin in het stuk, levert het juist meer op. Graag vóór publicatie kiezen: de ouderkorting aanpassen (zie opdracht 18) of de zin nuanceren.
- **Nog in te vullen door de auteur:** "[naam]" in de front matter en de verantwoording, en het vetgedrukte invulvak over de eigen opvangkosten. Het stuk staat op `status: concept` en `published: false`.
- **Kinderopvang:** in punt 2 staat nu dat het alleen werkt met genoeg plekken en medewerkers, zoals in het stuk. Een concrete maatregel daarvoor heeft het programma nog niet.
- **Reactietermijn** in CONTRIBUTING: binnen twee weken. Een eigen voorstel; graag bevestigen.
- **Op GitHub nog doen:** de labels uit `.github/labels.yml` aanmaken. GitHub Discussions staat niet aan (vraagt moderatie, eerst akkoord).
- **Concepten klaar, niet gepubliceerd:** achtergrond "De Miljoenennota 2027 in vijf cijfers", analyse "Wat levert het Klimaat- en energiefonds op?", beleidsvoorstel "De innovatiebox richten op onderzoek in Nederland", sjablonen voor wonen en een opinie. Zolang er minder dan drie stukken gepubliceerd zijn, toont de voorpagina het blok publicaties niet.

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
5. **Vergrijzing na 2031** buiten de opgave (zie boven): risicorij toevoegen of niet.

### Niet gedaan

- **Per punt één zin over groen, vrij of eerlijk.** Bij de meeste punten blijkt de bijdrage al uit "In het kort". Een standaardzin onder elk van de 37 punten leest als opvulling; daarom niet toegevoegd. Wil de redactie het toch, dan is het een kleine klus per punt.
