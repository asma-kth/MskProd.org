// Checks the rules behind the interactive A Level figures. Every answer is worked out a second way here:
// by hand, by another method, by Node's own hashing or by a real database.
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import * as A from './models.js';

let seed = 11; const rnd = k => { seed = (seed * 48271) % 2147483647; return seed % k; }; // the same numbers every time
const range = k => [...Array(k).keys()], num = t => +t.replaceAll(',', '').replace('\u2212', '-');

export default function check(ok, read) {
  // ---- a pipeline: three stages, one instruction in each stage at a time. Counted cycle by cycle
  for (const count of [3, 4, 5]) for (const jump of [false, true]) for (const pipe of [false, true]) {
    const want = pipe ? 3 + (count - 1) + (jump ? 2 : 0) : 3 * count, q = A.pipeline({ count, pipe, jump }), t = read('pipe', { count, pipe, jump }).t;
    ok(q.cycles === want && t.includes(`${count} instructions take ${want} cycles`), 'pipeline: ' + t);
    const busy = {}; for (const r of q.rows) for (let i = 0; i < r.len; i++) { const k = `cycle ${r.at + i} stage ${i}`; ok(!busy[k], 'two instructions in one stage: ' + k); busy[k] = 1; }
    ok(q.rows.filter(r => !r.dead).length === count && q.rows.filter(r => r.dead).length === (pipe && jump ? 2 : 0), 'pipeline rows');
  }
  // ---- Amdahl's law: a job of 1,000 seconds, in order first and then shared out
  for (const share of [50, 75, 90, 95, 99]) for (let cores = 1; cores <= 1024; cores *= 2) {
    const time = 10 * (100 - share) + 10 * share / cores, x = 1000 / time, t = read('amdahl', { share, cores }).t, most = 100 / (100 - share);
    ok(Math.abs(A.speedup({ share, cores }) - x) < 1e-9 && x <= most, 'speed up for ' + cores); ok(t.includes(`never be more than ${most} times`), t);
    if (cores > 1) ok(Math.abs(num(/: ([\d.,]+) times faster/.exec(t)[1]) - x) <= (x < 10 ? .005001 : .05001), t);
  }
  // ---- paging: least recently used, kept as a plain list with the oldest first
  for (let run = 0; run < 200; run++) {
    const s = {}; read('paging', s); let ram = [1, 2, 3], vm = A.memory(), faults = 0;
    for (let i = 0; i < 25; i++) {
      const p = rnd(6) + 1, hit = ram.includes(p), gone = hit ? p : ram[0]; ram = [...ram.filter(x => x !== gone), p]; faults += !hit;
      const r = read('paging', { vm, open: p }); vm = r.s.vm;
      ok([...vm.ram].sort().join() === [...ram].sort().join() && vm.faults === faults && A.oldest(vm) === ram[0] && [...vm.ram, ...vm.disk].sort().join() === '1,2,3,4,5,6' && r.s.open === 0, 'paging after ' + p);
      ok(r.t.includes(`In RAM now: ${[...ram].sort().join(', ').replace(/, (\d)$/, ' and $1')}.`), r.t); ok(hit ? r.t.includes(`Page ${p} is already in RAM`) : r.t.includes(`page ${p} comes in, and page ${gone} makes room`), r.t);
    }
  }
  { let vm = A.memory(), t = ''; for (const p of [4, 1, 2, 3, 4]) { const r = read('paging', { vm, open: p }); vm = r.s.vm; t = r.t; } ok(vm.faults === 5 && t.includes('5 faults in a row') && t.includes('disk thrashing'), 'going round four pages: ' + t); }
  // ---- scheduling, worked out by hand: how long A, B, C and D wait
  const waits = {
    spread: { fcfs: [0, 4, 6, 5], sjf: [0, 5, 3, 5], srt: [7, 1, 0, 1], rr1: [6, 4, 1, 5], rr2: [6, 6, 2, 5] },
    together: { fcfs: [0, 5, 8, 9], sjf: [7, 1, 0, 4], srt: [7, 1, 0, 4], rr1: [7, 6, 2, 7], rr2: [7, 7, 4, 8] },
  };
  for (const start in waits) for (const how in waits[start]) {
    const q = A.schedule({ how, start }), w = waits[start][how], t = read('sched', { how, start }).t;
    ok(q.wait.join() === w.join(), `${how} ${start}: waits ${q.wait}`); ok(t.startsWith(`Waits: A ${w[0]}, B ${w[1]}, C ${w[2]}, D ${w[3]}. `), t); ok(num(/Average wait ([\d.]+)\./.exec(t)[1]) === w.reduce((a, b) => a + b) / 4, t);
    ok(q.line.length === 12 && A.JOBS[start].every((j, i) => q.line.filter(x => x === i).length === j[2] && q.line.indexOf(i) >= j[1]), 'every job gets its time');
    ok(q.first.every((f, i) => f === q.line.indexOf(i) - A.JOBS[start][i][1]), 'first turns');
  }
  // ---- compiling: 7 tokens, and the stage that notices each mistake
  ok(A.LINES.good.code.match(/"[^"]*"|\w+|[^\s\w]/g).length === 7, '7 tokens');
  for (const [line, at] of [['good', 0], ['symbol', 1], ['gap', 2], ['name', 2], ['type', 2]]) for (const stage of [1, 2, 3, 4]) {
    const t = read('compile', { line, stage }).t; ok(t.startsWith(A.LINES[line].code + ' ' + A.STAGES[stage - 1]) && A.LINES[line].at === at && t.includes('stops with an error') === (stage === at) && t.includes('never reached') === (!!at && stage > at), t);
    if (at) ok(A.LINES[line].code.includes(A.LINES[line].bad), 'the marked part is in the line');
  }
  // ---- addressing modes
  for (const op of [60, 61, 62, 63]) for (const x of [0, 1, 2]) for (const [mode, code, v] of [['immediate', `ADD #${op}`, op], ['direct', `ADD ${op}`, A.CELLS[op]], ['indirect', `ADD (${op})`, A.CELLS[A.CELLS[op]]], ['indexed', `ADD ${op},X`, A.CELLS[op + x]]]) {
    const t = read('address', { mode, op, x }).t; ok(v !== undefined && t.startsWith(`${code} gives 10 + ${v} = ${10 + v}.`), t); ok(t.includes({ immediate: 'no trip', direct: 'one trip', indirect: 'two trips', indexed: 'one trip' }[mode]), t);
  }
  // ---- SHA-256 against the one built into Node
  const real = t => createHash('sha256').update(t).digest('hex'), abc = 'abcdefghijklmnopqrstuvwxyz ABC £é😀0123456789.,!';
  for (const t of ['', 'abc', 'Pay Sam £10', 'a'.repeat(55), 'a'.repeat(56), 'a'.repeat(64), 'a'.repeat(200)]) ok(A.sha256(t) === real(t), 'SHA-256 of ' + t);
  for (let i = 0; i < 300; i++) { const c = [...abc], t = range(rnd(80)).map(() => c[rnd(c.length)]).join(''), u = t + 'x', a = real(t), b = real(u); ok(A.sha256(t) === a, 'SHA-256 of ' + t); const want = [...BigInt('0x' + a).toString(2).padStart(256, '0')].filter((v, k) => v !== BigInt('0x' + b).toString(2).padStart(256, '0')[k]).length; ok(A.changed(a, b) === want, 'bits that changed'); }
  { const s = { text: 'Pay Sam £10' }; ok(read('hash', s).t.includes('Change one letter')); const r = read('hash', { text: 'Pay Sam £11', last: 'Pay Sam £10' }); ok(r.t.includes(`${A.changed(real('Pay Sam £10'), real('Pay Sam £11'))} of the 256 bits`), r.t); }
  // ---- every query, against a real database
  const asked = []; for (const pick of ['all', 'two', 'one']) for (const where in A.WHERE) for (const order in A.ORDER) asked.push({ pick, where, order });
  const got = JSON.parse(execFileSync('python3', ['-c', 'import json,sqlite3,sys\nq=json.load(sys.stdin)\nd=sqlite3.connect(":memory:")\nd.execute("create table Students(Name text, Year int, Grade int)")\nd.executemany("insert into Students values(?,?,?)",q["rows"])\nprint(json.dumps([d.execute(s).fetchall() for s in q["sql"]]))'], { input: JSON.stringify({ rows: A.STUDENTS, sql: asked.map(q => A.query(q).sql.join(' ')) }) }));
  asked.forEach((st, i) => { const q = A.query(st), mine = q.rows.map(r => q.fields.map(f => A.STUDENTS[r][f])); ok(JSON.stringify(mine) === JSON.stringify(got[i]), q.sql.join(' ') + ' gives ' + JSON.stringify(mine)); ok(read('sql', st).t.startsWith(`${got[i].length} rows of 6, with ${{ all: 'every field', two: 'Name and Grade', one: 'Name' }[st.pick]}: ${got[i].map(r => r[0]).join(', ').replace(/, (\w+)$/, ' and $1')}.`), 'rows in words'); });
  ok(new Set(A.STUDENTS.map(r => r[2])).size === 6, 'no two students share a grade, so the order is never a matter of chance');
  // ---- PageRank: the ranks have to satisfy the formula
  for (let v = 0; v < 64; v++) {
    const st = Object.fromEntries(A.LINKS.map(([a, b], i) => [a + b, !!(v >> i & 1)])), r = A.ranks(st), on = A.LINKS.filter(([a, b]) => st[a + b]);
    for (const p of A.PAGES) { let sum = 0; for (const [a, b] of on) if (b === p) sum += r[a] / on.filter(l => l[0] === a).length; ok(Math.abs(r[p] - (.15 + .85 * sum)) < 1e-9, 'rank of ' + p); }
    const t = read('rank', st).t, top = Math.max(...A.PAGES.map(p => r[p])); if (on.length) { ok(t.includes(top.toFixed(2)), t); const m = /(\w) ranks first/.exec(t); ok(m ? r[m[1]] === top : /share first place/.test(t), t); }
  }
  // ---- floating point: every pattern, worked out from place values
  for (let v = 0; v < 1024; v++) {
    const bit = i => v >> (9 - i) & 1, st = { ...Object.fromEntries(range(6).map(i => ['m' + i, !!bit(i)])), ...Object.fromEntries(range(4).map(i => ['e' + i, !!bit(i + 6)])) };
    const man = [-1, .5, .25, .125, .0625, .03125].reduce((t, w, i) => t + w * bit(i), 0), exp = [-8, 4, 2, 1].reduce((t, w, i) => t + w * bit(i + 6), 0), want = man * 2 ** exp, q = A.float(st), t = read('float', st).t;
    ok(q.value === want && num(/= (\S+) /.exec(t)[1]) === want, `mantissa ${man}, exponent ${exp}: ${t}`);
    const [w, f = ''] = q.text.split('.'), b = [...w + f].map(Number); ok(b.reduce((s, x, i) => s + (i ? x : -x) * 2 ** (w.length - 1 - i), 0) === want, 'the moved digits still make ' + want + ': ' + q.text);
    ok(t.includes(man === 0 ? 'Zero' : bit(0) !== bit(1) ? 'Normalised' : 'Not normalised'), t); if (exp) ok(t.includes(`${Math.abs(exp)} place${Math.abs(exp) === 1 ? '' : 's'} ${exp > 0 ? 'right' : 'left'}`), t);
  }
  // ---- Karnaugh maps: the expression has to give the map back, and no smaller number of groups can do it
  const maps = [0, 65535, ...range(16).map(i => 1 << i), ...range(700).map(() => rnd(65536)), ...range(200).map(() => rnd(65536) | rnd(65536)), ...range(200).map(() => rnd(65536) & rnd(65536))];
  for (const map of maps) {
    const st = Object.fromEntries(range(16).map(i => ['k' + i, !!(map >> i & 1)])), g = A.simplest(A.cellsOn(st)), t = read('kmap', st).t, says = /Simplest form: (\S+(?: \+ \S+)*)/.exec(t)[1];
    for (let c = 0; c < 16; c++) { const val = { A: c >> 3 & 1, B: c >> 2 & 1, C: c >> 1 & 1, D: c & 1 }, out = says === '0' || says === '1' ? +says : +says.split(' + ').some(p => p.split('.').every(x => (x[1] ? 1 - val[x[0]] : val[x[0]]))); ok(out === (map >> c & 1), `map ${map}, cell ${c}: ${says}`); }
    const all = []; for (let mask = 0; mask < 16; mask++) for (let v = 0; v < 16; v++) if ((v & mask) === v) { const cells = range(16).filter(c => (c & mask) === v); if (cells.every(c => map >> c & 1)) all.push(cells.reduce((s, c) => s | 1 << c, 0)); }
    const big = all.filter(a => !all.some(b => b !== a && (a & b) === a)), cover = (left, k) => !left || (k > 0 && big.some(b => b & left & -left && cover(left & ~b, k - 1)));
    ok(!map || !cover(map, g.length - 1), `map ${map} needs fewer than ${g.length} groups`); const count = m => { let k = 0; for (; m; m &= m - 1) k++; return k; }, most = (left, k) => (!left ? 0 : !k ? -99 : Math.max(...big.filter(b => b & left & -left).map(b => count(b) + most(left & ~b, k - 1)))); ok(!map || g.reduce((s, q) => s + q.cells.length, 0) === most(map, g.length), `map ${map}: shorter terms are possible than ${says}`); ok(g.every(q => big.includes(q.cells.reduce((s, c) => s | 1 << c, 0))), 'every group is as big as it can be');
  }
  ok(A.GRAY.every((v, i, a) => { const x = v ^ a[(i + 1) % 4]; return x === 1 || x === 2; }), 'neighbours on the map differ by one bit');
  // ---- hash tables, with a plain array and a plain list of lists
  for (let run = 0; run < 400; run++) {
    const pool = [24, 67, 38, 47, 90, 14, 57, 81], keys = []; while (pool.length) keys.push(pool.splice(rnd(pool.length), 1)[0]); const used = keys.slice(0, 1 + rnd(8)), flat = Array(10).fill(null), lists = range(10).map(() => []);
    for (const k of used) { let i = k % 10; while (flat[i] !== null) i = i === 9 ? 0 : i + 1; flat[i] = k; lists[k % 10].push(k); }
    ok(A.hashed(used, 'probe').slots.map(s => s[0] ?? null).join() === flat.join() && A.hashed(used, 'chain').slots.map(String).join(';') === lists.map(String).join(';'), 'hash table of ' + used);
    const last = used[used.length - 1], one = read('hashtable', { keys: used, how: 'probe' }).t, two = read('hashtable', { keys: used, how: 'chain' }).t, load = used.length / 10;
    ok(one.includes(`${last} MOD 10 = ${last % 10}`) && one.includes(`goes in slot ${flat.indexOf(last)}.`) && one.includes('time to rehash') === load >= .7 && one.includes(`÷ 10 = ${load}`), one); ok(lists[last % 10].length > 1 ? two.includes(`joins ${lists[last % 10].slice(0, -1).join(', ').replace(/, (\d+)$/, ' and $1')} in a list`) : two.includes(`slot ${last % 10}.`), two);
  }
  { const r = read('hashtable', { how: 'probe', add: 24 }); ok(r.t.includes('24 is already in the table') && r.s.keys.length === 4 && r.s.add === 0, r.t); }
  // ---- a circular queue against a plain list
  for (let run = 0; run < 100; run++) {
    let st = {}, list = ['A', 'B', 'C'], next = 3, front = 2; read('queue', st); st = read('queue', st).s;
    for (let i = 0; i < 40; i++) {
      const act = rnd(2 + run % 2) ? 'in' : 'out', was = [...list], r = read('queue', { ...st, act }); st = r.s; const who = String.fromCharCode(65 + next % 26);
      if (act === 'in') { if (list.length === 6) ok(r.t.includes('isFull') && r.t.includes(who + ' cannot join'), r.t); else { list.push(who); next++; ok(r.t.includes(`${who} ${st.q.rear === 0 ? 'wraps round to' : 'goes in'} slot ${st.q.rear}.`), r.t); } }
      else if (!list.length) ok(r.t.includes('isEmpty'), r.t); else { const gone = list.shift(); front = (front + 1) % 6; ok(r.t.includes(`${gone} leaves`), r.t); }
      const q = st.q; ok(q.held === list.length && q.front === front && range(q.held).every(k => q.slot[(q.front + k) % 6] === list[k]) && q.slot.filter(Boolean).length === list.length && (!q.held || (q.front + q.held - 1) % 6 === q.rear), `queue ${was} then ${act}`);
      if (list.length) ok(r.t.includes(`Next to leave: ${list[0]}, from slot ${front}.`), r.t);
    }
  }
  // ---- moderating posts, counted one post at a time
  const posts = [A.SAFE, A.ABUSE].map(a => a.flatMap((v, i) => Array(v).fill(i * 10 + 5)));
  for (let limit = 10; limit <= 90; limit += 10) { const taken = posts[0].filter(s => s > limit).length, missed = posts[1].filter(s => s < limit).length, t = read('limit', { limit }).t; ok(t.startsWith(`${taken} harmless`) && t.includes(`and ${missed} abusive`), t); ok(taken + missed > 0, 'no limit is perfect'); }
  // ---- the alarm
  for (const load of [60, 80, 90, 100, 110, 120]) for (const heat of [40, 50, 60, 70, 75, 85, 95]) for (const join of ['OR', 'AND']) for (const sign of ['>=', '>']) {
    const on = Function(`return ${load} ${sign} 100 ${join === 'OR' ? '||' : '&&'} ${heat} ${sign} 75`)(), t = read('alarm', { load, heat, join, sign }).t;
    ok(t.includes(on ? 'the alarm sounds' : 'no alarm'), t); ok(t.includes('Wrong') === (on !== (load >= 100 || heat >= 75)), t);
  }
  // ---- factorial, by really calling it, on a stack with room for eight
  for (const base of ['<=', '==', 'none']) for (let num = 0; num <= 8; num++) {
    let deep = 0; const f = (k, d) => { if (d > 8) throw new RangeError(); deep = Math.max(deep, d); if (base === '<=' ? k <= 1 : base === '==' && k === 1) return 1; return k * f(k - 1, d + 1); };
    let v = null; try { v = f(num, 1); } catch (e) { /* the stack is full */ } const q = A.calls({ num, base }), t = read('factorial', { num, base }).t;
    ok(q.ok === (v !== null) && q.frames.length === deep, `factorial(${num}) with ${base}`); ok(v === null ? t.startsWith('Stack overflow') : t.startsWith(`factorial(${num}) = ${v.toLocaleString('en-GB')}`) && t.includes(`${deep} stack frame`), t);
  }
  // ---- how long each Big O takes at a billion steps a second
  for (const [i, k, t] of [[0, 1e6, '1 ns'], [1, 1000, '10 ns'], [2, 50, '50 ns'], [2, 1e6, '1 ms'], [3, 10, '33 ns'], [3, 1e6, '20 ms'], [4, 50, '2.5 µs'], [4, 1e6, '17 minutes'], [4, 1e5, '10 seconds'], [5, 10, '1 µs'], [5, 20, '1 ms'], [5, 30, '1.1 seconds'], [5, 40, '18 minutes'], [5, 50, '13 days'], [5, 100, 'never']]) ok(A.duration(A.seconds(i, k)) === t, `${A.ORDERS[i][0]} for ${k}: ${A.duration(A.seconds(i, k))}, not ${t}`);
  for (const [size, all] of [[50, ['5.6 ns', '50 ns', '282 ns', '2.5 µs', '13 days']], [10, ['3.3 ns', '10 ns', '33 ns', '100 ns', '1 µs']]]) { const t = read('growth', { size }).t; ok(t.startsWith(`n = ${size}: O(log n) takes ${all[0]}, O(n) ${all[1]}, O(n log n) ${all[2]} and O(n²) ${all[3]}.`) && t.endsWith(`O(2ⁿ) takes ${all[4]}.`), t); } ok(read('growth', { size: 1e6 }).t.includes('longer than the universe'), 'O(2ⁿ) for a million');
  ok(A.duration(31557600 * 2.5) === '2.5 years' && A.duration(3600) === '1 hour' && A.duration(59.7) === '1 minute' && A.duration(1) === '1 second', 'times in words');
  // ---- the sorts: comparisons from formulas, not from sorting
  for (const kind of ['random', 'nearly', 'reversed']) for (const pivot of ['middle', 'first']) {
    const r = A.race({ kind, pivot }), a = A.listOf(kind), k = a.length, by = Object.fromEntries(r.map(q => [q.name, q])), before = a.map((v, i) => a.slice(0, i).filter(x => x > v).length);
    ok([...a].sort((x, y) => x - y).join() === range(32).map(i => i + 1).join(), 'the list holds 1 to 32');
    for (const q of r) { const c = [...a]; let last = 0; for (const [at, i, v] of q.w) { c[i] = v; ok(at >= last && at <= q.count, 'the film runs forwards'); last = at; } ok(c.join() === range(32).map(i => i + 1).join(), `${q.name} sort ends in order`); }
    const passes = Math.min(k - 1, 1 + Math.max(...before)); ok(by.Bubble.count === range(passes).reduce((t, i) => t + k - 1 - i, 0), 'bubble sort comparisons');
    ok(by.Insertion.count === before.reduce((t, v) => t + v, 0) + a.filter((v, i) => i && before[i] < i).length, 'insertion sort comparisons');
    const merge = l => { if (l.length < 2) return [l, 0]; const m = l.length >> 1, [x, p] = merge(l.slice(0, l.length % 2 ? m + 1 : m)), [y, q] = merge(l.slice(l.length % 2 ? m + 1 : m)); return [[...x, ...y].sort((u, v) => u - v), p + q + (x[x.length - 1] < y[y.length - 1] ? x.length + y.filter(v => v < x[x.length - 1]).length : y.length + x.filter(v => v < y[y.length - 1]).length)]; }; ok(by.Merge.count === merge(a)[1], 'merge sort comparisons');
    if (pivot === 'first' && kind === 'reversed') ok(by.Quick.count === 496, 'the worst case for quicksort'); ok(by.Quick.count <= 496 && by.Quick.count >= 31 && by.Merge.count <= 129, 'sensible counts');
    const t = read('race', { kind, pivot }).t, best = [...r].sort((x, y) => x.count - y.count); ok(best[0].count < best[1].count && t.includes(`${best[0].name === 'Quick' ? 'Quicksort' : best[0].name + ' sort'} needs the fewest`) && r.every(q => t.includes(`${q.name.toLowerCase()} ${q.count}`)), t);
  }
  // ---- testing a rule, by running it
  const caught = { right: 0, edge: 0, other: 0 };
  for (const v of [61.1, 44, 180, 43.9, 180.1, 'fast']) for (const rule in A.RULES) {
    const want = typeof v === 'number' && v >= 44 && v <= 180, got = typeof v === 'number' && Function('time', 'return ' + A.RULES[rule].replace(' and ', ' && ').replace(' or ', ' || '))(v), t = read('trial', { v, rule }).t;
    ok(t.startsWith('valid = ' + A.RULES[rule]) && t.includes(`should be ${want ? 'accepted' : 'rejected'}, and it is ${got ? 'accepted' : 'rejected'}`) && t.includes(want === got ? 'Test passed' : 'Test failed'), t); caught[rule] += want !== got;
  }
  ok(!caught.right && caught.edge === 1 && caught.other === 2, 'each faulty rule can be caught: ' + JSON.stringify(caught));
}
