# Validatie van de rekenhulp

Bootst de rekenhulp het huidige stelsel (2026) goed na? Dat toetsen we tegen gepubliceerde bedragen, met een tolerantie van 1% of 100 euro per jaar, wat het grootst is.

```
python3 rekenhulp/tests/validatie_2026.py
```

## Bronnen

- **Zorgtoeslag:** de officiële formule staat in de [nota van toelichting bij het besluit over de normpercentages 2026](https://zoek.officielebekendmakingen.nl/blg-1214483.pdf): normpremie is 1,912% (alleen) of 4,289% (met partner) van het drempelinkomen plus 13,73% van het inkomen daarboven. De bedragen per inkomen komen uit de [tabel van Kassa](https://www.bnnvara.nl/kassa/artikelen/zorgtoeslag-gaat-in-2026-omlaag-hoeveel-krijg-jij-per-maand-gestort), op basis van de Belastingdienst. Opgehaald 16 november 2026.
- **Heffingskortingen en tarieven:** [KVK, belastingtarieven 2026](https://www.kvk.nl/geldzaken/belastingtarieven-2026/), een tweede bron naast de Belastingdienst waar de parameters vandaan komen. Opgehaald 16 november 2026.

## Uitkomst

| Referentie | Bron | Verwacht per jaar | Model | Verschil | Binnen tolerantie |
| --- | --- | --- | --- | --- | --- |
| Zorgtoeslag, alleenstaand, 29.500 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 1.548 | 1.548 | 0 | ja |
| Zorgtoeslag, alleenstaand, 30.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 1.512 | 1.512 | 0 | ja |
| Zorgtoeslag, alleenstaand, 31.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 1.368 | 1.374 | 6 | ja |
| Zorgtoeslag, alleenstaand, 32.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 1.236 | 1.237 | 1 | ja |
| Zorgtoeslag, alleenstaand, 33.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 1.092 | 1.100 | 8 | ja |
| Zorgtoeslag, alleenstaand, 34.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 960 | 963 | 3 | ja |
| Zorgtoeslag, alleenstaand, 35.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 828 | 825 | -3 | ja |
| Zorgtoeslag, alleenstaand, 36.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 684 | 688 | 4 | ja |
| Zorgtoeslag, alleenstaand, 37.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 552 | 551 | -1 | ja |
| Zorgtoeslag, alleenstaand, 38.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 408 | 413 | 5 | ja |
| Zorgtoeslag, alleenstaand, 39.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 276 | 276 | 0 | ja |
| Zorgtoeslag, alleenstaand, 40.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 132 | 139 | 7 | ja |
| Zorgtoeslag, alleenstaand, 41.000 | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 0 | 1 | 1 | ja |
| Zorgtoeslag, met partner, 29.500 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 2.952 | 2.952 | 0 | ja |
| Zorgtoeslag, met partner, 30.000 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 2.916 | 2.916 | 0 | ja |
| Zorgtoeslag, met partner, 32.000 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 2.652 | 2.641 | -11 | ja |
| Zorgtoeslag, met partner, 35.000 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 2.232 | 2.229 | -3 | ja |
| Zorgtoeslag, met partner, 38.000 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 1.824 | 1.817 | -7 | ja |
| Zorgtoeslag, met partner, 40.000 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 1.548 | 1.543 | -5 | ja |
| Zorgtoeslag, met partner, 42.000 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 1.272 | 1.268 | -4 | ja |
| Zorgtoeslag, met partner, 45.000 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 864 | 856 | -8 | ja |
| Zorgtoeslag, met partner, 48.000 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 444 | 444 | 0 | ja |
| Zorgtoeslag, met partner, 50.000 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 180 | 170 | -10 | ja |
| Zorgtoeslag, met partner, 51.000 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 36 | 32 | -4 | ja |
| Zorgtoeslag, met partner, 51.500 samen | Kassa (BNNVARA), tabel zorgtoeslag 2026 op basis van de Belastingdienst | 0 | 0 | 0 | ja |
| Arbeidskorting maximum, bij 45.592 | KVK, belastingtarieven 2026 | 5.685 | 5.685 | 0 | ja |
| Arbeidskorting nul, bij 132.920 | KVK, belastingtarieven 2026 | 0 | 0 | -0 | ja |
| Arbeidskorting afbouw per 1.000 euro boven 45.592 | KVK, belastingtarieven 2026 | 65 | 65 | 0 | ja |
| Algemene heffingskorting maximum | KVK, belastingtarieven 2026 | 3.115 | 3.115 | 0 | ja |
| Algemene heffingskorting nul, bij 78.426 | KVK, belastingtarieven 2026 | 0 | 0 | 0 | ja |
| Box 1, belasting over 78.426 euro voor kortingen (controle op de tarieven) | KVK, belastingtarieven 2026 | 28.753 | 28.753 | 0 | ja |

31 van 31 binnen tolerantie (1% of 100 euro per jaar).

## Verklaring van de verschillen

- **Zorgtoeslag:** de verschillen zijn hooguit 10 euro per jaar. De gepubliceerde tabel rondt af op hele euro's per maand, en de Belastingdienst rekent met het drempelinkomen tot op de euro. Het model rekent met een rechte lijn vanaf 29.736 euro. Dat is dezelfde formule.
- **Kortingen:** de controle op de tarieven en kortingen is een controle op de parameters, niet op de berekening van een heel huishouden.

## Wat nog niet gevalideerd is

- **Het besteedbaar inkomen van een heel huishouden.** Daarvoor zijn de koopkrachtplaatjes van de Miljoenennota of de proefberekening van de Belastingdienst nodig. Die staan niet als open data online; de vergelijking moet met de hand.
- **Het kindgebonden budget.** De bronnen die we vonden, spreken elkaar tegen over de grens waar de afbouw begint (29.736 of 29.697 euro). Eerst de officiële tabel van de Belastingdienst nalopen.
- **Uitkeringen.** De bijstand is een nettobedrag en zit nog niet goed in het model.
- **Lage inkomens in het landelijke model.** De zorgtoeslag komt landelijk uit op 4,9 miljard tegen 6,5 in werkelijkheid ([README](README.md#wat-kost-het-voor-heel-nederland)).
