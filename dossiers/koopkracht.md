# Dossier: Koopkracht

> Wat houdt een huishouden over, met huur, hypotheek en btw erbij? Werkversie.

## Wat er nu staat

De tabel in [punt 1](../punten/01-belasting/README.md) laat alleen belasting, kortingen, toeslagen en kindregelingen zien. De hypotheekrenteaftrek en de btw zitten er niet in. Daardoor is het geen volledig beeld.

## Werkversie

Na acht jaar, zonder overgangsgarantie, per jaar. Gemaakt met de [rekenhulp](../rekenhulp/README.md): `python3 rekenhulp.py --koopkracht`.

| Huishouden | Besteedbaar nu | Nieuw stelsel | Hypotheekrenteaftrek | Btw horeca | Samen | Samen in % |
| --- | --- | --- | --- | --- | --- | --- |
| Alleenstaand, huurt, huurtoeslag | 27.210 | +580 | 0 | −30 | +550 | +2,0% |
| Alleenstaand, huurt | 33.850 | +650 | 0 | −90 | +560 | +1,7% |
| Alleenstaand, koopt (hypotheek 250.000) | 45.550 | +140 | −1.630 | −130 | −1.620 | −3,6% |
| Gezin, huurt, twee werkenden, kinderen 6 en 9 | 51.190 | +5.330 | 0 | −80 | +5.250 | +10,3% |
| Gezin, koopt (hypotheek 360.000), kinderen 6 en 9 | 79.160 | +1.850 | −2.330 | −180 | −660 | −0,8% |
| Gezin, koopt (hypotheek 770.000), kinderen 4 en 7 | 132.190 | −2.500 | −4.150 | −330 | −6.980 | −5,3% |
| Eenverdiener, koopt (hypotheek 250.000), kinderen 3 en 7 | 54.880 | +820 | −1.620 | −100 | −890 | −1,6% |
| Alleenstaande ouder, huurt, kind 5 | 40.140 | +690 | 0 | −40 | +650 | +1,6% |
| Zzp'er, huurt | 39.960 | −480 | 0 | −100 | −580 | −1,4% |
| AOW met pensioen, huis afbetaald | 34.180 | +40 | 0 | −90 | −50 | −0,1% |

Aannames: hypotheekrente 4%, huur en zorgpremie gelijk aan nu, huurtoeslag blijft als woonbudget, uitgaven aan horeca en logies tussen 300 en 3.000 euro per jaar.

**Wat dit laat zien**

- Werkende gezinnen die huren, gaan er het meest op vooruit.
- Wie een hypotheek heeft, levert het meest in, door de afbouw van de aftrek: na acht jaar ongeveer 1.600 tot 2.300 euro per jaar, bij een hypotheek van 770.000 euro ruim 4.000.
- Zzp'ers leveren een paar honderd euro in. Alleenstaanden die huren en gepensioneerden gaan er iets op vooruit of blijven gelijk.
- De btw op horeca kost de meeste huishoudens minder dan 200 euro per jaar.

## Wat er nog niet in zit

- **De lagere belasting daarna.** De opbrengst van de aftrek gaat eerst naar het tekort en pas later terug via lagere tarieven. Hoeveel en wanneer, hangt af van de begroting.
- **Huur en huizenprijzen.** Afbouw van de aftrek remt de huizenprijzen; wat dat doet met de woonlasten, zit niet in het model.
- **Zorg.** Eigen bijdragen naar inkomen voor wijkverpleging, Wmo en dagbesteding ([dossier Zorg](zorg.md)).
- **Energie.** De CO₂-prijs en de korting op de energierekening heffen elkaar gemiddeld op, maar niet per huishouden ([punt 26](../punten/26-energierekening/README.md)).
- **Uitkeringen.** De bijstand is een nettobedrag; hoe die meebeweegt, zit nog niet goed in het model.
- **De marginale druk** staat apart in de [rekenhulp](../rekenhulp/README.md#marginale-druk).

## Open vragen

- **Wie draagt de eerste jaren het meest?** De eerste acht jaar betalen hogere inkomens het meest, via het toptarief van 49,5%, de afbouw van de werkkorting en de zorgbijdrage boven 150.000 euro. Die zorgbijdrage vervalt na acht jaar in de wet. Daarna krijgen zij het meest terug: een alleenstaande met 200.000 euro gaat van 1.440 euro achteruit naar 7.730 euro vooruit ([punt 1](../punten/01-belasting/README.md)). Moeten hogere inkomens de eerste jaren minder bijdragen? De zorgbijdrage schrappen kost 1,7 miljard per jaar; het toptarief eerder verlagen kost meer.
- **Woningbezitters.** Huishoudens met een hypotheek blijven er ook na de belastingverlaging op achteruitgaan, omdat de aftrek blijvend verdwijnt. Zie het [dossier Wonen](wonen.md).

## Klaar als

- Het CPB of een onafhankelijk econoom het beeld heeft doorgerekend over alle huishoudens.
- Zorg, energie en uitkeringen erin zitten.
- Punt 1 verwijst naar de uitkomst.

---

[← Dossiers](README.md)
