# Samenhang: open keuzes en controles

Werkdocument van de redactie. Hier staat wat bij het bijwerken van het plan opviel en wat een keuze vraagt. Het plan zelf is niet aangepast waar een keuze nodig is.

## Opdrachten 18 november 2026

Vier opdrachten: van programma naar plan, wie betaalt het stelsel, het stelsel eerlijker verdelen en het polder-silhouet. Niets is gecommit.

### Overzicht

| Opdracht | Gedaan | Wacht op de redactie | Niet gelukt of niet gedaan |
| --- | --- | --- | --- |
| 1. Van programma naar plan | Naam en koppen, toon, versie v0.4 met changelog en pagina `/plan/wijzigingen/`, voordeur, doorrekening, controle. Statuslabels, filter en het blok "Wat we nog niet weten" staan erin | Niets | Het blok publicaties op de voorpagina blijft verborgen: er is nog geen stuk gepubliceerd |
| 2. Wie betaalt het stelsel (cijfers later gecorrigeerd, zie Besluit 18 november) | CBS-data opgehaald, `rekenhulp/verdeling.py` met `verdeling(G)`, varianten B, C en B+C, tabellen in `rekenhulp/README.md` | Vraag 2: de variantkeuze | Stap 4 (punt 1, punt 6, voor-jou, opiniestuk) niet uitgevoerd. De rekenhulppagina op de site is niet aangepast |
| 3. Eerlijker verdelen | Stap 0, daarna op jouw akkoord de zoektocht (`zoek_verdeling.py`) en stap 5 met set 1 | Niets | Onder de strikte eisen is er geen geldige set; de gekozen set gebruikt een marge van 100 euro. De 55% en 58% marginale druk zijn niet gehaald |
| 4. Polder-silhouet | Bestand, wrapper, CSS, pauze buiten beeld, controle op 1440 en 390 breed | Niets | Lighthouse en de opname in Chrome DevTools kon ik niet draaien; in plaats daarvan gemeten met een script (zie onder) |

### Status per punt (opdracht 1, stap 3): goedgekeurd en ingevuld op 18 november

Ingevuld in `_data/punten.yml` zoals in de tabel, met één aanpassing: bij punt 1 is de vraag wie het stelsel betaalt vervangen door de vraag of het verlies onder 80.000 euro kleiner kan. Label, filter en het blok "Wat we nog niet weten" staan op de site en in de pdf.

De status zegt hoe ver een voorstel is uitgewerkt, niet hoe wenselijk het is. Voorstel: 21 uitgewerkt, 14 in onderzoek, 2 open vraag. Na akkoord vul ik `status` en `open_vragen` in `_data/punten.yml`; label, filter en het blok onder elk punt verschijnen dan vanzelf. De open vragen in de laatste kolom komen uit de kritiekblokken, dit bestand en de toetsvragen in `toetsing/`.

