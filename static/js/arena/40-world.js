/* Block Arena: the rules of the world.

   Walking, jumping, sliding and falling, rays through the blocks, the robots
   and how they find their way, and the bolts in the air. It draws nothing and
   touches no page, so tools/check_arena.mjs can play whole games without a
   browser. The game hears what happens through world.on(name, detail). */
var EYE = 1.62, TALL = 1.8, HALF_W = 0.3, STEP_UP = 0.56;
var GRAV = 23, JUMP = 8.0, RUN = 7.2, SLIDE = 12.5, PAD_V = 14.2;

var BLASTERS = {
  pulse: { name: "Pulse", note: "Quick and steady", every: 0.115, hurt: 15, mag: 30, load: 1.35, spread: 0.010, kick: 0.012, pellets: 1, range: 90, auto: true, zoom: 0.78, colour: "#2F7BFF" },
  burst: { name: "Burst", note: "Huge up close", every: 0.72, hurt: 12, mag: 6, load: 1.7, spread: 0.055, kick: 0.05, pellets: 9, range: 40, auto: false, zoom: 0.85, colour: "#FF8A1F" },
  scope: { name: "Scope", note: "One shot, far away", every: 0.95, hurt: 95, mag: 5, load: 1.9, spread: 0.0015, kick: 0.06, pellets: 1, range: 140, auto: false, zoom: 0.30, colour: "#7C3AED" },
  rapid: { name: "Rapid", note: "Fastest of all", every: 0.068, hurt: 9, mag: 42, load: 1.2, spread: 0.022, kick: 0.007, pellets: 1, range: 60, auto: true, zoom: 0.82, colour: "#12B886" }
};
var ARMOURY = ["pulse", "burst", "scope", "rapid"];

function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
function turnTo(a, b, k) { var d = b - a; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; return a + clamp(d, -k, k); }

/* --------------------------------------------------------- the way about */
/* Every place a robot can stand, and where it can step, jump or drop to from
   there. Only places that can be reached, and left again, are kept. */
