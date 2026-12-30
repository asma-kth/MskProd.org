// The 3D figures in a real browser. Run it on a built dist/.
//   node tools/check_scene_pages.mjs [--dist=dist] [--axe=axe.min.js] [--only=pages,controls,calm,flat,steps,flash] [--part=1/2]
//   pages     every lesson page at three widths: pictures, words, no overflow, axe
//   steps     every step of every figure can be drawn, and every lesson's 3D opens
//   controls  every interactive figure: buttons, sliders, taps, keyboard, turning, pausing
//   calm      reduced motion     flat   no 3D at all
//   flash     no step gets brighter and darker more than three times in a second
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { existsSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { dirname, extname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const opt = Object.fromEntries(process.argv.slice(2).map(a => a.replace(/^--/, '').split('=')));
const dist = resolve(opt.dist || join(root, 'dist')), only = (opt.only || 'pages,steps,controls,calm,flat').split(',');
const [part, parts] = (opt.part || '1/1').split('/').map(Number), mine = l => l.filter((_, i) => i % parts === part - 1);
const figs = Object.values(JSON.parse(execFileSync('python3', ['-m', 'mskbuild.scenes'], { cwd: root, maxBuffer: 1 << 26 })));
const topics = [...new Set(figs.map(f => f.topic))], by = t => figs.filter(f => f.topic === t);
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.json': 'application/json', '.png': 'image/png' };
const srv = createServer(async (q, r) => { let p = join(dist, decodeURIComponent(q.url.split('?')[0])); if (p.endsWith('/')) p += 'index.html'; try { const b = await readFile(p); r.setHeader('content-type', TYPES[extname(p)] || 'application/octet-stream'); r.end(b); } catch { r.statusCode = 404; r.end(); } }).listen(0, '127.0.0.1');
await new Promise(ok => srv.on('listening', ok));
const BASE = 'http://127.0.0.1:' + srv.address().port;
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
let n = 0, bad = 0;
const ok = (t, what) => { n++; if (!t) { bad++; console.log('WRONG: ' + what); } return t; };
async function page(o = {}, where) {
  const c = await b.newContext({ viewport: { width: 1280, height: 900 }, serviceWorkers: 'block', ...o });
  await c.route(u => !u.href.startsWith(BASE) && !/^(data|blob):/.test(u.href), r => { if (/assets|three|opentype/.test(r.request().url())) ok(false, 'asked another website for ' + r.request().url()); r.abort(); });
  const p = await c.newPage(); p.on('pageerror', e => /serviceWorker/.test(e.message) || ok(false, `${where()}: ${e.message}`));
  p.on('response', r => { if (r.status() >= 400 && r.url().startsWith(BASE)) ok(false, `${where()}: ${r.status()} ${r.url()}`); });
  return p;
}
const open = (p, t) => p.goto(`${BASE}/ks4/computer-science/${t}/`, { waitUntil: 'domcontentloaded' });
const centre = (p, name) => p.evaluate(n => document.querySelector(`#scene-${n} .scene-stage`).scrollIntoView({ block: 'center', behavior: 'instant' }), name);
const drawn = (p, name) => p.waitForFunction(n => { const F = MskScenes.active; return MskScenes.ready && F && F.fig.id === 'scene-' + n && F.fig.classList.contains('is-drawn'); }, name, { timeout: 40000 }).then(() => true, () => false);

if (only.includes('pages')) {
  let at = ''; const axe = opt.axe && readFileSync(opt.axe, 'utf8');
  for (const w of [1280, 390, 320]) {
    const p = await page({ viewport: { width: w, height: 900 }, javaScriptEnabled: true }, () => at + ' at ' + w);
    // the 3D itself is tested below: here a page is only laid out
    await p.addInitScript(() => { window.IntersectionObserver = class { observe() {} unobserve() {} disconnect() {} }; });
    for (const t of mine(topics)) {
      at = t; await open(p, t); await p.waitForFunction(() => window.MskScenes);
      const r = await p.evaluate(() => { const vw = document.documentElement.clientWidth; return {
        ids: [...document.querySelectorAll('figure.scene')].map(f => f.id.slice(6)), wide: document.documentElement.scrollWidth - vw, flat: document.querySelectorAll('.illus, .diagram, figure.photo').length,
        out: [...document.querySelectorAll('.scene *')].filter(e => { const q = e.getBoundingClientRect(); return q.width && (q.right > vw + 1 || q.left < -1); }).length,
        small: [...document.querySelectorAll('.scene button, .scene input')].filter(e => { const q = e.getBoundingClientRect(); return q.width && (q.height < 43.5 || q.width < 36); }).map(e => e.outerHTML.slice(0, 90)),
        shown: [...document.querySelectorAll('.scene-steps')].every(o => [...o.children].filter(l => !l.hidden).length === 1) }; });
      ok(r.ids.sort().join() === by(t).map(f => f.name).sort().join(), t + ' has its figures: ' + r.ids); ok(r.wide <= 0 && !r.out, `${t} at ${w}: sideways overflow ${r.wide}, ${r.out} parts`); ok(!r.small.length, `${t} at ${w}: small targets ${r.small[0]}`); ok(r.shown, t + ' shows one step at a time'); ok(!r.flat, `${t} still has ${r.flat} flat drawings`);
      if (axe && w !== 390) { await p.evaluate(axe); const v = await p.evaluate(() => axe.run('.scene', { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa', 'best-practice'], rules: { region: { enabled: false } } }).then(r => r.violations.map(v => v.id + ' ' + v.nodes[0].target + ' ' + v.nodes[0].failureSummary.slice(0, 160)))); ok(!v.length, `${t} at ${w}: ${v.join('; ')}`); }
    }
    await p.context().close();
  }
}

if (only.includes('steps') || only.includes('flash')) {
  const flash = only.includes('flash'), nos = mine([...new Set(figs.map(f => f.no))]); let at = '';
  for (const no of nos) {
    at = no; const p = await page({}, () => at); await open(p, figs.find(f => f.no === no).topic);
    const res = await p.evaluate(async ([no, beats, flash]) => {
      const m = await import(document.querySelector('.scene').dataset.live), w = flash ? 96 : 240, s = await m.open(no, { w, h: w * .75 }), out = [];
      const c = document.createElement('canvas'); c.width = 24; c.height = 18; const g = c.getContext('2d', { willReadFrequently: true });
      const see = (id, t, snap) => { const q = s.draw(id, t, snap); g.drawImage(s.canvas, 0, 0, 24, 18); const d = g.getImageData(0, 0, 24, 18).data, a = []; const v = q.burst || 0; for (let i = 0; i < d.length; i += 4) a.push((.2126 * d[i] + .7152 * d[i + 1] + .0722 * d[i + 2]) / 255 * (1 - v) + v); return a; };
      for (const [id, st] of beats) {
        if (!s.has(id)) { out.push([id, 'does not exist']); continue; }
        for (const k in s.state) delete s.state[k]; Object.assign(s.state, st);
        const start = s.start(id), dur = s.dur(id); if (!(dur > 0 && dur < 14 && start < dur)) out.push([id, 'lasts ' + dur]);
        if (!flash) { const a = see(id, dur, true), hi = Math.max(...a), lo = Math.min(...a); if (hi - lo < .08) out.push([id, 'looks empty']); continue; }
        // changes of a tenth in brightness, up and then down, over a quarter of the picture, in any one second
        const fps = 12, turns = Array.from({ length: 24 * 18 }, () => ({ dir: 0, ref: null, at: [] }));
        for (let t = start; t < dur + 1; t += 1 / fps) see(id, t, false).forEach((v, i) => { const q = turns[i]; if (q.ref === null) q.ref = v; else if (Math.abs(v - q.ref) >= .1 && Math.sign(v - q.ref) !== q.dir) { q.dir = Math.sign(v - q.ref); q.at.push(t); q.ref = v; } else if (Math.sign(v - q.ref) === q.dir) q.ref = v; });
        for (let t = start; t < dur + 1; t += .25) { const busy = turns.filter(q => q.at.filter(x => x >= t && x < t + 1).length > 6).length; if (busy > 108) { out.push([id, 'flashes at ' + t.toFixed(1)]); break; } }
      }
      s.close(); return out;
    }, [no, [...new Map(figs.filter(f => f.no === no).flatMap(f => f.steps.map(s => [s.beat, first(f)])))], flash]);
    const count = new Set(figs.filter(f => f.no === no).flatMap(f => f.steps.map(s => s.beat))).size; n += count; for (const [id, what] of res) ok(false, `${no} ${id} ${what}`);
    await p.context().close();
  }
}
function first(f) { const s = {}; for (const c of f.controls || []) { if (c.type === 'switches') c.keys.forEach((k, i) => { s[k] = c.start[i]; }); else if (c.type === 'pixels') c.start.forEach((v, i) => { s[c.key + i] = v; }); else if (c.start !== undefined) s[c.key] = c.start; } return s; }

if (only.includes('controls')) {
  let at = ''; const p = await page({ viewport: { width: 700, height: 800 } }, () => at);
  const state = () => p.evaluate(() => { const F = MskScenes.active; return { s: { ...F.state }, read: F.read ? F.read.innerText : '', az: F.goal ? F.goal.az : F.view.az, at: F.at, playing: F.playing, t: F.t }; });
  const look = () => p.evaluate(() => { const F = MskScenes.active, S = MskScenes.stage, b = F.steps[F.at].beat; S.draw(b, S.dur(b) + .5, true); S.draw(b, S.dur(b) + .5, true); const c = document.createElement('canvas'); c.width = 160; c.height = 120; const g = c.getContext('2d'); g.drawImage(S.canvas, 0, 0, 160, 120); return [...g.getImageData(0, 0, 160, 120).data]; });
  const differs = (a, b) => a.some((v, i) => Math.abs(v - b[i]) > 24);
  for (const f of mine(figs.filter(f => f.model))) {
    at = f.name; await open(p, f.topic); await centre(p, f.name); if (!ok(await drawn(p, f.name), f.name + ' is drawn')) continue;
    const box = p.locator('#scene-' + f.name);
    for (const c of f.controls) {
      const was = await state(), before = await look();
      if (c.type === 'range') { await box.locator('input[type=range]').nth(f.controls.filter(x => x.type === 'range').indexOf(c)).focus(); await p.keyboard.press('ArrowRight'); if ((await state()).s[c.key] === was.s[c.key]) await p.keyboard.press('ArrowLeft'); await p.keyboard.press('PageUp'); }
      else if (c.type === 'choice') await box.locator(`[aria-label="${c.label}"] button[aria-pressed=false]`)[c.key === 'cores' ? 'last' : 'first']().click();
      else if (c.type === 'switches') { await box.locator(`[aria-label="${c.label}"] button`).first().focus(); await p.keyboard.press('Space'); await box.locator(`[aria-label="${c.label}"] button`).nth(1).click(); }
      else if (c.type === 'pixels') { await box.locator('.scene-pixels button').nth(4).click(); await box.locator('.scene-pixels button').nth(6).click(); }
      else if (c.type === 'cables') await box.locator(`[aria-label="${c.label}"] button:visible`).first().click();
      else if (c.type === 'text') { await box.locator('input[type=text]').fill('g'); }
      else await box.locator('.scene-ctl .scene-next').click();
      const now = await state(); ok(JSON.stringify(now.s) !== JSON.stringify(was.s), `${f.name}: ${c.label} changes something`); ok(now.read !== was.read, `${f.name}: ${c.label} changes the words: ${now.read}`); ok(differs(before, await look()), `${f.name}: ${c.label} changes the picture`);
    }
    // tapping the picture does the same job as the buttons
    if (['bits', 'rle', 'cables', 'gates'].includes(f.model)) {
      await centre(p, f.name); const was = await state(), r = await box.locator('.scene-stage').boundingBox(); await look();
      const spot = await p.evaluate(() => { const F = MskScenes.active; for (let y = .05; y < 1; y += .03) for (let x = .05; x < 1; x += .03) if (MskScenes.stage.pick(F.steps[F.at].beat, x, y)) return [x, y]; });
      if (!ok(spot, f.name + ' has something to tap')) continue;
      await p.mouse.click(r.x + r.width * spot[0], r.y + r.height * spot[1]);
      ok(JSON.stringify((await state()).s) !== JSON.stringify(was.s), f.name + ': tapping the picture works');
    }
    await box.locator('button', { hasText: 'Reset' }).click(); const back = await state(); const start = first(f); ok(Object.keys(start).every(k => back.s[k] === start[k]), f.name + ' resets');
    await box.locator('.scene-stage').focus(); await p.keyboard.press('ArrowRight'); ok((await state()).az !== 0, f.name + ' turns with the arrow keys');
    if (await p.evaluate(() => { const F = MskScenes.active; F.t = 0; F.fig.scrollIntoView({ block: 'center', behavior: 'instant' }); return F.playing; })) { await p.evaluate(() => MskScenes.active.play.click()); ok(!(await state()).playing, f.name + ' pauses'); }
  }
  if (part === 1) {
    at = 'cpu-parts'; await open(p, 'architecture-of-the-cpu'); await centre(p, 'cpu-parts'); await drawn(p, 'cpu-parts'); const box = p.locator('#scene-cpu-parts');
    await box.locator('button', { hasText: 'Next' }).click(); let s = await state(); ok(s.at === 1, 'Next'); ok(await box.locator('li:visible').innerText() !== '', 'words of the step');
    await box.locator('button', { hasText: 'Next' }).click(); await box.locator('button', { hasText: 'Next' }).click(); ok(await box.locator('button', { hasText: 'Next' }).isDisabled(), 'Next stops at the end'); ok(await p.evaluate(() => document.activeElement.textContent) === 'Back', 'focus is not lost');
    await box.locator('button', { hasText: 'Back' }).click(); ok((await state()).at === 2, 'Back');
    const r = await box.locator('.scene-stage').boundingBox(); await p.mouse.move(r.x + 200, r.y + 200); await p.mouse.down(); await p.mouse.move(r.x + 320, r.y + 200, { steps: 4 }); await p.mouse.up(); s = await state(); ok(s.az < -20 && s.az >= -50, 'dragging turns it, and not too far: ' + s.az);
    const y = await p.evaluate(() => scrollY); await p.mouse.wheel(0, 300); await p.waitForTimeout(300); ok(await p.evaluate(() => scrollY) > y, 'the wheel scrolls the page');
    await centre(p, 'cpu-registers'); ok(await drawn(p, 'cpu-registers'), 'the picture moves to the figure in view'); ok(await p.evaluate(() => document.querySelectorAll('.scene canvas').length) === 1, 'one canvas on the page');
    await p.evaluate(() => { const F = MskScenes.active; F.t = 1e3; }); await p.waitForTimeout(1200); ok(!(await state()).playing, 'it stops by itself'); const t0 = (await state()).t; await p.waitForTimeout(500); ok((await state()).t === t0, 'and stays still');
    await p.evaluate(() => MskScenes.stage.canvas.dispatchEvent(new Event('webglcontextlost', { cancelable: true }))); ok(await p.evaluate(() => document.querySelectorAll('.is-flat').length > 0 && !document.querySelector('.scene canvas')), 'losing 3D goes back to the pictures');
  }
  await p.context().close();
}

if (only.includes('calm')) {
  let at = 'calm'; const p = await page({ reducedMotion: 'reduce' }, () => at); await open(p, 'searching-and-sorting'); await centre(p, 'bubble-sort'); ok(await drawn(p, 'bubble-sort'), 'reduced motion draws the end of a step');
  const s = await p.evaluate(async () => { const F = MskScenes.active, a = F.t; await new Promise(r => setTimeout(r, 900)); return { a, b: F.t, d: MskScenes.stage.dur(F.steps[0].beat), p: F.playing }; }); ok(s.a === s.b && s.a === s.d && !s.p, 'nothing moves by itself: ' + JSON.stringify(s));
  await p.locator('#scene-bubble-sort button', { hasText: 'Play' }).click(); await p.waitForTimeout(700); ok(await p.evaluate(() => MskScenes.active.playing), 'Play still plays it'); await p.context().close();
}
if (only.includes('flat')) {
  let at = 'flat'; const p = await page({}, () => at); await p.addInitScript(() => { const g = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k, ...a) { return /webgl/.test(k) ? null : g.call(this, k, ...a); }; });
  await open(p, 'boolean-logic'); await centre(p, 'gate-lab'); await p.waitForFunction(() => MskScenes.dead, null, { timeout: 20000 }).catch(() => {}); ok(await p.evaluate(() => MskScenes.dead && !!document.querySelector('#scene-gate-lab.is-flat')), 'no 3D: pictures instead');
  const box = p.locator('#scene-gate-lab'); await box.locator('button', { hasText: 'OR' }).first().click(); ok(/1 OR 0 = 1/.test(await box.locator('.scene-read').innerText()), 'the controls still answer');
  await p.locator('#scene-gate-and button', { hasText: 'Next' }).click(); ok(/dee\.webp/.test(await p.locator('#scene-gate-and img').getAttribute('src')), 'the steps still change'); await p.context().close();
  const c = await b.newContext({ javaScriptEnabled: false }), q = await c.newPage(); await q.goto(`${BASE}/ks4/computer-science/boolean-logic/`); ok(await q.locator('#scene-alarm li:visible').count() === 4, 'without scripts every step is listed'); await c.close();
}
await b.close(); srv.close();
console.log(bad ? `${bad} of ${n} checks failed` : `3D figures in the browser (${only}, part ${part}/${parts}): ${n} checks passed`);
process.exit(bad ? 1 : 0);
