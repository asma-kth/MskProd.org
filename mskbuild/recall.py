"""Recall Lab: the question banks, read from content/recall, proved, and
written out as data for the Recall Lab page.

Every topic of every course has one bank: content/recall/<course slug>/<topic
slug>.txt. The format is short on purpose, because there are thousands of
questions. A bank reads like this:

    ! ref OCR J277 1.2.3        the reference every question carries
    ! tags binary               topic tags, for badges (optional)

    @ Units of data             a subtopic: the questions below belong to it

    12 c def                    question 12, Core, a definition
    Q How many bits are in a byte?
    A A byte is **8 bits**.
    P 8 / eight
    W pair: nibble / kilobyte ~ 8 bits / eight bits
    E Eight bits make one byte.
    X A nibble is half a byte: 4 bits.

    + 31-35 = ks4/computer-science/units-of-data#1-5

Q is the question, A the model answer (its **bold** words are the key terms
Round 2 highlights), E the explanation, X a common misconception and R a
reference for this question alone. Q, A, E and X may run on over several
lines and may hold fenced code.

Each P line is one mark point: "label :: phrasings" or just the phrasings.
Phrasings are separated by " ; ", and a plain phrasing may also list
alternatives with " / ". pair:, all: and seq: phrasings work as they do in
every other mark scheme on the site (static/js/quiz.js). W lines list wrong
answers: if the answer says any of them, it is wrong, however many points it
also earns. That is how "a nibble contains 8 bits" stays wrong.

The header line gives the question's number, its difficulty (f Foundation,
c Core, s Stretch), its kind, and these flags:
    self      the student marks it against the checklist of P labels
    need=N    N points earn full marks (any two of four, say)
    exam=N    an exam style question worth N marks

A question's number is its ID. Progress is saved against it in the browser,
so a number is never changed or reused once published: add new questions at
the end with the next number. A + line shares questions with another bank:
they take new numbers here and this bank's reference.
"""
import copy
import hashlib
import html
import json
import os
import re
from dataclasses import dataclass, field

from mskbuild import marker, markup, markcheck
from mskbuild.render import ROOT, DIST

BANKS = os.path.join(ROOT, "content", "recall")
DIFFS = {"f": "Foundation", "c": "Core", "s": "Stretch"}
KINDS = {
    "def": "Definition", "term": "Terminology", "explain": "Explain", "compare": "Compare",
    "adv": "Advantages and disadvantages", "calc": "Calculation", "bin": "Conversion",
    "trace": "Code tracing", "output": "Predict the output", "misc": "Misconception",
    "scen": "Scenario", "exam": "Exam style",
}
FLAGS = {"self", "need", "exam"}
# The fewest questions a topic's bank may hold, by course.
MINIMUM = {
    "ks3": 20, "ks4/computer-science": 30, "ks4/aqa-computer-science": 30,
    "ks4/edexcel-computer-science": 30, "ks4/imedia": 25, "ks5": 40,
    "data-analytics": 30, "python": 25, "ai": 25,
}
EACH_LEVEL = 5

HEAD = re.compile(r"^(\d+) ([a-z]) ([a-z]+)((?: [a-z]+(?:=\d+)?)*)\s*$")
FIELD = re.compile(r"^([QAPWEXRT]) (.*)$")
INCLUDE = re.compile(r"^\+ (\d+)(?:-(\d+))? = ([a-z0-9/-]+)#(\d+)(?:-(\d+))?\s*$")
DASH = re.compile(r"[-\u2010-\u2015\u2212]")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
# British words the spelling map rewrites for its own reasons, and words that
# only look like an American -ize.
BRITISH = {"practise", "practised", "practising", "practises", "programme", "programmes",
           "resize", "resizes", "resized", "resizing", "prize", "prizes", "seize", "seized", "capsize"}


@dataclass
class Item:
    n: int
    diff: str
    kind: str
    flags: dict
    sub: int
    line: int
    q: str = ""
    a: str = ""
    e: str = ""
    x: str = ""
    r: str = ""
    points: list = field(default_factory=list)   # [label, phrasings text]
    wrong: list = field(default_factory=list)    # phrasings texts
    tests: list = field(default_factory=list)    # [verdict, a student's answer]
    src: str = ""                                # "topic#n" when shared from another bank

    @property
    def self_marked(self):
        return "self" in self.flags


