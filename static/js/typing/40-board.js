/* Typing Expert: the flying keyboard.

   Every key is a real rounded cap at its real place, so the same shapes give
   the picture, the taps and the hands' reach. The letters are one flat
   picture laid over all the keys from above. */

/* One colour for each finger, the same in 3D, in the flat view and in the text.
   Neighbours stay easy to tell apart with any kind of colour vision, and no
   message ever relies on the colour alone: the finger is always named too. */
var FINGER_COLOURS = ["#ff5c9c", "#f2a600", "#00b894", "#2f8cf0", "#1cc4d8", "#1cc4d8", "#9b72ff", "#00b894", "#f2a600", "#ff5c9c"];

/* The looks a student can earn. cap, ink and case are the colours of the
   plastic; tint is how much of each finger's colour is in its keys. */
var SKINS = [
  { id: "cloud", name: "Cloud", need: 0, cap: "#f6f2ea", ink: "#24323c", body: "#dfe6ee", trim: "#35d6dc", tint: 0.34, glow: 0 },
  { id: "midnight", name: "Midnight", need: 6, cap: "#1b2230", ink: "#ffffff", body: "#10151f", trim: "#a47bff", tint: 0.1, glow: 1 },
  { id: "sorbet", name: "Sorbet", need: 15, cap: "#ffd9e6", ink: "#5a2142", body: "#ffb3cc", trim: "#ff5c9c", tint: 0.55, glow: 0 },
  { id: "micro", name: "Eighties micro", need: 28, cap: "#3a3632", ink: "#f6ecd2", body: "#e6dcc3", trim: "#e2442f", tint: 0.04, glow: 0 },
  { id: "forest", name: "Forest", need: 45, cap: "#e7efd9", ink: "#22402c", body: "#5d7f57", trim: "#ffc94d", tint: 0.22, glow: 0 },
  { id: "gold", name: "Gold", need: 70, cap: "#ffd66b", ink: "#4a2f00", body: "#8a5a12", trim: "#fff1b8", tint: 0.06, glow: 0 },
  { id: "aurora", name: "Aurora", need: 100, cap: "#122a3a", ink: "#d9fff4", body: "#0b1a26", trim: "#5dffc0", tint: 0.3, glow: 1 }
];
function skinOf(id) { for (var i = 0; i < SKINS.length; i++) if (SKINS[i].id === id) return SKINS[i]; return SKINS[0]; }

var KEY_TOP = 0.46;
/* Each row leans a little, like the rows of a real keyboard. */
var LEAN = [0.1, 0.05, 0, -0.05, -0.05], LIFT = [0.05, 0.02, 0, 0, 0];
function keyPlace(k) { return [k.cx - WIDE / 2, KEY_TOP + LIFT[k.row], k.row + 0.5 - DEEP / 2 + (k.tall ? 0.5 : 0)]; }

function keysMesh(layout) {
  var m = new Mesh();
  layout.keys.forEach(function (k, n) {
    var x = k.x - WIDE / 2, z = k.row - DEEP / 2, mid = z + 0.5;
    var line = k.tall ? [[x, z], [x + 1.5, z], [x + 1.5, z + 2], [x + 0.25, z + 2], [x + 0.25, z + 1], [x, z + 1]] : box2(x, z, x + k.w, z + 1);
    var lean = function (px, y, pz) { return y > 0.2 ? y + LIFT[k.row] - (pz - mid) * LEAN[k.row] : y; };
    capMesh(m, line, [[0, 0.035, 0.1], [0.12, 0.045, 0.11], [0.37, 0.1, 0.13], [0.42, 0.115, 0.135], [0.448, 0.14, 0.14], [KEY_TOP, 0.19, 0.14]], k.w > 4 ? -0.035 : 0.05, n, 4, lean);
    if (k.code === "KeyF" || k.code === "KeyJ") {      // the two bumps a typist feels for
      capMesh(m, box2(x + 0.34, z + 0.72, x + 0.66, z + 0.79), [[0.36, 0, 0.03], [0.45, 0, 0.03], [0.475, 0.012, 0.02]], 0, n, 2);
    }
  });
  return m;
}
/* The case the keys sit in, a wing and an engine on each side. Tags: 1 case, 2 wing, 3 engine, 4 the fire inside it. */
function craftMesh() {
  var m = new Mesh();
  capMesh(m, box2(-8, -3, 8, 3.05), [[-0.66, 0.7, 0.7], [-0.4, 0.08, 0.62], [-0.32, 0, 0.6], [0.1, 0, 0.6], [0.19, 0.05, 0.56], [0.22, 0.13, 0.5], [0.22, 0.36, 0.3], [0.03, 0.4, 0.26]], 0, 1, 5);
  var wing = [[7.7, -2.1], [9.7, -0.7], [12.4, 1.7], [12.4, 2.5], [7.7, 2.45]];
  var rise = function (x, y) { return y + (Math.abs(x) - 7.7) * 0.13; };
  [wing, wing.map(function (p) { return [-p[0], p[1]]; }).reverse()].forEach(function (w) {
    capMesh(m, w, [[-0.36, 0.3, 0.24], [-0.22, 0.03, 0.26], [-0.17, 0, 0.26], [-0.12, 0.03, 0.26], [0.0, 0.42, 0.2]], -0.05, 2, 3, rise);
  });
  [-9.55, 9.55].forEach(function (x) {
    var pod = latheMesh([[0, -1.35], [0.2, -1.28], [0.36, -0.8], [0.42, 0], [0.4, 0.75], [0.34, 1.02], [0.28, 1.0], [0.24, 0.7]], 18, [3, 3, 3, 3, 3, 3, 3, 3]);
    var fire = latheMesh([[0.27, 0.86], [0.17, 0.9], [0.0001, 0.93]], 18, [4, 4, 4]);
    [pod, fire].forEach(function (part) {
      for (var i = 0; i < part.p.length; i += 3) {
        var y = part.p[i + 1], z = part.p[i + 2], ny = part.n[i + 1], nz = part.n[i + 2];
        part.p[i] += x; part.p[i + 1] = -z - 0.12; part.p[i + 2] = y + 1.55; part.n[i + 1] = -nz; part.n[i + 2] = ny;
      }
      var j = joinMesh([m, part]); m.p = j.p; m.n = j.n; m.e = j.e; m.i = j.i;
    });
  });
  return m;
}

