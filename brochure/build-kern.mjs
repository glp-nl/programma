// Maakt assets/GLP-waar-we-voor-staan.pdf van kern.html (één A4-pagina).
// Eenmalig: npm install. Chromium: npx playwright install chromium, of CHROME=/pad/naar/chrome.
import { chromium } from 'playwright';
import { fileURLToPath } from 'url';
import path from 'path';

const dir = path.dirname(fileURLToPath(import.meta.url));
const out = path.join(dir, '..', 'assets', 'GLP-waar-we-voor-staan.pdf');
const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ['--allow-file-access-from-files'] });
const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
await page.goto('file://' + path.join(dir, 'kern.html'), { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
const hoog = await page.$eval('.voet', (e) => e.getBoundingClientRect().bottom);
if (hoog > 1124) console.warn(`Let op: de tekst eindigt op ${Math.round(hoog)}px en loopt over de rand.`);
await page.pdf({ path: out, width: '210mm', height: '297mm', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
await page.screenshot({ path: path.join(dir, '.kern-voorbeeld.png') });
await browser.close();
console.log('Klaar:', path.relative(process.cwd(), out));
