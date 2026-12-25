// Tests Typing Expert in the built pages, in Chromium.
//
// tools/check_typing.mjs checks its lessons, marking and game rules without a
// browser. This proves the course on the page:
//   lessons   a robot that only reads the screen plays every lesson of every
//             level to its results, on a laptop, a tablet, a phone and a big
//             screen, and the next letter is always in view;
//   slips     wrong keys, Backspace, Caps Lock, pausing, leaving and trying again;
//   practice  the one minute check, warm up, tricky keys, dictation, speed tests
//             with a ghost, and a student's own text;
//   game      the comet game, from its first wave to its results;
//   settings  every choice, what is remembered after a reload, and clearing it;
//   touch     every key of the picture can be tapped, in both views;
//   look      every screen at seven sizes: nothing is cut off, covered or
//             overlapping, and no card hides the keyboard;
//   simple    a browser with no 3D graphics, and one that asks for less movement;
//   print     the certificate prints alone, on one page;
//   links     every way in from the rest of the site, and every address.
//
// Needs a build in dist/ (python3 build.py) and Playwright with Chromium.
// Run from the repository root: node tools/check_typing_pages.mjs
// With --axe=path/to/axe.min.js it also runs the axe accessibility rules on
// every screen. With --shots=folder it saves a picture of each screen.
// --only=lessons,look runs some parts.
import fs from "fs";
import http from "http";
import path from "path";
import { createRequire } from "module";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const arg = (n) => (process.argv.find((a) => a.startsWith(`--${n}=`)) || "").slice(n.length + 3);
const DIST = path.resolve(arg("dist") || path.join(ROOT, "dist"));
const AXE = arg("axe"), SHOTS = arg("shots"), ONLY = arg("only").split(",").filter(Boolean);
const PAGE = "/typing-expert/", ABC = "abcdefghijklmnopqrstuvwxyz";

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".jpg": "image/jpeg",
                ".json": "application/json", ".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2" };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p.endsWith("/")) p += "index.html";
  const file = path.join(DIST, p);
  if (!file.startsWith(DIST) || !fs.existsSync(file)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
  fs.createReadStream(file).pipe(res);
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const BASE = "http://127.0.0.1:" + server.address().port;

const problems = [], notes = [];
let features = 0;
const bad = (where, what) => { const t = where + ": " + what; if (problems.length < 60 && !problems.includes(t)) problems.push(t); };
const ok = (cond, name) => { if (cond) features += 1; else bad("feature", name); return !!cond; };

/* ------------------------------------------------------- inside the page */
// Drawing 3D without a graphics chip is slow, so the parts that test the rules
// leave the drawing out. fast runs the page's clock that many times as fast, so
// that a three minute test takes seconds; every speed is still worked out by
// the page from its own clock.
const SETUP = ({ fast, store, flat, voice }) => {
  if (store && !localStorage.getItem("mskprod:typing")) localStorage.setItem("mskprod:typing", JSON.stringify(store));
  if (fast > 1) {
    const now = performance.now.bind(performance), later = window.setTimeout.bind(window), raf = window.requestAnimationFrame.bind(window);
    performance.now = () => 1e6 + now() * fast; window.setTimeout = (f, ms, ...a) => later(f, (ms || 0) / fast, ...a); window.requestAnimationFrame = (f) => raf(() => f(performance.now()));
  }
  if (flat) { const was = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k, ...r) { return /webgl/.test(k) ? null : was.call(this, k, ...r); }; }
  if (voice) { window.spoken = []; window.speechSynthesis.speak = (u) => window.spoken.push(u.text); }
  window.blank = true;
  const gl = window.WebGL2RenderingContext && WebGL2RenderingContext.prototype;
  if (gl) ["clear", "drawArrays", "drawElements", "drawArraysInstanced", "drawElementsInstanced"].forEach((n) => { const was = gl[n]; gl[n] = function (...a) { if (!window.blank) return was.apply(this, a); }; });
  const at = (s) => document.querySelector("#ty " + s), sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  window.T = {
    sleep,
    get app() { return window.__typing.app; },
    screen: () => document.getElementById("ty").getAttribute("data-screen"),
    /* A key press, sent to whatever has the focus, as a real keyboard would. */
    press(ch, o = {}) {
      const L = this.app.layout, R = document.getElementById("ty"), on = document.activeElement && R.contains(document.activeElement) ? document.activeElement : document.body;
      const w = L.byChar[ch], k = L.byCode[w.code], held = w.shift || o.shift, side = o.side || k.shiftWith;
      const fire = (type, key, code, shift) => on.dispatchEvent(new KeyboardEvent(type, { key, code, shiftKey: shift, altKey: !!w.alt, modifierCapsLock: !!o.caps, bubbles: true, cancelable: true }));
      if (held) fire("keydown", "Shift", side, true);
      fire("keydown", o.key || (ch === "\n" ? "Enter" : ch), w.code, !!held); fire("keyup", o.key || ch, w.code, !!held);
      if (held) fire("keyup", "Shift", side, false);
    },
    /* The key the screen is asking for, read from the screen. */
    asked() {
      const n = at(".ty-c.is-next"), f = at(".ty-face"), t = at(".ty-ticks .is-now"), c = at(".ty-chip:not(.is-on)");
      if (n) return n.textContent[0] === "\u21b5" ? "\n" : n.textContent[0];
      if (f) return f.textContent === "Space" ? " " : /^[A-Z]$/.test(f.textContent) ? f.textContent.toLowerCase() : f.textContent;
      if (t) return " ";
      return c ? c.firstChild.textContent.toLowerCase() : null;
    },
    /* Is the letter to type next inside the box that shows the line? */
    unseen() {
      const n = at(".ty-c.is-next"), b = at(".ty-line"); if (!n || !b) return "";
      const roll = at(".ty-roll"); roll.style.transition = "none"; const a = n.getClientRects()[0], r = b.getBoundingClientRect(), p = at(".ty-paper").getBoundingClientRect(); roll.style.transition = "";
      return a.left >= Math.max(r.left, p.left) - 1 && a.right <= Math.min(r.right, p.right) + 1 && a.top >= r.top - 3 && a.bottom <= r.bottom + 3 ? "" : `the next letter is out of sight (${[a.left - r.left, r.right - a.right, a.top - r.top, r.bottom - a.bottom].map(Math.round)})`;
    },
    /* Words on the screen, without the line being typed. */
    words() {
      const c = document.querySelector("#ty .ty-ui").cloneNode(true); c.querySelectorAll(".ty-line, .ty-face, .ty-key-cap, .ty-sky, .ty-slips b, kbd, textarea, input").forEach((n) => n.remove());
      const s = []; const w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT); while (w.nextNode()) if (w.currentNode.data.trim()) s.push(w.currentNode.data.trim());
      c.querySelectorAll("[aria-label], [title]").forEach((n) => s.push(n.getAttribute("aria-label") || n.getAttribute("title"))); return s;
    },
    /* Play the flight on show to its end. wpm is the robot's speed; every wrong-th press misses.
       own is what the robot's own stopwatch says of each step: by its last key, and by the clock on show. */
    async play(o = {}) {
      const gap = 12000 / (o.wpm || 60), out = { steps: [], bad: [], words: [], own: [] }; let n = 0, idle = 0, title = "", next = 0, hits = [], secs = 0;
      const lap = () => { if (hits.length > 1) out.own.push(12000 * (hits.length - 1) / (hits[hits.length - 1] - hits[0])); if (secs && hits.length) out.own.push(hits.filter((t) => t <= hits[0] + secs * 1000).length * 12 / secs); hits = []; };
      for (;;) {
        if (this.screen() !== "fly") break;
        const go = at(".ty-paper .ty-cap.is-go"); if (go && o.again) return out; if (go) { out.again = true; await sleep(700); go.click(); await sleep(300); continue; }
        const h = at(".ty-h").textContent; if (h !== title) { lap(); title = h; out.steps.push(h); out.words.push(...this.words()); next = performance.now(); const t = at(".ty-hud .is-time"), c = t && !t.hidden && /(\d+):(\d\d)/.exec(t.textContent), g = at(".ty-gap").getBoundingClientRect(); secs = c ? c[1] * 60 + +c[2] : 0; out.gap = Math.min(out.gap || 9999, g.height); }
        if (o.until && o.until(h, n)) return out;
        const ch = this.asked(); if (ch === null) { if (++idle > 3000) { out.bad.push(`nothing is asked for in "${h}"`); break; } await sleep(40); continue; }
        idle = 0; n++; if (n % 7 === 0 || n < 40) { const u = this.unseen(); if (u) out.bad.push(`${u} in "${h}"`); }
        const miss = o.wrong && n % o.wrong === 0, on = at(".ty-c.is-next"), t = performance.now(); this.press(miss ? (ch === "x" ? "z" : "x") : ch); if (!on || at(".ty-c.is-next") !== on) hits.push(t);
        // held up by a busy computer, it catches up, as long as the wait was a short one
        next = Math.max(next + gap, performance.now() - 3000); const wait = next - performance.now(); if (wait > 0 || n % 30 === 0) await sleep(Math.max(0, wait));
      }
      lap(); out.keys = n; for (let i = 0; i < 100 && this.screen() === "fly"; i++) await sleep(50);
      out.words.push(...this.words()); return out;
    },
    results() {
      const t = (s) => { const n = at(s); return n ? n.textContent : ""; };
      return { screen: this.screen(), title: t(".ty-result h2"), stars: document.querySelectorAll("#ty .ty-stars.is-big .is-on").length, hero: t(".ty-hero-n b"), unit: t(".ty-hero-n span"), note: t(".ty-note"), advice: t(".ty-advice"), go: t(".ty-result .is-go .ty-cap-t"),
        tiles: Object.fromEntries([...document.querySelectorAll("#ty .ty-tile")].map((n) => [n.querySelector("dt").textContent, n.querySelector("dd b").textContent])) };
    },
    /* Words that are hard to tell from the card behind them. (axe skips anything that lets clicks through.) */
    faint() {
      const c = document.createElement("canvas"), g = c.getContext("2d", { willReadFrequently: true }); c.width = c.height = 1;
      const rgb = (v, under) => { g.fillStyle = under; g.fillRect(0, 0, 1, 1); g.fillStyle = v; g.fillRect(0, 0, 1, 1); return [...g.getImageData(0, 0, 1, 1).data].slice(0, 3); }, alpha = (v) => { g.clearRect(0, 0, 1, 1); g.fillStyle = v; g.fillRect(0, 0, 1, 1); return g.getImageData(0, 0, 1, 1).data[3] / 255; };
      const lum = (a) => { const l = a.map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; }); return 0.2126 * l[0] + 0.7152 * l[1] + 0.0722 * l[2]; };
      const out = [], w = document.createTreeWalker(document.getElementById("ty"), NodeFilter.SHOW_TEXT);
      while (w.nextNode()) {
        const n = w.currentNode.parentElement; if (!w.currentNode.data.trim() || n.closest("svg, noscript, script, style, .sr-only, [hidden], .is-blind")) continue;
        const r = n.getBoundingClientRect(), s = getComputedStyle(n); if (r.width < 3 || r.height < 3 || s.visibility === "hidden" || s.clipPath !== "none") continue;
        let b = n, back = null; const layers = []; while (b && b.id !== "ty" && !back) { const t = getComputedStyle(b), paint = t.backgroundImage !== "none" ? (/rgba?\([^)]*\)|color\([^)]*\)/g.exec(t.backgroundImage) || [""])[0] : ""; [paint, t.backgroundColor].forEach((v) => { const a = !back && v ? alpha(v) : 0; if (a > 0.02) layers.push(v); if (a > 0.6) back = v; }); if (getComputedStyle(b).opacity < 0.5) break; b = b.parentElement; }
        if (!back) continue;
        for (const under of ["#000", "#fff"]) { const base = layers.reduceRight((u, v) => rgb(v, `rgb(${u})`), rgb(under, under)), hex = `rgb(${base})`, ink = rgb(s.color, hex), a = lum(base), z = lum(ink), ratio = (Math.max(a, z) + 0.05) / (Math.min(a, z) + 0.05), big = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.6 && s.fontWeight >= 700); if (ratio < (big ? 3 : 4.5) && !n.closest("button:disabled, input:disabled + label")) { out.push(`"${w.currentNode.data.trim().slice(0, 24)}" is faint, ${ratio.toFixed(1)} to 1`); break; } }
      }
      return [...new Set(out)].slice(0, 5);
    },
    /* Let the camera arrive, then list everything wrong with how the screen is set out. */
    look() {
      const R = document.getElementById("ty"), S = this.app.scene, out = [], name = (n) => (n.className && n.className.baseVal === undefined ? "." + String(n.className).split(" ")[0] : n.tagName.toLowerCase()) + ` "${(n.textContent || n.getAttribute("aria-label") || "").trim().slice(0, 24)}"`;
      this.app.fit(); for (let i = 0; i < 90; i++) S.step(0.05);
      const seen = (n) => { const r = n.getBoundingClientRect(), s = getComputedStyle(n); return r.width > 2 && r.height > 2 && s.visibility !== "hidden" && s.opacity !== "0" && s.clipPath === "none" && !n.closest("[hidden], .sr-only, [inert]"); };
      if (document.documentElement.scrollWidth > window.innerWidth + 1) out.push(`the page scrolls sideways (${document.documentElement.scrollWidth})`);
      const box = R.getBoundingClientRect(), all = [...R.querySelectorAll(".ty-ui *, .ty-tools *, .ty-title *")].filter(seen);
      all.filter((n) => !n.closest(".ty-sky, .ty-veil, .ty-line, svg, .ty-table-in, .ty-tip") && !n.matches(".ty-gap")).forEach((n) => { const r = n.getBoundingClientRect(); if (r.left < box.left - 1 || r.right > box.right + 1) out.push(`${name(n)} sticks out of the page`); });
      all.filter((n) => n.matches("button, h2, h3, p, legend, label, dt, dd, small, .ty-key-n, .ty-key-cap, .ty-chip, .ty-card, .ty-paper, td, th, li") && !n.closest(".ty-sky")).forEach((n) => { if (n.clientWidth && n.scrollWidth > n.clientWidth + 2 && !n.querySelector(".ty-line")) out.push(`${name(n)} is cut off (${n.scrollWidth} in ${n.clientWidth})`); });
      const buttons = all.filter((n) => n.matches("button, .ty-cap, .ty-choice label, summary, textarea, .ty-field input"));
      buttons.forEach((n, i) => {
        const a = n.getBoundingClientRect(); if ((a.width < 24 || a.height < 24) && !n.matches("summary")) out.push(`${name(n)} is too small to press (${Math.round(a.width)} by ${Math.round(a.height)})`);
        buttons.slice(i + 1).forEach((m) => { if (n.contains(m) || m.contains(n)) return; const b = m.getBoundingClientRect(), w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top); if (w > 1 && h > 1 && !n.closest(".ty-veil") && !m.closest(".ty-veil")) out.push(`${name(n)} and ${name(m)} overlap`); });
      });
      // the keyboard: in its gap, big enough, with nothing on top of it
      const gap = R.querySelector(".ty-ui .ty-gap"), c = S.canvas.getBoundingClientRect();
      if (gap && gap.offsetHeight && !R.querySelector(".ty-veil:not([hidden])")) {
        const g = gap.getBoundingClientRect(), pts = S.layout.keys.map((k) => [k.code, S.keyAt(k.code)]), inView = g.bottom <= window.innerHeight + 2;
        if (pts.some((p) => !p[1])) out.push("part of the keyboard is behind the camera");
        else {
          const xs = pts.map((p) => p[1].x + c.left), ys = pts.map((p) => p[1].y + c.top), w = Math.max(...xs) - Math.min(...xs);
          if (Math.min(...xs) < c.left - 2 || Math.max(...xs) > c.right + 2) out.push("the keyboard runs off the side");
          if (inView) { const under = pts.filter((p) => { const x = p[1].x + c.left, y = p[1].y + c.top; if (y > window.innerHeight || y < 0) return true; const e = document.elementFromPoint(x, y); return e && !e.matches(".ty-view, .ty, .ty-ui, .ty-ui *:not(button)") && R.contains(e); }).map((p) => p[0]); if (under.length) out.push(`${under.length} keys are covered: ${under.slice(0, 5)}`); }
          if (w < Math.min(300, window.innerWidth * 0.6)) out.push(`the keyboard is only ${Math.round(w)} wide`);
        }
      }
      return [...new Set(out)].slice(0, 6);
    },
  };
};

