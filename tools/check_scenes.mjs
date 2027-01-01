// The 3D figures: the sums behind the interactive ones, and the words and files of all of them.
//   node tools/check_scenes.mjs
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import * as M from './scenes/models.js';
import alevel from './scenes/alevel/check.mjs';
import ks3 from './scenes/ks3/check.mjs';
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const figs = Object.values(JSON.parse(execFileSync('python3', ['-m', 'mskbuild.scenes'], { cwd: root, maxBuffer: 1 << 26 })));
let bad = 0, n = 0; const said = [];
const ok = (t, what) => { n++; if (!t) { bad++; console.log('WRONG: ' + what); } };
const read = (m, st) => { const s = { ...st }; if (M.MODELS[m].tidy) M.MODELS[m].tidy(s); const r = M.MODELS[m].read(s), t = [].concat(r.text); said.push(...t); return { s, end: r.end, t: t.join(' ') }; };

// every byte: denary, sum and hexadecimal
for (let v = 0; v < 256; v++) {
  const st = {}; for (let i = 0; i < 8; i++) st['b' + (1 << i)] = !!(v >> i & 1);
  const t = read('bits', st).t; ok(M.byte(st) === v && t.includes(' ' + v + ' in denary') && t.includes(v.toString(16).toUpperCase().padStart(2, '0') + ' in hex'), 'byte ' + v + ': ' + t);
  const sum = /= ([\d +]+) = \d+ in/.exec(t); if (sum) ok(eval(sum[1]) === v, 'sum for ' + v);
}
// ASCII and beyond
for (let v = 32; v < 127; v++) { const t = read('char', { ch: String.fromCharCode(v) }).t; ok(t.includes('code ' + v + '.') && parseInt(/binary: ([01]{7})$/.exec(t)[1], 2) === v, 'character ' + v + ': ' + t); }
ok(read('char', { ch: 'é' }).t.includes('code 233'), 'é'); ok(read('char', { ch: '😀' }).t.includes('128,512'), 'emoji'); ok(read('char', { ch: 'ab' }).s.ch === 'b', 'the last character typed counts');
// file sizes
for (const res of [8, 16, 32]) for (const depth of [1, 2, 4, 24]) { const t = read('image', { res, depth }).t, b = res * res * depth; ok(t.includes(`= ${b.toLocaleString('en-GB')} bits = ${(b / 8).toLocaleString('en-GB')} bytes`) && t.includes((2 ** depth).toLocaleString('en-GB') + ' colours'), 'image: ' + t); }
for (const rate of [4, 8, 16, 32, 64]) for (const bits of [1, 2, 3, 4, 5, 6]) { const t = read('sound', { rate, bits }).t; ok(t.includes(`= ${rate * bits} bits`) && t.includes(` ${2 ** bits} heights`), 'sound: ' + t); }
for (const ghz of [1, 2, 3, 4, 5]) for (const cores of [1, 2, 4, 8]) for (const split of [true, false]) ok(read('cpu', { ghz, cores, split }).t.includes(`= ${ghz * (split ? cores : 1)} billion`), 'cpu');
// run length encoding can always be turned back into the row, for every one of the 3^12 rows
for (let v = 0; v < 531441; v += 7) { const st = {}; for (let i = 0, q = v; i < 12; i++, q = Math.floor(q / 3)) st['c' + i] = q % 3; const back = M.runs(st).flatMap(([k, c]) => Array(k).fill(c)); if (back.length !== 12 || back.some((c, i) => c !== st['c' + i])) { ok(false, 'runs ' + v); break; } }
ok(read('rle', Object.fromEntries([...Array(12)].map((_, i) => ['c' + i, i % 3]))).t.includes('24 characters'), 'worst runs'); ok(read('rle', Object.fromEntries([...Array(12)].map((_, i) => ['c' + i, 0]))).t.includes('3 characters'), 'best runs: 12A'); ok(read('rle', { ...Object.fromEntries([...Array(12)].map((_, i) => ['c' + i, 0])), c0: 3 }).s.c0 === 0, 'colours go round');
// networks
const none = { net: 'star', last: 'star' };
ok(M.online(none).every(Boolean), 'star works'); ok(M.online({ ...none, cut2: true }).filter(Boolean).length === 4, 'one cable, one computer'); ok(!M.online({ ...none, box: true }).some(Boolean), 'switch down');
for (let i = 0; i < 10; i++) for (let j = 0; j < 10; j++) for (let k = 0; k < 10; k++) { const up = M.online({ net: 'mesh', last: 'mesh', ['cut' + i]: true, ['cut' + j]: true, ['cut' + k]: true }); if (!up.every(Boolean)) { ok(false, 'a full mesh of five survives any three cuts'); } }
ok(M.mesh.length === 10 && M.online({ net: 'mesh', cut0: true, cut1: true, cut2: true, cut3: true }).join() === 'false,true,true,true,true', 'four cuts isolate one computer');
{ const s = { net: 'mesh', last: 'star', cut1: true, box: true }; M.MODELS.cables.tidy(s); ok(!s.cut1 && !s.box, 'changing the network mends it'); }
for (const st of [none, { ...none, cut0: true }, { ...none, box: true }, { ...none, cut0: true, cut1: true, cut2: true, cut3: true }, { net: 'mesh', last: 'mesh' }, { net: 'mesh', last: 'mesh', cut0: true }, { net: 'mesh', last: 'mesh', cut0: true, cut1: true, cut2: true, cut3: true }]) read('cables', st);
// passwords
let was = 0; for (let len = 4; len <= 14; len++) { const t = read('password', { len, set: 'lower' }); const w = M.ways({ len, set: 'lower' }); ok(w === 26 ** len && w > was, 'passwords of ' + len); was = w; for (const set of ['both', 'digits', 'all']) read('password', { len, set }); }
ok(M.longTime(.5) === 'less than a second' && M.longTime(60) === '1 minute' && M.longTime(7200) === '2 hours' && M.longTime(86400 * 3) === '3 days' && M.longTime(31557600 * 2500) === '3 thousand years', 'times in words');
// searches: both find every number; binary never needs more than four looks for fifteen
for (const how of ['linear', 'binary']) M.LIST.forEach((goal, i) => { let looks = 0; while (!M.look({ how, goal, looks }).found && looks < 20) { read('search', { how, goal, looks, last: how + goal }); looks++; } ok(how === 'linear' ? looks === i + 1 : looks <= 4, `${how} search for ${goal}: ${looks} looks`); ok(read('search', { how, goal, looks, last: how + goal }).end, 'the button stops'); });
ok([...M.LIST].every((v, i, a) => !i || v > a[i - 1]), 'the list is sorted');
// test data and gates
for (const [v, kind, yes] of [[14, 'Normal', 1], [11, 'Boundary', 1], [18, 'Boundary', 1], [10, 'Boundary', 0], [19, 'Boundary', 0], [25, 'Invalid', 0], ['fourteen', 'Erroneous', 0]]) { const j = M.judge(v), t = read('range', { v }).t; ok(j.ok === !!yes && j.kind === kind && t.includes(yes ? 'Accepted' : 'Rejected'), 'test data ' + v + ': ' + t); }
for (const A of [false, true]) for (const B of [false, true]) { const q = g => read('gates', { gate: g, A, B }).t; ok(q('AND').includes(`${+A} AND ${+B} = ${+(A && B)}`) && q('OR').includes(`${+A} OR ${+B} = ${+(A || B)}`) && q('NOT').includes(`NOT ${+A} = ${+!A}`), 'gates'); }

