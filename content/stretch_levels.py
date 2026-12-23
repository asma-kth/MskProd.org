"""The five levels of every stretch game: what the harder ones ask.

Level 1 of each game is the game as the lesson defines it. The levels above it
are faster, give less help and ask more, and every level stops for a few short
answers that the student types. static/js/stretch.js sets the speed and the
help (RULES there); this module gathers the questions:

  short answers   the lesson's Recall Lab questions (content/recall/), which are
                  already graded Foundation, Core and Stretch and tested against
                  the marker, with the lesson's own terms, secret words and
                  type in questions
  extra pairs     two more for Memory Match and Memory Flash
  extra words     two more for Code Word
  extra choices   the topic page's quiz, at Key Stage 4 and A Level, for the
                  Quiz Blitz and This or That; at Key Stage 3 and A Level the
                  games use Turbo Street's questions for this

The extra pairs and words are in content/stretch_extra/, one file for each key
stage, and check() proves them by the same rules as the lesson's own. A lesson
whose Recall Lab bank is thin has more short answers there too. Each line is
one of
  P card :: its partner
  W WORD :: its clue
  S 2 question :: model answer :: phrase / phrase ; second point :: why :: wrong / wrong
  T 2 question :: answer / answer :: why
where the number is the difficulty, 1 to 3. An S answer is marked for its
points, like a written answer; a T answer has to be the answer typed.
"""
import glob
import os
import re

from mskbuild import markup, marker, recall, stretchcheck
from mskbuild.models import Pair, Word

from . import block_arena, brain_games, city_run, ks3

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stretch_extra")
LEVELS = 5
EXTRA_PAIRS = 2
EXTRA_WORDS = 2
ASK_MAX = 170        # characters in a short answer question
MODEL_MAX = 260      # characters in its model answer
NEED_MAX = 2         # mark points a one line answer can be asked for
DIFF = {"f": 1, "c": 2, "s": 3}
# How many short answers of each difficulty a lesson's page carries, at most,
# and the least it must have: easy ones, middling ones and hard ones
MOST = {1: 12, 2: 14, 3: 12}
LEAST = {1: 5, 2: 4, 3: 3}
CHOICE_MAX = 90      # characters on one of the extra questions' answers
CHOICE_LEAST = 3     # extra choice questions a Key Stage 4 or A Level lesson needs

# A Key Stage 3 lesson is one part of a topic, and so is each part of the
# topic's Recall Lab bank. They line up one to one, except here.
PARTS = {"using-computers/1": (0, 1), "using-computers/2": (2,), "using-computers/3": (3,)}

# How many short answers of each difficulty the printed sheet has
ON_PAPER = 4

_PLAIN = brain_games._plain
DASH = brain_games.DASH
_extra = None
_banks = None


def banks(records):
    """The Recall Lab bank of every topic on the stretch pages, read once.
    `records` is stretch_page.records, called only if they are not read yet."""
    global _banks
    if _banks is None:
        courses = [ks3.COURSE] + list({id(r["course"]): r["course"] for r in records() if r.get("course")}.values())
        _banks, _ = recall.load(courses)
    return _banks


