/* Typing Expert: a flight, from the first step of a lesson to the last.

   A plan is a title and a list of steps. Each kind of step below knows how to
   set itself up and what to do with a key; everything they share is in fly():
   the paper the line is on, the lights and hands, the clock, and pausing. */
var WALKED = { pair: 1, mix: 1, reach: 1, text: 1, digits: 1 };      // lines that are drills, not writing: their speed is not a real speed
var EACH = 3.2;      // how far the world goes by for each letter

function nowMs() { return window.performance.now(); }
/* When a key really went down, which is a little before the page hears of it. */
function stamp(e) { var n = nowMs(); return e && e.timeStamp > 0 && Math.abs(n - e.timeStamp) < 1000 ? e.timeStamp : n; }
function capital(s) { return s.charAt(0).toUpperCase() + s.slice(1); }

App.prototype.fly = function (plan) {
  var app = this, scene = app.scene, snd = app.snd, lib = app.lib, rnd = app.rnd, steps = plan.steps;
  var at = -1, step = null, act = null, run = null, paper = null, state = "", was = "", lock = 0, lastKey = 0, lit = false, pausedAt = 0, retried = false, timer = 0, hudAt = 0, ring = 0, told = "", saidFix = false;
  var mem = {}, log = [];

  /* ------------------------------------------------------- the page */
  var h = el("h2", { "class": "ty-h", id: "ty-h", tabindex: "-1" }), where = el("p", { "class": "ty-where" });
  var nWpm = el("b"), nAcc = el("b"), nTime = el("b"), wWpm = el("span", {}, [nWpm, " WPM"]), wAcc = el("span", {}, [nAcc, " accuracy"]), wTime = el("span", { "class": "is-time" }, [nTime]), rival = el("span", { "class": "ty-rival", hidden: true });
  var hud = el("div", { "class": "ty-hud", "aria-hidden": "true" }, [rival, wWpm, wAcc, wTime]);
  var body = el("div", { "class": "ty-body" }), help = el("p", { "class": "ty-help", role: "status" }), bar = el("div", { "class": "ty-prog", "aria-hidden": "true" }, [el("i")]);
  var dots = el("ol", { "class": "ty-dots", "aria-hidden": "true" }, steps.length > 1 ? steps.map(function () { return el("li"); }) : []);
  var card = el("div", { "class": "ty-paper" }, [el("div", { "class": "ty-paper-top" }, [el("div", {}, [where, h]), hud]), body, help, bar, dots]);
  var veil = el("div", { "class": "ty-veil", hidden: true });
  var node = el("section", { "class": "ty-fly", "aria-labelledby": "ty-h" }, [el("div", { "class": "ty-fly-top" }, [keycap("Pause", { cls: "is-small", icon: "i-pause", hint: "Esc", act: function () { pause(); } })]), card, el("div", { "class": "ty-gap" }), veil]);

  function tell(text, finger, tone, aloud) {
    var k = text + tone; if (k === told) return;
    told = k; help.className = "ty-help" + (tone ? " is-" + tone : ""); help.textContent = "";
    if (finger !== undefined && finger !== null) help.appendChild(el("i", { style: "background:" + FINGER_COLOURS[finger], "aria-hidden": "true" }));
    help.appendChild(document.createTextNode(text));
    if (aloud) snd.say(text);
  }
  function progress(k) { bar.firstChild.style.transform = "scaleX(" + clamp(k, 0, 1).toFixed(4) + ")"; }
  function wayOf(ch) { return ch === null || ch === undefined ? null : wayTo(app.layout, ch); }

  /* --------------------------------------------------- lights and hands */
  /* now: the next key is lit at once. late: only after a pause, so the student
     has to remember it. off: only after a wrong key. */
  function helpMode() {
    var h = ME.set.help;
    if (h === "always") return "now";
    if (h === "never") return "off";
    if (step.help) return step.help;
    if (step.hide === "all" || (step.last && plan.level !== "beginner")) return "off";
    return plan.level === "beginner" ? "now" : plan.level === "advanced" ? "off" : "late";
  }
  function light(force) {
    if (!run || run.done()) { scene.aim(null, null); return; }
    lit = !!force || helpMode() === "now";
    scene.aim(wayOf(run.want(0)), wayOf(run.want(1)), !lit);
  }

  /* ----------------------------------------------- one key, in any step */
  function strike(ch, code, e, t) {
    var want = run.want(0), w = wayOf(want), out, held = app.held;
    if (run.t0 !== null && !run.time && !run.beat && t - run.last > 6000) run.rest(t - run.last - 900);
    if (want && ch !== want && ch.toLowerCase() === want.toLowerCase() && e && e.getModifierState && e.getModifierState("CapsLock")) { scene.flash(code, -1); tell("Caps Lock is on. Tap it once.", null, "bad"); return null; }
    out = run.press(ch, t, { code: code, shift: w && w.shift ? (held[w.shift] ? w.shift : held.ShiftLeft ? "ShiftLeft" : held.ShiftRight ? "ShiftRight" : null) : null });
    if (out.over || out.ignored) return null;
    lastKey = t; if (state === "ready") state = "go";
    if (out.ok) { scene.good(w, ch); snd.key(ch === " "); scene.travel(1, EACH); }
    else { scene.bad(code, w); snd.bad(); }
    return out;
  }

  /* ------------------------------------------------------- kinds of step */
  var KINDS = {
    /* How to sit: tick each thing off with a thumb. */
    posture: function () {
      var items = ["Feet flat on the floor", "Back straight, shoulders loose", "Elbows by your sides", "Wrists up, like these hands", "Eyes on the screen, not on the keys"], n = 0, since = 0;
      var list = el("ol", { "class": "ty-ticks" }, items.map(function (t, i) { return el("li", { "class": i ? "" : "is-now" }, [icon("i-check"), t]); }));
      body.appendChild(list); tell("Tap Space with a thumb when each one is done.", 5, "", true); scene.aim(wayOf(" "), null);
      return {
        key: function (ch) {
          if (ch !== " ") return tell("Tap Space, the long key at the bottom, with a thumb.", 5, "bad");
          scene.good(wayOf(" "), " "); snd.key(true); list.children[n].className = "is-done"; n++; progress(n / items.length);
          if (n === items.length) return finish();
          list.children[n].className = "is-now"; since = nowMs(); snd.say(items[n]);
        },
        frame: function (t) {      // the hands show the wrong way, then the right way
          var k = n === 3 ? (t - since) / 1000 % 4 : 9; scene.hands.sag = scene.calm ? 0 : k < 1.6 ? ease(k / 0.4) : 1 - ease((k - 1.6) / 0.4); if (n !== 3) scene.hands.sag = 0;
        }
      };
    },
    /* Find F and J by touch, three times over. */
    bumps: function () {
      var round = 0, got = {}, chips = {}, row = el("div", { "class": "ty-chips" }), clear = 0;
      ["KeyF", "KeyJ"].forEach(function (c) { row.appendChild(chips[c] = el("span", { "class": "ty-chip has-bump", text: c.slice(3) })); });
      body.appendChild(row); tell("Slide your fingers along the middle row until you feel two small bumps. Press both keys.", null, "", true); scene.light(["KeyF", "KeyJ"]); scene.aim(null, null);
      return {
        key: function (ch, code) {
          if (nowMs() < clear) return;
          if (code !== "KeyF" && code !== "KeyJ") {
            var k = app.layout.byCode[code], near = k && k.cx > 7.3 ? "KeyJ" : "KeyF"; scene.bad(code, wayOf(near === "KeyF" ? "f" : "j")); snd.bad();
            return tell("That was " + keyName(app.layout, code) + ". The bump is " + (moveFrom(app.layout, code, near) || "on " + near.slice(3)) + ".", null, "bad");
          }
          scene.good(wayOf(ch.toLowerCase()), ch, true); snd.key(); got[code] = 1; chips[code].className = "ty-chip has-bump is-on";
          if (!got.KeyF || !got.KeyJ) return;
          round++; progress(round / 3);
          if (round === 3) return finish();
          clear = nowMs() + 700; tell(round === 1 ? "Found them. Lift your hands off, look at me, and find them again." : "Once more, with your eyes shut.", null, "good", true);
          setTimeout(function () { got = {}; chips.KeyF.className = chips.KeyJ.className = "ty-chip has-bump"; }, 700);
        }
      };
    },
    /* Rest one hand on its keys. Some keyboards cannot report four keys at
       once, so each one counts for a short while after it goes down. */
    hold: function () {
      var want = step.keys.split("").map(wayOf), when = {}, row = el("div", { "class": "ty-chips" }), chips = {}, codes = want.map(function (w) { return w.code; });
      want.forEach(function (w) { var c = chips[w.code] = el("span", { "class": "ty-chip", style: "--f:" + FINGER_COLOURS[w.finger] }, [w.key.cap, el("small", { text: FINGERS[w.finger].replace(/^(left|right) | finger/g, "") })]); row.appendChild(c); });
      body.appendChild(row); tell("Rest one finger on each key, then press them all down together.", null, "", true); scene.light(codes); scene.aim(null, null);
      function fresh(t) { var n = 0; codes.forEach(function (c) { var on = when[c] && t - when[c] < 2500; if (on) n++; chips[c].className = "ty-chip" + (on ? " is-on" : ""); }); progress(n / codes.length); return n; }
      return {
        key: function (ch, code) {
          if (codes.indexOf(code) < 0) { scene.flash(code, -1); snd.bad(); return tell("That was " + keyName(app.layout, code) + ". Look at the hands: which keys are lit?", null, "bad"); }
          when[code] = nowMs(); scene.good(wayOf(ch.toLowerCase()), ch, true); snd.key();
          if (fresh(nowMs()) === codes.length) finish();
        },
        frame: function (t) { fresh(t); }
      };
    },
    tap: function () { return big(step.keys.split(""), "now", function (w) { return "Use your " + FINGERS[w.finger] + "."; }); },
    /* One new key: watch the reach, make it, come home, and make it again. */
    meet: function () {
      var w = wayOf(step.key), home = w && app.layout.home[w.finger], hk = home && app.layout.byCode[home].base, reach = reachText(app.layout, w);
      if (!w) return big(["f"], "now", function () { return "This key is not on your keyboard."; });
      var seq = home === w.code || w.code === "Space" || w.shift ? [step.key, step.key, step.key, step.key] : [step.key, hk, step.key, hk, step.key];
      var o = big(seq, "now", function (v) {
        if (v.code !== w.code) return "Back home to " + keyName(app.layout, v.code) + ".";
        if (w.code === "Space") return "Either thumb. Whichever feels easier.";
        return capital(FINGERS[w.finger]) + (reach ? ": " + reach : "") + (w.shift ? ". Hold the " + (w.shift === "ShiftLeft" ? "left" : "right") + " Shift" + (app.layout.hands === "both" ? " with your other hand." : " too.") : ".");
      });
      var next = nowMs() + 600, frame = o.frame;
      o.frame = function (t, dt) { if (frame) frame(t, dt); if (state === "ready" && t > next && !scene.calm) { scene.hands.tap(w, 420); scene.soft[w.code] = scene.t + 0.42; next = t + 1500; } };
      return o;
    },
    /* One key after another, in any order: how quickly is each one found? */
    hunt: function () {
      var pool = step.keys.split(""), seq = take(pool, step.n || pool.length, rnd);
      return big(seq, "late", function () { return ""; }, true);
    },
    type: function () {
      var made = step.text !== undefined ? { text: step.text, code: step.code } : makeText(lib, step.make, app.layout, rnd, { seen: ME.seen, weak: plan.weak });
      if (made.para) made.para.forEach(function (p) { ME.seen = ME.seen.filter(function (x) { return x !== p[0]; }).concat([p[0]]).slice(-24); });
      act = act || {}; plan.para = made.para || plan.para; plan.code = made.title;
      return line(made, step.time);
    },
    /* Eight short lines, each a little faster than the one before. */
    ladder: function () {
      var base = needOf(step, ME.set.pace).wpm, n = step.rungs, goals = [], rung = 0, tries = 0, top = 0, best = null, list = el("ol", { "class": "ty-rungs", "aria-hidden": "true" }), hold = el("div");
      for (var i = 0; i < n; i++) { goals.push(Math.round(base * (0.55 + i * 0.15))); list.appendChild(el("li", { text: String(goals[i]) })); }
      body.appendChild(list); body.appendChild(hold);
      function climb(word) {
        for (var k = 0; k < n; k++) list.children[k].className = k < rung ? "is-done" : k === rung ? "is-now" : "";
        hold.textContent = ""; var o = line(makeText(lib, step.make, app.layout, rnd, {}), 0, hold); me.key = o.key; me.over = end; lock = nowMs() + 500; state = "ready"; progress(rung / n);
        tell((word ? word + " " : "") + "This rung is " + goals[rung] + " words a minute.");
      }
      function end() {
        var r = run.result(nowMs()), ok = r.wpm >= goals[rung] && r.acc >= step.acc; r.real = true; keepRun(r); learn(mem, r);
        if (!best || r.wpm > best.wpm && r.acc >= step.acc) best = r;
        if (ok) { top = goals[rung]; rung++; tries = 0; snd.gate(); if (rung === n) return done(); return climb(r.wpm + " words a minute. Up you go."); }
        tries++; if (tries === 2) return done();
        climb(r.acc < step.acc ? "Only " + r.acc + "% accuracy. Try that rung again." : "That was " + r.wpm + ". Try that rung again.");
      }
      function done() { best.rung = rung; best.rungs = n; best.top = top; best.wpm = Math.max(top, 0); best.kept = true; finish(best); }
      var me = {}; setTimeout(function () { climb(""); }, 0);
      return me;
    }
  };

  /* One big key at a time. */
  function big(seq, mode, say, count) {
    run = new Run(seq.join(""), { layout: app.layout });
    var face = el("span", { "class": "ty-face" }), left = el("p", { "class": "ty-left", "aria-hidden": "true" }); body.appendChild(el("div", { "class": "ty-big" }, [face])); if (count) body.appendChild(left);
    step.help = step.help || mode;
    function ask(quiet) {
      var ch = run.want(0), w = wayOf(ch), name = ch === " " ? "Space" : isLetter(ch) ? ch.toUpperCase() : ch;
      face.textContent = name; face.className = "ty-face" + (name.length > 1 ? " is-word" : ""); face.style.setProperty("--f", FINGER_COLOURS[w.finger]);
      if (!scene.calm && !quiet) { face.style.animation = "none"; void face.offsetWidth; face.style.animation = ""; }
      if (count) left.textContent = run.i + 1 + " of " + seq.length;
      var s = say(w); told = ""; tell(s || " ", s ? w.finger : null); if (s && ME.set.voice) snd.say((ch === " " ? "" : charName(ch) + ". ") + s); else if (count && ME.set.voice) snd.say(charName(ch));
      light();
    }
    ask(true);
    return {
      key: function (ch, code, e, t) {
        var want = run.want(0), out = strike(isLetter(want) ? ch.toLowerCase() : ch, code, e, t);
        if (!out) return;
        progress(run.i / seq.length);
        if (out.done) return finish();
        if (out.ok) return ask();
        var w = wayOf(want); tell(helpFor(app.layout, want, code), w.finger, "bad"); light(true);
      }
    };
  }

  /* A line, a page or a program to type. */
  function line(made, time, into) {
    run = new Run(made.text, { fix: step.fix, time: time || 0, layout: app.layout, code: made.code, beat: step.beat });
    paper = new Paper(run, { big: step.big, blind: step.blind, colour: function (c) { var w = wayOf(c); return w ? FINGER_COLOURS[w.finger] : null; } });
    (into || body).appendChild(paper.box); paper.scroll(); ring = 0; saidFix = false;
    app.keys.setAttribute("aria-label", "Type: " + made.text.split(/\s+/).slice(0, 14).join(" "));
    if (step.blind) { tell("Listen, then type it. Press the up arrow to hear it again.", null, ""); snd.say(made.text, true, 0.85); }
    else tell(time ? "Start when you are ready. The clock starts with your first key." : step.beat ? "One key on every beat. Listen, then join in." : step.fix ? "Start when you are ready. Backspace fixes a slip." : "Start when you are ready.", null, "");
    light();
    return {
      key: function (ch, code, e, t) {
        var want = run.want(0), out = strike(ch, code, e, t);
        if (!out) return;
        paper.mark(out.at);
        if (out.done) return act.over ? act.over() : finish();
        if (out.ok) { if (told && !step.quiet) tell(" "); return light(); }
        if (step.fix) { light(); if (!saidFix) { saidFix = true; tell(out.skipped ? "You skipped to the next word. Backspace takes you back." : "Backspace fixes it. Ctrl and Backspace takes the whole word.", null, "bad"); } return; }
        var w = wayOf(want); tell(helpFor(app.layout, want, code), w && w.finger, "bad"); light(true);
      },
      again: function () { snd.say(made.text, true, 0.8); }
    };
  }

  /* ------------------------------------------------------ step to step */
  function shotOf() {
    if (step.k === "posture") return "side";
    if (step.k !== "type" && step.k !== "ladder") return "learn";
    return plan.level === "beginner" ? "learn" : "fly";
  }
  function begin(i) {
    at = i; step = Object.assign({}, steps[i]); state = "ready"; lock = nowMs() + 400; run = null; paper = null; act = null; lastKey = nowMs(); told = "";
    clearTimeout(timer); h.textContent = step.t; where.textContent = plan.title + (steps.length > 1 ? ", step " + (i + 1) + " of " + steps.length : "");
    for (var k = 0; k < dots.children.length; k++) dots.children[k].className = k < i ? "is-done" : k === i ? "is-now" : "";
    body.textContent = ""; help.textContent = ""; app.pauseBox(node, veil); card.className = "ty-paper is-" + step.k; progress(0);
    scene.heat(null); scene.show(null); scene.light([]); scene.setGate(null); scene.ghost(null); scene.hands.sag = 0; scene.hide(step.hide || ""); scene.setShot(app.shot(shotOf())); scene.known(knownCodes());
    wWpm.hidden = wAcc.hidden = !(step.k === "type" || step.k === "ladder") || !!step.quiet; wTime.hidden = !step.time; nWpm.textContent = "0"; nAcc.textContent = "100%"; nTime.textContent = step.time ? clock(step.time) : ""; rival.hidden = !(plan.ghost && step.time); rival.textContent = "Racing your ghost"; rival.className = "ty-rival is-up";
    app.focusKeys(); act = KINDS[step.k](); snd.restart();
    if (ME.set.voice && step.k !== "type") snd.say(step.t);
  }
  /* In Beginner, keys that have not been met yet are dimmed. */
  function knownCodes() {
    if (plan.level !== "beginner") return null;
    var s = plan.known + " "; if (step.make && step.make.known) s += step.make.known; if (step.keys) s += step.keys;
    return s.split("").map(function (c) { var w = wayOf(c); return w && w.code; });
  }
  function finish(given) {
    if (state === "over") return;
    state = "over"; scene.aim(null, null); scene.light([]); scene.allUp(); scene.setGate(null); scene.hands.sag = 0; progress(1);
    var r = given || (run ? run.result(nowMs()) : null), lastOne = at === steps.length - 1;
    if (r && !r.kept) {
      if (step.k !== "type") r.wpm = 0;
      r.real = step.k === "type" && r.right >= 40 && !(step.make && WALKED[step.make.g]);
      if (step.time) r.trail = run.trail(step.time);
      keepRun(r); learn(mem, r);
    }
    saveMe(); log.push({ step: step, r: r }); act = null;
    if (lastOne) { timer = setTimeout(function () { plan.done({ plan: plan, step: step, r: r, log: log, mem: mem }); }, 450); return; }
    if (step.k === "type" && r.acc < 75 && !retried && !step.time) { retried = true; return slower(r); }
    retried = false; snd.gate();
    var good = !r ? "Good. That is how pilots sit." : step.k === "hunt" ? "Found in " + (median(run.log.filter(function (e) { return e.ok && e.gap; }).map(function (e) { return e.gap; })) / 1000).toFixed(1) + " seconds each." : step.k === "type" ? r.acc + "% accuracy" + (r.wpm ? " at " + r.wpm + " words a minute." : ".") : "That is it.";
    if (!r && step.k !== "posture") good = "That is it. Those keys are home.";
    tell(good + " Next: " + steps[at + 1].t + ".", null, "good");
    timer = setTimeout(function () { begin(at + 1); }, 1500);
  }
  /* A wobbly practice line is worth one more go, slowly. */
  function slower(r) {
    state = "ask"; body.textContent = ""; tell(r.acc + "% accuracy. Halve your speed and try once more: right comes before fast.", null, "bad");
    body.appendChild(el("div", { "class": "ty-row" }, [keycap("Once more", { cls: "is-go", hint: "Enter", act: function () { begin(at); } }), keycap("Carry on", { hint: "C", act: function () { retried = false; begin(at + 1); } })]));
    lock = nowMs() + 600; h.focus({ preventScroll: true });
  }

  /* ------------------------------------------------------------ pausing */
  function pause() {
    if (state !== "ready" && state !== "go") return;
    was = state; state = "paused"; pausedAt = nowMs(); snd.hush();
    app.pauseBox(node, veil, step.time && was === "go" ? "This step starts again when you carry on." : "", [keycap("Carry on", { cls: "is-go", hint: "Enter", act: resume }), keycap("Start this step again", { hint: "S", act: function () { begin(at); } }), keycap("Leave", { hint: "L", act: leave })], plan.link);
  }
  function resume() {
    if (state !== "paused") return;
    if (step.time && was === "go") return begin(at);
    app.pauseBox(node, veil); state = was; if (run) run.rest(nowMs() - pausedAt); lastKey = nowMs(); lock = nowMs() + 250; app.focusKeys();
  }
  function leave() { plan.back(); }

  /* ------------------------------------------------------- every frame */
  function frame(dt) {
    var t = nowMs();
    if (act && act.frame && state !== "paused") act.frame(t, dt);
    if (state !== "go" && state !== "ready") return;
    if (run && !lit && state === "go" && helpMode() === "late" && t - lastKey > 1500 && !step.time) { light(true); var w = wayOf(run.want(0)); if (w) tell(capital(charName(run.want(0))) + ": " + FINGERS[w.finger] + (reachText(app.layout, w) ? ", " + reachText(app.layout, w) : "") + ".", w.finger); }
    if (step.beat && run) beat(t);
    if (!run || (step.k !== "type" && step.k !== "ladder")) return;
    var secs = run.seconds(t);
    if (run.time && run.t0 !== null && secs >= run.time) { run.stop(run.t0 + run.time * 1000); return finish(); }
    if (step.k === "type") progress(run.time ? secs / run.time : run.i / run.cells.length);
    rings(secs);
    if (t < hudAt) return;
    hudAt = t + 160;
    var all = run.right + run.wrong;
    nWpm.textContent = String(run.t0 === null ? 0 : Math.round(run.live(t))); nAcc.textContent = (all ? Math.floor(100 * run.right / all) : 100) + "%";
    if (run.time) { var over = Math.ceil(run.time - secs); nTime.textContent = clock(over); wTime.className = "is-time" + (over <= 5 && run.t0 !== null ? " is-last" : ""); }
    if (plan.ghost && run.time) { var d = Math.round(run.right - trailAt(plan.ghost, secs / run.time)); if (run.t0 !== null) rival.textContent = d === 0 ? "Level with your ghost" : Math.abs(d) + (d > 0 ? " ahead of your ghost" : " behind your ghost"); rival.className = "ty-rival" + (d >= 0 ? " is-up" : ""); scene.ghost(run.t0 === null ? 0 : -d); }
  }
  /* A ring at every quarter; the last one is the finish. */
  function rings(secs) {
    var n = run.cells.length, short = !run.time && n < 40, marks = short ? [1] : [0.25, 0.5, 0.75, 1], share = run.time ? secs / run.time : run.i / n, out = [];
    marks.forEach(function (m, k) { if (k < ring) return; var z = run.time ? -(m - share) * run.time * 13 : -((m * n - run.i) * EACH + Math.max(0, scene.goal - scene.go)); out.push({ z: z - 4, last: m === 1 }); });
    if (share >= marks[ring] && marks[ring] < 1) { ring++; snd.gate(); }
    scene.setGate(out);
  }
  var beatAt = 0, beatN = 0;
  function beat(t) {
    var gap = 60000 / step.beat; if (!beatAt || t - beatAt > gap * 3) { beatAt = t; beatN = 0; }
    if (t < beatAt) return;
    beatAt += gap; snd.tick(beatN % 4 === 0); beatN++; if (paper) { paper.box.classList.remove("is-beat"); void paper.box.offsetWidth; paper.box.classList.add("is-beat"); }
  }

  /* --------------------------------------------------------------- keys */
  app.show({
    name: "fly", node: node, world: plan.world, keepFocus: true, frame: frame, pause: pause,
    sized: function () { if (paper) { paper.lh = 0; paper.scroll(); } },
    leave: function () { clearTimeout(timer); snd.hush(); act = null; state = "gone"; scene.aim(null, null); scene.light([]); scene.setGate(null); scene.ghost(null); scene.known(null); scene.hide(""); scene.hands.sag = 0; scene.allUp(); },
    onKey: function (e, ch, code) {
      var t = stamp(e);
      if (state === "paused") {
        if (e.key === "Escape" || (e.key === "Enter" && !app.onButton(e))) { e.preventDefault(); return resume(); }
        if (ch === "s") { e.preventDefault(); return begin(at); } if (ch === "l") { e.preventDefault(); return leave(); }
        return;
      }
      if (state === "ask") { if (t < lock || app.onButton(e)) return; if (e.key === "Enter") { e.preventDefault(); begin(at); } else if (ch === "c") { e.preventDefault(); retried = false; begin(at + 1); } return; }
      if (e.key === "Escape") { e.preventDefault(); return pause(); }
      if (e.key === "ArrowUp" && act && act.again && step.blind) { e.preventDefault(); return act.again(); }
      if (e.key === "Backspace") {
        e.preventDefault(); if (state !== "go" || !run || run.late(t)) return;
        if (run.back(e.ctrlKey || e.altKey || e.metaKey)) { snd.key(); scene.hands.tap(wayTo(app.layout, " ") && { code: "Backspace", finger: app.layout.byCode.Backspace.finger }); paper.mark(run.i); lastKey = t; light(); }
        else if (!run.fix) tell("No need for Backspace. The line waits for the right key.");
        return;
      }
      if (ch === null || (app.onButton(e) && (ch === " " || ch === "\n"))) return;
      e.preventDefault(); e.stopPropagation();
      if (app.onButton(e)) app.focusKeys();
      if (e.repeat || t < lock || !act || !act.key || state === "over") return;
      act.key(ch, code, e, t);
    }
  });
  begin(0);
  if (!app.touched && window.matchMedia && window.matchMedia("(pointer: coarse)").matches && !window.matchMedia("(any-pointer: fine)").matches) { app.touched = true; app.toast("Plug in a keyboard if you can. If not, tap the keys on the picture."); }
};
