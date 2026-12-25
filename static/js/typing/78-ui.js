/* Typing Expert: the pieces the screens are built from. */
function el(tag, o, kids) {
  var n = document.createElement(tag);
  Object.keys(o || {}).forEach(function (k) {
    var v = o[k];
    if (v === null || v === undefined || v === false) return;
    if (k === "text") n.textContent = v;
    else if (k === "on") Object.keys(v).forEach(function (e) { n.addEventListener(e, v[e]); });
    else n.setAttribute(k, v === true ? "" : v);
  });
  (kids || []).forEach(function (c) { if (c || c === 0) n.appendChild(typeof c === "object" ? c : document.createTextNode(String(c))); });
  return n;
}
var SVGNS = "http://www.w3.org/2000/svg";
function svg(tag, o, kids) {
  var n = document.createElementNS(SVGNS, tag);
  Object.keys(o || {}).forEach(function (k) { if (o[k] !== null && o[k] !== undefined) n.setAttribute(k, o[k]); });
  (kids || []).forEach(function (c) { if (c) n.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
  return n;
}
function icon(name) { return svg("svg", { "class": "icon", "aria-hidden": "true", focusable: "false" }, [svg("use", { href: "#" + name })]); }
/* A button shaped like a key. hint is the real key that does the same thing. */
function keycap(label, o) {
  o = o || {};
  return el(o.href ? "a" : "button", {
    type: o.href ? null : "button", href: o.href, "class": "ty-cap" + (o.cls ? " " + o.cls : ""), "aria-pressed": o.on === undefined ? null : String(!!o.on),
    "aria-label": o.aria, title: o.title, on: o.act ? { click: o.act } : {}
  }, [o.icon ? icon(o.icon) : null, el("span", { "class": "ty-cap-t", text: label }), o.hint ? el("kbd", { "aria-hidden": "true", text: o.hint }) : null]);
}
/* A row of choices, of which one is on. Works with the arrow keys like any radio group. */
function choices(name, label, list, now, pick) {
  var id = "ty-c-" + name, box = el("fieldset", { "class": "ty-choice" }, [el("legend", { text: label })]);
  var row = el("div", { "class": "ty-choice-row" });
  list.forEach(function (c) {
    var input = el("input", { type: "radio", name: id, id: id + "-" + c[0], value: c[0], disabled: !!c[2], on: { change: function () { pick(c[0]); } } });
    input.checked = c[0] === now;
    row.appendChild(input); row.appendChild(el("label", { "for": id + "-" + c[0] }, [c[1]]));
  });
  box.appendChild(row);
  return box;
}
function starRow(n, big) {
  var row = el("span", { "class": "ty-stars" + (big ? " is-big" : ""), role: "img", "aria-label": n + " of 3 stars" });
  for (var i = 0; i < 3; i++) row.appendChild(svg("svg", { viewBox: "0 0 24 24", "class": i < n ? "is-on" : "", "aria-hidden": "true", style: "--i:" + i }, [svg("path", { d: "M12 2.2l3 6.3 6.9.9-5 4.8 1.2 6.8L12 17.7 5.9 21l1.2-6.8-5-4.8 6.9-.9z" })]));
  return row;
}
function plural(n, one, many) { return n + " " + (n === 1 ? one : many || one + "s"); }
function clock(secs) { secs = Math.max(0, Math.round(secs)); return Math.floor(secs / 60) + ":" + ("0" + secs % 60).slice(-2); }
function longTime(secs) { var m = Math.round(secs / 60), h = Math.floor(m / 60); return h ? plural(h, "hour") + (m % 60 ? " " + plural(m % 60, "minute") : "") : plural(m, "minute"); }

/* ------------------------------------------------------------- numbers */
/* A label, a value and, when there is one, what it is compared with. */
function tile(label, value, note, up) {
  return el("div", { "class": "ty-tile" }, [el("dt", { text: label }), el("dd", {}, [el("b", { text: value }), note ? el("span", { "class": up ? "is-up" : "", text: note }) : null])]);
}
/* The same numbers as a table, under every chart. */
function tableOf(caption, heads, rows) {
  return el("details", { "class": "ty-table" }, [el("summary", { text: "See the numbers" }), el("div", { "class": "ty-table-in", tabindex: "0", role: "region", "aria-label": caption }, [el("table", {}, [el("caption", { "class": "sr-only", text: caption }),
    el("thead", {}, [el("tr", {}, heads.map(function (h) { return el("th", { scope: "col", text: h }); }))]),
    el("tbody", {}, rows.map(function (r) { return el("tr", {}, r.map(function (c, i) { return el(i ? "td" : "th", { scope: i ? null : "row", text: String(c) }); })); }))])])]);
}
/* Round numbers for the side of a chart. */
function niceTop(v) { var steps = [20, 30, 40, 50, 60, 80, 100, 120, 160, 200, 240, 300]; for (var i = 0; i < steps.length; i++) if (v <= steps[i] * 0.96) return steps[i]; return Math.ceil(v / 100) * 100; }
/* One line over time. points: [{ x: a label, y: a number, note: what else to say }].
   goal draws the target. Point, touch or use the arrow keys to read any point. */
function lineChart(o) {
  var P = o.points, W = 560, H = 190, L = 34, R = 46, T = 14, B = 26, top = niceTop(Math.max.apply(null, P.map(function (p) { return p.y; }).concat([o.goal || 0, 10]))), n = P.length;
  function X(i) { return n < 2 ? L + (W - L - R) / 2 : L + i / (n - 1) * (W - L - R); }
  function Y(v) { return T + (1 - v / top) * (H - T - B); }
  var g = svg("svg", { viewBox: "0 0 " + W + " " + H, "class": "ty-line-chart", role: "img", "aria-label": o.alt, tabindex: "0" }), i;
  [0, top / 2, top].forEach(function (v) { g.appendChild(svg("line", { x1: L, x2: W - R, y1: Y(v), y2: Y(v), "class": "ty-grid" })); g.appendChild(svg("text", { x: L - 7, y: Y(v) + 4, "class": "ty-axis", "text-anchor": "end" }, [String(v)])); });
  var ends = n > 1 ? [0, n - 1] : [0]; if (n > 6) ends.splice(1, 0, Math.floor((n - 1) / 2));
  ends.forEach(function (k) { g.appendChild(svg("text", { x: X(k), y: H - 7, "class": "ty-axis", "text-anchor": n < 2 ? "middle" : k === 0 ? "start" : k === n - 1 ? "end" : "middle" }, [P[k].x])); });
  var d = P.map(function (p, k) { return (k ? "L" : "M") + X(k).toFixed(1) + " " + Y(p.y).toFixed(1); }).join("");
  if (n > 1) { g.appendChild(svg("path", { d: d + "L" + X(n - 1) + " " + Y(0) + "L" + X(0) + " " + Y(0) + "Z", "class": "ty-wash" })); g.appendChild(svg("path", { d: d, "class": "ty-stroke" })); }
  if (o.goal) { g.appendChild(svg("line", { x1: L, x2: W - R, y1: Y(o.goal), y2: Y(o.goal), "class": "ty-goal" })); g.appendChild(svg("text", { x: L + 6, y: Y(o.goal) - 5, "class": "ty-axis is-strong" }, [o.goalName + " " + o.goal])); }
  var last = P[n - 1]; g.appendChild(svg("circle", { cx: X(n - 1), cy: Y(last.y), r: 4.5, "class": "ty-dot" })); g.appendChild(svg("text", { x: X(n - 1) + 9, y: Y(last.y) + 5, "class": "ty-end" }, [String(last.y)]));
  var hair = svg("line", { y1: T, y2: H - B, "class": "ty-hair", visibility: "hidden" }), dot = svg("circle", { r: 5, "class": "ty-dot", visibility: "hidden" }); g.appendChild(hair); g.appendChild(dot);
  var tip = el("div", { "class": "ty-tip", hidden: true, role: "status" }, [el("b"), el("span")]), box = el("div", { "class": "ty-plot" }, [g, tip]), at = -1;
  function show(k) {
    at = clamp(k, 0, n - 1); var p = P[at], x = X(at), y = Y(p.y);
    hair.setAttribute("x1", x); hair.setAttribute("x2", x); dot.setAttribute("cx", x); dot.setAttribute("cy", y); hair.setAttribute("visibility", "visible"); dot.setAttribute("visibility", "visible");
    tip.hidden = false; tip.firstChild.textContent = p.y + " " + o.unit; tip.lastChild.textContent = p.x + (p.note ? ", " + p.note : "");
    tip.style.left = clamp(x / W * 100, 14, 84) + "%"; tip.style.top = Math.max(0, y / H * 100 - 6) + "%";
  }
  function hide() { tip.hidden = true; hair.setAttribute("visibility", "hidden"); dot.setAttribute("visibility", "hidden"); }
  g.addEventListener("pointermove", function (e) { var r = g.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * W; show(Math.round((x - L) / (W - L - R) * (n - 1))); });
  g.addEventListener("pointerleave", hide); g.addEventListener("blur", hide); g.addEventListener("focus", function () { show(n - 1); });
  g.addEventListener("keydown", function (e) { var k = { ArrowLeft: at - 1, ArrowRight: at + 1, Home: 0, End: n - 1 }[e.key]; if (k === undefined) return; e.preventDefault(); e.stopPropagation(); show(k); });
  return el("figure", { "class": "ty-fig" }, [el("figcaption", { text: o.title }), box, tableOf(o.title, o.heads, P.map(function (p) { return [p.x, p.y].concat(p.more || []); }))]);
}
/* A name, a bar and a figure in each row. */
function barList(o) {
  return el("figure", { "class": "ty-fig" }, [el("figcaption", { text: o.title }), el("ul", { "class": "ty-bars" }, o.rows.map(function (r) {
    return el("li", { title: r.note }, [el("span", { "class": "ty-bar-n" }, [r.colour ? el("i", { style: "background:" + r.colour, "aria-hidden": "true" }) : null, r.name]), el("span", { "class": "ty-bar-t", "aria-hidden": "true" }, [el("i", { style: "width:" + clamp(r.share * 100, 0, 100).toFixed(1) + "%" })]), el("b", { text: r.value })]);
  })), o.heads ? tableOf(o.title, o.heads, o.table) : null]);
}

/* ------------------------------------------------- the line being typed */
/* Words are kept whole, and only as much as is needed is on the page. */
function Paper(run, o) {
  this.run = run; this.cells = []; this.seen = -1; this.word = null; this.big = !!o.big; this.colour = o.colour;
  this.roll = el("div", { "class": "ty-roll" });
  this.box = el("div", { "class": "ty-line" + (o.big ? " is-big" : "") + (run.code ? " is-code" : "") + (o.blind ? " is-blind" : ""), "aria-hidden": "true" }, [this.roll]);
  this.grow(run.code ? 1e6 : 420); this.mark(0);
}
Paper.prototype.grow = function (to) {
  var c = this.run.cells, i = this.cells.length, n;
  for (; i < c.length; i++) {
    var gap = c[i].ch === " " || c[i].ch === "\n";
    if (i >= to && !this.word) break;
    n = el("span", { "class": "ty-c" });
    if (this.run.code) { n.textContent = c[i].ch === "\n" ? "\u21b5\n" : c[i].ch; this.roll.appendChild(n); }
    else if (gap) { n.textContent = " "; this.word = null; this.roll.appendChild(n); }
    else { if (!this.word) { this.word = el("span", { "class": "ty-w" }); this.roll.appendChild(this.word); } n.textContent = c[i].ch; this.word.appendChild(n); }
    this.cells.push(n);
  }
};
Paper.prototype.paint = function (i) {
  var c = this.run.cells[i], n = this.cells[i];
  if (!c || !n) return;
  var next = i === this.run.i && !this.run.done();
  n.className = "ty-c" + (c.ch === " " ? " is-space" : c.ch === "\n" ? " is-enter" : "") + (c.auto ? "" : ["", " is-ok", " is-bad", " is-fixed", " is-missed"][c.st]) + (next ? " is-next" : "");
  if (c.extra) n.setAttribute("data-extra", c.extra); else n.removeAttribute("data-extra");
  if (next && this.colour) { var f = this.colour(c.ch); if (f) n.style.setProperty("--f", f); }
};
/* Repaint from the first cell that changed to where the student is now. */
Paper.prototype.mark = function (from) {
  var i = this.run.i, a = Math.max(0, Math.min(from, this.seen < 0 ? 0 : this.seen, i)), b = Math.max(i, this.seen), k;
  if (this.cells.length < this.run.cells.length && i > this.cells.length - 200) this.grow(this.cells.length + 300);
  for (k = a; k <= b; k++) this.paint(k);
  this.seen = i; this.scroll();
};
Paper.prototype.scroll = function () {
  var n = this.cells[Math.min(this.run.i, this.cells.length - 1)];
  if (!n || !this.box.isConnected) return;
  var lh = this.lh || (this.lh = parseFloat(window.getComputedStyle(this.roll).lineHeight) || 40), row = Math.floor((n.offsetTop + n.offsetHeight / 2) / lh), rows = Math.max(1, Math.round(this.box.clientHeight / lh)), all = Math.round(this.roll.offsetHeight / lh);
  var to = clamp(row - (rows > 4 ? Math.floor(rows / 2) : 1), 0, Math.max(0, all - rows));
  if (to !== this.top) { this.top = to; this.roll.style.transform = "translateY(" + -to * lh + "px)"; }
};
