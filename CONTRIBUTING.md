---
---

# Meeschrijven aan het programma

Iedereen mag meeschrijven aan het programma van het Groen Liberaal Platform: open source politiek. Elk punt van het programma staat in een eigen map onder [`punten/`](punten/README.md), met één bestand: `README.md`. Wil je iets aan de zorg veranderen, dan pas je alleen `punten/14-zorg/README.md` aan. Een voorstel doe je met een pull request: een voorgestelde wijziging in de tekst die anderen kunnen lezen, bespreken en goedkeuren. Een redactie beslist uiteindelijk wat erin komt.

Alles wat je hier schrijft is openbaar: je voorstel, je reacties en je gebruikersnaam.

## De drie toetsstenen

Elk voorstel moet passen bij alle drie:

- **Groen:** het maakt Nederland niet vuiler, en liefst schoner.
- **Vrij:** het geeft mensen en bedrijven meer vrijheid en verantwoordelijkheid, en de overheid niet meer taken zonder dat er een vervalt. Wil je dat de overheid ingrijpt, beantwoord dan de zeven vragen uit [punt 5](punten/05-kleinere-overheid/README.md).
- **Eerlijk:** het zegt wat het kost, wie het betaalt en wat de tegenargumenten zijn.

## De spelregels

1. **Elke euro telt mee.** Kost of levert je voorstel geld op, pas dan ook de tabel in de rekensom aan ([punten/06-begroting-en-rekensom/README.md](punten/06-begroting-en-rekensom/README.md)). Een eigen schatting mag, maar schrijf er "eigen schatting" bij.
2. **Feiten met een bron.** Elk cijfer en elk feit krijgt een link naar een betrouwbare bron, bij voorkeur de overheid, het CPB, het CBS, een planbureau of wetenschappelijk onderzoek. Primaire bron eerst, nieuws alleen als er niets anders is. Zet er een datum bij ("stand november 2026"). Officiële ramingen gaan voor eigen schattingen. Data in de repo alleen met een open licentie. Buitenlandse cijfers alleen ter controle. Hooguit één of twee bronlinks per alinea; de rest staat in de [bronnenbibliotheek](BRONNEN.md) en de [open data](data/README.md).
3. **Tegenargumenten horen erbij.** Bij een nieuw of groter voorstel zet je de sterkste kritiek onder "Kritiek en tegenargumenten" in de map van dat punt.
4. **Kort en uitgewerkt samen.** Elk punt heeft een deel "In het kort" en een deel "Uitwerking". Verandert de koers, pas dan allebei aan. Verandert de kern van een punt, pas dan ook de zin aan op de [voorpagina](README.md), in het [overzicht](punten/README.md) en in `_data/punten.yml` (de kaarten op de website).
5. **Helder Nederlands.** Korte zinnen, gewone woorden. "In het kort" moet te lezen zijn voor iedereen; de uitwerking mag dieper gaan.
6. **Juridisch houdbaar.** Een voorstel dat botst met de Grondwet, Europees recht of verdragen zeg je eerlijk, en je beschrijft de route om het te veranderen.

## Een nieuw punt toevoegen

Maak een nieuwe map in `punten/` met het volgende nummer, bijvoorbeeld `punten/21-cultuur/README.md`, en gebruik dezelfde opbouw als de andere punten: In het kort, Uitwerking, Kritiek en tegenargumenten. Zet het punt ook in de tabel op de voorpagina, in het overzicht en onder het juiste thema in `_data/punten.yml`.

## Meedoen zonder programmeerkennis

Je hebt alleen een gratis GitHub-account nodig.

