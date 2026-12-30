// A query on six rows: the ones that pass come up in order, the rest step aside, and only the chosen fields stay.
import { scenes, type, fitted, Q } from './parts.js';
import { STUDENTS, FIELDS, query } from './models.js';

export default scenes(add => add('try-sql', { kind: 'steel', view: { x: [-17.4, 17.2], z: [-8.6, 8.8] }, el: 58, frame: [50, 104, 1396, 858] }, B => {
  const W = [6, 3.7, 4.1], X = [4.6, 9.75, 13.95], near = [4.6, 9.75, 9.95], rh = 2.02, Z = r => -5.4 + r * rh, code = B.panel(16.4, 13.6); code.position.set(-9.2, .26, .1);
  const head = FIELDS.map((f, i) => { const g = B.chip({ w: W[i], d: 1.8, h: .4, size: 1.2, mono: false, col: Q.b, text: f }); g.put(X[i], 0, Z(-1) - .1); return g; });
  const cell = STUDENTS.map(r => r.map((v, i) => B.chip({ w: W[i], d: 1.8, h: .55, size: 1.3, mono: i > 0, text: String(v) })));
  return (st, dt, age) => {
    const q = query(st), lines = q.sql.flatMap(l => l.split(/ (?=(?:AND|OR) )/).map((t, i) => (i ? '  ' : '') + t));
    code.paint(lines.join('|'), (g, w, h) => {
      const z = Math.min(...lines.map(l => fitted(g, l, 1.32, w - 1.2, { mono: true }))), cw = z * .6; lines.forEach((l, i) => { let x = .6; const y = h / 2 + (i - (lines.length - 1) / 2) * 2.1; for (const t of l.split(/( )/)) { type(g, t, x, y, z, { mono: true, w: 700, col: /^(SELECT|FROM|WHERE|AND|OR|ORDER|BY|DESC|ASC)$/.test(t) ? Q.b : '#F5F6F8' }); x += t.length * cw; } });
    });
    const at = q.fields.includes(1) ? X : near; head.forEach((g, i) => g.go(at[i], 0, Z(-1) - .1).show(q.fields.includes(i)).light(.8, Q.b));
    const out = STUDENTS.map((r, i) => i).filter(i => !q.rows.includes(i));
    cell.forEach((row, r) => {
      const k = q.rows.indexOf(r), inn = k >= 0, z = inn ? Z(k) : Z(q.rows.length + out.indexOf(r)) + .75;
      row.forEach((g, i) => g.go(at[i], 0, z, { d: .7, arc: inn ? 1.2 : 0, wait: inn ? k * .1 : 0 }).show(q.fields.includes(i)).light(inn ? .9 : 0, Q.a).fade(inn ? 1 : .22));
    });
  };
}));
