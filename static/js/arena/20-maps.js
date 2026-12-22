/* Block Arena: the maps.

   A map is a grid of blocks, each a metre across. The ground's top is at
   height 2. Half blocks make the stairs, so a player walks up them without
   jumping. Each map also has a far away scene of big blocks around it, a sky
   and a sun. Nothing here knows about questions. */
var W = 48, H = 20, D = 48, GROUND = 2;

/* name: [top, side, bottom, options]. half: half height. under: the side it
   shows when the same block is on top of it. alt: another top, now and then. */
var BLOCKS = [null], BLOCK = {};
function block(name, top, side, bottom, o) {
  o = o || {};
  BLOCK[name] = BLOCKS.length;
  BLOCKS.push({ name: name, top: LAYER[top], side: LAYER[side || top], bottom: LAYER[bottom || side || top], half: false,
                under: o.under ? LAYER[o.under] : -1, alt: o.alt ? LAYER[o.alt] : -1, every: o.every || 9, pad: !!o.pad, liquid: !!o.liquid });
  // every block has a half height twin for stairs and kerbs
  BLOCK[name + "/"] = BLOCKS.length;
  BLOCKS.push({ name: name + "/", top: LAYER[top], side: LAYER[side || top], bottom: LAYER[bottom || side || top], half: true, under: -1,
                alt: -1, every: 9, pad: !!o.pad, liquid: false });
}
["traceX", "traceZ", "traceG", "via", "gold", "pins", "led", "ledWarm", "ledPink", "usb", "caseWall", "cable", "dirt", "path", "stone", "mossy", "darkStone",
 "cobble", "leaves", "plank", "plankDark", "roof", "banner", "torch", "crate", "crateBlue", "crateOrange", "hazard", "snow", "rock", "ice", "iceBrick",
 "pine", "logDark", "hull", "hullRed", "windowBlue", "sandstone", "sandBrick", "sandTop", "carved", "carved2", "tileTeal", "palmLeaf", "awningR",
 "awningB", "goldBlock", "asphalt", "lineX", "lineZ", "neonFloor", "slab", "tower", "towerDim", "tower2", "shop", "neonPink", "neonCyan", "neonLime", "signA", "signB",
 "contR", "contB", "contY", "grate", "slot", "sand"].forEach(function (n) { block(n, n); });
block("pcb", "pcb", "pcb", "pcb", { alt: "pcb2", every: 11 });
block("lid", "lid", "lidEdge");
block("chip", "chip", "leg", "chip", { under: "chip" });
block("chipT", "chipText", "leg", "chip", { under: "chip" });
block("cap", "capTop", "capSide", "capTop", { under: "capSide" });
block("ram", "ramGold", "ram");
block("ramFoot", "ram", "ramGold");
block("fin", "finTop", "fin");
block("grass", "grass", "grassSide", "dirt", { under: "dirt" });
block("stoneB", "stoneTop", "stone");
block("log", "logEnd", "log", "logEnd");
block("snowG", "snow", "snowSide", "rock", { under: "rock" });
block("pineS", "snow", "pineSnow", "pine", { under: "pine" });
block("column", "sandTop", "column");
block("sandB", "sandTop", "sandBrick");
block("sandS", "sandTop", "sandstone");
block("palm", "palm", "palm");
block("pad", "pad", "caseWall", "caseWall", { pad: true });
block("water", "water", "water", "water", { liquid: true });
block("concrete", "slab", "slab");
block("grateB", "grate", "hazard", "grate");
block("roofT", "roof", "roof");

function Grid(w, h, d) { this.w = w; this.h = h; this.d = d; this.v = new Uint8Array(w * h * d); }
Grid.prototype = {
  at: function (x, y, z) { return x < 0 || y < 0 || z < 0 || x >= this.w || y >= this.h || z >= this.d ? 0 : this.v[x + this.w * (z + this.d * y)]; },
  put: function (x, y, z, id) { if (x >= 0 && y >= 0 && z >= 0 && x < this.w && y < this.h && z < this.d) this.v[x + this.w * (z + this.d * y)] = id; }
};

/* Draws into a grid, with everything repeated around the middle: turns 1 once,
   2 on the opposite side as well, 4 on all four sides. */
