// Tests Block Arena in the built pages, in Chromium.
//
// tools/check_arena.mjs plays its maps and content/block_arena.py checks its
// questions without a browser. This proves the game on the page:
//   1. every lesson that has it deals fair matches: twelve questions to blast
//      and three to type, one right answer among different ones, no question
//      twice, no wave that gives a boss's answer as its own, and no dashes;
//      and nothing of the game is fetched before Play is pressed;
//   2. every question of every lesson fits above the sight on a laptop and on
//      a phone held either way;
//   3. a whole match can be played with the keyboard alone, at level 1 and at
//      level 5 with its faster robots and written answers, and the mouse, the
//      thumb controls, pausing, leaving and a browser with no 3D graphics all
//      work as they should.
//
// Needs a build in dist/ (python3 build.py) and Playwright with Chromium.
// Run from the repository root: node tools/check_arena_pages.mjs
// With --axe=path/to/axe.min.js it also runs the axe accessibility rules on
// the game's screens. With --shots=folder it saves a picture of each screen.
// --only=lessons,fits or --only=keyboard,hard,mouse,thumbs,flat runs some parts.
import fs from "fs";
import http from "http";
import path from "path";
import { createRequire } from "module";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const DIST = path.join(ROOT, "dist");
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const arg = (n) => (process.argv.find((a) => a.startsWith(`--${n}=`)) || "").slice(n.length + 3);
const AXE = arg("axe"), SHOTS = arg("shots");
const DASH = /[-\u2010-\u2015\u2212]/;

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

const problems = [];
let features = 0;
const bad = (where, what) => { if (problems.length < 60) problems.push(where + ": " + what); };
const ok = (cond, name) => { if (cond) features += 1; else bad("feature", name); };

function pages(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.isDirectory()) pages(path.join(dir, e.name), out);
    else if (e.name === "index.html" && fs.readFileSync(path.join(dir, e.name), "utf8").includes('id="st-arena-files"')) out.push("/" + path.relative(DIST, dir) + "/");
  }
  return out;
}
const LESSONS = ["ks3", "ks4", "ks5"].flatMap((k) => pages(path.join(DIST, k, "stretch")));

const browser = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--disable-gpu-rasterization"] });
async function open(options = {}, init = null) {
  const ctx = await browser.newContext({ viewport: { width: 640, height: 400 }, serviceWorkers: "block", ...options });
  await ctx.route((url) => !url.href.startsWith(BASE), (route) => route.abort());
  const p = await ctx.newPage();
  p.asked = [];
  p.on("pageerror", (e) => bad(p.url().slice(BASE.length), "error on the page: " + e.message));
  p.on("request", (r) => p.asked.push(r.url().slice(BASE.length)));
  if (init) await p.addInitScript(init);
  return p;
}
// Drawing 3D without a graphics chip is slow, so the parts that test the rules
// and the words leave the drawing out, and run the game's clock four times as
// fast. The mouse and thumbs parts draw it all at its own speed.
const BLANK = () => {
  const raf = window.requestAnimationFrame.bind(window); window.frames = 0; window.requestAnimationFrame = (f) => raf((t) => { window.frames += 1; f(t * 4); });
  window.blank = true;
  document.addEventListener("DOMContentLoaded", () => { const s = document.createElement("style"); s.id = "blank"; s.textContent = ".ba > canvas, .ba-tags { visibility: hidden; }"; document.head.appendChild(s); });
  const gl = window.WebGL2RenderingContext && WebGL2RenderingContext.prototype;
  if (gl) ["clear", "drawArrays", "drawElements", "drawArraysInstanced", "drawElementsInstanced"].forEach((n) => { const was = gl[n]; gl[n] = function (...a) { if (!window.blank) return was.apply(this, a); }; });
};
const shot = async (p, name) => {
  if (!SHOTS) return;
  const was = await p.evaluate(() => { const b = window.blank, s = document.getElementById("blank"); window.blank = false; if (s) s.disabled = true; return b; }); await p.waitForTimeout(700);
  await p.screenshot({ path: path.join(SHOTS, name + ".png") });
  await p.evaluate((b) => { const s = document.getElementById("blank"); window.blank = b; if (s) s.disabled = !b; }, was);
};
async function axe(p, where) {
  if (!AXE) return;
  await p.addScriptTag({ path: AXE });
  const v = await p.evaluate(() => window.axe.run(document.querySelector("#st-stage"), { resultTypes: ["violations"] }).then((r) => r.violations.map((x) => x.id + ": " + x.nodes.slice(0, 3).map((n) => n.target.join(" ")).join(", "))));
  v.forEach((x) => bad("accessibility, " + where, x));
  features += 1;
}