| Punt | Voorgestelde status | Reden | Open vragen voor het blok |
| --- | --- | --- | --- |
| 1 Belasting | in-onderzoek | Opdracht 2 en 3 lopen; de rekenhulp is niet door een econoom getoetst | Wie betaalt het stelsel en moet dat anders? Hoe pakt de bijstand uit zonder zorgtoeslag? Hoe stellen we de afbouw af, nu de druk tot 62% oploopt? |
| 2 Toeslagen | in-onderzoek | Hangt aan het stelsel van punt 1; maatregel voor opvangplekken ontbreekt (dit bestand) | Hoe komen er genoeg opvangplekken en medewerkers, en wat kost dat? |
| 3 Werk | in-onderzoek | Dossier Werk heeft open vragen; drie vragen liggen bij de econoom | Wat doet een WW van 80% in de eerste maanden met de opbrengst? Wat kost een scholingsbudget per werkzoekende? Wat kost een verzekering voor het tweede ziektejaar? |
| 4 Vermogen en winst | open-vraag | Het punt zegt zelf dat de aansluiting tussen eenmanszaak, bv en holding niet is uitgewerkt; de keuze staat open in dit bestand | Blijft het gebruikelijk loon en krijgt de buffer in de bv een grens? Is jaarlijks belasten boven 1 miljoen euro juridisch houdbaar? Wat kost de overstap in box 3? |
| 5 Kleinere overheid | uitgewerkt | Toetsingskader en vervaldatum zijn uitgewerkt | Kan een wet automatisch vervallen na vijf jaar? |
| 6 Begroting en doorrekening | in-onderzoek | 31 rijen zijn eigen schatting, circa 3 miljard staat open, de vergrijzing na 2031 ligt bij de econoom | Hoe sluit het gat van circa 3 miljard? Hoeveel loopt het tekort na 2031 op door de vergrijzing? Tellen rijen dubbel? |
| 7 Bestuur | open-vraag | De rol van de Raad van State en de oppositie is volgens het punt zelf niet uitgewerkt | Adviseert de Raad van State alleen, of kan hij een wet tegenhouden? Welke grondwetswijzigingen zijn nodig voor één Kamer? |
| 8 Rechtsstaat | uitgewerkt | Geen open vragen gevonden | |
| 9 Migratie | in-onderzoek | Geen juridische toets van het hele model; de terugkeerhub wacht op de rechter | Houden de vier routes stand binnen EU-recht en EVRM? Keurt de rechter een terugkeerhub goed? Mag de klok van vijf jaar twee jaar stilstaan? |
| 10 Groen | in-onderzoek | Dossier CO₂-prijs: de formule ligt bij de econoom | Reageert de automatische prijsstijging te hard of te zacht? |
| 11 Landbouw, stikstof, stroomnet | uitgewerkt | Geen open vragen in het kritiekblok | |
| 12 Techland | uitgewerkt | Uitgewerkt in zes onderdelen | Hoeveel levert de begrenzing van de innovatiebox op? |
| 13 Wonen | in-onderzoek | Open keuzes over de hypotheekrenteaftrek in dit bestand; eigen drempels moeten langs een jurist | Geldt het vervallen forfait ook zonder hypotheek? Mag de provincie ingrijpen bij 80% in twee jaar? Kloppen de aannames over aflossen? |
| 14 Zorg | in-onderzoek | Dossier Zorg; de dekking van het demografiepad ligt bij de econoom | Dekken de maatregelen het demografiepad? Hoe telt een besparing in de Zvw mee als de premie daalt? |
| 15 Ouderenzorg | uitgewerkt | | |
| 16 Onderwijs | uitgewerkt | | |
| 17 AOW | uitgewerkt | | |
| 18 Defensie en Europa | uitgewerkt | NAVO-tempo is besloten op 15 november | |
| 19 Veiligheid, gemeenten | in-onderzoek | Legalisering van cannabis ligt als vraag bij de jurist | Kan landelijke legalisering binnen de VN-verdragen en het Europese recht? |
| 20 Invoering | uitgewerkt | Volgorde en spelregel staan vast | Wat vraagt elke verandering per dienst aan mensen en geld? |
| 21 Armoede en schulden | uitgewerkt | | Wie beheert het overzicht van schulden en wie stelt de regeling vast? |
| 22 Jeugdzorg | uitgewerkt | | |
| 23 Cultuur en media | uitgewerkt | | |
| 24 Digitale overheid en AI | uitgewerkt | Kader van drie niveaus uitgewerkt | Past het kader bij de AVG en de Europese AI-verordening? |
| 25 Pensioen | uitgewerkt | | |
| 26 Energierekening | in-onderzoek | De terugsluis hangt aan het dossier CO₂-prijs; de voorbeeldtabel heeft verzonnen getallen | Hoeveel krijgt een huishouden terug bij welke CO₂-prijs? |
| 27 Dierenwelzijn | in-onderzoek | Het verplichte label voor import ligt bij de jurist | Mag Nederland het label verplichten voor producten uit andere landen? |
| 28 Caribisch Nederland | uitgewerkt | | Wat kost het klimaatplan voor de eilanden? |
| 29 Ontwikkelingshulp | in-onderzoek | Terugkeer via visa ligt bij de jurist | Kan Nederland strengere visumregels alleen invoeren? |
| 30 Sport en gezond leven | uitgewerkt | | |
| 31 Buitenland | uitgewerkt | | |
| 32 Mbo en hoger onderwijs | uitgewerkt | | |
| 33 Justitie | uitgewerkt | | |
| 34 Democratie | uitgewerkt | | |
| 35 Water | in-onderzoek | Onderdeel van het dossier Wonen (waar bouwen) | |
| 36 Europa | in-onderzoek | Dossier Europa; verdragswijziging ligt bij de jurist | Vragen rode kaart, vervaldatum en opt-out alle drie een verdragswijziging? |
| 37 Mobiliteit | uitgewerkt | | |

