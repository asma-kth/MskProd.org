"""Code Blaster: a coder with a code blaster clears three levels of bugs,
glitches and viruses, and every target carries an answer.

A run has three levels. Each level has its own scene and its own targets,
and both depend on the lesson's topic: a programming lesson fights bugs on a
circuit board, a networks lesson fights viruses and phishing mail, a Creative
iMedia lesson fights runaway film reels in a studio. In each level four
waves of targets fly in, one question each, and every target carries one of
its answers: blast the right one. A boss ends the level, and it can only be
beaten by typing the answer. That makes fifteen questions a run: twelve to
pick from and three to type.

A wrong answer costs points and raises the threat. The higher the threat,
the faster the targets fly and swap places, the shorter the clock, and the
more wrong answers fly with the right one; a boss's lock stops showing the
first letters. Three right answers in a row bring the threat back down a
step, but never below the level's own.

Every question comes from the lesson's own checked tasks, so each one is
already correct and on the lesson's topic:

  targets  City Run's questions (content/city_run.py): the quiz's pick one
           questions, This or That, Memory Flash's pairs and Fact or Fib's
           statements, and at Key Stage 3 Turbo Street's too. Only answers
           short enough to read on a moving target are used.
  typed    the quiz's type in questions, with the answer as the quiz shows
           it added to what is accepted; Code Word's words from their clues;
           and, from Memory Flash's pairs of a term and its meaning, the
           term, where it is a word or two of plain letters.

Game text has no dashes, as in City Run, so a question that cannot be
written without one is left out.

Key Stage 3 lessons and two Key Stage 4 courses have Code Blaster: OCR
GCSE Computer Science (J277) and OCR Creative iMedia (J834). A course joins
by adding it to COURSES and giving its topics a theme.
"""
import re

from content import brain_games
from content import city_run

STAGES = ("ks3", "ks4")
COURSES = {"ks4": ("ocr", "imedia")}   # the Key Stage 4 courses that play it
LEVELS = 3                             # levels in a run
WAVES = 4                              # waves of targets in a level, before its boss
GOALS = (10, 13)                       # right answers of fifteen that win two and three diamonds
ANSWER_MAX = 56                        # characters on a target's answer plate
QUESTION_MAX = 150
TYPED_MAX = 30                         # characters in a typed answer
TERM = re.compile(r"[A-Za-z][A-Za-z ]{1,23}")
# Memory Flash pairs whose first card is a term to type: a word, not code or a number
TERM_PAIRS = {("Term", "Meaning"), ("Component", "Job"), ("Protocol", "Job"), ("Stage", "Meaning"),
              ("Item", "Meaning"), ("Algorithm", "How it works"), ("Document", "What it is"), ("Unit", "Size")}

# The look of each topic: its three scenes and the targets in them are drawn
# by static/js/codeblaster.js.
THEMES = ("code", "hw", "data", "net", "safe", "media")
THEME = {
    "ks3": {
        "using-computers": "hw", "programming-in-scratch": "code", "introduction-to-python": "code",
        "understanding-computers": "hw", "vector-graphics": "media", "digital-literacy": "safe",
        "computational-thinking": "code", "python-loops-and-lists": "code", "spreadsheets": "data",
        "networks-and-cyber-security": "net", "web-development": "code", "digital-literacy-and-the-law": "safe",
        "data-representation": "data", "python-programming": "code", "app-development": "code",
        "artificial-intelligence": "data", "3d-modelling-and-animation": "media",
    },
    "ocr": {
        "architecture-of-the-cpu": "hw", "cpu-performance": "hw", "embedded-systems": "hw",
        "primary-storage": "hw", "secondary-storage": "hw", "units-of-data": "data",
        "binary-and-hexadecimal": "data", "character-encoding": "data", "storing-images": "data",
        "storing-sound": "data", "compression": "data", "networks-and-topologies": "net",
        "protocols-and-layers": "net", "network-security": "net", "systems-software": "hw",
        "ethical-legal-cultural-environmental": "safe", "computational-thinking": "code",
        "designing-algorithms": "code", "searching-and-sorting": "code", "programming-fundamentals": "code",
        "data-types-and-casting": "code", "additional-programming-techniques": "code",
        "producing-robust-programs": "code", "boolean-logic": "hw", "languages-and-ides": "code",
    },
    # every Creative iMedia topic is about making media
    "imedia": "media",
}

_PLAIN = brain_games._plain


def eligible(stage, ckey):
    """Whether a lesson's key stage and course play Code Blaster."""
    return stage == "ks3" or (stage in STAGES and ckey in COURSES.get(stage, ()))


def available(stage, ckey, run):
    """Whether a lesson has Code Blaster: its course plays it, and it has
    City Run, whose questions fly on the targets."""
    return eligible(stage, ckey) and run


def theme(r):
    """The look of a lesson's run, from its topic; None if it has none."""
    table = THEME.get("ks3" if r["stage"] == "ks3" else r.get("ckey"))
    if isinstance(table, str):
        return table
    return (table or {}).get(r["topic"].slug)


def _short(t):
    return len(_PLAIN(t)) <= ANSWER_MAX


def choices(st):
    """The quiz's pick one questions that fit on targets, as indices into
    City Run's list: [(question, [right answer, the wrong answers that fit])]."""
    out = []
    for i, (q, right, wrongs, why, code, lang) in enumerate(city_run.choices(st)):
        fit = [0] + [j + 1 for j, w in enumerate(wrongs) if _short(w)]
        if _short(right) and len(fit) >= 3:
            out.append((i, fit))
    return out