function Pen(g) { this.g = g; this.turns = 1; this.marks = []; }
Pen.prototype = {
  sym: function (n) { this.turns = n; return this; },
  put: function (x, y, z, name) {
    var id = name ? BLOCK[name] : 0, w = this.g.w - 1;
    if (id === undefined) throw new Error("No block called " + name);
    this.g.put(x, y, z, id);
    if (this.turns === 1) return this;
    this.g.put(w - x, y, w - z, id);
    if (this.turns === 4) { this.g.put(w - z, y, x, id); this.g.put(z, y, w - x, id); }
    return this;
  },
  /* A solid box: corner, then size. */
  box: function (x, y, z, w, h, d, name) { for (var j = 0; j < h; j++) for (var k = 0; k < d; k++) for (var i = 0; i < w; i++) this.put(x + i, y + j, z + k, name); return this; },
  /* The four walls of a box, with no floor or roof. */
  walls: function (x, y, z, w, h, d, name) { return this.box(x, y, z, w, h, 1, name).box(x, y, z + d - 1, w, h, 1, name).box(x, y, z, 1, h, d, name).box(x + w - 1, y, z, 1, h, d, name); },
  /* Stairs from (x, z) going (dx, dz), rising half a block a step from the
     height y to y + rise, wide across. */
  steps: function (x, z, dx, dz, y, rise, wide, name) {
    var n = rise * 2 - 1;
    for (var i = 0; i < n; i++) {
      var full = Math.floor((i + 1) / 2), half = i % 2 === 0;
      for (var k = 0; k < wide; k++) {
        var X = x + dx * i + (dz ? k : 0), Z = z + dz * i + (dx ? k : 0);
        for (var j = 0; j < full; j++) this.put(X, y + j, Z, name);
        if (half) this.put(X, y + full, Z, name + "/");
      }
    }
    return this;
  },
  tree: function (x, y, z, h, trunk, leaf, cap) {
    for (var j = 0; j < h; j++) this.put(x, y + j, z, trunk);
    for (var a = -2; a <= 2; a++) for (var b = -2; b <= 2; b++) {
      if (Math.abs(a) + Math.abs(b) < 4) { this.put(x + a, y + h, z + b, leaf); if (a || b) this.put(x + a, y + h - 1, z + b, leaf); }
      if (Math.abs(a) + Math.abs(b) < 2) this.put(x + a, y + h + 1, z + b, cap || leaf);
    }
    return this;
  },
  pine: function (x, y, z, h) {
    var j;
    this.put(x, y, z, "logDark");
    for (j = 1; j < h; j++) this.put(x, y + j, z, "pine");
    for (j = 0; j < h - 1; j++) {
      var r = j % 2 ? 1 : (h - 1 - j > 3 ? 2 : 1), name = j % 2 ? "pine" : "pineS";
      for (var a = -r; a <= r; a++) for (var b = -r; b <= r; b++) if ((a || b) && Math.abs(a) + Math.abs(b) <= r + (r > 1 ? 1 : 0)) this.put(x + a, y + 1 + j, z + b, name);
    }
    this.put(x, y + h, z, "pineS");
    return this;
  }
};

/* ------------------------------------------------------------- the maps */
var MAPS = {};

