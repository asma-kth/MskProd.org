// One gate at a time: switch the inputs and watch the lamp.
import { C, put, box, mat } from 'studio/kit.js';
import * as P from 'studio/props.js';
import { logic } from '../models.js';

export default function (k, X) {
  const g = X.world('gates', { mood: 'lab', floor: '#123F47' }); g.add(put(box(19, 9.6, .4, mat('#17515C', { rough: .6 }), .3), 0, 5, -1.1));
  const W = pts => { const w = P.liveWire(k, pts); g.add(w); return w; }, Y = 5.2, S = 1.55;
  const G = {}; for (const n of ['AND', 'OR', 'NOT']) { const q = P.gate(n); q.scale.setScalar(S); q.position.set(0, Y, -.3); g.add(q); G[n] = q; }
  const wa = W([[-6.4, 7.6, -.4], [-4.2, 7.6, -.4], [-4.2, Y + .52 * S, -.4], [-1.7, Y + .52 * S, -.4]]), wb = W([[-6.4, 2.9, -.4], [-4.2, 2.9, -.4], [-4.2, Y - .52 * S, -.4], [-1.7, Y - .52 * S, -.4]]), wn = W([[-6.4, 7.6, -.4], [-4.2, 7.6, -.4], [-4.2, Y, -.4], [-1.7, Y, -.4]]), wq = W([[2.05, Y, -.4], [5.4, Y, -.4]]);
  const sa = P.wallSwitch(.72), sb = P.wallSwitch(.72); g.add(put(sa, -7.4, 7.6, -.6), put(sb, -7.4, 2.9, -.6)); X.hit('gates', sa, 'A'); X.hit('gates', sb, 'B');
  const la = X.screen(1.3, 1.3), lb = X.screen(1.3, 1.3), lq = X.screen(1.6, 1.6); g.add(put(la, -5.5, 8.7, .1), put(lb, -5.5, 4, .1), put(lq, 3.7, Y + 1.5, .1)); const ta = X.tag(g, 'A', [-7.4, 9.4, -.2], { h: .7 }), tb = X.tag(g, 'B', [-7.4, 4.7, -.2], { h: .7 }); X.tag(g, 'output Q', [6.9, 2.4, .2], { h: .62 });
  const bulb = P.lightBulb(1.15); g.add(put(bulb, 6.9, Y - .2, 0)); const e = { a: X.glide(0, 9), b: X.glide(0, 9), q: X.glide(0, 6), p: X.glide(0, 9) };
  X.beat('gates', 'gates', .6, { t: [0, 5, 0], az: 0, el: 5, d: 24.5 });
  X.live('gates', (st, dt) => {
    const not = st.gate === 'NOT', out = logic[st.gate](st.A, st.B) ? 1 : 0, a = e.a.to(st.A ? 1 : 0, dt), b = e.b.to(st.B ? 1 : 0, dt), p = e.p.to(out, dt), q = e.q.to(p > .9 ? 1 : 0, dt), num = (s, v) => s.words(v ? '1' : '0', v ? '#FFC857' : '#A9CDD2');
    for (const n in G) { G[n].visible = n === st.gate; G[n].on = p; } wa.visible = wb.visible = sb.visible = tb.visible = lb.visible = !not; wn.visible = not;
    wa.v = a; wn.v = a; wb.v = b; wq.v = k.snap ? out : p; bulb.on = k.snap ? out : q; sa.r.rotation.x = -.13 + .26 * a; sb.r.rotation.x = -.13 + .26 * b; num(la, st.A); num(lb, st.B); num(lq, out);
  });
}