def _read():
    """The extras by lesson key: {key: (pairs, words, short answers)}. A short
    answer is (difficulty, "m" or "t", question, model, points or answers,
    why, wrong phrases)."""
    global _extra
    if _extra is not None:
        return _extra
    out = {}
    for path in sorted(glob.glob(os.path.join(HERE, "*.txt"))):
        key = None
        with open(path, encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                line = line.rstrip("\n")
                where = "%s:%d" % (os.path.basename(path), n)
                if not line.strip() or line.startswith("#"):
                    continue
                if line.startswith("[") and line.endswith("]"):
                    key = line[1:-1]
                    if key in out:
                        raise SystemExit("%s: the lesson %s comes twice" % (where, key))
                    out[key] = ([], [], [])
                    continue
                kind, _, rest = line.partition(" ")
                parts = [p.strip() for p in rest.split(" :: ")]
                if key is None or not all(parts) or (kind, len(parts)) not in (
                        ("P", 2), ("W", 2), ("S", 4), ("S", 5), ("T", 3)):
                    raise SystemExit("%s: cannot read this line: %s" % (where, line))
                if kind == "P":
                    out[key][0].append(Pair(*parts))
                elif kind == "W":
                    out[key][1].append(Word(*parts))
                else:
                    if not re.match(r"[123] \S", parts[0]):
                        raise SystemExit("%s: a short answer starts with its difficulty, 1 to 3: %s" % (where, line))
                    d, q = int(parts[0][0]), parts[0][2:].strip()
                    if kind == "S":
                        points = [recall.phrasings(p) for p in parts[2].split(" ; ")]
                        wrong = recall.phrasings(parts[4]) if len(parts) == 5 else []
                        out[key][2].append((d, "m", q, parts[1], points, parts[3], wrong))
                    else:
                        out[key][2].append((d, "t", q, "", [a.strip() for a in parts[1].split(" / ")], parts[2], []))
    _extra = out
    return out


def pairs(key):
    return _read().get(key, ([], [], []))[0]


def words(key):
    return _read().get(key, ([], [], []))[1]


def written(key):
    return _read().get(key, ([], [], []))[2]


# ------------------------------------------------------------ short answers

def bank_id(r):
    """The Recall Lab bank for a lesson: its topic's."""
    return "ks3/" + r["topic"].slug if r["stage"] == "ks3" else r["lesson_url"].strip("/")


def _parts(r, bank):
    if r["stage"] != "ks3":
        return set(range(len(bank.subs)))
    return set(PARTS.get(r["key"], (r["n"] - 1,)))


def _fits(it):
    """Whether a Recall Lab question can be asked and answered in a line of
    text in the middle of a game."""
    if it.self_marked or it.kind == "exam" or "```" in it.q or "```" in it.a or "\n" in it.q.strip():
        return False
    if recall.need(it) > NEED_MAX or len(it.points) > 5:
        return False
    ask, model = recall.prompt_text(it.q), _PLAIN(it.a)
    if len(ask) > ASK_MAX or len(model) > MODEL_MAX:
        return False
    return not (DASH.search(ask) or DASH.search(model) or DASH.search(_PLAIN(it.e)))


def _spread(items, most):
    """Up to `most` of the items, taken in turn from each part of the topic
    and each kind of question, so no part and no kind crowds out the rest."""
    lanes = {}
    for it in items:
        lanes.setdefault(it.sub, {}).setdefault(it.kind, []).append(it)
    turn = []
    for sub in sorted(lanes):
        kinds = [lanes[sub][k] for k in sorted(lanes[sub])]
        row = []
        while any(kinds):
            for k in kinds:
                if k:
                    row.append(k.pop(0))
        turn.append(row)
    out = []
    while len(out) < most and any(turn):
        for row in turn:
            if row and len(out) < most:
                out.append(row.pop(0))
    return sorted(out, key=lambda it: it.n)


def recalled(r, have):
    """The lesson's Recall Lab questions that fit: {difficulty: [items]}."""
    bank = have.get(bank_id(r))
    if bank is None:
        return {1: [], 2: [], 3: []}
    want = _parts(r, bank)
    out = {}
    for f, d in DIFF.items():
        out[d] = _spread([it for it in bank.items if it.diff == f and it.sub in want and _fits(it)], MOST[d])
    return out


def _own(r):
    """The lesson's own questions with one typed answer: (difficulty,
    question, answers to accept, explanation, code, language)."""
    st, key = r["stretch"], r["key"]
    out = []
    ask = {"Term": "Which term means this?", "Protocol": "Which protocol does this job?",
           "Algorithm": "Which algorithm works like this?", "Stage": "Which stage is this?",
           "Component": "Which component does this job?", "Document": "Which document is this?",
           "Unit": "Which unit is this size?"}.get(st.pair_names[0])
    if ask:
        flash = brain_games.flash_pairs(key, st)
        for i, accept in block_arena.terms(key, st):
            out.append((1, "%s %s." % (ask, flash[i][1].rstrip(".")), accept, "", "", "python"))
    for item in block_arena.typed(st):
        if item["k"] == "w":
            out.append((1, "Type the word. %s" % item["q"], item["a"], "", "", "python"))
        else:
            out.append((2, item["q"], item["a"], item["x"], item.get("c", ""), item.get("lang", "python")))
    return out


def _quick(st):
    """The quiz's own short answers, for a lesson whose bank is short of hard
    questions: those that ask for one or two points."""
    return [w for w in st.short if w.marks <= NEED_MAX and not w.code and "```" not in w.model
            and len(_PLAIN(w.q)) <= ASK_MAX
            and not DASH.search(_PLAIN(w.q)) and not DASH.search(_PLAIN(w.model))]


def shorts(r, have, code):
    """The short answers the page carries. Each is
      {"d": 1 to 3, "k": "t", "q", "a": [answers], "x"?, "c"?}   one typed answer
      {"d": 1 to 3, "k": "m", "q", "p": [[phrasings]], "w"?, "nd"?, "m": the model answer, "x"?}
    `have` is banks(); `code` turns a program into HTML."""
    html = markup.inline
    out = []
    for d, kind, q, answer, points, why, wrong in written(r["key"]):
        rec = {"d": d, "k": kind, "q": html(q), "x": html(why)}
        if kind == "t":
            rec["a"] = points
        else:
            rec["p"], rec["m"] = points, html(answer)
            if wrong:
                rec["w"] = wrong
        out.append(rec)
    for d, q, accept, why, src, lang in _own(r):
        rec = {"d": d, "k": "t", "q": html(q), "a": accept}
        if why:
            rec["x"] = html(why)
        if src:
            rec["c"] = code(src, lang)
        out.append(rec)
    got = recalled(r, have)
    for d in (1, 2, 3):
        for it in got[d]:
            rec = {"d": d, "k": "m", "q": html(it.q), "p": recall._phrases(it), "m": html(it.a), "x": html(it.e)}
            wrong = [x for line in it.wrong for x in recall.phrasings(line)]
            if wrong:
                rec["w"] = wrong
            if recall.need(it) != len(it.points):
                rec["nd"] = recall.need(it)
            out.append(rec)
    if len(got[3]) < 6:
        for w in _quick(r["stretch"]):
            # the quiz marks these with the points' own wording too; here the phrasings must do on their own
            if sum(marker.hits(_PLAIN(w.model), [p.any for p in w.points], prompt=_PLAIN(w.q))) < w.marks:
                continue
            rec = {"d": 3, "k": "m", "q": html(w.q), "p": [p.any for p in w.points], "m": html(w.model)}
            if w.marks != len(w.points):
                rec["nd"] = w.marks
            out.append(rec)
    # a question that two of the sources ask is asked once: the first above wins
    seen, once = set(), []
    for rec in out:
        ask = " ".join(re.sub(r"<[^>]+>|[`*]", "", rec["q"]).lower().split()) + "|" + rec.get("c", "")
        if ask not in seen:
            seen.add(ask)
            once.append(rec)
    return once


# ------------------------------------------------------------ extra choices

_ALL = re.compile(r"\b(all|none|both|neither|either) (of )?(these|the above|the others|a and b|answers)\b", re.I)


def _key(text):
    return frozenset(re.findall(r"[a-z0-9]+", _PLAIN(text).lower()))


def choices(r):
    """The topic page's quiz questions that suit a tile and that the lesson's
    own games do not already ask: [(question, [right, wrong, ...], why)]."""
    if r["stage"] == "ks3":
        return []
    st = r["stretch"]
    asked = [_key(b.q) for b in st.blitz] + [_key(p.q) for p in st.picks]
    out = []
    for q in r["topic"].quiz:
        right = q.options[q.answer]
        opts = [right] + [o for i, o in enumerate(q.options) if i != q.answer]
        texts = [brain_games.clean(t) for t in [q.stem, q.explain] + opts]
        if None in texts or "\n" in q.stem.strip() or any(_ALL.search(o) for o in opts):
            continue
        if any(len(_PLAIN(o)) > CHOICE_MAX for o in opts) or len(_PLAIN(q.stem)) > stretchcheck.PICK_Q_MAX:
            continue
        me = _key(q.stem)
        if any(len(me & a) >= 0.8 * max(1, min(len(me), len(a))) for a in asked):
            continue
        out.append((texts[0], texts[2:], texts[1]))
    return out


# ------------------------------------------------------------------ the page

def payload(r, records, code):
    """What the lesson's page carries for its levels: the short answers (sa),
    the topic's key terms (kt), which the marker needs to see through a list of
    keywords, the extra pairs (xp) and words (xw) and the extra choices (xq)."""
    key = r["key"]
    out = {"sa": shorts(r, banks(records), code), "kt": recall._terms(r["topic"]),
           "xp": [{"a": markup.inline(p.a), "b": markup.inline(p.b)} for p in pairs(key)],
           "xw": [{"w": w.word, "c": markup.inline(w.clue)} for w in words(key)]}
    more = choices(r)
    if more:
        out["xq"] = [{"q": markup.inline(q), "o": [markup.inline(o) for o in opts], "x": markup.inline(why)}
                     for q, opts, why in more]
    return out


def on_paper(r, records):
    """The sheet's short answers: the first few of each difficulty that need no
    program, easiest first."""
    out, have = [], shorts(r, banks(records), lambda c, lang: c)
    for d in (1, 2, 3):
        out += [x for x in have if x["d"] == d and x["k"] == "m"][:ON_PAPER]
    return out


# ------------------------------------------------------------------- checks

def _terms_used(text):
    return [w for w in re.findall(r"[a-z]{4,}", text.lower())]


def problems(r, have):
    key, st = r["key"], r["stretch"]
    out = []
    more, extra = pairs(key), words(key)
    if len(more) != EXTRA_PAIRS or len(extra) != EXTRA_WORDS:
        return ["%s: %d extra pairs and %d extra words, expected %d and %d"
                % (key, len(more), len(extra), EXTRA_PAIRS, EXTRA_WORDS)]
    if r["stage"] == "ks3":
        sec = next(s for s in r["topic"].sections if s.title == st.lesson)
        used = stretchcheck.lesson_words(sec, st)
    else:
        used = stretchcheck.topic_words(r["topic"], st)
    # every link, bug and word the lesson's games use counts as taught, too
    for g in st.groups:
        used |= set(re.findall(r"[a-z]+", (g.name + " " + " ".join(g.tiles)).lower()))
    for b in st.bugs:
        used |= set(re.findall(r"[a-z]+", (" ".join(b.truths) + " " + b.fix).lower()))

    # ----- pairs: all of them on the table at once
    table = list(st.pairs) + more
    for side, limit in (("a", stretchcheck.CARD_A_MAX), ("b", stretchcheck.CARD_B_MAX)):
        texts = [_PLAIN(getattr(p, side)).lower() for p in table]
        if len(set(texts)) != len(texts):
            out.append("%s: with the extra pairs, two cards say the same thing: %s"
                       % (key, "; ".join(sorted(t for t in texts if texts.count(t) > 1))))
        for p in more:
            t = _PLAIN(getattr(p, side))
            if len(t) > limit:
                out.append("%s: an extra card is %d characters, at most %d: %s" % (key, len(t), limit, t))
            if DASH.search(t):
                out.append("%s: an extra card has a dash: %s" % (key, t))
    for p in more:
        a, b = _PLAIN(p.a).lower(), _PLAIN(p.b).lower()
        if re.match(r"^[a-z][a-z ]*$", a) and re.search(r"\b%s\b" % re.escape(a), b):
            out.append("%s: the extra card %r gives itself away: %s" % (key, p.a, p.b))
        for w in _terms_used(p.a) if "`" not in p.a else []:
            if not (stretchcheck._forms(w) & used):
                out.append("%s: the extra pair %r uses %r, which this lesson does not" % (key, p.a, w))

    # ----- words
    mine = {w.word for w in st.words}
    for w in extra:
        if not re.fullmatch(r"[A-Z]+", w.word) or not stretchcheck.WORD_LEN[0] <= len(w.word) <= stretchcheck.WORD_LEN[1]:
            out.append("%s: the extra word %r must be %d to %d capital letters" % ((key, w.word) + tuple(stretchcheck.WORD_LEN)))
        if w.word in mine:
            out.append("%s: the extra word %s is already in Code Word" % (key, w.word))
        mine.add(w.word)
        out += stretchcheck._sentence_problems(key, "the clue for %s" % w.word, w.clue, stretchcheck.CLUE_MAX)
        if w.word.lower() in _PLAIN(w.clue).lower():
            out.append("%s: the clue for %s contains the word itself: %s" % (key, w.word, w.clue))
        if not (stretchcheck._forms(w.word) & used):
            out.append("%s: %s is not a word this lesson uses" % (key, w.word))

    # ----- short answers
    n = {1: 0, 2: 0, 3: 0}
    for d, kind, q, answer, points, why, wrong in written(key):
        for t in (q, answer, why):
            if DASH.search(_PLAIN(t)):
                out.append("%s: a short answer has a dash: %s" % (key, t))
        if len(_PLAIN(q)) > ASK_MAX or len(_PLAIN(answer)) > MODEL_MAX:
            out.append("%s: a short answer is too long: %s" % (key, q))
        if kind == "m":
            if not all(marker.hits(_PLAIN(answer), points, prompt=_PLAIN(q))):
                out.append("%s: the model answer does not earn every point: %s" % (key, q))
            if any(marker.hits(_PLAIN(q), points)) and not re.search(r"\bor\b", q):
                out.append("%s: the question gives its own answer away: %s" % (key, q))
            if wrong and marker.hits(_PLAIN(answer), [wrong])[0]:
                out.append("%s: the model answer counts as a wrong one: %s" % (key, q))
    for rec in shorts(r, have, lambda c, lang: c):
        n[rec["d"]] += 1
        if rec["k"] == "t" and not rec["a"]:
            out.append("%s: a short answer has nothing to accept: %s" % (key, rec["q"]))
        if rec["k"] == "m" and not (rec["p"] and all(rec["p"]) and rec["m"]):
            out.append("%s: a short answer has no mark points or no model answer: %s" % (key, rec["q"]))
    for d, least in LEAST.items():
        if n[d] < least:
            out.append("%s: only %d short answers of difficulty %d, at least %d needed" % (key, n[d], d, least))

    # ----- extra choices
    if r["stage"] != "ks3" and not st.race and len(choices(r)) < CHOICE_LEAST:
        out.append("%s: only %d extra choice questions, at least %d needed" % (key, len(choices(r)), CHOICE_LEAST))
    return out


def check(records):
    out, have, every = [], banks(records), records()
    keys = {r["key"] for r in every}
    for key in _read():
        if key not in keys:
            out.append("content/stretch_extra names a lesson that does not exist: %s" % key)
    for r in every:
        out += problems(r, have)
    return out
