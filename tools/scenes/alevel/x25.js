// Moderating posts: every block is one post. The bright ones are mistakes, and moving the limit only swaps one kind for the other.
import { scenes, Q, THREE, put, box, mat } from './parts.js';
import { SAFE, ABUSE, mistakes } from './models.js';

export default scenes(add => add('try-limit', { kind: 'gloss', view: { x: [-16, 16], y: [0, 6.6], z: [-3.4, 7.2] }, el: 32, frame: [60, 190, 1386, 858], look: { bloom: .36 } }, B => {
  const cw = 3.1, X = s => (s / 10 - 5) * cw, post = [SAFE, ABUSE].flatMap((l, kind) => l.flatMap((n, i) => Array.from({ length: n }, (_, j) => ({ kind, i, j })))), field = B.field(post.length, { size: [cw - .5, .6, 2], bev: .07, glow: .36 });
  const col = [new THREE.Color(Q.a), new THREE.Color(Q.b)], dim = new THREE.Color('#232B3A'), wall = put(box(.12, 7.4, 8.4, mat(Q.hi, { o: .2, em: Q.hi, emi: .5, uniq: 1 }), .02), 0, 3.7, .6), foot = put(box(.16, .1, 8.4, mat('#000000', { em: Q.hi, emi: 1.8, uniq: 1 }), .02), 0, .06, .6); wall.castShadow = foot.castShadow = false; B.add(wall); B.add(foot);
  for (let s = 0; s <= 100; s += 20) B.tag(String(s), X(s), 5.6, Q.soft, 1.1); B.tag('how sure the program is that a post is abusive', 0, 7.7, Q.soft, 1.05);
  let taken = 0, missed = 0; B.words(() => taken + ' harmless taken down', 1376, 142, { size: 46, col: Q.a, al: 'right' }); B.words(() => missed + ' abusive left up', 76, 142, { size: 46, col: Q.b }); const at = B.val(50, 10);
  return st => {
    const q = mistakes(st); taken = q.taken; missed = q.missed; const x = X(at.to(st.limit)); wall.position.x = foot.position.x = x;
    field.paint(st.limit, (i, o) => { const p = post[i], wrong = p.kind ? p.i * 10 < st.limit : p.i * 10 >= st.limit; o.x = X(p.i * 10 + 5); o.y = p.j * .67; o.z = p.kind ? 2.6 : -1.4; o.c.copy(col[p.kind]); if (!wrong) o.c.lerp(dim, .82); });
  };
}));
