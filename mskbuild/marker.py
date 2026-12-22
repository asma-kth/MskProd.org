"""The written answer marker in Python.

The browser marks every written answer with the marker in static/js/quiz.js
(PART 2 explains its rules). This module is the same marker, function for
function, so that the build can prove every question before it is published:
the model answer earns full marks, and copying the question, a blank answer
or "I don't know" earns nothing. tools/check_marking.mjs runs both markers on
thousands of answers and fails if they ever disagree.

hits(text, points, prompt, texts) gives the mark points an answer earns, where
points is each point's list of phrasings, prompt is the question as the
student reads it and texts are the mark scheme lines.
"""
import re
from functools import lru_cache

SYNONYMS = {
    "cpu": ["processor", "central processing unit"],
    "processor": ["cpu", "central processing unit"],
    "ram": ["main memory", "primary memory", "random access memory"],
    "rom": ["read only memory"],
    "hdd": ["hard disk", "hard disk drive", "magnetic hard drive"],
    "ssd": ["solid state drive", "solid state"],
    "os": ["operating system"],
    "gui": ["graphical user interface"],
    "url": ["web address"],
    "ip": ["internet protocol"],
    "lan": ["local area network"],
    "wan": ["wide area network"],
    "isp": ["internet service provider"],
    "alu": ["arithmetic logic unit"],
    "cu": ["control unit"],
    "mar": ["memory address register"],
    "mdr": ["memory data register"],
    "pc": ["program counter"],
    "dbms": ["database management system"],
    "sql": ["structured query language"],
    "ide": ["integrated development environment"],
    "nea": ["non exam assessment", "coursework"],
    "loop": ["iteration", "repeat", "repetition"],
    "iteration": ["loop", "repeat", "repetition"],
    "selection": ["if statement", "condition", "conditional"],
    "quicker": ["faster", "quick", "fast", "speed"],
    "faster": ["quicker", "quick", "fast", "speed"],
}


def _words(text):
    return set(text.split(" "))


NEGATORS = _words("not no never cant dont doesnt didnt isnt arent wasnt werent wont wouldnt shouldnt couldnt "
                  "mustnt hasnt havent hadnt without neither nor none nothing non")
CLAUSE = _words("and but however although though whereas while whilst because so which instead rather unlike")
LISTWORD = _words("or also plus then another other firstly secondly thirdly finally second third")
FILLER = _words("i im ive id do dont did didnt not know no idea sure unsure idk dunno pass sorry cant cannot "
                "remember forgot forget um umm erm er uh hmm maybe skip the an a answer is it this that have has havent clue "
                "honestly really just guess yes yeah nope any question of to what how why me my am was learn learnt learned "
                "understand get ok okay help unknown n na x")
STOP = _words("the a an of to in on at by for with from and or is are was were be been it its this that these "
              "those as which what why how when where who does do can could will would should may might your you their they "
              "them there has have had each any all some one two three if then than so into onto about such use used using "
              "therefore thus hence")
NUMBER_WORDS = {
    "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
    "ten": "10", "eleven": "11", "twelve": "12", "thirteen": "13", "fourteen": "14", "fifteen": "15", "sixteen": "16",
    "seventeen": "17", "eighteen": "18", "nineteen": "19", "twenty": "20", "thirty": "30", "forty": "40", "fifty": "50",
    "sixty": "60", "seventy": "70", "eighty": "80", "ninety": "90", "hundred": "100", "thousand": "1000",
}
STRUCTURED = re.compile(r"^(pair|all|seq):")
TOKEN = re.compile(r"[0-9]+(?:\.[0-9]+)?|[a-z][a-z0-9]*(?:'[a-z]+)?|==|!=|<=|>=|//|\*\*|->|<>|[+\-*/%^=<>]|[.!?;\n]|[,:()\[\]{}\"]")
ENDS = _words(". ! ? ;")
SPAN = 5
MAX_OCCURRENCES = 8
MAX_STEPS = 20000
DIFFERENT = re.compile(r"\b(second|third|fourth|another|different|other|further|additional|distinct)\b", re.I | re.A)


def _undouble(b):
    return b[:-1] if re.search(r"(bb|gg|mm|nn|pp|rr|tt)$", b) else b


