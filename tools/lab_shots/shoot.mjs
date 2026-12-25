// Takes the Coding Lab's Scratch pictures in the real Scratch editor.
//
//   node tools/lab_shots/shoot.mjs plan.json out/ --gui=DIST --assets=DIR [--only=text] [--jobs=4]
//
// plan.json comes from tools/lab_shots/make.py, which is the command to run.
// The editor is the official one, from the npm package @scratch/scratch-gui.
import { createRequire } from "module"; import fs from "fs"; import http from "http"; import path from "path";
const require = createRequire(import.meta.url), { chromium } = require("playwright");
const opt = Object.fromEntries(process.argv.filter((a) => a.startsWith("--")).map((a) => a.slice(2).split("=")));
const [planFile, OUT] = process.argv.slice(2).filter((a) => !a.startsWith("--"));
const DIST = opt.gui, ASSETS = opt.assets, SCALE = Number(opt.scale || 2);
let jobs = JSON.parse(fs.readFileSync(planFile, "utf8")).filter((j) => !opt.only || j.file.includes(opt.only));
const PAGE = `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Scratch</title><style>html,body,.app{width:100%;height:100%;margin:0;min-width:1024px;min-height:640px}*{box-sizing:border-box}
#marks{position:fixed;inset:0;z-index:99999;pointer-events:none;width:100%;height:100%}*{animation-duration:0s!important;transition:none!important}</style></head><body><div class="app" id="app"></div><script src="/scratch-gui-standalone.js"></script><script>
const el=document.getElementById("app");GUI.setAppElement(el);window.state=new GUI.EditorState({locale:"en"});window.root=GUI.createStandaloneRoot(state,el);root.render({canEditTitle:true,backpackVisible:false,canSave:false,showComingSoon:false});window.vm=state.store.getState().scratchGui.vm;</script></body></html>`;
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg", ".gif": "image/gif", ".wav": "audio/wav", ".mp3": "audio/mpeg" };
const send = (r, f) => { r.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r); };
const server = http.createServer((q, r) => {
  const p = decodeURIComponent(q.url.split("?")[0]);
  if (p === "/") { r.writeHead(200, { "Content-Type": "text/html" }); return r.end(PAGE); }
  const f = path.join(DIST, p); if (!f.startsWith(DIST) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } send(r, f);
});
await new Promise((r) => server.listen(0, "127.0.0.1", r)); const BASE = "http://127.0.0.1:" + server.address().port;

