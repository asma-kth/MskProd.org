#!/usr/bin/env python3
"""Proves every Coding Lab task.

    python3 tools/check_lab.py             # in this Python, as the build does
    python3 tools/check_lab.py --pyodide   # and again in the browser's Python

A Python task's own answers must pass every check on its list, each wrong answer
must fail the check it is there to fail, and every pictured program must run the
way its step says. A Scratch task's script must join up, and its pictures must
match it. --pyodide proves the Python tasks again in the Pyodide that the editor
loads, under Node, and compares everything that is printed, explained and marked
with this Python's. It needs PYODIDE_DIR, the unpacked npm package. Run it after
changing a task, runner.py or the version in static/js/lab-worker.js.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def prove():
    """(problems, what every program printed and how it was marked). This also
    runs inside Pyodide: see pyodide_lab.mjs."""
    from content import coding_lab
    from content.coding_lab import model, runner
    home = tempfile.mkdtemp()
    problems, seen = [], {}
    for lab in coding_lab.LABS:
        for i, t in enumerate(lab.tasks, 1):
            if t.tool != "python":
                continue
            where = "%s task %d" % (lab.slug, i)
            problems += model.check_python(where, t, home)
            runs = [("finished", t.model(), t.demo, t.files)]
            for k, s in enumerate(t.steps, 1):
                src = t.example if s.on == "example" else model.plain("\n".join(x for x, _ in t.step_code(k)))
                runs += [("step %d" % k, src, typed, t.files if s.given is None else s.given) for typed in s.runs or []]
            for n, (name, src, typed, files) in enumerate(runs):
                shown, res = model.run(src, typed, files, t.seed, t.random, home)
                seen["%s, %s, run %d" % (where, name, n)] = [shown, res["end"], res.get("error"), res.get("files")]
            checks = [c.data() for c in t.checks]
            for n, src in enumerate([t.model()] + t.right + [x for x, _ in t.wrong]):
                seen["%s, answer %d" % (where, n)] = runner.mark(src, checks, home)
    shutil.rmtree(home)
    return problems, seen


def in_pyodide():
    pyo = os.environ.get("PYODIDE_DIR")
    if not pyo:
        sys.exit("--pyodide needs PYODIDE_DIR, the unpacked pyodide package from npm")
    r = subprocess.run(["node", os.path.join(ROOT, "tools", "pyodide_lab.mjs"), os.path.join(pyo, "pyodide.mjs"), ROOT],
                       capture_output=True, text=True, timeout=170)
    if r.returncode:
        sys.exit("Pyodide failed:\n" + r.stderr[-2000:])
    return json.loads(r.stdout)


def main():
    from content import coding_lab, ks3
    t0 = time.time()
    home = tempfile.mkdtemp()
    problems = coding_lab.check({t.slug: [s.title for s in t.sections] for u in ks3.COURSE.units for t in u.topics}, home)
    shutil.rmtree(home)
    again, seen = prove()
    problems += [p for p in again if p not in problems]
    if "--pyodide" in sys.argv:
        theirs, other = in_pyodide()
        problems += ["in the browser's Python: " + p for p in theirs]
        ours = json.loads(json.dumps(seen))
        for k in ours:
            if ours[k] != other.get(k):
                problems.append("%s: the two Pythons differ\n      here   : %s\n      browser: %s" % (k, json.dumps(ours[k])[:400], json.dumps(other.get(k))[:400]))
    if problems:
        sys.exit("%d problems in the Coding Lab:\n  %s" % (len(problems), "\n  ".join(problems)))
    tools = [t.tool for x in coding_lab.LABS for t in x.tasks]
    print("Coding Lab: %d Python and %d Scratch tasks proven, %d programs run and marked, %s. %.1f s"
          % (tools.count("python"), tools.count("scratch"), len(seen),
             "the same in Python %d.%d and in the browser's" % sys.version_info[:2] if "--pyodide" in sys.argv else "in Python %d.%d" % sys.version_info[:2],
             time.time() - t0))


if __name__ == "__main__":
    main()
