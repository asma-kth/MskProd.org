// Checks Recall Lab without a browser: every question in every bank, the
// essential marking cases, spaced repetition, scoring, shuffling and choosing.
//
// The banks (content/recall) are read and proved by the build in Python
// (mskbuild/recall.py). This runs the browser's own code, static/js/quiz.js
// (the marker) and static/js/recall.js (Recall Lab), on every question:
//   1. the model answer is marked correct;
//   2. a blank answer, "I don't know" and the question copied back are not;
//   3. the model answer with a wrong statement added (each W line) is not;
//   4. a numeric answer that offers two values is not;
//   5. each test answer in a bank (a T line) earns the verdict it gives;
//   6. the essential cases below earn exactly the verdicts given;
//   7. every topic has a bank with at least its course's minimum.
// Run from the repository root: node tools/check_recall.mjs
// Add --partial to report missing banks without failing (while banks are
// still being written).
import fs from "fs";
import path from "path";
import vm from "vm";
import { spawnSync } from "child_process";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const partial = process.argv.includes("--partial");

const py = spawnSync("python3", ["-c", `
import json, sys
sys.path.insert(0, ".")
from mskbuild import recall
from mskbuild.markcheck import typed
names = ("ks4_cs", "aqa_gcse", "edexcel_gcse", "ks3", "ks4_imedia", "ks5", "data_analytics", "python_course", "ai_course")
courses = [__import__("content." + n, fromlist=["COURSE"]).COURSE for n in names]
banks, problems, coverage = recall.check(courses)
out = {"problems": problems, "coverage": coverage, "topics": {}}
for c in courses:
    for u in c.units:
        for t in u.topics:
            tid = "%s/%s" % (c.slug, t.slug)
            if tid not in banks:
                continue
            data = recall.topic_data(banks[tid], c, t)
            for q, it in zip(data["qs"], banks[tid].items):
                q["model"] = typed(it.a)
                q["tests"] = it.tests
            out["topics"][tid] = data
print(json.dumps(out))
`], { cwd: ROOT, encoding: "utf8", maxBuffer: 1 << 30 });
if (py.status !== 0) { console.error(py.stderr); process.exit(1); }
const DATA = JSON.parse(py.stdout);

const doc = { addEventListener() {}, querySelectorAll() { return []; }, querySelector() { return null; }, getElementById() { return null; } };
const ctx = vm.createContext({ console, setTimeout, clearTimeout, Math, JSON, Date, document: doc });
ctx.window = ctx;
vm.runInContext(fs.readFileSync(path.join(ROOT, "static/js/quiz.js"), "utf8"), ctx);
vm.runInContext(fs.readFileSync(path.join(ROOT, "static/js/recall.js"), "utf8"), ctx);
const R = ctx.MskRecall;

const problems = DATA.problems.slice();
const IDK = ["", "I don't know", "I do not know", "not sure", "no idea", "idk", "dunno", "I don't know yet", "?"];

// ------------------------------------------------------------- every question
let n = 0, auto = 0, self = 0, tests = 0;
for (const [tid, data] of Object.entries(DATA.topics)) {
  for (const q of data.qs) {
    n++;
    const where = tid + " q" + q.n;
    if (q.self) { self++; continue; }
    auto++;
    const v = (text) => R.mark(q, text, data.terms).v;
    for (const [want, answer] of q.tests || []) {
      tests++;
      const got = v(answer);
      if (got !== want) problems.push(where + ": the test answer " + JSON.stringify(answer) + " is marked " + got + ", not " + want);
    }
    const model = v(q.model);
    if (model !== "c") problems.push(where + ": the model answer is marked " + model);
    for (const a of IDK) if (v(a) !== "i") problems.push(where + ": the answer " + JSON.stringify(a) + " is not marked wrong");
    if (v(q.qt) !== "i") problems.push(where + ": copying the question is marked " + v(q.qt));
    for (const w of q.w || []) {
      let bad = w;
      const m = /^pair:(.*?)~(.*)$/.exec(w);
      if (m) bad = "The " + m[1].split(" / ")[0].trim() + " is " + m[2].split(" / ")[0].trim() + ".";
      else if (/^(all|seq):/.test(w)) bad = w.slice(w.indexOf(":") + 1).split(" & ").map((x) => x.split(" / ")[0].trim()).join(" ") + ".";
      const got = v(q.model + " " + bad);
      if (got !== "i") problems.push(where + ": the model answer with the wrong answer " + JSON.stringify(bad) + " added is marked " + got);
    }
    const info = R.numericInfo(q);
    if (info) {
      const right = Object.keys(info.acc)[0];
      const other = /^[0-9]+$/.test(right) ? String(Number(right) + 1) : right + "1";
      const got = v(right + " or " + other);
      if (got !== "i") problems.push(where + ": the hedged answer " + JSON.stringify(right + " or " + other) + " is marked " + got);
    }
  }
}

