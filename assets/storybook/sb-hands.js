/* ═══════════════════════════════════════════════════════════════
   OAO Grade 3 Math · Storybook "hands" tools (Dec 2026, Units 1-8)
   Bethany, 29 Dec 2026: manipulatives look and act like the Math Tools library, and students use them the way
   they would on a desk. So here:
   - every piece is picked up and put down by the student. No + / − buttons, no "trade" or "show me" button,
     nothing plays by itself.
   - a piece stays wherever the student puts it, even in the wrong column. Nothing bounces back and nothing
     is counted for them. When they think they're done they press "Check", and the check says what to look at.
   - keyboard / no-drag path: pick a piece (tap, Enter or Space), then pick the place it goes. Still two moves.
   Loaded after sb.js, only on pages that use it. Mark a tool with data-mod="hands-…":
     hands-stack   stack hundreds blocks into a thousand            (data-flag)
     hands-mat     blocks or discs on a place-value mat             (data-kind blocks|discs, data-target)
     hands-cards   place-value cards that stack or pull apart       (data-cards "5000,100,…", data-target, data-do join|apart)
     hands-words   word cards laid in order                         (data-words "five|thousand|…", data-target)
     hands-draw    a pencil and paper place-value chart             (data-target)
     hands-cover   slide paper covers off two numbers, left to right (data-a, data-b)
     hands-nl      a number line: pin number cards on it, or lay strips end to end (data-a, data-b, data-parts, data-pins | data-strips)
     hands-column  write a stacked problem, digit by digit             (data-op, data-a, data-b)
     hands-jump    lay jump strips on an open number line            (data-from, data-strips, data-goal | data-total)
     hands-bar     build a bar model from paper strips              (data-rows, data-strips, data-want)
     hands-groups  put counters into equal groups                  (data-do make|share|measure, data-g, data-want, data-n)
     hands-array   lay strips of counters in rows                  (data-r, data-c, data-strips)
     hands-split   lay a stick across an array to split it         (data-r, data-c, data-dir, data-at)
     hands-slots   lay cards in the empty spaces                    (data-rows, data-cards, data-answer)
     hands-sort    sort number cards into trays                     (data-trays, data-cards, data-answer)
     hands-mat also takes data-start "1,4,0,0" (pieces already on the mat) and data-want "0,14,0,0" (the grouping to end with).
   ═══════════════════════════════════════════════════════════════ */
