/* Typing Expert: home, the map of each level, results, practice, progress and settings. */

/* A keycap with a legend on top, a name under it, and its real key as a shortcut. */
function hot(b, key) { b.setAttribute("data-key", key); return b; }
function head(title, text) { return el("header", { "class": "ty-head" }, [el("h2", { text: title }), text ? el("p", { text: text }) : null]); }
App.prototype.backKey = function (label, act) { return hot(keycap(label, { cls: "is-small", icon: "i-arrow-left", act: act }), "backspace"); };
/* A card between the way back and the tools, with the keyboard under it. */
App.prototype.doorway = function (back, cls, kids) {
  return el("section", { "class": "ty-door" + (cls ? " " + cls : "") }, [el("div", { "class": "ty-back" }, [this.backKey(back[0], back[1])]), el("div", { "class": "ty-card" }, kids), el("div", { "class": "ty-gap" })]);
};

/* ------------------------------------------------------------------ home */
App.prototype.home = function () {
  var app = this, up = this.nextUp(), stars = allStars(), days = nowStreak(), best = bestWpm(), back = stars > 0, line;
  this.address("");
  var row = el("div", { "class": "ty-levels" }, this.lib.levels.map(function (lv) {
    var ls = lessonsOf(lv), done = ls.filter(function (l) { return starsOf(l.id); }).length, k = LEVEL_KEYS[lv.id];
    return hot(el("button", { type: "button", "class": "ty-level is-" + lv.world, on: { click: function () { app.map(lv.id); }, mouseenter: function () { app.scene.setWorld(app.worldFor(lv.world)); }, focus: function () { app.scene.setWorld(app.worldFor(lv.world)); } } }, [
      el("span", { "class": "ty-level-k", "aria-hidden": "true", text: k.toUpperCase() }), el("b", { text: lv.name }), el("span", { "class": "ty-level-l", text: lv.line }),
      el("small", { text: ME.certs[lv.id] ? "Passed at " + ME.certs[lv.id].w + " words a minute" : done ? done + " of " + ls.length + " lessons" : ls.length - 1 + " lessons and a test" })]), k);
  }));
  line = back ? (days > 1 ? days + " days in a row. " : "") + (best ? "Your best speed is " + best + " words a minute." : plural(stars, "star") + " so far.") : null;
  var node = el("section", { "class": "ty-home", "aria-label": "Choose a level" }, [
    el("div", { "class": "ty-gap" }), el("div", { "class": "ty-home-side" }, [row,
    line ? el("p", { "class": "ty-hello", text: line }) : null,
    el("div", { "class": "ty-row" }, [
      back && up ? hot(keycap("Carry on: " + up.name, { cls: "is-go", hint: "Enter", act: function () { app.lesson(up.id); } }), "enter") : null,
      ME.place || back ? null : hot(keycap("Not sure? Take the one minute check", { cls: "is-go", hint: "Enter", act: function () { app.place(); } }), "enter")])]),
    el("div", { "class": "ty-row is-more" }, [
      hot(keycap("Daily warm up", { icon: "i-sun", hint: "D", cls: "is-small", act: function () { app.warm(); } }), "d"),
      hot(keycap("My tricky keys", { icon: "i-target", hint: "K", cls: "is-small", act: function () { app.tricky(); } }), "k"),
      hot(keycap("Speed test", { icon: "i-timer", hint: "S", cls: "is-small", act: function () { app.timed(); } }), "s"),
      hot(keycap("Comet game", { icon: "i-gamepad", hint: "G", cls: "is-small", act: function () { app.comets(); } }), "g"),
      this.snd.canSpeak() ? hot(keycap("Listen and type", { icon: "i-sound", hint: "L", cls: "is-small", act: function () { app.listening(); } }), "l") : null,
      hot(keycap("My progress", { icon: "i-chart", hint: "P", cls: "is-small", act: function () { app.progress(); } }), "p"),
      hot(keycap("Settings", { icon: "i-tools", hint: "O", cls: "is-small", act: function () { app.settings(); } }), "o")])
  ]);
  this.show({ name: "home", node: node, world: up ? this.find(up.id).level.world : "isles", shot: "hero", shown: function () { app.scene.show("type like an expert ", 0.34); } });
};

