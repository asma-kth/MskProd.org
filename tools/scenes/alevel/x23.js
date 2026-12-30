// A hash table with ten slots: the newest key drops where key MOD 10 says, then deals with a collision.
import { scenes, sheet, type, Q, clamp, smooth } from './parts.js';
import { SLOTS, hashed } from './models.js';

const KEYS = [24, 67, 38, 47, 90, 14, 57, 81];
export default scenes(add => add('try-hashtable', { kind: 'steel', view: { x: [-17.2, 17.2], z: [-9.4, 9.2] }, el: 57, frame: [50, 104, 1396, 858] }, B => {
  const X = i => (i - 4.5) * 3.42, z0 = .4, D = 3.1, box = B.panel(15.5, 2.9); box.position.set(-9.4, .26, -7.6);
  for (let i = 0; i < SLOTS; i++) { B.slot(X(i), z0, 3.16, 2.5); B.tag(String(i), X(i), z0 - 2.15, Q.white, 1.35); }
  const key = KEYS.map(k => B.chip({ w: 3, d: 2.3, h: .65, size: 1.6, col: Q.a, text: String(k) })), link = KEYS.map(() => B.pipe({ n: 1, w: .2, col: Q.b })), walk = [0, 1].map(() => B.pipe({ w: .2, col: Q.b })); let n = 0;
  B.words(() => 'load factor ' + n / SLOTS, 1376, 142, { size: 54, col: Q.white, al: 'right' });
  return (st, dt, age) => {
    const { log } = hashed(st.keys, st.how), last = log[log.length - 1]; n = log.length;
    box.paint(last ? last.key : 0, (g, w, h) => type(g, last ? `${last.key} MOD 10 = ${last.h}` : 'key MOD 10', w / 2, h / 2 + .05, 1.5, { al: 'center', mono: true, w: 700, col: last ? Q.hi : '#F5F6F8' }));
    // the slots it tried, when it had to look further along
    const far = last && st.how === 'probe' && !st.again && last.tried.length > 1, z = z0 + 2.7, up = z0 + 1.35, wrap = far && last.at < last.h, hop = far ? clamp((age - .75) / ((last.tried.length - 1) * .5)) : 0;
    walk[0].run(far ? [[X(last.h), up], [X(last.h), z], ...(wrap ? [[X(9) + 1.9, z]] : [[X(last.at), z], [X(last.at), up]])] : [], wrap ? hop * 2 : hop); walk[1].run(wrap ? [[X(0) - 1.9, z], [X(last.at), z], [X(last.at), up]] : [], wrap ? hop * 2 - 1 : 0);
    KEYS.forEach((k, i) => {
      const q = log.find(l => l.key === k), g = key[i]; g.show(!!q); link[i].run([], 0); if (!q) return;
      const deep = st.how === 'chain' ? q.deep : 0, end = [X(q.at), z0 + deep * D], fresh = q === last && !st.again && age < 1.2 + q.tried.length * .5;
      if (fresh) { // from the hash function to its own slot, then from slot to slot while they are taken
        const stops = [[-9.4, -7.6], ...(st.how === 'probe' ? q.tried.map(s => [X(s), z0]) : [[X(q.h), z0], ...(deep ? [end] : [])])], t = Math.max(0, age - .25) / .5, j = Math.min(stops.length - 1, Math.floor(t)), e = j === stops.length - 1 ? 1 : smooth(clamp(t - j)), a = stops[j], b = stops[Math.min(j + 1, stops.length - 1)], done = j >= stops.length - 1;
        g.put(a[0] + (b[0] - a[0]) * e, (done ? 0 : .9 + Math.sin(Math.PI * e) * 1.8), a[1] + (b[1] - a[1]) * e);
      } else g.go(end[0], 0, end[1], { d: .5, arc: 1 });
      const hit = q.tried.length > 1 || (st.how === 'chain' && q.deep > 0); g.light(q === last ? 1 : .55, q === last ? Q.hi : hit ? Q.b : Q.a);
      if (deep && !(fresh && age < 1.3)) link[i].run([[end[0], end[1] - D + 1.2], [end[0], end[1] - 1.2]], 1, Q.b);
    });
  };
}));
