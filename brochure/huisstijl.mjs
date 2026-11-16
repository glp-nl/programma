// Gedeelde huisstijl voor de pdf's: lettertypes, kleuren, groene en witte pagina's en het renderen.
import { chromium } from 'playwright';
import { marked } from 'marked';
import { PDFDocument } from 'pdf-lib';
import { writeFileSync, unlinkSync } from 'fs';
import path from 'path';

export const site = 'https://glu-nl.github.io/programma';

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
@font-face{font-family:'Inter';font-weight:400;src:url(node_modules/@fontsource/inter/files/inter-latin-400-normal.woff2)}
@font-face{font-family:'Inter';font-weight:400;font-style:italic;src:url(node_modules/@fontsource/inter/files/inter-latin-400-italic.woff2)}
@font-face{font-family:'Inter';font-weight:600;src:url(node_modules/@fontsource/inter/files/inter-latin-600-normal.woff2)}
@font-face{font-family:'Inter';font-weight:700;src:url(node_modules/@fontsource/inter/files/inter-latin-700-normal.woff2)}
@font-face{font-family:'Space Grotesk';font-weight:500;src:url(node_modules/@fontsource/space-grotesk/files/space-grotesk-latin-500-normal.woff2)}
@font-face{font-family:'Space Grotesk';font-weight:700;src:url(node_modules/@fontsource/space-grotesk/files/space-grotesk-latin-700-normal.woff2)}
:root{--groen:#0E5A3C;--groen-donker:#093D29;--groen-diep:#062A1C;--groen-licht:#E6F2EC;--groen-zacht:#F3F8F5;--goud:#F2B33D;--inkt:#13201A;--grijs:#4A5752;--lijn:#D6E2DB}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{margin:0;padding:0}
body{font-family:Inter,system-ui,sans-serif;color:var(--inkt);font-size:10.5pt;line-height:1.5}
h1,h2,h3{font-family:'Space Grotesk',sans-serif;letter-spacing:-.01em;text-wrap:balance}
a{color:var(--groen);text-decoration:none}
p,li{text-wrap:pretty}
.logo{display:flex;align-items:center;gap:12px;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:20px}`;

export const logo = `<div class="logo"><svg width="46" height="30" viewBox="0 0 44 30" aria-hidden="true"><circle cx="15" cy="15" r="12" fill="none" stroke="#F2B33D" stroke-width="4"/><circle cx="29" cy="15" r="12" fill="none" stroke="#FFFFFF" stroke-width="4"/></svg>Groen Liberaal Platform</div>`;

// Groene pagina's: omslag, thema's en achterkant. Eén A4 tot de rand.
export const groenCss = `${fonts}
@page{size:A4;margin:0}
.p{width:210mm;height:297mm;overflow:hidden;position:relative;color:#fff;display:flex;flex-direction:column;padding:64px;
  background:radial-gradient(circle at 85% 8%,rgba(242,179,61,.2),transparent 40%),linear-gradient(135deg,var(--groen) 0%,var(--groen-donker) 55%,var(--groen-diep) 100%)}
.ring{position:absolute;right:-140px;bottom:-180px;width:520px;height:520px;border-radius:50%;border:70px solid rgba(255,255,255,.05)}
.eyebrow{font-family:'Space Grotesk',sans-serif;font-weight:500;font-size:20px;letter-spacing:3px;text-transform:uppercase;color:var(--goud)}
.streep{height:4px;width:120px;background:var(--goud)}
.klein{font-size:12px;opacity:.85}
h1{margin:0}
.omslag h1{font-size:96px;line-height:.95;letter-spacing:-2px}
.motto{font-family:'Space Grotesk',sans-serif;font-weight:500;font-size:32px}
.groot{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:40px;line-height:1.1;margin:0}
.url{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:26px;color:var(--goud)}`;
export const groen = (binnen, klasse = '') => `<!doctype html><html lang="nl"><head><meta charset="utf-8"><style>${groenCss}</style></head>
<body><div class="p ${klasse}"><div class="ring"></div>${logo}${binnen}</div></body></html>`;

// Witte pagina's: inleiding, inhoud, punten, voorbeelden en bronnen.
export const witCss = `${fonts}
@page{size:A4;margin:20mm 20mm 22mm}
.eyebrow{font-family:'Space Grotesk',sans-serif;font-weight:500;font-size:9.5pt;letter-spacing:2px;text-transform:uppercase;color:var(--grijs);margin:0 0 4px}
.pagina-kop{font-size:28pt;color:var(--groen);margin:0 0 14px;line-height:1.1}
h2{font-size:15pt;color:var(--groen);margin:20px 0 8px;break-after:avoid}
h3{font-size:12pt;color:var(--groen);margin:14px 0 6px;break-after:avoid}
ul,ol{padding-left:20px;margin:8px 0}
li{margin:3px 0}
li::marker{color:var(--groen)}
blockquote{margin:12px 0;padding:10px 14px;background:var(--groen-zacht);border-left:4px solid var(--goud);border-radius:4px}
blockquote p{margin:0}
table{width:100%;border-collapse:collapse;font-size:8.5pt;line-height:1.35;margin:10px 0}
th{background:var(--groen);color:#fff;text-align:left;font-weight:600}
th,td{padding:5px 7px;border-bottom:1px solid var(--lijn);vertical-align:top;overflow-wrap:break-word}
tr{break-inside:avoid}
tbody tr:nth-child(even) td{background:var(--groen-zacht)}
code{font-size:9pt;background:var(--groen-zacht);padding:1px 4px;border-radius:3px}
pre{display:none}
.lead{font-size:14pt;line-height:1.45;color:var(--groen-donker)}
.inhoud{columns:2;column-gap:28px}
.inhoud h3{margin:12px 0 4px;font-size:12pt;break-after:avoid}
.inhoud ol{list-style:none;margin:0;padding:0;font-size:9.5pt}
.inhoud li{display:flex;gap:6px;margin:0 0 5px;break-inside:avoid}
.inhoud .n{flex:none;width:22px;text-align:right;font-weight:600;color:var(--groen)}
.inhoud .t{flex:1;line-height:1.3}
.inhoud .t small{display:block;color:var(--grijs);font-size:7.5pt}
.inhoud .pg{flex:none;color:var(--grijs);font-variant-numeric:tabular-nums}
.punt>.eyebrow{font-size:8.5pt;margin-bottom:6px;break-after:avoid}
.punt+.punt{break-before:page}
.punt-kop{break-after:avoid;break-inside:avoid;display:flex;gap:14px;align-items:flex-start;padding-bottom:12px;border-bottom:3px solid var(--goud);margin-bottom:6px}
.nr{flex:none;width:44px;height:44px;border-radius:50%;background:var(--groen);color:#fff;font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:18pt;display:flex;align-items:center;justify-content:center}
.punt-kop h1{margin:0;font-size:22pt;line-height:1.1;color:var(--groen)}
.punt-kop .zin{margin:6px 0 0;font-size:11.5pt;color:var(--grijs);font-style:italic}
.kort{background:var(--groen-licht);border-radius:8px;padding:4px 16px 10px;margin:14px 0}
.kort h2{margin-top:10px}
.kort ul{list-style:none;padding-left:0}
.kort li{padding-left:24px;position:relative}
.kort li::before{content:"✓";position:absolute;left:2px;color:var(--groen);font-weight:700}
.kritiek{background:#F1F3F2;border-left:4px solid var(--grijs);border-radius:6px;padding:4px 16px 10px;margin:18px 0 0}
.kritiek h2{color:var(--grijs);margin-top:10px}`;
export const wit = (binnen) => `<!doctype html><html lang="nl"><head><meta charset="utf-8"><style>${witCss}</style></head><body>${binnen}</body></html>`;

// Rendert losse html-pagina's naar pdf. Fonts staan in node_modules naast deze map.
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
