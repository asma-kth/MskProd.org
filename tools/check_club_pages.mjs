// Tests the Coding Club in the built pages, in Chromium. Code there cannot be
// copied, so a student has two ways to a program: writing it, or downloading
// the finished one at the end of its project.
//
//   pages     every page: each program is as it was written, none of it reaches
//             the clipboard, the one download is exactly the finished program
//             (web pages and games open without a mistake), and nothing is cut
//             off or wider than the screen at three sizes;
//   python    all 14 Python projects typed into Write it here, run, saved and
//             downloaded;
//   studio    all 28 web pages and games typed into the Web Studio from their
//             projects' own links, downloaded, and opened again;
//   editor    what an editor refuses (pasting, dropping, a phone keyboard's
//             clippings) and what it does (a student's own lines, Tab, brackets,
//             Undo, saved work, files, the keyboard alone);
//   trying    what happens when someone tries to take the code with a mouse,
//             a finger, a print or a page without JavaScript.
//
// Needs a build in dist/ (python3 build.py), Playwright with Chromium, and
// PYODIDE_DIR, the unpacked pyodide package from npm, because the tests load
// nothing from the internet. Run from the repository root:
//   PYODIDE_DIR=... node tools/check_club_pages.mjs
// With --axe=path/to/axe.min.js it also runs the axe accessibility rules.
// --only=python,studio runs some parts, and --dist=folder tests another build.
import { execFileSync } from "child_process";
import fs from "fs";
import http from "http";
import os from "os";
import path from "path";
import { createRequire } from "module";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const arg = (n) => (process.argv.find((a) => a.startsWith(`--${n}=`)) || "").slice(n.length + 3);
const DIST = path.resolve(arg("dist") || path.join(ROOT, "dist"));
const AXE = arg("axe"), ONLY = arg("only").split(",").filter(Boolean), PYO = process.env.PYODIDE_DIR;
if (!PYO) { console.error("PYODIDE_DIR is not set: it is the unpacked pyodide package from npm"); process.exit(1); }

// every project: the programs its page shows, in order, and what it gives
const CLUB = JSON.parse(execFileSync("python3", ["-c", `
import json, sys
sys.path.insert(0, ${JSON.stringify(ROOT)})
from content.coding_club import tracks, page, web
page.check_program = web.check = lambda *a, **k: None
out = {"projects": [], "others": [page.BASE, page.STUDIO]}
for t in tracks():
    out["others"].append(page.BASE + t.slug + "/")
    for p in t.projects:
        page.prepare(p)
        shown, kind = [], page.kind_of(p.final_code) if p.final_code else "web" if p.final_files else ""
        name = "main.py" if kind == "microbit" else p.file
        for s in p.steps:
            if s.files is not None:
                shown += [[n, s.files[n], s.number] for n in s.changed]
            elif s.code is not None and not s.same:
                shown.append([name, s.code, s.number])
        for c in p.challenges:
            shown += [[name, c.answer, 0]] if c.answer else [[k, v, 0] for k, v in (c.files or {}).items()]
        end = [[name, p.final_code]] if p.final_code else [[n, p.final_files[n]] for n in web.FILES if p.final_files.get(n)]
        shown += [[n, x, 0] for n, x in end]
        out["projects"].append({"slug": p.slug, "track": t.slug, "kind": kind, "url": page.BASE + t.slug + "/" + p.slug + "/", "file": name,
            "shown": shown, "end": dict(end), "start": dict([s for s in p.steps if s.files][0].files) if kind == "web" else {},
            "inputs": list(p.steps[-1].inputs or []), "whole": (p.final_code or (web.srcdoc(p.final_files) if p.final_files else "")).rstrip("\\n") + "\\n",
            "gives": {"microbit": p.slug, "web": p.slug}.get(kind, (p.file or "")[:-3]) + "-finished" + (".html" if kind == "web" else ".py") if kind else ""})
print(json.dumps(out))`], { encoding: "utf8", maxBuffer: 1e8 }));

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".jpg": "image/jpeg", ".zip": "application/zip", ".py": "text/x-python",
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
const BASE = "http://localhost:" + server.address().port, STUDIO = "/coding-club/web-studio/", HOME = fs.mkdtempSync(path.join(os.tmpdir(), "club-"));

const problems = [], notes = [];
let good = 0;
const bad = (what) => { if (problems.length < 60 && !problems.includes(what)) problems.push(what); };
const ok = (cond, what) => { if (cond) good += 1; else bad(what); return !!cond; };
const short = (x) => { const s = JSON.stringify(x); return s && s.length > 160 ? s.slice(0, 160) + "..." : s; };
const same = (a, b, what) => {
  if (a === b) { good += 1; return true; }
  let i = 0; while (typeof a === "string" && typeof b === "string" && i < a.length && a[i] === b[i]) i++;
  bad(`${what}: ${i > 80 ? `from character ${i}, ${short(a.slice(i - 20))}, not ${short(b.slice(i - 20))}` : `${short(a)}, not ${short(b)}`}`); return false;
};
const tidy = (code) => code.replace(/ +$/gm, "");

