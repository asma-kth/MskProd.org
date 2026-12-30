// The rules behind the interactive A Level figures, kept apart from the drawing so that they can be tested.
// read(state) gives the words under the picture. tidy(state) keeps the state sensible.
import { n, s } from '../words.js';
const cut = (x, d) => Math.round(x * 10 ** d) / 10 ** d, list = a => (a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1]);

// ---- a pipeline with three stages. Instruction 2 may branch to instruction 9
export function pipeline({ count, pipe, jump }) {
  const rows = [], no = i => (jump && i > 1 ? i + 7 : i + 1), add = (i, at, len = 3, dead = false) => rows.push({ no: dead ? i : no(i), at, len, dead });
  if (!pipe) for (let i = 0; i < count; i++) add(i, i * 3);
  else if (!jump) for (let i = 0; i < count; i++) add(i, i);
  else { add(0, 0); add(1, 1); add(3, 2, 2, true); add(4, 3, 1, true); for (let i = 2; i < count; i++) add(i, i + 2); }
  return { rows, cycles: Math.max(...rows.filter(r => !r.dead).map(r => r.at + r.len)) };
}

// ---- Amdahl's law. share: the percentage of the work that can be shared out
export const speedup = ({ cores, share }) => 1 / (1 - share / 100 + share / 100 / cores);
const times = x => n(cut(x, x < 10 ? 2 : 1));

// ---- three frames of RAM and a page file. The page used longest ago makes room
export const oldest = m => [...m.ram].sort((a, b) => m.used[a] - m.used[b])[0];
export const memory = () => ({ ram: [1, 2, 3], disk: [4, 5, 6], used: { 1: 1, 2: 2, 3: 3 }, clock: 3, faults: 0, row: 0, last: 0, out: 0 });
export function openPage(m, p) {
  const q = { ...m, used: { ...m.used, [p]: m.clock + 1 }, clock: m.clock + 1, last: p, out: 0, row: 0 };
  if (m.ram.includes(p)) return q;
  const out = oldest(m); q.ram = m.ram.map(x => (x === out ? p : x)); q.disk = m.disk.map(x => (x === p ? out : x));
  return { ...q, out, faults: m.faults + 1, row: m.row + 1 };
}

// ---- scheduling. Each job has a name, the time it arrives and the time it needs
export const JOBS = { spread: [['A', 0, 5], ['B', 1, 3], ['C', 2, 1], ['D', 4, 3]], together: [['A', 0, 5], ['B', 0, 3], ['C', 0, 1], ['D', 0, 3]] };
export function schedule({ how, start }) {
  const jobs = JOBS[start].map(([name, at, len]) => ({ name, at, len, left: len, first: -1, end: 0 })), line = [], queue = [];
  const slice = { rr1: 1, rr2: 2 }[how] || Infinity; let run = null, used = 0;
  for (let now = 0; jobs.some(j => j.left); now++) {
    queue.push(...jobs.filter(j => j.at === now));
    if (run && (used === slice || (how === 'srt' && queue.some(j => j.left < run.left)))) { queue.push(run); run = null; }
    if (!run) {
      const by = { sjf: 'len', srt: 'left' }[how], best = by ? queue.reduce((a, j) => (j[by] < a[by] ? j : a)) : queue[0];
      queue.splice(queue.indexOf(best), 1); run = best; used = 0; if (run.first < 0) run.first = now;
    }
    line.push(jobs.indexOf(run)); run.left--; used++; if (!run.left) { run.end = now + 1; run = null; }
  }
  const wait = jobs.map(j => j.end - j.at - j.len), first = jobs.map(j => j.first - j.at), mean = a => a.reduce((t, v) => t + v, 0) / a.length;
  return { jobs, line, wait, first, avg: mean(wait), turn: mean(first) };
}
const WHY = {
  fcfs: q => `C needs only 1, but it waits ${q.wait[2]} because longer jobs came first.`,
  sjf: () => 'When the processor is free, the shortest job goes next.',
  srt: (q, st) => (st.start === 'together' ? 'Every job is here at the start, so nothing gets interrupted.' : 'Shorter jobs interrupt A, so A waits the longest.'),
  rr1: () => 'Everybody gets a first turn quickly, so it feels responsive.',
  rr2: () => 'A longer slice means fewer swaps, but a longer wait for a first turn.',
};

