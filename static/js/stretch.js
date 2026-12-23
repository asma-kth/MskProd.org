/* MskProd Computing - stretch tasks, Key Stage 3, Key Stage 4 and A Level.
 *
 * The tasks for one lesson. The Quiz Challenge has three rounds. Quiz Blitz is
 * a quiz show: a clock, four coloured tiles that each carry a shape, points for
 * speed, an answer streak and four computer players to race to the podium.
 * Quick Fire and Big Think are written answers, marked by the keyword marker in
 * quiz.js (window.MskMarker); the mark scheme and a model answer are shown
 * afterwards and the student can change the mark, as on the exam pages. In This
 * or That, Pixel the cat asks questions with two answers and reacts to each
 * choice. Memory Match is a card game: flip two cards at a time to pair each
 * word with its meaning. Key Stage 4 and A Level lessons add Sort It: drag each
 * statement into the right box, tap a box, or press its number. Every lesson
 * adds three games. Code Word: guess a secret word from its clue, and every
 * guess shows which letters are right. Link Up: twelve tiles hide three groups
 * of four. Bug Hunt: two statements are true and one has a mistake to catch.
 * Then three brain games replay the lesson as brain training: Odd One Out
 * (logic), Memory Flash (memory) and Fact or Fib (speed). Then comes City Run:
 * a robot cat races through a neon cyber city and every lane is an answer;
 * static/js/cityrun.js draws the street. Next is Neon Roll: a ball rolls down
 * an endless neon slope, and every right answer keeps it rolling;
 * static/js/neonroll.js draws the slope. Key Stage 3 and A Level lessons add
 * Turbo Street, a street race where every lane is an answer
 * (static/js/carrace.js). Every lesson ends with Block Arena: a first person
 * game in blocky 3D maps, in static/js/arena/, fetched when a student presses Play. Every result
 * is rated out of three diamonds. Best scores are kept on this device only.
 *
 * The hub page uses only the diamond painting near the top of this file.
 */
(function () {
  "use strict";
  var store = window.MskStore || { get: function (k, f) { return f; }, set: function () {} };
  var RECORDS = "stretch", OPTS = "stretch-opts";

  /* ------------------------------------------------------------ helpers */
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      var v = attrs[k];
      if (v === null || v === undefined || v === false) return;
      if (k === "html") n.innerHTML = v;
      else if (k === "text") n.textContent = v;
      else if (k.slice(0, 2) === "on") n.addEventListener(k.slice(2), v);
      else n.setAttribute(k, v === true ? "" : v);
    });
    (kids || []).forEach(function (c) {
      if (c !== null && c !== undefined) n.appendChild(typeof c === "string" ? document.createTextNode(c) : c);
    });
    return n;
  }
  function ico(name) { return '<svg class="icon" aria-hidden="true" focusable="false"><use href="#' + name + '"></use></svg>'; }
  var motionQ = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : { matches: false };
  function calm() { return !!motionQ.matches; }
  function fmt(n) { return Math.round(n).toLocaleString("en-GB"); }
  function shuffle(a) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function pick(list) { return list[Math.floor(Math.random() * list.length)]; }
  function ordinal(n) { return n + (n === 1 ? "st" : n === 2 ? "nd" : n === 3 ? "rd" : "th"); }
  function plural(n, word) { return n + " " + word + (n === 1 ? "" : "s"); }
  function words(text) { var t = String(text || "").trim(); return t ? t.split(/\s+/).length : 0; }
  function stripTags(html) { var d = document.createElement("div"); d.innerHTML = html; return d.textContent || ""; }

  /* ------------------------------------------------------------ drawings */
  var SHAPES = [
    '<path d="M12 3.5 21.5 20h-19Z"/>',
    '<path d="M12 2.5 21.5 12 12 21.5 2.5 12Z"/>',
    '<circle cx="12" cy="12" r="9.5"/>',
    '<rect x="3.5" y="3.5" width="17" height="17" rx="2.5"/>',
    '<path d="M12 2.6l2.8 5.7 6.2.9-4.5 4.4 1.1 6.2-5.6-2.9-5.6 2.9 1.1-6.2-4.5-4.4 6.2-.9Z"/>',
    '<path d="M7 3.2h10l5 8.8-5 8.8H7l-5-8.8Z"/>'
  ];
  var SHAPE_NAMES = ["triangle", "diamond", "circle", "square", "star", "hexagon"];
  function shape(i) { return '<span class="st-shape" aria-hidden="true"><svg viewBox="0 0 24 24">' + SHAPES[i % SHAPES.length] + "</svg></span>"; }
  var FLAME = '<svg viewBox="0 0 16 20" aria-hidden="true" focusable="false"><path d="M8 .5c1 3.4 5.6 5.8 5.6 10.8A5.6 5.6 0 0 1 2.4 11.3c0-3 2-4.6 2.6-6.6 1 1.4 1.3 2.6 1 4 1.7-1.3 2.4-4.7 2-8.2Z" fill="#FB923C"/>' +
    '<path d="M8 8.6c.6 2 2.9 3 2.9 5.5a2.9 2.9 0 0 1-5.8 0c0-1.6 1-2.4 1.5-3.6.5.7.7 1.3.6 2 .8-.8 1-2.3.8-3.9Z" fill="#FDE047"/></svg>';
  var FACES = [
    '<rect x="7" y="10" width="18" height="15" rx="5" fill="#fff"/><circle cx="12.5" cy="17" r="2.2" fill="#1E293B"/><circle cx="19.5" cy="17" r="2.2" fill="#1E293B"/><path d="M13 21.6h6" stroke="#1E293B" stroke-width="1.6" stroke-linecap="round"/><path d="M16 10V6.5" stroke="#fff" stroke-width="1.8"/><circle cx="16" cy="5.2" r="2.1" fill="#FDE047"/>',
    '<rect x="6" y="9" width="20" height="16" rx="8" fill="#fff"/><rect x="9" y="14" width="14" height="5" rx="2.5" fill="#1E293B"/><circle cx="13" cy="16.5" r="1.2" fill="#5EEAD4"/><circle cx="19" cy="16.5" r="1.2" fill="#5EEAD4"/><path d="M11 9 9 5M21 9l2-4" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>',
    '<path d="M8 12a8 8 0 0 1 16 0v8a5 5 0 0 1-5 5h-6a5 5 0 0 1-5-5Z" fill="#fff"/><circle cx="12.6" cy="16" r="2" fill="#1E293B"/><circle cx="19.4" cy="16" r="2" fill="#1E293B"/><path d="M13.5 20.5q2.5 2 5 0" fill="none" stroke="#1E293B" stroke-width="1.6" stroke-linecap="round"/><rect x="4" y="13" width="3" height="6" rx="1.5" fill="#fff"/><rect x="25" y="13" width="3" height="6" rx="1.5" fill="#fff"/>',
    '<rect x="7" y="8" width="18" height="17" rx="3" fill="#fff"/><rect x="9.5" y="12.5" width="5" height="4" rx="1" fill="#1E293B"/><rect x="17.5" y="12.5" width="5" height="4" rx="1" fill="#1E293B"/><path d="M11 21h10" stroke="#1E293B" stroke-width="1.6" stroke-dasharray="2 1.6"/><path d="M16 8V4.5M13 4.5h6" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>'
  ];
  function avatar(p) {
    if (p.you) return el("span", { class: "st-av st-av-you", "aria-hidden": "true", text: (p.name.charAt(0) || "Y").toUpperCase() });
    return el("span", { class: "st-av", style: "--av:" + p.av, "aria-hidden": "true", html: '<svg viewBox="0 0 32 32">' + FACES[p.face] + "</svg>" });
  }
  /* A cut diamond: the rating on every result, out of three. Its facets take
     their colours from custom properties, so the stylesheet lights it. */
  var GEM_FACETS = '<path d="M2 7.5 6.5 2h3L8 7.5Z" style="fill:var(--g2,#7DD3FC)"/><path d="M9.5 2h5L16 7.5H8Z" style="fill:var(--g1,#E0F2FE)"/>' +
    '<path d="M14.5 2h3L22 7.5h-6Z" style="fill:var(--g3,#38BDF8)"/><path d="M2 7.5h6l4 13Z" style="fill:var(--g3,#38BDF8)"/>' +
    '<path d="M8 7.5h8l-4 13Z" style="fill:var(--g2,#7DD3FC)"/><path d="M16 7.5h6l-10 13Z" style="fill:var(--g4,#0284C7)"/>' +
    '<path d="M6.5 2h11L22 7.5 12 20.5 2 7.5Z" fill="none" style="stroke:var(--g5,#075985)" stroke-width="1.3" stroke-linejoin="round"/>';
  var GEM = '<svg class="st-gem is-on" viewBox="0 0 24 22" aria-hidden="true" focusable="false">' + GEM_FACETS + "</svg>";
  function gemIcon(on) {
    return '<svg class="st-gem' + (on ? " is-on" : "") + '" viewBox="0 0 24 22" aria-hidden="true" focusable="false"><use href="#st-gem"></use></svg>';
  }
  function bigGem(on) {
    return '<svg class="st-biggem' + (on ? " is-on" : " is-off") + '" viewBox="0 0 64 56" aria-hidden="true" focusable="false">' +
      '<path d="M4 19 17 5h8l-4 14Z" style="fill:var(--g2)"/><path d="M25 5h14l4 14H21Z" style="fill:var(--g1)"/>' +
      '<path d="M39 5h8l13 14H43Z" style="fill:var(--g3)"/><path d="M4 19h17l11 34Z" style="fill:var(--g3)"/>' +
      '<path d="M21 19h22L32 53Z" style="fill:var(--g2)"/><path d="M43 19h17L32 53Z" style="fill:var(--g4)"/>' +
      '<path d="M17 5h30l13 14-28 34L4 19Z" fill="none" style="stroke:var(--g5)" stroke-width="3" stroke-linejoin="round"/>' +
      (on ? '<path d="M27 8.5h6l-3.5 7Z" fill="#fff" opacity=".85"/><path class="st-gem-spark" d="M53 1.5l1.6 3.4 3.4 1.6-3.4 1.6-1.6 3.4-1.6-3.4-3.4-1.6 3.4-1.6Z" fill="#fff"/>' : "") +
      "</svg>";
  }
  var MEDAL_ART = {
    gem: '<path d="M24 22h16l7 8-15 17-15-17Z" fill="#BAE6FD" stroke="#075985" stroke-width="2" stroke-linejoin="round"/><path d="M17 30h30M27 22l5 25 5-25" fill="none" stroke="#0284C7" stroke-width="1.6"/>',
    shield: '<path d="M32 17l12 4v9c0 8-5 13-12 16-7-3-12-8-12-16v-9Z" fill="#fff" stroke="#1E293B" stroke-width="2" stroke-linejoin="round"/><path d="M26.5 31l4 4 7-8" fill="none" stroke="#16A34A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
    paw: '<ellipse cx="32" cy="36" rx="7.5" ry="6.5" fill="#fff" stroke="#1E293B" stroke-width="2"/><circle cx="23.5" cy="27" r="3.4" fill="#fff" stroke="#1E293B" stroke-width="2"/><circle cx="29" cy="22.5" r="3.4" fill="#fff" stroke="#1E293B" stroke-width="2"/><circle cx="35" cy="22.5" r="3.4" fill="#fff" stroke="#1E293B" stroke-width="2"/><circle cx="40.5" cy="27" r="3.4" fill="#fff" stroke="#1E293B" stroke-width="2"/>',
    crown: '<path d="M18 36 20 22l7 7 5-10 5 10 7-7 2 14Z" fill="#FDE047" stroke="#92400E" stroke-width="2" stroke-linejoin="round"/>',
    podium: '<path d="M20 40V31h8v-7h8v11h8v5Z" fill="#fff" stroke="#1E293B" stroke-width="2" stroke-linejoin="round"/>',
    sweep: '<path d="M21 31l7 7 15-15" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
    fire: '<path d="M32 18c2 6 9 9 9 16a9 9 0 0 1-18 0c0-5 3-7 4-10 1.6 2.3 2 4 1.6 6.2C31 28 32.6 24 32 18Z" fill="#FDE047" stroke="#9A3412" stroke-width="2"/>',
    bolt: '<path d="M35 17 23 33h8l-3 13 13-17h-8Z" fill="#FDE047" stroke="#713F12" stroke-width="2" stroke-linejoin="round"/>',
    pen: '<path d="M22 41l3-9 14-14 6 6-14 14Z" fill="#fff" stroke="#1E293B" stroke-width="2" stroke-linejoin="round"/><path d="M22 41l9-3" stroke="#1E293B" stroke-width="2"/>',
    bulb: '<path d="M32 17a9 9 0 0 0-5 16.5V37h10v-3.5A9 9 0 0 0 32 17Z" fill="#FDE047" stroke="#713F12" stroke-width="2"/><path d="M28 41h8" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>',
    fish: '<path d="M19 29c4.5-6.5 13-7 18.5-2.2L43 22.5v13L37.5 31.2C32 36 23.5 35.5 19 29Z" fill="#FDBA74" stroke="#9A3412" stroke-width="2" stroke-linejoin="round"/><circle cx="25" cy="28" r="1.8" fill="#1E293B"/>',
    cards: '<rect x="19" y="18" width="14" height="19" rx="3" fill="#fff" stroke="#1E293B" stroke-width="2" transform="rotate(-10 26 27.5)"/><rect x="31" y="18" width="14" height="19" rx="3" fill="#FDE047" stroke="#1E293B" stroke-width="2" transform="rotate(9 38 27.5)"/>',
    box: '<path d="M20.5 26.5h23l-2.4 13h-18.2Z" fill="#fff" stroke="#1E293B" stroke-width="2" stroke-linejoin="round"/><path d="M25.5 21.5l5 5 9.5-9.5" fill="none" stroke="#FDE047" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
  };
  function medalSvg(art, colour) {
    return '<svg viewBox="0 0 64 74" aria-hidden="true"><path d="M20 2h10l6 20h-10ZM44 2H34l-6 20h10Z" fill="#EF4444"/><path d="M26 2h4l6 20h-4ZM38 2h-4l-6 20h4Z" fill="#fff" opacity=".55"/>' +
      '<circle cx="32" cy="44" r="25" fill="' + colour + '" stroke="#fff" stroke-width="3"/><circle cx="32" cy="44" r="19" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-dasharray="3 3"/>' +
      '<g transform="translate(0 15)">' + MEDAL_ART[art] + "</g></svg>";
  }

  /* --------------------------------------------------------------- sound */
  var actx = null;
  function audio() {
    if (!actx) { var A = window.AudioContext || window.webkitAudioContext; if (!A) return null; try { actx = new A(); } catch (e) { return null; } }
    if (actx.state === "suspended") actx.resume();
    return actx;
  }
  function tone(f, start, dur, type, vol) {
    var a = audio(); if (!a) return;
    var o = a.createOscillator(), g = a.createGain(), t = a.currentTime + start;
    o.type = type || "triangle"; o.frequency.setValueAtTime(f, t);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol || 0.1, t + 0.015);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g); g.connect(a.destination); o.start(t); o.stop(t + dur + 0.05);
  }
  var SOUNDS = {
    tick: function () { tone(1180, 0, 0.05, "square", 0.025); },
    count: function () { tone(660, 0, 0.16, "triangle", 0.09); },
    go: function () { tone(988, 0, 0.12, "triangle", 0.1); tone(1318, 0.1, 0.25, "triangle", 0.1); },
    good: function () { tone(523, 0, 0.12); tone(659, 0.09, 0.12); tone(784, 0.18, 0.22); },
    bad: function () { tone(233, 0, 0.2, "sine", 0.1); tone(196, 0.14, 0.26, "sine", 0.09); },
    pop: function () { tone(880, 0, 0.06, "triangle", 0.05); },
    board: function () { [392, 494, 587].forEach(function (f, i) { tone(f, i * 0.09, 0.18, "triangle", 0.08); }); },
    win: function () { [523, 659, 784, 1046, 784, 1046, 1318].forEach(function (f, i) { tone(f, i * 0.11, 0.26, "triangle", 0.1); }); },
    gem: function () { tone(1568, 0, 0.09, "triangle", 0.06); tone(2093, 0.06, 0.12, "triangle", 0.05); tone(2637, 0.12, 0.2, "sine", 0.045); },
    flip: function () { tone(740, 0, 0.05, "square", 0.025); tone(980, 0.04, 0.05, "square", 0.02); },
    level: function () { [659, 784, 988, 1318, 1568].forEach(function (f, i) { tone(f, i * 0.08, 0.22, "triangle", 0.08); }); },
    stamp: function () { tone(160, 0, 0.14, "square", 0.05); tone(90, 0.03, 0.16, "sine", 0.08); },
    coin: function () { tone(1760, 0, 0.05, "triangle", 0.035); tone(2350, 0.04, 0.07, "triangle", 0.03); },
    jump: function () { tone(440, 0, 0.1, "triangle", 0.05); tone(660, 0.05, 0.12, "triangle", 0.045); },
    hit: function () { tone(150, 0, 0.18, "square", 0.05); tone(95, 0.05, 0.22, "sine", 0.08); },
    splash: function () { tone(1200, 0, 0.05, "sine", 0.03); tone(800, 0.04, 0.08, "sine", 0.03); },
    whoosh: function () { tone(320, 0, 0.3, "sawtooth", 0.018); tone(170, 0.1, 0.35, "sawtooth", 0.018); }
  };
  var opts = store.get(OPTS, null) || {};
  if (typeof opts.timer !== "boolean") opts.timer = true;
  if (typeof opts.sound !== "boolean") opts.sound = false;
  function sfx(name) { if (opts.sound && SOUNDS[name]) { try { SOUNDS[name](); } catch (e) { /* sound is a nicety */ } } }

  /* ------------------------------------------------------------ confetti */
  function confetti(canvas, ms, gems) {
    if (calm() || !canvas || !canvas.getContext) return;
    var ctx = canvas.getContext("2d"), W, H, t0 = performance.now(), parts = [];
    var colours = gems ? ["#E0F2FE", "#7DD3FC", "#38BDF8", "#0EA5E9", "#A5F3FC", "#F0ABFC", "#FFFFFF"] :
      ["#D7263D", "#1F5FD1", "#F2B705", "#1E7B34", "#FDE047", "#F472B6", "#FFFFFF"];
    var dpr = Math.min(2, window.devicePixelRatio || 1);
    W = canvas.clientWidth; H = canvas.clientHeight;
    canvas.width = W * dpr; canvas.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    for (var i = 0; i < 160; i++) {
      var left = i % 2 === 0;
      parts.push({ x: left ? -10 : W + 10, y: H * (0.25 + Math.random() * 0.35), vx: (left ? 1 : -1) * (Math.random() * 9 + 4),
                   vy: -Math.random() * 12 - 3, r: Math.random() * 7 + 5, a: Math.random() * 6, va: (Math.random() - 0.5) * 0.3,
                   c: colours[i % colours.length], s: gems ? (i % 3 ? 3 : 1) : i % 4 });
    }
    function frame(t) {
      var age = t - t0;
      ctx.clearRect(0, 0, W, H);
      parts.forEach(function (p) {
        p.vy += 0.28; p.vx *= 0.992; p.x += p.vx; p.y += p.vy; p.a += p.va;
        ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a); ctx.globalAlpha = Math.max(0, 1 - age / ms); ctx.fillStyle = p.c;
        ctx.beginPath();
        if (p.s === 0) ctx.rect(-p.r / 2, -p.r / 4, p.r, p.r / 2);
        else if (p.s === 1) ctx.arc(0, 0, p.r / 2.4, 0, 6.3);
        else if (p.s === 2) { ctx.moveTo(0, -p.r / 2); ctx.lineTo(p.r / 2, p.r / 2); ctx.lineTo(-p.r / 2, p.r / 2); }
        else { ctx.moveTo(0, -p.r / 2); ctx.lineTo(p.r / 2, 0); ctx.lineTo(0, p.r / 2); ctx.lineTo(-p.r / 2, 0); }
        ctx.fill(); ctx.restore();
      });
      if (age < ms) requestAnimationFrame(frame); else ctx.clearRect(0, 0, W, H);
    }
    requestAnimationFrame(frame);
  }

  function countUp(node, from, to, ms, prefix) {
    prefix = prefix || "";
    if (calm() || !ms) { node.textContent = prefix + fmt(to); return; }
    var t0 = performance.now();
    (function step(t) {
      // a frame can be stamped a moment before t0, so k is kept at zero or more
      var k = Math.max(0, Math.min(1, (t - t0) / ms)), e = 1 - Math.pow(1 - k, 3);
      node.textContent = prefix + fmt(from + (to - from) * e);
      if (k < 1) requestAnimationFrame(step); else node.textContent = prefix + fmt(to);
    })(t0);
  }
  function escHtml(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  /* A program printed with a question. On a phone it can be wider than the
     screen and scroll sideways, so it takes keyboard focus to be scrolled. */
  function codeBox(html) {
    return el("pre", { class: "st-code", tabindex: "0", role: "region", "aria-label": "Code" }, [el("code", { html: html })]);
  }

  /* --------------------------------------------------------------- Pixel */
  var pxSeq = 0;
  function pixel(mood) {
    var tpl = document.getElementById("st-pixel");
    if (!tpl) return null;
    var svg = (tpl.content ? tpl.content.firstElementChild : tpl.firstElementChild).cloneNode(true);
    pxSeq += 1;
    var map = {};
    Array.prototype.forEach.call(svg.querySelectorAll("[id]"), function (n) { map[n.id] = n.id + "-s" + pxSeq; n.id = map[n.id]; });
    Array.prototype.forEach.call(svg.querySelectorAll("[fill^='url(#']"), function (n) {
      var m = /^url\(#([^)]+)\)$/.exec(n.getAttribute("fill"));
      if (m && map[m[1]]) n.setAttribute("fill", "url(#" + map[m[1]] + ")");
    });
    svg.setAttribute("aria-hidden", "true");
    setMood(svg, mood || "idle");
    return svg;
  }
  /* A pose, keeping whatever Pixel is wearing. */
  function setMood(svg, mood) {
    if (!svg) return;
    svg._mood = mood;
    svg.setAttribute("class", "px is-" + mood + (svg._wear ? " " + svg._wear : ""));
  }
  function wear(svg, list) {
    if (!svg) return;
    svg._wear = (list || []).map(function (w) { return "wear-" + w; }).join(" ");
    setMood(svg, svg._mood || "idle");
  }

  /* ================================================================ HUB */
  var TASKS = ["quiz", "cat", "match", "sort", "word", "link", "bug", "odd", "flash", "fib", "run", "roll", "race", "arena"];
  var TASK_NAMES = { quiz: "Quiz Challenge", cat: "This or That", match: "Memory Match", sort: "Sort It",
                     word: "Code Word", link: "Link Up", bug: "Bug Hunt",
                     odd: "Odd One Out", flash: "Memory Flash", fib: "Fact or Fib", run: "City Run", roll: "Neon Roll",
                     race: "Turbo Street", arena: "Block Arena" };
  var BRAIN = { odd: "Logic", flash: "Memory", fib: "Speed" };
  /* The Quiz Challenge keeps the lesson's own key, so results saved before
     the other tasks existed still count. */
  function recKey(base, task) { return task === "quiz" ? base : base + "/" + task; }
  var records = store.get(RECORDS, {}) || {};
  Array.prototype.forEach.call(document.querySelectorAll("[data-st-key]"), function (card) {
    var base = card.getAttribute("data-st-key");
    Array.prototype.forEach.call(card.querySelectorAll("[data-st-task]"), function (b) {
      var task = b.getAttribute("data-st-task"), r = records[recKey(base, task)], n = r ? r.s : 0;
      Array.prototype.forEach.call(b.querySelectorAll("[data-st-gems] .st-gem"), function (s, i) { s.classList.toggle("is-on", i < n); });
      var sr = b.querySelector("[data-st-sr]");
      if (sr) sr.textContent = TASK_NAMES[task] + ": " + (r ? n + " of 3 diamonds." : "not played yet.");
      b.classList.toggle("is-played", !!r);
    });
  });

  /* Hooks for tools/check_stretch.mjs and the browser tests. typedRight and
     wordMarks are hoisted, so they are ready here even on a page with no game. */
  var hooks = window.MskStretch = { typedRight: typedRight, wordMarks: wordMarks };

  /* =============================================================== GAME */
  var app = document.getElementById("st");
  var dataEl = document.getElementById("st-data");
  if (!app || !dataEl) return;
  var D;
  try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }
  app.setAttribute("data-motion", calm() ? "calm" : "full");

  var RIVALS = [
    { id: "ada", name: "Ada", av: "#DB2777", face: 0, skill: 0.84, pace: 0.2 },
    { id: "alan", name: "Alan", av: "#0284C7", face: 1, skill: 0.78, pace: 0.28 },
    { id: "grace", name: "Grace", av: "#059669", face: 2, skill: 0.71, pace: 0.24 },
    { id: "tim", name: "Tim", av: "#EA580C", face: 3, skill: 0.63, pace: 0.34 }
  ];
  var KIND = {
    choice: { label: "Pick one", odds: 1 },
    tf: { label: "True or false", odds: 1.06 },
    multi: { label: "Pick more than one", odds: 0.8 },
    order: { label: "Put in order", odds: 0.76 },
    type: { label: "Type it", odds: 0.8 }
  };
  var RIGHT = ["Correct!", "Brilliant!", "Spot on!", "Nailed it!", "Superb!", "Yes!"];
  var WRONG = ["Not quite", "So close", "Not this time", "Unlucky"];
  var PER_MARK = { short: 400, long: 500 };

  var lobby = document.getElementById("st-lobby");
  var stage = document.getElementById("st-stage");
  var starts = {};
  Array.prototype.forEach.call(lobby.querySelectorAll("[data-st-start]"), function (b) {
    starts[b.getAttribute("data-st-start")] = b;
  });
  var nameIn = document.getElementById("st-name");
  var lobbyCat = lobby.querySelector(".st-px");
  if (lobbyCat) setMood(lobbyCat, "wave");
  function art(task) {
    var a = lobby.querySelector('[data-st-art="' + task + '"]');
    return a ? a.innerHTML : "";
  }

  /* ------------------------------------------------------------ levels */
  /* Every game has five levels, all of them open. Level 1 is the game at its
     gentlest, with one short answer to type. Each level after it asks harder
     questions, gives less help and less time, and asks more short answers.
     The games read their questions from D, so a level is a copy of the page's
     data (BASE) with more in it, which takes D's place while a game is open.
     Times are in seconds, for an average question; a long one gets more. */
  var LEVELS = 5, BASE = D, ASKED = "stretch-asked";
  var ASKS = [1, 1, 2, 2, 3], ASK_FROM = [[1], [1, 2], [2], [2, 3], [3]];
  var RULES = {
    quiz: { time: [1, 0.85, 0.7, 0.6, 0.5], more: [0, 0, 2, 3, 4], skill: [0, 0.03, 0.06, 0.09, 0.12], pace: [1, 0.9, 0.8, 0.7, 0.6] },
    cat: { n: [8, 10, 12, 14, 16], secs: [0, 20, 15, 12, 10] },
    match: { more: [0, 2, 2, 2, 2], peeks: [1, 1, 0, 0, 0], swap: [0, 0, 0, 2, 1], secs: [0, 0, 0, 0, 150] },
    sort: { secs: [0, 20, 14, 10, 7], swap: [0, 0, 0, 4, 3] },
    word: { more: [0, 1, 1, 2, 2], tries: [5, 4, 4, 3, 3], secs: [0, 0, 90, 75, 60] },
    link: { slips: [4, 3, 3, 2, 2], near: [1, 1, 0, 0, 0], secs: [0, 180, 150, 120, 90] },
    bug: { cards: [3, 3, 4, 4, 5], secs: [40, 32, 28, 22, 18] },
    odd: { n: [8, 8, 10, 10, 12], tiles: [4, 4, 4, 5, 5], hints: [99, 3, 1, 0, 0], secs: [25, 20, 16, 13, 10] },
    flash: { cards: [null, [4, 5, 6], [4, 6, 7], [5, 6, 8], [6, 7, 8]], time: [1, 0.85, 0.7, 0.6, 0.5] },
    fib: { n: [12, 12, 14, 16, 16], fibs: [6, 6, 7, 8, 8], secs: [15, 12, 9, 7, 6] },
    // mix is the most of each kind a deal of twenty asks: c choices, p This or That, m Memory Flash, and Fact or Fib fills the rest
    run: { pace: [1, 1.1, 1.22, 1.36, 1.5], time: [1, 0.9, 0.8, 0.7, 0.6], tough: [0, 0.06, 0.12, 0.18, 0.24], mix: [null, null, [8, 4, 5], [10, 3, 5], [11, 2, 6]] },
    roll: { pace: [1, 1.1, 1.2, 1.32, 1.45], time: [1, 0.9, 0.8, 0.7, 0.6], tough: [0, 0, 1, 1, 2], every: [6, 5, 5, 4, 4], mix: [null, null, [8, 4, 5], [10, 3, 5], [11, 2, 6]] },
    race: { pace: [1, 1.1, 1.2, 1.3, 1.42], time: [1, 0.92, 0.84, 0.76, 0.7], rivals: [[0.82, 0.64], [0.86, 0.7], [0.89, 0.76], [0.92, 0.82], [0.95, 0.88]] },
    // threat is where the danger starts, and typed how many of the three bosses ask a harder short answer
    arena: { pace: [1, 1.08, 1.16, 1.25, 1.35], time: [1, 0.9, 0.8, 0.7, 0.6], rivals: [0, 0, 1, 1, 2], threat: [1, 1, 1, 2, 2], boss: [1, 1.15, 1.3, 1.5, 1.75], typed: [0, 1, 2, 3, 3] }
  };
  /* This level's setting in the game that is open. */
  function rule(key) { return RULES[G.task][key][G.lv - 1]; }
  /* How long a clock runs: its seconds, and more for text past `free` letters. */
  function limitFor(secs, text, free) { return Math.round(1000 * (secs + Math.max(0, text.length - free) / 18)); }
  /* Devices set to less motion speed up by half as much. */
  function paceNow() { var p = rule("pace"); return calm() ? 1 + (p - 1) / 2 : p; }

  /* This level's share of the seconds to answer, but never less than it takes to read. */
  function levelRead(secs, chars, lines) {
    var share = G ? rule("time") : 1;
    return share === 1 ? secs : Math.min(secs, Math.max(secs * share, 1.5 + chars / 20 + lines));
  }

  /* A game's record keeps its best points (b) and diamonds (s) over every
     level, which the hub reads, and each level's own in l. A record from
     before there were levels is one of level 1. */
  function levelRec(r, n) {
    var l = !r ? null : r.l ? r.l[n] : n === 1 ? r : null;
    return l ? { b: l.b || 0, s: l.s || 0 } : null;
  }
  function levelsPassed(r) {
    var n = 0;
    for (var i = 1; i <= LEVELS; i++) { var l = levelRec(r, i); if (l && l.s >= 2) n += 1; }
    return n;
  }
  /* The level a game opens on: the first one not passed yet. */
  function levelFor(task) {
    var r = (store.get(RECORDS, {}) || {})[recKey(BASE.key, task)];
    for (var i = 1; i < LEVELS; i++) { var l = levelRec(r, i); if (!l || l.s < 2) return i; }
    return LEVELS;
  }
  /* Saves a result, and says whether it beats this level's best. */
  function saveResult(pts, stars, pct) {
    var key = recKey(BASE.key, G.task), all = store.get(RECORDS, {}) || {}, old = all[key], was = levelRec(old, G.lv), l = {};
    for (var i = 1; i <= LEVELS; i++) { var x = levelRec(old, i); if (x) l[i] = x; }
    l[G.lv] = { b: Math.max(pts, was ? was.b : 0), s: Math.max(stars, was ? was.s : 0) };
    all[key] = { b: Math.max(pts, old ? old.b : 0), s: Math.max(stars, old ? old.s : 0),
                 p: Math.max(Math.round(pct * 100), old ? old.p || 0 : 0), d: Date.now(), n: (old ? old.n || 0 : 0) + 1, l: l };
    store.set(RECORDS, all);
    return !!was && pts > was.b;
  }

  /* The words that carry a question's meaning, to tell when two ask the same. */
  var FILLER = {};
  ("a an the of is are was does do did what which why how when where who in on to for it its this that these and or one give name state explain " +
   "describe term means mean word type your you they their with by as be can has have from called").split(" ").forEach(function (w) { FILLER[w] = 1; });
  function gist(html) {
    var out = [];
    (stripTags(html).toLowerCase().match(/[a-z0-9]+/g) || []).forEach(function (w) {
      w = w.length > 3 ? w.replace(/s$/, "") : w;
      if (!FILLER[w] && out.indexOf(w) < 0) out.push(w);
    });
    return out;
  }
  function alike(a, b) {
    if (!a.length || !b.length) return false;
    var same = a.filter(function (w) { return b.indexOf(w) > -1; }).length;
    return same / (a.length + b.length - same) >= 0.6;
  }
  /* More questions with choices: the topic quiz's own, then Turbo Street's,
     leaving out any that ask what `taken` asks already. */
  function moreChoices(taken) {
    var list = shuffle((BASE.xq || []).map(function (q) { return { q: q.q, r: q.o[0], w: q.o.slice(1), x: q.x }; }));
    if (BASE.race) list = list.concat(shuffle(BASE.race.q.map(function (q) { return { q: q[0], r: q[1], w: q.slice(2), x: "" }; })));
    var had = taken.map(gist);
    return list.filter(function (q) {
      var g = gist(q.q);
      if (had.some(function (h) { return alike(g, h); })) return false;
      had.push(g);
      return true;
    });
  }
  function allPairs() { return BASE.pairs.concat(BASE.xp || []); }

  /* The page's data as this level plays it. */
  function levelData(task, n) {
    var d = {}, k = n - 1, R = RULES[task];
    Object.keys(BASE).forEach(function (key) { d[key] = BASE[key]; });
    function ask(q) { return q.q; }
    if (task === "quiz") {
      d.blitz = BASE.blitz.map(function (q) { var c = {}; Object.keys(q).forEach(function (key) { c[key] = q[key]; }); return c; });
      moreChoices(BASE.blitz.map(ask)).slice(0, R.more[k]).forEach(function (q) { d.blitz.push({ k: "choice", q: q.q, o: [q.r].concat(q.w), x: q.x, t: 20 }); });
      d.blitz.forEach(function (q) { q.t = Math.max(8, Math.round(q.t * R.time[k])); });
      // from level 4 the written rounds give no sentence to start from
      if (k >= 3) ["short", "long"].forEach(function (kind) {
        d[kind] = BASE[kind].map(function (w) { var c = {}; Object.keys(w).forEach(function (key) { if (key !== "f") c[key] = w[key]; }); return c; });
      });
    } else if (task === "cat" && k) {
      var picks = BASE.picks.slice(), cards = allPairs();
      moreChoices(picks.map(ask)).forEach(function (q) { if (picks.length < R.n[k]) picks.push({ q: q.q, r: q.r, w: pick(q.w), x: q.x }); });
      shuffle(cards).forEach(function (p) {
        if (picks.length >= R.n[k] || !BASE.flash) return;
        var other = pick(cards.filter(function (o) { return o !== p; }));
        picks.push({ q: BASE.flash.q + " " + p.b, r: p.a, w: other.a, x: "" });
      });
      d.picks = shuffle(picks);
    } else if (task === "match" && R.more[k]) d.pairs = allPairs();
    else if (task === "word") d.words = BASE.words.concat((BASE.xw || []).slice(0, R.more[k]));
    else if (task === "bug" && R.cards[k] > 3) {
      var facts = BASE.fib.filter(function (f) { return f.t; });
      d.bugs = BASE.bugs.map(function (q) {
        // a true statement on the same point would give the mistake away
        var near = [gist(q.b), gist(q.x)].concat(q.t.map(gist)), t = q.t.slice();
        shuffle(facts).forEach(function (f) {
          var g = gist(f.s);
          if (t.length < R.cards[k] - 1 && !near.some(function (h) { return alike(g, h); })) { t.push(f.s); near.push(g); }
        });
        return { t: t, b: q.b, x: q.x };
      });
    } else if ((task === "run" || task === "roll") && R.mix[k]) {
      var fits = moreChoices(BASE.run.c.concat(BASE.run.p).map(ask)).filter(function (q) {
        return stripTags(q.q).length <= 150 && [q.r].concat(q.w).every(function (o) { return stripTags(o).length <= 90; });
      }).slice(0, 12);
      d.run = { n: BASE.run.n, d: BASE.run.d, p: BASE.run.p, mix: ["c", "p", "m"].map(function (kind, i) { return [kind, R.mix[k][i]]; }),
                c: BASE.run.c.concat(fits.map(function (q) { return { q: q.q, o: [q.r].concat(q.w), x: q.x }; })) };
    } else if (task === "flash" && k) {
      var most = BASE.flash.l[BASE.flash.l.length - 1], all = allPairs();
      d.flash = { q: BASE.flash.q, p: all, l: R.cards[k].map(function (c) { return Math.max(2, Math.min(all.length, c - (6 - most))); }) };
    }
    return d;
  }

  /* What a level is like, in one line, from the level itself. */
  function levelLine() {
    var t = G.task, k = G.lv - 1, R = RULES[t], timed = opts.timer, secs = timed && R.secs ? R.secs[k] : 0, out = [];
    var each = secs ? "about " + secs + " seconds each" : "";
    var less = timed && k ? ["", "a little less time", "less time", "a lot less time", "about half the time"][k] : "";
    var fast = k && R.pace && t !== "quiz" ? Math.round((paceNow() - 1) * 100) + "% faster" : "";
    if (t === "quiz") out = [plural(D.blitz.length, "quiz question"), less, k ? "sharper rivals" : ""];
    else if (t === "cat") out = [plural(D.picks.length, "question"), each];
    else if (t === "match") out = [plural(D.pairs.length, "pair"), R.peeks[k] ? "one peek" : "no peek", R.swap[k] ? "cards swap places" : "", secs ? mmss(secs * 1000) + " to finish" : ""];
    else if (t === "sort") out = [plural(D.sort.i.length, "card"), each, R.swap[k] ? "the boxes move" : ""];
    else if (t === "word") out = [plural(D.words.length, "word"), R.tries[k] + " tries each", each];
    else if (t === "link") out = [plural(R.slips[k], "slip") + " allowed", R.near[k] ? "" : "no hints", secs ? mmss(secs * 1000) + " to finish" : ""];
    else if (t === "bug") out = [R.cards[k] + " statements a round", each.replace("each", "a round")];
    else if (t === "odd") out = [plural(R.n[k], "round"), R.tiles[k] + " tiles", each.replace("each", "a round"), R.hints[k] > 9 ? "" : R.hints[k] ? plural(R.hints[k], "hint") : "no hints"];
    else if (t === "flash") out = ["up to " + D.flash.l[D.flash.l.length - 1] + " cards", less.replace("time", "time to look")];
    else if (t === "fib") out = [plural(fibCount(), "statement"), each];
    else if (t === "run" || t === "roll" || t === "race") out = [fast || "a gentle pace", less.replace("time", "time to answer"), t === "race" && k ? "sharper rivals" : ""];
    else if (t === "arena") out = [k ? "robots " + fast : "a gentle match", k ? "tougher bosses" : "", less.replace("time", "time to answer"), "3 typed answers"];
    if (t !== "arena") out.push(plural(ASKS[k], "short answer") + (t === "roll" ? " every few gates" : ""));
    return out.filter(Boolean).join(", ");
  }
  /* The row of levels on a game's opening screen, above its start button. */
  function levelRow() {
    var go = ui.screen.querySelector(".st-go"), task = G.task;
    if (!go || task === "arena") return null;
    var r = (store.get(RECORDS, {}) || {})[recKey(BASE.key, task)], now = null;
    var row = el("div", { class: "st-lvls", role: "group", "aria-label": "Level" });
    for (var i = 1; i <= LEVELS; i++) (function (n) {
      var l = levelRec(r, n), on = n === G.lv;
      var b = el("button", { class: "st-lvl", type: "button", "aria-pressed": String(on), "data-lv": String(n),
                             "aria-label": "Level " + n + ": " + (l ? l.s + " of 3 diamonds" : "not played yet") }, [
        el("small", { text: "Level" }), el("b", { text: String(n) }),
        el("span", { class: "st-gems", "aria-hidden": "true", html: [0, 1, 2].map(function (g) { return gemIcon(l && g < l.s); }).join("") })]);
      b.addEventListener("click", function () {
        if (!G || n === G.lv) return;
        if (task === "race") raceKeep();
        sfx("pop");
        begin(task, n, true);
      });
      if (on) now = b;
      row.appendChild(b);
    })(i);
    ui.screen.insertBefore(row, go);
    ui.screen.insertBefore(el("p", { class: "st-lvl-line", html: "<b>Level " + G.lv + ":</b> " + escHtml(levelLine()) + "." }), go);
    return now;
  }

  /* ----------------------------------------------------- short answers */
  /* Typed answers between the rounds of a game, from sa: k "t" is a word or a
     value, marked as the quiz marks its typed answers, and k "m" is a line of
     explanation, marked for its points by shortmark.js as in Recall Lab. */
  function askId(q) { var h = 5381, t = q.q + "|" + (q.c || ""); for (var i = 0; i < t.length; i++) h = ((h * 33) ^ t.charCodeAt(i)) >>> 0; return h.toString(36); }
  function askNote(q) {
    var all = store.get(ASKED, {}) || {}, id = askId(q);
    all[BASE.key] = askSeen().filter(function (x) { return x !== id; }).concat([id]).slice(-60);
    store.set(ASKED, all);
  }
  function askSeen() { return ((store.get(ASKED, {}) || {})[BASE.key] || []).slice(); }
  /* What the game itself puts on the screen, so no short answer repeats it. */
  function onShow(task) {
    var b = function (p) { return p.b; }, q = function (x) { return x.q; };
    return task === "quiz" ? D.blitz.concat(D.short, D.long).map(q) : task === "cat" ? D.picks.map(q) : task === "match" ? D.pairs.map(b) :
      task === "word" ? D.words.map(function (w) { return w.c; }) : task === "bug" ? D.bugs.map(b) : task === "flash" ? D.flash.p.map(b) :
      task === "run" || task === "roll" ? D.run.c.concat(D.run.p).map(q) : [];
  }
  /* `n` short answers for a level: of its difficulty, not asked on this
     device lately, and not about what the game asks anyway. */
  function pickShorts(task, lv, n) {
    var seen = askSeen(), show = onShow(task).map(gist), from = ASK_FROM[lv - 1], out = [];
    var secret = task === "word" ? D.words.map(function (w) { return w.w; }) : [];
    var pool = shuffle(BASE.sa || []).map(function (q) {
      var g = gist(q.q), cost = seen.lastIndexOf(askId(q)) + 1;
      if (show.some(function (h) { return alike(g, h); })) cost += 400;
      if (secret.length && (q.a || []).some(function (a) { return typedRight(a, secret); })) cost += 9000;
      return { q: q, g: g, cost: cost };
    });
    for (var i = 0; i < n; i++) {
      var want = from.length > 1 ? (n > 1 ? from[i % from.length] : pick(from)) : from[0], best = null, least = Infinity;
      pool.forEach(function (o) {
        if (out.indexOf(o) > -1) return;
        var c = o.cost + 1000 * Math.abs(o.q.d - want) + (out.some(function (p) { return alike(o.g, p.g); }) ? 5000 : 0);
        if (c < least) { least = c; best = o; }
      });
      if (best) out.push(best);
    }
    return out.map(function (o) { return o.q; });
  }
  function askNeed(q) { return q.k === "t" ? 1 : q.nd || q.p.length; }
  /* Marks one: the points got, out of askNeed, and what to say of a miss. */
  function askMark(q, text) {
    if (q.k === "t") return { got: typedRight(text, q.a) ? 1 : 0, why: "" };
    if (q.qt === undefined) {
      q.qt = stripTags(q.q + (q.c ? " " + q.c : ""));
      var said = stripTags(q.m) + " " + q.qt;
      q.dx = [];
      (BASE.kt || []).forEach(function (t, i) { if (!window.MskMarker.hits(said, [t])[0]) q.dx.push(i); });
    }
    var m = window.MskShort.mark(q, text, BASE.kt || []), hit = m.h.filter(Boolean).length, need = askNeed(q);
    var v = m.v === "check" ? m.auto : m.v;
    return { got: v === "c" ? need : v === "p" ? Math.min(hit, need - 1) : 0, why: m.why || "", list: m.v === "check" };
  }
  function askHint(q, m) {
    if (q.k === "t") {
      if (G.lv > 2) return "Not quite. You have one more try.";
      var a = q.a[0], n = a.replace(/\s/g, "").length;
      return n < 2 ? "Not quite. It is one character long." :
        "Not quite. It starts with " + a.charAt(0) + " and has " + n + (/^[A-Za-z\s]+$/.test(a) ? " letters." : " characters.");
    }
    return m.got ? "That is " + m.got + " of " + plural(askNeed(q), "point") + ". Add what is missing." :
      m.why === "hedged" ? "Give one answer, not two." :
      m.why === "wrong" ? "Part of that is not right. Change it and try again." : "Not yet. Say more, and use a key word.";
  }
  function askAnswer(q) { return (q.k === "t" ? "<b>Answer:</b> " + escHtml(q.a[0]) : "<b>Model answer:</b> " + q.m) + (q.x ? " " + q.x : ""); }
  function askDue(done, total) { return G.asked < G.sa.length && done >= Math.ceil((G.asked + 1) * total / (G.sa.length + 1)); }
  /* On to the next round, by way of a short answer when one is due: they are
     spread evenly between a game's rounds. */
  function onward(done, total, fn) {
    if (askDue(done, total)) askShort(function () { onward(done, total, fn); }); else fn();
  }
  function onwardText(done, total, text) { return askDue(done, total) ? "Short answer" : text; }
  /* Three diamonds need at least half of the short answers. */
  function askCap(stars) {
    G.capped = stars === 3 && G.asked > 0 && G.askScore < G.asked / 2;
    return G.capped ? 2 : stars;
  }
  function askChips() {
    if (G.task === "quiz") paintChips(true);
    else if (ui.ptsN) { ui.ptsN.textContent = fmt(G.task === "roll" ? rollPoints() : G.pts + G.askPts); bump(ui.ptsChip); }
  }

  /* One short answer, on a sheet over the game. The game's clocks stop. */
  function askShort(done) {
    var q = G.sa[G.asked], no = G.asked + 1, game = G, need = askNeed(q), tries = G.lv > 3 ? 1 : 2, used = 0, listed = false;
    var worth = 100 + 50 * G.lv, oldFb = ui.fb, typed = q.k === "t";
    stopClock();
    G.asked = no;
    G.asking = true;
    if (G.t0 && !G.tEnd) G.hold = performance.now();
    askNote(q);

    label(TASK_NAMES[G.task], "Short answer " + no + (G.task === "roll" ? "" : " of " + G.sa.length));
    var h = el("h2", { class: "st-wq", id: "st-ask-q", html: q.q });
    var note = el("p", { class: "st-nudge st-ask-note", id: "st-ask-note", role: "status" });
    var inp = el(typed ? "input" : "textarea", { class: "st-answer st-ask-in", type: typed ? "text" : null, rows: typed ? null : "3", id: "st-ask-in",
      maxlength: typed ? "80" : "400", autocomplete: "off", autocapitalize: "off", spellcheck: typed ? "false" : "true",
      "aria-label": "Your answer", "aria-describedby": "st-ask-q st-ask-note" });
    var check = el("button", { class: "st-go", type: "button", html: ico("i-check") + " Check" });
    var skip = el("button", { class: "st-skip", type: "button", text: "Skip and see the answer" });
    var tools = el("div", { class: "st-wtools" }, [check, skip]);
    var slot = el("div", { class: "st-fbslot" });
    var card = el("div", { class: "st-wcard st-ask-card", role: "group", "aria-labelledby": "st-ask-q" }, [
      el("div", { class: "st-whead" }, [el("span", { class: "st-pill is-cmd", text: "Short answer" }),
        need > 1 ? el("span", { class: "st-pill is-marks", text: plural(need, "point") }) : null,
        el("span", { class: "st-pill", text: tries === 1 ? "1 try" : tries + " tries" })]),
      h, q.c ? codeBox(q.c) : null, inp, note, tools, slot]);
    var over = el("div", { class: "st-ask-over" }, [card]);
    ui.fb = slot;
    ui.body.inert = true;
    stage.appendChild(over);

    function tell(text) { note.textContent = text; }
    // a key still held from the game must not type itself into the box
    var fresh = {};
    inp.addEventListener("keydown", function (e) {
      if (e.repeat && !fresh[e.code]) { e.preventDefault(); return; }
      fresh[e.code] = true;
      if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); go(false); }
    });
    check.addEventListener("click", function () { go(false); });
    skip.addEventListener("click", function () { go(true); });
    function go(skipped) {
      if (G !== game || inp.readOnly) return;
      var v = inp.value.trim();
      if (!skipped && !v) { tell("Type an answer first."); inp.focus(); return; }
      var m = skipped ? { got: 0 } : askMark(q, v);
      if (m.list && !listed) { listed = true; tell("That is a list of words. Put it in a sentence."); inp.focus(); return; }
      used += 1;
      if (!skipped && m.got < need && used < tries) {
        tell(askHint(q, m));
        sfx("pop");
        inp.classList.remove("is-shake"); void inp.offsetWidth; inp.classList.add("is-shake");
        inp.focus();
        if (typed) inp.select();
        return;
      }
      end(m, skipped);
    }
    function end(m, skipped) {
      var ok = m.got >= need, share = m.got / need, gain = Math.round(worth * share * (used > 1 ? 0.6 : 1) / 10) * 10;
      inp.readOnly = true;
      inp.classList.add(ok ? "is-right" : "is-wrong");
      note.remove(); tools.remove();
      G.askScore += share;
      G.askPts += gain;
      if (ok) G.askRight += 1; else G.askMissed.push(q);
      askChips();
      sfx(ok ? "good" : "bad");
      var head = ok ? pick(RIGHT) : skipped ? "Skipped" : m.got ? m.got + " of " + plural(need, "point") : pick(WRONG);
      var fb = roundPanel(ok, head, gain, "", askAnswer(q), "Carry on", function () {
        over.remove();
        ui.fb = oldFb;
        ui.body.inert = false;
        G.asking = false;
        if (G.hold) { G.t0 += performance.now() - G.hold; G.hold = 0; }
        done();
      });
      if (!ok && !skipped && !typed) {
        // the marker looks for phrases, so the student has the last word
        var same = el("button", { class: "st-ghost is-ink", type: "button", text: "My answer says the same" });
        same.addEventListener("click", function () {
          var more = Math.round(worth * (used > 1 ? 0.6 : 1) / 10) * 10 - gain;
          same.remove();
          G.askScore += 1 - share; G.askPts += more; G.askRight += 1;
          G.askMissed.splice(G.askMissed.indexOf(q), 1);
          fb.className = "st-catfb is-plain is-ok";
          fb.querySelector(".st-catfb-badge").innerHTML = ico("i-check");
          fb.querySelector(".st-catfb-head b").textContent = "Counted as right";
          askChips();
          say("Counted as right.");
          fb.querySelector(".st-go").focus();
        });
        fb.querySelector(".st-fb-go").appendChild(same);
      }
      say((ok ? "Right! " : skipped ? "Skipped. " : head + ". ") + stripTags(askAnswer(q)));
    }
    sfx("board");
    say("Short answer. " + stripTags(q.q) + (q.c ? " " + stripTags(q.c) : ""));
    focusFirst(inp);
  }

  /* ------------------------------------------------------------- lobby */
  function paintBest() {
    var all = store.get(RECORDS, {}) || {};
    TASKS.forEach(function (task) {
      var best = lobby.querySelector('[data-st-best="' + task + '"]');
      var r = all[recKey(D.key, task)];
      if (!best) return;
      if (!r) { best.hidden = true; return; }
      best.hidden = false;
      best.innerHTML = '<span class="st-gems" aria-hidden="true">' + [0, 1, 2].map(function (i) { return gemIcon(i < r.s); }).join("") + "</span>";
      best.appendChild(document.createTextNode("Your best: " + plural(r.s, "diamond") + ", " + fmt(r.b) + " points, " + levelsPassed(r) + " of " + LEVELS + " levels passed"));
    });
  }
  paintBest();
  if (nameIn) {
    nameIn.value = opts.name || "";
    nameIn.addEventListener("input", function () { opts.name = nameIn.value.trim().slice(0, 16); store.set(OPTS, opts); });
  }
  Array.prototype.forEach.call(lobby.querySelectorAll("[data-st-opt]"), function (b) {
    var key = b.getAttribute("data-st-opt");
    b.setAttribute("aria-pressed", String(!!opts[key]));
    b.addEventListener("click", function () {
      opts[key] = !opts[key];
      b.setAttribute("aria-pressed", String(opts[key]));
      store.set(OPTS, opts);
      if (key === "sound" && opts.sound) sfx("pop");
    });
  });
  function printAs(mode) {
    var root = document.documentElement;
    var copy = null;
    if (mode === "result") {
      var res = stage.querySelector(".st-results");
      if (!res) return;
      copy = el("div", { class: "st-printout" });
      copy.appendChild(res.cloneNode(true));
      Array.prototype.forEach.call(copy.querySelectorAll(".st-res-go, .px, .rc, canvas"), function (n) { n.remove(); });
      Array.prototype.forEach.call(copy.querySelectorAll("[id]"), function (n) { n.removeAttribute("id"); });
      document.body.appendChild(copy);
    }
    var cls = mode === "result" ? ["st-print-result"] : mode === "answers" ? ["st-print-sheet", "st-print-answers"] : ["st-print-sheet"];
    var key = document.getElementById("st-key");
    var wasOpen = key && key.open;
    if (key && mode === "answers") key.open = true;
    cls.forEach(function (c) { root.classList.add(c); });
    var done = function () {
      cls.forEach(function (c) { root.classList.remove(c); });
      if (copy && copy.parentNode) copy.parentNode.removeChild(copy);
      if (key) key.open = wasOpen;
      window.removeEventListener("afterprint", done);
    };
    window.addEventListener("afterprint", done);
    window.print();
    setTimeout(done, 1500);
  }
  Array.prototype.forEach.call(document.querySelectorAll("[data-st-print]"), function (b) {
    b.addEventListener("click", function () { printAs(b.getAttribute("data-st-print")); });
  });

  /* ------------------------------------------------------------- state */
  var G = null;
  var T = null;           // the running question clock
  var ui = {};

  function you() { return { id: "you", you: true, name: (opts.name || "").trim() || "You", pts: G.blitzPts }; }
  function standings() {
    var all = [you()].concat(G.rivals);
    return all.slice().sort(function (a, b) { return b.pts - a.pts || (a.you ? -1 : b.you ? 1 : 0); });
  }
  function rankOf(list) { for (var i = 0; i < list.length; i++) if (list[i].you) return i + 1; return list.length; }
  function rankLine(list) {
    var r = rankOf(list);
    if (r === 1) {
      var gap = list[0].pts - (list[1] ? list[1].pts : 0);
      return gap > 0 ? "You're in the lead by " + fmt(gap) + " points" : "You're in the lead";
    }
    var ahead = list[r - 2];
    return "You're " + ordinal(r) + ", " + fmt(ahead.pts - list[r - 1].pts) + " points behind " + ahead.name;
  }

  /* ------------------------------------------------------------- stage */
  function buildStage(task) {
    stage.innerHTML = "";
    stage.setAttribute("role", "dialog");
    stage.setAttribute("aria-modal", "true");
    stage.setAttribute("aria-label", TASK_NAMES[task] + ": " + D.lesson);
    stage.setAttribute("data-motion", calm() ? "calm" : "full");
    stage.appendChild(el("div", { class: "st-bg", "aria-hidden": "true", html: lobby.querySelector(".st-bg") ? lobby.querySelector(".st-bg").innerHTML : "" }));
    ui.confetti = el("canvas", { class: "st-confetti", "aria-hidden": "true" });
    ui.l1 = el("b", { text: TASK_NAMES[task] });
    ui.l2 = el("span", { text: "" });
    ui.streakN = el("span", { text: "0" });
    ui.streak = el("span", { class: "st-chip st-chip-streak", hidden: true, title: "Answer streak", html: FLAME }, []);
    ui.streak.appendChild(ui.streakN);
    var chips;
    if (task === "quiz") {
      ui.rank = el("span", { class: "st-chip st-chip-rank", hidden: true });
      ui.score = el("span", { text: "0" });
      ui.scoreChip = el("span", { class: "st-chip st-chip-score" }, [el("small", { text: "Points" }), ui.score]);
      chips = [ui.rank, ui.scoreChip, ui.streak];
    } else if (task === "cat") {
      ui.fishN = el("span", { text: "0" });
      ui.fishChip = el("span", { class: "st-chip st-chip-fish" }, [el("span", { class: "st-fish", html: FISH }), el("small", { text: "Treats" }), ui.fishN]);
      chips = [ui.fishChip, ui.streak];
    } else if (task === "word") {
      ui.wordN = el("span", { text: "0 / " + D.words.length });
      ui.ptsN = el("span", { text: "0" });
      ui.wordChip = el("span", { class: "st-chip" }, [el("small", { text: "Unlocked" }), ui.wordN]);
      ui.ptsChip = el("span", { class: "st-chip st-chip-score" }, [el("small", { text: "Points" }), ui.ptsN]);
      chips = [ui.wordChip, ui.ptsChip];
    } else if (task === "link") {
      ui.groupsN = el("span", { text: "0 / " + D.link.length });
      ui.timeN = el("span", { text: "0:00" });
      ui.groupsChip = el("span", { class: "st-chip" }, [el("small", { text: "Groups" }), ui.groupsN]);
      ui.timeChip = el("span", { class: "st-chip st-chip-time", hidden: !opts.timer }, [el("span", { html: ico("i-timer") }).firstChild, ui.timeN]);
      chips = [ui.groupsChip, ui.timeChip];
    } else if (BRAIN[task] || task === "run" || task === "roll" || task === "race" || task === "arena") {
      ui.progN = el("span", { text: "" });
      ui.progChip = el("span", { class: "st-chip" }, [el("small", { text: task === "flash" ? "Round" : task === "fib" ? "Card" : task === "run" ? "Question" : task === "roll" ? "Right" : task === "race" ? "Place" : "Round" }), ui.progN]);
      ui.ptsN = el("span", { text: "0" });
      ui.ptsChip = el("span", { class: "st-chip st-chip-gem" }, [el("span", { class: "st-chip-gemico", html: GEM }), el("small", { text: "Points" }), ui.ptsN]);
      ui.multi = el("b", { class: "st-multi", hidden: true });
      ui.streak.appendChild(ui.multi);
      chips = [ui.progChip, ui.ptsChip, ui.streak];
    } else if (task === "bug") {
      ui.caughtN = el("span", { text: "0 / " + D.bugs.length });
      ui.caughtChip = el("span", { class: "st-chip" }, [el("small", { text: "Caught" }), ui.caughtN]);
      chips = [ui.caughtChip, ui.streak];
    } else if (task === "sort") {
      ui.sortN = el("span", { text: "0 / " + D.sort.i.length });
      ui.missN = el("span", { text: "0" });
      ui.timeN = el("span", { text: "0:00" });
      ui.sortChip = el("span", { class: "st-chip" }, [el("small", { text: "Sorted" }), ui.sortN]);
      ui.missChip = el("span", { class: "st-chip" }, [el("small", { text: "Misses" }), ui.missN]);
      ui.timeChip = el("span", { class: "st-chip st-chip-time", hidden: !opts.timer }, [el("span", { html: ico("i-timer") }).firstChild, ui.timeN]);
      chips = [ui.sortChip, ui.missChip, ui.timeChip];
    } else {
      ui.pairsN = el("span", { text: "0 / " + D.pairs.length });
      ui.missN = el("span", { text: "0" });
      ui.timeN = el("span", { text: "0:00" });
      ui.pairsChip = el("span", { class: "st-chip" }, [el("small", { text: "Pairs" }), ui.pairsN]);
      ui.missChip = el("span", { class: "st-chip" }, [el("small", { text: "Misses" }), ui.missN]);
      ui.timeChip = el("span", { class: "st-chip st-chip-time", hidden: !opts.timer }, [el("span", { html: ico("i-timer") }).firstChild, ui.timeN]);
      chips = [ui.pairsChip, ui.missChip, ui.timeChip];
    }
    ui.dots = el("div", { class: "st-dots", "aria-hidden": "true" });
    var top = el("div", { class: "st-top" }, [
      el("button", { class: "st-x", type: "button", "aria-label": "Leave the game", html: ico("i-cross"), onclick: function () { leave(true); } }),
      el("div", { class: "st-top-label" }, [ui.l1, ui.l2]),
      el("span", { class: "st-top-gap" }),
      el("div", { class: "st-chips" }, chips),
      ui.dots
    ]);
    ui.screen = el("div", { class: "st-screen" });
    ui.body = el("div", { class: "st-body" }, [ui.screen]);
    ui.live = el("p", { class: "st-live", "aria-live": "polite" });
    stage.appendChild(ui.confetti);
    stage.appendChild(top);
    stage.appendChild(ui.body);
    stage.appendChild(ui.live);
  }
  function label(round, sub) { ui.l1.textContent = round; ui.l2.textContent = "Level " + G.lv + (sub ? " · " + sub : ""); }
  function say(text) { ui.live.textContent = ""; setTimeout(function () { ui.live.textContent = text; }, 30); }
  function screen(cls) {
    stopClock();
    ui.tiles = null; ui.typed = null; ui.reveal = null;
    ui.screen.className = "st-screen st-screen-in " + (cls || "");
    ui.screen.innerHTML = "";
    void ui.screen.offsetWidth;
    ui.body.scrollTop = 0;
    return ui.screen;
  }
  function focusFirst(node) { if (node) setTimeout(function () { try { node.focus({ preventScroll: false }); } catch (e) { node.focus(); } }, 40); }
  function paintChips(bump) {
    ui.score.textContent = fmt(G.blitzPts + G.writtenPts + G.askPts);
    if (bump) { ui.scoreChip.classList.remove("is-bump"); void ui.scoreChip.offsetWidth; ui.scoreChip.classList.add("is-bump"); }
    var showStreak = G.round === "blitz" && G.streak >= 2;
    ui.streak.hidden = !showStreak;
    ui.streakN.textContent = String(G.streak);
    ui.streak.classList.toggle("is-hot", G.streak >= 3);
    ui.streak.setAttribute("aria-label", "Answer streak " + G.streak);
    if (G.round === "blitz" && G.times.length > 0) {
      ui.rank.hidden = false;
      ui.rank.textContent = ordinal(rankOf(standings()));
      ui.rank.setAttribute("aria-label", "Your place: " + ordinal(rankOf(standings())));
    } else ui.rank.hidden = true;
  }
  function paintDots(list, now) {
    ui.dots.innerHTML = "";
    list.forEach(function (state, i) {
      ui.dots.appendChild(el("i", { class: state === 1 ? "is-ok" : state === 0 ? "is-bad" : i === now ? "is-now" : "" }));
    });
  }

  /* While a game is open it is the whole screen, so the page behind it is
     hidden from screen readers and from the keyboard, as behind any modal. */
  var behind = [];
  function lockScroll(on) {
    document.documentElement.classList.toggle("st-locked", on);
    behind.forEach(function (n) { n.removeAttribute("aria-hidden"); n.inert = false; });
    behind = [];
    if (!on) return;
    for (var n = stage; n && n.parentElement && n !== document.body; n = n.parentElement) {
      Array.prototype.forEach.call(n.parentElement.children, function (sib) {
        if (sib === n || /^(SCRIPT|TEMPLATE|STYLE|LINK)$/.test(sib.tagName) || sib.getAttribute("aria-hidden") === "true") return;
        sib.setAttribute("aria-hidden", "true");
        sib.inert = true;
        behind.push(sib);
      });
    }
  }
  /* Whether this lesson has a task, from the data the page carries: Sort It
     comes with Key Stage 4 and A Level lessons, which are whole topics. */
  function has(task) {
    return task === "sort" ? !!D.sort : task === "word" ? !!D.words : task === "link" ? !!D.link :
      task === "bug" ? !!D.bugs : BRAIN[task] ? !!(D.odd && D.fib && D.flash && D.link) :
      task === "run" ? !!(D.run && D.fib && D.flash && window.MskCityRun) :
      task === "roll" ? !!(D.roll && D.run && D.fib && D.flash && window.MskNeonRoll) :
      task === "race" ? !!(D.race && window.MskCarRace) :
      task === "arena" ? !!(D.arena && D.run && D.fib && D.flash) : !!TASK_NAMES[task];
  }
  function begin(task, lv, still) {
    task = has(task) ? task : "quiz";
    lv = lv || levelFor(task);
    D = levelData(task, lv);
    if (task === "quiz") {
      var Q = RULES.quiz;
      G = { round: "blitz", qi: 0, streak: 0, bestStreak: 0, right: 0, blitzPts: 0, writtenPts: 0, times: [], marks: [],
            rivals: RIVALS.map(function (r) { return { id: r.id, name: r.name, av: r.av, face: r.face, skill: r.skill + Q.skill[lv - 1], pace: r.pace * Q.pace[lv - 1], pts: 0, streak: 0 }; }),
            order: ["you", "ada", "alan", "grace", "tim"], written: { short: [], long: [] }, done: false };
    } else {
      G = { round: task, qi: 0, streak: 0, bestStreak: 0, right: 0, pts: 0, answers: [], done: false, locked: false,
            shown: 0, hints: 0, fast: 0, misses: 0, firsts: 0, caught: 0 };
    }
    G.task = task; G.lv = lv;
    // Neon Roll has no end, so it takes enough of them for a long run
    G.sa = task === "arena" ? [] : pickShorts(task, lv, task === "roll" ? 6 : ASKS[lv - 1]);
    G.asked = 0; G.askRight = 0; G.askScore = 0; G.askPts = 0; G.askMissed = [];
    buildStage(task);
    stage.hidden = false;
    stage.setAttribute("data-round", task === "quiz" ? "blitz" : task);
    lockScroll(true);
    if (task === "quiz") splash("blitz");
    else if (task === "cat") catSplash();
    else if (task === "sort") sortSplash();
    else if (task === "word") wordSplash();
    else if (task === "link") linkSplash();
    else if (task === "bug") bugSplash();
    else if (task === "odd") oddSplash();
    else if (task === "flash") flashSplash();
    else if (task === "fib") fibSplash();
    else if (task === "run") runSplash();
    else if (task === "roll") rollSplash();
    else if (task === "race") raceSplash();
    else if (task === "arena") arenaSplash();
    else matchSplash();
    var now = levelRow();
    if (!still || !now) return;
    // another level picked: the same screen again, without its entrance
    ui.screen.classList.add("is-still");
    say("Level " + lv + ": " + levelLine() + ".");
    focusFirst(now);
  }
  function leave(ask) {
    if (ask && G && !G.done && !window.confirm("Leave the game without saving its score?")) return;
    var task = G ? G.task : "quiz";
    stopClock();
    if (G && G.tick) clearInterval(G.tick);
    if (G && G.busy) clearTimeout(G.busy);
    if (G && G.world) { G.world.destroy(); G.world = null; }
    stage.hidden = true;
    stage.innerHTML = "";
    lockScroll(false);
    G = null;
    D = BASE;
    stage.classList.remove("is-running");
    paintBest();
    focusFirst(starts[task]);
  }
  TASKS.forEach(function (task) {
    if (starts[task]) starts[task].addEventListener("click", function () { begin(task); });
  });

  /* Tab stays inside the game, Escape offers to leave, and number keys pick
     tiles. Listened for on the document, not the stage, because focus can land
     on the page itself for a moment when one screen replaces another. */
  document.addEventListener("keydown", function (e) {
    if (!G || stage.hidden) return;
    if (G.task === "arena" && G.world && !G.done && G.world.key(e)) { e.preventDefault(); return; }
    if (e.key === "Escape") { e.preventDefault(); leave(true); return; }
    if (e.key === "Tab") {
      var f = Array.prototype.filter.call(stage.querySelectorAll("button, input, textarea, select, a[href], [tabindex='0']"), function (n) {
        return !n.disabled && n.offsetParent !== null && !n.closest("[inert]");
      });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (!stage.contains(document.activeElement)) { e.preventDefault(); (e.shiftKey ? last : first).focus(); }
      else if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      return;
    }
    var tag = (e.target.tagName || "").toLowerCase();
    if (G.asking) return;
    if (tag === "input" || tag === "textarea" || tag === "select" || e.ctrlKey || e.metaKey || e.altKey) return;
    if (G.task === "word" && G.word && !G.locked && !G.done) {
      /* Code Word is typed straight onto its tiles. Enter sends the guess
         from anywhere except a button that has a job of its own; a letter key
         of the drawn keyboard does not count as one. */
      var letterKey = tag === "button" && e.target.classList.contains("st-kb") && (e.target.getAttribute("data-k") || "").length === 1;
      if (/^[a-zA-Z]$/.test(e.key)) { e.preventDefault(); wordType(e.key.toUpperCase()); return; }
      if (e.key === "Backspace") { e.preventDefault(); wordDelete(); return; }
      if (e.key === "Enter" && ((tag !== "button" && tag !== "a") || letterKey)) { e.preventDefault(); wordSubmit(); return; }
    }
    if (G.task === "fib" && G.deck && !G.locked && !G.done && (e.key === "ArrowLeft" || e.key === "ArrowRight")) {
      e.preventDefault(); fibAnswer(e.key === "ArrowRight", false); return;
    }
    if (G.task === "run" && G.world && !G.done && runKey(e, tag)) { e.preventDefault(); return; }
    if (G.task === "roll" && G.world && !G.done && rollKey(e, tag)) { e.preventDefault(); return; }
    if (G.task === "race" && G.world && !G.done && raceKey(e, tag)) { e.preventDefault(); return; }
    if (/^[1-6]$/.test(e.key) && ui.tiles && !G.locked) {
      var t = ui.tiles[parseInt(e.key, 10) - 1];
      if (t && !t.disabled) { e.preventDefault(); t.click(); }
    }
  });

  /* ------------------------------------------------------------- splash */
  var ROUND = {
    blitz: { n: 1, name: "Quiz Blitz", art: 0 },
    short: { n: 2, name: "Quick Fire", art: 1 },
    long: { n: 3, name: "Big Think", art: 2 }
  };
  function roundArt(kind) {
    var icons = lobby.querySelectorAll(".st-round-ico");
    var i = ROUND[kind].art;
    return icons[i] ? icons[i].innerHTML : "";
  }
  function splash(kind) {
    G.round = kind;
    stage.setAttribute("data-round", kind);
    var R = ROUND[kind];
    label(R.name, "Round " + R.n + " of 3");
    ui.dots.innerHTML = "";
    paintChips(false);
    var s = screen("st-splash");
    s.appendChild(el("span", { class: "st-splash-tag", text: "Round " + R.n }));
    s.appendChild(el("div", { class: "st-splash-ico", "aria-hidden": "true", html: roundArt(kind) }));
    var h = el("h2", { tabindex: "-1", text: R.name });
    s.appendChild(h);
    var sub;
    if (kind === "blitz") sub = "Race four computer players through " + plural(D.blitz.length, "question") + (opts.timer ? " against the clock." : ", with no clock.");
    else if (kind === "short") sub = plural(D.short.length, "short answer") + ", marked for the key points.";
    else sub = plural(D.long.length, "long answer") + ": explain fully, as every mark point counts.";
    s.appendChild(el("p", { text: sub }));
    if (kind === "blitz") {
      var row = el("div", { class: "st-rivals" });
      G.rivals.forEach(function (r) { row.appendChild(el("span", { class: "st-rival" }, [avatar(r), r.name])); });
      s.appendChild(row);
      var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Ready" });
      s.appendChild(go);
      go.addEventListener("click", function () { countdown(s, go); });
      focusFirst(go);
    } else {
      var next = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Go" });
      next.addEventListener("click", function () { written(kind, 0); });
      s.appendChild(next);
      sfx("board");
      focusFirst(next);
    }
    say("Round " + R.n + ": " + R.name + ". " + sub);
  }
  function countdown(s, go) {
    Array.prototype.forEach.call(s.querySelectorAll(".st-lvls, .st-lvl-line"), function (n) { n.remove(); });
    go.remove();
    if (calm()) { blitz(0); return; }
    var c = el("div", { class: "st-count", "aria-hidden": "true" });
    s.appendChild(c);
    var n = 3, game = G;
    (function tick() {
      if (G !== game) return;
      if (n === 0) { sfx("go"); blitz(0); return; }
      c.textContent = String(n);
      c.classList.remove("is-pop"); void c.offsetWidth; c.classList.add("is-pop");
      sfx("count");
      n -= 1;
      setTimeout(tick, 800);
    })();
  }

  /* -------------------------------------------------------------- clock */
  function stopClock() { if (T) { T.stop(); T = null; } }
  function clock(limitMs, ring, num, box, onEnd) {
    var C = 2 * Math.PI * 46, t0 = performance.now(), raf = 0, stopped = false, lastWhole = -1;
    ring.style.strokeDasharray = C.toFixed(2);
    var api = {
      elapsed: function () { return performance.now() - t0; },
      stop: function () { stopped = true; cancelAnimationFrame(raf); }
    };
    if (!opts.timer) { box.classList.add("is-off"); num.textContent = "No clock"; return api; }
    (function frame(now) {
      if (stopped) return;
      var left = Math.max(0, limitMs - (now - t0));
      ring.style.strokeDashoffset = (C * (1 - left / limitMs)).toFixed(2);
      var whole = Math.ceil(left / 1000);
      if (whole !== lastWhole) {
        lastWhole = whole;
        num.textContent = String(whole);
        box.classList.toggle("is-mid", left <= limitMs * 0.5 && left > 5000);
        box.classList.toggle("is-low", left <= 5000);
        if (left <= 5000 && left > 0) sfx("tick");
        if (whole === 5) say("5 seconds left");
      }
      if (left <= 0) { stopped = true; onEnd(); return; }
      raf = requestAnimationFrame(frame);
    })(t0);
    return api;
  }

  /* --------------------------------------------------------- quiz blitz */
  function blitzDots() {
    return D.blitz.map(function (q, i) { return i < G.times.length ? (G.times[i].ok ? 1 : 0) : -1; });
  }
  function blitz(i) {
    if (!G) return;
    G.round = "blitz"; G.qi = i; G.locked = false;
    var q = D.blitz[i];
    label("Quiz Blitz", "Question " + (i + 1) + " of " + D.blitz.length);
    paintDots(blitzDots(), i);
    paintChips(false);
    var s = screen("st-blitz st-kind-" + q.k);

    var card = el("div", { class: "st-qcard" });
    card.appendChild(el("p", { class: "st-qmeta", html: "<span>Question " + (i + 1) + '</span><span class="st-kind">' +
      (q.k === "multi" ? "Pick " + q.n : KIND[q.k].label) + "</span>" }));
    var h = el("h2", { class: "st-qtext", tabindex: "-1", html: q.q });
    card.appendChild(h);
    if (q.c) card.appendChild(codeBox(q.c));
    var hint = q.k === "multi" ? "Pick " + q.n + " answers, then lock them in." : q.k === "order" ? "Tap them in order, first to last." :
      q.k === "type" ? "Type your answer, then press Enter." : "";
    if (hint) card.appendChild(el("p", { class: "st-qhint", text: hint }));

    var ring = document.createElementNS("http://www.w3.org/2000/svg", "circle");
    var num = el("span", { class: "st-timer-n" });
    var box = el("div", { class: "st-timer", role: "timer", "aria-label": opts.timer ? q.t + " seconds to answer" : "No clock" });
    box.innerHTML = '<svg viewBox="0 0 104 104" aria-hidden="true"><circle class="st-ring-bg" cx="52" cy="52" r="46"/></svg>';
    ring.setAttribute("class", "st-ring"); ring.setAttribute("cx", "52"); ring.setAttribute("cy", "52"); ring.setAttribute("r", "46");
    box.firstChild.appendChild(ring);
    box.appendChild(num);
    G.cat = pixel("think");
    var side = el("div", { class: "st-side" }, [box, G.cat ? el("div", { class: "st-host" }, [G.cat]) : null]);
    s.appendChild(el("div", { class: "st-qrow" }, [card, side]));

    ui.tiles = [];
    var area = el("div", { class: "st-play" });
    s.appendChild(area);
    if (q.k === "choice") playChoice(q, area);
    else if (q.k === "tf") playTf(q, area);
    else if (q.k === "multi") playMulti(q, area);
    else if (q.k === "order") playOrder(q, area);
    else playType(q, area);
    ui.fb = el("div", { class: "st-fbslot" });
    s.appendChild(ui.fb);

    focusFirst(q.k === "type" ? ui.typed : h);
    T = clock(q.t * 1000, ring, num, box, function () { finish({ ok: false, late: true }); });
  }

  function tile(i, html, cls) {
    var b = el("button", { class: "st-tile st-c" + (i % 6) + (cls ? " " + cls : ""), type: "button",
                           "aria-label": SHAPE_NAMES[i % 6] + " " + (i + 1) + ": " + stripTags(html) },
      [el("span", { html: shape(i) }).firstChild, el("span", { class: "st-tile-t", html: html }),
       el("span", { class: "st-k", "aria-hidden": "true", text: String(i + 1) }),
       el("span", { class: "st-mark", "aria-hidden": "true" })]);
    ui.tiles.push(b);
    return b;
  }
  function grid(n, extra) {
    return el("div", { class: "st-answers" + (n === 3 ? " is-three" : n > 4 ? " is-many" : "") + (extra ? " " + extra : "") });
  }
  function markTile(b, right) {
    var m = b.querySelector(".st-mark");
    b.classList.add(right ? "is-right" : "is-wrong");
    m.innerHTML = ico(right ? "i-check" : "i-cross");
  }
  function lockTiles() { ui.tiles.forEach(function (b) { b.disabled = true; }); }

  function playChoice(q, area) {
    var opts2 = shuffle(q.o.map(function (h, k) { return { h: h, k: k }; }));
    var g = grid(opts2.length);
    var picked = null;
    ui.answer = q.o[0];
    ui.reveal = function () {
      lockTiles();
      ui.tiles.forEach(function (t, j) {
        if (opts2[j].k === 0) markTile(t, true);
        else if (t === picked) markTile(t, false);
        else t.classList.add("is-dim");
      });
    };
    opts2.forEach(function (o, i) {
      var b = tile(i, o.h);
      b.addEventListener("click", function () {
        if (G.locked) return;
        picked = b;
        finish({ ok: o.k === 0 });
      });
      g.appendChild(b);
    });
    area.appendChild(g);
  }
  function playTf(q, area) {
    var g = grid(2);
    area.classList.add("st-tf");
    var picked = null;
    ui.answer = q.a ? "True" : "False";
    ui.reveal = function () {
      lockTiles();
      ui.tiles.forEach(function (t, j) {
        if ((j === 0) === q.a) markTile(t, true); else if (t === picked) markTile(t, false); else t.classList.add("is-dim");
      });
    };
    [[true, "True", 1], [false, "False", 0]].forEach(function (v) {
      var b = el("button", { class: "st-tile st-c" + v[2], type: "button", "aria-label": v[1] + ", key " + (v[0] ? 1 : 2) },
        [el("span", { html: shape(v[2] === 1 ? 1 : 0) }).firstChild, el("span", { class: "st-tile-t", text: v[1] }),
         el("span", { class: "st-k", "aria-hidden": "true", text: v[0] ? "1" : "2" }), el("span", { class: "st-mark", "aria-hidden": "true" })]);
      ui.tiles.push(b);
      b.addEventListener("click", function () {
        if (G.locked) return;
        picked = b;
        finish({ ok: v[0] === q.a });
      });
      g.appendChild(b);
    });
    area.appendChild(g);
  }
  function playMulti(q, area) {
    var items = shuffle(q.o.map(function (h, k) { return { h: h, k: k }; }));
    var chosen = [];
    var g = grid(items.length);
    var lock = el("button", { class: "st-go", type: "button", disabled: true, html: ico("i-check") + " Lock in" });
    items.forEach(function (o, i) {
      var b = tile(i, o.h);
      b.setAttribute("aria-pressed", "false");
      b.addEventListener("click", function () {
        if (G.locked) return;
        var at = chosen.indexOf(i);
        if (at > -1) chosen.splice(at, 1); else chosen.push(i);
        b.classList.toggle("is-on", at < 0);
        b.setAttribute("aria-pressed", String(at < 0));
        lock.disabled = chosen.length !== q.n;
        sfx("pop");
      });
      g.appendChild(b);
    });
    ui.answer = q.o.slice(0, q.n).join("; ");
    ui.reveal = function () {
      lockTiles();
      lock.remove();
      ui.tiles.forEach(function (t, j) {
        var right = items[j].k < q.n, picked = chosen.indexOf(j) > -1;
        t.classList.remove("is-on");
        if (right) markTile(t, true); else if (picked) markTile(t, false); else t.classList.add("is-dim");
      });
    };
    lock.addEventListener("click", function () {
      if (G.locked || chosen.length !== q.n) return;
      finish({ ok: chosen.every(function (i) { return items[i].k < q.n; }) });
    });
    area.appendChild(g);
    area.appendChild(el("div", { class: "st-actions" }, [lock]));
  }
  function playOrder(q, area) {
    var items = shuffle(q.o.map(function (h, k) { return { h: h, k: k }; }));
    var placed = [];
    var slots = el("div", { class: "st-slots", style: "--n:" + Math.min(q.o.length, 4) });
    var slotEls = q.o.map(function (h, n) {
      var sl = el("button", { class: "st-slot", type: "button", "aria-label": "Place " + (n + 1) + ": empty" }, [el("b", { text: String(n + 1) }), el("span", { text: "" })]);
      sl.addEventListener("click", function () {
        if (G.locked || n >= placed.length) return;
        placed.splice(n, 1);
        paint();
      });
      slots.appendChild(sl);
      return sl;
    });
    var g = grid(items.length);
    var lock = el("button", { class: "st-go", type: "button", disabled: true, html: ico("i-check") + " Lock in" });
    var clear = el("button", { class: "st-ghost", type: "button", text: "Clear" });
    function paint() {
      slotEls.forEach(function (sl, n) {
        var it = placed[n] !== undefined ? items[placed[n]] : null;
        sl.classList.toggle("is-filled", !!it);
        sl.lastChild.innerHTML = it ? it.h : "";
        sl.setAttribute("aria-label", "Place " + (n + 1) + ": " + (it ? stripTags(it.h) + ". Activate to take it out." : "empty"));
      });
      ui.tiles.forEach(function (t, i) {
        var used = placed.indexOf(i) > -1;
        t.classList.toggle("is-used", used);
        t.disabled = used;
      });
      lock.disabled = placed.length !== items.length;
    }
    items.forEach(function (o, i) {
      var b = tile(i, o.h);
      b.addEventListener("click", function () {
        if (G.locked || placed.indexOf(i) > -1) return;
        placed.push(i);
        sfx("pop");
        paint();
        if (placed.length === items.length) focusFirst(lock);
      });
      g.appendChild(b);
    });
    clear.addEventListener("click", function () { if (!G.locked) { placed = []; paint(); } });
    ui.answer = q.o.join(" &rarr; ");
    ui.reveal = function () {
      lockTiles();
      lock.remove(); clear.remove();
      slotEls.forEach(function (sl, n) {
        var it = placed[n] !== undefined ? items[placed[n]] : null;
        var right = !!it && it.k === n;
        sl.disabled = true;
        sl.classList.add(right ? "is-right" : "is-wrong");
      });
      ui.tiles.forEach(function (t) { t.classList.add("is-dim"); });
    };
    lock.addEventListener("click", function () {
      if (G.locked || placed.length !== items.length) return;
      finish({ ok: placed.every(function (i, n) { return items[i].k === n; }) });
    });
    area.appendChild(slots);
    area.appendChild(g);
    area.appendChild(el("div", { class: "st-actions" }, [clear, lock]));
  }
  function plainAnswer(s) {
    return String(s || "").toLowerCase().replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, " ").trim()
      .replace(/^["']+|["']+$/g, "").replace(/\.$/, "").trim()
      // a dashed word is the same answer as the word without its dash
      .replace(/([a-z])[-\u2010-\u2015](?=[a-z]{2})/g, "$1 ").replace(/\be ?waste\b/g, "electronic waste");
  }
  function typedRight(value, accept) {
    var g = plainAnswer(value), sq = g.replace(/ /g, "");
    if (!g) return false;
    return accept.some(function (a) {
      var w = plainAnswer(a), wsq = w.replace(/ /g, "");
      if (w === g || wsq === sq) return true;
      var num = /^-?\d[\d,]*(\.\d+)?$/;
      return num.test(wsq) && num.test(sq) && parseFloat(wsq.replace(/,/g, "")) === parseFloat(sq.replace(/,/g, ""));
    });
  }
  function playType(q, area) {
    var input = el("input", { type: "text", autocomplete: "off", spellcheck: "false", autocapitalize: "off", "aria-label": "Your answer" });
    var lock = el("button", { class: "st-go", type: "button", html: ico("i-check") + " Lock in" });
    ui.typed = input;
    ui.answer = escHtml(q.a[0]);
    ui.reveal = function () {
      input.readOnly = true;
      input.classList.add(typedRight(input.value, q.a) ? "is-right" : "is-wrong");
      lock.remove();
    };
    function go() {
      if (G.locked) return;
      if (!input.value.trim()) { input.focus(); return; }
      finish({ ok: typedRight(input.value, q.a) });
    }
    input.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go(); } });
    lock.addEventListener("click", go);
    area.appendChild(el("div", { class: "st-typed" }, [input, lock]));
  }

  function points(ms, limit, streak) {
    var base = opts.timer ? Math.round(1000 * (1 - 0.5 * Math.min(1, ms / limit))) : 800;
    return { base: base, bonus: Math.min(Math.max(streak - 1, 0), 5) * 100 };
  }
  function rivalsPlay(q) {
    var limit = q.t * 1000;
    G.rivals.forEach(function (r) {
      var ok = Math.random() < Math.min(0.97, r.skill * KIND[q.k].odds);
      if (ok) {
        r.streak += 1;
        var p = points(limit * Math.min(0.95, Math.max(0.12, r.pace + Math.random() * 0.42)), limit, r.streak);
        r.pts += p.base + p.bonus;
      } else r.streak = 0;
    });
  }

  function finish(res) {
    if (!G || G.locked) return;
    G.locked = true;
    var q = D.blitz[G.qi];
    var ms = T ? T.elapsed() : 0;
    stopClock();
    var before = rankOf(standings());
    var gain = { base: 0, bonus: 0 };
    if (res.ok) {
      G.streak += 1; G.right += 1;
      G.bestStreak = Math.max(G.bestStreak, G.streak);
      gain = points(ms, q.t * 1000, G.streak);
      G.blitzPts += gain.base + gain.bonus;
    } else G.streak = 0;
    G.times.push({ ok: !!res.ok, ms: ms, limit: q.t * 1000 });
    rivalsPlay(q);
    if (ui.reveal) ui.reveal();
    paintDots(blitzDots(), -1);
    paintChips(res.ok);
    sfx(res.ok ? "good" : "bad");
    setMood(G.cat, res.ok ? (G.streak >= 3 ? "cheer" : "happy") : "think");

    var list = standings(), after = rankOf(list);
    var last = G.qi === D.blitz.length - 1, board = !last && (G.qi + 1) % 4 === 0;
    var head = res.late ? "Time's up!" : res.ok ? pick(RIGHT) : pick(WRONG);
    var cls = res.late ? "is-late" : res.ok ? "is-ok" : "is-bad";
    var rankMsg = rankLine(list) + (after < before ? ". Up " + plural(before - after, "place") + "!" : "");
    var pts = el("span", { class: "st-fb-pts", text: "+0" });
    var next = el("button", { class: "st-go", type: "button", html: (last ? "See the podium" : board ? "See the scoreboard" : onwardText(G.qi + 1, D.blitz.length, "Next question")) + " " + ico("i-arrow-right") });
    var expl = (res.ok ? "" : '<span class="st-fb-ans"><b>Answer:</b> ' + ui.answer + "</span>") + q.x;
    var fb = el("div", { class: "st-fb " + cls, role: "status" }, [
      el("span", { class: "st-fb-badge", "aria-hidden": "true", html: ico(res.ok ? "i-check" : res.late ? "i-clock" : "i-cross") }),
      el("div", { class: "st-fb-head" }, [el("b", { text: head }), el("span", { text: rankMsg })]),
      pts,
      G.streak >= 2 ? el("div", { class: "st-fb-streak", html: FLAME + "<span>Answer streak " + G.streak + (gain.bonus ? ": +" + gain.bonus + " bonus" : "") + "</span>" }) : null,
      el("p", { class: "st-fb-x", html: expl }),
      el("div", { class: "st-fb-go" }, [next])
    ]);
    ui.fb.appendChild(fb);
    countUp(pts, 0, gain.base + gain.bonus, 700, "+");
    next.addEventListener("click", function () {
      var on = function () { onward(G.qi + 1, D.blitz.length, function () { blitz(G.qi + 1); }); };
      if (last) podium();
      else if (board) scoreboard(on);
      else on();
    });
    setTimeout(function () {
      try { fb.scrollIntoView({ behavior: calm() ? "auto" : "smooth", block: "nearest" }); } catch (e) { fb.scrollIntoView(false); }
      next.focus({ preventScroll: true });
    }, calm() ? 0 : 350);
  }

  /* ------------------------------------------------- scoreboard, podium */
  function scoreboard(next) {
    label("Quiz Blitz", "Scoreboard after " + plural(G.qi + 1, "question"));
    paintChips(false);
    var s = screen("st-board-wrap");
    var list = standings();
    var top = list[0].pts || 1;
    s.appendChild(el("h2", { tabindex: "-1", text: "Scoreboard" }));
    s.appendChild(el("p", { text: rankLine(list) }));
    var ol = el("ol", { class: "st-board" });
    var prevOrder = G.order || list.map(function (p) { return p.id; });
    var rows = {};
    list.forEach(function (p) {
      var bar = el("i", { style: "--w:0%" });
      var ptsEl = el("span", { class: "st-row-pts", text: fmt(p.pts) });
      rows[p.id] = el("li", { class: "st-row" + (p.you ? " is-you" : "") }, [
        el("span", { class: "st-row-rank", text: "" }), avatar(p),
        el("span", { class: "st-row-name" }, [el("b", { text: p.name + (p.you ? "" : " (computer)") }), el("span", { class: "st-row-bar" }, [bar])]),
        ptsEl]);
      rows[p.id]._bar = bar; rows[p.id]._pts = p.pts;
    });
    prevOrder.forEach(function (id) { if (rows[id]) ol.appendChild(rows[id]); });
    s.appendChild(ol);
    var go = el("button", { class: "st-go", type: "button", html: onwardText(G.qi + 1, D.blitz.length, "Next question") + " " + ico("i-arrow-right") });
    go.addEventListener("click", next);
    s.appendChild(go);
    sfx("board");
    // FLIP: rows start where they stood last time, then slide to their new places.
    var first = {};
    list.forEach(function (p) { first[p.id] = rows[p.id].getBoundingClientRect().top; });
    list.forEach(function (p, i) { ol.appendChild(rows[p.id]); rows[p.id].firstChild.textContent = String(i + 1); });
    if (!calm()) {
      list.forEach(function (p) {
        var dy = first[p.id] - rows[p.id].getBoundingClientRect().top;
        if (dy) {
          rows[p.id].style.transform = "translateY(" + dy + "px)";
          rows[p.id].style.transition = "none";
        }
      });
      requestAnimationFrame(function () {
        requestAnimationFrame(function () {
          list.forEach(function (p, i) {
            rows[p.id].style.transition = "transform .9s cubic-bezier(.2,.8,.3,1) " + (0.1 + i * 0.05) + "s";
            rows[p.id].style.transform = "";
          });
        });
      });
    }
    setTimeout(function () { list.forEach(function (p) { rows[p.id]._bar.style.setProperty("--w", Math.round(100 * p.pts / top) + "%"); }); }, 60);
    G.order = list.map(function (p) { return p.id; });
    say("Scoreboard. " + rankLine(list) + ".");
    focusFirst(go);
  }

  function podium() {
    label("Quiz Blitz", "Final standings");
    ui.dots.innerHTML = "";
    var list = standings(), r = rankOf(list);
    G.place = r;
    paintChips(false);
    var s = screen("st-board-wrap");
    s.appendChild(el("h2", { tabindex: "-1", text: r === 1 ? "You won the Quiz Blitz!" : r <= 3 ? "You made the podium!" : "Quiz Blitz finished" }));
    s.appendChild(el("p", { text: "You got " + G.right + " of " + D.blitz.length + " right" + (G.bestStreak >= 2 ? ", with a best streak of " + G.bestStreak : "") + "." }));
    var pod = el("div", { class: "st-podium" });
    [1, 0, 2].forEach(function (k) {
      var p = list[k];
      if (!p) return;
      pod.appendChild(el("div", { class: "st-pod st-pod-" + (k + 1) + (p.you ? " is-you" : "") }, [
        k === 0 ? el("span", { html: '<svg class="st-crown" viewBox="0 0 40 28" aria-hidden="true"><path d="M3 25 5 6l9 9 6-12 6 12 9-9 2 19Z" fill="#FDE047" stroke="#B45309" stroke-width="2" stroke-linejoin="round"/></svg>' }).firstChild : null,
        avatar(p), el("span", { class: "st-pod-name", text: p.name }), el("span", { class: "st-pod-pts", text: fmt(p.pts) + " points" }),
        el("div", { class: "st-pod-block", text: String(k + 1) })]));
    });
    s.appendChild(pod);
    if (r > 3) {
      var me = list[r - 1];
      var ol = el("ol", { class: "st-board", start: String(r) });
      ol.appendChild(el("li", { class: "st-row is-you" }, [el("span", { class: "st-row-rank", text: String(r) }), avatar(me),
        el("span", { class: "st-row-name" }, [el("b", { text: me.name })]), el("span", { class: "st-row-pts", text: fmt(me.pts) })]));
      s.appendChild(ol);
    }
    var go = el("button", { class: "st-go", type: "button", html: "On to Round 2 " + ico("i-arrow-right") });
    go.addEventListener("click", function () { splash("short"); });
    s.appendChild(go);
    if (r <= 3) { setTimeout(function () { confetti(ui.confetti, 3800); sfx("win"); }, calm() ? 0 : 1100); }
    else sfx("board");
    say("You finished " + ordinal(r) + ". " + G.right + " of " + D.blitz.length + " right.");
    focusFirst(s.querySelector("h2"));
  }

  /* ----------------------------------------------------- written rounds */
  function written(kind, i) {
    if (!G) return;
    var list = D[kind], w = list[i];
    G.round = kind;
    var R = ROUND[kind];
    label(R.name, "Question " + (i + 1) + " of " + list.length);
    paintDots(list.map(function (x, k) { var r = G.written[kind][k]; return r ? (r.got > 0 ? 1 : 0) : -1; }), i);
    paintChips(false);
    var s = screen("st-written");
    var card = el("div", { class: "st-wcard" });
    G.cat = pixel("wave");
    if (G.cat) card.appendChild(el("div", { class: "st-whost", "aria-hidden": "true" }, [G.cat]));
    var head = el("div", { class: "st-whead" });
    if (w.cmd) head.appendChild(el("span", { class: "st-pill is-cmd", text: w.cmd }));
    head.appendChild(el("span", { class: "st-pill is-marks", text: plural(w.m, "mark") }));
    card.appendChild(head);
    var h = el("h2", { class: "st-wq", tabindex: "-1", html: w.q });
    card.appendChild(h);
    if (w.c) card.appendChild(codeBox(w.c));

    var target = kind === "long" ? w.m * 15 : Math.max(8, w.m * 10);
    var area = el("textarea", { class: "st-answer" + (kind === "long" ? " is-long" : ""), rows: kind === "long" ? "8" : "3",
                                "aria-label": "Your answer", spellcheck: "true",
                                placeholder: kind === "long" ? "Write your answer in full sentences." : "Type your answer." });
    var count = el("span", { text: "0 words" });
    var meter = el("span", { class: "st-meter", "aria-hidden": "true" }, [el("i", {})]);
    var meta = el("div", { class: "st-wmeta" }, [count, meter, el("span", { text: "Aim for about " + target + " words" })]);
    area.addEventListener("focus", function () { setMood(G.cat, "think"); });
    area.addEventListener("input", function () {
      var n = words(area.value);
      count.textContent = plural(n, "word");
      meter.firstChild.style.setProperty("--w", Math.min(100, Math.round(100 * n / target)) + "%");
    });
    var frame = null;
    var help = null;
    if (w.f && w.f.length) {
      frame = el("div", { class: "st-frame", hidden: true });
      w.f.forEach(function (start) {
        frame.appendChild(el("button", { type: "button", text: start + "...", onclick: function () {
          var v = area.value.replace(/\s+$/, "");
          area.value = (v ? v + (/[.!?]$/.test(v) ? " " : ". ") : "") + start + " ";
          area.dispatchEvent(new Event("input"));
          area.focus();
          area.selectionStart = area.selectionEnd = area.value.length;
        } }));
      });
      help = el("button", { class: "st-help", type: "button", "aria-expanded": "false", text: "Need a start?" });
      help.addEventListener("click", function () {
        frame.hidden = !frame.hidden;
        help.setAttribute("aria-expanded", String(!frame.hidden));
      });
    }
    var nudge = el("p", { class: "st-nudge", hidden: true, text: "Write something first, even one sentence. Then mark it." });
    var mark = el("button", { class: "st-go", type: "button", html: ico("i-check") + " Mark my answer" });
    var skip = el("button", { class: "st-skip", type: "button", text: "Skip and see the answer" });
    var tools = el("div", { class: "st-wtools" }, [mark, help, skip]);
    card.appendChild(area);
    card.appendChild(meta);
    if (frame) card.appendChild(frame);
    card.appendChild(nudge);
    card.appendChild(tools);
    var result = el("div", { class: "st-wres", hidden: true });
    card.appendChild(result);
    s.appendChild(card);

    function doMark(skipped) {
      if (!skipped && !area.value.trim()) { nudge.hidden = false; area.focus(); return; }
      nudge.hidden = true;
      area.readOnly = true;
      tools.remove();
      if (frame) frame.hidden = true;
      var hits = window.MskMarker ? window.MskMarker.hits(skipped ? "" : area.value, w.p.map(function (p) { return p.a; }),
        { prompt: stripTags(w.q), texts: w.p.map(function (p) { return stripTags(p.t); }) }) :
        w.p.map(function () { return false; });
      var got = Math.min(w.m, hits.filter(Boolean).length);
      var rec = G.written[kind][i] = { got: got, max: w.m, auto: got };
      showResult(result, kind, w, hits, rec, skipped, i, list.length);
    }
    mark.addEventListener("click", function () { doMark(false); });
    skip.addEventListener("click", function () { doMark(true); });
    area.addEventListener("keydown", function (e) { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); doMark(false); } });
    say(R.name + ", question " + (i + 1) + " of " + list.length + ". " + w.m + " marks.");
    focusFirst(h);
  }

  function showResult(box, kind, w, hits, rec, skipped, i, n) {
    box.hidden = false;
    box.innerHTML = "";
    var per = PER_MARK[kind];
    var gainEl = el("span", { class: "st-gain" + (rec.got ? "" : " is-zero"), text: "+" + fmt(rec.got * per) });
    var scoreN = el("span", { class: "st-score-n", html: rec.got + " <small>/ " + w.m + "</small>" });
    var msg = skipped ? "Skipped: read the answer, then try it from memory." :
      rec.got >= w.m ? pick(["Full marks!", "Every point covered!", "Top answer!"]) :
      rec.got ? "Part marks: the unticked points show what to add." : "No mark points found yet, so read the model answer.";
    var msgEl = el("span", { class: "st-score-msg", text: msg });
    box.appendChild(el("div", { class: "st-score" }, [scoreN, gainEl, msgEl]));
    box.appendChild(el("p", { class: "st-ms-head", text: "Mark scheme: one mark per point" + (w.p.length > w.m ? ", up to " + w.m : "") }));
    var ul = el("ul", { class: "st-ms" });
    w.p.forEach(function (p, k) {
      ul.appendChild(el("li", { class: hits[k] ? "is-hit" : "", style: "animation-delay:" + (k * 0.12) + "s" }, [
        el("span", { class: "st-tick", "aria-hidden": "true", html: ico(hits[k] ? "i-check" : "i-cross") }),
        el("span", { html: p.t + (hits[k] ? '<span class="sr-only"> (found in your answer)</span>' : '<span class="sr-only"> (not found)</span>') })]));
    });
    box.appendChild(ul);
    box.appendChild(el("div", { class: "st-model", html: "<b>Model answer</b>" + w.model }));
    var sel = el("select", { "aria-label": "Your mark" });
    for (var m = 0; m <= w.m; m++) sel.appendChild(el("option", { value: String(m), text: m + " / " + w.m, selected: m === rec.got }));
    sel.addEventListener("change", function () {
      rec.got = parseInt(sel.value, 10);
      scoreN.innerHTML = rec.got + " <small>/ " + w.m + "</small>";
      gainEl.textContent = "+" + fmt(rec.got * per);
      gainEl.classList.toggle("is-zero", !rec.got);
      recount();
    });
    if (kind === "long" || w.m >= 4) {
      box.appendChild(el("p", { class: "st-provisional", text: "Provisional mark: check it against the mark scheme, then set your own mark." }));
    }
    box.appendChild(el("label", { class: "st-self" }, [el("span", { text: "Said it another way? Change your mark:" }), sel]));
    var last = i === n - 1;
    var go = el("button", { class: "st-go", type: "button", html: (last ? (kind === "short" ? "On to Round 3" : "See my results") : "Next question") + " " + ico("i-arrow-right") });
    go.addEventListener("click", function () {
      if (!last) written(kind, i + 1);
      else if (kind === "short") splash("long");
      else results();
    });
    box.appendChild(go);
    recount();
    paintChips(rec.got > 0);
    sfx(rec.got ? "good" : "pop");
    if (G.cat) setMood(G.cat, rec.got >= w.m ? "cheer" : "happy");
    say(skipped ? "Skipped: the model answer is shown." : "You scored " + rec.got + " of " + w.m + ". " + msg);
    setTimeout(function () {
      try { box.scrollIntoView({ behavior: calm() ? "auto" : "smooth", block: "start" }); } catch (e) { box.scrollIntoView(); }
      go.focus({ preventScroll: true });
    }, 120);
  }
  function recount() {
    var t = 0;
    ["short", "long"].forEach(function (k) { G.written[k].forEach(function (r) { if (r) t += r.got * PER_MARK[k]; }); });
    G.writtenPts = t;
    paintChips(false);
  }
  function sumRound(kind) {
    var got = 0, max = 0;
    D[kind].forEach(function (w, i) { var r = G.written[kind][i]; max += w.m; if (r) got += r.got; });
    return { got: got, max: max };
  }

  /* ------------------------------------------------------------ results */
  function results() {
    G.done = true;
    G.round = "done";
    stage.setAttribute("data-round", "done");
    label("Results", D.lesson);
    ui.dots.innerHTML = "";
    paintChips(false);
    var sh = sumRound("short"), lg = sumRound("long");
    var pct = 0.4 * (G.right / D.blitz.length) + 0.25 * (sh.max ? sh.got / sh.max : 0) + 0.35 * (lg.max ? lg.got / lg.max : 0);
    var stars = askCap(pct >= 0.8 ? 3 : pct >= 0.55 ? 2 : 1);
    var total = G.blitzPts + G.writtenPts + G.askPts;
    var newBest = saveResult(total, stars, pct);

    var medals = [];
    if (G.place === 1) medals.push(["crown", "#D97706", "Champion", "1st in the Quiz Blitz"]);
    else if (G.place <= 3) medals.push(["podium", "#64748B", "Podium", ordinal(G.place) + " in the Quiz Blitz"]);
    if (G.right === D.blitz.length) medals.push(["sweep", "#16A34A", "Clean sweep", "Every question right"]);
    if (G.bestStreak >= 5) medals.push(["fire", "#EA580C", "On fire", "A streak of " + G.bestStreak]);
    var quick = G.times.filter(function (t) { return t.ok && t.ms <= t.limit * 0.4; }).length;
    if (opts.timer && quick >= 8) medals.push(["bolt", "#7C3AED", "Quick thinker", plural(quick, "fast answer")]);
    if (sh.max && sh.got === sh.max) medals.push(["pen", "#0F766E", "Sharp writer", "Full marks in Quick Fire"]);
    if (D.long.some(function (w, i) { var r = G.written.long[i]; return r && r.got === w.m; })) medals.push(["bulb", "#4F46E5", "Deep thinker", "Full marks on a long answer"]);

    var s = screen("st-results");
    var cat = pixel(stars === 3 ? "proud" : stars === 2 ? "cheer" : "happy");
    var title = stars === 3 ? "Stretch champion" : stars === 2 ? "Strong stretch" : "Stretch started: play again to go further";
    s.appendChild(el("div", { class: "st-res-top" }, [cat, el("p", { class: "st-res-title", text: title })]));
    s.appendChild(el("h2", { tabindex: "-1", text: D.lesson }));
    s.appendChild(el("div", { class: "st-res-stars", role: "img", "aria-label": stars + " of 3 diamonds", html: bigGem(stars >= 1) + bigGem(stars >= 2) + bigGem(stars >= 3) }));
    var totalN = el("span", { text: "0", "data-snap-text": fmt(total) });
    s.appendChild(el("div", { class: "st-res-total" }, [totalN, el("small", { text: "points" })]));
    if (newBest) s.appendChild(el("span", { class: "st-res-best", text: "New level best!" }));

    var card = el("div", { class: "st-res-card" });
    var who = (opts.name || "").trim();
    card.appendChild(el("p", { class: "st-res-name", text: (who ? who + " \u00b7 " : "") + "Level " + G.lv + " \u00b7 " + D.where + " \u00b7 " +
      new Date().toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }) }));
    var icons = lobby.querySelectorAll(".st-round-ico");
    [[0, "Quiz Blitz", G.right + " of " + D.blitz.length + " right, " + ordinal(G.place || 5) + " place", fmt(G.blitzPts)],
     [1, "Quick Fire", sh.got + " of " + sh.max + " marks", fmt(sh.got * PER_MARK.short)],
     [2, "Big Think", lg.got + " of " + lg.max + " marks", fmt(lg.got * PER_MARK.long)]].forEach(function (r) {
      card.appendChild(el("div", { class: "st-res-row" }, [
        el("span", { class: "st-round-ico", "aria-hidden": "true", html: icons[r[0]] ? icons[r[0]].innerHTML : "" }),
        el("span", {}, [el("b", { text: r[1] }), el("span", { text: r[2] })]),
        el("strong", { text: r[3] })]));
    });
    askCard(card);
    s.appendChild(card);
    if (medals.length) {
      var row = el("div", { class: "st-medals" });
      medals.forEach(function (m, k) {
        row.appendChild(el("div", { class: "st-medal", style: "animation-delay:" + (1.2 + k * 0.18) + "s" },
          [el("span", { html: medalSvg(m[0], m[1]) }).firstChild, el("b", { text: m[2] }), el("span", { text: m[3] })]));
      });
      s.appendChild(row);
    }
    s.appendChild(resultButtons("quiz", stars));

    countUp(totalN, 0, total, 1600);
    if (stars >= 2) setTimeout(function () { confetti(ui.confetti, 4200); }, calm() ? 0 : 900);
    sfx("win");
    say("Finished. " + stars + " of 3 diamonds and " + fmt(total) + " points." + askSay() + (newBest ? " New level best." : ""));
    focusFirst(s.querySelector("h2"));
  }

  /* ------------------------------------------------- shared result screen */
  /* The task after this one, of the tasks this lesson has. */
  function nextTask(task) {
    var mine = TASKS.filter(has), i = mine.indexOf(task);
    return i > -1 && i < mine.length - 1 ? mine[i + 1] : null;
  }
  function resultButtons(task, stars) {
    var go = el("div", { class: "st-res-go", "data-snap-skip": true }), lv = G.lv, up = lv < LEVELS;
    // the next level leads once this one is passed
    var again = el("button", { class: up && stars >= 2 ? "st-ghost" : "st-go", type: "button", html: ico("i-repeat") + " Play again", onclick: function () { leave(false); begin(task, lv); } });
    var next = up ? el("button", { class: stars >= 2 ? "st-go st-next-lv" : "st-ghost st-next-lv", type: "button", html: ico("i-play") + " Level " + (lv + 1), onclick: function () { leave(false); begin(task, lv + 1); } }) : null;
    (stars >= 2 ? [next, again] : [again, next]).forEach(function (b) { if (b) go.appendChild(b); });
    var nt = nextTask(task);
    if (nt) go.appendChild(el("button", { class: "st-ghost", type: "button", html: "Next task: " + TASK_NAMES[nt] + " " + ico("i-arrow-right"), onclick: function () { leave(false); begin(nt); } }));
    else if (D.next) go.appendChild(el("a", { class: "st-ghost", href: D.next.u, html: "Next lesson: " + escHtml(D.next.t) + " " + ico("i-arrow-right") }));
    go.appendChild(el("a", { class: "st-ghost", href: D.back, html: ico("i-book") + " Back to the lesson" }));
    // a picture of the result for a class notebook (static/js/snap.js)
    go.appendChild(el("button", { class: "st-ghost snap-btn", type: "button", "data-snap": true, "data-snap-target": ".st-results",
      "data-snap-caption": TASK_NAMES[task] + ", level " + lv + ": " + D.lesson, html: ico("i-camera") + " Screenshot" }));
    go.appendChild(el("button", { class: "st-ghost", type: "button", html: ico("i-paper") + " Print my result", onclick: function () { printAs("result"); } }));
    go.appendChild(el("button", { class: "st-ghost", type: "button", html: ico("i-cross") + " Close", onclick: function () { leave(false); } }));
    return go;
  }
  /* A copy of a drawing whose ids, and the fills that point at them, are its
     own, so two copies on one page never share a gradient. */
  function freshIds(html) {
    var box = el("div", { html: html });
    pxSeq += 1;
    var map = {};
    Array.prototype.forEach.call(box.querySelectorAll("[id]"), function (n) { map[n.id] = n.id + "-r" + pxSeq; n.id = map[n.id]; });
    Array.prototype.forEach.call(box.querySelectorAll("[fill^='url(#']"), function (n) {
      var m = /^url\(#([^)]+)\)$/.exec(n.getAttribute("fill"));
      if (m && map[m[1]]) n.setAttribute("fill", "url(#" + map[m[1]] + ")");
    });
    return box.innerHTML;
  }

  function taskResults(o) {
    G.done = true;
    G.round = "done";
    stage.setAttribute("data-round", "done");
    label("Results", TASK_NAMES[G.task]);
    ui.dots.innerHTML = "";
    o.pts += G.askPts;
    var newBest = saveResult(o.pts, o.stars, o.pct);

    var s = screen("st-results");
    var cat = o.hero || pixel(o.mood);
    if (o.wear && !o.hero) wear(cat, o.wear);
    s.appendChild(el("div", { class: "st-res-top" }, [cat, el("p", { class: "st-res-title", text: o.title })]));
    s.appendChild(el("h2", { tabindex: "-1", text: D.lesson }));
    s.appendChild(el("div", { class: "st-res-stars", role: "img", "aria-label": o.stars + " of 3 diamonds", html: bigGem(o.stars >= 1) + bigGem(o.stars >= 2) + bigGem(o.stars >= 3) }));
    var totalN = el("span", { text: "0", "data-snap-text": fmt(o.pts) });
    s.appendChild(el("div", { class: "st-res-total" }, [totalN, el("small", { text: "points" })]));
    if (newBest) s.appendChild(el("span", { class: "st-res-best", text: "New level best!" }));

    var card = el("div", { class: "st-res-card" });
    var who = (opts.name || "").trim();
    card.appendChild(el("p", { class: "st-res-name", text: (who ? who + " · " : "") + TASK_NAMES[G.task] + ", level " + G.lv + " · " + D.where +
      " · " + new Date().toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }) }));
    o.rows.forEach(function (r) {
      card.appendChild(el("div", { class: "st-res-row" }, [
        el("span", { class: "st-round-ico", "aria-hidden": "true", html: r[0] }),
        el("span", {}, [el("b", { text: r[1] }), el("span", { text: r[2] })]),
        el("strong", { text: r[3] })]));
    });
    askCard(card);
    if (o.extra) card.appendChild(o.extra);
    s.appendChild(card);
    if (o.medals.length) {
      var row = el("div", { class: "st-medals" });
      o.medals.forEach(function (m, k) {
        row.appendChild(el("div", { class: "st-medal", style: "animation-delay:" + (1.2 + k * 0.18) + "s" },
          [el("span", { html: medalSvg(m[0], m[1]) }).firstChild, el("b", { text: m[2] }), el("span", { text: m[3] })]));
      });
      s.appendChild(row);
    }
    s.appendChild(resultButtons(G.task, o.stars));
    countUp(totalN, 0, o.pts, 1400);
    if (o.stars >= 2) setTimeout(function () { confetti(ui.confetti, 4200, true); }, calm() ? 0 : 900);
    sfx("win");
    say("Finished. " + o.summary + " " + o.stars + " of 3 diamonds and " + fmt(o.pts) + " points." + askSay() + (newBest ? " New level best." : ""));
    focusFirst(s.querySelector("h2"));
  }
  /* The short answers on a result: how many were right, and the rest to learn. */
  function askCard(card) {
    if (!G.asked) return;
    card.appendChild(el("div", { class: "st-res-row" }, [
      el("span", { class: "st-round-ico", "aria-hidden": "true", html: ico("i-pen") }),
      el("span", {}, [el("b", { text: "Short answers" }), el("span", { text: G.askRight + " of " + G.asked + " right" })]),
      el("strong", { text: "+" + fmt(G.askPts) })]));
    if (G.capped) card.appendChild(el("p", { class: "st-res-note", text: "Get half of the short answers right to win the third diamond." }));
    if (G.askMissed.length) card.appendChild(reviewList("Short answers to learn", G.askMissed.map(function (q) {
      return q.q + ' <span class="st-res-ans">' + (q.k === "t" ? escHtml(q.a[0]) : q.m) + "</span>";
    })));
  }
  function askSay() { return G.asked ? " " + G.askRight + " of " + plural(G.asked, "short answer") + " right." : ""; }
  function reviewList(head, items) {
    var box = el("div", { class: "st-res-review" }, [el("b", { text: head })]);
    var ul = el("ul", {});
    items.forEach(function (h) { ul.appendChild(el("li", { html: h })); });
    box.appendChild(ul);
    return box;
  }

  /* ======================================================= THIS OR THAT */
  var FISH = '<svg viewBox="0 0 30 18" aria-hidden="true" focusable="false"><path d="M2.5 9C7 2.6 15.5 2.4 21 7.2L27.5 2.5v13L21 10.8C15.5 15.6 7 15.4 2.5 9Z" fill="#FDBA74" stroke="#9A3412" stroke-width="1.6" stroke-linejoin="round"/>' +
    '<path d="M15 5.8c1.3 1.1 1.3 5.3 0 6.4" fill="none" stroke="#9A3412" stroke-width="1.3" stroke-linecap="round"/><circle cx="8" cy="8" r="1.5" fill="#1E293B"/></svg>';
  var HEART = '<svg viewBox="0 0 24 22" aria-hidden="true" focusable="false"><path d="M12 20.5S2 14.4 2 7.7A5.2 5.2 0 0 1 12 5.4a5.2 5.2 0 0 1 10 2.3c0 6.7-10 12.8-10 12.8Z" fill="#F472B6" stroke="#fff" stroke-width="1.6"/></svg>';
  var DROP = '<svg viewBox="0 0 16 22" aria-hidden="true" focusable="false"><path d="M8 1.5C10.5 7 14 10 14 14a6 6 0 0 1-12 0c0-4 3.5-7 6-12.5Z" fill="#7DD3FC" stroke="#fff" stroke-width="1.5"/></svg>';
  var CAT_INTROS = ["Here's one for you.", "Paws for thought...", "Ooh, I like this one.", "Whisker twister time!",
                    "Think carefully.", "Which one is it?", "Try this one.", "Ready? Here it comes."];
  var CAT_RIGHT = ["Purrfect!", "Pawsome!", "Meowvelous!", "Clawsome!", "Furtastic!", "You're the cat's whiskers!"];
  var CAT_WRONG = ["Oh, whiskers!", "Not that one.", "Hiss... so close.", "Not quite!"];
  var lastIntro = -1;
  function catIntro(i) {
    if (i === 0) return "First question!";
    if (i === D.picks.length - 1) return "Last one!";
    var k;
    do { k = Math.floor(Math.random() * CAT_INTROS.length); } while (k === lastIntro);
    lastIntro = k;
    return CAT_INTROS[k];
  }
  function catDots() { return D.picks.map(function (q, i) { return i < G.answers.length ? (G.answers[i] ? 1 : 0) : -1; }); }
  function catChips(bump) {
    ui.fishN.textContent = String(G.right);
    ui.fishChip.setAttribute("aria-label", plural(G.right, "fish treat"));
    if (bump) { ui.fishChip.classList.remove("is-bump"); void ui.fishChip.offsetWidth; ui.fishChip.classList.add("is-bump"); }
    ui.streak.hidden = G.streak < 2;
    ui.streakN.textContent = String(G.streak);
    ui.streak.classList.toggle("is-hot", G.streak >= 3);
    ui.streak.setAttribute("aria-label", "Answer streak " + G.streak);
  }
  /* What Pixel wears depends on the answer streak. */
  function catWear() { return G.streak >= 5 ? ["shades", "party"] : G.streak >= 3 ? ["shades"] : []; }

  function catSplash() {
    label("This or That", plural(D.picks.length, "question"));
    ui.dots.innerHTML = "";
    var s = screen("st-splash st-cat-splash");
    var px = pixel("wave");
    if (px) s.appendChild(el("div", { class: "st-cat-hero", "aria-hidden": "true" }, [px]));
    s.appendChild(el("span", { class: "st-splash-tag", text: "This or That" }));
    s.appendChild(el("h2", { tabindex: "-1", text: "Hello! I'm Pixel." }));
    var sub = "Pick the right answer of two for each of my " + plural(D.picks.length, "question") + " about " + D.lesson + ".";
    s.appendChild(el("p", { text: sub }));
    var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Let's go" });
    go.addEventListener("click", function () { catQ(0); });
    s.appendChild(go);
    sfx("board");
    say("This or That with Pixel the cat. " + sub);
    focusFirst(go);
  }

  /* The question arrives a word at a time while Pixel talks, and the answers
     appear once it has been asked. Returns how long that takes. */
  function sayWords(node) {
    if (calm()) return 0;
    var texts = [], walker = document.createTreeWalker(node, 4, null), count = 0, n = 0;
    while (walker.nextNode()) texts.push(walker.currentNode);
    texts.forEach(function (t) { count += (t.nodeValue.match(/\S+/g) || []).length; });
    var step = Math.min(70, 1100 / Math.max(1, count));
    texts.forEach(function (t) {
      var frag = document.createDocumentFragment();
      t.nodeValue.split(/(\s+)/).forEach(function (part) {
        if (!part) return;
        if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
        var w = document.createElement("span");
        w.className = "st-w";
        w.textContent = part;
        w.style.animationDelay = Math.round(n * step) + "ms";
        n += 1;
        frag.appendChild(w);
      });
      t.parentNode.replaceChild(frag, t);
    });
    return Math.round(n * step) + 250;
  }

  function catQ(i) {
    if (!G) return;
    G.qi = i;
    G.locked = true;
    var q = D.picks[i];
    label("This or That", "Question " + (i + 1) + " of " + D.picks.length);
    paintDots(catDots(), i);
    catChips(false);
    var s = screen("st-cat");
    var px = G.cat = pixel("talk");
    wear(px, catWear());
    var fx = el("span", { class: "st-cat-fx", "aria-hidden": "true",
                          html: '<i class="st-heart">' + HEART + '</i><i class="st-heart">' + HEART + '</i><i class="st-heart">' + HEART + '</i><i class="st-drop">' + DROP + "</i>" });
    ui.catBox = el("div", { class: "st-cat-pixel" }, [px, fx]);
    var bubble = el("div", { class: "st-bubble" });
    bubble.appendChild(el("p", { class: "st-bubble-intro", text: catIntro(i) }));
    var h = el("h2", { class: "st-bubble-q", tabindex: "-1", html: q.q });
    bubble.appendChild(h);
    if (q.c) bubble.appendChild(codeBox(q.c));
    s.appendChild(el("div", { class: "st-cat-scene" }, [ui.catBox, bubble]));
    var secs = opts.timer ? rule("secs") : 0;
    G.limit = secs ? limitFor(secs, stripTags(q.q + (q.c || "") + q.r + q.w), 90) : 0;
    if (secs) s.appendChild(fuseBar(G.limit, "to answer"));

    var duo = el("div", { class: "st-duo" });
    ui.tiles = [];
    (Math.random() < 0.5 ? [true, false] : [false, true]).forEach(function (right, k) {
      var html = right ? q.r : q.w;
      var b = el("button", { class: "st-duo-btn st-duo-" + (k ? "b" : "a"), type: "button", "aria-label": "Answer " + (k + 1) + ": " + stripTags(html) },
        [el("span", { class: "st-duo-k", "aria-hidden": "true", text: String(k + 1) }),
         el("span", { class: "st-duo-t", html: html }),
         el("span", { class: "st-mark", "aria-hidden": "true" })]);
      b._right = right;
      b.addEventListener("click", function () { catAnswer(b); });
      ui.tiles.push(b);
      duo.appendChild(b);
      if (!k) duo.appendChild(el("span", { class: "st-duo-or", "aria-hidden": "true", text: "or" }));
    });
    s.appendChild(duo);
    ui.fb = el("div", { class: "st-fbslot" });
    s.appendChild(ui.fb);

    var wait = sayWords(h), game = G;
    setTimeout(function () {
      if (G !== game || G.qi !== i) return;
      setMood(px, "think");
      duo.classList.add("is-ready");
      G.locked = false;
      if (G.limit) T = fuseClock(G.limit, function () { catAnswer(null); });
    }, wait);
    say("Question " + (i + 1) + " of " + D.picks.length + ".");
    focusFirst(h);
  }

  function flyFish(from) {
    var land = function () { if (G && G.task === "cat") catChips(true); };
    if (calm() || !ui.fishChip) { land(); return; }
    var a = from.getBoundingClientRect(), b = ui.fishChip.getBoundingClientRect();
    var x0 = a.left + a.width / 2 - 18, y0 = a.top + a.height / 2 - 11;
    var f = el("span", { class: "st-flyfish", "aria-hidden": "true", html: FISH, style: "left:" + Math.round(x0) + "px;top:" + Math.round(y0) + "px" });
    stage.appendChild(f);
    void f.offsetWidth;
    f.style.transform = "translate(" + Math.round(b.left + 6 - x0) + "px," + Math.round(b.top + 4 - y0) + "px) scale(.55) rotate(-25deg)";
    setTimeout(function () { if (f.parentNode) f.parentNode.removeChild(f); land(); }, 720);
  }

  function catAnswer(btn) {
    if (!G || G.locked) return;
    G.locked = true;
    var q = D.picks[G.qi], ok = !!btn && btn._right, hadWear = catWear().length > 0, ms = T ? T.elapsed() : 0;
    stopClock();
    ui.tiles.forEach(function (t) {
      t.disabled = true;
      if (t._right) markTile(t, true);
      else if (t === btn) markTile(t, false);
      else t.classList.add("is-dim");
    });
    G.answers.push(ok);
    var gain = 0;
    if (ok) {
      G.right += 1; G.streak += 1;
      G.bestStreak = Math.max(G.bestStreak, G.streak);
      gain = 100 + 25 * Math.min(G.streak - 1, 5) + (G.limit ? Math.round(50 * Math.max(0, 1 - ms / G.limit)) : 0);
      G.pts += gain;
    } else G.streak = 0;
    wear(G.cat, catWear());
    setMood(G.cat, ok ? (G.streak >= 3 ? "cheer" : "happy") : "oops");
    ui.catBox.classList.remove("is-love", "is-oops");
    void ui.catBox.offsetWidth;
    ui.catBox.classList.add(ok ? "is-love" : "is-oops");
    paintDots(catDots(), -1);
    if (ok) flyFish(btn); else catChips(false);
    sfx(ok ? "good" : "bad");

    var last = G.qi === D.picks.length - 1;
    var extra = ok && G.streak === 3 ? "Three in a row: shades on!" : ok && G.streak === 5 ? "Five in a row: party hat time!" :
      !ok && hadWear ? "The streak is over, so the shades come off." : "";
    var next = el("button", { class: "st-go", type: "button", html: onwardText(G.qi + 1, D.picks.length, last ? "See my result" : "Next question") + " " + ico("i-arrow-right") });
    next.addEventListener("click", function () { onward(G.qi + 1, D.picks.length, function () { if (last) catResults(); else catQ(G.qi + 1); }); });
    var fb = el("div", { class: "st-catfb " + (ok ? "is-ok" : "is-bad"), role: "status" }, [
      el("div", { class: "st-catfb-head" }, [
        el("span", { class: "st-catfb-badge", "aria-hidden": "true", html: ico(ok ? "i-check" : "i-cross") }),
        el("b", { text: ok ? pick(CAT_RIGHT) : btn ? pick(CAT_WRONG) : "Out of time!" }),
        ok ? el("span", { class: "st-catfb-pts", text: "+" + gain }) : null]),
      extra ? el("p", { class: "st-catfb-streak", html: FLAME + "<span>" + extra + "</span>" }) : null,
      el("p", { class: "st-catfb-x", html: (ok ? "" : '<span class="st-fb-ans"><b>Answer:</b> ' + q.r + "</span>") + q.x }),
      el("div", { class: "st-fb-go" }, [next])
    ]);
    ui.fb.appendChild(fb);
    setTimeout(function () {
      try { fb.scrollIntoView({ behavior: calm() ? "auto" : "smooth", block: "nearest" }); } catch (e) { fb.scrollIntoView(false); }
      next.focus({ preventScroll: true });
    }, calm() ? 0 : 350);
  }

  function catResults() {
    var n = D.picks.length, pct = G.right / n;
    var stars = askCap(G.right === n || (n > 10 && G.right === n - 1) ? 3 : pct >= 0.75 ? 2 : 1);
    var medals = [];
    if (G.right === n) medals.push(["crown", "#D97706", "Cat's whiskers", "Every answer right"]);
    if (G.bestStreak >= 5) medals.push(["fish", "#EA580C", "Cool cat", "A streak of " + G.bestStreak]);
    var missed = [];
    D.picks.forEach(function (q, i) { if (!G.answers[i]) missed.push(q.q + ' <span class="st-res-ans">' + q.r + "</span>"); });
    taskResults({
      stars: stars, pts: G.pts, pct: pct,
      title: stars === 3 ? (G.right === n ? "Top cat! Every answer right" : "Top cat! All but one right") : stars === 2 ? "Purrfectly good" : "A good start: play again to beat it",
      mood: stars === 3 ? "proud" : stars === 2 ? "cheer" : "happy", wear: stars === 3 ? ["crown"] : null,
      rows: [[freshIds(art("cat")), "Pixel's questions", G.right + " of " + n + " right", fmt(G.pts)],
             [FLAME, "Best streak", plural(G.bestStreak, "answer") + " in a row", ""]],
      medals: medals,
      extra: missed.length ? reviewList("Worth another look", missed) : null,
      summary: G.right + " of " + n + " right."
    });
  }

  /* ======================================================= MEMORY MATCH */
  var CARD_BACK = '<svg viewBox="0 0 80 56" aria-hidden="true" focusable="false"><rect x="5" y="5" width="70" height="46" rx="8" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-dasharray="4 3"/>' +
    '<circle cx="40" cy="28" r="13" fill="#fff"/><path d="M35.6 24.6a4.6 4.6 0 1 1 6.3 4.2c-1.4.6-1.9 1.4-1.9 2.9" fill="none" stroke="#1F5FD1" stroke-width="3" stroke-linecap="round"/><circle cx="40" cy="35.6" r="1.9" fill="#1F5FD1"/>' +
    '<path d="M13 18l4-7 4 7Z" fill="#FCA5A5"/><path d="M63 10.5l4 4-4 4-4-4Z" fill="#FDE68A"/><circle cx="17" cy="41" r="3.5" fill="#86EFAC"/><rect x="59.5" y="37.5" width="7" height="7" rx="1.5" fill="#C4B5FD"/></svg>';
  /* A card label inside a sentence: "Tag" reads as tag, but CSS stays CSS. */
  function pn(side) { var t = D.pn[side]; return /^[A-Z0-9]+$/.test(t) ? t : t.toLowerCase(); }
  function mmss(ms) { var t = Math.floor(ms / 1000); return Math.floor(t / 60) + ":" + ("0" + (t % 60)).slice(-2); }
  function watch() { return G.t0 ? (G.tEnd || G.hold || performance.now()) - G.t0 : 0; }
  function startWatch() {
    if (G.t0) return;
    G.t0 = performance.now();
    if (opts.timer) G.tick = setInterval(function () { if (G && ui.timeN) ui.timeN.textContent = mmss(watch()); }, 250);
  }
  function misses(n) { return n === 1 ? "1 miss" : n + " misses"; }
  function matchChips(bump) {
    ui.pairsN.textContent = G.found + " / " + D.pairs.length;
    ui.missN.textContent = String(G.misses);
    if (bump) { ui.pairsChip.classList.remove("is-bump"); void ui.pairsChip.offsetWidth; ui.pairsChip.classList.add("is-bump"); }
  }

  /* The clock on a whole board, on the levels that have one: it starts with
     the first move. */
  function startLimit(onEnd) {
    if (!rule("secs") || !opts.timer || G.limited) return;
    G.limited = true;
    T = fuseClock(rule("secs") * 1000, onEnd);
  }
  function limitBar(s, what) { if (rule("secs") && opts.timer) { var f = fuseBar(rule("secs") * 1000, what); f.style.setProperty("--p", "1"); ui.fuseSecs.textContent = rule("secs") + "s"; s.appendChild(f); } }

  function matchSplash() {
    label("Memory Match", plural(D.pairs.length, "pair"));
    ui.dots.innerHTML = "";
    var s = screen("st-splash");
    s.appendChild(el("span", { class: "st-splash-tag", text: "Memory Match" }));
    s.appendChild(el("div", { class: "st-splash-ico", "aria-hidden": "true", html: art("match") }));
    s.appendChild(el("h2", { tabindex: "-1", text: "Memory Match" }));
    var sub = "Flip two cards at a time to match each " + pn(0) + " card to its " + pn(1) + " card.";
    s.appendChild(el("p", { text: sub }));
    var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Deal the cards" });
    go.addEventListener("click", matchDeal);
    s.appendChild(go);
    sfx("board");
    say("Memory Match. " + sub);
    focusFirst(go);
  }

  function cardLabel(c) {
    var n = "Card " + (c.i + 1);
    if (c.done) return n + ": " + c.text + ", matched";
    return c.up ? n + ": " + c.text + ", " + pn(c.side) : n + ", face down";
  }
  function setUp(c, up) {
    c.up = up;
    c.el.classList.toggle("is-up", up);
    c.el.setAttribute("aria-label", cardLabel(c));
  }

  function matchDeal() {
    if (!G) return;
    G.found = 0; G.misses = 0; G.combo = 0; G.bestCombo = 0; G.pts = 0; G.open = []; G.peeks = rule("peeks"); G.t0 = 0; G.tEnd = 0;
    label("Memory Match", "Find the " + D.pairs.length + " pairs");
    matchChips(false);
    var s = screen("st-match");
    var deck = [];
    D.pairs.forEach(function (p, k) { deck.push({ k: k, side: 0, html: p.a }); deck.push({ k: k, side: 1, html: p.b }); });
    deck = shuffle(deck);
    var grid = el("div", { class: "st-cards", "data-n": D.pairs.length * 2, role: "group", "aria-label": "Cards" });
    deck.forEach(function (c, i) {
      c.i = i; c.up = false; c.done = false; c.text = stripTags(c.html);
      c.el = el("button", { class: "st-card st-card-" + (c.side ? "b" : "a"), type: "button", style: "--i:" + i, "aria-label": cardLabel(c) }, [
        el("span", { class: "st-card-in" }, [
          el("span", { class: "st-card-back", "aria-hidden": "true", html: CARD_BACK }),
          el("span", { class: "st-card-front", "aria-hidden": "true" }, [
            el("small", { class: "st-card-tag", text: D.pn[c.side] }), el("span", { class: "st-card-t", html: c.html })])]),
        el("span", { class: "st-card-badge", "aria-hidden": "true" })]);
      c.el.addEventListener("click", function () { flipCard(c); });
      grid.appendChild(c.el);
    });
    G.cards = deck;
    grid.addEventListener("keydown", function (e) { cardKeys(e, grid); });
    ui.peek = el("button", { class: "st-ghost st-peek", type: "button", html: ico("i-eye") + ' Peek <span class="st-peek-n">1 left</span>' });
    ui.peek.addEventListener("click", function () { peek(grid); });
    ui.peek.hidden = !G.peeks;
    s.appendChild(el("div", { class: "st-match-bar" }, [
      el("p", { class: "st-match-hint", text: "Match each " + pn(0) + " card to its " + pn(1) + " card." }), ui.peek]));
    limitBar(s, "to find every pair");
    ui.cards = grid;
    s.appendChild(grid);
    fitSoon();
    sfx("board");
    say("The cards are dealt: move with Tab or the arrow keys and press Enter to flip a card.");
    focusFirst(deck[0].el);
  }

  function cardKeys(e, grid) {
    if (["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Home", "End"].indexOf(e.key) < 0 || !G || !G.cards) return;
    var cards = G.cards.map(function (c) { return c.el; });
    var i = cards.indexOf(document.activeElement);
    if (i < 0) return;
    var cols = getComputedStyle(grid).gridTemplateColumns.split(" ").length || 4;
    var j = e.key === "ArrowLeft" ? i - 1 : e.key === "ArrowRight" ? i + 1 : e.key === "ArrowUp" ? i - cols :
      e.key === "ArrowDown" ? i + cols : e.key === "Home" ? 0 : cards.length - 1;
    if (j < 0 || j >= cards.length) return;
    e.preventDefault();
    cards[j].focus();
  }

  // A long word shrinks until it fits on its card whole, instead of breaking
  // in the middle. Code still too wide at 62% of the size breaks where it must.
  function brokenWord(t) {
    var walk = document.createTreeWalker(t, NodeFilter.SHOW_TEXT), r = document.createRange(), node, m, i;
    while ((node = walk.nextNode())) {
      var re = /\S+/g;
      while ((m = re.exec(node.data))) {
        r.setStart(node, m.index);
        r.setEnd(node, m.index + m[0].length);
        var rects = r.getClientRects(), top = null;
        for (i = 0; i < rects.length; i++) {
          if (rects[i].width < 0.5) continue;
          if (top === null) top = rects[i].top;
          else if (Math.abs(rects[i].top - top) > 2) return true;
        }
      }
    }
    return false;
  }
  function fitWords(root, sel, least) {
    Array.prototype.forEach.call(root.querySelectorAll(sel), function (t) {
      t.style.fontSize = "";
      var size = parseFloat(getComputedStyle(t).fontSize), min = size * least;
      for (var n = 0; n < 12 && size > min && brokenWord(t); n++) {
        size = Math.max(min, size * 0.93);
        t.style.fontSize = size + "px";
      }
    });
  }
  // Turbo Street's answers: a long word shrinks to fit its lane, and only a word still too long after that may
  // break, so no word ever spills out of its lane on a small phone.
  function fitLanes(root) {
    if (!root || !root.isConnected) return;
    Array.prototype.forEach.call(root.querySelectorAll(".st-race-opt"), function (b) {
      var t = b.querySelector(".st-race-txt");
      if (!t) return;
      t.style.fontSize = "";
      t.style.overflowWrap = "";
      var size = parseFloat(getComputedStyle(t).fontSize), min = size * 0.72;
      for (var n = 0; n < 12 && size > min && (b.scrollWidth > b.clientWidth + 1 || brokenWord(t)); n++) {
        size = Math.max(min, size * 0.93);
        t.style.fontSize = size + "px";
      }
      if (b.scrollWidth > b.clientWidth + 1) t.style.overflowWrap = "anywhere";
    });
  }
  // Memory Match cards, Link Up tiles and Bug Hunt statements, with how far each may shrink.
  var FIT = [[".st-card-t", 0.62], [".st-lt-t", 0.7], [".st-bug-t", 0.85], [".st-odd-t", 0.7], [".st-fcard-t", 0.62], [".st-fib-t", 0.8]];
  function fitScreen() {
    if (!ui.screen) return;
    FIT.forEach(function (f) { fitWords(ui.screen, f[0], f[1]); });
  }
  function fitSoon() {
    fitScreen();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitScreen);
  }
  var fitTimer = 0;
  window.addEventListener("resize", function () {
    clearTimeout(fitTimer);
    fitTimer = setTimeout(function () { fitScreen(); fitLanes(ui.raceOpts); }, 120);
  });

  function turnBack() {
    G.open.forEach(function (c) { c.el.classList.remove("is-miss"); setUp(c, false); });
    G.open = [];
  }
  function popText(c, text, cls) {
    var p = el("span", { class: "st-pop" + (cls ? " " + cls : ""), "aria-hidden": "true", text: text });
    c.el.appendChild(p);
    setTimeout(function () { if (p.parentNode) p.parentNode.removeChild(p); }, 1300);
  }

  function flipCard(c) {
    if (!G || G.done || G.over || c.done || c.up || G.peeking) return;
    if (G.busy) { clearTimeout(G.busy); G.busy = 0; turnBack(); }
    startWatch();
    startLimit(matchLate);
    setUp(c, true);
    sfx("pop");
    G.open.push(c);
    if (G.open.length < 2) { say(c.text + ", " + pn(c.side) + ". Now find its partner."); return; }
    var a = G.open[0];
    if (a.k === c.k) cardsMatch(a, c); else cardsMiss(a, c);
  }
  function cardsMatch(a, b) {
    G.open = [];
    G.found += 1; G.combo += 1;
    G.bestCombo = Math.max(G.bestCombo, G.combo);
    var gain = 100 + 50 * Math.min(G.combo - 1, 4);
    G.pts += gain;
    var colour = (G.found - 1) % 6;
    [a, b].forEach(function (c) {
      c.done = true;
      c.el.classList.add("is-matched", "st-pair-" + colour);
      c.el.setAttribute("aria-disabled", "true");
      c.el.querySelector(".st-card-badge").innerHTML = '<svg viewBox="0 0 24 24">' + SHAPES[colour] + "</svg>";
      c.el.setAttribute("aria-label", cardLabel(c));
    });
    popText(b, "+" + gain);
    if (G.combo >= 2) popText(a, "Combo x" + G.combo + "!", "is-combo");
    matchChips(true);
    sfx("good");
    var w = a.side === 0 ? a : b, m = a.side === 0 ? b : a;
    say("Match! " + w.text + ": " + m.text + "." + (G.combo >= 2 ? " A combo of " + G.combo + "." : "") + " " +
        G.found + " of " + D.pairs.length + " pairs found.");
    if (G.found === D.pairs.length) {
      matchStop();
      after(calm() ? 400 : 1200, function () { onward(1, 1, matchResults); });
    }
  }
  function matchStop() {
    G.over = true;
    stopClock();
    G.tEnd = performance.now();
    clearInterval(G.tick); G.tick = 0;
    if (ui.timeN) ui.timeN.textContent = mmss(watch());
  }
  /* The clock ran out: every card turns up, then the result. */
  function matchLate() {
    if (!G || G.done || G.over) return;
    if (G.busy) { clearTimeout(G.busy); G.busy = 0; }
    matchStop();
    G.open = [];
    G.cards.forEach(function (c) { if (!c.done) { c.el.classList.remove("is-miss"); setUp(c, true); } });
    sfx("bad");
    say("Out of time, with " + G.found + " of " + D.pairs.length + " pairs found.");
    after(calm() ? 1200 : 2200, function () { onward(1, 1, matchResults); });
  }
  /* On the hardest levels two cards still face down swap places after a miss. */
  function swapCards() {
    var free = shuffle(G.cards.filter(function (c) { return !c.done && !c.up; })).slice(0, 2);
    if (free.length < 2) return;
    var a = free[0], b = free[1], at = document.activeElement, was = [a, b].map(function (c) { return c.el.getBoundingClientRect(); });
    var mark = document.createComment("");
    a.el.parentNode.replaceChild(mark, a.el);
    b.el.parentNode.replaceChild(a.el, b.el);
    mark.parentNode.replaceChild(b.el, mark);
    var i = a.i; a.i = b.i; b.i = i;
    G.cards.sort(function (x, y) { return x.i - y.i; });
    [a, b].forEach(function (c, k) {
      c.el.setAttribute("aria-label", cardLabel(c));
      if (at === c.el) c.el.focus({ preventScroll: true });
      if (calm() || !c.el.animate) return;
      var now = c.el.getBoundingClientRect();
      c.el.animate([{ transform: "translate(" + (was[k].left - now.left) + "px," + (was[k].top - now.top) + "px)", zIndex: 3 }, { transform: "none", zIndex: 3 }],
        { duration: 620, easing: "cubic-bezier(.4, 0, .2, 1)" });
    });
    sfx("whoosh");
    say("Cards " + (Math.min(a.i, b.i) + 1) + " and " + (Math.max(a.i, b.i) + 1) + " have swapped places.");
  }
  function cardsMiss(a, b) {
    G.misses += 1; G.combo = 0;
    a.el.classList.add("is-miss");
    b.el.classList.add("is-miss");
    matchChips(false);
    sfx("bad");
    say("Not a pair: " + a.text + " and " + b.text + ". They turn back over.");
    var game = G;
    G.busy = setTimeout(function () {
      if (G !== game || G.done || G.over) return;
      G.busy = 0;
      turnBack();
      if (rule("swap") && G.misses % rule("swap") === 0) swapCards();
    }, 1400);
  }
  function peek(grid) {
    if (!G || G.done || G.peeks < 1 || G.peeking) return;
    if (G.busy) { clearTimeout(G.busy); G.busy = 0; turnBack(); }
    startWatch();
    G.peeks -= 1;
    G.peeking = true;
    ui.peek.setAttribute("aria-disabled", "true");
    ui.peek.querySelector(".st-peek-n").textContent = "used";
    grid.classList.add("is-peek");
    sfx("pop");
    say("Peek! Every card is face up for two seconds.");
    var game = G;
    setTimeout(function () { grid.classList.remove("is-peek"); if (G === game) G.peeking = false; }, 2000);
  }

  function matchResults() {
    if (!G || G.done) return;
    var secs = Math.floor(watch() / 1000), n = D.pairs.length, all = G.found === n;
    var bonus = opts.timer && all ? Math.max(0, 100 * n - 5 * secs) : 0;
    var matchPts = G.pts;
    G.pts += bonus;
    // six pairs allow four misses for three diamonds, and eight pairs six
    var spare = Math.round(n * 0.7), stars = askCap(!all ? 1 : G.misses <= spare ? 3 : G.misses <= 2 * spare ? 2 : 1);
    var medals = [];
    if (all && G.misses === 0) medals.push(["sweep", "#16A34A", "Photographic memory", "No misses at all"]);
    if (G.bestCombo >= 3) medals.push(["fire", "#EA580C", "Combo master", plural(G.bestCombo, "pair") + " in a row"]);
    if (opts.timer && all && secs <= 10 * n) medals.push(["bolt", "#7C3AED", "Speed run", "Done in " + mmss(secs * 1000)]);
    if (rule("peeks") && G.peeks === 1 && stars === 3) medals.push(["cards", "#0F766E", "No peeking", "Three diamonds without a peek"]);
    var rows = [[art("match"), "Pairs found", (all ? n : G.found + " of " + n) + " pairs, " + misses(G.misses), fmt(matchPts)]];
    if (opts.timer) rows.push([ico("i-timer"), "Time", mmss(secs * 1000) + (bonus ? ", with a time bonus" : ""), "+" + fmt(bonus)]);
    rows.push([FLAME, "Best combo", plural(G.bestCombo, "pair") + " in a row", ""]);
    taskResults({
      stars: stars, pts: G.pts, pct: G.found / n * Math.max(0, 1 - G.misses / (2 * n)),
      title: stars === 3 ? "Memory master" : stars === 2 ? "Sharp memory" : all ? "Every pair found: play again for fewer misses" : "Out of time: play again to find every pair",
      mood: stars === 3 ? "proud" : stars === 2 ? "cheer" : "happy", wear: stars === 3 ? ["crown"] : null,
      rows: rows, medals: medals,
      extra: reviewList("The pairs", D.pairs.map(function (p) { return '<span class="st-res-a">' + p.a + "</span> " + p.b; })),
      summary: (all ? "Every pair" : G.found + " of " + n + " pairs") + " found, with " + misses(G.misses) + "."
    });
  }

  /* ============================================================= SORT IT */
  /* One card at a time: drag it into a box, tap a box, or press the box's
     number. A wrong box shows where the card belongs and why before the next
     card is dealt. */
  var BIN_SHAPES = [0, 2, 3, 1];
  var GRIP = '<svg viewBox="0 0 24 10" aria-hidden="true" focusable="false"><circle cx="6" cy="3" r="1.6"/><circle cx="12" cy="3" r="1.6"/><circle cx="18" cy="3" r="1.6"/><circle cx="6" cy="8" r="1.6"/><circle cx="12" cy="8" r="1.6"/><circle cx="18" cy="8" r="1.6"/></svg>';
  function binName(k) { return stripTags(D.sort.b[k]); }
  function binsSpoken() { return binOrder().map(function (k, i) { return (i + 1) + ", " + binName(k); }).join("; "); }
  /* Which box stands where, from left to right: they move on the hardest levels. */
  function binOrder() { return G.order || D.sort.b.map(function (b, k) { return k; }); }
  function binPlace(k) { return binOrder().indexOf(k) + 1; }
  function sortChips(bump) {
    ui.sortN.textContent = G.deck.filter(function (c) { return c.ok !== undefined; }).length + " / " + G.deck.length;
    ui.missN.textContent = String(G.misses);
    if (bump) { ui.sortChip.classList.remove("is-bump"); void ui.sortChip.offsetWidth; ui.sortChip.classList.add("is-bump"); }
    paintDots(G.deck.map(function (c) { return c.ok === true ? 1 : c.ok === false ? 0 : -1; }), G.si);
  }
  function binLabel(k) {
    var n = G.inBin[k];
    return binName(k) + ", box " + binPlace(k) + (n ? ", " + plural(n, "card") + " so far" : "");
  }

  function sortSplash() {
    var n = D.sort.i.length;
    label("Sort It", plural(n, "card"));
    ui.dots.innerHTML = "";
    var s = screen("st-splash");
    s.appendChild(el("span", { class: "st-splash-tag", text: "Sort It" }));
    s.appendChild(el("div", { class: "st-splash-ico", "aria-hidden": "true", html: art("sort") }));
    s.appendChild(el("h2", { tabindex: "-1", text: "Sort It" }));
    s.appendChild(el("p", { class: "st-sort-prompt", html: D.sort.p }));
    var how = "Drag each of the " + n + " cards into the right box, or tap a box or press its number.";
    s.appendChild(el("p", { text: how }));
    var row = el("div", { class: "st-sort-preview", "aria-hidden": "true" });
    D.sort.b.forEach(function (b, k) {
      row.appendChild(el("span", { class: "st-bin-chip st-bin-" + k, html: '<span class="st-bin-key">' + (k + 1) + "</span>" + b }));
    });
    s.appendChild(row);
    var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Deal the cards" });
    go.addEventListener("click", sortDeal);
    s.appendChild(go);
    sfx("board");
    say("Sort It. " + stripTags(D.sort.p) + " " + how + " The boxes are " + binsSpoken() + ".");
    focusFirst(go);
  }

  function sortDeal() {
    if (!G) return;
    G.deck = shuffle(D.sort.i.map(function (c, k) { return { k: k, t: c.t, b: c.b, x: c.x, text: stripTags(c.t) }; }));
    G.si = 0; G.right = 0; G.misses = 0; G.combo = 0; G.bestCombo = 0; G.pts = 0; G.t0 = 0; G.tEnd = 0;
    G.locked = false; G.drag = null; G.lastBin = 0; G.order = D.sort.b.map(function (b, k) { return k; });
    G.inBin = D.sort.b.map(function () { return 0; });
    var s = screen("st-sort");
    ui.sortLeft = el("span", { class: "st-sort-left" });
    s.appendChild(el("div", { class: "st-sort-head" }, [el("p", { class: "st-sort-q", html: D.sort.p }), ui.sortLeft]));
    limitBar(s, "to sort each card");
    ui.pile = el("div", { class: "st-sort-pile", "aria-hidden": "true" });
    ui.slot = el("div", { class: "st-sort-slot" });
    s.appendChild(el("div", { class: "st-sort-deck" }, [ui.pile, ui.slot]));
    ui.hint = el("p", { class: "st-sort-hint", text: "Drag the card into a box, tap a box, or press 1 to " + D.sort.b.length + "." + (rule("swap") ? " The boxes move as you play." : "") });
    s.appendChild(ui.hint);
    ui.bins = D.sort.b.map(function (b, k) {
      var bin = el("button", { class: "st-bin st-bin-" + k, type: "button", "data-bin": k }, [
        el("span", { class: "st-bin-top", "aria-hidden": "true" }, [
          el("span", { class: "st-bin-key", text: String(k + 1) }),
          el("span", { class: "st-bin-shape", html: '<svg viewBox="0 0 24 24">' + SHAPES[BIN_SHAPES[k]] + "</svg>" }),
          el("span", { class: "st-bin-n", text: "0" })]),
        el("span", { class: "st-bin-label", html: b }),
        el("span", { class: "st-bin-tray", "aria-hidden": "true" })]);
      bin.addEventListener("click", function () { G.lastBin = k; sortDrop(k); });
      return bin;
    });
    ui.binRow = el("div", { class: "st-bins", role: "group", "aria-label": "Boxes", "data-n": D.sort.b.length }, ui.bins);
    s.appendChild(ui.binRow);
    ui.bins.forEach(function (b, k) { b.setAttribute("aria-label", binLabel(k)); });
    ui.tiles = ui.bins;
    sfx("board");
    sortCard();
    focusFirst(ui.bins[0]);
  }

  function paintPile() {
    var left = G.deck.length - G.si - 1;
    ui.pile.innerHTML = "";
    for (var i = Math.min(3, left); i > 0; i--) ui.pile.appendChild(el("i", { style: "--n:" + i }));
    ui.sortLeft.textContent = left > 0 ? plural(left, "card") + " to come" : "Last card";
  }

  function sortCard() {
    var c = G.deck[G.si];
    label("Sort It", "Card " + (G.si + 1) + " of " + G.deck.length);
    paintPile();
    var card = el("div", { class: "st-sort-card" }, [
      el("span", { class: "st-sort-grip", html: GRIP }),
      el("p", { class: "st-sort-t", html: c.t })]);
    card.addEventListener("pointerdown", dragStart);
    card.addEventListener("pointermove", dragMove);
    card.addEventListener("pointerup", dragEnd);
    card.addEventListener("pointercancel", dragEnd);
    ui.slot.innerHTML = "";
    ui.slot.appendChild(card);
    ui.card = card;
    G.locked = false;
    sortChips(false);
    if (rule("secs") && opts.timer) T = fuseClock(limitFor(rule("secs") + (G.si ? 0 : 3), c.text, 60), sortLate);
    say("Card " + (G.si + 1) + " of " + G.deck.length + ": " + c.text + ". Which box? " + binsSpoken() + ".");
  }

  /* ----- dragging */
  function binAt(x, y) {
    for (var k = 0; k < ui.bins.length; k++) {
      var r = ui.bins[k].getBoundingClientRect();
      if (x >= r.left - 6 && x <= r.right + 6 && y >= r.top - 6 && y <= r.bottom + 6) return k;
    }
    return -1;
  }
  function overBin(k) {
    var d = G.drag;
    if (k === d.over) return;
    if (d.over >= 0) ui.bins[d.over].classList.remove("is-over");
    if (k >= 0) { ui.bins[k].classList.add("is-over"); sfx("tick"); }
    d.over = k;
  }
  function dragStart(e) {
    if (!G || G.done || G.locked || G.drag || (e.button !== undefined && e.button > 0)) return;
    if (e.target.closest && e.target.closest("button")) return;
    e.preventDefault();
    startWatch();
    try { ui.card.setPointerCapture(e.pointerId); } catch (err) { /* capture is a nicety */ }
    G.drag = { id: e.pointerId, x0: e.clientX, y0: e.clientY, moved: false, over: -1 };
    ui.card.classList.add("is-drag");
  }
  function dragMove(e) {
    var d = G && G.drag;
    if (!d || e.pointerId !== d.id) return;
    var dx = e.clientX - d.x0, dy = e.clientY - d.y0;
    if (!d.moved && Math.abs(dx) + Math.abs(dy) < 6) return;
    d.moved = true;
    ui.card._at = { x: dx, y: dy };
    ui.card.style.translate = dx + "px " + dy + "px";
    ui.card.style.rotate = Math.max(-9, Math.min(9, dx / 22)) + "deg";
    overBin(binAt(e.clientX, e.clientY));
  }
  function dragEnd(e) {
    var d = G && G.drag;
    if (!d || e.pointerId !== d.id) return;
    var k = e.type === "pointerup" ? binAt(e.clientX, e.clientY) : -1;
    overBin(-1);
    G.drag = null;
    ui.card.classList.remove("is-drag");
    if (!d.moved) { sortNudge(); return; }
    if (k >= 0) { G.lastBin = k; sortDrop(k); } else springBack(ui.card);
  }
  function springBack(card) {
    card._at = { x: 0, y: 0 };
    card.style.translate = "";
    card.style.rotate = "";
  }
  function sortNudge() {
    ui.card.classList.remove("is-nudge"); void ui.card.offsetWidth; ui.card.classList.add("is-nudge");
    ui.hint.classList.remove("is-flash"); void ui.hint.offsetWidth; ui.hint.classList.add("is-flash");
    say(ui.hint.textContent);
  }
  /* The card flies into a box: from wherever it is, dragged or not, to the
     middle of the box, shrinking as it goes. */
  function flyTo(card, k, done) {
    var game = G;
    var finish = function () { if (G === game && !G.done) done(); };
    if (calm()) { finish(); return; }
    var a = card.getBoundingClientRect(), b = ui.bins[k].getBoundingClientRect(), at = card._at || { x: 0, y: 0 };
    var dx = at.x + (b.left + b.width / 2) - (a.left + a.width / 2), dy = at.y + (b.top + b.height / 2) - (a.top + a.height / 2);
    card.classList.add("is-flying");
    void card.offsetWidth;
    card.style.translate = dx + "px " + dy + "px";
    card.style.rotate = (dx > 0 ? 8 : -8) + "deg";
    card.style.scale = "0.18";
    card.style.opacity = "0";
    setTimeout(finish, 430);
  }
  function landIn(k, ok) {
    var bin = ui.bins[k];
    G.inBin[k] += 1;
    bin.querySelector(".st-bin-n").textContent = String(G.inBin[k]);
    bin.querySelector(".st-bin-tray").appendChild(el("i", { class: ok ? "" : "is-miss" }));
    bin.setAttribute("aria-label", binLabel(k));
    bin.classList.remove("is-hit"); void bin.offsetWidth; bin.classList.add("is-hit");
  }
  function popIn(node, text, cls) {
    if (!cls) Array.prototype.forEach.call(ui.binRow.querySelectorAll(".st-pop"), function (o) { o.remove(); });
    var p = el("span", { class: "st-pop" + (cls ? " " + cls : ""), "aria-hidden": "true", text: text });
    node.appendChild(p);
    setTimeout(function () { if (p.parentNode) p.parentNode.removeChild(p); }, 1300);
  }

  /* ----- sorting */
  /* Out of time on a card: it counts as a miss. */
  function sortLate() {
    if (!G || G.done || G.locked || !ui.card) return;
    if (G.drag) { overBin(-1); G.drag = null; ui.card.classList.remove("is-drag"); }
    startWatch();
    G.locked = true;
    sortWrong(G.deck[G.si], -1);
  }
  /* The boxes change places, and their numbers with them. */
  function moveBins() {
    var was = ui.bins.map(function (b) { return b.getBoundingClientRect(); }), old = G.order.join(), at = document.activeElement;
    do { G.order = shuffle(G.order); } while (G.order.join() === old);
    G.order.forEach(function (k, i) {
      ui.binRow.appendChild(ui.bins[k]);
      ui.bins[k].querySelector(".st-bin-key").textContent = String(i + 1);
    });
    ui.tiles = G.order.map(function (k) { return ui.bins[k]; });
    ui.bins.forEach(function (b, k) {
      b.setAttribute("aria-label", binLabel(k));
      if (calm() || !b.animate) return;
      var now = b.getBoundingClientRect();
      b.animate([{ transform: "translate(" + (was[k].left - now.left) + "px," + (was[k].top - now.top) + "px)" }, { transform: "none" }], { duration: 520, easing: "cubic-bezier(.4, 0, .2, 1)" });
    });
    if (at && ui.bins.indexOf(at) > -1) at.focus({ preventScroll: true });
    sfx("whoosh");
  }
  function sortDrop(k) {
    if (!G || G.done || G.locked || !ui.card || G.drag) return;
    startWatch();
    stopClock();
    G.locked = true;
    var c = G.deck[G.si];
    if (c.b === k) sortRight(c, k); else sortWrong(c, k);
  }
  function sortRight(c, k) {
    c.ok = true;
    G.right += 1; G.combo += 1;
    G.bestCombo = Math.max(G.bestCombo, G.combo);
    var gain = 100 + 50 * Math.min(G.combo - 1, 4);
    G.pts += gain;
    sortChips(true);
    sfx("good");
    say("Right: " + binName(k) + "." + (G.combo >= 3 ? " A combo of " + G.combo + "." : ""));
    flyTo(ui.card, k, function () {
      landIn(k, true);
      popIn(ui.bins[k], "+" + gain);
      if (G.combo >= 3) popIn(ui.bins[k], "Combo x" + G.combo + "!", "is-combo");
      sortNext();
    });
  }
  function sortWrong(c, k) {
    c.ok = false;
    G.misses += 1; G.combo = 0;
    var card = ui.card, last = G.si === G.deck.length - 1;
    springBack(card);
    card.classList.add("is-wrong");
    if (k >= 0) ui.bins[k].classList.add("is-no");
    ui.bins[c.b].classList.add("is-answer");
    var next = el("button", { class: "st-go st-sort-next", type: "button", html: onwardText(G.si + 1, G.deck.length, last ? "See my results" : "Next card") + " " + ico("i-arrow-right") });
    card.appendChild(el("div", { class: "st-sort-fb" }, [
      el("p", { class: "st-sort-fb-h", html: '<span class="st-nw">' + ico("i-cross") + (k < 0 ? " Out of time." : " Not " + D.sort.b[k] + ".") + "</span> It goes in <b>" + D.sort.b[c.b] + "</b>." }),
      el("p", { class: "st-sort-fb-x", html: c.x }), next]));
    next.addEventListener("click", function () {
      if (!G || G.done || next.disabled) return;
      next.disabled = true;
      if (k >= 0) ui.bins[k].classList.remove("is-no");
      ui.bins[c.b].classList.remove("is-answer");
      card.classList.remove("is-wrong");
      flyTo(card, c.b, function () { landIn(c.b, false); sortNext(); });
    });
    sortChips(false);
    sfx("bad");
    say((k < 0 ? "Out of time." : "Not quite.") + " It goes in " + binName(c.b) + ". " + stripTags(c.x));
    focusFirst(next);
  }
  function sortNext() {
    G.si += 1;
    if (G.si >= G.deck.length) {
      G.tEnd = performance.now();
      clearInterval(G.tick); G.tick = 0;
      if (ui.timeN) ui.timeN.textContent = mmss(watch());
      ui.slot.innerHTML = "";
      ui.pile.innerHTML = "";
      ui.sortLeft.textContent = "All sorted";
      sortChips(false);
      after(calm() ? 300 : 800, function () { onward(G.deck.length, G.deck.length, sortResults); });
      return;
    }
    ui.slot.innerHTML = "";
    ui.card = null;
    onward(G.si, G.deck.length, sortDealt);
  }
  function sortDealt() {
    if (rule("swap") && G.si % rule("swap") === 0) moveBins();
    sortCard();
    if (!stage.contains(document.activeElement) || document.activeElement === document.body) focusFirst(ui.bins[G.lastBin] || ui.bins[0]);
  }

  function sortResults() {
    if (!G || G.done) return;
    var n = G.deck.length, secs = Math.floor(watch() / 1000);
    var bonus = opts.timer ? Math.max(0, 500 - 5 * secs) : 0;
    var sortPts = G.pts;
    G.pts += bonus;
    var pct = G.right / n;
    var stars = askCap(G.right === n ? 3 : pct >= 0.75 ? 2 : 1);
    var medals = [];
    if (G.right === n) medals.push(["box", "#16A34A", "Perfect sort", "Every card in the right box"]);
    if (G.bestCombo >= 6) medals.push(["fire", "#EA580C", "Combo king", plural(G.bestCombo, "card") + " in a row"]);
    if (opts.timer && secs <= 50 && pct >= 0.75) medals.push(["bolt", "#7C3AED", "Speed sorter", "Done in " + mmss(secs * 1000)]);
    var rows = [[art("sort"), "Cards sorted", G.right + " of " + n + " right first time", fmt(sortPts)]];
    if (opts.timer) rows.push([ico("i-timer"), "Time", mmss(secs * 1000) + (bonus ? ", with a time bonus" : ""), "+" + fmt(bonus)]);
    rows.push([FLAME, "Best combo", plural(G.bestCombo, "card") + " in a row", ""]);
    var extra = el("div", { class: "st-res-extra" });
    var missed = G.deck.filter(function (c) { return !c.ok; });
    if (missed.length) {
      extra.appendChild(reviewList("Look again at these", missed.map(function (c) {
        return c.t + ' <span class="st-res-ans">' + D.sort.b[c.b] + ": " + c.x + "</span>";
      })));
    }
    extra.appendChild(reviewList("The boxes", D.sort.b.map(function (b, k) {
      return '<span class="st-res-a">' + b + "</span> " + D.sort.i.filter(function (c) { return c.b === k; }).map(function (c) { return c.t; }).join("; ");
    })));
    taskResults({
      stars: stars, pts: G.pts, pct: pct,
      title: stars === 3 ? "Sorting champion" : stars === 2 ? "Sharp sorting" : "All sorted: play again to get more right first time",
      mood: stars === 3 ? "proud" : stars === 2 ? "cheer" : "happy", wear: stars === 3 ? ["crown"] : null,
      rows: rows, medals: medals, extra: extra,
      summary: G.right + " of " + n + " cards right first time."
    });
  }

  /* ------------------------------------------- shared by the three games */
  /* Later, unless the game has been left or replaced in the meantime. */
  function after(ms, fn) {
    var game = G;
    return setTimeout(function () { if (G === game && !stage.hidden) fn(); }, ms);
  }
  /* The panel under a round once it is over: what happened, why, and the way on. */
  function roundPanel(ok, head, gain, extra, html, nextText, onNext) {
    var next = el("button", { class: "st-go", type: "button", html: nextText + " " + ico("i-arrow-right") });
    next.addEventListener("click", function () { if (!next.disabled) { next.disabled = true; onNext(); } });
    var fb = el("div", { class: "st-catfb is-plain " + (ok ? "is-ok" : "is-bad"), role: "status" }, [
      el("div", { class: "st-catfb-head" }, [
        el("span", { class: "st-catfb-badge", "aria-hidden": "true", html: ico(ok ? "i-check" : "i-cross") }),
        el("b", { text: head }),
        gain ? el("span", { class: "st-catfb-pts", text: "+" + gain }) : null]),
      extra ? el("p", { class: "st-catfb-streak", html: FLAME + "<span>" + extra + "</span>" }) : null,
      el("p", { class: "st-catfb-x", html: html }),
      el("div", { class: "st-fb-go" }, [next])
    ]);
    ui.fb.appendChild(fb);
    setTimeout(function () {
      try { fb.scrollIntoView({ behavior: calm() ? "auto" : "smooth", block: "nearest" }); } catch (e) { fb.scrollIntoView(false); }
      next.focus({ preventScroll: true });
    }, calm() ? 0 : 350);
    return fb;
  }
  function bump(chip) { chip.classList.remove("is-bump"); void chip.offsetWidth; chip.classList.add("is-bump"); }
  function gridKeys(e, grid, sel) {
    if (["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Home", "End"].indexOf(e.key) < 0) return;
    var cells = Array.prototype.slice.call(grid.querySelectorAll(sel));
    var i = cells.indexOf(document.activeElement);
    if (i < 0) return;
    var cols = getComputedStyle(grid).gridTemplateColumns.split(" ").length || 1;
    var j = e.key === "ArrowLeft" ? i - 1 : e.key === "ArrowRight" ? i + 1 : e.key === "ArrowUp" ? i - cols :
      e.key === "ArrowDown" ? i + cols : e.key === "Home" ? 0 : cells.length - 1;
    if (j < 0 || j >= cells.length) return;
    e.preventDefault();
    cells[j].focus();
  }

  /* ============================================================ CODE WORD */
  /* A clue, a row of empty tiles and three to five guesses. After each guess every
     letter is marked: right place, in the word but somewhere else, or not in
     the word. Each mark is a shape as well as a colour. */
  var KEY_ROWS = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"];
  var MARK_CLS = ["is-no", "is-near", "is-yes"];
  var MARK_SAY = ["not in the word", "in the word but in the wrong place", "in the right place"];
  var MARK_ART = ["",
    '<svg viewBox="0 0 12 12"><circle cx="6" cy="6" r="3.7" fill="none" stroke="currentColor" stroke-width="2.3"/></svg>',
    '<svg viewBox="0 0 12 12"><path d="M1.8 6.5l2.7 2.7L10.2 3.3" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'];
  var BACKSPACE = '<svg viewBox="0 0 30 20" aria-hidden="true" focusable="false"><path d="M10 2h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H10L2 10Z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>' +
    '<path d="M14 6.5l7 7M21 6.5l-7 7" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';

  /* One guess marked against the word, a mark for each letter: 2 in the right
     place, 1 in the word but somewhere else, 0 not in the word. A letter is
     only marked as many times as the word has it. word_marks in
     mskbuild/stretchcheck.py is the same marking in Python. */
  function wordMarks(guess, answer) {
    guess = String(guess).toUpperCase();
    answer = String(answer).toUpperCase();
    var marks = [], spare = {}, i, ch;
    for (i = 0; i < guess.length; i++) marks.push(0);
    for (i = 0; i < answer.length; i++) {
      ch = answer.charAt(i);
      if (i < guess.length && guess.charAt(i) === ch) marks[i] = 2;
      else spare[ch] = (spare[ch] || 0) + 1;
    }
    for (i = 0; i < guess.length; i++) {
      ch = guess.charAt(i);
      if (marks[i] === 0 && spare[ch] > 0) { marks[i] = 1; spare[ch] -= 1; }
    }
    return marks;
  }
  function guesses(n) { return n === 1 ? "1 guess" : n + " guesses"; }
  /* A padlock: shut, open or lost. `dark` draws its shackle for a pale background. */
  function lockArt(state, dark) {
    var open = state === "open", lost = state === "lost";
    return '<svg viewBox="0 0 40 46" aria-hidden="true" focusable="false">' +
      '<path d="' + (open ? "M12.5 21v-8a7.5 7.5 0 0 1 15 0v1.5" : "M12.5 22v-7.5a7.5 7.5 0 0 1 15 0V22") + '" fill="none" stroke="' + (dark ? "#64748B" : "#E2E8F0") + '" stroke-width="4.6" stroke-linecap="round"/>' +
      '<rect x="5.5" y="20.5" width="29" height="23" rx="6" fill="' + (open ? "#4ADE80" : lost ? "#FCA5A5" : "#FBBF24") + '" stroke="#1E293B" stroke-width="2.4"/>' +
      (open ? '<path d="M13.5 32l4.4 4.4 8.6-9.2" fill="none" stroke="#14532D" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>' :
       lost ? '<path d="M15 27l10 10M25 27 15 37" stroke="#7F1D1D" stroke-width="3.2" stroke-linecap="round"/>' :
       '<circle cx="20" cy="29.5" r="3.2" fill="#1E293B"/><path d="M20 31v6" stroke="#1E293B" stroke-width="3.2" stroke-linecap="round"/>') + "</svg>";
  }
  function wordTile(letter, mark) {
    return el("span", { class: "st-wt" + (mark === undefined ? "" : " is-filled " + MARK_CLS[mark]) }, [
      el("b", { text: letter || "" }),
      el("i", { "aria-hidden": "true", html: mark === undefined ? "" : MARK_ART[mark] })]);
  }
  function wordDots() { return D.words.map(function (w, i) { return i < G.answers.length ? (G.answers[i] ? 1 : 0) : -1; }); }
  function wordChips(up) {
    ui.wordN.textContent = G.right + " / " + D.words.length;
    ui.wordChip.setAttribute("aria-label", G.right + " of " + D.words.length + " code words found");
    ui.ptsN.textContent = fmt(G.pts + G.askPts);
    if (up) bump(ui.ptsChip);
  }
  function locksLabel() {
    var open = G.answers.filter(Boolean).length;
    return "Locks: " + open + " of " + D.words.length + " open";
  }

  function wordSplash() {
    var n = D.words.length;
    G.tries = []; G.firsts = 0;
    label("Code Word", plural(n, "word"));
    ui.dots.innerHTML = "";
    var s = screen("st-splash st-word-splash");
    s.appendChild(el("span", { class: "st-splash-tag", text: "Code Word" }));
    s.appendChild(el("div", { class: "st-splash-ico", "aria-hidden": "true", html: art("word") }));
    s.appendChild(el("h2", { tabindex: "-1", text: "Code Word" }));
    var sub = "Guess each of the " + plural(n, "code word") + " from its clue, with " + rule("tries") + " tries for each" + (rule("secs") && opts.timer ? ", against the clock." : ".");
    s.appendChild(el("p", { text: sub }));
    var key = el("ul", { class: "st-word-key" });
    [[2, "G", "Right letter, right place"], [1, "A", "In the word, wrong place"], [0, "X", "Not in the word"]].forEach(function (k) {
      key.appendChild(el("li", {}, [wordTile(k[1], k[0]), el("span", { text: k[2] })]));
    });
    s.appendChild(key);
    var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Start" });
    go.addEventListener("click", function () { wordRound(0); });
    s.appendChild(go);
    sfx("board");
    say("Code Word: " + sub.charAt(0).toLowerCase() + sub.slice(1));
    focusFirst(go);
  }

  function keyBtn(html, name, cls, fn) {
    var b = el("button", { class: "st-kb" + (cls ? " " + cls : ""), type: "button", "aria-label": name, "data-k": name, html: html });
    /* A click or tap presses the key without moving the focus onto it. */
    b.addEventListener("mousedown", function (e) { e.preventDefault(); });
    b.addEventListener("click", fn);
    return b;
  }

  function wordRound(i) {
    if (!G) return;
    G.qi = i; G.locked = false;
    var w = D.words[i], n = w.w.length;
    var W = G.word = { answer: w.w, n: n, row: 0, cur: "", rows: [], best: {} };
    label("Code Word", "Word " + (i + 1) + " of " + D.words.length);
    paintDots(wordDots(), i);
    wordChips(false);
    var s = screen("st-word");
    ui.locks = el("div", { class: "st-locks", role: "img", "aria-label": locksLabel() });
    D.words.forEach(function (x, k) {
      var state = k < G.answers.length ? (G.answers[k] ? "open" : "lost") : "shut";
      ui.locks.appendChild(el("span", { class: "st-lock is-" + state + (k === i ? " is-now" : ""), html: lockArt(state) }));
    });
    G.cat = pixel("think");
    var h = el("h2", { class: "st-word-q", tabindex: "-1", html: w.c });
    s.appendChild(el("div", { class: "st-word-top" }, [
      G.cat ? el("div", { class: "st-word-host", "aria-hidden": "true" }, [G.cat]) : null,
      el("div", { class: "st-word-clue" }, [
        el("p", { class: "st-qmeta" }, [el("span", { text: "Clue " + (i + 1) + " of " + D.words.length }), el("span", { class: "st-kind", text: n + " letters" })]),
        h]),
      ui.locks]));
    limitBar(s, "to find the word");
    var board = el("div", { class: "st-word-board", style: "--n:" + n });
    for (var r = 0; r < rule("tries"); r++) {
      var row = el("div", { class: "st-word-row", role: "img", "aria-label": "Guess " + (r + 1) + ": not used yet" });
      for (var c = 0; c < n; c++) row.appendChild(wordTile("", undefined));
      board.appendChild(row);
      W.rows.push(row);
    }
    s.appendChild(board);
    ui.wordMsg = el("p", { class: "st-word-msg", "aria-hidden": "true" });
    s.appendChild(ui.wordMsg);
    ui.keys = el("div", { class: "st-kbd", role: "group", "aria-label": "Letter keys" });
    KEY_ROWS.forEach(function (letters, k) {
      var line = el("div", { class: "st-kbd-row" });
      if (k === 2) line.appendChild(keyBtn("Enter", "Enter", "is-wide", wordSubmit));
      letters.split("").forEach(function (ch) { line.appendChild(keyBtn(ch, ch, "", function () { wordType(ch); })); });
      if (k === 2) line.appendChild(keyBtn(BACKSPACE, "Delete", "is-wide", wordDelete));
      ui.keys.appendChild(line);
    });
    s.appendChild(ui.keys);
    ui.fb = el("div", { class: "st-fbslot" });
    s.appendChild(ui.fb);
    wordPaintRow(false);
    say("Word " + (i + 1) + " of " + D.words.length + ": " + n + " letters. Clue: " + stripTags(w.c) + " Type your guess, then press Enter.");
    focusFirst(h);
    if (rule("secs") && opts.timer) T = fuseClock(rule("secs") * 1000, function () {
      // a guess being marked as the clock runs out still counts
      if (G.word === W) { if (G.locked) W.late = true; else { G.locked = true; wordEnd(false); } }
    });
  }

  function wordPaintRow(pop) {
    var W = G.word, row = W.rows[W.row];
    if (!row) return;
    row.classList.add("is-now");
    Array.prototype.forEach.call(row.children, function (t, i) {
      var ch = W.cur.charAt(i);
      t.firstChild.textContent = ch;
      t.classList.toggle("is-filled", !!ch);
      t.classList.toggle("is-next", i === W.cur.length);
      if (pop && i === W.cur.length - 1) { t.classList.remove("is-pop"); void t.offsetWidth; t.classList.add("is-pop"); }
    });
  }
  function wordNudge(msg) {
    var W = G.word, row = W.rows[W.row];
    if (row) { row.classList.remove("is-shake"); void row.offsetWidth; row.classList.add("is-shake"); }
    ui.wordMsg.textContent = msg;
    ui.wordMsg.classList.remove("is-on"); void ui.wordMsg.offsetWidth; ui.wordMsg.classList.add("is-on");
    say(msg);
  }
  function wordType(ch) {
    var W = G && G.word;
    if (!W || G.locked || G.done) return;
    if (W.cur.length >= W.n) { say("That is all " + W.n + " letters, so press Enter to guess."); return; }
    W.cur += ch;
    ui.wordMsg.classList.remove("is-on");
    sfx("pop");
    wordPaintRow(true);
    say(ch);
  }
  function wordDelete() {
    var W = G && G.word;
    if (!W || G.locked || G.done || !W.cur) return;
    var gone = W.cur.slice(-1);
    W.cur = W.cur.slice(0, -1);
    wordPaintRow(false);
    say(gone + " deleted");
  }
  function wordSubmit() {
    var W = G && G.word;
    if (!W || G.locked || G.done) return;
    if (W.cur.length < W.n) { wordNudge("Not enough letters: this word has " + W.n + "."); return; }
    G.locked = true;
    var guess = W.cur, marks = wordMarks(guess, W.answer), row = W.rows[W.row], step = calm() ? 0 : 170;
    var spoken = guess.split("").map(function (ch, i) { return ch + " " + MARK_SAY[marks[i]]; }).join(", ");
    row.classList.remove("is-now");
    row.setAttribute("aria-label", "Guess " + (W.row + 1) + ": " + spoken);
    Array.prototype.forEach.call(row.children, function (t, i) {
      t.classList.remove("is-next");
      var show = function () { t.classList.add(MARK_CLS[marks[i]]); t.lastChild.innerHTML = MARK_ART[marks[i]]; };
      if (!step) { show(); return; }
      setTimeout(function () { t.classList.add("is-flip"); }, i * step);
      setTimeout(show, i * step + 160);
    });
    after(step ? W.n * step + 380 : 0, function () {
      if (G.word !== W) return;
      guess.split("").forEach(function (ch, i) { if (W.best[ch] === undefined || marks[i] > W.best[ch]) W.best[ch] = marks[i]; });
      Array.prototype.forEach.call(ui.keys.querySelectorAll(".st-kb"), function (b) {
        var k = b.getAttribute("data-k"), m = W.best[k];
        if (k.length !== 1 || m === undefined) return;
        b.classList.remove("is-no", "is-near", "is-yes");
        b.classList.add(MARK_CLS[m]);
        b.setAttribute("aria-label", k + ", " + MARK_SAY[m]);
      });
      var solved = marks.every(function (m) { return m === 2; });
      W.row += 1; W.cur = "";
      if (solved) wordEnd(true);
      else if (W.row >= rule("tries") || W.late) wordEnd(false);
      else {
        G.locked = false;
        wordPaintRow(false);
        sfx("tick");
        say("Guess " + W.row + ": " + spoken + ". " + guesses(rule("tries") - W.row) + " left.");
      }
    });
  }
  function wordEnd(solved) {
    var W = G.word, i = G.qi, tries = W.row, last = i === D.words.length - 1, late = !solved && tries < rule("tries");
    stopClock();
    G.answers.push(solved);
    G.tries.push(tries);
    var gain = solved ? 100 * (rule("tries") + 1 - tries) : 0;
    if (solved) { G.right += 1; G.pts += gain; if (tries === 1) G.firsts += 1; }
    paintDots(wordDots(), -1);
    wordChips(solved);
    var lock = ui.locks.children[i];
    lock.className = "st-lock is-" + (solved ? "open" : "lost") + " is-pop";
    lock.innerHTML = lockArt(solved ? "open" : "lost");
    ui.locks.setAttribute("aria-label", locksLabel());
    ui.keys.hidden = true;
    ui.wordMsg.hidden = true;
    if (solved) W.rows[tries - 1].classList.add("is-win");
    setMood(G.cat, solved ? (tries <= 2 ? "cheer" : "happy") : "oops");
    sfx(solved ? "good" : "bad");
    var head = solved ? (tries === 1 ? "First guess!" : pick(["Unlocked!", "Cracked it!", "Code word found!"])) : late ? "Out of time" : "Locked out";
    roundPanel(solved, head, gain, "",
      '<span class="st-fb-ans"><b>' + (solved ? "The code word:" : "The code word was:") + "</b> " + W.answer + "</span>" + D.words[i].c,
      onwardText(i + 1, D.words.length, last ? "See my result" : "Next word"),
      function () { onward(i + 1, D.words.length, function () { if (last) wordResults(); else wordRound(i + 1); }); });
    say((solved ? head + " " + W.answer + ", in " + guesses(tries) + "." : (late ? "Out of time." : "Out of guesses.") + " The code word was " + W.answer + ".") + " " + stripTags(D.words[i].c));
  }
  function wordResults() {
    var n = D.words.length, used = 0;
    G.tries.forEach(function (t) { used += t; });
    var stars = askCap(G.right === n && used <= Math.ceil(n * 7 / 3) ? 3 : G.right >= n - 1 ? 2 : 1);
    var medals = [];
    if (G.right === n) medals.push(["sweep", "#16A34A", "Tin unlocked", "Every code word found"]);
    if (G.firsts === n) medals.push(["crown", "#D97706", "Word wizard", "Every word at the first guess"]);
    else if (G.firsts) medals.push(["bolt", "#7C3AED", "Mind reader", plural(G.firsts, "word") + " at the first guess"]);
    taskResults({
      stars: stars, pts: G.pts, pct: G.pts / (n * 100 * rule("tries")),
      title: stars === 3 ? "Word wizard: the tin is open" : stars === 2 ? "Sharp guessing" : "A good start: play again to open every lock",
      mood: stars === 3 ? "proud" : stars === 2 ? "cheer" : "happy", wear: stars === 3 ? ["crown"] : null,
      rows: [[art("word"), "Code words found", G.right + " of " + n, fmt(G.pts)],
             [lockArt("open", true), "Guesses used", guesses(used) + " in all", ""]],
      medals: medals,
      extra: reviewList("The code words", D.words.map(function (w) { return '<span class="st-res-a">' + w.w + "</span> " + w.c; })),
      summary: G.right + " of " + n + " code words found."
    });
  }

  /* ============================================================== LINK UP */
  /* Twelve tiles hide three groups of four. Pick four tiles and submit them:
     either they are a group, which is banked with its name, or it is a slip.
     Too many slips end the round, and so does the clock on the levels that
     have one. The last group banks itself. */
  function linkSize() { return D.link[0].t.length; }
  function linkPicked() { return G.pool.filter(function (t) { return t.on; }); }
  function slips(n) { return n === 0 ? "no slips" : n === 1 ? "1 slip" : n + " slips"; }
  function linkChips(up) {
    ui.groupsN.textContent = G.found.length + " / " + D.link.length;
    ui.groupsChip.setAttribute("aria-label", G.found.length + " of " + D.link.length + " groups found");
    if (up) bump(ui.groupsChip);
  }
  function linkLives(pop) {
    var left = rule("slips") - G.slips;
    ui.lives.innerHTML = "";
    for (var i = 0; i < rule("slips"); i++) {
      ui.lives.appendChild(el("i", { class: i < left ? "" : "is-gone" + (pop && i === left ? " is-pop" : ""), html: HEART }));
    }
    ui.lives.setAttribute("aria-label", left === 1 ? "1 slip left" : left + " slips left");
  }
  function linkSay(text, flash) {
    ui.linkMsg.textContent = text;
    ui.linkMsg.classList.toggle("is-flash", !!flash);
    if (flash) { void ui.linkMsg.offsetWidth; say(text); }
  }
  function linkCount() {
    var n = linkPicked().length, size = linkSize();
    ui.linkGo.disabled = n !== size;
    if (G.over || !G.pool.length) return;
    linkSay(n === 0 ? "Pick " + size + " tiles that belong together." : n === size ? "That is " + size + ". Press Submit." : n + " of " + size + " picked.", false);
  }

  function linkSplash() {
    var n = D.link.length, size = linkSize();
    label("Link Up", plural(n, "group"));
    ui.dots.innerHTML = "";
    var s = screen("st-splash");
    s.appendChild(el("span", { class: "st-splash-tag", text: "Link Up" }));
    s.appendChild(el("div", { class: "st-splash-ico", "aria-hidden": "true", html: art("link") }));
    s.appendChild(el("h2", { tabindex: "-1", text: "Link Up" }));
    var sub = n * size + " tiles hide " + n + " groups of " + size + ". Pick " + size + " tiles that belong together, then press Submit. " +
      "You can slip up " + rule("slips") + " times.";
    if (rule("secs") && opts.timer) sub += " Beat the clock too.";
    s.appendChild(el("p", { text: sub }));
    var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Deal the tiles" });
    go.addEventListener("click", linkDeal);
    s.appendChild(go);
    sfx("board");
    say("Link Up. " + sub);
    focusFirst(go);
  }

  function linkDeal() {
    if (!G) return;
    var id = 0, size = linkSize();
    G.pool = [];
    D.link.forEach(function (g, k) {
      g.t.forEach(function (h) { G.pool.push({ id: id++, g: k, html: h, text: stripTags(h), on: false }); });
    });
    G.pool = shuffle(G.pool);
    G.found = []; G.mine = 0; G.slips = 0; G.tried = {}; G.pts = 0; G.t0 = 0; G.tEnd = 0; G.locked = false; G.over = false;
    label("Link Up", "Find the " + D.link.length + " groups");
    var s = screen("st-linkup");
    ui.lives = el("span", { class: "st-link-lives", role: "img" });
    var h = el("h2", { class: "st-link-q", tabindex: "-1", text: "Find " + D.link.length + " groups of " + size });
    s.appendChild(el("div", { class: "st-link-head" }, [h, el("span", { class: "st-link-slips" }, [el("small", { text: "Slips left" }), ui.lives])]));
    limitBar(s, "to find every group");
    ui.bands = el("div", { class: "st-bands" });
    s.appendChild(ui.bands);
    ui.linkGrid = el("div", { class: "st-link-grid", role: "group", "aria-label": "Tiles" });
    ui.linkGrid.addEventListener("keydown", function (e) { gridKeys(e, ui.linkGrid, ".st-lt"); });
    s.appendChild(ui.linkGrid);
    ui.linkMsg = el("p", { class: "st-link-msg" });
    s.appendChild(ui.linkMsg);
    ui.linkGo = el("button", { class: "st-go", type: "button", disabled: true, html: ico("i-check") + " Submit" });
    ui.linkGo.addEventListener("click", linkSubmit);
    var mix = el("button", { class: "st-ghost", type: "button", html: ico("i-repeat") + " Shuffle" });
    mix.addEventListener("click", function () {
      if (!G || G.locked || G.done) return;
      G.pool = shuffle(G.pool);
      linkPaint(true);
      say("The tiles have been shuffled.");
    });
    var clear = el("button", { class: "st-ghost", type: "button", text: "Clear" });
    clear.addEventListener("click", function () {
      if (!G || G.locked || G.done) return;
      G.pool.forEach(function (t) { t.on = false; });
      linkPaint(false);
    });
    ui.linkActions = el("div", { class: "st-actions" }, [mix, clear, ui.linkGo]);
    s.appendChild(ui.linkActions);
    linkPaint(true);
    linkLives(false);
    linkChips(false);
    sfx("board");
    say("The tiles are dealt: pick " + size + " that belong together and press Submit, moving with Tab or the arrow keys.");
    focusFirst(h);
  }

  /* Draws the tiles still in play. The tile that had the focus keeps it. */
  function linkPaint(deal) {
    var at = document.activeElement && document.activeElement._tile ? document.activeElement._tile.id : -1;
    ui.linkGrid.innerHTML = "";
    ui.linkGrid.setAttribute("data-left", String(G.pool.length));
    G.pool.forEach(function (t, i) {
      var b = el("button", { class: "st-lt" + (t.on ? " is-on" : "") + (deal ? " is-deal" : ""), type: "button", style: "--i:" + i, "aria-pressed": String(t.on) }, [
        el("span", { class: "st-lt-t", html: t.html }),
        el("span", { class: "st-lt-m", "aria-hidden": "true", html: ico("i-check") })]);
      b._tile = t;
      t.el = b;
      b.addEventListener("click", function () { linkTap(t); });
      ui.linkGrid.appendChild(b);
      if (t.id === at) b.focus();
    });
    fitSoon();
    linkCount();
  }
  function linkTap(t) {
    if (!G || G.locked || G.done) return;
    var size = linkSize();
    if (!t.on && linkPicked().length >= size) { linkSay("You have " + size + " already, so press Submit or tap a tile to drop it.", true); return; }
    startWatch();
    startLimit(linkLate);
    t.on = !t.on;
    t.el.classList.toggle("is-on", t.on);
    t.el.setAttribute("aria-pressed", String(t.on));
    sfx("pop");
    linkCount();
  }
  function linkShake(tiles) {
    tiles.forEach(function (t) { t.el.classList.remove("is-no"); void t.el.offsetWidth; t.el.classList.add("is-no"); });
  }
  function linkSubmit() {
    if (!G || G.locked || G.done) return;
    var picked = linkPicked(), size = linkSize();
    if (picked.length !== size) return;
    startWatch();
    var count = {}, best = 0;
    picked.forEach(function (t) { count[t.g] = (count[t.g] || 0) + 1; best = Math.max(best, count[t.g]); });
    if (best === size) { linkBank(picked[0].g, true); return; }
    var key = picked.map(function (t) { return t.id; }).sort(function (a, b) { return a - b; }).join(",");
    linkShake(picked);
    if (G.tried[key]) { linkSay("You have already tried those " + size + ". Change at least one tile.", true); return; }
    G.tried[key] = true;
    G.slips += 1;
    linkLives(true);
    sfx("bad");
    var left = rule("slips") - G.slips;
    if (left <= 0) { linkSay("Out of slips: here are the groups.", true); linkOver(); return; }
    linkSay((best === size - 1 && rule("near") ? "One away! " : "Not a group. ") + (left === 1 ? "1 slip left." : left + " slips left."), true);
  }
  function linkBand(g, order, cls) {
    var grp = D.link[g];
    return el("div", { class: "st-band st-band-" + (order % 4) + (cls ? " " + cls : "") }, [
      el("b", { html: grp.n }), el("span", { html: grp.t.join(", ") })]);
  }
  /* A whole group leaves the grid and becomes a named band above it. `mine`
     is false when the round is over and the group is only being shown. */
  function linkBank(g, mine) {
    G.locked = true;
    var tiles = G.pool.filter(function (t) { return t.g === g; });
    if (mine) { G.mine += 1; G.pts += 300; sfx("good"); }
    tiles.forEach(function (t, k) { t.el.disabled = true; t.el.style.setProperty("--k", k); t.el.classList.add(mine ? "is-win" : "is-shown"); });
    after(calm() ? 0 : 720, function () {
      var order = G.found.length;
      G.pool = G.pool.filter(function (t) { return t.g !== g; });
      G.found.push(g);
      ui.bands.appendChild(linkBand(g, order, mine ? "" : "is-missed"));
      linkPaint(false);
      linkChips(mine);
      var name = stripTags(D.link[g].n), list = D.link[g].t.map(stripTags).join(", ");
      var left = D.link.length - G.found.length;
      if (!mine) {
        say("A group you did not find: " + name + ": " + list + ".");
        if (left > 0) after(calm() ? 200 : 700, function () { linkBank(G.pool[0].g, false); }); else linkEnd();
        return;
      }
      if (left === 1) {
        say("Group found: " + name + ": " + list + ". That leaves the last group.");
        linkSay("That leaves the last group.", false);
        after(calm() ? 200 : 900, function () { linkBank(G.pool[0].g, true); });
      } else if (left === 0) {
        say("Group found: " + name + ": " + list + ". Every group found.");
        linkEnd();
      } else {
        G.locked = false;
        if (G.late) { linkLate(); return; }
        say("Group found: " + name + ": " + list + ". " + plural(left, "group") + " to go.");
        if (!stage.contains(document.activeElement) || document.activeElement === document.body) focusFirst(G.pool[0].el);
      }
    });
  }
  function linkLate() {
    if (!G || G.done || G.over) return;
    G.late = true;
    // a group being banked as the clock runs out is banked first
    if (G.locked) return;
    linkSay("Out of time: here are the groups.", true);
    sfx("bad");
    linkOver();
  }
  function linkStop() {
    stopClock();
    G.tEnd = performance.now();
    clearInterval(G.tick); G.tick = 0;
    if (ui.timeN) ui.timeN.textContent = mmss(watch());
  }
  function linkOver() {
    G.locked = true; G.over = true;
    linkStop();
    ui.linkActions.hidden = true;
    after(calm() ? 200 : 900, function () { linkBank(G.pool[0].g, false); });
  }
  function linkEnd() {
    if (!G.tEnd) linkStop();
    ui.linkActions.hidden = true;
    ui.linkGrid.hidden = true;
    linkSay(!G.over ? "Every group found!" : (G.late ? "Out of time" : "Out of slips") + ": these are the groups.", false);
    after(calm() ? 500 : 1500, function () { onward(1, 1, linkResults); });
  }
  function linkResults() {
    if (!G || G.done) return;
    var n = D.link.length, done = !G.over, secs = Math.floor(watch() / 1000);
    var found = done ? n : G.mine;
    var keep = done ? 100 * (rule("slips") - G.slips) : 0;
    var bonus = done && opts.timer ? Math.max(0, 300 - 4 * secs) : 0;
    var base = G.pts;
    G.pts += keep + bonus;
    var stars = askCap(done ? (G.slips <= (G.lv > 3 ? 0 : 1) ? 3 : 2) : 1);
    var medals = [];
    if (done && G.slips === 0) medals.push(["sweep", "#16A34A", "No slips", "Every group at the first try"]);
    if (done && opts.timer && secs <= 45) medals.push(["bolt", "#7C3AED", "Quick links", "Done in " + mmss(secs * 1000)]);
    var rows = [[art("link"), "Groups found", found + " of " + n + ", with " + slips(G.slips), fmt(base)]];
    if (done) rows.push([HEART, "Slips left", (rule("slips") - G.slips) + " of " + rule("slips"), "+" + fmt(keep)]);
    if (done && opts.timer) rows.push([ico("i-timer"), "Time", mmss(secs * 1000) + (bonus ? ", with a time bonus" : ""), "+" + fmt(bonus)]);
    taskResults({
      stars: stars, pts: G.pts, pct: done ? 1 - G.slips / (2 * rule("slips")) : 0.5 * G.mine / n,
      title: stars === 3 ? "Link master" : stars === 2 ? "Well linked" : (G.late ? "Out of time" : "Out of slips") + ": play again to find every group",
      mood: stars === 3 ? "proud" : stars === 2 ? "cheer" : "happy", wear: stars === 3 ? ["crown"] : null,
      rows: rows, medals: medals,
      extra: reviewList("The groups", D.link.map(function (g) { return '<span class="st-res-a">' + g.n + "</span> " + g.t.join(", "); })),
      summary: found + " of " + n + " groups found, with " + slips(G.slips) + "."
    });
  }

  /* ============================================================= BUG HUNT */
  /* Each round shows three statements, more on the harder levels: one has a
     mistake in it, the bug, and the others are true. The student catches the bug by choosing that statement. With
     the timer on, a bug crawls toward the way out, and the round is lost if it
     gets there first. */
  var BUG_RIGHT = ["Caught it!", "Bug squashed!", "Got it!", "Nice catch!"];
  var BUG_WRONG = ["Not that one", "That one is true", "The bug got away"];
  function bugDots() { return D.bugs.map(function (q, i) { return i < G.answers.length ? (G.answers[i] ? 1 : 0) : -1; }); }
  function bugChips(up) {
    ui.caughtN.textContent = G.right + " / " + D.bugs.length;
    ui.caughtChip.setAttribute("aria-label", G.right + " of " + D.bugs.length + " bugs caught");
    if (up) bump(ui.caughtChip);
    ui.streak.hidden = G.streak < 2;
    ui.streakN.textContent = String(G.streak);
    ui.streak.classList.toggle("is-hot", G.streak >= 3);
    ui.streak.setAttribute("aria-label", "Catching streak " + G.streak);
  }
  function bugSplash() {
    var n = D.bugs.length;
    label("Bug Hunt", plural(n, "round"));
    ui.dots.innerHTML = "";
    var s = screen("st-splash st-bug-splash");
    s.appendChild(el("span", { class: "st-splash-tag", text: "Bug Hunt" }));
    s.appendChild(el("div", { class: "st-splash-ico", "aria-hidden": "true", html: art("bug") }));
    s.appendChild(el("h2", { tabindex: "-1", text: "Bug Hunt" }));
    var sub = "Find the statement with the mistake in each of the " + plural(n, "round") + (opts.timer ? ", before the bug escapes." : ".");
    s.appendChild(el("p", { text: sub }));
    var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Start the hunt" });
    go.addEventListener("click", function () { bugRound(0); });
    s.appendChild(go);
    sfx("board");
    say("Bug Hunt. " + sub);
    focusFirst(go);
  }
  /* The round's clock is a bug crawling along a lane. In calm mode it stays
     still and only the seconds count down. */
  function bugClock(limit, onEnd) {
    var t0 = performance.now(), raf = 0, stopped = false, lastWhole = -1, track = ui.bugTrack, secs = ui.bugSecs;
    var api = {
      elapsed: function () { return performance.now() - t0; },
      stop: function () { stopped = true; cancelAnimationFrame(raf); }
    };
    if (!opts.timer) { secs.textContent = "No clock"; return api; }
    (function frame(now) {
      if (stopped) return;
      var left = Math.max(0, limit - (now - t0));
      if (!calm()) track.style.setProperty("--p", (1 - left / limit).toFixed(4));
      var whole = Math.ceil(left / 1000);
      if (whole !== lastWhole) {
        lastWhole = whole;
        secs.textContent = whole + "s";
        track.classList.toggle("is-low", left <= 10000);
        if (left <= 5000 && left > 0) sfx("tick");
        if (whole === 10) say("10 seconds left");
      }
      if (left <= 0) { stopped = true; onEnd(); return; }
      raf = requestAnimationFrame(frame);
    })(t0);
    return api;
  }
  function bugRound(i) {
    if (!G) return;
    G.qi = i; G.locked = false;
    var q = D.bugs[i], n = q.t.length + 1;
    G.limit = limitFor(rule("secs"), stripTags(q.t.join(" ") + q.b), 210);
    label("Bug Hunt", "Round " + (i + 1) + " of " + D.bugs.length);
    paintDots(bugDots(), i);
    bugChips(false);
    var s = screen("st-bug");
    G.cat = pixel("think");
    var h = el("h2", { class: "st-bug-q", tabindex: "-1", text: "Which one has the bug?" });
    s.appendChild(el("div", { class: "st-bug-head" }, [
      G.cat ? el("div", { class: "st-bug-host", "aria-hidden": "true" }, [G.cat]) : null,
      el("div", { class: "st-bug-ask" }, [el("p", { class: "st-bug-round", text: "Round " + (i + 1) + " of " + D.bugs.length }), h])]));
    ui.bugSecs = el("span", { class: "st-bug-secs" });
    ui.bugTrack = el("div", { class: "st-bug-track" + (opts.timer ? "" : " is-off"), role: "timer",
                              "aria-label": opts.timer ? Math.round(G.limit / 1000) + " seconds to catch the bug" : "No clock" }, [
      el("span", { class: "st-bug-lane", "aria-hidden": "true" }, [
        el("span", { class: "st-bug-crawler", html: art("bug") }), el("span", { class: "st-bug-exit" })]),
      ui.bugSecs]);
    s.appendChild(ui.bugTrack);
    var three = shuffle(q.t.map(function (t) { return { h: t, bug: false }; }).concat([{ h: q.b, bug: true }]));
    var list = el("div", { class: "st-bug-list" });
    var cards = [];
    three.forEach(function (o, k) {
      var b = el("button", { class: "st-bug-card", type: "button", style: "--i:" + k, "aria-label": "Statement " + (k + 1) + ": " + stripTags(o.h) }, [
        el("span", { class: "st-bug-k", "aria-hidden": "true", text: String(k + 1) }),
        el("span", { class: "st-bug-t", html: o.h }),
        el("span", { class: "st-bug-tag", "aria-hidden": "true" }),
        el("span", { class: "st-mark", "aria-hidden": "true" })]);
      b._bug = o.bug;
      b._text = stripTags(o.h);
      b.addEventListener("click", function () { bugAnswer(b); });
      cards.push(b);
      list.appendChild(b);
    });
    ui.tiles = cards;
    s.appendChild(list);
    fitSoon();
    ui.fb = el("div", { class: "st-fbslot" });
    s.appendChild(ui.fb);
    say("Round " + (i + 1) + " of " + D.bugs.length + ": choose the statement with the bug, or press 1 to " + n + ".");
    focusFirst(h);
    T = bugClock(G.limit, function () { bugAnswer(null); });
  }
  function bugAnswer(btn) {
    if (!G || G.locked || G.done) return;
    G.locked = true;
    var q = D.bugs[G.qi], late = !btn, ok = !!btn && btn._bug;
    var ms = T ? T.elapsed() : 0;
    stopClock();
    ui.tiles.forEach(function (t, k) {
      t.disabled = true;
      var tag = t.querySelector(".st-bug-tag");
      if (t._bug) {
        t.classList.add("is-bug");
        tag.textContent = "Bug";
        if (ok) markTile(t, true);
      } else {
        t.classList.add("is-true");
        tag.textContent = "True";
        if (t === btn) markTile(t, false);
      }
      t.setAttribute("aria-label", "Statement " + (k + 1) + ": " + t._text + " " + (t._bug ? "This one has the bug." : "True."));
    });
    G.answers.push(ok);
    var gain = 0;
    if (ok) {
      G.right += 1; G.streak += 1;
      G.bestStreak = Math.max(G.bestStreak, G.streak);
      gain = 100 + 25 * Math.min(G.streak - 1, 5) + (opts.timer ? Math.round(50 * Math.max(0, 1 - ms / G.limit)) : 0);
      G.pts += gain;
    } else G.streak = 0;
    ui.bugTrack.classList.add(ok ? "is-caught" : "is-escaped");
    setMood(G.cat, ok ? (G.streak >= 3 ? "cheer" : "happy") : "oops");
    paintDots(bugDots(), -1);
    bugChips(ok);
    sfx(ok ? "good" : "bad");
    var last = G.qi === D.bugs.length - 1;
    var head = ok ? pick(BUG_RIGHT) : late ? "Too slow: it got away!" : pick(BUG_WRONG);
    roundPanel(ok, head, gain, ok && G.streak >= 3 ? G.streak + " bugs in a row!" : "",
      (ok ? "" : '<span class="st-fb-ans"><b>The bug:</b> ' + q.b + "</span>") + "<b>The fix:</b> " + q.x,
      onwardText(G.qi + 1, D.bugs.length, last ? "See my result" : "Next round"),
      function () { onward(G.qi + 1, D.bugs.length, function () { if (last) bugResults(); else bugRound(G.qi + 1); }); });
    say((ok ? "Caught it! " : late ? "Time is up. The bug was: " + stripTags(q.b) + " " : "Not that one: it is true. The bug was: " + stripTags(q.b) + " ") +
        "The fix: " + stripTags(q.x));
  }
  function bugResults() {
    var n = D.bugs.length, pct = G.right / n;
    var stars = askCap(G.right === n ? 3 : pct >= 0.75 ? 2 : 1);
    var medals = [];
    if (G.right === n) medals.push(["sweep", "#16A34A", "Bug free", "Every bug caught"]);
    if (G.bestStreak >= 4) medals.push(["fire", "#EA580C", "Hot streak", plural(G.bestStreak, "bug") + " in a row"]);
    var missed = [];
    D.bugs.forEach(function (q, i) { if (!G.answers[i]) missed.push(q.b + ' <span class="st-res-ans">' + q.x + "</span>"); });
    taskResults({
      stars: stars, pts: G.pts, pct: pct,
      title: stars === 3 ? "Bug free: every bug caught" : stars === 2 ? "Sharp eyes" : "A good start: play again to catch them all",
      mood: stars === 3 ? "proud" : stars === 2 ? "cheer" : "happy", wear: stars === 3 ? ["crown"] : null,
      rows: [[art("bug"), "Bugs caught", G.right + " of " + n, fmt(G.pts)],
             [FLAME, "Best streak", plural(G.bestStreak, "bug") + " in a row", ""]],
      medals: medals,
      extra: missed.length ? reviewList("The bugs that got away", missed) : null,
      summary: G.right + " of " + n + " bugs caught."
    });
  }

  /* ========================================================== BRAIN GAMES */
  /* Three quick games that replay the lesson as brain training. Odd One Out
     (logic) mixes three tiles of one Link Up group with one tile of another;
     the build has checked every mix it may make. Memory Flash (memory) shows
     the Memory Match words, turns them over, then asks for the word that goes
     with each meaning. Fact or Fib (speed) deals Bug Hunt's statements and the
     quiz's true or false questions one at a time. Right answers throw
     diamonds into the points chip, and a streak multiplies the points. */
  var BULB = '<svg viewBox="0 0 20 24" aria-hidden="true" focusable="false"><path d="M10 1.8a7 7 0 0 0-4 12.8c.9.7 1.4 1.5 1.4 2.5v1h5.2v-1c0-1 .5-1.8 1.4-2.5A7 7 0 0 0 10 1.8Z" fill="#FDE047" stroke="currentColor" stroke-width="1.6"/>' +
    '<path d="M7.6 21h4.8M8.4 23h3.2" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>';
  var LINKED = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M10 14a4.5 4.5 0 0 0 6.4 0l3.2-3.2a4.5 4.5 0 0 0-6.4-6.4L11.6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>' +
    '<path d="M14 10a4.5 4.5 0 0 0-6.4 0l-3.2 3.2a4.5 4.5 0 0 0 6.4 6.4l1.6-1.6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>';
  var BOLT = '<svg viewBox="0 0 80 56" aria-hidden="true" focusable="false"><rect x="5" y="5" width="70" height="46" rx="8" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-dasharray="4 3"/>' +
    '<circle cx="40" cy="28" r="15" fill="#fff" fill-opacity=".16"/><path d="M43.5 13.5 32 30h8l-3.6 13 12-17.5h-8Z" fill="#FDE047" stroke="#0B3B4A" stroke-width="2" stroke-linejoin="round"/>' +
    '<circle cx="15" cy="16" r="2.4" fill="#A5F3FC"/><circle cx="66" cy="41" r="2.4" fill="#A5F3FC"/><path d="M63 13l2.5 2.5M17 41l-2.5 2.5" stroke="#A5F3FC" stroke-width="2.2" stroke-linecap="round"/></svg>';
  var CROSS = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6 6 18" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></svg>';
  var TICK = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4.5 12.5l5 5 10-11" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  /* The multiplier a streak earns: three in a row doubles the points, six trebles them. */
  function multi() { return G.streak >= 6 ? 3 : G.streak >= 3 ? 2 : 1; }
  /* The chips. Points count up when the diamonds land, not before. */
  function brainChips(landed) {
    if (landed) {
      countUp(ui.ptsN, G.shown + G.askPts, G.pts + G.askPts, calm() ? 0 : 500);
      G.shown = G.pts;
      bump(ui.ptsChip);
    } else ui.ptsN.textContent = fmt(G.shown + G.askPts);
    ui.ptsChip.setAttribute("aria-label", fmt(G.pts + G.askPts) + " points");
    var m = multi();
    ui.streak.hidden = G.streak < 2;
    ui.streakN.textContent = String(G.streak);
    ui.streak.classList.toggle("is-hot", G.streak >= 3);
    ui.multi.hidden = m < 2;
    ui.multi.textContent = "x" + m;
    ui.streak.setAttribute("aria-label", "Streak " + G.streak + (m > 1 ? ", points times " + m : ""));
  }
  /* Diamonds burst out of a tile and fly into the points chip. */
  function gemFly(from, n, done) {
    var to = ui.ptsChip;
    if (!from || !to || calm() || !from.getBoundingClientRect || !Element.prototype.animate) { done(); return; }
    var a = from.getBoundingClientRect(), b = to.getBoundingClientRect();
    var x0 = a.left + a.width / 2, y0 = a.top + a.height / 2, x1 = b.left + 20, y1 = b.top + b.height / 2;
    var landed = false, game = G;
    for (var i = 0; i < n; i++) {
      (function (i) {
        var g = el("span", { class: "st-gem-fly", "aria-hidden": "true", html: GEM });
        g.style.left = x0 + "px";
        g.style.top = y0 + "px";
        stage.appendChild(g);
        var ang = (Math.PI * 2 * i) / n + Math.random() * 0.7, r = 46 + Math.random() * 54;
        var bx = Math.cos(ang) * r, by = Math.sin(ang) * r - 26, spin = (Math.random() < 0.5 ? -1 : 1) * (180 + Math.random() * 260);
        var anim = g.animate([
          { transform: "translate(0px, 0px) scale(.2) rotate(0deg)", opacity: 0 },
          { transform: "translate(" + bx + "px, " + by + "px) scale(1.2) rotate(" + (spin / 3) + "deg)", opacity: 1, offset: 0.32 },
          { transform: "translate(" + (bx * 0.6) + "px, " + (by * 0.6 - 10) + "px) scale(1) rotate(" + (spin / 2) + "deg)", opacity: 1, offset: 0.48 },
          { transform: "translate(" + (x1 - x0) + "px, " + (y1 - y0) + "px) scale(.45) rotate(" + spin + "deg)", opacity: 0.85 }
        ], { duration: 760 + i * 70, easing: "cubic-bezier(.35, .05, .35, 1)", fill: "forwards" });
        anim.onfinish = function () {
          if (g.parentNode) g.parentNode.removeChild(g);
          if (!landed && G === game) { landed = true; done(); }
        };
      })(i);
    }
  }
  function floatText(node, text, cls) {
    if (!node || calm()) return;
    var r = node.getBoundingClientRect();
    var p = el("span", { class: "st-float" + (cls ? " " + cls : ""), "aria-hidden": "true", text: text });
    p.style.left = (r.left + r.width / 2) + "px";
    p.style.top = (r.top + Math.min(40, r.height / 3)) + "px";
    stage.appendChild(p);
    setTimeout(function () { if (p.parentNode) p.parentNode.removeChild(p); }, 1300);
  }
  function quake() {
    if (calm()) return;
    ui.screen.classList.remove("is-quake");
    void ui.screen.offsetWidth;
    ui.screen.classList.add("is-quake");
  }
  /* A right answer: the points, the diamonds and the chips. */
  function brainWin(from, gain, gems) {
    G.pts += gain;
    floatText(from, "+" + fmt(gain), multi() > 1 ? "is-multi" : "");
    gemFly(from, gems, function () { brainChips(true); sfx("gem"); });
    brainChips(false);
  }
  function endStop(t) { return /[.?!]$/.test(stripTags(t)) ? "" : "."; }

  /* The splash every brain game opens with, then a three, two, one. */
  function brainSplash(task, sub, onGo) {
    label(TASK_NAMES[task], "Brain game: " + BRAIN[task]);
    ui.dots.innerHTML = "";
    ui.progChip.hidden = true;
    brainChips(false);
    var s = screen("st-splash st-brain-splash");
    s.appendChild(el("span", { class: "st-splash-tag st-brain-badge", text: "Brain game: " + BRAIN[task] }));
    s.appendChild(el("div", { class: "st-splash-ico", "aria-hidden": "true", html: art(task) }));
    s.appendChild(el("h2", { tabindex: "-1", text: TASK_NAMES[task] }));
    s.appendChild(el("p", { text: sub }));
    s.appendChild(el("p", { class: "st-brain-prize", html: '<span class="st-brain-prize-g" aria-hidden="true">' + GEM + GEM + GEM + "</span>Win up to three diamonds" }));
    var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Start" });
    go.addEventListener("click", function () {
      Array.prototype.forEach.call(s.querySelectorAll(".st-lvls, .st-lvl-line"), function (n) { n.remove(); });
      brainCount(s, go, onGo);
    });
    s.appendChild(go);
    sfx("board");
    say(TASK_NAMES[task] + ", a brain game for " + BRAIN[task].toLowerCase() + ". " + sub);
    focusFirst(go);
  }
  function brainCount(s, go, then) {
    go.remove();
    if (calm()) { then(); return; }
    var c = el("div", { class: "st-count st-brain-count", "aria-hidden": "true" });
    s.appendChild(c);
    var n = 3, game = G;
    (function tick() {
      if (G !== game) return;
      if (n === 0) { sfx("go"); then(); return; }
      c.textContent = String(n);
      c.classList.remove("is-pop"); void c.offsetWidth; c.classList.add("is-pop");
      sfx("count");
      n -= 1;
      setTimeout(tick, 700);
    })();
  }
  /* The fuse: a bar that burns down while a round is on. */
  function fuseBar(limit, what) {
    ui.fuseSecs = el("span", { class: "st-fuse-secs" });
    ui.fuse = el("div", { class: "st-fuse" + (opts.timer ? "" : " is-off"), role: "timer",
                          "aria-label": opts.timer ? Math.round(limit / 1000) + " seconds " + what : "No clock" }, [
      el("span", { class: "st-fuse-track", "aria-hidden": "true" }, [el("span", { class: "st-fuse-fill" }, [el("i", { class: "st-fuse-spark" })])]),
      ui.fuseSecs]);
    return ui.fuse;
  }
  function fuseClock(limit, onEnd) {
    var t0 = performance.now(), raf = 0, stopped = false, lastWhole = -1, fuse = ui.fuse, secs = ui.fuseSecs;
    var api = {
      elapsed: function () { return performance.now() - t0; },
      stop: function () { stopped = true; cancelAnimationFrame(raf); }
    };
    if (!opts.timer) { secs.textContent = "No clock"; return api; }
    (function frame(now) {
      if (stopped) return;
      var left = Math.max(0, limit - (now - t0)), whole = Math.ceil(left / 1000);
      if (!calm() || whole !== lastWhole) fuse.style.setProperty("--p", (left / limit).toFixed(4));
      if (whole !== lastWhole) {
        lastWhole = whole;
        secs.textContent = whole + "s";
        fuse.classList.toggle("is-low", left <= 5000);
        if (left <= 5000 && left > 0) sfx("tick");
        if (whole === 5) say("5 seconds left");
      }
      if (left <= 0) { stopped = true; onEnd(); return; }
      raf = requestAnimationFrame(frame);
    })(t0);
    return api;
  }
  function brainResults(o) {
    o.rows.push([FLAME, "Best streak", plural(G.bestStreak, "right answer") + " in a row", ""]);
    ui.progChip.hidden = true;
    ui.streak.hidden = true;
    taskResults(o);
  }

  /* ========================================================= ODD ONE OUT */
  var ODD_RIGHT = ["Spotted it!", "Sharp thinking!", "Odd one found!", "Big brain move!", "Nailed it!"];
  var ODD_WRONG = ["Not that one", "That one belongs", "So close"];
  /* The rounds: the groups take turns to supply the three tiles that belong
     together, or all four, and each odd one out comes from the mixes the build
     allows, new ones first. */
  function oddDeal() {
    var ODD_N = rule("n"), like = rule("tiles") - 1;
    var usable = [];
    D.odd.forEach(function (ok, b) { if (ok.length) usable.push(b); });
    var order = [];
    while (order.length < ODD_N) order = order.concat(shuffle(usable));
    order = order.slice(0, ODD_N);
    for (var i = 1; i < order.length; i++) {
      if (order[i] !== order[i - 1]) continue;
      for (var j = i + 1; j < order.length; j++) if (order[j] !== order[i - 1]) { var t = order[i]; order[i] = order[j]; order[j] = t; break; }
    }
    var used = {}, seen = {}, out = [];
    order.forEach(function (b) {
      var n = D.link[b].t.length, pickd = null;
      for (var k = 0; k < 40 && !pickd; k++) {
        var trio = shuffle(D.link[b].t.map(function (x, i) { return i; })).slice(0, like);
        var fresh = D.odd[b].filter(function (x) { return !used[x[0] + "," + x[1]]; });
        var x = pick(fresh.length ? fresh : D.odd[b]);
        var key = b + "|" + trio.slice().sort().join("") + "|" + x[0] + "," + x[1];
        if (seen[key] && k < 39) continue;
        pickd = { trio: trio, x: x, key: key };
      }
      seen[pickd.key] = 1;
      used[pickd.x[0] + "," + pickd.x[1]] = 1;
      var tiles = pickd.trio.map(function (i) { return { h: D.link[b].t[i], odd: false }; });
      tiles.push({ h: D.link[pickd.x[0]].t[pickd.x[1]], odd: true });
      out.push({ b: b, g: pickd.x[0], tiles: shuffle(tiles), n: n });
    });
    return out;
  }
  var NUMS = ["", "one", "two", "three", "four", "five"];
  function oddSplash() {
    brainSplash("odd", "Tap the odd one out of " + NUMS[rule("tiles")] + " tiles in each of " + rule("n") + " rounds" +
      (opts.timer ? ", before the fuse burns out." : "."),
      function () { G.rounds = oddDeal(); oddRound(0); });
  }
  function oddDots() { return G.rounds.map(function (q, i) { return i < G.answers.length ? (G.answers[i] ? 1 : 0) : -1; }); }
  function oddRound(i) {
    if (!G) return;
    G.qi = i; G.locked = false; G.hinted = false;
    var q = G.rounds[i], n = G.rounds.length, like = NUMS[q.tiles.length - 1];
    G.limit = rule("secs") * 1000;
    label("Odd One Out", "Round " + (i + 1) + " of " + n);
    ui.progN.textContent = (i + 1) + " / " + n;
    ui.progChip.hidden = false;
    paintDots(oddDots(), i);
    brainChips(false);
    var s = screen("st-odd");
    var h = el("h2", { class: "st-brain-q", tabindex: "-1", text: "Which is the odd one out?" });
    s.appendChild(el("div", { class: "st-brain-ask" }, [el("p", { class: "st-brain-round", text: "Round " + (i + 1) + " of " + n }), h]));
    s.appendChild(fuseBar(G.limit, "to spot the odd one out"));
    ui.link = el("p", { class: "st-odd-link", hidden: true });
    s.appendChild(ui.link);
    var grid = el("div", { class: "st-odd-grid", role: "group", "data-n": String(q.tiles.length), "aria-label": "Tiles" });
    ui.tiles = [];
    q.tiles.forEach(function (o, k) {
      var b = el("button", { class: "st-odd-tile", type: "button", style: "--i:" + k, "aria-label": "Tile " + (k + 1) + ": " + stripTags(o.h) }, [
        el("span", { class: "st-odd-k", "aria-hidden": "true", text: String(k + 1) }),
        el("span", { class: "st-odd-t", html: o.h }),
        el("span", { class: "st-odd-tag", "aria-hidden": "true" }),
        el("span", { class: "st-mark", "aria-hidden": "true" })]);
      b._odd = o.odd;
      b._text = stripTags(o.h);
      b.addEventListener("click", function () { oddAnswer(b); });
      ui.tiles.push(b);
      grid.appendChild(b);
    });
    grid.addEventListener("keydown", function (e) { gridKeys(e, grid, ".st-odd-tile"); });
    s.appendChild(grid);
    ui.hint = null;
    if (G.hints < rule("hints")) {
      ui.hint = el("button", { class: "st-ghost st-hint", type: "button", html: BULB + " Show the link <small>half points</small>" });
      ui.hint.addEventListener("click", oddHint);
      s.appendChild(el("div", { class: "st-brain-tools" }, [ui.hint]));
    }
    ui.fb = el("div", { class: "st-fbslot" });
    s.appendChild(ui.fb);
    fitSoon();
    say("Round " + (i + 1) + " of " + n + ". " + like.charAt(0).toUpperCase() + like.slice(1) + " tiles belong together and one does not: " +
        ui.tiles.map(function (t, k) { return (k + 1) + ", " + t._text; }).join("; ") + ". Choose the odd one out, or press its number.");
    focusFirst(h);
    T = fuseClock(G.limit, function () { oddAnswer(null); });
  }
  function oddHint() {
    if (!G || G.locked || G.hinted || G.done || !ui.hint) return;
    G.hinted = true; G.hints += 1;
    ui.hint.disabled = true;
    var q = G.rounds[G.qi];
    ui.link.hidden = false;
    ui.link.className = "st-odd-link is-hint";
    ui.link.innerHTML = BULB + '<span>' + (q.tiles.length > 4 ? "Four" : "Three") + ' of them: <b>' + D.link[q.b].n + "</b></span>";
    sfx("pop");
    say("Hint: " + NUMS[q.tiles.length - 1] + " of them are " + stripTags(D.link[q.b].n) + ".");
  }
  function oddAnswer(btn) {
    if (!G || G.locked || G.done) return;
    G.locked = true;
    var q = G.rounds[G.qi], ok = !!btn && btn._odd, late = !btn;
    var ms = T ? T.elapsed() : 0;
    stopClock();
    var oddEl = null;
    ui.tiles.forEach(function (t, k) {
      t.disabled = true;
      if (t._odd) {
        oddEl = t;
        t.classList.add("is-odd");
        t.querySelector(".st-odd-tag").textContent = "Odd one out";
      } else t.classList.add("is-link");
      t.setAttribute("aria-label", "Tile " + (k + 1) + ": " + t._text + (t._odd ? ". The odd one out." : "."));
    });
    if (btn) markTile(btn, ok);
    if (ui.hint) ui.hint.disabled = true;
    ui.link.hidden = false;
    ui.link.className = "st-odd-link is-shown";
    ui.link.innerHTML = LINKED + '<span>What links the ' + NUMS[q.tiles.length - 1] + ': <b>' + D.link[q.b].n + "</b></span>";
    G.answers.push(ok);
    var gain = 0;
    if (ok) {
      G.right += 1; G.streak += 1;
      G.bestStreak = Math.max(G.bestStreak, G.streak);
      var quick = opts.timer && !G.hinted && ms <= G.limit / 3;
      if (quick) G.fast += 1;
      gain = ((G.hinted ? 50 : 100) + (opts.timer && !G.hinted ? Math.round(50 * Math.max(0, 1 - ms / G.limit)) : 0)) * multi();
      brainWin(oddEl, gain, G.hinted ? 3 : quick ? 8 : 6);
    } else {
      G.streak = 0;
      quake();
      brainChips(false);
    }
    paintDots(oddDots(), -1);
    sfx(ok ? "good" : "bad");
    var last = G.qi === G.rounds.length - 1;
    var odd = oddEl.querySelector(".st-odd-t").innerHTML, A = D.link[q.b].n, B = D.link[q.g].n;
    var head = ok ? pick(ODD_RIGHT) : late ? "Out of time!" : pick(ODD_WRONG);
    roundPanel(ok, head, gain, ok && G.streak >= 3 ? G.streak + " in a row! Points x" + multi() + "." : "",
      '<span class="st-fb-ans"><b>What links the other ' + NUMS[q.tiles.length - 1] + ':</b> ' + A + "</span><b>" + odd + "</b> goes with a different group: " + B + endStop(B),
      onwardText(G.qi + 1, G.rounds.length, last ? "See my result" : "Next round"),
      function () { onward(G.qi + 1, G.rounds.length, function () { if (last) oddResults(); else oddRound(G.qi + 1); }); });
    say((ok ? "Right! " : late ? "Time is up. " : "Not that one. ") + stripTags(odd) + " is the odd one out. The other " + NUMS[q.tiles.length - 1] + ": " +
        stripTags(A) + ". " + stripTags(odd) + " goes with: " + stripTags(B) + ".");
  }
  function oddResults() {
    var n = G.rounds.length, pct = G.right / n;
    var stars = askCap(G.right === n && G.hints <= 1 ? 3 : G.right >= n * 0.75 ? 2 : 1);
    var medals = [];
    if (G.right === n && !G.hints) medals.push(["sweep", "#16A34A", "Logic legend", "Every odd one out, no hints"]);
    if (G.bestStreak >= 5) medals.push(["fire", "#EA580C", "Hot streak", plural(G.bestStreak, "round") + " in a row"]);
    if (G.fast >= 4) medals.push(["bolt", "#7C3AED", "Quick thinker", plural(G.fast, "fast answer")]);
    var missed = [];
    G.rounds.forEach(function (q, i) {
      if (G.answers[i]) return;
      var t = q.tiles.filter(function (x) { return x.odd; })[0];
      missed.push(t.h + ' <span class="st-res-ans">goes with ' + D.link[q.g].n + ", not " + D.link[q.b].n + "</span>");
    });
    brainResults({
      stars: stars, pts: G.pts, pct: pct,
      title: stars === 3 ? "Logic legend" : stars === 2 ? "Sharp thinking" : "A good start: play again to spot them all",
      mood: stars === 3 ? "proud" : stars === 2 ? "cheer" : "happy", wear: stars === 3 ? ["crown"] : null,
      rows: [[art("odd"), "Odd ones out found", G.right + " of " + n + (G.hints ? ", " + plural(G.hints, "hint") : ""), fmt(G.pts)]],
      medals: medals,
      extra: missed.length ? reviewList("The odd ones that got past you", missed) : null,
      summary: G.right + " of " + n + " odd ones out found."
    });
  }

  /* ======================================================== MEMORY FLASH */
  function flashStudy(n) { return Math.round((3000 + n * 1200) * rule("time")); }
  function flashTotal() { return D.flash.l.reduce(function (a, b) { return a + b; }, 0); }
  function flashSplash() {
    brainSplash("flash", "Study the " + pn(0) + " cards, then find each one from its clue once they turn over" +
      (opts.timer ? " when the fuse burns out." : "."),
      function () { flashLevel(0); });
  }
  function flashDots(now) {
    var list = [];
    for (var i = 0; i < flashTotal(); i++) list.push(i < G.answers.length ? (G.answers[i] ? 1 : 0) : -1);
    paintDots(list, now);
  }
  function fcardLabel(c) {
    var n = "Card " + (c.i + 1);
    if (c.done) return n + ": " + c.text + ", found";
    return c.up ? n + ": " + c.text : n + ", face down";
  }
  function fcardUp(c, up) {
    c.up = up;
    c.el.classList.toggle("is-up", up);
    c.el.setAttribute("aria-label", fcardLabel(c));
  }
  function flashLevel(L) {
    if (!G) return;
    G.stage = L; G.locked = true; G.phase = "study";
    var n = D.flash.l[L], ms = flashStudy(n);
    var FP = D.flash.p, ks = shuffle(FP.map(function (p, k) { return k; })).slice(0, n);
    label("Memory Flash", "Round " + (L + 1) + " of " + D.flash.l.length);
    ui.progN.textContent = (L + 1) + " / " + D.flash.l.length;
    ui.progChip.hidden = false;
    flashDots(G.answers.length);
    brainChips(false);
    var s = screen("st-flash");
    s.appendChild(el("div", { class: "st-flash-banner", "aria-hidden": "true" }, [
      el("span", { class: "st-flash-lv", text: "Round " + (L + 1) }), el("b", { text: n + " cards" })]));
    ui.ask = el("div", { class: "st-flash-ask" }, [
      el("h2", { class: "st-brain-q", tabindex: "-1", text: "Remember where each card is" }),
      el("p", { class: "st-flash-sub", text: opts.timer ? "They turn over when the fuse burns out." : "Press Hide the cards when you are ready." })]);
    s.appendChild(ui.ask);
    s.appendChild(fuseBar(ms, "to study the cards"));
    var grid = el("div", { class: "st-flash-grid", "data-n": String(n), role: "group", "aria-label": "Cards" });
    G.cards = ks.map(function (k, i) {
      var c = { k: k, i: i, up: true, done: false, text: stripTags(FP[k].a) };
      c.el = el("button", { class: "st-fcard is-up", type: "button", style: "--i:" + i, "aria-label": fcardLabel(c) }, [
        el("span", { class: "st-fcard-in" }, [
          el("span", { class: "st-fcard-back", "aria-hidden": "true", html: BOLT }),
          el("span", { class: "st-fcard-front", "aria-hidden": "true" }, [el("span", { class: "st-fcard-t", html: FP[k].a })])]),
        el("span", { class: "st-fcard-k", "aria-hidden": "true", text: String(i + 1) }),
        el("span", { class: "st-mark", "aria-hidden": "true" })]);
      c.el.addEventListener("click", function () { flashTap(c); });
      grid.appendChild(c.el);
      return c;
    });
    grid.addEventListener("keydown", function (e) { gridKeys(e, grid, ".st-fcard"); });
    s.appendChild(grid);
    ui.ready = el("button", { class: "st-go st-flash-ready", type: "button", html: ico("i-eye") + (opts.timer ? " I'm ready" : " Hide the cards") });
    ui.ready.addEventListener("click", flashHide);
    s.appendChild(el("div", { class: "st-brain-tools" }, [ui.ready]));
    ui.fb = el("div", { class: "st-fbslot" });
    s.appendChild(ui.fb);
    fitSoon();
    sfx("board");
    say("Round " + (L + 1) + " of " + D.flash.l.length + ". Remember these " + n + " cards: " +
        G.cards.map(function (c) { return (c.i + 1) + ", " + c.text; }).join("; ") + ".");
    focusFirst(ui.ask.querySelector("h2"));
    T = fuseClock(ms, flashHide);
  }
  function flashHide() {
    if (!G || G.phase !== "study") return;
    stopClock();
    G.phase = "turning";
    if (ui.ready && ui.ready.parentNode) ui.ready.parentNode.removeChild(ui.ready);
    if (ui.fuse) ui.fuse.hidden = true;
    if (!calm()) {
      var veil = el("span", { class: "st-flash-veil", "aria-hidden": "true" });
      ui.screen.appendChild(veil);
      setTimeout(function () { if (veil.parentNode) veil.parentNode.removeChild(veil); }, 700);
    }
    sfx("flip");
    G.cards.forEach(function (c, i) {
      after(calm() ? 0 : i * 90, function () { fcardUp(c, false); });
    });
    ui.tiles = G.cards.map(function (c) { return c.el; });
    after(calm() ? 50 : 520 + G.cards.length * 90, function () { G.phase = "recall"; G.ai = 0; G.ask = shuffle(G.cards.map(function (c) { return c.k; })); flashAsk(); });
  }
  function flashAsk() {
    if (!G) return;
    var k = G.ask[G.ai];
    G.tries = 0; G.locked = false;
    ui.ask.className = "st-flash-ask is-asking";
    ui.ask.innerHTML = "";
    var clue = D.flash.p[k].b;
    var h = el("h2", { class: "st-brain-q", tabindex: "-1", text: D.flash.q });
    ui.ask.appendChild(el("p", { class: "st-flash-count", text: "Clue " + (G.ai + 1) + " of " + G.ask.length }));
    ui.ask.appendChild(h);
    ui.ask.appendChild(el("p", { class: "st-flash-meaning" }, [el("span", { class: "st-flash-tag", text: D.pn[1] }), el("span", { html: clue })]));
    flashDots(G.answers.length);
    say(D.flash.q + " " + D.pn[1] + ": " + stripTags(clue) + ". Choose a card, or press its number.");
    focusFirst(h);
  }
  function flashTap(c) {
    if (!G || G.phase !== "recall" || G.locked || c.done || G.done) return;
    var k = G.ask[G.ai];
    G.locked = true;
    if (c.k === k) {
      var first = G.tries === 0;
      c.done = true;
      c.el.disabled = true;
      fcardUp(c, true);
      c.el.classList.add("is-found");
      markTile(c.el, true);
      G.answers.push(first);
      var gain;
      if (first) {
        G.right += 1; G.firsts += 1; G.streak += 1;
        G.bestStreak = Math.max(G.bestStreak, G.streak);
        gain = 100 * multi();
      } else gain = 50;
      brainWin(c.el, gain, first ? 6 : 2);
      sfx("good");
      say("Right! Card " + (c.i + 1) + " is " + c.text + ". Plus " + gain + " points.");
      after(calm() ? 700 : 1000, flashNext);
      return;
    }
    G.misses += 1; G.tries += 1; G.streak = 0;
    brainChips(false);
    fcardUp(c, true);
    c.el.classList.add("is-miss");
    sfx("bad");
    quake();
    if (G.tries < 2) {
      say("Not that one: card " + (c.i + 1) + " is " + c.text + ". Try once more.");
      after(1100, function () { c.el.classList.remove("is-miss"); fcardUp(c, false); G.locked = false; });
      return;
    }
    G.answers.push(false);
    var right = G.cards.filter(function (x) { return x.k === k; })[0];
    say("Not that one: card " + (c.i + 1) + " is " + c.text + ". The answer was card " + (right.i + 1) + ": " + right.text + ".");
    after(900, function () {
      c.el.classList.remove("is-miss");
      fcardUp(c, false);
      right.done = true;
      right.el.disabled = true;
      fcardUp(right, true);
      right.el.classList.add("is-shown");
      after(calm() ? 900 : 1500, flashNext);
    });
  }
  function flashNext() {
    if (!G) return;
    G.ai += 1;
    if (G.ai < G.ask.length) { flashAsk(); return; }
    G.locked = true; G.phase = "done";
    flashDots(-1);
    var last = G.stage === D.flash.l.length - 1;
    var got = G.answers.slice(G.answers.length - G.ask.length).filter(Boolean).length;
    var bonus = got === G.ask.length ? 50 * G.ask.length : 0;
    sfx("level");
    if (bonus) brainWin(ui.ask, bonus, 8);
    ui.ask.className = "st-flash-ask is-clear";
    ui.ask.innerHTML = "";
    ui.ask.appendChild(el("h2", { class: "st-brain-q", tabindex: "-1", text: "Round " + (G.stage + 1) + " cleared!" }));
    ui.ask.appendChild(el("p", { class: "st-flash-sub", text: got + " of " + G.ask.length + " found first time" + (bonus ? ": a perfect round, plus " + bonus + " points." : ".") }));
    var next = el("button", { class: "st-go", type: "button", html: onwardText(G.stage + 1, D.flash.l.length, last ? "See my result" : "Round " + (G.stage + 2) + ": " + D.flash.l[G.stage + 1] + " cards") + " " + ico("i-arrow-right") });
    next.addEventListener("click", function () { if (!next.disabled) { next.disabled = true; onward(G.stage + 1, D.flash.l.length, function () { if (last) flashResults(); else flashLevel(G.stage + 1); }); } });
    ui.ask.appendChild(next);
    say("Round " + (G.stage + 1) + " cleared. " + got + " of " + G.ask.length + " found first time.");
    setTimeout(function () { next.focus({ preventScroll: false }); }, calm() ? 0 : 350);
  }
  function flashResults() {
    var n = flashTotal(), pct = G.firsts / n;
    var stars = askCap(G.misses <= (n > 15 ? 2 : 1) ? 3 : G.misses <= Math.round(n * 0.3) ? 2 : 1);
    var medals = [];
    if (!G.misses) medals.push(["cards", "#0891B2", "Photographic memory", "Every card first time"]);
    if (G.bestStreak >= 6) medals.push(["fire", "#EA580C", "Hot streak", plural(G.bestStreak, "card") + " in a row"]);
    brainResults({
      stars: stars, pts: G.pts, pct: pct,
      title: stars === 3 ? "Memory master" : stars === 2 ? "Sharp memory" : "A good start: play again to remember more",
      mood: stars === 3 ? "proud" : stars === 2 ? "cheer" : "happy", wear: stars === 3 ? ["crown"] : null,
      rows: [[art("flash"), "Found first time", G.firsts + " of " + n + ", " + misses(G.misses), fmt(G.pts)]],
      medals: medals,
      extra: reviewList("The cards and their clues", D.flash.p.map(function (p) { return '<span class="st-res-a">' + p.a + "</span> " + p.b; })),
      summary: G.firsts + " of " + n + " cards found first time, with " + misses(G.misses) + "."
    });
  }

  /* ========================================================= FACT OR FIB */
  var FIB_RIGHT = ["Fib spotted!", "Busted!", "Not fooled!", "Lie detector!"];
  function fibRuns(deck) {
    var most = 1, run = 1;
    for (var i = 1; i < deck.length; i++) { run = deck[i].t === deck[i - 1].t ? run + 1 : 1; most = Math.max(most, run); }
    return most;
  }
  function fibSplit() {
    var fibs = D.fib.filter(function (f) { return !f.t; }), facts = D.fib.filter(function (f) { return f.t; });
    var a = Math.min(fibs.length, rule("fibs")), b = Math.min(facts.length, rule("n") - a);
    return { fibs: fibs, facts: facts, a: a, b: b };
  }
  function fibCount() { var f = fibSplit(); return f.a + f.b; }
  function fibDeal() {
    var f = fibSplit(), fibs = shuffle(f.fibs).slice(0, f.a), facts = shuffle(f.facts).slice(0, f.b);
    var deck = shuffle(fibs.concat(facts));
    for (var k = 0; k < 60 && fibRuns(deck) > 3; k++) deck = shuffle(deck);
    return deck;
  }
  function fibSplash() {
    brainSplash("fib", "Swipe right for fact and left for fib, or use the buttons or arrow keys, for each of " +
      fibCount() + " statements" + (opts.timer ? " before its fuse burns out." : "."),
      function () { G.deck = fibDeal(); fibCard(0); });
  }
  function fibDots(now) { paintDots(G.deck.map(function (f, i) { return i < G.answers.length ? (G.answers[i] ? 1 : 0) : -1; }), now); }
  function fibCard(i) {
    if (!G) return;
    G.qi = i; G.locked = false;
    var f = G.deck[i], n = G.deck.length;
    G.limit = limitFor(rule("secs"), stripTags(f.s), 80);
    label("Fact or Fib", "Statement " + (i + 1) + " of " + n);
    ui.progN.textContent = (i + 1) + " / " + n;
    ui.progChip.hidden = false;
    fibDots(i);
    brainChips(false);
    var s = screen("st-fib");
    s.appendChild(el("p", { class: "st-brain-round", text: "Statement " + (i + 1) + " of " + n }));
    s.appendChild(fuseBar(G.limit, "to decide"));
    var card = el("div", { class: "st-fib-card", tabindex: "-1", role: "group", "aria-label": "Statement " + (i + 1) + " of " + n }, [
      el("span", { class: "st-fib-stamp is-fact", "aria-hidden": "true", text: "Fact" }),
      el("span", { class: "st-fib-stamp is-fib", "aria-hidden": "true", text: "Fib" }),
      el("p", { class: "st-fib-t", html: f.s })]);
    ui.card = card;
    s.appendChild(el("div", { class: "st-fib-deck" }, [el("span", { class: "st-fib-under", "aria-hidden": "true" }), card]));
    ui.fibNo = el("button", { class: "st-fib-btn is-fib", type: "button", "aria-label": "Fib: it is not true. Left arrow key" }, [
      el("span", { class: "st-fib-ico", html: CROSS }), el("b", { text: "Fib" }), el("span", { class: "st-mark", "aria-hidden": "true" })]);
    ui.fibYes = el("button", { class: "st-fib-btn is-fact", type: "button", "aria-label": "Fact: it is true. Right arrow key" }, [
      el("b", { text: "Fact" }), el("span", { class: "st-fib-ico", html: TICK }), el("span", { class: "st-mark", "aria-hidden": "true" })]);
    ui.fibNo.addEventListener("click", function () { fibAnswer(false, false); });
    ui.fibYes.addEventListener("click", function () { fibAnswer(true, false); });
    s.appendChild(el("div", { class: "st-fib-btns" }, [ui.fibNo, el("span", { class: "st-fib-keys", "aria-hidden": "true", text: "or swipe the card" }), ui.fibYes]));
    ui.fb = el("div", { class: "st-fbslot" });
    s.appendChild(ui.fb);
    fibDrag(card);
    fitSoon();
    say("Statement " + (i + 1) + " of " + n + ": " + stripTags(f.s) + " Fact or fib?");
    focusFirst(card);
    T = fuseClock(G.limit, function () { fibAnswer(null, false); });
  }
  /* Drag the card: right for fact, left for fib. Short drags spring back. */
  function fibDrag(card) {
    var id = null, x0 = 0, dx = 0, w = 1;
    card.addEventListener("pointerdown", function (e) {
      if (!G || G.locked || (e.pointerType === "mouse" && e.button !== 0)) return;
      id = e.pointerId; x0 = e.clientX; dx = 0; w = card.offsetWidth || 1;
      try { card.setPointerCapture(id); } catch (err) { /* not every pointer can be captured */ }
      card.classList.add("is-drag");
    });
    card.addEventListener("pointermove", function (e) {
      if (e.pointerId !== id) return;
      dx = e.clientX - x0;
      card.style.setProperty("--dx", dx + "px");
      card.style.setProperty("--r", Math.max(-1, Math.min(1, dx / (w * 0.4))).toFixed(3));
    });
    function end(e) {
      if (e.pointerId !== id) return;
      id = null;
      card.classList.remove("is-drag");
      card.style.setProperty("--dx", "0px");
      card.style.setProperty("--r", "0");
      if (Math.abs(dx) > Math.min(110, w * 0.28) && G && !G.locked) fibAnswer(dx > 0, true);
    }
    card.addEventListener("pointerup", end);
    card.addEventListener("pointercancel", end);
  }
  function fibAnswer(says, swiped) {
    if (!G || G.locked || G.done || !G.deck) return;
    G.locked = true;
    var f = G.deck[G.qi], late = says === null, truth = !!f.t, ok = !late && says === truth;
    var ms = T ? T.elapsed() : 0;
    stopClock();
    ui.fibNo.disabled = true; ui.fibYes.disabled = true;
    ui.card.classList.add(truth ? "show-fact" : "show-fib", ok ? "is-ok" : "is-bad");
    if (!late && !swiped) markTile(says ? ui.fibYes : ui.fibNo, ok);
    sfx("stamp");
    G.answers.push(ok);
    var gain = 0;
    if (ok) {
      G.right += 1; G.streak += 1;
      G.bestStreak = Math.max(G.bestStreak, G.streak);
      if (!truth) G.caught += 1;
      var quick = opts.timer && ms <= G.limit / 3;
      if (quick) G.fast += 1;
      gain = (100 + (opts.timer ? Math.round(50 * Math.max(0, 1 - ms / G.limit)) : 0)) * multi();
      brainWin(ui.card, gain, quick ? 7 : 5);
    } else {
      G.streak = 0;
      quake();
      brainChips(false);
    }
    fibDots(-1);
    setTimeout(function () { sfx(ok ? "good" : "bad"); }, 120);
    var last = G.qi === G.deck.length - 1;
    var go = function () { onward(G.qi + 1, G.deck.length, function () { if (last) fibResults(); else fibCard(G.qi + 1); }); };
    if (ok && truth) {
      say("Right, it is a fact. Plus " + gain + " points.");
      after(calm() ? 900 : 1150, function () {
        if (!calm()) ui.card.classList.add("is-gone");
        after(calm() ? 0 : 260, go);
      });
      return;
    }
    var head = ok ? pick(FIB_RIGHT) : late ? "Out of time!" : truth ? "That one is a fact" : "That one is a fib";
    var html = truth ? "<b>It is true:</b> " + f.s :
      '<span class="st-fb-ans"><b>The fib:</b> ' + f.s + "</span>" + (f.x ? "<b>The truth:</b> " + f.x : "");
    roundPanel(ok, head, gain, ok && G.streak >= 3 ? G.streak + " in a row! Points x" + multi() + "." : "", html,
      onwardText(G.qi + 1, G.deck.length, last ? "See my result" : "Next statement"), go);
    say((ok ? "Right, it is a fib. " : late ? "Time is up. " : "Not quite. ") + (truth ? "It is a fact: " + stripTags(f.s) :
        "It is a fib. " + (f.x ? "The truth: " + stripTags(f.x) : "")));
  }
  function fibResults() {
    var n = G.deck.length, pct = G.right / n;
    var fibs = G.deck.filter(function (f) { return !f.t; }).length;
    var stars = askCap(G.right === n || (n > 13 && G.right === n - 1) ? 3 : G.right >= n * 0.75 ? 2 : 1);
    var medals = [];
    if (G.caught === fibs) medals.push(["sweep", "#16A34A", "Lie detector", "Every fib caught"]);
    if (G.bestStreak >= 6) medals.push(["fire", "#EA580C", "Hot streak", plural(G.bestStreak, "answer") + " in a row"]);
    if (G.fast >= 6) medals.push(["bolt", "#7C3AED", "Speed reader", plural(G.fast, "fast answer")]);
    var missed = [];
    G.deck.forEach(function (f, i) {
      if (G.answers[i]) return;
      missed.push(f.s + ' <span class="st-res-ans">' + (f.t ? "This is a fact." : "A fib. " + (f.x ? "The truth: " + f.x : "")) + "</span>");
    });
    brainResults({
      stars: stars, pts: G.pts, pct: pct,
      title: stars === 3 ? "Fact checker supreme" : stars === 2 ? "Sharp judge" : "A good start: play again to catch every fib",
      mood: stars === 3 ? "proud" : stars === 2 ? "cheer" : "happy", wear: stars === 3 ? ["crown"] : null,
      rows: [[art("fib"), "Right calls", G.right + " of " + n + ", " + G.caught + " of " + fibs + " fibs caught", fmt(G.pts)]],
      medals: medals,
      extra: missed.length ? reviewList("The ones to look at again", missed) : null,
      summary: G.right + " of " + n + " right, with " + G.caught + " of " + fibs + " fibs caught."
    });
  }
  /* ============================================================ CITY RUN */
  /* A robot cat skates along the tracks of a neon cyber city: Neon Station,
     Ramen Row, Arcade Alley and the Hyper Tunnel, five questions in each.
     Each question is a row of neon gates across the tracks with an answer
     over each one: steer onto the right track, or tap an answer to sprint
     to it for bonus points. Between questions the cat dodges metro cars,
     holograms, crates and cones and picks up diamonds. static/js/cityrun.js
     draws the city; what is right is decided here. */
  var RUN_HIT = { puddle: 10, cone: 30, barrier: 30, crate: 30, holo: 30, metro: 30, works: 0 };
  // each track's neon, and the dark ink that sits on it
  var RUN_COL = [["#22D3EE", "#083344"], ["#FBBF24", "#422006"], ["#F472B6", "#500724"]];
  var RUN_RIGHT = ["Correct!", "Spot on!", "Brilliant!", "Nailed it!", "Top speed!", "Yes!"];
  var RUN_WRONG = ["Not quite", "Wrong lane", "Not this time"];
  var RUN_TIPS = ["Swipe up, or press the up arrow or space, to jump cones, crates and barriers.",
                  "Change tracks to pass metro cars and holograms, which are too tall to jump.",
                  "Tap an answer to sprint to its gate and win bonus points.",
                  "Every diamond you pick up is worth 10 points.",
                  "Three right in a row doubles your points, and six trebles them.",
                  "Bumping into anything costs you 30 points."];
  var RUN_ARROW = [
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M14.5 5.5 8 12l6.5 6.5" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5.5 14.5 12 8l6.5 6.5" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9.5 5.5 16 12l-6.5 6.5" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'];
  var RUN_PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="6" y="5" width="4" height="14" rx="1.4" fill="currentColor"/><rect x="14" y="5" width="4" height="14" rx="1.4" fill="currentColor"/></svg>';
  var RUN_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M8 5.5v13l11-6.5Z" fill="currentColor"/></svg>';

  /* The robot cat, from the page's template, with ids of its own. */
  function robocat(mood) {
    var tpl = document.getElementById("st-robocat");
    if (!tpl) return null;
    var svg = (tpl.content ? tpl.content.firstElementChild : tpl.firstElementChild).cloneNode(true);
    pxSeq += 1;
    var map = {};
    Array.prototype.forEach.call(svg.querySelectorAll("[id]"), function (n) { map[n.id] = n.id + "-k" + pxSeq; n.id = map[n.id]; });
    Array.prototype.forEach.call(svg.querySelectorAll("[fill^='url(#']"), function (n) {
      var m = /^url\(#([^)]+)\)$/.exec(n.getAttribute("fill"));
      if (m && map[m[1]]) n.setAttribute("fill", "url(#" + map[m[1]] + ")");
    });
    svg.setAttribute("class", "rc is-" + (mood || "idle"));
    svg.setAttribute("aria-hidden", "true");
    return svg;
  }

  /* Twenty questions from the lesson: the quiz's, This or That's, Memory
     Flash's pairs and Fact or Fib's statements, with no three of a kind in
     a row. Each gets its lanes: three answers fill the road; with two, the
     middle lane is closed for road works. Fib is always on the left and
     fact on the right, as in Fact or Fib. */
  function runDeal() {
    var R = D.run, most = {}, out = [];
    R.mix.forEach(function (m) { most[m[0]] = m[1]; });
    shuffle(R.c.slice()).slice(0, most.c).forEach(function (q) {
      out.push({ k: "c", q: q.q, code: q.c, x: q.x, o: [q.o[0]].concat(shuffle(q.o.slice(1)).slice(0, 2)) });
    });
    shuffle(R.p.slice()).slice(0, most.p).forEach(function (q) {
      out.push({ k: "p", q: q.q, code: q.c, x: q.x, o: [q.o[0], q.o[1]] });
    });
    var pairs = D.flash.p, idx = pairs.map(function (p, i) { return i; });
    shuffle(idx.slice()).slice(0, Math.min(most.m, pairs.length)).forEach(function (i) {
      var other = shuffle(idx.filter(function (j) { return j !== i; })).slice(0, 2);
      out.push({ k: "m", q: pairs[i].b, o: [pairs[i].a, pairs[other[0]].a, pairs[other[1]].a] });
    });
    var need = R.n - out.length;
    var fibs = shuffle(D.fib.filter(function (f) { return !f.t; })), facts = shuffle(D.fib.filter(function (f) { return f.t; }));
    var nf = Math.min(fibs.length, Math.ceil(need / 2)), nt = Math.min(facts.length, need - nf);
    nf = Math.min(fibs.length, need - nt);
    fibs.slice(0, nf).concat(facts.slice(0, nt)).forEach(function (f) { out.push({ k: "f", q: f.s, truth: !!f.t, x: f.x }); });
    for (var k = 0; k < 120; k++) {
      out = shuffle(out);
      var three = false;
      for (var i = 2; i < out.length; i++) if (out[i].k === out[i - 1].k && out[i].k === out[i - 2].k) three = true;
      if (!three && !(out[0].code)) break;
    }
    out.forEach(function (q) {
      if (q.k === "f") { q.lanes = [{ i: "fib" }, null, { i: "fact" }]; q.right = q.truth ? 2 : 0; return; }
      var order = shuffle(q.o.map(function (o, j) { return j; }));
      if (order.length === 2) { q.lanes = [{ i: order[0] }, null, { i: order[1] }]; q.right = order[0] === 0 ? 0 : 2; }
      else { q.lanes = order.map(function (j) { return { i: j }; }); q.right = order.indexOf(0); }
    });
    return out;
  }
  function runLetter(q, l) { return q.k === "f" ? (l === 0 ? "Fib" : "Fact") : !q.lanes[1] ? (l === 0 ? "A" : "B") : "ABC".charAt(l); }
  function runColour(q, l) {
    if (q.k === "f") return l === 0 ? ["#F87171", "#450A0A"] : ["#4ADE80", "#052E16"];
    return RUN_COL[q.lanes[1] ? l : l === 0 ? 0 : 2];
  }
  /* What the gates' banners say, for cityrun.js. */
  function runLanes(q) {
    return [0, 1, 2].map(function (l) {
      if (!q.lanes[l]) return null;
      var c = runColour(q, l);
      if (q.k === "f") return { t: "", icon: l === 0 ? "cross" : "tick", s: l === 0 ? "Fib" : "Fact", c: c[0], ink: c[1] };
      return { t: runLetter(q, l), s: stripTags(q.o[q.lanes[l].i]), c: c[0], ink: c[1] };
    });
  }
  /* Seconds to read a question before its gate: more for longer text and for code. */
  function runRead(q) {
    var chars = stripTags(q.q).length + (q.k === "f" ? 12 : q.o.reduce(function (n, o) { return n + stripTags(o).length; }, 0));
    var lines = q.code ? q.code.split("\n").length : 0;
    return levelRead(Math.max(8, Math.min(20, 5.5 + 0.055 * chars + 1.5 * lines)), chars, lines);
  }

  function runSplash() {
    label("City Run", "Cyber City Dash");
    ui.dots.innerHTML = "";
    ui.progChip.hidden = true;
    runChips();
    var s = screen("st-splash st-run-splash");
    s.appendChild(el("span", { class: "st-splash-tag st-run-badge", text: "Cyber City Dash" }));
    // the run's picture from the lobby, or the cat on its own
    var shot = lobby.querySelector(".st-run-shot"), hero = el("div", { class: "st-run-hero", "aria-hidden": "true" });
    if (shot) { var pic = shot.cloneNode(true); pic.setAttribute("loading", "eager"); hero.appendChild(pic); }
    else { var cat = robocat("idle"); if (cat) hero.appendChild(cat); }
    s.appendChild(hero);
    s.appendChild(el("h2", { tabindex: "-1", text: "City Run" }));
    var sub = "Skate through the gate with the right answer to each of " + D.run.n + " questions" + (opts.timer ? "." : ", with no clock.");
    s.appendChild(el("p", { text: sub }));
    var how = el("ul", { class: "st-run-how" });
    [[RUN_ARROW[0] + RUN_ARROW[2], "Steer", "swipe, or the left and right arrow keys"],
     [RUN_ARROW[1], "Jump", "swipe up, or the up arrow or space"],
     ['<b class="st-run-k">1</b><b class="st-run-k">2</b><b class="st-run-k">3</b>', "Answer", "tap an answer, or press its number, to sprint to its gate"]].forEach(function (r) {
      how.appendChild(el("li", {}, [el("span", { class: "st-run-how-ico", "aria-hidden": "true", html: r[0] }), el("b", { text: r[1] + ": " }), document.createTextNode(r[2])]));
    });
    s.appendChild(how);
    if (calm()) s.appendChild(el("p", { class: "st-run-calm", text: "Your device asks for less motion, so the cat skates more gently and nothing shakes." }));
    s.appendChild(el("p", { class: "st-brain-prize", html: '<span class="st-brain-prize-g" aria-hidden="true">' + GEM + GEM + GEM + "</span>Win up to three diamonds" }));
    var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Start running" });
    go.addEventListener("click", runStart);
    s.appendChild(go);
    sfx("board");
    say("City Run. " + sub);
    focusFirst(go);
  }

  function runStart() {
    if (!window.MskCityRun) return;
    G.qs = runDeal();
    G.qi = -1; G.cur = null; G.lost = 0; G.hits = 0; G.picked = 0; G.pts = 0; G.lastCoin = 0;
    var s = screen("st-run");
    stage.classList.add("is-running");
    ui.runKick = el("p", { class: "st-run-kick" });
    ui.runSecs = el("span", { class: "st-run-secs", "aria-hidden": "true" });
    ui.runQ = el("div", { class: "st-run-q" });
    ui.runFuse = el("div", { class: "st-run-fuse", "aria-hidden": "true" }, [el("span", { class: "st-run-fuse-fill" })]);
    ui.runCard = el("div", { class: "st-run-card" }, [el("div", { class: "st-run-cardtop" }, [ui.runKick, ui.runSecs]), ui.runQ, ui.runFuse]);
    ui.runCanvas = el("canvas", { class: "st-run-canvas", "aria-hidden": "true" });
    ui.runRoute = runRoute();
    ui.runPause = el("button", { class: "st-run-pause", type: "button", "aria-label": "Pause the run. Key P", html: RUN_PAUSE });
    ui.runPause.addEventListener("click", function () { runPause(!G.world.paused()); });
    ui.runLayer = el("div", { class: "st-run-layer", "aria-hidden": "true" });
    ui.runFb = el("div", { class: "st-run-fb" });
    ui.runView = el("div", { class: "st-run-view" }, [ui.runCanvas, ui.runRoute, ui.runPause, ui.runLayer, ui.runFb]);
    ui.runOpts = el("div", { class: "st-run-opts" });
    s.appendChild(ui.runCard);
    s.appendChild(ui.runView);
    s.appendChild(ui.runOpts);
    runSwipe(ui.runView);
    G.world = window.MskCityRun.world(ui.runCanvas, {
      gates: G.qs.map(function (q) { return { lanes: runLanes(q), read: runRead(q) }; }),
      timer: opts.timer, calm: calm(), pace: paceNow(), tough: rule("tough"),
      onRead: function (i) { if (G && G.world) runQuestion(i); },
      onGate: function (i, lane) { return runGate(i, lane); },
      onHit: function (kind) { return runHit(kind); },
      onGem: function () { runGem(); },
      onDistrict: function (k) { runDistrict(k); },
      onFinish: function () { runFinish(); },
      onAutoPause: function () { if (G && G.world && !G.done) runPause(true); },
      sound: function (name) { sfx(name); }
    });
    runIdle(0, true);
    runTick(G);
    // three, two, one, go
    var c = el("div", { class: "st-count st-run-count" });
    ui.runLayer.appendChild(c);
    var n = 3, game = G;
    (function tick() {
      if (G !== game) return;
      if (n === 0) {
        c.textContent = "Go!";
        c.classList.remove("is-pop"); void c.offsetWidth; c.classList.add("is-pop");
        sfx("go");
        G.world.start();
        setTimeout(function () { if (c.parentNode) c.parentNode.removeChild(c); }, 600);
        return;
      }
      c.textContent = String(n);
      c.classList.remove("is-pop"); void c.offsetWidth; c.classList.add("is-pop");
      sfx("count");
      n -= 1;
      setTimeout(tick, 700);
    })();
    say("Get ready. 3, 2, 1, go!");
    focusFirst(ui.runView);
    ui.runView.setAttribute("tabindex", "-1");
  }

  /* The four districts along a line, with the cat's progress. */
  function runRoute() {
    var box = el("div", { class: "st-run-route", "aria-hidden": "true" });
    ui.runFill = el("b", { class: "st-run-route-fill" });
    box.appendChild(el("i", { class: "st-run-route-line" }, [ui.runFill]));
    D.run.d.forEach(function (name, k) { box.appendChild(el("span", { class: "st-run-stop", style: "left:" + (k * 25 + 12.5) + "%", text: name })); });
    ui.runMark = el("span", { class: "st-run-mark", html: GEM });
    box.appendChild(ui.runMark);
    return box;
  }
  function runRoutePaint() {
    var p = Math.min(1, G.answers.length / G.qs.length);
    ui.runFill.style.width = (p * 100) + "%";
    ui.runMark.style.left = (p * 100) + "%";
  }

  /* The chips: points straight away, since diamonds land all the time. */
  function runChips() {
    ui.ptsN.textContent = fmt(G.pts + G.askPts);
    ui.ptsChip.setAttribute("aria-label", fmt(G.pts + G.askPts) + " points");
    var m = multi();
    ui.streak.hidden = G.streak < 2;
    ui.streakN.textContent = String(G.streak);
    ui.streak.classList.toggle("is-hot", G.streak >= 3);
    ui.multi.hidden = m < 2;
    ui.multi.textContent = "x" + m;
    ui.streak.setAttribute("aria-label", "Streak " + G.streak + (m > 1 ? ", points times " + m : ""));
  }

  /* Between questions: what is coming, a tip, and the steering buttons. */
  function runIdle(next, first) {
    if (!G || G.done) return;
    G.cur = null;
    var n = G.qs.length, k = Math.min(3, Math.floor(next / 5));
    ui.runCard.classList.remove("is-q");
    ui.runKick.textContent = first ? "Get ready" : next < n ? D.run.d[k] : D.run.d[3];
    ui.runSecs.textContent = "";
    ui.runQ.innerHTML = "";
    ui.runQ.appendChild(el("p", { class: "st-run-idle", text: next < n ? "Question " + (next + 1) + " of " + n + " is coming up." : "Last stretch: race to the finish line!" }));
    ui.runQ.appendChild(el("p", { class: "st-run-tip", text: RUN_TIPS[next % RUN_TIPS.length] }));
    ui.runFuse.style.setProperty("--p", "0");
    ui.runFuse.classList.remove("is-low");
    runControls();
  }
  function runControls() {
    ui.runBtns = null;
    ui.runOpts.innerHTML = "";
    ui.runOpts.className = "st-run-opts is-pad";
    [[RUN_ARROW[0], "Left", "Move left. Left arrow key", -1], [RUN_ARROW[1], "Jump", "Jump. Up arrow or space", 0], [RUN_ARROW[2], "Right", "Move right. Right arrow key", 1]].forEach(function (c) {
      var b = el("button", { class: "st-run-padbtn", type: "button", "aria-label": c[2] }, [el("span", { html: c[0] }), el("b", { text: c[1] })]);
      b.addEventListener("click", function () { if (!G || !G.world) return; if (c[3]) G.world.steer(c[3]); else G.world.jump(); });
      ui.runOpts.appendChild(b);
    });
  }

  /* A question: its text in the card and its answers in the lanes' colours. */
  function runQuestion(i) {
    if (!G || G.done) return;
    var q = G.qs[i], n = G.qs.length;
    G.qi = i; G.cur = q; G.locked = false; G.quick = false; G.here = -1; G.lastSecs = -1;
    label("City Run", D.run.d[Math.min(3, Math.floor(i / 5))] + ": question " + (i + 1) + " of " + n);
    ui.progN.textContent = (i + 1) + " / " + n;
    ui.progChip.hidden = false;
    ui.runCard.classList.add("is-q");
    var kind = q.k === "f" ? "Fact or fib?" : q.k === "m" ? stripTags(D.flash.q) : q.k === "p" ? "This or That" : "Pick a lane";
    ui.runKick.textContent = "Question " + (i + 1) + " · " + kind;
    ui.runQ.innerHTML = "";
    if (q.k === "m") ui.runQ.appendChild(el("span", { class: "st-run-cluetag", text: D.pn[1] }));
    ui.runQ.appendChild(el("p", { class: "st-run-qt", html: q.q }));
    if (q.code) ui.runQ.appendChild(codeBox(q.code));
    runOptions(q);
    fitWords(ui.runQ, ".st-run-qt", 0.8);
    var spoken = [0, 1, 2].filter(function (l) { return q.lanes[l]; }).map(function (l) {
      return (q.k === "f" ? runLetter(q, l) : "Answer " + runLetter(q, l)) + ", " + (l === 0 ? "left" : l === 1 ? "middle" : "right") + " lane" +
        (q.k === "f" ? "" : ": " + stripTags(q.o[q.lanes[l].i]));
    }).join(". ");
    say("Question " + (i + 1) + " of " + n + ". " + (q.k === "m" ? stripTags(D.flash.q) + " " : "") + stripTags(q.q) + (q.k === "f" ? " Fact or fib?" : "") + " " + spoken + ".");
  }
  function runOptions(q) {
    ui.runOpts.innerHTML = "";
    ui.runOpts.className = "st-run-opts is-" + (q.lanes[1] ? "three" : "two") + (q.k === "f" ? " is-fib" : "");
    ui.runBtns = [null, null, null];
    var key = 0;
    [0, 1, 2].forEach(function (l) {
      if (!q.lanes[l]) return;
      key += 1;
      var c = runColour(q, l), where = l === 0 ? "left" : l === 1 ? "middle" : "right";
      var text = q.k === "f" ? (l === 0 ? "Fib: it is not true" : "Fact: it is true") : q.o[q.lanes[l].i];
      var b = el("button", { class: "st-run-opt", type: "button", "data-lane": String(l), style: "--oc:" + c[0] + ";--od:" + c[1],
                             "aria-label": (q.k === "f" ? runLetter(q, l) : "Answer " + runLetter(q, l)) + ", " + where + " lane: " + stripTags(text) + ". Key " + key }, [
        el("span", { class: "st-run-arrow", "aria-hidden": "true", html: RUN_ARROW[l] }),
        el("span", { class: "st-run-letter", "aria-hidden": "true", html: q.k === "f" ? (l === 0 ? CROSS : TICK) : runLetter(q, l) }),
        el("span", { class: "st-run-txt", html: q.k === "f" ? "<b>" + runLetter(q, l) + "</b>" : text }),
        el("span", { class: "st-run-key", "aria-hidden": "true", text: String(key) })]);
      b.addEventListener("click", function () { runCommit(l); });
      ui.runBtns[l] = b;
      ui.runOpts.appendChild(b);
    });
  }
  /* Lock in an answer: the cat moves over and sprints to its gate. */
  function runCommit(lane) {
    if (!G || !G.cur || G.locked || !G.world || G.world.paused()) return;
    var quick = opts.timer && G.world.progress(G.qi) < 0.5;
    if (!G.world.commit(lane)) return;
    G.locked = true;
    G.quick = quick;
    ui.runBtns.forEach(function (b, l) { if (b) { b.disabled = true; b.classList.toggle("is-picked", l === lane); } });
    sfx("go");
  }
  /* Every frame: the fuse, the seconds left, and which answer the cat is under. */
  function runTick(game) {
    if (G !== game || !G.world) return;
    var q = G.cur;
    if (q) {
      var p = G.world.progress(G.qi);
      ui.runFuse.style.setProperty("--p", (1 - p).toFixed(4));
      if (opts.timer) {
        var secs = Math.ceil(G.world.secondsLeft(G.qi));
        if (secs !== G.lastSecs) {
          G.lastSecs = secs;
          ui.runSecs.textContent = secs + "s";
          ui.runFuse.classList.toggle("is-low", secs <= 3);
          if (secs === 3) say("3 seconds");
        }
      } else ui.runSecs.textContent = G.world.waiting() ? "Your move" : "No clock";
      var here = G.world.lane();
      if (here !== G.here && ui.runBtns) {
        G.here = here;
        ui.runBtns.forEach(function (b, l) { if (b) b.classList.toggle("is-here", l === here); });
      }
    }
    requestAnimationFrame(function () { runTick(game); });
  }
  /* Where a gate is on the page, for diamonds to fly from. */
  function runPoint(lane) {
    var r = ui.runCanvas.getBoundingClientRect(), p = G.world.point(lane);
    return { getBoundingClientRect: function () { return { left: r.left + p.x - 30, top: r.top + p.y - 30, width: 60, height: 60 }; } };
  }

  /* The cat reaches a gate: is it the right lane? */
  function runGate(i, lane) {
    var q = G.qs[i];
    var blocked = !q.lanes[lane], ok = !blocked && lane === q.right;
    G.answers.push(ok);
    G.cur = null;
    G.locked = true;
    if (ui.runBtns) ui.runBtns.forEach(function (b, l) {
      if (!b) return;
      b.disabled = true;
      if (l === q.right) b.classList.add("is-right");
      else if (l === lane) b.classList.add("is-wrong");
    });
    ui.runSecs.textContent = "";
    runRoutePaint();
    if (ok) {
      G.right += 1; G.streak += 1;
      G.bestStreak = Math.max(G.bestStreak, G.streak);
      if (G.quick) G.fast += 1;
      var gain = 100 * multi() + (G.quick ? 50 : 0);
      G.pts += gain;
      var from = runPoint(lane);
      floatText(from, "+" + fmt(gain), multi() > 1 ? "is-multi" : "");
      gemFly(from, G.quick ? 7 : 5, function () { bump(ui.ptsChip); sfx("gem"); });
      runChips();
      runToast(pick(RUN_RIGHT) + (G.streak >= 3 ? " " + G.streak + " in a row!" : ""), "is-ok");
      setTimeout(function () { sfx("good"); }, 100);
      say("Right! Plus " + gain + " points." + (G.streak >= 3 ? " " + G.streak + " in a row." : ""));
      var game = G, due = askDue(i + 1, G.qs.length);
      if (due) G.world.hold();
      // unless the next question has already reached the card
      setTimeout(function () {
        if (G !== game || G.done) return;
        if (due) runOn(i + 1); else if (G.qi === i && !G.cur) runIdle(i + 1);
      }, calm() ? 600 : 1000);
    } else {
      G.streak = 0;
      runChips();
      G.world.hold();
      quake();
      setTimeout(function () { sfx("bad"); }, 100);
      runFeedback(q, lane, blocked, i);
    }
    return { ok: ok, right: q.right };
  }
  /* The cat stops for a short answer when one is due, then runs on. */
  function runOn(next) {
    onward(next, G.qs.length, function () {
      G.world.resume();
      runIdle(next);
      focusFirst(ui.runView);
    });
  }
  function runAnswerHtml(q) {
    if (q.k === "f") {
      return q.truth ? "<b>It is a fact:</b> " + q.q :
        '<span class="st-fb-ans"><b>It is a fib:</b> ' + q.q + "</span>" + (q.x ? " <b>The truth:</b> " + q.x : "");
    }
    return "<b>The answer was " + runLetter(q, q.right) + ":</b> " + q.o[0] + endStop(q.o[0]) + (q.x ? " " + q.x : "");
  }
  /* After a wrong lane the cat stops, and the panel shows the right answer. */
  function runFeedback(q, lane, blocked, i) {
    var head = blocked ? "Track closed!" : pick(RUN_WRONG);
    var html = (blocked ? "The middle track was closed, so pick a side next time. " : "") + runAnswerHtml(q);
    var next = el("button", { class: "st-go", type: "button", html: onwardText(i + 1, G.qs.length, i === G.qs.length - 1 ? "Run to the finish" : "Keep running") + " " + ico("i-arrow-right") });
    var panel = el("div", { class: "st-catfb is-plain is-bad st-run-panel", role: "status" }, [
      el("div", { class: "st-catfb-head" }, [el("span", { class: "st-catfb-badge", "aria-hidden": "true", html: ico("i-cross") }), el("b", { text: head })]),
      el("p", { class: "st-catfb-x", html: html }),
      el("div", { class: "st-fb-go" }, [next])]);
    next.addEventListener("click", function () {
      if (next.disabled) return;
      next.disabled = true;
      if (panel.parentNode) panel.parentNode.removeChild(panel);
      runOn(i + 1);
    });
    ui.runFb.appendChild(panel);
    say(head + ". " + stripTags(html));
    try { next.focus({ preventScroll: true }); } catch (e) { next.focus(); }
  }
  function runToast(text, cls) {
    if (!ui.runLayer) return;
    var t = el("div", { class: "st-run-toast " + (cls || ""), text: text });
    ui.runLayer.appendChild(t);
    setTimeout(function () { if (t.parentNode) t.parentNode.removeChild(t); }, 1500);
  }
  function runHit(kind) {
    if (!G || G.done) return 0;
    var lose = Math.min(G.pts, RUN_HIT[kind] || 0);
    G.pts -= lose;
    G.lost += lose;
    if (kind !== "puddle" && kind !== "works") G.hits += 1;
    runChips();
    if (kind === "works") return 0;
    sfx(kind === "puddle" ? "splash" : "hit");
    if (lose) {
      runToast((kind === "puddle" ? "Splash! " : "Bump! ") + lose + " points lost", "is-bad");
      bump(ui.ptsChip);
    }
    return Math.round(lose / 10);
  }
  function runGem() {
    if (!G || G.done) return;
    G.pts += 10;
    G.picked += 1;
    runChips();
    var now = performance.now();
    if (now - G.lastCoin > 90) { G.lastCoin = now; sfx("coin"); bump(ui.ptsChip); }
  }
  function runDistrict(k) {
    if (!G || G.done || !ui.runLayer) return;
    var b = el("div", { class: "st-run-banner" }, [el("small", { text: "Welcome to" }), el("b", { text: D.run.d[k] })]);
    ui.runLayer.appendChild(b);
    setTimeout(function () { if (b.parentNode) b.parentNode.removeChild(b); }, 2600);
    sfx("level");
    say("Welcome to " + D.run.d[k] + ".");
  }
  function runFinish() {
    if (!G || G.done) return;
    G.cur = null;
    runToast("Finish!", "is-finish");
    sfx("level");
    var game = G;
    setTimeout(function () { if (G === game && !G.done) runResults(); }, calm() ? 700 : 1700);
  }
  function runPause(on) {
    if (!G || !G.world || G.done) return;
    G.world.pause(on);
    ui.runPause.innerHTML = on ? RUN_PLAY : RUN_PAUSE;
    ui.runPause.setAttribute("aria-label", on ? "Carry on running. Key P" : "Pause the run. Key P");
    var old = ui.runView.querySelector(".st-run-paused");
    if (old) old.parentNode.removeChild(old);
    if (on) {
      var go = el("button", { class: "st-go", type: "button", html: RUN_PLAY + " Carry on" });
      go.addEventListener("click", function () { runPause(false); focusFirst(ui.runView); });
      ui.runView.appendChild(el("div", { class: "st-run-paused" }, [el("b", { text: "Paused" }), go]));
      say("Paused.");
      focusFirst(go);
    }
  }
  /* Swipes on the street: left, right and up. A tap on either side of the
     street steers that way. */
  function runSwipe(view) {
    var id = null, x0 = 0, y0 = 0;
    view.addEventListener("pointerdown", function (e) {
      if (e.target.closest("button") || !G || !G.world) return;
      id = e.pointerId; x0 = e.clientX; y0 = e.clientY;
    });
    function end(e) {
      if (e.pointerId !== id) return;
      id = null;
      if (!G || !G.world || G.world.paused()) return;
      var dx = e.clientX - x0, dy = e.clientY - y0;
      if (Math.abs(dx) < 24 && Math.abs(dy) < 24) {
        var r = view.getBoundingClientRect(), fx = (e.clientX - r.left) / r.width;
        if (fx < 0.33) G.world.steer(-1); else if (fx > 0.67) G.world.steer(1); else G.world.jump();
      } else if (Math.abs(dx) > Math.abs(dy)) G.world.steer(dx > 0 ? 1 : -1);
      else if (dy < 0) G.world.jump();
    }
    view.addEventListener("pointerup", end);
    view.addEventListener("pointercancel", function () { id = null; });
  }
  /* Keys: arrows or A and D steer, up, W or space jump, 1 to 3 answer,
     Enter runs on with the clock off, and P pauses. */
  function runKey(e, tag) {
    var w = G.world, k = e.key;
    if (k === "p" || k === "P") { runPause(!w.paused()); return true; }
    if (w.paused()) return false;
    var onButton = tag === "button" || tag === "a";
    var carryOn = ui.runFb && ui.runFb.querySelector(".st-go");
    if (carryOn && (k === "Enter" || k === " ")) { if (!onButton) carryOn.click(); return !onButton; }
    if (k === "ArrowLeft" || k === "a" || k === "A") { w.steer(-1); return true; }
    if (k === "ArrowRight" || k === "d" || k === "D") { w.steer(1); return true; }
    if (k === "ArrowUp" || k === "w" || k === "W" || (k === " " && !onButton)) { w.jump(); return true; }
    if (/^[1-3]$/.test(k) && G.cur && ui.runBtns) {
      var live = ui.runBtns.map(function (b, l) { return b ? l : -1; }).filter(function (l) { return l > -1; });
      var lane = live[parseInt(k, 10) - 1];
      if (lane !== undefined) { runCommit(lane); return true; }
    }
    if (k === "Enter" && !onButton && G.cur && !G.locked) {
      if (ui.runBtns && ui.runBtns[w.lane()]) runCommit(w.lane());
      return true;
    }
    return false;
  }

  function runResults() {
    var n = G.qs.length, pct = G.right / n;
    var stars = askCap(G.right >= n - 2 ? 3 : G.right >= n - 6 ? 2 : 1);
    var medals = [];
    if (G.right === n) medals.push(["sweep", "#16A34A", "Perfect run", "Every gate right"]);
    if (G.hits === 0) medals.push(["shield", "#0284C7", "Untouchable", "Not one bump"]);
    if (G.picked >= 50) medals.push(["gem", "#7C3AED", "Diamond magnet", plural(G.picked, "diamond") + " picked up"]);
    if (G.bestStreak >= 8) medals.push(["fire", "#EA580C", "Hot streak", plural(G.bestStreak, "answer") + " in a row"]);
    if (G.fast >= 8) medals.push(["paw", "#DB2777", "Quick paws", plural(G.fast, "fast answer")]);
    var missed = [];
    G.qs.forEach(function (q, i) {
      if (G.answers[i]) return;
      var ask = q.k === "m" ? stripTags(D.flash.q) + " " : "";
      missed.push(ask + q.q + ' <span class="st-res-ans">' + (q.k === "f" ? (q.truth ? "A fact." : "A fib." + (q.x ? " The truth: " + q.x : "")) :
        "Answer: " + q.o[0]) + "</span>");
    });
    var hero = robocat(stars === 3 ? "happy" : "idle");
    G.world.destroy();
    G.world = null;
    ui.progChip.hidden = true;
    ui.streak.hidden = true;
    taskResults({
      stars: stars, pts: G.pts, pct: pct, hero: hero,
      title: stars === 3 ? "Cyber City champion" : stars === 2 ? "Speedy runner" : "A good first run: try again to win more diamonds",
      rows: [[art("run"), "Right answers", G.right + " of " + n + " gates", ""],
             [GEM, "Diamonds picked up", plural(G.picked, "diamond") + (G.lost ? ", " + fmt(G.lost) + " points lost to bumps" : ""), ""],
             [FLAME, "Best streak", plural(G.bestStreak, "right answer") + " in a row", ""]],
      medals: medals,
      extra: missed.length ? reviewList("The ones to look at again", missed) : null,
      summary: G.right + " of " + n + " gates right, with " + plural(G.picked, "diamond") + " picked up."
    });
    stage.classList.remove("is-running");
  }
  /* =========================================================== NEON ROLL */
  /* A glowing ball rolls down an endless neon slope. Hold left or right to
     steer, and jump the gaps, the holes and the low blocks. Every so often a
     question gate stops the ball and asks a question from the lesson: a
     right answer and it rolls on, a wrong one and it stops for good. A crash
     asks a question too, and a right answer puts the ball back on the slope.
     It asks City Run's questions: the quiz's, This or That's, Memory Flash's
     pairs and Fact or Fib's statements. static/js/neonroll.js draws the
     slope; what is right is decided here. */
  var ROLL_RIGHT = ["Correct!", "Spot on!", "Brilliant!", "Nailed it!", "Superb!", "Yes!"];
  var ROLL_SAVED = ["Saved!", "Back on the slope!", "Phew, saved!"];
  var ROLL_WRONG = ["Not quite.", "Not this time.", "So close."];
  var ROLL_PTS = 100, ROLL_SAVE_PTS = 50, ROLL_QUICK = 50, ROLL_GEM = 10;
  var ROLL_BALL = '<svg class="st-roll-ballart" viewBox="0 0 120 120" aria-hidden="true" focusable="false">' +
    '<circle cx="60" cy="60" r="56" fill="#FF2E9A" opacity=".16"/><circle cx="60" cy="60" r="46" fill="#FF2E9A" opacity=".22"/>' +
    '<circle cx="60" cy="60" r="38" fill="#FF2E9A"/><path d="M22.4 64a38 38 0 0 0 75.2 0Z" fill="#B3105F" opacity=".75"/>' +
    '<circle cx="48" cy="46" r="15" fill="#FF8FCB"/><path d="M23 56q37 14 74 0" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="3.4" stroke-linecap="round"/>' +
    '<path d="M60 22.5q-10 37.5 0 75" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3" stroke-linecap="round"/>' +
    '<ellipse cx="45" cy="40" rx="8" ry="4.6" fill="#fff" transform="rotate(-30 45 40)"/>' +
    '<circle cx="60" cy="60" r="38" fill="none" stroke="#FFD9EE" stroke-width="2.4"/>' +
    '<path d="M101 20l2.6 5.6 5.6 2.6-5.6 2.6-2.6 5.6-2.6-5.6-5.6-2.6 5.6-2.6Z" fill="#FFD9EE"/>' +
    '<path d="M16 88l1.8 3.9 3.9 1.8-3.9 1.8-1.8 3.9-1.8-3.9-3.9-1.8 3.9-1.8Z" fill="#FF8FCB"/></svg>';
  var ROLL_FLAG = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M3 21 21 7" stroke="#FF2E9A" stroke-width="2.4" stroke-linecap="round"/>' +
    '<path d="M15 3v8" stroke="#1E293B" stroke-width="1.8" stroke-linecap="round"/><path d="M15 3.4h6.2l-1.8 2.2 1.8 2.2H15Z" fill="#FF2E9A" stroke="#1E293B" stroke-width="1.2" stroke-linejoin="round"/>' +
    '<circle cx="6.5" cy="15.6" r="2.6" fill="#FF5CB8" stroke="#1E293B" stroke-width="1.2"/></svg>';

  /* Twenty questions at a time in City Run's mix, with no three of a kind in
     a row. Questions this run has not asked yet come first, so a long run
     goes through the lesson before it repeats anything. A question is known
     by its words and its code together: several ask "What is printed?" of
     different programs. */
  function rollId(q) { return q.q + "|" + (q.c || q.code || ""); }
  function rollDeal(asked) {
    var R = D.run, most = {}, out = [];
    R.mix.forEach(function (m) { most[m[0]] = m[1]; });
    function fresh(list, key) {
      return shuffle(list.filter(function (x) { return !asked[key(x)]; })).concat(shuffle(list.filter(function (x) { return asked[key(x)]; })));
    }
    fresh(R.c, rollId).slice(0, most.c).forEach(function (q) {
      out.push({ k: "c", q: q.q, code: q.c, x: q.x, o: [q.o[0]].concat(shuffle(q.o.slice(1)).slice(0, 2)) });
    });
    fresh(R.p, rollId).slice(0, most.p).forEach(function (q) {
      out.push({ k: "p", q: q.q, code: q.c, x: q.x, o: [q.o[0], q.o[1]] });
    });
    var pairs = D.flash.p, idx = pairs.map(function (p, i) { return i; });
    fresh(idx, function (i) { return pairs[i].b + "|"; }).slice(0, Math.min(most.m, pairs.length)).forEach(function (i) {
      var other = shuffle(idx.filter(function (j) { return j !== i; })).slice(0, 2);
      out.push({ k: "m", q: pairs[i].b, o: [pairs[i].a, pairs[other[0]].a, pairs[other[1]].a] });
    });
    var need = R.n - out.length, key = function (f) { return f.s + "|"; };
    var fibs = fresh(D.fib.filter(function (f) { return !f.t; }), key), facts = fresh(D.fib.filter(function (f) { return f.t; }), key);
    var nf = Math.min(fibs.length, Math.ceil(need / 2)), nt = Math.min(facts.length, need - nf);
    nf = Math.min(fibs.length, need - nt);
    fibs.slice(0, nf).concat(facts.slice(0, nt)).forEach(function (f) { out.push({ k: "f", q: f.s, truth: !!f.t, x: f.x }); });
    for (var k = 0; k < 120; k++) {
      out = shuffle(out);
      var three = false;
      for (var i = 2; i < out.length; i++) if (out[i].k === out[i - 1].k && out[i].k === out[i - 2].k) three = true;
      if (!three) break;
    }
    out.forEach(function (q) {
      if (q.k === "f") { q.opts = [{ t: "Fib", fib: true }, { t: "Fact" }]; q.right = q.truth ? 1 : 0; return; }
      var order = shuffle(q.o.map(function (o, j) { return j; }));
      q.opts = order.map(function (j) { return { t: q.o[j] }; });
      q.right = order.indexOf(0);
    });
    return out;
  }
  function rollNext() {
    if (!G.deck.length) G.deck = rollDeal(G.seen);
    var q = G.deck.shift();
    G.seen[rollId(q)] = true;
    return q;
  }
  function rollLetter(q, i) { return q.k === "f" ? q.opts[i].t : "ABC".charAt(i); }
  function rollPoints() {
    return (G.world ? Math.floor(G.world.distance()) + G.qPts + G.world.gems() * ROLL_GEM : G.pts) + G.askPts;
  }
  function rollChips() {
    ui.progN.textContent = String(G.right);
    ui.progChip.setAttribute("aria-label", plural(G.right, "right answer"));
    var p = rollPoints();
    ui.ptsN.textContent = fmt(p);
    ui.ptsChip.setAttribute("aria-label", fmt(p) + " points");
  }

  function rollSplash() {
    label("Neon Roll", "Endless slope");
    ui.dots.innerHTML = "";
    G.right = 0; G.qPts = 0; G.pts = 0;
    rollChips();
    var s = screen("st-splash st-roll-splash");
    s.appendChild(el("span", { class: "st-splash-tag st-roll-badge", text: "Endless slope" }));
    // the picture from the lobby, or the ball on its own
    var shot = lobby.querySelector(".st-roll-shot"), hero = el("div", { class: "st-roll-hero", "aria-hidden": "true" });
    if (shot) { var pic = shot.cloneNode(true); pic.setAttribute("loading", "eager"); hero.appendChild(pic); }
    else hero.innerHTML = ROLL_BALL;
    s.appendChild(hero);
    s.appendChild(el("h2", { tabindex: "-1", text: "Neon Roll" }));
    var sub = "Roll through the gate with the right answer to keep the ball rolling" + (opts.timer ? "." : ", with no clock.");
    s.appendChild(el("p", { text: sub }));
    var how = el("ul", { class: "st-run-how st-roll-how" });
    [[RUN_ARROW[0] + RUN_ARROW[2], "Steer", "hold the arrow keys, A and D, or a side of the slope"],
     [RUN_ARROW[1], "Jump", "up arrow, W or space, or tap the middle of the slope"],
     ['<b class="st-run-k">1</b><b class="st-run-k">2</b><b class="st-run-k">3</b>', "Answer", "tap an answer, or press its number"],
     [CROSS, "Crash", "a right answer puts the ball back on the slope"]].forEach(function (r) {
      how.appendChild(el("li", {}, [el("span", { class: "st-run-how-ico", "aria-hidden": "true", html: r[0] }), el("b", { text: r[1] + ": " }), document.createTextNode(r[2])]));
    });
    s.appendChild(how);
    if (calm()) s.appendChild(el("p", { class: "st-run-calm", text: "Your device asks for less motion, so the ball rolls more slowly and nothing shakes or flashes." }));
    s.appendChild(el("p", { class: "st-brain-prize", html: '<span class="st-brain-prize-g" aria-hidden="true">' + GEM + GEM + GEM + "</span>" +
      D.roll.g[0] + " right answers win two diamonds, " + D.roll.g[1] + " win three" }));
    var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Start rolling" });
    go.addEventListener("click", rollStart);
    s.appendChild(go);
    sfx("board");
    say("Neon Roll. " + sub);
    focusFirst(go);
  }

  function rollStart() {
    if (!window.MskNeonRoll) return;
    G.deck = []; G.seen = {}; G.right = 0; G.qn = 0; G.qPts = 0; G.pts = 0; G.fast = 0; G.saves = 0;
    G.cur = null; G.wrong = null; G.locked = false; G.lastCoin = 0;
    var s = screen("st-roll");
    stage.classList.add("is-running");
    ui.rollCanvas = el("canvas", { class: "st-roll-canvas", "aria-hidden": "true" });
    ui.rollPause = el("button", { class: "st-roll-pause", type: "button", "aria-label": "Pause. Key P", html: RUN_PAUSE });
    ui.rollPause.addEventListener("click", function () { if (G && G.world) rollPause(!G.world.paused()); });
    ui.rollLayer = el("div", { class: "st-roll-layer", "aria-hidden": "true" });
    ui.rollView = el("div", { class: "st-roll-view", tabindex: "-1" }, [ui.rollCanvas, ui.rollPause, ui.rollLayer]);
    ui.rollPad = rollPad();
    ui.rollAsk = el("div", { class: "st-roll-ask", hidden: true });
    s.appendChild(ui.rollView);
    s.appendChild(ui.rollPad);
    s.appendChild(ui.rollAsk);
    rollTouch(ui.rollView);
    G.world = window.MskNeonRoll.world(ui.rollCanvas, {
      calm: calm(), pace: paceNow(), tough: rule("tough"),
      onGate: function () { if (G && G.world && !G.done) rollAsk("gate"); },
      onCrash: function (kind) { if (G && G.world && !G.done) rollAsk(kind); },
      onGem: function () { rollGem(); },
      onMile: function (m) { rollMile(m); },
      onAutoPause: function () { if (G && G.world && !G.done) rollPause(true); },
      sound: function (name) { sfx(name); }
    });
    rollChips();
    rollTick(G);
    // three, two, one, go
    var c = el("div", { class: "st-count st-roll-count" });
    ui.rollLayer.appendChild(c);
    var n = 3, game = G;
    (function tick() {
      if (G !== game || !G.world) return;
      if (n === 0) {
        c.textContent = "Go!";
        c.classList.remove("is-pop"); void c.offsetWidth; c.classList.add("is-pop");
        sfx("go");
        G.world.start();
        setTimeout(function () { if (c.parentNode) c.parentNode.removeChild(c); }, 600);
        return;
      }
      c.textContent = String(n);
      c.classList.remove("is-pop"); void c.offsetWidth; c.classList.add("is-pop");
      sfx("count");
      n -= 1;
      setTimeout(tick, 700);
    })();
    say("Get ready. 3, 2, 1, go!");
    focusFirst(ui.rollView);
  }

  /* The steering buttons under the slope: hold Left or Right, tap Jump. A
     click from the keyboard gives a short push instead of a hold. */
  function rollPad() {
    var pad = el("div", { class: "st-roll-pad" });
    [[RUN_ARROW[0], "Left", "Steer left. Left arrow key", -1], [RUN_ARROW[1], "Jump", "Jump. Up arrow or space", 0],
     [RUN_ARROW[2], "Right", "Steer right. Right arrow key", 1]].forEach(function (c) {
      var b = el("button", { class: "st-roll-padbtn", type: "button", "aria-label": c[2] }, [el("span", { html: c[0] }), el("b", { text: c[1] })]);
      var held = false, tapped = 0;
      b.addEventListener("pointerdown", function (e) {
        if (!G || !G.world) return;
        held = true; tapped = performance.now();
        try { b.setPointerCapture(e.pointerId); } catch (err) { /* not every pointer can be captured */ }
        if (c[3]) G.world.steer(c[3], true); else G.world.jump();
      });
      var up = function () {
        if (!held) return;
        held = false;
        if (G && G.world && c[3]) G.world.steer(c[3], false);
      };
      b.addEventListener("pointerup", up);
      b.addEventListener("pointercancel", up);
      b.addEventListener("lostpointercapture", up);
      b.addEventListener("click", function () {
        if (performance.now() - tapped < 900) return;
        if (!G || !G.world) return;
        if (c[3]) G.world.nudge(c[3]); else G.world.jump();
      });
      pad.appendChild(b);
    });
    return pad;
  }
  /* On the slope itself: hold the left or right of it to steer, tap the
     middle or swipe up to jump. */
  function rollTouch(view) {
    var ptrs = {};
    function sideAt(e) {
      var r = view.getBoundingClientRect(), fx = (e.clientX - r.left) / r.width;
      return fx < 0.38 ? -1 : fx > 0.62 ? 1 : 0;
    }
    view.addEventListener("pointerdown", function (e) {
      if (e.target.closest("button") || !G || !G.world || G.cur) return;
      var d = sideAt(e);
      ptrs[e.pointerId] = { d: d, y: e.clientY, jumped: !d };
      try { view.setPointerCapture(e.pointerId); } catch (err) { /* not every pointer can be captured */ }
      if (d) G.world.steer(d, true); else G.world.jump();
    });
    view.addEventListener("pointermove", function (e) {
      var p = ptrs[e.pointerId];
      if (!p || !G || !G.world) return;
      if (!p.jumped && p.y - e.clientY > 30) { p.jumped = true; G.world.jump(); }
      var d = sideAt(e);
      if (d !== p.d) {
        if (p.d) G.world.steer(p.d, false);
        p.d = d;
        if (d) G.world.steer(d, true);
      }
    });
    function end(e) {
      var p = ptrs[e.pointerId];
      if (!p) return;
      delete ptrs[e.pointerId];
      if (p.d && G && G.world) G.world.steer(p.d, false);
    }
    view.addEventListener("pointerup", end);
    view.addEventListener("pointercancel", end);
  }
  /* Keys: arrows or A and D steer while held, up, W or space jump, 1 to 3
     answer, and P pauses. */
  function rollKey(e, tag) {
    var w = G.world, k = e.key;
    if (k === "p" || k === "P") { rollPause(!w.paused()); return true; }
    if (w.paused()) return false;
    if (G.cur) {
      if (/^[1-3]$/.test(k) && !G.locked && ui.rollBtns) {
        var b = ui.rollBtns[parseInt(k, 10) - 1];
        if (b) { b.click(); return true; }
      }
      return false;
    }
    var onButton = tag === "button" || tag === "a";
    if (k === "ArrowLeft" || k === "a" || k === "A") { w.steer(-1, true); return true; }
    if (k === "ArrowRight" || k === "d" || k === "D") { w.steer(1, true); return true; }
    if (k === "ArrowUp" || k === "w" || k === "W" || (k === " " && !onButton)) { if (!e.repeat) w.jump(); return true; }
    return false;
  }
  document.addEventListener("keyup", function (e) {
    if (!G || G.task !== "roll" || !G.world) return;
    var k = e.key;
    if (k === "ArrowLeft" || k === "a" || k === "A") G.world.steer(-1, false);
    if (k === "ArrowRight" || k === "d" || k === "D") G.world.steer(1, false);
  });

  /* Every frame: the chips, and the clock while a question is up. */
  function rollTick(game) {
    if (G !== game || !G.world) return;
    var now = performance.now();
    if (!G.chipT || now - G.chipT > 150) { G.chipT = now; rollChips(); }
    if (G.cur && opts.timer && !G.locked && !G.world.paused()) {
      G.left = Math.max(0, G.left - (G.tickT ? (now - G.tickT) / 1000 : 0));
      ui.rollFuse.style.setProperty("--p", (G.left / G.limit).toFixed(4));
      var secs = Math.ceil(G.left);
      if (secs !== G.lastSecs) {
        G.lastSecs = secs;
        ui.rollSecs.textContent = secs + "s";
        ui.rollFuse.classList.toggle("is-low", secs <= 3);
        if (secs === 3) say("3 seconds");
      }
      if (G.left <= 0) rollOut();
    }
    G.tickT = now;
    requestAnimationFrame(function () { rollTick(game); });
  }

  /* The ball waits at a gate, or after a crash, while a question is asked. */
  function rollAsk(why) {
    var q = rollNext(), save = why !== "gate";
    G.cur = q; G.why = why; G.locked = false; G.qn += 1;
    G.limit = runRead(q); G.left = G.limit; G.lastSecs = -1;
    var n = G.qn;
    label("Neon Roll", (save ? "Crash! " : "") + "Question " + n);
    var kind = q.k === "f" ? "Fact or fib?" : q.k === "m" ? stripTags(D.flash.q) : q.k === "p" ? "This or That" : "Pick one";
    var top = el("div", { class: "st-roll-cardtop" });
    if (save) top.appendChild(el("span", { class: "st-roll-crash", text: why === "fall" ? "You fell off!" : "Crash!" }));
    top.appendChild(el("p", { class: "st-roll-kick", text: (save ? "Answer to keep rolling" : "Question " + n) + " · " + kind }));
    ui.rollSecs = el("span", { class: "st-roll-secs", "aria-hidden": "true", text: opts.timer ? Math.ceil(G.left) + "s" : "No clock" });
    top.appendChild(ui.rollSecs);
    var body = el("div", { class: "st-roll-q" });
    if (q.k === "m") body.appendChild(el("span", { class: "st-roll-cluetag", text: D.pn[1] }));
    body.appendChild(el("p", { class: "st-roll-qt", id: "st-roll-qt", html: q.q }));
    if (q.code) body.appendChild(codeBox(q.code));
    ui.rollFuse = el("div", { class: "st-roll-fuse", "aria-hidden": "true", hidden: !opts.timer }, [el("span", { class: "st-roll-fuse-fill" })]);
    ui.rollFuse.style.setProperty("--p", "1");
    ui.rollOpts = el("div", { class: "st-roll-opts is-" + q.opts.length + (q.k === "f" ? " is-fib" : "") });
    ui.rollBtns = q.opts.map(function (o, i) {
      var said = q.k === "f" ? (o.fib ? "Fib: it is not true" : "Fact: it is true") : "Answer " + rollLetter(q, i) + ": " + stripTags(o.t);
      var b = el("button", { class: "st-roll-opt", type: "button", "aria-label": said + ". Key " + (i + 1) }, [
        el("span", { class: "st-roll-letter", "aria-hidden": "true", html: q.k === "f" ? (o.fib ? CROSS : TICK) : rollLetter(q, i) }),
        el("span", { class: "st-roll-txt", html: q.k === "f" ? "<b>" + o.t + "</b>" : o.t }),
        el("span", { class: "st-roll-key", "aria-hidden": "true", text: String(i + 1) })]);
      b.addEventListener("click", function () { rollPick(i); });
      ui.rollOpts.appendChild(b);
      return b;
    });
    ui.rollFb = el("div", { class: "st-roll-fbx" });
    ui.rollCard = el("div", { class: "st-roll-card" + (save ? " is-save" : ""), role: "group", "aria-labelledby": "st-roll-qt", tabindex: "-1" },
                     [top, body, ui.rollFuse, ui.rollOpts, ui.rollFb]);
    ui.rollAsk.innerHTML = "";
    ui.rollAsk.appendChild(ui.rollCard);
    ui.rollAsk.hidden = false;
    ui.rollPad.classList.add("is-off");
    fitWords(ui.rollAsk, ".st-roll-qt", 0.8);
    var spoken = q.opts.map(function (o, i) { return q.k === "f" ? o.t : "Answer " + rollLetter(q, i) + ": " + stripTags(o.t); }).join(". ");
    say((save ? (why === "fall" ? "You fell off. " : "Crash. ") + "Answer this to keep rolling. " : "Question " + n + ". ") +
        (q.k === "m" ? stripTags(D.flash.q) + " " : "") + stripTags(q.q) + (q.k === "f" ? " Fact or fib?" : "") + " " + spoken + ".");
    focusFirst(ui.rollCard);
  }
  function rollPick(i) {
    if (!G || !G.cur || G.locked || G.done || !G.world || G.world.paused()) return;
    var q = G.cur, ok = i === q.right;
    G.locked = true;
    ui.rollBtns.forEach(function (b, j) {
      b.disabled = true;
      if (j === q.right) b.classList.add("is-right");
      else if (j === i) b.classList.add("is-wrong");
    });
    if (ok) rollRight(q); else rollWrong(q, false);
  }
  function rollRight(q) {
    var save = G.why !== "gate", quick = opts.timer && G.left > G.limit / 2;
    G.right += 1;
    if (quick) G.fast += 1;
    if (save) G.saves += 1;
    var gain = (save ? ROLL_SAVE_PTS : ROLL_PTS) + (quick ? ROLL_QUICK : 0);
    G.qPts += gain;
    var from = ui.rollBtns[q.right];
    floatText(from, "+" + fmt(gain), "");
    gemFly(from, quick ? 6 : 4, function () { bump(ui.ptsChip); sfx("gem"); });
    rollChips();
    ui.rollSecs.textContent = "";
    setTimeout(function () { sfx("good"); }, 80);
    var head = save ? pick(ROLL_SAVED) : pick(ROLL_RIGHT), right = G.right, g = D.roll.g;
    say("Right! Plus " + gain + " points. " + (save ? "Back on the slope." : "Keep rolling."));
    var game = G;
    setTimeout(function () {
      if (G !== game || G.done || !G.world) return;
      rollClose();
      G.gates = (G.gates || 0) + (save ? 0 : 1);
      // every few gates the ball waits a little longer, for a short answer
      if (!save && G.gates % rule("every") === 0 && G.asked < G.sa.length) askShort(on); else on();
    }, calm() ? 500 : 900);
    function on() {
      if (save) G.world.revive(); else G.world.resume();
      rollToast(head, "is-ok");
      if (right === g[0] || right === g[1]) rollBanner(right === g[1] ? "Three diamonds!" : "Two diamonds!", plural(right, "right answer"));
      focusFirst(ui.rollView);
    }
  }
  function rollAnswerHtml(q) {
    if (q.k === "f") {
      return q.truth ? "<b>It is a fact:</b> " + q.q :
        '<span class="st-fb-ans"><b>It is a fib:</b> ' + q.q + "</span>" + (q.x ? " <b>The truth:</b> " + q.x : "");
    }
    return "<b>The answer was " + rollLetter(q, q.right) + ":</b> " + q.o[0] + endStop(q.o[0]) + (q.x ? " " + q.x : "");
  }
  /* A wrong answer, or the clock running out: the ball stops for good. */
  function rollWrong(q, late) {
    G.wrong = q;
    G.world.end();
    quake();
    setTimeout(function () { sfx("bad"); }, 80);
    if (late) ui.rollBtns.forEach(function (b, j) { b.disabled = true; if (j === q.right) b.classList.add("is-right"); });
    ui.rollSecs.textContent = "";
    var head = (late ? "Out of time!" : pick(ROLL_WRONG)) + " The ball stops here.";
    var html = rollAnswerHtml(q);
    var go = el("button", { class: "st-go", type: "button", html: "See how you did " + ico("i-arrow-right") });
    go.addEventListener("click", function () { if (go.disabled) return; go.disabled = true; rollResults(); });
    ui.rollFb.appendChild(el("div", { class: "st-catfb is-plain is-bad st-roll-panel", role: "status" }, [
      el("div", { class: "st-catfb-head" }, [el("span", { class: "st-catfb-badge", "aria-hidden": "true", html: ico("i-cross") }), el("b", { text: head })]),
      el("p", { class: "st-catfb-x", html: html }),
      el("div", { class: "st-fb-go" }, [go])]));
    say(head + " " + stripTags(html));
    focusFirst(go);
  }
  function rollOut() {
    if (!G.cur || G.locked) return;
    G.locked = true;
    rollWrong(G.cur, true);
  }
  function rollClose() {
    G.cur = null;
    ui.rollAsk.hidden = true;
    ui.rollAsk.innerHTML = "";
    ui.rollBtns = null;
    ui.rollPad.classList.remove("is-off");
  }
  function rollToast(text, cls) {
    if (!ui.rollLayer) return;
    var t = el("div", { class: "st-roll-toast " + (cls || ""), text: text });
    ui.rollLayer.appendChild(t);
    setTimeout(function () { if (t.parentNode) t.parentNode.removeChild(t); }, 1500);
  }
  function rollBanner(big, small) {
    if (!ui.rollLayer) return;
    var b = el("div", { class: "st-roll-banner" }, [el("span", { class: "st-roll-banner-g", html: GEM + GEM + GEM }), el("b", { text: big }), el("small", { text: small })]);
    ui.rollLayer.appendChild(b);
    setTimeout(function () { if (b.parentNode) b.parentNode.removeChild(b); }, 2600);
    sfx("level");
    say(big);
  }
  function rollGem() {
    if (!G || G.done) return;
    var now = performance.now();
    if (now - G.lastCoin > 90) { G.lastCoin = now; sfx("coin"); }
  }
  function rollMile(m) {
    if (!G || G.done) return;
    rollToast(fmt(m) + " metres!", "is-mile");
    sfx("level");
    say(fmt(m) + " metres.");
  }
  function rollPause(on) {
    if (!G || !G.world || G.done) return;
    G.world.pause(on);
    ui.rollPause.innerHTML = on ? RUN_PLAY : RUN_PAUSE;
    ui.rollPause.setAttribute("aria-label", on ? "Carry on. Key P" : "Pause. Key P");
    var old = ui.rollView.parentNode.querySelector(".st-roll-paused");
    if (old) old.parentNode.removeChild(old);
    if (on) {
      var go = el("button", { class: "st-go", type: "button", html: RUN_PLAY + " Carry on" });
      go.addEventListener("click", function () { rollPause(false); focusFirst(G && G.cur ? ui.rollCard : ui.rollView); });
      var stop = el("button", { class: "st-ghost", type: "button", html: ico("i-check") + " End the run here" });
      stop.addEventListener("click", function () {
        if (!G || G.done) return;
        if (G.cur && !G.locked) G.qn -= 1;
        rollResults();
      });
      ui.rollView.parentNode.appendChild(el("div", { class: "st-roll-paused" }, [el("b", { text: "Paused" }),
        el("p", { text: "End the run here to keep your score, or carry on rolling." }), go, stop]));
      say("Paused.");
      focusFirst(go);
    }
  }

  function rollResults() {
    if (!G || G.done || !G.world) return;
    var w = G.world, dist = Math.floor(w.distance()), gems = w.gems(), crashes = w.crashes(), g = D.roll.g, n = G.right;
    G.pts = dist + G.qPts + gems * ROLL_GEM;
    var stars = askCap(n >= g[1] ? 3 : n >= g[0] ? 2 : 1);
    var medals = [];
    if (n >= g[1] && !G.wrong) medals.push(["sweep", "#16A34A", "Perfect roll", plural(n, "answer") + ", every one right"]);
    if (crashes === 0 && dist >= 300) medals.push(["shield", "#0284C7", "Untouchable", "Not one crash"]);
    if (dist >= 2000) medals.push(["fire", "#EA580C", "Long roller", fmt(dist) + " metres"]);
    if (gems >= 40) medals.push(["gem", "#7C3AED", "Gem magnet", plural(gems, "gem") + " picked up"]);
    if (G.fast >= 6) medals.push(["bolt", "#DB2777", "Quick thinker", plural(G.fast, "fast answer")]);
    var missed = [];
    if (G.wrong) {
      var q = G.wrong;
      missed.push((q.k === "m" ? stripTags(D.flash.q) + " " : "") + q.q + ' <span class="st-res-ans">' +
        (q.k === "f" ? (q.truth ? "A fact." : "A fib." + (q.x ? " The truth: " + q.x : "")) : "Answer: " + q.o[0]) + "</span>");
    }
    var asked = G.qn;
    w.destroy();
    G.world = null;
    ui.progChip.hidden = true;
    var hero = el("span", { class: "st-roll-herobox", html: ROLL_BALL });
    taskResults({
      stars: stars, pts: G.pts, pct: asked ? n / asked : 0, hero: hero,
      title: stars === 3 ? "Neon Roll legend" : stars === 2 ? "Smooth roller" : "A good first roll: try again to win more diamonds",
      rows: [[art("roll"), "Right answers", plural(n, "question") + " right" + (G.saves ? ", " + G.saves + (G.saves === 1 ? " crash" : " crashes") + " saved" : ""), ""],
             [ROLL_FLAG, "Distance rolled", fmt(dist) + " metres", ""],
             [GEM, "Gems picked up", plural(gems, "gem"), ""]],
      medals: medals,
      extra: missed.length ? reviewList("The one to look at again", missed) : null,
      summary: plural(n, "right answer") + " and " + fmt(dist) + " metres rolled."
    });
    stage.classList.remove("is-running");
  }
  /* ======================================================== TURBO STREET
     A street race from sunset into the night. The student picks one of
     three cars and races the other two. Every question is a gantry over the
     road with an answer above each lane: drive under the right one for a
     burst of nitro, under a wrong one and the car slides. A Sprint asks ten
     of the lesson's fifty race questions, the ones not raced yet first; a
     Grand Prix asks all fifty in five laps of ten and drives on into the
     night. static/js/carrace.js draws the race; what is right is decided
     here. */
  var RACE_RIGHT = ["Nitro!", "Correct!", "Spot on!", "Full throttle!", "Brilliant!"];
  var RACE_WRONG = ["Wrong lane!", "Not that one!", "Skid!"];
  var RACE_PTS = 100, RACE_STREAK = 20, RACE_PLACE = [500, 250, 0];
  var RACE_STORE = "st-race";
  var RACE_FLAG = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 22V3" stroke="#1E293B" stroke-width="2" stroke-linecap="round"/>' +
    '<path d="M5 3.5h14v9H5Z" fill="#fff" stroke="#1E293B" stroke-width="1.4"/><path d="M5 3.5h3.5v3H5ZM12 3.5h3.5v3H12ZM8.5 6.5H12v3H8.5ZM15.5 6.5H19v3h-3.5ZM5 9.5h3.5v3H5ZM12 9.5h3.5v3H12Z" fill="#1E293B"/></svg>';
  var RACE_NITRO = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M13.5 2 5 13.5h6L9.5 22 19 9.5h-6.2Z" fill="#7DD3FC" stroke="#1E293B" stroke-width="1.4" stroke-linejoin="round"/></svg>';

  function raceSaved() { return store.get(RACE_STORE, {}) || {}; }
  function raceRead(q) {
    var chars = stripTags(q.q).length + q.opts.reduce(function (n, o) { return n + stripTags(o).length; }, 0);
    return levelRead(Math.max(6, Math.min(14, 4 + 0.055 * chars)), chars, 0) + (calm() ? 2 : 0);
  }
  /* The questions for one race. A Sprint takes the ones this browser has not
     raced in this lesson first, so five Sprints ask all fifty; a Grand Prix
     asks every one. Each answer is put above a lane at random. */
  function raceDeal(mode) {
    var Q = D.race.q, idx = Q.map(function (q, i) { return i; });
    var seen = (raceSaved().seen || {})[D.key] || [];
    var order = mode === "gp" ? shuffle(idx) :
      shuffle(idx.filter(function (i) { return seen.indexOf(i) < 0; })).concat(shuffle(idx.filter(function (i) { return seen.indexOf(i) >= 0; }))).slice(0, D.race.s);
    return order.map(function (i) {
      var q = Q[i], lanes = shuffle([0, 1, 2]);
      return { i: i, q: q[0], answer: q[1], opts: lanes.map(function (j) { return q[1 + j]; }), right: lanes.indexOf(0) };
    });
  }
  function raceSeen(i) {
    var all = raceSaved(), seen = all.seen || {}, mine = seen[D.key] || [];
    if (mine.indexOf(i) < 0) mine.push(i);
    if (mine.length >= D.race.q.length) mine = [];
    seen[D.key] = mine;
    all.seen = seen;
    store.set(RACE_STORE, all);
  }
  function raceChips() {
    var place = G.world ? G.world.place() : 3;
    ui.progN.textContent = ordinal(place);
    ui.progChip.setAttribute("aria-label", "Place: " + ordinal(place) + " of 3");
    ui.ptsN.textContent = fmt((G.pts || 0) + G.askPts);
    ui.ptsChip.setAttribute("aria-label", fmt((G.pts || 0) + G.askPts) + " points");
  }
  function raceGoals(n) {
    var g = D.race.g;
    return [Math.ceil(n * g[0] / 100), Math.ceil(n * g[1] / 100)];
  }

  /* The car and the race picked so far, kept for the next time. */
  function raceKeep() {
    var all = raceSaved();
    all.car = G.car;
    all.mode = G.mode;
    store.set(RACE_STORE, all);
  }
  function raceSplash() {
    var R = window.MskCarRace;
    label("Turbo Street", "Street race");
    ui.dots.innerHTML = "";
    G.pts = 0;
    var saved = raceSaved();
    G.car = saved.car && R.CARS.some(function (k) { return k.id === saved.car; }) ? saved.car : R.CARS[0].id;
    G.mode = saved.mode === "gp" ? "gp" : "sprint";
    raceChips();
    var s = screen("st-splash st-race-splash");
    s.appendChild(el("span", { class: "st-splash-tag st-race-badge", text: "Street race" }));
    s.appendChild(el("h2", { tabindex: "-1", text: "Turbo Street" }));
    var sub = "Drive under the right answer for a burst of nitro" + (opts.timer ? "." : ", with no clock.");
    s.appendChild(el("p", { text: sub }));
    // the cars
    s.appendChild(el("p", { class: "st-race-step", id: "st-race-carh", text: "1. Pick your car" }));
    var cars = el("div", { class: "st-race-cars", role: "group", "aria-labelledby": "st-race-carh" });
    var carBtns = R.CARS.map(function (k) {
      var stats = el("span", { class: "st-race-stats" });
      [["Speed", k.stats.speed], ["Grip", k.stats.grip], ["Nitro", k.stats.boost]].forEach(function (p) {
        stats.appendChild(el("span", { class: "st-race-stat" }, [el("small", { text: p[0] }),
          el("span", { class: "st-race-pips", html: "<i></i><i></i><i></i>".replace(/<i><\/i>/g, function (m, off) { return off / 7 < p[1] ? '<i class="is-on"></i>' : "<i></i>"; }) })]));
      });
      var b = el("button", { class: "st-race-car is-" + k.id, type: "button", "aria-pressed": String(k.id === G.car),
                             "aria-label": k.name + ". " + k.note + ". Best at " + k.good.toLowerCase() + "." }, [
        el("span", { class: "st-race-carword", "aria-hidden": "true", text: k.name.split(" ")[1] }),
        el("span", { class: "st-race-carpic", "aria-hidden": "true", html: R.side(k.id) }),
        el("b", { class: "st-race-carname", text: k.name }),
        el("span", { class: "st-race-good", text: "Best at: " + k.good }), stats]);
      b.addEventListener("click", function () {
        G.car = k.id;
        carBtns.forEach(function (x, i) { x.setAttribute("aria-pressed", String(R.CARS[i].id === k.id)); });
        sfx("pop");
      });
      cars.appendChild(b);
      return b;
    });
    s.appendChild(cars);
    // the race
    s.appendChild(el("p", { class: "st-race-step", id: "st-race-modeh", text: "2. Pick a race" }));
    var modes = el("div", { class: "st-race-modes", role: "group", "aria-labelledby": "st-race-modeh" });
    var prize = el("p", { class: "st-brain-prize st-race-prize" });
    function paintPrize() {
      var n = G.mode === "gp" ? D.race.q.length : D.race.s, gl = raceGoals(n);
      prize.innerHTML = '<span class="st-brain-prize-g" aria-hidden="true">' + GEM + GEM + GEM + "</span>" +
        gl[0] + " right answers out of " + n + " win two diamonds, " + gl[1] + " win three";
    }
    var modeBtns = [["sprint", "Sprint", plural(D.race.s, "question") + ", about 3 minutes"],
                    ["gp", "Grand Prix", "All " + D.race.q.length + " questions in " + D.race.laps + " laps, about 12 minutes"]].map(function (m) {
      var b = el("button", { class: "st-race-mode", type: "button", "aria-pressed": String(m[0] === G.mode) },
                 [el("b", { text: m[1] }), el("span", { text: m[2] })]);
      b.addEventListener("click", function () {
        G.mode = m[0];
        modeBtns.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
        paintPrize();
        sfx("pop");
      });
      modes.appendChild(b);
      return b;
    });
    s.appendChild(modes);
    var how = el("ul", { class: "st-run-how st-race-how" });
    [[RUN_ARROW[0] + RUN_ARROW[2], "Steer", "the arrow keys, A and D, a swipe, or the buttons under the road"],
     ['<b class="st-run-k">1</b><b class="st-run-k">2</b><b class="st-run-k">3</b>', "Answer", "tap an answer or press its number, and your car drives into its lane"],
     [RACE_NITRO, "Nitro", "every right answer fires it, and wrong lanes make you skid"]].forEach(function (r) {
      how.appendChild(el("li", {}, [el("span", { class: "st-run-how-ico", "aria-hidden": "true", html: r[0] }), el("b", { text: r[1] + ": " }), document.createTextNode(r[2])]));
    });
    s.appendChild(how);
    if (calm()) s.appendChild(el("p", { class: "st-run-calm", text: "Your device asks for less motion, so the cars drive more slowly and nothing shakes or flashes." }));
    paintPrize();
    s.appendChild(prize);
    var go = el("button", { class: "st-go", type: "button", html: ico("i-play") + " Start the race" });
    go.addEventListener("click", function () {
      raceKeep();
      raceStart();
    });
    s.appendChild(go);
    sfx("board");
    say("Turbo Street. " + sub + " Pick your car, pick a race, then start.");
    focusFirst(carBtns[R.CARS.map(function (k) { return k.id; }).indexOf(G.car)]);
  }

  function raceStart() {
    var R = window.MskCarRace;
    if (!R) return;
    G.deck = raceDeal(G.mode);
    G.qi = 0; G.right = 0; G.streak = 0; G.best = 0; G.pts = 0; G.answers = []; G.missed = []; G.boosts = 0;
    G.cur = null; G.gate = null; G.place = 0; G.lap = 1; G.laps = G.mode === "gp" ? D.race.laps : 1; G.passT = 0;
    var all = raceSaved();
    all.races = (all.races || 0) + 1;
    store.set(RACE_STORE, all);
    var s = screen("st-race");
    stage.classList.add("is-running");
    ui.raceCanvas = el("canvas", { class: "st-race-canvas", "aria-hidden": "true" });
    ui.racePause = el("button", { class: "st-race-pause", type: "button", "aria-label": "Pause. Key P", html: RUN_PAUSE });
    ui.racePause.addEventListener("click", function () { if (G && G.world) racePause(!G.world.paused()); });
    ui.raceLayer = el("div", { class: "st-race-layer", "aria-hidden": "true" });
    ui.raceAsk = el("div", { class: "st-race-ask", hidden: true });
    ui.raceView = el("div", { class: "st-race-view", tabindex: "-1" }, [ui.raceCanvas, ui.raceAsk, ui.racePause, ui.raceLayer]);
    ui.racePad = racePad();
    s.appendChild(ui.raceView);
    s.appendChild(ui.racePad);
    raceTouch(ui.raceView);
    // a Sprint is at sunset or at night by turns; a Grand Prix starts at sunset and ends at night
    var night = G.mode === "gp" ? 0 : (all.races % 2 ? 0 : 1);
    G.world = R.world(ui.raceCanvas, {
      car: G.car, calm: calm(), rivals: rule("rivals"), pace: paceNow(), night: night,
      onGate: function (lane, g) { if (G && G.world && !G.done) raceGate(lane, g); },
      onFinish: function (res) { if (G && G.world && !G.done) raceFinish(res); },
      onPass: function (p, was) { if (G && G.world && !G.done) racePass(p, was); },
      onBump: function () { sfx("hit"); },
      onAutoPause: function () { if (G && G.world && !G.done) racePause(true); }
    });
    raceChips();
    raceTick(G);
    // five red lights come on, one by one, then go out: go!
    var n = 0, game = G;
    (function tick() {
      if (G !== game || !G.world) return;
      if (n === 5) {
        G.world.start();
        sfx("go");
        raceToast("Go!", "is-go");
        say("Go!");
        setTimeout(function () { if (G === game && G.world && !G.done) raceAsk(); }, calm() ? 1600 : 1300);
        return;
      }
      n += 1;
      G.world.lights(n);
      sfx("count");
      setTimeout(tick, 600);
    })();
    say("Get ready. Five lights, then go.");
    focusFirst(ui.raceView);
  }

  /* The steering buttons under the road: a lane to the left or right. */
  function racePad() {
    var pad = el("div", { class: "st-race-pad" });
    [[RUN_ARROW[0], "Left lane", "Steer one lane left. Left arrow key", -1],
     [RUN_ARROW[2], "Right lane", "Steer one lane right. Right arrow key", 1]].forEach(function (c) {
      var b = el("button", { class: "st-race-padbtn", type: "button", "aria-label": c[2] }, [el("span", { html: c[0] }), el("b", { text: c[1] })]);
      b.addEventListener("click", function () { raceSteer(c[3]); });
      pad.appendChild(b);
    });
    return pad;
  }
  /* On the road itself: swipe or tap a side to change lanes. */
  function raceTouch(view) {
    var start = null;
    view.addEventListener("pointerdown", function (e) {
      if (e.target.closest("button") || !G || !G.world) return;
      start = { x: e.clientX, y: e.clientY };
    });
    view.addEventListener("pointerup", function (e) {
      if (!start || !G || !G.world) return;
      var dx = e.clientX - start.x, r = view.getBoundingClientRect();
      if (Math.abs(dx) > 30) raceSteer(dx < 0 ? -1 : 1);
      else { var fx = (e.clientX - r.left) / r.width; if (fx < 0.35) raceSteer(-1); else if (fx > 0.65) raceSteer(1); }
      start = null;
    });
    view.addEventListener("pointercancel", function () { start = null; });
  }
  function raceSteer(dir) {
    if (!G || !G.world || G.done || G.world.paused()) return;
    G.world.steer(dir);
    racePicked();
  }
  /* Keys: arrows or A and D change lanes, 1 to 3 pick an answer, Enter or
     space drives on when the race waits for an answer, P pauses. */
  function raceKey(e, tag) {
    var w = G.world, k = e.key;
    if (k === "p" || k === "P") { racePause(!w.paused()); return true; }
    if (w.paused()) return false;
    if (k === "ArrowLeft" || k === "a" || k === "A") { if (!e.repeat) raceSteer(-1); return true; }
    if (k === "ArrowRight" || k === "d" || k === "D") { if (!e.repeat) raceSteer(1); return true; }
    if (/^[1-3]$/.test(k) && G.cur && !G.locked && ui.raceBtns) { ui.raceBtns[parseInt(k, 10) - 1].click(); return true; }
    var onButton = tag === "button" || tag === "a";
    if ((k === "Enter" || k === " ") && !onButton && G.cur && !G.locked && w.waiting()) { w.go(); racePicked(); return true; }
    return false;
  }

  /* Every frame: how near the gantry is, and which answer the car is heading for. */
  function raceTick(game) {
    if (G !== game || !G.world) return;
    if (G.cur && G.gate && !G.locked && ui.raceFuse) {
      var p = G.world.progress(G.gate);
      ui.raceFuse.style.setProperty("--p", p.toFixed(4));
      ui.raceFuse.classList.toggle("is-low", p < 0.25);
    }
    var now = performance.now();
    if (!G.chipT || now - G.chipT > 250) { G.chipT = now; raceChips(); racePicked(); }
    requestAnimationFrame(function () { raceTick(game); });
  }
  function racePicked() {
    if (!G || !G.world || !ui.raceBtns || G.locked) return;
    var lane = G.world.target();
    ui.raceBtns.forEach(function (b, i) {
      b.classList.toggle("is-lane", i === lane);
      b.setAttribute("aria-pressed", String(i === lane));
    });
    if (ui.raceWait) ui.raceWait.hidden = !G.world.waiting();
  }

  function raceAsk() {
    if (G.qi >= G.deck.length) { raceLast(); return; }
    var q = G.deck[G.qi], n = G.qi + 1, total = G.deck.length;
    G.cur = q; G.locked = false;
    G.gate = G.world.ask({ right: q.right, time: raceRead(q), hold: !opts.timer });
    label("Turbo Street", (G.laps > 1 ? "Lap " + G.lap + " of " + G.laps + " · " : "") + "Question " + n + " of " + total);
    var top = el("div", { class: "st-race-cardtop" }, [
      el("p", { class: "st-race-kick", text: "Question " + n + " of " + total + (G.laps > 1 ? " · Lap " + G.lap + " of " + G.laps : "") }),
      el("span", { class: "st-race-hint", text: opts.timer ? "Drive under the right answer" : "Pick an answer to drive on" })]);
    var body = el("p", { class: "st-race-qt", id: "st-race-qt", html: q.q });
    ui.raceFuse = el("div", { class: "st-race-fuse", "aria-hidden": "true" }, [el("span", { class: "st-race-fuse-fill" })]);
    ui.raceFuse.style.setProperty("--p", "1");
    ui.raceOpts = el("div", { class: "st-race-opts" });
    var lanes = ["left", "middle", "right"];
    ui.raceBtns = q.opts.map(function (o, i) {
      var b = el("button", { class: "st-race-opt is-" + "abc".charAt(i), type: "button", "aria-pressed": "false",
                             "aria-label": "Answer " + "ABC".charAt(i) + ", " + lanes[i] + " lane: " + stripTags(o) + ". Key " + (i + 1) }, [
        el("span", { class: "st-race-letter", "aria-hidden": "true", text: "ABC".charAt(i) }),
        el("span", { class: "st-race-txt", html: o }),
        el("span", { class: "st-race-key", "aria-hidden": "true", text: String(i + 1) })]);
      b.addEventListener("click", function () {
        if (!G || !G.world || G.locked || G.done || G.world.paused()) return;
        G.world.lane(i);
        if (G.world.waiting() || !opts.timer) G.world.go();
        sfx("tick");
        racePicked();
      });
      ui.raceOpts.appendChild(b);
      return b;
    });
    ui.raceWait = el("p", { class: "st-race-wait", hidden: true, text: "The race waits for you: pick an answer, or steer and press Enter." });
    ui.raceCard = el("div", { class: "st-race-card", role: "group", "aria-labelledby": "st-race-qt", tabindex: "-1" },
                     [top, body, ui.raceFuse, ui.raceOpts, ui.raceWait]);
    ui.raceAsk.innerHTML = "";
    ui.raceAsk.appendChild(ui.raceCard);
    ui.raceAsk.hidden = false;
    if (!opts.timer) ui.raceFuse.hidden = true;
    fitWords(ui.raceAsk, ".st-race-qt", 0.8);
    fitLanes(ui.raceOpts);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { fitLanes(ui.raceOpts); });
    racePicked();
    var spoken = q.opts.map(function (o, i) { return "Answer " + "ABC".charAt(i) + ", " + lanes[i] + " lane: " + stripTags(o); }).join(". ");
    say("Question " + n + ". " + stripTags(q.q) + " " + spoken + ".");
    focusFirst(ui.raceCard);
  }

  function raceGate(lane, g) {
    if (!G.cur || g !== G.gate || G.locked) return;
    var q = G.cur, ok = lane === q.right;
    G.locked = true;
    G.world.result(g, ok);
    G.answers.push(ok);
    if (G.mode !== "gp") raceSeen(q.i);
    ui.raceBtns.forEach(function (b, j) {
      b.disabled = true;
      b.classList.remove("is-lane");
      if (j === q.right) b.classList.add("is-right");
      else if (j === lane) b.classList.add("is-wrong");
    });
    ui.raceFuse.hidden = true;
    var line;
    if (ok) {
      G.right += 1; G.streak += 1; G.boosts += 1;
      G.best = Math.max(G.best, G.streak);
      var gain = RACE_PTS + RACE_STREAK * Math.min(5, G.streak - 1);
      G.pts += gain;
      floatText(ui.raceBtns[q.right], "+" + fmt(gain), "");
      gemFly(ui.raceBtns[q.right], 4, function () { bump(ui.ptsChip); sfx("gem"); });
      setTimeout(function () { sfx("good"); }, 60);
      raceToast(pick(RACE_RIGHT) + (G.streak >= 3 ? " " + G.streak + " in a row" : ""), "is-ok");
      line = "Right! Nitro. Plus " + gain + " points.";
    } else {
      G.streak = 0;
      G.missed.push(q);
      setTimeout(function () { sfx("bad"); }, 60);
      raceToast(pick(RACE_WRONG), "is-bad");
      ui.raceCard.appendChild(el("p", { class: "st-race-was", html: "<b>The answer was " + "ABC".charAt(q.right) + ":</b> " + q.answer + endStop(q.answer) }));
      line = "Wrong lane. The answer was " + "ABC".charAt(q.right) + ": " + stripTags(q.answer) + ".";
    }
    raceChips();
    say(line);
    G.qi += 1;
    var game = G;
    setTimeout(function () {
      if (G !== game || G.done || !G.world) return;
      raceClose();
      // a new lap every ten questions in a Grand Prix, and the night draws in
      if (G.laps > 1 && G.qi < G.deck.length && G.qi % D.race.s === 0) {
        G.lap += 1;
        G.world.night((G.lap - 1) / (G.laps - 1));
        raceBanner("Lap " + G.lap + " of " + G.laps, G.lap === G.laps ? "Last lap" : plural(G.deck.length - G.qi, "question") + " to go");
      }
      var on = function () { if (G === game && !G.done && G.world) raceAsk(); }, soon = calm() ? 1500 : 1100;
      if (!askDue(G.qi, G.deck.length)) { setTimeout(on, soon); return; }
      // a pit stop: the whole race stands still for a short answer
      G.world.pause(true);
      onward(G.qi, G.deck.length, function () {
        G.world.pause(false);
        focusFirst(ui.raceView);
        setTimeout(on, soon);
      });
    }, ok ? 1000 : 2200);
  }
  function raceClose() {
    G.cur = null;
    G.gate = null;
    ui.raceAsk.hidden = true;
    ui.raceAsk.innerHTML = "";
    ui.raceBtns = null;
    ui.raceFuse = null;
    ui.raceWait = null;
    focusFirst(ui.raceView);
  }
  /* Every question asked: the finish line. */
  function raceLast() {
    G.world.finish(3.2);
    raceBanner("Final stretch", "To the finish line!");
  }
  function raceFinish(res) {
    G.place = res.place;
    sfx(res.place === 1 ? "win" : "level");
    raceBanner(res.place === 1 ? "You win!" : "You finish " + ordinal(res.place), "Chequered flag");
    var game = G;
    setTimeout(function () { if (G === game && !G.done) raceResults(); }, calm() ? 1200 : 2000);
  }
  function racePass(p, was) {
    var now = performance.now();
    if (now - G.passT < 1200) return;
    G.passT = now;
    raceChips();
    bump(ui.progChip);
    if (p < was) { raceToast("Up to " + ordinal(p) + "!", "is-up"); sfx("whoosh"); say("Up to " + ordinal(p) + " place."); }
    else raceToast("Down to " + ordinal(p), "is-down");
  }
  function raceToast(text, cls) {
    if (!ui.raceLayer) return;
    var t = el("div", { class: "st-race-toast " + (cls || ""), text: text });
    ui.raceLayer.appendChild(t);
    setTimeout(function () { if (t.parentNode) t.parentNode.removeChild(t); }, 1500);
  }
  function raceBanner(big, small) {
    if (!ui.raceLayer) return;
    var b = el("div", { class: "st-race-banner" }, [el("b", { text: big }), el("small", { text: small })]);
    ui.raceLayer.appendChild(b);
    setTimeout(function () { if (b.parentNode) b.parentNode.removeChild(b); }, 2600);
    sfx("level");
    say(big + ". " + small + ".");
  }
  function racePause(on) {
    if (!G || !G.world || G.done) return;
    G.world.pause(on);
    ui.racePause.innerHTML = on ? RUN_PLAY : RUN_PAUSE;
    ui.racePause.setAttribute("aria-label", on ? "Carry on. Key P" : "Pause. Key P");
    var old = ui.raceView.parentNode.querySelector(".st-race-paused");
    if (old) old.parentNode.removeChild(old);
    if (on) {
      var go = el("button", { class: "st-go", type: "button", html: RUN_PLAY + " Carry on" });
      go.addEventListener("click", function () { racePause(false); focusFirst(G && G.cur ? ui.raceCard : ui.raceView); });
      var stop = el("button", { class: "st-ghost", type: "button", html: ico("i-check") + " End the race here" });
      stop.addEventListener("click", function () { if (G && !G.done) raceResults(); });
      ui.raceView.parentNode.appendChild(el("div", { class: "st-race-paused" }, [el("b", { text: "Paused" }),
        el("p", { text: "End the race here to keep your score, or carry on racing." }), go, stop]));
      say("Paused.");
      focusFirst(go);
    }
  }

  function raceResults() {
    if (!G || G.done || !G.world) return;
    var R = window.MskCarRace, n = G.answers.length, right = G.right, finished = !!G.place;
    var place = finished ? G.place : G.world.place();
    // a race ended before ten questions cannot win a level
    var g = raceGoals(n), full = finished || n >= D.race.s, stars = askCap(full && right >= g[1] ? 3 : full && right >= g[0] ? 2 : 1);
    var pts = G.pts + (finished ? RACE_PLACE[place - 1] : 0);
    G.pts = pts;
    var medals = [];
    if (finished && place === 1) medals.push(["crown", "#CA8A04", "Champion", "First over the line"]);
    if (n >= D.race.s && right === n) medals.push(["sweep", "#16A34A", "Clean race", plural(n, "answer") + ", every one right"]);
    if (G.best >= 5) medals.push(["fire", "#EA580C", "Nitro chain", G.best + " right in a row"]);
    if (finished && G.mode === "gp") medals.push(["podium", "#7C3AED", "Grand Prix", "All " + n + " questions raced"]);
    var missed = G.missed.map(function (q) { return q.q + ' <span class="st-res-ans">Answer: ' + q.answer + "</span>"; });
    G.world.destroy();
    G.world = null;
    ui.progChip.hidden = true;
    var K = R.car(G.car), hero = el("span", { class: "st-race-herobox", html: R.side(G.car) });
    taskResults({
      stars: stars, pts: pts, pct: n ? right / n : 0, hero: hero,
      title: !finished ? "Race ended early: finish a race to win more" : stars === 3 ? "Turbo Street champion" :
        stars === 2 ? "Fast and sharp" : "A good first race: try again to win more diamonds",
      rows: [[RACE_FLAG, "Finished", finished ? ordinal(place) + " of 3, in the " + K.name : "Did not finish", ""],
             [art("race"), "Right answers", right + " of " + plural(n, "question"), ""],
             [RACE_NITRO, "Nitro boosts", plural(G.boosts, "boost") + (G.best >= 2 ? ", best run " + G.best + " in a row" : ""), ""]],
      medals: medals,
      extra: missed.length ? reviewList(missed.length === 1 ? "The one to look at again" : "The ones to look at again", missed) : null,
      summary: (finished ? "Finished " + ordinal(place) + ". " : "") + right + " of " + plural(n, "question") + " right."
    });
    stage.classList.remove("is-running");
  }
  /* ========================================================= BLOCK ARENA
     A first person game in three blocky 3D maps. In each
     one four questions are answered by blasting the robot that carries the
     right answer, and a typed answer breaks the boss's shield. The game
     itself is static/js/arena/, joined into one file by build.py and fetched
     when a student presses Play. What is asked and what is right are decided
     here. The robots carry City Run's questions (the quiz's, This or That's,
     Memory Flash's pairs and Fact or Fib's statements) and, at Key Stage 3,
     Turbo Street's; the bosses ask the quiz's type in questions, Code Word's
     words and Memory Flash's terms. */
  var ARENA_STORE = "st-arena";
  // how many of each kind of question a run's twelve waves ask, without and with Turbo Street's questions
  var ARENA_MIX = { c: 4, m: 3, f: 3, p: 2 }, ARENA_MIX_RACE = { c: 4, m: 2, f: 2, p: 2, r: 2 };
  // and from level 3, when fewer questions have only two answers
  var ARENA_MIX_HARD = { c: 6, m: 3, f: 2, p: 1 }, ARENA_MIX_RACE_HARD = { c: 5, m: 2, f: 1, p: 1, r: 3 };
  var ARENA_FILL = ["c", "m", "f", "r", "p"];
  // how hard each kind is: the easiest fill the first level and the hardest the last
  var ARENA_HARD = { p: 1, f: 1, m: 2, r: 2, c: 3 }, ARENA_BOSS_HARD = { k: 1, w: 2, t: 3, s: 4 };
  var ARENA_ART = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="3" width="18" height="18" rx="3" fill="#7C3AED" stroke="#1E293B" stroke-width="1.4"/>' +
    '<rect x="6" y="8" width="12" height="7" fill="#1E293B"/><path d="M8.5 10.2v2.6M15.5 10.2v2.6" stroke="#FDE047" stroke-width="2"/><path d="M6 3V.8L9 3l3-2.2L15 3l3-2.2V3Z" fill="#FDE047" stroke="#1E293B" stroke-width="1"/></svg>';
  var ARENA_SIGHT = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="7.5" fill="none" stroke="#DC2626" stroke-width="2.2"/>' +
    '<circle cx="12" cy="12" r="2" fill="#DC2626"/><path d="M12 1.5v5M12 17.5v5M1.5 12h5M17.5 12h5" stroke="#1E293B" stroke-width="2.2" stroke-linecap="round"/></svg>';

  function arenaSaved() { return store.get(ARENA_STORE, {}) || {}; }
  /* Every question of a kind, by its id: the kind's letter and its number. */
  function arenaIds(kind) {
    var B = D.arena, list = kind === "c" ? B.c.map(function (t) { return t[0]; }) : kind === "p" ? B.p :
      kind === "k" ? B.k.map(function (t) { return t[0]; }) : kind === "y" ? B.y.map(function (y, i) { return i; }) :
      kind === "m" ? D.flash.p.map(function (p, i) { return i; }) : kind === "f" ? D.fib.map(function (f, i) { return i; }) :
      kind === "r" && D.race ? D.race.q.map(function (q, i) { return i; }) : [];
    return list.map(function (i) { return kind + i; });
  }
  /* A question asked is kept on this device, so the next run asks the
     others first. Once every question of a kind has been asked, that kind
     starts again. */
  function arenaSeen(id) {
    var all = arenaSaved(), seen = all.seen || {}, mine = (seen[D.key] || []).slice(), kind = id.charAt(0);
    if (mine.indexOf(id) < 0) mine.push(id);
    var ids = arenaIds(kind);
    if (ids.length && ids.every(function (x) { return mine.indexOf(x) > -1; })) {
      mine = mine.filter(function (x) { return x.charAt(0) !== kind || x === id; });
    }
    seen[D.key] = mine;
    all.seen = seen;
    store.set(ARENA_STORE, all);
  }
  function arenaThree(list) {
    for (var i = 2; i < list.length; i++) if (list[i].k === list[i - 1].k && list[i].k === list[i - 2].k) return true;
    return false;
  }
  /* The questions for one run: three bosses to type and twelve waves to
     blast. The bosses come first: one of each kind the lesson has, no two
     with the same answer, the easiest first. Then the waves, each kind in its
     share (ARENA_MIX). Questions this device has not asked yet come first,
     and so do the ones that give nothing away: no wave's right answer is a
     boss's answer, and no wave's words name it where that can be helped. A
     kind short of questions hands its places to the others. The easiest
     kinds fill the first level and the hardest the last, with no three of a
     kind in a row where that can be helped. */
  function arenaDeal() {
    var B = D.arena, seen = (arenaSaved().seen || {})[D.key] || [];
    function old(q) { return seen.indexOf(q.id) > -1; }
    function freshFirst(list) { return shuffle(list.filter(function (q) { return !old(q); })).concat(shuffle(list.filter(old))); }
    var pool = { k: [], w: [], t: [] };
    B.k.forEach(function (t) { pool.k.push({ id: "k" + t[0], k: "k", pair: t[0], q: D.flash.p[t[0]].b, a: t[1], x: "" }); });
    B.y.forEach(function (y, i) { pool[y.k === "w" ? "w" : "t"].push({ id: "y" + i, k: y.k, q: y.q, a: y.a, x: y.x, code: y.c }); });
    // on the harder levels some bosses ask a short answer instead, or all of them do
    var lv = G && G.task === "arena" ? G.lv : 1, typed = Math.min(B.l, RULES.arena.typed[lv - 1]);
    var bosses = !typed ? [] : pickShorts("arena", lv, typed).map(function (q) { return { id: "s" + askId(q), k: "s", q: q.q, a: q.a || [], x: q.x || "", code: q.c, sa: q }; });
    function clashes(b) { return bosses.some(function (o) { return (o.a.length && typedRight(b.a[0], o.a)) || (o.a.length && typedRight(o.a[0], b.a)) || alike(gist(b.q), gist(o.q)); }); }
    function takeBoss(kind, any) {
      var list = freshFirst(pool[kind]);
      for (var i = 0; i < list.length; i++) {
        if (bosses.indexOf(list[i]) < 0 && (any || !clashes(list[i]))) { bosses.push(list[i]); return; }
      }
    }
    ["k", "w", "t"].forEach(function (kind) { if (bosses.length < B.l) takeBoss(kind, false); });
    for (var n = 0; bosses.length < B.l && n < 12; n++) takeBoss(["w", "t", "k"][n % 3], n >= 6);
    bosses.sort(function (a, b) { return ARENA_BOSS_HARD[a.k] - ARENA_BOSS_HARD[b.k]; });

    var named = [];
    bosses.forEach(function (b) {
      b.a.forEach(function (a) {
        var w = plainAnswer(a).replace(/[^a-z0-9]+/g, " ").trim();
        if (/^[a-z][a-z ]{2,}$/.test(w) && named.indexOf(w) < 0) named.push(w);
      });
    });
    var kPairs = bosses.filter(function (b) { return b.k === "k"; }).map(function (b) { return b.pair; });
    function bad(q) {
      var s = " " + plainAnswer(stripTags(q.q)).replace(/[^a-z0-9]+/g, " ") + " ";
      if (named.some(function (w) { return s.indexOf(" " + w + " ") > -1; })) return true;
      if (typed && bosses.some(function (b) { return b.sa && alike(gist(b.q), gist(q.q)); })) return true;
      return q.ans !== undefined && bosses.some(function (b) { return b.a.length && typedRight(stripTags(q.ans), b.a); });
    }
    var cands = { c: [], p: [], m: [], f: [], r: [] };
    B.c.forEach(function (t) {
      var q = D.run.c[t[0]];
      cands.c.push({ id: "c" + t[0], k: "c", q: q.q, code: q.c, x: q.x, ans: q.o[0], wrongs: t[1].slice(1).map(function (j) { return q.o[j]; }) });
    });
    if (lv >= 3) (D.xq || []).forEach(function (q, i) { cands.c.push({ id: "x" + i, k: "c", q: q.q, x: q.x, ans: q.o[0], wrongs: q.o.slice(1) }); });
    B.p.forEach(function (i) {
      var q = D.run.p[i];
      cands.p.push({ id: "p" + i, k: "p", q: q.q, code: q.c, x: q.x, ans: q.o[0], wrongs: [q.o[1]] });
    });
    D.flash.p.forEach(function (p, i) { if (kPairs.indexOf(i) < 0) cands.m.push({ id: "m" + i, k: "m", pair: i, q: p.b, x: "", ans: p.a }); });
    D.fib.forEach(function (f, i) { cands.f.push({ id: "f" + i, k: "f", q: f.s, truth: !!f.t, x: f.x }); });
    if (D.race) D.race.q.forEach(function (r, i) { cands.r.push({ id: "r" + i, k: "r", q: r[0], x: "", ans: r[1], wrongs: [r[2], r[3]] }); });
    Object.keys(cands).forEach(function (kind) {
      var a = [], b = [], c = [], d = [];
      shuffle(cands[kind]).forEach(function (q) { (bad(q) ? (old(q) ? d : c) : (old(q) ? b : a)).push(q); });
      cands[kind] = a.concat(b, c, d);
    });
    var mix = lv >= 3 ? (D.race ? ARENA_MIX_RACE_HARD : ARENA_MIX_HARD) : D.race ? ARENA_MIX_RACE : ARENA_MIX, need = B.l * B.w, waves = [];
    Object.keys(mix).forEach(function (kind) {
      cands[kind].splice(0, mix[kind]).forEach(function (q) { if (waves.length < need) waves.push(q); });
    });
    [true, false].forEach(function (careful) {
      for (var round = 0; waves.length < need && round < 60; round++) {
        var took = false;
        ARENA_FILL.forEach(function (kind) {
          if (waves.length >= need || !cands[kind].length || (careful && bad(cands[kind][0]))) return;
          waves.push(cands[kind].shift());
          took = true;
        });
        if (!took) break;
      }
    });
    waves.forEach(function (q) { q.hard = ARENA_HARD[q.k] + (q.code ? 1 : 0) + Math.random() * 2; });
    waves.sort(function (a, b) { return a.hard - b.hard; });
    var order = waves;
    for (var k = 0; k < 80; k++) {
      order = [];
      for (var L = 0; L * B.w < waves.length; L++) order = order.concat(shuffle(waves.slice(L * B.w, (L + 1) * B.w)));
      if (!arenaThree(order)) break;
    }
    return { waves: order, bosses: bosses };
  }
  /* The answers a question's robots carry: the right one and up to two wrong
     ones, in any order. Fact or Fib's are always Fact, then Fib. */
  function arenaQuestion(q) {
    var out = { id: q.id, k: q.k, q: q.q, code: q.code, x: q.x };
    if (q.k === "f") { out.opts = [{ t: "Fact" }, { t: "Fib" }]; out.right = q.truth ? 0 : 1; out.fact = q.truth; out.kind = "Fact or fib"; return out; }
    if (q.k === "m") out.kind = D.pn[1];
    var taken = [plainAnswer(stripTags(q.ans))], wrongs = [];
    var pool = q.k === "m" ? D.flash.p.filter(function (p, j) { return j !== q.pair; }).map(function (p) { return p.a; }) : q.wrongs;
    shuffle(pool).forEach(function (w) {
      var s = plainAnswer(stripTags(w));
      if (wrongs.length < 2 && taken.indexOf(s) < 0) { taken.push(s); wrongs.push(w); }
    });
    var all = [q.ans].concat(wrongs), order = shuffle(all.map(function (o, j) { return j; }));
    out.opts = order.map(function (j) { return { t: all[j] }; });
    out.right = order.indexOf(0);
    return out;
  }
  /* The game's two files, fetched the first time they are wanted. */
  var arenaFiles = null;
  function arenaLoad() {
    if (window.MskArena) return Promise.resolve();
    if (arenaFiles) return arenaFiles;
    var box = document.getElementById("st-arena-files");
    arenaFiles = Promise.all(Array.prototype.map.call(box ? box.content.querySelectorAll("link, script") : [], function (n) {
      return new Promise(function (ok, no) {
        var css = n.tagName === "LINK", node = document.createElement(css ? "link" : "script");
        if (css) { node.rel = "stylesheet"; node.href = n.getAttribute("href"); } else node.src = n.getAttribute("src");
        node.onload = ok; node.onerror = no;
        document.head.appendChild(node);
      });
    })).then(function () { if (!window.MskArena) throw new Error("no game"); });
    arenaFiles.catch(function () { arenaFiles = null; });
    return arenaFiles;
  }
  function arenaSplash() {
    var game = G;
    label("Block Arena", D.where);
    ui.progChip.hidden = ui.ptsChip.hidden = ui.streak.hidden = true;
    var s = screen("st-splash");
    s.appendChild(el("h2", { tabindex: "-1", text: "Block Arena" }));
    s.appendChild(el("p", { class: "st-splash-sub", text: "Loading the arena…" }));
    focusFirst(s.querySelector("h2"));
    say("Loading Block Arena.");
    arenaLoad().then(function () { if (G === game) arenaPlay(); }, function () { if (G === game) arenaFail("The game did not load, so check your connection and try again."); });
  }
  function arenaFail(why) {
    if (!G || G.done) return;
    if (G.world) { G.world.destroy(); G.world = null; }
    arenaCover(false);
    var s = screen("st-splash");
    s.appendChild(el("h2", { tabindex: "-1", text: "Block Arena" }));
    s.appendChild(el("p", { class: "st-splash-sub", text: why }));
    var other = has("run") ? "run" : "quiz";
    s.appendChild(el("button", { class: "st-go", type: "button", html: ico("i-play") + " Play " + TASK_NAMES[other], onclick: function () { leave(false); begin(other); } }));
    say(why);
    focusFirst(s.querySelector("h2"));
  }
  /* The game fills the whole stage, so what is under it is out of reach. */
  function arenaCover(on) {
    var host = stage.querySelector(".st-arena-host");
    [".st-top", ".st-body"].forEach(function (c) { var n = stage.querySelector(c); if (n) n.inert = on; });
    if (!on) { if (host) stage.removeChild(host); return null; }
    host = el("div", { class: "st-arena-host" });
    stage.appendChild(host);
    return host;
  }
  function arenaPlay() {
    if (!window.MskArena.supported()) { arenaFail("Block Arena needs 3D graphics, which this browser does not have, so play another game or open it in a different browser."); return; }
    var waves = [], bosses = [], saved = arenaSaved(), set = saved.set || {}, A = D.arena, rec = (store.get(RECORDS, {}) || {})[recKey(BASE.key, "arena")];
    /* A level: its questions dealt, and what the game needs to know of it. */
    function tune() {
      var deal = arenaDeal();
      waves = deal.waves.slice(); bosses = deal.bosses.slice();
      return { n: G.lv, line: levelLine(), pace: paceNow(), time: rule("time"), rivals: rule("rivals"), threat: rule("threat"), boss: rule("boss") };
    }
    G.world = window.MskArena.play(arenaCover(true), {
      maps: A.m, rival: A.r, rounds: A.l, each: A.w, where: D.lesson, calm: calm(), timer: !!opts.timer, settings: set,
      level: tune(),
      levels: [1, 2, 3, 4, 5].map(function (n) { var l = levelRec(rec, n); return { n: n, said: l ? l.s + " of 3 diamonds" : "not played yet", gems: [0, 1, 2].map(function (g) { return gemIcon(!!l && g < l.s); }).join("") }; }),
      setLevel: function (n) { G.lv = n; D = levelData("arena", n); return tune(); },
      prize: "<b>" + A.g[0] + "</b> right answers win two diamonds, <b>" + A.g[1] + "</b> win three",
      save: function (s) { var all = arenaSaved(); all.set = s; store.set(ARENA_STORE, all); },
      sound: function () { return !!opts.sound; },
      setSound: function (on) { opts.sound = on; store.set(OPTS, opts); Array.prototype.forEach.call(lobby.querySelectorAll('[data-st-opt="sound"]'), function (b) { b.setAttribute("aria-pressed", String(on)); }); },
      next: function () { if (!waves.length) waves = arenaDeal().waves; var q = arenaQuestion(waves.shift()); arenaSeen(q.id); return q; },
      nextTyped: function () {
        if (!bosses.length) bosses = arenaDeal().bosses;
        var b = bosses.shift();
        if (b.sa) {
          askNote(b.sa);
          return { q: b.q, code: b.code, a: b.a, x: b.x, k: b.k, sa: b.sa, m: b.sa.m, ask: b.sa.k === "m" ? "Answer in a sentence" + (askNeed(b.sa) > 1 ? ", for " + askNeed(b.sa) + " points" : "") : "Type the answer" };
        }
        arenaSeen(b.id);
        return { q: b.q, code: b.code, a: b.a, x: b.x, k: b.k, ask: b.k === "k" ? "Type the " + D.pn[0].toLowerCase() : b.k === "w" ? "Type the word" : "Type the answer" };
      },
      /* true, or what to say of a miss */
      mark: function (v, q) {
        if (!q.m) return typedRight(v, q.a);
        var m = askMark(q.sa, v);
        return m.got >= askNeed(q.sa) || askHint(q.sa, m);
      },
      say: say,
      onLeave: function (ask) { leave(!!ask); },
      onFail: function () { arenaFail("The 3D graphics stopped, so play another game or reload the page."); },
      onEnd: arenaResults
    });
  }
  function arenaResults(res) {
    if (!G || G.done) return;
    G.world = null;
    arenaCover(false);
    var A = D.arena, all = A.l * (A.w + 1), stars = res.right >= A.g[1] ? 3 : res.right >= A.g[0] ? 2 : 1, medals = [];
    G.asked = 0;
    if (res.done) medals.push(["crown", "#CA8A04", "Arena champion", "All " + A.l + " bosses beaten"]);
    if (res.done && res.right === all) medals.push(["sweep", "#16A34A", "Perfect run", "All " + all + " answers right"]);
    if (res.best >= 5) medals.push(["fire", "#EA580C", "On fire", res.best + " right in a row"]);
    if (res.done && !res.outs) medals.push(["podium", "#7C3AED", "Untouchable", "Never tagged out"]);
    var missed = res.wrongs.map(function (q) {
      return q.q + ' <span class="st-res-ans">Answer: ' + (q.m ? q.m : q.a ? escHtml(q.a[0]) : q.opts[q.right].t) + "</span>";
    });
    taskResults({
      stars: stars, pts: res.pts, pct: res.right / all, mood: "cheer",
      title: !res.done ? "Match ended early: finish all " + A.l + " maps to win more" : stars === 3 ? "Block Arena champion" :
        stars === 2 ? "Sharp shooting" : "A good first match: try again to win more diamonds",
      rows: [[art("arena"), "Right answers", res.right + " of " + plural(all, "question"), ""],
             [ARENA_ART, "Bosses", res.bosses + " of " + A.l + " beaten", ""],
             [ARENA_SIGHT, "Robots out", plural(res.kos, "robot") + (res.outs ? ", tagged out " + (res.outs === 1 ? "once" : res.outs === 2 ? "twice" : plural(res.outs, "time")) : ", never tagged out"), ""]],
      medals: medals,
      extra: missed.length ? reviewList(missed.length === 1 ? "The one to look at again" : "The ones to look at again", missed) : null,
      summary: res.right + " of " + plural(all, "question") + " right, " + res.bosses + " of " + A.l + " bosses beaten."
    });
  }
  hooks.arenaDeal = function () { var d = arenaDeal(); return { waves: d.waves.map(arenaQuestion), bosses: d.bosses }; };
  hooks.arenaWorld = function () { return G && G.world; };

  hooks.raceDeal = function (mode) { return raceDeal(mode || "sprint"); };
  hooks.raceWorld = function () { return G && G.world; };

  hooks.rollDeal = function () { return rollDeal({}); };
  hooks.rollWorld = function () { return G && G.world; };

  hooks.runDeal = function () { return runDeal(); };
  hooks.runWorld = function () { return G && G.world; };
  hooks.runRead = function (q) { return runRead(q); };

  hooks.oddDeal = function () { return oddDeal(); };
  hooks.fibDeal = function () { return fibDeal(); };

  hooks.data = BASE;
  hooks.now = function () { return D; };
  hooks.RULES = RULES;
  hooks.levelTasks = function () { return TASKS.filter(has); };
  hooks.record = function (task) { return (store.get(RECORDS, {}) || {})[recKey(BASE.key, task)]; };
  /* For the browser tests: run something as if a game were open at a level,
     and put a short answer of one kind over the screen that is up. */
  hooks.play = function (task, n, fn) {
    var was = [D, G];
    D = levelData(task, n); G = { task: task, lv: n };
    try { return fn(); } finally { D = was[0]; G = was[1]; }
  };
  hooks.askNow = function (kind) {
    var q = pick((BASE.sa || []).filter(function (x) { return x.k === kind; }));
    if (!G || !q) return false;
    G.sa = [q]; G.asked = 0;
    askShort(function () { G.asked = 0; });
    return true;
  };
  hooks.level = function (task, n) { return levelData(task, n); };
  hooks.askMark = function (q, text) { return askMark(q, text); };
  hooks.pickShorts = function (task, lv) { var was = D; D = levelData(task, lv); var out = pickShorts(task, lv, ASKS[lv - 1]); D = was; return out; };
  hooks.state = function () { return G; };
})();
