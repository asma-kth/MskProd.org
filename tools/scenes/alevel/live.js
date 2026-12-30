// The A Level stage for lesson pages. It answers the same calls as live.js, for the photographic engine: it draws at the
// size of the page, shows the part of the slide that matters, and keeps the labels on a sheet of their own so they stay sharp.
import { THREE, Pro, PAL, Q, loadStudio, write, clamp, smooth, TAU } from 'studio/pro.js';
import { LESSONS, EXTRA } from './lessons.js';
import { CROPS, usual } from './crops.js';
import { setDetail } from './fast.js';
import { forget } from 'studio/tex.js';

globalThis.RSQ = 1; // one drawn pixel for every pixel asked for
// soft light from the room on everything that is not shiny. The engine left this to a kind of light that three.js no longer has
const SOFT = .6, PMREM = '#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )';
THREE.ShaderChunk.lights_fragment_maps = THREE.ShaderChunk.lights_fragment_maps.replace(PMREM, PMREM + `\nirradiance += getIBLIrradiance( geometryNormal ) * ${SOFT.toFixed(2)};`);
PAL.signal.d2 = '#0759A2'; // the deep blue of the school palette

const FONTS = [
  ['Hanken Grotesk', 400, 'scene-hanken-400'], ['Hanken Grotesk', 500, 'scene-hanken-500'], ['Hanken Grotesk', 600, 'scene-hanken-600'], ['Hanken Grotesk', 700, 'scene-hanken-700'],
  ['JetBrains Mono', 500, 'scene-mono-500'], ['JetBrains Mono', 700, 'scene-mono-700'], ['Kalam', 400, 'scene-kalam-400'],
  ['Hanken Grotesk', 500, 'scene-supn', 'U+207F'], ['Hanken Grotesk', 600, 'scene-supn', 'U+207F'], ['Hanken Grotesk', 700, 'scene-supn', 'U+207F'],
  ['JetBrains Mono', 500, 'scene-supn-mono', 'U+207F'], ['JetBrains Mono', 700, 'scene-supn-mono', 'U+207F'],
];
let ready = null, gl = null, last = null;
const rooms = {};
async function studio() {
  await Promise.all(FONTS.map(async ([name, weight, file, unicodeRange]) => {
    const f = new FontFace(name, `url(/assets/fonts/${file}.woff2)`, { weight: String(weight), ...(unicodeRange ? { unicodeRange } : {}) });
    try { document.fonts.add(await f.load()); } catch (e) { /* the browser's own font is used */ }
  }));
  await loadStudio();
}

// everything a closed lesson put on the graphics chip. Its shaders go after the next lesson is built, so that the ones they share are kept
function clear(k) {
  const all = new Set(); k.scene.traverse(o => { if (o.geometry) o.geometry.dispose(); if (o.dispose) o.dispose(); for (const m of [o.material].flat()) if (m) all.add(m); });
  for (const [m] of [...k.full.ao, ...k.full.post, ...k.small.post]) all.add(m); if (k.zm) all.add(k.zm);
  for (const m of all) { for (const key in m) if (m[key] && m[key].isTexture && !m[key].isRenderTargetTexture) m[key].dispose(); }
  for (const p of k.parts) if (p.t) p.t.dispose(); k.ms.dispose(); k.quad.geometry.dispose(); k.renderer.renderLists.dispose();
  return () => all.forEach(m => m.dispose());
}

