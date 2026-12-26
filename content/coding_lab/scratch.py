"""Coding Lab: how a Scratch task is written, and what its pictures show.

A Scratch task has a scene: a backdrop, sprites with their scripts, and
variables. Each can arrive or change at a step, so the scene knows how a
student's project looks at every point of the task. From that, each picture has
a recipe: the project as it stands, which part of the editor to show and what
to ring. tools/lab_shots/make.py opens the project in the real Scratch editor
and takes the picture. The build compares every picture with the recipe it was
taken from, so a task that changes cannot keep an old picture.
"""
import hashlib
import json
import os
import re

from . import blocks

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FOLDER = os.path.join(ROOT, "static", "img", "coding-lab")
INDEX = os.path.join(FOLDER, "pictures.json")
WEB = "/assets/img/coding-lab/"
END = 10 ** 6
LOOK = ("x", "y", "size", "direction", "style", "costume", "visible", "sounds")


class Sprite(object):
    """A sprite from the Scratch library. since is the step it is added in and
    gone the step it is deleted in; later is {step: what changes, such as its
    place}; name is what it is called in the project, when that differs; sounds
    are those added to it from the library."""

    def __init__(self, lib, code="", since=0, gone=None, name=None, later=None, **look):
        self.lib = lib
        self.name = name or lib
        self.code = code
        self.since = since
        self.gone = gone
        self.later = later or {}
        self.look = dict({"x": 0, "y": 0, "size": 100}, **look)
        bad = set(self.look) - set(LOOK)
        if bad:
            raise ValueError("a sprite has no %s" % ", ".join(bad))

    def at(self, k):
        look = dict(self.look)
        for n in sorted(self.later):
            if n <= k:
                look.update(self.later[n])
        return look


def cat(code="", **more):
    """The sprite every new Scratch project starts with."""
    return Sprite("Cat", code, name="Sprite1", **more)


class Scene(object):
    """sprites in the order they are listed; the backdrop arrives in step
    since, and more is {another backdrop: the step it is added in}; variables is
    {name: the step it is made in}."""

    def __init__(self, sprites, backdrop=None, since=1, variables=None, more=None):
        self.sprites = sprites
        self.backdrop = backdrop
        self.since = since
        self.more = more or {}
        self.variables = variables or {}

    def names(self, k):
        return [v for v, n in self.variables.items() if n <= k]

    def here(self, k):
        return [s for s in self.sprites if s.since <= k and (s.gone is None or s.gone > k)]

    def sprite(self, name):
        for s in self.sprites:
            if s.name == name:
                return s
        raise ValueError("no sprite called %s" % name)

    def at(self, k, code=True):
        """The project as it stands after step k. The backdrop added last is the
        one on the stage, as it is in Scratch."""
        drops = ([self.backdrop] if self.backdrop and self.since <= k else []) + [b for b, n in self.more.items() if n <= k]
        out = {"backdrop": drops[-1] if drops else None, "variables": self.names(k),
               "sprites": [dict(s.at(k), lib=s.lib, name=s.name, code=blocks.at_step(s.code, k)[0] if code else "") for s in self.here(k)]}
        return dict(out, backdrops=drops) if len(drops) > 1 else out


# --------------------------------------------------------------- pictures

class Pic(object):
    """One picture: what kind it is, how it is taken, what it is of."""

    def __init__(self, kind, alt=None, cap=None, **how):
        self.kind = kind
        self.alt = alt
        self.cap = cap
        self.how = how


def tour():
    return Pic("tour", "The Scratch editor with five parts numbered: 1 the colours the blocks are sorted by, 2 the blocks, "
                       "3 the space for your script, 4 the stage, 5 your sprites.",
               "1 colours, 2 blocks, 3 your script, 4 the stage, 5 your sprites")


def pick(kind, name, search=None):
    """The library window, with the search box and one card ringed."""
    s = search or name.lower()
    say = "The %s window: click %s." % (kind, name) if kind == "extension" else "The %s library: 1 type %s in the search box, 2 click %s." % (kind, s, name)
    return Pic("pick", say, library=kind, name=name, search=s)