(function () {
  'use strict';
  if (!window.SB) return;
  var ST = SB.ST;
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return [].slice.call((r || document).querySelectorAll(s)); }
  function NS(tag, a, p) { var e = document.createElementNS('http://www.w3.org/2000/svg', tag); for (var k in a) { if (k === 'text') e.textContent = a[k]; else e.setAttribute(k, a[k]); } if (p) p.appendChild(e); return e; }
  function fmt(n) { return Number(n).toLocaleString('en-US'); }
  function esc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function state(name, def) { if (!ST.mods[name]) ST.mods[name] = def; return ST.mods[name]; }
  /* library colors (manipulatives/tools/number.js and discs.js) */
  var PV = { 3: '#7C4DFF', 2: '#2F6FDE', 1: '#23915A', 0: '#F08A24' }, NAVY = '#0E1C42', YEL = '#F2B705';
  var PL = { 3: 'Thousands', 2: 'Hundreds', 1: 'Tens', 0: 'Ones' }, ONE = { 3: 'thousand', 2: 'hundred', 1: 'ten', 0: 'one' };
  function ink(e) { return e === 0 ? NAVY : '#fff'; }
  function hx(c) { return [1, 3, 5].map(function (i) { return parseInt(c.slice(i, i + 2), 16); }); }
  function mix(c, t, w) { var a = hx(c), b = hx(w); return '#' + a.map(function (v, i) { return Math.round(v + (b[i] - v) * t).toString(16).padStart(2, '0'); }).join(''); }
  function tint(c, t) { return mix(c, t, '#ffffff'); }
  function shade(c, t) { return mix(c, t, '#000000'); }

  var css = document.createElement('style');
  css.textContent =
    '.hd svg{display:block;width:100%;height:auto;touch-action:pan-y;user-select:none;-webkit-user-select:none}.hd svg text{font-family:Nunito,Arial,sans-serif;font-weight:900;pointer-events:none}' +
    '.hd .hp{cursor:grab;touch-action:none}.hd .hp:active{cursor:grabbing}.hd .hp.gone{opacity:.25}.hd .hz{outline-offset:-3px}' +
    '.hd .hz.over>.zbg{stroke:' + YEL + ';stroke-width:5}.hd .hz.wait{cursor:pointer}.hd .hz.wait>.zbg{stroke:' + YEL + ';stroke-width:3;stroke-dasharray:8 5}' +
    '.hd svg .ghost{pointer-events:none;filter:drop-shadow(0 7px 6px rgba(14,28,66,.32))}.hd .sel{filter:drop-shadow(0 0 3px ' + YEL + ') drop-shadow(0 0 3px ' + YEL + ')}' +
    '.hd-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:10px}.hd-msg{min-height:1.5em;font-weight:800;margin:8px 0 0;color:#1F2A44}.hd-msg.ok{color:#1E7A4C}.hd-msg.no{color:#B23A2E}' +
    '.hd-lab{font-size:12px;font-weight:900;letter-spacing:.08em;text-transform:uppercase;color:#5B6478;margin:0 0 6px}' +
    '.hd-table{background:#F6F7FB;border:2px dashed #C9CFDB;border-radius:12px;padding:10px 12px;margin-top:10px;min-height:76px}.hd-table .in{display:flex;flex-wrap:wrap;gap:10px;align-items:center;min-height:62px}' +
    '.hd-card{--c:#2F6FDE;display:inline-flex;height:62px;border:2px solid var(--c);border-top-width:9px;border-radius:7px;background:var(--b);color:var(--k);font:900 34px/50px Nunito,Arial,sans-serif;padding:0;cursor:grab;touch-action:none;box-shadow:0 2px 0 rgba(14,28,66,.18);box-sizing:border-box;user-select:none;-webkit-user-select:none}' +
    '.hd-card span{width:34px;text-align:center}.hd-card span.cm{width:12px;margin-left:-2px;margin-right:2px;width:12px}.hd-card.sel,.hd-word.sel{outline:4px solid ' + YEL + ';outline-offset:2px}' +
    '.dragging{z-index:80;position:relative;cursor:grabbing!important;filter:drop-shadow(0 8px 7px rgba(14,28,66,.32))}' +
    '.hd-stand{position:relative;height:84px;width:190px;border:2px dashed #C9CFDB;border-radius:12px;background:#fff;box-sizing:border-box}.hd-stand .hd-card{position:absolute;right:17px;top:8px}.hd-stand.wait,.hd-line.wait,.hd-table.wait{border-color:' + YEL + ';cursor:pointer}' +
    '.hd-stands{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start}' +
    '.hd-word{display:inline-flex;align-items:center;min-height:46px;padding:4px 14px;border:2px solid #0E1C42;border-radius:8px;background:#fff;color:#0E1C42;font:900 20px Nunito,Arial,sans-serif;cursor:grab;touch-action:none;box-shadow:0 2px 0 rgba(14,28,66,.18);user-select:none;-webkit-user-select:none}' +
    '.hd-line{display:flex;flex-wrap:wrap;gap:8px;align-items:center;min-height:68px;background:#fff;border:2px solid #C9CFDB;border-bottom:4px solid #0E1C42;border-radius:10px 10px 4px 4px;padding:8px 10px}' +
    '.hd-cmp{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;max-width:560px}.hd-cmp .cc{position:relative;height:172px}.hd-cmp .cc>b{display:block;background:var(--c);color:var(--k);text-align:center;padding:6px 1px;border-radius:10px 10px 0 0;font-size:clamp(11px,2.6vw,16px)}.hd-cmp .dg{border:2px solid #D9DEEA;border-top:0;border-radius:0 0 10px 10px;height:calc(100% - 36px);display:grid;grid-template-rows:1fr 1fr;box-sizing:border-box;background:#fff}.hd-cmp .dg span{display:flex;align-items:center;justify-content:center;font:900 40px Nunito,Arial,sans-serif;color:#0E1C42}.hd-cmp .dg span+span{border-top:2px dashed #D9DEEA}' +
    '.cover{display:flex;align-items:center;justify-content:center;box-sizing:border-box;border:2px solid #B8892E;background:repeating-linear-gradient(45deg,#FFF1C9,#FFF1C9 8px,#FBE7B0 8px,#FBE7B0 16px);border-radius:8px;color:#5B4210;font:900 clamp(11px,2.6vw,15px) Nunito,Arial,sans-serif;cursor:grab;touch-action:none;box-shadow:0 2px 0 rgba(14,28,66,.18);user-select:none;-webkit-user-select:none;min-width:76px;min-height:46px;padding:0 6px}.cover.sel{outline:4px solid ' + YEL + ';outline-offset:2px}.hd-cmp .cover{position:absolute;left:3px;right:3px;bottom:3px;height:130px;min-width:0}' +
    '.hd-srow{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center;margin:0 0 8px;font:900 22px Nunito,Arial,sans-serif;color:#0E1C42}.hd-slot{display:inline-flex;align-items:center;justify-content:center;min-width:78px;min-height:54px;border:2px dashed #9AA5BF;border-radius:10px;background:#fff;padding:2px;box-sizing:border-box}.hd-slot.wait,.hd-tray.wait{border-color:' + YEL + ';cursor:pointer}.hd-word.num{font-size:21px;min-width:46px;justify-content:center}' +
    '.hd-trays{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}.hd-tray{border:3px solid #2E5480;border-radius:12px;background:#F4F8FD;min-height:130px;padding:0 0 8px}.hd-tray>b{display:block;background:#2E5480;color:#fff;padding:6px 8px;text-align:center;border-radius:7px 7px 0 0;font-size:16px}.hd-tray .in{display:flex;flex-wrap:wrap;gap:8px;padding:10px;min-height:52px}' +
    '.hc{display:grid;grid-template-columns:34px repeat(4,minmax(0,1fr));gap:5px 6px;max-width:460px;margin:4px auto 8px;align-items:center;justify-items:center}.hc>b{width:100%;box-sizing:border-box;text-align:center;border-radius:9px;padding:5px 1px;font:900 clamp(10px,2.7vw,15px) Nunito,Arial,sans-serif}.hc-d,.hc-o{font:900 32px/44px Nunito,Arial,sans-serif;color:#0E1C42;min-height:44px;text-align:center;width:100%}.hc-d[data-d^="m"]{min-height:34px}.hc-i{box-sizing:border-box;text-align:center;font:900 30px Nunito,Arial,sans-serif;color:#0E1C42;width:54px;height:50px;border:2.5px solid #9AA6C0;border-radius:10px;background:#fff;padding:0}.hc-i.m{width:46px;height:34px;font-size:19px;color:#B4532A;border:2px dashed #C9A28C;border-radius:8px}.hc-i:focus{outline:3px solid #E8C66A;border-color:#0E1C42}.hc-i.no{border-color:#C0392B;background:#FDECEA}.hc .cut{text-decoration:line-through;text-decoration-thickness:3px;text-decoration-color:#C0392B;color:#8A93A8}.hc-o.r,.hc-d.r,.hc-i.s{margin-top:9px}.hc{position:relative}.hc-ln{grid-column:2/-1;width:100%;height:3px;background:#0E1C42;border-radius:2px;margin-top:3px}.hc-ln~.r,.hc-ln~.s{margin-top:2px}.hc-mk{font:900 19px/26px Nunito,Arial,sans-serif;color:#B4532A;min-height:26px}' +
    '.hd-trays.long{grid-template-columns:repeat(auto-fit,minmax(270px,1fr))}.hd-trays.long .hd-word,.hd-trays.long+.hd-table .hd-word{font-size:17px;line-height:1.25}' +
    '.hd-pad{position:relative;border:2px solid #C9CFDB;border-radius:12px;overflow:hidden;background:#fff}.hd-pad canvas{display:block;width:100%;touch-action:none;cursor:crosshair}' +
    '.hd-heads{display:grid;grid-template-columns:repeat(4,1fr)}.hd-heads b{padding:6px 2px;text-align:center;font-size:clamp(12px,2.4vw,16px)}' +
    '.hd-bond{position:relative;width:100%;max-width:340px;height:226px;margin:0 auto 6px}.hd-bond svg{position:absolute;inset:0;width:100%;height:100%}.hd-bond>div{position:absolute;width:104px;height:104px;margin-left:-52px;border-radius:50%;border:3px solid #6B46C1;background:#fff;display:flex;align-items:center;justify-content:center;font:900 26px Nunito,Arial,sans-serif;color:#0E1C42;box-sizing:border-box}.hd-bond .w{left:50%;top:0}.hd-bond .a{left:22%;top:118px}.hd-bond .b{left:78%;top:118px}.hd-bond .hd-slot{min-width:74px;min-height:50px}' +
    'body.sb .sb-tabs{grid-template-columns:repeat(var(--tabs,3),1fr)}@media(max-width:560px){body.sb .sb-tabs.four .sb-tab{font-size:12.5px;padding:4px 2px;line-height:1.15}}';
  document.head.appendChild(css);
  (function () { var tb = $('.sb-tabs'); if (!tb) return; var n = $$('.sb-tab', tb).length; tb.style.setProperty('--tabs', n); if (n > 3) tb.classList.add('four'); })();

  /* music light: the quiet switch belongs to the first tab only, and it stops when the student leaves for the math */
  (function () { var b = $('#sb-music'), t0 = $('.sb-tab'); if (!b || !t0) return;
    function go() { var on = ST.tab === t0.dataset.tab; b.hidden = !on; b.style.display = on ? '' : 'none'; if (!on && b.getAttribute('aria-pressed') === 'true') b.click(); }
    document.addEventListener('sb:tab', go); go(); })();

  function onWidth(box, fn) { if (!window.ResizeObserver) return; var last = box.clientWidth || -1, raf = 0; new ResizeObserver(function () { cancelAnimationFrame(raf); raf = requestAnimationFrame(function () { var w = box.clientWidth; if (w && Math.abs(w - last) > 24) { last = w; fn(); } }); }).observe(box); }
  function pt(svg, e) { var p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; return p.matrixTransform(svg.getScreenCTM().inverse()); }
  function inside(p, z) { return p.x >= z.x && p.x <= z.x + z.w && p.y >= z.y && p.y <= z.y + z.h; }
  function shell(box, extra) {
    box.classList.add('hd');
    box.innerHTML = '<div class="hd-stage"></div>' + (extra || '') + '<div class="hd-row"><button type="button" class="sb-btn check hd-check"></button><button type="button" class="sb-btn ghost sm hd-reset"></button></div><p class="hd-msg" aria-live="polite"></p>';
    var m = $('.hd-msg', box);
    return { stage: $('.hd-stage', box), check: $('.hd-check', box), reset: $('.hd-reset', box), msg: function (t, k) { m.innerHTML = t || ''; m.className = 'hd-msg' + (k ? ' ' + k : ''); } };
  }
  function finish(box, S) { S.ok = 1; SB.save(); SB.flag(box, box.dataset.flag || 'hands'); }
  function undone(box, S) { if (S.ok) { S.ok = 0; SB.flag(box, box.dataset.flag || 'hands', false); } SB.save(); }

  /* ── an SVG table: pieces you pick up, zones you put them in ──
     T.piece(node, id, ghostFn): a drag carries a full-size copy under the pointer; a tap or Enter picks it up instead.
     T.zone(node, rect, id): where pieces land. onDrop(pieceId, zoneId, point). */
  function table(getSvg, onDrop, say) {
    var Z = [], sel = null, focus = null;
    var T = { sel: function () { return sel; }, clear: function () { Z = []; },
      zone: function (node, r, id, label) {
        node.classList.add('hz'); node.setAttribute('role', 'button'); node.setAttribute('tabindex', '0'); node.setAttribute('aria-label', label); node.setAttribute('data-z', id);
        Z.push({ n: node, r: r, id: id }); if (sel) node.classList.add('wait');
        function put(e) { if (!sel) return; if (e) e.stopPropagation(); var s = sel; sel = null; focus = '[data-z="' + id + '"]'; onDrop(s, id, e && e.type === 'click' && e.detail ? pt(getSvg(), e) : null); refocus(); }
        node.addEventListener('click', put); node.addEventListener('keydown', function (e) { if (e.target === node && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); put(e); } });
      },
      piece: function (node, id, ghost, label) {
        node.classList.add('hp'); node.setAttribute('role', 'button'); node.setAttribute('tabindex', '0'); node.setAttribute('aria-label', label); node.setAttribute('data-p', id);
        if (sel === id) node.classList.add('sel');
        var d = null, g = null, over = null;
        function hit(p) { for (var i = Z.length - 1; i >= 0; i--) if (inside(p, Z[i].r)) return Z[i]; return null; }
        function end() { if (g) g.remove(); g = null; node.classList.remove('gone'); if (over) over.n.classList.remove('over'); over = null; d = null; }
        node.addEventListener('pointerdown', function (e) { if (e.button > 0) return; e.preventDefault(); d = { x: e.clientX, y: e.clientY, m: 0 }; try { node.setPointerCapture(e.pointerId); } catch (x) {} });
        node.addEventListener('pointermove', function (e) {
          if (!d) return; if (!d.m && Math.abs(e.clientX - d.x) + Math.abs(e.clientY - d.y) > 6) { d.m = 1; sel = null; g = NS('g', { class: 'ghost' }, getSvg()); ghost(g); if (id.charAt(0) !== 's') node.classList.add('gone'); }
          if (!d.m) return; var p = pt(getSvg(), e); g.setAttribute('transform', 'translate(' + p.x + ',' + p.y + ')');
          var h = hit(p); if (h !== over) { if (over) over.n.classList.remove('over'); if (h) h.n.classList.add('over'); over = h; }
        });
        node.addEventListener('pointerup', function (e) { if (!d) return; var m = d.m, p = pt(getSvg(), e), h = m ? hit(p) : null; end(); if (m) onDrop(id, h ? h.id : null, p); else pick(p); });
        node.addEventListener('pointercancel', end);
        node.addEventListener('click', function (e) { if (!sel || sel === id || e.detail === 0) e.stopPropagation(); });
        node.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); e.stopPropagation(); pick(); } });
        function pick(p) { /* holding a piece and tapping one that is already down = set it down there */
          var there = id === 'top' ? 'spot' : id.charAt(0) === 'm' ? id.split('-')[1] : id.charAt(0) === 'q' ? 'line' : id.charAt(0) === 't' ? 'track' : 'box';
          if (sel && sel !== id && !(sel.charAt(0) === 's' && id.charAt(0) === 's')) { var s0 = sel; sel = null; onDrop(s0, there, p || null); return; }
          sel = sel === id ? null : id; focus = '[data-p="' + id + '"]'; say(sel ? 'You picked up ' + label.replace(/\. .*$/, '').replace(/^(A|One) /, 'a ') + '. Now tap where it goes.' : ''); T.redraw(); refocus(); }
      }, redraw: function () {} };
    function refocus() { var s = getSvg(), n = focus && s && s.querySelector(focus); if (n) try { n.focus({ preventScroll: true }); } catch (e) {} focus = null; }
    return T;
  }

  /* ── block drawings: the library's base-ten blocks, to scale ── */
  function bx(p, x, y, w, h, d, col, gx, gy, gz) {
    var st = shade(col, .45), g = NS('g', {}, p), L = [], i;
    NS('polygon', { points: [x, y, x + d, y - d, x + w + d, y - d, x + w, y].join(' '), fill: tint(col, .35), stroke: st, 'stroke-width': 1 }, g);
    NS('polygon', { points: [x + w, y, x + w + d, y - d, x + w + d, y + h - d, x + w, y + h].join(' '), fill: shade(col, .22), stroke: st, 'stroke-width': 1 }, g);
    NS('rect', { x: x, y: y, width: w, height: h, fill: col, stroke: st, 'stroke-width': 1 }, g);
    for (i = 1; i < gx; i++) L.push('M' + (x + i * w / gx) + ',' + y + 'v' + h, 'M' + (x + i * w / gx) + ',' + y + 'l' + d + ',' + (-d));
    for (i = 1; i < gy; i++) L.push('M' + x + ',' + (y + i * h / gy) + 'h' + w, 'M' + (x + w) + ',' + (y + i * h / gy) + 'l' + d + ',' + (-d));
    for (i = 1; i < (gz || 1); i++) { var o = i * d / gz; L.push('M' + (x + o) + ',' + (y - o) + 'h' + w, 'M' + (x + w + o) + ',' + (y - o) + 'v' + h); }
    if (L.length) NS('path', { d: L.join(' '), stroke: st, 'stroke-width': .7, 'stroke-opacity': .7, fill: 'none' }, g);
    return g;
  }
  var U = 12, TEN = 10 * U, DC = 30, DF = 6, DS = 5;
  function block(p, e, x, y, k) { k = k || 1; var u = U * k, t = TEN * k; return e === 3 ? bx(p, x, y, t, t, DC * k, PV[3], 10, 10, 10) : e === 2 ? bx(p, x, y, t, t, DF * k, PV[2], 10, 10, 1) : e === 1 ? bx(p, x, y, u, t, DS * k, PV[1], 1, 10, 1) : bx(p, x, y, u, u, DS * k, PV[0], 1, 1, 1); }
  var BSZ = { 3: [TEN + DC, TEN + DC], 2: [TEN + DF, TEN + DF], 1: [U + DS, TEN + DS], 0: [U + DS, U + DS] };
  function discR(p, e, x, y, R) { NS('circle', { cx: x, cy: y, r: R, fill: PV[e], stroke: '#fff', 'stroke-width': 2 }, p); var t = fmt(Math.pow(10, e)), fs = (t.length > 3 ? 10 : t.length > 2 ? 13 : 16) * R / 18; NS('text', { x: x, y: y + fs * .36, 'text-anchor': 'middle', 'font-size': fs, fill: ink(e), text: t }, p); }

  var HANDS = {};

  /* ═══ hands-mat: a place-value mat and a box of pieces ═══ */
  HANDS['hands-mat'] = function (box) {
    var KIND = box.dataset.kind || 'blocks', N = +box.dataset.target, DIG = { 3: Math.floor(N / 1000), 2: Math.floor(N / 100) % 10, 1: Math.floor(N / 10) % 10, 0: N % 10 };
    var P = N < 1000 && KIND === 'blocks' && box.dataset.th !== '1' ? [2, 1, 0] : [3, 2, 1, 0], WORD = KIND === 'blocks' ? 'block' : 'disc';
    var START = (box.dataset.start || '0,0,0,0').split(',').map(Number), WANT = box.dataset.want ? box.dataset.want.split(',').map(Number) : null;
    if (WANT) [3, 2, 1, 0].forEach(function (e, i) { DIG[e] = WANT[i]; });
    function fresh() { var c = {}; [3, 2, 1, 0].forEach(function (e, i) { c[e] = []; for (var k = 0; k < START[i]; k++) c[e].push(e); }); return c; }
    var S = state(box.dataset.name || 'mat', { c: fresh() }), H = shell(box), svg = null;
    H.check.textContent = 'Check my mat'; H.reset.textContent = box.dataset.start ? 'Start this mat over' : 'Put everything back in the box';
    function name(e) { return (KIND === 'blocks' ? 'a ' + ONE[e] + 's block' : 'a ' + fmt(Math.pow(10, e)) + ' disc').replace('a ones', 'a ones'); }
    var T = table(function () { return svg; }, function (id, z) {
      var from = id.split('-'), e;
      if (from[0] === 's') { if (z == null || z === 'box') { draw(); return; } e = +from[1]; if (S.c[z].length >= 24) { H.msg('That column is full. Put some pieces back in the box.', 'no'); draw(); return; } S.c[z].push(e); }
      else { var c = +from[1], i = +from[2]; if (String(c) === String(z)) { draw(); return; } e = S.c[c].splice(i, 1)[0]; if (z != null && z !== 'box') S.c[z].push(e); }
      undone(box, S); H.msg(''); draw();
    }, function (t) { H.msg(t); });
    /* where the pieces in one column sit; the student counts them, the mat never does */
    function layout(list, cw, R) {
      var pos = [], y = 0, order = list.map(function (e, i) { return [e, i]; });
      if (KIND === 'discs') { var per = Math.max(1, Math.floor((cw + 1) / (2 * R + 5))), pad = (cw - per * (2 * R + 5) + 5) / 2; order.forEach(function (o, k) { pos[o[1]] = [pad + (k % per) * (2 * R + 5) + R, 8 + R + Math.floor(k / per) * (2 * R + 6)]; }); return { pos: pos, h: 16 + Math.ceil(list.length / per) * (2 * R + 6) }; }
      order.sort(function (a, b) { return b[0] - a[0] || a[1] - b[1]; });
      [3, 2, 1, 0].forEach(function (e) {
        var g = order.filter(function (o) { return o[0] === e; }); if (!g.length) return;
        if (e >= 2) { var d = e === 3 ? DC : DF, step = e === 3 ? 24 : 15; g.forEach(function (o, k) { pos[o[1]] = [Math.max(4, (cw - TEN - d) / 2), y + d + 8 + k * step]; }); y += d + 8 + (g.length - 1) * step + TEN; }
        else if (e === 1) { var pr = Math.max(1, Math.floor((cw - 12) / (U + 10))); g.forEach(function (o, k) { pos[o[1]] = [10 + (k % pr) * (U + 10), y + DS + 8 + Math.floor(k / pr) * (TEN + 12)]; }); y += Math.ceil(g.length / pr) * (TEN + 12) + DS + 2; }
        else { var p0 = Math.max(1, Math.floor((cw - 14) / (U + 14))); g.forEach(function (o, k) { pos[o[1]] = [12 + (k % p0) * (U + 14), y + DS + 10 + Math.floor(k / p0) * (U + 14)]; }); y += Math.ceil(g.length / p0) * (U + 14) + DS + 6; }
      });
      return { pos: pos, h: y + 12 };
    }
    function draw() {
      var cssW = box.clientWidth || 700, narrow = cssW < 560, W, CW = {}, rows, R = 18, HD = 40;
      if (KIND === 'blocks') { var pad = narrow ? 14 : 22; P.forEach(function (e) { CW[e] = e >= 2 ? TEN + (e === 3 ? DC : DF) + pad : e === 1 ? 5 * (U + 10) + 24 : 5 * (U + 14) + 10; }); rows = narrow ? (P.length === 4 ? [[3, 2], [1, 0]] : [[2], [1, 0]]) : [P]; W = narrow ? 340 : Math.max(560, Math.min(720, cssW)); }
      else { rows = [P]; W = narrow ? 344 : Math.max(560, Math.min(720, cssW)); R = narrow ? 16 : box.dataset.start ? 15 : 20; }
      rows.forEach(function (r) { var t = r.reduce(function (a, e) { return a + (KIND === 'blocks' ? CW[e] : 1); }, 0); r.forEach(function (e) { CW[e] = (W - 8) * (KIND === 'blocks' ? CW[e] : 1) / t; }); });
      var y = 2, geo = {}, L = {};
      rows.forEach(function (r) { var h = KIND === 'blocks' ? (r.some(function (e) { return e > 0; }) ? TEN + 50 : 90) : 4 * (2 * R + 6) + 14, x = 4; r.forEach(function (e) { L[e] = layout(S.c[e], CW[e] - 6, R); h = Math.max(h, L[e].h); }); r.forEach(function (e) { geo[e] = { x: x, y: y, w: CW[e], h: h + HD }; x += CW[e]; }); y += h + HD + 8; });
      var BH = KIND === 'blocks' ? (narrow ? 112 : 134) : 78, by = y, HH = by + BH + 4;
      H.stage.innerHTML = ''; T.clear();
      svg = NS('svg', { viewBox: '0 0 ' + W + ' ' + HH, role: 'group', 'aria-label': 'Place-value mat and a box of ' + (KIND === 'blocks' ? 'base-ten blocks' : 'number discs') }, H.stage);
      var bg = NS('g', {}, svg);
      NS('rect', { class: 'zbg', x: 4, y: by, width: W - 8, height: BH, rx: 12, fill: '#F6F7FB', stroke: '#C9CFDB', 'stroke-width': 2, 'stroke-dasharray': '7 5' }, bg);
      NS('text', { x: 16, y: by + 18, 'font-size': 12, fill: '#5B6478', text: 'BOX OF ' + (KIND === 'blocks' ? 'BLOCKS' : 'DISCS') }, bg);
      T.zone(bg, { x: 4, y: by, w: W - 8, h: BH }, 'box', 'The box. Put a piece back');
      P.forEach(function (e) {
        var g = geo[e], z = NS('g', {}, svg);
        NS('rect', { class: 'zbg', x: g.x + 3, y: g.y, width: g.w - 6, height: g.h, rx: 12, fill: '#fff', stroke: '#D9DEEA', 'stroke-width': 2 }, z);
        NS('rect', { x: g.x + 3, y: g.y, width: g.w - 6, height: 32, rx: 12, fill: PV[e] }, z);
        NS('text', { x: g.x + g.w / 2, y: g.y + 22, 'text-anchor': 'middle', 'font-size': narrow ? 13 : 16, fill: ink(e), text: PL[e] }, z);
        T.zone(z, g, String(e), PL[e] + ' column');
      });
      P.forEach(function (c) { var g = geo[c];
        var idx = S.c[c].map(function (e, i) { return i; }); if (KIND === 'blocks') idx.sort(function (a, b) { return L[c].pos[a][1] - L[c].pos[b][1]; });
        idx.forEach(function (i) { var e = S.c[c][i], p = L[c].pos[i], n = NS('g', {}, svg), x = g.x + 3 + p[0], yy = g.y + HD + p[1] - (KIND === 'blocks' ? 4 : 0);
          if (KIND === 'blocks') { block(n, e, x, yy); if (e < 2) NS('rect', { x: x - 5, y: yy - DS - 4, width: U + DS + 8, height: (e ? TEN : U) + DS + 9, fill: 'transparent' }, n); } else discR(n, e, x, yy, R);
          T.piece(n, 'm-' + c + '-' + i, ghostOf(e, R), 'One ' + fmt(Math.pow(10, e)) + ' ' + WORD + '. It is in the ' + PL[c] + ' column'); }); });
      P.forEach(function (e, i) { var sl = (W - 8) / P.length, cx = 4 + sl * i + sl / 2, cy = by + BH / 2 + (KIND === 'blocks' ? 14 : 8), n = NS('g', {}, svg);
        if (KIND === 'blocks') { var k = narrow ? (P.length === 4 ? .46 : .55) : .6, w = (e >= 2 ? TEN : U) * k, h = (e >= 1 ? TEN : U) * k; if (e === 0) { k = 1; w = h = U; } for (var q = 2; q >= 0; q--) block(n, e, cx - w / 2 + q * (e < 2 ? 15 : 3) - (e < 2 ? 15 : 3), cy - h / 2 - q * (e < 2 ? 0 : 3) + 5, k); NS('rect', { x: cx - 38, y: cy - 46, width: 76, height: 92, fill: 'transparent' }, n); }
        else { for (var q2 = 2; q2 >= 0; q2--) discR(n, e, cx + q2 * 3, cy - q2 * 4, R); NS('rect', { x: cx - 30, y: cy - 30, width: 60, height: 60, fill: 'transparent' }, n); }
        T.piece(n, 's-' + e, ghostOf(e, R), 'A ' + fmt(Math.pow(10, e)) + ' ' + WORD + '. It is in the box'); });
    }
    function ghostOf(e, R) { return function (g) { if (KIND === 'blocks') { var s = BSZ[e]; block(g, e, -s[0] / 2, -s[1] / 2 + (e === 3 ? DC : DS)); } else discR(g, e, 0, 0, R * 1.12); }; }
    T.redraw = draw;
    H.check.onclick = function () {
      var c, i, e;
      if (!P.some(function (k) { return S.c[k].length; })) { H.msg('Your mat is empty. Pick up a ' + WORD + ' from the box and set it in its column.', 'no'); return; }
      for (i = 0; i < P.length; i++) { c = P[i]; for (e = 0; e < S.c[c].length; e++) if (S.c[c][e] !== c) { H.msg('Look in the <b>' + PL[c] + '</b> column. One ' + WORD + ' there is worth ' + fmt(Math.pow(10, S.c[c][e])) + '. Which column does it belong in?', 'no'); return; } }
      for (i = 0; i < P.length; i++) { c = P[i]; if (S.c[c].length !== DIG[c]) {
        if (box.dataset.start) { var v = P.reduce(function (t, k) { return t + S.c[k].length * Math.pow(10, k); }, 0);
          H.msg(v !== N ? 'Your mat is worth ' + fmt(v) + ' now. ' + (WANT ? 'It should still be worth ' + fmt(N) + '. A fair trade is 1 piece for 10 of the next smaller piece.' : (box.dataset.why || 'It should show ' + fmt(N) + '.')) : 'Your mat is worth ' + fmt(N) + ', but look at the <b>' + PL[c] + '</b> column. ' + (S.c[c].length >= 10 ? 'There are 10 or more pieces there. Trade 10 of them for 1 of the next bigger piece.' : 'Read the step again to see how to group the pieces.'), 'no'); return; }
        H.msg(DIG[c] === 0 ? 'The digit in the ' + PL[c].toLowerCase() + ' place is 0. What should that column look like?' : 'Count the pieces in the <b>' + PL[c] + '</b> column. Then look at the digit in the ' + PL[c].toLowerCase() + ' place. You have too ' + (S.c[c].length > DIG[c] ? 'many' : 'few') + '.', 'no'); return; } }
      H.msg('✓ ' + (box.dataset.ok || 'Your mat shows ' + fmt(N) + '. Every piece is in its place.'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.c = fresh(); undone(box, S); H.msg(''); draw(); };
    onWidth(box, draw); draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'Your mat shows ' + fmt(N) + '.'), 'ok');
  };

  /* ═══ hands-stack: lay hundreds blocks flat, one on top of another, until they make a thousand cube ═══ */
  HANDS['hands-stack'] = function (box) {
    var S = state(box.dataset.name || 'stack', { n: 0 }), H = shell(box), svg = null, a = 11, hx2 = 10 * a * .866, hy = 10 * a * .5;
    H.check.textContent = 'Check my stack'; H.reset.textContent = 'Put the blocks back';
    /* one hundreds block lying flat: x,y = the front corner of its top face */
    function slab(p, x, y, col, k) { k = k || 1; var X = hx2 * k, Y = hy * k, h = a * k, st = shade(col, .45), g = NS('g', {}, p), L = [], i;
      NS('polygon', { points: [x - X, y - Y, x, y, x, y + h, x - X, y - Y + h].join(' '), fill: col, stroke: st, 'stroke-width': 1 }, g);
      NS('polygon', { points: [x, y, x + X, y - Y, x + X, y - Y + h, x, y + h].join(' '), fill: shade(col, .22), stroke: st, 'stroke-width': 1 }, g);
      NS('polygon', { points: [x, y, x + X, y - Y, x, y - 2 * Y, x - X, y - Y].join(' '), fill: tint(col, .35), stroke: st, 'stroke-width': 1 }, g);
      for (i = 1; i < 10; i++) { var t = i / 10; L.push('M' + (x + X * t) + ',' + (y - Y * t) + 'l' + (-X) + ',' + (-Y), 'M' + (x - X * t) + ',' + (y - Y * t) + 'l' + X + ',' + (-Y), 'M' + (x + X * t) + ',' + (y - Y * t) + 'v' + h, 'M' + (x - X * t) + ',' + (y - Y * t) + 'v' + h); }
      NS('path', { d: L.join(' '), stroke: st, 'stroke-width': .7, 'stroke-opacity': .7, fill: 'none' }, g); return g; }
    var T = table(function () { return svg; }, function (id, z) {
      if (id === 's' && z === 'spot') { if (S.n >= 12) { H.msg('That is a very tall stack! Take some off and look at its shape.', 'no'); draw(); return; } S.n++; }
      else if (id === 'top' && z !== 'spot') S.n--; else { draw(); return; }
      undone(box, S); H.msg(''); draw();
    }, function (t) { H.msg(t); });
    function draw() {
      var narrow = (box.clientWidth || 700) < 560, W = narrow ? 340 : 640, SH = 300, HH = narrow ? SH + 156 : SH, sp = narrow ? { x: 4, y: 4, w: W - 8, h: SH - 8 } : { x: 290, y: 4, w: 346, h: SH - 8 }, bz = narrow ? { x: 4, y: SH + 2, w: W - 8, h: 150 } : { x: 4, y: 4, w: 276, h: SH - 8 };
      H.stage.innerHTML = ''; T.clear(); svg = NS('svg', { viewBox: '0 0 ' + W + ' ' + HH, role: 'group', 'aria-label': 'Hundreds blocks to stack' }, H.stage);
      var b = NS('g', {}, svg); NS('rect', { class: 'zbg', x: bz.x, y: bz.y, width: bz.w, height: bz.h, rx: 12, fill: '#F6F7FB', stroke: '#C9CFDB', 'stroke-width': 2, 'stroke-dasharray': '7 5' }, b); NS('text', { x: bz.x + 12, y: bz.y + 19, 'font-size': 12, fill: '#5B6478', text: 'BOX OF HUNDREDS BLOCKS' }, b); T.zone(b, bz, 'box', 'The box. Put a block back');
      var z = NS('g', {}, svg); NS('rect', { class: 'zbg', x: sp.x, y: sp.y, width: sp.w, height: sp.h, rx: 12, fill: '#fff', stroke: '#D9DEEA', 'stroke-width': 2 }, z); NS('text', { x: sp.x + 12, y: sp.y + 19, 'font-size': 12, fill: '#5B6478', text: 'STACK THEM HERE' }, z);
      var cx = sp.x + sp.w / 2, fy = sp.y + sp.h - 14; NS('polygon', { points: [cx, fy, cx + hx2, fy - hy, cx, fy - 2 * hy, cx - hx2, fy - hy].join(' '), fill: '#F6F7FB', stroke: '#C9CFDB', 'stroke-width': 2, 'stroke-dasharray': '6 5' }, z);
      T.zone(z, sp, 'spot', 'The stacking spot');
      for (var i = 0; i < S.n; i++) { var g = NS('g', {}, svg); slab(g, cx, fy - a * (i + 1), PV[2]); if (i === S.n - 1) T.piece(g, 'top', function (q) { slab(q, 0, hy, PV[2]); }, 'The top hundreds block on your stack'); else g.setAttribute('pointer-events', 'none'); }
      var s = NS('g', {}, svg), k = narrow ? .78 : 1; for (i = 0; i < 3; i++) slab(s, bz.x + bz.w / 2, bz.y + bz.h / 2 + hy * k + 8 - i * a * k, PV[2], k);
      T.piece(s, 's', function (q) { slab(q, 0, hy, PV[2]); }, 'A hundreds block. It is in the box');
    }
    T.redraw = draw;
    H.check.onclick = function () {
      if (!S.n) { H.msg('Pick up a hundreds block and set it on the stacking spot.', 'no'); return; }
      if (S.n < 10) { H.msg('It is still flatter than a cube. A hundreds block is 10 ones wide. Is your stack 10 ones tall yet? Count the layers.', 'no'); return; }
      if (S.n > 10) { H.msg('Now it is taller than it is wide. Count the layers and take some off the top.', 'no'); return; }
      H.msg('✓ A cube! It is 10 wide, 10 deep and 10 tall.', 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.n = 0; undone(box, S); H.msg(''); draw(); };
    onWidth(box, draw); draw(); if (S.ok) H.msg('✓ A cube! It is 10 wide, 10 deep and 10 tall.', 'ok');
  };

  /* pick up an HTML card: drag it, or tap it and then tap a place */
  function carry(node, drop, tap) {
    var d = null;
    node.addEventListener('pointerdown', function (e) { if (e.button > 0) return; e.preventDefault(); e.stopPropagation(); d = { x: e.clientX, y: e.clientY, m: 0 }; node.setPointerCapture(e.pointerId); });
    node.addEventListener('pointermove', function (e) { if (!d) return; var dx = e.clientX - d.x, dy = e.clientY - d.y; if (!d.m && Math.abs(dx) + Math.abs(dy) > 6) { d.m = 1; node.classList.add('dragging'); } if (d.m) node.style.transform = 'translate(' + dx + 'px,' + dy + 'px)'; });
    node.addEventListener('pointerup', function (e) { if (!d) return; var m = d.m; d = null; node.classList.remove('dragging'); node.style.transform = ''; if (!m) { tap(); return; } drop(e.clientX, e.clientY); });
    node.addEventListener('pointercancel', function () { d = null; node.classList.remove('dragging'); node.style.transform = ''; });
    node.addEventListener('click', function (e) { e.stopPropagation(); });
    node.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); e.stopPropagation(); tap(); } });
  }
  function over(n, x, y) { var r = n.getBoundingClientRect(); return x >= r.left - 8 && x <= r.right + 8 && y >= r.top - 14 && y <= r.bottom + 14; }
  function placeable(n, label, fn) { n.setAttribute('role', 'button'); n.tabIndex = 0; n.setAttribute('aria-label', label); n.addEventListener('click', fn); n.addEventListener('keydown', function (e) { if (e.target === n && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); fn(); } }); }

  /* ═══ hands-cards: the library's place-value cards. Lay a shorter card on a longer one and the zeros hide ═══ */
  HANDS['hands-cards'] = function (box) {
    var DO = box.dataset.do || 'join', V = box.dataset.cards.split(',').map(Number), N = +box.dataset.target;
    var NEED = [3, 2, 1, 0].map(function (e) { return Math.floor(N / Math.pow(10, e)) % 10 * Math.pow(10, e); }).filter(Boolean);
    var S = state(box.dataset.name || 'cards', { on: DO === 'apart' ? V.map(function (v, i) { return i; }) : [] }), H = shell(box), sel = null;
    H.check.textContent = DO === 'apart' ? 'Check my cards' : 'Check my stack'; H.reset.textContent = 'Start over with the cards';
    H.stage.innerHTML = '<div class="hd-stands"><div><p class="hd-lab">' + (DO === 'apart' ? 'The stack' : 'Stack the cards here') + '</p><div class="hd-stand"></div></div></div><div class="hd-table"><p class="hd-lab">' + (DO === 'apart' ? 'Lay the cards out here' : 'Cards on the table') + '</p><div class="in"></div></div>';
    var stand = $('.hd-stand', box), tbl = $('.hd-table', box), tin = $('.in', tbl);
    function pl(v) { return String(v).length - 1; }
    function mk(i) { var v = V[i], e = pl(v), b = document.createElement('div'), t = String(v), h = ''; b.className = 'hd-card' + (sel === i ? ' sel' : ''); b.style.setProperty('--c', PV[e]); b.style.setProperty('--b', tint(PV[e], .86)); b.style.setProperty('--k', shade(PV[e], .3)); b.setAttribute('role', 'button'); b.tabIndex = 0; b.dataset.i = i; b.setAttribute('aria-label', 'The ' + fmt(v) + ' card' + (S.on.indexOf(i) > -1 ? ', on the stack' : ', on the table'));
      for (var k = 0; k < t.length; k++) h += '<span>' + t.charAt(k) + '</span>' + (t.length === 4 && k === 0 ? '<span class="cm">,</span>' : ''); b.innerHTML = h; return b; }
    function move(i, to) {
      var at = S.on.indexOf(i); sel = null;
      if (to === 'stand' && at < 0) { var same = S.on.filter(function (k) { return pl(V[k]) === pl(V[i]); })[0]; if (same != null) { H.msg('There is already a ' + PL[pl(V[i])].toLowerCase() + ' card on the stack. Pull that one off first.', 'no'); draw(); return; } S.on.push(i); undone(box, S); H.msg(''); }
      else if (to === 'table' && at > -1) { S.on.splice(at, 1); undone(box, S); H.msg(''); }
      draw();
    }
    function hook(n, i) { carry(n, function (x, y) { move(i, over(stand, x, y) ? 'stand' : 'table'); }, function () { if (sel != null && sel !== i && (S.on.indexOf(i) > -1 || S.on.indexOf(sel) > -1)) { move(sel, S.on.indexOf(i) > -1 ? 'stand' : 'table'); return; } sel = sel === i ? null : i; H.msg(sel == null ? '' : 'You picked up the ' + fmt(V[i]) + ' card. Now tap where it goes.'); draw(); var f = $('[data-i="' + i + '"]', box); if (f) f.focus({ preventScroll: true }); }); }
    function draw() {
      stand.innerHTML = ''; tin.innerHTML = '';
      S.on.slice().sort(function (a, b) { return V[b] - V[a]; }).forEach(function (i) { var c = mk(i); stand.appendChild(c); hook(c, i); });
      V.forEach(function (v, i) { if (S.on.indexOf(i) < 0) { var c = mk(i); tin.appendChild(c); hook(c, i); } });
      stand.classList.toggle('wait', sel != null); tbl.classList.toggle('wait', sel != null);
    }
    placeable(stand, 'The stack', function () { if (sel != null) move(sel, 'stand'); }); placeable(tbl, 'The table', function () { if (sel != null) move(sel, 'table'); });
    H.check.onclick = function () {
      var on = S.on.map(function (i) { return V[i]; });
      if (DO === 'apart') { if (S.on.length) { H.msg('Some cards are still stacked. Pull off the shortest card first.', 'no'); return; } H.msg('✓ ' + (box.dataset.ok || 'All the cards are apart. Add them and you get ' + fmt(N) + ' again.'), 'ok'); finish(box, S); return; }
      if (!on.length) { H.msg('Pick up a card and lay it on the stack.', 'no'); return; }
      var bad = on.filter(function (v) { return NEED.indexOf(v) < 0; })[0], miss = NEED.filter(function (v) { return on.indexOf(v) < 0; })[0];
      if (bad) { H.msg('Look at your ' + fmt(bad) + ' card. That is ' + String(bad).charAt(0) + ' ' + ONE[pl(bad)] + (+String(bad).charAt(0) > 1 ? 's' : '') + '. Is that one of the parts you need?', 'no'); return; }
      if (miss) { H.msg('One part is missing. Do you have a card for the ' + PL[pl(miss)].toLowerCase() + '?', 'no'); return; }
      H.msg('✓ ' + (box.dataset.ok || 'Your stack has every part.'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.on = DO === 'apart' ? V.map(function (v, i) { return i; }) : []; sel = null; undone(box, S); H.msg(''); draw(); };
    draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'Your cards are ready.'), 'ok');
  };

  /* ═══ hands-words: lay word cards on a line to write a number in word form ═══ */
  HANDS['hands-words'] = function (box) {
    var W = box.dataset.words.split('|'), G = box.dataset.target, S = state(box.dataset.name || 'words', { l: [] }), H = shell(box), sel = null;
    H.check.textContent = 'Check my words'; H.reset.textContent = 'Clear the line';
    H.stage.innerHTML = '<p class="hd-lab">Lay the words here, left to right</p><div class="hd-line"></div><div class="hd-table"><p class="hd-lab">Word cards</p><div class="in"></div></div>';
    var line = $('.hd-line', box), tbl = $('.hd-table', box), tin = $('.in', tbl);
    function mk(i) { var b = document.createElement('div'); b.className = 'hd-word' + (sel === i ? ' sel' : ''); b.textContent = W[i]; b.setAttribute('role', 'button'); b.tabIndex = 0; b.dataset.i = i; b.setAttribute('aria-label', 'Word card: ' + W[i]); return b; }
    function put(i, at) { var k = S.l.indexOf(i); if (k > -1) { S.l.splice(k, 1); if (at != null && k < at) at--; } if (at != null) S.l.splice(at, 0, i); sel = null; undone(box, S); H.msg(''); draw(); }
    function spot(x, y) { var c = $$('.hd-word', line), n = 0; c.forEach(function (w, k) { var r = w.getBoundingClientRect(); if (y > r.bottom + 4 || (y > r.top - 4 && x > r.left + r.width / 2)) n = k + 1; }); return n; }
    function hook(n, i) { carry(n, function (x, y) { if (over(line, x, y)) put(i, spot(x, y)); else put(i, null); }, function () { if (sel != null && sel !== i && S.l.indexOf(i) > -1) { put(sel, S.l.indexOf(i)); return; } sel = sel === i ? null : i; H.msg(sel == null ? '' : 'You picked up "' + W[i] + '." Now tap the line to lay it at the end.'); draw(); var f = $('[data-i="' + i + '"]', box); if (f) f.focus({ preventScroll: true }); }); }
    function draw() { line.innerHTML = ''; tin.innerHTML = ''; S.l.forEach(function (i) { var c = mk(i); line.appendChild(c); hook(c, i); }); W.forEach(function (w, i) { if (S.l.indexOf(i) < 0) { var c = mk(i); tin.appendChild(c); hook(c, i); } }); line.classList.toggle('wait', sel != null); tbl.classList.toggle('wait', sel != null); }
    placeable(line, 'The writing line', function () { if (sel != null) put(sel, S.l.indexOf(sel) > -1 ? S.l.length : S.l.length); }); placeable(tbl, 'The table of word cards', function () { if (sel != null) put(sel, null); });
    H.check.onclick = function () {
      var got = S.l.map(function (i) { return W[i]; }), g = G.split('|');
      if (!got.length) { H.msg('Pick up a word card and lay it on the line.', 'no'); return; }
      if (got.join('|') === G) { H.msg('✓ You wrote ' + (box.dataset.num || 'the number') + ' in word form.', 'ok'); finish(box, S); return; }
      if (got.indexOf('and') > -1) { H.msg('We don\'t say "and" in a whole number. Take that card off the line.', 'no'); return; }
      for (var k = 0; k < g.length; k++) if (got[k] !== g[k]) { H.msg(k ? 'Good so far: "' + got.slice(0, k).join(' ').replace(/,$/, '') + '." What comes next when you read the number from left to right?' : 'Start with the thousands. What is the first digit, and what is its place?', 'no'); return; }
      H.msg('There are extra words at the end. Read your line out loud.', 'no');
    };
    H.reset.onclick = function () { S.l = []; sel = null; undone(box, S); H.msg(''); draw(); };
    draw(); if (S.ok) H.msg('✓ You wrote ' + (box.dataset.num || 'the number') + ' in word form.', 'ok');
  };

  /* ═══ hands-draw: a place-value chart to draw on, with a pencil ═══ */
  HANDS['hands-draw'] = function (box) {
    var N = +box.dataset.target, S = state(box.dataset.name || 'draw', { s: [] }), H = shell(box), HGT = 230;
    H.check.textContent = 'My drawing is done'; H.reset.textContent = 'Erase it all';
    H.stage.innerHTML = '<div class="hd-pad"><div class="hd-heads">' + (box.dataset.free ? [] : [3, 2, 1, 0]).map(function (e) { return '<b style="background:' + PV[e] + ';color:' + ink(e) + '">' + PL[e] + '</b>'; }).join('') + '</div><canvas aria-label="' + (box.dataset.free ? 'Blank paper' : 'A place-value chart') + ' to draw on. If you can\'t draw here, draw it in your math journal, then press My drawing is done." role="img"></canvas></div>';
    var un = document.createElement('button'); un.type = 'button'; un.className = 'sb-btn ghost sm'; un.textContent = 'Erase the last line'; H.reset.parentNode.insertBefore(un, H.reset);
    var jr = document.createElement('label'); jr.style.cssText = 'display:flex;gap:8px;align-items:center;font-weight:800;margin-top:8px'; jr.innerHTML = '<input type="checkbox" style="width:22px;height:22px"> I drew it in my math journal'; $('.hd-row', box).after(jr); var jc = $('input', jr); jc.checked = !!S.j; jc.onchange = function () { S.j = jc.checked ? 1 : 0; SB.save(); };
    var cv = $('canvas', box), cx = cv.getContext('2d'), cur = null, W = 0;
    function draw() { var r = window.devicePixelRatio || 1; W = cv.clientWidth || 600; cv.style.height = HGT + 'px'; cv.width = W * r; cv.height = HGT * r; cx.setTransform(r, 0, 0, r, 0, 0); cx.clearRect(0, 0, W, HGT); cx.strokeStyle = '#D9DEEA'; cx.lineWidth = 2; (box.dataset.free ? [] : [1, 2, 3]).forEach(function (i) { cx.beginPath(); cx.moveTo(W * i / 4, 0); cx.lineTo(W * i / 4, HGT); cx.stroke(); }); S.s.forEach(line); }
    function line(s) { cx.strokeStyle = cx.fillStyle = '#27303F'; cx.lineWidth = 3; cx.lineCap = cx.lineJoin = 'round'; if (s.length < 3) { cx.beginPath(); cx.arc(s[0][0] * W, s[0][1], 5, 0, 7); cx.fill(); return; } cx.beginPath(); s.forEach(function (p, i) { if (i) cx.lineTo(p[0] * W, p[1]); else cx.moveTo(p[0] * W, p[1]); }); cx.stroke(); }
    function at(e) { var r = cv.getBoundingClientRect(); return [Math.round((e.clientX - r.left) / r.width * 1000) / 1000, Math.round(e.clientY - r.top)]; }
    cv.addEventListener('pointerdown', function (e) { if (e.button > 0) return; e.preventDefault(); cv.setPointerCapture(e.pointerId); cur = [at(e)]; S.s.push(cur); draw(); });
    cv.addEventListener('pointermove', function (e) { if (!cur) return; var p = at(e), q = cur[cur.length - 1]; if (Math.abs(p[0] - q[0]) * W + Math.abs(p[1] - q[1]) < 3) return; cur.push(p); draw(); });
    ['pointerup', 'pointercancel'].forEach(function (t) { cv.addEventListener(t, function () { if (!cur) return; cur = null; undone(box, S); H.msg(''); }); });
    un.onclick = function () { S.s.pop(); undone(box, S); draw(); };
    H.reset.onclick = function () { S.s = []; undone(box, S); H.msg(''); draw(); };
    H.check.onclick = function () {
      if (box.dataset.free) { if (!S.j && S.s.length < +box.dataset.free) { H.msg(box.dataset.why || 'Your drawing needs more parts.', 'no'); return; } H.msg('✓ ' + (box.dataset.ok || 'Now use your drawing.'), 'ok'); finish(box, S); return; }
      var miss = null; if (!S.j) [3, 2, 1, 0].forEach(function (e, i) { var d = Math.floor(N / Math.pow(10, e)) % 10, n = S.s.filter(function (s) { var m = s.reduce(function (t, p) { return t + p[0]; }, 0) / s.length; return Math.floor(m * 4) === i; }).length; if (d && n < d && miss == null) miss = e; });
      if (miss != null) { H.msg('Look at the <b>' + PL[miss] + '</b> part of your chart. Count what you drew, then look at the digit.', 'no'); return; }
      H.msg('✓ Now count your shapes and fill in the boxes.', 'ok'); finish(box, S);
    };
    onWidth(box, draw); draw(); requestAnimationFrame(draw);
    document.addEventListener('sb:tab', function () { requestAnimationFrame(draw); });
  };

  /* a job with two tools shows only the one it is on, so a step never points past the wrong tool */
  function oneTool(j) {
    var tools = $$('[data-for]', j), steps = $$('.sb-step', j); if (tools.length < 2) return;
    var now = -1; steps.forEach(function (s, i) { if (s.classList.contains('now')) now = i; }); var show = tools[0];
    tools.forEach(function (t) { var i = steps.findIndex(function (s) { return (s.dataset.need || '').split(' ').indexOf(t.dataset.for) > -1; }); if (i > -1 && i <= now) show = t; });
    var past = true; tools.forEach(function (t) { t.style.display = t === show || (j.dataset.both && past) ? '' : 'none'; if (t === show) past = false; });
  }
  /* ═══ hands-cover: two numbers under paper covers. Slide covers off from the left and stop at the first place that is different ═══ */
  HANDS['hands-cover'] = function (box) {
    var A = ('000' + box.dataset.a).slice(-4), B = ('000' + box.dataset.b).slice(-4), S = state(box.dataset.name || 'cover', { off: [] }), H = shell(box), sel = null, dec = 3;
    for (var i = 0; i < 4; i++) if (A.charAt(i) !== B.charAt(i)) { dec = i; break; }
    H.check.textContent = 'I found the place'; H.reset.textContent = 'Put all the covers back';
    H.stage.innerHTML = '<div class="hd-cmp">' + [3, 2, 1, 0].map(function (e, i) { return '<div class="cc" data-c="' + i + '" style="--c:' + PV[e] + ';--k:' + ink(e) + '"><b>' + PL[e] + '</b><div class="dg"><span>' + A.charAt(i) + '</span><span>' + B.charAt(i) + '</span></div></div>'; }).join('') + '</div><div class="hd-table"><p class="hd-lab">Lay the covers here</p><div class="in"></div></div>';
    var cols = $$('.cc', box), tbl = $('.hd-table', box), tin = $('.in', tbl);
    function mk(i) { var d = document.createElement('div'); d.className = 'cover' + (sel === i ? ' sel' : ''); d.textContent = PL[3 - i]; d.dataset.i = i; d.setAttribute('role', 'button'); d.tabIndex = 0; d.setAttribute('aria-label', 'Paper cover for the ' + PL[3 - i].toLowerCase() + ' place' + (S.off.indexOf(i) > -1 ? ', on the table' : '')); return d; }
    function put(i, on) { var k = S.off.indexOf(i); if (on && k > -1) S.off.splice(k, 1); else if (!on && k < 0) S.off.push(i); sel = null; undone(box, S); H.msg(''); draw(); }
    function hook(n, i) { carry(n, function (x, y) { put(i, over(cols[i], x, y)); }, function () { sel = sel === i ? null : i; H.msg(sel == null ? '' : 'You picked up the ' + PL[3 - i].toLowerCase() + ' cover. Now tap where it goes.'); draw(); var f = $('[data-i="' + i + '"]', box); if (f) f.focus({ preventScroll: true }); }); }
    function draw() { tin.innerHTML = ''; cols.forEach(function (c, i) { var o = $('.cover', c), off = S.off.indexOf(i) > -1; if (o) o.remove(); $('.dg', c).setAttribute('aria-hidden', !off); $('.dg', c).style.visibility = off ? '' : 'hidden'; var n = mk(i); (off ? tin : c).appendChild(n); hook(n, i); }); tbl.classList.toggle('wait', sel != null); }
    cols.forEach(function (c, i) { c.addEventListener('click', function () { if (sel === i) put(i, true); }); });
    placeable(tbl, 'The table for covers', function () { if (sel != null) put(sel, false); });
    H.check.onclick = function () {
      for (var i = 0; i <= dec; i++) if (S.off.indexOf(i) < 0) { H.msg(i === 0 ? 'Start at the left, with the biggest place. Slide off the <b>Thousands</b> cover.' : S.off.some(function (k) { return k > i; }) ? 'You skipped the <b>' + PL[3 - i] + '</b>. Check the places in order from left to right.' : 'The digits so far are the same. Slide off the next cover.', 'no'); return; }
      if (S.off.some(function (k) { return k > dec; })) { H.msg('You only need to look until the digits are different. Put back the covers you didn\'t need.', 'no'); return; }
      H.msg('✓ ' + (box.dataset.ok || 'The digits are different in the ' + PL[3 - dec].toLowerCase() + ' place.'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.off = []; sel = null; undone(box, S); H.msg(''); draw(); };
    draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'You found the place.'), 'ok');
  };

  /* ═══ hands-column: write a stacked addition or subtraction, digit by digit, like on paper ═══
     data-op "+" or "-", data-a, data-b, data-line "b" or "a,b" (the student writes that number in too, to practice lining up),
     data-blank "a1,b3" (single missing digits; place 0 = ones), data-given="1" (the answer is already there), data-marks="1" (the small regrouping numbers are required) */
  HANDS['hands-column'] = function (box) {
    var OP = box.dataset.op, A = +box.dataset.a, B = +box.dataset.b, R = OP === '+' ? A + B : A - B, LINE = (box.dataset.line || '').split(','), BL = (box.dataset.blank || '').split(','), GIV = !!box.dataset.given, MK = !!box.dataset.marks;
    var S = state(box.dataset.name || 'col', { v: {} }), H = shell(box), E = [3, 2, 1, 0], ONEOF = ['one', 'ten', 'hundred', 'thousand'];
    H.check.textContent = 'Check my work'; H.reset.textContent = 'Erase my work';
    function dg(n, e) { var p = Math.pow(10, e); return n < p && e > 0 ? '' : String(Math.floor(n / p) % 10); }
    var D = { a: [0, 1, 2, 3].map(function (e) { return dg(A, e); }), b: [0, 1, 2, 3].map(function (e) { return dg(B, e); }), s: [0, 1, 2, 3].map(function (e) { return dg(R, e); }) }, M = ['', '', '', ''], i, j, k;
    if (OP === '+') { for (i = 0, k = 0; i < 4; i++) { if (k) M[i] = '1'; k = +D.a[i] + +D.b[i] + k > 9 ? 1 : 0; } }
    else { var t = D.a.map(Number); for (i = 0; i < 4; i++) if (t[i] < +D.b[i]) { for (j = i + 1; t[j] === 0; j++); t[j]--; for (k = j - 1; k > i; k--) t[k] = 9; t[i] += 10; } for (i = 0; i < 4; i++) M[i] = t[i] !== +D.a[i] ? String(t[i]) : ''; var TOP = t; }
    function asks(r, e) { return r === 's' ? !GIV : r === 'm' ? (OP === '-' || e > 0) : LINE.indexOf(r) > -1 || BL.indexOf(r + e) > -1; }
    var NM = { m: 'Small box above the ', a: 'Top number, ', b: 'Bottom number, ', s: 'Answer, ' };
    function cell(r, e) { if (!asks(r, e)) return '<span class="hc-d' + (r === 's' ? ' r' : '') + '" data-d="' + r + e + '">' + (r === 'm' ? '' : D[r][e]) + '</span>'; return '<input class="hc-i ' + r + '" data-c="' + r + e + '" inputmode="numeric" autocomplete="off" maxlength="' + (r === 'm' ? 2 : 1) + '" aria-label="' + NM[r] + PL[e].toLowerCase() + '" value="' + (S.v[r + e] || '') + '">'; }
    function draw() {
      H.stage.innerHTML = '<div class="hc" role="group" aria-label="A stacked ' + (OP === '+' ? 'addition' : 'subtraction') + ' problem"><span></span>' + E.map(function (e) { return '<b style="background:' + PV[e] + ';color:' + ink(e) + '">' + PL[e] + '</b>'; }).join('') +
        ['m', 'a', 'b', 's'].map(function (r) { return (r === 's' ? '<i class="hc-ln"></i>' : '') + '<span class="hc-o' + (r === 's' ? ' r' : '') + '">' + (r === 'b' ? (OP === '+' ? '+' : '\u2212') : '') + '</span>' + E.map(function (e) { return cell(r, e); }).join(''); }).join('') + '</div>';
      cut(); H.stage.querySelectorAll('.hc-i').forEach(function (n) { n.oninput = function () { n.value = n.value.replace(/\D/g, ''); if (n.value) S.v[n.dataset.c] = n.value; else delete S.v[n.dataset.c]; undone(box, S); H.msg(''); cut(); }; });
    }
    function cut() { if (OP === '-') E.forEach(function (e) { var n = H.stage.querySelector('[data-d="a' + e + '"],[data-c="a' + e + '"]'); n.classList.toggle('cut', !!S.v['m' + e] && S.v['m' + e] !== D.a[e]); }); }
    function bad(c, m) { var n = H.stage.querySelector('[data-c="' + c + '"]'); if (n) { n.classList.add('no'); setTimeout(function () { n.classList.remove('no'); }, 2600); } H.msg(m, 'no'); }
    H.check.onclick = function () {
      var v = S.v, e, col, r, q; H.stage.querySelectorAll('.no').forEach(function (n) { n.classList.remove('no'); }); if (!Object.keys(v).length) { H.msg('Nothing is written yet. Start in the ones column.', 'no'); return; }
      for (q = 0; q < 2; q++) { r = 'ab'[q]; if (LINE.indexOf(r) > -1) for (e = 0; e < 4; e++) if ((v[r + e] || '') !== D[r][e]) { bad(r + e, 'Look at how you wrote <b>' + fmt(r === 'a' ? A : B) + '</b>. Line up the ones under the ones. Which digit goes in the ' + PL[e].toLowerCase() + ' column?'); return; } }
      for (e = 0; e < 4; e++) {
        col = PL[e].toLowerCase(); var m = v['m' + e] || '';
        for (q = 0; q < 2; q++) { r = 'ab'[q]; if (BL.indexOf(r + e) > -1 && v[r + e] !== D[r][e]) { bad(r + e, 'Look at the <b>' + col + '</b> column. ' + (M[e] ? 'Remember the new ' + ONEOF[e] + ' from the column before. ' : '') + 'The digits have to add up to a number that ends in ' + D.s[e] + '.'); return; } }
        if (m && m !== M[e] && !(m === '0' && !M[e]) && !(OP === '-' && !M[e] && m === D.a[e])) { bad('m' + e, OP === '+' ? 'Look at the small number above the <b>' + col + '</b>. Did the column before it make 10 or more?' : !M[e] ? 'Look above the <b>' + col + '</b>. Did you need to change that number?' : 'Look at the new number above the <b>' + col + '</b>. ' + (TOP[e] === 9 && D.a[e] === '0' ? 'The 0 got 10, and then gave 1 away. How many are left?' : TOP[e] > 9 ? 'It got 10 more. Did it give 1 away, too?' : 'It gave 1 away.')); return; }
        if (MK && M[e] && !m) { bad('m' + e, OP === '+' ? 'The column before the <b>' + col + '</b> made 10 or more. Write a small 1 above the ' + col + ' for the new ' + ONEOF[e] + '.' : (TOP[e] > 9 ? 'There are not enough <b>' + col + '</b>. Trade, and write the new amount in the small box above the ' + col + '.' : 'The <b>' + col + '</b> column gave 1 away. Write the new amount in the small box above it.')); return; }
        if (!GIV && (v['s' + e] || '') !== D.s[e] && !((v['s' + e] || '') === '0' && !D.s[e])) {
          var x = OP === '+' ? (D.a[e] || '0') + ' + ' + (D.b[e] || '0') + (M[e] ? ' and 1 new ' + ONEOF[e] : '') : (TOP[e] !== +D.a[e] ? 'Now there are ' : 'There are ') + TOP[e] + ' ' + col + ' at the top. Take away ' + (D.b[e] || '0');
          bad('s' + e, 'Look at the <b>' + col + '</b> column. ' + (OP === '-' && TOP[e] !== +D.a[e] && !m ? (TOP[e] > 9 ? 'There are not enough ' + col + '. Trade, and write the new amounts in the small boxes.' : 'This column gave 1 away. Write the new amount in the small box.') : x + '.' + (OP === '+' && +D.a[e] + +D.b[e] + (M[e] ? 1 : 0) > 9 ? ' If that makes 10 or more, write only the ' + col + ' digit here.' : ''))); return; }
      }
      H.msg('\u2713 ' + (box.dataset.ok || 'Your work is right.'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.v = {}; undone(box, S); H.msg(''); draw(); };
    draw(); if (S.ok) H.msg('\u2713 ' + (box.dataset.ok || 'Your work is right.'), 'ok');
  };

  /* ═══ hands-jump: an open number line. Lay jump strips end to end, forward or back; each one starts where the last one landed ═══
     data-a, data-b, data-tick (small marks), data-lab (which numbers show), data-from, data-strips [30,8,-2], data-goal (known landing) or data-total,
     data-must [70] (landings to stop at), data-max (most jumps), data-why (hint when the jumps make the wrong amount) */
  HANDS['hands-jump'] = function (box) {
    var A = +box.dataset.a, B = +box.dataset.b, TK = +box.dataset.tick, LAB = box.dataset.lab.split(',').map(Number), FROM = +box.dataset.from, STR = JSON.parse(box.dataset.strips), GOAL = box.dataset.goal ? +box.dataset.goal : null;
    var TOT = GOAL != null ? GOAL - FROM : +box.dataset.total, MUST = JSON.parse(box.dataset.must || '[]'), MAX = +box.dataset.max || 9;
    var S = state(box.dataset.name || 'jump', { st: [] }), H = shell(box), svg = null, X0, X1, W, GRN = '#138A8A', RED = '#B4532A';
    H.check.textContent = 'Check my jumps'; H.reset.textContent = 'Clear my line';
    function X(v) { return X0 + (v - A) / (B - A) * (X1 - X0); }
    function sg(v) { return (v < 0 ? '\u2212' : '+') + fmt(Math.abs(v)); }
    function wd(v) { return Math.max(9, Math.abs(v) / (B - A) * (X1 - X0)); }
    function sum(k) { return S.st.slice(0, k == null ? S.st.length : k).reduce(function (a, b) { return a + b; }, FROM); }
    function strip(g, v, x, y, up) { var w = wd(v), t = sg(v), tw = t.length * 9 + 4, c = v < 0 ? RED : GRN, m = 7; if (w > 16) NS('path', { d: v > 0 ? 'M' + x + ',' + y + 'h' + (w - m) + 'l' + m + ',14l' + (-m) + ',14h' + (m - w) + 'z' : 'M' + (x + w) + ',' + y + 'h' + (m - w) + 'l' + (-m) + ',14l' + m + ',14h' + (w - m) + 'z', fill: c, stroke: '#fff', 'stroke-width': 1.5 }, g); else NS('rect', { x: x, y: y, width: w, height: 28, rx: 3, fill: c, stroke: '#fff', 'stroke-width': 1 }, g);
      if (w >= tw + 6) NS('text', { x: x + w / 2, y: y + 19, 'text-anchor': 'middle', 'font-size': 14, fill: '#fff', text: t }, g); else NS('text', { x: x + w / 2, y: y - 5 - (up || 0), 'text-anchor': 'middle', 'font-size': 14, fill: c, text: t }, g); NS('rect', { x: x + w / 2 - Math.max(w, 34) / 2, y: y - 16, width: Math.max(w, 34), height: 46, fill: 'transparent' }, g); }
    var T = table(function () { return svg; }, function (id, z) {
      var f = id.split('-');
      if (f[0] === 's' && z === 'track') { var v = STR[+f[1]], e = sum() + v; if (S.st.length >= 8) { H.msg('That is a lot of jumps. Put some back and try bigger ones.', 'no'); draw(); return; } if (e > B || e < A) { H.msg('That jump would go past the end of the line.', 'no'); draw(); return; } S.st.push(v); }
      else if (f[0] === 't' && z !== 'track') S.st.splice(+f[1], 1); else { draw(); return; }
      undone(box, S); H.msg(''); draw();
    }, function (t) { H.msg(t); });
    function draw() {
      var narrow = (box.clientWidth || 700) < 560, i, v, x = 18, rows = 0, pos = []; W = narrow ? 360 : 720; X0 = narrow ? 24 : 40; X1 = W - X0;
      STR.forEach(function (s) { var w = Math.max(wd(s), 34); if (x + w > W - 14 && x > 18) { x = 18; rows++; } pos.push([x + (w - wd(s)) / 2, rows]); x += w + 16; });
      var lev = [], l = 0, at = FROM, last = 0; S.st.forEach(function (s) { var d = s < 0 ? -1 : 1; if (last && d !== last) l++; last = d; lev.push(l); });
      var LY = 88 + l * 48, by = LY + 46, bh = 34 + (rows + 1) * 52, HH = by + bh + 4;
      H.stage.innerHTML = ''; T.clear(); svg = NS('svg', { viewBox: '0 0 ' + W + ' ' + HH, role: 'group', 'aria-label': 'Number line from ' + fmt(A) + ' to ' + fmt(B) + '. You start at ' + fmt(FROM) + (GOAL != null ? ' and want to land on ' + fmt(GOAL) : '') }, H.stage);
      var bg = NS('g', {}, svg); NS('rect', { class: 'zbg', x: 4, y: by, width: W - 8, height: bh, rx: 12, fill: '#F6F7FB', stroke: '#C9CFDB', 'stroke-width': 2, 'stroke-dasharray': '7 5' }, bg); NS('text', { x: 16, y: by + 17, 'font-size': 12, fill: '#5B6478', text: 'JUMP STRIPS' }, bg);
      T.zone(bg, { x: 4, y: by, w: W - 8, h: bh }, 'box', 'The box. Put a strip back');
      var z = NS('g', {}, svg), zr = { x: 4, y: 2, w: W - 8, h: LY + 40 }; NS('rect', { class: 'zbg', x: 4, y: 2, width: zr.w, height: zr.h, rx: 12, fill: '#fff', stroke: '#D9DEEA', 'stroke-width': 2 }, z);
      NS('line', { x1: X0 - 14, x2: X1 + 14, y1: LY, y2: LY, stroke: NAVY, 'stroke-width': 3 }, z);
      for (v = A; v <= B + 1e-6; v += TK) { var big = LAB.indexOf(Math.round(v)) > -1; NS('line', { x1: X(v), x2: X(v), y1: LY - (big ? 11 : 5), y2: LY + (big ? 11 : 5), stroke: NAVY, 'stroke-width': big ? 2.5 : 1.2 }, z); }
      LAB.forEach(function (v) { if (Math.abs(X(v) - X(FROM)) < (fmt(v).length + fmt(FROM).length) * 4.6 + 8) return; NS('text', { x: X(v), y: LY + 28, 'text-anchor': 'middle', 'font-size': narrow ? 13 : 15, fill: '#5B6478', text: fmt(v) }, z); });
      if (GOAL != null) { NS('line', { x1: X(GOAL), x2: X(GOAL), y1: LY + 2, y2: LY - 58, stroke: '#1E7A4C', 'stroke-width': 3 }, z); var gw = fmt(GOAL).length * 10 + 14, gx = Math.min(W - gw - 8, X(GOAL)); NS('rect', { x: gx, y: LY - 76, width: gw, height: 24, rx: 4, fill: '#1E7A4C' }, z); NS('text', { x: gx + gw / 2, y: LY - 59, 'text-anchor': 'middle', 'font-size': 15, fill: '#fff', text: fmt(GOAL) }, z); }
      T.zone(z, zr, 'track', 'The number line');
      var pc = -99, pu = 0; S.st.forEach(function (s, i) { var y = LY - 40 - lev[i] * 48, n = at + s, g = NS('g', {}, svg), lx = s > 0 ? X(at) : X(at) - wd(s); NS('line', { x1: X(n), x2: X(n), y1: y + 14, y2: LY, stroke: '#6B46C1', 'stroke-width': 1.5, 'stroke-dasharray': '3 3' }, z); var c0 = lx + wd(s) / 2, out = wd(s) < sg(s).length * 9 + 10; pu = out && Math.abs(c0 - pc) < 36 && !pu ? 14 : 0; if (out) pc = c0; strip(g, s, lx, y, pu); T.piece(g, 't-' + i, gh(s), 'The ' + sg(s) + ' jump on the line'); at = n; NS('circle', { cx: X(n), cy: LY, r: 6, fill: '#6B46C1', stroke: '#fff', 'stroke-width': 2, 'pointer-events': 'none' }, svg); });
      NS('circle', { cx: X(FROM), cy: LY, r: 8, fill: NAVY, stroke: '#fff', 'stroke-width': 2 }, z); var fw = fmt(FROM).length * 10 + 14; NS('rect', { x: X(FROM) - fw / 2, y: LY + 13, width: fw, height: 24, rx: 5, fill: NAVY }, z); NS('text', { x: X(FROM), y: LY + 30, 'text-anchor': 'middle', 'font-size': 15, fill: '#fff', text: fmt(FROM) }, z);
      STR.forEach(function (s, i) { var g = NS('g', {}, svg); strip(g, s, pos[i][0], by + 40 + pos[i][1] * 52); T.piece(g, 's-' + i, gh(s), 'A ' + sg(s) + ' jump. It is in the box'); });
    }
    function gh(v) { return function (g) { strip(g, v, -wd(v) / 2, -14); }; }
    T.redraw = draw;
    H.check.onclick = function () {
      if (!S.st.length) { H.msg('Start at ' + fmt(FROM) + '. Drag a jump strip onto the line.', 'no'); return; }
      var e = sum(), land = S.st.map(function (_, i) { return sum(i + 1); }), i;
      if (e !== FROM + TOT) { H.msg(GOAL != null ? 'You landed ' + (e < GOAL ? 'before' : 'past') + ' ' + fmt(GOAL) + '. ' + (e < GOAL ? 'How much farther do you need to go?' : 'Put a jump back and try a smaller one.') : (box.dataset.why || 'Your jumps should make ' + sg(TOT) + ' in all.') + ' Right now your jumps make ' + (e === FROM ? '0' : sg(e - FROM)) + '.', 'no'); return; }
      for (i = 0; i < MUST.length; i++) if (land.indexOf(MUST[i]) < 0) { H.msg(box.dataset.mustwhy || 'You got to the right place. Now make a stop at the friendly number <b>' + fmt(MUST[i]) + '</b> on the way.', 'no'); return; }
      if (S.st.length > MAX) { H.msg('You got to the right place in ' + S.st.length + ' jumps. Can you do it in ' + MAX + '?', 'no'); return; }
      H.msg('✓ ' + (box.dataset.ok || 'Your jumps are right. Where did you land each time?'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.st = []; undone(box, S); H.msg(''); draw(); };
    onWidth(box, draw); draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'Your jumps are right.'), 'ok');
  };

  /* ═══ hands-bar: build a bar model from paper strips cut to size ═══
     data-rows ["Whole","Parts"], data-strips [[590,"?",1],[240,"240",2],…] (length, words, color; color 0 = the dashed "how many more" piece),
     data-want [[0],[1,2]] (which strips belong in which row), data-hint ["…"] (one for each row) */
  HANDS['hands-bar'] = function (box) {
    var R = JSON.parse(box.dataset.rows), P = JSON.parse(box.dataset.strips), WANT = JSON.parse(box.dataset.want), HN = JSON.parse(box.dataset.hint || '[]'), FILL = ['#FFFFFF', '#DCCFF7', '#CDEBDB', '#FFE9A8'];
    var S = state(box.dataset.name || 'bar', { r: R.map(function () { return []; }) }), H = shell(box), svg = null, K, W;
    H.check.textContent = 'Check my bar model'; H.reset.textContent = 'Put the strips back';
    var LONG = Math.max.apply(null, WANT.map(function (r) { return r.reduce(function (t, i) { return t + P[i][0]; }, 0); }).concat(P.map(function (p) { return p[0]; })));
    function nar() { return (box.clientWidth || 700) < 560; }
    function wd(i) { return Math.max(P[i][1].length * (nar() ? 6.6 : 9) + (nar() ? 5 : 12), P[i][0] * K); }
    function strip(g, i, x, y) { var w = wd(i), c = P[i][2]; NS('rect', { x: x, y: y, width: w, height: 46, fill: FILL[c], stroke: c ? NAVY : '#6B46C1', 'stroke-width': 2.5, 'stroke-dasharray': c ? 'none' : '6 4' }, g); NS('text', { x: x + w / 2, y: y + 29, 'text-anchor': 'middle', 'font-size': nar() && P[i][1].length > 5 ? 13 : 17, fill: c ? NAVY : '#4C2F93', text: P[i][1] }, g); }
    function last(i) { return !P[i][2] ? 2 : /more|fewer/.test(P[i][1]) ? 1 : 0; }
    function tidy(l) { return l.slice().sort(function (a, b) { return last(a) - last(b); }); }
    var T = table(function () { return svg; }, function (id, z) {
      var f = id.split('-'), i;
      if (f[0] === 's') { if (z == null || z === 'box') { draw(); return; } i = +f[1]; }
      else { if (f[1] === String(z)) { draw(); return; } i = S.r[+f[1]].splice(+f[2], 1)[0]; }
      if (z != null && z !== 'box') S.r[+z] = tidy(S.r[+z].concat(i));
      undone(box, S); H.msg(''); draw();
    }, function (t) { H.msg(t); });
    function draw() {
      var narrow = (box.clientWidth || 700) < 560, NW = narrow ? 0 : 118, RH = narrow ? 86 : 66, y = 4, x = 16, k = 0, pos = {}, used = [].concat.apply([], S.r); W = narrow ? 350 : 720; K = (W - NW - (narrow ? 34 : 48)) / LONG;
      P.forEach(function (_, i) { if (used.indexOf(i) > -1) return; var w = wd(i); if (x + w > W - 12 && x > 16) { x = 16; k++; } pos[i] = [x, k]; x += w + 14; });
      var by = 8 + R.length * (RH + 8), bh = 32 + (k + 1) * 56, HH = by + bh + 4;
      H.stage.innerHTML = ''; T.clear(); svg = NS('svg', { viewBox: '0 0 ' + W + ' ' + HH, role: 'group', 'aria-label': 'A bar model to build. Rows: ' + R.join(', ') }, H.stage);
      var bg = NS('g', {}, svg); NS('rect', { class: 'zbg', x: 4, y: by, width: W - 8, height: bh, rx: 12, fill: '#F6F7FB', stroke: '#C9CFDB', 'stroke-width': 2, 'stroke-dasharray': '7 5' }, bg); NS('text', { x: 16, y: by + 18, 'font-size': 12, fill: '#5B6478', text: 'PAPER STRIPS' }, bg);
      T.zone(bg, { x: 4, y: by, w: W - 8, h: bh }, 'box', 'The box. Put a strip back');
      R.forEach(function (t, r) { var g = NS('g', {}, svg), yy = y + r * (RH + 8); NS('rect', { class: 'zbg', x: 4, y: yy, width: W - 8, height: RH, rx: 10, fill: '#fff', stroke: '#D9DEEA', 'stroke-width': 2 }, g); if (narrow) NS('text', { x: 14, y: yy + 19, 'font-size': 14, fill: NAVY, text: t }, g); else NS('text', { x: NW, y: yy + RH / 2 + 6, 'text-anchor': 'end', 'font-size': t.length > 11 ? 13 : 16, fill: NAVY, text: t }, g); T.zone(g, { x: 4, y: yy, w: W - 8, h: RH }, String(r), 'The ' + t + ' row'); });
      S.r.forEach(function (l, r) { var xx = NW + 14, yy = y + r * (RH + 8) + (narrow ? 30 : 10); l.forEach(function (i, j) { var g = NS('g', {}, svg); strip(g, i, xx, yy); xx += wd(i); T.piece(g, 'm-' + r + '-' + j, gh(i), 'The ' + P[i][1] + ' strip. It is in the ' + R[r] + ' row'); }); });
      Object.keys(pos).forEach(function (i) { var g = NS('g', {}, svg); strip(g, +i, pos[i][0], by + 28 + pos[i][1] * 56); T.piece(g, 's-' + i, gh(+i), 'A ' + P[i][1] + ' strip. It is in the box'); });
    }
    function gh(i) { return function (g) { strip(g, i, -wd(i) / 2, -23); }; }
    T.redraw = draw;
    H.check.onclick = function () {
      if (!S.r.some(function (l) { return l.length; })) { H.msg('Your bar model is empty. Drag a strip into a row.', 'no'); return; }
      function key(l) { return l.map(function (i) { return P[i][0] + P[i][1]; }).sort().join('|'); }
      for (var r = 0; r < R.length; r++) if (key(S.r[r]) !== key(WANT[r])) { H.msg('Look at the <b>' + esc(R[r]) + '</b> row. ' + (HN[r] || 'Read the story again. Which strips belong here?'), 'no'); return; }
      H.msg('✓ ' + (box.dataset.ok || 'Your bar model matches the story.'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.r = R.map(function () { return []; }); undone(box, S); H.msg(''); draw(); };
    onWidth(box, draw); draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'Your bar model matches the story.'), 'ok');
  };
  /* ═══ hands-slots: rows of text with empty spaces; lay a card in each space ═══ */
  HANDS['hands-slots'] = function (box) {
    var R = JSON.parse(box.dataset.rows || '[]'), C = JSON.parse(box.dataset.cards), G = JSON.parse(box.dataset.answer), HN = JSON.parse(box.dataset.hint || '[]');
    var S = state(box.dataset.name || 'slots', { at: {} }), H = shell(box), sel = null, n = 0;
    H.check.textContent = 'Check my cards'; H.reset.textContent = 'Put the cards back';
    H.stage.innerHTML = (box.dataset.tpl ? box.dataset.tpl.replace(/\{_\}/g, function () { return '<div class="hd-slot" data-s="' + (n++) + '"></div>'; }) : '') + R.map(function (r) { return '<div class="hd-srow">' + r.map(function (t) { return t === '_' ? '<div class="hd-slot" data-s="' + (n++) + '"></div>' : '<span' + (t === ',' ? ' style="margin-left:-8px"' : '') + '>' + t + '</span>'; }).join('') + '</div>'; }).join('') + '<div class="hd-table"><p class="hd-lab">Cards</p><div class="in"></div></div>';
    var SL = $$('.hd-slot', box), tbl = $('.hd-table', box), tin = $('.in', tbl);
    function word(t) { return t === '<' ? 'is less than' : t === '>' ? 'is greater than' : t === '=' ? 'is equal to' : t; }
    function put(i, s) { Object.keys(S.at).forEach(function (k) { if (S.at[k] === i) delete S.at[k]; }); if (s != null) S.at[s] = i; sel = null; undone(box, S); H.msg(''); draw(); }
    function mk(i) { var d = document.createElement('div'); d.className = 'hd-word num' + (sel === i ? ' sel' : ''); d.textContent = C[i]; d.dataset.i = i; d.setAttribute('role', 'button'); d.tabIndex = 0; d.setAttribute('aria-label', 'Card: ' + word(C[i])); carry(d, function (x, y) { var t = SL.filter(function (q) { return over(q, x, y); })[0]; put(i, t ? +t.dataset.s : null); }, function () { var k = Object.keys(S.at).filter(function (q) { return S.at[q] === i; })[0]; if (sel != null && sel !== i && k != null) { put(sel, +k); return; } sel = sel === i ? null : i; H.msg(sel == null ? '' : 'You picked up the ' + esc(C[i]) + ' card. Now tap an empty space.'); draw(); var f = $('[data-i="' + i + '"]', box); if (f) f.focus({ preventScroll: true }); }); return d; }
    function draw() { tin.innerHTML = ''; SL.forEach(function (q, s) { q.innerHTML = ''; q.classList.toggle('wait', sel != null); if (S.at[s] != null) q.appendChild(mk(S.at[s])); }); C.forEach(function (c, i) { if (!Object.keys(S.at).some(function (k) { return S.at[k] === i; })) tin.appendChild(mk(i)); }); tbl.classList.toggle('wait', sel != null); }
    SL.forEach(function (q, s) { placeable(q, 'Empty space ' + (s + 1), function () { if (sel != null) put(sel, s); }); });
    placeable(tbl, 'The table of cards', function () { if (sel != null) put(sel, null); });
    H.check.onclick = function () {
      for (var i = 0; i < G.length; i++) { if (S.at[i] == null) { H.msg('There is still an empty space. Lay a card in it.', 'no'); return; } }
      for (i = 0; i < G.length; i++) if (String(G[i]).split('|').indexOf(C[S.at[i]]) < 0) { H.msg(HN[i] || 'Look at space ' + (i + 1) + ' again.', 'no'); return; }
      H.msg('✓ ' + (box.dataset.ok || 'Every card is in the right place.'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.at = {}; sel = null; undone(box, S); H.msg(''); draw(); };
    draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'Every card is in the right place.'), 'ok');
  };

  /* ═══ hands-sort: number cards into trays ═══ */
  HANDS['hands-sort'] = function (box) {
    var TR = JSON.parse(box.dataset.trays), C = JSON.parse(box.dataset.cards), G = JSON.parse(box.dataset.answer), HN = JSON.parse(box.dataset.hint || '[]');
    var S = state(box.dataset.name || 'sort', { at: {} }), H = shell(box), sel = null;
    H.check.textContent = 'Check my trays'; H.reset.textContent = 'Take all the cards out';
    var long = C.some(function (t) { return t.length > 20; });
    H.stage.innerHTML = '<div class="hd-trays' + (long ? ' long' : '') + '">' + TR.map(function (t, i) { return '<div class="hd-tray" data-t="' + i + '"><b>' + t + '</b><div class="in"></div></div>'; }).join('') + '</div><div class="hd-table"><p class="hd-lab">Cards</p><div class="in"></div></div>';
    var TT = $$('.hd-tray', box), tbl = $('.hd-table', box), tin = $('.in', tbl);
    function put(i, t) { if (t == null) delete S.at[i]; else S.at[i] = t; sel = null; undone(box, S); H.msg(''); draw(); }
    function mk(i) { var d = document.createElement('div'); d.className = 'hd-word num' + (sel === i ? ' sel' : ''); d.textContent = C[i]; d.dataset.i = i; d.setAttribute('role', 'button'); d.tabIndex = 0; d.setAttribute('aria-label', 'Number card: ' + C[i]); carry(d, function (x, y) { var t = TT.filter(function (q) { return over(q, x, y); })[0]; put(i, t ? +t.dataset.t : null); }, function () { if (sel != null && sel !== i && S.at[i] != null) { put(sel, S.at[i]); return; } sel = sel === i ? null : i; H.msg(sel == null ? '' : 'You picked up ' + C[i] + '. Now tap a tray.'); draw(); var f = $('[data-i="' + i + '"]', box); if (f) f.focus({ preventScroll: true }); }); return d; }
    function draw() { tin.innerHTML = ''; TT.forEach(function (t) { $('.in', t).innerHTML = ''; t.classList.toggle('wait', sel != null); }); C.forEach(function (c, i) { (S.at[i] != null ? $('.in', TT[S.at[i]]) : tin).appendChild(mk(i)); }); tbl.classList.toggle('wait', sel != null); }
    TT.forEach(function (t, i) { placeable(t, 'Tray: ' + TR[i], function () { if (sel != null) put(sel, i); }); });
    placeable(tbl, 'The table of number cards', function () { if (sel != null) put(sel, null); });
    H.check.onclick = function () {
      for (var i = 0; i < C.length; i++) if (S.at[i] == null) { H.msg('Some cards are still on the table. Put each one in a tray.', 'no'); return; }
      for (i = 0; i < C.length; i++) if (S.at[i] !== G[i]) { H.msg((C[i].length > 14 ? 'Look at this card again: <b>"' + C[i] + '"</b> ' : 'Look at <b>' + C[i] + '</b> again. ') + (HN[i] || ''), 'no'); return; }
      H.msg('✓ ' + (box.dataset.ok || 'Every card is in the right tray.'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.at = {}; sel = null; undone(box, S); H.msg(''); draw(); };
    draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'Every card is in the right tray.'), 'ok');
  };

  /* ═══ hands-nl: a paper number line. Pin number cards on it (a pin stays exactly where it is put), or lay strips end to end above it ═══
     data-lab: ends | all | none | "4000,4500,5000" (which marks have numbers). data-dots [[value,"A"],…]: points already drawn.
     data-pins [[value,"text"],…]. data-strips [100,200,500] with data-step (the size that fits), data-from (where the first strip starts), data-n (how many). */
  HANDS['hands-nl'] = function (box) {
    var A = +box.dataset.a, B = +box.dataset.b, K = +box.dataset.parts, SP = (B - A) / K, LAB = box.dataset.lab || 'ends', DOTS = JSON.parse(box.dataset.dots || '[]');
    var PINS = JSON.parse(box.dataset.pins || '[]'), STR = JSON.parse(box.dataset.strips || '[]'), STEP = +box.dataset.step || SP, FROM = box.dataset.from ? +box.dataset.from : A, NN = +box.dataset.n || Math.round((B - FROM) / STEP), PLUS = box.dataset.from ? '+' : '';
    var S = state(box.dataset.name || 'nl', { at: {}, st: [] }), H = shell(box), svg = null, X0, X1, LY, W;
    H.check.textContent = STR.length ? 'Check my strips' : 'Check my line'; H.reset.textContent = 'Clear my line';
    function X(v) { return X0 + (v - A) / (B - A) * (X1 - X0); }
    function V(x) { return Math.max(A, Math.min(B, A + (x - X0) / (X1 - X0) * (B - A))); }
    function cardW(t) { return Math.max(44, String(t).length * 10.5 + 16); }
    function card(g, t, x, y) { var w = cardW(t); NS('rect', { x: x - w / 2, y: y, width: w, height: 28, rx: 6, fill: '#fff', stroke: '#6B46C1', 'stroke-width': 2.5 }, g); NS('text', { x: x, y: y + 20, 'text-anchor': 'middle', 'font-size': 16, fill: NAVY, text: t }, g); }
    var SC = { 1000: PV[3], 100: PV[2], 10: PV[1], 1: PV[0] };
    function strip(g, v, x, y) { var w = v / (B - A) * (X1 - X0), c = SC[v] || '#138A8A', t = PLUS + fmt(v); NS('rect', { x: x + .5, y: y, width: Math.max(4, w - 1), height: 30, rx: 4, fill: c, stroke: '#fff', 'stroke-width': 1.5 }, g); if (w > 20) NS('text', { x: x + w / 2, y: y + 20, 'text-anchor': 'middle', 'font-size': Math.min(15, w / (t.length * .62)), fill: c === PV[0] ? NAVY : '#fff', text: t }, g); }
    var T = table(function () { return svg; }, function (id, z, p) {
      var f = id.split('-'), i;
      if (STR.length) {
        if (f[0] === 's' && z === 'track') { var v = STR[+f[1]], end = FROM + S.st.reduce(function (a, b) { return a + b; }, 0); if (end + v > B + 1e-6) { H.msg('That strip would run past the end of the line.', 'no'); draw(); return; } S.st.push(v); }
        else if (f[0] === 't' && z !== 'track') S.st.splice(+f[1], 1); else { draw(); return; }
      } else {
        i = +f[1]; if (z === 'line') { var x = p ? p.x : (X0 + X1) / 2, v2 = V(x), k = Math.round((v2 - A) / SP), t = A + k * SP; if (Math.abs(X(t) - x) < 7) v2 = t; S.at[i] = v2; } else if (f[0] === 'q') delete S.at[i]; else { draw(); return; }
      }
      undone(box, S); H.msg(''); draw();
    }, function (t) { H.msg(t); });
    function draw() {
      var narrow = (box.clientWidth || 700) < 560; W = narrow ? 360 : 720; X0 = narrow ? 30 : 44; X1 = W - X0; LY = STR.length ? 78 : 60 + 36 * Math.min(2, Math.max(0, PINS.length - 1));
      var i, bh = 62, rows = 1, xs = [], x = 16, pos = [];
      if (STR.length) { STR.forEach(function (v, i) { var w = v / (B - A) * (X1 - X0); if (x + w > W - 14 && x > 16) { x = 16; rows++; } pos.push([x, rows - 1]); x += w + 18; }); } else PINS.forEach(function (q, i) { var w = cardW(q[1]); if (x + w > W - 14 && x > 16) { x = 16; rows++; } pos.push([x + w / 2, rows - 1]); x += w + 12; });
      bh = 28 + rows * 38; var by = LY + 48, HH = by + bh + 4;
      H.stage.innerHTML = ''; T.clear(); svg = NS('svg', { viewBox: '0 0 ' + W + ' ' + HH, role: 'group', 'aria-label': 'Number line from ' + fmt(A) + ' to ' + fmt(B) + ' with ' + K + ' equal spaces' }, H.stage);
      var bg = NS('g', {}, svg); NS('rect', { class: 'zbg', x: 4, y: by, width: W - 8, height: bh, rx: 12, fill: '#F6F7FB', stroke: '#C9CFDB', 'stroke-width': 2, 'stroke-dasharray': '7 5' }, bg); NS('text', { x: 16, y: by + 17, 'font-size': 12, fill: '#5B6478', text: STR.length ? 'STRIPS' : 'NUMBER CARDS' }, bg); T.zone(bg, { x: 4, y: by, w: W - 8, h: bh }, 'box', 'The box. Put a piece back');
      var z = NS('g', {}, svg), zr = { x: 4, y: 2, w: W - 8, h: LY + 42 }; NS('rect', { class: 'zbg', x: zr.x, y: zr.y, width: zr.w, height: zr.h, rx: 12, fill: '#fff', stroke: '#D9DEEA', 'stroke-width': 2 }, z);
      NS('line', { x1: X0 - 14, x2: X1 + 14, y1: LY, y2: LY, stroke: NAVY, 'stroke-width': 3 }, z); NS('path', { d: 'M' + (X1 + 22) + ',' + LY + ' l-11,-6 v12 z M' + (X0 - 22) + ',' + LY + ' l11,-6 v12 z', fill: NAVY }, z);
      var show = LAB.indexOf(',') > -1 ? LAB.split(',').map(Number) : null;
      for (i = 0; i <= K; i++) { var v = A + i * SP, e = i === 0 || i === K, l = LAB === 'all' || (show ? show.indexOf(Math.round(v)) > -1 : LAB === 'ends' && e); NS('line', { x1: X(v), x2: X(v), y1: LY - (e ? 13 : 9), y2: LY + (e ? 13 : 9), stroke: NAVY, 'stroke-width': e ? 3 : 2 }, z); if (l) NS('text', { x: X(v), y: LY + 32, 'text-anchor': 'middle', 'font-size': LAB === 'all' && narrow && K > 5 ? 9 : LAB === 'all' && K > 5 ? 14 : 16, fill: NAVY, text: fmt(Math.round(v)) }, z); }
      DOTS.forEach(function (d) { NS('circle', { cx: X(d[0]), cy: LY, r: 9, fill: '#6B46C1', stroke: '#fff', 'stroke-width': 2.5 }, z); if (d[1]) NS('text', { x: X(d[0]), y: LY - 17, 'text-anchor': 'middle', 'font-size': 18, fill: '#4C2F93', text: d[1] }, z); });
      T.zone(z, zr, STR.length ? 'track' : 'line', 'The number line from ' + fmt(A) + ' to ' + fmt(B));
      if (STR.length) {
        var at = FROM; S.st.forEach(function (v, i) { var g = NS('g', {}, svg); strip(g, v, X(at), LY - 46); at += v; T.piece(g, 't-' + i, sg(v), 'A ' + fmt(v) + ' strip on the line'); });
        STR.forEach(function (v, i) { var g = NS('g', {}, svg); strip(g, v, pos[i][0], by + 25 + pos[i][1] * 38); T.piece(g, 's-' + i, sg(v), 'A ' + fmt(v) + ' strip. It is in the box'); });
      } else {
        var lv = [], o = Object.keys(S.at).map(Number).sort(function (a, b) { return S.at[a] - S.at[b]; });
        o.forEach(function (i) { var px = X(S.at[i]), w = cardW(PINS[i][1]), cx = Math.max(w / 2 + 6, Math.min(W - w / 2 - 6, px)), L = 0; while (lv[L] != null && cx - w / 2 < lv[L] + 6 && L < 2) L++; lv[L] = cx + w / 2; var y = LY - 48 - L * 36, g = NS('g', {}, svg); NS('line', { x1: px, x2: px, y1: y + 28, y2: LY, stroke: '#6B46C1', 'stroke-width': 2.5 }, g); NS('circle', { cx: px, cy: LY, r: 7, fill: '#6B46C1', stroke: '#fff', 'stroke-width': 2 }, g); card(g, PINS[i][1], cx, y);
          T.piece(g, 'q-' + i, pg(i), 'The ' + PINS[i][1] + ' card on the line. Use the left and right arrow keys to move it');
          g.addEventListener('keydown', function (e) { var d = e.key === 'ArrowLeft' ? -1 : e.key === 'ArrowRight' ? 1 : 0; if (!d) return; e.preventDefault(); S.at[i] = Math.max(A, Math.min(B, Math.round((S.at[i] + d * SP / 10) * 1000) / 1000)); undone(box, S); H.msg(''); draw(); var f = $('[data-p="q-' + i + '"]', svg); if (f) f.focus({ preventScroll: true }); }); });
        PINS.forEach(function (q, i) { if (S.at[i] != null) return; var g = NS('g', {}, svg); card(g, q[1], pos[i][0], by + 26 + pos[i][1] * 38); T.piece(g, 's-' + i, pg(i), 'The ' + q[1] + ' card. It is in the box'); });
      }
    }
    function pg(i) { return function (g) { NS('line', { x1: 0, x2: 0, y1: -16, y2: 6, stroke: '#6B46C1', 'stroke-width': 2.5 }, g); NS('circle', { cx: 0, cy: 8, r: 6, fill: '#6B46C1' }, g); card(g, PINS[i][1], 0, -44); }; }
    function sg(v) { return function (g) { strip(g, v, -v / (B - A) * (X1 - X0) / 2, -15); }; }
    T.redraw = draw;
    H.check.onclick = function () {
      if (STR.length) {
        if (!S.st.length) { H.msg('Pick up a strip and lay it on the line.', 'no'); return; }
        if (S.st.some(function (v) { return v !== STEP; })) { H.msg(box.dataset.from ? 'Look at the numbers in the pattern again. How much does it grow each time?' : 'Your strips don\'t line up with the marks. One strip should fit exactly from one mark to the next.', 'no'); return; }
        if (S.st.length !== NN) { H.msg(S.st.length < NN ? (box.dataset.from ? 'You need more jumps. Read the step again.' : 'That size fits. Keep laying strips until you reach the end of the line.') : 'You laid too many strips. Read the step again.', 'no'); return; }
        H.msg('✓ ' + (box.dataset.ok || 'The strips fit from mark to mark.'), 'ok'); finish(box, S); return;
      }
      for (var i = 0; i < PINS.length; i++) if (S.at[i] == null) { H.msg('The <b>' + PINS[i][1] + '</b> card is still in the box.', 'no'); return; }
      for (i = 0; i < PINS.length; i++) { var d = S.at[i] - PINS[i][0], tol = Math.max(SP * .3, 9 / (X1 - X0) * (B - A)); if (Math.abs(d) > tol) { var lo = A + Math.floor((PINS[i][0] - A) / SP) * SP, on = Math.abs(PINS[i][0] - lo) < 1e-6; H.msg('Move the <b>' + PINS[i][1] + '</b> card to the ' + (d > 0 ? 'left' : 'right') + '. ' + (PINS[i][2] || (on ? 'Count the spaces from ' + fmt(A) + '. Each one is worth ' + fmt(SP) + '.' : 'It belongs between ' + fmt(lo) + ' and ' + fmt(lo + SP) + '.')), 'no'); return; } }
      H.msg('✓ ' + (box.dataset.ok || 'Every card is where it belongs.'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.at = {}; S.st = []; undone(box, S); H.msg(''); draw(); };
    onWidth(box, draw); draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'Your line is ready.'), 'ok');
  };

  /* ═══ counters: the library's red and yellow counters ═══ */
  var CTR = { 1: '#E0483E', 2: '#F2B705' };
  function ctr(p, x, y, r, c) { NS('circle', { cx: x, cy: y, r: r, fill: CTR[c || 1], stroke: shade(CTR[c || 1], .25), 'stroke-width': 1.5 }, p); NS('circle', { cx: x, cy: y, r: r * .66, fill: 'none', stroke: '#fff', 'stroke-opacity': .45, 'stroke-width': 1.5 }, p); }
  function plur(w, k) { return k === 1 ? w : /(s|x|ch|sh)$/.test(w) ? w + 'es' : w + 's'; }

  /* ═══ hands-groups: put counters into groups by hand ═══
     data-do "make" (a box of counters that never runs out; put the same number in every group), "share" (deal out a pile until you can't be fair),
     "measure" (fill groups of one size until there aren't enough). data-g groups on the table, data-want how many in each,
     data-n counters in the pile, data-mix "3,5" (3 red and 5 yellow), data-start "4,4" (already in the groups), data-word what a group is called */
  HANDS['hands-groups'] = function (box) {
    var DO = box.dataset.do || 'make', G = +box.dataset.g, K = +box.dataset.want, MX = (box.dataset.mix || box.dataset.n || '0').split(',').map(Number), WD = box.dataset.word || 'group', INF = DO === 'make';
    var UP = WD.charAt(0).toUpperCase() + WD.slice(1);
    function fresh() { var st = (box.dataset.start || '').split(','), g = []; for (var i = 0; i < G; i++) { g.push([]); for (var k = 0; k < (+st[i] || 0); k++) g[i].push(1); } return g; }
    var S = state(box.dataset.name || 'groups', { g: fresh() }), H = shell(box), svg = null, W;
    H.check.textContent = 'Check my groups'; H.reset.textContent = box.dataset.start ? 'Start this over' : 'Put the counters back';
    function pile() { if (INF) return [1]; var u = [0, 0]; S.g.forEach(function (l) { l.forEach(function (c) { u[c - 1]++; }); }); var o = []; MX.forEach(function (t, i) { for (var k = u[i]; k < t; k++) o.push(i + 1); }); return o; }
    var T = table(function () { return svg; }, function (id, z) {
      var f = id.split('-'), c;
      if (f[0] === 's') { if (z == null || z === 'box') { draw(); return; } c = pile()[+f[1]]; }
      else { if (f[1] === String(z)) { draw(); return; } c = S.g[+f[1]][+f[2]]; }
      if (z != null && z !== 'box' && S.g[+z].length >= 14) { H.msg('That ' + WD + ' is full.', 'no'); draw(); return; }
      if (f[0] !== 's') S.g[+f[1]].splice(+f[2], 1);
      if (z != null && z !== 'box') S.g[+z].push(c);
      undone(box, S); H.msg(''); draw();
    }, function (t) { H.msg(t); });
    function draw() {
      var nar = (box.clientWidth || 700) < 560, R = nar ? 13 : 12, D = R * 2 + 4, P = pile(); W = nar ? 350 : 720;
      var cols = nar ? (G === 1 ? 1 : G <= 4 ? 2 : 3) : (G <= 5 ? G : G <= 8 ? 4 : 5), gap = 8, PW = Math.min((W - 8 - gap * (cols - 1)) / cols, 300), x0 = (W - cols * PW - gap * (cols - 1)) / 2;
      var pr = Math.min(5, Math.floor((PW - 10) / D)); if (K && K <= pr) pr = K === 4 ? 2 : K; else if (K === 6 && pr >= 3) pr = 3;
      var most = Math.max.apply(null, S.g.map(function (l) { return l.length; }).concat(K)), PH = Math.max(1, Math.ceil(most / pr)) * D + 34;
      var rowsG = Math.ceil(G / cols), by = 4 + rowsG * (PH + gap), per = Math.min(10, Math.floor((W - 34) / D)), bh = 30 + (INF ? 1 : Math.max(1, Math.ceil(P.length / per))) * D + 12, HH = by + bh + 4;
      H.stage.innerHTML = ''; T.clear(); svg = NS('svg', { viewBox: '0 0 ' + W + ' ' + HH, role: 'group', 'aria-label': G + ' ' + plur(WD, G) + ' and some counters' }, H.stage);
      var bg = NS('g', {}, svg); NS('rect', { class: 'zbg', x: 4, y: by, width: W - 8, height: bh, rx: 12, fill: '#F6F7FB', stroke: '#C9CFDB', 'stroke-width': 2, 'stroke-dasharray': '7 5' }, bg); NS('text', { x: 16, y: by + 18, 'font-size': 12, fill: '#5B6478', text: INF ? 'BOX OF COUNTERS' : P.length ? 'ON THE TABLE' : 'THE TABLE IS EMPTY' }, bg);
      T.zone(bg, { x: 4, y: by, w: W - 8, h: bh }, 'box', INF ? 'The box. Put a counter back' : 'The table. Put a counter back');
      S.g.forEach(function (l, i) {
        var x = x0 + (i % cols) * (PW + gap), y = 4 + Math.floor(i / cols) * (PH + gap), g = NS('g', {}, svg);
        NS('rect', { class: 'zbg', x: x, y: y, width: PW, height: PH, rx: 18, fill: '#FFFDF7', stroke: '#8A6D3B', 'stroke-width': 2.5 }, g); NS('text', { x: x + PW / 2, y: y + 17, 'text-anchor': 'middle', 'font-size': PW < 100 ? 12 : 13, fill: '#6B5426', text: UP + ' ' + (i + 1) }, g);
        T.zone(g, { x: x, y: y, w: PW, h: PH }, String(i), UP + ' ' + (i + 1));
        l.forEach(function (c, k) { var n = Math.min(pr, Math.max(l.length, K || 1)), cx = x + PW / 2 + (k % pr - (n - 1) / 2) * D, cy = y + 26 + D / 2 + Math.floor(k / pr) * D, h = NS('g', {}, svg); NS('circle', { cx: cx, cy: cy, r: D / 2, fill: 'transparent' }, h); ctr(h, cx, cy, R, c); T.piece(h, 'm-' + i + '-' + k, gh(c, R), 'A counter. It is in ' + WD + ' ' + (i + 1)); });
      });
      if (INF) { var q = NS('g', {}, svg); [2, 1, 0].forEach(function (k) { ctr(q, 34 + k * 9, by + 28 + D / 2, R, 1); }); T.piece(q, 's-0', gh(1, R), 'A counter. It is in the box'); }
      else P.forEach(function (c, k) { var h = NS('g', {}, svg); NS('circle', { cx: 28 + (k % per) * D, cy: by + 28 + D / 2 + Math.floor(k / per) * D, r: D / 2, fill: 'transparent' }, h); ctr(h, 28 + (k % per) * D, by + 28 + D / 2 + Math.floor(k / per) * D, R, c); T.piece(h, 's-' + k, gh(c, R), 'A counter. It is on the table'); });
    }
    function gh(c, R) { return function (g) { ctr(g, 0, 0, R + 1, c); }; }
    T.redraw = draw;
    H.check.onclick = function () {
      var L = S.g.map(function (l) { return l.length; }), i, left = INF ? 0 : pile().length, sum = L.reduce(function (a, b) { return a + b; }, 0);
      if (!sum && K) { H.msg('Nothing is in your ' + plur(WD, G) + ' yet. Drag a counter into one.', 'no'); return; }
      if (DO === 'make') for (i = 0; i < G; i++) if (L[i] !== K) { H.msg(!K ? UP + ' ' + (i + 1) + ' still has counters in it. Take them all out.' : !L[i] ? UP + ' ' + (i + 1) + ' is empty. Every ' + WD + ' needs the same number.' : 'Count the counters in <b>' + WD + ' ' + (i + 1) + '</b>. Read how many go in each ' + WD + '.', 'no'); return; }
      if (DO === 'share') {
        for (i = 1; i < G; i++) if (L[i] !== L[0]) { H.msg('That isn\'t fair yet. <b>' + UP + ' ' + (i + 1) + '</b> has ' + (L[i] > L[0] ? 'more' : 'fewer') + ' than ' + WD + ' 1.', 'no'); return; }
        if (left >= G) { H.msg('There are still enough counters on the table to put 1 more in every ' + WD + '.', 'no'); return; }
      }
      if (DO === 'measure') {
        for (i = 0; i < G; i++) if (L[i] && L[i] !== K) { H.msg('Count <b>' + WD + ' ' + (i + 1) + '</b>. A full ' + WD + ' has ' + K + '.' + (L[i] < K && left + L[i] < K ? ' If you don\'t have enough to fill it, leave those counters on the table.' : ''), 'no'); return; }
        if (left >= K) { H.msg('Count what is left on the table. Can you fill one more ' + WD + '?', 'no'); return; }
      }
      H.msg('✓ ' + (box.dataset.ok || (DO === 'measure' ? 'Every ' + WD + ' is full.' : 'Every ' + WD + ' has the same number.')), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.g = fresh(); undone(box, S); H.msg(''); draw(); };
    onWidth(box, draw); draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'Your groups are ready.'), 'ok');
  };

  function dots(p, x, y, n, D, R) { for (var i = 0; i < n; i++) ctr(p, x + D / 2 + i * D, y + D / 2, R, 1); }
  /* ═══ hands-array: lay strips of counters in rows to build an array ═══
     data-r rows, data-c how many in each row, data-strips [6,7,8] (kinds of strips in the box), data-start (rows already down), data-word what a row is called */
  HANDS['hands-array'] = function (box) {
    var RR = +box.dataset.r, C = +box.dataset.c, P = JSON.parse(box.dataset.strips), ST0 = +box.dataset.start || 0, BIG = Math.max.apply(null, P), MAXR = Math.max(RR, ST0) + 2;
    function fresh() { var a = []; for (var i = 0; i < ST0; i++) a.push(C); return a; }
    var S = state(box.dataset.name || 'array', { a: fresh() }), H = shell(box), svg = null, W;
    H.check.textContent = 'Check my array'; H.reset.textContent = ST0 ? 'Start this over' : 'Put the strips back';
    var T = table(function () { return svg; }, function (id, z) {
      var f = id.split('-');
      if (f[0] === 's') { if (z !== 'tray') { draw(); return; } if (S.a.length >= MAXR) { H.msg('The mat is full. Put a strip back in the box.', 'no'); draw(); return; } S.a.push(P[+f[1]]); }
      else { if (z === 'tray') { draw(); return; } S.a.splice(+f[2], 1); }
      undone(box, S); H.msg(''); draw();
    }, function (t) { H.msg(t); });
    function draw() {
      var nar = (box.clientWidth || 700) < 560, D = Math.min(nar ? 25 : 28, ((nar ? 350 : 720) - 36) / BIG), R = D / 2 - 2.5, RH = D + 6, x = 18, k = 0, pos = []; W = nar ? 350 : 720;
      P.forEach(function (n, i) { var w = n * D + 8; if (x + w > W - 10 && x > 18) { x = 18; k++; } pos[i] = [x, k]; x += w + 16; });
      var mh = Math.max(RR, S.a.length, 1) * RH + 40, by = mh + 12, bh = 32 + (k + 1) * (RH + 8), HH = by + bh + 4, ax = (W - BIG * D) / 2 - 4;
      H.stage.innerHTML = ''; T.clear(); svg = NS('svg', { viewBox: '0 0 ' + W + ' ' + HH, role: 'group', 'aria-label': 'A mat for an array, and strips of counters' }, H.stage);
      var bg = NS('g', {}, svg); NS('rect', { class: 'zbg', x: 4, y: by, width: W - 8, height: bh, rx: 12, fill: '#F6F7FB', stroke: '#C9CFDB', 'stroke-width': 2, 'stroke-dasharray': '7 5' }, bg); NS('text', { x: 16, y: by + 18, 'font-size': 12, fill: '#5B6478', text: 'STRIPS OF COUNTERS' }, bg);
      T.zone(bg, { x: 4, y: by, w: W - 8, h: bh }, 'box', 'The box. Put a strip back');
      var m = NS('g', {}, svg); NS('rect', { class: 'zbg', x: 4, y: 4, width: W - 8, height: mh, rx: 14, fill: '#FFFDF7', stroke: '#8A6D3B', 'stroke-width': 2.5 }, m); NS('text', { x: 16, y: 22, 'font-size': 12, fill: '#6B5426', text: 'YOUR MAT' }, m);
      T.zone(m, { x: 4, y: 4, w: W - 8, h: mh }, 'tray', 'The mat. Lay a row here');
      S.a.forEach(function (n, i) { var g = NS('g', {}, svg); strip(g, ax, 30 + i * RH, n, D, R); T.piece(g, 'm-tray-' + i, gh(n, D, R), 'A strip of ' + n + '. It is row ' + (i + 1)); });
      P.forEach(function (n, i) { var g = NS('g', {}, svg); strip(g, pos[i][0], by + 28 + pos[i][1] * (RH + 8), n, D, R); T.piece(g, 's-' + i, gh(n, D, R), 'A strip of ' + n + '. It is in the box'); });
    }
    function strip(g, x, y, n, D, R) { NS('rect', { x: x, y: y, width: n * D + 8, height: D + 2, rx: 7, fill: '#EAF1FB', stroke: '#9DB3D3', 'stroke-width': 1.5 }, g); dots(g, x + 4, y + 1, n, D, R); }
    function gh(n, D, R) { return function (g) { strip(g, -n * D / 2 - 4, -D / 2, n, D, R); }; }
    T.redraw = draw;
    H.check.onclick = function () {
      if (!S.a.length) { H.msg('Your mat is empty. Drag a strip onto it.', 'no'); return; }
      for (var i = 0; i < S.a.length; i++) if (S.a[i] !== C) { H.msg('Count the counters in <b>row ' + (i + 1) + '</b>. Read how many go in each row.', 'no'); return; }
      if (S.a.length !== RR) { H.msg('Your rows match. Now count the rows. You need ' + (S.a.length < RR ? 'more' : 'fewer') + '.', 'no'); return; }
      H.msg('✓ ' + (box.dataset.ok || 'Every row has the same number.'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.a = fresh(); undone(box, S); H.msg(''); draw(); };
    onWidth(box, draw); draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'Your array is ready.'), 'ok');
  };

  /* ═══ hands-split: lay a stick across an array to split it into two smaller arrays ═══
     data-r, data-c, data-dir "col" (stick stands up between columns) or "row" (lies between rows), data-at "5" (where it has to go; leave out = anywhere), data-why hint */
  HANDS['hands-split'] = function (box) {
    var RR = +box.dataset.r, C = +box.dataset.c, COLS = box.dataset.dir !== 'row', N = COLS ? C : RR, AT = (box.dataset.at || '').split(',').filter(Boolean).map(Number);
    var S = state(box.dataset.name || 'split', { at: null }), H = shell(box), svg = null, W, M = {};
    H.check.textContent = 'Check my split'; H.reset.textContent = 'Pick up the stick';
    function near(p) { return p ? Math.max(1, Math.min(N - 1, Math.round(((COLS ? p.x : p.y) - M.o) / M.D))) : Math.floor(N / 2); }
    var T = table(function () { return svg; }, function (id, z, p) { S.at = z === 'arr' ? near(p) : null; undone(box, S); H.msg(''); draw(); }, function (t) { H.msg(t); });
    function draw() {
      var nar = (box.clientWidth || 700) < 560, GP = 16, SK = S.at != null ? GP : 0; W = nar ? 350 : 720; var D = Math.min(nar ? 25 : 28, (W - 60 - GP) / C), R = D / 2 - 2.5;
      var aw = C * D, ah = RR * D, ax = (W - aw - GP) / 2, ay = 40, mh = ah + GP + 58, by = mh + 12, bh = 66, HH = by + bh + 4; M = { D: D, o: COLS ? ax : ay };
      H.stage.innerHTML = ''; T.clear(); svg = NS('svg', { viewBox: '0 0 ' + W + ' ' + HH, role: 'group', 'aria-label': 'An array with ' + RR + ' rows and ' + C + ' in each row, and a stick' }, H.stage);
      var m = NS('g', {}, svg); NS('rect', { class: 'zbg', x: 4, y: 4, width: W - 8, height: mh, rx: 14, fill: '#FFFDF7', stroke: '#8A6D3B', 'stroke-width': 2.5 }, m); NS('text', { x: W / 2, y: 26, 'text-anchor': 'middle', 'font-size': 14, fill: '#6B5426', text: RR + ' rows, ' + C + ' in each row' }, m);
      for (var i = 0; i < RR; i++) for (var j = 0; j < C; j++) ctr(m, ax + D / 2 + j * D + (COLS && S.at != null && j >= S.at ? SK : 0), ay + D / 2 + i * D + (!COLS && S.at != null && i >= S.at ? SK : 0), R, 1);
      T.zone(m, { x: 4, y: 4, w: W - 8, h: mh }, 'arr', 'The array. Lay the stick here'); var z = COLS ? [W - 8, 4] : [mh, 4]; m.setAttribute('data-off', (M.o - z[1]) / z[0]); m.setAttribute('data-step', D / z[0]);
      var bg = NS('g', {}, svg); NS('rect', { class: 'zbg', x: 4, y: by, width: W - 8, height: bh, rx: 12, fill: '#F6F7FB', stroke: '#C9CFDB', 'stroke-width': 2, 'stroke-dasharray': '7 5' }, bg); NS('text', { x: 16, y: by + 18, 'font-size': 12, fill: '#5B6478', text: S.at == null ? 'ONE STICK' : 'PUT THE STICK BACK HERE' }, bg); T.zone(bg, { x: 4, y: by, w: W - 8, h: bh }, 'box', 'The table. Put the stick back');
      var L = (COLS ? ah : aw) + 18, g = NS('g', {}, svg);
      if (S.at == null) { stick(g, W / 2 - Math.min(L, W - 60) / 2, by + 34, Math.min(L, W - 60), 1); T.piece(g, 's-0', gh(L), 'The stick'); }
      else { var q = M.o + S.at * D + SK / 2; if (COLS) stick(g, q - 5, ay - 9, L, 0); else stick(g, ax - 9, q - 5, L, 1); T.piece(g, 'm-arr-0', gh(L), 'The stick. It is after ' + (COLS ? 'column ' : 'row ') + S.at + '. Use the arrow keys to move it');
        g.addEventListener('keydown', function (e) { var d = e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : 0; if (!d) return; e.preventDefault(); S.at = Math.max(1, Math.min(N - 1, S.at + d)); undone(box, S); H.msg(''); draw(); var f = $('[data-p="m-arr-0"]', svg); if (f) f.focus({ preventScroll: true }); }); }
    }
    function stick(g, x, y, L, flat) { NS('rect', { x: flat ? x : x - 9, y: flat ? y - 9 : y, width: flat ? L : 28, height: flat ? 28 : L, fill: 'transparent' }, g); NS('rect', { x: x, y: y, width: flat ? L : 10, height: flat ? 10 : L, rx: 5, fill: '#E3BC7A', stroke: '#8A6D3B', 'stroke-width': 1.5 }, g); }
    function gh(L) { return function (g) { if (COLS) stick(g, -5, -L / 2, L, 0); else stick(g, -L / 2, -5, L, 1); }; }
    T.redraw = draw;
    H.check.onclick = function () {
      if (S.at == null) { H.msg('Pick up the stick and lay it on the array.', 'no'); return; }
      if (AT.length && AT.indexOf(S.at) < 0) { H.msg(box.dataset.why || 'Read the step again. Where does the stick go?', 'no'); return; }
      H.msg('✓ ' + (box.dataset.ok || 'Now you have two smaller arrays.'), 'ok'); finish(box, S);
    };
    H.reset.onclick = function () { S.at = null; undone(box, S); H.msg(''); draw(); };
    onWidth(box, draw); draw(); if (S.ok) H.msg('✓ ' + (box.dataset.ok || 'Now you have two smaller arrays.'), 'ok');
  };

  $$('[data-mod^="hands-"]').forEach(function (b) { try { HANDS[b.dataset.mod](b); } catch (e) { console.error('hands', b.dataset.mod, e); } });
  var MJ = $$('.sb-job').filter(function (j) { return $('[data-mod^="hands-"]', j); });
  MJ.forEach(oneTool);
  document.addEventListener('sb:step', function () { MJ.forEach(oneTool); window.dispatchEvent(new Event('resize')); });
  /* the bouncing hand looks for its target again now that the tools are drawn */
  if (SB.cue) $$('.sb-steps').forEach(SB.cue);
  window.dispatchEvent(new Event('resize'));
})();
