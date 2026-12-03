---
---

# Meeschrijven aan het plan

Iedereen mag meeschrijven aan het plan van het Groen Liberaal Platform. Je hoeft geen lid te zijn en je hoeft niets van techniek te weten. Een redactie beslist wat erin komt, en legt uit waarom.

Alles wat je schrijft is openbaar: je voorstel, je reacties en je gebruikersnaam.

## Drie manieren om mee te doen

| Wat je wilt | Wat je doet | Wat je nodig hebt |
| --- | --- | --- |
| Een fout, een betere bron of een idee melden | [Open een melding](https://github.com/glp-nl/programma/issues/new/choose) en kies een sjabloon: betere bron, rekenfout, nieuw idee of vraag | Een gratis GitHub-account |
| Zelf een tekst verbeteren | Klik onderaan een pagina op "Deze pagina verbeteren". GitHub maakt er een voorstel van | Een gratis GitHub-account |
| Meekijken als econoom of jurist | Lees de [toetsvraag voor een econoom](toetsing/econoom.md) of de [toetsvraag voor een jurist](toetsing/jurist.md) | Vakkennis; een account hoeft niet |

Schrijf in gewone taal. Zeg over welk punt het gaat, wat er anders moet en welke bron je hebt. Zoek je een plek om te beginnen, kijk dan naar meldingen met het label `goede eerste bijdrage`.

## Waar een voorstel aan moet voldoen

Elk voorstel past bij alle drie de toetsstenen.

- **Groen.** Het maakt Nederland niet vuiler, en liefst schoner.
- **Vrij.** Het geeft mensen en bedrijven meer vrijheid en verantwoordelijkheid. Wil je dat de overheid ingrijpt, beantwoord dan de zeven vragen uit [punt 5](punten/05-kleinere-overheid/README.md).
- **Eerlijk.** Het zegt wat het kost, wie het betaalt en wat de tegenargumenten zijn.

Daarnaast gelden vier regels.

1. **Elke euro telt mee.** Kost of levert je voorstel geld op, dan hoort het in [de rekensom](punten/06-begroting-en-rekensom/README.md). Een eigen schatting mag, als je erbij zet dat het een eigen schatting is.
2. **Feiten met een bron.** Elk cijfer krijgt een link naar een betrouwbare bron en een datum. Liefst de overheid, een planbureau, het CBS of wetenschappelijk onderzoek. Nieuws alleen als er niets anders is.
3. **Tegenargumenten horen erbij.** Zet de sterkste kritiek erbij, ook als die je niet uitkomt.
4. **Helder Nederlands.** Korte zinnen en gewone woorden.

Botst een voorstel met de Grondwet, Europees recht of een verdrag, zeg dat er dan bij en beschrijf wat er moet veranderen.

## Wat er met je voorstel gebeurt

De redactie reageert binnen vier weken, ook als het antwoord is dat iets langer duurt. Iedereen kan in de tussentijd reageren.

| Soort voorstel | Voorbeeld | Wat er nodig is |
| --- | --- | --- |
| Correctie | Een fout, een verouderde bron, een onduidelijke zin | Eén goedkeuring van de redactie |
| Uitwerking binnen de koers | Een punt beter onderbouwen, een dossier aanvullen | Twee goedkeuringen. Raakt het geld, dan is een daarvan van de rekenmeester |
| Koerswijziging | Een andere kernzin, een nieuwe maatregel, een andere keuze in de rekensom | Eerst een melding met het label `koers`, minstens twee weken open voor reacties. Daarna besluit de redactie en schrijft ze op waarom |

- **Komt je voorstel erin,** dan zie je in de geschiedenis wat er veranderde en waarom.
- **Wordt het afgewezen,** dan blijft het zichtbaar, met de reden.
- **Spreken twee voorstellen elkaar tegen,** dan legt de redactie ze naast elkaar en kiest ze met de drie toetsstenen.

## Wie beslist

- **De redactie** bewaakt de samenhang van het plan en voegt voorstellen samen.
- **De rekenmeester** is het lid van de redactie dat de rekensom bewaakt.
- **Vakreviewers** kennen een onderwerp, zoals zorg of migratie, en kijken mee bij voorstellen daarover.

Zolang er geen leden zijn, beslist de redactie over koerswijzigingen. Komen er leden, dan stemmen zij daarover. Hoe precies, leggen we dan hier vast.

## Gedrag

- Op de inhoud, nooit op de persoon.
- Geen beledigingen, discriminatie of persoonlijke gegevens van anderen.
- Kritiek op partijen is prima, als die over hun standpunten gaat en eerlijk is.
- De redactie kan reacties verbergen en deelnemers uitsluiten die zich hier niet aan houden.

## Licentie

Wat je bijdraagt, valt onder dezelfde licentie als de rest van de tekst: [Creative Commons Naamsvermelding 4.0](https://creativecommons.org/licenses/by/4.0/deed.nl). Iedereen mag de tekst hergebruiken, als de bron wordt genoemd.

## Voor wie zelf de tekst aanpast

Dit deel is voor wie rechtstreeks in de bestanden werkt.

**Waar alles staat.** Elk punt heeft een eigen map onder [`punten/`](punten/README.md), met één bestand, `README.md`. Wil je iets aan de zorg veranderen, dan pas je alleen `punten/14-zorg/README.md` aan. Elk punt heeft drie delen: Wat we voorstellen, Uitwerking en Kritiek en tegenargumenten.

**Een voorstel indienen.** Open het bestand op GitHub, klik op het potloodje en dien je wijziging in als pull request. Vul de checklist in die dan verschijnt. Wil je een idee eerst bespreken, open dan een melding.

**Samenhang.** Een wijziging komt pas in het plan als de rest nog klopt.

- Verandert de koers van een punt, pas dan "Wat we voorstellen" en "Uitwerking" allebei aan.
- Verandert de kernzin, pas die dan ook aan op de [voorpagina](https://groenliberaalplatform.nl/), in het [overzicht](punten/README.md) en in `_data/punten.yml`, waar de kaarten op de website uit komen.
- Kost of levert het geld op, pas dan de tabel in de rekensom aan.
- Kijk of de voorbeelden in [Wat betekent dit voor jou?](voor-jou/README.md) nog kloppen.
- Wat te groot is voor een punt, komt in een [dossier](dossiers/README.md).

**Een nieuw punt.** Maak een map in `punten/` met het volgende nummer en gebruik de opbouw van de andere punten. Zet het punt ook op de voorpagina, in het overzicht en onder het juiste thema in `_data/punten.yml`.

**Bronnen.** De volledige regels staan in de [bronnenbibliotheek](BRONNEN.md). Kort: de primaire bron eerst, een officiële raming boven een eigen schatting, hooguit één of twee links per alinea, en data in de repository alleen met een open licentie. Officiële cijfers staan als [open data](data/README.md) in de repository.

**Publicaties.** Naast het plan verschijnen [publicaties](publicaties/index.html) van vier soorten: analyse, opinie, beleidsvoorstel en achtergrond. Een stuk staat eerst als concept in `_publicaties/`. Het verschijnt pas als de redactie de status op `gepubliceerd` zet. Elk stuk heeft een auteur, een datum en bronnen. Wijzigingen na publicatie staan onderaan.

**Versies.** Het plan heeft vaste versies. Het versienummer staat in `_data/versie.yml` en wat er per versie veranderde in [CHANGELOG.md](CHANGELOG.md), met inhoud en tekst apart. De pdf's horen bij een versie.

**Wie er in de redactie zit** staat in [CODEOWNERS](https://github.com/glp-nl/programma/blob/main/.github/CODEOWNERS). De labels voor meldingen staan in [labels.yml](https://github.com/glp-nl/programma/blob/main/.github/labels.yml).
