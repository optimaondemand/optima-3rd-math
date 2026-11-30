const { chromium } = require('playwright'); const mk = require('./mdrag.js');
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
// does a set of coins hold a subset worth exactly 100? (the regroup must be possible by hand)
const can100 = cs => { const s = new Set([0]); for (const c of cs) for (const v of [...s]) if (v + c <= 100) s.add(v + c); return s.has(100); };
(async () => { const b = await chromium.launch();
 for (const w of [420, 1150, 1600]) {
  console.log(`\n────────── ${w}px ──────────`);
  const p = await b.newPage({ viewport: { width: w, height: 1800 }, deviceScaleFactor: 1 }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8151/gate1503.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500);
  const md = mk(p); let drags = 0; const D = async (...a) => { await md(...a); drags++; };
  const ringDrag = async (n, to = 'd') => { const r = await p.evaluate(([n, to]) => { const svg = document.querySelector(`[data-name="${n}"] svg`); const a = svg.querySelector('.mn-ring rect').getBoundingClientRect(), z = svg.querySelector(to === 'd' ? '.mn-d rect' : '.mn-pile rect').getBoundingClientRect(); return { x: a.x + 20, y: a.y + 8, tx: z.x + z.width - 20, ty: z.y + z.height - 12 }; }, [n, to]);
    await p.mouse.move(r.x, r.y); await p.mouse.down(); await p.mouse.move((r.x + r.tx) / 2, (r.y + r.ty) / 2, { steps: 4 }); await p.mouse.move(r.tx, r.ty, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(80); drags++; };
  const read = async n => { await p.waitForTimeout(170); return p.evaluate(n => { const bx = document.querySelector(`[data-name="${n}"]`), svg = bx.querySelector('svg'), vb = svg.viewBox.baseVal;
    const T = [...svg.querySelectorAll('text')].map(t => { const r = t.getBBox(); return { s: t.textContent, x0: r.x, x1: r.x + r.width, y0: r.y, y1: r.y + r.height }; });
    const coll = []; for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i], c = T[j]; if (a.x0 < c.x1 - 1 && c.x0 < a.x1 - 1 && a.y0 < c.y1 - 1 && c.y0 < a.y1 - 1) coll.push(a.s + ' / ' + c.s); }
    const pr = [...svg.querySelectorAll('.mn-p')].map(g => g.getBBox()); const pc = []; for (let i = 0; i < pr.length; i++) for (let j = i + 1; j < pr.length; j++) { const a = pr[i], c = pr[j]; if (a.x < c.x + c.width - 2 && c.x < a.x + a.width - 2 && a.y < c.y + c.height - 2 && c.y < a.y + a.height - 2) pc.push(i + '/' + j); }
    const st = JSON.parse(localStorage.getItem('gate1503') || '{}'); const m = st.mods && st.mods[n] || {}; const sum = a => (a || []).reduce((t, x) => t + x.v, 0); const job = bx.closest('.sb-job');
    return { msg: bx.querySelector('.sb-readout').textContent.trim(), coll, pc, out: T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1).map(t => t.s), texts: T.map(t => t.s), done: !!(st.jobs && st.jobs[job.dataset.job]), m, tot: sum(m.d) + sum(m.c) + sum((m.r || [])[0]), d: (m.d || []).map(x => x.v), c: sum(m.c), ring: sum((m.r || [])[0]), t: m.t || 0, pile: (m.pile || []).length };
  }, n); };
  const SUM = { P1: 537, P2: 415, P3: 520, P4: 420, P5: 1115 };
  // data check: every add job's coins can make exactly 100¢ when the cents reach 100
  for (const [n, a, bb] of await p.evaluate(() => [...document.querySelectorAll('[data-do="add"]')].map(x => [x.dataset.name, x.dataset.apieces, x.dataset.bpieces]))) {
    const cs = (a + ',' + bb).split(',').map(Number).filter(v => v < 100), cents = cs.reduce((x, y) => x + y, 0); ok(cents < 100 || can100(cs), `${n}: the coins (${cents}¢) can make exactly 100¢ for the trade`); }
  for (const n of Object.keys(SUM)) { const r = await read(n);
    ok(r.coll.length === 0 && r.out.length === 0 && r.pc.length === 0, `${n} untouched: no collision/clip/overlap ${r.coll} ${r.out} ${r.pc}`);
    const s = SUM[n], sS = '$' + Math.floor(s / 100) + '.' + String(s % 100).padStart(2, '0'); ok(!r.texts.some(t => t.includes(sS)) && r.msg === '' && !r.done, `${n} untouched: the sum ${sS} is not shown, no message, not done`); }
  // wrong on purpose: coin to Dollars, bill into ring, not-full ring cannot be dragged
  await D('P2', 'pile', 'v:25', 'd'); let r = await read('P2'); ok(/fill the \$1 ring/.test(r.msg) && r.pile === 4, `P2 coin on Dollars bounces: "${r.msg}"`);
  await D('P2', 'pile', 'v:100', 'r0'); r = await read('P2'); ok(/Dollars/.test(r.msg) && r.ring === 0, 'P2 bill into the ring bounces');
  await D('P2', 'c', 'v:25', 'r0'); await ringDrag('P2'); r = await read('P2'); ok(r.t === 0 && r.ring === 25, 'P2 a ring that is not full does not trade');
  await D('P2', 'r0', 0, 'c'); drags = 0;
  // P1 no regroup: 9 pile drags
  for (let k = 0; k < 9; k++) await D('P1', 'pile', 0, (await read('P1')).m.pile[0].v >= 100 ? 'd' : 'c');
  r = await read('P1'); ok(r.done && r.tot === 537 && r.t === 0 && drags === 9, `P1 no regroup: ✓ in ${drags} drags, mat ${r.tot}¢ ("${r.msg}")`);
  // P2 regroup: 4 pile drags, 4 quarters into the ring (3 from the mat + 1 from the pile), drag the ring: 9
  drags = 0; for (const [v, to] of [[100, 'd'], [25, 'c'], [10, 'c'], [5, 'c']]) await D('P2', 'pile', 'v:' + v, to);
  r = await read('P2'); ok(!r.done && /100¢ or more/.test(r.msg), `P2 cents ≥ 100 not done: "${r.msg}"`);
  for (let k = 0; k < 4; k++) await D('P2', 'c', 'v:25', 'r0'); r = await read('P2'); ok(r.texts.includes('100¢ = $1 · DRAG ME TO DOLLARS') && /Drag it to the/.test(r.msg), `P2 full ring asks to be traded`);
  await ringDrag('P2'); r = await read('P2'); ok(r.done && r.t === 1 && r.tot === 415 && r.d.length === 4 && r.c === 15 && drags === 9, `P2 traded by drag: ✓ in ${drags} drags, $ bills ${r.d.length}, ${r.c}¢ left ("${r.msg}")`);
  ok(!/\$4\.15|415/.test(r.msg), 'P2 ✓ does not give the sum');
  // P3 x.99: 4 pile, ring 3Q 2D 5P (10), trade (1) = 15
  drags = 0; for (const [v, to] of [[100, 'd'], [10, 'c'], [10, 'c'], [1, 'c']]) await D('P3', 'pile', 'v:' + v, to);
  for (const v of [25, 25, 25, 10, 10, 1, 1, 1, 1, 1]) await D('P3', 'c', 'v:' + v, 'r0'); await ringDrag('P3'); r = await read('P3');
  ok(r.done && r.t === 1 && r.tot === 520 && r.c === 20 && drags === 15, `P3 x.99 regroup: ✓ in ${drags} drags, ${r.c}¢ left`);
  // P4 three prices: 8 pile, ring Q Q Q D D N? → 25+25+25+10+10+5 = 100 (6), trade = 15
  drags = 0; for (let k = 0; k < 8; k++) await D('P4', 'pile', 0, (await read('P4')).m.pile[0].v >= 100 ? 'd' : 'c');
  for (const v of [25, 25, 25, 10, 10, 5]) await D('P4', 'c', 'v:' + v, 'r0'); await ringDrag('P4'); r = await read('P4'); ok(r.done && r.tot === 420 && r.c === 20 && drags === 15, `P4 three prices: ✓ in ${drags} drags`);
  // P5 over $10 + keyboard/tap trade
  for (let k = 0; k < 6; k++) await D('P5', 'pile', 0, (await read('P5')).m.pile[0].v >= 100 ? 'd' : 'c');
  for (const v of [25, 25, 25, 25]) await D('P5', 'c', 'v:' + v, 'r0');
  { await (await p.$('[data-name="P5"] .mn-ring rect')).scrollIntoViewIfNeeded(); await p.evaluate(() => window.scrollBy(0, 200)); const rr = await (await p.$('[data-name="P5"] .mn-ring rect')).boundingBox(); await p.mouse.click(rr.x + rr.width / 2, rr.y + rr.height - 7); const tapMsg = await p.evaluate(() => document.querySelector('[data-name="P5"] .sb-readout').textContent); ok(/Now tap the Dollars/.test(tapMsg), `P5 tap the ring: "${tapMsg}"`); const dd = await (await p.$('[data-name="P5"] .mn-d rect')).boundingBox(); await p.mouse.click(dd.x + dd.width - 12, dd.y + dd.height - 8); } r = await read('P5'); ok(r.done && r.t === 1 && r.tot === 1115, `P5 tap the ring, tap Dollars: traded ✓ (${r.msg})`);
  for (const n of ['P1', 'P2', 'P3', 'P4', 'P5']) { const q = await read(n); ok(q.coll.length === 0 && q.pc.length === 0 && q.out.length === 0, `${n} solved: no collision ${q.coll} ${q.pc} ${q.out}`); }
  await p.waitForTimeout(300); await p.reload(); await p.waitForTimeout(500); r = await read('P2'); ok(r.done && /^✓/.test(r.msg), 'reload restores P2');
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, `no sideways scroll (${sx})`);
  if (w !== 1600) await p.screenshot({ path: `gate1503-solved-${w}.png`, fullPage: true });
  await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500); if (w !== 1600) await p.screenshot({ path: `gate1503-untouched-${w}.png`, fullPage: true });
  ok(errs.length === 0, 'no JS errors ' + errs.join('|')); await p.close();
 }
 console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); await b.close(); })();