/* ------------------------------------------------------- a level's lessons */
/* Set out like a keyboard: a row of keys for each part, and the test is the space bar. */
App.prototype.map = function (id) {
  var app = this, lv = this.level(id), up = lessonsOf(lv).filter(function (l) { return !starsOf(l.id); })[0], tell = el("p", { "class": "ty-why", role: "status" });
  this.address("#" + id);
  function about(l) { return app.whyOf(l); }
  function key(l, wide) {
    var s = starsOf(l.id), next = up && up.id === l.id;
    function on() { tell.textContent = l.name + ". " + about(l); app.scene.show(null); app.scene.light((l["new"] || "").split("").map(function (c) { var w = wayTo(app.layout, c); return w && w.code; })); }
    return el("button", { type: "button", "class": "ty-key" + (wide ? " is-wide" : "") + (next ? " is-next" : "") + (s ? " is-done" : ""), "aria-label": l.name + ". " + about(l) + " " + (s ? s + " of 3 stars." : next ? "Do this next." : ""),
      on: { click: function () { app.lesson(l.id); }, mouseenter: on, focus: on, mouseleave: function () { app.scene.light([]); }, blur: function () { app.scene.light([]); } } },
      [el("span", { "class": "ty-key-cap", "aria-hidden": "true", text: wide ? lv.name + " test" : l.cap }), s ? starRow(s) : next ? el("span", { "class": "ty-key-s", text: "Next" }) : null, el("span", { "class": "ty-key-n", text: wide ? "Pass at " + goal.wpm + " words a minute and " + goal.acc + "% accuracy" : l.name })]);
  }
  var tabs = el("div", { "class": "ty-tabs" }, this.lib.levels.map(function (o) { return keycap(o.name, { cls: "is-small", on: o.id === id, act: function () { if (o.id !== id) app.map(o.id); } }); }));
  var goal = needOf(lv.test.steps[lv.test.steps.length - 1], ME.set.pace);
  var rows = el("div", { "class": "ty-rows" }, lv.parts.map(function (p) { return el("div", { "class": "ty-krow", role: "group", "aria-label": p[0] }, [el("h3", { text: p[0] }), el("div", { "class": "ty-keys-row" }, p[1].map(function (l) { return key(l); }))]); }).concat([el("div", { "class": "ty-krow is-test" }, [el("h3", { text: "Test" }), el("div", { "class": "ty-keys-row" }, [key(lv.test, true)])])]));
  tell.textContent = up ? "Next: " + up.name + ". " + about(up) : "Every lesson has a star. Can you get three on each?";
  var node = el("section", { "class": "ty-map" }, [el("div", { "class": "ty-back" }, [this.backKey("Home", function () { app.home(); })]), tabs, el("h2", { "class": "sr-only", text: lv.name + " lessons" }),
    el("div", { "class": "ty-row is-start" }, [up ? hot(keycap("Start: " + up.name, { cls: "is-go", hint: "Enter", act: function () { app.lesson(up.id); } }), "enter") : null, tell]), rows]);
  this.show({ name: "map", node: node, world: lv.world, shot: "map", back: function () { app.home(); }, leave: function () { app.scene.light([]); } });
};
/* The way in from a link that a teacher shared: say what it is, and wait for a key. */
App.prototype.door = function (id) {
  var app = this, f = this.find(id);
  if (!f) return this.home();
  this.show({ name: "door", world: f.level.world, shot: "learn", back: function () { app.map(f.level.id); }, node: this.doorway(["Lessons", function () { app.map(f.level.id); }], "", [
    el("p", { "class": "ty-where", text: f.level.name }), el("h2", { text: f.lesson.name }), el("p", { text: this.whyOf(f.lesson) }),
    el("div", { "class": "ty-row" }, [hot(keycap("Start", { cls: "is-go", hint: "Enter", act: function () { app.lesson(id); } }), "enter")])]) });
};

/* ---------------------------------------------------------------- lessons */
/* Typing with one hand: lines that name a finger or a side have a plainer version. */
App.prototype.whyOf = function (l) { return this.layout.hands === "both" ? l.why : l["new"] ? "Two new keys." : l.one || l.why; };
App.prototype.stepsFor = function (l) {
  if (this.layout.hands === "both") return stepsOf(this.lib, l, this.layout);
  // one hand rests on four keys in the middle instead
  if (l.id === "b1") return [l.steps[0], l.steps[1], { k: "hold", t: "Your hand home", keys: "fghj" }, { k: "tap", t: l.steps[4].t, keys: "fghj " }];
  return stepsOf(this.lib, l, this.layout).map(function (s) { return s.one ? Object.assign({}, s, { t: s.one }) : s; });
};
App.prototype.lesson = function (id) {
  var app = this, f = this.find(id), l = f && f.lesson;
  if (!f) return this.home();
  this.address("#" + id); ME.last = id;
  this.fly({
    id: id, title: l.name, level: f.level.id, world: f.level.world, steps: this.stepsFor(l), known: knownBefore(this.lib, id) + (l["new"] || ""), weak: this.weak().join(""), link: "#" + id,
    back: function () { app.map(f.level.id); }, done: function (rep) { app.lessonDone(f, rep); }
  });
};
App.prototype.lessonDone = function (f, rep) {
  var app = this, l = f.lesson, step = rep.step, need = step.last ? needOf(step, ME.set.pace) : { acc: 60, wpm: 0 }, r = rep.r, had = allStars(), stars, better, now, fresh;
  if (step.best) rep.log.forEach(function (x) { if (x.r && x.r.acc >= need.acc && (r.acc < need.acc || x.r.wpm > r.wpm)) r = x.r; });
  stars = starsFor(r, need); better = keepLesson(l.id, r, stars); now = allStars();
  fresh = SKINS.filter(function (s) { return s.need > had && s.need <= now; })[0];
  if (f.test && stars) { var c = ME.certs[f.level.id]; if (!c || r.wpm > c.w) ME.certs[f.level.id] = { w: r.wpm, a: r.acc, d: dayOf() }; }
  saveMe();
  this.results({
    title: stars ? (f.test ? f.level.name + " test passed" : l.name + ": done") : "Nearly there", stars: stars, r: r, need: need, mem: rep.mem, level: f.level, world: f.level.world, code: "lesson",
    note: !stars ? "To pass, you need " + need.acc + "% accuracy" + (need.wpm ? " and " + need.wpm + " words a minute" : "") + "." : better.wpm && need.wpm ? "Your fastest yet: up from " + better.before + "." : "",
    go: stars ? (f.test ? ["See your certificate", function () { app.certificate(f.level.id); }] : f.next ? ["Next: " + f.next.name, function () { app.lesson(f.next.id); }] : null) : ["Try again", function () { app.lesson(l.id); }],
    again: stars ? function () { app.lesson(l.id); } : null, list: function () { app.map(f.level.id); }, skip: !stars && f.next ? function () { app.lesson(f.next.id); } : null, gift: fresh, para: rep.plan.para
  });
};