def picks(st):
    """This or That's questions that fit on targets, as indices into City Run's list."""
    return [i for i, (q, right, wrong, why, code, lang) in enumerate(city_run.picks(st)) if _short(right) and _short(wrong)]


def typed(st):
    """The quiz's type in questions and Code Word's words, to type at a boss:
    [{"q", "a", "x", "k", "c"?, "lang"?}]. k is "t" for a quiz question and "w" for
    a word. The answer the game shows is the first one accepted."""
    out = []
    for b in st.blitz:
        if b.kind != "type":
            continue
        q, why, shown, code = city_run.clean(b.q), city_run.clean(b.explain), city_run.clean(b.accept[0]), city_run._code(b.code)
        if None in (q, why, shown, code):
            continue
        accept = [shown] + [a for a in b.accept if a != shown]
        item = {"q": q, "a": accept, "x": why, "k": "t"}
        if code:
            item["c"], item["lang"] = code, b.lang
        out.append(item)
    for w in st.words:
        clue = city_run.clean(w.clue)
        if clue is not None:
            out.append({"q": clue, "a": [w.word], "x": "", "k": "w"})
    return out


def terms(key, st):
    """Memory Flash's pairs whose term can be typed: [(index into its pairs,
    answers to accept)], leaving out any term that is also one of Code Word's
    words. The term is accepted as the game shows it and as the lesson writes
    it, so Self driving car and Self-driving car are both right."""
    if tuple(st.pair_names) not in TERM_PAIRS:
        return []
    words = {w.word.lower() for w in st.words}
    written = {brain_games.clean(p.a): _PLAIN(p.a) for p in st.pairs}
    out = []
    for i, (a, b) in enumerate(brain_games.flash_pairs(key, st)):
        shown = _PLAIN(a)
        if TERM.fullmatch(shown) and shown.lower() not in words:
            out.append((i, [shown] + ([written[a]] if written.get(a, shown) != shown else [])))
    return out


def counts(key, st):
    """How many questions of each kind a lesson's run can draw on."""
    return {"c": len(choices(st)), "p": len(picks(st)), "m": len(brain_games.flash_pairs(key, st)),
            "f": len(brain_games.fib_deck(st)), "r": len(st.race), "y": len(typed(st)), "k": len(terms(key, st))}


def problems(r):
    """Everything that stops this lesson's Code Blaster being played fairly."""
    key, st = r["key"], r["stretch"]
    out = []
    look = theme(r)
    if look not in THEMES:
        out.append("%s: Code Blaster has no theme for the topic %s" % (key, r["topic"].slug))
    n = counts(key, st)
    targets = n["c"] + n["p"] + n["m"] + n["f"] + n["r"]
    if targets < LEVELS * WAVES:
        out.append("%s: Code Blaster has %d target questions, %d needed" % (key, targets, LEVELS * WAVES))
    if n["y"] + n["k"] < LEVELS:
        out.append("%s: Code Blaster has %d questions to type, one for each of its %d bosses needed"
                   % (key, n["y"] + n["k"], LEVELS))
    seen = set()
    for item in typed(st):
        # several ask "What is printed?" of different programs: a question is its words and its code together
        q = " ".join(_PLAIN(item["q"]).lower().split()) + "|" + item.get("c", "")
        if q in seen:
            out.append("%s: Code Blaster would ask the same question twice: %s" % (key, item["q"]))
        seen.add(q)
        if len(_PLAIN(item["q"])) > QUESTION_MAX:
            out.append("%s: a Code Blaster question is longer than %d characters: %s" % (key, QUESTION_MAX, item["q"]))
        if not item["a"] or not all(isinstance(a, str) and a.strip() for a in item["a"]):
            out.append("%s: a Code Blaster question has no answer to accept: %s" % (key, item["q"]))
        elif len(item["a"][0]) > TYPED_MAX:
            out.append("%s: a Code Blaster answer is longer than %d characters: %s" % (key, TYPED_MAX, item["a"][0]))
        if item["k"] == "w" and not re.fullmatch(r"[A-Z]{3,14}", item["a"][0]):
            out.append("%s: a Code Word word in Code Blaster should be capital letters only: %s" % (key, item["a"][0]))
    pairs = brain_games.flash_pairs(key, st)
    for i, accept in terms(key, st):
        a, b = pairs[i]
        if len(_PLAIN(b)) > QUESTION_MAX:
            out.append("%s: a Code Blaster clue is longer than %d characters: %s" % (key, QUESTION_MAX, b))
        if len(accept[0]) > TYPED_MAX:
            out.append("%s: a Code Blaster answer is longer than %d characters: %s" % (key, TYPED_MAX, accept[0]))
    for a, b in pairs:
        if not _short(a):
            out.append("%s: a Memory Flash card is too long for a Code Blaster target: %s" % (key, a))
    return out


def check(records, has_blast):
    """records: the stretch pages; has_blast(r) says whether a page has Code
    Blaster. Returns a list of problems, and proves that every lesson with
    games of a course that plays it has it, and that no other lesson does."""
    out = []
    if not 0 < GOALS[0] < GOALS[1] <= LEVELS * (WAVES + 1):
        out.append("Code Blaster's diamonds need more right answers for three than for two, and no more than a run asks")
    for r in records:
        mine = eligible(r["stage"], r.get("ckey"))
        if has_blast(r):
            if not mine:
                out.append("%s: Code Blaster is only for Key Stage 3, OCR GCSE Computer Science and OCR Creative iMedia"
                           % r["key"])
            out += problems(r)
        elif mine and r["stretch"].words:
            out.append("%s: a lesson with games has no Code Blaster" % r["key"])
    return out