def part(*names, **how):
    """Buttons and boxes of the editor, ringed: see PARTS."""
    alt, cap = how.pop("alt", None), how.pop("cap", None)
    return Pic("part", alt or "The Scratch editor: " + ", ".join(
        "%s%s" % ("%d " % i if len(names) > 1 else "", PARTS[n][0]) for i, n in enumerate(names, 1)) + ".", cap, names=list(names), **how)


# name: (what it is called in a description, the piece of the editor to show)
PARTS = {
    "flag": ("the green flag above the stage", "stage"),
    "backdrop": ("the Choose a Backdrop button, bottom right", "sprites"),
    "sprite": ("the Choose a Sprite button, at the bottom", "sprites"),
    "bin": ("the bin on the sprite's picture", "sprites"),
    "place": ("the x and y of the sprite, under the stage", "sprites"),
    "size": ("the Size box, under the stage", "sprites"),
    "extension": ("the Add Extension button, bottom left", "left"),
    "costumes": ("the Costumes tab, at the top", "top"),
    "sounds": ("the Sounds tab, at the top, and the Choose a Sound button, bottom left", "side"),
    "sprites": ("the stage, and your sprites under it", "right"),
}


def name_it(name):
    return Pic("dialog", "The New Variable window: 1 type %s, 2 click OK." % name, name=name)


def make_variable():
    return Pic("new", "Click Variables, then the Make a Variable button.", ops=["button:Make a Variable"])


def new(*ops, **how):
    """The block to drag, ringed in the palette, and where it goes. With no
    name it is the first new block of the step; several names ring them all."""
    return Pic("new", ops=list(ops), on=how.get("on"))


def find(op):
    """Only where a block is, for a student who places it alone."""
    return Pic("find", op=op)


def see(on=None, alt=None, code=None):
    """The script so far, with the parts to work out hidden; or, for a long
    script, only the piece of it given in code."""
    return Pic("see", alt, on=on, piece=code)


def stage(seconds, *events, **how):
    """The stage, some seconds after the flag or the other events."""
    return Pic("stage", how.pop("alt"), how.pop("cap", "You should see"), seconds=seconds, events=[list(e) for e in events] or [[0, "flag"]], **how)


def menu(text, **how):
    """The menu of a right click on a sprite's picture, with a choice ringed."""
    return Pic("menu", "The menu for a sprite: click %s." % text, text=text, **how)


def dial(on=None):
    """The circle that opens when the number in point in direction is clicked."""
    return Pic("dial", "The number in point in direction has been clicked, and a circle shows which way each number points: "
                       "0 is up, 90 is right, 180 is down and -90 is left.", on=on)


def film(seconds, still, *events, **how):
    """The finished project running, and the second its still picture is from.
    luck is what "random" gives, one number from 0 to 1 at a time."""
    return Pic("film", how.pop("alt"), seconds=seconds, still=still, events=[list(e) for e in events] or [[0, "flag"]], **how)


# ---------------------------------------------------- what is new in a step

def fresh(text, new_lines, names):
    """What a step adds to a script: (number of the block in reading order,
    slot or None, opcode or None, variable name or None) for each new block or
    changed value."""
    flat = [b for b in blocks.walk([x for s in blocks.parse(text, names) for x in s])]
    index = {id(b): i for i, b in enumerate(flat)}
    first = {}
    for i, b in enumerate(flat):
        first.setdefault(b.line, i)
    out = []

    def compare(b, old):
        for slot, (kind, menu_, v) in b.inputs.items():
            was = old.inputs[slot][2] if slot in old.inputs else None
            if isinstance(v, blocks.Block):
                if isinstance(was, blocks.Block) and was.op == v.op:
                    compare(v, was)
                else:
                    out.append((index[id(v)], None, v.op, None))
            elif v != was:
                var = isinstance(v, tuple)
                out.append((index[id(b)], slot, "data_variable" if var else None, v[1] if var else None))

    for n, old in new_lines:
        b = flat[first[n]]
        if old is None:
            out.append((first[n], None, b.op, None))
            continue
        wraps = b.shape in "cef"
        was = blocks.parse(old + ("\nend" if wraps else ""), names)[0][0]
        if was.op != b.op and not (wraps and was.op.startswith("control_if")):
            out.append((first[n], None, b.op, None))
        else:
            compare(b, was)
    return out


