// Tests the Coding Lab in the built pages, in Chromium.
//
// tools/check_lab.py proves the tasks. This proves the pages, by using them:
//   python    types an answer to all 63 Python tasks with real keys, the way a
//             student would, runs it, answers its questions and has it checked;
//   scratch   opens every step of the 21 Scratch tasks, plays every film, ticks
//             every list, and takes the screenshot, allowed, refused and missing;
//   editor    pasting and copying, Stop, mistakes, files, Start again, sizes,
//             symbol keys, saved work and the screenshot of a program;
//   engine    Python from the site's own copy, no Python at all, and a page
//             opened again with and without a connection;
//   walk      Next from the first page of every task to its last, on a laptop and
//             on a phone: each step starts at its top, and on a laptop Next and
//             Run stay in sight;
//   look      every step of every task at seven sizes: nothing is cut off, and
//             nothing makes the page scroll sideways;
//   reading   without JavaScript, on paper, and with the keyboard alone;
//   links     every way in from the rest of the site, and back to the lesson.
//
// Needs a build in dist/ (python3 build.py), Playwright with Chromium, and
// PYODIDE_DIR, the unpacked pyodide package from npm, because the tests load
// nothing from the internet. Run from the repository root:
//   PYODIDE_DIR=... node tools/check_lab_pages.mjs
// With --axe=path/to/axe.min.js it also runs the axe accessibility rules.
// --only=python,look runs some parts, and --dist=folder tests another build.
import { execFileSync } from "child_process";
import fs from "fs";
import http from "http";
import path from "path";
import { createRequire } from "module";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const arg = (n) => (process.argv.find((a) => a.startsWith(`--${n}=`)) || "").slice(n.length + 3);
const DIST = path.resolve(arg("dist") || path.join(ROOT, "dist"));
const AXE = arg("axe"), ONLY = arg("only").split(",").filter(Boolean), PYO = process.env.PYODIDE_DIR;
if (!PYO) { console.error("PYODIDE_DIR is not set: it is the unpacked pyodide package from npm"); process.exit(1); }