// ------------------------------------------------------- inside the editor
const inPage = () => {
  const L = window.lab = {};
  const rafs = (n) => new Promise((r) => { const f = () => (n-- > 0 ? requestAnimationFrame(f) : r()); f(); });
  L.rafs = rafs;
  L.comp = () => {
    const el = document.querySelector("[class*=blocks_blocks]"); const key = Object.keys(el).find((k) => k.startsWith("__reactFiber"));
    let f = el[key]; while (f && !(f.stateNode && f.stateNode.workspace)) f = f.return; return f.stateNode;
  };
  L.ws = () => L.comp().workspace;
  L.load = async (project, assets) => {
    const st = vm.runtime.storage; const types = { svg: st.AssetType.ImageVector, png: st.AssetType.ImageBitmap, jpg: st.AssetType.ImageBitmap, wav: st.AssetType.Sound, mp3: st.AssetType.Sound };
    for (const a of assets) { const [id, ext] = a.name.split("."); const s = atob(a.data), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); st.builtinHelper._store(types[ext], ext, u, id); }
    vm.stopAll(); await vm.loadProject(JSON.stringify(project)); await rafs(4);
  };
  L.sprite = async (name) => {
    const t = vm.runtime.targets.find((x) => x.isOriginal && (x.isStage ? "Stage" : x.getName()) === name); if (!t) throw new Error("no sprite " + name);
    vm.setEditingTarget(t.id); await rafs(4);
  };
  // the script area at a scale, with the blocks at the top left
  L.scale = async (s, dx, dy) => {
    const w = L.ws(); w.setScale(s); const b = w.getBlocksBoundingBox();
    if (b && b.right > b.left) w.scroll(-(b.left * s) + (dx || 26), -(b.top * s) + (dy || 26)); await rafs(2);
  };
  // a drawer of the palette: its heading at the top, or lower if that is what it
  // takes to have the block in view. The palette glides when a drawer is chosen,
  // so the glide is stopped and the palette put exactly where it should be.
  L.drawer = async (name, op, at) => {
    const w = L.ws(), tb = w.getToolbox(), fl = w.getFlyout(), fw = fl.getWorkspace(), area = document.querySelector(".blocklyFlyout").getBoundingClientRect();
    const by = async (dy) => { fl.scrollTarget = null; fw.scroll(fw.scrollX, fw.scrollY - dy); await rafs(3); };
    tb.selectCategoryByName(name); await rafs(2); fl.scrollTarget = null; await rafs(2);
    const label = [...document.querySelectorAll(".blocklyFlyoutLabel")].find((x) => x.textContent.trim() === name); if (!label) throw new Error("no heading " + name);
    await by(label.getBoundingClientRect().top - area.top - 6);
    if (op && !op.startsWith("button:")) {
      const b = fw.getTopBlocks(true).find((x) => x.type === op); if (!b) throw new Error("no " + op + " in the palette");
      const top = pathOf(b).getBoundingClientRect().top - area.top, room = at || 300; if (top > room) await by(top - room);
    }
    document.querySelectorAll(".blocklyToolboxCategory").forEach((x) => x.classList.toggle("blocklyToolboxSelected", x.textContent.trim() === name));
  };
  const box = (r) => ({ x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom });
  const pathOf = (b) => b.pathObject.svgPath || b.getSvgRoot().querySelector(".blocklyPath");
  L.paletteBox = (op, name) => {
    const fw = L.ws().getFlyout().getWorkspace();
    const b = fw.getTopBlocks(true).find((x) => x.type === op && (!name || x.getField("VARIABLE") && x.getField("VARIABLE").getText() === name)); if (!b) throw new Error("no " + op + " in the palette");
    const r = pathOf(b).getBoundingClientRect(), v = document.querySelector(".blocklyFlyout").getBoundingClientRect(); const o = box(r);
    if (o.r > v.right) { o.w -= o.r - v.right + 4; o.r = v.right - 4; } return o;
  };
  L.buttonBox = (text) => { const g = [...document.querySelectorAll(".blocklyFlyoutButton")].find((x) => x.textContent.includes(text)); if (!g) throw new Error("no button " + text); return box(g.getBoundingClientRect()); };
  L.categoryBox = (name) => { const el = [...document.querySelectorAll(".blocklyToolboxCategory")].find((x) => x.textContent.trim() === name); const r = box(el.getBoundingClientRect()); return r; };
  // a block with everything it holds, but not the blocks below it
  const whole = (b) => {
    let o = box(pathOf(b).getBoundingClientRect());
    b.inputList.forEach((i) => { let k = i.connection && i.connection.targetBlock(); while (k) { const c = whole(k); const r = Math.max(o.r, c.r), bt = Math.max(o.b, c.b); o = { x: o.x, y: o.y, r, b: bt, w: r - o.x, h: bt - o.y }; k = k.getNextBlock(); } });
    return o;
  };
  L.blockBox = (id, slot) => {
    const b = L.ws().getBlockById(id); if (!b) throw new Error("no block " + id); if (!slot) return whole(b);
    const inp = b.getInput(slot); const t = inp && inp.connection && inp.connection.targetBlock(); if (t) return box(pathOf(t).getBoundingClientRect());
    const f = b.getField(slot); if (f) return box(f.getSvgRoot().getBoundingClientRect()); if (inp && inp.connection) { const o = inp.getOutlinePath && 0; }
    return box(pathOf(b).getBoundingClientRect());
  };
  L.allBox = () => { const bs = L.ws().getTopBlocks(false).map((b) => box(b.getSvgRoot().getBoundingClientRect())); return bs.length ? { x: Math.min(...bs.map((b) => b.x)), y: Math.min(...bs.map((b) => b.y)), r: Math.max(...bs.map((b) => b.r)), b: Math.max(...bs.map((b) => b.b)) } : null; };
  // ------------------------------------------------- rings, numbers, arrows
  const NS = "http://www.w3.org/2000/svg", RED = "#D1002C";
  const svg = () => { let s = document.getElementById("marks"); if (!s) { s = document.createElementNS(NS, "svg"); s.id = "marks"; document.body.append(s); } return s; };
  const add = (tag, at, text) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (text != null) e.textContent = text; svg().append(e); return e; };
  L.clear = () => { const s = document.getElementById("marks"); if (s) s.remove(); };
  L.ring = (b, pad = 5, rad = 9) => { const at = { x: b.x - pad, y: b.y - pad, width: b.w + pad * 2, height: b.h + pad * 2, rx: rad, fill: "none" }; add("rect", { ...at, stroke: "#fff", "stroke-width": 7 }); add("rect", { ...at, stroke: RED, "stroke-width": 3.5 }); };
  L.badge = (x, y, n) => { add("circle", { cx: x, cy: y, r: 13, fill: "#fff" }); add("circle", { cx: x, cy: y, r: 11, fill: RED }); add("text", { x, y: y + 5, "text-anchor": "middle", fill: "#fff", "font-size": 14.5, "font-weight": 800, "font-family": "Arial, Helvetica, sans-serif" }, n); };
  L.arrow = (x1, y1, x2, y2) => {
    const dx = Math.max(26, Math.abs(x2 - x1) * 0.45), d = `M${x1} ${y1} C${x1 + dx} ${y1} ${x2 - dx} ${y2} ${x2 - 7} ${y2}`; const head = `M${x2} ${y2} l-13 -8 l0 16 z`;
    add("path", { d, fill: "none", stroke: "#fff", "stroke-width": 8, "stroke-linecap": "round" }); add("path", { d: head, fill: "#fff", stroke: "#fff", "stroke-width": 5, "stroke-linejoin": "round" });
    add("path", { d, fill: "none", stroke: RED, "stroke-width": 3.5, "stroke-linecap": "round" }); add("path", { d: head, fill: RED });
  };
  L.hide = (b, wide) => { const p = wide ? 1 : 2; add("rect", { x: b.x - p, y: b.y - p, width: b.w + p * 2, height: b.h + p * 2, rx: wide ? 6 : Math.min(15, b.h / 2 + p), fill: "#fff", stroke: RED, "stroke-width": 2.5, "stroke-dasharray": "5 3" }); add("text", { x: b.x + b.w / 2, y: b.y + b.h / 2 + 6, "text-anchor": "middle", fill: RED, "font-size": 17, "font-weight": 800, "font-family": "Arial, Helvetica, sans-serif" }, "?"); };
  L.stage = () => box(document.querySelector("[class*=stage_stage_]:not([class*=wrapper])").getBoundingClientRect());
};

