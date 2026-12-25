/* Typing Expert: drawing tools.

   A little WebGL 2, written for this page: matrices, programs, and the shapes
   that everything here is made of. Keys, islands, towers and space rocks are
   all the same rounded cap; hands are capsules and one smooth palm. */

/* ------------------------------------------------------------- vectors */
function v3(x, y, z) { return [x, y, z]; }
function add3(a, b) { return [a[0] + b[0], a[1] + b[1], a[2] + b[2]]; }
function sub3(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
function mul3(a, k) { return [a[0] * k, a[1] * k, a[2] * k]; }
function dot3(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
function cross3(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
function len3(a) { return Math.sqrt(dot3(a, a)); }
function norm3(a) { var l = len3(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }
function mix3(a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }
function lerp(a, b, t) { return a + (b - a) * t; }
function ease(t) { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); }
/* A colour written as "#rrggbb", as light rather than as paint. */
function lin(hex) {
  var n = parseInt(hex.slice(1), 16);
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255].map(function (c) { return Math.pow(c / 255, 2.2); });
}

/* ------------------------------------------------------------ matrices */
function mat() { return new Float32Array(16); }
function mulM(o, a, b) {
  for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3];
  return o;
}
/* shift slides the picture up or down without tilting it, to leave room for the words. */
/* up and across slide the finished picture, so that the keyboard can sit in one part of it. */
function lens(o, fov, aspect, near, far, up, across) {
  var f = 1 / Math.tan(fov / 2), nf = 1 / (near - far);
  o.fill(0); o[0] = f / aspect; o[5] = f; o[8] = -(across || 0); o[9] = -(up || 0); o[10] = (far + near) * nf; o[11] = -1; o[14] = 2 * far * near * nf;
  return o;
}
function lookAt(o, eye, at, roll) {
  var b = norm3(sub3(eye, at)), r = norm3(cross3([Math.sin(roll || 0), Math.cos(roll || 0), 0], b)), u = cross3(b, r);
  o[0] = r[0]; o[4] = r[1]; o[8] = r[2]; o[1] = u[0]; o[5] = u[1]; o[9] = u[2]; o[2] = b[0]; o[6] = b[1]; o[10] = b[2]; o[3] = o[7] = o[11] = 0;
  o[12] = -dot3(r, eye); o[13] = -dot3(u, eye); o[14] = -dot3(b, eye); o[15] = 1;
  return o;
}
/* Turn about z, then x, then y, and move. */
function placeM(o, x, y, z, ry, rx, rz) {
  var cy = Math.cos(ry || 0), sy = Math.sin(ry || 0), cx = Math.cos(rx || 0), sx = Math.sin(rx || 0), cz = Math.cos(rz || 0), sz = Math.sin(rz || 0);
  o[0] = cy * cz + sy * sx * sz; o[1] = cx * sz; o[2] = -sy * cz + cy * sx * sz; o[3] = 0;
  o[4] = -cy * sz + sy * sx * cz; o[5] = cx * cz; o[6] = sy * sz + cy * sx * cz; o[7] = 0;
  o[8] = sy * cx; o[9] = -sx; o[10] = cy * cx; o[11] = 0; o[12] = x; o[13] = y; o[14] = z; o[15] = 1;
  return o;
}
function mulP(m, p) { return [m[0] * p[0] + m[4] * p[1] + m[8] * p[2] + m[12], m[1] * p[0] + m[5] * p[1] + m[9] * p[2] + m[13], m[2] * p[0] + m[6] * p[1] + m[10] * p[2] + m[14]]; }
function mulP4(m, p) { var w = m[3] * p[0] + m[7] * p[1] + m[11] * p[2] + m[15], q = mulP(m, p); return [q[0], q[1], q[2], w]; }
/* The inverse of a matrix that only turns and moves. */
function undoP(m, p) { var d = [p[0] - m[12], p[1] - m[13], p[2] - m[14]]; return [m[0] * d[0] + m[1] * d[1] + m[2] * d[2], m[4] * d[0] + m[5] * d[1] + m[6] * d[2], m[8] * d[0] + m[9] * d[1] + m[10] * d[2]]; }

/* -------------------------------------------------------------- shapes */
/* A mesh is made once as plain lists: p positions, n normals, e extras (two numbers), i triangles. */
function Mesh() { this.p = []; this.n = []; this.e = []; this.i = []; }
Mesh.prototype.vert = function (x, y, z, a, b) { this.p.push(x, y, z); this.n.push(0, 0, 0); this.e.push(a || 0, b || 0); return this.p.length / 3 - 1; };
Mesh.prototype.tri = function (a, b, c) { this.i.push(a, b, c); };
Mesh.prototype.quad = function (a, b, c, d) { this.i.push(a, b, c, a, c, d); };
/* Smooth normals, worked out from the triangles that share each corner. */
Mesh.prototype.smooth = function (from) {
  var p = this.p, n = this.n;
  for (var k = from || 0; k < this.i.length; k += 3) {
    var a = this.i[k] * 3, b = this.i[k + 1] * 3, c = this.i[k + 2] * 3;
    var ux = p[b] - p[a], uy = p[b + 1] - p[a + 1], uz = p[b + 2] - p[a + 2], vx = p[c] - p[a], vy = p[c + 1] - p[a + 1], vz = p[c + 2] - p[a + 2];
    var x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx;
    [a, b, c].forEach(function (q) { n[q] += x; n[q + 1] += y; n[q + 2] += z; });
  }
  return this;
};
/* Flat sides: every triangle gets corners of its own. */
Mesh.prototype.facet = function () {
  var out = new Mesh(), s = this;
  for (var k = 0; k < this.i.length; k += 3) {
    var t = [0, 1, 2].map(function (j) { var q = s.i[k + j]; return out.vert(s.p[q * 3], s.p[q * 3 + 1], s.p[q * 3 + 2], s.e[q * 2], s.e[q * 2 + 1]); });
    out.tri(t[0], t[1], t[2]);
  }
  return out.smooth();
};
/* Points round a shape with its corners rounded off. */
function roundOff(pts, r, seg) {
  var out = [], n = pts.length;
  pts.forEach(function (p, i) {
    var a = pts[(i + n - 1) % n], b = pts[(i + 1) % n], la = Math.hypot(a[0] - p[0], a[1] - p[1]), lb = Math.hypot(b[0] - p[0], b[1] - p[1]);
    var q = Math.min(r, la * 0.48, lb * 0.48), s = [p[0] + (a[0] - p[0]) / la * q, p[1] + (a[1] - p[1]) / la * q], e = [p[0] + (b[0] - p[0]) / lb * q, p[1] + (b[1] - p[1]) / lb * q];
    for (var k = 0; k <= seg; k++) {
      var t = k / seg, u = 1 - t, w = 0.7071 * 2 * t * u, d = u * u + w + t * t;   // a true quarter circle, not just a curve
      out.push([(s[0] * u * u + p[0] * w + e[0] * t * t) / d, (s[1] * u * u + p[1] * w + e[1] * t * t) / d]);
    }
  });
  return out;
}
/* Move every side of a square cornered shape inwards. */
function shrink(pts, d) {
  var n = pts.length;
  return pts.map(function (p, i) {
    var a = pts[(i + n - 1) % n], b = pts[(i + 1) % n];
    var ux = p[0] - a[0], uz = p[1] - a[1], ul = Math.hypot(ux, uz), vx = b[0] - p[0], vz = b[1] - p[1], vl = Math.hypot(vx, vz);
    return [p[0] + (-uz / ul - vz / vl) * d, p[1] + (ux / ul + vx / vl) * d];
  });
}
/* A rounded cap: rings from the bottom up, then a dished top. levels are
   [height, how far in, corner radius]; extras are [tag, how high up from 0 to 1, 2 on the top face].
   bend(x, y, z) may move the height of each point, to lean a key or raise a wing. */
function capMesh(mesh, outline, levels, dish, tag, seg, bend) {
  var from = mesh.i.length, rings = [], top = levels[levels.length - 1][0], self = mesh;
  bend = bend || function (x, y) { return y; };
  levels.forEach(function (l, li) {
    var pts = roundOff(shrink(outline, l[1]), l[2], seg);
    rings.push(pts.map(function (q) { return self.vert(q[0], bend(q[0], l[0], q[1]), q[1], tag, li === levels.length - 1 ? 2 : l[0] / top); }));
  });
  var c = [0, 0], last = roundOff(shrink(outline, levels[levels.length - 1][1]), levels[levels.length - 1][2], seg), xs = last.map(function (q) { return q[0]; }), zs = last.map(function (q) { return q[1]; });
  c[0] = (Math.min.apply(0, xs) + Math.max.apply(0, xs)) / 2; c[1] = (Math.min.apply(0, zs) + Math.max.apply(0, zs)) / 2;
  if (outline.length > 4) c = [c[0] + 0.1, c[1]];     // the tall Enter key: a middle that can see every edge
  [0.66, 0.33].forEach(function (k) {
    rings.push(last.map(function (q) { var x = c[0] + (q[0] - c[0]) * k, z = c[1] + (q[1] - c[1]) * k; return self.vert(x, bend(x, top - dish * (1 - k * k), z), z, tag, 2); }));
  });
  for (var r = 0; r + 1 < rings.length; r++) for (var i = 0; i < rings[r].length; i++) {
    var j = (i + 1) % rings[r].length;
    mesh.quad(rings[r][i], rings[r + 1][i], rings[r + 1][j], rings[r][j]);
  }
  var mid = mesh.vert(c[0], bend(c[0], top - dish, c[1]), c[1], tag, 2), end = rings[rings.length - 1];
  for (i = 0; i < end.length; i++) mesh.tri(end[i], mid, end[(i + 1) % end.length]);
  return mesh.smooth(from);
}
function box2(x0, z0, x1, z1) { return [[x0, z0], [x1, z0], [x1, z1], [x0, z1]]; }
/* A capsule from a to b: e says which end each corner belongs to, and p is a unit ball. */
function capsuleMesh(seg, rows) {
  var m = new Mesh();
  for (var r = 0; r <= rows * 2 + 1; r++) {
    var end = r > rows ? 1 : 0, a = (r - end) / (rows * 2) * Math.PI;     // the middle row is there twice, once for each end
    for (var s = 0; s <= seg; s++) { var t = s / seg * Math.PI * 2; m.vert(Math.sin(a) * Math.cos(t), -Math.cos(a), Math.sin(a) * Math.sin(t), end, 0); }
  }
  for (r = 0; r < rows * 2 + 1; r++) for (s = 0; s < seg; s++) { var k = r * (seg + 1) + s; m.quad(k, k + seg + 1, k + seg + 2, k + 1); }
  m.n = m.p.slice();
  return m;
}
/* A shape turned on a lathe: points are [radius, height]. */
function latheMesh(points, seg, tags) {
  var m = new Mesh();
  points.forEach(function (q, r) { for (var s = 0; s <= seg; s++) { var t = s / seg * Math.PI * 2; m.vert(q[0] * Math.cos(t), q[1], q[0] * Math.sin(t), tags ? tags[r] : 0, r / (points.length - 1)); } });
  for (var r = 0; r + 1 < points.length; r++) for (var s = 0; s < seg; s++) { var k = r * (seg + 1) + s; m.quad(k, k + seg + 1, k + seg + 2, k + 1); }
  return m.smooth();
}
/* Join meshes, giving each a tag of its own if asked. */
function joinMesh(list) {
  var out = new Mesh();
  list.forEach(function (m) {
    var b = out.p.length / 3;
    out.p = out.p.concat(m.p); out.n = out.n.concat(m.n); out.e = out.e.concat(m.e); m.i.forEach(function (k) { out.i.push(k + b); });
  });
  return out;
}
/* The skin round a soft shape. f(x, y, z) is how far a point is outside it.
   Each cell that the skin passes through gets one corner, at the middle of
   the places where its edges cross the skin. */
function skinMesh(f, lo, hi, cell) {
  var nx = Math.ceil((hi[0] - lo[0]) / cell) + 1, ny = Math.ceil((hi[1] - lo[1]) / cell) + 1, nz = Math.ceil((hi[2] - lo[2]) / cell) + 1;
  var d = new Float32Array(nx * ny * nz), id = new Int32Array(nx * ny * nz).fill(-1), m = new Mesh(), x, y, z;
  function at(x, y, z) { return x + nx * (y + ny * z); }
  for (z = 0; z < nz; z++) for (y = 0; y < ny; y++) for (x = 0; x < nx; x++) d[at(x, y, z)] = f(lo[0] + x * cell, lo[1] + y * cell, lo[2] + z * cell);
  var E = [];
  for (var a = 0; a < 8; a++) for (var b = 0; b < 3; b++) if (!(a & (1 << b))) E.push([a, a | (1 << b)]);
  for (z = 0; z < nz - 1; z++) for (y = 0; y < ny - 1; y++) for (x = 0; x < nx - 1; x++) {
    var s = [], inside = 0;
    for (a = 0; a < 8; a++) { s[a] = d[at(x + (a & 1), y + ((a >> 1) & 1), z + (a >> 2))]; if (s[a] < 0) inside++; }
    if (!inside || inside === 8) continue;
    var px = 0, py = 0, pz = 0, n = 0;
    E.forEach(function (e) {
      var A = s[e[0]], B = s[e[1]];
      if ((A < 0) === (B < 0)) return;
      var t = A / (A - B), p = e[0], q = e[1];
      px += lerp(p & 1, q & 1, t); py += lerp((p >> 1) & 1, (q >> 1) & 1, t); pz += lerp(p >> 2, q >> 2, t); n++;
    });
    var X = lo[0] + (x + px / n) * cell, Y = lo[1] + (y + py / n) * cell, Z = lo[2] + (z + pz / n) * cell, k = m.vert(X, Y, Z), h = cell * 0.5;
    var g = norm3([f(X + h, Y, Z) - f(X - h, Y, Z), f(X, Y + h, Z) - f(X, Y - h, Z), f(X, Y, Z + h) - f(X, Y, Z - h)]);
    m.n[k * 3] = g[0]; m.n[k * 3 + 1] = g[1]; m.n[k * 3 + 2] = g[2];
    id[at(x, y, z)] = k;
  }
  function face(a, b, c, e, flip) { if (a < 0 || b < 0 || c < 0 || e < 0) return; if (flip) m.quad(a, e, c, b); else m.quad(a, b, c, e); }
  for (z = 1; z < nz - 1; z++) for (y = 1; y < ny - 1; y++) for (x = 1; x < nx - 1; x++) {
    var v = d[at(x, y, z)] < 0;
    if (v !== d[at(x + 1, y, z)] < 0) face(id[at(x, y - 1, z - 1)], id[at(x, y, z - 1)], id[at(x, y, z)], id[at(x, y - 1, z)], !v);
    if (v !== d[at(x, y + 1, z)] < 0) face(id[at(x - 1, y, z - 1)], id[at(x - 1, y, z)], id[at(x, y, z)], id[at(x, y, z - 1)], !v);
    if (v !== d[at(x, y, z + 1)] < 0) face(id[at(x - 1, y - 1, z)], id[at(x, y - 1, z)], id[at(x, y, z)], id[at(x - 1, y, z)], !v);
  }
  for (var k = 0; k < m.i.length; k += 3) {
    var q = [m.i[k] * 3, m.i[k + 1] * 3, m.i[k + 2] * 3], P = q.map(function (j) { return [m.p[j], m.p[j + 1], m.p[j + 2]]; });
    var N = cross3(sub3(P[1], P[0]), sub3(P[2], P[0])), s = 0;
    q.forEach(function (j) { s += N[0] * m.n[j] + N[1] * m.n[j + 1] + N[2] * m.n[j + 2]; });
    if (s < 0) { var t = m.i[k + 1]; m.i[k + 1] = m.i[k + 2]; m.i[k + 2] = t; }
  }
  return m;
}
/* Distances for soft shapes. */
function toCapsule(p, a, b, ra, rb) {
  var ab = sub3(b, a), ap = sub3(p, a), t = clamp(dot3(ap, ab) / dot3(ab, ab), 0, 1);
  return len3(sub3(ap, mul3(ab, t))) - lerp(ra, rb, t);
}
function blend(a, b, k) { var h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k * 0.25; }

/* ------------------------------------------------------------ programs */
function GLKit(canvas) {
  var gl = canvas.getContext("webgl2", { antialias: true, alpha: false, powerPreference: "high-performance", stencil: false });
  if (!gl) return null;
  this.gl = gl; this.made = [];
}
var HEAD = "#version 300 es\nprecision highp float;\nprecision highp int;\n";
GLKit.prototype.program = function (vs, fs, attribs) {
  var gl = this.gl, p = gl.createProgram();
  function sh(type, src) {
    var s = gl.createShader(type); gl.shaderSource(s, HEAD + src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error("shader: " + gl.getShaderInfoLog(s));
    gl.attachShader(p, s); return s;
  }
  var a = sh(gl.VERTEX_SHADER, vs), b = sh(gl.FRAGMENT_SHADER, fs);
  (attribs || []).forEach(function (n, i) { gl.bindAttribLocation(p, i, n); });
  gl.linkProgram(p);
  if (!gl.getProgramParameter(p, gl.LINK_STATUS) && !gl.isContextLost()) throw new Error("program: " + gl.getProgramInfoLog(p));
  gl.deleteShader(a); gl.deleteShader(b);
  var at = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS) || 0;
  for (var i = 0; i < n; i++) { var u = gl.getActiveUniform(p, i); at[u.name.replace("[0]", "")] = gl.getUniformLocation(p, u.name); }
  return { p: p, at: at };
};
/* A mesh on the graphics card. extra is an instance buffer: a list of [place, size, stride, offset]. */
GLKit.prototype.upload = function (m) {
  var gl = this.gl, n = m.p.length / 3, d = new Float32Array(n * 8), k;
  for (k = 0; k < n; k++) {
    var l = Math.hypot(m.n[k * 3], m.n[k * 3 + 1], m.n[k * 3 + 2]) || 1;
    d.set([m.p[k * 3], m.p[k * 3 + 1], m.p[k * 3 + 2], m.n[k * 3] / l, m.n[k * 3 + 1] / l, m.n[k * 3 + 2] / l, m.e[k * 2], m.e[k * 2 + 1]], k * 8);
  }
  var vb = gl.createBuffer(), ib = gl.createBuffer(), big = n > 65535;
  gl.bindVertexArray(null);
  gl.bindBuffer(gl.ARRAY_BUFFER, vb); gl.bufferData(gl.ARRAY_BUFFER, d, gl.STATIC_DRAW);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, big ? new Uint32Array(m.i) : new Uint16Array(m.i), gl.STATIC_DRAW);
  return { vb: vb, ib: ib, n: m.i.length, type: big ? gl.UNSIGNED_INT : gl.UNSIGNED_SHORT };
};
/* Ties a mesh to its instances. Places 0, 1 and 2 are the mesh's own; instance values start at 3, four numbers each. */
GLKit.prototype.bind = function (mesh, inst, vecs) {
  var gl = this.gl, va = gl.createVertexArray();
  gl.bindVertexArray(va);
  gl.bindBuffer(gl.ARRAY_BUFFER, mesh.vb);
  [[0, 3, 0], [1, 3, 12], [2, 2, 24]].forEach(function (a) { gl.enableVertexAttribArray(a[0]); gl.vertexAttribPointer(a[0], a[1], gl.FLOAT, false, 32, a[2]); });
  if (inst) {
    gl.bindBuffer(gl.ARRAY_BUFFER, inst);
    for (var i = 0; i < vecs; i++) { gl.enableVertexAttribArray(3 + i); gl.vertexAttribPointer(3 + i, 4, gl.FLOAT, false, vecs * 16, i * 16); gl.vertexAttribDivisor(3 + i, 1); }
  }
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, mesh.ib);
  gl.bindVertexArray(null);
  return { va: va, n: mesh.n, type: mesh.type };
};
GLKit.prototype.buffer = function (data, dynamic) {
  var gl = this.gl, b = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, data, dynamic ? gl.DYNAMIC_DRAW : gl.STATIC_DRAW);
  return b;
};
GLKit.prototype.refill = function (b, data, n) { var gl = this.gl; gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferSubData(gl.ARRAY_BUFFER, 0, data, 0, n); };
/* A texture from a canvas, with smaller copies for far away and a sharper look at a slant. */
GLKit.prototype.picture = function (src, wrap, old) {
  var gl = this.gl, t = old || gl.createTexture(), any = gl.getExtension("EXT_texture_filter_anisotropic");
  gl.bindTexture(gl.TEXTURE_2D, t);
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, src);
  gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, wrap ? gl.REPEAT : gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, wrap ? gl.REPEAT : gl.CLAMP_TO_EDGE);
  if (any) gl.texParameterf(gl.TEXTURE_2D, any.TEXTURE_MAX_ANISOTROPY_EXT, Math.min(8, gl.getParameter(any.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
  return t;
};
/* A picture that can be drawn into. */
GLKit.prototype.target = function (w, h) {
  var gl = this.gl, t = gl.createTexture(), f = gl.createFramebuffer();
  gl.bindTexture(gl.TEXTURE_2D, t); gl.texStorage2D(gl.TEXTURE_2D, 1 + Math.floor(Math.log2(Math.max(w, h))), gl.RGBA8, w, h);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0);
  gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  return { t: t, f: f, w: w, h: h };
};