/* ---------------------------------------------------------------- results */
/* One line of advice: the first thing here that is true is the thing to work on. */
App.prototype.advice = function (o) {
  var r = o.r, L = this.layout, bad = tricky(o.mem, 3, 2).filter(function (x) { return x.miss > 0.12; }), mixed = Object.keys(o.mem.m || {}).sort(function (a, b) { return o.mem.m[b] - o.mem.m[a]; })[0];
  if (!r.wpm && !o.hero) return r.acc >= 95 ? "Your fingers know where they live. From now on, keep your eyes up here." : "Look at the lit key up here, never down at your hands.";
  if (r.acc < o.need.acc) return "Slow down until nearly every key is right. Speed comes by itself after that.";
  if (L.hands === "both" && r.shiftAll >= 4 && r.shiftOk / r.shiftAll < 0.6) return "Hold Shift with the hand that is not typing the letter. You did that " + r.shiftOk + " times out of " + r.shiftAll + ".";
  if (r.beat !== undefined && r.beat < 70) return r.beat + "% of your keys landed on the beat. Tap your foot and let your fingers follow.";
  if (mixed && o.mem.m[mixed] > 2 && mixed[0] !== " " && mixed[1] !== " " && mixed[1] !== "\n") {
    var a = wayTo(L, mixed[0]), b = wayTo(L, mixed[1]); if (a && b && a.code !== b.code) return "You typed " + charName(mixed[1]) + " for " + charName(mixed[0]) + " " + o.mem.m[mixed] + " times. " + capital(charName(mixed[0])) + " is " + (L.home[a.finger] === a.code || !reachText(L, a) ? "under your " + FINGERS[a.finger] : reachText(L, a)) + ".";
  }
  if (bad.length) { var w = wayTo(L, bad[0].ch); if (w) return capital(charName(bad[0].ch)) + " slipped most. It belongs to your " + FINGERS[w.finger] + "."; }
  if (r.even !== null && r.even < 62 && r.right > 60) return "You sprint, then stall. Slow the easy words a little and keep one steady beat.";
  if (o.need.wpm && r.wpm < o.need.wpm * 1.15) return "Clean typing. Now let it run a little faster.";
  if (r.acc >= 98) return "Almost perfect. You can afford to push the speed.";
  return this.lib.tips[Math.floor(this.rnd() * this.lib.tips.length)];
};
/* The keyboard shows where the slips were: pale is none, deep pink is most. */
function heatOf(mem, layout, speed) {
  var out = {}, k = mem.k || {}, usual = median(Object.keys(k).map(function (c) { return k[c][2]; }).filter(Boolean)) || 1, any = 0;
  Object.keys(k).forEach(function (c) { var w = wayTo(layout, c), v = speed ? clamp((k[c][2] / usual - 0.75) / 1.1, 0, 1) : clamp(k[c][1] / 0.25, 0, 1); if (!w || w.code === "Space" || (speed && !k[c][2])) return; any++; if (!out[w.code] || v > out[w.code].v) out[w.code] = { v: v }; });
  Object.keys(out).forEach(function (c) { out[c] = mix3([1, 0.86, 0.89], [0.86, 0.02, 0.16], Math.pow(out[c].v, 0.8)); });
  return any ? out : null;
}
function heatKey(speed) { return el("p", { "class": "ty-heat-key" }, [el("span", { text: speed ? "Fastest" : "No slips" }), el("i", { "aria-hidden": "true" }), el("span", { text: speed ? "Slowest" : "Most slips" })]); }

