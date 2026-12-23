// Tests the five levels of the stretch tasks in the built pages, in Chromium.
//
// It proves, on the page itself:
//   1. every lesson has every level of every game: as many questions, cards,
//      words and tiles as the level promises, no question twice, no wrong
//      answer the same as the right one, no dashes in anything a level adds;
//   2. every short answer of every lesson marks its own model answer right and
//      a blank, a nonsense word and another question's answer not right, and
//      each game picks as many as its level asks for, none of them twice;
//   3. every game can be played from its level picker to its result at level
//      1, 3 and 5 at each key stage, with the short answers in between typed
//      right, typed wrong or skipped; the result, the record and the next
//      level's button say what happened;
//   4. the level picker, the short answer sheet and the results fit a phone,
//      and pass the axe accessibility rules with --axe=path/to/axe.min.js.
//   5. at level 5, with the most cards, no card of any lesson cuts its text off
//      and the boards fit a laptop screen;
//   6. running out of time, playing with the clock off, Escape during a short
//      answer, and a score saved before there were levels, all work.
//
// The games are played on a clock four times as fast as the real one.
//
// Needs a build in dist/ (python3 build.py) and Playwright with Chromium.
// Run from the repository root: node tools/check_levels_pages.mjs
// --only=lessons,play,phone,fit,edges runs some parts, --games=cat,race some games, and
// --shots=folder saves pictures.
import fs from "fs";
import http from "http";
import path from "path";
import { createRequire } from "module";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const DIST = path.join(ROOT, "dist");
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const arg = (n) => (process.argv.find((a) => a.startsWith(`--${n}=`)) || "").slice(n.length + 3);
const AXE = arg("axe"), SHOTS = arg("shots"), ONLY = arg("only") ? arg("only").split(",") : ["lessons", "play", "phone", "fit", "edges"];
const GAMES = arg("games") ? arg("games").split(",") : null;

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".jpg": "image/jpeg",
                ".json": "application/json", ".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2" };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p.endsWith("/")) p += "index.html";
  const file = path.join(DIST, p);
  if (!file.startsWith(DIST) || !fs.existsSync(file)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
  fs.createReadStream(file).pipe(res);
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const BASE = "http://127.0.0.1:" + server.address().port;

const problems = [];
let facts = 0;
const bad = (where, what) => { if (problems.length < 80) problems.push(where + ": " + what); };
const ok = (cond, where, what) => { if (cond) facts += 1; else bad(where, what); };

function pages(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.isDirectory()) pages(path.join(dir, e.name), out);
    else if (e.name === "index.html" && fs.readFileSync(path.join(dir, e.name), "utf8").includes('id="st-arena-files"')) out.push("/" + path.relative(DIST, dir) + "/");
  }
  return out;
}
const STAGES = ["ks3", "ks4", "ks5"].map((k) => pages(path.join(DIST, k, "stretch")).sort());
const LESSONS = STAGES.flat();

const browser = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
async function open(url, o = {}) {
  const ctx = await browser.newContext({ viewport: o.phone ? { width: 360, height: 700 } : { width: 1200, height: 760 }, hasTouch: !!o.phone, reducedMotion: o.calm ? "reduce" : "no-preference", serviceWorkers: "block" });
  const p = await ctx.newPage();
  p.on("pageerror", (e) => bad(url, "error: " + e.message.slice(0, 200)));
  p.on("console", (m) => { if (m.type() === "error" && !/favicon|Failed to load resource/.test(m.text())) bad(url, "console: " + m.text().slice(0, 200)); });
  if (o.fast) await p.addInitScript((S) => {
    const now = performance.now.bind(performance), t0 = now(), raf = requestAnimationFrame.bind(window), st = setTimeout.bind(window), si = setInterval.bind(window);
    performance.now = () => t0 + (now() - t0) * S;
    window.requestAnimationFrame = (f) => raf(() => f(performance.now()));
    window.setTimeout = (f, ms, ...a) => st(f, (ms || 0) / S, ...a);
    window.setInterval = (f, ms, ...a) => si(f, (ms || 0) / S, ...a);
    window.__slow = { st, si };
  }, o.fast);
  p.on("dialog", (d) => d.accept());
  await p.goto(BASE + url, { waitUntil: "load" });
  await p.waitForFunction(() => window.MskStretch && window.MskStretch.levelTasks, null, { timeout: 20000 });
  return p;
}
async function each(list, n, fn) {
  const queue = list.slice();
  await Promise.all(Array.from({ length: n }, async () => { while (queue.length) await fn(queue.shift()); }));
}

