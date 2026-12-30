// A photograph of a cat as blocks: choose how many pixels and how many bits each one gets.
import { THREE, C, clamp, put, box, mat } from 'studio/kit.js';
import * as P from 'studio/props.js';
import { CAT, ONE, TWO, FOUR } from 'studio/data/cat.js';

const hex = h => h.match(/.{6}/g), rgb = h => [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16));
const far = (a, b) => 2 * (a[0] - b[0]) ** 2 + 4 * (a[1] - b[1]) ** 2 + 3 * (a[2] - b[2]) ** 2;
export default function (k, X) {
  const g = X.world('pix', { mood: 'lab', floor: '#24505A' }), W = 9.6, N = 1024;
  g.add(put(box(W + .9, W + .9, .5, mat('#D9A441', { metal: .3, rough: .4 }), .12), 0, 5.9, -.75), put(box(W + .1, W + .1, .3, mat('#0B1D22', { rough: .8 }), .03), 0, 5.9, -.55));
  const sets = {}, pal = { 1: ONE, 2: TWO, 4: FOUR };
  for (const r of [8, 16, 32]) { const px = hex(CAT[r]); sets[r + '_24'] = px.map(h => new THREE.Color('#' + h)); for (const d of [1, 2, 4]) { const p = [...new Set(hex(pal[d]))]; sets[r + '_' + d] = (r === 32 ? hex(pal[d]) : px.map(h => p.reduce((a, b) => far(rgb(h), rgb(b)) < far(rgb(h), rgb(a)) ? b : a))).map(h => new THREE.Color('#' + h)); } }
  const im = new THREE.InstancedMesh(box(1, 1, 1, '#fff', .06, 1).geometry, new THREE.MeshStandardMaterial({ roughness: .55 }), N); im.frustumCulled = false; im.castShadow = im.receiveShadow = true; im.position.set(0, 5.9, 0); g.add(im);
  const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), A = new THREE.Vector3(), B = new THREE.Vector3(), col = new THREE.Color();
  let from = null, to = null, p = 1;
  X.beat('pix', 'pix', .6, { t: [0, 5.7, 0], az: -14, el: 8, d: 25 });
  X.live('pix', (st, dt) => {
    const id = st.res + '_' + st.depth; if (to === null) from = to = id; if (id !== to) { from = to; to = id; p = 0; }
    p = k.snap || dt >= 1 ? 1 : Math.min(1, p + dt * 1.6);
    const r = +to.split('_')[0], cell = W / r, r0 = +from.split('_')[0], a = sets[from], b = sets[to]; im.count = r * r;
    for (let y = 0, j = 0; y < r; y++) for (let x = 0; x < r; x++, j++) {
      const q = clamp(p * 1.7 - .7 * (x + y) / (2 * r)), turn = Math.PI * q, old = a[Math.floor(y * r0 / r) * r0 + Math.floor(x * r0 / r)];
      col.copy(q > .5 ? b[j] : old); M.compose(A.set((x + .5) * cell - W / 2, W / 2 - (y + .5) * cell, Math.sin(turn) * .7), Q.setFromEuler(E.set(0, turn, 0)), B.set(cell * .93, cell * .93, Math.min(.5, cell * .6))); im.setMatrixAt(j, M); im.setColorAt(j, col);
    }
    im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true;
  });
}