App.prototype.results = function (o) {
  var app = this, r = o.r, L = this.layout, snap = "ty-r-" + Math.floor(nowMs());
  var fast = r.wpm > 0, slow = tricky(o.mem, 4, 2).filter(function (x) { return x.miss > 0; });
  var tiles = el("dl", { "class": "ty-tiles" }, [
    fast ? tile("Accuracy", r.acc + "%", o.need && o.need.acc && o.code === "lesson" ? "aim for " + o.need.acc + "%" : "", r.acc >= (o.need || {}).acc) : null,
    fast && r.raw ? tile("Raw speed", r.raw + " WPM", "slips included") : null,
    r.even !== null && r.even !== undefined ? tile("Steady beat", r.even + "%", r.even >= 75 ? "very even" : r.even >= 60 ? "fairly even" : "stop and start") : null,
    tile("Best run", plural(r.streak, "key"), "without a slip"),
    r.beat !== undefined ? tile("On the beat", r.beat + "%") : null,
    r.rungs ? tile("Rungs climbed", r.rung + " of " + r.rungs) : null,
    r.fix && r.fixed + r.left ? tile("Slips fixed", r.fixed + " of " + (r.fixed + r.left)) : null,
    L.hands === "both" && r.shiftAll >= 3 ? tile("Shift hand", r.shiftOk + " of " + r.shiftAll, "with the other hand") : null]);
  if (o.tiles) { tiles.textContent = ""; o.tiles.forEach(function (t) { if (t) tiles.appendChild(t); }); }
  while (tiles.children.length > 6) tiles.removeChild(tiles.lastChild);
  var go = o.go, card = el("div", { "class": "ty-card ty-result", id: snap }, [
    el("div", { "class": "ty-result-main" }, [
      o.where ? el("p", { "class": "ty-where", text: o.where }) : null,
      el("h2", { text: o.title }), o.stars === undefined ? null : starRow(o.stars, true),
      el("p", { "class": "ty-hero-n" }, [el("b", { text: o.hero ? o.hero[0] : fast ? String(r.wpm) : r.acc + "%" }), el("span", { text: o.hero ? o.hero[1] : fast ? "words a minute" : "accuracy" })]),
      o.note ? el("p", { "class": "ty-note", text: o.note }) : null,
      el("p", { "class": "ty-advice", text: this.advice(o) }),
      el("div", { "class": "ty-row", "data-snap-skip": true }, [
        go ? hot(keycap(go[0], { cls: "is-go", hint: "Enter", act: go[1] }), "enter") : null,
        o.again ? hot(keycap("Again", { hint: "R", act: o.again }), "r") : null,
        o.skip ? hot(keycap("Move on anyway", { hint: "M", act: o.skip }), "m") : null,
        o.list ? hot(keycap(o.listName || "All lessons", { hint: "L", act: o.list }), "l") : null,
        window.MskSnap ? window.MskSnap.button("ty-cap", "#" + snap, "Typing Expert: " + o.title) : null])]),
    el("div", { "class": "ty-result-more" }, [tiles,
      r.series && r.series.length > 3 && fast ? lineChart({ title: "Speed as you typed", alt: "Speed through the run, from " + r.series[0].wpm + " to " + r.series[r.series.length - 1].wpm + " words a minute", unit: "words a minute", goal: o.need && o.need.wpm, goalName: "Goal", heads: ["Time", "Words a minute", "Slips"],
        points: r.series.map(function (s) { return { x: clock(s.t), y: s.wpm, note: s.bad ? plural(s.bad, "slip") : "", more: [s.bad] }; }) }) : null,
      o.extra || null,
      slow.length ? el("div", { "class": "ty-slips" }, [el("p", { text: "Keys to work on" }), el("ul", {}, slow.map(function (x) { var w = wayTo(L, x.ch); return el("li", { style: w ? "--f:" + FINGER_COLOURS[w.finger] : null }, [el("b", { text: isLetter(x.ch) ? x.ch.toUpperCase() : x.ch }), el("span", { text: Math.round(100 - x.miss * 100) + "%" })]); }))]) : null,
      o.para ? el("p", { "class": "ty-read" }, ["You typed about ", el("a", { href: o.para[0][3], text: o.para[0][2] }), "."]) : null])]);
  var gift = o.gift ? el("div", { "class": "ty-gift" }, [el("p", { text: "New keyboard: " + o.gift.name + ". You earned it with " + plural(o.gift.need, "star") + "." }), keycap("Put it on", { cls: "is-small", act: function () { app.choose("skin", o.gift.id); gift.textContent = ""; gift.appendChild(el("p", { text: o.gift.name + " is on." })); } })]) : null;
  var hot3 = heatOf(o.mem, L), node = el("section", { "class": "ty-results" }, [card, gift, hot3 ? heatKey() : null, el("div", { "class": "ty-gap" })]);
  this.show({ name: "results", node: node, world: o.world, shot: "heat", hold: 900, back: o.list || function () { app.home(); }, shown: function () {
    if (hot3) app.scene.heat(hot3);
    if (o.stars) { app.snd.win(); for (var i = 0; i < o.stars; i++) (function (i) { setTimeout(function () { app.snd.star(i); }, 260 + i * 260); })(i); if (!app.scene.calm) for (i = 0; i < 5; i++) (function (i) { setTimeout(function () { if (app.screen && app.screen.node === node) app.scene.burst([(i - 2) * 5, 6 + (i % 2) * 3, -8], FINGER_LIGHT[i * 2 % 9], 16); }, 200 + i * 170); })(i); }
    else if (o.stars === 0) app.snd.soft();
  } });
};

/* --------------------------------------------------------------- practice */
/* A practice flight that ends in a plain set of results. */
App.prototype.practise = function (o) {
  var app = this;
  this.fly({ id: o.id, title: o.title, level: o.level || "practice", world: o.world || this.home_world(), steps: o.steps, known: "", weak: o.weak || "", link: o.link, ghost: o.ghost, back: o.back || function () { app.home(); }, done: o.done });
};
App.prototype.home_world = function () { var up = this.nextUp(); return up ? this.find(up.id).level.world : "space"; };

