/* Typing Expert: what is remembered.

   Everything a student does here stays in this browser, under one key. Only
   scores and settings are kept: never a word of what was typed. */
var STORE = window.MskStore || { get: function (k, d) { return d; }, set: function () { return false; }, del: function () { return false; } };
var SETTINGS = { layout: "auto", found: "uk", hands: "both", pace: "standard", view: "3d", glass: "glass", sound: "off", voice: false, size: 1, calm: null, help: "auto", skin: "cloud", world: "auto" };
var OPTIONS = { layout: ["auto", "uk", "mac", "us"], hands: ["both", "left", "right"], pace: ["gentle", "standard", "fast"], view: ["3d", "flat"], glass: ["glass", "solid", "off"], sound: ["off", "keys", "tune"], size: [0, 1, 2], help: ["auto", "always", "never"], world: ["auto", "isles", "city", "space"] };

function tidyMe(d) {
  function obj(x) { return x && typeof x === "object" && !Array.isArray(x) ? x : {}; }
  function num(x) { return typeof x === "number" && isFinite(x) && x > 0 ? x : 0; }
  d = obj(d);
  var set = {}, given = obj(d.set);
  Object.keys(SETTINGS).forEach(function (k) {
    var v = given[k], ok = v !== undefined && (OPTIONS[k] ? OPTIONS[k].indexOf(v) >= 0 : k === "calm" ? v === true || v === false || v === null : typeof v === typeof SETTINGS[k]);
    set[k] = ok ? v : SETTINGS[k];
  });
  return {
    set: set, done: obj(d.done), best: obj(d.best), mem: obj(d.mem), days: obj(d.days), certs: obj(d.certs), game: obj(d.game),
    seen: Array.isArray(d.seen) ? d.seen.slice(-24) : [], warm: Array.isArray(d.warm) ? d.warm.slice(-60) : [], name: typeof d.name === "string" ? d.name.slice(0, 60) : "",
    secs: num(d.secs), keys: num(d.keys), last: typeof d.last === "string" ? d.last : "", met: num(d.met)
  };
}
var ME = tidyMe(STORE.get("typing", null));
function saveMe() {
  var days = Object.keys(ME.days).sort();
  while (days.length > 180) delete ME.days[days.shift()];
  STORE.set("typing", ME);
}
function forgetMe() { var keep = ME.set; ME = tidyMe({ set: keep }); STORE.set("typing", ME); }

function starsOf(id) { return (ME.done[id] && ME.done[id].s) || 0; }
function allStars() { return Object.keys(ME.done).reduce(function (n, k) { return n + (ME.done[k].s || 0); }, 0); }
/* A finished lesson. Returns what was better than before. */
function keepLesson(id, r, stars) {
  var was = ME.done[id] || { s: 0, w: 0, a: 0, n: 0 }, out = { stars: stars > was.s, wpm: r.wpm > was.w && was.n > 0, before: was.w };
  ME.done[id] = { s: Math.max(was.s, stars), w: stars ? Math.max(was.w, r.wpm) : was.w, a: stars ? Math.max(was.a, r.acc) : was.a, n: was.n + 1 };
  ME.last = id;
  return out;
}
/* Every line typed adds to the day's record and to what is known about each key. */
function keepRun(r) {
  if (!r.right) return;
  learn(ME.mem, r);
  var d = dayOf(), t = ME.days[d] || [0, 0, 0, 0, 0], real = r.right >= 25 && r.acc >= 60;
  ME.days[d] = [real ? Math.max(t[0], r.wpm) : t[0], t[1] + r.acc * r.right, t[2] + r.right, Math.round(t[3] + r.secs), t[4] + 1];
  ME.secs = Math.round(ME.secs + r.secs); ME.keys += r.right;
}
function bestWpm() { return Object.keys(ME.days).reduce(function (n, d) { return Math.max(n, ME.days[d][0] || 0); }, 0); }
function nowStreak() { return dayStreak(Object.keys(ME.days)); }
function skinReady(s) { return allStars() >= s.need; }