// every task, its answer, what to type into it and what it then shows
const LABS = JSON.parse(execFileSync("python3", ["-c", `
import json, sys, tempfile, shutil
sys.path.insert(0, ${JSON.stringify(ROOT)})
from content import coding_lab as lab
from content.coding_lab import model
home, out = tempfile.mkdtemp(), []
for x in lab.LABS:
    rows = []
    for i, t in enumerate(x.tasks):
        # pages: what it is, its steps (or one page that says what to make) and the list
        row = {"title": t.title, "steps": len(t.steps), "checks": len(t.checks), "pages": 3 if i in model.BRIEF else len(t.steps) + 2}
        if x.tool == "python":
            pictured = [k for k, s in enumerate(t.steps, 1) if s.code is not False]
            row.update(pictured=model.plain("\\n".join(l for l, _ in t.step_code(pictured[-1]))))
            shown, res = model.run(t.model(), t.demo, t.files, t.seed, t.random, home)
            row.update(code=t.model(), demo=t.demo, random="random" in t.model(), shown="".join(s for _, s in shown), wrong=t.wrong[0][0], fails=t.wrong[0][1])
        rows.append(row)
    out.append({"slug": x.slug, "topic": x.topic, "lesson": x.lesson, "tool": x.tool, "year": x.year, "url": x.url, "tasks": rows})
shutil.rmtree(home)
print(json.dumps(out))`], { encoding: "utf8", maxBuffer: 1e8 }));

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".jpg": "image/jpeg", ".zip": "application/zip",
                ".json": "application/json", ".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2", ".wasm": "application/wasm", ".webmanifest": "application/manifest+json" };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p.endsWith("/")) p += "index.html";
  const file = path.join(DIST, p);
  if (!file.startsWith(DIST) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
  fs.createReadStream(file).pipe(res);
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const BASE = "http://localhost:" + server.address().port;

const problems = [], notes = [];
let good = 0;
const bad = (what) => { if (problems.length < 60 && !problems.includes(what)) problems.push(what); };
const ok = (cond, what) => { if (cond) good += 1; else bad(what); return !!cond; };
const same = (a, b, what) => ok(a === b, `${what}: ${JSON.stringify(a)}, not ${JSON.stringify(b)}`);

/* ------------------------------------------------------------- opening pages */
const browser = await chromium.launch();
// from: where Python comes from: "public" (the usual address), "own" (this site's copy, because the usual
// address is refused), "silent" (this site's copy, because the usual address never answers) or "none"
async function visit(url, { w = 1366, h = 768, touch = false, calm = true, js = true, from = "public", workers = "block", perms = [], on = browser, before } = {}) {
  const c = await on.newContext({ viewport: { width: w, height: h }, hasTouch: touch, isMobile: touch, reducedMotion: calm ? "reduce" : "no-preference", javaScriptEnabled: js, serviceWorkers: workers, permissions: perms });
  const net = { from };
  const send = (r, name) => { const f = path.join(PYO, name); return fs.existsSync(f) ? r.fulfill({ path: f, contentType: TYPES[path.extname(f)] || "application/octet-stream", headers: { "access-control-allow-origin": "*" } }) : r.abort(); };
  await c.route((u) => !u.href.startsWith(BASE) && !/^(data|blob):/.test(u.href), (r) => {
    const m = /cdn\.jsdelivr\.net\/(?:pyodide\/v[\d.]+\/full|npm\/pyodide@[\d.]+)\/([\w.-]+)$/.exec(r.request().url());
    if (m && net.from === "silent") return;
    return m && net.from === "public" ? send(r, m[1]) : r.abort();
  });
  const own = fs.existsSync(path.join(DIST, "assets/pyodide/pyodide.mjs"));   // built with PYODIDE_DIR, as deploy.yml does
  await c.route(BASE + "/assets/pyodide/*", (r) => (net.from !== "own" && net.from !== "silent" ? r.fulfill({ status: 404, body: "" }) : own ? r.continue() : send(r, path.basename(new URL(r.request().url()).pathname))));
  const p = await c.newPage();
  p.setDefaultTimeout(45000);   // Python is slow to start when other tests share the computer
  p.on("pageerror", (e) => bad(`${url}: ${e.message.slice(0, 200)}`));
  p.on("console", (m) => { if (m.type() === "error" && !/net::|Failed to load resource/.test(m.text())) bad(`${url}: ${m.text().slice(0, 200)}`); });
  if (before) await p.addInitScript(before);
  await p.goto(BASE + url);
  p.net = net;
  return p;
}
const done = (p) => p.context().close();
const T = ".lab-task:not([hidden])", text = (p, sel) => p.locator(sel).first().textContent();
const saved = (p, key) => p.evaluate((k) => JSON.parse(localStorage.getItem("mskprod:" + k)), key);
async function axe(p, where, off = []) {
  if (!AXE) return;
  if (!(await p.evaluate(() => !!window.axe))) await p.addScriptTag({ path: AXE });
  const found = await p.evaluate((o) => window.axe.run(document, { resultTypes: ["violations"], rules: Object.fromEntries(o.map((x) => [x, { enabled: false }])) }).then((r) => r.violations.map((v) => `${v.id}: ${v.nodes.slice(0, 2).map((n) => n.target.join(" ") + " " + (n.any[0] || n.all[0] || n.none[0] || {}).message).join(" | ")}`)), off);
  found.forEach((f) => bad(`${where}: ${f.slice(0, 420)}`));
  if (!found.length) good += 1;
}

/* ------------------------------------------------- typing, as a student does */
async function write(p, code) {
  await p.locator(".lab-type").click();
  const lines = code.split("\n");
  for (let i = 0; i < lines.length; i++) {
    const want = /^ */.exec(lines[i])[0].length, words = lines[i].slice(want);
    if (i) await p.keyboard.press("Enter");
    if (!words) continue;
    // the editor has already moved the line in: put right only what it cannot know
    let have = await p.evaluate(() => { const a = document.querySelector(".lab-type"), t = a.value.slice(0, a.selectionStart); return t.length - t.lastIndexOf("\n") - 1; });
    for (; have > want; have -= have % 4 || 4) await p.keyboard.press("Backspace");
    for (; want - have >= 4; have += 4) await p.keyboard.press("Tab");
    await p.keyboard.type(" ".repeat(want - have) + words);
  }
}
const finished = (p) => p.waitForFunction(() => /^(Finished|Stopped)$/.test(document.querySelector(".lab-state").textContent));
const asked = (p) => p.waitForFunction(() => /^(Finished|Stopped)$/.test(document.querySelector(".lab-state").textContent) || (document.querySelector(".lab-ask input") && !document.querySelector(".lab-ask input").value)).then(() => p.locator(".lab-ask input").count());
async function run(p, answers = [], more = []) {
  await p.click("[data-do=run]");
  for (const a of [...answers, ...more]) { if (!(await asked(p))) break; await p.locator(".lab-ask input").fill(a); await p.keyboard.press("Enter"); }
  await finished(p);
}
// what to go on typing when the computer has picked something at random
const TRY = { "Guess the number": [...Array(20)].map((_, i) => String(i + 1)), Battleships: [...Array(25)].flatMap((_, i) => [String(Math.floor(i / 5)), String(i % 5)]),
              "Snakes and ladders": Array(300).fill(""), "Secret word": [..."abcdefghijklmnopqrstuvwxyz"] };
const screen = (p) => p.evaluate(() => document.querySelector(".lab-screen").textContent);
const marked = (p) => p.waitForFunction(() => { const b = document.querySelector("[data-do=check]"); return !b.hasAttribute("aria-busy") && document.querySelector(".lab-task:not([hidden]) .lab-said"); });
async function check(p) { await p.evaluate(() => document.querySelectorAll(".lab-task:not([hidden]) .lab-said").forEach((n) => n.remove())); await p.click("[data-do=check]"); await marked(p); return p.evaluate(() => [...document.querySelectorAll(".lab-task:not([hidden]) .lab-checks > li")].map((li) => li.classList.contains("is-ok"))); }
const pageOf = (p, k) => p.locator(`${T} .lab-dots button`).nth(k).click();

/* --------------------------------------------------------------- the parts */
const parts = {};
const PY = LABS.filter((x) => x.tool === "python"), SC = LABS.filter((x) => x.tool === "scratch");

PY.forEach((lab, at) => {
  parts["python" + (at + 1)] = async () => {
    const p = await visit(lab.url);
    for (let i = 0; i < lab.tasks.length; i++) {
      const t = lab.tasks[i], where = `${lab.slug} task ${i + 1}`;
      if (i) await p.locator(`${T} .lab-won a`).click();   // Next task, from the one before
      same(await text(p, `${T} h2`), t.title, where + " title");
      same(await p.locator(`${T} .lab-dots button`).count(), t.pages, where + " pages");
      if (i === 0) {   // every line of the last picture is ticked once it is typed
        await write(p, t.pictured); await p.waitForTimeout(220);
        const left = await p.evaluate(() => { const dots = () => document.querySelectorAll(".lab-task:not([hidden]) .lab-dots button"); for (let k = dots().length - 1; k >= 0; k--) { dots()[k].click(); const pic = document.querySelector(".lab-task:not([hidden]) .lab-page:not([hidden]) .has-ticks"); if (pic) return [...pic.querySelectorAll(".lab-line")].filter((l) => l.textContent.replace(/^\d+/, "").trim() && !l.classList.contains("is-typed")).map((l) => l.textContent); } return ["no picture"]; });
        same(left.length, 0, `${where}: lines without a tick ${JSON.stringify(left)}`); ok(await p.locator(`${T} .lab-next.is-ready`).count(), where + ": Next is not ready"); await p.click("[data-do=clear]");
      }
      await write(p, t.code);
      same((await p.inputValue(".lab-type")).replace(/ +$/gm, ""), t.code, where + " typed");
      await run(p, t.demo, TRY[t.title]);
      const got = await screen(p);
      if (!t.random) same(got.replace(/\n$/, ""), t.shown.replace(/\n$/, ""), where + " screen");
      else ok(!(await p.locator(".lab-err").count()), `${where}: stopped with ${got.slice(-200)}`);
      const r = await check(p);
      ok(r.length === t.checks && r.every(Boolean), `${where}: a right answer is marked ${JSON.stringify(r)}: ${await p.evaluate(() => (document.querySelector(".lab-why") || {}).textContent)}`);
      ok(await p.locator(`${T} .lab-won`).isVisible(), where + ": no Well done");
    }
    same(JSON.stringify((await saved(p, "lab"))[lab.slug]), JSON.stringify(lab.tasks.map(() => 1)), lab.slug + " tasks saved as done");
    same(await p.locator(".lab-strip .is-done").count(), lab.tasks.length, lab.slug + " tasks shown as done");
    const next = PY[at + 1]; same(await p.locator(`${T} .lab-won a`).count(), next ? 1 : 0, lab.slug + " way to the next lab");
    if (next) same(await p.locator(`${T} .lab-won a`).getAttribute("href"), next.url, lab.slug + " next lab");
    // a wrong answer is told what to try, and is no longer finished
    const t = lab.tasks[lab.tasks.length - 1]; await p.click("[data-do=clear]"); await write(p, t.wrong); const r = await check(p);
    ok(!r[t.fails - 1], `${lab.slug}, last task: a wrong answer passes check ${t.fails}`); ok(!(await p.locator(`${T} .lab-won`).isVisible()), lab.slug + ": a wrong answer is praised");
    ok(await p.locator(`${T} .lab-why, ${T} .lab-tip:not([hidden]), .lab-err`).count(), lab.slug + ": a wrong answer gets no advice");
    await done(p);
  };
});

SC.forEach((lab) => {
  parts["scratch " + lab.lesson] = async () => {
    const p = await visit(lab.url), link = p.locator(".lab-open a");
    same(await link.getAttribute("href"), "https://scratch.mit.edu/projects/editor/", lab.slug + " Open Scratch"); same(await link.getAttribute("target"), "_blank", lab.slug + " opens a new tab"); ok(/noopener/.test(await link.getAttribute("rel")), lab.slug + ": noopener");
    for (let i = 0; i < lab.tasks.length; i++) {
      const t = lab.tasks[i], where = `${lab.slug} task ${i + 1}`;
      if (i) await p.locator(".lab-strip a").nth(i).click();
      const play = p.locator(`${T} .lab-play`), pic = p.locator(`${T} .lab-film img`), still = await pic.getAttribute("src");
      const loaded = (sel) => p.waitForFunction((s) => [...document.querySelectorAll(s)].every((x) => x.complete && x.naturalWidth), sel);
      await play.click(); ok(/Stop/.test(await play.textContent()) && (await pic.getAttribute("src")) !== still, where + ": Play does not play"); await loaded(`${T} .lab-film img`);
      await play.click(); same(await pic.getAttribute("src"), still, where + " Stop");
      await play.click(); await p.locator(`${T} .lab-next`).click(); same(await pic.getAttribute("src"), still, where + " film left playing");
      for (let k = 1; k <= t.pages - 2; k++) {
        same(await p.locator(`${T} .lab-page:not([hidden])`).count(), 1, `${where} page ${k}: pages showing`);
        await loaded(`${T} .lab-page:not([hidden]) img`).catch(() => bad(`${where} page ${k}: a picture is missing`));
        const alt = await p.evaluate(() => [...document.querySelectorAll(".lab-task:not([hidden]) .lab-page:not([hidden]) img")].filter((x) => (x.alt || "").length < 12).length); same(alt, 0, `${where} page ${k}: pictures without a description`);
        await p.locator(`${T} .lab-next`).click();
      }
      const rows = p.locator(`${T} .lab-checks > li`); same(await rows.count(), t.checks, where + " list");
      for (let k = 0; k < t.checks; k++) {
        await rows.nth(k).locator("summary").click(); ok(await rows.nth(k).locator(".lab-tip").isVisible(), `${where}: Not yet? ${k + 1} shows nothing`); await rows.nth(k).locator("summary").click();
        ok(!(await p.locator(`${T} .lab-won`).count()) || !(await p.locator(`${T} .lab-won`).isVisible()), where + ": finished too soon"); await rows.nth(k).locator("label").click();
      }
      ok(await p.locator(`${T} .lab-won`).isVisible(), where + ": no Well done"); same((await saved(p, "lab"))[lab.slug][i], 1, where + " saved");
      await rows.nth(0).locator("label").click(); ok(!(await p.locator(`${T} .lab-won`).isVisible()), where + ": still finished after a tick is taken off"); same((await saved(p, "lab"))[lab.slug][i], 0, where + " no longer done");
      await rows.nth(0).locator("label").click();
      for (const h of await p.locator(`${T} .lab-hint summary`).all()) { await h.click(); } await loaded(`${T} .lab-hint img`).catch(() => bad(where + ": a hint's picture is missing"));
    }
    await p.reload(); same(await p.locator(".lab-strip .is-done").count(), lab.tasks.length, lab.slug + " done after opening it again"); same(await p.locator(`${T} .lab-checks input:checked`).count(), lab.tasks[lab.tasks.length - 1].checks, lab.slug + " ticks after opening it again");
    await done(p);
  };
});

parts["scratch screenshot"] = async () => {
  // a second tab stands in for Scratch, and the browser is told to choose it
  let full; try { full = await chromium.launch({ channel: "chromium", args: ["--auto-select-tab-capture-source-by-title=Stand in for Scratch"] }); } catch (e) { notes.push("the picture of another tab was not tested: it needs the full Chromium"); return; }
  const p = await visit(SC[0].url, { on: full, perms: ["clipboard-read", "clipboard-write"] }), s = await p.context().newPage();
  await s.setContent('<title>Stand in for Scratch</title><body style="margin:0;background:#f0f"><h1 style="color:#fff">My project</h1>'); await p.bringToFront();
  const last = async () => { await p.waitForFunction(() => { const m = document.querySelector(".lab-end .snap-msg"); return m && m.textContent; }); return text(p, ".lab-end .snap-msg"); };
  await p.click(".lab-end [data-do=snap]"); ok(/copied/i.test(await last()), "the picture of Scratch is not copied: " + (await last())); await p.waitForSelector(".lab-view img");
  const seen = await p.evaluate(async () => {
    const it = (await navigator.clipboard.read())[0], b = await createImageBitmap(await it.getType("image/png")), c = document.createElement("canvas"); c.width = b.width; c.height = b.height; const g = c.getContext("2d"); g.drawImage(b, 0, 0);
    const d = g.getImageData(0, 0, c.width, c.height).data; let pink = 0; // video shifts colours a little
    for (let i = 0; i < d.length; i += 4) if (d[i] > 220 && d[i + 1] < 80 && d[i + 2] > 220) pink++;
    return { w: b.width, h: b.height, pink: pink / (b.width * b.height) };
  });
  ok(seen.w > 900 && seen.pink > .4, "the copied card does not hold the other tab: " + JSON.stringify(seen)); ok(!(await p.locator(".lab-work").count()), "the card is left on the page"); await axe(p, "a Scratch lab with its picture");
  await full.close();
  for (const [name, before, want] of [["refused", () => { navigator.mediaDevices.getDisplayMedia = () => Promise.reject(new DOMException("no", "NotAllowedError")); }, /No picture was taken/], ["missing", () => { Object.defineProperty(MediaDevices.prototype, "getDisplayMedia", { value: undefined }); }, /Open your Scratch tab and press/]]) {
    const q = await visit(SC[0].url, { before }); await q.click(".lab-end [data-do=snap]"); await q.waitForSelector(".lab-end .snap-msg"); await q.waitForFunction(() => document.querySelector(".lab-end .snap-msg").textContent);
    ok(want.test(await text(q, ".lab-end .snap-msg")), `screenshot ${name}: ${await text(q, ".lab-end .snap-msg")}`); ok(!(await q.locator(".lab-end [data-do=snap]").getAttribute("aria-busy")), `screenshot ${name}: the button stays busy`); await done(q);
  }
};

parts.editor = async () => {
  const lab = PY[0], p = await visit(lab.url, { perms: ["clipboard-read", "clipboard-write"], calm: false }), area = p.locator(".lab-type"), toast = () => text(p, ".lab-toast");
  // no pasting in, no copying out
  await p.evaluate(() => navigator.clipboard.writeText('print("pasted")')); await area.click(); await p.keyboard.press("Control+V"); await p.waitForTimeout(80); same(await area.inputValue(), "", "after pasting"); ok(/type it yourself/.test(await toast()), "pasting says nothing: " + (await toast()));
  await p.evaluate(() => { const a = document.querySelector(".lab-type"), d = new DataTransfer(); d.setData("text/plain", "print(1)"); for (const t of ["dragover", "drop"]) a.dispatchEvent(new DragEvent(t, { bubbles: true, cancelable: true, dataTransfer: d })); a.dispatchEvent(new InputEvent("beforeinput", { bubbles: true, cancelable: true, inputType: "insertFromDrop", data: "print(1)" })); }); same(await area.inputValue(), "", "after dropping text");
  const long = await p.evaluate(() => !document.querySelector(".lab-type").dispatchEvent(new InputEvent("beforeinput", { bubbles: true, cancelable: true, inputType: "insertText", data: "print('one')\nprint('two')" }))); ok(long, "several lines can be put in at once");
  await write(p, 'name = "Zara"\nprint(name)'); await p.keyboard.press("Control+A"); await p.keyboard.press("Control+C"); await p.keyboard.press("Control+X"); await p.waitForTimeout(80); same(await p.evaluate(() => navigator.clipboard.readText()), 'print("pasted")', "the clipboard after copying from the editor"); same(await area.inputValue(), 'name = "Zara"\nprint(name)', "after cutting");
  await pageOf(p, 1); await p.evaluate(() => { const r = document.createRange(); r.selectNodeContents(document.querySelector(".lab-task:not([hidden]) .lab-page:not([hidden])")); getSelection().removeAllRanges(); getSelection().addRange(r); }); await p.keyboard.press("Control+C"); await p.waitForTimeout(80); same(await p.evaluate(() => navigator.clipboard.readText()), 'print("pasted")', "the clipboard after copying from a step");
  // tidying keys
  await p.click("[data-do=clear]"); await write(p, "if 1 > 0:"); await p.keyboard.press("Enter"); same(await area.inputValue(), "if 1 > 0:\n    ", "the line after a colon"); await p.keyboard.type("print(1)"); await p.keyboard.press("Enter"); same((await area.inputValue()).split("\n").pop(), "    ", "the line after that"); await p.keyboard.press("Backspace"); same((await area.inputValue()).split("\n").pop(), "", "after Backspace");
  await p.keyboard.press("Control+A"); await p.keyboard.press("Tab"); ok((await area.inputValue()).startsWith("    if") && (await area.inputValue()).includes("\n        print"), "Tab does not move the chosen lines in"); await p.keyboard.press("Shift+Tab"); ok((await area.inputValue()).startsWith("if"), "Shift and Tab does not move them back"); await p.keyboard.press("Control+Z"); ok((await area.inputValue()).startsWith("    if"), "Undo does not work");
  // Start again, and changing your mind
  const before = await area.inputValue(); await p.click("[data-do=clear]"); same(await area.inputValue(), "", "after Start again"); await p.click(".lab-toast button"); same(await area.inputValue(), before, "after Undo"); await p.click("[data-do=clear]");
  // curly speech marks from a phone or a Mac become straight ones
  await p.evaluate(() => { const a = document.querySelector(".lab-type"); a.focus(); document.execCommand("insertText", false, "print(\u201Chi\u201D)"); }); same(await area.inputValue(), 'print("hi")', "curly speech marks"); await p.click("[data-do=clear]");
  // a loop that never ends can be stopped, and stops by itself
  await write(p, "while True:\n    pass"); await p.click("[data-do=run]"); await p.waitForFunction(() => document.querySelector(".lab-state").textContent === "Running"); ok(/Stop/.test(await text(p, "[data-do=run]")), "Run does not turn into Stop"); await p.click("[data-do=run]"); same(await text(p, ".lab-state"), "Stopped", "after Stop");
  await p.click("[data-do=clear]"); await write(p, "print(6 * 7)"); await run(p); same((await screen(p)).trim(), "42", "a program after Stop");
  // a mistake is explained, with its line
  await p.click("[data-do=clear]"); await write(p, 'score = 5\nprint("Score:", scor)'); await run(p); const err = await text(p, ".lab-err"); ok(/Line 2/.test(err) && /scor/.test(err), "a spelling mistake: " + err); same(await text(p, ".lab-nums b"), "2", "the marked line"); await axe(p, "a lab with a mistake");
  await p.click("[data-do=clear]"); await write(p, 'print("hello"'); await run(p); ok(/Line 1/.test(await text(p, ".lab-err")), "a missing bracket: " + (await text(p, ".lab-err")));
  // sizes, saved work, and one task's work kept apart from another's
  const size = () => p.evaluate(() => getComputedStyle(document.querySelector(".lab-type")).fontSize), was = await size(); await p.click("[data-do=bigger]"); ok(parseFloat(await size()) > parseFloat(was), "Bigger text does nothing"); await p.waitForTimeout(250);
  await p.reload(); same(await area.inputValue(), 'print("hello"', "the program after opening the page again"); ok(parseFloat(await size()) > parseFloat(was), "the size after opening the page again"); await p.locator(".lab-strip a").nth(1).click(); same(await area.inputValue(), "", "task 2's program"); same(await p.evaluate(() => location.hash), "#task-2", "the address of task 2"); await p.goBack(); same(await text(p, `${T} h2`), lab.tasks[0].title, "after going back");
  // Screenshot: nothing to take, then the program, its screen and the list
  await p.click("[data-do=clear]"); await p.click(".lab-acts [data-do=snap]"); ok(/Type your program first/.test(await toast()), "a screenshot of nothing"); await write(p, lab.tasks[0].code); await run(p); await p.click(".lab-acts [data-do=snap]"); await p.waitForFunction(() => { const m = document.querySelector(".lab-acts .snap-msg"); return m && m.textContent; }); ok(/copied/i.test(await text(p, ".lab-acts .snap-msg")), "the screenshot: " + (await text(p, ".lab-acts .snap-msg")));
  const card = await p.evaluate(async () => { const b = await createImageBitmap(await (await navigator.clipboard.read())[0].getType("image/png")); return [b.width, b.height]; }); ok(card[0] > 600 && card[1] > 300, "the screenshot is " + card.join(" by ")); same(await p.locator(".lab-work").count(), 0, "cards left on the page");
  await done(p);
  // files: made, shown, kept for the next run, and cleared
  const f = await visit(PY[8].url), code = 'with open("notes.txt", "a") as file:\n    file.write("one\\n")\nwith open("notes.txt") as file:\n    print(file.read())';
  await write(f, code); await run(f); ok(/notes\.txt/.test(await text(f, ".lab-files")), "the file is not shown"); await run(f); same((await screen(f)).trim(), "one\none", "the file on the second run"); await f.reload(); ok(/one\none/.test(await text(f, ".lab-files")), "the file after opening the page again"); await f.click("[data-do=clear]"); ok(!(await f.locator(".lab-files").isVisible()) || !/notes/.test(await text(f, ".lab-files")), "the file after Start again"); await done(f);
};

parts["a loop left alone"] = async () => { const p = await visit(PY[3].url); await write(p, "n = 1\nwhile n > 0:\n    n = n + 1"); await run(p); const e = await text(p, ".lab-err"); ok(/loop/i.test(e), "a loop that never ends: " + e); await p.click("[data-do=clear]"); await write(p, 'print("still here")'); await run(p); same((await screen(p)).trim(), "still here", "after a loop that never ends"); await done(p); };

parts.engine = async () => {
  const code = 'print("hello")';
  const own = await visit(PY[0].url, { from: "own" }); await write(own, code); await run(own); same((await screen(own)).trim(), "hello", "Python from this site's own copy"); await done(own);
  const quiet = await visit(PY[0].url, { from: "silent" }); await write(quiet, code); await run(quiet); same((await screen(quiet)).trim(), "hello", "Python when the usual address never answers"); await done(quiet);
  const none = await visit(PY[0].url, { from: "none" }); await write(none, code); await none.click("[data-do=run]"); await none.waitForSelector(".lab-err"); ok(/check the internet connection/.test(await text(none, ".lab-err")), "with no Python: " + (await text(none, ".lab-err"))); ok(/Run/.test(await text(none, "[data-do=run]")), "Run does not come back"); none.net.from = "public"; await run(none); same((await screen(none)).trim(), "hello", "after the connection comes back"); await done(none);
};

parts["opened again"] = async () => {
  const p = await visit(PY[0].url, { workers: "allow" }); await p.waitForFunction(() => navigator.serviceWorker && navigator.serviceWorker.controller); await p.reload(); await write(p, 'print("again")'); await run(p); same((await screen(p)).trim(), "again", "a page opened again"); await p.waitForTimeout(400);
  await p.context().setOffline(true); await p.reload(); same(await text(p, "h1"), PY[0].lesson, "a lab opened with no connection"); same(await p.inputValue(".lab-type"), 'print("again")', "its program"); ok(await p.locator(`${T} .lab-next`).isVisible(), "its steps"); await done(p);
};

// from page to page as a reader goes: down to the bottom of each one, then on
[[1366, 768], [390, 844, true]].forEach(([w, h, touch]) => {
  parts[`walk ${w}x${h}`] = async () => {
    const wait = [...LABS]; await Promise.all([0, 1, 2].map(async () => { for (let lab; (lab = wait.shift());) {
      const p = await visit(lab.url, { w, h, touch }); await p.evaluate(() => document.fonts.ready);
      const found = await p.evaluate(async (wide) => {
        const out = [], T = () => document.querySelector(".lab-task:not([hidden])"), rest = () => new Promise((r) => requestAnimationFrame(() => setTimeout(r)));
        document.querySelectorAll("img[loading=lazy]").forEach((i) => { i.loading = "eager"; }); await Promise.all([...document.images].map((i) => i.decode().catch(() => 0)));
        const low = document.querySelector(".site-header, body > header").getBoundingClientRect().bottom;
        const look = (at) => {
          const top = T().querySelector(".lab-page:not([hidden]) h3").getBoundingClientRect().top, n = T().querySelector(".lab-nav").getBoundingClientRect();
          if (top < low - 1 || (n.bottom > innerHeight + 1 && top > low + 40)) out.push(`${at} starts ${Math.round(top)} from the top of the window`);
          if (wide && (n.bottom > innerHeight + 1 || n.top < low)) out.push(`${at}: the way on is out of sight, at ${Math.round(n.top)}`);
          const r = wide && document.querySelector(".lab-desk [data-do=run]"); if (r && r.getBoundingClientRect().top < low) out.push(`${at}: Run is out of sight, at ${Math.round(r.getBoundingClientRect().top)}`);
        };
        for (const [i, a] of [...document.querySelectorAll(".lab-strip a")].entries()) {
          a.click(); const last = T().querySelectorAll(".lab-dots button").length - 1;
          for (let k = 1; k <= last; k++) { T().querySelector(".lab-nav").previousElementSibling.scrollIntoView({ block: "end", behavior: "instant" }); await rest(); T().querySelector(".lab-next").click(); await rest(); look(`task ${i + 1} page ${k}`); }
          for (const k of [last - 1, 1]) { T().querySelectorAll(".lab-dots button")[k].click(); await rest(); look(`task ${i + 1}, back to page ${k},`); if (document.activeElement !== T().querySelectorAll(".lab-dots button")[k]) out.push(`task ${i + 1}: a dot loses the keyboard's place`); }
        }
        return out;
      }, w > 1000);
      found.slice(0, 6).forEach((f) => bad(`${lab.slug} at ${w}x${h}: ${f}`)); if (!found.length) good += 1;
      await done(p);
    } }));
  };
});

// every step of every task, at seven sizes
const SIZES = [[1366, 768], [1280, 640], [1920, 1080], [1024, 768], [820, 1180, true], [390, 844, true], [360, 740, true]];
SIZES.forEach(([w, h, touch]) => {
  parts[`look ${w}x${h}`] = async () => {
    const wide = (at) => `${at} at ${w}x${h}`;
    const hub = await visit("/coding-lab/", { w, h, touch }); ok(await hub.evaluate(() => document.documentElement.scrollWidth <= innerWidth), wide("the hub") + " scrolls sideways"); await axe(hub, wide("the hub")); await done(hub);
    for (const lab of LABS) {
      const p = await visit(lab.url, { w, h, touch }); await p.evaluate(() => document.fonts.ready);
      const found = await p.evaluate(() => {
        const out = [], T = () => document.querySelector(".lab-task:not([hidden])");
        document.querySelectorAll("img[loading=lazy]").forEach((i) => { i.loading = "eager"; });
        [...document.querySelectorAll(".lab-strip a")].forEach((a, i) => {
          a.click();
          T().querySelectorAll(".lab-hint").forEach((d) => { d.open = true; });
          if (new Set([...T().querySelectorAll(".lab-dots button")].map((b) => Math.round(b.getBoundingClientRect().top))).size > 1) out.push(`task ${i + 1}: the dots for its steps take two rows`);
          T().querySelectorAll(".lab-dots button").forEach((_, k) => {
            T().querySelectorAll(".lab-dots button")[k].click();
            const at = `task ${i + 1} page ${k}`, room = document.querySelector(".lab-guide").getBoundingClientRect();
            if (document.documentElement.scrollWidth > innerWidth) out.push(at + ": the page scrolls sideways");
            for (const e of T().querySelectorAll(".lab-page:not([hidden]) *, .lab-hint *, .lab-nav *, header *")) {
              const r = e.getBoundingClientRect(); if (!r.width || e.closest(".sr-only, svg")) continue;
              if (r.right > room.right + 1 || r.left < room.left - 1) if (!e.closest(".lab-lines, .lab-ring")) out.push(`${at}: ${e.className || e.tagName} sticks out`);
            }
            for (const e of T().querySelectorAll(".lab-page:not([hidden]) .lab-lines, .lab-hint .lab-lines, .lab-page:not([hidden]) .lab-shown")) if (e.scrollWidth > e.clientWidth + 1) out.push(`${at}: a picture of code is cut off by ${e.scrollWidth - e.clientWidth}`);
            if (innerWidth > 1000) for (const e of T().querySelectorAll(".lab-page:not([hidden]) .lab-line code, .lab-hint .lab-line code")) if (e.offsetHeight > parseFloat(getComputedStyle(e).fontSize) * 2.6) out.push(`${at}: a line of code takes two lines: ${e.textContent.trim()}`);
            for (const e of T().querySelectorAll(".lab-nav button:not([hidden]), .lab-play, .lab-hint summary")) { const r = e.getBoundingClientRect(); if (r.width && (r.width < 24 || r.height < 24)) out.push(`${at}: ${e.className} is only ${Math.round(r.width)} by ${Math.round(r.height)}`); }
          });
        });
        for (const e of document.querySelectorAll(".lab-strip a *")) if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== "inline") out.push(`the name ${e.textContent} is cut off`);
        const desk = document.querySelector(".lab-desk"); if (desk) { const r = desk.getBoundingClientRect(); if (r.right > innerWidth || r.width < 280) out.push("the editor does not fit"); for (const b of desk.querySelectorAll(".lab-bar button, .lab-acts .btn")) { const q = b.getBoundingClientRect(); if (q.right > r.right + 1 || q.left < r.left - 1) out.push(`${b.textContent.trim()} sticks out of the editor`); } }
        return [...new Set(out)];
      });
      found.slice(0, 6).forEach((f) => bad(`${wide(lab.slug)}: ${f}`)); if (!found.length) good += 1;
      if (lab === LABS[1] || lab === LABS[5]) for (const k of [0, 2, -1]) { await p.locator(".lab-strip a").first().click(); await p.locator(`${T} .lab-dots button`).nth(k).click(); await axe(p, wide(`${lab.slug} page ${k}`)); }
      await done(p);
    }
  };
});

