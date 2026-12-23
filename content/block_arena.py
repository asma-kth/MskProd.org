"""Block Arena: a fast first person game in blocky 3D maps, for every Key
Stage 3 lesson, every Key Stage 4 topic and every A Level topic.

A run has three maps. In each one four questions are answered by blasting the
robot that carries the right answer, and a boss ends the map: its shield only
breaks when the answer is typed. That makes fifteen questions a run: twelve to
pick from and three to type.

A wrong robot costs points and raises the threat, which brings more rivals.
It also shows why, and lights up the right robot, so the right answer is
always the last one seen.

Which maps a run visits, in which order, and what its rivals look like depend
on the lesson's topic. static/js/arena/ holds the game itself; build.py joins
its files into one, loaded only when a student presses Play.

Every question comes from the lesson's own checked tasks, so each one is
already correct and on the lesson's topic:

  robots   City Run's questions (content/city_run.py): the quiz's pick one
           questions, This or That, Memory Flash's pairs and Fact or Fib's
           statements, and at Key Stage 3 and A Level Turbo Street's too.
           Only answers short enough to read in play are used.
  typed    the quiz's type in questions, with the answer as the quiz shows
           it added to what is accepted; Code Word's words from their clues;
           and, from Memory Flash's pairs of a term and its meaning, the
           term, where it is a word or two of plain letters.

Game text has no dashes, as in City Run, so a question that cannot be written
without one is left out.
"""
import re

from content import brain_games
from content import city_run

STAGES = ("ks3", "ks4", "ks5")
LEVELS = 3                             # maps in a run
WAVES = 4                              # questions in a map, before its boss
GOALS = (10, 13)                       # right answers of fifteen that win two and three diamonds
ANSWER_MAX = 56                        # characters in an answer on the question card
QUESTION_MAX = 150
TYPED_MAX = 30                         # characters in a typed answer
TERM = re.compile(r"[A-Za-z][A-Za-z ]{1,23}")
# Memory Flash pairs whose first card is a term to type: a word, not code or a number
TERM_PAIRS = {("Term", "Meaning"), ("Component", "Job"), ("Protocol", "Job"), ("Stage", "Meaning"),
              ("Item", "Meaning"), ("Algorithm", "How it works"), ("Document", "What it is"), ("Unit", "Size")}

# The maps, drawn by static/js/arena/20-maps.js, and the order each theme visits them in.
MAPS = ("board", "keep", "frost", "temple", "neon")
ROUTE = {"hw": ("board", "neon", "frost"), "net": ("keep", "board", "neon"), "safe": ("keep", "frost", "temple"),
         "code": ("temple", "neon", "board"), "data": ("frost", "temple", "board"), "media": ("neon", "keep", "temple")}
# What the rivals are: static/js/arena/50-models.js draws each kind.
RIVALS = {"hw": "glitch", "net": "virus", "safe": "virus", "code": "bug", "data": "glitch", "media": "bug"}
THEMES = tuple(ROUTE)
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
    "aqa": {
        "computational-thinking": "code", "representing-algorithms": "code", "searching-algorithms": "code",
        "sorting-algorithms": "code", "programming-fundamentals": "code", "data-structures-and-file-handling": "code",
        "subroutines-and-structured-programming": "code", "robust-and-secure-programming": "code",
        "classification-of-programming-languages": "code", "number-bases-and-units": "data",
        "binary-arithmetic-and-shifts": "data", "character-encoding": "data", "representing-images": "data",
        "representing-sound": "data", "data-compression": "data", "hardware-software-and-the-operating-system": "hw",
        "boolean-logic": "hw", "systems-architecture": "hw", "computer-networks": "net", "protocols-and-layers": "net",
        "cyber-security": "net", "relational-databases-and-sql": "data", "ethical-legal-and-environmental-impacts": "safe",
    },
    "edexcel": {
        "decomposition-and-abstraction": "code", "algorithms-flowcharts-and-pseudocode": "code",
        "searching-and-sorting-algorithms": "code", "truth-tables-and-logic": "hw", "binary-and-hexadecimal": "data",
        "representing-text-images-and-sound": "data", "data-storage-and-compression": "data",
        "hardware-and-the-processor": "hw", "software-and-programming-languages": "hw",
        "networks-and-network-security": "net", "issues-and-impact-of-technology": "safe",
        "legislation-and-privacy": "safe", "programming-fundamentals-in-python": "code",
        "lists-strings-and-files-in-python": "code", "developing-and-testing-programs": "code",
    },
    # every Creative iMedia topic is about making media
    "imedia": "media",
    "ks5": {
        "structure-and-function-of-the-processor": "hw", "types-of-processor": "hw", "input-output-and-storage": "hw",
        "systems-software": "hw", "applications-generation": "code", "programming-paradigms": "code",
        "compression-encryption-and-hashing": "safe", "databases": "data", "networks-and-web-technologies": "net",
        "data-types-and-boolean-algebra": "data", "data-structures": "data", "legal-moral-and-ethical-issues": "safe",
        "elements-of-computational-thinking": "code", "programming-techniques-and-methods": "code",
        "algorithms-and-complexity": "code",
    },
}

