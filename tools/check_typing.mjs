// Checks Typing Expert without a browser.
//
// The lessons, words and texts come from content/touch_typing, and the rules
// from the parts of static/js/typing that touch no page. This checks that:
//   1. the words, sentences, paragraphs and programs keep their own rules;
//   2. each of the three keyboards types what a real one does, every key has
//      the finger that teachers give it, and Shift is held by the other hand;
//   3. every line of every lesson, on every keyboard and with one hand or two,
//      can be typed, uses only keys already taught and spells nothing unkind;
//   4. robots with a known speed and known slips get the numbers they should;
//   5. every lesson can be passed with three stars at every pace, and doing
//      better never earns less;
//   6. the help after a wrong key names the right finger and the right way;
//   7. the coach finds the keys a robot is bad at, and lets go of them again
//      once the robot has improved;
//   8. the comet game is fair to slow and fast typists alike;
//   9. a damaged or old saved record never stops the page.
// Run from the repository root: node tools/check_typing.mjs
import fs from "fs";
import path from "path";
import vm from "vm";
import { execFileSync } from "child_process";
import { fileURLToPath } from "url";

process.env.TZ = "Europe/London";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."), JS = path.join(ROOT, "static/js/typing");
const problems = [], notes = [];
const ok = (yes, text) => { if (!yes && problems.length < 60) problems.push(text); return yes; };

/* ------------------------------------------------------------------ load */
const sent = JSON.parse(execFileSync("python3", ["-c", "import json; from content import touch_typing as t; print(json.dumps({'bad': t.check(), 'data': t.payload()}))"], { cwd: ROOT, maxBuffer: 1 << 26 }).toString());
const saved = {};
const ctx = vm.createContext({ console, Math, Date, JSON, window: { MskStore: { get: (k, d) => (k in saved ? JSON.parse(saved[k]) : d), set: (k, v) => { saved[k] = JSON.stringify(v); return true; } } } });
const NAMES = "layoutOf wayTo canType charName helpFor reachText library stepsOf makeText coachText knownBefore rngOf rude Run needOf starsFor placeFor learn tricky slowPairs byFinger dayOf dayStreak trailAt rankOf nextRank FINGERS PACE Storm tidyMe starsOf allStars keepLesson keepRun bestWpm nowStreak forgetMe copyMe takeMe wpmOf madeOf".split(" ");
vm.runInContext(`(function () { "use strict";\n${["00-core.js", "05-storm.js", "10-store.js"].map((f) => fs.readFileSync(path.join(JS, f), "utf8")).join("\n")}\nglobalThis.T = { ${NAMES.join(", ")}, get ME() { return ME; }, set ME(v) { ME = v; } }; })();`, ctx);
const T = ctx.T, lib = T.library(sent.data);
const lessons = lib.levels.flatMap((lv) => lv.parts.flatMap((p) => p[1]).concat([lv.test]).map((l) => Object.assign({ level: lv.id }, l)));
const ABC = "abcdefghijklmnopqrstuvwxyz", LAYOUTS = ["uk", "mac", "us"], HANDS = ["both", "left", "right"];

/* ------------------------------------------------------------ 1. content */
sent.bad.forEach((b) => ok(false, "content: " + b));

