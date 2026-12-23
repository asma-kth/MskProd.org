"""Runs the code in every Recall Lab question that shows some, and proves that
what Python really prints is marked right.

tools/check_recall.mjs proves that each model answer earns its marks. This
proves the model answers themselves, wherever a question can be settled by
running it: "what does this program display?", "what is `7 // 2`?" and so on.
Questions that need input, a file or a sentence of explanation are counted but
not judged; -v lists them.

Run from the repository root: python3 tools/check_recall_code.py [course[/topic]] [-v]
It needs Node, because the answers are marked by the page's own script."""
import ast
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from mskbuild import recall                          # noqa: E402
from tools.recall_checklist import NAMES             # noqa: E402

RUN = r'''
import sys, io, contextlib
src, expr = sys.stdin.read(), sys.argv[1] == "e"
buf, ns, err, val = io.StringIO(), {"__name__": "__main__"}, "", None
sys.stdin = io.StringIO("")
with contextlib.redirect_stdout(buf):
    try:
        if expr:
            pre, _, last = src.rpartition("\x01")
            exec(pre, ns)
            val = eval(last, ns)
        else:
            exec(compile(src, "main.py", "exec"), ns)
    except BaseException as e:
        err = type(e).__name__
print(repr((buf.getvalue(), err, "" if val is None else str(val), "" if val is None else repr(val))))
'''

MARK = r'''
const fs = require("fs"), vm = require("vm");
const none = { addEventListener() {}, querySelectorAll() { return []; }, querySelector() { return null; }, getElementById() { return null; } };
const ctx = vm.createContext({ console, Math, JSON, Date, setTimeout, document: none });
ctx.window = ctx;
for (const f of ["quiz.js", "shortmark.js", "recall.js"]) vm.runInContext(fs.readFileSync("static/js/" + f, "utf8"), ctx);
const { rows, data } = JSON.parse(fs.readFileSync(0, "utf8")), bad = [];
for (const [tid, n, answers] of rows) {
  const v = answers.map(a => ctx.MskRecall.mark(data[tid].qs[n], a, data[tid].terms).v);
  if (!v.includes("c")) bad.push(tid + " q" + n + ": Python gives " + JSON.stringify(answers) + ", marked " + v);
}
console.log(JSON.stringify(bad));
'''


def jobs_for(tid, bank):
    """What to run for each question: (question, source, "x" to execute or "e"
    to evaluate, or None when running it proves nothing)."""
    for it in bank.items:
        if it.src:
            continue
        fences = re.findall(r"```python\n(.*?)```", it.q, re.S)
        ticks = re.findall(r"`([^`\n]+)`", it.q)
        if fences:
            yield tid, it, fences[0], "x"
        elif it.kind not in ("output", "trace", "calc"):
            continue
        elif len(ticks) == 1 and not re.fullmatch(r"[-\d. ]+", ticks[0]):
            yield tid, it, ticks[0], "e"
        elif len(ticks) > 1 and re.match(r"`[a-z_, ]+ = ", it.q):
            yield tid, it, "\n".join(ticks[:-1]) + "\n\x01" + ticks[-1], "e"
        else:
            yield tid, it, "", ""


def run(job, folder):
    tid, it, src, mode = job
    if not mode or "input(" in src:
        return None
    try:
        r = subprocess.run([sys.executable, "-I", "-c", RUN, mode], input=src, capture_output=True,
                           text=True, timeout=20, cwd=folder)
        return ast.literal_eval(r.stdout.strip().split("\n")[-1])
    except (subprocess.TimeoutExpired, ValueError, SyntaxError, IndexError):
        return None


def answers_for(job, result):
    """The ways a student could write what Python gave."""
    tid, it, src, mode = job
    prose = re.sub(r"```.*?```", "", it.q, flags=re.S)
    if not result or re.search(r"how many|^why|what do `", prose, re.I):
        return []
    out, err, text, exact = result
    if mode == "x" and not re.search(r"print|output|displa|what happens|error", prose, re.I) or mode == "e" and err:
        return []
    ways = []
    if out.strip():
        ways += [re.sub(r"\s*\n\s*", " ", out.strip()), re.sub(r"\s*\n\s*", ", ", out.strip())]
    if err:
        ways.append(err)
    if text:
        ways += [text, exact]
        if "type" in prose:
            try:
                ways.append(type(ast.literal_eval(exact)).__name__)
            except (ValueError, SyntaxError):
                pass
        if re.fullmatch(r"range\([\d, ]+\)", text):
            ways.append(", ".join(str(n) for n in eval(text)))
    return ways


def main():
    args = [a for a in sys.argv[1:] if a != "-v"]
    courses = [__import__("content." + n, fromlist=["COURSE"]).COURSE for n in NAMES]
    banks, _ = recall.load(courses)
    topic = {"%s/%s" % (c.slug, t.slug): (c, t) for c in courses for u in c.units for t in u.topics}
    jobs = [j for tid, b in banks.items() if not args or any((tid + "/").startswith(a.rstrip("/") + "/") for a in args)
            for j in jobs_for(tid, b)]
    with tempfile.TemporaryDirectory() as folder, ThreadPoolExecutor(4) as pool:
        results = list(pool.map(lambda j: run(j, folder), jobs))
    rows, left, data = [], [], {}
    for job, result in zip(jobs, results):
        ways = answers_for(job, result)
        if ways:
            rows.append([job[0], job[1].n, ways])
        else:
            left.append("%s q%d" % (job[0], job[1].n))
    for tid in {r[0] for r in rows}:
        d = recall.topic_data(banks[tid], *topic[tid])
        data[tid] = {"terms": d["terms"], "qs": {q["n"]: q for q in d["qs"]}}
    marked = subprocess.run(["node", "-e", MARK], input=json.dumps({"rows": rows, "data": data}),
                            capture_output=True, text=True, cwd=ROOT)
    if marked.returncode:
        sys.exit(marked.stderr)
    bad = json.loads(marked.stdout)
    print("Recall Lab code: %d answers proved by running them, %d not settled by running." % (len(rows), len(left)))
    if "-v" in sys.argv:
        print("\n".join("  not settled: " + x for x in left))
    if bad:
        print("%d problems:\n  %s" % (len(bad), "\n  ".join(bad)))
        sys.exit(1)
    print("No problems.")


if __name__ == "__main__":
    main()
