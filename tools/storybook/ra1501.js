const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1150, height: 1000 } });
 await p.route(/github\.io|githubusercontent|googleapis|gstatic/, r => r.abort());
 await p.addInitScript(() => { window.__said = []; Object.defineProperty(window, 'speechSynthesis', { configurable: true, value: { speak(u) { window.__said.push(u.text); setTimeout(() => u.onend && u.onend(), 1); }, cancel() {}, pause() {}, resume() {}, getVoices() { return []; }, speaking: false, paused: false } }); window.SpeechSynthesisUtterance = function (t) { this.text = t; }; });
 await p.goto('http://localhost:8114/g3-storybook-preview-3-15-01.html'); await p.waitForTimeout(1200);
 for (const [tab, st] of [['warmup', 0], ['learn', 1], ['learn', 2], ['learn', 3], ['swyk', 0]]) {
  await p.evaluate(([t, st]) => { window.__said = []; document.querySelector(`.sb-tab[data-tab="${t}"]`).click(); if (st) document.querySelector(`.sb-pstep[data-st="${st}"]`).click(); }, [tab, st]); await p.waitForTimeout(400);
  await p.evaluate(() => document.querySelector('#sb-read').click()); await p.waitForTimeout(300); if (!(await p.evaluate(() => window.__said.length))) { await p.evaluate(() => document.querySelector('#sb-read').click()); } await p.waitForTimeout(6000);
  const s = await p.evaluate(() => window.__said);
  console.log(tab + (st ? ' st' + st : ''), s.length, 'sentences; bad:', s.filter(x => /\b\d{4,}\b(?!¢)|3 15 01/.test(x)).slice(0, 4), '| sample:', s.slice(0, 2).join(' / ').slice(0, 160));
  await p.evaluate(() => { const st = [...document.querySelectorAll('button')].find(b => /Stop/.test(b.textContent)); if (st) st.click(); });
 }
 await b.close(); })();
