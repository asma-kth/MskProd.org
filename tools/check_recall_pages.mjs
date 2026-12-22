// Tests Recall Lab in the built pages, in Chromium.
//
// tools/check_recall.mjs proves the questions and the marking without a
// browser. This proves the page itself:
//   1. every topic goes through all three rounds: model answers earn the mark,
//      "I don't know yet", blank answers and the copied question do not, the
//      Review round shows the answer, the explanation and the reference and
//      gives no points, and Round 3 asks the same questions in a new order;
//   2. every question fits a screen 320 pixels wide;
//   3. the modes, the clock, spaced repetition, storage, privacy, the PDF and
//      keyboard use work as they should;
//   4. every topic page links to its own bank.
// Nothing may load from another site, and no page may raise an error.
//
// Needs a build in dist/ (python3 build.py) and Playwright with Chromium.
// Run from the repository root: node tools/check_recall_pages.mjs
// With --axe=path/to/axe.min.js it also runs the axe accessibility rules on
// every screen of the lab, on a phone and on a desktop.
import fs from "fs";
import http from "http";
import path from "path";
import { createRequire } from "module";
import { execFileSync } from "child_process";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const DIST = path.join(ROOT, "dist");
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
// the site's own advert script is on every page; nothing else may load
const ALLOWED = /^https:\/\/pagead2\.googlesyndication\.com\/pagead\/js\/adsbygoogle\.js/;
const AXE = (process.argv.find(a => a.startsWith("--axe=")) || "").slice(6);
const WORKERS = 3;

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml",
                ".json": "application/json", ".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2" };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p.endsWith("/")) p += "index.html";
  const file = path.join(DIST, p);
  if (!file.startsWith(DIST) || !fs.existsSync(file)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
  fs.createReadStream(file).pipe(res);
});
await new Promise(r => server.listen(0, "127.0.0.1", r));
const BASE = "http://127.0.0.1:" + server.address().port;
const LAB = BASE + "/recall-lab/";

const page0 = fs.readFileSync(path.join(DIST, "recall-lab", "index.html"), "utf8");
const INDEX = JSON.parse(page0.match(/<script[^>]*id="recall-index"[^>]*>([\s\S]*?)<\/script>/)[1]);
const TOPICS = INDEX.courses.flatMap(c => c.topics.map(t => ({ ...t, course: c.slug })));
const bankOf = tid => JSON.parse(fs.readFileSync(path.join(DIST, "assets", "data", "recall", tid + ".json"), "utf8"));

const problems = [], passed = [];
const bad = (where, what) => problems.push(where + ": " + what);
const ok = (cond, name) => { if (cond) passed.push(name); else bad("feature", name); };

const browser = await chromium.launch();
async function open(options = {}, init = null) {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: "reduce", serviceWorkers: "block", ...options });
  await ctx.route(url => !url.href.startsWith(BASE), route => {
    if (ALLOWED.test(route.request().url())) return route.fulfill({ contentType: "text/javascript", body: "" });
    bad("privacy", "asked another site for " + route.request().url());
    return route.abort();
  });
  if (init) await ctx.addInitScript(init);
  const page = await ctx.newPage();
  page.on("pageerror", e => bad("script error", String(e)));
  page.on("console", m => { if (m.type() === "error") bad("console error", m.text()); });
  page.on("dialog", d => d.accept());
  return page;
}

/* Helpers that run inside the page. */
const HELP = `window.T = {
  q: s => document.querySelector(s),
  all: s => [...document.querySelectorAll(s)],
  act: a => { const b = document.querySelector('[data-act="' + a + '"]'); if (!b || b.disabled) return false; b.click(); return true; },
  text: h => { const d = document.createElement("div"); d.innerHTML = h; return d.textContent.trim(); },
  norm: h => { const d = document.createElement("div"); d.innerHTML = h; return d.innerHTML; },
  until: async f => { for (let i = 0; i < 400; i++) { const v = f(); if (v) return v; await new Promise(r => setTimeout(r, 10)); } return null; },
  begin: async (mode, diff) => {
    if (mode) { const m = document.getElementById("rl-mode-" + mode); m.click(); }
    if (diff) document.getElementById("rl-diff-" + diff).click();
    T.act("start");
    return !!(await T.until(() => T.q("#rl-answer") || T.q(".rl-note")));
  },
  bank: null,
  load: async tid => { T.bank = await (await fetch("/assets/data/recall/" + tid + ".json")).json(); T.by = new Map(T.bank.qs.map(q => [T.norm(q.q), q])); return T.bank.qs.length; },
  now: () => T.by.get(T.q(".rl-q").innerHTML),
  type: s => { T.q("#rl-answer").value = s; },
  /* answers a whole round; pick(question, position) returns what to type, or
     null to press "I don't know yet" */
  round: pick => {
    const asked = [];
    for (let i = 0; i < 100 && T.q("#rl-answer"); i++) {
      const q = T.now(), s = pick(q, i);
      asked.push({ n: q ? q.n : -1, s });
      if (s === null) T.act("idk"); else { T.type(s); T.act("next"); }
    }
    return asked;
  }
};`;

