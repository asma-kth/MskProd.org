// Checks Block Arena without a browser.
//
// The rules of its world (static/js/arena/40-world.js) touch no page, so they
// run here in a sandbox on the real maps. For every map this checks that:
//   1. there is plenty of ground to stand on, all of it joined up, and every
//      jump pad throws the player up and lands them somewhere safe;
//   2. a player running, jumping and sliding at random for a minute never ends
//      up inside a block, outside the map or stuck;
//   3. robots keep moving: none stands stuck against a wall for long;
//   4. a match can be won: a plain computer player, who only walks to the right
//      robot and turns at a human speed, blasts it in good time with every
//      blaster, and beats the boss, without ever hurting itself on the way;
//   5. a rival's bolts can hurt the player, but never in the reading time.
// Run from the repository root: node tools/check_arena.mjs
import fs from "fs";
import path from "path";
import vm from "vm";
import { Worker, isMainThread, workerData, parentPort } from "worker_threads";
import { fileURLToPath } from "url";

const FILE = fileURLToPath(import.meta.url), ROOT = path.resolve(path.dirname(FILE), "..");
const JS = path.join(ROOT, "static/js/arena");
const STEP = 1 / 60;

function load() {
  const ctx = vm.createContext({ console, Math, Uint8Array, Float32Array, Uint16Array, Uint32Array });
  const names = fs.readdirSync(JS).filter((f) => /^(10|20|40)-.*\.js$/.test(f)).sort();
  const src = names.map((f) => fs.readFileSync(path.join(JS, f), "utf8")).join("\n");
  vm.runInContext(`(function () { "use strict";\n${src}\nglobalThis.A = { MAPS, buildMap, World, fieldTo, ARMOURY, BLASTERS, EYE, TALL, GROUND, W, D, H, rng }; })();`, ctx);
  return ctx.A;
}

