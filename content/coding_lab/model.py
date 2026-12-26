"""What a Coding Lab is made of, and the rules every task must keep.

A lab belongs to one lesson (one section of a Key Stage 3 topic page) and has
seven tasks. The first five each give less help than the one before, and the
last two are longer:

    1 Step by step      every line or block is pictured
    2 Fill the gaps     the picture hides the parts to work out
    3 Change it         a finished example, then changes to make to it
    4 Build it          the steps in words, with a picture of each result
    5 Challenge         what it must do, with hints to open if stuck
    6 Big project       a longer program, built like Task 4 in more steps, with
                        each new idea pictured in another program
    7 Expert challenge  the hardest: what it must do, with hints, like Task 5

Python tasks are written as one program whose lines are marked with the step
that adds them (#@2), or the steps they are there for (#@2-5, for a line a later
step replaces). A line without a mark joins in with the line before it. A gap is written {{like this}} and a red ring «like this».
Everything a page shows is worked out from that program: the picture of the
code so far, and what it really prints when it is run.
"""
import re

from . import blocks, runner

LEVELS = ["Step by step", "Fill the gaps", "Change it", "Build it", "Challenge", "Big project", "Expert challenge"]
BRIEF = (4, 6)          # the levels, counted from 0, that say what to make and leave how to the student
MARK = re.compile(r"\s*#@(\d+)(?:-(\d+))?\s*$")
GAP = re.compile(r"\{\{(.*?)\}\}")
RING = re.compile(r"«(.*?)»")


class S(object):
    """One step: a sentence, and what to picture under it.

    run   what to type when the program is run, to picture the screen it gives
          ([] for a program that asks nothing, a list of lists for several runs)
    code  True pictures the code so far, False hides it (each level of task has
          its own default), "example" pictures the task's example, and any other
          text pictures that code
    on    "example" to run the example instead of the program so far
    files True pictures the files the program made
    given the files this run finds, when they are not the task's own
    pics  the pictures of a Scratch step (see scratch.py)
    fails True where the run is meant to stop with an error"""

    def __init__(self, text, run=None, code=None, pics=None, on=None, files=False, given=None, fails=False):
        self.text = text
        self.runs = None if run is None else run if run and isinstance(run[0], list) else [run]
        self.code = code
        self.pics = pics        # Scratch: None pictures what is new, a list says exactly what
        self.on = on
        self.files = files
        self.given = given
        self.fails = fails


class C(object):
    """One thing on the "Done when" list, with how it is proven.

    say is the line on the list, tip is what to try when it is not met, and
    the rest is one test, or tests=[...] for several (see runner._passes)."""

    def __init__(self, say, tip, tests=None, **test):
        self.say = say
        self.tip = tip
        self.tests = tests if tests is not None else [test]

    def data(self):
        return {"tests": self.tests}


class H(object):
    """A hint: a sentence, and perhaps a few lines that show the pattern. run is
    what to type into those lines, to picture what they print as well."""

    def __init__(self, text, code=None, run=None):
        self.text = text
        self.code = clean(code) if code else None
        self.run = run


def clean(text):
    lines = (text or "").strip("\n").split("\n")
    pads = [len(x) - len(x.lstrip()) for x in lines if x.strip()]
    cut = min(pads) if pads else 0
    return "\n".join(x[cut:].rstrip() for x in lines)


def at_step(code, k):
    """The program after step k: its lines, as (text, is it new in this step)."""
    out, last, until = [], 1, None
    for line in clean(code).split("\n"):
        m = MARK.search(line)
        if m:
            last, until = int(m.group(1)), int(m.group(2)) if m.group(2) else None
        if last <= k and (until is None or k <= until):
            out.append((MARK.sub("", line), last == k and bool(line.strip())))
    while out and not out[-1][0].strip():
        out.pop()
    return out


def plain(text):
    """Code without its step marks, gaps filled in and rings taken off."""
    text = "\n".join(x for x, _ in at_step(text, 10 ** 6))
    return RING.sub(r"\1", GAP.sub(r"\1", text)).rstrip()


class PyTask(object):
    """A Python task. code is the program its steps build; answer is a program
    that does the whole task, where the last step asks students to make it their
    own (otherwise code is the answer); right are other programs that must pass
    too; wrong are (program, number of the check it must fail, counting from 1).
    example is the program a "Change it" task starts from, and demo what to type
    for the picture of the finished program: the answer, when there is one, or
    with goal="steps" the program just as the steps leave it."""

    tool = "python"

    def __init__(self, title, mission, code, steps, checks, demo=(), hints=(), example=None, answer=None, right=(), wrong=(),
                 files=None, seed=3, random=None, goal="answer"):
        self.title = title
        self.mission = mission
        self.code = clean(code)
        self.steps = steps
        self.checks = checks
        self.demo = list(demo)
        self.hints = list(hints)
        self.example = clean(example) if example else None
        self.right = [clean(x) for x in right]
        self.wrong = [(clean(x), n) for x, n in wrong]
        self.files = files or {}
        self.seed = seed
        self.random = random
        self.goal = goal
        self.answer = clean(answer) if answer else None

    def final(self):
        """The program the steps build."""
        return plain(self.code)

    def model(self):
        """A program that does the whole task."""
        return self.answer or self.final()

    def step_code(self, k):
        return at_step(self.code, k)