/* ------------------------------------------------------------- the pages */
const browser = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--disable-gpu-rasterization"] });
async function open(o = {}) {
  const { fast = 1, store = null, flat = false, voice = false, hash = "", url = PAGE, ...rest } = o;
  const ctx = await browser.newContext({ viewport: { width: 1366, height: 650 }, serviceWorkers: "block", ...rest });
  await ctx.route((u) => !u.href.startsWith(BASE), (r) => r.abort());
  const p = await ctx.newPage(); p.setDefaultTimeout(15000);
  p.on("pageerror", (e) => bad(url + hash, "error on the page: " + e.message + " " + (e.stack || "").split("\n")[1]));
  await p.addInitScript(SETUP, { fast, store, flat, voice });
  await p.goto(BASE + url + (url === PAGE ? "?typing-test" : "") + hash);
  if (url === PAGE) { await p.waitForFunction(() => window.__typing); await p.evaluate(() => { const f = window.__typing.app.newScene; window.__typing.app.scene.measure = () => {}; window.__typing.app.newScene = function (s) { f.call(this, s); this.scene.measure = () => {}; }; }); }
  return p;
}
const shut = (p) => p.context().close();
const screen = (p) => p.evaluate(() => window.T.screen());
const me = (p) => p.evaluate(() => JSON.parse(localStorage.getItem("mskprod:typing") || "null"));
async function at(p, name, ms = 9000) { try { await p.waitForFunction((n) => document.getElementById("ty").getAttribute("data-screen") === n, name, { timeout: ms }); return true; } catch (e) { bad("feature", `the ${name} screen never comes: it is at ${await screen(p)}`); return false; } }
const text = (p, s = ".ty-ui") => p.evaluate((q) => { const n = document.querySelector("#ty " + q); return n ? n.textContent : ""; }, s);
const ready = (p, ms = 460) => p.waitForTimeout(ms);
/* No dashes, and nothing that a program left behind. */
function read(where, words) { for (const w of words) { if (/[-\u2010-\u2015\u2212]/.test(w)) bad(where, `a dash in "${w.slice(0, 90)}"`); if (/undefined|NaN|null|\[object|Infinity/.test(w)) bad(where, `"${w.slice(0, 90)}"`); } }
let pictures = Promise.resolve();
const shot = (p, name) => { if (!SHOTS) return Promise.resolve(); pictures = pictures.then(async () => { await p.evaluate(() => { window.blank = false; }); await p.waitForTimeout(900); await p.screenshot({ path: path.join(SHOTS, name + ".png") }); await p.evaluate(() => { window.blank = true; }); }).catch(() => {}); return pictures; };
async function axe(p, where) {
  if (!AXE) return;
  if (!(await p.evaluate(() => !!window.axe))) await p.addScriptTag({ path: AXE });
  await p.waitForTimeout(250);
  const v = await p.evaluate(() => window.axe.run(document.getElementById("ty"), { resultTypes: ["violations"] }).then((r) => r.violations.map((x) => x.id + ": " + x.nodes.slice(0, 3).map((n) => n.target.join(" ") + " " + (n.any[0] ? n.any[0].message : "")).join(", ").slice(0, 300))));
  v.forEach((x) => bad("accessibility, " + where, x)); features += 1;
}

/* A student who has done a bit of everything. */
const day = (back) => { const d = new Date(); d.setDate(d.getDate() - back); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); };
const LIST = JSON.parse(/<script type="application\/json" id="ty-data">([\s\S]*?)<\/script>/.exec(fs.readFileSync(path.join(DIST, PAGE, "index.html"), "utf8"))[1]);
const IDS = LIST.levels.map((lv) => lv.parts.flatMap((p) => p[1]).concat([lv.test]).map((l) => l.id));
const BUSY = {
  done: Object.fromEntries(IDS[0].concat(IDS[1].slice(0, 6)).map((id, i) => [id, { s: 1 + i % 3, w: 20 + i % 9, a: 93 + i % 6, n: 1 }])),
  days: Object.fromEntries([...Array(12).keys()].map((i) => [day(i), [34 - i, 94000 - i * 300, 1000, 640, 5]])), certs: { beginner: { w: 24, a: 96, d: day(3) } }, best: { "60 words": { w: 31, a: 96, d: day(1), t: [...Array(40).keys()].map((i) => Math.round((i + 1) * 3.9)) } },
  mem: { k: Object.fromEntries([...ABC].map((c, i) => [c, [60 + i, c === "b" ? 0.24 : c === "p" ? 0.16 : 0.03, c === "y" ? 520 : 230 + i * 3]])), p: { th: [30, 160], er: [22, 190], br: [9, 480], py: [7, 520], mu: [8, 410] }, m: { bv: 9, po: 4 } },
  game: { score: 4210, wave: 6 }, last: "i6", secs: 7200, keys: 24000, name: "Sam", met: 1, set: { layout: "auto", found: "uk" }
};
const FULL = Object.assign({}, BUSY, { done: Object.fromEntries(IDS.flat().map((id) => [id, { s: 3, w: 60, a: 98, n: 2 }])), certs: { beginner: { w: 40, a: 98, d: day(9) }, intermediate: { w: 52, a: 97, d: day(5) }, advanced: { w: 61, a: 97, d: day(1) } } });