def _where(task, k, on):
    """The sprite a step is about: the one named, or the one with something new in it."""
    sc = task.scene
    if on:
        return sc.sprite(on)
    here = [s for s in sc.here(k) if s.code]
    for s in here:
        if blocks.at_step(s.code, k)[1]:
            return s
    return here[-1] if here else sc.here(k)[-1]


def _step_pics(task, k):
    """The pictures of one step: the ones it names, or the one that suits what
    is new in it."""
    step = task.steps[k - 1]
    if step.pics is not None:
        return step.pics
    s = _where(task, k, None)
    text, lines = blocks.at_step(s.code, k)
    got = fresh(text, lines, task.scene.names(k)) if lines else []
    if any(op for _, _, op, _ in got):
        return [new()]
    return [see()] if got else []


def recipe(task, k, pic):
    """(everything the picture depends on, its description)."""
    sc, how, kind = task.scene, pic.how, pic.kind
    r = {"v": 1, "kind": kind}
    if kind in ("pick", "dialog"):
        r.update(how)
        return r, pic.alt
    if kind == "find":
        r.update(op=how["op"], drawer=blocks.drawer(how["op"]), scene=dict(sc.at(k, code=False)))
        return r, "%s: %s." % (blocks.drawer(how["op"]), block_words(how["op"]))
    how = dict(how)
    if how.pop("before", False):
        k -= 1          # the editor as it is before the step is done
    r["scene"] = sc.at(END if kind == "film" else k)
    for name, code in how.pop("code", {}).items():
        next(s for s in r["scene"]["sprites"] if s["name"] == name)["code"] = code.strip("\n")
    if kind in ("tour", "part", "menu", "dial", "stage", "film"):
        r["sprite"] = _where(task, k, how.pop("on", None)).name
        r.update(how)
        return r, pic.alt
    s = _where(task, k, how.get("on"))
    if how.get("piece"):
        text = how["piece"].strip("\n")
        next(x for x in r["scene"]["sprites"] if x["name"] == s.name)["code"] = text
        return dict(r, sprite=s.name, rings=[]), pic.alt or "Part of the script: %s." % blocks.words(text)
    text, lines = blocks.at_step(s.code, k)
    got = fresh(text, lines, sc.names(k)) if lines else []
    r["sprite"] = s.name
    if kind == "see":
        r["rings"] = [[i, slot] for i, slot, op, _ in got if any(old is not None for _, old in lines)]
        return r, pic.alt or "The script: %s." % blocks.words(text)
    ops = how.get("ops") or [g[2] for g in got if g[2]][:1]
    if not ops:
        raise ValueError("step %d has no new block to show" % k)
    if ops[0].startswith("button:"):
        r.update(ops=[[ops[0], None]], drawer="Variables", rings=[], also=[])
        r["scene"] = sc.at(k - 1)
        return r, pic.alt
    names = {}
    for g in got:
        names.setdefault(g[2], g[3])
    if not all(op in names for op in ops) or len({blocks.drawer(op) for op in ops}) > 1:
        raise ValueError("step %d does not add %s from one drawer" % (k, ", ".join(ops)))
    r.update(ops=[[op, names[op]] for op in ops], drawer=blocks.drawer(ops[0]), rings=[[i, slot] for i, slot, op, _ in got if op in ops],
             also=[[i, slot] for i, slot, op, _ in got if op is None])
    said = ["the %s block" % (names[op] or block_words(op)) for op in ops]
    return r, "1 click %s, 2 drag %s to your script, 3 where it goes. The script is now: %s." % (
        blocks.drawer(ops[0]), " and ".join([", ".join(said[:-1]), said[-1]] if len(said) > 1 else said), blocks.words(text))


