/* Typing Expert: the rules of the comet game.

   Words fall towards the keyboard and typing one breaks it. The speed asked for
   starts below the student's own best and climbs a little with every wave, so
   everybody meets their limit, whether that is 10 words a minute or 80.
   Nothing here touches the page, so tools/check_typing.mjs can play it. */
function Storm(o) {
  this.o = o; this.rnd = o.rnd; this.base = clamp(o.wpm, 5, 80); this.wave = 0; this.kind = "words"; this.score = 0; this.shields = 3; this.combo = 0; this.top = 0;
  this.list = []; this.target = null; this.over = false; this.rest = 1.1; this.left = 0; this.next = 0; this.ids = 0; this.lane = 3; this.out = [];
  this.right = 0; this.wrong = 0; this.broke = 0; this.busy = 0; this.quick = 0; this.last = null; this.t0 = null; this.log = []; this.miss = {}; this.recent = [];
}
Storm.prototype.times = function () { return 1 + Math.min(4, Math.floor(this.combo / 12)); };
Storm.prototype.speed = function () { return this.base * (1 + 0.13 * (this.wave - 1)); };
/* Every third wave of five is single letters, and every fifth is one long comet. */
Storm.prototype.begin = function () {
  var w = ++this.wave;
  this.kind = w % 5 === 0 ? "big" : w % 5 === 3 ? "letters" : "words";
  this.left = this.kind === "big" ? 1 + Math.floor(w / 15) : this.kind === "letters" ? 8 + Math.min(w, 8) : 4 + Math.min(w, 8);
  this.next = 0; this.out.push({ k: "wave", n: w, kind: this.kind });
};
/* A word whose first letter no other comet has, so there is never a doubt which one is meant. */
Storm.prototype.word = function () {
  var self = this, w = this.wave, used = {}, gold = false, pool, i, s, lo = Math.min(5, 2 + Math.floor(w / 3)), hi = Math.min(12, 4 + Math.floor(w / 1.6));
  this.list.forEach(function (c) { used[c.text[0]] = 1; if (c.i < c.text.length) used[c.text[c.i]] = 1; });
  if (this.kind === "letters") pool = this.o.letters;
  else if (this.kind === "big") pool = this.o.big;
  else if (this.o.gold.length && this.rnd() < 0.16) { pool = this.o.gold; gold = true; }
  else pool = this.o.words.filter(function (x) { return x.length >= lo && x.length <= hi; });
  if (pool.length < 6 && this.kind === "words") pool = this.o.words;
  for (i = 0; i < 60; i++) {
    s = pool[Math.floor(self.rnd() * pool.length)];
    if (s && !used[s[0]] && (i > 40 || this.recent.indexOf(s) < 0)) { this.recent.push(s); if (this.recent.length > 14) this.recent.shift(); return { text: s, gold: gold }; }
  }
  return null;
};
Storm.prototype.spawn = function () {
  var x = this.word(), beat = 60 / (this.speed() * 5), n, gap, busy = {}, free = [], i;
  if (!x) { this.next = 0.4; return; }
  n = x.text.length; gap = (n + 2) * beat;      // two letters' worth of time to find the word
  this.list.forEach(function (c) { busy[c.lane] = 1; });
  for (i = 0; i < 7; i++) if (!busy[i] && Math.abs(i - this.lane) > 1) free.push(i);
  if (!free.length) for (i = 0; i < 7; i++) if (!busy[i]) free.push(i);
  this.lane = free.length ? free[Math.floor(this.rnd() * free.length)] : (this.lane + 3) % 7;
  if (this.kind === "big") this.lane = 3;
  var c = { id: ++this.ids, text: x.text, i: 0, at: 0, lane: this.lane, gold: x.gold, big: this.kind === "big", slip: false, secs: this.kind === "big" ? (n + 4) * beat * 1.6 + 2 : Math.max(this.kind === "letters" ? 3.4 : 5, gap * 3 + 1.4) };
  this.list.push(c); this.left--; this.next = gap * 0.94; this.out.push({ k: "new", c: c });
};
/* Move everything on by dt seconds. Returns what happened, for the page to show. */
Storm.prototype.step = function (dt) {
  var self = this, out;
  if (!this.over) {
    if (this.rest > 0) { this.rest -= dt; if (this.rest <= 0) this.begin(); }
    else {
      this.next -= dt;
      if (this.left > 0 && this.list.length < 7 && (this.next <= 0 || this.list.length < (this.wave > 1 ? 2 : 1))) this.spawn();
      this.list.slice().forEach(function (c) { c.at += dt / c.secs; if (c.at >= 1 && !self.over) self.land(c); });
      if (!this.over && !this.left && !this.list.length) { this.rest = 2.2; this.out.push({ k: "clear", n: this.wave }); }
    }
  }
  out = this.out; this.out = []; return out;
};
Storm.prototype.land = function (c) {
  this.list.splice(this.list.indexOf(c), 1); if (this.target === c) this.target = null;
  this.shields--; this.combo = 0; this.out.push({ k: "hit", c: c });
  // a moment to recover: the others fall back a little
  this.list.forEach(function (x) { x.at = Math.max(0, x.at - 0.14); });
  if (this.shields <= 0) { this.over = true; this.out.push({ k: "over" }); }
};
/* One key. t is in milliseconds. */
Storm.prototype.press = function (ch, t) {
  var c = this.target, want, gap = this.last === null ? 0 : t - this.last, first = !c, m;
  if (this.over || !this.list.length) return { idle: true };
  if (this.t0 === null) this.t0 = t;
  if (!c) {
    if (ch === " ") return { idle: true };      // the habit of a space after a word does no harm
    this.list.forEach(function (x) { if (x.text[0] === ch && (!c || x.at > c.at)) c = x; });
    if (!c) { this.wrong++; this.combo = 0; this.last = t; return { ok: false }; }
    this.target = c;
  }
  want = c.text[c.i];
  this.log.push({ t: t - this.t0, gap: first ? 0 : gap, want: want, got: ch, ok: ch === want, at: c.id * 1000 + c.i, again: c.slip });
  this.last = t;
  if (ch !== want) { this.wrong++; this.combo = 0; c.slip = true; this.miss[want + ch] = (this.miss[want + ch] || 0) + 1; return { ok: false, want: want, c: c }; }
  if (!first) { this.busy += Math.min(gap, 3000); this.quick++; }
  c.i++; c.slip = false; this.right++; this.combo++; if (this.combo > this.top) this.top = this.combo;
  m = this.times() * (c.gold ? 2 : 1); this.score += 10 * m;
  if (c.i < c.text.length) return { ok: true, want: want, c: c };
  this.list.splice(this.list.indexOf(c), 1); this.target = null; this.broke++; this.score += 20 * m * (c.big ? 5 : 1);
  var mend = c.gold && this.shields < 3; if (mend) this.shields++;
  return { ok: true, want: want, c: c, done: true, mend: mend };
};
Storm.prototype.drop = function () { this.target = null; };
/* The same shape as a line's result, so the coach learns from the game too. */
Storm.prototype.result = function () {
  var all = this.right + this.wrong, s = tally(this.log), secs = this.log.length ? this.log[this.log.length - 1].t / 1000 : 0, w = this.busy > 1500 ? Math.round(wpmOf(this.quick, this.busy / 1000)) : 0;
  return { wpm: w, raw: 0, acc: all ? Math.floor(100 * this.right / all) : 0, even: null, streak: this.top, right: this.right, wrong: this.wrong, fixed: 0, left: 0, secs: Math.round(secs), chars: this.right, keys: s.keys, pairs: s.pairs, miss: this.miss, shiftOk: 0, shiftAll: 0, series: [], timed: true };
};
