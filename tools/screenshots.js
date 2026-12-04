// Full-page screenshots of the local preview. Usage: node tools/screenshots.js [baseUrl]
const path = require('path');
const { chromium } = require(path.resolve('/workspace/duhoccungcon/tools/node_modules/playwright-core'));
const base = process.argv[2] || 'http://127.0.0.1:8765';
const out = '/workspace/duhoccungcon/previews';
const shots = [
  ['vi-home-desktop-1440.png', '/', 1440],
  ['vi-home-mobile-390.png', '/', 390],
  ['vi-bao-lanh-than-nhan-desktop-1440.png', '/dich-vu/bao-lanh-than-nhan/', 1440],
  ['vi-lien-he-mobile-390.png', '/lien-he/', 390],
  ['en-home-desktop-1440.png', '/en/', 1440],
  ['vi-article-desktop-1440.png', '/tin-tuc/approval-reinstatement-f-1-sau-gan-10-thang-out-of-status/', 1440],
];
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  for (const [name, url, w] of shots) {
    const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1, locale: 'vi-VN', isMobile: w < 500, hasTouch: w < 500 });
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('requestfailed', r => errors.push('FAILED ' + r.url()));
    await page.goto(base + url, { waitUntil: 'networkidle' });
    // load lazy images
    await page.evaluate(() => document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'));
    await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } window.scrollTo(0, 0); });
    await page.waitForLoadState('networkidle'); await page.waitForTimeout(500);
    await page.screenshot({ path: path.join(out, name), fullPage: true });
    const h = await page.evaluate(() => document.body.scrollHeight);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
    console.log(name, 'height', h, overflow ? 'HORIZONTAL OVERFLOW' : '', errors.length ? errors.slice(0, 5) : '');
    await ctx.close();
  }
  await browser.close();
})();
