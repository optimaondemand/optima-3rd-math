// 3.14.05 playthrough: every timeline job driven by DRAGGING the marker along the route the step text teaches.
// node test1405.js   (serve /home/claude/g3sb/build on :8114)
const { chromium } = require('playwright');
const URL = 'http://localhost:8114/g3-storybook-preview-3-14-05.html';
const SHOTS = '/home/claude/g3sb/tests/';
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };

// name, direction, target (min), drag waypoints (signed minutes from the anchor), the ✓ line, the bond, drags claimed by the step
const JOBS = [
  { name: 'think',  back: 1, tgt: 230, x12: '12 midnight', way: [-155, -215, -230], say: '✓ 3 h 50 min earlier it is 10:45 p.m.', bond: '2 h 35 min + 1 h + 15 min = 3 h 50 min' },
  { name: 'market', back: 1, tgt: 330, x12: '12 noon',     way: [-135, -315, -330], say: '✓ 5 h 30 min earlier it is 8:45 a.m.',  bond: '2 h 15 min + 3 h + 15 min = 5 h 30 min' },
  { name: 'boat',   back: 0, tgt: 185, x12: '12 noon',     way: [55, 175, 185],     say: '✓ 3 h 5 min later it is 2:10 p.m.',     bond: '55 min + 2 h + 10 min = 3 h 5 min' },
  { name: 'bread',  back: 0, tgt: 125, x12: '12 noon',     way: [55, 125],          say: '✓ 2 h 5 min later it is 1:25 p.m.',     bond: '55 min + 1 h 10 min = 2 h 5 min' },
  { name: 'chess',  back: 0, tgt: 70,  x12: '12 noon',     way: [5, 70],            say: '✓ 1 h 10 min later it is 1:05 p.m.',    bond: '5 min + 1 h 5 min = 1 h 10 min' },
  { name: 'own',    back: 1, tgt: 395, x12: '12 midnight', way: [-290, -350, -395], say: '✓ 6 h 35 min earlier it is 10:15 p.m.', bond: '4 h 50 min + 1 h + 45 min = 6 h 35 min' },
  { name: 'milo',   back: 0, tgt: 170, x12: '12 noon',     way: [50, 170],          say: '✓ 2 h 50 min later it is 2:00 p.m.',    bond: '50 min + 2 h = 2 h 50 min' },
  { name: 'prove',  back: 0, tgt: 330, x12: '12 noon',     way: [195, 315, 330],    say: '✓ 5 h 30 min later it is 2:15 p.m.',    bond: '3 h 15 min + 2 h + 15 min = 5 h 30 min' },
  { name: 'bonus',  back: 1, tgt: 220, x12: '12 noon',     way: [-180, -220],       say: '✓ 3 h 40 min earlier it is 9:30 a.m.',  bond: '3 h + 40 min = 3 h 40 min' },
];
// the other routes the page offers (own: hours first, over-subtract) — driven by drag too
const ALT = [
  { name: 'own', way: [-360, -395], bond: '6 h + 35 min = 6 h 35 min' },
  { name: 'own', way: [-420, -395], bond: '7 h − 25 min = 6 h 35 min' },
  { name: 'think', way: [-180, -230], bond: '3 h + 50 min = 3 h 50 min' },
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
    twelves: T.filter(t => /^12 (noon|midnight)$/.test(t.s)).map(t => t.s), hourTicks: [...svg.querySelectorAll('line')].filter(l => l.getAttribute('stroke-width') === '2.5').length };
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
    ok(await p.evaluate(() => document.querySelectorAll('[data-mod]').length) === 10, '10 models on the page (9 time lines + 1 bar model)');
    ok(await p.evaluate(() => [...document.querySelectorAll('[data-mod]')].every(m => m.children.length > 0)), 'every model initialised');

    for (const J of JOBS) {
      let s = await state(p, J.name);
      ok(s.twelves.length === 1 && s.twelves[0] === J.x12, `${J.name}: line crosses ${J.x12}, marked before a move (${s.twelves})`);
      ok(s.hourTicks >= 1, `${J.name}: hour ticks drawn (${s.hourTicks})`);
      ok(s.coll.length === 0 && s.out.length === 0, `${J.name} untouched: no label collision / clipping ${s.coll.concat(s.out).join('; ')}`);
      ok(!/Past it|✓/.test(s.msg), `${J.name} untouched: no verdict before a move ("${s.msg}")`);
      ok(J.back ? s.texts.some(t => t.startsWith('end ')) : s.texts.some(t => t.startsWith('start ')), `${J.name}: anchor labelled ${J.back ? 'end' : 'start'}`);
      if (W !== 1600) await (await p.$(`[data-name="${J.name}"]`)).screenshot({ path: `${SHOTS}m${W}-${J.name}-untouched.png` });
      let from = 0;
      for (const to of J.way) { await drag(p, J.name, J, from, to); from = to; }
      const hl = await p.evaluate(n => (JSON.parse(localStorage.getItem('g3sb-3-14-05') || '{}').mods || {})[n], J.name);
      ok(hl && hl.hops.length === J.way.length, `${J.name}: ${J.way.length} drags = ${hl && hl.hops.length} hops ${JSON.stringify(hl && hl.hops)}`);
      s = await state(p, J.name);
      ok(s.msg === J.say, `${J.name}: ${J.way.length} drags land — "${s.msg}"`);
      ok(s.bond === J.bond, `${J.name}: bond "${s.bond}"`);
      ok(s.coll.length === 0 && s.out.length === 0, `${J.name} solved: no label collision / clipping ${s.coll.concat(s.out).join('; ')}`);
      const head = J.back ? s.kx - 30 : s.w - 30 - s.kx; ok(head >= 30, `${J.name}: headroom past the landing (${Math.round(head)}px)`);
      if (W !== 1600) await (await p.$(`[data-name="${J.name}"]`)).screenshot({ path: `${SHOTS}m${W}-${J.name}-solved.png` });
    }

    // J4 bar model by drag
    const bar = await p.$('[data-name="clubs"]');
    const chips = await bar.$$eval('.bm-chip', cs => cs.map(c => c.textContent));
    ok(chips.length === 3 && chips.includes('chess club: 1 h 10 min') && chips.includes('?'), 'bar: 3 labels ' + JSON.stringify(chips));
    if (W !== 1600) await bar.screenshot({ path: `${SHOTS}m${W}-clubs-untouched.png` });
    for (const k of ['w', 'p0', 'p1']) {
      const c = await bar.$(`.bm-chip[data-k="${k}"]`), sl = await bar.$(`.bm-slot[data-k="${k}"]`); await c.scrollIntoViewIfNeeded();
      const cb = await c.boundingBox(), sb = await sl.boundingBox();
      await p.mouse.move(cb.x + cb.width / 2, cb.y + cb.height / 2); await p.mouse.down();
      await p.mouse.move(sb.x + sb.width / 2, sb.y + sb.height / 2, { steps: 10 }); await p.mouse.up(); await p.waitForTimeout(150);
    }
    ok((await bar.$eval('.sb-readout', e => e.textContent)).includes('✓'), 'bar: dragged to a ✓');
    if (W !== 1600) await bar.screenshot({ path: `${SHOTS}m${W}-clubs-solved.png` });

    // reload restores the dragged routes
    await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(1500);
    await p.evaluate(() => { document.querySelectorAll('.sb-panel').forEach(e => e.style.setProperty('display', 'block', 'important')); document.querySelectorAll('.sb-station').forEach(e => e.classList.add('on')); });
    await p.waitForTimeout(300);
    for (const J of JOBS) ok((await state(p, J.name)).msg === J.say, `${J.name}: reload restores the route`);
    // the other routes, by drag, after undoing
    for (const A of ALT) {
      const J = JOBS.find(j => j.name === A.name);
      for (let i = 0; i < 6; i++) await (await p.$(`[data-name="${A.name}"] .tl-undo`)).click();
      let from = 0; for (const to of A.way) { await drag(p, A.name, J, from, to); from = to; }
      const s = await state(p, A.name); ok(s.msg === J.say && s.bond === A.bond, `${A.name} alt route [${A.way}] → "${s.msg}" bond "${s.bond}"`);
      ok(s.coll.length === 0 && s.out.length === 0, `${A.name} alt: no label collision ${s.coll}`);
    }
    // undo clears the ✓; the over-subtract step reads past-it
    await (await p.$('[data-name="own"] .tl-undo')).click(); await p.waitForTimeout(120);
    const so = await state(p, 'own'); ok(!so.msg.startsWith('✓'), 'own: undo clears the ✓');
    ok(/Past it by 25 min — now step forward\./.test(so.msg), `own: over-subtract reads "${so.msg}"`);
    const ov = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    ok(ov <= 1, `no sideways scroll (overflow ${ov}px)`);
    ok(errs.length === 0, `no JS errors${errs.length ? ': ' + errs.join(' | ') : ''}`);
    await p.close();
  }
  await b.close();
  console.log(fails ? `\n${fails} CHECK(S) FAILED` : '\nALL CHECKS PASSED');
  process.exit(fails ? 1 : 0);
})();