/* 1. every topic, all three rounds. */
/* The whole journey in one evaluate, because every step but the first load
   happens at once. */
const JOURNEY = async t => {
  const bugs = [], say = b => bugs.push(b);
  await T.load(t.id);
  if (T.bank.qs.length !== t.n) say("the index says " + t.n + " questions, the bank holds " + T.bank.qs.length);
  if (T.q("#rl-topic").value !== t.id) return ["the link does not choose the topic"];
  if (!await T.begin("standard")) return ["Round 1 does not start"];
  const model = q => T.text(q.a);
  const first = T.round((q, i) => {
    if (!q) { say("a question is not in the bank"); return ""; }
    return i % 4 === 0 ? model(q) : i % 4 === 1 ? null : i % 4 === 2 ? q.qt : i % 8 === 3 ? "" : "I don't know";
  });
  if (first.length !== 10) say(first.length + " questions in a session of 10");
  if (new Set(first.map(x => x.n)).size !== first.length) say("a question is asked twice in Round 1");
  // marks: item k of the results is question k of the round
  const verdict = k => T.all(".rl-list > li")[k].className;
  first.forEach((x, k) => {
    const q = T.bank.qs.find(y => y.n === x.n), cls = verdict(k);
    if (k % 4 === 0 && q && !q.self && !/rl-res-ok/.test(cls)) say("question " + x.n + ": the model answer is marked " + cls);
    if (k % 4 && /rl-res-(ok|part)/.test(cls)) say("question " + x.n + ": \"" + x.s + "\" earns " + cls);
  });
  for (let b; (b = T.q('.rl-self [data-v="c"]'));) b.click();
  const before = T.q(".rl-scorebox h2").textContent;
  if (!T.act("review")) { say("Round 2 does not start"); return bugs; }
  // Round 2: every card shows the answer, the explanation and the reference
  let cards = 0;
  while (T.q("#rl-rewrite") && cards < 100) {
    const q = T.now();
    if (!q) say("a review card is not in the bank");
    else {
      if (!T.q(".rl-model-big").innerHTML.includes(T.norm(q.a))) say("question " + q.n + ": Review does not show the model answer");
      if (!T.q(".rl-explain").innerHTML.includes(T.norm(q.e))) say("question " + q.n + ": Review does not show the explanation");
      if (!T.q(".rl-ref").textContent.trim()) say("question " + q.n + ": no reference");
      if (q.x && !T.q(".rl-misc")) say("question " + q.n + ": Review does not show the misconception");
    }
    T.q("#rl-rewrite").value = "my own words zebra" + cards;
    cards++;
    T.act("rnext");
  }
  if (cards !== first.length) say(cards + " review cards for " + first.length + " questions");
  const third = T.round(q => q ? model(q) : "");
  if (third.map(x => x.n).sort().join() !== first.map(x => x.n).sort().join()) say("Round 3 does not ask the same questions");
  if (third.length > 2 && third.map(x => x.n).join() === first.map(x => x.n).join()) say("Round 3 keeps the order of Round 1");
  for (let b; (b = T.q('.rl-self [data-v="c"]'));) b.click();
  if (!T.act("final")) { say("the results do not open"); return bugs; }
  const head = T.q(".rl-scorebox h2").textContent, n = first.length;
  if (!head.includes("Round 3: " + n + " out of " + n)) say("Round 3 answered from the model answers scores " + head);
  // free text is never stored
  const kept = JSON.stringify(Object.assign({}, localStorage));
  if (/zebra/.test(kept) || third.some(x => x.s.length > 12 && kept.includes(JSON.stringify(x.s).slice(1, -1)))) say("an answer was saved on the device");
  return bugs;
};
async function topics(list) {
  const page = await open({}, HELP);
  for (const t of list) {
    await page.goto(LAB + "?topic=" + t.id);
    const bugs = await page.evaluate(JOURNEY, t).catch(e => ["stopped: " + e.message.split("\n")[0]]);
    bugs.forEach(b => bad(t.id, b));
  }
  await page.context().close();
}

