/* Level Up Your Answer on the progress page: every writing mission this
   browser has saved, the badges, the targets still open and a report for a
   teacher. It reads the same local save as the lesson pages and the list of
   missions at /assets/data/levelup.json. Nothing is sent anywhere. */
(function () {
  "use strict";

  var LU = window.MskLevelUp;
  var box = document.getElementById("lup-app");
  if (!LU || !box) return;
  var sec = document.getElementById("level-up");
  var msg = document.getElementById("lup-msg");
  var KEY = "levelup";
  var store = window.MskStore || {
    get: function (k, f) { try { var v = localStorage.getItem("mskprod:" + k); return v === null ? f : JSON.parse(v); } catch (e) { return f; } },
    set: function (k, v) { try { localStorage.setItem("mskprod:" + k, JSON.stringify(v)); } catch (e) {} }
  };
  var INDEX = {};
  var findOpen = false;
  var ALL = load();

  function load() {
    var all = store.get(KEY, null);
    if (!all || typeof all !== "object" || !all.missions || typeof all.missions !== "object") all = { v: 1, missions: {}, wear: "" };
    return all;
  }
  function el(tag, cls, kids) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    (Array.isArray(kids) ? kids : kids === undefined || kids === null ? [] : [kids]).forEach(function (c) {
      if (c !== null && c !== undefined && c !== false) n.appendChild(typeof c === "string" ? document.createTextNode(c) : c);
    });
    return n;
  }
  function say(text) { if (msg) msg.textContent = text; }

  /* Links only ever go to this site's own lesson pages. */
  function urlOf(k, m) {
    var u = INDEX[k] ? INDEX[k].url : m && m.url;
    return typeof u === "string" && /^\/[a-z0-9\/-]*$/.test(u) ? u + "#level-up" : null;
  }
  function badgeOf(id) {
    for (var i = 0; i < LU.BADGES.length; i++) if (LU.BADGES[i].id === id) return LU.BADGES[i];
    return null;
  }
  function last(m) { return m.rounds && m.rounds.length ? m.rounds[m.rounds.length - 1] : null; }
  function state(m) {
    var l = last(m);
    if (!l) return (m.draft || "").trim() ? "draft" : "new";
    return l.res && l.res.complete ? "complete" : "working";
  }
  function text(v, max) { return String(v === undefined || v === null ? "" : v).slice(0, max || 300); }

  function missions() {
    return Object.keys(ALL.missions).map(function (k) { return { k: k, m: ALL.missions[k] }; })
      .filter(function (x) { return x.m && typeof x.m === "object" && state(x.m) !== "new"; })
      .sort(function (a, b) { return (+b.m.updated || 0) - (+a.m.updated || 0); });
  }

  function item(x) {
    var m = x.m, st = state(m), l = last(m), info = INDEX[x.k] || {};
    var li = el("li", "lup-item is-" + st);
    var u = urlOf(x.k, m);
    var name = text(m.m || info.m, 120);
    li.appendChild(u ? (function () { var a = el("a", "lup-name", name); a.href = u; return a; })() : el("b", "lup-name", name));
    li.appendChild(el("span", "lup-where", text((info.where ? info.where + ": " : "") + (m.lesson || info.lesson || ""), 160)));
    var tag = { draft: "Answer started, no feedback yet", working: "Feedback received: one target open",
      complete: "All three criteria have evidence" }[st];
    var ico = el("span", "lup-ico", { draft: "✎", working: "➜", complete: "✓" }[st]);
    ico.setAttribute("aria-hidden", "true");
    li.appendChild(el("span", "lup-tag", [ico, tag]));
    if (st === "working" && l.res.target) {
      var t = l.res.target;
      li.appendChild(el("p", "lup-target", [el("b", null, t.type === "mis" ? "Check this first: " : "Your target: "),
        text(t.type === "mis" && t.about ? t.about + ". " + t.text : t.text, 400)]));
    }
    if (st === "complete") {
      var b = badgeOf(m.skill);
      if (m.xp && m.xp.skill && b) li.appendChild(el("p", "lup-note", b.name + " badge earned (" +
        (m.skillBy === "ai" ? "AI checked" : "self checked") + ")."));
      else if (b) li.appendChild(el("p", "lup-note", "The " + b.name + " badge is waiting: open the mission and " +
        "check your evidence."));
    }
    if (m.review) li.appendChild(el("p", "lup-note", "Teacher review requested on " + LU.day(m.review) + "."));
    return li;
  }

  function render() {
    box.textContent = "";
    var list = missions(), t = LU.totals(ALL);
    var done = list.filter(function (x) { return state(x.m) === "complete"; });
    var open = list.filter(function (x) { return state(x.m) !== "complete"; });
    var badges = 0;
    Object.keys(t.count).forEach(function (k) { badges += t.count[k]; });

    var stats = el("div", "lup-stats");
    [[t.xp, "XP"], [list.length, list.length === 1 ? "mission started" : "missions started"],
     [done.length, "with all three criteria"], [badges, badges === 1 ? "badge" : "badges"]].forEach(function (s) {
      stats.appendChild(el("p", "lup-stat", [el("b", null, String(s[0])), el("span", null, s[1])]));
    });
    box.appendChild(stats);

    // the badge shelf: names and numbers, never colour alone
    var shelf = el("ul", "lup-badges");
    LU.BADGES.forEach(function (b) {
      var n = t.count[b.id] || 0;
      var self = 0, ai = 0;
      if (b.id === "explain" || b.id === "compare" || b.id === "justify") {
        list.forEach(function (x) { if (x.m.xp && x.m.xp.skill && x.m.skill === b.id) { if (x.m.skillBy === "ai") ai++; else self++; } });
      }
      var how = n && (self || ai) ? " (" + [self ? self + " self checked" : "", ai ? ai + " AI checked" : ""]
        .filter(Boolean).join(", ") + ")" : "";
      shelf.appendChild(el("li", "lup-badge" + (n ? " is-on" : ""), [
        el("b", null, b.name),
        el("span", null, n ? "Earned " + n + (n === 1 ? " time" : " times") + how : "Not earned yet"),
        el("small", null, n ? "Unlocks " + b.hat + " for Pixel" : "Unlock " + b.hat + " for Pixel")]));
    });
    box.appendChild(el("h3", "lup-h3", "Badges"));
    box.appendChild(shelf);
    box.appendChild(el("p", "lup-small", "Badges are practice progress, not marks or grades. Self checked means you " +
      "and Pixel agreed on your evidence; your teacher can confirm it."));

    if (!list.length) {
      box.appendChild(el("p", "lup-empty", "No missions yet. Every lesson's stretch page ends with one: pick a lesson " +
        "below to start."));
    }
    if (open.length) {
      box.appendChild(el("h3", "lup-h3", "Carry on"));
      box.appendChild(el("ul", "lup-list", open.map(item)));
    }
    if (done.length) {
      box.appendChild(el("h3", "lup-h3", "Missions with all three criteria"));
      box.appendChild(el("ul", "lup-list", done.map(item)));
    }
    box.appendChild(finder());
  }

  /* Every mission on the site, by course, so a student can find the next one. */
  function finder() {
    var keys = Object.keys(INDEX);
    var d = el("details", "lup-find");
    if (findOpen) d.open = true;
    d.addEventListener("toggle", function () { findOpen = d.open; });
    d.appendChild(el("summary", null, "Find a mission (" + keys.length + " lessons)"));
    if (!keys.length) { d.appendChild(el("p", "lup-small", "The list of missions could not be loaded.")); return d; }
    var groups = [], by = {};
    keys.forEach(function (k) {
      var v = INDEX[k], g = (v.stage === "ks3" ? "KS3 " : "KS4 ") + v.course;
      if (!by[g]) { by[g] = []; groups.push(g); }
      by[g].push(k);
    });
    groups.forEach(function (g) {
      d.appendChild(el("h4", "lup-h4", g));
      d.appendChild(el("ul", "lup-find-list", by[g].map(function (k) {
        var v = INDEX[k], m = ALL.missions[k], st = m ? state(m) : "new";
        var a = el("a", null, v.m);
        a.href = urlOf(k, null) || "#";
        return el("li", null, [a, el("span", "lup-where", " " + v.where + ": " + v.lesson),
          st !== "new" ? el("span", "lup-mini", st === "complete" ? "✓ all three criteria" : "started") : null,
          v.boss ? el("span", "lup-mini is-boss", "boss challenge") : null]);
      })));
    });
    return d;
  }

  function download(name, type, content) {
    try {
      var blob = new Blob([content], { type: type });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = name;
      document.body.appendChild(a);
      a.click();
      setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
      return true;
    } catch (e) { return false; }
  }
  function report() {
    var list = missions().filter(function (x) { return last(x.m); }).reverse();
    if (!list.length) return "";
    return LU.report(list.map(function (x) {
      var m = x.m;
      return [{ q: m.q, cmd: m.cmd, c: (Array.isArray(m.ct) ? m.ct : []).map(function (c) { return { t: c }; }),
        feat: m.feat }, m];
    }));
  }

  if (sec) sec.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("[data-lup]") : null;
    if (!b) return;
    var what = b.getAttribute("data-lup");
    if (what === "report") {
      ALL = load();
      var r = report();
      if (!r) { say("There is nothing to report yet: get feedback on a mission first."); return; }
      say(download("level-up-report.html", "text/html", LU.reportHTML(r)) ? "Report downloaded. Show it to your teacher." :
        "Your browser blocked the download.");
    } else if (what === "export") {
      ALL = load();
      say(download("level-up-my-work.json", "application/json", LU.saveFile(ALL)) ?
        "Downloaded. Keep the file to load your work on another device." : "Your browser blocked the download.");
    } else if (what === "import") {
      var f = document.getElementById("lup-import");
      if (f) f.click();
    } else if (what === "clear") {
      if (!window.confirm("Clear all your Level Up work in this browser? Download it first if you want to keep it.")) return;
      ALL = { v: 1, missions: {}, wear: "" };
      store.set(KEY, ALL);
      render();
      say("Cleared. A fresh start.");
    }
  });
  var imp = document.getElementById("lup-import");
  if (imp) imp.addEventListener("change", function () {
    var f = imp.files && imp.files[0];
    if (!f) return;
    var rd = new FileReader();
    rd.onload = function () {
      try {
        var j = JSON.parse(rd.result);
        ALL = load();
        var n = LU.mergeSave(ALL, j);
        store.set(KEY, ALL);
        render();
        say(n ? "Your saved work is loaded: " + n + (n === 1 ? " mission." : " missions.") :
          "Nothing new in that file: this browser already has the same or newer work.");
      } catch (e) { say("That file is not a Level Up save file."); }
      imp.value = "";
    };
    rd.readAsText(f);
  });

  // work saved in another tab shows up here straight away
  window.addEventListener("storage", function (e) {
    if (e.key === "mskprod:" + KEY) { ALL = load(); render(); }
  });

  render();
  if (window.fetch) {
    fetch("/assets/data/levelup.json").then(function (r) { return r.ok ? r.json() : {}; })
      .then(function (j) { INDEX = j && typeof j === "object" ? j : {}; render(); }, function () {});
  }
})();
