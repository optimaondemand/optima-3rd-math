/* G3 Math VR v2 engine (Field Trip with Opti, Parts 3 to 6 rules). No week words: every word comes from window.VR (built from week.json).
   Game types: deck, odd, sort, order, flip. All share one Recheck round. Postcard Day: game, notes, 2 sentences, evidence, reflection, Copy. */
(function () {
  var V = window.VR || {}, U = V.ui || {}, G = V.game || {}, PRE = V.pre || 'g3math-vr2';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  function load() { try { return JSON.parse(localStorage.getItem(PRE) || '{}'); } catch (e) { return {}; } }
  var st = load();
  function save() { try { localStorage.setItem(PRE, JSON.stringify(st)); } catch (e) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function words(s) { return String(s || '').match(/[A-Za-z0-9’'\/]+/g) || []; }
  function shuffle(a, avoid) {
    var b = a.slice(), tries = 0;
    do {
      for (var i = b.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = b[i]; b[i] = b[j]; b[j] = t; }
      tries++;
    } while (avoid && b.length > 1 && b.join('|') === avoid.join('|') && tries < 20);
    return b;
  }

  /* ---------- top: details pill, path toggle ---------- */
  var db = $('#wl-details-btn'), dd = $('#wl-details');
  if (db && dd) db.addEventListener('click', function () { var o = dd.classList.toggle('open'); db.setAttribute('aria-expanded', o); });
  function showPath(id) {
    $$('.vr-path').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-path') === id); });
    $$('.vr-pane').forEach(function (p) { p.classList.toggle('on', p.id === id); });
    st.path = id; save();
  }
  $$('.vr-path').forEach(function (b) {
    b.addEventListener('click', function () {
      showPath(b.getAttribute('data-path'));
      var p = $('#' + b.getAttribute('data-path')); if (p && p.scrollIntoView) p.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });
  if (st.path) showPath(st.path);

  /* ---------- VR path checklist ---------- */
  st.steps = st.steps || [];
  var steps = $$('.vr-step');
  function paintSteps() {
    var n = 0;
    steps.forEach(function (s, i) {
      var d = !!st.steps[i]; if (d) n++;
      s.classList.toggle('done', d);
      var b = $('.vr-chk', s); b.textContent = d ? '✓' : ''; b.setAttribute('aria-pressed', d);
    });
    var t = $('#vr-prog-t'), bar = $('#vr-prog-b');
    if (t) t.textContent = n + ' ' + U.of + ' ' + steps.length + ' ' + U.stepsDone;
    if (bar) bar.style.width = (100 * n / (steps.length || 1)) + '%';
    var sent = $('#vr-sent'); if (sent) sent.checked = !!st.sent;
    var m = $('#vr-sent-msg'); if (m) m.classList.toggle('on', !!st.sent);
  }
  steps.forEach(function (s, i) { $('.vr-chk', s).addEventListener('click', function () { st.steps[i] = !st.steps[i]; save(); paintSteps(); }); });
  var sentBox = $('#vr-sent');
  if (sentBox) sentBox.addEventListener('change', function () { st.sent = sentBox.checked; save(); paintSteps(); });
  paintSteps();
  var help = $('#vr-help');
  if (help) help.addEventListener('toggle', function () {
    if (!help.open) return;
    var f = $('iframe[data-src]', help); if (f && !f.src) f.src = f.getAttribute('data-src');
  });

  /* ---------- word tests (shared) ---------- */
  var NUMW = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen',
    'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety', 'hundred', 'thousand',
    'half', 'halves', 'third', 'thirds', 'fourth', 'fourths', 'fifth', 'fifths', 'sixth', 'sixths', 'eighth', 'eighths', 'tenth', 'tenths', 'twelfth', 'twelfths'];
  var DIG = { '0': 'zero', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten', '12': 'twelve', '20': 'twenty', '100': 'hundred' };
  var MATH = {}; (V.mathWords || []).forEach(function (w) { MATH[w.toLowerCase()] = 1; });
  function stem(w) { w = w.toLowerCase().replace(/[’']s$/, ''); if (w.length > 4 && /ies$/.test(w)) return w.slice(0, -3) + 'y'; if (w.length > 3 && /(ches|shes|xes|ses)$/.test(w)) return w.slice(0, -2); if (w.length > 3 && /s$/.test(w) && !/ss$/.test(w)) return w.slice(0, -1); return w; }
  function toks(s) { return words(s).map(function (w) { return w.toLowerCase(); }); }
  function isNum(t) { return /\d/.test(t) || NUMW.indexOf(t) >= 0; }
  function isMath(t) { return isNum(t) || !!MATH[t] || !!MATH[stem(t)]; }
  function hasNumOrMath(s) { return toks(s).some(isMath); }
  function hasNumber(s) { return toks(s).some(isNum); }
  function nameStems(name) {
    var o = {};
    toks(name).forEach(function (t) { o[stem(t)] = 1; o[t] = 1; if (DIG[t]) { o[DIG[t]] = 1; } });
    Object.keys(DIG).forEach(function (d) { if (o[DIG[d]]) o[d] = 1; });
    return o;
  }
  function detail(note, name) {
    var ns = nameStems(name);
    return toks(note).filter(function (t) { return !ns[t] && !ns[stem(t)]; });
  }
  function sameSet(a, b) {
    var A = {}, B = {}, inter = 0, uni = 0, k;
    a.forEach(function (x) { A[x] = 1; }); b.forEach(function (x) { B[x] = 1; });
    for (k in A) { uni++; if (B[k]) inter++; }
    for (k in B) if (!A[k]) uni++;
    return uni ? inter / uni : 0;
  }

  /* ---------- Postcard Day state ---------- */
  st.g = st.g || null;
  st.notes = st.notes || {}; st.sent2 = st.sent2 || ['', '']; st.ev = st.ev || { pick: '', text: '' }; st.rf = st.rf || ['', ''];
  var CARDS = G.cards || [], BYID = {};
  CARDS.forEach(function (c) { BYID[c.id] = c; });
  function newGame() {
    return { phase: G.type === 'flip' ? 'flip' : 'main', i: 0, order: CARDS.map(function (c) { return c.id; }), wrong: {}, pile: [], solved: {}, flip: { tiles: null, up: [], done: [] }, run: [], sub: 0, last: null };
  }
  if (!st.g || st.g.v !== V.gameVersion) { st.g = newGame(); st.g.v = V.gameVersion; save(); }
  var g = st.g, game = $('#vr-game');

  function gameDone() { return g.phase === 'done'; }
  function current() {
    if (g.phase === 'main') return BYID[g.order[g.i]];
    if (g.phase === 'recheck') return BYID[g.pile[0]];
    return null;
  }
  function pileLine() {
    return '<div class="gm-pile" id="gm-pile">' + esc(U.pile) + ': ' + g.pile.length + '</div>';
  }
  function fbBox() { return '<div class="vr-fb" id="vr-fb" aria-live="polite"></div>'; }
  function say(cls, t) { var f = $('#vr-fb'); if (f) { f.className = 'vr-fb ' + cls; f.textContent = t; } }
  function nextBtn(label) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'gm-next'; b.id = 'gm-next'; b.textContent = label || U.next;
    var f = $('#vr-fb'); f.parentNode.insertBefore(b, f.nextSibling); b.focus({ preventScroll: true });
    return b;
  }
  function advanceMain() {
    g.i++; g.sub = 0; g.run = [];
    if (g.i >= g.order.length) g.phase = g.pile.length ? 'recheck' : 'done';
    save(); render();
  }
  function solve(c) { g.solved[c.id] = c.sum; }
  function wrongHere(c) {
    if (g.phase === 'main') { g.wrong[c.id] = 1; if (g.pile.indexOf(c.id) < 0) g.pile.push(c.id); }
  }
  function toBack(c) { g.pile.shift(); g.pile.push(c.id); g.sub = 0; g.run = []; save(); }

  function header(c) {
    var meta;
    if (g.phase === 'main') meta = U.card + ' ' + (g.i + 1) + ' ' + U.of + ' ' + g.order.length;
    else meta = U.recheck;
    return '<div class="gm-meta">' + esc(meta) + '</div>';
  }

  /* choice-style card (deck, odd, flip recheck): one right answer, 4 choices */
  function renderChoice(c, cls) {
    g.lo = g.lo || {};
    var ord = shuffle(c.choices, g.lo[c.id]); g.lo[c.id] = ord; g.last = { id: c.id, ord: ord }; save();
    game.innerHTML = '<div class="gm-card">' + header(c) + '<div class="gm-q">' + esc(c.q) + '</div><div class="' + cls + '">' +
      ord.map(function (x) { return '<button type="button" data-v="' + esc(x) + '">' + esc(x) + '</button>'; }).join('') + '</div>' + fbBox() + '</div>' + pileLine();
    $$('.' + cls + ' button', game).forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.getAttribute('data-v');
        if (v === c.key) {
          b.classList.add('ok'); $$('.' + cls + ' button', game).forEach(function (x) { x.disabled = true; });
          solve(c);
          if (g.phase === 'recheck') g.pile.shift();
          save(); say('ok', U.ok); paintPile();
          nextBtn().addEventListener('click', function () { if (g.phase === 'main') advanceMain(); else { if (!g.pile.length) g.phase = 'done'; save(); render(); } });
        } else {
          b.classList.add('no'); b.disabled = true;
          say('no', U.notYet + ' ' + c.hint);
          if (g.phase === 'main') { wrongHere(c); save(); paintPile(); }
          else {
            $$('.' + cls + ' button', game).forEach(function (x) { x.disabled = true; });
            toBack(c); paintPile();
            nextBtn(U.backOfPile).addEventListener('click', function () { render(); });
          }
        }
      });
    });
  }
  function paintPile() { var p = $('#gm-pile'); if (p) p.textContent = U.pile + ': ' + g.pile.length; }

  /* sort + why: step 1 pick the bin, step 2 pick the reason */
  function renderSort(c) {
    var step2 = g.sub === 1;
    var opts = step2 ? c.reasons : c.bins;
    g.lo = g.lo || {};
    var ord = step2 ? shuffle(opts, g.lo[c.id]) : opts.slice();
    if (step2) g.lo[c.id] = ord;
    g.last = { id: c.id, ord: ord, sub: g.sub }; save();
    var key = step2 ? c.keyReason : c.bins[c.keyBin];
    var q = step2 ? U.why + ' ' + c.q + ' ' + U.goesIn + ' ' + c.bins[c.keyBin] + '?' : c.q;
    game.innerHTML = '<div class="gm-card">' + header(c) + '<div class="gm-q">' + esc(q) + '</div>' +
      '<div class="gm-meta">' + esc(step2 ? U.sortStep2 : U.sortStep1) + '</div>' +
      '<div class="' + (step2 ? 'gm-ch' : 'gm-bins') + '">' + ord.map(function (x) { return '<button type="button" data-v="' + esc(x) + '">' + esc(x) + '</button>'; }).join('') + '</div>' + fbBox() + '</div>' + pileLine();
    $$('.gm-card button', game).forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.getAttribute('data-v');
        if (v === key) {
          b.classList.add('ok'); $$('.gm-card button', game).forEach(function (x) { x.disabled = true; });
          if (!step2) { g.sub = 1; save(); say('ok', U.okSort); nextBtn(U.next).addEventListener('click', render); return; }
          solve(c); g.sub = 0;
          if (g.phase === 'recheck') g.pile.shift();
          save(); say('ok', U.ok); paintPile();
          nextBtn().addEventListener('click', function () { if (g.phase === 'main') advanceMain(); else { if (!g.pile.length) g.phase = 'done'; save(); render(); } });
        } else {
          b.classList.add('no'); b.disabled = true; say('no', U.notYet + ' ' + c.hint);
          if (g.phase === 'main') { wrongHere(c); save(); paintPile(); }
          else { $$('.gm-card button', game).forEach(function (x) { x.disabled = true; }); toBack(c); paintPile(); nextBtn(U.backOfPile).addEventListener('click', render); }
        }
      });
    });
  }

  /* order: tap in order, one wrong tap means a clean run again */
  function renderOrder(c) {
    g.lo = g.lo || {};
    var prev = g.lo[c.id];
    var ord = (g.run.length && prev) ? prev : shuffle(c.items, prev);
    g.lo[c.id] = ord;
    g.last = { id: c.id, ord: ord }; save();
    game.innerHTML = '<div class="gm-card">' + header(c) + '<div class="gm-q">' + esc(c.q) + '</div><div class="gm-tiles">' +
      ord.map(function (x) { var k = g.run.indexOf(x); return '<button type="button" data-v="' + esc(x) + '"' + (k >= 0 ? ' class="picked" disabled' : '') + '>' + (k >= 0 ? '<span class="ord">' + (k + 1) + '</span>' : '') + esc(x) + '</button>'; }).join('') +
      '</div>' + fbBox() + '</div>' + pileLine();
    $$('.gm-tiles button', game).forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.getAttribute('data-v');
        if (v === c.keyOrder[g.run.length]) {
          g.run.push(v); save();
          if (g.run.length === c.keyOrder.length) {
            solve(c); g.run = [];
            if (g.phase === 'recheck') g.pile.shift();
            save();
            b.classList.add('picked'); b.innerHTML = '<span class="ord">' + c.keyOrder.length + '</span>' + esc(v);
            $$('.gm-tiles button', game).forEach(function (x) { x.disabled = true; });
            say('ok', U.ok); paintPile(); paintAll();
            nextBtn().addEventListener('click', function () { if (g.phase === 'main') advanceMain(); else { if (!g.pile.length) g.phase = 'done'; save(); render(); } });
            return;
          }
          b.classList.add('picked'); b.disabled = true; b.innerHTML = '<span class="ord">' + g.run.length + '</span>' + esc(v);
        } else {
          g.run = []; save();
          $$('.gm-tiles button', game).forEach(function (x) { x.disabled = true; });
          b.classList.add('no');
          say('no', U.notYet + ' ' + c.hint + ' ' + U.cleanRun);
          if (g.phase === 'main') { wrongHere(c); save(); paintPile(); g.last = null; nextBtn(U.tryAgain).addEventListener('click', render); }
          else { toBack(c); paintPile(); nextBtn(U.backOfPile).addEventListener('click', render); }
        }
      });
    });
  }

  /* flip: memory pairs; then every pair goes to the Recheck round */
  function renderFlip() {
    var F = g.flip;
    if (!F.tiles) { var t = []; (G.pairs || []).forEach(function (p, i) { t.push({ p: i, s: p.a }); t.push({ p: i, s: p.b }); }); F.tiles = shuffle(t); save(); }
    game.innerHTML = '<div class="gm-card"><div class="gm-meta">' + esc(U.flipMeta) + '</div><div class="gm-q">' + esc(G.flipQ) + '</div><div class="gm-flip">' +
      F.tiles.map(function (t, i) { var up = F.up.indexOf(i) >= 0, dn = F.done.indexOf(i) >= 0; return '<button type="button" data-i="' + i + '" class="' + (dn ? 'done' : up ? 'up' : '') + '" aria-label="' + (up || dn ? esc(t.s) : esc(U.card) + ' ' + (i + 1)) + '">' + (up || dn ? esc(t.s) : '?') + '</button>'; }).join('') +
      '</div>' + fbBox() + '</div>';
    $$('.gm-flip button', game).forEach(function (b) {
      b.addEventListener('click', function () {
        var i = +b.getAttribute('data-i');
        if (F.done.indexOf(i) >= 0 || F.up.indexOf(i) >= 0 || F.up.length >= 2) return;
        F.up.push(i); save(); renderFlipKeep();
        if (F.up.length === 2) {
          var a = F.tiles[F.up[0]], c = F.tiles[F.up[1]];
          if (a.p === c.p) { F.done.push(F.up[0], F.up[1]); F.up = []; save(); renderFlipKeep(); say('ok', U.okPair); if (F.done.length === F.tiles.length) { g.phase = 'recheck'; g.pile = CARDS.map(function (x) { return x.id; }); save(); nextBtn(U.startRecheck).addEventListener('click', render); } }
          else { say('no', U.noPair); setTimeout(function () { F.up = []; save(); renderFlipKeep(); }, 1100); }
        }
      });
    });
  }
  function renderFlipKeep() { var f = $('#vr-fb'), keep = f ? [f.className, f.textContent] : null; renderFlip(); if (keep) { var f2 = $('#vr-fb'); f2.className = keep[0]; f2.textContent = keep[1]; } }

  function renderDone() {
    var list = CARDS.map(function (c) { return '<li>' + esc(g.solved[c.id] || '') + '</li>'; }).join('');
    game.innerHTML = '<div class="gm-card"><div class="gm-meta">' + esc(U.gameDoneMeta) + '</div><div class="vr-fb ok">' + esc(U.gameDone) + '</div><ul class="gm-sum">' + list + '</ul></div>';
  }
  function render() {
    if (!game) return;
    if (g.phase === 'recheck' && !g.pile.length) { g.phase = 'done'; save(); }
    if (g.phase === 'flip') renderFlip();
    else if (g.phase === 'done') renderDone();
    else {
      var c = current();
      if (G.type === 'sort') renderSort(c);
      else if (G.type === 'order') renderOrder(c);
      else renderChoice(c, G.type === 'odd' ? 'gm-tiles' : 'gm-ch');
    }
    paintAll();
  }

  /* ---------- notes, sentences, evidence, reflection ---------- */
  function light(el, list) {
    el.innerHTML = list.map(function (x) { return '<span class="' + (x[1] ? 'ok' : (x[2] ? 'bad' : '')) + '">' + (x[1] ? '✓ ' : '') + esc(x[0]) + '</span>'; }).join('');
  }
  function noteState(name) {
    var t = st.notes[name] || '', w = toks(t), d = detail(t, name);
    var own = true;
    (V.models || []).forEach(function (other) {
      if (other === name) return;
      var o = st.notes[other] || ''; if (!o.trim() || !t.trim()) return;
      var dOther = detail(o, other);
      if (o.trim().toLowerCase() === t.trim().toLowerCase() || (d.length >= 4 && sameSet(d, dOther) >= 0.8)) own = false;
    });
    var s = { w: w.length >= 8, m: d.some(isMath), y: w.indexOf('because') >= 0 || w.indexOf('shows') >= 0, own: own && w.length > 0 };
    s.ok = s.w && s.m && s.y && s.own;
    return s;
  }
  function sentState(t) {
    t = (t || '').trim();
    var s = { w: words(t).length >= 6, cap: /^[A-Z0-9]/.test(t), end: /[.!?]["”’]?$/.test(t), m: hasNumOrMath(t) };
    s.ok = s.w && s.cap && s.end && s.m; return s;
  }
  function done() {
    var notesOk = (V.models || []).every(function (n) { return noteState(n).ok; });
    var s1 = sentState(st.sent2[0]), s2 = sentState(st.sent2[1]);
    var sentOk = s1.ok && s2.ok && (words(st.sent2[0]).length + words(st.sent2[1]).length) >= 14;
    var evOk = !!st.ev.pick && words(st.ev.text).length >= 10 && hasNumber(st.ev.text);
    var r = st.rf, rw = words(r[0]).length + words(r[1]).length;
    var rfOk = words(r[0]).length >= 5 && words(r[1]).length >= 5 && rw >= 14 && /\bbecause\b/i.test(r[0] + ' ' + r[1]);
    return [gameDone(), notesOk, sentOk, evOk, rfOk];
  }
  function paintAll() {
    var d = done(), n = d.filter(Boolean).length;
    $$('#pc-check li').forEach(function (li, i) { li.classList.toggle('ok', !!d[i]); $('i', li).textContent = d[i] ? '✓' : ''; });
    var cnt = $('#pc-count'); if (cnt) cnt.textContent = n + ' ' + U.of + ' ' + d.length;
    (V.models || []).forEach(function (name, i) {
      var el = $('#pc-nl-' + i); if (!el) return;
      var s = noteState(name), typed = (st.notes[name] || '').trim().length > 0;
      light(el, [[U.lW8, s.w], [U.lMath, s.m], [U.lWhy, s.y], [U.lOwn, s.own, typed && !s.own]]);
    });
    [0, 1].forEach(function (i) {
      var el = $('#pc-sl-' + i); if (!el) return; var s = sentState(st.sent2[i]);
      light(el, [[U.lW6, s.w], [U.lCap, s.cap], [U.lEnd, s.end], [U.lMath, s.m]]);
    });
    var tot = $('#pc-stot'); if (tot) { var tw = words(st.sent2[0]).length + words(st.sent2[1]).length; tot.textContent = tw + ' ' + U.of + ' 14 ' + U.wordsWord; tot.className = 'pc-legend' + (tw >= 14 ? ' ok' : ''); }
    var evl = $('#pc-evl'); if (evl) light(evl, [[U.lPick, !!st.ev.pick], [U.lW10, words(st.ev.text).length >= 10], [U.lNum, hasNumber(st.ev.text)]]);
    var rfl = $('#pc-rfl'); if (rfl) { var r = st.rf; light(rfl, [[U.lBoth, words(r[0]).length >= 5 && words(r[1]).length >= 5], [U.lW14, words(r[0]).length + words(r[1]).length >= 14], [U.lBecause, /\bbecause\b/i.test(r[0] + ' ' + r[1])]]); }
    var sel = $('#pc-ev-pick');
    if (sel) {
      var have = CARDS.filter(function (c) { return g.solved[c.id]; });
      var cur = sel.value;
      var opts = '<option value="">' + esc(U.pickOne) + '</option>' + have.map(function (c) { return '<option value="' + esc(c.id) + '"' + (st.ev.pick === c.id ? ' selected' : '') + '>' + esc(c.sum) + '</option>'; }).join('');
      if (sel.getAttribute('data-n') !== String(have.length)) { sel.innerHTML = opts; sel.setAttribute('data-n', have.length); }
      if (st.ev.pick && !g.solved[st.ev.pick]) { st.ev.pick = ''; save(); }
      sel.disabled = !have.length;
      void cur;
    }
    var all = n === d.length, cp = $('#pc-copy'), lk = $('#pc-lock'), stp = $('#pc-stamp');
    if (cp) cp.disabled = !all;
    if (lk) { lk.textContent = all ? U.unlocked : U.locked + ' ' + n + ' ' + U.of + ' ' + d.length; lk.className = 'pc-lock' + (all ? ' ok' : ''); }
    if (stp) stp.classList.toggle('on', all);
  }
  $$('.pc-note textarea').forEach(function (t) {
    var name = t.getAttribute('data-model'); t.value = st.notes[name] || '';
    t.addEventListener('input', function () { st.notes[name] = t.value; save(); paintAll(); });
  });
  $$('textarea[data-sent]').forEach(function (t) {
    var i = +t.getAttribute('data-sent'); t.value = st.sent2[i] || '';
    t.addEventListener('input', function () { st.sent2[i] = t.value; save(); paintAll(); });
  });
  $$('textarea[data-rf]').forEach(function (t) {
    var i = +t.getAttribute('data-rf'); t.value = st.rf[i] || '';
    t.addEventListener('input', function () { st.rf[i] = t.value; save(); paintAll(); });
  });
  var evt = $('#pc-ev-text'); if (evt) { evt.value = st.ev.text || ''; evt.addEventListener('input', function () { st.ev.text = evt.value; save(); paintAll(); }); }
  var evs = $('#pc-ev-pick'); if (evs) evs.addEventListener('change', function () { st.ev.pick = evs.value; save(); paintAll(); });
  $$('.pc-help').forEach(function (b) {
    b.addEventListener('click', function () { var box = $('#' + b.getAttribute('aria-controls')); box.hidden = !box.hidden; b.setAttribute('aria-expanded', !box.hidden); });
  });

  /* ---------- Copy my postcard ---------- */
  function postcardText() {
    var L = [], h = function (t) { L.push(''); L.push(t.toUpperCase()); };
    L.push(V.canvas); L.push(U.pcLine + ' · ' + U.weekWord + ' ' + V.week + ' · ' + V.title);
    h(U.hGame); CARDS.forEach(function (c) { L.push('• ' + (g.solved[c.id] || '')); }); L.push(U.pile + ': 0');
    h(U.hNotes); (V.models || []).forEach(function (n) { L.push(n + ': ' + (st.notes[n] || '').trim()); });
    h(U.hSent); L.push('1. ' + st.sent2[0].trim()); L.push('2. ' + st.sent2[1].trim());
    h(U.hEv); L.push(U.evAnswer + ': ' + ((BYID[st.ev.pick] || {}).sum || '')); L.push(U.evHow + ': ' + st.ev.text.trim());
    h(U.hRf); L.push(U.rf1 + ': ' + st.rf[0].trim()); L.push(U.rf2 + ': ' + st.rf[1].trim());
    return L.join('\n');
  }
  var cp = $('#pc-copy'), fb = $('#pc-fallback'), fbm = $('#pc-fbmsg');
  function fallback(text) {
    fb.hidden = false; fb.value = text; fb.focus(); fb.select();
    try { fb.setSelectionRange(0, text.length); } catch (e) {}
    fbm.textContent = U.pressCopy;
  }
  if (cp) cp.addEventListener('click', function () {
    if (cp.disabled) return;
    var text = postcardText();
    var ok = function () { fb.hidden = true; fbm.textContent = U.copied; };
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(ok, function () { fallback(text); });
      else fallback(text);
    } catch (e) { fallback(text); }
  });

  if (game) render(); else paintAll();
  window.VR_TEST = { state: st, render: render, done: done, text: postcardText, noteState: noteState };
})();
