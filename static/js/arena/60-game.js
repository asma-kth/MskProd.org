/* Block Arena: the game.

   Three maps, five questions in each. Four of them are answered by blasting
   the robot that carries the right answer; the fifth is typed, to break the
   boss's shield. A wrong robot costs points and raises the threat, then the
   right one is lit up so it is always the last thing learnt. Rivals with no
   letter are free to blast.

   stretch.js gives it the questions and the way typed answers are marked, and
   hears the result. play(host, cfg) starts it; see the end of this file. */
var LETTERS = "ABC", COLOURS = { A: "#2F9BFF", B: "#FFB020", C: "#F0519F" };
var MAP_ORDER = ["board", "keep", "frost", "temple", "neon"];
var PTS = { right: 100, fast: 50, streak: 20, rival: 10, boss: 200, wrong: -50, out: -20, after: 25 };

function supported() { try { var c = document.createElement("canvas"); return !!c.getContext("webgl2"); } catch (e) { return false; } }

/* ---------------------------------------------------------------- sound */
function Sound(on) { this.on = on; this.ctx = null; this.last = {}; }
Sound.prototype = {
  ready: function () {
    if (!this.on()) return null;
    if (!this.ctx) { var A = window.AudioContext || window.webkitAudioContext; if (!A) return null; try { this.ctx = new A(); } catch (e) { return null; }
      var c = this.ctx, b = c.createBuffer(1, c.sampleRate * 0.5, c.sampleRate), d = b.getChannelData(0); for (var i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; this.noise = b; this.out = c.createGain(); this.out.gain.value = 0.55; this.out.connect(c.destination); }
    if (this.ctx.state === "suspended") this.ctx.resume();
    return this.ctx;
  },
  tone: function (f0, f1, dur, type, vol, wait) {
    var c = this.ready(); if (!c) return; var t = c.currentTime + (wait || 0), o = c.createOscillator(), g = c.createGain();
    o.type = type; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(Math.max(20, f1), t + dur);
    g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + dur); o.connect(g); g.connect(this.out); o.start(t); o.stop(t + dur + 0.02);
  },
  hiss: function (f, q, dur, vol, type, wait) {
    var c = this.ready(); if (!c) return; var t = c.currentTime + (wait || 0), s = c.createBufferSource(), b = c.createBiquadFilter(), g = c.createGain();
    s.buffer = this.noise; b.type = type || "bandpass"; b.frequency.value = f; b.Q.value = q; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    s.connect(b); b.connect(g); g.connect(this.out); s.start(t, Math.random() * 0.2, dur + 0.05);
  },
  play: function (n, near) {
    if (!this.on()) return;
    var now = performance.now(); if (this.last[n] && now - this.last[n] < 28) return; this.last[n] = now;
    var v = near === undefined ? 1 : near, s = this;
    ({
      pulse: function () { s.tone(880, 190, 0.09, "square", 0.10); s.hiss(2600, 0.8, 0.05, 0.16); },
      burst: function () { s.tone(240, 60, 0.2, "sawtooth", 0.18); s.hiss(900, 0.5, 0.18, 0.5, "lowpass"); },
      scope: function () { s.tone(1500, 90, 0.26, "sawtooth", 0.16); s.hiss(1800, 0.6, 0.22, 0.34); },
      rapid: function () { s.tone(1180, 330, 0.055, "square", 0.075); s.hiss(3800, 1, 0.035, 0.12); },
      rival: function () { s.tone(320, 120, 0.14, "square", 0.05 * v); },
      hit: function () { s.tone(1500, 1250, 0.045, "square", 0.07); }, head: function () { s.tone(2100, 1700, 0.07, "square", 0.08); },
      shield: function () { s.tone(620, 900, 0.09, "sine", 0.12); },
      ko: function () { s.hiss(700, 0.6, 0.28, 0.4); s.tone(300, 70, 0.25, "square", 0.10); [660, 880, 1320].forEach(function (f, i) { s.tone(f, f, 0.09, "triangle", 0.12, i * 0.05); }); },
      boom: function () { s.hiss(300, 0.4, 0.5, 0.9, "lowpass"); s.tone(160, 30, 0.7, "sawtooth", 0.22); },
      right: function () { [523, 659, 784, 1046].forEach(function (f, i) { s.tone(f, f, 0.16, "triangle", 0.16, i * 0.07); }); },
      wrong: function () { s.tone(300, 180, 0.22, "square", 0.09); s.tone(220, 110, 0.32, "square", 0.08, 0.14); },
      hurt: function () { s.tone(190, 90, 0.16, "sawtooth", 0.13); }, out: function () { s.tone(420, 60, 0.7, "sawtooth", 0.14); },
      jump: function () { s.tone(300, 430, 0.09, "sine", 0.07); }, land: function () { s.hiss(260, 0.6, 0.09, 0.28, "lowpass"); }, step: function () { s.hiss(420 + Math.random() * 160, 0.8, 0.05, 0.10, "lowpass"); },
      slide: function () { s.hiss(1100, 0.5, 0.35, 0.15); }, pad: function () { s.tone(240, 980, 0.3, "triangle", 0.16); },
      reload: function () { s.hiss(2400, 2, 0.05, 0.18); s.hiss(1700, 2, 0.05, 0.18, "bandpass", 0.32); }, loaded: function () { s.hiss(3000, 2, 0.04, 0.2); s.tone(700, 1000, 0.05, "square", 0.05); }, swap: function () { s.hiss(2000, 1.4, 0.06, 0.16); },
      boss: function () { [98, 98, 131, 87].forEach(function (f, i) { s.tone(f, f, 0.24, "sawtooth", 0.14, i * 0.17); }); }, shatter: function () { s.hiss(5200, 0.7, 0.35, 0.4); [1800, 2300, 1500, 2700].forEach(function (f, i) { s.tone(f, f * 0.8, 0.12, "triangle", 0.09, i * 0.04); }); },
      count: function () { s.tone(620, 620, 0.12, "triangle", 0.15); }, go: function () { s.tone(930, 1240, 0.28, "triangle", 0.18); }
    }[n] || function () {})();
  }
};

