  /* ── area (3.13.01 Area). Roman mosaic tesserae = unit squares.
     data-do:
       tile  — cover a shape's cells with square tiles (tap an empty cell to lay a tile, tap a laid tile to lift it;
               a tray tile can also be dragged onto a cell). data-cells "c,r c,r …". flag 'tiled' when every cell is covered.
       count — a shape already filled with unit squares; tap each to count it, 1,2,3…. data-cells (+ optional data-cells2
               for a second panel). flags 'counted' (one figure) or 'cA' and 'cB' (two figures).
       halftile — whole cells (data-cells) + half cells (data-halves "c,r,corner", corner = tl|tr|bl|br triangle).
               Lay a whole tile on each whole cell and a half tile on each half cell; two halves = one unit.
               flag 'htiled' when all are covered.
       build — a blank grid; tap cells to shade a shape with data-target square units, different from data-ref "c,r …".
               flag 'built' when the count equals the target and the shape is not the reference shape.
     See tools/storybook/bp1301.py. */
  /* ── ported area/perimeter engine (array/split/rope/sidesum/table), mosaic-skinned. Wired into MODS.area below. ── */
  var AREA = { field: '#F3E7CC', fieldLine: '#7C3A16', tile: '#C0632F', tileLine: '#7C3A16', grid: '#C9CFDC', rope: '#B5651D', ink: '#0E1C42', ok: '#1E7A4C', bad: '#B23A2E' };
  function aCell(s) { var p = s.split(','); return [+p[0], +p[1]]; }           // "c,r" -> [c,r] (1-indexed)
  function aKey(c, r) { return c + ',' + r; }

  // shared grid geometry for a cols×rows grid drawn inside a viewBox, with margins for labels
  function aGeom(cols, rows, opt) {
    opt = opt || {}; var ml = opt.ml || 40, mt = opt.mt || 40, mr = opt.mr || 20, mb = opt.mb || 20;
    var maxW = opt.maxW || 760, maxCell = opt.maxCell || 64, minCell = opt.minCell || 26;
    var cs = Math.max(minCell, Math.min(maxCell, Math.floor((maxW - ml - mr) / cols)));
    var W = ml + mr + cols * cs, H = mt + mb + rows * cs;
    return { cs: cs, ml: ml, mt: mt, W: W, H: H, cols: cols, rows: rows,
      x: function (c) { return ml + (c - 1) * cs; }, y: function (r) { return mt + (r - 1) * cs; } };
  }
  // draw faint grid lines + a field region (set of "c,r"); returns the <g> of field cells
  function aGrid(svg, g, field, showGrid) {
    var fset = {}; field.forEach(function (k) { fset[k] = 1; });
    if (showGrid !== false) {
      for (var c = 0; c <= g.cols; c++) NS('line', { x1: g.ml + c * g.cs, y1: g.mt, x2: g.ml + c * g.cs, y2: g.mt + g.rows * g.cs, stroke: AREA.grid, 'stroke-width': 1 }, svg);
      for (var r = 0; r <= g.rows; r++) NS('line', { x1: g.ml, y1: g.mt + r * g.cs, x2: g.ml + g.cols * g.cs, y2: g.mt + r * g.cs, stroke: AREA.grid, 'stroke-width': 1 }, svg);
    }
    field.forEach(function (k) { var p = aCell(k); NS('rect', { x: g.x(p[0]), y: g.y(p[1]), width: g.cs, height: g.cs, fill: AREA.field, 'pointer-events': 'none' }, svg); });
    // heavy outline around the region (edges with no field neighbour)
    field.forEach(function (k) {
      var p = aCell(k), c = p[0], r = p[1], x0 = g.x(c), y0 = g.y(r), x1 = x0 + g.cs, y1 = y0 + g.cs;
      if (!fset[aKey(c, r - 1)]) NS('line', { x1: x0, y1: y0, x2: x1, y2: y0, stroke: AREA.fieldLine, 'stroke-width': 3, 'pointer-events': 'none' }, svg);
      if (!fset[aKey(c, r + 1)]) NS('line', { x1: x0, y1: y1, x2: x1, y2: y1, stroke: AREA.fieldLine, 'stroke-width': 3, 'pointer-events': 'none' }, svg);
      if (!fset[aKey(c - 1, r)]) NS('line', { x1: x0, y1: y0, x2: x0, y2: y1, stroke: AREA.fieldLine, 'stroke-width': 3, 'pointer-events': 'none' }, svg);
      if (!fset[aKey(c + 1, r)]) NS('line', { x1: x1, y1: y0, x2: x1, y2: y1, stroke: AREA.fieldLine, 'stroke-width': 3, 'pointer-events': 'none' }, svg);
    });
    return fset;
  }
  function aUnitSquare(svg, x, y, cs, cls, fill) {
    var g = NS('g', { class: cls || '' }, svg);
    NS('rect', { x: x + 2, y: y + 2, width: cs - 4, height: cs - 4, rx: 4, fill: fill || AREA.tile, stroke: AREA.tileLine, 'stroke-width': 2 }, g);
    return g;
  }
  function aText(svg, x, y, s, c, fs, an) { return NS('text', { x: x, y: y, 'text-anchor': an || 'middle', 'font-size': fs || 16, 'font-weight': 900, fill: c || AREA.ink, text: s, 'pointer-events': 'none' }, svg); }

  /* ── cover: cover a field with unit squares; gaps and overlaps flagged ── */
  function aCover(box) {
    var field = (box.dataset.cells || '1,1 2,1 3,1 1,2 2,2 3,2').trim().split(/\s+/);
    var task = box.dataset.task || 'fill';                 // fill | fix (pre-placed with a gap/overlap)
    var name = box.dataset.name || 'cover';
    var cols = 0, rows = 0; field.forEach(function (k) { var p = aCell(k); cols = Math.max(cols, p[0]); rows = Math.max(rows, p[1]); });
    var pre = (box.dataset.pre || '').trim();
    var S = mstate(name, { on: pre ? pre.split(/\s+/) : [], over: 0 });
    var fset = {}; field.forEach(function (k) { fset[k] = 1; });
    box.innerHTML = '<div class="sb-area"><svg role="group" aria-label="A field drawn on grid paper. Cover it with unit squares."></svg></div>' +
      '<div class="sb-row" style="justify-content:center;gap:10px;margin-top:6px;flex-wrap:wrap">' +
      '<button type="button" class="sb-btn sm area-sq">➕ Take a square</button>' +
      '<button type="button" class="sb-btn sm ghost area-clear">↺ Clear</button>' +
      '<span class="sb-area-msg" aria-live="polite" style="font-weight:800;color:#5B6478"></span></div>';
    var svg = $('svg', box), msg = $('.sb-area-msg', box);
    function draw() {
      var g = aGeom(cols, rows, { maxW: Math.min(box.clientWidth || 720, 720) });
      svg.setAttribute('viewBox', '0 0 ' + g.W + ' ' + (g.H + 4));
      svg.innerHTML = '';
      aGrid(svg, g, field, true);
      // placed squares
      var cnt = {}; S.on.forEach(function (k) { cnt[k] = (cnt[k] || 0) + 1; });
      S.on.forEach(function (k, i) {
        var p = aCell(k), over = cnt[k] > 1, dup = over && S.on.indexOf(k) !== i;
        var sq = aUnitSquare(svg, g.x(p[0]) + (dup ? 6 : 0), g.y(p[1]) + (dup ? 6 : 0), g.cs, 'area-tile', over ? '#F4A26B' : AREA.tile);
        sq.style.cursor = 'pointer';
        sq.addEventListener('click', function () { S.on.splice(S.on.indexOf(k), 1); save(); draw(); });
      });
      // tap an empty field cell to place
      field.forEach(function (k) {
        var p = aCell(k); if (cnt[k]) return;
        var hit = NS('rect', { x: g.x(p[0]), y: g.y(p[1]), width: g.cs, height: g.cs, fill: 'transparent', style: 'cursor:pointer' }, svg);
        hit.addEventListener('click', function () { place(k); });
      });
      // squares sitting outside the field (overlap of a different kind: wrong spot)
      report(g);
    }
    function place(k) {
      if (fset[k] && S.on.indexOf(k) < 0) { S.on.push(k); pluck(HZ.D5); }
      else if (S.on.indexOf(k) > -1) { S.on.push(k); }   // deliberate overlap via Take-a-square onto filled
      save(); draw();
    }
    function nextEmpty() { for (var i = 0; i < field.length; i++) if (S.on.indexOf(field[i]) < 0) return field[i]; return null; }
    function report() {
      var cnt = {}; S.on.forEach(function (k) { cnt[k] = (cnt[k] || 0) + 1; });
      var covered = 0, gaps = 0, overlaps = 0;
      field.forEach(function (k) { if (cnt[k] >= 1) covered++; if (!cnt[k]) gaps++; if (cnt[k] > 1) overlaps++; });
      var strays = S.on.filter(function (k) { return !fset[k]; }).length;
      var exact = gaps === 0 && overlaps === 0 && strays === 0;
      if (exact) { msg.innerHTML = '<span style="color:' + AREA.ok + '">✓ The field is covered: ' + field.length + ' unit squares, no gaps and no overlaps. Its area is ' + field.length + ' square units.</span>'; flag(box, 'covered'); flag(box, 'counted'); }
      else {
        flag(box, 'covered', false);
        var t = covered + ' square' + (covered === 1 ? '' : 's') + ' down.';
        if (overlaps) t += ' One square is on top of another — area counts each square once, so take the extra one off.';
        else if (gaps) t += ' There is still an empty spot. A gap would make the count too small.';
        msg.innerHTML = t;
      }
    }
    $('.area-sq', box).addEventListener('click', function () { var k = nextEmpty(); if (k) place(k); });
    $('.area-clear', box).addEventListener('click', function () { S.on = []; save(); draw(); });
    onWidth(box, draw); draw();
  }

  /* ── units: same as cover for counting; the page names the unit with inputs ── */
  function aUnits(box) { aCover(box); }

  /* ── array (3.13.03): a rectangle of unit squares; count the rows, build rows × squares-per-row ── */
  function aArray(box) {
    var cols = +box.dataset.cols || 4, rows = +box.dataset.rows || 3, name = box.dataset.name || 'array';
    var S = mstate(name, { seen: [] });
    box.innerHTML = '<div class="sb-area"><svg role="group" aria-label="A rectangle made of unit squares. Count the rows."></svg></div>' +
      '<div class="sb-row" style="justify-content:center;gap:10px;margin-top:6px;flex-wrap:wrap"><button type="button" class="sb-btn sm ghost area-reset">↺ Start over</button><span class="sb-area-msg" aria-live="polite" style="font-weight:800;color:#5B6478"></span></div>';
    var svg = $('svg', box), msg = $('.sb-area-msg', box);
    function draw() {
      var g = aGeom(cols, rows, { maxW: Math.min(box.clientWidth || 700, 700), ml: 56, mt: 52 });
      svg.setAttribute('viewBox', '0 0 ' + g.W + ' ' + (g.H + 4)); svg.innerHTML = '';
      // top bracket: squares per row
      aText(svg, g.ml + cols * g.cs / 2, 24, cols + ' squares in each row', '#5B6478', 15);
      NS('line', { x1: g.ml, y1: 34, x2: g.ml + cols * g.cs, y2: 34, stroke: '#5B6478', 'stroke-width': 2 }, svg);
      for (var r = 1; r <= rows; r++) {
        var seen = S.seen.indexOf(r) > -1;
        (function (r, seen) {
          var row = NS('g', { class: 'area-rowhit', style: 'cursor:pointer', role: 'button', tabindex: 0, 'aria-label': 'Row ' + r }, svg);
          for (var c = 1; c <= cols; c++) NS('rect', { x: g.x(c), y: g.y(r), width: g.cs, height: g.cs, rx: 4, fill: seen ? AREA.tile : '#fff', stroke: AREA.tileLine, 'stroke-width': 2 }, row);
          NS('rect', { x: g.ml, y: g.y(r), width: cols * g.cs, height: g.cs, fill: 'transparent' }, row);
          aText(svg, g.ml - 16, g.y(r) + g.cs / 2 + 6, seen ? String(S.seen.indexOf(r) + 1) : '·', seen ? AREA.ok : '#AEB6CC', 18);
          function tog() { var i = S.seen.indexOf(r); if (i > -1) S.seen.splice(i, 1); else S.seen.push(r); save(); draw(); pluck(HZ.D5); }
          row.addEventListener('click', tog); row.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tog(); } });
        })(r, seen);
      }
      var _ry = g.mt + rows * g.cs / 2; var _rl = aText(svg, 15, _ry, 'rows', '#5B6478', 13); _rl.setAttribute('transform', 'rotate(-90 15 ' + _ry + ')');
      var n = S.seen.length;
      if (n >= rows) { msg.innerHTML = '<span style="color:' + AREA.ok + '">✓ ' + rows + ' rows of ' + cols + ' squares. ' + rows + ' × ' + cols + ' = ' + (rows * cols) + ' square units.</span>'; flag(box, 'array'); flag(box, 'counted'); }
      else { flag(box, 'array', false); msg.textContent = n ? n + ' row' + (n === 1 ? '' : 's') + ' counted. Tap each row to count it.' : 'Tap each row to count it, top to bottom.'; }
    }
    $('.area-reset', box).addEventListener('click', function () { S.seen = []; save(); draw(); });
    onWidth(box, draw); draw();
  }

  /* ── split (3.13.04): a composite (L) shape; three strategies to find its area ── */
  function aSplit(box) {
    var field = (box.dataset.cells || '1,1 2,1 3,1 1,2 2,2 3,2 1,3 2,3').trim().split(/\s+/);
    var name = box.dataset.name || 'split';
    var cols = 0, rows = 0; field.forEach(function (k) { var p = aCell(k); cols = Math.max(cols, p[0]); rows = Math.max(rows, p[1]); });
    var fset = {}; field.forEach(function (k) { fset[k] = 1; });
    var S = mstate(name, { m: '' });                // '', 'across', 'down', 'minus'
    box.innerHTML = '<div class="sb-area"><svg role="group" aria-label="An L-shaped field on grid paper."></svg></div>' +
      '<div class="sb-row" style="justify-content:center;gap:8px;margin-top:6px;flex-wrap:wrap">' +
      '<button type="button" class="sb-btn sm split-across">✂ Cut across</button>' +
      '<button type="button" class="sb-btn sm split-down">✂ Cut down</button>' +
      '<button type="button" class="sb-btn sm split-minus">▭ Whole minus missing</button></div>' +
      '<div class="sb-area-msg" aria-live="polite" style="text-align:center;font-weight:800;color:#5B6478;margin-top:6px"></div>';
    var svg = $('svg', box), msg = $('.sb-area-msg', box);
    // split the field into rectangles by a horizontal (across) or vertical (down) cut at the inner corner
    function rects(mode) {
      // group contiguous full rows (across) or columns (down)
      var out = [];
      if (mode === 'across') { for (var r = 1; r <= rows; r++) { var cs = []; for (var c = 1; c <= cols; c++) if (fset[aKey(c, r)]) cs.push(c); if (cs.length) out.push({ r0: r, r1: r, c0: Math.min.apply(0, cs), c1: Math.max.apply(0, cs) }); } merge(out, 'row'); }
      else { for (var c2 = 1; c2 <= cols; c2++) { var rs = []; for (var r2 = 1; r2 <= rows; r2++) if (fset[aKey(c2, r2)]) rs.push(r2); if (rs.length) out.push({ c0: c2, c1: c2, r0: Math.min.apply(0, rs), r1: Math.max.apply(0, rs) }); } merge(out, 'col'); }
      return out;
    }
    function merge(arr, by) { for (var i = arr.length - 1; i > 0; i--) { var a = arr[i - 1], b = arr[i]; if (by === 'row' && a.c0 === b.c0 && a.c1 === b.c1) { a.r1 = b.r1; arr.splice(i, 1); } if (by === 'col' && a.r0 === b.r0 && a.r1 === b.r1) { a.c1 = b.c1; arr.splice(i, 1); } } }
    function area(R) { return (R.c1 - R.c0 + 1) * (R.r1 - R.r0 + 1); }
    function draw() {
      var g = aGeom(cols, rows, { maxW: Math.min(box.clientWidth || 720, 720) });
      svg.setAttribute('viewBox', '0 0 ' + g.W + ' ' + (g.H + 4)); svg.innerHTML = '';
      aGrid(svg, g, field, true);
      var cols2 = ['#E9C46A', '#8FBF8F', '#8FB7D6'];
      if (S.m === 'across' || S.m === 'down') {
        var rs = rects(S.m), parts = [], sum = 0;
        rs.forEach(function (R, i) {
          NS('rect', { x: g.x(R.c0) + 2, y: g.y(R.r0) + 2, width: (R.c1 - R.c0 + 1) * g.cs - 4, height: (R.r1 - R.r0 + 1) * g.cs - 4, rx: 4, fill: cols2[i % 3], 'fill-opacity': .85, stroke: AREA.tileLine, 'stroke-width': 2 }, svg);
          var a = area(R); sum += a; parts.push(a);
          aText(svg, g.x(R.c0) + (R.c1 - R.c0 + 1) * g.cs / 2, g.y(R.r0) + (R.r1 - R.r0 + 1) * g.cs / 2 + 6, String(a), '#0E1C42', 20);
        });
        msg.innerHTML = '<span style="color:' + AREA.ok + '">' + parts.join(' + ') + ' = ' + sum + ' square units.</span>';
        flag(box, 'split');
      } else if (S.m === 'minus') {
        NS('rect', { x: g.x(1) + 1, y: g.y(1) + 1, width: cols * g.cs - 2, height: rows * g.cs - 2, fill: 'none', stroke: '#2F6FDE', 'stroke-width': 3, 'stroke-dasharray': '7 5' }, svg);
        // missing cells
        var miss = 0; for (var c = 1; c <= cols; c++) for (var r = 1; r <= rows; r++) if (!fset[aKey(c, r)]) { miss++; NS('rect', { x: g.x(c) + 3, y: g.y(r) + 3, width: g.cs - 6, height: g.cs - 6, rx: 4, fill: '#F4A26B', 'fill-opacity': .6, stroke: '#B03A2E', 'stroke-width': 2, 'stroke-dasharray': '4 3' }, svg); }
        var whole = cols * rows;
        msg.innerHTML = '<span style="color:' + AREA.ok + '">whole ' + whole + ' − missing ' + miss + ' = ' + (whole - miss) + ' square units.</span>';
        flag(box, 'split');
      } else { msg.textContent = 'Pick a way to split the field. Each way gives the same total area.'; }
    }
    $('.split-across', box).addEventListener('click', function () { S.m = 'across'; save(); pluck(HZ.D5); draw(); });
    $('.split-down', box).addEventListener('click', function () { S.m = 'down'; save(); pluck(HZ.D5); draw(); });
    $('.split-minus', box).addEventListener('click', function () { S.m = 'minus'; save(); pluck(HZ.D5); draw(); });
    onWidth(box, draw); draw();
  }

  /* ── rope (3.13.05): lay a cord along the boundary one unit edge at a time; count the edges ── */
  function aRope(box) {
    var field = (box.dataset.cells || '1,1 2,1 3,1 1,2 2,2 3,2').trim().split(/\s+/);
    var name = box.dataset.name || 'rope';
    var cols = 0, rows = 0; field.forEach(function (k) { var p = aCell(k); cols = Math.max(cols, p[0]); rows = Math.max(rows, p[1]); });
    var fset = {}; field.forEach(function (k) { fset[k] = 1; });
    // boundary edges as a walk: collect outer unit edges, order them into a loop
    function edges() {
      var segs = [];
      field.forEach(function (k) { var p = aCell(k), c = p[0], r = p[1];
        if (!fset[aKey(c, r - 1)]) segs.push([[c - 1, r - 1], [c, r - 1]]);        // top (grid coords, 0-based corners)
        if (!fset[aKey(c, r + 1)]) segs.push([[c - 1, r], [c, r]]);                // bottom
        if (!fset[aKey(c - 1, r)]) segs.push([[c - 1, r - 1], [c - 1, r]]);        // left
        if (!fset[aKey(c + 1, r)]) segs.push([[c, r - 1], [c, r]]);                // right
      });
      // order into a loop starting top-left
      var key = function (p) { return p[0] + ',' + p[1]; }, used = segs.map(function () { return 0; });
      var start = segs[0][0]; segs.forEach(function (s) { if (s[0][1] < start[1] || (s[0][1] === start[1] && s[0][0] < start[0])) start = s[0]; });
      var loop = [start.slice()], cur = start;
      for (var step = 0; step < segs.length; step++) {
        for (var i = 0; i < segs.length; i++) { if (used[i]) continue; var a = segs[i][0], b = segs[i][1];
          if (key(a) === key(cur)) { used[i] = 1; cur = b.slice(); loop.push(cur); break; }
          if (key(b) === key(cur)) { used[i] = 1; cur = a.slice(); loop.push(cur); break; } }
      }
      return { loop: loop, n: segs.length };
    }
    var E = edges(), S = mstate(name, { laid: 0 });
    box.innerHTML = '<div class="sb-area"><svg role="group" aria-label="A field on grid paper. Lay a rope around its edge."></svg></div>' +
      '<div class="sb-row" style="justify-content:center;gap:10px;margin-top:6px;flex-wrap:wrap"><button type="button" class="sb-btn sm rope-next">🪢 Lay the next piece of rope</button><button type="button" class="sb-btn sm ghost rope-reset">↺ Start over</button><span class="sb-area-msg" aria-live="polite" style="font-weight:800;color:#5B6478"></span></div>';
    var svg = $('svg', box), msg = $('.sb-area-msg', box);
    function draw() {
      var g = aGeom(cols, rows, { maxW: Math.min(box.clientWidth || 700, 700) });
      svg.setAttribute('viewBox', '0 0 ' + g.W + ' ' + (g.H + 4)); svg.innerHTML = '';
      aGrid(svg, g, field, true);
      var P = function (pt) { return [g.ml + pt[0] * g.cs, g.mt + pt[1] * g.cs]; };
      for (var i = 0; i < S.laid && i + 1 < E.loop.length; i++) { var a = P(E.loop[i]), b = P(E.loop[i + 1]); NS('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: AREA.rope, 'stroke-width': 7, 'stroke-linecap': 'round' }, svg); }
      // counter rides on the rope at the current end
      if (S.laid > 0 && S.laid < E.loop.length) { var e = P(E.loop[Math.min(S.laid, E.loop.length - 1)]); NS('circle', { cx: e[0], cy: e[1], r: 11, fill: '#fff', stroke: AREA.rope, 'stroke-width': 3 }, svg); aText(svg, e[0], e[1] + 5, String(S.laid), AREA.rope, 14); }
      if (S.laid >= E.n) { msg.innerHTML = '<span style="color:' + AREA.ok + '">✓ The rope went all the way around: ' + E.n + ' units. The perimeter is ' + E.n + ' units.</span>'; flag(box, 'rope'); }
      else { flag(box, 'rope', false); msg.textContent = S.laid ? S.laid + ' of the way around. Keep laying the rope.' : 'Press to lay the rope along the edge, one unit at a time.'; }
    }
    $('.rope-next', box).addEventListener('click', function () { if (S.laid < E.n) { S.laid++; save(); pluck(HZ.D4); draw(); } });
    $('.rope-reset', box).addEventListener('click', function () { S.laid = 0; save(); draw(); });
    onWidth(box, draw); draw();
  }

  /* ── sidesum (3.13.06): a rectangle; two ways to add the perimeter ── */
  function aSideSum(box) {
    var l = +box.dataset.l || 5, w = +box.dataset.w || 3, name = box.dataset.name || 'sidesum';
    var S = mstate(name, { m: '' });
    box.innerHTML = '<div class="sb-area"><svg role="group" aria-label="A rectangle with its length and width labelled."></svg></div>' +
      '<div class="sb-row" style="justify-content:center;gap:8px;margin-top:6px;flex-wrap:wrap"><button type="button" class="sb-btn sm ss-all">Add all four sides</button><button type="button" class="sb-btn sm ss-dbl">Add length + width, then double</button></div>' +
      '<div class="sb-area-msg" aria-live="polite" style="text-align:center;font-weight:800;color:#5B6478;margin-top:6px"></div>';
    var svg = $('svg', box), msg = $('.sb-area-msg', box); var P = 2 * (l + w);
    function draw() {
      var maxW = Math.min(box.clientWidth || 640, 640), cs = Math.min(70, Math.floor((maxW - 120) / l)), ml = 60, mt = 44;
      var W = ml * 2 + l * cs, H = mt * 2 + w * cs;
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H); svg.innerHTML = '';
      var hiTop = S.m === 'all', x0 = ml, y0 = mt, x1 = ml + l * cs, y1 = mt + w * cs;
      NS('rect', { x: x0, y: y0, width: l * cs, height: w * cs, fill: AREA.field, stroke: AREA.fieldLine, 'stroke-width': 3 }, svg);
      aText(svg, (x0 + x1) / 2, y0 - 12, 'length ' + l, '#5B6478', 15); aText(svg, (x0 + x1) / 2, y1 + 22, 'length ' + l, '#5B6478', 15);
      aText(svg, x0 - 30, (y0 + y1) / 2, 'width', '#5B6478', 14); aText(svg, x0 - 30, (y0 + y1) / 2 + 16, w + '', '#5B6478', 14);
      aText(svg, x1 + 26, (y0 + y1) / 2, 'width', '#5B6478', 14); aText(svg, x1 + 26, (y0 + y1) / 2 + 16, w + '', '#5B6478', 14);
      if (S.m === 'all') { msg.innerHTML = '<span style="color:' + AREA.ok + '">' + l + ' + ' + w + ' + ' + l + ' + ' + w + ' = ' + P + ' units.</span>'; flag(box, 'sidesum'); }
      else if (S.m === 'dbl') { msg.innerHTML = '<span style="color:' + AREA.ok + '">(' + l + ' + ' + w + ') × 2 = ' + (l + w) + ' × 2 = ' + P + ' units.</span>'; flag(box, 'sidesum'); }
      else msg.textContent = 'Two ways to add the perimeter. Try both — they give the same answer.';
    }
    $('.ss-all', box).addEventListener('click', function () { S.m = 'all'; save(); pluck(HZ.D5); draw(); });
    $('.ss-dbl', box).addEventListener('click', function () { S.m = 'dbl'; save(); pluck(HZ.D5); draw(); });
    onWidth(box, draw); draw();
  }

  /* ── table (3.13.07): change length and width; area and perimeter update; record rows ── */
  function aTable(box) {
    var name = box.dataset.name || 'table', fixP = box.dataset.fixperim ? +box.dataset.fixperim : 0;
    var S = mstate(name, { l: +box.dataset.l || 5, w: +box.dataset.w || 1, rows: [] });
    box.innerHTML = '<div class="sb-area"><svg role="group" aria-label="A rectangle you can resize."></svg></div>' +
      '<div class="sb-row" style="justify-content:center;gap:10px;margin-top:6px;flex-wrap:wrap">' +
      'length <button type="button" class="sb-btn sm t-lm">−</button><b class="t-l"></b><button type="button" class="sb-btn sm t-lp">+</button>' +
      '&nbsp; width <button type="button" class="sb-btn sm t-wm">−</button><b class="t-w"></b><button type="button" class="sb-btn sm t-wp">+</button>' +
      '&nbsp;<button type="button" class="sb-btn sm t-rec">＋ Record this field</button></div>' +
      '<div class="sb-area-msg" aria-live="polite" style="text-align:center;font-weight:800;color:#5B6478;margin-top:6px"></div>' +
      '<table class="sb-mtable" style="margin:8px auto 0;border-collapse:collapse"><thead><tr><th>length</th><th>width</th><th>perimeter</th><th>area</th></tr></thead><tbody></tbody></table>';
    var svg = $('svg', box), msg = $('.sb-area-msg', box), tb = $('tbody', box);
    function P() { return 2 * (S.l + S.w); } function A() { return S.l * S.w; }
    function draw() {
      var maxW = Math.min(box.clientWidth || 600, 600), cs = Math.min(52, Math.floor((maxW - 100) / Math.max(8, S.l))), ml = 30, mt = 20;
      var W = ml * 2 + S.l * cs, H = mt * 2 + S.w * cs;
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + Math.max(H, 80)); svg.innerHTML = '';
      for (var c = 0; c < S.l; c++) for (var r = 0; r < S.w; r++) NS('rect', { x: ml + c * cs, y: mt + r * cs, width: cs, height: cs, fill: AREA.tile, stroke: AREA.tileLine, 'stroke-width': 2 }, svg);
      $('.t-l', box).textContent = S.l; $('.t-w', box).textContent = S.w;
      msg.innerHTML = 'This field: perimeter <b>' + P() + '</b> units · area <b>' + A() + '</b> square units' + (fixP ? ' · (rope stays ' + fixP + ')' : '');
      tb.innerHTML = S.rows.map(function (x) { return '<tr><td>' + x[0] + '</td><td>' + x[1] + '</td><td>' + x[2] + '</td><td>' + x[3] + '</td></tr>'; }).join('');
      if (S.rows.length >= 2) flag(box, 'table'); else flag(box, 'table', false);
    }
    function setL(d) { S.l = Math.max(1, Math.min(12, S.l + d)); if (fixP) S.w = Math.max(1, fixP / 2 - S.l); save(); draw(); }
    function setW(d) { S.w = Math.max(1, Math.min(10, S.w + d)); if (fixP) S.l = Math.max(1, fixP / 2 - S.w); save(); draw(); }
    $('.t-lp', box).addEventListener('click', function () { setL(1); }); $('.t-lm', box).addEventListener('click', function () { setL(-1); });
    $('.t-wp', box).addEventListener('click', function () { setW(1); }); $('.t-wm', box).addEventListener('click', function () { setW(-1); });
    $('.t-rec', box).addEventListener('click', function () { S.rows.push([S.l, S.w, P(), A()]); save(); pluck(HZ.D5); draw(); });
    onWidth(box, draw); draw();
  }


  MODS.area = function (box) {
    var _amDO = box.dataset.do || 'tile', _AM = { array: aArray, split: aSplit, rope: aRope, sidesum: aSideSum, table: aTable }; if (_AM[_amDO]) return _AM[_amDO](box);
    var name = box.dataset.name || 'area', DO = box.dataset.do || 'tile';
    var NAVY = '#0E1C42', OKG = '#1E7A4C', RED = '#B23A2E', GOLD = '#C9A227', GRAY = '#5B6478', LINE = '#D9DEEA', CREAM = '#FBF6EA', TESS = '#C0632F', TESS2 = '#E09A5A', HALF = '#7CA98C', GRID = '#C9CFDC';
    function gnums(s) { return (s || '').trim().split(/\s+/).filter(Boolean).map(function (q) { var a = q.split(','); return { c: +a[0], r: +a[1], k: a[2] || '' }; }); }
    var CELLS = gnums(box.dataset.cells), CELLS2 = gnums(box.dataset.cells2), HALVES = gnums(box.dataset.halves);
    var REF = gnums(box.dataset.ref), TARGET = +box.dataset.target || 0;
    var ALL = CELLS.concat(CELLS2, HALVES, REF);
    var minC = Math.min.apply(null, ALL.map(function (p) { return p.c; })), maxC = Math.max.apply(null, ALL.map(function (p) { return p.c; }));
    var minR = Math.min.apply(null, ALL.map(function (p) { return p.r; })), maxR = Math.max.apply(null, ALL.map(function (p) { return p.r; }));
    var cols = +box.dataset.cols || (maxC - minC + 1), rows = +box.dataset.rows || (maxR - minR + 1);
    var two = DO === 'count' && CELLS2.length;

    var DEF = { tile: { on: {} }, count: { c: {}, c2: {} }, halftile: { on: {} }, build: { on: {} } };
    var S = mstate(name, JSON.parse(JSON.stringify(DEF[DO] || { on: {} })));
    box.innerHTML = '<div class="sb-stage sb-an sb-area"><div class="an-btns"></div><svg viewBox="0 0 700 460" role="group"></svg><div class="qd-chips ar-chips"></div><div class="ar-tray" role="group" aria-label="Tiles"></div></div><div class="sb-readout" aria-live="polite"></div>';
    var svg = $('svg', box), out = $('.sb-readout', box), btns = $('.an-btns', box), chips = $('.ar-chips', box), tray = $('.ar-tray', box), F = 1;
    function sizeF() { F = (box.clientWidth || 800) < 560 ? 1.7 : 1; }
    function msg(h, ok) { out.innerHTML = ok ? '<span style="color:' + OKG + '">' + h + '</span>' : h; }
    function bad(t) { pluck(HZ.D4); msg(t); }
    function key(p) { return p.c + ',' + p.r; }
    function btn(label, cls, fn, dis) { var b = el('button', 'sb-btn ' + (cls || ''), label); b.type = 'button'; b.disabled = !!dis; b.addEventListener('click', fn); btns.appendChild(b); return b; }
    function tapK(g, fn) { g.addEventListener('click', fn); g.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fn(); } }); }

    /* grid geometry */
    var PAD = 26, GW, CP, OX, OY, VW, VH;
    function geom(nCols) {
      var maxW = 640, maxH = 360;
      CP = Math.min(58, Math.floor(maxW / (nCols + 0.5)), Math.floor(maxH / (rows + 0.5)));
      if (CP < 26) CP = 26;
      GW = CP;
      VW = 700; VH = rows * CP + 2 * PAD + 10;
    }
    function CX(c, ox) { return ox + (c - minC) * CP; }
    function CY(r) { return PAD + (r - minR) * CP; }
    function faintGrid(ox, nCols) {
      for (var r = 0; r <= rows; r++) NS('line', { x1: ox, y1: PAD + r * CP, x2: ox + nCols * CP, y2: PAD + r * CP, stroke: GRID, 'stroke-width': 1, 'pointer-events': 'none' }, svg);
      for (var c = 0; c <= nCols; c++) NS('line', { x1: ox + c * CP, y1: PAD, x2: ox + c * CP, y2: PAD + rows * CP, stroke: GRID, 'stroke-width': 1, 'pointer-events': 'none' }, svg);
    }
    function cellRect(x, y, fill, stroke, sw) { return NS('rect', { x: x + 1, y: y + 1, width: CP - 2, height: CP - 2, rx: 3, fill: fill, stroke: stroke, 'stroke-width': sw || 2, 'pointer-events': 'none' }, svg); }

    /* ══ tile ══ */
    function drawTile() {
      geom(cols); svg.setAttribute('viewBox', '0 0 ' + VW + ' ' + VH);
      var ox = (VW - cols * CP) / 2;
      NS('rect', { x: 8, y: 8, width: VW - 16, height: VH - 16, rx: 18, fill: '#EEF0F6', stroke: LINE, 'stroke-width': 3, 'pointer-events': 'none' }, svg);
      faintGrid(ox, cols);
      CELLS.forEach(function (p) {
        var x = CX(p.c, ox), y = CY(p.r), on = S.on[key(p)];
        cellRect(x, y, on ? TESS : CREAM, on ? '#7C3A16' : NAVY, on ? 2.5 : 2.5);
        if (on) NS('line', { x1: x + CP * 0.3, y1: y + CP * 0.3, x2: x + CP * 0.7, y2: y + CP * 0.7, stroke: 'rgba(255,255,255,.4)', 'stroke-width': 2, 'pointer-events': 'none' }, svg);
        var g = NS('g', { class: 'ar-cell' + (on ? ' done' : ''), 'data-k': key(p), role: 'button', tabindex: 0, 'aria-label': on ? 'A tile is here. Tap to lift it off.' : 'An empty square. Tap to lay a tile.' }, svg);
        NS('rect', { x: x, y: y, width: CP, height: CP, fill: 'transparent' }, g);
        tapK(g, function () { toggle(p); });
      });
      var laid = CELLS.filter(function (p) { return S.on[key(p)]; }).length, gaps = CELLS.length - laid;
      chips.innerHTML = '<span class="tr-res ' + (gaps ? 'none' : 'yes') + '">' + laid + ' of ' + CELLS.length + ' squares covered</span>' + (gaps ? '<span class="tr-res no">' + gaps + ' still empty</span>' : '');
      btn('↩ Lift all the tiles', 'ghost sm tr-redo', function () { S.on = {}; save(); flag(box, 'tiled', false); draw(); msg('The shape is empty again. Tap a square to lay a tile.'); }, !laid);
      trayTile();
      svg.setAttribute('aria-label', 'A shape made of ' + CELLS.length + ' squares. ' + laid + ' covered with tiles, ' + gaps + ' still empty.');
      if (gaps === 0 && CELLS.length) { flag(box, 'tiled'); }
    }
    function toggle(p) {
      var k = key(p); if (S.on[k]) { delete S.on[k]; save(); pluck(HZ.E4); draw(); msg('You lifted that tile off. The square is empty again.'); return; }
      S.on[k] = 1; save(); pluck(HZ.C5); draw();
      var laid = CELLS.filter(function (q) { return S.on[key(q)]; }).length, gaps = CELLS.length - laid;
      msg(gaps ? '✓ Tile laid. No gaps and no overlaps, one tile per square. ' + gaps + ' square' + (gaps > 1 ? 's' : '') + ' still empty.' : '✓ Every square is covered, with no gaps and no overlaps. The area is <b>' + CELLS.length + ' square units</b>.', true);
    }
    function trayTile() {
      tray.innerHTML = ''; if (DO !== 'tile') { tray.hidden = true; return; } tray.hidden = false;
      var laid = CELLS.filter(function (p) { return S.on[key(p)]; }).length, left = CELLS.length - laid;
      var lab = el('span', 'ar-tlab', left ? '🧱 Tiles left to lay: ' + left : '🧱 All tiles laid'); tray.appendChild(lab);
      if (!left) return;
      var t = el('button', 'ar-tile-src', '◼'); t.type = 'button'; t.setAttribute('aria-label', 'A square tile. Drag it onto an empty square, or just tap an empty square.');
      hdrag(t, function (target) {
        var g = target && target.closest && target.closest('.ar-cell:not(.done)');
        if (g) { var kk = g.dataset.k, p = CELLS.filter(function (q) { return key(q) === kk; })[0]; if (p && !S.on[kk]) toggle(p); }
        else bad('Drop the tile right on an empty square inside the shape.');
      }, function () { msg('Tap an empty square in the shape to lay this tile. You can also drag it there.'); });
      tray.appendChild(t);
    }

    /* ══ count ══ */
    function drawCount() {
      geom(two ? cols * 2 + 1 : cols); svg.setAttribute('viewBox', '0 0 ' + VW + ' ' + VH);
      NS('rect', { x: 8, y: 8, width: VW - 16, height: VH - 16, rx: 18, fill: '#EEF0F6', stroke: LINE, 'stroke-width': 3, 'pointer-events': 'none' }, svg);
      var panels = two ? [{ cells: CELLS, store: S.c, fl: 'cA', lab: 'A', ox: 60 }, { cells: CELLS2, store: S.c2, fl: 'cB', lab: 'B', ox: VW / 2 + 30 }]
                       : [{ cells: CELLS, store: S.c, fl: 'counted', lab: '', ox: (VW - cols * CP) / 2 }];
      panels.forEach(function (pan) {
        var order = pan.cells;
        if (pan.lab) NS('text', { x: pan.ox + cols * CP / 2, y: 20, 'text-anchor': 'middle', 'font-size': 16 * F, 'font-weight': 900, fill: NAVY, text: 'Panel ' + pan.lab, 'pointer-events': 'none' }, svg);
        order.forEach(function (p) {
          var x = CX(p.c, pan.ox), y = CY(p.r), n = pan.store[key(p)];
          cellRect(x, y, n ? '#DFF0E6' : TESS, n ? OKG : '#7C3A16', 2.5);
          if (n) NS('text', { x: x + CP / 2, y: y + CP / 2 + 6 * F, 'text-anchor': 'middle', 'font-size': 18 * F, 'font-weight': 900, fill: OKG, text: String(n), 'pointer-events': 'none' }, svg);
          var g = NS('g', { class: 'ar-cell' + (n ? ' done' : ''), 'data-k': pan.lab + key(p), role: 'button', tabindex: 0, 'aria-label': n ? 'Square number ' + n + ', already counted.' : 'A tile, not counted yet. Tap to count it.' }, svg);
          NS('rect', { x: x, y: y, width: CP, height: CP, fill: 'transparent' }, g);
          tapK(g, function () { countTap(pan, p); });
        });
        var got = Object.keys(pan.store).length;
        if (got >= pan.cells.length) flag(box, pan.fl);
      });
      var a = Object.keys(S.c).length, bb = two ? Object.keys(S.c2).length : 0;
      chips.innerHTML = two
        ? '<span class="tr-res ' + (a >= CELLS.length ? 'yes' : 'none') + '">Panel A: ' + a + ' of ' + CELLS.length + '</span><span class="tr-res ' + (bb >= CELLS2.length ? 'yes' : 'none') + '">Panel B: ' + bb + ' of ' + CELLS2.length + '</span>'
        : '<span class="tr-res ' + (a >= CELLS.length ? 'yes' : 'none') + '">' + a + ' of ' + CELLS.length + ' counted</span>';
      btn('↩ Count again', 'ghost sm tr-redo', function () { S.c = {}; S.c2 = {}; save(); ['counted', 'cA', 'cB'].forEach(function (k) { flag(box, k, false); }); draw(); msg('Counts cleared. Tap each square to count it.'); }, !a && !bb);
      tray.hidden = true;
      svg.setAttribute('aria-label', two ? 'Two panels of square tiles to count.' : 'A shape of ' + CELLS.length + ' square tiles to count.');
    }
    function countTap(pan, p) {
      var k = key(p); if (pan.store[k]) { msg('You counted that one already. It is square number ' + pan.store[k] + '.'); return; }
      var next = Object.keys(pan.store).length + 1; pan.store[k] = next; save(); pluck(HZ.C5 + next * 18); draw();
      if (next >= pan.cells.length) { msg('✓ You counted every square' + (pan.lab ? ' in Panel ' + pan.lab : '') + '. The area is <b>' + pan.cells.length + ' square units</b>.', true); flag(box, pan.fl); }
      else msg('✓ ' + next + ' so far. Keep going, one square at a time, and don\'t count any twice.', true);
    }

    /* ══ halftile ══ */
    function triPts(x, y, corner) {
      var a = { x: x, y: y }, b = { x: x + CP, y: y }, c = { x: x + CP, y: y + CP }, d = { x: x, y: y + CP };
      var m = { tl: [a, b, d], tr: [a, b, c], br: [b, c, d], bl: [a, c, d] }[corner] || [a, b, d];
      return m.map(function (q) { return q.x.toFixed(1) + ',' + q.y.toFixed(1); }).join(' ');
    }
    function drawHalf() {
      geom(cols); svg.setAttribute('viewBox', '0 0 ' + VW + ' ' + VH);
      var ox = (VW - cols * CP) / 2;
      NS('rect', { x: 8, y: 8, width: VW - 16, height: VH - 16, rx: 18, fill: '#EEF0F6', stroke: LINE, 'stroke-width': 3, 'pointer-events': 'none' }, svg);
      faintGrid(ox, cols);
      CELLS.forEach(function (p) {
        var x = CX(p.c, ox), y = CY(p.r), on = S.on['W' + key(p)];
        cellRect(x, y, on ? TESS : CREAM, on ? '#7C3A16' : NAVY, 2.5);
        var g = NS('g', { class: 'ar-cell' + (on ? ' done' : ''), 'data-k': 'W' + key(p), role: 'button', tabindex: 0, 'aria-label': on ? 'A whole tile is here. Tap to lift it.' : 'An empty whole square. Tap to lay a whole tile.' }, svg);
        NS('rect', { x: x, y: y, width: CP, height: CP, fill: 'transparent' }, g);
        tapK(g, function () { toggleH('W' + key(p)); });
      });
      HALVES.forEach(function (p) {
        var x = CX(p.c, ox), y = CY(p.r), on = S.on['H' + key(p)];
        NS('polygon', { points: triPts(x, y, p.k), fill: on ? HALF : 'rgba(124,169,140,.14)', stroke: on ? '#3F6B50' : '#8aa', 'stroke-width': 2, 'stroke-dasharray': on ? '' : '5 4', 'pointer-events': 'none' }, svg);
        var g = NS('g', { class: 'ar-cell half' + (on ? ' done' : ''), 'data-k': 'H' + key(p), role: 'button', tabindex: 0, 'aria-label': on ? 'A half tile is here. Tap to lift it.' : 'An empty half square. Tap to lay a half tile.' }, svg);
        NS('rect', { x: x, y: y, width: CP, height: CP, fill: 'transparent' }, g);
        tapK(g, function () { toggleH('H' + key(p)); });
      });
      var W = CELLS.filter(function (p) { return S.on['W' + key(p)]; }).length, H = HALVES.filter(function (p) { return S.on['H' + key(p)]; }).length;
      var areaN = W + H / 2;
      chips.innerHTML = '<span class="tr-res ' + (W === CELLS.length ? 'yes' : 'none') + '">whole tiles: ' + W + ' of ' + CELLS.length + '</span><span class="tr-res ' + (H === HALVES.length ? 'yes' : 'none') + '">half tiles: ' + H + ' of ' + HALVES.length + '</span>';
      btn('↩ Lift all the tiles', 'ghost sm tr-redo', function () { S.on = {}; save(); flag(box, 'htiled', false); draw(); msg('All the tiles are off. Start laying them again.'); }, !W && !H);
      tray.hidden = true;
      svg.setAttribute('aria-label', 'A mosaic piece with a slanted edge: ' + CELLS.length + ' whole squares and ' + HALVES.length + ' half squares.');
      if (W === CELLS.length && H === HALVES.length) { flag(box, 'htiled'); msg('✓ Covered! ' + W + ' whole tiles and ' + H + ' half tiles. Two halves make one whole, so ' + H + ' halves make ' + (H / 2) + '. The area is ' + W + ' + ' + (H / 2) + ' = <b>' + areaN + ' square units</b>.', true); }
    }
    function toggleH(k) {
      if (S.on[k]) { delete S.on[k]; save(); pluck(HZ.E4); draw(); msg('You lifted that tile off.'); return; }
      S.on[k] = 1; save(); pluck(k[0] === 'H' ? HZ.G4 : HZ.C5); draw();
      if (out.textContent.indexOf('Covered') < 0) msg('✓ Tile laid. ' + (k[0] === 'H' ? 'A half tile fills a triangle.' : 'A whole tile fills a square.'), true);
    }

    /* ══ build ══ */
    function sameAsRef() {
      var mine = Object.keys(S.on).sort(), ref = REF.map(key).sort();
      return mine.length === ref.length && mine.every(function (k, i) { return k === ref[i]; });
    }
    function drawBuild() {
      geom(cols); svg.setAttribute('viewBox', '0 0 ' + VW + ' ' + VH);
      var ox = (VW - cols * CP) / 2;
      NS('rect', { x: 8, y: 8, width: VW - 16, height: VH - 16, rx: 18, fill: '#EEF0F6', stroke: LINE, 'stroke-width': 3, 'pointer-events': 'none' }, svg);
      faintGrid(ox, cols);
      for (var r = minR; r < minR + rows; r++) for (var c = minC; c < minC + cols; c++) (function (c, r) {
        var p = { c: c, r: r }, x = CX(c, ox), y = CY(r), on = S.on[key(p)];
        if (on) { cellRect(x, y, TESS, '#7C3A16', 2.5); }
        var g = NS('g', { class: 'ar-cell' + (on ? ' done' : ''), 'data-k': key(p), role: 'button', tabindex: 0, 'aria-label': on ? 'A shaded square. Tap to clear it.' : 'An empty square. Tap to shade it.' }, svg);
        NS('rect', { x: x, y: y, width: CP, height: CP, fill: 'transparent' }, g);
        tapK(g, function () { toggleB(p); });
      })(c, r);
      var n = Object.keys(S.on).length;
      chips.innerHTML = '<span class="tr-res ' + (n === TARGET ? 'yes' : 'none') + '">' + n + ' of ' + TARGET + ' squares shaded</span>';
      btn('↩ Clear', 'ghost sm tr-redo', function () { S.on = {}; save(); flag(box, 'built', false); draw(); msg('Cleared. Tap squares to build your shape.'); }, !n);
      tray.hidden = true;
      svg.setAttribute('aria-label', 'A blank grid. Tap squares to shade a shape. ' + n + ' of ' + TARGET + ' shaded.');
      if (n === TARGET) { if (sameAsRef()) { msg('That is ' + TARGET + ' squares, but it is the same shape that was already shown. Clear a square and shade a different one so your shape looks different.'); flag(box, 'built', false); }
        else { flag(box, 'built'); msg('✓ Your shape covers ' + TARGET + ' square units too, and it is a different shape. Two different shapes can have the same area.', true); } }
      else flag(box, 'built', false);
    }
    function toggleB(p) {
      var k = key(p); if (S.on[k]) { delete S.on[k]; save(); pluck(HZ.E4); draw(); return; }
      var n = Object.keys(S.on).length;
      if (n >= TARGET) { bad('You already shaded ' + TARGET + ' squares. Clear one first if you want to move it.'); return; }
      S.on[k] = 1; save(); pluck(HZ.C5 + n * 20); draw();
      var now = Object.keys(S.on).length;
      if (now < TARGET) msg('✓ ' + now + ' of ' + TARGET + ' squares shaded.', true);
    }

    function focusKey() { var a = document.activeElement; if (!a || !svg.contains(a)) return null; return a.dataset ? a.dataset.k || '' : ''; }
    function refocus(k) { if (!k) return; var n = $$('.ar-cell', svg).filter(function (e) { return e.dataset.k === k; })[0]; if (n && n.focus) n.focus(); }
    function draw() { var k = focusKey(); sizeF(); svg.innerHTML = ''; btns.innerHTML = ''; chips.innerHTML = '';
      ({ tile: drawTile, count: drawCount, halftile: drawHalf, build: drawBuild }[DO] || drawTile)(); refocus(k); }
    onWidth(box, draw); draw();
  };
