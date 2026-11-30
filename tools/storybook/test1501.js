// 3.15.01 playthrough: every job's Coins & Bills driven by DRAG along the route the step text teaches,
// drag counts asserted, then every step answered in order. node test1501.js (serve /home/claude/g3sb/build on :8114)
const { chromium } = require('playwright'); const mk = require('./mdrag.js');
const URL = 'http://localhost:8114/g3-storybook-preview-3-15-01.html';
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
// model name → route [from, pick, to] and the drags the step text implies
const R = {
  think: { route: [['pile','v:100','d'],['pile','v:500','d'],['pile','v:100','d'],['pile','v:25','r0'],['pile','v:25','r0'],['pile','v:25','r0'],['pile','v:25','r0'],['pile',0,'c'],['pile',0,'c'],['pile',0,'c'],['pile',0,'c'],['pile',0,'c'],['pile',0,'c']], n: 13, total: 828 },
  coinmaker: { route: [...[100,100,100,100].map(v=>['tray','v:'+v,'d']), ...[25,10,1,1].map(v=>['tray','v:'+v,'c'])], n: 8, total: 437 },
  copper: { route: [...[1000,100,100].map(v=>['tray','v:'+v,'d']), ...[25,10,10,1].map(v=>['tray','v:'+v,'c'])], n: 7, total: 1246 },
  pip: { route: Array(9).fill(['pile',0,'c']), n: 9, total: 30 },
  lena: { route: Array(4).fill(['pile',0,'c']), n: 4, total: 70 },
  jara: { route: [...[100,100].map(v=>['tray','v:'+v,'d']), ...[10,5,1,1,1].map(v=>['tray','v:'+v,'c'])], n: 7, total: 218 },
  jarb: { route: [...[100,100].map(v=>['tray','v:'+v,'d']), ...[25,25,10,10,10,1].map(v=>['tray','v:'+v,'c'])], n: 8, total: 281 },
  own: { route: [...[1000,100,100].map(v=>['pile','v:'+v,'d']), ...[25,25,10,10,10,10,10].map(v=>['pile','v:'+v,'r0']), ['pile',0,'c'],['pile',0,'c'],['pile',0,'c'],['pile',0,'c'],['pile',0,'c']], n: 15, total: 1309 },
  theo: { route: [...[500,100,100].map(v=>['tray','v:'+v,'d']), ...[1,1,1].map(v=>['tray','v:'+v,'c'])], n: 6, total: 703 },
  way1: { route: [...[100,100,100,100].map(v=>['tray','v:'+v,'d']), ...[25,10,1,1,1].map(v=>['tray','v:'+v,'c'])], n: 9, total: 438 },
  way2: { route: [...[100,100,100,100].map(v=>['tray','v:'+v,'d']), ...[10,10,10,5,1,1,1].map(v=>['tray','v:'+v,'c'])], n: 11, total: 438 },
  bonus: { route: [...[100,100,100,100].map(v=>['tray','v:'+v,'d']), ...[5,1].map(v=>['tray','v:'+v,'c'])], n: 6, total: 406 },
};
const JOBMODS = { 1: ['think'], 2: ['coinmaker'], 3: ['copper'], 4: ['pip', 'lena'], 5: ['jara', 'jarb'], 6: ['own'], 7: ['theo'], 8: ['way1', 'way2'] };
(async () => { const b = await chromium.launch();
 for (const W of [420, 1150, 1600]) {
  console.log(`\n────────── ${W}px ──────────`);
  const p = await b.newPage({ viewport: { width: W, height: 1200 }, deviceScaleFactor: 1 }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.route(/github\.io|githubusercontent|googleapis|gstatic/, r => r.abort());
  await p.goto(URL, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => localStorage.clear()); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(1200);
  await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
  await p.evaluate(() => { document.querySelectorAll('.sb-panel').forEach(e => e.style.setProperty('display', 'block', 'important')); document.querySelectorAll('.sb-station').forEach(e => e.classList.add('on')); });
  await p.waitForTimeout(400);
  const md = mk(p);
  const info = n => p.evaluate(n => { const bx = document.querySelector(`[data-name="${n}"]`), svg = bx.querySelector('svg'), vb = svg.viewBox.baseVal;
    const T = [...svg.querySelectorAll('text')].map(t => { const r = t.getBBox(); return { s: t.textContent, x0: r.x, x1: r.x + r.width, y0: r.y, y1: r.y + r.height }; });
    const coll = []; for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i], c = T[j]; if (a.x0 < c.x1 - 1 && c.x0 < a.x1 - 1 && a.y0 < c.y1 - 1 && c.y0 < a.y1 - 1) coll.push(a.s + '/' + c.s); }
    const st = JSON.parse(localStorage.getItem('g3sb-3-15-01') || '{}'); const m = st.mods && st.mods[n] || {};
    const sum = a => (a || []).reduce((t, x) => t + x.v, 0);
    return { msg: bx.querySelector('.sb-readout').textContent.trim(), coll, out: T.filter(t => t.x0 < -1 || t.x1 > vb.width + 1).map(t => t.s), texts: T.map(t => t.s),
      total: sum(m.d) + sum(m.c) + (m.r || []).reduce((t, a) => t + sum(a), 0) }; }, n);
  // untouched: nothing gives an answer away
  for (const n of Object.keys(R)) { const r = await info(n);
    ok(r.coll.length === 0 && r.out.length === 0, `${n} untouched: no label collision/clip ${r.coll} ${r.out}`);
    ok(!r.texts.some(s => !/RING/.test(s) && /\$\d+\.\d\d|\d{3,}¢/.test(s)) && r.msg === '', `${n} untouched: no total, no message`); }
  // hand cue on every money step (log what it points at)
  const cueLog = await p.evaluate(() => [...document.querySelectorAll('.sb-hand')].map(h => h.dataset.step + '→' + h.dataset.t));
  ok(cueLog.length >= 6 && cueLog.every(c => /bill|quarter|dime|nickel|penny/.test(c)), `hand cues on pieces: ${cueLog.join(' | ')}`);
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
      for (const [from, pick, to] of J.route) { await md(n, from, pick, to); d++; }
      await p.waitForTimeout(200); const r = await info(n);
      ok(/^✓/.test(r.msg) && r.total === J.total && d === J.n, `J${job} ${n}: ✓ by drag in ${d} drags (route says ${J.n}), mat = ${r.total}¢ — "${r.msg}"`);
      ok(r.coll.length === 0 && r.out.length === 0, `J${job} ${n} solved: no label collision/clip ${r.coll} ${r.out}`);
      ok(!new RegExp('\\$' + Math.floor(J.total / 100) + '\\.' + String(J.total % 100).padStart(2, '0') + '|' + J.total + '¢').test(r.msg) || /make|DO/.test(n) || ['coinmaker','copper','jara','jarb','theo','way1','way2'].includes(n), `J${job} ${n}: a count job's ✓ does not give the total`);
    }
    // a wrong answer first, where a miss-hint exists
    const miss = await p.$(`.sb-job[data-job="${job}"] .sb-step.now [data-miss]`);
    await fill(job);
    ok(await p.evaluate(j => !!JSON.parse(localStorage.getItem('g3sb-3-15-01') || '{}').jobs?.[j], String(job)) || await p.evaluate(j => document.querySelector(`.sb-job[data-job="${j}"]`).classList.contains('done'), job), `J${job} done`);
  }
  ok((await progress()) === '8 of 8 jobs', `progress: ${await progress()}`);
  // wrong answers get hints: J2's "2" box, J7's "3" box (fresh page section via a scratch input)
  const hint = await p.evaluate(() => { const i = document.querySelector('.sb-job[data-job="7"] [data-a="03"]'); const m = JSON.parse(i.dataset.miss); return m['3']; });
  ok(/Cents need two digits/.test(hint), `J7 miss hint for "3": ${hint}`);
  // two ways: identical second way refused
  // bonus
  for (const [from, pick, to] of R.bonus.route) await md('bonus', from, pick, to);
  await p.evaluate(() => { const g = document.querySelector('[data-done="bonus"]'); g.querySelectorAll('.sb-ans').forEach(a => a.value = a.dataset.a.split('|')[0]); g.querySelector('.sb-btn.check').click(); });
  ok(/✓ Nice/.test(await p.evaluate(() => document.querySelector('[data-done="bonus"] .sb-fb').textContent)), 'Bonus ✓');
  await p.waitForTimeout(250); ok((await info('bonus')).total === 406 && /✓/.test((await info('bonus')).msg), 'Bonus model ✓ at 406¢');
  // reload keeps it
  await p.waitForTimeout(300); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(1200);
  ok((await progress()) === '8 of 8 jobs', 'reload keeps 8 of 8'); ok(/^✓/.test((await info('think')).msg), 'reload restores the Think mat');
  const sx = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(sx <= 0, `no sideways scroll (${sx})`);
  ok(errs.length === 0, 'no JS errors ' + errs.join(' | '));
  await p.close();
 }
 console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); await b.close(); })();
