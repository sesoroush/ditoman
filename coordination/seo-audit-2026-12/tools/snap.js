// Layout snapshot of pages: node snap.js BASEURL PAGES.txt OUT.json [widths=390,1440] [workers=3] [shotsDir]
// For each page and width: freezes the clock, blocks every non-local request, scrolls to load lazy images,
// then records document size and the box of every img/heading/landmark (rounded), plus an optional full-page screenshot.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [base, listFile, outFile, widthsArg = '390,1440', workersArg = '3', shots = ''] = process.argv.slice(2);
const pages = fs.readFileSync(listFile, 'utf8').split('\n').map(s => s.trim()).filter(Boolean);
const widths = widthsArg.split(',').map(Number); const workers = Number(workersArg);
const FIXED = new Date('2026-12-23T09:30:00Z');
(async () => {
  const browser = await chromium.launch();
  const jobs = []; for (const p of pages) for (const w of widths) jobs.push([p, w]);
  const out = {}; let done = 0;
  async function worker() {
    while (jobs.length) {
      const [p, w] = jobs.shift();
      const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1, reducedMotion: 'reduce', timezoneId: 'Asia/Tehran', locale: 'fa-IR' });
      const page = await ctx.newPage();
      const errors = [], failed = [];
      page.on('pageerror', e => errors.push(String(e.message).slice(0, 200)));
      page.on('response', r => { if (r.status() >= 400 && r.url().startsWith(base)) failed.push(r.status() + ' ' + r.url().slice(base.length)); });
      await page.route('**/*', r => r.request().url().startsWith(base) || r.request().url().startsWith('data:') ? r.continue() : r.abort());
      try {
        await page.clock.setFixedTime(FIXED);
        await page.goto(base + p, { waitUntil: 'load', timeout: 45000 });
        await page.addStyleTag({ content: '*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important;scroll-behavior:auto!important}' });
        await page.evaluate(async () => {
          await document.fonts.ready;
          const h = () => document.documentElement.scrollHeight;
          for (let y = 0; y < h(); y += 700) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 25)); }
          window.scrollTo(0, 0);
          await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 4000); })));
          await new Promise(r => setTimeout(r, 120));
        });
        const data = await page.evaluate(() => {
          const r = e => { const b = e.getBoundingClientRect(); return [Math.round(b.x + scrollX), Math.round(b.y + scrollY), Math.round(b.width), Math.round(b.height)]; };
          const vis = e => { const s = getComputedStyle(e); return s.display !== 'none' && s.visibility !== 'hidden'; };
          const els = [...document.querySelectorAll('img,h1,h2,h3,header,main,footer,table,iframe,video,nav,article,section,figure,.tk')].filter(vis).slice(0, 1500);
          return {
            doc: [document.documentElement.scrollWidth, document.documentElement.scrollHeight],
            title: document.title,
            boxes: els.map(e => [e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.tagName === 'IMG' ? ':' + (e.currentSrc || e.src).split('/').slice(-2).join('/').split('?')[0] : ''), ...r(e)]),
            broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0 && vis(i)).map(i => i.getAttribute('src')),
            font: getComputedStyle(document.body).fontFamily.slice(0, 60),
            text: document.body.innerText.length,
          };
        });
        data.errors = errors; data.failed = failed;
        if (shots) { fs.mkdirSync(shots, { recursive: true }); await page.screenshot({ path: path.join(shots, p.replace(/[\/?]/g, '_') + '@' + w + '.png'), fullPage: true }); }
        out[p + '@' + w] = data;
      } catch (e) { out[p + '@' + w] = { error: String(e.message).slice(0, 300) }; }
      await ctx.close();
      if (++done % 50 === 0) console.error(done + ' / ' + (done + jobs.length));
    }
  }
  await Promise.all(Array.from({ length: workers }, worker));
  await browser.close();
  fs.writeFileSync(outFile, JSON.stringify(out));
  console.log('snapshots', Object.keys(out).length, 'errors', Object.values(out).filter(v => v.error).length);
})();
