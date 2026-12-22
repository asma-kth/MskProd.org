/* Coding Club pages: copying code, folding long programs, opening a web
   project's step in the Web Studio, and running turtle and tkinter programs
   on the page. Python itself is Pyodide, loaded by pyrun.js only when a Run
   button is pressed. The turtle and tkinter are the same files the site's
   build uses to draw the pictures (assets/py), so a program runs here as it
   is pictured. */
(function () {
  "use strict";

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined && text !== null) n.textContent = text;
    return n;
  }

  /* ------------------------------------------------------------ code */

  function codeText(block) {
    var editor = block.querySelector("textarea.cc-editor");
    if (editor && !editor.hidden) return editor.value;
    var lines = [];
    block.querySelectorAll(".cc-l").forEach(function (l) {
      var text = l.lastElementChild;
      lines.push(text ? text.textContent : "");
    });
    return lines.join("\n").replace(/ /g, " ").replace(/ +$/gm, "");
  }

  function original(block) {
    if (block._original === undefined) {
      var lines = [];
      block.querySelectorAll(".cc-l").forEach(function (l) {
        var text = l.lastElementChild;
        lines.push(text ? text.textContent : "");
      });
      block._original = lines.join("\n").replace(/ +$/gm, "");
    }
    return block._original;
  }

  function copy(text, button) {
    function done(ok) {
      var label = button.lastChild;
      var was = label.textContent;
      label.textContent = ok ? " Copied" : " Press Ctrl+C";
      setTimeout(function () { label.textContent = was; }, 1600);
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { fallback(); });
    } else {
      fallback();
    }
    function fallback() {
      var t = el("textarea");
      t.value = text;
      t.setAttribute("readonly", "");
      t.style.position = "fixed";
      t.style.opacity = "0";
      document.body.appendChild(t);
      t.select();
      var ok = false;
      try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
      document.body.removeChild(t);
      done(ok);
    }
  }

  document.querySelectorAll(".cc-code.can-fold").forEach(function (b) { b.classList.add("is-folded"); });

  document.addEventListener("click", function (e) {
    var t = e.target.closest ? e.target.closest("button, a") : null;
    if (!t) return;
    var block = t.closest(".cc-code");
    if (t.classList.contains("cc-unfold") && block) {
      block.classList.remove("is-folded");
      var first = block.querySelector(".cc-l.is-fold");
      if (first) first.scrollIntoView({ block: "nearest" });
      // a longer line may now show: the site looks again at what scrolls sideways
      window.dispatchEvent(new Event("resize"));
      return;
    }
    if (t.classList.contains("cc-copy") && block) {
      copy(codeText(block), t);
      return;
    }
    if (t.classList.contains("cc-edit") && block) {
      toggleEdit(block, t);
      return;
    }
    if (t.classList.contains("cc-run") && block) {
      run(block, t);
      return;
    }
    if (t.classList.contains("cc-tostudio")) {
      openStudio(t.getAttribute("data-step"));
      return;
    }
    if (t.classList.contains("cc-print")) {
      window.print();
    }
  });

  function toggleEdit(block, button) {
    var pre = block.querySelector("pre");
    var area = block.querySelector("textarea.cc-editor");
    if (!area) {
      area = el("textarea", "cc-editor");
      area.spellcheck = false;
      area.setAttribute("autocapitalize", "off");
      area.setAttribute("aria-label", "Edit the program");
      area.hidden = true;
      block.appendChild(area);
      area.addEventListener("keydown", function (e) {
        if (e.key === "Tab" && !e.shiftKey && !area._escaped) {
          e.preventDefault();
          var s = area.selectionStart;
          area.value = area.value.slice(0, s) + "    " + area.value.slice(area.selectionEnd);
          area.selectionStart = area.selectionEnd = s + 4;
        }
        area._escaped = e.key === "Escape";
      });
    }
    if (area.hidden) {
      area.value = original(block);
      area.rows = Math.min(30, area.value.split("\n").length + 1);
      area.hidden = false;
      pre.hidden = true;
      button.textContent = "Undo my changes";
      area.focus();
    } else {
      area.hidden = true;
      pre.hidden = false;
      button.textContent = "Edit";
    }
  }

  /* ------------------------------------------------ Web Studio links */

  function toBase64Url(text) {
    var bytes = new TextEncoder().encode(text), bin = "";
    for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }

  function openStudio(step) {
    var data = document.getElementById("cc-steps");
    if (!data) return;
    var all = JSON.parse(data.textContent);
    var files = all.steps[step];
    if (!files) return;
    var payload = { p: all.project, t: all.title + ", step " + step, f: files };
    var url = "/coding-club/web-studio/#load=" + toBase64Url(JSON.stringify(payload));
    var w = window.open(url, "_blank");
    if (!w) location.href = url;
  }

  /* ------------------------------------------------------- running */

  var py = null, booting = null, active = null;

  var RUNNER = [
    "import sys, time, types",
    "if '/cc' not in sys.path:",
    "    sys.path.insert(0, '/cc')",
    "import turtle, tkinter",
    "def __cc_run(src, kind, ask):",
    "    out = []",
    "    if kind == 'turtle':",
    "        turtle._start()",
    "    else:",
    "        tkinter._start()",
    "    g = {'__name__': '__main__'}",
    "    deadline = [time.time() + 10]",
    "    def _print(*args, sep=' ', end='\\n', **kw):",
    "        out.append(sep.join(str(a) for a in args) + end)",
    "    def _input(prompt=''):",
    "        answer = ask(str(prompt))",
    "        deadline[0] = time.time() + 10",
    "        if answer is None:",
    "            raise KeyboardInterrupt('No answer was typed, so the program stopped.')",
    "        out.append(str(prompt) + str(answer) + '\\n')",
    "        return str(answer)",
    "    import builtins",
    "    old = builtins.print",
    "    builtins.print = _print",
    "    g['input'] = _input",
    "    def guard(frame, event, arg):",
    "        if time.time() > deadline[0]:",
    "            raise TimeoutError('Stopped after 10 seconds. That almost always means a loop with no way out: '",
    "                               'check the condition and anything that should be changing inside it.')",
    "        return guard",
    "    sys.settrace(guard)",
    "    try:",
    "        exec(compile(src, 'your program', 'exec'), g)",
    "    finally:",
    "        sys.settrace(None)",
    "        builtins.print = old",
    "    return ''.join(out)",
    "def __cc_call(fn, *args):",
    "    out = []",
    "    import builtins",
    "    old = builtins.print",
    "    def _print(*a, sep=' ', end='\\n', **kw):",
    "        out.append(sep.join(str(x) for x in a) + end)",
    "    builtins.print = _print",
    "    try:",
    "        fn(*args)",
    "    finally:",
    "        builtins.print = old",
    "    return ''.join(out)"
  ].join("\n");

  function fetchText(url) {
    return fetch(url, { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error("could not load " + url);
      return r.text();
    });
  }

  function boot(say) {
    if (py) return Promise.resolve(py);
    if (booting) return booting;
    if (!window.MskPython) return Promise.reject(new Error("no Python runner on this page"));
    booting = window.MskPython.boot(say).then(function (p) {
      var holder = document.querySelector("[data-pyv]");
      var v = holder ? "?v=" + holder.getAttribute("data-pyv") : "";
      return Promise.all([fetchText("/assets/py/turtle.py" + v), fetchText("/assets/py/tkinter.py" + v)]).then(function (src) {
        try { p.FS.mkdirTree("/cc"); } catch (e) { /* already there */ }
        p.FS.writeFile("/cc/turtle.py", src[0]);
        p.FS.writeFile("/cc/tkinter.py", src[1]);
        p.runPython(RUNNER);
        py = p;
        return p;
      });
    }).catch(function (e) { booting = null; throw e; });
    return booting;
  }

  function cleanTrace(text) {
    var out = [], keep = false;
    String(text).split("\n").forEach(function (l) {
      if (/^Traceback/.test(l)) { out.push(l); keep = false; return; }
      var file = /^\s+File "([^"]*)"/.exec(l);
      if (file) { keep = file[1] === "your program"; if (keep) out.push(l); return; }
      if (/^\s/.test(l)) { if (keep) out.push(l); return; }
      if (l.indexOf("PythonError") === 0) return;
      out.push(l);
      keep = false;
    });
    return out.join("\n").trim();
  }

  function outputFor(block) {
    var out = block.nextElementSibling;
    if (!out || !out.classList.contains("cc-out")) {
      out = el("div", "cc-out");
      block.parentNode.insertBefore(out, block.nextSibling);
    }
    out.innerHTML = "";
    return out;
  }

  function run(block, button) {
    var kind = button.getAttribute("data-run");
    var src = codeText(block);
    var out = outputFor(block);
    var bar = el("div", "cc-out-bar");
    var note = el("span", "cc-out-note", "Starting Python...");
    note.setAttribute("role", "status");
    bar.appendChild(note);
    out.appendChild(bar);
    button.disabled = true;
    if (active && active.stop) active.stop(true);
    boot(function (m) { note.textContent = m; }).then(function (p) {
      note.textContent = "";
      var printed = "", failed = null;
      p.globals.set("__cc_src", src);
      p.globals.set("__cc_kind", kind);
      p.globals.set("__cc_ask", function (prompt) {
        var answer = window.prompt(prompt || "Your program asks:");
        return answer === null ? undefined : answer;
      });
      try {
        printed = p.runPython("__cc_run(__cc_src, __cc_kind, __cc_ask)");
      } catch (e) {
        failed = cleanTrace(e.message || e);
      }
      button.disabled = false;
      var me = { stop: null };
      active = me;
      if (kind === "turtle") showTurtle(p, out, bar, note, me, failed);
      else showTk(p, out, bar, note, me, failed);
      shell(out, printed);
      if (failed) error(out, failed);
    }).catch(function () {
      button.disabled = false;
      note.textContent = "Python could not be loaded here, so this program cannot run on the page. It will run "
        + "in Thonny or IDLE.";
    });
  }

  function shell(out, text) {
    var box = out.querySelector(".cc-out-print");
    if (!text) return;
    if (!box) {
      box = el("pre", "cc-out-print");
      box.setAttribute("aria-label", "What the program printed");
      out.appendChild(box);
    }
    box.textContent += text;
  }

  function error(out, text) {
    var box = el("pre", "cc-out-err", text);
    box.setAttribute("role", "alert");
    out.appendChild(box);
  }

  function toJs(proxy) {
    var v = proxy.toJs({ dict_converter: Object.fromEntries });
    if (proxy.destroy) proxy.destroy();
    return v;
  }

  /* ---------------------------------------------------- the turtle */

  var SHAPES = {
    arrow: [[-10, 0], [10, 0], [0, 10]],
    turtle: [[0, 16], [-2, 14], [-1, 10], [-4, 7], [-7, 9], [-9, 8], [-6, 5], [-7, 1], [-5, -3], [-8, -6], [-6, -8],
             [-4, -5], [0, -7], [4, -5], [6, -8], [8, -6], [5, -3], [7, 1], [6, 5], [9, 8], [7, 9], [4, 7], [1, 10],
             [2, 14]],
    circle: (function () { var p = []; for (var a = 0; a < 360; a += 10) p.push([10 * Math.sin(a * Math.PI / 180), 10 * Math.cos(a * Math.PI / 180)]); return p; })(),
    square: [[10, -10], [10, 10], [-10, 10], [-10, -10]],
    triangle: [[10, -5.77], [0, 11.55], [-10, -5.77]],
    classic: [[0, 0], [-5, -9], [0, -7], [5, -9]],
    blank: []
  };
  var FAMILIES = { arial: "Arial, Helvetica, sans-serif", courier: "'Courier New', monospace",
    times: "'Times New Roman', serif", "comic sans ms": "'Comic Sans MS', cursive", verdana: "Verdana, sans-serif" };

  function showTurtle(p, out, bar, note, me, failed) {
    var rec;
    try {
      rec = toJs(p.runPython("turtle._record()"));
    } catch (e) {
      error(out, cleanTrace(e.message || e));
      return;
    }
    var steps = rec.steps, items = rec.items;
    if (!steps.length && failed) return;
    // the view: centred on the middle of the window, with room for everything
    var mx = 240, my = 180;
    function grow(x, y, r) { mx = Math.max(mx, Math.abs(x) + (r || 0) + 30); my = Math.max(my, Math.abs(y) + (r || 0) + 30); }
    items.forEach(function (it) {
      if (it.kind === "line") { grow(it.x1, it.y1); grow(it.x2, it.y2); }
      else if (it.kind === "fill") it.points.forEach(function (q) { grow(q[0], q[1]); });
      else if (it.kind === "dot") grow(it.x, it.y, it.size / 2);
      else if (it.kind === "text") { var px = it.font[1] * 4 / 3, w = it.text.length * px * 0.56;
        var left = it.align === "left" ? 0 : it.align === "center" ? -w / 2 : -w; grow(it.x + left, it.y); grow(it.x + left + w, it.y + px * 1.15); }
      else grow(it.x, it.y, 18);
    });
    steps.forEach(function (s) { if (s[0] === "turtle") grow(s[2].x, s[2].y, 18); });
    if (mx / my < 4 / 3) mx = my * 4 / 3; else my = mx * 3 / 4;

    var win = el("div", "tw-win");
    var head = el("div", "tk-bar");
    head.innerHTML = '<span class="tw-ico"></span><span class="tk-title"></span><span class="tk-wb"><i class="tk-min"></i><i class="tk-max"></i><i class="tk-x"></i></span>';
    head.querySelector(".tk-title").textContent = rec.title;
    var canvas = el("canvas");
    canvas.setAttribute("role", "img");
    canvas.setAttribute("aria-label", "The turtle's drawing");
    win.appendChild(head);
    win.appendChild(canvas);
    var frame = el("div", "cc-shot cc-live");
    frame.style.setProperty("--dw", "640");
    var pic = el("div", "cc-pic");
    pic.appendChild(win);
    frame.appendChild(pic);
    out.appendChild(frame);

    var skip = el("button", "cc-btn", "Skip to the end");
    skip.type = "button";
    var again = el("button", "cc-btn", "Watch again");
    again.type = "button";
    var close = el("button", "cc-btn", "Close");
    close.type = "button";
    bar.insertBefore(skip, note);
    bar.insertBefore(again, note);
    bar.insertBefore(close, note);
    close.addEventListener("click", function () { me.stop(); out.innerHTML = ""; });

    var ctx = canvas.getContext("2d");
    var ink = document.createElement("canvas");
    var ictx = ink.getContext("2d");
    var W = 0, H = 0, scale = 1;

    function size() {
      var cssW = Math.max(200, canvas.parentNode.clientWidth || 600);
      var cssH = cssW * my / mx;
      var dpr = Math.min(2, window.devicePixelRatio || 1);
      W = Math.round(cssW * dpr); H = Math.round(cssH * dpr);
      canvas.width = ink.width = W;
      canvas.height = ink.height = H;
      canvas.style.width = cssW + "px";
      canvas.style.height = cssH + "px";
      scale = W / (2 * mx);
    }
    function X(x) { return (x + mx) * scale; }
    function Y(y) { return (my - y) * scale; }

    // playback state
    var pos = 0, bg = "#ffffff", turtles = {}, drawn = [], removed = {}, moving = null, timer = 0, last = 0;

    function drawItem(c, it) {
      if (it.kind === "line") {
        c.strokeStyle = it.colour; c.lineWidth = Math.max(1, it.width) * scale; c.lineCap = "round"; c.lineJoin = "round";
        c.beginPath(); c.moveTo(X(it.x1), Y(it.y1)); c.lineTo(X(it.x2), Y(it.y2)); c.stroke();
      } else if (it.kind === "fill") {
        if (it.pending || it.points.length < 3) return;
        c.fillStyle = it.colour; c.beginPath();
        it.points.forEach(function (q, i) { if (i) c.lineTo(X(q[0]), Y(q[1])); else c.moveTo(X(q[0]), Y(q[1])); });
        c.closePath(); c.fill("evenodd");
      } else if (it.kind === "dot") {
        c.fillStyle = it.colour; c.beginPath(); c.arc(X(it.x), Y(it.y), it.size / 2 * scale, 0, Math.PI * 2); c.fill();
      } else if (it.kind === "text") {
        var px = it.font[1] * 4 / 3, style = it.font[2] || "normal";
        c.fillStyle = it.colour;
        c.font = (style.indexOf("italic") >= 0 ? "italic " : "") + (style.indexOf("bold") >= 0 ? "700 " : "400 ")
          + (px * scale) + "px " + (FAMILIES[String(it.font[0]).toLowerCase()] || it.font[0]);
        c.textAlign = it.align === "center" ? "center" : it.align === "right" ? "right" : "left";
        c.textBaseline = "alphabetic";
        c.fillText(it.text, X(it.x - 1), Y(it.y + 0.212 * px));
      } else if (it.kind === "stamp") {
        shape(c, it.x, it.y, it.h, it.shape, it.stretch, it.fill, it.pen, it.outline);
      }
    }
    function shape(c, x, y, h, name, stretch, fill, pen, outline) {
      var pts = SHAPES[name] || SHAPES.classic;
      if (!pts.length) return;
      var a = h * Math.PI / 180, co = Math.cos(a), si = Math.sin(a);
      c.beginPath();
      pts.forEach(function (q, i) {
        var sx = q[0] * stretch[0], sy = q[1] * stretch[1];
        var wx = x + sy * co + sx * si, wy = y + sy * si - sx * co;
        if (i) c.lineTo(X(wx), Y(wy)); else c.moveTo(X(wx), Y(wy));
      });
      c.closePath();
      c.fillStyle = fill; c.fill();
      c.lineWidth = Math.max(1, outline) * scale; c.strokeStyle = pen; c.stroke();
    }
    function redrawInk() {
      ictx.fillStyle = bg; ictx.fillRect(0, 0, W, H);
      drawn.forEach(function (i) { if (!removed[i]) drawItem(ictx, items[i]); });
    }
    function paint() {
      ctx.drawImage(ink, 0, 0);
      if (moving && moving.line) {
        var t = moving.t, it = moving.line;
        drawItem(ctx, { kind: "line", x1: it.x1, y1: it.y1, x2: it.x1 + (it.x2 - it.x1) * t, y2: it.y1 + (it.y2 - it.y1) * t,
                        colour: it.colour, width: it.width });
      }
      Object.keys(turtles).forEach(function (id) {
        var s = turtles[id];
        if (moving && moving.id === id) s = moving.now;
        if (s.visible) shape(ctx, s.x, s.y, s.h, s.shape, s.stretch, s.fill, s.pen, s.outline);
      });
    }
    function reset() {
      pos = 0; bg = "#ffffff"; turtles = {}; drawn = []; removed = {}; moving = null;
      size();
      redrawInk();
    }
    // a move or a turn takes as long as Python's turtle would take at that speed
    function duration(id, from, to, line) {
      var sp = to.speed;
      if (!sp || to.quick) return 0;
      if (from.x !== to.x || from.y !== to.y) {
        var d = Math.hypot(to.x - from.x, to.y - from.y);
        return d / (3 * Math.pow(1.1, sp) * sp) * 16;
      }
      var turn = Math.abs(((to.h - from.h) % 360 + 540) % 360 - 180);
      return turn / (3 * sp) * 16;
    }
    function step(budget) {
      var t0 = performance.now();
      while (pos < steps.length) {
        if (performance.now() - t0 > budget) return;
        var s = steps[pos];
        if (s[0] === "item") {
          var it = items[s[1]];
          var next = steps[pos + 1];
          if (it.kind === "line" && next && next[0] === "turtle" && turtles[next[1]]) {
            var from = turtles[next[1]], to = next[2];
            var ms = duration(next[1], from, to, it);
            if (ms > 0) {
              moving = { id: String(next[1]), from: from, to: to, line: it, index: s[1], start: performance.now(), ms: ms, t: 0, now: from };
              pos += 2;
              return;
            }
          }
          drawn.push(s[1]);
          if (it.kind !== "line" || true) drawItem(ictx, it);
        } else if (s[0] === "turtle") {
          var id = String(s[1]);
          if (turtles[id]) {
            var ms2 = duration(id, turtles[id], s[2]);
            if (ms2 > 0) {
              moving = { id: id, from: turtles[id], to: s[2], line: null, start: performance.now(), ms: ms2, t: 0, now: turtles[id] };
              pos += 1;
              return;
            }
          }
          turtles[id] = s[2];
        } else if (s[0] === "fill") {
          items[s[1]].pending = false;
          redrawInk();
        } else if (s[0] === "clear") {
          drawn.forEach(function (i) { if (String(items[i].t) === String(s[1])) removed[i] = true; });
          redrawInk();
        } else if (s[0] === "bg") {
          bg = s[1];
          redrawInk();
        }
        pos++;
      }
    }
    function finishMove() {
      if (!moving) return;
      if (moving.line) { drawn.push(moving.index); drawItem(ictx, moving.line); }
      turtles[moving.id] = moving.to;
      moving = null;
    }
    // fills become complete only at their own step, so start them all pending
    items.forEach(function (it) { if (it.kind === "fill") it.pending = true; });
    function tick(now) {
      if (me.stopped) return;
      if (moving) {
        var t = Math.min(1, (now - moving.start) / moving.ms);
        var a = moving.from, b = moving.to;
        var dh = ((b.h - a.h) % 360 + 540) % 360 - 180;
        moving.t = t;
        moving.now = Object.assign({}, b, { x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, h: a.h + dh * t });
        if (t >= 1) finishMove();
      }
      if (!moving) step(10);
      paint();
      if (pos < steps.length || moving) timer = requestAnimationFrame(tick);
      else note.textContent = "Finished.";
    }
    function skipAll() {
      finishMove();
      var guard = 0;
      while ((pos < steps.length || moving) && guard++ < 1e7) { step(1e9); finishMove(); }
      paint();
      note.textContent = "Finished.";
    }
    me.stop = function () { me.stopped = true; cancelAnimationFrame(timer); };
    skip.addEventListener("click", function () { cancelAnimationFrame(timer); skipAll(); });
    again.addEventListener("click", function () {
      cancelAnimationFrame(timer);
      items.forEach(function (it) { if (it.kind === "fill") it.pending = true; });
      me.stopped = false;
      reset();
      note.textContent = "";
      timer = requestAnimationFrame(tick);
    });
    reset();
    if (rec.notes && rec.notes.length) note.textContent = rec.notes.join(" ");
    timer = requestAnimationFrame(tick);
    var resizeTimer = 0;
    window.addEventListener("resize", function () {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () { if (!me.stopped) { size(); redrawInk(); paint(); } }, 150);
    });
  }

  /* ------------------------------------------------------- tkinter */

  function showTk(p, out, bar, note, me, failed) {
    var tk = p.pyimport("tkinter");
    var stage = el("div", "cc-shot cc-live");
    var pic = el("div", "cc-pic");
    stage.appendChild(pic);
    out.appendChild(stage);
    var timers = [];
    var close = el("button", "cc-btn", "Close");
    close.type = "button";
    bar.insertBefore(close, note);
    close.addEventListener("click", function () { me.stop(); out.innerHTML = ""; });

    function call(fnName, args) {
      if (me.stopped) return;
      try {
        var text = p.globals.get("__cc_call")(tk[fnName], ...args);
        shell(out, text);
      } catch (e) {
        error(out, cleanTrace(e.message || e));
      }
      draw();
    }
    tk.DIALOG = function (kind, title, message) {
      if (/^ask/.test(kind)) {
        if (kind === "askstring" || kind === "askinteger" || kind === "askfloat") {
          var a = window.prompt(message);
          return a === null ? undefined : a;
        }
        return window.confirm(title + "\n\n" + message);
      }
      window.alert((title ? title + "\n\n" : "") + message);
      return "ok";
    };
    tk.TIMER = function (tid, ms) {
      timers.push(setTimeout(function () { call("_fire", [tid]); }, Math.max(0, ms)));
    };
    // timers the program set while it started, before this hook was there
    if (!failed) {
      try { toJs(tk._pending()).forEach(function (t) { tk.TIMER(t[0], t[1]); }); } catch (e) { /* none */ }
    }
    function sync() {
      pic.querySelectorAll("input.tk-entry").forEach(function (box) {
        try { tk._typed(box.getAttribute("data-tk"), box.value); } catch (e) { /* box gone */ }
      });
    }
    function draw() {
      var html = tk._html(true);
      var focus = document.activeElement && pic.contains(document.activeElement)
        ? document.activeElement.getAttribute("data-tk") : null;
      if (!html) {
        pic.innerHTML = "";
        note.textContent = "The window was closed, so press Run it here to start it again.";
        return;
      }
      var m = /--w:(\d+)/.exec(html);
      stage.style.setProperty("--dw", String((m ? Number(m[1]) : 300) + 40));
      pic.innerHTML = '<div class="tk-stage">' + html + "</div>";
      if (focus) {
        var again = pic.querySelector('[data-tk="' + focus + '"]');
        if (again) again.focus();
      }
    }
    pic.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-tk]");
      if (!b || b.disabled) return;
      sync();
      call("_click", [b.getAttribute("data-tk")]);
    });
    pic.addEventListener("keydown", function (e) {
      var box = e.target.closest("input[data-tk]");
      if (!box || e.key !== "Enter") return;
      sync();
      call("_key", [box.getAttribute("data-tk"), "Return", "\r"]);
    });
    me.stop = function (replaced) {
      me.stopped = true;
      timers.forEach(clearTimeout);
      if (replaced) note.textContent = "Stopped, because another program was started. Press Run it here to start "
        + "this one again.";
    };

    // A game listens for keys, or for clicks on its canvas: the window takes the keyboard once it is clicked,
    // and every key is passed on by its Tk name, pressed and let go of.
    var listens = "";
    try { listens = String(tk._keyboard() || ""); } catch (e) { listens = ""; }
    var KEYSYM = { ArrowLeft: "Left", ArrowRight: "Right", ArrowUp: "Up", ArrowDown: "Down", " ": "space",
                   Enter: "Return", Escape: "Escape", Backspace: "BackSpace" };
    function keysym(e) {
      if (KEYSYM[e.key]) return KEYSYM[e.key];
      if (e.key && e.key.length === 1 && /[A-Za-z0-9]/.test(e.key)) return e.key;
      return null;
    }
    var held = {};
    function letGo() {
      Object.keys(held).forEach(function (k) { delete held[k]; call("_keyup", [k]); });
    }
    if (listens) {
      pic.tabIndex = 0;
      pic.setAttribute("role", "application");
      pic.setAttribute("aria-label", listens === "mouse" ? "The program's window: click in it to play."
        : "The program's window: click it, then play with the keys.");
      pic.addEventListener("keydown", function (e) {
        if (e.target !== pic || e.ctrlKey || e.metaKey || e.altKey) return;
        var k = keysym(e);
        if (!k) return;
        e.preventDefault();
        held[k] = true;
        call("_key", ["", k, e.key.length === 1 ? e.key : (k === "Return" ? "\r" : "")]);
      });
      pic.addEventListener("keyup", function (e) {
        var k = keysym(e);
        if (!k || !held[k]) return;
        delete held[k];
        call("_keyup", [k]);
      });
      pic.addEventListener("blur", letGo);
      pic.addEventListener("pointerdown", function (e) {
        if (!e.target.closest("button, input")) pic.focus({ preventScroll: true });
        var svg = e.target.closest("svg.tk-canvas[data-tk]");
        if (!svg || listens === "keys") return;
        var r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
        if (!r.width || !r.height) return;
        e.preventDefault();
        call("_canvas_click", [svg.getAttribute("data-tk"), (e.clientX - r.left) * vb.width / r.width,
                               (e.clientY - r.top) * vb.height / r.height, e.button === 2 ? 3 : 1]);
      });
      pic.addEventListener("contextmenu", function (e) {
        if (e.target.closest("svg.tk-canvas")) e.preventDefault();
      });
    }
    var notes = toJs(tk._notes());
    if (notes.length) note.textContent = notes.join(" ");
    else if (listens) note.textContent = listens === "mouse" ? "Click in the window to play."
      : "Click the window, then play with the keys" + (listens === "both" ? " and the mouse." : ".");
    draw();
    if (!failed && pic.textContent === "" && !pic.querySelector(".tk-win")) {
      note.textContent = "The program did not open a window.";
    }
  }
})();
