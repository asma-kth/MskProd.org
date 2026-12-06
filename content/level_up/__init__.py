"""Level Up Your Answer: a writing challenge at the end of every Key Stage 3
lesson and every OCR J277 and AQA 8525 GCSE Computer Science lesson. The
Edexcel and Creative iMedia lessons do not have one.

Every lesson it covers has one challenge of its own, written from what that lesson
teaches: a mission title and a short scenario, a question with a command word,
three success criteria that belong to that question, the ideas a good answer
uses and acceptable alternatives, the misconceptions to watch for, optional
hints and sentence starters, a model answer, what makes the model good, and a
deeper follow up question. A lesson that ends a unit adds a boss challenge: an
unfamiliar scenario that asks for the same knowledge somewhere new.

static/js/levelup.js shows and runs a challenge. With no AI service set up it
gives guided self check feedback: Pixel looks for evidence of each criterion in
the student's own sentences, using the phrases and rules written here, and the
student checks that evidence for themselves. tools/check_levelup.mjs runs that
same engine over every challenge before the site is built: the model answer
must show all three criteria and no misconception, the typical first attempt
must not show them all, every misconception example must be caught, a list of
key words must not pass for an explanation, and a revision that adds the
missing idea must count as an improvement while one that adds nothing must not.

A criterion is one of these kinds:

  point    states a relevant idea: a sentence with one of `look`
  explain  develops the idea with a reason or a consequence: `look` and a
           reason word (because, so, this means...) in the same sentence or
           the one after it

  A point or explain criterion that asks for two things, such as what
  hardware is and an example of it, puts one in `look` and the other in
  `look2`: both must then be in the sentence or the one after it, and one
  alone is Developing.
  apply    ties the idea to the scenario: `look` and one of the challenge's
           `scene` words in the same sentence, or in two sentences joined by a
           reason word
  compare  compares the two sides directly: `look` (one side) and `look2` (the
           other) with a comparing word (whereas, but, than, more, faster...)
  judge    reaches a conclusion with a reason: a judgement word (recommend,
           should, best, overall...), one of `look` (the choice) and a reason
  balance  weighs both sides: `look` (one side) and `look2` (the other) with a
           contrast word (however, but, although, on the other hand...)

Phrases are matched on word stems, so "moving parts" also finds "moving part",
and a phrase may have a word or two inside it: "no moving parts" finds "no
actual moving parts". Text a student sees never has a dash in it, like all the
site's writing.
"""
import importlib
import re
from dataclasses import dataclass, field
from typing import List, Optional

from content.brain_games import DASH

# The command words a question may use, and the skill each one practises.
COMMANDS = {
    "Describe": "explain", "Explain": "explain",
    "Compare": "compare",
    "Justify": "justify", "Recommend": "justify", "Evaluate": "justify", "Discuss": "justify", "Assess": "justify",
}
SKILLS = {"explain": "Clear Explainer", "compare": "Strong Comparer", "justify": "Convincing Justifier"}
KINDS = ("point", "explain", "apply", "compare", "judge", "balance")

# The modules that hold the challenges, in teaching order.
MODULES = ("ks3_y7", "ks3_y8", "ks3_y9", "ks4_ocr", "ks4_aqa")

# The courses that have no Level Up challenges.
NOT_COVERED = ("ks4/edexcel/", "ks4/imedia/")


def covers(key):
    """Whether a stretch lesson should have a challenge."""
    return not key.startswith(NOT_COVERED)


@dataclass
class Crit:
    """One success criterion, written for its question."""
    kind: str
    text: str                 # what the student sees: specific to the question
    look: List[str]           # phrases that show the idea, the option, or one side
    good: str                 # the strength Pixel names when it finds the evidence
    next: str                 # the action, or a probing question, when there is no evidence
    dev: str = ""             # the action when the idea is there but not developed (defaults to next)
    look2: List[str] = field(default_factory=list)   # the other side, for compare and balance


@dataclass
class Mis:
    """A misconception: what a student who holds it might write, and how to find it."""
    text: str                 # the mistaken idea, for the feedback and the teacher's report
    find: List[List[str]]     # a sentence with a phrase from every group shows the misconception
    fix: str                  # the probing question or correction that leads the student to it
    unless: List[str] = field(default_factory=list)   # phrases that clear it, such as "not"
    example: str = ""         # a sentence that holds it: the checks prove it is found


