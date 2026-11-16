// Maakt de social-afbeelding (1200x630) en de favicons als PNG uit design/social.html en assets/favicon.svg.
// Gebruik: cd brochure && node beelden.mjs
import { chromium } from 'playwright';
import { fileURLToPath } from 'url';
import path from 'path';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const browser = await chromium.launch();
const p = await browser.newPage({ viewport: { width: 1200, height: 630 } });
await p.goto('file://' + path.join(root, 'design/social.html'));
await p.evaluate(() => document.fonts.ready);
await p.screenshot({ path: path.join(root, 'assets/social.png') });
for (const [naam, maat] of [['favicon-32.png', 32], ['apple-touch-icon.png', 180]]) {
  const q = await browser.newPage({ viewport: { width: maat, height: maat } });
  await q.setContent(`<style>html,body{margin:0}</style><img src="file://${path.join(root, 'assets/favicon.svg')}" width="${maat}" height="${maat}">`);
  await q.screenshot({ path: path.join(root, 'assets', naam), omitBackground: true });
}
await browser.close();
console.log('assets/social.png, favicon-32.png en apple-touch-icon.png gemaakt');
