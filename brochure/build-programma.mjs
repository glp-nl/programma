// Maakt assets/GLU-programma-volledig.pdf: het hele programma in de huisstijl.
// Bron: README.md, _data/punten.yml, punten/*, voor-jou/ en achtergrond/bronnen.md.
// Eenmalig: npm install. Chromium: npx playwright install chromium, of CHROME=/pad/naar/chrome.
//
// Elk onderdeel (omslag, inleiding, thema, punt, ...) wordt apart gerenderd en daarna
// samengevoegd. Zo kunnen de groene pagina's tot de rand lopen en krijgt de inhoud
// echte paginanummers.
import { chromium } from 'playwright';
import { marked } from 'marked';
import yaml from 'js-yaml';
import { PDFDocument, PDFName, StandardFonts, rgb } from 'pdf-lib';
import { readFileSync, writeFileSync, unlinkSync } from 'fs';
import { fileURLToPath } from 'url';
import path from 'path';

const dir = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(dir, '..');
const site = 'https://glu-nl.github.io/programma';
const out = path.join(root, 'assets', 'GLU-programma-volledig.pdf');
const lees = (p) => readFileSync(path.join(root, p), 'utf8');
const datum = new Date().toLocaleDateString('nl-NL', { month: 'long', year: 'numeric' });

// Relatieve links gaan naar de website.
function links(html) {
  return html.replace(/href="([^"]+)"/g, (m, href) => {
    if (/^(https?:|mailto:|#)/.test(href)) return m;
    const punt = href.match(/(\d\d-[a-z0-9-]+)\/README\.md/);
    if (punt) return `href="${site}/punten/${punt[1]}/"`;
    const schoon = href.replace(/^(\.\.\/)+/, '').replace(/README\.md$/, '').replace(/\.md$/, '.html');
    return `href="${site}/${schoon}"`;
  });
}

// Markdown zonder de navigatieregel onderaan.
const md = (tekst) => links(marked.parse(tekst.replace(/\n---\n[\s\S]*$/, '\n')));

// "In het kort" wordt een kaart, "Kritiek en tegenargumenten" een grijs blok.
function blokken(html) {
  return html.split(/(?=<h2)/).map((d) => {
    if (/^<h2[^>]*>In het kort/.test(d)) return `<div class="kort">${d}</div>`;
    if (/^<h2[^>]*>Kritiek/.test(d)) return `<div class="kritiek">${d}</div>`;
    return d;
  }).join('');
}

