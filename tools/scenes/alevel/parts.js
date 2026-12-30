// Parts for the interactive A Level figures: a stage of their own, tiles that can be told what to say and where to go,
// and a clock that starts again whenever something is changed.
import { THREE, Q, type, stage, trace, write, clamp, lerp, smooth, put, box, mat } from 'studio/pro.js';
import * as O from 'studio/obj.js';
import * as X from 'studio/tex.js';
import { on } from 'studio/quick.js';

const BLACK = new THREE.Color('#040508'), WHITE = new THREE.Color('#F5F6F8');
const FACE = mono => (mono ? '"JetBrains Mono"' : '"Hanken Grotesk"');

// the biggest size, up to `size`, at which the words fit in a width
export function fitted(g, s, size, width, { mono = false, w = 700 } = {}) {
  g.save(); g.font = `${w} 100px ${FACE(mono)}`; const need = Math.max(...String(s).split('\n').map(t => g.measureText(t).width)) / 100; g.restore();
  return Math.min(size, width / Math.max(need, .01));
}
// a sheet of writing. It is painted again only when its key changes
export function sheet(w, h, { px = 100, em = 1, up = false } = {}) {
  const [cv, g] = X.cnv(w * px, h * px), t = X.T(cv, true, null, 3), m = new THREE.MeshBasicMaterial({ map: t, transparent: true, color: new THREE.Color(em, em, em) });
  const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); let was = null; p.renderOrder = 2; if (!up) p.rotation.x = -Math.PI / 2;
  p.paint = (key, draw) => { if (key !== was) { was = key; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, cv.width, cv.height); g.scale(cv.width / w, cv.height / h); draw(g, w, h); t.needsUpdate = true; } return p; };
  return p;
}