parts.reading = async () => {
  for (const lab of [LABS[0], LABS[5]]) {
    const n = await visit(lab.url, { js: false }), pages = lab.tasks.reduce((s, t) => s + t.pages, 0);
    same(await n.locator(".lab-page:visible").count(), pages, lab.slug + ": steps to read without JavaScript"); same(await n.locator(".lab-desk:visible, .lab-end:visible, .lab-play:visible").count(), 0, lab.slug + ": buttons that need JavaScript"); if (lab.tool === "python") ok(await n.locator(".lab-noscript").isVisible(), "nothing says that the editor needs JavaScript"); await done(n);
    const q = await visit(lab.url); await q.locator(".lab-strip a").nth(3).click(); await q.evaluate(() => dispatchEvent(new Event("beforeprint"))); await q.emulateMedia({ media: "print" });
    same(await q.locator(".lab-page:visible").count(), lab.tasks[3].steps + 2, lab.slug + ": steps on paper"); same(await q.locator(".lab-desk:visible, .lab-strip:visible, .lab-nav:visible, .lab-side:visible, .lab-ways:visible").count(), 0, lab.slug + ": buttons on paper"); same(await q.locator(`${T} .lab-hint[open]`).count(), await q.locator(`${T} .lab-hint`).count(), lab.slug + ": hints open on paper"); await q.emulateMedia({ media: "screen" }); await q.evaluate(() => dispatchEvent(new Event("afterprint"))); same(await q.locator(`${T} .lab-hint[open]`).count(), 0, lab.slug + ": hints left open"); await done(q);
  }
  // a whole task with the keyboard alone
  const p = await visit(PY[2].url), t = PY[2].tasks[0], here = () => p.evaluate(() => { const a = document.activeElement; return (a.className || "") + " " + a.textContent.trim().slice(0, 30) + (a.getAttribute("data-do") || ""); });
  const tab = async (want, limit = 60) => { for (let i = 0; i < limit; i++) { await p.keyboard.press("Tab"); if (want.test(await here())) { ok(await p.evaluate(() => { const s = getComputedStyle(document.activeElement); return s.outlineStyle !== "none" || !!document.activeElement.closest(".lab-ed:focus-within"); }), `${want}: focus cannot be seen`); return true; } } return ok(false, `Tab never reaches ${want}`); };
  await tab(/lab-next/); await p.keyboard.press("Enter"); ok(/Step 1/.test(await text(p, `${T} .lab-page:not([hidden]) h3`)), "Enter does not start"); await tab(/lab-type/);
  await p.keyboard.type("x = 1"); await p.keyboard.press("Tab"); ok(/lab-type/.test(await here()), "Tab leaves the editor"); await p.keyboard.press("Escape"); await p.keyboard.press("Tab"); ok(!/lab-type/.test(await here()), "Escape then Tab does not leave the editor"); await p.keyboard.press("Shift+Tab"); ok(/lab-type/.test(await here()), "Shift and Tab does not come back");
  await p.keyboard.press("Control+A"); await p.keyboard.press("Delete"); for (const [i, l] of t.code.split("\n").entries()) { if (i) await p.keyboard.press("Enter"); if (/^else/.test(l)) await p.keyboard.press("Backspace"); await p.keyboard.type(l.trim()); } same(await p.inputValue(".lab-type"), t.code, "typed with the keyboard alone");
  await p.keyboard.press("Control+Enter"); await p.waitForSelector(".lab-ask input"); ok(await p.evaluate(() => document.activeElement.closest(".lab-ask") !== null), "the question does not get the keyboard"); await p.keyboard.type("150"); await p.keyboard.press("Enter"); await finished(p); await tab(/check/); await p.keyboard.press("Enter"); await marked(p); ok(await p.locator(`${T} .lab-won`).isVisible(), "the task cannot be finished with the keyboard"); await done(p);
  // symbols for a phone, whose keyboard hides them
  const m = await visit(PY[0].url, { w: 390, h: 844, touch: true }); await m.locator(".lab-type").tap(); for (const k of ["(", '"', '"', ")"]) await m.locator(`.lab-keys [data-key='${k}']`).tap(); same(await m.inputValue(".lab-type"), '("")', "the symbol keys"); await done(m);
};

