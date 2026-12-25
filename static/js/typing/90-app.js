/* Typing Expert: the screens around the lessons.

   App holds the scene, the sound, the keyboard in use and the screen on show.
   A screen is a node, a camera shot, and what it does with keys. */
var LEVEL_KEYS = { beginner: "b", intermediate: "i", advanced: "a" };
var IS_MAC = /Mac|iPhone|iPad/.test((window.navigator && (navigator.platform || navigator.userAgent)) || "");

function App(root, data) {
  var app = this;
  this.root = root; this.lib = library(data); this.rnd = rngOf((Date.now() ^ Math.floor(Math.random() * 1e9)) >>> 0);
  this.ui = root.querySelector(".ty-ui"); this.keys = root.querySelector(".ty-keys"); this.talk = root.querySelector(".ty-toast"); this.tools = root.querySelector(".ty-tools");
  this.held = {}; this.sticky = false; this.screen = null; this.view = 0; this.settled = false; this.odd = 0; this.toastTimer = 0; this.dare = "0.8";
  this.snd = new Sound(function () { return ME.set.sound; }, function () { return ME.set.voice; });
  if (ME.set.layout === "auto" && !ME.met) ME.set.found = IS_MAC ? "mac" : "uk";
  this.layout = layoutOf(this.layoutId(), ME.set.hands);
  this.newScene(ME.set.view === "flat");
  this.listen(); this.makeTools(); this.askLayout();
}
App.prototype.layoutId = function () { return ME.set.layout === "auto" ? ME.set.found : ME.set.layout; };
App.prototype.isCalm = function () { return ME.set.calm === null ? !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) : ME.set.calm; };
App.prototype.worldFor = function (id) { return ME.set.world === "auto" ? id || "isles" : ME.set.world; };

/* ------------------------------------------------------------- the scene */
App.prototype.newScene = function (simple) {
  var app = this, old = this.scene, shot = old ? old.shot : "hero", world = old ? old.want : "isles";
  if (old) { old.destroy(); old.canvas.remove(); }
  this.scene = makeScene(this.root, this.layout, {
    simple: simple, calm: this.isCalm(), skin: ME.set.skin, world: world,
    frame: function (dt) { if (app.screen && app.screen.frame) app.screen.frame(dt); },
    lost: function () { app.newScene(true); },
    slow: function () { ME.set.view = "flat"; saveMe(); app.newScene(true); app.toast("This computer finds 3D hard work, so here is the simple view. You can change it in Settings."); }
  });
  this.scene.setShot(shot); this.fit(); this.scene.setHands(ME.set.glass); this.pointer(this.scene.canvas);
  if (document.fonts && document.fonts.ready) { var s = this.scene; Promise.all(["600 40px Poppins", "700 40px Poppins"].map(function (f) { return document.fonts.load(f); })).then(function () { if (!s.dead) s.fresh(); }, function () {}); }
  if (this.onView !== false) this.scene.start();
  if (this.screen && this.screen.remade) this.screen.remade(this.scene);
};
App.prototype.newLayout = function () {
  this.layout = layoutOf(this.layoutId(), ME.set.hands); this.scene.setLayout(this.layout); this.scene.setHands(ME.set.glass);
};
/* The camera a step would like, unless the student has chosen their own. */
App.prototype.shot = function (name) { this.want = name; return this.view === 1 ? "top" : this.view === 2 ? "side" : name; };

/* ----------------------------------------------------------------- screens */
App.prototype.show = function (s) {
  var old = this.screen, app = this;
  if (old && old.leave) old.leave();
  this.screen = s; s.at = nowMs(); this.scene.heat(null); this.scene.show(null);
  this.ui.textContent = ""; this.ui.appendChild(s.node); this.root.setAttribute("data-screen", s.name);
  this.scene.setWorld(this.worldFor(s.world)); this.snd.world(this.worldFor(s.world));
  if (s.shot) { this.scene.straighten(); this.scene.setShot(s.shot); }
  this.fit(); if (this.sizes) { this.sizes.disconnect(); this.sizes.observe(this.root); Array.prototype.forEach.call(this.ui.querySelectorAll(".ty-gap, .ty-card, .ty-paper"), function (n) { app.sizes.observe(n); }); }
  if (this.settled && !s.keepFocus) { var h = s.node.querySelector("h2, h3") || this.root; h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); }
  if (this.settled) this.lookAt();
  this.settled = true;
  if (s.shown) s.shown();
};
/* Every screen but the map and the game leaves a gap for the keyboard. Where a long
   card pushes it below the fold, the keyboard fills what can be seen of the gap, or
   waits where the gap will be when the page is scrolled down to it. */
