/* Typing Expert: the worlds.

   Each level has a place of its own to fly through, and every one of them is
   built from keyboard keys: islands, towers and drifting space rocks are all
   caps with a letter on top. Nothing here moves by itself: the page tells the
   scene how far the student has typed, and the world goes by that much. */

var LONG = 240, BEHIND = 34;       // how much road there is before it repeats, and how far back it runs past the camera

var WORLDS = {
  isles: {
    name: "Keycap Isles", sky: "#0a4fc0", hor: "#8fd0ff", gnd: "#3f9be0", sun: [-0.42, 0.3, -0.86], sunc: "#ffd891", sunk: 1.5, lamp: 1.0, amb: 1.04, fog: 0.005,
    floor: 1, floorY: -46, accent: "#ffb703", mood: 0
  },
  city: {
    name: "Switch City", sky: "#1c1c70", hor: "#d2558c", gnd: "#1f1150", sun: [0.34, 0.07, -0.94], sunc: "#ff9a55", sunk: 1.2, lamp: 0.86, amb: 0.9, fog: 0.0085,
    floor: 2, floorY: -44, accent: "#ff4fa3", mood: 1
  },
  space: {
    name: "Deep Space", sky: "#04050f", hor: "#241457", gnd: "#07041a", sun: [0.62, 0.42, -0.66], sunc: "#cfe0ff", sunk: 1.1, lamp: 0.86, amb: 0.62, fog: 0.0072,
    floor: 0, floorY: -60, accent: "#7cf5ff", mood: 2
  }
};
var WORLD_LETTERS = "ASDFJKLGHEIRUTOWYQPVMCBNXZ";