/* The speed on the results, beside the robot's own stopwatch. */
const agrees = (r, e) => r.own.some((w) => Math.abs(w - e.hero) <= Math.max(1.5, w * 0.04));

/* ----------------------------------------------------------- 1. lessons */
let played = 0;
async function lessons(ids, view, wpm) {
  const p = await open({ fast: 20, hash: "#" + ids[0], ...view }), where = `${view.viewport.width} wide`;
  ok(await at(p, "door"), `a link to ${ids[0]} opens it`); await p.keyboard.press("Enter");
  for (let i = 0; i < ids.length; i++) {
    const id = ids[i]; if (!(await at(p, "fly"))) break;
    const r = await p.evaluate((o) => window.T.play(o), { wpm }), e = await p.evaluate(() => window.T.results());
    r.bad.slice(0, 2).forEach((b) => bad(`${id}, ${where}`, b)); read(`${id}, ${where}`, r.words);
    if (r.gap < 150) bad(`${id}, ${where}`, `the keyboard has only ${Math.round(r.gap)} pixels`);
    if (e.screen !== "results") { bad(id, `ends at ${e.screen}`); break; }
    if (e.stars !== 3) bad(id, `a robot at ${wpm} words a minute with no slips gets ${e.stars} stars: ${e.title}, ${e.hero} ${e.unit}`);
    if (e.unit === "words a minute" ? !agrees(r, e) && id !== "a9" : e.hero !== "100%") bad(id, `the results say ${e.hero} ${e.unit}, and the robot's own stopwatch ${r.own.map(Math.round)}`);
    if (!/advice/.test("advice") || e.advice.length < 15) bad(id, "no advice");
    const m = await me(p); if (!(m.done[id] && m.done[id].s === 3)) bad(id, "the stars are not saved");
    played++; if (i === 0) { await axe(p, "results of " + id); await shot(p, `results-${id}`); }
    const last = IDS.some((l) => l[l.length - 1] === id);
    if (last) {
      ok(/certificate/.test(e.go) && m.certs[LIST.levels[IDS.findIndex((l) => l.includes(id))].id], `${id}: passing earns a certificate`); await ready(p, 120); await p.keyboard.press("Enter"); ok(await at(p, "cert"), `${id}: the certificate opens`);
      if (i + 1 < ids.length) { await ready(p, 60); await p.keyboard.press("Enter"); await at(p, "map"); await ready(p, 60); await p.keyboard.press("Enter"); }
    } else if (i + 1 < ids.length) { if (!/^Next: /.test(e.go)) bad(id, `no way on: ${e.go}`); await ready(p, 120); await p.keyboard.press("Enter"); }
  }
  await shut(p);
}