@dataclass
class Challenge:
    key: str                  # the lesson's key, as the stretch pages name it
    mission: str              # the mission title
    scenario: str             # the short scenario, a client brief, or a problem
    question: str             # the question, with its command word first or near the start
    command: str              # Describe, Explain, Compare, Justify, Recommend, Evaluate, Discuss, Assess
    criteria: List[Crit]      # exactly three
    scene: List[str]          # words that tie an answer to the scenario
    ideas: List[str]          # the ideas a good answer uses
    alternatives: List[str]   # other answers that are also right
    misconceptions: List[Mis]
    hints: List[str]          # optional hint cards, in order
    starters: List[str]       # sentence starters
    model: str                # a model answer that meets all three criteria
    features: List[str]       # what makes the model answer work, for the student to spot
    followup: str             # a deeper question once the mission is done
    weak: str                 # a typical first attempt: the checks prove it does not meet them all
    scaffold: str = ""        # a smaller step, offered after repeated difficulty
    boss: Optional["Challenge"] = None
    is_boss: bool = False

    @property
    def skill(self):
        return COMMANDS[self.command]


def K(kind, text, look, good, next, dev="", look2=()):
    return Crit(kind, text, list(look), good, next, dev, list(look2))


def M(text, find, fix, unless=(), example=""):
    return Mis(text, [list(g) for g in find], fix, list(unless), example)


def C(key, mission, scenario, question, command, criteria, scene, ideas, alternatives, misconceptions,
      hints, starters, model, features, followup, weak, scaffold="", boss=None):
    return Challenge(key, mission, scenario, question, command, list(criteria), list(scene), list(ideas),
                     list(alternatives), list(misconceptions), list(hints), list(starters), model,
                     list(features), followup, weak, scaffold, boss)


def B(mission, scenario, question, command, criteria, scene, ideas, alternatives, misconceptions,
      hints, starters, model, features, followup, weak, scaffold=""):
    """A boss challenge: the same parts, in an unfamiliar scenario."""
    return Challenge("", mission, scenario, question, command, list(criteria), list(scene), list(ideas),
                     list(alternatives), list(misconceptions), list(hints), list(starters), model,
                     list(features), followup, weak, scaffold, None, True)


_CACHE = {}


def challenges():
    """Every challenge, by lesson key, in teaching order."""
    if not _CACHE:
        for name in MODULES:
            mod = importlib.import_module("content.level_up." + name)
            for ch in mod.CHALLENGES:
                if ch.key in _CACHE:
                    raise SystemExit("content/level_up/%s.py: %s has two challenges" % (name, ch.key))
                _CACHE[ch.key] = ch
                if ch.boss:
                    ch.boss.key = ch.key + "/boss"
    return _CACHE


def for_lesson(key):
    return challenges().get(key)


# ----------------------------------------------------------------- the checks

def _strings(ch):
    """Every piece of text a student can see, with where it came from."""
    yield "mission", ch.mission
    yield "scenario", ch.scenario
    yield "question", ch.question
    for i, c in enumerate(ch.criteria, 1):
        for name in ("text", "good", "next", "dev"):
            yield "criterion %d %s" % (i, name), getattr(c, name)
    for name in ("ideas", "alternatives", "hints", "starters", "features"):
        for s in getattr(ch, name):
            yield name, s
    for m in ch.misconceptions:
        yield "misconception", m.text
        yield "misconception fix", m.fix
    yield "model", ch.model
    yield "followup", ch.followup
    yield "scaffold", ch.scaffold


def _phrases(ch):
    for c in ch.criteria:
        for p in c.look + c.look2:
            yield p
    for p in ch.scene:
        yield p
    for m in ch.misconceptions:
        for g in m.find:
            for p in g:
                yield p
        for p in m.unless:
            yield p
        yield m.example
    yield ch.weak


NEEDS = {
    # a command word, and the kinds of criterion its question must assess
    "Explain": ("explain",), "Describe": ("point",), "Compare": ("compare",),
    "Justify": ("judge",), "Recommend": ("judge",), "Assess": ("judge",),
    "Evaluate": ("balance", "judge"), "Discuss": ("balance",),
}