App.prototype.fit = function () {
  var gap = this.ui.querySelector(".ty-gap"), H = this.scene.high, u, g, over;
  if (!gap || !gap.offsetHeight) return this.scene.frameIn(null);
  u = this.ui.getBoundingClientRect(); g = gap.getBoundingClientRect(); over = g.bottom - u.top > H + 4 ? u.height - H : 0;
  if (window.getComputedStyle(gap).position === "sticky") { over = 0; u = { left: u.left, right: u.right, top: this.scene.canvas.getBoundingClientRect().top }; }
  if (over && H - (g.top - u.top) > 130) over = 0;
  this.scene.frameIn({ l: Math.max(0, g.left - u.left), r: Math.max(0, u.right - g.right), t: Math.max(0, g.top - u.top - over), b: Math.max(0, H - (g.bottom - u.top - over)) });
};
/* Bring the stage into view when a screen opens and the page has been scrolled away from it. */
App.prototype.lookAt = function () { var r = this.root.getBoundingClientRect(); if (r.top < -20 || r.top > 160) this.root.scrollIntoView({ block: "start", behavior: this.isCalm() ? "auto" : "smooth" }); };
/* The card over a paused flight or game. With no list, it is put away. */
App.prototype.pauseBox = function (node, veil, note, list, link) {
  var t = el("h2", { tabindex: "-1", text: "Paused" });
  Array.prototype.forEach.call(node.children, function (c) { if (c !== veil) c.inert = !!list; });
  veil.hidden = !list; veil.textContent = "";
  if (!list) return;
  veil.appendChild(el("div", { "class": "ty-pause", role: "dialog", "aria-label": "Paused" }, [t, note ? el("p", { text: note }) : null, el("div", { "class": "ty-col" }, list), link ? this.linkButton(link) : null]));
  t.focus({ preventScroll: true });
};
App.prototype.focusKeys = function () { this.keys.focus({ preventScroll: true }); };
App.prototype.address = function (hash) { try { history.replaceState(null, "", hash || location.pathname + location.search); } catch (e) { /* only the address bar */ } };
App.prototype.toast = function (text, act) {
  var t = this.talk; t.textContent = text; t.classList.add("is-up"); clearTimeout(this.toastTimer);
  if (act) t.appendChild(keycap(act[0], { cls: "is-small", act: function () { t.classList.remove("is-up"); act[1](); } }));
  this.toastTimer = setTimeout(function () { t.classList.remove("is-up"); setTimeout(function () { if (!t.classList.contains("is-up")) t.textContent = ""; }, 400); }, act ? 9000 : 5200);
};
App.prototype.linkButton = function (hash) {
  var b = keycap("Copy the link to this", { cls: "is-small is-plain", icon: "i-link", act: function () {
    var url = location.origin + location.pathname + hash, say = function (t) { b.querySelector(".ty-cap-t").textContent = t; };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(function () { say("Link copied"); }, function () { say(url); }); else say(url);
  } });
  return b;
};

