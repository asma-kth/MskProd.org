// Checks every stretch task's typed answers and Code Word marking without a
// browser, Key Stage 3 and Key Stage 4. Written answers are checked with every
// other written answer on the site by tools/check_marking.mjs.
//   1. every typed game answer is accepted as written, in capitals and with
//      stray spaces, and a wrong answer is not, Block Arena's bosses included;
//   2. Code Word marks the letters of a guess the same way in the browser and
//      in the build, for every code word against thousands of guesses, and the
//      marks obey the rules: a letter in place is always marked in place, and
//      no letter is marked more times than the word has it.
// Run from the repository root: node tools/check_stretch.mjs
import fs from "fs";
import path from "path";
import vm from "vm";
import { spawnSync } from "child_process";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");

function load(file) {
  const doc = { addEventListener() {}, querySelectorAll() { return []; }, querySelector() { return null; }, getElementById() { return null; } };
  const ctx = vm.createContext({ console, setTimeout, clearTimeout, Math, JSON, Date, document: doc });
  ctx.window = ctx;
  vm.runInContext(fs.readFileSync(path.join(ROOT, file), "utf8"), ctx, { filename: file });
  return ctx;
}

function python(code, input) {
  const py = spawnSync("python3", ["-c", code], { cwd: ROOT, encoding: "utf8", input: input || "", maxBuffer: 1 << 28 });
  if (py.status !== 0) { console.error(py.stderr); process.exit(1); }
  return JSON.parse(py.stdout);
}

const LESSONS = python(`
import json, sys
sys.path.insert(0, ".")
from content import stretch_page, block_arena
out = []
for r in stretch_page.records():
    st = r["stretch"]
    boss = []
    if stretch_page._has_arena(r):
        boss = ([{"q": y["q"], "accept": y["a"]} for y in block_arena.typed(st)] +
                [{"q": "Block Arena, Memory Flash pair %d" % (i + 1), "accept": a} for i, a in block_arena.terms(r["key"], st)])
    out.append({"key": r["key"], "boss": boss,
                "typed": [{"q": b.q, "accept": b.accept} for b in st.blitz if b.kind == "type"],
                "words": [w.word for w in st.words]})
print(json.dumps(out))
`);

const stretch = load("static/js/stretch.js").MskStretch;
const typedRight = stretch && stretch.typedRight, wordMarks = stretch && stretch.wordMarks;
if (!typedRight || !wordMarks) { console.error("stretch.js did not expose its checker"); process.exit(1); }

const problems = [];
let seed = 7;
const rand = (n) => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed % n; };

for (const l of LESSONS) {
  for (const t of l.typed.concat(l.boss)) {
    for (const a of t.accept) {
      for (const v of [a, a.toUpperCase(), "  " + a + " ", a + "."]) {
        if (!typedRight(v, t.accept)) problems.push(`${l.key}: typed answer ${JSON.stringify(v)} is refused for: ${t.q}`);
      }
    }
    if (typedRight("zzz", t.accept) || typedRight("", t.accept)) problems.push(`${l.key}: a wrong typed answer is accepted for: ${t.q}`);
  }
}

// Code Word: every code word, against itself, every other code word of its
// length, rearrangements of itself, repeated letters and random letters.
const WORDS = [...new Set(LESSONS.flatMap((l) => l.words))];
const ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
const count = (text, ch) => text.split(ch).length - 1;
const wordCases = [];
for (const w of WORDS) {
  const guesses = new Set([w, w.split("").reverse().join(""), w.slice(1) + w[0], w[0].repeat(w.length), w[w.length - 1].repeat(w.length)]);
  for (const o of WORDS) if (o.length === w.length) guesses.add(o);
  for (let k = 0; k < 24; k++) {
    let g = "";
    for (let i = 0; i < w.length; i++) g += rand(3) ? ABC[rand(26)] : w[rand(w.length)];
    guesses.add(g);
  }
  for (const g of guesses) {
    const m = wordMarks(g, w);
    wordCases.push({ g, w, js: m });
    const where = `Code Word ${w}, guess ${g}`;
    if (m.length !== w.length) problems.push(`${where}: ${m.length} marks for ${w.length} letters`);
    if ((g === w) !== m.every((x) => x === 2)) problems.push(`${where}: solved is wrong`);
    for (let i = 0; i < g.length; i++) {
      if ((m[i] === 2) !== (g[i] === w[i])) problems.push(`${where}: letter ${i + 1} in place is marked ${m[i]}`);
      if (m[i] === 1 && !w.includes(g[i])) problems.push(`${where}: letter ${i + 1} is not in the word but is marked`);
    }
    for (const ch of new Set(g)) {
      const marked = [...g].filter((c, i) => c === ch && m[i] > 0).length;
      if (marked !== Math.min(count(g, ch), count(w, ch))) problems.push(`${where}: ${ch} is marked ${marked} times`);
    }
  }
}
const pyWords = python(`
import json, sys
sys.path.insert(0, ".")
from mskbuild.stretchcheck import word_marks
print(json.dumps([word_marks(c["g"], c["w"]) for c in json.load(sys.stdin)]))
`, JSON.stringify(wordCases.map((c) => ({ g: c.g, w: c.w }))));
wordCases.forEach((c, i) => {
  if (JSON.stringify(c.js) !== JSON.stringify(pyWords[i])) problems.push(`Code Word ${c.w}, guess ${c.g}: browser ${JSON.stringify(c.js)}, build ${JSON.stringify(pyWords[i])}`);
});

const nTyped = LESSONS.reduce((n, l) => n + l.typed.length, 0), nBoss = LESSONS.reduce((n, l) => n + l.boss.length, 0);
if (problems.length) {
  console.error("Stretch task marking FAILED:\n  " + problems.join("\n  "));
  process.exit(1);
}
console.log(`Stretch tasks: ${LESSONS.length} lessons, ${nTyped} typed answers and ${nBoss} Block Arena boss answers checked. ` +
            `Code Word: ${WORDS.length} words, ${wordCases.length} guesses marked the same in the browser and the build.`);
