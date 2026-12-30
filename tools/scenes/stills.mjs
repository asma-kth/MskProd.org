// Draws the still picture of every step of every 3D figure.
//   node tools/scenes/stills.mjs [--only=01,a02] [--beats=a,b] [--out=DIR] [--missing]
// The A Level lessons are the ones whose number starts with a: they use their own stage and a wider picture.
// Needs Playwright. Run it after build.mjs, and again whenever a scene changes.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, writeFileSync } from 'node:fs';
import { dirname, resolve, join, extname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { MODELS } from './models.js';
const { chromium } = createRequire(import.meta.url)('playwright');

const root = resolve(dirname(fileURLToPath(import.meta.url)), '../..');
const opt = Object.fromEntries(process.argv.slice(2).map(a => a.replace(/^--/, '').split('=')));
const out = resolve(opt.out || join(root, 'static/img/scenes')), shape = no => no[0] === 'a' ? ['alevel', 960, 540, 720] : ['live', 960, 720];
const figs = Object.values(JSON.parse(execFileSync('python3', ['-m', 'mskbuild.scenes'], { cwd: root, maxBuffer: 1 << 26 })));

function start(f) { // the state an interactive figure opens with
  const s = {}; for (const c of f.controls || []) {
    if (c.type === 'switches') c.keys.forEach((k, i) => { s[k] = c.start[i]; });
    else if (c.type === 'pixels') c.start.forEach((v, i) => { s[c.key + i] = v; });
    else if (c.start !== undefined) s[c.key] = c.start;
  }
  if (f.model && MODELS[f.model].tidy) MODELS[f.model].tidy(s); return s;
}
const jobs = new Map();
for (const f of figs) for (const s of f.steps) {
  if (opt.only && !opt.only.split(',').includes(f.no) || opt.beats && !opt.beats.split(',').includes(s.beat)) continue;
  if ('missing' in opt && existsSync(join(out, f.no, s.beat + '.webp'))) continue;
  if (!jobs.has(f.no)) jobs.set(f.no, new Map()); jobs.get(f.no).set(s.beat, start(f));
}
const types = { '.js': 'text/javascript', '.html': 'text/html', '.ttf': 'font/ttf', '.woff2': 'font/woff2', '.json': 'application/json', '.jpg': 'image/jpeg' };
const srv = createServer(async (q, r) => {
  const p = decodeURIComponent(q.url.split('?')[0]);
  if (p === '/') { r.setHeader('content-type', 'text/html'); return r.end('<!doctype html><meta charset=utf-8><style>@font-face{font-family:Poppins;font-weight:700;src:url(/assets/fonts/Poppins-700.ttf)}</style>'); }
  try { const b = await readFile(join(root, 'static', p.replace('/assets/', ''))); r.setHeader('content-type', types[extname(p)] || 'application/octet-stream'); r.end(b); } catch { r.statusCode = 404; r.end(); }
}).listen(0);
await new Promise(ok => srv.on('listening', ok));
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const queue = [...jobs]; let n = 0, bytes = 0, bad = 0;
await Promise.all([1, 2, 3].map(async () => {
  while (queue.length) {
    const [no, beats] = queue.shift(), pg = await b.newPage({ viewport: { width: 400, height: 300 } });
    pg.on('pageerror', e => { bad++; console.log(no, 'error', e.message); });
    pg.on('console', m => { if (m.type() === 'error' || m.type() === 'warning' && !/GL Driver|GPU stall|PCF/.test(m.text())) console.log(no, m.text().slice(0, 200)); });
    await pg.goto(`http://127.0.0.1:${srv.address().port}/`);
    await pg.evaluate(async ([no, [live, w, h, css]]) => { const m = await import(`/assets/js/scenes/${live}.js`); window.S = await m.open(no, { w, h, css }); }, [no, shape(no)]);
    mkdirSync(join(out, no), { recursive: true });
    for (const [beat, state] of beats) {
      const d = await pg.evaluate(([beat, state]) => {
        if (!S.has(beat)) return null;
        for (const k in S.state) delete S.state[k]; Object.assign(S.state, state);
        const t = S.dur(beat); S.draw(beat, t, true); S.draw(beat, t, true); return S.picture ? S.picture('image/webp', .84) : S.canvas.toDataURL('image/webp', .84);
      }, [beat, state]);
      if (!d) { bad++; console.log(no, 'has no step', beat); continue; }
      const f = Buffer.from(d.split(',')[1], 'base64'); writeFileSync(join(out, no, beat + '.webp'), f); n++; bytes += f.length;
    }
    await pg.close();
  }
}));
await b.close(); srv.close();
console.log(`${n} stills, ${Math.round(bytes / 1024)} KB, ${bad} problems`); process.exit(bad ? 1 : 0);
