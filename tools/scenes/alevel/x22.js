// A circular queue: six slots, one arm for the front and one for the rear.
import { scenes, Q, THREE, put, box, mat, O } from './parts.js';
import { ROOM } from './models.js';

export default scenes(add => add('try-queue', { kind: 'gloss', view: { x: [-12, 12], z: [-11.8, 11.8] }, el: 54, frame: [60, 84, 1390, 866] }, B => {
  const R = 7.7, A = i => (i / ROOM) * Math.PI * 2 - Math.PI / 2, P = (i, r = R) => [Math.cos(A(i)) * r, Math.sin(A(i)) * r], floor = .62;
  const disc = (r, h, y, m) => { const d = put(new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 96), m), 0, y, 0); d.receiveShadow = d.castShadow = true; return B.add(d); };
  disc(11.8, .6, .3, O.alu('#3C424D')); disc(4.7, .08, .62, O.inkMat()); disc(.8, .5, .8, O.alu('#8D96A6'));
  for (let i = 0; i < ROOM; i++) { const [x, z] = P(i), [nx, nz] = P(i, R + 2.35 + .85 * Math.abs(Math.cos(A(i))) + (i ? 0 : .7)); B.add(put(box(4.7, .1, 3, O.inkMat(), .05), x, floor, z)); B.tag(String(i), nx, nz, Q.white, 1.35, 'center', { mono: true }).position.y = .64; }
  const item = Array.from({ length: ROOM }, () => B.chip({ w: 4.4, d: 2.7, h: .7, size: 1.8, mono: false }));
  // an arm points at its slot. The two run side by side, so that both can be seen when they point at the same slot
  const arm = (name, col, side) => {
    const g = new THREE.Group(), m = mat('#0c0d11', { em: col, emi: 1.3, uniq: 1 }), sh = new THREE.Shape(), L = 4.45, v = B.val(0, 8); m.side = THREE.DoubleSide; sh.moveTo(L, 0); sh.lineTo(L - 1, .5); sh.lineTo(L - 1, -.5); sh.closePath();
    const tip = new THREE.Mesh(new THREE.ShapeGeometry(sh), m); tip.rotation.x = -Math.PI / 2; tip.position.set(0, .86, side * .45); const lean = B.val(side, 8); g.add(tip, put(box(L - 1.8, .1, .2, m, 0), .8 + (L - 1.8) / 2, .82, side * .45)); B.add(g); const t = B.tag(name, 0, 0, col, 1.15);
    return (i, out) => { const now = ((v.v % ROOM) + ROOM) % ROOM; let d = i - now; if (d > ROOM / 2) d -= ROOM; if (d < -ROOM / 2) d += ROOM; const a = A(v.to(v.v + d)), off = lean.to(out) * (1.35 + .85 * Math.abs(Math.sin(a))); g.rotation.y = -a; t.position.set(Math.cos(a) * 2.2 - Math.sin(a) * off, .9, Math.sin(a) * 2.2 + Math.cos(a) * off); };
  };
  const front = arm('front', Q.hi, 1), rear = arm('rear', Q.b, -1);
  let held = 0, seen = null; B.words(() => held + ' of 6 used', 1376, 142, { size: 58, col: Q.white, al: 'right' });
  return ({ q }) => {
    held = q.held; const gap = (q.rear - q.front + ROOM) % ROOM, out = gap && gap <= ROOM / 2 ? -1 : 1; front(q.front, out); rear(q.rear, -out); // the words stay outside the two arms
    item.forEach((g, i) => {
      const [x, z] = P(i), who = q.slot[i], here = !!who; if (here) g.say(who);
      if (seen !== q && !B.jump && q.did === 'in' && i === q.rear) g.put(x, 8, z);
      if (here) g.go(x, .66, z, { d: .5 }); else if (q.did === 'out' && i === q.from) g.go(x, 6, z, { d: .5 }); else g.put(x, .66, z);
      g.show(here).light(1, here && i === q.front ? Q.hi : Q.a);
    });
    seen = q;
  };
}));