/* ------------------------------------------------------------- 2. slips */
async function slips() {
  const p = await open({ hash: "#b1" }), help = () => text(p, ".ty-help");
  await axe(p, "the way in to a lesson"); await ready(p, 300); await p.keyboard.press("Enter"); await at(p, "fly"); await ready(p);
  // sitting well, the bumps and resting the fingers
  await p.keyboard.press("k"); ok(/Tap Space/.test(await help()), "the sitting list asks for Space"); await axe(p, "sitting well");
  for (let i = 0; i < 5; i++) { await p.keyboard.press("Space"); await p.waitForTimeout(60); }
  await p.waitForFunction(() => /bumps/.test(document.querySelector("#ty .ty-h").textContent)); await ready(p); await axe(p, "the bumps");
  await p.keyboard.press("d"); ok(/^That was D\. The bump is one key right\.$/.test(await help()), "a miss on the bumps says which way to go: " + await help());
  await p.keyboard.press("l"); ok(/^That was L\. The bump is two keys left\.$/.test(await help()), "and points the other hand to J: " + await help());
  for (let i = 0; i < 3; i++) { await p.keyboard.press("f"); await p.keyboard.press("j"); await p.waitForTimeout(820); }
  await p.waitForFunction(() => /Left hand home/.test(document.querySelector("#ty .ty-h").textContent)); await ready(p);
  await p.keyboard.down("a"); await p.keyboard.down("s"); await p.keyboard.down("d"); ok(await p.evaluate(() => document.querySelectorAll("#ty .ty-chip.is-on").length === 3), "three fingers down light three keys"); await axe(p, "resting a hand");
  await p.keyboard.down("f"); for (const k of "asdf") await p.keyboard.up(k); await p.waitForFunction(() => /Right hand home/.test(document.querySelector("#ty .ty-h").textContent)); ok(true, "");
  await ready(p); for (const k of ["j", "k", "l", ";"]) await p.keyboard.press(k); await p.waitForFunction(() => /Wake up/.test(document.querySelector("#ty .ty-h").textContent)); ok(true, ""); await ready(p); await axe(p, "one key at a time");
  await p.keyboard.press("s"); ok(await help() === "You pressed S. A is one key left. Use your left little finger.", "a wrong key says where the right one is: " + await help());
  // pausing and leaving
  await p.keyboard.press("Escape"); ok(await p.evaluate(() => !document.querySelector(".ty-veil").hidden && document.activeElement.textContent === "Paused" && document.querySelector(".ty-paper").inert), "Escape pauses, and nothing behind can be reached"); await axe(p, "paused"); await shot(p, "paused");
  await p.keyboard.press("a"); await p.keyboard.press("Enter"); await ready(p, 300); ok(await p.evaluate(() => document.querySelector(".ty-veil").hidden && document.activeElement.classList.contains("ty-keys")), "Enter carries on, ready to type");
  await p.keyboard.press("a"); ok(await p.evaluate(() => window.T.asked() === "s"), "and the step is where it was left");
  await p.evaluate(() => window.dispatchEvent(new Event("blur"))); ok(await p.evaluate(() => !document.querySelector(".ty-veil").hidden), "leaving the window pauses");
  await p.keyboard.press("s"); await ready(p); ok(await p.evaluate(() => window.T.asked() === "a"), "S starts the step again"); await p.keyboard.press("Escape"); await p.keyboard.press("l"); ok(await at(p, "map"), "L leaves for the list of lessons");
  // a line that waits for the right key
  await p.evaluate(() => window.__typing.app.lesson("b9")); await at(p, "fly"); await p.evaluate(() => window.T.play({ wpm: 900, until: (h) => h === "Side by side" })); await ready(p); await axe(p, "a line to type");
  const want = await p.evaluate(() => window.T.asked()); await p.keyboard.press("x"); await p.keyboard.press("x"); ok(await p.evaluate((w) => window.T.asked() === w, want), "the line waits for the right key"); ok(/^You pressed X\. /.test(await help()), "and helps: " + await help());
  await p.keyboard.press("Backspace"); ok(/No need for Backspace/.test(await help()), "Backspace is not needed there");
  await p.evaluate(() => window.T.press(window.T.asked(), { shift: true, key: window.T.asked().toUpperCase(), caps: true })); ok(/Caps Lock is on/.test(await help()), "Caps Lock is spotted: " + await help());
  // a wobbly line is offered again
  await p.evaluate(() => window.T.play({ wpm: 900, wrong: 2, again: true })); ok(/Halve your speed/.test(await help()), "a wobbly line gets another go: " + await help()); await axe(p, "another go"); await p.waitForTimeout(700); await p.keyboard.press("c"); await p.waitForTimeout(100); ok(/Mix/.test(await text(p, ".ty-h")), "or C carries on");
  // a line where slips stay and are put right
  await p.evaluate(() => window.__typing.app.lesson("i5")); await at(p, "fly"); await p.evaluate(() => window.T.play({ wpm: 900, until: (h) => h === "Sentence check" })); await ready(p);
  const cells = () => p.evaluate(() => [...document.querySelectorAll("#ty .ty-c")].slice(0, 40).map((n) => (/is-(ok|bad|fixed|missed|next)/.exec(n.className) || [0, ""])[1]));
  const line = await p.evaluate(() => [...document.querySelectorAll("#ty .ty-c")].slice(0, 40).map((n) => n.textContent).join("")), from = line.search(/(^|(?<= ))[A-Za-z]{3}/), first = line.indexOf(" ", from);
  for (const ch of line.slice(0, from + 1)) await p.keyboard.press(ch === " " ? "Space" : /[A-Z]/.test(ch) ? "Shift+" + ch : ch); await p.keyboard.press("#"); let c = (await cells()).slice(from); ok(c[0] === "ok" && c[1] === "bad" && c[2] === "next", "a slip stays on the line, marked"); ok(/Backspace fixes it/.test(await help()), "and Backspace is explained"); await axe(p, "a slip on the line");
  await p.keyboard.press("Backspace"); await p.keyboard.press(line[from + 1]); c = (await cells()).slice(from); ok(c[1] === "fixed" || c[1] === "ok", "Backspace puts it right: " + c[1]);
  for (const ch of line.slice(from + 2, first)) await p.keyboard.press(ch); await p.keyboard.press("q"); await p.keyboard.press("q"); ok(await p.evaluate((i) => document.querySelectorAll("#ty .ty-c")[i].getAttribute("data-extra") === "qq", first), "letters past the end of a word pile up there");
  await p.keyboard.press("Control+Backspace"); ok(await p.evaluate((i) => !document.querySelectorAll("#ty .ty-c")[i].getAttribute("data-extra"), first), "Ctrl and Backspace clears them"); await p.keyboard.press("Space");
  await p.keyboard.press("Tab"); ok(await p.evaluate(() => !document.activeElement.classList.contains("ty-keys")), "Tab is not trapped"); await p.evaluate(() => { document.querySelector(".ty-keys").focus(); });
  // the right Shift for a capital made by the left hand
  await p.evaluate(() => window.__typing.app.lesson("i4")); await at(p, "fly"); await ready(p);
  const r = await p.evaluate(async () => { const T = window.T, go = async (side) => { for (;;) { const c = T.asked(); if (c === null || T.screen() !== "fly") return; const cap = c !== c.toLowerCase(); if (!cap) T.press(c); else { T.press(c, side ? { side } : {}); return; } } }; await go(); await go("ShiftLeft"); await go(); return window.__typing.app.layout.byCode.KeyA.shiftWith; }); ok(r === "ShiftRight", "A is shifted by the right hand");
  await shut(p);
}

