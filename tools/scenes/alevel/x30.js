// Big O as time: six columns on a scale where every line is a thousand times more.
import { scenes, sheet, type, fitted, Q, THREE, put, box, mat, n, O } from './parts.js';
import { ORDERS, seconds, duration } from './models.js';

export default scenes(add => add('try-growth', { kind: 'gloss', view: { x: [-17.6, 17], y: [0, 16.7], z: [0, 4] }, el: 12, az: -5, frame: [50, 96, 1396, 862], look: { bloom: .36, dof: .06 } }, B => {
  const dark = new THREE.MeshStandardMaterial({ color: '#0C0F16', roughness: .6, metalness: .3 }), k = .46, foot = 1.5, Y = t => foot + Math.max(.12, (Math.log10(t) + 9.4) * k), top = 14.7, X = i => -10 + i * 5.1, lines = [[1e-6, 'a millionth of a second'], [1e-3, 'a thousandth'], [1, '1 second'], [86400, '1 day'], [3.15576e10, '1,000 years'], [4.35e17, 'age of the universe']];
  const wall = B.add(put(box(36.4, top + 1.4, .3, dark, .05), 0, (top + 1.4) / 2, -2.6)); wall.receiveShadow = true; B.add(put(box(31.4, foot, 3.8, O.alu('#2C323D'), .06), X(2.5), foot / 2, .1));
  for (const [t, s] of lines) { const l = B.add(put(box(35.8, .035, .05, mat('#8D96A6', { em: '#8D96A6', emi: .35, uniq: 1 }), 0), 0, Y(t), -2.4)); l.castShadow = false; const w = B.tag(s, -17.5, -2.3, Q.soft, .86, 'left', { up: 1 }); w.position.y = Y(t) + .56; w.rotation.x = 0; }
  const bar = B.field(6, { size: [3.1, 1, 3.1], glow: .3, metal: .5 }), high = ORDERS.map(() => B.val(foot, 5)), col = [Q.b, Q.b, Q.b, Q.b, Q.a, Q.no].map(c => new THREE.Color(c)); ORDERS.forEach((o, i) => { const w = B.tag(o[0], X(i), 2.06, Q.white, 1, 'center', { up: 1 }); w.position.y = foot / 2; w.rotation.x = 0; });
  let size = 50; B.words(() => 'n = ' + n(size), 1376, 136, { size: 62, col: Q.hi, al: 'right' });
  const time = ORDERS.map((o, i) => { const s = sheet(5, 1.5, { px: 80, up: true }); B.add(s); return s; });
  return st => {
    size = st.size; const h = high.map((v, i) => { const t = seconds(i, st.size); return v.to(t > 4.35e17 ? top + 1.6 : Y(t)); });
    bar.paint(h.map(v => v.toFixed(3)).join(), (i, q) => { q.x = X(i); q.y = foot; q.h = h[i] - foot; q.c.copy(col[i]); });
    time.forEach((s, i) => { const t = duration(seconds(i, st.size)), over = t === 'never'; s.position.set(X(i), over ? h[i] - 1.1 : h[i] + 1.15, over ? 1.62 : 1.2); s.paint(t, (g, w, hh) => type(g, t, w / 2, hh / 2, fitted(g, t, 1.1, w - .1), { al: 'center', w: 700, col: over ? '#fff' : Q.white })); });
  };
}));