/* The shapes the worlds are made of. Tags: 0 cap, 1 rock below, 2 trunk, 3 leaves, 4 balloon, 5 basket. */
function capShape(under) {
  var m = capMesh(new Mesh(), box2(-1, -1, 1, 1), [[0, 0.17, 0.4], [0.3, 0.09, 0.42], [0.78, 0.02, 0.42], [0.9, 0, 0.42], [0.97, 0.035, 0.4], [1, 0.12, 0.36]], 0.03, 0, 4);
  if (!under) return m;
  // a cap that tumbles is seen from below as well, so it gets a floor
  var b = capMesh(new Mesh(), box2(-1, -1, 1, 1), [[0, 0.17, 0.4], [0.02, 0.22, 0.38]], 0.02, 0, 4);
  for (var i = 0; i < b.p.length; i += 3) { b.p[i + 1] *= -1; b.n[i + 1] *= -1; b.e[i / 3 * 2 + 1] = 0; }
  for (i = 0; i < b.i.length; i += 3) { var t = b.i[i + 1]; b.i[i + 1] = b.i[i + 2]; b.i[i + 2] = t; }
  return joinMesh([m, b]);
}
function landShape() {
  var rnd = rngOf(5), pts = [[0.0001, -1.55], [0.22, -1.25], [0.46, -0.72], [0.7, -0.26], [0.88, 0.02]], rock = latheMesh(pts, 13, [1, 1, 1, 1, 1]);
  for (var i = 0; i < rock.p.length; i += 3) {
    var a = Math.atan2(rock.p[i + 2], rock.p[i]), k = 1 + 0.17 * Math.sin(a * 3 + 1) + 0.1 * Math.sin(a * 5 + rock.p[i + 1] * 7);
    if (rock.p[i + 1] < 0) { rock.p[i] *= k; rock.p[i + 2] *= k; rock.p[i + 1] += (rnd() - 0.5) * 0.02; }
  }
  return joinMesh([capShape(), rock.facet()]);
}
function treeShape() {
  return joinMesh([latheMesh([[0.09, 0], [0.07, 0.4]], 6, [2, 2]).facet(), latheMesh([[0.42, 0.28], [0.0001, 0.95]], 7, [3, 3]).facet(), latheMesh([[0.33, 0.62], [0.0001, 1.25]], 7, [3, 3]).facet(), latheMesh([[0.22, 0.95], [0.0001, 1.5]], 7, [3, 3]).facet()]);
}
function balloonShape() {
  var pts = [], tags = [];
  for (var i = 0; i <= 14; i++) { var a = i / 14 * Math.PI, r = Math.sin(a) * (1 + 0.05 * Math.sin(a)); pts.push([Math.max(0.0001, i < 5 ? r * 0.86 + 0.02 : r), -Math.cos(a) * 1.12]); tags.push(4); }
  return joinMesh([latheMesh(pts, 24, tags), capMesh(new Mesh(), box2(-0.2, -0.2, 0.2, 0.2), [[-1.75, 0.04, 0.05], [-1.45, 0, 0.05]], 0.05, 5, 2),
    latheMesh([[0.2, -1.45], [0.34, -1.02]], 4, [5, 5])]);
}
function rockShape() {
  var m = latheMesh([[0.0001, -1], [0.55, -0.82], [0.92, -0.35], [1, 0.1], [0.8, 0.6], [0.42, 0.9], [0.0001, 1]], 9, [1, 1, 1, 1, 1, 1, 1]);
  for (var i = 0; i < m.p.length; i += 3) { var a = Math.atan2(m.p[i + 2], m.p[i]), k = 1 + 0.18 * Math.sin(a * 2 + m.p[i + 1] * 3) + 0.12 * Math.sin(a * 3 - m.p[i + 1] * 5 + 2); m.p[i] *= k; m.p[i + 2] *= k; }
  return m.facet();
}
/* A paper plane, for the ghost of a student's best run. */
function planeShape() {
  var m = new Mesh();
  [[[0, 0, -1.3], [-1.05, 0.18, 0.9], [-0.16, 0, 0.8]], [[0, 0, -1.3], [0.16, 0, 0.8], [1.05, 0.18, 0.9]], [[0, 0, -1.3], [-0.16, 0, 0.8], [0, -0.42, 0.75]], [[0, 0, -1.3], [0, -0.42, 0.75], [0.16, 0, 0.8]]].forEach(function (t) {
    var a = t.map(function (p) { return m.vert(p[0], p[1], p[2], 6, 0); }); m.tri(a[0], a[1], a[2]);
    var b = t.map(function (p) { return m.vert(p[0], p[1] - 0.004, p[2], 6, 0); }); m.tri(b[0], b[2], b[1]);
  });
  return m.smooth();
}
/* The rings a student flies through: a quarter of the line each, and the last is the finish. */
function ringShape() {
  var m = new Mesh(), R = 1, r = 0.028, A = 64, B = 8;
  for (var i = 0; i <= A; i++) for (var j = 0; j <= B; j++) { var a = i / A * Math.PI * 2, b = j / B * Math.PI * 2; m.vert(Math.cos(a) * (R + r * Math.cos(b)), Math.sin(a) * (R + r * Math.cos(b)), r * Math.sin(b), 7, i / A); }
  for (i = 0; i < A; i++) for (j = 0; j < B; j++) { var k = i * (B + 1) + j; m.quad(k, k + B + 1, k + B + 2, k + 1); }
  return m.smooth();
}

/* Everything along the road, as rows of twelve numbers:
   place and seed, size and turn, colour and letter. */