// 1. every lesson's matches
const all = new Map();
async function lessons(list) {
  const p = await open();
  while (list.length) {
    const url = list.shift();
    await p.goto(BASE + url, { waitUntil: "domcontentloaded" });
    if (p.asked.some((u) => /arena\.(js|css)/.test(u))) bad(url, "the game is fetched before it is asked for");
    p.asked.length = 0;
    const r = await p.evaluate(() => {
      const H = window.MskStretch, out = [], qs = {}, plain = (h) => { const d = document.createElement("div"); d.innerHTML = h; return d.textContent.replace(/\s+/g, " ").trim(); };
      for (let i = 0; i < 25; i++) {
        const d = H.arenaDeal(), keys = d.waves.map((q) => q.q + "|" + (q.code || "") + "|" + q.k), b = d.bosses;
        if (d.waves.length !== 12 || b.length !== 3) out.push("a match has " + d.waves.length + " questions to blast and " + b.length + " to type");
        if (new Set(keys).size !== keys.length) out.push("a match asks a question twice");
        if (new Set(b.map((x) => x.q + (x.code || ""))).size !== b.length) out.push("a match asks two bosses the same");
        d.waves.forEach((q) => {
          const o = q.opts.map((x) => plain(x.t).toLowerCase());
          if (o.length < 2 || o.length > 3 || !(q.right >= 0 && q.right < o.length) || new Set(o).size !== o.length || o.some((t) => !t)) out.push("answers are wrong for: " + plain(q.q));
          qs[plain(q.q) + "|" + (q.code || "")] = q;
        });
        b.forEach((x) => { if (!x.a || !x.a[0] || !H.typedRight(x.a[0], x.a)) out.push("a boss refuses its own answer: " + plain(x.q)); qs["boss|" + plain(x.q) + (x.code || "")] = x; });
      }
      return { out: [...new Set(out)], qs: Object.values(qs), a: document.getElementById("st-data").textContent.length };
    });
    r.out.forEach((x) => bad(url, x));
    for (const q of r.qs) {
      const text = [q.q, q.x || ""].concat(q.opts ? q.opts.map((o) => o.t) : []).join(" ").replace(/<code>[\s\S]*?<\/code>/g, "").replace(/<[^>]*>/g, "");
      if (DASH.test(text)) bad(url, "a dash in: " + text.slice(0, 120));
      all.set(q.q + "|" + (q.code || "") + (q.opts ? "" : "boss"), q);
    }
  }
  await p.context().close();
}

const G = () => "window.MskStretch.arenaWorld().debug";
const state = (p) => p.evaluate(() => { const g = window.MskStretch.arenaWorld(); return g ? g.debug.G.state + (document.querySelector("#ba-in") ? "+in" : "") : document.querySelector(".st-results") ? "done" : "none"; });
async function until(p, want, ms = 30000) { const t = Date.now(); while (Date.now() - t < ms) { const s = await state(p); if (want.includes(s)) return s; await p.waitForTimeout(60); } bad(p.url().slice(BASE.length), `the game waits for ${want.join(" or ")} but is at ${await state(p)}, ${await p.evaluate(() => { const g = window.MskStretch.arenaWorld(); return g ? JSON.stringify({ paused: g.debug.G.paused, queue: g.debug.G.queue.map((q) => q.t), frames: window.frames, now: Math.round(performance.now()) }) : ""; })}`); return "late"; }