const b64 = {}; const asset = (n) => b64[n] || (b64[n] = { name: n, data: fs.readFileSync(path.join(ASSETS, n)).toString("base64") });
const save = async (p, file, clip, scale) => { const f = path.join(OUT, file + ".png"); fs.mkdirSync(path.dirname(f), { recursive: true }); clip = { x: Math.max(0, Math.floor(clip.x)), y: Math.max(0, Math.floor(clip.y)), width: Math.ceil(clip.width), height: Math.ceil(clip.height) }; await p.screenshot({ path: f, clip }); };

const kinds = {
  // the palette on the left and the script on the right, with what is new ringed
  async code(p, j) {
    const clip = await p.evaluate(async (j) => {
      const L = lab; L.clear(); await L.scale(j.scale || 0.675);
      if (j.drawer) await L.drawer(j.drawer, j.palette, j.room);
      let n = 1; const all = L.allBox(); let right = 640, bottom = 330;
      if (j.drawer && j.mark !== false) { const c = L.categoryBox(j.drawer); bottom = Math.max(bottom, c.b + 14); const cb = { ...c, x: c.x + 5, y: c.y + 3, w: c.w - 10, h: c.h - 5 }; L.ring(cb, 0, 8); L.badge(c.x + 13, c.y + 7, n++); }
      let from = null; if (j.palette && j.mark !== false) { const b = j.palette.startsWith("button:") ? L.buttonBox(j.palette.slice(7)) : L.paletteBox(j.palette, j.paletteName); L.ring(b, 3); from = b; bottom = Math.max(bottom, b.b + 22); }
      (j.gaps || []).forEach((g) => L.hide(L.blockBox(g.id, g.slot), !g.slot));
      const rings = (j.rings || []).map((r) => L.blockBox(r.id, r.slot)); rings.forEach((b) => L.ring(b, 3));
      if (from && rings.length) { const t = rings[0]; L.arrow(from.r + 6, from.y + from.h / 2, t.x - 7, Math.min(t.y + t.h / 2, t.y + 17)); }
      if (from) L.badge(from.x + 1, from.y - 1, n++); rings.forEach((b) => L.badge(b.r + 2, b.y - 1, n++));
      if (all) { right = Math.max(right, all.r + 34); bottom = Math.max(bottom, all.b + 24); }
      const area = document.querySelector("[class*=blocks_blocks]").getBoundingClientRect(); await L.rafs(2);
      return { x: 0, y: area.top, width: Math.min(right, area.right), height: Math.min(bottom, area.bottom) - area.top };
    }, j); await save(p, j.file, clip);
  },
  // only the scripts, for an example or a hint
  async blocks(p, j) {
    const clip = await p.evaluate(async (j) => {
      const L = lab; L.clear(); await L.scale(j.scale || 0.675, 40, 40); (j.gaps || []).forEach((g) => L.hide(L.blockBox(g.id, g.slot), !g.slot));
      (j.rings || []).forEach((r) => L.ring(L.blockBox(r.id, r.slot), 3)); const a = L.allBox(), area = document.querySelector("[class*=blocks_blocks]").getBoundingClientRect(); await L.rafs(2);
      const x = Math.max(a.x - 22, L.ws().getFlyout().getClientRect ? document.querySelector(".blocklyFlyout").getBoundingClientRect().right + 8 : 0); return { x, y: a.y - 20, width: Math.max(j.width || 330, a.r - x + 22), height: Math.min(area.bottom, a.b + 20) - (a.y - 20) };
    }, j); await save(p, j.file, clip);
  },
};

