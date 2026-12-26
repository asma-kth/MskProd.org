/* Coding Lab: one step at a time beside a place to work.

   The page already holds every step, picture and list. This script shows them
   one at a time, and on a Python lab it runs the editor: the student types a
   program, runs it in the browser (static/js/lab-worker.js), and has it
   marked against the task's list. On a Scratch lab the work is done on the
   Scratch website, so the student ticks the list, and the Screenshot button
   asks the browser for a picture of the Scratch tab. Work and progress stay on
   this device, under mskprod:lab (what is done) and mskprod:lab:<lab> (the
   work itself).

   Nothing can be pasted into the editor or copied out of it, because the
   point of the lab is to do the typing. */
(function () {
  "use strict";
  var root = document.querySelector(".lab"), dataEl = document.getElementById("lab-data");
  if (!root || !dataEl) return;
  var store = window.MskStore, data = JSON.parse(dataEl.textContent), KEY = "lab:" + data.slug;
  var saved = store.get(KEY, null) || {};
  ["code", "page", "files", "ticks"].forEach(function (k) { saved[k] = saved[k] || {}; });
  var calm = window.matchMedia("(prefers-reduced-motion: reduce)");

  function $(sel, from) { return (from || root).querySelector(sel); }
  function $$(sel, from) { return Array.prototype.slice.call((from || root).querySelectorAll(sel)); }
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }
  function icon(name) { return '<svg class="icon" aria-hidden="true" focusable="false"><use href="#' + name + '"></use></svg>'; }
  function esc(s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function ticked(s) { return esc(s).replace(/`([^`]*)`/g, "<code>$1</code>"); }
  function save() { store.set(KEY, saved); }

  /* ------------------------------------------------------------- the guide */
  var tasks = $$(".lab-task"), links = $$(".lab-strip a"), now = 0, page = 0;
  var nav = el("div", "lab-nav");
  nav.innerHTML = '<button type="button" class="lab-back">' + icon("i-arrow-left") + ' <span>Back</span></button>' +
    '<ol class="lab-dots"></ol><button type="button" class="lab-next"><span>Next</span> ' + icon("i-arrow-right") + "</button>";
  var back = $(".lab-back", nav), next = $(".lab-next", nav), dots = $(".lab-dots", nav);

  function pages() { return $$(".lab-page", tasks[now]); }
  function done() {
    // work saved before a lab had this many tasks is shorter: the new ones are not done yet
    var mine = (store.get("lab", null) || {})[data.slug] || [];
    return tasks.map(function (t, i) { return mine[i] ? 1 : 0; });
  }
  function setDone(i, no) {
    var all = store.get("lab", null) || {}, mine = done();
    mine[i] = no ? 0 : 1;
    all[data.slug] = mine;
    store.set("lab", all);
    paintStrip();
  }
  function paintStrip() {
    var mine = done();
    links.forEach(function (a, i) {
      a.classList.toggle("is-done", !!mine[i]);
      if (i === now) a.setAttribute("aria-current", "step"); else a.removeAttribute("aria-current");
      var n = $(".lab-n", a);
      n.innerHTML = mine[i] ? icon("i-check") : String(i + 1);
      var w = $(".sr-only", a);
      if (mine[i] && !w) a.appendChild(el("span", "sr-only", "done"));
      if (!mine[i] && w) w.remove();
    });
  }
  function showPage(k, quiet) {
    var all = pages();
    films.forEach(function (f) { f(false); });
    page = Math.max(0, Math.min(k, all.length - 1));
    all.forEach(function (p, i) { p.hidden = i !== page; });
    saved.page[now] = page;
    dots.innerHTML = "";
    all.forEach(function (p, i) {
      var li = el("li"), b = el("button");
      b.type = "button";
      b.innerHTML = i === 0 ? icon("i-eye") : i === all.length - 1 ? icon("i-check") : String(i);
      b.setAttribute("aria-label", $("h3", p).textContent);
      if (i === page) b.setAttribute("aria-current", "step");
      b.classList.toggle("is-past", i < page);
      b.onclick = function () { showPage(i); $("[aria-current]", dots).focus({ preventScroll: true }); fromTop(); };
      li.appendChild(b);
      dots.appendChild(li);
    });
    back.disabled = page === 0;
    next.hidden = page === all.length - 1;
    $("span", next).textContent = page === 0 ? "Start" : "Next";
    if (!quiet) save();
    compare();
    fetchPics(page ? tasks[now] : all[1]);
  }
  // a step is read from its top, however far down the one before it was left: beside the editor
  // on a wide screen, and by itself on a narrow one
  function fromTop() {
    var wide = innerWidth > 1000, at = wide ? $(".lab-room") : $("h3", pages()[page]);
    if (at.getBoundingClientRect().top < 80 || (!wide && nav.getBoundingClientRect().bottom > innerHeight)) at.scrollIntoView({ block: "start", behavior: "instant" });
  }
  // pictures wait until they are wanted: the first step's while the goal is read, the rest once the task is started
  function fetchPics(p) { $$("img[loading=lazy]", p).forEach(function (im) { im.loading = "eager"; }); }
  // on paper the hints are open
  var opened = [];
  window.addEventListener("beforeprint", function () {
    fetchPics(tasks[now]);
    opened = $$(".lab-hint:not([open])", tasks[now]);
    opened.forEach(function (h) { h.open = true; });
  });
  window.addEventListener("afterprint", function () { opened.forEach(function (h) { h.open = false; }); opened = []; });
  back.onclick = function () { showPage(page - 1); if (page === 0) next.focus({ preventScroll: true }); fromTop(); };
  next.onclick = function () {
    var start = page === 0, room = $(".lab-room");
    showPage(page + 1);
    if (next.hidden) back.focus({ preventScroll: true });
    fromTop();
    // Start brings the guide and the editor to the top of the screen, side by side
    if (start && innerWidth > 1000 && room.getBoundingClientRect().top > 100) room.scrollIntoView({ block: "start", behavior: calm.matches ? "auto" : "smooth" });
  };

  function openTask(i, k) {
    if (desk) desk.leave();
    now = i;
    tasks.forEach(function (t, j) { t.hidden = j !== i; });
    var hints = $(".lab-hints", tasks[i]);
    tasks[i].insertBefore(nav, hints);
    paintStrip();
    if (desk) desk.open(i);
    showPage(k !== undefined ? k : saved.page[i] || 0, true);
    saved.at = i;
    save();
    var a = links[i], strip = $(".lab-strip ol");
    if (strip.scrollWidth > strip.clientWidth) strip.scrollLeft = a.parentNode.offsetLeft - 16;
  }
  links.forEach(function (a, i) {
    a.addEventListener("click", function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      history.pushState(null, "", "#task-" + (i + 1));
      openTask(i);
    });
  });
  function fromHash() {
    var m = /^#task-([1-9])$/.exec(location.hash);
    return m && m[1] <= tasks.length ? +m[1] - 1 : -1;
  }
  function moved() {
    // an address with no task in it is where the page began
    var i = location.hash ? fromHash() : first;
    if (i >= 0 && i !== now) openTask(i);
  }
  window.addEventListener("popstate", moved);
  window.addEventListener("hashchange", moved);

  /* The finished project: a still picture, and a button that plays it. */
  var films = $$(".lab-film").map(function (f) {
    var im = $("img", f), b = $(".lab-play", f), still = im.getAttribute("src"), on = false;
    function play(yes) {
      if (yes === on) return;
      on = yes;
      im.src = on ? f.getAttribute("data-film") : still;
      b.innerHTML = on ? icon("i-cross") + " <span>Stop</span>" : icon("i-play") + " <span>Play</span>";
    }
    b.hidden = false;
    b.onclick = function () { play(!on); };
    return play;
  });

  /* The list a task is done against, and what happens when it is all ticked. */
  function marks() { return $$(".lab-page.is-check .lab-checks > li", tasks[now]); }
  function finish(first) {
    var spot = $(".lab-page.is-check", tasks[now]), box = $(".lab-won", spot);
    if (!box) {
      box = el("div", "lab-won");
      box.innerHTML = "<p><b>Well done, that is Task " + (now + 1) + " finished.</b> " +
        (data.kind === "scratch" ? "Now save it, then take a screenshot for your class notebook." : "Take a screenshot for your class notebook.") + "</p>" +
        '<div class="btn-row"></div>';
      var row = $(".btn-row", box), shot = el("button", "btn btn-primary snap-btn");
      shot.type = "button";
      shot.setAttribute("data-snap", "");
      shot.setAttribute("data-snap-own", "");
      shot.innerHTML = icon("i-camera") + " Screenshot";
      shot.onclick = function () { desk.snap(shot); };
      row.appendChild(shot);
      if (now < tasks.length - 1) {
        var on = el("a", "btn btn-secondary", "Next task");
        on.href = "#task-" + (now + 2);
        on.innerHTML = "Next task " + icon("i-arrow-right");
        on.onclick = function (e) { e.preventDefault(); history.pushState(null, "", on.getAttribute("href")); openTask(now + 1, 0); root.scrollIntoView({ block: "start" }); };
        row.appendChild(on);
      } else if (data.next) {
        var lab = el("a", "btn btn-secondary");
        lab.href = data.next.url;
        lab.innerHTML = "Next lab " + icon("i-arrow-right");
        row.appendChild(lab);
      }
      spot.appendChild(box);
    }
    box.hidden = false;
    if (first) party(box);
  }
  function unfinish() { var b = $(".lab-won", tasks[now]); if (b) b.hidden = true; }
  function party(box) {
    if (calm.matches) return;
    var air = el("div", "lab-party");
    air.setAttribute("aria-hidden", "true");
    for (var i = 0; i < 26; i++) {
      var bit = el("i");
      bit.style.cssText = "left:" + (4 + 92 * Math.random()) + "%;--c:" + ["#6BC4CA", "#FDE047", "#CAABD5", "#F0A9D0", "#A9E5B6"][i % 5] +
        ";--d:" + (Math.random() * .5).toFixed(2) + "s;--x:" + Math.round(Math.random() * 80 - 40) + "px;--r:" + Math.round(Math.random() * 540) + "deg";
      air.appendChild(bit);
    }
    box.appendChild(air);
    setTimeout(function () { air.remove(); }, 2600);
  }

  /* ----------------------------------------------- colouring what is typed
     The same pattern as content/coding_lab/pictures.py, so that the editor
     and the pictures of it match. */
  var KEYWORDS = words("False None True and as break class continue def del elif else except finally for from global if import in is " +
    "lambda not or pass raise return try while with");
  var BUILTINS = words("print input int str float bool list dict tuple set len range open abs round min max sum sorted enumerate zip type " +
    "append pop insert remove index split join strip upper lower replace randint choice sort reverse isdigit keys " +
    "values items get read write sleep");
  function words(s) { var o = Object.create(null); s.split(" ").forEach(function (w) { o[w] = 1; }); return o; }
  var TOKEN = /(#[^\n]*)|([fFrR]?(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?))|(\b\d[\d_]*(?:\.\d+)?\b)|([A-Za-z_]\w*)/g;
  function colour(text) {
    var out = "", pos = 0, m;
    TOKEN.lastIndex = 0;
    while ((m = TOKEN.exec(text))) {
      if (!m[0]) { TOKEN.lastIndex++; continue; }
      var kind = m[1] ? "com" : m[2] ? "str" : m[3] ? "num" : "";
      if (m[4]) {
        var after = /^\s*\(/.test(text.slice(TOKEN.lastIndex, TOKEN.lastIndex + 12));
        kind = KEYWORDS[m[4]] ? "kw" : after ? (BUILTINS[m[4]] ? "bi" : "fn") : "";
      }
      out += esc(text.slice(pos, m.index)) + (kind ? '<span class="tok-' + kind + '">' + esc(m[0]) + "</span>" : esc(m[0]));
      pos = TOKEN.lastIndex;
    }
    return out + esc(text.slice(pos));
  }

  /* A tick beside each line of the picture that the student has typed.
     Spaces do not matter, nor the kind of speech mark, nor the words inside
     them (a name is theirs to change), but every other symbol does. */
  function shape(line) {
    var text = "", tight = [];
    line.replace(TOKEN, function (all, com, str) { return com ? "" : all; });
    TOKEN.lastIndex = 0;
    var pos = 0, m;
    while ((m = TOKEN.exec(line))) {
      if (!m[0]) { TOKEN.lastIndex++; continue; }
      text += line.slice(pos, m.index);
      pos = TOKEN.lastIndex;
      if (m[1]) continue;
      if (m[2]) {
        var inner = m[2].replace(/^[fFrR]?["']/, "").replace(/["']$/, ""), shut = /^[fFrR]?(["']).*\1$/.test(m[2]) && m[2].replace(/^[fFrR]/, "").length > 1;
        tight.push('"' + (inner.length < 3 ? inner : "words") + (shut ? '"' : ""));
        text += "\u0001";
      } else text += m[0];
    }
    text += line.slice(pos);
    var deep = /^\s*/.exec(text)[0].length;
    text = text.trim().replace(/\s+/g, " ").replace(/ ?([^\w\s\u0001]) ?/g, "$1").replace(/ ?\u0001 ?/g, function () { return tight.shift(); });
    return text ? deep + ":" + text : "";
  }
  function compare() {
    if (!desk || !desk.text) { next.classList.add("is-ready"); return; }
    var pic = $(".lab-page:not([hidden]) .has-ticks", tasks[now]);
    if (!pic) { next.classList.toggle("is-ready", page === 0 || desk.ran); return; }
    var have = Object.create(null), all = true;
    desk.text().split("\n").forEach(function (l) { var s = shape(l); if (s) have[s] = (have[s] || 0) + 1; });
    $$(".lab-line", pic).forEach(function (row) {
      if (row.classList.contains("has-gap")) return;
      var want = shape($("code", row).textContent), ok = want && have[want] > 0;
      if (ok) have[want]--;
      row.classList.toggle("is-typed", !!ok);
      if (want && !ok) all = false;
    });
    next.classList.toggle("is-ready", all);
  }

  /* -------------------------------------------------------- the Python desk */
  function Python(box) {
    var self = this, area = $(".lab-type", box), ink = $(".lab-ink", box), nums = $(".lab-nums", box), code = $(".lab-code", box);
    var screen = $(".lab-screen", box), files = $(".lab-files", box), toast = $(".lab-toast", box), state = $(".lab-state", box);
    var runB = $("[data-do=run]", box), checkB = $("[data-do=check]", box), snapB = $("[data-do=snap]", box);
    var worker = null, up = false, busy = null, turn = 0, bad = 0, own = false, leaving = false, timer = 0, cleared = null, shown = [];
    box.hidden = false;
    this.ran = false;

    /* -- typing */
    function text() { return area.value; }
    this.text = text;
    function paint() {
      var t = text(), n = t.split("\n").length, list = "";
      ink.innerHTML = colour(t) + "\n";
      for (var i = 1; i <= Math.max(n, 1); i++) list += (i > 1 ? "\n" : "") + (i === bad ? '<b>' + i + "</b>" : i);
      nums.innerHTML = list;
      box.classList.toggle("is-empty", !t);
    }
    function reveal() {
      // the box round the text scrolls, not the text itself, so bring the caret into view
      var t = text().slice(0, area.selectionEnd), row = t.split("\n").length - 1, col = t.length - (t.lastIndexOf("\n") + 1);
      var cs = getComputedStyle(area), lh = parseFloat(cs.lineHeight), cw = parseFloat(cs.fontSize) * .6, padT = parseFloat(cs.paddingTop);
      var y = padT + row * lh, x = nums.offsetWidth + col * cw;
      if (y < code.scrollTop + 4) code.scrollTop = y - 4;
      else if (y + lh * 1.6 > code.scrollTop + code.clientHeight) code.scrollTop = y + lh * 1.6 - code.clientHeight;
      if (x < code.scrollLeft + nums.offsetWidth + 24) code.scrollLeft = Math.max(0, x - nums.offsetWidth - 24);
      else if (x + 36 > code.scrollLeft + code.clientWidth) code.scrollLeft = x + 36 - code.clientWidth;
    }
    function put(s) {
      // through the browser's own editing, so that Undo still works
      own = true;
      area.focus();
      var ok = false;
      try { ok = document.execCommand("insertText", false, s); } catch (e) { ok = false; }
      if (!ok) { area.setRangeText(s, area.selectionStart, area.selectionEnd, "end"); changed(); }
      own = false;
    }
    function drop() {
      own = true;
      var ok = false;
      try { ok = document.execCommand("delete"); } catch (e) { ok = false; }
      if (!ok) { area.setRangeText("", area.selectionStart, area.selectionEnd, "end"); changed(); }
      own = false;
    }
    function changed() {
      // some keyboards type curly speech marks and long dashes, which Python cannot read
      var t = area.value;
      if (/[\u2018\u2019\u201A\u201C\u201D\u201E\u2013\u2014\u2026\u00A0]/.test(t)) {
        var at = area.selectionEnd;
        at += (t.slice(0, at).match(/\u2026/g) || []).length * 2;
        t = t.replace(/[\u2018\u2019\u201A]/g, "'").replace(/[\u201C\u201D\u201E]/g, '"').replace(/[\u2013\u2014]/g, "-").replace(/\u2026/g, "...").replace(/\u00A0/g, " ");
        area.value = t;
        area.setSelectionRange(at, at);
      }
      if (bad) bad = 0;
      paint();
      reveal();
      saved.code[now] = area.value;
      clearTimeout(timer);
      timer = setTimeout(function () { save(); compare(); }, 160);
    }
    area.addEventListener("input", changed);
    function lineStart(at) { return text().lastIndexOf("\n", at - 1) + 1; }
    function shift(way) {
      // Tab and Shift with Tab: move the chosen lines in or out
      var a = area.selectionStart, b = area.selectionEnd, t = text(), from = lineStart(a);
      if (way > 0 && (a === b || t.slice(a, b).indexOf("\n") < 0)) {
        put("    ".slice((a - from) % 4));
        return;
      }
      var end = t.indexOf("\n", b > a && t[b - 1] === "\n" ? b - 1 : b);
      if (end < 0) end = t.length;
      var old = t.slice(from, end).split("\n"), first = 0, total = 0;
      var fresh = old.map(function (l, i) {
        var d = way > 0 ? (l.trim() ? 4 : 0) : -Math.min(4, /^ */.exec(l)[0].length);
        if (!i) first = d;
        total += d;
        return d > 0 ? "    " + l : l.slice(-d);
      }).join("\n");
      if (!total) return;
      area.setSelectionRange(from, end);
      put(fresh);
      area.setSelectionRange(Math.max(from, a + first), Math.max(from, b + total));
    }
    area.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { leaving = true; say("Press Tab to leave the editor."); return; }
      if (e.key === "Tab" && !e.ctrlKey && !e.altKey && !e.metaKey) {
        if (leaving) { leaving = false; return; }
        e.preventDefault();
        shift(e.shiftKey ? -1 : 1);
      } else if (e.key !== "Shift") leaving = false;
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); run(); }
      if ((e.ctrlKey || e.metaKey) && (e.key === "s" || e.key === "S")) { e.preventDefault(); save(); say("Your work saves by itself."); }
    });
    area.addEventListener("blur", function () { leaving = false; });
    var NO = "No copying or pasting in the Coding Lab: type it yourself.";
    area.addEventListener("beforeinput", function (e) {
      if (own) return;
      var kind = e.inputType || "";
      if (/^insertFrom(Paste|Drop|Yank)/.test(kind) || (/^insert(Text|ReplacementText)$/.test(kind) && e.data && (e.data.length > 48 || e.data.indexOf("\n") >= 0))) {
        e.preventDefault();
        say(NO);
        return;
      }
      if ((kind === "insertLineBreak" || kind === "insertParagraph") && !e.isComposing) {
        // the next line starts where this one did, and moves in after a colon
        e.preventDefault();
        var a = area.selectionStart, line = text().slice(lineStart(a), a), pad = /^ */.exec(line)[0];
        if (/:\s*$/.test(line.replace(/#.*$/, ""))) pad += "    ";
        put("\n" + pad);
      }
      if (kind === "deleteContentBackward" && area.selectionStart === area.selectionEnd) {
        var c = area.selectionStart, before = text().slice(lineStart(c), c);
        if (before.length > 1 && /^ +$/.test(before)) {
          e.preventDefault();
          area.setSelectionRange(c - (before.length % 4 || 4), c);
          drop();
        }
      }
    });
    ["paste", "drop"].forEach(function (t) { area.addEventListener(t, function (e) { e.preventDefault(); say(NO); }); });
    ["copy", "cut"].forEach(function (t) {
      root.addEventListener(t, function (e) {
        var from = e.target && e.target.closest ? e.target : document.activeElement;
        if (from && from.closest(".lab-type, .lab-guide, .lab-screen")) { e.preventDefault(); say(NO); }
      });
    });
    area.addEventListener("dragover", function (e) { e.preventDefault(); });
    area.addEventListener("dragstart", function (e) { e.preventDefault(); });

    var sayT = 0;
    function say(msg, undo) {
      toast.textContent = msg;
      if (undo) {
        var b = el("button", "", "Undo");
        b.type = "button";
        b.onclick = function () { undo(); toast.classList.remove("is-on"); area.focus(); };
        toast.appendChild(b);
      }
      toast.classList.add("is-on");
      clearTimeout(sayT);
      sayT = setTimeout(function () { toast.classList.remove("is-on"); }, undo ? 9000 : 3600);
    }

    $$("[data-key]", box).forEach(function (b) {
      b.addEventListener("pointerdown", function (e) { e.preventDefault(); });
      b.onclick = function () { var k = b.getAttribute("data-key"); if (k === "    ") { area.focus(); shift(1); } else put(k); };
    });
    var SIZES = [14, 16, 18, 21, 25], size = store.get("lab-size", 1);
    function resize(d) {
      size = Math.max(0, Math.min(SIZES.length - 1, (typeof size === "number" ? size : 1) + d));
      box.style.setProperty("--code", SIZES[size] + "px");
      $("[data-do=smaller]", box).disabled = size === 0;
      $("[data-do=bigger]", box).disabled = size === SIZES.length - 1;
      if (d) store.set("lab-size", size);
    }
    $("[data-do=smaller]", box).onclick = function () { resize(-1); };
    $("[data-do=bigger]", box).onclick = function () { resize(1); };
    $("[data-do=clear]", box).onclick = function () {
      if (!text() && !Object.keys(saved.files[now] || {}).length) { area.focus(); return; }
      stop(true);
      cleared = { code: text(), files: saved.files[now], at: now };
      area.value = "";
      delete saved.files[now];
      wipe();
      showFiles();
      changed();
      unfinish();
      say("Cleared.", function () { if (cleared && cleared.at === now) { area.value = cleared.code; saved.files[now] = cleared.files; changed(); showFiles(); } });
      area.focus();
    };

    /* -- the screen */
    function wipe() { screen.textContent = ""; shown = []; }
    function write(kind, t) {
      var last = shown[shown.length - 1];
      if (last && last.kind === kind) { last.node.appendChild(document.createTextNode(t)); last.text += t; } else {
        var n = el("span", kind === "in" ? "lab-typed" : "");
        n.textContent = t;
        screen.appendChild(n);
        shown.push({ kind: kind, node: n, text: t });
      }
      screen.scrollTop = screen.scrollHeight;
    }
    function trouble(e) {
      var said = shown.length ? shown[shown.length - 1].text : "", n = el("div", "lab-err");
      n.innerHTML = "<p>" + (e.line ? "<b>Line " + e.line + "</b> " : "") + ticked(e.tip) + "</p>";
      if (e.said) n.appendChild(el("p", "lab-raw", "Python says: " + e.kind + ": " + e.said));
      if (said && said.slice(-1) !== "\n") screen.appendChild(document.createTextNode("\n"));
      screen.appendChild(n);
      shown.push({ kind: "err", node: n, text: (e.line ? "Line " + e.line + ": " : "") + e.tip.replace(/`/g, "") });
      screen.scrollTop = screen.scrollHeight;
      bad = e.line || 0;
      paint();
    }
    function showFiles() {
      var have = saved.files[now] || data.tasks[now].files || {}, names = Object.keys(have);
      files.hidden = !names.length;
      files.innerHTML = "";
      names.forEach(function (n) {
        var f = el("div", "lab-file");
        f.appendChild(el("b", "", n));
        f.appendChild(el("pre", "", have[n] || "(empty)"));
        files.appendChild(f);
      });
    }
    function status(t) { state.textContent = t || ""; }
    function button(on) {
      runB.classList.toggle("is-stop", on);
      runB.innerHTML = on ? icon("i-cross") + " <span>Stop</span>" : icon("i-play") + " <span>Run</span>";
    }

    /* -- running */
    function engine() {
      if (worker) return worker;
      up = false;
      try { worker = new Worker(root.getAttribute("data-worker"), { type: "module" }); } catch (e) { return null; }
      worker.onmessage = function (ev) { hear(ev.data); };
      worker.onerror = function (e) { if (!up) { e.preventDefault(); failed(); } };
      worker.postMessage({ t: "boot" });
      return worker;
    }
    function failed() {
      if (worker) worker.terminate();
      worker = null;
      if (!busy) return;
      busy = null;
      button(false);
      checkB.removeAttribute("aria-busy");
      status("");
      trouble({ line: 0, kind: "", said: "", tip: "Python could not load: check the internet connection, and that your browser is up to date, then press Run again." });
    }
    function fresh() { if (worker) worker.terminate(); worker = null; engine(); }
    function run() {
      if (!text().trim()) { say("Type your program first."); area.focus(); return; }
      stop(true);
      wipe();
      bad = 0;
      paint();
      turn++;
      busy = { kind: "run", id: turn, go: 0, src: text(), answers: [], seed: 1 + Math.floor(Math.random() * 1e6), skip: 0,
        files: JSON.parse(JSON.stringify(saved.files[now] || data.tasks[now].files || {})) };
      if (!engine()) { failed(); return; }
      button(true);
      send();
    }
    function send() {
      status(up ? "Running" : "Loading Python");
      worker.postMessage({ t: "run", id: busy.id, go: busy.go, src: busy.src, answers: busy.answers, seed: busy.seed, skip: busy.skip, files: busy.files });
    }
    function stop(quiet) {
      if (!busy) return;
      var was = busy;
      busy = null;
      clearTimeout(was.limit);
      var ask = $(".lab-ask", screen);
      if (ask) ask.remove(); else fresh();   // nothing is running while it waits for an answer
      button(false);
      checkB.removeAttribute("aria-busy");
      status(quiet ? "" : "Stopped");
    }
    function hear(m) {
      if (m.t === "ready") { up = true; if (busy) status(busy.kind === "mark" ? "Checking" : "Running"); return; }
      if (m.t === "fail") { failed(); return; }
      if (!busy || m.id !== busy.id) return;
      if (m.t === "out") write(m.kind, m.text);
      else if (m.t === "end") {
        var r = m.res;
        if (r.end === "wait") { busy.skip = r.shown; question(); return; }
        busy = null;
        button(false);
        self.ran = true;
        if (r.files) { keep(r.files); }
        if (r.end === "error") { status("Stopped"); trouble(r.error); if (r.broken || r.error.kind === "MemoryError") fresh(); }
        else { status("Finished"); if (!shown.length) write("out", "Your program ran, but it did not print anything."); }
        compare();
      } else if (m.t === "marked") {
        clearTimeout(busy.limit);
        busy = null;
        checkB.removeAttribute("aria-busy");
        status("");
        marked(m.res);
      }
    }
    function keep(f) {
      var size = JSON.stringify(f).length;
      if (size > 60000) return;
      if (Object.keys(f).length || saved.files[now]) saved.files[now] = f;
      save();
      showFiles();
    }
    function question() {
      status("Waiting for you to type");
      var last = shown[shown.length - 1], q = last && last.kind === "out" ? last.text.split("\n").pop().trim() : "";
      var form = el("form", "lab-ask"), input = el("input"), go = el("button", "", "Enter");
      input.type = "text";
      input.autocomplete = "off";
      input.setAttribute("autocapitalize", "off");
      input.setAttribute("autocorrect", "off");
      input.spellcheck = false;
      input.setAttribute("aria-label", q ? "Answer to: " + q : "Type your answer");
      go.type = "submit";
      form.appendChild(input);
      form.appendChild(go);
      form.onsubmit = function (e) {
        e.preventDefault();
        if (!busy) return;
        form.remove();
        busy.answers.push(input.value.replace(/[\u2018\u2019]/g, "'").replace(/[\u201C\u201D]/g, '"'));
        busy.go++;
        send();
        screen.focus({ preventScroll: true });
      };
      screen.appendChild(form);
      screen.scrollTop = screen.scrollHeight;
      input.focus({ preventScroll: true });
      if (input.getBoundingClientRect().bottom > innerHeight || input.getBoundingClientRect().top < 0) input.scrollIntoView({ block: "center" });
    }
    runB.onclick = function () { if (busy) stop(); else run(); };
    area.addEventListener("focus", engine);   // Python loads while the first lines are typed

    /* -- marking */
    function check() {
      showPage(pages().length - 1);
      if (!text().trim()) { say("Type your program first."); area.focus(); return; }
      stop(true);
      turn++;
      busy = { kind: "mark", id: turn };
      if (!engine()) { failed(); return; }
      checkB.setAttribute("aria-busy", "true");
      status(up ? "Checking" : "Loading Python");
      worker.postMessage({ t: "mark", id: turn, src: text(), checks: data.tasks[now].checks });
      var mine = turn;
      (function wait() {
        // time only counts once Python has loaded
        busy.limit = setTimeout(function () {
          if (!busy || busy.id !== mine) return;
          if (!up) { wait(); return; }
          stop(true);
          marked({ error: null, results: data.tasks[now].checks.map(function (c, i) { return { ok: false, why: i ? null : "That took too long: is there a loop that never ends?" }; }) });
        }, 20000);
      })();
    }
    checkB.onclick = check;
    function marked(res) {
      var rows = marks(), firstBad = true, all = true;
      rows.forEach(function (li, i) {
        var r = res.results[i] || { ok: false }, tip = $(".lab-tip", li), why = $(".lab-why", li);
        li.classList.toggle("is-ok", !!r.ok);
        if (why) why.remove();
        tip.hidden = true;
        if (!r.ok) {
          all = false;
          if (firstBad) {
            firstBad = false;
            tip.hidden = !!res.error || (r.why && /^Type your/.test(r.why));
            if (r.why) {
              why = el("p", "lab-why");
              why.innerHTML = ticked(r.why);
              tip.parentNode.insertBefore(why, tip);
            }
          }
        }
        tell(li, r.ok);
      });
      if (res.error) { bad = res.error.line || 0; paint(); }
      saved.ticks[now] = rows.map(function (li) { return li.classList.contains("is-ok") ? 1 : 0; });
      save();
      if (all) { var before = done()[now]; setDone(now); finish(!before || calm.matches === false); } else unfinish();
      var spot = $(".lab-page.is-check", tasks[now]), top = spot.getBoundingClientRect().top;
      if (top < 60 || top > innerHeight * .6) spot.scrollIntoView({ block: "center" });
    }
    function tell(li, ok) {
      var w = $(".lab-said", li);
      if (!w) { w = el("span", "sr-only lab-said"); li.appendChild(w); }
      w.textContent = ok ? "Done." : "Not yet.";
    }

    /* -- a picture of the work for a class notebook */
    this.snap = function (btn) {
      if (!text().trim()) { say("Type your program first."); return; }
      var card = el("div", "lab-work"), t = data.tasks[now], lines = text().replace(/\s+$/, "").split("\n"), cols = 40;
      lines.forEach(function (l) { cols = Math.max(cols, l.length); });
      card.style.width = Math.min(1360, Math.max(620, cols * 9.7 + 110)) + "px";
      card.innerHTML = "<header><b>Task " + (now + 1) + ": " + esc(t.title) + "</b><span>" + esc(data.name) + "</span></header>" +
        '<div class="lab-pic lab-pic-code"><div class="lab-pic-bar"><i></i><i></i><i></i><span>main.py</span></div><div class="lab-lines">' +
        lines.map(function (l, i) { return '<div class="lab-line" style="--in:' + /^ */.exec(l)[0].length + '"><span class="lab-no">' + (i + 1) + "</span><code>" + (colour(l) || " ") + "</code></div>"; }).join("") + "</div></div>" +
        (shown.length ? '<div class="lab-pic lab-pic-screen"><div class="lab-pic-bar"><span>Screen</span></div><pre class="lab-shown">' + shown.map(function (s) {
          return s.kind === "in" ? '<b class="lab-typed">' + esc(s.text) + "</b>" : s.kind === "err" ? '<span class="lab-err">' + esc(s.text) + "</span>" : esc(s.text);
        }).join("").replace(/\s+$/, "") + "</pre></div>" : "");
      var kept = files.hidden ? {} : saved.files[now] || {};
      Object.keys(kept).forEach(function (n) {
        card.insertAdjacentHTML("beforeend", '<div class="lab-pic lab-pic-file"><div class="lab-pic-bar"><span>' + esc(n) + '</span></div><pre class="lab-shown">' + esc(kept[n].replace(/\s+$/, "")) + "</pre></div>");
      });
      var list = $(".lab-page.is-check .lab-checks", tasks[now]).cloneNode(true);
      $$(".lab-tip, .lab-why, .sr-only", list).forEach(function (n) { n.remove(); });
      card.appendChild(list);
      root.appendChild(card);
      return window.MskSnap.run(btn, card, { caption: "Coding Lab", name: "coding-lab-" + data.slug + "-task-" + (now + 1) + ".png" }).then(function () { card.remove(); });
    };
    snapB.onclick = function () { self.snap(snapB); };

    /* -- one task's work */
    this.leave = function () { stop(true); clearTimeout(timer); };
    this.open = function (i) {
      area.value = saved.code[i] || "";
      bad = 0;
      self.ran = false;
      cleared = null;
      wipe();
      status("");
      showFiles();
      paint();
      code.scrollTop = code.scrollLeft = 0;
      var was = saved.ticks[i] || [];
      marks().forEach(function (li, j) { li.classList.toggle("is-ok", !!was[j]); });
      if (was.length && was.every(Boolean)) finish(false);
    };
    resize(0);
    window.addEventListener("pagehide", function () { save(); });
  }

  /* ------------------------------------------------------- the Scratch side
     The work is in another tab. The student ticks the list, and the browser
     is asked for one picture of the tab they choose, which stays here. */
  function Scratch(box) {
    var self = this, view = $(".lab-view", box), snapB = $("[data-do=snap]", box);
    $(".lab-end", box).hidden = false;
    function judge(fresh) {
      var all = marks().every(function (li) { return $("input", li).checked; });
      if (all) {
        if (fresh) setDone(now);
        finish(fresh);
      } else {
        if (fresh && done()[now]) setDone(now, true);
        unfinish();
      }
    }
    function paint(li) { li.classList.toggle("is-ok", $("input", li).checked); }
    root.addEventListener("change", function (e) {
      var li = e.target.type === "checkbox" && e.target.closest(".lab-checks > li");
      if (!li) return;
      paint(li);
      saved.ticks[now] = marks().map(function (x) { return $("input", x).checked ? 1 : 0; });
      save();
      judge(true);
    });

    function keys() {
      var ua = navigator.userAgent;
      return /CrOS/.test(ua) ? "press Ctrl, Shift and Show windows together, then drag over your work." :
        /iPad|iPhone/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1) ? "press the top button and a volume button together." :
        /Android/.test(ua) ? "press the power and volume down buttons together." :
        /Macintosh/.test(ua) ? "press Command, Shift and 4 together, then drag over your work." :
        /Windows/.test(ua) ? "press Windows, Shift and S together, then drag over your work." : "press Print Screen.";
    }
    function ask() {
      var want = { audio: false, video: { displaySurface: "browser" }, selfBrowserSurface: "exclude", surfaceSwitching: "exclude" };
      if (window.CaptureController && CaptureController.prototype.setFocusBehavior) {
        // stay on this page: the picture is wanted here
        want.controller = new CaptureController();
        try { want.controller.setFocusBehavior("no-focus-change"); } catch (e) { /* the other tab may come to the front */ }
      }
      return navigator.mediaDevices.getDisplayMedia(want);
    }
    function frame(stream) {
      var v = document.createElement("video"), end = function () { stream.getTracks().forEach(function (t) { t.stop(); }); v.srcObject = null; };
      v.muted = true;
      v.playsInline = true;
      v.srcObject = stream;
      return v.play().then(function () {
        // the first moments can be blank while the other tab wakes up
        return new Promise(function (ok) { setTimeout(ok, 450); });
      }).then(function () {
        var w = v.videoWidth, h = v.videoHeight, k = Math.min(1, 1600 / w), c = document.createElement("canvas");
        if (!w) throw new Error("no picture");
        c.width = Math.round(w * k);
        c.height = Math.round(h * k);
        c.getContext("2d").drawImage(v, 0, 0, c.width, c.height);
        end();
        return c;
      }).catch(function (e) { end(); throw e; });
    }
    this.snap = function (btn) {
      if (btn.getAttribute("aria-busy") === "true") return;
      if (!navigator.mediaDevices || !navigator.mediaDevices.getDisplayMedia) { window.MskSnap.say(btn, "Open your Scratch tab and " + keys()); return; }
      btn.setAttribute("aria-busy", "true");
      ask().then(frame).then(function (pic) {
        var card = el("div", "lab-work"), list = $(".lab-page.is-check .lab-checks", tasks[now]).cloneNode(true);
        card.style.width = "1060px";
        card.innerHTML = "<header><b>Task " + (now + 1) + ": " + esc(data.tasks[now].title) + "</b><span>" + esc(data.name) + "</span></header>";
        card.appendChild(pic);
        $$("details, input", list).forEach(function (n) { n.remove(); });
        card.appendChild(list);
        root.appendChild(card);
        btn.removeAttribute("aria-busy");
        return window.MskSnap.run(btn, card, { caption: "Coding Lab", name: "coding-lab-" + data.slug + "-task-" + (now + 1) + ".png" }).then(function () {
          card.remove();
          view.textContent = "";
          view.appendChild(el("p", "", "Is this your Scratch project? If not, press Screenshot again."));
          var im = el("img");
          im.alt = "The picture that was taken";
          im.src = pic.toDataURL("image/jpeg", .8);
          view.appendChild(im);
          view.hidden = false;
        });
      }).catch(function () {
        btn.removeAttribute("aria-busy");
        window.MskSnap.say(btn, "No picture was taken. Press Screenshot again and choose the Scratch tab, or open that tab and " + keys());
      });
    };
    snapB.onclick = function () { self.snap(snapB); };

    this.leave = function () {
      view.hidden = true;
      view.textContent = "";
      $$(".snap-msg").forEach(function (m) { m.remove(); });
    };
    this.open = function (i) {
      var was = saved.ticks[i] || [];
      marks().forEach(function (li, j) { $("input", li).checked = !!was[j]; paint(li); });
      judge(false);
    };
  }

  /* ------------------------------------------------------------------- go */
  var desk = null, deskEl = $(".lab-desk"), sideEl = $(".lab-side");
  root.classList.add("is-on");
  if (deskEl) desk = new Python(deskEl);
  else if (sideEl) desk = new Scratch(sideEl);
  var first = fromHash();
  if (first < 0) {
    // where the work was left or, when that task is done, the next one to do
    var ended = done(), left = saved.at || 0, todo = ended.indexOf(0, left);
    if (todo < 0) todo = ended.indexOf(0);
    first = ended[left] && todo >= 0 ? todo : left;
  }
  openTask(first);
})();