/* 2. every question, on a narrow phone */
async function narrow(list) {
  const page = await open({ viewport: { width: 320, height: 640 } }, HELP);
  await page.goto(LAB);
  let n = 0;
  for (const t of list) {
    const out = await page.evaluate(async t => {
      await T.load(t.id);
      const app = T.q("#recall-app"), wide = [];
      app.innerHTML = T.bank.qs.map(q => '<div class="rl-screen" data-n="' + q.n + '"><article class="rl-card rl-qcard"><h2 class="rl-q">' + q.q + '</h2>' +
        '<div class="rl-model rl-model-big">' + q.a + '</div><div class="rl-explain">' + q.e + '</div>' + (q.x ? '<div class="rl-misc">' + q.x + '</div>' : "") + '</article></div>').join("");
      T.all("[data-n]").forEach(s => {
        // a code block may scroll inside itself; the page may not
        if (s.scrollWidth > s.clientWidth + 1 || s.getBoundingClientRect().right > innerWidth + 1) wide.push(s.getAttribute("data-n"));
      });
      return { wide, n: T.bank.qs.length, page: document.documentElement.scrollWidth > innerWidth };
    }, t);
    n += out.n;
    if (out.wide.length || out.page) bad(t.id, "too wide for a phone: question " + (out.wide.join(", ") || "?"));
  }
  await page.context().close();
  return n;
}

