/* Typing Expert: the simple view.

   For computers without 3D, and for anyone who would like less to look at.
   The camera, the hands and the timing are the scene's own; only the drawing
   is different, so every lesson and the game work the same way here. */
function FlatScene(canvas, layout, o) { Scene.call(this, canvas, layout, o); }
FlatScene.prototype = Object.create(Scene.prototype);
FlatScene.prototype.constructor = FlatScene;
function css(c, a) {
  var q = [0, 1, 2].map(function (i) { return Math.round(255 * Math.pow(clamp(c[i], 0, 1), 1 / 2.2)); });
  return a === undefined ? "rgb(" + q.join(",") + ")" : "rgba(" + q.join(",") + "," + clamp(a, 0, 1).toFixed(3) + ")";
}
FlatScene.prototype.build = function () { this.flat = true; this.shot = "top"; this.g = this.canvas.getContext("2d"); this.props = []; var rnd = rngOf(9); this.dots = []; for (var i = 0; i < 46; i++) this.dots.push([rnd(), rnd(), rnd()]); this.streaks = []; };
FlatScene.prototype.sway = function () { this.M = placeM(this.M || mat(), 0, 0, 0, 0, 0.02, 0); };
FlatScene.prototype.shape = function () {};
FlatScene.prototype.fresh = function () {};
FlatScene.prototype.fill = function (id) { this.world = id; };
FlatScene.prototype.measure = function (ms) {
  if (ms > 400) return;
  this.times.push(ms); if (this.times.length < 45) return;
  var m = median(this.times); this.times = [];
  if (m > 26 && this.scale > 0.5) { this.scale = Math.max(0.5, this.scale * 0.8); this.resize(); }
};
FlatScene.prototype.setShot = function (name) { this.shot = name === "game" || name === "side" || name === "map" ? name : "top"; };
FlatScene.prototype.path = function (pts, up) {
  var g = this.g, S = this, ok = true, q = pts.map(function (p) { var s = S.project(mulP(S.M, up === undefined ? p : [p[0], up, p[1]])); if (!s) ok = false; return s; });
  g.beginPath(); if (!ok) return;
  q.forEach(function (p, i) { if (i) g.lineTo(p.x, p.y); else g.moveTo(p.x, p.y); }); g.closePath();
};
FlatScene.prototype.line = function (a, b, ra, rb, colour, moved) {
  var g = this.g, p = this.project(moved ? a : mulP(this.M, a)), q = this.project(moved ? b : mulP(this.M, b));
  if (!p || !q) return;
  var k = this.high / (2 * Math.tan(this.cam.fov / 2));
  g.strokeStyle = colour; g.lineCap = "round"; g.lineWidth = Math.max(1, (ra / p.near + rb / q.near) * k); g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(q.x + 0.01, q.y); g.stroke();
};
FlatScene.prototype.draw = function () {
  var g = this.g, S = this, L = this.look, d = this.canvas.width / this.wide, W = this.wide, H = this.high, k = H / (2 * Math.tan(this.cam.fov / 2)), i;
  if (this.dead) return;
  g.setTransform(d, 0, 0, d, 0, 0);
  var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, css(mix3(L.sky, L.hor, 0.35))); sky.addColorStop(0.55, css(mix3(L.sky, L.hor, 0.8))); sky.addColorStop(1, css(mix3(L.gnd, L.hor, 0.3)));
  g.fillStyle = sky; g.fillRect(0, 0, W, H);
  // soft shapes that drift by as the student types: clouds by day, stars by night
  this.dots.forEach(function (q, n) {
    var far = 0.25 + q[2] * 0.75, y = ((q[1] * 1.3 * H + S.go * 5 * far) % (H * 1.3)) - H * 0.15, x = q[0] * W;
    if (L.mood < 0.5) { if (n > 13) return; g.fillStyle = "rgba(255,255,255," + (0.1 + 0.13 * far) + ")"; [[0, 0, 40], [34, 8, 30], [-36, 10, 28]].forEach(function (c) { g.beginPath(); g.arc(x + c[0] * far * 1.6, y + c[1], c[2] * far * 1.5, 0, 6.3); g.fill(); }); }
    else { g.fillStyle = css(mix3(L.accent, [1, 1, 1], q[2]), 0.25 + far * 0.5); g.beginPath(); g.arc(x, y, 0.8 + far * 1.6, 0, 6.3); g.fill(); }
  });
  this.comets.forEach(function (c) { S.line(c.q, c.p, 0.02, c.s * 0.5, css(c.c, 0.35), true); });
  // the case
  var body = roundOff(box2(-8, -3, 8, 3), 0.55, 6);
  this.path(body, -0.5); g.fillStyle = css(mul3(this.skin.body, 0.55)); g.fill();
  this.path(body, 0.05); g.fillStyle = css(this.skin.body); g.fill(); g.strokeStyle = css(this.skin.trim); g.lineWidth = 2; g.stroke();
  this.path(roundOff(box2(-7.62, -2.62, 7.62, 2.62), 0.25, 4), 0.05); g.fillStyle = "#1c242e"; g.fill();
  // the keys, far row first
  this.layout.keys.forEach(function (key, n) {
    var o = n * 4, K = S.keys, x = key.x - WIDE / 2, z = key.row - DEEP / 2, down = K[o] * 0.18, zone = FINGER_LIGHT[key.finger], glow = K[o + 1], hit = K[o + 2], heat = S.heatK;
    var shape = key.tall ? [[x + 0.05, z + 0.05], [x + 1.45, z + 0.05], [x + 1.45, z + 1.95], [x + 0.3, z + 1.95], [x + 0.3, z + 0.98], [x + 0.05, z + 0.98]] : box2(x + 0.05, z + 0.05, x + key.w - 0.05, z + 0.95);
    var t = [S.tints[o], S.tints[o + 1], S.tints[o + 2]], cap = mix3(S.skin.cap, t, lerp(S.skin.tint, 0.95, heat) * (1 - K[o + 3])); cap = mul3(cap, 1 - K[o + 3] * 0.45);
    cap = mix3(cap, zone, clamp(glow * 0.75 + Math.max(0, hit) * 0.6, 0, 1)); if (hit < 0) cap = mix3(cap, [0.86, 0.03, 0.07], clamp(-hit, 0, 1) * 0.85);
    S.path(roundOff(shape, 0.13, 3), 0); g.fillStyle = css(mul3(cap, 0.5)); g.fill();
    S.path(roundOff(shape, 0.13, 3), KEY_TOP - down); g.fillStyle = css(cap); g.fill();
    if (glow > 0.1) { g.strokeStyle = "rgba(255,255,255," + glow * 0.9 + ")"; g.lineWidth = 2.5; g.stroke(); }
    // its letter, leaning with the board
    var c = mulP(S.M, [key.cx - WIDE / 2, KEY_TOP - down, key.row + 0.5 - DEEP / 2 + (key.tall ? 0.3 : 0)]), a = S.project(c), b = S.project(add3(c, [0.5, 0, 0])), e = S.project(add3(c, [0, 0, 0.5])), show = Math.max(S.lettersNow, heat) * (1 - K[o + 3] * 0.5);
    if (!a || !b || !e || !key.cap || show < 0.02) return;
    g.save(); g.transform((b.x - a.x) / 50, (b.y - a.y) / 50, (e.x - a.x) / 50, (e.y - a.y) / 50, a.x, a.y); g.globalAlpha = show; g.fillStyle = heat > 0.5 ? "#0d1b22" : css(S.skin.ink); g.textAlign = "center"; g.textBaseline = "middle";
    if (key.sub) { g.font = "600 32px Poppins, system-ui, sans-serif"; g.fillText(key.shift, 0, -18); g.fillText(key.base, 0, 20); }
    else { g.font = "600 " + (key.cap.length > 1 ? 21 : 46) + "px Poppins, system-ui, sans-serif"; g.fillText(key.cap, 0, 3); }
    g.restore();
  });
  this.rings.forEach(function (r) { var p = S.project(mulP(S.M, r.p)); if (!p) return; g.strokeStyle = css(r.c, 1 - r.t); g.lineWidth = 3; g.beginPath(); g.arc(p.x, p.y, r.r * (0.5 + r.t * 1.2) * k / p.near, 0, 6.3); g.stroke(); });
  if (this.arc) { var A = this.arc, q = ease(A.t / 0.4), p0 = this.project(mulP(this.M, A.a)), p1 = this.project(mulP(this.M, A.b)); if (p0 && p1) { g.strokeStyle = css(A.c, 1 - ease((A.t - 1) / 0.5)); g.lineWidth = 4; g.setLineDash([400 * q, 400]); g.beginPath(); g.moveTo(p0.x, p0.y); g.quadraticCurveTo((p0.x + p1.x) / 2, Math.min(p0.y, p1.y) - 60, p1.x, p1.y); g.stroke(); g.setLineDash([]); } }
  // the hands: the same fingers, drawn as see through shapes
  if (this.hands.show > 0.03) {
    var D = this.hands.data, first = this.hands.inner, n = first + this.hands.shells; g.save(); g.globalAlpha = this.hands.show * (this.handsMode === "solid" ? 0.95 : 0.62);
    this.hands.palm.forEach(function (h) { if (!h) return; S.path([[-1.25, 0.1], [0.3, -0.15], [1.95, 0.45], [1.7, 2.2], [0.85, 4.2], [-0.75, 4.2], [-1.7, 1.9]].map(function (p) { return mulP(h.m, [p[0] * h.side, 0, p[1]]); })); g.fillStyle = "rgba(214,238,248,.8)"; g.lineJoin = "round"; g.fill(); });
    for (i = first; i < n; i++) { var r = i * 16; if (D[r + 13] > 2.5) continue; this.line([D[r], D[r + 1], D[r + 2]], [D[r + 4], D[r + 5], D[r + 6]], D[r + 3], D[r + 7], css([D[r + 8], D[r + 9], D[r + 10]], D[r + 13] > 1.5 ? 0.82 : 0.75)); }
    g.restore();
  }
  this.beams.forEach(function (b) { S.line(b.a, b.b, 0.05, 0.2 * (1 - b.t), css(b.c, 1 - b.t), true); });
  this.comets.forEach(function (c) { var p = S.project(c.p); if (!p) return; g.fillStyle = css(c.c); g.beginPath(); g.arc(p.x, p.y, Math.max(4, c.s * k / p.near), 0, 6.3); g.fill(); });
  this.sparks.forEach(function (s) { var p = S.project(s.p); if (!p) return; g.fillStyle = css(s.c, 1 - s.t / s.l); g.beginPath(); g.arc(p.x, p.y, Math.max(1, s.s * 0.5 * k / p.near), 0, 6.3); g.fill(); });
  g.textAlign = "center"; g.textBaseline = "middle";
  this.letters.forEach(function (l) { var p = S.project(l.p); if (!p) return; g.fillStyle = css(l.c, 1.5 - l.t * 1.1); g.font = "700 " + Math.max(8, Math.round((l.big || 0.62) * 1.6 * k / p.near)) + "px Poppins, system-ui, sans-serif"; g.fillText(l.g === 94 ? "\u00a3" : l.g === 95 ? "\u00ac" : String.fromCharCode(33 + l.g), p.x, p.y); });
  if (this.mist > 0.01) { g.fillStyle = css(L.hor, this.mist); g.fillRect(0, 0, W, H); }
};
FlatScene.prototype.destroy = function () { this.stop(); this.dead = true; };

/* The best view this computer can manage. */
function makeScene(host, layout, o) {
  function canvas() { var c = document.createElement("canvas"); c.className = "ty-view"; c.setAttribute("aria-hidden", "true"); host.insertBefore(c, host.firstChild); return c; }
  var c = canvas();
  if (!o.simple) { try { return new Scene(c, layout, o); } catch (e) { c.remove(); c = canvas(); } }
  return new FlatScene(c, layout, o);
}