def _number(w):
    # 4,000 is joined before this, and 1.50 is 1.5. Leading zeros stay, because
    # 00101100 is an 8 bit pattern and a phone number keeps its first 0.
    parts = w.split(".")
    frac = re.sub(r"0+$", "", parts[1]) if len(parts) > 1 else ""
    return parts[0] + "." + frac if frac else parts[0]


# American spellings read as British, so "color" meets "colour", "analyze"
# meets "analyse" and "fiber" meets "fibre". static/js/quiz.js has the same
# list. Both the answer and the mark scheme pass through it.
SPELL_WORDS = {
    "gray": "grey", "grays": "greys", "judgment": "judgement", "judgments": "judgements",
    "acknowledgment": "acknowledgement", "artifact": "artefact", "artifacts": "artefacts", "enroll": "enrol",
    "enrolls": "enrols", "enrollment": "enrolment", "fulfill": "fulfil", "fulfills": "fulfils",
    "fulfillment": "fulfilment", "installment": "instalment", "skillful": "skilful", "cypher": "cipher",
    "cyphers": "ciphers", "programme": "program", "programmes": "programs", "practise": "practice",
    "practised": "practiced", "practising": "practicing", "practises": "practices", "aging": "ageing",
    "mold": "mould", "molds": "moulds", "meter": "metre", "meters": "metres", "maneuver": "manoeuvre",
    "skeptical": "sceptical",
}
SPELL = [
    (re.compile(r"^(.{2,})iz(e|es|ed|ing|er|ers|ation|ations|able)$"), lambda m: m.group(1) + "is" + m.group(2)),
    (re.compile(r"^(.{2,})yz(e|es|ed|ing|er|ers)$"), lambda m: m.group(1) + "ys" + m.group(2)),
    (re.compile(r"^(colo|behavio|favo|hono|labo|neighbo|flavo|humo|rumo|harbo|armo|vapo|endeavo|odo|vigo|rigo|savo)"
                r"r(s|ed|ing|ful|ite|ites|able|al|ist|ists|hood|hoods|less)?$"),
     lambda m: m.group(1) + "ur" + (m.group(2) or "")),
    (re.compile(r"^(cent|fib|lit|theat|calib|spect|somb|meag|sab|lust)er(s|ed|ing)?$"),
     lambda m: m.group(1) + {"s": "res", "ed": "red", "ing": "ring"}.get(m.group(2) or "", "re")),
    (re.compile(r"^(licen|defen|offen|preten)s(e|es|ed|ing)$"), lambda m: m.group(1) + "c" + m.group(2)),
    (re.compile(r"^(analo|catalo|dialo|monolo|epilo)g(s)?$"), lambda m: m.group(1) + "gue" + (m.group(2) or "")),
    (re.compile(r"^(trave|mode|labe|cance|signa|leve|tota|fue|channe|tunne|marsha|dia|equa|pane|jewe|counse|quarre)"
                r"l(ed|ing|er|ers)$"), lambda m: m.group(1) + "ll" + m.group(2)),
]


def spell(w):
    if w in SPELL_WORDS:
        return SPELL_WORDS[w]
    for rx, fn in SPELL:
        m = rx.match(w)
        if m:
            return fn(m)
    return w


@lru_cache(maxsize=65536)
def canon(w):
    """A word's base form, so that plurals and common endings meet."""
    if re.match(r"[0-9]", w):
        return _number(w)
    if w in NUMBER_WORDS:
        return NUMBER_WORDS[w]
    if not re.match(r"[a-z]", w):
        return w
    w = spell(re.sub(r"'s$", "", w))
    if w.replace("'", "") in NEGATORS or len(w) <= 3:
        return w
    b = w
    if b.endswith("ies") and len(b) > 4:
        b = b[:-3] + "y"
    elif b.endswith("ied") and len(b) > 4:
        b = b[:-3] + "y"
    elif re.search(r"(ss|x|z|ch|sh)es$", b):
        b = b[:-2]
    elif b.endswith("s") and not re.search(r"(ss|us|is)$", b):
        b = b[:-1]
    elif b.endswith("ing") and len(b) > 5:
        b = _undouble(b[:-3])
    elif b.endswith("ed") and len(b) > 4:
        b = _undouble(b[:-2])
    # minimisation meets minimise, validation validate, reliability reliable
    if re.search(r"i[sz]ation$", b) and len(b) > 8:
        b = b[:-5]
    elif b.endswith("ation") and len(b) > 7:
        b = b[:-3]
    elif re.search(r"[ai]bility$", b):
        b = b[:-5] + "le"
    if b.endswith("e") and len(b) > 3:
        b = b[:-1]
    return b