App.prototype.warm = function () {
  var app = this, day = dayOf(), known = this.letters(), full = known.length > 25, seed = 7, i, old = this.rnd;
  if (known.length < 7) return this.message("Learn your home row first", "Do the first few Beginner lessons, then come back here every day.", ["Start Beginner", function () { app.map("beginner"); }]);
  for (i = 0; i < day.length; i++) seed = seed * 31 + day.charCodeAt(i) >>> 0;
  this.rnd = rngOf(seed); this.address("#warm");
  var weak = this.weak().filter(isLetter).join(""), here = this.find(ME.last), hard = here ? here.level.id : "beginner";
  this.practise({ id: "warm", title: "Daily warm up", weak: weak, link: "#warm", steps: [
    { k: "type", t: "Wake up your fingers", text: coachText(this.lib, weak.split(""), 10, this.rnd, full ? "" : known) },
    { k: "type", t: "Thirty seconds of words", time: 30, fix: true, make: full ? { g: "common", n: 150 } : { g: "words", n: 90, known: known } },
    full ? { k: "type", t: "Finish in style", fix: true, last: true, make: hard === "beginner" ? { g: "sentences", of: "simple", n: 2 } : hard === "intermediate" ? { g: "sentences", of: "full", n: 2 } : { g: "para", stage: "GCSE", n: 1 } }
      : { k: "type", t: "Finish in style", last: true, make: { g: "words", n: 14, known: known } }
  ], done: function (rep) {
    if (ME.warm.indexOf(day) < 0) ME.warm.push(day); saveMe();
    var n = nowStreak(), best = rep.log[1].r;
    app.results({ title: "Warmed up", r: best, need: { acc: 85, wpm: 0 }, mem: rep.mem, note: n > 1 ? n + " days in a row. See you tomorrow." : "Come back tomorrow to start a run of days.", go: ["Home", function () { app.home(); }], again: function () { app.warm(); }, world: app.screen.world });
  } });
  this.rnd = old;      // the flight keeps the day's own numbers
};
/* Words chosen for the keys this student misses, with the change shown at the end. */
App.prototype.tricky = function () {
  var app = this, list = tricky(ME.mem, 4, 6), known = this.letters(), before = {}, letters, marks, steps = [];
  this.address("#tricky");
  if (!list.length) return this.message("Nothing to fix yet", "Type a few lessons first. Then this trains the keys you miss most.", ["Choose a lesson", function () { app.map(app.nextUp() ? app.find(app.nextUp().id).level.id : "beginner"); }]);
  list.forEach(function (x) { before[x.ch] = Math.round(100 - x.miss * 100); });
  letters = list.map(function (x) { return x.ch; }).filter(isLetter); marks = list.map(function (x) { return x.ch; }).filter(function (c) { return !isLetter(c) && wayTo(app.layout, c); });
  steps.push({ k: "hunt", t: "Find them", keys: list.map(function (x) { return x.ch; }).filter(function (c) { return wayTo(app.layout, c); }).join(""), n: Math.max(8, list.length * 3) });
  if (marks.length) steps.push({ k: "type", t: "Reach and return", make: { g: "reach", keys: marks.join("") } });
  steps.push({ k: "type", t: "Words that use them", text: coachText(this.lib, letters, 12, this.rnd, known.length > 6 ? known : "") });
  steps.push({ k: "type", t: "Check", text: coachText(this.lib, letters, 16, this.rnd, known.length > 6 ? known : ""), help: "late", last: true });
  this.practise({ id: "tricky", title: "My tricky keys", weak: letters.join(""), link: "#tricky", steps: steps, done: function (rep) {
    var rows = list.map(function (x) { var k = rep.mem.k[x.ch]; return [x.ch, before[x.ch], k ? Math.round(100 - k[1] * 100) : null]; }).filter(function (x) { return x[2] !== null; });
    app.results({ title: "Tricky keys trained", r: rep.r, need: { acc: 90, wpm: 0 }, mem: rep.mem, world: app.screen.world, go: ["Train again", function () { app.tricky(); }], list: function () { app.home(); }, listName: "Home",
      extra: el("div", { "class": "ty-slips is-change" }, [el("p", { text: "Accuracy before, and just now" }), el("ul", {}, rows.map(function (x) { var w = wayTo(app.layout, x[0]); return el("li", { style: w ? "--f:" + FINGER_COLOURS[w.finger] : null }, [el("b", { text: isLetter(x[0]) ? x[0].toUpperCase() : x[0] }), el("span", { text: x[1] + "% to " + x[2] + "%" })]); }))]) });
  } });
};
App.prototype.listening = function () {
  var app = this, list = take(this.lib.sent.simple, 4, this.rnd);
  this.address("#listen");
  this.practise({ id: "listen", title: "Listen and type", link: "#listen", steps: list.map(function (s, i) { return { k: "type", t: "Sentence " + (i + 1), text: s, fix: true, blind: true, help: "off", last: i === list.length - 1 }; }), done: function (rep) {
    var all = { right: 0, wrong: 0 }; rep.log.forEach(function (x) { all.right += x.r.right; all.wrong += x.r.wrong; });
    var r = Object.assign({}, rep.r, { acc: Math.floor(100 * all.right / Math.max(1, all.right + all.wrong)), wpm: Math.round(mean(rep.log.map(function (x) { return x.r.wpm; }))) });
    app.results({ title: "Good listening", r: r, need: { acc: 80, wpm: 0 }, mem: rep.mem, world: app.screen.world, go: ["Four more", function () { app.listening(); }], list: function () { app.home(); }, listName: "Home" });
  } });
};