@dataclass
class Bank:
    tid: str
    path: str
    ref: str = ""
    tags: list = field(default_factory=list)
    subs: list = field(default_factory=list)
    items: list = field(default_factory=list)
    includes: list = field(default_factory=list)


def phrasings(text):
    """The phrasings of a P or W line: " ; " between them, and " / " between
    the alternatives of a plain phrasing."""
    out = []
    for piece in str(text).split(" ; "):
        piece = piece.strip()
        if not piece:
            continue
        if marker.STRUCTURED.match(piece):
            # "all: a & b / all: c & d" is two phrasings
            out += [x.strip() for x in re.split(r"\s/\s(?=(?:pair|all|seq):)", piece) if x.strip()]
        else:
            out += [x.strip() for x in piece.split(" / ") if x.strip()]
    return out


def _rel(path):
    return os.path.relpath(path, ROOT)


def parse(path, tid):
    """One bank file, and the problems found reading it."""
    bank, problems = Bank(tid=tid, path=path), []
    cur, fld, fence = None, None, False
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    for i, raw in enumerate(lines, 1):
        line = raw.rstrip()
        where = "%s:%d" % (_rel(path), i)
        if fence:
            setattr(cur, fld, getattr(cur, fld) + "\n" + line)
            if line.strip().startswith("```"):
                fence = False
            continue
        if not line.strip():
            fld = None
            continue
        if line.startswith("# ") or line == "#":
            continue
        if line.startswith("! "):
            key, _, val = line[2:].partition(" ")
            if key == "ref":
                bank.ref = val.strip()
            elif key == "tags":
                bank.tags = val.split()
            else:
                problems.append("%s: unknown setting %r" % (where, key))
            continue
        if line.startswith("@ "):
            bank.subs.append(line[2:].strip())
            cur, fld = None, None
            continue
        m = INCLUDE.match(line)
        if m:
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            c, d = int(m.group(4)), int(m.group(5) or m.group(4))
            if b - a != d - c or b < a:
                problems.append("%s: the two ranges of a shared line differ in length" % where)
            else:
                bank.includes.append((i, a, m.group(3), c, d, len(bank.subs) - 1))
            cur, fld = None, None
            continue
        m = HEAD.match(line)
        if m:
            flags = {}
            for f in m.group(4).split():
                k, _, v = f.partition("=")
                flags[k] = int(v) if v else True
            cur = Item(n=int(m.group(1)), diff=m.group(2), kind=m.group(3), flags=flags,
                       sub=len(bank.subs) - 1, line=i)
            bank.items.append(cur)
            fld = None
            continue
        m = FIELD.match(line)
        if m and cur is not None:
            tag, val = m.groups()
            if tag in "QAEXR":
                name = tag.lower()
                if getattr(cur, name):
                    problems.append("%s: q%d has two %s lines" % (where, cur.n, tag))
                setattr(cur, name, val)
                fld = name if tag != "R" else None
            elif tag == "T":
                verdict, _, answer = val.partition(" ")
                cur.tests.append([verdict, answer])
                fld = None
            elif tag == "P":
                label, sep, ph = val.partition(" :: ")
                cur.points.append([label.strip(), ph.strip()] if sep else ["", val.strip()])
                fld = None
            else:
                cur.wrong.append(val.strip())
                fld = None
            continue
        if cur is not None and fld:
            setattr(cur, fld, getattr(cur, fld) + "\n" + raw)
            if line.strip().startswith("```"):
                fence = True
            continue
        problems.append("%s: cannot read this line: %s" % (where, line[:70]))
    if fence:
        problems.append("%s: a code fence is never closed" % _rel(path))
    return bank, problems


def prompt_text(q):
    """The question as the page shows it, read as the browser marker reads it."""
    return " ".join(markcheck._page_text(markup.render(q)).split())


def _prose(text):
    """Words a reader sees as prose: code spans and blocks taken out."""
    return CODE.sub(" ", str(text or ""))


def _american(text):
    out = []
    for w in re.findall(r"[a-z]+", _prose(text).lower()):
        if w not in BRITISH and marker.spell(w) != w:
            out.append(w)
    return out


def _phrases(it):
    return [phrasings(p[1]) for p in it.points]