class Tok:
    __slots__ = ("raw", "n", "c", "neg", "num", "op", "sen", "seg", "cl", "co")

    def __init__(self, raw, n, c, sen, seg, cl, co):
        self.raw, self.n, self.c = raw, n, c
        self.neg = n in NEGATORS
        self.num = bool(re.match(r"[0-9]", c))
        self.op = not re.match(r"[a-z0-9]", raw)
        self.sen, self.seg, self.cl, self.co = sen, seg, cl, co


def _full_stop(m):
    s, i = m.string, m.start()
    c = s[i + 1:i + 2]
    return " . " if c in ("", " ", "\n") else " "


def tokens(text):
    """An answer as a list of words, numbers and operators."""
    return list(_tokens(str(text or "")))


@lru_cache(maxsize=8192)
def _tokens(text):
    """The work of tokens(), remembered: every answer to a question meets the
    same phrasings. Nothing changes a Tok once it is made."""
    s = text.lower()
    s = re.sub(r"\r\n?", "\n", s)
    s = re.sub("[\t\f\v\u00a0\u2000-\u200b\u202f\u205f\u3000]", " ", s)
    s = re.sub("[\u2018\u2019`]", "'", s)
    s = re.sub("[\u201c\u201d]", '"', s)
    s = s.replace("\u00d7", " * ").replace("\u00f7", " / ").replace("\u2260", " != ")
    s = s.replace("\u2264", " <= ").replace("\u2265", " >= ").replace("\u2212", "-")
    s = re.sub("[\u2013\u2014]", " , ", s)
    s = s.replace("\u00ac", " not ").replace("\u2227", " and ").replace("\u2228", " or ").replace("\u2295", " xor ")
    # powers and Big O, however they are typed: n squared, O(n log n), n factorial
    s = s.replace("\u00b2", " squared ").replace("\u00b3", " cubed ").replace("\u207f", "^n")
    s = re.sub(r"\bn ?\^ ?2\b", "n squared", s, flags=re.A)
    s = re.sub(r"\bo ?\( ?n2 ?\)", "o(n squared)", s, flags=re.A)
    s = re.sub(r"\bn!(?!=)", "n factorial", s, flags=re.A)
    s = re.sub(r"\bnlog", "n log", s, flags=re.A)
    s = re.sub(r"\blogn\b", "log n", s, flags=re.A)
    s = re.sub(r"\bper ?cent\b", " % ", s, flags=re.A)
    s = s.replace("_", " ")
    s = re.sub(r"([0-9]),(?=[0-9]{3}(?![0-9]))", r"\1", s)
    s = re.sub(r"([0-9])x(?=[0-9])", r"\1 x ", s)
    s = re.sub(r"([a-z0-9])-(?=[a-z])", r"\1 ", s)
    # one spelling for words written joined, dashed or apart: e-waste, Wi-Fi, pseudo-code
    s = re.sub(r"\be ?waste\b", "electronic waste", s, flags=re.A)
    s = re.sub(r"\b(wi|pseudo) (fi|code)\b", r"\1\2", s, flags=re.A)
    s = re.sub(r"\be (books?|learning)\b", r"e\1", s, flags=re.A)
    s = re.sub(r"\b(co|pre|auto|under|look) (processor|empt|complet|represented|alike)", r"\1\2", s, flags=re.A)
    s = re.sub(r"\bre (run|runs|running|save|saving|read|create|created|creates|use|uses|used|test|testing|tests|insert|process|processing|enter|"
               r"identif[a-z]*)\b", r"re\1", s, flags=re.A)
    s = re.sub(r"\.(?![0-9])", _full_stop, s)
    out, sen, seg, cl, co = [], 0, 0, 0, 0
    for m in TOKEN.finditer(s):
        t = m.group(0)
        if t in ENDS or t == "\n":
            sen += 1
            seg += 1
            cl += 1
            continue
        # Brackets also stay as tokens, because grouping carries meaning: a or (b and c).
        if re.match(r"^[,:()\[\]{}\"]$", t):
            seg += 1
            cl += 1
            if t == ":":
                co += 1
            if t not in ("(", ")"):
                continue
        if t in CLAUSE:
            seg += 1
            cl += 1
        elif t in LISTWORD:
            seg += 1
        n = t.replace("'", "")
        if n == "cannot":
            n = "cant"
        out.append(Tok(t, n, canon(t), sen, seg, cl, co))
    # x beside a number multiplies ("24 x 2000", "x 3000"), as do times and by
    # between two numbers ("2000 by 1500").
    for i, tk in enumerate(out):
        before = out[i - 1] if i > 0 else None
        after = out[i + 1] if i + 1 < len(out) else None
        nb = before is not None and before.num and before.seg == tk.seg
        na = after is not None and after.num and after.seg == tk.seg
        x = (tk.n == "x" and (nb or na) and (nb or before is None or before.seg != tk.seg)
             and (na or after is None or after.seg != tk.seg))
        if x or (tk.n in ("times", "by") and nb and na):
            tk.c = "*"
            tk.op = True
    return tuple(out)