// ---- compiling one line. at: the stage that stops it (1 to 4), or 0
export const LINES = {
  good: { code: 'total = price + 2 * 3', at: 0 },
  symbol: { code: 'total = price £ 2 * 3', at: 1, bad: '£', why: '£ is not a symbol in this language.' },
  gap: { code: 'total = price + * 3', at: 2, bad: '*', why: 'A value is missing between + and *.' },
  name: { code: 'total = prise + 2 * 3', at: 2, bad: 'prise', why: 'prise was never declared, so the compiler does not know what it is.' },
  type: { code: 'total = "forty" + 2 * 3', at: 2, bad: '"forty"', why: 'Text cannot be added to a number.' },
};
export const STAGES = ['Lexical analysis', 'Syntax analysis', 'Code generation', 'Optimisation'];
export const GIVES = ['the line becomes 7 tokens, and the names go into the symbol table.', 'the tokens become an abstract syntax tree.', 'the tree becomes 5 machine instructions.', '2 * 3 is always 6, so 5 instructions become 3.'];

// ---- addressing modes. Every cell holds a number that is also an address, so all four modes work on it
export const CELLS = { 60: 64, 61: 65, 62: 61, 63: 60, 64: 62, 65: 63 }, ACC = 10;
export function find({ mode, op, x }) {
  const path = { immediate: [], direct: [op], indirect: [op, CELLS[op]], indexed: [op + x] }[mode];
  return { path, value: path.length ? CELLS[path[path.length - 1]] : op, code: 'ADD ' + { immediate: '#' + op, direct: op, indirect: `(${op})`, indexed: op + ',X' }[mode] };
}

// ---- SHA-256, as published in FIPS 180-4
const words32 = hex => hex.match(/.{8}/g).map(w => parseInt(w, 16) | 0), rot = (x, r) => (x >>> r) | (x << (32 - r));
const H0 = words32('6a09e667bb67ae853c6ef372a54ff53a510e527f9b05688c1f83d9ab5be0cd19');
const K0 = words32('428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1a81a664bc24b8b70c76c51a3d192e819d6990624f40e3585106aa07019a4c1161e376c082748774c34b0bcb5391c0cb34ed8aa4a5b9cca4f682e6ff3748f82ee78a5636f84c878148cc7020890befffaa4506cebbef9a3f7c67178f2');
export function sha256(text) {
  const m = [...new TextEncoder().encode(text)], len = m.length; m.push(0x80); while (m.length % 64 !== 56) m.push(0);
  for (let i = 7; i >= 0; i--) m.push(Math.floor(len * 8 / 2 ** (8 * i)) % 256);
  const h = [...H0];
  for (let p = 0; p < m.length; p += 64) {
    const w = []; for (let i = 0; i < 16; i++) w.push((m[p + i * 4] << 24) | (m[p + i * 4 + 1] << 16) | (m[p + i * 4 + 2] << 8) | m[p + i * 4 + 3]);
    for (let i = 16; i < 64; i++) { const a = w[i - 15], b = w[i - 2]; w.push((w[i - 16] + (rot(a, 7) ^ rot(a, 18) ^ (a >>> 3)) + w[i - 7] + (rot(b, 17) ^ rot(b, 19) ^ (b >>> 10))) | 0); }
    let [a, b, c, d, e, f, g, q] = h;
    for (let i = 0; i < 64; i++) {
      const t1 = (q + (rot(e, 6) ^ rot(e, 11) ^ rot(e, 25)) + ((e & f) ^ (~e & g)) + K0[i] + w[i]) | 0, t2 = ((rot(a, 2) ^ rot(a, 13) ^ rot(a, 22)) + ((a & b) ^ (a & c) ^ (b & c))) | 0;
      q = g; g = f; f = e; e = (d + t1) | 0; d = c; c = b; b = a; a = (t1 + t2) | 0;
    }
    [a, b, c, d, e, f, g, q].forEach((v, i) => { h[i] = (h[i] + v) | 0; });
  }
  return h.map(v => (v >>> 0).toString(16).padStart(8, '0')).join('');
}
export const bitsOf = hex => [...hex].map(c => parseInt(c, 16).toString(2).padStart(4, '0')).join('');
export const changed = (a, b) => { const x = bitsOf(a), y = bitsOf(b); return [...x].filter((c, i) => c !== y[i]).length; };

