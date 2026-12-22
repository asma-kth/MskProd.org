/* Recall Lab: answer from memory, review what you missed, then prove you
   remember it.

   Round 1 (Recall) is closed book. Round 2 (Review) shows each model answer
   beside the student's own. Round 3 (Remember) asks the same questions again,
   shuffled, and extra practice rounds follow for anything still missed.

   Answers are marked by the site's own marker (MskMarker, in quiz.js), the
   same one that marks every written question on the site. Where it cannot be
   trusted, the student marks the answer against a checklist, and the result
   says so.

   Everything stays on this device. Free text answers are kept in memory for
   the session only and are never saved. Spaced repetition, XP, streaks and
   badges are saved in this browser's local storage (under mskprod:recall),
   and the lab works fully when storage is blocked or switched off.

   The marking, scheduling and choosing functions are plain functions at the
   top, exported as window.MskRecall so tools/check_recall.mjs can test them
   without a browser. */
(function () {
  "use strict";

  var M = window.MskMarker;
  var DAY = 86400000;
  // days until the next review after each successful delayed recall
  var INTERVALS = [1, 3, 7, 14, 30];
  var MODES = {
    quick: { n: 5, icon: "\u26a1", name: "Quick Recall", blurb: "5 questions" },
    standard: { n: 10, icon: "\ud83e\udde0", name: "Standard", blurb: "10 questions" },
    deep: { n: 20, icon: "\ud83d\ude80", name: "Deep", blurb: "20 questions" },
    mastery: { n: 30, icon: "\ud83c\udfaf", name: "Mastery", blurb: "Everything not yet mastered" },
    mixed: { n: 10, icon: "\ud83d\udd00", name: "Mixed", blurb: "10 questions from the topics you choose" },
    daily: { n: 10, icon: "\ud83d\udd25", name: "Daily Challenge", blurb: "Due and weak questions" },
    timed: { n: 10, icon: "\u23f1\ufe0f", name: "Timed", blurb: "10 questions against the clock" },
    exam: { n: 5, icon: "\ud83d\udcdd", name: "Exam Recall", blurb: "5 longer exam style questions" }
  };
  var DIFFS = { a: "Adaptive", f: "Foundation", c: "Core", s: "Stretch" };
  var KINDS = { def: "Definition", term: "Terminology", explain: "Explain", compare: "Compare",
    adv: "Advantages and disadvantages", calc: "Calculation", bin: "Conversion", trace: "Code tracing",
    output: "Predict the output", misc: "Misconception", scen: "Scenario", exam: "Exam style" };
  var VERDICT = {
    c: { icon: "\u2705", text: "Correct", cls: "ok" },
    p: { icon: "\ud83d\udfe0", text: "Partially correct", cls: "part" },
    i: { icon: "\u274c", text: "Not yet", cls: "no" }
  };
  var BADGES = [
    ["first", "First Recall", "Finish Round 1 of your first session."],
    ["builder", "Memory Builder", "Remember 25 questions after a gap of at least a day."],
    ["perfect", "Perfect Recall", "Score full marks in Round 1 of a session of 10 or more questions."],
    ["comeback", "Comeback Champion", "Improve by 40 points or more from Round 1 to Round 3."],
    ["streak7", "Seven Day Streak", "Use Recall Lab on seven days in a row."],
    ["binary", "Binary Master", "Remember 15 number conversions after a gap."],
    ["python", "Python Pro", "Remember 25 Python course questions after a gap."],
    ["algo", "Algorithm Expert", "Remember 20 algorithm questions after a gap."],
    ["topic", "Topic Master", "Remember every question in one topic after a gap."],
    ["champion", "Computing Champion", "Remember 200 questions after a gap, across three or more courses."]
  ];
  var ROUND_NAMES = { 1: "Recall", 2: "Review", 3: "Remember" };
  var ROUND_ICONS = { 1: "\ud83d\udd34", 2: "\ud83d\udfe0", 3: "\ud83d\udfe2" };

  /* ------------------------------------------------------------ helpers */
  function dayOf(now) {
    var d = now === undefined ? new Date() : new Date(now);
    return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / DAY);
  }
  function shuffle(list, rnd) {
    rnd = rnd || Math.random;
    var a = list.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(rnd() * (i + 1)), t = a[i];
      a[i] = a[j]; a[j] = t;
    }
    return a;
  }
  /* A second order of the same questions that differs from the first where
     it can, so Round 3 never simply repeats Round 1. */
  function reshuffle(order, rnd) {
    if (order.length < 3) return order.slice().reverse();
    for (var tries = 0; tries < 8; tries++) {
      var next = shuffle(order, rnd), same = 0;
      for (var i = 0; i < order.length; i++) if (next[i] === order[i]) same++;
      if (same < order.length / 2) return next;
    }
    return order.slice(1).concat(order.slice(0, 1));
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function pct(a, b) { return b ? Math.round(100 * a / b) : 0; }

  /* ------------------------------------------------------------ marking */
  var ARITH = { "+": 1, "-": 1, "*": 1, "/": 1, "^": 1, "**": 1, "//": 1, "%": 1 };
  var HEDGE = { or: 1, and: 1, maybe: 1, either: 1, perhaps: 1, possibly: 1, "/": 1 };
  /* "between 0 and 255" gives a range, not two guesses. */
  var RANGE = { between: 1, from: 1 };
  function hexish(c) { return /^[0-9a-f]+$/.test(c) && (/[0-9]/.test(c) || (c.length === 2 && c !== "be" && c !== "ad")); }
  /* A question with one mark point that accepts a single number (or binary
     or hex value), alone or as the value in a pair ("byte ~ 8"). */
  function numericInfo(q) {
    if (q._num !== undefined) return q._num;
    q._num = null;
    if (!q.p || q.p.length !== 1) return null;
    /* A hex value with no digit ("ff") counts only when every phrasing is
       one value, so a word such as "cd" in "cd / compact disc" does not. */
    var vals = [], pure = true, acc = {}, n = 0, hex = false, bin = true;
    q.p[0].forEach(function (ph) {
      var m = /^pair:[^~]*~(.*)$/.exec(ph);
      if (m) { vals = vals.concat(m[1].split(" / ")); return; }
      var t = /^(all|seq):/.test(ph) ? [] : M.tokens(ph);
      if (t.length !== 1 || (!t[0].num && !hexish(t[0].c))) pure = false;
      else vals.push(ph);
    });
    vals.forEach(function (v) {
      var t = M.tokens(v), c = t.length === 1 ? t[0].c : "";
      if (!c || !(t[0].num || (hexish(c) && (pure || /[0-9]/.test(c))))) return;
      if (!t[0].num) hex = true;
      if (!/^[01]+$/.test(c) || c.length < 4) bin = false;
      acc[c] = 1;
      n++;
    });
    if (n) q._num = { acc: acc, hex: hex, bin: bin };
    return q._num;
  }
  /* "0000 1101" is one 8 bit pattern, not two numbers. */
  function joinBinary(text) {
    return String(text).replace(/\b([01]{4})\s+(?=[01]{4}\b)/g, "$1").replace(/\b([01]{4})\s+(?=[01]{4}\b)/g, "$1");
  }
  /* An answer that offers more than one value ("11 or 12", "11, 12, 13")
     hedges, and earns nothing. Numbers copied from the question and numbers
     in working ("8 + 2 + 1 = 11") are not offered values. */
  function hedged(q, text) {
    var info = numericInfo(q);
    if (!info) return false;
    var A = M.tokens(text), Q = M.tokens(q.qt || ""), fromQ = {}, cands = [];
    function like(t) { return t.num || (info.hex && hexish(t.c)); }
    Q.forEach(function (t) { if (like(t)) fromQ[t.c] = 1; });
    A.forEach(function (t, i) {
      if (!like(t) || fromQ[t.c]) return;
      var prev = A[i - 1], next = A[i + 1];
      if ((prev && ARITH[prev.c] && prev.seg === t.seg) || (next && ARITH[next.c] && next.seg === t.seg)) return;
      cands.push(i);
    });
    /* Two values offered side by side: in one sentence, not split by a colon
       ("16: 0 to 9"), with only "or", "and" and the like between them, or a
       comma ("11, 12"). */
    for (var k = 1; k < cands.length; k++) {
      var a = cands[k - 1], b = cands[k], between = true, word = false;
      if (A[a].sen !== A[b].sen || A[a].co !== A[b].co) continue;
      if (a > 0 && RANGE[A[a - 1].c]) continue;
      for (var j = a + 1; j < b; j++) { if (!HEDGE[A[j].c]) { between = false; break; } word = true; }
      if (between && (word || A[a].seg !== A[b].seg) && !(info.acc[A[a].c] && info.acc[A[b].c])) return true;
    }
    return false;
  }
  /* Several of the topic's key terms that neither the question nor the model
     answer uses: a list of keywords rather than an answer, so the student
     checks it against the model answer instead. */
  function stuffed(q, text, terms) {
    if (!q.dx || !terms) return false;
    var pts = q.dx.map(function (i) { return terms[i]; }).filter(Boolean);
    var found = M.hits(text, pts, { prompt: q.qt }).filter(Boolean).length;
    return found >= 3;
  }
  /* An answer with no letters or digits, such as == or %, or the new line
     code \n: the marker reads words, so a symbol is compared with the
     phrasings exactly. */
  function symbolOnly(text) {
    var s = String(text).replace(/[\s`'"\u2018\u2019\u201c\u201d]/g, "").replace(/\\n/g, "\u2424");
    if (s.length > 1) s = s.replace(/\.$/, "");
    return s && !/[\p{L}\p{N}]/u.test(s) ? s : "";
  }
  /* "no it is too high" opens with a reply, not a denial of what follows, so
     it is read as "no, it is too high". */
  function replyWord(text) {
    return text.replace(/^(\s*(?:no|nope|yes|yeah|yep))\s+(?=(?:it|its|it['\u2019]s|they|they['\u2019]re|he|she|you|we|because|since|as|the|a|an|this|that|there|each|both)\b)/i, "$1, ");
  }
  /* Marks one answer. Returns v: "c" correct, "p" partially correct, "i" not
     yet, "self" (the student marks it) or "check" (the student checks it);
     h: which mark points it earned; why: a short reason for a wrong answer. */
  function mark(q, text, terms) {
    text = replyWord(String(text == null ? "" : text));
    if (q.self) return { v: "self", h: [] };
    var info = numericInfo(q);
    if (info && info.bin) text = joinBinary(text);
    if (!text.trim()) return { v: "i", h: q.p.map(function () { return false; }), why: "blank" };
    var sym = symbolOnly(text);
    var h = sym ? q.p.map(function (alts) {
      return alts.some(function (x) { return symbolOnly(x) === sym; });
    }) : M.hits(text, q.p, { prompt: q.qt });
    var k = h.filter(Boolean).length, need = q.nd || q.p.length;
    if (!k) return { v: "i", h: h, why: "missing" };
    /* A wrong statement counts even when it borrows the question's words. */
    if (q.w && M.hits(text, [q.w], { subjects: M.subjects(q.p) })[0]) {
      return { v: "i", h: h, why: "wrong" };
    }
    if (hedged(q, text)) return { v: "i", h: h, why: "hedged" };
    var v = k >= need ? "c" : "p";
    if (stuffed(q, text, terms)) return { v: "check", h: h, auto: v };
    return { v: v, h: h };
  }

  /* ------------------------------------------------------ spaced repetition
     A record is [box, due day, last day, lapses, flags]. Box 0 is new or
     relearning; each successful recall made when the question is due moves
     it up a box and waits 1, 3, 7, 14 then 30 days. */
  function fresh(day, flags) { return [0, day, 0, 0, flags || 0]; }
  /* A first attempt, before any model answer was seen this session. */
  function recallOutcome(rec, v, day) {
    rec = (rec || fresh(day)).slice();
    if (v === "c") {
      if (rec[0] === 0 || rec[1] <= day) {
        rec[0] = Math.min(5, rec[0] + 1);
        rec[1] = day + INTERVALS[rec[0] - 1];
      }
      rec[2] = day;
    } else if (v === "p") {
      rec[0] = Math.max(0, rec[0] - 1);
      rec[1] = day + 1;
    } else {
      rec[0] = Math.floor(rec[0] / 2);
      rec[1] = day;
      rec[3] += 1;
    }
    return rec;
  }
  /* An attempt after reading the model answer: it can bring a question back
     tomorrow, but never moves it up a box. */
  function reviewOutcome(rec, v, day) {
    rec = (rec || fresh(day)).slice();
    if (v === "c" || v === "p") { if (rec[1] <= day) rec[1] = day + 1; }
    else rec[1] = day;
    return rec;
  }
  function level(rec) {
    if (!rec) return { n: 0, text: "New" };
    return [{ n: 1, text: "Learning" }, { n: 1, text: "Learning" }, { n: 2, text: "Familiar" },
      { n: 3, text: "Strong" }, { n: 3, text: "Strong" }, { n: 4, text: "Mastered" }][rec[0]];
  }

  /* ------------------------------------------------------------ choosing */
  function weights(diff, perf) {
    if (diff && diff !== "a") {
      var w = { f: 0.02, c: 0.02, s: 0.02 };
      w[diff] = 1;
      if (diff === "f") w.c = 0.1;
      if (diff === "s") w.c = 0.1;
      if (diff === "c") { w.f = 0.1; w.s = 0.1; }
      return w;
    }
    if (perf == null) return { f: 3, c: 2, s: 1 };
    if (perf < 0.5) return { f: 4, c: 2, s: 0.5 };
    if (perf < 0.8) return { f: 2, c: 3, s: 2 };
    return { f: 1, c: 2, s: 4 };
  }
  /* Picks n questions: those due first, then new ones, then the rest, each
     group in a random order weighted towards the chosen difficulty.
     qs: questions; recOf(q): its record or undefined. */
  function choose(qs, recOf, opts) {
    var day = opts.day, rnd = opts.rnd || Math.random, w = weights(opts.diff, opts.perf);
    function key(q) { return Math.log(1 - rnd() * 0.999999) / -(w[q.d] || 0.02); }
    var due = [], neu = [], rest = [];
    qs.forEach(function (q) {
      if (opts.filter && !opts.filter(q)) return;
      var r = recOf(q);
      if (!r) neu.push({ q: q, k: key(q) });
      else if (r[1] <= day) due.push({ q: q, k: r[0] * 1000 + (r[1] - day) + key(q) / 100 });
      else rest.push({ q: q, k: r[0] * 1000 + key(q) * 10 });
    });
    function sorted(l) { return l.sort(function (a, b) { return a.k - b.k; }).map(function (x) { return x.q; }); }
    var picked = sorted(due).concat(sorted(neu), sorted(rest));
    if (opts.diff && opts.diff !== "a") {
      // keep the chosen difficulty first, wherever a question sits in the queue
      var same = picked.filter(function (q) { return q.d === opts.diff; });
      picked = same.concat(picked.filter(function (q) { return q.d !== opts.diff; }));
    }
    if (opts.notMastered) picked = picked.filter(function (q) { var r = recOf(q); return !r || r[0] < 5; });
    return shuffle(picked.slice(0, opts.n), rnd);
  }

  /* ------------------------------------------------------------ scoring */
  function tally(results) {
    var t = { c: 0, p: 0, i: 0, self: 0, n: results.length };
    results.forEach(function (r) {
      if (!r || !r.v || r.v === "self" || r.v === "check") return;
      t[r.v] += 1;
      if (r.s) t.self += 1;
    });
    t.pct = pct(t.c, t.n);
    return t;
  }
  function xpFor(round, v, wasDue) {
    if (round === 2) return 0;
    if (round === 1) return v === "c" ? 10 + (wasDue ? 5 : 0) : v === "p" ? 5 : 0;
    if (round === 3) return v === "c" ? 10 : v === "p" ? 5 : 0;
    return v === "c" ? 5 : 0;
  }

  window.MskRecall = {
    mark: mark, hedged: hedged, stuffed: stuffed, numericInfo: numericInfo, joinBinary: joinBinary,
    recallOutcome: recallOutcome, reviewOutcome: reviewOutcome, choose: choose, shuffle: shuffle,
    reshuffle: reshuffle, tally: tally, xpFor: xpFor, dayOf: dayOf, level: level, INTERVALS: INTERVALS
  };

  /* ================================================================ page */
  var root = typeof document !== "undefined" && document.getElementById && document.getElementById("recall-app");
  if (!root) return;
  var INDEX = JSON.parse(document.getElementById("recall-index").textContent);
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var live = document.getElementById("recall-live");
  var KEY = "mskprod:recall";

  /* ------------------------------------------------------------ storage */
  var canStore = (function () {
    try { localStorage.setItem(KEY + "-test", "1"); localStorage.removeItem(KEY + "-test"); return true; }
    catch (e) { return false; }
  })();
  var sessionOnly = false;
  function blank() { return { v: 1, xp: 0, st: [0, 0, 0], bd: {}, pb: {}, sr: {}, pf: { snd: 0 }, hist: [], ses: 0 }; }
  var DATA = (function () {
    if (!canStore) return blank();
    try {
      var d = JSON.parse(localStorage.getItem(KEY) || "null");
      if (!d || d.v !== 1) return blank();
      var b = blank();
      Object.keys(b).forEach(function (k) { if (d[k] === undefined) d[k] = b[k]; });
      return d;
    } catch (e) { return blank(); }
  })();
  function save() {
    if (!canStore || sessionOnly) return;
    try { localStorage.setItem(KEY, JSON.stringify(DATA)); } catch (e) { /* full or blocked */ }
  }
  function recOf(tid, n) { return DATA.sr[tid] && DATA.sr[tid][n]; }
  function setRec(tid, n, rec) { (DATA.sr[tid] = DATA.sr[tid] || {})[n] = rec; }

  /* ------------------------------------------------------------ index */
  var COURSES = INDEX.courses, TOPICS = {};
  COURSES.forEach(function (c) { c.topics.forEach(function (t) { t.course = c; TOPICS[t.id] = t; }); });
  var cache = {};
  function loadTopic(tid) {
    if (cache[tid]) return cache[tid];
    var t = TOPICS[tid];
    cache[tid] = fetch("/assets/data/recall/" + tid + ".json?v=" + t.v, { credentials: "same-origin" })
      .then(function (r) { if (!r.ok) throw new Error("load"); return r.json(); })
      .catch(function (e) { delete cache[tid]; throw e; });
    return cache[tid];
  }

  /* ------------------------------------------------------------ sounds */
  var actx = null;
  function tone(notes) {
    if (!DATA.pf.snd) return;
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      var t0 = actx.currentTime;
      notes.forEach(function (f, i) {
        var o = actx.createOscillator(), g = actx.createGain();
        o.type = "sine"; o.frequency.value = f;
        g.gain.setValueAtTime(0.0001, t0 + i * 0.12);
        g.gain.exponentialRampToValueAtTime(0.18, t0 + i * 0.12 + 0.02);
        g.gain.exponentialRampToValueAtTime(0.0001, t0 + i * 0.12 + 0.25);
        o.connect(g); g.connect(actx.destination);
        o.start(t0 + i * 0.12); o.stop(t0 + i * 0.12 + 0.3);
      });
    } catch (e) { /* no audio */ }
  }

  /* ------------------------------------------------------------ helpers */
  function say(msg) { if (live) { live.textContent = ""; setTimeout(function () { live.textContent = msg; }, 60); } }
  function pixel(msg) {
    var tpl = document.getElementById("rl-pixel-art");
    return '<div class="rl-pixel">' + (tpl ? tpl.innerHTML : "") + '<p>' + esc(msg) + '</p></div>';
  }
  function focusHead() {
    var h = root.querySelector("[data-focus]");
    if (h) { h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); }
    var top = root.getBoundingClientRect().top + window.pageYOffset - 90;
    if (Math.abs(window.pageYOffset - top) > 40) window.scrollTo({ top: Math.max(0, top), behavior: reduced ? "auto" : "smooth" });
  }
  function ring(value, label, sub) {
    var r = 52, c = 2 * Math.PI * r, off = c * (1 - Math.max(0, Math.min(100, value)) / 100);
    return '<div class="rl-ring" role="img" aria-label="' + esc(label + ", " + sub) + '">' +
      '<svg viewBox="0 0 120 120" aria-hidden="true" focusable="false"><circle class="rl-ring-bg" cx="60" cy="60" r="' + r + '"/>' +
      '<circle class="rl-ring-fg" cx="60" cy="60" r="' + r + '" stroke-dasharray="' + c.toFixed(1) + '" stroke-dashoffset="' +
      (reduced ? off.toFixed(1) : c.toFixed(1)) + '" data-off="' + off.toFixed(1) + '"/></svg>' +
      '<div class="rl-ring-text" aria-hidden="true"><b>' + esc(label) + '</b><span>' + esc(sub) + '</span></div></div>';
  }
  function animateRings() {
    if (reduced) return;
    requestAnimationFrame(function () {
      requestAnimationFrame(function () {
        root.querySelectorAll(".rl-ring-fg[data-off]").forEach(function (el) { el.setAttribute("stroke-dashoffset", el.getAttribute("data-off")); });
        root.querySelectorAll(".rl-bar i[data-w]").forEach(function (el) { el.style.width = el.getAttribute("data-w"); });
      });
    });
  }
  function bar(value, label) {
    var w = Math.max(0, Math.min(100, value)) + "%";
    return '<span class="rl-bar" role="img" aria-label="' + esc(label) + '"><i style="width:' + (reduced ? w : "0") + '" data-w="' + w + '"></i></span>';
  }
  function dateText(day) {
    var t = dayOf();
    if (day <= t) return "Today";
    if (day === t + 1) return "Tomorrow";
    var d = new Date(day * DAY);
    return d.toLocaleDateString("en-GB", { weekday: "long", day: "numeric", month: "long", timeZone: "UTC" });
  }
  function minutes(ms) {
    var s = Math.max(1, Math.round(ms / 1000)), m = Math.floor(s / 60);
    return m ? m + " min " + (s % 60) + " s" : s + " s";
  }
  function plain(html) {
    var d = document.createElement("div");
    d.innerHTML = html;
    d.querySelectorAll("p, li, pre, br, div").forEach(function (el) { el.insertAdjacentText("afterend", " "); });
    return d.textContent.replace(/\s+/g, " ").trim();
  }
  function dueCount(tid) {
    var t = dayOf(), n = 0;
    Object.keys(DATA.sr).forEach(function (id) {
      if (tid && id !== tid) return;
      if (!TOPICS[id]) return;
      var recs = DATA.sr[id];
      Object.keys(recs).forEach(function (k) { if (recs[k][1] <= t) n++; });
    });
    return n;
  }
  function topicProgress(tid) {
    var t = TOPICS[tid], recs = DATA.sr[tid] || {}, sum = 0, seen = 0;
    Object.keys(recs).forEach(function (k) { sum += recs[k][0]; seen++; });
    return { pct: t ? pct(sum, t.n * 5) : 0, seen: seen };
  }
  function lastPerf(scope) {
    for (var i = DATA.hist.length - 1; i >= 0; i--) {
      var h = DATA.hist[i];
      if (h[1] === scope && h[2]) return h[3] / h[2];
    }
    return null;
  }

  /* ------------------------------------------------------------ setup */
  var params = new URLSearchParams(location.search);
  // off: topics the student has left out of Mixed mode
  var choice = { course: COURSES[0].slug, topic: "", sub: "", mode: "standard", diff: "a", off: {} };
  (function () {
    var tid = params.get("topic");
    if (tid && TOPICS[tid]) { choice.course = TOPICS[tid].course.slug; choice.topic = tid; }
    var c = params.get("course");
    if (!tid && c && COURSES.some(function (x) { return x.slug === c; })) choice.course = c;
    var m = params.get("mode");
    if (m && MODES[m]) choice.mode = m;
    if (!choice.topic) {
      var course = COURSES.filter(function (x) { return x.slug === choice.course; })[0];
      choice.topic = course.topics[0].id;
    }
  })();
  function courseOf(slug) { return COURSES.filter(function (c) { return c.slug === slug; })[0]; }

  function renderSetup(note) {
    S = null;
    stopTimer();
    var course = courseOf(choice.course), due = dueCount(), streak = DATA.st[0] && DATA.st[1] >= dayOf() - 1 ? DATA.st[0] : 0;
    var mastered = 0, remembered = 0;
    Object.keys(DATA.sr).forEach(function (id) {
      var recs = DATA.sr[id];
      Object.keys(recs).forEach(function (k) { if (recs[k][0] >= 5) mastered++; if (recs[k][0] >= 2) remembered++; });
    });
    var nBadges = Object.keys(DATA.bd).length;
    var html = '<div class="rl-screen rl-setup">';
    if (note) html += '<p class="rl-note" role="status">' + esc(note) + '</p>';
    if (!canStore) html += '<p class="rl-note">This browser cannot save, so your progress will be forgotten when you leave.</p>';
    if (due) {
      html += '<div class="rl-due"><div><b>' + (due === 1 ? "1 question is" : due + " questions are") + ' ready for review.</b>' +
        '<span>Reviewing at the right moment is what makes knowledge stick.</span></div>' +
        '<button type="button" class="rl-btn rl-go" data-act="daily">\ud83d\udd25 Start the Daily Challenge</button></div>';
    }
    html += '<h2 class="rl-h2" data-focus>Choose what to recall</h2>';
    html += '<div class="rl-stats" aria-label="Your Recall Lab so far">' +
      stat("\u2728", DATA.xp, "XP") + stat("\ud83d\udd25", streak, streak === 1 ? "day streak" : "day streak") +
      stat("\ud83e\udde0", remembered, "remembered after a gap") + stat("\ud83c\udfc5", nBadges + " of " + BADGES.length, "badges") + '</div>';
    html += '<div class="rl-pickers">' +
      field("rl-course", "Course", COURSES.map(function (c) { return [c.slug, c.t]; }), choice.course) +
      field("rl-topic", "Topic", course.topics.map(function (t) { return [t.id, t.t + " (" + t.n + ")"]; }), choice.topic) +
      field("rl-sub", "Subtopic", [["", "All subtopics"]].concat((TOPICS[choice.topic].subs || []).map(function (s, i) { return [String(i), s[0] + " (" + s[1] + ")"]; })), choice.sub) +
      '</div>';
    html += '<fieldset class="rl-modes"><legend>Revision mode</legend><div class="rl-mode-grid">';
    Object.keys(MODES).forEach(function (k) {
      var m = MODES[k], id = "rl-mode-" + k;
      html += '<label class="rl-mode" for="' + id + '"><input type="radio" name="rl-mode" id="' + id + '" value="' + k + '"' + (choice.mode === k ? " checked" : "") + '>' +
        '<span class="rl-mode-icon" aria-hidden="true">' + m.icon + '</span><b>' + esc(m.name) + '</b><span>' + esc(m.blurb) + '</span></label>';
    });
    html += '</div></fieldset>' + mixList(course);
    html += '<fieldset class="rl-diffs"><legend>Difficulty</legend><div class="rl-seg">';
    Object.keys(DIFFS).forEach(function (k) {
      var id = "rl-diff-" + k;
      html += '<label for="' + id + '"><input type="radio" name="rl-diff" id="' + id + '" value="' + k + '"' + (choice.diff === k ? " checked" : "") + '><span>' + DIFFS[k] + '</span></label>';
    });
    html += '</div><p class="rl-hint">Adaptive starts with Foundation and Core and adds Stretch questions as you get them right.</p></fieldset>';
    html += '<div class="rl-start"><button type="button" class="rl-btn rl-go rl-big" data-act="start">Start Round 1 ' + ROUND_ICONS[1] + '</button></div>';
    html += topicList(course);
    html += '<details class="rl-more"><summary>Badges and settings</summary>' + badgeList() +
      '<div class="rl-settings"><h3 class="rl-h3">Settings</h3>' +
      '<label class="rl-check"><input type="checkbox" data-set="snd"' + (DATA.pf.snd ? " checked" : "") + '> Sounds</label>' +
      '<label class="rl-check"><input type="checkbox" data-set="session"' + (sessionOnly ? " checked" : "") + (canStore ? "" : " disabled") + '> Session only: save nothing on this device</label>' +
      '<p class="rl-hint">Your answers are never saved; only review dates, XP, streak and badges stay on this device.</p>' +
      '<button type="button" class="rl-btn rl-quiet" data-act="reset">Reset my Recall Lab progress</button></div></details>';
    html += '</div>';
    root.innerHTML = html;
    syncModes();
    animateRings();
  }
  function stat(icon, n, label) {
    return '<div class="rl-stat"><span aria-hidden="true">' + icon + '</span><b>' + esc(n) + '</b><small>' + esc(label) + '</small></div>';
  }
  function field(id, label, opts, value) {
    return '<div class="rl-field"><label for="' + id + '">' + esc(label) + '</label><select id="' + id + '">' +
      opts.map(function (o) { return '<option value="' + esc(o[0]) + '"' + (String(o[0]) === String(value) ? " selected" : "") + '>' + esc(o[1]) + '</option>'; }).join("") +
      '</select></div>';
  }
  function topicList(course) {
    var rows = course.topics.map(function (t) {
      var p = topicProgress(t.id), due = dueCount(t.id);
      return '<li><a href="?topic=' + esc(t.id) + '" data-topic="' + esc(t.id) + '"><span>' + esc(t.t) + '</span>' +
        (due ? '<em>' + due + ' due</em>' : "") + bar(p.pct, t.t + ": " + p.pct + " percent remembered") + '</a></li>';
    }).join("");
    return '<details class="rl-topics"><summary>Your progress in ' + esc(course.t) + '</summary><ul>' + rows + '</ul></details>';
  }
  /* Mixed mode asks about the topics ticked here: all of them at first. */
  function mixList(course) {
    return '<details class="rl-mix" id="rl-mix" hidden><summary>Choose the topics to mix (<span id="rl-mix-n"></span>)</summary>' +
      '<div class="rl-row"><button type="button" class="rl-btn rl-quiet" data-mix="1">Tick all</button>' +
      '<button type="button" class="rl-btn rl-quiet" data-mix="0">Clear all</button></div>' +
      '<ul class="rl-mix-list">' + course.topics.map(function (t) {
        return '<li><label class="rl-check"><input type="checkbox" data-mixtopic="' + esc(t.id) + '"' + (choice.off[t.id] ? "" : " checked") + '> ' + esc(t.t) + '</label></li>';
      }).join("") + '</ul></details>';
  }
  function mixTopics() { return courseOf(choice.course).topics.filter(function (t) { return !choice.off[t.id]; }); }
  function badgeList() {
    return '<h3 class="rl-h3">Badges</h3><ul class="rl-badges">' + BADGES.map(function (b) {
      var got = DATA.bd[b[0]];
      return '<li class="' + (got ? "got" : "") + '"><span class="rl-badge-art" aria-hidden="true">' + (got ? "\ud83c\udfc5" : "\ud83d\udd12") + '</span><b>' + esc(b[1]) + '</b><small>' +
        esc(got ? "Earned " + dateText(got).replace("Today", "today") : b[2]) + '</small></li>';
    }).join("") + '</ul>';
  }
  function syncModes() {
    var cross = choice.mode === "mixed" || choice.mode === "daily";
    ["rl-topic", "rl-sub"].forEach(function (id) {
      var el = document.getElementById(id);
      if (el) { el.disabled = cross; el.closest(".rl-field").classList.toggle("is-off", cross); }
    });
    var mix = document.getElementById("rl-mix");
    if (mix) {
      mix.hidden = choice.mode !== "mixed";
      document.getElementById("rl-mix-n").textContent = mixTopics().length + " of " + courseOf(choice.course).topics.length;
    }
    var c = document.getElementById("rl-course");
    if (c) { c.disabled = choice.mode === "daily"; c.closest(".rl-field").classList.toggle("is-off", choice.mode === "daily"); }
  }

  /* ------------------------------------------------------------ session */
  var S = null;
  function scopeKey() {
    if (choice.mode === "daily") return "daily";
    if (choice.mode === "mixed") return "mixed:" + choice.course;
    return choice.topic + (choice.sub !== "" ? "|" + choice.sub : "");
  }
  function startSession(items, label) {
    if (!items.length) { renderSetup("No questions here yet, so try another mode or topic."); return; }
    S = { items: items, label: label, mode: choice.mode, scope: scopeKey(), round: 1, order: items.map(function (_, i) { return i; }),
      pos: 0, ans: { 1: [], 3: [] }, res: { 1: [], 3: [] }, extra: [], start: Date.now(), xp: 0, wasDue: [], best: null, badges: [] };
    var day = dayOf();
    S.wasDue = items.map(function (it) { var r = recOf(it.tid, it.q.n); return !!(r && r[0] > 0 && r[1] <= day); });
    if (choice.mode === "timed") S.timed = items.length * 45;
    renderRound();
  }
  function begin() {
    var day = dayOf(), mode = choice.mode, m = MODES[mode];
    root.innerHTML = '<div class="rl-screen"><p class="rl-loading" data-focus>Getting your questions ready.</p></div>';
    focusHead();
    if (mode === "daily") return beginDaily();
    if (mode === "mixed") return beginMixed();
    loadTopic(choice.topic).then(function (data) {
      var subN = choice.sub === "" ? null : Number(choice.sub);
      var filter = function (q) {
        if (subN !== null && q.s !== subN) return false;
        if (mode === "exam") return !!(q.mk || q.k === "exam" || q.k === "scen" || q.self);
        return true;
      };
      var opts = { n: m.n, day: day, diff: choice.diff, perf: lastPerf(scopeKey()), filter: filter, notMastered: mode === "mastery" };
      var picked = choose(data.qs, function (q) { return recOf(data.id, q.n); }, opts);
      if (mode === "exam" && picked.length < m.n) {
        var more = choose(data.qs, function (q) { return recOf(data.id, q.n); }, { n: m.n - picked.length, day: day, diff: choice.diff,
          filter: function (q) { return (subN === null || q.s === subN) && !filter(q) && /explain|compare|adv/.test(q.k); } });
        picked = picked.concat(more);
      }
      var label = data.t + (subN !== null ? ": " + data.subs[subN] : "");
      startSession(picked.map(function (q) { return { tid: data.id, q: q, terms: data.terms, topic: data.t }; }), label);
    }).catch(loadFailed);
  }
  function beginMixed() {
    var course = courseOf(choice.course), day = dayOf();
    if (!mixTopics().length) { renderSetup("Tick at least one topic to mix."); return; }
    var topics = shuffle(mixTopics()).sort(function (a, b) { return dueCount(b.id) - dueCount(a.id); }).slice(0, MODES.mixed.n);
    Promise.all(topics.map(function (t) { return loadTopic(t.id); })).then(function (all) {
      var items = [];
      all.forEach(function (data, k) {
        // ten questions shared out as evenly as they can be
        var n = Math.floor(MODES.mixed.n / all.length) + (k < MODES.mixed.n % all.length ? 1 : 0);
        var one = choose(data.qs, function (q) { return recOf(data.id, q.n); }, { n: n, day: day, diff: choice.diff, perf: lastPerf(scopeKey()) });
        one.forEach(function (q) { items.push({ tid: data.id, q: q, terms: data.terms, topic: data.t }); });
      });
      startSession(shuffle(items).slice(0, MODES.mixed.n), course.t + ": mixed topics");
    }).catch(loadFailed);
  }
  function beginDaily() {
    var day = dayOf(), list = [];
    Object.keys(DATA.sr).forEach(function (tid) {
      if (!TOPICS[tid]) return;
      Object.keys(DATA.sr[tid]).forEach(function (n) {
        var r = DATA.sr[tid][n];
        if (r[1] <= day) list.push({ tid: tid, n: Number(n), k: r[0] * 1000 + (r[1] - day) });
        else if (r[0] <= 1) list.push({ tid: tid, n: Number(n), k: 5000 + r[1] - day });
      });
    });
    list.sort(function (a, b) { return a.k - b.k; });
    list = list.slice(0, MODES.daily.n);
    if (!list.length) { renderSetup("Nothing is due today, so start a Quick Recall on a new topic."); return; }
    var tids = list.map(function (x) { return x.tid; }).filter(function (v, i, a) { return a.indexOf(v) === i; });
    Promise.all(tids.map(loadTopic)).then(function (all) {
      var by = {};
      all.forEach(function (d) { by[d.id] = d; });
      var items = [];
      list.forEach(function (x) {
        var d = by[x.tid], q = d && d.qs.filter(function (y) { return y.n === x.n; })[0];
        if (q) items.push({ tid: d.id, q: q, terms: d.terms, topic: d.t });
      });
      startSession(shuffle(items), "Daily Challenge");
    }).catch(loadFailed);
  }
  function loadFailed() {
    root.innerHTML = '<div class="rl-screen"><h2 class="rl-h2" data-focus>That topic did not load</h2>' +
      '<p>Check your connection, then try again.</p><div class="rl-row"><button type="button" class="rl-btn rl-go" data-act="start">Try again</button>' +
      '<button type="button" class="rl-btn rl-quiet" data-act="home">Back to Recall Lab</button></div></div>';
    focusHead();
  }

  /* ------------------------------------------------------------ timer */
  var timer = null;
  function stopTimer() { if (timer) { clearInterval(timer); timer = null; } }
  function startTimer() {
    stopTimer();
    if (!S || !S.timed || (S.round !== 1 && S.round !== 3)) return;
    if (S.left === undefined || S.leftRound !== S.round) { S.left = S.timed; S.leftRound = S.round; }
    timer = setInterval(function () {
      S.left -= 1;
      var el = root.querySelector("[data-clock]");
      if (el) el.textContent = clock(S.left);
      if (S.left === 60) say("One minute left.");
      if (S.left === 10) say("Ten seconds left.");
      if (S.left <= 0) { stopTimer(); keep(); say("Time is up."); finishRound(); }
    }, 1000);
  }
  function clock(s) { s = Math.max(0, s); return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); }

  /* ------------------------------------------------------------ rounds */
  function roundBadge(r) {
    if (r > 3) return '<span class="rl-round rl-r3"><span aria-hidden="true">' + ROUND_ICONS[3] + '</span> Extra practice ' + (r - 3) + '</span>';
    return '<span class="rl-round rl-r' + r + '"><span aria-hidden="true">' + ROUND_ICONS[r] + '</span> Round ' + r + ' of 3: ' + ROUND_NAMES[r] + '</span>';
  }
  function current() { return S.order[S.pos]; }
  function answers() { return S.round === 1 ? S.ans[1] : S.round === 3 ? S.ans[3] : S.extra[S.round - 4].ans; }
  function keep() {
    var ta = root.querySelector("#rl-answer");
    if (ta && S) answers()[current()] = ta.value;
  }
  function renderRound() {
    var i = current(), it = S.items[i], q = it.q, total = S.order.length, a = answers();
    var head = '<div class="rl-top">' + roundBadge(S.round) + '<span class="rl-count">Question ' + (S.pos + 1) + ' of ' + total + '</span>' +
      (S.timed && (S.round === 1 || S.round === 3) ? '<span class="rl-clock" aria-label="Time left">\u23f1\ufe0f <span data-clock>' + clock(S.left === undefined || S.leftRound !== S.round ? S.timed : S.left) + '</span></span>' : "") + '</div>';
    var dots = '<ol class="rl-dots" aria-label="Questions in this round">' + S.order.map(function (qi, k) {
      var done = a[qi] !== undefined && String(a[qi]).trim() !== "";
      return '<li><button type="button" data-go="' + k + '" class="' + (k === S.pos ? "is-now " : "") + (done ? "is-done" : "") + '" aria-label="Question ' + (k + 1) + (done ? ", answered" : ", not answered") + '"' + (k === S.pos ? ' aria-current="step"' : "") + '></button></li>';
    }).join("") + '</ol>';
    var meta = '<p class="rl-meta">' + esc(KINDS[q.k] || "") + ' \u00b7 ' + esc({ f: "Foundation", c: "Core", s: "Stretch" }[q.d]) +
      (q.mk ? ' \u00b7 ' + q.mk + ' marks' : "") + (S.items.some(function (x) { return x.tid !== it.tid; }) ? ' \u00b7 ' + esc(it.topic) : "") + '</p>';
    var last = S.pos === total - 1;
    root.innerHTML = '<div class="rl-screen rl-round-screen rl-in">' + head + bar(pct(S.pos, total), "Progress: question " + (S.pos + 1) + " of " + total) + dots +
      '<article class="rl-card rl-qcard" aria-labelledby="rl-qh">' + meta +
      '<h2 class="rl-q" id="rl-qh" data-focus>' + q.q + '</h2>' +
      '<label class="rl-label" for="rl-answer">Your answer</label>' +
      '<textarea id="rl-answer" class="rl-answer" rows="' + (q.mk || q.self ? 6 : 3) + '" autocomplete="off" autocapitalize="sentences" spellcheck="true">' + esc(a[i] || "") + '</textarea>' +
      '<p class="rl-hint">Closed book: press Ctrl and Enter to move on.</p>' +
      '<div class="rl-row"><button type="button" class="rl-btn rl-quiet" data-act="idk">I don\'t know yet</button>' +
      '<span class="rl-grow"></span>' +
      (S.pos > 0 ? '<button type="button" class="rl-btn rl-quiet" data-act="back">Back</button>' : "") +
      '<button type="button" class="rl-btn rl-go" data-act="next">' + (last ? "Finish round" : "Next") + '</button></div>' +
      '</article></div>';
    focusHead();
    say("Question " + (S.pos + 1) + " of " + total + ". " + plain(q.q));
    if (S.timed && !timer && (S.round === 1 || S.round === 3)) startTimer();
  }
  function go(k) {
    keep();
    if (k < 0 || k >= S.order.length) return;
    S.pos = k;
    renderRound();
  }
  function finishRound() {
    keep();
    stopTimer();
    var r = S.round, a = answers(), res = [];
    S.order.forEach(function (i) {
      var it = S.items[i];
      res[i] = mark(it.q, a[i] || "", it.terms);
      // an answer typed after pressing "I don't know yet" replaces it
      if (S.idk && S.idk[r + ":" + i] && !String(a[i] || "").trim()) res[i].idk = 1;
    });
    if (r === 1) S.res[1] = res;
    else if (r === 3) S.res[3] = res;
    else S.extra[r - 4].res = res;
    renderMarked();
  }

  /* ------------------------------------------------------------ marked */
  function roundResults() { return S.round === 1 ? S.res[1] : S.round === 3 ? S.res[3] : S.extra[S.round - 4].res; }
  function pending() {
    var res = roundResults();
    return S.order.filter(function (i) { return res[i].v === "self" || res[i].v === "check"; }).length;
  }
  function renderMarked() {
    var r = S.round, res = roundResults(), a = answers(), t = tally(S.order.map(function (i) { return res[i]; }));
    var open = pending();
    var html = '<div class="rl-screen rl-marked rl-in"><div class="rl-top">' + roundBadge(r) + '<span class="rl-count">Results</span></div>';
    html += '<div class="rl-scorebox">' + ring(t.pct, t.c + " of " + t.n, "correct") +
      '<div><h2 class="rl-h2" data-focus>' + (r === 1 ? "Round 1 score" : r === 3 ? "Round 3 score" : "Extra practice score") + ': ' + t.c + ' out of ' + t.n + '</h2>' +
      '<p>' + t.c + ' correct, ' + t.p + ' partially correct, ' + t.i + ' not yet.' + (t.self ? ' ' + t.self + ' marked by you.' : "") + '</p>' +
      (open ? '<p class="rl-note"><b>' + open + ' to mark yourself:</b> compare with the model answer and choose honestly.</p>' : "") +
      '</div></div>';
    if (!open) html += pixel(encourage(r, t));
    html += '<ol class="rl-list">' + S.order.map(function (i, k) { return resultItem(i, k, res[i], a[i]); }).join("") + '</ol>';
    html += '<div class="rl-row rl-next">' + nextButtons(r, open) + '</div></div>';
    root.innerHTML = html;
    focusHead();
    animateRings();
    say((r === 1 ? "Round 1" : r === 3 ? "Round 3" : "Extra practice") + " marked. " + t.c + " out of " + t.n + " correct." + (open ? " " + open + " to mark yourself." : ""));
    if (!open) { tone(t.pct >= 80 ? [523, 659, 784] : [440, 523]); }
  }
  function resultItem(i, k, r, ans) {
    var it = S.items[i], q = it.q, v = r.v;
    var chip = v === "self" || v === "check" ? '<span class="rl-chip rl-chip-wait">To mark yourself</span>' :
      '<span class="rl-chip rl-chip-' + VERDICT[v].cls + '"><span aria-hidden="true">' + VERDICT[v].icon + '</span> ' + VERDICT[v].text + '</span>' +
      '<span class="rl-tag">' + (r.s ? "Marked by you" : "Marked automatically") + '</span>';
    var missed = "";
    if (!q.self && q.pl && r.h && v !== "c") {
      var gaps = q.pl.filter(function (l, j) { return l && !r.h[j]; });
      if (gaps.length) missed = '<div class="rl-missed"><b>What was missing</b><ul>' + gaps.map(function (g) { return '<li>' + esc(g) + '</li>'; }).join("") + '</ul></div>';
    }
    var why = r.why === "wrong" ? "Your answer says something that is not right, so it cannot earn the mark even where other parts are correct." :
      r.why === "hedged" ? "Give one answer: offering several values earns nothing." : "";
    var selfBox = "";
    if (v === "self" || v === "check") {
      selfBox = '<div class="rl-self" role="group" aria-label="Mark question ' + (k + 1) + ' yourself">' +
        (v === "check" ? '<p class="rl-hint">Your answer names several ideas the model answer does not, so check it yourself.</p>' : "") +
        (q.pl ? '<p class="rl-checkhead">Checklist</p><ul class="rl-checklist">' + q.pl.map(function (l) { return '<li>' + esc(l) + '</li>'; }).join("") + '</ul>' : "") +
        '<div class="rl-row">' + ["c", "p", "i"].map(function (x) {
          return '<button type="button" class="rl-btn rl-self-' + x + '" data-self="' + i + '" data-v="' + x + '"><span aria-hidden="true">' + VERDICT[x].icon + '</span> ' + (x === "i" ? "Incorrect" : VERDICT[x].text) + '</button>';
        }).join("") + '</div></div>';
    } else if (v !== "c" && !q.self && !r.s) {
      selfBox = '<p class="rl-override"><button type="button" class="rl-link" data-recheck="' + i + '">I think my answer is right: mark it myself</button></p>';
    }
    return '<li class="rl-res rl-res-' + (VERDICT[v] ? VERDICT[v].cls : "wait") + '"><div class="rl-res-head"><span class="rl-res-n">' + (k + 1) + '</span>' + chip + '</div>' +
      '<div class="rl-res-q">' + q.q + '</div>' +
      '<div class="rl-yours"><b>Your answer</b><p>' + (r.idk ? "<i>I don't know yet</i>" : (ans && String(ans).trim() ? esc(ans) : "<i>No answer</i>")) + '</p></div>' +
      (why ? '<p class="rl-why">' + esc(why) + '</p>' : "") +
      '<div class="rl-model"><b>Model answer</b>' + q.a + '</div>' + missed + selfBox + '</li>';
  }
  function nextButtons(r, open) {
    var dis = open ? ' disabled aria-disabled="true"' : "";
    if (r === 1) {
      return '<button type="button" class="rl-btn rl-go rl-big" data-act="review"' + dis + '>Start Round 2: Review ' + ROUND_ICONS[2] + '</button>';
    }
    var res = roundResults(), left = S.order.filter(function (i) { return res[i].v !== "c"; }).length;
    return (left ? '<button type="button" class="rl-btn rl-go rl-big" data-act="extra"' + dis + '>Extra practice: ' + left + (left === 1 ? " question" : " questions") + '</button>' : "") +
      '<button type="button" class="rl-btn ' + (left ? "rl-quiet" : "rl-go rl-big") + '" data-act="final"' + dis + '>' + (left ? "Finish and see my results" : "See my results") + '</button>';
  }
  function encourage(r, t) {
    if (r === 1) {
      if (t.pct === 100) return "Every one from memory: check the wording in Round 2.";
      if (t.pct >= 70) return "Strong start: Round 2 shows what was missing.";
      if (t.pct >= 40) return "A good start: focus on the gaps in Round 2.";
      return "Round 1 finds the gaps, so read Round 2 carefully.";
    }
    var first = tally(S.items.map(function (_, i) { return S.res[1][i]; }));
    var gain = t.pct - first.pct;
    if (r === 3 && gain > 0) return "Up " + gain + " points since Round 1.";
    if (t.pct === 100) return "All correct: come back when they are due.";
    return "Keep going: each try makes the memory stronger, and the ones still missing will come back to you soon.";
  }
  function selfMark(i, v) {
    var res = roundResults();
    var prev = res[i];
    res[i] = { v: v, h: prev.h || [], s: 1 };
    renderMarked();
  }

  /* ------------------------------------------------------------ round 1 done */
  function applyRound1() {
    var day = dayOf(), res = S.res[1];
    S.order.forEach(function (i) {
      var it = S.items[i], r = res[i], before = recOf(it.tid, it.q.n);
      var rec = recallOutcome(before || fresh(day, it.q.k === "bin" ? 1 : 0), r.v, day);
      setRec(it.tid, it.q.n, rec);
      S.xp += xpFor(1, r.v, S.wasDue[i]);
    });
    // streak: a day counts once its first Round 1 is done
    var st = DATA.st;
    if (st[1] !== day) { st[0] = st[1] === day - 1 ? st[0] + 1 : 1; st[1] = day; st[2] = Math.max(st[2], st[0]); }
    DATA.ses += 1;
    award("first");
    var t = tally(S.order.map(function (i) { return res[i]; }));
    if (t.n >= 10 && t.c === t.n) award("perfect");
    if (st[0] >= 7) award("streak7");
    checkGapBadges();
    save();
  }
  function applyLater(res, round) {
    var day = dayOf();
    S.order.forEach(function (i) {
      var it = S.items[i], r = res[i], rec = recOf(it.tid, it.q.n);
      setRec(it.tid, it.q.n, reviewOutcome(rec, r.v, day));
      S.xp += xpFor(round, r.v, false);
    });
    save();
  }
  function award(id) {
    if (DATA.bd[id]) return;
    DATA.bd[id] = dayOf();
    S.badges.push(id);
  }
  function checkGapBadges() {
    var gap = 0, bin = 0, py = 0, algo = 0, courses = {}, topicDone = false;
    Object.keys(DATA.sr).forEach(function (tid) {
      var t = TOPICS[tid];
      if (!t) return;
      var recs = DATA.sr[tid], n = 0;
      Object.keys(recs).forEach(function (k) {
        var r = recs[k];
        if (r[0] < 2) return;
        n++; gap++;
        courses[t.course.slug] = 1;
        if (r[4] & 1) bin++;
        if (t.course.slug === "python") py++;
        if (t.tags && t.tags.indexOf("algorithms") > -1) algo++;
      });
      if (n >= t.n) topicDone = true;
    });
    if (gap >= 25) award("builder");
    if (bin >= 15) award("binary");
    if (py >= 25) award("python");
    if (algo >= 20) award("algo");
    if (topicDone) award("topic");
    if (gap >= 200 && Object.keys(courses).length >= 3) award("champion");
  }

  /* ------------------------------------------------------------ review */
  function renderReview() {
    var i = current(), it = S.items[i], q = it.q, total = S.order.length, r = S.res[1][i];
    var rw = S.rewrite = S.rewrite || {};
    var hidden = !!(S.hide && S.hide[i]);
    root.innerHTML = '<div class="rl-screen rl-review rl-in"><div class="rl-top">' + roundBadge(2) + '<span class="rl-count">Card ' + (S.pos + 1) + ' of ' + total + '</span></div>' +
      bar(pct(S.pos, total), "Progress: card " + (S.pos + 1) + " of " + total) +
      '<article class="rl-card" aria-labelledby="rl-qh"><p class="rl-meta">' + esc(KINDS[q.k] || "") + ' \u00b7 Round 1: ' +
      (VERDICT[r.v] ? '<span aria-hidden="true">' + VERDICT[r.v].icon + '</span> ' + VERDICT[r.v].text : "") + '</p>' +
      '<h2 class="rl-q" id="rl-qh" data-focus>' + q.q + '</h2>' +
      '<div class="rl-yours"><b>Your Round 1 answer</b><p>' + (S.ans[1][i] && String(S.ans[1][i]).trim() ? esc(S.ans[1][i]) : "<i>No answer</i>") + '</p></div>' +
      '<div class="rl-reveal" id="rl-reveal"' + (hidden ? " hidden" : "") + '>' +
      '<div class="rl-model rl-model-big"><b>Model answer</b>' + q.a + '</div>' +
      '<div class="rl-explain"><b>Why</b>' + q.e + '</div>' +
      (q.x ? '<div class="rl-misc"><b>Common misconception</b>' + q.x + '</div>' : "") +
      '<p class="rl-ref">' + esc(q.r) + '</p></div>' +
      '<button type="button" class="rl-btn rl-quiet" data-act="hide" aria-controls="rl-reveal" aria-expanded="' + (!hidden) + '">' + (hidden ? "Show answer" : "Hide answer") + '</button>' +
      '<label class="rl-label" for="rl-rewrite">Rewrite it in your own words</label>' +
      '<textarea id="rl-rewrite" class="rl-answer" rows="3" autocomplete="off">' + esc(rw[i] || "") + '</textarea>' +
      '<p class="rl-hint">Hide the answer, then write it from memory (no points in Round 2).</p>' +
      (q.self ? "" : '<div class="rl-row"><button type="button" class="rl-btn rl-quiet" data-act="trycheck">Check my rewrite</button></div><p class="rl-trycheck" role="status"></p>') +
      '<div class="rl-row"><span class="rl-grow"></span>' + (S.pos > 0 ? '<button type="button" class="rl-btn rl-quiet" data-act="rback">Back</button>' : "") +
      '<button type="button" class="rl-btn rl-go" data-act="rnext">' + (S.pos === total - 1 ? "Start Round 3: Remember " + ROUND_ICONS[3] : "Next card") + '</button></div>' +
      '</article></div>';
    focusHead();
    animateRings();
    say("Card " + (S.pos + 1) + " of " + total + ".");
  }
  function keepRewrite() {
    var ta = root.querySelector("#rl-rewrite");
    if (ta && S && S.rewrite) S.rewrite[current()] = ta.value;
  }

  /* ------------------------------------------------------------ final */
  function renderFinal() {
    stopTimer();
    var day = dayOf();
    var all = S.items.map(function (_, i) { return i; });
    var n = S.items.length, r1 = tally(all.map(function (i) { return S.res[1][i]; }));
    var lastRes = S.res[3].length ? S.res[3] : S.res[1];
    // the latest result for each question, extra practice included
    var final = S.items.map(function (_, i) {
      var v = lastRes[i];
      S.extra.forEach(function (x) { if (x.res && x.res[i]) v = x.res[i]; });
      return v;
    });
    var r3 = tally(S.res[3].length ? S.items.map(function (_, i) { return S.res[3][i]; }) : final);
    var fin = tally(final);
    var gain = r3.pct - r1.pct;
    if (S.res[3].length) {
      if (r1.n >= 5 && gain >= 40) award("comeback");
      S.xp += 20;
    }
    var next = Infinity;
    S.items.forEach(function (it) { var r = recOf(it.tid, it.q.n); if (r && r[1] < next) next = r[1]; });
    var pb = DATA.pb[S.scope] || [0, 0], newBest = fin.pct > pb[1];
    DATA.pb[S.scope] = [Math.max(pb[0], r1.pct), Math.max(pb[1], fin.pct)];
    DATA.xp += S.xp;
    DATA.hist.push([day, S.scope, n, r1.c, r3.c, S.xp, Math.round((Date.now() - S.start) / 1000)]);
    if (DATA.hist.length > 60) DATA.hist = DATA.hist.slice(-60);
    save();
    S.final = final;
    var revisit = S.items.filter(function (_, i) { return final[i].v !== "c"; }).length;
    var streak = DATA.st[0];
    var badgeHtml = S.badges.length ? '<div class="rl-newbadges"><h3 class="rl-h3">New badges</h3><ul class="rl-badges">' + S.badges.map(function (id) {
      var b = BADGES.filter(function (x) { return x[0] === id; })[0];
      return '<li class="got rl-pop"><span class="rl-badge-art" aria-hidden="true">\ud83c\udfc5</span><b>' + esc(b[1]) + '</b><small>' + esc(b[2]) + '</small></li>';
    }).join("") + '</ul></div>' : "";
    var html = '<div class="rl-screen rl-final rl-in" id="rl-final"><div class="rl-top"><span class="rl-round rl-done"><span aria-hidden="true">\ud83c\udf89</span> Session complete</span><span class="rl-count">' + esc(S.label) + '</span></div>' +
      '<div class="rl-scorebox">' + ring(fin.pct, fin.pct + "%", "final accuracy") +
      '<div><h2 class="rl-h2" data-focus>Round 1: ' + r1.c + ' out of ' + n + '. ' + (S.res[3].length ? 'Round 3: ' + r3.c + ' out of ' + n + '.' : "") + '</h2>' +
      (S.res[3].length ? '<p class="rl-gain">' + (gain > 0 ? "\u2b06\ufe0f Up " + gain + " points" : gain === 0 ? "Holding steady" : "Down " + (0 - gain) + " points: these need another look") + '</p>' : "") +
      '<div class="rl-compare">' +
      '<div><span>Round 1</span>' + bar(r1.pct, "Round 1: " + r1.pct + " percent") + '<b>' + r1.pct + '%</b></div>' +
      (S.res[3].length ? '<div><span>Round 3</span>' + bar(r3.pct, "Round 3: " + r3.pct + " percent") + '<b>' + r3.pct + '%</b></div>' : "") +
      '</div></div></div>';
    html += '<dl class="rl-grid">' +
      cell("Initial score", r1.c + " of " + n) + cell("Final score", fin.c + " of " + n) +
      cell("Improvement", gain ? (gain > 0 ? "+" + gain : "Down " + (0 - gain)) + " percentage points" : "No change") + cell("Mastered this session", String(fin.c)) +
      cell("Needing practice", String(revisit)) + cell("Accuracy", fin.pct + "%") +
      cell("Time spent", minutes(Date.now() - S.start)) + cell("Next review", next === Infinity ? "Not set" : dateText(next)) +
      cell("Personal best", Math.max(pb[1], fin.pct) + "%" + (newBest ? " (new!)" : "")) + cell("XP earned", "+" + S.xp + " XP") +
      cell("Streak", streak + (streak === 1 ? " day" : " days")) + cell("Total XP", String(DATA.xp)) + '</dl>';
    html += '<p class="rl-hint">Come back when each question is due to make it stick.</p>';
    html += badgeHtml + pixel(finalWord(fin, gain, revisit));
    html += '<ol class="rl-list rl-summary">' + S.items.map(function (it, i) {
      var a = S.res[1][i], b = final[i];
      return '<li><span class="rl-res-n">' + (i + 1) + '</span><div>' + it.q.q + '<p class="rl-path">Round 1: ' + chipText(a) + ' \u2192 Final: ' + chipText(b) + '</p></div></li>';
    }).join("") + '</ol>';
    html += '<div class="rl-row rl-final-actions" data-snap-skip>' +
      (revisit ? '<button type="button" class="rl-btn rl-go" data-act="mistakes">Practise My Mistakes</button>' : "") +
      '<button type="button" class="rl-btn rl-go" data-act="again">Try Again</button>' +
      (nextTopic() ? '<button type="button" class="rl-btn rl-quiet" data-act="nexttopic">Next Topic</button>' : "") +
      '<button type="button" class="rl-btn rl-quiet" data-act="home">Return to Recall Lab</button>' +
      '<button type="button" class="rl-btn rl-quiet" data-act="pdf">Download My Results</button>' +
      '<span class="rl-snap"></span></div><p class="rl-dl-msg" role="status"></p></div>';
    root.innerHTML = html;
    var holder = root.querySelector(".rl-snap");
    if (holder && window.MskSnap) holder.appendChild(window.MskSnap.button("rl-btn rl-quiet", "#rl-final", "Recall Lab: " + S.label));
    focusHead();
    animateRings();
    say("Session complete. Final score " + fin.c + " out of " + n + ".");
    tone([523, 659, 784, 1047]);
  }
  function cell(k, v) { return '<div><dt>' + esc(k) + '</dt><dd>' + esc(v) + '</dd></div>'; }
  function chipText(r) {
    if (!r || !VERDICT[r.v]) return "Not marked";
    return '<span aria-hidden="true">' + VERDICT[r.v].icon + '</span> ' + VERDICT[r.v].text + (r.s ? " (marked by you)" : "");
  }
  function finalWord(fin, gain, revisit) {
    if (fin.pct === 100 && gain > 0) return "From " + (fin.pct - gain) + "% to 100% in one session!";
    if (fin.pct === 100) return "A perfect finish: recall it again when it is due.";
    if (revisit === 1) return "Just one to revisit in your Daily Challenge.";
    return revisit + " to revisit in your Daily Challenge.";
  }
  function nextTopic() {
    if (S && S.items.length) {
      var tid = S.items[0].tid, t = TOPICS[tid];
      if (!t || S.mode === "daily" || S.mode === "mixed") return null;
      var list = t.course.topics, k = list.indexOf(t);
      return list[k + 1] || null;
    }
    return null;
  }

  /* ------------------------------------------------------------ download */
  function pdfText(s) {
    return String(s).replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/\u2192/g, "->")
      .replace(/\u2190/g, "<-").replace(/\u2264/g, "<=").replace(/\u2265/g, ">=").replace(/\u2260/g, "!=")
      .replace(/\u2212/g, "-").replace(/\u2026/g, "...").replace(/[\u2013\u2014]/g, ", ").replace(/[^\x20-\x7e\xa0-\xff]/g, "").replace(/\\/g, "\\\\").replace(/\(/g, "\\(").replace(/\)/g, "\\)");
  }
  /* A question or answer as PDF rows: paragraphs wrap, and code keeps its
     lines and its indentation. */
  function pdfRows(lead, html, style) {
    var d = document.createElement("div"), rows = [];
    d.innerHTML = html;
    Array.prototype.forEach.call(d.childNodes, function (el) {
      var pre = el.nodeType === 1 && (el.tagName === "PRE" ? el : el.querySelector("pre"));
      if (pre) {
        pre.textContent.replace(/\s+$/, "").split("\n").forEach(function (l) { rows.push({ t: l, m: 1, s: 9, i: 24 }); });
        return;
      }
      var text = el.nodeType === 1 ? plain(el.outerHTML) : String(el.textContent).trim();
      if (text) rows.push({ t: text, b: style.b, i: style.i });
    });
    if (!rows.length || rows[0].m) rows.unshift({ t: "", b: style.b, i: style.i });
    rows[0].t = (lead + rows[0].t).trim();
    rows[rows.length - 1].g = style.g || 0;
    return rows;
  }
  function wrap(text, width) {
    var words = String(text).split(/\s+/), lines = [], line = "";
    words.forEach(function (w) {
      if (!w) return;
      if ((line + " " + w).trim().length > width) { if (line) lines.push(line); line = w; }
      else line = (line + " " + w).trim();
    });
    if (line) lines.push(line);
    return lines.length ? lines : [""];
  }
  function makePdf(rows) {
    var pages = [], cur = [], y = 792;
    rows.forEach(function (row) {
      var size = row.s || 10.5, lh = size * 1.4, width = Math.floor((495 - (row.i || 0)) / (size * (row.m ? 0.6 : 0.52)));
      (row.m ? row.t.match(new RegExp(".{1," + width + "}", "g")) || [""] : wrap(row.t, width)).forEach(function (part) {
        if (y - lh < 56) { pages.push(cur); cur = []; y = 792; }
        y -= lh;
        cur.push("BT /" + (row.m ? "F3" : row.b ? "F2" : "F1") + " " + size + " Tf " + (50 + (row.i || 0)) + " " + y.toFixed(1) + " Td (" + pdfText(part) + ") Tj ET");
      });
      y -= row.g || 0;
    });
    pages.push(cur);
    var objs = [], kids = [];
    objs[1] = "<< /Type /Catalog /Pages 2 0 R >>";
    objs[3] = "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>";
    objs[4] = "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>";
    objs[5] = "<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>";
    pages.forEach(function (lines, k) {
      var pn = 6 + k * 2, cn = pn + 1, stream = lines.join("\n");
      kids.push(pn + " 0 R");
      objs[pn] = "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> /Contents " + cn + " 0 R >>";
      objs[cn] = "<< /Length " + stream.length + " >>\nstream\n" + stream + "\nendstream";
    });
    objs[2] = "<< /Type /Pages /Kids [" + kids.join(" ") + "] /Count " + kids.length + " >>";
    var out = "%PDF-1.4\n", offs = [];
    for (var i = 1; i < objs.length; i++) { offs[i] = out.length; out += i + " 0 obj\n" + objs[i] + "\nendobj\n"; }
    var xref = out.length;
    out += "xref\n0 " + objs.length + "\n0000000000 65535 f \n";
    for (i = 1; i < objs.length; i++) out += ("000000000" + offs[i]).slice(-10) + " 00000 n \n";
    out += "trailer\n<< /Size " + objs.length + " /Root 1 0 R >>\nstartxref\n" + xref + "\n%%EOF";
    var bytes = new Uint8Array(out.length);
    for (i = 0; i < out.length; i++) bytes[i] = out.charCodeAt(i) & 255;
    return new Blob([bytes], { type: "application/pdf" });
  }
  function download() {
    var n = S.items.length, r1 = tally(S.items.map(function (_, i) { return S.res[1][i]; })), fin = tally(S.final);
    var r3 = S.res[3].length ? tally(S.items.map(function (_, i) { return S.res[3][i]; })) : fin;
    var d = new Date(), date = d.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
    var rows = [{ t: "MskProd Recall Lab: my results", s: 18, b: 1, g: 4 }, { t: S.label + ", " + MODES[S.mode].name + ", " + date, g: 10 },
      { t: "Round 1 (Recall): " + r1.c + " of " + n + " (" + r1.pct + "%)" }, { t: "Round 3 (Remember): " + r3.c + " of " + n + " (" + r3.pct + "%)" },
      { t: "Improvement: " + (r3.pct - r1.pct) + " points. Final accuracy: " + fin.pct + "%.", g: 4 },
      { t: "Time spent: " + minutes(Date.now() - S.start) + ".", g: 12 }, { t: "Questions", s: 13, b: 1, g: 4 }];
    S.items.forEach(function (it, i) {
      var a = S.res[1][i], b = S.final[i];
      rows = rows.concat(pdfRows((i + 1) + ". ", it.q.q, { b: 1 }));
      rows.push({ t: "Round 1: " + (VERDICT[a.v] ? VERDICT[a.v].text : "") + ". Final: " + (VERDICT[b.v] ? VERDICT[b.v].text : "") + (b.s ? " (marked by me)." : "."), i: 12 });
      rows = rows.concat(pdfRows("Model answer: ", it.q.a, { i: 12, g: 8 }));
    });
    rows.push({ t: "Made on this device by mskprod.org/recall-lab, with no name or answers stored.", s: 8.5, g: 0 });
    var msg = root.querySelector(".rl-dl-msg");
    try {
      var blob = makePdf(rows), url = URL.createObjectURL(blob), link = document.createElement("a");
      link.href = url;
      link.download = "recall-lab-results-" + d.getFullYear() + ("0" + (d.getMonth() + 1)).slice(-2) + ("0" + d.getDate()).slice(-2) + ".pdf";
      document.body.appendChild(link); link.click(); link.remove();
      setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
      if (msg) msg.textContent = "Your results are downloading as a PDF.";
    } catch (e) {
      if (msg) msg.textContent = "This browser could not make the file, so try the Screenshot button.";
    }
  }

  /* ------------------------------------------------------------ events */
  root.addEventListener("change", function (e) {
    var el = e.target;
    if (el.id === "rl-course") {
      choice.course = el.value; choice.topic = courseOf(el.value).topics[0].id; choice.sub = ""; renderSetup();
      document.getElementById("rl-course").focus();
    } else if (el.id === "rl-topic") {
      choice.topic = el.value; choice.sub = ""; renderSetup(); document.getElementById("rl-topic").focus();
    } else if (el.id === "rl-sub") {
      choice.sub = el.value;
    } else if (el.name === "rl-mode") {
      choice.mode = el.value; syncModes();
    } else if (el.name === "rl-diff") {
      choice.diff = el.value;
    } else if (el.hasAttribute("data-mixtopic")) {
      choice.off[el.getAttribute("data-mixtopic")] = !el.checked; syncModes();
    } else if (el.getAttribute("data-set") === "snd") {
      DATA.pf.snd = el.checked ? 1 : 0; save(); if (el.checked) tone([660]);
    } else if (el.getAttribute("data-set") === "session") {
      sessionOnly = el.checked;
      say(sessionOnly ? "Session only is on: nothing more is saved on this device." : "Saving on this device is on again.");
      if (!sessionOnly) save();
    }
  });
  root.addEventListener("click", function (e) {
    var t = e.target.closest ? e.target.closest("button, a[data-topic]") : null;
    if (!t || !root.contains(t)) return;
    if (t.hasAttribute("data-topic")) {
      e.preventDefault();
      choice.topic = t.getAttribute("data-topic"); choice.sub = "";
      if (choice.mode === "mixed" || choice.mode === "daily") choice.mode = "standard";
      renderSetup(); var sel = document.getElementById("rl-topic"); if (sel) sel.focus();
      return;
    }
    if (t.hasAttribute("data-mix")) {
      root.querySelectorAll("[data-mixtopic]").forEach(function (b) {
        b.checked = t.getAttribute("data-mix") === "1"; choice.off[b.getAttribute("data-mixtopic")] = !b.checked;
      });
      syncModes(); return;
    }
    if (t.hasAttribute("data-go")) { go(Number(t.getAttribute("data-go"))); return; }
    if (t.hasAttribute("data-self")) { selfMark(Number(t.getAttribute("data-self")), t.getAttribute("data-v")); return; }
    if (t.hasAttribute("data-recheck")) {
      var k = Number(t.getAttribute("data-recheck")), res = roundResults();
      res[k] = { v: "self", h: res[k].h, was: res[k].v };
      renderMarked();
      var box = root.querySelectorAll(".rl-self")[0];
      if (box) { var b = box.querySelector("button"); if (b) b.focus(); }
      return;
    }
    var act = t.getAttribute("data-act");
    if (!act || t.disabled) return;
    if (act === "start") { begin(); return; }
    if (act === "daily") { choice.mode = "daily"; begin(); return; }
    if (act === "home") { renderSetup(); focusHead(); return; }
    if (act === "reset") {
      if (window.confirm("Delete your Recall Lab review dates, XP, streak and badges on this device?")) {
        DATA = blank(); save(); if (canStore && !sessionOnly) { try { localStorage.removeItem(KEY); } catch (er) {} }
        renderSetup("Your Recall Lab progress has been reset."); focusHead();
      }
      return;
    }
    if (!S) return;
    if (act === "next") { keep(); if (S.pos === S.order.length - 1) finishRound(); else go(S.pos + 1); return; }
    if (act === "back") { go(S.pos - 1); return; }
    if (act === "idk") {
      var ta = root.querySelector("#rl-answer"); if (ta) ta.value = "";
      S.idk = S.idk || {}; S.idk[S.round + ":" + current()] = 1;
      keep();
      if (S.pos === S.order.length - 1) finishRound(); else go(S.pos + 1);
      return;
    }
    if (act === "review") { applyRound1(); S.round = 2; S.pos = 0; renderReview(); return; }
    if (act === "hide") {
      S.hide = S.hide || {}; S.hide[current()] = !S.hide[current()]; keepRewrite(); renderReview();
      var hb = root.querySelector('[data-act="hide"]'); if (hb) hb.focus();
      return;
    }
    if (act === "trycheck") {
      keepRewrite();
      var it = S.items[current()], m = mark(it.q, S.rewrite[current()] || "", it.terms);
      var out = root.querySelector(".rl-trycheck");
      if (out) out.textContent = (m.v === "c" ? "\u2705 That covers it" : m.v === "p" ? "\ud83d\udfe0 Part of it is there" : m.v === "check" ? "Compare it with the model answer yourself" : "\u274c Not yet: look again at the model answer") + " (practice only, no points).";
      return;
    }
    if (act === "rnext") {
      keepRewrite();
      if (S.pos < S.order.length - 1) { S.pos += 1; renderReview(); return; }
      S.round = 3; S.order = reshuffle(S.order); S.pos = 0; renderRound(); return;
    }
    if (act === "rback") { keepRewrite(); if (S.pos > 0) { S.pos -= 1; renderReview(); } return; }
    if (act === "extra" || act === "final") {
      var r = S.round, res2 = roundResults();
      if (r === 3) applyLater(res2, 3); else if (r > 3) applyLater(res2, r);
      if (act === "final") { renderFinal(); return; }
      var left = S.order.filter(function (i) { return res2[i].v !== "c"; });
      S.extra.push({ ans: [], res: [] });
      S.round = 3 + S.extra.length; S.order = shuffle(left); S.pos = 0; renderRound(); return;
    }
    if (act === "mistakes" || act === "again") {
      var items = act === "again" ? S.items : S.items.filter(function (_, i) { return S.final[i].v !== "c"; });
      var label = S.label;
      choice.mode = S.mode === "daily" ? "standard" : S.mode;
      startSession(shuffle(items), label + (act === "mistakes" ? ": my mistakes" : ""));
      return;
    }
    if (act === "nexttopic") {
      var nt = nextTopic(); if (!nt) return;
      choice.topic = nt.id; choice.sub = ""; choice.course = nt.course.slug;
      if (choice.mode === "mixed" || choice.mode === "daily" || choice.mode === "mastery") choice.mode = "standard";
      begin(); return;
    }
    if (act === "pdf") { download(); return; }
  });
  root.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
      var b = root.querySelector('[data-act="next"], [data-act="rnext"]');
      if (b) { e.preventDefault(); b.click(); }
    }
  });
  window.addEventListener("beforeunload", function (e) {
    if (S && !S.final && (S.round !== 1 || S.ans[1].some(function (x) { return x && String(x).trim(); }))) { e.preventDefault(); e.returnValue = ""; }
  });

  renderSetup();
  if (params.get("mode") === "daily" && dueCount()) begin();
})();
