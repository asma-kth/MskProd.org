// Checks the rules behind the interactive KS3 figures. Every answer is worked out a second way here:
// by hand, by another method or by running the lesson's own code in a real Python.
import { execFileSync } from 'node:child_process';
import * as K from './models.js';

const range = n => [...Array(n).keys()], bin8 = v => v.toString(2).padStart(8, '0'), plain = t => +t.replaceAll(',', '');
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

const PYTHON = String.raw`
import json, sys, io, os, tempfile, contextlib
from collections import Counter
d = json.load(sys.stdin); out = {}
def run(code, env=None):
    "what a program prints, and the error that stops it"
    box, err, env = io.StringIO(), '', {} if env is None else env
    try:
        with contextlib.redirect_stdout(box): exec(compile(code, 'lesson', 'exec'), env)
    except Exception as e: err = type(e).__name__ + ': ' + str(e)
    return {'out': box.getvalue().splitlines(), 'err': err}
out['errors'] = {k: [run('\n'.join(v['code'])), run('\n'.join(v['fixed']))] for k, v in d['errors'].items()}
out['types'] = {v: type(eval(v)).__name__ for v in d['types']}
def chain(*g): return '\n'.join('%s mark >= %d:\n    print("%s")' % ('elif' if i else 'if', v, w) for i, (v, w) in enumerate(g)) + '\nelse:\n    print("See your teacher")'
G = [(70, 'Excellent'), (50, 'Good'), (30, 'Keep working')]
out['grade'] = {o: [run(chain(*g), {'mark': m})['out'][0] for m in range(101)] for o, g in (('right', G), ('wrong', G[::-1]))}
out['ranges'] = {r: list(eval(r)) for r in d['ranges']}
S = 'scores = %r\n' % d['scores']
out['builtin'] = {f: run(S + ('average = sum(scores) / len(scores)\nprint(average)' if f == 'average' else 'print(%s(scores))' % f))['out'][0] for f in d['builtin']}
out['index'] = [run(S + 'print(scores[%d])' % i) for i in range(6)]
def stopped(text):
    "the number of the check that stops an age, or -1"
    if text == '': return 0
    try: age = int(text)
    except ValueError: return 1
    return -1 if 0 <= age <= 120 else 2
out['valid'] = {v: stopped('' if v == 'nothing' else v) for v in d['valid']}
out['loop'] = run('count = 1\nwhile count < 4:\n    print(count)\n    count = count + 1\nprint("stopped at", count)')['out']
out['area'] = {'%d,%d' % (w, h): run('def area_of_rectangle(width, height):\n    return width * height\n\nprint(area_of_rectangle(%d, %d))' % (w, h))['out'][0] for w in range(1, 11) for h in range(1, 6)}
out['ops'] = {}
for k, v in d['ops'].items():
    env = {'scores': list(d['start'])}; r = run(v['code'], env); out['ops'][k] = {**r, 'list': env['scores']}
out['grids'] = {g: [[run('print(grid[%d][%d])' % (r, c), {'grid': d['grids'][g]}) for c in range(4)] for r in range(4)] for g in d['grids']}
out['dict'] = {}
for k, v in d['dict'].items():
    env = {'student': {'name': 'Aisha', 'year': 9, 'score': 82}}; r = run('\n'.join(v['code']), env); out['dict'][k] = {**r, 'student': env['student']}
out['files'] = {}
for mode in d['modes']:
    path = os.path.join(tempfile.mkdtemp(), 'scores.txt')
    with open(path, 'w') as f: f.write('Aisha,82\nBen,64\n')
    with open(path, mode) as f: f.read() if mode == 'r' else f.write('Chloe,91\n')
    with open(path) as f: out['files'][mode] = f.read().splitlines()
def mark(text):
    try: m = int(text)
    except ValueError: return None
    return m if 0 <= m <= 100 else None
def grade_for(m): return 'Distinction' if m >= 70 else 'Pass' if m >= 50 else 'Fail'
out['marks'] = {t: None if mark(t) is None else [mark(t), grade_for(mark(t))] for t in d['marks']}
def teen(text, low):
    try: return low <= int(text) <= 19
    except ValueError: return False
out['ages'] = {v: [teen(v, 13), teen(v, 14)] for v in d['ages']}
out['even'] = {str(v): v % 2 == 0 for v in d['even']}
seen = {}
for line in d['read']:
    words = line.split()
    for a, b in zip(words, words[1:]): seen.setdefault(a, Counter())[b] += 1
def write(w, n):
    o = [w]
    for _ in range(n):
        if o[-1] not in seen: break
        o.append(seen[o[-1]].most_common(1)[0][0])
    return o
out['next'] = {w: [write(w, n) for n in range(6)] for w in ('Sydney', 'Paris', 'Canberra')}
def name(train, f):
    near = sorted((((t[1] - f[1]) / .22) ** 2 + ((t[2] - f[2]) / .24) ** 2, t[0]) for t in train)[:3]
    return Counter(k for _, k in near).most_common(1)[0][0]
F = d['fruit']
out['fruit'] = {str(n): [sum(name(F['apples'][:20 - n] + F['pears'][:n], f) == k for f in F[t]) for k, t in (('apple', 'testA'), ('pear', 'testP'))] for n in (2, 4, 6, 8, 10)}
def light(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; c = [v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
out['contrast'] = {a + b: (max(light(x), light(y)) + .05) / (min(light(x), light(y)) + .05) for a, x in d['inks'].items() for b, y in d['paper'].items()}
json.dump(out, sys.stdout)
`;

