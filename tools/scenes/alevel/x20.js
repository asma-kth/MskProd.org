// Floating point: tap the ten bits, and the exponent moves the binary point.
import { scenes, type, Q, THREE, put, mat, clamp } from './parts.js';
import { float } from './models.js';

export default scenes(add => add('try-float', { kind: 'gloss', view: { x: [-16.6, 16.6], z: [-9.6, 8.6] }, el: 56, frame: [50, 120, 1396, 858] }, B => {
  const M = [0, 1, 2, 3, 4, 5].map(i => -14.6 + i * 2.75), E = [0, 1, 2, 3].map(i => 5.4 + i * 2.75), z1 = -4.4, z2 = 4.6, step = 2.24;
  const bit = [...M.map((x, i) => ['m' + i, x, Q.a]), ...E.map((x, i) => ['e' + i, x, Q.b])].map(([key, x, col]) => { const g = B.chip({ w: 2.5, d: 2.9, h: .7, size: 1.9, col }); g.put(x, 0, z1); g.key = key; return B.hit(g, key); });
  B.tag('mantissa', M[0] - 1.2, z1 - 3.1, Q.a, 1.35, 'left'); B.tag('exponent', E[0] - 1.2, z1 - 3.1, Q.b, 1.35, 'left');
  ['−1', '1/2', '1/4', '1/8', '1/16', '1/32'].forEach((s, i) => B.tag(s, M[i], z1 + 2.3, Q.soft, .95)); ['−8', '4', '2', '1'].forEach((s, i) => B.tag(s, E[i], z1 + 2.3, Q.soft, .95));
  const dot = () => { const m = new THREE.Mesh(new THREE.SphereGeometry(.3, 24, 16), mat('#000000', { em: Q.hi, emi: 1.5, uniq: 1 })); B.add(m); return m; };
  put(dot(), (M[0] + M[1]) / 2, .75, z1 + 1.1); const point = dot(), digit = Array.from({ length: 14 }, () => B.chip({ w: 2.04, d: 2.5, h: .6, size: 1.6 }));
  let say = '', norm = ''; B.words(() => say, 1376, 142, { size: 74, col: Q.hi, al: 'right' }); const tell = B.words(() => norm, 76, 142, { size: 46, col: Q.white }), mid = B.val(0, 9);
  return (st, dt, age) => {
    const q = float(st), n = q.d.length, X = i => (i - (n - 1) / 2) * step, hops = Math.abs(q.exp), done = hops ? clamp((age - .25) / (hops * .28)) : 1;
    bit.forEach((g, i) => { const v = (i < 6 ? q.m[i] : q.e[i - 6]); g.say(String(v)).light(v ? 1 : .12); });
    digit.forEach((g, i) => { const k = i - q.left, own = k >= 0 && k < 6; g.show(i < n); if (i < n) g.go(X(i), 0, z2, { d: .3 }).say(String(q.d[i])).light(own ? .8 : 0, Q.a).fade(own ? 1 : .55); });
    // the point starts after the first bit and hops one place at a time
    const at = q.left + 1 + q.exp * done, u = (q.exp * done) % 1, lift = done < 1 ? Math.abs(Math.sin(Math.PI * u)) : 0; point.position.set(mid.to(X(0) + (at - .5) * step), .66 + lift * .9, z2 + .95);
    say = done >= 1 ? '= ' + q.value.toLocaleString('en-GB', { maximumFractionDigits: 13 }).replace('-', '−') : ''; norm = !q.man ? 'zero' : q.normal ? 'normalised' : 'not normalised'; tell.col.set(q.normal || !q.man ? Q.white : Q.b);
  };
}));