/* ------------------------------------------------------------ the page */
function el(tag, cls, kids, attrs) {
  var n = document.createElement(tag); if (cls) n.className = cls;
  Object.keys(attrs || {}).forEach(function (k) { var v = attrs[k]; if (v === null || v === undefined || v === false) return; if (k === "text") n.textContent = v; else if (k === "html") n.innerHTML = v; else if (k.slice(0, 2) === "on") n.addEventListener(k.slice(2), v); else n.setAttribute(k, v === true ? "" : v); });
  (kids || []).forEach(function (c) { if (c) n.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
  return n;
}
function plainText(html) { var d = document.createElement("div"); d.innerHTML = html; return (d.textContent || "").replace(/\s+/g, " ").trim(); }
var TICK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 12.5l5 5 10-11" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
var CROSS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/></svg>';
var PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14M16 5v14" stroke="currentColor" stroke-width="4" stroke-linecap="round"/></svg>';
var HEART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6Z" fill="currentColor"/></svg>';
var BOLT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 2 5 13.5h6L9.5 22 19 9.5h-6.2Z" fill="currentColor"/></svg>';

function play(host, cfg) {
  var set = cfg.settings || {}, calm = !!cfg.calm, touch = window.matchMedia && window.matchMedia("(pointer: coarse)").matches && !window.matchMedia("(pointer: fine)").matches;
  if (typeof set.peace !== "boolean") set.peace = false;
  if (typeof set.help !== "boolean") set.help = true;
  if (typeof set.keys !== "boolean") set.keys = false;
  if (!(set.speed >= 1 && set.speed <= 10)) set.speed = 5;
  if (!BLASTERS[set.gun]) set.gun = "pulse";
  // the level: pace of the robots, share of the time, extra rivals, least threat and the boss's strength
  var LV = cfg.level || { n: 1, pace: 1, time: 1, rivals: 0, threat: 1, boss: 1 };
  var ROUNDS = cfg.rounds, PER_ROUND = cfg.each, KIND = { bug: "Bug", virus: "Virus", glitch: "Glitch" }[cfg.rival] || "Glitch";
  var snd = new Sound(function () { return cfg.sound(); });
  var G = { state: "lobby", round: 0, q: null, n: 0, pts: 0, right: 0, asked: 0, kos: 0, outs: 0, fast: 0, streak: 0, best: 0, bosses: 0, wrongs: [], threat: 1, top: 1, paused: false, dead: false, queue: [], clock: 0, typedOk: 0 };
  var U = {}, mot = { sx: 0, sy: 0, dip: 0, calm: calm, time: 0 }, shake = 0, raf = 0, last = 0, w = null, R = null, lookX = 0, lookY = 0, held = {}, locked = false, wantLock = false, dragging = null, frames = [], slowT = 0, labels = [], ids = cfg.maps.slice(0, ROUNDS);

  /* ------------------------------------------------------------- layout */
  U.canvas = el("canvas", "ba-canvas", [], { "aria-hidden": "true" });
  U.tags = el("div", "ba-tags", [], { "aria-hidden": "true" });
  U.cross = el("div", "ba-cross", [el("i"), el("i"), el("i"), el("i"), el("b")], { "aria-hidden": "true" });
  U.scopeView = el("div", "ba-scope", [], { "aria-hidden": "true", hidden: true });
  U.hurt = el("div", "ba-hurt", [], { "aria-hidden": "true" });
  U.pts = el("b", "", [], { text: "0" }); U.rightN = el("b", "", [], { text: "0" }); U.streak = el("span", "ba-streak", [], { hidden: true });
  U.score = el("div", "ba-score", [el("div", "ba-pts", [el("small", "", ["Points"]), U.pts]), el("div", "ba-rights", [el("span", "", [], { html: TICK }), U.rightN]), U.streak]);
  U.feed = el("ul", "ba-feed", [], { "aria-hidden": "true" });
  U.pause = el("button", "ba-pause", [], { type: "button", hidden: true, html: PAUSE, "aria-label": "Pause. Key P", onclick: function () { pause(true); } });
  U.kick = el("p", "ba-kick"); U.qt = el("p", "ba-qt"); U.code = el("div", "ba-code", [], { hidden: true }); U.opts = el("div", "ba-opts"); U.fuse = el("div", "ba-fuse", [el("i")], { "aria-hidden": "true" });
  U.card = el("div", "ba-card", [U.kick, U.qt, U.code, U.opts, U.fuse], { hidden: true });
  U.bossBar = el("div", "ba-bossbar", [el("b", "", [KIND + " King"]), el("span", "", [el("i")])], { hidden: true, "aria-hidden": "true" });
  U.toast = el("div", "ba-toasts", [], { "aria-hidden": "true" });
  U.why = el("div", "ba-why", [], { hidden: true }); U.tip = el("p", "ba-tip", [], { hidden: true, "aria-hidden": "true" });
  U.hpN = el("b", "", [], { text: "100" }); U.hpBar = el("i"); U.threat = el("span"); var threatBox = el("div", "ba-threat", ["Threat", U.threat]);
  U.hp = el("div", "ba-hp", [threatBox, el("div", "ba-hpbox", [el("span", "ba-hpico", [], { html: HEART }), U.hpN, el("span", "ba-hpbar", [U.hpBar])])], { "aria-hidden": "true" });
  U.gunN = el("small"); U.ammo = el("b"); U.mag = el("span"); U.guns = el("div", "ba-guns");
  U.gun = el("div", "ba-gun", [U.guns, el("div", "ba-ammo", [U.gunN, el("div", "", [U.ammo, U.mag])])]);
  U.panel = el("div", "ba-panel", [], { hidden: true }); U.over = el("div", "ba-panel is-over", [], { hidden: true });
  U.hud = el("div", "ba-hud", [U.tags, U.scopeView, U.hurt, U.cross, U.score, U.feed, el("div", "ba-top", [U.card, U.bossBar, U.toast]), U.why, U.tip, U.hp, U.gun], { hidden: true });
  U.pads = touchPads();
  U.root = el("div", "ba" + (touch ? " is-touch" : ""), [U.canvas, U.hud, U.pads, U.panel, U.pause, U.over], { tabindex: "-1", "data-calm": calm });
  host.appendChild(U.root);

  ARMOURY.forEach(function (g, i) {
    var b = el("button", "ba-gunbtn", [el("img", "", [], { alt: "", width: 72, height: 40, "data-gun": g }), el("kbd", "", [set.keys ? "" : String(i + 1)])], { type: "button", "aria-label": BLASTERS[g].name + " blaster", onclick: function () { w.swap(g); focusView(); } });
    b.style.setProperty("--g", BLASTERS[g].colour); U.guns.appendChild(b);
  });
  for (var k = 0; k < 5; k++) U.threat.appendChild(el("i"));

  try { R = new Renderer(U.canvas); } catch (e) { R = null; }
  if (!R || !R.gl) { cfg.onFail(); return { destroy: function () { if (U.root.parentNode) host.removeChild(U.root); }, key: function () { return false; } }; }
  R.scale = 1;

  /* A small picture of each blaster, for its button: drawn once on black and
     once on white, which tells how solid each point is. */
  function portraits() {
    var c = U.canvas, was = [c.style.width, c.style.height], out = {}, pw = 288, ph = 160;
    c.style.width = pw + "px"; c.style.height = ph + "px";
    function shot(g, bare) {
      R.begin();
      var k = 1.28 / (0.4 - GUNS[g].tip), f = joint(frame(24, 40, 23.1, 0, 1), 0, 0.03, 0, 0.16, -1.12, 0);
      f = joint(f, 0, 0, -(GUNS[g].tip + 0.4) / 2 * k, 0, 0, 0); drawBlaster(R, f, g, k, true, 0);
      R.draw({ x: 24, y: 40, z: 24, yaw: 0, pitch: 0, fov: 1, time: 0, bare: bare });
      var p = el("canvas"); p.width = pw; p.height = ph; var x = p.getContext("2d"); x.drawImage(c, 0, 0, pw, ph); return { p: p, x: x, d: x.getImageData(0, 0, pw, ph) };
    }
    ARMOURY.forEach(function (g) {
      var a = shot(g, 0), b = shot(g, 1), d = a.d.data, e = b.d.data;
      for (var i = 0; i < d.length; i += 4) {
        var al = clamp(255 - (e[i] - d[i] + e[i + 1] - d[i + 1] + e[i + 2] - d[i + 2]) / 3, 0, 255);
        for (var k = 0; k < 3; k++) d[i + k] = al ? Math.min(255, d[i + k] * 255 / al) : 0;
        d[i + 3] = al;
      }
      a.x.putImageData(a.d, 0, 0); out[g] = a.p.toDataURL();
    });
    c.style.width = was[0]; c.style.height = was[1];
    return out;
  }
  var RGB = { bug: unit("#4E9A3F"), virus: unit("#8A3FC0"), glitch: MAROON };
  function setGunPictures(root) { Array.prototype.forEach.call(root.querySelectorAll("img[data-gun]"), function (n) { n.src = U.pics[n.getAttribute("data-gun")]; }); }

  /* ---------------------------------------------------------------- maps */
  function load(i) {
    var map = buildMap(ids[i]);
    R.setMap(map);
    w = new World(map, { on: hear, help: set.help ? (touch ? 0.11 : 0.052) : 0, peace: set.peace, calm: calm, pace: LV.pace });
    w.p.gun = set.gun;
    w.place();
    U.root.style.setProperty("--accent", map.def.accent);
  }

  /* --------------------------------------------------------------- panels */
  function panel(cls, kids, focus, node) {
    node = node || U.panel;
    node.className = "ba-panel " + cls; node.innerHTML = ""; node.hidden = false;
    var box = el("div", "ba-box", kids, { role: "group" }); node.appendChild(box);
    if (focus) try { focus.focus({ preventScroll: true }); } catch (e) { /* the timer tries again */ }
    if (focus) setTimeout(function () { if (document.activeElement === focus) return; try { focus.focus({ preventScroll: true }); } catch (e) { focus.focus(); } }, 40);
    return box;
  }
  function closePanel() { U.panel.hidden = true; U.panel.innerHTML = ""; }
  function toggle(key, name, note, get, change) {
    var b = el("button", "ba-toggle", [el("span", "", [el("b", "", [name]), el("small", "", [note])]), el("i", "", [], { "aria-hidden": "true" })], { type: "button", "aria-pressed": String(get()) });
    b.addEventListener("click", function () { change(!get()); b.setAttribute("aria-pressed", String(get())); cfg.save(set); });
    return b;
  }
  function options() {
    var s = el("input", "", [], { type: "range", min: 1, max: 10, step: 1, value: set.speed, id: "ba-speed" });
    s.addEventListener("input", function () { set.speed = Number(s.value); cfg.save(set); });
    return el("div", "ba-options", [
      toggle("sound", "Sound", "Blasters and bleeps", function () { return cfg.sound(); }, function (v) { cfg.setSound(v); }),
      toggle("help", "Aim help", "Pulls close shots on target", function () { return set.help; }, function (v) { set.help = v; if (w) w.o.help = v ? (touch ? 0.11 : 0.052) : 0; }),
      toggle("peace", "Peaceful rivals", "They never fire at you", function () { return set.peace; }, function (v) { set.peace = v; if (w) w.o.peace = v; }),
      toggle("keys", "Answer with 1, 2, 3", "Sends a homing shot at A, B or C", function () { return set.keys; }, function (v) { set.keys = v; paintKeys(); }),
      el("label", "ba-speed", [el("b", "", ["Look speed"]), s], { for: "ba-speed" })]);
  }
  function paintKeys() { Array.prototype.forEach.call(U.guns.querySelectorAll("kbd"), function (n, i) { n.textContent = set.keys ? "" : String(i + 1); }); U.root.classList.toggle("is-keys", set.keys); if (G.q) paintOptions(); }

  function lobby() {
    var picks = el("div", "ba-picks", [], { role: "group", "aria-label": "Choose your blaster" });
    ARMOURY.forEach(function (g) {
      var b = el("button", "ba-pick", [el("img", "", [], { alt: "", width: 144, height: 80, "data-gun": g }), el("b", "", [BLASTERS[g].name]), el("small", "", [BLASTERS[g].note])], { type: "button", "aria-pressed": String(set.gun === g) });
      b.style.setProperty("--g", BLASTERS[g].colour);
      b.addEventListener("click", function () { set.gun = g; w.p.gun = g; cfg.save(set); snd.play("swap"); Array.prototype.forEach.call(picks.children, function (c) { c.setAttribute("aria-pressed", String(c === b)); }); });
      picks.appendChild(b);
    });
    var line = el("p", "ba-lvline", [], { role: "status" }), lvls = el("div", "ba-lvls", [], { role: "group", "aria-label": "Level" });
    function sayLevel() { line.innerHTML = "<b>Level " + LV.n + ":</b> " + esc(LV.line || "") + "."; }
    (cfg.levels || []).forEach(function (l) {
      var b = el("button", "ba-lvl", [el("small", "", ["Level"]), el("b", "", [String(l.n)]), el("span", "ba-lvgems", [], { html: l.gems, "aria-hidden": "true" })], { type: "button", "aria-pressed": String(l.n === LV.n), "aria-label": "Level " + l.n + ": " + l.said });
      b.addEventListener("click", function () {
        if (l.n === LV.n) return;
        LV = cfg.setLevel(l.n); w.o.pace = LV.pace; setThreat(LV.threat); snd.play("swap"); sayLevel();
        Array.prototype.forEach.call(lvls.children, function (c) { c.setAttribute("aria-pressed", String(c === b)); });
      });
      lvls.appendChild(b);
    });
    sayLevel();
    var keys = el("p", "ba-keys", [], { html: touch ? "<span><kbd>Left thumb</kbd> move</span><span><kbd>Right thumb</kbd> look</span><span><kbd>Buttons</kbd> fire, jump, slide</span>" :
      "<span><kbd>W</kbd><kbd>A</kbd><kbd>S</kbd><kbd>D</kbd> move</span><span><kbd>Mouse</kbd> or <kbd>arrow keys</kbd> look</span><span><kbd>Click</kbd> or <kbd>F</kbd> fire</span><span><kbd>Space</kbd> jump</span><span><kbd>Shift</kbd> slide</span><span><kbd>P</kbd> pause</span>" });
    var go = el("button", "ba-go", ["Play"], { type: "button", onclick: function () { start(); } });
    var more = el("details", "ba-more", [el("summary", "", ["Options"]), options()]);
    panel("is-lobby", [
      el("p", "ba-tag", [cfg.where]), el("h2", "", ["Block Arena"], { tabindex: "-1" }), el("p", "ba-line", ["Blast the robot carrying the right answer."]),
      lvls, line, picks, go, keys, more, el("p", "ba-prize", [], { html: cfg.prize }),
      el("button", "ba-link", ["Leave"], { type: "button", onclick: function () { cfg.onLeave(false); } })], go);
    setGunPictures(picks);
    cfg.say("Block Arena, level " + LV.n + ". Blast the robot carrying the right answer. " + (touch ? "" : "For play with three keys and no aiming, turn on Answer with 1, 2, 3 in Options."));
  }

  function start() {
    closePanel(); U.hud.hidden = U.pause.hidden = false; U.pads.hidden = !touch; snd.ready(); lock();
    focusView(); openRound(0);
  }
  function focusView() { try { U.root.focus({ preventScroll: true }); } catch (e) { U.root.focus(); } }

  /* ---------------------------------------------------------------- rounds */
  function openRound(i) {
    G.round = i; G.n = 0; G.state = "count"; G.q = null;
    if (i > 0) load(i);
    G.keyT = 0; // a new map starts its clock again
    w.p.ammo[w.p.gun] = w.gun().mag; w.threat = G.threat;
    U.card.hidden = true; U.bossBar.hidden = true; clearTags();
    var name = w.map.def.name, big = el("div", "ba-intro", [el("small", "", ["Map " + (i + 1) + " of " + ROUNDS]), el("b", "", [name]), el("span", "ba-count", ["3"])]);
    U.root.appendChild(big); cfg.say("Map " + (i + 1) + " of " + ROUNDS + ": " + name + ".");
    var n = 3;
    (function tick() {
      if (G.dead) return;
      if (G.paused) { setTimeout(tick, 200); return; }
      if (n === 0) { U.root.removeChild(big); snd.play("go"); addRivals(); nextQuestion(); return; }
      big.lastChild.textContent = String(n); snd.play("count"); n -= 1; setTimeout(tick, calm ? 700 : 620);
    })();
  }
  function rivalsWanted() { return Math.min(LV.rivals > 1 ? 7 : 6, 1 + LV.rivals + G.round + Math.ceil(G.threat / 2)); }
  function addRivals() { var have = w.bots.filter(function (b) { return b.kind === "rival" && !b.gone; }).length; for (var i = have; i < rivalsWanted(); i++) w.add("rival", { rgb: RGB[cfg.rival] || MAROON, look: cfg.rival, near: 14, far: 30, apart: 5 }); }
  function readTime(q) { var n = plainText(q.q).length + q.opts.reduce(function (s, o) { return s + plainText(o.t).length; }, 0), l = q.code ? q.code.split("\n").length : 0; return clamp(1.6 + n * 0.042 + l * 1.1, 2.6, 10) * (calm ? 1.4 : 1); }

  function nextQuestion() {
    if (G.dead) return;
    G.n += 1;
    if (G.n > PER_ROUND) { bossTime(); return; }
    var q = cfg.next(); G.q = q; G.state = "play"; G.missed = false; G.at = w.t; G.asked += 1;
    var read = readTime(q) * (1 + LV.time) / 2; w.hold = Math.max(w.hold, read); G.limit = read + 22 * LV.time; G.left = G.limit;
    w.clear("answer", true); clearTags();
    q.opts.forEach(function (o, i) {
      var L = LETTERS.charAt(i), b = w.add("answer", { look: ids[G.round], letter: L, i: i, rgb: unit(COLOURS[L]), near: 9, far: 20, view: true, apart: 6 });
      addTag(b, o.t);
    });
    showCard(q);
    cfg.say(U.kick.textContent + ". " + plainText(q.q) + " " + (q.code ? plainText(q.code) + " " : "") + q.opts.map(function (o, i) { return LETTERS.charAt(i) + ": " + plainText(o.t); }).join(". ") + ".");
  }
  function showCard(q) {
    U.kick.textContent = "Question " + ((G.round * (PER_ROUND + 1)) + G.n) + " of " + ROUNDS * (PER_ROUND + 1) + (q.kind ? " · " + q.kind : "");
    U.qt.innerHTML = q.q;
    U.code.hidden = !q.code; U.code.innerHTML = q.code ? "<pre><code>" + q.code + "</code></pre>" : "";
    paintOptions(); U.card.hidden = false; U.card.classList.remove("is-in"); void U.card.offsetWidth; U.card.classList.add("is-in"); U.why.hidden = true;
    fitCard();
  }
  function fitCard() { U.card.classList.remove("is-long", "is-longer"); if (U.card.offsetHeight > U.root.clientHeight * 0.3) U.card.classList.add("is-long"); if (U.card.offsetHeight > U.root.clientHeight * 0.36) U.card.classList.add("is-longer"); }
  function paintOptions() {
    if (!G.q || !G.q.opts) return;
    U.opts.innerHTML = "";
    G.q.opts.forEach(function (o, i) {
      var L = LETTERS.charAt(i), out = G.missed && i !== G.q.right, b = el(set.keys ? "button" : "div", "ba-opt" + (out ? " is-out" : G.missed ? " is-it" : ""), [el("b", "", [L]), el("span", "", [], { html: o.t })], set.keys ? { type: "button", "aria-label": "Send a shot at " + L + ": " + plainText(o.t) + ". Key " + (i + 1) } : {});
      b.style.setProperty("--c", COLOURS[L]);
      if (set.keys) { b.appendChild(el("kbd", "", [String(i + 1)])); b.addEventListener("click", function () { homing(i); }); }
      U.opts.appendChild(b);
    });
  }
  /* Answering with 1, 2 or 3: a shot that finds its own way. */
  function homing(i) {
    if (G.state !== "play" || G.paused || w.p.out > 0) return;
    if (w.t < (G.keyT || 0)) return;
    G.keyT = w.t + 0.7;
    var b = w.bots.filter(function (x) { return x.kind === "answer" && !x.gone && x.i === i; })[0];
    if (!b) return;
    var p = w.p; p.yaw = turnTo(p.yaw, Math.atan2(-(b.x - p.x), -(b.z - p.z)), 9); p.pitch = clamp(Math.atan2(b.y + 1.1 - p.y - EYE, Math.hypot(b.x - p.x, b.z - p.z)), -1.4, 1.4); p.kick = 1;
    w.trails.push({ x: p.x, y: p.y + EYE, z: p.z, d: w.aim(), t: Math.hypot(b.x - p.x, b.y - p.y, b.z - p.z), at: 1, wall: null, gun: p.gun }); snd.play(p.gun);
    setTimeout(function () { if (!G.dead && G.state === "play" && !b.gone) w.hit(b, 999, false); }, 120);
  }

  /* -------------------------------------------------------- what happened */
  function points(n, why) {
    G.pts = Math.max(0, G.pts + n); U.pts.textContent = G.pts.toLocaleString("en-GB");
    U.pts.parentNode.classList.remove("is-up", "is-down"); void U.pts.offsetWidth; U.pts.parentNode.classList.add(n < 0 ? "is-down" : "is-up");
  }
  function feed(text, cls) { var li = el("li", cls || "", [text]); U.feed.insertBefore(li, U.feed.firstChild); while (U.feed.children.length > 4) U.feed.removeChild(U.feed.lastChild); setTimeout(function () { if (li.parentNode) li.parentNode.removeChild(li); }, 4200); }
  function toast(big, small, cls, ms) { U.toast.innerHTML = ""; var t = el("div", "ba-toast " + (cls || ""), [el("b", "", [big]), small ? el("span", "", [small]) : null]); U.toast.appendChild(t); clearTimeout(U.toastT); U.toastT = setTimeout(function () { if (t.parentNode) t.parentNode.removeChild(t); }, ms || 1500); }
  function why(html, cls, ms) { U.why.className = "ba-why " + (cls || ""); U.why.innerHTML = html; U.why.hidden = false; clearTimeout(U.whyT); U.whyT = setTimeout(function () { U.why.hidden = true; }, ms || 5200); }
  function setThreat(n) { G.threat = clamp(n, LV.threat, 5); G.top = Math.max(G.top, G.threat); w.threat = G.threat; Array.prototype.forEach.call(U.threat.children, function (c, i) { c.className = i < G.threat ? "is-on" : ""; }); }
  function answerOf(q) { return (q.fact !== undefined ? "<b>It is a " + (q.fact ? "fact" : "fib") + ".</b>" : "<b>" + LETTERS.charAt(q.right) + ": " + q.opts[q.right].t + "</b>" + (/[.!?]$/.test(plainText(q.opts[q.right].t)) ? "" : ".")) + (q.x ? " " + q.x : ""); }

  function answered(b) {
    var q = G.q;
    if (G.state !== "play" || !q) return;
    if (b.i === q.right) {
      G.state = "between"; setTagsGone(b);
      if (!G.missed) {
        var quick = cfg.timer ? clamp(G.left / G.limit, 0, 1) : 0, gain = PTS.right + Math.round(PTS.fast * quick / 5) * 5 + Math.min(5, G.streak) * PTS.streak;
        G.right += 1; G.streak += 1; G.best = Math.max(G.best, G.streak); if (quick > 0.6) G.fast += 1;
        points(gain); U.rightN.textContent = String(G.right); snd.play("right");
        toast(["Correct!", "Spot on!", "Nailed it!", "Brilliant!", "Superb!"][Math.floor(Math.random() * 5)], "+" + gain, "is-ok"); feed("Answer " + b.letter + " +" + gain, "is-ok");
        if (G.streak % 3 === 0) setThreat(G.threat - 1);
        cfg.say("Correct. Plus " + gain + " points.");
      } else { points(PTS.after); snd.play("ko"); toast("Got it!", "+" + PTS.after, "is-ok"); cfg.say("Got it."); }
      U.streak.hidden = G.streak < 2; U.streak.textContent = G.streak + " in a row";
      if (q.x && !G.missed) why('<span class="ba-ok">' + TICK + "</span><span>" + answerOf(q) + "</span>", "is-ok", 4600);
      w.clear("answer", false); w.hold = Math.max(w.hold, 1.2);
      later(1500, nextQuestion);
    } else {
      // a wrong robot: lose points, more threat, and the right one lights up
      snd.play("wrong"); shake = calm ? 0 : 0.35;
      if (!G.missed) { G.missed = true; G.streak = 0; G.wrongs.push(q); points(PTS.wrong); setThreat(G.threat + 1); addRivals(); }
      U.streak.hidden = true;
      var L = LETTERS.charAt(q.right);
      toast("Not " + b.letter, -PTS.wrong + " points lost", "is-bad"); feed("Wrong robot: " + -PTS.wrong + " lost", "is-bad");
      why('<span class="ba-no">' + CROSS + "</span><span>" + (q.fact !== undefined ? answerOf(q) : "The answer is " + answerOf(q)) + " <em>Now catch " + L + "!</em></span>", "is-bad", 9000);
      cfg.say("Not " + b.letter + ". " + plainText(answerOf(q)) + " Now catch " + L + ".");
      w.bots.forEach(function (x) { if (x.kind !== "answer" || x.gone) return; if (x.i === q.right) x.beacon = true; else { x.gone = true; w.burst(x, true); } });
      paintOptions(); w.hold = Math.max(w.hold, 2.4);
    }
  }

  function hear(name, d) {
    if (G.dead) return;
    if (name === "shot") { snd.play(d); if (!calm && d !== "rapid") shake = Math.max(shake, d === "pulse" ? 0.02 : 0.09); mot.flash = 0.05; }
    else if (name === "hit") { snd.play(d.head ? "head" : "hit"); mark(d.ko ? "is-ko" : d.head ? "is-head" : ""); if (d.b.kind === "boss") paintBoss(d.b); number(d); }
    else if (name === "shielded") { snd.play("shield"); }
    else if (name === "ko") {
      var b = d.b; snd.play(b.kind === "boss" ? "boom" : "ko"); G.kos += 1;
      if (b.kind === "rival") { points(PTS.rival); feed((d.head ? "Head shot! " : "") + KIND + " out +" + PTS.rival); later(4200 - G.threat * 400, function () { if (G.state === "play" || G.state === "between") addRivals(); }); }
      else if (b.kind === "answer") answered(b);
      else bossDown(b);
    }
    else if (name === "hurt") { snd.play("hurt"); shake = calm ? 0 : Math.max(shake, 0.14); var h = el("i"); h.style.transform = "rotate(" + (-d.a * 57.3).toFixed(0) + "deg)"; U.hurt.appendChild(h); setTimeout(function () { if (h.parentNode) h.parentNode.removeChild(h); }, 700); }
    else if (name === "out") { snd.play("out"); G.outs += 1; points(PTS.out); G.streak = 0; U.streak.hidden = true; toast("Tagged!", -PTS.out + " points lost", "is-bad", 2000); cfg.say("Tagged. Back in two seconds."); w.keys.fire = false; }
    else if (name === "back") { cfg.say("Back in."); }
    else if (name === "rivalShot") { snd.play("rival", clamp(1 - Math.hypot(d.x - w.p.x, d.z - w.p.z) / 34, 0.1, 1)); }
    else if (name === "land") { snd.play("land"); mot.dip = Math.min(0.05, d * 0.004); }
    else snd.play(name);
  }
  function mark(cls) { var m = U.cross.lastChild; m.className = ""; void m.offsetWidth; m.className = "is-on " + cls; }
  function number(d) {
    var p = R.project(d.b.x, d.b.y + d.b.h, d.b.z); if (p.w <= 0 || calm) return;
    var n = el("span", "ba-num" + (d.head ? " is-head" : ""), [String(Math.round(d.n))]); n.style.left = (p.x * 100 + (Math.random() - 0.5) * 3) + "%"; n.style.top = (p.y * 100) + "%"; U.tags.appendChild(n); setTimeout(function () { if (n.parentNode) n.parentNode.removeChild(n); }, 620);
  }

  /* ----------------------------------------------------------------- boss */
  function bossTime() {
    var q = cfg.nextTyped(); G.q = q; G.state = "typing"; G.tries = 0; G.asked += 1; G.missed = false;
    w.clear("answer", true); w.clear("rival", true); clearTags(); w.hold = 1.5;
    var at = w.bossSpot(); G.boss = w.add("boss", { at: at, rgb: unit("#7C3AED"), shield: true, hp: Math.round((450 + G.round * 110) * LV.boss) });
    w.p.pitch = 0; G.faceBoss = 0.9; U.card.hidden = true; U.why.hidden = true; snd.play("boss");
    U.bossBar.hidden = false; paintBoss(G.boss); toast("Boss!", w.map.def.name, "is-boss", 1700); cfg.say("Boss!");
    later(1500, function () { askTyped(q); });
  }
  function paintBoss(b) { U.bossBar.classList.toggle("is-shield", b.shield); U.bossBar.querySelector("i").style.width = Math.max(0, b.hp / b.max * 100) + "%"; }
  function askTyped(q) {
    if (G.dead) return;
    w.slow = 0; unlock();
    // a line to explain gets a bigger box, and its model answer is read, not copied out
    var told = false, inp = el(q.m ? "textarea" : "input", "", [], { type: q.m ? null : "text", rows: q.m ? 3 : null, id: "ba-in", autocomplete: "off", autocapitalize: "off", autocorrect: "off", spellcheck: q.m ? "true" : "false", maxlength: q.m ? 400 : 60, "aria-describedby": "ba-hint" }), hint = el("p", "ba-hint", [], { id: "ba-hint", role: "status" }), go = el("button", "ba-go is-small", ["Fire"], { type: "submit" });
    var form = el("form", "ba-type", [el("label", "", [q.ask], { for: "ba-in" }), el("div", "", [inp, go]), hint]);
    // a key still held from running about must not type itself into the box
    var fresh = {}; held = {};
    inp.addEventListener("keydown", function (e) { if (e.repeat && !fresh[e.code]) { e.preventDefault(); return; } fresh[e.code] = true; if (q.m && e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); if (form.requestSubmit) form.requestSubmit(); else go.click(); } });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (told) { shieldDown(q); return; }
      var v = inp.value.trim(); if (!v) { hint.textContent = "Type an answer first."; inp.focus(); return; }
      var got = cfg.mark(v, q); if (got === true) { shieldDown(q); return; }
      G.tries += 1;
      if (!G.missed) { G.missed = true; G.streak = 0; U.streak.hidden = true; G.wrongs.push(q); points(PTS.wrong); setThreat(G.threat + 1); snd.play("wrong"); } else snd.play("wrong");
      if (q.m && G.tries >= 2) { told = true; inp.readOnly = true; hint.innerHTML = "<b>Model answer:</b> " + q.m; go.textContent = "Break the shield"; cfg.say("Model answer: " + plainText(q.m)); go.focus(); return; }
      if (q.m) { hint.textContent = got || "Not yet. Say more, and use a key word."; cfg.say(hint.textContent); }
      else if (G.tries >= 2) { hint.innerHTML = "The answer is <b>" + esc(q.a[0]) + "</b>. Type it to break the shield."; cfg.say("The answer is " + q.a[0] + ". Type it to break the shield."); }
      else { var a = q.a[0], n = a.replace(/\s/g, "").length; hint.textContent = n > 1 ? "Not quite. It starts with " + a.charAt(0) + " and has " + n + (/^[A-Za-z\s]+$/.test(a) ? " letters." : " characters.") : "Not quite. It is one character long."; cfg.say(hint.textContent); }
      inp.select(); form.classList.remove("is-shake"); void form.offsetWidth; form.classList.add("is-shake");
    });
    panel("is-type" + (q.m ? " is-write" : ""), [el("p", "ba-kick", ["Question " + ((G.round + 1) * (PER_ROUND + 1)) + " of " + ROUNDS * (PER_ROUND + 1) + " · Break the shield"]), el("p", "ba-qt", [], { html: q.q }), q.code ? el("div", "ba-code", [], { html: "<pre><code>" + q.code + "</code></pre>" }) : null, form], inp);
    cfg.say("Break the boss's shield. " + plainText(q.q) + (q.code ? " " + plainText(q.code) : ""));
  }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function shieldDown(q) {
    var first = !G.missed;
    closePanel(); focusView(); lock(); w.slow = 1; G.state = "boss"; G.boss.shield = false; G.boss.cool = 2.2; paintBoss(G.boss); snd.play("shatter"); w.hold = 1;
    for (var i = 0; i < 40; i++) { var a = i / 40 * 6.283; w.bit(G.boss.x + Math.cos(a) * 2.6, G.boss.y + 1 + (i % 7) * 0.7, G.boss.z + Math.sin(a) * 2.6, Math.cos(a) * 5, 3 + i % 4, Math.sin(a) * 5, 0.16, [0.5, 0.9, 1], 1.1, 1); }
    if (first) { G.right += 1; G.typedOk += 1; G.streak += 1; G.best = Math.max(G.best, G.streak); var gain = PTS.right + PTS.fast; points(gain); U.rightN.textContent = String(G.right); toast("Shield down!", "+" + gain, "is-ok"); snd.play("right"); }
    else toast("Shield down!", "Blast it", "is-ok");
    if (q.x) why('<span class="ba-ok">' + TICK + "</span><span>" + q.x + "</span>", "is-ok", 6000);
    cfg.say("Shield down. Blast the boss" + (set.keys ? " with key 1." : "."));
    w.keys.fire = false; w.p.ammo[w.p.gun] = w.gun().mag; w.p.load = 0;
  }
  function bossDown(b) {
    G.bosses += 1; points(PTS.boss); G.state = "clear"; shake = calm ? 0 : 0.6; U.bossBar.hidden = true;
    toast("Map cleared!", "+" + PTS.boss, "is-boss", 2400); w.bolts.length = 0; w.hold = 99; cfg.say("Boss beaten. Plus " + PTS.boss + " points.");
    later(2600, function () { if (G.round + 1 < ROUNDS) openRound(G.round + 1); else finish(); });
  }
  function finish() {
    if (G.dead) return;
    unlock(); var out = { pts: G.pts, right: G.right, asked: G.asked, kos: G.kos, outs: G.outs, fast: G.fast, best: G.best, bosses: G.bosses, wrongs: G.wrongs, threat: G.top, shots: w.p.shots, hits: w.p.hits, done: G.bosses === ROUNDS };
    destroy(); cfg.onEnd(out);
  }

  /* ------------------------------------------------------- names in the air */
  function addTag(b, html) {
    var txt = plainText(html), n = el("div", "ba-tagbox", [el("b", "", [b.letter]), txt.length <= 44 ? el("span", "", [], { html: html }) : null]), e = el("div", "ba-edge", [el("i"), el("b", "", [b.letter])]);
    n.style.setProperty("--c", COLOURS[b.letter]); e.style.setProperty("--c", COLOURS[b.letter]); U.tags.appendChild(n); U.tags.appendChild(e); labels.push({ b: b, n: n, e: e, see: 0 });
  }
  function clearTags() { labels = []; U.tags.innerHTML = ""; }
  function setTagsGone() { labels.forEach(function (l) { l.n.style.display = l.e.style.display = "none"; }); }
  function paintTags(cam) {
    // measuring the page is slow, so it is done four times a second
    if (!U.geo || U.geo.card !== U.card.hidden || (U.geo.n = (U.geo.n + 1) % 15) === 0) U.geo = { n: 0, card: U.card.hidden, w: U.root.clientWidth, h: U.root.clientHeight, top: U.card.hidden ? 60 : U.card.offsetTop + U.card.offsetHeight + 12 };
    var W0 = U.geo.w, H0 = U.geo.h, p = w.p, top = U.geo.top;
    labels.forEach(function (l, i) {
      var b = l.b; if (b.gone || p.out > 0) { l.n.style.display = l.e.style.display = "none"; return; }
      var q = R.project(b.x, b.y + b.h + 0.42, b.z), d = Math.hypot(b.x - p.x, b.z - p.z), on = q.w > 0.1 && q.x > 0.02 && q.x < 0.98 && q.y > 0.02 && q.y < 0.97;
      if ((l.t = (l.t || i) + 1) % 5 === 0) l.see = w.sees(cam.x, cam.y, cam.z, b.x, b.y + 1.5, b.z) || w.sees(cam.x, cam.y, cam.z, b.x, b.y + 0.7, b.z);
      if (on) {
        l.e.style.display = "none"; l.n.style.display = "";
        var s = clamp(1.25 - d / 42, 0.72, 1.12);
        l.n.classList.toggle("is-hid", !l.see); l.n.classList.toggle("is-it", !!b.beacon);
        l.n.style.transform = "translate(" + (q.x * W0).toFixed(1) + "px," + Math.max(top + 30, q.y * H0).toFixed(1) + "px) translate(-50%,-100%) scale(" + s.toFixed(3) + ")";
      } else {
        // off the screen: an arrow at the edge points the way
        l.n.style.display = "none"; l.e.style.display = "";
        var a = Math.atan2(-(b.x - p.x), -(b.z - p.z)) - cam.yaw; a = Math.atan2(Math.sin(a), Math.cos(a));
        var side = a > 0 ? -1 : 1, x = side < 0 ? 34 : W0 - (touch && W0 > H0 ? 214 : 34), y = touch ? top + 26 + i * 38 : clamp(H0 * 0.5 + i * 46 - 46, top + 26, H0 - 170);
        l.e.style.transform = "translate(" + x + "px," + y.toFixed(0) + "px) translate(-50%,-50%)"; var c = "ba-edge " + (side < 0 ? "is-l" : "is-r") + (b.beacon ? " is-it" : ""); if (l.c !== c) l.e.className = l.c = c;
      }
    });
  }

  /* --------------------------------------------------------------- pausing */
  function pause(on) {
    if (G.dead || G.state === "lobby" || G.paused === on) return;
    G.paused = on;
    if (on) {
      unlock(); w.keys.fire = false; held = {};
      var go = el("button", "ba-go", ["Carry on"], { type: "button", onclick: function () { pause(false); } });
      panel("is-pause", [el("h2", "", ["Paused"]), go, options(), el("div", "ba-two", [el("button", "ba-link", ["End here and see my score"], { type: "button", onclick: function () { if (G.state === "play" || G.state === "typing") { if (!G.missed) G.asked -= 1; } finish(); } }), el("button", "ba-link", ["Leave without a score"], { type: "button", onclick: function () { cfg.onLeave(false); } })])], go, U.over);
      U.panel.inert = true; cfg.say("Paused.");
    } else {
      U.over.hidden = true; U.over.innerHTML = ""; U.panel.inert = false; last = 0;
      var inp = U.panel.hidden ? null : U.panel.querySelector("#ba-in"); if (inp) inp.focus(); else { lock(); focusView(); }
      cfg.say("Playing.");
    }
  }
  function later(ms, fn) { G.queue.push({ t: ms / 1000, fn: fn }); }

  /* ---------------------------------------------------------------- mouse */
  function lock() {
    if (touch || !U.canvas.requestPointerLock) return;
    wantLock = true;
    try { var r = U.canvas.requestPointerLock(); if (r && r.catch) r.catch(function () { wantLock = false; G.noLock = true; }); } catch (e) { wantLock = false; G.noLock = true; }
  }
  function unlock() { wantLock = false; if (document.pointerLockElement === U.canvas) document.exitPointerLock(); }
  function onLock() { var now = document.pointerLockElement === U.canvas; if (!now && locked && wantLock) { locked = false; wantLock = false; pause(true); return; } locked = now; if (now) G.noLock = false; }
  function onMove(e) { if (!locked || G.paused) return; var mx = e.movementX || 0, my = e.movementY || 0; if (Math.abs(mx) > 400 || Math.abs(my) > 400) return; look(mx, my, 0.00042 * set.speed); }
  function look(dx, dy, k) { k *= w.p.zoom > 0.5 ? 0.35 + 0.65 * w.gun().zoom : 1; w.p.yaw -= dx * k; w.p.pitch = clamp(w.p.pitch - dy * k, -1.5, 1.5); mot.sx = clamp(mot.sx - dx * 0.0006, -0.05, 0.05); mot.sy = clamp(mot.sy + dy * 0.0006, -0.05, 0.05); }
  function onDown(e) {
    if (G.paused || G.state === "lobby" || G.dead || touch || e.pointerType === "touch") return;
    if (e.target !== U.canvas && !locked) return;
    focusView();
    if (!locked) { lock(); dragging = { x: e.clientX, y: e.clientY }; if (e.button === 0 && G.noLock) w.keys.fire = true; if (e.button === 2 && G.noLock) w.keys.zoom = true; return; }
    if (e.button === 0) w.keys.fire = true; if (e.button === 2) w.keys.zoom = true;
  }
  function onUp(e) { dragging = null; if (!w) return; if (e.button === 0) w.keys.fire = false; if (e.button === 2) w.keys.zoom = false; }
  function onDrag(e) { if (!dragging || locked || !w || G.paused) return; look(e.clientX - dragging.x, e.clientY - dragging.y, 0.0009 * set.speed); dragging = { x: e.clientX, y: e.clientY }; }
  function onWheel(e) { if (G.paused || !U.panel.hidden || !w) return; e.preventDefault(); if (performance.now() < (G.wheelT || 0)) return; G.wheelT = performance.now() + 160; w.swap(ARMOURY[(ARMOURY.indexOf(w.p.gun) + (e.deltaY > 0 ? 1 : 3)) % 4]); }
  function noMenu(e) { if (U.panel.hidden && !G.paused) e.preventDefault(); }

  /* ----------------------------------------------------------------- keys */
  function key(e, down) {
    var c = e.code || "", k = e.key;
    if (G.dead) return false;
    if (e.ctrlKey || e.metaKey || e.altKey) return false;
    if (G.paused) { if (down && k === "Escape") { pause(false); return true; } return false; }
    if (!U.panel.hidden) { if (down && k === "Escape") { if (G.state === "lobby") cfg.onLeave(false); else pause(true); return true; } return false; }
    if (down && (k === "p" || k === "P" || k === "Escape")) { pause(true); return true; }
    var n = /^Digit([1-4])$/.exec(c) || /^Numpad([1-4])$/.exec(c);
    if (n) { if (down && !e.repeat) { var i = Number(n[1]) - 1; if (set.keys) { if (G.state === "boss" && G.boss && !G.boss.gone) { w.hit(G.boss, 90, false); snd.play(w.p.gun); } else if (G.q && G.q.opts && i < G.q.opts.length) homing(i); } else w.swap(ARMOURY[i]); } return true; }
    if (/^(Key[WASDFRQ]|Arrow(Left|Right|Up|Down)|Space|Shift(Left|Right)|Enter)$/.test(c)) {
      if ((c === "Space" || c === "Enter") && e.target && /^(BUTTON|A|SUMMARY)$/.test(e.target.tagName)) return false;
      held[c] = down; if (down && (c.slice(0, 5) === "Arrow" || c === "KeyF")) G.keyed = true;
      if (down && c === "KeyR") w.reload();
      if (down && c === "KeyQ" && !e.repeat) w.swap(ARMOURY[(ARMOURY.indexOf(w.p.gun) + 1) % 4]);
      return true;
    }
    return false;
  }
  function onKeyUp(e) { if (key(e, false)) e.preventDefault(); }
  function onBlur() { held = {}; if (w) { w.keys.fire = false; w.keys.zoom = false; } if (G.state !== "lobby" && document.hidden) pause(true); }

  /* ---------------------------------------------------------------- touch */
  function touchPads() {
    var stick = el("div", "ba-stick", [el("i")]), move = el("div", "ba-move", [stick]), lookPad = el("div", "ba-look"), box = el("div", "ba-pads", [move, lookPad], { hidden: true }), tp = U.tp = { x: 0, z: 0 };
    function drag(node, fn) { var id = null, sx = 0, sy = 0; node.addEventListener("pointerdown", function (e) { if (id !== null) return; id = e.pointerId; sx = e.clientX; sy = e.clientY; try { node.setPointerCapture(id); } catch (x) { /* not every pointer can be captured */ } fn("down", 0, 0, e); }); node.addEventListener("pointermove", function (e) { if (e.pointerId === id) { fn("move", e.clientX - sx, e.clientY - sy, e); } }); ["pointerup", "pointercancel"].forEach(function (t) { node.addEventListener(t, function (e) { if (e.pointerId === id) { id = null; fn("up", 0, 0, e); } }); }); }
    drag(move, function (t, dx, dy, e) {
      if (t === "down") { var r = move.getBoundingClientRect(); stick.style.left = (e.clientX - r.left) + "px"; stick.style.top = (e.clientY - r.top) + "px"; stick.classList.add("is-on"); }
      var l = Math.hypot(dx, dy), m = Math.min(1, l / 46); tp.x = l ? dx / l * m : 0; tp.z = l ? dy / l * m : 0; stick.firstChild.style.transform = "translate(" + tp.x * 34 + "px," + tp.z * 34 + "px)"; if (t === "up") stick.classList.remove("is-on");
    });
    var lx = 0, ly = 0; drag(lookPad, function (t, dx, dy) { if (t === "down") { lx = ly = 0; return; } if (t === "move" && w && !G.paused) { look(dx - lx, dy - ly, 0.0011 * set.speed); lx = dx; ly = dy; } });
    [["fire", "Fire", BOLT], ["jump", "Jump", ""], ["slide", "Slide", ""], ["load", "Reload", ""], ["aim", "Aim", ""]].forEach(function (b) {
      var n = el("button", "ba-pad is-" + b[0], [el("span", "", [], { html: b[2] || b[1] })], { type: "button", "aria-label": b[1] });
      n.addEventListener("pointerdown", function (e) { e.preventDefault(); if (!w) return; if (b[0] === "load") w.reload(); else if (b[0] === "aim") tp.aim = !tp.aim; else tp[b[0]] = true; });
      ["pointerup", "pointercancel", "pointerleave"].forEach(function (t) { n.addEventListener(t, function () { if (b[0] !== "aim") tp[b[0]] = false; }); });
      box.appendChild(n);
    });
    return box;
  }

  /* ------------------------------------------------------------ every frame */
  function frameTick(now) {
    if (G.dead) return;
    raf = requestAnimationFrame(frameTick);
    var dt = last ? Math.min(0.1, (now - last) / 1000) : 0.016; last = now;
    if (R.lost) { cfg.onFail(); return; }
    mot.time += calm ? dt * 0.4 : dt;
    var p = w.p, cam;
    if (G.state === "lobby") {
      var a = mot.time * (calm ? 0.02 : 0.07) + 0.6; cam = { x: 24 + Math.sin(a) * 30, y: 15, z: 24 + Math.cos(a) * 30, yaw: a, pitch: -0.36, fov: 1.0, time: mot.time };
      w.t += dt; R.begin(); drawWorld(R, w, cam, mot); R.draw(cam); pace(dt); return;
    }
    if (!G.paused) {
      for (var i = 0; i < G.queue.length; i++) G.queue[i].t -= dt;
      var due = G.queue.filter(function (q) { return q.t <= 0; }); if (due.length) { G.queue = G.queue.filter(function (q) { return q.t > 0; }); due.forEach(function (q) { q.fn(); }); if (G.dead) return; p = w.p; }
      controls(dt);
      if (G.state !== "count") w.step(dt); else { w.t += dt; }
      if (G.state === "play" && !G.missed && w.hold <= 0) G.left = Math.max(0, G.left - dt); else if (G.state === "play" && !G.missed) G.left = Math.max(0, G.left - dt * 0.25);
    }
    mot.sx *= Math.exp(-dt * 9); mot.sy *= Math.exp(-dt * 9); mot.dip *= Math.exp(-dt * 8); shake *= Math.exp(-dt * 7); mot.flash = Math.max(0, (mot.flash || 0) - dt);
    if (G.faceBoss > 0 && G.boss) { G.faceBoss -= dt; p.yaw = turnTo(p.yaw, Math.atan2(-(G.boss.x - p.x), -(G.boss.z - p.z)), dt * 7); p.pitch += (0.12 - p.pitch) * Math.min(1, dt * 6); }
    var g = w.gun(), z = p.zoom, low = p.slide > 0 ? 0.62 : 0, down = p.out > 0 ? Math.min(1.1, (2.2 - p.out) * 2.4) : 0; mot.low = (mot.low || 0) + (low + down - (mot.low || 0)) * Math.min(1, dt * 12);
    var base = R.aspect < 0.8 ? 1.5 : R.aspect < 1.3 ? 1.35 : 1.25, sp = calm ? 0 : Math.min(1, Math.max(0, Math.hypot(p.vx, p.vz) - RUN) / 6);
    mot.sp = (mot.sp || 0) + (sp - (mot.sp || 0)) * Math.min(1, dt * 8);
    cam = { x: p.x, y: p.y + EYE - p.lift - mot.low - mot.dip * 2 + (calm ? 0 : -Math.abs(Math.cos(p.bob)) * 0.035 * p.wish * (p.ground ? 1 : 0)), z: p.z, yaw: p.yaw + (Math.random() - 0.5) * shake * 0.1, pitch: clamp(p.pitch + p.kick * p.kick * 0.012 + (Math.random() - 0.5) * shake * 0.1, -1.55, 1.55), roll: calm ? 0 : (p.out > 0 ? down * 0.35 : 0) + mot.sx * 0.25, fov: (base + mot.sp * 0.16) * (1 - z * (1 - g.zoom)), time: mot.time };
    R.begin();
    drawHands(R, w, cam, mot);
    drawWorld(R, w, cam, mot);
    if (mot.flash > 0 && mot.tip && !calm) { var gc = GUN_COL[p.gun].g; R.halo(mot.tip[0], mot.tip[1], mot.tip[2], 0.32, gc, 1.1); }
    R.draw(cam);
    paintHud(cam); pace(dt);
  }
  /* Keeps the picture smooth on a slow laptop by drawing fewer pixels. */
  function pace(dt) {
    frames.push(dt); if (frames.length < 45) return;
    var s = frames.slice().sort(function (a, b) { return a - b; })[22]; frames = [];
    if (s > 0.024 && R.scale > 0.5) R.scale = Math.max(0.5, R.scale * 0.82); else if (s < 0.0175 && R.scale < 1 && ++slowT > 6) { slowT = 0; R.scale = Math.min(1, R.scale * 1.1); }
    if (s > 0.045 && R.scale <= 0.5) R.plain = true;
  }
  function controls(dt) {
    var h = held, t = U.tp || {}, k = w.keys, lk = 2.3 * dt * (0.5 + set.speed / 10);
    k.x = clamp((h.KeyD ? 1 : 0) - (h.KeyA ? 1 : 0) + (t.x || 0), -1, 1); k.z = clamp((h.KeyS ? 1 : 0) - (h.KeyW ? 1 : 0) + (t.z || 0), -1, 1);
    k.jump = !!(h.Space || t.jump); k.slide = !!(h.ShiftLeft || h.ShiftRight || t.slide);
    if (h.ArrowLeft) w.p.yaw += lk; if (h.ArrowRight) w.p.yaw -= lk; if (h.ArrowUp) w.p.pitch = clamp(w.p.pitch + lk * 0.7, -1.5, 1.5); if (h.ArrowDown) w.p.pitch = clamp(w.p.pitch - lk * 0.7, -1.5, 1.5);
    if (h.KeyF || h.Enter || t.fire) { k.fire = true; G.keyFire = true; } else if (G.keyFire) { k.fire = false; G.keyFire = false; }
    if (touch) k.zoom = !!t.aim;
    if (G.state === "count" || G.state === "typing" || G.state === "clear") k.fire = false;
    if (G.state === "typing") { k.x = k.z = 0; k.jump = false; }
  }
  function paintHud(cam) {
    var p = w.p, g = w.gun(), hp = Math.ceil(p.hp);
    if (U.lastHp !== hp) { U.lastHp = hp; U.hpN.textContent = hp; U.hpBar.style.width = hp + "%"; U.hp.classList.toggle("is-low", hp <= 35); }
    var sh = w.hold > 0.05 && G.state === "play"; if (U.lastSh !== sh) { U.lastSh = sh; U.hp.classList.toggle("is-shield", sh); }
    var am = p.load > 0 ? "…" : String(p.ammo[p.gun]); if (U.lastAm !== am + p.gun) { U.lastAm = am + p.gun; U.ammo.textContent = am; U.mag.textContent = "/ " + g.mag; U.gunN.textContent = p.load > 0 ? "Reloading" : g.name; U.gun.classList.toggle("is-low", p.ammo[p.gun] <= g.mag * 0.2); Array.prototype.forEach.call(U.guns.children, function (c, i) { c.classList.toggle("is-on", ARMOURY[i] === p.gun); }); }
    var gap = 5 + (g.spread * 260 * (1 + p.heat)) + Math.hypot(p.vx, p.vz) * 0.5 + p.kick * 5; gap = Math.round(gap); if (U.lastGap !== gap) { U.lastGap = gap; U.cross.style.setProperty("--gap", gap + "px"); } U.cross.classList.toggle("is-hid", p.out > 0 || p.zoom > 0.6);
    U.scopeView.hidden = !(p.gun === "scope" && p.zoom > 0.85);
    var on = w.nearest(0.045, g.range); U.cross.classList.toggle("is-on", !!on);
    // on a phone the blaster fires by itself when it is on target
    if (touch && !U.tp.fire) w.keys.fire = !!on && G.state !== "count" && G.state !== "clear" && !(on.shield) && (on.kind !== "answer" || on.fresh <= 0) && on.kind !== "answer";
    var tip = touch || locked || G.keyed || G.state === "typing" || !U.panel.hidden ? "" : G.noLock ? "Drag to look, click to fire" : "Click to aim"; if (U.lastTip !== tip) { U.lastTip = tip; U.tip.hidden = !tip; U.tip.textContent = tip; }
    U.fuse.firstChild.style.transform = "scaleX(" + (G.left / G.limit || 0).toFixed(3) + ")"; U.fuse.hidden = !cfg.timer || G.missed || G.state !== "play";
    paintTags(cam);
  }

  function destroy() {
    if (G.dead) return;
    G.dead = true; cancelAnimationFrame(raf); unlock();
    document.removeEventListener("pointerlockchange", onLock); document.removeEventListener("mousemove", onMove); document.removeEventListener("keyup", onKeyUp); document.removeEventListener("visibilitychange", onBlur); window.removeEventListener("blur", onBlur); window.removeEventListener("pointerup", onUp); window.removeEventListener("pointermove", onDrag); window.removeEventListener("resize", fitCard);
    clearTimeout(U.toastT); clearTimeout(U.whyT); if (snd.ctx) { try { snd.ctx.close(); } catch (e) { /* already closed */ } }
    R.destroy(); if (U.root.parentNode) U.root.parentNode.removeChild(U.root);
  }

  document.addEventListener("pointerlockchange", onLock); document.addEventListener("mousemove", onMove); document.addEventListener("keyup", onKeyUp); document.addEventListener("visibilitychange", onBlur); window.addEventListener("blur", onBlur); window.addEventListener("pointerup", onUp); window.addEventListener("pointermove", onDrag); window.addEventListener("resize", fitCard);
  U.root.addEventListener("pointerdown", onDown); U.root.addEventListener("wheel", onWheel, { passive: false }); U.root.addEventListener("contextmenu", noMenu);

  load(0);
  U.pics = portraits(); setGunPictures(U.root); setThreat(LV.threat); paintKeys();
  lobby();
  raf = requestAnimationFrame(frameTick);
  return { destroy: destroy, key: function (e) { return key(e, true); }, busy: function () { return G.state !== "lobby"; }, debug: { card: function (q) { G.q = q; G.missed = false; showCard(q); }, tick: frameTick, RGB: RGB, rival: cfg.rival, G: G, world: function () { return w; }, U: U, R: R, set: set, start: start, pause: pause } };
}

if (typeof window !== "undefined") window.MskArena = { supported: supported, play: play };