/* -------------------------------------------------------------- keys */
App.prototype.onButton = function (e) { return !!(e.target && e.target.closest && e.target !== this.keys && e.target.closest("button, a, input, select, textarea, summary, [role=dialog] [tabindex='0'], .ty-line-chart")); };
/* The character a key makes, even where the browser will not say (accent keys wait for a second press). */
App.prototype.charOf = function (e) {
  var joined = this.dead; this.dead = e.key === "Dead";
  // the letter after an accent key arrives with the accent on it: the plain letter is what was typed
  if (e.key && e.key.length === 1) return joined && !this.layout.byChar[e.key] ? e.key.normalize("NFD").charAt(0) : e.key;
  if (e.key === "Enter") return "\n";
  if (/^(Dead|Unidentified|Process|Compose)$/.test(e.key || "")) { var k = this.layout.byCode[e.code]; return k && k.base ? (e.shiftKey ? k.shift : k.base) : null; }
  return null;
};
App.prototype.codeOf = function (e, ch) { if (e.code && this.layout.byCode[e.code]) return e.code; var w = ch && wayTo(this.layout, ch); return w ? w.code : e.code || ""; };
App.prototype.listen = function () {
  var app = this, root = this.root;
  function ours(e) { return root.contains(e.target) || (e.target === document.body && app.onView !== false); }
  document.addEventListener("keydown", function (e) {
    if (!ours(e) || e.isComposing) return;
    if (e.code === "ShiftLeft" || e.code === "ShiftRight") { app.held[e.code] = true; app.scene.down(e.code); return; }
    var typed = e.target.matches && e.target.matches("textarea, input:not(.ty-keys)"), ch = app.charOf(e), code = app.codeOf(e, ch), s = app.screen;
    if (typed) { if (e.key === "Escape" && s && s.back) { e.preventDefault(); s.back(); } return; }
    if (e.ctrlKey || e.metaKey) { if (!(e.key === "Backspace" || (e.altKey && ch !== null))) return; }
    if (code && e.key !== "Tab") { app.scene.down(code); setTimeout(function () { if (!e.repeat) app.scene.up(code); }, 700); }
    if (!e.repeat) app.checkLayout(e, ch);
    if (!s) return;
    if (s.onKey) return s.onKey(e, ch, code);
    app.menuKey(e, ch, code);
  });
  document.addEventListener("keyup", function (e) { if (e.code === "ShiftLeft" || e.code === "ShiftRight") app.held[e.code] = false; app.scene.up(e.code); });
  // some keyboards lose the end of a Shift press when both are held: ask again when any key moves
  document.addEventListener("keydown", function (e) { if (!e.shiftKey && e.key !== "Shift") { app.held.ShiftLeft = app.held.ShiftRight = false; app.scene.up("ShiftLeft"); app.scene.up("ShiftRight"); } }, true);
  window.addEventListener("blur", function () { app.held = {}; app.scene.allUp(); if (app.screen && app.screen.pause) app.screen.pause(); });
  this.keys.addEventListener("blur", function (e) { if (!e.relatedTarget && document.hasFocus() && app.screen && app.screen.pause) setTimeout(function () { if (document.activeElement === document.body) app.screen.pause && app.screen.pause(); }, 60); });
  this.keys.addEventListener("input", function () { app.keys.value = ""; });
  document.addEventListener("visibilitychange", function () { if (document.hidden) { app.scene.stop(); if (app.screen && app.screen.pause) app.screen.pause(); } else if (app.onView !== false) app.scene.start(); });
  if (window.IntersectionObserver) new IntersectionObserver(function (es) { app.onView = es[es.length - 1].isIntersecting; if (app.onView && !document.hidden) app.scene.start(); else app.scene.stop(); }, { threshold: 0.02 }).observe(root);
  function resized() { app.scene.resize(); app.fit(); if (app.screen && app.screen.sized) app.screen.sized(); }
  if (window.ResizeObserver) { this.sizes = new ResizeObserver(resized); this.sizes.observe(root); } else window.addEventListener("resize", resized);
  window.addEventListener("hashchange", function () { app.open(location.hash); });
  root.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest('a[href^="#"]'); if (a) { e.preventDefault(); app.open(a.getAttribute("href"), true); } });
  document.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest("a[data-ty]"); if (a && !root.contains(a)) { e.preventDefault(); app.open(a.getAttribute("href"), true); app.lookAt(); } });
};
/* On a menu, the hint on a button is the key that presses it. Any other key just plays the 3D keyboard. */
App.prototype.menuKey = function (e, ch, code) {
  var s = this.screen, b, name;
  if (e.key === "Escape") { if (s.back) { e.preventDefault(); s.back(); } return; }
  if (this.onButton(e) && (e.key === "Enter" || ch === " " || /^Arrow/.test(e.key))) return;
  name = e.key === "Backspace" ? "backspace" : ch === "\n" ? "enter" : ch === null ? "" : ch.toLowerCase();
  if (!name || e.altKey) return;
  if (e.repeat || nowMs() - s.at < (s.hold || 250)) { if (ch === "\n" || ch === " ") e.preventDefault(); return; }
  b = Array.prototype.filter.call(this.ui.querySelectorAll("[data-key]"), function (n) { return n.getAttribute("data-key") === name && !n.disabled; })[0];
  if (b) { e.preventDefault(); b.click(); return; }
  if (ch === null || ch === "\n" || /[\/\t]/.test(ch)) return;
  if (ch === " ") e.preventDefault();
  this.scene.show(null); this.scene.good(wayTo(this.layout, ch), ch); this.scene.travel(1, EACH); this.snd.key(ch === " ");
};
/* The picture should match the keyboard on the desk. Learn which it is from what its keys really type. */
App.prototype.askLayout = function () {
  var app = this;
  if (ME.set.layout !== "auto" || !(navigator.keyboard && navigator.keyboard.getLayoutMap)) return;
  navigator.keyboard.getLayoutMap().then(function (m) {
    var hash = m.get("Backslash"), id = hash === "#" ? "uk" : hash === "\\" ? (IS_MAC ? (m.get("IntlBackslash") === "\u00a7" ? "mac" : "us") : "us") : null;
    if (!id) return;
    ME.met = 1; if (id !== ME.set.found) { ME.set.found = id; app.newLayout(); if (app.screen && app.screen.remade) app.screen.remade(app.scene); }
    saveMe();
  }, function () {});
};
var ALL_LAYOUTS = {};
function fitsLayout(id, code, ch) { var L = ALL_LAYOUTS[id] || (ALL_LAYOUTS[id] = layoutOf(id, "both")), k = L.byCode[code]; return !k || !k.base || k.base.toLowerCase() === ch.toLowerCase() || k.shift.toLowerCase() === ch.toLowerCase(); }
App.prototype.checkLayout = function (e, ch) {
  if (ME.set.layout !== "auto" || !e.code || !ch || ch === "\n" || e.altKey || e.key.length !== 1 || fitsLayout(this.layout.id, e.code, ch)) return;
  var id = (IS_MAC ? ["mac", "us", "uk"] : ["uk", "us", "mac"]).filter(function (x) { return fitsLayout(x, e.code, ch); })[0];
  if (id && !/^Key/.test(e.code)) { ME.set.found = id; ME.met = 1; saveMe(); this.newLayout(); if (this.screen && this.screen.remade) this.screen.remade(this.scene); this.toast("Your keyboard is " + (id === "uk" ? "a UK" : id === "us" ? "a US" : "a UK Mac") + " one, so the picture has changed to match."); return; }
  if (!id && ++this.odd === 3) this.toast("This computer is not set to a QWERTY keyboard, so its keys will not match the picture.");
};

