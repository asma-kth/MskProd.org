/* Block Arena: robots, blasters and everything else made of boxes.

   A frame is a 3 by 4 matrix in rows: where a joint is and which way it is
   turned. Each part is a box hung from a joint. */
function frame(x, y, z, yaw, s) { var c = Math.cos(yaw) * s, n = Math.sin(yaw) * s; return [c, 0, n, x, 0, s, 0, y, -n, 0, c, z]; }
function joint(f, x, y, z, rx, ry, rz) {
  // f, moved to (x, y, z), then turned about y, x and z
  var cx = Math.cos(rx || 0), sx = Math.sin(rx || 0), cy = Math.cos(ry || 0), sy = Math.sin(ry || 0), cz = Math.cos(rz || 0), sz = Math.sin(rz || 0);
  var a = cy * cz + sy * sx * sz, b = -cy * sz + sy * sx * cz, c = sy * cx, d = cx * sz, e = cx * cz, g = -sx, h = -sy * cz + cy * sx * sz, i = sy * sz + cy * sx * cz, j = cy * cx, o = new Array(12);
  for (var r = 0; r < 3; r++) {
    var p = f[r * 4], q = f[r * 4 + 1], s = f[r * 4 + 2];
    o[r * 4] = p * a + q * d + s * h; o[r * 4 + 1] = p * b + q * e + s * i; o[r * 4 + 2] = p * c + q * g + s * j; o[r * 4 + 3] = p * x + q * y + s * z + f[r * 4 + 3];
  }
  return o;
}
var TMP = new Array(12);
function part(R, f, x, y, z, w, h, d, col, o) {
  for (var r = 0; r < 3; r++) {
    var a = f[r * 4], b = f[r * 4 + 1], c = f[r * 4 + 2];
    TMP[r * 4] = a * w; TMP[r * 4 + 1] = b * h; TMP[r * 4 + 2] = c * d; TMP[r * 4 + 3] = a * x + b * y + c * z + f[r * 4 + 3];
  }
  o = o || 0;
  R.box(TMP, col, o.glow || 0, o.front !== undefined ? o.front : o.tex !== undefined ? o.tex : LAYER.panel, o.tex !== undefined ? o.tex : LAYER.panel, o.flash || 0, o.near);
}
function unit(c) { c = hex(c); return [c[0] / 255, c[1] / 255, c[2] / 255]; }
var INK = unit("#1B2233"), STEEL = unit("#C9D2DE"), WHITE = [1, 1, 1], GOLD = unit("#FFC23D"), CORAL = unit("#FF5A4A"), COAL = unit("#39415A"), MAROON = unit("#B42B3A");

/* Rivals: glitches have horns, bugs feelers and eyes on top, viruses spikes. */
var VENOM = unit("#8CE03A"), SKY = unit("#7DF3FF"), WOOD = unit("#9A6A3A"), SCARF = unit("#E2483D");
function rivalHead(R, h, look, q, t) {
  var hot = { tex: LAYER.plain, glow: 1, flash: q.flash };
  if (look === "bug") [-1, 1].forEach(function (s) { var j = joint(h, s * 0.15, 0.52, -0.08, -0.35, 0, -s * (0.35 + Math.sin(t * 5 + s) * 0.08)); part(R, j, 0, 0.17, 0, 0.045, 0.34, 0.045, INK, q); part(R, j, 0, 0.36, 0, 0.1, 0.1, 0.1, VENOM, hot); part(R, h, s * 0.2, 0.53, 0.1, 0.15, 0.1, 0.15, VENOM, q); });
  else if (look === "virus") [[0, 0.6, 0, 0.1, 0.2, 0.1], [-0.2, 0.56, -0.16, 0.08, 0.14, 0.08], [0.2, 0.56, -0.16, 0.08, 0.14, 0.08], [-0.2, 0.56, 0.18, 0.08, 0.14, 0.08], [0.2, 0.56, 0.18, 0.08, 0.14, 0.08], [-0.4, 0.27, 0.02, 0.18, 0.09, 0.09], [0.4, 0.27, 0.02, 0.18, 0.09, 0.09], [0, 0.3, 0.33, 0.09, 0.09, 0.16]].forEach(function (p, i) { part(R, h, p[0], p[1], p[2], p[3], p[4], p[5], i % 2 ? VENOM : CORAL, i % 2 ? hot : q); });
  else [-0.17, 0.17].forEach(function (x) { part(R, h, x, 0.6, 0, 0.08, 0.16, 0.08, CORAL, q); });
}
/* What the answer robots wear in each map, always in their letter's colour. */
var HATS = {
  keep: function (R, h, C, q) { part(R, h, 0, 0.5, 0.01, 0.6, 0.14, 0.56, STEEL, q); part(R, h, 0, 0.36, 0.2, 0.6, 0.3, 0.2, STEEL, q); part(R, h, 0, 0.66, 0.02, 0.09, 0.2, 0.42, C, { tex: LAYER.plain, flash: q.flash }); },
  frost: function (R, h, C, q) { part(R, h, 0, 0.5, 0, 0.58, 0.12, 0.54, WHITE, q); part(R, h, 0, 0.6, 0, 0.5, 0.14, 0.46, C, q); part(R, h, 0, 0.73, 0, 0.17, 0.15, 0.17, WHITE, q); part(R, h, 0, 0.0, -0.02, 0.5, 0.12, 0.42, C, q); },
  temple: function (R, h, C, q) { part(R, h, 0, 0.51, 0, 0.86, 0.05, 0.8, WOOD, q); part(R, h, 0, 0.6, 0, 0.5, 0.16, 0.46, WOOD, q); part(R, h, 0, 0.56, 0, 0.53, 0.06, 0.49, C, { tex: LAYER.plain, flash: q.flash }); },
  neon: function (R, h, C, q) { part(R, h, 0, 0.5, 0.02, 0.6, 0.07, 0.09, INK, q); [-1, 1].forEach(function (s) { part(R, h, s * 0.33, 0.28, 0.02, 0.1, 0.26, 0.26, INK, q); part(R, h, s * 0.39, 0.28, 0.02, 0.03, 0.16, 0.16, C, { tex: LAYER.plain, glow: 1, flash: q.flash }); }); }
};