def need(it):
    return int(it.flags.get("need") or len(it.points) or 1)


def _ends(text):
    t = _prose(text).rstrip()
    return bool(re.search(r"[.?!:)]$", t)) or str(text).rstrip().endswith("```")


def symbol_only(text):
    """An answer with no letters or digits, such as == or %, as recall.js reads it."""
    s = re.sub("[\\s`'\"\u2018\u2019\u201c\u201d]", "", str(text)).replace("\\n", "\u2424")
    if len(s) > 1:
        s = re.sub(r"\.$", "", s)
    return s if s and not re.search(r"[^\W_]", s) else ""


def check_item(bank, it, terms=None):
    """Everything wrong with one question."""
    w = "%s q%d" % (bank.tid, it.n)
    out = []
    if it.diff not in DIFFS:
        out.append("%s: difficulty %r is not f, c or s" % (w, it.diff))
    if it.kind not in KINDS:
        out.append("%s: kind %r is not one of %s" % (w, it.kind, ", ".join(KINDS)))
    for f in it.flags:
        if f not in FLAGS:
            out.append("%s: unknown flag %r" % (w, f))
    for name, label in (("q", "question"), ("a", "model answer"), ("e", "explanation")):
        if not str(getattr(it, name)).strip():
            out.append("%s: no %s" % (w, label))
    if out:
        return out
    if not _ends(it.q):
        out.append("%s: the question does not end with a full stop, question mark or colon" % w)
    for name in ("e", "x"):
        if getattr(it, name) and not _ends(getattr(it, name)):
            out.append("%s: %s does not end with a full stop" % (w, name.upper()))
    prose = [it.q, it.a, it.e, it.x] + [p[0] for p in it.points]
    for text in prose:
        if DASH.search(_prose(text)):
            out.append("%s: a dash in the prose: %s" % (w, _prose(text).strip()[:80]))
        if "  " in CODE.sub("x", str(text or "")).replace("\n", " ").strip() and "```" not in text:
            out.append("%s: a double space in: %s" % (w, text.strip()[:60]))
        bad = _american(text)
        if bad:
            out.append("%s: American spelling %s" % (w, ", ".join(sorted(set(bad)))))
    if not it.points:
        out.append("%s: no mark points" % w)
        return out
    for verdict, answer in it.tests:
        if verdict not in ("c", "p", "i") or not answer.strip():
            out.append("%s: a test line is not 'T c', 'T p' or 'T i' and an answer" % w)
        elif it.self_marked:
            out.append("%s: a test answer on a question the student marks" % w)
    if it.self_marked:
        for label, ph in it.points:
            if not (label or ph):
                out.append("%s: an empty checklist line" % w)
        return out
    phr = _phrases(it)
    for p, ph in zip(it.points, phr):
        if not ph:
            out.append("%s: a mark point with no phrasing" % w)
        for x in ph:
            if marker.STRUCTURED.match(x) and re.search(r"\s/\s[^&~]*$", x.split("&")[-1].split("~")[-1]) \
                    and re.search(r"\s/\s\S*[\u00f7*/+=<>]", x):
                out.append("%s: a plain phrasing seems joined to a structured one with ' / ': %s" % (w, x))
        bad = [x for x in ph if markcheck.weak(x)]
        if bad:
            out.append("%s: a phrasing found in almost any answer: %s" % (w, bad))
    wrong = [x for line in it.wrong for x in phrasings(line)]
    bad = [x for x in wrong if markcheck.weak(x)]
    if bad:
        out.append("%s: a wrong answer found in almost any answer: %s" % (w, bad))
    k = need(it)
    if k > len(phr):
        out.append("%s: need=%d but only %d points" % (w, k, len(phr)))
    if out:
        return out
    prompt = prompt_text(it.q)
    model = markcheck.typed(it.a)
    sym = symbol_only(model)
    got = [any(symbol_only(x) == sym for x in ph) for ph in phr] if sym else marker.hits(model, phr, prompt)
    if sum(got) < k:
        missed = [p[0] or p[1] for p, h in zip(it.points, got) if not h]
        out.append("%s: the model answer earns %d of %d; it misses: %s" % (w, sum(got), k, "; ".join(missed)))
    if wrong:
        subjects = marker._pair_subjects(phr)
        if marker.hits(model, [wrong], "", subjects=subjects)[0]:
            out.append("%s: the model answer says one of the wrong answers" % w)
    if sum(marker.hits(prompt, phr, prompt)):
        out.append("%s: copying the question earns a mark" % w)
    for idk in ("",) + markcheck.IDK + ("I don't know yet",):
        if sum(marker.hits(idk, phr, prompt)):
            out.append("%s: the answer %r earns a mark" % (w, idk))
    return out


