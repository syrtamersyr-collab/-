(async()=>{
// Quick overlay check: seek the registered timeline and screenshot (video frames may lag; overlays exact).
const { chromium } = require('playwright');
const path = require('path');
const times = process.argv.slice(3).map(Number), out = process.argv[2];
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto('file://' + path.resolve('index.html')); await pg.waitForTimeout(800);
await pg.evaluate(() => document.fonts.ready);
for (const t of times) {
  await pg.evaluate(t => { window.__timelines['makkah-reel'].seek(t); document.querySelectorAll('video').forEach(v => { const s = +v.dataset.start, d = +v.dataset.duration; v.style.visibility = (t >= s && t < s + d) ? 'visible' : 'hidden'; try { v.currentTime = Math.max(0, t - s); } catch (e) {} }); }, t);
  await pg.waitForTimeout(250);
  await pg.screenshot({ path: `${out}_${t}.png` });
}
await b.close();
})();
