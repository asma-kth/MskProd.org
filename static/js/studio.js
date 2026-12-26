/* The Web Studio: three files (index.html, style.css, script.js), a live
   preview, and work saved in this browser. The editor is the Coding Club's
   (club.js): nothing can be pasted in from outside. Download saves the work as
   one .html file, and Open brings it back, on this computer or another. A
   project page's links open the student's own work, with the project and the
   file named after #project=. Links that students saved before there was an
   Open button carry their files after #load=, and still work. */
(function () {
  "use strict";

  var root = document.querySelector("[data-studio]");
  if (!root) return;
  var FILES = ["index.html", "style.css", "script.js"];
  var LANGS = { "index.html": "html", "style.css": "css", "script.js": "js" };
  var starters = JSON.parse(document.getElementById("cs-starters").textContent);
  var pick = root.querySelector("[data-cs-project]");
  var area = root.querySelector("[data-cs-code]");
  var frame = root.querySelector("[data-cs-frame]");
  var status = root.querySelector("[data-cs-status]");
  var auto = root.querySelector("[data-cs-auto]");
  var tabs = Array.prototype.slice.call(root.querySelectorAll("[data-cs-tab]"));
  var panel = root.querySelector("#cs-panel");
  var club = window.MskClub, code = club.editor(area, again);

  var project = "blank", files = {}, tab = "index.html", saveTimer = 0, runTimer = 0;

  function store(key, value) {
    try {
      if (value === undefined) return localStorage.getItem(key);
      if (value === null) localStorage.removeItem(key); else localStorage.setItem(key, value);
    } catch (e) { return null; }
    return null;
  }

  function say(text) { status.textContent = text || ""; }

  function blankFiles(f) {
    var out = {};
    FILES.forEach(function (n) { out[n] = (f && typeof f[n] === "string") ? f[n] : ""; });
    return out;
  }

  function starterFiles(key) {
    return blankFiles((starters[key] || starters.blank).files);
  }

  function saved(key) {
    var raw = store("cc-studio:" + key);
    if (!raw) return null;
    try { return blankFiles(JSON.parse(raw)); } catch (e) { return null; }
  }

  function save() {
    store("cc-studio:" + project, JSON.stringify(files));
    store("cc-studio:last", project);
  }

  function run() {
    frame.srcdoc = club.page(files);
  }

  function again() {
    files[tab] = area.value;
    run();
    say("Updated.");
  }

  function show(name) {
    files[tab] = area.value;
    tab = name;
    tabs.forEach(function (t) {
      var on = t.getAttribute("data-cs-tab") === name;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      if (on) panel.setAttribute("aria-labelledby", t.id);
    });
    area.value = files[name];
    area.setAttribute("data-lang", LANGS[name]);
    area.setAttribute("aria-label", "Code for " + name);
    code.number();
  }

  function load(key, f, message) {
    project = key;
    files = blankFiles(f);
    if (pick.value !== key) pick.value = key;
    tab = "index.html";
    area.value = files[tab];
    show("index.html");
    run();
    save();
    say(message || "");
  }

  function open(key) {
    var mine = saved(key);
    if (mine) load(key, mine, "Your saved work on this project.");
    else load(key, starterFiles(key), "A fresh start: your work saves itself as you type.");
  }

  // someone else's files, or the student's own from another computer: never over saved work without asking
  function take(key, incoming, done, question) {
    var mine = saved(key), start = starterFiles(key);
    function same(a, b) { return FILES.every(function (n) { return a[n] === b[n]; }); }
    if (mine && !same(mine, incoming) && !same(mine, start) && !window.confirm(question)) load(key, mine, "Kept your saved work.");
    else load(key, incoming, done);
  }

  function fromBase64Url(text) {
    var b64 = text.replace(/-/g, "+").replace(/_/g, "/");
    while (b64.length % 4) b64 += "=";
    var bin = atob(b64), bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    return new TextDecoder().decode(bytes);
  }

  // a project page's link: the student's own work, on the file the step is about
  function fromProject() {
    var m = /^#project=([\w-]+)&file=(index\.html|style\.css|script\.js)$/.exec(location.hash);
    if (!m || !starters[m[1]]) return false;
    try { history.replaceState(null, "", location.pathname); } catch (e) { /* keep the hash */ }
    if (files[tab] !== undefined) { files[tab] = area.value; save(); }
    if (project !== m[1] || files[tab] === undefined) open(m[1]);
    show(m[2]);
    return true;
  }

  function fromLink() {
    if (fromProject()) return true;
    var m = /#load=([A-Za-z0-9_-]+)/.exec(location.hash);
    if (!m) return false;
    var data;
    try { data = JSON.parse(fromBase64Url(m[1])); } catch (e) { say("That link could not be read."); return false; }
    try { history.replaceState(null, "", location.pathname); } catch (e) { /* keep the hash */ }
    var key = data && typeof data.p === "string" && starters[data.p] ? data.p : "blank";
    take(key, blankFiles(data && data.f), "Loaded " + (data && typeof data.t === "string" ? data.t : "the code from the link") + ".",
         "Replace your saved work on this project with the code from the link?");
    return true;
  }

  area.addEventListener("input", function () {
    files[tab] = area.value;
    clearTimeout(saveTimer);
    saveTimer = setTimeout(save, 300);
    if (auto.checked) {
      clearTimeout(runTimer);
      runTimer = setTimeout(run, 500);
    }
  });

  area.addEventListener("focus", function () {
    say("Tab adds spaces in the code, and Esc then Tab moves on.");
  });

  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { show(t.getAttribute("data-cs-tab")); area.focus(); });
    t.addEventListener("keydown", function (e) {
      var next = null;
      if (e.key === "ArrowRight") next = tabs[(i + 1) % tabs.length];
      if (e.key === "ArrowLeft") next = tabs[(i + tabs.length - 1) % tabs.length];
      if (next) { e.preventDefault(); show(next.getAttribute("data-cs-tab")); next.focus(); }
    });
  });

  pick.addEventListener("change", function () {
    files[tab] = area.value;
    save();
    open(pick.value);
  });

  root.querySelector("[data-cs-run]").addEventListener("click", again);

  root.querySelector("[data-cs-reset]").addEventListener("click", function () {
    if (!window.confirm("Start this project again and lose your changes?")) return;
    load(project, starterFiles(project), "Started again.");
  });

  root.querySelector("[data-cs-download]").addEventListener("click", function () {
    files[tab] = area.value;
    var name = (project === "blank" ? "my-page" : project) + ".html";
    club.download(name, club.page(files));
    say("Downloaded " + name + ". Open it in any browser.");
  });

  root.querySelector("[data-cs-open]").addEventListener("click", function () {
    club.upload(".html", function (text, from) {
      files[tab] = area.value;
      save();
      // the file is named after its project, perhaps with a number the browser added
      var key = from.replace(/(-finished)?( ?\(\d+\))?\.html$/i, "");
      take(starters[key] ? key : project, club.unpage(text), "Opened " + from + ".", "Replace your saved work on this project with " + from + "?");
    });
  });

  if (!fromLink()) {
    var last = store("cc-studio:last");
    open(last && starters[last] ? last : "blank");
  }
  window.addEventListener("hashchange", fromLink);
  // the Studio open in two tabs: the hidden one keeps up with the one being typed in
  window.addEventListener("storage", function (e) {
    var mine = document.hidden && e.key === "cc-studio:" + project && saved(project), on = tab;
    if (!mine) return;
    files = mine;
    area.value = files[on];
    show(on);
    run();
  });
})();