Twijfelgevallen: 11 (onze eigen lezing als tegenstander noemt de stapeling voor de boer, maar dat is geen kritiek van buiten), 20 (zonder uitvoeringstoets) en 35 (ik vond geen eigen open vraag in het punt).

### Vraag 2: welke variant (opdracht 2)

Uitkomst van `python3 rekenhulp/verdeling.py`, structureel, eigen schatting op CBS 83931NED. Volledige tabellen in `rekenhulp/README.md`.

- Het stelsel kost in dit model 7,4 miljard per jaar: 9,4 miljard aan winsten en 2,0 miljard aan verliezen.
- De winst landt onderaan: 61% in de klasse tot 30.000 euro, 21% tussen 30.000 en 50.000 euro.
- Van de verliezen valt 44% boven 200.000 euro (97.800 personen) en 15% tussen 80.000 en 200.000 euro. Ook onder 80.000 euro zijn er verliezen, samen 41%: vooral mensen zonder kinderen die niet alleen wonen en dus de extra korting voor alleenstaanden missen. Dat zijn paren tussen 50.000 en 80.000 euro en volwassenen die bij anderen inwonen, met een uitkering of een laag loon.

| Variant | Omslagpunt werknemer | Omslagpunt zzp'er | Aandeel 200k+ in de rekening | Aandeel 80k-200k | Hoogste marginale druk | Netto kosten, mld |
| --- | --- | --- | --- | --- | --- | --- |
| Huidig | 172.000 | 160.000 | 44% | 15% | 62% | 7,4 |
| B, 4% extra afbouw en zorgbijdrage 2,5% (even duur als nu) | 93.000 | 101.000 | 25% | 31% | 66% | 7,5 |
| C, mkb-winstvrijstelling blijft | 172.000 | 264.000 | 41% | 14% | 62% | 8,1 |
| B+C, 2% extra afbouw en zorgbijdrage 2,5% | 102.000 | 534.000 | 23% | 24% | 64% | 8,3 |

- **B is alleen een vergelijking.** Elke B-variant brengt de druk voor ouders op 64 of 66% en is volgens de regel uit de opdracht afgekeurd. De werkhypothese zelf zit met 62% ook boven de 60%.
- **C haalt het doel niet.** De omslagpunten liggen nu 12.000 euro uit elkaar. Met C wordt dat 92.000 euro, in het voordeel van de zzp'er, en het kost 0,6 miljard.
- **De vraag:** huidig houden, of C? Mijn advies is huidig houden en eerst de vraag over de mkb-winstvrijstelling hieronder beantwoorden, want die bepaalt de uitkomst voor zzp'ers meer dan C.

### Vraag 3: opdracht 3 stopt bij stap 0

`python3 rekenhulp/verdeling.py --validatie`. Beide beslisregels zeggen nee.

1. **De top draagt niet de helft.** Werknemers boven 200.000 euro (66.400 personen, 595 miljoen) en zzp'ers boven 150.000 euro (48.600 personen, 225 miljoen) dragen samen 820 miljoen, 41% van alle verliezen. Het zijn 115.000 mensen, niet 90.000.
2. **Het stelsel kost geen 4 miljard.** Dit model geeft 7,4 miljard, het landelijke model 8,3 en de rij in punt 6 is 7,5 tot 8,5. De 4 miljard uit de opdracht is de stand van 15 november.