// ------------------------------------------------------------- essential cases
function find(tid, text) {
  const data = DATA.topics[tid];
  if (!data) return null;
  const q = data.qs.find((x) => x.qt.toLowerCase().includes(text.toLowerCase()));
  return q ? { q, terms: data.terms } : null;
}
const CASES = [
  ["ks4/computer-science/units-of-data", "How many bits make one byte", [
    ["I don't know", "i"], ["", "i"], ["A nibble contains 8 bits", "i"], ["A byte contains 8 bits", "c"],
    ["8", "c"], ["eight", "c"], ["8 bits in a byte, and a nibble is 4 bits", "c"], ["8 or 16", "i"],
    ["How many bits make one byte?", "i"]]],
  ["ks4/computer-science/units-of-data", "bits are there in a nibble", [
    ["4", "c"], ["half a byte", "c"], ["A byte is 4 bits", "i"], ["8", "i"]]],
  ["ks4/computer-science/primary-storage", "described as volatile", [
    ["RAM is not volatile", "i"], ["RAM loses its contents when power is switched off", "c"],
    ["It loses all its data when the computer is turned off.", "c"], ["RAM keeps its contents when the power is off", "i"],
    ["I don't know", "i"], ["", "i"]]],
  ["ks4/computer-science/units-of-data", "Convert 6000 bytes into kilobytes", [
    ["6", "c"], ["6 KB", "c"], ["6000 / 1000 = 6", "c"], ["6 or 7", "i"], ["7", "i"], ["6,000,000", "i"]]],
  ["ks4/computer-science/units-of-data", "number of bytes into kilobytes", [
    ["divide by 1000", "c"], ["Divide it by a thousand.", "c"], ["multiply by 1000", "i"],
    ["divide by 1000 or multiply by 1000", "i"]]],
];
let cases = 0, skipped = 0;
for (const [tid, text, list] of CASES) {
  const f = find(tid, text);
  if (!f) { skipped++; if (!partial) problems.push("essential case: no question in " + tid + " containing " + JSON.stringify(text)); continue; }
  for (const [answer, want] of list) {
    cases++;
    const got = R.mark(f.q, answer, f.terms).v;
    if (got !== want) problems.push("essential case " + tid + " q" + f.q.n + ": " + JSON.stringify(answer) + " is marked " + got + ", not " + want);
  }
}

// ------------------------------------------------------------- spaced repetition
function eq(a, b, what) { if (JSON.stringify(a) !== JSON.stringify(b)) problems.push(what + ": got " + JSON.stringify(a) + ", expected " + JSON.stringify(b)); }
const D = 20000;
let rec = R.recallOutcome(undefined, "c", D);
eq(rec, [1, D + 1, D, 0, 0], "first success waits 1 day");
rec = R.recallOutcome(rec, "c", D + 1); eq(rec.slice(0, 2), [2, D + 4], "second, delayed success waits 3 days");
rec = R.recallOutcome(rec, "c", D + 4); eq(rec.slice(0, 2), [3, D + 11], "third waits 7 days");
rec = R.recallOutcome(rec, "c", D + 11); eq(rec.slice(0, 2), [4, D + 25], "fourth waits 14 days");
rec = R.recallOutcome(rec, "c", D + 25); eq(rec.slice(0, 2), [5, D + 55], "fifth waits 30 days");
eq(R.recallOutcome(rec, "c", D + 30).slice(0, 2), [5, D + 55], "a success before it is due changes nothing");
eq(R.recallOutcome([3, D, D - 7, 0, 0], "c", D + 2).slice(0, 2), [4, D + 16], "a late success still moves up one box");
eq(R.recallOutcome([3, D, D - 7, 0, 0], "p", D).slice(0, 2), [2, D + 1], "partially correct comes back tomorrow");
eq(R.recallOutcome([4, D, D - 14, 0, 0], "i", D), [2, D, D - 14, 1, 0], "forgotten: the interval shrinks and it is due now");
eq(R.recallOutcome(undefined, "i", D).slice(0, 2), [0, D], "a new question answered wrongly is due again this session");
eq(R.reviewOutcome([0, D, 0, 1, 0], "c", D).slice(0, 2), [0, D + 1], "right after reading the answer: tomorrow, no box");
eq(R.reviewOutcome([2, D + 3, D, 0, 0], "c", D).slice(0, 2), [2, D + 3], "right again after a first time success: unchanged");
eq(R.reviewOutcome([2, D + 3, D, 0, 0], "i", D).slice(0, 2), [2, D], "wrong after reading the answer: due now");
eq(R.level(undefined).text, "New", "no record is new");
eq(R.level([5, D, D, 0, 0]).text, "Mastered", "box 5 is mastered");