/* ---------------------------------------------------------- 2. keyboards */
const PAIRS = {      // each key's code, then what it types alone and with Shift, copied from real keyboards
  all: "Digit1 1! Digit4 4$ Digit5 5% Digit6 6^ Digit7 7& Digit8 8* Digit9 9( Digit0 0) Minus -_ Equal =+ BracketLeft [{ BracketRight ]} Semicolon ;: Comma ,< Period .> Slash /?",
  uk: "Digit2 2\" Digit3 3\u00a3 Quote '@ Backslash #~ IntlBackslash \\| Backquote `\u00ac",
  mac: "Digit2 2@ Digit3 3\u00a3 Quote '\" Backslash \\| Backquote `~ IntlBackslash \u00a7\u00b1",
  us: "Digit2 2@ Digit3 3# Quote '\" Backslash \\| Backquote `~",
};
const FINGER_OF = { "left little finger": "1qaz", "left ring finger": "2wsx", "left middle finger": "3edc", "left index finger": "45rtfgvb", "right thumb": " ", "right index finger": "67yuhjnm", "right middle finger": "8ik,", "right ring finger": "9ol.", "right little finger": "0p;/-=[]'" };
for (const id of LAYOUTS) {
  const L = T.layoutOf(id, "both"), list = (PAIRS.all + " " + PAIRS[id]).split(" ");
  for (let i = 0; i < list.length; i += 2) {
    const k = L.byCode[list[i]];
    if (ok(k, `${id}: no key ${list[i]}`)) ok(k.base === list[i + 1][0] && k.shift === list[i + 1][1], `${id}: ${list[i]} types ${k.base} and ${k.shift}`);
  }
  for (const c of ABC) ok(L.byCode["Key" + c.toUpperCase()].base === c, `${id}: ${c} is not on its own key`);
  for (let c = 32; c < 127; c++) ok(T.wayTo(L, String.fromCharCode(c)), `${id}: there is no way to type ${String.fromCharCode(c)}`);
  ok(id === "us" || T.wayTo(L, "\u00a3"), `${id}: there is no way to type a pound sign`);
  for (const [name, keys] of Object.entries(FINGER_OF)) for (const c of keys) ok(T.FINGERS[T.wayTo(L, c).finger] === name, `${id}: ${c} is given to the ${T.FINGERS[T.wayTo(L, c).finger]}`);
  for (const k of L.keys) if (k.shift && k.code !== "Space") ok(k.shiftWith === (k.finger < 5 ? "ShiftRight" : "ShiftLeft"), `${id}: ${k.code} is shifted by the same hand`);
  // rows are fifteen keys wide, with no gaps and no overlaps
  for (let r = 0; r < 5; r++) {
    let x = 0; for (const k of L.keys.filter((k) => k.row === r)) { ok(Math.abs(k.x - x) < 1e-6, `${id}: a gap in row ${r}`); x += k.w; }
    ok(x === 15 || (r === 2 || r === 1) && x + 1.5 >= 15, `${id}: row ${r} is ${x} wide`);
  }
  for (const hands of ["left", "right"]) {
    const O = T.layoutOf(id, hands), mine = O.keys.filter((k) => k.base).map((k) => k.finger);
    ok(mine.every((f) => (hands === "left" ? f < 5 : f > 4)), `${id}: ${hands} hand only, but a key belongs to the other hand`);
    ok(new Set(mine).size === 5, `${id}: ${hands} hand only does not use every finger`);
  }
}

/* -------------------------------------------------- 3. every line of text */
let lines = 0, longest = ["", 0];
const met = { i1: "", i4: "", i5: "", i6: "?!'", i7: "\":", i8: "12345", i9: "67890" };
for (const id of LAYOUTS) for (const hands of HANDS) {
  const L = T.layoutOf(id, hands), seeds = id === "uk" && hands === "both" ? 24 : 5;
  let taught = "";      // what the lessons before this one have covered
  for (const l of lessons) {
    const steps = T.stepsOf(lib, l, L), known = T.knownBefore(lib, l.id) + (l["new"] || "");
    if (l["new"]) taught += l["new"]; if (met[l.id]) taught += met[l.id];
    ok(steps.length > 0 && steps.length < 9, `${l.id}: ${steps.length} steps`);
    for (const s of steps) {
      for (const c of s.keys || s.key || "") {
        ok(T.wayTo(L, c) || l.level !== "beginner", `${id}: ${l.id} asks for a key that is not there: ${c}`);
        if (l.level === "beginner" && l.id !== "b1") ok((known + " ").includes(c), `${l.id}: asks for ${c} before it is taught`);
      }
      if (!s.make) continue;
      for (let k = 0; k < seeds; k++) {
        const rnd = T.rngOf(1000 + k * 77 + l.id.length * 13 + l.id.charCodeAt(1) * 7), made = T.makeText(lib, s.make, L, rnd, { seen: [], weak: k % 3 === 2 ? "er" : "" }), t = made.text, at = `${id} ${hands} ${l.id} "${s.t}"`;
        lines++;
        if (!ok(t && t.length > 5, `${at}: nothing to type`)) break;
        ok(T.canType(L, t), `${at}: cannot be typed: ${[...t].filter((c) => !L.byChar[c]).join("")}`);
        ok(made.code || (t === t.trim() && !/ {2}|\n/.test(t)), `${at}: stray spaces`);
        ok(!/[\u2010-\u2015\u2212]/.test(t), `${at}: a dash`);
        if (l.level === "beginner") {
          ok([...t].every((c) => c === " " || known.includes(c) || (l.check && ABC.includes(c) && T.knownBefore(lib, l.id).includes(c))), `${at}: uses a key before it is taught: ${t}`);
          if (!s.time) ok(t.length < 150, `${at}: ${t.length} characters is too long for a beginner`);
        } else if (/^i[1-9]$/.test(l.id)) {
          const may = new Set(ABC + ABC.toUpperCase() + " ,.;/" + taught.replace(/[a-z]/g, "")); if (/^i[1-3]$/.test(l.id)) for (const c of ABC.toUpperCase()) may.delete(c);
          const odd = [...new Set(t)].filter((c) => !may.has(c)); ok(!odd.length, `${at}: uses ${odd.join(" ")} before it is taught`);
        }
        if (s.time) ok(t.length / 5 / (s.time / 60) >= (l.level === "beginner" ? 45 : 130), `${at}: only enough for ${Math.round(t.length / 5 / (s.time / 60))} words a minute`);
        else if (!made.code) ok(t.length < 620, `${at}: ${t.length} characters`);
        if (!s.time && t.length > longest[1]) longest = [l.id, t.length];
        if (["mix", "pair"].includes(s.make.g)) { const w = t.split(" "); for (let i = 1; i < w.length; i++) ok(!T.rude(lib, w[i - 1] + w[i]) && (s.make.g === "pair" || w[i] !== w[i - 1]), `${at}: ${w[i - 1]} ${w[i]}`); }
        if (["words", "newwords", "common", "long"].includes(s.make.g) && k === 0) { const w = t.replace(/[.,;]/g, "").split(" "); ok(w.every((x) => lib.words.includes(x) || x.includes("/")), `${at}: a word that is not in the list`); }
        // the letters a step is about must really be in it
        if (l["new"] && s.make.keys) for (const c of l["new"]) if (s.make.g !== "newwords" || T.canType(L, c)) ok(s.make.g === "newwords" || t.includes(c), `${at}: ${c} never comes up`);
      }
    }
  }
}
notes.push(`${lines.toLocaleString("en-GB")} lines made and read, the longest untimed one ${longest[1]} characters (${longest[0]})`);