class Live extends Pro {
  constructor(o) {
    super(document.createElement('canvas'), o);
    this.ink = this.cv; this.pen = this.ink.getContext('2d'); this.css = o.css; this.crops = o.crops;
    this.camera.aspect = 16 / 9; this.crop = { x: usual[0], y: usual[1], w: usual[2], h: usual[2] * 9 / 16 };
    // the engine measures blur and contact shadows on a whole slide. A crop shows everything a little bigger
    const V2 = THREE.Vector2.prototype.set, V3 = THREE.Vector3.prototype.set;
    this.aoU.value.set = (x, y) => V2.call(this.aoU.value, x, y * 1080 / this.crop.h);
    this.cocU.value.set = (x, y, z) => V3.call(this.cocU.value, x, y * 1920 / this.crop.w, z * 1920 / this.crop.w);
    this.skyMat.fragmentShader = this.skyMat.fragmentShader.replace('(v-p.xy)*vec2(1.5,1.)', '(v-vec2(.5,.5))*vec2(1.11,.74)');
    this.skyMat.needsUpdate = true;
  }
  // the room is drawn once for each palette and mode. The lessons on a page share it
  studio(mode) { const key = mode + Q.a + Q.b; if (!rooms[key]) { super.studio(mode); rooms[key] = this.envs[mode]; } this.envs[mode] = rooms[key]; }
  // called between the parts of a lesson while it is being built: gives the page a turn when enough time has passed
  rest() { return performance.now() - (this.rested || 0) < 24 ? null : new Promise(ok => setTimeout(() => { this.rested = performance.now(); ok(); }, 0)); }
  _vig() {
    super._vig();
    this.fin.fragmentShader = this.fin.fragmentShader.replace('(v-vec2(.38,.52))*vec2(1.25,1.)', '(v-vec2(.5,.5))*vec2(.93,.74)');
    const W = this.rw, H = this.rh, half = (v, s) => (v ? Math.round(Math.log2(v * s)) : null), { ao, post } = this.passes;
    this.parts = [...ao, ...post].map(([m, t]) => ({ t, by: t ? Math.round(Math.log2(W / t.width)) : 0,
      u: [m.uniforms.px, m.uniforms.d].filter(Boolean).map(u => ({ v: u.value, x: half(u.value.x, W), y: half(u.value.y, H) })) }));
    // the light version for slow devices has no lens blur and no contact shadows
    const [pre, , , , , bri, b1, b2, fin] = post, m = pre[0];
    const flat = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, toneMapped: false, uniforms: m.uniforms, vertexShader: m.vertexShader, fragmentShader: m.fragmentShader.replace('texture2D(l,v).r)', '0.)') });
    this.full = this.passes; this.small = { ao: [], post: [[flat, pre[1]], bri, b1, b2, fin] };
    this.soft0 = pre[1].texture; this.soft1 = this.fin.uniforms.h.value;
  }
  lighter(on) { this.lite = on; this.passes = on ? this.small : this.full; this.fin.uniforms.h.value = on ? this.soft0 : this.soft1; }
  resize(w, h, css) {
    this.w = w; this.h = h; this.css = css;
    const sharp = Math.min(globalThis.devicePixelRatio || 1, 2), iw = Math.max(w, Math.round(css * sharp));
    this.ink.width = iw; this.ink.height = Math.round(iw * h / w);
    const W = this.rw = Math.max(64, Math.round(w / 4) * 4), H = this.rh = Math.max(48, Math.round(h / 4) * 4);
    this.renderer.setSize(W, H, false); this.ms.setSize(W, H);
    for (const p of this.parts) {
      if (p.t) p.t.setSize(W >> p.by, H >> p.by);
      for (const u of p.u) u.v.set(u.x === null ? 0 : 1 / (W >> u.x), u.y === null ? 0 : 1 / (H >> u.y));
    }
  }
  // the part of the slide to show, grown to fit a stage that is not 16 by 9
  frameOf(b) {
    let [x, y, w] = b.crop || this.crops[b.id] || usual, h = w * 9 / 16; const a = this.w / this.h;
    if (a < 16 / 9) { const q = w / a; y -= (q - h) / 2; h = q; } else { const q = h * a; x -= (q - w) / 2; w = q; }
    return { x, y, w, h };
  }
  pose(i, t) {
    const q = super.pose(i, t), c = this.crop = this.frameOf(this.beats[i]), k = this.lk;
    if (this.fadeIn(q.b, q.T)) k.dip = 0;
    this.camera.setViewOffset(1920, 1080, 1920 * (this.shift + k.sx) + c.x, c.y, c.w, c.h);
    return q;
  }
  // a lesson film opens from black. On a page the picture is already there
  fadeIn(b, T) { return b.fade ??= (() => { const d = (this.tracks.get(this.lk) || {}).dip, s = d && d.segs.find(s => s.to === 1 && s.dur === 0 && Math.abs(s.t0 - b.t0) < .01); return s ? 1.4 : 0; })(), T < b.t0 + b.fade; }
  shoot(to) { const k = this.lk, ao = k.ao; if (this.lite) k.ao = 0; super.shoot(to); k.ao = ao; }
  xy(p) {
    const v = (p.isObject3D ? p.getWorldPosition(new THREE.Vector3()) : p.isVector3 ? p.clone() : new THREE.Vector3(...p)).project(this.camera), c = this.crop;
    return [c.x + (v.x + 1) / 2 * c.w, c.y + (1 - v.y) / 2 * c.h, v.z];
  }
  // ---- labels
  big(size, least) { return Math.max(1, Math.min(1.75, least / (size * this.css / this.crop.w))); } // small screens get bigger letters
  finish({ T, c, b }) {
    const g = this.pen, W = this.ink.width, H = this.ink.height, k = this.lk, f = this.crop, s = W / f.w;
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H); if (k.hud <= .01) return;
    g.setTransform(s, 0, 0, s, -f.x * s, -f.y * s);
    for (const h of this.huds) { g.save(); h(g, T, c, b, this); g.restore(); }
    this.drawNotes(g);
    if (k.dip > .01) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'destination-out'; g.globalAlpha = k.dip; g.fillRect(0, 0, W, H); g.restore(); }
  }
  words(s, x, y, { size = 64, col = Q.white, w = 700, mono = false, al = 'left', a = 1, sh = true } = {}) {
    const n = { s, x, y, size, v: 0, col: new THREE.Color(col) }; this.flat.add(n);
    for (const q of ['v', 'size', 'col']) this.track(n, q);
    if (typeof x === 'number') { this.track(n, 'x'); this.track(n, 'y'); }
    this.hud((g, T, c, b, k) => {
      if (n.v < .004) return;
      const t = String(typeof n.s === 'function' ? n.s(T, c, k) : n.s), [px, py] = typeof n.x === 'function' ? n.x() : [n.x, n.y];
      g.globalAlpha = n.v * a; g.fillStyle = '#' + n.col.getHexString(); if (sh) { g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 16; }
      write(g, t, px, py, n.size * k.big(n.size, 11), { w, mono, al });
    });
    return n;
  }
  drawNotes(g) {
    const c = this.crop, L = c.x + 48, R = c.x + c.w - 50, SANS = '"Hanken Grotesk"', MONO = '"JetBrains Mono"';
    for (const n of this.notes) {
      if (n.v < .004) continue;
      const [x, y, far] = this.xy(typeof n.at === 'function' ? n.at() : n.at);
      if (far > 1 || x < c.x - 20 || x > c.x + c.w + 20 || y < c.y - 20 || y > c.y + c.h + 20) continue; // a label for something that is not in the picture
      const z = this.big(n.size, 11.5), s1 = n.size * z, s2 = n.size * .74 * Math.max(z, this.big(n.size * .74, 10)), sub = n.sub ? n.sub.split('\n') : [], f1 = `600 ${s1}px ${n.mono ? MONO : SANS}`, f2 = `400 ${s2}px ${SANS}`, key = n.title + z;
      if (n.Wt !== key) { g.font = f1; n.W = g.measureText(n.title).width; g.font = f2; for (const q of sub) n.W = Math.max(n.W, g.measureText(q).width); n.Wt = key; }
      const right = n.dx >= 0, side = right ? 1 : -1, v = n.v, a = clamp(v / .55), b = clamp((v - .4) / .6);
      const ex = right ? Math.min(x + n.dx, R - 40 - n.W) : Math.max(x + n.dx, L + 40 + n.W), top = c.y + s1 * (sub.length ? 1.2 : .7), foot = c.y + c.h - (sub.length ? s1 * .5 + s2 * (sub.length * 1.24 - .2) : s1 * .7);
      const ey = clamp(y + n.dy, Math.min(top, foot), foot), bx = ex + side * 26;
      g.save(); g.lineWidth = 2 * z; g.strokeStyle = g.fillStyle = n.line; g.globalAlpha = .95 * clamp(v * 4);
      if (n.dot) { g.beginPath(); g.arc(x, y, 5.5 * z, 0, TAU); g.fill(); g.globalAlpha *= .35; g.beginPath(); g.arc(x, y, 13 * z * smooth(a), 0, TAU); g.stroke(); g.globalAlpha = .95 * clamp(v * 4); }
      const Dx = ex - x, Dy = ey - y, L1 = Math.hypot(Dx, Dy) || 1, d = a * (L1 + 26), q = Math.min(1, d / L1);
      g.beginPath(); g.moveTo(x, y); g.lineTo(x + Dx * q, y + Dy * q); if (d > L1) g.lineTo(ex + side * (d - L1), ey); g.stroke();
      if (b > 0) {
        const tx = bx + side * 14 - (1 - smooth(b)) * side * 14, sh = sub.length ? s1 * .56 : 0;
        g.globalAlpha = smooth(b); g.textAlign = right ? 'left' : 'right'; g.textBaseline = 'middle'; g.shadowColor = 'rgba(0,0,0,.75)'; g.shadowBlur = 14;
        g.font = f1; g.fillStyle = n.col; g.fillText(n.title, tx, ey - sh);
        if (sub.length) { g.font = f2; g.fillStyle = Q.white; g.globalAlpha *= .88; sub.forEach((s, i) => g.fillText(s, tx, ey + s1 * .5 + i * s2 * 1.24)); }
      }
      g.restore();
    }
  }
}

