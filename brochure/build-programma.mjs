// Maakt assets/GLP-Plan-voor-Nederland-vX.Y.pdf: het hele plan in de huisstijl. Versie en maand komen uit
// _data/versie.yml. Een kopie op de oude naam (GLP-programma-volledig.pdf) houdt oude links werkend.
// Bron: brochure/inleiding.md, README.md, _data/punten.yml, punten/*, voor-jou/ en achtergrond/bronnen.md.
// Eenmalig: npm install. Chromium: npx playwright install chromium, of CHROME=/pad/naar/chrome.
//
// Elk onderdeel (omslag, inleiding, thema, punt, ...) wordt apart gerenderd en daarna
// samengevoegd. Zo kunnen de groene pagina's tot de rand lopen en krijgt de inhoud
// echte paginanummers.
import { marked } from 'marked';
import yaml from 'js-yaml';
import { PDFDocument, PDFName, StandardFonts, rgb } from 'pdf-lib';
import { readFileSync, writeFileSync } from 'fs';
import { links, md, groen, wit, maakRender, aiRegel, voetKleur } from './huisstijl.mjs';
import { fileURLToPath } from 'url';
import path from 'path';

const dir = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(dir, '..');
const lees = (p) => readFileSync(path.join(root, p), 'utf8');
const versie = yaml.load(lees('_data/versie.yml'));
const datum = versie.maand;
const titel = `Groen Liberaal Platform – Plan voor Nederland v${versie.versie} (${datum})`;
const out = path.join(root, 'assets', `GLP-Plan-voor-Nederland-v${versie.versie}.pdf`);
const oud = path.join(root, 'assets', 'GLP-programma-volledig.pdf');


// "Wat we voorstellen" wordt een kaart, "Kritiek en tegenargumenten" een grijs blok.
function blokken(html) {
  return html.split(/(?=<h2)/).map((d) => {
    if (/^<h2[^>]*>Wat we voorstellen/.test(d)) return `<div class="kort">${d}</div>`;
    if (/^<h2[^>]*>Kritiek/.test(d)) return `<div class="kritiek">${d}</div>`;
    return d;
  }).join('');
}