/* ------------------------------------------------------------- opening pages */
// a browser for each worker, because the pages of one browser share a clipboard
async function visit(b, url, { w = 1366, h = 768, touch = false, js = true, before } = {}) {
  const c = await b.newContext({ viewport: { width: w, height: h }, hasTouch: touch, isMobile: touch, reducedMotion: "reduce", javaScriptEnabled: js, serviceWorkers: "block", acceptDownloads: true, permissions: ["clipboard-read", "clipboard-write"] });
  await c.route((u) => !u.href.startsWith(BASE) && !/^(data|blob|file):/.test(u.href), (r) => {
    const m = /cdn\.jsdelivr\.net\/(?:pyodide\/v[\d.]+\/full|npm\/pyodide@[\d.]+)\/([\w.-]+)$/.exec(r.request().url()), f = m && path.join(PYO, m[1]);
    return f && fs.existsSync(f) ? r.fulfill({ path: f, contentType: TYPES[path.extname(f)] || "application/octet-stream", headers: { "access-control-allow-origin": "*" } }) : r.abort();
  });
  if (before) await c.addInitScript(before);
  const p = await c.newPage(); watch(p, url);
  c.on("page", (q) => watch(q, url));
  await p.goto(BASE + url);
  return p;
}
function watch(p, url) {
  p.setDefaultTimeout(45000);   // Python is slow to start when other tests share the computer
  // the pictures of web pages and games are sandboxed: the small ones run no scripts, and all of them miss service workers
  const mine = (t) => !/serviceWorker|net::|Failed to load resource|Blocked script execution in 'about:srcdoc'/.test(t);
  p.on("pageerror", (e) => mine(e.message) && bad(`${url}: ${e.message.slice(0, 200)}`));
  p.on("console", (m) => m.type() === "error" && mine(m.text()) && bad(`${url}: ${m.text().slice(0, 200)}`));
}
const done = (p) => p.context().close();
const toast = (p) => p.evaluate(() => { const n = document.querySelector(".cc-toast"); return n && n.classList.contains("is-on") ? n.textContent : ""; });
const hush = (p) => p.evaluate(() => document.querySelector(".cc-toast").classList.remove("is-on"));
const clip = (p, text) => p.evaluate((t) => (t === undefined ? navigator.clipboard.readText() : navigator.clipboard.writeText(t)), text);
async function take(p, button) {   // what a download button gives: its name and its text
  const [d] = await Promise.all([p.waitForEvent("download"), button.click()]), file = path.join(HOME, `${Math.random()}-${d.suggestedFilename()}`);
  await d.saveAs(file);
  return { name: d.suggestedFilename(), file, text: fs.readFileSync(file, "utf8") };
}
async function give(p, button, file) { const [box] = await Promise.all([p.waitForEvent("filechooser"), button.click()]); await box.setFiles(file); await p.waitForTimeout(150); }
// the pictures and the coloured code are made of the same few parts on every page, so one project of each track has all of its own looked at
async function axe(p, where, all = true) {
  if (!AXE) return;
  if (!(await p.evaluate(() => !!window.axe))) await p.addScriptTag({ path: AXE });
  const found = await p.evaluate((all) => window.axe.run(all ? document : { exclude: [[".cc-pic"], [".cc-code pre"]] }, { resultTypes: ["violations"], iframes: false }).then((r) => r.violations.map((v) => `${v.id}: ${v.nodes.slice(0, 2).map((n) => n.target.join(" ") + " " + (n.any[0] || n.all[0] || n.none[0] || {}).message).join(" | ")}`)), all);
  found.forEach((f) => bad(`${where}: ${f.slice(0, 420)}`));
  if (!found.length) good += 1;
}

/* ------------------------------------------------- typing, as a student does */
// Enter, brackets and the first letters are keys; the rest of a line goes in as quickly as typing can
async function write(p, sel, code, keys = false) {
  const area = p.locator(sel), size = (await area.getAttribute("data-lang")) === "python" ? 4 : 2, lines = code.split("\n");
  const at = () => area.evaluate((a) => { const t = a.value.slice(0, a.selectionStart); return t.length - t.lastIndexOf("\n") - 1; });
  const line = async (have, want) => { for (; have > want; have -= have % size || size) await p.keyboard.press("Backspace"); for (; want - have >= size; have += size) await p.keyboard.press("Tab"); if (want > have) await p.keyboard.type(" ".repeat(want - have)); };
  let moved = 0;
  for (let i = 0; i < lines.length; i++) {
    const want = /^ */.exec(lines[i])[0].length; let words = lines[i].slice(want).trimEnd();
    if (i) await p.keyboard.press("Enter");
    if (!words) continue;
    const shut = (/^(<\/|[})\]])/.exec(words) || [""])[0];   // the editor takes these back by itself
    if (shut) await p.keyboard.type(shut);
    const have = (await at()) - shut.length;
    if (have !== want) { moved += 1; for (const _ of shut) await p.keyboard.press("Backspace"); await line(have, want); await p.keyboard.type(shut); }
    words = words.slice(shut.length);
    if (keys) await p.keyboard.type(words); else for (const part of words.match(/[\s\S]{1,40}/gu) || []) await p.keyboard.insertText(part);
  }
  return moved;
}
const value = async (p, sel) => tidy(await p.inputValue(sel));

/* --------------------------------------------------------------- the parts */
const parts = {};
const MINE = ".cc-mine textarea", CODE = "[data-cs-code]";
const PY = CLUB.projects.filter((x) => x.track === "python"), WEB = CLUB.projects.filter((x) => x.kind === "web");
const share = (list, n) => [...Array(n)].map((_, k) => list.filter((_, i) => i % n === k));

