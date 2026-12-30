// Testing a rule: one swim time goes in, and the answer is compared with what should have happened.
import { scenes, sheet, type, Q, THREE, put, box, mat, clamp } from './parts.js';
import { trial, RULES } from './models.js';

export default scenes(add => add('try-trial', { kind: 'gloss', view: { x: [-17.2, 17.2], z: [-9.2, 9.4] }, el: 57, frame: [50, 104, 1396, 858] }, B => {
  const X = t => -15.6 + t * .156, code = B.panel(31, 3), glow = mat('#000000', { em: Q.b, emi: .55, uniq: 1 }); code.position.set(0, .26, -7.6);
  B.add(put(box(33, .12, 2.6, new THREE.MeshStandardMaterial({ color: '#151923', roughness: .5, metalness: .5 }), .04), 0, .06, .2)); B.add(put(box(X(180) - X(44), .1, 2.6, glow, .04), (X(44) + X(180)) / 2, .1, .2));
  for (const t of [0, 44, 180]) B.tag(t + ' s', X(t), 2.6, t ? Q.white : Q.soft, t ? 1.3 : 1.05); B.tag('allowed', (X(44) + X(180)) / 2, 2.6, Q.b, 1.2);
  const swim = B.chip({ w: 5, d: 2.3, h: .7, size: 1.5, col: Q.hi }), pin = B.add(put(box(.14, .14, 2.8, mat('#000000', { em: Q.hi, emi: 1.6, uniq: 1 }), 0), 0, .2, .2)), out = [['should be', -10.6], ['is', 0], ['test', 10.6]].map(([s, x]) => { B.tag(s, x, 4.75, Q.soft, 1.1); const g = B.chip({ w: 9.8, d: 2.7, h: .6, size: 1.4, mono: false }); g.put(x, 0, 7.2); return g; });
  return (st, dt, age) => {
    const q = trial(st), num = typeof st.v === 'number', x = num ? X(st.v) : 0, shown = age > .9;
    code.paint(st.rule, (g, w, h) => { let c = .6; const t = `valid = ${RULES[st.rule]}`, z = 1.32; c = (w - t.length * z * .6) / 2; for (const word of t.split(/( )/)) { type(g, word, c, h / 2 + .06, z, { mono: true, w: 700, col: /^(and|or)$/.test(word) ? Q.a : '#F5F6F8' }); c += word.length * z * .6; } });
    if (age < .02 && !B.jump) swim.put(x, 5, -3.4); swim.say(num ? String(st.v) : '"fast"').go(num ? clamp(x, -13.6, 13.6) : 0, 0, -3, { d: .5 }).light(1, Q.hi); pin.visible = num && age > .45; pin.position.x = x;
    const word = v => (v ? 'accepted' : 'rejected');
    out[0].say(word(q.want)).light(.5, Q.white).show(1); out[1].say(shown ? word(q.got) : '…').light(shown ? 1 : .2, q.pass ? Q.b : Q.no); out[2].say(shown ? (q.pass ? 'passed' : 'failed') : '…').light(shown ? 1 : .2, q.pass ? Q.b : Q.no).fill(shown && !q.pass ? 1 : 0, '#8A1230');
  };
}));
