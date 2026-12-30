// Twelve pixels in a row and the run length code they turn into.
import { C, put, box, mat } from 'studio/kit.js';
import * as P from 'studio/props.js';
import { runs, COLS } from '../models.js';

const HUE = ['#02848B', '#F2836B', '#FFC857'], INK = ['#FFFFFF', '#3A1208', '#3A2A08'];
export default function (k, X) {
  const g = X.world('rle', { mood: 'day', floor: '#CFE6E4' });
  g.add(put(box(18.4, .5, 2.6, mat('#D9A877', { rough: .7 }), .12), 0, .25, 0));
  const row = [...Array(12)].map((_, i) => { const m = mat(HUE[0], { uniq: 1, rough: .4 }), b = box(1.3, 1.3, 1.3, m, .14), t = X.screen(1, 1); t.position.z = .66; b.add(t); b.position.set((i - 5.5) * 1.48, 1.16, 0); g.add(b); X.hit('rlelab', b, 'c' + i, 'next'); return { b, m, t, e: X.glide(0, 10), was: null }; });
  const packs = [...Array(12)].map(() => { const m = mat(HUE[0], { uniq: 1, rough: .4 }), b = box(1, 1.6, 1.2, m, .16), t = X.screen(1.9, 1.3); t.position.z = .62; const o = new (b.parent || g).constructor(); o.add(b, t); g.add(o); return { o, b, m, t, x: X.glide(0), w: X.glide(1) }; });
  X.tag(g, 'the pixels', [0, 3, 0], { h: .85 }); X.tag(g, 'the code', [0, 7.8, -.6], { h: .85 });
  X.beat('rlelab', 'rle', .6, { t: [0, 4.1, 0], az: 0, el: 10, d: 28 });
  X.live('rlelab', (st, dt) => {
    row.forEach((q, i) => { const c = st['c' + i]; if (q.was !== c) { q.was = c; q.e.v = k.snap || dt >= 1 ? 0 : 1; q.m.color.set(HUE[c]); q.t.words(COLS[c], INK[c]); } const e = q.e.to(0, dt); q.b.position.y = 1.16 + Math.sin(e * Math.PI) * .7; });
    const r = runs(st), gap = .3, base = 1.05, tot = r.reduce((t, [n]) => t + Math.max(base, n * .62 + .5) + gap, -gap), z = Math.min(1, 17.4 / tot); let x = -tot * z / 2;
    packs.forEach((q, i) => { q.o.visible = i < r.length; if (i >= r.length) return; const [n, c] = r[i], w = Math.max(base, n * .62 + .5) * z; q.m.color.set(HUE[c]); q.b.scale.x = q.w.to(w, dt); q.o.position.set(q.x.to(x + w / 2, dt), 5.5, -.6); q.t.scale.setScalar(Math.min(1, w / 1.35)); q.t.words(n + COLS[c], INK[c]); x += w + gap * z; });
  });
}