const ALL = [...CLUB.others.map((url) => ({ url, shown: null })), ...CLUB.projects];
share(ALL, 8).forEach((some, k) => {
  parts["pages " + (k + 1)] = async (b) => {
    for (const x of some) {
      const p = await visit(b, x.url), at = x.url, studio = x.url === STUDIO;
      await p.evaluate(() => { document.querySelectorAll("details").forEach((d) => { d.open = true; }); document.querySelectorAll(".cc-unfold").forEach((n) => n.click()); });
      // nothing on the page copies code, and nothing holds a program that is not on show
      const page = await p.evaluate(() => ({
        blocks: [...document.querySelectorAll(".cc-code")].map((c) => ({ file: c.querySelector(".cc-file").textContent, fresh: c.querySelectorAll(".is-new").length, step: +((c.closest(".cc-step") || {}).id || "").replace(/\D/g, ""),
          text: [...c.querySelectorAll(".cc-l")].map((l) => l.lastElementChild.textContent.replace(/\u00a0/g, " ").trimEnd()).join("\n"), write: c.querySelectorAll(".cc-write").length, studio: [...c.querySelectorAll(".cc-tostudio")].map((a) => a.getAttribute("href") + " " + a.target) })),
        words: [...document.querySelectorAll("main button, main a, .cc-page button, .cc-page a")].map((n) => (n.textContent + " " + (n.getAttribute("aria-label") || "")).trim()).filter((t) => /\bcop(y|ies)\b|\bedit\b|clipboard/i.test(t)),
        hidden: document.querySelectorAll(".cc-page script[type='application/json']:not(#cs-starters), [href*='#load='], [data-cs-share]").length,
        open: [...document.querySelectorAll(".cc-code pre, .th-code, .mb-code, .ws-code, .cc-page code")].filter((n) => getComputedStyle(n).userSelect !== "none").length,
        downloads: document.querySelectorAll(".cc-download").length, title: document.querySelector("h1").textContent.trim() }));
      same(page.words.join(", "), "", at + " buttons that copy or edit"); same(page.hidden, 0, at + " hidden programs"); same(page.open, 0, at + " code that can be selected");
      if (x.shown) {
        same(page.blocks.length, x.shown.length, at + " programs on the page");
        page.blocks.forEach((c, i) => {
          const [file, text, step] = x.shown[i] || []; if (!file) return;
          same(c.file, file, `${at} program ${i + 1}, its name`); same(c.text.trimEnd(), tidy(text).trimEnd(), `${at} program ${i + 1}`);
          if (step) same(c.step, step, `${at} program ${i + 1}, its step`);
          const last = i >= x.shown.length - Object.keys(x.end).length;
          same(c.write, x.track === "python" && !last ? 1 : 0, `${at} program ${i + 1}: Write it here`);
          same(c.studio.join(), x.kind === "web" && !last ? `${STUDIO}#project=${x.slug}&file=${file} webstudio` : "", `${at} program ${i + 1}: Write it in the Web Studio`);
          if (!step && !last) ok(c.fresh > 0, `${at} program ${i + 1}: an answer with none of its new lines marked`);
        });
        same(page.downloads, x.kind ? 1 : 0, at + " downloads");
      }
      // the whole page, then each program, taken with Ctrl and C
      const code = page.blocks.length > 0 || (await p.locator(".th-code, .mb-code, .ws-code").count()) > 0, words = "not from this page";
      await clip(p, words); await p.evaluate(() => { document.activeElement.blur(); getSelection().removeAllRanges(); }); await p.keyboard.press("Control+A"); await p.keyboard.press("Control+C");
      const got = await clip(p);
      if (code) { same(got, words, at + " the whole page, copied"); ok(/^No copying in the Coding Club: type it yourself/.test(await toast(p)) && /download/.test(await toast(p)) === !!x.kind, `${at} copying the page says ${short(await toast(p))}`); }
      else if (!studio) ok(got.includes(page.title), at + " its words cannot be copied");
      const taken = await p.evaluate(async () => {
        const out = [];
        for (const n of document.querySelectorAll(".cc-code pre, .th-code, .mb-code, .ws-code")) {
          const r = document.createRange(), s = getSelection(); r.selectNodeContents(n); s.removeAllRanges(); s.addRange(r);
          document.execCommand("copy"); out.push(s.toString().trim());
        }
        getSelection().removeAllRanges();
        return { shown: out.filter(Boolean).length, clip: await navigator.clipboard.readText() };
      });
      if (code) { same(taken.shown, 0, at + " programs that can be selected"); same(taken.clip, words, at + " a program, copied"); }
      // the finished program
      if (x.kind) {
        const d = await take(p, p.locator(".cc-download"));
        same(d.name, x.gives, at + " the download's name"); same(d.text, x.whole, at + " the download"); same(await toast(p), `${x.gives} is in your downloads.`, at + " after the download");
        if (x.kind === "web") {
          const q = await p.context().newPage(); await q.goto("file://" + d.file); await q.waitForTimeout(250);
          ok(await q.evaluate((game) => document.body.innerText.trim().length > 10 && (!game || [...document.querySelectorAll("canvas")].every((c) => c.getContext("2d").getImageData(0, 0, c.width, c.height).data.some((v) => v))), x.track === "games"), at + " the finished page is empty"); await q.close();
        }
      }
      if (!studio) await axe(p, at, !x.shown || x === CLUB.projects.find((y) => y.track === x.track));
      for (const [w, h] of [[1024, 768], [768, 1024], [390, 844], [360, 740]]) {
        await p.setViewportSize({ width: w, height: h });
        const found = await p.evaluate(() => {
          const out = []; if (document.documentElement.scrollWidth > innerWidth) out.push(`the page scrolls sideways by ${document.documentElement.scrollWidth - innerWidth}`);
          for (const bar of document.querySelectorAll(".cc-code-bar, .cc-get, .cs-bar")) { const r = bar.getBoundingClientRect(); for (const n of bar.querySelectorAll("button, a, select, span")) { const q = n.getBoundingClientRect(); if (!q.width) continue; if (q.right > r.right + 1 || q.left < r.left - 1) out.push(`${n.textContent.trim().slice(0, 40)} sticks out`); if (n.matches("button, a") && q.height < 24) out.push(`${n.textContent.trim()} is only ${Math.round(q.height)} high`); } }
          return [...new Set(out)];
        });
        found.slice(0, 4).forEach((f) => bad(`${at} at ${w}x${h}: ${f}`)); if (!found.length) good += 1;
      }
      if (AXE && x.shown && x.slug === "shape-shifter") await axe(p, at + " on a phone");
      await done(p);
    }
  };
});