def block_words(op):
    """A block as it reads in the palette, for a description."""
    text = blocks.BY_OP[op][1]
    return re.sub(r"\s+", " ", re.sub(r"[\[(<][A-Z0-9_]+!?(~\w+)?[\])>]", " ", text)).strip()


def hint_recipe(task, hint):
    sc = task.scene.at(END, code=False)
    sc["sprites"] = [dict(s, code=hint.code.strip("\n")) if i == len(sc["sprites"]) - 1 else s for i, s in enumerate(sc["sprites"])]
    blocks.parse(hint.code, sc["variables"])
    return {"v": 1, "kind": "see", "scene": sc, "sprite": sc["sprites"][-1]["name"], "rings": []}, "Blocks: %s." % blocks.words(hint.code)


def key(r):
    return hashlib.sha256(json.dumps(r, sort_keys=True).encode("utf-8")).hexdigest()[:16]


def pictures(labs):
    """Every picture the labs need, as {key: (file name, recipe)}. The same
    picture used twice is taken once."""
    out = {}

    def want(name, got):
        r, alt = got
        k = key(r)
        if k not in out:
            out[k] = (name, r)
        return k

    for x in labs:
        for i, t in enumerate(x.tasks, 1):
            if t.tool != "scratch":
                continue
            base = "%s-%d" % (x.slug.replace("scratch-", ""), i)
            want(base + "-goal", recipe(t, END, t.goal))
            for n, s in enumerate(t.steps, 1):
                for j, p in enumerate(_step_pics(t, n), 1):
                    name = "%s-%s" % (p.how["library"], re.sub(r"[^a-z0-9]+", "-", p.how["name"].lower())) if p.kind == "pick" else "%s-step%d%s" % (base, n, "abcdef"[j - 1])
                    want(name, recipe(t, n, p))
            for j, h in enumerate(t.hints, 1):
                if h.code:
                    want("%s-hint%d" % (base, j), hint_recipe(t, h))
    return out


_index = None


def index():
    global _index
    if _index is None:
        _index = json.load(open(INDEX, encoding="utf-8")) if os.path.exists(INDEX) else {}
    return _index


def step_pictures(task, k):
    """[(picture's key, description, caption)] for a step."""
    return [(key(recipe(task, k, p)[0]), recipe(task, k, p)[1], p.cap) for p in _step_pics(task, k)]


# ------------------------------------------------------------------ checks

def check(where, task, model):
    """Problems with a Scratch task, apart from its pictures."""
    out = model.check_words(where, task)
    if not 3 <= len(task.steps) <= 9:
        out.append("%s: %d steps" % (where, len(task.steps)))
    if not 3 <= len(task.checks) <= 5:
        out.append("%s: %d checks" % (where, len(task.checks)))
    for s in task.scene.sprites:
        top = blocks.last_step(s.code)
        if top > len(task.steps) and not s.code.count("@%d" % top) == 0 and top < 90:
            out.append("%s: %s has a line in step %d of %d" % (where, s.name, top, len(task.steps)))
    for k in list(range(1, len(task.steps) + 1)) + [END]:
        try:
            for s in task.scene.here(k):
                blocks.parse(blocks.at_step(s.code, k)[0], task.scene.names(k))
            for p in _step_pics(task, k) if k != END else [task.goal]:
                recipe(task, k, p)
        except (blocks.ScratchError, ValueError, KeyError) as e:
            out.append("%s: step %s: %s" % (where, k, e))
    for h in task.hints:
        if h.code:
            try:
                hint_recipe(task, h)
            except (blocks.ScratchError, KeyError) as e:
                out.append("%s: a hint: %s" % (where, e))
    return out


def check_pictures(labs):
    """Pictures that are missing or were taken before a task changed."""
    have = index()
    out = []
    for k, (name, r) in pictures(labs).items():
        got = have.get(k)
        if not got:
            out.append("%s has no picture that matches the task: run tools/lab_shots/make.py" % name)
        elif not os.path.exists(os.path.join(FOLDER, got["file"])):
            out.append("%s is missing from static/img/coding-lab" % got["file"])
    return out
