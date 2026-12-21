/* Code Blaster: the scene, the coder and the targets.

   A coder with a code blaster stands at the left of a neon scene and
   targets fly in from the right: bugs, glitch cubes, drones, viruses,
   phishing emails and more, each with an answer plate under it. A shot is
   a symbol of code that flies from the blaster to its target: a right
   answer bursts the target, a wrong one bounces off. A boss ends each
   level, one big target behind a shield of two parts. Each level has its
   own scene and its own targets, chosen by the lesson's topic (LOOKS). The
   higher the threat, the faster the targets drift, and from a threat of 3
   they swap places now and then. Three right answers in a row and the
   coder's kit glows neon: overdrive.

   This file knows nothing about questions. stretch.js tells the world which
   level to show and when a wave or a boss comes, gives it the answer plates
   (buttons) to carry under the targets, says which target to shoot and
   whether the shot is right, and hears back when the targets are ready.

   The pictures (ART) are the coder, the same coder in neon, a sheet of
   three targets (a bug, a glitch cube and a target coin) and the neon city.
   The other scenes and targets are drawn here.

   window.MskCodeBlaster.world(canvas, cfg) starts a run; see the API at the
   end of world(). */
(function () {
  "use strict";

  var ART = {
    hero: "/assets/img/code-blaster-hero.webp",
    neon: "/assets/img/code-blaster-hero-neon.webp",
    sprites: "/assets/img/code-blaster-sprites.webp",
    city: "/assets/img/code-blaster-city.jpg"
  };
  var HERO_ASPECT = 582 / 800;      // the coder's pictures, width over height
  var MUZZLE = [0.975, 0.142];      // the blaster's muzzle, as a share of the picture
  var CELL = 256;                   // one square of the sheet of targets
  var FONT = "Poppins, Inter, sans-serif";
  var MONO = "'JetBrains Mono', ui-monospace, Menlo, Consolas, monospace";
  var GLYPHS = ["{}", "</>", ";", "()", "[]", "#", "&&", "==", "//", "<>"];
  var IN_S = 0.6, OUT_S = 0.45;     // how long targets take to fly in and away
  var DRIFT = [0, 0.35, 0.6, 0.9, 1.15, 1.4];       // how far targets drift, by threat
  var SHUFFLE = [0, 0, 0, 3.6, 2.9, 2.3];           // seconds between swaps, from a threat of 3

  /* Each topic's three levels: the scene, the target, the level's name and
     what its targets are called. */
  var LOOKS = {
    code: [["city", "bug", "Bug Swarm", "bugs"], ["circuit", "cube", "Glitch Storm", "glitch cubes"],
           ["vault", "drone", "Drone Raid", "drones"]],
    hw: [["circuit", "chip", "Overheat", "overheating chips"], ["city", "cube", "Glitch Storm", "glitch cubes"],
         ["vault", "bug", "Bug Swarm", "bugs"]],
    data: [["storm", "byte", "Byte Storm", "runaway bytes"], ["grid", "coin", "Target Range", "targets"],
           ["city", "cube", "Glitch Storm", "glitch cubes"]],
    net: [["grid", "virus", "Virus Attack", "viruses"], ["city", "mail", "Spam Flood", "spam emails"],
          ["vault", "bug", "Bug Swarm", "bugs"]],
    safe: [["city", "popup", "Popup Panic", "popups"], ["grid", "mail", "Phishing Trip", "phishing emails"],
           ["storm", "cube", "Malware Storm", "malware cubes"]],
    media: [["studio", "reel", "Reel Runaway", "runaway film reels"], ["city", "cube", "Glitch Storm", "glitch cubes"],
            ["storm", "coin", "Target Range", "targets"]]
  };
  // the colours a target bursts into
  var PAL = {
    bug: ["#EF4444", "#FCA5A5", "#FDE047"], cube: ["#A855F7", "#E9D5FF", "#60A5FA"], coin: ["#F59E0B", "#FDE68A", "#FB923C"],
    drone: ["#22D3EE", "#E2E8F0", "#F87171"], chip: ["#F97316", "#FDE047", "#FCA5A5"], byte: ["#22D3EE", "#A5F3FC", "#ECFEFF"],
    virus: ["#84CC16", "#D9F99D", "#BEF264"], mail: ["#F8FAFC", "#F43F5E", "#FDA4AF"], popup: ["#FACC15", "#F43F5E", "#FEF08A"],
    reel: ["#CBD5E1", "#F59E0B", "#FDE68A"]
  };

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
  function lerp(a, b, f) { return a + (b - a) * f; }
  function frac(x) { return x - Math.floor(x); }
  function easeOut(f) { return 1 - Math.pow(1 - f, 3); }
  function easeIn(f) { return f * f * f; }
  function easeBack(f) { var c = 1.5; f -= 1; return 1 + (c + 1) * f * f * f + c * f * f; }
  function hex(h) { return [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)]; }
  function rgba(c, a) { return "rgba(" + c[0] + "," + c[1] + "," + c[2] + "," + a + ")"; }
  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  /* The pictures, loaded once and shared by every run on the page. */
  var IMG = {};
  function load(key) {
    if (!IMG[key]) {
      var im = new Image();
      im.decoding = "async";
      im.src = ART[key];
      IMG[key] = im;
    }
    return IMG[key];
  }
  function preload() { Object.keys(ART).forEach(load); }
  function ready(im) { return !!(im && im.complete && im.naturalWidth); }

  /* A soft round glow of one colour, drawn once and stamped wherever light
     is needed: far cheaper than a shadow blur. */
  var GLOW = {};
  function glow(colour) {
    if (GLOW[colour]) return GLOW[colour];
    var c = document.createElement("canvas"), s = 64, col = hex(colour);
    c.width = c.height = s;
    var g = c.getContext("2d"), grd = g.createRadialGradient(s / 2, s / 2, 0, s / 2, s / 2, s / 2);
    grd.addColorStop(0, rgba(col, 1));
    grd.addColorStop(0.3, rgba(col, 0.45));
    grd.addColorStop(1, rgba(col, 0));
    g.fillStyle = grd;
    g.fillRect(0, 0, s, s);
    GLOW[colour] = c;
    return c;
  }
  function drawGlow(ctx, colour, x, y, size, alpha) {
    if (alpha <= 0 || size <= 0) return;
    var op = ctx.globalCompositeOperation, a = ctx.globalAlpha;
    ctx.globalCompositeOperation = "lighter";
    ctx.globalAlpha = a * Math.min(1, alpha);
    ctx.drawImage(glow(colour), x - size / 2, y - size / 2, size, size);
    ctx.globalCompositeOperation = op;
    ctx.globalAlpha = a;
  }
  /* A digit drawn once, for the binary rain. */
  var BITS = {};
  function bit(ch, colour) {
    var key = ch + colour;
    if (BITS[key]) return BITS[key];
    var c = document.createElement("canvas");
    c.width = 20; c.height = 24;
    var g = c.getContext("2d");
    g.font = "700 18px " + MONO;
    g.textAlign = "center";
    g.textBaseline = "middle";
    g.fillStyle = colour;
    g.fillText(ch, 10, 12);
    BITS[key] = c;
    return c;
  }
  /* The point d along a path of straight lines. */
  function along(pts, d) {
    for (var k = 1; k < pts.length; k++) {
      var a = pts[k - 1], b = pts[k], len = Math.abs(b[0] - a[0]) + Math.abs(b[1] - a[1]);
      if (d <= len || k === pts.length - 1) {
        var f = len ? clamp(d / len, 0, 1) : 0;
        return [lerp(a[0], b[0], f), lerp(a[1], b[1], f)];
      }
      d -= len;
    }
    return pts[0];
  }
  function ridge(rnd, n) {
    var out = [];
    for (var i = 0; i <= n; i++) out.push(0.3 + rnd() * 0.7);
    return out;
  }
  function drawRidge(ctx, pts, W, base, height, fill, rim) {
    ctx.beginPath();
    ctx.moveTo(0, base);
    pts.forEach(function (h, i) { ctx.lineTo(i / (pts.length - 1) * W, base - h * height); });
    ctx.lineTo(W, base);
    ctx.closePath();
    ctx.fillStyle = fill;
    ctx.fill();
    ctx.beginPath();
    pts.forEach(function (h, i) {
      var x = i / (pts.length - 1) * W, y = base - h * height;
      if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y);
    });
    ctx.strokeStyle = rim;
    ctx.lineWidth = 1.5;
    ctx.stroke();
  }
  function spot(ctx, x, y, a, W, H, colour) {
    var L = Math.sqrt(W * W + H * H) * 0.95, sp = 0.2, c = hex(colour);
    var g = ctx.createRadialGradient(x, y, 0, x, y, L);
    g.addColorStop(0, rgba(c, 0.3));
    g.addColorStop(0.55, rgba(c, 0.07));
    g.addColorStop(1, rgba(c, 0));
    ctx.save();
    ctx.globalCompositeOperation = "lighter";
    ctx.beginPath();
    ctx.moveTo(x, y);
    ctx.lineTo(x + Math.cos(a - sp) * L, y + Math.sin(a - sp) * L);
    ctx.lineTo(x + Math.cos(a + sp) * L, y + Math.sin(a + sp) * L);
    ctx.closePath();
    ctx.fillStyle = g;
    ctx.fill();
    ctx.restore();
  }
  function film(ctx, W, y, h, off) {
    ctx.fillStyle = "#070503";
    ctx.fillRect(0, y, W, h);
    ctx.fillStyle = "rgba(253,230,138,.24)";
    var gap = h * 1.15, hw = h * 0.46, hh = h * 0.44, o = ((off % gap) + gap) % gap;
    for (var x = -gap + o; x < W + gap; x += gap) {
      roundRect(ctx, x, y + (h - hh) / 2, hw, hh, Math.min(3, hh / 3));
      ctx.fill();
    }
  }

  /* ------------------------------------------------------------- scenes
     Each scene builds what it needs from a seed, paints what stays still
     once into a cached canvas (base), and paints what moves every frame
     (live). A is the scene's opacity while one scene fades into the next. */
  var SCENES = {
    /* The neon city: the supplied picture, a little darker at the top and
       bottom so answer plates read clearly, with motes of light rising. */
    city: {
      build: function (s, W, H, rnd) {
        s.motes = [];
        for (var i = 0; i < 26; i++) {
          s.motes.push({ x: rnd(), y: rnd(), v: 0.012 + rnd() * 0.03, z: 5 + rnd() * 12, c: rnd() < 0.7 ? "#22D3EE" : "#A78BFA", p: rnd() * 6.3 });
        }
      },
      base: function (ctx, s, W, H) {
        var im = load("city");
        s.img = ready(im);
        if (s.img) {
          var sc = Math.max(W / im.naturalWidth, H / im.naturalHeight), iw = im.naturalWidth * sc, ih = im.naturalHeight * sc;
          ctx.drawImage(im, (W - iw) / 2, (H - ih) * 0.6, iw, ih);
        } else {
          var g = ctx.createLinearGradient(0, 0, 0, H);
          g.addColorStop(0, "#0B1730");
          g.addColorStop(1, "#04070F");
          ctx.fillStyle = g;
          ctx.fillRect(0, 0, W, H);
        }
        var v = ctx.createLinearGradient(0, 0, 0, H);
        v.addColorStop(0, "rgba(2,6,23,.5)");
        v.addColorStop(0.35, "rgba(2,6,23,.16)");
        v.addColorStop(0.7, "rgba(2,6,23,.2)");
        v.addColorStop(1, "rgba(2,6,23,.6)");
        ctx.fillStyle = v;
        ctx.fillRect(0, 0, W, H);
      },
      stale: function (s) { return !s.img && ready(load("city")); },
      live: function (ctx, s, W, H, t, calm) {
        s.motes.forEach(function (m) {
          var y = frac(m.y - t * m.v * (calm ? 0.3 : 1)) * (H + 20) - 10, x = m.x * W + Math.sin(t * 0.6 + m.p) * 6;
          drawGlow(ctx, m.c, x, y, m.z, 0.6);
        });
      }
    },

    /* A circuit board: traces and chips in the dark, with pulses of light
       running along the traces. */
    circuit: {
      build: function (s, W, H, rnd) {
        var step = Math.max(18, Math.round(Math.min(W, H) / 22));
        s.step = step;
        s.traces = [];
        var n = Math.round(W * H / 7000);
        for (var i = 0; i < n; i++) {
          var x = Math.round(rnd() * W / step) * step, y = Math.round(rnd() * H / step) * step, pts = [[x, y]], dir = rnd() < 0.5 ? 0 : 1;
          var segs = 2 + Math.floor(rnd() * 4), len = 0;
          for (var k = 0; k < segs; k++) {
            var d = (2 + Math.floor(rnd() * 5)) * step * (rnd() < 0.5 ? -1 : 1);
            if (dir === 0) x += d; else y += d;
            pts.push([x, y]);
            len += Math.abs(d);
            dir = 1 - dir;
          }
          s.traces.push({ pts: pts, len: len, sp: 0.05 + rnd() * 0.09, off: rnd(), lit: rnd() < 0.45 });
        }
        s.chips = [];
        for (i = 0; i < 4; i++) {
          s.chips.push({ x: rnd() * W * 0.9, y: rnd() * H * 0.9, w: step * (3 + Math.floor(rnd() * 3)), h: step * (2 + Math.floor(rnd() * 3)) });
        }
      },
      base: function (ctx, s, W, H) {
        var g = ctx.createLinearGradient(0, 0, 0, H);
        g.addColorStop(0, "#04261F");
        g.addColorStop(1, "#010C0A");
        ctx.fillStyle = g;
        ctx.fillRect(0, 0, W, H);
        var r = ctx.createRadialGradient(W * 0.68, H * 0.42, 0, W * 0.68, H * 0.42, Math.max(W, H) * 0.7);
        r.addColorStop(0, "rgba(16,185,129,.16)");
        r.addColorStop(1, "rgba(16,185,129,0)");
        ctx.fillStyle = r;
        ctx.fillRect(0, 0, W, H);
        ctx.fillStyle = "rgba(45,212,191,.1)";
        for (var y = s.step / 2; y < H; y += s.step) for (var x = s.step / 2; x < W; x += s.step) ctx.fillRect(x - 1, y - 1, 2, 2);
        s.chips.forEach(function (c) {
          ctx.fillStyle = "rgba(20,184,166,.3)";
          for (var k = 6; k < c.w - 4; k += 8) { ctx.fillRect(c.x + k, c.y - 6, 3, 6); ctx.fillRect(c.x + k, c.y + c.h, 3, 6); }
          for (k = 6; k < c.h - 4; k += 8) { ctx.fillRect(c.x - 6, c.y + k, 6, 3); ctx.fillRect(c.x + c.w, c.y + k, 6, 3); }
          roundRect(ctx, c.x, c.y, c.w, c.h, 5);
          ctx.fillStyle = "#052A23";
          ctx.fill();
          ctx.strokeStyle = "rgba(45,212,191,.35)";
          ctx.lineWidth = 1.5;
          ctx.stroke();
          roundRect(ctx, c.x + c.w * 0.3, c.y + c.h * 0.3, c.w * 0.4, c.h * 0.4, 3);
          ctx.strokeStyle = "rgba(45,212,191,.22)";
          ctx.stroke();
        });
        ctx.lineCap = "round";
        ctx.lineJoin = "round";
        s.traces.forEach(function (tr) {
          ctx.beginPath();
          tr.pts.forEach(function (p, k) { if (k) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); });
          ctx.strokeStyle = tr.lit ? "rgba(45,212,191,.42)" : "rgba(20,184,166,.2)";
          ctx.lineWidth = tr.lit ? 2.2 : 1.6;
          ctx.stroke();
          [tr.pts[0], tr.pts[tr.pts.length - 1]].forEach(function (p) {
            ctx.beginPath();
            ctx.arc(p[0], p[1], 3.6, 0, Math.PI * 2);
            ctx.fillStyle = "#03201B";
            ctx.fill();
            ctx.strokeStyle = tr.lit ? "rgba(94,234,212,.6)" : "rgba(45,212,191,.3)";
            ctx.lineWidth = 1.4;
            ctx.stroke();
          });
        });
      },
      live: function (ctx, s, W, H, t, calm) {
        s.traces.forEach(function (tr) {
          if (!tr.lit) return;
          var p = along(tr.pts, frac(tr.off + t * tr.sp * (calm ? 0.4 : 1)) * tr.len);
          drawGlow(ctx, "#5EEAD4", p[0], p[1], 22, 0.9);
        });
      }
    },

    /* A vault: a great round door with a lock ring that turns, and lights
       round it that glow red and blink when the threat is high. */
    vault: {
      build: function (s, W, H, rnd) {
        s.cx = W * 0.66;
        s.cy = H * 0.44;
        s.R = Math.min(W, H) * 0.46;
        s.lights = [];
        for (var i = 0; i < 10; i++) s.lights.push({ a: i / 10 * Math.PI * 2, p: rnd() * 6.3 });
      },
      base: function (ctx, s, W, H) {
        var g = ctx.createLinearGradient(0, 0, 0, H);
        g.addColorStop(0, "#0C1628");
        g.addColorStop(0.72, "#070D19");
        g.addColorStop(1, "#03060C");
        ctx.fillStyle = g;
        ctx.fillRect(0, 0, W, H);
        var fy = H * 0.8, pw = Math.max(60, W / 9);
        ctx.strokeStyle = "rgba(96,165,250,.07)";
        ctx.lineWidth = 1;
        for (var x = 0; x < W; x += pw) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, fy); ctx.stroke(); }
        ctx.fillStyle = "#050A14";
        ctx.fillRect(0, fy, W, H - fy);
        ctx.strokeStyle = "rgba(96,165,250,.12)";
        for (var k = -8; k <= 8; k++) { ctx.beginPath(); ctx.moveTo(s.cx + k * W * 0.02, fy); ctx.lineTo(s.cx + k * W * 0.16, H); ctx.stroke(); }
        ctx.strokeStyle = "rgba(96,165,250,.2)";
        ctx.beginPath(); ctx.moveTo(0, fy); ctx.lineTo(W, fy); ctx.stroke();
        var R = s.R, cx = s.cx, cy = s.cy;
        var d = ctx.createRadialGradient(cx - R * 0.2, cy - R * 0.25, R * 0.1, cx, cy, R);
        d.addColorStop(0, "#1B2C47");
        d.addColorStop(1, "#0B1424");
        ctx.beginPath();
        ctx.arc(cx, cy, R, 0, Math.PI * 2);
        ctx.fillStyle = d;
        ctx.fill();
        ctx.lineWidth = R * 0.035;
        ctx.strokeStyle = "#2B4468";
        ctx.stroke();
        for (var b = 0; b < 18; b++) {
          var a = b / 18 * Math.PI * 2;
          ctx.beginPath();
          ctx.arc(cx + Math.cos(a) * R * 0.9, cy + Math.sin(a) * R * 0.9, R * 0.028, 0, Math.PI * 2);
          ctx.fillStyle = "#33507A";
          ctx.fill();
        }
        ctx.beginPath();
        ctx.arc(cx, cy, R * 0.68, 0, Math.PI * 2);
        ctx.lineWidth = R * 0.05;
        ctx.strokeStyle = "#17283F";
        ctx.stroke();
        ctx.beginPath();
        ctx.arc(cx, cy, R * 0.2, 0, Math.PI * 2);
        ctx.fillStyle = "#132238";
        ctx.fill();
        ctx.lineWidth = R * 0.02;
        ctx.strokeStyle = "#3E6496";
        ctx.stroke();
      },
      live: function (ctx, s, W, H, t, calm, threat) {
        var R = s.R, cx = s.cx, cy = s.cy, spin = t * (calm ? 0.05 : 0.18), k;
        ctx.lineWidth = R * 0.045;
        ctx.lineCap = "butt";
        for (k = 0; k < 12; k++) {
          var a0 = spin + k / 12 * Math.PI * 2;
          ctx.beginPath();
          ctx.arc(cx, cy, R * 0.8, a0, a0 + Math.PI / 10);
          ctx.strokeStyle = k % 3 ? "rgba(56,189,248,.16)" : "rgba(56,189,248,.34)";
          ctx.stroke();
        }
        ctx.lineWidth = R * 0.035;
        ctx.lineCap = "round";
        ctx.strokeStyle = "rgba(125,211,252,.28)";
        for (k = 0; k < 3; k++) {
          var a = -spin * 0.7 + k / 3 * Math.PI * 2;
          ctx.beginPath();
          ctx.moveTo(cx + Math.cos(a) * R * 0.2, cy + Math.sin(a) * R * 0.2);
          ctx.lineTo(cx + Math.cos(a) * R * 0.5, cy + Math.sin(a) * R * 0.5);
          ctx.stroke();
        }
        var hot = threat >= 3;
        s.lights.forEach(function (l) {
          var on = hot ? (calm ? 0.9 : 0.4 + 0.6 * Math.abs(Math.sin(t * 4 + l.p))) : 0.5 + 0.3 * Math.sin(t * 1.5 + l.p);
          drawGlow(ctx, hot ? "#F87171" : "#38BDF8", cx + Math.cos(l.a) * R * 1.06, cy + Math.sin(l.a) * R * 1.06, 18, on);
        });
      }
    },

    /* A neon horizon: a banded sun going down behind the hills and a grid
       floor running towards the coder. */
    grid: {
      build: function (s, W, H, rnd) {
        s.hz = H * 0.58;
        s.stars = [];
        for (var i = 0; i < 60; i++) s.stars.push({ x: rnd() * W, y: rnd() * s.hz * 0.85, r: 0.8 + rnd() * 1.4, p: rnd() * 6.3 });
        s.m1 = ridge(rnd, 9);
        s.m2 = ridge(rnd, 14);
      },
      base: function (ctx, s, W, H) {
        var hz = s.hz, g = ctx.createLinearGradient(0, 0, 0, hz);
        g.addColorStop(0, "#0B0220");
        g.addColorStop(0.6, "#2A0845");
        g.addColorStop(1, "#7A1468");
        ctx.fillStyle = g;
        ctx.fillRect(0, 0, W, hz);
        var sr = Math.min(W, H) * 0.22, sx = W * 0.64, sy = hz - sr * 0.62;
        ctx.save();
        ctx.beginPath();
        ctx.rect(0, 0, W, hz);
        ctx.clip();
        var sg = ctx.createLinearGradient(0, sy - sr, 0, sy + sr);
        sg.addColorStop(0, "#FDE68A");
        sg.addColorStop(0.5, "#FB7185");
        sg.addColorStop(1, "#C026D3");
        ctx.beginPath();
        ctx.arc(sx, sy, sr, 0, Math.PI * 2);
        ctx.fillStyle = sg;
        ctx.fill();
        ctx.fillStyle = "#3D0A55";
        for (var k = 0; k < 6; k++) ctx.fillRect(sx - sr, sy + sr * (0.08 + k * 0.16), sr * 2, sr * (0.03 + k * 0.017));
        ctx.restore();
        drawRidge(ctx, s.m2, W, hz, H * 0.1, "#24073F", "rgba(255,46,154,.25)");
        drawRidge(ctx, s.m1, W, hz, H * 0.06, "#14052A", "rgba(34,211,238,.35)");
        var f = ctx.createLinearGradient(0, hz, 0, H);
        f.addColorStop(0, "#1A0530");
        f.addColorStop(1, "#05010C");
        ctx.fillStyle = f;
        ctx.fillRect(0, hz, W, H - hz);
        ctx.strokeStyle = "rgba(255,46,154,.42)";
        ctx.lineWidth = 1.4;
        var vx = W * 0.6;
        for (k = -16; k <= 16; k++) { ctx.beginPath(); ctx.moveTo(vx + k * W * 0.012, hz); ctx.lineTo(vx + k * W * 0.11, H); ctx.stroke(); }
        var hg = ctx.createLinearGradient(0, hz - 30, 0, hz + 30);
        hg.addColorStop(0, "rgba(255,46,154,0)");
        hg.addColorStop(0.5, "rgba(255,46,154,.5)");
        hg.addColorStop(1, "rgba(255,46,154,0)");
        ctx.fillStyle = hg;
        ctx.fillRect(0, hz - 30, W, 60);
      },
      live: function (ctx, s, W, H, t, calm, threat, A) {
        var hz = s.hz, depth = H - hz, sp = calm ? 0.06 : 0.4;
        ctx.strokeStyle = "#FF2E9A";
        ctx.lineWidth = 1.2;
        for (var k = 0; k < 14; k++) {
          var z = frac((k + t * sp) / 14), y = hz + depth * Math.pow(z, 2.4);
          ctx.globalAlpha = A * (0.12 + 0.45 * z);
          ctx.beginPath();
          ctx.moveTo(0, y);
          ctx.lineTo(W, y);
          ctx.stroke();
        }
        ctx.fillStyle = "#fff";
        s.stars.forEach(function (st) {
          ctx.globalAlpha = A * (0.35 + 0.3 * Math.sin(t * 1.3 + st.p));
          ctx.fillRect(st.x, st.y, st.r, st.r);
        });
        ctx.globalAlpha = A;
      }
    },

    /* A film studio: a curtain, two spotlights sweeping the stage, dust in
       the light and film running along the top and the bottom. */
    studio: {
      build: function (s, W, H, rnd) {
        s.dust = [];
        for (var i = 0; i < 40; i++) s.dust.push({ x: rnd(), y: rnd(), v: 0.004 + rnd() * 0.01, p: rnd() * 6.3, z: 1 + rnd() * 1.6 });
      },
      base: function (ctx, s, W, H) {
        var g = ctx.createRadialGradient(W * 0.6, H * 0.36, 0, W * 0.6, H * 0.36, Math.max(W, H) * 0.8);
        g.addColorStop(0, "#2A1A0F");
        g.addColorStop(0.5, "#120A05");
        g.addColorStop(1, "#050302");
        ctx.fillStyle = g;
        ctx.fillRect(0, 0, W, H);
        var fw = Math.max(26, W / 26), fy = H * 0.82;
        for (var x = 0; x < W; x += fw) {
          var c = ctx.createLinearGradient(x, 0, x + fw, 0);
          c.addColorStop(0, "rgba(60,10,14,0)");
          c.addColorStop(0.5, "rgba(130,22,30,.24)");
          c.addColorStop(1, "rgba(60,10,14,0)");
          ctx.fillStyle = c;
          ctx.fillRect(x, 0, fw, fy);
        }
        var f = ctx.createLinearGradient(0, fy, 0, H);
        f.addColorStop(0, "#2B1A0C");
        f.addColorStop(1, "#0D0804");
        ctx.fillStyle = f;
        ctx.fillRect(0, fy, W, H - fy);
        ctx.strokeStyle = "rgba(251,191,36,.16)";
        ctx.lineWidth = 1;
        for (var k = 1; k < 5; k++) {
          var y = fy + (H - fy) * k / 5;
          ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke();
        }
      },
      live: function (ctx, s, W, H, t, calm) {
        var sw = calm ? 0 : Math.sin(t * 0.45) * 0.2, h = Math.max(14, H * 0.055);
        spot(ctx, W * 0.2, -10, 1.15 + sw, W, H, "#FDE68A");
        spot(ctx, W * 0.92, -10, Math.PI - 1.1 - sw * 0.8, W, H, "#FBCFE8");
        ctx.fillStyle = "rgba(253,230,138,.4)";
        s.dust.forEach(function (d) {
          var y = frac(d.y + t * d.v) * H, x = d.x * W + Math.sin(t * 0.5 + d.p) * 10;
          ctx.fillRect(x, y, d.z, d.z);
        });
        film(ctx, W, 0, h, calm ? 0 : t * 40);
        film(ctx, W, H - h, h, calm ? 0 : -t * 40);
      }
    },

    /* A data storm: purple clouds, rain of binary and, now and then, a fork
       of lightning. */
    storm: {
      build: function (s, W, H, rnd) {
        s.cols = [];
        for (var x = 10; x < W; x += 24) {
          s.cols.push({ x: x, v: 40 + rnd() * 90, o: rnd() * H, n: 3 + Math.floor(rnd() * 6), seed: Math.floor(rnd() * 1000) });
        }
        s.clouds = [];
        for (var i = 0; i < 9; i++) s.clouds.push({ x: rnd() * W, y: rnd() * H * 0.45, r: Math.min(W, H) * (0.18 + rnd() * 0.25) });
        s.period = 5 + rnd() * 3;
        s.boltSeed = Math.floor(rnd() * 1e6);
      },
      base: function (ctx, s, W, H) {
        var g = ctx.createLinearGradient(0, 0, 0, H);
        g.addColorStop(0, "#1A0633");
        g.addColorStop(0.6, "#0C0320");
        g.addColorStop(1, "#05010D");
        ctx.fillStyle = g;
        ctx.fillRect(0, 0, W, H);
        s.clouds.forEach(function (c) {
          var r = ctx.createRadialGradient(c.x, c.y, 0, c.x, c.y, c.r);
          r.addColorStop(0, "rgba(91,33,182,.3)");
          r.addColorStop(1, "rgba(91,33,182,0)");
          ctx.fillStyle = r;
          ctx.fillRect(c.x - c.r, c.y - c.r, c.r * 2, c.r * 2);
        });
      },
      live: function (ctx, s, W, H, t, calm, threat, A) {
        var head = bit("1", "#F3E8FF"), loop = H + 200;
        s.cols.forEach(function (c) {
          var y0 = ((c.o + t * c.v * (calm ? 0.25 : 1)) % loop) - 40;
          for (var k = 0; k < c.n; k++) {
            var y = y0 - k * 20;
            if (y < -24 || y > H + 4) continue;
            var one = (c.seed + k * 7 + Math.floor(t * 2.5 + k)) % 2;
            ctx.globalAlpha = A * (k ? 0.5 - k * 0.05 : 0.8);
            ctx.drawImage(k ? bit(one ? "1" : "0", "#A855F7") : head, c.x - 10, y - 12);
          }
        });
        ctx.globalAlpha = A;
        if (calm) return;
        var ph = frac(t / s.period);
        if (ph < 0.06) {
          var a = 1 - ph / 0.06;
          ctx.fillStyle = "rgba(216,180,254," + (0.14 * a).toFixed(3) + ")";
          ctx.fillRect(0, 0, W, H);
          var r = rng(s.boltSeed + Math.floor(t / s.period)), x = W * (0.45 + r() * 0.5), y = 0;
          ctx.beginPath();
          ctx.moveTo(x, y);
          while (y < H * 0.55) { x += (r() - 0.5) * 40; y += 16 + r() * 26; ctx.lineTo(x, y); }
          ctx.strokeStyle = "rgba(243,232,255," + (0.9 * a).toFixed(3) + ")";
          ctx.lineWidth = 2.2;
          ctx.stroke();
        }
      }
    }
  };

  /* ------------------------------------------------------------ targets
     Each target is drawn round the point 0, 0, about r across from its
     middle to its edge, at time t; ph keeps targets of one kind out of
     step with each other. */
  function sheet(k, fall, motion) {
    return function (ctx, r, t, ph, calm) {
      var im = load("sprites");
      if (motion && !calm) motion(ctx, t, ph);
      if (!ready(im)) {
        ctx.beginPath();
        ctx.arc(0, 0, r * 0.8, 0, Math.PI * 2);
        ctx.fillStyle = fall;
        ctx.fill();
        return;
      }
      var s = r * 2.3;
      ctx.drawImage(im, k * CELL, 0, CELL, CELL, -s / 2, -s / 2, s, s);
    };
  }
  var TARGETS = {
    bug: sheet(0, "#DC2626", function (ctx, t, ph) { ctx.rotate(Math.sin(t * 6 + ph) * 0.06); }),
    cube: sheet(1, "#9333EA", function (ctx, t, ph) {
      var s = 1 + Math.sin(t * 3 + ph) * 0.03;
      ctx.rotate(Math.sin(t * 1.4 + ph) * 0.1);
      ctx.scale(s, s);
    }),
    coin: sheet(2, "#EA580C", function (ctx, t, ph) { ctx.scale(0.42 + 0.58 * Math.abs(Math.cos(t * 1.5 + ph)), 1); }),

    drone: function (ctx, r, t, ph, calm) {
      ctx.translate(0, calm ? 0 : Math.sin(t * 3 + ph) * r * 0.05);
      drawGlow(ctx, "#22D3EE", 0, r * 0.55, r * 1.6, 0.35);
      var arms = [[-0.78, -0.4], [0.78, -0.4], [-0.78, 0.4], [0.78, 0.4]];
      ctx.lineCap = "round";
      ctx.strokeStyle = "#64748B";
      ctx.lineWidth = r * 0.1;
      arms.forEach(function (a) { ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(a[0] * r, a[1] * r * 0.8); ctx.stroke(); });
      arms.forEach(function (a, k) {
        var x = a[0] * r, y = a[1] * r * 0.8 - r * 0.12, w = Math.cos(calm ? 0.6 : t * 30 + k) * r * 0.34;
        ctx.fillStyle = "rgba(203,213,225,.35)";
        ctx.beginPath();
        ctx.ellipse(x, y, r * 0.36, r * 0.07, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = "rgba(226,232,240,.85)";
        ctx.lineWidth = r * 0.045;
        ctx.beginPath(); ctx.moveTo(x - w, y); ctx.lineTo(x + w, y); ctx.stroke();
        ctx.fillStyle = "#334155";
        ctx.beginPath(); ctx.arc(x, y + r * 0.04, r * 0.07, 0, Math.PI * 2); ctx.fill();
      });
      var g = ctx.createLinearGradient(0, -r * 0.35, 0, r * 0.35);
      g.addColorStop(0, "#475569");
      g.addColorStop(1, "#0F172A");
      ctx.beginPath();
      ctx.ellipse(0, 0, r * 0.52, r * 0.34, 0, 0, Math.PI * 2);
      ctx.fillStyle = g;
      ctx.fill();
      ctx.lineWidth = r * 0.045;
      ctx.strokeStyle = "#22D3EE";
      ctx.stroke();
      drawGlow(ctx, "#EF4444", 0, r * 0.05, r * 0.8, calm ? 0.6 : 0.6 + 0.4 * Math.sin(t * 4 + ph));
      ctx.beginPath(); ctx.arc(0, r * 0.05, r * 0.15, 0, Math.PI * 2); ctx.fillStyle = "#DC2626"; ctx.fill();
      ctx.beginPath(); ctx.arc(-r * 0.05, 0, r * 0.045, 0, Math.PI * 2); ctx.fillStyle = "#FEE2E2"; ctx.fill();
    },

    chip: function (ctx, r, t, ph, calm) {
      var heat = calm ? 0.8 : 0.6 + 0.4 * Math.sin(t * 3 + ph), s = r * 0.62, k, A = ctx.globalAlpha;
      drawGlow(ctx, "#F97316", 0, 0, r * 2.6, 0.45 * heat);
      ctx.fillStyle = "#CA8A04";
      for (k = 0; k < 5; k++) {
        var o = -s + s * 2 * (k + 0.5) / 5 - r * 0.04;
        ctx.fillRect(o, -s - r * 0.2, r * 0.08, r * 0.2);
        ctx.fillRect(o, s, r * 0.08, r * 0.2);
        ctx.fillRect(-s - r * 0.2, o, r * 0.2, r * 0.08);
        ctx.fillRect(s, o, r * 0.2, r * 0.08);
      }
      roundRect(ctx, -s, -s, s * 2, s * 2, r * 0.1);
      ctx.fillStyle = "#111827";
      ctx.fill();
      ctx.lineWidth = r * 0.05;
      ctx.strokeStyle = "#F97316";
      ctx.stroke();
      var d = ctx.createRadialGradient(0, 0, 0, 0, 0, s * 0.7);
      d.addColorStop(0, "rgba(253,224,71," + heat.toFixed(3) + ")");
      d.addColorStop(1, "rgba(234,88,12,.85)");
      roundRect(ctx, -s * 0.55, -s * 0.55, s * 1.1, s * 1.1, r * 0.06);
      ctx.fillStyle = d;
      ctx.fill();
      ctx.strokeStyle = "rgba(124,45,18,.8)";
      ctx.lineWidth = r * 0.035;
      ctx.beginPath();
      ctx.moveTo(-s * 0.35, -s * 0.2); ctx.lineTo(0, -s * 0.2); ctx.lineTo(0, s * 0.25); ctx.lineTo(s * 0.35, s * 0.25);
      ctx.moveTo(-s * 0.35, s * 0.3); ctx.lineTo(-s * 0.1, s * 0.3);
      ctx.stroke();
      if (calm) return;
      ctx.strokeStyle = "#FDBA74";
      ctx.lineWidth = r * 0.05;
      ctx.lineCap = "round";
      for (k = -1; k <= 1; k++) {
        var x = k * s * 0.55, f = frac(t * 0.9 + k * 0.33 + ph);
        ctx.globalAlpha = A * 0.6 * (1 - f);
        ctx.beginPath();
        for (var y = 0; y <= 1.001; y += 0.25) {
          var yy = -s - r * 0.25 - f * r * 0.5 - y * r * 0.4, xx = x + Math.sin(y * 6 + t * 6) * r * 0.06;
          if (y) ctx.lineTo(xx, yy); else ctx.moveTo(xx, yy);
        }
        ctx.stroke();
      }
      ctx.globalAlpha = A;
    },

    byte: function (ctx, r, t, ph, calm) {
      var s = r * 0.8, tick = calm ? 0 : Math.floor(t * 2.2 + ph * 3);
      drawGlow(ctx, "#22D3EE", 0, 0, r * 2.4, 0.4);
      roundRect(ctx, -s, -s * 0.8, s * 2, s * 1.6, r * 0.16);
      var g = ctx.createLinearGradient(0, -s, 0, s);
      g.addColorStop(0, "#0E7490");
      g.addColorStop(1, "#083344");
      ctx.fillStyle = g;
      ctx.fill();
      ctx.lineWidth = r * 0.06;
      ctx.strokeStyle = "#67E8F9";
      ctx.stroke();
      ctx.font = "800 " + Math.max(8, Math.round(r * 0.42)) + "px " + MONO;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      for (var k = 0; k < 8; k++) {
        var one = (k * 5 + tick * (k % 3 + 1) + Math.floor(ph * 10)) % 3;
        ctx.fillStyle = one ? "#ECFEFF" : "#67E8F9";
        ctx.fillText(one ? "1" : "0", -s + s * 2 * ((k % 4) + 0.5) / 4, (k < 4 ? -1 : 1) * s * 0.36);
      }
    },

    virus: function (ctx, r, t, ph, calm) {
      drawGlow(ctx, "#84CC16", 0, 0, r * 2.5, 0.4);
      ctx.save();
      ctx.rotate(calm ? ph : t * 0.7 + ph);
      ctx.strokeStyle = "#4D7C0F";
      ctx.lineWidth = r * 0.08;
      ctx.lineCap = "round";
      for (var k = 0; k < 10; k++) {
        var a = k / 10 * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), out = r * (0.88 + (calm ? 0 : 0.05 * Math.sin(t * 5 + k)));
        ctx.beginPath(); ctx.moveTo(c * r * 0.55, s * r * 0.55); ctx.lineTo(c * out, s * out); ctx.stroke();
        ctx.beginPath(); ctx.arc(c * out, s * out, r * 0.1, 0, Math.PI * 2); ctx.fillStyle = "#BEF264"; ctx.fill();
      }
      var g = ctx.createRadialGradient(-r * 0.2, -r * 0.25, r * 0.05, 0, 0, r * 0.66);
      g.addColorStop(0, "#D9F99D");
      g.addColorStop(0.5, "#84CC16");
      g.addColorStop(1, "#3F6212");
      ctx.beginPath();
      ctx.arc(0, 0, r * 0.64, 0, Math.PI * 2);
      ctx.fillStyle = g;
      ctx.fill();
      ctx.fillStyle = "rgba(63,98,18,.5)";
      [[0.32, -0.3, 0.1], [-0.36, 0.24, 0.09], [0.26, 0.38, 0.07]].forEach(function (p) {
        ctx.beginPath(); ctx.arc(p[0] * r, p[1] * r, p[2] * r, 0, Math.PI * 2); ctx.fill();
      });
      ctx.restore();
      // a cross face, which does not turn
      ctx.fillStyle = "#fff";
      [-1, 1].forEach(function (sd) { ctx.beginPath(); ctx.ellipse(sd * r * 0.2, -r * 0.04, r * 0.13, r * 0.1, 0, 0, Math.PI * 2); ctx.fill(); });
      ctx.fillStyle = "#1A2E05";
      [-1, 1].forEach(function (sd) { ctx.beginPath(); ctx.arc(sd * r * 0.17, -r * 0.02, r * 0.055, 0, Math.PI * 2); ctx.fill(); });
      ctx.strokeStyle = "#1A2E05";
      ctx.lineWidth = r * 0.06;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(-r * 0.34, -r * 0.24); ctx.lineTo(-r * 0.1, -r * 0.15);
      ctx.moveTo(r * 0.34, -r * 0.24); ctx.lineTo(r * 0.1, -r * 0.15);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(0, r * 0.34, r * 0.15, Math.PI * 1.15, Math.PI * 1.85);
      ctx.stroke();
    },

    mail: function (ctx, r, t, ph, calm) {
      var w = r * 0.85, h = r * 0.56;
      ctx.rotate(calm ? 0 : Math.sin(t * 2 + ph) * 0.08);
      drawGlow(ctx, "#F43F5E", 0, 0, r * 2.3, 0.3);
      // the line and hook it hangs from: phishing
      ctx.strokeStyle = "#E2E8F0";
      ctx.lineWidth = Math.max(1, r * 0.03);
      ctx.beginPath(); ctx.moveTo(r * 0.05, -h - r * 0.75); ctx.lineTo(r * 0.05, -h); ctx.stroke();
      roundRect(ctx, -w, -h, w * 2, h * 2, r * 0.1);
      ctx.fillStyle = "#F1F5F9";
      ctx.fill();
      ctx.lineWidth = r * 0.04;
      ctx.strokeStyle = "#94A3B8";
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(-w + r * 0.05, -h + r * 0.06); ctx.lineTo(0, r * 0.08); ctx.lineTo(w - r * 0.05, -h + r * 0.06);
      ctx.strokeStyle = "#CBD5E1";
      ctx.lineWidth = r * 0.06;
      ctx.stroke();
      ctx.strokeStyle = "#E11D48";
      ctx.lineWidth = r * 0.09;
      ctx.lineCap = "round";
      ctx.beginPath();
      ctx.moveTo(r * 0.05, -h - r * 0.05);
      ctx.lineTo(r * 0.05, h * 0.25);
      ctx.arc(-r * 0.15, h * 0.25, r * 0.2, 0, Math.PI * 0.95);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(-r * 0.35, h * 0.3); ctx.lineTo(-r * 0.27, h * 0.02);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(w * 0.9, -h * 0.92, r * 0.22, 0, Math.PI * 2);
      ctx.fillStyle = "#E11D48";
      ctx.fill();
      ctx.lineWidth = r * 0.04;
      ctx.strokeStyle = "#fff";
      ctx.stroke();
      ctx.fillStyle = "#fff";
      ctx.font = "900 " + Math.max(8, Math.round(r * 0.3)) + "px " + FONT;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText("!", w * 0.9, -h * 0.9);
    },

    popup: function (ctx, r, t, ph, calm) {
      var w = r * 0.9, h = r * 0.66, A = ctx.globalAlpha;
      ctx.rotate(calm ? 0 : Math.sin(t * 1.7 + ph) * 0.05);
      drawGlow(ctx, "#FACC15", 0, 0, r * 2.3, 0.3);
      roundRect(ctx, -w, -h, w * 2, h * 2, r * 0.1);
      ctx.fillStyle = "#1E293B";
      ctx.fill();
      ctx.save();
      ctx.clip();
      ctx.fillStyle = "#F43F5E";
      ctx.fillRect(-w, -h, w * 2, r * 0.3);
      ctx.restore();
      roundRect(ctx, -w, -h, w * 2, h * 2, r * 0.1);
      ctx.lineWidth = r * 0.05;
      ctx.strokeStyle = "#FACC15";
      ctx.stroke();
      var cx = w - r * 0.18, cy = -h + r * 0.15, q = r * 0.07;
      ctx.strokeStyle = "#fff";
      ctx.lineWidth = r * 0.05;
      ctx.lineCap = "round";
      ctx.beginPath(); ctx.moveTo(cx - q, cy - q); ctx.lineTo(cx + q, cy + q); ctx.moveTo(cx + q, cy - q); ctx.lineTo(cx - q, cy + q); ctx.stroke();
      ctx.fillStyle = "rgba(226,232,240,.5)";
      ctx.fillRect(w * 0.02, -h * 0.05, w * 0.72, r * 0.08);
      ctx.fillRect(w * 0.02, h * 0.22, w * 0.55, r * 0.08);
      roundRect(ctx, w * 0.3, h * 0.5, w * 0.5, r * 0.18, r * 0.05);
      ctx.fillStyle = "#22C55E";
      ctx.fill();
      ctx.globalAlpha = A * (calm ? 1 : 0.6 + 0.4 * Math.sin(t * 7 + ph));
      var tx = -w * 0.45, ty = h * 0.18, ts = r * 0.36;
      ctx.beginPath();
      ctx.moveTo(tx, ty - ts); ctx.lineTo(tx + ts * 0.95, ty + ts * 0.6); ctx.lineTo(tx - ts * 0.95, ty + ts * 0.6);
      ctx.closePath();
      ctx.fillStyle = "#FACC15";
      ctx.fill();
      ctx.globalAlpha = A;
      ctx.fillStyle = "#1E293B";
      ctx.font = "900 " + Math.max(8, Math.round(r * 0.34)) + "px " + FONT;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText("!", tx, ty + ts * 0.12);
    },

    reel: function (ctx, r, t, ph, calm) {
      drawGlow(ctx, "#F59E0B", 0, 0, r * 2.3, 0.28);
      ctx.fillStyle = "#1C1208";
      ctx.beginPath();
      ctx.moveTo(r * 0.3, r * 0.66);
      ctx.quadraticCurveTo(r * 1.0, r * 0.9, r * 1.02, r * 0.22);
      ctx.lineTo(r * 1.24, r * 0.28);
      ctx.quadraticCurveTo(r * 1.2, r * 1.06, r * 0.3, r * 0.92);
      ctx.closePath();
      ctx.fill();
      ctx.save();
      ctx.rotate(calm ? ph : t * 1.6 + ph);
      var g = ctx.createRadialGradient(-r * 0.2, -r * 0.2, r * 0.1, 0, 0, r * 0.8);
      g.addColorStop(0, "#F1F5F9");
      g.addColorStop(1, "#64748B");
      ctx.beginPath();
      ctx.arc(0, 0, r * 0.78, 0, Math.PI * 2);
      ctx.fillStyle = g;
      ctx.fill();
      ctx.lineWidth = r * 0.05;
      ctx.strokeStyle = "#334155";
      ctx.stroke();
      ctx.fillStyle = "#0F172A";
      for (var k = 0; k < 5; k++) {
        var a = k / 5 * Math.PI * 2;
        ctx.beginPath(); ctx.arc(Math.cos(a) * r * 0.45, Math.sin(a) * r * 0.45, r * 0.16, 0, Math.PI * 2); ctx.fill();
      }
      ctx.beginPath(); ctx.arc(0, 0, r * 0.11, 0, Math.PI * 2); ctx.fillStyle = "#334155"; ctx.fill();
      ctx.restore();
    }
  };

  /* -------------------------------------------------------------- world */
  function world(canvas, cfg) {
    cfg = cfg || {};
    var ctx = canvas.getContext("2d");
    var calm = !!cfg.calm;
    var sound = cfg.sound || function () {};
    var W = 1, H = 1, dpr = 1;
    var t = 0, last = 0, raf = 0, dead = false, paused = false;
    var look = null, scene = null, prev = null, fade = 1, fadeDur = 1, fadeDone = null;
    var threat = 1, od = false, odAt = -9, quakeAt = -9;
    var targets = [], slots = [], boss = null, shots = [], parts = [], rings = [], timers = [];
    var hero = { x: 0, y: 0, w: 0, h: 0, mx: 0, my: 0, kick: -9 };
    var area = { x0: 0, y0: 0, x1: 1, y1: 1 };
    var shuffleAt = 0, hover = 0, frozen = false, readyCb = null, bossReady = null, seed = cfg.seed || (Date.now() & 0x7fffffff);
    var rnd = rng(seed);
    preload();

    function later(secs, fn) { timers.push({ at: t + secs, fn: fn }); }

    /* ----------------------------------------------------------- scenes */
    function makeScene(name) {
      var s = { name: name, def: SCENES[name] || SCENES.city, seed: Math.floor(rnd() * 1e9), cache: document.createElement("canvas") };
      buildScene(s);
      return s;
    }
    function buildScene(s) {
      s.def.build(s, W, H, rng(s.seed));
      s.cache.width = Math.max(1, Math.round(W * dpr));
      s.cache.height = Math.max(1, Math.round(H * dpr));
      var c = s.cache.getContext("2d");
      c.setTransform(dpr, 0, 0, dpr, 0, 0);
      s.def.base(c, s, W, H);
    }
    function paintScene(s, A) {
      if (s.def.stale && s.def.stale(s)) buildScene(s);
      ctx.globalAlpha = A;
      ctx.drawImage(s.cache, 0, 0, W, H);
      s.def.live(ctx, s, W, H, t, calm, threat, A);
      ctx.globalAlpha = 1;
      ctx.globalCompositeOperation = "source-over";
    }

    /* ----------------------------------------------------------- layout
       Wide: the coder stands at the left, the targets fill the rest. Tall:
       the coder stands small at the bottom, the targets fill the space
       above. */
    function layout() {
      var b = canvas.getBoundingClientRect();
      W = Math.max(1, b.width);
      H = Math.max(1, b.height);
      dpr = Math.min(2, window.devicePixelRatio || 1);
      if (W * H * dpr * dpr > 2.2e6) dpr = Math.max(1, Math.sqrt(2.2e6 / (W * H)));
      canvas.width = Math.round(W * dpr);
      canvas.height = Math.round(H * dpr);
      if (W / H >= 1.1) {
        hero.h = Math.min(H * 0.8, W * 0.36 / HERO_ASPECT);
        hero.w = hero.h * HERO_ASPECT;
        hero.x = Math.max(4, W * 0.015);
        hero.y = H - hero.h * 0.99;
        area = { x0: hero.x + hero.w * 0.98, y0: 8, x1: W - 8, y1: H - 8 };
      } else {
        hero.h = Math.min(H * 0.36, W * 0.5 / HERO_ASPECT);
        hero.w = hero.h * HERO_ASPECT;
        hero.x = 2;
        hero.y = H - hero.h * 0.99;
        area = { x0: 6, y0: 6, x1: W - 6, y1: Math.max(H * 0.45, hero.y + hero.h * 0.02) };
      }
      hero.mx = hero.x + hero.w * MUZZLE[0];
      hero.my = hero.y + hero.h * MUZZLE[1];
      if (scene) buildScene(scene);
      if (prev) buildScene(prev);
      if (targets.length) place(targets.length);
      if (boss) bossSize();
      draw();
    }
    var ro = null;
    if (window.ResizeObserver) { ro = new ResizeObserver(function () { layout(); }); ro.observe(canvas); }
    else window.addEventListener("resize", layout);

    /* The cells the targets sit in, and each plate's width. Each plate
       rides under its target, or, in one column, beside it (best on a
       phone). The shape chosen is the one that leaves the targets biggest
       while every plate is wide enough to read. */
    function place(n) {
      var aw = area.x1 - area.x0, ah = area.y1 - area.y0, best = null, tries = [];
      tight(false);
      var shapes = n >= 4 ? [[2, 2], [4, 1]] : n === 3 ? [[3, 1], [2, 2]] : n === 2 ? [[2, 1], [1, 2]] : [[1, 1]];
      shapes.forEach(function (sh) {
        var cw = aw / sh[0], ch = ah / sh[1], pw = Math.min(cw * 0.8, 300), ph = plateHeight(pw);
        var r = Math.min(cw * 0.24, (ch - ph - 14) * 0.45, 72);
        tries.push({ cols: sh[0], cw: cw, ch: ch, pw: pw, ph: ph, r: r, side: false, fits: pw >= 132 && r >= 14 && readable() });
      });
      if (n > 1) {
        var ch = ah / n, r = Math.min(ch * 0.36, 40), pw = Math.min(aw - 2.1 * r - 41, 360), ph = plateHeight(pw);
        tries.push({ cols: 1, cw: aw, ch: ch, pw: pw, ph: ph, r: r, side: true, fits: pw >= 132 && r >= 14 && ph <= ch - 4 && readable() });
      }
      tries.forEach(function (c) {
        if (!best || (c.fits && !best.fits) || (c.fits === best.fits && c.r > best.r)) best = c;
      });
      // when nothing fits, long words may break inside their plates
      tight(!best.fits);
      plateHeight(best.pw);
      var rr = Math.max(14, best.r);
      slots = [];
      for (var k = 0; k < n; k++) {
        var row = Math.floor(k / best.cols), col = k % best.cols, inRow = Math.min(best.cols, n - row * best.cols);
        if (best.side) {
          var wide = 2.1 * rr + 41 + best.pw, x0 = area.x0 + Math.max(0, (aw - wide) / 2);
          slots.push({ x: x0 + rr + 18, y: area.y0 + (k + 0.5) * best.ch, r: rr, pw: best.pw, cw: best.cw, ch: best.ch,
                       side: true, dw: 12, dh: 2 });
        } else {
          var x1 = area.x0 + (aw - inRow * best.cw) / 2 + col * best.cw;
          var stack = rr * 2 + 8 + best.ph, top = area.y0 + row * best.ch + Math.max(0, (best.ch - stack) / 2);
          slots.push({ x: x1 + best.cw / 2, y: top + rr, r: rr, pw: best.pw, cw: best.cw, ch: best.ch,
                       side: false, dw: best.cw * 0.07, dh: best.ch * 0.04 });
        }
      }
      targets.forEach(function (tg) {
        tg.r = rr;
        if (tg.plate) tg.ph = tg.plate.offsetHeight || best.ph;
        tg.pk = "";
      });
    }
    function plateHeight(pw) {
      var h = 36;
      targets.forEach(function (tg) {
        if (!tg.plate) return;
        tg.plate.style.width = Math.round(pw) + "px";
        h = Math.max(h, tg.plate.offsetHeight);
      });
      return h;
    }
    function tight(on) {
      targets.forEach(function (tg) { if (tg.plate) tg.plate.classList.toggle("is-tight", on); });
    }
    // no word sticks out of its plate
    function readable() {
      return targets.every(function (tg) { return !tg.plate || tg.plate.scrollWidth <= tg.plate.clientWidth + 1; });
    }

    /* Where a target is now: its cell, the drift the threat adds, a swap
       with another target, and its flight in or away. */
    function home(tg) {
      var sl = slots[tg.slot] || slots[0] || { x: W / 2, y: H / 2, ch: 100, dw: 0, dh: 0 };
      var amp = calm ? 0 : DRIFT[threat], f = 0.55 + 0.16 * threat;
      var x = sl.x + Math.sin(t * f * 1.25 + tg.ph0) * sl.dw * amp;
      var y = sl.y + Math.cos(t * f + tg.ph0 * 1.7) * sl.dh * amp;
      if (tg.move) {
        var m = tg.move, p = clamp((t - m.t0) / m.d, 0, 1), e = p * p * (3 - 2 * p), a = slots[m.from] || sl, arc = Math.sin(e * Math.PI) * m.side;
        x = lerp(a.x, x, e) + (sl.side ? arc * tg.r * 1.3 : 0);
        y = lerp(a.y, y, e) - (sl.side ? 0 : arc * sl.ch * 0.16);
      }
      return { x: x, y: y };
    }
    function where(tg) {
      if (tg.state === "dead" || tg.state === "gone") return { x: tg.lx, y: tg.ly, a: 0 };
      if (tg.state === "out") {
        var q = clamp((t - tg.t0) / OUT_S, 0, 1), e2 = easeIn(q);
        return { x: lerp(tg.ox, W + tg.r * 2, e2), y: lerp(tg.oy, tg.oy - H * 0.15, e2), a: 1 - q };
      }
      var h = home(tg);
      if (tg.state === "in") {
        var p = clamp((t - tg.t0 - tg.delay) / IN_S, 0, 1), e = calm ? easeOut(p) : easeBack(p);
        return { x: lerp(W + tg.r * 1.6, h.x, e), y: lerp(h.y + tg.dy0, h.y, e), a: calm ? p : Math.min(1, p * 3) };
      }
      return { x: h.x, y: h.y, a: 1 };
    }

    /* Every so often, from a threat of 3, two targets swap places: never
       while the pointer is over a plate, so a click lands where it was
       aimed, and never once a shot is on its way. */
    function maybeShuffle() {
      if (calm || threat < 3 || hover > 0 || frozen || shots.length || t < shuffleAt) return;
      if (targets.length < 2 || targets.some(function (tg) { return tg.state !== "live" || tg.move; })) return;
      shuffleAt = t + SHUFFLE[threat];
      var i = Math.floor(rnd() * targets.length), j = (i + 1 + Math.floor(rnd() * (targets.length - 1))) % targets.length;
      var a = targets[i], b = targets[j], sa = a.slot;
      a.move = { from: sa, t0: t, d: 0.55, side: 1 };
      b.move = { from: b.slot, t0: t, d: 0.55, side: -1 };
      a.slot = b.slot;
      b.slot = sa;
      sound("flip");
    }

    /* ------------------------------------------------------------ shots */
    function shotAt(s, p) {
      var T = s.boss ? bossWhere() : where(s.tg), mx = s.x0, my = s.y0;
      var cx = (mx + T.x) / 2, cy = Math.min(my, T.y) - Math.abs(T.x - mx) * 0.12 - 20, u = 1 - p;
      return [u * u * mx + 2 * u * p * cx + p * p * T.x, u * u * my + 2 * u * p * cy + p * p * T.y];
    }
    function shoot(s) {
      s.t0 = t;
      s.d = calm ? 0.22 : 0.32;
      s.x0 = hero.mx;
      s.y0 = hero.my;
      s.glyph = GLYPHS[Math.floor(rnd() * GLYPHS.length)];
      shots.push(s);
      hero.kick = t;
      sound("whoosh");
    }
    function impact(s) {
      var p;
      if (s.boss) {
        if (!boss) { s.done(); return; }
        p = bossWhere();
        if (s.ok) {
          boss.state = "dead";
          boss.lx = p.x; boss.ly = p.y;
          burst(p.x, p.y, boss.kind, true);
          quakeAt = t;
          sound("splash");
          later(1.1, function () { boss = null; });
        } else {
          boss.hp = Math.max(0, boss.hp - 1);
          boss.hitAt = t;
          sparks(p.x - boss.r, p.y, "#7DD3FC");
          sound("hit");
        }
      } else {
        var tg = s.tg;
        p = where(tg);
        if (s.ok) {
          tg.lx = p.x; tg.ly = p.y;
          tg.state = "dead";
          burst(p.x, p.y, tg.kind, false);
          sound("pop");
        } else {
          tg.hitAt = t;
          tg.mark = "wrong";
          sparks(p.x - tg.r * 0.6, p.y, "#FCA5A5");
          sound("hit");
        }
      }
      s.done();
    }
    function burst(x, y, kind, big) {
      var pal = PAL[kind] || PAL.bug, n = calm ? 0 : big ? 70 : 28, i;
      for (i = 0; i < n; i++) {
        var a = rnd() * Math.PI * 2, v = (big ? 140 : 90) + rnd() * (big ? 360 : 240);
        parts.push({ x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v - 40, g: 320, life: 0.55 + rnd() * 0.6,
                     s: 2 + rnd() * (big ? 6 : 4), c: pal[i % pal.length] });
      }
      for (i = 0; i < (calm ? 0 : big ? 8 : 4); i++) {
        var b = rnd() * Math.PI * 2, w = 60 + rnd() * 140;
        parts.push({ x: x, y: y, vx: Math.cos(b) * w, vy: Math.sin(b) * w - 60, g: 120, life: 0.7 + rnd() * 0.5,
                     s: 13 + rnd() * 9, c: pal[i % pal.length], glyph: GLYPHS[i % GLYPHS.length] });
      }
      rings.push({ x: x, y: y, t0: t, d: big ? 0.7 : 0.45, r0: 8, r1: big ? 240 : 110, c: pal[0] });
      if (big) rings.push({ x: x, y: y, t0: t + 0.12, d: 0.6, r0: 4, r1: 160, c: pal[1] });
    }
    function sparks(x, y, colour) {
      for (var i = 0; i < (calm ? 0 : 12); i++) {
        var a = Math.PI + (rnd() - 0.5) * 2.2, v = 120 + rnd() * 220;
        parts.push({ x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, g: 420, life: 0.3 + rnd() * 0.35, s: 2 + rnd() * 2.5, c: colour });
      }
      rings.push({ x: x, y: y, t0: t, d: 0.3, r0: 4, r1: 46, c: colour });
    }

    /* ------------------------------------------------------------- boss */
    function bossSize() {
      var aw = area.x1 - area.x0, ah = area.y1 - area.y0;
      boss.r = Math.max(30, Math.min(aw * 0.22, ah * 0.3, 150));
      boss.hx = area.x0 + aw / 2;
      boss.hy = area.y0 + ah * 0.46;
    }
    function bossWhere() {
      var b = boss, bob = calm ? 0 : Math.sin(t * 1.6) * b.r * 0.06;
      if (b.state === "dead") return { x: b.lx, y: b.ly, a: 0 };
      if (b.state === "in") {
        var p = clamp((t - b.t0) / 0.9, 0, 1), e = easeOut(p);
        return { x: lerp(W + b.r * 2, b.hx, e), y: b.hy + bob, a: Math.min(1, p * 2) };
      }
      if (b.state === "out") {
        var q = clamp((t - b.t0) / 0.7, 0, 1), e2 = easeIn(q);
        return { x: lerp(b.ox, W + b.r * 2.5, e2), y: lerp(b.oy, b.oy - H * 0.3, e2), a: 1 - q * 0.6 };
      }
      return { x: b.hx, y: b.hy + bob, a: 1 };
    }

    /* ----------------------------------------------------------- update */
    function update(dt) {
      t += dt;
      var due = timers.filter(function (x) { return x.at <= t; });
      if (due.length) {
        timers = timers.filter(function (x) { return x.at > t; });
        due.forEach(function (x) { x.fn(); });
      }
      if (prev) {
        fade = Math.min(1, fade + dt / fadeDur);
        if (fade >= 1) {
          prev = null;
          if (fadeDone) { var fd = fadeDone; fadeDone = null; fd(); }
        }
      }
      targets.forEach(function (tg) {
        if (tg.state === "in" && t - tg.t0 >= tg.delay + IN_S) tg.state = "live";
        if (tg.move && t - tg.move.t0 >= tg.move.d) tg.move = null;
      });
      if (readyCb && targets.length && targets.every(function (tg) { return tg.state !== "in"; })) {
        var cb = readyCb;
        readyCb = null;
        shuffleAt = t + SHUFFLE[threat];
        cb();
      }
      maybeShuffle();
      if (boss && boss.state === "in" && t - boss.t0 >= 0.9) {
        boss.state = "live";
        if (bossReady) { var br = bossReady; bossReady = null; br(); }
      }
      var land = shots.filter(function (s) { return t - s.t0 >= s.d; });
      if (land.length) {
        shots = shots.filter(function (s) { return t - s.t0 < s.d; });
        land.forEach(impact);
      }
      parts = parts.filter(function (p) {
        p.life -= dt;
        if (p.life <= 0) return false;
        p.vy += p.g * dt;
        p.x += p.vx * dt;
        p.y += p.vy * dt;
        p.vx *= 1 - Math.min(1, 1.2 * dt);
        return true;
      });
      rings = rings.filter(function (r) { return t - r.t0 < r.d; });
    }

    /* ------------------------------------------------------------- draw */
    function drawHero() {
      var im = load(od ? "neon" : "hero");
      if (!ready(im)) im = load("hero");
      var bob = calm ? 0 : Math.sin(t * 2.1) * hero.h * 0.004;
      var kick = t - hero.kick < 0.12 ? (1 - (t - hero.kick) / 0.12) * hero.w * 0.025 : 0;
      var sx = hero.x + hero.w * 0.48, sy = hero.y + hero.h * 0.985;
      ctx.save();
      ctx.translate(sx, sy);
      ctx.scale(1, 0.16);
      var g = ctx.createRadialGradient(0, 0, 0, 0, 0, hero.w * 0.56);
      g.addColorStop(0, "rgba(0,0,0,.6)");
      g.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(0, 0, hero.w * 0.56, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
      if (od) drawGlow(ctx, "#D946EF", hero.x + hero.w * 0.45, hero.y + hero.h * 0.5, hero.h * 1.15, calm ? 0.22 : 0.2 + 0.08 * Math.sin(t * 4));
      if (ready(im)) ctx.drawImage(im, hero.x - kick, hero.y + bob, hero.w, hero.h);
      if (t - odAt < 0.6) {
        var f = (t - odAt) / 0.6;
        ctx.globalAlpha = 1 - f;
        ctx.strokeStyle = od ? "#F0ABFC" : "#67E8F9";
        ctx.lineWidth = 4 * (1 - f) + 1;
        ctx.beginPath();
        ctx.arc(hero.x + hero.w * 0.45, hero.y + hero.h * 0.5, hero.h * (0.3 + 0.4 * easeOut(f)), 0, Math.PI * 2);
        ctx.stroke();
        ctx.globalAlpha = 1;
      }
      var flash = t - hero.kick < 0.14 ? 1 - (t - hero.kick) / 0.14 : 0;
      drawGlow(ctx, od ? "#F0ABFC" : "#67E8F9", hero.mx - kick, hero.my + bob, hero.h * (0.09 + 0.12 * flash),
               flash ? 1 : 0.32 + (calm ? 0 : 0.12 * Math.sin(t * 5)));
    }
    function reticle(x, y, r, colour) {
      var a = calm ? 0 : t * 1.2, R = r * 1.25;
      ctx.strokeStyle = colour;
      ctx.lineWidth = 2.5;
      for (var k = 0; k < 4; k++) {
        var a0 = a + k * Math.PI / 2 + 0.25;
        ctx.beginPath();
        ctx.arc(x, y, R, a0, a0 + Math.PI / 2 - 0.5);
        ctx.stroke();
        ctx.beginPath();
        ctx.moveTo(x + Math.cos(a0 - 0.25) * (R - 7), y + Math.sin(a0 - 0.25) * (R - 7));
        ctx.lineTo(x + Math.cos(a0 - 0.25) * (R + 7), y + Math.sin(a0 - 0.25) * (R + 7));
        ctx.stroke();
      }
    }
    function drawTarget(tg) {
      if (tg.state === "dead" || tg.state === "gone") return;
      var p = where(tg);
      tg.lx = p.x;
      tg.ly = p.y;
      if (p.a <= 0) return;
      ctx.save();
      ctx.translate(p.x, p.y);
      ctx.globalAlpha = p.a;
      if (tg.hitAt && t - tg.hitAt < 0.45 && !calm) ctx.translate(Math.sin((t - tg.hitAt) * 60) * tg.r * 0.08 * (1 - (t - tg.hitAt) / 0.45), 0);
      if (threat >= 4 && tg.state === "live" && !tg.mark) drawGlow(ctx, "#EF4444", 0, 0, tg.r * 3, 0.28);
      if (tg.mark === "reveal") {
        drawGlow(ctx, "#22C55E", 0, 0, tg.r * 3.2, calm ? 0.6 : 0.45 + 0.25 * Math.sin(t * 6));
        reticle(0, 0, tg.r, "#4ADE80");
      }
      if (tg.mark === "wrong") ctx.globalAlpha = p.a * 0.5;
      ctx.save();
      TARGETS[tg.kind](ctx, tg.r, t, tg.ph0, calm);
      ctx.restore();
      if (tg.hitAt && t - tg.hitAt < 0.35) drawGlow(ctx, "#EF4444", 0, 0, tg.r * 2.8, 1 - (t - tg.hitAt) / 0.35);
      ctx.globalAlpha = p.a;
      if (tg.aim && tg.state === "live" && !tg.mark) reticle(0, 0, tg.r, "#FDE047");
      ctx.restore();
    }
    function drawBoss() {
      if (boss.state === "dead") return;
      var p = bossWhere(), b = boss, hot = threat >= 3;
      ctx.save();
      ctx.translate(p.x, p.y);
      ctx.globalAlpha = p.a;
      drawGlow(ctx, hot ? "#EF4444" : (PAL[b.kind] || PAL.bug)[0], 0, 0, b.r * 3.6, calm ? 0.4 : 0.35 + 0.12 * Math.sin(t * 3));
      ctx.save();
      TARGETS[b.kind](ctx, b.r, t * 0.8, 0.4, calm);
      ctx.restore();
      var R = b.r * 1.32, hit = b.hitAt && t - b.hitAt < 0.4, spin = calm ? 0 : t * 0.5;
      ctx.lineWidth = Math.max(3, b.r * 0.06);
      ctx.lineCap = "round";
      for (var k = 0; k < 2; k++) {
        if (k >= b.hp) continue;
        var a0 = -Math.PI / 2 + k * Math.PI + 0.14 + spin;
        ctx.beginPath();
        ctx.arc(0, 0, R, a0, a0 + Math.PI - 0.28);
        ctx.strokeStyle = hit ? "#FFFFFF" : "rgba(125,211,252,.9)";
        ctx.stroke();
      }
      if (b.hp > 0) drawGlow(ctx, "#7DD3FC", 0, 0, R * 2.3, hit ? 0.5 : 0.12);
      if (hit) drawGlow(ctx, "#EF4444", 0, 0, b.r * 2.6, 1 - (t - b.hitAt) / 0.4);
      if (b.aim && b.state === "live") reticle(0, 0, b.r * 1.1, "#FDE047");
      ctx.restore();
    }
    function drawShot(s) {
      var p = clamp((t - s.t0) / s.d, 0, 1), col = od ? "#F0ABFC" : "#67E8F9", size = Math.max(16, Math.min(30, hero.h * 0.05));
      for (var k = 5; k >= 1; k--) {
        var q = p - k * 0.045;
        if (q <= 0) continue;
        var pt = shotAt(s, q);
        drawGlow(ctx, col, pt[0], pt[1], size * 1.3 - k * 3, 0.55 - k * 0.08);
      }
      var h = shotAt(s, p);
      drawGlow(ctx, col, h[0], h[1], size * 2.2, 0.9);
      ctx.font = "800 " + Math.round(size) + "px " + MONO;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillStyle = "#fff";
      ctx.fillText(s.glyph, h[0], h[1]);
    }
    function drawParts() {
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.globalCompositeOperation = "lighter";
      parts.forEach(function (p) {
        ctx.globalAlpha = clamp(p.life / 0.45, 0, 1);
        ctx.fillStyle = p.c;
        if (p.glyph) {
          ctx.font = "800 " + Math.round(p.s) + "px " + MONO;
          ctx.fillText(p.glyph, p.x, p.y);
        } else ctx.fillRect(p.x - p.s / 2, p.y - p.s / 2, p.s, p.s);
      });
      ctx.globalCompositeOperation = "source-over";
      rings.forEach(function (r) {
        var f = clamp((t - r.t0) / r.d, 0, 1);
        if (t < r.t0) return;
        ctx.globalAlpha = 1 - f;
        ctx.strokeStyle = r.c;
        ctx.lineWidth = Math.max(1, 6 * (1 - f));
        ctx.beginPath();
        ctx.arc(r.x, r.y, lerp(r.r0, r.r1, easeOut(f)), 0, Math.PI * 2);
        ctx.stroke();
      });
      ctx.globalAlpha = 1;
    }
    function vignette() {
      var a = (threat - 3) * 0.1 * (calm ? 1 : 0.7 + 0.3 * Math.sin(t * 3));
      var g = ctx.createRadialGradient(W / 2, H / 2, Math.min(W, H) * 0.35, W / 2, H / 2, Math.max(W, H) * 0.75);
      g.addColorStop(0, "rgba(239,68,68,0)");
      g.addColorStop(1, "rgba(239,68,68," + a.toFixed(3) + ")");
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, W, H);
    }
    /* The answer plates ride under their targets (or over them if there is
       no room below), or beside them in one column. */
    function placePlates() {
      targets.forEach(function (tg) {
        var el = tg.plate;
        if (!el) return;
        var on = tg.state === "live" || tg.state === "dead";
        if (on !== tg.plateOn) { tg.plateOn = on; el.classList.toggle("is-on", on); }
        if (!on) return;
        var p = tg.state === "dead" ? { x: tg.lx, y: tg.ly } : where(tg), sl = slots[tg.slot] || slots[0], pw = sl ? sl.pw : 200;
        var ph = tg.ph || 40, x, y;
        if (sl && sl.side) {
          x = clamp(p.x + tg.r * 1.1 + 6, 2, Math.max(2, W - pw - 2));
          y = clamp(p.y - ph / 2, 2, Math.max(2, H - ph - 2));
        } else {
          x = clamp(p.x - pw / 2, 2, Math.max(2, W - pw - 2));
          y = p.y + tg.r * 1.02 + 6;
          if (y + ph > H - 2) y = Math.max(2, p.y - tg.r * 1.05 - 6 - ph);
        }
        var key = Math.round(x * 2) + "," + Math.round(y * 2);
        if (key !== tg.pk) {
          tg.pk = key;
          el.style.transform = "translate(" + x.toFixed(1) + "px," + y.toFixed(1) + "px)";
        }
      });
    }
    function draw() {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.globalAlpha = 1;
      ctx.globalCompositeOperation = "source-over";
      if (!calm && t - quakeAt < 0.4) {
        var q = (1 - (t - quakeAt) / 0.4) * 8;
        ctx.translate((rnd() - 0.5) * q, (rnd() - 0.5) * q);
      }
      if (prev) paintScene(prev, 1);
      if (scene) paintScene(scene, prev ? fade : 1);
      else { ctx.fillStyle = "#05070F"; ctx.fillRect(0, 0, W, H); }
      if (threat >= 4) vignette();
      if (boss) drawBoss();
      targets.forEach(drawTarget);
      drawHero();
      shots.forEach(drawShot);
      drawParts();
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      placePlates();
    }

    /* ------------------------------------------------------------- loop */
    function tick(now) {
      if (dead) return;
      raf = requestAnimationFrame(tick);
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 0;
      last = now;
      if (paused) return;
      update(dt);
      draw();
    }
    function onVis() { if (document.hidden && !paused && cfg.onAutoPause) cfg.onAutoPause(); }
    document.addEventListener("visibilitychange", onVis);

    layout();
    raf = requestAnimationFrame(tick);

    function hits(x, y, p, r) { var dx = x - p.x, dy = y - p.y; return dx * dx + dy * dy <= r * r; }
    function local(e) { var b = canvas.getBoundingClientRect(); return { x: e.clientX - b.left, y: e.clientY - b.top }; }

    /* -------------------------------------------------------------- API */
    return {
      /* The look of a topic's three levels: [{scene, target, name, what}]. */
      looks: function (theme) { return looks(theme); },
      /* Go to a level's scene and targets, fading from the last level's.
         done is called once the new scene is in. */
      level: function (spec, done) {
        look = spec;
        var was = scene;
        scene = makeScene(spec.scene);
        if (was) { prev = was; fade = 0; fadeDur = calm ? 0.35 : 0.9; fadeDone = done || null; }
        else if (done) done();
      },
      /* A wave of targets, one for each answer plate, flying in. ready is
         called once they are all in place. */
      wave: function (plates, ready) {
        targets = plates.map(function (el, k) {
          return { k: k, slot: k, kind: look ? look.target : "bug", r: 30, state: "in", t0: t, delay: calm ? 0 : k * 0.09,
                   ph0: rnd() * 6.3, dy0: (rnd() - 0.5) * 90, plate: el, mark: "", plateOn: false, pk: "" };
        });
        frozen = false;
        readyCb = ready || null;
        place(targets.length);
        targets.forEach(function (tg) {
          var el = tg.plate;
          if (!el) return;
          el.classList.remove("is-on");
          var on = function () { tg.aim = true; }, off = function () { tg.aim = false; };
          el.addEventListener("pointerenter", function () { hover += 1; on(); });
          el.addEventListener("pointerleave", function () { hover = Math.max(0, hover - 1); off(); });
          el.addEventListener("focus", on);
          el.addEventListener("blur", off);
        });
        hover = 0;
      },
      /* Shoot target k; ok says whether its answer is right. done is called
         when the shot lands. */
      fire: function (k, ok, done) {
        var tg = targets[k];
        if (!tg || tg.state !== "live") return false;
        frozen = true;
        tg.aim = false;
        shoot({ tg: tg, ok: !!ok, done: done || function () {} });
        return true;
      },
      /* Show which target was the right one, after a wrong shot or the clock. */
      reveal: function (k) { if (targets[k]) targets[k].mark = "reveal"; frozen = true; },
      /* Every target left flies away; done is called once they have gone. */
      clear: function (done) {
        frozen = true;
        targets.forEach(function (tg) {
          // a burst target's plate goes too
          if (tg.state === "dead") { tg.state = "gone"; return; }
          var p = where(tg);
          tg.ox = p.x;
          tg.oy = p.y;
          tg.state = "out";
          tg.t0 = t;
        });
        targets.forEach(function (tg) { if (tg.plate) { tg.plate.classList.remove("is-on"); tg.plateOn = false; } });
        later(OUT_S + 0.05, function () { targets = []; if (done) done(); });
      },
      /* The level's boss flies in; ready is called once it is in place. */
      boss: function (ready) {
        boss = { kind: look ? look.target : "bug", state: "in", t0: t, hp: 2, r: 60, hx: 0, hy: 0 };
        bossSize();
        bossReady = ready || null;
      },
      bossFire: function (ok, done) {
        if (!boss || boss.state !== "live") return false;
        shoot({ boss: true, ok: !!ok, done: done || function () {} });
        return true;
      },
      bossAim: function (on) { if (boss) boss.aim = !!on; },
      /* The boss gets away; done is called once it has gone. */
      bossOut: function (done) {
        if (!boss || boss.state === "dead") { if (done) done(); return; }
        var p = bossWhere();
        boss.ox = p.x;
        boss.oy = p.y;
        boss.state = "out";
        boss.t0 = t;
        later(0.75, function () { boss = null; if (done) done(); });
      },
      threat: function (n) { threat = clamp(Math.round(n), 1, 5); shuffleAt = t + SHUFFLE[threat]; },
      /* Run fn after secs of the world's own time, which stops while it is
         paused, so the game's pauses between waves stop too. */
      after: function (secs, fn) { later(secs, fn); },
      overdrive: function (on) {
        on = !!on;
        if (on === od) return;
        od = on;
        odAt = t;
        if (on && !calm) {
          for (var i = 0; i < 30; i++) {
            var a = rnd() * Math.PI * 2, v = 80 + rnd() * 200;
            parts.push({ x: hero.x + hero.w * 0.45, y: hero.y + hero.h * 0.5, vx: Math.cos(a) * v, vy: Math.sin(a) * v - 60, g: 60,
                         life: 0.5 + rnd() * 0.5, s: 2 + rnd() * 3, c: i % 2 ? "#F0ABFC" : "#67E8F9" });
          }
        }
      },
      quake: function () { quakeAt = t; },
      /* Which target, or the boss, is under a pointer event: the target's
         number, "boss", or -1. */
      at: function (e) {
        var p = local(e);
        for (var k = 0; k < targets.length; k++) {
          var tg = targets[k];
          if (tg.state === "live" && !tg.mark && hits(p.x, p.y, where(tg), tg.r * 1.15)) return k;
        }
        if (boss && boss.state === "live" && hits(p.x, p.y, bossWhere(), boss.r * 1.3)) return "boss";
        return -1;
      },
      pause: function (on) { paused = !!on; last = 0; if (!paused) draw(); },
      paused: function () { return paused; },
      /* For the browser tests and the lobby's picture. */
      state: function () {
        return {
          t: t, threat: threat, overdrive: od, scene: scene ? scene.name : null, fading: !!prev, W: W, H: H, paused: paused,
          beside: slots.length ? !!slots[0].side : null,
          hero: { x: hero.x, y: hero.y, w: hero.w, h: hero.h, mx: hero.mx, my: hero.my }, area: area, shots: shots.length,
          targets: targets.map(function (tg) {
            var p = where(tg);
            return { k: tg.k, slot: tg.slot, x: p.x, y: p.y, r: tg.r, state: tg.state, mark: tg.mark, moving: !!tg.move };
          }),
          boss: boss ? (function () { var p = bossWhere(); return { x: p.x, y: p.y, r: boss.r, hp: boss.hp, state: boss.state }; })() : null
        };
      },
      advance: function (secs) {
        for (var s = 0; s < secs - 1e-9; s += 1 / 60) update(Math.min(1 / 60, secs - s));
        draw();
      },
      destroy: function () {
        dead = true;
        cancelAnimationFrame(raf);
        if (ro) ro.disconnect(); else window.removeEventListener("resize", layout);
        document.removeEventListener("visibilitychange", onVis);
        targets.forEach(function (tg) { if (tg.plate) tg.plate.classList.remove("is-on"); });
      }
    };
  }

  function looks(theme) {
    return (LOOKS[theme] || LOOKS.code).map(function (l) { return { scene: l[0], target: l[1], name: l[2], what: l[3] }; });
  }

  window.MskCodeBlaster = { world: world, looks: looks, preload: preload, themes: Object.keys(LOOKS),
                            scenes: Object.keys(SCENES), targets: Object.keys(TARGETS) };
})();