/* 3. features, each with a browser profile of its own */
const DAY = 86400000;
const features = {
  async modes() {
    const page = await open({}, HELP);
    const want = { quick: 5, standard: 10, deep: 20, mastery: 30, timed: 10, exam: 5 };
    for (const [mode, n] of Object.entries(want)) {
      await page.goto(LAB + "?topic=ks4/computer-science/primary-storage");
      const got = await page.evaluate(async m => {
        const id = T.q("#rl-topic").value; await T.load(id); await T.begin(m);
        return { id, qs: T.round(() => "").map(x => T.bank.qs.find(q => q.n === x.n)) };
      }, mode);
      ok(got.qs.length === n, mode + " asks " + n + " questions (" + got.qs.length + ")");
      if (mode === "exam") ok(got.qs.every(q => q.mk || q.self || /exam|scen|explain|compare|adv/.test(q.k)), "Exam asks longer questions");
    }
    for (const d of ["f", "c", "s"]) {
      await page.goto(LAB + "?topic=ks3/data-representation");
      const got = await page.evaluate(async d => { await T.load("ks3/data-representation"); await T.begin("quick", d); return T.round(() => "").map(x => T.bank.qs.find(q => q.n === x.n).d); }, d);
      ok(got.every(x => x === d), "difficulty " + d + " asks only " + d);
    }
    await page.goto(LAB + "?course=python");
    const mixed = await page.evaluate(async () => {
      await T.begin("mixed"); const topics = new Set(); let n = 0;
      while (T.q("#rl-answer")) { topics.add(T.q(".rl-meta").textContent.split("\u00b7").pop().trim()); n++; T.act("next"); }
      return { n, topics: topics.size };
    });
    ok(mixed.n === 10 && mixed.topics === 10, "Mixed asks 10 questions from 10 topics");
    await page.goto(LAB + "?course=ks3");
    const chosen = await page.evaluate(async () => {
      const hidden = T.q("#rl-mix").hidden;
      T.q("#rl-mode-mixed").click(); T.q('[data-mix="0"]').click();
      const none = T.q("#rl-mix-n").textContent; T.act("start"); await T.until(() => T.q(".rl-note"));
      const told = T.q(".rl-note").textContent;
      T.all("[data-mixtopic]").slice(0, 3).forEach(b => b.click());
      T.act("start"); await T.until(() => T.q("#rl-answer"));
      const topics = {}; let n = 0;
      while (T.q("#rl-answer")) { const t = T.q(".rl-meta").textContent.split("\u00b7").pop().trim(); topics[t] = (topics[t] || 0) + 1; n++; T.act("next"); }
      return { hidden, none, told, n, shares: Object.values(topics).sort().join() };
    });
    ok(chosen.hidden && /^0 of/.test(chosen.none) && /at least one/.test(chosen.told) && chosen.n === 10 && chosen.shares === "3,3,4", "Mixed asks only about the topics chosen, shared out evenly");
    await page.goto(LAB);
    const daily = await page.evaluate(async () => { T.q("#rl-mode-daily").click(); T.act("start"); await T.until(() => T.q(".rl-note")); return T.q(".rl-note").textContent; });
    ok(/Nothing is due/.test(daily), "Daily says when nothing is due");
    await page.context().close();
  },

  async essentials() {
    const page = await open({}, HELP);
    const say = async (tid, start, answers) => {
      await page.goto(LAB + "?topic=" + tid);
      const got = await page.evaluate(async ([tid, start, answers]) => {
        await T.load(tid);
        const q = T.bank.qs.find(x => x.qt.startsWith(start));
        const res = {};
        for (const a of answers) {
          const m = window.MskRecall.mark(q, a.replace("{q}", q.qt), T.bank.terms);
          res[a] = m.v;
        }
        // and once through the page itself
        document.getElementById("rl-sub").value = String(q.s);
        document.getElementById("rl-sub").dispatchEvent(new Event("change", { bubbles: true }));
        await T.begin("mastery");
        const asked = T.round(x => x.n === q.n ? answers[0] : "");
        const k = asked.findIndex(x => x.n === q.n);
        res.page = k < 0 ? "not asked" : /rl-res-no/.test(T.all(".rl-list > li")[k].className) ? "i" : "marked";
        return res;
      }, [tid, start, answers]);
      for (const a of answers) ok(got[a] === "i", '"' + a + '" is wrong for "' + start + '"');
      ok(got.page === "i", '"' + answers[0] + '" is wrong in the page too');
    };
    await say("ks4/computer-science/units-of-data", "How many bits are there in a nibble", ["A nibble contains 8 bits", "", "   ", "I don't know", "I don't know yet", "idk", "?", "{q}"]);
    await say("ks4/computer-science/primary-storage", "Why is RAM described as volatile", ["RAM is not volatile", "", "I don't know", "no idea", "{q}"]);
    await page.context().close();
  },

  async spaced() {
    const page = await open({}, HELP);
    const start = Date.UTC(2026, 0, 5, 9, 0, 0);
    await page.clock.setFixedTime(start);
    await page.goto(LAB + "?topic=ks3/data-representation");
    const session = async daily => page.evaluate(async daily => {
      await T.load("ks3/data-representation");
      if (daily) { if (!T.act("daily")) return null; await T.until(() => T.q("#rl-answer")); } else await T.begin("quick");
      const asked = T.round(q => T.text(q.a));
      for (let b; (b = T.q('.rl-self [data-v="c"]'));) b.click();
      T.act("review");
      const d = JSON.parse(localStorage.getItem("mskprod:recall"));
      return { n: asked.length, recs: Object.values(d.sr["ks3/data-representation"]), streak: d.st[0], badges: Object.keys(d.bd), all: d };
    }, daily);
    let day = 0;
    const waits = [1, 3, 7, 14, 30];
    for (let k = 0; k < 5; k++) {
      const s = await session(k > 0);
      const today = Math.floor((start + day * DAY) / DAY);
      ok(s && s.n === 5 && s.recs.every(r => r[0] === k + 1 && r[1] === today + waits[k]), "success " + (k + 1) + " waits " + waits[k] + " days");
      if (k === 0) ok(s.badges.includes("first"), "First Recall badge");
      // the day before it is due, nothing is offered
      await page.clock.setFixedTime(start + (day + waits[k] - 1) * DAY);
      await page.goto(LAB);
      if (waits[k] > 1) ok(!await page.$('[data-act="daily"]'), "nothing is due " + (waits[k] - 1) + " days later");
      day += waits[k];
      await page.clock.setFixedTime(start + day * DAY);
      await page.goto(LAB);
      ok(!!await page.$('[data-act="daily"]'), "questions are due " + waits[k] + " days later");
    }
    // a wrong answer brings a mastered question back
    const wrong = await page.evaluate(async () => {
      await T.load("ks3/data-representation");
      T.act("daily"); await T.until(() => T.q("#rl-answer")); T.round(() => null); T.act("review");
      return Object.values(JSON.parse(localStorage.getItem("mskprod:recall")).sr["ks3/data-representation"]);
    });
    ok(wrong.every(r => r[0] === 2 && r[3] === 1), "a wrong answer moves a question back to be learned again");
    await page.context().close();
  },

  async streak() {
    const page = await open({}, HELP);
    const start = Date.UTC(2026, 2, 26, 12, 0, 0);     // across the change to summer time
    let last;
    for (let d = 0; d < 7; d++) {
      await page.clock.setFixedTime(start + d * DAY);
      await page.goto(LAB + "?topic=ks3/using-computers");
      last = await page.evaluate(async () => {
        await T.begin("quick"); while (T.q("#rl-answer")) T.act("next"); T.act("review");
        const d = JSON.parse(localStorage.getItem("mskprod:recall")); return [d.st[0], Object.keys(d.bd)];
      });
    }
    ok(last[0] === 7 && last[1].includes("streak7"), "seven days in a row earn the Seven Day Streak");
    await page.clock.setFixedTime(start + 9 * DAY);
    await page.goto(LAB);
    ok(await page.evaluate(() => /^0/.test(T.all(".rl-stat")[1].querySelector("b").textContent)), "a missed day ends the streak");
    // reset
    await page.evaluate(() => { T.q(".rl-more").open = true; T.act("reset"); });
    ok(await page.evaluate(() => localStorage.getItem("mskprod:recall") === null || JSON.parse(localStorage.getItem("mskprod:recall")).xp === 0), "Reset clears the saved progress");
    await page.context().close();
  },

  async timed() {
    const page = await open({}, HELP);
    await page.clock.install({ time: Date.UTC(2026, 0, 5) });
    await page.goto(LAB + "?topic=ks3/data-representation");
    await page.evaluate(() => { document.getElementById("rl-mode-timed").click(); T.act("start"); });
    await page.waitForSelector("#rl-answer");
    ok(await page.textContent("[data-clock]") === "7:30", "Timed gives 45 seconds a question");
    await page.fill("#rl-answer", "half an answer");
    await page.clock.runFor(451000);
    ok(!!await page.$(".rl-marked"), "the round ends when the time runs out");
    ok(await page.evaluate(() => T.q(".rl-list").textContent.includes("half an answer")), "the answer being typed is kept");
    await page.context().close();
  },

  async storage() {
    const blocked = await open({}, HELP + `Object.defineProperty(window, "localStorage", { get() { throw new Error("blocked"); } });`);
    await blocked.goto(LAB + "?topic=ks3/data-representation");
    const done = await blocked.evaluate(async () => {
      await T.load("ks3/data-representation"); await T.begin("quick"); T.round(q => T.text(q.a));
      for (let b; (b = T.q('.rl-self [data-v="c"]'));) b.click();
      T.act("review"); while (T.q("#rl-rewrite")) T.act("rnext"); T.round(q => T.text(q.a));
      for (let b; (b = T.q('.rl-self [data-v="c"]'));) b.click();
      T.act("final"); return !!T.q("#rl-final");
    });
    ok(done, "a whole session works when storage is blocked");
    await blocked.context().close();
    const page = await open({}, HELP);
    await page.goto(LAB + "?topic=ks3/data-representation");
    const kept = await page.evaluate(async () => {
      T.q('[data-set="session"]').click(); const before = JSON.stringify(Object.assign({}, localStorage));
      await T.begin("quick"); while (T.q("#rl-answer")) T.act("next"); T.act("review"); while (T.q("#rl-rewrite")) T.act("rnext");
      while (T.q("#rl-answer")) T.act("next"); T.act("final");
      return [before, JSON.stringify(Object.assign({}, localStorage)), document.cookie];
    });
    ok(kept[0] === kept[1] && !kept[2], "Session only saves nothing");
    await page.context().close();
  },

  async keyboard() {
    const page = await open({}, HELP);
    await page.goto(LAB + "?topic=ks3/data-representation");
    await page.evaluate(() => T.load("ks3/data-representation"));
    const tabTo = async sel => {
      for (let i = 0; i < 90; i++) {
        if (await page.evaluate(s => document.activeElement && document.activeElement.matches(s), sel)) return true;
        await page.keyboard.press("Tab");
      }
      return false;
    };
    ok(await tabTo('input[name="rl-mode"]'), "Tab reaches the modes");
    await page.keyboard.press("ArrowLeft");
    ok(await page.evaluate(() => T.q('input[name="rl-mode"]:checked').value === "quick"), "arrow keys choose a mode");
    ok(await tabTo('[data-act="start"]'), "Tab reaches Start");
    await page.keyboard.press("Enter");
    await page.waitForSelector("#rl-answer");
    let focus = true;
    for (let i = 0; i < 5; i++) {
      focus = focus && await page.evaluate(() => document.activeElement === T.q("[data-focus]"));
      ok(await tabTo("#rl-answer"), "Tab reaches answer " + (i + 1));
      await page.keyboard.type("eight bits");
      await page.keyboard.press("Control+Enter");
    }
    ok(focus, "focus moves to each new question");
    ok(!!await page.$(".rl-marked") && await page.evaluate(() => document.activeElement === T.q("[data-focus]")), "focus moves to the results");
    while (await page.$(".rl-self button")) { await tabTo('.rl-self [data-v="i"]'); await page.keyboard.press("Enter"); }
    ok(await tabTo('[data-act="review"]'), "Tab reaches Round 2");
    await page.keyboard.press("Enter");
    for (let i = 0; i < 5; i++) { await tabTo("#rl-rewrite"); await page.keyboard.press("Control+Enter"); }
    ok(/Round 3/.test(await page.textContent(".rl-round")), "the keyboard alone reaches Round 3");
    await page.context().close();
  },

  async corrections() {
    // going back, changing an answer, and marking an answer yourself
    const page = await open({}, HELP);
    await page.goto(LAB + "?topic=ks3/data-representation");
    const out = await page.evaluate(async () => {
      await T.load("ks3/data-representation"); await T.begin("quick", "f");
      T.act("idk"); T.act("back");
      const empty = T.q("#rl-answer").value === "";
      const q = T.now(); T.type("purple elephants"); T.act("next");
      while (T.q("#rl-answer")) T.act("next");
      const first = T.q(".rl-list > li").textContent;
      const score = () => T.q(".rl-scorebox h2").textContent;
      const s0 = score();
      T.q("[data-recheck]").click();
      const locked = T.q('[data-act="review"]').disabled;
      T.q('.rl-self [data-v="c"]').click();
      return { empty, shown: first.includes("purple elephants") && !first.includes("I don't know yet"), s0, s1: score(), locked, label: T.q(".rl-list > li").textContent.includes("Marked by you") };
    });
    ok(out.empty, "I don't know yet leaves a blank answer");
    ok(out.shown, "an answer typed after I don't know yet is the one shown and marked");
    ok(/: 0 out/.test(out.s0) && /: 1 out/.test(out.s1) && out.locked && out.label, "a student can correct the marking, and it says so");
    await page.context().close();
  },

  async pdf() {
    const page = await open({ acceptDownloads: true }, HELP);
    await page.goto(LAB + "?topic=python/functional-programming");
    await page.evaluate(async () => {
      await T.load("python/functional-programming"); await T.begin("mastery"); T.round(q => T.text(q.a));
      for (let b; (b = T.q('.rl-self [data-v="c"]'));) b.click();
      T.act("review"); while (T.q("#rl-rewrite")) T.act("rnext"); T.round(q => T.text(q.a));
      for (let b; (b = T.q('.rl-self [data-v="c"]'));) b.click();
      T.act("final");
    });
    const [dl] = await Promise.all([page.waitForEvent("download"), page.click('[data-act="pdf"]')]);
    const file = await dl.path(), raw = fs.readFileSync(file, "latin1");
    ok(/^recall-lab-results-\d{8}\.pdf$/.test(dl.suggestedFilename()) && raw.startsWith("%PDF-1.4") && raw.trimEnd().endsWith("%%EOF"), "the results download as a PDF");
    let text = null;
    try { text = execFileSync("pdftotext", ["-layout", file, "-"], { encoding: "utf8" }); } catch (e) { /* not installed */ }
    if (text !== null) {
      const flat = text.replace(/\s+/g, " "), qs = bankOf("python/functional-programming").qs;
      const plain = h => h.replace(/<div class="code-block">[\s\S]*$/, " ").replace(/<pre[\s\S]*?<\/pre>/g, " ").replace(/<[^>]+>/g, "").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/\u2192/g, "->").replace(/\s+/g, " ").trim();
      const missing = qs.filter(q => !flat.replace(/ /g, "").includes(plain(q.q).slice(0, 60).replace(/ /g, "")));
      ok(!missing.length, "every question is in the PDF" + (missing.length ? " (not " + missing.map(q => q.n).join(", ") + ")" : ""));
      ok(/\n +(return|for|print|def|if) /.test(text), "code in the PDF keeps its lines");
    }
    await page.context().close();
  },

  async links() {
    let missing = [];
    for (const t of TOPICS) {
      const html = fs.readFileSync(path.join(DIST, t.u, "index.html"), "utf8");
      if (!html.includes("/recall-lab/?topic=" + t.id)) missing.push(t.id);
    }
    ok(!missing.length, "every topic page links to its bank" + (missing.length ? ": not " + missing.join(", ") : ""));
    ok(fs.readFileSync(path.join(DIST, "index.html"), "utf8").includes('href="/recall-lab/"'), "the homepage links to Recall Lab");
  },

  async access() {
    if (!AXE) return;
    const rules = fs.readFileSync(AXE, "utf8");
    for (const [name, opts] of [["phone", { viewport: { width: 375, height: 740 } }], ["desktop", {}], ["high contrast", { forcedColors: "active" }]]) {
      const page = await open(opts, HELP);
      await page.goto(LAB + "?topic=python/functional-programming");
      await page.evaluate(rules);
      const run = async screen => {
        const found = await page.evaluate(async () => {
          // let the page mark which boxes of code scroll
          await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
          // with forced colours the system picks the colours, not the page
          const forced = matchMedia("(forced-colors: active)").matches;
          const r = await window.axe.run(document, { runOnly: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"],
            rules: { "color-contrast": { enabled: !forced } } });
          return r.violations.map(v => v.id + " (" + v.impact + "): " + v.nodes.slice(0, 2).map(n => n.target.join(" ")).join("; "));
        });
        found.forEach(f => bad("accessibility, " + name + ", " + screen, f));
        const small = await page.evaluate(() => T.all("#recall-app button, #recall-app a, #recall-app select, #recall-app summary, #recall-app .rl-mode, #recall-app .rl-check").filter(e => {
          const r = e.getBoundingClientRect(); return r.width && (r.width < 24 || r.height < 24);
        }).map(e => e.className || e.tagName));
        if (small.length) bad("accessibility, " + name + ", " + screen, "targets under 24 pixels: " + [...new Set(small)].join(", "));
        if (await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)) bad("accessibility, " + name + ", " + screen, "the page scrolls sideways");
      };
      await page.evaluate(() => T.all("#recall-app details").forEach(d => { d.open = true; }));
      await run("setup");
      await page.evaluate(async () => { await T.load("python/functional-programming"); await T.begin("mastery"); });
      await run("question");
      await page.evaluate(() => { T.round((q, i) => i % 2 ? T.text(q.a) : "purple"); });
      await run("marked");
      await page.evaluate(() => { for (let b; (b = T.q('.rl-self [data-v="p"]'));) b.click(); T.act("review"); });
      await run("review");
      await page.evaluate(() => { while (T.q("#rl-rewrite")) T.act("rnext"); T.round((q, i) => i % 3 ? T.text(q.a) : ""); for (let b; (b = T.q('.rl-self [data-v="c"]'));) b.click(); });
      await run("Round 3 results");
      await page.evaluate(() => T.act("final"));
      await run("final");
      await page.context().close();
    }
    passed.push("axe finds nothing on six screens, on a phone, a desktop and in high contrast");
  }
};

const t0 = Date.now();
const split = (list, n) => Array.from({ length: n }, (_, i) => list.filter((_, k) => k % n === i));
let shown = 0;
await Promise.all([
  ...split(TOPICS, WORKERS).map(topics),
  (async () => { shown = await narrow(TOPICS); })(),
  (async () => { for (const [name, f] of Object.entries(features)) await f().catch(e => bad(name, "stopped: " + e.message.split("\n")[0])); })()
]);
await browser.close();
server.close();
console.log("Recall Lab pages: " + TOPICS.length + " topics taken through all three rounds, " + shown + " questions shown on a phone, " + passed.length + " feature checks passed, in " + Math.round((Date.now() - t0) / 1000) + "s.");
if (problems.length) {
  console.log(problems.length + " problems:");
  [...new Set(problems)].slice(0, 60).forEach(p => console.log("  " + p));
  process.exit(1);
}
console.log("No problems.");