/* ------------------------------------------------------------ speed tests */
var TIMES = [["15", "15 seconds"], ["30", "30 seconds"], ["60", "1 minute"], ["120", "2 minutes"], ["300", "5 minutes"]];
var TEXTS = [["words", "Words"], ["sentences", "Sentences"], ["KS3", "KS3 revision"], ["GCSE", "GCSE revision"], ["ALevel", "A Level revision"], ["python", "Python"], ["own", "My own text"]];
function ruleFor(what, secs) {
  var m = secs / 60;
  if (what === "words") return { g: "common", n: Math.ceil(210 * m) + 20 };
  if (what === "sentences") return { g: "sentences", of: "mixed", n: Math.min(96, Math.ceil(18 * m) + 2) };
  if (what === "python") return { g: "code", of: "lines", n: Math.min(60, Math.ceil(16 * m) + 2) };
  return { g: "para", stage: what === "ALevel" ? "A Level" : what, n: Math.min(9, Math.ceil(3 * m) + 1) };
}
function cleanText(s, layout) {
  s = String(s).replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, "\"").replace(/[\u2010-\u2015\u2212]/g, "-").replace(/\u2026/g, "...").replace(/\s+/g, " ").trim();
  return s.split("").filter(function (c) { return layout.byChar[c]; }).join("").replace(/ +/g, " ").trim().slice(0, 4000);
}
App.prototype.timed = function () {
  var app = this, T = this.pickT || (this.pickT = { secs: "60", what: "words", own: "" }), best = el("p", { "class": "ty-note", role: "status" }), box = el("div", { hidden: T.what !== "own" });
  this.address("#speed");
  function say() { var b = ME.best[T.secs + " " + T.what]; best.textContent = T.what === "own" ? "Your text stays on this page and is never saved." : b ? "Your best is " + b.w + " words a minute. Race the paper plane to beat it." : "Set a time to beat."; box.hidden = T.what !== "own"; }
  var area = el("textarea", { rows: "4", "aria-label": "Paste or type your own text", placeholder: "Paste a paragraph from your own notes", on: { input: function () { T.own = area.value; } } }); area.value = T.own; box.appendChild(area);
  function go() {
    if (T.what !== "own") return app.race(T.secs, T.what);
    var s = cleanText(T.own, app.layout); if (s.length < 20) { best.textContent = "Paste at least a sentence first."; area.focus(); return; }
    app.race(T.secs, "own", s);
  }
  say();
  this.show({ name: "timed", world: this.home_world(), shot: "fly", back: function () { app.home(); }, node: this.doorway(["Home", function () { app.home(); }], "is-wide", [head("Speed test"),
    choices("secs", "How long?", TIMES, T.secs, function (v) { T.secs = v; say(); }), choices("what", "Type what?", TEXTS, T.what, function (v) { T.what = v; say(); }), box, best,
    el("div", { "class": "ty-row" }, [hot(keycap("Start", { cls: "is-go", hint: "Enter", act: go }), "enter")])]) });
};
App.prototype.race = function (secs, what, own) {
  var app = this, key = secs + " " + what, best = ME.best[key], name = TIMES.filter(function (t) { return t[0] === secs; })[0][1], step = { k: "type", t: name + " of " + TEXTS.filter(function (t) { return t[0] === what; })[0][1].replace(/^[A-Z](?=[a-z])/, function (c) { return c.toLowerCase(); }), time: +secs, fix: true, help: "off", last: true };
  if (what === "own") { step.text = own; step.t = name + " of your own text"; } else step.make = ruleFor(what, +secs);
  if (what !== "own") this.address("#speed/" + secs + "/" + what);
  this.practise({ id: key, title: "Speed test", world: what === "words" || what === "sentences" ? "city" : "space", steps: [step], link: what === "own" ? null : "#speed/" + secs + "/" + what, ghost: best && best.t, back: function () { app.timed(); }, done: function (rep) {
    var r = rep.r, beat = r.acc >= 85 && (!best || r.wpm > best.w), rank = rankOf(r.wpm), next = nextRank(r.wpm);
    if (what === "own") beat = false;
    if (beat) { ME.best[key] = { w: r.wpm, a: r.acc, d: dayOf(), t: r.trail }; saveMe(); }
    app.results({ title: r.acc < 85 ? "Too many slips to count" : beat && best ? "A new best" : rank, where: rep.step.t, r: r, need: { acc: 85, wpm: 0 }, mem: rep.mem, world: app.screen.world, stars: undefined,
      note: r.acc < 85 ? "A speed counts from 85% accuracy." : beat && best ? "Up from " + best.w + "." : next ? next[1] + " starts at " + next[0] + " words a minute." : "There is no rank above this one.",
      go: [beat || !best ? "Race your ghost" : "Try again", function () { app.race(secs, what, own); }], list: function () { app.timed(); }, listName: "Another test", para: rep.plan.para });
  } });
};
/* Which level suits this student? One question, one minute. */
App.prototype.place = function () {
  var app = this, looks = false;
  this.address("#check");
  function go(v) {
    looks = v;
    app.practise({ id: "check", title: "One minute check", world: "isles", link: "#check", steps: [{ k: "type", t: "Type as you usually do", time: 60, fix: true, help: "off", hide: "hands", last: true, make: { g: "sentences", of: "simple", n: 26 } }], done: function (rep) {
      var id = placeFor(rep.r, looks), lv = app.level(id); ME.place = id; saveMe();
      app.results({ title: "Start with " + lv.name, r: rep.r, need: { acc: 0, wpm: 0 }, mem: rep.mem, world: lv.world, note: looks ? "Learning to type without looking is the biggest jump you can make." : lv.line, go: ["Open " + lv.name, function () { app.map(id); }], again: function () { app.place(); }, list: function () { app.home(); }, listName: "Home" });
    } });
  }
  this.show({ name: "place", world: "isles", shot: "learn", back: function () { app.home(); }, node: this.doorway(["Home", function () { app.home(); }], "", [head("Do you look at the keys while you type?"),
    el("div", { "class": "ty-row" }, [hot(keycap("Yes, a lot", { hint: "Y", act: function () { go(true); } }), "y"), hot(keycap("Now and then", { hint: "S", act: function () { go(false); } }), "s"), hot(keycap("Hardly ever", { hint: "N", act: function () { go(false); } }), "n")])]) });
};
App.prototype.message = function (title, text, go, more) {
  var app = this;
  this.show({ name: "message", world: this.home_world(), shot: "learn", back: function () { app.home(); }, node: this.doorway(["Home", function () { app.home(); }], "", [head(title, text), el("div", { "class": "ty-row" }, [hot(keycap(go[0], { cls: "is-go", hint: "Enter", act: go[1] }), "enter"), more || null])]) });
};
/* A copy to take to another computer, and the way to load one. Nothing is sent anywhere. */
App.prototype.saveCopy = function () {
  var a = el("a", { href: URL.createObjectURL(new Blob([copyMe()], { type: "application/json" })), download: "typing-expert-" + dayOf() + ".json", hidden: true });
  document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 2000);
  this.toast("Saved. Load the file on your next computer to carry on there.");
};
App.prototype.loadKey = function () {
  var app = this, sure = !ME.keys, file = el("input", { type: "file", accept: ".json,application/json", hidden: true, "aria-label": "Your saved copy" });
  function no() { app.toast("That file is not a Typing Expert copy."); }
  file.addEventListener("change", function () {
    var f = file.files[0], r = new FileReader();
    if (!f) return;
    if (f.size > 1e6) return no();
    r.onerror = no; r.onload = function () { if (!takeMe(r.result)) { file.value = ""; return no(); } app.progress(); if (STORE.get("typing", null)) location.reload(); };      // starting again puts every setting in place
    r.readAsText(f);
  });
  var b = keycap("Load a copy", { cls: "is-small", act: function () { if (!sure) { sure = true; b.querySelector(".ty-cap-t").textContent = "Press again to replace what is here"; return; } file.click(); } });
  return el("span", {}, [b, file]);
};

