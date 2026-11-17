// Maakt 'Waar we voor staan' van kern.html (één A4-pagina), in twee versies:
// assets/GLP-waar-we-voor-staan.pdf (wit met groene kop) en assets/GLP-waar-we-voor-staan-groen.pdf.
// Eenmalig: npm install. Chromium: npx playwright install chromium, of CHROME=/pad/naar/chrome.
import { chromium } from 'playwright';
import { fileURLToPath } from 'url';
import path from 'path';

const dir = path.dirname(fileURLToPath(import.meta.url));
const versies = [
  { klasse: '', pdf: 'GLP-waar-we-voor-staan.pdf', beeld: '.kern-voorbeeld.png' },
  { klasse: 'groen', pdf: 'GLP-waar-we-voor-staan-groen.pdf', beeld: '.kern-voorbeeld-groen.png' },
];
const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ['--allow-file-access-from-files'] });
for (const v of versies) {
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
  await page.goto('file://' + path.join(dir, 'kern.html'), { waitUntil: 'networkidle' });
  if (v.klasse) await page.evaluate((k) => document.querySelector('.page').classList.add(k), v.klasse);
  await page.evaluate(() => document.fonts.ready);
  const hoog = await page.$eval('.voet', (e) => e.getBoundingClientRect().bottom);
  if (hoog > 1124) console.warn(`Let op: ${v.pdf} eindigt op ${Math.round(hoog)}px en loopt over de rand.`);
  const out = path.join(dir, '..', 'assets', v.pdf);
  await page.pdf({ path: out, width: '210mm', height: '297mm', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await page.screenshot({ path: path.join(dir, v.beeld) });
  await page.close();
  console.log('Klaar:', path.relative(process.cwd(), out));
}
await browser.close();
