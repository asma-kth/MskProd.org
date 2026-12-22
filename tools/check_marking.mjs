// Checks the marking of every written answer on the site, without a browser.
//
// Written answers, in topic exam questions, practice papers and stretch
// tasks, are marked in the browser by the marker in static/js/quiz.js, and
// their mark schemes are proved at build time by its Python twin,
// mskbuild/marker.py (see mskbuild/markcheck.py). This proves:
//   1. both markers give the same mark points for every one of many answers to
//      every question: the model answer, the question copied back, blank and
//      "I don't know" answers, every accepted phrasing denied, or in
//      capitals with numbers beside it, the model with its sentences
//      reversed or its verbs negated, and mixtures of phrasings from other
//      questions;
//   2. in the browser every model answer earns full marks, and copying the
//      question, a blank answer or "I don't know" earns nothing;
//   3. the answers in the cases below earn exactly the marks given: wrong
//      answers, misconceptions, paraphrases and alternative methods.
// Run from the repository root: node tools/check_marking.mjs
// The test answers are shared between threads (tools/marking_marks.mjs) and
// then between Python processes, so that every one is marked but the check
// waits less.
import os from "os";
import { spawn, spawnSync } from "child_process";
import { Worker } from "worker_threads";
import { ROOT, browserMarker } from "./marking_marks.mjs";

function python(code, input) {
  const py = spawnSync("python3", ["-c", code], { cwd: ROOT, encoding: "utf8", input: input || "", maxBuffer: 1 << 29 });
  if (py.status !== 0) { console.error(py.stderr); process.exit(1); }
  return JSON.parse(py.stdout);
}

const ITEMS = python(`
import json, sys
sys.path.insert(0, ".")
from mskbuild.markcheck import shown, typed, page_leads, page_stem, page_lead
from content import papers, stretch_page
out = []
def add(id, q, stem, lead, model, marks, points, quote=False):
    out.append({"id": id, "stem": page_stem(stem), "lead": page_lead(lead), "model": typed(model), "marks": marks,
                "points": [p.any for p in points], "texts": [shown(p.text) for p in points], "quote": quote})
for name in ("ks4_cs", "aqa_gcse", "edexcel_gcse", "ks3", "ks4_imedia", "ks5", "data_analytics", "python_course", "ai_course"):
    c = __import__("content." + name, fromlist=["COURSE"]).COURSE
    for u in c.units:
        for t in u.topics:
            for i, (q, lead) in enumerate(zip(t.exam, page_leads(t.exam)), 1):
                if (q.kind or "text") == "text":
                    add("%s/%s/q%d" % (c.slug, t.slug, i), q, q.stem, lead, q.model, q.marks, q.points, q.quote)
for p in papers.ALL_PAPERS:
    for i, (q, lead) in enumerate(zip(p.questions, page_leads(p.questions)), 1):
        if (q.kind or "text") == "text":
            add("paper/%s/%s" % (p.slug, q.label or i), q, q.stem, lead, q.model, q.marks, q.points, q.quote)
for r in stretch_page.records():
    st = r["stretch"]
    for kind, lst in (("short", st.short), ("long", st.long)):
        for i, w in enumerate(lst, 1):
            add("stretch/%s/%s%d" % (r["key"], kind, i), w, w.q, "", w.model, w.marks, w.points)
print(json.dumps(out))
`);

const marker = browserMarker();

const byId = new Map(ITEMS.map((it) => [it.id, it]));
const promptOf = (it) => (it.lead + " " + it.stem).trim();
const opts = (it) => ({ prompt: promptOf(it), texts: it.texts, quote: it.quote });
const score = (it, answer) => Math.min(it.marks, marker.hits(answer, it.points, opts(it)).filter(Boolean).length);
const IDK = ["", "I don't know", "I do not know", "not sure", "no idea", "idk", "yes", "?"];

