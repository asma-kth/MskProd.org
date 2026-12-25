/* Typing Expert: the 3D scene.

   The page says what is happening (this key is next, that key went down, the
   student has typed twelve more letters) and this file shows it. The flat
   view in 75-flat.js answers to the same names, so the page never needs to
   know which one is there. */

var SKY = [
  "uniform vec3 uEye, uSun, uSunC, uSky, uHor, uGnd; uniform float uFog, uT, uMist, uMood;",
  "vec3 sky(vec3 d){ float h = d.y; vec3 c = h > 0. ? mix(uHor, uSky, pow(min(h * 1.25, 1.), .55)) : mix(uHor, uGnd, pow(min(-h * 1.7, 1.), .5));",
  "  float s = max(dot(d, uSun), 0.); return c + uSunC * (pow(s, 900.) * 5. + pow(s, 60.) * .35 + pow(s, 7.) * .16); }",
  "vec3 film(vec3 c){ c = max(c, 0.) * .92; c = (c * (2.51 * c + .03)) / (c * (2.43 * c + .59) + .14); return pow(clamp(c, 0., 1.), vec3(.4545)); }",
  "vec3 air(vec3 c, vec3 p){ vec3 d = p - uEye; float l = length(d), f = 1. - exp(-pow(l * uFog, 2.)); return mix(c, sky(d / l), clamp(max(f, uMist), 0., 1.)); }",
  "float hash(float n){ return fract(sin(n * 12.9898) * 43758.5453); }"
].join("\n");
var LIGHT = [
  "uniform vec3 uLampD, uLampC, uUpC, uDnC; uniform vec4 uL[4]; uniform vec3 uLC[4]; uniform sampler2D uShade;",
  "vec3 lampOn(vec3 p){ return vec3(0.); }",
  "vec4 shadeAt(vec2 xz){ return textureLod(uShade, (xz + vec2(9.5, 4.2)) / vec2(19., 10.), 2.); }",
  "vec3 lightAt(vec3 N, vec3 P, float lit){ vec3 l = uUpC * (.5 + .5 * N.y) + uDnC * (.5 - .5 * N.y) + uLampC * max(dot(N, uLampD), 0.) * lit + uSunC * max(dot(N, uSun), 0.) * .5 * lit;",
  "  for (int i = 0; i < 4; i++) { vec3 d = uL[i].xyz - P; float q = dot(d, d); l += uLC[i] * max(dot(N, d) / sqrt(q + .01) * .6 + .4, 0.) / (1. + q * uL[i].w); } return l; }",
  "vec3 shine(vec3 N, vec3 V, float gloss, float amount, float lit){ vec3 H = normalize(uLampD + V), S = normalize(uSun + V); float f = pow(1. - max(dot(N, V), 0.), 4.);",
  "  return (uLampC * pow(max(dot(N, H), 0.), gloss) + uSunC * pow(max(dot(N, S), 0.), gloss * .6) * 1.2) * amount * lit + sky(reflect(-V, N)) * f * amount * 1.4; }"
].join("\n");

var VS_SKY = "uniform vec4 uRay; uniform vec3 uR, uU, uF; out vec3 vD; void main(){ vec2 q = vec2(gl_VertexID == 1 ? 3. : -1., gl_VertexID == 2 ? 3. : -1.); vD = uF + uR * (q.x - uRay.w) * uRay.x + uU * (q.y - uRay.z) * uRay.y; gl_Position = vec4(q, .99999, 1.); }";
var FS_SKY = [SKY, "in vec3 vD; out vec4 o; uniform sampler2D uNoise; uniform float uGo;",
  "float starAt(vec3 d, float k){ vec3 p = d * k, i = floor(p), f = fract(p) - .5; float h = fract(sin(dot(i, vec3(127.1, 311.7, 74.7))) * 43758.5453); if (h < .975) return 0.;",
  "  vec3 w = (vec3(fract(h * 713.), fract(h * 1571.), fract(h * 3391.)) - .5) * .6; return smoothstep(.13, .0, length(f - w)) * (.35 + .65 * fract(h * 977.)) * (.8 + .2 * sin(uT * 2. + h * 900.)); }",
  "void main(){ vec3 d = normalize(vD), c = sky(d);",
  "  float isles = clamp(1. - uMood, 0., 1.), space = clamp(uMood - 1., 0., 1.), city = 1. - isles - space;",
  "  if (isles > .01 && d.y > .01) { vec2 q = d.xz / (d.y + .16); float n = texture(uNoise, q * .07 + vec2(uT * .0012, uGo * .0002)).r * .65 + texture(uNoise, q * .19 + vec2(uT * .002, 0.)).r * .35;",
  "    float w = smoothstep(.52, .78, n) * smoothstep(.0, .22, d.y); c = mix(c, mix(vec3(1.05, .86, .74), vec3(1.15), min(d.y * 2.2, 1.)), w * .8 * isles); }",
  "  if (isles < .99) { float s = starAt(d, 62.) + starAt(d.zxy, 105.) * .7; c += vec3(.82, .9, 1.) * s * 1.5 * (space + city * smoothstep(.12, .5, d.y) * .7); }",
  "  if (space > .01) { float n = texture(uNoise, vec2(atan(d.x, -d.z) * .32, d.y * .7)).r, m = texture(uNoise, vec2(atan(d.x, -d.z) * .55 + .3, d.y * 1.3 + .2)).r;",
  "    c += (vec3(.5, .13, .62) * smoothstep(.42, .85, n) + vec3(.06, .3, .52) * smoothstep(.45, .85, m)) * exp(-abs(d.y - .12) * 3.2) * .75 * space;",
  "    vec3 P = normalize(vec3(-.5, .24, -.84)); float r = .15; float b = dot(d, P), q2 = 1. - b * b; vec3 N0 = normalize(vec3(.34, .9, .22));",
  "    float den = dot(d, N0), t = den == 0. ? -1. : dot(P, N0) / den; float rr = length(d * t - P); float ring = step(0., t) * smoothstep(r * 1.32, r * 1.38, rr) * smoothstep(r * 2.25, r * 2.18, rr) * (.55 + .45 * sin(rr * 260.)) ;",
  "    bool front = t < b; if (b > 0. && q2 < r * r) { float h = sqrt(r * r - q2); vec3 N = normalize(d * (b - h) - P); float band = texture(uNoise, vec2(dot(N, N0) * 1.1, .3 + dot(N, normalize(vec3(1., 0., .4))) * .05)).r;",
  "      vec3 col = mix(vec3(.95, .5, .28), vec3(1., .82, .55), smoothstep(.3, .7, band)); float li = max(dot(N, uSun), 0.); vec3 pc = col * (li * 1.15 + .025) + vec3(.3, .5, 1.) * pow(1. - max(dot(N, -d), 0.), 3.) * .35 * (li + .15);",
  "      c = mix(c, pc, space * smoothstep(0., .006, r * r - q2)); if (!front) ring = 0.; }",
  "    c = mix(c, vec3(.95, .78, .62) * .8, ring * .55 * space); }",
  "  o = vec4(film(c) + (hash(dot(gl_FragCoord.xy, vec2(.0671, .5837))) - .5) / 255., 1.); }"].join("\n");

var VS_KEY = [SKY, "layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec2 aE; uniform mat4 uVP, uM; uniform vec4 uKey[64], uTint[64];",
  "out vec3 vP, vN, vL; out float vH; flat out vec4 vS, vC;",
  "void main(){ int k = int(aE.x + .5); vS = uKey[k]; vC = uTint[k]; vec3 p = aP; p.y -= vS.x * .2; vL = p; vH = aE.y; vec4 w = uM * vec4(p, 1.); vP = w.xyz; vN = mat3(uM) * aN; gl_Position = uVP * w; }"].join("\n");
var FS_KEY = [SKY, LIGHT, "in vec3 vP, vN, vL; in float vH; flat in vec4 vS, vC; out vec4 o; uniform sampler2D uLegend; uniform vec3 uCap, uInk; uniform float uTintK, uInkGlow, uLetters;",
  "void main(){ float top = step(1.5, vH); vec3 N = normalize(vN), V = normalize(uEye - vP); vec4 sh = shadeAt(vL.xz); float lit = 1. - sh.a * .62;",
  "  vec3 cap = mix(uCap, vC.rgb, uTintK * (1. - vS.w)); cap *= 1. - vS.w * .38; float ink = texture(uLegend, vec2((vL.x + 7.5) / 15., (vL.z + 2.5) / 5.), -.6).a * top * uLetters * (1. - vS.w * .45);",
  "  float ao = mix(.3, 1., smoothstep(0., .92, min(vH, 1.))); vec3 L = lightAt(N, vP, lit) * ao;",
  "  float g = vS.y * (.8 + .2 * sin(uT * 5.5)); vec3 base = mix(cap, vC.rgb, clamp(g * .85 + max(vS.z, 0.) * .5, 0., 1.)); base = mix(base, vec3(.86, .03, .07), clamp(-vS.z, 0., 1.) * .85);",
  "  vec3 inkC = mix(uInk, mix(vC.rgb, vec3(1.), .25) * 1.5, uInkGlow * (1. - min(1., g * 1.3))); base = mix(base, inkC, ink * (1. - uInkGlow * .6));",
  "  vec3 c = base * L + shine(N, V, 46., .16, lit) * mix(.5, 1., ao) + sh.rgb * .1; c += vC.rgb * (g * (.28 + .5 * (1. - top)) + max(vS.z, 0.) * .55) + vec3(.9, .05, .1) * max(-vS.z, 0.) * .4;",
  "  c += inkC * ink * uInkGlow * .85; o = vec4(film(c), 1.); }"].join("\n");

