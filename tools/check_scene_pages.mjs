// The 3D figures in a real browser. Run it on a built dist/.
//   node tools/check_scene_pages.mjs [--dist=dist] [--axe=axe.min.js] [--course=ks3|ks4|ks5] [--only=pages,controls,slow,calm,flat,steps,flash] [--part=1/2]
//   pages     every lesson page at three widths: pictures, words, no overflow, axe, and everything in view in a small laptop window
//   steps     every step of every figure can be drawn, and every lesson's 3D opens
//   controls  every interactive figure: buttons, sliders, taps, keyboard, turning, pausing (--figs=a,b for only those)
//   slow      a slow device draws less while things move, and shows every pixel at rest
//   calm      reduced motion     flat   no 3D at all
//   flash     no step gets brighter and darker more than three times in a second, nor does a change made with the controls
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { existsSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { dirname, extname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { MODELS } from './scenes/models.js';
const { chromium } = createRequire(import.meta.url)('playwright');
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const opt = Object.fromEntries(process.argv.slice(2).map(a => a.replace(/^--/, '').split('=')));
const dist = resolve(opt.dist || join(root, 'dist')), only = (opt.only || 'pages,steps,controls,slow,calm,flat').split(',');
const [part, parts] = (opt.part || '1/1').split('/').map(Number), mine = l => l.filter((_, i) => i % parts === part - 1);
const figs = Object.values(JSON.parse(execFileSync('python3', ['-m', 'mskbuild.scenes'], { cwd: root, maxBuffer: 1 << 26 }))).filter(f => !opt.course || f.course.startsWith(opt.course));
const topics = [...new Set(figs.map(f => f.topic))], by = t => figs.filter(f => f.topic === t), has = c => !opt.course || opt.course === c;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg' };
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
const open = (p, t) => p.goto(`${BASE}/${by(t)[0].course}/${t}/`, { waitUntil: 'domcontentloaded' });
// two pictures later the browser has told the player what is in view
const centre = (p, name) => p.evaluate(n => { document.querySelector(`#scene-${n} .scene-stage`).scrollIntoView({ block: 'center', behavior: 'instant' }); return new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(r)))); }, name);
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
  // a small laptop and an iPad on its side: the whole picture stays in view whichever control is used, and a step fits in the window with its words and its Next button
  for (const [width, height] of [[1366, 625], [1180, 740]]) {
    const p = await page({ viewport: { width, height } }, () => `${at} at ${width} by ${height}`);
    await p.addInitScript(() => { window.IntersectionObserver = class { observe() {} unobserve() {} disconnect() {} }; });
    for (const t of mine(topics)) {
      at = t; await open(p, t); await p.waitForFunction(() => window.MskScenes); await p.evaluate(() => document.fonts.ready);
      const r = await p.evaluate(() => {
        const bar = [...document.querySelectorAll('header')].find(e => /sticky|fixed/.test(getComputedStyle(e).position)), head = bar ? bar.getBoundingClientRect().height : 0, out = [];
        for (const f of document.querySelectorAll('figure.scene')) {
          const pic = f.querySelector('.scene-stage'), name = f.id.slice(6);
          if (f.dataset.controls) for (const c of f.querySelectorAll('.scene-ctl button, .scene-ctl input, .scene-bar button')) {
            if (!c.offsetWidth) continue; scrollBy({ top: c.getBoundingClientRect().bottom - innerHeight + 24, behavior: 'instant' }); const q = c.getBoundingClientRect(), s = pic.getBoundingClientRect();
            if (s.top < head - 1 || s.bottom > innerHeight + 1 || q.top < s.bottom - 1) { out.push(`${name}: the picture is not whole beside ${c.textContent || c.type}`); break; }
          } else { const over = (f.querySelector('.scene-bar') || f.querySelector('.scene-steps')).getBoundingClientRect().bottom - pic.getBoundingClientRect().top - (innerHeight - head); if (over > 24) out.push(`${name}: a step is ${Math.round(over)} pixels too tall`); }
        }
        return { all: document.querySelectorAll('figure.scene').length, out };
      });
      n += r.all - r.out.length; r.out.forEach(q => ok(false, `${q}, at ${width} by ${height}`));
    }
    await p.context().close();
  }
}