// 3a. a whole match with the keyboard alone
async function keyboard() {
  const p = await open({ viewport: { width: 640, height: 480 }, reducedMotion: "reduce" }, BLANK);
  await p.goto(BASE + "/ks4/stretch/aqa/cyber-security/");
  await p.focus('[data-st-start="arena"]'); await p.keyboard.press("Enter"); await p.waitForSelector(".ba-go");
  await p.waitForTimeout(300);
  ok(await p.evaluate(() => document.activeElement.classList.contains("ba-go")), "the lobby puts the keyboard on Play");
  await axe(p, "lobby");
  for (let i = 0; i < 12 && !(await p.evaluate(() => document.activeElement.tagName === "SUMMARY")); i++) await p.keyboard.press("Tab");
  await p.keyboard.press("Enter");
  for (const name of ["Peaceful rivals", "Answer with 1, 2, 3"]) {
    for (let i = 0; i < 12 && !(await p.evaluate((n) => document.activeElement.textContent.includes(n), name)); i++) await p.keyboard.press("Tab");
    await p.keyboard.press("Space");
  }
  ok(await p.evaluate((g) => { const s = eval(g).set; return s.peace && s.keys; }, G()), "options can be set from the keyboard");
  await axe(p, "options"); await shot(p, "keys-options");
  await p.focus(".ba-go"); await p.keyboard.press("Enter");
  let asked = 0, wrong = 0, typed = 0;
  for (let turn = 0; turn < 40; turn++) {
    const s = await until(p, ["play", "typing+in", "boss", "done"]);
    if (s === "done" || s === "late") break;
    if (s === "play") {
      const q = await p.evaluate((g) => { const G = eval(g).G; return { n: G.asked, right: G.q.right, of: G.q.opts.length, missed: G.missed }; }, G());
      if (!asked) { await axe(p, "question"); await shot(p, "keys-question"); }
      const miss = q.n === 2 && !q.missed;
      if (!q.missed) asked += 1;
      if (miss) wrong += 1;
      // the shot takes a moment to land, longer on a slow computer
      const now = () => p.evaluate((g) => { const G = eval(g).G; return G.state + G.asked + G.missed; }, G()), was = await now(), t = Date.now();
      do { await p.keyboard.press(String((miss ? (q.right + 1) % q.of : q.right) + 1)); for (let i = 0; i < 6 && (await now()) === was; i++) await p.waitForTimeout(50); } while ((await now()) === was && Date.now() - t < 9000);
      if (miss) { await p.waitForTimeout(500); ok(await p.evaluate((g) => { const D = eval(g); return D.G.missed && D.G.threat === 2 && /answer is|It is a f/.test(document.querySelector(".ba-why").textContent); }, G()), "a wrong robot raises the threat and shows the answer"); await axe(p, "wrong answer"); }
    } else if (s === "typing+in") {
      typed += 1; asked += 1;
      if (typed === 1) {
        await axe(p, "typed question"); await shot(p, "keys-typed");
        await p.evaluate(() => { const n = document.getElementById("ba-in"); ["KeyW", "KeyW"].forEach((c) => { const e = new KeyboardEvent("keydown", { code: c, key: "w", repeat: true, cancelable: true, bubbles: true }); window.kept = n.dispatchEvent(e); }); });
        ok(!(await p.evaluate(() => window.kept)), "a key still held from running is not typed into the answer");
        await p.keyboard.type("not this"); await p.keyboard.press("Enter"); ok(/Not quite/.test(await p.textContent(".ba-hint")), "a wrong typed answer gets a hint"); wrong += 1;
        await p.keyboard.type("nor this"); await p.keyboard.press("Enter"); ok(/The answer is/.test(await p.textContent(".ba-hint")), "a second wrong answer shows the right one");
      }
      await p.keyboard.type(await p.evaluate((g) => eval(g).G.q.a[0], G())); await p.keyboard.press("Enter");
      for (let i = 0; i < 100 && (await state(p)) === "typing+in"; i++) await p.waitForTimeout(50);
    } else { await p.keyboard.press("1"); await p.waitForTimeout(90); }
  }
  ok(asked === 15 && typed === 3, `a match asks fifteen questions, three of them typed (${asked}, ${typed})`);
  await p.waitForSelector(".st-results", { timeout: 9000 }).catch(() => bad("feature", "a match ends with its results"));
  const res = await p.evaluate(() => document.querySelector(".st-results").textContent);
  ok(res.includes(`${15 - wrong} of 15 questions`) && res.includes("3 of 3 beaten"), `the results count the right answers (${15 - wrong}): ${res.slice(0, 200)}`);
  ok(await p.evaluate(() => { const r = JSON.parse(localStorage.getItem("mskprod:stretch"))["ks4/aqa/cyber-security/arena"]; return r && r.b > 1000 && r.s === 3; }), "the best score is kept");
  await p.waitForTimeout(400); await axe(p, "results"); await shot(p, "keys-results");
  await p.context().close();
}

