/* Neon Roll: the slope, the ball and everything on it.

   A glowing ball rolls down an endless slope of neon pink tiles in the dark.
   The slope is a small world projected onto a canvas: x across it, y up and
   z down it, in metres. It is built of rows two metres long and up to seven
   tiles wide, laid a few at a time ahead of the ball: straight runs, blocks
   to dodge or jump, gaps to jump, holes, narrow bridges, bends, walls with
   one way through and sudden drops. It gets faster and harder the further
   the ball rolls, and every so often a question gate stands across it.
   Towers line the slope on both sides, lit with neon signs of Pixel the
   cat, and a far skyline sits on the horizon.

   This file knows nothing about questions. stretch.js starts the world and
   hears back when the ball rolls through a gate, crashes or picks up a gem;
   it decides what happens next and tells the world to roll on, to put the
   ball back on the slope, or to stop.

   window.MskNeonRoll.world(canvas, cfg) starts a run; see the API at the
   end of world(). */
(function () {
  "use strict";

  /* ---------------------------------------------------------- the slope */
  var ROW = 2;               // metres along the slope in a row of tiles
  var TILE = 1.3;            // metres across a tile
  var SIDE = 3;              // columns either side of the middle, so seven at most
  var R = 0.42;              // the ball's radius
  var START = 6;             // where the ball waits at the start
  var CAM_BACK = 4.8;        // how far behind the ball the camera rides
  var NEAR = 0.4;            // nothing closer to the camera than this is drawn
  var AHEAD = 46;            // rows drawn ahead of the camera: 92 metres
  var FOG = 52;              // the slope fades into the dark from here on
  var GRAV = 24, JUMP_V = 7; // a jump lasts 0.58 seconds and rises a metre
  var FALL = 30;             // dropping off the edge is quicker than a jump coming down
  var LAT_MAX = 7.2, LAT_ACC = 44, LAT_DRAG = 26;
  var V0 = 12, VMAX = 23, CALM_V0 = 9, CALM_VMAX = 14, VRAMP = 1800;
  var INTRO = 170;           // metres before the first question gate
  var GATE_SECS = 13, GATE_MIN = 160;   // about this long between gates
  var GATE_STOP = 3;         // the ball stops this far short of a gate while its question is asked
  var GATE_TOP = 3;          // how high a gate's beam is
  var LOW = 0.45, TALL = 2.3, HALF = 0.5;   // block heights, and half a block's width
  var THICK = 0.5;           // how deep a tile is
  var LENIENT = 0.19;        // how far past a tile's edge the ball may lean and stay on
  var COYOTE = 0.09, BUFFER = 0.13, LAND = 0.12;
  var SAFE = 1.6;            // seconds the ball passes through blocks after it is put back
  var MILE = 500;            // a cheer every 500 metres
  var STEP = 1 / 120;        // the longest step the ball moves in, so it never jumps through a block

  var PINK = "#FF2E9A", HOT = "#FF5CB8", SOFT = "#FFA6D8", PALE = "#FFD9EE", DEEP = "#A3105C";
  var FONT = "Poppins, Inter, sans-serif";

  /* Pixel the cat, the site's own mascot, as a neon sign: the outline of
     mskbuild/cat.py in its box a hundred units square, with ears, the band
     of the visor, headphones, eyes, nose and mouth. Built once. */
  var CAT = null;
  try {
    if (window.Path2D) CAT = {
      line: new Path2D("M42 21H58A27 27 0 0 1 85 48V51A27 27 0 0 1 58 78H42A27 27 0 0 1 15 51V48A27 27 0 0 1 42 21Z" +
        "M22 32L24 10Q24.4 7.2 27.2 8.9L41.5 19M78 32L76 10Q75.6 7.2 72.8 8.9L58.5 19" +
        "M16 44H12A6 6 0 0 0 6 50V56A6 6 0 0 0 12 62H16M84 44H88A6 6 0 0 1 94 50V56A6 6 0 0 1 88 62H84" +
        "M16.9 38H83.1M50 67V69.6M50 69.6Q47 72 44.8 69.6M50 69.6Q53 72 55.2 69.6"),
      eyes: new Path2D("M27.1 53A9.4 10.6 0 1 0 45.9 53A9.4 10.6 0 1 0 27.1 53ZM54.1 53A9.4 10.6 0 1 0 72.9 53A9.4 10.6 0 1 0 54.1 53Z"),
      nose: new Path2D("M50 67L46.8 64.2H53.2Z")
    };
  } catch (e) { CAT = null; }

  /* The sign drawn once at a few sizes and kept, since stroking its glow
     afresh every frame would cost more than the rest of a tower. Each
     picture has room around the cat for the glow. */
  var SPRITE_PAD = 1.3, sprites = {};
  function catSprite(px) {
    if (sprites[px] !== undefined) return sprites[px];
    var c = null;
    try {
      if (CAT) {
        c = document.createElement("canvas");
        c.width = c.height = Math.round(px * SPRITE_PAD);
        var g = c.getContext("2d"), k = px / 100;
        g.translate((c.width - px) / 2, (c.height - px) / 2);
        g.scale(k, k);
        g.lineCap = "round"; g.lineJoin = "round";
        g.fillStyle = "rgba(255,46,154,.5)";
        g.fill(CAT.eyes);
        g.strokeStyle = "rgba(255,46,154,.38)";
        g.lineWidth = 9;
        g.stroke(CAT.line); g.stroke(CAT.eyes);
        g.strokeStyle = "#FFE1F1";
        g.lineWidth = 3;
        g.stroke(CAT.line); g.stroke(CAT.eyes);
        g.fillStyle = "#FFE1F1";
        g.fill(CAT.nose);
        g.beginPath(); g.arc(33, 48.5, 2.8, 0, Math.PI * 2); g.arc(60, 48.5, 2.8, 0, Math.PI * 2); g.fill();
      }
    } catch (e) { c = null; }
    sprites[px] = c;
    return c;
  }

  /* ------------------------------------------------------------ helpers */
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
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function smooth(t) { return t * t * (3 - 2 * t); }
  function hex(c) {
    var n = parseInt(c.slice(1), 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }
  function rgba(c, a) { var x = hex(c); return "rgba(" + x[0] + "," + x[1] + "," + x[2] + "," + a + ")"; }

  function world(canvas, cfg) {
    var ctx = canvas.getContext("2d");
    var calm = !!cfg.calm;
    var rnd = rng(cfg.seed || (Date.now() & 0x7fffffff));
    var v0 = calm ? CALM_V0 : V0, vTop = calm ? CALM_VMAX : VMAX;
    var W = 1, H = 1, dpr = 1, F = 300, hy = 100, mx = 0, camUp = 2.6;
    var T = 0, last = 0, raf = 0, dead = false, paused = false, dirty = true;
    // ready, roll, held (a question is up), crash, down (waiting after a crash) and over
    var state = "ready";
    var ball = { x: 0, y: 0, z: START, vx: 0, vy: 0, air: false, fell: false, spin: 0, tilt: 0, squash: 0 };
    var cam = { x: 0, y: camUp, z: START - CAM_BACK };
    var v = 0, ramp = 0, safe = 0, coyote = 0, jumpBuf = 0;
    var left = false, right = false, nudgeT = 0, nudgeD = 0;
    var crashKind = "", crashT = 0, crashV = 0, shake = 0, flash = 0, fade = 0, nextMile = MILE;
    var nGems = 0, nCrash = 0, nJump = 0;
    var parts = [], trail = [], stars = [];
    for (var s0 = 0; s0 < 90; s0++) stars.push({ x: rnd(), y: rnd(), d: 0.2 + rnd() * 0.8, r: rnd() < 0.15 ? 1.6 : 1, ph: rnd() * 6 });
    // a far skyline along the horizon, in fractions of the view, wider than it so it can drift
    var skyline = [];
    for (var sx0 = 0; sx0 < 1.6;) {
      var sw = 0.025 + rnd() * 0.05, sk = { x: sx0, w: sw, h: 0.02 + rnd() * 0.08, cat: rnd() < 0.2, win: [] };
      for (var sq = 0; sq < 6; sq++) sk.win.push([rnd(), rnd()]);
      skyline.push(sk);
      sx0 += sw + rnd() * 0.012;
    }

    function vOf(z) { return v0 + (vTop - v0) * (1 - Math.exp(-Math.max(0, z) / VRAMP)); }

    /* ----------------------------------------------------- laying the slope
       rows[k] is row number base + k. Each row knows where its middle is and
       how high it is at its near and far ends, which tiles it has, and the
       blocks, gems and gate on it. gen is where the next row starts, how the
       slope is drifting sideways and down, and pc: the column the way
       through is on, so every pattern leaves the ball a way past. */
    var rows = [], base = 0;
    var gen = { i: 0, x: 0, y: 0, dx: 0, dxTo: 0, dy: 0, pc: 0, last: "" };
    var gates = [], gateZ = INTRO + START, gateN = 0;
    function rowAt(i) { var k = i - base; return k >= 0 && k < rows.length ? rows[k] : null; }
    function span(lo, hi) { var t = []; for (var c = -SIDE; c <= SIDE; c++) t.push(c >= lo && c <= hi); return t; }
    function add(t) {
      gen.dx += (gen.dxTo - gen.dx) * 0.14;
      var r = { i: gen.i, x0: gen.x, x1: gen.x + gen.dx, y0: gen.y, y1: gen.y + gen.dy, t: t, obs: [], gems: [], gate: null, lit: 0 };
      gen.x = r.x1; gen.y = r.y1; gen.i += 1;
      rows.push(r);
      return r;
    }
    function flat(n, lo, hi) {
      for (var k = 0; k < n; k++) add(span(lo === undefined ? -2 : lo, hi === undefined ? 2 : hi));
    }
    function vAt(i) { return vOf(i * ROW); }
    // rows the ball rolls in so many seconds, here
    function rowsFor(secs) { return Math.max(3, Math.ceil(vAt(gen.i) * secs / ROW)); }
    function shift(n) { return clamp(gen.pc + n, -2, 2); }
    function shuffled(a) {
      a = a.slice();
      for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
      return a;
    }
    function gem(r, c, h, dz) { r.gems.push({ c: c, h: h, dz: dz === undefined ? ROW / 2 : dz, ph: rnd() * 6, got: false }); }
    /* Gems along a jump's arc, from where the ball should leave the ground. */
    function arc(z0, speed, c) {
      [0.12, 0.24, 0.36, 0.48].forEach(function (t) {
        var z = z0 + speed * t, r = rowAt(Math.floor(z / ROW));
        if (r) gem(r, c, R + JUMP_V * t - GRAV * t * t / 2, z - r.i * ROW);
      });
    }

    var PATTERNS = {
      /* Rows of blocks, with a way through that moves a column at a time. */
      blocks: function (lvl) {
        var n = 3 + Math.floor(rnd() * 3) + Math.min(2, lvl);
        for (var k = 0; k < n; k++) {
          var gap = rowsFor(lvl >= 3 ? 0.62 : 0.78), to = shift(Math.floor(rnd() * 3) - 1);
          for (var j = 0; j < gap - 1; j++) {
            var fr = add(span(-2, 2));
            if (j >= gap - 3) gem(fr, to, 0.55);
          }
          gen.pc = to;
          var r = add(span(-2, 2));
          var nb = 1 + Math.floor(rnd() * (lvl >= 1 ? 3 : 2));
          shuffled([-2, -1, 0, 1, 2].filter(function (c) { return c !== to; })).slice(0, nb).forEach(function (c) {
            r.obs.push({ c: c, h: lvl >= 1 && rnd() < 0.5 ? TALL : LOW });
          });
          if (lvl >= 2 && rnd() < 0.3) r.obs.push({ c: to, h: LOW });
        }
        flat(2);
      },
      /* Gaps right across the slope, to jump. */
      gaps: function (lvl) {
        var n = 2 + Math.floor(rnd() * 2) + (lvl >= 2 ? 1 : 0);
        for (var k = 0; k < n; k++) {
          flat(rowsFor(0.62));
          var speed = vAt(gen.i), g = speed < 15 ? 1 : 2, edge = gen.i * ROW;
          for (var j = 0; j < g; j++) add(span(9, 9));
          flat(Math.max(3, rowsFor(0.4)));
          arc(edge - 1.1, speed, gen.pc);
        }
      },
      /* Rows with tiles missing, and a way through. At speed a hole is two
         rows long, so it cannot be rolled straight over. */
      holes: function (lvl) {
        var n = 3 + Math.floor(rnd() * 3);
        for (var k = 0; k < n; k++) {
          flat(rowsFor(0.7) - 1);
          gen.pc = shift(Math.floor(rnd() * 3) - 1);
          var t = span(-2, 2), pc = gen.pc;
          shuffled([-2, -1, 0, 1, 2].filter(function (c) { return c !== pc; }))
            .slice(0, 2 + Math.floor(rnd() * (lvl >= 2 ? 3 : 2))).forEach(function (c) { t[c + SIDE] = false; });
          gem(add(t), pc, 0.55);
          if (vAt(gen.i) >= 15) add(t.slice());
        }
        flat(2);
      },
      /* The slope narrows to a bridge that bends one way, then the other. */
      narrow: function (lvl) {
        var w = lvl >= 3 ? 0 : 1;
        flat(2, -2, 2); flat(2, -1, 1);
        if (!w) flat(2, -1, 1);
        // a bridge one tile wide bends more gently than one three tiles wide
        var n = 9 + Math.floor(rnd() * 7) + lvl * 2, dir = rnd() < 0.5 ? -1 : 1,
          bend = w ? 0.12 + rnd() * 0.1 + lvl * 0.03 : 0.08 + rnd() * 0.06;
        gen.pc = 0;
        for (var k = 0; k < n; k++) {
          if (k === 2) gen.dxTo = dir * bend;
          if (k === Math.floor(n / 2)) gen.dxTo = -dir * bend;
          if (k === n - 3) gen.dxTo = 0;
          var r = add(span(-w, w));
          if (k % 2) gem(r, 0, 0.55);
        }
        gen.dxTo = 0;
        flat(2, -1, 1); flat(2);
      },
      /* Walls of tall blocks right across, each with one way through. */
      walls: function (lvl) {
        var n = 2 + Math.floor(rnd() * 2);
        for (var k = 0; k < n; k++) {
          var to = shift(rnd() < 0.5 ? -1 - Math.floor(rnd() * 2) : 1 + Math.floor(rnd() * 2));
          if (to === gen.pc) to = gen.pc > 0 ? gen.pc - 1 : gen.pc + 1;
          var gap = rowsFor(0.85);
          for (var j = 0; j < gap; j++) { var fr = add(span(-2, 2)); if (j >= gap - 2) gem(fr, to, 0.55); }
          gen.pc = to;
          var r = add(span(-2, 2));
          for (var c = -2; c <= 2; c++) if (c !== to) r.obs.push({ c: c, h: TALL });
          if (lvl >= 3 && rnd() < 0.35) {
            flat(1);
            add(span(-2, 2)).obs.push({ c: to, h: LOW });
          }
        }
        flat(2);
      },
      /* Two lanes with a hole between them. Further down, a wall in one lane
         means a hop across the middle to the other, and the gems move over
         to that lane ahead of the wall. */
      split: function (lvl) {
        flat(2);
        var n = 10 + Math.floor(rnd() * 6), side = gen.pc < 0 ? -1 : 1, hop = lvl >= 2, at = 5;
        for (var k = 0; k < n; k++) {
          var t = span(-2, 2);
          t[SIDE] = false;
          var r = add(t), wall = hop && at < n - 3;
          if (wall && k === at) {
            r.obs.push({ c: side, h: TALL });
            r.obs.push({ c: 2 * side, h: TALL });
            side = -side;
            at += rowsFor(0.95);
          } else if (wall && k >= at - 3) gem(r, -1.5 * side, 0.55);
          else if (k % 3 === 1) gem(r, 1.5 * side, 0.55);
        }
        gen.pc = side;
        flat(2);
      },
      /* The slope falls away. */
      drop: function (lvl) {
        flat(2);
        var depth = 2.2 + rnd() * (1.6 + lvl * 0.4), n = 6, was = 0;
        for (var k = 1; k <= n; k++) {
          var y = depth * smooth(k / n);
          gen.dy = was - y;
          was = y;
          var r = add(span(-2, 2));
          if (!(k % 2)) gem(r, gen.pc, 0.55);
        }
        gen.dy = 0;
        flat(3);
      },
      /* An S bend across the whole width, with gems to follow. */
      bend: function (lvl) {
        var n = 12 + Math.floor(rnd() * 8), dir = rnd() < 0.5 ? -1 : 1, amt = 0.16 + rnd() * 0.12 + lvl * 0.02;
        for (var k = 0; k < n; k++) {
          if (k === 1) gen.dxTo = dir * amt;
          if (k === Math.floor(n / 2)) gen.dxTo = -dir * amt;
          if (k === n - 3) gen.dxTo = 0;
          var r = add(span(-2, 2));
          if (lvl >= 1 && k % 6 === 4) {
            var pc = gen.pc;
            shuffled([-2, -1, 0, 1, 2].filter(function (c) { return Math.abs(c - pc) > 1; })).slice(0, 1 + Math.floor(rnd() * 2))
              .forEach(function (c) { r.obs.push({ c: c, h: rnd() < 0.5 ? TALL : LOW }); });
          } else if (!(k % 2)) gem(r, gen.pc, 0.55);
        }
        gen.dxTo = 0;
      }
    };
    // pattern, the level it starts at, and how often it comes
    var KINDS = [["blocks", 0, 3], ["gaps", 0, 2], ["bend", 0, 2], ["holes", 0, 2], ["narrow", 0, 1],
                 ["drop", 1, 1], ["split", 1, 1], ["walls", 2, 2]];
    function level() { return Math.min(calm ? 2 : 4, Math.floor(gen.i * ROW / 450)); }
    /* A question gate: a clear run in, the gate, and a clear run out. */
    function gate() {
      flat(6);
      gen.pc = 0;
      var r = add(span(-2, 2));
      r.gate = { n: gateN, z: r.i * ROW + ROW / 2, done: false, glow: 0 };
      gates.push(r.gate);
      gateN += 1;
      flat(8);
      gateZ = r.gate.z + Math.max(GATE_MIN, vOf(r.gate.z) * GATE_SECS);
    }
    function more() {
      if (gen.i * ROW >= gateZ - 14) { gate(); return; }
      var lvl = level(), list = KINDS.filter(function (k) { return k[1] <= lvl && k[0] !== gen.last; });
      var sum = 0;
      list.forEach(function (k) { sum += k[2]; });
      var pick = rnd() * sum, kind = list[0][0];
      for (var j = 0; j < list.length; j++) { pick -= list[j][2]; if (pick <= 0) { kind = list[j][0]; break; } }
      gen.last = kind;
      PATTERNS[kind](lvl);
      flat(lvl >= 3 ? 1 : 2);
    }
    function fill() { var want = Math.floor(ball.z / ROW) + AHEAD + 24; while (gen.i < want) more(); city(); }
    function trim() {
      var keep = Math.floor(cam.z / ROW) - 2;
      while (rows.length > 1 && rows[0].i < keep) { rows.shift(); base += 1; }
      while (towers.length && towers[0].z1 < cam.z - 1) towers.shift();
    }
    /* ----------------------------------------------- the city beside it
       Towers rise out of the dark on both sides of the slope, with lit
       windows, neon edges and neon signs of Pixel the cat, on the front of a
       tower or in a frame standing on its roof. A tower stays where it was
       built, beside the slope as the slope was there. */
    var towers = [], nextTower = [START + 14, START + 22];
    function city() {
      var upto = gen.i * ROW - 6;
      for (var sd = 0; sd < 2; sd++) {
        while (nextTower[sd] < upto) {
          var z0 = nextTower[sd], depth = 4 + rnd() * 5, w = 3.6 + rnd() * 4, a = at(z0), side = sd ? 1 : -1;
          var t = { side: side, z0: z0, z1: z0 + depth, xin: a.x + side * (7 + rnd() * 4), w: w,
                    top: a.y + 1.5 + rnd() * 15, low: a.y - 7, base: a.y - 34, ph: rnd() * 30,
                    sign: rnd() < 0.6 ? (rnd() < 0.5 ? 1 : 2) : 0, warm: rnd() < 0.55, lit: [] };
          t.cols = Math.max(3, Math.floor(w / 0.9));
          t.floors = Math.max(2, Math.floor((t.top - t.low) / 1.4));
          for (var q = 0; q < t.cols * t.floors; q++) t.lit.push(rnd() < 0.32);
          towers.push(t);
          nextTower[sd] = t.z1 + 2 + rnd() * 8;
        }
      }
    }

    flat(14);
    rows[Math.floor(START / ROW)].start = true;
    fill();

    /* ------------------------------------------------------- the ground */
    function at(z) {
      var i = Math.floor(z / ROW), r = rowAt(i);
      if (!r) return { r: null, x: gen.x, y: gen.y };
      var f = z / ROW - i;
      return { r: r, x: r.x0 + (r.x1 - r.x0) * f, y: r.y0 + (r.y1 - r.y0) * f };
    }
    function blockAt(r, o) {
      return { x: (r.x0 + r.x1) / 2 + o.c * TILE, z: r.i * ROW + ROW / 2, y: (r.y0 + r.y1) / 2 };
    }
    /* What is under the ball: a tile, the top of a low block, or nothing. */
    function ground(x, z, y) {
      var a = at(z), r = a.r;
      if (!r) return { solid: false, y: a.y };
      for (var k = -1; k <= 1; k++) {
        var rr = rowAt(r.i + k);
        if (!rr) continue;
        for (var j = 0; j < rr.obs.length; j++) {
          var o = rr.obs[j];
          if (o.gone || o.h > LOW + 0.01) continue;
          var b = blockAt(rr, o);
          if (Math.abs(x - b.x) < HALF + 0.08 && Math.abs(z - b.z) < HALF + 0.08 && y >= b.y + o.h - 0.15) return { solid: true, y: b.y + o.h };
        }
      }
      var u = (x - a.x) / TILE, c = Math.round(u);
      for (var cc = c - 1; cc <= c + 1; cc++) {
        if (cc >= -SIDE && cc <= SIDE && r.t[cc + SIDE] && Math.abs(u - cc) * TILE <= TILE / 2 + LENIENT) return { solid: true, y: a.y };
      }
      return { solid: false, y: a.y };
    }

    /* ---------------------------------------------------------- layout */
    function layout() {
      var b = canvas.getBoundingClientRect();
      W = Math.max(1, b.width); H = Math.max(1, b.height);
      dpr = Math.min(2, window.devicePixelRatio || 1);
      if (W * H * dpr * dpr > 2.2e6) dpr = Math.max(1, Math.sqrt(2.2e6 / (W * H)));
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      hy = H * (W < H ? 0.34 : 0.3);
      F = Math.min(0.95 * H, 0.62 * W);
      camUp = (H * 0.82 - hy) * CAM_BACK / F;
      mx = W / 2;
      placeCam(0, true);
      dirty = true;
      draw();
    }
    var ro = null;
    if (window.ResizeObserver) { ro = new ResizeObserver(function () { layout(); }); ro.observe(canvas); }
    else window.addEventListener("resize", layout);

    function placeCam(dt, snap) {
      if (state === "crash" && crashKind === "fall") return;
      var k = snap ? 1 : 1 - Math.exp(-dt * 6), ky = snap ? 1 : 1 - Math.exp(-dt * 5);
      cam.x += (ball.x - cam.x) * k;
      cam.y += (at(ball.z).y + camUp - cam.y) * ky;
      cam.z = ball.z - CAM_BACK;
    }

    /* ------------------------------------------------------------ rolling */
    function release() { left = false; right = false; nudgeT = 0; jumpBuf = 0; }
    function sound(name) { if (cfg.sound) cfg.sound(name); }
    function roll(dt) {
      ramp = Math.min(1, ramp + dt / 1.4);
      v = vOf(ball.z) * (0.45 + 0.55 * smooth(ramp));
      ball.z += v * dt;
      ball.spin += v * dt / R;
      if (safe > 0) safe -= dt;
      // steering, a little weaker in the air
      var want = (right ? 1 : 0) - (left ? 1 : 0);
      if (nudgeT > 0) { nudgeT -= dt; want = nudgeD; }
      var grip = ball.air ? 0.7 : 1;
      if (want) {
        ball.vx = clamp(ball.vx + want * LAT_ACC * grip * (want * ball.vx < 0 ? 1.6 : 1) * dt, -LAT_MAX, LAT_MAX);
      } else {
        var d = LAT_DRAG * grip * dt;
        ball.vx = Math.abs(ball.vx) <= d ? 0 : ball.vx - (ball.vx > 0 ? d : -d);
      }
      ball.x += ball.vx * dt;
      ball.tilt += (ball.vx / LAT_MAX * 0.5 - ball.tilt) * Math.min(1, dt * 8);
      if (ball.squash) ball.squash *= Math.max(0, 1 - dt * 9);
      // up and down
      if (jumpBuf > 0) jumpBuf -= dt;
      if (coyote > 0) coyote -= dt;
      if (jumpBuf > 0 && (!ball.air || coyote > 0)) {
        ball.air = true; ball.fell = false; ball.vy = JUMP_V; jumpBuf = 0; coyote = 0; nJump += 1;
        if (!calm) ball.squash = -0.16;
        sound("jump");
      }
      var g;
      if (ball.air) {
        ball.vy -= (ball.fell ? FALL : GRAV) * dt;
        ball.y += ball.vy * dt;
        g = ground(ball.x, ball.z, ball.y + 0.3);
        if (g.solid && ball.vy <= 0 && ball.y <= g.y && g.y - ball.y <= LAND + Math.max(0, -ball.vy) * dt) {
          ball.y = g.y; ball.vy = 0; ball.air = false; ball.fell = false;
          if (!calm) ball.squash = 0.2;
        }
      } else {
        g = ground(ball.x, ball.z, ball.y);
        if (g.solid && ball.y - g.y < 0.25) { ball.y = g.y; coyote = COYOTE; }
        else { ball.air = true; ball.vy = 0; ball.fell = !g.solid; }
      }
      if (ball.y < at(ball.z).y - 1.4) { crash("fall"); return; }
      // blocks
      var bi = Math.floor(ball.z / ROW);
      for (var k = -1; k <= 1; k++) {
        var r = rowAt(bi + k);
        if (!r) continue;
        for (var j = 0; j < r.obs.length; j++) {
          var o = r.obs[j];
          if (o.gone) continue;
          var b = blockAt(r, o);
          if (Math.abs(ball.x - b.x) < HALF + R * 0.72 && Math.abs(ball.z - b.z) < HALF + R * 0.72 && ball.y < b.y + o.h - 0.1 && ball.y + 2 * R > b.y) {
            if (safe > 0) continue;
            crash("block");
            return;
          }
        }
        // gems
        for (var q = 0; q < r.gems.length; q++) {
          var gm = r.gems[q];
          if (gm.got) continue;
          var gz = r.i * ROW + gm.dz, ga = at(gz), gx = ga.x + gm.c * TILE, gy = ga.y + gm.h;
          var dx = ball.x - gx, dy = ball.y + R - gy, dz = ball.z - gz;
          if (dx * dx + dy * dy + dz * dz < 0.6) {
            gm.got = true;
            nGems += 1;
            var p = project(gx, gy, gz);
            if (p) burst(p[0], p[1], calm ? 4 : 10, "spark", Math.max(2, 0.08 * p[2]));
            if (cfg.onGem) cfg.onGem();
          }
        }
      }
      // the next question gate
      for (var n = 0; n < gates.length; n++) {
        var gt = gates[n];
        if (gt.done) continue;
        if (ball.z >= gt.z - GATE_STOP) {
          gt.done = true; gt.glow = 1;
          state = "held";
          release();
          sound("whoosh");
          if (cfg.onGate) cfg.onGate(gt.n);
        }
        break;
      }
      if (ball.z - START >= nextMile) {
        if (cfg.onMile) cfg.onMile(nextMile);
        nextMile += MILE;
      }
      if (!calm && state === "roll" && !ball.air && T % 0.03 < dt) trail.push({ x: ball.x, y: ball.y + 0.06, z: ball.z, life: 0.3 });
    }
    function crash(kind) {
      if (state !== "roll") return;
      state = "crash"; crashKind = kind; crashT = 0; crashV = kind === "fall" ? v : 0;
      nCrash += 1;
      release();
      if (kind === "block") {
        ball.z -= 0.25;
        var p = project(ball.x, ball.y + R, ball.z);
        if (p) burst(p[0], p[1], calm ? 8 : 26, "shard", Math.max(2.5, 0.12 * p[2]));
        if (!calm) { shake = 0.35; flash = 1; }
        sound("hit");
      } else sound("whoosh");
    }
    function crashing(dt) {
      crashT += dt;
      if (crashKind === "fall") {
        crashV *= Math.max(0, 1 - dt * 1.5);
        ball.z += crashV * dt;
        ball.vy -= FALL * dt;
        ball.y += ball.vy * dt;
        ball.spin += crashV * dt / R;
      }
      if (crashT >= (crashKind === "fall" ? 0.8 : 0.6)) {
        state = "down";
        if (cfg.onCrash) cfg.onCrash(crashKind);
      }
    }
    /* After a crash: mend the slope just ahead and put the ball back on it. */
    function revive() {
      if (state !== "down" && state !== "crash") return false;
      var i0 = Math.floor(ball.z / ROW) + 1;
      if (crashKind === "fall") i0 = Math.max(i0 - 1, Math.floor((ball.z - 1) / ROW));
      fill();
      for (var i = i0 - 1; i <= i0 + 9; i++) {
        var r = rowAt(i);
        if (!r) continue;
        for (var c = -2; c <= 2; c++) r.t[c + SIDE] = true;
        r.obs.forEach(function (o) { o.gone = true; });
        r.lit = 1;
      }
      ball.z = i0 * ROW + 0.4;
      var a = at(ball.z);
      ball.x = a.x; ball.y = a.y; ball.vx = 0; ball.vy = 0; ball.air = false; ball.fell = false; ball.squash = 0;
      safe = SAFE; ramp = 0; state = "roll"; crashKind = "";
      placeCam(0, true);
      dirty = true;
      return true;
    }

    /* -------------------------------------------------------- particles */
    function burst(x, y, n, kind, size) {
      for (var i = 0; i < n; i++) {
        var a = rnd() * Math.PI * 2, sp = (kind === "shard" ? 120 : 70) + rnd() * 160;
        parts.push({ x: x, y: y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp - 60, g: kind === "shard" ? 420 : 160,
                     life: 0.5 + rnd() * 0.35, max: 0.85, r: size * (0.6 + rnd() * 0.8), kind: kind, a: rnd() * 6, va: (rnd() - 0.5) * 12 });
      }
    }

    /* ------------------------------------------------------------ update */
    function update(dt) {
      T += dt;
      if (state === "roll") roll(dt);
      else if (state === "crash") crashing(dt);
      else if (state === "over") fade = Math.min(1, fade + dt / 1.2);
      if (shake > 0) shake = Math.max(0, shake - dt);
      if (flash > 0) flash = Math.max(0, flash - dt * 4);
      gates.forEach(function (g) { if (g.glow > 0) g.glow = Math.max(0, g.glow - dt * 1.5); });
      rows.forEach(function (r) { if (r.lit > 0) r.lit = Math.max(0, r.lit - dt * 0.8); });
      for (var i = parts.length - 1; i >= 0; i--) {
        var p = parts[i];
        p.life -= dt;
        if (p.life <= 0) { parts.splice(i, 1); continue; }
        p.vy += p.g * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.a += p.va * dt;
      }
      for (var j = trail.length - 1; j >= 0; j--) { trail[j].life -= dt; if (trail[j].life <= 0) trail.splice(j, 1); }
      placeCam(dt, false);
      fill();
      trim();
    }

    /* -------------------------------------------------------- projection */
    function project(x, y, z) {
      var d = z - cam.z;
      if (d < NEAR) return null;
      var s = F / d;
      return [mx + (x - cam.x) * s, hy + (cam.y - y) * s, s];
    }
    function fog(d) { return d < FOG ? 1 : clamp(1 - (d - FOG) / (AHEAD * ROW - FOG - 6), 0, 1); }

    /* ------------------------------------------------------------- draw */
    function draw() {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.globalAlpha = 1;
      var sx = 0, sy = 0;
      if (shake > 0 && !calm) { sx = (rnd() - 0.5) * 14 * shake; sy = (rnd() - 0.5) * 10 * shake; }
      sky();
      ctx.save();
      ctx.translate(sx, sy);
      var bi = Math.floor(ball.z / ROW), drawn = false;
      // each tower is drawn with the row its nearest part stands on, so the
      // slope further away goes behind it and the slope nearer comes in front
      var byRow = {}, close = [];
      for (var q = 0; q < towers.length; q++) {
        var t = towers[q];
        if (t.z1 - cam.z <= NEAR || t.z0 - cam.z > AHEAD * ROW) continue;
        var ti = Math.floor(Math.max(t.z0, cam.z + NEAR + 0.01) / ROW);
        if (rowAt(ti)) (byRow[ti] || (byRow[ti] = [])).push(t); else close.push(t);
      }
      for (var k = rows.length - 1; k >= 0; k--) {
        var r = rows[k];
        if (r.i * ROW - cam.z > AHEAD * ROW) continue;
        if (byRow[r.i]) byRow[r.i].forEach(tower);
        if ((r.i + 1) * ROW - cam.z <= NEAR) continue;
        tiles(r);
        things(r, r.i === bi);
        if (r.i === bi) drawn = true;
      }
      close.forEach(tower);
      if (!drawn) drawBall();
      ctx.restore();
      particles();
      if (!calm && state === "roll" && v > 15.5) speedLines();
      if (cfg.hud !== false) hud();
      if (flash > 0) { ctx.globalAlpha = flash * 0.3; ctx.fillStyle = "#FFE4F3"; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1; }
      if (fade > 0) { ctx.globalAlpha = fade * 0.55; ctx.fillStyle = "#000"; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1; }
      dirty = false;
    }

    function sky() {
      ctx.fillStyle = "#000";
      ctx.fillRect(0, 0, W, H);
      var g = ctx.createLinearGradient(0, hy - H * 0.3, 0, hy + H * 0.12);
      g.addColorStop(0, "rgba(255,46,154,0)");
      g.addColorStop(0.72, "rgba(255,46,154,.16)");
      g.addColorStop(1, "rgba(255,46,154,0)");
      ctx.fillStyle = g;
      ctx.fillRect(0, hy - H * 0.3, W, H * 0.42);
      // a ring low in the sky, with lines across its lower half
      var rr = Math.min(W, H) * 0.2, cy = hy - rr * 0.18;
      ctx.save();
      ctx.beginPath(); ctx.rect(0, 0, W, hy + 2); ctx.clip();
      ctx.strokeStyle = "rgba(255,46,154,.32)"; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(mx, cy, rr, 0, Math.PI * 2); ctx.stroke();
      ctx.strokeStyle = "rgba(255,46,154,.16)"; ctx.lineWidth = 1.5;
      for (var k = 1; k <= 4; k++) {
        var yy = cy + rr * k / 5, hw = Math.sqrt(Math.max(0, rr * rr - (yy - cy) * (yy - cy)));
        ctx.beginPath(); ctx.moveTo(mx - hw, yy); ctx.lineTo(mx + hw, yy); ctx.stroke();
      }
      ctx.restore();
      // stars, drifting a little as the camera moves across
      for (var i = 0; i < stars.length; i++) {
        var st = stars[i], x = ((st.x * W * 1.4 - cam.x * 6 * st.d) % W + W) % W, y = st.y * (hy - 6);
        ctx.globalAlpha = 0.25 + 0.55 * st.d * (0.65 + 0.35 * Math.sin(T * 1.7 + st.ph));
        ctx.fillStyle = i % 5 ? "#fff" : SOFT;
        ctx.fillRect(x, y, st.r, st.r);
      }
      ctx.globalAlpha = 1;
      // the far skyline, drifting a little as the camera moves across
      var span = W * 1.6, drift = ((-cam.x * 4) % span + span) % span;
      for (var j = 0; j < skyline.length; j++) {
        var sk = skyline[j], bx = (sk.x * W + drift) % span - W * 0.3, bw = sk.w * W, bh = sk.h * H;
        if (bx > W || bx + bw < 0) continue;
        ctx.globalAlpha = 0.9;
        ctx.fillStyle = "#0C0209";
        ctx.fillRect(bx, hy - bh, bw, bh + 3);
        ctx.fillStyle = "rgba(255,46,154,.55)";
        ctx.fillRect(bx, hy - bh, bw, 1.2);
        ctx.fillStyle = "rgba(255,166,216,.5)";
        for (var wi = 0; wi < sk.win.length; wi++) ctx.fillRect(bx + 2 + sk.win[wi][0] * (bw - 5), hy - bh + 4 + sk.win[wi][1] * (bh - 6), 1.6, 1.6);
        if (sk.cat && bw > 14) neonCat(bx + bw / 2, hy - bh - bw * 0.42, bw * 0.7, 0.75, 1);
      }
      ctx.globalAlpha = 1;
    }

    /* A tower: the side that faces the slope, then its front, with lit
       windows, neon edges and perhaps Pixel in neon. */
    function tower(t) {
      var zn = Math.max(t.z0, cam.z + NEAR), dn = zn - cam.z, df = t.z1 - cam.z;
      if (df <= NEAR) return;
      var a = fog(dn);
      if (a <= 0.02) return;
      var sN = F / dn, sF = F / df, xo = t.xin + t.side * t.w, keep = ctx.globalAlpha;
      var X = function (x, s) { return mx + (x - cam.x) * s; }, Y = function (y, s) { return hy + (cam.y - y) * s; };
      var lw = clamp(sN * 0.025, 0.6, 2.2);
      ctx.globalAlpha = keep * a;
      ctx.lineJoin = "round";
      if (t.side > 0 ? cam.x < t.xin : cam.x > t.xin) {
        ctx.fillStyle = "#0A0207";
        ctx.beginPath();
        quadPath(X(t.xin, sN), Y(t.top, sN), X(t.xin, sF), Y(t.top, sF), X(t.xin, sF), Y(t.base, sF), X(t.xin, sN), Y(t.base, sN));
        ctx.fill();
        ctx.strokeStyle = "rgba(255,46,154,.26)";
        ctx.lineWidth = Math.max(0.6, lw * 0.6);
        ctx.beginPath();
        for (var y = t.top - 2.2; y > t.low; y -= 3) { ctx.moveTo(X(t.xin, sN), Y(y, sN)); ctx.lineTo(X(t.xin, sF), Y(y, sF)); }
        ctx.stroke();
        ctx.strokeStyle = HOT;
        ctx.lineWidth = lw;
        ctx.beginPath(); ctx.moveTo(X(t.xin, sN), Y(t.top, sN)); ctx.lineTo(X(t.xin, sF), Y(t.top, sF)); ctx.stroke();
      }
      if (t.z0 - cam.z >= NEAR) {
        var x1 = X(t.xin, sN), x2 = X(xo, sN), L = Math.min(x1, x2), Rt = Math.max(x1, x2), yt = Y(t.top, sN), yb = Y(t.base, sN);
        if (Rt > 0 && L < W) {
          ctx.fillStyle = "#110309";
          ctx.fillRect(L, yt, Rt - L, yb - yt);
          // lit windows, leaving room for a sign on the front
          var cw = (Rt - L) / t.cols, rh = (t.top - t.low) / t.floors * sN, skip = t.sign === 1 ? Math.ceil((Math.min(t.w * 0.74, 4.6) + 0.8) / 1.4) : 0;
          if (cw > 3 && rh > 3) {
            ctx.fillStyle = t.warm ? "rgba(255,46,154,.8)" : "rgba(255,143,203,.72)";
            for (var j = skip; j < t.floors; j++) {
              for (var i = 0; i < t.cols; i++) {
                if (t.lit[j * t.cols + i]) ctx.fillRect(L + i * cw + cw * 0.3, yt + j * rh + rh * 0.32, cw * 0.4, rh * 0.34);
              }
            }
          }
          // neon on the roof line and down the corner nearest the slope
          ctx.strokeStyle = HOT;
          ctx.lineWidth = lw;
          ctx.beginPath(); ctx.moveTo(x2, yt); ctx.lineTo(x1, yt); ctx.lineTo(x1, Y(t.low, sN)); ctx.stroke();
          var on = calm || (T + t.ph) % 9 > 0.16 ? 1 : 0.3, mid = X(t.xin + t.side * t.w / 2, sN);
          if (t.sign === 1) {
            var m = Math.min(t.w * 0.74, 4.6);
            neonCat(mid, Y(t.top - m / 2 - 0.5, sN), m * sN, 1, on);
          } else if (t.sign === 2) {
            // a frame standing on the roof, on two legs
            var fw = Math.min(t.w * 0.9, 5.4), fy = t.top + 0.7, fl = X(t.xin + t.side * (t.w - fw) / 2, sN), fr = X(t.xin + t.side * (t.w + fw) / 2, sN);
            var fL = Math.min(fl, fr), fR = Math.max(fl, fr), ft = Y(fy + fw * 0.86, sN), fb = Y(fy, sN);
            ctx.strokeStyle = "rgba(255,166,216,.7)";
            ctx.beginPath(); ctx.moveTo(fL + (fR - fL) * 0.25, fb); ctx.lineTo(fL + (fR - fL) * 0.25, yt); ctx.moveTo(fL + (fR - fL) * 0.75, fb); ctx.lineTo(fL + (fR - fL) * 0.75, yt); ctx.stroke();
            ctx.fillStyle = "rgba(10,2,8,.88)";
            ctx.fillRect(fL, ft, fR - fL, fb - ft);
            ctx.strokeStyle = rgba(PINK, 0.4 * on); ctx.lineWidth = lw * 3;
            ctx.strokeRect(fL, ft, fR - fL, fb - ft);
            ctx.strokeStyle = on > 0.5 ? PALE : PINK; ctx.lineWidth = lw;
            ctx.strokeRect(fL, ft, fR - fL, fb - ft);
            neonCat(mid, (ft + fb) / 2, (fb - ft) * 0.82, 1, on);
          }
        }
      }
      ctx.globalAlpha = keep;
    }

    /* Pixel in neon, centred on x and y and size pixels across, from a
       picture drawn once (catSprite). on dims a sign as it flickers. */
    function neonCat(x, y, size, alpha, on) {
      if (size < 7) return;
      var sp = catSprite(size <= 48 ? 64 : size <= 120 ? 128 : 256);
      if (!sp) return;
      var keep = ctx.globalAlpha, box = size * SPRITE_PAD;
      ctx.globalAlpha = keep * alpha * (on > 0.5 ? 1 : 0.4);
      ctx.drawImage(sp, x - box / 2, y - box / 2, box, box);
      ctx.globalAlpha = keep;
    }

    /* One row of tiles: the sides and fronts that show, the tops, then their neon edges. */
    function tiles(r) {
      var z0 = r.i * ROW, z1 = z0 + ROW, d0 = z0 - cam.z, d1 = z1 - cam.z, f0 = 0;
      if (d0 < NEAR) { f0 = (NEAR - d0) / ROW; d0 = NEAR; }
      var a = fog(d0);
      if (a <= 0.02) return;
      var xa = r.x0 + (r.x1 - r.x0) * f0, ya = r.y0 + (r.y1 - r.y0) * f0;
      var s0 = F / d0, s1 = F / d1;
      var y0 = hy + (cam.y - ya) * s0, y1 = hy + (cam.y - r.y1) * s1;
      if (y0 < -4 && y1 < -4) return;
      if (y1 > H + 4) return;
      var b0 = hy + (cam.y - ya + THICK) * s0, b1 = hy + (cam.y - r.y1 + THICK) * s1;
      var prev = rowAt(r.i - 1), c, L, Rt;
      var XN = function (b) { return mx + (xa + b * TILE - cam.x) * s0; };
      var XF = function (b) { return mx + (r.x1 + b * TILE - cam.x) * s1; };
      ctx.globalAlpha = a;
      // the sides and fronts of the tiles, where the slope has an edge
      ctx.fillStyle = "#2A0518";
      ctx.beginPath();
      for (c = -SIDE; c <= SIDE; c++) {
        if (!r.t[c + SIDE]) continue;
        L = c - 0.5; Rt = c + 0.5;
        if (!f0 && !(prev && prev.t[c + SIDE])) quadPath(XN(L), y0, XN(Rt), y0, XN(Rt), b0, XN(L), b0);
        if ((c === -SIDE || !r.t[c - 1 + SIDE]) && cam.x < xa + L * TILE) quadPath(XN(L), y0, XF(L), y1, XF(L), b1, XN(L), b0);
        if ((c === SIDE || !r.t[c + 1 + SIDE]) && cam.x > xa + Rt * TILE) quadPath(XN(Rt), y0, XF(Rt), y1, XF(Rt), b1, XN(Rt), b0);
      }
      ctx.fill();
      // the tops, in a faint check
      for (var odd = 0; odd < 2; odd++) {
        ctx.fillStyle = odd ? "#0D0309" : "#160511";
        ctx.beginPath();
        for (c = -SIDE; c <= SIDE; c++) {
          if (!r.t[c + SIDE] || ((r.i + c) & 1) !== odd) continue;
          quadPath(XN(c - 0.5), y0, XN(c + 0.5), y0, XF(c + 0.5), y1, XF(c - 0.5), y1);
        }
        ctx.fill();
      }
      // neon edges: a soft glow, then the line
      ctx.beginPath();
      for (c = -SIDE; c <= SIDE; c++) {
        if (!r.t[c + SIDE]) continue;
        quadPath(XN(c - 0.5), y0, XN(c + 0.5), y0, XF(c + 0.5), y1, XF(c - 0.5), y1);
      }
      var lw = clamp(s0 * 0.03, 0.7, 2.6), hot = r.lit > 0 || r.start;
      ctx.lineJoin = "round";
      ctx.strokeStyle = rgba(hot ? SOFT : PINK, 0.22 + (r.lit || 0) * 0.3);
      ctx.lineWidth = lw * 3.2;
      ctx.stroke();
      ctx.strokeStyle = hot ? PALE : PINK;
      ctx.lineWidth = lw;
      ctx.stroke();
      if (r.start) {
        // the start line
        ctx.strokeStyle = PALE; ctx.lineWidth = lw * 2.2;
        ctx.beginPath(); ctx.moveTo(XF(-2.5), y1); ctx.lineTo(XF(2.5), y1); ctx.stroke();
      }
      ctx.globalAlpha = 1;
    }
    function quadPath(ax, ay, bx, by, cx, cy, dx, dy) { ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.lineTo(cx, cy); ctx.lineTo(dx, dy); ctx.closePath(); }

    /* What stands on a row: blocks, gems and the gate, with the ball among
       them when it is on this row. */
    function things(r, mine) {
      var d = r.i * ROW + ROW / 2 - cam.z;
      var a = fog(Math.max(NEAR, d));
      if (a <= 0.02 && !mine) return;
      ctx.globalAlpha = a;
      var list = [];
      r.obs.forEach(function (o) { if (!o.gone) list.push(o); });
      // the outer blocks first, so the nearer sides of the inner ones are drawn over them
      list.sort(function (p, q) { return Math.abs(blockAt(r, q).x - cam.x) - Math.abs(blockAt(r, p).x - cam.x); });
      var after = [];
      list.forEach(function (o) {
        var b = blockAt(r, o);
        if (mine && b.z < ball.z) after.push(o); else block(b, o);
      });
      if (r.gate) gateArch(r);
      r.gems.forEach(function (g) { if (!g.got) gemDraw(r, g); });
      ctx.globalAlpha = 1;
      if (mine) {
        drawBall();
        ctx.globalAlpha = a;
        after.forEach(function (o) { block(blockAt(r, o), o); });
        ctx.globalAlpha = 1;
      }
    }

    function block(b, o) {
      var tall = o.h > LOW + 0.01, hw = HALF;
      var zn = b.z - hw, zf = b.z + hw;
      if (zn - cam.z < NEAR) return;
      var sN = F / (zn - cam.z), sF = F / (zf - cam.z);
      var xl = b.x - hw, xr = b.x + hw, yb = b.y, yt = b.y + o.h;
      var X = function (x, s) { return mx + (x - cam.x) * s; }, Y = function (y, s) { return hy + (cam.y - y) * s; };
      var lw = clamp(sN * 0.03, 0.7, 2.4);
      ctx.lineJoin = "round";
      ctx.lineWidth = lw;
      ctx.strokeStyle = tall ? HOT : PALE;
      var side = tall ? "#1C0412" : DEEP, top = tall ? PINK : SOFT, front = tall ? "#120309" : PINK;
      if (cam.x < xl) face(X(xl, sN), Y(yb, sN), X(xl, sN), Y(yt, sN), X(xl, sF), Y(yt, sF), X(xl, sF), Y(yb, sF), side);
      if (cam.x > xr) face(X(xr, sN), Y(yb, sN), X(xr, sN), Y(yt, sN), X(xr, sF), Y(yt, sF), X(xr, sF), Y(yb, sF), side);
      if (cam.y > yt) face(X(xl, sN), Y(yt, sN), X(xr, sN), Y(yt, sN), X(xr, sF), Y(yt, sF), X(xl, sF), Y(yt, sF), top);
      face(X(xl, sN), Y(yb, sN), X(xr, sN), Y(yb, sN), X(xr, sN), Y(yt, sN), X(xl, sN), Y(yt, sN), front);
      if (tall) {
        // neon bands across a tall block, so it reads as a wall
        ctx.strokeStyle = rgba(PINK, 0.85);
        ctx.beginPath();
        [0.3, 0.55, 0.8].forEach(function (f) {
          var yy = Y(yb + o.h * f, sN);
          ctx.moveTo(X(xl, sN) + lw, yy); ctx.lineTo(X(xr, sN) - lw, yy);
        });
        ctx.stroke();
      }
    }
    function face(ax, ay, bx, by, cx, cy, dx, dy, fill) {
      ctx.fillStyle = fill;
      ctx.beginPath();
      quadPath(ax, ay, bx, by, cx, cy, dx, dy);
      ctx.fill();
      ctx.stroke();
    }

    function gemDraw(r, g) {
      var z = r.i * ROW + g.dz, a = at(z), p = project(a.x + g.c * TILE, a.y + g.h, z);
      if (!p || z - cam.z < 1) return;
      var rad = 0.2 * p[2];
      if (rad < 0.7) return;
      var w = rad * (0.3 + 0.7 * Math.abs(Math.cos(T * 3 + g.ph)));
      ctx.fillStyle = rgba(PINK, 0.22);
      ctx.beginPath(); ctx.arc(p[0], p[1], rad * 2, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = PALE;
      ctx.beginPath(); quadPath(p[0], p[1] - rad * 1.3, p[0] + w, p[1], p[0], p[1] + rad * 1.3, p[0] - w, p[1]); ctx.fill();
      ctx.fillStyle = HOT;
      ctx.beginPath(); quadPath(p[0], p[1] - rad * 1.3, p[0] + w, p[1], p[0], p[1] + rad * 1.3, p[0], p[1]); ctx.fill();
    }

    /* A question gate: two neon posts beside the slope, a beam, and a question mark. */
    function gateArch(r) {
      var g = r.gate, a = at(g.z), half = 2.5 * TILE + 0.3, top = GATE_TOP;
      // it fades as the camera reaches it, rather than filling the view
      var near = clamp((g.z - HALF - cam.z - 2.5) / 2.5, 0, 1);
      if (near <= 0) return;
      var keep = ctx.globalAlpha, lit = g.done, pulse = 0.6 + 0.4 * Math.sin(T * 5);
      ctx.globalAlpha = keep * near;
      [-1, 1].forEach(function (sd) { block({ x: a.x + sd * half, z: g.z, y: a.y }, { h: top, c: 0 }); });
      var pl = project(a.x - half, a.y + top, g.z - HALF), pr = project(a.x + half, a.y + top, g.z - HALF);
      var pb = project(a.x, a.y + top - 0.45, g.z - HALF), c = project(a.x, a.y + top + 0.7, g.z - HALF);
      if (pl && pr && pb && c) {
        var th = pl[1] - pb[1];
        ctx.fillStyle = lit ? PINK : "#1C0412";
        ctx.strokeStyle = lit ? "#fff" : HOT;
        ctx.lineWidth = clamp(pl[2] * 0.03, 0.8, 2.6);
        ctx.beginPath(); quadPath(pl[0], pl[1], pr[0], pr[1], pr[0], pr[1] - th, pl[0], pl[1] - th); ctx.fill(); ctx.stroke();
        var rad = 0.6 * c[2];
        ctx.fillStyle = rgba(PINK, lit ? 0.3 + 0.4 * g.glow : 0.25 * pulse);
        ctx.beginPath(); ctx.arc(c[0], c[1], rad * 1.8, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = lit ? "#fff" : PINK;
        ctx.beginPath(); ctx.arc(c[0], c[1], rad, 0, Math.PI * 2); ctx.fill();
        ctx.lineWidth = Math.max(1, rad * 0.12); ctx.strokeStyle = lit ? HOT : PALE; ctx.stroke();
        if (rad > 5) {
          ctx.fillStyle = lit ? PINK : "#fff";
          ctx.font = "800 " + Math.round(rad * 1.35) + "px " + FONT;
          ctx.textAlign = "center"; ctx.textBaseline = "middle";
          ctx.fillText("?", c[0], c[1] + rad * 0.06);
        }
      }
      ctx.globalAlpha = keep;
    }

    function drawBall() {
      var shadow = ground(ball.x, ball.z, ball.y + 0.05);
      // its trail
      for (var i = 0; i < trail.length; i++) {
        var tp = project(trail[i].x, trail[i].y, trail[i].z);
        if (!tp) continue;
        var k = trail[i].life / 0.3;
        ctx.globalAlpha = 0.35 * k;
        ctx.fillStyle = HOT;
        ctx.beginPath(); ctx.ellipse(tp[0], tp[1], R * tp[2] * 0.5 * k, R * tp[2] * 0.14 * k, 0, 0, Math.PI * 2); ctx.fill();
      }
      ctx.globalAlpha = 1;
      if (shadow.solid && ball.y - shadow.y < 3 && state !== "over") {
        var sp = project(ball.x, shadow.y, ball.z);
        if (sp) {
          var lift = clamp(1 - (ball.y - shadow.y) / 3, 0.2, 1);
          ctx.fillStyle = "rgba(0,0,0," + (0.65 * lift) + ")";
          ctx.beginPath(); ctx.ellipse(sp[0], sp[1], R * sp[2] * 1.1 * lift, R * sp[2] * 0.32 * lift, 0, 0, Math.PI * 2); ctx.fill();
        }
      }
      var p = project(ball.x, ball.y + R, ball.z);
      if (!p) return;
      var rad = R * p[2], blink = safe > 0 && Math.floor(safe * 10) % 2 === 0;
      var sq = ball.squash || 0, rx = rad * (1 + sq * 0.5), ry = rad * (1 - sq);
      var cx = p[0], cy = p[1] + (rad - ry);
      ctx.globalAlpha = (blink ? 0.45 : 1) * (1 - fade * 0.7);
      // the glow around it
      var gl = ctx.createRadialGradient(cx, cy, rad * 0.5, cx, cy, rad * 2.6);
      gl.addColorStop(0, rgba(PINK, 0.5));
      gl.addColorStop(1, rgba(PINK, 0));
      ctx.fillStyle = gl;
      ctx.fillRect(cx - rad * 2.6, cy - rad * 2.6, rad * 5.2, rad * 5.2);
      // the ball, lit from above on the left
      var body = ctx.createRadialGradient(cx - rx * 0.35, cy - ry * 0.42, rad * 0.08, cx, cy, rad);
      body.addColorStop(0, "#FFFFFF");
      body.addColorStop(0.22, "#FFD3EA");
      body.addColorStop(0.62, PINK);
      body.addColorStop(1, "#6E0A3E");
      ctx.fillStyle = body;
      ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); ctx.fill();
      // two bands round it, turning as it rolls
      ctx.save();
      ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); ctx.clip();
      ctx.translate(cx, cy); ctx.rotate(ball.tilt);
      ctx.strokeStyle = "rgba(255,255,255,.55)";
      ctx.lineWidth = Math.max(1, rad * 0.09);
      [0, Math.PI / 2].forEach(function (off) {
        var ph = ball.spin + off, sn = Math.sin(ph), cs = Math.cos(ph), open = false;
        ctx.beginPath();
        for (var k = 0; k <= 24; k++) {
          var t = (k / 24) * Math.PI * 2;
          var px = rx * Math.cos(t), py = -ry * Math.sin(t) * cs, pz = Math.sin(t) * sn;
          if (pz < 0) { if (!open) { ctx.moveTo(px, py); open = true; } else ctx.lineTo(px, py); } else open = false;
        }
        ctx.stroke();
      });
      ctx.restore();
      // a rim and a shine
      ctx.strokeStyle = rgba(PALE, 0.7);
      ctx.lineWidth = Math.max(1, rad * 0.05);
      ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); ctx.stroke();
      ctx.fillStyle = "rgba(255,255,255,.85)";
      ctx.beginPath(); ctx.ellipse(cx - rx * 0.38, cy - ry * 0.45, rad * 0.16, rad * 0.1, -0.5, 0, Math.PI * 2); ctx.fill();
      ctx.globalAlpha = 1;
    }

    function particles() {
      parts.forEach(function (p) {
        ctx.globalAlpha = clamp(p.life / p.max * 1.4, 0, 1);
        if (p.kind === "shard") {
          ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a);
          ctx.fillStyle = HOT; ctx.fillRect(-p.r, -p.r * 0.4, p.r * 2, p.r * 0.8);
          ctx.restore();
        } else {
          ctx.fillStyle = PALE;
          ctx.beginPath(); quadPath(p.x, p.y - p.r * 1.4, p.x + p.r * 0.6, p.y, p.x, p.y + p.r * 1.4, p.x - p.r * 0.6, p.y); ctx.fill();
        }
      });
      ctx.globalAlpha = 1;
    }
    function speedLines() {
      ctx.strokeStyle = "rgba(255,166,216,.32)";
      ctx.lineWidth = 1.5;
      var n = Math.floor(T * 24);
      for (var i = 0; i < 12; i++) {
        var k = (i * 7 + n) % 12, ang = (k / 12) * Math.PI * 2 + 0.2;
        var r0 = Math.max(W, H) * (0.45 + ((i * 37 + n) % 9) / 40), r1 = r0 + 40 + ((i * 53) % 50);
        ctx.beginPath();
        ctx.moveTo(mx + Math.cos(ang) * r0, hy + Math.sin(ang) * r0 * 0.75);
        ctx.lineTo(mx + Math.cos(ang) * r1, hy + Math.sin(ang) * r1 * 0.75);
        ctx.stroke();
      }
    }
    /* How far the ball has rolled, in the top left corner, clear of the gates' question marks. */
    function hud() {
      var m = Math.max(0, Math.floor(ball.z - START)), size = Math.round(clamp(W * 0.04, 20, 34));
      ctx.font = "800 " + size + "px " + FONT;
      ctx.textAlign = "left";
      ctx.textBaseline = "top";
      var text = m.toLocaleString("en-GB") + " m";
      ctx.lineWidth = 5; ctx.strokeStyle = "rgba(0,0,0,.75)";
      ctx.strokeText(text, 14, 10);
      ctx.shadowColor = PINK; ctx.shadowBlur = 14;
      ctx.fillStyle = "#fff";
      ctx.fillText(text, 14, 10);
      ctx.shadowBlur = 0;
    }

    /* ------------------------------------------------------------- loop */
    function tick(now) {
      if (dead) return;
      raf = requestAnimationFrame(tick);
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 0;
      last = now;
      if (paused) { if (dirty) draw(); return; }
      var busy = state === "roll" || state === "crash" || (state === "over" && fade < 1) || parts.length || flash > 0 ||
        shake > 0 || state === "ready";
      if (!busy) { if (dirty) draw(); return; }
      while (dt > 0) { var h = Math.min(STEP, dt); update(h); dt -= h; }
      draw();
    }
    function onVis() { if (document.hidden && !paused && cfg.onAutoPause) cfg.onAutoPause(); }
    function onBlur() { release(); }
    document.addEventListener("visibilitychange", onVis);
    window.addEventListener("blur", onBlur);

    layout();
    raf = requestAnimationFrame(tick);

    /* -------------------------------------------------------------- API */
    return {
      /* Roll away from the start. */
      start: function () { if (state === "ready") { state = "roll"; ramp = 0; last = 0; } },
      /* Hold or let go of a steering key: d is -1 for left and 1 for right. */
      steer: function (d, on) { if (d < 0) left = !!on; else right = !!on; },
      /* A short push one way, for a tap or a click. */
      nudge: function (d) { nudgeD = d < 0 ? -1 : 1; nudgeT = 0.18; },
      release: release,
      jump: function () { if (state === "roll") jumpBuf = BUFFER; },
      /* After a right answer at a gate: roll on, picking up speed again. */
      resume: function () { if (state === "held") { state = "roll"; ramp = 0.3; last = 0; dirty = true; return true; } return false; },
      /* After a crash and a right answer: back on the slope. */
      revive: revive,
      /* After a wrong answer: the ball stops for good and its light goes out. */
      end: function () { state = "over"; fade = 0; release(); dirty = true; },
      pause: function (on) { paused = !!on; last = 0; release(); dirty = true; },
      paused: function () { return paused; },
      mode: function () { return state; },
      distance: function () { return Math.max(0, ball.z - START); },
      gems: function () { return nGems; },
      crashes: function () { return nCrash; },
      jumps: function () { return nJump; },
      /* Where the ball is on the canvas, for diamonds to fly from. */
      point: function () { var p = project(ball.x, ball.y + R, ball.z); return p ? { x: p[0], y: p[1] } : { x: W / 2, y: H * 0.7 }; },
      state: function () {
        return { state: state, z: ball.z, x: ball.x, y: ball.y, air: ball.air, v: v, safe: safe, gates: gates.slice(),
                 rows: rows.length, base: base, gems: nGems, crashes: nCrash, paused: paused, W: W, H: H };
      },
      /* For the browser tests and the lobby's picture: move on so many seconds at once. */
      advance: function (secs) {
        for (var t = 0; t < secs; t += STEP) update(STEP);
        draw();
      },
      /* For the browser tests: carry the ball to just short of the next gate. */
      toGate: function () {
        if (state !== "roll") return false;
        var g = null;
        for (var k = 0; k < 40 && !g; k++) {
          g = gates.filter(function (x) { return !x.done; })[0] || null;
          if (!g) more();
        }
        if (!g) return false;
        ball.z = Math.max(ball.z, g.z - GATE_STOP - 5);
        var a = at(ball.z);
        ball.x = a.x; ball.y = a.y; ball.vx = 0; ball.vy = 0; ball.air = false; ball.fell = false;
        placeCam(0, true); fill(); trim();
        return true;
      },
      /* For the browser tests: crash now. */
      crashNow: function (kind) { crash(kind === "fall" ? "fall" : "block"); },
      /* For the browser tests: the ball's next obstacles. */
      look: function (n) {
        var out = [], bi = Math.floor(ball.z / ROW);
        for (var i = bi; i < bi + (n || 20); i++) {
          var r = rowAt(i);
          if (!r) continue;
          out.push({ i: i, x: (r.x0 + r.x1) / 2, y: (r.y0 + r.y1) / 2, t: r.t.map(function (x) { return x ? 1 : 0; }).join(""),
                     obs: r.obs.filter(function (o) { return !o.gone; }).map(function (o) { return o.c + ":" + o.h; }), gate: !!r.gate });
        }
        return out;
      },
      destroy: function () {
        dead = true;
        cancelAnimationFrame(raf);
        if (ro) ro.disconnect(); else window.removeEventListener("resize", layout);
        document.removeEventListener("visibilitychange", onVis);
        window.removeEventListener("blur", onBlur);
      }
    };
  }

  window.MskNeonRoll = { world: world };
})();
