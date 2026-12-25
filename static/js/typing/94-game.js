/* Typing Expert: the comet game on the 3D scene.

   Comets are keys that fall out of the sky. Each one glows in the colour of the
   finger that types its next letter, and its word follows it down. */
var DARES = [["0.6", "Easy"], ["0.8", "Medium"], ["1", "Hard"]];
var COMET_WORLD = "space";

/* What this student can be asked to type: only letters met so far, until Beginner is done. */
App.prototype.cometWords = function () {
  var app = this, known = this.letters(), full = known.length > 25, L = this.layout, words, short, big, i;
  if (known.length < 6) known = "asdfghjkl";
  function ok(w) { return canType(L, w); }
  words = this.lib.words.filter(madeOf(known)).filter(function (w) { return w.length > 1 && w.length < 13; }); short = words.filter(function (w) { return w.length > 2 && w.length < 6; });
  if (full) big = this.lib.sent.simple.concat(ME.place === "advanced" || ME.certs.intermediate ? this.lib.sent.full : []).filter(ok);
  else for (big = [], i = 0; i < 12; i++) big.push(take(short, 4, app.rnd).join(" "));
  return { letters: known.split(""), words: words, gold: this.lib.lists.computing.filter(madeOf(known)), big: big };
};
App.prototype.cometSpeed = function () {
  var best = bestWpm(), base = { beginner: 8, intermediate: 18, advanced: 32 }[ME.place || "beginner"];
  return best ? clamp(best, 6, 90) : base;
};
App.prototype.comets = function () {
  var app = this, best = ME.game.score, dare = this.dare || (this.dare = "0.8");
  this.address("#comets");
  this.show({ name: "comets", world: COMET_WORLD, shot: "game", back: function () { app.home(); }, node: this.doorway(["Home", function () { app.home(); }], "", [
    head("Comets", "Type the word on a comet to break it before it lands. Gold ones mend a shield."),
    choices("dare", "How hard?", DARES, dare, function (v) { app.dare = v; }),
    best ? el("p", { "class": "ty-note", text: "Your best is " + best.toLocaleString("en-GB") + " points, on wave " + ME.game.wave + "." }) : null,
    el("div", { "class": "ty-row" }, [hot(keycap("Start", { cls: "is-go", hint: "Enter", act: function () { app.storm(); } }), "enter")])]) });
};
App.prototype.storm = function () {
  var app = this, scene = this.scene, snd = this.snd, kit = this.cometWords(), mem = {}, storm = new Storm({ letters: kit.letters, words: kit.words, gold: kit.gold, big: kit.big, wpm: this.cometSpeed() * +this.dare, rnd: this.rnd });
  var tags = {}, paused = false, ended = false, veil = el("div", { "class": "ty-veil", hidden: true }), sky = el("div", { "class": "ty-sky", "aria-hidden": "true" }), call = el("p", { "class": "ty-call", role: "status" }), help = el("p", { "class": "ty-help is-game", "aria-hidden": "true" });
  var nScore = el("b", { text: "0" }), nTimes = el("span", { "class": "ty-times", hidden: true }), nWave = el("b", { text: "1" }), shields = el("span", { "class": "ty-shields", role: "img", "aria-label": "3 shields" }, [0, 1, 2].map(function () { return icon("i-shield"); }));
  var hud = el("div", { "class": "ty-hud is-game" }, [el("span", {}, [nScore, " points"]), nTimes, el("span", {}, ["Wave ", nWave]), shields]);
  var node = el("section", { "class": "ty-game", "aria-label": "Comets" }, [sky, el("div", { "class": "ty-fly-top" }, [keycap("Pause", { cls: "is-small", icon: "i-pause", hint: "Esc", act: function () { pause(); } })]), hud, call, help, veil]), callTimer = 0;
  function say(text, tone) { call.textContent = text; call.className = "ty-call is-up" + (tone ? " is-" + tone : ""); clearTimeout(callTimer); callTimer = setTimeout(function () { call.className = "ty-call"; }, 1700); }
  /* Where a comet is: far, high and spread out, then low and close to the keys. */
  function place(c) {
    var k = c.at, tall = scene.high > scene.wide, side = (c.lane - 3) / 3, z = lerp(-118, -7.5, k), spread = lerp(tall ? 17 : 40, tall ? 4.6 : 11, k);
    return [side * spread, lerp(tall ? 40 : 31, 2.4, k < 0 ? k : Math.pow(k, 0.9)), z];
  }
  function colour(c) { if (c.gold) return [1, 0.62, 0.06]; var w = wayTo(app.layout, c.text[c.i]); return w ? FINGER_LIGHT[w.finger] : [1, 1, 1]; }
  function tag(c) {
    var t = tags[c.id]; if (t) return t;
    t = tags[c.id] = { did: el("i"), rest: el("b"), n: null, at: -1, y: 0 }; t.n = el("div", { "class": "ty-comet" + (c.gold ? " is-gold" : "") + (c.big ? " is-big" : "") }, [t.did, t.rest]); sky.appendChild(t.n);
    return t;
  }
  function aim() {
    var c = storm.target, w = c && wayTo(app.layout, c.text[c.i]), n = c && c.text[c.i + 1] ? wayTo(app.layout, c.text[c.i + 1]) : null, how = ME.set.help;
    scene.aim(w, n, how === "never" || (how === "auto" && app.letters().length > 25));
    help.textContent = "";
  }
  function pause() {
    if (paused || ended) return;
    paused = true; app.pauseBox(node, veil, "", [keycap("Carry on", { cls: "is-go", hint: "Enter", act: resume }), keycap("Start again", { hint: "S", act: function () { app.storm(); } }), keycap("Leave", { hint: "L", act: function () { app.comets(); } })]);
  }
  function resume() { if (!paused) return; paused = false; app.pauseBox(node, veil); app.focusKeys(); }
  function finish() {
    var r = storm.result(), better = storm.score > (ME.game.score || 0); ended = true;
    if (better) ME.game = { score: storm.score, wave: storm.wave };
    keepRun(r); learn(mem, r); saveMe(); scene.aim(null, null);
    setTimeout(function () {
      if (app.screen !== me) return;
      app.results({ title: better ? "Your best yet" : "The keyboard needs a rest", hero: [storm.score.toLocaleString("en-GB"), "points"], r: r, need: { acc: 0, wpm: 0 }, mem: mem, world: COMET_WORLD,
        tiles: [tile("Wave", String(storm.wave)), tile("Comets broken", String(storm.broke)), r.wpm ? tile("Speed inside words", r.wpm + " WPM") : null, tile("Accuracy", r.acc + "%"), tile("Longest chain", plural(storm.top, "key"))],
        note: better ? "" : "Your best is " + (ME.game.score || 0).toLocaleString("en-GB") + ".", go: ["Play again", function () { app.storm(); }], list: function () { app.home(); }, listName: "Home" });
    }, 1300);
  }
  function frame(dt) {
    if (paused) return;
    storm.step(ended ? 0 : dt).forEach(function (e) {
      if (e.k === "wave") { say("Wave " + e.n + (e.kind === "letters" ? ": single keys" : e.kind === "big" ? ": the big one" : "")); nWave.textContent = String(e.n); }
      if (e.k === "clear") { snd.gate(); say("Wave " + e.n + " cleared", "good"); }
      if (e.k === "hit") {
        var at = place({ at: 1, lane: e.c.lane }); scene.burst(at, [1, 0.25, 0.1], 26); snd.hurt(); if (!scene.calm) scene.shake = 0.7; shield(); gone(e.c); aim();
        node.classList.remove("is-hurt"); void node.offsetWidth; node.classList.add("is-hurt"); if (storm.shields) say(plural(storm.shields, "shield") + " left", "bad");
      }
      if (e.k === "over") { say("Out of shields", "bad"); finish(); }
    });
    draw(dt);
  }
  function shield() { for (var i = 0; i < 3; i++) shields.children[i].setAttribute("class", "icon" + (i < storm.shields ? "" : " is-gone")); shields.setAttribute("aria-label", plural(storm.shields, "shield")); }
  function gone(c) { var t = tags[c.id]; if (t) { t.n.remove(); delete tags[c.id]; } }
  function draw(dt) {
    var boxes = [];
    scene.comets = storm.list.map(function (c) { var p = place(c), s = (c.big ? 2.7 : c.gold ? 1.7 : 1.45) * lerp(1.9, 1, c.at); return { p: p, q: [p[0] * 1.06 + (c.lane - 3) * 0.5 * s, p[1] + s * 6.5, p[2] - s * 5], s: s, c: colour(c), seed: c.id * 0.37 % 1, turn: scene.calm ? 0 : Math.sin(scene.t * 1.3 + c.id) * 0.4, g: glyphIndex(c.text[c.i]) }; });
    storm.list.forEach(function (c, i) {
      var t = tag(c), p = scene.project(scene.comets[i].p), size = Math.round(lerp(scene.wide < 600 ? 15 : 17, scene.wide < 600 ? 21 : 29, Math.pow(c.at, 1.4)));
      if (t.at !== c.i) { t.at = c.i; t.did.textContent = c.text.slice(0, c.i); t.rest.textContent = c.text.slice(c.i); }
      if (t.size !== size) { t.size = size; t.n.style.fontSize = size + "px"; t.w = 0; }
      if (!p) { t.n.style.visibility = "hidden"; return; }
      if (!t.w) { t.w = t.n.offsetWidth; t.h = t.n.offsetHeight; }
      t.n.classList.toggle("is-on", storm.target === c); t.n.style.visibility = "visible"; t.n.style.zIndex = String(storm.target === c ? 99 : Math.round(c.at * 90));
      var r = scene.comets[i].s * scene.high / (2 * Math.tan(scene.cam.fov / 2)) / p.near;
      boxes.push({ t: t, x: clamp(p.x, t.w / 2 + 6, scene.wide - t.w / 2 - 6), y: clamp(p.y + r + t.h * 0.75, 64 + t.h / 2, scene.high - 40), w: t.w, h: t.h });
    });
    // words never sit on top of each other: the higher one is moved up
    boxes.sort(function (a, b) { return b.y - a.y; });
    boxes.forEach(function (b, i) { for (var j = 0; j < i; j++) { var o = boxes[j]; if (Math.abs(b.x - o.x) < (b.w + o.w) / 2 + 6 && b.y > o.y - (b.h + o.h) / 2 - 3) b.y = o.y - (b.h + o.h) / 2 - 3; } });
    boxes.forEach(function (b) { b.t.y = b.t.y ? lerp(b.t.y, b.y, Math.min(1, dt * 14)) : b.y; b.t.n.style.transform = "translate(" + Math.round(b.x - b.w / 2) + "px," + Math.round(b.t.y - b.h / 2) + "px)"; });
  }
  var me = {
    name: "storm", node: node, world: COMET_WORLD, keepFocus: true, frame: frame, pause: pause,
    leave: function () { ended = true; clearTimeout(callTimer); scene = app.scene; scene.comets = []; scene.aim(null, null); scene.allUp(); scene.drift = 1; scene.bare = false; scene.known(null); },
    remade: function (s) { scene = s; s.setShot("game"); s.bare = true; },
    onKey: function (e, ch, code) {
      if (paused) { if (e.key === "Escape" || (e.key === "Enter" && !app.onButton(e))) { e.preventDefault(); resume(); } else if (ch === "s") { e.preventDefault(); app.storm(); } else if (ch === "l") { e.preventDefault(); app.comets(); } return; }
      if (e.key === "Escape") { e.preventDefault(); return pause(); }
      if (e.key === "Backspace") { e.preventDefault(); storm.drop(); aim(); return; }
      if (ch === null || (app.onButton(e) && (ch === " " || ch === "\n"))) return;
      e.preventDefault(); e.stopPropagation(); if (app.onButton(e)) app.focusKeys();
      if (e.repeat || ended) return;
      var out = storm.press(ch, stamp(e)), w = out.want && wayTo(app.layout, out.want);
      if (out.idle) return;
      nScore.textContent = storm.score.toLocaleString("en-GB"); var m = storm.times(); nTimes.hidden = m < 2; nTimes.textContent = "times " + m;
      if (!out.ok) { scene.bad(code, w || null); snd.bad(); if (out.c) { help.textContent = helpFor(app.layout, out.want, code); scene.aim(w, null); } return; }
      var at = place(out.c), c = FINGER_LIGHT[w.finger]; scene.good(w, ch); scene.beam(code, at, c); scene.travel(1, EACH);
      if (out.done) { gone(out.c); scene.burst(at, out.c.gold ? [1, 0.62, 0.06] : c, out.c.big ? 60 : 24, out.c.text.length < 12 ? out.c.text : ""); snd.boom(); if (out.mend) { say("Shield mended", "good"); shield(); } } else snd.zap(out.c.i);
      snd.key(false); aim();
    }
  };
  this.show(me); scene.setShot("game"); scene.bare = true; scene.straighten(); this.focusKeys(); snd.restart(); aim();
};