def _same(a, p):
    if a.neg or p.neg:
        return a.neg and p.neg
    # "the" in a phrasing also finds "a" and "an": "into the function" finds "into a function"
    return a.c == p.c or (p.c == "the" and a.c in ("a", "an"))


def _non_answer(A):
    return all(t.op or t.n in FILLER for t in A)


class Occ:
    __slots__ = ("pos", "s", "e", "seg", "v")

    def __init__(self, A, pos):
        self.pos = sorted(pos)
        self.s, self.e = self.pos[0], self.pos[-1]
        self.seg = A[self.pos[0]].seg
        self.v = " ".join(A[i].c for i in self.pos)


def _found(A, P):
    out, n = [], len(P)
    if not n:
        return out
    numeric = any(p.num or p.op for p in P)

    def breaks(pos):
        # a phrasing with a number keeps its breaks: "pass 2: 4, 6, 8" does not hold "2 4 6 8"
        return all(A[pos[j]].co - A[pos[0]].co == P[j].co - P[0].co for j in range(1, len(pos)))

    for i in range(len(A) - n + 1):
        if all(_same(A[i + k], P[k]) for k in range(n)):
            run = list(range(i, i + n))
            if not numeric or breaks(run):
                out.append(Occ(A, run))
    if n == 1 or out:
        return out
    if numeric:
        # in order, with at most two little words between ("output is 6")
        for i in range(len(A)):
            if not _same(A[i], P[0]):
                continue
            seq, at2 = [i], i
            for k in range(1, n):
                y = at2 + 1
                while (y < len(A) and y <= at2 + 3 and A[y].sen == A[i].sen and not _same(A[y], P[k])
                       and not A[y].num and not A[y].op and A[y].n in STOP):
                    y += 1
                if y < len(A) and y <= at2 + 3 and A[y].sen == A[i].sen and _same(A[y], P[k]):
                    seq.append(y)
                    at2 = y
                else:
                    break
            if len(seq) == n and breaks(seq):
                out.append(Occ(A, seq))
        return out
    ordered = any(p.neg for p in P)
    for i in range(len(A)):
        if ordered:
            if not _same(A[i], P[0]):
                continue
        elif not any(_same(A[i], p) for p in P):
            continue
        used, ok, last = [], True, i - 1
        for k in range(n):
            at = -1
            x = last + 1 if ordered else i
            while x < len(A) and x < i + n + SPAN and A[x].sen == A[i].sen:
                if x not in used and _same(A[x], P[k]):
                    at = x
                    break
                x += 1
            if at < 0:
                ok = False
                break
            used.append(at)
            last = at
        if ok:
            out.append(Occ(A, used))
    return out


def _affirms(A, k):
    return k + 1 < len(A) and A[k + 1].n in ("only", "just")


def _denied(A, o):
    for k in range(o.s + 1, o.e):
        if A[k].neg and k not in o.pos and not _affirms(A, k):
            return True
    content = 0
    k = o.s - 1
    while k >= 0 and k >= o.s - 6:
        if A[k].cl != A[o.s].cl:
            return False
        if A[k].neg:
            return not _affirms(A, k)
        if not A[k].op and A[k].n not in STOP:
            content += 1
        if content > 2:
            return False
        k -= 1
    return False