/* ---------------------------------------------------------- 3. practice */
async function practice() {
  const p = await open({ fast: 20, voice: true }), run = (o) => p.evaluate((x) => window.T.play(x), o), res = () => p.evaluate(() => window.T.results());
  // the one minute check
  await p.keyboard.press("Enter"); ok(await at(p, "place"), "a new student is offered the check"); await axe(p, "the check"); await p.keyboard.press("n"); await at(p, "fly"); let o = await run({ wpm: 40 }); read("the check", o.words); await at(p, "results"); let r = await res();
  ok(r.title === "Start with Advanced" && agrees(o, r), `forty words a minute starts at Advanced: ${r.title}, ${r.hero}`); ok((await me(p)).place === "advanced", "the level is remembered"); await p.reload(); await p.waitForFunction(() => window.__typing); ok(await p.evaluate(() => window.__typing.app.nextUp().id === "a1"), "after a reload too");
  // speed tests and the ghost
  await p.evaluate(() => window.__typing.app.open("#speed/30/sentences")); await at(p, "timed"); ok(await p.evaluate(() => document.getElementById("ty-c-secs-30").checked && document.getElementById("ty-c-what-sentences").checked), "a link to a speed test sets it up"); await axe(p, "speed test");
  await ready(p, 60); await p.keyboard.press("Enter"); await at(p, "fly"); o = await run({ wpm: 50 }); await at(p, "results"); r = await res(); ok(agrees(o, r) && r.title === "Expert" && /Race your ghost/.test(r.go), `a speed test at 50: ${r.title}, ${r.hero}, ${r.go}`); await axe(p, "speed test results");
  await ready(p, 120); await p.keyboard.press("Enter"); await at(p, "fly"); const ghost = p.evaluate(async () => { for (let i = 0; i < 400; i++) { const n = document.querySelector("#ty .ty-rival"); if (n && !n.hidden && /ahead/.test(n.textContent)) return n.textContent; await window.T.sleep(100); } return ""; });
  await run({ wpm: 70 }); await at(p, "results"); r = await res(); ok(/ahead of your ghost/.test(await ghost), "the ghost of the last run is raced"); ok(r.title === "A new best" && /^Up from /.test(r.note), `beating it is a new best: ${r.title}, ${r.note}`);
  await p.evaluate(() => window.__typing.app.race("30", "sentences")); await at(p, "fly"); await run({ wpm: 60, wrong: 3 }); await at(p, "results"); r = await res(); ok(/Too many slips/.test(r.title), "a careless speed does not count: " + r.title); const best = (await me(p)).best["30 sentences"]; ok(best && best.w > 60, "and the best is kept");
  for (const [secs, what] of [["15", "words"], ["60", "KS3"], ["15", "GCSE"], ["15", "ALevel"], ["30", "python"]]) { await p.evaluate(([s, w]) => window.__typing.app.race(s, w), [secs, what]); await at(p, "fly"); o = await run({ wpm: 60 }); await at(p, "results"); r = await res(); o.bad.slice(0, 1).forEach((b) => bad(`${secs} seconds of ${what}`, b)); read(what, o.words); ok(agrees(o, r), `${secs} seconds of ${what} reads as ${r.hero}, and by the robot's own stopwatch as ${o.own.map(Math.round)}`); if (/KS3|GCSE|ALevel/.test(what)) ok(/You typed about/.test(await text(p, ".ty-read")), `${what}: a link to the lesson typed`); }
  // a student's own text, with the marks that word processors put in
  await p.evaluate(() => window.__typing.app.open("#speed")); await at(p, "timed"); await p.click('label[for="ty-c-what-own"]'); await p.click("#ty .ty-door .is-go"); ok(/at least a sentence/.test(await text(p, ".ty-note")), "an empty box is not raced"); await axe(p, "own text");
  await p.fill("#ty textarea", "\u201cPlants\u201d don\u2019t eat \u2014 they make sugar\u2026 \u4f60\u597d from   light.\n\nThat is photosynthesis."); await p.click("#ty .ty-door .is-go"); await at(p, "fly"); const own = await p.evaluate(() => document.querySelector("#ty .ty-line").textContent); ok(own === "\"Plants\" don't eat - they make sugar... from light. That is photosynthesis.", "own text is tidied: " + own); await run({ wpm: 60 }); await at(p, "results"); ok(!JSON.stringify(await me(p)).includes("hotosynth"), "own text is never saved");
  // warm up, tricky keys and dictation
  await p.evaluate((b) => { localStorage.setItem("mskprod:typing", JSON.stringify(b)); }, BUSY); await p.reload(); await p.waitForFunction(() => window.__typing); await p.evaluate(() => { window.__typing.app.scene.measure = () => {}; window.__typing.app.home(); });
  await ready(p, 60); await p.keyboard.press("d"); await at(p, "fly"); read("warm up", (await run({ wpm: 45 })).words); await at(p, "results"); r = await res(); ok(r.title === "Warmed up" && /days in a row/.test(r.note), `the warm up: ${r.title}, ${r.note}`);
  await p.evaluate(() => window.__typing.app.home()); await ready(p, 60); await p.keyboard.press("k"); await at(p, "fly"); const t = await run({ wpm: 45 }); await at(p, "results"); r = await res(); ok(r.title === "Tricky keys trained" && /% to \d+%/.test(await text(p, ".is-change")) && t.steps[0] === "Find them", `tricky keys: ${r.title}, ${await text(p, ".is-change")}`); await axe(p, "tricky keys");
  await p.evaluate(() => window.__typing.app.home()); await ready(p, 60); await p.keyboard.press("l"); await at(p, "fly"); ok(await p.evaluate(() => window.spoken.length > 0 && document.querySelector("#ty .ty-line").textContent === window.spoken[window.spoken.length - 1] && getComputedStyle(document.querySelector("#ty .ty-c:not(.is-next)")).color === "rgba(0, 0, 0, 0)"), "dictation says the sentence and hides it"); const said = await p.evaluate(() => window.spoken.length); await p.keyboard.press("ArrowUp"); ok(await p.evaluate((n) => window.spoken.length === n + 1, said), "and says it again"); await run({ wpm: 45 }); await at(p, "results"); ok((await res()).title === "Good listening", "dictation ends in its results");
  await shut(p);
}

/* -------------------------------------------------------------- 4. game */
async function game() {
  const p = await open({ store: BUSY, viewport: { width: 1180, height: 680 } }); await ready(p, 300); await p.keyboard.press("g"); ok(await at(p, "comets"), "G opens the game"); ok(/4,210 points, on wave 6/.test(await text(p)), "with the best score so far"); await axe(p, "the way in to the game");
  await ready(p, 300); await p.keyboard.press("Enter"); await at(p, "storm"); await p.evaluate(() => { const A = window.__typing.app; A.scene.stop(); }); // the test moves the game on by itself
  const step = (secs) => p.evaluate((s) => { const A = window.__typing.app; for (let i = 0; i < s * 20 && A.screen.name === "storm"; i++) { A.scene.step(0.05); A.screen.frame(0.05); } return [...document.querySelectorAll("#ty .ty-comet")].map((n) => n.textContent); }, secs);
  let list = await step(3); ok(list.length > 0 && /Wave 1/.test(await text(p, ".ty-call")), "comets come: " + list); const dim = await p.evaluate(() => window.T.faint()); ok(!dim.length, "the words in the sky stand out: " + dim); await axe(p, "the game"); await shot(p, "game");
  await p.keyboard.press(list[0][0]); await step(0.05); ok(await p.evaluate(() => document.querySelectorAll("#ty .ty-comet.is-on").length === 1), "the first letter picks a comet"); await p.keyboard.press("Digit7"); ok(/^You pressed 7/.test(await text(p, ".ty-help.is-game")), "a slip is explained: " + await text(p, ".ty-help.is-game")); for (const ch of list[0].slice(1)) await p.keyboard.press(ch); ok(await p.evaluate((w) => ![...document.querySelectorAll("#ty .ty-comet")].some((n) => n.textContent === w), list[0]), "finishing the word breaks it"); ok(+(await text(p, ".ty-hud b")).replace(",", "") >= 40, "and scores");
  await p.keyboard.press("Escape"); ok(await p.evaluate(() => !document.querySelector(".ty-veil").hidden), "Escape pauses the game"); const before = await p.evaluate(() => [...document.querySelectorAll("#ty .ty-comet")].map((n) => n.style.transform).join()); await step(1); ok(before === await p.evaluate(() => [...document.querySelectorAll("#ty .ty-comet")].map((n) => n.style.transform).join()), "and nothing moves"); await axe(p, "the game, paused"); await p.keyboard.press("Enter");
  // a steady robot, three waves long; words must stay on the screen and apart
  const waves = await p.evaluate(async () => {
    const A = window.__typing.app, out = [], T = window.T; let wait = 0;
    for (let i = 0; i < 9000 && A.screen.name === "storm"; i++) {
      A.scene.step(0.05); A.screen.frame(0.05); wait -= 0.05; const wave = +document.querySelectorAll("#ty .ty-hud b")[1].textContent; if (wave > 5) break;
      const c = [...document.querySelectorAll("#ty .ty-comet")].map((n) => ({ on: n.classList.contains("is-on"), t: n.querySelector("b").textContent, z: +n.style.zIndex, r: n.getBoundingClientRect() }));
      if (i % 9 === 0) { const b = document.getElementById("ty").getBoundingClientRect(); c.forEach((x, k) => { if (x.r.left < b.left - 1 || x.r.right > b.right + 1) out.push("a word is off the side"); c.slice(k + 1).forEach((y) => { if (Math.min(x.r.right, y.r.right) - Math.max(x.r.left, y.r.left) > 3 && Math.min(x.r.bottom, y.r.bottom) - Math.max(x.r.top, y.r.top) > 9) out.push(`"${x.t}" covers "${y.t}"`); }); }); }
      if (wait <= 0 && c.length) { const x = c.find((y) => y.on) || c.sort((a, b) => b.z - a.z)[0]; T.press(x.t[0]); wait = 0.26; }
    }
    return { wave: +(document.querySelectorAll("#ty .ty-hud b")[1] || { textContent: 0 }).textContent, out: [...new Set(out)], n: out.length };
  });
  ok(waves.wave > 5, `a robot at 46 words a minute clears five waves (at ${waves.wave})`); ok(waves.n < 12, `words in the sky: ${waves.n} times, such as ${waves.out.slice(0, 3)}`);
  await step(60); if (await at(p, "results")) { const r = await p.evaluate(() => window.T.results()); ok(r.title === "Your best yet" && r.unit === "points" && +r.tiles.Wave >= 6, `the game ends in its results: ${JSON.stringify(r)}`); await axe(p, "the game's results"); await shot(p, "game-results"); ok((await me(p)).game.score > 4210, "the best score is saved"); }
  // straight into a game, without choosing how hard it is
  await p.reload(); await p.waitForFunction(() => window.__typing); await p.evaluate(() => { const A = window.__typing.app; A.scene.measure = () => {}; A.storm(); A.scene.stop(); }); await step(2); ok(await p.evaluate(() => { const l = [...document.querySelectorAll("#ty .ty-comet")]; return l.length > 0 && l.every((n) => /translate\(\d+px, \d+px\)/.test(n.style.transform)); }), "every word is placed on its comet");
  // a beginner only meets the letters they know
  await p.evaluate(() => window.__typing.app.home()); const few = await p.evaluate(() => { const M = window.__typing.me(); M.done = { b2: { s: 1, w: 9, a: 90, n: 1 }, b3: { s: 1, w: 9, a: 90, n: 1 }, b4: { s: 1, w: 9, a: 90, n: 1 }, b5: { s: 1, w: 9, a: 90, n: 1 } }; M.place = ""; const k = window.__typing.app.cometWords(); return { letters: k.letters.join(""), all: [...new Set(k.words.join("") + k.big.join("").replace(/ /g, "") + k.gold.join(""))].sort().join("") }; });
  ok(few.letters === "fjdksla" && [...few.all].every((x) => few.letters.includes(x)), `a beginner's comets use ${few.all}`);
  await shut(p);
}

