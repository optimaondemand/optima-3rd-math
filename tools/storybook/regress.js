const { chromium } = require('playwright'); const fs = require('fs');
const STAMP = process.env.STAMP; const files = fs.readdirSync('/home/claude/g3sb/sweep/new').filter(f => f.endsWith('.html')).sort();
async function load(b, v, f) {
  const p = await b.newPage({ viewport: { width: 1150, height: 1400 } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.route(/github\.io|googleapis|gstatic/, r => r.abort());
  await p.goto(`http://localhost:8120/${v}/${f}`, { waitUntil: 'load' }); await p.waitForTimeout(700);
  const r = await p.evaluate(() => { const m = [...document.querySelectorAll('[data-mod]')];
    return { n: m.length, live: m.filter(x => x.children.length > 0).length,
      other: m.filter(x => !(x.dataset.mod === 'time' && x.dataset.do === 'timeline')).map(x => x.dataset.mod + (x.dataset.do ? ':' + x.dataset.do : '') + '|' + x.innerHTML),
      tl: m.filter(x => x.dataset.mod === 'time' && x.dataset.do === 'timeline').length,
      stamp: [...document.querySelectorAll('script[src*="storybook/sb.js"]')].map(s => s.getAttribute('src').split('?v=')[1]) }; });
  await p.close(); return { ...r, errs };
}
(async () => { const b = await chromium.launch(); let tot = 0, dead = 0, perr = 0, same = 0, cmp = 0, bad = [], tls = 0;
  for (const f of files) { const A = await load(b, 'old', f), B = await load(b, 'new', f);
    tot += B.live; dead += B.n - B.live; perr += B.errs.length; tls += B.tl;
    const kinds = new Set(B.other.map(x => x.split('|')[0]));
    for (let i = 0; i < B.other.length; i++) { cmp++; if (A.other[i] === B.other[i]) same++; else bad.push(f + ' ' + B.other[i].split('|')[0]); }
    if (B.stamp[0] !== STAMP || B.n !== B.live || B.errs.length) console.log('  !!', f, JSON.stringify({ stamp: B.stamp, n: B.n, live: B.live, errs: B.errs }));
    console.log(`  ${f.slice(12, 19)}  models ${B.live}/${B.n}  timelines ${B.tl}  errs ${B.errs.length}  [${[...kinds].join(' ')}]`);
  }
  console.log(`\n${files.length} pages · ${tot} models initialised · ${dead} dead · ${perr} page errors · ${tls} timelines · non-timeline models identical to the old engine: ${same}/${cmp}`); if (bad.length) console.log('differ:', bad.slice(0, 10));
  await b.close(); })();
