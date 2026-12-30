// The room that shiny metal reflects: a dark photo studio with a pale floor, one round softbox
// and one small lamp, worked out in code. It takes the place of the engine's photograph of a studio.
import { DataTexture, FloatType, RGBAFormat, LinearFilter, RepeatWrapping } from 'three';

const mix = (a, b, p) => a + (b - a) * p, step = (a, b, x) => { const p = Math.min(1, Math.max(0, (x - a) / (b - a))); return p * p * (3 - 2 * p); };

function brightness(u, v) { // u goes round the room, v from the ceiling to the floor
  const fold = .5 + .5 * Math.sin(u * 420) * Math.sin(u * 97 + 1);
  let c = v < .3 ? .005 : .008 + .012 * fold; // black ceiling, black curtains
  const wall = step(.13, .15, u) * step(.375, .355, u) * step(.365, .39, v); // a pale wall behind the camera
  c = mix(c, .38, wall);
  c = mix(c, mix(.4, .66, step(.74, 1, v)), step(.715, .745, v)); // pale floor
  const bar = Math.abs(v - (.17 + .35 * (u - .25) * (u - .25) * 8)) < .008 && u > .1 && u < .42 ? .5 : 0; // rail on the ceiling
  c = Math.max(c, bar);
  const box = Math.hypot((u - .672) * 2, v - .461); c = mix(c, 14, step(.134, .126, box)); // softbox
  const lamp = Math.hypot((u - .225) * 2, v - .266); return c + 900 * step(.03, .012, lamp);
}

export class EXRLoader {
  async loadAsync() {
    const w = 512, h = 256, d = new Float32Array(w * h * 4);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const c = brightness((x + .5) / w, 1 - (y + .5) / h), i = (y * w + x) * 4;
      d[i] = c * .87; d[i + 1] = c; d[i + 2] = c * 1.12; d[i + 3] = 1;
    }
    const t = new DataTexture(d, w, h, RGBAFormat, FloatType);
    t.minFilter = t.magFilter = LinearFilter; t.wrapS = RepeatWrapping; t.needsUpdate = true; return t;
  }
}
