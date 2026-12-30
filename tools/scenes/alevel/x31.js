// Four sorts on the same list. They all make comparisons at the same speed, so the shortest count wins.
import { scenes, sheet, type, Q, THREE, n } from './parts.js';
import { race, listOf, ITEMS } from './models.js';

export default scenes(add => add('try-race', { kind: 'gloss', view: { x: [-17, 17], y: [0, 3], z: [-7.6, 8.8] }, el: 40, az: -5, frame: [50, 104, 1396, 862], look: { bloom: .3 } }, B => {
  const s = .46, x0 = [-16.6, 1.6], z0 = [-4.4, 4.6], field = B.field(ITEMS * 4, { size: [s * .82, 1, 1.5], glow: .3 }), done = new THREE.Color(Q.b), work = new THREE.Color(Q.a), hot = new THREE.Color(Q.hi), c = new THREE.Color();
  const label = [0, 1, 2, 3].map(i => { const p = B.add(sheet(15, 1.8, { px: 80 })); p.position.set(x0[i % 2] + 7.4, .06, z0[i >> 1] + 2.1); return p; });
  B.words('comparisons', 1376, 142, { size: 48, col: Q.soft, al: 'right' });
  let key = '', at = null, list = null, run = null;
  return (st, dt, age) => {
    if (key !== st.kind + st.pivot) { key = st.kind + st.pivot; run = race(st); at = null; }
    const made = Math.floor(age * 85); // comparisons so far
    if (!at || made < at) { list = run.map(() => listOf(st.kind)); run.forEach(r => { r.next = 0; r.hot = -1; }); }
    if (at !== made) run.forEach((r, k) => { r.hot = -1; while (r.next < r.w.length && r.w[r.next][0] <= made) { const [, i, v] = r.w[r.next++]; list[k][i] = v; r.hot = i; } if (made >= r.count) { while (r.next < r.w.length) { const [, i, v] = r.w[r.next++]; list[k][i] = v; } r.hot = -1; } });
    at = made; const best = Math.min(...run.map(r => r.count));
    field.paint(key + Math.min(made, 600), (i, q) => { const k = i >> 5, j = i % ITEMS, r = run[k], v = list[k][j]; q.x = x0[k % 2] + (j + .5) * s; q.z = z0[k >> 1]; q.h = .15 + v / ITEMS * 3.4; q.c.copy(j === r.hot ? hot : made >= r.count ? done : work); if (j !== r.hot) q.c.multiplyScalar(.55 + .45 * v / ITEMS); });
    label.forEach((p, k) => { const r = run[k], end = made >= r.count; p.paint([key, k, Math.min(made, r.count)].join(), (g, w, h) => { type(g, r.name + (k === 3 ? 'sort' : ' sort'), .1, h / 2, 1.25, { w: 700, col: '#F5F6F8' }); type(g, n(Math.min(made, r.count)), w - .2, h / 2, 1.35, { al: 'right', w: 700, col: end && r.count === best ? Q.hi : end ? Q.b : '#C3C9D3' }); }); });
  };
}));