/* ------------------------------------------------- 4. marking and timing */
const uk = T.layoutOf("uk", "both"), text = "the quick brown fox jumps over the lazy dog and then sleeps in the sun until the rain starts to fall on the old stone wall";
/* A robot that types at one steady speed. slip(i) says whether it misses character i. */
function robot(t, gap, slip, o) {
  const run = new T.Run(t, Object.assign({ layout: uk }, o)); let ms = 1000, n = 0;
  while (!run.done() && n++ < 9000) { const i = run.i; if (slip && slip(i, n)) { run.press("~", ms); ms += gap; } if (!run.done()) { run.press(run.want(), ms); ms += gap; } }
  return { run, r: run.result(ms), ms };
}
for (const wpm of [5, 12, 30, 60, 100, 150]) {
  const { r } = robot(text, 12000 / wpm);
  ok(r.wpm === wpm && r.raw === wpm && r.acc === 100 && r.even === 100 && r.streak === text.length, `a steady ${wpm} words a minute is marked as ${r.wpm}, ${r.acc}%, steady ${r.even}`);
}
{
  const n = text.length, seen = new Set(), { r, run } = robot(text, 200, (i) => i % 10 === 9 && !seen.has(i) && seen.add(i)), w = Math.floor(n / 10);
  ok(r.wrong === w && r.right === n && r.acc === Math.floor(100 * n / (n + w)), `slips on one key in ten: ${r.wrong} wrong, ${r.acc}%`);
  ok(r.wpm === Math.round((n - 1) / 5 / ((n - 1 + w) * 0.2 / 60)), `a line that waits: ${r.wpm} words a minute`);
  ok(run.cells.filter((c) => c.st === 3).length === w && r.fixed === w && r.left === 0, "slips on a line that waits are not shown as put right");
  const again = new T.Run("cat", { layout: uk }); ["x", "x", "x", "c", "a", "t"].forEach((c, i) => again.press(c, i * 200)); ok(again.result(1200).wrong === 1 && again.result(1200).acc === 75, "three wrong keys on one letter must count once");
}
{
  // with Backspace: a slip left alone, one put right, letters past the end of a word, and a skipped word
  const go = (t, keys) => { const run = new T.Run(t, { layout: uk, fix: true }); let ms = 0; keys.forEach((k) => { if (k === "<") run.back(); else if (k === "<<") run.back(true); else run.press(k, ms); ms += 200; }); return { run, r: run.result(ms) }; };
  let x = go("cat dog", [..."cxt dog"]); ok(x.run.done() && x.r.wrong === 1 && x.r.left === 1 && x.r.chars === 6 && x.r.acc === 85, `a slip left alone: ${JSON.stringify([x.r.left, x.r.chars, x.r.acc])}`);
  x = go("cat dog", ["c", "x", "t", "<", "<", "a", "t", ..." dog"]); ok(x.run.done() && x.r.left === 0 && x.r.fixed === 1 && x.r.chars === 7 && x.r.wrong === 1, `a slip put right: ${JSON.stringify([x.r.left, x.r.fixed, x.r.chars])}`);
  x = go("cat dog", ["c", "a", "t", "s", "s", "<", "<", ..." dog"]); ok(x.run.done() && x.r.wrong === 2 && x.r.left === 0 && x.r.fixed === 1, "letters past the end of a word, taken away again");
  x = go("cat dog", [..."catss dog"]); ok(x.run.done() && x.r.left === 1 && x.r.wrong === 2, "letters past the end of a word, left there");
  x = go("cat dog", [..."c dog"]); ok(x.run.done() && x.r.wrong === 1 && x.run.cells[1].st === 4 && x.run.cells[2].st === 4, "a word given up half way");
  x = go("cat dog", ["c", " ", "<"]); ok(x.run.i === 1 && x.run.cells[1].st === 0, "Backspace goes back into a word given up half way");
  x = go("cat dogs", [..."cat dxx", "<<"]); ok(x.run.i === 4, `Ctrl and Backspace takes one word: now at ${x.run.i}`);
  x = go("cat dog", [..."cat", "<<", "<<", "<<"]); ok(x.run.i === 0, "Ctrl and Backspace stops at the start");
  x = go("cat dog", [..."cat ", " ", ..."dog"]); ok(x.run.done() && x.r.wrong === 0, "a second space does no harm");
  x = go("it's \"on\"", [..."it\u2019s \u201con\u201d"]); ok(x.run.done() && x.r.wrong === 0, "curly quotes count as straight ones");
}
{
  // against the clock: only what was typed inside the time counts, and the whole time is used
  const run = new T.Run(text.repeat(20), { layout: uk, fix: true, time: 30 }); let ms = 5000; while (ms < 5000 + 30000) { run.press(run.want(), ms); ms += 240; } run.stop(5000 + 30000);
  const r = run.result(99999); ok(r.wpm === 50 && r.timed && r.secs === 30 && !run.press("x", 40000).ok, `thirty seconds at 50 words a minute is marked as ${r.wpm}`);
  const half = new T.Run(text.repeat(20), { layout: uk, fix: true, time: 30 }); for (ms = 0; ms < 15000; ms += 240) half.press(half.want(), ms); half.stop(30000); ok(half.result(30000).wpm === 25, `stopping half way must halve the speed: ${half.result(30000).wpm}`);
  // a slow computer may notice late that time is up: the keys in between do not count
  const over = new T.Run(text.repeat(20), { layout: uk, fix: true, time: 15 }); for (ms = 7000; ms < 7000 + 18000; ms += 200) over.press(over.want(), ms); over.stop(7000 + 15000); ok(over.result(26000).wpm === 60 && over.right === 75 && over.late(22000) && !over.late(21999), `keys after time is up are counted: ${over.right} at ${over.result(26000).wpm}`);
  const early = new T.Run("cat dog", { layout: uk, fix: true, time: 30 }); [..."cat dog"].forEach((c, i) => early.press(c, i * 200)); ok(early.result(9000).wpm === 60, `finishing the text early uses the time taken: ${early.result(9000).wpm}`);
  const trail = run.trail(30); ok(trail.length === 40 && trail[39] === run.right && T.trailAt(trail, 0.5) > trail[39] * 0.47 && T.trailAt(trail, 0.5) < trail[39] * 0.53, "the ghost does not follow the run");
  // a pause is taken off the clock
  const p = new T.Run(text, { layout: uk }); ms = 0; [...text].forEach((c, i) => { if (i === 40) { p.rest(60000); ms += 60000; } p.press(c, ms); ms += 200; }); ok(p.result(ms).wpm === 60 && p.result(ms).even === 100, `a minute's pause changes 60 words a minute to ${p.result(ms).wpm}`);
}
{
  // a program: indents are put in by the editor and are not counted
  const code = "for i in range(3):\n    print(i)\nprint(\"done\")", run = new T.Run(code, { layout: uk, fix: true, code: true }), keys = code.replace("\n    ", "\n"); let ms = 0; [...keys].forEach((c) => { run.press(c, ms); ms += 200; });
  const r = run.result(ms); ok(run.done() && r.acc === 100 && r.chars === keys.length && r.wpm === 60, `a program: ${r.chars} characters, ${r.wpm} words a minute, ${r.acc}%`);
  const rnd = T.rngOf(5), beat = robot(text, 60000 / 110, null, { beat: 110 }).r.beat; let loose = 0, even = 0; for (let k = 0; k < 10; k++) { const l = new T.Run(text, { layout: uk, beat: 110 }); ms = 0; [...text].forEach((c) => { l.press(c, ms); ms += 200 + rnd() * 700; }); loose += l.result(ms).beat / 10; even += l.result(ms).even / 10; }
  ok(beat === 100 && loose < 70, `on the beat scores ${beat}, and typing at random ${Math.round(loose)}`);
  const s = robot(text.repeat(3), 200).r.series; ok(s.length > 6 && s.every((x) => Math.abs(x.wpm - 60) < 8), `the graph of a steady 60 is not flat: ${s.map((x) => x.wpm)}`);
  ok(even > 30 && even < 85, `typing at random is called ${Math.round(even)}% steady`);
}

