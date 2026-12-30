// Factorial: every call puts a frame on the stack. The answers come back down, or the stack runs out of room.
import { scenes, sheet, type, Q, THREE, put, box, mat, O, n, clamp, smooth } from './parts.js';
import { calls, FRAMES } from './models.js';

export default scenes(add => add('try-factorial', { kind: 'gloss', view: { x: [-13, 13], y: [-.4, 17.6], z: [0, 2] }, el: 9, az: -5, frame: [60, 84, 1390, 866], look: { dof: .08 } }, B => {
  const h = 1.72, W = 21, D = 5, Y = i => .7 + i * h, base = B.add(put(box(W + 2.4, .6, D + 1.4, O.alu('#4A515D'), .1), 0, .3, 0)), top = B.add(put(box(W + 3.2, .12, .12, mat('#000000', { em: Q.no, emi: 1.4, uniq: 1 }), .02), 0, Y(FRAMES) + .12, D / 2 + .1)); base.receiveShadow = true;
  const edge = Array.from({ length: FRAMES }, () => mat('#000000', { em: Q.a, emi: .4, uniq: 1 })), frame = edge.map((m, i) => { // one frame: a slab with its call written on the front
    const g = new THREE.Group(), s = sheet(W - .4, h - .36, { px: 70, up: true }); g.add(put(box(W, h - .16, D, O.alu('#4A515D'), .1), 0, h / 2, 0), put(box(W - .3, h - .42, .06, O.inkMat(), .02), 0, h / 2, D / 2), put(s, 0, h / 2, D / 2 + .05), put(box(.16, h - .42, .08, m, 0), -W / 2 + .16, h / 2, D / 2 + .02)); B.add(g); B.mover(g); g.s = s; g.on = B.val(0, 10); return g;
  });
  let say = '', col = Q.hi; const big = B.words(() => say, 1376, 136, { size: 58, col: Q.hi, al: 'right' });
  return (st, dt, age) => {
    const q = calls(st), k = q.frames.length, T = Math.max(0, age - .15) / .38, up = Math.min(k, Math.floor(T) + 1), back = q.ok ? T - k - .6 : -1; // up: frames so far. back: answers so far
    let value = 1; const got = [...q.frames].reverse().map(v => (value *= Math.max(v, 1))).reverse();
    frame.forEach((g, i) => {
      const v = q.frames[i], here = i < up && i < k, r = k - 1 - i, home = i < k && q.ok && back >= r; if (!here) g.put(0, Y(i) + 5, 0); else g.go(0, Y(i), 0, { d: .3 }); g.show(here);
      const stop = q.ok && i === k - 1, now = !q.ok ? up === FRAMES && T > FRAMES : (up === i + 1 && back < 0) || (home && back < r + 1);
      g.s.paint([v, home, stop, st.base, now].join(), (c, w, hh) => { const z = 1.02; type(c, `factorial(${v})`, .45, hh / 2 + .04, z, { mono: true, w: 700, col: now ? (q.ok ? Q.hi : Q.no) : '#F5F6F8' }); type(c, home ? `${stop ? `n ${st.base} 1: ` : ''}returns ${n(got[i])}` : stop ? 'base case' : `${v} * factorial(${v - 1})`, w - .3, hh / 2 + .04, z * .94, { mono: true, w: 700, al: 'right', col: home ? Q.b : '#AEB6C3' }); });
      const o = g.on.to(now || home ? 1 : .2); edge[i].emissive.set(!q.ok && T > FRAMES ? Q.no : home ? Q.b : Q.a); edge[i].emissiveIntensity = .4 + 1.8 * o;
    });
    const over = !q.ok && T > FRAMES; top.material.emissiveIntensity = over ? 1.6 : .25;
    big.col.set(over ? Q.no : Q.hi); say = over ? 'stack overflow' : q.ok && back >= k - 1 ? `= ${n(q.value)}` : '';
  };
}));
