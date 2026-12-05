const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const frames = JSON.parse(fs.readFileSync(__dirname + '/out/frames.json'));
  const only = process.argv.slice(2);
  const b = await chromium.launch();
  for (const f of frames) {
    if (only.length && !only.some(o => f.id.startsWith(o))) continue;
    const p = await b.newPage({ viewport: { width: f.w, height: f.h } });
    await p.goto('file://' + f.html);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(150);
    await p.screenshot({ path: `${__dirname}/out/frames/${f.id}.png` });
    await p.close();
  }
  await b.close();
})();