/* ----------------------------------------------------- 5. stars and goals */
const goals = [];
for (const l of lessons) for (const pace of Object.keys(T.PACE)) {
  const steps = T.stepsOf(lib, l, uk), step = steps[steps.length - 1], need = step.last ? T.needOf(step, pace) : { acc: 60, wpm: 0 };
  ok(need.acc <= 96, `${l.id}: asks for ${need.acc}% accuracy`);
  ok(T.starsFor({ acc: need.acc, wpm: need.wpm }, need) >= 1, `${l.id} ${pace}: meeting the goal does not pass`);
  ok(T.starsFor({ acc: need.acc - 1, wpm: 200 }, need) === 0 && (!need.wpm || T.starsFor({ acc: 100, wpm: need.wpm - 1 }, need) === 0), `${l.id} ${pace}: missing the goal passes`);
  ok(T.starsFor({ acc: 98, wpm: Math.ceil(need.wpm * 1.35) }, need) === 3, `${l.id} ${pace}: three stars are out of reach`);
  if (pace === "standard" && l.id.endsWith("test")) goals.push(need.wpm);
}
ok(goals.join() === "12,25,40", `the three tests ask for ${goals}`);
for (const lv of lib.levels) { const last = lv.test.steps[lv.test.steps.length - 1]; ok(last.acc === lv.goal.acc && last.wpm === lv.goal.wpm, `${lv.id}: the test and its goal do not agree`); }
for (let acc = 60; acc <= 100; acc++) for (let wpm = 0; wpm < 90; wpm += 3) for (const need of [{ acc: 88, wpm: 0 }, { acc: 90, wpm: 12 }, { acc: 95, wpm: 40 }]) {
  const s = T.starsFor({ acc, wpm }, need); ok(T.starsFor({ acc: acc + 1, wpm }, need) >= s && T.starsFor({ acc, wpm: wpm + 3 }, need) >= s, `doing better than ${acc}% and ${wpm} earns fewer stars`);
}
ok(T.placeFor({ wpm: 50, acc: 97 }, true) === "beginner" && T.placeFor({ wpm: 8, acc: 97 }, false) === "beginner" && T.placeFor({ wpm: 24, acc: 95 }, false) === "intermediate" && T.placeFor({ wpm: 45, acc: 96 }, false) === "advanced" && T.placeFor({ wpm: 45, acc: 80 }, false) === "beginner", "the one minute check suggests the wrong level");
for (let w = 0, was = ""; w < 130; w++) { const r = T.rankOf(w), n = T.nextRank(w); ok(r && (!n || n[0] > w), `no rank at ${w}`); was = r; }

