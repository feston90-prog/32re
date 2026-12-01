// Build both PDF versions of the company presentation from presentation.html.
//
//   node build.js              -> both PDFs in this folder
//   node build.js --png DIR    -> also save a PNG of every page into DIR (for checking)
//
// Needs Node.js with Playwright (Chromium). Edit presentation.html, then run this again.
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const SRC = pathToFileURL(path.join(__dirname, 'presentation.html')).href;
const VERSIONS = {
  b: 'Prime-Solutions-Company-Presentation.pdf',
  a: 'Prime-Solutions-Company-Presentation-with-photos-PENDING-CLIENT-APPROVAL.pdf',
};

(async () => {
  const i = process.argv.indexOf('--png');
  const pngDir = i > -1 ? process.argv[i + 1] : null;
  if (pngDir) fs.mkdirSync(pngDir, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
  for (const [v, name] of Object.entries(VERSIONS)) {
    await page.goto(`${SRC}?v=${v}`, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.emulateMedia({ media: 'print' });
    const out = path.join(__dirname, name);
    await page.pdf({ path: out, width: '1280px', height: '720px', printBackground: true, preferCSSPageSize: true });
    console.log(`${name}: ${(fs.statSync(out).size / 1024).toFixed(0)} KB`);
    if (pngDir) {
      const pages = await page.$$('.page');
      for (let n = 0; n < pages.length; n++) {
        if (await pages[n].isVisible()) await pages[n].screenshot({ path: path.join(pngDir, `${v}-${n + 1}.png`) });
      }
    }
    await page.emulateMedia({ media: null });
  }
  await browser.close();
})();
