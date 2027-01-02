// Year 7, programming in Scratch: sequence, selection, variables, loops, events and two scripts at once. Pixel is the sprite.
import { put, grp, box, cyl, puck, torus, mat, glow, label } from 'studio/kit.js';
import { K, P, card, pixel, dog, script, run, light, trail, path, clock, walker, mats, yes } from './kit3.js';
import { stepsFor, polygon } from './models.js';

const SKY = '#DCEBD0', D = Math.PI / 180;
const edge = (w, d, x, z) => grp([[0, -d / 2, w + .5, .25], [0, d / 2, w + .5, .25], [-w / 2, 0, .25, d], [w / 2, 0, .25, d]].map(([a, b, sx, sz]) => put(box(sx, .3, sz, mat('#7FAE63', { rough: .7 }), .06), x + a, .15, z + b)));
const flag = (txt, col, s = 1) => { const f = grp(put(cyl(.05, .05, 3.3, mat('#5B6B73'), 10), 0, 1.65, 0), put(box(1.3, .7, .07, mat(col, { rough: .5 }), .03), s * .68, 2.94, 0)), l = label(txt, { h: .46, color: '#FFFFFF', weight: 800 }); l.position.set(s * .68, 2.94, .05); f.add(l); return f; };

export default function (k, X) {
  const place = (g, s, at, s1 = 1) => { s.position.set(...at); s.rotation.set(-.2, .16, 0); s.scale.setScalar(s1); g.add(s); return s; };
  // ---------------------------------------------------------------- sequence
  const a = X.world('seq', { floor: SKY }), A0 = [-.55, -2.25], pad = mats(7.5, 6, 1.5, '#FFFFFF', '#BBDDA4'); pad.position.set(2.45, 0, 0); a.add(pad, edge(7.5, 6, 2.45, 0));
  const sA = place(a, script([['event', 'when ⚑ clicked'], ['looks', 'say [Hello!] for (2) seconds'], ['motion', 'move (100) steps'], ['motion', 'turn (90) degrees'], ['motion', 'move (100) steps']], { h: .96 }), [-6.9, 7.2, -.6]), pA = pixel(k, a, [A0[0], 0, A0[1]], { s: 1.25, turn: 90 }), hi = P.speech('Hello!', { h: .7 }); put(hi, A0[0] + .3, 3.6, A0[1]); a.add(hi); k.face(hi); k.off(hi);
  const t1 = path(k, [A0, [2.45, -2.25], [2.45, .75]], K.out, { w: .36 }), t2 = path(k, [A0, [5.45, -2.25]], K.pro, { w: .36 }); a.add(t1, t2); const fA = flag('end', '#DD6B3C', -1), fB = flag('end', K.pro), fS = flag('start', '#50606A'); put(fA, 1.35, 0, .95); put(fB, 6.35, 0, -2.6); put(fS, -1.05, 0, -3.1); fS.scale.setScalar(.9); a.add(fA, fB, fS);
  const go = (b, order) => { // order: indexes of the blocks, with the time each one takes
    let t = .3; for (const [i, d] of order) { run(b, sA.B[i], t, d); t += d; }
  };
  X.beat('sqone', 'seq', 6, [{ t: [-1, 2.6, 0], az: -14, el: 22, d: 22 }, { t: [0, 2.8, 0], az: -2, el: 27, d: 20.6 }], b => {
    go(b, [[0, .4], [1, 1.3], [2, 1.1], [3, .6], [4, 1.1]]); b.show(hi, .8, .3).hide(hi, 1.95, .25); pA.mood(b, 'happy', .8).mood(b, 'none', 1.95);
    b.to(pA.root, { x: 2.45 }, 2.05, 1, 'sine').to(t1.st, { v: 3 }, 2.05, 1, 'sine').to(pA.root, { ry: 0 }, 3.15, .5).to(pA.root, { z: .75 }, 3.75, 1, 'sine').to(t1.st, { v: 6 }, 3.75, 1, 'sine').show(fA, 4.9, .4);
  });
  X.beat('sqtwo', 'seq', 6.4, { t: [0, 2.8, 0], az: -2, el: 27, d: 20.6 }, b => {
    const [, , , B3, B4] = sA.B, y3 = B3.position.y, y4 = B4.position.y; b.set(pA.root, { x: A0[0], z: A0[1], ry: 90 * D }, .05); b.to(B3, { z: .9 }, .2, .2).to(B3, { y: y4 }, .4, .5).to(B3, { z: 0 }, .9, .2).to(B4, { y: y3 }, .4, .5);
    run(b, sA.B[0], 1.3, .3); run(b, sA.B[1], 1.6, 1); b.show(hi, 1.7, .25).hide(hi, 2.5, .2); run(b, sA.B[2], 2.7, 1); run(b, B4, 3.7, 1); run(b, B3, 4.7, .6);
    b.to(pA.root, { x: 2.45 }, 2.75, .9, 'sine').to(t2.st, { v: 3 }, 2.75, .9, 'sine').to(pA.root, { x: 5.45 }, 3.75, .9, 'sine').to(t2.st, { v: 6 }, 3.75, .9, 'sine').to(pA.root, { ry: 0 }, 4.75, .5).show(fB, 5.3, .4);
  });

  // ---------------------------------------------------------------- reach the star (to try)
  const c = X.world('star', { floor: SKY }), U = 1.65, S0 = [-.75, -2.5], board = mats(U * 5, U * 4, U, '#FFFFFF', '#BBDDA4'); board.position.set(S0[0] + U * 2, 0, S0[1] + U * 1.5); c.add(board, edge(U * 5, U * 4, S0[0] + U * 2, S0[1] + U * 1.5));
  const slots = [0, 1, 2, 3].map(i => ['move (100) steps', 'turn (90) degrees'].map(t => script([['motion', t]], { h: 1 }))), hat = script([['event', 'when ⚑ clicked']], { h: 1 }), stack = grp(hat); slots.forEach((q, i) => q.forEach((o, j) => { o.position.y = -(i + 1); stack.add(o); X.hit('path', o, 'b' + (i + 1), j ? 'move' : 'turn'); })); place(c, stack, [-8.2, 6.3, -4.6], 1.19);
  const pC = pixel(k, c, [S0[0], 0, S0[1]], { s: 1.15, turn: 90 }), line = trail(4, K.out, { w: .36 }), goal = P.star(1.4); goal.position.set(S0[0] + 2 * U, .75, S0[1] + U); c.add(line, goal); k.face(goal); const start = flag('start', '#50606A'); put(start, S0[0] - .6, 0, S0[1] - 1); start.scale.setScalar(.9); c.add(start); const ck = clock(k), ok = yes(1.5); c.add(ok); k.face(ok);
  X.beat('path', 'star', .6, { t: [0, 2.4, 0], az: 0, el: 32, d: 20.8 });
  X.live('path', (st, dt) => {
    const ops = stepsFor(st), sig = ops.map(o => o.op).join(), pts = [[0, 0]]; ops.forEach(o => { if (o.op === 'move') pts.push(o.to); });
    let t = ck(sig, dt) - .5, far = 0, turn = 90, now = -1; slots.forEach((q, i) => { q[0].visible = ops[i].op === 'move'; q[1].visible = !q[0].visible; });
    ops.forEach((o, i) => { const d = o.op === 'move' ? .75 : .5, p = Math.max(0, Math.min(1, t / d)), s = p * p * (3 - 2 * p); if (t > 0 && p < 1) now = i; if (o.op === 'move') far += s; else turn -= 90 * s; t -= d; });
    slots.forEach((q, i) => q.forEach(o => light(o.B[0], i === now))); const w = line.set(pts.map(p => [S0[0] + p[0] * U, S0[1] + p[1] * U]), far * U); pC.root.position.set(w[0], .06 + Math.abs(Math.sin(far * Math.PI * 2)) * .2, w[1]); pC.root.rotation.y = turn * D;
    const won = t > 0 && ops[3].to[0] === 2 && ops[3].to[1] === 1 && ops[3].op === 'move'; ok.visible = won; ok.position.set(w[0] + 1.1, 3.1, w[1]); pC.st.happy = won ? 1 : 0; goal.scale.setScalar(won ? .7 : 1); goal.position.y = won ? 2.6 : .8;
  });

  // ---------------------------------------------------------------- one path runs (to try)
  const e = X.world('fork', { floor: SKY }), road = mat('#F4E4C1', { rough: .9 }), strip = (x0, z0, x1, z1) => { const d = Math.hypot(x1 - x0, z1 - z0), q = box(d + 1.5, .1, 1.5, road, .05); q.position.set((x0 + x1) / 2, .05, (z0 + z1) / 2); q.rotation.y = Math.atan2(z0 - z1, x1 - x0); return q; };
  e.add(strip(-4.4, 2, .8, 2), strip(.8, 2, 5.4, -1.4), strip(.8, 2, 5.4, 4.6)); const sE = place(e, script([['control', 'if {score > 10} then', [['looks', 'say [You win!]']], [['looks', 'say [Keep going]']]]], { h: .95 }), [-8, 8.1, -1.5]);
  const sign = X.screen(3.4, 1.2); sign.position.set(-4.4, 2.95, 2); const ask = card('score > 10 ?', { h: .6, col: '#59C059', ink: '#0C2A0D' }); put(ask, .8, 3.3, .6); const post = put(cyl(.07, .07, 3, mat('#5B6B73')), .8, 1.5, .6); const yesT = card('true', { h: .55, col: K.good }), noT = card('false', { h: .55, col: '#73858D' }); [[yesT, 3.1, .3], [noT, 3.1, 3.3]].forEach(([o, x, z]) => { o.rotation.x = -.55; o.position.set(x, .5, z); }); e.add(sign, ask, post, yesT, noT); k.face(sign, ask);
  const cup = grp(put(cyl(.75, .4, 1, mat('#F2B632', { metal: .35, rough: .3 })), 0, 1.35, 0), put(cyl(.12, .2, .5, mat('#F2B632', { metal: .35, rough: .3 })), 0, .65, 0), put(cyl(.55, .6, .35, mat('#6B4A2B')), 0, .25, 0), ...[-1, 1].map(s => put(torus(.32, .07, mat('#F2B632', { metal: .35, rough: .3 })), s * .8, 1.4, 0))); put(cup, 7.3, 0, -2); const way = P.arrow(1.8, '#73858D'); put(way, 6.3, .7, 4.6); e.add(cup, way);
  const pE = pixel(k, e, [-4.4, .1, 2], { s: 1.15 }), sayE = ['You win!', 'Keep going'].map((t, i) => { const o = P.speech(t, { h: i ? .46 : .7, side: i ? 0 : -1 }); e.add(o); k.face(o); return o; }), ckE = clock(k), go2 = walker(pE);
  X.beat('fork', 'fork', .6, { t: [-.1, 2.9, 0], az: 0, el: 24, d: 22.5 });
  X.live('fork', (st, dt) => {
    const win = st.score > 10, z = win ? -1.4 : 4.6, t = ckE(win ? 'w' + st.score : 'k' + st.score, dt), d = win ? 124 : 56; sign.words('score is ' + st.score, '#3B2000', '#FF8C1A');
    go2(t, [[.5, [-4.4, .1, 2, 60], [-4.4, .1, 2, 90]], [1.1, [-4.4, .1, 2, 90], [.4, .1, 2, 90], 3], [.35, [.4, .1, 2, 90], [.4, .1, 2, d]], [1.3, [.4, .1, 2, d], [5.2, .1, z, d], 4], [.4, [5.2, .1, z, d], [5.2, .1, z, 15]]]);
    const on = t > 3.4; sayE.forEach((o, i) => { o.visible = on && i === (win ? 0 : 1); o.position.set(i ? 5.1 : 5.2, i ? 2.7 : 3.5, i ? 4.2 : z); }); sE.B.forEach((b, i) => light(b, i === 0 ? t > .3 && t < 1.9 : t > 1.9 && i === (win ? 1 : 2))); yesT.position.y = win && t > 1.7 ? .72 : .55; noT.position.y = !win && t > 1.7 ? .72 : .55; pE.st.happy = on && win ? 1 : 0;
  });

  // ---------------------------------------------------------------- a variable
  const v = X.world('var', { floor: '#F6E6D4' }), bx = P.varBox('score', { s: 3.5, col: '#FF8C1A', mono: false }); put(bx, 3.6, 1, -1.4, 0, -.1); v.add(bx, put(box(4, 1, 4, mat('#E9CDB0', { rough: .7 }), .15), 3.6, .5, -1.4)); const num = X.screen(2.1, 2.1), val = { v: 0, on: 0 }; num.position.set(3.6, 2.95, -1.3); v.add(num); k.face(num); k.track(val, 'v'); k.track(val, 'on'); k.on(() => { num.visible = val.on > .5; num.words(String(Math.round(val.v)), '#B4520A'); });
  const sV = [['event', 'when ⚑ clicked'], ['data', 'set [score] to (0)']], sW = [['event', 'when I touch a star'], ['data', 'change [score] by (1)']], q1 = place(v, script(sV, { h: 1.05 }), [-7.7, 7.4, -1]), q2 = place(v, script(sW, { h: 1.05 }), [-7.7, 4.4, -1]), stars = [0, 1, 2].map(i => { const s = P.star(.95); put(s, -2.9 + i * 2.1, .95, 3); v.add(s); k.face(s); return s; }), pV = pixel(k, v, [-5.6, 0, 3], { s: 1.25, turn: 90 });
  const camV = { t: [-.1, 3, 0], az: -3, el: 15, d: 21.5 };
  const grab = (b, at, x, n) => { b.to(pV.root, { x }, at, .6, 'sine').to(stars[n], { x: 3.6, y: 5.4, z: -1.4, s: .5 }, at + .55, .5).hide(stars[n], at + 1, .2); run(b, q2.B[1], at + .7, .4); };
  X.beat('vset', 'var', 3, [{ t: [-.2, 2.9, 0], az: -22, el: 17, d: 22 }, camV], b => { b.hide(q2, 0, 0); run(b, q1.B[0], .4, .4); run(b, q1.B[1], .9, .9); b.to(bx.lid, { rx: -1.9 }, 1, .4).to(val, { on: 1 }, 1.5, 0).set(num, { y: 5.6 }, 0).to(num, { y: 2.95 }, 1.5, .5, 'bounce').to(bx.lid, { rx: 0 }, 2.2, .4); });
  X.beat('vchange', 'var', 5.4, camV, b => { b.show(q2, .1, .4); [0, 1, 2].forEach(i => { grab(b, .6 + i * 1.4, -3.8 + i * 2.1, i); b.to(val, { v: i + 1 }, 1.65 + i * 1.4, 0).to(num, { s: 1.25 }, 1.65 + i * 1.4, .12).to(num, { s: 1 }, 1.77 + i * 1.4, .25); }); });
  const bug = card('no set block', { h: .75, col: K.bad }); put(bug, -5, 6.9, -.6); v.add(bug); k.face(bug); const old = card('7 is left from the last game', { h: .56, col: K.bad }); put(old, 3.4, 5.9, -.6); v.add(old); k.face(old);
  X.beat('vbug', 'var', 3.4, camV, b => { b.set(pV.root, { x: -5.6 }, 0).set(stars, { s: 1 }, 0); stars.forEach((s, i) => b.set(s, { x: -2.9 + i * 2.1, y: .95, z: 3 }, 0)); b.to(q1, { x: -18 }, .2, .6, 'i').hide(q1, .6, .2).show(bug, .9, .4).to(val, { v: 7 }, .6, 0).show(old, 1.5, .4).to(num, { s: 1.25 }, 1.5, .15).to(num, { s: 1 }, 1.65, .3); pV.mood(b, 'wow', 1.5); });

  // ---------------------------------------------------------------- three kinds of loop
  const l = X.world('loop', { floor: SKY }), pL = pixel(k, l, [-7, 0, 1.4], { s: 1.25, turn: 90 }), L1 = place(l, script([['control', 'repeat (10)', [['motion', 'move (10) steps']]]], { h: 1.1 }), [-7.6, 7.6, -1.5]), L2 = place(l, script([['control', 'forever', [['motion', 'move (10) steps'], ['motion', 'turn (5) degrees']]]], { h: 1.1 }), [-7.6, 7.6, -1.5]), L3 = place(l, script([['control', 'repeat until {touching wall?}', [['motion', 'move (10) steps']]]], { h: 1.1 }), [-7.6, 7.6, -1.5]);
  const sx = i => -6.5 + i * 1.37, st10 = [...Array(10)].map((_, i) => { const o = grp(put(puck(.66, .28, mat(i % 2 ? '#8FD0C4' : '#F7C873', { rough: .6 }), .08), 0, .14, 0)), n = label(String(i + 1), { h: .62, weight: 800, color: K.ink }); n.position.set(0, .42, 1.35); o.add(n); o.position.set(sx(i), 0, 1.4); l.add(o); return o; });
  const wall = grp(...[0, 1, 2, 3, 4].flatMap(r => [0, 1, 2].map(i => put(box(.7, .62, 1.3, mat(i % 2 === r % 2 ? '#C96A4A' : '#B95A3C', { rough: .9 }), .05), 0, .33 + r * .66, (i - 1) * 1.36 + (r % 2 ? .3 : -.3))))); put(wall, 5.5, 0, 1.6); l.add(wall); const ringT = torus(3, .09, glow('#F2836B', .5)); ringT.rotation.x = Math.PI / 2; ringT.position.set(2.4, .09, 1.2); l.add(ringT); k.off(L2); k.off(L3); k.off(wall); k.off(ringT);
  const camL = { t: [0, 3.1, 0], az: 0, el: 17, d: 21.5 };
  X.beat('rcount', 'loop', 5.2, [{ t: [-.5, 2.8, 0], az: -24, el: 20, d: 23 }, camL], b => { b.set(pL.root, { x: -8 }, 0); [...Array(10)].forEach((_, i) => { b.hop(pL.root, [sx(i), .3, 1.4], .5 + i * .42, .34, .7).to(st10[i], { y: -.1 }, .84 + i * .42, .08).to(st10[i], { y: 0 }, .92 + i * .42, .15); run(b, L1.B[1], .5 + i * .42, .12); }); pL.turn(b, 20, 4.9, .3); pL.mood(b, 'happy', 4.9); });
  let round = 0; X.beat('rforever', 'loop', 3, camL, b => { b.hide(st10, 0, .3).hide(L1, 0, .2).show(L2, .2, .4).show(ringT, .2, .4); pL.mood(b, 'none', 0); });
  k.on((T, t, b) => { if (b.id !== 'rforever') return; round = t / 6 * Math.PI * 2; const r = k.snap ? 1.1 : round; pL.root.position.set(2.4 + Math.cos(r) * 3, Math.abs(Math.sin(r * 6)) * .18, 1.2 + Math.sin(r) * 3); pL.root.rotation.y = -r; });
  X.beat('runtil', 'loop', 4, camL, b => { b.hide(L2, 0, .2).hide(ringT, 0, .2).show(L3, .2, .4).show(wall, .2, .4).set(pL.root, { x: -5.6, y: 0, z: 1.8, ry: 90 * D }, 0); b.to(pL.root, { x: 4 }, .7, 2.5, 'lin').to(pL.root, { y: q => Math.abs(Math.sin(q * Math.PI * 8)) * .2 }, .7, 2.5, 'lin'); [...Array(6)].forEach((_, i) => run(b, L3.B[1], .7 + i * .42, .2)); pL.turn(b, 30, 3.3, .3); });

  // ---------------------------------------------------------------- draw a shape (to try)
  const h = X.world('shape', { floor: null }); h.add(P.ground(k, '#E9DFF2', 90)); const V = { 3: 1, 4: 1, 5: 1, 6: 1, 8: 1 }, A = [120, 90, 72, 60, 45], var2 = (list, f) => list.map(x => { const s = script(f(x), { h: 1 }); return { x, s }; }), frameS = grp(), reps = var2(Object.keys(V).map(Number), n => [['control', `repeat (${n})`, [['motion', 'move (100) steps'], ['motion', 'turn (120) degrees']]]]), turns = var2(A, t => [['motion', `turn (${t}) degrees`]]); reps.forEach(r => { r.s.B[2].visible = false; frameS.add(r.s); }); turns.forEach(r => { r.s.position.set(.4, -2, 0); frameS.add(r.s); }); place(h, frameS, [-7.4, 6.8, -.5], 1.05);
  const pS = pixel(k, h, [0, 0, 0], { s: 1.15 }), ink = trail(8, K.pink, { w: .3 }), ckS = clock(k); const near = grp(pS.root, ink); h.add(near); const Z = 3.25, mid = [3.7, .7];
  X.beat('shape', 'shape', .6, { t: [0, 1.9, .3], az: 0, el: 36, d: 22.5 });
  X.live('shape', (st, dt) => {
    const poly = polygon(st.sides, st.turn), R = Z / 2 / Math.sin(st.turn * D / 2), ap = R * Math.cos(st.turn * D / 2), x0 = 3.7 - Z / 2, z0 = .7 - ap, pts = poly.map(p => [x0 + p[0] * Z, z0 + p[1] * Z]);
    const f = Math.min(1.6, 4.3 / R); near.scale.setScalar(f); near.position.set(mid[0] * (1 - f), 0, mid[1] * (1 - f));
    let t = ckS(st.sides + ':' + st.turn, dt) - .3, far = 0, deg = 90, now = 0; for (let i = 0; i < st.sides; i++) { const m = Math.max(0, Math.min(1, t / .5)), r = Math.max(0, Math.min(1, (t - .5) / .25)); far += m; deg -= st.turn * r; if (t > 0 && t < .5) now = 1; else if (t >= .5 && t < .75) now = 2; t -= .75; }
    const w = ink.set(pts, far * Z); pS.root.position.set(w[0], .08 + Math.abs(Math.sin(far * Math.PI * 2)) * .16, w[1]); pS.root.rotation.y = (deg + Math.max(0, Math.min(1, t / .6)) * (((15 - deg) % 360 + 540) % 360 - 180)) * D; pS.st.happy = t > 0 && st.sides * st.turn === 360 ? 1 : 0;
    reps.forEach(r => { r.s.visible = r.x === st.sides; light(r.s.B[1], now === 1); }); turns.forEach(r => { r.s.visible = r.x === st.turn; light(r.s.B[0], now === 2); });
  });

  // ---------------------------------------------------------------- events (to try)
  const n = X.world('event', { floor: '#DDE9F6' }), EV = [['flag', 'when ⚑ clicked', 'looks', 'say [Hello!]'], ['space', 'when [space] key pressed', 'motion', 'change y by (50)'], ['click', 'when this sprite clicked', 'motion', 'turn (360) degrees'], ['message', 'when I receive [bark]', 'looks', 'say [Woof!]']];
  const sN = EV.map(([id, ht, cat, t], i) => { const s = script([['event', ht], [cat, t]], { h: .88 }); s.position.set(-8.3 + (i % 2) * 8.9, i < 2 ? 8.9 : 6.1, -1.5); n.add(s); X.hit('event', s, 'act', id); return s; }), pN = pixel(k, n, [-2.6, 0, 2], { s: 1.7 }), dg = dog(k, 1.5); put(dg, 3.6, 0, 2, 0, -.3); n.add(dg);
  const b1 = P.speech('Hello!', { h: .7 }), b2 = P.speech('Woof!', { h: .7 }); put(b1, .1, 3.1, 2.2); put(b2, 6, 3, 2.2); n.add(b1, b2); k.face(b1, b2); const ckN = clock(k); X.hit('event', pN.root, 'act', 'click'); X.hit('event', dg, 'act', 'message');
  X.beat('event', 'event', .6, { t: [0, 4.3, 0], az: 0, el: 10, d: 22 });
  X.live('event', (st, dt) => {
    const t = ckN(st.did + st.n, dt), on = id => st.did === id, u = Math.max(0, Math.min(1, (t - .2) / .9)); sN.forEach((s, i) => { const me = on(EV[i][0]); s.B.forEach((b, j) => light(b, me && t > j * .2 && (t < 2.4 || k.snap))); });
    b1.visible = on('flag') && t > .25; b2.visible = on('message') && t > .25; pN.body.position.y = on('space') ? 4 * 1.1 * u * (1 - u) : 0; pN.root.rotation.y = on('click') ? -Math.PI * 2 * u * u * (3 - 2 * u) : 0; pN.st.happy = st.did && !on('message') && t > .2 && t < 2.4 ? 1 : 0; dg.position.y = on('message') ? Math.abs(Math.sin(Math.min(1, t) * Math.PI * 2)) * .4 : 0;
  });

  // ---------------------------------------------------------------- two scripts at once, and a message
  const w = X.world('two', { floor: SKY }), W1 = place(w, script([['event', 'when ⚑ clicked'], ['looks', 'say [Hello!] for (2) seconds']], { h: .98 }), [-8.2, 7.9, -1]), W2 = place(w, script([['event', 'when ⚑ clicked'], ['motion', 'move (100) steps']], { h: .98 }), [1.6, 7.9, -1]), W3 = place(w, script([['event', 'when ⚑ clicked'], ['looks', 'say [Hello!] for (2) seconds'], ['event', 'broadcast [go]']], { h: .98 }), [-8.2, 7.9, -1]), W4 = place(w, script([['event', 'when I receive [go]'], ['motion', 'move (100) steps']], { h: .98 }), [1.6, 7.9, -1]);
  const pW = pixel(k, w, [-5.2, 0, 2.2], { s: 1.5, turn: 12 }), dW = dog(k, 1.5); put(dW, -.4, 0, 2.2, 0, Math.PI / 2); w.add(dW); const hW = P.speech('Hello!', { h: .66 }); put(hW, -2.9, 3.4, 2.2); w.add(hW); k.face(hW); k.off(hW); k.off(W3); k.off(W4); const tW = path(k, [[-.4, 2.2], [4.8, 2.2]], '#F2836B'); w.add(tW); const post2 = P.envelope(1.3); w.add(post2); k.off(post2);
  const trot = (b, at, d) => b.to(dW, { x: 4.8 }, at, d, 'lin').to(tW.st, { v: 5.2 }, at, d, 'lin').to(dW, { y: q => Math.abs(Math.sin(q * Math.PI * 5)) * .16 }, at, d, 'lin'), camW = { t: [0, 3.5, 0], az: 0, el: 13, d: 22 };
  X.beat('together', 'two', 4, [{ t: [0, 3.2, 0], az: 20, el: 16, d: 23 }, camW], b => { run(b, W1.B[0], .8, .35); run(b, W2.B[0], .8, .35); run(b, W1.B[1], 1.2, 2); run(b, W2.B[1], 1.2, 1.9); b.show(hW, 1.2, .25); pW.mood(b, 'happy', 1.2); trot(b, 1.2, 1.9); });
  X.beat('message', 'two', 6, camW, b => {
    b.hide([W1, W2], 0, .2).show([W3, W4], .15, .4).hide(hW, 0, .15).set(dW, { x: -.4, y: 0 }, 0).set(tW.st, { v: 0 }, 0); pW.mood(b, 'none', 0); run(b, W3.B[0], .8, .3); run(b, W3.B[1], 1.1, 1.3); b.show(hW, 1.1, .25).hide(hW, 2.35, .2); run(b, W3.B[2], 2.45, .6);
    b.set(post2, { x: -4.4, y: 2.4, z: 2.6 }, 0).show(post2, 2.5, .25).hop(post2, [-.2, 2.8, 2.6], 2.75, .9, 1.4).hide(post2, 3.7, .2); run(b, W4.B[0], 3.6, .35); run(b, W4.B[1], 3.95, 1.5); trot(b, 3.95, 1.5);
  });
}