function drawBot(R, b, t, calm) {
  var big = b.h / 1.86, grow = b.fresh > 0 ? 1 - Math.pow(b.fresh / 0.7, 3) : 1, f = frame(b.x, b.y - (b.lift || 0), b.z, b.yaw, big * Math.max(0.05, grow));
  var rival = b.kind === "rival", boss = b.kind === "boss", C = b.rgb, trim = rival ? INK : boss ? GOLD : WHITE, sw = Math.min(1, (b.speed || 0) / 3), a = Math.sin(b.walk) * 0.75 * sw, fl = b.flash * 0.75, q = { flash: fl };
  var idle = Math.sin(t * 2.2 + b.id) * 0.03, air = !b.ground && !boss ? 0.5 : 0;
  function tex(n, front) { return { tex: LAYER[n], front: front === undefined ? undefined : LAYER[front], flash: fl }; }
  // legs
  [-1, 1].forEach(function (s) { var l = joint(f, s * 0.135, 0.74, 0, s * a - air * (s > 0 ? 1 : -0.4), 0, 0); part(R, l, 0, -0.27, 0, 0.23, 0.54, 0.25, trim === WHITE ? COAL : C, tex("joint")); part(R, l, 0, -0.63, -0.03, 0.26, 0.22, 0.34, trim, tex("boot")); });
  // body
  var body = joint(f, 0, 0.74, 0, -0.04 - sw * 0.06, 0, 0);
  part(R, body, 0, 0.33, 0, 0.58, 0.64, 0.33, C, tex("panel", b.kind === "answer" ? "chest" + b.letter : "chestX"));
  part(R, body, 0, 0.02, 0, 0.5, 0.1, 0.35, INK, tex("plain"));
  part(R, body, 0, 0.36, 0.22, 0.4, 0.42, 0.14, trim === WHITE ? COAL : INK, tex("panel"));
  part(R, body, 0, 0.44, 0.3, 0.22, 0.08, 0.04, b.kind === "answer" ? C : CORAL, { tex: LAYER.plain, glow: 1, flash: fl });
  // arms: rivals hold a blaster, answer robots swing and wave theirs
  var wave = b.kind === "answer" && b.rest ? 1 : 0;
  [-1, 1].forEach(function (s) {
    var rx = rival ? 1.42 + idle : boss ? (b.shield ? 0.35 : 1.2 + Math.max(0, 0.5 - (t - (b.throwT || -9))) * 2) : -s * a * 0.95 + (wave && s > 0 ? 2.75 + Math.sin(t * 9) * 0.0 : 0), rz = wave && s > 0 ? Math.sin(t * 9) * 0.4 : s * (0.06 + air * 0.5);
    var m = joint(body, s * 0.395, 0.6, 0, rx, rival ? -s * (s < 0 ? 0.55 : 0.05) : 0, rz);
    part(R, m, s * 0.015, -0.03, 0, 0.27, 0.22, 0.32, trim, tex("panel")); part(R, m, 0, -0.3, 0, 0.19, 0.38, 0.21, C, tex("joint")); part(R, m, 0, -0.56, 0, 0.21, 0.17, 0.23, trim === WHITE ? COAL : STEEL, q);
    if (rival && s > 0) { var g = joint(m, 0, -0.62, 0.02, -1.5708, 0, 0); drawBlaster(R, g, "rival", 1.15, false, t); }
  });
  // head
  var pitch = rival || boss ? 0 : Math.sin(t * 1.3 + b.id) * 0.06, head = joint(body, 0, 0.67, 0, pitch, calm ? 0 : Math.sin(t * 0.9 + b.id * 2) * 0.18, 0);
  part(R, head, 0, 0.02, 0, 0.24, 0.06, 0.24, INK, tex("plain"));
  part(R, head, 0, 0.27, 0, 0.54, 0.46, 0.5, boss ? STEEL : rival ? COAL : WHITE, tex("panel", rival ? "faceCross" : boss ? "faceBoss" : "face"));
  part(R, head, -0.295, 0.27, 0.02, 0.06, 0.2, 0.2, C, q); part(R, head, 0.295, 0.27, 0.02, 0.06, 0.2, 0.2, C, q);
  part(R, head, 0, 0.52, 0.02, 0.4, 0.05, 0.36, C, q);
  if (boss) { [-0.2, -0.07, 0.07, 0.2].forEach(function (x, i) { part(R, head, x, 0.62 + (i % 3 ? 0.03 : 0), -0.14, 0.09, 0.2 + (i % 3 ? 0.06 : 0), 0.09, GOLD, { tex: LAYER.goldBlock, flash: fl }); }); part(R, head, 0, 0.55, 0, 0.5, 0.06, 0.46, GOLD, { tex: LAYER.goldBlock, flash: fl }); }
  else if (rival) rivalHead(R, head, b.look, q, t);
  else if (HATS[b.look]) HATS[b.look](R, head, C, q, t);
  else { part(R, head, 0, 0.62, 0.02, 0.04, 0.18, 0.04, COAL, q); part(R, head, 0, 0.74, 0.02, 0.11, 0.11, 0.11, C, { tex: LAYER.plain, glow: 1 }); }
}