/* ------------------------------------------------- touch, mouse and view */
App.prototype.pointer = function (c) {
  var app = this, from = null;
  c.addEventListener("mousedown", function (e) { e.preventDefault(); });
  c.addEventListener("pointerdown", function (e) { from = { x: e.clientX, y: e.clientY, px: e.clientX, py: e.clientY, moved: false, t: nowMs() }; try { c.setPointerCapture(e.pointerId); } catch (x) { /* fine without */ } });
  c.addEventListener("pointermove", function (e) {
    if (!from) return;
    if (Math.abs(e.clientX - from.x) + Math.abs(e.clientY - from.y) > 9) from.moved = true;
    if (from.moved) app.scene.orbit((from.px - e.clientX) * 0.006, (e.clientY - from.py) * (e.pointerType === "touch" ? 0 : 0.005));
    from.px = e.clientX; from.py = e.clientY;
  });
  c.addEventListener("pointercancel", function () { from = null; });
  c.addEventListener("pointerup", function (e) {
    var f = from, r = c.getBoundingClientRect(), code; from = null;
    if (!f || f.moved) return;
    code = app.scene.pick(e.clientX - r.left, e.clientY - r.top); if (code) app.tapKey(code);
  });
  c.addEventListener("dblclick", function () { app.scene.straighten(); });
  c.addEventListener("wheel", function (e) { if (document.fullscreenElement !== app.root) return; e.preventDefault(); app.scene.zoom(e.deltaY > 0 ? 1.06 : 0.94); }, { passive: false });
};
/* A key on the 3D keyboard, pressed with a finger or the mouse. Shift stays down for one key. */
App.prototype.tapKey = function (code) {
  var k = this.layout.byCode[code], s = this.screen, app = this, ch;
  if (!k) return;
  this.scene.down(code); setTimeout(function () { if (!(app.sticky && /^Shift/.test(code))) app.scene.up(code); }, 130);
  if (/^Shift/.test(code)) { this.sticky = !this.sticky; this.held = {}; if (this.sticky) this.held[code] = true; return; }
  ch = code === "Enter" ? "\n" : k.base ? (this.sticky ? k.shift : k.base) : null;
  var fake = { key: code === "Backspace" ? "Backspace" : ch === "\n" ? "Enter" : ch || code, code: code, target: this.keys, preventDefault: function () {}, stopPropagation: function () {} };
  if (s && s.onKey) s.onKey(fake, ch, code); else if (ch && ch !== "\n") { this.scene.show(null); this.scene.good(wayTo(this.layout, ch), ch); this.snd.key(ch === " "); }
  if (this.sticky) { this.sticky = false; this.held = {}; this.scene.up("ShiftLeft"); this.scene.up("ShiftRight"); }
};
App.prototype.makeTools = function () {
  var app = this, views = ["Best view", "From above", "From the side"], sounds = { off: "Sound off", keys: "Key sounds", tune: "Play a tune" };
  function tool(name, text, act) { var b = el("button", { type: "button", "class": "ty-tool", on: { click: function () { act(); if (app.screen && app.screen.keepFocus) app.focusKeys(); }, mousedown: function (e) { e.preventDefault(); } } }, [icon(name), el("span", { text: text })]); b.title = text; app.tools.appendChild(b); return b; }
  function set(b, name, text) { b.replaceChildren(icon(name), el("span", { text: text })); b.title = text; }
  var v = tool("i-eye", views[0], function () { app.view = (app.view + 1) % 3; app.scene.straighten(); app.scene.setShot(app.view === 1 ? "top" : app.view === 2 ? "side" : app.want || "learn"); set(v, "i-eye", views[app.view]); });
  var s = tool(ME.set.sound === "off" ? "i-mute" : "i-sound", sounds[ME.set.sound], function () { var list = OPTIONS.sound; app.choose("sound", list[(list.indexOf(ME.set.sound) + 1) % 3]); app.snd.key(); });
  this.soundTool = function () { set(s, ME.set.sound === "off" ? "i-mute" : "i-sound", sounds[ME.set.sound]); };
  if (document.fullscreenEnabled) {
    var f = tool("i-full", "Full screen", function () { if (document.fullscreenElement) document.exitFullscreen(); else app.root.requestFullscreen().catch(function () {}); });
    document.addEventListener("fullscreenchange", function () { var on = document.fullscreenElement === app.root; set(f, "i-full", on ? "Leave full screen" : "Full screen"); app.scene.resize(); if (app.screen && app.screen.keepFocus) app.focusKeys(); });
  }
};
/* Change one setting, everywhere at once. */
App.prototype.choose = function (k, v) {
  ME.set[k] = v; saveMe();
  if (k === "layout" || k === "hands") this.newLayout();
  if (k === "view") this.newScene(v === "flat");
  if (k === "glass") this.scene.setHands(v);
  if (k === "skin") this.scene.setSkin(v);
  if (k === "calm") this.scene.calm = this.isCalm();
  if (k === "world") this.scene.setWorld(this.worldFor(this.screen && this.screen.world));
  if (k === "sound") this.soundTool();
  if (k === "size") this.root.setAttribute("data-size", v);
  if (k === "voice" && v) this.snd.say("Hello. I will read each step to you.");
};