const answer = (p, x) => { const says = [...x.inputs]; p.on("dialog", (d) => (d.type() === "prompt" ? d.accept(says.length ? says.shift() : "5") : d.accept())); };
const ran = (p) => p.waitForFunction(() => { const o = document.querySelector(".cc-mine + .cc-out"); return o && !document.querySelector(".cc-mine .cc-run").disabled && (o.querySelector(".tw-win, .tk-win, .cc-out-err") || /could not|did not/.test(o.textContent)); });
share(PY, 7).forEach((some, k) => {
  parts["python " + (k + 1)] = async (b) => {
    for (const x of some) {
      const p = await visit(b, x.url), at = x.slug, steps = p.locator(".cc-step .cc-write"), n = await steps.count(); answer(p, x);
      // start on the first step, move on to the last, and finish the program there
      const lines = x.end[x.file].split("\n"), half = Math.min(12, lines.length - 2);
      await steps.first().click(); ok(await p.evaluate(() => document.activeElement.matches(".cc-mine textarea")), at + ": the editor does not get the keyboard"); same(await steps.first().getAttribute("aria-expanded"), "true", at + " first button");
      await write(p, MINE, lines.slice(0, half).join("\n"), true);
      await steps.nth(n - 1).click(); same(await p.locator(".cc-mine").count(), 1, at + " editors"); same(await steps.first().getAttribute("aria-expanded"), "false", at + " first button after moving on");
      same(await p.evaluate(() => { const s = document.querySelectorAll(".cc-step .cc-write"), c = s[s.length - 1].closest(".cc-code"); return c.nextElementSibling === document.querySelector(".cc-mine"); }), true, at + ": the editor is not under its step");
      same(await value(p, MINE), tidy(lines.slice(0, half).join("\n")), at + " after moving on");
      await p.locator(MINE).evaluate((a) => a.setSelectionRange(a.value.length, a.value.length));
      await p.keyboard.press("Enter"); const have = await p.locator(MINE).evaluate((a) => a.value.length - a.value.lastIndexOf("\n") - 1); for (let i = have; i > 0; i -= 4) await p.keyboard.press("Backspace");
      await write(p, MINE, lines.slice(half).join("\n"), x.slug === "shape-shifter" || x.slug === "quiz-master");
      same(await value(p, MINE), tidy(x.end[x.file]), at + " typed");
      await p.locator(".cc-mine .cc-run").click(); await ran(p);
      same(await p.locator(".cc-mine + .cc-out .cc-out-err").allTextContents().then((t) => t.join(" ")), "", at + " run"); ok(await p.locator(".cc-mine + .cc-out .tw-win, .cc-mine + .cc-out .tk-win").count(), at + ": no window");
      ok(await p.evaluate(() => { const r = document.querySelector(".cc-mine + .cc-out").getBoundingClientRect(); return r.top < innerHeight - 80 && r.bottom > 80; }), at + ": the window is out of sight");
      const d = await take(p, p.locator(".cc-mine").getByRole("button", { name: "Download" })); same(d.name, x.file, at + " my file"); same(tidy(d.text), tidy(x.whole), at + " my program, downloaded");
      if (x.slug === "shape-shifter") { await axe(p, at + " with its editor"); await p.setViewportSize({ width: 360, height: 740 }); ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), at + ": the editor makes the page scroll sideways"); await axe(p, at + " with its editor on a phone"); await p.setViewportSize({ width: 1366, height: 768 }); }
      await p.reload(); await steps.nth(n > 3 ? 3 : 0).click(); same(await value(p, MINE), tidy(x.end[x.file]), at + " after opening the page again");
      await done(p);
    }
  };
});

share(WEB, 7).forEach((some, k) => {
  parts["studio " + (k + 1)] = async (b) => {
    for (const x of some) {
      const p = await visit(b, x.url), at = "the Studio, " + x.slug; p.on("dialog", (d) => d.accept());
      const link = p.locator(".cc-step .cc-tostudio"), first = Object.keys(x.start).find((n) => x.start[n]), f = await take(p, p.locator(".cc-download"));
      const [s] = await Promise.all([p.context().waitForEvent("page"), link.first().click()]); await s.waitForSelector(".cs-panel .cc-nums"); s.on("dialog", (d) => d.accept());
      if (some.indexOf(x)) await p.goto("about:blank");   // its pictures are games, which would keep the computer busy
      same(await s.locator("[data-cs-project]").inputValue(), x.slug, at + " project"); same(await s.locator("[data-cs-tab][aria-selected=true]").textContent(), x.shown[0][0], at + " file"); same(new URL(s.url()).hash, "", at + " address");
      const files = () => s.evaluate((n) => JSON.parse(localStorage.getItem("cc-studio:" + n)), x.slug), view = () => s.evaluate(() => document.querySelector("[data-cs-frame]").srcdoc);
      same(await value(s, CODE), tidy(x.start[x.shown[0][0]] || ""), at + " starts with step 1"); ok(first, at + " has no first file");
      await s.locator("[data-cs-auto]").uncheck();
      for (const n of ["index.html", "style.css", "script.js"]) {
        await s.locator(`[data-cs-tab="${n}"]`).click(); same(await value(s, CODE), tidy(x.start[n] || ""), `${at} ${n} at the start`);
        if (tidy(x.start[n] || "") === tidy(x.end[n] || "")) continue;
        await s.keyboard.press("Control+A"); await s.keyboard.press("Delete"); await write(s, CODE, x.end[n] || "", x.slug === "all-about-me");
        same(await value(s, CODE), tidy(x.end[n] || ""), `${at} ${n} typed`);
      }
      await s.keyboard.press("Control+Enter"); same(tidy(await view()), tidy(x.whole.trimEnd()), at + " preview");
      const d = await take(s, s.locator("[data-cs-download]")); same(d.name, x.slug + ".html", at + " my file"); same(tidy(d.text), tidy(x.whole), at + " my page, downloaded");
      // and back again, as on another computer: the finished download opens too
      await s.locator("[data-cs-reset]").click(); same(tidy(Object.values(await files()).join("\n")), tidy(["index.html", "style.css", "script.js"].map((n) => x.start[n] || "").join("\n")), at + " after Start again");
      const again = path.join(HOME, k + x.slug, f.name); fs.mkdirSync(path.dirname(again)); fs.copyFileSync(f.file, again);
      await s.locator("[data-cs-project]").selectOption("blank"); await give(s, s.locator("[data-cs-open]"), again); same(await s.locator("[data-cs-project]").inputValue(), x.slug, at + " opened as its project");
      const back = await files(); for (const n of ["index.html", "style.css", "script.js"]) same(back[n], (x.end[n] || ""), `${at} ${n} opened again`);
      // the next link uses the same tab
      if (!some.indexOf(x)) { await link.last().click(); await s.waitForTimeout(400); same(p.context().pages().length, 2, at + " tabs"); same(await s.locator("[data-cs-tab][aria-selected=true]").textContent(), (await link.last().getAttribute("href")).split("file=")[1], at + " file of the last link"); }
      await done(p);
    }
  };
});