// Answers that must earn exactly these marks.
const CASES = [
  // A nibble is 4 bits and a byte 8: a swapped pair, or the wrong unit, earns nothing for that thing.
  ["ks4/computer-science/units-of-data/q4", "A nibble has 8 bits and a byte has 4 bits.", 0],
  ["ks4/computer-science/units-of-data/q4", "A nibble is 4 bits and a byte is 8 bits.", 2],
  ["ks4/computer-science/units-of-data/q4", "A byte is 8 bits, a nibble is 4 bits.", 2],
  ["ks4/computer-science/units-of-data/q4", "4 bits make a nibble and 8 bits make a byte", 2],
  ["ks4/computer-science/units-of-data/q4", "nibble: 4, byte: 8", 2],
  ["ks4/computer-science/units-of-data/q4", "a nibble is four bits and a byte is eight", 2],
  ["ks4/computer-science/units-of-data/q4", "A nibble is 4 bytes and a byte is 8 bits", 1],
  ["ks4/computer-science/units-of-data/q4", "A nibble is 8 bits", 0],
  ["ks4/computer-science/units-of-data/q4", "4 and 8", 0],
  ["ks4/computer-science/units-of-data/q4", "4 for a nibble and 8 for a byte", 2],
  ["ks4/computer-science/units-of-data/q4", "8 for a nibble and 4 for a byte", 0],
  ["ks4/computer-science/units-of-data/q4", "4 bytes for a nibble and 8 bits for a byte", 1],
  // A denial earns nothing.
  ["ks4/computer-science/architecture-of-the-cpu/q1", "The ALU never performs arithmetic or logic.", 0],
  ["ks4/computer-science/architecture-of-the-cpu/q1", "It does calculations like addition and compares values", 2],
  ["ks4/computer-science/architecture-of-the-cpu/q1", "The ALU does not do arithmetic, the CU does. The ALU performs logic.", 1],
  // Each pass of a sort is checked on its own, in order.
  ["ks4/computer-science/searching-and-sorting/q2", "[8, 4, 6, 2]", 0],
  ["ks4/computer-science/searching-and-sorting/q2", "8, 4, 6, 2", 0],
  ["ks4/computer-science/searching-and-sorting/q2", "Pass 1: 4, 6, 2, 8. Pass 2: 4, 2, 6, 8. Pass 3: 2, 4, 6, 8. Pass 4: no swaps so it is sorted.", 4],
  ["ks4/computer-science/searching-and-sorting/q2", "4 6 2 8 then 4 2 6 8 then 2 4 6 8", 3],
  ["ks4/computer-science/searching-and-sorting/q2", "Pass 1: 4, 8, 6, 2. Pass 2: 4, 6, 8, 2", 0],
  ["ks4/computer-science/searching-and-sorting/q2", "2, 4, 6, 8", 1],
  // Two examples must be two different examples.
  ["paper/f200-paper-a/2", "I do not know", 0],
  ["paper/f200-paper-a/2", "X-ray images", 1],
  ["paper/f200-paper-a/2", "Emails, emails", 1],
  ["paper/f200-paper-a/2", "Notes and emails", 2],
  ["paper/f200-paper-a/2", "Photographs of pets and voicemails from owners", 2],
  ["paper/f200-paper-a/2", "spreadsheets of appointments", 0],
  // Three sources must be three different sources, each with its characteristic.
  ["paper/f201-paper-b/6", "I do not know", 0],
  ["paper/f201-paper-b/6", "volume, velocity, variety", 0],
  ["paper/f201-paper-b/6", "Medical imaging, medical imaging and medical imaging", 1],
  ["paper/f201-paper-b/6", "Imaging, monitors and notes", 3],
  ["paper/f201-paper-b/6", "Imaging stresses volume. Monitors stress velocity. Notes stress variety.", 6],
  // Paraphrases of a PUE of 1.0.
  ["paper/f201-paper-d/8(c)", "All of the power goes to the IT equipment.", 1],
  ["paper/f201-paper-d/8(c)", "No energy is used for cooling, it all goes to the servers", 1],
  ["paper/f201-paper-d/8(c)", "It means the total facility energy is the same as the IT equipment energy", 1],
  ["paper/f201-paper-d/8(c)", "100% of the electricity powers the computers", 1],
  ["paper/f201-paper-d/8(c)", "It is very bad", 0],
  // A mark point put in the negative is met by a negative answer.
  ["stretch/ks5/ocr/databases/long1", "1NF has no repeating groups.", 1],
  ["stretch/ks4/edexcel/networks-and-network-security/short3", "It cannot stop interception, but the data is useless without the key.", 2],
  // Big O is the same however it is typed, and one class is never taken for another.
  ["ks5/algorithms-and-complexity/q5", "It is O(n).", 1],
  ["ks5/algorithms-and-complexity/q5", "It is O(n\u00b2).", 0],
  ["ks5/algorithms-and-complexity/q5", "It is O(n^2).", 0],
  ["ks5/algorithms-and-complexity/q5", "It is O(n!).", 0],
  ["ks5/algorithms-and-complexity/q5", "Binary search is O(logn).", 1],
  ["ks5/algorithms-and-complexity/q2", "Quicksort can fall to O(n\u00b2).", 1],
  ["ks5/algorithms-and-complexity/q2", "Quicksort can fall to O(n^2).", 1],
  ["ks5/algorithms-and-complexity/q2", "Quicksort can fall to O(n squared).", 1],
  ["ks5/algorithms-and-complexity/q2", "Merge sort is always O(nlogn).", 1],
  // Words from the brief may be quoted when the question asks for them, but pasting the brief earns nothing.
  ["paper/r093-paper-c/11(a)", "Everything must be ready eight weeks before the festival. They must use the navy and gold colours.", 2],
];