_PLAIN = brain_games._plain


def available(stage, run):
    """Whether a lesson has Block Arena: its key stage has the game, and it has
    City Run, whose questions the robots carry."""
    return stage in STAGES and run


def theme(r):
    """The theme of a lesson's run, from its topic; None if it has none."""
    table = THEME.get(r.get("ckey") if r["stage"] == "ks4" else r["stage"])
    if isinstance(table, str):
        return table
    return (table or {}).get(r["topic"].slug)


def _short(t):
    return len(_PLAIN(t)) <= ANSWER_MAX


def choices(st):
    """The quiz's pick one questions that fit on the card, as indices into
    City Run's list: [(question, [right answer, the wrong answers that fit])]."""
    out = []
    for i, (q, right, wrongs, why, code, lang) in enumerate(city_run.choices(st)):
        fit = [0] + [j + 1 for j, w in enumerate(wrongs) if _short(w)]
        if _short(right) and len(fit) >= 3:
            out.append((i, fit))
    return out


def picks(st):
    """This or That's questions that fit on the card, as indices into City Run's list."""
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
    it, so Self driving car and Self driving car are both right."""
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
    """Everything that stops this lesson's Block Arena being played fairly."""
    key, st = r["key"], r["stretch"]
    out = []
    look = theme(r)
    if look not in THEMES:
        out.append("%s: Block Arena has no theme for the topic %s" % (key, r["topic"].slug))
    n = counts(key, st)
    robots = n["c"] + n["p"] + n["m"] + n["f"] + n["r"]
    if robots < LEVELS * WAVES:
        out.append("%s: Block Arena has %d robot questions, %d needed" % (key, robots, LEVELS * WAVES))
    if n["y"] + n["k"] < LEVELS:
        out.append("%s: Block Arena has %d questions to type, one for each of its %d bosses needed"
                   % (key, n["y"] + n["k"], LEVELS))
    seen = set()
    for item in typed(st):
        # several ask "What is printed?" of different programs: a question is its words and its code together
        q = " ".join(_PLAIN(item["q"]).lower().split()) + "|" + item.get("c", "")
        if q in seen:
            out.append("%s: Block Arena would ask the same question twice: %s" % (key, item["q"]))
        seen.add(q)
        if len(_PLAIN(item["q"])) > QUESTION_MAX:
            out.append("%s: a Block Arena question is longer than %d characters: %s" % (key, QUESTION_MAX, item["q"]))
        if not item["a"] or not all(isinstance(a, str) and a.strip() for a in item["a"]):
            out.append("%s: a Block Arena question has no answer to accept: %s" % (key, item["q"]))
        elif len(item["a"][0]) > TYPED_MAX:
            out.append("%s: a Block Arena answer is longer than %d characters: %s" % (key, TYPED_MAX, item["a"][0]))
        if item["k"] == "w" and not re.fullmatch(r"[A-Z]{3,14}", item["a"][0]):
            out.append("%s: a Code Word word in Block Arena should be capital letters only: %s" % (key, item["a"][0]))
    pairs = brain_games.flash_pairs(key, st)
    for i, accept in terms(key, st):
        a, b = pairs[i]
        if len(_PLAIN(b)) > QUESTION_MAX:
            out.append("%s: a Block Arena clue is longer than %d characters: %s" % (key, QUESTION_MAX, b))
        if len(accept[0]) > TYPED_MAX:
            out.append("%s: a Block Arena answer is longer than %d characters: %s" % (key, TYPED_MAX, accept[0]))
    for a, b in pairs:
        if not _short(a):
            out.append("%s: a Memory Flash card is too long for a Block Arena answer: %s" % (key, a))
    return out


def check(records, has_arena):
    """records: the stretch pages; has_arena(r) says whether a page has Block
    Arena. Returns a list of problems, and proves that every lesson with
    games in a key stage it is for has it, and that no other lesson does."""
    out = []
    for t in THEMES:
        if len(set(ROUTE[t])) != LEVELS or not set(ROUTE[t]) <= set(MAPS) or t not in RIVALS:
            out.append("Block Arena's theme %s needs %d different maps and a kind of rival" % (t, LEVELS))
    if not 0 < GOALS[0] < GOALS[1] <= LEVELS * (WAVES + 1):
        out.append("Block Arena's diamonds need more right answers for three than for two, and no more than a run asks")
    for r in records:
        mine = r["stage"] in STAGES
        if has_arena(r):
            if not mine:
                out.append("%s: Block Arena is only for %s" % (r["key"], ", ".join(s.upper() for s in STAGES)))
            out += problems(r)
        elif mine and r["stretch"].words:
            out.append("%s: a lesson with games has no Block Arena" % r["key"])
    return out
