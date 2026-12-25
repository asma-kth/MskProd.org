/* Typing Expert: the hands.

   Two glass robot hands rest on the home row and show every reach. Each finger
   has the joints of a real one, and its bend is worked out from where its tip
   has to be, so what a student sees is a move they can copy. The hand slides a
   little towards long reaches and the other fingers stay near home. */

/* The right hand, lying flat, in key widths. x runs from the index finger to
   the little finger and z from the knuckles to the wrist. The left is its mirror. */
var KNUCKLE = [[-1.05, 0.05, 0.12], [-0.05, 0.17, 0], [0.9, 0.08, 0.16], [1.72, -0.15, 0.48], [-1.46, -0.42, 1.3]];
var BONE = [[1.8, 1.1, 0.85], [2.0, 1.25, 0.9], [1.85, 1.2, 0.88], [1.55, 0.98, 0.8], [1.55, 1.15]];
var THICK = [[0.44, 0.38, 0.35, 0.31], [0.45, 0.39, 0.36, 0.32], [0.44, 0.38, 0.35, 0.31], [0.39, 0.34, 0.31, 0.28], [0.47, 0.42, 0.36]];
/* Which part of which hand each finger is: index, middle, ring, little, thumb. */
var PART = [3, 2, 1, 0, 4, 4, 0, 1, 2, 3];
var TIP = 0.29;

function palmMesh() {
  var K = KNUCKLE, W = [[-0.42, -0.1, 3.95], [-0.12, -0.02, 4.05], [0.2, -0.05, 4.05], [0.52, -0.16, 3.95]], R = [0.5, 0.52, 0.5, 0.44];
  function f(x, y, z) {
    var p = [x, y * 1.12, z], d = 9;
    for (var i = 0; i < 4; i++) d = i ? blend(d, toCapsule(p, W[i], K[i], 0.52, R[i]), 0.62) : toCapsule(p, W[0], K[0], 0.52, R[0]);
    d = blend(d, toCapsule(p, [-0.4, -0.38, 3.3], K[4], 0.62, 0.45), 0.7);
    d = blend(d, toCapsule(p, [0.75, -0.35, 3.3], [1.62, -0.38, 1.1], 0.5, 0.42), 0.6);
    return d;
  }
  return skinMesh(f, [-2.35, -1.45, -0.8], [2.55, 1.05, 5.0], 0.135);
}
/* The cuff: a ring at the wrist with a line of light round it. Tag 1 is the light. */
function cuffMesh() {
  var ring = latheMesh([[0.7, -0.3], [0.86, -0.33], [0.92, -0.2], [0.92, -0.07]], 30, [0, 0, 0, 0]), glow = latheMesh([[0.925, -0.07], [0.945, 0], [0.925, 0.07]], 30, [1, 1, 1]);
  var back = latheMesh([[0.92, 0.07], [0.92, 0.2], [0.86, 0.33], [0.7, 0.3]], 30, [0, 0, 0, 0]), m = joinMesh([ring, glow, back]);
  for (var i = 0; i < m.p.length; i += 3) {
    var y = m.p[i + 1], z = m.p[i + 2], ny = m.n[i + 1], nz = m.n[i + 2];
    m.p[i] = m.p[i] * 1.08 + 0.05; m.p[i + 1] = -z * 0.8 - 0.1; m.p[i + 2] = y + 4.55; m.n[i + 1] = -nz * 1.2; m.n[i + 2] = ny;
  }
  return m;
}

/* Bend a finger so that its tip arrives where it should. Returns its joints. */
function bendFinger(base, tip, bones, pole) {
  var L1 = bones[0], L2 = bones[1], L3 = bones[2] || 0, d = sub3(tip, base), flat = Math.hypot(d[0], d[2]) || 0.001;
  var fwd = [d[0] / flat, 0, d[2] / flat], up = pole;
  // the pole says which way the knuckles point: straight up for fingers, outwards for a thumb
  up = norm3(sub3(up, mul3(fwd, dot3(up, fwd))));
  var u = dot3(d, fwd), v = dot3(d, up), side = sub3(d, add3(mul3(fwd, u), mul3(up, v))), px, py, ang, c;
  for (ang = 1.12; ang > 0.05; ang -= 0.07) {       // the end of the finger points down, less so the further it has to go
    px = u - L3 * Math.cos(ang); py = v + L3 * Math.sin(ang);
    c = Math.hypot(px, py);
    if (!L3 || c < (L1 + L2) * 0.985) break;
  }
  if (!L3) { px = u; py = v; c = Math.hypot(px, py); }
  c = clamp(c, Math.abs(L1 - L2) + 0.05, (L1 + L2) * 0.998);
  var a = Math.acos(clamp((L1 * L1 + c * c - L2 * L2) / (2 * L1 * c), -1, 1)) + Math.atan2(py, px);
  var at = function (x, y, k) { return add3(add3(base, add3(mul3(fwd, x), mul3(up, y))), mul3(side, k)); };
  var out = [base, at(L1 * Math.cos(a), L1 * Math.sin(a), 0.5)];
  if (L3) out.push(at(px, py, 0.85));
  out.push(tip);
  return out;
}

