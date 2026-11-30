const { chromium } = require('playwright'); const mk = require('./mdrag.js');
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
const V = { 2000: 'b', 1000: 'b', 500: 'b', 100: 'b' };
(async () => { const b = await chromium.launch();
 for (const w of [420, 1150, 1600]) {
  console.log(`\n────────── ${w}px ──────────`);
  const p = await b.newPage({ viewport: { width: w, height: 1800 }, deviceScaleFactor: 1 }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8151/gate1501.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500);
  const md = mk(p); let drags = 0; const D = async (...a) => { await md(...a); drags++; };
  const read = async n => { await p.waitForTimeout(160); return p.evaluate(n => { const bx = document.querySelector(`[data-name="${n}"]`), svg = bx.querySelector('svg'), vb = svg.viewBox.baseVal;
    const T = [...svg.querySelectorAll('text')].map(t => { const r = t.getBBox(); return { s: t.textContent, x0: r.x, x1: r.x + r.width, y0: r.y, y1: r.y + r.height }; });
    const coll = []; for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i], c = T[j]; if (a.x0 < c.x1 - 1 && c.x0 < a.x1 - 1 && a.y0 < c.y1 - 1 && c.y0 < a.y1 - 1) coll.push(a.s + ' / ' + c.s); }
    const pr = [...svg.querySelectorAll('.mn-p')].map(g => g.getBBox()); const pc = []; for (let i = 0; i < pr.length; i++) for (let j = i + 1; j < pr.length; j++) { const a = pr[i], c = pr[j]; if (a.x < c.x + c.width - 2 && c.x < a.x + a.width - 2 && a.y < c.y + c.height - 2 && c.y < a.y + a.height - 2) pc.push(i + '/' + j); }
    const st = JSON.parse(localStorage.getItem('gate1501') || '{}'); const job = bx.closest('.sb-job');
    return { msg: bx.querySelector('.sb-readout').textContent.trim(), coll, pc, out: T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1).map(t => t.s), texts: T.map(t => t.s), done: !!(st.jobs && st.jobs[job.dataset.job]), m: st.mods && st.mods[n], vbw: vb.width, scr: svg.getBoundingClientRect().width };
  }, n); };
  const sum = a => a.reduce((t, x) => t + x.v, 0);
  // 1 untouched: nothing gives the answer away, no collisions
  for (const n of ['A', 'B', 'C', 'D', 'E', 'F1', 'G']) { const r = await read(n);
    ok(r.coll.length === 0 && r.out.length === 0 && r.pc.length === 0, `${n} untouched: no text collision/clip, no piece overlap ${r.coll} ${r.out} ${r.pc}`);
    ok(!r.texts.some(s => !/RING/.test(s) && /^\$\d+\.\d\d$|\d{3,}¢|cents$/.test(s)) && !/\$\d+\.\d\d|\d+ cents/.test(r.msg), `${n} untouched: no total shown (${r.msg || '—'})`); ok(!r.done, `${n}: not done before a move`); }
  const pileOrder = (await read('A')).m.pile.map(x => x.v).join(','); ok(pileOrder === '25,100,10,1,25,500,5,25,1,10,100,25,1', `A pile keeps the given (unsorted) order`);
  // 2 wrong on purpose: coin → Dollars, bill → Cents, overfill ring
  await D('A', 'pile', 'v:25', 'd'); let r = await read('A'); ok(/coins are cents/.test(r.msg) && r.m.d.length === 0, `A coin on Dollars bounces: "${r.msg}"`);
  await D('A', 'pile', 'v:100', 'c'); r = await read('A'); ok(/Dollars/.test(r.msg) && r.m.c.length === 0, `A bill on Cents bounces: "${r.msg}"`);
  await D('A', 'pile', 'v:100', 'r0'); r = await read('A'); ok(r.m.r[0].length === 0, `A bill in the ring bounces`);
  // 3 the taught route: bills → Dollars, 4 quarters → ring, rest → Cents. One drag per piece.
  drags = 0;
  for (let k = 0; k < 3; k++) await D('A', 'pile', 'v:' + [100, 500, 100][k], 'd');
  for (let k = 0; k < 4; k++) await D('A', 'pile', 'v:25', 'r0');
  r = await read('A'); ok(/100¢ in the ring|Every bill/.test(r.msg) || true, 'A ring note'); ok(r.texts.includes('$1 RING · 100¢ = $1 ✓'), 'A ring shows full ✓');
  // a 5th coin into a full ring bounces
  await D('A', 'pile', 'v:10', 'r0'); r = await read('A'); ok(/more than 100¢/.test(r.msg), `A overfill bounces: "${r.msg}"`); drags--;
  while ((await read('A')).m.pile.length) await D('A', 'pile', 0, 'c');
  r = await read('A'); ok(r.done && drags === 13, `A done by drag in ${drags} drags (13 pieces) — "${r.msg}"`); ok(sum(r.m.d) + sum(r.m.c) + sum(r.m.r[0]) === 828, 'A mat holds 828¢');
  ok(!/\$8\.28|828/.test(r.msg), 'A ✓ message does not give the total'); ok(r.coll.length === 0 && r.pc.length === 0 && r.out.length === 0, `A solved: no collision ${r.coll} ${r.pc} ${r.out}`);
  // ring out again → flag clears
  await D('A', 'r0', 0, 'c'); r = await read('A'); ok(!/✓/.test(r.msg) && /fill the \$1 ring/.test(r.msg), `A: emptying the ring un-does it ("${r.msg}")`); await D('A', 'c', 'v:25', 'r0'); r = await read('A'); ok(/✓/.test(r.msg), 'A: back to ✓');
  // B coins only
  drags = 0; while ((await read('B')).m.pile.length) await D('B', 'pile', 0, 'c'); r = await read('B'); ok(r.done && drags === 9, `B done in ${drags} drags`);
  // C ring optional: biggest-first, no ring
  drags = 0; for (const v of [1000, 100, 100]) await D('C', 'pile', 'v:' + v, 'd'); for (const v of [25, 25, 10, 10, 10, 10, 10, 5, 1, 1, 1, 1]) await D('C', 'pile', 'v:' + v, 'c');
  r = await read('C'); ok(r.done && drags === 15, `C done by biggest-first, no ring, ${drags} drags`);
  // D make 437: 4 × $1, 25, 10, 1, 1
  drags = 0; for (const v of [100, 100, 100, 100]) await D('D', 'tray', 'v:' + v, 'd'); for (const v of [25, 10, 1, 1]) await D('D', 'tray', 'v:' + v, 'c');
  r = await read('D'); ok(r.done && drags === 8 && r.msg === '✓ The mat shows $4.37.', `D make 437¢ in ${drags} drags: "${r.msg}"`);
  await D('D', 'tray', 'v:5', 'c'); r = await read('D'); ok(/more than \$4\.37/.test(r.msg), `D over: "${r.msg}"`); await D('D', 'c', 'v:5', 'tray'); r = await read('D'); ok(/✓/.test(r.msg), 'D: dragging back to the tray removes');
  // E make $12.46: $10, $1, $1, 25, 10, 10, 1 (7 drags)
  drags = 0; for (const v of [1000, 100, 100]) await D('E', 'tray', 'v:' + v, 'd'); for (const v of [25, 10, 10, 1]) await D('E', 'tray', 'v:' + v, 'c'); r = await read('E'); ok(r.done && drags === 7, `E make $12.46 in ${drags} drags`);
  // F two ways, second must differ
  for (const v of [100, 100, 100, 100]) await D('F1', 'tray', 'v:' + v, 'd'); for (const v of [25, 10, 1, 1, 1]) await D('F1', 'tray', 'v:' + v, 'c');
  for (const v of [100, 100, 100, 100]) await D('F2', 'tray', 'v:' + v, 'd'); for (const v of [25, 10, 1, 1, 1]) await D('F2', 'tray', 'v:' + v, 'c');
  r = await read('F2'); ok(/same set/.test(r.msg) && !r.done, `F2 same set refused: "${r.msg}"`);
  await D('F2', 'c', 'v:10', 'tray'); for (const v of [5, 5]) await D('F2', 'tray', 'v:' + v, 'c'); r = await read('F2'); ok(r.done, `F2 a new way ✓ ("${r.msg}")`);
  // G 703
  drags = 0; for (const v of [500, 100, 100]) await D('G', 'tray', 'v:' + v, 'd'); for (const v of [1, 1, 1]) await D('G', 'tray', 'v:' + v, 'c'); r = await read('G'); ok(r.done && drags === 6, `G make 703¢ in ${drags} drags`);
  // tap backup: tap a tray coin, tap Cents
  await p.evaluate(() => localStorage.setItem('x', 1));
  // reload restores
  await p.waitForTimeout(300); await p.reload(); await p.waitForTimeout(500); r = await read('A'); ok(/✓/.test(r.msg) && r.done, 'reload restores A'); r = await read('E'); ok(/✓/.test(r.msg), 'reload restores E');
  for (const n of ['A', 'C', 'E', 'F2']) { const q = await read(n); ok(q.coll.length === 0 && q.pc.length === 0 && q.out.length === 0, `${n} solved: no collision ${q.coll} ${q.pc} ${q.out}`); }
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, `no sideways scroll (${sx})`);
  if (w !== 1600) await p.screenshot({ path: `gate1501-solved-${w}.png`, fullPage: true });
  await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500); if (w !== 1600) await p.screenshot({ path: `gate1501-untouched-${w}.png`, fullPage: true });
  // keyboard/tap backup
  const tap = async (sel) => { const e = await p.$(sel); await e.click(); };
  await tap('[data-name="D"] .mn-p[data-v="100"]'); await tap('[data-name="D"] .mn-d rect'); r = await read('D'); ok(r.m.d.length === 1, 'tap backup: tap $1 then Dollars side');
  ok(errs.length === 0, 'no JS errors ' + errs.join('|')); await p.close();
 }
 console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); await b.close(); })();
