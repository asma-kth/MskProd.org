// Compiling one line: the same seven tokens become a tree, then machine instructions, then fewer instructions.
import { scenes, type, write, Q, THREE, put, box, mat } from './parts.js';
import { LINES, STAGES } from './models.js';

const ASM = ['LOAD  R1, price', 'LOAD  R2, #2', 'MUL   R2, #3', 'ADD   R1, R2', 'STORE R1, total'];
export default scenes(add => add('try-compile', { kind: 'gloss', view: { x: [-17, 17], z: [-10, 9.6] }, el: 57, frame: [50, 104, 1396, 858] }, B => {
  const src = B.panel(25, 2.7), W = [4.8, 2.2, 6, 2.2, 2.2, 2.2, 2.2], gap = .7, left = -(W.reduce((a, b) => a + b, 0) + gap * 6) / 2;
  src.position.set(0, .26, -8.5);
  const row = W.map((w, i) => [left + W.slice(0, i).reduce((a, b) => a + b, 0) + gap * i + w / 2, .8]), tree = [[-8.4, 2.4], [-3, -.6], [-1.8, 5.4], [2.4, 2.4], [4.2, 8.4], [6.8, 5.4], [9.4, 8.4]];
  const kind = i => [Q.a, Q.b, Q.a, Q.b, Q.white, Q.b, Q.white][i];
  const token = W.map((w, i) => B.chip({ w, d: 2.1, h: .6, size: 1.35, col: kind(i) })), hole = B.add(put(box(2.2, .1, 2.1, mat('#000000', { em: Q.no, emi: 1.1, uniq: 1 }), .04), row[4][0], .06, row[4][1]));
  const names = [B.chip({ w: 4.8, d: 1.9, size: 1.2 }), B.chip({ w: 4.8, d: 1.9, size: 1.2 })], table = B.mover(B.tag('symbol table', 0, 0, Q.soft, 1.15, 'right'));
  const stage = STAGES.map((s, i) => { const g = B.chip({ w: 8, d: 2.4, h: .6, size: 1.02, mono: false, text: s }); g.put(-12.45 + i * 8.3, 0, -4.7); return B.hit(g, 'stage', i + 1); });
  const link = [[1, 0], [1, 3], [3, 2], [3, 5], [5, 4], [5, 6]].map(([a, b]) => ({ a, b, p: B.pipe({ n: 1, w: .16, h: .1, y: .08, head: false, col: Q.soft }), u: B.val(0, 7) }));
  const asm = ASM.map(s => B.chip({ w: 13.4, d: 1.75, h: .5, size: 1.12, text: '' })), sum = B.words('2 * 3 = 6', () => B.xy(7.6, .4, 3.6), 0, { size: 60, col: Q.hi });
  const never = B.words('never reached', 705, 610, { size: 66, col: Q.soft, al: 'center' });
  return (st, dt, age) => {
    const l = LINES[st.line], bad = l.at > 0 && st.stage >= l.at, late = l.at > 0 && st.stage > l.at, at = bad ? l.at : st.stage, w = l.code.split(' '); if (st.line === 'gap') w.splice(4, 0, '');
    src.paint(st.line + bad, (g, W1, h) => { // the line of code, with the fault marked once it has been found
      const z = 1.5, cw = z * .6; let x = (W1 - l.code.length * cw) / 2; for (const t of l.code.split(/( )/)) { type(g, t, x, h / 2 + .06, z, { mono: true, w: 700, col: bad && t === l.bad ? Q.no : '#F5F6F8' }); x += t.length * cw; }
    });
    stage.forEach((g, i) => { const k = i + 1, stop = l.at === k && st.stage >= k; g.light(k === st.stage && !late ? 1 : k < st.stage && !bad ? .4 : .15, stop ? Q.no : Q.a).fill(stop ? 1 : 0, Q.d1).fade(l.at && k > l.at && st.stage >= l.at ? .3 : 1); });
    const flat = at === 1 || st.line === 'gap', shown = at < 3 && !late, start = st.stage === 1 && age < .02;
    token.forEach((g, i) => {
      const [x, z] = flat ? row[i] : tree[i], wrong = bad && w[i] === l.bad; g.say(w[i]).show(shown && !!w[i]);
      if (start) g.put(row[i][0] * .8, 0, -8.5); g.go(x, wrong ? .9 : 0, z, { d: .7, arc: 1.4, wait: i * .09 });
      g.light(1, wrong ? Q.no : kind(i)).fill(wrong ? 1 : 0, Q.d1);
    });
    hole.visible = shown && bad && st.line === 'gap'; never.v = +late;
    const known = at === 1; names.forEach((g, i) => g.put(-2.6 + i * 5.3, 0, 5.6).say([w[0], w[2][0] === '"' ? '' : w[2]][i]).light(.7, Q.a).show(known && !bad && (age > .9 + i * .2) && (i === 0 || w[2][0] !== '"')));
    table.put(-5.6, .05, 5.7).show(known && !bad && age > .7);
    link.forEach(({ a, b, p, u }, i) => { const on = shown && !flat && age > .75 + i * .08; u.to(on ? 1 : 0); p.run([tree[a], tree[b]], u.v, bad ? Q.dim : Q.soft); });
    const less = at === 4 && age > .9; // two instructions go, because the compiler can do that sum itself
    asm.forEach((g, i) => {
      const gone = at === 4 && (i === 1 || i === 2), to = less ? [1.2, 3.35, 3.35, 3.35, 5.5][i] : -.6 + i * 2.12;
      g.say(i === 3 && less ? 'ADD   R1, #6' : ASM[i], '', { al: 'left' }).show((at === 3 && age > .15 + i * .22) || (at === 4 && !(gone && less))); if (at !== 4) g.put(0, 0, to); else g.go(0, 0, to, { d: .6 });
      g.light(i === 3 && less ? 1 : .55, i === 3 && less ? Q.hi : gone ? Q.no : Q.a).fill(gone ? 1 : 0, Q.d1);
    });
    sum.v = less ? 1 : 0;
  };
}));