/* --------------------------------------------------------- the course */
App.prototype.level = function (id) { return this.lib.levels.filter(function (l) { return l.id === id; })[0]; };
function lessonsOf(lv) { return [].concat.apply([], lv.parts.map(function (p) { return p[1]; })).concat([lv.test]); }
App.prototype.find = function (id) {
  var out = null;
  this.lib.levels.forEach(function (lv) { lessonsOf(lv).forEach(function (l, i, all) { if (l.id === id) out = { level: lv, lesson: l, next: all[i + 1] || null, test: l === lv.test }; }); });
  return out;
};
/* What to do next: the first lesson without a star, from the level last used. */
App.prototype.nextUp = function () {
  var here = this.find(ME.last), from = here ? this.lib.levels.indexOf(here.level) : ME.place ? this.lib.levels.indexOf(this.level(ME.place)) : 0, out = null, i;
  for (i = Math.max(0, from); i < 3 && !out; i++) lessonsOf(this.lib.levels[i]).forEach(function (l) { if (!out && !starsOf(l.id)) out = l; });
  return out;
};
/* The letters this student has been taught, or all of them once they are past Beginner. */
App.prototype.letters = function () {
  var known = "", past = false;
  this.lib.levels.forEach(function (lv, n) { lessonsOf(lv).forEach(function (l) { if (!starsOf(l.id)) return; if (n || l.id === "b19" || l.id === "btest") past = true; if (l["new"]) known += l["new"]; }); });
  if (past || (ME.place && ME.place !== "beginner")) return "abcdefghijklmnopqrstuvwxyz";
  return known.replace(/[^a-z]/g, "");
};
App.prototype.weak = function (n) { return tricky(ME.mem, n || 5, 6).map(function (x) { return x.ch; }); };