/* Inside a computer: the processor is the hill in the middle. */
MAPS.board = {
  name: "Motherboard", sun: [0.45, 0.78, 0.32], sunCol: [1.0, 0.95, 0.86], sunPow: 2.3, sky: [0.28, 0.46, 0.60], ground: [0.16, 0.36, 0.28],
  zenith: "#0A1B33", horizon: "#2E86A8", fog: 0.0085, stars: 0.5, clouds: 0, air: "bits", accent: "#36E0FF",
  build: function (p) {
    p.sym(1).box(0, 0, 0, W, GROUND, D, "pcb");
    // copper tracks in the board
    p.sym(4);
    for (var i = 0; i < 9; i++) { p.put(7 + i, 1, 21, "traceX").put(7 + i, 1, 26, "traceX").put(7 + i, 1, 23, "traceX").put(7 + i, 1, 24, "traceX"); }
    p.box(6, 1, 18, 1, 1, 12, "traceZ").box(3, 1, 3, 1, 1, 42, "traceG").put(6, 1, 17, "via").put(6, 1, 30, "via");
    // the processor in its socket, with stairs on every side and a heat sink on top
    p.sym(1).box(15, 1, 15, 18, 1, 18, "pins");
    p.box(18, 2, 18, 12, 3, 12, "lid");
    p.sym(4).box(17, 2, 17, 1, 1, 1, "gold").steps(13, 22, 1, 0, 2, 3, 4, "lid");
    p.box(20, 5, 20, 2, 3, 2, "fin").put(20, 8, 20, "led").box(23, 5, 23, 1, 1, 1, "led/");
    // memory sticks in two corners
    p.sym(2);
    [6, 10, 14].forEach(function (x, n) {
      p.box(x, 2, 7, 1, 1, 8, "slot").box(x, 3, 7, 1, 1, 8, "ramFoot").box(x, 4, 7, 1, 2, 8, "ram").box(x, 6, 7 + n, 1, 1, 2, ["ledPink", "led", "ledWarm"][n]);
    });
    p.box(6, 2, 4, 9, 1, 1, "slot");
    // capacitors, joined by a cable walkway to the processor
    p.box(33, 2, 5, 3, 3, 3, "cap").box(38, 2, 5, 3, 4, 3, "cap").box(43, 2, 9, 2, 5, 2, "cap").box(33, 2, 11, 2, 2, 2, "cap");
    p.box(38, 2, 10, 3, 3, 3, "chip").put(39, 5, 11, "led/");
    p.steps(41, 14, -1, 0, 2, 1, 2, "chip").box(38, 2, 13, 2, 2, 4, "chip").steps(40, 13, 1, 0, 2, 0, 1, "chip");
    p.box(30, 4, 20, 9, 1, 2, "cable").box(37, 4, 13, 2, 1, 8, "cable");
    // long chips to hide behind and jump on
    p.box(20, 2, 7, 8, 1, 4, "chipT").box(22, 3, 8, 3, 1, 2, "chip").box(20, 2, 3, 2, 2, 2, "cap").box(26, 2, 3, 2, 3, 2, "cap");
    p.box(3, 2, 21, 3, 1, 6, "chip").box(3, 3, 23, 1, 1, 2, "ledWarm");
    p.box(9, 2, 18, 2, 2, 2, "cap").box(10, 2, 28, 1, 1, 3, "chip").box(17, 2, 12, 1, 1, 2, "chip");
    p.box(42, 2, 20, 2, 2, 2, "cap").put(44, 2, 17, "chip");
    p.put(4, 1, 5, "pad").put(35, 1, 9, "pad").put(41, 1, 18, "pad");
    // the case around it, with a strip of light and ports
    p.sym(4).box(0, 2, 0, W, 5, 1, "caseWall").box(0, 5, 0, W, 1, 1, "led").box(0, 7, 0, 3, 2, 1, "caseWall").box(0, 7, 0, 1, 2, 3, "caseWall");
    p.box(12, 3, 0, 3, 1, 1, "usb").box(32, 3, 0, 3, 1, 1, "usb");
  },
  far: function (p, r) {
    p.sym(1).box(0, 0, 0, 40, 1, 40, "pcb");
    for (var i = 0; i < 40; i += 4) p.box(i, 0, 0, 1, 1, 40, "traceG");
    for (i = 0; i < 70; i++) {
      var a = r() * 6.283, d = 10 + r() * 9, x = Math.round(20 + Math.cos(a) * d), z = Math.round(20 + Math.sin(a) * d), k = r();
      if (k < 0.35) p.box(x, 1, z, 2, 2 + Math.floor(r() * 5), 2, "cap");
      else if (k < 0.6) p.box(x, 1, z, 4, 1, 3, "chip");
      else if (k < 0.8) p.box(x, 1, z, 1, 1, 6, "slot").box(x, 2, z, 1, 3, 6, "ram");
      else p.box(x, 1, z, 3, 3 + Math.floor(r() * 3), 3, "fin").box(x, 6, z, 3, 1, 3, "led");
    }
  }
};

