// The browser's marker, loaded without a page, for check_marking.mjs. Run as a
// worker thread it marks one share of the test answers, so that several shares
// can be marked at the same time.
import fs from "fs";
import path from "path";
import vm from "vm";
import { isMainThread, parentPort, workerData } from "worker_threads";

export const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");

export function browserMarker() {
  const doc = { addEventListener() {}, querySelectorAll() { return []; }, querySelector() { return null; }, getElementById() { return null; } };
  const ctx = vm.createContext({ console, setTimeout, clearTimeout, Math, JSON, Date, document: doc });
  ctx.window = ctx;
  vm.runInContext(fs.readFileSync(path.join(ROOT, "static/js/quiz.js"), "utf8"), ctx, { filename: "quiz.js" });
  if (!ctx.MskMarker) throw new Error("quiz.js did not expose its marker");
  return ctx.MskMarker;
}

// share: { items: [{ points, prompt, texts, quote }], answers: [[item number, text]] }
if (!isMainThread && workerData && workerData.markingShare) {
  const marker = browserMarker();
  const { items, answers } = workerData.markingShare;
  parentPort.postMessage(answers.map(([i, text]) => {
    const it = items[i];
    return JSON.stringify(marker.hits(text, it.points, { prompt: it.prompt, texts: it.texts, quote: it.quote }));
  }));
}