parts["editor python"] = async (b) => {
  const x = PY[0], p = await visit(b, x.url), area = p.locator(MINE), at = "the editor: "; await p.locator(".cc-write").nth(1).click();
  const clear = async () => { await area.focus(); await p.keyboard.press("Control+A"); await p.keyboard.press("Delete"); await hush(p); };
  // nothing comes in from outside
  await clip(p, "import turtle\nprint('pasted')"); await p.keyboard.press("Control+V"); same(await area.inputValue(), "", at + "after pasting"); ok(/type it yourself/.test(await toast(p)), at + "pasting says nothing"); await hush(p);
  await p.keyboard.press("Control+Shift+V"); same(await area.inputValue(), "", at + "after pasting as plain text");
  ok(await area.evaluate((a) => { const d = new DataTransfer(); d.setData("text/plain", "print(1)"); return ["dragover", "drop"].every((t) => !a.dispatchEvent(new DragEvent(t, { bubbles: true, cancelable: true, dataTransfer: d }))); }), at + "text can be dropped in");
  await hush(p); await p.keyboard.insertText("import turtle\nt = turtle.Turtle()"); same(await area.inputValue(), "", at + "several lines at once"); ok(await toast(p), at + "several lines at once say nothing");
  await p.keyboard.insertText("t = turtle.Turtle(); t.forward(100); t.right(90); t.forward(100)"); same(await area.inputValue(), "", at + "a long line at once");
  // a phone keyboard's clipping, which cannot be stopped, only taken out again
  await p.keyboard.type("x = 1"); const cdp = await p.context().newCDPSession(p), long = "import turtle; t = turtle.Turtle(); t.forward(100); t.right(90)";
  await hush(p); await cdp.send("Input.imeSetComposition", { text: long, selectionStart: long.length, selectionEnd: long.length }); await cdp.send("Input.insertText", { text: "" }); same(await area.inputValue(), "x = 1", at + "after a phone keyboard's clipping"); ok(await toast(p), at + "a clipping says nothing");
  await cdp.send("Input.imeSetComposition", { text: "23", selectionStart: 2, selectionEnd: 2 }); await cdp.send("Input.insertText", { text: "23" }); same(await area.inputValue(), "x = 123", at + "typing on a phone keyboard");
  // a student's own lines can be moved and repeated, and only a note leaves the page
  await clear(); await p.keyboard.type("t.forward(100)"); await p.keyboard.press("Enter"); await p.keyboard.press("Shift+ArrowUp"); await p.keyboard.press("Control+C"); await p.keyboard.press("ArrowDown"); await p.keyboard.press("Control+End"); await p.keyboard.press("Control+V"); await p.keyboard.press("Control+V");
  same(await area.inputValue(), "t.forward(100)\nt.forward(100)\nt.forward(100)\n", at + "its own lines, repeated"); same(await clip(p), "No copying in the Coding Club: type it yourself.", at + "the clipboard after copying");
  await p.keyboard.press("Control+A"); await p.keyboard.press("Control+X"); same(await area.inputValue(), "", at + "after cutting"); same(await clip(p), "No copying in the Coding Club: type it yourself.", at + "the clipboard after cutting"); await p.keyboard.press("Control+V"); same((await area.inputValue()).split("\n").length, 4, at + "after putting it back");
  await clip(p, "print('from somewhere else')"); await p.keyboard.press("Control+V"); same((await area.inputValue()).includes("somewhere"), false, at + "something new pasted after copying");
  // lines that start in the right place
  await clear(); await p.keyboard.type("for i in range(4):"); await p.keyboard.press("Enter"); await p.keyboard.type("if i > 2:  # near the end"); await p.keyboard.press("Enter"); await p.keyboard.type("print(i)"); await p.keyboard.press("Enter"); await p.keyboard.press("Backspace"); await p.keyboard.press("Backspace"); await p.keyboard.type("print('done')");
  const four = "for i in range(4):\n    if i > 2:  # near the end\n        print(i)\nprint('done')"; same(await area.inputValue(), four, at + "lines after a colon");
  await p.keyboard.press("Control+A"); await p.keyboard.press("Tab"); same(await area.inputValue(), four.replace(/^/gm, "    "), at + "Tab on every line"); await p.keyboard.press("Shift+Tab"); same(await area.inputValue(), four, at + "Shift and Tab on every line"); await p.keyboard.press("Control+Z"); same(await area.inputValue(), four.replace(/^/gm, "    "), at + "Undo"); await p.keyboard.press("Control+Y");
  same(await p.locator(".cc-mine .cc-nums").textContent().then((t) => t.trim().split(/\s+/).join()), "1,2,3,4", at + "line numbers");
  await clear(); await p.keyboard.type("colours = ["); await p.keyboard.press("Enter"); await p.keyboard.type('"red"'); await p.keyboard.press("Enter"); await p.keyboard.type("]"); same(await area.inputValue(), 'colours = [\n    "red"\n]', at + "a closing bracket");
  // speech marks and dashes that a phone or a Mac makes curly or long, before the editor sees them and after
  await clear(); await p.keyboard.insertText("print(\u201Chi\u201D)  # 1\u20132"); same(await area.inputValue(), 'print("hi")  # 1-2', at + "curly speech marks"); await p.evaluate(() => { const a = document.querySelector(".cc-mine textarea"); a.setSelectionRange(0, 0); document.execCommand("insertText", false, "x = \u2018a\u2019\u2014"); }); await p.keyboard.type("1 "); same(await area.inputValue(), "x = 'a'--1 print(\"hi\")  # 1-2", at + "curly speech marks put in another way");
  // numbers beside the lines stay beside them
  await clear(); for (let i = 0; i < 40; i++) await p.keyboard.press("Enter"); await p.keyboard.type("last"); await p.waitForTimeout(80); ok(await p.evaluate(() => { const a = document.querySelector(".cc-mine textarea"), n = document.querySelector(".cc-mine .cc-nums > div"); return a.scrollTop > 100 && Math.abs(a.scrollTop - n.scrollTop) < 2; }), at + "the numbers do not scroll with the lines");
  // Ctrl S, an empty program, files that are not programs, and somebody's work never lost
  await p.keyboard.press("Control+S"); same(await toast(p), "Your work saves by itself.", at + "Ctrl and S"); await clear(); await p.locator(".cc-mine .cc-run").click(); same(await toast(p), "Type your program first.", at + "running nothing"); await hush(p);
  await p.locator(".cc-mine").getByRole("button", { name: "Download" }).click(); same(await toast(p), "Type your program first.", at + "downloading nothing");
  const file = path.join(HOME, "mine.py"), other = path.join(HOME, "notes.txt"); fs.writeFileSync(file, "\ufeffimport turtle\r\nt = turtle.Turtle()\r\n"); fs.writeFileSync(other, "notes"); const open = p.locator(".cc-mine").getByRole("button", { name: "Open" });
  await give(p, open, other); same(await toast(p), "Choose a .py file.", at + "a file that is not a program"); await give(p, open, file); same(await area.inputValue(), "import turtle\nt = turtle.Turtle()", at + "a file from another computer");
  await area.focus(); await p.keyboard.press("Control+End"); await p.keyboard.type("  # mine"); p.once("dialog", (d) => d.dismiss()); await give(p, open, file); ok((await area.inputValue()).endsWith("# mine"), at + "Cancel still loses the program"); p.once("dialog", (d) => d.accept()); await give(p, open, file); ok(!(await area.inputValue()).includes("# mine"), at + "OK does not open the file");
  // mistakes, a loop that never ends, and Close
  await clear(); await write(p, MINE, "import turtle\nt = turtle.Turtl()"); await p.keyboard.press("Control+Enter"); await ran(p); ok(/line 2[\s\S]*Turtl/.test(await p.locator(".cc-mine + .cc-out .cc-out-err").textContent()), at + "a mistake: " + (await p.locator(".cc-mine + .cc-out").textContent()));
  await p.locator(".cc-mine").getByRole("button", { name: "Close" }).click(); ok(!(await p.locator(".cc-mine").isVisible()) && !(await p.locator(".cc-mine + .cc-out").count()), at + "Close leaves something"); ok(await p.evaluate(() => document.activeElement.matches(".cc-write") && document.activeElement.getAttribute("aria-expanded") === "false"), at + "Close loses the keyboard's place");
  // the privacy page's button clears it
  await p.goto(BASE + "/privacy/"); ok(await p.evaluate((k) => localStorage.getItem(k), "mskprod:club:" + x.slug), at + "nothing saved"); p.once("dialog", (d) => d.accept()); await Promise.all([p.waitForNavigation(), p.click("[data-reset-progress]")]); same(await p.evaluate((k) => localStorage.getItem(k), "mskprod:club:" + x.slug), null, at + "after clearing everything"); await done(p);
};

