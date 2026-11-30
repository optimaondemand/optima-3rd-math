const { chromium } = require('playwright');
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
(async () => {
 const b = await chromium.launch();
 for (const w of [420, 1150, 1600]) {
  console.log(`\n────────── ${w}px ──────────`);
  const p = await b.newPage({ viewport: { width: w, height: 1800 }, deviceScaleFactor: w === 420 ? 2 : 1 });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8111/gate.html'); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500);
  const box = n => p.$(`[data-name="${n}"]`);
  const read = n => p.evaluate(n => {
   const bx = document.querySelector(`[data-name="${n}"]`), svg = bx.querySelector('svg'), lines = [...svg.querySelectorAll('line')];
   const T = [...svg.querySelectorAll('text')].map(t => { const r = t.getBBox(); return { s: t.textContent, y: +t.getAttribute('y'), x0: r.x, x1: r.x + r.width }; });
   const vb = svg.viewBox.baseVal; let coll = [];
   for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) if (T[i].y === T[j].y && T[i].x0 < T[j].x1 && T[j].x0 < T[i].x1) coll.push(T[i].s + ' / ' + T[j].s);
   const out = T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1).map(t => t.s);
   const knob = svg.querySelector('.tl-knob circle:last-child');
   return { texts: T.map(t => t.s), hourTicks: lines.filter(l => l.getAttribute('stroke-width') === '2.5').length,
     noon: lines.filter(l => l.getAttribute('stroke') === '#0E1C42').length, bands: svg.querySelectorAll('rect').length, coll, out,
     msg: bx.querySelector('.sb-time-msg').textContent.trim(), btns: [...bx.querySelectorAll('button')].map(x => x.textContent),
     kx: knob ? +knob.getAttribute('cx') : null, w: vb.width, done: !!bx.closest('.sb-job') && bx.closest('.sb-job').querySelector('[data-mod]') && document.querySelector(`[data-name="${n}"]`).closest('.sb-job').dataset };
  }, n);
  const press = async (n, cls) => { const bx = await box(n); for (const c of cls) { await (await bx.$('.' + c)).click(); await p.waitForTimeout(60); } };
  const undoAll = async n => { const bx = await box(n); for (let i = 0; i < 12; i++) await (await bx.$('.tl-undo')).click(); };
  // untouched
  for (const n of ['A','B','C','D','E']) {
   const r = await read(n); console.log(`  ${n} untouched: hourTicks=${r.hourTicks} noon=${r.noon} bands=${r.bands} msg="${r.msg}"\n     labels ${JSON.stringify(r.texts)}`);
   ok(r.coll.length === 0, `${n}: no label collision ${r.coll.join('; ')}`); ok(r.out.length === 0, `${n}: no label outside the box ${r.out}`);
   ok(r.hourTicks >= 1, `${n}: hour ticks present (${r.hourTicks})`); ok(!/Past it/.test(r.msg), `${n}: no overshoot message before a press`);
  }
  const rB = await read('B'), rE = await read('E'), rD = await read('D');
  ok(rB.texts.includes('end 3:00 p.m.') && !rB.texts.some(s => s.startsWith('start')), 'B: anchor labelled "end 3:00 p.m."');
  ok(rB.kx > rB.w - 40, 'B: anchor/now marker at the right-hand end');
  ok(JSON.stringify(rB.btns) === JSON.stringify(['−1 hour','make the previous hour','−30 min','−10 min','−5 min','−1 min','+10 min','+5 min','↩ undo']), 'B: backward button set ' + JSON.stringify(rB.btns));
  ok(JSON.stringify((await read('A')).btns) === JSON.stringify(['+1 hour','make the next hour','+30 min','+10 min','+5 min','+1 min','−10 min','−5 min','↩ undo']), 'A: forward button set unchanged');
  ok(rE.noon === 1 && rE.bands === 2, 'E: noon marked, two day bands, backward across noon');
  ok(rE.texts.indexOf('a.m.') > -1 && rE.texts.indexOf('p.m.') > -1, 'E: a.m. on the left, p.m. on the right');
  ok(rD.noon === 1, 'D: forward long span still marks noon');
  // routes
  const route = async (n, cls, wantMsg, wantBond, presses) => {
   await undoAll(n); await press(n, cls); const r = await read(n);
   ok(r.msg === wantMsg, `${n} [${cls.join(',')}] ${presses} presses → "${r.msg}"`);
   if (wantBond) ok(r.texts.includes(wantBond), `${n}: bond reads "${wantBond}"  (labels ${JSON.stringify(r.texts.filter(s => s.includes('=')))})`);
   ok(r.coll.length === 0, `${n}: no label collision after route ${r.coll.join('; ')}`);
   const head = n === 'A' || n === 'D' ? r.w - 30 - r.kx : r.kx - 30; ok(head >= 40, `${n}: headroom past the landing (${Math.round(head)}px)`);
   return r;
  };
  await route('C', ['tl-bh','tl-10'], '✓ 50 min earlier it is 3:35 p.m.', '1 h − 10 min = 50 min', 2);              // Dion: over-subtract, add back
  await route('C', ['tl-prev','tl-b10','tl-b10','tl-b5'], '✓ 50 min earlier it is 3:35 p.m.', '25 + 20 + 5 = 50 min', 4); // make the previous hour, then the rest
  await route('B', ['tl-bh','tl-b30','tl-b10'], '✓ 1 h 40 min earlier it is 1:20 p.m.', '1 h + 30 min + 10 min = 1 h 40 min', 3); // Emma: split
  await route('B', ['tl-bh','tl-bh','tl-10','tl-10'], '✓ 1 h 40 min earlier it is 1:20 p.m.', '2 h − 20 min = 1 h 40 min', 4);   // Dion
  await route('E', ['tl-prev','tl-bh','tl-bh','tl-bh','tl-bh','tl-b5'], '✓ 4 h 10 min earlier it is 8:55 a.m.', null, 6);
  await route('A', ['tl-h','tl-h','tl-10','tl-5'], '✓ 2 h 15 min later it is 11:35 a.m.', '2 h + 10 min + 5 min = 2 h 15 min', 4);
  // backward overshoot, refusal, undo
  await undoAll('C'); await press('C', ['tl-bh']); let r = await read('C');
  ok(r.msg === 'Past it by 10 min — now step forward.', `C overshoot: "${r.msg}"`);
  await press('C', ['tl-bh']); r = await read('C'); ok(/runs off the line/.test(r.msg), `C: hop off the line refused: "${r.msg}"`);
  await press('C', ['tl-10']); r = await read('C'); ok(r.msg.startsWith('✓'), 'C: still lands after a refused hop');
  await press('C', ['tl-undo']); r = await read('C'); ok(!r.msg.startsWith('✓'), 'C: undo clears the ✓');
  // drag: commit on release only
  await undoAll('C'); const kn = await (await box('C')).$('.tl-knob'); const kb = await kn.boundingBox();
  const svgB = await (await (await box('C')).$('svg')).boundingBox();
  const pxPerMin = (svgB.width - 60 * svgB.width / (await read('C')).w) / 105;
  await p.mouse.move(kb.x + kb.width / 2, kb.y + kb.height / 2); await p.mouse.down();
  await p.mouse.move(kb.x + kb.width / 2 - 50 * pxPerMin, kb.y + kb.height / 2, { steps: 8 });
  r = await read('C'); ok(!r.msg.startsWith('✓'), `C drag: no ✓ while still holding ("${r.msg}")`);
  await p.mouse.up(); await p.waitForTimeout(150); r = await read('C');
  ok(r.msg === '✓ 50 min earlier it is 3:35 p.m.', `C drag release lands: "${r.msg}"`);
  const hops = await p.evaluate(() => JSON.parse(localStorage.getItem('gate1404') || '{}').mods);
  ok(hops && hops.C && hops.C.hops.length === 1 && hops.C.hops[0] === -50, 'C drag commits ONE hop of −50 ' + JSON.stringify(hops && hops.C));
  await press('C', ['tl-undo']); r = await read('C'); ok(!r.msg.startsWith('✓'), 'C: undo reverses the drag');
  // keyboard
  await undoAll('A'); await (await (await box('A')).$('.tl-knob')).focus(); await p.keyboard.press('ArrowRight'); await p.keyboard.press('ArrowRight');
  r = await read('A'); ok(/Elapsed so far: 10 min/.test(r.msg), `A keyboard: two arrow presses = 10 min ("${r.msg}")`);
  // reload restores
  await undoAll('B'); await press('B', ['tl-bh','tl-b30','tl-b10']); await p.waitForTimeout(300); await p.reload(); await p.waitForTimeout(500);
  r = await read('B'); ok(r.msg.startsWith('✓ 1 h 40 min earlier'), 'B: reload restores the route');
  // fresh screenshots: untouched and solved
  if (w === 420 || w === 1150) {
   await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(500);
   await p.screenshot({ path: `/home/claude/g3sb/tests/gate1404-untouched-${w}.png`, fullPage: true });
   await press('B', ['tl-bh','tl-bh','tl-10','tl-10']); await press('C', ['tl-prev','tl-b10','tl-b10','tl-b5']); await press('E', ['tl-prev','tl-bh','tl-bh','tl-bh','tl-bh','tl-b5']); await press('A', ['tl-h','tl-h','tl-10','tl-5']); await press('D', ['tl-next','tl-h','tl-h','tl-h','tl-10']);
   await p.screenshot({ path: `/home/claude/g3sb/tests/gate1404-solved-${w}.png`, fullPage: true });
  }
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, `no sideways scroll (${sx})`);
  ok(errs.length === 0, 'no JS errors ' + errs.join(' | ')); await p.close();
 }
 console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); await b.close();
})();