/* --------------------------------------------------------------- progress */
function dayName(d) { var x = new Date(d + "T12:00:00"); return x.getDate() + " " + ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][x.getMonth()]; }
App.prototype.progress = function () {
  var app = this, best = bestWpm(), next = nextRank(best), days = Object.keys(ME.days).sort(), pts = days.filter(function (d) { return ME.days[d][0]; }).slice(-30), L = this.layout, fingers = byFinger(ME.mem, L).filter(function (f) { return f.n >= 5 && f.finger !== 4 && f.finger !== 5; }), pairs = slowPairs(ME.mem, 6), mode = false, sure = false, snap = "ty-progress";
  this.address("#progress");
  if (!ME.keys) return this.message("Your progress starts here", "Finish one lesson and this page fills in.", ["Choose a level", function () { app.home(); }], this.loadKey());
  var most = fingers.reduce(function (m, f) { return Math.max(m, 100 - f.acc); }, 10);
  var flip = keycap("Show slow keys", { cls: "is-small", act: function () { mode = !mode; app.scene.heat(heatOf(ME.mem, L, mode)); flip.querySelector(".ty-cap-t").textContent = mode ? "Show slips" : "Show slow keys"; key.replaceChildren.apply(key, Array.prototype.slice.call(heatKey(mode).childNodes)); } }), key = heatKey(false);
  var certs = this.lib.levels.filter(function (lv) { return ME.certs[lv.id]; });
  var wipe = keycap("Clear my progress", { cls: "is-small is-plain", act: function () { if (!sure) { sure = true; wipe.querySelector(".ty-cap-t").textContent = "Press again to clear everything"; return; } forgetMe(); app.home(); app.toast("Your progress has been cleared."); } });
  var node = el("section", { "class": "ty-results" }, [el("div", { "class": "ty-card ty-result is-tall", id: snap }, [
    el("div", { "class": "ty-result-main" }, [el("div", { "data-snap-skip": true }, [this.backKey("Home", function () { app.home(); })]), el("h2", { text: "My progress" }), el("p", { "class": "ty-hero-n" }, [el("b", { text: String(best) }), el("span", { text: "best words a minute" })]),
      el("p", { "class": "ty-note", text: "Rank: " + rankOf(best) + (next ? ". " + next[1] + " at " + next[0] + "." : ".") }),
      el("dl", { "class": "ty-tiles" }, [tile("Days in a row", String(nowStreak())), tile("Time typing", longTime(ME.secs)), tile("Right keys", ME.keys.toLocaleString("en-GB")), tile("Stars", allStars() + " of " + 3 * this.lib.levels.reduce(function (n, lv) { return n + lessonsOf(lv).length; }, 0))]),
      certs.length ? el("div", { "class": "ty-row", "data-snap-skip": true }, certs.map(function (lv) { return keycap(lv.name + " certificate", { cls: "is-small", icon: "i-trophy", act: function () { app.certificate(lv.id); } }); })) : null,
      el("div", { "class": "ty-row", "data-snap-skip": true }, [hot(keycap("Train my tricky keys", { cls: "is-go", hint: "Enter", act: function () { app.tricky(); } }), "enter"), window.MskSnap ? window.MskSnap.button("ty-cap", "#" + snap, "Typing Expert: my progress") : null])]),
    el("div", { "class": "ty-result-more" }, [
      pts.length ? lineChart({ title: "Best speed each day", alt: "Best speed on each of the last " + plural(pts.length, "day") + ", now " + ME.days[pts[pts.length - 1]][0] + " words a minute", unit: "words a minute", goal: next && next[0] < best * 2.2 ? next[0] : 0, goalName: next && next[1], heads: ["Day", "Best words a minute", "Accuracy"],
        points: pts.map(function (d) { var v = ME.days[d]; return { x: dayName(d), y: v[0], note: Math.floor(v[1] / Math.max(1, v[2])) + "% accuracy", more: [Math.floor(v[1] / Math.max(1, v[2])) + "%"] }; }) }) : null,
      fingers.length > 2 ? barList({ title: "How often each finger slips", rows: fingers.map(function (f) { return { name: capital(f.name.replace(" finger", "")), colour: FINGER_COLOURS[f.finger], share: (100 - f.acc) / most, value: 100 - f.acc + "%", note: f.speed ? "About " + f.speed + " milliseconds a key" : "" }; }), heads: ["Finger", "Slips", "Milliseconds a key"], table: fingers.map(function (f) { return [capital(f.name), 100 - f.acc + "%", f.speed || ""]; }) }) : null,
      pairs.length > 2 ? el("div", { "class": "ty-slips" }, [el("p", { text: "Your slowest letter pairs" }), el("ul", {}, pairs.map(function (x) { return el("li", {}, [el("b", { text: x.pair }), el("span", { text: (x.ms / 1000).toFixed(2) + " s" })]); }))]) : null,
      el("div", { "class": "ty-row", "data-snap-skip": true }, [keycap("Save a copy", { cls: "is-small", act: function () { app.saveCopy(); } }), this.loadKey(), wipe])])]),
    el("div", { "class": "ty-row is-heat" }, [key, flip]), el("div", { "class": "ty-gap" })]);
  this.show({ name: "results", node: node, world: this.home_world(), shot: "heat", back: function () { app.home(); }, shown: function () { app.scene.heat(heatOf(ME.mem, L, false)); } });
};