if (only.includes('steps') || only.includes('flash')) {
  const flash = only.includes('flash'), nos = mine([...new Set(figs.map(f => f.no))]); let at = '';
  for (const no of nos) {
    at = no; const p = await page({}, () => at); await open(p, figs.find(f => f.no === no).topic);
    const res = await p.evaluate(async ([no, beats, flash]) => {
      const m = await import(document.querySelector('.scene').dataset.live), w = flash ? 96 : 240, s = await m.open(no, { w, h: w * (no[0] === 'a' ? .5625 : .75) }), sheets = s.gl ? [...s.canvas.children] : [s.canvas], out = []; if (s.ready) await s.ready(beats[0][0]);
      const c = document.createElement('canvas'); c.width = 24; c.height = 18; const g = c.getContext('2d', { willReadFrequently: true });
      const see = (id, t, snap) => { const q = s.draw(id, t, snap); sheets.forEach(c => g.drawImage(c, 0, 0, 24, 18)); const d = g.getImageData(0, 0, 24, 18).data, a = []; const v = q.burst || 0; for (let i = 0; i < d.length; i += 4) a.push((.2126 * d[i] + .7152 * d[i + 1] + .0722 * d[i + 2]) / 255 * (1 - v) + v); return a; };
      for (const [id, [st, ...more]] of beats) {
        if (!s.has(id)) { out.push([id, 'does not exist']); continue; }
        for (const k in s.state) delete s.state[k]; Object.assign(s.state, st);
        const start = s.start(id), dur = s.dur(id); if (!(dur > 0 && dur < 14 && start < dur)) out.push([id, 'lasts ' + dur]);
        if (!flash) { const a = see(id, dur, true), hi = Math.max(...a), lo = Math.min(...a); if (hi - lo < .08) out.push([id, 'looks empty']); continue; }
        // changes of a tenth in brightness, up and then down, over a quarter of the picture, in any one second
        const fps = 12, turns = Array.from({ length: 24 * 18 }, () => ({ dir: 0, ref: null, at: [] }));
        const times = []; for (let t = start; t < dur + 1; t += 1 / fps) times.push([t]); more.forEach(q => { for (let i = 0; i < fps * 3; i++) times.push([times[times.length - 1][0] + 1 / fps, i ? null : q]); });
        for (const [t, change] of times) { if (change) Object.assign(s.state, change); see(id, t, false).forEach((v, i) => { const q = turns[i]; if (q.ref === null) q.ref = v; else if (Math.abs(v - q.ref) >= .1 && Math.sign(v - q.ref) !== q.dir) { q.dir = Math.sign(v - q.ref); q.at.push(t); q.ref = v; } else if (Math.sign(v - q.ref) === q.dir) q.ref = v; }); }
        for (let t = start; t < times[times.length - 1][0]; t += .25) { const busy = turns.filter(q => q.at.filter(x => x >= t && x < t + 1).length > 6).length; if (busy > 108) { out.push([id, 'flashes at ' + t.toFixed(1)]); break; } }
      }
      s.close(); return out;
    }, [no, [...new Map(figs.filter(f => f.no === no).flatMap(f => f.steps.map(s => [s.beat, flash ? changes(f) : [tidy(f)]])))], flash]);
    const count = new Set(figs.filter(f => f.no === no).flatMap(f => f.steps.map(s => s.beat))).size; n += count; for (const [id, what] of res) ok(false, `${no} ${id} ${what}`);
    await p.context().close();
  }
}
function tidy(f) { const s = first(f), m = f.model && MODELS[f.model]; if (m && m.tidy) m.tidy(s); return s; } // the state a figure opens with
function changes(f) { // the state a figure opens with, then what each of its controls makes of it
  const all = [tidy(f)], m = f.model && MODELS[f.model], now = q => { const s = JSON.parse(JSON.stringify(all[all.length - 1])); q(s); if (m.tidy) m.tidy(s); all.push(s); };
  for (const c of f.controls || []) {
    if (c.type === 'range') now(s => { s[c.key] = c.values[c.values.length - 1]; }); else if (c.type === 'choice') c.values.filter(v => v !== c.start).slice(0, 2).forEach(v => now(s => { s[c.key] = v; }));
    else if (c.type === 'switches') [c.keys[0], c.keys[c.keys.length - 1]].forEach(k => now(s => { s[k] = !s[k]; })); else if (c.type === 'keys') [...c.values.slice(-2), c.values[0]].forEach(v => now(s => { s[c.key] = v; }));
    else if (c.type === 'text') now(s => { s[c.key] = 'g'; }); else if (c.type === 'pixels') now(s => { s[c.key + 4]++; }); else if (c.type === 'cables') now(s => { s.cut0 = true; }); else if (c.type === 'press') now(s => { s[c.key]++; });
  }
  return all;
}
function first(f) { const s = {}; for (const c of f.controls || []) { if (c.type === 'keys') continue;  if (c.type === 'switches') c.keys.forEach((k, i) => { s[k] = c.start[i]; }); else if (c.type === 'pixels') c.start.forEach((v, i) => { s[c.key + i] = v; }); else if (c.start !== undefined) s[c.key] = c.start; } return s; }

