"""Typing Expert: a free touch typing course in 3D.

words.py, texts.py and course.py hold everything a student types, page.py
writes the page, and static/js/typing/ is the course itself. check() is run by
build.py, which stops if anything below is not true.
"""
import codecs
import contextlib
import io
import re
import string

from . import course, texts, words

# Words that no line may contain and no drill may spell by accident. They are
# kept in ROT13, so that a school's filter never finds them in this site.
BLOCK = """
nany nahf nefr nff onfgneq orre ovgpu obyybpxf obbo obbmr oen ohttre ohz puvax pbpnvar pbpx pbaqbz pbba penc
pergva phz phag qntb qnza qrnq qvpx qvr qvyqb qeht qehax qlxr rerpg snt snttbg sntf snaal sneg sngfb snggl shpx
tnfu tnl tvzc tva tbbx tbba unt uryy urebva uvgyre ubr ubzb vqvbg vfvf wnc wrex wrj wvmm xvxr xvyy xxx xabo xlf
yrm ybfre yfq zrgu zvqtrg zvys zvatr zvatre zbeba zhss zheqre anmv arteb avt avttn avttre ahqr cnxv crr cravf
crei cvxrl cvzc cvff cbb cbbs cbea cevpx chor chxr dhrre encr erpghz ergneq ehz frzra frk frkl funt fuvg fvzc
fxnax fynt fynir fyhg fabg fcnfgvp fcnm fcrez fcvp fgsh fghcvq fhpx fhpxf fhvpvqr gneq gneg gubg gvg gvgf gbffre
gheq gjng intvan ibqxn jnax jrrq juber jvar jbt jbc jgs lvq
"""

LETTERS = string.ascii_lowercase
DASH = re.compile(r"[-\u2010-\u2015\u2212]")
TYPEABLE = re.compile(r"^[\x20-\x7e\u00a3\n]+$")
AMERICAN = {"color", "center", "gray", "favorite", "neighbor", "cozy", "pajamas", "theater", "liter", "harbor", "flavor",
            "traveling", "jewelry", "aluminum", "mustache", "organize", "recognize", "realize", "analyze", "defense", "mom"}
KINDS = {"posture", "bumps", "hold", "tap", "meet", "hunt", "type", "ladder"}
RULES = {"words", "common", "chunks", "caps", "list", "sentences", "text", "reach", "digits", "long", "para", "code", "pangram"}


def blocked():
    return set(codecs.decode(" ".join(BLOCK.split()), "rot13").split())


def groups():
    """The sentences by what they practise."""
    p = texts.PUNCT
    return {
        "simple": texts.SIMPLE, "numbers": texts.NUMBERS, "full": texts.FULL, "punct": p,
        "asks": [s for s in p if not set(s) & set('":;') and set(s) & set("?!'")],
        "says": [s for s in p if '"' in s],
    }


def _run(code, given):
    """Run a program as a student would, answering its questions from given."""
    left = list(given)

    def fake_input(prompt=""):
        if not left:
            raise EOFError("the program asks for more input than the test gives it")
        return left.pop(0)

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(code, "typed", "exec"), {"__name__": "__main__", "input": fake_input})
    if left:
        raise ValueError("the program did not use all of its input")
    return out.getvalue()


def known_words(known, need=""):
    known, need = set(known), set(need)
    return [w for w in words.all_words() if set(w) <= known and (not need or set(w) & need)]