/* The blasters: [x, y, z, wide, tall, long, colour, glow, turn about x]. They
   point along minus z. m main colour, d dark, s silver, w white, g glowing. */
var GUNS = {
  pulse: { m: "#2F7BFF", g: "#7DF3FF", tip: -0.52, b: [
    [0, 0, 0, 0.085, 0.115, 0.36, "m"], [0, 0.005, -0.235, 0.07, 0.085, 0.16, "w"], [0, 0.012, -0.38, 0.045, 0.045, 0.2, "d"], [0, 0.012, -0.485, 0.065, 0.065, 0.06, "s"], [0, -0.012, 0.26, 0.055, 0.075, 0.2, "d"], [0, -0.03, 0.37, 0.065, 0.13, 0.06, "m"],
    [0, -0.13, 0.115, 0.052, 0.15, 0.065, "d", 0, 0.28], [0, -0.14, -0.06, 0.05, 0.17, 0.08, "w", 0, -0.12], [0, -0.14, -0.102, 0.03, 0.12, 0.012, "g", 1, -0.12], [0, 0.085, -0.02, 0.05, 0.03, 0.2, "d"], [0, 0.12, -0.03, 0.045, 0.045, 0.09, "d"], [0, 0.122, 0.018, 0.03, 0.03, 0.006, "g", 1],
    [0.045, 0.012, 0.02, 0.012, 0.035, 0.2, "g", 1], [-0.045, 0.012, 0.02, 0.012, 0.035, 0.2, "g", 1], [0.038, 0.005, -0.235, 0.012, 0.03, 0.1, "m"], [-0.038, 0.005, -0.235, 0.012, 0.03, 0.1, "m"]] },
  burst: { m: "#FF8A1F", g: "#FFE16B", tip: -0.46, b: [
    [0, 0, 0.02, 0.1, 0.12, 0.3, "m"], [0, 0.035, -0.28, 0.058, 0.058, 0.34, "d"], [0, -0.03, -0.25, 0.066, 0.06, 0.26, "s"], [0, -0.03, -0.2, 0.085, 0.08, 0.13, "w"], [0, 0.035, -0.44, 0.08, 0.08, 0.045, "m"], [0, -0.012, 0.25, 0.06, 0.085, 0.18, "d"], [0, -0.035, 0.36, 0.07, 0.14, 0.06, "m"],
    [0, -0.125, 0.12, 0.055, 0.15, 0.07, "d", 0, 0.3], [0, 0.08, 0.02, 0.05, 0.03, 0.12, "w"], [0.053, 0.01, 0.02, 0.012, 0.05, 0.05, "g", 1], [0.053, 0.01, -0.06, 0.012, 0.05, 0.05, "g", 1], [0.053, 0.01, 0.1, 0.012, 0.05, 0.05, "g", 1], [-0.053, 0.01, 0.02, 0.012, 0.05, 0.16, "w"], [0, 0.08, -0.42, 0.014, 0.03, 0.02, "g", 1]] },
  scope: { m: "#7C3AED", g: "#F0ABFC", tip: -0.78, b: [
    [0, 0, 0.02, 0.075, 0.105, 0.42, "m"], [0, 0.012, -0.42, 0.042, 0.042, 0.52, "d"], [0, 0.012, -0.28, 0.062, 0.062, 0.2, "w"], [0, 0.012, -0.71, 0.066, 0.066, 0.09, "s"], [0, -0.012, 0.3, 0.05, 0.08, 0.2, "d"], [0, -0.03, 0.42, 0.06, 0.13, 0.07, "m"], [0, 0.04, 0.32, 0.055, 0.03, 0.14, "w"],
    [0, -0.12, 0.14, 0.05, 0.14, 0.06, "d", 0, 0.3], [0, -0.1, -0.02, 0.045, 0.1, 0.09, "w"], [0, 0.13, 0, 0.062, 0.062, 0.24, "d"], [0, 0.13, -0.13, 0.076, 0.076, 0.04, "s"], [0, 0.13, 0.125, 0.07, 0.07, 0.03, "s"], [0, 0.13, 0.142, 0.045, 0.045, 0.006, "g", 1], [0, 0.085, -0.05, 0.03, 0.04, 0.03, "s"], [0, 0.085, 0.06, 0.03, 0.04, 0.03, "s"], [0.04, 0, 0, 0.012, 0.03, 0.26, "g", 1], [-0.04, 0, 0, 0.012, 0.03, 0.26, "g", 1]] },
  rapid: { m: "#12B886", g: "#B6FF6A", tip: -0.36, b: [
    [0, 0, 0, 0.085, 0.13, 0.28, "m"], [0, 0.02, -0.2, 0.06, 0.07, 0.14, "w"], [0, 0.02, -0.3, 0.042, 0.042, 0.1, "d"], [0, -0.13, 0.08, 0.055, 0.15, 0.065, "d", 0, 0.2], [0, -0.17, -0.07, 0.045, 0.24, 0.06, "w", 0, -0.1], [0, -0.17, -0.103, 0.025, 0.17, 0.01, "g", 1, -0.1], [0, 0.085, 0, 0.04, 0.03, 0.18, "d"], [0, 0.115, -0.06, 0.014, 0.03, 0.02, "g", 1],
    [0.045, 0.02, 0.01, 0.012, 0.04, 0.14, "g", 1], [-0.045, 0.02, 0.01, 0.012, 0.04, 0.14, "g", 1], [0, 0.01, 0.2, 0.03, 0.03, 0.14, "s"], [0, -0.03, 0.28, 0.04, 0.12, 0.03, "d"]] },
  rival: { m: "#2B3145", g: "#FF6A4A", tip: -0.4, b: [
    [0, 0, 0, 0.1, 0.13, 0.32, "m"], [0, 0.01, -0.25, 0.06, 0.06, 0.22, "d"], [0, 0.01, -0.36, 0.09, 0.09, 0.05, "g", 1], [0, -0.12, 0.05, 0.06, 0.14, 0.07, "d"], [0, 0.08, 0, 0.05, 0.04, 0.2, "g", 1], [0, 0, 0.22, 0.06, 0.09, 0.14, "d"]] }
};
var GUN_COL = {};
Object.keys(GUNS).forEach(function (k) { GUN_COL[k] = { m: unit(GUNS[k].m), g: unit(GUNS[k].g), d: unit("#28304A"), s: unit("#B9C4D4"), w: unit("#F4F7FC") }; });
function drawBlaster(R, f, kind, s, near, t, hide) {
  var g = GUNS[kind], c = GUN_COL[kind];
  g.b.forEach(function (b, i) {
    if (hide && i === hide) return;
    var j = b[8] ? joint(f, b[0] * s, b[1] * s, b[2] * s, b[8], 0, 0) : f;
    part(R, j, b[8] ? 0 : b[0] * s, b[8] ? 0 : b[1] * s, b[8] ? 0 : b[2] * s, b[3] * s, b[4] * s, b[5] * s, c[b[6]], { near: near, glow: b[7] || 0, tex: b[7] ? LAYER.plain : b[6] === "d" ? LAYER.plain : LAYER.metalPlain });
  });
}

