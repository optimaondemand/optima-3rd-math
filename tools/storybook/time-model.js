  /* ══════════════════════════════════════════════════════════════
     MODS.time — Chapter 14 "Time" (Ancient Timekeeping). Added 2026-11-29.
     data-do:
       clock    — an analog clock face.
                  data-mode "read": the clock shows data-h:data-m (data-ampm am|pm); the student types the
                    hour, the minutes and taps a.m./p.m., then checks. Catches the "hour hand is near the next
                    number, so it must be that hour" misread (e.g. 7:55 read as 8:55). flags 'clock'.
                  data-mode "set": hour −/+ and minute −/+ steppers move the hands; the student makes the hands
                    show data-h:data-m, then checks. flags 'setclock' (override with data-flag).
       convert  — the 60-regroup "time bar". data-units "h-min" (60 min = 1 h) or "min-s" (60 s = 1 min).
                  Build a quantity from whole 60-chunks + a leftover; the bar + readout show it both ways
                  (mixed ↔ single unit); Record rows to a table. flags 'convert' at ≥2 recorded rows.
                  data-switch="1" adds a toggle between the two unit pairs.
       timeline — elapsed-time number line (count on, count back, drag). Parameters and behaviour are documented on
                  tTimeline itself, below; keep that block and the code in step.
     Palette: stone face, navy hour hand, bronze minute hand. Source of record: tools/storybook/time-model.js.
     ══════════════════════════════════════════════════════════════ */
  var TIME = { face: '#FBF6EA', rim: '#7C3A16', rim2: '#C9A227', hour: '#0E1C42', minute: '#B5651D', sec: '#B23A2E', ink: '#0E1C42', ok: '#1E7A4C', bad: '#B23A2E', tick: '#9A8558', sand: '#E7D8B0', bar: '#C0632F', barLine: '#7C3A16', lead: '#6B46C1', grid: '#C9CFDC', amBand: '#FDF4E3', pmBand: '#E9EEF8', noon: '#0E1C42' };
  function tText(svg, x, y, s, c, fs, an) { return NS('text', { x: x, y: y, 'text-anchor': an || 'middle', 'font-size': fs || 16, 'font-weight': 900, fill: c || TIME.ink, text: s, 'pointer-events': 'none' }, svg); }
  function pad2(n) { n = String(n); return n.length < 2 ? '0' + n : n; }
  function tHourFrac(h, m) { return ((h % 12) + m / 60) / 12; }

  function tClockFace(svg, cx, cy, R) {
    NS('circle', { cx: cx, cy: cy, r: R, fill: TIME.face, stroke: TIME.rim, 'stroke-width': 5 }, svg);
    NS('circle', { cx: cx, cy: cy, r: R - 7, fill: 'none', stroke: TIME.rim2, 'stroke-width': 2 }, svg);
    for (var i = 0; i < 60; i++) {
      var a = (i / 60) * 2 * Math.PI - Math.PI / 2, big = (i % 5 === 0);
      var r1 = R - (big ? 16 : 9), r2 = R - 4;
      NS('line', { x1: cx + r1 * Math.cos(a), y1: cy + r1 * Math.sin(a), x2: cx + r2 * Math.cos(a), y2: cy + r2 * Math.sin(a), stroke: big ? TIME.rim : TIME.tick, 'stroke-width': big ? 3 : 1.5, 'pointer-events': 'none' }, svg);
    }
    for (var h = 1; h <= 12; h++) {
      var a2 = (h / 12) * 2 * Math.PI - Math.PI / 2, rr = R - 34;
      tText(svg, cx + rr * Math.cos(a2), cy + rr * Math.sin(a2) + 7, String(h), TIME.ink, Math.round(R * 0.17));
    }
  }
  function tHand(svg, cx, cy, frac, len, color, w) {
    var a = frac * 2 * Math.PI - Math.PI / 2;
    NS('line', { x1: cx, y1: cy, x2: cx + len * Math.cos(a), y2: cy + len * Math.sin(a), stroke: color, 'stroke-width': w, 'stroke-linecap': 'round', 'pointer-events': 'none' }, svg);
  }
  function tHands(svg, cx, cy, R, h, m, withSec) {
    if (withSec) tHand(svg, cx, cy, m % 1 ? (m % 1) : 0, R * 0.86, TIME.sec, 1.5);
    tHand(svg, cx, cy, tHourFrac(h, m), R * 0.52, TIME.hour, 7);
    tHand(svg, cx, cy, m / 60, R * 0.80, TIME.minute, 5);
    NS('circle', { cx: cx, cy: cy, r: 6, fill: TIME.ink }, svg);
  }

  /* ── clock ─────────────────────────────────────────────────── */
  function tClock(box) {
    var mode = box.dataset.mode || 'read';
    var tH = +box.dataset.h || 3, tM = box.dataset.m == null ? 0 : +box.dataset.m, tAP = (box.dataset.ampm || 'am').toLowerCase();
    var name = box.dataset.name || ('clock-' + mode), fl = box.dataset.flag || (mode === 'set' ? 'setclock' : 'clock');

    if (mode === 'set') {
      var S = mstate(name, { h: 12, m: 0 });
      box.innerHTML = '<div class="sb-time" style="text-align:center"><div style="font-weight:800;color:#5B6478;margin-bottom:4px">Make the hands show <b style="color:#0E1C42">' + tH + ':' + pad2(tM) + '</b></div><svg role="group" aria-label="A clock. Use the buttons to move the hands."></svg></div>' +
        '<div class="sb-row" style="justify-content:center;gap:8px;margin-top:6px;flex-wrap:wrap">' +
        'hour <button type="button" class="sb-btn sm c-hm">−</button><b class="c-h" style="min-width:1.6em;display:inline-block;text-align:center"></b><button type="button" class="sb-btn sm c-hp">+</button>' +
        '&nbsp; minute <button type="button" class="sb-btn sm c-mm5">−5</button><button type="button" class="sb-btn sm c-mm">−1</button><b class="c-m" style="min-width:2.4em;display:inline-block;text-align:center"></b><button type="button" class="sb-btn sm c-mp">+1</button><button type="button" class="sb-btn sm c-mp5">+5</button></div>' +
        '<div class="sb-row" style="justify-content:center;gap:10px;margin-top:6px"><button type="button" class="sb-btn sm c-check">Check the hands</button><span class="sb-time-msg" aria-live="polite" style="font-weight:800;color:#5B6478"></span></div>';
      var svg = $('svg', box), msg = $('.sb-time-msg', box);
      function sdraw() {
        var w = Math.min(box.clientWidth || 320, 320), R = w / 2 - 8, cx = w / 2, cy = w / 2;
        svg.setAttribute('viewBox', '0 0 ' + w + ' ' + w); svg.innerHTML = '';
        tClockFace(svg, cx, cy, R); tHands(svg, cx, cy, R, S.h, S.m);
        $('.c-h', box).textContent = S.h; $('.c-m', box).textContent = pad2(S.m);
      }
      function setH(d) { S.h = ((S.h - 1 + d + 12) % 12) + 1; save(); pluck(HZ.D5); sdraw(); }
      function setM(d) { S.m = (S.m + d + 60) % 60; save(); pluck(HZ.D5); sdraw(); }
      $('.c-hp', box).addEventListener('click', function () { setH(1); }); $('.c-hm', box).addEventListener('click', function () { setH(-1); });
      $('.c-mp', box).addEventListener('click', function () { setM(1); }); $('.c-mm', box).addEventListener('click', function () { setM(-1); });
      $('.c-mp5', box).addEventListener('click', function () { setM(5); }); $('.c-mm5', box).addEventListener('click', function () { setM(-5); });
      $('.c-check', box).addEventListener('click', function () {
        if (S.h === tH && S.m === tM) { msg.innerHTML = '<span style="color:' + TIME.ok + '">✓ The hands show ' + tH + ':' + pad2(tM) + '.</span>'; flag(box, fl); pluck(HZ.C5); }
        else { flag(box, fl, false); pluck(HZ.D4);
          if (S.h === tH) msg.textContent = 'The hour is right. Move the minute hand to ' + tM + ' minutes.';
          else if (S.m === tM) msg.textContent = 'The minutes are right. Move the hour hand to the ' + tH + '.';
          else msg.textContent = 'Not yet. Set the hour to ' + tH + ' and the minutes to ' + tM + '.';
        }
      });
      onWidth(box, sdraw); sdraw(); return;
    }

    /* read mode */
    var S2 = mstate(name, { done: 0 });
    box.innerHTML = '<div class="sb-time" style="text-align:center"><svg role="group" aria-label="A clock showing a time to read."></svg></div>' +
      '<div class="sb-row" style="justify-content:center;gap:8px;margin-top:8px;flex-wrap:wrap;align-items:center">' +
      'The clock shows <input class="sb-ans r-h" inputmode="numeric" autocomplete="off" aria-label="hour" style="width:3em">:<input class="sb-ans r-m" inputmode="numeric" autocomplete="off" aria-label="minutes" style="width:3em">' +
      '&nbsp;<button type="button" class="sb-btn sm r-am" aria-pressed="false">a.m.</button><button type="button" class="sb-btn sm r-pm" aria-pressed="false">p.m.</button>' +
      '&nbsp;<button type="button" class="sb-btn sm r-check">Check</button></div>' +
      '<div class="sb-time-msg" aria-live="polite" style="text-align:center;font-weight:800;color:#5B6478;margin-top:6px"></div>';
    var svg2 = $('svg', box), msg2 = $('.sb-time-msg', box), pick = { ap: '' };
    function rdraw() {
      var w = Math.min(box.clientWidth || 320, 320), R = w / 2 - 8, cx = w / 2, cy = w / 2;
      svg2.setAttribute('viewBox', '0 0 ' + w + ' ' + w); svg2.innerHTML = '';
      tClockFace(svg2, cx, cy, R); tHands(svg2, cx, cy, R, tH, tM, true);
    }
    function setAP(v) { pick.ap = v; $('.r-am', box).setAttribute('aria-pressed', v === 'am'); $('.r-pm', box).setAttribute('aria-pressed', v === 'pm'); $('.r-am', box).classList.toggle('on', v === 'am'); $('.r-pm', box).classList.toggle('on', v === 'pm'); }
    $('.r-am', box).addEventListener('click', function () { setAP('am'); }); $('.r-pm', box).addEventListener('click', function () { setAP('pm'); });
    $('.r-check', box).addEventListener('click', function () {
      var h = parseInt($('.r-h', box).value, 10), m = parseInt($('.r-m', box).value, 10);
      if (isNaN(h) || isNaN(m)) { msg2.textContent = 'Type the hour and the minutes the clock shows.'; return; }
      var nearNext = (tM >= 35);                               // hour hand sits close to the next number
      if (h === (tH % 12) + 1 && nearNext && m === tM) { flag(box, fl, false); pluck(HZ.D4); msg2.innerHTML = 'Look again at the hour hand. It is <b>almost</b> at the ' + ((tH % 12) + 1) + ', but it has not reached it yet — so the hour is still <b>' + tH + '</b>. The time is ' + tH + ':' + pad2(tM) + '.'; return; }
      if (h !== tH) { flag(box, fl, false); pluck(HZ.D4); msg2.textContent = 'Not the right hour. The short hour hand points to (or just past) the hour number. Which number has it passed?'; return; }
      if (m !== tM) { flag(box, fl, false); pluck(HZ.D4); msg2.textContent = 'The hour is right. Count the minute marks from the 12 to the long hand, by fives.'; return; }
      if (pick.ap && pick.ap !== tAP) { flag(box, fl, false); pluck(HZ.D4); msg2.textContent = 'The time ' + tH + ':' + pad2(tM) + ' is right. Check a.m. or p.m. again — is this before noon or after?'; return; }
      msg2.innerHTML = '<span style="color:' + TIME.ok + '">✓ ' + tH + ':' + pad2(tM) + (pick.ap ? ' ' + pick.ap + '.' : '.') + ' You read it right.</span>'; flag(box, fl); pluck(HZ.C5);
    });
    onWidth(box, rdraw); rdraw();
  }

  /* ── convert: the 60-regroup time bar ──────────────────────── */
  function tConvert(box) {
    var name = box.dataset.name || 'convert';
    var UNITS = { 'h-min': { big: 'h', small: 'min', bigW: 'hour', smallW: 'minute', per: 60 }, 'min-s': { big: 'min', small: 's', bigW: 'minute', smallW: 'second', per: 60 } };
    var S = mstate(name, { u: box.dataset.units || 'h-min', b: 1, s: 0, rows: [] });
    var canSwitch = box.dataset.switch === '1';
    box.innerHTML = '<div class="sb-time"><svg role="group" aria-label="A time bar made of sixty-unit chunks and a leftover."></svg></div>' +
      '<div class="sb-row" style="justify-content:center;gap:8px;margin-top:6px;flex-wrap:wrap">' +
      '<span class="cv-bl"></span> <button type="button" class="sb-btn sm cv-bm">−</button><b class="cv-b" style="min-width:1.4em;display:inline-block;text-align:center"></b><button type="button" class="sb-btn sm cv-bp">+</button>' +
      '&nbsp; <span class="cv-sl"></span> <button type="button" class="sb-btn sm cv-sm">−</button><b class="cv-s" style="min-width:2.2em;display:inline-block;text-align:center"></b><button type="button" class="sb-btn sm cv-sp">+</button>' +
      '&nbsp;<button type="button" class="sb-btn sm cv-rec">＋ Record this time</button>' +
      (canSwitch ? '&nbsp;<button type="button" class="sb-btn sm ghost cv-sw">⇄ switch units</button>' : '') + '</div>' +
      '<div class="sb-time-msg" aria-live="polite" style="text-align:center;font-weight:800;color:#5B6478;margin-top:6px"></div>' +
      '<table class="sb-mtable" style="margin:8px auto 0;border-collapse:collapse"><thead><tr><th class="cv-th1"></th><th class="cv-th2"></th><th>as one unit</th></tr></thead><tbody></tbody></table>';
    var svg = $('svg', box), msg = $('.sb-time-msg', box), tb = $('tbody', box);
    function U() { return UNITS[S.u]; }
    function single() { return S.b * U().per + S.s; }
    function draw() {
      var u = U();
      $('.cv-bl', box).textContent = u.bigW + 's'; $('.cv-sl', box).textContent = u.smallW + 's';
      $('.cv-b', box).textContent = S.b; $('.cv-s', box).textContent = S.s;
      $('.cv-th1', box).innerHTML = u.bigW + 's &amp; ' + u.smallW + 's'; $('.cv-th2', box).textContent = u.smallW + 's';
      // bar: S.b full chunks of 60 + a partial chunk of S.s
      var maxW = Math.min(box.clientWidth || 600, 600), ch = Math.min(96, Math.floor((maxW - 30) / Math.max(1, S.b + (S.s ? 1 : 0)))), H = 54, pad = 12;
      var nSeg = S.b + (S.s ? 1 : 0), W = pad * 2 + Math.max(1, nSeg) * ch;
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + (H + 26)); svg.innerHTML = '';
      for (var i = 0; i < S.b; i++) {
        NS('rect', { x: pad + i * ch + 2, y: 8, width: ch - 4, height: H, rx: 6, fill: TIME.bar, stroke: TIME.barLine, 'stroke-width': 2 }, svg);
        tText(svg, pad + i * ch + ch / 2, 8 + H / 2 + 6, '60', '#fff', 18);
        tText(svg, pad + i * ch + ch / 2, H + 24, '1 ' + u.big, TIME.tick, 12);
      }
      if (S.s) {
        var pw = Math.max(10, Math.round((ch - 4) * S.s / u.per));
        NS('rect', { x: pad + S.b * ch + 2, y: 8, width: ch - 4, height: H, rx: 6, fill: '#fff', stroke: TIME.grid, 'stroke-width': 2 }, svg);
        NS('rect', { x: pad + S.b * ch + 2, y: 8, width: pw, height: H, rx: 6, fill: TIME.sand, stroke: TIME.barLine, 'stroke-width': 2 }, svg);
        tText(svg, pad + S.b * ch + ch / 2, 8 + H / 2 + 6, String(S.s), TIME.ink, 16);
        tText(svg, pad + S.b * ch + ch / 2, H + 24, S.s + ' ' + u.small, TIME.tick, 12);
      }
      var mixed = (S.b ? S.b + ' ' + u.big + (S.s ? ' ' + S.s + ' ' + u.small : '') : S.s + ' ' + u.small);
      msg.innerHTML = '<b>' + mixed + '</b> = ' + (S.b ? S.b + ' × 60' + (S.s ? ' + ' + S.s : '') : S.s) + ' = <b>' + single() + ' ' + u.small + '</b>';
      tb.innerHTML = S.rows.map(function (x) { return '<tr><td>' + x[0] + '</td><td>' + x[1] + '</td><td>' + x[2] + '</td></tr>'; }).join('');
      if (S.rows.length >= 2) flag(box, 'convert'); else flag(box, 'convert', false);
    }
    function setB(d) { S.b = Math.max(0, Math.min(6, S.b + d)); save(); pluck(HZ.D5); draw(); }
    function setS(d) { S.s = Math.max(0, Math.min(59, S.s + d)); save(); pluck(HZ.D5); draw(); }
    $('.cv-bp', box).addEventListener('click', function () { setB(1); }); $('.cv-bm', box).addEventListener('click', function () { setB(-1); });
    $('.cv-sp', box).addEventListener('click', function () { setS(1); }); $('.cv-sm', box).addEventListener('click', function () { setS(-1); });
    $('.cv-rec', box).addEventListener('click', function () {
      var u = U(), mixed = (S.b ? S.b + ' ' + u.big + (S.s ? ' ' + S.s + ' ' + u.small : '') : S.s + ' ' + u.small);
      S.rows.push([mixed, single(), single() + ' ' + u.small]); save(); pluck(HZ.C5); draw();
    });
    if (canSwitch) $('.cv-sw', box).addEventListener('click', function () { S.u = S.u === 'h-min' ? 'min-s' : 'h-min'; S.b = 1; S.s = 0; S.rows = []; save(); pluck(HZ.E5); draw(); });
    onWidth(box, draw); draw();
  }

  /* ── timeline — elapsed-time number line: count on, count back, and drag.
       data-start-h / data-start-m   the anchor time, in 12-hour clock numbers. On a forward job it is the
                                     START; on a backward job (data-dir="back") it is the END, and the
                                     student counts back from it to find the start.
       data-ampm "am" | "pm"         makes the clock real: every time prints a.m./p.m., the line crosses
                                     noon and midnight correctly, and each crossing is marked the same way —
                                     a navy "12 noon" or "12 midnight" tick, a.m./p.m. captions either side,
                                     and the morning and afternoon/evening halves tinted behind the line.
                                     Leave it off for a bare line with no half-of-day.
       data-elapsed-h / data-elapsed-min   the amount of time to count — always written as a positive amount.
       data-dir "back"               count back instead of on. The anchor sits at the right-hand end and is
                                     labelled "end"; the line runs left, with the same room past the answer.
     Buttons, forward:  +1 hour · make the next hour · +30 · +10 · +5 · +1 min · −10 min · −5 min · ↩ undo.
     Buttons, backward: −1 hour · make the previous hour · −30 · −10 · −5 · −1 min · +10 min · +5 min · ↩ undo.
     Each set is the job's own direction in full plus a short correction set the other way, so going
     past the target and coming back (over-adding, over-subtracting) is a route, not a mistake: the
     message says how far past and which way to step. Hops that go WITH the job arc above the line in
     violet; corrections arc below it in bronze, labelled with a minus. A hop is labelled in hours and
     minutes ("5 h 20 min", never "320 min"), because one drag can carry a whole chunk of the route. A hop label that would print over
     the previous label on its row is left off (the arc stays, and the bond carries the numbers).
     The "now" marker is a manipulative: drag it along the line. It snaps to the minor ticks — and is pulled
     onto 12 noon, 12 midnight and whole hours away from the anchor or from where it sits, so "back to 12
     first" and "hours first" both work by hand on a 15-minute line — and each
     release commits ONE hop of that size, so drags and presses share the same hops, bond and undo.
     The landing is checked only on release — never while the marker is moving. Arrow keys move it one
     tick when it has focus.
     The number bond (2 or 3 parts) is bracketed above the hops. Parts are consecutive equal hops merged,
     because press count is not route structure. Parts read as sizes in the job's direction — the
     sentence carries the direction — so a back route reads "30 min + 15 min = 45 min" and an
     over-subtract "1 h − 10 min = 50 min", exactly like the forward forms.
     Scale is fixed from the target with room for a whole-hour over-shoot, so the far end never gives the
     answer away and the line never rescales mid-route; a hop that would run off the line is refused.
     Minor ticks every 5 min (15 above a four-hour span) and hour ticks are both anchored to the clock,
     so they appear wherever the lesson starts. Hour labels thin out (every 2nd or 3rd hour) when they
     would sit closer than 34 px, so a long overnight line stays readable at 420 px; every hour keeps its
     tick. A landing exactly on 12 says "(noon)" or "(midnight)". flags 'timeline' on an exact landing.
     Keep this block and the code below in step. ── */
  function tTimeline(box) {
    var name = box.dataset.name || 'timeline';
    var sh = +box.dataset.startH || 9, sm = box.dataset.startM == null ? 0 : +box.dataset.startM;
    var ap = (box.dataset.ampm || '').toLowerCase();                 // '' | 'am' | 'pm'
    var back = (box.dataset.dir || '').toLowerCase() === 'back', sg = back ? -1 : 1;
    var eH = +box.dataset.elapsedH || 0, eM = +box.dataset.elapsedMin || 0;
    var targetMin = Math.abs(eH * 60 + eM), goal = sg * targetMin;   // goal: the signed landing, in minutes from the anchor
    // absolute minutes from midnight, so a.m./p.m. and the noon crossing are real
    var startAbs = ((ap === 'pm' && sh < 12) ? sh + 12 : (ap === 'am' && sh === 12) ? 0 : sh) * 60 + sm;
    var S = mstate(name, { done: 0, hops: [] });     // hops: signed minutes; positive = later, negative = earlier
    function B(cls, txt, ghost) { return '<button type="button" class="sb-btn sm' + (ghost ? ' ghost' : '') + ' ' + cls + '">' + txt + '</button>'; }
    var btns = back
      ? B('tl-bh', '−1 hour') + B('tl-prev', 'make the previous hour') + B('tl-b30', '−30 min') + B('tl-b10', '−10 min') +
        B('tl-b5', '−5 min') + B('tl-b1', '−1 min') + B('tl-10', '+10 min') + B('tl-5', '+5 min')
      : B('tl-h', '+1 hour') + B('tl-next', 'make the next hour') + B('tl-30', '+30 min') + B('tl-10', '+10 min') +
        B('tl-5', '+5 min') + B('tl-1', '+1 min') + B('tl-b10', '−10 min') + B('tl-b5', '−5 min');
    box.innerHTML = '<div class="sb-time"><svg role="group" aria-label="' + (back
        ? 'A number line marked in minutes. Count back from the end time, and step forward if you go past it.'
        : 'A number line marked in minutes. Count on from the start time, and step back if you go past it.') + '"></svg></div>' +
      '<div class="sb-row" style="justify-content:center;gap:8px;margin-top:6px;flex-wrap:wrap">' + btns + B('tl-undo', '↩ undo', 1) + '</div>' +
      '<div class="sb-time-msg" aria-live="polite" style="text-align:center;font-weight:800;color:#5B6478;margin-top:6px"></div>';
    var svg = $('svg', box), msg = $('.sb-time-msg', box);
    function md(a, n) { return ((a % n) + n) % n; }                     // a modulo that survives negatives
    function total() { return S.hops.reduce(function (a, b) { return a + b; }, 0); }
    function abs(totalMin) { return md(startAbs + totalMin, 1440); }
    function suffix(totalMin) { return ap ? (abs(totalMin) < 720 ? ' a.m.' : ' p.m.') : ''; }
    function clock(totalMin) { var t = abs(totalMin), h = Math.floor(t / 60) % 12; return (h || 12) + ':' + pad2(t % 60); }
    function fmt(totalMin) { return clock(totalMin) + suffix(totalMin); }
    function dur(m) { m = Math.abs(m); var h = Math.floor(m / 60), r = m % 60; return (h ? h + ' h' : '') + (h && r ? ' ' : '') + (r || !h ? r + ' min' : ''); }   // a size: callers carry the direction
    // the route's meaningful chunks: consecutive hops of the same size count as one part,
    // so "make the next hour, then three tens" reads as the bond 20 + 30, not 20 + 10 + 10 + 10.
    function bondParts() {
      var out = [];
      S.hops.forEach(function (p) {
        var last = out[out.length - 1];
        if (last && last.size === p) last.sum += p; else out.push({ size: p, sum: p });
      });
      return out.map(function (o) { return o.sum; });
    }
    // the drawn domain [lo, hi], fixed from the target with room for a whole-hour over-shoot: the line
    // never rescales mid-route, and its far end is never the answer. Backward mirrors forward.
    var span = Math.max(60, Math.ceil((targetMin + 45) / 15) * 15);
    var lo = back ? -span : 0, hi = back ? 0 : span;
    var step = span > 240 ? 15 : 5;
    var twelves = [];                                                     // 12 noon / 12 midnight inside (lo, hi): {at: offset, w: word}
    if (ap) [[720, 'noon'], [0, 'midnight']].forEach(function (q) { var n1 = md(q[0] - startAbs, 1440); [n1, n1 - 1440, n1 + 1440].forEach(function (n) { if (n > lo && n < hi) twelves.push({ at: n, w: q[1] }); }); });
    twelves.sort(function (a, b) { return a.at - b.at; });
    var W = 640, x0 = 30, x1 = 610, y = 56;
    function X(min) { return x0 + (x1 - x0) * Math.min(1, Math.max(0, (min - lo) / (hi - lo))); }
    function M(x) { return lo + (hi - lo) * Math.min(1, Math.max(0, (x - x0) / (x1 - x0))); }
    function draw() {
      var now = total(); W = Math.min(box.clientWidth || 640, 640); x1 = W - 30;
      var parts = bondParts(), bond = (parts.length >= 2 && parts.length <= 3 && now * sg > 0);
      var top = bond ? -28 : 20;
      svg.setAttribute('viewBox', '0 ' + top + ' ' + W + ' ' + (118 - top)); svg.innerHTML = '';
      var crosses = twelves.length > 0, xs = twelves.map(function (q) { return X(q.at); });
      // the halves of the day, behind everything: one band per stretch between twelves
      if (crosses) {
        var cuts = [lo].concat(twelves.map(function (q) { return q.at; }), [hi]);
        for (var ci = 0; ci < cuts.length - 1; ci++) NS('rect', { x: X(cuts[ci]), y: y - 16, width: X(cuts[ci + 1]) - X(cuts[ci]), height: 32, fill: abs(cuts[ci] + 1) < 720 ? TIME.amBand : TIME.pmBand }, svg);
      }
      var pxHour = (x1 - x0) * 60 / (hi - lo), every = pxHour >= 34 ? 1 : pxHour >= 17 ? 2 : 3;   // thin the hour labels when they would crowd
      NS('line', { x1: x0, y1: y, x2: x1, y2: y, stroke: TIME.tick, 'stroke-width': 3 }, svg);
      // minor ticks and hour ticks, both anchored to the clock (so they survive any start minute and either direction)
      for (var t = lo + md(-(startAbs + lo), step); t <= hi; t += step) NS('line', { x1: X(t), y1: y - 4, x2: X(t), y2: y + 4, stroke: TIME.tick, 'stroke-width': 1.2 }, svg);
      for (var th = lo + md(-(startAbs + lo), 60); th <= hi; th += 60) {
        if (twelves.some(function (q) { return q.at === th; })) continue;   // a twelve draws its own tick
        NS('line', { x1: X(th), y1: y - 9, x2: X(th), y2: y + 9, stroke: TIME.rim, 'stroke-width': 2.5 }, svg);
        var near12 = xs.some(function (xq, i) { return Math.abs(X(th) - xq) < (twelves[i].w === 'noon' ? 64 : 76); });   // the twelve's group (tick, label, a.m./p.m.) owns this much of the row
        if (th !== 0 && th > lo && th < hi && !near12 && Math.floor(abs(th) / 60) % every === 0) tText(svg, X(th), y + 22, clock(th), TIME.tick, 10);
      }
      twelves.forEach(function (q, i) {
        var xn = xs[i], lw = abs(q.at - 1) < 720 ? 'a.m.' : 'p.m.', rw = lw === 'a.m.' ? 'p.m.' : 'a.m.';
        NS('line', { x1: xn, y1: y - 16, x2: xn, y2: y + 16, stroke: TIME.noon, 'stroke-width': 3 }, svg);
        var lab = tText(svg, xn, y + 22, '12 ' + q.w, TIME.noon, 10), hw = 24;
        try { hw = lab.getBBox().width / 2 || hw; } catch (e) {}
        var off = hw + 6;
        if (xn - off - 22 > 2) tText(svg, xn - off, y + 22, lw, TIME.tick, 9, 'end');
        if (xn + off + 22 < W - 2) tText(svg, xn + off, y + 22, rw, TIME.tick, 9, 'start');
      });
      // anchor marker: "start" on a forward job, "end" on a backward one
      NS('line', { x1: X(0), y1: y - 12, x2: X(0), y2: y + 12, stroke: TIME.rim, 'stroke-width': 3 }, svg);
      if (back) tText(svg, X(0) + 2, y + 38, 'end ' + fmt(0), TIME.rim, 12, 'end');
      else tText(svg, X(0) - 2, y + 38, 'start ' + fmt(0), TIME.rim, 12, 'start');   // own row, anchored inward: it is wider than the margin
      // hops — with the job above the line in violet, corrections below it in bronze
      var run = 0, lastLab = {};
      S.hops.forEach(function (hop) {
        var a = X(run), b = X(run + hop), up = (hop > 0) === !back, mag = Math.abs(hop);
        NS('path', { d: 'M' + a + ' ' + y + ' Q ' + (a + b) / 2 + ' ' + (up ? y - 28 : y + 28) + ' ' + b + ' ' + y, fill: 'none', stroke: up ? TIME.lead : TIME.minute, 'stroke-width': 2.5 }, svg);
        var hl = tText(svg, (a + b) / 2, up ? y - 26 : y + 34, (up ? '' : '− ') + dur(mag), up ? TIME.lead : TIME.minute, 11);
        // a short hop's label that would print over the last label on its row is dropped (the arc stays; the bond carries the numbers)
        try { var bb = hl.getBBox(), row = up ? 'u' : 'd', prev = lastLab[row]; if (bb.width && prev && bb.x < prev.x1 + 2 && bb.x + bb.width > prev.x0 - 2) svg.removeChild(hl); else if (bb.width) lastLab[row] = { x0: bb.x, x1: bb.x + bb.width }; } catch (e) {}
        run += hop;
      });
      // number bond: the parts that make the whole jump, bracketed above the hops, read in the job's direction
      if (bond) {
        var a0 = X(0), b0 = X(now), dp = parts.map(function (p) { return p * sg; }), allMin = dp.every(function (p) { return Math.abs(p) < 60; });
        NS('path', { d: 'M' + a0 + ' ' + (y - 58) + ' L' + a0 + ' ' + (y - 66) + ' L' + b0 + ' ' + (y - 66) + ' L' + b0 + ' ' + (y - 58), fill: 'none', stroke: TIME.rim2, 'stroke-width': 2 }, svg);
        var txt = dp.map(function (p, i) {
          var body = allMin ? String(Math.abs(p)) : dur(p);
          return i === 0 ? (p < 0 ? '− ' : '') + body : (p < 0 ? ' − ' : ' + ') + body;
        }).join('');
        tText(svg, (a0 + b0) / 2, y - 71, txt + ' = ' + dur(now), TIME.rim, 12);
      }
      // now marker — the draggable knob — with its label kept inside the box at both ends
      var xnow = X(now), an = xnow < 70 ? 'start' : xnow > W - 70 ? 'end' : 'middle';
      var knob = NS('g', { 'class': 'tl-knob', tabindex: 0, role: 'slider', 'aria-label': 'Now marker. Drag it, or use the arrow keys.', 'aria-valuetext': fmt(now), style: 'cursor:grab;touch-action:none;outline:none' }, svg);
      NS('circle', { cx: xnow, cy: y, r: 18, fill: 'transparent' }, knob);
      NS('circle', { cx: xnow, cy: y, r: 7, fill: TIME.minute, stroke: '#fff', 'stroke-width': 2 }, knob);
      var nowLab = (now !== 0) ? tText(svg, an === 'start' ? x0 - 2 : an === 'end' ? x1 + 2 : xnow, y + 52, fmt(now), TIME.minute, 13, an) : null;   // at zero the anchor label already says it
      wireKnob(knob, xnow, now);
      if (now === goal) {
        var a12 = ap && abs(now) === 720 ? ' (noon)' : ap && abs(now) === 0 ? ' (midnight)' : '';
        msg.innerHTML = '<span style="color:' + TIME.ok + '">✓ ' + dur(targetMin) + (back ? ' earlier' : ' later') + ' it is ' + fmt(now) + a12 + (ap ? '' : '.') + '</span>';
        flag(box, 'timeline');
      } else {
        // past the target is a route, not a mistake: over-adding (or over-subtracting) goes out and comes back
        if ((now - goal) * sg > 0) msg.innerHTML = 'Past it by <b>' + dur(now - goal) + '</b> — now step ' + (back ? 'forward' : 'back') + '.';
        else msg.innerHTML = (back ? 'Counted back so far: <b>' : 'Elapsed so far: <b>') + dur(now) + '</b> · now at <b>' + fmt(now) + '</b>';
        flag(box, 'timeline', false);
      }
    }
    // drag: snap to the clock's minor ticks; move by transform while dragging, commit one hop and redraw on release
    // magnets: 12 noon / 12 midnight, and whole hours from the anchor or from where the marker sits. They win
    // over a nearer minor tick only when clearly nearer (weight 0.6), so the plain 5- or 15-minute grid still works.
    function snap(min, from) {
      var g = Math.round((startAbs + min) / step) * step - startAbs, best = g, bd = Math.abs(g - min);
      var mags = twelves.map(function (q) { return q.at; });
      for (var k = -24; k <= 24; k++) { mags.push(k * 60); if (from != null) mags.push(from + k * 60); }
      mags.forEach(function (m) { if (m < lo || m > hi) return; var d = Math.abs(m - min) * 0.6; if (d < bd) { bd = d; best = m; } });
      return Math.min(hi, Math.max(lo, best));
    }
    function svgX(e) { var p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; var m = svg.getScreenCTM(); return m ? p.matrixTransform(m.inverse()).x : 0; }
    function wireKnob(knob, xnow, now) {
      var d = null;
      knob.addEventListener('pointerdown', function (e) { if (e.button > 0) return; e.preventDefault(); d = { to: now }; knob.setPointerCapture(e.pointerId); knob.style.cursor = 'grabbing'; });
      knob.addEventListener('pointermove', function (e) {
        if (!d) return; d.to = snap(M(svgX(e)), now);
        knob.setAttribute('transform', 'translate(' + (X(d.to) - xnow) + ',0)');
        knob.setAttribute('aria-valuetext', fmt(d.to));
      });
      function end(commit) { if (!d) return; var to = d.to; d = null; knob.removeAttribute('transform'); if (commit && to !== now) add(to - now); }
      knob.addEventListener('pointerup', function () { end(true); });
      knob.addEventListener('pointercancel', function () { end(false); });
      knob.addEventListener('keydown', function (e) {
        var k = e.key === 'ArrowLeft' || e.key === 'ArrowDown' ? -1 : e.key === 'ArrowRight' || e.key === 'ArrowUp' ? 1 : 0;
        if (!k) return; e.preventDefault(); var to = snap(now + k * step); if (to === now) to = Math.min(hi, Math.max(lo, now + k * step));
        if (to !== now && add(to - now)) { var nk = $('.tl-knob', box); if (nk) nk.focus(); }
      });
    }
    function add(mins) {
      var t = total() + mins;
      if (!mins || t < lo || t > hi) { msg.innerHTML = 'That jump runs off the line — try a smaller one.'; return false; }
      S.hops.push(mins); save(); pluck(HZ.D5); draw(); return true;
    }
    function on(cls, fn) { var b = $('.' + cls, box); if (b) b.addEventListener('click', fn); }
    on('tl-h', function () { add(60); }); on('tl-30', function () { add(30); }); on('tl-10', function () { add(10); });
    on('tl-5', function () { add(5); }); on('tl-1', function () { add(1); });
    on('tl-bh', function () { add(-60); }); on('tl-b30', function () { add(-30); }); on('tl-b10', function () { add(-10); });
    on('tl-b5', function () { add(-5); }); on('tl-b1', function () { add(-1); });
    on('tl-next', function () { var cur = md(sm + total(), 60); add(cur === 0 ? 60 : 60 - cur); });
    on('tl-prev', function () { var cur = md(sm + total(), 60); add(cur === 0 ? -60 : -cur); });
    on('tl-undo', function () { S.hops.pop(); save(); draw(); });
    onWidth(box, draw); draw();
  }

  MODS.time = function (box) {
    var DO = box.dataset.do || 'convert';
    return ({ clock: tClock, convert: tConvert, timeline: tTimeline }[DO] || tConvert)(box);
  };