/* ---------------------------------------------------------- 5. settings */
async function settings() {
  const p = await open({ acceptDownloads: true, store: Object.assign({}, BUSY, { done: { b2: { s: 2, w: 9, a: 90, n: 1 } } }) }); await ready(p, 300); await p.keyboard.press("o"); await at(p, "settings"); await axe(p, "settings");
  const pick = async (n, v) => { await p.click(`label[for="ty-c-${n}-${v}"]`); await p.waitForTimeout(40); }, A = (f) => p.evaluate(f);
  await pick("layout", "us"); ok(await A(() => window.__typing.app.layout.byChar["\""].code === "Quote"), "a US keyboard has speech marks beside Enter"); await pick("layout", "uk"); ok(await A(() => window.__typing.app.layout.byChar["\""].code === "Digit2"), "a UK one has them on 2");
  await pick("hands", "right"); ok(await A(() => window.__typing.app.layout.keys.every((k) => k.finger > 4)), "one hand takes every key"); await p.evaluate(() => window.__typing.app.map("intermediate")); ok(!/other|left hand|right hand/i.test((await A(() => [...document.querySelectorAll("#ty .ty-key")].map((n) => n.getAttribute("aria-label")).join(" "))).replace(/The other half/, "")), "and no lesson talks about the other hand");
  await p.evaluate(() => window.__typing.app.lesson("b1")); await at(p, "fly"); const one = await p.evaluate(() => { const T = window.T, s = window.__typing.app; return { steps: document.querySelectorAll("#ty .ty-dots li").length, home: s.layout.home.join() }; }); ok(one.steps === 4 && one.home.includes("KeyF,KeyG,KeyH,KeyJ"), "one hand rests on F, G, H and J: " + JSON.stringify(one));
  await p.evaluate(() => window.__typing.app.settings()); await pick("hands", "both"); await pick("pace", "gentle"); await p.evaluate(() => window.__typing.app.map("beginner")); ok(/Pass at 7 words a minute/.test(await text(p)), "gentle goals ask for less"); await p.evaluate(() => window.__typing.app.settings());
  await pick("view", "flat"); ok(await A(() => window.__typing.app.scene.flat === true && document.querySelectorAll("#ty .ty-view").length === 1), "the simple view"); await pick("view", "3d"); ok(await A(() => window.__typing.app.scene.flat === false && document.querySelectorAll("#ty .ty-view").length === 1), "and back to 3D");
  await pick("glass", "off"); await pick("world", "space"); ok(await A(() => window.__typing.app.scene.want === "space"), "a world can be chosen"); await pick("size", "2"); ok(await A(() => document.getElementById("ty").dataset.size === "2"), "bigger text"); await pick("calm", "yes"); ok(await A(() => window.__typing.app.scene.calm === true), "less movement");
  await pick("sound", "keys"); ok(await A(() => /Key sounds/.test(document.querySelector("#ty .ty-tools").textContent)), "sound"); await pick("sound", "off"); await pick("help", "never"); ok(await A(() => document.querySelectorAll("#ty .is-skins input:disabled").length > 0 && !document.getElementById("ty-c-skin-cloud").disabled), "colours are earned with stars");
  await p.reload(); await p.waitForFunction(() => window.__typing); const s = (await me(p)).set; ok(s.layout === "uk" && s.pace === "gentle" && s.view === "3d" && s.glass === "off" && s.world === "space" && s.size === 2 && s.calm === true && s.help === "never", "every choice is still there after a reload: " + JSON.stringify(s));
  // the keyboard on the desk is worked out from what its keys type
  await p.evaluate(() => { window.__typing.app.choose("layout", "auto"); window.__typing.app.lesson("i5"); }); await p.evaluate(() => { document.activeElement.dispatchEvent(new KeyboardEvent("keydown", { key: "\"", code: "Quote", shiftKey: true, bubbles: true, cancelable: true })); }); ok(await A(() => window.__typing.app.layout.id === "us" && /US one/.test(document.querySelector("#ty .ty-toast").textContent)), "a US keyboard is noticed: " + await text(p, ".ty-toast")); await p.reload(); await p.waitForFunction(() => window.__typing);
  ok((await me(p)).set.found !== undefined && (await me(p)).met === 1, "and remembered");
  // accents: a dead key, then its letter
  await p.evaluate(() => window.__typing.app.choose("layout", "us")); const acc = await p.evaluate(() => { const A = window.__typing.app; return [A.charOf({ key: "Dead", code: "Quote", shiftKey: false }), A.charOf({ key: "\u00e9", code: "KeyE" }), A.charOf({ key: "\u00e9", code: "KeyE" })]; }); ok(acc[0] === "'" && acc[1] === "e" && acc[2] === "\u00e9", "an accent key gives its own mark, then the plain letter: " + acc);
  // progress, then clearing it
  await p.evaluate(() => { window.__typing.app.progress(); }); await at(p, "results"); read("progress", await p.evaluate(() => window.T.words())); await axe(p, "progress"); await p.click("text=See the numbers >> nth=0"); ok(await A(() => document.querySelector("#ty .ty-table[open] tbody tr") !== null), "a chart has a table"); await p.focus("#ty .ty-line-chart"); await p.keyboard.press("ArrowLeft"); ok(await A(() => /words a minute/.test(document.querySelector("#ty .ty-tip").textContent) && !document.querySelector("#ty .ty-tip").hidden), "and can be read with the arrow keys"); const dim = await A(() => window.T.faint()); ok(!dim.length, "the tip can be read: " + dim); await axe(p, "progress with a tip"); await shot(p, "progress");
  // a copy to take to another computer
  const before = await me(p), [file] = await Promise.all([p.waitForEvent("download"), p.click("text=Save a copy")]), copy = fs.readFileSync(await file.path(), "utf8"); ok(/^typing-expert-\d{4}-\d\d-\d\d\.json$/.test(file.suggestedFilename()) && /Load the file on your next computer/.test(await text(p, ".ty-toast")), "a copy is saved: " + file.suggestedFilename());
  await p.click("text=Clear my progress"); ok((await me(p)).keys === 24000, "clearing asks first"); await p.click("text=Press again"); await at(p, "home"); const gone = await me(p); ok(!gone.keys && !Object.keys(gone.done).length && !gone.name && gone.set.size === 2, "clearing takes the progress and keeps the settings");
  await p.evaluate(() => window.__typing.app.progress()); await at(p, "message"); await axe(p, "no progress yet"); const pickFile = async (name, body) => { const [ask] = await Promise.all([p.waitForEvent("filechooser"), p.click("#ty .ty-door button:has-text(\"Load a copy\"), #ty .ty-result button:has-text(\"Press again\")")]); await ask.setFiles({ name, mimeType: "application/json", buffer: Buffer.from(body) }); };
  await pickFile("shopping.json", "{\"eggs\":6}"); await p.waitForFunction(() => /not a Typing Expert copy/.test(document.querySelector("#ty .ty-toast").textContent)); ok(!(await me(p)).keys, "another file is turned away");
  await Promise.all([p.waitForEvent("load"), pickFile("copy.json", copy)]); await p.waitForFunction(() => window.__typing); const back = await me(p); ok(back.keys === 24000 && JSON.stringify(back.done) === JSON.stringify(before.done) && back.name === "Sam" && await at(p, "results"), "the copy brings everything back");
  await p.evaluate(() => { window.__typing.app.scene.measure = () => {}; }); await p.click("text=Load a copy"); ok(/Press again to replace/.test(await text(p, ".ty-result")), "loading over a record asks first");
  // a record damaged by something else does not stop the page
  await p.evaluate(() => localStorage.setItem("mskprod:typing", "{\"done\":{\"b2\":null},\"days\":[1],\"set\":7,\"mem\":{\"k\":{\"a\":3}}}")); await p.reload(); await p.waitForFunction(() => window.__typing); await p.evaluate(() => window.__typing.app.home()); ok(await at(p, "home"), "a damaged record is put right");
  await shut(p);
}

