// Eight switches that make a binary number.
import { THREE, C, put, grp, box, mat, label } from 'studio/kit.js';
import * as P from 'studio/props.js';
import { byte, bin8 } from '../models.js';

export default function (k, X) {
  const g = X.world('bits', { mood: 'lab', floor: '#123F47' }), V = [128, 64, 32, 16, 8, 4, 2, 1];
  g.add(put(box(19.4, 9.4, .5, mat('#17515C', { rough: .6 }), .3), 0, 5, -.6));
  const u = V.map((v, i) => {
    const x = (i - 3.5) * 2.2 + (i < 4 ? -.3 : .3), s = P.wallSwitch(.62), b = P.lightBulb(.62), l = X.tag(g, String(v), [x, 9, .1], { h: .72, bg: '#0E2B34', color: '#FFE3A6', face: false }), d = X.screen(1.4, 1.5);
    b.rotation.z = Math.PI; b.position.set(x, 6.6, .3); b.children[0].children[0]; s.position.set(x, 2.2, 0); d.position.set(x, 4.4, .1); g.add(s, b, d); X.hit('bits', s, 'b' + v); X.hit('bits', b, 'b' + v);
    k.track(b, 'on'); return { v, s, b, d, e: X.glide(0, 14) };
  });
  const out = X.screen(9, 1.9); out.position.set(0, 11.1, 0); g.add(out);
  X.beat('bits', 'bits', .6, { t: [0, 6, 0], az: 0, el: 5, d: 26.5 });
  X.live('bits', (st, dt) => {
    u.forEach(q => { const on = !!st['b' + q.v], e = q.e.to(on ? 1 : 0, dt); q.s.r.rotation.x = -.13 + .26 * e; q.b.on = e; q.d.words(on ? '1' : '0', on ? '#FFC857' : '#8FB7BD'); });
    const v = byte(st); out.words(v + '  =  ' + v.toString(16).toUpperCase().padStart(2, '0') + ' hex', '#FDFAF0', '#0E2B34');
  });
}
