// Pipelining: every instruction is a row, every column is one clock cycle.
import { scenes, sheet, type, Q, put, box, mat, s } from './parts.js';
import { pipeline } from './models.js';

export default scenes(add => add('try-pipe', { kind: 'steel', view: { x: [-15.4, 16.6], z: [-10.4, 10.2] }, el: 64, frame: [50, 178, 1396, 860] }, B => {
  const cw = 2, rh = 2.7, X = c => -11.9 + c * cw, Z = r => -7.2 + r * rh, COL = [Q.a, Q.white, Q.b];
  for (let c = 0; c < 15; c++) B.tag(String(c + 1), X(c), Z(0) - 2.1, Q.soft, 1.1);
  B.tag('cycle', X(0) - 1.35, Z(0) - 2.1, Q.soft, 1, 'right');
  const beam = put(box(cw, .02, 19, mat('#ffffff', { o: .1, uniq: 1 }), 0), 0, .03, 1); beam.castShadow = false; B.add(beam);
  const rows = Array.from({ length: 7 }, (_, r) => ({ name: B.chip({ w: 1.9, d: 2, size: 1.3, bar: false, text: '' }), note: B.add(sheet(9, 1.8)), t: [0, 1, 2].map(() => B.chip({ w: cw - .18, d: rh - .36, size: 1.45, text: '' })) }));
  B.words(() => say, 1372, 142, { size: 74, col: Q.hi, al: 'right' });
  let say = '', at = 0; const pos = B.val(0, 16);
  return (st, dt, age) => {
    const q = pipeline(st), run = Math.min(q.cycles, age * 2.4), now = Math.min(q.cycles - 1, Math.floor(run)); at = run >= q.cycles ? q.cycles - 1 : now;
    say = s(now + 1, 'cycle'); beam.position.x = X(pos.to(at)); beam.visible = run < q.cycles;
    rows.forEach((row, r) => {
      const d = q.rows[r], here = d && d.at <= now; row.name.put(X(0) - 2.3, 0, Z(r)).show(here).say(d ? String(d.no) : ''); row.name.light(here && !d.dead && now < d.at + 3 && run < q.cycles, Q.white);
      const jump = d && st.jump && d.no === 2, end = d ? X(d.at + d.len) - .7 : 0;
      row.note.position.set(end + 4.5, .06, Z(r)); row.note.visible = !!d && (d.dead ? now >= 4 : !!jump && now >= d.at + 2);
      if (d) row.note.paint(d.dead, (g, w, h) => type(g, d.dead ? 'flushed' : 'branches to 9', .1, h / 2, 1.15, { col: d.dead ? Q.no : Q.hi, w: 700 }));
      row.t.forEach((t, i) => {
        const on = !!d && i < d.len && d.at + i <= now, gone = on && d.dead && now >= 4, hot = on && d.at + i === now && run < q.cycles;
        if (d) t.put(X(d.at + i), 0, Z(r)); t.show(on).say('FDE'[i]).fade(gone ? .35 : 1).fill(gone ? .8 : 0, Q.d1).light(hot || (jump && i === 2) ? 1 : .3, jump && i === 2 ? Q.hi : COL[i]);
      });
    });
  };
}));