// figures with parts that can be pressed in the picture
const TAPS = ['bits', 'rle', 'cables', 'gates', 'paging', 'compile', 'float', 'kmap',
  'sortjob', 'type', 'kshare', 'kdata', 'kwhich', 'kreq', 'path', 'event', 'kbits', 'kpc', 'kphish', 'kclaim', 'klist', 'khard', 'kpacket', 'klaw', 'kethics', 'khex', 'krule', 'kboard', 'kblame', 'klights'];
if (only.includes('controls')) {
  let at = ''; const p = await page({ viewport: { width: 700, height: 800 } }, () => at);
  // the figure in view, or the one being tested when a press has scrolled its picture off the screen
  const state = () => p.evaluate(n => { const F = MskScenes.active || MskScenes.figs.find(f => f.fig.id === 'scene-' + n); return { s: { ...F.state }, read: F.read ? F.read.innerText : '', az: F.goal ? F.goal.az : F.view.az, at: F.at, playing: F.playing, t: F.t }; }, at);
  // the same moment drawn with two sets of settings: a difference can only come from the settings
  const differ = (a, b) => p.evaluate(([a, b, n]) => {
    const F = MskScenes.active || MskScenes.figs.find(f => f.fig.id === 'scene-' + n), S = MskScenes.stage, id = F.steps[F.at].beat, r = F.box.getBoundingClientRect(), keep = { ...S.state }, c = document.createElement('canvas'), g = c.getContext('2d', { willReadFrequently: true }); c.width = 480; c.height = 300;
    S.resize(Math.round(r.width), Math.round(r.height), r.width); if (S.lighter) S.lighter(true);
    const see = q => { Object.assign(S.state, q); S.draw(id, S.dur(id) + .5, true); S.draw(id, S.dur(id) + .5, true); g.clearRect(0, 0, 480, 300); (S.gl ? [...S.canvas.children] : [S.canvas]).forEach(e => g.drawImage(e, 0, 0, 480, 300)); return g.getImageData(0, 0, 480, 300).data; }, x = see(a), y = see(b);
    Object.assign(S.state, keep); return x.some((v, i) => Math.abs(v - y[i]) > 24);
  }, [a, b, at]);
  for (const f of mine(figs.filter(f => f.model && (!opt.figs || opt.figs.split(',').includes(f.name))))) {
    at = f.name; await open(p, f.topic); await centre(p, f.name); if (!ok(await drawn(p, f.name), f.name + ' is drawn')) continue;
    const box = p.locator('#scene-' + f.name), one = (await state()).s; let told = false; ok(!await differ(one, one), f.name + ' looks the same twice');
    for (const c of f.controls) {
      if (c.when) { const e = box.locator('.scene-ctl > *').nth(f.controls.indexOf(c)); const other = f.controls.find(x => x.key === c.when[0]), by = v => box.locator(`[aria-label="${other.label}"] button`).nth(other.values.indexOf(v)); await by(other.values.find(v => v !== c.when[1])).click(); ok(!await e.isVisible(), `${f.name}: ${c.label} is hidden when it does nothing`); await by(c.when[1]).click(); ok(await e.isVisible(), `${f.name}: ${c.label} appears when it is needed`); }
      const was = await state();
      if (c.type === 'range') { await box.locator('input[type=range]').nth(f.controls.filter(x => x.type === 'range').indexOf(c)).focus(); await p.keyboard.press('ArrowRight'); const top = (await state()).s[c.key] === was.s[c.key]; if (top) await p.keyboard.press('ArrowLeft'); await p.keyboard.press(top ? 'PageDown' : 'PageUp'); }
      else if (c.type === 'choice') await box.locator(`[aria-label="${c.label}"] button[aria-pressed=false]`)[c.key === 'cores' ? 'last' : 'first']().click();
      else if (c.type === 'switches') { await box.locator(`[aria-label="${c.label}"] button`).first().focus(); await p.keyboard.press('Space'); for (const i of c.keys.length > 2 ? [1, c.keys.length - 1] : c.keys.length > 1 ? [1] : []) await box.locator(`[aria-label="${c.label}"] button`).nth(i).click(); }
      else if (c.type === 'pixels') { await box.locator('.scene-pixels button').nth(4).click(); await box.locator('.scene-pixels button').nth(6).click(); }
      else if (c.type === 'cables') await box.locator(`[aria-label="${c.label}"] button:visible`).first().click();
      else if (c.type === 'text') { await box.locator('input[type=text]').fill('g'); }
      else if (c.type === 'keys') for (const q of ['last', 'first']) await box.locator(`[aria-label="${c.label}"] button`)[q]().click();
      else await box.locator('.scene-ctl .scene-next').click();
      const now = await state(); ok(JSON.stringify(now.s) !== JSON.stringify(was.s), `${f.name}: ${c.label} changes something`); const says = [].concat(MODELS[f.model].read(now.s).text).join(' '), flat = now.read.replace(/\s+/g, ' ').trim(); ok(flat === says.replace(/\s+/g, ' ').trim(), `${f.name}: ${c.label}: the page says "${flat}", not "${says}"`); told ||= now.read !== was.read; ok(await differ(was.s, now.s), `${f.name}: ${c.label} changes the picture`);
    }
    ok(told, f.name + ': the words follow the controls');
    // tapping the picture does the same job as the buttons
    if (TAPS.includes(f.model)) {
      await centre(p, f.name); await drawn(p, f.name); const was = await state(), r = await box.locator('.scene-stage').boundingBox(); await differ(was.s, was.s);
      const spot = await p.evaluate(() => { const F = MskScenes.active; for (let y = .05; y < 1; y += .03) for (let x = .05; x < 1; x += .03) { const act = MskScenes.stage.pick(F.steps[F.at].beat, x, y); if (act && (act.length < 2 || F.state[act[0]] !== act[1])) return [x, y]; } });
      if (!ok(spot, f.name + ' has something to tap')) continue;
      await p.mouse.click(r.x + r.width * spot[0], r.y + r.height * spot[1]);
      ok(JSON.stringify((await state()).s) !== JSON.stringify(was.s), f.name + ': tapping the picture works');
    }
    await box.locator('button', { hasText: 'Reset' }).click(); const back = await state(); const start = tidy(f); ok(Object.keys(start).every(k => JSON.stringify(back.s[k]) === JSON.stringify(start[k])), `${f.name} resets: ${JSON.stringify(back.s)}`);
    await box.locator('.scene-stage').focus(); await p.keyboard.press('ArrowRight'); ok((await state()).az !== 0, f.name + ' turns with the arrow keys');
    if (f.course === 'ks5') { const last = box.locator('.scene-bar button').last(); await last.focus(); const seen = await p.waitForFunction(n => { const s = document.querySelector(`#scene-${n} .scene-stage`).getBoundingClientRect(), q = document.activeElement.getBoundingClientRect(); return s.top > 40 && s.top < 100 && q.top >= s.bottom - 1 && q.bottom <= innerHeight + 1; }, f.name, { timeout: 5000 }).then(() => true, () => false); ok(seen, `${f.name}: the picture stays in view above the last button`); }
    await centre(p, f.name); await drawn(p, f.name); if (await p.evaluate(() => { const F = MskScenes.active; F.t = 0; F.fig.scrollIntoView({ block: 'center', behavior: 'instant' }); return F.playing; })) { await p.evaluate(() => MskScenes.active.play.click()); ok(!(await state()).playing, f.name + ' pauses'); }
  }
  if (part === 1 && !opt.figs && has('ks5')) {
    at = 'a level steps'; const t = 'structure-and-function-of-the-processor', mine = by(t).filter(f => !f.model), a = mine.find(f => f.steps.length > 2), z = mine.find(f => f.no !== a.no); await open(p, t); await centre(p, a.name); await drawn(p, a.name); const box = p.locator('#scene-' + a.name);
    for (let i = 1; i < a.steps.length; i++) await box.locator('button', { hasText: 'Next' }).click(); ok(await box.locator('button', { hasText: 'Next' }).isDisabled() && (await state()).at === a.steps.length - 1, 'Next goes to the end'); ok((await box.locator('li:visible').innerText()).replace(/\s+/g, ' ').includes(a.steps[a.steps.length - 1].text), 'words of the last step');
    const r = await box.locator('.scene-stage').boundingBox(); await p.mouse.move(r.x + 200, r.y + 100); await p.mouse.down(); await p.mouse.move(r.x + 420, r.y + 100, { steps: 4 }); await p.mouse.up(); const v = (await state()).az; ok(v < -10 && v >= -a.turn, 'dragging turns it, and not too far: ' + v);
    await centre(p, z.name); ok(await drawn(p, z.name), `a figure from another lesson (${a.no}, then ${z.no}) opens`); ok(await p.evaluate(() => document.querySelectorAll('.scene-canvas').length) === 1, 'one 3D picture on the page');
    await p.evaluate(() => { const F = MskScenes.active; F.t = 1e3; }); await p.waitForTimeout(1200); ok(!(await state()).playing, 'it stops by itself');
    await p.evaluate(() => MskScenes.stage.gl.dispatchEvent(new Event('webglcontextlost', { cancelable: true }))); ok(await p.evaluate(() => document.querySelectorAll('.is-flat').length > 0 && !document.querySelector('.scene canvas')), 'losing 3D goes back to the pictures');
  }
  // in a low window, such as a phone on its side, a picture can leave its buttons behind; in a taller one it stays until the whole figure has gone
  if (part === 1 && !opt.figs) for (const [, topic, name] of [['ks3', 'computational-thinking', 'k-toast-steps'], ['ks4', 'boolean-logic', 'gate-lab']].filter(q => has(q[0]))) {
    at = name; await p.setViewportSize({ width: 700, height: 500 }); await open(p, topic); await centre(p, name); await drawn(p, name); const was = await state(), off = () => p.waitForFunction(n => { const id = 'scene-' + n, F = MskScenes.active; return !(F && F.fig.id === id) && !MskScenes.figs.find(f => f.fig.id === id).playing; }, name, { timeout: 5000 }).then(() => true, () => false), last = () => p.evaluate(n => { const q = [...document.querySelectorAll(`#scene-${n} .scene-ctl button`)].filter(e => e.offsetWidth).pop(); q.scrollIntoView({ block: 'start', behavior: 'instant' }); scrollBy({ top: 40, behavior: 'instant' }); }, name);
    await last(); ok(await off(), name + ' stops when its picture is off the screen');
    await p.evaluate(n => [...document.querySelectorAll(`#scene-${n} .scene-ctl button`)].filter(e => e.offsetWidth).pop().click(), name); await centre(p, name); ok(await drawn(p, name), name + ' starts again when it is back'); const now = await state();
    ok(JSON.stringify(now.s) !== JSON.stringify(was.s) && await p.evaluate(s => Object.keys(s).every(k => MskScenes.stage.state[k] === s[k]), now.s), name + ' shows what was pressed meanwhile');
    await p.setViewportSize({ width: 700, height: 800 }); await centre(p, name); ok(await drawn(p, name), name + ' starts again in a taller window'); await p.evaluate(n => scrollTo({ top: scrollY + document.getElementById('scene-' + n).getBoundingClientRect().bottom + 10, behavior: 'instant' }), name); ok(await off(), name + ' stops when the page has gone past it');
  }
  if (part === 1 && !opt.figs) for (const [, topic, one, two] of [['ks3', 'using-computers', 'k-camera', 'k-saving'], ['ks4', 'architecture-of-the-cpu', 'cpu-parts', 'cpu-registers']].filter(q => has(q[0]))) {
    at = one; await open(p, topic); await centre(p, one); await drawn(p, one); const box = p.locator('#scene-' + one);
    await box.locator('button', { hasText: 'Next' }).click(); let s = await state(); ok(s.at === 1, 'Next'); ok(await box.locator('li:visible').innerText() !== '', 'words of the step');
    await box.locator('button', { hasText: 'Next' }).click(); await box.locator('button', { hasText: 'Next' }).click(); ok(await box.locator('button', { hasText: 'Next' }).isDisabled(), 'Next stops at the end'); ok(await p.evaluate(() => document.activeElement.textContent) === 'Back', 'focus is not lost');
    await box.locator('button', { hasText: 'Back' }).click(); ok((await state()).at === 2, 'Back');
    const r = await box.locator('.scene-stage').boundingBox(); await p.mouse.move(r.x + 200, r.y + 200); await p.mouse.down(); await p.mouse.move(r.x + 320, r.y + 200, { steps: 4 }); await p.mouse.up(); s = await state(); ok(s.az < -20 && s.az >= -50, 'dragging turns it, and not too far: ' + s.az);
    const y = await p.evaluate(() => scrollY); await p.mouse.wheel(0, 300); ok(await p.waitForFunction(y => scrollY > y, y, { timeout: 10000 }).then(() => true, () => false), 'the wheel scrolls the page');
    await centre(p, two); ok(await drawn(p, two), 'the picture moves to the figure in view'); ok(await p.evaluate(() => document.querySelectorAll('.scene canvas').length) === 1, 'one canvas on the page');
    await p.evaluate(() => { const F = MskScenes.active; F.t = 1e3; }); await p.waitForTimeout(1200); ok(!(await state()).playing, 'it stops by itself'); const t0 = (await state()).t; await p.waitForTimeout(500); ok((await state()).t === t0, 'and stays still');
    await p.evaluate(() => MskScenes.stage.canvas.dispatchEvent(new Event('webglcontextlost', { cancelable: true }))); ok(await p.evaluate(() => document.querySelectorAll('.is-flat').length > 0 && !document.querySelector('.scene canvas')), 'losing 3D goes back to the pictures');
  }
  await p.context().close();
}