def _echoed(A, o, Q):
    if not Q:
        return False
    length = o.e - o.s + 1
    for p in range(len(Q) - length + 1):
        if not all(_same(A[o.s + k], Q[p + k]) for k in range(length)):
            continue
        extra = 0
        k = 1
        while o.s - k >= 0 and p - k >= 0 and _same(A[o.s - k], Q[p - k]):
            if not A[o.s - k].op and A[o.s - k].n not in STOP:
                extra += 1
            k += 1
        k = 1
        while o.e + k < len(A) and p + length - 1 + k < len(Q) and _same(A[o.e + k], Q[p + length - 1 + k]):
            if not A[o.e + k].op and A[o.e + k].n not in STOP:
                extra += 1
            k += 1
        if extra > 0:
            return True
    return False


def _pasted(A, Q):
    """Pasted from the brief: runs of four or more words copied from it cover
    at least half of the brief's own words."""
    covered = set()
    for i in range(len(A)):
        for p in range(len(Q)):
            k = 0
            while i + k < len(A) and p + k < len(Q) and _same(A[i + k], Q[p + k]):
                k += 1
            if k >= 4:
                covered.update(range(p, p + k))
    content = hit = 0
    for j, t in enumerate(Q):
        if t.op or t.n in STOP:
            continue
        content += 1
        if j in covered:
            hit += 1
    return content > 0 and hit * 2 >= content


def _negated_in(T, P):
    """A phrasing the mark point itself puts in the negative ("1NF has no
    repeating groups") is expected with a negative word, so a negative word
    in the answer does not deny it. T is the mark scheme line."""
    return len(T) > 0 and any(_denied(T, o) for o in _found(T, P))


def _plain_found(A, phrase, T=None):
    P = tokens(phrase)
    out = _found(A, P)
    if len(P) == 1 and P[0].raw in SYNONYMS:
        for syn in SYNONYMS[P[0].raw]:
            out = out + _found(A, tokens(syn))
    if any(p.neg for p in P) or (T is not None and _negated_in(T, P)):
        return out
    return [o for o in out if not _denied(A, o)]


def _alternatives(part):
    return [x.strip() for x in part.split(" / ") if x.strip()]


def _part_found(A, part):
    out = []
    for alt in _alternatives(part):
        out = out + _plain_found(A, alt)
    return sorted(out, key=lambda o: (o.s, o.e))


def _pair_subjects(points):
    out = []
    for p in points:
        for ph in p:
            m = re.match(r"pair:(.*?)~", ph)
            if m:
                for s in _alternatives(m.group(1)):
                    if s not in out:
                        out.append(s)
    return out


def _structured_found(A, phrase, subjects):
    colon = phrase.index(":")
    kind, body, out = phrase[:colon], phrase[colon + 1:], []
    if kind == "pair":
        sides = body.split("~")
        mine = _alternatives(sides[0])
        mentions = []
        for s in subjects:
            own = s in mine
            for o in _plain_found(A, s):
                mentions.append((o, own))
        for s in mine:
            if s not in subjects:
                for o in _plain_found(A, s):
                    mentions.append((o, True))
        # the value goes to the mention in its own clause, then the nearest,
        # then the one before it
        for v in _part_found(A, sides[1] if len(sides) > 1 else ""):
            # a lone number has no unit of its own, so "4 bytes" does not give a nibble 4 bits,
            # but "4 for a nibble" does
            nxt = A[v.e + 1] if v.e + 1 < len(A) else None
            if (len(v.pos) == 1 and A[v.s].num and nxt is not None and not nxt.op and not nxt.num
                    and nxt.n not in STOP and nxt.seg == A[v.s].seg):
                continue
            best, best_key = None, None
            for m in mentions:
                o = m[0]
                if A[o.s].sen != A[v.s].sen or (o.e >= v.s and o.s <= v.e):
                    continue
                before = o.e < v.s
                d = v.s - o.e if before else o.s - v.e
                near = A[o.e].cl == A[v.s].cl if before else A[o.s].cl == A[v.e].cl
                key = (0 if near else 1, d, 0 if before else 1)
                if best is None or key < best_key:
                    best, best_key = m, key
            # the value is the evidence; the thing it belongs to stays free to earn its own mark
            if best is not None and best[1]:
                out.append(Occ(A, v.pos))
    else:
        parts = [_part_found(A, x) for x in body.split(" & ")]
        if any(not p for p in parts):
            return out
        if kind == "seq":
            pos, after = [], -1
            for lst in parts:
                o = next((x for x in lst if x.s > after), None)
                if o is None:
                    return out
                pos = pos + o.pos
                after = o.e
            out.append(Occ(A, pos))
        else:
            sentences = []
            for o in parts[0]:
                if A[o.s].sen not in sentences:
                    sentences.append(A[o.s].sen)
            for sn in sentences:
                pos2, ok2 = [], True
                for lst in parts:
                    o2 = next((x for x in lst if A[x.s].sen == sn and all(i not in pos2 for i in x.pos)), None)
                    if o2 is not None:
                        pos2 = pos2 + o2.pos
                    else:
                        ok2 = False
                if ok2:
                    out.append(Occ(A, pos2))
    return out