/* ------------------------------------------------- 1 and 2: every lesson */
if (ONLY.includes("lessons")) {
  let marked = 0, levels = 0;
  await each(LESSONS, 4, async (url) => {
    const p = await open(url);
    const got = await p.evaluate(() => {
      const H = window.MskStretch, B = H.data, R = H.RULES, out = [], DASH = /[-\u2010-\u2015\u2212]/;
      const plain = (h) => { const d = document.createElement("div"); d.innerHTML = h; return d.textContent.replace(/\s+/g, " ").trim(); };
      const say = (w) => out.push(w);
      const twice = (list, what) => { const s = {}; list.forEach((x) => { if (s[x]) say(what + " twice: " + x); s[x] = 1; }); };
      const old = new Set(JSON.stringify([B.blitz, B.picks, B.bugs, B.fib, B.run]).match(/"(?:[^"\\]|\\.)*"/g).map((x) => JSON.parse(x)));
      // a minus sign in code or before a number is not a dash
      const fresh = (s, what) => { if (!old.has(s) && DASH.test(plain(s.replace(/<code>.*?<\/code>/g, "")).replace(/(^|[\s(=])[-\u2212](?=\d)/g, "$1"))) say(what + " has a dash: " + s); };
      const choice = (q, right, wrongs, what) => {
        const r = plain(right).toLowerCase(), w = wrongs.map((x) => plain(x).toLowerCase());
        if (!r || w.some((x) => !x) || w.includes(r) || new Set(w).size !== w.length) say(what + " has answers that match: " + q);
        [q, right].concat(wrongs).forEach((x) => fresh(x, what));
      };
      let levels = 0, marked = 0;
      H.levelTasks().forEach((task) => {
        for (let n = 1; n <= 5; n++) {
          const k = n - 1, d = H.level(task, n), at = task + " level " + n;
          levels += 1;
          if (task === "quiz") {
            const more = d.blitz.length - B.blitz.length;
            if (more > R.quiz.more[k] || more < Math.min(2, R.quiz.more[k])) say(at + ": " + d.blitz.length + " quiz questions");
            twice(d.blitz.map((q) => q.q + (q.c || "")), at);
            if (d.blitz.some((q) => !(q.t >= 8 && q.t <= 60))) say(at + ": a clock is out of range");
            d.blitz.slice(B.blitz.length).forEach((q) => choice(q.q, q.o[0], q.o.slice(1), at));
            if (n > 3 && d.short.concat(d.long).some((w) => w.f)) say(at + " still gives sentence starters");
          }
          if (task === "cat") {
            if (d.picks.length !== R.cat.n[k]) say(at + ": " + d.picks.length + " questions, not " + R.cat.n[k]);
            twice(d.picks.map((q) => q.q + (q.c || "")), at);
            d.picks.forEach((q) => choice(q.q, q.r, [q.w], at));
          }
          if (task === "match") { if (d.pairs.length !== 6 + R.match.more[k]) say(at + ": " + d.pairs.length + " pairs"); twice(d.pairs.map((x) => plain(x.a)), at); twice(d.pairs.map((x) => plain(x.b)), at); }
          if (task === "word") { if (d.words.length !== 3 + R.word.more[k]) say(at + ": " + d.words.length + " words"); twice(d.words.map((x) => x.w), at); }
          if (task === "bug") d.bugs.forEach((q) => { if (q.t.length !== R.bug.cards[k] - 1) say(at + ": " + (q.t.length + 1) + " statements for: " + q.b); twice(q.t.concat([q.b]).map(plain), at); });
          if (task === "flash") { if (d.flash.l.some((c) => c > d.flash.p.length)) say(at + " wants more cards than there are"); twice(d.flash.p.map((x) => plain(x.a)), at); if (n > 1 && Math.max(...d.flash.l) < Math.max(...H.level(task, n - 1).flash.l)) say(at + " has fewer cards than the level before"); }
          if (task === "run" || task === "roll") {
            H.play(task, n, () => {
              const deal = task === "run" ? H.runDeal() : H.rollDeal();
              if (deal.length !== 20) say(at + ": " + deal.length + " questions");
              twice(deal.map((q) => q.q + (q.code || "")), at);
              deal.forEach((q) => { const secs = H.runRead(q); if (!(secs >= 4 && secs <= 20)) say(at + ": " + secs + " seconds to read"); if (q.k === "c") choice(q.q, q.o[0], q.o.slice(1), at); });
            });
          }
          if (task === "odd") H.play(task, n, () => { const deal = H.oddDeal(); if (deal.length !== R.odd.n[k] || deal.some((q) => q.tiles.length !== R.odd.tiles[k] || q.tiles.filter((t) => t.odd).length !== 1)) say(at + " is dealt wrongly"); });
          if (task === "fib") H.play(task, n, () => { const deal = H.fibDeal(); if (deal.length < 12 || (n > 2 && deal.length < 13)) say(at + ": " + deal.length + " statements"); twice(deal.map((f) => f.s), at); });
          if (task === "arena") H.play(task, n, () => {
            const deal = H.arenaDeal();
            if (deal.waves.length !== 12 || deal.bosses.length !== 3) say(at + " is dealt wrongly");
            twice(deal.waves.map((q) => q.q + (q.code || "")), at); twice(deal.bosses.map((q) => q.q + (q.code || "")), at);
            deal.waves.forEach((q) => choice(q.q, q.opts[q.right].t, q.opts.filter((o, i) => i !== q.right).map((o) => o.t), at));
            if (deal.bosses.filter((b) => b.sa).length !== R.arena.typed[k]) say(at + ": " + deal.bosses.filter((b) => b.sa).length + " bosses ask a harder short answer");
          });
          else {
            const asks = H.pickShorts(task, n), want = [1, 1, 2, 2, 3][k];
            if (asks.length !== want) say(at + ": " + asks.length + " short answers, not " + want);
            twice(asks.map((q) => q.q + (q.c || "")), at);
          }
        }
      });
      // every short answer: its own answer is right, and what is not an answer is not
      B.sa.forEach((q, i) => {
        const need = q.k === "t" ? 1 : q.nd || q.p.length, own = q.k === "t" ? q.a : [plain(q.m)];
        own.forEach((a) => { marked += 1; if (H.askMark(q, a).got !== need) say("refuses its own answer " + JSON.stringify(a) + ": " + q.q); });
        ["", "zzz", "i do not know"].forEach((a) => { marked += 1; if (H.askMark(q, a).got) say("accepts " + JSON.stringify(a) + ": " + q.q); });
        fresh(q.q, "a short answer"); fresh(q.m || q.a[0], "a short answer"); if (q.x) fresh(q.x, "a short answer");
      });
      return { out, levels, marked };
    });
    levels += got.levels; marked += got.marked;
    got.out.slice(0, 6).forEach((w) => bad(url, w));
    await p.context().close();
  });
  console.log(`${LESSONS.length} lessons, ${levels} levels dealt, ${marked} short answers marked.`);
}

/* ---------------------------------------------------------- 3: playing */
/* Plays whatever is on the screen, a step at a time. how.right is the share
   of a game's questions to get right and how.asks what to do with each short
   answer: r right, w wrong, s skip. */
function bot(how) {
  const H = window.MskStretch, S = window.__slow || { si: setInterval.bind(window) };
  const q = (s, r) => (r || document).querySelector(s), all = (s, r) => Array.from((r || document).querySelectorAll(s));
  const plain = (h) => { const d = document.createElement("div"); d.innerHTML = h; return d.textContent.replace(/\s+/g, " ").trim(); };
  const seen = (n) => n && !n.disabled && n.offsetParent !== null && !n.closest("[inert]");
  const key = (k) => document.dispatchEvent(new KeyboardEvent("keydown", { key: k, bubbles: true, cancelable: true }));
  const L = (window.__log = { asks: 0, askRight: 0, retries: 0, pauses: 0, kinds: {} });
  let miss = {}, waited = 0;
  const wrongly = (id) => { if (miss[id] === undefined) miss[id] = Math.random() > how.right; return miss[id]; };
  function ask(over) {
    const inp = q("#st-ask-in", over), G = H.state(), a = G.sa[G.asked - 1];
    if (!inp.readOnly) {
      if ((inp._w = (inp._w || 0) + 1) < 3) return;   // the focus moves a moment after the sheet opens
      const mode = how.asks[(G.asked - 1) % how.asks.length];
      if (inp._n === undefined) { inp._n = 0; L.asks += 1; L.kinds[a.k] = 1; if (document.activeElement !== inp) L.focus = "the box does not have the focus"; if (!q(".st-body").inert) L.focus = "the game is still in reach"; }
      if (mode === "s") { q(".st-skip", over).click(); return; }
      inp._n += 1; if (inp._n > 1) L.retries += 1;
      if (inp._n > 4) { L.stuck = "a short answer will not end: " + a.q; return; }
      inp.value = mode === "w" ? "zzz" : a.k === "t" ? a.a[0] : plain(a.m);
      if (mode === "r") L.askRight += 1;
      q(".st-wtools .st-go", over).click();
      return;
    }
    const go = q(".st-fb-go .st-go", over); if (go) go.click();
  }
  const right = {
    quiz(G, D) {
      if (G.round === "blitz" && q(".st-blitz") && !G.locked) {
        const b = D.blitz[G.qi], no = wrongly("b" + G.qi), tiles = all(".st-play .st-tile"), find = (h) => tiles.find((t) => plain(q(".st-tile-t", t).innerHTML) === plain(h));
        if (b.k === "choice") { (no ? find(b.o[1]) : find(b.o[0])).click(); return true; }
        if (b.k === "tf") { tiles[(b.a ? 0 : 1) ^ (no ? 1 : 0)].click(); return true; }
        if (b.k === "multi") { b.o.slice(0, b.n).forEach((h) => { const t = find(h); if (!t.classList.contains("is-on")) t.click(); }); q(".st-actions .st-go").click(); return true; }
        if (b.k === "order") { b.o.forEach((h) => { const t = tiles.find((x) => !x.disabled && plain(q(".st-tile-t", x).innerHTML) === plain(h)); if (t) t.click(); }); q(".st-actions .st-go").click(); return true; }
        const i = q(".st-typed input"); i.value = no ? "zzz" : b.a[0]; q(".st-typed .st-go").click(); return true;
      }
      const area = q(".st-written .st-answer");
      if (area && !area.readOnly) { const w = D[G.round][G.written[G.round].length]; if (G.lv > 3 && q(".st-help")) L.stuck = "level " + G.lv + " still offers a start"; area.value = w ? plain(w.model) : "x"; q(".st-wtools .st-go").click(); return true; }
    },
    cat(G) { const b = all(".st-duo-btn").filter(seen); if (b.length && !G.locked) { b.find((x) => !!x._right !== wrongly(G.qi)).click(); return true; } },
    match(G) {
      if (!G.cards || G.over || G.busy || G.peeking) return !!G.cards && !G.done;
      const c = G.cards.find((x) => !x.done && !x.up); if (!c) return true;
      const no = !miss[c.k] && Math.random() > how.right; miss[c.k] = 1;
      c.el.click(); const o = G.cards.find((x) => x !== c && !x.done && (no ? x.k !== c.k && !x.up : x.k === c.k)); if (o) o.el.click(); return true;
    },
    sort(G) { const bins = all(".st-bin"); if (G.deck && !G.locked && bins.length && q(".st-sort-card")) { const at = G.order.indexOf(G.deck[G.si].b), no = wrongly("s" + G.si); bins[no ? (at + 1) % bins.length : at].click(); return true; } },
    word(G, D) { if (G.word && !G.locked && q(".st-word-board")) { const w = wrongly("w" + G.qi) ? "Q".repeat(D.words[G.qi].w.length) : D.words[G.qi].w; while (G.word.cur.length) key("Backspace"); w.split("").forEach((c) => key(c)); key("Enter"); return true; } },
    link(G) {
      if (!G.pool || !G.pool.length || G.over) return !!G.pool && !q(".st-results");
      if (G.locked) return true;
      if (G.pool.some((t) => t.on)) all(".st-linkup .st-ghost")[1].click();
      const g = G.pool[0].g, no = !miss.l && how.right < 1; miss.l = 1;
      const texts = no ? [].concat(...[...new Set(G.pool.map((t) => t.g))].slice(0, 2).map((x) => G.pool.filter((t) => t.g === x).slice(0, 2))) : G.pool.filter((t) => t.g === g);
      texts.forEach((t) => { const i = G.pool.indexOf(t); all(".st-lt")[i].click(); }); const go = all(".st-linkup .st-go").find(seen); if (go) go.click(); return true;
    },
    bug(G) { const b = all(".st-bug-card").filter(seen); if (b.length && !G.locked) { b.find((x) => !!x._bug !== wrongly(G.qi)).click(); return true; } },
    odd(G) { const b = all(".st-odd-tile").filter(seen); if (b.length && !G.locked) { const h = q(".st-hint"); if (h && G.qi === 0 && !G.hinted) { h.click(); return true; } b.find((x) => !!x._odd !== wrongly(G.qi)).click(); return true; } },
    flash(G) { if (G.phase === "study") { const r = q(".st-flash-ready"); if (r) r.click(); return true; } if (G.phase === "recall" && !G.locked) { const c = G.cards.find((x) => x.k === G.ask[G.ai]); c.el.click(); return true; } return G.phase === "turning" || G.phase === "recall"; },
    fib(G) { if (G.deck && !G.locked && q(".st-fib")) { key(!!G.deck[G.qi].t !== wrongly(G.qi) ? "ArrowRight" : "ArrowLeft"); return true; } },
    run(G) { const go = q(".st-run-panel .st-go"); if (go) { go.click(); return true; } if (G.cur && !G.locked) { const l = G.cur.right, no = wrongly(G.qi), b = q(`.st-run-opt[data-lane="${no ? [0, 1, 2].find((x) => x !== l && G.cur.lanes[x]) : l}"]`); if (b) b.click(); }
      // along the track to the next question, or to the gate once an answer is locked in
      if (G.world) { const w = G.world.state(), g = w.gates[w.gi], to = !g ? w.finishS - 2 : g.read ? (G.locked ? g.s - 2 : 0) : g.readS - 1; if (w.started && !w.held && !w.finished && to > w.dist) G.world.skipTo(to); }
      return !!G.world; },
    roll(G) {
      if (!G.world) return false;
      if (G.world.paused()) return true;
      if (G.cur) { if (!G.locked) { if (G.right >= how.stop) q(".st-roll-pause").click(); else all(".st-roll-opt")[G.cur.right].click(); } if (G.world.paused()) all(".st-roll-paused .st-ghost")[0].click(); return true; }
      if (G.world.mode() === "roll") G.world.toGate(); return true;
    },
    race(G) { if (G.world && G.cur && !G.locked) { const r = G.cur.right, b = all(".st-race-opt")[wrongly(G.qi) ? (r + 1) % 3 : r]; if (b && b.getAttribute("aria-pressed") !== "true") b.click(); }
      // the whole field moves up the road together, once the car is in its lane
      if (G.world && !G.world.paused()) { const w = G.world._state(), g = w.gates.find((x) => x.d > w.me.d), on = g && g.d - w.me.d - 4000; if (on > 0 && (g.finish || Math.abs(w.me.x - [-2 / 3, 0, 2 / 3][w.me.lane]) < 0.05)) [w.me].concat(w.rivals).forEach((k) => { k.d += on; }); }
      return !!G.world; }
  };
  const t = S.si(() => {
    const G = H.state();
    if (!G || L.stuck) return;
    if (q(".st-results")) { clearInterval(t); L.done = true; L.lv = G.lv; L.right = G.askRight; L.ptsShown = q(".st-results") ? plain(q(".st-res-total").innerHTML) : ""; return; }
    const over = q(".st-ask-over");
    if (over) { ask(over); return; }
    try { if (right[G.task](G, H.now())) { waited = 0; return; } } catch (e) { L.stuck = e.message + " in " + G.task; return; }
    const go = all(".st-body .st-go").filter(seen).pop();
    if (go) { waited = 0; go.click(); } else if ((waited += 1) > 260) L.stuck = "nothing to press: " + (q(".st-body") ? plain(q(".st-body").innerHTML).slice(0, 160) : "");
  }, how.every || 45);
}

const PLAY = [["ks3", STAGES[0].find((u) => /python/.test(u)) || STAGES[0][0]], ["ks4", STAGES[1][3]], ["ks5", STAGES[2][2]]];
if (ONLY.includes("play")) {
  const jobs = [];
  for (const [k, url] of PLAY) {
    const p = await open(url), tasks = (await p.evaluate(() => window.MskStretch.levelTasks())).filter((t) => t !== "arena" && (!GAMES || GAMES.includes(t)));
    await p.context().close();
    for (const t of tasks) for (const n of [1, 3, 5]) jobs.push({ k, url, t, n });
  }
  // the long ones first, so the end does not wait for them
  const LONG = { run: 3, quiz: 2, race: 2, roll: 1 };
  jobs.sort((a, b) => (LONG[b.t] || 0) - (LONG[a.t] || 0));
  let played = 0;
  await each(jobs, 4, async (j) => {
    const at = `${j.k} ${j.t} level ${j.n}`, p = await open(j.url, { fast: 4, calm: j.n === 3 });
    await p.click(`[data-st-start="${j.t}"]`);
    await p.waitForSelector(".st-lvls");
    ok(await p.evaluate(() => document.querySelectorAll(".st-lvl").length === 5 && document.querySelectorAll('.st-lvl[aria-pressed="true"]').length === 1), at, "the picker is not five levels with one picked");
    ok(await p.evaluate(() => window.MskStretch.state().lv === 1), at, "a new player does not start at level 1");
    if (j.n > 1) {
      await p.click(`.st-lvl[data-lv="${j.n}"]`);
      await p.waitForFunction((n) => document.activeElement.getAttribute("data-lv") === n, String(j.n), { timeout: 3000 }).catch(() => {});
      const s = await p.evaluate(() => ({ lv: window.MskStretch.state().lv, at: document.activeElement.getAttribute("data-lv"), top: document.querySelector(".st-top-label span").textContent, line: document.querySelector(".st-lvl-line").textContent }));
      ok(s.lv === j.n && s.at === String(j.n) && s.top.startsWith("Level " + j.n) && s.line.startsWith("Level " + j.n + ": "), at, "picking the level gives " + JSON.stringify(s));
      ok(!/undefined|NaN|[-\u2010-\u2015\u2212]/.test(s.line), at, "the level's line reads: " + s.line);
      if (SHOTS && j.k === "ks4") await p.screenshot({ path: path.join(SHOTS, `${j.t}-${j.n}-splash.png`) });
    }
    const asks = j.n === 1 ? ["r"] : j.n === 3 ? ["w", "r"] : ["r", "r", "s"], want = j.t === "roll" ? 2 : [1, 1, 2, 2, 3][j.n - 1];
    await p.evaluate(bot, { right: j.n === 3 ? 0.75 : 1, asks, stop: 10 });
    try { await p.waitForFunction(() => window.__log && (window.__log.done || window.__log.stuck), null, { timeout: 200000, polling: 200 }); } catch (e) { /* told below */ }
    const r = await p.evaluate((t) => {
      const G = window.MskStretch.state(), row = Array.from(document.querySelectorAll(".st-res-row")).map((n) => n.textContent.replace(/\s+/g, " ").trim()).find((x) => x.startsWith("Short answers"));
      return { log: window.__log, row, rec: window.MskStretch.record(t),
               next: (document.querySelector(".st-next-lv") || {}).textContent, nextMain: !!document.querySelector(".st-next-lv.st-go"), lv: G.lv, name: (document.querySelector(".st-res-name") || {}).textContent, inert: document.querySelector(".st-body").inert };
    }, j.t);
    if (!r.log.done) { bad(at, "did not finish: " + (r.log.stuck || JSON.stringify(r.log))); if (SHOTS) await p.screenshot({ path: path.join(SHOTS, `${j.k}-${j.t}-${j.n}-stuck.png`) }); await p.context().close(); return; }
    played += 1;
    if (r.log.focus) bad(at, r.log.focus);
    const good = asks.slice(0, want).filter((a) => a === "r").length;
    if (j.t === "roll") ok(r.log.asks >= 1, at, "no short answer in ten gates");
    else {
      ok(r.log.asks === want, at, `${r.log.asks} short answers asked, not ${want}`);
      ok(r.row && r.row.includes(`${good} of ${want} right`), at, `the result says "${r.row}", and ${good} of ${want} were right`);
    }
    ok(r.rec && r.rec.l && r.rec.l[j.n] && Object.keys(r.rec.l).length === 1, at, "the record is " + JSON.stringify(r.rec));
    ok(/level \d/i.test(r.name || ""), at, "the result does not name its level: " + r.name);
    if (j.n === 1 && j.t !== "roll" && j.t !== "race") ok(r.rec.l[1].s === 3, at, "a perfect game wins " + JSON.stringify(r.rec.l[1]));
    ok(!r.inert, at, "the page is still out of reach");
    if (j.n < 5) {
      ok((r.next || "").trim() === "Level " + (j.n + 1), at, "no button for the next level: " + r.next);
      ok(r.nextMain === (r.rec.l[j.n].s >= 2), at, "the wrong button leads");
      await p.click(".st-next-lv"); await p.waitForSelector(".st-lvls");
      ok(await p.evaluate(() => window.MskStretch.state().lv) === j.n + 1, at, "the next level's button opens another level");
    } else ok(!r.next, at, "a level after the last");
    if (SHOTS && j.k === "ks4") await p.screenshot({ path: path.join(SHOTS, `${j.t}-${j.n}-end.png`) });
    await p.context().close();
  });
  console.log(`${played} of ${jobs.length} games played to the end.`);
}

/* ------------------------------------------------------------ 4: phone */
if (ONLY.includes("phone")) {
  const axe = AXE ? fs.readFileSync(AXE, "utf8") : "";
  const rules = async (p, at) => {
    if (!axe) return;
    await p.evaluate(axe);
    const v = await p.evaluate(() => window.axe.run(document.querySelector(".st-stage"), { runOnly: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"] }).then((r) => r.violations.map((x) => x.id + ": " + x.nodes.slice(0, 2).map((n) => n.target.join(" ") + " " + (n.any[0] ? n.any[0].message : "")).join(" | "))));
    v.forEach((x) => bad(at, "axe " + x)); facts += 1;
  };
  const wide = (p) => p.evaluate(() => { const b = document.querySelector(".st-ask-over") || document.querySelector(".st-body"); return b.scrollWidth > b.clientWidth + 1; });
  await each([[PLAY[0][1], false], [PLAY[1][1], true], [PLAY[2][1], true], [PLAY[2][1], false]], 4, async ([url, phone]) => {
    const p = await open(url, { phone, calm: true });
    const tasks = await p.evaluate(() => window.MskStretch.levelTasks());
    for (const t of tasks) {
      if (t === "arena") continue;
      const at = `${url} ${t}${phone ? " on a phone" : ""}`;
      await p.click(`[data-st-start="${t}"]`); await p.waitForSelector(".st-lvls");
      for (const n of [5, 2]) {
        await p.click(`.st-lvl[data-lv="${n}"]`);
        ok(!(await wide(p)), at, `level ${n}'s picker is too wide`);
      }
      const small = await p.evaluate(() => Array.from(document.querySelectorAll(".st-lvl")).some((b) => { const r = b.getBoundingClientRect(); return r.width < 44 || r.height < 44; }));
      ok(!small, at, "a level is too small to tap");
      await rules(p, at + " picker");
      if (SHOTS) await p.screenshot({ path: path.join(SHOTS, `${phone ? "phone" : "wide"}-${t}.png`) });
      // the sheet on its own, one of each kind
      for (const kind of ["t", "m"]) {
        const has = await p.evaluate((k) => window.MskStretch.askNow(k), kind);
        if (!has) continue;
        await p.waitForFunction(() => document.activeElement.id === "st-ask-in", null, { timeout: 5000 });
        ok(!(await wide(p)), at, "the short answer sheet is too wide");
        if (t === "cat" || t === "race") await rules(p, at + " short answer");
        if (SHOTS && t === "cat") await p.screenshot({ path: path.join(SHOTS, `${phone ? "phone" : "wide"}-ask-${kind}.png`) });
        await p.keyboard.type("zzz"); await p.keyboard.press("Enter");
        ok(await p.evaluate(() => (document.querySelector("#st-ask-note") || {}).textContent.length > 3), at, "a miss says nothing");
        await p.keyboard.press("Enter");
        await p.waitForSelector(".st-ask-over .st-catfb");
        ok(!(await wide(p)), at, "the answer is too wide");
        if (t === "cat") await rules(p, at + " short answer shown");
        if (SHOTS && t === "cat") await p.screenshot({ path: path.join(SHOTS, `${phone ? "phone" : "wide"}-ask-${kind}-end.png`) });
        await p.click(".st-ask-over .st-fb-go .st-go");
        await p.waitForSelector(".st-ask-over", { state: "detached" });
      }
      await p.click(".st-x");
      await p.waitForFunction(() => document.querySelector(".st-stage").hidden);
    }
    await p.context().close();
  });
}

/* -------------------------------------------- 5: the fullest boards fit */
if (ONLY.includes("fit")) {
  await each(LESSONS.flatMap((u) => [[u, false], [u, true]]), 4, async ([url, phone]) => {
    const p = await open(url, { phone, calm: true });
    const out = await p.evaluate(async (phone) => {
      const H = window.MskStretch, out = [], wait = (ms) => new Promise((r) => setTimeout(r, ms)), q = (s) => document.querySelector(s);
      window.confirm = () => true;
      await document.fonts.ready;
      const tasks = H.levelTasks();
      for (const [t, face, text, note] of [["match", ".st-card-front", ".st-card-t", ""], ["flash", ".st-fcard-front", ".st-fcard-t", ".st-fcard-k"], ["odd", ".st-odd-tile", ".st-odd-t", ".st-odd-k"], ["word", "", "", ""], ["link", ".st-lt", "", ""], ["bug", "", "", ""]]) {
        if (!tasks.includes(t)) continue;
        q(`[data-st-start="${t}"]`).click(); await wait(20);
        q('.st-lvl[data-lv="5"]').click(); await wait(20);
        if (t === "flash") { const G = H.state(); const l = H.now().flash.l; l[0] = l[l.length - 1]; }
        q(".st-body .st-go").click(); await wait(t === "flash" || t === "odd" ? 750 : 80);   // the cards turn over first
        const b = q(".st-body");
        if (b.scrollWidth > b.clientWidth + 1) out.push(t + " is too wide");
        // a laptop shows the whole board at once
        if (!phone && b.scrollHeight > b.clientHeight + 1 && t !== "bug") out.push(t + " runs " + (b.scrollHeight - b.clientHeight) + " pixels off the screen");
        document.querySelectorAll(face || "nothing").forEach((c) => {
          const x = text ? c.querySelector(text) : c, box = c.getBoundingClientRect(), r = document.createRange(), k = note && (c.closest(".st-fcard") || c).querySelector(note);
          r.selectNodeContents(x);
          const lines = [...r.getClientRects()].filter((z) => z.width > 1), n = k && k.getBoundingClientRect(), what = x.textContent.slice(0, 90);
          if (lines.some((z) => z.left < box.left - 1 || z.right > box.right + 1 || z.top < box.top - 1 || z.bottom > box.bottom + 1)) out.push(t + " cuts off: " + what);
          // the line box is taller than its letters, so a few pixels of it do not count
          if (n && lines.some((z) => z.left < n.right - 1 && z.right > n.left + 1 && z.top + 4 < n.bottom && z.bottom - 4 > n.top)) out.push(t + " number covers: " + what);
        });
        q(".st-x").click(); await wait(10);
      }
      return out;
    }, phone);
    facts += 1;
    [...new Set(out)].slice(0, 5).forEach((x) => bad(url + (phone ? " on a phone" : ""), x));
    await p.context().close();
  });
}

/* -------------------------------------------------------- 6: the edges */
if (ONLY.includes("edges")) {
  const url = PLAY[1][1], store = (o) => `localStorage.setItem("mskprod:stretch-opts", ${JSON.stringify(JSON.stringify(o))})`;
  const start = async (p, t, n) => { await p.click(`[data-st-start="${t}"]`); await p.click(`.st-lvl[data-lv="${n}"]`); await p.click(".st-body .st-go"); };
  // nobody answers: every timed game moves on by itself or says that time is up
  await each(["quiz", "cat", "match", "sort", "word", "link", "bug", "odd", "flash", "fib"], 4, async (t) => {
    const p = await open(url, { fast: 8, calm: true }), at = t + " with nobody answering";
    if (!(await p.$(`[data-st-start="${t}"]`))) { await p.context().close(); return; }
    await start(p, t, 5);
    // these two start their clock at the first move
    if (t === "match" || t === "link") { await p.waitForTimeout(400); await p.click(t === "match" ? ".st-card" : ".st-lt"); }
    const late = await p.waitForFunction((t) => {
      const G = window.MskStretch.state(), text = document.querySelector(".st-body").textContent;
      if (t === "quiz" || t === "cat" || t === "bug" || t === "odd" || t === "fib" || t === "sort" || t === "word") return /time|out of|answer|too late|the word was/i.test(text) && (G.locked || G.answers && G.answers.length > 0);
      return t === "flash" ? G.phase === "recall" || G.phase === "turning" : /time/i.test(text) && !!document.querySelector(".st-ask-over, .st-results, .st-fbslot .st-go, .st-res-row");
    }, t, { timeout: 60000 }).then(() => true, () => false);
    ok(late, at, "nothing happens when the time is up");
    ok(!(await p.evaluate(() => { const G = window.MskStretch.state(); return G.right || 0; })), at, "it still scores a right answer");
    await p.context().close();
  });
  // the clock off: no countdown on any board, at the hardest level
  {
    const p = await open(url);
    await p.evaluate(store({ timer: false, sound: false })); await p.reload(); await p.waitForFunction(() => window.MskStretch && window.MskStretch.levelTasks);
    for (const t of await p.evaluate(() => window.MskStretch.levelTasks())) {
      if (["run", "roll", "race", "arena"].includes(t)) continue;
      await p.click(`[data-st-start="${t}"]`); await p.click('.st-lvl[data-lv="5"]');
      const line = await p.textContent(".st-lvl-line");
      ok(!/second|minute/.test(line), t + " with the clock off", "still promises a time: " + line);
      await p.click(".st-body .st-go"); await p.waitForTimeout(250);
      const fuse = await p.evaluate(() => Array.from(document.querySelectorAll(".st-fuse-track, .st-timer-track")).some((n) => n.offsetParent !== null));
      ok(!fuse, t + " with the clock off", "still has a countdown");
      await p.click(".st-x");
    }
    await p.context().close();
  }
  // Escape during a short answer asks before leaving, and staying keeps the answer
  {
    const p = await open(url); let say = false, asked = 0;
    p.removeAllListeners("dialog"); p.on("dialog", (d) => { asked += 1; return say ? d.accept() : d.dismiss(); });
    await start(p, "cat", 1); await p.waitForTimeout(400);
    await p.evaluate(() => window.MskStretch.askNow("t")); await p.waitForFunction(() => document.activeElement.id === "st-ask-in");
    await p.keyboard.type("half an answer"); await p.keyboard.press("Escape"); await p.waitForTimeout(150);
    ok(asked === 1 && (await p.inputValue("#st-ask-in")) === "half an answer", "Escape in a short answer", "staying loses the answer");
    const was = await p.evaluate(() => window.MskStretch.state().qi);
    await p.keyboard.press("1"); await p.waitForTimeout(100);
    ok((await p.evaluate(() => window.MskStretch.state().qi)) === was, "Escape in a short answer", "typing a number plays the game underneath");
    for (let i = 0; i < 8; i++) { await p.keyboard.press("Tab"); if (!(await p.evaluate(() => !!document.activeElement.closest(".st-ask-over, .st-top")))) { bad("Tab in a short answer", "the keyboard leaves the sheet"); break; } }
    say = true; await p.keyboard.press("Escape"); await p.waitForTimeout(150);
    ok(await p.evaluate(() => document.querySelector(".st-stage").hidden && !document.querySelector(".st-ask-over")), "Escape in a short answer", "leaving does not close the game");
    await p.context().close();
  }
  // a score from before the levels counts for level 1, and is not lost
  {
    const p = await open(url);
    await p.evaluate(() => { const o = {}; o[window.MskStretch.data.key + "/cat"] = { b: 1234, s: 3, p: 100, d: 1700000000000, n: 4 }; localStorage.setItem("mskprod:stretch", JSON.stringify(o)); });
    await p.reload(); await p.waitForFunction(() => window.MskStretch && window.MskStretch.levelTasks);
    await p.click('[data-st-start="cat"]'); await p.waitForSelector(".st-lvls");
    const got = await p.evaluate(() => ({ lv: window.MskStretch.state().lv, gems: Array.from(document.querySelectorAll(".st-lvl")).map((b) => b.querySelectorAll(".is-on").length).join() }));
    ok(got.lv === 2 && got.gems === "3,0,0,0,0", "an old score", "gives " + JSON.stringify(got));
    await p.context().close();
  }
}

await browser.close(); server.close();
if (problems.length) { console.log(problems.join("\n")); console.log(`${problems.length} problem${problems.length === 1 ? "" : "s"}.`); process.exit(1); }
console.log(`${facts} facts checked. No problems.`);