const statusNaam = yaml.load(readFileSync(path.join(root, '_data/status.yml'), 'utf8')).labels;
function punt(map, thema, p = {}) {
  const tekst = lees(`punten/${map}/README.md`);
  const [, nr, titel] = tekst.match(/^# (\d+)\. (.+)$/m);
  const romp = tekst.replace(/^# .+\n/, '');
  const zin = romp.match(/^> (.+)$/m)?.[1] ?? '';
  const rest = romp.replace(/^> .+\n/m, '');
  return `<div class="punt"><p class="eyebrow">${thema}</p><div class="punt-kop"><span class="nr">${nr}</span><div><h1>${titel}</h1><p class="zin">${marked.parseInline(zin)}</p>${p.status ? `<p style="margin:6px 0 0;font-size:8.5pt;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--zeegroen)">Status: ${statusNaam[p.status].naam}</p>` : ''}</div></div>
${blokken(md(rest))}${p.open_vragen?.length ? `<div style="border:1px dashed var(--lijn);border-radius:10px;padding:10px 14px;margin-top:10px;break-inside:avoid"><h2 style="margin:0 0 4px">Wat we nog niet weten</h2><ul>${p.open_vragen.map((q) => `<li>${q}</li>`).join('')}</ul></div>` : ''}</div>`;
}

const data = yaml.load(lees('_data/punten.yml'));
const aantal = data.thema.reduce((n, t) => n + t.punten.length, 0);
const readme = lees('README.md');
const sectie = (kop) => readme.split(/\n(?=## )/).find((s) => s.startsWith(`## ${kop}`)) ?? '';
// De inleiding is een essay in brochure/inleiding.md: eerst het verhaal en het gedachtegoed, daarna
// de aanpak en de rekening uit README.md. De README zelf blijft kort.
// Voetnoten: [^1] in de tekst wordt een cijfer in superschrift, de regels [^1]: ... komen onderaan als noten.
const essay = lees('brochure/inleiding.md');
const noten = [...essay.matchAll(/^\[\^(\d+)\]: (.+)$/gm)].map(([, n, tekst]) => `<li value="${n}">${marked.parseInline(tekst)}</li>`);
const intro = essay.replace(/^\[\^\d+\]: .+\n?/gm, '').replace(/\[\^(\d+)\]/g, '<sup>$1</sup>');
const notenBlok = noten.length ? links(`<ol class="noten">${noten.join('')}</ol>`) : '';
const leeswijzer = `<blockquote><p><strong>Zo lees je dit plan.</strong> Elk punt heeft dezelfde opbouw. Eerst wat we voorstellen, dan de uitwerking met cijfers en bronnen, en tot slot de kritiek en tegenargumenten. Onder de titel staat de status: hoe ver het voorstel is uitgewerkt, niet hoe wenselijk het is. Punt 6 bevat de hele doorrekening. Achterin staat wat het plan betekent voor zeven huishoudens. Dit is versie ${versie.versie} van een werkhypothese. De bedragen zijn indicatief en nog niet doorgerekend door het CPB.</p></blockquote>`;


// Onderdelen in volgorde. Groene pagina's krijgen geen paginanummer.
const delen = [];
delen.push({ id: 'omslag', groen: true, html: groen(`
  <div style="margin-top:190px;display:flex;flex-direction:column;gap:26px">
    <h1>Nederland weer op koers.</h1>
    <div class="motto">Groen. Vrij. Eerlijk.</div>
    <p style="margin:0;font-size:22px;line-height:1.35;font-weight:600;max-width:560px">Het groen-liberale plan voor Nederland</p>
    <p style="margin:0;font-size:17px;line-height:1.5;max-width:560px">Een samenhangend voorstel, open voor kritiek en verbetering.</p>
  </div>
  <div style="margin-top:auto;display:flex;flex-direction:column;gap:16px">
    <div class="streep"></div>
    <p style="margin:0;font-size:18px;line-height:1.5;max-width:560px">${aantal} punten in ${data.thema.length} thema's. Per punt de hoofdlijn, de uitwerking en de sterkste tegenargumenten.</p>
    <div class="klein">Versie ${versie.versie}, ${datum} · werkhypothese: bedragen indicatief, niet doorgerekend door het CPB</div>
  </div>`, 'omslag') });
delen.push({ id: 'intro', html: wit(`
  <p class="eyebrow">Open source politiek</p>
  <h1 class="pagina-kop">Nederland weer op koers</h1>
  ${links(marked.parse(intro)).replace('<p>', '<p class="lead">')}
  ${leeswijzer}
  ${notenBlok}
  <div class="intro-2">
  ${links(marked.parse(sectie('Zo pakken we het aan')))}
  ${links(marked.parse(sectie('Eerlijk over de rekening')))}</div>
  <style>sup{font-size:7pt;line-height:0;color:var(--zeegroen);font-weight:600}.noten{margin:22px 0 0;padding:8px 0 0 16px;border-top:1px solid var(--lijn);font-size:8pt;line-height:1.4;color:var(--tekst-muted)}.noten li{margin:2px 0}.intro-2{break-before:page}.intro-2>h2:first-child{margin-top:0}.intro-2 table{font-size:9.5pt;break-inside:avoid}.intro-2 td:nth-child(-n+2){white-space:nowrap}</style>`) });
delen.push({ id: 'inhoud', html: null });
// Alle punten op nummer, met het thema klein boven elk punt.
const alle = data.thema.flatMap((t) => t.punten.map((p) => ({ ...p, thema: t.titel }))).sort((x, y) => x.nr - y.nr);
delen.push({ id: 'punten', punten: alle.map((p) => p.nr), html: wit(alle.map((p) => punt(p.map, p.thema, p)).join('\n')) });
delen.push({ id: 'voor-jou', html: wit(`<p class="eyebrow">Zeven voorbeelden</p><h1 class="pagina-kop">Wat betekent dit voor jou?</h1>
  ${md(lees('voor-jou/README.md').replace(/^# .+\n/, ''))}`) });
delen.push({ id: 'bronnen', html: wit(`<p class="eyebrow">Achtergrond</p><h1 class="pagina-kop">Bronnen</h1>
  ${md(lees('achtergrond/bronnen.md').replace(/^# .+\n/, ''))}`) });
delen.push({ id: 'achter', groen: true, html: groen(`
  <div style="margin-top:auto;display:flex;flex-direction:column;gap:22px;max-width:560px">
    <p class="groot">Lees mee, reken na en schrijf mee.</p>
    <p style="margin:0;font-size:17px;line-height:1.55">Dit plan is open. Iedereen kan voorstellen doen, en partijen mogen er vrij uit putten. De actuele versie, met de rekenhulp en alle bronnen, staat online.</p>
    <div class="url">glu-nl.github.io/programma</div>
    <div class="streep"></div>
    <div class="klein">Tekst onder Creative Commons Naamsvermelding 4.0: vrij te hergebruiken, met bronvermelding.</div>
    <div class="klein">${aiRegel}</div>
  </div>`) });

function inhoud(paginas) {
  const regel = (n, t, pg) => `<li><span class="n">${n}</span><span class="t">${t}</span><span class="pg">${pg ?? ''}</span></li>`;
  return wit(`<p class="eyebrow">Inhoud</p><h1 class="pagina-kop">Het plan in ${aantal} punten</h1>
  <div class="inhoud"><ol>${alle.map((p) => regel(`${p.nr}.`, `${p.titel}<small>${p.thema}</small>`, paginas[`punt-${p.nr}`])).join('')}</ol>
  <h3>Tot slot</h3><ol>${regel('', 'Wat betekent dit voor jou?', paginas['voor-jou'])}${regel('', 'Bronnen', paginas.bronnen)}</ol></div>`);
}

const { render, sluit } = await maakRender(dir);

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
await sluit();
if (inh.pdf.getPageCount() !== 1) console.warn('Let op: de inhoud is langer dan één pagina, de nummers kloppen dan niet.');

const doc = await PDFDocument.create();
doc.setTitle(titel);
doc.setAuthor('Groen Liberaal Platform');
doc.setCreator('Groen Liberaal Platform');
doc.setProducer('Groen Liberaal Platform');
const font = await doc.embedFont(StandardFonts.Helvetica);
const grijs = rgb(...voetKleur);
const voet = `Groen Liberaal Platform · Plan voor Nederland v${versie.versie} · ${datum}`;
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
const bytes = await doc.save();
writeFileSync(out, bytes);
writeFileSync(oud, bytes);
console.log(`Klaar: ${path.relative(process.cwd(), out)} (${doc.getPageCount()} pagina's)`);