# ------------------------------------------------------------------ loading

def bank_path(tid):
    return os.path.join(BANKS, *tid.split("/")) + ".txt"


def load(courses):
    """Every bank for every topic, with shared questions resolved: (banks by
    topic id, problems)."""
    banks, problems = {}, []
    for c in courses:
        for u in c.units:
            for t in u.topics:
                tid = "%s/%s" % (c.slug, t.slug)
                path = bank_path(tid)
                if not os.path.exists(path):
                    continue
                bank, probs = parse(path, tid)
                banks[tid] = bank
                problems += probs
    # shared questions, copied once their source bank is read
    for tid, bank in banks.items():
        for line, a, src, c, d, sub in bank.includes:
            where = "%s:%d" % (_rel(bank.path), line)
            source = banks.get(src)
            if source is None:
                problems.append("%s: no bank for %s" % (where, src))
                continue
            if source.includes and any(s == tid for _, _, s, _, _, _ in source.includes):
                problems.append("%s: two banks share questions with each other" % where)
            by_n = {it.n: it for it in source.items}
            for k in range(d - c + 1):
                it = by_n.get(c + k)
                if it is None:
                    problems.append("%s: %s has no question %d" % (where, src, c + k))
                    continue
                new = copy.deepcopy(it)
                new.n, new.sub, new.r, new.line = a + k, sub, "", line
                new.src = "%s#%d" % (src, c + k)
                bank.items.append(new)
    for tid, bank in banks.items():
        seen = {}
        for it in bank.items:
            if it.n in seen:
                problems.append("%s: question number %d is used twice" % (tid, it.n))
            seen[it.n] = it
            if it.sub < 0:
                problems.append("%s q%d: comes before any @ subtopic line" % (tid, it.n))
        texts = {}
        for it in bank.items:
            key = " ".join(prompt_text(it.q).lower().split())
            if key in texts:
                problems.append("%s: questions %d and %d ask the same thing" % (tid, texts[key], it.n))
            texts[key] = it.n
        bank.items.sort(key=lambda it: it.n)
    return banks, problems


def _terms(topic):
    """The topic's key terms, each with its phrasings, for the check that an
    answer is not a list of keywords."""
    out = []
    for term, _ in topic.keyterms:
        main = re.sub(r"\s*\(.*?\)\s*", " ", term).strip()
        paren = re.findall(r"\((.*?)\)", term)
        alts = [x for x in [main] + paren if x and not DASH.search(x)]
        alts = [x for x in alts if not markcheck.weak(x)]
        if alts:
            out.append(alts)
    return out


def check(courses):
    """Load and prove every bank. Returns (banks, problems, coverage lines)."""
    banks, problems = load(courses)
    coverage = []
    by_tid = {"%s/%s" % (c.slug, t.slug): (c, t) for c in courses for u in c.units for t in u.topics}
    quiz_stems = {}
    for tid, (c, t) in by_tid.items():
        quiz_stems[tid] = {" ".join(markcheck.shown(q.stem).lower().split()) for q in t.quiz}
    for tid, bank in banks.items():
        c, t = by_tid[tid]
        for it in bank.items:
            if it.src:
                continue
            problems += check_item(bank, it)
        for it in bank.items:
            key = " ".join(prompt_text(it.q).lower().split())
            if key in quiz_stems[tid]:
                problems.append("%s q%d: the same question as the knowledge check" % (tid, it.n))
        if not bank.subs:
            problems.append("%s: no subtopics" % tid)
        # a student may choose any difficulty, and Quick Recall asks five
        if len(bank.items) >= MINIMUM.get(c.slug, 20):
            for d, name in DIFFS.items():
                k = sum(1 for it in bank.items if it.diff == d)
                if k < EACH_LEVEL:
                    problems.append("%s: only %d %s questions, and it needs %d" % (tid, k, name, EACH_LEVEL))
    for tid, (c, t) in by_tid.items():
        n = len(banks[tid].items) if tid in banks else 0
        least = MINIMUM.get(c.slug, 20)
        if n < least:
            coverage.append("%s: %d of %d" % (tid, n, least))
    return banks, problems, coverage


