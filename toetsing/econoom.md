# Toetsvraag voor een econoom

> Wil je de rekensom van het Groen Liberaal Platform narekenen? Hieronder staat wat we willen weten, in volgorde van belang.

## Wie wij zijn

Het Groen Liberaal Platform (GLP) is een denktank die open source werkt. Ons plan is open: iedereen kan meelezen en meeschrijven, en partijen mogen er vrij uit putten. We willen eerlijk zijn over wat onze plannen kosten. Daarom staat bij elk plan een bedrag, en daarom vragen we iemand van buiten om die bedragen te toetsen.

Bijna alle bedragen zijn een orde van grootte of een eigen schatting. Een CPB-doorrekening is er niet. We vragen geen volledige doorrekening, wel een oordeel: klopt de orde van grootte, wat missen we, en waar rekenen we ons rijk?

## Wat we vragen

**1. De rekensom als geheel** ([punt 6](../punten/06-begroting-en-rekensom/README.md))

- Klopt per rij de orde van grootte na acht jaar?
- Hypotheekrenteaftrek en eigenwoningforfait: wij rekenen 6 tot 7 miljard in jaar acht, op een saldo van 9 miljard (aftrek 12,1, forfait 3,4, aftrek bij geen of kleine schuld 0,3). Klopt de aanname dat na acht jaar 40 tot 57% van de aftrek nog bij oude hypotheken zit? En hoort de aftrek van financieringskosten eigen woning (0,77 miljard in 2027) erbij?
- Tellen rijen dubbel? Wij twijfelen bij kleinere rijksdienst, subsidies doorlichten en subsidies op nulbasis, en bij fossiele tegenover fiscale regelingen ([dossier Doorrekening](../dossiers/rekensom.md)).
- Het doel is een schuld die nooit boven de 50% van het bbp komt, met een structureel tekort van hooguit 1%. In het middenscenario is het tekort na acht jaar ongeveer 1,2%, net boven dat doel, en dan nog zonder de oploop door vergrijzing na 2031. Is dat verdedigbaar?
- Ons schuldpad laat de schuld in het middenscenario stijgen tot 48,7% in 2032 en daarna dalen ([dossier Doorrekening](../dossiers/rekensom.md), na te rekenen met `python3 schuldpad.py`). Kloppen de aannames over groei, rente en herfinanciering?
- Hoeveel loopt het structurele saldo tussen 2031 en 2035 op door de vergrijzing, vooral zorg en AOW, volgens de langetermijnraming van het CPB? Die oploop staat nu niet in de opgave. Met uw antwoord nemen we hem als rij in de rekensom op.

**2. Het nieuwe belastingstelsel** ([punt 1](../punten/01-belasting/README.md), [rekenhulp](../rekenhulp/README.md))

- Het landelijke model op CBS-data komt op 8,0 miljard per jaar, plus 0,5 miljard voor zelfstandigen buiten het model. Is de methode bruikbaar? Het mist lage inkomens: de zorgtoeslag komt uit op 4,9 tegen 6,5 miljard in werkelijkheid.
- Kloppen de rekenvoorbeelden in punt 1 en de rekenhulp? Sinds 18 november bouwt de werkkorting af vanaf 47.500 euro (maximum 5.250 euro), de algemene korting vanaf 31.000 euro met 8,5%, en heeft de zorgbijdrage boven 150.000 euro een maximum van 5.000 euro per jaar. Sinds 16 november krijgen zelfstandigen 1.000 euro extra werkkorting en groeit de ouderkorting mee met het arbeidsinkomen (25% boven 15.000 euro, tot 3.000 euro). Daarmee mist het middenscenario het doel van 1% tekort net, met circa 3 miljard.
- Bij een hypotheek rekent de rekenhulp sinds 16 november met aflossing: annuïteit van dertig jaar uit 2026, inflatie 2,3%, WOZ-stijging 3,8% per jaar en de wettelijke afbouw van de aftrek bij geen of kleine eigenwoningschuld ([rekenhulp](../rekenhulp/README.md#hypotheek-in-de-tijd)). Daardoor komt een gezin met een gewone hypotheek ook zonder aftrek op een plus uit. Zijn die aannames verdedigbaar, en is het juist om het rentebedrag met de inflatie te verminderen terwijl de inkomens gelijk blijven?
- Klopt de tabel met de marginale druk? De hoogste druk is 62%, voor ouders tussen 80.000 en 100.000 euro.
- De mkb-winstvrijstelling over de eerste 50.000 euro winst is bij ons volledig aftrekbaar, ook tegen het toptarief van 49,5%; nu telt ze in de hoogste schijf tegen 37,56%. Wij schatten de kosten ruw op 0,2 tot 0,3 miljard per jaar na acht jaar. Klopt dat?
- De bijstand is een nettobedrag. Hoe beweegt die mee zonder zorgtoeslag, en wat kost dat?
- Gedragseffecten zitten er niet in. Welke zijn het grootst?

Alles is na te rekenen met `python3 rekenhulp.py`, `--marginaal`, `--koopkracht` en `python3 landelijk.py`.

**3. Zorg** ([dossier Zorg](../dossiers/zorg.md))

- Wij kiezen het demografiepad uit de ombuigingslijst van 2025: 7,3 miljard aan maatregelen in 2030. Die raming rekende nog met een verlaging van het eigen risico die niet doorgaat. Wij schatten dat het gat daardoor zakt naar ongeveer 2,5 tot 3,5 miljard, en dat onze maatregelen (2,8 tot 4 miljard na acht jaar) het dus ongeveer dekken. Dat is de aanname waar onze zorgnorm op rust. Klopt ze?
- Besparingen in de Zvw helpen de begroting alleen als de premie niet meedaalt. Hoe moet dat in de rekensom staan?

**4. Vermogen** ([punt 4](../punten/04-vermogen-en-winst/README.md), [dossier Vermogen](../dossiers/vermogen.md))

- Wat kost het om de box 3-wet van 2028 niet in te voeren en direct naar belasting bij verkoop te gaan? Wij rekenen 0,5 tot 2,5 miljard in jaar acht.
- Wat levert de grens van 1 miljoen euro op, waarboven de waardestijging elk jaar wordt belast?
- Wat levert het op als beleggen via een bv wordt belast als beleggen privé?
- Wat kost de opbouwrekening voor starters tot 35 jaar?

**5. Werk** ([dossier Werk](../dossiers/werk.md))

- Wat doet een WW van 80% in de eerste drie maanden met de opbrengst van de kortere WW?
- Wat kost een redelijk scholingsbudget per werkzoekende?
- Wat kost een collectieve verzekering voor het tweede ziektejaar?

**6. CO₂-prijs** ([dossier CO₂-prijs](../dossiers/co2-prijs.md))

- De prijs stijgt met twee keer de achterstand op het klimaatpad, met grenzen van 25% erboven en 10% eronder. Reageert dat te hard of te zacht?

## Wat we met je antwoord doen

We verwerken het in het plan en de rekensom, en zeggen er eerlijk bij wat er verandert. Met je toestemming noemen we je naam. Je antwoord mag kort zijn: per vraag een oordeel en waar we fout zitten, is al veel waard.

Reageren kan via een [issue](https://github.com/glp-nl/programma/issues) of per mail naar [groenliberaalplatform@gmail.com](mailto:groenliberaalplatform@gmail.com).

---

[Website](https://groenliberaalplatform.nl/) · [Toetsvraag voor een jurist](jurist.md)
