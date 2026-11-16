# Open data voor de rekensom

Elk officieel bedrag in de rekensom ([punt 6](../punten/06-begroting-en-rekensom/README.md)) is terug te vinden in een openbaar bestand. Deze map bevat de bestanden en een overzicht van de bedragen die we gebruiken.

Bijwerken bij een nieuwe Miljoenennota is één stap:

```
python3 scripts/update-data.py
```

Het script haalt de bestanden op, leest ze in (alleen Python 3, geen extra pakketten) en schrijft [overzicht.md](overzicht.md). Daarna vergelijk je het overzicht met de tabel in punt 6. Zonder internet: `--offline`.

Rijksfinanciën biedt alleen downloads, geen API: [overzicht van alle datasets](https://www.rijksfinancien.nl/overzicht-datasets). Open data van de Rijksoverheid is vrij te gebruiken.

| Bestand | Bron | Opgehaald | Tabel | Waarvoor |
| --- | --- | --- | --- | --- |
| `rijksfinancien/Budgettaire_Tabellen_2027_OW_incl.csv` | [Rijksfinanciën](https://www.rijksfinancien.nl/sites/default/files/bestanden/open_data/Budgettaire_Tabellen_2027_OW_incl.csv) | 16 november 2026 | Budgettaire tabellen ontwerpbegroting 2027, inclusief premies; bedragen in duizenden euro's | Uitgaven per begroting (Defensie, OCW, VWS, SZW, KGG en fondsen) als basis voor de rekensom; de NAVO-stap in de raming. Niet in de repo (1 MB); het script haalt het op |
| `rijksfinancien/MJN-2027_Bijlagen_4_Fiscale_Regelingen.xlsx` | [Rijksfinanciën](https://www.rijksfinancien.nl/sites/default/files/bestanden/open_data/MJN-2027_Bijlagen_4_Fiscale_Regelingen.xlsx) | 16 november 2026 | Miljoenennota 2027, bijlage 4, tabel 4.3.2 (budgettair belang per regeling, 2022 tot 2027) | Hypotheekrenteaftrek, innovatiebox, WBSO, laag vpb-tarief, mkb-winstvrijstelling, zelfstandigenaftrek, verlaagde btw en de andere fiscale regelingen in punt 6 |
| `rijksfinancien/Tabellen_MJN_2026_12_INTEGRAAL_OVERZICHT_KLIMAAT.xlsx` | [Rijksfinanciën](https://www.rijksfinancien.nl/sites/default/files/bestanden/open_data/Tabellen_MJN_2026_12_INTEGRAAL_OVERZICHT_KLIMAAT.xlsx) | 16 november 2026 | Miljoenennota 2026, bijlage 12, integraal overzicht klimaat | Klimaatgeld over alle begrotingen ([punt 10](../punten/10-groen/README.md)). De bijlage van 2027 staat nog niet als dataset online |

Niet beschikbaar: de monitor investeringsfondsen (Miljoenennota 2026, bijlage 11) is als dataset leeg. De uitgaven van het Klimaat- en energiefonds staan sinds 2027 als hoofdstuk M in de budgettaire tabellen.

Kerncijfers zonder dataset komen rechtstreeks uit de [Miljoenennota 2027, tabel 2](https://www.rijksfinancien.nl/miljoenennota/2027) (tekort, schuld, uitgaven, inkomsten en bbp 2026 tot 2031). Die staan ook in `rekenhulp/schuldpad.py`.

Andere open data in de repo: [rekenhulp/data](../rekenhulp/data) (CBS-tabel 83932NED, besteedbaar inkomen naar huishoudtype, voor het landelijke model). De schuld van het laatste jaar haalt `schuldpad.py` live op bij het CBS (tabel 85968NED).