def check(links=None):
    """Every rule the course must keep. Returns a list of problems.

    links: the addresses of the site's pages, so that every paragraph's lesson
    is known to exist."""
    bad = []
    say = bad.append
    block = blocked()

    # words
    plain = words.all_words()
    for name, ws in (("everyday", words.everyday()), ("all", plain), ("computing", words.computing()), ("doubles", words.doubles())):
        for w in ws:
            if not re.match(r"^[a-z]+$", w):
                say("%s words: %r is not lower case letters" % (name, w))
            if w in block:
                say("%s words: %r is not suitable" % (name, w))
            if w in AMERICAN:
                say("%s words: %r is not British spelling" % (name, w))
            if len(w) > 15:
                say("%s words: %r is too long" % (name, w))
    for w in words.doubles():
        if not re.search(r"(.)\1", w):
            say("doubles: %r has no double letter" % w)
    for w in words.apostrophes():
        if "'" not in w:
            say("apostrophes: %r has none" % w)
    first = {w[0] for w in words.names()}
    if not all(w[0].isupper() and w[1:].islower() for w in words.names()):
        say("names must start with a capital letter")
    if len(first & set("QWERTASDFGZXCVB")) < 9 or len(first & set("YUIOPHJKLNM")) < 8:
        say("the names do not use both Shift keys enough")

    # texts
    prose = [("simple", s) for s in texts.SIMPLE] + [("punct", s) for s in texts.PUNCT] + [("numbers", s) for s in texts.NUMBERS]
    prose += [("full", s) for s in texts.FULL] + [("pangram", s) for s in texts.PANGRAMS] + [("tip", s) for s in texts.TIPS]
    prose += [(p[0], p[4]) for p in texts.PARAGRAPHS] + [(p[0], p[2]) for p in texts.PARAGRAPHS]
    seen = set()
    for where, s in prose:
        if DASH.search(s):
            say("%s: a dash in %r" % (where, s[:60]))
        if not TYPEABLE.match(s):
            say("%s: a character that is not on the keyboard in %r" % (where, s[:60]))
        if "  " in s or s != s.strip():
            say("%s: stray spaces in %r" % (where, s[:60]))
        if s in seen:
            say("%s: used twice: %r" % (where, s[:60]))
        seen.add(s)
        for w in re.findall(r"[a-z]+", s.lower()):
            if w in block or w in AMERICAN:
                say("%s: %r does not belong in %r" % (where, w, s[:60]))
    for s in texts.PANGRAMS:
        if set(LETTERS) - set(s) or not re.match(r"^[a-z ]+$", s):
            say("pangram: letters missing from %r" % s)
    for s in texts.SIMPLE:
        if not re.match(r"^[A-Z][A-Za-z ,]+\.$", s):
            say("simple: more than a capital, commas and a full stop in %r" % s)
    for s in texts.NUMBERS:
        if not re.search(r"\d", s):
            say("numbers: no number in %r" % s)
    g = groups()
    for name, least in (("simple", 24), ("numbers", 12), ("full", 20), ("asks", 10), ("says", 5)):
        if len(g[name]) < least:
            say("only %d sentences for %s" % (len(g[name]), name))
    ids = [p[0] for p in texts.PARAGRAPHS]
    if len(set(ids)) != len(ids):
        say("two paragraphs share an id")
    for i, stage, title, link, text in texts.PARAGRAPHS:
        n = len(text.split())
        if not 55 <= n <= 80:
            say("%s: %d words" % (i, n))
        if links is not None and link not in links:
            say("%s: no page at %s" % (i, link))
        if stage not in ("KS3", "GCSE", "A Level"):
            say("%s: unknown stage" % i)
    for stage, least in (("KS3", 9), ("GCSE", 12), ("A Level", 10)):
        if sum(p[1] == stage for p in texts.PARAGRAPHS) < least:
            say("too few %s paragraphs" % stage)

    # programs
    for code in texts.CODE_LINES:
        try:
            _run(code, ["Ada"] if "input(" in code else [])
        except Exception as e:
            say("python line %r: %s" % (code, e))
    for i, title, given, code in texts.CODE_PROGRAMS:
        try:
            if not _run(code, given).strip():
                say("python %s prints nothing" % i)
        except Exception as e:
            say("python %s: %s" % (i, e))
    for code in texts.CODE_LINES + [p[3] for p in texts.CODE_PROGRAMS]:
        for line in code.split("\n"):
            if len(line) > 52 or line != line.rstrip() or "\t" in line:
                say("python: a line is too long or has stray spaces: %r" % line)
            if (len(line) - len(line.lstrip())) % 4:
                say("python: an indent that is not four spaces: %r" % line)
    for s in texts.SYMBOLS + texts.BRACKETS:
        if not TYPEABLE.match(s):
            say("symbols: %r cannot be typed" % s)

    # the course
    ids = []
    known = ""
    lists = {"doubles", "names", "apostrophes", "computing", "symbols", "brackets"}
    for lv in course.LEVELS:
        if DASH.search(lv["line"]):
            say("%s: a dash" % lv["id"])
        for les in course.lessons(lv):
            ids.append(les["id"])
            for t in (les["name"], les["why"], les.get("one", "")):
                if DASH.search(t):
                    say("%s: a dash in %r" % (les["id"], t))
            if "new" in les:
                if set(les["new"]) & set(known):
                    say("%s: teaches a key twice" % les["id"])
                known += les["new"]
                new = set(les["new"]) & set(LETTERS)
                if set("asdfjkl") <= set(known) and len(known_words(known, new)) < 12:
                    say("%s: only %d words for its new keys" % (les["id"], len(known_words(known, new))))
                continue
            steps = les["steps"]
            if les["id"] != "b1" and sum(1 for s in steps if s.get("last")) != 1:
                say("%s: needs exactly one last step" % les["id"])
            if les["id"] != "b1" and not steps[-1].get("last"):
                say("%s: the last step must be the test" % les["id"])
            for s in steps:
                if s["k"] not in KINDS:
                    say("%s: unknown step %s" % (les["id"], s["k"]))
                if DASH.search(s["t"] + s.get("one", "")):
                    say("%s: a dash in %r" % (les["id"], s["t"]))
                m = s.get("make")
                if (s["k"] in ("type", "ladder")) != bool(m):
                    say("%s: a typing step needs a rule" % les["id"])
                if not m:
                    continue
                if m["g"] not in RULES:
                    say("%s: unknown rule %s" % (les["id"], m["g"]))
                if m["g"] == "words" and len(known_words(m["known"], m.get("with", ""))) < 2 * m["n"]:
                    say("%s: not enough words for %r" % (les["id"], s["t"]))
                if m["g"] == "words" and lv["id"] == "beginner" and not set(m["known"]) <= set(known):
                    say("%s: uses a key before it is taught" % les["id"])
                if m["g"] == "list" and m["of"] not in lists:
                    say("%s: unknown list %s" % (les["id"], m["of"]))
                if m["g"] == "sentences" and m["of"] not in set(g) | {"mixed"}:
                    say("%s: unknown sentences %s" % (les["id"], m["of"]))
    if len(set(ids)) != len(ids):
        say("two lessons share an id")
    if set(known) & set(LETTERS) != set(LETTERS):
        say("the Beginner level does not teach every letter")
    return bad