| Groep en inkomensklasse | Personen | Gemiddelde verandering | Verliezen (mln) | Aandeel in alle verliezen |
| --- | --- | --- | --- | --- |
| Werknemer, 300.000 en meer | 25.700 | −17.170 | −442 | 22% |
| Werknemer, 50.000 tot 80.000 | 2.065.500 | +270 | −260 | 13% |
| Uitkering, tot 30.000 | 911.900 | +90 | −229 | 12% |
| Werknemer, 200.000 tot 300.000 | 40.700 | −3.780 | −154 | 8% |
| Werknemer, tot 30.000 | 1.528.300 | +1.450 | −121 | 6% |
| Zzp'er, 300.000 en meer | 5.800 | −19.210 | −112 | 6% |
| Werknemer, 30.000 tot 50.000 | 2.488.400 | +490 | −103 | 5% |
| Werknemer, 80.000 tot 100.000 | 516.400 | +120 | −96 | 5% |
| Werknemer, 100.000 tot 150.000 | 358.600 | +100 | −80 | 4% |
| Zzp'er, 200.000 tot 300.000 | 13.600 | −5.500 | −75 | 4% |
| Werknemer, 150.000 tot 200.000 | 76.100 | −360 | −42 | 2% |
| Alle andere groepen samen | | | −264 | 13% |
| **Totaal** | 12.997.200 | +570 | −1.978 | 100% |

| Groep | Personen | Totaal (mln) | Winsten (mln) | Verliezen (mln) | Aandeel in alle verliezen |
| --- | --- | --- | --- | --- | --- |
| Werknemer | 7.099.700 | +3.468 | +4.765 | −1.298 | 66% |
| Zzp'er | 1.077.700 | +1.273 | +1.550 | −276 | 14% |
| Dga | 283.600 | +59 | +134 | −75 | 4% |
| Uitkering | 1.189.100 | +250 | +491 | −241 | 12% |
| Pensioen | 3.347.100 | +2.386 | +2.474 | −87 | 4% |

Wat dit zegt: de groep uit het vermoeden is de grootste enkele betaler, maar geen meerderheid. Opvallend zijn de uitkeringen tot 30.000 euro (12%), waar de bijstand niet goed in het model zit, en werknemers tussen 50.000 en 80.000 euro (13%): paren zonder kinderen en volwassenen die bij anderen inwonen. Let op: ruim 350 miljoen van de verliezen onder 80.000 euro hangt aan mijn aanname dat 20% van de volwassenen inwoont en de extra korting voor alleenstaanden niet krijgt.

Wat ik van je nodig heb:

- Geldt opdracht 3 nog, met 7,4 tot 8,3 miljard als startpunt in plaats van 4? Eis 1 wordt dan "goedkoper dan de rij in punt 6".
- De knoppen passen niet op de werkhypothese. De opdracht zoekt met een algemene korting van 4.000 tot 4.700 euro en een afbouw vanaf 70.000 tot 100.000 euro. De werkhypothese heeft 3.770 euro met afbouw vanaf 30.000 euro, een werkkorting die afbouwt vanaf 45.000 euro en drie tarieven in plaats van één basistarief. Wil je zoeken rond de werkhypothese, of is een ander ontwerp bedoeld?
- Eis 3 (hooguit 58% voor een ouder) haalt de werkhypothese zelf niet: 62%.

### Opdracht 3 vervolg: de zoektocht (18 november, na jouw akkoord)

Uitgevoerd met de vier bijstellingen die je goedkeurde. `python3 rekenhulp/zoek_verdeling.py`, volledige uitkomst in `rekenhulp/README.md`.

- **Strikte eisen: geen geldige set.** Van de 14.580 punten besparen er 12.761 geld, en alle 12.761 schenden eis 5. Elke knop die geld bespaart, raakt een voorbeeldhuishouden dat nu net op een plus staat of al inlevert. De dichtstbijzijnde ongeldige set bespaart 0,4 miljard en strandt op drie huishoudens, met hooguit 200 euro per jaar.
- **Met een marge van 100 euro per jaar: wel.** Dat is de grens die de rekenhulp al gebruikt voor "gelijk gebleven". Dan zijn er 54 geldige punten.

