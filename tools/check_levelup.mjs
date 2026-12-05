// Checks every Level Up Your Answer challenge without a browser.
//
// The feedback a student gets comes from static/js/levelup.js, run here over
// each challenge in content/level_up/. For every challenge, and every boss
// challenge, this proves:
//   1. the model answer shows all three criteria, and no misconception;
//   2. the typical first attempt does not show all three, and gets a target;
//   3. every misconception's example is caught, and becomes the first target;
//   4. key words alone do not pass: a list of every phrase Pixel looks for,
//      and one crammed sentence of them, are caught as a list;
//   5. copying the question and the scenario does not pass;
//   6. a revision that adds the model's sentence for the target counts as an
//      improvement, and one that adds an unrelated sentence does not;
//   7. a revision that corrects a misconception counts, one that leaves it does not.
// Run from the repository root: node tools/check_levelup.mjs
import fs from "fs";
import path from "path";
import vm from "vm";
import { spawnSync } from "child_process";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");

const ctx = vm.createContext({ console, Math, JSON, Date });
ctx.window = ctx;
vm.runInContext(fs.readFileSync(path.join(ROOT, "static/js/levelup.js"), "utf8"), ctx, { filename: "levelup.js" });
const L = ctx.MskLevelUp;
if (!L || !L.feedback) { console.error("levelup.js did not expose its engine"); process.exit(1); }

const py = spawnSync("python3", ["-c", `
import json, sys
sys.path.insert(0, ".")
from content import level_up
out = []
for key, ch in level_up.challenges().items():
    out.append({"ch": level_up.payload(ch, {}), "t": level_up.tests(ch)})
print(json.dumps(out))
`], { cwd: ROOT, encoding: "utf8", maxBuffer: 1 << 28 });
if (py.status !== 0) { console.error(py.stderr); process.exit(1); }
const ALL = JSON.parse(py.stdout);
const only = process.argv.slice(2);

let problems = 0, checked = 0;
function fail(key, msg) { problems++; console.log("FAIL " + key + ": " + msg); }
const NAMES = { D: "Demonstrated", Dev: "Developing", N: "Next step" };
function statuses(r) { return r.crit.map(s => NAMES[s.status]).join(", "); }

function checkOne(ch, t, key) {
  checked++;
  // a scene word hiding inside a phrase Pixel looks for would make the idea
  // itself count as using the scenario
  ch.c.filter(c => c.kind === "apply").forEach(c => (c.look || []).forEach(p => {
    ch.scene.forEach(w => {
      const st = L.stems(p);
      if (L.at(st, w, 0) >= 0) fail(key, "the scene word " + JSON.stringify(w) + " is inside the phrase " + JSON.stringify(p));
    });
  }));
  // 1. the model answer
  const m = L.feedback(ch, t.model);
  if (!m.complete) fail(key, "the model answer is not complete: " + statuses(m) + (m.mis.length ? "; misconception " + ch.mis[m.mis[0].m].t : "") + (m.stuffed ? "; read as a list" : "") + (m.copied ? "; read as copied" : ""));
  // 2. the typical first attempt
  const w = L.feedback(ch, t.weak);
  if (w.complete) fail(key, "the weak answer meets all three criteria: " + t.weak);
  if (!w.target || w.target.type === "none") fail(key, "the weak answer gets no target");
  // 3. misconceptions
  t.mis.forEach((ex, i) => {
    const r = L.feedback(ch, ex);
    if (!r.mis.some(x => x.m === i)) fail(key, "misconception " + (i + 1) + " is not caught in its example: " + ex);
    else if (r.target.type !== "mis") fail(key, "misconception " + (i + 1) + " is caught but is not the target");
    const r2 = L.feedback(ch, t.model + " " + ex);
    if (r2.complete) fail(key, "the model answer plus misconception " + (i + 1) + " still counts as complete");
  });
  // 4. key words alone
  const looks = [];
  ch.c.forEach(c => (c.look || []).concat(c.look2 || []).forEach(p => { if (looks.indexOf(p) < 0) looks.push(p); }));
  const list = looks.concat(ch.scene.slice(0, 4)).join(", ");
  const rl = L.feedback(ch, list);
  if (rl.complete || !rl.stuffed) fail(key, "a list of key words is not caught as a list");
  const crammed = "It is " + looks.slice(0, 8).join(" ") + " because " + ch.scene.slice(0, 3).join(" ") + " " + looks.slice(8, 12).join(" ") + ".";
  const rc = L.feedback(ch, crammed);
  if (rc.complete) fail(key, "one crammed sentence of key words passes: " + crammed);
  // 5. copying the question
  const rq = L.feedback(ch, ch.s + " " + ch.q);
  if (rq.complete) fail(key, "copying the scenario and the question passes");
  // 6. revisions against the weak answer's target
  if (w.target && w.target.type === "crit") {
    const k = w.target.c;
    const ms = L.split(t.model);
    const mi = m.crit[k].i;
    const add = mi >= 0 ? ms[mi] + (ms[mi + 1] ? " " + ms[mi + 1] : "") : "";
    const good = L.improvement(ch, t.weak, w, t.weak + " " + add, []);
    if (!good.improved) fail(key, "adding the model's sentence for criterion " + (k + 1) + " does not count as an improvement: " + good.why);
    const junk = L.improvement(ch, t.weak, w, t.weak + " My favourite colour is blue and I had toast for breakfast today.", []);
    if (junk.improved) fail(key, "adding an unrelated sentence counts as an improvement");
    const scene = L.improvement(ch, t.weak, w, t.weak + " I have thought about the " + ch.scene[0] + " in this question.", []);
    if (scene.improved) fail(key, "naming the scenario with no idea counts as an improvement");
    const same = L.improvement(ch, t.weak, w, t.weak, []);
    if (same.improved) fail(key, "an unchanged answer counts as an improvement");
  }
  // 7. correcting a misconception
  t.mis.forEach((ex, i) => {
    const r = L.feedback(ch, ex);
    if (r.target.type !== "mis") return;
    const fixed = L.improvement(ch, ex, r, t.model, []);
    if (!fixed.improved) fail(key, "replacing misconception " + (i + 1) + " with the model answer does not count as fixing it");
    const kept = L.improvement(ch, ex, r, ex + " Also it is good.", []);
    if (kept.improved) fail(key, "keeping misconception " + (i + 1) + " counts as fixing it");
  });
}

for (const { ch, t } of ALL) {
  if (only.length && !only.some(o => ch.k.indexOf(o) >= 0)) continue;
  checkOne(ch, t, ch.k);
  if (ch.boss) checkOne(ch.boss, t.boss, ch.k + " boss");
}
console.log("Level Up: " + checked + " challenges checked, " + problems + " problems.");
process.exit(problems ? 1 : 0);
