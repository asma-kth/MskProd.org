// Helpers for the scenes that only the website has: worlds built beside the lesson's own.
import { THREE, C, clamp, lerp, label, put } from 'studio/kit.js';
import * as P from 'studio/props.js';
import * as S from 'studio/common.js';

export function extras(k, build, state) {
  const worlds = {}, hits = [], live = {};
  let n = 0, last = null, before = 0;
  const X = {
    k, state,
    world(name, { mood = 'day', floor = '#DCE9EA' } = {}) {
      const g = new THREE.Group(); g.position.x = 4000 + 500 * n++; k.add(g);
      if (floor) g.add(P.ground(k, floor, 90));
      worlds[name] = { g, mood }; g.visible = false;
      return g;
    },
    // a step: camera position is given relative to the world
    beat(id, name, dur, cam, fn) {
      const { g, mood } = worlds[name];
      const at = c => ({ az: 0, el: 20, d: 20, f: 32, ...c, t: [g.position.x + c.t[0], c.t[1], c.t[2]] });
      const B = k.beat(id, { dur }, b => {
        S.moodTo(b, mood, 0, 0);
        b.set(k.pov, { v: 0 }, 0); b.set(k.fx, { flash: 0 }, 0);
        const [from, to] = Array.isArray(cam) ? cam : [cam, null];
        b.cam({ sway: 1, ...at(from) }, 0, 0);
        if (to) b.cam(at(to), .02, Math.min(dur - .1, 2.2), 'io');
        if (fn) fn(b);
      });
      B.world = name;
    },
    // runs each frame while the step is showing: fn(state, dt)
    live(id, fn) { live[id] = fn; },
    // tapping `o` in the picture does the same as the control: act is [key, value] or [key] to flip
    hit(beat, o, ...act) { hits.push({ beat, o, act }); return o; },
    // a value that glides to its target
    glide(v = 0, rate = 9) { return { v, to(x, dt) { this.v = k.snap || dt > .5 ? x : lerp(this.v, x, 1 - Math.exp(-rate * dt)); if (Math.abs(this.v - x) < .0005) this.v = x; return this.v; } }; },
    tag(g, t, at, o = {}) { const l = label(t, { h: .6, bg: C.cream, color: C.deep, r: .5, pad: .5, weight: 700, ...o }); l.position.set(...at); g.add(l); k.face(l); return l; },
    // a name tag on a thin stalk that points at a part
    pin(g, t, at, up = 2, o = {}) {
      const s = new THREE.Mesh(new THREE.CylinderGeometry(.035 * (o.k || 1), .035 * (o.k || 1), up, 8), new THREE.MeshBasicMaterial({ color: '#0F2026' }));
      s.position.set(at[0], at[1] + up / 2, at[2]);
      const dot = new THREE.Mesh(new THREE.SphereGeometry(.12 * (o.k || 1), 16, 12), new THREE.MeshBasicMaterial({ color: '#F2836B' })); dot.position.set(...at);
      const l = X.tag(g, t, [at[0], at[1] + up + (o.h || .6) * .6, at[2]], o);
      return [s, dot, l];
    },
    // a picture that can be redrawn: d.draw(fn) with fn(context, width, height)
    screen(w, h, px = 128) {
      const cv = document.createElement('canvas'); cv.width = Math.round(w * px); cv.height = Math.round(h * px);
      const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, transparent: true, toneMapped: false }));
      let key = null; m.renderOrder = 2;
      m.draw = (id, fn) => { if (id === key) return; key = id; const g = cv.getContext('2d'); g.clearRect(0, 0, cv.width, cv.height); fn(g, cv.width, cv.height); t.needsUpdate = true; };
      m.words = (s, col = C.ink, bg = null, mono = false) => m.draw(s + col + bg, (g, W, H) => {
        if (bg) { g.fillStyle = bg; g.beginPath(); g.roundRect(2, 2, W - 4, H - 4, H * .24); g.fill(); }
        let z = H * .62; const f = () => { g.font = (mono ? '600 ' : '700 ') + z + 'px ' + (mono ? '"JetBrains Mono"' : 'Poppins'); return g.measureText(s).width; };
        f(); while (f() > W * .9 && z > 8) z *= .94;
        g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, W / 2, H * .53);
      });
      return m;
    },
  };
  build(k, X);
  k.on((T, c, b) => {
    for (const n in worlds) worlds[n].g.visible = b.world === n;
    if (!b.world) { last = null; return; }
    const now = performance.now() / 1000, dt = b.id !== last ? 1 : clamp(now - before, 0, .12);
    before = now; last = b.id;
    if (live[b.id]) live[b.id](state, k.snap ? 1 : dt, T);
  });
  return hits;
}
export { put };