// ------------------------------------------------------- the rest of Scratch
const UI = {
  flag: "[class*=green-flag_green-flag]", stop: "[class*=stop-all_stop-all]", "sprite-button": "[class*=sprite-selector_add-button]", "backdrop-button": "[class*=stage-selector_add-button]",
  "extension-button": "[class*=gui_extension-button-container]", stage: "[class*=stage-wrapper_stage-canvas-wrapper]", sprites: "[class*=sprite-selector_items-wrapper]", drawers: ".blocklyToolbox", palette: ".blocklyFlyout",
};
const rect = (p, sel) => p.evaluate((q) => { const e = document.querySelector(q); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom }; }, sel);
const ringAt = (p, b, n, pad = 5, rad = 10, where = "tl") => p.evaluate(([b, n, pad, rad, w]) => { lab.ring(b, pad, rad); if (n) lab.badge(w === "tr" ? b.r + 2 : b.x - 1, b.y - 1, n); }, [b, n, pad, rad, where]);

kinds.ui = async (p, j) => {
  await p.setViewportSize({ width: 1280, height: 720 }); await p.evaluate(async (d) => { lab.clear(); await lab.scale(0.675); if (d) await lab.drawer(d); }, j.drawer || "Motion");
  const names = [].concat(j.show); let n = 1;
  for (const name of names) {
    if (name === "script") { const a = await p.evaluate(() => { const b = lab.allBox() || { x: 340, y: 120, r: 620, b: 300 }; return { ...b, w: b.r - b.x, h: b.b - b.y }; }); await ringAt(p, a, names.length > 1 ? n++ : 0, 8); continue; }
    const b = await rect(p, UI[name]); if (!b) throw new Error("no part " + name); await ringAt(p, b, names.length > 1 ? n++ : 0, j.pad == null ? 5 : j.pad);
  }
  const c = { whole: { x: 0, y: 0, width: 1280, height: 720 }, stage: { x: 783, y: 50, width: 497, height: 408 }, right: { x: 783, y: 50, width: 497, height: 670 }, sprites: { x: 783, y: 456, width: 497, height: 264 }, left: { x: 0, y: 440, width: 640, height: 280 } }[j.crop || "whole"];
  await save(p, j.file, c); await p.setViewportSize({ width: 1280, height: 900 });
};