function punt(map) {
  const tekst = lees(`punten/${map}/README.md`);
  const [, nr, titel] = tekst.match(/^# (\d+)\. (.+)$/m);
  const romp = tekst.replace(/^# .+\n/, '');
  const zin = romp.match(/^> (.+)$/m)?.[1] ?? '';
  const rest = romp.replace(/^> .+\n/m, '');
  return `<div class="punt"><div class="punt-kop"><span class="nr">${nr}</span><div><h1>${titel}</h1><p class="zin">${marked.parseInline(zin)}</p></div></div>
${blokken(md(rest))}</div>`;
}

const data = yaml.load(lees('_data/punten.yml'));
const aantal = data.thema.reduce((n, t) => n + t.punten.length, 0);
const readme = lees('README.md');
const sectie = (kop) => readme.split(/\n(?=## )/).find((s) => s.startsWith(`## ${kop}`)) ?? '';
const intro = readme.match(/# Nederland weer op koers\n\n([\s\S]*?)\n## /)[1]
  .split('\n\n').filter((p) => !/pull request|opent gewoon de map/.test(p)).join('\n\n');

const fonts = `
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

const logo = `<div class="logo"><svg width="46" height="30" viewBox="0 0 44 30" aria-hidden="true"><circle cx="15" cy="15" r="12" fill="none" stroke="#F2B33D" stroke-width="4"/><circle cx="29" cy="15" r="12" fill="none" stroke="#FFFFFF" stroke-width="4"/></svg>Groen-Liberale Unie</div>`;

// Groene pagina's: omslag, thema's en achterkant. Eén A4 tot de rand.
const groenCss = `${fonts}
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
.url{font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:26px;color:var(--goud)}
.thema h1{font-size:60px;line-height:1;margin:14px 0 18px}
.thema-zin{font-size:20px;line-height:1.4;max-width:560px;margin:0 0 32px;color:#DDEBE3}
.thema ul{list-style:none;margin:0;padding:18px 0 0;border-top:3px solid var(--goud);max-width:580px}
.thema li{margin:0 0 12px;font-size:15px;line-height:1.45}
.thema li b{color:var(--goud);font-weight:600}`;
const groen = (binnen, klasse = '') => `<!doctype html><html lang="nl"><head><meta charset="utf-8"><style>${groenCss}</style></head>
<body><div class="p ${klasse}"><div class="ring"></div>${logo}${binnen}</div></body></html>`;

// Witte pagina's: inleiding, inhoud, punten, voorbeelden en bronnen.
const witCss = `${fonts}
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
th,td{padding:5px 7px;border-bottom:1px solid var(--lijn);vertical-align:top;overflow-wrap:anywhere}
tr{break-inside:avoid}
tbody tr:nth-child(even) td{background:var(--groen-zacht)}
code{font-size:9pt;background:var(--groen-zacht);padding:1px 4px;border-radius:3px}
pre{display:none}
.lead{font-size:14pt;line-height:1.45;color:var(--groen-donker)}
.inhoud{columns:2;column-gap:28px}
.inh-thema{break-inside:avoid;margin-bottom:14px}
.inh-thema h3{margin:0 0 4px;font-size:12.5pt}
.inh-thema ol{list-style:none;margin:0;padding:0;font-size:9.5pt}
.inh-thema li{display:flex;gap:6px;margin:2px 0}
.inh-thema .n{flex:none;width:20px;text-align:right;font-weight:600;color:var(--groen)}
.inh-thema .t{flex:1}
.inh-thema .pg{flex:none;color:var(--grijs);font-variant-numeric:tabular-nums}
.punt+.punt{margin-top:34px}
.punt-kop{break-after:avoid;display:flex;gap:14px;align-items:flex-start;padding-bottom:12px;border-bottom:3px solid var(--goud);margin-bottom:6px}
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
const wit = (binnen) => `<!doctype html><html lang="nl"><head><meta charset="utf-8"><style>${witCss}</style></head><body>${binnen}</body></html>`;

// Onderdelen in volgorde. Groene pagina's krijgen geen paginanummer.
const delen = [];
delen.push({ id: 'omslag', groen: true, html: groen(`
  <div style="margin-top:190px;display:flex;flex-direction:column;gap:26px">
    <div class="eyebrow">Het volledige programma</div>
    <h1>Nederland weer op koers.</h1>
    <div class="motto">Groen. Liberaal. Eerlijk.</div>
  </div>
  <div style="margin-top:auto;display:flex;flex-direction:column;gap:16px">
    <div class="streep"></div>
    <p style="margin:0;font-size:18px;line-height:1.5;max-width:560px">${aantal} punten in ${data.thema.length} thema's. Per punt de hoofdlijn, de uitwerking en de sterkste tegenargumenten.</p>
    <div class="klein">Concept, ${datum} · denktank, geen partij · naam is een werktitel · bedragen indicatief, niet doorgerekend door het CPB</div>
  </div>`, 'omslag') });
delen.push({ id: 'intro', html: wit(`
  <p class="eyebrow">Groen-liberale denktank</p>
  <h1 class="pagina-kop">Nederland weer op koers</h1>
  ${links(marked.parse(intro)).replace('<p>', '<p class="lead">')}
  ${links(marked.parse(sectie('Zo pakken we het aan')))}
  ${links(marked.parse(sectie('Eerlijk over de rekening')))}`) });
delen.push({ id: 'inhoud', html: null });
data.thema.forEach((t, i) => {
  delen.push({ id: `thema-${t.id}`, groen: true, html: groen(`
    <div style="margin-top:180px">
      <div class="eyebrow">Thema ${i + 1} van ${data.thema.length}</div>
      <h1>${t.titel}</h1>
      <p class="thema-zin">${t.zin}</p>
      <ul>${t.punten.map((p) => `<li><b>${p.nr}. ${p.titel}.</b> ${p.zin}</li>`).join('')}</ul>
    </div>`, 'thema') });
  delen.push({ id: `punten-${t.id}`, punten: t.punten.map((p) => p.nr), html: wit(t.punten.map((p) => punt(p.map)).join('\n')) });
});
delen.push({ id: 'voor-jou', html: wit(`<p class="eyebrow">Zes voorbeelden</p><h1 class="pagina-kop">Wat betekent dit voor jou?</h1>
  ${md(lees('voor-jou/README.md').replace(/^# .+\n/, ''))}`) });
delen.push({ id: 'bronnen', html: wit(`<p class="eyebrow">Achtergrond</p><h1 class="pagina-kop">Bronnen</h1>
  ${md(lees('achtergrond/bronnen.md').replace(/^# .+\n/, ''))}`) });
delen.push({ id: 'achter', groen: true, html: groen(`
  <div style="margin-top:auto;display:flex;flex-direction:column;gap:22px;max-width:560px">
    <p class="groot">Lees mee, geef kritiek en schrijf mee.</p>
    <p style="margin:0;font-size:17px;line-height:1.55">Dit programma is open. Iedereen kan voorstellen doen, en partijen mogen er vrij uit putten. De actuele versie, met de rekenhulp en alle bronnen, staat online.</p>
    <div class="url">glu-nl.github.io/programma</div>
    <div class="streep"></div>
    <div class="klein">Tekst onder Creative Commons Naamsvermelding 4.0: vrij te hergebruiken, met bronvermelding.</div>
  </div>`) });

function inhoud(paginas) {
  return wit(`<p class="eyebrow">Inhoud</p><h1 class="pagina-kop">${aantal} punten in ${data.thema.length} thema's</h1>
  <div class="inhoud">${data.thema.map((t) => `<div class="inh-thema"><h3>${t.titel}</h3><ol>${t.punten.map((p) =>
    `<li><span class="n">${p.nr}.</span><span class="t">${p.titel}</span><span class="pg">${paginas[`punt-${p.nr}`] ?? ''}</span></li>`).join('')}</ol></div>`).join('')}
  <div class="inh-thema"><h3>Tot slot</h3><ol>
    <li><span class="n"></span><span class="t">Wat betekent dit voor jou?</span><span class="pg">${paginas['voor-jou'] ?? ''}</span></li>
    <li><span class="n"></span><span class="t">Bronnen</span><span class="pg">${paginas.bronnen ?? ''}</span></li></ol></div>
  </div>`);
}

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

for (const d of delen) {
  if (!d.html) continue;
  d.pdf = await render(d.html, Boolean(d.punten));
  if (d.punten) {
    // Alleen de h1's zijn bladwijzers op het hoogste niveau; h2's hangen eronder.
    const top = [];
    let item = d.pdf.catalog.lookup(PDFName.of('Outlines'))?.lookup(PDFName.of('First'));
    const refs = d.pdf.getPages().map((p) => p.ref.toString());
    while (item) { top.push(refs.indexOf(item.lookup(PDFName.of('Dest')).get(0).toString())); item = item.lookup(PDFName.of('Next')); }
    if (top.length !== d.punten.length) console.warn(`Let op: ${d.id} heeft ${top.length} bladwijzers voor ${d.punten.length} punten.`);
    d.start = Object.fromEntries(d.punten.map((nr, i) => [nr, top[i]]));
  }
}
// De inhoud is één pagina; reken eerst de paginanummers uit, render dan de inhoud.
const nummers = {};
let teller = 0;
for (const d of delen) {
  const n = d.id === 'inhoud' ? 1 : d.pdf.getPageCount();
  if (!d.groen) nummers[d.id] = teller + 1;
  if (d.start) for (const [nr, i] of Object.entries(d.start)) nummers[`punt-${nr}`] = teller + i + 1;
  teller += n;
}
const inh = delen.find((d) => d.id === 'inhoud');
inh.pdf = await render(inhoud(nummers));
await browser.close();
unlinkSync(tijdelijk);
if (inh.pdf.getPageCount() !== 1) console.warn('Let op: de inhoud is langer dan één pagina, de nummers kloppen dan niet.');

const doc = await PDFDocument.create();
doc.setTitle('Groen-Liberale Unie: het volledige programma');
doc.setAuthor('Groen-Liberale Unie');
doc.setCreator('Groen-Liberale Unie');
doc.setProducer('Groen-Liberale Unie');
const font = await doc.embedFont(StandardFonts.Helvetica);
const grijs = rgb(0x4a / 255, 0x57 / 255, 0x52 / 255);
const voet = `Groen-Liberale Unie · Het volledige programma · concept ${datum}`;
let nr = 0;
for (const d of delen) {
  for (const p of await doc.copyPages(d.pdf, d.pdf.getPageIndices())) {
    nr += 1;
    doc.addPage(p);
    if (d.groen) continue;
    const { width } = p.getSize();
    p.drawText(voet, { x: 56.7, y: 28, size: 7.5, font, color: grijs });
    const s = String(nr);
    p.drawText(s, { x: width - 56.7 - font.widthOfTextAtSize(s, 7.5), y: 28, size: 7.5, font, color: grijs });
  }
}
writeFileSync(out, await doc.save());
console.log(`Klaar: ${path.relative(process.cwd(), out)} (${doc.getPageCount()} pagina's)`);
