/* The Web Studio: three files (index.html, style.css, script.js), a live
   preview, and work saved in this browser. A project page's "Open in Web
   Studio" button arrives with the step's files in the address, after #load=. */
(function () {
  "use strict";

  var root = document.querySelector("[data-studio]");
  if (!root) return;
  var FILES = ["index.html", "style.css", "script.js"];
  var LANGS = { "index.html": "index.html", "style.css": "style.css", "script.js": "script.js" };
  var starters = JSON.parse(document.getElementById("cs-starters").textContent);
  var pick = root.querySelector("[data-cs-project]");
  var area = root.querySelector("[data-cs-code]");
  var frame = root.querySelector("[data-cs-frame]");
  var status = root.querySelector("[data-cs-status]");
  var auto = root.querySelector("[data-cs-auto]");
  var tabs = Array.prototype.slice.call(root.querySelectorAll("[data-cs-tab]"));
  var panel = root.querySelector("#cs-panel");

  var project = "blank", files = {}, tab = "index.html", saveTimer = 0, runTimer = 0, escaped = false;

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

  /* The page, with its stylesheet and script put inside it, as the site's
     build does for the pictures on the project pages. */
  function page(f) {
    var html = f["index.html"] || "";
    var css = f["style.css"] || "", js = (f["script.js"] || "").replace(/<\/script/gi, "<\\/script");
    html = html.replace(/<link[^>]*href="style\.css"[^>]*>/i, function () { return "<style>\n" + css + "\n</style>"; });
    html = html.replace(/<script src="script\.js"><\/script>/i, function () { return "<script>\n" + js + "\n</script>"; });
    return html;
  }

  function run() {
    frame.srcdoc = page(files);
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
    area.setAttribute("aria-label", "Code for " + LANGS[name]);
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
    else load(key, starterFiles(key), "A fresh start. Your work saves itself as you type.");
  }

  function fromBase64Url(text) {
    var b64 = text.replace(/-/g, "+").replace(/_/g, "/");
    while (b64.length % 4) b64 += "=";
    var bin = atob(b64), bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    return new TextDecoder().decode(bytes);
  }

  function toBase64Url(text) {
    var bytes = new TextEncoder().encode(text), bin = "";
    for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }

  function fromLink() {
    var m = /#load=([A-Za-z0-9_-]+)/.exec(location.hash);
    if (!m) return false;
    var data;
    try { data = JSON.parse(fromBase64Url(m[1])); } catch (e) { say("That link could not be read."); return false; }
    try { history.replaceState(null, "", location.pathname); } catch (e) { /* keep the hash */ }
    var key = data && typeof data.p === "string" && starters[data.p] ? data.p : "blank";
    var incoming = blankFiles(data && data.f);
    var mine = saved(key);
    var same = mine && FILES.every(function (n) { return mine[n] === incoming[n]; });
    if (mine && !same && !window.confirm("Replace your saved work on this project with the code from the link?")) {
      load(key, mine, "Kept your saved work.");
      return true;
    }
    load(key, incoming, "Loaded " + (typeof data.t === "string" ? data.t : "the code from the link") + ".");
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

  /* Tab indents, as in any code editor. Esc then Tab leaves the box. */
  area.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { escaped = true; say("Press Tab to move out of the code box."); return; }
    if (e.key === "Tab" && !e.shiftKey && !escaped) {
      e.preventDefault();
      var s = area.selectionStart, end = area.selectionEnd;
      area.value = area.value.slice(0, s) + "  " + area.value.slice(end);
      area.selectionStart = area.selectionEnd = s + 2;
      area.dispatchEvent(new Event("input"));
      return;
    }
    escaped = false;
  });
  area.addEventListener("focus", function () {
    say("Tab adds spaces in the code. Press Esc, then Tab, to move on.");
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

  root.querySelector("[data-cs-run]").addEventListener("click", function () {
    files[tab] = area.value;
    run();
    say("Updated.");
  });

  root.querySelector("[data-cs-reset]").addEventListener("click", function () {
    if (!window.confirm("Start this project again from the beginning? Your changes will be lost.")) return;
    load(project, starterFiles(project), "Started again.");
  });

  root.querySelector("[data-cs-download]").addEventListener("click", function () {
    files[tab] = area.value;
    var blob = new Blob([page(files)], { type: "text/html" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = (project === "blank" ? "my-page" : project) + ".html";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
    say("Downloaded " + a.download + ". Open it in any browser.");
  });

  root.querySelector("[data-cs-share]").addEventListener("click", function () {
    files[tab] = area.value;
    var title = (starters[project] || starters.blank).title;
    var link = location.origin + location.pathname + "#load=" + toBase64Url(JSON.stringify({ p: project, t: title, f: files }));
    function done(ok) { say(ok ? "Link copied. Open it on any computer to carry on." : "Copy this link: " + link); }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(link).then(function () { done(true); }, function () { done(false); });
    else done(false);
  });

  if (!fromLink()) {
    var last = store("cc-studio:last");
    open(last && starters[last] ? last : "blank");
  }
  window.addEventListener("hashchange", fromLink);
})();