// the library of sprites, backdrops, sounds or extensions, with one of them ringed
kinds.library = async (p, j) => {
  await p.setViewportSize({ width: 1280, height: 720 }); await p.evaluate((w) => { lab.clear(); state.store.dispatch(GUI["open" + w + "Library"]()); }, { sprite: "Sprite", backdrop: "Backdrop", costume: "Costume", sound: "Sound", extension: "Extension" }[j.library]);
  await p.waitForSelector("[class*=library-item_library-item]", { timeout: 15000 });
  const box = p.locator("[class*=filter_filter-input]").first(); if (j.library !== "extension") { await box.click(); await box.pressSequentially(j.search); }
  await p.waitForTimeout(700); await p.mouse.move(1270, 700);
  const card = await p.evaluate((name) => { const e = [...document.querySelectorAll("[class*=library-item_library-item]")].filter((x) => { const t = x.querySelector("[class*=library-item_library-item-name], [class*=library-item_featured-text], span"); return t && t.textContent.trim() === name; })[0]; if (!e) return null; e.scrollIntoView({ block: "nearest" }); const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom }; }, j.pick);
  if (!card) throw new Error("no " + j.pick + " in the library");
  let n = 0; if (j.library !== "extension") { const f = await rect(p, "[class*=filter_filter]"); await ringAt(p, f, ++n, 4, 20, "tr"); }
  await ringAt(p, card, n ? ++n : 0, 3, 10, "tr"); await p.waitForTimeout(150);
  await save(p, j.file, { x: 0, y: 0, width: Math.max(620, Math.min(1280, card.r + 40)), height: Math.min(720, card.b + 26) });
  await p.evaluate((w) => { lab.clear(); state.store.dispatch(GUI["close" + w + "Library"]()); }, { sprite: "Sprite", backdrop: "Backdrop", costume: "Costume", sound: "Sound", extension: "Extension" }[j.library]);
  await p.waitForTimeout(200); await p.setViewportSize({ width: 1280, height: 900 });
};

// the window that asks for a new variable's or message's name
kinds.dialog = async (p, j) => {
  await p.setViewportSize({ width: 1280, height: 720 }); await p.evaluate(async () => { lab.clear(); await lab.drawer("Variables"); }); await p.locator(".blocklyFlyoutButton", { hasText: "Make a Variable" }).first().click({ force: true });
  await p.waitForSelector("[class*=prompt_body]"); await p.keyboard.type(j.name); await p.waitForTimeout(200);
  const f = await rect(p, "[class*=prompt_variable-name-text-input]"), ok = await rect(p, "[class*=prompt_ok-button]"), m = await p.evaluate(() => { const r = document.querySelector("[class*=prompt_body]").parentElement.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom }; });
  await ringAt(p, f, 1, 3); await ringAt(p, ok, 2, 3); await save(p, j.file, { x: m.x - 20, y: m.y - 20, width: m.w + 40, height: m.h + 40 });
  await p.evaluate(() => lab.clear()); await p.keyboard.press("Escape"); await p.waitForTimeout(150); await p.setViewportSize({ width: 1280, height: 900 });
};

