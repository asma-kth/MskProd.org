// Runs the proofs in check_lab.py inside a real Pyodide, the Python that the
// Coding Lab's editor loads, and prints what they found as JSON.
// usage: node pyodide_lab.mjs <path/to/pyodide.mjs> <root of this repository>
import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const [, , pyodidePath, root] = process.argv;
const { loadPyodide } = await import(pathToFileURL(pyodidePath).href);
const py = await loadPyodide();
const files = ["content/__init__.py", "tools/check_lab.py",
  ...readdirSync(join(root, "content/coding_lab")).filter((f) => f.endsWith(".py")).map((f) => "content/coding_lab/" + f),
  ...readdirSync(join(root, "tools/lab_programs")).map((f) => "tools/lab_programs/" + f)];
py.FS.mkdirTree("/site/content/coding_lab");
py.FS.mkdirTree("/site/tools/lab_programs");
for (const f of files) py.FS.writeFile("/site/" + f, readFileSync(join(root, f)));
process.stdout.write(py.runPython(`
import json, sys
sys.path.insert(0, "/site/tools")
import check_lab
json.dumps(check_lab.prove())
`));
