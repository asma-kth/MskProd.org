/* Block Arena: drawing.

   A map is turned into one mesh, with the corners where blocks meet shaded,
   and drawn in one go. Robots, bolts, sparks and the blaster are boxes, drawn
   together as copies of one cube. The sun's shadows come from two depth
   pictures: the map's, drawn once, and the robots', drawn every frame. */

/* ---------------------------------------------------------------- maths */
function m4() { return new Float32Array(16); }
function perspective(o, fov, aspect, near, far) {
  var f = 1 / Math.tan(fov / 2), nf = 1 / (near - far);
  o.fill(0); o[0] = f / aspect; o[5] = f; o[10] = (far + near) * nf; o[11] = -1; o[14] = 2 * far * near * nf;
  return o;
}
function ortho(o, l, r, b, t, n, f) {
  o.fill(0); o[0] = 2 / (r - l); o[5] = 2 / (t - b); o[10] = -2 / (f - n);
  o[12] = -(r + l) / (r - l); o[13] = -(t + b) / (t - b); o[14] = -(f + n) / (f - n); o[15] = 1;
  return o;
}
function mul(o, a, b) {
  for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3];
  return o;
}
/* The view from (x, y, z), turned by yaw and pitch and leant by roll. */
function viewFrom(o, x, y, z, yaw, pitch, roll) {
  var cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch), cr = Math.cos(roll), sr = Math.sin(roll);
  var rx = cy, ry = 0, rz = -sy, ux = sy * sp, uy = cp, uz = cy * sp, bx = sy * cp, by = -sp, bz = cy * cp;
  var Rx = rx * cr + ux * sr, Ry = ry * cr + uy * sr, Rz = rz * cr + uz * sr, Ux = ux * cr - rx * sr, Uy = uy * cr - ry * sr, Uz = uz * cr - rz * sr;
  o[0] = Rx; o[4] = Ry; o[8] = Rz; o[1] = Ux; o[5] = Uy; o[9] = Uz; o[2] = bx; o[6] = by; o[10] = bz; o[3] = o[7] = o[11] = 0; o[15] = 1;
  o[12] = -(Rx * x + Ry * y + Rz * z); o[13] = -(Ux * x + Uy * y + Uz * z); o[14] = -(bx * x + by * y + bz * z);
  return o;
}
function lookAlong(o, ex, ey, ez, d) {     // the sun's view, looking along -d
  var bx = d[0], by = d[1], bz = d[2], rx = bz, ry = 0, rz = -bx, l = Math.sqrt(rx * rx + rz * rz); rx /= l; rz /= l;
  var ux = by * rz - bz * ry, uy = bz * rx - bx * rz, uz = bx * ry - by * rx;
  o[0] = rx; o[4] = ry; o[8] = rz; o[1] = ux; o[5] = uy; o[9] = uz; o[2] = bx; o[6] = by; o[10] = bz; o[3] = o[7] = o[11] = 0; o[15] = 1;
  o[12] = -(rx * ex + ry * ey + rz * ez); o[13] = -(ux * ex + uy * ey + uz * ez); o[14] = -(bx * ex + by * ey + bz * ez);
  return o;
}

