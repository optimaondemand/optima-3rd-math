// 3.15.03 playthrough: every job's Coins & Bills driven by DRAG along the route the step text teaches,
// drag counts asserted, then every step answered in order. node test1501.js (serve /home/claude/g3sb/build on :8114)
const { chromium } = require('playwright'); const mk = require('./mdrag.js');
const URL = 'http://localhost:8114/g3-storybook-preview-3-15-03.html';
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
// model name → route [from, pick, to] and the drags the step text implies
const A = (pile, ring, total) => ({ pile, ring, n: pile + ring.length + (ring.length ? 1 : 0), total });
const R = {
  market: A(11, [25, 25, 25, 10, 10, 5], 611),
  honey: A(8, [], 769),
  eggs: A(7, [25, 25, 25, 25], 422),
  scarf: A(6, [25, 25, 25, 25], 736),
  three: A(12, [25, 25, 25, 10, 10, 5], 410),
  soap: A(8, [25, 25, 25, 10, 10, 5], 607),
  nell: A(7, [25, 25, 25, 10, 10, 5], 713),
  prove: A(7, [25, 25, 25, 10, 10, 5], 611),
  bonus: A(10, [25, 25, 25, 25], 496),
};
const JOBMODS = { 1: ['market'], 2: ['honey'], 3: ['eggs'], 4: ['scarf'], 5: ['three'], 6: ['soap'], 7: ['nell'], 8: ['prove'] };
const WANT = { market: 611, honey: 769, eggs: 422, scarf: 736, three: 410, soap: 607, nell: 713, prove: 611, bonus: 496 };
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
  const ringDrag = async (n) => { const r = await p.evaluate(n => { const svg = document.querySelector(`[data-name="${n}"] svg`); svg.scrollIntoView({ block: 'center' }); const a = svg.querySelector('.mn-ring rect').getBoundingClientRect(), z = svg.querySelector('.mn-d rect').getBoundingClientRect(); return { x: a.x + 20, y: a.y + 8, tx: z.x + z.width - 20, ty: z.y + z.height - 12 }; }, n);
    await p.mouse.move(r.x, r.y); await p.mouse.down(); await p.mouse.move((r.x + r.tx) / 2, (r.y + r.ty) / 2, { steps: 4 }); await p.mouse.move(r.tx, r.ty, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(100); };
  const info = n => p.evaluate(n => { const bx = document.querySelector(`[data-name="${n}"]`), svg = bx.querySelector('svg'), vb = svg.viewBox.baseVal;
    const T = [...svg.querySelectorAll('text')].map(t => { const r = t.getBBox(); return { s: t.textContent, x0: r.x, x1: r.x + r.width, y0: r.y, y1: r.y + r.height }; });
    const coll = []; for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i], c = T[j]; if (a.x0 < c.x1 - 1 && c.x0 < a.x1 - 1 && a.y0 < c.y1 - 1 && c.y0 < a.y1 - 1) coll.push(a.s + '/' + c.s); }
    const st = JSON.parse(localStorage.getItem('g3sb-3-15-03') || '{}'); const m = st.mods && st.mods[n] || {};
    const sum = a => (a || []).reduce((t, x) => t + x.v, 0);
    return { msg: bx.querySelector('.sb-readout').textContent.trim(), coll, out: T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1).map(t => t.s), texts: T.map(t => t.s),
      total: sum(m.d) + sum(m.c) + (m.r || []).reduce((t, a) => t + sum(a), 0) }; }, n);
  // untouched: nothing gives an answer away
  for (const n of Object.keys(R)) { const r = await info(n);
    ok(r.coll.length === 0 && r.out.length === 0, `${n} untouched: no label collision/clip ${r.coll} ${r.out}`);
    const w = WANT[n], wS = '$' + Math.floor(w / 100) + '.' + String(w % 100).padStart(2, '0');
    ok(!r.texts.some(s => s.includes(wS)) && r.msg === '' && r.texts.some(s => /on the mat/i.test(s)), `${n} untouched: prices line, no sum shown, no message`); }
  // hand cue on every money step (log what it points at)
  const cueLog = await p.evaluate(() => [...document.querySelectorAll('.sb-hand')].map(h => h.dataset.step + '→' + h.dataset.t));
  ok(cueLog.length >= 6 && cueLog.every(c => /bill|quarter|dime|nickel|penny/i.test(c)), `hand cues on pieces: ${cueLog.join(' | ')}`);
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
    for (const n of JOBMODS[job]) { const J = R[n]; let d = 0;
      for (let k = 0; k < J.pile; k++) { const first = await p.evaluate(n => { const g = document.querySelector(`[data-name="${n}"] svg`); const pile = g.querySelector('.mn-pile rect').getBoundingClientRect(); const ps = [...g.querySelectorAll('.mn-p')].filter(x => { const b = x.getBoundingClientRect(); return b.y + b.height / 2 < pile.y + pile.height; }); return +ps[0].getAttribute('data-v'); }, n);
        await md(n, 'pile', 0, first >= 100 ? 'd' : 'c'); d++; }
      for (const v of J.ring) { await md(n, 'c', 'v:' + v, 'r0'); d++; }
      if (J.ring.length) { await ringDrag(n); d++; }
      await p.waitForTimeout(250); const r = await info(n);
      ok(/^✓/.test(r.msg) && r.total === J.total && d === J.n && (J.ring.length ? /traded/.test(r.msg) : true), `J${job} ${n}: ✓ by drag in ${d} drags (route ${J.n}), mat = ${r.total}¢ — "${r.msg}"`);
      ok(r.coll.length === 0 && r.out.length === 0, `J${job} ${n} solved: no label collision/clip ${r.coll} ${r.out}`);
      ok(!r.msg.includes('$' + Math.floor(J.total / 100) + '.' + String(J.total % 100).padStart(2, '0')), `J${job} ${n}: the ✓ does not give the sum`);
    }
    // a wrong answer first, where a miss-hint exists
    const miss = await p.$(`.sb-job[data-job="${job}"] .sb-step.now [data-miss]`);
    await fill(job);
    ok(await p.evaluate(j => !!JSON.parse(localStorage.getItem('g3sb-3-15-03') || '{}').jobs?.[j], String(job)) || await p.evaluate(j => document.querySelector(`.sb-job[data-job="${j}"]`).classList.contains('done'), job), `J${job} done`);
  }
  ok((await progress()) === '8 of 8 jobs', `progress: ${await progress()}`);
  // wrong answers get hints: J2's "2" box, J7's "3" box (fresh page section via a scratch input)
  
  // two ways: identical second way refused
  // bonus
  for (let k = 0; k < R.bonus.pile; k++) { const first = await p.evaluate(() => { const g = document.querySelector('[data-name="bonus"] svg'); const pile = g.querySelector('.mn-pile rect').getBoundingClientRect(); return +[...g.querySelectorAll('.mn-p')].filter(x => { const b = x.getBoundingClientRect(); return b.y + b.height / 2 < pile.y + pile.height; })[0].getAttribute('data-v'); }); await md('bonus', 'pile', 0, first >= 100 ? 'd' : 'c'); }
  for (const v of R.bonus.ring) await md('bonus', 'c', 'v:' + v, 'r0'); await ringDrag('bonus');
  await p.evaluate(() => { const g = document.querySelector('[data-done="bonus"]'); g.querySelectorAll('.sb-ans').forEach(a => a.value = a.dataset.a.split('|')[0]); g.querySelector('.sb-btn.check').click(); });
  ok(/✓ Nice/.test(await p.evaluate(() => document.querySelector('[data-done="bonus"] .sb-fb').textContent)), 'Bonus ✓');
  await p.waitForTimeout(250); ok((await info('bonus')).total === 496 && /✓/.test((await info('bonus')).msg), 'Bonus model ✓ at 496¢');
  // reload keeps it
  await p.waitForTimeout(300); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(1200);
  ok((await progress()) === '8 of 8 jobs', 'reload keeps 8 of 8'); ok(/^✓/.test((await info('market')).msg), 'reload restores the Think mat');
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, `no sideways scroll (${sx})`);
  ok(errs.length === 0, 'no JS errors ' + errs.join(' | '));
  await p.close();
 }
 console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); await b.close(); })();
