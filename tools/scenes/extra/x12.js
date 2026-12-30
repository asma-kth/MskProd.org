// Star and mesh networks to break, and real network hardware.
import { THREE, C, TAU, put, grp, box, puck, mat, glow, ball, tube, curve, lerp } from 'studio/kit.js';
import * as P from 'studio/props.js';
import * as N from 'studio/net.js';
import * as V from 'studio/dev.js';
import { online, mesh, broken, DEVICES } from '../models.js';

export default function (k, X) {
  const a = X.world('router'), r = N.router(k); a.add(r);
  const t1 = [X.tag(a, 'aerials for WiFi', [0, 15.4, -7], { h: 1.1 })];
  X.beat('hw-router', 'router', 3, [{ t: [0, 4, 0], az: -60, el: 20, d: 48 }, { t: [0, 5.6, 0], az: 24, el: 24, d: 48 }], b => t1.forEach(l => b.show(l, 1.5, .4)));
  const s = X.world('switch'), sw = N.lanSwitch(k); s.add(sw); const col = ['#F2836B', '#1F8FBF', '#FFC857', '#3DB58A'];
  [0, 1, 3, 6].forEach((p, i) => { const q = sw.port(p), at = q.isVector3 ? q.toArray() : Array.isArray(q) ? q : [q, 1.4, 5.1]; s.add(N.lead(at, [[at[0] + (i - 1.5) * 1.2, .4, 13], [at[0] + (i - 1.5) * 3, .35, 20]], col[i])); });
  const t2 = X.tag(s, 'one port for each cable', [0, 7.4, 0], { h: .95 });
  X.beat('hw-switch', 'switch', 3, [{ t: [0, 2, 2], az: 60, el: 26, d: 44 }, { t: [0, 2.4, 3], az: -22, el: 26, d: 40 }], b => b.show(t2, 1.5, .4));
  const w = X.world('rack', { mood: 'lab', floor: '#24505A' }), rk = V.rack(k, { col: '#4FD6E0' }); rk.scale.setScalar(.12); rk.position.set(0, 0, 5); w.add(rk);
  const t3 = X.tag(w, 'every shelf is a server', [-1.6, 13.2, 5], { h: .62 });
  X.beat('hw-rack', 'rack', 3, [{ t: [0, 5.6, 0], az: 60, el: 14, d: 34 }, { t: [0, 6.8, 0], az: 26, el: 10, d: 35 }], b => b.show(t3, 1.5, .4));

  const g = X.world('cables', { mood: 'night', floor: '#0E4650' }), HUE = ['#02848B', '#C4503E', '#7A5BC7', '#2E8F63', '#B9761B'], R = 5.6;
  g.add(put(puck(7.6, .3, mat('#17606C', { rough: .6 }), .1), 0, .15, 0));
  const at = DEVICES.map(i => { const q = -Math.PI / 2 + i / 5 * TAU; return [Math.cos(q) * R, .3, Math.sin(q) * R]; });
  const pcs = at.map((p, i) => { const o = P.pc(k, 1.35, HUE[i]); o.position.set(...p); g.add(o); X.tag(g, String(i + 1), i ? [p[0] * 1.4, .7, p[2] * 1.4 + .3] : [1.9, 1.6, p[2]], { h: .7 }); const x = P.cross(1.1); x.position.set(p[0], 3.4, p[2] + .5); g.add(x); k.face(x); return { o, x, e: X.glide(0) }; });
  const hub = P.netSwitch(2.4, 5, '#5B4F92'); hub.position.set(0, .3, .2); g.add(hub); const hx = P.cross(1.5); hx.position.set(0, 2.4, .6); g.add(hx); k.face(hx); X.hit('cables', hub, 'box');
  const mk = (p, q, i, net, c) => { const m = [(p[0] + q[0]) / 2, .45, (p[2] + q[2]) / 2], cv = curve([[p[0], .45, p[2]], m, [q[0], .45, q[2]]]), t = tube(cv, .1, glow(c, .5), 40), fat = tube(cv, .5, mat('#ffffff', { o: 0 }), 12); fat.material = new THREE.MeshBasicMaterial({ transparent: true, opacity: 0, depthWrite: false }); fat.castShadow = false; const gate = { v: 0 }, sn = P.scissors(.62); sn.position.set(m[0], 1.25, m[2]); g.add(t, fat, sn); k.face(sn); k.flow(cv, { parent: g, n: 2, cycles: 1, ph: i * .13, gate, make: () => ball(.2, glow(C.sun, 1.5), 12) }); X.hit('cables', fat, 'cut' + i); return { t, fat, sn, gate, i, net }; };
  const star = at.map((p, i) => mk([0, 0, .2], p, i, 'star', '#7FCDD3')), web = mesh.map(([i, j], n) => mk(at[i], at[j], n, 'mesh', '#B9A5EE'));
  X.beat('cables', 'cables', .6, { t: [0, 1, .2], az: 0, el: 42, d: 27 });
  X.live('cables', (st, dt) => {
    const up = online(st);
    pcs.forEach((q, i) => { const e = q.e.to(up[i] ? 0 : 1, dt); q.x.visible = e > .02; q.x.scale.setScalar(Math.max(.001, e)); q.o.position.y = .3 - .12 * e; });
    hub.visible = st.net === 'star'; hx.visible = hub.visible && !!st.box;
    [...star, ...web].forEach(q => { const on = q.net === st.net, cut = !!st['cut' + q.i]; q.t.visible = on && !cut; q.fat.visible = on; q.sn.visible = on && cut; q.gate.v = on && !cut && !(q.net === 'star' && st.box) ? 1 : 0; });
  });
}
