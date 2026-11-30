const { chromium } = require('playwright');
const pages = ['3-14-01','3-14-02','3-14-03'];
async function snap(port, id, w) {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: w, height: 1600 } });
  const errs=[]; p.on('pageerror', e => errs.push(e.message));
  await p.goto(`http://localhost:${port}/g3-storybook-preview-${id}.html`); await p.waitForTimeout(600);
  await p.evaluate(() => { localStorage.clear(); document.querySelectorAll('.sb-panel,.sb-station').forEach(e => { e.style.setProperty('display','block','important'); e.classList.add('on'); }); window.dispatchEvent(new Event('resize')); });
  await p.waitForTimeout(400);
  const boxes = await p.$$('[data-mod="time"][data-do="timeline"]'); const out = [];
  const clean = s => s.replace(/<g class="tl-knob"[^>]*>(.*?)<\/g>/, "$1").replace(/<circle cx="[^"]*" cy="[^"]*" r="18" fill="transparent"><\/circle>/, "");
  const seqs = [[], ['tl-h'], ['tl-next','tl-h','tl-h'], ['tl-h','tl-b10'], ['tl-next','tl-30','tl-10','tl-5','tl-1','tl-b5'], ['tl-h','tl-h','tl-h','tl-h','tl-h','tl-h'], ['tl-next','tl-30'], ['tl-30','tl-10','tl-5'], ['tl-h','tl-10'], ['tl-h','tl-30','tl-10','tl-10'], ['tl-next','tl-h','tl-10','tl-10','tl-5'], ['tl-h','tl-h','tl-b10'], ['tl-next','tl-h','tl-30'], ['tl-next','tl-h','tl-h','tl-30'], ['tl-h','tl-h','tl-b5'], ['tl-next','tl-h','tl-b5']];
  for (const bx of boxes) {
    const name = await bx.getAttribute('data-name'); const row = { name, states: [] };
    for (const seq of seqs) {
      while (await bx.evaluate(b => b.querySelector('svg').querySelectorAll('path').length > 0 && !!b.querySelector('.tl-undo'))) { await (await bx.$('.tl-undo')).click(); }
      let refused = false; for (const c of seq) { const btn = await bx.$('.' + c); await btn.click(); if ((await bx.$eval('.sb-time-msg', m => m.textContent)).startsWith('That jump runs off')) refused = true; }
      await p.waitForTimeout(80);
      row.states.push({ refused, seq: seq.join(','), svg: clean(await bx.$eval('svg', s => s.outerHTML)), msg: await bx.$eval('.sb-time-msg', m => m.textContent) });
    }
    out.push(row);
  }
  await b.close(); return { out, errs };
}
(async () => {
  let diffs = 0, n = 0, offn = 0, ticks = 0, lab = 0;
  for (const id of pages) for (const w of [420, 1150]) {
    const A = await snap(8113, id, w), B = await snap(8112, id, w);
    for (let i = 0; i < A.out.length; i++) for (let j = 0; j < A.out[i].states.length; j++) {
      n++; const a = A.out[i].states[j], b = B.out[i].states[j];
      const off = b.refused; if (off) offn++; if (!off && a.msg.includes('✓')) ticks++;
      const strip = x => x.replace(/<text[^>]*font-size="11"[^>]*>[^<]*<\/text>/g, '');
      if (!off && a.svg !== b.svg && strip(a.svg) === strip(b.svg) && a.msg === b.msg) { lab++; continue; }
      if (!off && (a.svg !== b.svg || a.msg !== b.msg)) { diffs++; if(diffs<3){/*x*/const sa=a.svg.split('><'),sb=b.svg.split('><');for(let k=0;k<Math.max(sa.length,sb.length);k++) if(sa[k]!==sb[k]){console.log('   first diff at',k,'\n   old:',sa[k],'\n   new:',sb[k]);break;}}
        console.log(`DIFF ${id} ${w} ${A.out[i].name} [${a.seq}]\n  old msg: ${a.msg}\n  new msg: ${b.msg}\n  svgSame=${a.svg===b.svg}`); }
    }
    console.log(id, w, 'timelines', A.out.length, 'errs', A.errs.length, B.errs.length);
  }
  console.log(`compared ${n} states: ${offn} ran off the line (intended change), ${lab} differ only by a dropped overlapping hop label, ${diffs} in-range states differ otherwise, ${ticks} in-range ✓ landings identical`);
})();
