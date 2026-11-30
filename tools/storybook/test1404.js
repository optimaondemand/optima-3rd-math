// 3.14.04 playthrough: every timeline job driven by DRAGGING the marker along the route the step text teaches.
// node test1404.js   (serve /home/claude/g3sb/build on :8114)
const { chromium } = require('playwright');
const URL = 'http://localhost:8114/g3-storybook-preview-3-14-04.html';
const SHOTS = '/home/claude/g3sb/tests/';
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };

// name, direction, target (min), drag waypoints (signed minutes from the anchor), the ✓ line, the bond, drags claimed by the step
const JOBS = [
  { name: 'think',   back: 1, tgt: 80,  way: [-20, -80],       say: '✓ 1 h 20 min earlier it is 10:00 a.m.', bond: '20 min + 1 h = 1 h 20 min' },
  { name: 'oversub', back: 1, tgt: 50,  way: [-60, -50],       say: '✓ 50 min earlier it is 3:35 p.m.',      bond: '1 h − 10 min = 50 min' },
  { name: 'press',   back: 1, tgt: 170, way: [-180, -170],     say: '✓ 2 h 50 min earlier it is 7:50 a.m.',  bond: '3 h − 10 min = 2 h 50 min' },
  { name: 'kiln',    back: 0, tgt: 135, way: [10, 130, 135],   say: '✓ 2 h 15 min later it is 9:05 a.m.',    bond: '10 min + 2 h + 5 min = 2 h 15 min' },
  { name: 'own',     back: 1, tgt: 110, way: [-120, -110],     say: '✓ 1 h 50 min earlier it is 4:15 p.m.',  bond: '2 h − 10 min = 1 h 50 min' },
  { name: 'cora',    back: 0, tgt: 30,  way: [5, 30],          say: '✓ 30 min later it is 9:25 a.m.',        bond: '5 + 25 = 30 min' },
  { name: 'prove',   back: 0, tgt: 110, way: [120, 110],       say: '✓ 1 h 50 min later it is 6:05 p.m.',    bond: '2 h − 10 min = 1 h 50 min' },
  { name: 'bonus',   back: 1, tgt: 100, way: [-20, -80, -100], say: '✓ 1 h 40 min earlier it is 7:40 a.m.',  bond: '20 min + 1 h + 20 min = 1 h 40 min' },
];
const span = t => Math.max(60, Math.ceil((t + 45) / 15) * 15);

async function screenPt(p, name, J, min) {
  return p.evaluate(({ name, min, lo, hi }) => {
    const svg = document.querySelector(`[data-name="${name}"] svg`), vb = svg.viewBox.baseVal;
    const x0 = 30, x1 = vb.width - 30, x = x0 + (x1 - x0) * (min - lo) / (hi - lo);
    const pt = svg.createSVGPoint(); pt.x = x; pt.y = 56; const s = pt.matrixTransform(svg.getScreenCTM());
    return { x: s.x, y: s.y };
  }, { name, min, lo: J.back ? -span(J.tgt) : 0, hi: J.back ? 0 : span(J.tgt) });
}
async function drag(p, name, J, from, to) {
  const k = await p.$(`[data-name="${name}"] .tl-knob`); await k.scrollIntoViewIfNeeded();
  const a = await screenPt(p, name, J, from), b = await screenPt(p, name, J, to);
  await p.mouse.move(a.x, a.y); await p.mouse.down(); await p.mouse.move(b.x, b.y, { steps: 10 }); await p.mouse.up(); await p.waitForTimeout(120);
}
const state = (p, name) => p.evaluate(name => {
  const el = document.querySelector(`[data-name="${name}"]`), svg = el.querySelector('svg'), vb = svg.viewBox.baseVal;
  const T = [...svg.querySelectorAll('text')].map(t => { const r = t.getBBox(); return { s: t.textContent, y: +t.getAttribute('y'), x0: r.x, x1: r.x + r.width }; });
  const coll = []; for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) if (T[i].y === T[j].y && T[i].x0 < T[j].x1 - 1 && T[j].x0 < T[i].x1 - 1) coll.push(T[i].s + ' / ' + T[j].s);
  return { msg: el.querySelector('.sb-time-msg').textContent.trim(), texts: T.map(t => t.s), coll, out: T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1).map(t => t.s),
    bond: T.map(t => t.s).find(s => s.includes('=')) || '', kx: +svg.querySelector('.tl-knob circle:last-child').getAttribute('cx'), w: vb.width,
    noon: T.some(t => t.s === '12 noon'), hourTicks: [...svg.querySelectorAll('line')].filter(l => l.getAttribute('stroke-width') === '2.5').length };
}, name);

