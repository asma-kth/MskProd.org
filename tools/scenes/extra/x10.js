// A sound wave being sampled: choose how often, and how exactly.
import { C, put, box, mat, tube, curve } from 'studio/kit.js';
import * as P from 'studio/props.js';

export default function (k, X) {
  const g = X.world('wave', { mood: 'lab', floor: '#123F47' }), W = 13, H = 7, st3 = P.samples(k, { W, H, D: 1.6, st: { lv: 3, bits: 2 } }); g.add(put(box(W + 1, .6, 3, mat('#1C5C66', { rough: .6 }), .12), 0, .3, 0), put(st3, 0, .62, 0));
  g.add(put(P.waveTube({ W, H, r: .11 }), 0, .62, 1.05));
  X.tag(g, 'time', [W / 2 - .4, .5, 2.6], { h: .62 }); X.tag(g, 'height', [-W / 2 + .4, H + 1.4, 0], { h: .62 });
  const a = X.glide(3, 5), b = X.glide(2, 5), now = { a: 3, b: 2 };
  // the columns are drawn by an earlier hook, so the glide is written to the scene's own values one frame ahead
  X.beat('wavelab', 'wave', .6, { t: [0, 4.2, 0], az: -12, el: 13, d: 26 }, B => { B.set(st3.st, { lv: 3, bits: 2 }, 0); });
  k.idle((c, T, beat) => { if (beat.id !== 'wavelab') return; st3.st.lv = now.a; st3.st.bits = now.b; });
  X.live('wavelab', (st, dt) => { now.a = a.to(Math.log2(st.rate), dt); const bits = st.bits || 4; now.b = b.to(bits, dt); if (k.snap) { now.a = Math.log2(st.rate); now.b = bits; } });
}
