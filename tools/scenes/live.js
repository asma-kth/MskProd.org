// The 3D stage for lesson pages. One stage, one canvas and one lesson at a time.
// Loaded by scene.js only when a page has a 3D figure in view.
import { THREE, Kit, loadFonts, clamp } from 'studio/kit.js';
import { extras } from './extras.js';
import { LESSONS, EXTRA } from './lessons.js';

let fonts = null;

function resize(k, w, h) {
  k.w = w; k.h = h;
  k.renderer.setSize(w, h, false);
  k.ms.setSize(w, h);
  const a = Math.max(2, Math.round(w / 8)), b = Math.max(2, Math.round(h / 8));
  k.rt.forEach(t => t.setSize(a, b));
  k.passes[0][0].uniforms.d.value.set(1 / w, 1 / h);
  k.passes[1][0].uniforms.d.value.set(1 / a, 0);
  k.passes[2][0].uniforms.d.value.set(0, 1 / b);
  k.camera.aspect = w / h;
  // Scenes are drawn to fill a 4 by 3 picture. A narrower one is zoomed out to keep the sides.
  k.camera.zoom = Math.min(1, (w / h) / (4 / 3));
}

export async function open(no, { w, h }) {
  const [main, extra] = await Promise.all([LESSONS[no](), EXTRA[no] ? EXTRA[no]() : null, fonts || (fonts = loadFonts())]);
  const k = new Kit(document.createElement('canvas'), { w, h, L: 4, shift: 0, ...(main.opts || {}) });
  k.shift = 0;
  let burst = 0;
  k.fx = { col: k.fx.col, get flash() { return 0; }, set flash(v) { burst = v; } };
  main.default(k);
  const state = {}, view = { az: 0, el: 0, zoom: 1 };
  let hits = [];
  if (extra) hits = extras(k, extra.default, state);
  // the real hardware models decode the colours of every picture in the shader. Key Stage 3 pictures are already decoded, so they opt out
  if (no[0] === 'k') k.scene.traverse(o => { for (const m of [o.material].flat()) if (m && m.map && m.map.colorSpace === THREE.SRGBColorSpace) m.defines = { ...m.defines, LINEARMAP: '' }; });
  k.on((T, c, b) => {
    const s = k.shot;
    if (!b.world) s.d *= 1.1; // the lessons were framed for a wider picture
    s.az += view.az; s.el = clamp(s.el + view.el, Math.min(s.el, 3), Math.max(s.el, 82)); s.d /= view.zoom;
  });
  k.finalize();
  resize(k, w, h);
  const ids = Object.fromEntries(k.beats.map((b, i) => [b.id, i]));
  const ray = new THREE.Raycaster();
  return {
    canvas: k.renderer.domElement, L: k.L, state, view, kit: k,
    has: id => id in ids,
    dur: id => k.beats[ids[id]].dur,
    // a step that opens with a jump to another place starts just after the jump
    start(id) {
      const b = k.beats[ids[id]], q = (k.tracks.get(k.fx) || {}).flash;
      const s = q && q.segs.find(s => s.to === 1 && s.t0 + s.dur >= b.t0 && s.t0 + s.dur < b.t0 + 1.2);
      return s ? s.t0 + s.dur - b.t0 + .02 : 0;
    },
    resize: (a, b) => resize(k, a, b),
    // draws beat `id` at `t` seconds; snap makes moving parts jump to where they belong
    draw(id, t, snap) { k.snap = !!snap; k.frame(ids[id], t); return { burst, colour: '#' + k.fx.col.getHexString() }; },
    // what is under a point (0 to 1 across and down) in an interactive scene
    pick(id, x, y) {
      const mine = hits.filter(q => q.beat === id && q.o.visible); // what is hidden cannot be pressed
      if (!mine.length) return null;
      ray.setFromCamera(new THREE.Vector2(x * 2 - 1, 1 - y * 2), k.camera);
      const hit = ray.intersectObjects(mine.map(q => q.o), true)[0];
      if (!hit) return null;
      for (let o = hit.object; o; o = o.parent) { const q = mine.find(m => m.o === o); if (q) return q.act; }
      return null;
    },
    close() { k.renderer.dispose(); k.renderer.forceContextLoss(); },
  };
}