/* The blaster in the player's hands, moving with every step, turn and shot. */
function drawHands(R, w, cam, m) {
  var p = w.p, g = w.gun(), z = p.zoom * p.zoom * (3 - 2 * p.zoom), scope = p.gun === "scope";
  if (p.out > 0 || (scope && z > 0.85)) return;
  var cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
  var view = [cy, sy * sp, sy * cp, cam.x, 0, cp, -sp, cam.y, -sy, cy * sp, cy * cp, cam.z];
  var bob = m.calm ? 0 : (1 - z) * p.wish * (p.ground ? 1 : 0.2), bx = Math.sin(p.bob) * 0.011 * bob, by = -Math.abs(Math.cos(p.bob)) * 0.012 * bob;
  var k = p.kick * p.kick, load = p.load > 0 ? Math.sin(Math.min(1, (1 - p.load / g.load)) * Math.PI) : 0, raise = (p.raise || 0) / 0.28, sl = p.slide > 0 ? 1 : 0;
  m.sl = (m.sl || 0) + (sl - (m.sl || 0)) * 0.2;
  var narrow = R.aspect < 1 ? 0.55 : R.aspect < 1.4 ? 0.8 : 1;
  var f = joint(view, (0.225 * narrow + bx + m.sx * 0.5) * (1 - z), -0.205 * (1 - z) - (scope ? 0.13 : 0.122) * z + by + m.sy * 0.5 * (1 - z * 0.7) - load * 0.12 - raise * 0.22 - m.dip, -0.62 + 0.14 * z + k * 0.07,
    k * 0.10 * (1 - z * 0.6) + load * 0.55 - raise * 0.5 + m.sy * 1.2, (0.055 * (1 - z) + m.sx * 1.6), m.sl * 0.35 + load * 0.35);
  drawBlaster(R, f, p.gun, 1, true, w.t);
  // gloves and sleeves
  var glove = unit("#F4F7FC"), sleeve = GUN_COL[p.gun].m, pl = { near: true, tex: LAYER.panel }, rest = p.gun === "rapid" ? -0.1 : p.gun === "scope" ? -0.25 : -0.2;
  var r = joint(f, 0.008, -0.15, 0.13, 0.35, 0.05, 0); part(R, r, 0, 0, 0, 0.095, 0.1, 0.1, glove, pl); part(R, r, 0.02, -0.03, 0.2, 0.105, 0.11, 0.3, sleeve, pl);
  var drop = load * 0.14, l = joint(f, -0.02, -0.075 - drop, rest + load * 0.06, 0.5, -0.5, 0.1); part(R, l, 0, 0, 0, 0.1, 0.085, 0.105, glove, pl); part(R, l, -0.02, -0.035, 0.21, 0.105, 0.11, 0.32, sleeve, pl);
  m.tip = [f[2] * GUNS[p.gun].tip + f[1] * 0.012 + f[3], f[6] * GUNS[p.gun].tip + f[5] * 0.012 + f[7], f[10] * GUNS[p.gun].tip + f[9] * 0.012 + f[11]];
}

