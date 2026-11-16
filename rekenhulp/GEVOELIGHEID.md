# Gevoeligheid

Hoe veranderen de kosten van het stelsel als de belangrijkste parameters schuiven? Statisch, met het [landelijke model](README.md#wat-kost-het-voor-heel-nederland), na acht jaar en zonder overgangsgarantie.

```
python3 rekenhulp/gevoeligheid.py
```

**Basis:** het stelsel kost +7,7 miljard per jaar (plus is wat huishoudens erop vooruitgaan). Daarbovenop komt de ondernemerskorting voor zzp'ers, ongeveer 0,5 miljard, buiten het model; samen 8,2 miljard.

| Parameter | Nu in het model | Variatie | Effect op de kosten (miljard per jaar) |
| --- | --- | --- | --- |
| Algemene korting | 3.770 | −250 euro per volwassene | −2,91 |
| Algemene korting | 3.770 | +250 euro per volwassene | +2,99 |
| Werkkorting, percentage | 30% | −5 procentpunt | −0,55 |
| Werkkorting, percentage | 30% | +5 procentpunt | +0,31 |
| Werkkorting, maximum | 5.400 | −500 euro | −4,26 |
| Werkkorting, maximum | 5.400 | +500 euro | +4,23 |
| Werkkorting, afbouw vanaf | 45.000 | −5.000 euro | −1,50 |
| Werkkorting, afbouw vanaf | 45.000 | +5.000 euro | +1,37 |
| Ouderkorting | 2.500 | −500 euro | −0,63 |
| Ouderkorting | 2.500 | +500 euro | +0,63 |
| Kindbedrag | 2.250 | −250 euro per kind | −0,52 |
| Kindbedrag | 2.250 | +250 euro per kind | +0,57 |
| Mkb-winstvrijstelling, grens | 50.000 | −10.000 euro winst | +0,00 |
| Mkb-winstvrijstelling, grens | 50.000 | +10.000 euro winst | +0,00 |

Het landelijke model kent geen zzp'ers; de grens van de mkb-winstvrijstelling verandert de kosten daarin dus niet. Gedragseffecten zitten er niet in.

**Wat dit laat zien.** Het maximum van de werkkorting weegt het zwaarst: 500 euro meer kost ruim 4 miljard. Een afbouw die 5.000 euro later begint, kost ongeveer 1,4 miljard. Een hogere algemene korting is ook duur, omdat iedereen hem krijgt. Een hogere ouderkorting of een hoger kindbedrag is gerichter en kost per 500 of 250 euro ongeveer 0,5 tot 0,6 miljard.
