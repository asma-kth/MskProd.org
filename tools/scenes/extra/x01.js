// Real hardware: the motherboard, the processor and what is under its lid.
import { THREE, C, put, grp } from 'studio/kit.js';
import * as H from 'studio/hw.js';

export default function (k, X) {
  const a = X.world('board'), mb = H.motherboard({ ram: 2, base: '#0E4B3A', silk: '#DDE8E0' }); mb.position.y = .6; a.add(mb); a.updateMatrixWorld(true);
  const at = o => { const b = new THREE.Box3().setFromObject(o), c = b.getCenter(new THREE.Vector3()); return [c.x - a.position.x, b.max.y, c.z]; };
  const pins = [X.pin(a, 'CPU', at(mb.cpu), 3, { h: 1.35, k: 2 }), X.pin(a, 'RAM', at(mb.ram[0] || mb.ram), 2.4, { h: 1.35, k: 2 }), X.pin(a, 'SSD', at(mb.ssd), 3, { h: 1.35, k: 2 })];
  X.beat('hw-board', 'board', 3.4, [{ t: [0, 0, 0], az: 70, el: 60, d: 62 }, { t: [0, 1, .5], az: 24, el: 44, d: 58 }], b => pins.forEach((p, i) => p.forEach(o => b.show(o, 1.4 + i * .45, .4))));

  const c = X.world('chip'), cpu = H.cpu({ marks: ['CPU', '3.00 GHZ', '8 CORE'] }), die = H.die(); cpu.scale.setScalar(2); die.scale.setScalar(.105); die.position.y = .36; c.add(cpu, die);
  const lid = cpu.lid; k.track(lid, 'y');
  const tag = X.tag(c, 'metal lid', [0, 5.6, -1.6], { h: .7 }), tag2 = X.tag(c, 'silicon chip', [-1.2, .9, 4.2], { h: .7 });
  X.beat('hw-chip', 'chip', 4.2, [{ t: [0, .4, 0], az: -20, el: 34, d: 20 }, { t: [0, 1.5, 0], az: 22, el: 36, d: 23 }], b => b.set(lid, { y: .11 }, 0).to(lid, { y: 1.9, rx: -.35 }, 1.3, 1.2).show(tag, 2.3, .4).show(tag2, 3, .4));

  const d = X.world('die', { mood: 'night', floor: null }), big = H.die(); big.scale.setScalar(.6); d.add(big); d.add(k.dust(40, [30, 12, 24], [0, 4, 0], '#BFE8F0', .05, .5));
  const name = { cu: 'control unit', alu: 'ALU', reg: 'registers', l1i: 'cache', l1d: 'cache', l2: 'cache', clk: 'clock' }, tint = { cu: '#FFC857', alu: '#F2836B', reg: '#7FE7F0', l1i: '#C3A2D0', l1d: '#C3A2D0', l2: '#C3A2D0', clk: '#3DE0A0' };
  for (const n in big.frames) { if (tint[n]) big.tint(n, tint[n]); else big.frames[n].visible = false; }
  const labs = Object.entries(name).map(([n, t]) => { const p = big.at(n); const l = X.tag(d, t, [p.x * .6, .5, p.z * .6], { h: n === 'clk' || n === 'l1d' || n === 'reg' ? .5 : .66 }); return l; });
  X.beat('hw-die', 'die', 4.6, [{ t: [0, 0, 0], az: 40, el: 30, d: 12 }, { t: [0, 0, .3], az: 0, el: 58, d: 22.5 }], b => labs.forEach((l, i) => b.show(l, 1.6 + i * .3, .4)));
}