parts["editor examples"] = async (b) => {
  // Run it here still shows a step's own program, turtle and tkinter, beside the student's
  for (const x of [PY[0], PY[4]]) {
    const p = await visit(b, x.url), block = p.locator(".cc-step .cc-code:has(.cc-write)").last(); answer(p, x); await block.locator(".cc-run").click(); const out = p.locator(".cc-step .cc-code:has(.cc-write) + .cc-out").last(); await out.locator(".tw-win, .tk-win").first().waitFor();
    same(await out.locator(".cc-out-err").count(), 0, x.slug + ": the example stops"); await block.locator(".cc-write").click(); same(await p.evaluate(() => { const m = document.querySelector(".cc-mine"); return m.previousElementSibling.className; }), "cc-out", x.slug + ": the editor pushes the example's window away"); await done(p);
  }
  const p = await visit(b, PY[0].url); await p.locator(".cc-write").first().click(); await write(p, MINE, "n = 1\nwhile n > 0:\n    n = n + 1"); await p.locator(".cc-mine .cc-run").click(); await ran(p); ok(/loop/.test(await p.locator(".cc-mine + .cc-out").textContent()), "a loop that never ends: " + (await p.locator(".cc-mine + .cc-out").textContent())); await done(p);
};

parts["editor studio"] = async (b) => {
  const p = await visit(b, STUDIO), area = p.locator(CODE), at = "the Studio: "; await p.locator("[data-cs-tab='style.css']").click(); const start = await area.inputValue();
  await clip(p, "h1 { color: red; }"); await p.keyboard.press("Control+V"); same(await area.inputValue(), start, at + "after pasting"); ok(/type it yourself/.test(await toast(p)), at + "pasting says nothing");
  ok(await area.evaluate((a) => { const d = new DataTransfer(); d.setData("text/plain", "h1 {}"); return ["dragover", "drop"].every((t) => !a.dispatchEvent(new DragEvent(t, { bubbles: true, cancelable: true, dataTransfer: d }))); }), at + "text can be dropped in");
  await p.keyboard.press("Control+A"); await p.keyboard.press("Control+C"); same(await clip(p), "No copying in the Coding Club: type it yourself.", at + "the clipboard after copying");
  await p.keyboard.press("Delete"); await p.keyboard.type("h1 {"); await p.keyboard.press("Enter"); await p.keyboard.type("color: red;"); await p.keyboard.press("Enter"); await p.keyboard.type("}"); same(await area.inputValue(), "h1 {\n  color: red;\n}", at + "a block of CSS"); await p.waitForTimeout(700); ok((await p.evaluate(() => document.querySelector("[data-cs-frame]").srcdoc)).includes("color: red;"), at + "Run as I type does nothing");
  await p.locator("[data-cs-tab='index.html']").click(); await p.keyboard.press("Control+A"); await p.keyboard.press("Delete"); for (const t of ["<ul>", "<li>One</li>", "<br>", "</ul>"]) { await p.keyboard.type(t); if (t !== "</ul>") await p.keyboard.press("Enter"); } same(await area.inputValue(), "<ul>\n  <li>One</li>\n  <br>\n</ul>", at + "a list in HTML");
  // with the keyboard alone: the files, out of the editor, and back
  await p.keyboard.press("Tab"); ok(await p.evaluate(() => document.activeElement.matches("[data-cs-code]")), at + "Tab leaves the editor"); await p.keyboard.press("Escape"); await p.keyboard.press("Shift+Tab"); ok(await p.evaluate(() => document.activeElement.getAttribute("role") === "tab"), at + "Escape then Shift and Tab does not go back to the files"); await p.keyboard.press("ArrowRight"); same(await area.inputValue(), "h1 {\n  color: red;\n}", at + "the arrow keys do not change file");
  // another project and back, a file of its own, and a link saved before there was an Open button
  await p.locator("[data-cs-project]").selectOption("tuck-shop"); await p.locator("[data-cs-project]").selectOption("blank"); ok((await area.inputValue()).startsWith("<ul>"), at + "work lost by changing project");
  const mine = path.join(HOME, "holiday.html"); fs.writeFileSync(mine, "<!DOCTYPE html>\n<h1>Rome</h1>\n"); p.once("dialog", (d) => d.dismiss()); await give(p, p.locator("[data-cs-open]"), mine); ok((await area.inputValue()).startsWith("<ul>"), at + "Cancel still loses the page"); p.once("dialog", (d) => d.accept()); await give(p, p.locator("[data-cs-open]"), mine); same(await area.inputValue(), "<!DOCTYPE html>\n<h1>Rome</h1>", at + "a page made somewhere else"); same(await p.locator("[data-cs-status]").textContent(), "Opened holiday.html.", at + "what it says");
  const link = Buffer.from(JSON.stringify({ p: "star-catcher", t: "Star Catcher", f: { "index.html": "<h1>Caf\u00e9 \u2b50</h1>", "style.css": "", "script.js": "let a = 1;" } })).toString("base64url"); await p.goto(BASE + STUDIO + "#load=" + link); await p.waitForTimeout(200); same(await p.locator("[data-cs-project]").inputValue(), "star-catcher", at + "an old link's project"); same(await area.inputValue(), "<h1>Caf\u00e9 \u2b50</h1>", at + "an old link's page");
  await axe(p, "the Studio"); await p.setViewportSize({ width: 390, height: 844 }); await axe(p, "the Studio on a phone"); await done(p);
  // two tabs on the same work: the one behind keeps up
  const q = await visit(b, STUDIO + "#project=balloon-pop&file=script.js"), c = q.context(), r = await c.newPage(); await r.addInitScript(() => Object.defineProperty(document, "hidden", { get: () => true })); await r.goto(BASE + STUDIO + "#project=balloon-pop&file=script.js"); await q.bringToFront(); await q.locator(CODE).focus(); await q.keyboard.press("Control+End"); await q.keyboard.type("// two tabs"); await q.waitForTimeout(700); ok((await r.locator(CODE).inputValue()).endsWith("// two tabs"), "the Studio in a second tab does not keep up"); await done(q);
};