1. Ga naar [Issues](https://github.com/GLU-NL/programma/issues/new/choose) en kies een sjabloon: **Betere bron**, **Rekenfout**, **Nieuw idee of verbetering** of **Vraag**.
2. Vul in over welk punt of dossier het gaat, wat er anders moet en welke bron je hebt. Gewone taal is genoeg.
3. Klik op "Submit new issue". De redactie geeft het een label, zoals `dossier:zorg`, en reageert binnen vier weken.
4. Komt je voorstel in het programma, dan zie je in de wijzigingsgeschiedenis wat er veranderde en waarom. Wordt het afgewezen, dan blijft het issue zichtbaar met de reden.

Wil je zelf de tekst aanpassen? Klik onderaan elke pagina van de website op "Deze pagina verbeteren". GitHub maakt dan een voorstel (een pull request) voor je klaar. Zoek je een plek om te beginnen, kijk dan naar issues met het label `goede eerste bijdrage`. De labels staan in [`.github/labels.yml`](.github/labels.yml).

## Zo doe je een voorstel

1. **Begin met een issue** als je een idee eerst wilt bespreken. Kies het sjabloon "Nieuw idee of verbetering", "Betere bron", "Rekenfout" of "Vraag".
2. **Maak een pull request** met je wijziging. Kleine tekstwijzigingen doe je direct: open het bestand op GitHub en klik op het potloodje, of gebruik "Deze pagina verbeteren" onderaan elke pagina van de website.
3. **Vul de checklist in** die bij elk pull request verschijnt.
4. **Bespreking:** iedereen kan reageren. Houd het bij de inhoud.
5. **Besluit:** zie hieronder.

## Wie beslist

Het programma wordt beheerd zoals open-source software: voorstellen, bespreking, review, besluit en een vaste versie.

**Rollen**

- **De redactie** bewaakt de samenhang van het programma en voegt voorstellen samen. Wie erin zit, staat in [`.github/CODEOWNERS`](.github/CODEOWNERS).
- **De rekenmeester** is een lid van de redactie dat de rekensom bewaakt. Elk voorstel dat geld kost of oplevert, heeft zijn of haar goedkeuring nodig.
- **Vakreviewers** kennen een thema, zoals zorg of migratie, en kijken mee bij voorstellen over dat thema.

**Drie soorten voorstellen**

| Soort | Voorbeeld | Wat er nodig is |
| --- | --- | --- |
| Correctie | Een fout, een verouderde bron, een onduidelijke zin | Eén goedkeuring van de redactie |
| Uitwerking binnen de koers | Een punt beter onderbouwen, een dossier aanvullen | Twee goedkeuringen, waarvan die van de rekenmeester als het geld raakt |
| Koerswijziging | Een andere kernzin, een nieuwe maatregel in "In het kort", een andere keuze in de rekensom | Eerst een issue met het label `koers`, minstens twee weken open voor reacties. Daarna besluit de redactie en schrijft ze in het issue waarom |

Zolang er geen leden zijn, beslist de redactie over koerswijzigingen. Komen er leden, dan stemmen zij over koerswijzigingen; hoe precies, leggen we dan hier vast.

**Tegenstrijdige voorstellen** legt de redactie naast elkaar in één issue. Ze kiest met de drie toetsstenen en de zeven vragen uit punt 5, en schrijft op waarom. Een afgewezen voorstel blijft zichtbaar, met de reden.

**Samenhang.** Een voorstel komt pas in het programma als het past bij de rest: de rekensom klopt nog, de kernzinnen op de voorpagina, in het overzicht en in de kaarten zijn gelijk, en de voorbeelden in [Wat betekent dit voor jou?](voor-jou/README.md) kloppen nog. Wat te groot is voor een punt, komt in een [dossier](dossiers/README.md).

**Reactietermijn.** De redactie reageert binnen vier weken op elk issue en elk pull request, ook als het antwoord is dat iets langer duurt.

**Publicaties.** Naast het programma verschijnen [publicaties](publicaties/index.html) van vier soorten: analyse, opinie, beleidsvoorstel en achtergrond. Elk stuk heeft een auteur en een datum, en wijzigingen na publicatie staan onderaan ("Bijgewerkt op ...: ..."). Een opinie is herkenbaar als opinie; een analyse en een achtergrond blijven feitelijk. Geen publicatie zonder bronnen en geen cijfer zonder datum. Een stuk staat eerst als concept in `_publicaties/` (met `status: concept` en `published: false`). Het verschijnt pas op de site als de redactie de status op `gepubliceerd` zet en `published: false` weghaalt. Lokaal bekijken kan met `jekyll serve --unpublished`. Kommaregels en stijl volgen Onze Taal; zie [DESIGN.md](DESIGN.md).

**Versies.** Het programma krijgt vaste versies, met een overzicht van wat er veranderd is en waarom. De pdf's horen bij een versie. Zo kan iedereen zien welke tekst op welk moment gold.

## Gedrag

- Op de inhoud, nooit op de persoon.
- Geen beledigingen, discriminatie of persoonlijke gegevens van anderen.
- Kritiek op andere partijen is prima, als die over hun standpunten gaat en eerlijk is.
- De redactie kan reacties verbergen en deelnemers uitsluiten die zich hier niet aan houden.

## Licentie

Door bij te dragen ga je ermee akkoord dat je bijdrage onder dezelfde licentie valt als de rest van de tekst: [Creative Commons Naamsvermelding 4.0](https://creativecommons.org/licenses/by/4.0/deed.nl). Iedereen mag de tekst dus hergebruiken, mits de bron wordt genoemd.