// ---- one table and one query
export const STUDENTS = [['Aisha', 11, 7], ['Ben', 10, 6], ['Chloe', 11, 5], ['Dev', 10, 8], ['Ella', 11, 9], ['Femi', 10, 4]];
export const FIELDS = ['Name', 'Year', 'Grade'];
export const WHERE = { all: [null, () => true], year: ['Year = 11', r => r[1] === 11], and: ['Year = 11 AND Grade >= 7', r => r[1] === 11 && r[2] >= 7], or: ['Year = 11 OR Grade >= 7', r => r[1] === 11 || r[2] >= 7] };
export const ORDER = { none: null, down: ['Grade DESC', (a, b) => b[2] - a[2]], up: ['Grade ASC', (a, b) => a[2] - b[2]] };
export function query({ pick, where, order }) { // the lines of SQL, the fields shown, and the rows that come back, in order
  const rows = STUDENTS.map((r, i) => i).filter(i => WHERE[where][1](STUDENTS[i])); if (ORDER[order]) rows.sort((a, b) => ORDER[order][1](STUDENTS[a], STUDENTS[b]));
  const lines = ['SELECT ' + { all: '*', two: 'Name, Grade', one: 'Name' }[pick], 'FROM Students']; if (WHERE[where][0]) lines.push('WHERE ' + WHERE[where][0]); if (ORDER[order]) lines.push('ORDER BY ' + ORDER[order][0]);
  return { sql: lines, fields: { all: [0, 1, 2], two: [0, 2], one: [0] }[pick], rows };
}

// ---- PageRank for four pages
export const PAGES = ['A', 'B', 'C', 'D'], LINKS = [['A', 'B'], ['A', 'C'], ['B', 'C'], ['C', 'A'], ['D', 'A'], ['D', 'C']], DAMP = .85;
export const linked = st => LINKS.filter(([a, b]) => st[a + b]);
export function ranks(st, rounds = 200) {
  const on = linked(st), out = p => on.filter(l => l[0] === p).length; let r = Object.fromEntries(PAGES.map(p => [p, 1]));
  for (let i = 0; i < rounds; i++) r = Object.fromEntries(PAGES.map(p => [p, 1 - DAMP + DAMP * on.filter(l => l[1] === p).reduce((t, [a]) => t + r[a] / out(a), 0)]));
  return r;
}

// ---- floating point: 6 bits of mantissa and 4 of exponent, both in two's complement
const two = b => b.reduce((t, v) => t * 2 + v, 0) - (b[0] ? 2 ** b.length : 0);
export function shifted(m, exp) { // the digits once the binary point has moved, and how many of them come before it
  const d = [...m]; let at = 1 + exp, left = 0; while (at < 1) { d.unshift(m[0]); at++; left++; } while (d.length < at) d.push(0);
  return { d, at, left, text: d.slice(0, at).join('') + (d.length > at ? '.' + d.slice(at).join('') : '') };
}
export function float(st) {
  const m = [0, 1, 2, 3, 4, 5].map(i => +!!st['m' + i]), e = [0, 1, 2, 3].map(i => +!!st['e' + i]), man = two(m) / 32, exp = two(e);
  return { m, e, man, exp, value: man * 2 ** exp, normal: m[0] !== m[1], ...shifted(m, exp) };
}

