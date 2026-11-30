const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 420, height: 1800 }, deviceScaleFactor: 2 });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8111/gate.html', { waitUntil: 'networkidle' });
  await p.waitForTimeout(500);
  const read = (n) => p.evaluate((n) => {
    const box = document.querySelector(`[data-name="${n}"]`), svg = box.querySelector('svg');
    const lines = [...svg.querySelectorAll('line')];
    return {
      texts: [...svg.querySelectorAll('text')].map(t => t.textContent),
      hourTicks: lines.filter(l => l.getAttribute('stroke-width') === '2.5').length,
      noonTick: lines.filter(l => l.getAttribute('stroke') === '#0E1C42').length,
      bands: svg.querySelectorAll('rect').length,
      msg: box.querySelector('.sb-time-msg').textContent.trim(),
    };
  }, n);
  for (const n of ['A','B','C','D']) {
    const r = await read(n);
    console.log(`\n== ${n} == hourTicks=${r.hourTicks} noonTick=${r.noonTick} bands=${r.bands}`);
    console.log('  labels:', JSON.stringify(r.texts));
  }
  // C: the over-add route, 9:35 a.m. + 55 min -> +1 hour then -5
  console.log('\n== C over-add route (+1 hour, −5 min) ==');
  const c = await p.$('[data-name="C"]');
  await (await c.$('.tl-h')).click(); await p.waitForTimeout(200);
  console.log('  after +1 hour:', await c.$eval('.sb-time-msg', e => e.textContent.trim()));
  await (await c.$('.tl-b5')).click(); await p.waitForTimeout(250);
  console.log('  after −5 min :', await c.$eval('.sb-time-msg', e => e.textContent.trim()));
  console.log('  bond:', JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('[data-name="C"] svg text')].map(t=>t.textContent))));
  console.log('  flagged:', await p.evaluate(() => !!document.querySelector('[data-name="C"]').closest('.sb-job')));
  await p.screenshot({ path: '/home/claude/g3sb/tests/gate2-420.png', fullPage: true });
  console.log('\npage errors:', errs.length ? errs : 'none');
  await b.close();
})();
