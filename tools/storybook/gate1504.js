const { chromium } = require('playwright'); const mk = require('./mdrag.js');
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
const $s = s => '$' + Math.floor(s / 100) + '.' + String(s % 100).padStart(2, '0');
(async () => { const b = await chromium.launch();
 for (const w of [420, 1150, 1600]) {
  console.log(`\n────────── ${w}px ──────────`);
  const p = await b.newPage({ viewport: { width: w, height: 1800 }, deviceScaleFactor: 1 }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8151/gate1504.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500);
  const md = mk(p); let drags = 0; const D = async (...a) => { await md(...a); drags++; };
  const read = async n => { await p.waitForTimeout(170); return p.evaluate(n => { const bx = document.querySelector(`[data-name="${n}"]`), svg = bx.querySelector('svg'), vb = svg.viewBox.baseVal;
    const T = [...svg.querySelectorAll('text')].map(t => { const r = t.getBBox(); return { s: t.textContent, x0: r.x, x1: r.x + r.width, y0: r.y, y1: r.y + r.height }; });
    const coll = []; for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i], c = T[j]; if (a.x0 < c.x1 - 1 && c.x0 < a.x1 - 1 && a.y0 < c.y1 - 1 && c.y0 < a.y1 - 1) coll.push(a.s + ' / ' + c.s); }
    const pr = [...svg.querySelectorAll('.mn-p')].map(g => g.getBBox()); const pc = []; for (let i = 0; i < pr.length; i++) for (let j = i + 1; j < pr.length; j++) { const a = pr[i], c = pr[j]; if (a.x < c.x + c.width - 2 && c.x < a.x + a.width - 2 && a.y < c.y + c.height - 2 && c.y < a.y + a.height - 2) pc.push(i + '/' + j); }
    const st = JSON.parse(localStorage.getItem('gate1504') || '{}'); const m = st.mods && st.mods[n] || {}; const sum = a => (a || []).reduce((t, x) => t + x.v, 0); const job = bx.closest('.sb-job');
    return { msg: bx.querySelector('.sb-readout').textContent.trim(), coll, pc, out: T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1 || t.y1 > vb.height + 1).map(t => t.s), texts: T.map(t => t.s), done: !!(st.jobs && st.jobs[job.dataset.job]), m, left: sum(m.d) + sum(m.c), took: sum(m.pile), d: (m.d || []).map(x => x.v), c: (m.c || []).map(x => x.v) };
  }, n); };
  const HAVE = { S1: 368, S2: 420, S3: 1000, S4: 700, S5: 630 }, TAKE = { S1: 135, S2: 145, S3: 362, S4: 298, S5: 215 };
  for (const n of Object.keys(HAVE)) { const r = await read(n);
    ok(r.coll.length === 0 && r.out.length === 0 && r.pc.length === 0, `${n} untouched: no collision/clip/overlap ${r.coll} ${r.out} ${r.pc}`);
    const L = $s(HAVE[n] - TAKE[n]); ok(!r.texts.some(t => t.includes(L)) && r.msg === '' && !r.done && r.left === HAVE[n], `${n} untouched: what is left (${L}) not shown, no message, mat ${r.left}¢`); }
  // wrong on purpose: a coin in the break ring, too much in the box, a ring with nothing
  await D('S5', 'c', 'v:25', 'r0'); let r = await read('S5'); ok(/for bills/.test(r.msg) && r.left === 630, `S5 coin into break ring bounces: "${r.msg}"`);
  await D('S5', 'd', 'v:500', 'pile'); r = await read('S5'); ok(!r.done && /more than \$2\.15/.test(r.msg), `S5 too much: "${r.msg}"`);
  await D('S5', 'pile', 'v:500', 'd'); r = await read('S5'); ok(r.left === 630 && r.took === 0, 'S5 dragged back down');
  // S1 no break: $1, 25, 10 → 3 drags
  drags = 0; for (const v of [100, 25, 10]) await D('S1', v >= 100 ? 'd' : 'c', 'v:' + v, 'pile');
  r = await read('S1'); ok(r.done && r.took === 135 && r.left === 233 && drags === 3, `S1 no break: ✓ in ${drags} drags ("${r.msg}")`);
  ok(!/\$2\.33|233/.test(r.msg) && !r.texts.some(t => t.includes('$2.33')), 'S1 ✓ does not give what is left');
  // S2 break $1: 1 into ring, then $1 + 25 + 10 + 10 = 5 drags
  drags = 0; await D('S2', 'd', 'v:100', 'r0'); r = await read('S2');
  ok(r.left === 420 && r.d.length === 3 && r.c.filter(v => v === 1).length === 5 && /broke into 100¢/.test(r.msg), `S2 the $1 broke into 100¢ (${r.c.join(',')}) "${r.msg}"`);
  { const q = await read('S2'); ok(q.coll.length === 0 && q.pc.length === 0 && q.out.length === 0, `S2 after break: no collision ${q.coll} ${q.pc} ${q.out}`); }
  for (const v of [100, 25, 10, 10]) await D('S2', v >= 100 ? 'd' : 'c', 'v:' + v, 'pile');
  r = await read('S2'); ok(r.done && r.took === 145 && r.left === 275 && drags === 5, `S2 break $1: ✓ in ${drags} drags`);
  // S3 from $10: break 10 (1), break a $1 (1), take 3 $1 (3), take 25 25 10 1 1 (5) = 10
  drags = 0; await D('S3', 'd', 'v:1000', 'r0'); r = await read('S3'); ok(r.left === 1000 && r.d.length === 6 && /smaller bills/.test(r.msg), `S3 the $10 broke into $5 and five $1 (${r.d.join(',')})`);
  await D('S3', 'd', 'v:100', 'r0'); for (const v of [100, 100, 100, 25, 25, 10, 1, 1]) await D('S3', v >= 100 ? 'd' : 'c', 'v:' + v, 'pile');
  r = await read('S3'); ok(r.done && r.took === 362 && r.left === 638 && drags === 10, `S3 from $10: ✓ in ${drags} drags`);
  // S4 x.98 with the keyboard/tap backup for the break: tap the $1, tap the ring
  { const sv = await p.$('[data-name="S4"] svg'); await sv.scrollIntoViewIfNeeded(); await p.evaluate(() => window.scrollBy(0, 150));
    const bill = await p.evaluate(() => { const g = [...document.querySelectorAll('[data-name="S4"] .mn-p[data-v="100"]')][0].getBoundingClientRect(); return { x: g.x + g.width / 2, y: g.y + g.height / 2 }; });
    await p.mouse.click(bill.x, bill.y); const rr = await (await p.$('[data-name="S4"] .mn-ring rect')).boundingBox(); await p.mouse.click(rr.x + rr.width / 2, rr.y + rr.height - 8); }
  r = await read('S4'); ok(/broke into 100¢/.test(r.msg) && r.left === 700, `S4 tap the $1, tap the ring: broke ("${r.msg}")`);
  drags = 0; for (const v of [100, 25, 25, 10, 10, 10, 10, 5, 1, 1, 1]) await D('S4', v >= 100 ? 'd' : 'c', 'v:' + v, 'pile');
  r = await read('S4'); ok(!r.done && r.took === 198, `S4 coins run short at $1.98: not done (${r.took}¢)`);
  await D('S4', 'd', 'v:500', 'r0'); await D('S4', 'd', 'v:100', 'pile'); r = await read('S4'); ok(r.done && r.took === 298 && r.left === 402, `S4 x.98: ✓ (${r.took}¢ taken)`);
  // S5 finish: break $1, take 100 + 100? have 500,100,25,5 → break 100 (1), take 100 + ... 215 = 100 (bill from $5? no) → break $5 too
  drags = 0; await D('S5', 'd', 'v:500', 'r0'); await D('S5', 'd', 'v:100', 'r0');
  for (const v of [100, 100, 10, 5]) await D('S5', v >= 100 ? 'd' : 'c', 'v:' + v, 'pile');
  r = await read('S5'); ok(r.done && r.took === 215 && r.left === 415 && drags === 6, `S5 break $5 then $1: ✓ in ${drags} drags`);
  for (const n of Object.keys(HAVE)) { const q = await read(n); ok(q.coll.length === 0 && q.pc.length === 0 && q.out.length === 0, `${n} solved: no collision ${q.coll} ${q.pc} ${q.out}`); }
  await p.waitForTimeout(300); await p.reload(); await p.waitForTimeout(500); r = await read('S3'); ok(r.done && /^✓/.test(r.msg) && r.left === 638, 'reload restores S3');
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, `no sideways scroll (${sx})`);
  if (w !== 1600) await p.screenshot({ path: `gate1504-solved-${w}.png`, fullPage: true });
  await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500); if (w !== 1600) await p.screenshot({ path: `gate1504-untouched-${w}.png`, fullPage: true });
  ok(errs.length === 0, 'no JS errors ' + errs.join('|')); await p.close();
 }
 console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); await b.close(); })();
