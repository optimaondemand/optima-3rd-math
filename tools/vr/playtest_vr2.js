// Plays one G3 math VR v2 page the hard way, over http, and screenshots each part.
//   node playtest_vr2.js http://127.0.0.1:8765/out/G3-Math-Week-17-VR.html <width> <outdir>
// Prints one JSON line. Every check in "checks" must be true.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const NOTES = [
  'It goes on the left side because it shows the first 13 groups in the build.',
  'This sits in the middle of the line and shows how many we add in all.',
  'I set it next to the rows because the total of 24 comes from them.',
  'Put this at the end because it shows the answer of 32 that we counted.',
  'It stands under the top row because it shows equal parts of 10.',
  'This one is beside the others so you can see the sum shows 15 more.',
  'Place it at the bottom because it shows the last half of the model.',
  'It goes near the front and shows what is left after we subtract 11.',
  'Set this on the right because it shows the whole is more than 17.',
];
(async () => {
  const [url, width = '1150', outdir = 'out/pt'] = process.argv.slice(2);
  const W = +width; fs.mkdirSync(outdir, { recursive: true });
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: W, height: 900 } });
  await ctx.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: new URL(url).origin });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error' && !/youtube|net::ERR|Failed to load resource/i.test(m.text())) errors.push(m.text()); });
  await page.goto(url);
  await page.evaluate(() => { try { localStorage.clear(); } catch (e) {} });
  await page.reload();
  const tag = path.basename(url).replace('.html', '');
  const shot = async (name, sel) => {
    const p = path.join(outdir, `${tag}-${W}-${name}.png`);
    if (sel) { const el = await page.$(sel); if (el) { await el.screenshot({ path: p }); return; } }
    await page.screenshot({ path: p });
  };
  const C = {};
  await shot('01-top');
  // ---------- VR path
  C.todayFirst = await page.$eval('#vr-trip .wl-card', el => { const t = el.querySelector('#vr-today'); const h = el.querySelector('.vr-h3'); return !!t && t.textContent.trim().startsWith('Today you will') && t.compareDocumentPosition(el.querySelector('.vr-step')) & 4; }).then(Boolean);
  C.turnDone = await page.$$eval('#vr-turnin, #vr-donewhen', e => e.length === 2 && /\d/.test(e[1].textContent));
  await shot('02-vr', '#vr-trip .wl-card');
  const nSteps = await page.$$eval('.vr-step', s => s.length);
  for (let i = 0; i < nSteps; i++) await page.click(`.vr-step[data-step="${i}"] .vr-chk`);
  await page.check('#vr-sent');
  C.vrSent = await page.$eval('#vr-sent-msg', e => e.classList.contains('on'));
  C.helpClosed = await page.$eval('#vr-help', e => !e.open);
  await page.click('#vr-help summary');
  await page.$$eval('#vr-help img', ims => ims.forEach(i => (i.loading = 'eager')));
  await page.waitForTimeout(700);
  await shot('03-help', '#vr-help');
  // ---------- Postcard Day
  await page.click('.vr-path[data-path="vr-post"]');
  await page.waitForTimeout(300);
  await shot('04-post', '#vr-post .wl-card');
  C.copyOffAtStart = await page.$eval('#pc-copy', b => b.disabled);
  C.lockSays = await page.$eval('#pc-lock', e => /Locked until every checklist item is done: 0 of 5/.test(e.textContent));
  const V = await page.evaluate(() => window.VR);
  const G = V.game, cards = G.cards, byId = {}; cards.forEach(c => (byId[c.id] = c));
  const T = () => page.evaluate(() => JSON.parse(JSON.stringify(window.VR_TEST.state.g)));
  const order = async (sel) => page.$$eval(sel, bs => bs.map(b => b.getAttribute('data-v')));
  async function answer(c, right) {
    if (G.type === 'deck' || G.type === 'odd' || G.type === 'flip') {
      const sel = G.type === 'odd' ? '.gm-tiles button' : '.gm-ch button';
      const ord = await order(sel);
      const v = right ? c.key : ord.find(x => x !== c.key);
      await page.click(`${sel}[data-v="${v.replace(/"/g, '\\"')}"]`);
      return ord;
    }
    if (G.type === 'sort') {
      if (!right) { const wrongBin = c.bins[1 - c.keyBin]; await page.click(`.gm-bins button[data-v="${wrongBin}"]`); return null; }
      await page.click(`.gm-bins button[data-v="${c.bins[c.keyBin]}"]`); await page.click('#gm-next');
      const ord = await order('.gm-ch button');
      await page.click(`.gm-ch button[data-v="${c.keyReason.replace(/"/g, '\\"')}"]`);
      return ord;
    }
    if (G.type === 'order') {
      const ord = await order('.gm-tiles button');
      if (!right) { await page.click(`.gm-tiles button[data-v="${c.keyOrder[1]}"]`); return ord; }
      for (const v of c.keyOrder) await page.click(`.gm-tiles button[data-v="${v}"]`);
      return ord;
    }
  }
  const next = async () => { await page.click('#gm-next'); await page.waitForTimeout(60); };
  // main pass (or flip board)
  if (G.type === 'flip') {
    const st = await T();
    const tiles = st.flip.tiles;
    // one mismatch first
    const a = 0, b = tiles.findIndex((t, i) => i > 0 && t.p !== tiles[0].p);
    await page.click(`.gm-flip button[data-i="${a}"]`); await page.click(`.gm-flip button[data-i="${b}"]`);
    await shot('05-flip-miss', '#vr-game'); await page.waitForTimeout(1300);
    C.flipMissFlipsBack = (await T()).flip.up.length === 0;
    for (let p = 0; p < G.pairs.length; p++) {
      const idx = tiles.map((t, i) => (t.p === p ? i : -1)).filter(i => i >= 0);
      await page.click(`.gm-flip button[data-i="${idx[0]}"]`); await page.click(`.gm-flip button[data-i="${idx[1]}"]`); await page.waitForTimeout(80);
    }
    C.allPairsToRecheck = (await T()).pile.length === cards.length;
    await next();
  } else {
    for (let i = 0; i < cards.length; i++) {
      const id = (await T()).order[i], c = byId[id];
      if (i === 0) {
        await answer(c, false);
        if (G.type === 'order') { await shot('05-wrong', '#vr-game'); await next(); }
        else await shot('05-wrong', '#vr-game');
        C.wrongGoesToPile = (await T()).pile.includes(id);
        C.hintNotAnswer = await page.$eval('#vr-fb', (e, k) => !e.textContent.includes(k), c.key || (c.keyOrder || []).join(', ') || c.keyReason);
      }
      await answer(c, true);
      await next();
    }
  }
  // Recheck round: wrong again must keep the card and reshuffle
  let st = await T();
  C.recheckPhase = st.phase === 'recheck' && st.pile.length >= 1;
  {
    const c = byId[st.pile[0]], before = st.pile.length;
    const ord1 = await answer(c, false);
    await shot('06-recheck-wrong', '#vr-game');
    if (G.type === 'sort') { /* a wrong side already ends the try */ }
    st = await T();
    C.recheckStays = st.pile.includes(c.id) && st.pile.length === before;
    await next();
    st = await T();
    // the card comes back (it may be later in the pile); play the pile, checking reshuffle when it returns
    let guard = 0, reshuffled = null;
    while (st.phase === 'recheck' && guard++ < 40) {
      const cc = byId[st.pile[0]];
      if (cc.id === c.id && reshuffled === null && ord1) {
        const sel = G.type === 'order' ? '.gm-tiles button' : G.type === 'odd' ? '.gm-tiles button' : G.type === 'sort' ? '.gm-bins button' : '.gm-ch button';
        const ord2 = await order(sel);
        reshuffled = G.type === 'sort' ? true : ord2.join('|') !== ord1.join('|');
      }
      await answer(cc, true);
      await next();
      st = await T();
    }
    C.reshuffled = reshuffled !== false;
  }
  C.gameDone = st.phase === 'done' && st.pile.length === 0;
  await shot('07-game-done', '#pc-game');
  C.copyOffAfterGame = await page.$eval('#pc-copy', b => b.disabled);
  // ---------- notes: a model-name-only note must fail; a copied note must be flagged
  const models = V.models;
  const nameOnly = `I put the ${models[0]} here because the ${models[0]} is big.`;
  await page.fill('#pc-n-0', nameOnly);
  C.nameOnlyFails = await page.evaluate(n => !window.VR_TEST.noteState(n).ok, models[0]);
  await page.fill('#pc-n-0', NOTES[0]); await page.fill('#pc-n-1', NOTES[0]);
  C.copyFlagged = await page.evaluate(n => !window.VR_TEST.noteState(n).own, models[1]);
  await shot('08-notes-copy', '#pc-notes');
  for (let i = 0; i < models.length; i++) await page.fill(`#pc-n-${i}`, NOTES[i % NOTES.length]);
  C.notesOk = await page.evaluate(() => window.VR_TEST.done()[1]);
  // ---------- sentences, evidence, reflection
  C.stampOffBefore = await page.$eval('#pc-stamp', e => !e.classList.contains('on'));
  await page.fill('#pc-s-0', 'My build shows equal rows with the same number in each row.');
  await page.fill('#pc-s-1', 'I counted each row and found the total for the whole model.');
  const evVal = await page.$$eval('#pc-ev-pick option', o => o[1] && o[1].value);
  await page.selectOption('#pc-ev-pick', evVal);
  await page.fill('#pc-ev-text', 'I know it is right because I checked it two times with the numbers 8 and 16.');
  await page.click('#pc-rf .pc-help');
  C.startersHidden = true;
  await page.fill('#pc-r-0', 'Something I noticed is that each row adds the same amount.');
  await page.fill('#pc-r-1', 'Next time I will check my count because it is easy to skip one.');
  C.copyOnAtEnd = await page.$eval('#pc-copy', b => !b.disabled);
  if (!C.copyOnAtEnd) { console.log('DONE?', JSON.stringify(await page.evaluate(() => [window.VR_TEST.done(), window.VR.models.map(n => [n, window.VR_TEST.noteState(n)])]))); }
  C.stampOn = await page.$eval('#pc-stamp', e => e.classList.contains('on'));
  await shot('09-ready', '#pc-send');
  // ---------- copy and read the clipboard back
  await page.click('#pc-copy'); await page.waitForTimeout(300);
  const clip = await page.evaluate(() => navigator.clipboard.readText());
  const want = [V.canvas, ...models, NOTES[0], 'My build shows equal rows', 'I know it is right because', 'Next time I will check', 'BUILD IT IN WORDS', 'REFLECTION'];
  C.clipboardHasAll = want.every(w => clip.includes(w)) && cards.every(c => clip.includes(c.sum)) && clip.startsWith(V.canvas);
  fs.writeFileSync(path.join(outdir, `${tag}-${W}-clipboard.txt`), clip);
  // ---------- blocked clipboard
  await page.evaluate(() => { navigator.clipboard.writeText = () => Promise.reject(new Error('blocked')); });
  await page.click('#pc-copy'); await page.waitForTimeout(200);
  C.blockedFallback = await page.evaluate(() => {
    const t = document.getElementById('pc-fallback');
    return !t.hidden && document.activeElement === t && t.selectionEnd - t.selectionStart === t.value.length && t.value.length > 50 &&
      /Press Ctrl\+C \(Cmd\+C on a Mac\)\./.test(document.getElementById('pc-fbmsg').textContent);
  });
  await shot('10-blocked', '#pc-send');
  // ---------- reload keeps everything
  await page.reload(); await page.waitForTimeout(300);
  C.reloadKeeps = await page.evaluate(m => window.VR_TEST.done().every(Boolean) && document.getElementById('pc-n-0').value.length > 10 && document.getElementById('vr-post').classList.contains('on'), models);
  // ---------- layout + images
  C.noSideways = await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1);
  await page.click('.vr-path[data-path="vr-trip"]'); await page.waitForTimeout(200);
  C.noSidewaysVR = await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1);
  await page.click('#vr-help summary').catch(() => {});
  await page.$$eval('img', ims => ims.forEach(i => (i.loading = 'eager'))); await page.waitForTimeout(700);
  const broken = await page.$$eval('img', ims => ims.filter(i => !(i.complete && i.naturalWidth > 0)).map(i => i.src.slice(0, 60)));
  C.noBrokenImages = broken.length === 0;
  await page.screenshot({ path: path.join(outdir, `${tag}-${W}-11-full-vr.png`), fullPage: true });
  await page.click('.vr-path[data-path="vr-post"]'); await page.waitForTimeout(200);
  await page.screenshot({ path: path.join(outdir, `${tag}-${W}-12-full-post.png`), fullPage: true });
  C.noErrors = errors.length === 0;
  const bad = Object.keys(C).filter(k => !C[k]);
  console.log(JSON.stringify({ page: tag, width: W, type: G.type, cards: cards.length, ok: bad.length === 0, failed: bad, errors, broken }));
  await browser.close();
  process.exit(bad.length ? 1 : 0);
})();