/* ------------------------------------------------- 6. help after a slip */
const WORDS = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]; let helps = 0;
for (const id of LAYOUTS) for (const hands of HANDS) {
  const L = T.layoutOf(id, hands);
  for (const want of Object.keys(L.byChar)) for (const k of L.keys) {
    const w = T.wayTo(L, want), t = T.helpFor(L, want, k.code), at = `${id} ${hands}: ${JSON.stringify(want)} but ${k.code} was pressed: "${t}"`; helps++;
    if (!ok(t && /^[A-Z].*\.$/.test(t) && !/undefined|null|NaN|  /.test(t), at)) continue;
    ok(!/[\u2010-\u2015\u2212]/.test(t), at);
    if (k.code === w.code) { ok(/^Right key\./.test(t) && (!w.shift || t.includes(w.shift === "ShiftLeft" ? "left Shift" : "right Shift")), at); continue; }
    if (w.code === "Space") { ok(/thumb/.test(t), at); continue; }
    ok(k.finger === w.finger ? /same finger/.test(t) : t.includes(T.FINGERS[w.finger]), at);
    const row = t.match(/(\w+) rows? (up|down)/), col = t.match(/(\w+) keys? (left|right)/), dr = k.row - w.key.row, dx = w.key.cx - k.cx;
    ok(dr ? row && WORDS.indexOf(row[1]) === Math.abs(dr) && row[2] === (dr > 0 ? "up" : "down") : !row, at);
    const far = col ? WORDS.indexOf(col[1]) * (col[2] === "right" ? 1 : -1) : 0; ok(Math.abs(far - dx) <= 0.75 + Math.abs(dr) * 0.36 || Math.abs(far) === 12, at);
    ok(row || col, at);
  }
  for (const c of ABC + ",./;") { const w = T.wayTo(L, c), r = T.reachText(L, w); ok(r && !/undefined/.test(r), `${id} ${hands}: how to reach ${c}: "${r}"`); }
}

