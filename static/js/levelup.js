/* Level Up Your Answer: the writing challenge at the end of every Key Stage 3
 * and Key Stage 4 lesson.
 *
 * Read the mission, plan, write, get feedback, improve, level up. The
 * challenge itself (mission, question, three success criteria, misconceptions,
 * hints, model answer) is written per lesson in content/level_up/ and arrives
 * in the page as JSON.
 *
 * Feedback. With no AI service set up for the site, the feedback is a guided
 * self check: Pixel looks for evidence of each criterion in the student's own
 * sentences, using the phrases and rules the teacher wrote for that question,
 * quotes what it found, names one strength and one target, and asks the
 * student to check the evidence for themselves. It is practice feedback, not a
 * mark, and the page says so. A key word on its own is never enough: an
 * explanation needs the idea and a reason in the same sentence or the next,
 * an application needs the idea tied to the scenario, a list of key words is
 * caught as a list, and misconceptions are checked before anything else.
 *
 * A school can add personalised AI feedback by running a small server of its
 * own and naming it in the section's data-lu-ai attribute: see the README. The
 * key stays on that server. The page sends only the lesson key and the
 * student's writing, checks every reply (a quotation must really be in the
 * answer), and falls back to the self check if anything is wrong.
 *
 * Saving. Everything is kept in this browser's local storage, under
 * mskprod:levelup, and nothing is sent anywhere. A student can download their
 * work, load it on another device, download a report for their teacher, and
 * clear it.
 *
 * The analysis (MskLevelUp.feedback and MskLevelUp.improvement) has no page
 * of its own, so tools/check_levelup.mjs runs it over every challenge.
 */