/* A castle with a wall to walk along: the firewall. */
MAPS.keep = {
  name: "Firewall Keep", sun: [0.52, 0.74, 0.40], sunCol: [1.0, 0.94, 0.80], sunPow: 2.7, sky: [0.50, 0.66, 0.90], ground: [0.30, 0.34, 0.22],
  zenith: "#2C7DE0", horizon: "#BFE3FF", fog: 0.0062, stars: 0, clouds: 26, air: "leaf", accent: "#F0B136",
  build: function (p) {
    p.sym(1).box(0, 0, 0, W, GROUND, D, "grass");
    p.sym(4).box(1, 1, 22, 14, 1, 4, "path").box(15, 1, 15, 9, 1, 9, "cobble");
    p.sym(1).box(15, 1, 15, 18, 1, 18, "cobble");
    // the keep's wall, two thick, with a gate in each side and a walk on top
    p.sym(4).box(13, 2, 13, 22, 4, 2, "stoneB").box(21, 2, 13, 6, 3, 2, null).box(21, 5, 13, 6, 1, 2, "plankDark");
    for (var i = 13; i < 35; i += 2) p.put(i, 6, 13, "stoneB");
    p.box(18, 3, 13, 1, 2, 1, "banner").box(29, 3, 13, 1, 2, 1, "banner").put(20, 4, 12, "torch").put(27, 4, 12, "torch");
    // corner towers
    p.box(11, 2, 11, 5, 4, 5, "mossy").box(11, 6, 11, 5, 3, 5, null).box(11, 6, 11, 1, 3, 1, "log").box(15, 6, 11, 1, 1, 1, "stoneB").box(11, 6, 15, 1, 1, 1, "stoneB");
    p.box(11, 6, 12, 1, 1, 3, "stoneB").box(12, 6, 11, 3, 1, 1, "stoneB").box(15, 6, 11, 1, 3, 1, "log").box(11, 6, 15, 1, 3, 1, "log");
    p.box(10, 9, 10, 7, 1, 7, "roof").box(11, 10, 11, 5, 1, 5, "roof").box(12, 11, 12, 3, 1, 3, "roof").put(13, 12, 13, "goldBlock");
    // stairs up to the walk, inside
    p.steps(23 + 5, 15, -1, 0, 2, 0, 1, "stoneB").steps(27, 16, -1, 0, 2, 0, 1, "stoneB");
    p.steps(24 + 7, 15, 0, 1, 2, 0, 1, "stoneB");
    p.steps(15, 25, 0, -1, 2, 4, 2, "stoneB").box(15, 2, 16, 2, 4, 3, "stoneB");
    // the well in the middle, and a jump pad beside it
    p.sym(1).box(22, 2, 22, 4, 1, 4, "stoneB").box(23, 2, 23, 2, 1, 2, "water");
    p.sym(4).box(22, 3, 22, 1, 2, 1, "log").sym(1).box(21, 5, 21, 6, 1, 6, "roof").box(22, 6, 22, 4, 1, 4, "roof");
    p.sym(4).put(19, 1, 24, "pad").box(18, 2, 20, 1, 1, 1, "crate").box(19, 2, 19, 2, 1, 1, "crate").put(19, 3, 19, "crate");
    // outside: trees, crates, a cottage
    p.sym(2).tree(6, 2, 7, 4, "log", "leaves").tree(5, 2, 40, 5, "log", "leaves").tree(8, 2, 30, 4, "log", "leaves").tree(33, 2, 6, 4, "log", "leaves");
    p.box(17, 2, 4, 6, 3, 5, "plank").box(18, 2, 5, 4, 3, 3, null).box(19, 2, 8, 2, 2, 1, null).box(17, 3, 6, 1, 1, 1, null).box(22, 3, 6, 1, 1, 1, null);
    p.box(16, 5, 3, 8, 1, 7, "roof").box(17, 6, 4, 6, 1, 5, "roof").steps(24, 6, 1, 0, 2, 0, 1, "crate");
    p.box(24, 2, 4, 2, 2, 2, "crate").put(26, 2, 4, "crate").put(24, 2, 6, "crate").put(24, 4, 4, "crate");
    p.box(38, 2, 9, 3, 1, 1, "mossy").box(40, 2, 9, 1, 2, 4, "mossy").box(3, 2, 17, 2, 2, 2, "crate").put(5, 2, 18, "crate").put(3, 4, 17, "crateBlue");
    p.box(9, 2, 19, 1, 2, 2, "mossy").box(9, 2, 27, 1, 1, 3, "mossy").box(42, 2, 5, 2, 1, 2, "crateOrange").put(43, 3, 5, "crateOrange");
    // the outer wall
    p.sym(4).box(0, 2, 0, W, 5, 1, "mossy");
    for (i = 0; i < W; i += 2) p.put(i, 7, 0, "stoneB");
    for (i = 6; i < 46; i += 11) p.box(i, 3, 0, 1, 2, 1, "banner");
  },
  far: function (p, r) {
    p.sym(1);
    for (var x = 0; x < 40; x++) for (var z = 0; z < 40; z++) {
      var dx = x - 19.5, dz = z - 19.5, d = Math.sqrt(dx * dx + dz * dz);
      var h = d < 9 ? 1 : 1 + Math.max(0, Math.floor((d - 9) * 0.32 + Math.sin(x * 0.7) * 1.1 + Math.cos(z * 0.55 + x * 0.2) * 1.3));
      p.box(x, 0, z, 1, Math.min(h, 7), 1, "grass");
      if (d > 9.5 && r() < 0.13) p.box(x, Math.min(h, 7), z, 1, 1, 1, "log").box(x, Math.min(h, 7) + 1, z, 1, 1 + Math.floor(r() * 2), 1, "leaves");
    }
  }
};