# ------------------------------------------------------------------ data

def _html(text):
    return markup.render(text) if text else ""


def _ref(bank, it, course, topic):
    if it.r:
        return it.r
    base = bank.ref or ("%s %s" % (course.code or course.short, topic.spec)).strip()
    sub = bank.subs[it.sub] if 0 <= it.sub < len(bank.subs) else ""
    return "%s: %s" % (base, sub) if sub else base


def topic_data(bank, course, topic):
    """One topic's questions as the Recall Lab page reads them."""
    terms = _terms(topic)
    qs = []
    for it in bank.items:
        prompt = prompt_text(it.q)
        rec = {"n": it.n, "s": it.sub, "d": it.diff, "k": it.kind,
               "q": _html(it.q), "qt": prompt, "a": _html(it.a), "e": _html(it.e),
               "r": _ref(bank, it, course, topic)}
        if it.x:
            rec["x"] = _html(it.x)
        if it.self_marked:
            rec["self"] = 1
            rec["pl"] = [markcheck.shown(p[0] or p[1]) for p in it.points]
        else:
            rec["p"] = _phrases(it)
            labels = [markcheck.shown(p[0]) for p in it.points]
            if any(labels):
                rec["pl"] = labels
            wrong = [x for line in it.wrong for x in phrasings(line)]
            if wrong:
                rec["w"] = wrong
            if need(it) != len(it.points):
                rec["nd"] = need(it)
            # key terms of the topic that neither the question nor the model
            # answer uses: an answer naming several of them is checked by hand
            seen = markcheck.typed(it.a) + " " + prompt
            dx = [i for i, alts in enumerate(terms) if not marker.hits(seen, [alts])[0]]
            if dx:
                rec["dx"] = dx
        if it.flags.get("exam"):
            rec["mk"] = int(it.flags["exam"])
        qs.append(rec)
    return {"id": bank.tid, "t": topic.title, "u": "/%s/%s/" % (course.slug, topic.slug),
            "c": course.short, "subs": bank.subs, "terms": terms, "qs": qs}


def prepare(banks, courses):
    """Each topic's data file, and the index the page carries inline, with a
    hash of each file so that a new build's questions are fetched fresh.
    Returns (index, {path under dist: text}); write_files writes them, once
    the static assets have been copied into dist."""
    index, files = [], {}
    for c in courses:
        topics = []
        for u in c.units:
            for t in u.topics:
                tid = "%s/%s" % (c.slug, t.slug)
                bank = banks.get(tid)
                if not bank or not bank.items:
                    continue
                text = json.dumps(topic_data(bank, c, t), separators=(",", ":"), ensure_ascii=False)
                files[os.path.join("assets", "data", "recall", *tid.split("/")) + ".json"] = text
                counts = [sum(1 for it in bank.items if it.sub == i) for i in range(len(bank.subs))]
                rec = {"id": tid, "t": t.title, "u": "/%s/%s/" % (c.slug, t.slug), "n": len(bank.items),
                       "subs": [[s, k] for s, k in zip(bank.subs, counts)],
                       "v": hashlib.sha256(text.encode("utf-8")).hexdigest()[:10]}
                if bank.tags:
                    rec["tags"] = bank.tags
                topics.append(rec)
        if topics:
            index.append({"slug": c.slug, "t": c.short, "stage": c.stage, "topics": topics})
    return index, files


def write_files(files):
    for rel, text in files.items():
        path = os.path.join(DIST, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


def attach_links(banks, courses):
    """Each topic with a bank links to Recall Lab with that topic chosen."""
    for c in courses:
        for u in c.units:
            for t in u.topics:
                tid = "%s/%s" % (c.slug, t.slug)
                bank = banks.get(tid)
                if bank and bank.items:
                    t.recall = ("/recall-lab/?topic=%s" % tid, len(bank.items), tid)


def total(banks):
    return sum(len(b.items) for b in banks.values())