def counts():
    n = [len(course.lessons(lv)) - 1 for lv in course.LEVELS]      # the last one of each level is its test
    return {"lessons": sum(n), "tests": len(n), "by": n, "words": len(set(words.all_words()) | set(words.computing())),
            "sentences": len(texts.SIMPLE + texts.PUNCT + texts.NUMBERS + texts.FULL), "paragraphs": len(texts.PARAGRAPHS),
            "programs": len(texts.CODE_PROGRAMS)}


def payload():
    """What the page sends to static/js/typing/."""
    g = groups()
    return {
        "words": " ".join(words.all_words()), "every": len(words.everyday()),
        "lists": {"computing": words.computing(), "doubles": words.doubles(), "apostrophes": words.apostrophes(),
                  "names": words.names(), "symbols": texts.SYMBOLS, "brackets": texts.BRACKETS},
        "sent": {k: g[k] for k in ("simple", "punct", "numbers", "full")}, "pangrams": texts.PANGRAMS,
        "para": [list(p) for p in texts.PARAGRAPHS],
        "code": {"lines": texts.CODE_LINES, "programs": [[i, t, c] for i, t, _, c in texts.CODE_PROGRAMS]},
        "tips": texts.TIPS, "block": " ".join(BLOCK.split()),
        "levels": [{"id": lv["id"], "name": lv["name"], "world": lv["world"], "line": lv["line"], "goal": lv["goal"],
                    "parts": [[name, ls] for name, ls in lv["parts"]], "test": lv["test"]} for lv in course.LEVELS],
    }
