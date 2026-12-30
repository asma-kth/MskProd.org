// Real cables: a copper lead and a fibre optic cable cut open.
import { put } from 'studio/kit.js';
import * as N from 'studio/net.js';

export default function (k, X) {
  const a = X.world('fibre', { mood: 'lab', floor: null }), c = N.subCable(k); c.position.set(1.5, 0, 0); a.add(c);
  const t = [X.tag(a, 'plastic outside', [-9, 3.8, 0], { h: .85 }), X.tag(a, 'steel wires', [-2, -3.6, 1], { h: .85 }), X.tag(a, 'copper', [6, 2.7, 0], { h: .85 }), X.tag(a, 'glass fibres', [11.6, -2.9, 1], { h: .85 })];
  X.beat('hw-fibre', 'fibre', 3.6, [{ t: [3, 0, 0], az: 60, el: 20, d: 26 }, { t: [1, 0, 0], az: 14, el: 12, d: 41 }], b => t.forEach((l, i) => b.show(l, 1.3 + i * .4, .4)));
  const g = X.world('copper'), L = N.lead([-3, 1, -3], [[-2.4, .4, 7], [2, .35, 9.5], [6, .35, 4]], '#1F8FBF', { r: .42 }); L.position.y = 0; g.add(L); const l = X.tag(g, 'copper wires inside', [-1, 2.3, 3.4], { h: .55 }), l2 = X.tag(g, 'plug', [-3, 2.6, -2.6], { h: .55 });
  X.beat('hw-copper', 'copper', 3, [{ t: [-2, 1, 0], az: 120, el: 24, d: 16 }, { t: [-.6, .8, .4], az: 118, el: 28, d: 15 }], b => b.show(l2, 1.4, .4).show(l, 1.9, .4));
}