parts["trying it"] = async (b) => {
  const p = await visit(b, PY[0].url), pre = p.locator("#step-3 .cc-code pre").first(), at = "taking the code by "; await pre.scrollIntoViewIfNeeded(); const box = await pre.boundingBox(), sel = () => p.evaluate(() => getSelection().toString().trim());
  await p.mouse.dblclick(box.x + 90, box.y + 30); same(await sel(), "", at + "double clicking"); ok(/^No copying/.test(await toast(p)), at + "double clicking says nothing"); await hush(p);
  await p.mouse.click(box.x + 90, box.y + 30, { clickCount: 3 }); same(await sel(), "", at + "clicking three times"); await hush(p);
  await p.mouse.move(box.x + 60, box.y + 20); await p.mouse.down(); await p.mouse.move(box.x + 260, box.y + 110, { steps: 8 }); same(await toast(p), "No copying in the Coding Club: type it yourself, or download it at the end.", at + "dragging"); await p.mouse.up(); same(await sel(), "", at + "dragging over it"); await hush(p);
  await clip(p, "before"); await p.keyboard.press("Control+C"); same(await clip(p), "before", at + "Ctrl and C"); ok(/^No copying/.test(await toast(p)), at + "Ctrl and C says nothing"); await hush(p);
  await p.mouse.click(box.x + 90, box.y + 30, { button: "right" }); ok(/^No copying/.test(await toast(p)), at + "right clicking says nothing"); await hush(p);
  // from the words above it to the words below it
  await p.evaluate(() => { const s = document.querySelector("#step-3"), r = document.createRange(); r.setStartBefore(s.querySelector(".cc-say")); r.setEndAfter(s.querySelector(".cc-pics, .cc-shot")); getSelection().removeAllRanges(); getSelection().addRange(r); }); await p.keyboard.press("Control+C"); same(await clip(p), "before", at + "selecting round it"); await hush(p);
  // the words of a step are not code, and can be copied
  await p.evaluate(() => { const r = document.createRange(); r.selectNodeContents(document.querySelector(".cc-lead")); getSelection().removeAllRanges(); getSelection().addRange(r); }); await p.keyboard.press("Control+C"); same(await clip(p), await p.locator(".cc-lead").innerText(), "words that are not code"); same(await toast(p), "", "copying words"); await done(p);
  // a finger held on the code, and text large enough that a phone does not zoom in
  const m = await visit(b, PY[0].url, { w: 390, h: 844, touch: true }); await m.locator("#step-2 .cc-write").tap(); ok(await m.locator(MINE).evaluate((a) => parseFloat(getComputedStyle(a).fontSize) >= 16 && getComputedStyle(a).lineHeight === getComputedStyle(document.querySelector(".cc-mine .cc-nums")).lineHeight), "the editor's text on a phone"); await m.locator("#step-2 .cc-code pre").first().dispatchEvent("contextmenu"); ok(/^No copying/.test(await toast(m)), at + "holding a finger on it says nothing"); await done(m);
  // on paper, and in a PDF, the code is there to read and not to copy
  for (const x of [PY[0], CLUB.projects.find((y) => y.kind === "microbit"), WEB[0], WEB[WEB.length - 14]]) {
    const q = await visit(b, x.url); await q.emulateMedia({ media: "print" }); same(await q.locator(".cc-acts:visible, .cc-get:visible, .cc-toast:visible, .cc-print:visible").count(), 0, x.slug + ": buttons on paper"); ok(await q.evaluate(() => [...document.querySelectorAll(".cc-code pre, .th-code, .mb-code, .ws-code")].every((n) => getComputedStyle(n).filter !== "none")), x.slug + ": code in a PDF is text");
    const file = path.join(HOME, x.slug + ".pdf"); await q.pdf({ path: file, printBackground: true }); let text = null; try { text = execFileSync("pdftotext", ["-layout", file, "-"], { encoding: "utf8", maxBuffer: 1e8 }); } catch (e) { if (!notes.length) notes.push("PDFs were not read: that needs pdftotext"); }
    // a line that a step's own sentence gives is there as words
    if (text !== null) { const flat = text.replace(/\s+/g, " "), words = await q.evaluate(() => [...document.querySelectorAll(":not(pre) > code")].map((n) => n.textContent)), lines = [...new Set(x.shown.flatMap((s) => s[1].split("\n")).map((l) => l.trim().replace(/\s+/g, " ")).filter((l) => l.length > 18 && !words.some((t) => t.includes(l))))], held = lines.filter((l) => flat.includes(l)); ok(flat.includes("Step by step") && lines.length > 5, x.slug + ": the PDF has no words"); same(held.length, 0, `${x.slug}: lines of code in its PDF, such as ${short(held[0])}`); }
    await done(q);
  }
  // without JavaScript the programs can be read, and no button is there that does nothing
  for (const x of [PY[0], WEB[0]]) { const n = await visit(b, x.url, { js: false }); ok((await n.locator(".cc-code .cc-l:visible").count()) > 20, x.slug + ": nothing to read without JavaScript"); same(await n.locator(".cc-page button:visible").count(), 0, x.slug + ": buttons that need JavaScript"); await done(n); }
};