/* ----------------------------------------------------------------- mesh */
/* The six sides of a block: which way each faces, its corner and its two edges. */
var SIDES = [
  { n: [0, 1, 0], o: [0, 1, 1], u: [1, 0, 0], v: [0, 0, -1] }, { n: [0, -1, 0], o: [0, 0, 0], u: [1, 0, 0], v: [0, 0, 1] },
  { n: [0, 0, 1], o: [0, 0, 1], u: [1, 0, 0], v: [0, 1, 0] }, { n: [0, 0, -1], o: [1, 0, 0], u: [-1, 0, 0], v: [0, 1, 0] },
  { n: [1, 0, 0], o: [1, 0, 1], u: [0, 0, -1], v: [0, 1, 0] }, { n: [-1, 0, 0], o: [0, 0, 0], u: [0, 0, 1], v: [0, 1, 0] }
];
var AO = [0.42, 0.62, 0.81, 1];
function meshOf(grid, k, ox, oy, oz) {
  var out = [], idx = [], n = 0, w = grid.w, h = grid.h, d = grid.d;
  function solid(x, y, z) { var b = grid.at(x, y, z); return b && !BLOCKS[b].half ? 1 : 0; }
  for (var y = 0; y < h; y++) for (var z = 0; z < d; z++) for (var x = 0; x < w; x++) {
    var id = grid.at(x, y, z);
    if (!id) continue;
    var b = BLOCKS[id], tall = b.half ? 0.5 : b.liquid ? 0.86 : 1;
    for (var s = 0; s < 6; s++) {
      var f = SIDES[s], nx = f.n[0], ny = f.n[1], nz = f.n[2], X = x + nx, Y = y + ny, Z = z + nz;
      if (Y < 0) continue;
      if (solid(X, Y, Z) && !(s === 0 && tall < 1)) continue;
      if (b.half && s > 1) { var nb = grid.at(X, Y, Z); if (nb && BLOCKS[nb].half) continue; }
      var layer = s === 0 ? b.top : s === 1 ? b.bottom : b.side;
      if (s === 0 && b.alt >= 0 && ((x * 73856093) ^ (z * 19349663) ^ (y * 83492791)) % b.every === 0) layer = b.alt;
      if (s > 1 && b.under >= 0 && grid.at(x, y + 1, z) === id) layer = b.under;
      var ao = [], c;
      for (c = 0; c < 4; c++) {
        var du = c === 1 || c === 2 ? 1 : -1, dv = c > 1 ? 1 : -1;
        var ax = f.u[0] * du, ay = f.u[1] * du, az = f.u[2] * du, bx = f.v[0] * dv, by = f.v[1] * dv, bz = f.v[2] * dv;
        var s1 = solid(X + ax, Y + ay, Z + az), s2 = solid(X + bx, Y + by, Z + bz), s3 = solid(X + ax + bx, Y + ay + by, Z + az + bz);
        ao.push(AO[s1 && s2 ? 0 : 3 - s1 - s2 - s3]);
      }
      for (c = 0; c < 4; c++) {
        var cu = c === 1 || c === 2 ? 1 : 0, cv = c > 1 ? 1 : 0;
        var px = x + f.o[0] + f.u[0] * cu + f.v[0] * cv, py = f.o[1] + f.u[1] * cu + f.v[1] * cv, pz = z + f.o[2] + f.u[2] * cu + f.v[2] * cv;
        var V = s > 1 ? 1 - cv * tall : 1 - cv;
        out.push(ox + px * k, oy + (y + py * tall) * k, oz + pz * k, cu, V, layer, s, ao[c]);
      }
      if (ao[0] + ao[2] > ao[1] + ao[3]) idx.push(n, n + 1, n + 2, n, n + 2, n + 3);
      else idx.push(n + 1, n + 2, n + 3, n + 1, n + 3, n);
      n += 4;
    }
  }
  return { v: new Float32Array(out), i: new Uint32Array(idx), n: idx.length };
}