var VS_BODY = [SKY, "layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec2 aE; uniform mat4 uVP, uM; uniform float uSide; out vec3 vP, vN, vL; out vec2 vE;",
  "void main(){ vec3 p = aP * vec3(uSide, 1., 1.); vL = p; vE = aE; vec4 w = uM * vec4(p, 1.); vP = w.xyz; vN = mat3(uM) * (aN * vec3(uSide, 1., 1.)); gl_Position = uVP * w; }"].join("\n");
var FS_CRAFT = [SKY, LIGHT, "in vec3 vP, vN, vL; in vec2 vE; out vec4 o; uniform sampler2D uZone; uniform vec3 uCase, uTrim; uniform float uSpeed, uZoneK;",
  "void main(){ vec3 N = normalize(vN), V = normalize(uEye - vP); float tag = vE.x; float inside = step(abs(vL.x), 7.62) * step(abs(vL.z), 2.72) * step(vL.y, .12) * step(tag, 1.5); vec4 sh = shadeAt(vL.xz); float lit = tag < 1.5 ? 1. - sh.a * .6 : 1.;",
  "  vec3 base = uCase; if (tag > 1.5 && tag < 2.5) base = mix(uCase, uTrim, smoothstep(10.9, 11.2, abs(vL.x)) * .85); if (tag > 2.5) base = uCase * .8; base = mix(base, vec3(.03, .035, .05), inside);",
  "  vec3 c = base * lightAt(N, vP, lit) * (inside > .5 ? .5 : 1.) + shine(N, V, 60., .2, lit) * (1. - inside * .8);",
  "  if (inside > .5) { vec3 z = textureLod(uZone, vec2((vL.x + 7.5) / 15., (vL.z + 2.5) / 5.), 1.).rgb; c += pow(z, vec3(2.2)) * uZoneK; }",
  "  if (tag < 1.5) { float line = smoothstep(.045, .02, abs(vL.y + .06)) * (1. - inside); c += uTrim * line * (1.1 + .5 * sin(uT * 2. + vL.x * .6)); }",
  "  if (tag > 1.5 && tag < 2.5) { float e = smoothstep(.05, .0, abs(vL.y - (abs(vL.x) - 7.7) * .13 + .17)); c += uTrim * e * .9; }",
  "  if (tag > 3.5) c = mix(uTrim, vec3(1.), .35) * (1.1 + uSpeed * 2.2 + .25 * sin(uT * 31.));",
  "  o = vec4(film(c), 1.); }"].join("\n");

/* Glass: clear in the middle and deeper at the edges, so a hand keeps its outline on pale keys and on dark ones. */
var GLASS = "uniform float uPale; vec4 glass(vec3 N, vec3 V, vec3 tint, float body, float glow){ float nv = max(dot(N, V), 0.), f = pow(1. - nv, 1.7); vec3 R = reflect(-V, N), H = normalize(uLampD + V), S = normalize(uSun + V);" +
  " vec3 inner = tint * (uUpC * .75 + uLampC * .5 * max(dot(N, uLampD), 0.)); vec3 deep = tint * (uUpC * .36 + uLampC * .1), bright = mix(vec3(1.), tint, .4) * (uUpC + uLampC * .35) * .8; vec3 rim = mix(bright, deep, uPale) + sky(R) * mix(.35, .16, uPale); vec3 c = mix(inner, rim, f) + tint * glow * (.55 + f);" +
  " float hot = pow(max(dot(N, H), 0.), 150.) * .8 + pow(max(dot(N, S), 0.), 80.) * .35; float a = clamp(mix(body, .9, f) + glow * .22, 0., 1.); return vec4(film(c) * a + film(uLampC * hot) * min(1., hot), min(1., a + hot * .5)); }";
var VS_CAP = [SKY, "layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec2 aE; layout(location=3) in vec4 aA; layout(location=4) in vec4 aB; layout(location=5) in vec4 aC; layout(location=6) in vec4 aX;",
  "uniform mat4 uVP, uM; uniform float uFlat; uniform vec3 uLampL; out vec3 vP, vN, vL; flat out vec4 vC, vX;",
  "void main(){ vec3 ax = aB.xyz - aA.xyz; float l = max(length(ax), 1e-4); vec3 y = ax / l, x = normalize(abs(y.y) < .9 ? cross(y, vec3(0., 1., 0.)) : cross(y, vec3(1., 0., 0.))), z = cross(x, y);",
  "  vec3 n = x * aN.x + y * aN.y + z * aN.z, p = mix(aA.xyz, aB.xyz, aE.x) + n * mix(aA.w, aB.w, aE.x); vC = aC; vX = aX; vL = p;",
  "  if (uFlat > .5) { vec2 s = p.xz - uLampL.xz / uLampL.y * (p.y - .46); gl_Position = vec4((s + vec2(9.5, 4.2)) / vec2(19., 10.) * 2. - 1., 0., 1.); vP = p; vN = n; return; }",
  "  vec4 w = uM * vec4(p, 1.); vP = w.xyz; vN = mat3(uM) * n; gl_Position = uVP * w; }"].join("\n");
var FS_CAP = [SKY, LIGHT, GLASS, "in vec3 vP, vN, vL; flat in vec4 vC, vX; out vec4 o; uniform float uFlat, uShow, uSolid;",
  "void main(){ if (uFlat > .5) { float k = (vX.y > 2.5 ? .25 : .55) * uShow; o = vec4(vC.rgb * k, k); return; }",
  "  vec3 N = normalize(vN), V = normalize(uEye - vP);",
  "  if (vX.y > .5 && vX.y < 1.5) { vec3 c = vC.rgb * (.35 + .65 * max(dot(N, V), 0.)) * (.8 + vX.x * 1.5); o = vec4(film(c), 1.) * uShow; return; }",
  "  float body = mix(vC.a, max(vC.a, .9), uSolid); vec4 g = glass(N, V, vC.rgb, body, vX.x); float fade = vX.y > 2.5 ? smoothstep(8.4, 5.2, vL.z) * .8 : 1.; o = g * uShow * fade; }"].join("\n");
var FS_PALM = [SKY, LIGHT, GLASS, "in vec3 vP, vN, vL; in vec2 vE; out vec4 o; uniform float uShow, uSolid; uniform vec3 uTrim; uniform float uCuff;",
  "void main(){ vec3 N = normalize(vN), V = normalize(uEye - vP); if (uCuff > .5) { vec3 c = vE.x > .5 ? uTrim * 1.6 : vec3(.85, .9, .96) * lightAt(N, vP, 1.) * .75 + shine(N, V, 60., .3, 1.); o = vec4(film(c), 1.) * uShow * .92; return; }",
  "  o = glass(N, V, vec3(.5, .8, .98), mix(.2, .92, uSolid), 0.) * uShow; }"].join("\n");
var VS_FLATPALM = "layout(location=0) in vec3 aP; uniform mat4 uM; uniform float uSide; uniform vec3 uLampL; void main(){ vec3 p = (uM * vec4(aP * vec3(uSide, 1., 1.), 1.)).xyz; vec2 s = p.xz - uLampL.xz / uLampL.y * (p.y - .46); gl_Position = vec4((s + vec2(9.5, 4.2)) / vec2(19., 10.) * 2. - 1., 0., 1.); }";
var FS_FLATPALM = "out vec4 o; uniform float uShow; void main(){ o = vec4(vec3(.5, .6, .7) * .4, .4) * uShow; }";

var VS_PROP = [SKY, "layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec2 aE; layout(location=3) in vec4 aA; layout(location=4) in vec4 aB; layout(location=5) in vec4 aC;",
  "uniform mat4 uVP; uniform float uGo, uLoop, uKind; out vec3 vP, vN, vL, vQ; flat out vec4 vC; flat out float vSeed; flat out vec3 vZ; out vec2 vE;",
  "mat3 turn(float a){ float c = cos(a), s = sin(a); return mat3(c, 0., -s, 0., 1., 0., s, 0., c); } mat3 tip(float a){ float c = cos(a), s = sin(a); return mat3(1., 0., 0., 0., c, s, 0., -s, c); }",
  "void main(){ vec3 c = aA.xyz, q = aP, z = aB.xyz; if (uLoop > 0.) c.z = " + BEHIND + ". - mod(" + BEHIND + ". - (c.z + uGo), uLoop);",
  "  mat3 r = turn(aB.w); vec3 p; if (uKind == 4.) { p = vec3(q.x * z.x, q.y < .5 ? 0. : z.y - (1. - q.y) * 5., q.z * z.z); } else p = q * z;",
  "  if (uKind == 5.) { r = r * tip(aA.w + uT * (.12 + hash(aA.w) * .2)); } if (uKind == 0.) c.y += sin(uT * .5 + aA.w) * .45; if (uKind == 3.) c.y += sin(uT * .35 + aA.w) * 1.2; if (uKind == 2.) { c.y += sin(uT * .5 + aA.w) * .45; p.x += sin(uT * 1.3 + aA.w + p.y) * .03 * p.y; }",
  "  if (uKind == 6.) r = r * tip(aC.w); if (uKind == 8.) r = r * tip(1.15); vL = q; vQ = p; vZ = z; vE = aE; vSeed = aA.w; vC = aC; vec3 w = c + r * p; vP = w; vN = r * normalize(aN / max(z, vec3(1e-3)) * max(z.x, z.y)); gl_Position = uVP * vec4(w, 1.); }"].join("\n");