/* A polar research station around a frozen lake. */
MAPS.frost = {
  name: "Frost Base", sun: [0.55, 0.60, -0.45], sunCol: [1.0, 0.92, 0.80], sunPow: 1.55, sky: [0.44, 0.58, 0.86], ground: [0.34, 0.40, 0.52],
  zenith: "#3E7FC9", horizon: "#DCEEFB", fog: 0.0105, stars: 0, clouds: 14, air: "snow", accent: "#FF8A1F",
  build: function (p) {
    p.sym(1).box(0, 0, 0, W, GROUND, D, "snowG");
    for (var x = 12; x < 36; x++) for (var z = 12; z < 36; z++) { var dx = x - 23.5, dz = z - 23.5; if (dx * dx + dz * dz < 96 + 14 * Math.sin(x * 0.9 + z * 0.4)) p.put(x, 1, z, "ice"); }
    // the bridge over the lake, with stairs at both ends
    p.sym(2).box(13, 4, 22, 11, 1, 4, "grateB").steps(8, 22, 1, 0, 2, 3, 4, "hull").box(13, 2, 22, 1, 2, 1, "hull").box(13, 2, 25, 1, 2, 1, "hull");
    p.box(14, 5, 22, 3, 1, 1, "hullRed").box(20, 5, 25, 3, 1, 1, "hullRed").box(18, 2, 22, 1, 2, 1, "hullRed").box(18, 2, 25, 1, 2, 1, "hullRed");
    // two stations with doors both ends, and a roof to stand on
    p.box(6, 2, 6, 12, 4, 9, "hull").box(7, 2, 7, 10, 3, 7, null).box(10, 2, 14, 3, 3, 1, null).box(17, 2, 9, 1, 3, 3, null).box(6, 2, 10, 1, 3, 2, null);
    p.box(7, 3, 14, 2, 2, 1, "windowBlue").box(14, 3, 14, 2, 2, 1, "windowBlue").box(8, 3, 6, 3, 2, 1, "windowBlue").box(13, 3, 6, 3, 2, 1, "windowBlue");
    p.box(6, 5, 6, 12, 1, 1, "hullRed").box(6, 5, 14, 12, 1, 1, "hullRed").box(8, 2, 8, 2, 1, 2, "crateBlue").put(14, 2, 12, "crateOrange").put(11, 4, 10, "led");
    p.steps(25, 9, -1, 0, 2, 4, 3, "hull").box(15, 6, 7, 1, 1, 1, "hull").box(8, 6, 8, 2, 1, 2, "crateOrange").box(12, 6, 12, 3, 1, 1, "hull");
    p.box(7, 6, 13, 1, 5, 1, "hullRed").put(7, 11, 13, "ledWarm");
    // ice walls, crates and rocks for cover
    p.box(29, 2, 7, 6, 2, 1, "iceBrick").box(34, 2, 8, 1, 2, 4, "iceBrick").put(29, 4, 7, "iceBrick").put(32, 4, 7, "iceBrick").put(34, 4, 10, "iceBrick");
    p.box(39, 2, 14, 2, 2, 2, "crateBlue").put(41, 2, 14, "crateOrange").put(39, 2, 16, "crateOrange").put(39, 4, 14, "crateOrange").box(27, 2, 13, 2, 1, 2, "crateBlue");
    p.box(3, 2, 18, 3, 1, 2, "rock").box(3, 3, 18, 2, 1, 1, "snowG").box(20, 2, 17, 2, 1, 1, "iceBrick").box(16, 2, 19, 1, 2, 1, "iceBrick").box(27, 2, 19, 1, 1, 2, "iceBrick");
    p.box(42, 2, 28, 3, 2, 2, "rock").box(42, 4, 28, 2, 1, 1, "snowG").box(4, 2, 28, 1, 1, 3, "iceBrick");
    p.pine(40, 2, 6, 7).pine(44, 2, 10, 6).pine(37, 2, 4, 5).pine(4, 2, 34, 6).pine(28, 2, 3, 6).pine(3, 2, 14, 5).pine(44, 2, 20, 5);
    p.put(27, 1, 10, "pad").put(3, 1, 24, "pad").put(36, 1, 18, "pad");
    // cliffs all round
    p.sym(1);
    for (var i = 0; i < W; i++) {
      var h = 5 + Math.round(Math.sin(i * 0.9) + Math.sin(i * 0.37 + 1));
      p.sym(4).box(i, 2, 0, 1, h, 1, "rock").put(i, 2 + h, 0, "snowG");
    }
  },
  far: function (p, r) {
    p.sym(1);
    for (var x = 0; x < 40; x++) for (var z = 0; z < 40; z++) {
      var dx = x - 19.5, dz = z - 19.5, d = Math.sqrt(dx * dx + dz * dz);
      var h = d < 9.5 ? 1 : 1 + Math.max(0, Math.floor((d - 9.5) * 0.75 + Math.sin(x * 0.8 + 2) * 1.7 + Math.cos(z * 0.75 + x * 0.3) * 1.8));
      p.box(x, 0, z, 1, Math.min(h, 12), 1, "snowG");
      if (d > 10 && h < 4 && r() < 0.16) p.box(x, h, z, 1, 2, 1, "pine").box(x, h + 2, z, 1, 1, 1, "pineS");
    }
  }
};

