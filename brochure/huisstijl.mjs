// Gedeelde huisstijl voor de pdf's: lettertypes, kleuren, groene en witte pagina's en het renderen.
import { chromium } from 'playwright';
import { marked } from 'marked';
import { PDFDocument } from 'pdf-lib';
import { writeFileSync, unlinkSync } from 'fs';
import path from 'path';

export const site = 'https://glu-nl.github.io/programma';

// Regel in het colofon van elke pdf (zie /over/#ai).
export const aiRegel = 'Geschreven met hulp van AI. Inhoud en standpunt: de redactie van het Groen Liberaal Platform. Zo werken we: glu-nl.github.io/programma/over/#ai';
// Kleur van kop- en voetregels (--tekst-muted).
export const voetKleur = [0x50 / 255, 0x66 / 255, 0x63 / 255];

// Relatieve links gaan naar de website. Met basis (bijvoorbeeld 'dossiers') worden links
// vanuit die map eerst omgezet naar een pad vanaf de hoofdmap.
export function links(html, basis = '') {
  return html.replace(/href="([^"]+)"/g, (m, href) => {
    if (/^(https?:|mailto:|#)/.test(href)) return m;
    if (basis) href = path.posix.normalize(path.posix.join(basis, href));
    const punt = href.match(/(\d\d-[a-z0-9-]+)\/README\.md/);
    if (punt) return `href="${site}/punten/${punt[1]}/"`;
    const schoon = href.replace(/^(\.\.\/)+/, '').replace(/README\.md(?=#|$)/, '').replace(/\.md$/, '.html');
    return `href="${site}/${schoon}"`;
  });
}

// Markdown zonder de navigatieregel onderaan.
export const md = (tekst, basis = '') => links(marked.parse(tekst.replace(/\n---\n[\s\S]*$/, '\n')), basis);

export const fonts = `
@font-face{font-family:'Inter';font-weight:400;src:url(../assets/fonts/inter-latin-400-normal.woff2)}
@font-face{font-family:'Inter';font-weight:400;font-style:italic;src:url(../assets/fonts/inter-latin-400-italic.woff2)}
@font-face{font-family:'Inter';font-weight:500;src:url(../assets/fonts/inter-latin-500-normal.woff2)}
@font-face{font-family:'Inter';font-weight:600;src:url(../assets/fonts/inter-latin-600-normal.woff2)}
@font-face{font-family:'Inter';font-weight:700;src:url(../assets/fonts/inter-latin-700-normal.woff2)}
@font-face{font-family:'Bricolage Grotesque';font-weight:700;src:url(../assets/fonts/bricolage-grotesque-latin-700-normal.woff2)}
@font-face{font-family:'Bricolage Grotesque';font-weight:800;src:url(../assets/fonts/bricolage-grotesque-latin-800-normal.woff2)}
:root{--zeegroen:#0E6F6B;--zeegroen-diep:#0A3A39;--inkt:#091F1E;--tekst:#2E4644;--tekst-muted:#506663;--tint:#DDEFEC;--tint-2:#EFF6F5;--lijn:#D3E5E2;--ring:#7FC4BB;--op-donker:#DDEFEC}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{margin:0;padding:0}
body{font-family:Inter,system-ui,sans-serif;color:var(--inkt);font-size:10.5pt;line-height:1.5}
h1,h2,h3{font-family:'Bricolage Grotesque',Inter,sans-serif;font-weight:800;letter-spacing:-.015em;text-wrap:balance}
a{color:var(--zeegroen);text-decoration:none}
p,li{text-wrap:pretty}
.logo{display:flex;align-items:center;gap:12px;font-family:'Bricolage Grotesque',Inter,sans-serif;font-weight:800;font-size:20px}`;

export const logo = `<div class="logo"><svg width="46" height="30" viewBox="0 0 40 26" aria-hidden="true"><circle cx="13" cy="13" r="10" fill="none" stroke="#7FC4BB" stroke-width="3.5"/><circle cx="26" cy="13" r="10" fill="none" stroke="#FFFFFF" stroke-width="3.5"/></svg>Groen Liberaal Platform</div>`;

// Groene pagina's: omslag, thema's en achterkant. Eén A4 tot de rand.
export const groenCss = `${fonts}
@page{size:A4;margin:0}
.p{width:210mm;height:297mm;overflow:hidden;position:relative;color:#fff;display:flex;flex-direction:column;padding:64px;
  background:var(--zeegroen-diep)}
.ring{display:none}
.eyebrow{font-family:Inter,sans-serif;font-weight:700;font-size:16px;letter-spacing:.08em;text-transform:uppercase;color:var(--ring)}
.streep{height:3px;width:120px;background:var(--ring)}
.klein{font-size:12px;opacity:.85}
h1{margin:0}
.omslag h1{font-size:96px;line-height:.95;letter-spacing:-.035em}
.motto{font-family:'Bricolage Grotesque',Inter,sans-serif;font-weight:700;font-size:34px}
.groot{font-family:'Bricolage Grotesque',Inter,sans-serif;font-weight:800;font-size:40px;line-height:1.1;margin:0}
.url{font-family:'Bricolage Grotesque',Inter,sans-serif;font-weight:800;font-size:26px;color:var(--ring)}`;
export const groen = (binnen, klasse = '') => `<!doctype html><html lang="nl"><head><meta charset="utf-8"><style>${groenCss}</style></head>
<body><div class="p ${klasse}"><div class="ring"></div>${logo}${binnen}</div></body></html>`;

// Witte pagina's: inleiding, inhoud, punten, voorbeelden en bronnen.
export const witCss = `${fonts}
@page{size:A4;margin:20mm 20mm 22mm}
.eyebrow{font-family:Inter,sans-serif;font-weight:700;font-size:8.5pt;letter-spacing:.08em;text-transform:uppercase;color:var(--zeegroen);margin:0 0 4px}
.pagina-kop{font-size:28pt;color:var(--zeegroen-diep);margin:0 0 14px;line-height:1.1}
h2{font-size:15pt;color:var(--zeegroen-diep);margin:20px 0 8px;break-after:avoid;break-inside:avoid}
p,li{orphans:3;widows:3}
.tussenkop{break-after:avoid;break-inside:avoid}
h3,h4{font-size:12pt;color:var(--zeegroen-diep);margin:14px 0 6px;break-after:avoid;break-inside:avoid}
ul,ol{padding-left:20px;margin:8px 0}
li{margin:3px 0}
li::marker{color:var(--zeegroen)}
blockquote{margin:12px 0;padding:10px 14px;background:var(--tint-2);border-left:4px solid var(--zeegroen);border-radius:4px}
blockquote p{margin:0}
table{width:100%;border-collapse:collapse;font-size:8.5pt;line-height:1.35;margin:10px 0}
th{background:var(--tint);color:var(--zeegroen-diep);text-align:left;font-weight:700}
th,td{padding:5px 7px;border-bottom:1px solid var(--lijn);vertical-align:top;overflow-wrap:break-word}
tr{break-inside:avoid}
tbody tr:nth-child(even) td{background:var(--tint-2)}
code{font-size:9pt;background:var(--tint-2);padding:1px 4px;border-radius:3px}
pre{display:none}
.lead{font-size:14pt;line-height:1.45;color:var(--zeegroen-diep)}
.inhoud{columns:2;column-gap:28px}
.inhoud h3{margin:12px 0 4px;font-size:12pt;break-after:avoid}
.inhoud ol{list-style:none;margin:0;padding:0;font-size:9.5pt}
.inhoud li{display:flex;gap:6px;margin:0 0 5px;break-inside:avoid}
.inhoud .n{flex:none;width:22px;text-align:right;font-weight:600;color:var(--zeegroen)}
.inhoud .t{flex:1;line-height:1.3}
.inhoud .t small{display:block;color:var(--tekst-muted);font-size:7.5pt}
.inhoud .pg{flex:none;color:var(--tekst-muted);font-variant-numeric:tabular-nums}
.punt>.eyebrow{font-size:8.5pt;margin-bottom:6px;break-after:avoid}
.punt+.punt{break-before:page}
.punt-kop{break-after:avoid;break-inside:avoid;display:flex;gap:14px;align-items:flex-start;padding-bottom:12px;border-bottom:3px solid var(--zeegroen);margin-bottom:6px}
.nr{flex:none;width:44px;height:44px;border-radius:14px;background:var(--zeegroen);color:#fff;font-family:'Bricolage Grotesque',Inter,sans-serif;font-weight:800;font-size:18pt;display:flex;align-items:center;justify-content:center}
.punt-kop h1{margin:0;font-size:22pt;line-height:1.1;color:var(--zeegroen-diep)}
.punt-kop .zin{margin:6px 0 0;font-size:11.5pt;color:var(--tekst);font-style:italic}
.kort{background:var(--tint-2);border:1px solid var(--lijn);border-radius:12px;padding:4px 16px 10px;margin:14px 0}
.kort h2{margin-top:10px}
.kort ul{list-style:none;padding-left:0}
.kort li{padding-left:24px;position:relative}
.kort li::before{content:"✓";position:absolute;left:2px;color:var(--zeegroen);font-weight:700}
.kritiek{background:#FFFFFF;border:1px solid var(--lijn);border-left:4px solid var(--tekst-muted);border-radius:6px;padding:4px 16px 10px;margin:18px 0 0}
.kritiek h2{color:var(--tekst);margin-top:10px}`;
// Een alinea die alleen uit vet bestaat, is een tussenkop: die mag niet los onderaan een pagina staan.
// Hetzelfde geldt voor een zin met een dubbele punt vlak voor een tabel of lijst.
const koppen = (html) => html
  .replace(/<p>(<strong>(?:(?!<\/strong>).)*<\/strong>)<\/p>/g, '<p class="tussenkop">$1</p>')
  .replace(/<p>((?:(?!<\/p>).)*:)<\/p>(\s*<(?:table|ul|ol))/gs, '<p class="tussenkop">$1</p>$2');
export const wit = (binnen) => `<!doctype html><html lang="nl"><head><meta charset="utf-8"><style>${witCss}</style></head><body>${koppen(binnen)}</body></html>`;

// Rendert losse html-pagina's naar pdf. De lettertypen staan in ../assets/fonts.
export async function maakRender(dir) {
  const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ['--allow-file-access-from-files'] });
  const tijdelijk = path.join(dir, '.render.html');
  async function render(html, outline = false) {
    writeFileSync(tijdelijk, html);
    const page = await browser.newPage();
    await page.goto('file://' + tijdelijk, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const pdf = await page.pdf({ format: 'A4', printBackground: true, preferCSSPageSize: true, outline, tagged: outline });
    await page.close();
    return PDFDocument.load(pdf);
  }
  async function sluit() { await browser.close(); unlinkSync(tijdelijk); }
  return { render, sluit };
}