/* ------------------------------------------------------------ pictures */
var PX = 144;      // of legend for each key width
function legendCanvas(layout) {
  var c = document.createElement("canvas"), g = c.getContext("2d");
  c.width = WIDE * PX; c.height = DEEP * PX;
  g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle";
  layout.keys.forEach(function (k) {
    var x = (k.x + k.w / 2) * PX, y = (k.row + 0.5) * PX, mark = k.base && !/^(Key|Space)/.test(k.code);
    if (k.code === "Space") return;
    if (/^Key/.test(k.code)) { g.font = "600 " + Math.round(PX * 0.5) + "px Poppins, system-ui, sans-serif"; g.fillText(k.cap, x, y + PX * 0.02); }
    else if (mark) {
      g.font = "600 " + Math.round(PX * 0.34) + "px Poppins, system-ui, sans-serif";
      g.fillText(k.shift, x, y - PX * 0.18); g.fillText(k.base, x, y + PX * (/[,.]/.test(k.base) ? 0.14 : 0.21));
    } else { g.font = "600 " + Math.round(PX * (k.cap.length > 1 ? 0.22 : 0.42)) + "px Poppins, system-ui, sans-serif"; g.fillText(k.cap, x, y + PX * 0.02); }
  });
  return c;
}
/* The light between the keys: each finger's colour under its own keys. */
function zoneCanvas(layout) {
  var c = document.createElement("canvas"), g = c.getContext("2d"), s = 12;
  c.width = WIDE * s; c.height = DEEP * s;
  layout.keys.forEach(function (k) { g.fillStyle = FINGER_COLOURS[k.finger]; g.fillRect(k.x * s, k.row * s, k.w * s + 1, s + 1); if (k.tall) g.fillRect((k.x + 0.25) * s, (k.row + 1) * s, 1.25 * s, s); });
  return c;
}
/* Every character once, in ten rows of ten, for letters that fly. */
var GLYPHS = 10, CELL = 96;
function glyphIndex(ch) { if (ch === "\u00a3") return 94; if (ch === "\u00ac") return 95; var n = ch.charCodeAt(0) - 33; return n >= 0 && n < 94 ? n : -1; }
function glyphCanvas() {
  var c = document.createElement("canvas"), g = c.getContext("2d");
  c.width = c.height = GLYPHS * CELL; g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle";
  g.font = "700 " + Math.round(CELL * 0.72) + "px Poppins, system-ui, sans-serif";
  for (var i = 0; i < 96; i++) { var ch = i === 94 ? "\u00a3" : i === 95 ? "\u00ac" : String.fromCharCode(33 + i); g.fillText(ch, (i % GLYPHS + 0.5) * CELL, (Math.floor(i / GLYPHS) + 0.53) * CELL); }
  return c;
}
/* Soft noise that repeats, for clouds, grass and rock. */
function noiseCanvas() {
  var S = 256, c = document.createElement("canvas"), g = c.getContext("2d"), img = g.createImageData(S, S), rnd = rngOf(77), layers = [];
  c.width = c.height = S;
  [4, 8, 16, 32, 64].forEach(function (n) { var a = new Float32Array(n * n); for (var i = 0; i < a.length; i++) a[i] = rnd(); layers.push({ n: n, a: a }); });
  function at(l, x, y) {
    var fx = x / S * l.n, fy = y / S * l.n, ix = Math.floor(fx), iy = Math.floor(fy), tx = ease(fx - ix), ty = ease(fy - iy), n = l.n;
    var a = l.a[iy % n * n + ix % n], b = l.a[iy % n * n + (ix + 1) % n], d = l.a[(iy + 1) % n * n + ix % n], e = l.a[(iy + 1) % n * n + (ix + 1) % n];
    return lerp(lerp(a, b, tx), lerp(d, e, tx), ty);
  }
  for (var y = 0; y < S; y++) for (var x = 0; x < S; x++) {
    var v = layers.map(function (l) { return at(l, x, y); }), i = (y * S + x) * 4;
    img.data[i] = 255 * (v[0] * 0.5 + v[1] * 0.27 + v[2] * 0.13 + v[3] * 0.07 + v[4] * 0.03);
    img.data[i + 1] = 255 * (v[2] * 0.5 + v[3] * 0.3 + v[4] * 0.2);
    img.data[i + 2] = 255 * v[1]; img.data[i + 3] = 255;
  }
  g.putImageData(img, 0, 0);
  return c;
}
