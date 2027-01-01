// Builds the 3D figures for the lesson pages.
//   node tools/scenes/build.mjs STUDIO ESBUILD
// STUDIO is a checkout of the lesson studio (with its packages installed); the scenes live there.
// ESBUILD is the path of the esbuild program. Writes static/js/scene.js and static/js/scenes/.
import { execFileSync } from 'node:child_process';
import { cpSync, readdirSync, unlinkSync, mkdirSync, statSync, readFileSync, writeFileSync } from 'node:fs';
import { resolve, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';
import { gzipSync } from 'node:zlib';

const here = dirname(fileURLToPath(import.meta.url)), root = resolve(here, '../..');
const [studio, esbuild] = process.argv.slice(2).map(p => resolve(p));
const out = join(root, 'static/js/scenes');
mkdirSync(out, { recursive: true });
for (const f of readdirSync(out)) if (f.endsWith('.js')) unlinkSync(join(out, f));
const env = { ...process.env, NODE_PATH: join(studio, 'node_modules') };
const run = (...a) => execFileSync(esbuild, a, { env, stdio: ['ignore', 'inherit', 'inherit'], cwd: here });
// the font loader asks another website for opentype.js; ours comes from the studio's own packages
// The folder always has the same name, because the names of the built files depend on it: a scene that has not changed
// keeps its name, and browsers keep the copy they already have.
const tmp = join(tmpdir(), 'mskprod-scenes'), ttf = join(tmp, 'TTFLoader.js'); mkdirSync(tmp, { recursive: true });
writeFileSync(ttf, readFileSync(join(studio, 'node_modules/three/examples/jsm/loaders/TTFLoader.js'), 'utf8').replace(/'https:[^']*opentype[^']*'/, JSON.stringify(join(studio, 'node_modules/opentype.js/dist/opentype.module.js'))));
// The studio makes films, where a second spent getting ready does not matter. On a page it does, so a copy is changed first:
// slow loops are swapped for quick ones, drawings are made at the size a page needs, and an A Level lesson stops for breath
// between its parts so that the page never freezes.
const src = join(tmp, 'src'), change = (file, ...pairs) => { let s = readFileSync(join(src, file), 'utf8'); for (const [a, b] of pairs) { if (!(a instanceof RegExp ? a.test(s) : s.includes(a))) throw new Error(`${file}: ${a} is not there any more`); s = s.replace(a, b); } writeFileSync(join(src, file), s); };
cpSync(join(studio, 'src'), src, { recursive: true });
const fast = JSON.stringify(join(here, 'alevel/fast.js')), need = [/^import /m, `import { fit } from ${fast};\nimport `];
change('tex.js', [/^export function N\(.*$/m, `import { N, noise, fit, drop } from ${fast}; export { N, noise };`], [/^export function noise\(.*$/m, ''], [/^const memo = new Map\(\);/m, 'const memo = new Map(); export const forget = () => memo.clear();'],
  [/(^export function board\(.*\n  )/m, '$1S = fit(w, h, S, S > 100 ? 4.6e6 : 2.6e6); '], ['return { map: T(ca, true, null, 3), rough: T(cr, false), nor: N(cb) };\n}\nexport function boardMat', 'return drop({ map: T(ca, true, null, 3), rough: T(cr, false), nor: N(cb) });\n}\nexport function boardMat'],
  [/(^export function dieTex\(.*\n  )/m, '$1S = fit(w, h, S, 4e6); ']);
change('obj.js', [/^import /m, `import { fit, drop } from ${fast};\nimport `], [/(export function plate\(.*?\) \{ )/, '$1px = fit(tw, th, px, 1.9e6); '], ['map: X.T(c, true, null, 3), transparent: true, color: new THREE.Color(em, em, em) }), p = ', 'map: drop([X.T(c, true, null, 3)])[0], transparent: true, color: new THREE.Color(em, em, em) }), p = ']);
// one graphics context serves every lesson on a page, the room is drawn once, and calls that newer versions of three.js warn about go
// a part that becomes see through after it has been drawn needs its shader built again
change('kit.js', ['x.transparent = x.userData.tr || v < .996;', 'if (x.transparent !== !!(x.userData.tr || v < .996)) { x.transparent = !x.transparent; x.needsUpdate = true; }']);
change('kit.js', ['{ w = 1920, h = 1080, L = 4, shift = .13 } = {}) {', '{ w = 1920, h = 1080, L = 4, shift = .13, gl } = {}) {'], ['this.renderer = new THREE.WebGLRenderer(', 'this.renderer = gl || new THREE.WebGLRenderer('], ['THREE.PCFSoftShadowMap', 'THREE.PCFShadowMap'],
  ['const s = this.scene = new THREE.Scene(), pm = new THREE.PMREMGenerator(r); this.pmrem = pm.fromScene(new RoomEnvironment(), .04).texture;', 'const s = this.scene = new THREE.Scene(); if (gl === undefined) this.pmrem = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture;']);
change('store.js', [/iridescenceThicknessRange: \[([^,]*), ([^\]]*)\]/g, 'iridescenceThicknessMinimum: $1, iridescenceThicknessMaximum: $2']);
change('pro.js', ['this.probe = new THREE.LightProbe(); this.scene.add(this.probe);', 'this.probe = { sh: { copy() { } } };'], [/^  async light\(\) \{.*$/m, "  light() { this.env('dark'); }"], ["import { LightProbeGenerator } from 'three/addons/lights/LightProbeGenerator.js';", ''], need, [/(^export function glass\(.*\n  )/m, '$1px = fit(w, h, px, 1.9e6); ']);
change('dev.js', need, ['const S = px || Math.min(150, 2000 / Math.max(w, h)),', 'const S = fit(w, h, px || 150, 1.7e6),']);
change('things.js', need, ['s = S || Math.min(130, 2200 / Math.max(w, h)),', 's = fit(w, h, S || 130, 1.9e6),']);
// words drawn in the A Level scenes, spelt the way the site spells them
const SAY = {
  a05: [["'speed-up'", "'speed up'"]],
  a01: [['64-bit data bus', '64 bit data bus'], ['32-bit data bus', '32 bit data bus']], a09: [['self-test', 'self test']], a17: [['half-finished', 'half finished']],
  a14: [['one character lost', 'one character changed']],
  a18: [["'client-server'", "'client server'"], ["'peer-to-peer'", "'peer to peer'"]],
  a32: [['Depth-first', 'Depth first'], ['Breadth-first', 'Breadth first'], ["'pre-order'", "'pre order'"], ["'in-order'", "'in order'"], ["'post-order'", "'post order'"]],
  a33: [['her thumb stops the clock', 'a thumb stops the clock'], ['her hands are wet', 'wet hands'], ['she\\u2019s watching the pool', 'eyes stay on the pool'], ['her hands are wet when she is timing. She can press them without looking down.', 'the coach has wet hands. They can be pressed without looking down.'], ['only one person uses it and she needs it to start quickly.', 'only one person uses it and it has to start quickly.']],
  a34: [['turn it off mid-save', 'turn it off while saving']],
};
for (const no in SAY) change(`lessons/${no}.js`, ...SAY[no]);
for (const f of readdirSync(join(src, 'lessons'))) if (/^a\d\d\.js$/.test(f)) {
  const s = readFileSync(join(src, 'lessons', f), 'utf8'), i = s.search(/^export default (async )?function ?\(k\)/m);
  writeFileSync(join(src, 'lessons', f), s.slice(0, i) + s.slice(i).replace(/^export default (async )?function/, 'export default async function').replace(/^  (?=(const|let|for|k\.beat)\b)/gm, '  await k.rest(); '));
}
const common = ['--bundle', '--minify', '--legal-comments=none', '--log-level=error'];
// one run for the GCSE stage and the A Level stage, so that they share the parts that are the same
run('live.js', 'alevel=alevel/live.js', ...common, '--target=es2022', '--splitting', '--format=esm', `--alias:studio=${src}`, `--alias:three/addons/loaders/TTFLoader.js=${ttf}`, `--alias:three/addons/loaders/EXRLoader.js=${join(here, 'alevel/room.js')}`, '--chunk-names=s-[hash]', `--outdir=${out}`);
run('player.js', ...common, '--target=es2020', '--format=iife', `--outfile=${join(root, 'static/js/scene.js')}`);
// words drawn in the scenes, spelt the way the site spells them
const WORDS = [['no Wi-Fi', 'no WiFi'], ['Wi-Fi isn', 'WiFi isn'], ['"Wi-Fi"', '"WiFi"'], ['40 Blu-rays', '40 Blu rays'], ['"anti-malware"', '"anti malware"'], ['"look-up"', '"look up"'], ['run-time environment', 'run time environment']];
// where the site keeps the pictures and numbers that the scenes load
const PLACES = [['"a14_castle.png"', '"a14_castle.jpg"'], ['/assets/photos/', '/assets/img/scenes/photos/'], ['/assets/earth-night.jpg', '/assets/img/scenes/photos/earth-night.jpg'], ...['snow', 'squad', 'uk-roads'].map(n => [`/assets/${n}.json`, `/assets/js/scenes/${n}.json`])];
for (const f of readdirSync(out)) { if (!f.endsWith('.js')) continue; const p = join(out, f), a = readFileSync(p, 'utf8'), b = [...WORDS, ...PLACES].reduce((s, [x, y]) => s.replaceAll(x, y), a); if (a !== b) writeFileSync(p, b); }
for (const f of readdirSync(out)) if (/from\s*"https?:|import\("https?:/.test(readFileSync(join(out, f), 'utf8'))) throw new Error(f + ' loads a script from another website');
const files = readdirSync(out).filter(f => f.endsWith('.js')).map(f => [f, statSync(join(out, f)).size, gzipSync(readFileSync(join(out, f))).length]).sort((a, b) => b[1] - a[1]);
console.log(files.length + ' files, largest:', files.slice(0, 4).map(f => `${f[0]} ${Math.round(f[2] / 1024)} KB gz`).join(', '));
writeFileSync(join(out, 'README.txt'), `Built by tools/scenes/build.mjs. Do not edit these files by hand.
three.js is used under the MIT licence, Copyright 2010 to 2025 three.js authors.
opentype.js is used under the MIT licence, Copyright 2020 Frederik De Bleser.
The fonts are listed in /assets/fonts/OFL.txt.

Data used by the A Level scenes
snow.json      deaths and pumps from the map John Snow made in 1854, digitised by Rusty Dodson and Waldo Tobler
uk-roads.json  town names and positions from GeoNames (https://www.geonames.org/, CC BY 4.0), coastline from Natural Earth
squad.json     made up swimmers and times

Photos used by the scenes, in /assets/img/scenes/photos/. The same credits are under the figures that show them
a14_castle.jpg, a14_castle_q5.jpg   Sunset over Bamburgh Castle by Bill, https://www.flickr.com/photos/danceswithlight/7236805402, CC BY 2.0, cropped and compressed
a22_ship.jpg     Container Ship MSC Texas by Daniel Ramirez, https://www.flickr.com/photos/danramarch/4423023837, CC BY 2.0, cropped
earth-night.jpg  NASA Earth Observatory
`);
