// Fifteen boxes in order: look for a number one look at a time.
import { C, put, grp, box, mat, ball } from 'studio/kit.js';
import * as P from 'studio/props.js';
import { LIST, look } from '../models.js';

export default function (k, X) {
  const g = X.world('find', { mood: 'day', floor: '#CFE6E4' });
  const u = LIST.map((v, i) => { const m = mat('#CE9560', { uniq: 1, rough: .8 }), b = box(1.2, 2.4, 1.3, m, .08), lid = box(1.24, .16, 1.38, mat('#A8713F', { rough: .8 }), .04), f = X.screen(1.14, 1.14), o = grp(put(b, 0, 1.2, 0), put(f, 0, 1.25, .67)), h = grp(put(lid, 0, 0, .66)); h.position.set(0, 2.46, -.66); o.add(h); o.position.set((i - 7) * 1.34, 0, 0); g.add(o); return { v, o, m, h, f, e: X.glide(0), d: X.glide(0) }; });
  const sign = X.screen(8, 1.7); sign.position.set(0, 8.4, -.6); g.add(sign);
  const mag = P.magnifier(1.3), star = P.star(1.1), mx = X.glide(0, 7); mag.position.set(0, 4.6, 1.2); g.add(mag, star); k.face(star);
  X.beat('find', 'find', .6, { t: [0, 3.4, 0], az: 0, el: 15, d: 28.5 });
  X.live('find', (st, dt) => {
    const q = look(st); sign.words((st.how === 'binary' ? 'Binary' : 'Linear') + ': find ' + st.goal, '#FFFFFF', '#0E4B52');
    u.forEach((b, i) => { const seen = q.seen.includes(i), gone = st.how === 'binary' ? i < q.lo || i > q.hi || (seen && !(q.found && i === q.at)) : i < q.at || (i === q.at && !q.found); const out = st.looks > 0 && gone && !(i === q.at); const e = b.e.to(seen ? 1 : 0, dt), d = b.d.to(out ? 1 : 0, dt); b.h.rotation.x = -1.9 * e; b.o.position.y = -.5 * d; b.m.color.set(q.found && i === q.at ? '#3DB58A' : i === q.at ? '#FFC857' : out ? '#B9B3A6' : '#CE9560'); b.f.words(seen ? String(b.v) : '?', '#3A2412'); });
    mag.visible = q.at >= 0; if (q.at >= 0) mag.position.x = mx.to(u[q.at].o.position.x + .5, dt); star.visible = q.found; if (q.found) star.position.set(u[q.at].o.position.x, 6.4, 0);
  });
}