function buildNav(grid) {
  var nodes = [], at = {}, x, y, z, i;
  function free(X, Y, Z) { return !grid.at(X, Y, Z); }
  for (z = 1; z < grid.d - 1; z++) for (x = 1; x < grid.w - 1; x++) for (y = 0; y < grid.h - 3; y++) {
    var b = grid.at(x, y, z);
    if (!b || !free(x, y + 1, z) || !free(x, y + 2, z)) continue;
    at[x + "," + y + "," + z] = nodes.length;
    nodes.push({ i: nodes.length, x: x + 0.5, y: y + (BLOCKS[b].half ? 0.5 : 1), z: z + 0.5, c: [x, y, z], out: [], pad: BLOCKS[b].pad, into: [] });
  }
  function reach(n, X, Z) {
    // the highest place in the next column this one leads to, and the way down
    var best = null;
    for (var Y = 0; Y < grid.h - 3; Y++) {
      var j = at[X + "," + Y + "," + Z];
      if (j === undefined) continue;
      var m = nodes[j], up = m.y - n.y;
      if (up > 1.05) continue;
      if (up > STEP_UP && !free(n.c[0], n.c[1] + 3, n.c[2])) continue;
      if (up < -0.6) {     // nothing in the way of the fall
        var clear = true;
        for (var q = m.c[1] + 1; q <= n.c[1] + 2; q++) if (!free(X, q, Z)) clear = false;
        if (!clear || up < -7) continue;
      }
      best = m;
    }
    return best;
  }
  nodes.forEach(function (n) {
    var c = n.c, side = {};
    [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(function (d) { var m = reach(n, c[0] + d[0], c[2] + d[1]); if (m) { side[d] = m; n.out.push({ to: m.i, up: m.y - n.y, w: 1 }); } });
    [[1, 1], [1, -1], [-1, 1], [-1, -1]].forEach(function (d) {
      var a = side[[d[0], 0]], b2 = side[[0, d[1]]], m = reach(n, c[0] + d[0], c[2] + d[1]);
      if (a && b2 && m && Math.abs(a.y - n.y) < 0.1 && Math.abs(b2.y - n.y) < 0.1 && Math.abs(m.y - n.y) < 0.6) n.out.push({ to: m.i, up: m.y - n.y, w: 1.42 });
    });
  });
  nodes.forEach(function (n) { n.out.forEach(function (e) { nodes[e.to].into.push({ to: n.i, up: e.up, w: e.w }); }); });
  function flood(start, key) { var seen = new Uint8Array(nodes.length), q = [start]; seen[start] = 1; while (q.length) nodes[q.pop()][key].forEach(function (e) { if (!seen[e.to]) { seen[e.to] = 1; q.push(e.to); } }); return seen; }
  // start from open ground near a corner of the map
  var best = 0, bd = 1e9;
  nodes.forEach(function (n) { if (n.y !== GROUND) return; var d = Math.abs(n.x - 5) + Math.abs(n.z - 22); if (d < bd) { bd = d; best = n.i; } });
  var a = flood(best, "out"), b3 = flood(best, "into");
  nodes.forEach(function (n) { n.ok = !!(a[n.i] && b3[n.i]); n.out = n.out.filter(function (e) { return a[e.to] && b3[e.to]; }); });
  var good = nodes.filter(function (n) { return n.ok; });
  return { nodes: nodes, good: good, at: at };
}

/* How far every place is from one place, so any robot can walk downhill to it. */
function fieldTo(nav, target, out) {
  var N = nav.nodes, f = out || new Float32Array(N.length), q = [target], h = 0;
  f.fill(1e9); f[target] = 0;
  while (h < q.length) {
    var n = N[q[h++]], d = f[n.i];
    for (var k = 0; k < n.into.length; k++) { var e = n.into[k], c = d + e.w + (e.up > STEP_UP ? 0.8 : 0); if (N[e.to].ok && c < f[e.to] - 0.01) { f[e.to] = c; q.push(e.to); } }
  }
  return f;
}

/* ------------------------------------------------------------- the world */
function World(map, o) {
  this.map = map; this.grid = map.grid; this.nav = map.nav || (map.nav = buildNav(map.grid));
  this.o = o || {}; this.rnd = this.o.rnd || Math.random; this.on = this.o.on || function () {};
  this.t = 0; this.bots = []; this.bolts = []; this.bits = []; this.trails = []; this.flashes = [];
  this.threat = 1; this.hold = 0; this.slow = 1; this.nextId = 1; this.flow = null; this.flowT = 0;
  this.p = { x: 24, y: GROUND, z: 24, vx: 0, vy: 0, vz: 0, yaw: 0, pitch: 0, hp: 100, ground: false, slide: 0, slideCd: 0, hurtT: -9, out: 0, lift: 0, bob: 0, coyote: 0, wish: 0,
             gun: "pulse", ammo: {}, cool: 0, load: 0, kick: 0, zoom: 0, shots: 0, hits: 0, heat: 0, fall: 0 };
  this.keys = { x: 0, z: 0, jump: false, slide: false, fire: false, zoom: false };
  ARMOURY.forEach(function (g) { this.p.ammo[g] = BLASTERS[g].mag; }, this);
}
World.prototype = {
  /* The top of the highest block a box touches, or -1. */
  touch: function (x0, y0, z0, x1, y1, z1) {
    var g = this.grid, top = -1;
    for (var y = Math.floor(y0); y <= Math.floor(y1); y++) for (var z = Math.floor(z0); z <= Math.floor(z1); z++) for (var x = Math.floor(x0); x <= Math.floor(x1); x++) {
      var b = g.at(x, y, z);
      if (!b) { if (x < 0 || z < 0 || x >= W || z >= D) top = 99; continue; }
      var t = y + (BLOCKS[b].half ? 0.5 : 1);
      if (y1 > y && y0 < t - 1e-4) top = Math.max(top, t);
    }
    return top;
  },
  body: function (e, x, y, z) { var w = e.w || HALF_W, h = e.h || TALL; return this.touch(x - w, y, z - w, x + w, y + h, z + w); },
  /* Moves a body, sliding along walls and stepping up half blocks. */
  move: function (e, dt) {
    var hit = false, self = this;
    function go(dx, dz) {
      var nx = e.x + dx, nz = e.z + dz, top = self.body(e, nx, e.y, nz);
      if (top < 0) { e.x = nx; e.z = nz; return; }
      var up = top - e.y;
      if (up <= STEP_UP && (e.ground || e.vy <= 0) && self.body(e, nx, top + 0.001, nz) < 0) { e.lift = Math.min(0.6, (e.lift || 0) + up); e.x = nx; e.z = nz; e.y = top + 0.001; e.ground = true; e.vy = 0; return; }
      hit = true;
      if (dx) e.vx = 0; else e.vz = 0;
    }
    if (e.vx) go(e.vx * dt, 0);
    if (e.vz) go(0, e.vz * dt);
    var was = e.ground, vy = e.vy;
    e.vy -= GRAV * dt;
    var ny = e.y + e.vy * dt, t = this.body(e, e.x, ny, e.z);
    e.ground = false;
    if (t < 0) e.y = ny;
    else if (e.vy <= 0) { e.y = Math.min(t, e.y + 0.6); e.ground = true; e.vy = 0; if (!was) e.fall = -vy; } else e.vy = 0;
    if (e.y < -4) { e.y = GROUND + 6; e.vy = 0; }
    if (e.lift > 0) e.lift = Math.max(0, e.lift - dt * 5);
    return hit;
  },
  /* The first block along a line: how far, and which way its side faces. */
  ray: function (ox, oy, oz, dx, dy, dz, max) {
    var g = this.grid, x = Math.floor(ox), y = Math.floor(oy), z = Math.floor(oz), t = 0, n = 1;
    var sx = dx > 0 ? 1 : -1, sy = dy > 0 ? 1 : -1, sz = dz > 0 ? 1 : -1;
    var ax = Math.abs(1 / (dx || 1e-9)), ay = Math.abs(1 / (dy || 1e-9)), az = Math.abs(1 / (dz || 1e-9));
    var tx = (dx > 0 ? x + 1 - ox : ox - x) * ax, ty = (dy > 0 ? y + 1 - oy : oy - y) * ay, tz = (dz > 0 ? z + 1 - oz : oz - z) * az;
    while (t <= max) {
      var b = g.at(x, y, z);
      if (b) {
        if (!BLOCKS[b].half) return { t: t, side: n, sx: sx, sy: sy, sz: sz };
        var hy = oy + dy * t, out = Math.min(tx, ty, tz);
        if (hy <= y + 0.5 && t > 0) return { t: t, side: n, sx: sx, sy: sy, sz: sz };
        if (dy < 0) { var tt = (y + 0.5 - oy) / dy; if (tt >= t && tt <= out) return { t: tt, side: 1, sx: sx, sy: sy, sz: sz }; }
      }
      if (tx < ty && tx < tz) { t = tx; tx += ax; x += sx; n = 0; } else if (ty < tz) { t = ty; ty += ay; y += sy; n = 1; } else { t = tz; tz += az; z += sz; n = 2; }
      if (y > H + 30 || y < -2 || x < -1 || z < -1 || x > W || z > D) return null;
    }
    return null;
  },
  sees: function (ax, ay, az, bx, by, bz) {
    var dx = bx - ax, dy = by - ay, dz = bz - az, l = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1e-6, r = this.ray(ax, ay, az, dx / l, dy / l, dz / l, l);
    return !r || r.t >= l - 0.05;
  },
  nodeAt: function (x, y, z) {
    var X = Math.floor(x), Z = Math.floor(z), best = null, bd = 1e9;
    for (var a = -1; a <= 1; a++) for (var b = -1; b <= 1; b++) for (var Y = Math.max(0, Math.floor(y) - 3); Y <= Math.floor(y + 0.1); Y++) {
      var i = this.nav.at[(X + a) + "," + Y + "," + (Z + b)];
      if (i === undefined) continue;
      var n = this.nav.nodes[i];
      if (!n.ok) continue;
      var d = Math.abs(n.x - x) + Math.abs(n.z - z) + Math.abs(n.y - y) * 1.5;
      if (d < bd) { bd = d; best = n; }
    }
    return best;
  },
  /* A place to stand between two distances of the player, in view if asked. */
  spot: function (near, far, view, apart) {
    var p = this.p, good = this.nav.good, best = null, bs = -1e9;
    for (var i = 0; i < 70; i++) {
      var n = good[Math.floor(this.rnd() * good.length)], dx = n.x - p.x, dz = n.z - p.z, d = Math.sqrt(dx * dx + dz * dz), s = this.rnd() * 3;
      if (n.pad) continue;
      if (d < near) s -= (near - d) * 3; if (d > far) s -= (d - far) * 1.2;
      if (view) {
        if (this.sees(p.x, p.y + EYE, p.z, n.x, n.y + 1.4, n.z)) s += 9;
        var a = Math.atan2(-dx, -dz) - p.yaw; while (a > Math.PI) a -= 6.2832; while (a < -Math.PI) a += 6.2832;
        s -= Math.abs(a) * 1.2;
      }
      for (var k = 0; k < this.bots.length; k++) { var b = this.bots[k], q = Math.hypot(b.x - n.x, b.z - n.z); if (q < (apart || 5)) s -= ((apart || 5) - q) * 2.2; }
      if (s > bs) { bs = s; best = n; }
    }
    return best;
  },
  /* The best place for a boss: open ground, in the player's view, not too near. */
  bossSpot: function () {
    var self = this, p = this.p, nav = this.nav, best = null, bs = -1e9;
    nav.good.forEach(function (n) {
      if (n.y > GROUND + 3.2 || n.pad) return;
      var d = Math.hypot(n.x - p.x, n.z - p.z);
      if (d < 7 || d > 30) return;
      var ok = 0, a, b, y, X = n.c[0], Z = n.c[2], base = Math.ceil(n.y);
      for (a = -2; a <= 2; a++) for (b = -2; b <= 2; b++) {
        var clear = true;
        for (y = base; y < base + 6; y++) if (self.grid.at(X + a, y, Z + b)) { clear = false; break; }
        if (clear && nav.at[(X + a) + "," + n.c[1] + "," + (Z + b)] !== undefined) ok++; else if (!clear && Math.abs(a) < 2 && Math.abs(b) < 2) ok -= 20;
      }
      var s = ok * 1.2 - Math.abs(d - 13);
      if (s + 24 > bs) { s += (self.sees(p.x, p.y + EYE, p.z, n.x, n.y + 2, n.z) ? 12 : 0) + (self.sees(p.x, p.y + EYE, p.z, n.x, n.y + 4.4, n.z) ? 12 : 0); if (s > bs) { bs = s; best = n; } }
    });
    return best || this.spot(8, 20, true, 4);
  },
  /* ---------------------------------------------------------- the player */
  place: function () {
    var s = this.spot(0, 99, false, 14), p = this.p, best = s, bs = -1e9;
    for (var i = 0; i < 40; i++) {
      var n = this.nav.good[Math.floor(this.rnd() * this.nav.good.length)], c = Math.hypot(n.x - 24, n.z - 24), v = (c > 13 && c < 21 ? 6 : 0) + (n.y === GROUND ? 4 : 0) + this.rnd() * 2;
      if (n.pad) continue;
      for (var k = 0; k < this.bots.length; k++) v -= Math.max(0, 10 - Math.hypot(this.bots[k].x - n.x, this.bots[k].z - n.z));
      if (v > bs) {
        // face the way with the longest view
        bs = v; best = n;
      }
    }
    p.x = best.x; p.y = best.y; p.z = best.z; p.vx = p.vy = p.vz = 0; p.pitch = 0; p.slide = 0; p.out = 0; p.hp = 100;
    var far = -1;
    for (i = 0; i < 16; i++) {
      var a = i / 16 * 6.2832, r = this.ray(p.x, p.y + EYE, p.z, -Math.sin(a), 0, -Math.cos(a), 60), t = r ? r.t : 60, mid = Math.atan2(-(24 - p.x), -(24 - p.z)), df = Math.abs(Math.atan2(Math.sin(a - mid), Math.cos(a - mid)));
      if (t - df * 6 > far) { far = t - df * 6; p.yaw = a; }
    }
  },
  walk: function (dt) {
    var p = this.p, k = this.keys, s = Math.sin(p.yaw), c = Math.cos(p.yaw), wx = k.x * c + k.z * s, wz = -k.x * s + k.z * c, l = Math.hypot(wx, wz);
    if (l > 1) { wx /= l; wz /= l; }
    p.wish = Math.min(1, l);
    p.slideCd = Math.max(0, p.slideCd - dt); p.slide = Math.max(0, p.slide - dt);
    if (k.slide && p.slideCd <= 0 && l > 0.1 && p.ground) {
      p.slide = 0.55; p.slideCd = 1.1; p.vx = wx * SLIDE; p.vz = wz * SLIDE; this.on("slide");
    }
    var speed = RUN * (p.zoom > 0.5 ? 0.62 : 1), vx = wx * speed, vz = wz * speed, acc = p.slide > 0 ? 2.2 : p.ground ? 13 : 3.6;
    if (!p.ground && Math.hypot(p.vx, p.vz) > speed && l > 0.1) { var h = Math.hypot(p.vx, p.vz); vx = wx * h * 0.995; vz = wz * h * 0.995; }
    var f = 1 - Math.exp(-acc * dt);
    p.vx += (vx - p.vx) * f; p.vz += (vz - p.vz) * f;
    p.coyote = p.ground ? 0.1 : Math.max(0, p.coyote - dt);
    if (k.jump && p.coyote > 0 && p.vy <= 0.1) { p.vy = JUMP; p.ground = false; p.coyote = 0; this.on("jump"); }
    var air = !p.ground;
    this.move(p, dt);
    if (p.ground && air && p.fall > 4) this.on("land", p.fall);
    var v = Math.hypot(p.vx, p.vz);
    if (p.ground && v > 1) { var b = p.bob; p.bob += v * dt * 1.55; if (Math.floor(b / Math.PI) !== Math.floor(p.bob / Math.PI)) this.on("step"); }
    // a jump pad underfoot throws you up
    if (p.ground) {
      var id = this.grid.at(Math.floor(p.x), Math.floor(p.y - 0.1), Math.floor(p.z));
      if (id && BLOCKS[id].pad) { p.vy = PAD_V; p.ground = false; p.coyote = 0; this.on("pad"); }
    }
    // health comes back after a few quiet seconds
    if (this.t - p.hurtT > 3.5 && p.hp < 100) p.hp = Math.min(100, p.hp + 28 * dt);
  },
  gun: function () { return BLASTERS[this.p.gun]; },
  swap: function (g) { var p = this.p; if (g === p.gun || !BLASTERS[g]) return; p.gun = g; p.load = 0; p.cool = 0.28; p.zoom = 0; p.raise = 0.28; this.on("swap", g); },
  reload: function () { var p = this.p, g = this.gun(); if (p.load > 0 || p.ammo[p.gun] >= g.mag) return; p.load = g.load; this.on("reload"); },
  aim: function () { var p = this.p, cp = Math.cos(p.pitch); return [-Math.sin(p.yaw) * cp, Math.sin(p.pitch), -Math.cos(p.yaw) * cp]; },
  /* The robot nearest the middle of the view, within an angle, that can be seen. */
  nearest: function (angle, range) {
    var p = this.p, d = this.aim(), best = null, bc = Math.cos(angle);
    for (var i = 0; i < this.bots.length; i++) {
      var b = this.bots[i];
      if (b.gone || b.fresh > 0.4) continue;
      var bx = b.x - p.x, by = b.y + b.h * 0.6 - p.y - EYE, bz = b.z - p.z, l = Math.sqrt(bx * bx + by * by + bz * bz);
      if (l > (range || 60)) continue;
      // a big or close robot fills more of the view
      var c = (bx * d[0] + by * d[1] + bz * d[2]) / l + (1 - Math.cos(Math.atan2(b.w, l)));
      if (c > bc && this.sees(p.x, p.y + EYE, p.z, b.x, b.y + b.h * 0.6, b.z)) { bc = c; best = b; }
    }
    return best;
  },
  shoot: function () {
    var p = this.p, g = this.gun();
    if (p.cool > 0 || p.load > 0) return;
    if (p.ammo[p.gun] <= 0) { this.reload(); return; }
    p.ammo[p.gun] -= 1; p.cool = g.every; p.shots += 1; p.kick = Math.min(1, p.kick + 0.55 + g.kick * 6); p.heat = Math.min(1, p.heat + 0.16);
    this.hold = Math.min(this.hold, 0.25);
    var d = this.aim(), help = this.o.help ? this.nearest(this.o.help, g.range) : null, ox = p.x, oy = p.y + EYE - p.lift, oz = p.z;
    if (help) { var hx = help.x - ox, hy = clamp(oy + d[1] * Math.hypot(help.x - ox, help.z - oz), help.y + 0.2, help.y + help.h - 0.1) - oy, hz = help.z - oz, hl = Math.sqrt(hx * hx + hy * hy + hz * hz); d = [hx / hl, hy / hl, hz / hl]; }
    var hits = {}, spread = g.spread * (p.zoom > 0.6 ? 0.45 : 1) * (1 + p.heat * 0.8) * (p.ground ? 1 : 1.35);
    for (var n = 0; n < g.pellets; n++) {
      var a = this.rnd() * 6.2832, r = Math.sqrt(this.rnd()) * spread, up = [0, 1, 0], rx = d[2], rz = -d[0], rl = Math.hypot(rx, rz) || 1; rx /= rl; rz /= rl;
      var ux = -rz * d[1], uy = rz * d[0] - rx * d[2], uz = rx * d[1];
      var q = [d[0] + rx * Math.cos(a) * r + ux * Math.sin(a) * r, d[1] + uy * Math.sin(a) * r, d[2] + rz * Math.cos(a) * r + uz * Math.sin(a) * r], ql = Math.hypot(q[0], q[1], q[2]);
      q[0] /= ql; q[1] /= ql; q[2] /= ql;
      var wall = this.ray(ox, oy, oz, q[0], q[1], q[2], g.range), t = wall ? wall.t : g.range, who = null, head = false;
      for (var i = 0; i < this.bots.length; i++) {
        var b = this.bots[i]; if (b.gone) continue;
        var h = this.hitBox(ox, oy, oz, q, b);
        if (h !== null && h < t) { t = h; who = b; head = oy + q[1] * h > b.y + b.h * 0.76; }
      }
      this.trails.push({ x: ox, y: oy, z: oz, d: q, t: t, at: 1.1, wall: who ? null : wall, gun: p.gun, skip: n % 3 !== 0 && g.pellets > 1 });
      if (who) { var far = g.pellets > 1 ? clamp(1.35 - t / 26, 0.25, 1) : 1; if (!hits[who.id]) hits[who.id] = { b: who, n: 0, head: false }; hits[who.id].n += g.hurt * far * (head ? 1.5 : 1); hits[who.id].head = hits[who.id].head || head; }
    }
    this.on("shot", p.gun);
    var self = this, any = false;
    Object.keys(hits).forEach(function (id) { any = true; self.hit(hits[id].b, hits[id].n, hits[id].head); });
    if (any) p.hits += 1;
    if (p.ammo[p.gun] <= 0) this.reload();
  },
  hitBox: function (ox, oy, oz, d, b) {
    var w = b.w + 0.06, lo = 0.05, hi = 999, a, i, o = [ox, oy, oz], mn = [b.x - w, b.y, b.z - w], mx = [b.x + w, b.y + b.h + 0.04, b.z + w];
    for (i = 0; i < 3; i++) {
      if (Math.abs(d[i]) < 1e-7) { if (o[i] < mn[i] || o[i] > mx[i]) return null; continue; }
      var t1 = (mn[i] - o[i]) / d[i], t2 = (mx[i] - o[i]) / d[i]; if (t1 > t2) { a = t1; t1 = t2; t2 = a; }
      lo = Math.max(lo, t1); hi = Math.min(hi, t2); if (lo > hi) return null;
    }
    return lo;
  },
  hit: function (b, n, head) {
    if (b.gone) return;
    if (b.shield) { b.flash = 0.6; this.on("shielded", b); return; }
    b.hp -= n; b.flash = 1; b.hurtT = this.t;
    if (b.kind !== "boss") { b.dodge = 0.9; b.side = this.rnd() < 0.5 ? -1 : 1; if (b.kind === "answer") b.rush = 1.6; }
    this.on("hit", { b: b, n: n, head: head, ko: b.hp <= 0 });
    if (b.hp <= 0) this.ko(b, head);
  },
  ko: function (b, head) { if (b.gone) return; b.gone = true; this.burst(b); this.on("ko", { b: b, head: head }); },
  /* A robot falls into blocks. */
  burst: function (b, quiet) {
    var n = b.kind === "boss" ? 130 : quiet ? 14 : 34, s = b.h / 1.85;
    for (var i = 0; i < n; i++) this.bit(b.x + (this.rnd() - 0.5) * 0.7 * s, b.y + this.rnd() * b.h, b.z + (this.rnd() - 0.5) * 0.7 * s, (this.rnd() - 0.5) * 8 * Math.sqrt(s), 2 + this.rnd() * 6.5 * Math.sqrt(s), (this.rnd() - 0.5) * 8 * Math.sqrt(s),
      (0.07 + this.rnd() * 0.13) * Math.sqrt(s), i % 4 === 0 ? [1, 1, 1] : i % 5 === 0 ? [0.12, 0.14, 0.2] : b.rgb, 1.1 + this.rnd() * 0.9, i % 7 === 0 ? 1 : 0);
    this.flashes.push({ x: b.x, y: b.y + b.h * 0.55, z: b.z, r: 2.2 * s, t: 0.25, max: 0.25, c: b.rgb });
  },
  bit: function (x, y, z, vx, vy, vz, s, c, life, glow) { if (this.bits.length > 420) this.bits.shift(); this.bits.push({ x: x, y: y, z: z, vx: vx, vy: vy, vz: vz, s: s, c: c, t: life, max: life, g: glow || 0, r: this.rnd() * 6, q: (this.rnd() - 0.5) * 12 }); },
  /* ---------------------------------------------------------- the robots */
  add: function (kind, o) {
    o = o || {};
    var big = kind === "boss" ? 3 : 1, n = o.at || this.spot(o.near || 9, o.far || 22, o.view, o.apart), b = {
      id: this.nextId++, kind: kind, x: n.x, y: n.y, z: n.z, vx: 0, vy: 0, vz: 0, yaw: this.rnd() * 6.28, w: 0.34 * big, h: 1.86 * big, hp: o.hp || (kind === "boss" ? 520 : kind === "rival" ? 62 : 56), rgb: o.rgb || [1, 0.3, 0.3],
      letter: o.letter, i: o.i, look: o.look, ground: true, walk: this.rnd() * 6, flash: 0, fresh: 0.7, dodge: 0, side: 1, rush: 0, goal: null, think: 0, cool: 1 + this.rnd() * 1.6, shots: 0, stuck: 0, lift: 0, tag: o.tag, shield: !!o.shield, home: n
    };
    b.max = b.hp;
    this.bots.push(b);
    return b;
  },
  clear: function (kind, quiet) { var self = this; this.bots.forEach(function (b) { if (!b.gone && (!kind || b.kind === kind)) { b.gone = true; if (!quiet) self.burst(b, true); } }); },
  steer: function (b, f, dt, speed) {
    // walk to the next place on the way
    var n = this.nodeAt(b.x, b.y, b.z);
    if (!n || !f) return false;
    if (!b.next || b.nextFrom !== n.i || this.t > b.nextT) {
      var best = null, bd = f[n.i];
      for (var k = 0; k < n.out.length; k++) { var e = n.out[k], v = f[e.to] + e.w * 0.2; if (v < bd) { bd = v; best = e; } }
      b.next = best; b.nextFrom = n.i; b.nextT = this.t + 0.8;
    }
    if (!b.next) return false;
    var m = this.nav.nodes[b.next.to], dx = m.x - b.x, dz = m.z - b.z, l = Math.hypot(dx, dz) || 1e-6;
    b.vx = dx / l * speed; b.vz = dz / l * speed;
    if (m.y - b.y > STEP_UP && b.ground && l < 1.35) { b.vy = JUMP; b.ground = false; }
    return true;
  },
  brain: function (b, dt) {
    var p = this.p, dx = p.x - b.x, dz = p.z - b.z, dist = Math.hypot(dx, dz), hot = this.threat, fast = this.o.pace || 1, to = Math.atan2(-dx, -dz), speed;
    b.fresh = Math.max(0, b.fresh - dt); b.flash = Math.max(0, b.flash - dt * 5); b.dodge = Math.max(0, b.dodge - dt); b.rush = Math.max(0, b.rush - dt);
    b.cool -= dt; b.think -= dt;
    if (this.o.calm) b.dodge = 0;
    if (b.kind === "boss") {
      b.yaw = turnTo(b.yaw, to, dt * 1.6); b.walk += dt * 2;
      if (!b.shield && b.cool <= 0 && !this.o.peace && this.hold <= 0 && !p.out) {
        b.cool = 1.5 / fast; b.throwT = this.t;
        for (var q = -2; q <= 2; q++) this.fire(b, q * 0.16, 12, 14);
      }
      return;
    }
    if (b.kind === "answer") {
      speed = (3.5 + hot * 0.35 + (b.rush > 0 ? 1.4 : 0)) * fast;
      if (b.think <= 0 || !b.field) {
        // now and then stand still and look about; otherwise off to somewhere new
        b.rest = b.field && !b.rest && this.rnd() < 0.38 && b.rush <= 0 ? 0.8 + this.rnd() * 1.4 : 0;
        b.think = b.rest || 3 + this.rnd() * 3.5;
        if (!b.rest || !b.field) b.field = fieldTo(this.nav, this.spot(7, 24, false, 6).i, b.field);
      }
      if (b.rest && b.rush <= 0) { b.vx *= 0.8; b.vz *= 0.8; b.yaw = turnTo(b.yaw, to, dt * 5); }
      else if (!this.steer(b, b.field, dt, speed)) b.think = 0;
    } else {
      speed = (3.7 + hot * 0.4) * fast;
      var see = dist < 26 && this.sees(b.x, b.y + 1.5, b.z, p.x, p.y + 1.3, p.z);
      if (p.out) see = false;
      if (see && dist < 15) {
        // circle the player, and keep some distance
        if (b.think <= 0) { b.think = 0.9 + this.rnd() * 1.2; b.side = this.rnd() < 0.5 ? -1 : 1; }
        var bx = -dz / dist * b.side, bz = dx / dist * b.side, push = dist < 6 ? -0.8 : dist > 11 ? 0.6 : 0, vx = bx + dx / dist * push, vz = bz + dz / dist * push, l = Math.hypot(vx, vz) || 1;
        b.vx = vx / l * speed * 0.8; b.vz = vz / l * speed * 0.8;
        // not over an edge
        var n = this.nodeAt(b.x + b.vx * 0.25, b.y, b.z + b.vz * 0.25);
        if (!n || Math.abs(n.y - b.y) > 1.1) { b.side *= -1; b.vx = b.vz = 0; }
      } else this.steer(b, this.flow, dt, speed);
      if (see) b.yaw = turnTo(b.yaw, to, dt * 7);
      if (see && b.cool <= 0 && this.hold <= 0 && !this.o.peace && b.fresh <= 0) {
        b.shots = b.shots > 0 ? b.shots - 1 : 1 + Math.floor(hot / 2); b.cool = b.shots > 0 ? 0.24 : (clamp(2.3 - hot * 0.22, 0.9, 3) + this.rnd() * 0.8) / fast;
        this.fire(b, 0, 12 + hot * 1.4, 7 + hot);
      }
    }
    if (b.dodge > 0 && b.kind === "answer") { var s = b.side * 2.2; b.vx += -dz / (dist || 1) * s; b.vz += dx / (dist || 1) * s; if (b.ground && this.rnd() < dt * 2.2) { b.vy = JUMP * 0.86; b.ground = false; } }
    var ox = b.x, oz = b.z, moving = Math.hypot(b.vx, b.vz);
    this.move(b, dt);
    var went = Math.hypot(b.x - ox, b.z - oz) / (dt || 1);
    if (moving > 1 && went < 0.5) { b.stuck += dt; if (b.stuck > 0.35 && b.ground) { b.vy = JUMP; b.ground = false; } if (b.stuck > 1.6) { b.think = 0; b.field = null; b.side *= -1; b.stuck = 0; b.next = null; } } else b.stuck = Math.max(0, b.stuck - dt * 2);
    b.walk += went * dt * 2.5; b.speed = went;
    if (moving > 0.6 && !(b.kind === "rival" && b.cool > -1 && dist < 15)) b.yaw = turnTo(b.yaw, Math.atan2(-b.vx, -b.vz), dt * 8);
  },
  fire: function (b, turn, v, hurt) {
    var p = this.p, big = b.h / 1.86, r = 0.42 * big, sx = b.x - Math.sin(b.yaw) * r + Math.cos(b.yaw) * 0.3 * big, sz = b.z - Math.cos(b.yaw) * r - Math.sin(b.yaw) * 0.3 * big, sy = b.y + 1.18 * big;
    var dx = p.x - sx, dy = p.y + 1.1 - sy, dz = p.z - sz, l = Math.hypot(dx, dy, dz) || 1, miss = 0.075;
    var a = Math.atan2(dx, dz) + turn + (this.rnd() - 0.5) * miss, h = Math.hypot(dx, dz) / l, y = dy / l + (this.rnd() - 0.5) * miss;
    this.bolts.push({ x: sx, y: sy, z: sz, vx: Math.sin(a) * h * v, vy: y * v, vz: Math.cos(a) * h * v, t: 3.2, hurt: hurt, s: b.kind === "boss" ? 0.34 : 0.17, from: b });
    this.on("rivalShot", b);
  },
  hurt: function (n, x, z) {
    var p = this.p;
    if (p.out || this.hold > 0) return;
    p.hp -= n; p.hurtT = this.t;
    this.on("hurt", { n: n, a: Math.atan2(-(x - p.x), -(z - p.z)) - p.yaw });
    if (p.hp <= 0) { p.hp = 0; p.out = 2.2; this.on("out"); }
  },
  /* --------------------------------------------------------- every moment */
  step: function (dt) {
    dt = Math.min(dt, 0.1);
    var n = Math.max(1, Math.ceil(dt * 60)), i;
    for (i = 0; i < n; i++) this.tick(dt / n);
  },
  tick: function (real) {
    var dt = real * this.slow, p = this.p, i, self = this;
    this.t += dt;
    this.hold = Math.max(0, this.hold - dt);
    p.cool = Math.max(0, p.cool - dt); p.kick = Math.max(0, p.kick - dt * 7); p.heat = Math.max(0, p.heat - dt * 1.6); p.raise = Math.max(0, (p.raise || 0) - dt);
    p.zoom = clamp(p.zoom + (this.keys.zoom && p.load <= 0 && !p.out ? 1 : -1) * real * 7, 0, 1);
    if (p.load > 0) { p.load -= dt; if (p.load <= 0) { p.load = 0; p.ammo[p.gun] = this.gun().mag; this.on("loaded"); } }
    if (p.out > 0) { p.out -= dt; if (p.out <= 0) { this.place(); this.hold = Math.max(this.hold, 1.6); this.on("back"); } }
    else if (this.slow > 0.5) {
      this.walk(dt);
      if (this.keys.fire && (this.gun().auto || !this.pulled)) { this.shoot(); this.pulled = true; }
      if (!this.keys.fire) this.pulled = false;
    }
    // the way to the player, worked out a few times a second and shared
    if (this.t > this.flowT) { this.flowT = this.t + 0.45; var at = this.nodeAt(p.x, p.y, p.z); if (at) this.flow = fieldTo(this.nav, at.i, this.flow); }
    for (i = 0; i < this.bots.length; i++) if (!this.bots[i].gone) this.brain(this.bots[i], dt);
    if (this.bots.some(function (b) { return b.gone; })) this.bots = this.bots.filter(function (b) { return !b.gone; });
    this.bolts = this.bolts.filter(function (b) {
      b.x += b.vx * dt; b.y += b.vy * dt; b.z += b.vz * dt; b.t -= dt;
      if (b.t <= 0) return false;
      if (self.touch(b.x, b.y, b.z, b.x, b.y, b.z) >= 0) { for (var k = 0; k < 4; k++) self.bit(b.x - b.vx * 0.02, b.y, b.z - b.vz * 0.02, (self.rnd() - 0.5) * 4, self.rnd() * 3, (self.rnd() - 0.5) * 4, 0.06, [1, 0.35, 0.25], 0.4, 1); return false; }
      var m = HALF_W + b.s;
      if (!p.out && Math.abs(b.x - p.x) < m && Math.abs(b.z - p.z) < m && b.y > p.y - b.s && b.y < p.y + (p.slide > 0 ? 1.1 : TALL) + b.s) { self.hurt(b.hurt, b.from.x, b.from.z); return false; }
      return true;
    });
    this.trails = this.trails.filter(function (b) {
      b.at += 170 * dt;
      if (b.at < b.t) return true;
      if (b.wall) for (var k = 0; k < (b.skip ? 1 : 4); k++) { var w = b.wall, nx = w.side === 0 ? -w.sx : 0, ny = w.side === 1 ? -w.sy : 0, nz = w.side === 2 ? -w.sz : 0; self.bit(b.x + b.d[0] * (b.t - 0.05), b.y + b.d[1] * (b.t - 0.05), b.z + b.d[2] * (b.t - 0.05), nx * 3 + (self.rnd() - 0.5) * 3, ny * 3 + self.rnd() * 2.5, nz * 3 + (self.rnd() - 0.5) * 3, 0.05, k % 2 ? [1, 1, 1] : [0.6, 0.9, 1], 0.35, 1); }
      return false;
    });
    this.bits = this.bits.filter(function (b) {
      b.t -= dt; if (b.t <= 0) return false;
      b.vy -= 17 * dt; b.x += b.vx * dt; b.z += b.vz * dt;
      var y = b.y + b.vy * dt;
      if (b.vy < 0 && self.touch(b.x, y - b.s / 2, b.z, b.x, y, b.z) >= 0) { b.vy = -b.vy * 0.35; b.vx *= 0.6; b.vz *= 0.6; b.q *= 0.5; } else b.y = y;
      b.r += b.q * dt;
      return true;
    });
    this.flashes = this.flashes.filter(function (f) { f.t -= dt; return f.t > 0; });
  }
};
