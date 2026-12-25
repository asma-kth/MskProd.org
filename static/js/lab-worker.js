/* The Coding Lab's Python engine.

   Python runs here, in a worker of its own, so that a program that loops for
   ever cannot freeze the page: Stop simply closes the worker and opens a new
   one. The build puts content/coding_lab/runner.py in place of __RUNNER__;
   it runs a program, explains its mistakes and marks it.

   Pyodide comes from a public code network, and from this site's own copy if
   a school's network blocks that (spare_python in build.py puts it there). The
   browser checks pyodide.mjs against SUM. To change the version: put the new
   one in V and in .github/workflows/deploy.yml, and the SHA-384 of the npm
   package's pyodide.mjs in SUM. */
const V = "314.0.6";
const SUM = "sha384-8lqprsrmxmdc2BjV8nme9+4ousJcQna9/vCRAQVXawwVVDndT1H++Ick606YGbVJ";
const PLACES = ["https://cdn.jsdelivr.net/pyodide/v" + V + "/full/", "https://cdn.jsdelivr.net/npm/pyodide@" + V + "/",
  new URL("/assets/pyodide/", self.location.href).href];
const RUNNER = "__RUNNER__";
const BRIDGE = `
import json as _json
_clock = {}
def _lab_go(text, emit):
    m = _json.loads(text)
    if m["id"] not in _clock:
        _clock.clear()
    r = Run(m["src"], answers=m["answers"], seed=m["seed"], clock=_clock.setdefault(m["id"], []), skip=m["skip"],
            files=m["files"], emit=emit, fast=False, home="/lab/run")
    return _json.dumps(r.go())
def _lab_mark(text):
    m = _json.loads(text)
    return _json.dumps(mark(m["src"], m["checks"], home="/lab/mark"))
`;

let ready = null;

async function from(base) {
  // some filters never answer at all: give up after 8 seconds and try the next place
  const wait = new AbortController(), late = base.startsWith(self.location.origin) ? 0 : setTimeout(() => wait.abort(), 8000);
  const r = await fetch(base + "pyodide.mjs", { integrity: SUM, credentials: "omit", signal: wait.signal });
  if (!r.ok) throw new Error("not there");
  const url = URL.createObjectURL(new Blob([await r.text()], { type: "text/javascript" }));
  clearTimeout(late);
  const { loadPyodide } = await import(url);
  URL.revokeObjectURL(url);
  return loadPyodide({ indexURL: base });
}

async function boot() {
  let py = null, why = null, silent = "";
  for (const base of PLACES) {
    const host = new URL(base).host;
    if (host === silent) continue;
    try { py = await from(base); break; } catch (e) { why = e; if (e.name === "AbortError") silent = host; }
  }
  if (!py) throw why || new Error("could not load Python");
  py.runPython(RUNNER);
  py.runPython(BRIDGE);
  return { go: py.globals.get("_lab_go"), mark: py.globals.get("_lab_mark") };
}

function start() {
  if (!ready) {
    ready = boot();
    ready.then(() => postMessage({ t: "ready" }), (e) => { ready = null; postMessage({ t: "fail", why: String((e && e.message) || e) }); });
  }
  return ready;
}

self.onmessage = async (ev) => {
  const m = ev.data;
  let lab;
  try { lab = await start(); } catch (e) { return; }
  if (m.t === "run") {
    const emit = (kind, text) => postMessage({ t: "out", id: m.id, kind, text });
    let res;
    try { res = JSON.parse(lab.go(JSON.stringify(m), emit)); } catch (e) { res = broken(e); }
    postMessage({ t: "end", id: m.id, go: m.go, res });
  } else if (m.t === "mark") {
    let res;
    try { res = JSON.parse(lab.mark(JSON.stringify(m))); } catch (e) { res = { error: broken(e).error, results: [] }; }
    postMessage({ t: "marked", id: m.id, res });
  }
};

// Python itself gave up, for instance because a program filled its memory
function broken(e) {
  const text = String((e && e.message) || e);
  const full = /memory|allocation|out of bounds/i.test(text);
  return { end: "error", broken: true, error: { kind: "Stopped", line: null, said: "",
    tip: full ? "This program needs too much memory: look for a list or a number that grows without stopping."
      : "Python had to stop: press Run to try again." } };
}
