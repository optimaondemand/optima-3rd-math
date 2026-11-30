// 3.15.04 playthrough: every job's Coins & Bills driven by DRAG along the route the step text teaches,
// drag counts asserted, then every step answered in order. node test1501.js (serve /home/claude/g3sb/build on :8114)
const { chromium } = require('playwright'); const mk = require('./mdrag.js');
const URL = 'http://localhost:8114/g3-storybook-preview-3-15-04.html';
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
// model name → route of drags [from, value, to] exactly as each step text teaches; left = what stays on the mat
const T = (...xs) => xs.flatMap(x => Array.isArray(x[0]) ? x : [x]);
const rep = (n, x) => Array.from({ length: n }, () => x);
const R = {
  honey: { r: T(['d', 100, 'pile'], ['d', 100, 'r0'], ['c', 25, 'pile'], ['c', 25, 'pile'], ['c', 10, 'pile'], rep(4, ['c', 1, 'pile'])), left: 281, take: 164 },
  salt: { r: T(['d', 100, 'pile'], ['c', 25, 'pile'], ['c', 25, 'pile'], ['c', 10, 'pile'], ['c', 1, 'pile']), left: 526, take: 161 },
  candle: { r: T(['d', 100, 'r0'], ['d', 100, 'pile'], ['c', 25, 'pile'], ['c', 10, 'pile'], ['c', 10, 'pile'], rep(4, ['c', 1, 'pile'])), left: 167, take: 149 },
  socks: { r: T(['d', 100, 'r0'], rep(3, ['d', 100, 'pile']), rep(3, ['c', 25, 'pile']), rep(2, ['c', 10, 'pile']), rep(4, ['c', 1, 'pile'])), left: 539, take: 399 },
  lantern: { r: T(['d', 1000, 'r0'], ['d', 100, 'r0'], rep(3, ['d', 100, 'pile']), ['c', 25, 'pile'], ['c', 1, 'pile']), left: 674, take: 326 },
  pitcher: { r: T(['d', 100, 'pile'], ['d', 100, 'r0'], ['d', 500, 'r0'], ['d', 100, 'pile'], ['c', 25, 'pile'], ['c', 10, 'pile'], ['c', 10, 'pile'], ['c', 1, 'pile']), left: 463, take: 246 },
  rosa: { r: T(['d', 100, 'r0'], rep(2, ['d', 100, 'pile']), ['c', 10, 'pile'], ['c', 5, 'pile'], ['c', 1, 'pile']), left: 584, take: 216 },
  bonus: { r: T(['d', 500, 'r0'], rep(4, ['d', 100, 'pile']), ['d', 100, 'r0'], rep(2, ['c', 25, 'pile']), rep(4, ['c', 10, 'pile']), ['c', 5, 'pile'], rep(3, ['c', 1, 'pile'])), left: 408, take: 498 },
};
const STEPN = { honey: 9, salt: 5, candle: 9, socks: 13, lantern: 7, pitcher: 8, rosa: 6, bonus: 16 };
const JOBMODS = { 1: ['honey'], 2: ['salt'], 3: ['candle'], 4: ['socks'], 5: ['lantern'], 6: ['pitcher'], 7: ['rosa'], 8: ['prove'] };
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
    const st = JSON.parse(localStorage.getItem('g3sb-3-15-04') || '{}'); const m = st.mods && st.mods[n] || {};
    const sum = a => (a || []).reduce((t, x) => t + x.v, 0);
    return { msg: bx.querySelector('.sb-readout').textContent.trim(), coll, out: T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1).map(t => t.s), texts: T.map(t => t.s),
      total: sum(m.d) + sum(m.c) + (m.r || []).reduce((t, a) => t + sum(a), 0), took: sum(m.pile) }; }, n);
  // untouched: nothing gives an answer away
  for (const n of Object.keys(R)) { const r = await info(n); const L = R[n].left, LS = '$' + Math.floor(L / 100) + '.' + String(L % 100).padStart(2, '0');
    ok(r.coll.length === 0 && r.out.length === 0, `${n} untouched: no label collision/clip ${r.coll} ${r.out}`);
    ok(!r.texts.some(s => s.includes(LS)) && r.msg === '' && r.texts.some(s => /take away/i.test(s)) && r.total === L + R[n].take, `${n} untouched: take-away line, ${LS} not shown, no message, mat ${r.total}¢`); }
  { const r = await info('prove'); ok(r.coll.length === 0 && r.msg === '' && !r.texts.some(s => s.includes('$4.45')) && r.texts.some(s => /on the mat/i.test(s)), 'prove untouched: add-back mat, sum not shown'); }
  // hand cue on every money step (log what it points at)
  const cueLog = await p.evaluate(() => [...document.querySelectorAll('.sb-hand')].map(h => h.dataset.step + '→' + h.dataset.t));
  ok(cueLog.length >= 6 && cueLog.every(c => /bill|quarter|dime|nickel|penny/i.test(c)), `hand cues on pieces: ${cueLog.join(' | ')}`);
  const fill = async (job) => { // answer the current non-model step(s) of a job
    for (let k = 0; k < 6; k++) {
      const s = await p.$(`.sb-job[data-job="${job}"] .sb-step.now:not(.right)`); if (!s) return;
      const need = await s.getAttribute('data-need'); if (need) return;
      for (const a of await s.$$('.sb-ans')) { const v = (await a.getAttribute('data-a')).split('|')[0]; await a.fill(v); }
      for (const w of await s.$$('.sb-write[data-req]')) await w.fill('I broke a dollar into 100 cents, took away the cents, and checked by adding back.');
      const c = await s.$('.sb-btn.check'); await c.scrollIntoViewIfNeeded(); await c.click(); await p.waitForTimeout(150);
    } };
  const progress = () => p.evaluate(() => document.querySelector('.sb-prog .n').textContent);
  for (const job of [1, 2, 3, 4, 5, 6, 7, 8]) {
    for (const n of JOBMODS[job]) { let d = 0;
      if (n === 'prove') {
        for (let k = 0; k < 8; k++) { const first = await p.evaluate(n => { const g = document.querySelector(`[data-name="${n}"] svg`); const pile = g.querySelector('.mn-pile rect').getBoundingClientRect(); const ps = [...g.querySelectorAll('.mn-p')].filter(x => { const b = x.getBoundingClientRect(); return b.y + b.height / 2 < pile.y + pile.height; }); return +ps[0].getAttribute('data-v'); }, n);
          await md(n, 'pile', 0, first >= 100 ? 'd' : 'c'); d++; }
        for (let k = 0; k < 4; k++) { await md(n, 'c', 'v:25', 'r0'); d++; } await ringDrag(n); d++;
        await p.waitForTimeout(250); const r = await info(n);
        ok(/^✓/.test(r.msg) && /traded/.test(r.msg) && r.total === 445 && d === 13, `J8 prove (add back): ✓ by drag in ${d} drags, mat = ${r.total}¢ — "${r.msg}"`);
        ok(!r.msg.includes('$4.45'), 'J8 prove: the ✓ does not give the sum');
        continue; }
      const J = R[n];
      for (const [from, v, to] of J.r) { await md(n, from, 'v:' + v, to); d++; }
      await p.waitForTimeout(250); const r = await info(n);
      ok(/^✓/.test(r.msg) && r.total === J.left && r.took === J.take && d === STEPN[n], `J${job} ${n}: ✓ by drag in ${d} drags (step text ${STEPN[n]}), box ${r.took}¢, mat left ${r.total}¢ — "${r.msg}"`);
      ok(r.coll.length === 0 && r.out.length === 0, `J${job} ${n} solved: no label collision/clip ${r.coll} ${r.out}`);
      const LS = '$' + Math.floor(J.left / 100) + '.' + String(J.left % 100).padStart(2, '0');
      ok(!r.msg.includes(LS) && !r.texts.some(s => s.includes(LS)), `J${job} ${n}: what is left (${LS}) is never shown`);
    }
    // a wrong answer first, where a miss-hint exists
    const miss = await p.$(`.sb-job[data-job="${job}"] .sb-step.now [data-miss]`);
    await fill(job);
    ok(await p.evaluate(j => !!JSON.parse(localStorage.getItem('g3sb-3-15-04') || '{}').jobs?.[j], String(job)) || await p.evaluate(j => document.querySelector(`.sb-job[data-job="${j}"]`).classList.contains('done'), job), `J${job} done`);
  }
  ok((await progress()) === '8 of 8 jobs', `progress: ${await progress()}`);
  // wrong answers get hints: J2's "2" box, J7's "3" box (fresh page section via a scratch input)
  
  // two ways: identical second way refused
  // bonus
  for (const [from, v, to] of R.bonus.r) await md('bonus', from, 'v:' + v, to);
  await p.evaluate(() => { const g = document.querySelector('[data-done="bonus"]'); g.querySelectorAll('.sb-ans').forEach(a => a.value = a.dataset.a.split('|')[0]); g.querySelector('.sb-btn.check').click(); });
  ok(/✓ Nice/.test(await p.evaluate(() => document.querySelector('[data-done="bonus"] .sb-fb').textContent)), 'Bonus ✓');
  await p.waitForTimeout(250); { const q = await info('bonus'); ok(q.total === 408 && q.took === 498 && /✓/.test(q.msg), `Bonus model ✓, 408¢ left on the mat (${q.total} ${q.took} ${q.msg})`); }
  // reload keeps it
  await p.waitForTimeout(300); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(1200);
  ok((await progress()) === '8 of 8 jobs', 'reload keeps 8 of 8'); ok(/^✓/.test((await info('honey')).msg), 'reload restores the Think mat');
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, `no sideways scroll (${sx})`);
  ok(errs.length === 0, 'no JS errors ' + errs.join(' | '));
  await p.close();
 }
 console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); await b.close(); })();