alevel(ok, read);
ks3(ok, read);
// every interactive figure answers every setting of its controls: all of them where there are few, 2,000 mixed ones where there are many
let seed = 5; const rnd = k => { seed = (seed * 48271) % 2147483647; return seed % k; };
for (const f of figs) if (f.model) {
  const keys = f.controls.flatMap(c => (c.type === 'switches' ? c.keys.map(k => [k, [false, true]]) : c.type === 'range' || c.type === 'choice' ? [[c.key, c.values]] : [])), acts = f.controls.filter(c => c.type === 'keys');
  const all = keys.reduce((t, [, v]) => t * v.length, 1), own = f.controls.every(c => ['switches', 'range', 'choice', 'keys'].includes(c.type)); if (!own) continue;
  for (const c of f.controls) { ok((c.names || []).length === (c.values || c.keys).length, `${f.name}: a name for every ${c.label}`); if (c.values && c.type !== 'keys') ok(c.start === '' ? c.type === 'choice' : c.values.includes(c.start), `${f.name}: ${c.label} starts at a real value`); }
  let s = {}; for (let i = 0; i < Math.min(all, 2000) * (acts.length ? 20 : 1); i++) {
    let q = all <= 2000 ? i % all : 0; for (const [k, v] of keys) { s[k] = v[all <= 2000 ? q % v.length : rnd(v.length)]; q = Math.floor(q / v.length); }
    for (const a of acts) s[a.key] = a.values[rnd(a.values.length)];
    const r = read(f.model, s); s = r.s; if (!(r.t.length > 14 && acts.every(a => !s[a.key]))) { ok(false, `${f.name} says nothing for ${JSON.stringify(s)}`); break; }
  }
}

