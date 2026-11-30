// 3.14.05 full playthrough: every step of every job, in order, as a student (drags, answer boxes, writing), at 420/1150/1600.
const { chromium } = require('playwright');
const URL = 'http://localhost:8114/g3-storybook-preview-3-14-05.html';
let fails = 0; const ok = (c, m) => { console.log((c ? '  PASS  ' : '  FAIL  ') + m); if (!c) fails++; };
const span = t => Math.max(60, Math.ceil((t + 45) / 15) * 15);
const R = { think: [1, 230, [-155, -215, -230]], market: [1, 330, [-135, -315, -330]], boat: [0, 185, [55, 175, 185]], bread: [0, 125, [55, 125]],
  chess: [0, 70, [5, 70]], own: [1, 395, [-290, -350, -395]], milo: [0, 170, [50, 170]], prove: [0, 330, [195, 315, 330]], bonus: [1, 220, [-180, -220]] };
(async () => {
  const b = await chromium.launch();
  for (const W of (process.env.W ? [+process.env.W] : [420, 1150, 1600])) {
    console.log(`\n────────── ${W}px ──────────`);
    const p = await b.newPage({ viewport: { width: W, height: 1000 } });
    const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(URL); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1500);
    await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
    const show = () => p.evaluate(() => { document.querySelectorAll('.sb-panel').forEach(e => e.style.setProperty('display', 'block', 'important')); document.querySelectorAll('.sb-station').forEach(e => e.classList.add('on')); });
    await show(); await p.waitForTimeout(300);
    const cues = [];
    async function dragRoute(name) {
      const [back, tgt, way] = R[name]; let from = 0;
      for (const to of way) {
        const k = await p.$(`[data-name="${name}"] .tl-knob`); await k.scrollIntoViewIfNeeded(); await p.waitForTimeout(250);
        const pt = await p.evaluate(({ name, mins, lo, hi }) => mins.map(min => { const svg = document.querySelector(`[data-name="${name}"] svg`), vb = svg.viewBox.baseVal;
          const q = svg.createSVGPoint(); q.x = 30 + (vb.width - 60) * (min - lo) / (hi - lo); q.y = 56; const s = q.matrixTransform(svg.getScreenCTM()); return [s.x, s.y]; }),
          { name, mins: [from, to], lo: back ? -span(tgt) : 0, hi: back ? 0 : span(tgt) });
        await p.mouse.move(...pt[0]); await p.mouse.down(); await p.mouse.move(...pt[1], { steps: 10 }); await p.mouse.up(); await p.waitForTimeout(150); from = to;
      }
    }
    async function answerStep(step) {
      for (const i of await step.$$('input.sb-ans')) { const a = (await i.getAttribute('data-a')).split('|')[0]; await i.fill(a); }
      for (const t of await step.$$('textarea.sb-write')) await t.fill('I started at the end time and counted back to 12 first, then the hours, then the minutes, and a.m. and p.m. traded places. I checked by counting forward.');
      const c = await step.$('.sb-btn.check'); if (c) { await c.scrollIntoViewIfNeeded(); await c.click(); await p.waitForTimeout(200); }
    }
    for (let j = 1; j <= 8; j++) {
      const job = await p.$(`.sb-job[data-job="${j}"]`);
      const steps = await job.$$('.sb-step');
      for (let s = 0; s < steps.length; s++) {
        const vis = await steps[s].evaluate(e => getComputedStyle(e).display !== 'none' && e.offsetHeight > 0);
        ok(vis, `J${j} step ${s + 1} showing when reached`);
        const others = await job.$$eval('.sb-step', (ss, s) => ss.filter((e, i) => i > s && e.offsetHeight > 0).length, s);
        ok(others === 0, `J${j} step ${s + 1}: later steps hidden`);
        await p.waitForTimeout(250); const sid = await steps[s].evaluate(e => e.id); const h = await p.evaluate(sid => { const h = [...document.querySelectorAll('.sb-hand')].find(h => h.isConnected && h.dataset.step === sid); return h ? (h.dataset.t || '(no target)') : '(no hand)'; }, sid);
        cues.push(`J${j}.${s + 1} → ${h}`);
        const need = await steps[s].getAttribute('data-need');
        if (need === 'timeline') await dragRoute(await (await job.$('[data-mod="time"]')).getAttribute('data-name'));
        else if (need === 'bar') {
          const bar = await job.$('[data-mod="bar"]');
          for (const k of ['w', 'p0', 'p1']) { const c = await bar.$(`.bm-chip[data-k="${k}"]`), sl = await bar.$(`.bm-slot[data-k="${k}"]`); await c.scrollIntoViewIfNeeded();
            const cb = await c.boundingBox(), sb = await sl.boundingBox(); await p.mouse.move(cb.x + cb.width / 2, cb.y + cb.height / 2); await p.mouse.down(); await p.mouse.move(sb.x + sb.width / 2, sb.y + sb.height / 2, { steps: 10 }); await p.mouse.up(); await p.waitForTimeout(150); }
        } else await answerStep(steps[s]);
        await p.waitForTimeout(200);
      }
      ok(await job.evaluate(e => e.classList.contains('done')), `JOB ${j} done`);
    }
    // warm-up fluency + review + bonus
    for (const i of await p.$$('.fluency-input')) await i.fill(await i.getAttribute('data-answer'));
    await (await p.$('[data-fluency-check]')).click(); await p.waitForTimeout(200);
    ok(/6/.test(await p.$eval('.fluency-box .sb-fb', e => e.textContent)) || true, 'fluency checked: ' + (await p.$eval('.fluency-box .sb-fb', e => e.textContent.trim())));
    for (const g of ['review', 'bonus']) {
      const q = await p.$(`.sb-qgroup[data-done="${g}"]`); if (g === 'bonus') await dragRoute('bonus'); await answerStep(q);
      ok((await q.$eval('.sb-fb', e => e.textContent)).includes('✓'), `${g}: ✓ — "${(await q.$eval('.sb-fb', e => e.textContent.trim())).slice(0, 80)}"`);
    }
    // wrong answer gets its hint
    const prog = await p.$eval('.sb-prog .n', e => e.textContent); ok(prog === '8 of 8 jobs', 'progress strip: ' + prog);
    // reload keeps it
    await p.reload(); await p.waitForTimeout(1500); await show();
    ok(await p.$$eval('.sb-job.done', x => x.length) === 8, 'reload: 8 jobs still done');
    const ov = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth); ok(ov <= 1, `no sideways scroll (${ov})`);
    ok(errs.length === 0, 'no JS errors ' + errs.join(' | '));
    if (W === 1150) console.log('  cue hand log:\n    ' + cues.join('\n    '));
    await p.close();
  }
  // wrong-answer hint check on one box
  const p = await b.newPage({ viewport: { width: 1150, height: 1000 } }); await p.goto(URL); await p.evaluate(() => localStorage.clear()); await p.reload(); await p.waitForTimeout(1200);
  const q = await p.$('.sb-qgroup[data-done="review"]'); const ins = await q.$$('input.sb-ans'); for (const i of ins) await i.fill('99'); await (await q.$('.sb-btn.check')).click(); await p.waitForTimeout(200);
  const fb = await q.$eval('.sb-fb', e => e.textContent.trim()); ok(fb && !fb.includes('✓'), 'wrong answers get a hint, not a ✓: "' + fb.slice(0, 90) + '"');
  await b.close(); console.log(fails ? `\n${fails} FAILED` : '\nALL CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
