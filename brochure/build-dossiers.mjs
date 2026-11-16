// Maakt assets/GLP-dossiers.pdf: alle dossiers in de huisstijl, in de volgorde van dossiers/README.md.
// Eenmalig: npm install. Chromium: npx playwright install chromium, of CHROME=/pad/naar/chrome.
import { marked } from 'marked';
import { PDFDocument, StandardFonts, rgb } from 'pdf-lib';
import { readFileSync, writeFileSync } from 'fs';
import { fileURLToPath } from 'url';
import path from 'path';
import { md, groen, wit, maakRender, aiRegel, voetKleur } from './huisstijl.mjs';

const dir = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(dir, '..');
const out = path.join(root, 'assets', 'GLP-dossiers.pdf');
const lees = (p) => readFileSync(path.join(root, p), 'utf8');
const datum = new Date().toLocaleDateString('nl-NL', { month: 'long', year: 'numeric' });

// Volgorde en korte omschrijving komen uit de tabel in dossiers/README.md.
const index = lees('dossiers/README.md');
const intro = index.match(/^# .+\n\n([\s\S]*?)\n\n\|/)[1];
const rijen = [...index.matchAll(/^\| \[(.+?)\]\((.+?\.md)\) \| (.+?) \|/gm)].map(([, titel, bestand, waarom]) => ({ titel, bestand, waarom }));

function dossier({ bestand }) {
  const tekst = lees(`dossiers/${bestand}`);
  const titel = tekst.match(/^# (?:Dossier: )?(.+)$/m)[1];
  const romp = tekst.replace(/^# .+\n/, '');
  const zin = romp.match(/^> (.+)$/m)?.[1] ?? '';
  const rest = romp.replace(/^> .+\n/m, '');
  const soort = /Werkversie/.test(zin) ? 'Dossier · werkversie' : 'Dossier';
  return `<div class="dossier"><p class="eyebrow">${soort}</p><div class="punt-kop"><div><h1>${titel}</h1><p class="zin">${marked.parseInline(zin)}</p></div></div>
${md(rest, 'dossiers')}</div>`;
}

const extraCss = `.dossier+.dossier{break-before:page}`;
const witD = (binnen) => wit(binnen).replace('</style>', `${extraCss}</style>`);

const delen = [
  { groen: true, html: groen(`
  <div style="margin-top:190px;display:flex;flex-direction:column;gap:26px">
    <h1 style="font-size:96px;line-height:.95;letter-spacing:-.035em">Dossiers.</h1>
    <div class="motto">Waar we nu aan werken.</div>
  </div>
  <div style="margin-top:auto;display:flex;flex-direction:column;gap:16px">
    <div class="streep"></div>
    <p style="margin:0;font-size:18px;line-height:1.5;max-width:560px">${rijen.length} dossiers. Per dossier wat er in het programma staat, wat nog ontbreekt en wanneer het af is.</p>
    <div class="klein">Werkdocument, ${datum} · bedragen indicatief, niet doorgerekend door het CPB</div>
    <div class="klein">${aiRegel}</div>
  </div>`) },
  { html: witD(`<p class="eyebrow">Open source politiek</p><h1 class="pagina-kop">Dossiers</h1>
  <p class="lead">${marked.parseInline(intro.split('\n\n')[0])}</p>
  ${md(intro.split('\n\n').slice(1).join('\n\n'), 'dossiers')}
  <table><thead><tr><th>Dossier</th><th>Waarom</th></tr></thead><tbody>
  ${rijen.map((r) => `<tr><td><strong>${r.titel}</strong></td><td>${marked.parseInline(r.waarom)}</td></tr>`).join('')}
  </tbody></table>`) },
  { html: witD(rijen.map(dossier).join('\n')) },
];

const { render, sluit } = await maakRender(dir);
for (const d of delen) d.pdf = await render(d.html, !d.groen);
await sluit();

const doc = await PDFDocument.create();
doc.setTitle('Groen Liberaal Platform: dossiers');
doc.setAuthor('Groen Liberaal Platform');
doc.setCreator('Groen Liberaal Platform');
doc.setProducer('Groen Liberaal Platform');
const font = await doc.embedFont(StandardFonts.Helvetica);
const grijs = rgb(...voetKleur);
const voet = `Groen Liberaal Platform · Dossiers · werkdocument ${datum}`;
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