const problems = [];
for (const it of ITEMS) {
  const m = score(it, it.model);
  if (m < it.marks) problems.push(`${it.id}: the model answer earns ${m} of ${it.marks}`);
  for (const copied of new Set([it.stem, promptOf(it)])) {
    const e = score(it, copied);
    if (e) problems.push(`${it.id}: copying the question earns ${e}`);
  }
  for (const idk of IDK) if (score(it, idk)) problems.push(`${it.id}: the answer ${JSON.stringify(idk)} earns a mark`);
}
for (const [id, answer, want] of CASES) {
  const it = byId.get(id);
  if (!it) { problems.push(`case for a missing question: ${id}`); continue; }
  const got = score(it, answer);
  if (got !== want) problems.push(`${id}: ${JSON.stringify(answer)} earns ${got}, not ${want}`);
}
const brief = byId.get("paper/r093-paper-c/11(a)");
if (brief && score(brief, promptOf(brief))) problems.push("paper/r093-paper-c/11(a): pasting the brief earns marks");

// Both markers, on many answers to every question.
let seed = 11;
const rand = (n) => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed % n; };
const allPhrases = ITEMS.flatMap((it) => it.points.flat());
const cases = [];
for (const it of ITEMS) {
  const texts = [it.model, it.stem, promptOf(it), ...IDK, it.model.split(/(?<=\.)\s/).reverse().join(" "),
    "It is not " + it.model, it.model.replace(/\b(is|are|does|can)\b/g, "$1 not")];
  for (const p of it.points) {
    p.forEach((ph, k) => texts.push(k % 2 ? "never " + ph + "." : "It has 4,000 " + ph.toUpperCase() + ": 1.50 more"));
  }
  for (let k = 0; k < 3; k++) texts.push([0, 1, 2].map(() => allPhrases[rand(allPhrases.length)]).join(rand(2) ? ", and " : " not "));
  for (const t of texts) cases.push({ id: it.id, text: t, points: it.points, prompt: promptOf(it), texts: it.texts, quote: it.quote });
}
// Every answer to a question goes to the same share.
const threads = Math.max(1, Math.min(4, os.availableParallelism()));
const itemNo = new Map(ITEMS.map((it, i) => [it.id, i]));
const shares = Array.from({ length: threads }, () => ({ items: [], answers: [], where: [] }));
ITEMS.forEach((it, i) => shares[i % threads].items.push({ points: it.points, prompt: promptOf(it), texts: it.texts, quote: it.quote }));
cases.forEach((c, k) => {
  const i = itemNo.get(c.id), share = shares[i % threads];
  share.answers.push([Math.floor(i / threads), c.text]);
  share.where.push(k);
});
function inThread({ items, answers }) {
  return new Promise((resolve, reject) => {
    const w = new Worker(new URL("./marking_marks.mjs", import.meta.url), { workerData: { markingShare: { items, answers } } });
    w.on("message", resolve);
    w.on("error", reject);
    w.on("exit", (code) => { if (code) reject(new Error("a marking thread stopped with code " + code)); });
  });
}
const PY_MARKS = `
import json, sys
sys.path.insert(0, ".")
from mskbuild.marker import hits
share = json.load(sys.stdin)
items = share["items"]
out = []
for i, text in share["answers"]:
    it = items[i]
    out.append(json.dumps(hits(text, it["points"], it["prompt"], it["texts"], it["quote"]), separators=(",", ":")))
print(json.dumps(out))
`;
function inPython({ items, answers }) {
  return new Promise((resolve, reject) => {
    const p = spawn("python3", ["-c", PY_MARKS], { cwd: ROOT, stdio: ["pipe", "pipe", "inherit"] });
    let out = "";
    p.stdout.setEncoding("utf8").on("data", (x) => { out += x; });
    p.on("error", reject);
    p.on("close", (code) => { if (code === 0) resolve(JSON.parse(out)); else reject(new Error("the Python marker stopped with code " + code)); });
    p.stdin.end(JSON.stringify({ items, answers }));
  });
}
function together(results) {
  const all = new Array(cases.length);
  results.forEach((r, s) => r.forEach((marks, k) => { all[shares[s].where[k]] = marks; }));
  return all;
}
const js = together(await Promise.all(shares.map(inThread)));
const py = together(await Promise.all(shares.map(inPython)));
let disagree = 0;
cases.forEach((c, i) => {
  if (js[i] === undefined || js[i] !== py[i]) {
    disagree += 1;
    if (disagree <= 20) problems.push(`${c.id}: markers disagree on ${JSON.stringify(c.text).slice(0, 160)}: browser ${js[i]}, build ${py[i]}`);
  }
});

if (problems.length) {
  console.error("Written answer marking FAILED:\n  " + problems.slice(0, 60).join("\n  ") +
                (problems.length > 60 ? `\n  ...and ${problems.length - 60} more` : "") +
                (disagree > 20 ? `\n  ...${disagree} disagreements in all` : ""));
  process.exit(1);
}
const count = (pre) => ITEMS.filter((it) => it.id.startsWith(pre)).length;
console.log(`Written answers: ${ITEMS.length} questions (${count("paper/")} paper, ${count("stretch/")} stretch, ` +
            `${ITEMS.length - count("paper/") - count("stretch/")} topic). Every model answer earns full marks; copying the ` +
            `question, a blank answer and "I don't know" earn nothing; ${CASES.length} set answers earn their set marks; ` +
            `both markers agree on all ${cases.length} test answers.`);