/* The bits in the air of each map, always around the player. */
var AIR = {
  snow: { n: 130, v: [0.6, -1.7, 0.3], s: 0.045, c: [1, 1, 1], g: 0.6 }, dust: { n: 60, v: [0.8, 0.12, 0.4], s: 0.03, c: [1, 0.9, 0.65], g: 0.4 }, bits: { n: 80, v: [0, 0.7, 0], s: 0.045, c: [0.3, 1, 0.9], g: 1 },
  leaf: { n: 36, v: [0.9, -0.5, 0.5], s: 0.06, c: [0.55, 0.85, 0.3], g: 0 }, spark: { n: 70, v: [0.2, 0.5, 0.1], s: 0.035, c: [1, 0.45, 0.8], g: 1 }
};
function drawAir(R, kind, cam, t) {
  var a = AIR[kind], S2 = 22;
  for (var i = 0; i < a.n; i++) {
    var h = function (k) { var v = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return v - Math.floor(v); }, wrap = function (v, c) { v = (v - c) % S2; if (v < 0) v += S2; return v - S2 / 2 + c; };
    var x = wrap(h(1) * S2 + a.v[0] * t + Math.sin(t * 0.7 + i) * 0.5, cam.x), y = wrap(h(2) * S2 + a.v[1] * t, cam.y), z = wrap(h(3) * S2 + a.v[2] * t + Math.cos(t * 0.6 + i) * 0.5, cam.z);
    if (y < 0.5) continue;
    var f = frame(x, y, z, t * (h(4) - 0.5) * 4 + i, 1);
    part(R, f, 0, 0, 0, a.s, a.s * (kind === "leaf" ? 0.3 : 1), a.s, kind === "bits" && i % 3 === 0 ? [1, 0.75, 0.25] : kind === "spark" && i % 2 ? [0.3, 0.9, 1] : a.c, { tex: LAYER.plain, glow: a.g });
  }
}