| Set | Wat verandert | Besparing knoppen | Smaak 1: alles naar de top | Smaak 2: helft naar het tekort |
| --- | --- | --- | --- | --- |
| 1 | Afbouw algemene korting vanaf 31.000 euro met 8,5%; werkkorting maximaal 5.250 euro, afbouw vanaf 47.500 euro | 0,5 mld | Zorgbijdrage hooguit 5.000 euro per persoon. Verlies top 421 miljoen (was 820). Stelsel 0,04 mld goedkoper | Zorgbijdrage 4%. Verlies top 680 miljoen. Stelsel 0,3 mld goedkoper |
| 2 | Als set 1, plus algemene korting 3.735 euro en afbouw werkkorting 6,5% | 0,5 mld | Als set 1 | Als set 1 |
| 3 | Afbouw algemene korting 8,5%; werkkorting maximaal 5.250 euro, afbouw vanaf 50.000 euro | 0,4 mld | Zorgbijdrage 3%. Verlies top 516 miljoen. Strandt op eis 6: omslagpunt zzp'er 21.000 euro onder dat van de werknemer | Zorgbijdrage 4%. Verlies top 680 miljoen. Stelsel 0,2 mld goedkoper |

- **Middeninkomens, eerlijk gezegd:** in set 1 gaan inkomens tussen 50.000 en 80.000 euro er gemiddeld 310 euro per jaar op vooruit, tegen 350 in de werkhypothese. Tot 30.000 euro is het 1.070 tegen 1.110.
- **Wat de marge kost:** een paar voorbeelden zakken verder. In set 1 gaat een paar zonder kinderen met 200.000 euro van −160 naar −230 en tweeverdieners met kinderen met 200.000 euro van −190 naar −260.
- **Geen set haalt 55% en 58%.** De marginale druk blijft 56% en 62%, zoals nu.
- **Mijn advies: set 1, smaak 1.** Minder knoppen dan set 2, voldoet aan alle eisen en halveert de bijdrage van de top zonder het tekort te vergroten. Het maximum van 5.000 euro wordt bereikt bij 253.000 euro.

### Besluit 18 november: set 1, alles naar de top, marge 100 euro. Doorgevoerd

| Knop | Was | Nu |
| --- | --- | --- |
| Afbouw algemene korting | vanaf 30.000 euro, 8% | vanaf 31.000 euro, 8,5% |
| Werkkorting maximum | 5.400 euro | 5.250 euro |
| Afbouw werkkorting | vanaf 45.000 euro | vanaf 47.500 euro |
| Zorgbijdrage boven 150.000 euro | 4,85% zonder maximum | 4,85%, hooguit 5.000 euro per persoon per jaar |

Verwerkt in: `rekenhulp.py`, `assets/rekenhulp.js` en `_data/rekenmodel.json` (400 huishoudens gelijk, 31 van 31 validaties), punt 1 (kortingen, beide tabellen met kolommen tot 300.000 euro, alinea "Wie betaalt het stelsel?"), punt 3, punt 6 (rij nieuw belastingstelsel), punt 14, voor-jou (Thomas en Noor 3.500 in plaats van 3.400), `toetsing/econoom.md`, alle tabellen uit scripts in `rekenhulp/README.md` en het dossier Koopkracht, changelog en pdf.

Nagelopen en ongewijzigd: de 30, 90, 110 en 130 euro per extra werkdag in de opiniestukken kloppen nog. "Werken moet weer lonen" heeft geen zin over hogere inkomens die moest veranderen. De marginale druk blijft 56% en 62%.

Niet ververst: `rekenhulp/GEVOELIGHEID.md` (rekent nog met werkkorting 5.400) en de vaste bedragen in de lopende tekst van het dossier Koopkracht.

**Correctie op mijn eerdere cijfers.** De eerste versie van `verdeling.py` nam aan dat 20% van de volwassenen bij anderen inwoont. Het CBS geeft de plaats in het huishouden per inkomensklasse (83931NED): tussen 50.000 en 100.000 euro is dat 4%. Met de echte cijfers:

| | Eerder gemeld | Gecorrigeerd |
| --- | --- | --- |
| Kosten stelsel, werkhypothese 16 november | 7,4 mld | 8,0 mld, gelijk aan het landelijke model |
| Aandeel van de top in de verliezen, 16 november | 41% | 46% |
| Mensen onder 80.000 euro met verlies, 16 november | 2,45 mln, gemiddeld 330 euro | 2,18 mln, gemiddeld 290 euro |
| Na het besluit: kosten | | 8,0 mld (0,04 goedkoper) |
| Na het besluit: verlies van de top | | 418 miljoen (was 817), 29% van alle verliezen |
| Na het besluit: onder 80.000 euro met verlies | | 2,27 mln, gemiddeld 320 euro; 0,62 mln daarvan minder dan 100 euro |

De zoektocht is opnieuw gedraaid met de gecorrigeerde mix en geeft dezelfde set 1; de gekozen set voldoet aan alle eisen met de marge van 100 euro. De toets van opdracht 3 (top draagt meer dan de helft) blijft nee: 46%.

**De ruim 2 miljoen onder 80.000 euro.** Wie het zijn, na het besluit:

| Groep | Personen | Gemiddeld verlies per jaar |
| --- | --- | --- |
| Werknemers in een paar zonder kinderen | 0,88 mln | 310 euro |
| Werknemers die bij anderen inwonen | 0,31 mln | 490 euro |
| Uitkering, inwonend | 0,14 mln | 820 euro |
| Uitkering, in een paar | 0,11 mln | 500 euro |
| Alleenstaande werknemers | 0,22 mln | 160 euro |
| Pensioen, in een paar | 0,19 mln | 140 euro |

Oorzaak bij de werkenden: boven ongeveer 47.500 euro is de werkkorting lager dan de arbeidskorting nu, en wie niet alleen woont, krijgt de 800 euro extra niet. Set 1 heeft dit iets verergerd (728 miljoen in plaats van 624); dat is de prijs van de lagere bijdrage van de top. Wat ik heb doorgerekend:

- De extra korting voor alleenstaanden verkleinen en de algemene korting verhogen: verschuift het verlies naar alleenstaanden en uitkeringen (alleenstaande met 25.000 euro van +120 naar −20). Afgeraden.
- Algemene korting 100 euro hoger voor iedereen: kost 1,1 miljard en er blijven 1,5 miljoen mensen met meer dan 100 euro verlies.
- Inwonenden de helft van de extra korting geven: kost 0,8 miljard.
- Geen van deze is goedkoop. Het antwoord dat al in het plan zit: de eerste stap van de belastingverlaging is een hogere werkkorting, en die komt precies bij deze groep terecht. De overgangsgarantie dekt de eerste jaren.
- De uitkeringen blijven onzeker: de bijstand is een nettobedrag en zit niet goed in het model.

### Essay "Nederland eet zijn toekomst op"

De eerste versie staat als pagina op `/waarom/` (`waarom/README.md`), met een link op Over en in de voettekst. De werktitels zijn uit de koppen gehaald en "programma" is "plan" geworden. De inleiding van de pdf (`brochure/inleiding.md`) is niet vervangen. Besluit 18 november: de korte versie blijft, aangevuld met een deel over open source politiek. De tweede, langere versie is niet gebruikt.

### Voorvertoning voor Cloudflare

`../glp-voorvertoning/` en `../glp-voorvertoning.zip` zijn opnieuw gebouwd: zonder `/programma` in de paden, met de concept-publicaties, zonder de losse markdown-bestanden, met `_headers` en `robots.txt` die zoekmachines weren.

### Conflicten en afwijkingen