var FS_PROP = [SKY, "in vec3 vP, vN, vL, vQ; flat in vec4 vC; flat in float vSeed; flat in vec3 vZ; in vec2 vE; out vec4 o; uniform sampler2D uNoise, uGlyph; uniform float uKind, uLoop; uniform vec3 uUpC, uDnC, uAccent;",
  "float mark(vec2 p, float g, float size){ vec2 u = p / size * .5 + .5; if (g < 0. || u.x < 0. || u.y < 0. || u.x > 1. || u.y > 1.) return 0.; return texture(uGlyph, (vec2(mod(g, 10.), floor(g / 10.)) + u) / 10.).a; }",
  "void main(){ vec3 N = normalize(vN), V = normalize(uEye - vP), base = vC.rgb, glow = vec3(0.); float n = texture(uNoise, vQ.xz * .045 + vSeed).r, m = texture(uNoise, vQ.xy * .06 + vSeed).g, tag = vE.x;",
  "  if (uKind == 0.) { if (tag < .5) { float top = smoothstep(.72, .9, vL.y + (m - .5) * .22); vec3 soil = mix(vec3(.3, .16, .09), vec3(.52, .32, .18), smoothstep(.2, .8, fract(vL.y * 3. + m * .8))); base = mix(soil, vC.rgb * (.72 + .56 * n), top);",
  "      if (vE.y > 1.5) { float k = mark(vL.xz, vC.w, .74); base = mix(base, vec3(.95, .9, .66), k * .92); } } else base = mix(vec3(.27, .2, .2), vec3(.46, .36, .32), m) * (.75 + .35 * vL.y); }",
  "  if (uKind == 2.) base = tag < 2.5 ? vec3(.24, .13, .07) : vC.rgb * (.7 + .4 * vL.y);",
  "  if (uKind == 3.) { if (tag < 4.5) { float a = atan(vL.z, vL.x) * 12. / 6.2832; base = mix(vC.rgb, vec3(.98, .95, .9), step(.5, fract(a * .5))); } else base = vec3(.36, .2, .1); }",
  "  if (uKind == 4.) { base = vC.rgb; if (vE.y < 1.5 && abs(N.y) < .5) { float s = abs(N.x) > .5 ? vQ.z : vQ.x; vec2 cell = vec2(s / .9, vQ.y / 1.5), id = floor(cell), f = fract(cell); float on = hash(id.x * 7.3 + id.y * 3.1 + vSeed + floor(N.x * 2. + N.z * 5.) * 11.);",
  "      float w = smoothstep(.16, .24, f.x) * smoothstep(.84, .76, f.x) * smoothstep(.2, .3, f.y) * smoothstep(.85, .75, f.y); vec3 lamp = on > .82 ? vec3(.45, .85, 1.) : on > .7 ? vec3(1., .45, .75) : vec3(1., .74, .38); float far = smoothstep(120., 40., length(vP - uEye)); glow = lamp * mix(.22, w, .35 + .65 * far) * step(.52, on) * .95; base *= .7; }",
  "    if (vE.y > .93 && vE.y < 1.5) glow += uAccent * .9; if (vE.y > 1.5) { base = vec3(.03, .035, .08); glow += mix(uAccent, vec3(1.), .3) * mark(vL.xz, vC.w, .8) * 1.5; } }",
  "  if (uKind == 5.) { base = vC.rgb * (.55 + .7 * n); if (tag < .5 && vE.y > 1.5) glow = uAccent * mark(vL.xz, vC.w, .78) * .9; if (tag > .5) base = vC.rgb * (.4 + .8 * m); }",
  "  if (uKind == 6.) { base = vC.rgb; glow = vC.rgb * .45; } if (uKind == 7.) { base = vC.rgb; glow = vC.rgb * (.55 + .45 * sin(uT * 3. + vE.y * 25.)); }",
  "  if (uKind == 8.) { base = vC.rgb * (.5 + .6 * n); glow = vC.rgb * (.16 + .5 * pow(1. - max(dot(N, V), 0.), 2.)); if (tag < .5 && vE.y > 1.5) glow += vec3(1.) * mark(vL.xz, vC.w, .8) * .9; }",
  "  vec3 L = uUpC * (.5 + .5 * N.y) + uDnC * (.5 - .5 * N.y) + uSunC * max(dot(N, uSun), 0.) * 1.05 + uSunC * pow(1. - max(dot(N, V), 0.), 3.) * max(dot(-V, uSun), 0.) * .8;",
  "  vec3 c = air(base * L + glow, vP); if (uLoop > 0.) { vec3 d = vP - uEye; float l = length(d); c = mix(c, sky(d / l), smoothstep(150., 205., l)); } o = vec4(film(c), 1.); }"].join("\n");

var VS_FLOOR = [SKY, "uniform mat4 uVP; uniform float uFloor; out vec3 vP; void main(){ vec2 q = vec2(gl_VertexID & 1, gl_VertexID >> 1); vP = vec3((q.x - .5) * 640., uFloor, 60. - q.y * 420.); gl_Position = uVP * vec4(vP, 1.); }"].join("\n");
var FS_FLOOR = [SKY, "in vec3 vP; out vec4 o; uniform sampler2D uNoise; uniform float uGo, uType; uniform vec3 uAccent;",
  "void main(){ vec2 p = vP.xz - vec2(0., uGo); vec3 c; if (uType < 1.5) { float a = texture(uNoise, p * .0052 + uT * .0011).r, b = texture(uNoise, p * .016 - uT * .0019).r, d = texture(uNoise, (p + uSun.xz * 7.) * .0052 + uT * .0011).r; float n = a * .68 + b * .32;",
  "    vec3 sea = mix(vec3(.01, .16, .38), vec3(.02, .36, .56), texture(uNoise, p * .02).r); sea += uSunC * pow(max(texture(uNoise, p * .05 + uT * .01).g - .58, 0.) * 3., 2.) * .35; vec3 cloud = mix(vec3(.5, .62, .86), vec3(1.3, 1.24, 1.14), clamp(.6 + (a - d) * 6., 0., 1.)); c = mix(sea, cloud, smoothstep(.44, .68, n)); }",
  "  else { vec2 g = abs(fract((p + vec2(6.5, 0.)) / 13.) - .5) * 13.; float road = max(smoothstep(4.6, 5.0, g.x), smoothstep(4.6, 5.0, g.y)); c = mix(vec3(.012, .014, .04), vec3(.03, .03, .07), road);",
  "    float lane = floor(p.x / 13. + .5), row = floor(p.y / 13.); float along = fract(p.y * .06 + uT * (.12 + .1 * hash(lane)) * (g.x > 5.7 ? 1. : 1.)); float car = smoothstep(.985, 1., along) * smoothstep(4.9, 5.2, g.x) * smoothstep(6.4, 6.1, g.x); c += vec3(1., .85, .6) * car * 2.2;",
  "    float cross_ = fract(p.x * .06 - uT * (.1 + .1 * hash(row))); c += vec3(1., .16, .2) * smoothstep(.985, 1., cross_) * smoothstep(4.9, 5.2, g.y) * 2.; c += uAccent * .05 * road; }",
  "  o = vec4(film(air(c, vP)), 1.); }"].join("\n");

var VS_SPRITE = ["layout(location=0) in vec4 aA; layout(location=1) in vec4 aC; layout(location=2) in vec4 aX; uniform mat4 uVP, uM; uniform vec3 uR, uU; out vec2 vU; flat out vec4 vC, vX;",
  "void main(){ vec2 q = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 2. - 1.; vU = q; vC = aC; vX = aX; float c = cos(aX.z), s = sin(aX.z); vec2 r = vec2(q.x * c - q.y * s, q.x * s + q.y * c) * aA.w; vec3 w = aA.xyz;",
  "  if (aX.w > .5) w = (uM * vec4(aA.xyz + vec3(r.x, 0., -r.y), 1.)).xyz; else w += uR * r.x + uU * r.y; gl_Position = uVP * vec4(w, 1.); }"].join("\n");
var FS_SPRITE = ["in vec2 vU; flat in vec4 vC, vX; out vec4 o; uniform sampler2D uGlyph;",
  "void main(){ float d = length(vU), a = 0., solid = 0.; if (vX.x < .5) a = pow(max(1. - d, 0.), 2.) + smoothstep(.35, .0, d) * .8; else if (vX.x < 1.5) { a = texture(uGlyph, (vec2(mod(vX.y, 10.), floor(vX.y / 10.)) + vec2(vU.x, -vU.y) * .5 + .5) / 10.).a; solid = 1.; }",
  "  else if (vX.x < 2.5) a = smoothstep(.72, .84, d) * smoothstep(1., .9, d); else a = pow(max(1. - d, 0.), 1.5) * .6; a *= vC.a; if (a < .003) discard; vec3 c = pow(vC.rgb, vec3(.4545)); o = vec4(c * a, a * solid); }"].join("\n");
