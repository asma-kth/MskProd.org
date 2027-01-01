// Parts that several Key Stage 3 scenes share: colours, windows, arrows, code boards, Scratch style blocks and plinths.
import { THREE, C, clamp, put, grp, box, cyl, cone, ball, torus, caps, mat, glow, label, paint, tube, curve, wire, extrude, shape2 } from 'studio/kit.js';
import * as P from 'studio/props.js';
import { makePixel } from 'studio/pixel.js';

// one job, one colour, in every lesson
export const K = { in: '#2F7FD6', pro: '#7A5BC7', out: '#DD6B3C', keep: '#2E8F63', good: '#2E8F63', bad: '#D0453A', gold: '#FFC857', teal: '#02848B', navy: '#17324D', pink: '#D9527E', ink: '#23343B', paper: '#FFFDF6' };
const UP = new THREE.Vector3(0, 1, 0);

// ------------------------------------------------------------------ flat drawing
export const rr = (g, x, y, w, h, r, col) => { g.fillStyle = col; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); };
export const say = (g, t, x, y, z, col = K.ink, { w = 700, mono = false, a = 'left' } = {}) => { g.fillStyle = col; g.font = `${mono ? 600 : w} ${z}px ${mono ? '"JetBrains Mono"' : 'Poppins'}`; g.textAlign = a; g.textBaseline = 'middle'; g.fillText(t, x, y); };
export const dot = (g, x, y, r, col) => { g.fillStyle = col; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
export const poly = (g, pts, col) => { g.fillStyle = col; g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fill(); };
// Pixel's face, s wide, centred on x, y
export function catFace(g, x, y, s, { happy = false, tone = null } = {}) {
  const u = s / 2, t = tone || ['#58BFC4', '#02848B', '#016065', '#D7C4E2', '#B892C8'];
  g.save(); g.translate(x, y); g.scale(u, u); g.lineWidth = .05;
  for (const q of [-1, 1]) { g.save(); g.scale(q, 1); poly(g, [[.3, -.6], [.82, -.5], [.74, -1.22]], t[1]); poly(g, [[.44, -.64], [.72, -.58], [.68, -1]], t[4]); g.restore(); }
  const q = g.createLinearGradient(-.6, -.8, .5, .8); q.addColorStop(0, t[0]); q.addColorStop(.5, t[1]); q.addColorStop(1, t[2]); g.fillStyle = q; g.beginPath(); g.roundRect(-1, -.78, 2, 1.58, .62); g.fill();
  g.save(); g.beginPath(); g.roundRect(-1, -.78, 2, 1.58, .62); g.clip(); const c = g.createLinearGradient(-.6, -.8, .6, -.2); c.addColorStop(0, '#EBDDF2'); c.addColorStop(1, t[4]); g.fillStyle = c; g.fillRect(-1, -.8, 2, .5); g.restore();
  for (const e of [-1, 1]) {
    if (happy) { g.strokeStyle = '#2E2545'; g.lineWidth = .08; g.lineCap = 'round'; g.beginPath(); g.arc(e * .38, .12, .17, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); } else { g.fillStyle = '#2E2545'; g.beginPath(); g.ellipse(e * .38, .06, .22, .27, 0, 0, 7); g.fill(); dot(g, e * .38 - .07, -.04, .08, '#FFFDF8'); dot(g, e * .38 + .08, .17, .04, '#CDB9E6'); }
    g.globalAlpha = .55; g.fillStyle = '#F2A6B8'; g.beginPath(); g.ellipse(e * .66, .34, .11, .07, 0, 0, 7); g.fill(); g.globalAlpha = 1;
  }
  g.fillStyle = '#014B4F'; g.beginPath(); g.ellipse(0, .33, .06, .04, 0, 0, 7); g.fill(); g.strokeStyle = '#014B4F'; g.lineWidth = .045; g.lineCap = 'round'; for (const e of [-1, 1]) { g.beginPath(); g.arc(e * .09, .38, .09, .2, Math.PI - .2); g.stroke(); }
  g.restore();
}

// ------------------------------------------------------------------ things to show words and pictures on
// a program window: draw(g, W, H, top) fills the part under the title bar
export function pane(w, h, draw, { title = '', bar = '#23505A', bg = '#FFFFFF', px = 130, t = .16, ink = '#FFFFFF' } = {}) {
  const face = paint(w, h, (g, W, H) => { const b = .46 * px; g.save(); g.beginPath(); g.roundRect(0, 0, W, H, .14 * px); g.clip(); g.fillStyle = bg; g.fillRect(0, 0, W, H); g.fillStyle = bar; g.fillRect(0, 0, W, b); ['#F2836B', '#FFC857', '#3DB58A'].forEach((c, i) => dot(g, (.28 + i * .26) * px, b / 2, .08 * px, c)); if (title) say(g, title, 1.1 * px, b / 2 + 2, .25 * px, ink); draw(g, W, H, b); g.restore(); }, px);
  face.position.z = t / 2 + .012; return Object.assign(grp(box(w + .1, h + .1, t, mat(bar, { rough: .5 }), .07), face), { w, h });
}
// a card that stands or hangs: one or more lines of words on a coloured slab
export function card(txt, { h = .5, col = K.teal, ink = '#FFFFFF', w = 0, tall = 0, t = .16, mono = false, pad = .5 } = {}) {
  const l = label(txt, { h, color: ink, weight: 800, mono }), W = Math.max(w, l.userData.w + h * pad * 2), H = Math.max(tall, l.userData.h + h * pad * .7); l.position.z = t / 2 + .012;
  return Object.assign(grp(box(W, H, t, mat(col, { rough: .5 }), Math.min(.12, H * .2)), l), { w: W, h: H });
}
// a block to stand things on, with its name along the front. The top is at y = h
export function plinth(txt, col, { w = 3, h = .9, d = 3, th = .46 } = {}) { const l = label(txt, { h: th, color: '#FFFFFF', weight: 800 }); const g = grp(put(box(w, h, d, mat(col, { rough: .5 }), .12), 0, h / 2, 0), put(l, 0, h / 2, d / 2 + .012)); if (l.userData.w > w * .92) l.scale.setScalar(w * .92 / l.userData.w); return g; }

// ------------------------------------------------------------------ arrows
const aim = (q, c, v) => { q.position.copy(c.getPointAt(clamp(v))); q.quaternion.setFromUnitVectors(UP, c.getTangentAt(clamp(v, .002, .998))); };
export function arrow(pts, col = C.coral, { r = .08, head = .3, bend = 0 } = {}) { const c = bend ? wire(pts, bend) : curve(pts), m = mat(col, { rough: .45, em: col, emi: .15 }), q = cone(head * .8, head * 1.7, m); aim(q, c, 1); return Object.assign(grp(tube(c, r, m, 60), q), { c }); }
// an arrow that draws itself: a.go(b, at, seconds)
export function grow(k, pts, col = C.coral, { r = .08, head = .3, bend = 0, v = 0 } = {}) {
  const c = pts.isCurve ? pts : bend ? wire(pts, bend) : curve(pts), S = 80, m = mat(col, { rough: .45, em: col, emi: .2 }), t = tube(c, r, m, S), q = cone(head * .8, head * 1.7, m), g = grp(t, q), st = { v }; k.track(st, 'v');
  k.on(() => { const p = clamp(st.v); g.visible = p > .01; t.geometry.setDrawRange(0, Math.round(p * S) * 60); aim(q, c, p); });
  return Object.assign(g, { st, c, go: (b, at = 0, d = .8, to = 1) => b.to(st, { v: to }, at, d, 'sine') });
}

// ------------------------------------------------------------------ code
// a board of Python with a bar that marks the line being run
export function code(k, g, lines, at, { h = .5, nums = true, ry = 0, rx = 0, ...o } = {}) {
  const B = P.codeBoard(lines, { h, nums, ...o }), bar = box(B.W - .18, B.G * .94, .03, mat('#1D6F7B', { em: '#1D6F7B', emi: .4 }), .01); bar.position.set(0, B.y(0), .1185); B.add(bar); k.off(bar); put(B, ...at, rx, ry); g.add(B);
  return Object.assign(B, { bar, mark: (b, i, t = 0, d = .25) => { b.show(bar, t, .15, 'o').to(bar, { y: B.y(i) }, t, d); return b; }, clear: (b, t = 0) => b.hide(bar, t, .2) });
}
// what a program prints: lines appear one at a time with s.line(b, i, at)
export function shell(k, g, lines, at, { w = 5, h = .42, title = 'Output', cols = [], ry = 0, rows = lines.length } = {}) {
  const G = h * 1.5, H = rows * G + 1, s = grp(put(box(w + .16, H + .16, .2, mat('#C9D6DA', { rough: .5 }), .1), 0, 0, -.05), put(box(w, H, .2, mat('#FFFFFF', { rough: .6 }), .08), 0, 0, 0), put(box(w, .5, .22, mat('#3C5A64', { rough: .5 }), .07), 0, H / 2 - .25, .002)), t = label(title, { h: .28, color: '#FFFFFF' }); t.position.set(-w / 2 + .25 + t.userData.w / 2, H / 2 - .25, .13); s.add(t);
  s.L = lines.map((x, i) => { const l = label(x || ' ', { h, mono: true, color: cols[i] || K.ink }); l.position.set(-w / 2 + .2 + l.userData.w / 2, H / 2 - .5 - G * (i + .62), .12); s.add(l); k.off(l); return l; });
  put(s, ...at, 0, ry); g.add(s); return Object.assign(s, { w, H, line: (b, i, t = 0) => b.show(s.L[i], t, .25, 'o') });
}

// ------------------------------------------------------------------ Scratch style blocks
export const CAT = { motion: ['#3F87EC', '#FFFFFF'], looks: ['#9160F2', '#FFFFFF'], event: ['#FFBF00', '#3B2A00'], control: ['#FFAB19', '#3B2A00'], sensing: ['#5CB1D6', '#0B2431'], operator: ['#59C059', '#0C2A0D'], data: ['#FF8C1A', '#3B2000'] };
const notch = (x, y, s = 1) => [[x + .35, y], [x + .47, y - .17 * s], [x + .87, y - .17 * s], [x + .99, y]];
function words(txt, ink, h) { // "say [Hello!] for (2) seconds": square brackets hold words, round ones numbers, angle ones a yes or no question
  const g = grp(); let x = 0; const th = h * .42;
  for (const q of txt.match(/\[[^\]]*\]|\([^)]*\)|\{[^}]*\}|[^[({]+/g)) {
    const t = q.trim(); if (!t) continue; let o;
    if (t === '⚑') { o = grp(put(cyl(.025, .025, h * .62, mat('#8A5A12'), 8), -h * .2, 0, .03), put(extrude(shape2([[0, 0], [h * .5, -h * .13], [0, -h * .3]], .03), .05, mat('#3DB04B', { rough: .5 }), .01), -h * .2, h * .3, .03)); o.userData.w = h * .6; } else if ('[('.includes(t[0])) o = label(t.slice(1, -1) || '  ', { h: th * .95, color: '#2B3A42', bg: '#FFFFFF', r: t[0] === '(' ? .9 : .22, pad: .34, weight: 700 });
    else if (t[0] === '{') { const l = label(t.slice(1, -1), { h: th * .95, color: CAT.sensing[1], weight: 800 }), w = l.userData.w + h * .5, a = h * .33, op = /[<>=]/.test(t), m = mat(CAT[op ? 'operator' : 'sensing'][0], { rough: .5 }); l.position.z = .06; o = grp(extrude(shape2([[-w / 2, 0], [-w / 2 + a, -a], [w / 2 - a, -a], [w / 2, 0], [w / 2 - a, a], [-w / 2 + a, a]], .03), .06, m, .01), l); o.userData.w = w; } else o = label(t, { h: th, color: ink, weight: 800 });
    const w = o.userData.w; o.position.x = x + w / 2; x += w + h * .1; g.add(o);
  }
  g.w = x - h * .1; return g;
}
// one block. mouths: heights of the gaps that hold other blocks (repeat has one, if and else has two)
export function block(cat, txt, { h = .9, mouths = null, hat = false, w = 0, mid = '', t = .44, last = false } = {}) {
  const [col, ink] = CAT[cat], W0 = words(txt, ink, h), W = Math.max(w, W0.w + h * .62, 1.7), arm = h * .4; let y = 0;
  const pts = []; if (hat) pts.push([0, 0], [.12, h * .22], [.55, h * .36], [1.05, h * .3], [1.45, 0]); else pts.push([0, 0], ...notch(0, 0)); pts.push([W, 0]);
  const g = grp(), m = mat(col, { rough: .45, uniq: 1, em: col, emi: .04 });
  const back = (x, y) => notch(x, y).reverse();
  if (mouths) mouths.forEach((q, i) => { pts.push([W, y - h], ...back(arm, y - h), [arm, y - h], [arm, y - h - q], ...notch(arm, y - h - q), [W, y - h - q]); y -= h + q; if (i < mouths.length - 1 && mid) { const e = words(mid, ink, h); e.position.set(h * .3, y - h / 2, t / 2 + .05); g.add(e); } });
  const foot = mouths ? h * .5 : h; y -= foot; pts.push([W, y], ...(last ? [] : back(0, y)), [0, y]);
  const body = extrude(shape2(pts, .06), t, m, .03); W0.position.set(h * .3, -h / 2, t / 2 + .05); g.add(body, W0);
  return Object.assign(g, { W, H: -y, h, arm, body });
}
// a stack of blocks from a list: [category, words, inside, otherwise]. s.B holds them in the order they run
export function script(list, { h = .9 } = {}) {
  const g = grp(), B = []; let y = 0;
  const tall = l => l.reduce((t, [, , a, b]) => t + (a ? h + tall(a) + (b ? h + tall(b) : 0) + h * .5 : h), 0);
  const lay = (l, x, y0) => { let y = y0; for (const [c, txt, a, b] of l) { const q = block(c, txt, { h, hat: txt.startsWith('when'), mouths: a ? [tall(a), ...(b ? [tall(b)] : [])] : null, mid: b ? 'else' : '' }); q.position.set(x, y, 0); g.add(q); B.push(q); if (a) { lay(a, x + q.arm, y - h); if (b) lay(b, x + q.arm, y - h - tall(a) - h); } y -= q.H; } return y; };
  y = lay(list, 0, 0); return Object.assign(g, { B, H: -y, W: Math.max(...B.map(q => q.W + q.position.x)) });
}
// the block that is running comes forward and lights up. light() does the same in a live scene
export const light = (q, on) => { q.body.material.emissiveIntensity = on ? .55 : .04; q.position.z = on ? .4 : 0; };
export const run = (b, q, at = 0, d = .5) => b.to(q, { z: .5 }, at, .15, 'o').to(q.body, { em: .5 }, at, .15).to(q, { z: 0 }, at + d, .2).to(q.body, { em: .04 }, at + d, .2);

// ------------------------------------------------------------------ characters and signs
export function pixel(k, g, at, { s = 1, turn = 0 } = {}) { const px = makePixel(k, { scale: s }); px.root.position.set(...at); px.root.rotation.y = turn * Math.PI / 180; g.add(px.root); return px; }
export const table = (w, d, col = '#D9A877') => grp(put(box(w, .5, d, mat(col, { rough: .7 }), .14), 0, -.25, 0));
export const ring = (r, col = C.sun) => { const t = torus(r, .07, glow(col, .7)); t.rotation.x = Math.PI / 2; return t; };
export const yes = (s = 1) => P.tick(s), no = (s = 1) => P.cross(s);
export { P };

// ------------------------------------------------------------------ moving along the floor
// a thick line that follows points [x, z]. t.set(points, far) draws that much of it and returns where it stops: [x, z, turn]
export function trail(n, col = C.coral, { w = .28, y = .05 } = {}) {
  const m = mat(col, { rough: .5, em: col, emi: .15 }), g = grp(), S = [...Array(n)].map(() => { const b = box(1, .07, w, m, .02); g.add(b); return b; });
  g.set = (pts, far) => {
    let left = far, at = [pts[0][0], pts[0][1], 0], i = 0;
    for (const b of S) {
      const p = pts[i], q = pts[++i]; b.visible = false; if (!q || left <= 1e-5) continue;
      const d = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1e-5, f = Math.min(1, left / d), a = Math.atan2(p[1] - q[1], q[0] - p[0]), x = (q[0] - p[0]) * f, z = (q[1] - p[1]) * f;
      b.visible = true; b.scale.x = d * f + w * .9; b.position.set(p[0] + x / 2, y + i * .0005, p[1] + z / 2); b.rotation.y = a; at = [p[0] + x, p[1] + z, a]; left -= d * f;
    }
    return at;
  };
  return g;
}
// the same line in an animated step: p.st.v is how far it has got
export function path(k, pts, col, o) { const t = trail(pts.length - 1, col, o), st = { v: 0 }; k.track(st, 'v'); k.on(() => t.set(pts, st.v)); return Object.assign(t, { st }); }
// seconds since the setting changed. In a still picture it is always the end
export const clock = k => { let was = null, t = 0; return (key, dt, end = 99) => { key = String(key); if (key !== was) { t = k.snap ? end : 0; was = key; } else t = k.snap ? end : Math.min(end, t + Math.min(dt, .12)); return t; }; };
// Pixel runs a list of moves in a live scene: each is [seconds, from, to] with [x, y, z, turn in degrees]
export function walker(px) { const r = px.root, lay = (a, b, q) => a + (b - a) * q; return (t, moves) => { let m = moves[0], q = 0; for (const x of moves) { m = x; if (t <= x[0]) { q = t / x[0]; break; } t -= x[0]; q = 1; } const [, a, b, hop = 0] = m, s = q * q * (3 - 2 * q); r.position.set(lay(a[0], b[0], s), lay(a[1], b[1], s) + Math.abs(Math.sin(Math.PI * q * hop)) * .22, lay(a[2], b[2], s)); r.rotation.y = lay(a[3], b[3], s) * Math.PI / 180; }; }
// flat ground with squares, like the Scratch stage
export function mats(w, d, s, a = '#F7FBEF', b = '#E4F0D3') { const o = paint(w, d, (g, W, H) => { g.fillStyle = a; g.fillRect(0, 0, W, H); const u = W / (w / s); g.fillStyle = b; for (let i = 0; i * u < W; i++) for (let j = 0; j * u < H; j++) if ((i + j) % 2) g.fillRect(i * u, j * u, u, u); }, 40, { lit: true, alpha: false }); o.rotation.x = -Math.PI / 2; o.position.y = .012; o.receiveShadow = true; return grp(o); }

// ------------------------------------------------------------------ a friendly dog, facing +z
export function dog(k, s = 1) {
  const fur = mat('#D99A5B', { rough: .8 }), dark = mat('#8A5530', { rough: .8 }), cream = mat('#FBEBD3', { rough: .8 }), bk = mat('#2A2420', { rough: .25 }), g = grp(), body = grp(), head = grp();
  const b = ball(.5, fur, 32); b.scale.set(.82, .8, 1.25); b.position.y = .74; const ch = ball(.34, cream, 24); ch.position.set(0, .68, .42); body.add(b, ch);
  for (const x of [-1, 1]) for (const z of [-1, 1]) body.add(put(box(.2, .5, .22, x * z > 0 ? fur : cream, .08), x * .24, .25, z * .36));
  const h = ball(.46, fur, 32); h.scale.set(1, .94, .92); const sn = ball(.24, cream, 24); sn.scale.set(1, .78, 1.1); sn.position.set(0, -.12, .42); head.add(h, sn, put(ball(.085, bk, 16), 0, -.03, .66));
  for (const x of [-1, 1]) { const e = ball(.2, dark, 20); e.scale.set(.5, 1.25, .8); e.position.set(x * .46, .02, -.02); e.rotation.z = x * .22; head.add(e, put(ball(.075, bk, 16), x * .18, .1, .385), put(ball(.024, glow('#FFFFFF', .8), 10), x * .18 - .02, .14, .45)); }
  const patch = ball(.19, dark, 18); patch.scale.set(.9, 1, .4); patch.position.set(.19, .12, .32); head.add(patch); head.position.set(0, 1.32, .5);
  const tail = grp(put(caps(.07, .34, fur), 0, .2, 0)); tail.position.set(0, .95, -.55); tail.rotation.x = -.6; body.add(tail); g.add(body, head);
  k.on((T, c) => { tail.rotation.z = .5 * Math.sin(Math.PI * 2 * 3 * c / k.L); head.rotation.z = .05 * Math.sin(Math.PI * 2 * c / k.L); });
  g.scale.setScalar(s); return Object.assign(grp(g), { head, body, tail });
}

// ------------------------------------------------------------------ sorting: which block does it belong on?
// Tall blocks with a name on the front. The thing to sort waits in the air, then lands on the block that was chosen.
// pads: [[name, colour, words]]. items: { name: { make, words } }. judge(item, pad) says whether it fits. ask is the question at the top
export function sorter(k, X, id, world, g, { pads, items, key, job, judge, ask = '', th = .86, face = false, turn = -.35, tall = 2.5 }) {
  const n = pads.length, [w, gap] = { 2: [6.5, 6.9], 3: [4.55, 4.8], 4: [3.45, 3.66] }[n], H = 2.3, top = H + .13, home = [0, 5, 1.2], at = q => [(pads.findIndex(p => p[0] === q) - (n - 1) / 2) * gap, top, -.3];
  pads.forEach(([q, col, t]) => { const p = grp(plinth(t || q, col, { w, h: H, d: 3.4, th }), put(box(w - .5, .16, 2.8, mat('#FFFDF6', { rough: .6 }), .06), 0, H + .04, 0)); p.position.set(at(q)[0], 0, -.3); g.add(p); X.hit(id, p, job, q); });
  // every item is made to fit its block, whatever size it was built
  const B = new THREE.Box3(), V = new THREE.Vector3(), dv = Object.entries(items).map(([q, { make }]) => { const o = make(), r = grp(o); o.rotation.y = face ? 0 : turn; r.updateMatrixWorld(true); B.setFromObject(r); B.getSize(V); const f = Math.min((w - .25) / V.x, tall / V.y, 1.7), big = Math.min(7.2 / V.x, 2.7 / V.y, 2.4); o.position.x -= (B.min.x + B.max.x) / 2; o.position.y -= B.min.y; g.add(r); if (face) k.face(r); return { q, r, f, big, h: V.y }; });
  const gx = X.glide(0, 8), gy = X.glide(home[1], 8), gz = X.glide(home[2], 8), gs = X.glide(0, 8), ok = yes(1.5), bad = no(1.3), says = ask ? put(card(ask, { h: .78, col: K.navy }), 0, 8.9, -.5) : X.screen(7, 1.15); g.add(ok, bad, says); k.face(ok, bad); if (!ask) { says.position.set(0, 8.9, -.5); k.face(says); }
  X.beat(id, world, .6, { t: [0, 4.35, 0], az: 0, el: 8, d: 20.6 });
  X.live(id, (st, dt, T) => {
    const on = st[job] !== '' && st[job] !== undefined, to = on ? at(st[job]) : home, x = gx.to(to[0], dt), z = gz.to(to[2], dt), far = Math.hypot(to[0] - x, to[2] - z), y = gy.to(to[1], dt) + (on ? Math.sin(Math.min(1, far / 5) * Math.PI) * 1.2 : k.snap ? 0 : Math.sin(T * 1.8) * .09), s = gs.to(on ? 1 : 0, dt), fits = on && !!judge(st[key], st[job]), here = on && far < .5;
    for (const { q, r, f, big, h } of dv) { r.visible = String(q) === String(st[key]); if (!r.visible) continue; const c = big + (f - big) * s, up = h * c; r.position.set(x, y, z); r.scale.setScalar(c); ok.position.set(x, y + up + .8, z + .4); bad.position.set(x, y + up + .75, z + .4); }
    ok.visible = here && fits; bad.visible = here && !fits; if (!ask) says.words(items[st[key]].words || st[key], '#FFFFFF', K.navy);
  });
}

// ------------------------------------------------------------------ Python values, one colour for each type
export const TYPE = { int: '#2F7FD6', float: '#7A5BC7', str: '#2E8F63', bool: '#D9527E', none: '#5B6B73' };
export const chip = (txt, type, h = .7) => card(txt, { h, col: TYPE[type], mono: true, t: .5, pad: .6 });
// where character c of line i sits on a code board made by code(): [x, y, z] in the world of the board
export const spot = (B, i, c) => [B.position.x + B.x0 + (c + .65) * .6 * B.h, B.position.y + B.y(i), B.position.z + .2];
// Python drawn on a redrawable screen. bad: [line, first, last] gets a red box, good the same in green, hot is the line that runs
const TOKEN = /("[^"]*"?)|(#.*)|\b(\d+(?:\.\d+)?)\b|\b(if|else|elif|for|in|while|def|return|and|or|not|True|False|with|as)\b|\b(print|input|int|str|float|range|len|open|append|round|sum|max|min)\b/g;
const LANG = { py: [TOKEN, m => (m[1] ? '#A4E59A' : m[2] ? '#8AA3AB' : m[3] ? '#FF9FB4' : m[4] ? '#FFCB5C' : '#7FDCE6')], html: [/("[^"]*")|(<!?\/?[a-zA-Z0-9]+|>)|\b([a-z]+)(?==)/g, m => (m[1] ? '#A4E59A' : m[2] ? '#7FDCE6' : '#FFCB5C')], css: [/^([^{:]+)(?=\{)|([\w-]+)(?=:)|(:\s*[^;{]+)(?=;)/g, m => (m[1] ? '#FF9FB4' : m[2] ? '#7FDCE6' : '#A4E59A')] };
export function codeOn(g, W, H, lines, { z = 0, pad = .07, bad = null, good = null, hot = -1, nums = true, lang = 'py' } = {}) {
  const P0 = W * pad, size = z || Math.min((W - P0 * 2) / ((Math.max(...lines.map(l => l.length)) + (nums ? 3 : 0)) * .605), (H - P0) / (lines.length * 1.5)), cw = size * .6, lh = size * 1.5, y0 = (H - lh * lines.length) / 2 + lh / 2, x0 = P0 + (nums ? cw * 2.4 : 0);
  rr(g, 0, 0, W, H, H * .05, '#12242E'); if (hot >= 0) rr(g, W * .015, y0 + hot * lh - lh * .46, W * .97, lh * .92, size * .2, '#1D6F7B');
  for (const [m, c] of [[bad, '#D0453A'], [good, '#2E8F63']]) if (m) rr(g, x0 + (m[1] - .2) * cw, y0 + m[0] * lh - lh * .42, (m[2] - m[1] + .4) * cw, lh * .84, size * .18, c);
  g.textBaseline = 'middle'; g.textAlign = 'left'; g.font = `600 ${size}px "JetBrains Mono"`;
  lines.forEach((t, i) => { const y = y0 + i * lh + size * .04, col = [...t].map(() => '#EAF4F3'); const [rx, hue] = LANG[lang]; let m; rx.lastIndex = 0; while ((m = rx.exec(t))) { const c = hue(m); for (let q = 0; q < m[0].length; q++) col[m.index + q] = c; } if (nums) { g.fillStyle = '#5E7F8B'; g.fillText(String(i + 1), P0, y); } [...t].forEach((ch, q) => { g.fillStyle = col[q]; g.fillText(ch, x0 + q * cw, y); }); });
}
// a white Output window on a redrawable screen
export function outOn(g, W, H, lines, { col = [], title = 'Output' } = {}) { const b = H * Math.min(.24, .6 / lines.length); rr(g, 0, 0, W, H, H * .05, '#FFFFFF'); rr(g, 0, 0, W, b, H * .05, '#3C5A64'); g.fillStyle = '#3C5A64'; g.fillRect(0, b * .5, W, b * .5); say(g, title, W * .04, b * .54, b * .56, '#FFFFFF'); const lh = (H - b) / lines.length; lines.forEach((t, i) => { let z = lh * .5; g.font = `600 ${z}px "JetBrains Mono"`; z *= Math.min(1, W * .9 / Math.max(1, g.measureText(t).width)); say(g, t, W * .05, b + lh * (i + .52), z, col[i] || K.ink, { mono: true }); }); }

// ------------------------------------------------------------------ binary
// turn a bit in a live scene: p is 0 for 0 and 1 for 1
const OFF = new THREE.Color('#CFE0EA'), LIT = new THREE.Color('#FFB938');
export const turnBit = (c, p) => { const [m, a, b] = c.f.children; c.f.rotation.x = -Math.PI / 2 * p; m.material.color.copy(OFF).lerp(LIT, p); m.material.emissiveIntensity = .28 * p; a.visible = p < .85; b.visible = p > .15; };
// a row of bits with the place value above each one. r.C are the cubes, r.T the place values, r.x(i) where each stands
export function bitRow(k, g, { n = 8, s = 1.35, gap = .28, y = 2, z = 0, v = 0, h = .62, col = K.navy } = {}) {
  const pitch = s + gap, x = i => (i - (n - 1) / 2) * pitch, V = [...Array(n)].map((_, i) => 2 ** (n - 1 - i));
  const C0 = V.map((p, i) => { const c = P.bitCube(k, s, (v & p) ? 1 : 0, { c0: '#CFE0EA', t0: '#3A5563', c1: '#FFB938', t1: '#3B2A00', em: .28 }); put(c, x(i), y, z); g.add(c); return c; });
  const T = V.map((p, i) => { const l = label(String(p), { h, color: col, weight: 800 }); l.position.set(x(i), y + s / 2 + h * .95, z + .1); g.add(l); return l; });
  return { C: C0, T, V, x, s, y, set: (b, v, at = 0) => C0.forEach((c, i) => b.set(c.f, { rx: (v & V[i]) ? -Math.PI / 2 : 0 }, at)), turn: (i, p) => turnBit(C0[i], p), flip: (b, i, on, at, d = .45) => P.flip(b, C0[i], on, at, d) };
}
// small cubes packed in a block w wide and d deep, as one object
export function pile(n, w, d, s, col) { const im = new THREE.InstancedMesh(box(s * .9, s * .9, s * .9, '#fff', s * .1, 1).geometry, mat(col, { rough: .5 }), n), M = new THREE.Matrix4(); for (let i = 0; i < n; i++) { const a = i % w, b = Math.floor(i / w) % d, c = Math.floor(i / (w * d)); im.setMatrixAt(i, M.makeTranslation((a - (w - 1) / 2) * s, (c + .5) * s, (b - (d - 1) / 2) * s)); } im.castShadow = im.receiveShadow = true; im.frustumCulled = false; return grp(im); }

// a mouse pointer whose tip is at the origin
export const pointer = (s = 1) => { const pts = [[0, 0], [0, -1.5], [.36, -1.16], [.6, -1.7], [.86, -1.58], [.62, -1.06], [1.08, -1.02]], g = grp(extrude(shape2(pts, .02), .12, mat('#FFFFFF', { rough: .4 }), .02), put(extrude(shape2(pts.map(([x, y]) => [(x - .4) * 1.22 + .4, (y + .9) * 1.16 - .9]), .02), .08, mat(K.ink, { rough: .5 }), .02), 0, 0, -.1)); g.scale.setScalar(s); return grp(g); };
// a phone with a screen that can be redrawn: h.scr.draw(id, fn). It stands on y = 0
export function handset(X, w = 3.4, { col = '#1B2530', px = 120 } = {}) { const h = w * 2, s = X.screen(w * .9, h * .93, px), g = grp(put(box(w, h, .3, mat(col, { rough: .35 }), w * .1), 0, h / 2, 0), put(s, 0, h / 2, .165)); return Object.assign(g, { scr: s, w, h }); }
// words on several lines that never leave the box: returns the y after the last line
export function wrap(g, t, x, y, w, z, col = K.ink, o = {}) { const { lh = 1.32 } = o; g.font = `${o.mono ? 600 : o.w || 700} ${z}px ${o.mono ? '"JetBrains Mono"' : 'Poppins'}`; let line = ''; for (const q of t.split(' ')) { const n = line ? line + ' ' + q : q; if (g.measureText(n).width > w && line) { say(g, line, x, y, z, col, o); y += z * lh; line = q; } else line = n; } say(g, line, x, y, z, col, o); return y + z * lh; }
// a card with a line of words in each row, always w wide: long words get smaller to fit
export function note(lines, w, h, { z = .44, col = K.navy, ink = '#FFFFFF', t = .3, mono = false } = {}) { const g = grp(box(w, h, t, mat(col, { rough: .55 }), Math.min(.14, t / 2.2))), L = [].concat(lines), ls = L.map(q => label(q, { h: z, color: ink, weight: mono ? 600 : 800, mono })), q = Math.min(1, (w - .3) / Math.max(...ls.map(l => l.userData.w))); ls.forEach((l, i) => { l.scale.setScalar(q); l.position.set(0, ((L.length - 1) / 2 - i) * z * q * 1.3, t / 2 + .03); g.add(l); }); return g; }
// a row of blocks with the index under each one. r.x(i) is where place i is
export function listRow(k, g, vals, { s = 1.7, gap = .5, y = .9, z = 0, col = K.in, n = vals.length } = {}) {
  const pitch = s + gap, x = i => (i - (n - 1) / 2) * pitch, make = (v, i, c = col) => { const q = put(P.numBlock(v, c, s, s * .8, s * .8), x(i), y, z); g.add(q); return q; }, B = vals.map((v, i) => make(v, i));
  const shelf = put(box(n * pitch + .2, .3, s, mat('#FFFDF6', { rough: .6 }), .1), 0, y - .16, z), I = [...Array(n)].map((_, i) => { const q = card(String(i), { h: .46, col: '#FFFDF6', ink: K.ink, mono: true }); put(q, x(i), y - .62, z + s * .5 + .1); g.add(q); return q; }); g.add(shelf); return { B, I, x, make, y, z, s };
}

// ------------------------------------------------------------------ spreadsheets
// a spreadsheet on a board. s.draw(id, { A1: 'text' }, { fill, ink }) fills the cells and s.cell('B2') says where one is in the world
export function sheet(X, g, at, { cols = [3, 3, 3], rows = 4, rh = 1, z = .46, rim = '#2E8F63' } = {}) {
  const hd = .7, hh = .6, W = hd + cols.reduce((a, b) => a + b, 0), H = hh + rows * rh, scr = X.screen(W, H, 110), o = grp(put(box(W + .2, H + .2, .3, mat(rim, { rough: .5 }), .08), 0, 0, -.17), scr), left = c => hd + cols.slice(0, c).reduce((a, b) => a + b, 0); put(o, ...at); g.add(o);
  const cell = (q, to) => { const c = q.charCodeAt(0) - 65, r = +q.slice(1) - 1, a = { x: at[0] - W / 2 + left(c) + cols[c] / 2, y: at[1] + H / 2 - hh - rh * (r + .5), w: cols[c], h: rh, z: at[2] + .04 }; if (!to) return a; const b = cell(to); return { x: (a.x - a.w / 2 + b.x + b.w / 2) / 2, y: (a.y + a.h / 2 + b.y - b.h / 2) / 2, w: b.x + b.w / 2 - a.x + a.w / 2, h: a.y + a.h / 2 - b.y + b.h / 2, z: a.z }; };
  const draw = (id, cells, { fill = {}, ink = {}, bold = [] } = {}) => scr.draw(id, (c, w, h) => {
    const u = w / W; c.fillStyle = '#FFFFFF'; c.fillRect(0, 0, w, h); c.fillStyle = '#E3EAEE'; c.fillRect(0, 0, w, hh * u); c.fillRect(0, 0, hd * u, h);
    for (const q in fill) { const i = q.charCodeAt(0) - 65, r = +q.slice(1) - 1; c.fillStyle = fill[q]; c.fillRect(left(i) * u, (hh + r * rh) * u, cols[i] * u, rh * u); }
    c.strokeStyle = '#B9C6CC'; c.lineWidth = 2; c.beginPath(); for (let i = 0; i <= cols.length; i++) { c.moveTo(left(i) * u, 0); c.lineTo(left(i) * u, h); } for (let i = 0; i <= rows; i++) { c.moveTo(0, (hh + i * rh) * u); c.lineTo(w, (hh + i * rh) * u); } c.stroke();
    cols.forEach((_, i) => say(c, String.fromCharCode(65 + i), (left(i) + cols[i] / 2) * u, hh * u * .53, .36 * u, '#50606A', { a: 'center' })); for (let i = 0; i < rows; i++) say(c, String(i + 1), hd * u / 2, (hh + (i + .53) * rh) * u, .36 * u, '#50606A', { a: 'center' });
    for (const q in cells) { const t = String(cells[q]), i = q.charCodeAt(0) - 65, r = +q.slice(1) - 1, num = /^[−-]?£?[\d.,]+%?$/.test(t), f = t[0] === '='; let s = z * u; c.font = `${f ? 600 : 700} ${s}px ${f ? '"JetBrains Mono"' : 'Poppins'}`; s *= Math.min(1, (cols[i] - .3) * u / c.measureText(t).width); say(c, t, num ? (left(i) + cols[i] - .18) * u : (left(i) + .18) * u, (hh + (r + .53) * rh) * u, s, ink[q] || K.ink, { mono: f, a: num ? 'right' : 'left', w: bold.includes(q) ? 800 : 700 }); }
  });
  return Object.assign(o, { W, H, cell, draw });
}
// a frame of four bars. f.fit({ x, y, w, h, z }) puts it round something
export function outline(col, t = .12) { const m = mat(col, { rough: .4, em: col, emi: .25 }), g = grp([0, 1, 2, 3].map(() => box(1, 1, .14, m, .02))); g.fit = ({ x, y, w, h, z }) => [[0, h / 2, w + t, t], [0, -h / 2, w + t, t], [w / 2, 0, t, h], [-w / 2, 0, t, h]].forEach(([a, b, sx, sy], i) => { const o = g.children[i]; o.position.set(x + a, y + b, z + .05); o.scale.set(sx, sy, 1); }); return g; }
// the bar above a spreadsheet that shows what was typed
export const typed = (g, W, H, t) => { rr(g, 0, 0, W, H, H * .18, '#FFFFFF'); rr(g, 0, 0, H * 1.25, H, H * .18, '#DCE7E1'); g.fillStyle = '#2E8F63'; g.font = `italic 700 ${H * .5}px Poppins`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('fx', H * .62, H * .53); let z = H * .52; g.font = `600 ${z}px "JetBrains Mono"`; z *= Math.min(1, (W - H * 1.8) / (t.length * z * .6)); g.font = `600 ${z}px "JetBrains Mono"`; g.textAlign = 'left'; g.fillStyle = K.ink; [...t].forEach((ch, i) => g.fillText(ch, H * 1.5 + i * z * .6, H * .54)); };

// ------------------------------------------------------------------ computers
// a screen on a stand. m.scr.draw(id, fn) changes the picture. Its middle is at y = m.mid
export function mon(X, w = 4.2, { h = w * .62, px = 110, col = '#2B3A42' } = {}) { const s = X.screen(w, h, px), st = mat('#8FA3AE', { rough: .4 }), mid = h / 2 + .9, g = grp(put(box(w + .3, h + .3, .22, mat(col, { rough: .4 }), .1), 0, mid, 0), put(s, 0, mid, .13), put(box(.5, 1, .3, st, .05), 0, .5, -.1), put(box(w * .42, .14, 1.3, st, .05), 0, .07, 0)); return Object.assign(g, { scr: s, w, h, mid }); }
// a straight cable whose ends can move in a live scene: c.fit([x, y, z], [x, y, z])
export function cable(col = '#7FCDD3', t = .13) { const b = box(1, t, t, mat(col, { rough: .4, em: col, emi: .25, uniq: 1 }), .03); b.fit = (p, q) => { const dx = q[0] - p[0], dy = q[1] - p[1], dz = q[2] - p[2], l = Math.hypot(dx, dy, dz) || .01; b.position.set((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, (p[2] + q[2]) / 2); b.quaternion.setFromUnitVectors(new THREE.Vector3(1, 0, 0), new THREE.Vector3(dx / l, dy / l, dz / l)); b.scale.x = l; return b; }; return b; }
// an empty web page on a redrawable screen: the address bar takes the top 15%
export function browser(g, W, H, addr = '', { bg = '#FFFFFF' } = {}) { g.fillStyle = bg; g.fillRect(0, 0, W, H); rr(g, 0, 0, W, H * .15, 0, '#DCE5EA'); rr(g, W * .05, H * .03, W * .9, H * .09, H * .04, '#FFFFFF'); say(g, addr, W * .09, H * .078, H * .062, K.ink, { mono: true }); }
// a thin slab with a drawing on its face
export function slab(X, w, h, draw, { t = .16, col = '#FFFFFF', px = 120 } = {}) { const s = X.screen(w, h, px), g = grp(box(w, h, t, mat(col, { rough: .6 }), .05), put(s, 0, 0, t / 2 + .012)); if (draw) s.draw('x', draw); return Object.assign(g, { scr: s }); }
// a ginger cat asleep on a keyboard, in a box w by h
export function nap(g, x, y, w, h) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.fillStyle = '#CFE6EA'; g.fillRect(x, y, w, h); const u = Math.min(w / 10, h / 7), cx = x + w / 2, b = y + h * .9; rr(g, cx - u * 4.4, b - u * 1.6, u * 8.8, u * 1.7, u * .3, '#39444E'); for (let r = 0; r < 3; r++) for (let i = 0; i < 12; i++) rr(g, cx - u * 4.1 + i * u * .69, b - u * 1.4 + r * u * .46, u * .55, u * .34, u * .07, '#DCE5EA'); const c = '#E98A3A', d = '#C96A22', E = (ex, ey, rx, ry, col) => { g.fillStyle = col; g.beginPath(); g.ellipse(cx + ex * u, b - ey * u, rx * u, ry * u, 0, 0, 7); g.fill(); }; E(.7, 2.5, 2.9, 1.5, c); g.strokeStyle = c; g.lineWidth = u * .6; g.lineCap = 'round'; g.beginPath(); g.arc(cx + u * 1.6, b - u * 1.9, u * 2.2, .1, 1.5); g.stroke(); for (const s of [0, 1, 2]) { g.strokeStyle = d; g.lineWidth = u * .28; g.beginPath(); g.moveTo(cx + u * (.6 + s * .9), b - u * 3.9); g.lineTo(cx + u * (.7 + s * .9), b - u * 2.9); g.stroke(); } for (const s of [-1, 1]) { g.fillStyle = c; g.beginPath(); g.moveTo(cx - u * 2.2 + s * u * 1.15, b - u * 2.7); g.lineTo(cx - u * 2.2 + s * u * 1.05, b - u * 4.3); g.lineTo(cx - u * 2.2 + s * u * .2, b - u * 3.4); g.fill(); } E(-2.2, 2.4, 1.45, 1.2, c); E(-2.2, 2, .55, .36, '#FBE3D6'); g.strokeStyle = '#5A2F12'; g.lineWidth = u * .14; for (const s of [-1, 1]) { g.beginPath(); g.arc(cx - u * 2.2 + s * u * .65, b - u * 2.7, u * .32, .3, 2.85); g.stroke(); } E(-2.2, 2.2, .14, .1, '#5A2F12'); g.restore(); }
// people with a few different looks
// a finger that taps: its tip is at the origin and it comes from the bottom right
export const finger = (s = 1, skin = '#C98F63') => { const m = mat(skin, { rough: .6 }), g = grp(put(caps(.3, 1.5, m), 0, -1.05, 0), put(ball(.2, mat('#F3D9C6', { rough: .35 }), 18), 0, -.3, .17)); g.children[1].scale.set(.95, 1.2, .5); g.rotation.set(-.5, 0, .5); g.scale.setScalar(s); return grp(g); };
export const who = (i, s = 2, col) => P.person(col || [K.in, K.out, K.good, K.pro, K.pink][i % 5], ['#F1C7A5', '#8D5A3B', '#C98F63', '#5E3A26', '#E8B48C'][i % 5], ['#3A2A2A', '#1E1A1A', '#5A3A22', '#16110F', '#B5651D'][i % 5], s);
// someone who should not be there: dark clothes and a mask
export const snoop = (s = 2) => { const q = P.person('#39444E', '#F1C7A5', '#22282E', s); q.add(put(box(.62, .2, .3, mat('#12181D'), .06), 0, 1.33, .14)); return q; };
