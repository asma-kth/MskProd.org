/* Neon Roll: the slope, the ball and everything on it.

   A glowing ball rolls down an endless slope of neon pink tiles in the dark.
   The slope is a small world projected onto a canvas: x across it, y up and
   z down it, in metres. It is built of rows two metres long and up to seven
   tiles wide, laid a few at a time ahead of the ball. The slope bends and
   leans into its bends, rolls over hills, tilts to one side and twists back,
   kicks up into ramps and plunges down steep drops, and on it are blocks to
   dodge or jump, gaps to jump, holes, narrow bridges and walls with one way
   through. The ball keeps its speed from moment to moment: it runs faster
   downhill and slower uphill, slides towards the low side of a tilt, flies
   off crests and ramps and lands further down. The camera rides behind it,
   turning into the bends, looking down the drops and leaning with the
   tilts. It all gets faster and harder the further the ball rolls, and
   every so often a question gate stands across the slope. Towers line the
   slope on both sides, lit with neon signs of Pixel the cat, and a far
   skyline sits on the horizon.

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
  var GRAV = 24, JUMP_V = 7; // a jump lasts 0.58 seconds and rises a metre off the slope
  var JUMP_MAX = 9.5;        // the fastest a jump throws the ball up, even from a ramp
  var LAT_MAX = 8, LAT_ACC = 40;                    // steering
  var DAMP = 5, DAMP_STEER = 0.8, DAMP_AIR = 0.5;   // how quickly a slide across the slope dies away
  var G_BANK = 22;           // how hard a tilt pushes the ball towards its low side
  var G_SLOPE = 14;          // how hard the slope speeds the ball up downhill and slows it uphill
  var RELAX = 1, RELAX_UP = 1.6;   // how quickly the ball's speed settles back to the pace of the run
  var V0 = 12, VMAX = 23, CALM_V0 = 9, CALM_VMAX = 14, VRAMP = 1800;   // the pace, at the start and far down
  var V_HI = 1.3;            // the ball never rolls faster than this many times the pace
  var LIFT = 1.8;            // a crest throws the ball when the ground drops away this much faster than it
  var BOUNCE = 5, SPRING = 0.22;   // a landing harder than this bounces, by about this much of it
  var BANK = 0.36, CALM_BANK = 0.2;   // the most the slope tilts: metres down for each metre across
  var PITCH = 0.7;           // how much the camera looks down the slope ahead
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
  function hex(c) {
    var n = parseInt(c.slice(1), 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }
  function rgba(c, a) { var x = hex(c); return "rgba(" + x[0] + "," + x[1] + "," + x[2] + "," + a + ")"; }

  function world(canvas, cfg) {
    var ctx = canvas.getContext("2d");
    var calm = !!cfg.calm;
    var rnd = rng(cfg.seed || (Date.now() & 0x7fffffff));
    // the level: a faster start, a higher top speed, sharper steering to match, and harder pieces of slope sooner
    var pace = cfg.pace || 1, half = 1 + (pace - 1) * 0.5, tough = cfg.tough || 0;
    var v0 = (calm ? CALM_V0 : V0) * pace, vTop = (calm ? CALM_VMAX : VMAX) * half, latMax = LAT_MAX * half, latAcc = LAT_ACC * half, lean = calm ? CALM_BANK : BANK;
    var W = 1, H = 1, dpr = 1, F = 300, hy = 100, mx = 0, pivY = 100, camUp = 2.6;
    // the view this frame: its focal length, where the horizon is, how high
    // the camera rides and which way it is turned
    var Fe = 300, hyE = 100, upE = 2.6, cyaw = 1, syaw = 0;
    var T = 0, last = 0, raf = 0, dead = false, paused = false, dirty = true;
    // ready, roll, held (a question is up), crash, down (waiting after a crash) and over
    var state = "ready";
    var ball = { x: 0, y: 0, z: START, vx: 0, vy: 0, air: false, spin: 0, tilt: 0, squash: 0 };
    // fx is the point across the slope the camera looks at, which follows the ball a moment behind
    var cam = { x: 0, y: camUp, z: START - CAM_BACK, fx: 0, yaw: 0, pitch: 0, roll: 0, lift: 0 };
    // vz is the ball's speed down the slope; gvLeft how fast the ground was rising when the ball last left it
    var vz = 0, gvLeft = 0, safe = 0, coyote = 0, jumpBuf = 0;
    var left = false, right = false, nudgeT = 0, nudgeD = 0;
    var crashKind = "", crashT = 0, crashV = 0, shake = 0, flash = 0, fade = 0, nextMile = MILE;
    var nGems = 0, nCrash = 0, nJump = 0, nFly = 0, airT = 0, maxAir = 0, maxV = 0;
    var parts = [], trail = [], stars = [];
    for (var s0 = 0; s0 < 120; s0++) stars.push({ x: rnd(), y: rnd(), d: 0.2 + rnd() * 0.8, r: rnd() < 0.15 ? 1.6 : 1, ph: rnd() * 6 });
    // a far skyline along the horizon, in fractions of the view, twice as
    // wide as it so it can drift and turn
    var skyline = [];
    for (var sx0 = 0; sx0 < 2;) {
      var sw = 0.025 + rnd() * 0.05, sk = { x: sx0, w: sw, h: 0.02 + rnd() * 0.08, cat: rnd() < 0.2, win: [] };
      for (var sq = 0; sq < 6; sq++) sk.win.push([rnd(), rnd()]);
      skyline.push(sk);
      sx0 += sw + rnd() * 0.012;
    }

    // the pace of the run so far down: the speed the ball settles to
    function vOf(z) { return v0 + (vTop - v0) * (1 - Math.exp(-Math.max(0, z) / VRAMP)); }

    /* ----------------------------------------------------- laying the slope
       rows[k] is row number base + k. Each row knows where its middle is,
       how high it is and how much it tilts across, at its near and far
       ends, which tiles it has, and the blocks, gems and gate on it. k is
       the tilt: how many metres the slope drops for each metre to the right.
       gen is where the next row starts, how the slope is turning, falling
       and tilting and where each is heading, and pc: the column the way
       through is on, so every pattern leaves the ball a way past. */
    var rows = [], base = 0;
    var gen = { i: 0, x: 0, y: 0, k: 0, dx: 0, dxTo: 0, ease: 0.14, dy: 0, dyTo: -0.1, dyStep: 0.1, kTo: 0, kStep: 0.06, pc: 0, last: "" };
    var gates = [], gateZ = INTRO + START, gateN = 0;
    function rowAt(i) { var k = i - base; return k >= 0 && k < rows.length ? rows[k] : null; }
    function span(lo, hi) { var t = []; for (var c = -SIDE; c <= SIDE; c++) t.push(c >= lo && c <= hi); return t; }
    /* The next row. Its fall, dy, eases towards dyTo, or is set outright. */
    function add(t, dy) {
      gen.dx += (gen.dxTo - gen.dx) * gen.ease;
      if (dy === undefined) gen.dy += clamp(gen.dyTo - gen.dy, -gen.dyStep, gen.dyStep);
      else gen.dy = dy;
      var k0 = gen.k;
      gen.k += clamp(gen.kTo - gen.k, -gen.kStep, gen.kStep);
      var r = { i: gen.i, x0: gen.x, x1: gen.x + gen.dx, y0: gen.y, y1: gen.y + gen.dy, k0: k0, k1: gen.k,
                t: t, obs: [], gems: [], gate: null, lit: 0 };
      gen.x = r.x1; gen.y = r.y1; gen.i += 1;
      rows.push(r);
      return r;
    }
    // plain rows, with nothing on them
    function flat(n, lo, hi) {
      for (var k = 0; k < n; k++) add(span(lo === undefined ? -2 : lo, hi === undefined ? 2 : hi));
    }
    /* The lie of the land between patterns: gently downhill, wandering a
       little to one side and leaning a little. */
    function even() {
      gen.dyTo = -(0.06 + rnd() * 0.26); gen.dyStep = 0.1;
      gen.kTo = (rnd() - 0.5) * 0.1; gen.kStep = 0.06;
      gen.dxTo = (rnd() - 0.5) * 0.16; gen.ease = 0.14;
    }
    /* Straight on and level across, for a pattern that needs it. */
    function square() { gen.dxTo = 0; gen.kTo = 0; }
    /* Plain rows until the slope is level across again. */
    function unbank(lo, hi) {
      gen.kTo = 0;
      gen.kStep = Math.max(gen.kStep, 0.06);
      for (var n = 0; gen.k !== 0 && n < 16; n++) add(span(lo === undefined ? -2 : lo, hi === undefined ? 2 : hi));
    }
    function vAt(i) { return vOf(i * ROW); }
    // rows the ball rolls in so many seconds, here, a little faster than the pace
    function rowsFor(secs) { return Math.max(3, Math.ceil(vAt(gen.i) * 1.12 * secs / ROW)); }
    function shift(n) { return clamp(gen.pc + n, -2, 2); }
    function shuffled(a) {
      a = a.slice();
      for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
      return a;
    }
    function gem(r, c, h, dz) { r.gems.push({ c: c, h: h, dz: dz === undefined ? ROW / 2 : dz, ph: rnd() * 6, got: false }); }
    /* Gems along a jump's arc, from where the ball should leave the ground. */
    function arc(z0, speed, c) {
      var a0 = at(z0), y0 = surf(a0, a0.x + c * TILE), fall = (at(z0 + 1).y - at(z0 - 1).y) / 2;
      var up = Math.min(fall * speed + JUMP_V, JUMP_MAX);
      [0.12, 0.24, 0.36, 0.48].forEach(function (t) {
        var z = z0 + speed * t, r = rowAt(Math.floor(z / ROW));
        if (!r) return;
        var a = at(z), h = y0 + up * t - GRAV * t * t / 2 + R - surf(a, a.x + c * TILE);
        if (h > 0.3) gem(r, c, h, z - r.i * ROW);
      });
    }

    var PATTERNS = {
      /* Rows of blocks, with a way through that moves a column at a time.
         Further down, the slope may lean to one side while they come. */
      blocks: function (lvl) {
        if (lvl >= 2 && rnd() < 0.4) gen.kTo = (rnd() < 0.5 ? -1 : 1) * lean * 0.35;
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
        unbank();
        flat(2);
      },
      /* Gaps right across the slope, to jump, on a steady run downhill. */
      gaps: function (lvl) {
        square();
        gen.dyTo = -0.12;
        var n = 2 + Math.floor(rnd() * 2) + (lvl >= 2 ? 1 : 0);
        for (var k = 0; k < n; k++) {
          flat(rowsFor(0.62));
          var speed = vAt(gen.i), g = speed < 15 ? 1 : 2, edge = gen.i * ROW;
          for (var j = 0; j < g; j++) add(span(9, 9));
          flat(Math.max(3, rowsFor(0.4)));
          arc(edge - 1.1, speed * 1.08, gen.pc);
        }
      },
      /* Rows with tiles missing, and a way through. At speed a hole is two
         rows long, so it cannot be rolled straight over. */
      holes: function (lvl) {
        square();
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
        square();
        gen.ease = 0.3;
        var w = lvl >= 3 ? 0 : 1;
        flat(2, -2, 2); flat(2, -1, 1);
        if (!w) flat(2, -1, 1);
        gen.ease = 0.14;
        // a bridge one tile wide bends more gently than one three tiles wide
        var n = 9 + Math.floor(rnd() * 7) + lvl * 2, dir = rnd() < 0.5 ? -1 : 1,
          bend = w ? 0.12 + rnd() * 0.1 + lvl * 0.03 : 0.05 + rnd() * 0.04;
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
        square();
        if (lvl >= 3 && rnd() < 0.5) gen.kTo = (rnd() < 0.5 ? -1 : 1) * lean * 0.3;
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
        unbank();
        flat(2);
      },
      /* Two lanes with a hole between them. Further down, a wall in one lane
         means a hop across the middle to the other, and the gems move over
         to that lane ahead of the wall. */
      split: function (lvl) {
        square();
        flat(2);
        var n = 10 + Math.floor(rnd() * 6), side = gen.pc < 0 ? -1 : 1, hop = lvl >= 2, next = 5;
        for (var k = 0; k < n; k++) {
          var t = span(-2, 2);
          t[SIDE] = false;
          var r = add(t), wall = hop && next < n - 3;
          if (wall && k === next) {
            r.obs.push({ c: side, h: TALL });
            r.obs.push({ c: 2 * side, h: TALL });
            side = -side;
            next += rowsFor(0.95);
          } else if (wall && k >= next - 3) gem(r, -1.5 * side, 0.55);
          else if (k % 3 === 1) gem(r, 1.5 * side, 0.55);
        }
        gen.pc = side;
        flat(2);
      },
      /* Turns one way and the other across the whole width, each leaning
         in the way a track does. A turn is sharper when the ball is slower,
         so it can always be followed. Gems keep to the inside of each turn,
         and further down, a block stands on the outside edge halfway round,
         or two further down still. */
      bend: function (lvl) {
        var turns = 2 + Math.floor(rnd() * 2), dir = rnd() < 0.5 ? -1 : 1, most = Math.min(0.62, 7.8 / vAt(gen.i));
        gen.ease = 0.2;
        for (var q = 0; q < turns; q++) {
          var amt = most * (0.55 + rnd() * 0.45), len = 8 + Math.floor(rnd() * 5), mid = Math.floor(len / 2);
          gen.dxTo = dir * amt; gen.kTo = dir * Math.min(lean, amt * 0.75); gen.pc = dir;
          for (var k = 0; k < len; k++) {
            var r = add(span(-2, 2));
            if (lvl >= 1 && k === mid) {
              r.obs.push({ c: -2 * dir, h: rnd() < 0.5 ? TALL : LOW });
              if (lvl >= 3 && rnd() < 0.5) r.obs.push({ c: -dir, h: LOW });
            } else if (!(k % 2)) gem(r, gen.pc, 0.55);
          }
          dir = -dir;
        }
        square();
        flat(3);
        gen.ease = 0.14; gen.pc = 0;
        unbank();
      },
      /* Hills, one after another. Rolled over fast, a crest throws the ball
         into the air and it lands on the way down. The faster the ball, the
         lower the hills, so a crest throws it about as high at any speed. */
      rollers: function (lvl) {
        square();
        var n = 3 + Math.floor(rnd() * 2) + (lvl >= 2 ? 1 : 0), side = rnd() < 0.5 ? -1 : 1;
        var twist = !calm && lvl >= 3 ? lean * 0.35 : 0, low = clamp(13 / vAt(gen.i), 0.55, 1);
        gen.dyStep = (calm ? 0.25 : 0.4) * low;
        for (var h = 0; h < n; h++) {
          if (twist) { gen.kTo = side * twist; side = -side; }
          gen.dyTo = 0.6 * low;
          for (var j = 0; j < 4; j++) { var r = add(span(-2, 2)); if (j === 3) gem(r, gen.pc, 0.6); }
          gen.dyTo = -0.85 * low;
          for (j = 0; j < (calm ? 5 : 4); j++) add(span(-2, 2));
        }
        gen.dyTo = -0.12; gen.dyStep = 0.2;
        unbank();
        flat(Math.max(4, rowsFor(0.9)));
      },
      /* A ramp, a gap and a long way down to land on. The ramp throws the
         ball over the gap without a jump, and gems hang along its flight. Its
         top is steep enough to throw the ball up at about five metres a
         second at the pace there, so it flies about as high at any speed. */
      kicker: function (lvl) {
        square();
        gen.pc = 0;
        flat(2);
        var pace = vAt(gen.i + 3), speed = pace * 0.9, lip = clamp(5.2 / speed, 0.2, 0.375), rise = [0.8 * lip, 1.46 * lip, 2 * lip], r, j;
        for (j = 0; j < 3; j++) { r = add(span(-2, 2), rise[j]); if (j) gem(r, 0, 0.55); }
        var lipZ = gen.i * ROW, lipY = gen.y, up = speed * lip;
        var g = calm || pace < 14 ? 1 : 2;
        for (j = 0; j < g; j++) add(span(9, 9), -0.9);
        for (j = 0; j < 3; j++) add(span(-2, 2), -0.9);
        gen.dyTo = -0.12; gen.dyStep = 0.25;
        flat(Math.max(8, rowsFor(1.25)));
        [0.14, 0.28, 0.42].forEach(function (t) {
          var z = lipZ + speed * t, rr = rowAt(Math.floor(z / ROW)), h = lipY + up * t - GRAV * t * t / 2 + R - at(z).y;
          if (rr && h > 0.5) gem(rr, 0, h, z - rr.i * ROW);
        });
      },
      /* The slope drops away steeply. Fast enough, the ball flies off the
         top and lands on the way down, faster than ever. */
      steep: function (lvl) {
        square();
        flat(2);
        var dive = calm ? 0.8 + rnd() * 0.2 : 1.1 + rnd() * 0.3 + lvl * 0.05, n = 3 + Math.floor(rnd() * 2) + Math.floor(lvl / 2);
        gen.dyTo = -dive; gen.dyStep = calm ? 0.25 : 0.55;
        for (var k = 0; k < n + 2; k++) { var r = add(span(-2, 2)); if (k >= n) gem(r, gen.pc, 0.55); }
        gen.dyTo = -0.12; gen.dyStep = 0.3;
        var out = Math.max(6, rowsFor(1.1));
        for (k = 0; k < out; k++) { var fr = add(span(-2, 2)); if (k < 3) gem(fr, gen.pc, 0.55); }
      },
      /* The slope tilts to one side and the ball slides towards the low
         edge. Gems wait up on the high side, and further down, blocks stand
         on the low side. */
      tilt: function (lvl) {
        var side = rnd() < 0.5 ? -1 : 1, n = 10 + Math.floor(rnd() * 6) + lvl;
        gen.kTo = side * lean * (0.6 + rnd() * 0.4);
        flat(3);
        for (var k = 0; k < n; k++) {
          var r = add(span(-2, 2));
          if (k % 3 === 1) gem(r, -1.5 * side, 0.55);
          if (lvl >= 1 && k % 4 === 3) r.obs.push({ c: 2 * side, h: lvl >= 2 && rnd() < 0.5 ? TALL : LOW });
          if (lvl >= 3 && k % 8 === 7) r.obs.push({ c: side, h: LOW });
        }
        gen.pc = 0;
        unbank();
        flat(1);
      },
      /* The tilt swings from one side to the other and back. Further down,
         on a bridge three tiles wide. */
      twist: function (lvl) {
        var w = lvl >= 2 && rnd() < 0.5 ? 1 : 2, amt = lean * (w === 1 || !lvl ? 0.6 : 0.75 + rnd() * 0.25);
        var flips = 2 + Math.floor(rnd() * 2), side = rnd() < 0.5 ? -1 : 1, len = 6 + Math.floor(rnd() * 3);
        gen.kStep = 0.1; gen.pc = 0;
        if (w === 1) flat(2, -1, 1);
        for (var f = 0; f < flips; f++) {
          gen.kTo = side * amt;
          side = -side;
          for (var k = 0; k < len; k++) { var r = add(span(-w, w)); if (k % 2) gem(r, 0, 0.55); }
        }
        unbank(-w, w);
        if (w === 1) flat(2, -1, 1);
        flat(1);
      }
    };
    // pattern, the level it starts at, and how often it comes
    var KINDS = [["blocks", 0, 3], ["bend", 0, 3], ["gaps", 0, 2], ["holes", 0, 2], ["rollers", 0, 2], ["steep", 0, 2],
                 ["kicker", 0, 2], ["tilt", 0, 2], ["twist", 0, 2], ["narrow", 0, 1], ["split", 1, 1], ["walls", 2, 2]];
    function level() { return Math.min(calm ? 2 : 4, tough + Math.floor(gen.i * ROW / 450)); }
    /* A question gate: a clear run in, level and steady, the gate, and a clear run out. */
    function gate() {
      square();
      gen.dyTo = -0.12; gen.dyStep = 0.3; gen.ease = 0.2;
      unbank();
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
      even();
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

    /* ------------------------------------------------------- the ground
       at(z) is the middle of the slope so far down: where it is across, how
       high, and how much it tilts. Past either end of the rows laid, it is
       the nearest end. */
    function at(z) {
      var i = Math.floor(z / ROW), k = i - base, f = z / ROW - i, r;
      if (k < 0) { r = rows[0]; f = 0; } else if (k >= rows.length) { r = rows[rows.length - 1]; f = 1; } else r = rows[k];
      return { r: k >= 0 && k < rows.length ? r : null, x: r.x0 + (r.x1 - r.x0) * f, y: r.y0 + (r.y1 - r.y0) * f, k: r.k0 + (r.k1 - r.k0) * f };
    }
    // how high the slope is at x, across from the middle a
    function surf(a, x) { return a.y - (x - a.x) * a.k; }
    // how steeply the slope rises down its length at x: negative going downhill
    function slopeZ(a, x) {
      var r = a.r;
      if (!r) return 0;
      return ((r.y1 - r.y0) + (r.x1 - r.x0) * a.k - (x - a.x) * (r.k1 - r.k0)) / ROW;
    }
    function blockAt(r, o) { return { x: (r.x0 + r.x1) / 2 + o.c * TILE, z: r.i * ROW + ROW / 2 }; }
    /* What is under the ball: a tile, the top of a low block, or nothing. */
    function ground(x, z, y) {
      var a = at(z), r = a.r, sy = surf(a, x);
      if (!r) return { solid: false, y: sy };
      for (var k = -1; k <= 1; k++) {
        var rr = rowAt(r.i + k);
        if (!rr) continue;
        for (var j = 0; j < rr.obs.length; j++) {
          var o = rr.obs[j];
          if (o.gone || o.h > LOW + 0.01) continue;
          var b = blockAt(rr, o);
          if (Math.abs(x - b.x) < HALF + 0.08 && Math.abs(z - b.z) < HALF + 0.08 && y >= sy + o.h - 0.15) return { solid: true, y: sy + o.h };
        }
      }
      var u = (x - a.x) / TILE, c = Math.round(u);
      for (var cc = c - 1; cc <= c + 1; cc++) {
        if (cc >= -SIDE && cc <= SIDE && r.t[cc + SIDE] && Math.abs(u - cc) * TILE <= TILE / 2 + LENIENT) return { solid: true, y: sy };
      }
      return { solid: false, y: sy };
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
      pivY = H * 0.82;
      camUp = (pivY - hy) * CAM_BACK / F;
      mx = W / 2;
      placeCam(0, true);
      dirty = true;
      draw();
    }
    var ro = null;
    if (window.ResizeObserver) { ro = new ResizeObserver(function () { layout(); }); ro.observe(canvas); }
    else window.addEventListener("resize", layout);

    /* The camera rides behind the ball and a little above it. It turns to
       look along the slope ahead, tips forward to look down a drop, leans
       with a tilt, rises a little when the ball flies, and draws back a
       touch at speed. The ball stays in the same place on the screen. */
    function placeCam(dt, snap) {
      if (state === "crash" && crashKind === "fall") return;
      var e = function (rate) { return snap ? 1 : 1 - Math.exp(-dt * rate); };
      var z = ball.z, a1 = at(z + 2), a2 = at(z + 14);
      var yawT = Math.atan2(a2.x - a1.x, 12);
      var pitchT = clamp(Math.atan((at(z - 2).y - at(z + 11).y) / 13) * PITCH, -0.2, 0.36);
      var rollT = Math.atan(at(z + 3).k) * 0.55;
      if (calm) { yawT *= 0.6; pitchT *= 0.5; rollT = 0; }
      cam.yaw += (yawT - cam.yaw) * e(2.6);
      cam.pitch += (pitchT - cam.pitch) * e(3);
      cam.roll += (rollT - cam.roll) * e(2.6);
      cam.fx += (ball.x - cam.fx) * e(6);
      // in the air the camera rises a little with the ball, and right up with
      // it when it flies high over a drop, so it stays on the screen; never
      // so far that the ball drops below the bottom of the screen as it lands
      var up = state === "roll" && ball.air ? Math.max(0, ball.y - surf(at(z), ball.x)) : 0, lift = Math.max(up * 0.45, up - 2);
      cam.lift += (lift - cam.lift) * e(lift > cam.lift ? 25 : 10);
      cam.lift = Math.min(cam.lift, up + H * 0.06 * CAM_BACK / F);
      Fe = F * (1 - (calm ? 0 : 0.08 * clamp((vz - 14) / 12, 0, 1)));
      upE = camUp * F / Fe;
      syaw = Math.sin(cam.yaw); cyaw = Math.cos(cam.yaw);
      cam.x = cam.fx - syaw * CAM_BACK;
      cam.z = z - cyaw * CAM_BACK;
      // the slope under the ball, smoothed over a few metres so a bump does not jolt the view
      var gy = 0;
      for (var q = -2; q <= 2; q++) gy += (3 - Math.abs(q)) * surf(at(z + q), cam.fx);
      var y = gy / 9 + upE + CAM_BACK * Math.tan(cam.pitch) + cam.lift;
      cam.y = Math.max(y, surf(at(cam.z), cam.x) + 1.1);
      hyE = hy - Fe * Math.tan(cam.pitch);
    }

    /* ------------------------------------------------------------ rolling */
    function release() { left = false; right = false; nudgeT = 0; jumpBuf = 0; }
    function sound(name) { if (cfg.sound) cfg.sound(name); }
    function roll(dt) {
      var pace = vOf(ball.z);
      if (safe > 0) safe -= dt;
      // down the slope: faster downhill, slower uphill, always settling back to the pace
      var a = at(ball.z);
      if (!ball.air) vz += (-G_SLOPE * slopeZ(a, ball.x) + (vz < pace ? RELAX_UP : RELAX) * (pace - vz)) * dt;
      vz = clamp(vz, 3, pace * V_HI);
      if (vz > maxV) maxV = vz;
      ball.z += vz * dt;
      ball.spin += vz * dt / R;
      // across it: steering, a little weaker in the air, and a tilt pushing the ball to its low side
      var want = (right ? 1 : 0) - (left ? 1 : 0);
      if (nudgeT > 0) { nudgeT -= dt; want = nudgeD; }
      var ax = want ? want * latAcc * (ball.air ? 0.7 : 1) * (want * ball.vx < 0 ? 1.6 : 1) : 0;
      if (!ball.air) ax += G_BANK * a.k / Math.sqrt(1 + a.k * a.k);
      ball.vx = clamp((ball.vx + ax * dt) * Math.exp(-(ball.air ? DAMP_AIR : want ? DAMP_STEER : DAMP) * dt), -latMax, latMax);
      ball.x += ball.vx * dt;
      ball.tilt += (ball.vx / latMax * 0.5 - ball.tilt) * Math.min(1, dt * 8);
      if (ball.squash) ball.squash *= Math.max(0, 1 - dt * 9);
      // up and down. gv is how fast the ground under the ball is rising.
      a = at(ball.z);
      var gv = slopeZ(a, ball.x) * vz - a.k * ball.vx, g;
      if (jumpBuf > 0) jumpBuf -= dt;
      if (coyote > 0) coyote -= dt;
      if (jumpBuf > 0 && (!ball.air || coyote > 0)) {
        ball.vy = Math.min((ball.air ? gvLeft : gv) + JUMP_V, JUMP_MAX);
        ball.air = true; jumpBuf = 0; coyote = 0; nJump += 1;
        if (!calm) ball.squash = -0.16;
        sound("jump");
      }
      if (ball.air) {
        airT += dt;
        ball.vy -= GRAV * dt;
        ball.y += ball.vy * dt;
        g = ground(ball.x, ball.z, ball.y + 0.3);
        if (g.solid && ball.y <= g.y && g.y - ball.y <= LAND + Math.max(0, gv - ball.vy) * dt) {
          var hit = gv - ball.vy;
          ball.y = g.y;
          if (hit > 0) {
            // a hard landing bounces a little, and shakes the view
            if (!calm && hit > BOUNCE) ball.vy = gv + (hit - BOUNCE / 2) * SPRING;
            else { ball.vy = gv; ball.air = false; if (airT > maxAir) maxAir = airT; airT = 0; }
            coyote = COYOTE; gvLeft = gv;
            if (!calm) {
              ball.squash = clamp(0.08 + hit / 40, 0.08, 0.3);
              if (hit > 10) shake = Math.max(shake, Math.min(0.25, (hit - 10) / 40));
            }
          }
        }
      } else {
        g = ground(ball.x, ball.z, ball.y);
        if (g.solid && ball.y - g.y < 0.25) {
          if (ball.vy - gv > LIFT) {
            // over a crest or off a ramp: the ground drops away faster than the ball can follow, so it flies
            gvLeft = ball.vy; ball.air = true; airT = 0; nFly += 1;
            ball.vy -= GRAV * dt;
            ball.y = Math.max(g.y, ball.y + ball.vy * dt);
          } else { ball.y = g.y; ball.vy = gv; coyote = COYOTE; }
        } else {
          // off an edge, into a hole or off the top of a block
          gvLeft = ball.vy; ball.air = true; airT = 0;
        }
      }
      var an = at(ball.z);
      if (ball.y < surf(an, clamp(ball.x, an.x - 4, an.x + 4)) - 1.4) { crash("fall"); return; }
      // blocks
      var bi = Math.floor(ball.z / ROW);
      for (var k = -1; k <= 1; k++) {
        var r = rowAt(bi + k);
        if (!r) continue;
        for (var j = 0; j < r.obs.length; j++) {
          var o = r.obs[j];
          if (o.gone) continue;
          var b = blockAt(r, o);
          if (Math.abs(ball.x - b.x) < HALF + R * 0.72 && Math.abs(ball.z - b.z) < HALF + R * 0.72) {
            var by = surf(at(clamp(ball.z, b.z - HALF, b.z + HALF)), clamp(ball.x, b.x - HALF, b.x + HALF));
            if (ball.y < by + o.h - 0.1 && ball.y + 2 * R > by) {
              if (safe > 0) continue;
              crash("block");
              return;
            }
          }
        }
        // gems
        for (var q = 0; q < r.gems.length; q++) {
          var gm = r.gems[q];
          if (gm.got) continue;
          var gz = r.i * ROW + gm.dz, ga = at(gz), gx = ga.x + gm.c * TILE, gy = surf(ga, gx) + gm.h;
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
      state = "crash"; crashKind = kind; crashT = 0; crashV = kind === "fall" ? vz : 0;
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
        ball.vy -= GRAV * 1.25 * dt;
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
      ball.x = a.x; ball.y = a.y; ball.vx = 0; ball.vy = 0; ball.air = false; ball.squash = 0;
      vz = vOf(ball.z) * 0.5; airT = 0;
      safe = SAFE; state = "roll"; crashKind = "";
      placeCam(0, true);
      dirty = true;
      return true;
    }

    /* -------------------------------------------------------- particles */
    function burst(x, y, n, kind, size) {
      for (var i = 0; i < n; i++) {
        var a = Math.random() * Math.PI * 2, sp = (kind === "shard" ? 120 : 70) + Math.random() * 160;
        parts.push({ x: x, y: y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp - 60, g: kind === "shard" ? 420 : 160,
                     life: 0.5 + Math.random() * 0.35, max: 0.85, r: size * (0.6 + Math.random() * 0.8), kind: kind,
                     a: Math.random() * 6, va: (Math.random() - 0.5) * 12 });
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
      fill();
      placeCam(dt, false);
      trim();
    }

    /* -------------------------------------------------------- projection
       The camera is turned by its yaw, so a point's depth is how far it is
       along the way the camera looks. It tips forward by moving the
       horizon, and its lean is a turn of the whole picture when drawn. */
    function project(x, y, z) {
      var dx = x - cam.x, dz = z - cam.z, d = dx * syaw + dz * cyaw;
      if (d < NEAR) return null;
      var s = Fe / d;
      return [mx + (dx * cyaw - dz * syaw) * s, hyE + (cam.y - y) * s, s];
    }
    function depth(x, z) { return (x - cam.x) * syaw + (z - cam.z) * cyaw; }
    function fog(d) { return d < FOG ? 1 : clamp(1 - (d - FOG) / (AHEAD * ROW - FOG - 6), 0, 1); }

    /* ------------------------------------------------------------- draw */
    function draw() {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.globalAlpha = 1;
      ctx.fillStyle = "#000";
      ctx.fillRect(0, 0, W, H);
      var sx = 0, sy = 0;
      if (shake > 0 && !calm) { sx = (Math.random() - 0.5) * 14 * shake; sy = (Math.random() - 0.5) * 10 * shake; }
      // the whole picture leans with the camera, around the ball; a lean too
      // small to see is left out, as a turned picture is slower to draw
      ctx.save();
      ctx.translate(sx, sy);
      if (Math.abs(cam.roll) > 0.002) {
        ctx.translate(mx, pivY);
        ctx.rotate(-cam.roll);
        ctx.translate(-mx, -pivY);
      }
      sky();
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
      streak();
      particles();
      ctx.restore();
      if (!calm && state === "roll" && vz > 16) speedLines();
      if (cfg.hud !== false) hud();
      if (flash > 0) { ctx.globalAlpha = flash * 0.3; ctx.fillStyle = "#FFE4F3"; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1; }
      if (fade > 0) { ctx.globalAlpha = fade * 0.55; ctx.fillStyle = "#000"; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1; }
      dirty = false;
    }

    /* The sky, drawn wider than the view so the picture can lean and turn
       without showing an edge. Far things slide across as the camera turns. */
    function sky() {
      // how far past each side of the view the picture needs to reach, leaning as it is
      var ox = -Fe * Math.tan(cam.yaw), top = hyE - H * 0.3, ext = Math.abs(Math.sin(cam.roll)) * H + 2;
      var g = ctx.createLinearGradient(0, top, 0, hyE + H * 0.12);
      g.addColorStop(0, "rgba(255,46,154,0)");
      g.addColorStop(0.72, "rgba(255,46,154,.16)");
      g.addColorStop(1, "rgba(255,46,154,0)");
      ctx.fillStyle = g;
      ctx.fillRect(-ext, top, W + 2 * ext, H * 0.42);
      // a ring low in the sky, with lines across its lower half
      var rr = Math.min(W, H) * 0.2, rx = mx + ox, ry = hyE - rr * 0.18;
      ctx.save();
      ctx.beginPath(); ctx.rect(-ext, -H, W + 2 * ext, hyE + 2 + H); ctx.clip();
      ctx.strokeStyle = "rgba(255,46,154,.32)"; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(rx, ry, rr, 0, Math.PI * 2); ctx.stroke();
      ctx.strokeStyle = "rgba(255,46,154,.16)"; ctx.lineWidth = 1.5;
      for (var k = 1; k <= 4; k++) {
        var yy = ry + rr * k / 5, hw = Math.sqrt(Math.max(0, rr * rr - (yy - ry) * (yy - ry)));
        ctx.beginPath(); ctx.moveTo(rx - hw, yy); ctx.lineTo(rx + hw, yy); ctx.stroke();
      }
      ctx.restore();
      // stars, the nearer ones drifting a little as the camera moves across
      var span = W * 1.6;
      for (var i = 0; i < stars.length; i++) {
        var st = stars[i], y = hyE - 6 - st.y * (hy + H * 0.15);
        if (y < -ext) continue;
        var x = ((st.x * span + ox * (0.6 + 0.4 * st.d) - cam.x * 6 * st.d) % span + span) % span - W * 0.3;
        if (x < -ext || x > W + ext) continue;
        ctx.globalAlpha = 0.25 + 0.55 * st.d * (0.65 + 0.35 * Math.sin(T * 1.7 + st.ph));
        ctx.fillStyle = i % 5 ? "#fff" : SOFT;
        ctx.fillRect(x, y, st.r, st.r);
      }
      ctx.globalAlpha = 1;
      // the far skyline
      var span2 = W * 2, drift = ox - cam.x * 4;
      for (var j = 0; j < skyline.length; j++) {
        var sk = skyline[j], bx = ((sk.x * W + drift) % span2 + span2) % span2 - W * 0.5, bw = sk.w * W, bh = sk.h * H;
        if (bx > W + ext || bx + bw < -ext) continue;
        ctx.globalAlpha = 0.9;
        ctx.fillStyle = "#0C0209";
        ctx.fillRect(bx, hyE - bh, bw, bh + 3);
        ctx.fillStyle = "rgba(255,46,154,.55)";
        ctx.fillRect(bx, hyE - bh, bw, 1.2);
        ctx.fillStyle = "rgba(255,166,216,.5)";
        for (var wi = 0; wi < sk.win.length; wi++) ctx.fillRect(bx + 2 + sk.win[wi][0] * (bw - 5), hyE - bh + 4 + sk.win[wi][1] * (bh - 6), 1.6, 1.6);
        if (sk.cat && bw > 14) neonCat(bx + bw / 2, hyE - bh - bw * 0.42, bw * 0.7, 0.75, 1);
      }
      ctx.globalAlpha = 1;
    }

    /* A tower: the side that faces the slope, then its front, with lit
       windows, neon edges and perhaps Pixel in neon. Things at one depth
       share a scale, so a window or a sign is drawn with the scale at its
       middle. */
    function tower(t) {
      var xin = t.xin, xo = t.xin + t.side * t.w, dxi = xin - cam.x;
      // the side runs from z0 to z1; any of it closer than the near plane is cut off
      var zn = Math.max(t.z0, cam.z + (NEAR + 0.05 - dxi * syaw) / cyaw);
      if (zn >= t.z1) return;
      var dn = depth(xin, zn), a = fog(dn);
      if (a <= 0.02) return;
      var keep = ctx.globalAlpha, lw = clamp(Fe / dn * 0.025, 0.6, 2.2), slack = W * 0.3;
      ctx.globalAlpha = keep * a;
      ctx.lineJoin = "round";
      if (t.side > 0 ? cam.x < xin : cam.x > xin) {
        var pN = project(xin, t.top, zn), pF = project(xin, t.top, t.z1);
        if (pN && pF) {
          var YN = function (y) { return hyE + (cam.y - y) * pN[2]; }, YF = function (y) { return hyE + (cam.y - y) * pF[2]; };
          ctx.fillStyle = "#0A0207";
          ctx.beginPath();
          quadPath(pN[0], pN[1], pF[0], pF[1], pF[0], YF(t.base), pN[0], YN(t.base));
          ctx.fill();
          ctx.strokeStyle = "rgba(255,46,154,.26)";
          ctx.lineWidth = Math.max(0.6, lw * 0.6);
          ctx.beginPath();
          for (var y = t.top - 2.2; y > t.low; y -= 3) { ctx.moveTo(pN[0], YN(y)); ctx.lineTo(pF[0], YF(y)); }
          ctx.stroke();
          ctx.strokeStyle = HOT;
          ctx.lineWidth = lw;
          ctx.beginPath(); ctx.moveTo(pN[0], pN[1]); ctx.lineTo(pF[0], pF[1]); ctx.stroke();
        }
      }
      var dz0 = t.z0 - cam.z, dA = depth(xin, t.z0), dB = depth(xo, t.z0);
      if (Math.min(dA, dB) >= NEAR) {
        var sA = Fe / dA, sB = Fe / dB;
        var xA = mx + (dxi * cyaw - dz0 * syaw) * sA, xB = mx + ((xo - cam.x) * cyaw - dz0 * syaw) * sB;
        var YA = function (y) { return hyE + (cam.y - y) * sA; }, YB = function (y) { return hyE + (cam.y - y) * sB; };
        if (Math.max(xA, xB) > -slack && Math.min(xA, xB) < W + slack) {
          ctx.fillStyle = "#110309";
          ctx.beginPath();
          quadPath(xA, YA(t.top), xB, YB(t.top), xB, YB(t.base), xA, YA(t.base));
          ctx.fill();
          // lit windows, leaving room for a sign on the front
          var cw = t.w / t.cols, fh = (t.top - t.low) / t.floors, xL = Math.min(xin, xo), sM = Fe / depth(xL + t.w / 2, t.z0);
          var skip = t.sign === 1 ? Math.ceil((Math.min(t.w * 0.74, 4.6) + 0.8) / 1.4) : 0;
          if (cw * sM > 3 && fh * sM > 3) {
            ctx.fillStyle = t.warm ? "rgba(255,46,154,.8)" : "rgba(255,143,203,.72)";
            for (var i = 0; i < t.cols; i++) {
              var wx = xL + (i + 0.5) * cw, s = Fe / depth(wx, t.z0), wl = mx + ((wx - 0.2 * cw - cam.x) * cyaw - dz0 * syaw) * s;
              for (var j = skip; j < t.floors; j++) {
                if (t.lit[j * t.cols + i]) ctx.fillRect(wl, hyE + (cam.y - t.top + (j + 0.32) * fh) * s, 0.4 * cw * cyaw * s, 0.34 * fh * s);
              }
            }
          }
          // neon on the roof line and down the corner nearest the slope
          ctx.strokeStyle = HOT;
          ctx.lineWidth = lw;
          ctx.beginPath(); ctx.moveTo(xB, YB(t.top)); ctx.lineTo(xA, YA(t.top)); ctx.lineTo(xA, YA(t.low)); ctx.stroke();
          var on = calm || (T + t.ph) % 9 > 0.16 ? 1 : 0.3;
          var xm = xin + t.side * t.w / 2, sm = Fe / depth(xm, t.z0), mid = mx + ((xm - cam.x) * cyaw - dz0 * syaw) * sm;
          var YM = function (y) { return hyE + (cam.y - y) * sm; };
          if (t.sign === 1) {
            var m = Math.min(t.w * 0.74, 4.6);
            neonCat(mid, YM(t.top - m / 2 - 0.5), m * sm, 1, on);
          } else if (t.sign === 2) {
            // a frame standing on the roof, on two legs
            var fw = Math.min(t.w * 0.9, 5.4), fy = t.top + 0.7, hwp = fw / 2 * cyaw * sm;
            var fL = mid - hwp, fR = mid + hwp, ft = YM(fy + fw * 0.86), fb = YM(fy), yt = YM(t.top);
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

    /* The corners of a row's tiles where it starts and where it ends: eight
       edges across, from the left of column -3 to the right of column 3,
       their tops (EY) and the bottoms of the tiles under them (EB). */
    var EX = new Float64Array(16), EY = new Float64Array(16), EB = new Float64Array(16);
    function edges(o, x, y, k, z) {
      var dz = z - cam.z;
      for (var e = 0; e < 8; e++) {
        var u = (e - 3.5) * TILE, dx = x + u - cam.x, s = Fe / (dx * syaw + dz * cyaw);
        EX[o + e] = mx + (dx * cyaw - dz * syaw) * s;
        EY[o + e] = hyE + (cam.y - y + u * k) * s;
        EB[o + e] = EY[o + e] + THICK * s;
      }
    }
    /* One row of tiles: the sides and fronts that show, the tops, then their neon edges. */
    function tiles(r) {
      var z0 = r.i * ROW, f0 = 0;
      // the part of the row closer than the near plane is cut off
      var near = depth(r.x0, z0) - Math.abs(syaw) * 3.5 * TILE, along = (r.x1 - r.x0) * syaw + ROW * cyaw;
      if (near < NEAR + 0.02) {
        if (along <= 0) return;
        f0 = (NEAR + 0.02 - near) / along;
        if (f0 >= 1) return;
      }
      var xa = r.x0 + (r.x1 - r.x0) * f0, ya = r.y0 + (r.y1 - r.y0) * f0, ka = r.k0 + (r.k1 - r.k0) * f0, za = z0 + f0 * ROW;
      var d0 = depth(xa, za), a = fog(d0);
      if (a <= 0.02) return;
      // a top facing away from the camera, as over a crest, is hidden
      var km = (r.k0 + r.k1) / 2, xm = (r.x0 + r.x1) / 2, along2 = ((r.y1 - r.y0) + (r.x1 - r.x0) * km) / ROW;
      if (cam.y < (r.y0 + r.y1) / 2 + (cam.z - z0 - ROW / 2) * along2 - (cam.x - xm) * km + 0.02) return;
      edges(0, xa, ya, ka, za);
      edges(8, r.x1, r.y1, r.k1, z0 + ROW);
      var lo = Infinity, hi = -Infinity, e;
      for (e = 0; e < 16; e++) { if (EY[e] < lo) lo = EY[e]; if (EB[e] > hi) hi = EB[e]; }
      var slack = W * 0.2 + 10;
      if (lo > H + slack || hi < -slack) return;
      var prev = rowAt(r.i - 1), c;
      ctx.globalAlpha = a;
      // the sides and fronts of the tiles, where the slope has an edge
      ctx.fillStyle = "#2A0518";
      ctx.beginPath();
      for (c = -SIDE; c <= SIDE; c++) {
        if (!r.t[c + SIDE]) continue;
        e = c + 3;
        if (!f0 && !(prev && prev.t[c + SIDE])) quadPath(EX[e], EY[e], EX[e + 1], EY[e + 1], EX[e + 1], EB[e + 1], EX[e], EB[e]);
        if ((c === -SIDE || !r.t[c - 1 + SIDE]) && cam.x < xa + (c - 0.5) * TILE) quadPath(EX[e], EY[e], EX[e + 8], EY[e + 8], EX[e + 8], EB[e + 8], EX[e], EB[e]);
        if ((c === SIDE || !r.t[c + 1 + SIDE]) && cam.x > xa + (c + 0.5) * TILE) quadPath(EX[e + 1], EY[e + 1], EX[e + 9], EY[e + 9], EX[e + 9], EB[e + 9], EX[e + 1], EB[e + 1]);
      }
      ctx.fill();
      // the tops, in a faint check
      for (var odd = 0; odd < 2; odd++) {
        ctx.fillStyle = odd ? "#0D0309" : "#160511";
        ctx.beginPath();
        for (c = -SIDE; c <= SIDE; c++) {
          if (!r.t[c + SIDE] || ((r.i + c) & 1) !== odd) continue;
          e = c + 3;
          quadPath(EX[e], EY[e], EX[e + 1], EY[e + 1], EX[e + 9], EY[e + 9], EX[e + 8], EY[e + 8]);
        }
        ctx.fill();
      }
      // neon edges: a soft glow, then the line
      ctx.beginPath();
      for (c = -SIDE; c <= SIDE; c++) {
        if (!r.t[c + SIDE]) continue;
        e = c + 3;
        quadPath(EX[e], EY[e], EX[e + 1], EY[e + 1], EX[e + 9], EY[e + 9], EX[e + 8], EY[e + 8]);
      }
      var lw = clamp(Fe / d0 * 0.03, 0.7, 2.6), hot = r.lit > 0 || r.start;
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
        ctx.beginPath(); ctx.moveTo(EX[9], EY[9]); ctx.lineTo(EX[14], EY[14]); ctx.stroke();
      }
      ctx.globalAlpha = 1;
    }
    function quadPath(ax, ay, bx, by, cx, cy, dx, dy) { ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.lineTo(cx, cy); ctx.lineTo(dx, dy); ctx.closePath(); }

    /* What stands on a row: blocks, gems and the gate, with the ball among
       them when it is on this row. */
    function things(r, mine) {
      var a = fog(Math.max(NEAR, depth((r.x0 + r.x1) / 2, r.i * ROW + ROW / 2)));
      if (a <= 0.02 && !mine) return;
      ctx.globalAlpha = a;
      var list = [];
      r.obs.forEach(function (o) { if (!o.gone) list.push(o); });
      // the outer blocks first, so the nearer sides of the inner ones are drawn over them
      list.sort(function (p, q) { return Math.abs(blockAt(r, q).x - cam.x) - Math.abs(blockAt(r, p).x - cam.x); });
      var after = [];
      list.forEach(function (o) {
        var b = blockAt(r, o);
        if (mine && b.z < ball.z) after.push(o); else block(b.x, b.z, o.h);
      });
      if (r.gate) gateArch(r);
      r.gems.forEach(function (g) { if (!g.got) gemDraw(r, g); });
      ctx.globalAlpha = 1;
      if (mine) {
        drawBall();
        ctx.globalAlpha = a;
        after.forEach(function (o) { var b = blockAt(r, o); block(b.x, b.z, o.h); });
        ctx.globalAlpha = 1;
      }
    }

    /* A block standing on the slope at x and z, h high. Its foot follows
       the slope under it, so on a tilt it leans with the tiles. */
    function block(x, z, h) {
      var tall = h > LOW + 0.01, zn = z - HALF, zf = z + HALF, xl = x - HALF, xr = x + HALF;
      var an = at(zn), af = at(zf), yLN = surf(an, xl), yRN = surf(an, xr), yLF = surf(af, xl), yRF = surf(af, xr);
      var LN = project(xl, yLN, zn), RN = project(xr, yRN, zn), LF = project(xl, yLF, zf), RF = project(xr, yRF, zf);
      if (!LN || !RN || !LF || !RF) return;
      var lw = clamp(LN[2] * 0.03, 0.7, 2.4);
      ctx.lineJoin = "round";
      ctx.lineWidth = lw;
      ctx.strokeStyle = tall ? HOT : PALE;
      var side = tall ? "#1C0412" : DEEP, top = tall ? PINK : SOFT, front = tall ? "#120309" : PINK;
      var tLN = LN[1] - h * LN[2], tRN = RN[1] - h * RN[2], tLF = LF[1] - h * LF[2], tRF = RF[1] - h * RF[2];
      if (cam.x < xl) face(LN[0], LN[1], LN[0], tLN, LF[0], tLF, LF[0], LF[1], side);
      if (cam.x > xr) face(RN[0], RN[1], RN[0], tRN, RF[0], tRF, RF[0], RF[1], side);
      // the top shows when the camera is above the plane it lies in
      var ym = (yLN + yRN + yLF + yRF) / 4 + h, gz = (yLF + yRF - yLN - yRN) / (4 * HALF), gx = (yRN + yRF - yLN - yLF) / (4 * HALF);
      if (cam.y > ym + (cam.z - z) * gz + (cam.x - x) * gx) face(LN[0], tLN, RN[0], tRN, RF[0], tRF, LF[0], tLF, top);
      face(LN[0], LN[1], RN[0], RN[1], RN[0], tRN, LN[0], tLN, front);
      if (tall) {
        // neon bands across a tall block, so it reads as a wall
        ctx.strokeStyle = rgba(PINK, 0.85);
        ctx.beginPath();
        [0.3, 0.55, 0.8].forEach(function (f) {
          ctx.moveTo(LN[0] + lw, LN[1] - h * f * LN[2]); ctx.lineTo(RN[0] - lw, RN[1] - h * f * RN[2]);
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
      var z = r.i * ROW + g.dz, a = at(z), x = a.x + g.c * TILE;
      if (depth(x, z) < 1) return;
      var p = project(x, surf(a, x) + g.h, z);
      if (!p) return;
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
      var near = clamp((depth(a.x, g.z - HALF) - 2.5) / 2.5, 0, 1);
      if (near <= 0) return;
      var keep = ctx.globalAlpha, lit = g.done, pulse = 0.6 + 0.4 * Math.sin(T * 5);
      ctx.globalAlpha = keep * near;
      block(a.x - half, g.z, top);
      block(a.x + half, g.z, top);
      var pl = project(a.x - half, surf(a, a.x - half) + top, g.z - HALF), pr = project(a.x + half, surf(a, a.x + half) + top, g.z - HALF);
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

    /* The ball's trail: a streak fading out along the slope behind it. It is
       drawn over the rows nearer the camera, which the ball has rolled over,
       and stops short of the ball itself; it breaks where the ball flew. */
    function streak() {
      ctx.strokeStyle = HOT;
      ctx.lineCap = "round";
      for (var i = 1; i < trail.length; i++) {
        var t0 = trail[i - 1], t1 = trail[i];
        if (t1.z - t0.z > 1.5 || t1.z > ball.z - R * 2) continue;
        var p0 = project(t0.x, t0.y, t0.z), p1 = project(t1.x, t1.y, t1.z);
        if (!p0 || !p1) continue;
        var k = t1.life / 0.3;
        ctx.globalAlpha = 0.6 * k;
        ctx.lineWidth = Math.max(1, R * p1[2] * 0.14 * k);
        ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p1[0], p1[1]); ctx.stroke();
      }
      ctx.globalAlpha = 1;
      ctx.lineCap = "butt";
    }

    function drawBall() {
      var shadow = ground(ball.x, ball.z, ball.y + 0.05);
      // its shadow, lying along the slope under it, smaller and fainter the higher it flies
      if (shadow.solid && ball.y - shadow.y < 6 && state !== "over") {
        var sp = project(ball.x, shadow.y, ball.z), a = at(ball.z);
        var q1 = project(ball.x - 0.6, surf(a, ball.x - 0.6), ball.z), q2 = project(ball.x + 0.6, surf(a, ball.x + 0.6), ball.z);
        if (sp) {
          var lift = clamp(1 - (ball.y - shadow.y) / 6, 0.15, 1), turn = q1 && q2 ? Math.atan2(q2[1] - q1[1], q2[0] - q1[0]) : 0;
          ctx.fillStyle = "rgba(0,0,0," + (0.65 * lift) + ")";
          ctx.beginPath(); ctx.ellipse(sp[0], sp[1], R * sp[2] * 1.1 * lift, R * sp[2] * 0.32 * lift, turn, 0, Math.PI * 2); ctx.fill();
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
        for (var k2 = 0; k2 <= 24; k2++) {
          var t = (k2 / 24) * Math.PI * 2;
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
      start: function () { if (state === "ready") { state = "roll"; vz = vOf(ball.z) * 0.45; last = 0; } },
      /* Hold or let go of a steering key: d is -1 for left and 1 for right. */
      steer: function (d, on) { if (d < 0) left = !!on; else right = !!on; },
      /* A short push one way, for a tap or a click. */
      nudge: function (d) { nudgeD = d < 0 ? -1 : 1; nudgeT = 0.18; },
      release: release,
      jump: function () { if (state === "roll") jumpBuf = BUFFER; },
      /* After a right answer at a gate: roll on, picking up speed again. */
      resume: function () {
        if (state !== "held") return false;
        state = "roll"; vz = Math.min(vz, vOf(ball.z) * 0.6); ball.vx = 0; last = 0; dirty = true;
        return true;
      },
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
      /* Where the ball is on the canvas, for diamonds to fly from, with the picture's lean. */
      point: function () {
        var p = project(ball.x, ball.y + R, ball.z);
        if (!p) return { x: W / 2, y: H * 0.7 };
        var c = Math.cos(-cam.roll), s = Math.sin(-cam.roll), dx = p[0] - mx, dy = p[1] - pivY;
        return { x: mx + dx * c - dy * s, y: pivY + dx * s + dy * c };
      },
      state: function () {
        var a = at(ball.z);
        return { state: state, z: ball.z, x: ball.x, y: ball.y, vx: ball.vx, vy: ball.vy, air: ball.air, v: vz, pace: vOf(ball.z),
                 k: a.k, slope: slopeZ(a, ball.x), safe: safe, gates: gates.slice(), rows: rows.length, base: base,
                 gems: nGems, crashes: nCrash, flights: nFly, maxAir: maxAir, maxV: maxV, paused: paused, W: W, H: H,
                 cam: { yaw: cam.yaw, pitch: cam.pitch, roll: cam.roll, y: cam.y, lift: cam.lift } };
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
        ball.x = a.x; ball.y = a.y; ball.vx = 0; ball.vy = 0; ball.air = false;
        fill(); placeCam(0, true); trim();
        return true;
      },
      /* For the browser tests: crash now. */
      crashNow: function (kind) { crash(kind === "fall" ? "fall" : "block"); },
      /* For the browser tests: the ball's next obstacles, and how each row falls and tilts. */
      look: function (n) {
        var out = [], bi = Math.floor(ball.z / ROW);
        for (var i = bi; i < bi + (n || 20); i++) {
          var r = rowAt(i);
          if (!r) continue;
          out.push({ i: i, x: (r.x0 + r.x1) / 2, y: (r.y0 + r.y1) / 2, g: (r.y1 - r.y0) / ROW, k: (r.k0 + r.k1) / 2,
                     t: r.t.map(function (x) { return x ? 1 : 0; }).join(""),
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
