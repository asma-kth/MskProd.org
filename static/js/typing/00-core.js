/* Typing Expert: the part that knows about keyboards, lessons and numbers.

   Nothing here touches the page, so tools/check_typing.mjs runs it in Node:
   the three keyboards, which finger owns each key, how a rule becomes a line
   to type, how typing is marked, and what the results mean. */

/* ------------------------------------------------------------- chance */
function rngOf(seed) {
  var s = (seed >>> 0) || 1;
  return function () {
    s = (s + 0x6D2B79F5) >>> 0;
    var t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function shuffled(list, rnd) {
  var a = list.slice();
  for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
  return a;
}
function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }

/* ---------------------------------------------------------- keyboards */
/* Each key: its code, its width, what it types, what it types with Shift. */
var ROWS = {
  uk: [
    [["Backquote", 1, "`", "\u00ac"], "1!", "2\"", "3\u00a3", "4$", "5%", "6^", "7&", "8*", "9(", "0)", ["Minus", 1, "-", "_"], ["Equal", 1, "=", "+"], ["Backspace", 2]],
    [["Tab", 1.5], "qwertyuiop", ["BracketLeft", 1, "[", "{"], ["BracketRight", 1, "]", "}"], ["Enter", 1.5]],
    [["CapsLock", 1.75], "asdfghjkl", ["Semicolon", 1, ";", ":"], ["Quote", 1, "'", "@"], ["Backslash", 1, "#", "~"]],
    [["ShiftLeft", 1.25], ["IntlBackslash", 1, "\\", "|"], "zxcvbnm", ["Comma", 1, ",", "<"], ["Period", 1, ".", ">"], ["Slash", 1, "/", "?"], ["ShiftRight", 2.75]],
    [["ControlLeft", 1.25], ["MetaLeft", 1.25], ["AltLeft", 1.25], ["Space", 6.25, " ", " "], ["AltRight", 1.25], ["MetaRight", 1.25], ["ContextMenu", 1.25], ["ControlRight", 1.25]]
  ],
  mac: [
    [["IntlBackslash", 1, "\u00a7", "\u00b1"], "1!", "2@", "3\u00a3", "4$", "5%", "6^", "7&", "8*", "9(", "0)", ["Minus", 1, "-", "_"], ["Equal", 1, "=", "+"], ["Backspace", 2]],
    [["Tab", 1.5], "qwertyuiop", ["BracketLeft", 1, "[", "{"], ["BracketRight", 1, "]", "}"], ["Enter", 1.5]],
    [["CapsLock", 1.75], "asdfghjkl", ["Semicolon", 1, ";", ":"], ["Quote", 1, "'", "\""], ["Backslash", 1, "\\", "|"]],
    [["ShiftLeft", 1.25], ["Backquote", 1, "`", "~"], "zxcvbnm", ["Comma", 1, ",", "<"], ["Period", 1, ".", ">"], ["Slash", 1, "/", "?"], ["ShiftRight", 2.75]],
    [["ControlLeft", 1.25], ["AltLeft", 1.25], ["MetaLeft", 1.25], ["Space", 6.25, " ", " "], ["MetaRight", 1.25], ["AltRight", 1.25], ["ControlRight", 2.5]]
  ],
  us: [
    [["Backquote", 1, "`", "~"], "1!", "2@", "3#", "4$", "5%", "6^", "7&", "8*", "9(", "0)", ["Minus", 1, "-", "_"], ["Equal", 1, "=", "+"], ["Backspace", 2]],
    [["Tab", 1.5], "qwertyuiop", ["BracketLeft", 1, "[", "{"], ["BracketRight", 1, "]", "}"], ["Backslash", 1.5, "\\", "|"]],
    [["CapsLock", 1.75], "asdfghjkl", ["Semicolon", 1, ";", ":"], ["Quote", 1, "'", "\""], ["Enter", 2.25]],
    [["ShiftLeft", 2.25], "zxcvbnm", ["Comma", 1, ",", "<"], ["Period", 1, ".", ">"], ["Slash", 1, "/", "?"], ["ShiftRight", 2.75]],
    [["ControlLeft", 1.25], ["MetaLeft", 1.25], ["AltLeft", 1.25], ["Space", 6.25, " ", " "], ["AltRight", 1.25], ["MetaRight", 1.25], ["ContextMenu", 1.25], ["ControlRight", 1.25]]
  ]
};
var LAYOUT_NAMES = { uk: "UK", mac: "UK Mac", us: "US" };
var WIDE = 15, DEEP = 5;
var CAPS = {
  Backspace: "\u2190", Tab: "Tab", Enter: "Enter", CapsLock: "Caps", ShiftLeft: "Shift", ShiftRight: "Shift", ControlLeft: "Ctrl", ControlRight: "Ctrl",
  MetaLeft: "Win", MetaRight: "Win", AltLeft: "Alt", AltRight: "AltGr", ContextMenu: "Menu"
};
var MAC_CAPS = { ControlLeft: "control", ControlRight: "control", MetaLeft: "cmd", MetaRight: "cmd", AltLeft: "option", AltRight: "option" };

/* ------------------------------------------------------------ fingers */
/* 0 to 4 are the left hand from little finger to thumb, 5 to 9 the right hand
   from thumb to little finger. */
var FINGERS = ["left little finger", "left ring finger", "left middle finger", "left index finger", "left thumb",
  "right thumb", "right index finger", "right middle finger", "right ring finger", "right little finger"];
var OWN = [
  "Backquote Digit1 KeyQ KeyA KeyZ IntlBackslash Tab CapsLock ShiftLeft ControlLeft",
  "Digit2 KeyW KeyS KeyX MetaLeft",
  "Digit3 KeyE KeyD KeyC",
  "Digit4 Digit5 KeyR KeyT KeyF KeyG KeyV KeyB",
  "AltLeft",
  "Space AltRight",
  "Digit6 Digit7 KeyY KeyU KeyH KeyJ KeyN KeyM",
  "Digit8 KeyI KeyK Comma",
  "Digit9 KeyO KeyL Period MetaRight",
  "Digit0 Minus Equal Backspace KeyP BracketLeft BracketRight Backslash Semicolon Quote Enter Slash ShiftRight ContextMenu ControlRight"
];
var HOME = ["KeyA", "KeyS", "KeyD", "KeyF", "Space", "Space", "KeyJ", "KeyK", "KeyL", "Semicolon"];
/* Typing with one hand: the fingers rest on F, G, H and J instead. */
var ONE_HOME = { left: ["KeyF", "KeyG", "KeyH", "KeyJ", "Space"], right: ["Space", "KeyF", "KeyG", "KeyH", "KeyJ"] };

function fingerMap(layout, hands) {
  var map = {};
  if (hands !== "left" && hands !== "right") {
    OWN.forEach(function (codes, f) { codes.split(" ").forEach(function (c) { map[c] = f; }); });
    // on a Mac the key left of 1 has the code of the one beside Shift, and the other way round: both are the little finger's
    return map;
  }
  layout.keys.forEach(function (k) {
    if (k.code === "Space" || k.code === "AltLeft" || k.code === "AltRight") { map[k.code] = hands === "left" ? 4 : 5; return; }
    // four fingers over the middle of the board: each takes the columns nearest to it
    var col = k.cx - [5, 5, 5.25, 5.75, 5.25][k.row], n = clamp(Math.round(col), 0, 3);
    map[k.code] = hands === "left" ? n : 6 + n;
  });
  return map;
}
function homeOf(hands) {
  if (hands === "left") return ONE_HOME.left.concat([null, null, null, null, null]);
  if (hands === "right") return [null, null, null, null, null].concat(ONE_HOME.right);
  return HOME;
}

/* A keyboard ready to use: every key with its place, finger and characters. */
function layoutOf(id, hands) {
  var rows = ROWS[id] || ROWS.uk, keys = [], byCode = {}, byChar = {};
  rows.forEach(function (row, r) {
    var x = 0;
    row.forEach(function (item) {
      var list = [];
      if (typeof item === "string") {
        if (/^\d/.test(item)) list.push(["Digit" + item[0], 1, item[0], item[1]]);
        else item.split("").forEach(function (c) { list.push(["Key" + c.toUpperCase(), 1, c, c.toUpperCase()]); });
      } else list.push(item);
      list.forEach(function (k) {
        var key = { code: k[0], row: r, x: x, w: k[1], cx: x + k[1] / 2, base: k[2] || "", shift: k[3] || "" };
        key.cap = /^Key/.test(key.code) ? key.shift : key.code === "Space" ? "" : key.base || (id === "mac" && MAC_CAPS[key.code]) || CAPS[key.code] || "";
        key.sub = key.base && !/^(Key|Space)/.test(key.code) ? key.shift : "";
        key.tall = key.code === "Enter" && key.w === 1.5;
        if (key.tall) { key.w2 = 1.25; key.cx = 14.3; }
        keys.push(key); byCode[key.code] = key;
        x += k[1];
      });
    });
  });
  var out = { id: id, name: LAYOUT_NAMES[id], hands: hands || "both", keys: keys, byCode: byCode, byChar: byChar };
  var map = fingerMap(out, out.hands);
  out.home = homeOf(out.hands);
  keys.forEach(function (k) {
    k.finger = map[k.code] === undefined ? 9 : map[k.code];
    if (k.base && !byChar[k.base]) byChar[k.base] = { code: k.code };
    if (k.shift && k.shift !== k.base && !byChar[k.shift]) byChar[k.shift] = { code: k.code, shift: true };
  });
  if (id === "mac") byChar["#"] = { code: "Digit3", alt: true };
  byChar["\n"] = { code: "Enter" };
  // which Shift goes with each key: the one on the other side
  keys.forEach(function (k) { k.shiftWith = out.hands === "left" ? "ShiftLeft" : out.hands === "right" ? "ShiftRight" : k.finger < 5 ? "ShiftRight" : "ShiftLeft"; });
  return out;
}
/* How a character is made on this keyboard: the key, its finger, and Shift. */
function wayTo(layout, ch) {
  var w = layout.byChar[ch];
  if (!w) return null;
  var k = layout.byCode[w.code];
  return { ch: ch, code: w.code, key: k, finger: k.finger, shift: w.shift ? k.shiftWith : null, alt: !!w.alt };
}
function canType(layout, text) {
  for (var i = 0; i < text.length; i++) if (!layout.byChar[text[i]]) return false;
  return true;
}

/* ------------------------------------------------------ saying it aloud */
var NAMES = {
  " ": "Space", "\n": "Enter", ";": "semicolon", ":": "colon", ",": "comma", ".": "full stop", "/": "slash", "?": "question mark", "'": "apostrophe",
  "\"": "speech marks", "@": "at sign", "#": "hash", "~": "tilde", "[": "open square bracket", "]": "close square bracket", "{": "open curly bracket",
  "}": "close curly bracket", "(": "open bracket", ")": "close bracket", "<": "less than", ">": "greater than", "-": "minus", "_": "underscore", "=": "equals", "+": "plus",
  "!": "exclamation mark", "\u00a3": "pound sign", "$": "dollar sign", "%": "per cent", "^": "caret", "&": "and sign", "*": "star", "\\": "backslash", "|": "bar", "`": "backtick"
};
var CODE_NAMES = { Backspace: "Backspace", Tab: "Tab", CapsLock: "Caps Lock", ShiftLeft: "left Shift", ShiftRight: "right Shift", Enter: "Enter", Space: "Space" };
function charName(ch) { return NAMES[ch] || (/[a-z]/.test(ch) ? ch.toUpperCase() : /[A-Z]/.test(ch) ? "capital " + ch : ch); }
function keyName(layout, code) {
  if (CODE_NAMES[code]) return CODE_NAMES[code];
  var k = layout.byCode[code];
  return k && k.base ? charName(k.base) : "that key";
}
var COUNT = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"];
/* Where one key is from another: "one row up", "two keys left". */
function moveFrom(layout, from, to) {
  var a = layout.byCode[from], b = layout.byCode[to];
  if (!a || !b || a === b) return "";
  var dr = a.row - b.row, dx = b.cx - a.cx, out = [];
  if (dr) out.push(COUNT[Math.abs(dr)] + (Math.abs(dr) === 1 ? " row " : " rows ") + (dr > 0 ? "up" : "down"));
  // the rows are staggered, so a finger moving straight up or down drifts by up to three quarters of a key
  var keys = dr ? Math.round(dx + dr * 0.35) : Math.round(dx);
  if (keys) out.push(COUNT[Math.min(12, Math.abs(keys))] + (Math.abs(keys) === 1 ? " key " : " keys ") + (keys > 0 ? "right" : "left"));
  return out.join(" and ");
}
/* How to reach a key from the finger's own home key. */
function reachText(layout, way) {
  var home = layout.home[way.finger], k = way.key;
  if (!home || way.code === "Space") return "";
  if (home === way.code) return "its home key";
  var m = moveFrom(layout, home, way.code);
  return m ? m + " from " + keyName(layout, home) : "";
}
/* One line of help after a wrong key, worked out from the two keys. */
function helpFor(layout, want, got, o) {
  var w = wayTo(layout, want), k = layout.byCode[got];
  o = o || {};
  if (!w) return "";
  if (o.caps && /[a-z]/i.test(want) && got === w.code) return "Caps Lock is on. Tap it once.";
  if (got === w.code) {
    if (w.shift) return "Right key. Hold " + (w.shift === "ShiftLeft" ? "the left" : "the right") + " Shift as well.";
    if (w.alt) return "Right key. Hold option as well.";
    return "Right key. Let go of Shift.";
  }
  var name = charName(want), use = "Use your " + FINGERS[w.finger] + ".";
  if (!k) return name.charAt(0).toUpperCase() + name.slice(1) + ": " + use.charAt(0).toLowerCase() + use.slice(1);
  var m = moveFrom(layout, got, w.code), g = keyName(layout, got);
  if (w.code === "Space") return "You pressed " + g + ". Tap Space with a thumb.";
  return "You pressed " + g + ". " + name.charAt(0).toUpperCase() + name.slice(1) + " is " + m + (k.finger === w.finger ? ", same finger." : ". " + use);
}

/* -------------------------------------------------------- making lines */
function rot13(s) {
  return s.replace(/[a-z]/g, function (c) { return String.fromCharCode((c.charCodeAt(0) - 84) % 26 + 97); });
}
/* Everything the page sent, sorted into lists that the rules can use. */
function library(data) {
  var words = data.words.split(" "), p = data.sent.punct;
  var lib = {
    words: words, every: words.slice(0, data.every), lists: data.lists, para: data.para, code: data.code, pangrams: data.pangrams, tips: data.tips,
    sent: {
      simple: data.sent.simple, punct: p, numbers: data.sent.numbers, full: data.sent.full,
      asks: p.filter(function (s) { return !/[":;]/.test(s) && /[?!']/.test(s); }),
      says: p.filter(function (s) { return s.indexOf("\"") >= 0; }),
      mixed: data.sent.simple.concat(p, data.sent.numbers, data.sent.full)
    },
    block: rot13(data.block).split(" "), levels: data.levels
  };
  return lib;
}
/* Letters thrown together must not spell something unkind, alone or joined up. */
function rude(lib, s) {
  var t = s.toLowerCase().replace(/[^a-z]/g, "");
  return lib.block.some(function (b) { return t.indexOf(b) >= 0; });
}
function madeOf(known) {
  var has = {};
  known.split("").forEach(function (c) { has[c] = 1; });
  return function (w) { for (var i = 0; i < w.length; i++) if (!has[w[i]]) return false; return true; };
}
function hasAny(set) { return function (w) { for (var i = 0; i < w.length; i++) if (set.indexOf(w[i]) >= 0) return true; return false; }; }
/* Take n from a list in a random order, starting again when it runs out, never the same one twice running. */
function take(list, n, rnd) {
  var out = [], bag = [];
  if (!list.length) return out;
  while (out.length < n) {
    if (!bag.length) {
      bag = shuffled(list, rnd);
      if (out.length && bag.length > 1 && bag[bag.length - 1] === out[out.length - 1]) bag.unshift(bag.pop());
    }
    out.push(bag.pop());
  }
  return out;
}
/* Choose words with more of the wanted letters more often. */
function weighted(list, n, want, rnd) {
  var pool = list.map(function (w) {
    var hit = 0; for (var i = 0; i < w.length; i++) if (want.indexOf(w[i]) >= 0) hit++;
    return { w: w, k: Math.pow(rnd(), 1 / (0.35 + 2.2 * hit / Math.sqrt(w.length))) };
  });
  pool.sort(function (a, b) { return b.k - a.k; });
  var out = pool.slice(0, n).map(function (x) { return x.w; });
  while (out.length < n && pool.length) out.push(pool[Math.floor(rnd() * pool.length)].w);
  return shuffled(out, rnd);
}
/* Little groups of letters, leaning towards the new ones. */
function letterGroups(lib, known, fresh, n, rnd, len) {
  var out = [], tries = 0, all = known + fresh, last = "";
  while (out.length < n && tries++ < 4000) {
    var L = len || 2 + Math.floor(rnd() * 3), g = "";
    for (var i = 0; i < L; i++) {
      var from = rnd() < 0.55 || !known ? fresh : all, c = from[Math.floor(rnd() * from.length)];
      if (i > 1 && g[i - 1] === c && g[i - 2] === c) { i--; if (tries++ > 4000) break; continue; }
      g += c;
    }
    if (g === last || rude(lib, last + g) || !hasAny(fresh)(g)) continue;
    out.push(g); last = g;
  }
  return out;
}
function isLetter(c) { return c >= "a" && c <= "z"; }
var SLASHED = ["yes/no", "on/off", "and/or", "up/down", "in/out", "left/right", "he/she", "his/her"];

/* The letters a student has met by the time a lesson starts. */
function knownBefore(lib, id) {
  var known = "", done = false;
  lib.levels[0].parts.forEach(function (p) { p[1].forEach(function (l) { if (l.id === id) done = true; if (!done && l["new"]) known += l["new"]; }); });
  return known;
}
/* The steps of a lesson. A lesson on new keys always goes: meet each key,
   put them side by side, mix them with the old ones, real words, then a check. */
function stepsOf(lib, lesson, layout) {
  if (lesson.steps) return lesson.steps;
  var fresh = lesson["new"], known = knownBefore(lib, lesson.id), steps = [];
  fresh.split("").forEach(function (c) { steps.push({ k: "meet", t: "Meet " + (isLetter(c) ? c.toUpperCase() : charName(c)), key: c }); });
  if (!known) steps.push({ k: "meet", t: "Meet Space", key: " " });
  steps.push({ k: "type", t: "Side by side", make: { g: "pair", keys: fresh, known: known }, big: true });
  steps.push({ k: "type", t: known ? "Mix with the keys you know" : "Mix them up", make: { g: "mix", keys: fresh, known: known, n: 9 }, big: true, help: "late" });
  var letters = fresh.split("").filter(isLetter).join(""), plain = (known + fresh).split("").filter(isLetter).join("");
  var words = lib.words.filter(madeOf(plain)).filter(hasAny(letters));
  if (words.length >= 12) steps.push({ k: "type", t: "Real words", make: { g: "newwords", keys: fresh, known: known, n: 10 }, help: "late" });
  else if (known) steps.push({ k: "type", t: "A bit quicker", make: { g: "mix", keys: fresh, known: known, n: 11 }, big: true, help: "late" });
  steps.push({ k: "type", t: "Check", make: { g: words.length >= 12 ? "newwords" : "mix", keys: fresh, known: known, n: words.length >= 12 ? 14 : 12 }, help: "late", hide: known.length > 3 ? "letters" : undefined, acc: 88, last: true });
  return steps;
}
/* A rule becomes a line. Returns the text, and the paragraphs or program used. */
function makeText(lib, m, layout, rnd, o) {
  o = o || {};
  var out, i, list, typeable = function (s) { return canType(layout, s); };
  if (m.g === "pair") {
    var g = [], three = function (c) { return rude(lib, c + c + c) ? c + c : c + c + c; };
    m.keys.split("").forEach(function (c) {
      var w = wayTo(layout, c), h = w && layout.home[w.finger] && layout.byCode[layout.home[w.finger]].base;
      g.push(h && h !== c && h !== " " ? [h + c + h, c + h + c, h + c + h] : [three(c), c + c, three(c)]);
    });
    out = [];
    if (g.length === 1) out = g[0].concat(g[0]);
    else {
      var turns = function (x, y) { return [g[x][0], g[y][0], g[x][1], g[y][1], g[x][2], g[y][2]]; };
      out = turns(0, 1);
      if (out.some(function (s, k) { return k && rude(lib, out[k - 1] + s); })) out = turns(1, 0);
      var a = m.keys[0], b = m.keys[1];
      [a + b, b + a, b + b + a, a + a + b].forEach(function (s) { if (!rude(lib, out[out.length - 1] + s)) out.push(s); });
    }
    return { text: out.join(" ") };
  }
  if (m.g === "mix") return { text: letterGroups(lib, m.known, m.keys, m.n, rnd).join(" ") };
  if (m.g === "newwords") {
    var fresh = m.keys.split("").filter(isLetter).join(""), marks = m.keys.split("").filter(function (c) { return !isLetter(c); });
    list = lib.words.filter(madeOf((m.known + m.keys).split("").filter(isLetter).join(""))).filter(hasAny(fresh)).filter(function (w) { return w.length > 1 && w.length < 9; });
    out = weighted(list, m.n, fresh, rnd);
    if (marks[0] === "," || marks[0] === ".") out = out.map(function (w, k) { return k % 2 || k === out.length - 1 ? w + marks[0] : w; });
    if (marks[0] === ";") out = out.map(function (w, k) { return k % 3 === 1 ? w + ";" : w; });
    if (marks[0] === "/") take(SLASHED, 3, rnd).forEach(function (s, k) { out.splice(2 + k * 4, 0, s); });
    return { text: out.join(" ") };
  }
  if (m.g === "words") {
    list = lib.words.filter(madeOf(m.known));
    if (m["with"]) list = list.filter(hasAny(m["with"]));
    list = list.filter(function (w) { return w.length > 1 && w.length < 10; });
    return { text: (o.weak ? weighted(list, m.n, o.weak, rnd) : take(list, m.n, rnd)).join(" ") };
  }
  if (m.g === "common") {
    list = lib.every.filter(function (w) { return w.length >= (m.min || 1) && w.length <= (m.max || 20); });
    return { text: take(list, m.n, rnd).join(" ") };
  }
  if (m.g === "long") return { text: take(lib.words.filter(function (w) { return w.length >= 8 && w.length < 13; }), m.n, rnd).join(" ") };
  if (m.g === "chunks") {
    out = [];
    var each = Math.ceil(m.n / m.of.length);
    m.of.forEach(function (c) {
      var ws = take(lib.words.filter(function (w) { return w.indexOf(c) >= 0 && w.length > c.length && w.length < 10; }), each, rnd);
      if (m.of.length < 3) ws = [c, c, c].concat(ws);
      out.push(ws);
    });
    if (m.of.length < 3) out = [].concat.apply([], out); else out = shuffled([].concat.apply([], out), rnd);
    return { text: out.join(" ") };
  }
  if (m.g === "caps") {
    var side = m.side === "left";
    list = lib.every.filter(function (w) { return w.length > 1 && w.length < 7; }).map(function (w) { return w[0].toUpperCase() + w.slice(1); })
      .filter(function (w) { var k = wayTo(layout, w[0]); return layout.hands !== "both" || (k.finger < 5) === side; });
    return { text: take(list, m.n, rnd).join(" ") };
  }
  if (m.g === "list") return { text: take(lib.lists[m.of].filter(typeable), m.n, rnd).join(" ") };
  if (m.g === "sentences") return { text: take(lib.sent[m.of].filter(typeable), m.n, rnd).join(" ") };
  if (m.g === "pangram") return { text: take(lib.pangrams, m.n, rnd).join(" ") };
  if (m.g === "text") return { text: m.s };
  if (m.g === "reach") {
    out = [];
    m.keys.split("").forEach(function (c) {
      var w = wayTo(layout, c), h = layout.byCode[layout.home[w.finger]].base;
      out.push(h + c + h, c + h + c, c + c);
    });
    return { text: out.concat(shuffled(out, rnd).slice(0, Math.max(3, 9 - out.length))).join(" ") };
  }
  if (m.g === "digits") {
    out = [];
    for (i = 0; i < m.n; i++) { var L = 1 + Math.floor(rnd() * 4), d = ""; while (d.length < L) d += m.of[Math.floor(rnd() * m.of.length)]; out.push(d === out[i - 1] ? d + m.of[0] : d); }
    // every digit turns up at least once
    m.of.split("").forEach(function (c, k) { if (out.join("").indexOf(c) < 0) out[k % out.length] += c; });
    return { text: out.join(" ") };
  }
  if (m.g === "para") {
    list = lib.para.filter(function (p) { return (m.stage === "any" || p[1] === m.stage) && typeable(p[4]); });
    var old = o.seen || [], fresher = list.filter(function (p) { return old.indexOf(p[0]) < 0; });
    var pick = take(fresher, Math.min(m.n, fresher.length), rnd);
    if (pick.length < m.n) pick = pick.concat(take(list.filter(function (p) { return pick.indexOf(p) < 0; }), Math.min(m.n, list.length) - pick.length, rnd));
    return { text: pick.map(function (p) { return p[4]; }).join(" "), para: pick };
  }
  if (m.g === "code") {
    if (m.of === "lines") return { text: take(lib.code.lines.filter(typeable), m.n, rnd).join("\n"), code: true };
    list = lib.code.programs.filter(function (p) { return typeable(p[2]) && (p[2].split("\n").length <= 9) === (m.of === "short"); });
    var one = take(list, 1, rnd)[0];
    return { text: one[2], code: true, title: one[1] };
  }
  return { text: "" };
}
/* Practice built from what this student finds hard. */
function coachText(lib, weak, n, rnd, known) {
  var letters = weak.filter(isLetter).join(""), list = lib.words.filter(function (w) { return w.length > 2 && w.length < 9; });
  if (known) list = list.filter(madeOf(known));
  if (letters) {
    var hit = list.filter(hasAny(letters));
    if (hit.length >= 8) list = hit;
  }
  return weighted(list, n, letters || "etaoin", rnd).join(" ");
}

/* ------------------------------------------------------------- marking */
/* One go at one line. With fix, mistakes stay and are put right with
   Backspace; without it the line waits for the right key. */
function Run(text, o) {
  o = o || {};
  this.fix = !!o.fix; this.time = o.time || 0; this.layout = o.layout; this.code = !!o.code; this.beat = o.beat || 0;
  this.cells = []; this.i = 0; this.t0 = null; this.last = null; this.end = null; this.log = []; this.streak = 0; this.best = 0;
  this.right = 0; this.wrong = 0; this.backs = 0; this.miss = {}; this.shiftOk = 0; this.shiftAll = 0;
  var start = true;
  for (var i = 0; i < text.length; i++) {
    var c = text[i], auto = this.code && start && c === " ";
    this.cells.push({ ch: c, st: 0, auto: auto, miss: false, extra: "" });
    if (c === "\n") start = true; else if (c !== " ") start = false;
  }
  this.skipAuto();
}
Run.prototype.skipAuto = function () { while (this.i < this.cells.length && this.cells[this.i].auto) { this.cells[this.i].st = 1; this.i++; } };
Run.prototype.want = function (k) { var c = this.cells[this.i + (k || 0)]; return c ? c.ch : null; };
Run.prototype.done = function () { return this.i >= this.cells.length; };
Run.prototype.wordStart = function () { var i = this.i; while (i > 0 && !this.cells[i - 1].auto && this.cells[i - 1].ch !== " " && this.cells[i - 1].ch !== "\n") i--; return i; };
/* Is time up? A key that lands after it does not count, however late the page is to notice. */
Run.prototype.late = function (t) { return !!this.time && this.t0 !== null && t - this.t0 >= this.time * 1000; };
/* One character. t is in milliseconds. Says what happened, for the page to show. */
Run.prototype.press = function (ch, t, how) {
  if (this.done() || this.end !== null || this.late(t)) return { over: true };
  if (ch === "\u2019" || ch === "\u2018") ch = "'";
  if (ch === "\u201c" || ch === "\u201d") ch = "\"";
  var cell = this.cells[this.i], at = this.i, want = cell.ch, first = this.t0 === null, ok = ch === want;
  how = how || {};
  if (first) { this.t0 = t; this.last = t; }
  var gap = first ? 0 : t - this.last, space = ch === " " || ch === "\n", wantSpace = want === " " || want === "\n";
  // a second space, or a space before a word has been started, is let go
  if (this.fix && space && !wantSpace && this.wordStart() === this.i) return { ignored: true, at: at };
  this.last = t;
  this.log.push({ t: t - this.t0, gap: gap, want: want, got: ch, ok: ok, code: how.code || "", at: at, again: cell.miss });
  if (ok) {
    var w = this.layout && wayTo(this.layout, want);
    if (w && w.shift && how.shift) { this.shiftAll++; if (how.shift === w.shift) this.shiftOk++; }
    this.right++;
    cell.st = cell.miss ? 3 : 1;
    if (cell.extra) cell.st = 3;
    if (!cell.miss) { this.streak++; if (this.streak > this.best) this.best = this.streak; }
    this.i++; this.skipAuto();
    if (this.done()) this.end = t;
    return { ok: true, at: at, done: this.done(), clean: !cell.miss };
  }
  this.streak = 0;
  var before = cell.miss;
  this.miss[want + ch] = (this.miss[want + ch] || 0) + 1;
  if (!this.fix) {
    // the line waits: only the first wrong key on each character counts against accuracy
    if (!before) this.wrong++;
    cell.miss = true;
    return { ok: false, at: at, again: before };
  }
  this.wrong++;
  if (wantSpace && !space) {
    // letters past the end of a word pile up there until they are taken away
    if (cell.extra.length < 8) cell.extra += ch;
    cell.miss = true;
    return { ok: false, at: at, extra: true };
  }
  if (space && !wantSpace) {
    // on to the next word: what was left out counts as missed
    var j = this.i;
    while (j < this.cells.length && this.cells[j].ch !== " " && this.cells[j].ch !== "\n") { this.cells[j].st = 4; this.cells[j].miss = true; j++; }
    if (j < this.cells.length) { this.cells[j].from = this.i; this.cells[j].st = 1; j++; }
    this.i = j; this.skipAuto();
    if (this.done()) this.end = t;
    return { ok: false, at: at, skipped: true, done: this.done() };
  }
  cell.st = 2; cell.miss = true; cell.typed = ch;
  this.i++; this.skipAuto();
  if (this.done()) this.end = t;
  return { ok: false, at: at, done: this.done() };
};
Run.prototype.back = function (word) {
  if (!this.fix || this.end !== null) return false;
  var moved = false, stop = 0;
  do {
    var here = this.cells[this.i];
    if (here && here.extra) { here.extra = word ? "" : here.extra.slice(0, -1); this.backs++; moved = true; if (!word) break; continue; }
    var j = this.i - 1;
    while (j >= 0 && this.cells[j].auto) j--;
    if (j < 0) break;
    var c = this.cells[j];
    if (word && moved && (c.ch === " " || c.ch === "\n")) break;
    if (c.from !== undefined && c.from !== null) {
      var from = c.from; c.from = null; c.st = 0;
      for (var k = from; k < j; k++) this.cells[k].st = 0;
      this.i = from; this.backs++; moved = true; if (!word) break; continue;
    }
    c.st = 0; c.typed = null; this.i = j; this.backs++; moved = true;
  } while (word && ++stop < 60);
  return moved;
};
/* Take a break out of the clock: a pause, or a long stop to think in a line with no timer. */
Run.prototype.rest = function (ms) { if (this.t0 !== null && ms > 0) { this.t0 += ms; this.last += ms; } };
/* How many right keys had been pressed by each fortieth of the time: the ghost to race next time. */
Run.prototype.trail = function (secs) {
  var out = [], n = 0, k = 0, i, list = this.log.filter(function (e) { return e.ok; });
  for (i = 1; i <= 40; i++) { while (k < list.length && list[k].t <= i / 40 * secs * 1000) { k++; n++; } out.push(n); }
  return out;
};
function trailAt(trail, share) { var x = clamp(share, 0, 1) * 40, i = Math.floor(x), a = i ? trail[i - 1] : 0, b = trail[Math.min(39, i)]; return a + (b - a) * (x - i); }
Run.prototype.stop = function (t) { if (this.end === null) this.end = t; };
Run.prototype.seconds = function (now) {
  if (this.t0 === null) return 0;
  return Math.max(0, ((this.end !== null ? this.end : now) - this.t0) / 1000);
};
function wpmOf(chars, secs) { return secs > 0 ? chars / 5 / (secs / 60) : 0; }
/* Speed over the last few seconds: what the needle shows, and how fast the world goes by. */
Run.prototype.live = function (now) {
  if (this.t0 === null) return 0;
  var span = 4000, from = now - span, n = 0;
  for (var i = this.log.length - 1; i >= 0 && this.log[i].t + this.t0 >= from; i--) if (this.log[i].ok) n++;
  var have = Math.min(span, Math.max(1200, now - this.t0));
  return wpmOf(n, have / 1000);
};
function mean(a) { return a.length ? a.reduce(function (s, x) { return s + x; }, 0) / a.length : 0; }
function median(a) { if (!a.length) return 0; var b = a.slice().sort(function (x, y) { return x - y; }), m = b.length >> 1; return b.length % 2 ? b[m] : (b[m - 1] + b[m]) / 2; }
/* How even the typing was: 100 is a perfect beat. Taken over groups of five
   keys, so that a quick pair and a slow reach even out inside a group. */
function evenness(log) {
  var gaps = log.slice(1).map(function (e) { return Math.min(e.gap, 4000); }), g = [];
  for (var i = 0; i + 5 <= gaps.length; i += 5) g.push(gaps.slice(i, i + 5).reduce(function (s, x) { return s + x; }, 0));
  if (g.length < 4) return null;
  var m = mean(g), v = mean(g.map(function (x) { return (x - m) * (x - m); }));
  return m ? Math.round(clamp(100 * (1 - Math.sqrt(v) / m), 0, 100)) : null;
}
/* What a list of presses says about each key and each pair of letters. */
function tally(log) {
  var keys = {}, pairs = {}, prev = null;
  log.forEach(function (e) {
    var k = e.want.toLowerCase();
    if (e.want === "\n") return;
    if (!keys[k]) keys[k] = { n: 0, miss: 0, ms: 0, t: 0 };
    if (!e.again) { keys[k].n++; if (!e.ok) keys[k].miss++; }
    if (e.ok && !e.again && e.gap > 0 && e.gap < 2500) { keys[k].ms += e.gap; keys[k].t++; }
    if (prev && prev.ok && e.ok && !e.again && isLetter(e.want) && isLetter(prev.want) && e.at === prev.at + 1 && e.gap < 2500) {
      var p = prev.want + e.want; if (!pairs[p]) pairs[p] = { t: 0, ms: 0 };
      pairs[p].t++; pairs[p].ms += e.gap;
    }
    prev = e;
  });
  return { keys: keys, pairs: pairs };
}
Run.prototype.result = function (now) {
  var secs = this.time ? Math.min(this.time, Math.max(this.seconds(now), this.done() ? 0.5 : this.time)) : this.seconds(now), good = 0, left = 0, fixed = 0, i;
  for (i = 0; i < this.i; i++) {
    var c = this.cells[i];
    if (c.auto) continue;
    if (c.st === 1 || c.st === 3) good++;
    if (c.st === 3) fixed++;
    if (c.st === 2 || c.st === 4 || c.extra) left++;
  }
  // without a clock the time runs from the first key to the last, so the first key is not counted
  var timed = this.time && !this.done(), chars = timed ? good : Math.max(0, good - 1), all = this.right + this.wrong;
  var sums = tally(this.log);
  var out = {
    wpm: Math.round(wpmOf(chars, secs)), raw: Math.round(wpmOf(Math.max(0, timed ? all : all - 1), secs)), acc: all ? Math.floor(100 * this.right / all) : 0,
    even: evenness(this.log), streak: this.best, right: this.right, wrong: this.wrong, fixed: fixed, left: left, secs: Math.round(secs * 10) / 10, chars: good,
    keys: sums.keys, pairs: sums.pairs, miss: this.miss, shiftOk: this.shiftOk, shiftAll: this.shiftAll, series: this.series(secs), timed: !!this.time, fix: this.fix
  };
  if (this.wrong && out.acc === 100) out.acc = 99;
  if (this.beat) out.beat = onBeat(this.log, this.beat);
  return out;
};
/* Speed through the run, in up to twenty slices, for the graph and the ghost. */
Run.prototype.series = function (secs) {
  if (secs < 4) return [];
  var n = clamp(Math.round(secs / 3), 4, 20), w = secs * 1000 / n, out = [], i;
  for (i = 0; i < n; i++) out.push({ t: Math.round((i + 1) * w / 100) / 10, ok: 0, bad: 0 });
  this.log.forEach(function (e) { var k = Math.min(n - 1, Math.floor(e.t / w)); if (e.ok) out[k].ok++; else out[k].bad++; });
  // smoothed over three slices, so that one long word does not make a spike
  return out.map(function (s, k) {
    var a = Math.max(0, k - 1), b = Math.min(n - 1, k + 1), sum = 0;
    for (var j = a; j <= b; j++) sum += out[j].ok;
    return { t: s.t, wpm: Math.round(wpmOf(sum, (b - a + 1) * w / 1000)), bad: s.bad };
  });
};
/* How many keys landed on the beat, to within a fifth of it. */
function onBeat(log, bpm) {
  var step = 60000 / bpm, on = 0, all = 0;
  // the beat starts with the first key; find the offset that suits the student best, so a steady lag is not a fault
  var hits = log.filter(function (e) { return e.ok; }), best = 0;
  for (var o = 0; o < 10; o++) {
    on = 0; all = 0;
    hits.forEach(function (e) { var d = ((e.t - o * step / 10) % step + step) % step; d = Math.min(d, step - d); all++; if (d <= step * 0.2) on++; });
    if (all && on / all > best) best = on / all;
  }
  return Math.round(best * 100);
}

/* ------------------------------------------------- stars and what is next */
var PACE = { gentle: 0.6, standard: 1, fast: 1.3 };
function paceOf(id) { return PACE[id] || 1; }
/* What a step asks for, with the student's own choice of pace. */
function needOf(step, pace) { return { acc: step.acc || 85, wpm: step.wpm ? Math.max(5, Math.round(step.wpm * paceOf(pace))) : 0 }; }
function starsFor(r, need) {
  if (r.acc < need.acc || (need.wpm && r.wpm < need.wpm)) return 0;
  var three = Math.max(97, need.acc + 2), two = Math.max(93, need.acc + 1);
  if (r.acc >= three && (!need.wpm || r.wpm >= need.wpm * 1.35)) return 3;
  if (r.acc >= two && (!need.wpm || r.wpm >= need.wpm * 1.15)) return 2;
  return 1;
}
var RANKS = [[0, "Cadet"], [15, "Pilot"], [25, "Navigator"], [40, "Expert"], [55, "Master"], [70, "Grand Master"], [90, "Legend"]];
function rankOf(wpm) { var r = RANKS[0]; RANKS.forEach(function (x) { if (wpm >= x[0]) r = x; }); return r[1]; }
function nextRank(wpm) { for (var i = 0; i < RANKS.length; i++) if (wpm < RANKS[i][0]) return RANKS[i]; return null; }
/* The one minute check: which level suits this student? Someone who still looks
   down starts at the beginning, however fast they are. */
function placeFor(r, looks) {
  if (looks || r.wpm < 14 || r.acc < 85) return "beginner";
  return r.wpm < 32 || r.acc < 92 ? "intermediate" : "advanced";
}

/* ---------------------------------------------------- what is remembered */
/* Fold one run into the student's record of every key. Old goes fade slowly,
   so the record follows the student as they get better. */
function learn(mem, r) {
  mem.k = mem.k || {}; mem.p = mem.p || {}; mem.m = mem.m || {};
  Object.keys(r.keys).forEach(function (c) {
    var a = r.keys[c], b = mem.k[c] || [0, 0, 0];     // times met, share missed, milliseconds
    var w = Math.min(0.6, a.n / 12), n = b[0] + a.n;
    b[1] = b[0] ? b[1] + (a.miss / Math.max(1, a.n) - b[1]) * w : a.miss / Math.max(1, a.n);
    if (a.t) { var ms = a.ms / a.t; b[2] = b[2] ? b[2] + (ms - b[2]) * w : ms; }
    mem.k[c] = [n, Math.round(b[1] * 1000) / 1000, Math.round(b[2])];
  });
  Object.keys(r.pairs).forEach(function (p) {
    var a = r.pairs[p], b = mem.p[p] || [0, 0], ms = a.ms / a.t, w = Math.min(0.6, a.t / 5);
    mem.p[p] = [b[0] + a.t, Math.round(b[1] ? b[1] + (ms - b[1]) * w : ms)];
  });
  Object.keys(r.miss).forEach(function (p) { if (p.length === 2) mem.m[p] = Math.min(999, (mem.m[p] || 0) + r.miss[p]); });
  // keep the record small: the pairs met most, and the mix ups made most
  trim(mem.p, 260, function (v) { return v[0]; }); trim(mem.m, 80, function (v) { return v; });
  return mem;
}
function trim(o, n, by) {
  var k = Object.keys(o);
  if (k.length <= n) return;
  k.sort(function (a, b) { return by(o[b]) - by(o[a]); }).slice(n).forEach(function (x) { delete o[x]; });
}
/* The keys this student finds hardest: missed most, then slowest beside their own usual speed. */
function tricky(mem, n, least) {
  var k = mem.k || {}, all = Object.keys(k).filter(function (c) { return c !== " " && k[c][0] >= (least || 6); });
  var usual = median(all.map(function (c) { return k[c][2]; }).filter(Boolean)) || 1;
  return all.map(function (c) { return { ch: c, n: k[c][0], miss: k[c][1], ms: k[c][2], score: k[c][1] * 5 + Math.max(0, k[c][2] / usual - 1) }; })
    .filter(function (x) { return x.score > 0.12; }).sort(function (a, b) { return b.score - a.score; }).slice(0, n || 5);
}
function slowPairs(mem, n) {
  var p = mem.p || {}, all = Object.keys(p).filter(function (x) { return p[x][0] >= 4; });
  return all.map(function (x) { return { pair: x, ms: p[x][1], n: p[x][0] }; }).sort(function (a, b) { return b.ms - a.ms; }).slice(0, n || 5);
}
/* Average for each finger, from the keys it owns. */
function byFinger(mem, layout) {
  var out = FINGERS.map(function (name, i) { return { finger: i, name: name, n: 0, miss: 0, ms: 0, t: 0 }; });
  Object.keys(mem.k || {}).forEach(function (c) {
    var w = wayTo(layout, c), v = mem.k[c];
    if (!w) return;
    var f = out[w.finger]; f.n += v[0]; f.miss += v[0] * v[1]; if (v[2]) { f.ms += v[0] * v[2]; f.t += v[0]; }
  });
  out.forEach(function (f) { f.acc = f.n ? Math.round(100 * (1 - f.miss / f.n)) : null; f.speed = f.t ? Math.round(f.ms / f.t) : null; });
  return out;
}
/* Days in a row, counting back from today or yesterday. Days are "2026-09-01". */
function dayOf(d) { d = d || new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
function dayStreak(days, today) {
  var have = {}, n = 0, d = new Date((today || dayOf()) + "T12:00:00");
  days.forEach(function (x) { have[x] = 1; });
  if (!have[dayOf(d)]) d.setDate(d.getDate() - 1);
  while (have[dayOf(d)]) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