def problems(ch, where):
    out = []

    def bad(msg):
        out.append("%s: %s" % (where, msg))

    if ch.command not in COMMANDS:
        bad("unknown command word %r" % ch.command)
    elif ch.command.lower() not in ch.question.lower():
        bad("the question does not use its command word, %s" % ch.command)
    if len(ch.criteria) != 3:
        bad("needs exactly three success criteria, has %d" % len(ch.criteria))
    kinds = [c.kind for c in ch.criteria]
    for k in kinds:
        if k not in KINDS:
            bad("unknown criterion kind %r" % k)
    for need in NEEDS.get(ch.command, ()):
        if need not in kinds:
            bad("a %s question needs a %s criterion" % (ch.command, need))
    for c in ch.criteria:
        if not c.look:
            bad("criterion %r has nothing to look for" % c.text[:40])
        if c.kind in ("compare", "balance") and not c.look2:
            bad("criterion %r needs look2, the other side" % c.text[:40])
    if not ch.scene and "apply" in kinds:
        bad("an apply criterion needs scene words")
    for name, lo, hi in (("hints", 2, 3), ("starters", 2, 3), ("features", 2, 4), ("ideas", 3, 8),
                         ("alternatives", 1, 5)):
        n = len(getattr(ch, name))
        if not lo <= n <= hi:
            bad("%s: %d, want %d to %d" % (name, n, lo, hi))
    if len(ch.misconceptions) < (1 if ch.is_boss else 2):
        bad("needs at least %d misconceptions" % (1 if ch.is_boss else 2))
    for m in ch.misconceptions:
        if not m.find or not all(m.find):
            bad("misconception %r has nothing to find" % m.text[:40])
        if not m.example:
            bad("misconception %r has no example" % m.text[:40])
    for name, text in _strings(ch):
        if not name.endswith(("scaffold", " dev")) and not (text or "").strip():
            bad("%s is empty" % name)
        if DASH.search(text or ""):
            bad("%s has a dash: %r" % (name, text[:60]))
    for p in _phrases(ch):
        if DASH.search(p or ""):
            bad("a phrase has a dash: %r" % p)
    if len(ch.mission) > 44:
        bad("mission title is long: %r" % ch.mission)
    if len(ch.scenario) > 460:
        bad("scenario is %d characters, keep it under 460" % len(ch.scenario))
    if not ch.question.rstrip().endswith(("?", ".")):
        bad("the question needs a full stop or a question mark")
    if ch.boss:
        if ch.is_boss:
            bad("a boss challenge cannot have a boss")
        out += problems(ch.boss, where + " boss")
    return out


def check(lesson_keys):
    """Every lesson has a challenge, and every challenge is whole."""
    have = challenges()
    out = []
    missing = [k for k in lesson_keys if k not in have]
    extra = [k for k in have if k not in lesson_keys]
    if missing:
        out.append("no Level Up challenge for: %s" % ", ".join(missing))
    if extra:
        out.append("Level Up challenges for lessons that do not exist: %s" % ", ".join(extra))
    for key, ch in have.items():
        out += problems(ch, "content/level_up %s" % key)
    if out:
        raise SystemExit("Level Up Your Answer:\n  " + "\n  ".join(out))


# ------------------------------------------------------------ what the page gets

def _crit(c):
    d = {"kind": c.kind, "t": c.text, "look": c.look, "good": c.good, "next": c.next, "dev": c.dev or c.next}
    if c.look2:
        d["look2"] = c.look2
    return d


def payload(ch, lesson):
    """The challenge as the page's script reads it."""
    d = {
        "k": ch.key, "lesson": lesson.get("title", ""), "where": lesson.get("where", ""),
        "url": lesson.get("url", ""), "notes": lesson.get("notes", ""), "stage": lesson.get("stage", ""),
        "m": ch.mission, "s": ch.scenario, "q": ch.question, "cmd": ch.command, "skill": ch.skill,
        "c": [_crit(c) for c in ch.criteria], "scene": ch.scene,
        "ideas": ch.ideas, "alts": ch.alternatives,
        "mis": [{"t": m.text, "find": m.find, "unless": m.unless, "fix": m.fix} for m in ch.misconceptions],
        "hints": ch.hints, "starts": ch.starters, "model": ch.model, "feat": ch.features,
        "follow": ch.followup, "scaf": ch.scaffold, "boss": None,
    }
    if ch.boss:
        b = payload(ch.boss, lesson)
        for k in ("lesson", "where", "url", "notes", "stage"):
            b.pop(k, None)
        d["boss"] = b
    return d


def tests(ch):
    """What tools/check_levelup.mjs needs to prove about one challenge."""
    d = {"key": ch.key, "model": ch.model, "weak": ch.weak,
         "mis": [m.example for m in ch.misconceptions]}
    if ch.boss:
        d["boss"] = tests(ch.boss)
    return d
