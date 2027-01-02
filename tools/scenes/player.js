// 3D figures on lesson pages: steps, turning, playing and the controls of interactive scenes.
// Every figure is a still picture with its steps written out until this runs, and stays that
// way where 3D is not available.
import { MODELS, mesh } from './models.js';

const calm = window.matchMedia('(prefers-reduced-motion: reduce)');
const figs = [];
let stage = null, busy = false, dead = false, active = null, raf = 0, waiting = 0;
let quality = 0, slow = false, gaps = [], lastFrame = 0, sharp = false, settle = 0;
const paces = []; // the usual time between two pictures at each level of detail
const RATIOS = [2, 1.25, 1, 0.75], MOST = 2.2e6; // drawn pixels for each pixel of the page, and the most pixels to draw at once

const el = (tag, cls, attrs = {}, ...kids) => {
  const e = document.createElement(tag); if (cls) e.className = cls;
  for (const k in attrs) if (attrs[k] != null) e.setAttribute(k, attrs[k]);
  kids.forEach(c => e.append(c)); return e;
};
const ICON = {
  left: '<path d="M4 9a8 5 0 1 1 3 6"/><path d="M3 4v5h5"/>',
  right: '<path d="M20 9a8 5 0 1 0-3 6"/><path d="M21 4v5h-5"/>',
  zoom: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21M7.5 10.5h6M10.5 7.5v6"/>',
  full: '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
};
const icon = n => { const s = el('span', 'scene-ico', { 'aria-hidden': 'true' }); s.innerHTML = '<svg viewBox="0 0 24 24">' + ICON[n] + '</svg>'; return s; };
const button = (cls, label, inside, fn) => { const b = el('button', cls, { type: 'button', 'aria-label': inside ? label : null, title: inside ? label : null }, inside || label); b.addEventListener('click', fn); return b; };