/* ------------------------------------------------------------ 7. coach */
{
  const mem = {}, rnd = T.rngOf(9), pick = () => T.makeText(lib, { g: "common", n: 60 }, uk, rnd).text;
  const type = (t, miss, slow) => { const run = new T.Run(t, { layout: uk }); let ms = 0; while (!run.done()) { const c = run.want(); ms += slow.includes(c) ? 700 : 220 + rnd() * 40; if (rnd() < (miss[c] || 0.01)) { run.press(c === "r" ? "t" : "x", ms); ms += 200; } run.press(c, ms); } return run.result(ms); };
  for (let i = 0; i < 12; i++) T.learn(mem, type(pick(), { r: 0.35 }, "p"));
  let hard = T.tricky(mem, 5).map((x) => x.ch); ok(hard[0] === "r" && hard.includes("p"), `a robot that misses R and is slow on P is told ${hard.join(" ")}`);
  ok(Object.entries(mem.m).sort((a, b) => b[1] - a[1])[0][0] === "rt", "the coach does not see that T is pressed for R");
  ok(T.slowPairs(mem, 8).some((x) => x.pair.includes("p")), "the slow letter pairs do not include the slow letter");
  const share = (t, set) => [...t].filter((c) => set.includes(c)).length / t.replace(/ /g, "").length; let more = 0, usual = 0; for (let i = 0; i < 40; i++) { more += share(T.coachText(lib, ["r", "p"], 14, rnd), "rp"); usual += share(T.makeText(lib, { g: "words", known: ABC, n: 14 }, uk, rnd).text, "rp"); }
  ok(more > usual * 2, `practice has only ${(more / usual).toFixed(1)} times the usual share of the hard letters`); notes.push(`the coach gives ${(more / usual).toFixed(1)} times the usual share of a student's hard letters`);
  const home = T.coachText(lib, ["a"], 12, rnd, "asdfghjkl"); ok([...home].every((c) => "asdfghjkl ".includes(c)), `practice for a home row student uses other keys: ${home}`);
  for (let i = 0; i < 8; i++) T.learn(mem, type(pick(), {}, "")); hard = T.tricky(mem, 5).map((x) => x.ch); ok(!hard.slice(0, 2).includes("r") || mem.k.r[1] < 0.06, `R is still called hard after eight clean runs: ${JSON.stringify(mem.k.r)}`);
  const f = T.byFinger(mem, uk); ok(f.length === 10 && f.every((x) => x.acc === null || (x.acc >= 0 && x.acc <= 100)), "finger scores");
  ok(Object.keys(mem.p).length <= 260 && Object.keys(mem.m).length <= 80, "the record grows without end");
}