// ------------------------------------------------------------- scoring
const t = R.tally([{ v: "c" }, { v: "c", s: 1 }, { v: "p" }, { v: "i" }]);
eq([t.c, t.p, t.i, t.self, t.n, t.pct], [2, 1, 1, 1, 4, 50], "tally counts verdicts and marks by the student");
let xp = 0;
for (let i = 0; i < 10; i++) xp += R.xpFor(1, i < 4 ? "c" : "i", false);
for (let i = 0; i < 10; i++) xp += R.xpFor(3, i < 9 ? "c" : "i", false);
eq(xp + 20, 150, "Round 1 4 of 10 and Round 3 9 of 10 earn 150 XP with the finishing bonus");
eq(R.xpFor(2, "c", false), 0, "Round 2 earns no XP");
eq(R.xpFor(1, "c", true), 15, "a correct spaced review earns a bonus");

// ------------------------------------------------------------- shuffling and choosing
let seed = 7;
const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const order = [...Array(10).keys()];
for (let k = 0; k < 50; k++) {
  const s = R.shuffle(order, rnd);
  eq(s.slice().sort((a, b) => a - b), order, "a shuffle keeps every question");
  const r3 = R.reshuffle(order, rnd);
  if (r3.filter((x, i) => x === order[i]).length >= order.length / 2) problems.push("Round 3 order repeats Round 1 too closely: " + r3);
}
const qs = [];
for (let i = 1; i <= 30; i++) qs.push({ n: i, d: i <= 10 ? "f" : i <= 20 ? "c" : "s" });
const recs = { 3: [1, D, D - 1, 0, 0], 25: [2, D - 2, D - 5, 0, 0], 5: [5, D + 20, D, 0, 0] };
const picked = R.choose(qs, (q) => recs[q.n], { n: 5, day: D, diff: "a", rnd });
for (const due of [3, 25]) if (!picked.some((q) => q.n === due)) problems.push("choose: a due question (" + due + ") was left out");
const stretch = R.choose(qs, () => undefined, { n: 5, day: D, diff: "s", rnd });
if (!stretch.every((q) => q.d === "s")) problems.push("choose: Stretch chosen but other levels were picked first");
const mastery = R.choose(qs, (q) => recs[q.n], { n: 40, day: D, diff: "a", rnd, notMastered: true });
if (mastery.some((q) => q.n === 5) || mastery.length !== 29) problems.push("choose: Mastery mode should leave out mastered questions");

// ------------------------------------------------------------- report
const cov = DATA.coverage;
console.log("Recall Lab: " + n + " questions in " + Object.keys(DATA.topics).length + " banks (" + auto + " marked automatically, " +
  self + " by the student); " + tests + " test answers; " + cases + " essential cases" + (skipped ? " (" + skipped + " waiting for their banks)" : "") +
  "; " + cov.length + " topics below their minimum.");
if (cov.length && !partial) problems.push(...cov.map((c) => "below the minimum: " + c));
if (problems.length) {
  console.log(problems.length + " problems:\n  " + problems.slice(0, 80).join("\n  "));
  process.exit(1);
}
console.log("No problems.");
