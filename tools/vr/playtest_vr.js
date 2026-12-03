// Plays one G3 MATH VR page end to end and screenshots each part.
//   node playtest_vr.js <page.html> <width> <outdir>
// Prints one line: errors, steps, badge, game, words, stamp, pdf, help images, sideways.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const [file, width = '1150', outdir = 'out/pt'] = process.argv.slice(2);
  const W = +width; fs.mkdirSync(outdir, { recursive: true });
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: W, height: 900 } });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error' && !/youtube|net::|Failed to load resource/i.test(m.text())) errors.push(m.text()); });
  await page.goto('file://' + path.resolve(file));
  await page.evaluate(() => { try { localStorage.clear(); } catch (e) {} });
  await page.reload();
  const shot = async (name, sel) => {
    const p = path.join(outdir, `${W}-${name}.png`);
    if (sel) { const el = await page.$(sel); if (el) { await el.screenshot({ path: p }); return; } }
    await page.screenshot({ path: p, fullPage: false });
  };
  await shot('01-top');
  await shot('02-hook', '.vr-sheet');
  // VR path
  const n = await page.$$eval('.vr-step', s => s.length);
  await shot('03-step1', '.vr-step[data-step="0"]');
  await shot('04-step3', '.vr-step[data-step="2"]');
  for (let i = 0; i < n; i++) await page.click(`.vr-step[data-step="${i}"] .vr-chk`);
  await page.check('#vr-sent');
  const badge = await page.$eval('#vr-badge', e => e.classList.contains('on'));
  await shot('05-badge', '#vr-badge');
  // help drawer
  await page.click('#vr-help summary');
  await page.$$eval('#vr-help img', ims => ims.forEach(i => i.loading = 'eager'));
  await page.waitForTimeout(500);
  const helpImgs = await page.$$eval('#vr-help img', ims => ims.filter(i => i.complete && i.naturalWidth > 0).length + '/' + ims.length);
  await shot('06-help', '#vr-help');
  // Postcard Day: pie builder. Tap, drag, overshoot, wrong sign, right sign.
  await page.click('.vr-path[data-path="vr-post"]');
  await page.waitForTimeout(300);
  await shot('07-post', '#vr-post .wl-card');
  const rounds = await page.evaluate(() => window.VR.game.rounds);
  let g = 0;
  for (const r of rounds) {
    for (const side of ['a', 'b']) {
      const n = r[side].n;
      // first slice by drag, the rest by tap; on round 1 plate A, overshoot then take one off
      const s = await page.$('#pg-slice'), p = await page.$('.pg-plate.live');
      const sb = await s.boundingBox(), pb = await p.boundingBox();
      await page.mouse.move(sb.x + sb.width / 2, sb.y + sb.height / 2); await page.mouse.down();
      await page.mouse.move(pb.x + pb.width / 2, pb.y + pb.height / 2, { steps: 8 }); await page.mouse.up();
      if (g === 0 && side === 'a') {
        for (let i = 1; i < n + 1; i++) await page.click('#pg-slice');
        await shot('08-over', '#vr-game');
        await page.click('#pg-undo');
      } else {
        for (let i = 1; i < n; i++) await page.click('#pg-slice');
      }
      await page.waitForTimeout(1100);
    }
    const wrong = ['<', '>', '='].find(x => x !== r.sign);
    await page.click(`.pg-card[data-s="${wrong}"]`);
    if (g === 0) await shot('09-sign-miss', '#vr-game');
    // right sign by drag into the slot
    const c = await page.$(`.pg-card[data-s="${r.sign}"]`), sl = await page.$('#pg-slot');
    const cb = await c.boundingBox(), lb = await sl.boundingBox();
    await page.mouse.move(cb.x + cb.width / 2, cb.y + cb.height / 2); await page.mouse.down();
    await page.mouse.move(lb.x + lb.width / 2, lb.y + lb.height / 2, { steps: 8 }); await page.mouse.up();
    if (g === 0) await shot('10-sign-ok', '#vr-game');
    await page.waitForTimeout(2800);
    g++;
  }
  const lit = await page.$$eval('.pg-mini', f => f.length);
  await page.fill('#vr-write textarea[data-w="0"]', '2 eighths is less than 4 eighths because the slices are the same size and 4 is more.');
  await page.fill('#vr-write textarea[data-w="1"]', '2 fifths is greater than 2 twelfths because fifths are bigger slices.');
  await page.click('#vr-write .vr-chips button');
  const words = await page.$eval('#vr-count', e => e.textContent);
  const stamp = await page.$eval('#vr-stamp', e => e.classList.contains('on'));
  await shot('11-post-done', '#vr-post .wl-card');
  await page.fill('#vr-name', 'Ava');
  const [pop] = await Promise.all([page.waitForEvent('popup', { timeout: 4000 }).catch(() => null), page.click('#vr-pdf')]);
  let pdf = 'no popup';
  if (pop) { await pop.waitForLoadState(); pdf = (await pop.content()).includes('My pies') ? 'ok' : 'bad'; await pop.screenshot({ path: path.join(outdir, `${W}-12-pdf.png`), fullPage: true }); }
  const sideways = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
  await page.screenshot({ path: path.join(outdir, `${W}-13-full.png`), fullPage: true });
  console.log(JSON.stringify({ width: W, errors, steps: n, badge, help: helpImgs, game: `${g}/${rounds.length}`, lit, words, stamp, pdf, sideways }));
  await browser.close();
})();
