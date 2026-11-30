const { chromium } = require('playwright');
const URL = 'http://localhost:8112/g3-storybook-preview-3-14-03.html';
let fails = 0;
const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };

// what the lesson's own step text promises, job by job
const JOBS = [
  { name: 'think',   presses: ['tl-next','tl-h','tl-h'],            say: '✓ 2 h 25 min later it is 2:00 p.m.',  bond: '25 min + 2 h = 2 h 25 min',  noon: true,  caps: 2 },
  { name: 'overadd', presses: ['tl-h','tl-b10'],                    say: '✓ 50 min later it is 2:05 p.m.',      bond: '1 h − 10 min = 50 min',      noon: false, caps: 0 },
  { name: 'across',  presses: ['tl-next','tl-h','tl-h','tl-30'],    say: '✓ 2 h 40 min later it is 1:30 p.m.',  bond: '10 min + 2 h + 30 min = 2 h 40 min', noon: true, caps: 2 },
  { name: 'own',     presses: ['tl-h','tl-h','tl-b10'],             say: '✓ 1 h 50 min later it is 1:45 p.m.',  bond: '2 h − 10 min = 1 h 50 min',  noon: true,  caps: 1 },  // noon is 5 min in: no room for an a.m. caption
];

(async () => {
  const b = await chromium.launch();
  for (const W of [420, 1150, 1600]) {
    console.log(`\n────────── ${W}px ──────────`);
    const p = await b.newPage({ viewport: { width: W, height: 1200 }, deviceScaleFactor: 1 });
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(URL, { waitUntil: 'domcontentloaded' });
    await p.waitForTimeout(1500);
    await p.evaluate(() => {
      document.querySelectorAll('.sb-panel').forEach(e => e.style.setProperty('display','block','important'));
      document.querySelectorAll('.sb-station').forEach(e => e.classList.add('on'));
    });
    await p.waitForTimeout(400);

    ok(await p.evaluate(() => document.querySelectorAll('[data-mod]').length) === 6, '6 models on the page');

    for (const J of JOBS) {
      const box = await p.$(`[data-name="${J.name}"]`);
      if (!box) { ok(false, `${J.name}: model present`); continue; }
      // ── untouched: the answer must not sit at the end of the line, and noon must be marked
      const before = await box.evaluate(el => {
        const svg = el.querySelector('svg');
        return {
          noon: [...svg.querySelectorAll('text')].some(t => t.textContent === '12 noon'),
          caps: [...svg.querySelectorAll('text')].filter(t => ['a.m.','p.m.'].includes(t.textContent)).length,
          bands: svg.querySelectorAll('rect').length,
          nowX: +svg.querySelector('circle').getAttribute('cx'),
          rightEnd: +svg.querySelector('line').getAttribute('x2'),
          texts: [...svg.querySelectorAll('text')].map(t => t.textContent),
        };
      });
      ok(before.noon === J.noon, `${J.name}: noon tick ${J.noon ? 'marked' : 'absent (no crossing)'}`);
      if (J.noon) ok(before.bands === 2 && before.caps === J.caps, `${J.name}: 2 day bands + ${J.caps} caption(s) — got ${before.caps}`);
      // overlap check: no two labels on the same row within 2px of each other horizontally
      const clash = await box.evaluate(el => {
        const ts = [...el.querySelectorAll('svg text')].map(t => ({ s: t.textContent, b: t.getBBox(), y: +t.getAttribute('y') }));
        for (let i = 0; i < ts.length; i++) for (let j = i + 1; j < ts.length; j++)
          if (ts[i].y === ts[j].y && ts[i].b.x < ts[j].b.x + ts[j].b.width - 1 && ts[j].b.x < ts[i].b.x + ts[i].b.width - 1)
            return ts[i].s + ' / ' + ts[j].s;
        return null;
      });
      ok(!clash, `${J.name}: no label collision${clash ? ' — ' + clash : ''}`);

      // ── drive exactly the presses the step text claims
      for (const cls of J.presses) { await (await box.$('.' + cls)).click(); await p.waitForTimeout(110); }
      const after = await box.evaluate(el => ({
        msg: el.querySelector('.sb-time-msg').textContent.trim(),
        bond: [...el.querySelectorAll('svg text')].map(t => t.textContent).find(s => s.includes('=')) || '',
        nowX: +el.querySelector('svg circle').getAttribute('cx'),
        rightEnd: +el.querySelector('svg line').getAttribute('x2'),
      }));
      ok(after.msg === J.say, `${J.name}: lands in ${J.presses.length} presses — "${after.msg}"`);
      ok(after.bond === J.bond, `${J.name}: bond reads "${after.bond}"`);
      ok(after.rightEnd - after.nowX > 20, `${J.name}: headroom past the landing (${Math.round(after.rightEnd - after.nowX)}px)`);
      // undo restores
      await (await box.$('.tl-undo')).click(); await p.waitForTimeout(150);
      const undone = await box.$eval('.sb-time-msg', e => e.textContent.trim());
      ok(!undone.startsWith('✓'), `${J.name}: undo clears the ✓`);
    }

    // ── J4 bar model: three labels, drags to a ✓
    const bar = await p.$('[data-name="noonbar"]');
    const chips = await bar.$$eval('.bm-chip', cs => cs.map(c => c.textContent));
    ok(chips.length === 3 && chips.some(c => c.includes('3 h 20 min')), `bar: 3 labels — ${JSON.stringify(chips)}`);
    for (const k of ['w','p0','p1']) {
      await (await bar.$(`.bm-chip[data-k="${k}"]`)).click(); await p.waitForTimeout(80);
      await (await bar.$(`.bm-slot[data-k="${k}"]`)).click(); await p.waitForTimeout(120);
    }
    ok((await bar.$eval('.sb-readout', e => e.textContent)).includes('✓'), 'bar: completes to a ✓');

    // ── no sideways scroll with everything open
    const ov = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    ok(ov <= 1, `no sideways scroll (overflow ${ov}px)`);
    ok(errs.length === 0, `no JS errors${errs.length ? ': ' + errs[0] : ''}`);
    await p.screenshot({ path: `/home/claude/g3sb/tests/1403-${W}.png`, fullPage: W === 420 });
    await p.close();
  }
  await b.close();
  console.log(fails ? `\n${fails} CHECK(S) FAILED` : '\nALL CHECKS PASSED');
  process.exit(fails ? 1 : 0);
})();
