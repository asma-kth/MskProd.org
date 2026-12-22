/* MskProd Computing - knowledge quiz engine and exam-style auto marker. */
(function () {
  "use strict";
  var store = window.MskStore || { get: function (k, f) { return f; }, set: function () {} };

  /* =====================================================================
     PART 1 - multiple choice knowledge check
     ===================================================================== */
  function updateScore(quiz) {
    var qs = quiz.querySelectorAll(".q");
    var answered = 0, right = 0;
    qs.forEach(function (q) {
      if (q.getAttribute("data-answered") === "1") {
        answered++;
        if (q.getAttribute("data-correct") === "1") right++;
      }
    });
    var total = qs.length;
    var pct = total ? Math.round((right / total) * 100) : 0;
    var scoreEl = quiz.querySelector("[data-score]");
    var barEl = quiz.querySelector(".scorebar i");
    var counter = quiz.querySelector("[data-counter]");
    if (counter) counter.textContent = answered + " of " + total + " answered";
    if (scoreEl) scoreEl.innerHTML = 'Score <span class="pct">' + right + " / " + total + "</span>";
    if (barEl) barEl.style.width = (total ? (right / total) * 100 : 0) + "%";

    if (answered === total && total > 0) {
      var done = quiz.querySelector("[data-quiz-done]");
      if (done && !done.getAttribute("data-shown")) {
        done.setAttribute("data-shown", "1");
        done.classList.add("show");
        done.className = "q-feedback show " + (pct >= 80 ? "good" : pct >= 50 ? "" : "bad");
        var msg;
        if (pct === 100) msg = "Full marks: move on to the exam questions below.";
        else if (pct >= 80) msg = "Strong work: read the explanations you missed, then try the exam questions below.";
        else if (pct >= 50) msg = "A solid start: reread the parts you got wrong and retake this quiz tomorrow.";
        else msg = "Reread the explanation and the key terms, then retake this quiz tomorrow.";
        done.innerHTML = "<b>" + right + " out of " + total + " (" + pct + " per cent)</b>" + msg;
        var key = quiz.getAttribute("data-quiz-id");
        if (key) {
          var rec = store.get("quiz", {});
          // b keeps the best percentage ever scored, so retaking a quiz for
          // practice can never take back a pass (the AI certificate reads it).
          var prev = rec[key], prevBest = prev ? (prev.b != null ? prev.b : (prev.t ? Math.round(100 * prev.s / prev.t) : 0)) : 0;
          rec[key] = { s: right, t: total, d: Date.now(), b: Math.max(pct, prevBest) };
          store.set("quiz", rec);
        }
        if (window.MskCat) {
          if (pct === 100) window.MskCat.say("Full marks: try the exam questions next.", "Pixel says");
          else if (pct >= 80) window.MskCat.say("Nice, " + right + " out of " + total + ": read the ones you missed carefully.", "Pixel says");
          else window.MskCat.say("Do not worry: getting it wrong now beats getting it wrong in the exam.", "Pixel says");
        }
      }
    }
  }

  function handleOption(opt) {
    var q = opt.closest(".q");
    if (!q || q.getAttribute("data-answered") === "1") return;
    var quiz = q.closest(".quiz");
    q.setAttribute("data-answered", "1");
    var correct = opt.getAttribute("data-correct") === "1";
    q.setAttribute("data-correct", correct ? "1" : "0");

    q.querySelectorAll(".opt").forEach(function (o) {
      o.classList.add("is-locked");
      o.querySelector("input").disabled = true;
      if (o.getAttribute("data-correct") === "1") o.classList.add("is-right");
      else if (o === opt) o.classList.add("is-wrong");
    });

    var fb = q.querySelector(".q-feedback");
    if (fb) {
      fb.className = "q-feedback show " + (correct ? "good" : "bad");
      fb.innerHTML = "<b>" + (correct ? "Correct" : "Not quite") + "</b>" + (fb.getAttribute("data-explain") || "");
    }
    updateScore(quiz);
  }

  document.addEventListener("click", function (e) {
    var opt = e.target.closest && e.target.closest(".opt");
    if (opt) handleOption(opt);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Enter" && e.key !== " ") return;
    var opt = document.activeElement && document.activeElement.closest && document.activeElement.closest(".opt");
    if (opt) { e.preventDefault(); handleOption(opt); }
  });

  document.querySelectorAll("[data-quiz-reset]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var quiz = btn.closest(".quiz");
      quiz.querySelectorAll(".q").forEach(function (q) {
        q.removeAttribute("data-answered"); q.removeAttribute("data-correct");
        q.querySelectorAll(".opt").forEach(function (o) {
          o.classList.remove("is-right", "is-wrong", "is-picked", "is-locked");
          o.querySelector("input").disabled = false; o.querySelector("input").checked = false;
        });
        var fb = q.querySelector(".q-feedback"); if (fb) fb.className = "q-feedback";
      });
      var done = quiz.querySelector("[data-quiz-done]");
      if (done) { done.className = "q-feedback"; done.removeAttribute("data-shown"); done.innerHTML = ""; }
      updateScore(quiz);
      quiz.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });

  document.querySelectorAll("[data-quiz-shuffle]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var quiz = btn.closest(".quiz");
      quiz.querySelectorAll(".q-opts").forEach(function (list) {
        var kids = Array.prototype.slice.call(list.children);
        for (var i = kids.length - 1; i > 0; i--) {
          var j = Math.floor(Math.random() * (i + 1));
          list.appendChild(kids[j]); kids.splice(j, 1);
        }
        Array.prototype.slice.call(list.children).forEach(function (o, i) {
          var m = o.querySelector(".mark"); if (m) m.textContent = "ABCDEFGH"[i];
        });
      });
      if (btn.getAttribute("data-quiz-shuffle") !== "quiet") {
        var r = quiz.querySelector("[data-quiz-reset]"); if (r) r.click();
      }
    });
  });

  document.querySelectorAll(".quiz").forEach(updateScore);

  /* =====================================================================
     PART 2 - exam-style auto marker

     Written answers are marked against the mark scheme attached to each
     question. Every mark point carries a list of acceptable phrasings, and a
     point is awarded when the answer says one of them. The marker reads an
     answer as a sequence of words, numbers and operators, and keeps their
     meaning:

       Words meet across plurals and common endings (store, stores, stored,
       storing). A negative word (not, never, cannot, without) only ever
       matches another negative word, so "notes" is never read as "not".
       Numbers keep their value and units stay beside them: 4,000 and 4000
       are the same number, four is 4, 1.5 is not 1 and 5, and x * 2 is not
       x + 2. A phrasing with a number or an operator must appear in its own
       order with nothing between its parts but a little word or two ("the
       output is 6"), so a list of numbers, such as the list after a sort
       pass, must appear in exactly that order, and "4 bits" is not found in
       "4 or 8 bits".
       The words of any other phrasing must appear close together in one
       sentence (at most five other words among them), in any order, so
       "stores data" also finds "data is stored"; a negative word in a
       phrasing must still come first.
       A phrasing the answer denies ("never performs arithmetic") earns
       nothing, unless the mark point itself puts it in the negative ("no
       repeating groups").
       Words copied from the question earn nothing: a phrasing only counts
       when it is not part of a longer run copied from the question, so a
       short answer may still use the question's own words. A question that
       asks for words from its brief ("Identify two constraints, from the
       brief") may be answered by quoting the brief, but an answer pasted
       from most of it earns nothing.
       Each mark needs its own evidence: a word in the answer can earn one
       mark point only, and a point that asks for a second, different example
       needs a different example in another part of the answer.
       A blank answer, or one that only says the student does not know,
       earns nothing.

     A phrasing can also be a structured check, named by a keyword. Parts
     are separated by " & " (or " ~ " for a pair), and alternatives within a
     part by " / ":
       pair: nibble ~ 4 bits / four bits
           the value belongs to this thing: of everything the question's pair
           checks name, the nearest to the value, in its sentence, is this one
       all: sample rate & bit depth & duration / length
           every part in one sentence, as in a formula
       seq: fetch & decode & execute
           the parts in this order

     The full mark scheme and a model answer are always revealed afterwards,
     and the student can set their own mark, because a real examiner rewards
     correct wording the list has not anticipated. On an extended answer the
     machine mark is provisional: it finds the points, but it cannot judge
     how well they are reasoned.

     mskbuild/marker.py is this marker in Python, used at build time and kept
     line for line in step with it; tools/check_marking.mjs proves the two
     agree on every question.

     Closed questions are marked exactly: tick boxes, a tick per row of a
     table, answer boxes, and programs, which are run against the mark scheme
     by mskbuild/codemark.py under Pyodide.
     ===================================================================== */

  var SYNONYMS = {
    "cpu": ["processor", "central processing unit"],
    "processor": ["cpu", "central processing unit"],
    "ram": ["main memory", "primary memory", "random access memory"],
    "rom": ["read only memory"],
    "hdd": ["hard disk", "hard disk drive", "magnetic hard drive"],
    "ssd": ["solid state drive", "solid state"],
    "os": ["operating system"],
    "gui": ["graphical user interface"],
    "url": ["web address"],
    "ip": ["internet protocol"],
    "lan": ["local area network"],
    "wan": ["wide area network"],
    "isp": ["internet service provider"],
    "alu": ["arithmetic logic unit"],
    "cu": ["control unit"],
    "mar": ["memory address register"],
    "mdr": ["memory data register"],
    "pc": ["program counter"],
    "dbms": ["database management system"],
    "sql": ["structured query language"],
    "ide": ["integrated development environment"],
    "nea": ["non exam assessment", "coursework"],
    "loop": ["iteration", "repeat", "repetition"],
    "iteration": ["loop", "repeat", "repetition"],
    "selection": ["if statement", "condition", "conditional"],
    "quicker": ["faster", "quick", "fast", "speed"],
    "faster": ["quicker", "quick", "fast", "speed"]
  };
  function words(list) { return new Set(list.split(" ")); }
  // Negative words, written without apostrophes. Each only ever matches itself.
  var NEGATORS = words("not no never cant dont doesnt didnt isnt arent wasnt werent wont wouldnt shouldnt couldnt " +
    "mustnt hasnt havent hadnt without neither nor none nothing non");
  // Words that end the reach of a negative word.
  var CLAUSE = words("and but however although though whereas while whilst because so which instead rather unlike");
  // Words that start a new part of an answer, as in a list of examples.
  var LISTWORD = words("or also plus then another other firstly secondly thirdly finally second third");
  // An answer made only of these says nothing.
  var FILLER = words("i im ive id do dont did didnt not know no idea sure unsure idk dunno pass sorry cant cannot " +
    "remember forgot forget um umm erm er uh hmm maybe skip the an a answer is it this that have has havent clue " +
    "honestly really just guess yes yeah nope any question of to what how why me my am was learn learnt learned " +
    "understand get ok okay help unknown n na x");
  // Words too common to show an answer was copied from the question.
  var STOP = words("the a an of to in on at by for with from and or is are was were be been it its this that these " +
    "those as which what why how when where who does do can could will would should may might your you their they " +
    "them there has have had each any all some one two three if then than so into onto about such use used using " +
    "therefore thus hence");
  // Number words read as numbers, so "four bits" is "4 bits".
  var NUMBER_WORDS = { two: "2", three: "3", four: "4", five: "5", six: "6", seven: "7", eight: "8", nine: "9",
    ten: "10", eleven: "11", twelve: "12", thirteen: "13", fourteen: "14", fifteen: "15", sixteen: "16",
    seventeen: "17", eighteen: "18", nineteen: "19", twenty: "20", thirty: "30", forty: "40", fifty: "50",
    sixty: "60", seventy: "70", eighty: "80", ninety: "90", hundred: "100", thousand: "1000" };
  var STRUCTURED = /^(pair|all|seq):/;
  var TOKEN = /[0-9]+(?:\.[0-9]+)?|[a-z][a-z0-9]*(?:'[a-z]+)?|==|!=|<=|>=|\/\/|\*\*|->|<>|[+\-*\/%^=<>]|[.!?;\n]|[,:()\[\]{}"]/g;
  var ENDS = words(". ! ? ;");
  // How many other words may sit among the words of a phrasing.
  var SPAN = 5;
  var MAX_OCCURRENCES = 8, MAX_STEPS = 20000;

  /* A word's base form, so that plurals and common endings meet. */
  function undouble(b) { return /(bb|gg|mm|nn|pp|rr|tt)$/.test(b) ? b.slice(0, -1) : b; }
  function number(w) {
    // 4,000 is joined before this, and 1.50 is 1.5. Leading zeros stay, because
    // 00101100 is an 8 bit pattern and a phone number keeps its first 0.
    var parts = w.split("."), frac = parts.length > 1 ? parts[1].replace(/0+$/, "") : "";
    return frac ? parts[0] + "." + frac : parts[0];
  }
  /* American spellings read as British, so "color" meets "colour", "analyze"
     meets "analyse" and "fiber" meets "fibre". mskbuild/marker.py has the same
     list. Both the answer and the mark scheme pass through it. */
  var SPELL_WORDS = { gray: "grey", grays: "greys", judgment: "judgement", judgments: "judgements",
    acknowledgment: "acknowledgement", artifact: "artefact", artifacts: "artefacts", enroll: "enrol",
    enrolls: "enrols", enrollment: "enrolment", fulfill: "fulfil", fulfills: "fulfils", fulfillment: "fulfilment",
    installment: "instalment", skillful: "skilful", cypher: "cipher", cyphers: "ciphers", programme: "program",
    programmes: "programs", practise: "practice", practised: "practiced", practising: "practicing",
    practises: "practices", aging: "ageing", mold: "mould", molds: "moulds", meter: "metre", meters: "metres",
    maneuver: "manoeuvre", skeptical: "sceptical" };
  var SPELL = [
    [/^(.{2,})iz(e|es|ed|ing|er|ers|ation|ations|able)$/, function (m, a, b) { return a + "is" + b; }],
    [/^(.{2,})yz(e|es|ed|ing|er|ers)$/, function (m, a, b) { return a + "ys" + b; }],
    [/^(colo|behavio|favo|hono|labo|neighbo|flavo|humo|rumo|harbo|armo|vapo|endeavo|odo|vigo|rigo|savo)r(s|ed|ing|ful|ite|ites|able|al|ist|ists|hood|hoods|less)?$/,
      function (m, a, b) { return a + "ur" + (b || ""); }],
    [/^(cent|fib|lit|theat|calib|spect|somb|meag|sab|lust)er(s|ed|ing)?$/,
      function (m, a, b) { return a + (b === "s" ? "res" : b === "ed" ? "red" : b === "ing" ? "ring" : "re"); }],
    [/^(licen|defen|offen|preten)s(e|es|ed|ing)$/, function (m, a, b) { return a + "c" + b; }],
    [/^(analo|catalo|dialo|monolo|epilo)g(s)?$/, function (m, a, b) { return a + "gue" + (b || ""); }],
    [/^(trave|mode|labe|cance|signa|leve|tota|fue|channe|tunne|marsha|dia|equa|pane|jewe|counse|quarre)l(ed|ing|er|ers)$/,
      function (m, a, b) { return a + "ll" + b; }]
  ];
  function spell(w) {
    if (Object.prototype.hasOwnProperty.call(SPELL_WORDS, w)) return SPELL_WORDS[w];
    for (var i = 0; i < SPELL.length; i++) if (SPELL[i][0].test(w)) return w.replace(SPELL[i][0], SPELL[i][1]);
    return w;
  }
  function canon(w) {
    if (/^[0-9]/.test(w)) return number(w);
    if (Object.prototype.hasOwnProperty.call(NUMBER_WORDS, w)) return NUMBER_WORDS[w];
    if (!/^[a-z]/.test(w)) return w;
    w = spell(w.replace(/'s$/, ""));
    if (NEGATORS.has(w.replace(/'/g, "")) || w.length <= 3) return w;
    var b = w;
    if (/ies$/.test(b) && b.length > 4) b = b.slice(0, -3) + "y";
    else if (/ied$/.test(b) && b.length > 4) b = b.slice(0, -3) + "y";
    else if (/(ss|x|z|ch|sh)es$/.test(b)) b = b.slice(0, -2);
    else if (/s$/.test(b) && !/(ss|us|is)$/.test(b)) b = b.slice(0, -1);
    else if (/ing$/.test(b) && b.length > 5) b = undouble(b.slice(0, -3));
    else if (/ed$/.test(b) && b.length > 4) b = undouble(b.slice(0, -2));
    // minimisation meets minimise, validation validate, reliability reliable
    if (/i[sz]ation$/.test(b) && b.length > 8) b = b.slice(0, -5);
    else if (/ation$/.test(b) && b.length > 7) b = b.slice(0, -3);
    else if (/[ai]bility$/.test(b)) b = b.slice(0, -5) + "le";
    if (/e$/.test(b) && b.length > 3) b = b.slice(0, -1);
    return b;
  }

  /* An answer as a list of words, numbers and operators. Each knows its
     sentence, its part (split by commas, brackets and list words), its
     clause (where a negative word stops reaching) and its label (split by
     colons, as in "Pass 2: 4, 6, 8"). */
  function tokens(text) {
    var s = String(text || "").toLowerCase()
      .replace(/\r\n?/g, "\n").replace(/[\t\f\v\u00a0\u2000-\u200b\u202f\u205f\u3000]/g, " ")
      .replace(/[\u2018\u2019`]/g, "'").replace(/[\u201c\u201d]/g, '"')
      .replace(/\u00d7/g, " * ").replace(/\u00f7/g, " / ").replace(/\u2260/g, " != ")
      .replace(/\u2264/g, " <= ").replace(/\u2265/g, " >= ").replace(/\u2212/g, "-").replace(/[\u2013\u2014]/g, " , ")
      .replace(/\u00ac/g, " not ").replace(/\u2227/g, " and ").replace(/\u2228/g, " or ").replace(/\u2295/g, " xor ")
      // powers and Big O, however they are typed: n squared, O(n log n), n factorial
      .replace(/\u00b2/g, " squared ").replace(/\u00b3/g, " cubed ").replace(/\u207f/g, "^n")
      .replace(/\bn ?\^ ?2\b/g, "n squared").replace(/\bo ?\( ?n2 ?\)/g, "o(n squared)")
      .replace(/\bn!(?!=)/g, "n factorial").replace(/\bnlog/g, "n log").replace(/\blogn\b/g, "log n")
      .replace(/\bper ?cent\b/g, " % ")
      .replace(/_/g, " ")
      .replace(/([0-9]),(?=[0-9]{3}(?![0-9]))/g, "$1")
      .replace(/([0-9])x(?=[0-9])/g, "$1 x ")
      .replace(/([a-z0-9])-(?=[a-z])/g, "$1 ")
      // one spelling for words written joined, dashed or apart: e-waste, Wi-Fi, pseudo-code
      .replace(/\be ?waste\b/g, "electronic waste").replace(/\b(wi|pseudo) (fi|code)\b/g, "$1$2")
      .replace(/\be (books?|learning)\b/g, "e$1").replace(/\b(co|pre|auto|under|look) (processor|empt|complet|represented|alike)/g, "$1$2")
      .replace(/\bre (run|runs|running|save|saving|read|create|created|creates|use|uses|used|test|testing|tests|insert|process|processing|enter|identif[a-z]*)\b/g, "re$1");
    s = s.replace(/\.(?![0-9])/g, function (m, i) { var c = s.charAt(i + 1); return c === "" || c === " " || c === "\n" ? " . " : " "; });
    var out = [], sen = 0, seg = 0, cl = 0, co = 0, m;
    TOKEN.lastIndex = 0;
    while ((m = TOKEN.exec(s))) {
      var t = m[0];
      if (ENDS.has(t) || t === "\n") { sen += 1; seg += 1; cl += 1; continue; }
      // Brackets also stay as tokens, because grouping carries meaning: a or (b and c).
      if (/^[,:()\[\]{}"]$/.test(t)) { seg += 1; cl += 1; if (t === ":") co += 1; if (t !== "(" && t !== ")") continue; }
      if (CLAUSE.has(t)) { seg += 1; cl += 1; }
      else if (LISTWORD.has(t)) seg += 1;
      var n = t.replace(/'/g, "");
      if (n === "cannot") n = "cant";
      var c = canon(t);
      out.push({ raw: t, n: n, c: c, neg: NEGATORS.has(n), num: /^[0-9]/.test(c), op: !/^[a-z0-9]/.test(t),
                 sen: sen, seg: seg, cl: cl, co: co });
    }
    /* x beside a number multiplies ("24 x 2000", "x 3000"), as do times and by
       between two numbers ("2000 by 1500"). */
    out.forEach(function (tk, i) {
      var before = out[i - 1], after = out[i + 1];
      var nb = !!before && before.num && before.seg === tk.seg, na = !!after && after.num && after.seg === tk.seg;
      var x = tk.n === "x" && (nb || na) && (nb || !before || before.seg !== tk.seg) && (na || !after || after.seg !== tk.seg);
      if (x || ((tk.n === "times" || tk.n === "by") && nb && na)) { tk.c = "*"; tk.op = true; }
    });
    return out;
  }
  /* Negative words meet each other (not, never, cannot, without) and nothing else. */
  function same(a, p) {
    if (a.neg || p.neg) return a.neg && p.neg;
    // "the" in a phrasing also finds "a" and "an": "into the function" finds "into a function"
    return a.c === p.c || (p.c === "the" && (a.c === "a" || a.c === "an"));
  }
  function nonAnswer(A) {
    return A.every(function (t) { return t.op || FILLER.has(t.n); });
  }

  /* Where a phrasing appears: each place is the positions of its words. */
  function place(A, pos) {
    pos = pos.slice().sort(function (x, y) { return x - y; });
    return { pos: pos, s: pos[0], e: pos[pos.length - 1], seg: A[pos[0]].seg,
             v: pos.map(function (i) { return A[i].c; }).join(" ") };
  }
  /* Where a phrasing appears: word for word or, for a phrasing of several
     words, all of them close together in one sentence. Their order may change
     ("stores data", "data is stored") unless the phrasing has a negative word,
     which must come first. A phrasing with a number or an operator keeps its
     order with at most two little words between its parts, so "4 bits" is not
     found in "4 or 8 bits", and keeps its breaks, so "2 4 6 8" is not found
     in "pass 2: 4, 6, 8". */
  function found(A, P) {
    var out = [], n = P.length, i, k;
    if (!n) return out;
    var numeric = P.some(function (p) { return p.num || p.op; });
    function breaks(pos) {
      for (var j = 1; j < pos.length; j++) if (A[pos[j]].co - A[pos[0]].co !== P[j].co - P[0].co) return false;
      return true;
    }
    for (i = 0; i + n <= A.length; i++) {
      var ok = true;
      for (k = 0; k < n && ok; k++) ok = same(A[i + k], P[k]);
      if (ok) {
        var run = [];
        for (k = 0; k < n; k++) run.push(i + k);
        if (!numeric || breaks(run)) out.push(place(A, run));
      }
    }
    if (n === 1 || out.length) return out;
    if (numeric) {
      /* in order, with at most two little words between ("output is 6") */
      for (i = 0; i < A.length; i++) {
        if (!same(A[i], P[0])) continue;
        var seq = [i], at2 = i;
        for (k = 1; k < n; k++) {
          var y = at2 + 1;
          while (y < A.length && y <= at2 + 3 && A[y].sen === A[i].sen && !same(A[y], P[k]) &&
                 !A[y].num && !A[y].op && STOP.has(A[y].n)) y++;
          if (y < A.length && y <= at2 + 3 && A[y].sen === A[i].sen && same(A[y], P[k])) { seq.push(y); at2 = y; } else break;
        }
        if (seq.length === n && breaks(seq)) out.push(place(A, seq));
      }
      return out;
    }
    var ordered = P.some(function (p) { return p.neg; });
    for (i = 0; i < A.length; i++) {
      if (ordered ? !same(A[i], P[0]) : !P.some(function (p) { return same(A[i], p); })) continue;
      var used = [], all = true, last = i - 1;
      for (k = 0; k < n && all; k++) {
        var at = -1;
        for (var x = ordered ? last + 1 : i; x < A.length && x < i + n + SPAN && A[x].sen === A[i].sen; x++) {
          if (used.indexOf(x) < 0 && same(A[x], P[k])) { at = x; break; }
        }
        if (at < 0) all = false; else { used.push(at); last = at; }
      }
      if (all) out.push(place(A, used));
    }
    return out;
  }
  /* "not only" and "not just" go on to agree. */
  function affirms(A, k) {
    var next = A[k + 1];
    return !!next && (next.n === "only" || next.n === "just");
  }
  /* A phrasing is denied by a negative word among its own words, or shortly
     before it in the same clause with at most two other content words between
     ("never performs arithmetic or logic"). */
  function denied(A, o) {
    var k, content = 0;
    for (k = o.s + 1; k < o.e; k++) if (A[k].neg && o.pos.indexOf(k) < 0 && !affirms(A, k)) return true;
    for (k = o.s - 1; k >= 0 && k >= o.s - 6; k--) {
      if (A[k].cl !== A[o.s].cl) return false;
      if (A[k].neg) return !affirms(A, k);
      if (!A[k].op && !STOP.has(A[k].n)) content += 1;
      if (content > 2) return false;
    }
    return false;
  }
  /* Copied from the question: the words around the phrasing were copied
     with it, and at least one of them is more than a common little word or
     a bracket or symbol. */
  function echoed(A, o, Q) {
    if (!Q.length) return false;
    var len = o.e - o.s + 1;
    for (var p = 0; p + len <= Q.length; p++) {
      var k, ok = true;
      for (k = 0; k < len && ok; k++) ok = same(A[o.s + k], Q[p + k]);
      if (!ok) continue;
      var extra = 0;
      for (k = 1; o.s - k >= 0 && p - k >= 0 && same(A[o.s - k], Q[p - k]); k++) if (!A[o.s - k].op && !STOP.has(A[o.s - k].n)) extra += 1;
      for (k = 1; o.e + k < A.length && p + len - 1 + k < Q.length && same(A[o.e + k], Q[p + len - 1 + k]); k++) {
        if (!A[o.e + k].op && !STOP.has(A[o.e + k].n)) extra += 1;
      }
      if (extra > 0) return true;
    }
    return false;
  }
  /* A phrasing the mark point itself puts in the negative ("1NF has no
     repeating groups") is expected with a negative word, so a negative word
     in the answer does not deny it. T is the mark scheme line. */
  function negatedIn(T, P) {
    return T.length > 0 && found(T, P).some(function (o) { return denied(T, o); });
  }
  /* Pasted from the brief: runs of four or more words copied from it cover
     at least half of the brief's own words. */
  function pasted(A, Q) {
    var covered = new Set(), i, p, k, x, content = 0, hit = 0;
    for (i = 0; i < A.length; i++) {
      for (p = 0; p < Q.length; p++) {
        for (k = 0; i + k < A.length && p + k < Q.length && same(A[i + k], Q[p + k]); k++);
        if (k >= 4) for (x = 0; x < k; x++) covered.add(p + x);
      }
    }
    Q.forEach(function (t, j) {
      if (t.op || STOP.has(t.n)) return;
      content += 1;
      if (covered.has(j)) hit += 1;
    });
    return content > 0 && hit * 2 >= content;
  }
  function plainFound(A, phrase, T) {
    var P = tokens(phrase), out = found(A, P);
    if (P.length === 1 && Object.prototype.hasOwnProperty.call(SYNONYMS, P[0].raw)) {
      SYNONYMS[P[0].raw].forEach(function (syn) { out = out.concat(found(A, tokens(syn))); });
    }
    var negative = P.some(function (p) { return p.neg; }) || (T ? negatedIn(T, P) : false);
    return negative ? out : out.filter(function (o) { return !denied(A, o); });
  }
  function alternatives(part) {
    return part.split(" / ").map(function (x) { return x.trim(); }).filter(Boolean);
  }
  function partFound(A, part) {
    var out = [];
    alternatives(part).forEach(function (alt) { out = out.concat(plainFound(A, alt)); });
    return out.sort(function (x, y) { return x.s - y.s || x.e - y.e; });
  }
  /* The things a question's pair checks name, so each value can be given to
     the nearest of them. */
  function pairSubjects(points) {
    var out = [];
    points.forEach(function (p) {
      p.forEach(function (ph) {
        var m = /^pair:(.*?)~/.exec(ph);
        if (m) alternatives(m[1]).forEach(function (s) { if (out.indexOf(s) < 0) out.push(s); });
      });
    });
    return out;
  }
  function structuredFound(A, phrase, subjects) {
    var kind = phrase.slice(0, phrase.indexOf(":")), body = phrase.slice(phrase.indexOf(":") + 1), out = [];
    if (kind === "pair") {
      var sides = body.split("~"), mine = alternatives(sides[0]);
      var mentions = [];
      subjects.forEach(function (s) {
        var own = mine.indexOf(s) > -1;
        plainFound(A, s).forEach(function (o) { mentions.push({ o: o, own: own }); });
      });
      mine.forEach(function (s) {
        if (subjects.indexOf(s) < 0) plainFound(A, s).forEach(function (o) { mentions.push({ o: o, own: true }); });
      });
      /* the value goes to the mention in its own clause, then the nearest,
         then the one before it */
      partFound(A, sides[1] || "").forEach(function (v) {
        // a lone number has no unit of its own, so "4 bytes" does not give a nibble 4 bits,
        // but "4 for a nibble" does
        var next = A[v.e + 1];
        if (v.pos.length === 1 && A[v.s].num && next && !next.op && !next.num && !STOP.has(next.n) && next.seg === A[v.s].seg) return;
        var best = null, bestKey = null;
        mentions.forEach(function (m) {
          var o = m.o;
          if (A[o.s].sen !== A[v.s].sen || (o.e >= v.s && o.s <= v.e)) return;
          var before = o.e < v.s, d = before ? v.s - o.e : o.s - v.e;
          var near = before ? A[o.e].cl === A[v.s].cl : A[o.s].cl === A[v.e].cl;
          var key = [near ? 0 : 1, d, before ? 0 : 1];
          if (!best || key[0] < bestKey[0] || (key[0] === bestKey[0] && (key[1] < bestKey[1] ||
              (key[1] === bestKey[1] && key[2] < bestKey[2])))) { best = m; bestKey = key; }
        });
        // the value is the evidence; the thing it belongs to stays free to earn its own mark
        if (best && best.own) out.push(place(A, v.pos));
      });
    } else {
      var parts = body.split(" & ").map(partFound.bind(null, A));
      if (parts.some(function (p) { return !p.length; })) return out;
      if (kind === "seq") {
        var pos = [], after = -1, ok = true;
        parts.forEach(function (list) {
          if (!ok) return;
          var o = list.filter(function (x) { return x.s > after; })[0];
          if (!o) { ok = false; return; }
          pos = pos.concat(o.pos); after = o.e;
        });
        if (ok) out.push(place(A, pos));
      } else {
        var sentences = [];
        parts[0].forEach(function (o) { var sn = A[o.s].sen; if (sentences.indexOf(sn) < 0) sentences.push(sn); });
        sentences.forEach(function (sn) {
          var pos2 = [], ok2 = true;
          parts.forEach(function (list) {
            var o2 = list.filter(function (x) { return A[x.s].sen === sn && x.pos.every(function (i) { return pos2.indexOf(i) < 0; }); })[0];
            if (o2) pos2 = pos2.concat(o2.pos); else ok2 = false;
          });
          if (ok2) out.push(place(A, pos2));
        });
      }
    }
    return out;
  }
  function pointFound(A, Q, phrases, subjects, T) {
    var out = [], seen = new Set();
    phrases.forEach(function (ph) {
      ph = String(ph);
      var list = STRUCTURED.test(ph) ? structuredFound(A, ph, subjects) : plainFound(A, ph, T);
      list.forEach(function (o) {
        var key = o.pos.join(",");
        if (seen.has(key) || echoed(A, o, Q)) return;
        seen.add(key);
        out.push(o);
      });
    });
    out.sort(function (x, y) { return x.s - y.s || x.e - y.e; });
    return out.slice(0, MAX_OCCURRENCES);
  }
  /* A point that asks for a second, different example. */
  var DIFFERENT = /\b(second|third|fourth|another|different|other|further|additional|distinct)\b/i;
  function phraseKey(ph) {
    ph = String(ph);
    return STRUCTURED.test(ph) ? ph : tokens(ph).map(function (t) { return t.c; }).join(" ");
  }
  /* Gives each point its own evidence, earning as many points as possible. */
  function assign(occ, dist, link) {
    var n = occ.length, pick = [], best = { k: -1, pick: [] }, steps = 0;
    function fits(i, o) {
      for (var j = 0; j < i; j++) {
        var q = pick[j];
        if (!q) continue;
        for (var x = 0; x < o.pos.length; x++) if (q.pos.indexOf(o.pos[x]) > -1) return false;
        if ((dist[i] || dist[j]) && link[i][j] && (q.v === o.v || q.seg === o.seg)) return false;
      }
      return true;
    }
    function go(i, k) {
      steps += 1;
      if (steps > MAX_STEPS || k + (n - i) <= best.k) return;
      if (i === n) { best.k = k; best.pick = pick.slice(); return; }
      for (var x = 0; x < occ[i].length; x++) {
        if (fits(i, occ[i][x])) {
          pick[i] = occ[i][x];
          go(i + 1, k + 1);
          pick[i] = null;
          if (best.k === n) return;
        }
      }
      pick[i] = null;
      go(i + 1, k);
    }
    go(0, 0);
    var out = [];
    for (var i = 0; i < n; i++) out.push(!!best.pick[i]);
    return out;
  }
  /* Which mark points an answer earns. points: each point's phrasings.
     opts.prompt: the question, so that copying it earns nothing.
     opts.texts: each point's mark scheme line, to find points that ask
     for a different example and phrasings the point puts in the negative.
     opts.quote: the answer is taken from the brief in the question, so it
     may quote it.
     opts.subjects: more things a value may belong to, beyond those the
     points' own pair checks name. Recall Lab uses it to read a wrong
     statement ("a nibble is 8 bits") against the right subject (a byte). */
  function markHits(text, points, opts) {
    opts = opts || {};
    var A = tokens(text);
    if (!A.length || nonAnswer(A)) return points.map(function () { return false; });
    var Q = opts.prompt ? tokens(opts.prompt) : [];
    if (opts.quote) {
      // the answer may quote the brief, but pasting it earns nothing
      if (pasted(A, Q)) return points.map(function () { return false; });
      Q = [];
    }
    var subjects = pairSubjects(points);
    (opts.subjects || []).forEach(function (x) { if (subjects.indexOf(x) < 0) subjects.push(x); });
    var texts = opts.texts || [];
    var occ = points.map(function (p, i) { return pointFound(A, Q, p, subjects, tokens(String(texts[i] || ""))); });
    var dist = points.map(function (p, i) { return DIFFERENT.test(String(texts[i] || "")); });
    var keys = points.map(function (p) { return p.map(phraseKey); });
    var link = points.map(function (p, i) {
      return points.map(function (q, j) { return i !== j && keys[i].some(function (k) { return keys[j].indexOf(k) > -1; }); });
    });
    return assign(occ, dist, link);
  }
  function parse(json, fallback) {
    try { return JSON.parse(json); } catch (e) { return fallback; }
  }

  /* ------------------------------------------------ written answers */
  /* An element's text with a space wherever one block ends and the next
     begins, so the words of two list items or paragraphs never run together:
     "board" and "explaining" stay two words. mskbuild/markcheck.py reads the
     question the same way (page_stem and page_lead), so the build proves the
     marking the page gives. */
  var BLOCK_TAG = /^(P|DIV|LI|UL|OL|PRE|TABLE|THEAD|TBODY|TR|TD|TH|BR|H[1-6]|FIGURE|FIGCAPTION|BLOCKQUOTE|DL|DT|DD)$/;
  function blockText(el) {
    var out = "";
    for (var n = el.firstChild; n; n = n.nextSibling) {
      if (n.nodeType === 3) out += n.nodeValue;
      else if (n.nodeType === 1) {
        var cls = typeof n.className === "string" ? n.className : "";
        out += BLOCK_TAG.test(n.tagName) || /(^|\s)examq-/.test(cls) ? " " + blockText(n) + " " : blockText(n);
      }
    }
    return out;
  }
  /* The question as the page prints it: its stem, after the context printed
     above it (its own lead, or the latest one since its section began). */
  function promptOf(examq) {
    var stem = examq.querySelector(".examq-head .stem"), text = stem ? blockText(stem) : "";
    for (var el = examq.previousElementSibling; el; el = el.previousElementSibling) {
      if (el.classList.contains("xq-lead")) { text = blockText(el) + " " + text; break; }
      if (el.classList.contains("xq-section")) break;
    }
    return text;
  }
  /* A mark scheme line's own words, without its tick. */
  function lineText(li) {
    var spans = li.querySelectorAll(":scope > span");
    return spans.length ? spans[spans.length - 1].textContent : li.textContent;
  }
  function markText(examq) {
    // The answer box is the one directly inside the question. A figure or a model
    // answer can hold Python blocks, and each of those has an editor textarea of
    // its own that comes earlier in the page and must not be marked instead.
    var ta = examq.querySelector(":scope > textarea");
    var lis = Array.prototype.slice.call(examq.querySelectorAll(".ms li"));
    var hits = markHits(ta.value, lis.map(function (li) { return parse(li.getAttribute("data-any") || "[]", []); }),
                        { prompt: promptOf(examq), texts: lis.map(lineText), quote: examq.hasAttribute("data-quote") });
    var awarded = 0;
    lis.forEach(function (li, i) {
      li.classList.toggle("hit", hits[i]);
      if (hits[i]) awarded++;
    });
    return { awarded: awarded, answered: !!ta.value.trim() };
  }

  /* ------------------------------------------------ tick boxes */
  function markChoice(examq) {
    var inputs = examq.querySelectorAll(".xq-opts input");
    var keys = examq.querySelectorAll('.xq-opts input[data-c="1"]');
    var ticked = 0, right = 0;
    inputs.forEach(function (inp) {
      if (inp.checked) { ticked++; if (inp.getAttribute("data-c") === "1") right++; }
    });
    var tooMany = ticked > keys.length;
    examq.querySelectorAll(".ms li:not(.xq-rule)").forEach(function (li, k) {
      li.classList.toggle("hit", !tooMany && !!(keys[k] && keys[k].checked));
    });
    var rule = examq.querySelector(".ms li.xq-rule");
    if (rule) rule.classList.toggle("broken", tooMany);
    inputs.forEach(function (inp) {
      var lab = inp.closest(".xq-opt");
      lab.classList.toggle("is-right", inp.getAttribute("data-c") === "1");
      lab.classList.toggle("is-wrong", inp.checked && inp.getAttribute("data-c") !== "1");
    });
    return { awarded: tooMany ? 0 : right, answered: ticked > 0 };
  }

  /* ------------------------------------------------ one tick per row */
  function markMatrix(examq) {
    var ok = [], answered = false;
    examq.querySelectorAll(".xq-matrix tbody tr").forEach(function (tr) {
      var picked = tr.querySelector("input:checked");
      if (picked) answered = true;
      ok.push(!!(picked && picked.getAttribute("data-c") === "1"));
      tr.querySelectorAll("input").forEach(function (inp) {
        var cell = inp.closest("td");
        cell.classList.toggle("is-right", inp.getAttribute("data-c") === "1");
        cell.classList.toggle("is-wrong", inp.checked && inp.getAttribute("data-c") !== "1");
      });
    });
    var awarded = 0;
    examq.querySelectorAll(".ms li[data-rows]").forEach(function (li) {
      var hit = parse(li.getAttribute("data-rows"), []).every(function (r) { return ok[r]; });
      li.classList.toggle("hit", hit);
      if (hit) awarded++;
    });
    return { awarded: awarded, answered: answered };
  }

  /* ------------------------------------------------ answer boxes */
  function plainAnswer(s) {
    return String(s || "").toLowerCase()
      .replace(/[‘’]/g, "'").replace(/[“”]/g, '"')
      .replace(/\s+/g, " ").trim()
      .replace(/^["']+|["']+$/g, "").replace(/\.$/, "").trim()
      .replace(/([a-z])[-\u2010-\u2015](?=[a-z]{2})/g, "$1 ").replace(/\be ?waste\b/g, "electronic waste")
      .replace(/^(the|a|an) /, "");
  }
  function blankRight(inp) {
    var raw = inp.value;
    if (!raw.trim()) return false;
    var accept = parse(inp.getAttribute("data-accept") || "[]", []);
    if (inp.getAttribute("data-numeric") === "1") {
      var m = String(raw).replace(/(\d),(?=\d{3}(\D|$))/g, "$1").match(/-?\d*\.?\d+(?:e[-+]?\d+)?/i);
      if (!m) return false;
      var x = parseFloat(m[0]);
      var tol = parseFloat(inp.getAttribute("data-tol") || "0");
      return accept.some(function (a) { return Math.abs(x - parseFloat(a)) <= tol + 1e-9; });
    }
    var given = plainAnswer(raw), squeezed = given.replace(/ /g, "");
    return accept.some(function (a) {
      var want = plainAnswer(a);
      return want === given || want.replace(/ /g, "") === squeezed;
    });
  }
  function markBlanks(examq) {
    var max = parseInt(examq.getAttribute("data-marks"), 10) || 1;
    var ok = [], answered = false;
    examq.querySelectorAll(".xq-blank").forEach(function (inp) {
      var right = blankRight(inp);
      if (inp.value.trim()) answered = true;
      ok[parseInt(inp.getAttribute("data-b"), 10)] = right;
      inp.classList.toggle("is-right", right);
      inp.classList.toggle("is-wrong", !right);
    });
    var finals = examq.querySelectorAll(".ms li[data-blanks]");
    var awarded = 0;
    finals.forEach(function (li) {
      var hit = parse(li.getAttribute("data-blanks"), []).every(function (b) { return ok[b]; });
      li.classList.toggle("hit", hit);
      if (hit) awarded++;
    });
    var working = examq.querySelector(".xq-working");
    if (working) {
      var methods = examq.querySelectorAll(".ms li[data-any]");
      if (finals.length && awarded === finals.length) {
        // a correct final answer earns full marks, as on the real mark scheme
        methods.forEach(function (li) { li.classList.add("hit"); });
        awarded = max;
      } else {
        var text = working.value, found = 0, list = Array.prototype.slice.call(methods);
        if (text.trim()) answered = true;
        var hits = markHits(text, list.map(function (li) { return parse(li.getAttribute("data-any") || "[]", []); }),
                            { prompt: promptOf(examq), texts: list.map(lineText) });
        list.forEach(function (li, i) {
          li.classList.toggle("hit", hits[i]);
          if (hits[i]) found++;
        });
        awarded = Math.min(max - 1, awarded + found);
      }
    }
    return { awarded: awarded, answered: answered };
  }

  /* ------------------------------------------------ programs */
  var cmReady = null;
  function codemark() {
    if (cmReady) return cmReady;
    if (!window.MskPython) return Promise.reject(new Error("no python"));
    var srcEl = document.getElementById("msk-codemark");
    cmReady = window.MskPython.boot(function () {}).then(function (py) {
      py.globals.set("__msk_cm_src", srcEl ? parse(srcEl.textContent, "") : "");
      /* SQL answers need sqlite3, built in to some Pyodide releases and a package in others. */
      var sqlite = document.querySelector('.xq-code[data-lang="sql"]') ?
        py.loadPackage("sqlite3").catch(function () {}) : Promise.resolve();
      py.runPython([
        "import sys, types",
        "__msk_codemark = types.ModuleType('mskcodemark')",
        "exec(__msk_cm_src, __msk_codemark.__dict__)",
        "sys.modules['mskcodemark'] = __msk_codemark"
      ].join("\n"));
      return sqlite.then(function () { return py; });
    });
    cmReady.catch(function () { cmReady = null; });
    return cmReady;
  }
  function markCode(examq) {
    var box = examq.querySelector(".xq-code");
    var src = box.querySelector(".xq-code-area").value;
    var starter = box.querySelector(".xq-starter").content.textContent;
    var checks = box.getAttribute("data-checks") || "[]";
    var files = box.getAttribute("data-files") || "{}";
    var lang = box.getAttribute("data-lang") || "python";
    var lis = examq.querySelectorAll(".ms li");
    var verdict = examq.querySelector("[data-verdict]");
    if (verdict) verdict.textContent = lang === "sql" ? "Running your SQL against the database." :
      examq.closest(".px-ex") ? "Running the tests." : "Running your program against the mark scheme.";
    return codemark().then(function (py) {
      py.globals.set("__msk_src", src);
      py.globals.set("__msk_checks", checks);
      py.globals.set("__msk_files", files);
      py.globals.set("__msk_lang", lang);
      py.globals.set("__msk_setup", box.getAttribute("data-setup") || "");
      var res = parse(py.runPython("__msk_codemark.mark_json(__msk_src, __msk_checks, __msk_files, __msk_lang, __msk_setup)"), []);
      var awarded = 0;
      lis.forEach(function (li, k) {
        var r = res[k] || [false, ""];
        li.classList.toggle("hit", !!r[0]);
        var why = li.querySelector(".xq-why");
        if (why) why.remove();
        if (!r[0] && r[1]) {
          why = document.createElement("span");
          why.className = "xq-why";
          why.textContent = "Not awarded: " + r[1] + ".";
          li.appendChild(why);
        }
        if (r[0]) awarded++;
      });
      return { awarded: awarded, answered: src.trim() !== starter.trim() };
    }, function () {
      lis.forEach(function (li) { li.classList.remove("hit"); });
      return { awarded: 0, answered: src.trim() !== starter.trim(), offline: true };
    });
  }

  var MARKERS = { text: markText, choice: markChoice, matrix: markMatrix, blanks: markBlanks, code: markCode };

  /* The Python practice pages check code against tests rather than award exam marks. */
  function practiceVerdict(res, max) {
    if (res.offline) return "Python could not load, so try again online.";
    if (!res.answered) return "Change the starter code first.";
    if (res.awarded >= max) return "All tests passed.";
    return res.awarded + " of " + max + " tests passed.";
  }

  function verdictFor(kind, res, max) {
    if (res.offline) return "Python could not load, so compare your program with the mark scheme.";
    if (!res.answered) return "Not answered.";
    if (res.awarded >= max) return "Full marks.";
    return res.awarded + " of " + max + " marks.";
  }

  function record(examq, awarded, max, self) {
    var key = examq.getAttribute("data-exam-id");
    if (!key) return;
    var rec = store.get("exam", {});
    rec[key] = { s: awarded, t: max, d: Date.now() };
    if (self) rec[key].self = 1;
    store.set("exam", rec);
  }

  /* Marks one question and shows its mark scheme. Always returns a promise,
     because a program has to be run before it can be marked. */
  function markOne(examq) {
    var kind = examq.getAttribute("data-kind") || "text";
    var max = parseInt(examq.getAttribute("data-marks"), 10) || 1;
    var result = examq.querySelector(".examq-result");
    result.classList.add("show");
    return Promise.resolve((MARKERS[kind] || markText)(examq)).then(function (res) {
      var awarded = Math.min(res.awarded, max);
      examq.setAttribute("data-awarded", String(awarded));
      var award = result.querySelector(".award");
      if (award) award.textContent = awarded + " / " + max;
      var verdict = result.querySelector("[data-verdict]");
      if (verdict) verdict.textContent = kind === "code" && examq.closest(".px-ex") ? practiceVerdict(res, max) : verdictFor(kind, res, max);
      var sel = result.querySelector("[data-self]");
      if (sel) {
        sel.innerHTML = "";
        for (var i = 0; i <= max; i++) {
          var o = document.createElement("option");
          o.value = String(i); o.textContent = i + " / " + max;
          if (i === awarded) o.selected = true;
          sel.appendChild(o);
        }
      }
      record(examq, awarded, max, false);
      return { awarded: awarded, max: max };
    });
  }

  function clearOne(examq) {
    examq.querySelectorAll(":scope > textarea, .xq-working, .xq-blank").forEach(function (t) {
      t.value = ""; t.classList.remove("is-right", "is-wrong");
    });
    examq.querySelectorAll(".xq-opts input, .xq-matrix input").forEach(function (inp) { inp.checked = false; });
    examq.querySelectorAll(".is-right, .is-wrong").forEach(function (n) { n.classList.remove("is-right", "is-wrong"); });
    var box = examq.querySelector(".xq-code");
    if (box) {
      box.querySelector(".xq-code-area").value = box.querySelector(".xq-starter").content.textContent;
      var out = box.querySelector(".xq-code-out"); out.hidden = true; out.querySelector("code").textContent = "";
    }
    examq.removeAttribute("data-awarded");
    examq.querySelector(".examq-result").classList.remove("show");
  }

  function totalOf(wrap) {
    var got = 0, tot = 0;
    wrap.querySelectorAll(".examq").forEach(function (q) {
      var max = parseInt(q.getAttribute("data-marks"), 10) || 1;
      tot += max;
      var sel = q.querySelector("[data-self]");
      var a = q.getAttribute("data-awarded");
      if (a !== null) got += sel && sel.value !== "" ? parseInt(sel.value, 10) : parseInt(a, 10);
    });
    return { got: got, tot: tot };
  }

  function showTotal(wrap) {
    var t = totalOf(wrap);
    var sum = wrap.querySelector("[data-exam-total]");
    var pc = t.tot ? Math.round((t.got / t.tot) * 100) : 0;
    if (sum) sum.innerHTML = 'Machine mark <span class="pct">' + t.got + " / " + t.tot + "</span> (" + pc + " per cent)";
    var bar = wrap.querySelector("[data-exam-bar]");
    if (bar) bar.style.width = pc + "%";
    document.dispatchEvent(new CustomEvent("msk:exam-total", { detail: t }));
    return t;
  }

  function markAll(wrap) {
    var qs = Array.prototype.slice.call(wrap.querySelectorAll(".examq"));
    // One at a time, so that programs are run in order and the page stays responsive.
    return qs.reduce(function (chain, q) {
      return chain.then(function () { return markOne(q); });
    }, Promise.resolve()).then(function () {
      var t = showTotal(wrap);
      if (window.MskCat && t.tot) {
        var p = Math.round((t.got / t.tot) * 100);
        if (p >= 80) window.MskCat.say("Top grade territory: keep checking against the model answers.", "Pixel says");
        else if (p >= 45) window.MskCat.say("Middle of the range: add one sentence per answer that says why.", "Pixel says");
        else window.MskCat.say("Read every mark scheme line you missed, then try again in a week.", "Pixel says");
      }
      return t;
    });
  }
  window.MskExam = { markAll: markAll, markOne: markOne, clearOne: clearOne };
  /* The same marker for the stretch tasks' written rounds: which of a list
     of mark points (each a list of phrasings) an answer earns. opts.prompt
     is the question and opts.texts the mark scheme lines, as for markHits.
     mskbuild/marker.py is this marker in Python, used at build time. */
  window.MskMarker = {
    hits: function (text, points, opts) { return markHits(text, points, opts); },
    tokens: tokens,
    subjects: function (points) { return pairSubjects(points); }
  };

  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-mark]");
    if (b) {
      var q = b.closest(".examq");
      markOne(q).then(function () { showTotal(q.closest("[data-exam-set]") || document); });
      return;
    }
    var r = e.target.closest && e.target.closest("[data-exam-reset]");
    if (r) {
      var eq = r.closest(".examq");
      clearOne(eq);
      var first = eq.querySelector(":scope > textarea, .xq-code-area, .xq-blank, input");
      if (first) first.focus();
      document.dispatchEvent(new CustomEvent("msk:exam-change"));
      return;
    }
    var all = e.target.closest && e.target.closest("[data-mark-all]");
    if (all) { markAll(all.closest("[data-exam-set]") || document); return; }

    var run = e.target.closest && e.target.closest("[data-code-run]");
    if (run) { runCode(run.closest(".xq-code"), run); return; }
    var back = e.target.closest && e.target.closest("[data-code-reset]");
    if (back) {
      var box = back.closest(".xq-code");
      box.querySelector(".xq-code-area").value = box.querySelector(".xq-starter").content.textContent;
      document.dispatchEvent(new CustomEvent("msk:exam-change"));
    }
  });

  /* A report link carries the page it came from, so the report names the
     exact paper or topic as well as the question. */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("[data-report]");
    if (a && a.href.indexOf("page=") < 0) a.href += "&page=" + encodeURIComponent(location.pathname);
  });

  function runCode(box, btn) {
    var out = box.querySelector(".xq-code-out"), code = out.querySelector("code");
    if (!window.MskPython) {
      out.hidden = false; code.textContent = "Python could not be loaded on this page.";
      return;
    }
    btn.disabled = true;
    out.hidden = false;
    out.classList.remove("is-error");
    code.textContent = "Starting Python.";
    var running;
    if (box.getAttribute("data-lang") === "sql") {
      running = codemark().then(function (py) {
        py.globals.set("__msk_src", box.querySelector(".xq-code-area").value);
        py.globals.set("__msk_setup", box.getAttribute("data-setup") || "");
        return parse(py.runPython("__msk_codemark.preview_json(__msk_src, __msk_setup)"), {});
      });
    } else {
      var feed = box.querySelector(".xq-code-in textarea").value.split("\n").filter(function (s, i, a) {
        return !(s === "" && i === a.length - 1);
      });
      running = window.MskPython.run(box.querySelector(".xq-code-area").value, feed,
                                     parse(box.getAttribute("data-files") || "{}", {}));
    }
    running.then(function (r) {
      code.textContent = r.output || (r.error ? "" : "The program ran without errors and printed nothing.");
      if (r.error) { code.textContent += (code.textContent ? "\n" : "") + r.error; out.classList.add("is-error"); }
      btn.disabled = false;
    }, function () {
      code.textContent = "Python could not be loaded, so the program cannot be run here.";
      btn.disabled = false;
    });
  }

  document.addEventListener("change", function (e) {
    var s = e.target.closest && e.target.closest("[data-self]");
    if (!s) return;
    var eq = s.closest(".examq");
    var award = eq.querySelector(".award");
    var max = parseInt(eq.getAttribute("data-marks"), 10) || 1;
    if (award) award.textContent = s.value + " / " + max;
    record(eq, parseInt(s.value, 10), max, true);
    showTotal(eq.closest("[data-exam-set]") || document);
  });

  /* keyboard shortcut: ctrl+enter marks the answer you are typing */
  document.addEventListener("keydown", function (e) {
    if (!(e.key === "Enter" && (e.ctrlKey || e.metaKey))) return;
    var eq = e.target.closest && e.target.closest(".examq");
    if (eq) { e.preventDefault(); markOne(eq).then(function () { showTotal(eq.closest("[data-exam-set]") || document); }); }
  });

  /* Tab in a code box indents instead of leaving the box, as an editor would. */
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Tab" || e.shiftKey || !e.target.classList || !e.target.classList.contains("xq-code-area")) return;
    e.preventDefault();
    var t = e.target, a = t.selectionStart, b = t.selectionEnd;
    t.value = t.value.slice(0, a) + "    " + t.value.slice(b);
    t.selectionStart = t.selectionEnd = a + 4;
  });

  /* =====================================================================
     PART 3 - sitting a paper

     The bar at the top of a paper counts down from the real time allowed.
     Answers are saved on this device as they are typed, so a reload loses
     nothing, and the clock keeps running across reloads too. When the time
     is up, or the student finishes early, every answer is locked and the
     whole paper is marked.
     ===================================================================== */
  var bar = document.querySelector("[data-paper-bar]");
  if (bar) sitPaper(bar);

  function sitPaper(bar) {
    var slug = bar.getAttribute("data-paper");
    var mins = parseInt(bar.getAttribute("data-minutes"), 10) || 60;
    var wrap = document.querySelector("[data-exam-set]");
    if (!wrap) return;
    var clock = bar.querySelector("[data-pb-clock]");
    var bStart = bar.querySelector("[data-pb-start]");
    var bPause = bar.querySelector("[data-pb-pause]");
    var bFinish = bar.querySelector("[data-pb-finish]");
    var bAgain = bar.querySelector("[data-pb-again]");
    var done = bar.querySelector("[data-pb-done]");
    var score = bar.querySelector("[data-pb-score]");
    var questions = Array.prototype.slice.call(wrap.querySelectorAll(".examq"));
    var tick = null;

    function all() { return store.get("papers", {}); }
    function mine() { return all()[slug] || { a: {}, t: { used: 0, from: 0 }, done: 0 }; }
    function save(rec) { var p = all(); p[slug] = rec; store.set("papers", p); }

    function stateOf(q) {
      var kind = q.getAttribute("data-kind");
      if (kind === "choice" || kind === "matrix") {
        return Array.prototype.map.call(q.querySelectorAll("input"), function (i) { return i.checked ? 1 : 0; }).join("");
      }
      if (kind === "blanks") {
        var v = Array.prototype.map.call(q.querySelectorAll(".xq-blank"), function (i) { return i.value; });
        var w = q.querySelector(".xq-working");
        return JSON.stringify({ b: v, w: w ? w.value : "" });
      }
      if (kind === "code") return q.querySelector(".xq-code-area").value;
      return q.querySelector(":scope > textarea").value;
    }
    function restore(q, v) {
      var kind = q.getAttribute("data-kind");
      if (v === undefined || v === null) return;
      if (kind === "choice" || kind === "matrix") {
        q.querySelectorAll("input").forEach(function (i, k) { i.checked = v.charAt(k) === "1"; });
      } else if (kind === "blanks") {
        var o = parse(v, { b: [], w: "" });
        q.querySelectorAll(".xq-blank").forEach(function (i, k) { i.value = o.b[k] || ""; });
        var w = q.querySelector(".xq-working"); if (w) w.value = o.w || "";
      } else if (kind === "code") {
        q.querySelector(".xq-code-area").value = v;
      } else {
        q.querySelector(":scope > textarea").value = v;
      }
    }
    function answered(q) {
      var kind = q.getAttribute("data-kind");
      if (kind === "choice" || kind === "matrix") return !!q.querySelector("input:checked");
      if (kind === "blanks") return Array.prototype.some.call(q.querySelectorAll(".xq-blank"), function (i) { return i.value.trim(); });
      if (kind === "code") return q.querySelector(".xq-code-area").value.trim() !== q.querySelector(".xq-starter").content.textContent.trim();
      return !!q.querySelector(":scope > textarea").value.trim();
    }

    var rec = mine();
    questions.forEach(function (q) { restore(q, rec.a[q.getAttribute("data-exam-id")]); });

    function countAnswered() {
      var n = questions.filter(answered).length;
      done.textContent = n + " of " + questions.length;
    }
    var saveTimer = null;
    function persist() {
      clearTimeout(saveTimer);
      saveTimer = setTimeout(function () {
        var r = mine();
        r.a = {};
        questions.forEach(function (q) { r.a[q.getAttribute("data-exam-id")] = stateOf(q); });
        save(r);
      }, 400);
      countAnswered();
    }
    wrap.addEventListener("input", persist);
    wrap.addEventListener("change", persist);
    document.addEventListener("msk:exam-change", persist);

    function left() {
      var r = mine(), used = r.t.used + (r.t.from ? (Date.now() - r.t.from) / 1000 : 0);
      return Math.max(0, mins * 60 - used);
    }
    function fmt(s) {
      s = Math.ceil(s);
      var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), x = s % 60;
      return (h ? h + ":" + (m < 10 ? "0" : "") : "") + m + ":" + (x < 10 ? "0" : "") + x;
    }
    function paint() {
      var l = left();
      clock.textContent = fmt(l);
      bar.classList.toggle("is-low", l > 0 && l <= 300);
      var r = mine();
      bStart.hidden = !!r.t.from || !!r.done;
      bStart.textContent = r.t.used ? "Resume" : "Start the exam";
      bPause.hidden = !r.t.from || !!r.done;
      bFinish.hidden = !!r.done;
      bAgain.hidden = !r.done;
      if (r.t.from && l <= 0) finish(true);
    }
    function run() {
      clearInterval(tick);
      tick = setInterval(paint, 500);
      paint();
    }
    function lock(on) {
      wrap.classList.toggle("is-locked", on);
      wrap.querySelectorAll("textarea, input, [data-mark], [data-exam-reset], [data-code-run], [data-code-reset]").forEach(function (n) {
        if (n.closest(".self-mark")) return;
        if (n.tagName === "TEXTAREA" && !n.closest(".xq-code-in")) n.readOnly = on;
        else n.disabled = on;
      });
    }
    function finish(timeUp) {
      var r = mine();
      if (r.done) return;
      if (r.t.from) { r.t.used += (Date.now() - r.t.from) / 1000; r.t.from = 0; }
      r.done = Date.now();
      save(r);
      clearInterval(tick);
      lock(true);
      bar.classList.add("is-done");
      score.textContent = "Marking";
      if (timeUp && window.MskCat) window.MskCat.say("Time is up. Pens down: the paper is locked and being marked, exactly as it would be collected in the exam hall.", "Pixel says");
      markAll(wrap).then(function (t) { showScore(t); });
      paint();
    }
    function showScore(t) {
      var pc = t.tot ? Math.round((t.got / t.tot) * 100) : 0;
      score.textContent = t.got + " / " + t.tot + " (" + pc + "%)";
    }
    document.addEventListener("msk:exam-total", function (e) {
      if (mine().done) showScore(e.detail);
    });

    bStart.addEventListener("click", function () {
      var r = mine();
      r.t.from = Date.now();
      save(r);
      run();
      var first = wrap.querySelector(".examq");
      if (first && !r.t.used) first.scrollIntoView({ behavior: "smooth", block: "start" });
    });
    bPause.addEventListener("click", function () {
      var r = mine();
      if (r.t.from) { r.t.used += (Date.now() - r.t.from) / 1000; r.t.from = 0; save(r); }
      clearInterval(tick);
      paint();
    });
    bFinish.addEventListener("click", function () {
      var unanswered = questions.length - questions.filter(answered).length;
      var msg = "Finish now and mark the whole paper?" + (unanswered ? " " + unanswered + " question" + (unanswered === 1 ? " is" : "s are") + " still unanswered." : "") + " Your answers will be locked.";
      if (window.confirm(msg)) finish(false);
    });
    bAgain.addEventListener("click", function () {
      if (!window.confirm("Clear every answer and the clock, and sit this paper again?")) return;
      var p = all(); delete p[slug]; store.set("papers", p);
      questions.forEach(clearOne);
      lock(false);
      bar.classList.remove("is-done", "is-low");
      score.textContent = "";
      showTotal(wrap);
      countAnswered();
      paint();
      window.scrollTo({ top: 0, behavior: "smooth" });
    });

    countAnswered();
    if (rec.done) {
      lock(true);
      bar.classList.add("is-done");
      markAll(wrap).then(function (t) { showScore(t); });
    }
    if (rec.t.from) run(); else paint();
  }
})();
