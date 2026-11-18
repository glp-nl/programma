# Data bij de rekenhulp

Ruwe open data van het CBS, zoals opgehaald. Licentie van de bron: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.nl), bronvermelding "CBS".

| Bestand | Bron en tabel | Jaar | Opgehaald | Gebruikt door |
| --- | --- | --- | --- | --- |
| `cbs-83932NED-besteedbaar-2025.json` | CBS StatLine [83932NED](https://opendata.cbs.nl/ODataApi/odata/83932NED), inkomen van huishoudens naar inkomensklasse en huishoudkenmerken | 2025 (voorlopig) | 14 november 2026 | `landelijk.py` |
| `cbs-83931NED-persoonlijk-inkomen-2024-2025.json` | CBS StatLine [83931NED](https://opendata.cbs.nl/ODataApi/odata/83931NED), inkomen van personen naar inkomensklasse en persoonskenmerken; hier alleen het persoonlijk inkomen, mannen en vrouwen samen | 2024 (definitief) en 2025 (voorlopig) | 18 november 2026 | `verdeling.py` (rekent met 2024) |
| `cbs-mwin2024-tabel-6.2.1-primair-inkomen-werkenden-2022.json` | CBS, [Materiële welvaart in Nederland 2024](https://longreads.cbs.nl/materiele-welvaart-in-nederland-2024/welvaart-van-werkenden/), hoofdstuk Welvaart van werkenden, tabel 6.2.1: zzp'ers, zmp'ers en werknemers naar persoonlijk primair inkomen in klassen van 2.000 euro | 2022 (voorlopig) | 18 november 2026 | Controle van de bovenkant in `README.md`; de tabel stopt bij 200.000 euro |

De eerste twee bestanden zijn het antwoord van de OData-dienst van het CBS, ongewijzigd. Het derde is de tabel onder de grafiek op de pagina van het CBS, omgezet naar JSON; een OData-tabel met deze indeling bestaat niet.

Opnieuw ophalen (83931NED):

```
curl "https://opendata.cbs.nl/ODataApi/odata/83931NED/TypedDataSet?\$format=json&\$filter=Inkomensbegrippen%20eq%20'A043963'%20and%20Geslacht%20eq%20'T001038'%20and%20(Perioden%20eq%20'2024JJ00'%20or%20Perioden%20eq%20'2025JJ00')"
```