var VS_BEAM = ["layout(location=0) in vec4 aA; layout(location=1) in vec4 aB; layout(location=2) in vec4 aC; uniform mat4 uVP; uniform vec2 uPix; out vec2 vU; flat out vec4 vC;",
  "void main(){ vec2 q = vec2(gl_VertexID & 1, gl_VertexID >> 1); vec4 a = uVP * vec4(aA.xyz, 1.), b = uVP * vec4(aB.xyz, 1.); if (a.w < .2 || b.w < .2) { gl_Position = vec4(2., 2., 2., 1.); return; }",
  "  vec2 d = (b.xy / b.w - a.xy / a.w) * uPix; float l = length(d); d = l > .001 ? d / l : vec2(1., 0.); vec4 p = mix(a, b, q.y); float w = mix(aA.w, aB.w, q.y); vec2 s = vec2(-d.y, d.x) * (q.x * 2. - 1.); vU = vec2(q.x * 2. - 1., q.y); vC = aC;",
  "  float px = max(w * uPix.y / p.w, .7); p.xy += s * px / uPix * p.w; gl_Position = p; }"].join("\n");
var FS_BEAM = "in vec2 vU; flat in vec4 vC; out vec4 o; void main(){ float a = pow(1. - abs(vU.x), 1.4) * (vC.a > 1. ? vC.a - 1. : vC.a * smoothstep(0., .6, vU.y) * smoothstep(1., .8, vU.y)); vec3 c = pow(vC.rgb, vec3(.4545)); o = vec4(mix(c, vec3(1.), pow(1. - abs(vU.x), 6.) * .6) * a, 0.); }";

/* Where the camera stands. A screen may keep a space clear for the keyboard
   (see frameIn): the camera then comes as close as that space allows, with foot
   of its height left for the hands and wide of its width filled. Without one,
   the front of the keyboard sits at low. */
var SHOTS = {
  hero: { yaw: -0.42, pitch: 0.46, dist: 21, at: [0, 0.4, 0.6], fov: 0.74, low: -0.8, wide: 0.98, foot: 0.12 },
  learn: { yaw: 0, pitch: 0.92, dist: 15.5, at: [0, 0.2, 0.6], fov: 0.66, low: -0.72, wide: 0.8, foot: 0.13 },
  fly: { yaw: 0, pitch: 0.52, dist: 17, at: [0, 0.3, 0.4], fov: 0.76, low: -0.8, wide: 0.8, foot: 0.12 },
  top: { yaw: 0, pitch: 1.5, dist: 19, at: [0, 0, 0.9], fov: 0.55, low: -0.7, wide: 0.86, foot: 0.12 },
  side: { yaw: 1.05, pitch: 0.34, dist: 16.5, at: [0.8, 0.4, 1.0], fov: 0.66, low: -0.62, wide: 0.7, foot: 0.24 },
  heat: { yaw: 0, pitch: 1.1, dist: 17, at: [0, 0, 0], fov: 0.6, low: -0.94, wide: 0.95, foot: 0.04 },
  game: { yaw: 0, pitch: 0.34, dist: 20, at: [0, 1.4, 0], fov: 0.9, low: -0.95, wide: 0.97, free: true },
  map: { yaw: 0, pitch: 0.3, dist: 22, at: [0, 1.5, 0], fov: 0.8, low: -1.22, wide: 0.97, free: true }
};
var CORNERS = []; [-7.95, 7.95].forEach(function (x) { [-2.95, 2.95].forEach(function (z) { CORNERS.push([x, 0.05, z], [x, 0.75, z]); }); });

function Scene(canvas, layout, o) {
  this.canvas = canvas; this.o = o || {}; this.rich = this.o.rich !== false; this.flat = false;
  this.t = 0; this.last = 0; this.running = false; this.calm = !!this.o.calm; this.scale = 1; this.slow = 0; this.times = [];
  this.go = 0; this.goal = 0; this.speed = 0; this.drift = 1; this.shake = 0; this.dead = false;
  this.keys = new Float32Array(256); this.tints = new Float32Array(256); this.press = {}; this.soft = {};
  this.sparks = []; this.letters = []; this.rings = []; this.beams = []; this.arc = null; this.gate = null; this.ghostAt = null; this.comets = []; this.also = []; this.auto = null;
  this.view = { yaw: 0, pitch: 0, zoom: 1 }; this.shot = "hero"; this.cam = null; this.mist = 0; this.lead = null; this.handsMode = "glass"; this.lettersOn = 1; this.lettersNow = 1; this.heatK = 0;
  this.world = null; this.look = null;
  this.build(); this.sway();
  this.setLayout(layout); this.setSkin(this.o.skin || "cloud"); this.setWorld(this.o.world || "isles", true);
  this.resize();
}
Scene.prototype.build = function () {
  var k = this.kit = new GLKit(this.canvas), gl = k.gl, self = this, S = ["aA", "aC", "aX"];
  if (!gl) throw new Error("no 3D here");
  this.pr = {
    sky: k.program(VS_SKY, FS_SKY), key: k.program(VS_KEY, FS_KEY), craft: k.program(VS_BODY, FS_CRAFT), cap: k.program(VS_CAP, FS_CAP), palm: k.program(VS_BODY, FS_PALM), flat: k.program(VS_FLATPALM, FS_FLATPALM),
    prop: k.program(VS_PROP, FS_PROP), floor: k.program(VS_FLOOR, FS_FLOOR), sprite: k.program(VS_SPRITE, FS_SPRITE, S), beam: k.program(VS_BEAM, FS_BEAM, ["aA", "aB", "aC"])
  };
  this.tex = { noise: k.picture(noiseCanvas(), true), glyph: k.picture(glyphCanvas()), legend: null, zone: null };
  this.shade = k.target(512, 256);
  this.empty = gl.createVertexArray();
  var up = function (m) { return k.upload(m); };
  this.me = { cap: up(capsuleMesh(14, 5)), palm: up(palmMesh()), cuff: up(cuffMesh()), craft: up(craftMesh()), land: up(landShape()), tree: up(treeShape()), balloon: up(balloonShape()), tower: up(capShape()), stone: up(capShape(true)), rock: up(rockShape()), plane: up(planeShape()), ring: up(ringShape()) };
  this.capBuf = k.buffer(new Float32Array(16 * 160), true); this.vaCap = k.bind(this.me.cap, this.capBuf, 4);
  this.vaPalm = k.bind(this.me.palm); this.vaCuff = k.bind(this.me.cuff); this.vaCraft = k.bind(this.me.craft);
  this.one = k.buffer(new Float32Array(12 * 16), true); this.oneData = new Float32Array(12 * 16);
  this.vaPlane = k.bind(this.me.plane, this.one, 3); this.vaRing = k.bind(this.me.ring, this.one, 3); this.vaComet = k.bind(this.me.stone, this.one, 3);
  this.sprData = new Float32Array(12 * 420); this.sprBuf = k.buffer(this.sprData, true); this.beamData = new Float32Array(12 * 160); this.beamBuf = k.buffer(this.beamData, true);
  function loose(buf) { var va = gl.createVertexArray(); gl.bindVertexArray(va); gl.bindBuffer(gl.ARRAY_BUFFER, buf); for (var i = 0; i < 3; i++) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 4, gl.FLOAT, false, 48, i * 16); gl.vertexAttribDivisor(i, 1); } gl.bindVertexArray(null); return va; }
  this.vaSpr = loose(this.sprBuf); this.vaBeam = loose(this.beamBuf);
  var rnd = rngOf(31); this.streaks = [];
  for (var i = 0; i < 40; i++) { var a = rnd() * 6.283, r = 13 + rnd() * 30; this.streaks.push([Math.cos(a) * r * 1.3, Math.sin(a) * r * 0.8 + 1, rnd() * 130, 0.4 + rnd() * 0.6]); }
  canvasLost(this.canvas, function () { self.dead = true; self.stop(); if (self.o.lost) self.o.lost(); });
};
function canvasLost(c, fn) { c.addEventListener("webglcontextlost", function (e) { e.preventDefault(); fn(); }); }
/* The keys of one layout, made solid. */
Scene.prototype.shape = function (layout) {
  var k = this.kit;
  this.vaKeys = k.bind(k.upload(keysMesh(layout)));
  this.tex.legend = k.picture(legendCanvas(layout), false, this.tex.legend); this.tex.zone = k.picture(zoneCanvas(layout), false, this.tex.zone);
};
Scene.prototype.setLayout = function (layout) {
  this.layout = layout; this.index = {}; this.press = {}; this.soft = {};
  var self = this; layout.keys.forEach(function (key, i) { self.index[key.code] = i; });
  this.shape(layout);
  this.hands = new Hands(layout); this.hands.want = this.hands.show = this.handsMode === "off" ? 0 : 1;
  this.keys.fill(0); this.paint();
};
/* Draw the letters again once the fonts have arrived. */
Scene.prototype.fresh = function () { this.tex.legend = this.kit.picture(legendCanvas(this.layout), false, this.tex.legend); this.tex.glyph = this.kit.picture(glyphCanvas(), false, this.tex.glyph); };
Scene.prototype.paint = function () {
  var self = this;
  this.layout.keys.forEach(function (k, i) { var c = (self.heatMap && self.heatMap[k.code]) || (self.heatMap ? [0.32, 0.36, 0.42] : FINGER_LIGHT[k.finger]); self.tints.set([c[0], c[1], c[2], 1], i * 4); });
};
Scene.prototype.setSkin = function (id) { var s = skinOf(id), c = lin(s.cap); this.skin = { cap: c, ink: lin(s.ink), body: lin(s.body), trim: lin(s.trim), tint: s.tint, glow: s.glow, pale: c[0] + c[1] + c[2] > 1 ? 1 : 0 }; };
/* Colours for the keys from a student's record: { code: [r, g, b] }, or null to put them back. */
Scene.prototype.heat = function (map) { this.heatMap = map; this.paint(); this.hands.want = map || this.handsMode === "off" ? 0 : 1; };
Scene.prototype.setHands = function (mode) { this.handsMode = mode; this.hands.want = mode === "off" || this.heatMap ? 0 : 1; };
Scene.prototype.hide = function (what) { this.lettersOn = what === "letters" || what === "all" ? 0 : 1; this.hands.want = what === "hands" || what === "all" || this.handsMode === "off" || this.heatMap ? 0 : 1; };
/* Keys not met yet are dimmed, so there is less to look at. */
Scene.prototype.known = function (codes) { var self = this; this.layout.keys.forEach(function (k, i) { self.keys[i * 4 + 3] = codes && codes.indexOf(k.code) < 0 ? 1 : 0; }); };
function lookOf(id) { var w = WORLDS[id]; return { sky: lin(w.sky), hor: lin(w.hor), gnd: lin(w.gnd), sun: norm3(w.sun), sunc: mul3(lin(w.sunc), w.sunk), accent: lin(w.accent), lamp: w.lamp, amb: w.amb, fog: w.fog, mood: w.mood }; }
function mixLook(a, b, t) { var o = {}; Object.keys(b).forEach(function (k) { o[k] = typeof b[k] === "number" ? lerp(a[k], b[k], t) : mix3(a[k], b[k], t); }); o.sun = norm3(o.sun); return o; }
Scene.prototype.setWorld = function (id, now) {
  if (!WORLDS[id]) id = "isles";
  if (this.want === id) return;
  this.want = id;
  if (now || !this.world) { this.look = lookOf(id); this.fill(id); this.mist = 0; this.swap = null; }
  else this.swap = { from: this.look, to: lookOf(id), t: 0, id: id, done: false };
};
Scene.prototype.fill = function (id) {
  var k = this.kit, gl = k.gl, p = propsFor(id, this.rich), self = this, kind = { land: 0, tree: 2, balloon: 3, tower: 4, cap: 5, rock: 5 }, mesh = { land: "land", tree: "tree", balloon: "balloon", tower: "tower", cap: "stone", rock: "rock" };
  (this.props || []).forEach(function (q) { gl.deleteBuffer(q.buf); gl.deleteVertexArray(q.va.va); });
  this.props = Object.keys(p).filter(function (n) { return p[n].length; }).map(function (n) { var b = k.buffer(new Float32Array(p[n])); return { buf: b, va: k.bind(self.me[mesh[n]], b, 3), n: p[n].length / 12, kind: kind[n], lettered: n === "cap" }; });
  this.world = id; this.floor = WORLDS[id].floor; this.floorY = WORLDS[id].floorY;
};
Scene.prototype.resize = function () {
  var r = this.canvas.getBoundingClientRect(), d = Math.min(window.devicePixelRatio || 1, 1.6) * this.scale, w = Math.max(2, Math.round(r.width * d)), h = Math.max(2, Math.round(r.height * d));
  if (this.wide !== r.width || this.high !== r.height) this.cam = null;
  this.wide = r.width || 1; this.high = r.height || 1;
  if (this.canvas.width !== w || this.canvas.height !== h) { this.canvas.width = w; this.canvas.height = h; }
};
/* The space kept clear for the keyboard: how far it is from each side, in pixels. */
Scene.prototype.frameIn = function (space) { this.space = space; };
Scene.prototype.setShot = function (name) { if (this.shot !== name) { this.shot = name; } };
/* The student's own turn of the camera, kept until they change view. */
Scene.prototype.orbit = function (dx, dy) { this.view.yaw = clamp(this.view.yaw + dx, -1.5, 1.5); this.view.pitch = clamp(this.view.pitch + dy, -0.5, 0.9); };
Scene.prototype.zoom = function (k) { this.view.zoom = clamp(this.view.zoom * k, 0.55, 1.6); };
Scene.prototype.straighten = function () { this.view = { yaw: 0, pitch: 0, zoom: 1 }; };

