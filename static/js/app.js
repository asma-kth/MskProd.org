/* MskProd Computing - core site behaviours. No dependencies, no tracking. */
(function () {
  "use strict";

  /* ---------------------------------------------------------- storage
     Everything is stored on the student's own device only. Nothing is sent
     anywhere. If storage is unavailable the site still works, it just forgets. */
  var store = {
    get: function (k, fallback) {
      try { var v = localStorage.getItem("mskprod:" + k); return v === null ? fallback : JSON.parse(v); }
      catch (e) { return fallback; }
    },
    set: function (k, v) {
      try { localStorage.setItem("mskprod:" + k, JSON.stringify(v)); } catch (e) { /* private mode */ }
    },
    del: function (k) { try { localStorage.removeItem("mskprod:" + k); } catch (e) {} }
  };
  window.MskStore = store;

  /* Coding Lab: how many of a lab's tasks are done, on the card after its
     lesson and on the Coding Lab page. */
  (function () {
    var done = store.get("lab", null) || {};
    Array.prototype.forEach.call(document.querySelectorAll("[data-lab]"), function (a) {
      var mine = done[a.getAttribute("data-lab")] || [], out = a.querySelector(".lab-card-done");
      var n = mine.filter(Boolean).length, of = +a.getAttribute("data-tasks");
      if (out && n) out.textContent = n === of ? "All " + of + " tasks done" : n + " of " + of + " done";
    });
  })();

  /* Recall Lab: how many questions are due for review, on the home page card
     and each topic's Recall Lab link. Read from this browser's own save only. */
  (function () {
    var els = document.querySelectorAll("[data-recall-due]");
    if (!els.length) return;
    var d = store.get("recall", null);
    if (!d || !d.sr) return;
    var now = new Date(), day = Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 86400000);
    Array.prototype.forEach.call(els, function (el) {
      var tid = el.getAttribute("data-recall-due"), n = 0;
      Object.keys(d.sr).forEach(function (id) {
        if (tid && id !== tid) return;
        var recs = d.sr[id];
        Object.keys(recs).forEach(function (k) { if (recs[k] && recs[k][1] <= day) n++; });
      });
      if (n) { el.textContent = n + " due"; el.hidden = false; }
    });
  })();

  /* ---------------------------------------------------- focus reading
     On unless this device has switched it off. The page's head sets the class
     before anything is drawn; the font does the rest (tools/make_focus_font.py). */
  (function () {
    var root = document.documentElement, btns = document.querySelectorAll("[data-focus-read]");
    function show() {
      var on = !root.classList.contains("plain-read");
      Array.prototype.forEach.call(btns, function (b) { b.setAttribute("aria-pressed", String(on)); });
    }
    Array.prototype.forEach.call(btns, function (b) {
      b.addEventListener("click", function () {
        store.set("plain-read", root.classList.toggle("plain-read"));
        show();
      });
    });
    show();
  })();

  /* -------------------------------------------------------------- nav */
  var navBtn = document.getElementById("navToggle");
  var nav = document.getElementById("primaryNav");
  // One source of truth for the breakpoint: the same query the stylesheet
  // uses to switch the nav to its fixed overlay. Reading window.innerWidth
  // against a separate number lets the two disagree, which leaves the overlay
  // open across every width between them.
  var navCompact = window.matchMedia("(max-width: 1100px)");
  function closeNav() { if (nav && navCompact.matches) { nav.hidden = true; navBtn.setAttribute("aria-expanded", "false"); } }
  function syncNav() { if (!nav) return; if (!navCompact.matches) { nav.hidden = false; } else if (navBtn.getAttribute("aria-expanded") !== "true") { nav.hidden = true; } }
  if (navBtn && nav) {
    navBtn.addEventListener("click", function () {
      var open = navBtn.getAttribute("aria-expanded") === "true";
      navBtn.setAttribute("aria-expanded", String(!open));
      nav.hidden = open;
    });
    navCompact.addEventListener("change", function () {
      navBtn.setAttribute("aria-expanded", "false");
      syncNav();
    });
    syncNav();
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) closeNav(); });
  }

  /* -------------------------------------------------------- scroll bar */
  var bar = document.getElementById("readProgress");
  if (bar) {
    var tick = false;
    window.addEventListener("scroll", function () {
      if (tick) return; tick = true;
      requestAnimationFrame(function () {
        var h = document.documentElement.scrollHeight - window.innerHeight;
        bar.style.width = (h > 0 ? Math.min(100, (window.scrollY / h) * 100) : 0) + "%";
        tick = false;
      });
    }, { passive: true });
  }

  /* ------------------------------------------------------- active TOC */
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc a[href^='#']"));
  if (tocLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tocLinks.forEach(function (a) { var el = document.getElementById(a.getAttribute("href").slice(1)); if (el) map[el.id] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          tocLinks.forEach(function (a) { a.classList.remove("is-current"); });
          if (map[en.target.id]) map[en.target.id].classList.add("is-current");
        }
      });
    }, { rootMargin: "-80px 0px -70% 0px", threshold: 0 });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }

  /* --------------------------------------------------------- copy code */
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".code-copy");
    if (!b) return;
    var pre = b.parentElement.querySelector("pre");
    if (!pre) return;
    var txt = pre.innerText;
    var done = function () { var o = b.textContent; b.textContent = "Copied"; setTimeout(function () { b.textContent = o; }, 1400); };
    if (navigator.clipboard) { navigator.clipboard.writeText(txt).then(done, function(){}); }
    else {
      var ta = document.createElement("textarea"); ta.value = txt; document.body.appendChild(ta);
      ta.select(); try { document.execCommand("copy"); done(); } catch (err) {} document.body.removeChild(ta);
    }
  });

  /* --------------------------------------------------------------- tabs */
  document.querySelectorAll("[data-tabs]").forEach(function (group) {
    var btns = group.querySelectorAll(".tabs button");
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        btns.forEach(function (o) { o.setAttribute("aria-selected", "false"); });
        b.setAttribute("aria-selected", "true");
        group.querySelectorAll(".tabpanel").forEach(function (p) { p.hidden = p.id !== b.getAttribute("aria-controls"); });
      });
    });
  });

  /* --------------------------------------------------------- flashcards */
  document.addEventListener("click", function (e) {
    var c = e.target.closest && e.target.closest(".flashcard");
    if (c) c.classList.toggle("flipped");
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Enter" && e.key !== " ") return;
    var c = document.activeElement && document.activeElement.closest && document.activeElement.closest(".flashcard");
    if (c) { e.preventDefault(); c.classList.toggle("flipped"); }
  });

  /* ------------------------------------------------------------ search */
  var shell = document.getElementById("searchShell");
  var input = document.getElementById("searchInput");
  var out = document.getElementById("searchResults");
  var index = null, loading = false, sel = 0, rows = [];

  function loadIndex() {
    if (index || loading) return;
    loading = true;
    fetch(window.MSK_BASE + "search-index.json")
      .then(function (r) { return r.json(); })
      .then(function (d) { index = d; loading = false; if (input && input.value) render(input.value); })
      .catch(function () { loading = false; });
  }
  function openSearch() {
    if (!shell) return;
    shell.hidden = false; loadIndex();
    setTimeout(function () { input.focus(); input.select(); }, 20);
    document.body.style.overflow = "hidden";
  }
  function closeSearch() { if (!shell) return; shell.hidden = true; document.body.style.overflow = ""; }
  function score(item, terms) {
    var t = (item.t || "").toLowerCase(), k = (item.k || "").toLowerCase(), s = 0;
    for (var i = 0; i < terms.length; i++) {
      var q = terms[i];
      if (!q) continue;
      if (t === q) s += 60;
      else if (t.indexOf(q) === 0) s += 30;
      else if (t.indexOf(q) > -1) s += 18;
      if (k.indexOf(q) > -1) s += 6;
      else if (t.indexOf(q) === -1) return -1;
    }
    return s;
  }
  function render(q) {
    if (!out) return;
    q = q.trim().toLowerCase();
    if (!q) { out.innerHTML = '<p class="search-empty">Start typing to find any topic, quiz or paper.</p>'; rows = []; return; }
    if (!index) { out.innerHTML = '<p class="search-empty">Loading the index...</p>'; return; }
    var terms = q.split(/\s+/);
    var hits = [];
    for (var i = 0; i < index.length; i++) {
      var sc = score(index[i], terms);
      if (sc > 0) hits.push([sc, index[i]]);
    }
    hits.sort(function (a, b) { return b[0] - a[0]; });
    hits = hits.slice(0, 12);
    if (!hits.length) { out.innerHTML = '<p class="search-empty">Nothing matched. Try a shorter word, for example "binary" or "CPU".</p>'; rows = []; return; }
    out.innerHTML = hits.map(function (h, i) {
      return '<a href="' + window.MSK_BASE + h[1].u + '" class="' + (i === 0 ? "is-sel" : "") + '"><b>' + h[1].t + "</b><small>" + h[1].s + "</small></a>";
    }).join("");
    rows = Array.prototype.slice.call(out.querySelectorAll("a")); sel = 0;
  }
  if (input) {
    input.addEventListener("input", function () { render(input.value); });
    input.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        if (!rows.length) return;
        rows[sel].classList.remove("is-sel");
        sel = (sel + (e.key === "ArrowDown" ? 1 : rows.length - 1)) % rows.length;
        rows[sel].classList.add("is-sel");
        rows[sel].scrollIntoView({ block: "nearest" });
      } else if (e.key === "Enter") {
        if (rows.length) { e.preventDefault(); rows[sel].click(); }
      }
    });
  }
  document.addEventListener("click", function (e) {
    if (e.target.closest && e.target.closest("[data-search-open]")) { e.preventDefault(); openSearch(); }
    if (shell && !shell.hidden && e.target === shell) closeSearch();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && shell && !shell.hidden) closeSearch();
    if ((e.key === "/" || (e.key === "k" && (e.metaKey || e.ctrlKey))) && !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) {
      e.preventDefault(); openSearch();
    }
  });

  /* ------------------------------------------------------------ streak
     One entry per day the site was opened, kept locally and never sent
     anywhere. A streak is a small thing, but turning up daily is most of
     what revision is. */
  (function () {
    function key(d) {
      return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0")
        + "-" + String(d.getDate()).padStart(2, "0");
    }
    var now = new Date();
    var today = key(now);
    var st = store.get("streak", { last: "", days: 0, best: 0, hist: [] });
    if (st.last !== today) {
      var yesterday = key(new Date(now.getTime() - 86400000));
      st.days = st.last === yesterday ? (st.days || 0) + 1 : 1;
      st.last = today;
      if (st.days > (st.best || 0)) st.best = st.days;
      st.hist = (st.hist || []).filter(function (d) { return d !== today; });
      st.hist.push(today);
      if (st.hist.length > 120) st.hist = st.hist.slice(-120);
      store.set("streak", st);
    }
  })();

  /* ----------------------------------------------------- topic progress
     Marks a topic as visited so key stage pages can show a done dot. */
  var page = document.body.getAttribute("data-topic");
  if (page) {
    var seen = store.get("seen", {});
    seen[page] = Date.now();
    store.set("seen", seen);
  }
  var seenNow = store.get("seen", {});
  document.querySelectorAll("[data-topic-ref]").forEach(function (el) {
    if (seenNow[el.getAttribute("data-topic-ref")]) {
      var slot = el.querySelector("[data-done-slot]");
      if (slot) slot.innerHTML = '<span class="done-dot" title="You have opened this topic"></span>';
    }
  });

  /* --------------------------------------------------- reset all data */
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-reset-progress]");
    if (!b) return;
    if (!window.confirm("Clear everything this site has saved in this browser?")) return;
    try {
      // the site's own names for things: cc-studio is the Web Studio's
      Object.keys(localStorage).forEach(function (k) { if (/^(mskprod|cc-studio):/.test(k)) localStorage.removeItem(k); });
    } catch (e) { /* storage is blocked, so there is nothing to clear */ }
    window.location.reload();
  });

  /* ----------------------------------------------------- offline support
     Registered after load so it never competes with the page's own requests.
     A failure here is not worth surfacing: the site works exactly as before
     without it, only without offline reading. */
  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("/sw.js").catch(function () {});
    });
  }
})();

