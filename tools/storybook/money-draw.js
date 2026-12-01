// money-draw.js — Coins & Bills pictures for the Chapter 15 videos (Learn harnesses + Warm-Up films).
// Drawn like the storybook money model (sb.js MODS.money): green bills, silver coins, copper pennies,
// a Dollars | Cents mat and a gold $1 ring. Needs a global S(tag, attrs, parent) that makes SVG nodes.
var MD = { NV: '#0E1C42', GOLD: '#B8860B', BILLG: '#2F7D4B', BILLF: '#DCEFD8', OVAL: '#BFE0BF', SIL: '#CDD2DA', SILS: '#7E8794', CU: '#C77B3B', CUS: '#8C4F1E' };
var COINR = { 25: 30, 5: 26, 10: 22, 1: 23 };
function mdOp(o) { return o == null ? 1 : o; }
// a bill, centered at (x, y); s scales it
function mBill(x, y, v, op, s) {
  s = s || 1; var w = 150 * s, h = 70 * s, g = S('g', { opacity: mdOp(op) });
  S('rect', { x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 6 * s, fill: MD.BILLF, stroke: MD.BILLG, 'stroke-width': 3 * s }, g);
  S('rect', { x: x - w / 2 + 7 * s, y: y - h / 2 + 7 * s, width: w - 14 * s, height: h - 14 * s, rx: 3 * s, fill: 'none', stroke: MD.BILLG, 'stroke-width': 1.5 * s, opacity: .6 }, g);
  S('ellipse', { cx: x, cy: y, rx: 30 * s, ry: 23 * s, fill: MD.OVAL, stroke: MD.BILLG, 'stroke-width': 2 * s }, g);
  S('text', { x: x, y: y + 9 * s, 'text-anchor': 'middle', 'font-size': 25 * s, 'font-weight': 900, fill: '#1E5A33', text: '$' + v }, g);
  S('text', { x: x - w / 2 + 12 * s, y: y - h / 2 + 20 * s, 'font-size': 13 * s, 'font-weight': 800, fill: '#1E5A33', text: String(v) }, g);
  S('text', { x: x + w / 2 - 12 * s, y: y + h / 2 - 9 * s, 'text-anchor': 'end', 'font-size': 13 * s, 'font-weight': 800, fill: '#1E5A33', text: String(v) }, g);
  return g;
}
// a coin, centered at (x, y)
function mCoin(x, y, v, op, s) {
  s = s || 1; var r = COINR[v] * s, cu = v === 1, g = S('g', { opacity: mdOp(op) });
  S('circle', { cx: x, cy: y, r: r, fill: cu ? MD.CU : MD.SIL, stroke: cu ? MD.CUS : MD.SILS, 'stroke-width': 3 * s }, g);
  S('circle', { cx: x, cy: y, r: r - 5 * s, fill: 'none', stroke: cu ? '#E3A46F' : '#EEF1F5', 'stroke-width': 1.6 * s }, g);
  S('text', { x: x, y: y + 6 * s, 'text-anchor': 'middle', 'font-size': (r > 25 * s ? 17 : 15) * s, 'font-weight': 900, fill: cu ? MD.NV : '#27303F', text: v + '¢' }, g);
  return g;
}
// one piece: bills are 100+ cents
function mPiece(x, y, v, op, s) { return v >= 100 ? mBill(x, y, v / 100, op, s) : mCoin(x, y, v, op, s); }
// the Dollars | Cents mat; returns the two zones
function mMat(x, y, w, h, op, split) {
  split = split || 0.46; var g = S('g', { opacity: mdOp(op) }), dw = w * split - 6;
  var D = { x: x, y: y, w: dw, h: h }, C = { x: x + dw + 12, y: y, w: w - dw - 12, h: h };
  [[D, 'DOLLARS', '#2F7D4B', '#1E5A33'], [C, 'CENTS', '#7E8794', '#27303F']].forEach(function (z) {
    S('rect', { x: z[0].x, y: z[0].y, width: z[0].w, height: z[0].h, rx: 14, fill: '#fff', stroke: z[2], 'stroke-width': 3 }, g);
    S('text', { x: z[0].x + 16, y: z[0].y + 28, 'font-size': 20, 'font-weight': 900, fill: z[3], text: z[1] }, g);
  });
  return { D: D, C: C };
}
// the gold ring (a $1 ring, a break ring, a next-dollar ring)
function mRing(x, y, w, h, label, full, op) {
  var g = S('g', { opacity: mdOp(op) });
  S('rect', { x: x, y: y, width: w, height: h, rx: 34, fill: full ? '#FFF6D6' : '#FFFDF5', stroke: MD.GOLD, 'stroke-width': full ? 4 : 3, 'stroke-dasharray': full ? '' : '10 7' }, g);
  if (label) S('text', { x: x + 22, y: y + 26, 'font-size': 17, 'font-weight': 900, fill: MD.GOLD, text: label }, g);
  return g;
}
// lay pieces out in a row from (x, y), centers; returns the x after the last piece
function mRow(vals, x, y, op, s, gap) {
  s = s || 1; gap = gap == null ? 10 : gap;
  vals.forEach(function (v) { var w = v >= 100 ? 150 * s : COINR[v] * 2 * s; mPiece(x + w / 2, y, v, op, s); x += w + gap; });
  return x;
}
function mLerp(a, b, k) { return a + (b - a) * k; }
// a money amount written big, with parts colored: dollars navy, dot gold, cents green
function mAmount(x, y, dollars, cents, size, op, opt) {
  opt = opt || {}; var g = S('g', { opacity: mdOp(op) }), t = S('text', { x: x, y: y, 'text-anchor': 'middle', 'font-size': size, 'font-weight': 900 }, g);
  function span(txt, col) { var e = document.createElementNS('http://www.w3.org/2000/svg', 'tspan'); e.setAttribute('fill', col); e.textContent = txt; t.appendChild(e); }
  span('$' + dollars, opt.dcol || MD.NV); span('.', opt.pcol || '#C9A227'); span(cents, opt.ccol || '#1E7A4C');
  return g;
}
// a number line with hops: marks [{x, lab, col}], hops [{a, b, lab, k}]
function mLine(x0, x1, y, marks, hops, op) {
  var g = S('g', { opacity: mdOp(op) });
  S('line', { x1: x0, y1: y, x2: x1, y2: y, stroke: '#9A8558', 'stroke-width': 4 }, g);
  marks.forEach(function (m) { if (m.op === 0) return; var mg = S('g', { opacity: m.op == null ? 1 : m.op }, g);
    S('line', { x1: m.x, y1: y - 16, x2: m.x, y2: y + 16, stroke: m.col || MD.NV, 'stroke-width': 4 }, mg);
    S('text', { x: m.x, y: y + 48, 'text-anchor': 'middle', 'font-size': 26, 'font-weight': 900, fill: m.col || MD.NV, text: m.lab }, mg); });
  hops.forEach(function (h) { var k = h.k == null ? 1 : h.k; if (k <= 0) return;
    var a = h.a, b = mLerp(h.a, h.b, k), top = y - Math.min(140, 40 + Math.abs(h.b - h.a) * 0.35);
    var mx = (h.a + h.b) / 2, d = 'M' + a + ' ' + (y - 4) + ' Q' + mx + ' ' + top + ' ' + h.b + ' ' + (y - 4);
    var full = S('path', { d: d, fill: 'none', stroke: '#6B46C1', 'stroke-width': 4 }, g), L = full.getTotalLength();
    full.setAttribute('stroke-dasharray', L * k + ' ' + L);
    if (k >= 1 && h.lab) S('text', { x: mx, y: 0.5 * (y - 4) + 0.5 * top - 14, 'text-anchor': 'middle', 'font-size': 25, 'font-weight': 900, fill: '#6B46C1', text: h.lab }, g); });
  return g;
}
