// shared: drive a Coins & Bills (money) model by DRAG. from: 'pile' | 'tray' | 'd' | 'c' | 'r0'; pick: index in that place, or a value (v:25)
module.exports = function (p) {
  async function where(name, from, pick, to) {
    return p.evaluate(({ name, from, pick, to }) => {
      const bx = document.querySelector(`[data-name="${name}"]`), svg = bx.querySelector('svg');
      const ps = [...svg.querySelectorAll('.mn-p')];
      const zr = sel => svg.querySelector(sel).getBoundingClientRect();
      const D = zr('.mn-d rect'), C = zr('.mn-c rect'), T = zr('.mn-pile rect, .mn-tray rect'), RG = [...svg.querySelectorAll('.mn-ring rect')].map(r => r.getBoundingClientRect());
      const inR = (r, b) => b.x + b.width / 2 >= r.x && b.x + b.width / 2 <= r.x + r.width && b.y + b.height / 2 >= r.y && b.y + b.height / 2 <= r.y + r.height;
      const area = from === 'pile' || from === 'tray' ? T : from === 'd' ? D : from === 'c' ? C : RG[+from.slice(1)];
      let cand = ps.filter(g => inR(area, g.getBoundingClientRect()));
      if (from === 'c') cand = cand.filter(g => !RG.some(r => inR(r, g.getBoundingClientRect())));
      if (typeof pick === 'string' && pick.startsWith('v:')) cand = cand.filter(g => g.getAttribute('data-v') === pick.slice(2)), pick = 0;
      const g = cand[pick]; if (!g) return null; const b = g.getBoundingClientRect();
      const tz = to === 'd' ? D : to === 'c' ? C : to === 'pile' || to === 'tray' ? T : RG[+to.slice(1)];
      // drop low-right in a side (rings sit top-left of Cents), centre of a ring
      const tx = to[0] === 'r' ? tz.x + tz.width / 2 : tz.x + tz.width - 14, ty = to[0] === 'r' ? tz.y + tz.height - 10 : tz.y + tz.height - 10;
      return { x: b.x + b.width / 2, y: b.y + b.height / 2, tx, ty };
    }, { name, from, pick, to });
  }
  return async function mdrag(name, from, pick, to) {
    await (await p.$(`[data-name="${name}"] svg`)).scrollIntoViewIfNeeded();
    const w = await where(name, from, pick, to); if (!w) throw new Error(`no piece ${name} ${from} ${pick}`);
    await p.mouse.move(w.x, w.y); await p.mouse.down(); await p.mouse.move((w.x + w.tx) / 2, (w.y + w.ty) / 2, { steps: 4 }); await p.mouse.move(w.tx, w.ty, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(60);
  };
};
