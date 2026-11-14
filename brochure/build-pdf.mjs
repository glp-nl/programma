// Maakt assets/GLP-programma-op-hoofdlijnen.pdf van brochure.html (4 A4-pagina's).
// Eenmalig: npm install && npx playwright install chromium
import { chromium } from 'playwright';
import { fileURLToPath } from 'url';
import path from 'path';

const dir = path.dirname(fileURLToPath(import.meta.url));
const out = path.join(dir, '..', 'assets', 'GLP-programma-op-hoofdlijnen.pdf');

const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ['--allow-file-access-from-files'] });
const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
await page.goto('file://' + path.join(dir, 'brochure.html'), { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);

// Controle: geen pagina mag langer zijn dan A4 (1123 px).
const te_lang = await page.$$eval('.page', els =>
  els.filter(e => e.scrollHeight > 1124).map((e, i) => `${i + 1}: ${e.scrollHeight}px`));
if (te_lang.length) console.warn('Let op, tekst loopt over op pagina', te_lang.join(', '));

await page.pdf({ path: out, width: '210mm', height: '297mm', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
await browser.close();
console.log('Klaar:', path.relative(process.cwd(), out));