export async function open(no, { w, h, css }) {
  Object.assign(Q, PAL.silicon); // each lesson then sets its own three colours
  setDetail(clamp(w / 1400, .72, 1));
  const [main, extra] = await Promise.all([LESSONS[no](), EXTRA[no] ? EXTRA[no]() : null, ready || (ready = studio())]);
  const k = new Live({ w, h, css: css || w, crops: CROPS[no] || {}, ...(main.opts || {}), gl }); gl = k.renderer; gl.debug.checkShaderErrors = false;
  const state = {}, view = { az: 0, el: 0, zoom: 1 };
  await main.default(k);
  const hits = extra ? extra.default(k, state) || [] : [];
  k.on(() => { const s = k.shot; s.az += view.az; s.el = clamp(s.el + view.el, Math.min(s.el, 6), Math.max(s.el, 84)); s.d /= view.zoom; });
  await k.finalize();
  k.resize(w, h, css || w);
  const ids = Object.fromEntries(k.beats.map((b, i) => [b.id, i])), ray = new THREE.Raycaster();
  let made = null;
  const canvas = document.createElement('div'); canvas.append(k.renderer.domElement, k.ink);
  return {
    canvas, gl: k.renderer.domElement, L: k.L, state, view, kit: k,
    has: id => id in ids,
    dur: id => k.beats[ids[id]].dur,
    start: () => 0,
    resize: (a, b, c) => k.resize(a, b, c || a),
    lighter: on => k.lighter(on),
    // gives the graphics chip its shaders and drawings before the first picture, while the page carries on
    ready(id) {
      return made ||= (async () => {
        const R = k.renderer, seen = new Set();
        if (R.extensions.has('KHR_parallel_shader_compile')) { k.pose(ids[id], 0); R.setRenderTarget(k.ms); await R.compileAsync(k.scene, k.camera); R.setRenderTarget(null); }
        k.scene.traverse(o => { for (const m of [o.material].flat()) for (const key in m) if (m[key] && m[key].isTexture) seen.add(m[key]); });
        for (const t of seen) { R.initTexture(t); await k.rest(); }
        if (last) { last(); last = null; }
      })();
    },
    draw(id, t, snap) { k.snap = !!snap; k.frame(ids[id], t); return { burst: 0, colour: '#050608' }; },
    // what is under a point (0 to 1 across and down) in an interactive scene
    pick(id, x, y) {
      const mine = hits.filter(q => q.beat === id && q.o.visible);
      if (!mine.length) return null;
      ray.setFromCamera(new THREE.Vector2(x * 2 - 1, 1 - y * 2), k.camera);
      const hit = ray.intersectObjects(mine.map(q => q.o), true)[0];
      for (let o = hit && hit.object; o; o = o.parent) { const q = mine.find(m => m.o === o); if (q) return q.act; }
      return null;
    },
    // the finished picture with its labels, for the still pictures
    picture(type, quality) {
      const cv = document.createElement('canvas'), g = cv.getContext('2d'); cv.width = k.ink.width; cv.height = k.ink.height;
      g.imageSmoothingQuality = 'high'; g.drawImage(k.renderer.domElement, 0, 0, cv.width, cv.height); g.drawImage(k.ink, 0, 0); return cv.toDataURL(type, quality);
    },
    close() { if (last) last(); last = clear(k); forget(); },
  };
}