/* ------------------------------------------------------------- 6. touch */
async function touch() {
  for (const [name, view, flat] of [["phone", { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }, false], ["tablet", { viewport: { width: 820, height: 1180 }, hasTouch: true, isMobile: true }, true], ["laptop", {}, false]]) {
    const p = await open({ ...view, flat, hash: "#b3" }); if (view.hasTouch) await p.tap("#ty .is-go"); else await p.click("#ty .is-go"); await at(p, "fly"); if (view.hasTouch) { ok(/tap the keys on the picture/.test(await text(p, ".ty-toast")), `${name}: says that keys can be tapped`); const t = await p.evaluate(() => { const r = document.querySelector("#ty .ty-toast").getBoundingClientRect(); return [r.left, window.innerWidth - r.right].map(Math.round); }); ok(t[0] >= 8 && Math.abs(t[0] - t[1]) < 2, `${name}: the notice has room on both sides: ${t}`); }
    const miss = await p.evaluate(() => { const S = window.__typing.app.scene; window.T.look(); S.stop(); return S.layout.keys.filter((k) => { const q = S.keyAt(k.code); return !q || S.pick(q.x, q.y) !== k.code; }).map((k) => k.code); }); ok(!miss.length, `${name}${flat ? ", simple view" : ""}: tapping these keys presses others: ${miss.slice(0, 8)}`);
    await ready(p); let sent = 0;
    for (let i = 0; i < 9; i++) { const q = await p.evaluate(() => { const A = window.__typing.app, S = A.scene, c = window.T.asked(); if (c === null) return null; const k = S.keyAt(A.layout.byChar[c].code), r = S.canvas.getBoundingClientRect(); return { x: r.left + k.x, y: r.top + k.y, c }; }); if (!q) { await p.waitForTimeout(400); continue; } if (view.hasTouch) await p.touchscreen.tap(q.x, q.y); else await p.mouse.click(q.x, q.y); await p.waitForTimeout(40); const now = await p.evaluate(() => window.__typing.app.screen.name); if (now === "fly") sent++; }
    ok(sent > 5 && !/^You pressed/.test(await text(p, ".ty-help")), `${name}: taps type the letters: ${await text(p, ".ty-help")}`);
    if (view.hasTouch) { const s = await p.evaluate(() => { const A = window.__typing.app; A.tapKey("ShiftLeft"); const a = A.sticky; let got = ""; const was = A.screen.onKey; A.screen.onKey = (e, ch) => { got = ch; }; A.tapKey("KeyA"); A.screen.onKey = was; return [a, got, A.sticky]; }); ok(s[0] && s[1] === "A" && !s[2], `${name}: Shift stays down for one key: ${s}`); ok(await p.evaluate(() => document.querySelector(".ty-keys").inputMode === "none"), `${name}: the phone's own keyboard stays away`); }
    await shut(p);
  }
  // the camera can be turned, and straightens again
  const p = await open({ hash: "#b3" }); const turn = await p.evaluate(() => { const S = window.__typing.app.scene; S.orbit(0.4, 0.1); const a = S.view.yaw; S.straighten(); return [a, S.view.yaw]; }); ok(turn[0] > 0.3 && turn[1] === 0, "the picture can be turned and put straight"); for (const n of ["From above", "From the side", "Best view"]) { await p.click("#ty .ty-tool:nth-child(1)"); ok((await text(p, ".ty-tools")).includes(n), `the view changes: ${n}`); }
  await shut(p);
}

/* -------------------------------------------------------------- 7. look */
const SIZES = [["laptop", 1366, 650], ["short", 1280, 600], ["big", 1920, 950], ["tablet", 820, 1180, true], ["wide-tablet", 1080, 810, true], ["phone", 390, 844, true], ["small-phone", 360, 640, true]];
async function look([name, width, height, touchy]) {
  const p = await open({ viewport: { width, height }, hasTouch: !!touchy, isMobile: !!touchy, store: BUSY, voice: true });
  const see = async (what, act, wait = 60) => { if (act) await p.evaluate(act); await p.waitForTimeout(wait); const l = await p.evaluate(() => window.T.look().concat(window.T.faint())); l.forEach((x) => bad(`${name}, ${what}`, x)); if (!l.length) features += 1; read(`${name}, ${what}`, await p.evaluate(() => window.T.words())); if (name === "laptop" || name === "phone") await axe(p, `${name}, ${what}`); await shot(p, `${name}-${what.replace(/\W+/g, "-")}`); };
  await see("home"); for (const id of ["beginner", "intermediate", "advanced"]) await see(`the ${id} map`, `window.__typing.app.map("${id}")`);
  await see("a way in", "window.__typing.app.door('a5')"); await see("the speed test", "window.__typing.app.timed()"); await see("settings", "window.__typing.app.settings()"); await see("progress", "window.__typing.app.progress()"); await see("comets", "window.__typing.app.comets()"); await see("the certificate", "window.__typing.app.certificate('beginner')"); await see("the check", "window.__typing.app.place()");
  await see("sitting well", "window.__typing.app.lesson('b1')", 200); const go = (id, step) => p.evaluate(([i, s]) => { window.__typing.app.lesson(i); return window.T.play({ wpm: 1500, until: (h) => h === s }); }, [id, step]);
  await go("b1", "Left hand home"); await see("resting a hand"); await go("b8", "Side by side"); await see("a drill"); await p.evaluate(() => window.T.press("7")); await see("a drill with a slip"); await go("i7", "Speech marks"); await see("a new key");
  await go("a1", "One paragraph, no clock"); await see("a paragraph"); await go("a7", "A short program"); await see("a program"); await p.evaluate(() => window.__typing.app.lesson("a9")); await p.waitForTimeout(200); await see("the ladder"); await p.evaluate(() => window.__typing.app.race("60", "words")); await p.waitForTimeout(500); await p.evaluate(() => { for (let i = 0; i < 9; i++) window.T.press(window.T.asked()); }); await p.waitForTimeout(250); await see("racing the ghost");
  await p.evaluate(() => window.__typing.app.screen.pause()); await see("paused");
  // a full set of results, with everything it can show
  await p.evaluate(() => { const A = window.__typing.app, run = new (A.Run || Object)(); void run; }).catch(() => {}); await go("b2", "Meet J"); await p.evaluate(() => window.T.play({ wpm: 1500, wrong: 9 })); await at(p, "results"); await see("results");
  await shut(p);
}

/* ------------------------------------------------------------ 8. simple */
async function simple() {
  const p = await open({ flat: true, hash: "#b2" }); ok(await p.evaluate(() => window.__typing.app.scene.flat === true && document.querySelectorAll("#ty .ty-view").length === 1), "no 3D graphics gives the simple view"); await ready(p, 300); await p.keyboard.press("Enter"); await at(p, "fly"); await shot(p, "simple"); const r = await p.evaluate(() => window.T.play({ wpm: 1500 })); await at(p, "results"); ok(r.steps.length === 6 && !r.bad.length, "and a whole lesson works there: " + r.steps); await shut(p);
  const q = await open({ reducedMotion: "reduce" }); ok(await q.evaluate(() => window.__typing.app.scene.calm === true), "a system that asks for less movement gets it"); await q.evaluate(() => { const S = window.__typing.app.scene; for (let i = 0; i < 40; i++) S.step(0.05); window.a = JSON.stringify([...S.M]); for (let i = 0; i < 40; i++) S.step(0.05); }); ok(await q.evaluate(() => window.a === JSON.stringify([...window.__typing.app.scene.M])), "and the keyboard stays still"); await shut(q);
  // graphics that vanish half way through
  const l = await open({ hash: "#b2" }); await ready(l, 300); await l.keyboard.press("Enter"); await at(l, "fly"); await l.evaluate(() => { window.__typing.app.scene.canvas.dispatchEvent(new Event("webglcontextlost", { cancelable: true })); }); ok(await l.evaluate(() => window.__typing.app.scene.flat === true && document.querySelectorAll("#ty .ty-view").length === 1), "if the graphics stop, the simple view takes over"); const m = await l.evaluate(() => window.T.play({ wpm: 1500 })); ok(!m.bad.length && await at(l, "results"), "and the lesson goes on"); await shut(l);
  // no JavaScript at all
  const c = await browser.newContext({ javaScriptEnabled: false }); await c.route((u) => !u.href.startsWith(BASE), (x) => x.abort()); const n = await c.newPage(); await n.goto(BASE + PAGE); ok((await n.locator(".ty-list a").count()) === IDS.flat().length && /needs JavaScript/.test(await n.locator("#ty noscript, #ty .ty-wait").allTextContents().then((x) => x.join(" "))), "without JavaScript the lessons are still listed"); await c.close();
}