function Hands(layout) {
  this.t = 0; this.aim = null; this.then = null; this.hits = {}; this.drift = [[0, 0], [0, 0]]; this.dv = [[0, 0], [0, 0]]; this.show = 1; this.want = 1; this.sag = 0; this.glow = []; this.rows = 0;
  this.data = new Float32Array(16 * 160); this.shells = 0; this.inner = 0;
  this.setLayout(layout);
}
Hands.prototype.setLayout = function (layout) {
  var self = this;
  this.layout = layout; this.home = []; this.pos = []; this.vel = []; this.hits = {};
  for (var f = 0; f < 10; f++) {
    var code = layout.home[f], p = null;
    if (code) {
      p = keyPlace(layout.byCode[code]);
      if (code === "Space") { var i = keyPlace(layout.byCode[layout.home[f < 5 ? 3 : 6]]); p = [i[0] + (f < 5 ? 0.85 : -0.68), p[1] + 0.03, p[2] - 0.12]; }
    }
    this.home.push(p); this.pos.push(p ? [p[0], p[1] + TIP, p[2]] : null); this.vel.push([0, 0, 0]); this.glow.push(0);
  }
  this.here = [0, 1].map(function (h) { return !!self.home[h ? 7 : 2]; });
};
/* The next key, and the one after it. */
Hands.prototype.point = function (way, then) { this.aim = way || null; this.then = then || null; };
/* A key goes down: its own finger goes with it. */
Hands.prototype.tap = function (way, ms) {
  if (!way) return;
  this.hits[way.finger] = { code: way.code, until: this.t + (ms || 110) / 1000 };
  if (way.shift) { var s = this.layout.byCode[way.shift]; if (s.finger !== way.finger) this.hits[s.finger] = { code: way.shift, until: this.t + (ms || 110) / 1000 + 0.05 }; }
};
function keyGoal(layout, code, finger) {
  var k = layout.byCode[code], p = keyPlace(k);
  if (code === "Space") return null;
  if (code === "ShiftLeft") p[0] = k.x + k.w - 0.55 - WIDE / 2;
  if (code === "ShiftRight" || (code === "Backspace")) p[0] = k.x + 0.6 - WIDE / 2;
  if (code === "Enter") p[0] = k.x + (k.tall ? 0.72 : 0.6) - WIDE / 2;
  if (k.tall) p[2] = k.row + 1.35 - DEEP / 2;
  return p;
}
Hands.prototype.update = function (dt, depth, calm) {
  var self = this, L = this.layout, n = 0, steps, s, f;
  dt = Math.min(dt, 0.1); this.t += dt;
  this.show += (this.want - this.show) * Math.min(1, dt * 7);
  var goals = [], push = [[0, 0], [0, 0]];
  for (f = 0; f < 10; f++) {
    if (!this.home[f]) { goals.push(null); continue; }
    var home = this.home[f], h = f < 5 ? 0 : 1, g = [home[0] + this.drift[h][0] * 0.3, home[1] + TIP + 0.015, home[2] + this.drift[h][1] * 0.3], hit = this.hits[f], glow = 0, speed = 20, k;
    if (hit && this.t > hit.until) { delete this.hits[f]; hit = null; }
    if (hit) {
      k = keyGoal(L, hit.code, f) || home;
      g = [k[0], k[1] + TIP - 0.17, k[2]]; glow = 1; speed = 46;
      push[h][0] += (k[0] - home[0]) * 0.4; push[h][1] += (k[2] - home[2]) * 0.42;
    } else if (this.aim && this.aim.finger === f) {
      k = keyGoal(L, this.aim.code, f) || home;
      g = [k[0], k[1] + TIP + 0.13 + (calm ? 0 : 0.045 * Math.sin(this.t * 6)), k[2]]; glow = 0.85; speed = 26;
      push[h][0] += (k[0] - home[0]) * 0.42; push[h][1] += (k[2] - home[2]) * 0.44;
    } else if (this.aim && this.aim.shift && L.byCode[this.aim.shift].finger === f) {
      k = keyGoal(L, this.aim.shift, f);
      g = [k[0], k[1] + TIP - 0.1, k[2]]; glow = 0.85; speed = 26;
      push[h][0] += (k[0] - home[0]) * 0.36; push[h][1] += (k[2] - home[2]) * 0.42;
    } else if (this.then && this.then.finger === f) {
      k = keyGoal(L, this.then.code, f);
      if (k) g = [lerp(home[0], k[0], 0.5), home[1] + TIP + 0.1, lerp(home[2], k[2], 0.5)];
      glow = 0.2;
    }
    this.glow[f] += (glow - this.glow[f]) * Math.min(1, dt * 18);
    var far = Math.hypot(g[0] - this.pos[f][0], g[2] - this.pos[f][2]);
    if (far > 0.12) g[1] += Math.min(0.55, far * (hit ? 0.12 : 0.34));     // a finger lifts to travel
    goals.push({ at: g, w: speed });
  }
  steps = Math.max(1, Math.ceil(dt / 0.008)); var q = dt / steps;
  for (s = 0; s < steps; s++) {
    for (f = 0; f < 10; f++) if (goals[f]) for (var a = 0; a < 3; a++) {
      var w = goals[f].w, v = this.vel[f], p = this.pos[f];
      v[a] += ((goals[f].at[a] - p[a]) * w * w - v[a] * 1.75 * w) * q; p[a] += v[a] * q;
    }
    for (var hnd = 0; hnd < 2; hnd++) for (a = 0; a < 2; a++) {
      this.dv[hnd][a] += ((clamp(push[hnd][a], -1.5, 1.5) - this.drift[hnd][a]) * 200 - this.dv[hnd][a] * 26) * q; this.drift[hnd][a] += this.dv[hnd][a] * q;
    }
  }
  // the shapes: what is inside the glass first, then the glass
  var glass = [], solid = [], white = [0.86, 0.94, 1];
  function cap(list, a, b, ra, rb, c, alpha, glow, kind) { list.push([a[0], a[1], a[2], ra, b[0], b[1], b[2], rb, c[0], c[1], c[2], alpha, glow || 0, kind || 0, 0, 0]); }
  this.palm = [];
  for (h = 0; h < 2; h++) {
    if (!this.here[h]) { this.palm.push(null); continue; }
    var side = h ? 1 : -1, mid = this.home[h ? 7 : 2], dr = this.drift[h], bob = calm ? 0 : Math.sin(this.t * 1.3 + h * 2) * 0.02;
    var M = placeM(mat(), mid[0] + side * 0.5 + dr[0], mid[1] + 1.22 + bob - this.sag * 0.62, mid[2] + 2.62 + dr[1], side * (0.2 - dr[0] * side * 0.05), 0.13 - dr[1] * 0.05 - this.sag * 0.3, side * -0.04);
    var put = function (p) { return mulP(M, [p[0] * side, p[1], p[2]]); };
    this.palm.push({ m: M, side: side });
    for (var part = 0; part < 5; part++) {
      f = h ? [6, 7, 8, 9, 5][part] : [3, 2, 1, 0, 4][part];
      var base = put(KNUCKLE[part]), pole = part === 4 ? norm3([-side * 0.75, 0.8, 0]) : [0, 1, 0], j = bendFinger(base, this.pos[f], BONE[part], pole), r = THICK[part], c = FINGER_LIGHT[f], on = this.glow[f], tint = mix3(white, c, 0.5 + on * 0.45);
      for (var i = 0; i + 1 < j.length; i++) {
        cap(glass, j[i], j[i + 1], r[i], r[i + 1], tint, 0.26 + on * 0.16, on * 0.35, 0);
        cap(solid, j[i], j[i + 1], 0.055, 0.055, mix3(c, white, 0.25), 1, 0.5 + on * 1.4, 1);
        cap(solid, j[i + 1], add3(j[i + 1], [0, 0.001, 0]), i + 2 === j.length ? 0.1 : r[i + 1] * 0.5, i + 2 === j.length ? 0.1 : r[i + 1] * 0.5, mix3(c, white, 0.1), 1, 0.18 + on * 0.9, 1);
      }
      // the fingertip wears its colour
      var e = j[j.length - 1], b = j[j.length - 2], back = mix3(e, b, 0.42);
      cap(glass, back, e, r[r.length - 1] + 0.035, r[r.length - 1] + 0.022, c, 0.74, 0.1 + on * 0.75, 2);
      if (part < 4) cap(solid, put([KNUCKLE[part][0] * 0.42 + 0.02, 0.02, 3.8]), base, 0.05, 0.05, mix3(c, white, 0.35), 1, 0.35 + on * 1.2, 1);
    }
    // a paw on the back of each hand: these are Pixel's
    var paw = FINGER_LIGHT[4];
    [[0.12, 2.0, 0.24], [-0.3, 1.5, 0.105], [-0.05, 1.34, 0.115], [0.25, 1.33, 0.115], [0.5, 1.5, 0.105]].forEach(function (q) { var p = put([q[0], 0.5 - Math.abs(q[0] - 0.1) * 0.1, q[1]]); cap(solid, p, add3(p, [0, 0.001, 0]), q[2], q[2], paw, 1, 0.75, 1); });
    cap(glass, put([0.05, -0.12, 4.75]), put([0.25, -0.5, 8.6]), 0.8, 1.05, white, 0.1, 0, 3);
  }
  this.inner = solid.length; this.shells = glass.length;
  solid.concat(glass).forEach(function (row) { self.data.set(row, n); n += 16; });
};
var FINGER_LIGHT = FINGER_COLOURS.map(lin);