// 3a2. level 5: faster robots, more rivals, and bosses that ask for a written answer
async function hard(url, phone) {
  const p = await open({ viewport: phone ? { width: 390, height: 780 } : { width: 1024, height: 700 }, hasTouch: phone, reducedMotion: "reduce" }, BLANK);
  await p.addInitScript(() => { try { localStorage.setItem("mskprod:st-arena", JSON.stringify({ set: { keys: true, peace: true } })); } catch (e) { /* a page with no storage */ } });
  await p.goto(BASE + url);
  await p.click('[data-st-start="arena"]'); await p.waitForSelector(".ba-lvl");
  ok(await p.evaluate(() => document.querySelectorAll(".ba-lvl").length === 5 && document.querySelector('.ba-lvl[aria-pressed="true"]').textContent.includes("1")), "the lobby offers five levels and starts at the first");
  const easy = await p.evaluate((g) => eval(g).world().o.pace, G());
  await p.click(".ba-lvl:nth-child(5)"); await axe(p, "level 5 lobby");
  ok(await p.evaluate(([g, e]) => { const D = eval(g); return D.world().o.pace > e && D.G.threat === 2 && document.querySelector('.ba-lvl[aria-pressed="true"]').textContent.includes("5") && /^Level 5: robots \d+% faster/.test(document.querySelector(".ba-lvline").textContent); }, [G(), easy]), "level 5 speeds the robots up and starts at a higher threat");
  await p.click(".ba-go");
  let typed = 0, long = 0, asked = 0;
  for (let turn = 0; turn < 60; turn++) {
    const s = await until(p, ["play", "typing+in", "boss", "done"]);
    if (s === "done" || s === "late") break;
    if (s === "play") {
      asked += 1;
      const now = () => p.evaluate((g) => { const G = eval(g).G; return G.state + G.asked + G.missed; }, G()), was = await now(), t = Date.now(), r = await p.evaluate((g) => eval(g).G.q.right, G());
      do { await p.keyboard.press(String(r + 1)); for (let i = 0; i < 6 && (await now()) === was; i++) await p.waitForTimeout(50); } while ((await now()) === was && Date.now() - t < 9000);
    } else if (s === "typing+in") {
      typed += 1; asked += 1;
      const q = await p.evaluate((g) => { const q = eval(g).G.q, d = document.createElement("div"); d.innerHTML = q.m || ""; return { a: q.a && q.a[0], m: d.textContent, area: document.getElementById("ba-in").tagName }; }, G());
      ok(q.area === (q.m ? "TEXTAREA" : "INPUT"), "a written answer gets a bigger box");
      if (q.m) {
        long += 1;
        if (long === 1) {
          await axe(p, "written boss"); await shot(p, phone ? "hard-phone-written" : "hard-written");
          const box = await p.evaluate(() => { const r = document.querySelector(".ba-panel, .is-type").getBoundingClientRect(); return [r.left >= -1, r.right <= innerWidth + 1, r.top >= -1, r.bottom <= innerHeight + 1].every(Boolean); });
          ok(box, "the written question fits the screen");
          await p.keyboard.type("zzz"); await p.keyboard.press("Enter"); ok((await p.textContent(".ba-hint")).length > 8, "a wrong written answer gets a hint");
          await p.keyboard.press("Enter"); await p.waitForTimeout(80); await shot(p, phone ? "hard-phone-model" : "hard-model");
          ok(/^Model answer: /.test(await p.textContent(".ba-hint")), "a second miss shows the model answer");
          await p.keyboard.press("Enter");
        } else { await p.fill("#ba-in", q.m); await p.keyboard.press("Enter"); }
      } else { await p.fill("#ba-in", q.a); await p.keyboard.press("Enter"); }
      for (let i = 0; i < 100 && (await state(p)) === "typing+in"; i++) await p.waitForTimeout(50);
    } else { await p.keyboard.press("1"); await p.waitForTimeout(90); }
  }
  ok(asked === 15 && typed === 3 && long >= 1, `level 5 asks fifteen questions, three typed and at least one written (${asked}, ${typed}, ${long})`);
  await p.waitForSelector(".st-results", { timeout: 9000 }).catch(() => bad("feature", "a level 5 match ends with its results"));
  const res = await p.evaluate(() => document.querySelector(".st-results").textContent);
  ok(/level 5/i.test(res) && res.includes(`${long ? 14 : 15} of 15 questions`), `the level 5 results: ${res.slice(0, 160)}`);
  ok(await p.evaluate(() => { const r = window.MskStretch.record("arena"); return r && r.l && r.l[5] && r.l[5].b > 0 && !r.l[1] && !document.querySelector(".st-next-lv"); }), "the score is kept under level 5");
  await axe(p, "level 5 results");
  await p.context().close();
}