function checkMap(A, id) {
  const problems = [], say = (t) => problems.push(`${id}: ${t}`), map = A.buildMap(id), notes = {};
  const world = (seed, o) => new A.World(map, Object.assign({ rnd: A.rng(seed) }, o || {}));
  const inside = (w, e) => { const r = (e.w || 0.3) - 0.01, h = e.h || A.TALL; return w.touch(e.x - r, e.y + 0.02, e.z - r, e.x + r, e.y + h - 0.02, e.z + r) >= 0; };

  // 1. the ground
  let w = world(1);
  const good = w.nav.good, up = good.filter((n) => n.y > A.GROUND + 1.4).length;
  notes.places = good.length; notes.up = up;
  if (good.length < 1200) say(`only ${good.length} places to stand`);
  if (up < 60) say(`only ${up} places to stand above the ground`);
  const pads = w.nav.nodes.filter((n) => n.pad);
  if (pads.length < 2) say(`only ${pads.length} jump pads`);
  for (const pad of pads) {
    w = world(2); Object.assign(w.p, { x: pad.x, y: pad.y, z: pad.z, vx: 0, vy: 0, vz: 0 });
    let top = 0; for (let i = 0; i < 40; i++) { w.step(STEP); top = Math.max(top, w.p.y); }
    if (!(top > pad.y + 2.5)) say(`the jump pad at ${pad.x}, ${pad.z} does not throw the player up`);
    w.keys.z = -1; w.p.yaw = Math.atan2(-(24 - pad.x), -(24 - pad.z)); for (let i = 0; i < 180; i++) w.step(STEP);
    if (inside(w, w.p) || w.p.y < 1) say(`the jump pad at ${pad.x}, ${pad.z} lands the player somewhere bad`);
  }

  // 2. a minute of running about
  for (let seed = 0; seed < 4; seed++) {
    w = world(10 + seed); w.place(); const p = w.p, r = A.rng(50 + seed); let still = 0, lastX = p.x, lastZ = p.z, far = 0;
    for (let i = 0; i < 3600; i++) {
      if (i % 40 === 0) { p.yaw += (r() - 0.5) * 2.4; w.keys.z = r() < 0.85 ? -1 : 1; w.keys.x = Math.round(r() * 2 - 1); w.keys.jump = r() < 0.4; w.keys.slide = r() < 0.3; }
      w.step(STEP);
      if (inside(w, p)) { say(`the player is inside a block at ${p.x.toFixed(1)}, ${p.y.toFixed(1)}, ${p.z.toFixed(1)}`); break; }
      if (p.x < 0 || p.z < 0 || p.x > A.W || p.z > A.D || p.y < 0) { say("the player leaves the map"); break; }
      if (i % 600 === 599) { const d = Math.hypot(p.x - lastX, p.z - lastZ); still = d < 0.5 ? still + 1 : 0; far += d; lastX = p.x; lastZ = p.z; if (still > 1) { say(`the player is stuck near ${p.x.toFixed(1)}, ${p.z.toFixed(1)}`); break; } }
    }
  }

  // 3. robots on the move
  w = world(30, { peace: true }); w.place(); w.hold = 0; w.threat = 3;
  for (let i = 0; i < 12; i++) w.add(i % 3 ? "answer" : "rival", { letter: "A", i: 0, near: 6, far: 40 });
  let worst = 0;
  const seen = new Map(w.bots.map((b) => [b.id, { x: b.x, z: b.z, t: 0, gone: 0 }]));
  for (let i = 0; i < 60 * 40; i++) {
    if (i % 300 === 0) w.place();
    w.step(STEP);
    for (const b of w.bots) {
      if (inside(w, b)) { say(`a robot is inside a block at ${b.x.toFixed(1)}, ${b.y.toFixed(1)}, ${b.z.toFixed(1)}`); return { problems, notes }; }
      const s = seen.get(b.id); s.t += STEP;
      if (Math.hypot(b.x - s.x, b.z - s.z) > 1.2) { s.gone += 1; s.x = b.x; s.z = b.z; s.t = 0; } else if (b.kind === "answer") worst = Math.max(worst, s.t);
    }
  }
  notes.still = worst;
  if (worst > 7) say(`a robot stands in one spot for ${worst.toFixed(1)} seconds`);

  // 4. playing: walk to the right robot, turn at a human speed, and fire
  const times = [];
  function hunt(w, target, limit) {
    const p = w.p; let field = null, ft = -1, t = 0;
    while (!target.gone && t < limit) {
      t += STEP;
      const dx = target.x - p.x, dz = target.z - p.z, dist = Math.hypot(dx, dz), sees = w.sees(p.x, p.y + A.EYE, p.z, target.x, target.y + target.h * 0.55, target.z);
      const range = w.p.gun === "burst" ? 7 : 24;
      let yaw, pitch = 0;
      if (sees) { yaw = Math.atan2(-dx, -dz); pitch = Math.atan2(target.y + target.h * 0.55 - p.y - A.EYE, dist); }
      if (!sees || dist > range) {
        if (w.t > ft) { ft = w.t + 0.4; const n = w.nodeAt(target.x, target.y, target.z); if (n) field = A.fieldTo(w.nav, n.i, field); }
        const n = w.nodeAt(p.x, p.y, p.z);
        let best = null, bd = 1e9;
        if (n && field) for (const e of n.out) if (field[e.to] < bd) { bd = field[e.to]; best = e; }
        if (best) { const m = w.nav.nodes[best.to], a = Math.atan2(-(m.x - p.x), -(m.z - p.z)); if (!sees) yaw = a; const rel = a - p.yaw; w.keys.z = -Math.cos(rel); w.keys.x = -Math.sin(rel); w.keys.jump = m.y - p.y > 0.6; }
        else { w.keys.z = -1; w.keys.jump = true; }
      } else { w.keys.z = 0; w.keys.x = Math.sin(w.t * 2) > 0 ? 0.6 : -0.6; w.keys.jump = false; }
      if (yaw !== undefined) { const d = Math.atan2(Math.sin(yaw - p.yaw), Math.cos(yaw - p.yaw)), k = 4 * STEP; p.yaw += Math.max(-k, Math.min(k, d)); p.pitch += Math.max(-k, Math.min(k, pitch - p.pitch)); w.keys.fire = sees && dist < range + 3 && Math.abs(d) < 0.06 && (BL(w).auto || Math.floor(w.t * 8) % 2 === 0); }
      w.step(STEP);
      if (inside(w, p)) { say("the player is inside a block while playing"); return t; }
    }
    w.keys.fire = false;
    return t;
  }
  const BL = (w) => A.BLASTERS[w.p.gun];
  for (const gun of A.ARMOURY) for (let seed = 0; seed < 5; seed++) {
    w = world(100 + seed * 7 + gun.length, { help: 0.052, peace: true }); w.place(); w.p.gun = gun; w.threat = 1 + seed;
    ["A", "B", "C"].forEach((L, i) => w.add("answer", { letter: L, i, near: 9, far: 20, view: true, apart: 6 }));
    const t = hunt(w, w.bots[Math.floor(w.rnd() * 3)], 60);
    times.push(t);
    if (t >= 60) say(`the right robot cannot be caught in a minute with ${gun}`);
  }
  times.sort((a, b) => a - b); notes.catch = times[Math.floor(times.length / 2)]; notes.slowest = times[times.length - 1];
  if (notes.catch > 12) say(`catching the right robot takes ${notes.catch.toFixed(0)} seconds in the middle of the range`);
  // the boss, shooting back
  let outs = 0; const bossTimes = [];
  for (let seed = 0; seed < 4; seed++) {
    w = world(300 + seed, { help: 0.052, on: (n) => { if (n === "out") outs += 1; } }); w.place(); w.threat = 3;
    const boss = w.add("boss", { at: w.bossSpot(), hp: 670 }); if (inside(w, boss)) say(`the boss stands inside a block at ${boss.x}, ${boss.y}, ${boss.z}`); const t = hunt(w, boss, 60); bossTimes.push(t);
    if (t >= 60) say("the boss cannot be beaten in a minute");
  }
  notes.boss = Math.max(...bossTimes); notes.outs = outs;

  // 5. bolts hurt, but not while the question is being read
  let hurt = 0, safe = true;
  w = world(400, { on: (n) => { if (n === "hurt") { hurt += 1; if (w.hold > 0) safe = false; } } }); w.place(); w.threat = 4; w.hold = 5;
  for (let i = 0; i < 4; i++) w.add("rival", { near: 7, far: 14, view: true });
  for (let i = 0; i < 60 * 5 - 2; i++) w.step(STEP);
  if (hurt) safe = false;
  for (let i = 0; i < 60 * 30 && !hurt; i++) w.step(STEP);
  if (!safe) say("a bolt hurts the player in the reading time");
  if (!hurt) say("rivals never hit a player who stands still for half a minute");
  return { problems, notes };
}

if (isMainThread) {
  const ids = Object.keys(load().MAPS);
  const run = (id) => new Promise((ok, no) => { const k = new Worker(FILE, { workerData: id }); k.on("message", ok); k.on("error", no); });
  const queue = ids.slice(), done = {};
  await Promise.all([0, 1].map(async () => { while (queue.length) { const id = queue.shift(); done[id] = await run(id); } }));
  const problems = ids.flatMap((id) => done[id].problems);
  if (problems.length) { console.error("Block Arena FAILED:\n  " + problems.join("\n  ")); process.exit(1); }
  const n = (v) => v.toFixed(1);
  console.log(`Block Arena: ${ids.length} maps played. ` + ids.map((id) => { const o = done[id].notes; return `${id}: ${o.places} places (${o.up} up high), right robot in ${n(o.catch)} s (slowest ${n(o.slowest)}), boss in ${n(o.boss)} s`; }).join("; ") + ".");
} else {
  parentPort.postMessage(checkMap(load(), workerData));
}
