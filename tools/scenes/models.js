// The rules behind the interactive scenes, kept apart from the drawing so they can be tested.
// read(state) gives the words under the picture. tidy(state) keeps the state sensible.
const n = x => x.toLocaleString('en-GB'), s = (k, one, many) => n(k) + ' ' + (k === 1 ? one : many || one + 's');

export const cores = st => (st.split ? st.cores : 1);
export const byte = st => [128, 64, 32, 16, 8, 4, 2, 1].reduce((t, v) => t + (st['b' + v] ? v : 0), 0);
export const bin8 = v => v.toString(2).padStart(8, '0');
export const spaced = v => { const b = bin8(v); return b.slice(0, 4) + ' ' + b.slice(4); };

export const COLS = ['A', 'B', 'C'];
export function runs(st) {
  const out = []; for (let i = 0; i < 12; i++) { const c = st['c' + i]; if (out.length && out[out.length - 1][1] === c) out[out.length - 1][0]++; else out.push([1, c]); } return out;
}

export const DEVICES = [0, 1, 2, 3, 4];
export const mesh = (() => { const l = []; for (let i = 0; i < 5; i++) for (let j = i + 1; j < 5; j++) l.push([i, j]); return l; })();
export function online(st) { // which of the five computers can still reach another one
  if (st.net === 'star') { const up = DEVICES.map(i => !st.box && !st['cut' + i]); return up.filter(Boolean).length > 1 ? up : up.map(() => false); }
  // the biggest group of computers that are still joined counts as the network
  let best = new Set();
  for (const from of DEVICES) {
    const seen = new Set([from]), next = [from];
    while (next.length) { const a = next.pop(); for (const [i, j] of mesh) if ((i === a || j === a) && !broken(st, i, j)) { const b = i === a ? j : i; if (!seen.has(b)) { seen.add(b); next.push(b); } } }
    if (seen.size > best.size) best = seen;
  }
  return DEVICES.map(i => best.size > 1 && best.has(i));
}
export const broken = (st, i, j) => !!st['cut' + mesh.findIndex(q => q[0] === i && q[1] === j)] && st.net === 'mesh';

export const SETS = { lower: 26, both: 52, digits: 62, all: 94 };
export const GUESSES = 1e10; // a second, on a fast cracking computer
export const ways = st => Math.pow(SETS[st.set], st.len);
export function longTime(sec) {
  if (sec < 1) return 'less than a second';
  const u = [['second', 1], ['minute', 60], ['hour', 3600], ['day', 86400], ['year', 31557600]];
  let k = 0; while (k < 4 && sec >= u[k + 1][1]) k++;
  let v = sec / u[k][1];
  if (k < 4) return s(Math.round(v), u[k][0]);
  const big = [[1e12, ' trillion'], [1e9, ' billion'], [1e6, ' million'], [1e3, ' thousand']].find(b => v >= b[0]);
  if (v >= 1e15) return 'more than a thousand trillion years';
  return big ? n(Math.round(v / big[0])) + big[1] + ' years' : s(Math.round(v), 'year');
}

export const LIST = [3, 8, 12, 17, 21, 26, 30, 35, 41, 46, 52, 58, 63, 70, 77];
export function look(st) { // where the search has got to after st.looks looks
  const goal = LIST.indexOf(st.goal); let lo = 0, hi = LIST.length - 1, at = -1; const seen = [];
  for (let k = 0; k < st.looks; k++) {
    if (at === goal) break;
    if (st.how === 'binary') { if (at >= 0) { if (LIST[at] < st.goal) lo = at + 1; else hi = at - 1; } at = (lo + hi) >> 1; } else { at++; lo = at; }
    seen.push(at);
  }
  return { lo, hi, at, seen, found: at === goal && at >= 0 };
}

export const LO = 11, HI = 18;
export function judge(v) {
  if (typeof v === 'string') return { ok: false, kind: 'Erroneous', why: 'a word where a number should be' };
  const ok = v >= LO && v <= HI;
  if (v === LO || v === HI) return { ok, kind: 'Boundary', why: 'right on the edge, and allowed' };
  if (v === LO - 1 || v === HI + 1) return { ok, kind: 'Boundary', why: 'just past the edge, so not allowed' };
  if (ok) return { ok, kind: 'Normal', why: 'sensible, and inside the range' };
  return { ok, kind: 'Invalid', why: 'a number, but outside the range' };
}

export const logic = { AND: (a, b) => a && b, OR: (a, b) => a || b, NOT: a => !a };