export default function check(ok, read) {
  const P = JSON.parse(execFileSync('python3', ['-c', PYTHON], {
    input: JSON.stringify({ errors: K.ERRORS, types: Object.keys(K.TYPES), ranges: Object.keys(K.RANGES), scores: K.SCORES, builtin: Object.keys(K.BUILTIN), valid: Object.keys(K.VALID), start: K.START, ops: K.LISTOPS, grids: K.GRIDS, dict: K.DICT, modes: Object.keys(K.MODES), marks: ['82', '64', '30', '150', 'abc', '0', '49', '50', '69', '70', '100', '101', ''], ages: Object.keys(K.AGES), even: [7, 12, 25, 30, 101], read: K.READ, fruit: K.FRUIT, inks: K.INKS, paper: K.PAPER }),
  }));

  // ---- figures with a right answer: what is right was decided by hand, and a wrong answer is never called right
  const ask = (model, item, key, answers, want) => {
    for (const v of Object.keys(want)) {
      const good = [].concat(want[v]), q = read(model, { [item]: v, last: v, [key]: '' }); ok(!/^(Yes|Not)\b/.test(q.t), `${model} ${v}: says nothing before an answer: ${q.t}`);
      for (const a of answers) { const t = read(model, { [item]: v, last: v, [key]: a }).t; ok(/^Yes\b/.test(t) === good.includes(a), `${model} ${v} ${a}: ${t}`); }
      const moved = read(model, { [item]: v, last: 'something else', [key]: answers[0] }); ok(moved.s[key] === '', `${model}: a new question clears the answer`);
    }
  };
  ask('sortjob', 'dev', 'job', ['Input', 'Process', 'Output', 'Storage'], { keyboard: 'Input', microphone: 'Input', CPU: 'Process', monitor: 'Output', speaker: 'Output', printer: 'Output', SSD: 'Storage', 'touch screen': ['Input', 'Output'] });
  ask('type', 'val', 'ty', ['int', 'float', 'str', 'bool'], P.types);
  ask('kshare', 'post', 'do', ['fine', 'private'], { school: 'private', dog: 'fine', quiz: 'private', book: 'fine', place: 'private', joke: 'fine', holiday: 'private' });
  ask('kdata', 'val', 'kind', ['normal', 'boundary', 'erroneous'], Object.fromEntries(Object.keys(K.TEST).map(v => [v, /"/.test(v) || +v < 0 || +v > 120 ? 'erroneous' : +v === 0 || +v === 120 ? 'boundary' : 'normal'])));
  ask('kwhich', 'job', 'loop', ['for', 'while'], { ten: 'for', valid: 'while', each: 'for', quit: 'while' });
  ask('kreq', 'req', 'do', ['test', 'vague'], { good: 'vague', taps: 'test', list: 'test', nice: 'vague', easy: 'vague', keep: 'test' });
  ask('klaw', 'story', 'a', ['dpa', 'cma', 'cdpa', 'foi'], { 1: 'cma', 2: 'dpa', 3: 'cdpa', 4: 'foi', 5: 'dpa', 6: 'cma', 7: 'cdpa', 8: 'foi' });
  ask('kthreat', 'story', 'a', ['worm', 'trojan', 'ransomware', 'spyware', 'brute', 'dos'], { 1: 'trojan', 2: 'worm', 3: 'ransomware', 4: 'dos', 5: 'brute', 6: 'spyware' });
  const best = { guess: ['strong', 'two'], stolen: ['two'], listen: ['crypt'], locked: ['backup'], hole: ['update'], pupil: ['access'] };
  for (const att in best) for (const def of ['strong', 'two', 'crypt', 'backup', 'update', 'access']) { const t = read('kdefend', { att, def }).t; ok(t.startsWith(def === best[att][0] ? 'Yes, this is the best choice.' : best[att].includes(def) ? 'Yes, this helps too.' : 'That does not help here.'), `defence ${att} ${def}: ${t}`); }
  for (const [act, yes] of Object.entries({ why: 1, match: 1, sell: 0, extra: 0, old: 0, fix: 1, open: 0 })) ok(read('kprotect', { act }).t.startsWith(`This ${yes ? 'follows' : 'breaks'} the rule`), 'data protection: ' + act);
  for (const [pic, yes] of Object.entries({ search: 0, cc: 1, nocc: 0, own: 1, quote: 1 })) ok(read('kcopy', { pic }).t.startsWith(yes ? 'Yes.' : 'No.'), 'copyright: ' + pic);
  // HTML: every tag that opens must close, and the last one opened closes first
  const proper = html => { const open = []; for (const [, end, tag] of html.matchAll(/<(\/?)([a-z0-9]+)[^>]*>/g)) { if (['img', 'br'].includes(tag)) { if (end) return false; } else if (!end) open.push(tag); else if (open.pop() !== tag) return false; } return !open.length; };
  for (const q in K.NEST) for (const say of ['right', 'wrong']) { const t = read('knest', { post: q, last: q, do: say }).t; ok(/^Yes\b/.test(t) === (say === 'right') === proper(K.NEST[q].code) || /^Yes\b/.test(t) === ((say === 'right') === proper(K.NEST[q].code)), `HTML ${q} ${say}: ${t}`); }
  for (const q in K.TAGS) ok(proper(K.TAGS[q][0].join('')), 'the HTML for ' + q);

  // ---- Scratch. Four blocks are followed with a compass, and only one program of the sixteen reaches the star
  let wins = 0;
  for (const v of range(16)) {
    const ops = range(4).map(i => (v >> i & 1 ? 'turn' : 'move')), go = { E: [1, 0], S: [0, 1], W: [-1, 0], N: [0, -1] }; let face = 'E', x = 0, z = 0; for (const o of ops) if (o === 'turn') face = { E: 'S', S: 'W', W: 'N', N: 'E' }[face]; else { x += go[face][0]; z += go[face][1]; }
    const t = read('path', { b1: ops[0], b2: ops[1], b3: ops[2], b4: ops[3] }).t, star = x === 2 && z === 1; wins += star; ok(star === t.startsWith('Pixel reaches the star'), ops + ': ' + t);
    if (!star) ok(t.startsWith(x || z ? `Pixel stops ${[x && `${Math.abs(x)} ${x > 0 ? 'right' : 'left'}`, z && `${Math.abs(z)} ${z > 0 ? 'down' : 'up'}`].filter(Boolean).join(' and ')} from` : 'Pixel is back at the start'), ops + ': ' + t);
  }
  ok(wins === 1, 'one program reaches the star');
  for (const score of range(21)) ok(read('fork', { score }).t.includes(score > 10 ? 'true, so Pixel says You win!' : 'false, so Pixel says Keep going.'), 'score ' + score);
  for (const sides of [3, 4, 5, 6, 8]) for (const turn of [120, 90, 72, 60, 45]) { // walk the shape: is it closed, and is any side drawn twice?
    const p = K.polygon(sides, turn).map(q => q.map(v => Math.round(v * 1e6) / 1e6 + 0).join()), lines = range(sides).map(i => p[i] + ' ' + p[i + 1]), t = read('shape', { sides, turn }).t;
    ok(t.includes(new Set(lines).size < sides ? 'goes over old lines' : p[sides] === p[0] ? 'is closed' : 'there is a gap'), `${sides} sides, ${turn}: ${t}`); ok(t.startsWith(`${sides} turns of ${turn} make ${range(sides).reduce(s => s + turn, 0)} degrees`), t);
  }
  { const s = {}; read('event', s); const a = read('event', { ...s, act: 'space' }); ok(a.s.did === 'space' && a.s.act === 0 && a.s.n === 1 && a.t.includes('space key'), 'an event starts its own script'); for (const act of ['flag', 'click', 'message']) read('event', { act }); }

  // ---- Python, run by Python
  for (const k in K.ERRORS) {
    const e = K.ERRORS[k], [bad, good] = P.errors[k], cut = ([l, a, b], code) => code[l].slice(a, b); ok(bad.err.startsWith(e.msg), `${k}: Python says ${bad.err}`); ok(same(good, { out: [e.out], err: '' }), `${k} mended: ${JSON.stringify(good)}`);
    ok(read('error', { err: k, fix: false }).t.startsWith(bad.err.split(':')[0] + '.'), k); ok(read('error', { err: k, fix: true }).t.startsWith('Fixed.'), k);
    const [red, green] = { syntax: ['', ':'], indent: ['print', '    '], name: ['scroe', 'score'], type: ['score', 'str(score)'], value: ['"twelve"', '"12"'] }[k]; ok(cut(e.bad, e.code) === red && cut(e.good, e.fixed) === green, k + ' marks the right letters');
  }
  for (const order of ['right', 'wrong']) for (const mark of range(101)) { const g = K.grade(mark, order), t = read('grade', { mark, order }).t; ok(g.word === P.grade[order][mark] && g.right === (P.grade[order][mark] === P.grade.right[mark]), `${mark} ${order}: ${g.word}`); ok(mark < 30 ? t.includes('no condition is true') : t.includes(`prints ${P.grade[order][mark]}.`), t); }
  for (const r in K.RANGES) { const t = read('krange', { r }).t; ok(same(K.rangeOf(K.RANGES[r]), P.ranges[r]) && t.startsWith(`i is ${P.ranges[r].join(', ')}.`) && t.includes(`runs ${P.ranges[r].length} times`) && !P.ranges[r].includes(K.RANGES[r][1]), r + ': ' + t); }
  for (const f in K.BUILTIN) ok(K.BUILTIN[f][0] === P.builtin[f] && read('kfunc', { fn: f }).t.includes(`The output is ${P.builtin[f]}.`), `${f}: ${P.builtin[f]}`);
  P.index.forEach((r, i) => ok(i > 4 ? r.err.startsWith('IndexError') && read('klist', { i }).t.includes('no index 5') : read('klist', { i }).t.startsWith(`scores[${i}] is ${r.out[0]}.`), 'index ' + i));
  for (const v in K.VALID) { const t = read('kvalid', { val: v }).t; ok(K.VALID[v] === P.valid[v] && (P.valid[v] < 0 ? t.includes('passes all three') && t.includes('on the edge') === (v === '120') : t.includes(`The ${['presence', 'type', 'range'][P.valid[v]]} check stops it`)), `validation of ${v}: ${t}`); }
  ok(same(P.loop, ['1', '2', '3', 'stopped at 4']) && read('kforever', { fix: true }).t.includes('4 is not less than 4') && read('kforever', { fix: false }).t.includes('infinite loop'), 'the loop that stops');
  for (const q in P.area) { const [w, h] = q.split(',').map(Number); ok(read('karea', { w, h }).t.endsWith(`= ${P.area[q]}.`), 'area ' + q); }
  for (const k in K.LISTOPS) { const o = K.LISTOPS[k], r = P.ops[k]; ok(!r.err && same(o.list, r.list) && (o.copy ? r.out[0] === `[${o.copy.join(', ')}]` : o.out ? r.out[0] === o.out : !r.out.length), `list ${k}: ${JSON.stringify(r)}`); read('kops', { op: k }); }
  for (const g in K.GRIDS) for (const r of range(4)) for (const c of range(4)) { const t = read('kboard', { g, r, c }).t, p = P.grids[g][r][c]; ok(p.err ? p.err.startsWith('IndexError') && t.startsWith('Python stops with an IndexError. There is no ' + (r >= K.GRIDS[g].length ? 'row ' + r : 'column ' + c)) : t.startsWith(`${g}[${r}][${c}] is "${p.out[0]}".`), t); }
  for (const k in K.DICT) { const o = K.DICT[k], r = P.dict[k]; ok(same(o.bad ? [r.err] : r.out, o.out), `dictionary ${k}: ${JSON.stringify(r)}`); read('kdict', { op: k }); }
  ok(P.dict.set.student.score === 90 && Object.keys(P.dict.set.student).length === 3 && P.dict.add.student.house === 'Blue' && Object.keys(P.dict.add.student).length === 4, 'changing and adding a pair');
  for (const m in K.MODES) { ok(same(K.MODES[m].now, P.files[m]), `file opened with ${m}: ${P.files[m]}`); read('kfile', { mode: m }); }
  for (const t in P.marks) { const w = P.marks[t]; if (!t) continue; const r = read('kmark', { typed: t }).t; ok(w ? r === `get_valid_mark returns ${w[0]}. grade_for then returns ${w[1]}.` : r.startsWith(`${t} is not a whole number from 0 to 100.`), `mark ${t}: ${r}`); }
  for (const v in P.ages) for (const bug of [false, true]) { const t = read('kage', { v, bug }).t, [want, late] = P.ages[v], got = bug ? late : want; ok(K.teen(v, bug) === got && (want === got ? t.includes('test passes') : t.includes('This test found the mistake')), `age ${v}: ${t}`); ok(t.includes(` is ${want ? (v === '13' || v === '19' ? 'boundary' : 'normal') : 'erroneous'} data`), t); }
  for (const v in P.even) ok(read('keven', { num: +v }).t.endsWith(P.even[v] ? 'the output is Even.' : 'the output is Odd.'), v);
  for (const first in P.next) P.next[first].forEach((w, n) => { const t = read('knext', { first, n }).t; ok(same(K.write(first, n), w), `${first} ${n}: ${w}`); if (n > 4) ok(t.startsWith(`“${w.join(' ')}.”`) && t.includes(K.READ.includes(w.join(' ')) ? 'It is true' : 'it is false'), t); });
  let was = -1; for (const n in P.fruit) { const t = read('kbias', { pears: +n }).t, [a, p] = P.fruit[n]; ok(t.startsWith(`It names ${a} of 10 apples and ${p} of 10 pears correctly.`), `fruit ${n}: ${t}`); ok(p >= was, 'more pears never make it worse at pears'); was = p; if (+n < 6) ok(p < 7 && a > p, 'few pears, bad at pears'); if (+n === 10) ok(p > 8 && a > 8, 'good at both'); }

  // ---- binary, hexadecimal and sizes
  for (const v of range(256)) {
    const st = {}; [128, 64, 32, 16, 8, 4, 2, 1].forEach((p, i) => { st['b' + p] = bin8(v)[i] === '1'; }); ok(K.bitsOf(st) === v, 'switches for ' + v);
    for (const goal of [45, 19, 100, 180, 255]) { const t = read('kbits', { ...st, goal }).t; ok(goal === v ? t.endsWith(`Yes. ${bin8(v)} is ${v}.`) : t.endsWith(goal > v ? `You need ${goal - v} more.` : `That is ${v - goal} too many.`), t); }
    const q = {}; bin8(v).split('').forEach((b, i) => { q['hl'[i >> 2] + (8 >> i % 4)] = b === '1'; }); const t = read('khex', q).t; ok(t.includes(`so ${bin8(v).slice(0, 4)} ${bin8(v).slice(4)} is ${v.toString(16).toUpperCase().padStart(2, '0')}.`) && t.endsWith(`= ${v}.`), t);
  }
  for (const num of [156, 77, 210, 45]) for (const at of range(9)) { const t = read('kfit', { num, at }).t, f = K.fit(num, at); ok(f.bits.join('') === bin8(num).slice(0, at) && f.left === num % (256 >> at), `${num} after ${at}: ${f.bits} ${f.left}`); if (at === 8) ok(t.endsWith(`${num} in binary is ${bin8(num)}.`), t); else if (at) ok(t.endsWith(`So far: ${bin8(num).slice(0, at)}.`), t); }
  for (const a of [false, true]) for (const b of [false, true]) for (const c of [false, true]) { const t = read('krule', { a, b, c }).t, s = +a + +b + +c; ok(t.includes(`= ${s}`) && (s > 1 ? t.includes(`write ${s % 2} and carry 1`) : t.endsWith(`Write ${s}.`)), t); }
  for (const sum in K.SUMS) { const [p, q] = K.SUMS[sum], all = bin8(p + q); ok(p + q < 256, 'the sum fits in 8 bits'); for (const done of range(9)) { const t = read('kadd', { sum, done }).t, low = (1 << done) - 1; if (!done) continue; ok(t.includes(`write ${all[8 - done]}`) && t.includes('and carry 1') === (p & low) + (q & low) > low, `${p} + ${q}, column ${done}: ${t}`); if (done === 8) ok(t.includes(`${all}, which is ${p + q}.`), t); } }
  for (const r of range(6)) for (const g of range(6)) for (const b of range(6)) ok(read('kpaint', { r: r * 51, g: g * 51, b: b * 51 }).t.includes(`The code ${[r, g, b].map(v => '0369CF'[v].repeat(2)).join('')} has`), 'colour');
  for (const [file, bytes] of Object.entries({ pic: 200000n, song: 5292000n, film: 4000000000n })) for (const unit of range(5)) { const by = 1000n ** BigInt(unit), rest = (bytes % by).toString().padStart(unit * 3, '0').replace(/0+$/, ''), want = (bytes / by).toLocaleString('en-GB') + (rest && unit ? '.' + rest : ''), t = read('kunit', { file, unit }).t; ok(t.startsWith(`${want} ${['bytes', 'KB', 'MB', 'GB', 'TB'][unit]}`), `${file} ${unit}: ${t}, not ${want}`); ok(t.includes(bytes >= by * 1000n ? 'Divide by 1000 again' : bytes >= by ? 'easiest' : 'Too far'), t); }
  for (const ch of ['A', 'a', '7', ' ', '~', 'é', '£', '€', 'क', '😀']) { const t = read('kchar', { ch }).t, k = Buffer.from(ch).length; ok(t.includes(`the number ${ch.codePointAt(0).toLocaleString('en-GB')}.`) && t.includes(`stored in ${k} byte`), t); } ok(read('kchar', { ch: 'ab' }).s.ch === 'b' && read('kchar', { ch: '' }).s.ch === 'A', 'the last character typed counts');
  const sized = t => { const m = / to get ([\d,]+) bytes, which is ([\d,.]+) (KB|MB)\.$/.exec(t); return m && plain(m[2]) * { KB: 1e3, MB: 1e6 }[m[3]] === plain(m[1]) ? plain(m[1]) : t; };
  for (const w of [250, 500, 1000]) for (const d of [1, 8, 24]) { const t = read('kpic', { w, d }).t, h = { 250: 200, 500: 400, 1000: 800 }[w]; ok(t.startsWith(`${w} × ${h} × ${d} = ${(w * h * d).toLocaleString('en-GB')} bits`) && sized(t) === w * h * d / 8, t); }
  for (const rate of [8000, 22050, 44100]) for (const d of [8, 16]) for (const s of [10, 30, 60]) { const t = read('kclip', { rate, d, s }).t; ok(t.includes(`= ${(rate * d * s).toLocaleString('en-GB')} bits`) && sized(t) === rate * (d / 8) * s, t); }
  for (const res of [8, 16, 32]) for (const depth of [1, 2, 4, 24]) { const t = read('kimage', { res, depth }).t; ok(t.includes(`${(res * res).toLocaleString('en-GB')} pixels`) && t.includes(depth === 24 ? 'over 16 million colours' : `with ${1 << depth} colours`) && t.endsWith(`stores ${(res * res * depth).toLocaleString('en-GB')} bits.`), t); }
  ok(K.FACE.length === 64 && /^[0-3]+$/.test(K.FACE) && [6, 7, 9, 10].every(w => read('kmeta', { w }).t.includes('wrong place')) && read('kmeta', { w: 8 }).t.includes('right place'), 'the picture is 8 wide');

  // ---- spreadsheets
  ok(same(Object.values(K.CELLS).map(c => c[0]), ['42', 'A1', '7', '14']), 'what a cell shows');
  for (const p of [45, 50, 60, 80, 100]) ok(p === 45 ? read('kref', { p }).t.startsWith('Both show £9.') : read('kref', { p }).t.includes(`shows £${p / 5}.`), 'tax on ' + p);
  const M = K.MARKS, total = M.reduce((a, b) => a + b); ok(same(Object.entries(K.RANGE).map(([f, r]) => [f, r[0]]), [['SUM', total], ['AVERAGE', total / M.length], ['MAX', [...M].sort((a, b) => b - a)[0]], ['MIN', [...M].sort((a, b) => a - b)[0]], ['COUNT', M.length], ['COUNTIF', M.filter(v => v > 50).length]]), 'functions on B2:B6'); for (const f in K.RANGE) { ok(K.RANGE[f][1].startsWith(`=${f}(B2:B6`), f); read('ksum', { f }); }
  for (const m of [30, 49, 50, 65, 69, 70, 90]) for (const how of ['one', 'two']) { const r = how === 'two' && m >= 70 ? 'Merit' : m >= 50 ? 'Pass' : 'Fail'; ok(read('kif', { m, how }).t.endsWith(`The cell shows ${r}.`), `${m} ${how}`); }
  for (const c of K.MIXED) { const col = { B: 1, C: 2, D: 3, E: 4 }[c[0]], row = { 2: 1, 3: 2, 4: 3, 5: 4 }[c[1]]; ok(read('kmixed', { c }).t.startsWith(`${c} holds =$A${c[1]}*${c[0]}$1, which is ${row} × ${col} = ${row * col}.`), read('kmixed', { c }).t); }
  for (const n of [10, 20, 30, 40]) for (const p of [10, 12, 14, 16, 18]) { const left = n * (p - 6) - 240, t = read('kmodel', { n, p }).t; ok(t.includes(left > 0 ? `£${left} left over` : left ? `£${-left} short` : 'pays for itself'), `${n} at ${p}: ${t}`); }

  // ---- the rest
  for (const v of range(64)) { const st = Object.fromEntries(['rooms', 'corridor', 'exits', 'colours', 'sockets', 'boards'].map((q, i) => [q, !!(v >> i & 1)])), t = read('kfire', st).t; ok(t.startsWith('That is abstraction') === (v === 7), `map ${v}: ${t}`); if ((v & 7) === 7 && v > 7) { const k = [8, 16, 32].filter(b => v & b).length; ok(t.startsWith(k === 1 ? 'There is still 1 thing' : `There are still ${k} things`), t); } }
  { const seen = new Map(), go = s => { const k = [s.a, s.b, s.c, s.d]; if (seen.has(k.join())) return; seen.set(k.join(), k); const t = read('korder', { ...s }).t, first = k.findIndex((q, i) => q !== i); ok(first < 0 ? t.startsWith('The order is right') : t.startsWith(`Step ${first + 1} is in the wrong place.`) && t.includes(K.TOAST[first][1]), `${k}: ${t}`); for (const swap of [1, 2, 3]) go(read('korder', { ...s, swap }).s); }; go(read('korder', {}).s); ok(seen.size === 24, 'the steps can be put in any order: ' + seen.size); }
  for (const q of ['none', 'cable', 'switch']) for (const k of range(6)) read('kstar', { n: k + 3, cut: q });
  for (const far of range(4)) for (const wall of [false, true]) { const bars = (f, w) => K.signal({ link: 'air', far: f, wall: w }).bars; ok((!far || bars(far, wall) < bars(far - 1, wall) || !bars(far, wall)) && bars(far, true) <= bars(far, false) && K.signal({ link: 'wired', far, wall }).bars === 4, 'signal'); }
  for (const q in P.contrast) { const b = Object.keys(K.PAPER).find(n => q.endsWith(n)), t = q.slice(0, -b.length), says = read('kcontrast', { t, b }).t, r = P.contrast[q]; ok(says.startsWith(`The contrast is ${Math.floor(r * 10) / 10} to 1.`) && says.includes(r < 1.05 ? 'invisible' : r >= 4.5 ? 'at least 4.5' : 'under 4.5'), `${q} ${r}: ${says}`); }
  for (const site in K.SITE) { const far = { Home: 0 }; for (let i = 0; i < 9; i++) for (const [a, b] of K.SITE[site]) if (a in far && !(b in far)) far[b] = far[a] + 1; for (const page of ['News', 'Sport', 'Clubs', 'Trips', 'Football', 'Coding']) ok(read('kclicks', { site, page }).t.startsWith(`${page} is ${far[page]} click${far[page] > 1 ? 's' : ''} from the home page.`), site + ' ' + page); if (site === 'tree') ok(Math.max(...Object.values(far)) === 2, 'two clicks at most'); }
  for (const y of [2, 3, 4, 6]) ok(read('kwaste', { y }).t.includes(`you use ${range(12).filter(i => i % y === 0).length} phones in 12 years`), 'phones');
  for (const [model, keys, line] of [['ktrack', ['search', 'watch', 'walk', 'chat', 'shop'], k => (k ? `knows ${k} thing` : 'The profile is empty')], ['kcss', ['bg', 'col', 'mid', 'hi'], k => (k ? `${k} CSS rule` : 'With no CSS')], ['kaccess', ['big', 'bold', 'text', 'label', 'turn'], k => `${k} of 5 changes made`], ['kfour', K.FOUR, k => `${k} of 4 questions answered`]]) for (const v of range(1 << keys.length)) { const t = read(model, Object.fromEntries(keys.map((q, i) => [q, !!(v >> i & 1)]))).t; ok(t.includes(line(range(keys.length).filter(i => v >> i & 1).length)), `${model} ${v}: ${t}`); }
  for (const claim of ['shark', 'library']) for (const v of range(32)) { const t = read('kclaim', { claim, ...Object.fromEntries(['who', 'else', 'when', 'proof', 'feel'].map((q, i) => [q, !!(v >> i & 1)])) }).t; ok(v === 31 ? t.endsWith(claim === 'shark' ? 'so do not share it.' : 'so you can trust it.') : !/share it|trust it/.test(t), `${claim} ${v}: ${t}`); }
  let time = 0; for (let len = 4; len <= 14; len++) { const t = read('kpass', { len, set: 'lower' }).t, sec = 26 ** len; ok(sec > time, 'longer is stronger'); time = sec; if (len < 8) ok(t.includes('far too weak'), t); if (len === 14) ok(t.includes('Strong'), t); }
  // ---- 3D: the faces named on the slider, the key frames and the render farm
  ok(same(K.LEVELS.map(K.faces), [...K.LEVELS.map(K.faces)].sort((a, b) => a - b)), 'more corners, more faces');
  for (const ease of [false, true]) { const way = range(48).map(i => K.between(i + 1, ease)); ok(Math.abs(way[0]) < 1e-9 && Math.abs(way[47] - 1) < 1e-9 && way.every((v, i) => !i || v > way[i - 1]), 'from the first key frame to the last'); ok(ease ? way[1] < 1 / 47 / 4 : Math.abs(way[1] - 1 / 47) < 1e-9, 'easing starts gradually'); }
  for (const n of [1, 10, 30, 120, 720]) { const t = read('kfarm', { n }).t, h = 24 * 60 * 30 / 60 / n, m = /need(?:s)? ([\d.]+) (day|hour)/.exec(t); ok(m && +m[1] * (m[2] === 'day' ? 24 : 1) === h, `${n} computers: ${t}`); }
}
