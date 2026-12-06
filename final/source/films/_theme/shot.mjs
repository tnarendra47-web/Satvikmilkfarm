import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch(); const p = await b.newPage();
for (const [f, w, h] of [['reel_day1',1080,1920],['reel_day2',1080,1920],['post_day1',1080,1350],['post_day2',1080,1350],['reel_ghee',1080,1920]]) {
  await p.setViewportSize({ width: w, height: h });
  await p.goto('file://' + process.cwd() + '/' + f + '.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: f + '.png' });
}
await b.close();