parts["with the keyboard"] = async (b) => {
  const p = await visit(b, PY[0].url), here = () => p.evaluate(() => { const a = document.activeElement; return `${a.className} ${a.textContent.trim().slice(0, 40)}`; });
  const tab = async (want, key = "Tab", limit = 90) => { for (let i = 0; i < limit; i++) { await p.keyboard.press(key); if (want.test(await here())) { ok(await p.evaluate(() => getComputedStyle(document.activeElement).outlineStyle !== "none"), `${want}: focus cannot be seen`); return true; } } return ok(false, `Tab never reaches ${want}`); };
  await tab(/cc-write/); await p.keyboard.press("Enter"); ok(/cc-editor/.test(await here()), "Enter on Write it here does not open the editor"); await p.keyboard.type("import turtle"); await p.keyboard.press("Enter"); await p.keyboard.press("Tab"); ok(/cc-editor/.test(await here()), "Tab leaves the editor");
  await p.keyboard.press("Escape"); same(await toast(p), "Press Tab to leave the editor.", "Escape in the editor"); await p.keyboard.press("Tab"); ok(!/cc-editor/.test(await here()), "Escape then Tab does not leave the editor"); await tab(/cc-editor/, "Shift+Tab", 3); await p.keyboard.press("Escape"); await tab(/Close/, "Shift+Tab", 2); await p.keyboard.press("Enter"); ok(/cc-write/.test(await here()), "Close loses the keyboard's place");
  await tab(/cc-download/, "Tab", 400); const [d] = await Promise.all([p.waitForEvent("download"), p.keyboard.press("Enter")]); same(d.suggestedFilename(), PY[0].gives, "a download with the keyboard"); await done(p);
};

/* ---------------------------------------------------------------------- go */
const list = Object.keys(parts).filter((n) => !ONLY.length || ONLY.some((o) => n.startsWith(o))), t0 = Date.now(), times = {};
await Promise.all([0, 1, 2, 3].map(async () => {
  const b = await chromium.launch();
  while (list.length) {
    const n = list.shift(), t = Date.now();
    try { await parts[n](b); } catch (e) { bad(`${n}: ${String(e.message).split("\n").slice(0, 3).join(" ").slice(0, 400)}`); }
    for (const c of b.contexts()) await c.close();
    times[n] = Math.round((Date.now() - t) / 100) / 10;
  }
  await b.close();
}));
server.close(); fs.rmSync(HOME, { recursive: true, force: true });
if (process.argv.includes("--times")) notes.push(Object.entries(times).map(([k, v]) => `${k} ${v} s`).join(", "));
if (problems.length) { console.error(`${problems.length} problems with the Coding Club's pages:\n  ` + problems.join("\n  ") + (notes.length ? "\n  " + notes.join("\n  ") : "")); process.exit(1); }
console.log(`Coding Club pages: ${good} things checked, all correct${AXE ? ", accessibility rules included" : ""}, in ${Math.round((Date.now() - t0) / 1000)} s.` + (notes.length ? "\n  " + notes.join("\n  ") : ""));