/* -------------------------------------------------------- what happens */
Scene.prototype.aim = function (way, then, soft) { this.next = way; this.then = then; this.soften = soft ? 0.0 : 1; this.hands.point(soft ? null : way, soft ? null : then); };
/* Several keys to light at once, for resting a whole hand. */
Scene.prototype.light = function (codes) { this.also = codes || []; };
Scene.prototype.down = function (code) { this.press[code] = true; };
Scene.prototype.up = function (code) { delete this.press[code]; };
Scene.prototype.allUp = function () { this.press = {}; };
Scene.prototype.flash = function (code, v) { var i = this.index[code]; if (i !== undefined) this.keys[i * 4 + 2] = v; };
/* The right key: its finger taps it, a letter flies up from it and the world moves on. */
Scene.prototype.good = function (way, ch, quiet) {
  if (!way) return;
  this.hands.tap(way); this.flash(way.code, 1); this.soft[way.code] = this.t + 0.09;
  if (quiet) return;
  var p = keyPlace(way.key), c = FINGER_LIGHT[way.finger], g = ch && ch !== " " && ch !== "\n" ? glyphIndex(ch) : -1, i;
  this.rings.push({ p: [p[0], p[1] + 0.03, p[2]], c: c, t: 0, r: way.code === "Space" ? 1.5 : 0.75 });
  if (g >= 0 && !this.calm && this.letters.length < 40) this.letters.push({ p: mulP(this.M, [p[0], p[1] + 0.3, p[2]]), v: [p[0] * 0.35, 5.5, -9], g: g, c: mix3(c, [1, 1, 1], 0.35), t: 0, a: (Math.random() - 0.5) * 0.4 });
  if (!this.calm) for (i = 0; i < 5; i++) this.spark(mulP(this.M, [p[0] + (Math.random() - 0.5) * 0.6, p[1] + 0.1, p[2] + (Math.random() - 0.5) * 0.6]), [(Math.random() - 0.5) * 3, 2.5 + Math.random() * 3, (Math.random() - 0.5) * 3 - 1], c, 0.11 + Math.random() * 0.08, 0.6);
};
Scene.prototype.spark = function (p, v, c, s, life) { if (this.sparks.length < 260) this.sparks.push({ p: p, v: v, c: c, s: s, t: 0, l: life || 0.7 }); };
/* The wrong key: it blushes, and a line of light leads from it to the right one. */
Scene.prototype.bad = function (got, way) {
  this.flash(got, -1); if (!this.calm) this.shake = 0.16;
  var a = this.layout.byCode[got];
  if (a && way && way.code !== got) this.arc = { a: keyPlace(a), b: keyPlace(way.key), t: 0, c: FINGER_LIGHT[way.finger] };
};
Scene.prototype.travel = function (chars, each) { this.goal += chars * (each || 3.2); };
/* The next ring is this many letters away; last says whether it is the finish. */
Scene.prototype.setGate = function (g) { this.gate = g; };
Scene.prototype.ghost = function (d) { this.ghostTo = d; if (d === null) this.ghostAt = null; else if (this.ghostAt === null) this.ghostAt = d; };
Scene.prototype.beam = function (code, to, c) { var k = this.layout.byCode[code], p = k ? keyPlace(k) : [0, 0.5, 0]; this.beams.push({ a: mulP(this.M, p), b: to, c: c || [0.4, 0.9, 1], t: 0 }); };
Scene.prototype.burst = function (at, c, n, word) {
  var i; n = this.calm ? Math.min(n, 6) : n;
  for (i = 0; i < n; i++) { var a = Math.random() * 6.28, b = Math.random() * 3.14, s = 5 + Math.random() * 12; this.spark(at.slice(), [Math.cos(a) * Math.sin(b) * s, Math.cos(b) * s, Math.sin(a) * Math.sin(b) * s + 5], i % 3 ? c : [1, 1, 1], 0.25 + Math.random() * 0.3, 0.9); }
  (word || "").split("").forEach(function (ch, k, all) { var g = glyphIndex(ch); if (g >= 0 && this.letters.length < 60) this.letters.push({ p: at.slice(), v: [(k - all.length / 2) * 2.6, 6 + Math.random() * 4, 7], g: g, c: [1, 1, 1], t: 0, a: 0, big: 1.5 }); }, this);
};
/* Type by itself, slowly, to show how it is done. Stops as soon as it is told to. */
Scene.prototype.show = function (text, gap) { this.auto = text ? { s: text, i: 0, at: this.t + 0.5, gap: gap || 0.42 } : null; if (!text) this.aim(null, null); };