/* A stepped temple in the desert, with a way through underneath. */
MAPS.temple = {
  name: "Sun Temple", sun: [-0.50, 0.70, 0.42], sunCol: [1.0, 0.90, 0.70], sunPow: 2.2, sky: [0.50, 0.58, 0.74], ground: [0.44, 0.35, 0.22],
  zenith: "#2F8FD8", horizon: "#FFE7BE", fog: 0.0072, stars: 0, clouds: 7, air: "dust", accent: "#1BA39C",
  build: function (p) {
    p.sym(1).box(0, 0, 0, W, GROUND, D, "sand");
    p.box(11, 1, 11, 26, 1, 26, "sandTop").sym(4).box(1, 1, 22, 11, 1, 4, "tileTeal");
    // the temple: five steps, with stairs up the middle of two sides and tunnels through
    p.sym(1);
    for (var i = 0; i < 5; i++) p.box(14 + i * 2, 2 + i, 14 + i * 2, 20 - i * 4, 1, 20 - i * 4, "sandS");
    p.sym(4).box(14, 2, 14, 1, 1, 1, "goldBlock").put(16, 3, 16, "carved2").put(18, 4, 18, "carved").put(20, 5, 20, "carved2");
    p.sym(1).box(14, 2, 22, 20, 3, 4, null).box(22, 2, 14, 4, 3, 20, null);
    p.box(14, 1, 22, 20, 1, 4, "tileTeal").box(22, 1, 14, 4, 1, 20, "tileTeal");
    p.sym(4).box(18, 2, 21, 1, 1, 1, null).box(17, 5, 21, 1, 1, 6, "sandS").box(16, 4, 21, 1, 1, 6, "sandS").box(15, 3, 21, 1, 1, 1, "column").box(15, 3, 26, 1, 1, 1, "column");
    p.box(14, 2, 21, 1, 3, 1, "column").box(14, 2, 26, 1, 3, 1, "column").box(14, 5, 21, 1, 1, 6, "carved").put(20, 4, 21, "torch");
    p.steps(27, 13, 0, 1, 2, 1, 3, "sandS").steps(27, 15, 0, 1, 3, 1, 3, "sandS").steps(27, 17, 0, 1, 4, 1, 3, "sandS").steps(27, 19, 0, 1, 5, 1, 1, "sandS");
    p.sym(1).box(23, 6, 23, 2, 1, 2, "sandS").box(23, 7, 23, 2, 1, 2, "goldBlock").box(22, 6, 22, 4, 1, 4, "sandS").sym(4).put(22, 7, 22, "torch");
    // rows of columns, some of them broken
    p.sym(4);
    [[8, 14, 4], [8, 18, 5], [8, 29, 5], [8, 33, 2]].forEach(function (c) { p.box(c[0], 2, c[1], 1, c[2], 1, "column"); });
    p.box(7, 6, 14, 3, 1, 1, "sandB").box(8, 7, 18, 1, 1, 12, "carved2").put(8, 7, 17, "carved2").put(8, 7, 30, "carved2");
    // the market, with awnings to jump on
    p.sym(2).box(4, 2, 4, 1, 3, 1, "log").box(9, 2, 4, 1, 3, 1, "log").box(4, 2, 8, 1, 3, 1, "log").box(9, 2, 8, 1, 3, 1, "log").box(3, 5, 3, 8, 1, 7, "awningR");
    p.box(5, 2, 6, 4, 1, 1, "plank").put(6, 2, 4, "crate").put(11, 2, 6, "crate").box(11, 2, 7, 2, 2, 2, "crate").box(13, 2, 8, 1, 1, 1, "crate");
    p.box(37, 2, 3, 1, 3, 1, "log").box(42, 2, 3, 1, 3, 1, "log").box(37, 2, 7, 1, 3, 1, "log").box(42, 2, 7, 1, 3, 1, "log").box(36, 5, 2, 8, 1, 7, "awningB");
    p.box(38, 2, 5, 4, 1, 1, "plank").box(34, 2, 6, 1, 1, 2, "crate").put(35, 2, 5, "crate").put(35, 3, 5, "crate").box(33, 2, 6, 1, 2, 2, "crate");
    p.box(18, 2, 5, 5, 2, 1, "sandB").box(26, 2, 5, 4, 3, 1, "sandB").box(29, 2, 6, 1, 2, 3, "sandB").box(18, 2, 6, 1, 1, 2, "sandB");
    p.tree(15, 2, 4, 5, "palm", "palmLeaf").tree(5, 2, 38, 6, "palm", "palmLeaf").tree(42, 2, 12, 5, "palm", "palmLeaf").tree(24, 2, 9, 5, "palm", "palmLeaf");
    p.put(4, 1, 13, "pad").put(35, 1, 10, "pad").put(19, 1, 24, "pad").box(3, 2, 26, 2, 1, 2, "sandB").box(4, 2, 18, 1, 2, 3, "sandB");
    // the outer wall
    p.sym(4).box(0, 2, 0, W, 5, 1, "sandB").box(0, 7, 0, W, 1, 1, "sandS");
    for (i = 3; i < W; i += 6) p.box(i, 4, 0, 1, 1, 1, "carved");
  },
  far: function (p, r) {
    p.sym(1);
    for (var x = 0; x < 40; x++) for (var z = 0; z < 40; z++) {
      var dx = x - 19.5, dz = z - 19.5, d = Math.sqrt(dx * dx + dz * dz);
      p.box(x, 0, z, 1, d < 9 ? 1 : 1 + Math.max(0, Math.floor(Math.sin(x * 0.42) * 1.3 + Math.cos(z * 0.38) * 1.3 + 0.6)), 1, "sand");
      if (d > 9.5 && r() < 0.02) p.tree(x, 1, z, 2, "palm", "palmLeaf");
    }
    [[3, 4, 6], [31, 2, 7], [33, 32, 5], [2, 30, 4]].forEach(function (q) { for (var i = 0; i < q[2]; i++) p.box(q[0] - i + q[2] - 2, 1 + (q[2] - 1 - i), q[1] - i + q[2] - 2, 1 + i * 2, 1, 1 + i * 2, "sandS"); });
  }
};

