"""Turbo Street: a street race from sunset into the night, where every
question is a gantry across the road's three lanes.

The student picks one of three cars and races the other two. Each question
hangs over the road on a gantry, one answer above each lane: drive under the
right one for a burst of nitro, under a wrong one and the car slides and
loses ground. A Sprint asks ten questions; a Grand Prix asks all fifty, in
five laps of ten.

Every Key Stage 3 lesson and every A Level topic has fifty questions of its
own, written for the race in content/ks3_stretch/ and content/ks5_stretch/, in
a module beside each unit's stretch tasks whose name ends in _race. Each question is (question, right answer, wrong answer,
wrong answer). They are new: none repeats a question the lesson's other
tasks already ask. Game text has no dashes, as in City Run, and an answer is
short enough to read at speed.

Key Stage 3 and A Level lessons have Turbo Street. A key stage joins by adding
it to STAGES and writing its questions.
"""
import re

from content import brain_games
from content.brain_games import DASH

STAGES = ("ks3", "ks5")
PER_LESSON = 50          # questions every lesson has
SPRINT = 10              # questions in a Sprint, and in each lap of a Grand Prix
LAPS = PER_LESSON // SPRINT
GOALS = (70, 90)         # the share of right answers, in percent, that wins two and three diamonds
QUESTION_MAX = 120       # characters, without the marks for code
ANSWER_MAX = 30
LONGEST_MOST = 20        # questions in a lesson whose right answer may be the longest of the three, or the shortest
CARS = ("Blue Comet", "Orange Blaze", "Lime Rocket")

_PLAIN = brain_games._plain
_SPACE = re.compile(r"\s+")


def norm(text):
    """Text as compared for repeats: no marks, one case, single spaces, no end stop."""
    return _SPACE.sub(" ", _PLAIN(text).lower()).strip().rstrip(".?!:")


def available(stage, st):
    """Whether a lesson has Turbo Street: its key stage races, and its questions are written."""
    return stage in STAGES and len(st.race) == PER_LESSON


def asked_elsewhere(st):
    """Every question, statement and answer the lesson's other tasks already
    show, as compared for repeats: a race question must not be one of them."""
    out = set()
    for b in st.blitz:
        out.add(norm(b.q))
    for w in list(st.short) + list(st.long):
        out.add(norm(w.q))
    for p in st.picks:
        out.add(norm(p.q))
    for b in st.bugs:
        out.update(norm(t) for t in list(b.truths) + [b.bug])
    for w in st.words:
        out.add(norm(w.clue))
    return out


def problems(key, st, seen):
    """Everything wrong with one lesson's questions. seen maps every race
    question already checked, as compared, to the lesson that asks it."""
    out = []
    if len(st.race) != PER_LESSON:
        out.append("%s: Turbo Street has %d questions, %d needed" % (key, len(st.race), PER_LESSON))
    elsewhere = asked_elsewhere(st)
    longest = most = least = 0
    for item in st.race:
        if len(item) != 4 or not all(isinstance(t, str) and t.strip() for t in item):
            out.append("%s: a Turbo Street question needs a question, a right answer and two wrong ones: %r"
                       % (key, item))
            continue
        q, right, w1, w2 = item
        for t in item:
            if DASH.search(t):
                out.append("%s: Turbo Street text has a dash: %s" % (key, t))
        if len(_PLAIN(q)) > QUESTION_MAX:
            out.append("%s: a Turbo Street question is longer than %d characters: %s" % (key, QUESTION_MAX, q))
        if not _PLAIN(q).endswith("?"):
            out.append("%s: a Turbo Street question should end with a question mark: %s" % (key, q))
        answers = [norm(t) for t in (right, w1, w2)]
        if len(set(answers)) != 3:
            out.append("%s: a Turbo Street question has the same answer twice: %s" % (key, q))
        for t in (right, w1, w2):
            if len(_PLAIN(t)) > ANSWER_MAX:
                out.append("%s: a Turbo Street answer is longer than %d characters: %s" % (key, ANSWER_MAX, t))
            if t.rstrip().endswith("."):
                out.append("%s: a Turbo Street answer ends with a full stop: %s" % (key, t))
        n = norm(q)
        if n in elsewhere:
            out.append("%s: a Turbo Street question repeats one the lesson already asks: %s" % (key, q))
        if n in seen:
            out.append("%s: a Turbo Street question is asked twice (also in %s): %s" % (key, seen[n], q))
        seen[n] = key
        # the right answer should not give itself away by being the longest
        if len(_PLAIN(right)) > 1.6 * max(len(_PLAIN(w1)), len(_PLAIN(w2))) + 4:
            longest += 1
        if len(_PLAIN(right)) > max(len(_PLAIN(w1)), len(_PLAIN(w2))):
            most += 1
        if len(_PLAIN(right)) < min(len(_PLAIN(w1)), len(_PLAIN(w2))):
            least += 1
    if longest > 6:
        out.append("%s: in %d Turbo Street questions the right answer is much the longest, 6 at most"
                   % (key, longest))
    if most > LONGEST_MOST:
        out.append("%s: in %d Turbo Street questions the right answer is the longest, %d at most"
                   % (key, most, LONGEST_MOST))
    if least > LONGEST_MOST:
        out.append("%s: in %d Turbo Street questions the right answer is the shortest, %d at most"
                   % (key, least, LONGEST_MOST))
    return out


def check(records, has_race, complete=True):
    """records: the stretch pages; has_race(r) says whether a page has the
    race. Returns a list of problems, and, once complete, proves that every
    lesson of a key stage in STAGES has it."""
    out = []
    if not 0 < GOALS[0] < GOALS[1] <= 100:
        out.append("Turbo Street's diamonds need a bigger share of right answers for three than for two")
    if PER_LESSON % SPRINT:
        out.append("Turbo Street's questions must split into whole laps of %d" % SPRINT)
    seen = {}
    for r in records:
        st = r["stretch"]
        if r["stage"] in STAGES:
            if st.race or (complete and st.words):
                out += problems(r["key"], st, seen)
        elif st.race:
            out.append("%s: Turbo Street is only for %s" % (r["key"], ", ".join(s.upper() for s in STAGES)))
        if has_race(r) and r["stage"] not in STAGES:
            out.append("%s: Turbo Street is only for %s" % (r["key"], ", ".join(s.upper() for s in STAGES)))
    return out
