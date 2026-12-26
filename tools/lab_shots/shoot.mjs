// Takes the Coding Lab's Scratch pictures in the real Scratch editor.
//
//   node tools/lab_shots/shoot.mjs plan.json out/ --gui=DIST --assets=DIR [--only=text] [--jobs=4]
//
// plan.json comes from tools/lab_shots/make.py, which is the command to run. Each
// job is one picture: the project to open, the kind of picture, and what to ring.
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
  // blocks that sit one under the other share a ring
  L.join = (bs) => bs.sort((a, b) => a.y - b.y).reduce((o, b) => { const a = o[o.length - 1]; if (a && Math.abs(b.y - a.b) < 8 && Math.abs(b.x - a.x) < 3) { a.r = Math.max(a.r, b.r); a.b = b.b; a.w = a.r - a.x; a.h = a.b - a.y; } else o.push({ ...b }); return o; }, []);
  // ------------------------------------------------- rings, numbers, arrows
  const NS = "http://www.w3.org/2000/svg", RED = "#D1002C";
  const svg = () => { let s = document.getElementById("marks"); if (!s) { s = document.createElementNS(NS, "svg"); s.id = "marks"; document.body.append(s); } return s; };
  const add = (tag, at, text) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (text != null) e.textContent = text; svg().append(e); return e; };
  L.clear = () => { const s = document.getElementById("marks"); if (s) s.remove(); L.ghost(true); };
  // the faint sprite in the corner of the workspace, which a wide block would run under
  L.ghost = (on) => { const g = document.querySelector("[class*=gui_watermark]"); if (g) g.style.visibility = on ? "" : "hidden"; };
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
  // the palette on the left and the script on the right: 1 the colour, 2 the block, 3 where it goes
  async new(p, j) {
    const clip = await p.evaluate(async (j) => {
      const L = lab; L.clear(); await L.scale(0.675); await L.drawer(j.drawer, j.ops[0][0]);
      const all = L.allBox(), c = L.categoryBox(j.drawer), bs = j.ops.map(([op, name]) => op.startsWith("button:") ? L.buttonBox(op.slice(7)) : L.paletteBox(op, name)), b = bs[0]; let right = 540, bottom = Math.max(330, c.b + 14, ...bs.map((x) => x.b + 22));
      L.ring({ ...c, x: c.x + 5, y: c.y + 3, w: c.w - 10, h: c.h - 5 }, 0, 8); L.badge(c.x + 13, c.y + 7, 1); bs.forEach((x) => L.ring(x, 3));
      j.gaps.forEach((g) => L.hide(L.blockBox(g.id, g.slot), !g.slot)); const rings = L.join(j.rings.map((r) => L.blockBox(r.id, r.slot))); rings.forEach((r) => L.ring(r, 3));
      if (rings.length) { const t = rings[0]; L.arrow(b.r + 6, b.y + b.h / 2, t.x - 7, Math.min(t.y + t.h / 2, t.y + 17)); }
      j.also.forEach((r) => L.ring(L.blockBox(r.id, r.slot), 3)); bs.forEach((x) => L.badge(x.x + 1, x.y - 1, 2)); rings.forEach((r) => L.badge(r.r + 2, r.y - 1, 3)); if (all) { right = Math.max(right, all.r + 34); bottom = Math.max(bottom, all.b + 24); }
      const area = document.querySelector("[class*=blocks_blocks]").getBoundingClientRect(); await L.rafs(2);
      return { x: 0, y: area.top, width: Math.min(right, area.right), height: Math.min(bottom, area.bottom) - area.top };
    }, j); await save(p, j.file, clip);
  },
  // only the palette, for a block the student places alone
  async find(p, j) {
    const clip = await p.evaluate(async (j) => {
      const L = lab; L.clear(); await L.drawer(j.drawer, j.op, 190); const c = L.categoryBox(j.drawer), b = L.paletteBox(j.op, j.name), f = document.querySelector(".blocklyFlyout").getBoundingClientRect(), area = document.querySelector("[class*=blocks_blocks]").getBoundingClientRect();
      L.ring({ ...c, x: c.x + 5, y: c.y + 3, w: c.w - 10, h: c.h - 5 }, 0, 8); L.badge(c.x + 13, c.y + 7, 1); L.ring(b, 3); L.badge(b.x + 1, b.y - 1, 2); await L.rafs(2);
      return { x: 0, y: area.top, width: f.right + 2, height: Math.max(300, c.b - area.top + 14, b.b - area.top + 40) };
    }, j); await save(p, j.file, clip);
  },
  // only the script, with the parts to work out hidden
  async see(p, j) {
    const clip = await p.evaluate(async (j) => {
      const L = lab; L.clear(); L.ghost(false); const area = document.querySelector("[class*=blocks_blocks]").getBoundingClientRect(); await L.scale(0.675, 40, 40);
      let a = L.allBox(); if (a.b > area.bottom - 20) { await L.scale(0.675 * (area.height - 70) / (a.b - a.y), 40, 40); a = L.allBox(); }
      j.gaps.forEach((g) => L.hide(L.blockBox(g.id, g.slot), !g.slot)); j.rings.forEach((r) => L.ring(L.blockBox(r.id, r.slot), 3)); await L.rafs(2);
      const x = Math.max(a.x - 22, document.querySelector(".blocklyFlyout").getBoundingClientRect().right + 6); return { x, y: a.y - 20, width: Math.max(330, a.r - x + 22), height: Math.min(area.bottom, a.b + 20) - (a.y - 20) };
    }, j); await save(p, j.file, clip);
  },
};