class ScTask(object):
    """A Scratch task: a scene (see scratch.py), steps, a list to tick and the
    rules that prove a saved project."""

    tool = "scratch"

    def __init__(self, title, mission, scene, steps, checks, goal, hints=(), wrong=()):
        self.title = title
        self.mission = mission
        self.scene = scene
        self.steps = steps
        self.checks = checks
        self.goal = goal
        self.hints = list(hints)
        self.wrong = list(wrong)


class Lab(object):
    """Seven tasks for one lesson. topic and lesson are the slug and the section
    title of the Key Stage 3 page the lab follows."""

    def __init__(self, slug, topic, lesson, year, tool, tasks, lead):
        self.slug = slug
        self.topic = topic
        self.lesson = lesson
        self.year = year
        self.tool = tool
        self.tasks = tasks
        self.lead = lead

    @property
    def url(self):
        return "/coding-lab/%s/" % self.slug


# ----------------------------------------------------------------- running

def run(src, typed=(), files=None, seed=3, forced=None, home=None):
    """What a program shows, as [(kind, text)], and how it ended."""
    left = list(typed)

    def pick(*_):
        return left.pop(0) if left else None
    r = runner.Run(src, pick=pick, files=files, seed=seed, forced=forced, max_steps=200000, home=home)
    res = r.go()
    return r.console(), res


# ------------------------------------------------------------------- rules

DASH = re.compile(r"[‐-―−]|(?<=\w)-(?=\w)|\s-\s")
CODE = re.compile(r"`[^`]*`")


def prose(task):
    """Every sentence of a task that a student reads."""
    yield task.title
    yield task.mission
    for s in task.steps:
        yield s.text
    for c in task.checks:
        yield c.say
        yield c.tip
    for h in task.hints:
        yield h.text


def check_words(where, task):
    out = []
    for t in prose(task):
        bare = CODE.sub("", t)
        if DASH.search(bare):
            out.append("%s: a dash in %r" % (where, t))
        if len(re.findall(r"\w+", t)) > 34:
            out.append("%s: too long for one step (%d words): %r" % (where, len(re.findall(r"\w+", t)), t[:80]))
        if t.count("`") % 2 or t.count("**") % 2:
            out.append("%s: an unclosed mark in %r" % (where, t))
    return out


def check_python(where, task, home):
    out = check_words(where, task)
    data = [c.data() for c in task.checks]
    if not 3 <= len(task.steps) <= 9:
        out.append("%s: %d steps" % (where, len(task.steps)))
    if not 2 <= len(task.checks) <= 6:
        out.append("%s: %d checks" % (where, len(task.checks)))
    if not task.wrong:
        out.append("%s: no wrong program to prove the checks with" % where)
    top = max([int(n) for n in re.findall(r"#@(?:\d+-)?(\d+)", task.code)] or [1])
    if top > len(task.steps):
        out.append("%s: a line joins in step %d of %d" % (where, top, len(task.steps)))
    for label, src in [("the model answer", task.model())] + [("right answer %d" % (i + 1), x) for i, x in enumerate(task.right)]:
        got = runner.mark(src, data, home)
        if got["error"]:
            out.append("%s: %s does not run: %s" % (where, label, got["error"]))
        for i, r in enumerate(got["results"]):
            if not r["ok"]:
                out.append("%s: %s fails check %d (%s): %s" % (where, label, i + 1, task.checks[i].say, r["why"]))
    for i, (src, n) in enumerate(task.wrong):
        got = runner.mark(src, data, home)
        if got["results"][n - 1]["ok"]:
            out.append("%s: wrong answer %d passes check %d (%s)" % (where, i + 1, n, task.checks[n - 1].say))
    for i in range(len(task.checks)):
        if not any(n == i + 1 for _, n in task.wrong):
            out.append("%s: no wrong program for check %d (%s)" % (where, i + 1, task.checks[i].say))
    # every pictured run must work, or stop in the way the step says it does
    screen, res = run(task.model(), task.demo, task.files, task.seed, task.random, home)
    if res["end"] != "done":
        out.append("%s: the finished program ends with %r when shown with %r" % (where, res, task.demo))
    for k, s in enumerate(task.steps, 1):
        for typed in s.runs or []:
            screen, res = run(task.example if s.on == "example" else plain("\n".join(x for x, _ in task.step_code(k))),
                              typed, task.files if s.given is None else s.given, task.seed, task.random, home)
            if res["end"] == "wait":
                out.append("%s: step %d asks for more than %r" % (where, k, typed))
            if res["end"] == "error" and not s.fails:
                out.append("%s: step %d stops with %r" % (where, k, res["error"]))
            if res["end"] == "done" and s.fails:
                out.append("%s: step %d should show an error and does not" % (where, k))
        for line, _ in task.step_code(k):
            if len(line.replace("{{", "").replace("}}", "").replace("«", "").replace("»", "")) > 62:
                out.append("%s: step %d has a line too long for its picture: %r" % (where, k, line))
    for h in task.hints:
        if h.code:
            try:
                compile(plain(h.code), "hint", "exec")
            except SyntaxError as e:
                out.append("%s: a hint does not compile: %s" % (where, e))
                continue
            if h.run is not None:
                screen, res = run(plain(h.code), h.run, None, task.seed, None, home)
                if res["end"] != "done":
                    out.append("%s: a hint's program ends with %r" % (where, res))
    return out


def ring_off(text):
    return RING.sub(r"\1", text)


__all__ = ["S", "C", "H", "PyTask", "ScTask", "Lab", "LEVELS", "run", "blocks", "runner", "clean", "plain"]