// 3b. the mouse, pausing and leaving
async function mouse() {
  const p = await open(), D = G();
  await p.goto(BASE + "/ks3/stretch/python-programming/lesson-1/");
  await p.click('[data-st-start="arena"]'); await p.waitForSelector(".ba-go"); await p.click(".ba-pick:nth-child(4)");
  ok(await p.evaluate((g) => eval(g).set.gun === "rapid", D), "a blaster can be chosen");
  await p.click(".ba-go"); await until(p, ["play"]);
  const see = () => p.evaluate((g) => { const w = eval(g).world(), a = w.p; return { x: a.x, y: a.y, z: a.z, yaw: a.yaw, pitch: a.pitch, ammo: a.ammo[a.gun], gun: a.gun }; }, D);
  const a = await see();
  await p.evaluate(() => { for (let i = 0; i < 10; i++) document.dispatchEvent(new MouseEvent("mousemove", { movementX: 30, movementY: -12 })); });
  const c = await see(); ok(c.yaw < a.yaw - 0.1 && c.pitch > a.pitch + 0.05, "the mouse looks about");
  await p.evaluate((g) => { const w = eval(g).world(); w.place(); w.bots.forEach((b) => { b.x = 1.5; b.z = 1.5; }); }, D);
  const f = await see(); await p.keyboard.down("KeyW"); await p.waitForTimeout(700); await p.keyboard.up("KeyW"); const h = await see(); ok(Math.hypot(h.x - f.x, h.z - f.z) > 1.2, "W walks");
  await p.keyboard.down("Space"); await p.waitForTimeout(180); const j = await see(); await p.keyboard.up("Space"); ok(j.y > h.y + 0.3, "Space jumps");
  await p.mouse.down(); await p.waitForTimeout(500); await p.mouse.up(); ok((await see()).ammo < 42, "a click fires");
  await p.keyboard.press("2"); ok((await see()).gun === "burst", "number keys change blaster");
  await p.keyboard.press("KeyP"); await p.waitForTimeout(200);
  ok(await p.evaluate((g) => eval(g).G.paused && !!document.querySelector(".is-pause .ba-go"), D), "P pauses"); await axe(p, "pause"); await shot(p, "mouse-pause");
  const t0 = await p.evaluate((g) => eval(g).world().t, D); await p.waitForTimeout(300); ok(await p.evaluate(([g, t]) => eval(g).world().t === t, [D, t0]), "nothing moves while paused");
  await p.keyboard.press("Escape"); await p.waitForTimeout(150); ok(await p.evaluate((g) => !eval(g).G.paused, D), "Escape carries on");
  await p.keyboard.press("KeyP"); await p.waitForTimeout(150); await p.getByText("End here and see my score").click(); await p.waitForSelector(".st-results");
  ok(/ended early/.test(await p.textContent(".st-res-title")), "a match can end early with its score");
  await p.click(".st-x"); await p.waitForTimeout(150); ok(await p.evaluate(() => document.getElementById("st-stage").hidden && document.activeElement.getAttribute("data-st-start") === "arena"), "leaving goes back to the page");
  // again: Escape in the lobby leaves, and the game's files are not fetched twice
  p.asked.length = 0; await p.click('[data-st-start="arena"]'); await p.waitForSelector(".ba-go"); ok(!p.asked.some((u) => /arena\.js/.test(u)), "a second match fetches nothing again");
  await p.keyboard.press("Escape"); await p.waitForTimeout(200); ok(await p.evaluate(() => document.getElementById("st-stage").hidden), "Escape leaves the lobby");
  await p.context().close();
}