// ------------------------------------------------------- the rest of Scratch
const UI = {
  flag: "[class*=green-flag_green-flag]", sprite: "[class*=sprite-selector_add-button]", backdrop: "[class*=stage-selector_add-button]", extension: "[class*=extension-button_extension-button-container]",
  stage: "[class*=stage-wrapper_stage-canvas-wrapper]", sprites: "[class*=sprite-selector_items-wrapper]", drawers: ".blocklyToolbox", palette: ".blocklyFlyout", bin: "[class*=sprite-selector-item_is-selected] [class*=delete-button_delete-button]",
};
const rect = (p, sel) => p.evaluate((q) => { const e = document.querySelector(q); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom }; }, sel);
// the x and y boxes, or the Size box, of the sprite under the stage
const boxes = (p, name) => p.evaluate((n) => { const row = document.querySelectorAll("[class*=sprite-info_row]")[n === "place" ? 0 : 1], g = [...row.querySelectorAll("[class*=sprite-info_group]")].slice(1, n === "place" ? 3 : 2).map((e) => e.getBoundingClientRect()); const x = Math.min(...g.map((r) => r.left)), y = Math.min(...g.map((r) => r.top)), r = Math.max(...g.map((r) => r.right)), b = Math.max(...g.map((r) => r.bottom)); return { x, y, r, b, w: r - x, h: b - y }; }, name);
const ringAt = (p, b, n, pad = 5, rad = 10, where = "tl") => p.evaluate(([b, n, pad, rad, w]) => { lab.ring(b, pad, rad); if (n) lab.badge(w === "tr" ? b.r + 2 : b.x - 1, b.y - 1, n); }, [b, n, pad, rad, where]);
const CROPS = { whole: [0, 0, 1280, 720], stage: [776, 50, 504, 408], right: [776, 50, 504, 670], sprites: [776, 456, 504, 264], left: [0, 440, 640, 280], top: [0, 39, 640, 405], side: [0, 39, 640, 681] };
const crop = (n) => { const [x, y, width, height] = CROPS[n]; return { x, y, width, height }; };
const wide = (p) => p.setViewportSize({ width: 1280, height: 720 }), tall = (p) => p.setViewportSize({ width: 1280, height: 900 });

// the five parts of the editor, numbered
kinds.tour = async (p, j) => {
  await wide(p); await p.evaluate(async () => { lab.clear(); await lab.scale(0.675); await lab.drawer("Motion"); });
  const inset = (b, d = 4) => ({ x: b.x + d, y: b.y + d, w: b.w - 2 * d, h: b.h - 2 * d, r: b.r - d, b: b.b - d }), at = async (b, n) => { await p.evaluate(([b, n]) => { lab.ring(b, 0, 10); lab.badge(b.x + 13, b.y + 13, n); }, [b, n]); };
  const d = await rect(p, UI.drawers), f = await rect(p, UI.palette); d.b = f.b = 712; d.h = 712 - d.y; f.h = 712 - f.y; const s = { x: f.r + 4, y: f.y, w: 772 - f.r - 8, h: f.h, r: 768, b: 712 };
  let n = 1; for (const b of [d, f, s, await rect(p, UI.stage), await rect(p, UI.sprites)]) await at(inset(b), n++);
  await save(p, j.file, crop("whole")); await tall(p);
};

