# Dossier: Koopkracht

> Wat houdt een huishouden over, met huur, hypotheek en btw erbij? Werkversie.

## Wat er nu staat

De tabel in [punt 1](../punten/01-belasting/README.md) laat alleen belasting, kortingen, toeslagen en kindregelingen zien. De hypotheekrenteaftrek en de btw zitten er niet in. Daardoor is het geen volledig beeld.

## Werkversie

Na acht jaar, zonder overgangsgarantie, per jaar. Gemaakt met de [rekenhulp](../rekenhulp/README.md): `python3 rekenhulp.py --koopkracht`.

| Huishouden | Besteedbaar nu | Nieuw stelsel | Hypotheekrenteaftrek | Btw horeca | Samen | Samen in % |
| --- | --- | --- | --- | --- | --- | --- |
| Alleenstaand, huurt, huurtoeslag | 27.210 | +580 | 0 | −30 | +550 | +2,0% |
| Alleenstaand, huurt | 33.850 | +1.000 | 0 | −90 | +910 | +2,7% |
| Alleenstaand, koopt (hypotheek 250.000) | 45.550 | +790 | −980 | −130 | −330 | −0,7% |
| Gezin, huurt, twee werkenden, kinderen 6 en 9 | 51.190 | +2.830 | 0 | −80 | +2.750 | +5,4% |
| Gezin, koopt (hypotheek 360.000), kinderen 6 en 9 | 79.160 | +3.360 | −1.400 | −180 | +1.790 | +2,3% |
| Gezin, koopt (hypotheek 770.000), kinderen 4 en 7 | 132.190 | −600 | −2.510 | −330 | −3.440 | −2,7% |
| Eenverdiener, koopt (hypotheek 250.000), kinderen 3 en 7 | 54.880 | +1.750 | −970 | −100 | +680 | +1,3% |
| Alleenstaande ouder, huurt, kind 5 | 40.140 | +1.190 | 0 | −40 | +1.150 | +2,9% |
| Zzp'er, huurt | 39.960 | +1.220 | 0 | −100 | +1.120 | +2,8% |
| AOW met pensioen, huis afbetaald | 34.180 | +40 | 0 | −90 | −50 | −0,1% |

Aannames: in prijzen van 2026; de hypotheek is in 2026 afgesloten en wordt in dertig jaar afgelost, zodat de rente in 2035 lager is ([rekenhulp](../rekenhulp/README.md#hypotheek-in-de-tijd)); huur en zorgpremie gelijk aan nu, huurtoeslag blijft als woonbudget, uitgaven aan horeca en logies tussen 300 en 3.000 euro per jaar.

**Wat dit laat zien**

- Werkende gezinnen die huren, gaan er het meest op vooruit.
- Wie een hypotheek heeft, levert de aftrek in: na acht jaar ongeveer 1.000 tot 1.400 euro per jaar, bij een hypotheek van 770.000 euro 2.500. Het nieuwe stelsel vangt dat bij een gewone hypotheek op: het gezin met twee werkenden en de eenverdiener komen hoger uit, de alleenstaande ruim 300 euro lager.
- Zzp'ers met een gewone winst en alleenstaanden die huren, gaan erop vooruit. Gepensioneerden blijven ongeveer gelijk.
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
- **Woningbezitters.** Wie aflost, heeft elk jaar minder rente om af te trekken. Daardoor komt een gezin met een gewone hypotheek ook zonder aftrek op een plus uit; alleenstaande kopers en grote hypotheken leveren in ([rekenhulp](../rekenhulp/README.md#hypotheek-in-de-tijd)). Kloppen de aannames over aflossing, inflatie en WOZ-waarde? Zie het [dossier Wonen](wonen.md).

## Klaar als

- Het CPB of een onafhankelijk econoom het beeld heeft doorgerekend over alle huishoudens.
- Zorg, energie en uitkeringen erin zitten.
- Punt 1 verwijst naar de uitkomst.

---

[← Dossiers](README.md)