/* ------------------------------------------------------------- picking */
Scene.prototype.rayAt = function (px, py) {
  var c = this.now; if (!c) return null;
  var x = px / this.wide * 2 - 1, y = 1 - py / this.high * 2;
  return norm3(add3(add3(c.f, mul3(c.r, (x - c.across) * c.tx)), mul3(c.u, (y - c.up) * c.ty)));
};
Scene.prototype.pick = function (px, py) {
  var d = this.rayAt(px, py); if (!d || !this.M) return null;
  var e = undoP(this.M, this.now.eye), v = undoP(this.M, add3(this.now.eye, d)); v = sub3(v, e);
  if (Math.abs(v[1]) < 1e-4) return null;
  var t = (KEY_TOP - e[1]) / v[1]; if (t < 0) return null;
  var x = e[0] + v[0] * t + WIDE / 2, z = e[2] + v[2] * t + DEEP / 2;
  if (x < -0.15 || z < -0.15 || x > WIDE + 0.15 || z > DEEP + 0.15) return null;
  var row = clamp(Math.floor(z), 0, 4), hit = null;
  this.layout.keys.forEach(function (k) { if (k.tall && ((row === 1 && x >= k.x) || (row === 2 && x >= k.x + 0.25))) hit = hit || k; if (k.row === row && x >= k.x && x < k.x + k.w) hit = k; });
  return hit ? hit.code : null;
};
/* Where a place in the world is on the page, in pixels. */
Scene.prototype.project = function (p) { if (!this.VP) return null; var q = mulP4(this.VP, p); if (q[3] < 0.2) return null; return { x: (q[0] / q[3] + 1) / 2 * this.wide, y: (1 - q[1] / q[3]) / 2 * this.high, near: q[3] }; };
Scene.prototype.keyAt = function (code) { var k = this.layout.byCode[code]; return k && this.M ? this.project(mulP(this.M, keyPlace(k))) : null; };