/* --------------------------------------------------------------- settings */
App.prototype.settings = function () {
  var app = this, s = ME.set, stars = allStars(), yes = [["yes", "On"], ["no", "Off"]];
  this.address("#settings");
  function pick(k) { return function (v) { app.choose(k, v); }; }
  var skins = el("fieldset", { "class": "ty-choice" }, [el("legend", { text: "Keyboard colours: " + plural(stars, "star") + " so far" })]), row = el("div", { "class": "ty-choice-row is-skins" });
  SKINS.forEach(function (k) {
    var ok = skinReady(k), input = el("input", { type: "radio", name: "ty-c-skin", id: "ty-c-skin-" + k.id, value: k.id, disabled: !ok, on: { change: function () { app.choose("skin", k.id); } } }); input.checked = s.skin === k.id;
    row.appendChild(input); row.appendChild(el("label", { "for": "ty-c-skin-" + k.id, style: "--c:" + k.cap + ";--b:" + k.body + ";--t:" + k.trim }, [el("i", { "aria-hidden": "true" }), k.name, ok ? null : el("small", { text: plural(k.need, "star") })]));
  });
  skins.appendChild(row);
  this.show({ name: "settings", world: this.home_world(), shot: "learn", back: function () { app.home(); }, node: this.doorway(["Home", function () { app.home(); }], "is-wide", [head("Settings"), el("div", { "class": "ty-set" }, [
    choices("layout", "My keyboard", [["auto", "Find out"], ["uk", "UK"], ["mac", "UK Mac"], ["us", "US"]], s.layout, pick("layout")),
    choices("hands", "I type with", [["both", "Both hands"], ["left", "Left hand"], ["right", "Right hand"]], s.hands, pick("hands")),
    choices("pace", "Speed goals", [["gentle", "Gentle"], ["standard", "Standard"], ["fast", "Fast"]], s.pace, pick("pace")),
    choices("help", "Light up the next key", [["auto", "Fade as I improve"], ["always", "Always"], ["never", "Never"]], s.help, pick("help")),
    choices("view", "Picture", [["3d", "3D"], ["flat", "Simple"]], s.view, pick("view")),
    choices("glass", "Hands", [["glass", "Glass"], ["solid", "Solid"], ["off", "Hidden"]], s.glass, pick("glass")),
    choices("world", "World", [["auto", "Follow my level"], ["isles", "Keycap Isles"], ["city", "Switch City"], ["space", "Deep Space"]], s.world, pick("world")),
    choices("sound", "Sound", [["off", "Off"], ["keys", "Keys"], ["tune", "Play a tune as I type"]], s.sound, pick("sound")),
    this.snd.canSpeak() ? choices("voice", "Read each step aloud", yes, s.voice ? "yes" : "no", function (v) { app.choose("voice", v === "yes"); }) : null,
    choices("size", "Text size", [["0", "Small"], ["1", "Medium"], ["2", "Large"]], String(s.size), function (v) { app.choose("size", +v); }),
    choices("calm", "Less movement", yes, this.isCalm() ? "yes" : "no", function (v) { app.choose("calm", v === "yes"); }), skins])]) });
};

/* ------------------------------------------------------------ certificate */
App.prototype.certificate = function (id) {
  var app = this, lv = this.level(id), c = ME.certs[id], name;
  if (!c) return this.map(id);
  this.address("#certificate/" + id);
  function put() { who.textContent = ME.name || "Your name"; }
  var who = el("p", { "class": "ty-cert-name" }), paper = el("div", { "class": "ty-cert is-" + lv.world, id: "ty-cert" }, [
    el("p", { "class": "ty-cert-top", text: "MskProd Computing" }), el("h2", { text: "Typing Expert" }), el("p", { text: "This certificate is awarded to" }), who,
    el("p", { text: "for passing the " + lv.name + " test at" }), el("p", { "class": "ty-cert-n" }, [el("b", { text: c.w + " words a minute" }), " and ", el("b", { text: c.a + "% accuracy" })]), el("p", { "class": "ty-cert-d", text: new Date(c.d + "T12:00:00").toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }) })]);
  name = el("input", { type: "text", id: "ty-name", maxlength: "40", autocomplete: "off", spellcheck: "false", on: { input: function () { ME.name = name.value.trim(); put(); saveMe(); } } }); name.value = ME.name; put();
  var at = this.lib.levels.indexOf(lv), on = this.lib.levels[at + 1], snap = window.MskSnap ? window.MskSnap.button("ty-cap") : null;
  // the button is beside the certificate, not on it, so it says what to picture
  if (snap) { snap.setAttribute("data-snap-own", ""); snap.addEventListener("click", function () { window.MskSnap.run(snap, paper, { caption: lv.name + " certificate" }); }); }
  this.show({ name: "cert", world: lv.world, shot: "hero", back: function () { app.map(id); }, node: el("section", { "class": "ty-award" }, [paper, el("div", { "class": "ty-card" }, [
    el("div", { "class": "ty-field" }, [el("label", { "for": "ty-name", text: "Name to print" }), name, el("small", { text: "It stays on this device." })]),
    el("div", { "class": "ty-row" }, [on ? hot(keycap("On to " + on.name, { cls: "is-go", hint: "Enter", act: function () { app.map(on.id); } }), "enter") : null, keycap("Print", { icon: "i-print", act: function () { window.print(); } }), snap, hot(keycap("All lessons", { hint: "L", act: function () { app.map(id); } }), "l")])]), el("div", { "class": "ty-gap" })]),
    shown: function () { app.scene.show("well done ", 0.3); } });
};

/* -------------------------------------------------------------- addresses */
/* Every lesson and test has its own address, so a teacher can set one. now means the student chose it here. */
App.prototype.open = function (hash, now) {
  var a = String(hash || "").replace(/^#/, "").split("/"), id = a[0], f = this.find(id);
  if (this.level(id)) return this.map(id);
  if (f) return now ? this.lesson(id) : this.door(id);
  if (id === "speed" && TIMES.some(function (t) { return t[0] === a[1]; }) && TEXTS.some(function (t) { return t[0] === a[2] && t[0] !== "own"; })) { this.pickT = { secs: a[1], what: a[2], own: "" }; return this.timed(); }
  if (id === "certificate" && ME.certs[a[1]]) return this.certificate(a[1]);
  var to = { speed: "timed", warm: "warm", tricky: "tricky", check: "place", progress: "progress", settings: "settings", comets: "comets", listen: "listening" }[id];
  if (to && (to !== "listening" || this.snd.canSpeak())) return this[to]();
  this.home();
};
