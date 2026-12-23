/* Marks one short answer.

   A question is { p: mark points, each a list of phrasings; w: phrasings of
   wrong statements; nd: how many points are enough, when not all of them;
   qt: its words, without markup; dx: the topic's key terms that neither the
   question nor its model answer uses }. The points are found by the site's own
   marker (MskMarker, in quiz.js); this adds what a one line answer needs: a
   number offered two ways, a bare symbol, a wrong statement, a list of keywords.

   Shared by Recall Lab (recall.js) and the stretch tasks (stretch.js), and
   tested by tools/check_recall.mjs on every Recall Lab question. */
(function () {
  "use strict";
  var M = window.MskMarker;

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

  window.MskShort = { mark: mark, hedged: hedged, stuffed: stuffed, numericInfo: numericInfo, joinBinary: joinBinary };
})();