function propsFor(id, rich) {
  var rnd = rngOf(id === "isles" ? 2027 : id === "city" ? 4099 : 9091), out = { land: [], tree: [], balloon: [], tower: [], cap: [], rock: [] };
  function row(list, x, y, z, s, sx, sy, sz, turn, c, letter) { list.push(x, y, z, s, sx, sy, sz, turn, c[0], c[1], c[2], letter === undefined ? -1 : letter); }
  function letter(i) { return glyphIndex(WORLD_LETTERS[i % WORLD_LETTERS.length]); }
  var i, n, z, x, y, s, side;
  if (id === "isles") {
    var greens = ["#5fae4b", "#79bd4f", "#4f9f5a", "#8cc152", "#5aa87a"].map(lin), leaves = ["#2f8f4e", "#3fa35a", "#e58a2e", "#d9577a", "#57a63f"].map(lin), silks = ["#ff5c7a", "#ffb02e", "#4aa8ff", "#8c6bff", "#35c6a8"].map(lin);
    n = rich ? 34 : 20;
    for (i = 0; i < n; i++) {
      z = -(i + rnd() * 0.8) / n * LONG; side = i % 2 ? 1 : -1; s = 5 + rnd() * 8;
      if (i % 4 === 3) { x = (rnd() - 0.5) * 30; y = -34 + rnd() * 5; } else { x = side * (21 + s + Math.pow(rnd(), 1.4) * 62); y = -25 + rnd() * 15 + (Math.abs(x) - 30) * 0.05; }
      var turn = (rnd() - 0.5) * 0.7, seed = rnd() * 50;
      row(out.land, x, y, z, seed, s, s * 0.42, s, turn, greens[Math.floor(rnd() * greens.length)], letter(i));
      var trees = Math.floor((rich ? 3 : 1) + rnd() * (rich ? 7 : 3)), leaf = leaves[Math.floor(rnd() * leaves.length)];
      for (var t = 0; t < trees; t++) {
        var a = rnd() * 6.28, d = 0.68 + rnd() * 0.16, tx = clamp(Math.cos(a) * d * 1.25, -0.84, 0.84) * s, tz = clamp(Math.sin(a) * d * 1.25, -0.84, 0.84) * s, h = 1.3 + rnd() * 1.5;
        row(out.tree, x + tx * Math.cos(turn) + tz * Math.sin(turn), y + s * 0.42, z - tx * Math.sin(turn) + tz * Math.cos(turn), seed, h, h * (0.9 + rnd() * 0.4), h, rnd() * 6, leaf);
      }
    }
    for (i = 0; i < (rich ? 7 : 3); i++) row(out.balloon, (i % 2 ? 1 : -1) * (24 + rnd() * 46), -4 + rnd() * 17, -(i + rnd()) / 7 * LONG, rnd() * 50, 3 + rnd() * 1.6, 3 + rnd() * 1.6, 3 + rnd() * 1.6, rnd() * 6, silks[i % silks.length]);
  }
  if (id === "city") {
    var paint = ["#27346b", "#3a2a6e", "#1f3f73", "#4a2a63", "#22305a"].map(lin), step = 13;
    for (z = 0; z < Math.floor(LONG / step); z++) for (i = -5; i <= 5; i++) {
      if (!rich && (z + i) % 2) continue;
      if (Math.abs(i) < 2 && rnd() < 0.55) { if (rnd() < 0.5) continue; y = 6 + rnd() * 9; } else y = 12 + rnd() * rnd() * 30 + Math.abs(i) * 2.4;
      x = i * step + (rnd() - 0.5) * 2; if (Math.abs(x) < 19) y = Math.min(y, 20);
      s = 3.2 + rnd() * 1.7;
      row(out.tower, x, -44, -z * step + (rnd() - 0.5) * 2, rnd() * 50, s, y, 3.2 + rnd() * 1.7, 0, paint[Math.floor(rnd() * paint.length)], rnd() < 0.6 ? letter(Math.floor(rnd() * 26)) : -1);
    }
  }
  if (id === "space") {
    var stones = ["#6d6aa8", "#8a6fae", "#4d7f9f", "#a56b8e", "#5b8f8a"].map(lin);
    n = rich ? 46 : 26;
    for (i = 0; i < n; i++) {
      z = -(i + rnd() * 0.9) / n * LONG; side = i % 2 ? 1 : -1; s = 1.6 + rnd() * rnd() * 7; x = side * (17 + s + Math.pow(rnd(), 1.5) * 60); y = -26 + rnd() * 44;
      if (Math.abs(x) < 26 && y > -7) y = -9 - rnd() * 14;
      if (i % 3) row(out.cap, x, y, z, rnd() * 50, s, s * 0.8, s, rnd() * 6, stones[i % stones.length], letter(i));
      else row(out.rock, x, y, z, rnd() * 50, s, s * (0.7 + rnd() * 0.4), s, rnd() * 6, stones[(i + 2) % stones.length]);
    }
    for (i = 0; i < (rich ? 70 : 24); i++) row(out.rock, (rnd() - 0.5) * 120, -30 + rnd() * 50, -rnd() * LONG, rnd() * 50, 0.3 + rnd() * 0.5, 0.3 + rnd() * 0.5, 0.3 + rnd() * 0.5, rnd() * 6, stones[i % stones.length]);
    // nothing small may cross the space in front of the student's keys
    for (i = 0; i < out.rock.length; i += 12) if (Math.abs(out.rock[i]) < 15 && out.rock[i + 1] > -8) out.rock[i + 1] = -14;
  }
  return out;
}