- **Denktank, geen partij.** Besluit 18 november: de formulering blijft weg, zoals op 15 november besloten. De alinea op Over uit opdracht 1 (geen partij, geen kandidaten, geen verkiezingen) is weer geschrapt. De zin "Groen Liberaal Platform is een liberale denktank" op de voorpagina en in de README staat er nog.
- **37 punten, niet 40.** De opdracht noemt 40 punten.
- **Het kopje heette "In het kort", niet "Wat we doen".** Ik heb het kopje boven de vinkjes hernoemd naar "Wat we voorstellen", in alle 37 punten, de CSS, de pdf en de sjablonen.
- **Er is geen pagina `/programma/`.** Dat is alleen het pad van de site op GitHub en dat blijft. Het plan staat op `/punten/`. Nieuw: `/plan/` stuurt door naar `/punten/` en `/plan/wijzigingen/` toont `CHANGELOG.md`.
- **Punt 6 heet nu "Begroting en doorrekening"** en het dossier "Doorrekening". De mappen en adressen zijn niet veranderd.
- **Pdf.** De nieuwe naam is `assets/GLP-Plan-voor-Nederland-v0.4.pdf`. `assets/GLP-programma-volledig.pdf` is een kopie, zodat oude links werken.
- **Versie.** v0.4, november 2026, zoals de opdracht voorstelt. Eerdere versies hadden geen nummer; de changelog begint bij het verschil met de pdf van 15 november.
- **Kernzinnen.** Alleen punt 2 en punt 13 zijn omgezet naar een voorstel. Andere kernzinnen in de wij-vorm ("We pakken misdaadgeld af", "Ministers kiezen we op kennis", "We steunen Oekraïne") staan nu onder het kopje "Wat we voorstellen" en heb ik gelaten. Zeg het als je ze allemaal omgezet wilt.
- **Marginale druk.** Punt 1 noemt 62% voor ouders tussen 80.000 en 100.000 euro, `toetsing/econoom.md` noemt 60% tussen 80.000 en 120.000 euro. Het model geeft 62%. Niet aangepast.
- **Mkb-winstvrijstelling in de rekenhulp. Besluit 18 november: 49,5% blijft.** In het GLP-stelsel gaat de vrijstelling volledig af, ook tegen het toptarief; nu telt ze in de hoogste schijf tegen 37,56%. Redenen: eenvoud, en het omslagpunt van de zzp'er (160.000 euro) blijft dicht bij dat van de werknemer (172.000 euro). Op termijn scheelt het hooguit ongeveer 760 euro per jaar per zzp'er met een hoge winst; ruw 0,2 tot 0,3 miljard per jaar na acht jaar, niet doorgerekend. Vastgelegd in punt 1, punt 6, de rekenhulp-README en als vraag aan de econoom. De rekenhulp zelf is niet gewijzigd.
- **Variant B.** De opdracht vraagt een afbouw van de kortingen vanaf 80.000 euro "in plaats van pas hoger". In de werkhypothese zijn de kortingen daar al grotendeels weg. Ik heb B doorgerekend als extra afbouw van de werkkorting boven 80.000 euro.
- **Aantal zzp'ers.** `landelijk.py` rekent de extra werkkorting voor 530.000 ondernemers. Het CBS telt 1,08 miljoen zelfstandige ondernemers. `verdeling.py` geeft ze allemaal het urencriterium; de waarheid ligt ertussen.
- **Mobiele padding.** De opdracht noemt 64px als oorspronkelijke waarde. Op een telefoon was het 40px; die waarde staat er nu.
- **Algemene regel voor iconen.** `svg[aria-hidden]` in `style.css` maakt van elke verborgen svg een lijntekening. Voor het silhouet is dat uitgezet, anders kregen alle vlakken een dikke rand.

### Controle opdracht 1

Aangepaste regels per pagina (`git diff --numstat`, toegevoegd en verwijderd):

| Pagina | Toegevoegd | Verwijderd |
| --- | --- | --- |
| 37 punten samen (meeste in punt 6: 13) | 78 | 76 |
| 11 publicaties samen | 25 | 25 |
| Dossiers | 15 | 15 |
| README.md | 17 | 13 |
| index.html (ook volgorde, dossiers en silhouet) | 68 | 26 |
| CONTRIBUTING.md | 8 | 8 |
| toetsing | 6 | 6 |
| downloads, punten/README.md | 5 elk | 5 elk |
| over | 4 | 2 |
| overgenomen, BRONNEN.md, _data/punten.yml | 3 elk | 3 elk |
| kern, voor-jou, publicaties/index.html | 1 elk | 1 elk |

