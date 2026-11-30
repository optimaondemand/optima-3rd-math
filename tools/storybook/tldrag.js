// shared: drive a timeline by DRAG. Each drag = one release = one hop. off = signed minutes from the anchor to drop on.
module.exports = function (p) {
  const geom = name => p.evaluate(n => {
    const bx = document.querySelector(`[data-name="${n}"]`), svg = bx.querySelector('svg'), vb = svg.viewBox.baseVal, m = svg.getScreenCTM();
    const d = bx.dataset, t = Math.abs((+d.elapsedH || 0) * 60 + (+d.elapsedMin || 0)), span = Math.max(60, Math.ceil((t + 45) / 15) * 15), back = d.dir === 'back';
    const k = svg.querySelector('.tl-knob circle:last-child').getBoundingClientRect();
    return { a: m.a, e: m.e, f: m.f, d: m.d, W: vb.width, lo: back ? -span : 0, hi: back ? 0 : span, ky: k.y + k.height / 2, kx: k.x + k.width / 2, scrollY };
  }, name);
  return async function drag(name, off) {
    await (await p.$(`[data-name="${name}"] svg`)).scrollIntoViewIfNeeded();
    const g = await geom(name); const X = mn => 30 + (g.W - 60) * (mn - g.lo) / (g.hi - g.lo);
    const tx = g.a * X(off) + g.e;
    await p.mouse.move(g.kx, g.ky); await p.mouse.down();
    await p.mouse.move((g.kx + tx) / 2, g.ky, { steps: 4 }); await p.mouse.move(tx, g.ky, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(120);
  };
};