// 3c. thumbs
async function thumbs() {
  const p = await open({ viewport: { width: 740, height: 360 }, hasTouch: true, isMobile: true, deviceScaleFactor: 1 }), D = G();
  await p.goto(BASE + "/ks4/stretch/imedia/research-methods-and-sources/");
  await p.tap('[data-st-start="arena"]'); await p.waitForSelector(".ba-go"); await p.waitForTimeout(300); await shot(p, "thumbs-lobby"); await p.tap(".ba-go"); await until(p, ["play"]);
  const small = await p.evaluate(() => [...document.querySelectorAll(".ba-pad, .ba-pause")].filter((n) => { const r = n.getBoundingClientRect(); return r.width < 44 || r.height < 44 || r.right > innerWidth || r.bottom > innerHeight || r.top < 0; }).map((n) => n.className));
  ok(!small.length, "thumb buttons are big enough and on the screen: " + small);
  const drag = (sel, dx, dy) => p.evaluate(async ([sel, dx, dy]) => { const n = document.querySelector(sel), r = n.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, e = (t, a, b) => n.dispatchEvent(new PointerEvent(t, { pointerId: 7, clientX: a, clientY: b, bubbles: true, pointerType: "touch" })); e("pointerdown", x, y); e("pointermove", x + dx, y + dy); await new Promise((r) => setTimeout(r, 600)); e("pointerup", x + dx, y + dy); }, [sel, dx, dy]);
  const at = () => p.evaluate((g) => { const w = eval(g).world(); return [w.p.x, w.p.z, w.p.yaw, w.p.y]; }, D);
  let a = await at(); await drag(".ba-move", 0, -60); let b = await at(); ok(Math.hypot(b[0] - a[0], b[1] - a[1]) > 0.8, "the left thumb walks");
  await drag(".ba-look", 60, 0); a = await at(); ok(Math.abs(a[2] - b[2]) > 0.1, "the right thumb looks about");
  await shot(p, "thumbs-play");
  await p.context().close();
}

