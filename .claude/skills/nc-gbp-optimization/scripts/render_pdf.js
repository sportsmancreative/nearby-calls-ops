// Usage: node render_pdf.js report.html report.pdf
// Uses the Playwright + Chromium that cloud sessions already have.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [src, out] = process.argv.slice(2);
  if (!src || !out) { console.error('Usage: node render_pdf.js in.html out.pdf'); process.exit(1); }
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(src), { waitUntil: 'networkidle' }).catch(() => {});
  await page.evaluate(() => document.fonts.ready);
  const footer = await page.$eval('.footer-text', el => el.dataset.footer).catch(() => '');
  await page.pdf({
    path: out, format: 'Letter', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: `<div style="font-family:Arial;font-size:7px;color:#6b7280;width:100%;padding:0 0.6in;display:flex;justify-content:space-between"><span>${footer}</span><span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>`,
  });
  await browser.close();
  console.log('Wrote', out);
})();