/* ------------------------------------------------------------ 8. comets */
{
  const pools = (known) => { const fits = T.madeOf(known), words = lib.words.filter((w) => fits(w) && w.length > 1 && w.length < 13), short = words.filter((w) => w.length > 2 && w.length < 6); return { letters: [...known], words, gold: lib.lists.computing.filter(fits), big: known.length > 25 ? lib.sent.simple : Array.from({ length: 12 }, (_, i) => [0, 1, 2, 3].map((k) => short[(i * 7 + k * 11) % short.length]).join(" ")) }; };
  const HOME = "asdfghjkl", play = (wpm, acc, known, dare, seed) => {
    const rnd = T.rngOf(seed), s = new T.Storm(Object.assign(pools(known), { wpm: wpm * dare, rnd: T.rngOf(seed + 99) })), beat = 60 / (wpm * 5); let t = 0, wait = 0, clash = 0;
    while (!s.over && t < 1200) {
      const dt = 1 / 30; t += dt; s.step(dt); wait -= dt;
      const first = s.list.filter((c) => c !== s.target).map((c) => c.text[0]); if (new Set(first).size !== first.length) clash++;
      if (wait <= 0 && s.list.length) { const c = s.target || s.list.slice().sort((a, b) => b.at - a.at)[0], fresh = !s.target, good = rnd() < acc; s.press(good ? c.text[c.i] : "~", t * 1000); wait = beat * (0.7 + rnd() * 0.6) + (fresh ? 0.25 : 0) + (good ? 0 : beat * 0.6); }
    }
    return { wave: s.wave, t, clash, r: s.result(), score: s.score };
  };
  const table = [];
  for (const [wpm, acc, known] of [[6, 0.9, HOME], [12, 0.92, HOME], [20, 0.94, ABC], [40, 0.96, ABC], [75, 0.98, ABC]]) for (const [dare, name, low, high] of [[0.6, "easy", 5, 25], [0.8, "medium", 3, 16], [1, "hard", 2, 12]]) {
    const all = [1, 2, 3, 4, 5, 6].map((i) => play(wpm, acc, known, dare, i * 31 + wpm)), wave = all.reduce((n, x) => n + x.wave, 0) / 6, secs = all.reduce((n, x) => n + x.t, 0) / 6;
    ok(wave >= low && wave <= high && secs > 25 && secs < 700, `comets, ${name}, at ${wpm} words a minute: wave ${wave.toFixed(1)} after ${Math.round(secs)} seconds`);
    ok(!all.some((x) => x.clash), `comets at ${wpm}: two words start with the same letter`);
    const read = all.reduce((n, x) => n + x.r.wpm, 0) / 6; ok(read > wpm * 0.7 && read < wpm * 1.4, `comets reads ${wpm} words a minute as ${Math.round(read)}`);
    if (name === "medium") table.push(`${wpm} WPM: wave ${wave.toFixed(0)}`);
  }
  notes.push("comets on medium, " + table.join(", "));
}

