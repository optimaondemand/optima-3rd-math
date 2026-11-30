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
       timeline — elapsed-time number line (count on). Parameters and behaviour are documented on
                  tTimeline itself, below; keep that block and the code in step.
     Palette: stone face, navy hour hand, bronze minute hand. Source of record: tools/storybook/time-model.js.
     ══════════════════════════════════════════════════════════════ */
  var TIME = { face: '#FBF6EA', rim: '#7C3A16', rim2: '#C9A227', hour: '#0E1C42', minute: '#B5651D', sec: '#B23A2E', ink: '#0E1C42', ok: '#1E7A4C', bad: '#B23A2E', tick: '#9A8558', sand: '#E7D8B0', bar: '#C0632F', barLine: '#7C3A16', lead: '#6B46C1', grid: '#C9CFDC' };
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

  /* ── timeline: count-on elapsed time ───────────────────────────
     data-start-h / data-start-m  the start time (24h not needed; pair with data-ampm)
     data-ampm "am" | "pm"        which half of the day the start sits in. When given, every
                                  time the model prints carries a.m./p.m. and the line crosses
                                  noon/midnight correctly. When absent, no suffix is printed.
     data-elapsed-h / data-elapsed-min   the target jump.
     Hops: +1 hour · make the next hour · +30 · +10 · +5 · +1 min · undo. The 5- and 30-minute
     hops exist so the strategies the lessons teach are reachable in the number of moves the
     lesson claims ("make the next hour, then the rest" = two presses).
     The line carries 5-minute ticks with taller labelled o'clock ticks, matching the ticked
     time line students mark up on the Independent Practice.
     Scale is fixed from the target (target sits at ~80% of the line), so it never rescales
     mid-route and the right-hand end is not the answer.
     A 2- or 3-part route also draws its number bond above the hops (e.g. "20 + 30 = 50 min");
     parts are consecutive equal hops merged, because press count is not route structure.
     flags 'timeline' when the marker reaches start + the elapsed target; overshoot says so.
     ─────────────────────────────────────────────────────────── */
  function tTimeline(box) {
    var name = box.dataset.name || 'timeline';
    var sh = +box.dataset.startH || 9, sm = box.dataset.startM == null ? 0 : +box.dataset.startM;
    var ap = (box.dataset.ampm || '').toLowerCase();                 // '' | 'am' | 'pm'
    var eH = +box.dataset.elapsedH || 0, eM = +box.dataset.elapsedMin || 0;
    var targetMin = eH * 60 + eM;
    // absolute minutes from midnight, so a.m./p.m. and the noon crossing are real
    var startAbs = ((ap === 'pm' && sh < 12) ? sh + 12 : (ap === 'am' && sh === 12) ? 0 : sh) * 60 + sm;
    var S = mstate(name, { done: 0, hops: [] });         // hops: list of minutes added
    box.innerHTML = '<div class="sb-time"><svg role="group" aria-label="A time line with 5-minute marks. Count on from the start time."></svg></div>' +
      '<div class="sb-row" style="justify-content:center;gap:8px;margin-top:6px;flex-wrap:wrap">' +
      '<button type="button" class="sb-btn sm tl-h">+1 hour</button><button type="button" class="sb-btn sm tl-next">make the next hour</button>' +
      '<button type="button" class="sb-btn sm tl-30">+30 min</button><button type="button" class="sb-btn sm tl-10">+10 min</button>' +
      '<button type="button" class="sb-btn sm tl-5">+5 min</button><button type="button" class="sb-btn sm tl-1">+1 min</button>' +
      '<button type="button" class="sb-btn sm ghost tl-undo">↩ undo</button></div>' +
      '<div class="sb-time-msg" aria-live="polite" style="text-align:center;font-weight:800;color:#5B6478;margin-top:6px"></div>';
    var svg = $('svg', box), msg = $('.sb-time-msg', box);
    function total() { return S.hops.reduce(function (a, b) { return a + b; }, 0); }
    function abs(totalMin) { return ((startAbs + totalMin) % 1440 + 1440) % 1440; }
    function suffix(totalMin) { return ap ? (abs(totalMin) < 720 ? ' a.m.' : ' p.m.') : ''; }
    function clock(totalMin) { var t = abs(totalMin), h = Math.floor(t / 60) % 12; return (h || 12) + ':' + pad2(t % 60); }
    function fmt(totalMin) { return clock(totalMin) + suffix(totalMin); }
    function dur(m) { var h = Math.floor(m / 60), r = m % 60; return (h ? h + ' h' : '') + (h && r ? ' ' : '') + (r || !h ? r + ' min' : ''); }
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
    // fixed from the target: the line never rescales mid-route, and its right end is not the answer
    var span = Math.max(60, Math.ceil(targetMin * 1.25 / 15) * 15);
    function draw() {
      var now = total(), W = Math.min(box.clientWidth || 640, 640), x0 = 30, x1 = W - 30, y = 56;
      var parts = bondParts(), bond = (parts.length >= 2 && parts.length <= 3);   // number bond for a 2- or 3-part route
      svg.setAttribute('viewBox', '0 ' + (bond ? -30 : 0) + ' ' + W + ' ' + (bond ? 126 : 96)); svg.innerHTML = '';
      NS('line', { x1: x0, y1: y, x2: x1, y2: y, stroke: TIME.tick, 'stroke-width': 3 }, svg);
      function X(min) { return x0 + (x1 - x0) * Math.min(1, min / span); }
      // 5-minute ticks, with a taller labelled tick on every o'clock
      var step = span > 240 ? 15 : 5, first = (60 - (startAbs % 60)) % 60;
      for (var t = 0; t <= span; t += step) {
        var onHour = ((startAbs + t) % 60 === 0);
        NS('line', { x1: X(t), y1: y - (onHour ? 9 : 4), x2: X(t), y2: y + (onHour ? 9 : 4), stroke: onHour ? TIME.rim : TIME.tick, 'stroke-width': onHour ? 2.5 : 1.2 }, svg);
        if (onHour && t > 0 && t < span) tText(svg, X(t), y + 22, clock(t), TIME.tick, 10);
      }
      // start marker
      NS('line', { x1: X(0), y1: y - 12, x2: X(0), y2: y + 12, stroke: TIME.rim, 'stroke-width': 3 }, svg);
      tText(svg, X(0) - 2, y + 22, 'start ' + fmt(0), TIME.rim, 12, 'start');   // below the line, left-anchored: it is wider than the margin and would clash with the first hop label above
      // hops
      var run = 0;
      S.hops.forEach(function (hop) { var a = X(run), b = X(run + hop); NS('path', { d: 'M' + a + ' ' + y + ' Q ' + (a + b) / 2 + ' ' + (y - 26) + ' ' + b + ' ' + y, fill: 'none', stroke: TIME.lead, 'stroke-width': 2.5 }, svg); tText(svg, (a + b) / 2, y - 24, (hop % 60 === 0 ? hop / 60 + ' h' : hop + ' min'), TIME.lead, 11); run += hop; });
      // number bond: the parts that make the whole jump, bracketed above the hops
      if (bond) {
        var a0 = X(0), b0 = X(now), allMin = parts.every(function (p) { return p < 60; });
        NS('path', { d: 'M' + a0 + ' -4 L' + a0 + ' -13 L' + b0 + ' -13 L' + b0 + ' -4', fill: 'none', stroke: TIME.rim2, 'stroke-width': 2 }, svg);
        tText(svg, (a0 + b0) / 2, -18, parts.map(function (p) { return allMin ? String(p) : dur(p); }).join(' + ') + ' = ' + dur(now), TIME.rim, 12);
      }
      // now marker
      NS('circle', { cx: X(now), cy: y, r: 7, fill: TIME.minute, stroke: '#fff', 'stroke-width': 2 }, svg);
      tText(svg, X(now), y + 38, fmt(now), TIME.minute, 13);
      if (now === targetMin) {
        msg.innerHTML = '<span style="color:' + TIME.ok + '">✓ ' + dur(targetMin) + ' later it is ' + fmt(now) + (ap ? '' : '.') + '</span>';
        flag(box, 'timeline');
      } else {
        if (now > targetMin) msg.innerHTML = '<span style="color:' + TIME.bad + '">That is <b>' + dur(now - targetMin) + '</b> too far — press undo and try a smaller jump.</span>';
        else msg.innerHTML = 'Elapsed so far: <b>' + dur(now) + '</b> · now at <b>' + fmt(now) + '</b>';
        flag(box, 'timeline', false);
      }
    }
    function add(mins) { S.hops.push(mins); save(); pluck(HZ.D5); draw(); }
    $('.tl-h', box).addEventListener('click', function () { add(60); });
    $('.tl-30', box).addEventListener('click', function () { add(30); });
    $('.tl-10', box).addEventListener('click', function () { add(10); });
    $('.tl-5', box).addEventListener('click', function () { add(5); });
    $('.tl-1', box).addEventListener('click', function () { add(1); });
    $('.tl-next', box).addEventListener('click', function () { var cur = (sm + total()) % 60; add(cur === 0 ? 60 : 60 - cur); });
    $('.tl-undo', box).addEventListener('click', function () { S.hops.pop(); save(); draw(); });
    onWidth(box, draw); draw();
  }

  MODS.time = function (box) {
    var DO = box.dataset.do || 'convert';
    return ({ clock: tClock, convert: tConvert, timeline: tTimeline }[DO] || tConvert)(box);
  };