function setup(fig) {
  const F = { fig, no: fig.dataset.scene, at: 0, t: 0, playing: false, done: false, seen: 0, awake: 0, view: { az: 0, el: 0, zoom: 1 }, state: {} };
  F.box = fig.querySelector('.scene-stage'); F.img = F.box.querySelector('img');
  F.items = [...fig.querySelectorAll('.scene-steps > li')];
  F.steps = F.items.map(li => ({ beat: li.dataset.beat, still: li.dataset.still, alt: li.dataset.alt }));
  F.spec = fig.dataset.controls ? JSON.parse(fig.dataset.controls) : null;
  F.model = F.spec && MODELS[F.spec.model];
  fig.classList.add('is-live'); if (F.steps.length === 1) fig.classList.add('is-one');
  F.veil = el('div', 'scene-veil', { 'aria-hidden': 'true' });
  F.note = el('p', 'scene-note', { role: 'status' });
  F.box.append(F.veil, F.note);
  F.box.tabIndex = 0; F.box.setAttribute('role', 'group');
  F.box.setAttribute('aria-label', 'Picture. Arrow keys turn it.');

  const tools = el('div', 'scene-tools');
  F.turners = [button('scene-tool', 'Turn left', icon('left'), () => turn(F, -20, 0)), button('scene-tool', 'Turn right', icon('right'), () => turn(F, 20, 0)),
    button('scene-tool scene-zoom', 'Zoom in or out', icon('zoom'), () => { F.view.zoom = F.view.zoom > 1.7 ? 1 : F.view.zoom + .4; glide(F); })];
  tools.append(...F.turners);
  if (fig.requestFullscreen) tools.append(button('scene-tool', 'Full screen', icon('full'), () => { if (document.fullscreenElement) document.exitFullscreen(); else fig.requestFullscreen().catch(() => {}); }));
  F.box.before(tools);

  const bar = el('div', 'scene-bar');
  F.back = button('scene-btn', 'Back', null, () => go(F, F.at - 1));
  F.next = button('scene-btn scene-next', 'Next', null, () => go(F, F.at + 1));
  F.play = button('scene-btn', 'Pause', null, () => toggle(F));
  F.count = el('span', 'scene-count');
  if (F.steps.length > 1) bar.append(F.back, F.count, F.next);
  bar.append(F.play);
  F.list = fig.querySelector('.scene-steps'); F.list.after(bar);
  if (F.spec) controls(F, bar);
  F.list.setAttribute('aria-live', 'polite');

  // turning by dragging. A press that does not move is a tap on whatever is there
  let from = null;
  F.box.addEventListener('pointerdown', e => { if (e.target.closest('button') || e.button) return; from = { x: e.clientX, y: e.clientY, az: F.view.az, el: F.view.el, moved: false }; });
  F.box.addEventListener('pointermove', e => {
    if (!from || !live(F)) return;
    const dx = e.clientX - from.x, dy = e.clientY - from.y;
    if (!from.moved && Math.hypot(dx, dy) < 6) return;
    if (!from.moved) { from.moved = true; try { F.box.setPointerCapture(e.pointerId); } catch (x) { /* already released */ } }
    F.goal = null; aim(F, from.az - dx * .35, from.el + (e.pointerType === 'touch' ? 0 : dy * .25)); wake(F, 200);
  });
  const up = e => {
    const tap = from && !from.moved; from = null;
    if (!tap || e.type !== 'pointerup' || !live(F) || !F.spec) return;
    const r = F.box.getBoundingClientRect(), act = stage.pick(F.steps[F.at].beat, (e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height);
    if (act) set(F, act[0], act.length > 1 ? act[1] : !F.state[act[0]]);
  };
  F.box.addEventListener('pointerup', up); F.box.addEventListener('pointercancel', up);
  F.box.addEventListener('keydown', e => {
    if (e.target !== F.box) return;
    const k = { ArrowLeft: [-10, 0], ArrowRight: [10, 0], ArrowUp: [0, 6], ArrowDown: [0, -6] }[e.key];
    if (k && live(F)) { e.preventDefault(); turn(F, k[0], k[1]); }
  });
  if (F.spec) new ResizeObserver(() => fig.style.setProperty('--tall', F.box.offsetHeight + 'px')).observe(F.box); // keyboard focus scrolls clear of the picture, which stays in view
  show(F); figs.push(F); return F;
}

const live = F => active === F && stage;
const limit = F => (F.fig.dataset.turn === 'all' ? 1e9 : +F.fig.dataset.turn || 50);
function aim(F, az, e) { const m = limit(F); F.view.az = Math.max(-m, Math.min(m, az)); F.view.el = Math.max(-25, Math.min(40, e)); }
function turn(F, a, e) {
  const g = F.goal || F.view, m = limit(F);
  F.goal = { az: Math.max(-m, Math.min(m, g.az + a)), el: Math.max(-25, Math.min(40, g.el + e)) };
  if (calm.matches) { aim(F, F.goal.az, F.goal.el); F.goal = null; }
  glide(F);
}
function glide(F) { wake(F, 700); }
function wake(F, ms) { F.awake = Math.max(F.awake, performance.now() + ms); if (active !== F) activate(F); loop(); }

// ------------------------------------------------------------------ steps
function show(F) {
  const s = F.steps[F.at];
  F.items.forEach((li, i) => { li.hidden = i !== F.at; });
  F.count.textContent = (F.at + 1) + ' of ' + F.steps.length;
  F.back.disabled = F.at === 0; F.next.disabled = F.at === F.steps.length - 1;
  F.img.src = s.still; F.img.alt = s.alt;
  const n = F.steps[F.at + 1]; if (n && F.seen) new Image().src = n.still;
}
function go(F, i) {
  if (i < 0 || i >= F.steps.length) return;
  const had = document.activeElement;
  F.at = i; F.view = { az: 0, el: 0, zoom: 1 }; F.goal = null; show(F);
  if (had && had.disabled) (had === F.next ? F.back : F.next).focus();
  begin(F); if (active !== F) activate(F);
}
function begin(F) {
  F.t = null; F.done = false; F.playing = !calm.matches; F.seen = 1; label(F); loop();
}
function toggle(F) {
  if (active !== F) { activate(F); return; }
  if (F.playing) F.playing = false;
  else { if (F.done || calm.matches) { F.t = null; F.done = false; F.forced = true; } F.playing = true; }
  label(F); loop();
}
function label(F) { F.play.textContent = F.playing ? 'Pause' : (F.done ? 'Replay' : 'Play'); F.play.hidden = dead; }

// ------------------------------------------------------------------ the one canvas
const lowest = F => (F.spec ? 2 : RATIOS.length - 1); // the words in a picture with controls have to stay readable
function size(F) {
  const r = F.box.getBoundingClientRect(), p = Math.min(window.devicePixelRatio || 1, RATIOS[Math.min(quality, lowest(F))], Math.sqrt(MOST / Math.max(1, r.width * r.height)));
  return [Math.max(160, Math.round(r.width * p)), Math.max(90, Math.round(r.height * p)), r.width];
}
function activate(F) {
  clearTimeout(waiting);
  if (dead || active === F) return;
  if (active) { active.fig.classList.remove('is-drawn'); active.playing = false; label(active); }
  active = F;
  if (stage && stage.no === F.no) attach(F); else work();
}
// One lesson is open at a time. A figure from another lesson closes it and opens its own; the still pictures show meanwhile
async function work() {
  if (busy) return; busy = true;
  while (active && !dead && !(stage && stage.no === active.no)) {
    const note = setTimeout(() => { if (active) active.note.textContent = 'Loading 3D'; }, 500);
    try { if (stage) shut(); stage = await load(active); }
    catch (e) { if (window.console) console.warn('3D is not available here:', e.message); giveUp(); }
    clearTimeout(note); figs.forEach(f => { f.note.textContent = ''; });
  }
  busy = false; if (active && !dead) attach(active);
}
async function load(F) {
  const [w, h, css] = size(F), m = await import(F.fig.dataset.live), s = await m.open(F.no, { w, h, css });
  if (s.ready) await s.ready(F.steps[F.at].beat);
  s.no = F.no; s.canvas.className = 'scene-canvas'; s.canvas.setAttribute('aria-hidden', 'true');
  (s.gl || s.canvas).addEventListener('webglcontextlost', e => { e.preventDefault(); if (stage === s) giveUp(); });
  return s;
}
function shut() { const s = stage; stage = null; s.canvas.remove(); s.close(); }
function attach(F) {
  F.box.insertBefore(stage.canvas, F.veil);
  Object.assign(stage.state, F.state);
  fit(F); begin(F);
}
function giveUp() {
  dead = true; if (stage) { stage.canvas.remove(); stage = null; }
  figs.forEach(f => { f.fig.classList.remove('is-drawn'); f.fig.classList.add('is-flat'); f.note.textContent = ''; label(f); });
}
function dress(F) { sharp = false; stage.resize(...size(F)); if (stage.lighter) stage.lighter(quality > 1); }
function fit(F) { if (live(F)) { dress(F); F.awake = performance.now() + 50; loop(); } }
// a slow device gets fewer pixels and, where the stage can, a simpler finish
function lower(F) { const w = size(F)[0]; do quality++; while (quality < lowest(F) && size(F)[0] === w && !(stage.lighter && quality === 2)); fit(F); }

// at rest there is time for one picture with every pixel, unless a single one takes more than a second
function sharpen() {
  const F = active, best = paces.findIndex(m => m < 1), now = quality; if (!F || !stage || raf || document.hidden || best < 0 || best >= now) return;
  quality = best; dress(F); quality = now; sharp = true; stage.draw(F.steps[F.at].beat, F.t, calm.matches && !F.forced);
}

function loop() { if (!raf && active && stage && !document.hidden) { lastFrame = 0; raf = requestAnimationFrame(tick); } }
function tick(now) {
  raf = 0; const F = active; if (!F || !stage || document.hidden) return;
  const s = F.steps[F.at], dur = stage.dur(s.beat), still = calm.matches && !F.forced;
  const gap = lastFrame ? (now - lastFrame) / 1000 : 0; lastFrame = now; if (sharp) dress(F);
  if (F.t === null) { F.t = still ? dur : stage.start(s.beat); gaps = []; }
  else if (F.playing) F.t += Math.min(gap, .1);
  if (F.goal) { const q = 1 - Math.exp(-10 * Math.min(gap || .016, .1)); aim(F, F.view.az + (F.goal.az - F.view.az) * q, F.view.el + (F.goal.el - F.view.el) * q); if (Math.abs(F.goal.az - F.view.az) < .1 && Math.abs(F.goal.el - F.view.el) < .1) F.goal = null; }
  Object.assign(stage.view, F.view);
  const out = stage.draw(s.beat, F.t, still);
  F.veil.style.backgroundColor = out.colour; F.veil.style.opacity = Math.min(1, out.burst * 1.1).toFixed(3);
  F.fig.classList.add('is-drawn');
  // too slow for this device: draw less, and at the end stop the idle movement
  if (gap && F.playing) { gaps.push(gap); if (gaps.length >= 14) { const m = gaps.sort((a, b) => a - b)[7]; gaps = []; paces[quality] = m; if (m > .055) { if (quality < lowest(F)) lower(F); else slow = m > .12; } } }
  const rest = F.spec ? 40 : slow ? .2 : quality > 1 ? 2 : stage.L * 2;
  if (F.playing && F.t > dur + rest && now > F.awake) { F.playing = false; F.done = true; F.forced = false; label(F); }
  if (F.playing || F.goal || now < F.awake) raf ||= requestAnimationFrame(tick); // changing the detail may have asked for the next picture already
  else { clearTimeout(settle); settle = setTimeout(sharpen, 160); }
}

// ------------------------------------------------------------------ controls of interactive scenes
function controls(F, bar) {
  const wrap = el('div', 'scene-ctl'); F.set = {};
  for (const c of F.spec.controls) {
    if (c.start !== undefined) F.state[c.key] = c.start;
    if (c.type === 'range') {
      const id = F.fig.id + '-' + c.key, inp = el('input', '', { type: 'range', id, min: 0, max: c.values.length - 1, step: 1 }), out = el('output', '', { for: id });
      F.set[c.key] = () => { const i = c.values.indexOf(F.state[c.key]); inp.value = i; out.textContent = c.names[i]; inp.setAttribute('aria-valuetext', c.names[i]); };
      inp.addEventListener('input', () => set(F, c.key, c.values[+inp.value]));
      const g = el('div', 'scene-range', {}, el('label', '', { for: id }, c.label), inp, out); g.style.setProperty('--n', c.values.length); wrap.append(g);
    } else if (c.type === 'choice') {
      const g = el('div', 'scene-choice', { role: 'group', 'aria-label': c.label }), bs = c.values.map((v, i) => button('scene-chip', c.names[i], null, () => set(F, c.key, v)));
      F.set[c.key] = () => bs.forEach((b, i) => b.setAttribute('aria-pressed', String(F.state[c.key] === c.values[i])));
      g.append(el('span', 'scene-lab', { 'aria-hidden': 'true' }, c.label), ...bs); wrap.append(g);
    } else if (c.type === 'switches') {
      const g = el('div', 'scene-choice scene-switches' + (c.cols ? ' scene-cols' : ''), { role: 'group', 'aria-label': c.label }); if (c.cols) { g.style.setProperty('--cols', c.cols); g.dataset.cols = c.cols; }
      const bs = c.keys.map((k, i) => { F.state[k] = c.start[i]; return button('scene-chip', c.names[i], null, () => set(F, k, !F.state[k])); });
      c.keys.forEach((k, i) => { F.set[k] = () => bs[i].setAttribute('aria-pressed', String(!!F.state[k])); });
      delete F.state[c.key]; g.append(el('span', 'scene-lab', { 'aria-hidden': 'true' }, c.label), ...bs); wrap.append(g);
    } else if (c.type === 'keys') { // buttons that each do something once. The model carries it out and clears the key
      const g = el('div', 'scene-choice', { role: 'group', 'aria-label': c.label }); F.state[c.key] = 0; F.set[c.key] = () => {};
      g.append(el('span', 'scene-lab', { 'aria-hidden': 'true' }, c.label), ...c.values.map((v, i) => button('scene-chip', c.names[i], null, () => set(F, c.key, v)))); wrap.append(g);
    } else if (c.type === 'pixels') { // each press moves on to the next colour
      const g = el('div', 'scene-choice scene-pixels', { role: 'group', 'aria-label': c.label });
      const bs = c.start.map((v, i) => { const k = c.key + i; F.state[k] = v; F.set[k] = () => { const q = F.state[k]; bs[i].textContent = c.names[q]; bs[i].dataset.v = q; bs[i].setAttribute('aria-label', 'Pixel ' + (i + 1) + ', ' + c.names[q]); }; return button('scene-chip', '', null, () => set(F, k, 'next')); });
      delete F.state[c.key]; g.append(el('span', 'scene-lab', { 'aria-hidden': 'true' }, c.label), ...bs); wrap.append(g);
    } else if (c.type === 'cables') { // a star has five cables and a switch, a mesh has ten cables
      const g = el('div', 'scene-choice', { role: 'group', 'aria-label': c.label }), lab = el('span', 'scene-lab', { 'aria-hidden': 'true' }), bs = [];
      for (let i = 0; i < 10; i++) { F.state['cut' + i] = false; bs.push(button('scene-chip', '', null, () => set(F, 'cut' + i, !F.state['cut' + i]))); }
      F.state.box = false; const hub = button('scene-chip', 'Switch', null, () => set(F, 'box', !F.state.box));
      F.set[c.key] = () => {
        const star = F.state.net === 'star'; lab.textContent = star ? 'Cut a cable, or break the switch' : 'Cut the cable from';
        bs.forEach((b, i) => { b.hidden = star && i > 4; b.textContent = star ? i + 1 : mesh[i].map(q => q + 1).join(' to '); b.setAttribute('aria-label', 'Cable ' + b.textContent); b.setAttribute('aria-pressed', String(!!F.state['cut' + i])); });
        hub.hidden = !star; hub.setAttribute('aria-pressed', String(!!F.state.box));
      };
      delete F.state[c.key]; g.append(lab, ...bs, hub); wrap.append(g);
    } else if (c.type === 'text') {
      const id = F.fig.id + '-' + c.key, inp = el('input', '', { type: 'text', id, maxlength: c.max || 1, autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false' });
      F.set[c.key] = () => { if (document.activeElement !== inp) inp.value = F.state[c.key]; };
      if (!(c.max > 4)) inp.addEventListener('focus', () => inp.select()); // a single character is replaced, a message is edited
      inp.addEventListener('input', () => { if (inp.value) set(F, c.key, inp.value); });
      inp.addEventListener('blur', () => { inp.value = F.state[c.key]; });
      wrap.append(el('div', 'scene-text' + (c.max > 4 ? ' is-long' : ''), {}, el('label', '', { for: id }, c.label), inp));
    } else if (c.type === 'press') {
      const b = button('scene-btn scene-next', c.label, null, () => set(F, c.key, F.state[c.key] + 1));
      F.set[c.key] = () => {}; F.press = b; wrap.append(b);
    }
  }
  // a control that only matters for one setting of another one stays hidden until then
  F.spec.controls.forEach((c, i) => { if (!c.when) return; const e = wrap.children[i], was = F.set[c.key]; F.set[c.key] = () => { was(); e.hidden = F.state[c.when[0]] !== c.when[1]; }; });
  F.first = { ...F.state };
  F.read = el('p', 'scene-read', { role: 'status' });
  const reset = button('scene-btn', 'Reset', null, () => { F.state = { ...F.first }; F.view = { az: 0, el: 0, zoom: 1 }; push(F); });
  bar.append(reset); bar.before(wrap, F.read);
  push(F, true);
}
function set(F, key, v) { F.state[key] = v === 'next' ? F.state[key] + 1 : v; push(F); }
function push(F, quiet) {
  if (F.model.tidy) F.model.tidy(F.state);
  for (const k in F.set) F.set[k]();
  const r = F.model.read(F.state);
  F.read.textContent = ''; [].concat(r.text).forEach(t => F.read.append(el('span', '', {}, t)));
  if (F.press) F.press.disabled = !!r.end;
  if (quiet) return;
  if (active !== F) { activate(F); return; }
  if (stage) { Object.assign(stage.state, F.state); if (!calm.matches && !F.playing) { F.playing = true; F.done = false; F.t = Math.max(F.t || 0, stage.dur(F.steps[F.at].beat)); label(F); } else if (F.t !== null) F.t = Math.min(F.t, stage.dur(F.steps[F.at].beat) + 1); wake(F, 1500); }
}

// ------------------------------------------------------------------ start
const all = [...document.querySelectorAll('figure.scene')].map(setup);
if (all.length) {
  let gl = false; try { gl = !!window.WebGL2RenderingContext; } catch (e) { /* no 3D */ }
  if (!gl) giveUp();
  const ratio = new Map(), saver = navigator.connection && navigator.connection.saveData;
  const io = new IntersectionObserver(es => {
    es.forEach(e => ratio.set(e.target, e.isIntersecting ? e.intersectionRatio : 0));
    if (active && !ratio.get(active.box) && !document.fullscreenElement) { active.playing = false; active.fig.classList.remove('is-drawn'); label(active); active = null; }
    if (saver || dead) return;
    const best = all.map(F => [ratio.get(F.box) || 0, F]).sort((a, b) => b[0] - a[0])[0];
    if (best[0] < .6 || best[1] === active || active && (ratio.get(active.box) || 0) >= .5) return;
    // opening another lesson takes a moment, so it waits until the page has stopped at this figure
    const F = best[1]; clearTimeout(waiting);
    if (busy || stage && stage.no !== F.no) waiting = setTimeout(() => { if ((ratio.get(F.box) || 0) >= .6) activate(F); }, 400); else activate(F);
  }, { threshold: [0, .25, .5, .6, .8, 1] });
  all.forEach(F => { io.observe(F.box); label(F); if (saver) F.play.textContent = 'Play'; });
  new ResizeObserver(() => { if (active) fit(active); }).observe(all[0].box);
  document.addEventListener('fullscreenchange', () => setTimeout(() => { if (active) fit(active); }, 60));
  window.addEventListener('resize', () => { if (active) fit(active); });
  document.addEventListener('visibilitychange', loop);
}
window.MskScenes = { figs, get stage() { return stage; }, get active() { return active; }, get dead() { return dead; }, get ready() { return !!stage; } };
