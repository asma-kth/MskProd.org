// Checks the marking of every written question in the built pages themselves.
//
// tools/check_marking.mjs proves the browser marker and its Python twin agree
// on the same inputs. This proves the page feeds the marker those inputs: it
// opens every topic page and practice paper in dist/ in Chromium, types into
// each written question and presses Mark my answer, and checks that:
//   1. the model answer, as written in the source and as the page shows it,
//      earns full marks;
//   2. copying the question as the page shows it, with or without the context
//      printed above it, earns nothing;
//   3. a blank answer and "I don't know" answers earn nothing;
//   4. the saved progress record uses the question's data-exam-id;
//   5. on a phone, code in a model answer that scrolls sideways can be
//      reached by keyboard once the answer is open.
// Three windows share the pages, each with its own storage.
// Needs a build in dist/ (python3 build.py) and Playwright with Chromium.
// Run from the repository root: node tools/check_pages.mjs
import fs from "fs";
import http from "http";
import path from "path";
import { createRequire } from "module";
import { spawnSync } from "child_process";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const DIST = path.join(ROOT, "dist");
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");

const py = spawnSync("python3", ["-c", `
import json, sys
sys.path.insert(0, ".")
from mskbuild.markcheck import typed, page_leads, page_stem, page_lead
from content import papers
out = []
for name in ("ks4_cs", "aqa_gcse", "edexcel_gcse", "ks3", "ks4_imedia", "ks5", "data_analytics", "python_course", "ai_course"):
    c = __import__("content." + name, fromlist=["COURSE"]).COURSE
    for u in c.units:
        for t in u.topics:
            for i, (q, lead) in enumerate(zip(t.exam, page_leads(t.exam))):
                if (q.kind or "text") == "text":
                    out.append({"page": "%s/%s/" % (c.slug, t.slug), "i": i, "model": typed(q.model), "marks": q.marks,
                                "stem": page_stem(q.stem), "prompt": (page_lead(lead) + " " + page_stem(q.stem)).strip()})
for p in papers.ALL_PAPERS:
    for i, (q, lead) in enumerate(zip(p.questions, page_leads(p.questions))):
        if (q.kind or "text") == "text":
            out.append({"page": "exam-papers/%s/" % p.slug, "i": i, "model": typed(q.model), "marks": q.marks,
                        "stem": page_stem(q.stem), "prompt": (page_lead(lead) + " " + page_stem(q.stem)).strip()})
print(json.dumps(out))
`], { cwd: ROOT, encoding: "utf8", maxBuffer: 1 << 29 });
if (py.status !== 0) { console.error(py.stderr); process.exit(1); }
const ITEMS = JSON.parse(py.stdout);
const byPage = new Map();
for (const it of ITEMS) {
  if (!byPage.has(it.page)) byPage.set(it.page, []);
  byPage.get(it.page).push(it);
}

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml",
                ".json": "application/json", ".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2" };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p.endsWith("/")) p += "index.html";
  const file = path.join(DIST, p);
  if (!file.startsWith(DIST) || !fs.existsSync(file)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
  fs.createReadStream(file).pipe(res);
});
await new Promise(r => server.listen(0, "127.0.0.1", r));
const BASE = "http://127.0.0.1:" + server.address().port + "/";

const IDKS = ["I don't know", "I do not know", "not sure", "no idea", "idk"];
const browser = await chromium.launch();
const errors = [], problems = [];
async function open(viewport) {
  const page = await (await browser.newContext({ viewport })).newPage();
  // The pages load nothing from elsewhere that the marking needs.
  await page.route(url => !url.href.startsWith(BASE), route => route.abort());
  page.on("pageerror", e => errors.push(String(e)));
  return page;
}

let checked = 0, answers = 0, wide = 0;
const queue = [...byPage];
const hasCode = p => fs.readFileSync(path.join(DIST, p, "index.html"), "utf8").split('class="model-answer"').slice(1)
  .some(x => x.split("</div>\n")[0].includes("code-block"));

async function phone(page, p) {
  await page.goto(BASE + p, { waitUntil: "load" });
  const r = await page.evaluate(async () => {
    document.querySelectorAll(".examq-result").forEach(x => x.classList.add("show"));
    await new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(ok, 0))));
    const boxes = [...document.querySelectorAll(".model-answer pre")].filter(x => x.scrollWidth > x.clientWidth + 1);
    return { boxes: boxes.length, missed: boxes.filter(x => x.getAttribute("tabindex") !== "0").length };
  });
  wide += r.boxes;
  if (r.missed) problems.push(p + ": " + r.missed + " model answer(s) scroll on a phone but cannot be reached by keyboard");
}

