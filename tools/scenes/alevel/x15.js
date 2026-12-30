// Hashing: 256 tiles for the 256 bits of SHA-256. The pink ones changed when the message did.
import { scenes, sheet, type, fitted, Q, THREE } from './parts.js';
import { sha256, bitsOf } from './models.js';

export default scenes(add => add('try-hash', { kind: 'gloss', view: { x: [-17.6, 17.8], z: [-9.4, 7.4] }, el: 54, frame: [50, 104, 1396, 858], look: { bloom: .32 } }, B => {
  const c = .9, X = i => -17 + (i + .5) * c, Z = j => -2.4 + (j + .5) * 1.12, blue = new THREE.Color(Q.a), pink = new THREE.Color(Q.b), dark = new THREE.Color('#1B2230');
  const box = B.panel(24, 3), field = B.field(256, { size: [.78, 1, .98], bev: .06, glow: .32 }), hex = Array.from({ length: 8 }, (_, j) => { const p = B.add(sheet(5.8, 1.1)); p.position.set(14.9, .06, Z(j)); return p; });
  box.position.set(-5, .26, -7.2); B.tag('message', -16.9, -9.5, Q.soft, .95, 'left'); B.tag('256 bits', -16.9, -4, Q.soft, .95, 'left'); B.tag('in hex', 12.1, -3.5, Q.soft, .95, 'left');
  let say = ''; B.words(() => say, 1376, 142, { size: 58, col: Q.hi, al: 'right' });
  let text = null, now = '', was = '', bits = '', old = '';
  return (st, dt, age) => {
    if (st.text !== text) { text = st.text; now = sha256(text); bits = bitsOf(now); was = st.before === undefined ? '' : sha256(st.before); old = was ? bitsOf(was) : ''; }
    box.paint(text, (g, w, h) => { const t = `“${text}”`; type(g, t, w / 2, h / 2 + .05, fitted(g, t, 1.7, w - .6), { al: 'center', w: 700, col: '#F5F6F8' }); });
    const front = Math.min(34, Math.floor(age * 30)); // the new bits arrive from left to right
    const moved = old ? [...bits].filter((b, i) => b !== old[i]).length : 0; say = old && front > 32 ? moved + ' of 256 bits changed' : '';
    field.paint(now + was + front, (i, q) => {
      const x = i % 32, fresh = x < front, b = fresh ? bits[i] : old ? old[i] : '0', diff = old && fresh && bits[i] !== old[i], edge = x === front - 1;
      q.x = X(x); q.z = Z(Math.floor(i / 32)); q.h = b === '1' ? .95 : .2; q.c.copy(b === '1' ? (diff ? pink : blue) : diff ? pink : dark); if (diff && b !== '1') q.c.multiplyScalar(.3); if (edge && front < 33) q.h += .5;
    });
    hex.forEach((p, j) => p.paint([now, front > 31, was].join(), (g, w, h) => { const a = now.slice(j * 8, j * 8 + 8), z = was.slice(j * 8, j * 8 + 8); if (front > 31) [...a].forEach((ch, i) => type(g, ch, .1 + i * .7, h / 2 + .03, 1.12, { mono: true, w: 700, col: z && ch !== z[i] ? Q.b : '#D5DAE2' })); }));
  };
}));