// 3d. a browser with no 3D graphics
async function flat() {
  const p = await open({}, () => { const was = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k, ...r) { return k === "webgl2" ? null : was.call(this, k, ...r); }; });
  await p.goto(BASE + "/ks3/stretch/using-computers/lesson-1/"); await p.click('[data-st-start="arena"]');
  await p.waitForFunction(() => /needs 3D graphics/.test(document.getElementById("st-stage").textContent), null, { timeout: 8000 }).then(() => ok(true, ""), () => ok(false, "no 3D graphics gives a message"));
  await shot(p, "flat"); await p.click(".st-splash .st-go"); await p.waitForTimeout(300); ok(/City Run/.test(await p.textContent(".st-top")), "and offers another game");
  await p.context().close();
}

// 2. every question fits above the sight
async function fits() {
  const size = [[1024, 600, 0.47], [740, 360, 0.47], [390, 780, 0.47]], qs = [...all.values()].filter((q) => q.opts), worst = [];
  await Promise.all(size.map(async ([w, h, most]) => {
    const p = await open({ viewport: { width: w, height: h }, ...(w < 1000 ? { hasTouch: true, isMobile: true, deviceScaleFactor: 1 } : {}) }, BLANK);
    await p.goto(BASE + "/ks3/stretch/using-computers/lesson-1/"); await p.click('[data-st-start="arena"]'); await p.waitForSelector(".ba-go"); await p.click(".ba-go");
    const r = await p.evaluate(([g, qs, most]) => {
      const D = eval(g), out = []; D.pause(true); let max = 0;
      // the page behind takes no part, so it is not laid out again each time
      for (let n = D.U.root; n.parentElement && n !== document.body; n = n.parentElement) [...n.parentElement.children].forEach((c) => { if (c !== n && n.parentElement === document.body && !/^(SCRIPT|STYLE|LINK)$/.test(c.tagName)) c.style.display = "none"; });
      qs.forEach((q) => {
        D.card(q); const c = D.U.card, b = c.getBoundingClientRect(), part = b.bottom / innerHeight, wide = [...c.querySelectorAll(".ba-qt, .ba-code pre, .ba-opt > span")].some((n) => n.scrollWidth > n.clientWidth + 1 || n.scrollHeight > n.clientHeight + 3);
        max = Math.max(max, part); if (part > most || wide || b.left < 0 || b.right > innerWidth) out.push([Math.round(part * 100), wide, c.textContent.slice(0, 110)]);
      });
      return { out, max };
    }, [G(), qs, most]);
    worst.push(`${w} by ${h}: ${Math.round(r.max * 100)}%`);
    r.out.sort((a, b) => b[0] - a[0]).slice(0, 6).forEach((x) => bad(`${w} by ${h}`, `${r.out.length} questions do not fit, such as (${x[0]}% down${x[1] ? ", cut off" : ""}) ${x[2]}`));
    await p.context().close();
  }));
  return worst.sort().join(", ");
}

const list = LESSONS.slice(), took = {};
const ONLY = arg("only").split(",").filter(Boolean);
const timed = (n, f) => {
  if (ONLY.length && !ONLY.includes(n)) return Promise.resolve();
  const t = Date.now();
  return f().catch((e) => bad(n, "the test stopped: " + String(e.message).split("\n")[0])).then((v) => { took[n] = Math.round((Date.now() - t) / 1000); return v; });
};
await Promise.all([timed("keyboard", keyboard), timed("hard", () => hard("/ks5/stretch/ocr/data-types-and-boolean-algebra/", false)).then(() => timed("hard", () => hard("/ks3/stretch/networks-and-cyber-security/lesson-2/", true))), timed("lessons", () => Promise.all([lessons(list), lessons(list)])), timed("mouse", mouse).then(() => timed("thumbs", thumbs)).then(() => timed("flat", flat))]);
const room = await timed("fits", fits);
await browser.close(); server.close();
if (process.argv.includes("--times")) console.log(JSON.stringify(took));
if (problems.length) { console.error("Block Arena's pages FAILED:\n  " + problems.join("\n  ")); process.exit(1); }
console.log(`Block Arena's pages: ${LESSONS.length} lessons deal fair matches, ${all.size} questions, ${features} feature checks. Lowest the question card reaches: ${room}.`);
