const { chromium } = require('playwright'); const mk = require('./tldrag.js');
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
(async () => { const b = await chromium.launch();
 for (const w of [420, 1150, 1600]) {
  console.log(`\n────────── ${w}px ──────────`);
  const p = await b.newPage({ viewport: { width: w, height: 1800 }, deviceScaleFactor: 1 }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8111/gate1405.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500);
  const drag = mk(p);
  const read = n => p.evaluate(n => { const bx = document.querySelector(`[data-name="${n}"]`), svg = bx.querySelector('svg'), lines = [...svg.querySelectorAll('line')];
   const T = [...svg.querySelectorAll('text')].map(t => { const r = t.getBBox(); return { s: t.textContent, y: +t.getAttribute('y'), x0: r.x, x1: r.x + r.width }; }); const vb = svg.viewBox.baseVal, coll = [];
   for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) if (Math.abs(T[i].y - T[j].y) < 8 && T[i].x0 < T[j].x1 + 1 && T[j].x0 < T[i].x1 + 1) coll.push(T[i].s + ' / ' + T[j].s);
   const hl = T.filter(t => /^\d+:00$/.test(t.s)).sort((a, b) => a.x0 - b.x0); let minGap = 999; for (let i = 1; i < hl.length; i++) minGap = Math.min(minGap, hl[i].x0 - hl[i - 1].x1);
   return { texts: T.map(t => t.s), navy: lines.filter(l => l.getAttribute('stroke') === '#0E1C42').length, bands: svg.querySelectorAll('rect').length, coll, minGap: minGap * svg.getScreenCTM().a,
     out: T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1).map(t => t.s), msg: bx.querySelector('.sb-time-msg').textContent.trim(), hops: JSON.parse(localStorage.getItem('gate1405') || '{}').mods };
  }, n);
  const undoAll = async n => { const bx = await p.$(`[data-name="${n}"]`); for (let i = 0; i < 14; i++) await (await bx.$('.tl-undo')).click(); };
  for (const n of ['F','G','H','I','J','K','L','M']) { const r = await read(n);
   ok(r.coll.length === 0 && r.out.length === 0, `${n} untouched: no collision/clip ${r.coll} ${r.out}`); ok(r.minGap >= 6, `${n}: hour labels ≥6 px apart on screen (${r.minGap === 999 ? '—' : r.minGap.toFixed(1)})`); }
  for (const n of ['G','H','I','K','L']) { const r = await read(n); ok(r.texts.includes('12 midnight') && r.navy === 1 && r.bands === 2, `${n}: midnight marked (tick, label, 2 bands)`);
   const i = r.texts.indexOf('12 midnight'); ok(r.texts[i + 1] === 'p.m.' && r.texts[i + 2] === 'a.m.', `${n}: p.m. left of midnight, a.m. right`); ok(!r.texts.includes('12:00'), `${n}: no bare "12:00" label`); }
  for (const n of ['F','J','M']) { const r = await read(n); const i = r.texts.indexOf('12 noon'); ok(i > -1 && r.texts[i + 1] === 'a.m.' && r.texts[i + 2] === 'p.m.', `${n}: noon still marked a.m.|p.m.`); }
  // routes BY DRAG along the lesson's routes; drag count = hops count
  const route = async (n, offs, wantMsg, wantBond) => { await undoAll(n); for (const o of offs) await drag(n, o); const r = await read(n);
   ok(r.msg === wantMsg, `${n} drag [${offs}] → "${r.msg}"`); ok(r.hops && r.hops[n] && r.hops[n].hops.length === offs.length, `${n}: ${offs.length} drags = ${r.hops && r.hops[n] && r.hops[n].hops.length} hops ${JSON.stringify(r.hops && r.hops[n] && r.hops[n].hops)}`);
   if (wantBond) ok(r.texts.includes(wantBond), `${n}: bond "${wantBond}" (${r.texts.filter(s => s.includes('=')).join(';')})`);
   ok(r.coll.length === 0 && r.out.length === 0, `${n}: no collision after route ${r.coll} ${r.out}`);
   ok(!r.texts.some(s => /^(− )?\d{2,} min$/.test(s) && +s.replace(/\D/g, '') >= 60), `${n}: no hop label of 60+ minutes (${r.texts.filter(s => /min$/.test(s)).join(',')})`); return r; };
  await route('G', [-320, -440, -455], '✓ 7 h 35 min earlier it is 9:45 p.m.', '5 h 20 min + 2 h + 15 min = 7 h 35 min');     // to 12 first
  await route('G', [-420, -455], '✓ 7 h 35 min earlier it is 9:45 p.m.', '7 h + 35 min = 7 h 35 min');                      // hours first (magnet: 7 h from the anchor = 10:20 p.m.)
  await route('I', [-430, -610, -625], '✓ 10 h 25 min earlier it is 8:45 p.m.', '7 h 10 min + 3 h + 15 min = 10 h 25 min');
  await route('H', [-40, -100, -65], '✓ 1 h 5 min earlier it is 11:35 p.m.', '40 + 60 − 35 = 1 h 5 min'.replace('40 + 60 − 35','40 min + 1 h − 35 min'));
  await route('F', [-85, -145, -160], '✓ 2 h 40 min earlier it is 10:45 a.m.', '1 h 25 min + 1 h + 15 min = 2 h 40 min');
  await route('K', [-230], '✓ 3 h 50 min earlier it is 12:00 a.m. (midnight)', null);
  await route('J', [-135], '✓ 2 h 15 min earlier it is 12:00 p.m. (noon)', null);
  await route('L', [80, 200, 215], '✓ 3 h 35 min later it is 2:15 a.m.', '1 h 20 min + 2 h + 15 min = 3 h 35 min');
  await route('M', [50, 85], '✓ 1 h 25 min later it is 1:00 p.m.', '50 + 35 = 1 h 25 min');
  // overshoot is a route (over-subtract across midnight), undo, reload
  await undoAll('H'); await p.waitForTimeout(200); await (await p.$('[data-name="H"] svg')).scrollIntoViewIfNeeded(); await drag('H', -40); let r = await read('H'); ok(/Counted back so far: 40 min · now at 12:00 a\.m\./.test(r.msg), `H at midnight: "${r.msg}"`);
  await drag('H', -100); r = await read('H'); ok(r.msg === 'Past it by 35 min — now step forward.', `H over-subtract past midnight: "${r.msg}"`);
  await drag('H', -65); r = await read('H'); ok(r.msg.startsWith('✓'), 'H: steps forward to land');
  await (await (await p.$('[data-name="H"]')).$('.tl-undo')).click(); r = await read('H'); ok(!r.msg.startsWith('✓'), 'H: undo clears ✓');
  await undoAll('G'); await drag('G', -320); await drag('G', -440); await p.waitForTimeout(300); await p.reload(); await p.waitForTimeout(500); r = await read('G'); ok(/now at 10:00 p\.m\./.test(r.msg), `G: reload restores (${r.msg})`);
  // keyboard still steps one tick
  await undoAll('F'); await (await (await p.$('[data-name="F"]')).$('.tl-knob')).focus(); await p.keyboard.press('ArrowLeft'); r = await read('F'); ok(/Counted back so far: 5 min/.test(r.msg), `F keyboard: one tick (${r.msg})`);
  if (w !== 1600) { await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500); await p.screenshot({ path: `tests/gate1405-untouched-${w}.png`, fullPage: true });
   for (const [n, offs] of [['F',[-85,-145,-160]],['G',[-320,-440,-455]],['H',[-40,-100,-65]],['I',[-430,-610,-625]],['J',[-135]],['K',[-230]],['L',[80,200,215]],['M',[50,85]]]) for (const o of offs) await drag(n, o);
   await p.screenshot({ path: `tests/gate1405-solved-${w}.png`, fullPage: true }); }
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, `no sideways scroll (${sx})`); ok(errs.length === 0, 'no JS errors ' + errs.join('|')); await p.close();
 }
 console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); await b.close(); })();