/* ---------------------------------------------------------- waking screen
 * A loading screen on a page that has already arrived is just a slower page,
 * so this one never shows on a quick load. A same origin link starts a
 * timer; only if the new page still has not taken over after the delay does
 * Pixel appear. On a fast connection nobody will ever see him.
 */
(function () {
  var loader = document.getElementById("pageLoader");
  if (!loader) return;
  var DELAY = 450, timer = null;

  function show() { loader.classList.add("is-on"); loader.setAttribute("aria-hidden", "false"); }
  function hide() {
    clearTimeout(timer);
    loader.classList.remove("is-on");
    loader.setAttribute("aria-hidden", "true");
  }

  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a");
    if (!a || e.defaultPrevented || e.button !== 0) return;
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (a.target && a.target !== "_self") return;
    if (a.hasAttribute("download") || a.getAttribute("href") === null) return;
    var href = a.getAttribute("href");
    if (href.charAt(0) === "#" || /^(mailto|tel|javascript):/i.test(href)) return;
    var url;
    try { url = new URL(a.href, location.href); } catch (err) { return; }
    if (url.origin !== location.origin) return;
    // Same page, different anchor: nothing is loading.
    if (url.pathname === location.pathname && url.search === location.search) return;
    clearTimeout(timer);
    timer = setTimeout(show, DELAY);
  });

  // Coming back through the history cache shows the old page instantly, so
  // the overlay must not still be sitting on top of it.
  window.addEventListener("pageshow", hide);
  window.addEventListener("pagehide", hide);

  /* ------------------------------------ illustrations, tables and code
     On a narrow screen a picture, a wide table or a long line of code keeps a
     readable size and scrolls sideways. A region that scrolls has to be
     reachable from the keyboard, so it takes focus only while it actually
     overflows, and not on a wide screen where it would be one more stop for nothing.
     An interactive tool builds its own scrolling box (the LMC mailboxes, a truth
     table) after this script has run, and rebuilds it as it works, so a page with
     a tool looks again whenever the tool changes. The tool names the box in
     data-scroll-name. */
  var SCROLLERS = ".illus-art, .table-scroll, .code-block > pre, .cc-code > pre, .tool-scroll, .examq-pre";
  var kindOf = function (a) {
    if (a.classList.contains("tool-scroll")) return a.getAttribute("data-scroll-name") || "Tool output";
    return a.classList.contains("table-scroll") ? "Table" :
      a.tagName === "PRE" || a.classList.contains("examq-pre") ? "Code" : "Picture";
  };
  var syncArts = function () {
    [].forEach.call(document.querySelectorAll(SCROLLERS), function (a) {
      if (a.scrollWidth > a.clientWidth + 1) {
        a.setAttribute("tabindex", "0");
        a.setAttribute("role", "group");
        a.setAttribute("aria-label", kindOf(a) + ", scrolls sideways");
      } else {
        a.removeAttribute("tabindex");
        a.removeAttribute("role");
        a.removeAttribute("aria-label");
      }
    });
  };
  syncArts();
  window.addEventListener("resize", syncArts);
  window.addEventListener("load", syncArts);
  var syncQueued = false;
  var syncSoon = function () {
    if (syncQueued) return;
    syncQueued = true;
    requestAnimationFrame(function () { syncQueued = false; syncArts(); });
  };
  // a hint or a model answer has no width until it opens, so its code is looked at then
  document.addEventListener("toggle", syncSoon, true);
  if ("MutationObserver" in window) {
    var watch = new MutationObserver(syncSoon);
    [].forEach.call(document.querySelectorAll(".tool, .rl-app"), function (t) { watch.observe(t, { childList: true, subtree: true }); });
    [].forEach.call(document.querySelectorAll(".examq-result"), function (r) { watch.observe(r, { attributes: true, attributeFilter: ["class"] }); });
  }
})();
