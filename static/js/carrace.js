/* Turbo Street: a street race from sunset into the night.
 *
 * The student picks one of three cars and races the other two down a city
 * road with three lanes. Every question hangs over the road on a gantry, an
 * answer above each lane: drive under the right one for a burst of nitro,
 * under a wrong one and the car slides and loses ground. This file draws the
 * race and moves the cars; static/js/stretch.js asks the questions and says
 * what is right. Everything is drawn here, in code: the cars, the city, the
 * sky. It exposes window.MskCarRace:
 *
 *   CARS              the three cars: id, name and colours
 *   side(id)          a car seen from the side, as SVG, for picking a car
 *   world(canvas, o)  a race on the canvas (see world below)
 *   poster(canvas, o) one still picture of the race, for the lobby
 */
(function () {
  "use strict";

  // ------------------------------------------------------------------ helpers
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function ease(t) { return t * t * (3 - 2 * t); }
  function rng(seed) {
    var s = seed >>> 0;
    return function () {
      s = (s + 0x6D2B79F5) >>> 0;
      var t = s;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function hex(c) {
    c = c.replace("#", "");
    return [parseInt(c.slice(0, 2), 16), parseInt(c.slice(2, 4), 16), parseInt(c.slice(4, 6), 16)];
  }
  function mix(a, b, t) {
    var x = hex(a), y = hex(b);
    return "rgb(" + Math.round(lerp(x[0], y[0], t)) + "," + Math.round(lerp(x[1], y[1], t)) + "," + Math.round(lerp(x[2], y[2], t)) + ")";
  }
  function rgba(c, a) { var x = hex(c); return "rgba(" + x[0] + "," + x[1] + "," + x[2] + "," + a + ")"; }
  function canvas(w, h) {
    var c = document.createElement("canvas");
    c.width = Math.max(1, Math.round(w));
    c.height = Math.max(1, Math.round(h));
    return c;
  }
  function rr(c, x, y, w, h, r) {
    r = Math.min(r, w / 2, h / 2);
    c.beginPath();
    c.moveTo(x + r, y);
    c.arcTo(x + w, y, x + w, y + h, r);
    c.arcTo(x + w, y + h, x, y + h, r);
    c.arcTo(x, y + h, x, y, r);
    c.arcTo(x, y, x + w, y, r);
    c.closePath();
  }
  function poly(c, pts) {
    c.beginPath();
    c.moveTo(pts[0], pts[1]);
    for (var i = 2; i < pts.length; i += 2) c.lineTo(pts[i], pts[i + 1]);
    c.closePath();
  }

  // ------------------------------------------------------------------ the cars
  /* Three street racers. Each is drawn from behind for the race and from the
     side for the picker. They are the same speed: each is a little better at
     one thing, and the race is won with right answers. */
  var CARS = [
    { id: "comet", name: "Blue Comet", plate: "COMET", body: "#D4DAE2", dark: "#7E8A9A", trim: "#1F63E0",
      trimDark: "#123E96", glow: "#3B82F6", flame: "#7DD3FC", good: "Grip", note: "Silver with blue stripes",
      stats: { speed: 2, grip: 3, boost: 2 } },
    { id: "blaze", name: "Orange Blaze", plate: "BLAZE", body: "#FF7A1A", dark: "#B9470A", trim: "#9BE22D",
      trimDark: "#FFD23F", glow: "#39FF88", flame: "#A5F3FC", good: "Top speed", note: "Orange with a lime flame",
      stats: { speed: 3, grip: 2, boost: 2 } },
    { id: "rocket", name: "Lime Rocket", plate: "ROCKET", body: "#A3E635", dark: "#5C9612", trim: "#1D74E8",
      trimDark: "#15171C", glow: "#22D3EE", flame: "#C4B5FD", good: "Nitro", note: "Lime with a blue swoosh",
      stats: { speed: 2, grip: 2, boost: 3 } }
  ];
  function car(id) {
    for (var i = 0; i < CARS.length; i++) if (CARS[i].id === id) return CARS[i];
    return CARS[0];
  }

  /* --- from behind. A car sprite is 360 by 250, its wheels on y 236. */
  var CW = 360, CH = 250;

  function shade(c, top, bottom) {
    // paint on a curved panel: lighter on top, darker below and at the sides
    var g = c.createLinearGradient(0, top, 0, bottom);
    g.addColorStop(0, "rgba(255,255,255,.42)");
    g.addColorStop(0.35, "rgba(255,255,255,.06)");
    g.addColorStop(0.7, "rgba(0,0,0,.06)");
    g.addColorStop(1, "rgba(0,0,0,.36)");
    c.fillStyle = g;
    c.fill();
    var h = c.createLinearGradient(0, 0, CW, 0);
    h.addColorStop(0, "rgba(0,0,0,.34)");
    h.addColorStop(0.16, "rgba(0,0,0,0)");
    h.addColorStop(0.84, "rgba(0,0,0,0)");
    h.addColorStop(1, "rgba(0,0,0,.34)");
    c.fillStyle = h;
    c.fill();
  }
  function glass(c, pts, top, bottom) {
    poly(c, pts);
    var g = c.createLinearGradient(0, top, 0, bottom);
    g.addColorStop(0, "#33465F");
    g.addColorStop(0.55, "#121B2A");
    g.addColorStop(1, "#080C14");
    c.fillStyle = g;
    c.fill();
    c.save();
    c.clip();
    c.fillStyle = "rgba(255,255,255,.13)";
    poly(c, [pts[0] + 30, top, pts[0] + 70, top, pts[0] + 10, bottom, pts[0] - 30, bottom]);
    c.fill();
    c.fillStyle = "rgba(255,255,255,.07)";
    poly(c, [pts[0] + 95, top, pts[0] + 112, top, pts[0] + 52, bottom, pts[0] + 35, bottom]);
    c.fill();
    c.restore();
  }
  function tyres(c) {
    [[20, 172], [294, 172]].forEach(function (p) {
      rr(c, p[0], p[1], 46, 66, 10);
      c.fillStyle = "#0B0C10";
      c.fill();
      c.fillStyle = "#1E2028";
      for (var i = 0; i < 6; i++) c.fillRect(p[0] + 6, p[1] + 8 + i * 10, 34, 3);
    });
  }
  function shadow(c) {
    var g = c.createRadialGradient(CW / 2, 236, 10, CW / 2, 236, 175);
    g.addColorStop(0, "rgba(0,0,0,.62)");
    g.addColorStop(1, "rgba(0,0,0,0)");
    c.fillStyle = g;
    c.beginPath();
    c.ellipse(CW / 2, 238, 175, 20, 0, 0, Math.PI * 2);
    c.fill();
  }
  function plate(c, text, y) {
    rr(c, CW / 2 - 38, y, 76, 26, 4);
    c.fillStyle = "#F7F5EC";
    c.fill();
    c.strokeStyle = "#1E293B";
    c.lineWidth = 2;
    c.stroke();
    c.fillStyle = "#111827";
    c.font = "bold 15px Arial, sans-serif";
    c.textAlign = "center";
    c.textBaseline = "middle";
    c.fillText(text, CW / 2, y + 14);
  }
  function exhaust(c, x, y, rx, ry) {
    var g = c.createLinearGradient(x - rx, y - ry, x + rx, y + ry);
    g.addColorStop(0, "#F1F5F9");
    g.addColorStop(0.5, "#94A3B8");
    g.addColorStop(1, "#E2E8F0");
    c.beginPath();
    c.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2);
    c.fillStyle = g;
    c.fill();
    c.beginPath();
    c.ellipse(x, y, rx * 0.72, ry * 0.68, 0, 0, Math.PI * 2);
    c.fillStyle = "#0A0A0C";
    c.fill();
  }
  function lamp(c, x, y, r, brake, ring) {
    if (brake) {
      c.save();
      c.shadowColor = "rgba(255,40,40,.95)";
      c.shadowBlur = r * 2.2;
    }
    c.beginPath();
    c.arc(x, y, r + 3, 0, Math.PI * 2);
    c.fillStyle = "#D8DEE6";
    c.fill();
    var g = c.createRadialGradient(x - r * 0.2, y - r * 0.2, r * 0.1, x, y, r);
    g.addColorStop(0, brake ? "#FFF1F1" : "#FF9A9A");
    g.addColorStop(0.45, brake ? "#FF3B3B" : "#E01818");
    g.addColorStop(1, "#7A0000");
    c.beginPath();
    c.arc(x, y, r, 0, Math.PI * 2);
    c.fillStyle = g;
    c.fill();
    if (brake) c.restore();
    if (ring) {
      c.beginPath();
      c.arc(x, y, r * 0.52, 0, Math.PI * 2);
      c.strokeStyle = brake ? "rgba(255,255,255,.95)" : "rgba(255,230,230,.75)";
      c.lineWidth = 3;
      c.stroke();
    }
    c.beginPath();
    c.arc(x - r * 0.35, y - r * 0.4, r * 0.18, 0, Math.PI * 2);
    c.fillStyle = "rgba(255,255,255,.7)";
    c.fill();
  }
  function diffuser(c, top) {
    c.fillStyle = "#14161B";
    poly(c, [70, top, 290, top, 300, 226, 60, 226]);
    c.fill();
    c.fillStyle = "#262A33";
    for (var i = 0; i < 7; i++) c.fillRect(96 + i * 28, top + 2, 4, 226 - top - 2);
  }

  function drawComet(c, k, brake) {
    shadow(c);
    tyres(c);
    // wing struts behind the body
    c.fillStyle = "#1C1F26";
    poly(c, [124, 118, 136, 118, 124, 52, 112, 52]);
    c.fill();
    poly(c, [224, 118, 236, 118, 248, 52, 236, 52]);
    c.fill();
    // the body: a boxy coupe, square shoulders and four round lamps
    var body = [30, 206, 26, 132, 40, 116, 96, 60, 264, 60, 320, 116, 334, 132, 330, 206];
    poly(c, body);
    c.fillStyle = k.body;
    c.fill();
    shade(c, 60, 206);
    // racing stripes over the boot and roof, and blue on the corners
    c.save();
    poly(c, body);
    c.clip();
    c.fillStyle = k.trim;
    c.fillRect(150, 40, 18, 180);
    c.fillRect(192, 40, 18, 180);
    c.fillStyle = k.trimDark;
    c.fillRect(150, 40, 3, 180);
    c.fillRect(207, 40, 3, 180);
    c.fillStyle = k.trim;
    poly(c, [20, 186, 70, 206, 20, 206]);
    c.fill();
    poly(c, [340, 186, 290, 206, 340, 206]);
    c.fill();
    c.restore();
    glass(c, [104, 66, 256, 66, 290, 112, 70, 112], 66, 112);
    // the boot lip catches the light
    c.fillStyle = "rgba(255,255,255,.55)";
    c.fillRect(66, 116, 228, 3);
    // four round lamps, a ring in each
    lamp(c, 68, 142, 17, brake, true);
    lamp(c, 110, 142, 17, brake, true);
    lamp(c, 250, 142, 17, brake, true);
    lamp(c, 292, 142, 17, brake, true);
    plate(c, k.plate, 160);
    // bumper and diffuser
    c.fillStyle = "rgba(0,0,0,.25)";
    c.fillRect(30, 192, 300, 3);
    diffuser(c, 196);
    exhaust(c, 270, 210, 19, 11);
    exhaust(c, 228, 210, 15, 9);
    // the wing: blue end plates
    rr(c, 22, 36, 316, 13, 6);
    var g = c.createLinearGradient(0, 36, 0, 49);
    g.addColorStop(0, "#F8FAFC");
    g.addColorStop(1, "#8A96A6");
    c.fillStyle = g;
    c.fill();
    c.fillStyle = k.trim;
    c.fillRect(22, 36, 316, 3);
    rr(c, 14, 22, 18, 44, 5);
    c.fillStyle = k.trim;
    c.fill();
    rr(c, 328, 22, 18, 44, 5);
    c.fill();
  }

  function drawBlaze(c, k, brake) {
    shadow(c);
    tyres(c);
    // the body: round hips and a smooth boot
    c.beginPath();
    c.moveTo(34, 208);
    c.bezierCurveTo(14, 196, 14, 150, 30, 128);
    c.bezierCurveTo(48, 104, 80, 96, 104, 64);
    c.lineTo(256, 64);
    c.bezierCurveTo(280, 96, 312, 104, 330, 128);
    c.bezierCurveTo(346, 150, 346, 196, 326, 208);
    c.closePath();
    var path = new Path2D();
    path.moveTo(34, 208);
    path.bezierCurveTo(14, 196, 14, 150, 30, 128);
    path.bezierCurveTo(48, 104, 80, 96, 104, 64);
    path.lineTo(256, 64);
    path.bezierCurveTo(280, 96, 312, 104, 330, 128);
    path.bezierCurveTo(346, 150, 346, 196, 326, 208);
    path.closePath();
    c.fillStyle = k.body;
    c.fill(path);
    c.save();
    c.clip(path);
    c.beginPath();
    c.rect(0, 0, CW, CH);
    shade(c, 64, 208);
    // a lime and yellow flame along the lower corners
    c.fillStyle = k.trim;
    c.beginPath();
    c.moveTo(10, 200); c.lineTo(40, 172); c.lineTo(52, 186); c.lineTo(76, 164); c.lineTo(84, 182); c.lineTo(110, 170);
    c.lineTo(96, 210); c.closePath();
    c.fill();
    c.beginPath();
    c.moveTo(350, 200); c.lineTo(320, 172); c.lineTo(308, 186); c.lineTo(284, 164); c.lineTo(276, 182); c.lineTo(250, 170);
    c.lineTo(264, 210); c.closePath();
    c.fill();
    c.fillStyle = k.trimDark;
    c.beginPath();
    c.moveTo(14, 204); c.lineTo(40, 186); c.lineTo(56, 196); c.lineTo(74, 184); c.lineTo(80, 210); c.closePath();
    c.fill();
    c.beginPath();
    c.moveTo(346, 204); c.lineTo(320, 186); c.lineTo(304, 196); c.lineTo(286, 184); c.lineTo(280, 210); c.closePath();
    c.fill();
    c.restore();
    glass(c, [110, 70, 250, 70, 272, 106, 88, 106], 70, 106);
    c.fillStyle = "rgba(255,255,255,.5)";
    c.fillRect(76, 112, 208, 3);
    // two smoked lamp clusters, two round lamps in each
    rr(c, 36, 124, 100, 34, 16);
    c.fillStyle = "#3A0A0A";
    c.fill();
    rr(c, 224, 124, 100, 34, 16);
    c.fill();
    lamp(c, 62, 141, 13, brake, false);
    lamp(c, 106, 141, 13, brake, false);
    lamp(c, 254, 141, 13, brake, false);
    lamp(c, 298, 141, 13, brake, false);
    plate(c, k.plate, 162);
    diffuser(c, 198);
    exhaust(c, 252, 212, 20, 12);
    exhaust(c, 108, 212, 20, 12);
    // the hoop wing arches over the boot
    c.lineWidth = 12;
    c.lineJoin = "round";
    c.strokeStyle = "#9A3A06";
    c.beginPath();
    c.moveTo(58, 120); c.lineTo(58, 56); c.quadraticCurveTo(58, 40, 76, 40); c.lineTo(284, 40);
    c.quadraticCurveTo(302, 40, 302, 56); c.lineTo(302, 120);
    c.stroke();
    c.lineWidth = 7;
    c.strokeStyle = k.body;
    c.stroke();
    c.lineWidth = 2;
    c.strokeStyle = "rgba(255,255,255,.6)";
    c.beginPath();
    c.moveTo(78, 37); c.lineTo(282, 37);
    c.stroke();
  }

  function drawRocket(c, k, brake) {
    shadow(c);
    tyres(c);
    // wing stands
    c.fillStyle = "#15171C";
    poly(c, [98, 112, 110, 112, 104, 84, 92, 84]);
    c.fill();
    poly(c, [250, 112, 262, 112, 268, 84, 256, 84]);
    c.fill();
    var path = new Path2D();
    path.moveTo(32, 208);
    path.bezierCurveTo(18, 190, 20, 148, 34, 126);
    path.bezierCurveTo(56, 96, 82, 74, 112, 66);
    path.lineTo(248, 66);
    path.bezierCurveTo(278, 74, 304, 96, 326, 126);
    path.bezierCurveTo(340, 148, 342, 190, 328, 208);
    path.closePath();
    c.fillStyle = k.body;
    c.fill(path);
    c.save();
    c.clip(path);
    c.beginPath();
    c.rect(0, 0, CW, CH);
    shade(c, 66, 208);
    // black roof, a blue swoosh low on each side
    c.fillStyle = k.trimDark;
    c.fillRect(0, 40, CW, 34);
    c.fillStyle = k.trim;
    c.beginPath();
    c.moveTo(12, 196); c.quadraticCurveTo(60, 160, 120, 176); c.lineTo(110, 188); c.quadraticCurveTo(60, 178, 16, 210);
    c.closePath();
    c.fill();
    c.beginPath();
    c.moveTo(348, 196); c.quadraticCurveTo(300, 160, 240, 176); c.lineTo(250, 188); c.quadraticCurveTo(300, 178, 344, 210);
    c.closePath();
    c.fill();
    c.restore();
    glass(c, [114, 74, 246, 74, 282, 112, 78, 112], 74, 112);
    // a lamp bar right across the back
    rr(c, 40, 124, 280, 28, 12);
    c.fillStyle = "#2A0606";
    c.fill();
    if (brake) { c.save(); c.shadowColor = "rgba(255,40,40,.95)"; c.shadowBlur = 26; }
    rr(c, 46, 128, 110, 20, 9);
    var g = c.createLinearGradient(0, 128, 0, 148);
    g.addColorStop(0, brake ? "#FFB4B4" : "#FF6B6B");
    g.addColorStop(1, brake ? "#FF2020" : "#A10E0E");
    c.fillStyle = g;
    c.fill();
    rr(c, 204, 128, 110, 20, 9);
    c.fill();
    if (brake) c.restore();
    c.fillStyle = "#F8FAFC";
    c.fillRect(132, 131, 14, 14);
    c.fillRect(214, 131, 14, 14);
    c.fillStyle = "rgba(255,255,255,.5)";
    c.fillRect(162, 132, 36, 4);
    plate(c, k.plate, 162);
    diffuser(c, 198);
    exhaust(c, 262, 211, 22, 13);
    // the wing, body coloured with black ends
    rr(c, 52, 76, 256, 12, 5);
    var w = c.createLinearGradient(0, 76, 0, 88);
    w.addColorStop(0, "#E9FCC7");
    w.addColorStop(1, k.dark);
    c.fillStyle = w;
    c.fill();
    rr(c, 44, 66, 14, 30, 4);
    c.fillStyle = "#15171C";
    c.fill();
    rr(c, 302, 66, 14, 30, 4);
    c.fill();
  }

  var DRAW = { comet: drawComet, blaze: drawBlaze, rocket: drawRocket };
  var spriteCache = {};
  /* A car from behind, drawn once into its own canvas, with or without its brake lamps lit. */
  function rear(id, brake) {
    var key = id + (brake ? ":b" : "");
    if (!spriteCache[key]) {
      var cv = canvas(CW, CH), c = cv.getContext("2d");
      DRAW[id](c, car(id), brake);
      spriteCache[key] = cv;
    }
    return spriteCache[key];
  }
  // where the exhausts are, for the nitro flames: [x, y, size] in sprite pixels
  var PIPES = { comet: [[270, 210, 19], [228, 210, 15]], blaze: [[252, 212, 20], [108, 212, 20]], rocket: [[262, 211, 22]] };

  /* --- from the side, as SVG, facing left. 480 by 190. */
  function wheel(cx, cy, k, kind, id) {
    var spokes = "", n = kind === "comet" ? 6 : kind === "blaze" ? 5 : 10;
    for (var i = 0; i < n; i++) {
      var a = (i / n) * Math.PI * 2 - Math.PI / 2;
      var x1 = (cx + Math.cos(a) * 6).toFixed(1), y1 = (cy + Math.sin(a) * 6).toFixed(1);
      var x2 = (cx + Math.cos(a) * 21).toFixed(1), y2 = (cy + Math.sin(a) * 21).toFixed(1);
      spokes += '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' +
        (kind === "comet" ? "#2B2F38" : "#CBD5E1") + '" stroke-width="' + (kind === "rocket" ? 2.6 : 5.2) + '" stroke-linecap="round"/>';
    }
    return '<g><circle cx="' + cx + '" cy="' + cy + '" r="31" fill="#0D0E12"/>' +
      '<circle cx="' + cx + '" cy="' + cy + '" r="23.5" fill="url(#' + id + '-rim)"/>' +
      '<path d="M' + (cx - 14) + ' ' + (cy - 12) + 'a18 18 0 0 1 22 -6" stroke="#DC2626" stroke-width="7" fill="none" stroke-linecap="round"/>' +
      spokes + '<circle cx="' + cx + '" cy="' + cy + '" r="5.5" fill="#E2E8F0" stroke="#1E293B" stroke-width="1.5"/>' +
      '<circle cx="' + cx + '" cy="' + cy + '" r="23.5" fill="none" stroke="#F8FAFC" stroke-opacity=".7" stroke-width="1.4"/></g>';
  }
  function side(id) {
    var k = car(id), p = "cr-" + id;
    var defs = '<defs><linearGradient id="' + p + '-paint" x1="0" y1="0" x2="0" y2="1">' +
      '<stop offset="0" stop-color="#ffffff" stop-opacity=".55"/><stop offset=".3" stop-color="#ffffff" stop-opacity="0"/>' +
      '<stop offset=".75" stop-color="#000000" stop-opacity="0"/><stop offset="1" stop-color="#000000" stop-opacity=".38"/></linearGradient>' +
      '<linearGradient id="' + p + '-glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A4E68"/><stop offset="1" stop-color="#0A0F18"/></linearGradient>' +
      '<radialGradient id="' + p + '-rim" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="' + (id === "comet" ? "#5B6170" : "#F1F5F9") + '"/>' +
      '<stop offset="1" stop-color="' + (id === "comet" ? "#16181E" : "#64748B") + '"/></radialGradient>' +
      '<radialGradient id="' + p + '-shadow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>' +
      '<filter id="' + p + '-glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6"/></filter></defs>';
    var shape, glassPath, extras = "", wing = "", lights = "";
    if (id === "comet") {
      shape = "M24 150 L22 126 Q22 112 34 108 L150 96 L196 92 L232 62 Q238 57 250 56 L328 56 Q340 57 346 64 L380 86 " +
        "L440 88 Q452 89 454 100 L456 132 Q456 150 446 152 L412 152 A40 40 0 0 0 332 152 L152 152 A40 40 0 0 0 72 152 L40 152 Q26 152 24 150 Z";
      glassPath = "M206 90 L236 64 Q240 61 250 61 L322 61 Q334 62 340 68 L366 88 Z";
      extras = '<path d="M40 112 L452 104" stroke="' + k.trim + '" stroke-width="5"/>' +
        '<path d="M44 121 L452 113" stroke="' + k.trim + '" stroke-width="3"/>' +
        '<path d="M300 140 L332 100 L360 100 L330 140 Z M346 140 L376 100 L392 100 L364 140 Z" fill="' + k.trim + '"/>' +
        '<path d="M196 94 L198 140 M290 64 L292 90" stroke="#5B6574" stroke-width="1.6" fill="none"/>' +
        '<path d="M160 100 h22" stroke="#5B6574" stroke-width="3" stroke-linecap="round"/>';
      wing = '<path d="M414 88 L406 58 M446 88 L440 58" stroke="#1C1F26" stroke-width="6" stroke-linecap="round"/>' +
        '<path d="M388 52 Q426 46 466 52 L466 60 Q426 56 388 60 Z" fill="#E2E8F0" stroke="#475569" stroke-width="1.2"/>' +
        '<rect x="458" y="38" width="14" height="30" rx="4" fill="' + k.trim + '"/>';
      lights = '<path d="M28 112 L66 106 L68 116 L30 120 Z" fill="#E0F2FE" stroke="#475569" stroke-width="1.2"/>' +
        '<circle cx="452" cy="110" r="6" fill="#DC2626" stroke="#475569" stroke-width="1"/>';
    } else if (id === "blaze") {
      shape = "M22 150 L18 128 Q18 114 32 110 C80 98 150 94 196 92 C214 80 230 62 252 58 Q300 52 336 62 C360 70 384 84 404 90 " +
        "L446 94 Q458 96 460 110 L460 134 Q460 152 446 152 L412 152 A40 40 0 0 0 332 152 L152 152 A40 40 0 0 0 72 152 L36 152 Q22 152 22 150 Z";
      glassPath = "M214 90 C228 74 240 64 256 62 Q300 57 330 66 C350 74 366 82 380 88 Z";
      extras = '<path d="M118 140 L146 112 L160 124 L188 100 L198 118 L232 98 L238 116 L282 102 L270 124 L316 116 L292 140 Z" fill="' + k.trim + '"/>' +
        '<path d="M130 140 L154 120 L166 130 L190 112 L198 128 L230 112 L232 128 L270 118 L262 132 L300 128 L284 140 Z" fill="' + k.trimDark + '"/>' +
        '<path d="M204 94 L206 140" stroke="#9A3A06" stroke-width="1.6"/>' +
        '<path d="M26 132 h40" stroke="#1E293B" stroke-width="6" stroke-linecap="round"/>';
      wing = '<path d="M414 92 Q410 52 432 46 L458 44 Q468 44 466 58 L462 94" fill="none" stroke="' + k.body + '" stroke-width="7" stroke-linejoin="round"/>' +
        '<path d="M414 92 Q410 52 432 46 L458 44 Q468 44 466 58 L462 94" fill="none" stroke="#9A3A06" stroke-width="1.6"/>';
      lights = '<path d="M24 114 L76 104 L80 112 L28 122 Z" fill="#E0F2FE" stroke="#7C2D12" stroke-width="1.2"/>' +
        '<rect x="448" y="104" width="12" height="12" rx="5" fill="#DC2626"/>';
    } else {
      shape = "M26 148 L22 124 Q22 112 36 108 C90 98 150 96 190 94 C210 78 228 62 250 58 Q296 52 330 60 C368 72 404 84 428 94 " +
        "L446 96 Q456 98 456 110 L456 132 Q456 150 444 150 L412 150 A40 40 0 0 0 332 150 L152 150 A40 40 0 0 0 72 150 L38 150 Q26 150 26 148 Z";
      glassPath = "M208 92 C224 74 238 64 254 62 Q300 56 326 64 C350 72 378 84 398 92 Z";
      extras = '<path d="M30 110 C90 99 150 97 192 95 L176 104 C140 104 90 108 36 118 Z" fill="' + k.trimDark + '"/>' +
        '<path d="M290 136 C330 110 380 104 446 112 L444 122 C390 118 340 124 300 142 Z" fill="' + k.trim + '"/>' +
        '<path d="M330 138 C360 124 400 120 444 126 L442 132 C404 130 368 134 340 142 Z" fill="#F8FAFC" fill-opacity=".85"/>' +
        '<path d="M200 96 L202 140" stroke="' + k.dark + '" stroke-width="1.6"/>';
      wing = '<path d="M430 94 L436 72" stroke="#15171C" stroke-width="6" stroke-linecap="round"/>' +
        '<path d="M414 66 L466 64 L468 72 L416 74 Z" fill="' + k.body + '" stroke="' + k.dark + '" stroke-width="1.4"/>';
      lights = '<path d="M28 116 L70 108 L72 116 L30 122 Z" fill="#E0F2FE" stroke="#1E293B" stroke-width="1.2"/>' +
        '<path d="M446 104 L456 104 L456 120 L448 120 Z" fill="#DC2626"/>';
    }
    return '<svg class="cr-side cr-side-' + id + '" viewBox="0 0 480 190" aria-hidden="true" focusable="false">' + defs +
      '<ellipse cx="240" cy="176" rx="232" ry="13" fill="url(#' + p + '-shadow)"/>' +
      '<ellipse cx="240" cy="168" rx="190" ry="9" fill="' + k.glow + '" opacity=".75" filter="url(#' + p + '-glow)"/>' +
      wing + '<path d="' + shape + '" fill="' + k.body + '"/>' + extras +
      '<path d="' + shape + '" fill="url(#' + p + '-paint)"/>' +
      '<path d="' + glassPath + '" fill="url(#' + p + '-glass)"/>' +
      '<path d="' + glassPath + '" fill="none" stroke="#0F172A" stroke-width="2"/>' +
      '<path d="M60 102 Q250 84 446 96" stroke="#FFFFFF" stroke-opacity=".55" stroke-width="2.4" fill="none"/>' +
      lights + '<path d="' + shape + '" fill="none" stroke="#0F172A" stroke-width="2.4" stroke-linejoin="round"/>' +
      wheel(112, 152, k, id, p) + wheel(372, 152, k, id, p) + "</svg>";
  }

  // ------------------------------------------------------------- the scenery
  /* Two looks for everything: sunset (0) and night (1). The race starts at
     sunset; a Grand Prix drives on into the night, lap by lap. */
  var SKY_W = 2048, SKY_H = 1024;

  function skyArt(night, seed) {
    var cv = canvas(SKY_W, SKY_H), c = cv.getContext("2d"), r = rng(seed);
    var g = c.createLinearGradient(0, 0, 0, SKY_H);
    if (night) {
      g.addColorStop(0, "#050817"); g.addColorStop(0.45, "#111647"); g.addColorStop(0.75, "#2B1D63"); g.addColorStop(1, "#5B2A73");
    } else {
      g.addColorStop(0, "#2A1A5E"); g.addColorStop(0.3, "#6A2C7E"); g.addColorStop(0.58, "#D2477A");
      g.addColorStop(0.8, "#FF8A4C"); g.addColorStop(1, "#FFD08A");
    }
    c.fillStyle = g;
    c.fillRect(0, 0, SKY_W, SKY_H);
    var i;
    if (night) {
      for (i = 0; i < 260; i++) {
        var sx = r() * SKY_W, sy = r() * SKY_H * 0.7, sr = r() * 1.6 + 0.4;
        c.fillStyle = "rgba(255,255,255," + (0.25 + r() * 0.7).toFixed(2) + ")";
        c.beginPath(); c.arc(sx, sy, sr, 0, Math.PI * 2); c.fill();
      }
      // a few bright stars with a sparkle
      for (i = 0; i < 9; i++) {
        var bx = r() * SKY_W, by = r() * SKY_H * 0.5;
        c.strokeStyle = "rgba(255,255,255,.75)"; c.lineWidth = 1.2;
        c.beginPath(); c.moveTo(bx - 7, by); c.lineTo(bx + 7, by); c.moveTo(bx, by - 7); c.lineTo(bx, by + 7); c.stroke();
      }
    } else {
      // the sun, low and soft
      var sun = c.createRadialGradient(SKY_W * 0.5, SKY_H * 0.86, 10, SKY_W * 0.5, SKY_H * 0.86, 420);
      sun.addColorStop(0, "rgba(255,248,220,1)"); sun.addColorStop(0.12, "rgba(255,226,160,.9)");
      sun.addColorStop(0.4, "rgba(255,170,110,.35)"); sun.addColorStop(1, "rgba(255,140,90,0)");
      c.fillStyle = sun;
      c.fillRect(0, 0, SKY_W, SKY_H);
    }
    // long painted clouds in streaks across the sky
    for (i = 0; i < (night ? 70 : 150); i++) {
      var y = SKY_H * (0.05 + Math.pow(r(), 1.3) * 0.72), x = r() * SKY_W;
      var len = 90 + r() * 360, th = 6 + r() * 22, ang = -0.18 + r() * 0.16;
      var blobs = [];
      for (var b = 0; b < 4; b++) blobs.push([(r() - 0.5) * len * 0.5, (r() - 0.5) * th, len * (0.35 + r() * 0.3), th * (0.4 + r() * 0.5)]);
      for (var wrap = -1; wrap <= 1; wrap++) {
      c.save();
      c.translate(x + wrap * SKY_W, y);
      c.rotate(ang);
      var cg = c.createLinearGradient(0, -th, 0, th);
      if (night) {
        cg.addColorStop(0, "rgba(120,90,190,.35)"); cg.addColorStop(1, "rgba(30,20,70,.55)");
      } else {
        var hot = y > SKY_H * 0.45;
        cg.addColorStop(0, hot ? "rgba(255,214,150,.95)" : "rgba(255,150,140,.9)");
        cg.addColorStop(0.45, hot ? "rgba(255,120,90,.85)" : "rgba(236,92,128,.8)");
        cg.addColorStop(1, "rgba(110,44,120,.75)");
      }
      c.fillStyle = cg;
      for (var k = 0; k < 4; k++) {
        c.beginPath();
        c.ellipse(blobs[k][0], blobs[k][1], blobs[k][2], blobs[k][3], 0, 0, Math.PI * 2);
        c.fill();
      }
      c.restore();
      }
    }
    // the city's glow on the horizon
    var hz = c.createLinearGradient(0, SKY_H * 0.72, 0, SKY_H);
    hz.addColorStop(0, night ? "rgba(255,60,180,0)" : "rgba(255,200,140,0)");
    hz.addColorStop(1, night ? "rgba(255,60,180,.35)" : "rgba(255,220,160,.55)");
    c.fillStyle = hz;
    c.fillRect(0, SKY_H * 0.72, SKY_W, SKY_H * 0.28);
    return cv;
  }

  /* A row of towers along the horizon, to scroll behind the road. far: the
     paler row further away. */
  function skylineArt(night, far, seed) {
    var w = 2048, h = 420, cv = canvas(w, h), c = cv.getContext("2d"), r = rng(seed);
    var base = far ? (night ? "#1C2257" : "#7A3E86") : (night ? "#0B0E26" : "#3E2254");
    var x = 0;
    while (x < w) {
      var bw = 40 + r() * (far ? 90 : 130), bh = (far ? 120 : 90) + r() * (far ? 250 : 300);
      if (r() < 0.12) bh += 80;
      c.fillStyle = base;
      c.fillRect(x, h - bh, bw + 1, bh);
      // a spire or a stepped top now and then
      if (r() < 0.25) { c.fillRect(x + bw * 0.25, h - bh - 30, bw * 0.5, 30); }
      if (r() < 0.15) {
        c.fillRect(x + bw / 2 - 2, h - bh - 70, 4, 70);
        if (night) { c.fillStyle = "#FF3B3B"; c.beginPath(); c.arc(x + bw / 2, h - bh - 72, 3, 0, Math.PI * 2); c.fill(); }
      }
      // windows
      var lit = night ? (far ? 0.35 : 0.45) : (far ? 0.05 : 0.12);
      for (var wy = h - bh + 10; wy < h - 6; wy += far ? 9 : 12) {
        for (var wx = x + 5; wx < x + bw - 6; wx += far ? 7 : 10) {
          if (r() < lit) {
            c.fillStyle = night ? (r() < 0.8 ? "rgba(255,214,120," + (0.45 + r() * 0.5).toFixed(2) + ")" : "rgba(120,220,255,.8)") :
              "rgba(255,190,140," + (0.3 + r() * 0.4).toFixed(2) + ")";
            c.fillRect(wx, wy, far ? 3 : 4, far ? 4 : 6);
          }
        }
      }
      // a neon band on some of the nearer towers at night
      if (!far && r() < 0.3) {
        var col = ["#FF2E9A", "#22D3EE", "#A78BFA", "#F59E0B"][Math.floor(r() * 4)];
        c.fillStyle = night ? col : rgba(col, 0.5);
        c.fillRect(x + 4, h - bh + 14, bw - 8, 4);
      }
      x += bw + (r() < 0.3 ? r() * 20 : 0);
    }
    return cv;
  }

  /* The things beside the road, each drawn once per look: a canvas, its
     width in the world, and where its foot is. */
  var WORDS = ["BYTE", "CODE", "PIXEL", "LOOP", "DATA", "CPU", "WIFI", "RAM", "BINARY", "TURBO", "QUIZ", "LOGIC"];
  var NEON = ["#FF2E9A", "#22D3EE", "#A78BFA", "#FACC15", "#4ADE80", "#FB923C"];

  function lampArt(night) {
    var cv = canvas(160, 640), c = cv.getContext("2d");
    if (night) {
      var gl = c.createRadialGradient(40, 60, 4, 40, 60, 70);
      gl.addColorStop(0, "rgba(255,236,190,.95)"); gl.addColorStop(0.3, "rgba(255,200,120,.45)"); gl.addColorStop(1, "rgba(255,180,100,0)");
      c.fillStyle = gl;
      c.fillRect(0, 0, 160, 160);
    }
    c.fillStyle = night ? "#2A2F45" : "#3B2E52";
    c.fillRect(128, 50, 10, 590);
    c.fillRect(120, 620, 26, 20);
    c.strokeStyle = night ? "#2A2F45" : "#3B2E52";
    c.lineWidth = 9;
    c.beginPath(); c.moveTo(133, 60); c.quadraticCurveTo(128, 40, 100, 44); c.lineTo(44, 54); c.stroke();
    rr(c, 14, 48, 56, 16, 6);
    c.fillStyle = night ? "#3B4260" : "#4A3B63";
    c.fill();
    c.fillStyle = night ? "#FFF3D6" : "#FFE1B0";
    rr(c, 20, 60, 44, 7, 3);
    c.fill();
    return cv;
  }

  function buildingArt(night, kind, seed) {
    var r = rng(seed), w = 300, h = kind === 2 ? 600 : kind === 1 ? 470 : 380, cv = canvas(w, h + 40), c = cv.getContext("2d");
    var top = 40, body = night ? ["#151938", "#1B1446", "#10263A"][kind] : ["#5B3A78", "#7A3F64", "#3F3A78"][kind];
    var g = c.createLinearGradient(0, top, w, top);
    g.addColorStop(0, body); g.addColorStop(0.7, body); g.addColorStop(1, night ? "#0A0C1E" : "#3A2550");
    c.fillStyle = g;
    c.fillRect(0, top, w, h);
    if (!night) {
      // the low sun warms one face
      var s = c.createLinearGradient(0, top, 0, top + h);
      s.addColorStop(0, "rgba(255,170,120,.35)"); s.addColorStop(1, "rgba(255,120,120,0)");
      c.fillStyle = s;
      c.fillRect(0, top, w * 0.7, h);
    }
    // windows in a grid
    var cols = kind === 1 ? 6 : 8, rows = Math.floor(h / 34);
    for (var y = 0; y < rows; y++) {
      for (var x = 0; x < cols; x++) {
        var on = r() < (night ? 0.55 : 0.25);
        c.fillStyle = on ? (night ? (r() < 0.75 ? "#FFD27A" : "#7DD3FC") : "rgba(255,200,150,.75)") : (night ? "#0B0E22" : "rgba(40,20,60,.55)");
        c.fillRect(16 + x * ((w - 32) / cols), top + 18 + y * 34, (w - 32) / cols - 10, 20);
      }
    }
    // a roof edge and a sign
    c.fillStyle = night ? "#0A0C1E" : "#2E1D45";
    c.fillRect(-2, top - 8, w + 4, 12);
    var col = NEON[Math.floor(r() * NEON.length)], word = WORDS[Math.floor(r() * WORDS.length)];
    c.save();
    c.font = "bold 46px Arial, sans-serif";
    c.textAlign = "center";
    c.textBaseline = "middle";
    var tw = Math.min(w - 40, c.measureText(word).width + 40);
    rr(c, (w - tw) / 2, top + 30, tw, 70, 12);
    c.fillStyle = night ? "rgba(10,8,30,.92)" : "rgba(30,16,46,.85)";
    c.fill();
    c.lineWidth = 4;
    c.strokeStyle = col;
    if (night) { c.shadowColor = col; c.shadowBlur = 22; }
    c.stroke();
    c.fillStyle = night ? "#FFFFFF" : col;
    c.fillText(word, w / 2, top + 66);
    c.restore();
    return cv;
  }

  function palmArt(night) {
    var cv = canvas(260, 620), c = cv.getContext("2d"), col = night ? "#0A0C1E" : "#2B1638";
    c.strokeStyle = col;
    c.lineCap = "round";
    c.lineWidth = 16;
    c.beginPath(); c.moveTo(130, 620); c.quadraticCurveTo(150, 360, 120, 120); c.stroke();
    c.fillStyle = col;
    for (var i = 0; i < 9; i++) {
      var a = -Math.PI / 2 + (i - 4) * 0.42, len = 110 + (i % 2) * 20;
      c.save();
      c.translate(120, 120);
      c.rotate(a + Math.PI / 2);
      c.beginPath();
      c.moveTo(0, 0);
      c.quadraticCurveTo(len * 0.5, -26, len, 24);
      c.quadraticCurveTo(len * 0.5, -4, 0, 8);
      c.fill();
      c.restore();
    }
    return cv;
  }

  function boardArt(night, word, col) {
    var cv = canvas(420, 420), c = cv.getContext("2d");
    c.fillStyle = night ? "#20243A" : "#3B2E52";
    c.fillRect(70, 200, 14, 220);
    c.fillRect(336, 200, 14, 220);
    rr(c, 10, 40, 400, 170, 16);
    c.fillStyle = night ? "#0B0A1E" : "#24163A";
    c.fill();
    c.save();
    c.lineWidth = 6;
    c.strokeStyle = col;
    if (night) { c.shadowColor = col; c.shadowBlur = 26; }
    c.stroke();
    c.font = "italic bold 92px Arial, sans-serif";
    c.textAlign = "center";
    c.textBaseline = "middle";
    c.fillStyle = night ? "#FFFFFF" : col;
    c.fillText(word, 210, 128, 360);
    c.restore();
    return cv;
  }

  var ART = null;
  /* Every picture the race needs, drawn the first time it is wanted. */
  function art() {
    if (ART) return ART;
    ART = { sky: [skyArt(false, 11), skyArt(true, 12)],
            far: [skylineArt(false, true, 21), skylineArt(true, true, 22)],
            near: [skylineArt(false, false, 31), skylineArt(true, false, 32)],
            lamp: [lampArt(false), lampArt(true)],
            palm: [palmArt(false), palmArt(true)],
            house: [], board: [] };
    for (var i = 0; i < 6; i++) ART.house.push([buildingArt(false, i % 3, 40 + i), buildingArt(true, i % 3, 40 + i)]);
    for (var j = 0; j < 8; j++) {
      var w = WORDS[(j * 5) % WORDS.length], col = NEON[j % NEON.length];
      ART.board.push([boardArt(false, w, col), boardArt(true, w, col)]);
    }
    return ART;
  }
  // world widths, in road units, of each kind of thing
  var SIZE = { lamp: 1000, palm: 1700, house: 4200, board: 2900 };

  // ------------------------------------------------------------- the road
  var SEG = 200, ROAD = 2600, CAM_H = 2000, DEPTH = 1 / Math.tan(50 * Math.PI / 180);
  var PLAYER_Z = CAM_H * DEPTH;      // how far ahead of the camera the player's car sits
  var DRAW_N = 380;                  // segments drawn ahead
  var CAR_W = 1080;                  // a car's sprite, in world units
  var RUMBLE = 3;                    // segments to a stripe of kerb
  var BASE = 10000;                  // cruising speed, world units a second
  var LANE_X = [-2 / 3, 0, 2 / 3];   // the lane centres, as a share of half the road
  var GANTRY_H = 3400;               // the gantry's beam, above the road

  function buildTrack(seed) {
    var r = rng(seed), segs = [], y = 0;
    function piece(enter, hold, leave, curve, hill) {
      var n = enter + hold + leave, y0 = y;
      for (var i = 0; i < n; i++) {
        var cv = i < enter ? curve * ease(i / enter) : i < enter + hold ? curve : curve * ease(1 - (i - enter - hold) / leave);
        var ya = y0 + hill * ease(i / n), yb = y0 + hill * ease((i + 1) / n);
        segs.push({ i: segs.length, curve: cv, y1: ya, y2: yb, sprites: [], gate: null });
      }
      y = y0 + hill;
    }
    piece(0, 60, 0, 0, 0);    // the start: straight and flat
    for (var k = 0; k < 34; k++) {
      var kind = r();
      var len = 40 + Math.floor(r() * 70);
      var hill = r() < 0.45 ? (r() - 0.5) * 2 * (16 + r() * 34) * SEG : 0;
      if (Math.abs(y + hill) > 70 * SEG) hill = -y * 0.6;
      if (kind < 0.3) piece(20, len, 20, 0, hill);
      else piece(25, len, 25, (r() < 0.5 ? -1 : 1) * (1.5 + r() * 3.5), hill);
    }
    piece(30, 40, 30, 0, -y);  // back down to the start's height
    // the things beside the road
    // city blocks and open boulevards take turns, so the sky shows between the towers
    for (var i = 0; i < segs.length; i++) {
      var s = segs[i], city = Math.floor(i / 260) % 2 === 1;
      if (i < 20) continue;
      if (i % 14 === 0) { s.sprites.push({ k: "lamp", v: 0, x: -1.2, flip: false }); s.sprites.push({ k: "lamp", v: 0, x: 1.2, flip: true }); }
      if (city && i % 8 === 0) {
        if (r() < 0.8) s.sprites.push({ k: "house", v: Math.floor(r() * 6), x: -(3.1 + r() * 1.8), flip: false });
        if (r() < 0.8) s.sprites.push({ k: "house", v: Math.floor(r() * 6), x: 3.1 + r() * 1.8, flip: false });
      }
      if (!city && i % 7 === 3) {
        s.sprites.push({ k: "palm", v: 0, x: -(1.55 + r() * 0.35), flip: r() < 0.5 });
        s.sprites.push({ k: "palm", v: 0, x: 1.55 + r() * 0.35, flip: r() < 0.5 });
      }
      if (i % 60 === 30) s.sprites.push({ k: "board", v: Math.floor(r() * 8), x: (r() < 0.5 ? -1 : 1) * 1.9, flip: false });
    }
    return segs;
  }

  /* Colours for sunset (0) and night (1): road, kerb, lines, verge, fog. */
  var LOOK = [
    { road: ["#3B3346", "#433A50"], kerb: ["#E5484D", "#F4F1EA"], line: "#F8F1E4", edge: "#FFE6B8", walk: ["#5C4A6E", "#644F77"],
      ground: ["#35264A", "#3A2A50"], fog: "#F2A07B" },
    { road: ["#171B2A", "#1C2132"], kerb: ["#B91C3A", "#D7DAE4"], line: "#E9ECF5", edge: "#FACC15", walk: ["#23273D", "#282C44"],
      ground: ["#0B0D1D", "#0E1022"], fog: "#2A1D52" }
  ];
  function lookAt(t) {
    var a = LOOK[0], b = LOOK[1], f = function (x, y) { return mix(x, y, t); };
    return { road: [f(a.road[0], b.road[0]), f(a.road[1], b.road[1])], kerb: [f(a.kerb[0], b.kerb[0]), f(a.kerb[1], b.kerb[1])],
             line: f(a.line, b.line), edge: f(a.edge, b.edge), walk: [f(a.walk[0], b.walk[0]), f(a.walk[1], b.walk[1])],
             ground: [f(a.ground[0], b.ground[0]), f(a.ground[1], b.ground[1])], fog: f(a.fog, b.fog), fogHex: t < 0.5 ? a.fog : b.fog };
  }

  // ------------------------------------------------------------- the scene
  /* Draws one frame of the race. state: where the cars are and what they
     are doing, the gates on the road, the time of day. */
  function Scene(cv) {
    this.cv = cv;
    this.c = cv.getContext("2d");
    this.track = buildTrack(7);
    this.n = this.track.length;
    this.art = art();
    this.skyX = 0;
    this.farX = 0;
    this.nearX = 0;
  }
  Scene.prototype.size = function () {
    var cv = this.cv, dpr = Math.min(2, window.devicePixelRatio || 1);
    var w = Math.max(200, Math.round((cv.clientWidth || cv.width) * dpr)), h = Math.max(150, Math.round((cv.clientHeight || cv.height) * dpr));
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    this.W = cv.width; this.H = cv.height;
  };
  Scene.prototype.seg = function (d) { return this.track[((Math.floor(d / SEG) % this.n) + this.n) % this.n]; };
  Scene.prototype.roadY = function (d) {
    var s = this.seg(d), f = (d / SEG) - Math.floor(d / SEG);
    return lerp(s.y1, s.y2, f);
  };
  // put a thing that is d along the road and x across it on the screen
  Scene.prototype.drawSky = function (t) {
    var c = this.c, W = this.W, H = this.H, A = this.art;
    var horizon = H * 0.5;
    var skyH = horizon + H * 0.06, scale = skyH / (SKY_H * 0.92), sw = SKY_W * scale;
    var ox = ((this.skyX % sw) + sw) % sw;
    for (var v = 0; v < 2; v++) {
      var a = v === 0 ? 1 : t;
      if (a <= 0.01) continue;
      c.globalAlpha = a;
      for (var x = -ox; x < W; x += sw) c.drawImage(A.sky[v], x, 0, sw, skyH);
    }
    c.globalAlpha = 1;
    // two rows of towers on the horizon
    var rows = [[A.far, this.farX, 0.55], [A.near, this.nearX, 0.62]];
    for (var r = 0; r < 2; r++) {
      var img = rows[r][0], hh = H * rows[r][2] * 0.42, ww = img[0].width * (hh / img[0].height);
      var o = ((rows[r][1] % ww) + ww) % ww;
      for (var v2 = 0; v2 < 2; v2++) {
        var a2 = v2 === 0 ? 1 : t;
        if (a2 <= 0.01) continue;
        c.globalAlpha = a2;
        for (var x2 = -o; x2 < W; x2 += ww) c.drawImage(img[v2], x2, horizon + H * 0.02 - hh, ww, hh);
      }
    }
    c.globalAlpha = 1;
  };

  /* One frame. st: { d: the player's distance, x: across (-1 to 1), camX,
     t: night, cars: [{ id, d, x, brake, boost, tilt, spin, me }], gates:
     [{ d, letters, finish }], fx }. */
  Scene.prototype.draw = function (st) {
    this.size();
    var c = this.c, W = this.W, H = this.H, A = this.art, t = clamp(st.t || 0, 0, 1), L = lookAt(t);
    var camD = st.d - PLAYER_Z, base = Math.floor(camD / SEG), baseF = camD / SEG - base;
    var camY = this.roadY(st.d) + CAM_H, camX = (st.camX === undefined ? st.x : st.camX) * ROAD;
    var depth = DEPTH * (st.fov || 1);
    this.drawSky(t);
    var halfW = W / 2, halfH = H / 2;
    var maxY = H, x = 0, s0 = this.track[((base % this.n) + this.n) % this.n], dx = -(s0.curve * baseF);
    var proj = this.proj || (this.proj = []);
    var i, n;
    for (n = 0; n < DRAW_N; n++) {
      var s = this.track[(((base + n) % this.n) + this.n) % this.n];
      var z1 = (base + n) * SEG - camD, z2 = z1 + SEG;
      var p = proj[n] || (proj[n] = {});
      p.s = s;
      p.clip = maxY;
      var sc1 = depth / Math.max(z1, 1), sc2 = depth / z2;
      p.x1 = Math.round(halfW + sc1 * (-camX + x) * halfW); p.y1 = Math.round(halfH - sc1 * (s.y1 - camY) * halfH); p.w1 = sc1 * ROAD * halfW;
      p.x2 = Math.round(halfW + sc2 * (-camX + x + dx) * halfW); p.y2 = Math.round(halfH - sc2 * (s.y2 - camY) * halfH); p.w2 = sc2 * ROAD * halfW;
      p.sc1 = sc1; p.z1 = z1;
      p.vis = !(z1 <= depth || p.y2 >= p.y1 || p.y2 >= maxY);
      x += dx;
      dx += s.curve;
      if (!p.vis) continue;
      var fog = 1 - Math.exp(-Math.pow(n / DRAW_N, 2) * 4.2);
      var alt = Math.floor((base + n) / RUMBLE) % 2;
      // the verge, the pavement, the kerbs, the road and its lines
      var yb = p.y1 + 1;
      c.fillStyle = L.ground[alt];
      c.fillRect(0, p.y2, W, yb - p.y2);
      var k1 = p.w1 * 0.1, k2 = p.w2 * 0.1, wk1 = p.w1 * 0.42, wk2 = p.w2 * 0.42;
      c.fillStyle = L.walk[alt];
      poly(c, [p.x1 - p.w1 - k1 - wk1, yb, p.x1 + p.w1 + k1 + wk1, yb, p.x2 + p.w2 + k2 + wk2, p.y2, p.x2 - p.w2 - k2 - wk2, p.y2]);
      c.fill();
      c.fillStyle = L.kerb[alt];
      poly(c, [p.x1 - p.w1 - k1, yb, p.x1 + p.w1 + k1, yb, p.x2 + p.w2 + k2, p.y2, p.x2 - p.w2 - k2, p.y2]);
      c.fill();
      c.fillStyle = L.road[alt];
      poly(c, [p.x1 - p.w1, yb, p.x1 + p.w1, yb, p.x2 + p.w2, p.y2, p.x2 - p.w2, p.y2]);
      c.fill();
      // edge lines all the way, lane lines in dashes
      var e1 = Math.max(1, p.w1 * 0.025), e2 = Math.max(1, p.w2 * 0.025);
      c.fillStyle = L.edge;
      poly(c, [p.x1 - p.w1 * 0.95 - e1, p.y1, p.x1 - p.w1 * 0.95 + e1, p.y1, p.x2 - p.w2 * 0.95 + e2, p.y2, p.x2 - p.w2 * 0.95 - e2, p.y2]);
      c.fill();
      poly(c, [p.x1 + p.w1 * 0.95 - e1, p.y1, p.x1 + p.w1 * 0.95 + e1, p.y1, p.x2 + p.w2 * 0.95 + e2, p.y2, p.x2 + p.w2 * 0.95 - e2, p.y2]);
      c.fill();
      if (alt) {
        c.fillStyle = L.line;
        for (var ln = 1; ln < 3; ln++) {
          var lx1 = p.x1 - p.w1 + (p.w1 * 2 / 3) * ln, lx2 = p.x2 - p.w2 + (p.w2 * 2 / 3) * ln;
          var l1 = Math.max(1, p.w1 * 0.022), l2 = Math.max(1, p.w2 * 0.022);
          poly(c, [lx1 - l1, p.y1, lx1 + l1, p.y1, lx2 + l2, p.y2, lx2 - l2, p.y2]);
          c.fill();
        }
      }
      // a chequered line across the road at the finish
      var g = st.gates && this.gateAt(st.gates, base + n);
      if (g && g.finish) {
        var sq = 10;
        for (var q = 0; q < sq; q++) {
          for (var row = 0; row < 2; row++) {
            c.fillStyle = (q + row) % 2 ? "#F8FAFC" : "#0F172A";
            var fa = q / sq, fb = (q + 1) / sq, ya = lerp(p.y1, p.y2, row / 2), yb = lerp(p.y1, p.y2, (row + 1) / 2);
            var xa1 = lerp(p.x1, p.x2, row / 2) - lerp(p.w1, p.w2, row / 2), wa = 2 * lerp(p.w1, p.w2, row / 2);
            var xb1 = lerp(p.x1, p.x2, (row + 1) / 2) - lerp(p.w1, p.w2, (row + 1) / 2), wb = 2 * lerp(p.w1, p.w2, (row + 1) / 2);
            poly(c, [xa1 + wa * fa, ya, xa1 + wa * fb, ya, xb1 + wb * fb, yb, xb1 + wb * fa, yb]);
            c.fill();
          }
        }
      }
      if (fog > 0.01) {
        c.globalAlpha = fog;
        c.fillStyle = L.fog;
        c.fillRect(0, p.y2, W, yb - p.y2);
        c.globalAlpha = 1;
      }
      maxY = p.y2;
    }
    // things beside the road, gates and cars, from far to near
    var cars = st.cars || [], byN = {};
    for (i = 0; i < cars.length; i++) {
      var k = cars[i];
      if (k.me) continue;
      var rel = k.d - camD;
      if (rel < depth * 1.2 || rel > (DRAW_N - 1) * SEG) continue;
      var nn = Math.floor(rel / SEG + baseF);
      (byN[nn] = byN[nn] || []).push(k);
    }
    for (n = DRAW_N - 1; n >= 0; n--) {
      var pr = proj[n];
      if (!pr || !pr.s) continue;
      var sp = pr.s.sprites;
      if (pr.z1 > depth) {
        for (i = 0; i < sp.length; i++) this.sprite(sp[i], pr, t);
        var gg = st.gates && this.gateAt(st.gates, base + n);
        if (gg) this.gantry(gg, pr, t, st.time || 0);
      }
      var here = byN[n];
      if (here) {
        here.sort(function (a, b) { return b.d - a.d; });
        for (i = 0; i < here.length; i++) this.carOnRoad(here[i], pr, camD, depth, t, st.time || 0);
      }
    }
    // the player's car, nearest of all
    for (i = 0; i < cars.length; i++) if (cars[i].me) this.player(cars[i], st, depth, t);
  };

  Scene.prototype.gateAt = function (gates, segN) {
    for (var i = 0; i < gates.length; i++) if (Math.floor(gates[i].d / SEG) === segN) return gates[i];
    return null;
  };

  Scene.prototype.sprite = function (o, p, t) {
    var A = this.art, img = o.k === "house" ? A.house[o.v] : o.k === "board" ? A.board[o.v] : A[o.k];
    if (!img) return;
    var c = this.c, W = this.W;
    var dw = SIZE[o.k] * p.sc1 * W / 2, dh = dw * img[0].height / img[0].width;
    var dx = p.x1 + p.sc1 * o.x * ROAD * W / 2 - dw / 2, dy = p.y1 - dh;
    if (dx > W || dx + dw < 0 || dw < 1) return;
    var clipH = Math.max(0, dy + dh - p.clip);
    if (clipH >= dh) return;
    for (var v = 0; v < 2; v++) {
      var a = v === 0 ? 1 - t : t;
      if (a <= 0.02) continue;
      c.globalAlpha = a;
      var src = img[v], sh = src.height * (1 - clipH / dh);
      if (o.flip) {
        c.save();
        c.translate(dx + dw, dy);
        c.scale(-1, 1);
        c.drawImage(src, 0, 0, src.width, sh, 0, 0, dw, dh - clipH);
        c.restore();
      } else c.drawImage(src, 0, 0, src.width, sh, dx, dy, dw, dh - clipH);
    }
    c.globalAlpha = 1;
    // at night a lamp shines on the wet road below it
    if (o.k === "lamp" && t > 0.35 && clipH === 0) {
      var lx = o.flip ? dx + dw * 0.75 : dx + dw * 0.25, rw = dw * 0.22, rh = dh * 0.42;
      c.save();
      c.translate(lx, p.y1);
      c.scale(1, rh / rw);
      var gr = c.createRadialGradient(0, 0, 0, 0, 0, rw);
      gr.addColorStop(0, "rgba(255,206,140," + (0.3 * t).toFixed(3) + ")");
      gr.addColorStop(1, "rgba(255,206,140,0)");
      c.globalCompositeOperation = "lighter";
      c.fillStyle = gr;
      c.beginPath();
      c.arc(0, 0, rw, 0, Math.PI);
      c.fill();
      c.restore();
    }
  };

  /* A gantry over the road, an answer's letter above each lane, or the finish. */
  Scene.prototype.gantry = function (g, p, t, time) {
    var c = this.c, W = this.W, sc = p.sc1, x = p.x1, y = p.y1, w = p.w1;
    var hPx = GANTRY_H * sc * W / 2, beamH = Math.max(2, hPx * 0.09), poleW = Math.max(2, w * 0.05);
    if (w < 6) return;
    c.save();
    c.beginPath();
    c.rect(0, 0, W, p.clip);
    c.clip();
    var lx = x - w * 1.12, rx = x + w * 1.12, top = y - hPx;
    var steel = c.createLinearGradient(0, top, 0, y);
    steel.addColorStop(0, t > 0.5 ? "#3A4160" : "#5A4A72");
    steel.addColorStop(1, t > 0.5 ? "#1A1E30" : "#2E2342");
    c.fillStyle = steel;
    c.fillRect(lx - poleW / 2, top, poleW, hPx);
    c.fillRect(rx - poleW / 2, top, poleW, hPx);
    c.fillRect(lx - poleW / 2, top - beamH * 0.5, rx - lx + poleW, beamH);
    // the truss
    c.strokeStyle = t > 0.5 ? "#59627F" : "#7B6A96";
    c.lineWidth = Math.max(1, beamH * 0.12);
    c.beginPath();
    var steps = 14;
    for (var i = 0; i < steps; i++) {
      var ax = lerp(lx, rx, i / steps), bx = lerp(lx, rx, (i + 1) / steps);
      c.moveTo(ax, top - beamH * 0.45); c.lineTo(bx, top + beamH * 0.45);
    }
    c.stroke();
    if (g.finish) {
      // a chequered banner
      var bh = beamH * 2.6, n = 16;
      for (var j = 0; j < n; j++) {
        for (var row = 0; row < 2; row++) {
          c.fillStyle = (j + row) % 2 ? "#F8FAFC" : "#0F172A";
          c.fillRect(lerp(lx, rx, j / n), top + beamH * 0.5 + row * bh / 2, (rx - lx) / n + 1, bh / 2 + 1);
        }
      }
      var fw = (rx - lx) * 0.36;
      rr(c, x - fw / 2, top + beamH * 0.5 + bh * 0.08, fw, bh * 0.84, bh * 0.12);
      c.fillStyle = "#DC2626";
      c.fill();
      c.fillStyle = "#FFFFFF";
      c.font = "italic bold " + Math.round(bh * 0.6) + "px Arial, sans-serif";
      c.textAlign = "center";
      c.textBaseline = "middle";
      c.fillText("FINISH", x, top + beamH * 0.5 + bh * 0.52, fw * 0.9);
      c.restore();
      return;
    }
    // three lit panels, A, B and C, one over each lane
    var cols = ["#22D3EE", "#F472B6", "#FBBF24"], letters = g.letters || ["A", "B", "C"];
    var pw = w * 2 / 3 * 0.8, ph = pw * 0.5;
    for (var k = 0; k < 3; k++) {
      var cx = x + LANE_X[k] * w, py = top + beamH * 0.5;
      var picked = g.pick === k, faded = g.result !== undefined && g.right !== k;
      c.save();
      if (t > 0.3 || picked) { c.shadowColor = cols[k]; c.shadowBlur = Math.max(4, pw * (picked ? 0.25 : 0.14)); }
      rr(c, cx - pw / 2, py, pw, ph, ph * 0.16);
      c.fillStyle = faded ? "rgba(20,20,35,.85)" : "rgba(8,10,26,.92)";
      c.fill();
      c.lineWidth = Math.max(1.5, pw * (picked ? 0.05 : 0.03));
      c.strokeStyle = faded ? "#475569" : cols[k];
      c.stroke();
      c.restore();
      c.fillStyle = faded ? "#64748B" : cols[k];
      c.font = "bold " + Math.round(ph * 0.66) + "px Arial, sans-serif";
      c.textAlign = "center";
      c.textBaseline = "middle";
      c.fillText(letters[k], cx, py + ph * 0.54);
      if (g.result !== undefined && g.right === k) {
        // a tick on the right answer once the cars are through
        c.strokeStyle = "#4ADE80";
        c.lineWidth = Math.max(2, ph * 0.1);
        c.beginPath();
        c.moveTo(cx + pw * 0.22, py + ph * 0.5); c.lineTo(cx + pw * 0.3, py + ph * 0.66); c.lineTo(cx + pw * 0.44, py + ph * 0.3);
        c.stroke();
      }
    }
    c.restore();
  };

  /* A rival on the road, from behind. */
  Scene.prototype.carOnRoad = function (k, p, camD, depth, t, time) {
    var c = this.c, W = this.W, H = this.H;
    var rel = k.d - camD, sc = depth / rel;
    var f = clamp((k.d / SEG) - Math.floor(k.d / SEG), 0, 1);
    var sx = lerp(p.x1, p.x2, f), sy = lerp(p.y1, p.y2, f), sw = lerp(p.w1, p.w2, f);
    var dw = CAR_W * sc * W / 2, dh = dw * CH / CW;
    var cx = sx + k.x * sw;
    if (cx + dw < 0 || cx - dw > W || dw < 2) return;
    if (sy - dh > p.clip) return;
    c.save();
    c.beginPath();
    c.rect(0, 0, W, p.clip);
    c.clip();
    this.carSprite(k, cx, sy + dh * 0.055, dw, t, time);
    c.restore();
  };

  /* A car's picture at a place on the screen: x its middle, y its wheels. */
  Scene.prototype.carSprite = function (k, x, y, dw, t, time) {
    var c = this.c, img = rear(k.id, !!k.brake), dh = dw * CH / CW, K = car(k.id);
    // the glow underneath, brighter at night
    var ga = 0.25 + 0.55 * t;
    var ug = c.createRadialGradient(x, y - dh * 0.03, dw * 0.05, x, y - dh * 0.03, dw * 0.62);
    ug.addColorStop(0, rgba(K.glow, ga));
    ug.addColorStop(1, rgba(K.glow, 0));
    c.save();
    c.globalCompositeOperation = "lighter";
    c.fillStyle = ug;
    c.beginPath();
    c.ellipse(x, y - dh * 0.02, dw * 0.62, dh * 0.16, 0, 0, Math.PI * 2);
    c.fill();
    c.restore();
    c.save();
    c.translate(x, y);
    var tilt = (k.tilt || 0) + (k.spin ? Math.sin(time * 26) * 0.07 * k.spin : 0);
    c.rotate(tilt);
    c.drawImage(img, -dw / 2, -dh * (236 / CH), dw, dh);
    if (k.boost > 0.02) this.flames(k, dw, dh, time);
    c.restore();
  };

  Scene.prototype.flames = function (k, dw, dh, time) {
    var c = this.c, s = dw / CW, pipes = PIPES[k.id], K = car(k.id);
    c.save();
    c.globalCompositeOperation = "lighter";
    for (var i = 0; i < pipes.length; i++) {
      var px = (pipes[i][0] - CW / 2) * s, py = (pipes[i][1] - 236) * s, r = pipes[i][2] * s;
      var len = r * (2.6 + Math.sin(time * 40 + i * 2) * 0.6 + Math.sin(time * 67 + i) * 0.4) * k.boost;
      var g = c.createRadialGradient(px, py, r * 0.2, px, py + len * 0.5, len);
      g.addColorStop(0, "rgba(255,255,255,.95)");
      g.addColorStop(0.25, rgba(K.flame, 0.9));
      g.addColorStop(0.6, "rgba(59,130,246,.55)");
      g.addColorStop(1, "rgba(59,130,246,0)");
      c.fillStyle = g;
      c.beginPath();
      c.moveTo(px - r * 0.8, py);
      c.quadraticCurveTo(px - r * 1.1, py + len * 0.6, px, py + len);
      c.quadraticCurveTo(px + r * 1.1, py + len * 0.6, px + r * 0.8, py);
      c.closePath();
      c.fill();
    }
    c.restore();
  };

  /* The player's car, at the foot of the screen. */
  Scene.prototype.player = function (k, st, depth, t) {
    var W = this.W, H = this.H, sc = depth / PLAYER_Z;
    var dw = CAR_W * sc * W / 2;
    var roadHalf = sc * ROAD * W / 2;
    var x = W / 2 + (k.x - (st.camX === undefined ? k.x : st.camX)) * roadHalf;
    var y = H - H * 0.035 + (k.bounce || 0) * H * 0.004;
    this.carSprite(k, x, y, dw, t, st.time || 0);
  };

  // ------------------------------------------------------------- the race
  var CAR_LEN = 2300;      // nose to tail, in world units: closer than this in a lane and the cars touch
  var BOOST_GAIN = 0.42;   // nitro adds this share of cruising speed
  var SPIN_LOSS = 0.5;     // a wrong lane takes this share away while the car slides
  var SPIN_TIME = 1.5;

  function standing(n) { return n + (n === 1 ? "st" : n === 2 ? "nd" : n === 3 ? "rd" : "th"); }

  /* A race on the canvas. o: { car: the player's car, calm: less motion,
     rivals: [accuracy, accuracy], how often each of the two other cars gets
     nitro at a gantry, pace: how many times the usual speed, night: 0 to 1,
     onGate(lane, gate), onFinish(result), onPass(place), onBump(),
     onAutoPause(), sound(name) }. The page asks the questions: ask() puts a
     gantry on the road, the world says which lane the car went under, and
     result() says whether that was right. */
  function world(cv, o) {
    o = o || {};
    var scene = new Scene(cv), calm = !!o.calm, r = rng((Date.now() & 0xffff) + 17);
    var accs = o.rivals || [0.8, 0.6];
    var cruise = BASE * (o.pace || 1);   // this level's cruising speed
    function make(id, d, lane, me, acc) {
      var K = car(id);
      return { id: id, name: K.name, d: d, x: LANE_X[lane], lane: lane, v: 0, boostT: 0, boost: 0, spinT: 0, spin: 0,
               brake: false, tilt: 0, me: me, acc: acc || 0, wander: 1 + r() * 3, done: null, wob: r() * 6,
               top: K.stats.speed === 3 ? 1.03 : 1, grip: K.stats.grip === 3 ? 1.35 : 1, nitro: K.stats.boost === 3 ? 2.6 : 2.1 };
    }
    var start = 4000;
    var me = make(o.car || "comet", start, 1, true);
    var rivals = CARS.filter(function (k) { return k.id !== me.id; }).map(function (k, i) {
      return make(k.id, start + 2400 * (i + 1), i === 0 ? 0 : 2, false, accs[i] === undefined ? 0.7 : accs[i]);
    });
    var cars = [me].concat(rivals);
    var gates = [], running = false, paused = false, dead = false, raf = 0, last = 0, time = 0;
    var t = o.night || 0, tTarget = t, scale = 1, hold = null, lights = -1, lightsT = 0, shake = 0, lastPlace = 3;
    var camX = me.x, finished = [], bumpT = 0, lines = [];

    function speedOf(k) {
      var base = cruise * (calm ? 0.82 : 1) * k.top;
      var wob = k.me ? 1 : 1 + Math.sin(time * 0.7 + k.wob) * 0.015;
      // a car close behind another in the same lane is pulled along in its slipstream
      var draft = 1;
      for (var i = 0; i < cars.length; i++) {
        var j = cars[i], gap = j.d - k.d;
        if (j !== k && gap > CAR_LEN && gap < CAR_LEN * 4 && Math.abs(j.x - k.x) < 0.3) draft = 1.035;
      }
      return base * wob * draft * (1 + BOOST_GAIN * k.boost) * (1 - SPIN_LOSS * k.spin);
    }
    function laneOf(k) {
      var best = 0;
      for (var i = 1; i < 3; i++) if (Math.abs(k.x - LANE_X[i]) < Math.abs(k.x - LANE_X[best])) best = i;
      return best;
    }
    // a lane is free when no other car close by is in it, or moving into it
    function free(k, lane) {
      for (var i = 0; i < cars.length; i++) {
        var j = cars[i];
        if (j !== k && Math.abs(j.d - k.d) < CAR_LEN * 2.2 && (laneOf(j) === lane || j.lane === lane)) return false;
      }
      return true;
    }
    function place() {
      var ahead = 0;
      for (var i = 0; i < rivals.length; i++) {
        var k = rivals[i];
        if (me.done !== null) { if (k.done !== null && k.done < me.done) ahead += 1; }
        else if (k.done !== null || k.d > me.d) ahead += 1;
      }
      return ahead + 1;
    }

    function gateCross(k, g) {
      var lane = laneOf(k);
      if (g.finish) {
        k.done = time;
        finished.push(k.id);
        if (k.me && o.onFinish) o.onFinish({ place: place(), order: finished.slice() });
        return;
      }
      if (k.me) {
        g.pick = lane;
        if (o.onGate) o.onGate(lane, g);
      }
      // a rival's nitro is its own roll of the dice, whatever lane it is in,
      // so a rival that goes through first gives nothing away
      else if (r() < k.acc) boostCar(k);
      else spinCar(k);
    }
    function boostCar(k) {
      k.boostT = k.nitro;
      if (k.me) { if (o.sound) o.sound("boost"); if (!calm) shake = Math.max(shake, 0.35); }
    }
    function spinCar(k) {
      k.spinT = SPIN_TIME;
      if (k.me) { if (o.sound) o.sound("skid"); if (!calm) shake = Math.max(shake, 1); }
    }

    function update(dt, realDt) {
      time += dt;
      // the time of day eases towards where it is going
      t += clamp(tTarget - t, -dt * 0.12, dt * 0.12);
      for (var i = 0; i < cars.length; i++) {
        var k = cars[i];
        k.boostT = Math.max(0, k.boostT - dt);
        k.spinT = Math.max(0, k.spinT - dt);
        k.boost += ((k.boostT > 0 ? 1 : 0) - k.boost) * Math.min(1, dt * 5);
        k.spin += ((k.spinT > 0 ? 1 : 0) - k.spin) * Math.min(1, dt * 7);
        var want = running ? speedOf(k) : 0;
        var acc = want > k.v ? (k.v < cruise * 0.5 ? 0.9 : 1.6) : 3.2;
        k.v += (want - k.v) * Math.min(1, dt * acc);
        k.brake = want < k.v * 0.92 || k.spin > 0.2;
        // A rival never sees the answers. It changes lane now and then, at
        // moments of its own that have nothing to do with the gantries, and
        // moves over when a car close by is in its lane, so the lane it is in
        // says nothing about which answer is right.
        if (!k.me && running) {
          k.wander -= dt;
          if (!free(k, laneOf(k))) {
            for (var l = 0; l < 3; l++) if (Math.abs(l - k.lane) === 1 && free(k, l)) { k.lane = l; break; }
          } else if (k.wander <= 0) {
            k.wander = 1.2 + r() * 3.8;
            var to = Math.floor(r() * 3), clear = to !== k.lane;
            for (var m = Math.min(to, k.lane); clear && m <= Math.max(to, k.lane); m++) if (m !== k.lane && !free(k, m)) clear = false;
            if (clear) k.lane = to;
          }
        }
        // the player steers in real time, even while the race waits for an answer
        var tx = LANE_X[k.lane], side = 2.9 * k.grip * (k.me ? realDt : dt);
        var before = k.x;
        k.x += clamp(tx - k.x, -side, side);
        k.tilt += (((k.x - before) / Math.max(dt, 0.001)) * 0.045 - k.tilt) * Math.min(1, dt * 10);
        var was = k.d;
        k.d += k.v * dt;
        for (var q = 0; q < gates.length; q++) if (was < gates[q].d && k.d >= gates[q].d) gateCross(k, gates[q]);
      }
      // cars that touch: the one behind is held back
      for (var a = 0; a < cars.length; a++) {
        for (var b = 0; b < cars.length; b++) {
          var A = cars[a], B = cars[b];
          if (A === B || Math.abs(A.x - B.x) > 0.42) continue;
          var gap = B.d - A.d;
          if (gap > 0 && gap < CAR_LEN) {
            A.d = B.d - CAR_LEN;
            if (A.v > B.v) {
              A.v = B.v * 0.96;
              if ((A.me || B.me) && time - bumpT > 0.8) {
                bumpT = time;
                if (!calm) shake = Math.max(shake, 0.5);
                if (o.onBump) o.onBump();
              }
            }
          }
        }
      }

      // overtaking, and being overtaken
      var p = place();
      if (p !== lastPlace && o.onPass && running && me.done === null) o.onPass(p, lastPlace);
      lastPlace = p;
      camX += (me.x - camX) * Math.min(1, dt * 6);
      shake = Math.max(0, shake - dt * 2.2);
      // streaks of speed while the nitro burns
      if (!calm && me.boost > 0.3) {
        for (var s = 0; s < 2; s++) if (r() < me.boost * scale) lines.push({ a: r() * Math.PI * 2, d: 0.5 + r() * 0.25, life: 0.3 });
      }
      for (var li = lines.length - 1; li >= 0; li--) {
        lines[li].d += dt * 2.6;
        lines[li].life -= dt;
        if (lines[li].life <= 0) lines.splice(li, 1);
      }
      scene.skyX += me.v * dt * scene.seg(me.d).curve * 0.0016;
      scene.farX += me.v * dt * scene.seg(me.d).curve * 0.0026;
      scene.nearX += me.v * dt * scene.seg(me.d).curve * 0.0036;
      // gates well behind every car are cleared away
      gates = gates.filter(function (gt) { return cars.some(function (k) { return k.d < gt.d + SEG * 4; }) || gt.d > me.d - SEG * 4; });
    }

    function hud() {
      var c = scene.c, W = scene.W, H = scene.H, u = Math.min(W, H) / 100;
      // the speed, bottom right
      var kmh = Math.round(me.v / 50), cx = W - u * 13, cy = H - u * 11, rad = u * 8.6;
      c.save();
      c.lineCap = "round";
      c.lineWidth = u * 1.5;
      c.strokeStyle = "rgba(255,255,255,.18)";
      c.beginPath(); c.arc(cx, cy, rad, Math.PI * 0.8, Math.PI * 2.2); c.stroke();
      var f = clamp(kmh / 300, 0, 1);
      var gs = c.createLinearGradient(cx - rad, 0, cx + rad, 0);
      gs.addColorStop(0, "#22D3EE"); gs.addColorStop(0.6, "#A78BFA"); gs.addColorStop(1, "#FF2E9A");
      c.strokeStyle = gs;
      c.beginPath(); c.arc(cx, cy, rad, Math.PI * 0.8, Math.PI * (0.8 + 1.4 * f)); c.stroke();
      c.fillStyle = "#FFFFFF";
      c.textAlign = "center";
      c.textBaseline = "middle";
      c.font = "italic bold " + Math.round(u * 5.2) + "px Arial, sans-serif";
      c.shadowColor = "rgba(0,0,0,.6)"; c.shadowBlur = u;
      c.fillText(String(kmh), cx, cy - u * 0.4);
      c.font = "bold " + Math.round(u * 1.9) + "px Arial, sans-serif";
      c.fillText("KM/H", cx, cy + u * 3.6);
      if (me.boost > 0.2) {
        c.fillStyle = "#7DD3FC";
        c.font = "italic bold " + Math.round(u * 2.6) + "px Arial, sans-serif";
        c.fillText("NITRO", cx, cy - rad - u * 2);
      }
      // the place, bottom left, and the order of the cars
      var pl = place();
      c.textAlign = "left";
      c.textBaseline = "alphabetic";
      c.font = "italic 900 " + Math.round(u * 9) + "px Arial, sans-serif";
      c.fillStyle = pl === 1 ? "#FDE047" : "#FFFFFF";
      c.fillText(standing(pl), u * 3, H - u * 4);
      var wpl = c.measureText(standing(pl)).width;
      c.font = "italic bold " + Math.round(u * 3.6) + "px Arial, sans-serif";
      c.fillStyle = "rgba(255,255,255,.8)";
      c.fillText("/3", u * 3.6 + wpl, H - u * 4.2);
      var order = cars.slice().sort(function (a, b) {
        if (a.done !== null || b.done !== null) return (a.done === null ? 1e9 : a.done) - (b.done === null ? 1e9 : b.done) || b.d - a.d;
        return b.d - a.d;
      });
      c.font = "bold " + Math.round(u * 2.3) + "px Arial, sans-serif";
      for (var i = 0; i < order.length; i++) {
        var k = order[i], y = H - u * 16 - (order.length - 1 - i) * u * 3.6, K = car(k.id);
        c.fillStyle = k.me ? "rgba(255,255,255,.22)" : "rgba(0,0,0,.35)";
        rr(c, u * 3, y - u * 2.4, u * 26, u * 3.2, u * 0.8);
        c.fill();
        c.fillStyle = K.body;
        rr(c, u * 3.6, y - u * 1.8, u * 2, u * 2, u * 0.4);
        c.fill();
        c.fillStyle = "#FFFFFF";
        c.fillText((i + 1) + "  " + K.name + (k.me ? " (you)" : ""), u * 6.4, y - u * 0.1);
      }
      // the lights before the start
      if (lights >= 0 || time - lightsT < 1.2) {
        var n = 5, lw = u * 5, lx = W / 2 - (n * lw) / 2, ly = u * 4;
        c.fillStyle = "rgba(5,5,15,.85)";
        rr(c, lx - u, ly - u, n * lw + u * 2, lw + u * 2, u * 1.4);
        c.fill();
        for (var j = 0; j < n; j++) {
          var on = lights < 0 ? "go" : j < lights;
          c.fillStyle = on === "go" ? "#22C55E" : on ? "#EF4444" : "#2A2D3A";
          if (on) { c.shadowColor = on === "go" ? "#22C55E" : "#EF4444"; c.shadowBlur = u * 2; } else c.shadowBlur = 0;
          c.beginPath(); c.arc(lx + j * lw + lw / 2, ly + lw / 2, lw * 0.36, 0, Math.PI * 2); c.fill();
        }
      }
      if (hold && hold.waiting) {
        c.shadowBlur = 0;
        c.textAlign = "center";
        c.font = "italic bold " + Math.round(u * 3.4) + "px Arial, sans-serif";
        c.fillStyle = "#FFFFFF";
        c.fillText("Pick an answer to go", W / 2, H * 0.6);
      }
      c.restore();
    }

    function frame(now) {
      if (dead) return;
      raf = requestAnimationFrame(frame);
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 0;
      last = now;
      // no clock: time itself slows to a stop short of the gantry, for every car,
      // until an answer is picked; then it speeds up again
      if (hold) {
        scale = clamp((hold.stop - me.d) / (cruise * 1.1), 0, 1);
        hold.waiting = scale < 0.04;
      } else scale = Math.min(1, scale + dt * 2.5);
      if (!paused) update(dt * scale, dt);
      var c = scene.c;
      c.save();
      if (shake > 0.01) c.translate((r() - 0.5) * shake * 10, (r() - 0.5) * shake * 6);
      scene.draw({ d: me.d, x: me.x, camX: camX, t: t, time: time, gates: gates, fov: 1 + me.boost * 0.07,
                   cars: cars.map(function (k) { return { id: k.id, d: k.d, x: k.x, me: k.me, brake: k.brake, boost: k.boost,
                                                          spin: k.spin, tilt: clamp(k.tilt, -0.09, 0.09) }; }) });
      c.restore();
      if (lines.length) {
        var W = scene.W, H = scene.H;
        c.save();
        c.strokeStyle = "rgba(255,255,255,.22)";
        c.lineWidth = Math.max(1, W * 0.002);
        c.beginPath();
        for (var i = 0; i < lines.length; i++) {
          var L = lines[i], R = Math.hypot(W, H) * 0.5;
          c.moveTo(W / 2 + Math.cos(L.a) * R * L.d, H * 0.45 + Math.sin(L.a) * R * L.d);
          c.lineTo(W / 2 + Math.cos(L.a) * R * (L.d + 0.12), H * 0.45 + Math.sin(L.a) * R * (L.d + 0.12));
        }
        c.stroke();
        c.restore();
      }
      hud();
    }
    function onHide() { if (document.hidden && running && !paused && o.onAutoPause) o.onAutoPause(); }
    document.addEventListener("visibilitychange", onHide);
    raf = requestAnimationFrame(frame);

    return {
      start: function () { running = true; lights = -1; lightsT = time; },
      lights: function (n) { lights = n; lightsT = time; },
      steer: function (dir) { if (!running || me.done !== null) return; me.lane = clamp(me.lane + dir, 0, 2); return me.lane; },
      lane: function (i) { if (me.done === null) me.lane = clamp(i, 0, 2); return me.lane; },
      laneNow: function () { return laneOf(me); },
      target: function () { return me.lane; },
      /* A gantry for a question: right is the lane of the right answer, time
         how many seconds away it is, hold whether the car waits for an answer. */
      ask: function (q) {
        var v = Math.max(me.v, cruise * (calm ? 0.82 : 1) * 0.9);
        var g = { d: me.d + v * q.time, right: q.right, letters: ["A", "B", "C"], pick: undefined, result: undefined, finish: false };
        if (q.hold) {
          g.d = me.d + Math.max(v * Math.min(q.time, 4.5), SEG * 80);
          hold = { gate: g, stop: g.d - SEG * 32, waiting: false };
        }
        g.len = g.d - me.d;
        gates.push(g);
        return g;
      },
      go: function () { if (hold) hold = null; },
      waiting: function () { return !!(hold && hold.waiting); },
      progress: function (g) { return clamp((g.d - me.d) / (g.len || 1), 0, 1); },
      result: function (g, ok) {
        g.result = !!ok;
        if (ok) boostCar(me); else spinCar(me);
      },
      finish: function (secs) {
        var g = { d: me.d + Math.max(me.v, cruise) * (secs || 3), finish: true };
        gates.push(g);
        return g;
      },
      night: function (v) { tTarget = clamp(v, 0, 1); },
      pause: function (on) { paused = !!on; last = 0; },
      paused: function () { return paused; },
      place: place,
      speed: function () { return Math.round(me.v / 50); },
      standings: function () {
        return cars.map(function (k) { return { id: k.id, name: k.name, me: k.me, d: k.d, done: k.done }; });
      },
      gapTo: function (id) {
        for (var i = 0; i < rivals.length; i++) if (rivals[i].id === id) return (rivals[i].d - me.d) / cruise;
        return 0;
      },
      destroy: function () {
        dead = true;
        cancelAnimationFrame(raf);
        document.removeEventListener("visibilitychange", onHide);
      },
      _state: function () { return { me: me, rivals: rivals, gates: gates, hold: hold, t: t, time: time }; }
    };
  }

  /* One still picture of the race, for the lobby: three cars at sunset, a
     gantry ahead, nitro burning. */
  function poster(cv, o) {
    o = o || {};
    var scene = new Scene(cv), d = o.d || 14800;
    scene.skyX = o.skyX || 420;
    scene.farX = o.farX || 260;
    scene.nearX = o.nearX || 520;
    scene.draw({ d: d, x: o.x || 0.08, camX: o.camX === undefined ? 0.02 : o.camX, t: o.t || 0, time: 0.9,
                 cars: [{ id: o.car || "comet", d: d, x: o.x || 0.08, me: true, boost: 1, tilt: -0.02 },
                        { id: "blaze", d: d + 2300, x: -0.64, boost: 1 },
                        { id: "rocket", d: d + 6200, x: 0.62, brake: false, boost: 0.6 }],
                 gates: [{ d: d + 21000, letters: ["A", "B", "C"] }] });
  }

  window.MskCarRace = { CARS: CARS, car: car, rear: rear, side: side, PIPES: PIPES, CW: CW, CH: CH, Scene: Scene,
                        world: world, poster: poster, standing: standing,
                        LANE_X: LANE_X, SEG: SEG, BASE: BASE, PLAYER_Z: PLAYER_Z,
                        _h: { clamp: clamp, lerp: lerp, ease: ease, rng: rng, mix: mix, rgba: rgba, canvas: canvas, rr: rr, poly: poly } };
})();