// ---- Karnaugh maps for A, B, C and D. A cell is numbered by its bits, so cell 5 is 0101
export const GRAY = [0, 1, 3, 2];
export const inside = (t, c) => (c & t.mask) === t.val;
export function simplest(ones) { // the fewest groups that cover every 1, and the biggest ones. A group is { mask: the bits that stay the same, val }
  if (!ones.length) return [];
  const has = new Set(ones), all = [];
  for (let mask = 0; mask < 16; mask++) for (let val = 0; val < 16; val++) if ((val & mask) === val) { const cells = []; for (let c = 0; c < 16; c++) if ((c & mask) === val) cells.push(c); if (cells.every(c => has.has(c))) all.push({ mask, val, cells }); }
  const big = all.filter(a => !all.some(b => b !== a && b.cells.length > a.cells.length && a.cells.every(c => b.cells.includes(c)))).sort((a, b) => b.cells.length - a.cells.length);
  let best = null; const cost = l => l.length * 100 - l.reduce((t, g) => t + g.cells.length, 0);
  const go = (left, used) => {
    if (best && used.length >= best.length && left.length) return;
    if (!left.length) { if (!best || cost(used) < cost(best)) best = used; return; }
    const c = left.map(x => [x, big.filter(g => g.cells.includes(x)).length]).sort((a, b) => a[1] - b[1])[0][0];
    for (const g of big) if (g.cells.includes(c)) go(left.filter(x => !g.cells.includes(x)), [...used, g]);
  };
  go([...has], []); return best.sort((a, b) => (term(a) < term(b) ? -1 : 1));
}
export const term = g => (g.mask ? ['A', 'B', 'C', 'D'].filter((v, i) => g.mask & (8 >> i)).map(v => v + (g.val & (8 >> 'ABCD'.indexOf(v)) ? '' : "'")).join('.') : '1');
export const cellsOn = st => [...Array(16).keys()].filter(i => st['k' + i]);

// ---- a hash table with ten slots
export const SLOTS = 10;
export function hashed(keys, how) { // where every key goes, and the slots it tried on the way
  const slots = Array.from({ length: SLOTS }, () => []), log = [];
  for (const key of keys) {
    const h = key % SLOTS, tried = [h]; let at = h;
    if (how === 'probe') while (slots[at].length) { at = (at + 1) % SLOTS; tried.push(at); }
    log.push({ key, h, at, tried, deep: slots[at].length }); slots[at].push(key);
  }
  return { slots, log };
}

// ---- a circular queue with six slots
export const ROOM = 6;
export const queue = () => ({ slot: ['', '', 'A', 'B', 'C', ''], front: 2, rear: 4, held: 3, next: 3, did: '', who: '', from: 0 });
export function enqueue(q) {
  const who = String.fromCharCode(65 + q.next % 26); if (q.held === ROOM) return { ...q, did: 'full', who };
  const rear = (q.rear + 1) % ROOM; return { ...q, slot: q.slot.map((v, i) => (i === rear ? who : v)), rear, held: q.held + 1, next: q.next + 1, did: 'in', who, from: q.rear };
}
export function dequeue(q) {
  if (!q.held) return { ...q, did: 'empty', who: '' };
  return { ...q, slot: q.slot.map((v, i) => (i === q.front ? '' : v)), front: (q.front + 1) % ROOM, held: q.held - 1, did: 'out', who: q.slot[q.front], from: q.front };
}

// ---- moderating posts. Made up numbers: how many posts got a score of 0 to 9, 10 to 19 and so on
export const SAFE = [9, 8, 7, 5, 4, 3, 2, 1, 1, 0], ABUSE = [0, 0, 1, 1, 2, 3, 4, 4, 3, 2];
export const mistakes = ({ limit }) => ({ taken: SAFE.reduce((t, v, i) => t + (i * 10 >= limit ? v : 0), 0), missed: ABUSE.reduce((t, v, i) => t + (i * 10 < limit ? v : 0), 0) });

// ---- the alarm: too much load, or a line that is too hot
export const FULL = 100, HOT = 75;
export function alarm({ load, heat, join, sign }) {
  const over = sign === '>=' ? load >= FULL : load > FULL, hot = sign === '>=' ? heat >= HOT : heat > HOT;
  return { over, hot, on: join === 'OR' ? over || hot : over && hot, should: load >= FULL || heat >= HOT };
}

