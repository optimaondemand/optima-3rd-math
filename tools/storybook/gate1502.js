const { chromium } = require('playwright'); const mk = require('./mdrag.js');
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
(async () => { const b = await chromium.launch();
 for (const w of [420, 1150, 1600]) {
  console.log(`\n────────── ${w}px ──────────`);
  const p = await b.newPage({ viewport: { width: w, height: 1800 }, deviceScaleFactor: 1 }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8151/gate1502.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500);
  const md = mk(p); let drags = 0; const D = async (...a) => { await md(...a); drags++; };
  const read = async n => { await p.waitForTimeout(160); return p.evaluate(n => { const bx = document.querySelector(`[data-name="${n}"]`), svg = bx.querySelector('svg'), vb = svg.viewBox.baseVal;
    const T = [...svg.querySelectorAll('text')].map(t => { const r = t.getBBox(); return { s: t.textContent, x0: r.x, x1: r.x + r.width, y0: r.y, y1: r.y + r.height }; });
    const coll = []; for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i], c = T[j]; if (a.x0 < c.x1 - 1 && c.x0 < a.x1 - 1 && a.y0 < c.y1 - 1 && c.y0 < a.y1 - 1) coll.push(a.s + ' / ' + c.s); }
    const pr = [...svg.querySelectorAll('.mn-p')].map(g => g.getBBox()); const pc = []; for (let i = 0; i < pr.length; i++) for (let j = i + 1; j < pr.length; j++) { const a = pr[i], c = pr[j]; if (a.x < c.x + c.width - 2 && c.x < a.x + a.width - 2 && a.y < c.y + c.height - 2 && c.y < a.y + a.height - 2) pc.push(i + '/' + j); }
    const st = JSON.parse(localStorage.getItem('gate1502') || '{}'); const job = bx.closest('.sb-job'); const m = st.mods && st.mods[n] || {}; const sum = a => (a || []).reduce((t, x) => t + x.v, 0);
    return { msg: bx.querySelector('.sb-readout').textContent.trim(), coll, pc, out: T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1).map(t => t.s), texts: T.map(t => t.s), done: !!(st.jobs && st.jobs[job.dataset.job]), m, ring: sum((m.r || [])[0]), tot: sum(m.d) + sum(m.c) + sum((m.r || [])[0]) };
  }, n); };
  const P = { H: 44, I: 682, J: 807, K: 630, L: 700, M: 745, N1: 427, N2: 427 }, TO = { H: 100 };
  for (const n of Object.keys(P)) { const r = await read(n);
    ok(r.coll.length === 0 && r.out.length === 0, `${n} untouched: no collision/clip ${r.coll} ${r.out}`);
    const ch = (TO[n] || 1000) - P[n], chS = '$' + Math.floor(ch / 100) + '.' + String(ch % 100).padStart(2, '0');
    ok(!r.texts.some(s => s.includes(chS) || s.includes(ch % 100 + '¢') && ch % 100 > 0 && !/^\d+¢$/.test(s)) && r.msg === '' && !r.done, `${n} untouched: no change amount shown, no message, not done (${r.texts.find(s => /Start/.test(s))})`);
    ok(r.texts.some(s => /^Start at \$\d+\.\d\d\. Count up to \$\d+\.00\.$/.test(s)), `${n}: start/goal line shown`); ok(n === 'L' ? !r.texts.some(s => /RING/.test(s)) : r.texts.includes('NEXT-DOLLAR RING'), `${n}: ring only when the price has cents`); }
  // wrong on purpose
  await D('I', 'tray', 'v:25', 'r0'); let r = await read('I'); ok(/past the next dollar/.test(r.msg) && r.ring === 0, `I quarter into an 18¢ ring bounces: "${r.msg}"`);
  await D('I', 'tray', 'v:100', 'r0'); r = await read('I'); ok(/Dollars/.test(r.msg), 'I bill into the ring bounces');
  await D('I', 'tray', 'v:5', 'd'); r = await read('I'); ok(/Cents/.test(r.msg), 'I coin on Dollars bounces');
  // routes the step text teaches: ring coins, then $1 bills
  const route = async (n, coins, bills, want) => { drags = 0; for (const v of coins) await D(n, 'tray', 'v:' + v, 'r0'); let q = await read(n);
    if (coins.length) ok(q.texts.some(s => /^NEXT DOLLAR · \$\d+\.00 ✓$/.test(s)), `${n}: ring full shows the next dollar (${q.texts.find(s => /NEXT DOLLAR/.test(s))})`);
    for (const v of bills) await D(n, 'tray', 'v:' + v, 'd'); q = await read(n);
    ok(q.done && /^✓/.test(q.msg) && q.tot === want && drags === coins.length + bills.length, `${n}: ✓ by drag in ${drags} drags, change ${q.tot}¢ — "${q.msg}"`);
    ok(q.coll.length === 0 && q.pc.length === 0 && q.out.length === 0, `${n} solved: no collision ${q.coll} ${q.pc} ${q.out}`); };
  await route('H', [25, 25, 5, 1], [], 56);
  await route('I', [10, 5, 1, 1, 1], [100, 100, 100], 318);
  await route('J', [25, 25, 25, 10, 5, 1, 1, 1], [100], 193);
  await route('K', [25, 25, 10, 10], [100, 100, 100], 370);
  await route('L', [], [100, 100, 100], 300);
  // M ring optional: bills then loose coins, no ring
  drags = 0; for (const v of [100, 100]) await D('M', 'tray', 'v:' + v, 'd'); for (const v of [25, 25, 5]) await D('M', 'tray', 'v:' + v, 'c'); r = await read('M'); ok(r.done && r.tot === 255 && drags === 5, `M ring optional: ✓ with no ring (${r.msg})`);
  // right total without the ring when the ring is required
  drags = 0; for (const v of [25, 25, 10, 10, 1, 1, 1]) await D('N1', 'tray', 'v:' + v, 'c'); for (const v of [100, 100, 100, 100, 100]) await D('N1', 'tray', 'v:' + v, 'd'); r = await read('N1'); ok(!r.done && /fill the next-dollar ring first/.test(r.msg), `N1 right total, ring skipped: nudged ("${r.msg}")`);
  for (let k = 0; k < 7; k++) await D('N1', 'c', 0, 'r0'); r = await read('N1'); ok(r.done, `N1: coins moved into the ring → ✓ (${r.msg})`);
  // over the goal
  await D('N1', 'tray', 'v:100', 'd'); r = await read('N1'); ok(/goes past \$10\.00/.test(r.msg), `N1 over (a finished job stays finished): "${r.msg}"`); await D('N1', 'd', 'v:100', 'tray'); r = await read('N1'); ok(r.done, 'N1 back to ✓ after dragging a bill back');
  // a different way
  for (const v of [25, 25, 10, 10, 1, 1, 1]) await D('N2', 'tray', 'v:' + v, 'r0'); for (const v of [100, 100, 100, 100, 100]) await D('N2', 'tray', 'v:' + v, 'd'); r = await read('N2'); ok(!r.done && /same set/.test(r.msg), `N2 same set refused`);
  await D('N2', 'd', 'v:100', 'tray'); await D('N2', 'd', 'v:100', 'tray'); await D('N2', 'tray', 'v:500', 'd'); await D('N2', 'd', 'v:100', 'tray'); await D('N2', 'd', 'v:100', 'tray'); await D('N2', 'd', 'v:100', 'tray');
  r = await read('N2'); ok(r.done, `N2 a $5 bill instead of five $1 bills → ✓ (${r.msg})`);
  await p.waitForTimeout(300); await p.reload(); await p.waitForTimeout(500); r = await read('I'); ok(r.done && /^✓/.test(r.msg), 'reload restores I');
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, `no sideways scroll (${sx})`);
  if (w !== 1600) await p.screenshot({ path: `gate1502-solved-${w}.png`, fullPage: true });
  await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500); if (w !== 1600) await p.screenshot({ path: `gate1502-untouched-${w}.png`, fullPage: true });
  await (await p.$('[data-name="K"] .mn-p[data-v="25"]')).click(); await (await p.$('[data-name="K"] .mn-ring rect')).click(); r = await read('K'); ok(r.ring === 25, 'tap backup: tap a quarter, tap the ring');
  ok(errs.length === 0, 'no JS errors ' + errs.join('|')); await p.close();
 }
 console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); await b.close(); })();