Partijwoorden, gevonden en gemeld:

| Woord | Vindplaats | Gedaan |
| --- | --- | --- |
| kiezer, kiezers | punt 7:20, 17:25, 19:15, 20:29, 34:3 tot 17, 35:9, 36:36, 37:26; README.md:64 en 89; `_data/punten.yml`:38 en 59; opiniestuk Politiek die je kunt narekenen:21 | Gelaten: gaat over het referendum en over kiezers in het algemeen |
| lid, leden, stemmen | CONTRIBUTING.md:6, 54 en 57; Politiek die je kunt narekenen:47 | Gelaten en gemeld: "Komen er leden, dan stemmen zij" past bij een vereniging of partij. Jouw keuze |
| coalitie | overgenomen:12 (coalitieakkoord als mijlpaal), punt 31:13 (het huidige akkoord) | Gelaten |
| verkiezingsprogramma | overgenomen:11; Politiek die je kunt narekenen:7 en 17 | Gelaten: gaat over partijen, niet over GLP |
| partij over GLP zelf | punt 9 ("voor een liberale partij") | Herschreven naar "voor liberalen" |
| "andere partijen" | index.html, over, Politiek die je kunt narekenen:35 | "Andere" geschrapt: GLP is geen partij |
| fractie, stem op, lid worden van GLP | Niet gevonden | |
| onafhankelijk over GLP zelf | over ("een kleine, onafhankelijke denktank") | Geschrapt. Alle andere vindplaatsen gaan over rechters, toetsen en evaluaties |

Checklist pdf en site, na een nieuwe bouw van beide:

- [x] Alle 37 punten aanwezig in pdf en op de site, in nummervolgorde, tien thema's.
- [x] Bedragen gelijk: 59 van 59 rijen uit de tabellen van punt 6 en 78 van 78 bedragen uit punt 1 staan gelijk in pdf en site.
- [x] Versie: pdf-titel "Groen Liberaal Platform – Plan voor Nederland v0.4 (november 2026)", voettekst op elke pagina, site in kop van het plan en in de voettekst.
- [x] Statuslabels: 37 punten met status op de site en in de pdf (21 uitgewerkt, 14 in onderzoek, 2 open vraag), 21 punten met open vragen.
- [x] Geen "Wat we doen", "In het kort", "wij voeren in", "we schaffen af" of "Rekensom" in de pdf. "Programma" komt nog voor in Deltaprogramma, leefstijlprogramma, het software-voorbeeld en de webadressen. Op de site staan de oude woorden alleen in de changelog.
- [x] Links: 2.911 interne links op de gebouwde site, nul kapot. Het oude pdf-adres werkt.
- [x] Opmaak pdf: 115 pagina's, inhoudsopgave op één pagina, geen waarschuwingen van het bouwscript. Niet elke pagina met het oog nagelopen.
- [x] Rekenhulp: 31 van 31 validaties, 400 huishoudens gelijk tussen Python en de browser.

### Controle opdracht 4

Gemeten met een script in Chromium op de lokaal gebouwde site, niet met Lighthouse of DevTools.

- 1440 breed: silhouet zichtbaar op 14% dekking, knoppen en de speerpuntenkaart staan erboven, geen horizontale schuifbalk.
- 390 breed: silhouet verborgen, onderste padding 40px, geen lege ruimte.
- Vijf seconden met de processor vier keer vertraagd: 60 beelden per seconde, geen lange taken.
- Buiten beeld: klasse `polder-pauze` staat aan en er loopt geen animatie.
- Minder beweging: nul animaties.
- Geen extra netwerkverzoek voor het silhouet. Niet in de pdf: die wordt uit de markdown gebouwd.
- De ids in het bestand hebben het voorvoegsel `polder-`. Vijf klassen in het bestand hebben geen regel (`polder-pik`, `polder-fiets`, `polder-dein`); die delen staan stil, zoals bedoeld.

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
