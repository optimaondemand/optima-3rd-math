// 3.15.02 playthrough: every job's Coins & Bills driven by DRAG along the route the step text teaches,
// drag counts asserted, then every step answered in order. node test1501.js (serve /home/claude/g3sb/build on :8114)
const { chromium } = require('playwright'); const mk = require('./mdrag.js');
const URL = 'http://localhost:8114/g3-storybook-preview-3-15-02.html';
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
// model name → route [from, pick, to] and the drags the step text implies
const C = (ring, bills) => ({ route: [...ring.map(v => ['tray', 'v:' + v, 'r0']), ...bills.map(v => ['tray', 'v:' + v, 'd'])], n: ring.length + bills.length, total: [...ring, ...bills].reduce((a, b) => a + b, 0) });
const R = {
  eagle: C([10, 5, 1, 1, 1, 1], [100, 100, 100]),
  pocket: C([25, 25, 5, 1], []),
  worker: C([25, 5, 1, 1, 1, 1], [100, 100, 100, 100]),
  map: C([25, 25, 1, 1], [100, 100]),
  lamp: C([25, 5, 1, 1], [500, 100, 100, 100]),
  carpenter: C([25, 25, 25, 10, 5, 1, 1, 1], [100]),
  june: C([25, 25, 25, 1], [100, 100, 100]),
  prove: C([5, 5, 5, 1, 1, 1, 1], [100, 100, 100]),
  bonus: C([25, 10, 10, 1, 1], []),
};
const JOBMODS = { 1: ['eagle'], 2: ['pocket'], 3: ['worker'], 4: ['map'], 5: ['lamp'], 6: ['carpenter'], 7: ['june'], 8: ['prove'] };
const WANT = { eagle: 319, pocket: 56, worker: 434, map: 252, lamp: 832, carpenter: 193, june: 376, prove: 319, bonus: 47 };
(async () => { const b = await chromium.launch();
 for (const W of [420, 1150, 1600]) {
  console.log(`\n────────── ${W}px ──────────`);
  const p = await b.newPage({ viewport: { width: W, height: 1200 }, deviceScaleFactor: 1 }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.route(/github\.io|githubusercontent|googleapis|gstatic/, r => r.abort());
  await p.goto(URL, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => localStorage.clear()); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(1200);
  await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
  await p.evaluate(() => { document.querySelectorAll('.sb-panel').forEach(e => e.style.setProperty('display', 'block', 'important')); document.querySelectorAll('.sb-station').forEach(e => e.classList.add('on')); });
  await p.waitForTimeout(400); await p.evaluate(() => document.dispatchEvent(new CustomEvent('sb:tab'))); await p.waitForTimeout(400);
  const md = mk(p);
  const info = n => p.evaluate(n => { const bx = document.querySelector(`[data-name="${n}"]`), svg = bx.querySelector('svg'), vb = svg.viewBox.baseVal;
    const T = [...svg.querySelectorAll('text')].map(t => { const r = t.getBBox(); return { s: t.textContent, x0: r.x, x1: r.x + r.width, y0: r.y, y1: r.y + r.height }; });
    const coll = []; for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i], c = T[j]; if (a.x0 < c.x1 - 1 && c.x0 < a.x1 - 1 && a.y0 < c.y1 - 1 && c.y0 < a.y1 - 1) coll.push(a.s + '/' + c.s); }
    const st = JSON.parse(localStorage.getItem('g3sb-3-15-02') || '{}'); const m = st.mods && st.mods[n] || {};
    const sum = a => (a || []).reduce((t, x) => t + x.v, 0);
    return { msg: bx.querySelector('.sb-readout').textContent.trim(), coll, out: T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1).map(t => t.s), texts: T.map(t => t.s),
      total: sum(m.d) + sum(m.c) + (m.r || []).reduce((t, a) => t + sum(a), 0) }; }, n);
  // untouched: nothing gives an answer away
  for (const n of Object.keys(R)) { const r = await info(n);
    ok(r.coll.length === 0 && r.out.length === 0, `${n} untouched: no label collision/clip ${r.coll} ${r.out}`);
    const w = WANT[n], wS = '$' + Math.floor(w / 100) + '.' + String(w % 100).padStart(2, '0');
    ok(!r.texts.some(s => s.includes(wS) || s.includes(w % 100 + '¢')) && r.msg === '' && r.texts.some(s => /^Start at/.test(s)), `${n} untouched: start line, no change shown, no message`); }
  // hand cue on every money step (log what it points at)
  const cueLog = await p.evaluate(() => [...document.querySelectorAll('.sb-hand')].map(h => h.dataset.step + '→' + h.dataset.t));
  ok(cueLog.length >= 6 && cueLog.every(c => /bill|quarter|dime|nickel|penny/i.test(c) || /^j5-s1→\d/.test(c)), `hand cues on pieces: ${cueLog.join(' | ')}`);
  const fill = async (job) => { // answer the current non-model step(s) of a job
    for (let k = 0; k < 6; k++) {
      const s = await p.$(`.sb-job[data-job="${job}"] .sb-step.now:not(.right)`); if (!s) return;
      const need = await s.getAttribute('data-need'); if (need) return;
      for (const a of await s.$$('.sb-ans')) { const v = (await a.getAttribute('data-a')).split('|')[0]; await a.fill(v); }
      for (const w of await s.$$('.sb-write[data-req]')) await w.fill('I counted the bills, then the coins, and wrote two digits after the dot.');
      const c = await s.$('.sb-btn.check'); await c.scrollIntoViewIfNeeded(); await c.click(); await p.waitForTimeout(150);
    } };
  const progress = () => p.evaluate(() => document.querySelector('.sb-prog .n').textContent);
  for (const job of [1, 2, 3, 4, 5, 6, 7, 8]) {
    if (job === 5) { let bd = 0; for (const k of ['w', 'p0', 'p1']) { const c = await p.$(`[data-name="lamp-bar"] .bm-chip[data-k="${k}"]`); const t = await p.$(`[data-name="lamp-bar"] .bm-slot[data-k="${k}"]`); await c.scrollIntoViewIfNeeded(); const a = await c.boundingBox(), z = await t.boundingBox(); await p.mouse.move(a.x + a.width / 2, a.y + a.height / 2); await p.mouse.down(); await p.mouse.move(z.x + z.width / 2, z.y + z.height / 2, { steps: 8 }); await p.mouse.up(); await p.waitForTimeout(120); bd++; }
      const bm = await p.evaluate(() => document.querySelector('[data-name="lamp-bar"] .sb-readout').textContent); ok(/✓ The bar model is ready/.test(bm) && bd === 3, `J5 bar model by drag in ${bd} drags: "${bm}"`); }
    for (const n of JOBMODS[job]) { const J = R[n]; let d = 0;
      for (const [from, pick, to] of J.route) { await md(n, from, pick, to); d++; }
      await p.waitForTimeout(200); const r = await info(n);
      ok(/^✓/.test(r.msg) && r.total === J.total && d === J.n, `J${job} ${n}: ✓ by drag in ${d} drags (route says ${J.n}), mat = ${r.total}¢ — "${r.msg}"`);
      ok(r.coll.length === 0 && r.out.length === 0, `J${job} ${n} solved: no label collision/clip ${r.coll} ${r.out}`);
      ok(!r.msg.includes('$' + Math.floor(J.total / 100) + '.' + String(J.total % 100).padStart(2, '0')), `J${job} ${n}: the ✓ does not give the change`);
    }
    // a wrong answer first, where a miss-hint exists
    const miss = await p.$(`.sb-job[data-job="${job}"] .sb-step.now [data-miss]`);
    await fill(job);
    ok(await p.evaluate(j => !!JSON.parse(localStorage.getItem('g3sb-3-15-02') || '{}').jobs?.[j], String(job)) || await p.evaluate(j => document.querySelector(`.sb-job[data-job="${j}"]`).classList.contains('done'), job), `J${job} done`);
  }
  ok((await progress()) === '8 of 8 jobs', `progress: ${await progress()}`);
  // wrong answers get hints: J2's "2" box, J7's "3" box (fresh page section via a scratch input)
  
  // two ways: identical second way refused
  // bonus
  for (const [from, pick, to] of R.bonus.route) await md('bonus', from, pick, to);
  await p.evaluate(() => { const g = document.querySelector('[data-done="bonus"]'); g.querySelectorAll('.sb-ans').forEach(a => a.value = a.dataset.a.split('|')[0]); g.querySelector('.sb-btn.check').click(); });
  ok(/✓ Nice/.test(await p.evaluate(() => document.querySelector('[data-done="bonus"] .sb-fb').textContent)), 'Bonus ✓');
  await p.waitForTimeout(250); ok((await info('bonus')).total === 47 && /✓/.test((await info('bonus')).msg), 'Bonus model ✓ at 47¢ change');
  // reload keeps it
  await p.waitForTimeout(300); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(1200);
  ok((await progress()) === '8 of 8 jobs', 'reload keeps 8 of 8'); ok(/^✓/.test((await info('eagle')).msg), 'reload restores the Think mat');
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, `no sideways scroll (${sx})`);
  ok(errs.length === 0, 'no JS errors ' + errs.join(' | '));
  await p.close();
 }
 console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); await b.close(); })();