/* ------------------------------------------------------------- a frame */
Scene.prototype.start = function () { if (this.running || this.dead) return; this.running = true; this.last = 0; var self = this; this.raf = requestAnimationFrame(function f(t) { if (!self.running) return; self.raf = requestAnimationFrame(f); self.tick(t); }); };
Scene.prototype.stop = function () { this.running = false; if (this.raf) cancelAnimationFrame(this.raf); };
Scene.prototype.tick = function (now) {
  var dt = this.last ? Math.min(0.1, (now - this.last) / 1000) : 0.016;
  if (this.last) this.measure(now - this.last);
  this.last = now; this.step(dt); this.draw();
  if (this.o.frame) this.o.frame(dt);
};
/* Keep it smooth: fewer pixels first, then fewer things, then the flat view. */
Scene.prototype.measure = function (ms) {
  if (ms > 400) return;
  this.times.push(ms);
  if (this.times.length < 45) return;
  var m = median(this.times); this.times = [];
  if (m > 24 && this.scale > 0.55) { this.scale = Math.max(0.55, this.scale * (m > 45 ? 0.7 : 0.85)); this.resize(); }
  else if (m > 30 && this.rich) { this.rich = false; this.fill(this.world); }
  else if (m > 70) { this.slow++; if (this.slow > 1 && this.o.slow) { this.slow = -999; this.o.slow(); } }
};
/* The whole craft sways a little, like a boat. */
Scene.prototype.sway = function () { var t = this.t, k = this.calm ? 0 : 1; this.M = placeM(this.M || mat(), 0, k * Math.sin(t * 0.9) * 0.07, 0, 0, 0.09 + k * Math.sin(t * 0.7) * 0.006, k * Math.sin(t * 0.53) * 0.012); };
Scene.prototype.step = function (dt) {
  var i, k, self = this;
  this.t += dt;
  // the road: a push for every letter, and a gentle drift when nothing is typed
  if (!this.calm) this.goal += this.drift * dt * 1.6;
  var was = this.go; this.go += (this.goal - this.go) * (1 - Math.exp(-dt * 2.6)); this.speed += ((this.go - was) / Math.max(dt, 0.001) - this.speed) * Math.min(1, dt * 5);
  if (this.calm) this.speed = 0;
  if (this.auto && this.t > this.auto.at) {
    var A = this.auto, ch = A.s[A.i % A.s.length], w = wayTo(this.layout, ch);
    if (w) this.good(w, ch, false);
    A.i++; A.at = this.t + A.gap * (0.75 + Math.random() * 0.5);
    this.hands.point(wayTo(this.layout, A.s[A.i % A.s.length]), wayTo(this.layout, A.s[(A.i + 1) % A.s.length])); this.goal += 3;
  }
  this.layout.keys.forEach(function (key, n) {
    var o = n * 4, K = self.keys, to = self.press[key.code] || self.soft[key.code] > self.t ? 1 : 0, g = 0;
    K[o] += (to - K[o]) * Math.min(1, dt * (to ? 42 : 16));
    if (self.next && self.soften) { if (self.next.code === key.code) g = 1; else if (self.next.shift === key.code) g = 0.9; }
    if (self.also.indexOf(key.code) >= 0) g = 0.8;
    K[o + 1] += (g - K[o + 1]) * Math.min(1, dt * 16);
    K[o + 2] *= Math.exp(-dt * (K[o + 2] < 0 ? 3.2 : 6.5));
  });
  this.lettersNow += (this.lettersOn - this.lettersNow) * Math.min(1, dt * 5); this.heatK += ((this.heatMap ? 1 : 0) - this.heatK) * Math.min(1, dt * 5);
  this.shake *= Math.exp(-dt * 9);
  this.hands.update(dt, 0, this.calm);
  // changing worlds: mist comes down, the scenery changes behind it, and the mist lifts
  if (this.swap) {
    var s = this.swap; s.t += dt / (this.calm ? 0.35 : 1.15);
    this.look = mixLook(s.from, s.to, ease((s.t - 0.15) / 0.7)); this.mist = ease(Math.min(s.t, 1 - s.t) * 2.6);
    if (s.t > 0.5 && !s.done) { this.fill(s.id); s.done = true; }
    if (s.t >= 1) { this.look = s.to; this.mist = 0; this.swap = null; }
  }
  if (this.ghostTo !== undefined && this.ghostTo !== null && this.ghostAt !== null) this.ghostAt += (this.ghostTo - this.ghostAt) * Math.min(1, dt * 3);
  for (i = this.sparks.length - 1; i >= 0; i--) { k = this.sparks[i]; k.t += dt; k.v[1] -= dt * 7; k.p = add3(k.p, mul3(k.v, dt)); if (k.t > k.l) this.sparks.splice(i, 1); }
  for (i = this.letters.length - 1; i >= 0; i--) { k = this.letters[i]; k.t += dt; k.v[1] -= dt * 1.5; k.v[2] -= dt * (14 + this.speed * 0.6); k.p = add3(k.p, mul3(k.v, dt)); if (k.t > 1.5) this.letters.splice(i, 1); }
  for (i = this.rings.length - 1; i >= 0; i--) { this.rings[i].t += dt * 2.6; if (this.rings[i].t > 1) this.rings.splice(i, 1); }
  for (i = this.beams.length - 1; i >= 0; i--) { this.beams[i].t += dt * 5; if (this.beams[i].t > 1) this.beams.splice(i, 1); }
  if (this.arc) { this.arc.t += dt; if (this.arc.t > 1.5) this.arc = null; }
  this.sway(); this.frameCamera(dt);
};
Scene.prototype.frameCamera = function (dt) {
  var s = SHOTS[this.shot] || SHOTS.learn, W = this.wide, H = this.high, asp = W / H, v = this.view, tall = asp < 1, c = this.cam, k = c ? 1 - Math.exp(-dt * 4) : 1, i, q = s.free ? null : this.space;
  var goal = { yaw: s.yaw * (tall ? 0.55 : 1) + v.yaw, pitch: clamp(s.pitch + v.pitch + (tall && !s.free ? 0.24 : 0), 0.12, 1.52), dist: s.dist, near: 1 / v.zoom, at: s.at, fov: s.fov, wide: tall && !q ? 0.97 : lerp(0.97, s.wide, clamp((W - 500) / 700, 0, 1)),
    x0: q ? -1 + 2 * q.l / W : -1, x1: q ? 1 - 2 * q.r / W : 1, y0: q ? -1 + 2 * q.b / H : s.low, y1: q ? 1 - 2 * q.t / H : 1 };
  if (q) goal.y0 += (goal.y1 - goal.y0) * s.foot;
  if (!c) c = this.cam = JSON.parse(JSON.stringify(goal));
  else { Object.keys(goal).forEach(function (n) { if (n !== "at") c[n] = lerp(c[n], goal[n], k); }); c.at = mix3(c.at, goal.at, k); }
  var dir = [Math.sin(c.yaw) * Math.cos(c.pitch), Math.sin(c.pitch), Math.cos(c.yaw) * Math.cos(c.pitch)], ty = Math.tan(c.fov / 2), tx = ty * asp, back = c.dist, V = mat(), eye, box, room = c.y1 - c.y0;
  /* The part of the picture that the keyboard covers from here. */
  function look() {
    var b = { l: 9, r: -9, lo: 9, hi: -9 };
    eye = add3(c.at, mul3(dir, back)); lookAt(V, eye, c.at);
    CORNERS.forEach(function (p) { var q = mulP(V, p), d = Math.max(0.5, -q[2]), x = q[0] / (d * tx), y = q[1] / (d * ty); b.l = Math.min(b.l, x); b.r = Math.max(b.r, x); b.lo = Math.min(b.lo, y); b.hi = Math.max(b.hi, y); });
    return b;
  }
  box = look();
  if (q || tall) for (i = 0; i < 6; i++) {
    var much = Math.max((box.r - box.l) / ((c.x1 - c.x0) * c.wide), q ? (box.hi - box.lo) / room : 0) / c.near;
    if (Math.abs(much - 1) < 0.004) break;
    back = clamp(back * much, 9, 120); box = look();
  }
  else if (Math.abs(c.near - 1) > 0.01) { back /= c.near; box = look(); }
  // slide the picture so that the keyboard sits in its space, sharing out any room left over
  var up = c.y0 - box.lo + (q ? Math.max(0, room - (box.hi - box.lo)) * 0.45 : 0), across = (c.x0 + c.x1) / 2 - (q ? (box.l + box.r) / 2 : 0);
  var r = [V[0], V[4], V[8]], u = [V[1], V[5], V[9]], f = [-V[2], -V[6], -V[10]];
  if (this.shake > 0.004) { eye = add3(eye, mul3(r, Math.sin(this.t * 70) * this.shake * 0.5)); lookAt(V, eye, add3(eye, f)); }
  this.now = { eye: eye, r: r, u: u, f: f, tx: tx, ty: ty, up: up, across: across };
  this.VP = mulM(this.VP || mat(), lens(mat(), c.fov, asp, 0.5, 420, up, across), V);
};
Scene.prototype.common = function (P) {
  var gl = this.kit.gl, a = P.at, L = this.look;
  gl.useProgram(P.p);
  function v(n, x) { if (a[n]) gl.uniform3fv(a[n], x); } function f(n, x) { if (a[n]) gl.uniform1f(a[n], x); }
  v("uEye", this.now.eye); v("uSun", L.sun); v("uSunC", L.sunc); v("uSky", L.sky); v("uHor", L.hor); v("uGnd", L.gnd); f("uFog", L.fog); f("uT", this.t % 1000); f("uMist", this.mist); f("uMood", L.mood); v("uAccent", L.accent);
  v("uUpC", mul3(add3(mul3(mix3(L.sky, L.hor, 0.5), 0.55), [0.26, 0.28, 0.32]), L.amb)); v("uDnC", mul3(add3(mul3(L.gnd, 0.5), [0.08, 0.08, 0.1]), L.amb));
  v("uLampD", this.lampW); v("uLampC", mul3([1, 0.97, 0.92], L.lamp * 1.15));
  if (a.uL) { gl.uniform4fv(a.uL, this.spots); gl.uniform3fv(a.uLC, this.spotC); }
  if (a.uVP) gl.uniformMatrix4fv(a.uVP, false, this.VP);
  if (a.uM) gl.uniformMatrix4fv(a.uM, false, this.M);
  v("uR", this.now.r); v("uU", this.now.u); v("uF", this.now.f); v("uTrim", this.skin.trim);
  f("uPale", this.skin.pale); f("uGo", ((this.go % LONG) + LONG) % LONG); f("uShow", this.hands.show); f("uSolid", this.handsMode === "solid" ? 1 : 0);
  return { v: v, f: f };
};
Scene.prototype.texAt = function (P, name, unit, t) { var gl = this.kit.gl; if (!P.at[name]) return; gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t); gl.uniform1i(P.at[name], unit); };
Scene.prototype.draw = function () {
  var gl = this.kit.gl, S = this, p = this.pr, u;
  if (this.dead || gl.isContextLost()) return;
  var LD = norm3([-0.38, 0.86, 0.34]); this.lampW = norm3(sub3(mulP(this.M, LD), mulP(this.M, [0, 0, 0])));
  // small lamps at the glowing keys, so their light falls on the keys beside them and on the hands
  this.spots = new Float32Array(16); this.spotC = new Float32Array(12); var n = 0;
  this.layout.keys.forEach(function (k, j) { var g = S.keys[j * 4 + 1] * 0.75 + Math.max(0, S.keys[j * 4 + 2]) * 0.9, r = Math.max(0, -S.keys[j * 4 + 2]); if (n < 4 && (g > 0.08 || r > 0.08)) { var q = mulP(S.M, add3(keyPlace(k), [0, 0.55, 0])), c = r > g ? [1, 0.08, 0.1] : FINGER_LIGHT[k.finger]; S.spots.set([q[0], q[1], q[2], 1.6], n * 4); S.spotC.set(mul3(c, Math.max(g, r) * 1.1), n * 3); n++; } });
  this.kit.refill(this.capBuf, this.hands.data, 16 * (this.hands.inner + this.hands.shells));

  // 1. the hands' shadow, tinted like light through coloured glass
  gl.bindFramebuffer(gl.FRAMEBUFFER, this.shade.f); gl.viewport(0, 0, this.shade.w, this.shade.h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
  gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.enable(gl.BLEND); gl.blendEquation(gl.MAX); gl.blendFunc(gl.ONE, gl.ONE);
  if (this.hands.show > 0.02) {
    u = this.common(p.cap); u.f("uFlat", 1); u.v("uLampL", LD); this.texAt(p.cap, "uShade", 2, this.tex.noise);
    gl.bindVertexArray(this.vaCap.va); this.instances(this.hands.inner, this.hands.shells);
    u = this.common(p.flat); u.v("uLampL", LD); gl.bindVertexArray(this.vaPalm.va);
    this.hands.palm.forEach(function (h) { if (!h) return; gl.uniformMatrix4fv(p.flat.at.uM, false, h.m); u.f("uSide", h.side); gl.drawElements(gl.TRIANGLES, S.vaPalm.n, S.vaPalm.type, 0); });
  }
  gl.blendEquation(gl.FUNC_ADD); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, this.shade.t); gl.generateMipmap(gl.TEXTURE_2D);

  // 2. everything solid
  gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, this.canvas.width, this.canvas.height); gl.clearColor(0, 0, 0, 1); gl.depthMask(true); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  gl.disable(gl.BLEND); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.enable(gl.CULL_FACE); gl.cullFace(gl.BACK);
  u = this.common(p.key); this.texAt(p.key, "uLegend", 0, this.tex.legend); this.texAt(p.key, "uShade", 2, this.shade.t);
  gl.uniform4fv(p.key.at.uKey, this.keys); gl.uniform4fv(p.key.at.uTint, this.tints); u.v("uCap", this.skin.cap); u.v("uInk", this.heatK > 0.5 ? [0.01, 0.02, 0.03] : this.skin.ink); u.f("uTintK", lerp(this.skin.tint, 0.95, this.heatK)); u.f("uInkGlow", this.skin.glow * (1 - this.heatK)); u.f("uLetters", Math.max(this.lettersNow, this.heatK));
  gl.bindVertexArray(this.vaKeys.va); gl.drawElements(gl.TRIANGLES, this.vaKeys.n, this.vaKeys.type, 0);
  u = this.common(p.craft); this.texAt(p.craft, "uZone", 0, this.tex.zone); this.texAt(p.craft, "uShade", 2, this.shade.t); u.v("uCase", this.skin.body); u.f("uSpeed", clamp(this.speed / 16, 0, 1)); u.f("uSide", 1); u.f("uZoneK", this.heatMap ? 0.05 : this.skin.glow ? 0.95 : 0.55);
  gl.bindVertexArray(this.vaCraft.va); gl.drawElements(gl.TRIANGLES, this.vaCraft.n, this.vaCraft.type, 0);
  u = this.common(p.prop); this.texAt(p.prop, "uNoise", 0, this.tex.noise); this.texAt(p.prop, "uGlyph", 1, this.tex.glyph);
  u.f("uLoop", LONG);
  this.props.forEach(function (q) { if (S.bare && q.lettered) return; u.f("uKind", q.kind); gl.bindVertexArray(q.va.va); gl.drawElementsInstanced(gl.TRIANGLES, q.va.n, q.va.type, 0, q.n); });
  this.singles(u);
  if (this.floor) { u = this.common(p.floor); this.texAt(p.floor, "uNoise", 0, this.tex.noise); u.f("uFloor", this.floorY); u.f("uType", this.floor); gl.disable(gl.CULL_FACE); gl.bindVertexArray(this.empty); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); }
  u = this.common(p.sky); this.texAt(p.sky, "uNoise", 0, this.tex.noise); gl.uniform4f(p.sky.at.uRay, this.now.tx, this.now.ty, this.now.up, this.now.across); gl.disable(gl.CULL_FACE); gl.bindVertexArray(this.empty); gl.drawArrays(gl.TRIANGLES, 0, 3);

  // 3. light: streaks, rings on the keys, sparks and flying letters
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false);
  this.drawBeams(); this.drawSprites(false);

  // 4. the hands: the lights inside, then the glass, front skin only
  if (this.hands.show > 0.02) {
    u = this.common(p.cap); u.f("uFlat", 0); this.texAt(p.cap, "uShade", 2, this.shade.t); gl.enable(gl.CULL_FACE); gl.bindVertexArray(this.vaCap.va);
    gl.depthMask(true); this.instances(0, this.hands.inner);
    u = this.common(p.palm); this.texAt(p.palm, "uShade", 2, this.shade.t); u.f("uCuff", 1); gl.disable(gl.CULL_FACE); gl.bindVertexArray(this.vaCuff.va); this.eachPalm(p.palm, u, this.vaCuff);
    gl.colorMask(false, false, false, false); gl.enable(gl.CULL_FACE);
    this.common(p.cap); gl.bindVertexArray(this.vaCap.va); this.instances(this.hands.inner, this.hands.shells);
    u = this.common(p.palm); u.f("uCuff", 0); gl.bindVertexArray(this.vaPalm.va); this.eachPalm(p.palm, u, this.vaPalm);
    gl.colorMask(true, true, true, true); gl.depthMask(false);
    u.f("uCuff", 0); this.eachPalm(p.palm, u, this.vaPalm);
    this.common(p.cap); gl.bindVertexArray(this.vaCap.va); this.instances(this.hands.inner, this.hands.shells);
    gl.frontFace(gl.CCW);
  }
  this.drawSprites(true);
  gl.depthMask(true); gl.disable(gl.BLEND); gl.bindVertexArray(null);
};
Scene.prototype.eachPalm = function (P, u, va) { var gl = this.kit.gl; this.hands.palm.forEach(function (h) { if (!h) return; gl.frontFace(h.side < 0 ? gl.CW : gl.CCW); u.f("uSide", h.side); gl.uniformMatrix4fv(P.at.uM, false, mulM(mat(), this.M, h.m)); gl.drawElements(gl.TRIANGLES, va.n, va.type, 0); }, this); gl.frontFace(gl.CCW); };
/* Some of the capsules: the ones from first on. */
Scene.prototype.instances = function (first, n) {
  var gl = this.kit.gl, i; if (!n) return;
  gl.bindBuffer(gl.ARRAY_BUFFER, this.capBuf);
  for (i = 0; i < 4; i++) gl.vertexAttribPointer(3 + i, 4, gl.FLOAT, false, 64, first * 64 + i * 16);
  gl.drawElementsInstanced(gl.TRIANGLES, this.vaCap.n, this.vaCap.type, 0, n);
};
/* The rings to fly through, the ghost's paper plane and the comets of the game. */
Scene.prototype.singles = function (u) {
  var gl = this.kit.gl, S = this, d = this.oneData, L = this.look; u.f("uLoop", 0);
  function put(kind, va, rows) { if (!rows.length) return; rows.forEach(function (r, i) { d.set(r, i * 12); }); S.kit.refill(S.one, d, rows.length * 12); u.f("uKind", kind); gl.disable(gl.CULL_FACE); gl.bindVertexArray(va.va); gl.drawElementsInstanced(gl.TRIANGLES, va.n, va.type, 0, rows.length); gl.enable(gl.CULL_FACE); }
  if (this.gate) put(7, this.vaRing, this.gate.filter(function (g) { return g.z > -200 && g.z < 14; }).map(function (g) { var c = g.last ? [1, 0.66, 0.1] : S.skin.trim; return [0, 1.5, g.z, 1, 15.5, 15.5, 15.5, 0, c[0], c[1], c[2], 0]; }));
  if (this.ghostAt !== null) { var z = clamp(-this.ghostAt * 0.9, -60, 3.5); put(6, this.vaPlane, [[9.6 + Math.sin(this.t * 0.8) * 0.4, 2.6 + Math.sin(this.t * 1.7) * 0.25, z - 3, 0, 1.25, 1.25, 1.25, 0.1, 0.75, 0.95, 1, 0.12 + Math.sin(this.t * 1.7) * 0.05]]); }
  if (this.comets.length) put(8, this.vaComet, this.comets.slice(0, 16).map(function (c) { return [c.p[0], c.p[1], c.p[2], c.seed || 0, c.s, c.s * 0.8, c.s, c.turn || 0, c.c[0], c.c[1], c.c[2], c.g === undefined ? -1 : c.g]; }));
};
Scene.prototype.drawBeams = function () {
  var gl = this.kit.gl, d = this.beamData, n = 0, S = this, i, L = this.look;
  function put(a, w0, b, w1, c, al) { if (n < 160) { d.set([a[0], a[1], a[2], w0, b[0], b[1], b[2], w1, c[0], c[1], c[2], al], n * 12); n++; } }
  var sp = clamp((this.speed - 4) / 14, 0, 1);
  if (sp > 0.01 && !this.calm) this.streaks.forEach(function (s) { var z = 30 - ((30 - (s[2] + S.go * 1.6)) % 130 + 130) % 130, l = 3 + S.speed * 0.6 * s[3]; put([s[0], s[1], z - l], 0.02, [s[0], s[1], z], 0.09, mix3(L.hor, [1, 1, 1], 0.4), sp * 0.2 * s[3]); });
  if (this.arc) {
    // from the key that was pressed to the one that was wanted, as a small bright bridge
    var a = this.arc, q = ease(a.t / 0.4), prev = null, high = 0.7 + Math.hypot(a.a[0] - a.b[0], a.a[2] - a.b[2]) * 0.16, fade = 1 - ease((a.t - 1) / 0.5);
    for (i = 0; i <= 14; i++) { var k = i / 14 * q, pt = mulP(this.M, [lerp(a.a[0], a.b[0], k), lerp(a.a[1], a.b[1], k) + Math.sin(k * Math.PI) * high + 0.05, lerp(a.a[2], a.b[2], k)]); if (prev) put(prev, 0.12, pt, 0.12, a.c, 1.0001 + 0.95 * fade); prev = pt; }
  }
  this.beams.forEach(function (b) { var f = 1 - b.t; put(b.a, 0.05, b.b, 0.32 * f, b.c, 1.0001 + f * 0.9); put(b.a, 0.02, b.b, 0.1 * f, [1, 1, 1], 1.0001 + f * 0.9); });
  this.comets.forEach(function (c) { put(c.q, 0.02, c.p, c.s * 1.25, c.c, 0.8); put(mix3(c.p, c.q, 0.75), 0.02, c.p, c.s * 0.5, mix3(c.c, [1, 0.9, 0.7], 0.6), 0.9); });
  if (!n) return;
  var P = this.pr.beam; gl.useProgram(P.p); gl.uniformMatrix4fv(P.at.uVP, false, this.VP); gl.uniform2f(P.at.uPix, this.canvas.width / 2, this.canvas.height / 2);
  this.kit.refill(this.beamBuf, d, n * 12); gl.disable(gl.CULL_FACE); gl.bindVertexArray(this.vaBeam); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, n);
};
Scene.prototype.drawSprites = function (after) {
  var gl = this.kit.gl, d = this.sprData, n = 0, S = this;
  function put(p, s, c, a, kind, g, rot, flat) { if (n < 420) { d.set([p[0], p[1], p[2], s, c[0], c[1], c[2], a, kind, g || 0, rot || 0, flat ? 1 : 0], n * 12); n++; } }
  if (!after) {
    this.rings.forEach(function (r) { put(r.p, r.r * (0.55 + r.t * 1.25), r.c, (1 - r.t) * 0.9, 2, 0, 0, true); });
    if (this.next && this.soften) { var k = this.next.key, p = keyPlace(k), beat = this.calm ? 0.5 : (this.t * 0.9) % 1; put([p[0], p[1] + 0.02, p[2]], (k.code === "Space" ? 1.5 : 0.72) + beat * 0.55, FINGER_LIGHT[this.next.finger], (1 - beat) * 0.75, 2, 0, 0, true); }
    this.comets.forEach(function (c) { put(add3(c.p, [0, 0, -c.s]), c.s * 2.6, c.c, 0.75, 3); });
    [-9.55, 9.55].forEach(function (x) { var q = mulP(S.M, [x, -0.12, 2.7]); put(q, 0.8 + Math.min(0.5, S.speed * 0.02), S.skin.trim, 0.4 + clamp(S.speed / 40, 0, 0.3), 3); });
  } else {
    this.sparks.forEach(function (s) { put(s.p, s.s * (1 - s.t / s.l * 0.6), s.c, (1 - s.t / s.l), 0); });
    this.letters.forEach(function (l) { put(l.p, (l.big || 0.62) * (1 + l.t * 0.5), l.c, clamp(1.6 - l.t * 1.15, 0, 1), 1, l.g, l.a); });
  }
  if (!n) return;
  var P = this.pr.sprite; gl.useProgram(P.p); gl.uniformMatrix4fv(P.at.uVP, false, this.VP); gl.uniformMatrix4fv(P.at.uM, false, this.M); gl.uniform3fv(P.at.uR, this.now.r); gl.uniform3fv(P.at.uU, this.now.u); this.texAt(P, "uGlyph", 1, this.tex.glyph);
  this.kit.refill(this.sprBuf, d, n * 12); gl.disable(gl.CULL_FACE); gl.bindVertexArray(this.vaSpr); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, n);
};
Scene.prototype.destroy = function () { this.stop(); this.dead = true; var e = this.kit.gl.getExtension("WEBGL_lose_context"); if (e) e.loseContext(); };