let benches = 0;
// One interactive step. o.view: what has to fit in the picture, in the stage's own numbers. build(B) sets the stage and gives
// back live(state, dt, age), which runs for every picture. age: seconds since something was changed. B.jump: go straight to the end
export function bench(k, state, id, { kind = 'gloss', seed = 5, view, az = -4, el = 52, f = 30, frame = [60, 105, 1390, 850], from = {}, dur = 1.6, look = {} }, build) {
  const x0 = 3000 + 500 * benches++, G = stage(k, x0, { kind, seed }), hits = [], parts = [], flat = [];
  const B = { ...on(k, G), k, G, x0, id, dt: 0, jump: true, age: 0 }, V = (x, y, z) => new THREE.Vector3(x0 + x, y, z), way = rate => (B.jump ? 1 : 1 - Math.exp(-rate * B.dt));
  B.at = (x, y, z) => () => V(x, y, z);
  B.hit = (o, ...act) => { hits.push({ beat: id, o, act }); return o; };
  B.add = o => { G.add(o); return o; };
  // a number that glides to where it is sent
  B.val = (v = 0, rate = 9) => ({ v, to(x) { this.v += (x - this.v) * way(rate); if (Math.abs(this.v - x) < 5e-4) this.v = x; return this.v; } });
  // labels on the sharp layer. They are on for this step only
  B.words = (s, x, y, o) => { const n = k.words(s, x, y, o); flat.push(n); return n; };
  B.note = (at, title, o) => { const n = k.note(at, title, o); flat.push(n); n.want = 1; n.now = 1; n.show = v => { n.want = +!!v; return n; }; parts.push({ step() { n.now += (n.want - n.now) * way(12); n.v *= n.now; } }); return n; };
  // a line of light on the floor. light(how much, colour)
  B.line = (pts, { col = Q.a, ...o } = {}) => wire(trace(k, pts.map(p => (p.length === 2 ? [p[0], 0, p[1]] : p)), { parent: G, y: .06, w: .2, n: 1, r: .5, ...o, col }), col);
  B.way = (p, q, { col = Q.a, ...o } = {}) => wire(on(k, G).arrow(p, q, col, o), col);
  function wire(t, col) {
    let want = 0, v = 0; const c = new THREE.Color(col), goal = c.clone();
    t.light = (x, to) => { want = +x || 0; if (to) goal.set(to); return t; };
    parts.push({ step() { v += (want - v) * way(9); c.lerp(goal, way(12)); t.v.lit = v < .01 ? .001 : v; t.v.flow = B.jump || want < .5 ? 0 : v; t.v.col.copy(c); } }); return t;
  }
  // anything that is told where to go: go(x, y, z, { d: seconds, arc: height, wait }), put() sets it down at once, show(size)
  B.mover = g => {
    const a = new THREE.Vector3(), z = new THREE.Vector3(); let t = 1, d = 1, arc = 0, size = 1, want = 1;
    g.put = (x, y, q) => { a.set(x, y, q); z.copy(a); t = d; g.position.copy(z); return g; };
    g.go = (x, y, q, o = {}) => { if (Math.abs(z.x - x) + Math.abs(z.y - y) + Math.abs(z.z - q) < 1e-4) return g; a.copy(g.position); z.set(x, y, q); d = o.d || .6; arc = o.arc || 0; t = -(o.wait || 0); return g; };
    g.show = v => { want = +v || 0; return g; };
    g.busy = () => t < d;
    parts.push({ step() {
      if (B.jump) t = d; else t = Math.min(d, t + B.dt);
      const e = smooth(clamp(t / d)); g.position.lerpVectors(a, z, e); g.position.y += arc * Math.sin(Math.PI * e);
      size += (want - size) * way(11); if (Math.abs(size - want) < .004) size = want; g.scale.setScalar(Math.max(size, 1e-4)); g.visible = size > .01;
    } });
    g.put(g.position.x, g.position.y, g.position.z); return g;
  };
  // a machined tile. say(words, small words), light(how much, colour), fill(how much, colour), fade(0 to 1), and everything a mover can do
  B.chip = ({ w = 3, d = 1.4, h = .5, size = .62, mono = true, col = Q.a, body = '#59606C', bar = true, parent = G, text = null, sub = '', px = 100 } = {}) => {
    const g = new THREE.Group(), iw = w - .2, id2 = d - .2, face = sheet(iw, id2, { px }), pit = new THREE.MeshPhysicalMaterial({ color: '#040508', roughness: .3, specularIntensity: .22 }), edge = mat('#000000', { em: col, emi: .3, uniq: 1 });
    g.add(put(box(w, h, d, O.alu(body), Math.min(.08, h * .2), 3), 0, h / 2, 0), put(box(iw, .04, id2, pit, .02), 0, h, 0), face); face.position.y = h + .035;
    if (bar) g.add(put(box(w - .24, .05, .06, edge, 0), 0, h * .5, d / 2 + .004));
    const now = { on: 0, c: new THREE.Color(col), fill: 0, f: new THREE.Color(Q.d2), a: 1 }, goal = { on: 0, c: new THREE.Color(col), fill: 0, f: new THREE.Color(Q.d2), a: 1 };
    g.say = (s, u = '', o = {}) => { face.paint([s, u, o.size, o.al, o.col].join('|'), q => {
      const al = o.al || 'center', x = al === 'center' ? iw / 2 : .26, L = String(s).split('\n'), z = fitted(q, s, o.size || size, iw - .3, { mono }), y0 = id2 * (u ? .4 : .52) - (L.length - 1) * z * .58;
      L.forEach((t, i) => type(q, t, x, y0 + i * z * 1.16, z, { mono, w: 700, col: o.col || '#fff', al })); if (u) type(q, u, x, id2 * .78, fitted(q, u, size * .56, iw - .3, { w: 600 }), { w: 600, col: '#C3C9D3', al });
    }); return g; };
    g.light = (v, c) => { goal.on = +v || 0; if (c) goal.c.set(c); return g; };
    g.fill = (v, c) => { goal.fill = +v || 0; if (c) goal.f.set(c); return g; };
    g.fade = v => { goal.a = v; return g; };
    B.mover(g); parts.push({ step() {
      const q = way(11); for (const key of ['on', 'fill', 'a']) now[key] += (goal[key] - now[key]) * q; now.c.lerp(goal.c, q); now.f.lerp(goal.f, q);
      face.material.color.setRGB(.82, .82, .82).lerp(now.c, .74 * now.on * (1 - now.fill)).lerp(WHITE, now.fill).multiplyScalar((1 + .5 * now.on * (1 - now.fill)) * (.3 + .7 * now.a));
      pit.color.copy(BLACK).lerp(now.f, now.fill); pit.emissive.copy(now.f); pit.emissiveIntensity = .34 * now.fill; edge.emissive.copy(now.c); edge.emissiveIntensity = (.3 + 2.6 * now.on) * (.25 + .75 * now.a);
    } });
    if (text !== null) g.say(text, sub); g.size = { w, h, d }; parent.add(g); return g;
  };
  // an empty place for something to stand on
  B.slot = (x, z, w, d) => B.add(put(box(w, .08, d, O.inkMat(), .04), x, .04, z));
  // many blocks drawn at once. paint(key, fn) asks fn(i, q) for each block again when the key changes. q: { x, y (its foot), z, w, h, d, c }
  B.field = (n, { size = [1, 1, 1], bev = 0, glow = .55, rough = .42, metal = .35, parent = G } = {}) => {
    const geo = bev ? box(...size, O.bodyMat(), bev, 2).geometry : new THREE.BoxGeometry(...size), U = { value: glow }, m = new THREE.MeshStandardMaterial({ color: '#ffffff', metalness: metal, roughness: rough });
    m.onBeforeCompile = s => { s.uniforms.uE = U; s.fragmentShader = 'uniform float uE;\n' + s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n#ifdef USE_COLOR\n totalEmissiveRadiance += vColor.rgb * uE;\n#endif'); }; m.customProgramCacheKey = () => 'grid';
    const im = new THREE.InstancedMesh(geo, m, n), o = new THREE.Object3D(), q = { c: new THREE.Color() }; let was = null; im.castShadow = im.receiveShadow = true; im.frustumCulled = false; for (let i = 0; i < n; i++) im.setColorAt(i, q.c); parent.add(im);
    im.paint = (key, fn) => {
      if (key === was) return im; was = key;
      for (let i = 0; i < n; i++) {
        q.x = q.y = q.z = 0; q.w = q.h = q.d = 1; const on = fn(i, q) !== false && q.w > 1e-3 && q.h > 1e-3 && q.d > 1e-3;
        o.position.set(q.x, q.y + size[1] * q.h / 2, q.z); if (on) o.scale.set(q.w, q.h, q.d); else o.scale.setScalar(1e-5); o.updateMatrix(); im.setMatrixAt(i, o.matrix); im.setColorAt(i, q.c);
      }
      im.instanceMatrix.needsUpdate = im.instanceColor.needsUpdate = true; return im;
    };
    return im;
  };
  // a tube of light along the floor. run(points, how far from 0 to 1, colour)
  B.pipe = ({ w = .24, h = .16, y = .14, n = 6, col = Q.a, head = true } = {}) => {
    const m = mat('#000000', { em: col, emi: 1.7, uniq: 1 }), segs = Array.from({ length: n }, () => { const s = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), m); s.visible = false; G.add(s); return s; });
    const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(-w * 1.9, -w * 3.4); sh.lineTo(w * 1.9, -w * 3.4); sh.closePath(); const tip = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }), m); tip.rotation.order = 'YXZ'; tip.visible = false; G.add(tip);
    return { run(pts, u = 1, c = null) {
      if (c) m.emissive.set(c); const L = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1])), all = L.reduce((a, b) => a + b, 0); let left = all * clamp(u);
      if (head && u >= 1) left -= w * 2.6;
      segs.forEach((s, i) => { const len = i < L.length ? Math.min(L[i], left) : 0; s.visible = len > .01; if (!s.visible) return; left -= len; const [ax, az] = pts[i], [bx, bz] = pts[i + 1], e = len / L[i], dx = (bx - ax) * e, dz = (bz - az) * e; s.position.set(ax + dx / 2, y, az + dz / 2); s.scale.set(len + (i < L.length - 1 ? w : 0), h, w); s.rotation.y = -Math.atan2(dz, dx); });
      const [ax, az] = pts[pts.length - 2] || [0, 0], [bx, bz] = pts[pts.length - 1] || [0, 0]; tip.visible = head && u >= 1 && pts.length > 1; tip.position.set(bx, y - h / 2, bz); tip.rotation.set(-Math.PI / 2, Math.atan2(bx - ax, bz - az) + Math.PI, 0);
    } };
  };
  // a panel of dark glass with writing that can change. It lies on the floor, or stands when up is set
  B.panel = (w, h, { up = false, px = 90, rim = '#3A404B' } = {}) => {
    const g = new THREE.Group(), s = sheet(w - .3, h - .3, { px, up: true }), slab = box(w, h, .22, new THREE.MeshStandardMaterial({ color: '#0A0C11', roughness: .22, metalness: .3 }), .08, 3), edge = box(w + .16, h + .16, .16, O.alu(rim), .08, 3);
    slab.position.z = -.12; edge.position.z = -.18; s.position.z = .02; s.renderOrder = 3; g.add(edge, slab, s); if (!up) { g.rotation.x = -Math.PI / 2; g.position.y = .26; } G.add(g); g.sheet = s; g.paint = (key, fn) => { s.paint(key, fn); return g; }; return g;
  };
  // something drawn on the sharp layer, in slide pixels, for this step only
  B.hud = fn => k.hud((g, T, c, b) => { if (b.id === id) fn(g); });
  B.xy = (x, y, z) => k.xy(V(x, y, z));

  const live = build(B), shift = v => (Array.isArray(v) ? v.map(p => [p[0] + x0, p[1], p[2]]) : { ...v, x: [v.x[0] + x0, v.x[1] + x0] });
  k.beat(id, { dur, live: 1 }, b => {
    b.un([...k.flat].filter(n => !flat.includes(n)), 0, 0); if (flat.length) b.on(flat, 0, .01);
    b.frame(shift(view), { az, el, f, box: frame }, { az: az - 11, el: el - 9, ...from }, 0, dur * .96); b.cam({ sway: 1, roll: 0 }, 0, 0);
    b.look({ env: 1.3, key: 3, ex: 1.2, dof: .14, foc: 0, ao: 1, aor: 1, bloom: .5, vig: .5, mode: 0, dip: 0, sx: 0, hud: 1, ...look }, 0, 0);
  });
  let last = null, before = 0, key = '';
  k.idle((c, T, b) => {
    G.visible = b.id === id; if (!G.visible || !Object.keys(state).length) { last = null; return; }
    const now = performance.now() / 1000, first = last === null, is = JSON.stringify(state);
    B.jump = !!k.snap || first; B.dt = first || c === last ? 0 : clamp(now - before, 0, .12);
    B.age = k.snap ? 1e3 : first || is !== key || c < last ? 0 : B.age + B.dt;
    before = now; last = c; key = is; live(state, B.dt, B.age); parts.forEach(p => p.step());
  });
  return hits;
}
// the scenes of one lesson: export default scenes(add => { add('try-…', { … }, B => { …; return (state, dt, age) => { … }; }); })
export const scenes = build => (k, state) => { const hits = []; build((id, o, fn) => hits.push(...bench(k, state, id, o, fn)), k); return hits; };
export { THREE, Q, type, write, trace, clamp, lerp, smooth, put, box, mat, O, X };
export * from '../words.js';