parts.links = async () => {
  const p = await visit("/"); same(await p.locator("a.btn[href='/coding-lab/']").count(), 1, "the home page's way in"); same(await p.locator("footer a[href='/coding-lab/']").count(), 1, "the footer's"); ok(await p.locator("img[src*='coding-lab.webp']").evaluate((i) => { i.loading = "eager"; return i.decode().then(() => true); }), "the home page's picture"); ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), "the home page scrolls sideways");
  for (const u of ["/ks3/", "/teachers/"]) { await p.goto(BASE + u); ok(await p.locator("main a[href='/coding-lab/'], .hero a[href='/coding-lab/']").count(), u + " has no way in"); }
  await p.goto(BASE + "/coding-lab/"); same(await p.locator(".lab-card").count(), LABS.length, "labs on the hub");
  await p.evaluate((s) => localStorage.setItem("mskprod:lab", JSON.stringify({ [s[0]]: [1, 0, 1, 0, 0], [s[1]]: [1, 1, 1, 1, 1, 1, 1] })), [LABS[0].slug, LABS[3].slug]); await p.reload(); same(await text(p, `[data-lab="${LABS[0].slug}"] .lab-card-done`), "2 of 7 done", "the hub's count"); same(await text(p, `[data-lab="${LABS[3].slug}"] .lab-card-done`), "All 7 tasks done", "the hub's count");
  // work done when a lab had five tasks still counts, and the lab opens at the first of the new ones
  await p.evaluate((s) => { localStorage.setItem("mskprod:lab", JSON.stringify({ [s]: [1, 1, 1, 1, 1] })); localStorage.setItem("mskprod:lab:" + s, JSON.stringify({ at: 4, code: { 4: "print(5)" }, page: { 4: 2 } })); }, LABS[4].slug); await p.reload(); same(await text(p, `[data-lab="${LABS[4].slug}"] .lab-card-done`), "5 of 7 done", "the hub's count of older work");
  await p.goto(BASE + LABS[4].url); same(await p.locator(".lab-strip .is-done").count(), 5, "older work shown as done"); same(await text(p, `${T} h2`), LABS[4].tasks[5].title, "the task to do after five"); await p.locator(".lab-strip a").nth(4).click(); same(await p.inputValue(".lab-type"), "print(5)", "a program from when there were five tasks"); await p.evaluate(() => localStorage.clear()); await p.goto(BASE + "/coding-lab/");
  for (const lab of LABS) {
    await p.goto(BASE + `/ks3/${lab.topic}/`); const c = p.locator(`.lab-cta[data-lab="${lab.slug}"]`); same(await c.count(), 1, lab.slug + " cards on its lesson");
    const over = await c.evaluate((a) => { let h = a; while (h && !(h.previousElementSibling && h.previousElementSibling.matches("h2"))) h = h.previousElementSibling || h.parentElement; const all = [...document.querySelectorAll("article h2")].filter((x) => x.compareDocumentPosition(a) & 4); return all.length ? all[all.length - 1].textContent.trim() : ""; }); same(over, lab.lesson, lab.slug + " card comes after"); same(await c.getAttribute("href"), lab.url, lab.slug + " card goes to");
    await p.goto(BASE + lab.url); same(await p.locator("#primaryNav a[aria-current=page]").getAttribute("href"), "/ks3/", lab.slug + " in the menu"); const back = await p.locator(".lab-way.is-mid").getAttribute("href"); await p.goto(BASE + back); ok(await p.evaluate(() => !!document.getElementById(decodeURIComponent(location.hash.slice(1)))), `${lab.slug}: ${back} goes nowhere`);
  }
  await axe(p, "a lesson with its card");
  // the privacy page's button leaves nothing behind
  await p.evaluate(() => { for (const k of ["mskprod:lab", "mskprod:lab:python-loops", "mskprod:lab-size", "mskprod:typing", "mskprod:recall", "cc-studio:last"]) localStorage.setItem(k, "1"); localStorage.setItem("another", "1"); });
  await p.goto(BASE + "/privacy/"); p.once("dialog", (d) => d.accept()); await Promise.all([p.waitForNavigation(), p.click("[data-reset-progress]")]);
  same((await p.evaluate(() => Object.keys(localStorage).filter((k) => !/^mskprod:(streak|seen|mascot)$/.test(k)))).join(), "another", "what the clear button leaves"); await done(p);
};

/* ---------------------------------------------------------------------- go */
const list = Object.keys(parts).filter((n) => !ONLY.length || ONLY.some((o) => n.startsWith(o))), t0 = Date.now(), times = {};
await Promise.all([0, 1, 2, 3].map(async () => {
  while (list.length) {
    const n = list.shift(), t = Date.now();
    try { await parts[n](); } catch (e) { bad(`${n}: ${String(e.message).split("\n").slice(0, 3).join(" ").slice(0, 400)}`); }
    times[n] = Math.round((Date.now() - t) / 100) / 10;
  }
}));
await browser.close(); server.close();
if (process.argv.includes("--times")) notes.push(Object.entries(times).map(([k, v]) => `${k} ${v} s`).join(", "));
if (problems.length) { console.error(`${problems.length} problems with the Coding Lab's pages:\n  ` + problems.join("\n  ") + (notes.length ? "\n  " + notes.join("\n  ") : "")); process.exit(1); }
console.log(`Coding Lab pages: ${good} things checked, all correct${AXE ? ", accessibility rules included" : ""}, in ${Math.round((Date.now() - t0) / 1000)} s.` + (notes.length ? "\n  " + notes.join("\n  ") : ""));