(function () {
  "use strict";

  /* ================================================================ text */

  var ABBR = { eg: 1, ie: 1, etc: 1, vs: 1, approx: 1, mr: 1, mrs: 1, ms: 1, dr: 1 };

  function norm(s) {
    s = String(s || "").toLowerCase();
    s = s.replace(/[‘’ʼ`]/g, "'").replace(/[“”]/g, '"');
    s = s.replace(/\bcan't\b/g, "can not").replace(/\bwon't\b/g, "will not").replace(/\bshan't\b/g, "shall not")
      .replace(/n't\b/g, " not");
    // the same without the apostrophe, as pupils often type them
    s = s.replace(/\bcant\b/g, "can not").replace(/\bwont\b/g, "will not").replace(/\bdont\b/g, "do not")
      .replace(/\b(does|is|are|was|were|should|would|could|did|has|have|had|must)nt\b/g, "$1 not");
    // 2,880 is one number, and 5.292 stays one token
    s = s.replace(/(\d),(?=\d{3}(?!\d))/g, "$1").replace(/(\d)\.(?=\d)/g, "$1p");
    s = s.replace(/[‐-―−\-]/g, " ");
    s = s.replace(/'s\b/g, "").replace(/'/g, "");
    s = s.replace(/[^a-z0-9£%\s]/g, " ");
    return s.replace(/\s+/g, " ").trim();
  }

  function stem(w) {
    if (w.length > 5 && /ies$/.test(w)) return w.slice(0, -3) + "y";
    if (w.length > 4 && /(ing|ed)$/.test(w)) return w.replace(/(ing|ed)$/, "");
    if (w.length > 3 && /es$/.test(w) && !/(ss|us)$/.test(w)) return w.slice(0, -2);
    if (w.length > 3 && /s$/.test(w) && !/(ss|us)$/.test(w)) return w.slice(0, -1);
    if (w.length > 3 && /e$/.test(w)) return w.slice(0, -1);
    return w;
  }

  function words(s) { var n = norm(s); return n ? n.split(" ") : []; }
  function stems(s) { return words(s).map(stem); }

  /* Sentences, keeping the student's own wording for quotations. A full stop
     inside a number or after a short abbreviation does not end a sentence. */
  function split(text) {
    var t = String(text || ""), out = [], cur = "";
    for (var i = 0; i < t.length; i++) {
      var ch = t.charAt(i);
      if (ch === "\n" || ch === "\r") { push(); continue; }
      cur += ch;
      if (ch === "." || ch === "!" || ch === "?") {
        var nx = t.charAt(i + 1);
        if (nx && !/\s/.test(nx)) continue;
        var last = cur.slice(0, -1).split(/\s+/).pop().toLowerCase().replace(/[^a-z]/g, "");
        if (ch === "." && ABBR[last] && /\s/.test(nx || "x")) continue;
        push();
      }
    }
    push();
    return out;
    function push() {
      var s = cur.trim();
      cur = "";
      if (s && /[a-z0-9]/i.test(s)) out.push(s);
    }
  }

  function prep(text) {
    return split(text).map(function (s) { return { text: s, st: stems(s), n: words(s).length }; });
  }

  /* A phrase is found when its words appear in order, each within two words
     of the one before: "no moving parts" finds "no actual moving parts". */
  var COMPILED = {};
  function compile(p) {
    if (!COMPILED.hasOwnProperty(p)) COMPILED[p] = stems(p);
    return COMPILED[p];
  }
  function at(st, phrase, gap) {
    var ph = compile(phrase);
    if (!ph.length) return -1;
    gap = gap === undefined ? 2 : gap;
    for (var i = 0; i < st.length; i++) {
      if (st[i] !== ph[0]) continue;
      var j = i, k = 1;
      while (k < ph.length) {
        var f = -1;
        for (var g = j + 1; g <= j + 1 + gap && g < st.length; g++) if (st[g] === ph[k]) { f = g; break; }
        if (f < 0) break;
        j = f; k++;
      }
      if (k === ph.length) return i;
    }
    return -1;
  }
  function any(st, list) {
    for (var i = 0; i < (list || []).length; i++) if (at(st, list[i]) >= 0) return list[i];
    return null;
  }
  /* How many of a sentence's words belong to one of these phrases. */
  function covered(st, list) {
    var mark = [];
    (list || []).forEach(function (p) {
      var ph = compile(p);
      if (!ph.length) return;
      for (var i = 0; i < st.length; i++) {
        if (st[i] !== ph[0]) continue;
        var j = i, k = 1, used = [i];
        while (k < ph.length) {
          var f = -1;
          for (var g = j + 1; g <= j + 3 && g < st.length; g++) if (st[g] === ph[k]) { f = g; break; }
          if (f < 0) break;
          used.push(f); j = f; k++;
        }
        if (k === ph.length) used.forEach(function (u) { mark[u] = 1; });
      }
    });
    return mark.filter(Boolean).length;
  }
  function count(st, list) {
    var n = 0;
    for (var i = 0; i < (list || []).length; i++) if (at(st, list[i]) >= 0) n++;
    return n;
  }

  /* ============================================================== markers */

  var REASON = ["because", "so", "so that", "therefore", "thus", "hence", "this means", "which means", "that means",
    "means that", "meaning", "as a result", "result in", "lead to", "causes", "due to", "since", "allows", "allowing",
    "lets", "letting", "enables", "makes it", "making it", "which makes", "this makes", "helps", "helping",
    "prevents", "stops", "avoids", "reduces", "increases", "in order to", "otherwise", "would mean", "which would",
    "this would", "it would", "if", "unless", "which is why", "that is why", "the reason", "so it", "so they"];
  var COMPARE = ["whereas", "while", "but", "however", "unlike", "compared", "than", "on the other hand", "instead",
    "both", "similar", "similarly", "same", "differ", "different", "difference", "more", "less", "fewer", "faster",
    "slower", "cheaper", "bigger", "smaller", "larger", "higher", "lower", "better", "worse", "quicker", "easier",
    "harder", "longer", "shorter", "safer", "stronger", "weaker", "greater", "only", "neither", "either"];
  var JUDGE = ["recommend", "should", "best", "better", "most suitable", "more suitable", "most appropriate",
    "more appropriate", "i would choose", "i would pick", "i would use", "i would go", "go with", "choose",
    "overall", "on balance", "in conclusion", "to conclude", "conclusion", "my choice", "the right choice", "worth",
    "advise", "suggest", "i think", "i believe", "ideal", "most effective", "more effective", "the answer is",
    "outweigh", "outweighs", "is right for", "would be right", "wrong", "would not help", "will not help",
    "would help", "would fix", "will fix", "would not fix", "will not fix", "would not work", "will not work",
    "would work", "acceptable", "unacceptable", "will fit", "would fit", "fits", "does fit", "will not fit",
    "would not fit", "does not fit", "enough space", "enough room"];
  var CONTRAST = ["however", "but", "although", "though", "on the other hand", "whereas", "while", "despite",
    "even though", "yet", "nevertheless", "still", "in contrast", "conversely", "alternatively", "downside",
    "drawback", "disadvantage", "on the downside", "the problem", "the risk", "a risk", "outweigh", "outweighs"];
  var STOP = {};
  ("the a an is are was were be been being it its this that these those to of in on at for from by with as and or " +
   "but so because which who what when where if then than there their they them he she his her we our you your i " +
   "my me can could will would should may might must do does did not no has have had into about also just only " +
   "very more most less such each any some all both other one how why").split(" ").forEach(function (w) { STOP[w] = 1; });

  /* The words that hold a sentence together. Real sentences, even short
     ones, are full of them; a string of key words has almost none, however
     many "because" and "so" are dropped into it. */
  var CORE = {};
  ("the a an is are was were be been being am it its this that these those to of in on at for from by with as " +
   "which who when where if than there their they them he she his her we our you your i my me us can could will " +
   "would should may might must do does did has have had into onto not no").split(" ").forEach(function (w) { CORE[w] = 1; });

  /* A reason word only counts when something real follows it: "because it is
     better" or "so it is easier" gives no reason at all. */
  var VAGUE = {};
  ("better best easier easy good nicer nice great bad worse worst simpler simple quicker quick faster fast " +
   "efficient safer safe useful helpful important really way lot lots much thing things stuff ok okay fine " +
   "cool smart works work fastest quickest easiest simplest nicest safest").split(" ").forEach(function (w) { VAGUE[w] = 1; });
  function reasonIn(s) {
    if (!s) return false;
    var w = words(s.text);
    for (var r = 0; r < REASON.length; r++) {
      var len = compile(REASON[r]).length, at0 = starts(s.st, [REASON[r]]);
      for (var k = 0; k < at0.length; k++) {
        if (w.slice(at0[k] + len).some(function (x) { return !STOP[x] && !VAGUE[x]; })) return true;
      }
    }
    return false;
  }

  /* ============================================================ analysis */

  var RANK = { N: 0, Dev: 1, D: 2 };
  var MIN = 5;   // words a sentence needs before it can carry an explanation

  function lookOf(ch) {
    var all = [];
    ch.c.forEach(function (c) { all = all.concat(c.look || [], c.look2 || []); });
    return all;
  }

  /* One criterion: Demonstrated (D), Developing (Dev) or Next step (N), the
     sentence that shows it, and why a Developing one is not there yet:
       idea     the idea without its reason, or not tied to the scenario
       scene    the scenario without the idea
       short    too short a sentence to carry an explanation
       one      only one side of a comparison or an argument
       both     both sides, but not compared directly
       choice   a choice with no reason, or that does not weigh the alternative
       reason   reasoning about an option, but no clear choice */
  /* For a point or explain criterion that asks for two things (what hardware
     is and an example, a size and whether it fits), look holds one and look2
     the other: both must be in the sentence or the one after it. */
  function pairAt(c, s, nx) {
    var a = any(s.st, c.look), b = any(s.st, c.look2);
    if ((a && b) || (a && nx && any(nx.st, c.look2)) || (b && nx && any(nx.st, c.look))) return "both";
    return a || b ? "one" : "";
  }

  function judgeCrit(ch, c, S) {
    var best = { status: "N", i: -1, why: "" }, cross = -1;
    var two = !!(c.look2 && c.look2.length && (c.kind === "point" || c.kind === "explain"));
    function take(status, i, why) { if (RANK[status] > RANK[best.status]) best = { status: status, i: i, why: why || "" }; }
    // the best evidence is one sentence that holds both parts of a two part
    // criterion, or a judgement that also weighs the other side: quote that
    // one before any sentence that only makes it with its neighbour's help
    for (var q = 0; q < S.length && (two || (c.kind === "judge" && c.look2 && c.look2.length)); q++) {
      var s0 = S[q], n0 = S[q + 1];
      var reason0 = (reasonIn(s0) && s0.n >= MIN) || (n0 && reasonIn(n0) && n0.n >= 4);
      if (two && any(s0.st, c.look) && any(s0.st, c.look2) &&
          (c.kind === "point" ? s0.n >= 3 : s0.n >= MIN && reason0)) return { status: "D", i: q, why: "" };
      if (c.kind === "judge" && any(s0.st, JUDGE) && any(s0.st, c.look) && reason0 &&
          (any(s0.st, c.look2) || (n0 && any(n0.st, c.look2)))) return { status: "D", i: q, why: "" };
    }
    for (var i = 0; i < S.length && best.status !== "D"; i++) {
      var s = S[i], nx = S[i + 1];
      var hit = any(s.st, c.look);
      if (c.kind === "point") {
        if (two) {
          var pr = pairAt(c, s, nx);
          if (pr === "both" && s.n >= 3) take("D", i);
          else if (pr) take("Dev", i, "pair");
        } else if (hit) take(s.n >= 3 ? "D" : "Dev", i, "short");
      } else if (c.kind === "explain") {
        var pe = two ? pairAt(c, s, nx) : (hit ? "both" : "");
        if (pe) {
          if (pe === "both" && s.n >= MIN && (reasonIn(s) || (nx && reasonIn(nx) && nx.n >= 4))) take("D", i);
          else take("Dev", i, pe === "one" ? "pair" : two ? "link" : s.n >= MIN || reasonIn(s) ? "idea" : "short");
        }
      } else if (c.kind === "apply") {
        var scene = any(s.st, ch.scene);
        if (hit && scene && s.n >= MIN) take("D", i);
        else if (nx && ((hit && any(nx.st, ch.scene)) || (scene && any(nx.st, c.look))) && (reasonIn(s) || reasonIn(nx)) &&
                 s.n + nx.n >= MIN + 3) take("D", i);
        else if (hit) take("Dev", i, "idea");
        else if (scene) take("Dev", i, "scene");
      } else if (c.kind === "compare") {
        var aHere = hit, bHere = any(s.st, c.look2);
        var aNear = aHere || (nx && any(nx.st, c.look)), bNear = bHere || (nx && any(nx.st, c.look2));
        var cmp = any(s.st, COMPARE) || (nx && any(nx.st, COMPARE));
        if ((aHere || bHere) && aNear && bNear && cmp && s.n >= MIN) take("D", i);
        else if ((aHere || bHere) && aNear && bNear) take("Dev", i, "both");
        else if (aHere || bHere) take("Dev", i, "one");
      } else if (c.kind === "judge") {
        // the choice and the judgement in one sentence come first; a choice
        // named in the next sentence ("I recommend the second. A bar chart
        // ...") counts only if no sentence holds both
        var j = any(s.st, JUDGE), optNext = !!(nx && any(nx.st, c.look));
        var why = (reasonIn(s) && s.n >= MIN) || (nx && reasonIn(nx) && nx.n >= 4);
        if (j && hit && why) take("D", i);
        else if (j && optNext && why) { if (cross < 0) cross = i + 1; }
        else if (j && (hit || optNext)) take("Dev", i, "choice");
        else if (hit && reasonIn(s)) take("Dev", i, "reason");
      } else if (c.kind === "balance") {
        if (hit || any(s.st, c.look2)) take("Dev", i, "one");
      }
    }
    if (c.kind === "judge" && best.status !== "D" && cross >= 0) best = { status: "D", i: cross, why: "" };
    if (c.kind === "judge" && best.status === "D" && c.look2 && c.look2.length &&
        !S.some(function (x) { return any(x.st, c.look2); })) {
      // a justified conclusion here must also weigh the alternative or a drawback
      best.status = "Dev";
      best.why = "choice";
    }
    if (c.kind === "balance") {
      var A = -1, Bi = -1, con = false;
      for (var k = 0; k < S.length; k++) {
        if (A < 0 && any(S[k].st, c.look)) A = k;
        if (Bi < 0 && any(S[k].st, c.look2)) Bi = k;
        if (any(S[k].st, CONTRAST)) con = true;
      }
      if (A >= 0 && Bi >= 0 && con) best = { status: "D", i: Math.max(A, Bi), why: "" };
      else if (A >= 0 && Bi >= 0) best = { status: "Dev", i: Math.max(A, Bi), why: "both" };
    }
    return best;
  }

  /* What Pixel says about a criterion that is Developing, by why it is. */
  var DEV_STRENGTH = {
    idea: "You named a relevant idea.", short: "You named a relevant idea.", scene: "You connected your answer to the scenario.",
    one: "You described one side clearly.", both: "You discussed both sides.", choice: "You made a clear choice.",
    reason: "You gave a reason that could support a recommendation.", pair: "You have one part of this criterion.",
    link: "You have both parts of this criterion."
  };
  function devStrength(c, r) {
    if (c.kind === "apply" && r.why === "idea") return "You made a relevant point.";
    if (c.kind === "balance" && r.why === "one") return "You gave one side of the argument.";
    return DEV_STRENGTH[r.why] || "You made a relevant point.";
  }
  function devTarget(c, r) {
    if (r.why === "both") return c.kind === "balance" ?
      "You gave both sides. Now weigh them against each other, using however, but or although." :
      "You mentioned both. Now compare them directly in one sentence, using whereas, but or than.";
    if (r.why === "short") return "Turn that into a full sentence that explains it: what does it lead to, and why?";
    if (r.why === "link") return "You have both parts. Now link them with because or so, to explain what one means "
      + "for the other.";
    if ((c.kind === "apply" && r.why === "idea") || (c.kind === "judge" && r.why === "reason")) return c.next;
    return c.dev || c.next;
  }

  /* A misconception is a sentence with a phrase from every group of `find`.
     A phrase in `unless` clears it, but a lone negative word such as "not"
     only clears it when it comes before or among the phrases it negates:
     "cookies are not viruses" is cleared, while "cookies are viruses so she
     should not accept them" is not. */
  var NEG = { not: 1, no: 1, never: 1, cannot: 1, neither: 1, nor: 1 };
  /* Every place a sentence holds one of these phrases, by the index it starts at. */
  function starts(st, list) {
    var out = [];
    (list || []).forEach(function (p) {
      var ph = compile(p);
      if (!ph.length) return;
      for (var i = 0; i < st.length; i++) {
        if (st[i] !== ph[0]) continue;
        var j = i, k = 1;
        while (k < ph.length) {
          var f = -1;
          for (var g = j + 1; g <= j + 3 && g < st.length; g++) if (st[g] === ph[k]) { f = g; break; }
          if (f < 0) break;
          j = f; k++;
        }
        if (k === ph.length) out.push(i);
      }
    });
    return out;
  }
  function cleared(st, unless, lo, hi) {
    return (unless || []).some(function (u) {
      if (!NEG[norm(u)]) return at(st, u) >= 0;
      for (var q = Math.max(lo - 4, 0); q <= hi && q < st.length; q++) if (st[q] === norm(u)) return true;
      return false;
    });
  }
  function misconceptions(ch, S) {
    var out = [];
    (ch.mis || []).forEach(function (m, mi) {
      for (var i = 0; i < S.length; i++) {
        var lo = Infinity, hi = -1, all = m.find.every(function (g) {
          var p = starts(S[i].st, g);
          if (!p.length) return false;
          lo = Math.min(lo, Math.min.apply(null, p));
          hi = Math.max(hi, Math.max.apply(null, p));
          return true;
        });
        if (all && !cleared(S[i].st, m.unless, lo, hi)) { out.push({ m: mi, i: i }); break; }
      }
    });
    return out;
  }

  /* Key words with nothing joining them: a list, or text with almost none of
     the small words that carry an explanation. Numbers are left out, so a
     line of working such as 2,880 x 10 = 28,800 minutes is not a list. */
  function isNum(x) { return /^[0-9]/.test(x); }
  function stuffing(ch, text, S) {
    var w = words(text).filter(function (x) { return !isNum(x); }), concepts = lookOf(ch), st = stems(text);
    var distinct = 0;
    concepts.forEach(function (p) { if (at(st, p) >= 0) distinct++; });
    if (distinct < 3 || !w.length) return false;
    var fn = w.filter(function (x) { return STOP[x]; }).length / w.length;
    var items = String(text).replace(/(\d),(?=\d)/g, "$1").split(/[,;\n\/]|\band\b/)
      .map(function (x) { return words(x).length; }).filter(Boolean);
    var shortItems = items.filter(function (n) { return n <= 4; }).length;
    var listy = items.length >= 4 && shortItems / items.length >= 0.7;
    var avg = S.length ? w.length / S.length : w.length;
    // one long sentence that is mostly key words, with few of the small words that join ideas
    var seen = {}, phrases = concepts.concat(ch.scene).filter(function (p) {
      return seen.hasOwnProperty(p) ? false : (seen[p] = true);
    });
    var crammed = S.some(function (x) {
      var ws = words(x.text).filter(function (y) { return !isNum(y); });
      if (ws.length < 12) return false;
      var share = covered(x.st, phrases) / x.st.length;
      var f = ws.filter(function (y) { return STOP[y]; }).length / ws.length;
      var dist = phrases.filter(function (p) { return at(x.st, p) >= 0; }).length;
      var core = ws.filter(function (y) { return CORE[y]; }).length / ws.length;
      // a long run of words with no commas and almost none of the words that build a sentence
      var bare = core < 0.12 && dist >= 4 && !/[,;:()]/.test(x.text);
      return (share >= 0.7 && ws.length >= 18) || (share >= 0.55 && f < 0.3 && dist >= 5) || bare;
    });
    return fn < 0.2 || listy || crammed || (!S.some(reasonIn) && avg < 7 && distinct >= 4);
  }

  function copied(ch, text) {
    var mine = words(text).filter(function (x) { return !STOP[x]; });
    if (mine.length < 5) return false;
    var src = {};
    words(ch.q + " " + ch.s).forEach(function (x) { src[x] = 1; });
    var same = mine.filter(function (x) { return src[x]; }).length;
    return same / mine.length >= 0.8;
  }

  function quote(s, max) {
    max = max || 26;
    var w = String(s || "").split(/\s+/);
    return w.length > max ? w.slice(0, max).join(" ") + " ..." : String(s || "");
  }


  /* The whole feedback for one answer. */
  function feedback(ch, text) {
    var S = prep(text), res = { crit: [], mis: [], stuffed: false, copied: false, empty: false, complete: false };
    if (words(text).length < 3) {
      res.empty = true;
      res.crit = ch.c.map(function () { return { status: "N", i: -1, quote: "" }; });
      res.target = { type: "empty", text: "Write your answer first: what is your point, and why?" };
      return res;
    }
    res.crit = ch.c.map(function (c) {
      var r = judgeCrit(ch, c, S);
      r.quote = r.i >= 0 ? quote(S[r.i].text) : "";
      return r;
    });
    res.mis = misconceptions(ch, S);
    res.stuffed = stuffing(ch, text, S);
    res.copied = !res.stuffed && copied(ch, text);
    if (res.stuffed || res.copied) {
      // a key word counts for nothing until it is used to explain something
      res.crit.forEach(function (r) { if (r.status === "D") r.status = "Dev"; });
    }
    // the strength: the first criterion with evidence, quoted
    var si = -1;
    for (var k = 0; k < res.crit.length; k++) if (res.crit[k].status === "D") { si = k; break; }
    if (si < 0) for (k = 0; k < res.crit.length; k++) if (res.crit[k].status === "Dev") { si = k; break; }
    if (si >= 0) {
      var c = ch.c[si], r = res.crit[si];
      res.strength = { c: si, quote: r.quote,
        text: res.stuffed ? "You know some of the key words for this question." :
          r.status === "D" ? c.good : r.why === "pair" ? "You made a start on criterion " + (si + 1) +
          ": one of the two things it asks for is here." : r.why === "link" ? "Criterion " + (si + 1) +
          " has both of its parts here." : devStrength(c, r) };
    } else {
      res.strength = { c: -1, quote: quote(S[0] ? S[0].text : "", 18), text: "You made a start, and that is the hardest part." };
    }
    // one target, the highest priority first: a misconception, then a list of
    // key words, then copying the question, then the first criterion not met
    if (res.mis.length) {
      var m = res.mis[0];
      res.target = { type: "mis", m: m.m, text: ch.mis[m.m].fix, about: ch.mis[m.m].t, quote: quote(S[m.i].text) };
    } else if (res.stuffed) {
      res.target = { type: "stuffed", text: "Your answer lists key words. Pick one and write a full sentence that " +
        "explains what it does for this scenario, using because or so." };
    } else if (res.copied) {
      res.target = { type: "copied", text: "Most of your answer repeats the question. Put it in your own words: " +
        "what is your point, and why is it true here?" };
    } else {
      var t = -1;
      for (k = 0; k < res.crit.length; k++) if (res.crit[k].status !== "D") { t = k; break; }
      if (t >= 0) {
        var ct = ch.c[t], rt = res.crit[t];
        res.target = { type: "crit", c: t, text: rt.status === "Dev" ? devTarget(ct, rt) : ct.next, quote: rt.quote,
          status: rt.status, why: rt.why };
      } else {
        res.target = { type: "none", text: "All three criteria have evidence. Try the deeper question to push further." };
        res.complete = true;
      }
    }
    return res;
  }

  /* Which sentences of the revision are new or changed, by their index. */
  function changes(before, after) {
    var old = {};
    prep(before).forEach(function (s) { old[s.st.join(" ")] = 1; });
    var oldWords = {};
    stems(before).forEach(function (w) { oldWords[w] = (oldWords[w] || 0) + 1; });
    var out = [], added = 0;
    prep(after).forEach(function (s, i) {
      if (old[s.st.join(" ")]) return;
      var fresh = s.st.filter(function (w) { if (oldWords[w]) { oldWords[w]--; return false; } return true; }).length;
      if (fresh > 0) { out.push(i); added += fresh; }
    });
    return { idx: out, added: added };
  }

  /* Did the revision deal with the target it was set? Any change is not
     enough: the sentence that now meets the target must be one the student
     changed, or the misconception must be gone. */
  function improvement(ch, before, prev, after, picked, given) {
    var res = given || feedback(ch, after), ch2 = changes(before, after), t = prev && prev.target || { type: "none" };
    var out = { res: res, improved: false, partly: false, changed: ch2.idx, why: "" };
    if (norm(before) === norm(after)) { out.why = "same"; return out; }
    if (ch2.added < 3 && t.type !== "mis") { out.why = "tiny"; return out; }
    if (t.type === "mis") {
      var still = res.ai ? !!(res.target && res.target.type === "mis") :
        res.mis.some(function (m) { return m.m === t.m; });
      if (!still) {
        out.improved = true;
        out.partly = !ch2.idx.length;
        out.why = out.partly ? "removed" : "fixed";
      } else out.why = "still";
    } else if (t.type === "stuffed" || t.type === "copied") {
      var flag = t.type === "stuffed" ? res.stuffed : res.copied;
      var better = res.crit.some(function (r, k) { return RANK[r.status] > RANK[prev.crit[k].status] || r.status === "D"; });
      out.improved = !flag && better;
      out.why = out.improved ? "fixed" : "still";
    } else if (t.type === "crit") {
      // only a rise in the target criterion counts: other edits do not
      var was = RANK[prev.crit[t.c].status], now = RANK[res.crit[t.c].status];
      // naming the scenario with no idea in it is not progress on the target
      if (res.crit[t.c].status === "Dev" && res.crit[t.c].why === "scene") now = was;
      if (now > was && ch2.idx.length) {
        out.improved = true;
        out.partly = res.crit[t.c].status !== "D";
        out.why = out.partly ? "closer" : "fixed";
        out.quote = res.crit[t.c].quote;
      } else out.why = "still";
    } else {
      out.improved = ch2.idx.length > 0;
      out.why = "extra";
    }
    // the sentences the student says hold the improvement
    if (picked && picked.length) {
      out.pickedNew = picked.some(function (i) { return ch2.idx.indexOf(i) >= 0; });
      out.pickedEvidence = t.type === "crit" && picked.indexOf(res.crit[t.c].i) >= 0;
    }
    return out;
  }

  /* How strong each criterion's evidence is in one sentence, j, of an answer:
     the sentence alone and with each neighbour. Used to check the evidence a
     student points to in the guided self check. */
  function sentenceStatus(ch, text, k, j) {
    var S = prep(text), c = ch.c[k], best = "N";
    [[j, j + 1], [j - 1, j + 1]].forEach(function (w) {
      var win = S.slice(Math.max(w[0], 0), Math.min(w[1] + 1, S.length));
      if (!win.length) return;
      var r = judgeCrit(ch, c, win);
      if (RANK[r.status] > RANK[best]) best = r.status;
    });
    return best;
  }

  /* ---------------------------------------------------- progress and reports */
  var XP = { attempt: 10, improve: 15, skill: 20, reflect: 5, follow: 5, boss: 25, selfcheck: 5 };
  var BADGES = [
    { id: "explain", name: "Clear Explainer", wear: "scarf", hat: "a scarf" },
    { id: "compare", name: "Strong Comparer", wear: "shades", hat: "shades" },
    { id: "justify", name: "Convincing Justifier", wear: "wizard", hat: "a wizard hat" },
    { id: "fixer", name: "Feedback Fixer", wear: "party", hat: "a party hat" },
    { id: "boss", name: "Boss Beater", wear: "crown", hat: "a crown" }
  ];
  var LABELS = { D: "Demonstrated", Dev: "Developing", N: "Next step" };

  function totalsOf(all) {
    var xp = 0, count = { explain: 0, compare: 0, justify: 0, fixer: 0, boss: 0 };
    Object.keys((all && all.missions) || {}).forEach(function (k) {
      var m = all.missions[k];
      if (!m || !m.xp) return;
      Object.keys(m.xp).forEach(function (n) { if (m.xp[n] && XP[n]) xp += XP[n]; });
      if (m.xp.skill && count.hasOwnProperty(m.skill)) count[m.skill]++;
      if (m.xp.improve) count.fixer++;
      if (m.xp.boss) count.boss++;
    });
    return { xp: xp, count: count };
  }
  function day(ts) {
    try { return new Date(ts).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }); }
    catch (e) { return ""; }
  }
  /* A plain report a student can give a teacher: every answer, every
     revision, the feedback, the targets and anything still to do. */
  function reportText(missions) {
    var lines = ["Level Up Your Answer: report", "Made on " + day(Date.now()) + ". The feedback is practice feedback, " +
      "not a mark and not a judgement of mastery. Please check it.", ""];
    missions.forEach(function (pair) {
      var ch = pair[0] || {}, m = pair[1] || {};
      lines.push("Mission: " + (m.m || "") + (m.lesson ? " (" + m.lesson + ")" : ""));
      if (ch.q) lines.push("Question: " + (ch.cmd && ch.q.indexOf(ch.cmd) !== 0 ? ch.cmd + ": " : "") + ch.q);
      var cs = ch.c || [];
      if (cs.length) lines.push("Success criteria: " + cs.map(function (c, i) { return (i + 1) + ". " + c.t; }).join(" "));
      (m.rounds || []).forEach(function (r, i) {
        lines.push("");
        lines.push((i === 0 ? "First answer" : "Revision " + i) + " (" + (r.mode === "ai" ? "AI feedback, provisional" :
          "Pixel's self check") + "):");
        lines.push(r.text);
        if (r.res && r.res.crit) {
          lines.push("Criteria: " + r.res.crit.map(function (c, k) { return (k + 1) + " " + LABELS[c.status]; }).join(", "));
          if (r.res.strength) lines.push("Strength: " + r.res.strength.text + (r.res.strength.quote ? " \"" +
            r.res.strength.quote + "\"" : ""));
          if (r.res.target && r.res.target.type !== "none") lines.push("Target: " + r.res.target.text);
          if (r.res.target && r.res.target.type === "mis") lines.push("Possible misconception: " + r.res.target.about);
        }
        if (r.check) lines.push("Improvement check: " + (r.check.improved ? (r.check.partly ? "closer to the target" :
          "target met") : "target not met") + ".");
      });
      if (m.ev && m.ev.picks) {
        var AGREE = { agreed: "Pixel agreed", partly: "Pixel found only a start there",
          look: "Pixel found no evidence there", missed: "Pixel found evidence the student did not pick" };
        lines.push("");
        lines.push("The student's own evidence check: " + m.ev.picks.map(function (p, k) {
          return "criterion " + (k + 1) + ", " + (p < 0 ? "not yet" : "sentence " + (p + 1)) +
            (m.ev.agree && AGREE[m.ev.agree[k]] ? " (" + AGREE[m.ev.agree[k]] + ")" : "");
        }).join("; ") + ".");
      }
      if (m.xp && m.xp.skill) lines.push("Skill badge: earned (" + (m.skillBy === "ai" ? "AI checked" :
        "self checked") + "). Practice progress only.");
      var last = m.rounds && m.rounds[m.rounds.length - 1];
      if (last && last.res && last.res.target && last.res.target.type !== "none") lines.push("Still to do: " +
        last.res.target.text);
      if (m.reflect !== undefined && m.reflect !== null && ch.feat) lines.push("Useful feature of the model answer: " +
        (ch.feat[m.reflect] || ""));
      if (m.follow) { lines.push(""); lines.push("Deeper question answer:"); lines.push(m.follow); }
      if (m.boss && m.boss.rounds && m.boss.rounds.length) {
        var bl = m.boss.rounds[m.boss.rounds.length - 1];
        lines.push(""); lines.push("Boss challenge answer:"); lines.push(bl.text);
        if (bl.res) lines.push("Boss result (Pixel's self check): " + (bl.res.complete ? "all three criteria had " +
          "evidence" + (m.xp && m.xp.boss ? ", and the student's own evidence agreed" : "") : "target: " +
          bl.res.target.text) + ".");
      }
      if (m.review) lines.push("Teacher review requested on " + day(m.review) + ".");
      lines.push(""); lines.push("Teacher comment:"); lines.push(""); lines.push("________"); lines.push("");
    });
    return lines.join("\n");
  }
  function reportHTML(text) {
    var esc = function (t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); };
    return "<!doctype html><html lang=\"en-GB\"><head><meta charset=\"utf-8\"><title>Level Up report</title>" +
      "<style>body{font:16px/1.5 system-ui,sans-serif;max-width:46rem;margin:2rem auto;padding:0 1rem;color:#1f2937}" +
      "pre{white-space:pre-wrap;font:inherit}</style></head><body><pre>" + esc(text) + "</pre></body></html>";
  }

  /* Loading a downloaded save file: only well formed missions come in, and
     for each lesson the newer copy wins. Returns how many were taken. */
  function okMission(m) {
    if (!m || typeof m !== "object" || Array.isArray(m)) return false;
    if (m.rounds !== undefined && !Array.isArray(m.rounds)) return false;
    var rounds = m.rounds || [];
    if (["feedback", "improve", "done"].indexOf(m.stage) >= 0 && !rounds.length) return false;
    return rounds.every(function (r) {
      return r && typeof r.text === "string" && r.res && Array.isArray(r.res.crit) && r.res.crit.length === 3 &&
        r.res.crit.every(function (c) { return c && LABELS.hasOwnProperty(c.status); }) &&
        r.res.strength && typeof r.res.strength.text === "string" && r.res.target &&
        typeof r.res.target.text === "string";
    });
  }
  function mergeSave(all, j) {
    if (!j || j.app !== "mskprod-levelup" || !j.data || !j.data.missions || typeof j.data.missions !== "object")
      throw new Error("not a Level Up save file");
    var n = 0;
    Object.keys(j.data.missions).forEach(function (k) {
      if (!/^[a-z0-9\/-]{1,120}$/.test(k)) return;
      var a = all.missions[k], b = j.data.missions[k];
      if (!okMission(b)) return;
      if (!a || (+b.updated || 0) > (+a.updated || 0)) { all.missions[k] = b; n++; }
    });
    if (typeof j.data.wear === "string") all.wear = j.data.wear.slice(0, 20);
    return n;
  }
  function saveFile(all) { return JSON.stringify({ app: "mskprod-levelup", v: 1, saved: Date.now(), data: all }); }

  var ENGINE = { norm: norm, stem: stem, stems: stems, split: split, at: at, feedback: feedback,
                 improvement: improvement, changes: changes, sentenceStatus: sentenceStatus, RANK: RANK,
                 XP: XP, BADGES: BADGES, LABELS: LABELS, totals: totalsOf, report: reportText,
                 reportHTML: reportHTML, day: day, mergeSave: mergeSave, saveFile: saveFile };
  window.MskLevelUp = ENGINE;

  /* ================================================================ page */

  if (typeof document === "undefined" || !document.getElementById) return;
  var root = document.getElementById("level-up");
  var dataEl = document.getElementById("lu-data");
  if (!root || !dataEl) return;
  var CH;
  try { CH = JSON.parse(dataEl.textContent); } catch (e) { return; }
  boot(root, CH);

  function boot(root, CH) {
    var KEY = "levelup";
    var store = window.MskStore || {
      get: function (k, f) { try { var v = localStorage.getItem("mskprod:" + k); return v === null ? f : JSON.parse(v); } catch (e) { return f; } },
      set: function (k, v) { try { localStorage.setItem("mskprod:" + k, JSON.stringify(v)); } catch (e) {} },
      del: function (k) { try { localStorage.removeItem("mskprod:" + k); } catch (e) {} }
    };
    var LABEL = LABELS;
    var MAXLEN = 6000;
    var AI = root.getAttribute("data-lu-ai") || "";

    var out = root.querySelector("#lu-out");
    var answer = root.querySelector("#lu-answer");
    var plan = root.querySelector("#lu-plan");
    var sayEl = root.querySelector("#lu-say");
    var px = root.querySelector(".lu-coach .px");
    var savedEl = root.querySelector(".lu-saved");

    /* ------------------------------------------------------ AI service
       Only when the page names a feedback service (data-lu-ai). The service
       holds the teacher approved challenge itself, so only the lesson key and
       the student's own text are sent. Whatever comes back is checked here:
       three statuses, quotes that really are in the answer, short texts.
       Anything else, or no answer within 15 seconds, and Pixel's self check
       takes over. */
    function askAI(body) {
      if (!AI || !window.fetch) return Promise.resolve(null);
      var ctl = window.AbortController ? new AbortController() : null;
      var timer = setTimeout(function () { if (ctl) ctl.abort(); }, 15000);
      return fetch(AI, { method: "POST", headers: { "Content-Type": "application/json" }, credentials: "omit",
        body: JSON.stringify(body), signal: ctl ? ctl.signal : undefined })
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (j) { clearTimeout(timer); return checkAI(j, body.answer); },
              function () { clearTimeout(timer); return null; });
    }
    function inText(text, q) {
      return typeof q === "string" && q.trim() && norm(text).indexOf(norm(q)) >= 0 ? q.slice(0, 300) : "";
    }
    function checkAI(j, text) {
      if (!j || typeof j !== "object" || !Array.isArray(j.crit) || j.crit.length !== CH.c.length) return null;
      var S = split(text), crit = [], ok = true;
      j.crit.forEach(function (c) {
        if (!c || ["D", "Dev", "N"].indexOf(c.status) < 0) { ok = false; return; }
        var q = inText(text, c.quote), i = -1;
        if (c.status !== "N" && !q) { ok = false; return; }
        for (var n = 0; q && n < S.length; n++) if (norm(S[n]).indexOf(norm(q)) >= 0) { i = n; break; }
        crit.push({ status: c.status, i: i, quote: q, why: "" });
      });
      if (!ok) return null;
      var st = j.strength || {}, tg = j.target || {};
      if (typeof st.quote === "string" && st.quote.trim() && !inText(text, st.quote)) return null;
      var stext = typeof st.text === "string" ? st.text.slice(0, 400) : "";
      var ttext = typeof tg.text === "string" ? tg.text.slice(0, 400) : "";
      var complete = crit.every(function (c) { return c.status === "D"; });
      if (!stext || (!complete && !ttext)) return null;
      var tc = -1;
      for (var k = 0; k < crit.length; k++) if (crit[k].status !== "D") { tc = k; break; }
      if (typeof tg.c === "number" && tg.c >= 0 && tg.c < crit.length && tg.c === Math.floor(tg.c) &&
        crit[tg.c].status !== "D") tc = tg.c;
      return { ai: true, crit: crit, mis: [], stuffed: false, copied: false, complete: complete,
        strength: { c: -1, quote: inText(text, st.quote), text: stext },
        target: complete ? { type: "none", text: "All three criteria have evidence. Try the deeper question to push "
          + "further." } : { type: tg.type === "mis" ? "mis" : "crit", c: tc, text: ttext,
          about: typeof tg.about === "string" ? tg.about.slice(0, 200) : "", quote: "",
          status: tc >= 0 ? crit[tc].status : "N" } };
    }
    function busy(on) {
      Array.prototype.forEach.call(root.querySelectorAll('[data-lu-act="feedback"],[data-lu-act="check"]'),
        function (b) { b.disabled = on; });
      if (on) say("Reading your answer. This can take a few seconds.", "think");
    }

    /* --------------------------------------------------------- saving */
    function load() {
      var all = store.get(KEY, null);
      if (!all || typeof all !== "object" || !all.missions) all = { v: 1, missions: {}, wear: "" };
      return all;
    }
    var ALL = load();
    function mine() {
      var m = ALL.missions[CH.k];
      if (!m || typeof m !== "object") {
        m = ALL.missions[CH.k] = { m: CH.m, lesson: CH.lesson, url: CH.url, skill: CH.skill, stage: "write",
          plan: "", draft: "", rounds: [], fails: 0, xp: {}, started: Date.now(), updated: Date.now() };
      }
      if (!Array.isArray(m.rounds)) m.rounds = [];
      if (!m.xp || typeof m.xp !== "object") m.xp = {};
      return m;
    }
    var M = mine();
    var wearSet = false;
    function save() {
      M.updated = Date.now();
      // another tab may have saved other missions since this page opened:
      // keep what is stored for them, and change only this mission
      var fresh = store.get(KEY, null);
      if (fresh && typeof fresh === "object" && fresh.missions && typeof fresh.missions === "object") {
        Object.keys(ALL.missions).forEach(function (k) {
          if (k !== CH.k && !Object.prototype.hasOwnProperty.call(fresh.missions, k)) delete ALL.missions[k];
        });
        Object.keys(fresh.missions).forEach(function (k) { if (k !== CH.k) ALL.missions[k] = fresh.missions[k]; });
        if (!wearSet) ALL.wear = typeof fresh.wear === "string" ? fresh.wear : "";
      }
      ALL.missions[CH.k] = M;
      store.set(KEY, ALL);
      if (savedEl) { savedEl.textContent = "Saved on this device"; }
    }
    function totals() { return totalsOf(ALL); }
    function award(what) {
      if (M.xp[what]) return 0;
      M.xp[what] = Date.now();
      save();
      showXP();
      return XP[what];
    }

    /* ---------------------------------------------------------- Pixel */
    function pose(p) {
      if (!px) return;
      px.setAttribute("class", "px lu-px is-" + p + (wearing() ? " wear-" + wearing() : ""));
    }
    function wearing() {
      var w = ALL.wear || "";
      return unlocked().indexOf(w) >= 0 ? w : "";
    }
    function unlocked() {
      var t = totals().count, out2 = [];
      BADGES.forEach(function (b) { if (t[b.id] > 0) out2.push(b.wear); });
      return out2;
    }
    function say(text, p) {
      if (sayEl) sayEl.textContent = text;
      if (p) pose(p);
    }
    function showXP() {
      var t = totals();
      Array.prototype.forEach.call(root.querySelectorAll("[data-lu-xp]"), function (n) { n.textContent = String(t.xp); });
      var mx = 0;
      Object.keys(M.xp).forEach(function (n) { if (M.xp[n] && XP[n]) mx += XP[n]; });
      var me = root.querySelector("[data-lu-mxp]");
      if (me) me.textContent = String(mx);
    }

    /* ---------------------------------------------------------- steps */
    function steps(stage) {
      var order = ["read", "plan", "write", "feedback", "improve", "done"];
      var at2 = order.indexOf(stage);
      Array.prototype.forEach.call(root.querySelectorAll(".lu-steps [data-step]"), function (li) {
        var i = order.indexOf(li.getAttribute("data-step"));
        li.classList.toggle("is-done", i < at2 || stage === "done");
        li.classList.toggle("is-now", i === at2 && stage !== "done");
        var sr = li.querySelector(".sr-only");
        if (sr) sr.textContent = i < at2 || stage === "done" ? " (done)" : i === at2 ? " (now)" : "";
      });
    }

    /* --------------------------------------------------------- helpers */
    function el(tag, attrs, kids) {
      var n = document.createElement(tag);
      if (attrs) Object.keys(attrs).forEach(function (k) {
        if (k === "text") n.textContent = attrs[k];
        else if (attrs[k] !== null && attrs[k] !== undefined && attrs[k] !== false) n.setAttribute(k, attrs[k]);
      });
      (kids || []).forEach(function (c) { if (c) n.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
      return n;
    }
    var ICON = { D: "✓", Dev: "◐", N: "→" };
    function status(st) {
      return el("span", { class: "lu-st lu-st-" + st }, [el("span", { class: "lu-st-ico", "aria-hidden": "true", text: ICON[st] }), LABEL[st]]);
    }
    function btn(text, act, cls) { return el("button", { type: "button", class: "lu-btn " + (cls || ""), "data-lu-act": act, text: text }); }
    function focus(n) { if (n) { if (!n.hasAttribute("tabindex")) n.setAttribute("tabindex", "-1"); n.focus({ preventScroll: false }); } }
    function clip(s) { return String(s || "").slice(0, MAXLEN); }

    /* The answer as sentences the student can pick: which one holds the improvement? */
    function sentenceChips(text, changed) {
      var box = el("div", { class: "lu-chips", role: "group", "aria-label": "Your sentences: pick the ones that show your improvement" });
      split(text).forEach(function (s, i) {
        var b = el("button", { type: "button", class: "lu-chip" + (changed.indexOf(i) >= 0 ? " is-new" : ""),
          "aria-pressed": changed.indexOf(i) >= 0 ? "true" : "false", "data-i": String(i) },
          [changed.indexOf(i) >= 0 ? el("span", { class: "lu-chip-tag", text: "Changed" }) : null, s]);
        box.appendChild(b);
      });
      return box;
    }

    /* --------------------------------------------------------- feedback */
    function critList(res, ch) {
      var ul = el("ul", { class: "lu-crit-out" });
      ch.c.forEach(function (c, k) {
        var r = res.crit[k];
        var why = r.status === "D" ? "Pixel found evidence: " : r.status === "Dev" ? "Pixel found a start: " : "Pixel found no evidence yet.";
        var li = el("li", { class: "lu-crit-row is-" + r.status }, [
          status(r.status),
          el("span", { class: "lu-crit-txt" }, [el("b", { text: c.t }),
            el("span", { class: "lu-crit-why" }, [why, r.quote ? el("q", { text: r.quote }) : null])])
        ]);
        ul.appendChild(li);
      });
      return ul;
    }

    function feedbackCard(res, ch, title, hid, latest) {
      hid = hid || "lu-fb-h";
      var card = el("div", { class: "lu-fb" + (latest ? " is-latest" : ""), role: "group", "aria-labelledby": hid });
      card.appendChild(el("h3", { id: hid, class: "lu-fb-h", tabindex: "-1", text: title || "Pixel's feedback" }));
      card.appendChild(el("p", { class: "lu-mode" }, [el("b", { text: modeName(res) + ". " }), res.ai ?
        "This is practice feedback, not a mark. It can be wrong, so check it against the criteria yourself." :
        "This is practice feedback, not a mark. Pixel looks for evidence in your sentences and can miss things or be fooled, so check it yourself."]));
      var s = res.strength;
      card.appendChild(el("div", { class: "lu-fb-box lu-fb-good" }, [
        el("p", { class: "lu-fb-tag" }, [el("span", { "aria-hidden": "true", text: "★ " }), "Strength"]),
        el("p", { text: s.text }),
        s.quote ? el("blockquote", { class: "lu-quote" }, [el("p", { text: s.quote })]) : null
      ]));
      var t = res.target;
      if (t && t.type !== "none") {
        card.appendChild(el("div", { class: "lu-fb-box lu-fb-next" }, [
          el("p", { class: "lu-fb-tag" }, [el("span", { "aria-hidden": "true", text: "➜ " }), t.type === "mis" ? "Check this first" : "Your target"]),
          t.type === "mis" ? el("p", { class: "lu-fb-about", text: "Common mix up: " + t.about }) : null,
          t.quote && t.type === "mis" ? el("blockquote", { class: "lu-quote is-check" }, [el("p", { text: t.quote })]) : null,
          el("p", { class: "lu-fb-action", text: t.text })
        ]));
      } else {
        card.appendChild(el("div", { class: "lu-fb-box lu-fb-next is-all" }, [
          el("p", { class: "lu-fb-tag" }, [el("span", { "aria-hidden": "true", text: "✓ " }), "All three criteria"]),
          el("p", { text: t ? t.text : "" })]));
      }
      card.appendChild(el("h4", { class: "lu-sub", text: "The success criteria" }));
      card.appendChild(critList(res, ch));
      card.appendChild(el("p", { class: "lu-self" }, [el("b", { text: "Check it yourself: " }),
        "find the sentence in your answer that meets each criterion. If you cannot point to one, that criterion is your next step."]));
      return card;
    }

    function modeName(res) { return res && res.ai ? "AI feedback (provisional)" : "Pixel's self check"; }

    /* ------------------------------------------------------------ flow */
    function render() {
      out.textContent = "";
      var stage = M.stage || "write";
      if (answer) {
        answer.value = M.rounds.length ? M.rounds[0].text : (M.draft || "");
        answer.readOnly = !!M.rounds.length;
        answer.setAttribute("aria-readonly", M.rounds.length ? "true" : "false");
      }
      if (plan) plan.value = M.plan || "";
      var go = root.querySelector('[data-lu-act="feedback"]');
      if (go) go.hidden = !!M.rounds.length;
      steps(stage === "write" ? (M.plan ? "write" : "read") : stage);
      if (!M.rounds.length) { say(M.draft ? "Welcome back. Your answer is saved. Ask for feedback when you have finished thinking." :
        "Read the mission and the three success criteria. Plan if it helps, then write.", "wave"); showXP(); return; }
      var last = M.rounds[M.rounds.length - 1];
      var first = M.rounds[0];
      // the first answer's feedback stays in view all the way through
      out.appendChild(feedbackCard(first.res, CH, M.rounds.length > 1 ? "Feedback on your first answer" : "Pixel's feedback"));
      if (M.rounds.length > 1) {
        out.appendChild(roundsLog());
        out.appendChild(feedbackCard(last.res, CH, "Feedback on your latest answer", "lu-fb-h2", true));
      }
      if (stage === "done") { out.appendChild(donePanel()); }
      else if (stage === "improve") { out.appendChild(improvePanel(last)); }
      else {
        if (M.mode !== "ai") out.appendChild(evidenceBox(last));
        out.appendChild(nextPanel(last));
      }
      out.appendChild(teacherBox());
      showXP();
    }

    function roundsLog() {
      var box = el("div", { class: "lu-log" });
      box.appendChild(el("h3", { class: "lu-sub", text: "Your improvements" }));
      M.rounds.slice(1).forEach(function (r, n) {
        var good = r.check && r.check.improved;
        var item = el("div", { class: "lu-log-item " + (good ? "is-good" : "is-not") }, [
          el("p", { class: "lu-log-h" }, [el("b", { text: "Revision " + (n + 1) + ": " }),
            good ? (r.check.partly ? "Closer to the target" : "Target met") : "Target not met yet"]),
          el("p", { class: "lu-log-t" }, [el("span", { class: "sr-only", text: "The target was: " }), "Target: " + (r.target || "")]),
          markedText(r.text, r.check ? r.check.changed : []),
          el("p", { class: "lu-log-note", text: checkLine(r.check) })
        ]);
        box.appendChild(item);
      });
      return box;
    }

    function markedText(text, changed) {
      var p = el("p", { class: "lu-marked" });
      split(text).forEach(function (s, i) {
        if (i) p.appendChild(document.createTextNode(" "));
        if (changed && changed.indexOf(i) >= 0) p.appendChild(el("mark", { text: s }, []));
        else p.appendChild(document.createTextNode(s));
      });
      return p;
    }

    function checkLine(c) {
      if (!c) return "";
      return {
        same: "Nothing changed yet.",
        tiny: "Only a word or two changed. Add a sentence that does what the target asks.",
        still: "You changed your answer, but the target is still open.",
        elsewhere: "Your answer improved, but not in the sentences you changed. Look again at the target.",
        fixed: "You did exactly what the target asked.",
        removed: "You removed the mistake. Next time, replace it with the correct idea.",
        closer: "You are closer: the idea is there and needs one more step.",
        extra: "You added more to an answer that already met the criteria."
      }[c.why] || "";
    }

    /* After feedback: improve, or celebrate when the first answer met all three. */
    function nextPanel(last) {
      var box = el("div", { class: "lu-next" });
      if (last.res.complete) {
        if (M.mode !== "ai" && !M.xp.skill) box.appendChild(el("p", { class: "lu-lead", text: "Check your evidence above "
          + "to earn the " + skillName() + " badge, then finish the mission." }));
        box.appendChild(btn("Finish the mission", "done", "lu-go"));
        return box;
      }
      box.appendChild(el("p", { class: "lu-lead", text: "Now improve your answer. Keep the feedback in view and aim at the target." }));
      box.appendChild(el("div", { class: "lu-row" }, [btn("Improve my answer", "improve", "lu-go"), btn("Finish for now", "later", "lu-quiet")]));
      return box;
    }

    function improvePanel(last) {
      var box = el("div", { class: "lu-improve", role: "group", "aria-labelledby": "lu-imp-h" });
      box.appendChild(el("h3", { id: "lu-imp-h", class: "lu-sub", tabindex: "-1", text: "Improve your answer" }));
      var t = last.res.target;
      box.appendChild(el("div", { class: "lu-target-pin" }, [el("b", { text: "Your target: " }), t.text]));
      if (M.fails >= 2) box.appendChild(scaffoldBox());
      var id = "lu-rev";
      box.appendChild(el("label", { for: id, class: "lu-label", text: "Your improved answer" }));
      var ta = el("textarea", { id: id, class: "lu-area", rows: "9", spellcheck: "true",
        "aria-describedby": "lu-rev-help" });
      ta.value = M.draft2 !== undefined && M.draft2 !== null ? M.draft2 : last.text;
      box.appendChild(ta);
      box.appendChild(el("p", { id: "lu-rev-help", class: "lu-help-txt",
        text: "Edit your answer here. Your first answer and its feedback stay above." }));
      var pick = el("div", { class: "lu-pick" });
      box.appendChild(btn("Mark my improvement", "mark", "lu-go"));
      box.appendChild(pick);
      box.appendChild(el("div", { class: "lu-row" }, [btn("Finish for now", "later", "lu-quiet"),
        M.rounds.length >= 3 || M.fails >= 2 ? btn("End the mission here", "giveup", "lu-quiet") : null]));
      ta.addEventListener("input", function () { M.draft2 = clip(ta.value); save(); pick.textContent = ""; });
      return box;
    }

    function scaffoldBox() {
      var t = M.rounds[M.rounds.length - 1].res.target;
      var crit = t.type === "crit" ? CH.c[t.c] : null;
      var frame = CH.scaf || (crit ? frameFor(crit) : "");
      return el("div", { class: "lu-scaffold" }, [
        el("p", { class: "lu-fb-tag", text: "A smaller step" }),
        el("p", { text: "Try just this, then add it to your answer:" }),
        el("p", { class: "lu-frame", text: frame }),
        el("p", { class: "lu-help-txt", text: "Still stuck? That is fine. Download a report and ask your teacher, or look at the model answer below." })
      ]);
    }
    function frameFor(c) {
      return {
        point: "One thing that matters here is ...",
        explain: "This matters because ... which means ...",
        apply: "In this situation, ... so ...",
        compare: "... whereas ..., so ...",
        judge: "I recommend ... because ... This is better than ... because ...",
        balance: "One advantage is ... However, ..."
      }[c.kind] || "This is because ...";
    }

    function donePanel() {
      var box = el("div", { class: "lu-done", role: "group", "aria-labelledby": "lu-done-h" });
      var met = M.rounds[M.rounds.length - 1].res.complete;
      box.appendChild(el("h3", { id: "lu-done-h", class: "lu-sub", tabindex: "-1", text: met ? "Mission complete" : "Mission finished" }));
      var earned = el("ul", { class: "lu-earned" });
      if (M.xp.attempt) earned.appendChild(el("li", { text: "+" + XP.attempt + " XP for your first answer" }));
      if (M.xp.improve) earned.appendChild(el("li", { text: "+" + XP.improve + " XP and the Feedback Fixer badge for acting on feedback" }));
      if (M.xp.selfcheck) earned.appendChild(el("li", { text: "+" + XP.selfcheck + " XP for checking your own evidence" }));
      if (M.xp.skill) earned.appendChild(el("li", { text: "+" + XP.skill + " XP and the " + skillName() + " badge (" +
        (M.skillBy === "ai" ? "AI checked" : "self checked") + ")" }));
      var waiting = !M.xp.skill && met && M.mode !== "ai";
      if (!M.xp.skill) earned.appendChild(el("li", { text: waiting ? "The " + skillName() + " badge is waiting: point "
        + "to your evidence for each criterion below." : "The " + skillName() + " badge is waiting: it comes when all "
        + "three criteria have evidence. You can come back to this mission any time." }));
      box.appendChild(earned);
      box.appendChild(el("p", { class: "lu-help-txt", text: M.mode === "ai" ? "AI feedback can be wrong, so these "
        + "are practice badges, not a grade. Your teacher can confirm them." : "These are practice badges from a "
        + "self check: progress for taking part and checking your own work, not a grade and not a judgement of "
        + "mastery. Your teacher can confirm them." }));
      var ri = M.rounds.length - 1;
      if (waiting || (M.mode !== "ai" && met && M.ev && M.ev.r === ri)) box.appendChild(evidenceBox(M.rounds[ri]));
      box.appendChild(modelBox());
      box.appendChild(followBox());
      if (CH.boss) box.appendChild(bossBox());
      box.appendChild(wardrobe());
      box.appendChild(el("div", { class: "lu-row" }, [btn("Start this mission again", "reset", "lu-quiet")]));
      return box;
    }
    /* The guided self check: the student points to the sentence that shows
       each criterion, and Pixel says whether it found the same evidence. The
       same picker serves the mission and its boss challenge. */
    function verdict(ch, round, k, p) {
      var r = round.res.crit[k];
      if (p < 0) return r.status === "N" ? "agreed" : "missed";
      var st = sentenceStatus(ch, round.text, k, p);
      if (r.status === "D" && (p === r.i || st === "D")) return "agreed";
      if (st !== "N" || (r.status !== "N" && p === r.i)) return "partly";
      return "look";
    }
    function agreed(round, ev) {
      return !!ev && round.res.crit.every(function (r, k) {
        return r.status === "D" && ev.picks[k] >= 0 && ev.agree[k] === "agreed"; });
    }
    function evidenceAgreed() {
      var ri = M.rounds.length - 1;
      return !!M.ev && M.ev.r === ri && ri >= 0 && agreed(M.rounds[ri], M.ev);
    }
    function picker(ch, round, ev, pre, what, hTag, won) {
      var S = split(round.text);
      var box = el("div", { class: "lu-ev", role: "group", "aria-labelledby": pre + "-h" });
      box.appendChild(el(hTag, { id: pre + "-h", class: "lu-sub", tabindex: "-1", text: "Find your evidence" }));
      box.appendChild(el("p", { class: "lu-help-txt", text: "This is a self check. For each criterion, choose the "
        + "sentence in your answer that shows it. If none does, choose Not in my answer yet. Pixel then compares "
        + "your choice with its own." }));
      ch.c.forEach(function (c, k) {
        var fs = el("fieldset", { class: "lu-ev-q" });
        fs.appendChild(el("legend", { text: (k + 1) + ". " + c.t }));
        S.map(function (sent, j) { return [j, quote(sent, 16)]; }).concat([[-1, "Not in my answer yet"]])
          .forEach(function (o) {
            var id = pre + "-" + k + "-" + (o[0] < 0 ? "n" : o[0]);
            var r = el("input", { type: "radio", name: pre + "-" + k, id: id, value: String(o[0]) });
            if (ev && ev.picks[k] === o[0]) r.checked = true;
            fs.appendChild(el("div", { class: "lu-radio" + (o[0] < 0 ? " is-none" : "") }, [r,
              el("label", { for: id, text: o[1] })]));
          });
        box.appendChild(fs);
      });
      box.appendChild(btn("Check my evidence", what, "lu-go"));
      var o2 = el("div", { class: "lu-ev-out", "aria-live": "polite" });
      if (ev) o2.appendChild(evidenceRows(ch, round, ev, won));
      box.appendChild(o2);
      return box;
    }
    function evidenceRows(ch, round, ev, won) {
      var ICONS = { agreed: "✓", partly: "◐", look: "?", missed: "!" };
      var NAMES = { agreed: "Agreed", partly: "Partly", look: "Look again", missed: "Look again" };
      var ul = el("ul", { class: "lu-ev-res" });
      ch.c.forEach(function (c, k) {
        var v = ev.agree[k], p = ev.picks[k], r = round.res.crit[k], txt;
        if (v === "agreed") txt = p < 0 ? "It is not there yet. Your next step: " + c.next :
          "Pixel found evidence in that sentence too.";
        else if (v === "partly") txt = "That sentence makes a start. " + (c.dev || c.next);
        else if (v === "look") txt = "Pixel could not find this criterion in that sentence. Read the criterion again: "
          + "does the sentence really do it?";
        else txt = "You may have more than you think. Pixel found " + (r.status === "D" ? "evidence" : "a start") +
          (r.quote ? " in this sentence: \u201c" + r.quote + "\u201d " : ". ") + "Look again.";
        ul.appendChild(el("li", { class: "lu-ev-row is-" + v }, [
          el("span", { class: "lu-ev-ico", "aria-hidden": "true", text: ICONS[v] }),
          el("span", {}, [el("b", { text: (k + 1) + ". " + NAMES[v] + ": " }), txt])]));
      });
      var box = el("div", {}, [ul]);
      box.appendChild(el("p", { class: "lu-ev-sum", text: agreed(round, ev) ? "You and Pixel agree on all three "
        + "criteria. " + (won || "") : "Where you and Pixel disagree, read that criterion again. Anything not there "
        + "yet is your next step." }));
      return box;
    }
    function readPicks(ch, pre) {
      var picks = ch.c.map(function (c, k) {
        var r = root.querySelector('input[name="' + pre + "-" + k + '"]:checked');
        return r ? parseInt(r.value, 10) : null;
      });
      if (picks.some(function (p) { return p === null || isNaN(p); })) {
        say("Choose a sentence, or Not in my answer yet, for every criterion.", "think");
        return null;
      }
      return picks;
    }
    function evidenceBox(last) {
      var ri = M.rounds.length - 1;
      return picker(CH, last, M.ev && M.ev.r === ri ? M.ev : null, "lu-ev", "evidence", "h3",
        M.xp.skill ? "The " + skillName() + " badge is yours (self checked)." : "");
    }
    function checkEvidence() {
      var ri = M.rounds.length - 1, last = M.rounds[ri];
      var picks = readPicks(CH, "lu-ev");
      if (!last || !picks) return;
      M.ev = { r: ri, picks: picks, agree: picks.map(function (p, k) { return verdict(CH, last, k, p); }) };
      award("selfcheck");
      var badge = last.res.complete && evidenceAgreed() && !M.xp.skill;
      if (badge) { M.skillBy = "self"; award("skill"); }
      save();
      render();
      say(badge ? "You and Pixel agree: badge earned, self checked. Finish the mission when you are ready." :
        "Evidence checked. Use what you found to decide your next step.", badge ? "proud" : "happy");
      focus(root.querySelector("#lu-ev-h"));
    }

    function skillName() { for (var i = 0; i < BADGES.length; i++) if (BADGES[i].id === CH.skill) return BADGES[i].name; return ""; }

    /* The model answer: after a real attempt and a chance to improve. */
    function modelReady() {
      if (!M.rounds.length) return false;
      return M.rounds[0].res.complete || M.rounds.length >= 2 || M.fails >= 2 || M.stage === "done";
    }
    function modelBox() {
      var box = el("div", { class: "lu-model" });
      box.appendChild(el("h4", { class: "lu-sub", text: "The model answer" }));
      if (!modelReady()) {
        box.appendChild(el("p", { class: "lu-help-txt", text: "The model answer opens once you have tried an improvement." }));
        return box;
      }
      box.appendChild(el("blockquote", { class: "lu-model-txt" }, [el("p", { text: CH.model })]));
      var q = el("fieldset", { class: "lu-reflect" });
      q.appendChild(el("legend", { text: "Which feature of the model could you use next time? Pick one." }));
      CH.feat.forEach(function (f, i) {
        var id = "lu-feat-" + i;
        var r = el("input", { type: "radio", name: "lu-feat", id: id, value: String(i) });
        if (M.reflect === i) r.checked = true;
        q.appendChild(el("div", { class: "lu-radio" }, [r, el("label", { for: id, text: f })]));
      });
      box.appendChild(q);
      box.appendChild(el("p", { class: "lu-reflect-out", "aria-live": "polite", text: M.reflect !== undefined && M.reflect !== null ?
        "Good choice. Look for a chance to use it in your next answer." : "" }));
      var ideas = el("details", { class: "lu-ideas" }, [el("summary", { text: "Ideas a good answer can use, and other right answers" }),
        el("ul", {}, CH.ideas.map(function (x) { return el("li", { text: x }); }).concat(
          CH.alts.map(function (x) { return el("li", { text: "Also right: " + x }); })))]);
      box.appendChild(ideas);
      return box;
    }
    function followBox() {
      var box = el("div", { class: "lu-follow" });
      box.appendChild(el("h4", { class: "lu-sub", text: "Go deeper" }));
      box.appendChild(el("p", { class: "lu-q2", text: CH.follow }));
      box.appendChild(el("label", { for: "lu-follow", class: "lu-label", text: "Your answer to the deeper question (optional)" }));
      var ta = el("textarea", { id: "lu-follow", class: "lu-area", rows: "4" });
      ta.value = M.follow || "";
      box.appendChild(ta);
      box.appendChild(el("p", { class: "lu-help-txt", text: "Pixel does not check this one. Compare it with your notes, or show your teacher." }));
      ta.addEventListener("input", function () {
        M.follow = clip(ta.value);
        if (split(M.follow).length >= 2 && words(M.follow).length >= 12) award("follow");
        save();
      });
      return box;
    }

    /* ------------------------------------------------------------ boss */
    function bossBox() {
      var b = CH.boss, BM = M.boss || (M.boss = { rounds: [], stage: "write", draft: "" });
      var box = el("div", { class: "lu-boss", role: "group", "aria-labelledby": "lu-boss-h" });
      box.appendChild(el("p", { class: "lu-boss-tag", text: "Boss challenge" }));
      box.appendChild(el("h4", { id: "lu-boss-h", class: "lu-boss-h", text: b.m }));
      box.appendChild(el("p", { class: "lu-boss-lead", text: "Same ideas, somewhere new. No notes this time, unless you need the hints." }));
      box.appendChild(el("p", { class: "lu-scenario", text: b.s }));
      box.appendChild(el("p", { class: "lu-question" }, [el("span", { class: "lu-cmd", text: b.cmd }), " ", b.q]));
      box.appendChild(el("ol", { class: "lu-criteria" }, b.c.map(function (c) { return el("li", { text: c.t }); })));
      var hints = el("details", { class: "lu-hint" }, [el("summary", { text: "Hints (no penalty)" }),
        el("ul", {}, b.hints.map(function (h) { return el("li", { text: h }); }))]);
      box.appendChild(hints);
      box.appendChild(el("label", { for: "lu-boss-a", class: "lu-label", text: "Your answer to the boss challenge" }));
      var ta = el("textarea", { id: "lu-boss-a", class: "lu-area", rows: "7" });
      var lastB = BM.rounds[BM.rounds.length - 1];
      ta.value = lastB ? lastB.text : BM.draft || "";
      box.appendChild(ta);
      var res = el("div", { class: "lu-boss-out", "aria-live": "polite" });
      var go = btn(lastB ? "Check my improved answer" : "Get feedback", "boss", "lu-go");
      box.appendChild(go);
      box.appendChild(res);
      if (lastB) res.appendChild(bossResult(lastB, b));
      ta.addEventListener("input", function () { BM.draft = clip(ta.value); save(); });
      go.addEventListener("click", function () {
        var text = clip(ta.value);
        if (words(text).length < 3) { res.textContent = "Write your answer first."; return; }
        var r = feedback(b, text);
        var round = { text: text, at: Date.now(), res: slim(r) };
        if (BM.rounds.length) {
          var prev = BM.rounds[BM.rounds.length - 1];
          var chk = improvement(b, prev.text, prev.res, text);
          round.check = { improved: chk.improved, partly: chk.partly, why: chk.why, changed: chk.changed };
        }
        BM.rounds.push(round);
        if (BM.rounds.length > 6) BM.rounds.splice(1, BM.rounds.length - 6);
        BM.ev = null;
        if (r.complete && M.xp.boss) say("All three criteria again. You have already beaten this boss.", "proud");
        else if (r.complete) say("Pixel found all three criteria. Point to your own evidence to beat the boss.", "cheer");
        else say("Good effort. One target to go: have another go at the boss.", "think");
        save();
        res.textContent = "";
        res.appendChild(bossResult(round, b));
        go.textContent = "Check my improved answer";
        focus(res.querySelector("h5"));
      });
      return box;
    }
    function bossResult(round, b) {
      var r = round.res, box = el("div", { class: "lu-boss-fb" }), BM = M.boss || {};
      var ri = (BM.rounds || []).indexOf(round);
      box.appendChild(el("h5", { tabindex: "-1", text: r.complete ? (M.xp.boss ? "Boss beaten (self checked)" :
        "Pixel found all three criteria") : "Feedback on the boss challenge" }));
      box.appendChild(el("p", { class: "lu-mode" }, [el("b", { text: "Pixel's self check. " }), "Practice feedback, "
        + "not a mark: check it against the criteria yourself."]));
      box.appendChild(el("p", {}, [el("b", { text: "Strength: " }), r.strength.text, r.strength.quote ? el("q", { text: " " + r.strength.quote }) : null]));
      if (!r.complete) box.appendChild(el("p", {}, [el("b", { text: "Target: " }), r.target.text]));
      box.appendChild(critList(r, b));
      if (r.complete && ri >= 0) box.appendChild(picker(b, round, BM.ev && BM.ev.r === ri ? BM.ev : null, "lu-bev",
        "bossev", "h5", M.xp.boss ? "Boss beaten!" : ""));
      if (r.complete || (M.boss && M.boss.rounds.length >= 2)) {
        box.appendChild(el("details", { class: "lu-ideas" }, [el("summary", { text: "The boss model answer" }),
          el("p", { text: b.model })]));
      }
      return box;
    }

    function checkBossEvidence() {
      var b = CH.boss, BM = M.boss, ri = BM ? BM.rounds.length - 1 : -1, round = ri >= 0 ? BM.rounds[ri] : null;
      var picks = round ? readPicks(b, "lu-bev") : null;
      if (!picks) return;
      BM.ev = { r: ri, picks: picks, agree: picks.map(function (p, k) { return verdict(b, round, k, p); }) };
      var win = round.res.complete && agreed(round, BM.ev) && !M.xp.boss;
      if (win) { BM.stage = "done"; award("boss"); }
      save();
      var o = root.querySelector(".lu-boss-out");
      if (o) { o.textContent = ""; o.appendChild(bossResult(round, b)); }
      say(win ? "Boss beaten! You used the ideas somewhere new and found your own evidence." :
        "Evidence checked. Where you and Pixel disagree, look again.", win ? "proud" : "happy");
      focus(root.querySelector("#lu-bev-h"));
    }

    /* -------------------------------------------------------- wardrobe */
    function wardrobe() {
      var have = unlocked();
      var box = el("div", { class: "lu-wardrobe", role: "group", "aria-labelledby": "lu-ward-h" });
      box.appendChild(el("h4", { id: "lu-ward-h", class: "lu-sub", text: "Pixel's wardrobe" }));
      if (!have.length) {
        box.appendChild(el("p", { class: "lu-help-txt", text: "Earn a badge to unlock something for Pixel to wear." }));
        return box;
      }
      var row = el("div", { class: "lu-row" });
      row.appendChild(el("button", { type: "button", class: "lu-wear", "data-lu-wear": "", "aria-pressed": wearing() ? "false" : "true", text: "Nothing" }));
      BADGES.forEach(function (b) {
        if (have.indexOf(b.wear) < 0) return;
        row.appendChild(el("button", { type: "button", class: "lu-wear", "data-lu-wear": b.wear,
          "aria-pressed": wearing() === b.wear ? "true" : "false", text: b.hat.replace(/^an? /, "") + " (" + b.name + ")" }));
      });
      box.appendChild(row);
      return box;
    }

    /* ------------------------------------------------- teacher and saving */
    function teacherBox() {
      var box = el("div", { class: "lu-teacher" });
      box.appendChild(el("p", {}, [el("b", { text: "Not sure the feedback is right? " }),
        "Ask your teacher to look at your work. Download the report and send or show it to them."]));
      var snap = window.MskSnap ? el("button", { type: "button", class: "lu-btn lu-quiet snap-btn", "data-snap": "",
        "data-snap-own": "", "data-lu-act": "snap" }, [camera(), " Screenshot"]) : null;
      box.appendChild(el("div", { class: "lu-row" }, [snap, btn("Download a report for my teacher", "report", "lu-quiet"),
        btn("Copy the report", "copy", "lu-quiet")]));
      if (M.review) box.appendChild(el("p", { class: "lu-help-txt", text: "You asked for a teacher review on " + day(M.review) + "." }));
      return box;
    }
    function camera() {
      var svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
      svg.setAttribute("class", "icon");
      svg.setAttribute("aria-hidden", "true");
      svg.setAttribute("focusable", "false");
      var use = document.createElementNS("http://www.w3.org/2000/svg", "use");
      use.setAttribute("href", "#i-camera");
      svg.appendChild(use);
      return svg;
    }

    /* What a screenshot shows: the mission, the question and criteria, the
       student's latest answer and the feedback on it. Built out of sight,
       copied by static/js/snap.js, then taken away again. */
    function snapSheet() {
      var last = M.rounds[M.rounds.length - 1];
      var sheet = el("div", { class: "lu-snap", "aria-hidden": "true", inert: "" });
      sheet.style.width = Math.min(960, Math.max(320, root.getBoundingClientRect().width)) + "px";
      function copyOf(node) {
        if (!node) return null;
        var c = node.cloneNode(true);
        c.removeAttribute("id");
        Array.prototype.forEach.call(c.querySelectorAll("[id]"), function (n) {
          if (n.namespaceURI !== "http://www.w3.org/2000/svg") n.removeAttribute("id");
        });
        return c;
      }
      var head = copyOf(root.querySelector(".lu-head"));
      if (head) {
        var bubble = head.querySelector(".lu-bubble");
        if (bubble) bubble.remove();
        sheet.appendChild(head);
      }
      var body = el("div", { class: "lu-snap-body" });
      body.appendChild(copyOf(root.querySelector(".lu-mission")));
      body.appendChild(el("div", { class: "lu-snap-answer" }, [
        el("p", { class: "lu-snap-label", text: M.rounds.length > 1 ? "My improved answer" : "My answer" }),
        el("p", { class: "lu-snap-text", text: last.text })]));
      var cards = out.querySelectorAll(".lu-fb");
      if (cards.length) body.appendChild(copyOf(cards[cards.length - 1]));
      if (M.stage === "done") {
        var done = el("div", { class: "lu-done lu-snap-done" });
        var h = out.querySelector("#lu-done-h"), earned = out.querySelector(".lu-earned");
        if (h) done.appendChild(copyOf(h));
        if (earned) done.appendChild(copyOf(earned));
        body.appendChild(done);
      }
      sheet.appendChild(body);
      root.appendChild(sheet);
      return sheet;
    }

    function download(name, type, content) {
      try {
        var blob = new Blob([content], { type: type });
        var a = el("a", { href: URL.createObjectURL(blob), download: name });
        document.body.appendChild(a);
        a.click();
        setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
        return true;
      } catch (e) { return false; }
    }
    /* ------------------------------------------------------------ events */
    if (answer) answer.addEventListener("input", function () {
      if (M.rounds.length) return;
      M.draft = clip(answer.value);
      if (M.stage !== "write") M.stage = "write";
      save();
      steps("write");
    });
    if (plan) plan.addEventListener("input", function () { M.plan = clip(plan.value); save(); steps("write"); });
    var planBox = root.querySelector(".lu-plan");
    if (planBox) planBox.addEventListener("toggle", function () { if (planBox.open && !M.rounds.length) { steps("plan"); say("Jot your ideas in any order. Nobody marks your plan.", "think"); } });

    root.addEventListener("click", function (e) {
      var t = e.target.closest ? e.target.closest("[data-lu-act],[data-lu-start],[data-lu-wear],.lu-chip") : null;
      if (!t || !root.contains(t)) return;
      if (t.classList.contains("lu-chip")) {
        t.setAttribute("aria-pressed", t.getAttribute("aria-pressed") === "true" ? "false" : "true");
        return;
      }
      if (t.hasAttribute("data-lu-start")) { starter(t.getAttribute("data-lu-start")); return; }
      if (t.hasAttribute("data-lu-wear")) {
        ALL.wear = t.getAttribute("data-lu-wear");
        wearSet = true;
        save();
        Array.prototype.forEach.call(root.querySelectorAll("[data-lu-wear]"), function (b) {
          b.setAttribute("aria-pressed", b === t ? "true" : "false");
        });
        pose("happy");
        return;
      }
      act(t.getAttribute("data-lu-act"), t);
    });
    root.addEventListener("change", function (e) {
      if (e.target && e.target.name === "lu-feat") {
        M.reflect = parseInt(e.target.value, 10);
        award("reflect");
        save();
        var o = root.querySelector(".lu-reflect-out");
        if (o) o.textContent = "Good choice. Look for a chance to use it in your next answer.";
      }
    });

    function starter(text) {
      var ta = M.stage === "improve" ? root.querySelector("#lu-rev") : answer;
      if (!ta || ta.readOnly) return;
      var v = ta.value;
      ta.value = v + (v && !/\s$/.test(v) ? " " : "") + text + " ";
      ta.dispatchEvent(new Event("input", { bubbles: true }));
      ta.focus();
      try { ta.setSelectionRange(ta.value.length, ta.value.length); } catch (e) {}
    }

    function slim(r) {
      // what is worth keeping of a feedback result
      return { crit: r.crit.map(function (c) { return { status: c.status, i: c.i, quote: c.quote, why: c.why }; }), mis: r.mis,
        stuffed: r.stuffed, copied: r.copied, complete: r.complete, strength: r.strength, target: r.target, ai: !!r.ai };
    }

    function act(what, t) {
      if (what === "feedback") return getFeedback();
      if (what === "improve") { M.stage = "improve"; save(); render(); say("Change your answer to hit the target. Then show me which sentence you improved.", "think"); focus(root.querySelector("#lu-imp-h")); return; }
      if (what === "mark") return markImprovement();
      if (what === "check") return checkImprovement();
      if (what === "later") { save(); say("Saved. Come back any time: your answer and feedback will be here.", "wave"); return; }
      if (what === "done" || what === "giveup") {
        M.stage = "done";
        if (M.rounds[M.rounds.length - 1].res.complete && (M.mode === "ai" || evidenceAgreed())) award("skill");
        save(); render();
        say(M.xp.skill ? "Mission complete! Want to go deeper?" : "Mission saved. You can come back and level it up any time.", M.xp.skill ? "proud" : "happy");
        focus(root.querySelector("#lu-done-h"));
        return;
      }
      if (what === "reset") {
        if (!window.confirm("Start this mission again? Your answers and feedback for it will be cleared. XP you earned stays.")) return;
        var keep = M.xp;
        M = ALL.missions[CH.k] = null;
        M = mine();
        M.xp = keep;
        save(); render(); focus(answer);
        return;
      }
      if (what === "report") {
        M.review = Date.now(); save();
        var ok = download("level-up-report.html", "text/html", reportHTML(reportText([[CH, M]])));
        say(ok ? "Report downloaded. Show it to your teacher." : "Your browser blocked the download. Use Copy the report instead.", "happy");
        render();
        return;
      }
      if (what === "copy") {
        var txt = reportText([[CH, M]]);
        var done = function () { say("Report copied. Paste it into a message to your teacher.", "happy"); };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, function () { say("Copying did not work here. Use Download instead.", "think"); });
        else say("Copying is not available here. Use Download instead.", "think");
        return;
      }
      if (what === "evidence") return checkEvidence();
      if (what === "snap") {
        if (!window.MskSnap || !M.rounds.length) return;
        var sheet = snapSheet();
        window.MskSnap.run(t, sheet, { caption: "Level Up Your Answer: " + CH.m, name: "level-up-screenshot.png" })
          .then(function () { sheet.remove(); }, function () { sheet.remove(); });
        return;
      }
      if (what === "bossev") return checkBossEvidence();
      if (what === "export") return exportAll();
      if (what === "import") { var f = root.querySelector("#lu-import"); if (f) f.click(); return; }
      if (what === "clear") return clearAll();
    }

    function getFeedback() {
      var text = clip(answer.value);
      if (words(text).length < 3) {
        say("Write your answer first. Two or three sentences is a great start.", "think");
        focus(answer);
        return;
      }
      M.draft = text;
      remember();
      if (AI) {
        busy(true);
        askAI({ v: 1, key: CH.k, answer: text }).then(function (r) { busy(false); firstRound(text, r); });
      } else firstRound(text, null);
    }
    function firstRound(text, ai) {
      var r = ai || feedback(CH, text);
      M.mode = ai ? "ai" : "self";
      M.rounds = [{ text: text, at: Date.now(), res: slim(r), mode: M.mode }];
      M.stage = "feedback";
      M.ev = null;
      award("attempt");
      if (r.complete && M.mode === "ai") { M.skillBy = "ai"; award("skill"); }
      save();
      render();
      var fell = AI && !ai ? "AI feedback is not available right now, so this is Pixel's self check. " : "";
      say(fell + (r.complete ? (M.mode === "ai" ? "Every criterion has evidence. Finish the mission, then go deeper." :
        "Pixel found evidence for every criterion. Now point to your own evidence to check it.") :
        "One thing you did well, and one thing to work on next."), r.complete ? "cheer" : "happy");
      focus(root.querySelector("#lu-fb-h"));
    }
    /* What the report needs, kept with the mission in case the page changes. */
    function remember() {
      M.q = CH.q; M.cmd = CH.cmd; M.ct = CH.c.map(function (c) { return c.t; }); M.feat = CH.feat;
    }

    function markImprovement() {
      var ta = root.querySelector("#lu-rev");
      var pick = root.querySelector(".lu-pick");
      if (!ta || !pick) return;
      var last = M.rounds[M.rounds.length - 1];
      var text = clip(ta.value);
      var ch2 = changes(last.text, text);
      pick.textContent = "";
      if (norm(text) === norm(last.text)) {
        pick.appendChild(el("p", { class: "lu-warn", role: "status", text: "Nothing has changed yet. Edit your answer above first." }));
        return;
      }
      pick.appendChild(el("p", { class: "lu-lead", text: "Which sentence shows your improvement? Pixel has marked the sentences you changed. Press a sentence to choose it or unchoose it." }));
      pick.appendChild(sentenceChips(text, ch2.idx));
      pick.appendChild(btn("Check my improvement", "check", "lu-go"));
      focus(pick.querySelector(".lu-lead"));
    }

    function checkImprovement() {
      var ta = root.querySelector("#lu-rev");
      var last = M.rounds[M.rounds.length - 1];
      var text = clip(ta.value);
      var picked = Array.prototype.map.call(root.querySelectorAll('.lu-chip[aria-pressed="true"]'), function (b) {
        return parseInt(b.getAttribute("data-i"), 10);
      });
      if (!picked.length) {
        say("Choose at least one sentence that shows your improvement.", "think");
        return;
      }
      if (AI && M.mode === "ai") {
        busy(true);
        askAI({ v: 1, key: CH.k, answer: text, previous: last.text, target: last.res.target.text })
          .then(function (r) { busy(false); nextRound(last, text, picked, r); });
      } else nextRound(last, text, picked, null);
    }
    function nextRound(last, text, picked, ai) {
      var chk = improvement(CH, last.text, last.res, text, picked, ai || undefined);
      var mode = ai ? "ai" : "self";
      var round = { text: text, at: Date.now(), res: slim(chk.res), picked: picked, target: last.res.target.text,
        mode: mode, check: { improved: chk.improved, partly: chk.partly, why: chk.why, changed: chk.changed,
        pickedNew: chk.pickedNew } };
      M.rounds.push(round);
      if (M.rounds.length > 8) M.rounds.splice(1, M.rounds.length - 8);
      M.mode = mode;
      M.draft2 = null;
      M.ev = null;
      if (chk.improved && !chk.partly) award("improve");
      if (!chk.improved) M.fails = (M.fails || 0) + 1; else M.fails = 0;
      if (chk.res.complete && chk.improved) award("improve");
      if (chk.res.complete && mode === "ai") { M.skillBy = "ai"; award("skill"); M.stage = "done"; }
      else M.stage = "feedback";
      save();
      render();
      if (M.stage === "done") { say("You fixed the target and met all three criteria. That is how answers level up!", "proud"); focus(root.querySelector("#lu-done-h")); }
      else if (chk.res.complete) { say("Target met, and Pixel found evidence for every criterion. Now point to your own evidence to check it.", "cheer"); focus(root.querySelector("#lu-ev-h")); }
      else if (chk.improved) { say(chk.partly ? "You are getting closer. One more step on the same target." : "Target met! Here is your next one.", "cheer"); focus(root.querySelector("#lu-fb-h2")); }
      else { say(M.fails >= 2 ? "Let's take a smaller step together. There is one waiting when you improve again." : "Not yet. Read the target again, then try once more.", "think"); focus(root.querySelector("#lu-fb-h2")); }
    }

    /* --------------------------------------------- export, import, clear */
    function exportAll() {
      save();
      var ok = download("level-up-my-work.json", "application/json", saveFile(ALL));
      say(ok ? "Downloaded. Keep the file to load your work on another device." : "Your browser blocked the download.", "happy");
    }
    var imp = root.querySelector("#lu-import");
    if (imp) imp.addEventListener("change", function () {
      var f = imp.files && imp.files[0];
      if (!f) return;
      var rd = new FileReader();
      rd.onload = function () {
        try {
          var j = JSON.parse(rd.result);
          ALL = load();
          mergeSave(ALL, j);
          store.set(KEY, ALL);
          M = mine();
          render();
          say("Your saved work is loaded.", "cheer");
        } catch (e) { say("That file is not a Level Up save file.", "think"); }
        imp.value = "";
      };
      rd.readAsText(f);
    });
    function clearAll() {
      if (!window.confirm("Clear all your Level Up work in this browser? Download it first if you want to keep it.")) return;
      ALL = { v: 1, missions: {}, wear: "" };
      store.set(KEY, ALL);
      M = mine();
      render();
      say("Cleared. A fresh start.", "wave");
    }

    // XP and badges earned in another tab count here too
    window.addEventListener("storage", function (e) {
      if (e.key !== "mskprod:" + KEY) return;
      var fresh = store.get(KEY, null);
      if (!fresh || typeof fresh !== "object" || !fresh.missions) return;
      Object.keys(fresh.missions).forEach(function (k) { if (k !== CH.k) ALL.missions[k] = fresh.missions[k]; });
      showXP();
    });

    render();
    pose("wave");
  }
})();
