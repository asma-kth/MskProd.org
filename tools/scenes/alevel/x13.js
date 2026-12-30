// Addressing modes: the same instruction finds its value in four ways.
import { scenes, sheet, type, Q, clamp, s } from './parts.js';
import { CELLS, ACC, find } from './models.js';

export default scenes(add => add('try-address', { kind: 'board', seed: 11, view: { x: [-17, 18.8], z: [-8.6, 9.4] }, el: 58, frame: [50, 104, 1396, 858] }, B => {
  const A = Object.keys(CELLS).map(Number), Z = a => -5.9 + (a - 60) * 2.5, L = -3.6, R = 7.4, mid = 2.6;
  B.tag('address', L + 1.4, -8.2, Q.soft, 1.05); B.tag('value', mid + 1.8, -8.2, Q.soft, 1.05);
  A.forEach(a => B.tag(String(a), L + 1.6, Z(a) + .05, Q.soft, 1.5));
  const cell = A.map(a => { const g = B.chip({ w: 6.6, d: 2.2, h: .55, size: 1.55, col: Q.b, text: String(CELLS[a]) }); g.put(mid + 1.4, 0, Z(a)); return g; });
  const code = B.chip({ w: 8.4, d: 2.9, h: .7, size: 1.7, col: Q.a }), index = B.chip({ w: 8.4, d: 2.3, h: .55, size: 1.35, col: Q.a }), acc = B.chip({ w: 7, d: 3.4, h: .8, size: 1.9, col: Q.a }); code.put(-12.4, 0, -4.6); index.put(-12.4, 0, -.2); acc.put(15.2, 0, .6);
  B.tag('ACC', 15.2, -2.4, Q.white, 1.5); const sum = B.add(sheet(8, 1.9)); sum.position.set(-8.3, .08, 3.4);
  const go = B.pipe({ col: Q.a }), hop = B.pipe({ col: Q.hi }), home = B.pipe({ col: Q.b }), val = B.chip({ w: 2.6, d: 1.9, h: .5, size: 1.4, col: Q.hi });
  let trips = 0; B.words(() => (trips ? s(trips, 'trip') + ' to memory' : 'no trip to memory'), 1376, 142, { size: 60, col: Q.hi, al: 'right' });
  const along = (pts, u) => { const D = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1])); let left = clamp(u) * D.reduce((a, b) => a + b, 0); for (let i = 0; i < D.length; i++) { if (left <= D[i]) { const e = left / D[i]; return pts[i].map((v, j) => v + (pts[i + 1][j] - v) * e); } left -= D[i]; } return pts[pts.length - 1]; };
  return (st, dt, age) => {
    const q = find(st), T = age * 1.15, near = q.path[0], far = q.path[q.path.length - 1], two = q.path.length > 1; trips = q.path.length;
    code.say(q.code).light(1, Q.a); index.show(st.mode === 'indexed').say('X = ' + st.x).light(1, Q.a);
    sum.visible = st.mode === 'indexed'; sum.paint([st.op, st.x].join(), (g, w, h) => type(g, `${st.op} + ${st.x} = ${st.op + st.x}`, .1, h / 2, 1.2, { col: Q.hi, w: 700 }));
    // out to memory, across to a second address, then home to the accumulator
    const from = st.mode === 'indexed' ? [[-12.4, 1], [-12.4, 2.2], [-4.6, 2.2], [-4.6, Z(near)], [L + .2, Z(near)]] : [[-8.2, -4.6], [-5.4, -4.6], [-5.4, near ? Z(near) : 0], [L + .2, near ? Z(near) : 0]];
    if (near) go.run(from, T, Q.a); else go.run([[-12.4, -3.1], [-12.4, 8.6], [15.2, 8.6], [15.2, 2.5]], T, Q.a);
    const up = two && Z(far) > Z(near) ? 1 : -1; hop.run(two ? [[R, Z(near)], [R + 1.4, Z(near)], [R + 1.4, Z(far) - up * .5], [R + .1, Z(far) - up * .5]] : [], two ? T - 1.1 : 0, Q.hi);
    const t2 = near ? T - (two ? 2.2 : 1.1) : T, back = near ? [[R, Z(far) + (two ? up * .5 : 0)], [R + 2.7, Z(far) + (two ? up * .5 : 0)], [R + 2.7, .6], [11.5, .6]] : [[-12.4, -3.1], [-12.4, 8.6], [15.2, 8.6], [15.2, 2.5]];
    if (near) home.run(back, t2, Q.b); else home.run([], 0);
    const done = t2 >= 1, p = along(back, t2); val.put(p[0], .3, p[1]).say(String(q.value)).show(t2 > 0 && !done).light(1, Q.hi);
    cell.forEach((g, i) => { const a = A[i], first = a === near && T >= 1, last = a === far && T >= (two ? 2.1 : 1); g.light(first || last ? 1 : .12, first && !last ? Q.hi : Q.b).fade(first || last ? 1 : .75); });
    acc.say(done ? String(ACC + q.value) : String(ACC), done ? `${ACC} + ${q.value}` : '').light(done ? 1 : .3, done ? Q.hi : Q.a);
  };
}));