export const MODELS = {
  cpu: { read(st) {
    const c = cores(st), hz = c * st.ghz;
    return { text: [`${s(c, 'core')} working × ${st.ghz} GHz = ${n(hz)} billion cycles a second in total.`,
      st.split || st.cores === 1 ? 'More cycles a second, so the job finishes sooner.' : `The software cannot share the work, so ${s(st.cores - 1, 'core')} ${st.cores === 2 ? 'does' : 'do'} nothing.`] };
  } },
  bits: { read(st) {
    const v = byte(st), on = [128, 64, 32, 16, 8, 4, 2, 1].filter(k => st['b' + k]);
    return { text: [`${spaced(v)} = ${on.length > 1 ? on.join(' + ') + ' = ' : ''}${v} in denary`, `${v.toString(16).toUpperCase().padStart(2, '0')} in hexadecimal`] };
  } },
  char: { tidy(st) { const c = [...String(st.ch)].pop() || 'A'; st.ch = c; }, read(st) {
    const v = st.ch.codePointAt(0);
    if (v > 127) return { text: [`${st.ch} is not in 7 bit ASCII, which only has codes 0 to 127.`, `Unicode has it: code ${n(v)}.`] };
    return { text: [`${v === 32 ? 'space' : st.ch} has the ASCII code ${v}.`, `In binary: ${v.toString(2).padStart(7, '0')}`] };
  } },
  image: { read(st) {
    const b = st.res * st.res * st.depth;
    return { text: [`${st.res} × ${st.res} pixels × ${s(st.depth, 'bit')} = ${n(b)} bits = ${n(b / 8)} bytes`, `${s(st.depth, 'bit')} for each pixel allows ${n(2 ** st.depth)} colours.`] };
  } },
  sound: { read(st) {
    return { text: [`${st.rate} samples × ${s(st.bits, 'bit')} = ${n(st.rate * st.bits)} bits`, `${s(st.bits, 'bit')} for each sample allows ${n(2 ** st.bits)} heights.`] };
  } },
  rle: { tidy(st) { for (let i = 0; i < 12; i++) st['c' + i] %= 3; }, read(st) {
    const r = runs(st), code = r.map(([k, c]) => k + COLS[c]).join(' '), len = r.reduce((t, [k]) => t + String(k).length + 1, 0);
    return { text: [`${code}`, len < 12 ? `${len} characters instead of 12, so the file is smaller.` : len === 12 ? '12 characters, the same as before, so nothing is saved.' : `${len} characters instead of 12, so the file got bigger. RLE needs long runs.`] };
  } },
  cables: { read(st) {
    const up = online(st).filter(Boolean).length;
    if (st.net === 'star') return { text: st.box ? ['The switch has failed, so every computer is offline.'] : [up === 5 ? 'All 5 computers are online.' : up ? `${up} computers are still online.` : 'No computer can reach another one.', up === 5 ? 'Cut a cable or break the switch.' : 'Each cut cable takes one computer offline.'] };
    return { text: [up === 5 ? 'All 5 computers are online.' : up ? `${up} computers are still joined together.` : 'No computer can reach another one.', mesh.some((q, i) => st['cut' + i]) && up === 5 ? 'Data takes another route round the cut.' : up === 5 ? 'Cut some cables and watch the route.' : 'It takes a lot of cuts to do that.'] };
  }, tidy(st) { if (st.last !== st.net) { if (st.last) { for (let i = 0; i < 10; i++) st['cut' + i] = false; st.box = false; } st.last = st.net; } } },
  password: { read(st) {
    const w = ways(st);
    return { text: [`${n(SETS[st.set])} possible characters, ${st.len} places: ${w < 1e15 ? n(w) : 'about 10 to the power of ' + Math.round(Math.log10(w))} passwords`, `Time to try them all at 10 billion a second: ${longTime(w / GUESSES)}.`] };
  } },
  search: { tidy(st) { const k = st.how + st.goal; if (st.last !== k) { if (st.last) st.looks = 0; st.last = k; } }, read(st) {
    const q = look(st);
    if (!st.looks) return { text: [`Find ${st.goal} in a sorted list of 15.`, st.how === 'binary' ? 'Binary search looks in the middle first.' : 'Linear search starts at the first item.'] };
    if (q.found) return { end: true, text: [`Found ${st.goal} after ${s(q.seen.length, 'look')}.`] };
    const v = LIST[q.at];
    return { text: [`Look ${q.seen.length}: ${v} is not ${st.goal}.`, st.how === 'binary' ? `${v} is too ${v < st.goal ? 'small, so ignore it and everything before it' : 'big, so ignore it and everything after it'}.` : 'Try the next one.'] };
  } },
  range: { read(st) { const j = judge(st.v); return { text: [`${j.kind} data: ${j.why}.`, j.ok ? 'Accepted.' : 'Rejected.'] }; } },
  gates: { read(st) {
    const q = logic[st.gate](st.A, st.B) ? 1 : 0, a = st.A ? 1 : 0, b = st.B ? 1 : 0;
    return { text: [st.gate === 'NOT' ? `NOT ${a} = ${q}` : `${a} ${st.gate} ${b} = ${q}`, { AND: 'AND needs both inputs to be 1.', OR: 'OR needs at least one input to be 1.', NOT: 'NOT swaps the input.' }[st.gate]] };
  } },
};
