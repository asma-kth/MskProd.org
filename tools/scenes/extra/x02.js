// The cooler that keeps a processor working, and a speed lab with cores and a clock.
import { THREE, C, TAU, put, grp, box, puck, mat, glow, label } from 'studio/kit.js';
import * as H from 'studio/hw.js';
import { cores } from '../models.js';

export default function (k, X) {
  const a = X.world('cooler'), co = H.cooler(), rot = co.rotor || co.fan.rotor; a.add(co);
  X.pin(a, 'fan', [0, 10, 3.9], 0.01, { h: .01, k: .01 }).forEach(o => { o.visible = false; });
  const t = [X.tag(a, 'metal fins', [9.2, 9, -2], { h: 1 }), X.tag(a, 'fan', [-6.4, 2.6, 6], { h: 1 }), X.tag(a, 'copper pipes', [0, 17, 0], { h: 1 })];
  k.spin(rot, 'rz', 6);
  X.beat('hw-cooler', 'cooler', 3.2, [{ t: [0, 8, 0], az: 70, el: 14, d: 44 }, { t: [0, 8.4, 0], az: 32, el: 18, d: 42 }], b => t.forEach((l, i) => b.show(l, 1.4 + i * .4, .4)));

  // the speed lab: each core is a stamping press, and each press of the stamp is one clock cycle
  const g = X.world('lab', { mood: 'lab', floor: '#123F47' }), bed = box(14.6, .7, 8.4, mat('#0E4B3A', { rough: .5 }), .15); g.add(put(bed, 0, .35, 0));
  const pos = i => [-5.1 + (i % 4) * 3.4, i < 4 ? -1.95 : 1.95], units = [];
  for (let i = 0; i < 8; i++) {
    const [x, z] = pos(i), base = puck(1.25, .4, mat('#22485A', { rough: .4, uniq: 1, em: '#FFC857', emi: 0 }), .1), head = box(1.5, .5, 1.5, mat('#D5DEE6', { metal: .7, rough: .3 }), .1), rod = box(.36, 1.6, .36, mat('#9FB0BA', { metal: .7, rough: .3 }), .05), cube = box(.72, .72, .72, glow('#FFC857', .7), .1);
    const l = X.tag(g, 'core ' + (i + 1), [x, 1.1, z + 1.9], { h: .56 });
    g.add(put(base, x, .9, z), put(cube, x, 1.45, z), put(rod, x, 3.1, z), put(head, x, 2.4, z)); units.push({ base, head, rod, cube, l, on: X.glide(0) });
  }
  const clock = X.screen(5.2, 1.5); clock.position.set(0, 6.6, -2.4); g.add(clock); k.face(clock);
  let ph = 0;
  X.beat('speed', 'lab', 1, { t: [0, 2.2, 0], az: 12, el: 30, d: 25 });
  X.live('speed', (st, dt) => {
    if (!k.snap && dt < .5) ph += dt * st.ghz * .42; else ph = .3; // slowed down about seven billion times, and never quick enough to flash
    clock.words(st.ghz + ' GHz', '#FFE3A6', '#0E2B34');
    units.forEach((u, i) => {
      const there = i < st.cores, busy = i < cores(st), v = u.on.to(busy ? 1 : 0, dt), p = (ph + i * .13) % 1, down = Math.max(0, Math.sin(p * TAU)) ** 2 * v;
      const z = st.cores > 4 ? pos(i)[1] : 0, x = pos(i)[0] + (st.cores < 4 ? (4 - st.cores) * 1.7 : 0); for (const o of [u.base, u.head, u.rod, u.cube]) { o.position.x = x; o.position.z = z; } u.l.position.set(x, st.cores > 4 && i < 4 ? 5 : 1.1, st.cores > 4 && i < 4 ? z : z + 1.9);
      for (const o of [u.base, u.head, u.rod, u.l]) o.visible = there; u.cube.visible = there && busy;
      u.head.position.y = 2.6 - down * .55; u.rod.position.y = u.head.position.y + 1; u.cube.scale.y = 1 - down * .45; u.cube.position.y = 1.1 + .36 * u.cube.scale.y; u.base.material.emissiveIntensity = .5 * v;
    });
  });
}