(async () => {
  const b = await chromium.launch();
  for (const W of [420, 1150, 1600]) {
    console.log(`\n────────── ${W}px ──────────`);
    const p = await b.newPage({ viewport: { width: W, height: 1200 }, deviceScaleFactor: 1 });
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(URL, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => localStorage.clear()); await p.reload({ waitUntil: 'domcontentloaded' });
    await p.waitForTimeout(1500);
    await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
    await p.evaluate(() => { document.querySelectorAll('.sb-panel').forEach(e => e.style.setProperty('display', 'block', 'important')); document.querySelectorAll('.sb-station').forEach(e => e.classList.add('on')); });
    await p.waitForTimeout(400);
    ok(await p.evaluate(() => document.querySelectorAll('[data-mod]').length) === 9, '9 models on the page (8 time lines + 1 bar model)');
    ok(await p.evaluate(() => [...document.querySelectorAll('[data-mod]')].every(m => m.children.length > 0)), 'every model initialised');

    for (const J of JOBS) {
      let s = await state(p, J.name);
      ok(!s.noon, `${J.name}: no noon crossing on the line (lesson stays in one half of the day)`);
      ok(s.hourTicks >= 1, `${J.name}: hour ticks drawn (${s.hourTicks})`);
      ok(s.coll.length === 0 && s.out.length === 0, `${J.name} untouched: no label collision / clipping ${s.coll.concat(s.out).join('; ')}`);
      ok(!/Past it|✓/.test(s.msg), `${J.name} untouched: no verdict before a move ("${s.msg}")`);
      ok(J.back ? s.texts.some(t => t.startsWith('end ')) : s.texts.some(t => t.startsWith('start ')), `${J.name}: anchor labelled ${J.back ? 'end' : 'start'}`);
      if (W === 1150) await (await p.$(`[data-name="${J.name}"]`)).screenshot({ path: `${SHOTS}m-${J.name}-untouched.png` });
      let from = 0;
      for (const to of J.way) { await drag(p, J.name, J, from, to); from = to; }
      s = await state(p, J.name);
      ok(s.msg === J.say, `${J.name}: ${J.way.length} drags land — "${s.msg}"`);
      ok(s.bond === J.bond, `${J.name}: bond "${s.bond}"`);
      ok(s.coll.length === 0 && s.out.length === 0, `${J.name} solved: no label collision / clipping ${s.coll.concat(s.out).join('; ')}`);
      const head = J.back ? s.kx - 30 : s.w - 30 - s.kx; ok(head >= 30, `${J.name}: headroom past the landing (${Math.round(head)}px)`);
      const hops = await p.evaluate(n => JSON.parse(localStorage.getItem('g3sb-3-14-04') || '{}'), J.name);
      if (W === 1150) await (await p.$(`[data-name="${J.name}"]`)).screenshot({ path: `${SHOTS}m-${J.name}-solved.png` });
    }

    // J4 bar model by drag
    const bar = await p.$('[data-name="candles"]');
    const chips = await bar.$$eval('.bm-chip', cs => cs.map(c => c.textContent));
    ok(chips.length === 3 && chips.includes('tall candle: 2 h 5 min') && chips.includes('?'), 'bar: 3 labels ' + JSON.stringify(chips));
    if (W === 1150) await bar.screenshot({ path: `${SHOTS}m-candles-untouched.png` });
    for (const k of ['w', 'p0', 'p1']) {
      const c = await bar.$(`.bm-chip[data-k="${k}"]`), sl = await bar.$(`.bm-slot[data-k="${k}"]`); await c.scrollIntoViewIfNeeded();
      const cb = await c.boundingBox(), sb = await sl.boundingBox();
      await p.mouse.move(cb.x + cb.width / 2, cb.y + cb.height / 2); await p.mouse.down();
      await p.mouse.move(sb.x + sb.width / 2, sb.y + sb.height / 2, { steps: 10 }); await p.mouse.up(); await p.waitForTimeout(150);
    }
    ok((await bar.$eval('.sb-readout', e => e.textContent)).includes('✓'), 'bar: dragged to a ✓');
    if (W === 1150) await bar.screenshot({ path: `${SHOTS}m-candles-solved.png` });

    // reload restores the dragged routes
    await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(1500);
    await p.evaluate(() => { document.querySelectorAll('.sb-panel').forEach(e => e.style.setProperty('display', 'block', 'important')); document.querySelectorAll('.sb-station').forEach(e => e.classList.add('on')); });
    await p.waitForTimeout(300);
    for (const J of JOBS) ok((await state(p, J.name)).msg === J.say, `${J.name}: reload restores the route`);
    // undo clears the ✓ (then redo)
    await (await p.$('[data-name="oversub"] .tl-undo')).click(); await p.waitForTimeout(120);
    ok(!(await state(p, 'oversub')).msg.startsWith('✓'), 'oversub: undo clears the ✓');
    // overshoot message on the Dion route (after back 1 hour only)
    ok(/Past it by 10 min — now step forward\./.test((await state(p, 'oversub')).msg), 'oversub: over-subtract reads "Past it by 10 min — now step forward."');

    const ov = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    ok(ov <= 1, `no sideways scroll (overflow ${ov}px)`);
    ok(errs.length === 0, `no JS errors${errs.length ? ': ' + errs.join(' | ') : ''}`);
    await p.close();
  }
  await b.close();
  console.log(fails ? `\n${fails} CHECK(S) FAILED` : '\nALL CHECKS PASSED');
  process.exit(fails ? 1 : 0);
})();