// ---- factorial, call by call. The stack here has room for eight frames
export const FRAMES = 8;
export function calls({ num, base }) {
  const frames = []; let v = num;
  for (;;) { frames.push(v); if (base === '<=' ? v <= 1 : base === '==' && v === 1) return { frames, ok: true, value: frames.reduce((t, x) => t * Math.max(x, 1), 1) }; if (frames.length === FRAMES) return { frames, ok: false }; v--; }
}

// ---- how long each Big O takes, at a billion steps a second
export const ORDERS = [['O(1)', () => 1], ['O(log n)', k => Math.log2(k)], ['O(n)', k => k], ['O(n log n)', k => k * Math.log2(k)], ['O(n²)', k => k * k], ['O(2ⁿ)', k => 2 ** k]];
export const seconds = (i, k) => ORDERS[i][1](k) / 1e9;
export function duration(t) {
  if (t > 4.35e17) return 'never'; // longer than the universe has existed
  const u = [['ns', 1e-9], ['µs', 1e-6], ['ms', 1e-3], [' second', 1], [' minute', 60], [' hour', 3600], [' day', 86400], [' year', 31557600]];
  let k = 0; while (k < 7 && Math.round(t / u[k][1]) >= Math.round(u[k + 1][1] / u[k][1])) k++;
  const v = t / u[k][1]; if (k < 3) return (v < 10 ? cut(v, 1) : Math.round(v)) + ' ' + u[k][0];
  const big = [[1e9, ' billion'], [1e6, ' million'], [1e3, ' thousand']].find(b => v >= b[0]);
  return k === 7 && big ? n(Math.round(v / big[0])) + big[1] + ' years' : s(v < 10 ? cut(v, 1) : Math.round(v), u[k][0].trim());
}