/* ------------------------------------------------------------- 9. print */
async function print() {
  const p = await open({ store: FULL, hash: "#certificate/advanced", acceptDownloads: true }); ok(await at(p, "cert"), "a certificate has its own address"); ok(/61 words a minute and 97% accuracy/.test(await text(p, ".ty-cert")), "with the speed that earned it"); await axe(p, "a certificate"); await p.fill("#ty-name", "Ada Lovelace"); ok(/Ada Lovelace/.test(await text(p, ".ty-cert")), "and a name");
  const snap = async (where) => { await p.click("#ty .snap-btn"); ok(await p.waitForFunction(() => /^Screenshot (copied|saved)/.test((document.querySelector("#ty .snap-msg") || { textContent: "" }).textContent), null, { timeout: 9000 }).then(() => true, () => false), `${where}: the Screenshot button works`); };
  await snap("the certificate"); await p.evaluate(() => window.__typing.app.progress()); await ready(p, 300); await snap("progress"); await p.evaluate(() => window.__typing.app.race("15", "words")); await at(p, "fly"); await p.evaluate(() => window.T.play({ wpm: 60 })); await at(p, "results"); await ready(p, 300); await snap("results"); await p.evaluate(() => window.__typing.app.certificate("advanced")); await ready(p, 200);
  await p.emulateMedia({ media: "print" }); const left = await p.evaluate(() => [...document.querySelectorAll("body *")].filter((n) => { const r = n.getBoundingClientRect(), s = getComputedStyle(n); return r.width > 3 && r.height > 3 && s.visibility !== "hidden" && [...n.childNodes].some((c) => c.nodeType === 3 && c.data.trim()) && !n.closest(".ty-cert, script, style, noscript, .ty-title"); }).map((n) => n.className + " " + n.textContent.trim().slice(0, 30))); ok(!left.length, "only the certificate prints, but so does " + left.slice(0, 4).join("; "));
  const pdf = await p.pdf({ preferCSSPageSize: true, printBackground: true }), pages = (pdf.toString("latin1").match(/\/Type\s*\/Page[^s]/g) || []).length; ok(pages === 1, `the certificate prints on ${pages} pages`); if (SHOTS) fs.writeFileSync(path.join(SHOTS, "certificate.pdf"), pdf);
  await shut(p);
}

/* ------------------------------------------------------------ 10. links */
async function links() {
  for (const [url, sel] of [["/", ".ty-band .btn-primary"], ["/ks3/", 'main a[href="/typing-expert/"], .hero a[href="/typing-expert/"]'], ["/teachers/", 'main a[href="/typing-expert/"]'], ["/python/", '.site-footer a[href="/typing-expert/"]']]) { const p = await open({ url }); ok((await p.locator(sel).count()) > 0, `${url} links to Typing Expert`); if (url === "/") { ok(await p.evaluate(async () => { const i = document.querySelector(".ty-band img"); i.scrollIntoView(); await i.decode(); return i.naturalWidth === 1120; }), "the home page picture loads"); await p.click(".ty-band .btn-secondary"); await p.waitForURL(/typing-expert\/#speed/); ok(true, ""); } await shut(p); }
  const p = await open(), go = async (h, want, name) => { await p.evaluate((x) => { location.hash = x; }, h); await p.waitForTimeout(120); const s = await screen(p); ok(s === want, `${h || "no address"} opens ${s}${name ? ", not " + name : ""}`); };
  for (const id of IDS.flat()) await go("#" + id, "door"); for (const lv of LIST.levels) await go("#" + lv.id, "map"); for (const [h, s] of [["#speed", "timed"], ["#speed/120/GCSE", "timed"], ["#speed/7/cats", "timed"], ["#comets", "comets"], ["#settings", "settings"], ["#progress", "message"], ["#tricky", "message"], ["#warm", "message"], ["#check", "place"], ["#certificate/beginner", "home"], ["#nonsense", "home"], ["#%3Cimg%20src=x%3E", "home"]]) await go(h, s);
  await p.evaluate(() => window.scrollTo(0, 1200)); await p.click('.ty-list a[href="#b6"]'); ok(await at(p, "fly"), "the list under the stage starts a lesson"); await p.waitForTimeout(500); ok(await p.evaluate(() => document.getElementById("ty").getBoundingClientRect().top > -30), "and brings the stage back into view");
  // the menus from the keyboard alone, and the way back
  await p.evaluate(() => window.__typing.app.home()); await ready(p, 300); await p.keyboard.press("i"); ok(await at(p, "map"), "I opens Intermediate"); await ready(p, 300); await p.keyboard.press("Backspace"); ok(await at(p, "home"), "Backspace goes back"); await ready(p, 300); await p.keyboard.press("a"); await at(p, "map"); await ready(p, 300); await p.keyboard.press("Escape"); ok(await at(p, "home"), "and so does Escape");
  await p.keyboard.press("/"); await p.waitForTimeout(150); ok(await p.evaluate(() => { const a = document.activeElement; return !!a && a.tagName === "INPUT" && !a.classList.contains("ty-keys"); }), "slash still opens the site's search on a menu"); await p.keyboard.type("typing"); await p.waitForTimeout(500); ok(/Typing Expert/.test(await p.evaluate(() => document.body.textContent.match(/Typing Expert[^]{0,40}touch typing lessons/) ? "Typing Expert" : [...document.querySelectorAll('a[href^="/typing-expert/"]')].length > 2 ? "Typing Expert" : "")), "and the search finds this page"); await p.keyboard.press("Escape");
  if (AXE) { await p.addScriptTag({ path: AXE }); const v = await p.evaluate(() => window.axe.run(document, { resultTypes: ["violations"] }).then((r) => r.violations.map((x) => x.id + ": " + x.nodes[0].target))); v.forEach((x) => bad("accessibility, the whole page", x)); }
  await shut(p);
}

/* ----------------------------------------------------------------- run */
const B = IDS[0], I = IDS[1], A = IDS[2], half = Math.ceil(A.length / 2);
const jobs = [
  ["lessons", () => lessons(A.slice(half), { viewport: { width: 1920, height: 950 } }, 85)],
  ["lessons", () => lessons(I, { viewport: { width: 1024, height: 768 } }, 75)],
  ["lessons", () => lessons(A.slice(0, half), { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }, 85)],
  ["lessons", () => lessons(B, { viewport: { width: 1366, height: 650 } }, 60)],
  ["practice", practice], ["slips", slips], ["game", game], ["settings", settings],
  ...SIZES.map((s) => ["look", () => look(s)]), ["touch", touch], ["simple", simple], ["print", print], ["links", links],
].filter((j) => !ONLY.length || ONLY.includes(j[0]));
const times = {}, t0 = Date.now();
await Promise.all([0, 1, 2, 3].map(async () => { while (jobs.length) { const [name, run] = jobs.shift(), t = Date.now(); try { await run(); } catch (e) { bad(name, "stopped: " + e.message.split("\n").slice(0, 3).join(" ") + " " + (e.stack || "").split("\n").filter((l) => /check_typing_pages/.test(l)).slice(0, 1)); } times[name] = (times[name] || 0) + (Date.now() - t) / 1000; } }));
await browser.close(); server.close();
if (!ONLY.length || ONLY.includes("lessons")) { if (played !== IDS.flat().length) bad("lessons", `only ${played} of ${IDS.flat().length} were played to the end`); notes.push(`${played} lessons played to their results`); }
notes.push(`parts, in seconds: ${Object.entries(times).map(([n, s]) => `${n} ${Math.round(s)}`).join(", ")}; ${Math.round((Date.now() - t0) / 1000)} in all`);
if (problems.length) { console.error(`${problems.length} problems with Typing Expert:\n  ` + problems.join("\n  ") + "\n  " + notes.join("\n  ")); process.exit(1); }
console.log(`Typing Expert: ${features} things checked, all correct${AXE ? ", accessibility rules included" : ""}.\n  ` + notes.join("\n  "));
