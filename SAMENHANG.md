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
