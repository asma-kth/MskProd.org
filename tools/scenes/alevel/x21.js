// A Karnaugh map: every group and its term share a colour. Groups may wrap round the edges.
import { scenes, sheet, type, fitted, Q } from './parts.js';
import { GRAY, cellsOn, simplest, term } from './models.js';

const TWO = v => (v >> 1) + '' + (v & 1);
export default scenes(add => add('try-kmap', { kind: 'gloss', view: { x: [-16.4, 17], z: [-9.4, 8] }, el: 60, frame: [50, 96, 1396, 862] }, B => {
  const w = 3.9, d = 3.1, X = c => -10.4 + c * w, Z = r => -3.9 + r * d, COL = [Q.a, Q.b, Q.hi, '#4CC83F', '#FF7FAB', Q.white, '#5196E8', '#C60707'];
  B.tag('CD', X(0) - 3.6, Z(0) - 3.1, Q.soft, 1.3); B.tag('AB', X(0) - 4.6, Z(0) - 1.5, Q.soft, 1.3);
  GRAY.forEach((v, i) => { B.tag(TWO(v), X(i), Z(0) - 2.6, Q.white, 1.4); B.tag(TWO(v), X(0) - 3.6, Z(i) + .1, Q.white, 1.4); });
  const cell = GRAY.flatMap((ab, r) => GRAY.map((cd, c) => { const g = B.chip({ w: w - .3, d: d - .3, h: .55, size: 1.7, bar: false }); g.put(X(c), 0, Z(r)); g.n = ab * 4 + cd; return B.hit(g, 'k' + g.n); }));
  const m = .8, ring = B.add(sheet(w * 4 + m * 2, d * 4 + m * 2, { px: 80, em: 1.25 })); ring.position.set(X(1.5), .62, Z(1.5)); ring.renderOrder = 4;
  const list = B.panel(13.4, 13.4); list.position.set(10.2, .26, .75); const shown = B.val(0, 8);
  return (st, dt, age) => {
    const on = cellsOn(st), g = simplest(on), key = on.join(); if (age < .02) shown.v = 0; const u = Math.round(shown.to(1) * 20) / 20;
    cell.forEach(c => { const v = on.includes(c.n); c.say(v ? '1' : '0', '', { col: v ? '#fff' : '#8D96A6' }).light(v ? .5 : 0, Q.white); });
    ring.paint(key + '|' + u, (q, W, H) => {
      q.globalAlpha = u; q.lineJoin = 'round'; q.lineCap = 'round'; q.lineWidth = .17;
      g.forEach((t, i) => {
        const rows = [0, 1, 2, 3].filter(r => t.cells.some(c => c >> 2 === GRAY[r])), cols = [0, 1, 2, 3].filter(c => t.cells.some(v => (v & 3) === GRAY[c])), e = .2 + (i % 4) * .19;
        // [from, to] along one side. A group that wraps is drawn in two halves that run off the map
        const runs = a => (a.length === 2 && a[1] - a[0] === 3 ? [[-1, 1], [3, 5]] : [[a[0], a[a.length - 1] + 1]]), edge = (v, last) => (v < 0 ? -3 : v > last ? last + 3 : v);
        q.strokeStyle = COL[i % COL.length]; q.save(); q.beginPath(); q.rect(.08, .08, W - .16, H - .16); q.clip();
        for (const [r0, r1] of runs(rows)) for (const [c0, c1] of runs(cols)) { const x = m + edge(c0, 4) * w + e, y = m + edge(r0, 4) * d + e; q.beginPath(); q.roundRect(x, y, m + edge(c1, 4) * w - e - x, m + edge(r1, 4) * d - e - y, .7); q.stroke(); }
        q.restore();
      });
    });
    list.paint(key, (q, W, H) => {
      const T = on.length ? (on.length === 16 ? ['1'] : g.map(term)) : ['0'], lh = Math.min(2.3, (H - 1.4) / T.length), z = Math.min(1.7, lh * .8, fitted(q, T.reduce((a, b) => (b.length > a.length ? b : a)) + ' +', 1.7, W - 1.4, { mono: true }));
      T.forEach((t, i) => type(q, t + (i < T.length - 1 ? ' +' : ''), .8, H / 2 + (i - (T.length - 1) / 2) * lh, z, { mono: true, w: 700, col: g.length && on.length < 16 ? COL[i % COL.length] : '#F5F6F8' }));
    });
  };
}));