function drawWorld(R, w, cam, m) {
  var t = w.t;
  w.bots.forEach(function (b) {
    if (b.gone) return;
    drawBot(R, b, t, m.calm);
    if (b.shield) R.halo(b.x, b.y + b.h * 0.52, b.z, b.h * 0.72, [0.25, 0.75, 1], -(1.1 + b.flash + Math.sin(t * 4) * 0.12));
    if (b.beacon) for (var i = 0; i < 9; i++) R.halo(b.x, b.y + 2.4 + i * 0.9, b.z, 0.5, [b.rgb[0] * 0.7, b.rgb[1] * 0.7, b.rgb[2] * 0.7], 0.75 * (1 - i / 10));
  });
  w.bolts.forEach(function (b) { var f = frame(b.x, b.y, b.z, t * 9, 1); part(R, f, 0, 0, 0, b.s, b.s, b.s, CORAL, { tex: LAYER.plain, glow: 1 }); R.halo(b.x, b.y, b.z, b.s * 3.4, [1, 0.3, 0.2], 0.7); });
  w.trails.forEach(function (b) {
    if (b.skip) return;
    var c = GUN_COL[b.gun].g, l = Math.min(b.gun === "scope" ? 9 : 2.6, b.t - 0.4), e = Math.min(b.at, b.t), s = Math.max(0.9, e - l), mid = (s + e) / 2, tip = b.tip || (b.tip = m.tip ? [m.tip[0] - b.x, m.tip[1] - b.y, m.tip[2] - b.z] : [0, 0, 0]);
    // the bolt starts at the blaster and meets the line of sight further on
    var k0 = Math.max(0, 1 - s / Math.min(14, b.t)), k1 = Math.max(0, 1 - e / Math.min(14, b.t)), ax = b.x + b.d[0] * s + tip[0] * k0, ay = b.y + b.d[1] * s + tip[1] * k0, az = b.z + b.d[2] * s + tip[2] * k0, bx = b.x + b.d[0] * e + tip[0] * k1, by = b.y + b.d[1] * e + tip[1] * k1, bz = b.z + b.d[2] * e + tip[2] * k1;
    var dx = bx - ax, dy = by - ay, dz = bz - az, len = Math.hypot(dx, dy, dz) || 0.01, yaw = Math.atan2(-dx, -dz), pitch = Math.asin(clamp(dy / len, -1, 1)), j = joint(frame((ax + bx) / 2, (ay + by) / 2, (az + bz) / 2, yaw, 1), 0, 0, 0, pitch, 0, 0), th = b.gun === "scope" ? 0.05 : 0.035;
    part(R, j, 0, 0, 0, th, th, len, c, { tex: LAYER.plain, glow: 1 });
  });
  w.bits.forEach(function (b) { var s = b.s * Math.min(1, b.t / 0.3), f = joint(frame(b.x, b.y, b.z, b.r, 1), 0, 0, 0, b.r * 0.7, 0, 0); part(R, f, 0, 0, 0, s, s, s, b.c, { tex: LAYER.plain, glow: b.g }); });
  if (!m.calm) w.flashes.forEach(function (b) { var k = b.t / b.max; R.halo(b.x, b.y, b.z, b.r * (1.5 - k * 0.6), b.c, 1.4 * k); });
  drawAir(R, w.map.def.air, cam, m.time);
}
