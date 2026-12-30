// Real memory: a stick of RAM and a ROM chip on a board.
import { THREE, C, put, grp, box, mat, cyl, cone } from 'studio/kit.js';
import * as H from 'studio/hw.js';

export default function (k, X) {
  const a = X.world('ram'), r = H.dimm({ pcb: '#0F5A41', trace: '#1B7356', marks: ['8 GB', 'DDR4', 'RAM'] }); r.position.y = 1.2; a.add(r); a.updateMatrixWorld(true);
  const bb = new THREE.Box3().setFromObject(r); if (bb.min.y < .3) r.position.y += .3 - bb.min.y;
  const t = [X.tag(a, 'memory chips', [-2.4, 6.4, 0], { h: .66 }), X.tag(a, 'gold contacts', [2.6, .75, 2.2], { h: .66 })];
  X.beat('hw-ram', 'ram', 3, [{ t: [0, 2.6, 0], az: -50, el: 12, d: 20 }, { t: [0, 2.8, 0], az: 18, el: 14, d: 21 }], b => t.forEach((l, i) => b.show(l, 1.3 + i * .5, .4)));

  const b0 = X.world('rom'), pcb = box(9, .3, 6.4, mat('#0F5A41', { rough: .6 }), .1), c = H.chip(2.6, 2, .5, ['ROM', 'BOOT']); b0.add(put(pcb, 0, .15, 0)); c.position.set(-.6, .3, 0); b0.add(c);
  [[2.6, -1.6], [2.6, 0], [2.6, 1.6], [-3.4, -1.8], [-3.4, 1.8]].forEach(([x, z], i) => { const q = i < 3 ? H.canCap(1.1, .42) : H.choke(.9, .6); q.position.set(x, .3, z); b0.add(q); });
  const tt = X.tag(b0, 'ROM chip', [-.6, 2.6, 0], { h: .66 });
  const h = X.world('levels', { floor: '#CFE0E2' }), LV = [['secondary storage', 'GB to TB', 12.6, '#0F7C8A'], ['RAM', 'GB', 9.6, '#3B6FB5'], ['cache', 'KB to MB', 6.6, '#7A5BC7'], ['registers', 'a few bytes', 4.6, '#C4503E']];
  const steps = LV.map(([name, size, w, c], i) => { const o = grp(), s = X.screen(Math.min(w - .5, 7.4), .95), z = X.screen(Math.min(w - .7, 3.6), .62); o.add(box(w, 1.9, w * .62, mat(c, { rough: .45 }), .16)); s.words(name, '#FFFFFF'); z.words(size, '#FFFFFF'); s.position.set(0, .28, w * .31 + .02); z.position.set(0, -.5, w * .31 + .02); o.add(s, z); o.position.y = .95 + i * 1.95; h.add(o); return o; });
  const side = [X.tag(h, 'faster', [-8.6, 5.6, 0], { h: .8 }), X.tag(h, 'bigger', [8.8, 2.2, 0], { h: .8 })];
  [[-8.6, 1, 4.6], [8.8, 7.4, 3.4]].forEach(([x, y0, y1]) => { const up = y1 > y0, s = grp(cyl(.16, .16, Math.abs(y1 - y0) - .6, mat(C.coral)), put(cone(.42, .9, mat(C.coral)), 0, Math.abs(y1 - y0) / 2, 0)); s.position.set(x, (y0 + y1) / 2, 0); if (!up) s.rotation.z = Math.PI; h.add(s); side.push(s); });
  X.beat('hw-levels', 'levels', 3.2, [{ t: [0, 3.4, 0], az: -34, el: 14, d: 31 }, { t: [0, 3.9, 0], az: 10, el: 13, d: 30 }], b => { steps.forEach((o, i) => { b.show(o, .2 + i * .45, .5); }); side.forEach(l => b.show(l, 2.2, .4)); });

  X.beat('hw-rom', 'rom', 3, [{ t: [0, .4, 0], az: 60, el: 40, d: 19 }, { t: [0, .8, 0], az: -18, el: 38, d: 15.5 }], b => b.show(tt, 1.6, .4));
}
