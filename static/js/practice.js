/* Python practice: keeps each exercise's code on this device as it is typed,
   remembers which exercises have been solved, and shows progress on the
   topic page and the hub. Marking itself is done by quiz.js. */
(function () {
  "use strict";
  var store = window.MskStore || { get: function (k, f) { return f; }, set: function () {} };
  var KEY = "practice";

  function all() { return store.get(KEY, {}) || {}; }
  function save(rec) { store.set(KEY, rec); }

  /* ------------------------------------------------------------ topic page */
  var page = document.querySelector("[data-practice]");
  if (page) {
    var total = parseInt(page.getAttribute("data-px-total"), 10) || 10;
    var exercises = Array.prototype.slice.call(page.querySelectorAll("[data-px-ex]"));

    function idOf(ex) { return ex.getAttribute("data-px-ex"); }
    function areaOf(ex) { return ex.querySelector(".xq-code-area"); }
    function starterOf(ex) { var t = ex.querySelector(".xq-starter"); return t ? t.content.textContent : ""; }

    function show() {
      var rec = all(), solved = 0;
      exercises.forEach(function (ex) {
        var r = rec[idOf(ex)] || {};
        var done = !!r.s;
        if (done) solved++;
        ex.classList.toggle("is-solved", done);
        var badge = ex.querySelector(".px-solved");
        if (badge) badge.hidden = !done;
        var link = page.querySelector('.px-jump a[href="#' + ex.id + '"]');
        if (link) link.classList.toggle("is-solved", done);
      });
      var bar = page.querySelector("[data-px-bar]");
      if (bar) bar.style.width = Math.round(100 * solved / total) + "%";
      var count = page.querySelector("[data-px-count]");
      if (count) count.textContent = solved + " of " + total + " solved";
    }

    /* Put back the code typed last time. */
    var rec0 = all();
    exercises.forEach(function (ex) {
      var r = rec0[idOf(ex)], area = areaOf(ex);
      if (r && typeof r.c === "string" && area) area.value = r.c;
    });
    show();

    var timers = {};
    function remember(ex) {
      var id = idOf(ex);
      clearTimeout(timers[id]);
      timers[id] = setTimeout(function () {
        var rec = all(), r = rec[id] || {}, code = areaOf(ex).value;
        if (code === starterOf(ex)) delete r.c; else r.c = code;
        if (r.c === undefined && !r.s) delete rec[id]; else rec[id] = r;
        save(rec);
      }, 400);
    }
    page.addEventListener("input", function (e) {
      if (!e.target.classList || !e.target.classList.contains("xq-code-area")) return;
      var ex = e.target.closest("[data-px-ex]");
      if (ex) remember(ex);
    });
    /* Start again, and Clear, put the starter back: forget the saved code too. */
    document.addEventListener("msk:exam-change", function () {
      exercises.forEach(remember);
    });
    /* quiz.js announces a total after marking: any exercise at full marks is solved. */
    document.addEventListener("msk:exam-total", function () {
      var rec = all(), changed = false;
      exercises.forEach(function (ex) {
        var q = ex.querySelector(".examq");
        if (!q) return;
        var got = q.getAttribute("data-awarded"), max = q.getAttribute("data-marks");
        if (got !== null && got === max) {
          var r = rec[idOf(ex)] || {};
          if (!r.s) { r.s = 1; rec[idOf(ex)] = r; changed = true; }
        }
      });
      if (changed) save(rec);
      show();
    });
  }

  /* ------------------------------------------------------------------ hub */
  var hub = document.querySelector("[data-practice-hub]");
  if (hub) {
    var rec = all();
    hub.querySelectorAll("[data-px-topic]").forEach(function (card) {
      var slug = card.getAttribute("data-px-topic");
      var n = parseInt(card.getAttribute("data-px-total"), 10) || 10;
      var prefix = "pp-" + slug + "-e", solved = 0;
      Object.keys(rec).forEach(function (k) {
        if (k.indexOf(prefix) === 0 && rec[k] && rec[k].s) solved++;
      });
      if (!solved) return;
      card.querySelector(".px-bar i").style.width = Math.round(100 * solved / n) + "%";
      card.querySelector("[data-px-count]").textContent = solved + " of " + n + " solved";
      card.classList.toggle("is-done", solved >= n);
    });
  }
})();
