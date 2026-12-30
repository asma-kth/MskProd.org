// The studio's texture tools for a page: quicker loops that make the same pictures, and pictures no bigger than a page can show.
import { cnv, T } from 'studio/tex.js';
import { rng } from 'studio/kit.js';

// pixels for each unit of a drawing w by h that asked for S, using at most `most` pixels in all
let detail = 1; export const setDetail = v => { detail = v; };
export const fit = (w, h, S, most) => Math.min(S * .8 * detail, Math.sqrt(most / (w * h)) * detail);
// a drawing that never changes is not kept once the graphics chip has it
export const drop = set => { for (const t of Object.values(set)) t.onUpdate = () => { t.image.width = t.image.height = 1; t.onUpdate = null; }; return set; };

// a picture of heights (black low, white high) turned into a picture of slopes
export function N(c, k = 1) {
  const w = c.width, h = c.height, a = c.getContext('2d').getImageData(0, 0, w, h).data, n = w * h, f = k * .012;
  const [o, q] = cnv(w, h), d = q.createImageData(w, h), out = new Uint32Array(d.data.buffer), z = new Uint8Array(n);
  for (let i = 0, j = 0; i < n; i++, j += 4) z[i] = a[j];
  for (let y = 0, i = 0; y < h; y++) {
    const up = y ? w : 0, down = y < h - 1 ? w : 0;
    for (let x = 0; x < w; x++, i++) {
      const p = z[x ? i - 1 : i] - z[x < w - 1 ? i + 1 : i], r = z[i + down] - z[i - up];
      if (!p && !r) { out[i] = 0xffff8080; continue; } // flat, like most of a board
      const dx = p * f, dy = r * f, l = 127.5 / Math.sqrt(dx * dx + dy * dy + 1);
      out[i] = 0xff000000 | Math.round(l + 127.5) << 16 | Math.round(dy * l + 127.5) << 8 | Math.round(dx * l + 127.5);
    }
  }
  q.putImageData(d, 0, 0); return T(o, false);
}

// fine grain on a picture. sc: how many pixels in a row share a grain
export function noise(g, w, h, amp = 10, seed = 1, sc = 1) {
  const d = g.getImageData(0, 0, w, h), a = d.data, R = rng(seed), step = 4 * sc;
  for (let i = 0; i < a.length; i += step) {
    const n = Math.round((R() - .5) * amp); if (!n) continue;
    for (let j = i, e = Math.min(i + step, a.length); j < e; j += 4) { a[j] += n; a[j + 1] += n; a[j + 2] += n; }
  }
  g.putImageData(d, 0, 0);
}
