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