/* ------------------------------------------------------------- 9. saving */
{
  const same = (a, b) => JSON.stringify(a) === JSON.stringify(b), days = (from, n) => Array.from({ length: n }, (_, i) => { const d = new Date(from + "T12:00:00"); d.setDate(d.getDate() + i); return T.dayOf(d); });
  for (const [from, n] of [["2026-03-25", 9], ["2026-10-20", 10], ["2026-12-28", 9], ["2028-02-26", 6]]) { const l = days(from, n); ok(T.dayStreak(l, l[n - 1]) === n, `${n} days in a row from ${from} count as ${T.dayStreak(l, l[n - 1])}`); const next = days(l[n - 1], 3); ok(T.dayStreak(l, next[1]) === n && T.dayStreak(l, next[2]) === 0, `a run of days ends at the wrong time after ${from}`); }
  T.ME = T.tidyMe(null); ok(T.allStars() === 0 && T.nowStreak() === 0 && T.bestWpm() === 0, "an empty record");
  const r = robot(text, 300).r; T.keepRun(r); T.keepLesson("b2", r, 2); T.keepLesson("b2", robot(text, 900).r, 1); T.keepLesson("b3", r, 0); T.ME.best["60 words"] = { w: 40, a: 97, d: T.dayOf(), t: Array(40).fill(3) }; T.ME.certs.beginner = { w: 20, a: 95, d: T.dayOf() }; T.ME.game = { score: 900, wave: 4 }; T.ME.place = "advanced"; T.ME.seen = ["p1"]; T.ME.name = "Sam";
  ok(T.starsOf("b2") === 2 && T.ME.done.b2.w === 40 && T.ME.done.b2.n === 2 && T.starsOf("b3") === 0 && T.bestWpm() === 40 && T.nowStreak() === 1, `a second, slower go must not lower the first: ${JSON.stringify(T.ME.done)}`);
  const round = T.tidyMe(JSON.parse(JSON.stringify(T.ME))); for (const k of Object.keys(T.ME)) ok(same(round[k], T.ME[k]), `${k} is changed by saving it: ${JSON.stringify(T.ME[k])} becomes ${JSON.stringify(round[k])}`);
  // a copy to take to another computer: everything comes back but the keyboard on that desk, and nothing else is let in
  const copy = T.copyMe(), all = JSON.stringify(T.ME); T.forgetMe(); Object.assign(T.ME.set, { found: "us", layout: "mac", view: "flat" }); T.ME.met = 1; ok(T.takeMe(copy), "a copy loads"); ok(T.ME.set.found === "us" && T.ME.set.layout === "mac" && T.ME.set.view === "flat" && T.ME.met === 1, "a copy brings another desk's keyboard with it"); Object.assign(T.ME.set, { found: "uk", layout: "auto", view: "3d" }); T.ME.met = 0; ok(JSON.stringify(T.ME) === all, "a copy comes back different");
  for (const no of ["", "hello", "null", "7", "[]", "{}", "{\"me\":{}}", "{\"typing expert\":1}", "{\"typing expert\":2,\"me\":{}}", "{\"typing expert\":1,\"me\":\"x\"}", copy.slice(0, -9), "<!doctype html>"]) ok(T.takeMe(no) === false && JSON.stringify(T.ME) === all, `a file that is no copy is taken: ${no.slice(0, 40)}`);
  const odd = JSON.parse('{"done":{"__proto__":{"s":3,"n":1},"b2":{"s":9,"w":-1,"a":"x","n":1},"<b>":{"s":3,"n":1}},"best":{"60 words":{"w":30},"cats":{"w":99}},"mem":{"k":{"ab":[1,1,1],"a":[4,0.1,200]},"p":{"a":[1,1],"th":[3,90]},"m":{"abc":3}},"certs":{"Beginner!":{"w":9,"d":"2026-01-02"}}}'), neat = T.tidyMe(odd);
  ok(same(Object.keys(neat.done), ["b2"]) && neat.done.b2.s === 3 && neat.done.s === undefined && same(Object.keys(neat.best), ["60 words"]) && same(Object.keys(neat.mem.k), ["a"]) && same(Object.keys(neat.mem.p), ["th"]) && !Object.keys(neat.mem.m).length && !Object.keys(neat.certs).length, `odd names get in: ${JSON.stringify(neat)}`);
  const junk = [null, undefined, 0, -3, NaN, "x", "", true, [], [1], [1, 2, 3], {}, { s: 9 }, { a: null }, { w: "fast", d: 4 }, [[]], { k: { a: 1 }, p: [], m: "z" }], rnd = T.rngOf(3), any = () => junk[Math.floor(rnd() * junk.length)];
  for (let i = 0; i < 4000; i++) {
    const d = {}; for (const k of Object.keys(T.ME)) d[k] = rnd() < 0.4 ? any() : { b2: any(), beginner: any(), "2026-01-02": any(), k: any(), p: any(), m: { ab: any() }, layout: any(), size: any() };
    try { T.ME = T.tidyMe(d); T.allStars(); T.nowStreak(); T.bestWpm(); T.tricky(T.ME.mem, 5); T.slowPairs(T.ME.mem, 5); T.byFinger(T.ME.mem, uk); T.keepRun(r); T.keepLesson("b2", r, 3); T.layoutOf(T.ME.set.layout === "auto" ? T.ME.set.found : T.ME.set.layout, T.ME.set.hands); JSON.stringify(T.ME); ok(T.ME.set.sound !== undefined && [0, 1, 2].includes(T.ME.set.size), "a setting is lost"); } catch (e) { ok(false, `a damaged record stops the page: ${e.message}: ${JSON.stringify(d).slice(0, 200)}`); break; }
  }
  // three years of daily practice stays small
  T.ME = T.tidyMe(null); for (let i = 0; i < 1100; i++) { const d = new Date(2026, 0, 1 + i, 12); T.ME.days[T.dayOf(d)] = [40, 97000, 1000, 600, 5]; } T.keepRun(r); saved.typing = ""; vm.runInContext("0", ctx);
  const size = JSON.stringify(T.tidyMe(T.ME)).length; ok(size < 90000, `the record is ${size} characters`);
  T.ME.set.hands = "left"; T.ME.name = "Sam"; T.forgetMe(); ok(T.ME.set.hands === "left" && !T.ME.name && !Object.keys(T.ME.days).length, "clearing progress must keep the settings and nothing else");
}

/* ---------------------------------------------------------------- report */
if (problems.length) { console.error(`${problems.length}${problems.length === 60 ? " or more" : ""} problems with Typing Expert:\n  ` + problems.join("\n  ")); process.exit(1); }
console.log(`Typing Expert: ${lessons.length} lessons on ${LAYOUTS.length} keyboards, ${helps.toLocaleString("en-GB")} lines of help, all correct.\n  ` + notes.join("\n  "));