// ---- four sorts that count their comparisons. w: [comparisons made so far, place, value] for every write
export const ITEMS = 32;
export function listOf(kind) {
  const a = Array.from({ length: ITEMS }, (_, i) => i + 1); let q = 7; const R = () => (q = (q * 16807) % 2147483647) / 2147483647;
  if (kind === 'reversed') return a.reverse();
  if (kind === 'nearly') { for (const i of [4, 13, 22, 27]) [a[i], a[i + 1]] = [a[i + 1], a[i]]; return a; }
  for (let i = ITEMS - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
}
export const SORTS = ['Bubble', 'Insertion', 'Merge', 'Quick'];
const DO = {
  Bubble(a, less, put) { for (let end = a.length - 1, swapped = true; swapped; end--) { swapped = false; for (let i = 0; i < end; i++) if (less(a[i + 1], a[i])) { const x = a[i]; put(i, a[i + 1]); put(i + 1, x); swapped = true; } } },
  Insertion(a, less, put) { for (let i = 1; i < a.length; i++) { const v = a[i]; let p = i; while (p > 0 && less(v, a[p - 1])) { put(p, a[p - 1]); p--; } put(p, v); } },
  Merge(a, less, put) { const go = (l, r) => { if (l >= r) return; const m = (l + r) >> 1; go(l, m); go(m + 1, r); const L = a.slice(l, m + 1), M = a.slice(m + 1, r + 1); let i = 0, j = 0; for (let q = l; q <= r; q++) put(q, i < L.length && (j >= M.length || !less(M[j], L[i])) ? L[i++] : M[j++]); }; go(0, a.length - 1); },
  Quick(a, less, put, first) { const go = (l, r) => { if (l >= r) return; const m = first ? l : (l + r) >> 1, v = a[m]; if (m !== l) { put(m, a[l]); put(l, v); } let e = l; for (let i = l + 1; i <= r; i++) if (less(a[i], v)) { e++; if (e !== i) { const x = a[e]; put(e, a[i]); put(i, x); } } if (e !== l) { put(l, a[e]); put(e, v); } go(l, e - 1); go(e + 1, r); }; go(0, a.length - 1); },
};
const raced = {};
export function race({ kind, pivot }) {
  return raced[kind + pivot] ||= SORTS.map(name => { const a = listOf(kind), w = []; let c = 0; DO[name](a, (x, y) => { c++; return x < y; }, (i, v) => { a[i] = v; w.push([c, i, v]); }, pivot === 'first'); return { name, count: c, w, done: a }; });
}

// ---- testing a rule: 100 metres takes 44 to 180 seconds
export const RULES = { right: 'time >= 44 and time <= 180', edge: 'time > 44 and time <= 180', other: 'time >= 44 or time <= 180' };
export function trial({ v, rule }) {
  const num = typeof v === 'number', want = num && v >= 44 && v <= 180;
  const kind = !num ? 'erroneous' : v === 44 || v === 180 ? 'boundary' : want ? 'normal' : v === 43.9 || v === 180.1 ? 'just outside' : 'erroneous';
  const got = num && (rule === 'right' ? want : rule === 'edge' ? v > 44 && v <= 180 : v >= 44 || v <= 180);
  return { kind, want, got, pass: want === got };
}

export const ALEVEL = {
  pipe: { read(st) {
    const k = st.count, c = pipeline(st).cycles;
    if (!st.pipe) return { text: [`${k} instructions take ${c} cycles: 3 for each one.`, st.jump ? 'Nothing else had been fetched, so the branch wastes nothing.' : 'Each one waits until the one before it has finished.'] };
    return { text: [`${k} instructions take ${c} cycles, not ${k * 3}.`, st.jump ? 'Instruction 2 branches to 9, so 3 and 4 are flushed: 2 cycles wasted.' : 'Each one still takes 3 cycles, but they overlap.'] };
  } },
  amdahl: { read(st) {
    return { text: [st.cores === 1 ? '1 core does all of the work itself.' : `${n(st.cores)} cores: ${times(speedup(st))} times faster.`, `${100 - st.share}% must run in order, so it can never be more than ${n(100 / (100 - st.share))} times faster.`] };
  } },
  paging: { tidy(st) { st.vm ||= memory(); if (st.open) { st.vm = openPage(st.vm, st.open); st.open = 0; } }, read({ vm }) {
    const f = `Page faults so far: ${vm.faults}.`, now = `In RAM now: ${list([...vm.ram].sort())}.`;
    if (!vm.last) return { text: ['RAM has room for 3 pages.', `Page ${oldest(vm)} was used longest ago, so it is the next to leave.`] };
    if (!vm.out) return { text: [`Page ${vm.last} is already in RAM, so it opens at once.`, `${f} ${now}`] };
    return { text: [`Page fault: page ${vm.last} comes in, and page ${vm.out} makes room for it.`, vm.row > 3 ? `${vm.row} faults in a row. When it goes on like this, it is disk thrashing. ${now}` : `${f} ${now}`] };
  } },
  sched: { read(st) {
    const q = schedule(st); return { text: [`Waits: ${q.jobs.map((j, i) => `${j.name} ${q.wait[i]}`).join(', ')}. Average wait ${cut(q.avg, 2)}.`, `Average time to a first turn ${cut(q.turn, 2)}. ${WHY[st.how](q, st)}`] };
  } },
  compile: { read(st) {
    const l = LINES[st.line], k = st.stage;
    if (l.at && k > l.at) return { text: [l.code, `${STAGES[k - 1]} is never reached: the compiler stopped at stage ${l.at}, so no machine code is made.`] };
    if (l.at === k) return { text: [l.code, `${STAGES[k - 1]} stops with an error. ${l.why}`] };
    return { text: [l.code, `${STAGES[k - 1]}: ${k === 1 && l.at ? 'the line becomes tokens. This stage does not see the mistake.' : GIVES[k - 1]}`] };
  } },
  address: { read(st) {
    const q = find(st), v = q.value, sum = `${ACC} + ${v} = ${ACC + v}`;
    return { text: [`${q.code} gives ${sum}.`, { immediate: `The value is ${st.op} itself: no trip to memory.`, direct: `Address ${st.op} holds ${v}: one trip to memory.`, indirect: `Address ${st.op} holds ${q.path[1]}, and address ${q.path[1]} holds ${v}: two trips to memory.`, indexed: `${st.op} + ${st.x} is address ${q.path[0]}, which holds ${v}: one trip to memory.` }[st.mode]] };
  } },
  hash: { tidy(st) { if (st.text !== st.last) { st.before = st.last; st.last = st.text; } }, read(st) {
    const h = sha256(st.text);
    return { text: [`${s([...st.text].length, 'character')} in, 256 bits out: ${h.slice(0, 16)}…`, st.before === undefined ? 'Change one letter and watch the bits.' : `You changed the message, and ${changed(h, sha256(st.before))} of the 256 bits changed.`] };
  } },
  sql: { read(st) {
    const q = query(st), rows = s(q.rows.length, 'row');
    return { text: [`${rows} of ${STUDENTS.length}, with ${q.fields.length === 3 ? 'every field' : list(q.fields.map(i => FIELDS[i]))}: ${list(q.rows.map(i => STUDENTS[i][0]))}.`, { all: 'There is no WHERE, so every row comes back.', year: 'Only students in Year 11.', and: 'AND: both conditions must be true.', or: 'OR: one true condition is enough.' }[st.where]] };
  } },
  rank: { read(st) {
    const r = ranks(st), on = linked(st), o = [...PAGES].sort((a, b) => r[b] - r[a]), top = o[0], from = on.filter(l => l[1] === top).map(l => l[0]);
    return { text: [on.length ? o.map(p => `${p} ${r[p].toFixed(2)}`).join(', ') : 'With no links, every page gets 1 minus 0.85 = 0.15.', !on.length ? 'Turn on a link to pass on a vote.' : r[top] - r[o[1]] < .005 ? `${list(o.filter(p => r[top] - r[p] < .005))} share first place.` : `${top} ranks first, with ${from.length === 1 ? 'a vote' : 'votes'} from ${list(from)}.`] };
  } },
  float: { read(st) {
    const q = float(st), p = Math.abs(q.exp), v = n(q.value, 13);
    return { text: [`${q.exp ? `Move the point ${s(p, 'place')} ${q.exp > 0 ? 'right' : 'left'}: ` : 'The point stays where it is: '}${q.text} = ${v}`, !q.man ? 'Zero cannot be normalised.' : q.normal ? `Normalised: it starts ${q.m[0]}${q.m[1]}.` : `Not normalised: it starts ${q.m[0]}${q.m[1]}, so a bit is wasted.`] };
  } },
  kmap: { read(st) {
    const on = cellsOn(st), g = simplest(on);
    if (!on.length) return { text: ['Simplest form: 0', 'Tap a cell to put a 1 in it.'] };
    if (on.length === 16) return { text: ['Simplest form: 1', 'Every cell is 1, so no variable matters.'] };
    return { text: [`Simplest form: ${g.map(term).join(' + ')}`, `${s(on.length, 'cell')} with a 1, covered by ${s(g.length, 'group')}. Bigger groups give shorter terms.`] };
  } },
  hashtable: { tidy(st) { st.keys ||= [24, 67, 38, 47]; st.again = 0; if (st.add) { if (st.keys.includes(st.add)) st.again = st.add; else st.keys = [...st.keys, st.add]; st.add = 0; } }, read(st) {
    if (!st.keys.length) return { text: ['This table has 10 slots, so the hash function is key MOD 10.', 'Add a key.'] };
    const { log, slots } = hashed(st.keys, st.how), q = log[log.length - 1], load = st.keys.length / SLOTS, full = `Load factor ${st.keys.length} ÷ 10 = ${load}${load >= .7 ? ': time to rehash into a bigger table.' : '.'}`;
    if (st.again) return { text: [`${st.again} is already in the table.`, full] };
    const where = !(st.how === 'probe' ? q.tried.length > 1 : q.deep) ? `so it goes in slot ${q.at}.` : st.how === 'chain' ? `where it joins ${list(slots[q.at].slice(0, -1))} in a list.` : `but ${q.tried.length > 2 ? 'slots' : 'slot'} ${list(q.tried.slice(0, -1))} ${q.tried.length > 2 ? 'are' : 'is'} taken, so it goes in slot ${q.at}.`;
    return { text: [`${q.key} MOD 10 = ${q.h}, ${where}`, full] };
  } },
  queue: { tidy(st) { st.q ||= queue(); if (st.act) { st.q = st.act === 'in' ? enqueue(st.q) : dequeue(st.q); st.act = 0; } }, read({ q }) {
    const held = q.held ? `Next to leave: ${q.slot[q.front]}, from slot ${q.front}.` : 'The queue is empty now.';
    if (q.did === 'in') return { text: [`rear = (${q.from} + 1) MOD 6 = ${q.rear}, so ${q.who} ${q.rear < q.from ? 'wraps round to' : 'goes in'} slot ${q.rear}.`, held] };
    if (q.did === 'out') return { text: [`${q.who} leaves, and front = (${q.from} + 1) MOD 6 = ${q.front}.`, held] };
    if (q.did === 'full') return { text: [`isFull: all 6 slots are used, so ${q.who} cannot join.`, held] };
    if (q.did === 'empty') return { text: ['isEmpty: there is nothing to take.', 'Add something first.'] };
    return { text: ['3 items in a queue with 6 slots.', held] };
  } },
  limit: { read(st) {
    const q = mistakes(st); return { text: [`${q.taken} harmless ${q.taken === 1 ? 'post' : 'posts'} taken down by mistake, and ${q.missed} abusive ${q.missed === 1 ? 'one' : 'ones'} left up.`, 'No setting gets both to 0, so somebody has to choose.'] };
  } },
  alarm: { read(st) {
    const q = alarm(st), a = `load ${st.sign} 100 is ${q.over ? 'true' : 'false'}, heat ${st.sign} 75 is ${q.hot ? 'true' : 'false'}`;
    return { text: [`${a}: ${q.on ? 'the alarm sounds' : 'no alarm'}.`, q.on === q.should ? (q.on ? 'Right: something is wrong and people know.' : 'Right: everything is within its limits.') : 'Wrong: there is a problem and nobody is told.'] };
  } },
  factorial: { read(st) {
    const q = calls(st), k = q.frames.length;
    if (q.ok) return { text: [`factorial(${st.num}) = ${n(q.value)}`, st.base === '==' ? `${k} stack frame${k === 1 ? '' : 's'}. It works here, so now try 0.` : k === 1 ? 'The base case answers at once: 1 stack frame.' : `${k} stack frames, then the answers come back down.`] };
    return { text: ['Stack overflow', st.base === '==' ? 'n is already below 1, so it never equals 1 and the calls never stop.' : 'There is no base case, so the calls never stop.'] };
  } },
  growth: { read(st) {
    const t = ORDERS.map((o, i) => duration(seconds(i, st.size)));
    return { text: [`n = ${n(st.size)}: O(log n) takes ${t[1]}, O(n) ${t[2]}, O(n log n) ${t[3]} and O(n²) ${t[4]}.`, t[5] === 'never' ? 'O(2ⁿ) would take longer than the universe has existed.' : `O(2ⁿ) takes ${t[5]}.`] };
  } },
  race: { read(st) {
    const r = race(st), o = [...r].sort((a, b) => a.count - b.count);
    return { text: [`Comparisons: ${r.map(q => `${q.name.toLowerCase()} ${n(q.count)}`).join(', ')}.`, `${o[0].name === 'Quick' ? 'Quicksort' : o[0].name + ' sort'} needs the fewest on this list${st.pivot === 'first' && st.kind !== 'random' ? ', and a first item pivot makes quicksort slow' : ''}.`] };
  } },
  trial: { read(st) {
    const q = trial(st), what = { normal: 'Normal data', boundary: 'Boundary data', 'just outside': 'Just outside the boundary', erroneous: 'Erroneous data' }[q.kind]; return { text: [`valid = ${RULES[st.rule]}`, `${what}. It should be ${q.want ? 'accepted' : 'rejected'}, and it is ${q.got ? 'accepted' : 'rejected'}.`, q.pass ? (st.rule === 'right' ? 'Test passed.' : 'Test passed, but this rule has a fault. Find a test that shows it.') : 'Test failed: this test found the fault.'] };
  } },
};
