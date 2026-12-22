/* Block Arena: the pictures on the blocks.

   Every texture is drawn here, pixel by pixel, on a 32 by 32 square, so the
   game downloads no images. The fourth channel is not see through: it says how
   brightly a pixel glows, which is how lights, screens and neon stay bright in
   the shade. T.make() returns every layer, ready for the graphics card. */
var S = 32;

function rng(seed) {
  var a = seed >>> 0;
  return function () {
    a = (a + 0x6D2B79F5) >>> 0;
    var t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function hex(c) {
  if (typeof c !== "string") return c;
  return [parseInt(c.slice(1, 3), 16), parseInt(c.slice(3, 5), 16), parseInt(c.slice(5, 7), 16)];
}
function mix(a, b, t) { a = hex(a); b = hex(b); return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }

/* A 5 by 7 alphabet for the letters on robots, chips and signs. */
var FONT = {
  A: "01110100011000111111100011000110001", B: "11110100011000111110100011000111110", C: "01110100011000010000100001000101110",
  D: "11110100011000110001100011000111110", E: "11111100001000011110100001000011111", F: "11111100001000011110100001000010000",
  G: "01110100011000010111100011000101111", I: "01110001000010000100001000010001110", K: "10001100101010011000101001001010001",
  M: "10001110111010110101100011000110001", N: "10001110011010110011100011000110001", O: "01110100011000110001100011000101110",
  P: "11110100011000111110100001000010000", R: "11110100011000111110101001001010001", S: "01111100001000001110000010000111110",
  T: "11111001000010000100001000010000100", U: "10001100011000110001100011000101110", W: "10001100011000110101101011101110001",
  X: "10001100010101000100010101000110001", Y: "10001100010101000100001000010000100", Z: "11111000010001000100010001000011111",
  H: "10001100011000111111100011000110001", L: "10000100001000010000100001000011111", V: "10001100011000110001010100101000100",
  "4": "00010001100101010010111110001000010", "8": "01110100011000101110100011000101110",
  "0": "01110100011001110101110011000101110", "1": "00100011000010000100001000010001110", "?": "01110100010000100010001000000000100",
  "+": "00000001000010011111001000010000000", "/": "00001000010001000100010001000010000", ">": "10000010000010000010001000100010000"
};

/* One texture being drawn. */
function Tex(seed) { this.d = new Uint8Array(S * S * 4); this.r = rng(seed); }
Tex.prototype = {
  px: function (x, y, c, glow) {
    if (x < 0 || y < 0 || x >= S || y >= S) return this;
    c = hex(c);
    var i = (y * S + x) * 4, d = this.d;
    d[i] = Math.max(0, Math.min(255, c[0])); d[i + 1] = Math.max(0, Math.min(255, c[1])); d[i + 2] = Math.max(0, Math.min(255, c[2]));
    d[i + 3] = Math.round((glow || 0) * 255);
    return this;
  },
  rect: function (x, y, w, h, c, glow) { c = hex(c); for (var j = y; j < y + h; j++) for (var i = x; i < x + w; i++) this.px(i, j, c, glow); return this; },
  fill: function (c, glow) { return this.rect(0, 0, S, S, c, glow); },
  frame: function (x, y, w, h, t, c, glow) { return this.rect(x, y, w, t, c, glow).rect(x, y + h - t, w, t, c, glow).rect(x, y, t, h, c, glow).rect(x + w - t, y, t, h, c, glow); },
  /* Grain: every block of n by n pixels a little lighter or darker. */
  grain: function (amount, n, x, y, w, h) {
    n = n || 1; x = x || 0; y = y || 0; w = w || S; h = h || S;
    for (var j = y; j < y + h; j += n) for (var i = x; i < x + w; i += n) {
      var k = (this.r() - 0.5) * 2 * amount;
      for (var b = 0; b < n; b++) for (var a = 0; a < n; a++) {
        if (i + a >= S || j + b >= S) continue;
        var o = ((j + b) * S + i + a) * 4;
        for (var q = 0; q < 3; q++) this.d[o + q] = Math.max(0, Math.min(255, this.d[o + q] + k));
      }
    }
    return this;
  },
  spots: function (count, c, w, h, glow) {
    for (var i = 0; i < count; i++) this.rect(Math.floor(this.r() * S), Math.floor(this.r() * S), w || 2, h || 2, c, glow);
    return this;
  },
  /* A raised edge: light from the top left, dark at the bottom right. */
  bevel: function (x, y, w, h, t, light, dark) {
    for (var k = 0; k < t; k++) {
      this.shade(x + k, y + k, w - 2 * k, 1, light).shade(x + k, y + k, 1, h - 2 * k, light);
      this.shade(x + k, y + h - 1 - k, w - 2 * k, 1, -dark).shade(x + w - 1 - k, y + k, 1, h - 2 * k, -dark);
    }
    return this;
  },
  shade: function (x, y, w, h, k) {
    for (var j = y; j < y + h; j++) for (var i = x; i < x + w; i++) {
      if (i < 0 || j < 0 || i >= S || j >= S) continue;
      var o = (j * S + i) * 4;
      for (var q = 0; q < 3; q++) this.d[o + q] = Math.max(0, Math.min(255, this.d[o + q] + k));
    }
    return this;
  },
  text: function (s, x, y, k, c, glow) {
    for (var n = 0; n < s.length; n++) {
      var g = FONT[s.charAt(n)];
      if (g) for (var i = 0; i < 35; i++) if (g.charAt(i) === "1") this.rect(x + n * 6 * k + (i % 5) * k, y + Math.floor(i / 5) * k, k, k, c, glow);
    }
    return this;
  },
  disc: function (cx, cy, r, c, glow) {
    for (var j = 0; j < S; j++) for (var i = 0; i < S; i++) { var dx = i + 0.5 - cx, dy = j + 0.5 - cy; if (dx * dx + dy * dy <= r * r) this.px(i, j, c, glow); }
    return this;
  }
};

function planks(t, base, dark, rows) {
  t.fill(base).grain(7);
  var h = S / rows;
  for (var r = 0; r < rows; r++) {
    t.shade(0, r * h, S, h, (t.r() - 0.5) * 22);
    for (var i = 0; i < 5; i++) t.shade(Math.floor(t.r() * S), r * h + 1 + Math.floor(t.r() * (h - 2)), 4 + Math.floor(t.r() * 10), 1, -14);
    t.rect(0, r * h + h - 1, S, 1, dark);
    var cut = (r % 2) * 16 + 7;
    t.rect(cut, r * h, 1, h, dark);
    t.shade(0, r * h, S, 1, 14);
  }
  return t;
}
function bricks(t, base, mortar, rows, wide, vary) {
  t.fill(mortar).grain(5);
  var h = S / rows;
  for (var r = 0; r < rows; r++) for (var c = -1; c < S / wide + 1; c++) {
    var x = c * wide + (r % 2 ? wide / 2 : 0), k = (t.r() - 0.5) * (vary || 26);
    for (var j = 0; j < h - 1; j++) for (var i = 0; i < wide - 1; i++) {
      var X = x + i; if (X < 0 || X >= S) continue;
      t.px(X, r * h + j, base).shade(X, r * h + j, 1, 1, k + (t.r() - 0.5) * 10 + (j === 0 ? 14 : j === h - 2 ? -12 : 0));
    }
  }
  return t;
}
function metal(t, base, rivets) {
  t.fill(base).grain(3, 1);
  for (var y = 0; y < S; y += 2) t.shade(0, y, S, 1, (t.r() - 0.5) * 8);
  t.bevel(0, 0, S, S, 2, 26, 30);
  if (rivets) [[4, 4], [26, 4], [4, 26], [26, 26]].forEach(function (p) { t.shade(p[0], p[1], 2, 2, -34).shade(p[0], p[1], 1, 1, 60); });
  return t;
}

/* Every texture, by name. The order they are listed in is their layer. */
var ART = {
  /* ------------------------------------------------------ motherboard */
  pcb: function (t) {
    t.fill("#0F7A4C").grain(4, 2).grain(3);
    t.shade(0, 0, S, 1, -10).shade(0, 0, 1, S, -10);
    for (var i = 0; i < 3; i++) { var x = 5 + Math.floor(t.r() * 22), y = 5 + Math.floor(t.r() * 22); t.disc(x, y, 1.6, "#0A5A38").px(x, y, "#0A3D28"); }
  },
  pcb2: function (t) {
    ART.pcb(t);
    t.rect(6, 9, 6, 3, "#D9DEE3").rect(6, 9, 2, 3, "#9AA3AC").rect(10, 9, 2, 3, "#9AA3AC");
    t.rect(19, 18, 3, 7, "#20262B").rect(19, 18, 3, 2, "#B8C0C8").rect(19, 23, 3, 2, "#B8C0C8");
  },
  traceX: function (t) { ART.pcb(t); [6, 13, 20, 27].forEach(function (y) { t.rect(0, y - 1, S, 4, "#0B6640").rect(0, y, S, 2, "#19B071"); }); },
  traceZ: function (t) { ART.pcb(t); [6, 13, 20, 27].forEach(function (x) { t.rect(x - 1, 0, 4, S, "#0B6640").rect(x, 0, 2, S, "#19B071"); }); },
  traceG: function (t) { ART.pcb(t); t.rect(9, 0, 14, S, "#0B6640").rect(11, 0, 10, S, "#F3B63A").rect(11, 0, 3, S, "#FFD97A").rect(19, 0, 2, S, "#C98A1C"); },
  via: function (t) { ART.pcb(t); [[8, 8], [24, 8], [8, 24], [24, 24]].forEach(function (p) { t.disc(p[0], p[1], 5, "#F0B136").disc(p[0], p[1], 3.6, "#FFD877").disc(p[0], p[1], 2, "#0B2D20"); }); },
  gold: function (t) { t.fill("#F0B136").grain(8, 2); t.bevel(0, 0, S, S, 3, 34, 40).shade(8, 6, 16, 2, 34); },
  pins: function (t) { t.fill("#14523A"); for (var y = 2; y < S; y += 8) for (var x = 2; x < S; x += 8) t.rect(x, y, 5, 5, "#F0B136").rect(x, y, 5, 1, "#FFE08F").rect(x, y + 4, 5, 1, "#B57A15"); },
  lid: function (t) { t.fill("#C5CDD6").grain(4, 1); for (var y = 0; y < S; y++) t.shade(0, y, S, 1, (t.r() - 0.5) * 10); t.shade(0, 0, S, 1, 12).shade(0, S - 1, S, 1, -10); },
  lidEdge: function (t) { t.fill("#AEB7C2").grain(5); t.bevel(0, 0, S, S, 3, 30, 34); },
  chip: function (t) { t.fill("#23282F").grain(5, 1).grain(4, 2); t.shade(0, 0, S, 1, 12); },
  chipText: function (t) { ART.chip(t); t.text("ROM", 7, 6, 1, "#AEB8C4").text("8 BIT", 2, 17, 1, "#6B7683"); t.disc(27, 6, 1.6, "#8A95A3"); },
  leg: function (t) { t.fill("#1B2026").grain(4); [3, 13, 23].forEach(function (x) { t.rect(x, 8, 6, 24, "#C9D1DA").rect(x, 8, 2, 24, "#EEF2F6").rect(x + 5, 8, 1, 24, "#8892A0"); }); },
  capSide: function (t) { t.fill("#1D3F8F").grain(4, 1); t.rect(4, 0, 6, S, "#C9D6F2"); for (var y = 3; y < S; y += 8) t.rect(5, y, 4, 2, "#1D3F8F"); t.shade(24, 0, 8, S, -14).shade(14, 0, 3, S, 22); },
  capTop: function (t) { t.fill("#D5DCE4").grain(4); t.rect(15, 3, 2, 26, "#8D98A6").rect(3, 15, 26, 2, "#8D98A6").bevel(0, 0, S, S, 2, 18, 26); },
  ram: function (t) { t.fill("#127A50").grain(4, 2); t.rect(2, 5, 12, 20, "#1C2127").rect(18, 5, 12, 20, "#1C2127").shade(2, 5, 12, 1, 40).shade(18, 5, 12, 1, 40).text("4G", 3, 10, 1, "#9AA6B2").text("4G", 19, 10, 1, "#9AA6B2"); },
  ramGold: function (t) { t.fill("#0E5F3E").grain(4); for (var x = 1; x < S; x += 4) t.rect(x, 8, 3, 24, "#F0B136").rect(x, 8, 1, 24, "#FFE08F"); },
  slot: function (t) { t.fill("#2B4B8C").grain(5, 2); t.rect(0, 12, S, 8, "#14244A").bevel(0, 0, S, S, 2, 24, 28); },
  fin: function (t) { t.fill("#8E99A7"); for (var x = 0; x < S; x += 8) t.rect(x, 0, 5, S, "#C3CCD7").rect(x, 0, 1, S, "#EEF2F6").rect(x + 5, 0, 3, S, "#5B6675"); },
  finTop: function (t) { t.fill("#59636F"); for (var x = 0; x < S; x += 8) t.rect(x, 0, 5, S, "#D3DBE4").shade(x, 0, 1, S, 20); },
  led: function (t) { t.fill("#152A3A"); t.rect(4, 4, 24, 24, "#36E0FF", 1).rect(8, 8, 16, 16, "#C9F8FF", 1).frame(2, 2, 28, 28, 2, "#0B1720"); },
  ledWarm: function (t) { t.fill("#3A2415"); t.rect(4, 4, 24, 24, "#FFA62B", 1).rect(8, 8, 16, 16, "#FFE9B8", 1).frame(2, 2, 28, 28, 2, "#20130B"); },
  ledPink: function (t) { t.fill("#3A1530"); t.rect(4, 4, 24, 24, "#FF4FB4", 1).rect(8, 8, 16, 16, "#FFD6EE", 1).frame(2, 2, 28, 28, 2, "#200B1A"); },
  usb: function (t) { metal(t, "#B9C2CC"); t.rect(4, 9, 24, 14, "#12161B").rect(6, 11, 20, 5, "#2F7BFF").rect(8, 17, 3, 4, "#F0B136").rect(14, 17, 3, 4, "#F0B136").rect(20, 17, 3, 4, "#F0B136"); },
  caseWall: function (t) { t.fill("#2A313B").grain(3, 1); t.bevel(0, 0, S, S, 1, 18, 20); for (var y = 5; y < 28; y += 6) for (var x = 5 + (y % 12 === 5 ? 3 : 0); x < 28; x += 6) t.disc(x, y, 1.7, "#12161B"); },
  cable: function (t) { t.fill("#D83A34").grain(5, 1); t.shade(0, 0, S, 5, 26).shade(0, 24, S, 8, -30).rect(0, 14, S, 1, "#A82620"); },
  /* ----------------------------------------------------- castle and wild */
  grass: function (t) { t.fill("#5DB53C").grain(12, 2).grain(8, 1).spots(9, "#7DD157", 1, 2).spots(7, "#459A2B", 2, 1); },
  grassSide: function (t) {
    ART.dirt(t);
    for (var x = 0; x < S; x += 2) { var h = 7 + Math.floor(t.r() * 5); t.rect(x, 0, 2, h, mix("#5DB53C", "#468F2C", t.r())); }
    t.grain(6, 1, 0, 0, S, 10);
  },
  dirt: function (t) { t.fill("#8A5A35").grain(14, 2).grain(8).spots(8, "#6D4426", 2, 2).spots(6, "#A8764B", 2, 2); },
  path: function (t) { t.fill("#C2A56B").grain(12, 2).grain(7).spots(8, "#A98C55", 3, 2).spots(6, "#D8BE86", 2, 2); },
  stone: function (t) { bricks(t, "#9AA3AE", "#6C7580", 4, 16, 24); },
  stoneTop: function (t) { bricks(t, "#A9B2BC", "#7B8590", 2, 16, 18); },
  mossy: function (t) { bricks(t, "#9AA3AE", "#6C7580", 4, 16, 24); for (var i = 0; i < 26; i++) t.rect(Math.floor(t.r() * S), Math.floor(t.r() * t.r() * S), 3, 2, mix("#5DA03C", "#3F7D29", t.r())); },
  darkStone: function (t) { bricks(t, "#5B6470", "#3B424C", 4, 16, 18); },
  cobble: function (t) {
    t.fill("#565F6B").grain(5);
    [[1, 1, 9, 7], [11, 1, 11, 8], [23, 1, 8, 6], [1, 9, 7, 9], [9, 10, 12, 8], [22, 8, 9, 10], [1, 19, 10, 6], [12, 19, 9, 6], [22, 19, 9, 6], [1, 26, 8, 5], [10, 26, 12, 5], [23, 26, 8, 5]].forEach(function (b) {
      t.rect(b[0], b[1], b[2], b[3], mix("#8A94A0", "#A7B0BA", t.r())).bevel(b[0], b[1], b[2], b[3], 1, 16, 20);
    });
    t.grain(5);
  },
  log: function (t) { t.fill("#7A5230").grain(6); for (var x = 0; x < S; x += 4) t.shade(x, 0, 2, S, (t.r() - 0.5) * 34).shade(x + 3, 0, 1, S, -22); },
  logEnd: function (t) { t.fill("#5E3D22"); t.rect(3, 3, 26, 26, "#C49A62").frame(7, 7, 18, 18, 2, "#A67C48").frame(12, 12, 8, 8, 2, "#A67C48").grain(6); },
  leaves: function (t) { t.fill("#2F8F3A").grain(26, 2).grain(10).spots(12, "#4FBF52", 2, 2).spots(12, "#1F6E2B", 2, 2); },
  plank: function (t) { planks(t, "#C08B4F", "#7D5528", 4); },
  plankDark: function (t) { planks(t, "#7C4F2C", "#46290F", 4); },
  roof: function (t) { t.fill("#B8392F"); for (var y = 0; y < S; y += 8) { for (var x = -4 + (y % 16 ? 4 : 0); x < S; x += 8) t.rect(x, y, 7, 7, mix("#C9463A", "#A53127", t.r())).shade(x, y, 7, 1, 18); t.shade(0, y + 7, S, 1, -40); } },
  banner: function (t) { t.fill("#2458C9").grain(5, 2); t.frame(0, 0, S, S, 2, "#F0B136"); t.rect(12, 8, 8, 11, "#F5F7FB").rect(13, 19, 6, 3, "#F5F7FB").rect(15, 22, 2, 2, "#F5F7FB").rect(15, 11, 2, 6, "#2458C9").rect(13, 13, 6, 2, "#2458C9"); },
  torch: function (t) { ART.darkStone(t); t.rect(9, 9, 14, 14, "#FF9A2B", 1).rect(12, 12, 8, 8, "#FFF0B8", 1).frame(7, 7, 18, 18, 2, "#2A2F37"); },
  crate: function (t) { planks(t, "#D39B58", "#8A5F2E", 4); t.frame(0, 0, S, S, 4, "#9C6A35").bevel(0, 0, S, S, 1, 26, 26); for (var i = 4; i < 28; i++) t.rect(i, i, 2, 2, "#9C6A35"); [[1, 1], [29, 1], [1, 29], [29, 29]].forEach(function (p) { t.rect(p[0], p[1], 2, 2, "#5D3C18"); }); },
  crateBlue: function (t) { metal(t, "#2F7BFF"); t.rect(5, 5, 22, 22, "#2566DC").bevel(5, 5, 22, 22, 1, -30, -30).rect(9, 14, 14, 4, "#EAF2FF"); },
  crateOrange: function (t) { metal(t, "#FF8A1F"); t.rect(5, 5, 22, 22, "#E5730E").bevel(5, 5, 22, 22, 1, -30, -30).rect(9, 14, 14, 4, "#FFF3E2"); },
  pad: function (t) { metal(t, "#2C3440"); t.frame(3, 3, 26, 26, 2, "#8CFF5A", 1); [6, 14].forEach(function (y) { for (var i = 0; i < 6; i++) t.rect(15 - i, y + i, 2, 3, "#C8FFB0", 1).rect(15 + i, y + i, 2, 3, "#C8FFB0", 1); }); },
  hazard: function (t) { for (var y = 0; y < S; y++) for (var x = 0; x < S; x++) t.px(x, y, ((x + y) >> 3) % 2 ? "#F7C325" : "#23262B"); t.grain(5).bevel(0, 0, S, S, 1, 20, 20); },
  /* ------------------------------------------------------------- frost */
  snow: function (t) { t.fill("#EEF5FC").grain(5, 2).grain(3).spots(8, "#DCE9F6", 3, 2).spots(5, "#FFFFFF", 2, 2); },
  snowSide: function (t) { ART.rock(t); for (var x = 0; x < S; x += 2) t.rect(x, 0, 2, 9 + Math.floor(t.r() * 6), "#EEF5FC"); t.grain(4); },
  rock: function (t) { t.fill("#7E8CA0").grain(13, 4).grain(8, 2).spots(6, "#667389", 5, 2).spots(5, "#97A5B8", 4, 2); },
  ice: function (t) { t.fill("#8FD6F7").grain(6, 4).grain(4); for (var i = 0; i < 9; i++) { var x = Math.floor(t.r() * 26), y = Math.floor(t.r() * 26), n = 3 + Math.floor(t.r() * 8); for (var k = 0; k < n; k++) t.px(x + k, y + k, "#D8F4FF"); } t.shade(0, 0, S, 1, 18).shade(0, 0, 1, S, 18); },
  iceBrick: function (t) { bricks(t, "#A6E0FA", "#6FBCE4", 2, 16, 14); for (var i = 0; i < 6; i++) { var x = Math.floor(t.r() * 26), y = Math.floor(t.r() * 26); for (var k = 0; k < 5; k++) t.px(x + k, y + k, "#E9FAFF"); } },
  pine: function (t) { t.fill("#1F6B52").grain(22, 2).grain(9).spots(10, "#2F8D6B", 2, 2).spots(9, "#154C3B", 2, 2); },
  pineSnow: function (t) { ART.pine(t); for (var x = 0; x < S; x += 2) t.rect(x, 0, 2, 4 + Math.floor(t.r() * 9), "#F2F8FE"); },
  logDark: function (t) { t.fill("#5A4032").grain(6); for (var y = 0; y < S; y += 8) t.shade(0, y, S, 2, 16).shade(0, y + 6, S, 2, -26); },
  hull: function (t) { metal(t, "#E8EEF5", true); t.rect(6, 6, 20, 20, "#D5DEE8").bevel(6, 6, 20, 20, 1, -20, -24); },
  hullRed: function (t) { metal(t, "#E6493E", true); t.rect(0, 13, S, 6, "#FFFFFF").shade(0, 18, S, 1, -40); },
  windowBlue: function (t) { metal(t, "#D5DEE8"); t.rect(4, 4, 24, 24, "#0F4C7A", 0.15); for (var i = 0; i < 14; i++) t.rect(6 + i, 24 - i, 3, 1, "#7FD4FF", 0.45); t.frame(4, 4, 24, 24, 1, "#8592A3"); },
  /* ------------------------------------------------------------ temple */
  sand: function (t) { t.fill("#EBCB84").grain(7, 2).grain(5); for (var y = 3; y < S; y += 8) for (var x = 0; x < S; x++) t.shade(x, y + Math.round(Math.sin(x / 32 * 6.283) * 2), 1, 1, -13); },
  sandstone: function (t) { bricks(t, "#E2B566", "#B5853D", 2, 32, 12); t.grain(5, 2); },
  sandBrick: function (t) { bricks(t, "#DDAE5E", "#A87A36", 4, 16, 20); },
  sandTop: function (t) { t.fill("#EFC97C").grain(6, 2).bevel(0, 0, S, S, 2, 16, 26); },
  carved: function (t) {
    ART.sandstone(t); t.frame(2, 2, 28, 28, 2, "#A87A36").shade(4, 4, 24, 1, -20);
    t.disc(16, 13, 6, "#1BA39C").disc(16, 13, 3.6, "#0E6D69").disc(16, 13, 1.8, "#FFE08F", 0.3).rect(8, 22, 16, 2, "#1BA39C").rect(11, 25, 10, 2, "#C9463A");
  },
  carved2: function (t) { ART.sandstone(t); t.frame(2, 2, 28, 28, 2, "#A87A36"); [[8, 7], [18, 7], [8, 18], [18, 18]].forEach(function (p, i) { t.rect(p[0], p[1], 6, 6, ["#C9463A", "#1BA39C", "#2F6FD0", "#C9463A"][i]).bevel(p[0], p[1], 6, 6, 1, 30, 30); }); },
  column: function (t) { t.fill("#F1DDB0").grain(4); for (var x = 0; x < S; x += 8) t.shade(x, 0, 3, S, 10).shade(x + 5, 0, 2, S, -26); },
  tileTeal: function (t) { t.fill("#0E6D69"); for (var y = 0; y < 2; y++) for (var x = 0; x < 2; x++) t.rect(x * 16 + 1, y * 16 + 1, 14, 14, mix("#1FB5AC", "#189089", t.r())).bevel(x * 16 + 1, y * 16 + 1, 14, 14, 1, 24, 24); t.grain(4); },
  water: function (t) { t.fill("#1F9AD6", 0.12).grain(6, 4); for (var i = 0; i < 12; i++) t.rect(Math.floor(t.r() * 26), Math.floor(t.r() * S), 6, 1, "#7FD8FF", 0.25); },
  palm: function (t) { t.fill("#A67B45").grain(6); for (var y = 0; y < S; y += 6) t.shade(0, y, S, 2, -30).shade(0, y + 2, S, 1, 16); },
  palmLeaf: function (t) { t.fill("#3FA83B").grain(10, 2); for (var x = 0; x < S; x += 4) t.shade(x, 0, 1, S, -26).shade(x + 2, 0, 1, S, 18); },
  awningR: function (t) { t.fill("#F6F1E4"); for (var x = 0; x < S; x += 16) t.rect(x, 0, 8, S, "#D8433B"); t.grain(5, 2).shade(0, 28, S, 4, -22); },
  awningB: function (t) { t.fill("#F6F1E4"); for (var x = 0; x < S; x += 16) t.rect(x, 0, 8, S, "#2C74D6"); t.grain(5, 2).shade(0, 28, S, 4, -22); },
  goldBlock: function (t) { t.fill("#F5BE3B").grain(6, 2); t.bevel(0, 0, S, S, 3, 40, 46).shade(7, 7, 6, 3, 46); },
  /* -------------------------------------------------------------- neon */
  asphalt: function (t) { t.fill("#3A4056").grain(7).grain(5, 2).spots(10, "#4C546E", 1, 1).spots(8, "#2B3044", 2, 1); },
  lineX: function (t) { ART.asphalt(t); t.rect(0, 14, S, 4, "#F4F6FF").grain(4); },
  lineZ: function (t) { ART.asphalt(t); t.rect(14, 0, 4, S, "#F4F6FF").grain(4); },
  neonFloor: function (t) { t.fill("#262B40").grain(4, 2); t.frame(0, 0, S, S, 1, "#3FE3FF", 0.75); },
  slab: function (t) { t.fill("#6C7590").grain(6, 2).grain(4); t.bevel(0, 0, S, S, 1, 16, 26); },
  tower: function (t) { t.fill("#2A2F4A").grain(3, 2); for (var y = 3; y < S; y += 10) for (var x = 3; x < S; x += 10) { var on = t.r(); t.rect(x, y, 6, 6, on > 0.62 ? "#FFD98A" : on > 0.45 ? "#7FE7FF" : "#1B2038", on > 0.45 ? 0.85 : 0); } },
  tower2: function (t) { t.fill("#33264F").grain(3, 2); for (var y = 2; y < S; y += 6) t.rect(2, y, 28, 3, t.r() > 0.45 ? "#FF7BD0" : "#241A3C", t.r() > 0.35 ? 0.7 : 0); },
  shop: function (t) { t.fill("#1C2036"); t.rect(3, 3, 26, 20, "#FFC861", 0.8).rect(3, 3, 26, 3, "#FF6AB8", 0.95).rect(15, 6, 2, 17, "#1C2036").rect(6, 12, 6, 11, "#B9782A", 0.5).rect(20, 10, 6, 13, "#7C4B1E", 0.4).rect(0, 26, S, 6, "#39405E"); },
  // the walls round the yard: the same building with most of its lights off
  towerDim: function (t) { t.fill("#262B44").grain(3, 2); for (var y = 3; y < S; y += 10) for (var x = 3; x < S; x += 10) { var on = t.r(); t.rect(x, y, 6, 6, on > 0.93 ? "#C9AE74" : "#1B2038", on > 0.93 ? 0.4 : 0).rect(x, y, 6, 1, "#141829"); } },
  neonPink: function (t) { t.fill("#20112B"); t.rect(0, 12, S, 8, "#FF3FA8", 1).rect(0, 14, S, 4, "#FFD0EB", 1); },
  neonCyan: function (t) { t.fill("#0E1B2B"); t.rect(0, 12, S, 8, "#25D7FF", 1).rect(0, 14, S, 4, "#DAF8FF", 1); },
  neonLime: function (t) { t.fill("#14230F"); t.rect(0, 12, S, 8, "#8CFF3F", 1).rect(0, 14, S, 4, "#EAFFD8", 1); },
  signA: function (t) { t.fill("#150E26").frame(1, 1, 30, 30, 2, "#25D7FF", 1).text("GO", 5, 9, 2, "#FF6AC0", 1); },
  signB: function (t) { t.fill("#150E26").frame(1, 1, 30, 30, 2, "#FFB02B", 1).text("BIT", 7, 6, 1, "#8CFF3F", 1).text("LAB", 7, 18, 1, "#25D7FF", 1); },
  contR: function (t) { t.fill("#D2413A"); for (var x = 0; x < S; x += 8) t.shade(x, 0, 4, S, 14).shade(x + 4, 0, 1, S, -40).shade(x + 5, 0, 3, S, -12); t.shade(0, 0, S, 2, 26).shade(0, 30, S, 2, -34); },
  contB: function (t) { t.fill("#2267C9"); for (var x = 0; x < S; x += 8) t.shade(x, 0, 4, S, 14).shade(x + 4, 0, 1, S, -40).shade(x + 5, 0, 3, S, -12); t.shade(0, 0, S, 2, 26).shade(0, 30, S, 2, -34); },
  contY: function (t) { t.fill("#EFA81E"); for (var x = 0; x < S; x += 8) t.shade(x, 0, 4, S, 14).shade(x + 4, 0, 1, S, -40).shade(x + 5, 0, 3, S, -12); t.shade(0, 0, S, 2, 26).shade(0, 30, S, 2, -34); },
  grate: function (t) { t.fill("#8A93AD").bevel(0, 0, S, S, 2, 20, 30); for (var y = 4; y < 28; y += 6) for (var x = 4; x < 28; x += 6) t.rect(x, y, 4, 4, "#39405A").rect(x, y, 4, 1, "#262C42"); },
  /* ------------------------------------------- robots, blasters, bits */
  plain: function (t) { t.fill("#FFFFFF").grain(3, 2); },
  panel: function (t) { t.fill("#F1F1F1").grain(4, 2); t.bevel(0, 0, S, S, 2, 14, 40); t.rect(6, 6, 20, 1, "#C9C9C9").rect(6, 25, 20, 1, "#C9C9C9"); },
  joint: function (t) { t.fill("#D9D9D9").grain(5, 2); for (var y = 2; y < S; y += 6) t.rect(0, y, S, 2, "#A9A9A9"); },
  boot: function (t) { t.fill("#EDEDED").grain(4, 2); t.rect(0, 22, S, 10, "#5B5B5B").rect(0, 20, S, 2, "#BEBEBE"); },
  face: function (t) { t.fill("#F1F1F1").grain(3, 2).bevel(0, 0, S, S, 2, 14, 40); t.rect(3, 7, 26, 17, "#0D1524").rect(7, 11, 6, 7, "#7DF3FF", 1).rect(19, 11, 6, 7, "#7DF3FF", 1).rect(12, 20, 8, 2, "#7DF3FF", 1); },
  faceCross: function (t) { t.fill("#F1F1F1").grain(3, 2).bevel(0, 0, S, S, 2, 14, 40); t.rect(3, 7, 26, 17, "#1C0A10"); for (var i = 0; i < 6; i++) t.rect(6 + i, 10 + i, 3, 2, "#FF5A4A", 1).rect(23 - i, 10 + i, 3, 2, "#FF5A4A", 1); t.rect(9, 19, 14, 3, "#FF5A4A", 1).rect(12, 19, 2, 3, "#1C0A10").rect(18, 19, 2, 3, "#1C0A10"); },
  faceBoss: function (t) { t.fill("#E6E6E6").bevel(0, 0, S, S, 2, 14, 40); t.rect(2, 6, 28, 20, "#160A22"); t.rect(5, 10, 8, 3, "#FFC23D", 1).rect(7, 13, 6, 4, "#FFC23D", 1).rect(19, 10, 8, 3, "#FFC23D", 1).rect(19, 13, 6, 4, "#FFC23D", 1).rect(7, 20, 18, 4, "#FFC23D", 1); [10, 15, 20].forEach(function (x) { t.rect(x, 20, 2, 4, "#160A22"); }); },
  chestA: function (t) { ART.panel(t); t.rect(4, 3, 24, 26, "#10182A").text("A", 8, 5, 3, "#FFFFFF", 0.9); },
  chestB: function (t) { ART.panel(t); t.rect(4, 3, 24, 26, "#10182A").text("B", 8, 5, 3, "#FFFFFF", 0.9); },
  chestC: function (t) { ART.panel(t); t.rect(4, 3, 24, 26, "#10182A").text("C", 8, 5, 3, "#FFFFFF", 0.9); },
  chestX: function (t) { ART.panel(t); t.rect(7, 7, 18, 14, "#24060A").rect(10, 10, 12, 2, "#FF5A4A", 1).rect(10, 14, 12, 2, "#FF5A4A", 1).rect(10, 18, 7, 1, "#FF5A4A", 1); },
  glow: function (t) { t.fill("#FFFFFF", 1); },
  metalPlain: function (t) { metal(t, "#E2E2E2"); }
};

var LAYERS = Object.keys(ART), LAYER = {};
LAYERS.forEach(function (n, i) { LAYER[n] = i; });

function makeTextures() {
  var out = new Uint8Array(LAYERS.length * S * S * 4);
  LAYERS.forEach(function (n, i) { var t = new Tex(1000 + i * 77); ART[n](t); out.set(t.d, i * S * S * 4); });
  return { size: S, layers: LAYERS.length, data: out };
}