// one or two buttons or boxes, ringed; the project may be running
kinds.part = async (p, j) => {
  const shoot = async () => {
    let n = 1; for (const name of j.names) { const b = name === "place" || name === "size" ? await boxes(p, name) : await rect(p, UI[name]); if (!b) throw new Error("no part " + name); if (name !== "sprites") await ringAt(p, b, j.names.length > 1 ? n++ : 0, name === "extension" ? -5 : name === "bin" ? 3 : 5, 10, name === "bin" ? "tr" : "tl"); }
    await save(p, j.file, crop(j.crop || { flag: "stage", extension: "left" }[j.names[0]] || "sprites"));
  };
  if (j.names[0] === "costumes") return costumes(p, j); if (j.names[0] === "sounds") return sounds(p, j);
  if (j.seconds) { const last = Math.round(j.seconds * 10); return play(p, j, async (i) => { if (i === last) await shoot(); }); }
  await wide(p); await p.evaluate(async () => { lab.clear(); await lab.scale(0.675); await lab.drawer("Motion"); }); await shoot(); await tall(p);
};

// the Costumes tab, with another costume chosen
const costumes = async (p, j) => {
  await wide(p); await p.evaluate(() => lab.clear()); const tab = p.locator("[role=tab]", { hasText: "Costumes" }).first(); await tab.click(); await p.waitForTimeout(900);
  const t = await tab.evaluate((e) => { const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom }; }), c = await rect(p, "[class*=selector_list-item][class*=is-selected], [class*=selector] [class*=sprite-selector-item_is-selected]");
  await ringAt(p, t, 1, -3, 8, "tr"); if (!c) throw new Error("no costume is chosen"); await ringAt(p, c, 2, 3, 8, "tr"); await save(p, j.file, crop(j.crop || "top"));
  await p.locator("[role=tab]", { hasText: "Code" }).first().click(); await p.waitForTimeout(400); await tall(p);
};

// the Sounds tab, with the button that opens the library of sounds
const sounds = async (p, j) => {
  await wide(p); await p.evaluate(() => lab.clear()); const tab = p.locator("[role=tab]", { hasText: "Sounds" }).first(); await tab.click(); await p.waitForTimeout(900);
  const at = (e) => { const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom }; }, add = p.locator("[class*=selector_new-buttons] [class*=action-menu_main-button]").first();
  await ringAt(p, await tab.evaluate(at), 1, -3, 8, "tr"); await ringAt(p, await add.evaluate(at), 2, 3, 26, "tr"); await save(p, j.file, crop("side"));
  await p.evaluate(() => lab.clear()); await p.locator("[role=tab]", { hasText: "Code" }).first().click(); await p.waitForTimeout(400); await tall(p);
};

// the menu of a right click on a sprite's picture
kinds.menu = async (p, j) => {
  await wide(p); await p.evaluate(() => lab.clear()); await p.locator("[class*=sprite-selector-item_is-selected]").first().click({ button: "right" }); await p.waitForSelector("[role=menuitem]"); await p.waitForTimeout(250);
  const m = await p.locator("[role=menuitem]", { hasText: j.text }).first().evaluate((e) => { const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom }; });
  await ringAt(p, m, 0, 0, 6); await save(p, j.file, crop("sprites")); await p.evaluate(() => lab.clear()); await p.keyboard.press("Escape"); await p.waitForTimeout(200); await tall(p);
};

// the circle of directions
kinds.dial = async (p, j) => {
  const id = await p.evaluate(async () => { lab.clear(); await lab.scale(0.9, 60, 40); const b = lab.ws().getAllBlocks(true).find((x) => x.type === "motion_pointindirection"), n = b.getInput("DIRECTION").connection.targetBlock(); [...n.getFields()][0].showEditor(); return b.id; }); await p.waitForTimeout(500);
  const clip = await p.evaluate((id) => { const d = document.querySelector(".blocklyDropDownDiv").getBoundingClientRect(), b = lab.blockBox(id), t = lab.ws().getBlockById(id).getRootBlock(), h = lab.blockBox(t.id); const x = Math.min(h.x, d.left) - 14, y = h.y - 14; return { x, y, width: Math.max(b.r, d.right, x + 330) - x + 16, height: d.bottom - y + 16 }; }, id);
  await save(p, j.file, clip); await p.evaluate(() => { const B = document.querySelector(".blocklyDropDownDiv"); if (B) B.style.display = "none"; }); await p.keyboard.press("Escape"); await p.waitForTimeout(150);
};

