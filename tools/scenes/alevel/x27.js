// The alarm: two meters, one condition, one beacon.
import { meter, beacon } from 'studio/power.js';
import { scenes, type, Q, put } from './parts.js';
import { alarm } from './models.js';

export default scenes(add => add('try-alarm', { kind: 'gloss', view: { x: [-17.4, 17.4], y: [0, 11], z: [-1, 7] }, el: 25, az: -3, frame: [50, 120, 1396, 862] }, B => {
  const face = (label, unit, max, red, step) => meter(B.k, { label, unit, max, red, step, r: 5.1, col: Q.a });
  const load = face('LOAD', '%', 120, 100, 20), heat = face('HEAT', '°C', 100, 75, 25), lamp = beacon(B.k, { col: Q.no, s: 1.5 });
  load.position.set(-11.6, 0, -.6); heat.position.set(.4, 0, -.6); lamp.position.set(12.6, 0, 0); const halo = lamp.children[3]; halo.scale.setScalar(.62); halo.material.depthTest = false; halo.position.z = 1; B.add(load); B.add(heat); B.add(lamp);
  const rule = B.panel(33, 3.4, { px: 70 }); rule.position.set(0, .26, 7.1); const a = B.val(80, 6), h = B.val(60, 6), lit = B.val(0, 8);
  return st => {
    const q = alarm(st); load.st.v = a.to(st.load); heat.st.v = h.to(st.heat); lamp.st.lit = lit.to(q.on ? 1 : 0);
    rule.paint([st.sign, st.join, q.over, q.hot, q.on].join(), (g, w, hh) => { // each half of the condition is green when it is true
      const bits = [['if ', Q.a], [`load ${st.sign} 100`, q.over ? Q.b : '#8D96A6'], [` ${st.join} `, '#F5F6F8'], [`heat ${st.sign} 75`, q.hot ? Q.b : '#8D96A6'], [' then ', Q.a], ['alarm()', q.on ? Q.hi : '#8D96A6']], z = 1.3, cw = z * .6; let x = (w - bits.reduce((t, b) => t + b[0].length, 0) * cw) / 2; for (const [t, c] of bits) { type(g, t, x, hh / 2 + .06, z, { mono: true, w: 700, col: c }); x += t.length * cw; }
    });
  };
}));