if (only.includes('slow')) { // a slow device draws with less detail, never draws a picture twice, and at rest shows every pixel
  await Promise.all([['ks3', 'networks-and-cyber-security', 'k-web-address'], ['ks3', '3d-modelling-and-animation', 'k-more-polygons'], ['ks4', 'searching-and-sorting', 'bubble-sort'], ['ks5', 'algorithms-and-complexity', 'a-bubble-sort'], ['ks5', 'algorithms-and-complexity', 'a-try-sort-race']].filter(q => has(q[0])).map(async ([, t, name]) => {
    const at = 'slow ' + name, p = await page({ viewport: { width: 420, height: 800 }, deviceScaleFactor: 2 }, () => at); await open(p, t); await centre(p, name); ok(await drawn(p, name), at + ': is drawn');
    // every picture takes at least 70 ms, whatever computer runs the test
    await p.evaluate(() => { const S = MskScenes.stage, draw = S.draw, q = window.Q = { all: 0, now: 0, most: 0, size: new Set(), full: [] }; let last = 0; S.draw = (...a) => { const t = performance.now(), w = (S.gl || S.canvas).width, out = draw(...a); while (performance.now() - t < 70); q.all++; q.now++; if (last && w === Math.max(...q.size)) q.full.push(t - last); last = t; q.size.add(w); return out; }; const f = () => { q.most = Math.max(q.most, q.now); q.now = 0; requestAnimationFrame(f); }; requestAnimationFrame(f); });
    const see = () => p.evaluate(() => { const F = MskScenes.active, S = MskScenes.stage; return { css: F.box.getBoundingClientRect().width, now: (S.gl || S.canvas).width, least: Math.min(...Q.size), most: Q.most, all: Q.all, cost: Math.round(Q.full.slice(0, 14).sort((a, b) => a - b)[7] || 0) }; }), controls = !!figs.find(f => f.name === name).model;
    await p.waitForFunction(c => (c ? Q.all > 60 : MskScenes.active.done && !MskScenes.active.playing), controls, { timeout: 60000 }).catch(() => ok(false, at + ': comes to rest'));
    if (!controls) await p.waitForFunction(() => (MskScenes.stage.gl || MskScenes.stage.canvas).width >= MskScenes.active.box.getBoundingClientRect().width * 2 - 2, null, { timeout: 15000 }).catch(() => {});
    const r = await see(), say = at + ' ' + JSON.stringify(r);
    ok(r.most === 1, 'one picture at a time: ' + say); ok(Math.abs(r.least - r.css * (controls ? 1 : .75)) < 2, 'less detail while it moves: ' + say); if (!controls) ok(r.cost > 900 ? r.now > r.least : Math.abs(r.now - r.css * 2) < 3, 'every pixel at rest: ' + say);
    if (!controls) { await p.locator(`#scene-${name} button`, { hasText: 'Replay' }).click(); await p.waitForTimeout(600); ok((await see()).now < r.css, 'less detail again when it plays: ' + at); }
    await p.context().close();
  }));
}
if (only.includes('calm') && has('ks5')) { // with reduced motion a change goes straight to the finished picture
  let at = 'calm a level'; const p = await page({ reducedMotion: 'reduce' }, () => at); await open(p, 'algorithms-and-complexity'); await centre(p, 'a-try-sort-race'); ok(await drawn(p, 'a-try-sort-race'), 'reduced motion draws an A Level figure');
  const same = () => p.evaluate(async () => { const F = MskScenes.active, S = MskScenes.stage, see = () => { const c = document.createElement('canvas'); c.width = 80; c.height = 45; const g = c.getContext('2d'); S.draw(F.steps[0].beat, F.t, true); [...S.canvas.children].forEach(q => g.drawImage(q, 0, 0, 80, 45)); return [...g.getImageData(0, 0, 80, 45).data]; }, a = see(), t = F.t; await new Promise(r => setTimeout(r, 900)); const b = see(); return { still: a.every((v, i) => Math.abs(v - b[i]) < 6) && F.t === t && !F.playing, a }; });
  const one = await same(); ok(one.still, 'nothing moves by itself'); await p.locator('#scene-a-try-sort-race button', { hasText: 'Reversed' }).click(); await p.waitForTimeout(500); const two = await same(); ok(two.still && two.a.some((v, i) => Math.abs(v - one.a[i]) > 40), 'a change goes straight to its result'); await p.context().close();
}
if (only.includes('flat') && has('ks5')) {
  let at = 'flat a level'; const p = await page({}, () => at); await p.addInitScript(() => { const g = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k, ...a) { return /webgl/.test(k) ? null : g.call(this, k, ...a); }; });
  await open(p, 'databases'); await centre(p, 'a-try-query'); await p.waitForFunction(() => MskScenes.dead, null, { timeout: 30000 }).catch(() => {}); ok(await p.evaluate(() => MskScenes.dead && !!document.querySelector('#scene-a-try-query.is-flat')), 'no 3D: A Level pictures instead');
  const box = p.locator('#scene-a-try-query'); await box.locator('button', { hasText: 'Grade ASC' }).click(); ok(/Chloe, Aisha and Ella/.test(await box.locator('.scene-read').innerText()), 'the controls still answer: ' + await box.locator('.scene-read').innerText()); await p.context().close();
  const f = figs.find(f => f.course === 'ks5' && f.steps.length > 3), c = await b.newContext({ javaScriptEnabled: false }), q = await c.newPage(); await q.goto(`${BASE}/ks5/${f.topic}/`); ok(await q.locator(`#scene-${f.name} li:visible`).count() === f.steps.length, 'without scripts every A Level step is listed'); await c.close();
}
if (only.includes('calm')) for (const [, topic, name] of [['ks3', 'introduction-to-python', 'k-score-plus-ten'], ['ks4', 'searching-and-sorting', 'bubble-sort']].filter(q => has(q[0]))) {
  let at = 'calm ' + name; const p = await page({ reducedMotion: 'reduce' }, () => at); await open(p, topic); await centre(p, name); ok(await drawn(p, name), `${name}: reduced motion draws the end of a step`);
  const s = await p.evaluate(async () => { const F = MskScenes.active, a = F.t; await new Promise(r => setTimeout(r, 900)); return { a, b: F.t, d: MskScenes.stage.dur(F.steps[0].beat), p: F.playing }; }); ok(s.a === s.b && s.a === s.d && !s.p, `${name}: nothing moves by itself: ${JSON.stringify(s)}`);
  await p.locator(`#scene-${name} button`, { hasText: 'Play' }).click(); await p.waitForTimeout(700); ok(await p.evaluate(() => MskScenes.active.playing), name + ': Play still plays it'); await p.context().close();
}
if (only.includes('calm') && has('ks3')) { // the same for a change made with the controls
  let at = 'calm k-if-function'; const p = await page({ reducedMotion: 'reduce' }, () => at), name = 'k-if-function'; await open(p, 'spreadsheets'); await centre(p, name); ok(await drawn(p, name), 'reduced motion draws a figure with controls');
  const same = () => p.evaluate(async () => { const F = MskScenes.active, S = MskScenes.stage, see = () => { const c = document.createElement('canvas'); c.width = 80; c.height = 60; const g = c.getContext('2d'); S.draw(F.steps[0].beat, F.t, true); g.drawImage(S.canvas, 0, 0, 80, 60); return [...g.getImageData(0, 0, 80, 60).data]; }, a = see(), t = F.t; await new Promise(r => setTimeout(r, 900)); const b = see(); return { still: a.every((v, i) => Math.abs(v - b[i]) < 6) && F.t === t && !F.playing, a }; });
  const one = await same(); ok(one.still, 'nothing moves by itself'); await p.locator(`#scene-${name} button`, { hasText: 'IF inside IF' }).click(); await p.waitForTimeout(500); const two = await same(); ok(two.still && two.a.some((v, i) => Math.abs(v - one.a[i]) > 40), 'a change goes straight to its result'); await p.context().close();
}
if (only.includes('flat')) for (const [course, topic, name, press, says, steps, pic] of [['ks3', 'introduction-to-python', 'k-data-types', 'str', /Not a string|Not str/, 'k-input', /inint\.webp/], ['ks4/computer-science', 'boolean-logic', 'gate-lab', 'OR', /1 OR 0 = 1/, 'gate-and', /dee\.webp/]].filter(q => has(q[0].slice(0, 3)))) {
  let at = 'flat ' + name; const p = await page({}, () => at); await p.addInitScript(() => { const g = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k, ...a) { return /webgl/.test(k) ? null : g.call(this, k, ...a); }; });
  await open(p, topic); await centre(p, name); await p.waitForFunction(() => MskScenes.dead, null, { timeout: 20000 }).catch(() => {}); ok(await p.evaluate(n => MskScenes.dead && !!document.querySelector(`#scene-${n}.is-flat`), name), 'no 3D: pictures instead');
  const box = p.locator('#scene-' + name); await box.locator('button', { hasText: press }).first().click(); const words = await box.locator('.scene-read').innerText(); ok(says.test(words), 'the controls still answer: ' + words);
  const last = by(topic).find(f => f.name === steps); for (let i = 1; i < last.steps.length; i++) await p.locator(`#scene-${steps} button`, { hasText: 'Next' }).click(); ok(pic.test(await p.locator(`#scene-${steps} img`).getAttribute('src')), 'the steps still change: ' + await p.locator(`#scene-${steps} img`).getAttribute('src')); await p.context().close();
  const all = by(topic).filter(f => f.steps.length > 1), c = await b.newContext({ javaScriptEnabled: false }), q = await c.newPage(); await q.goto(`${BASE}/${course}/${topic}/`); for (const f of all) ok(await q.locator(`#scene-${f.name} li:visible`).count() === f.steps.length, f.name + ': without scripts every step is listed'); await c.close();
}
await b.close(); srv.close();
console.log(bad ? `${bad} of ${n} checks failed` : `3D figures in the browser (${opt.course || 'every course'}, ${only}, part ${part}/${parts}): ${n} checks passed`);
process.exit(bad ? 1 : 0);