// the library of sprites, backdrops, sounds or extensions, with one of them ringed
kinds.pick = async (p, j) => {
  const tab = async (name) => { await p.locator("[role=tab]", { hasText: name }).first().click(); await p.waitForTimeout(500); };
  await p.setViewportSize({ width: 1280, height: 720 }); if (j.library === "sound") await tab("Sounds");      // that library belongs to its tab
  await p.evaluate((w) => { lab.clear(); state.store.dispatch(GUI["open" + w + "Library"]()); }, { sprite: "Sprite", backdrop: "Backdrop", costume: "Costume", sound: "Sound", extension: "Extension" }[j.library]);
  await p.waitForSelector("[class*=library-item_library-item]", { timeout: 15000 });
  const box = p.locator("[class*=filter_filter-input]").first(); if (j.library !== "extension") { await box.click(); await box.pressSequentially(j.search); }
  await p.waitForTimeout(700); await p.mouse.move(1270, 700);
  // cards whose drawings are not in the asset folder are left out
  await p.evaluate(() => { for (const c of document.querySelectorAll("[class*=library-item_library-item]")) if (/library-item_library-item(?!-)/.test(c.className) && ![...c.querySelectorAll("img")].some((im) => im.naturalWidth)) c.style.display = "none"; }); await p.waitForTimeout(80);
  const card = await p.evaluate((name) => { const e = [...document.querySelectorAll("[class*=library-item_library-item]")].filter((x) => { const t = x.querySelector("[class*=library-item_library-item-name], [class*=library-item_featured-text], span"); return t && t.textContent.trim() === name; })[0]; if (!e) return null; e.scrollIntoView({ block: "nearest" }); const r = (e.closest("[class*=library-item_featured-item]") || e).getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, r: r.right, b: r.bottom }; }, j.name);
  if (!card) throw new Error("no " + j.name + " in the library");
  let n = 0; if (j.library !== "extension") { const f = await rect(p, "[class*=filter_filter]"); await ringAt(p, f, ++n, 4, 20, "tr"); }
  await ringAt(p, card, n ? ++n : 0, 3, 10, "tr"); await p.waitForTimeout(150);
  await save(p, j.file, { x: 0, y: 0, width: Math.max(752, Math.min(1280, card.r + 40)), height: Math.min(720, card.b + 26) });
  await p.evaluate((w) => { lab.clear(); state.store.dispatch(GUI["close" + w + "Library"]()); }, { sprite: "Sprite", backdrop: "Backdrop", costume: "Costume", sound: "Sound", extension: "Extension" }[j.library]);
  await p.waitForTimeout(200); if (j.library === "sound") await tab("Code"); await p.setViewportSize({ width: 1280, height: 900 });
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
const hold = (p, luck) => p.evaluate((luck) => {
  const rt = vm.runtime; clearInterval(rt._steppingInterval); rt._steppingInterval = null; lab.real = lab.real || Date.now.bind(Date); let now = 1.7e12, late = [], tid = 1e9; Date.now = () => (now += 0.02);
  // speech bubbles are timed with setTimeout, so the longer waits are held too
  lab.wait = lab.wait || window.setTimeout; lab.stop = lab.stop || window.clearTimeout;
  window.setTimeout = (f, ms = 0, ...a) => { if (ms < 150) return lab.wait.call(window, f, ms, ...a); late.push({ id: ++tid, at: now + ms, f, a }); return tid; };
  window.clearTimeout = (id) => { if (id > 1e9) late = late.filter((t) => t.id !== id); else lab.stop.call(window, id); };
  lab.step = async (n) => { for (let i = 0; i < n; i++) { const from = now; rt._step(); now = from + 1000 / 30; const due = late.filter((t) => t.at <= now); late = late.filter((t) => t.at > now); due.forEach((t) => t.f(...t.a)); for (let m = 0; m < 6; m++) await null; } };
  lab.flush = () => { late.forEach((t) => t.f(...t.a)); late = []; };
  // "random" can be told what to give, so that a film shows what it should
  const next = (d) => (luck.length ? luck.shift() : d()), pr = rt._primitives; lab.rnd = lab.rnd || pr.operator_random; lab.goto = lab.goto || pr.motion_goto;
  // a wait or a glide reads its numbers again at every step, and only the first reading counts
  let last = null; pr.operator_random = (a, u) => { if (u.stackFrame.timer && last !== null) return last; return (last = luck.length ? Math.round(Number(a.FROM) + luck.shift() * (Number(a.TO) - Number(a.FROM))) : lab.rnd(a, u)); };
  pr.motion_goto = (a, u) => { if (a.TO === "_random_" && luck.length > 1) { u.target.setXY(Math.round(480 * (next() - 0.5)), Math.round(360 * (next() - 0.5))); } else return lab.goto(a, u); };
  lab.t0 = rt.currentStepTime; rt.currentStepTime = 1000 / 30; let seed = 7; lab.rand = lab.rand || Math.random; Math.random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
  const snd = rt._primitives.sound_playuntildone; lab.snd = lab.snd || snd; rt._primitives.sound_playuntildone = (a, u) => { const s = u.stackFrame; if (s.end == null) { const list = u.target.sprite.sounds, k = list.find((x) => x.name === a.SOUND_MENU) || list[0]; s.end = now + (k && k.rate ? (1000 * k.sampleCount) / k.rate : 500); } if (now < s.end) u.yield(); };
}, luck || []);
const release = (p) => p.evaluate(() => { const rt = vm.runtime; vm.stopAll(); window.setTimeout = lab.wait; window.clearTimeout = lab.stop; lab.flush(); rt._primitives.operator_random = lab.rnd; rt._primitives.motion_goto = lab.goto; Date.now = lab.real; Math.random = lab.rand; rt._primitives.sound_playuntildone = lab.snd; rt.currentStepTime = lab.t0; vm.start(); });
const HAND = '<path d="M0 0 L0 21 L5.2 16.4 L8.6 24 L12.4 22.3 L9 14.8 L16 14.4 Z" fill="#fff" stroke="#111" stroke-width="1.8" stroke-linejoin="round"/>';
async function play(p, j, each) {
  // events: [seconds, "flag"], [s, "click", sprite], [s, "key", key, seconds held], [s, "answer", text], [s, "mouse", x, y]
  await p.setViewportSize({ width: 1280, height: 720 }); await p.evaluate(() => lab.clear()); await hold(p, j.luck); const st = await rect(p, UI.stage), FPS = 10, evs = (j.events || [[0, "flag"]]).map((e) => [...e]);
  const hands = []; const keysUp = []; let answer = null; const frames = Math.round(j.seconds * FPS);
  for (let i = 0; i <= frames; i++) {
    const t = i / FPS;
    for (const e of evs.filter((e) => !e.done && e[0] <= t + 1e-6)) {
      e.done = true;
      if (e[1] === "flag") await p.evaluate(() => vm.greenFlag());
      if (e[1] === "click") { const at = await p.evaluate((n) => { const g = vm.runtime.targets.find((x) => x.isOriginal && x.getName() === n); vm.runtime.startHats("event_whenthisspriteclicked", null, g); const b = vm.runtime.renderer.getBounds(g.drawableID); return [(b.left + b.right) / 2, (b.top + b.bottom) / 2]; }, e[2]); hands.push({ x: at[0], y: at[1], till: t + 0.45 }); }
      if (e[1] === "key") { await p.evaluate((k) => vm.postIOData("keyboard", { key: k, isDown: true }), e[2]); keysUp.push([t + (e[3] || 0.1), e[2], i]); }
      if (e[1] === "answer") answer = { text: e[2], from: t };
      if (e[1] === "mouse") { await p.evaluate(([x, y]) => vm.postIOData("mouse", { x: x + 240, y: 180 - y, canvasWidth: 480, canvasHeight: 360 }), [e[2], e[3]]); }
    }
    for (const k of keysUp.filter((k) => !k.done && k[0] > t + 1e-6 && k[2] !== i)) await p.evaluate((x) => vm.postIOData("keyboard", { key: x, isDown: true }), k[1]);   // a held key repeats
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
kinds.film = async (p, j) => { let n = 0; await play(p, j, async (i, t, s) => { await save(p, `${j.file}.frames/${String(n++).padStart(3, "0")}`, inner(s)); }); };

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