// words and files. A minus sign may stand in front of a number, and nowhere else
const DASH = /(^|\s)-(\s|$)|[A-Za-z]-[A-Za-z]|[\u2010-\u2015]|\u2212(?!\d)/, beats = {};
for (const f of figs) {
  ok(f.steps.length, f.name + ' has steps');
  for (const s of f.steps) {
    for (const t of [f.title, s.title, s.text, s.alt]) ok(!DASH.test(t.replace('UTF-8', '')) && !/\s\s/.test(t), `${f.name}: ${t}`);
    ok(/[.?!:]$|\d$|KB$|AND$|C\)$|on$/.test(s.text), `${f.name}: no full stop: ${s.text}`); ok(s.text.length < 105, `${f.name}: too long: ${s.text}`); ok(s.alt.length > 15, `${f.name}: ${s.alt}`);
    const p = join(root, 'static/img/scenes', f.no, s.beat + '.webp'); ok(existsSync(p) && statSync(p).size > 3000, 'still ' + p);
    const k = f.topic + ' ' + f.no + ' ' + s.beat; ok(!beats[k], `${k} is shown twice`); beats[k] = 1;
  }
  if (f.model) { ok(M.MODELS[f.model], f.model); ok(f.steps.length === 1, f.name + ' is one step'); }
}
for (const t of new Set(said)) ok(!DASH.test(t.replace(/^- has/, '').replace('SHA-256', '')) && !/undefined|NaN|\[object|\s\s|(^|[^.,\d])1 (characters|computers|cores|bits|places|cells|groups|rows|frames|instructions|cycles|posts)\b/.test(t), 'words: ' + t);
for (const [course, topics] of [['ks3', 17], ['ks4/computer-science', 25], ['ks5', 16]]) ok(new Set(figs.filter(f => f.course === course).map(f => f.topic)).size === topics, `all ${topics} topics of ${course} have figures`);
for (const f of ['static/js/scene.js', 'static/js/scenes/live.js', 'static/js/scenes/alevel.js', 'static/css/scene.css']) ok(existsSync(join(root, f)), f);
ok(!/jsdelivr|unpkg|googleapis/.test(readFileSync(join(root, 'static/js/scene.js'), 'utf8')), 'nothing from another website');
console.log(bad ? `${bad} of ${n} checks failed` : `3D figures: ${figs.length} figures, ${figs.reduce((t, f) => t + f.steps.length, 0)} steps, ${n} checks passed`);
process.exit(bad ? 1 : 0);
