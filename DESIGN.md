# Huisstijl: zeegroen

De waarden staan in [assets/tokens.css](assets/tokens.css). Site, voorpagina, brochure en pdf's gebruiken dezelfde tokens. Nieuwe kleuren of lettertypen alleen na akkoord van de redactie. Het goedgekeurde ontwerp van de voorpagina staat in [design/landingspagina-referentie.html](design/landingspagina-referentie.html).

## Kleur

Eén merkgroen. Zeegroen voor vlakken en knoppen, diep zeegroen alleen voor tekst en de voettekst. Geen goud, geen blauw en geen verlopen als achtergrond.

| Token | Waarde | Gebruik |
| --- | --- | --- |
| `--zeegroen` | #0E6F6B | Merkkleur: vlakken, knoppen, accenten, vinkjes |
| `--zeegroen-diep` | #0A3A39 | Koppen, nadruktekst, voettekst |
| `--inkt` | #091F1E | Donkerste tekst |
| `--tekst` | #2E4644 | Lopende tekst |
| `--tekst-zacht` | #455B59 | Secundaire tekst |
| `--tekst-muted` | #506663 | Kleine toelichtingen |
| `--tint` | #DDEFEC | Lichte vlakken, secundaire knoppen |
| `--tint-2` | #EFF6F5 | Zeer lichte vlakken |
| `--achtergrond` | #F4F9F8 | Paginagrond |
| `--lijn` | #D3E5E2 | Randen en scheidingslijnen |
| `--lijn-sterk` | #C1D8D4 | Randen van keuzeknoppen |
| `--wit` | #FFFFFF | Kaarten |

Op een donkere achtergrond: tekst wit, secundair #DDEFEC of #BFDDD8, accentring van het logo #7FC4BB. Een negatief bedrag (alleen in de rekenhulp): tekst #8A3D06 op #FDF1E4, rand #F1D6B8.

Contrast, nagerekend met de WCAG-formule: zeegroen op wit 6,0:1, op de paginagrond 5,6:1, op tint 5,0:1; wit op zeegroen 6,0:1; #BFDDD8 op diep zeegroen 8,7:1; kleine tekst #506663 op wit 6,1:1. Alles boven 4,5:1.

## Letters

Beide onder de SIL Open Font License, zelf gehost in [assets/fonts](assets/fonts) met de licentiebestanden. Geen Google Fonts: dat stuurt IP-adressen naar Google en werkt niet offline bij het bouwen van de pdf.

| Rol | Letter | Gewicht |
| --- | --- | --- |
| Koppen | Bricolage Grotesque | 700, 800 |
| Tekst | Inter | 400, 500, 600, 700 |

| Element | Maat |
| --- | --- |
| h1 | clamp(3rem, 7vw, 5.6rem); regelafstand .95; letterafstand −0,035em; 800 |
| h2 | clamp(2.2rem, 4.5vw, 3.4rem); regelafstand 1.02; letterafstand −0,03em; 800 |
| Kaarttitel | 26 tot 34px; 800; letterafstand −0,02em |
| Lopende tekst | 17 tot 19px; regelafstand 1.55 tot 1.6 |
| Eyebrow | 13px; 700; hoofdletters; letterafstand .08em; zeegroen |

Koppen en titels zonder punt aan het eind. Uitzonderingen: de slogan "Groen. Vrij. Eerlijk." en de titel "Nederland weer op koers.".

## Vorm en ruimte

- Container maximaal 1200px, 24px zijmarge (16px op een telefoon); secties 88px boven en onder.
- Hoeken: kaarten 24px, panelen 28px, stappen 20px, icoonblokjes 14px, knoppen en keuzepillen rond.
- Ruimte tussen kaarten 16px. Knoppen en alles wat klikbaar is, minimaal 44px hoog.
- Schaduw in rust en bij hover staan in de tokens. De beweging bij hover alleen als iemand geen voorkeur voor minder beweging heeft.

## Logo

Twee overlappende ringen. Op licht: diep zeegroen en zeegroen ([logo.svg](assets/logo.svg)). Op donker: #7FC4BB en wit ([logo-donker.svg](assets/logo-donker.svg)). Woordmerk "Groen Liberaal Platform" in Bricolage Grotesque 800. De naam altijd zonder streepje.

## Toegankelijkheid

Echte knoppen en links, `aria-pressed` op keuzeknoppen, `aria-live` op uitkomsten, een zichtbare focusrand in zeegroen, en alles werkt op 360px breed. Alleen de rekenhulp gebruikt een script: de korte op de voorpagina en de pagina met vrije invoer (`reken/`). Die pagina rekent alles in de browser uit en verstuurt niets. De rest van de site werkt zonder JavaScript.

## Brochure en pdf's

Omslag effen diep zeegroen, logo en naam linksboven, de titel "Nederland weer op koers.", de slogan eronder en onderaan de conceptregel. Een dunne lijn in #7FC4BB mag als accent. Binnenpagina's wit, koppen in diep zeegroen, tabelkoppen op tint, "In het kort" als kaart op tint-2 met een lijn, zonder schaduw. Kop- en voetregel in de kleur van kleine toelichtingen.

## Redactie

- Elk stuk heeft een auteur en een datum. Wijzigingen na publicatie staan onderaan: "Bijgewerkt op ...: ...".
- Een opinie is herkenbaar als opinie; een analyse en een achtergrond blijven feitelijk.
- Komma's en stijl volgens Onze Taal: geen komma voor het laatste "en" in een opsomming, wel voor "maar", "want" en "terwijl".
- Geen publicatie zonder bronnen en geen cijfer zonder datum.
