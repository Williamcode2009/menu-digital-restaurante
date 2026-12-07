const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const scale = +process.argv[2] || 1;
  const p = await b.newPage({ viewport: { width: 1200, height: 1500 }, deviceScaleFactor: scale });
  for (const n of ['antojitos', 'birria']) {
    await p.goto('file:///tmp/claude-0/s/480477129007/scratchpad/build/' + n + '.html');
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({ path: `/tmp/claude-0/s/480477129007/scratchpad/out_${n}_${scale}x.png` });
  }
  await b.close();
})();
