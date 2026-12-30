// PageRank: the height of a page is its rank, and every link passes part of that rank on.
import { scenes, Q, THREE } from './parts.js';
import { PAGES, LINKS, ranks, linked } from './models.js';

export default scenes(add => add('try-rank', { kind: 'gloss', view: { x: [-13.6, 13.6], y: [0, 3], z: [-7.6, 8.6] }, el: 44, az: -7, frame: [90, 130, 1356, 850], look: { bloom: .4 } }, B => {
  const P = { A: [-9.4, -4.6], B: [9.4, -4.6], C: [9.4, 5.4], D: [-9.4, 5.4] }, up = 2.5, S = 4.8, body = B.field(4, { size: [S - .3, 1, S - .3], bev: .06, glow: .16, metal: .6 }), dim = new THREE.Color('#2A3344'), top = new THREE.Color(Q.d1);
  const cap = PAGES.map(p => B.chip({ w: S, d: S, h: .5, size: 2.5 })), high = PAGES.map(() => B.val(1, 5)), votes = B.field(LINKS.length * 2, { size: [.8, .8, .8], bev: .12, glow: 1.1 }), vote = new THREE.Color(Q.b);
  const way = LINKS.map(([a, b]) => { // the arrow stops at the edge of each page, and a pair that goes both ways is set apart
    const [ax, az] = P[a], [bx, bz] = P[b], L = Math.hypot(bx - ax, bz - az), dx = (bx - ax) / L, dz = (bz - az) / L, r = S * .5 / Math.max(Math.abs(dx), Math.abs(dz)) + .5, off = LINKS.some(l => l[0] === b && l[1] === a) ? 1.1 : 0, s = [-dz * off, dx * off];
    return { from: [ax + dx * r + s[0], az + dz * r + s[1]], to: [bx - dx * r + s[0], bz - dz * r + s[1]], key: a + b, a, pipe: B.pipe({ n: 1, w: .26, col: Q.a }), u: B.val(0, 6) };
  });
  let clock = 0;
  return (st, dt) => {
    const r = ranks(st), best = Math.max(...PAGES.map(p => r[p])), any = linked(st).length, first = PAGES.filter(p => any && best - r[p] < .005); clock += dt;
    const h = high.map((v, i) => v.to(r[PAGES[i]] * up));
    body.paint(h.map(v => v.toFixed(3)).join() + first, (i, q) => { const [x, z] = P[PAGES[i]]; q.x = x; q.z = z; q.h = h[i]; q.c.copy(first.includes(PAGES[i]) ? top : dim); });
    cap.forEach((g, i) => { const p = PAGES[i], win = first.includes(p); g.put(P[p][0], h[i], P[p][1]).say(p, r[p].toFixed(2)).light(1, win ? Q.hi : Q.a); });
    way.forEach(w => w.pipe.run([w.from, w.to], w.u.to(st[w.key] ? 1 : 0), Q.a));
    votes.paint(clock.toFixed(3) + way.map(w => w.u.v.toFixed(2)), (i, q) => { // a bigger vote comes from a page with a higher rank and fewer links
      const w = way[i >> 1], out = linked(st).filter(l => l[0] === w.a).length || 1, e = (clock * .32 + (i & 1) * .5) % 1, size = Math.sqrt(r[w.a] / out) * w.u.v * Math.sin(Math.PI * Math.min(1, Math.max(0, e))) ** .5; if (!st[w.key] || size < .05) return false;
      q.x = w.from[0] + (w.to[0] - w.from[0]) * e; q.z = w.from[1] + (w.to[1] - w.from[1]) * e; q.y = .2; q.w = q.h = q.d = size * 1.15; q.c.copy(vote);
    });
  };
}));