/* -------------------------------------------------------------- shaders */
var LIGHT = [
  "uniform vec3 uSun, uSunCol, uSky, uGround, uEye, uZenith, uHorizon;",
  "uniform float uFog, uFlash;",
  "uniform mat4 uSunMat;",
  "uniform highp sampler2DShadow uShadow, uShadowDyn;",
  "vec3 skyAt(vec3 d) {",
  "  float h = max(d.y, 0.0);",
  "  vec3 c = mix(uHorizon, uZenith, 1.0 - pow(1.0 - h, 3.2));",
  "  float s = max(dot(d, uSun), 0.0);",
  "  return c + uSunCol * (pow(s, 24.0) * 0.16 + pow(s, 420.0) * 1.2);",
  "}",
  "float lit(vec3 p, vec3 n) {",
  "  vec4 q = uSunMat * vec4(p + n * 0.05, 1.0);",
  "  vec3 s = q.xyz * 0.5 + 0.5;",
  "  if (s.x < 0.001 || s.y < 0.001 || s.x > 0.999 || s.y > 0.999 || s.z > 1.0) return 1.0;",
  "  float o = 0.55 / 2048.0, a = 0.0;",
  "  s.z -= 0.0009;",
  "  a += texture(uShadow, s + vec3(-o, -o, 0.0)); a += texture(uShadow, s + vec3(o, -o, 0.0));",
  "  a += texture(uShadow, s + vec3(-o, o, 0.0)); a += texture(uShadow, s + vec3(o, o, 0.0));",
  "  return a * 0.25 * texture(uShadowDyn, s);",
  "}",
  "vec3 shade(vec3 base, float glow, vec3 n, float ao, vec3 p) {",
  "  float sun = max(dot(n, uSun), 0.0);",
  "  if (sun > 0.0) sun *= lit(p, n);",
  "  vec3 amb = mix(uGround, uSky, n.y * 0.5 + 0.5) * ao;",
  "  amb *= 0.90 + 0.10 * abs(n.x);",
  "  vec3 c = base * (amb + uSunCol * sun * (0.6 + 0.4 * ao));",
  "  return mix(c, base * 1.9, glow);",
  "}",
  "vec3 finish(vec3 c, vec3 p) {",
  "  vec3 v = p - uEye; float d = length(v);",
  "  float f = 1.0 - exp(-pow(d * uFog, 1.6));",
  "  c = mix(c, skyAt(normalize(vec3(v.x, max(v.y, 0.0) + d * 0.02, v.z))), clamp(f, 0.0, 1.0));",
  "  c = c * (1.0 + c * 0.06) / (1.0 + c * 0.42);",
  "  return pow(max(c, 0.0), vec3(1.0 / 2.2));",
  "}"
].join("\n");
var HEAD = "#version 300 es\nprecision highp float;\nprecision highp int;\n";
var NORMALS = "const vec3 N[6] = vec3[6](vec3(0,1,0), vec3(0,-1,0), vec3(0,0,1), vec3(0,0,-1), vec3(1,0,0), vec3(-1,0,0));\n";
var SRC = {
  world: [HEAD + NORMALS +
    "layout(location=0) in vec3 aP; layout(location=1) in vec3 aT; layout(location=2) in vec2 aN;\n" +
    "uniform mat4 uCam; out vec3 vP; out vec3 vT; out float vAo; flat out vec3 vN;\n" +
    "void main() { vP = aP; vT = aT; vN = N[int(aN.x)]; vAo = aN.y; gl_Position = uCam * vec4(aP, 1.0); }",
    HEAD + "precision highp sampler2DArray;\nuniform sampler2DArray uTex;\n" + LIGHT +
    "\nin vec3 vP; in vec3 vT; in float vAo; flat in vec3 vN; out vec4 o;\n" +
    "void main() { vec4 t = texture(uTex, vT); vec3 b = pow(t.rgb, vec3(2.2)); o = vec4(finish(shade(b, t.a, vN, vAo, vP), vP), 1.0); }"],
  /* A box: a cube stretched and turned by three rows of a matrix. */
  box: [HEAD + NORMALS +
    "layout(location=0) in vec3 aP; layout(location=1) in vec3 aU; layout(location=2) in vec4 m0; layout(location=3) in vec4 m1; layout(location=4) in vec4 m2;\n" +
    "layout(location=5) in vec4 aC; layout(location=6) in vec3 aL;\n" +
    "uniform mat4 uCam; out vec3 vP; out vec3 vT; out vec4 vC; out vec3 vN; out float vG;\n" +
    "void main() { vec4 p = vec4(aP, 1.0); vP = vec3(dot(m0, p), dot(m1, p), dot(m2, p)); int f = int(aU.z);\n" +
    "  vec3 n = N[f]; vec3 s = vec3(length(vec3(m0.x, m1.x, m2.x)), length(vec3(m0.y, m1.y, m2.y)), length(vec3(m0.z, m1.z, m2.z)));\n" +
    "  n /= max(s, vec3(1e-4)); vN = normalize(vec3(dot(m0.xyz, n), dot(m1.xyz, n), dot(m2.xyz, n)));\n" +
    "  vT = vec3(aU.xy, f == 3 ? aL.x : aL.y); vC = aC; vG = aL.z; gl_Position = uCam * vec4(vP, 1.0); }",
    HEAD + "precision highp sampler2DArray;\nuniform sampler2DArray uTex;\n" + LIGHT +
    "\nin vec3 vP; in vec3 vT; in vec4 vC; in vec3 vN; in float vG; out vec4 o; uniform float uNear;\n" +
    "void main() { vec4 t = texture(uTex, vT); vec3 b = pow(t.rgb, vec3(2.2)); vec3 tint = pow(vC.rgb, vec3(2.2));\n" +
    "  b *= mix(tint, vec3(1.0), t.a); vec3 n = normalize(vN); vec3 c = shade(b, max(t.a, vC.a), n, 1.0, vP);\n" +
    "  c = mix(c, vec3(1.6), vG); o = vec4(uNear > 0.5 ? pow(max(c * (1.0 + c * 0.06) / (1.0 + c * 0.42), 0.0), vec3(1.0 / 2.2)) : finish(c, vP), 1.0); }"],
  depth: [HEAD + "layout(location=0) in vec3 aP; uniform mat4 uCam; void main() { gl_Position = uCam * vec4(aP, 1.0); }", HEAD + "void main() {}"],
  depthBox: [HEAD + "layout(location=0) in vec3 aP; layout(location=2) in vec4 m0; layout(location=3) in vec4 m1; layout(location=4) in vec4 m2; uniform mat4 uCam;\n" +
    "void main() { vec4 p = vec4(aP, 1.0); gl_Position = uCam * vec4(dot(m0, p), dot(m1, p), dot(m2, p), 1.0); }", HEAD + "void main() {}"],
  /* Soft round lights, always facing the camera: halos, flashes and the shield. */
  halo: [HEAD + "layout(location=0) in vec2 aQ; layout(location=1) in vec4 aP; layout(location=2) in vec4 aC; uniform mat4 uCam; uniform vec3 uRight, uUp; out vec2 q; out vec4 c;\n" +
    "void main() { q = aQ; c = aC; gl_Position = uCam * vec4(aP.xyz + (uRight * aQ.x + uUp * aQ.y) * aP.w, 1.0); }",
    HEAD + "in vec2 q; in vec4 c; out vec4 o; void main() { float d = length(q); if (d > 1.0) discard; float a = c.a < 0.0 ? smoothstep(0.62, 0.98, d) * (1.0 - smoothstep(0.98, 1.0, d)) * -c.a + 0.10 * -c.a : pow(1.0 - d, 2.2) * c.a; o = vec4(c.rgb * a, 1.0); }"],
  sky: [HEAD + "out vec2 q; void main() { q = vec2(gl_VertexID == 1 ? 3.0 : -1.0, gl_VertexID == 2 ? 3.0 : -1.0); gl_Position = vec4(q, 0.99999, 1.0); }",
    HEAD + "in vec2 q; out vec4 o; uniform vec3 uF, uR, uU; uniform float uStars, uTime, uClouds;\n" + LIGHT +
    "\nfloat hash(vec3 p) { p = fract(p * vec3(443.897, 441.423, 437.195)); p += dot(p, p.yzx + 19.19); return fract((p.x + p.y) * p.z); }\n" +
    "void main() { vec3 d = normalize(uF + uR * q.x + uU * q.y); vec3 c = skyAt(d);\n" +
    "  if (uStars > 0.0 && d.y > 0.02) { vec3 a = abs(d); vec2 g = a.y > max(a.x, a.z) ? d.xz / a.y : a.x > a.z ? d.yz / a.x : d.xy / a.z; vec2 e = floor(g * 90.0); float h = hash(vec3(e, floor(a.x * 2.0))); vec2 f = fract(g * 90.0); if (h > 0.982 && f.x > 0.3 && f.x < 0.7 && f.y > 0.3 && f.y < 0.7) c += vec3(0.9, 0.95, 1.0) * uStars * smoothstep(0.02, 0.3, d.y) * (0.4 + 0.6 * hash(vec3(e, 3.0))); }\n" +
    "  if (uClouds > 0.0 && d.y > 0.03) { vec2 g = d.xz / d.y * 9.0 + vec2(uTime * 0.12, 0.0); vec2 e = floor(g / 2.4); float n = hash(vec3(floor(e / 3.0), 5.0)) * 0.62 + hash(vec3(e, 1.0)) * 0.38; float a = step(1.0 - uClouds, n) * smoothstep(0.03, 0.22, d.y) * 0.85; c = mix(c, vec3(1.35) * mix(uSunCol, vec3(1.0), 0.6) * 0.75, a); }\n" +
    "  c = c * (1.0 + c * 0.06) / (1.0 + c * 0.42); o = vec4(pow(max(c, 0.0), vec3(1.0 / 2.2)), 1.0); }"]
};

