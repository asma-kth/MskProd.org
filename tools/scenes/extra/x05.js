// Real storage: a hard disk with its lid off, a solid state drive and an optical disc.
import { THREE, C, TAU, put, box, mat, cyl, glow } from 'studio/kit.js';
import * as H from 'studio/hw.js';
import * as D from 'studio/store.js';

export default function (k, X) {
  const a = X.world('hdd'), h = D.hdd(); a.add(h); k.spin(h.plat, 'ry', 8);
  k.track(h.arm, 'ry'); k.idle(c => { h.arm.rotation.y = h.reach(3.2 + 1.2 * Math.sin(TAU * c / k.L)); });
  const t = [X.pin(a, 'spinning platter', [-3, 1.9, -4], 2.4, { h: .95, k: 1.5 }), [X.tag(a, 'arm', [7.6, 2.6, -2.6], { h: .95 })]];
  X.beat('hw-hdd', 'hdd', 3.2, [{ t: [0, .8, 0], az: 80, el: 40, d: 40 }, { t: [0, 1.8, 0], az: 24, el: 46, d: 35 }], b => t.forEach((p, i) => p.forEach(o => b.show(o, 1.4 + i * .6, .4))));

  const s = X.world('ssd'), m = H.m2(); m.scale.setScalar(1.7); m.position.y = .3; s.add(m); s.updateMatrixWorld(true);
  const at = o => { const q = new THREE.Box3().setFromObject(o).getCenter(new THREE.Vector3()); return [q.x - s.position.x, .62, q.z]; };
  const n = Array.isArray(m.nand) ? m.nand[0] : m.nand, u = [X.pin(s, 'flash memory chips', at(n), 2.2, { h: .75 }), X.pin(s, 'controller chip', at(m.ctrl), 1.3, { h: .75 })];
  X.beat('hw-ssd', 'ssd', 3, [{ t: [0, .3, 0], az: -60, el: 40, d: 25 }, { t: [0, .9, 0], az: 20, el: 40, d: 24 }], b => u.forEach((p, i) => p.forEach(o => b.show(o, 1.3 + i * .6, .4))));

  const o = X.world('disc'), d = D.disc(); d.position.y = 3.4; o.add(d); k.spin(d, 'ry', 2);
  const head = box(1.6, .5, 1.2, mat('#2A3038', { metal: .4, rough: .4 }), .1), beam = cyl(.07, .2, 2.8, glow('#FF4B3A', 1.6)); o.add(put(head, 3.6, .25, 0), put(beam, 3.6, 1.9, 0));
  const v = [X.tag(o, 'laser underneath', [-1, 1.2, 2], { h: .72 })];
  X.beat('hw-disc', 'disc', 3, [{ t: [0, 1, 0], az: -40, el: 55, d: 25 }, { t: [.6, 2.4, 0], az: 12, el: 9, d: 25 }], b => v.forEach(q => b.show(q, 1.5, .4)));
}
