// Render cover.html to entry.png (1024x1024 JPEG bytes, saved as entry.png — the
// gate reads the format from the first bytes, and the name stays entry.png).
import { chromium } from 'playwright-core';
import { writeFileSync } from 'node:fs';

const DIR = '/home/hatch/workspace/make-fun/acct2/news-image-v2';
const browser = await chromium.launch({
  executablePath: '/home/hatch/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome',
  args: ['--no-sandbox', '--disable-gpu'],
});
const page = await browser.newPage({ viewport: { width: 1024, height: 1024 } });
page.on('pageerror', (e) => console.log('PAGE ERROR:', e.message));
await page.goto(`file://${DIR}/cover.html`, { waitUntil: 'load' });
await page.waitForTimeout(400);
const buf = await page.screenshot({ type: 'jpeg', quality: 88 });
writeFileSync(`${DIR}/entry.png`, buf);
console.log('entry.png', buf.length, 'bytes');
await browser.close();
console.log('DONE');
