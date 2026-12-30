// Amdahl's law: the same job on one core and on many. The part that must run in order never gets shorter.
import { scenes, sheet, type, Q, THREE, clamp, smooth, n, s } from './parts.js';
import { speedup } from './models.js';

export default scenes(add => add('try-amdahl', { kind: 'gloss', view: { x: [-17.4, 14.6], z: [-9.4, 9.2] }, el: 56, frame: [60, 110, 1390, 800], look: { bloom: .3 } }, B => {
  const L = 21, x0 = -11, W = L + 5, D = 8.2, dark = new THREE.Color('#141924'), order = new THREE.Color(Q.b), shared = new THREE.Color(Q.a), names = [-7.6, -4.4].map(z => { const p = B.add(sheet(6.4, 2)); p.position.set(x0 - 3.7, .06, z); return p; });
  const bars = B.field(8, { glow: .34 }), field = B.field(1024, { glow: .26, rough: .35 }), wait = B.words(() => idle, 80, 838, { size: 44, col: Q.soft });
  names[0].paint('1', (g, w, h) => type(g, '1 core', w - .1, h / 2, 1.3, { al: 'right', col: '#F5F6F8', w: 700 }));
  let idle = '', big = ''; const grow = B.val(1, 7); let was = 0;
  B.words(() => big, () => { const [x, y] = B.xy(x0 + end + .8, .4, -4.4); return [x, y]; }, 0, { size: 84, col: Q.hi });
  let end = L;
  return (st, dt, age) => {
    const p = st.share / 100, serial = 1 - p, two = serial + p / st.cores, u = Math.min(1, age / 5), k = Math.log2(st.cores), nz = 2 ** Math.max(0, Math.floor((k - 1) / 2)), nx = st.cores / nz;
    names[1].paint(st.cores, (g, w, h) => type(g, s(st.cores, 'core'), w - .1, h / 2, st.cores > 99 ? 1.1 : 1.3, { al: 'right', col: '#F5F6F8', w: 700 }));
    end = two * L; const done = u >= two; big = done ? n(Math.round(speedup(st) * (speedup(st) < 10 ? 100 : 10)) / (speedup(st) < 10 ? 100 : 10)) + '×' : '';
    // each bar: what there is to do, then what is done so far
    bars.paint([st.cores, st.share, u].join(), (i, q) => {
      const row = i % 4 < 2 ? 0 : 1, par = i % 2, bright = i > 3, len = [serial, row ? p / st.cores : p][par], from = par ? serial : 0, now = bright ? clamp(u - from, 0, len) : len;
      q.w = now * L - (now === len && !par ? .08 : 0); q.x = x0 + from * L + q.w / 2; q.z = row ? -4.4 : -7.6; q.d = 2.1; q.h = bright ? .62 : .4; q.c.copy(par ? shared : order).multiplyScalar(bright ? 1 : .2);
    });
    if (was !== st.cores) { was = st.cores; grow.v = 0; } const g = grow.to(1), alone = !done && u < serial;
    idle = st.cores === 1 ? 'One core does everything' : done ? `${n(st.cores - 1)} ${st.cores === 2 ? 'core waits' : 'cores wait'} for ${Math.round(serial / two * 100)}% of the time` : alone ? `1 core works, ${n(st.cores - 1)} ${st.cores === 2 ? 'waits' : 'wait'}` : `All ${n(st.cores)} cores work`;
    field.paint([st.cores, g.toFixed(3), alone, done].join(), (i, q) => {
      if (i >= st.cores) return false; const cw = W / nx, cd = D / nz, gap = Math.min(.3, cw * .16), e = smooth(clamp(g * 1.6 - (i / st.cores) * .6));
      q.w = (cw - gap) * e; q.d = (cd - Math.min(.3, cd * .16)) * e; q.h = .5; q.x = x0 - 5 + cw * (i % nx + .5); q.z = 0 + cd * (Math.floor(i / nx) + .5);
      q.c.copy(i === 0 && (alone || done) ? order : shared).multiplyScalar(i && alone ? .1 : 1);
    });
  };
}));