async function visit(page, p, items) {
  await page.goto(BASE + p, { waitUntil: "domcontentloaded" });
  const res = await page.evaluate(async ({ items, IDKS }) => {
    const tick = () => new Promise(r => setTimeout(r, 0));
    const out = [];
    for (const it of items) {
      // a question's id ends with its position in its list: <slug>-e<i>
      const found = [...document.querySelectorAll("[data-exam-set] .examq")]
        .filter(el => (el.getAttribute("data-exam-id") || "").endsWith("-e" + it.i));
      const q = found.length === 1 ? found[0] : null;
      if (!q || q.getAttribute("data-kind") !== "text") { out.push({ i: it.i, missing: true }); continue; }
      const ta = q.querySelector(":scope > textarea"), btn = q.querySelector("[data-mark]");
      const max = parseInt(q.getAttribute("data-marks"), 10);
      const mark = async text => { ta.value = text; btn.click(); await tick(); return parseInt(q.getAttribute("data-awarded"), 10); };
      const r = { i: it.i, id: q.getAttribute("data-exam-id"), max, marks: it.marks, got: {} };
      r.got.model = await mark(it.model);
      let saved = null;
      try { saved = (JSON.parse(localStorage.getItem("mskprod:exam")) || {})[r.id] || null; } catch (e) { /* no storage */ }
      r.saved = saved ? saved.s : null;
      // the model as a student would type what the page shows: a power as
      // 10^16 and a subscript after a space, as typed() in markcheck.py does
      const shown = q.querySelector(".model-answer");
      if (shown) {
        shown.querySelectorAll("sup").forEach(s => { s.textContent = "^" + s.textContent; });
        shown.querySelectorAll("sub").forEach(s => { s.textContent = " " + s.textContent; });
      }
      r.got.pageModel = shown ? await mark(shown.innerText.replace(/^\s*Model answer\s*/, "")) : max;
      const stem = q.querySelector(".examq-head .stem").innerText;
      let lead = "";
      for (let el = q.previousElementSibling; el; el = el.previousElementSibling) {
        if (el.classList.contains("xq-lead")) { lead = el.innerText; break; }
        if (el.classList.contains("xq-section")) break;
      }
      const zero = { stem, leadStem: (lead + "\n" + stem).trim(), srcStem: it.stem, srcPrompt: it.prompt, blank: "" };
      IDKS.forEach((t, k) => { zero["idk" + k] = t; });
      for (const [k, t] of Object.entries(zero)) r.got[k] = await mark(t);
      ta.value = "";
      out.push(r);
    }
    return out;
  }, { items, IDKS });
  for (const r of res) {
    if (r.missing) { problems.push(p + " question " + (r.i + 1) + ": not found as a written question on the page"); continue; }
    checked++;
    answers += Object.keys(r.got).length;
    const bad = [];
    if (r.max !== r.marks) bad.push("the page gives " + r.max + " marks, the source " + r.marks);
    if (r.got.model !== r.max) bad.push("the model answer earns " + r.got.model + " of " + r.max);
    if (r.got.pageModel !== r.max) bad.push("the model answer as the page shows it earns " + r.got.pageModel + " of " + r.max);
    if (r.saved !== r.got.model) bad.push("the saved record under " + r.id + " is " + r.saved);
    for (const [k, v] of Object.entries(r.got)) if (k !== "model" && k !== "pageModel" && v !== 0) bad.push(k + " earns " + v);
    if (bad.length) problems.push(r.id + ": " + bad.join("; "));
  }
}

await Promise.all([0, 1, 2].map(async () => {
  const desk = await open({ width: 1280, height: 720 }), small = await open({ width: 375, height: 740 });
  while (queue.length) {
    const [p, items] = queue.shift();
    await visit(desk, p, items);
    if (hasCode(p)) await phone(small, p);
  }
}));
if (!wide) problems.push("no model answer scrolls on a phone, so the keyboard check has nothing to test");
await browser.close();
server.close();

if (errors.length) problems.push("script errors: " + [...new Set(errors)].join(" | "));
if (problems.length) {
  console.log("Written questions in the pages: " + problems.length + " problem(s)");
  for (const p of problems) console.log("  " + p);
  process.exit(1);
}
console.log("Written questions in the pages: " + checked + " questions on " + byPage.size + " pages, " + answers +
            " answers marked. Every model answer, as written and as shown, earns full marks; copying the question, " +
            "a blank answer and \"I don't know\" earn nothing; every mark is saved under the question's own id. " +
            wide + " model answers scroll on a phone, and the keyboard reaches each one.");