/* A city yard at night: containers, catwalks and neon. */
MAPS.neon = {
  name: "Neon Yard", sun: [-0.42, 0.72, -0.50], sunCol: [0.62, 0.70, 1.0], sunPow: 1.35, sky: [0.42, 0.40, 0.78], ground: [0.40, 0.24, 0.46],
  zenith: "#0B0A2A", horizon: "#6A2F8E", fog: 0.0098, stars: 1, clouds: 0, air: "spark", accent: "#FF3FA8",
  build: function (p) {
    p.sym(1).box(0, 0, 0, W, GROUND, D, "concrete").box(20, 1, 1, 8, 1, 46, "asphalt").box(1, 1, 20, 46, 1, 8, "asphalt");
    p.sym(4);
    for (var i = 2; i < 19; i += 3) p.box(i, 1, 23, 2, 1, 1, "lineX");
    p.box(19, 1, 19, 1, 1, 10, "neonFloor");
    // the light tower in the middle
    p.sym(1).box(21, 2, 21, 6, 1, 6, "concrete").box(22, 3, 22, 4, 1, 4, "tower").box(23, 4, 23, 2, 6, 2, "tower2");
    p.sym(4).box(21, 2, 21, 1, 3, 1, "neonCyan").put(23, 6, 22, "neonPink").put(24, 8, 22, "neonLime").put(20, 2, 23, "concrete/").put(20, 2, 24, "concrete/");
    // catwalks on two sides, up stairs, over the road
    p.sym(2).box(12, 5, 13, 24, 1, 3, "grateB").steps(5, 13, 1, 0, 2, 4, 3, "concrete").box(15, 2, 13, 1, 3, 1, "neonCyan").box(15, 2, 15, 1, 3, 1, "neonCyan").box(32, 2, 13, 1, 3, 1, "neonPink").box(32, 2, 15, 1, 3, 1, "neonPink");
    p.box(33, 5, 13, 3, 1, 9, "grateB").box(33, 2, 21, 1, 3, 1, "neonPink").box(35, 2, 21, 1, 3, 1, "neonPink").box(18, 6, 13, 3, 1, 1, "hazard").box(26, 6, 15, 3, 1, 1, "hazard").put(12, 6, 13, "neonLime");
    // containers, stacked
    p.box(4, 2, 5, 7, 2, 3, "contR").box(5, 4, 5, 5, 2, 3, "contB").box(13, 2, 4, 3, 2, 6, "contY").box(36, 2, 6, 6, 2, 3, "contB").box(41, 2, 11, 3, 2, 6, "contR").box(41, 4, 12, 3, 2, 4, "contY");
    p.steps(11, 5, 1, 0, 2, 0, 1, "concrete").put(11, 2, 6, "crateBlue").put(35, 2, 7, "crateOrange").box(30, 2, 5, 2, 2, 2, "crateBlue").put(32, 2, 5, "crateOrange").put(30, 4, 5, "crateOrange");
    // shops on the corners, lit up
    p.box(3, 2, 29, 5, 4, 6, "tower").box(8, 2, 30, 1, 3, 4, "shop").box(3, 6, 29, 6, 1, 6, "concrete").put(8, 5, 31, "signA").put(8, 5, 32, "signB").box(3, 7, 29, 6, 1, 1, "neonPink");
    p.box(13, 2, 33, 4, 1, 1, "concrete").put(13, 3, 33, "neonLime").put(16, 3, 33, "neonLime").box(12, 2, 28, 1, 1, 3, "hazard").box(17, 2, 18, 2, 1, 1, "hazard").box(29, 2, 18, 1, 2, 1, "concrete");
    p.box(25, 2, 9, 3, 1, 1, "hazard").box(20, 2, 5, 1, 1, 3, "hazard").box(9, 2, 18, 2, 2, 1, "crateBlue").put(8, 2, 18, "crateOrange");
    p.put(37, 1, 18, "pad").put(3, 1, 11, "pad").put(26, 1, 6, "pad");
    // walls of buildings
    p.sym(4).box(0, 2, 0, W, 7, 1, "towerDim").box(0, 4, 0, W, 1, 1, "concrete").box(0, 9, 0, W, 1, 1, "neonCyan");
    p.box(6, 5, 0, 5, 3, 1, "tower2").box(30, 5, 0, 7, 3, 1, "tower2").box(14, 6, 0, 2, 2, 1, "signA").box(24, 6, 0, 2, 2, 1, "signB");
  },
  far: function (p, r) {
    p.sym(1).box(0, 0, 0, 40, 1, 40, "asphalt");
    for (var i = 0; i < 90; i++) {
      var a = r() * 6.283, d = 9.5 + r() * 10, x = Math.round(20 + Math.cos(a) * d), z = Math.round(20 + Math.sin(a) * d), h = 3 + Math.floor(r() * r() * 11);
      if (Math.abs(x - 20) < 8 && Math.abs(z - 20) < 8) continue;
      p.box(x, 1, z, 2, h, 2, r() < 0.7 ? "tower" : "tower2").box(x, 1 + h, z, 2, 1, 2, r() < 0.5 ? "neonPink" : r() < 0.5 ? "neonCyan" : "neonLime");
    }
  }
};

var FAR = { w: 40, h: 15, k: 4 };   // the far scene: its cells, and metres in each
function buildMap(id) {
  var m = MAPS[id], g = new Grid(W, H, D), f = new Grid(FAR.w, FAR.h, FAR.w);
  m.build(new Pen(g));
  m.far(new Pen(f), rng(7 + id.length * 31));
  // nothing of the far scene stands where the arena is
  for (var y = 0; y < FAR.h; y++) for (var x = 14; x < 26; x++) for (var z = 14; z < 26; z++) f.put(x, y, z, 0);
  return { id: id, def: m, grid: g, far: f };
}
