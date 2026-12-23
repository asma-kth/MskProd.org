// The part of check_recall.mjs that marks every question in a bank with the
// browser's own code. It is kept here so that check_recall.mjs can mark several
// banks at the same time, each share of them in its own thread.
import fs from "fs";
import path from "path";
import vm from "vm";
import { isMainThread, parentPort, workerData } from "worker_threads";

export const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const IDK = ["", "I don't know", "I do not know", "not sure", "no idea", "idk", "dunno", "I don't know yet", "?"];

// Recall Lab's own code, without a page.
export function lab() {
  const doc = { addEventListener() {}, querySelectorAll() { return []; }, querySelector() { return null; }, getElementById() { return null; } };
  const ctx = vm.createContext({ console, setTimeout, clearTimeout, Math, JSON, Date, document: doc });
  ctx.window = ctx;
  vm.runInContext(fs.readFileSync(path.join(ROOT, "static/js/quiz.js"), "utf8"), ctx);
  vm.runInContext(fs.readFileSync(path.join(ROOT, "static/js/shortmark.js"), "utf8"), ctx);
  vm.runInContext(fs.readFileSync(path.join(ROOT, "static/js/recall.js"), "utf8"), ctx);
  return ctx.MskRecall;
}

// Marks every question of the banks given, as [topic id, data] pairs. Returns
// the counts, and each bank's problems under its topic id.
export function markBanks(R, banks) {
  let n = 0, auto = 0, self = 0, tests = 0;
  const found = {};
  for (const [tid, data] of banks) {
    const problems = found[tid] = [];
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
  return { n, auto, self, tests, found };
}

if (!isMainThread && workerData && workerData.recallBanks) {
  parentPort.postMessage(markBanks(lab(), workerData.recallBanks));
}
