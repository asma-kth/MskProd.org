// Scheduling: one tile for every unit of processor time. The tiles move when the rule changes.
import { scenes, sheet, type, Q, THREE, put, box, mat } from './parts.js';
import { schedule } from './models.js';

export default scenes(add => add('try-sched', { kind: 'steel', view: { x: [-18.8, 18.4], z: [-8.2, 6.6] }, el: 57, frame: [50, 200, 1396, 850] }, B => {
  const cw = 2.15, rh = 3.2, X = t => -12.6 + (t + .5) * cw, Z = r => -4 + r * rh, COL = [Q.a, Q.b, Q.hi, Q.white], N = 12;
  for (let t = 0; t <= N; t++) B.tag(String(t), X(t - .5), Z(0) - 2.5, Q.soft, 1.05); B.tag('time', X(-1.1), Z(0) - 2.5, Q.soft, 1, 'right');
  const left = COL.map((c, r) => { const p = B.add(sheet(6, 2.6)); p.position.set(X(-.5) - 3.1, .06, Z(r)); return p; }), right = COL.map((c, r) => { const p = B.add(sheet(5, 2)); p.position.set(X(N - .5) + 2.9, .06, Z(r)); return p; });
  const rail = B.field(48, { glow: .5 }), run = Array.from({ length: N }, () => B.chip({ w: cw - .14, d: 2.5, h: .7, size: 1.5 })), head = put(box(.1, .06, rh * 4, mat('#ffffff', { o: .85, uniq: 1 }), 0), 0, .8, .8); head.castShadow = false; B.add(head);
  let say = ''; B.words(() => say, 1372, 148, { size: 66, col: Q.hi, al: 'right' });
  const col = COL.map(c => new THREE.Color(c)), dark = new THREE.Color('#10141C');
  return (st, dt, age) => {
    const q = schedule(st), now = Math.min(N, age * 3.2), all = now >= N; say = all ? 'average wait ' + Math.round(q.avg * 100) / 100 : ''; head.visible = !all; head.position.x = X(now - .5);
    run.forEach((g, t) => { const r = q.line[t], on = t < now; g.go(X(t), 0, Z(r), { d: .45 }); if (!on) g.put(X(t), 0, Z(r)); g.show(on).say('ABCD'[r]).light(1, COL[r]); });
    rail.paint([st.how, st.start, Math.floor(now * 8)].join(), (i, c) => {
      const r = Math.floor(i / N), t = i % N, j = q.jobs[r], late = t >= j.at && t < j.end && q.line[t] !== r && t < now;
      c.x = X(t); c.z = Z(r); c.w = cw - .1; c.d = late ? .9 : 2.6; c.h = late ? .24 : .06; c.c.copy(late ? col[r] : dark).multiplyScalar(late ? .42 : 1);
    });
    q.jobs.forEach((j, r) => {
      left[r].paint(j.len, (g, w, h) => { type(g, j.name, .2, h / 2, 2, { col: COL[r], w: 700 }); type(g, 'needs ' + j.len, w - .1, h / 2 + .12, .95, { al: 'right', col: '#D5DAE2' }); });
      right[r].paint([j.end <= now, q.wait[r]].join(), (g, w, h) => { if (j.end <= now) type(g, 'waits ' + q.wait[r], .1, h / 2, 1.15, { col: '#F5F6F8', w: 700 }); });
    });
  };
}));