// ---------------------------------------------------- the stage, while it runs
// Scratch's clock is held and moved on by hand, so a picture taken 2.5 seconds
// in is always the same picture.
const hold = (p) => p.evaluate(() => {
  const rt = vm.runtime; clearInterval(rt._steppingInterval); rt._steppingInterval = null; lab.real = lab.real || Date.now.bind(Date); let now = 1.7e12; Date.now = () => (now += 0.02);
  lab.step = (n) => { for (let i = 0; i < n; i++) { rt._step(); now += 1000 / 30; } }; lab.t0 = rt.currentStepTime; rt.currentStepTime = 1000 / 30; let seed = 7; lab.rand = lab.rand || Math.random; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  const snd = rt._primitives.sound_playuntildone; lab.snd = lab.snd || snd; rt._primitives.sound_playuntildone = (a, u) => { const s = u.stackFrame; if (s.end == null) { const list = u.target.sprite.sounds, k = list.find((x) => x.name === a.SOUND_MENU) || list[0]; s.end = now + (k && k.rate ? (1000 * k.sampleCount) / k.rate : 500); } if (now < s.end) u.yield(); };
});
const release = (p) => p.evaluate(() => { const rt = vm.runtime; vm.stopAll(); Date.now = lab.real; Math.random = lab.rand; rt._primitives.sound_playuntildone = lab.snd; rt.currentStepTime = lab.t0; vm.start(); });
const HAND = '<path d="M0 0 L0 21 L5.2 16.4 L8.6 24 L12.4 22.3 L9 14.8 L16 14.4 Z" fill="#fff" stroke="#111" stroke-width="1.8" stroke-linejoin="round"/>';
async function play(p, j, each) {
  // events: [seconds, "flag"], [s, "click", sprite], [s, "key", key, seconds held], [s, "answer", text], [s, "mouse", x, y]
  await p.setViewportSize({ width: 1280, height: 720 }); await p.evaluate(() => lab.clear()); await hold(p); const st = await rect(p, UI.stage), FPS = 10, evs = (j.events || [[0, "flag"]]).map((e) => [...e]);
  const hands = []; const keysUp = []; let answer = null; const frames = Math.round(j.seconds * FPS);
  for (let i = 0; i <= frames; i++) {
    const t = i / FPS;
    for (const e of evs.filter((e) => !e.done && e[0] <= t + 1e-6)) {
      e.done = true;
      if (e[1] === "flag") await p.evaluate(() => vm.greenFlag());
      if (e[1] === "click") { const at = await p.evaluate((n) => { const g = vm.runtime.targets.find((x) => x.isOriginal && x.getName() === n); vm.runtime.startHats("event_whenthisspriteclicked", null, g); return [g.x, g.y]; }, e[2]); hands.push({ x: at[0], y: at[1], till: t + 0.45 }); }
      if (e[1] === "key") { await p.evaluate((k) => vm.postIOData("keyboard", { key: k, isDown: true }), e[2]); keysUp.push([t + (e[3] || 0.1), e[2]]); }
      if (e[1] === "answer") answer = { text: e[2], from: t };
      if (e[1] === "mouse") { await p.evaluate(([x, y]) => vm.postIOData("mouse", { x: x + 240, y: 180 - y, canvasWidth: 480, canvasHeight: 360 }), [e[2], e[3]]); }
    }
    for (const k of keysUp.filter((k) => !k.done && k[0] <= t + 1e-6)) { k.done = true; await p.evaluate((x) => vm.postIOData("keyboard", { key: x, isDown: false }), k[1]); }
    if (answer) {
      const box = p.locator("[class*=question_question-input] input"); const n = Math.min(answer.text.length, Math.round((t - answer.from) * 9)); await box.fill(answer.text.slice(0, n));
      if (t - answer.from > answer.text.length / 9 + 0.5) { await box.press("Enter"); answer = null; }
    }
    await p.evaluate(() => lab.step(3));
    const held = keysUp.filter((k) => !k.done).map((k) => k[1]);
    await p.evaluate(([s, hs, ks, hand]) => {
      lab.clear(); const NS = "http://www.w3.org/2000/svg"; if (!hs.length && !ks.length) return; const m = document.createElementNS(NS, "svg"); m.id = "marks"; document.body.append(m);
      const g = (x, y, inner) => { const e = document.createElementNS(NS, "g"); e.setAttribute("transform", `translate(${x} ${y})`); e.innerHTML = inner; m.append(e); };
      hs.forEach((h) => g(s.x + (h.x + 240) * s.w / 480, s.y + (180 - h.y) * s.h / 360, '<circle r="17" fill="none" stroke="#fff" stroke-width="6"/><circle r="17" fill="none" stroke="#D1002C" stroke-width="3"/><g transform="scale(1.25)">' + hand + "</g>"));
      const names = { ArrowRight: "\u2192", ArrowLeft: "\u2190", ArrowUp: "\u2191", ArrowDown: "\u2193", " ": "space" };
      ks.forEach((k, i) => { const w = k === " " ? 74 : 38; g(s.x + s.w - 14 - w - i * 46, s.b - 52, `<rect width="${w}" height="38" rx="8" fill="#0F2026"/><rect x="2.5" y="2" width="${w - 5}" height="30" rx="6" fill="#fff"/><text x="${w / 2}" y="24" text-anchor="middle" font-size="19" font-weight="800" fill="#0F2026" font-family="Arial, Helvetica, sans-serif">${names[k] || k}</text>`); });
    }, [st, hands.filter((h) => h.till > t), held, HAND]);
    await p.evaluate(() => lab.rafs(1)); if (await each(i, t, st) === false) break;
  }
  await p.evaluate(() => lab.clear()); await release(p); await p.setViewportSize({ width: 1280, height: 900 });
}
const inner = (s) => ({ x: s.x, y: s.y, width: s.w, height: s.h });
kinds.stage = async (p, j) => { const last = Math.round(j.seconds * 10); await play(p, j, async (i, t, s) => { if (i === last) await save(p, j.file, inner(s)); }); };
kinds.anim = async (p, j) => { let n = 0; await play(p, j, async (i, t, s) => { await save(p, `${j.file}.frames/${String(n++).padStart(3, "0")}`, inner(s)); }); };

