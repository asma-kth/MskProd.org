// A range check as a gate: test data rolls up and is let in or turned away.
import { C, clamp, smooth, lerp, put, box, mat, ball, puck } from 'studio/kit.js';
import * as P from 'studio/props.js';
import { judge } from '../models.js';

export default function (k, X) {
  const g = X.world('gate', { mood: 'day', floor: '#CFE6E4' }), bar = P.barrier(k, 4.2, 1.35); g.add(put(box(22, .16, 4.4, mat('#465862', { rough: .8 }), .05), 0, .08, 0)); bar.position.set(1.6, .1, -2.4); bar.rotation.y = -Math.PI / 2; g.add(bar);
  X.tag(g, 'age 11 to 18 only', [1.6, 8.6, -1], { h: .8, bg: '#02848B', color: '#FFFFFF' });
  const m = mat('#7A5BC7', { uniq: 1, rough: .35 }), b = ball(1.25, m, 40), t = X.screen(1.9, 1.3); g.add(b, t); const tick = P.tick(1.5), cross = P.cross(1.5); g.add(tick, cross); k.face(tick, cross, t);
  const open = X.glide(0, 7); let was = null, p = 1;
  X.beat('gate', 'gate', .6, { t: [0, 3.8, 0], az: 0, el: 11, d: 28 });
  X.live('gate', (st, dt) => {
    const j = judge(st.v), id = String(st.v); if (id !== was) { was = id; p = 0; } p = k.snap || dt >= 1 ? 1 : Math.min(1, p + dt * .55);
    const q1 = smooth(p / .45), q2 = smooth((p - .55) / .45), x = lerp(-8, -1.4, q1) + (j.ok ? 8.2 : -3.4) * q2, a = open.to(j.ok && p > .42 ? 1 : 0, dt);
    bar.arm.rotation.z = 1.35 * a; b.position.set(x, 1.42, 0); b.rotation.z = -x / 1.25; t.position.copy(k.camera.position); g.worldToLocal(t.position); t.position.sub(b.position).setLength(1.32).add(b.position); t.words(id, '#FFFFFF');
    m.color.set({ Normal: '#2E8F63', Boundary: '#B9761B', Invalid: '#C4503E', Erroneous: '#7A5BC7' }[j.kind]);
    tick.visible = j.ok && p > .85; cross.visible = !j.ok && p > .5; tick.position.set(x, 4.1, .4); cross.position.set(x, 4.1, .4);
  });
}
