# Dossier: Koopkracht

> Wat houdt een huishouden over, met huur, hypotheek en btw erbij? Werkversie.

## Wat er nu staat

De tabel in [punt 1](../punten/01-belasting/README.md) laat alleen belasting, kortingen, toeslagen en kindregelingen zien. De hypotheekrenteaftrek en de btw zitten er niet in. Daardoor is het geen volledig beeld.

## Werkversie

Na acht jaar, zonder overgangsgarantie, per jaar. Gemaakt met de [rekenhulp](../rekenhulp/README.md): `python3 rekenhulp.py --koopkracht`.

| Huishouden | Besteedbaar nu | Nieuw stelsel | Hypotheekrenteaftrek | Btw horeca | Samen | Samen in % |
| --- | --- | --- | --- | --- | --- | --- |
| Alleenstaand, huurt, huurtoeslag | 27.210 | −390 | 0 | −30 | −420 | −1,6% |
| Alleenstaand, huurt | 33.850 | +30 | 0 | −90 | −60 | −0,2% |
| Alleenstaand, koopt (hypotheek 250.000) | 45.550 | −30 | −3.060 | −130 | −3.220 | −7,1% |
| Gezin, huurt, twee werkenden, kinderen 6 en 9 | 51.190 | +3.890 | 0 | −80 | +3.810 | +7,4% |
| Gezin, koopt (hypotheek 360.000), kinderen 6 en 9 | 79.160 | +1.850 | −4.380 | −180 | −2.700 | −3,4% |
| Eenverdiener, koopt (hypotheek 250.000), kinderen 3 en 7 | 54.880 | +1.200 | −3.030 | −100 | −1.930 | −3,5% |
| Alleenstaande ouder, huurt, kind 5 | 40.140 | −910 | 0 | −40 | −950 | −2,4% |
| Zzp'er, huurt | 39.960 | −750 | 0 | −100 | −850 | −2,1% |
| AOW met pensioen, huis afbetaald | 34.180 | −1.030 | 0 | −90 | −1.120 | −3,3% |

Aannames: hypotheekrente 4%, huur en zorgpremie gelijk aan nu, huurtoeslag blijft als woonbudget, uitgaven aan horeca en logies tussen 300 en 1.600 euro per jaar.

**Wat dit laat zien**

- Werkende gezinnen die huren, gaan er het meest op vooruit.
- Wie een hypotheek heeft, levert het meest in, door de afbouw van de aftrek. Dat is 3.000 tot 4.400 euro per jaar na acht jaar.
- Alleenstaanden, zzp'ers en gepensioneerden leveren een paar honderd tot ruim 1.000 euro in.
- De btw op horeca kost de meeste huishoudens minder dan 200 euro per jaar.

## Wat er nog niet in zit

- **De lagere belasting daarna.** De opbrengst van de aftrek gaat eerst naar het tekort en pas later terug via lagere tarieven. Hoeveel en wanneer, hangt af van de begroting.
- **Huur en huizenprijzen.** Afbouw van de aftrek remt de huizenprijzen; wat dat doet met de woonlasten, zit niet in het model.
- **Zorg.** Eigen bijdragen naar inkomen voor wijkverpleging, Wmo en dagbesteding ([dossier Zorg](zorg.md)).
- **Energie.** De CO₂-prijs en de korting op de energierekening heffen elkaar gemiddeld op, maar niet per huishouden ([punt 26](../punten/26-energierekening/README.md)).
- **Uitkeringen.** De bijstand is een nettobedrag; hoe die meebeweegt, zit nog niet goed in het model.
- **De marginale druk** staat apart in de [rekenhulp](../rekenhulp/README.md#marginale-druk).

## Klaar als

- Het CPB of een onafhankelijk econoom het beeld heeft doorgerekend over alle huishoudens.
- Zorg, energie en uitkeringen erin zitten.
- Punt 1 verwijst naar de uitkomst.

---

[← Dossiers](README.md)