async function open(browser) {
  const c = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: SCALE });
  await c.route((u) => !u.href.startsWith(BASE) && !/^(data|blob):/.test(u.href), (r) => {
    const m = /asset\/([0-9a-f]{32}\.\w+)/.exec(r.request().url()); if (m && fs.existsSync(path.join(ASSETS, m[1]))) return r.fulfill({ path: path.join(ASSETS, m[1]), contentType: TYPES[path.extname(m[1])], headers: { "access-control-allow-origin": "*" } }); r.abort();
  });
  const p = await c.newPage(); p.on("pageerror", (e) => console.log("ERROR", e.message.slice(0, 300)));
  await p.goto(BASE + "/"); await p.waitForSelector(".blocklyFlyout", { timeout: 60000 }); await p.waitForTimeout(1200); await p.evaluate(inPage); await p.evaluate(() => document.fonts.ready); return p;
}
const b = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
let bad = 0, done = 0; const t0 = Date.now();
await Promise.all(Array.from({ length: Math.min(Number(opt.jobs || 4), jobs.length) }, async () => {
  let p = await open(b);
  while (jobs.length) {
    const j = jobs.shift();
    try { await p.evaluate(([pr, as]) => lab.load(pr, as), [j.project, j.assets.map(asset)]); await p.evaluate((s) => lab.sprite(s), j.sprite); await kinds[j.kind](p, j); done++; }
    catch (e) { bad++; console.log("FAILED", j.file, e.message.slice(0, 400)); await p.context().close(); p = await open(b); }
  }
}));
await b.close(); server.close(); console.log(`${done} pictures in ${Math.round((Date.now() - t0) / 1000)} s${bad ? ", " + bad + " failed" : ""}`); process.exit(bad ? 1 : 0);