function lin(c) { c = hex(c); return [Math.pow(c[0] / 255, 2.2), Math.pow(c[1] / 255, 2.2), Math.pow(c[2] / 255, 2.2)]; }

/* ------------------------------------------------------------- renderer */
var BOX_F = 19;      // numbers for each box: three matrix rows, a colour and glow, two layers and a flash
var MAX_BOX = 2600, MAX_HALO = 260;

function Renderer(canvas) {
  var gl = canvas.getContext("webgl2", { antialias: true, alpha: false, powerPreference: "high-performance", preserveDrawingBuffer: false });
  if (!gl) return null;
  var self = this;
  this.gl = gl; this.canvas = canvas; this.boxes = new Float32Array(MAX_BOX * BOX_F); this.nBox = 0;
  this.near = new Float32Array(160 * BOX_F); this.nNear = 0; this.halos = new Float32Array(MAX_HALO * 8); this.nHalo = 0;
  this.scale = 1; this.lost = false;
  canvas.addEventListener("webglcontextlost", function (e) { e.preventDefault(); self.lost = true; });

  function program(src) {
    var p = gl.createProgram();
    [gl.VERTEX_SHADER, gl.FRAGMENT_SHADER].forEach(function (type, i) {
      var s = gl.createShader(type); gl.shaderSource(s, src[i]); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error(gl.getShaderInfoLog(s));
      gl.attachShader(p, s);
    });
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS) && !gl.isContextLost()) throw new Error(gl.getProgramInfoLog(p));
    var u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
    for (var i = 0; i < n; i++) { var a = gl.getActiveUniform(p, i); u[a.name] = gl.getUniformLocation(p, a.name); }
    return { p: p, u: u };
  }
  this.prog = {};
  Object.keys(SRC).forEach(function (k) { self.prog[k] = program(SRC[k]); });

  // the textures
  var t = makeTextures();
  this.tex = gl.createTexture();
  gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D_ARRAY, this.tex);
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
  gl.texImage3D(gl.TEXTURE_2D_ARRAY, 0, gl.RGBA8, t.size, t.size, t.layers, 0, gl.RGBA, gl.UNSIGNED_BYTE, t.data);
  gl.generateMipmap(gl.TEXTURE_2D_ARRAY);
  gl.texParameteri(gl.TEXTURE_2D_ARRAY, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D_ARRAY, gl.TEXTURE_MIN_FILTER, gl.NEAREST_MIPMAP_LINEAR);
  gl.texParameteri(gl.TEXTURE_2D_ARRAY, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D_ARRAY, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);



  function depthTarget(size) {
    var x = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, x);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.DEPTH_COMPONENT24, size, size, 0, gl.DEPTH_COMPONENT, gl.UNSIGNED_INT, null);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL);
    var f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, x, 0);
    gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    return { tex: x, fb: f, size: size };
  }
  this.shStatic = depthTarget(2048); this.shDyn = depthTarget(1024);

  // one cube, and room for many copies of it
  var cv = [], ci = [];
  SIDES.forEach(function (f, s) {
    for (var c = 0; c < 4; c++) {
      var cu = c === 1 || c === 2 ? 1 : 0, w = c > 1 ? 1 : 0;
      cv.push(f.o[0] + f.u[0] * cu + f.v[0] * w - 0.5, f.o[1] + f.u[1] * cu + f.v[1] * w - 0.5, f.o[2] + f.u[2] * cu + f.v[2] * w - 0.5, cu, 1 - w, s);
    }
    ci.push(s * 4, s * 4 + 1, s * 4 + 2, s * 4, s * 4 + 2, s * 4 + 3);
  });
  function boxes(room) {
    var a = gl.createVertexArray(), b = gl.createBuffer(), i = gl.createBuffer(), m = gl.createBuffer();
    gl.bindVertexArray(a);
    gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(cv), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 24, 0);
    gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 24, 12);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, i); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(ci), gl.STATIC_DRAW);
    gl.bindBuffer(gl.ARRAY_BUFFER, m); gl.bufferData(gl.ARRAY_BUFFER, room * BOX_F * 4, gl.DYNAMIC_DRAW);
    [[2, 4, 0], [3, 4, 16], [4, 4, 32], [5, 4, 48], [6, 3, 64]].forEach(function (q) {
      gl.enableVertexAttribArray(q[0]); gl.vertexAttribPointer(q[0], q[1], gl.FLOAT, false, BOX_F * 4, q[2]); gl.vertexAttribDivisor(q[0], 1);
    });
    gl.bindVertexArray(null);
    return { vao: a, buf: m };
  }
  this.gBox = boxes(MAX_BOX); this.gNear = boxes(160);
  var ha = gl.createVertexArray(), hb = gl.createBuffer(), hm = gl.createBuffer();
  gl.bindVertexArray(ha);
  gl.bindBuffer(gl.ARRAY_BUFFER, hb); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 8, 0);
  gl.bindBuffer(gl.ARRAY_BUFFER, hm); gl.bufferData(gl.ARRAY_BUFFER, this.halos.byteLength, gl.DYNAMIC_DRAW);
  gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 4, gl.FLOAT, false, 32, 0); gl.vertexAttribDivisor(1, 1);
  gl.enableVertexAttribArray(2); gl.vertexAttribPointer(2, 4, gl.FLOAT, false, 32, 16); gl.vertexAttribDivisor(2, 1);
  gl.bindVertexArray(null);
  this.gHalo = { vao: ha, buf: hm };
  this.empty = gl.createVertexArray();
  this.meshes = [];
  this.mCam = m4(); this.mP = m4(); this.mV = m4(); this.mSun = m4(); this.mNearCam = m4();
}
Renderer.prototype = {
  mesh: function (m) {
    var gl = this.gl, a = gl.createVertexArray(), b = gl.createBuffer(), i = gl.createBuffer();
    gl.bindVertexArray(a);
    gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, m.v, gl.STATIC_DRAW);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, i); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, m.i, gl.STATIC_DRAW);
    [[0, 3, 0], [1, 3, 12], [2, 2, 24]].forEach(function (q) { gl.enableVertexAttribArray(q[0]); gl.vertexAttribPointer(q[0], q[1], gl.FLOAT, false, 32, q[2]); });
    gl.bindVertexArray(null);
    return { vao: a, vb: b, ib: i, n: m.n };
  },
  setMap: function (map) {
    var gl = this.gl;
    this.meshes.forEach(function (m) { gl.deleteVertexArray(m.vao); gl.deleteBuffer(m.vb); gl.deleteBuffer(m.ib); });
    this.map = map;
    this.meshes = [this.mesh(meshOf(map.grid, 1, 0, 0, 0)), this.mesh(meshOf(map.far, FAR.k, (W - FAR.w * FAR.k) / 2, GROUND - FAR.k, (D - FAR.w * FAR.k) / 2))];
    var d = map.def, s = d.sun, l = Math.sqrt(s[0] * s[0] + s[1] * s[1] + s[2] * s[2]);
    this.sun = [s[0] / l, s[1] / l, s[2] / l];
    this.look = { sunCol: d.sunCol.map(function (c) { return c * d.sunPow; }), sky: d.sky, ground: d.ground, zenith: lin(d.zenith), horizon: lin(d.horizon) };
    var P = m4(), V = m4(), R = 36;
    lookAlong(V, W / 2 + this.sun[0] * 60, 6 + this.sun[1] * 60, D / 2 + this.sun[2] * 60, this.sun);
    ortho(P, -R, R, -R, R, 10, 110);
    mul(this.mSun, P, V);
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.shStatic.fb); gl.viewport(0, 0, 2048, 2048);
    gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.clear(gl.DEPTH_BUFFER_BIT); gl.enable(gl.CULL_FACE); gl.cullFace(gl.BACK);
    gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1.5, 2);
    gl.useProgram(this.prog.depth.p); gl.uniformMatrix4fv(this.prog.depth.u.uCam, false, this.mSun);
    gl.bindVertexArray(this.meshes[0].vao); gl.drawElements(gl.TRIANGLES, this.meshes[0].n, gl.UNSIGNED_INT, 0);
    gl.disable(gl.POLYGON_OFFSET_FILL);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  },
  begin: function () { this.nBox = 0; this.nNear = 0; this.nHalo = 0; },
  /* A box: m is a 3 by 4 matrix from the cube to the world, in rows. */
  box: function (m, col, glow, front, side, flash, near) {
    var a = near ? this.near : this.boxes, n = near ? this.nNear : this.nBox;
    if (n >= (near ? 160 : MAX_BOX)) return;
    var o = n * BOX_F;
    for (var i = 0; i < 12; i++) a[o + i] = m[i];
    a[o + 12] = col[0]; a[o + 13] = col[1]; a[o + 14] = col[2]; a[o + 15] = glow; a[o + 16] = front; a[o + 17] = side; a[o + 18] = flash || 0;
    if (near) this.nNear++; else this.nBox++;
  },
  halo: function (x, y, z, r, col, a) {
    if (this.nHalo >= MAX_HALO) return;
    var o = this.nHalo++ * 8, h = this.halos;
    h[o] = x; h[o + 1] = y; h[o + 2] = z; h[o + 3] = r; h[o + 4] = col[0]; h[o + 5] = col[1]; h[o + 6] = col[2]; h[o + 7] = a;
  },
  resize: function () {
    var c = this.canvas, dpr = Math.min(window.devicePixelRatio || 1, 1.5) * this.scale;
    var w = Math.max(2, Math.round(c.clientWidth * dpr)), h = Math.max(2, Math.round(c.clientHeight * dpr));
    if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
    this.aspect = w / h;
  },
  lights: function (p, cam) {
    var gl = this.gl, u = p.u, k = this.look;
    gl.uniform3fv(u.uSun, this.sun); gl.uniform3fv(u.uSunCol, k.sunCol); gl.uniform3fv(u.uZenith, k.zenith); gl.uniform3fv(u.uHorizon, k.horizon);
    if (u.uSky) gl.uniform3fv(u.uSky, k.sky); if (u.uGround) gl.uniform3fv(u.uGround, k.ground);
    if (u.uEye) gl.uniform3f(u.uEye, cam.x, cam.y, cam.z);
    if (u.uFog) gl.uniform1f(u.uFog, this.map.def.fog);
    if (u.uSunMat) gl.uniformMatrix4fv(u.uSunMat, false, this.mSun);
    if (u.uTex) gl.uniform1i(u.uTex, 0);
    if (u.uShadow) gl.uniform1i(u.uShadow, 1);
    if (u.uShadowDyn) gl.uniform1i(u.uShadowDyn, 2);
  },
  draw: function (cam) {
    var gl = this.gl, P = this.prog;
    if (this.lost) return;
    this.resize();
    // the robots' shadows
    gl.bindBuffer(gl.ARRAY_BUFFER, this.gBox.buf); gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.boxes, 0, this.nBox * BOX_F);
    gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.enable(gl.CULL_FACE); gl.disable(gl.BLEND);
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.shDyn.fb); gl.viewport(0, 0, 1024, 1024); gl.clear(gl.DEPTH_BUFFER_BIT);
    if (this.nBox && !this.plain) {
      gl.useProgram(P.depthBox.p); gl.uniformMatrix4fv(P.depthBox.u.uCam, false, this.mSun);
      gl.bindVertexArray(this.gBox.vao); gl.drawElementsInstanced(gl.TRIANGLES, 36, gl.UNSIGNED_SHORT, 0, this.nBox);
    }
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, this.canvas.width, this.canvas.height);
    var bare = cam.bare; if (bare !== undefined) gl.clearColor(bare, bare, bare, 1);     // a blaster on its own, for its button
    gl.clear(gl.DEPTH_BUFFER_BIT | gl.COLOR_BUFFER_BIT);
    gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, this.shStatic.tex);
    gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, this.shDyn.tex);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D_ARRAY, this.tex);

    perspective(this.mP, cam.fov, this.aspect, 0.06, 260);
    viewFrom(this.mV, cam.x, cam.y, cam.z, cam.yaw, cam.pitch, cam.roll || 0);
    mul(this.mCam, this.mP, this.mV);

    gl.useProgram(P.world.p); this.lights(P.world, cam); gl.uniformMatrix4fv(P.world.u.uCam, false, this.mCam);
    if (bare === undefined) this.meshes.forEach(function (m) { gl.bindVertexArray(m.vao); gl.drawElements(gl.TRIANGLES, m.n, gl.UNSIGNED_INT, 0); });
    gl.useProgram(P.box.p); this.lights(P.box, cam); gl.uniformMatrix4fv(P.box.u.uCam, false, this.mCam); gl.uniform1f(P.box.u.uNear, 0);
    if (this.nBox) { gl.bindVertexArray(this.gBox.vao); gl.drawElementsInstanced(gl.TRIANGLES, 36, gl.UNSIGNED_SHORT, 0, this.nBox); }

    // the sky, behind everything
    var V = this.mV, t = Math.tan(cam.fov / 2), a = this.aspect, u = P.sky.u;
    gl.useProgram(P.sky.p); this.lights(P.sky, cam); gl.depthFunc(gl.LEQUAL); gl.depthMask(false);
    gl.uniform3f(u.uF, -V[2], -V[6], -V[10]); gl.uniform3f(u.uR, V[0] * t * a, V[4] * t * a, V[8] * t * a); gl.uniform3f(u.uU, V[1] * t, V[5] * t, V[9] * t);
    gl.uniform1f(u.uStars, this.map.def.stars); gl.uniform1f(u.uTime, cam.time || 0); gl.uniform1f(u.uClouds, this.map.def.clouds / 60);
    gl.bindVertexArray(this.empty); if (bare === undefined) gl.drawArrays(gl.TRIANGLES, 0, 3);

    if (this.nHalo) {
      gl.bindBuffer(gl.ARRAY_BUFFER, this.gHalo.buf); gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.halos, 0, this.nHalo * 8);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.disable(gl.CULL_FACE);
      gl.useProgram(P.halo.p); gl.uniformMatrix4fv(P.halo.u.uCam, false, this.mCam);
      gl.uniform3f(P.halo.u.uRight, V[0], V[4], V[8]); gl.uniform3f(P.halo.u.uUp, V[1], V[5], V[9]);
      gl.bindVertexArray(this.gHalo.vao); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, this.nHalo);
      gl.disable(gl.BLEND); gl.enable(gl.CULL_FACE);
    }
    gl.depthMask(true); gl.depthFunc(gl.LESS);

    // the blaster in your hands, in front of everything
    if (this.nNear) {
      gl.clear(gl.DEPTH_BUFFER_BIT);
      gl.bindBuffer(gl.ARRAY_BUFFER, this.gNear.buf); gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.near, 0, this.nNear * BOX_F);
      perspective(this.mP, 0.95, this.aspect, 0.02, 10); mul(this.mNearCam, this.mP, this.mV);
      gl.useProgram(P.box.p); this.lights(P.box, cam); gl.uniformMatrix4fv(P.box.u.uCam, false, this.mNearCam); gl.uniform1f(P.box.u.uNear, 1);
      gl.bindVertexArray(this.gNear.vao); gl.drawElementsInstanced(gl.TRIANGLES, 36, gl.UNSIGNED_SHORT, 0, this.nNear);
    }
    gl.bindVertexArray(null);
  },
  /* Where a point is on the screen, from 0 to 1 across and down; z is below 0 behind you. */
  project: function (x, y, z) {
    var m = this.mCam, w = m[3] * x + m[7] * y + m[11] * z + m[15];
    return { x: ((m[0] * x + m[4] * y + m[8] * z + m[12]) / w) * 0.5 + 0.5, y: 0.5 - ((m[1] * x + m[5] * y + m[9] * z + m[13]) / w) * 0.5, w: w };
  },
  destroy: function () { var e = this.gl.getExtension("WEBGL_lose_context"); if (e) e.loseContext(); }
};