def _point_found(A, Q, phrases, subjects, T=None):
    out, seen = [], set()
    for ph in phrases:
        ph = str(ph)
        found = _structured_found(A, ph, subjects) if STRUCTURED.match(ph) else _plain_found(A, ph, T)
        for o in found:
            key = ",".join(str(i) for i in o.pos)
            if key in seen or _echoed(A, o, Q):
                continue
            seen.add(key)
            out.append(o)
    out.sort(key=lambda o: (o.s, o.e))
    return out[:MAX_OCCURRENCES]


def _phrase_key(ph):
    ph = str(ph)
    return ph if STRUCTURED.match(ph) else " ".join(t.c for t in tokens(ph))


def _assign(occ, dist, link):
    n = len(occ)
    pick = [None] * n
    best = {"k": -1, "pick": [None] * n}
    steps = [0]

    def fits(i, o):
        for j in range(i):
            q = pick[j]
            if q is None:
                continue
            if any(x in q.pos for x in o.pos):
                return False
            if (dist[i] or dist[j]) and link[i][j] and (q.v == o.v or q.seg == o.seg):
                return False
        return True

    def go(i, k):
        steps[0] += 1
        if steps[0] > MAX_STEPS or k + (n - i) <= best["k"]:
            return
        if i == n:
            best["k"] = k
            best["pick"] = pick[:]
            return
        for o in occ[i]:
            if fits(i, o):
                pick[i] = o
                go(i + 1, k + 1)
                pick[i] = None
                if best["k"] == n:
                    return
        pick[i] = None
        go(i + 1, k)

    go(0, 0)
    return [best["pick"][i] is not None for i in range(n)]


def hits(text, points, prompt="", texts=None, quote=False, subjects=None):
    """Which mark points an answer earns: one boolean per point.

    points: each point's phrasings. prompt: the question, so that copying it
    earns nothing. texts: each point's mark scheme line, to find points that
    ask for a different example and phrasings the point puts in the negative.
    quote: the answer is taken from the brief in the question, so it may
    quote it. subjects: more things a value may belong to, beyond those the
    points' own pair checks name."""
    points = [list(p) for p in points]
    extra = list(subjects or [])
    A = tokens(text)
    if not A or _non_answer(A):
        return [False] * len(points)
    Q = tokens(prompt) if prompt else []
    if quote:
        # the answer may quote the brief, but pasting it earns nothing
        if _pasted(A, Q):
            return [False] * len(points)
        Q = []
    subjects = _pair_subjects(points)
    for x in extra:
        if x not in subjects:
            subjects.append(x)
    texts = list(texts or [])
    occ = [_point_found(A, Q, p, subjects, tokens(str(texts[i] if i < len(texts) and texts[i] else "")))
           for i, p in enumerate(points)]
    dist = [bool(DIFFERENT.search(str(texts[i] if i < len(texts) and texts[i] else ""))) for i in range(len(points))]
    keys = [[_phrase_key(ph) for ph in p] for p in points]
    link = [[i != j and any(k in keys[j] for k in keys[i]) for j in range(len(points))] for i in range(len(points))]
    return _assign(occ, dist, link)


def score(text, marks, points, prompt="", texts=None, quote=False):
    return min(marks, sum(hits(text, points, prompt, texts, quote)))
