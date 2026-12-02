"""Running the Coding Club's programs while the site is built.

Every program on a club page is run here, so a mistake in one stops the
build rather than reaching a student. What a program does is recorded, and
the pictures on the pages are drawn from that record: the turtle's drawing,
the tkinter window and the micro:bit's lights.

The turtle and tkinter come from static/py, the same files the runner in
the browser uses. The micro:bit is simulated here: its clock moves on only
when the program sleeps, scrolls, plays a note or reads a sensor, so a
program with a forever loop is simply stopped when the clock reaches the end
of the scene being pictured.
"""
import builtins
import importlib.util
import os
import random
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PY = os.path.join(ROOT, "static", "py")


class ProgramError(Exception):
    """A club program that does not run."""


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(PY, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    saved = sys.modules.get(name)
    sys.modules[name] = mod
    try:
        spec.loader.exec_module(mod)
    finally:
        if saved is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = saved
    return mod


_MODS = {}


def module(name):
    if name not in _MODS:
        _MODS[name] = _load(name)
    return _MODS[name]


def _exec(code, where, mods, inputs=(), seed=7):
    """Run a program with these modules in place of Python's own."""
    saved = {k: sys.modules.get(k) for k in mods}
    sys.modules.update(mods)
    feed = list(inputs)

    def fake_input(prompt=""):
        if not feed:
            raise ProgramError("%s asked for input() with no answer given to it" % where)
        return feed.pop(0)

    state = random.getstate()
    random.seed(seed)
    g = {"__name__": "__main__", "input": fake_input, "print": lambda *a, **k: None, "open": _files()}
    try:
        exec(compile(code, where, "exec"), g)
    finally:
        random.setstate(state)
        for k, v in saved.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
    return g


def _files():
    """open() for a program run while the site is built: its files live in
    memory, so a program that saves a high score never writes to the disk."""
    import io
    store = {}

    class File(io.StringIO):
        def __init__(self, name, mode):
            self.name, self.mode = name, mode
            io.StringIO.__init__(self, store.get(name, "") if mode[0] in "ra" else "")
            if mode[0] == "a":
                self.seek(0, 2)

        def close(self):
            if self.mode[0] in "wa" and not self.closed:
                store[self.name] = self.getvalue()
            io.StringIO.close(self)

        def __exit__(self, *exc):
            self.close()

    def fake_open(name, mode="r", *args, **kw):
        name = str(name)
        if mode[0] == "r" and name not in store:
            raise FileNotFoundError(2, "No such file or directory", name)
        if "b" in mode:
            raise ProgramError("club programs open text files only")
        return File(name, mode)

    return fake_open


def check_syntax(code, where):
    try:
        compile(code, where, "exec")
    except SyntaxError as e:
        raise ProgramError("%s: %s on line %s" % (where, e.msg, e.lineno))


# ------------------------------------------------------------------ turtle

def run_turtle(code, where, inputs=(), seed=7):
    """What a turtle program draws: the record the pictures are made from."""
    t = module("turtle")
    t._start()
    try:
        _exec(code, where, {"turtle": t}, inputs, seed)
    except ProgramError:
        raise
    except Exception as e:
        raise ProgramError("%s stopped with %s: %s" % (where, type(e).__name__, e))
    return t._record()


# ----------------------------------------------------------------- tkinter

def run_tk(code, where, actions=(), inputs=(), seed=7):
    """The windows a tkinter program opens, after the actions are done:
    ("press", button text), ("type", box number, text), ("fire", n) runs the
    first n timers, ("run", ms) lets ms milliseconds of timers fire in time
    order, ("key", keysym) and ("release", keysym) press and let go of a key,
    and ("click", x, y) or ("click", x, y, 3) clicks the canvas there. For
    pictures of games in play, "drive" and "play" act as a player would.
    Returns (html of the windows, the pop up boxes shown)."""
    tk = module("tkinter")
    tk._start()
    mods = {"tkinter": tk, "tkinter.constants": tk}
    mods.update({"tkinter." + sub: getattr(tk, sub) for sub in ("messagebox", "simpledialog", "font", "ttk")})
    saved = {k: sys.modules.get(k) for k in mods}
    state = random.getstate()
    try:
        g = _exec(code, where, mods, inputs, seed)
        sys.modules.update(mods)
        # what the timers and keys do is as repeatable as the program itself
        random.seed(seed + 1)

        def do(act):
            if act[0] == "press":
                tk._press(act[1])
            elif act[0] == "type":
                tk._type_into(act[1], act[2])
            elif act[0] == "fire":
                for _ in range(act[1]):
                    if not tk._STATE["timers"]:
                        break
                    tk._fire(sorted(tk._STATE["timers"], key=lambda k: int(k.split("#")[1]))[0])
            elif act[0] == "run":
                tk._run(act[1])
            elif act[0] == "key":
                tk._key("", act[1], act[2] if len(act) > 2 else (act[1] if len(act[1]) == 1 else ""))
            elif act[0] == "release":
                tk._keyup(act[1])
            elif act[0] == "click":
                tk._canvas_click("", act[1], act[2], act[3] if len(act) > 3 else 1)
            elif act[0] == "drive":
                # ("drive", ms, condition, keysym): for the pictures only, play for ms
                # milliseconds, tapping the key whenever the condition about the
                # program's own variables is true, as a player would
                for _ in range(int(act[1]) // 30):
                    if eval(act[2], g):
                        tk._key("", act[3], " " if act[3] == "space" else "")
                        tk._keyup(act[3])
                    tk._run(30)
            elif act[0] == "play":
                # ("play", turns, chooser, ms): for the pictures only, take turns as a
                # player would: chooser looks at the program's variables and gives the
                # next turn's actions, or None when there is no move to make
                for _ in range(act[1]):
                    turn = act[2](g)
                    if not turn:
                        break
                    for a in turn:
                        do(a)
                    tk._run(act[3])
            else:
                raise ProgramError("%s: unknown action %r" % (where, act))

        for act in actions:
            do(act)
    except ProgramError:
        raise
    except Exception as e:
        raise ProgramError("%s stopped with %s: %s" % (where, type(e).__name__, e))
    finally:
        random.setstate(state)
        for k, v in saved.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
    if tk._notes():
        raise ProgramError("%s: %s" % (where, "; ".join(tk._notes())))
    return tk._html(False), tk._dialogs()


# ---------------------------------------------------------------- micro:bit

# The micro:bit's built in pictures, row by row, brightness 0 to 9.
IMAGES = {
    "HEART": "09090:99999:99999:09990:00900", "HEART_SMALL": "00000:09090:09990:00900:00000",
    "HAPPY": "00000:09090:00000:90009:09990", "SMILE": "00000:00000:00000:90009:09990",
    "SAD": "00000:09090:00000:09990:90009", "CONFUSED": "00000:09090:00000:09090:90909",
    "ANGRY": "90009:09090:00000:99999:90909", "ASLEEP": "00000:99099:00000:09990:00000",
    "SURPRISED": "09090:00000:00900:09090:00900", "SILLY": "90009:00000:99999:00909:00999",
    "FABULOUS": "99999:99099:00000:09090:09990", "MEH": "09090:00000:00090:00900:09000",
    "YES": "00000:00009:00090:90900:09000", "NO": "90009:09090:00900:09090:90009",
    "TRIANGLE": "00000:00900:09090:99999:00000", "TRIANGLE_LEFT": "90000:99000:90900:90090:99999",
    "CHESSBOARD": "09090:90909:09090:90909:09090", "DIAMOND": "00900:09090:90009:09090:00900",
    "DIAMOND_SMALL": "00000:00900:09090:00900:00000", "SQUARE": "99999:90009:90009:90009:99999",
    "SQUARE_SMALL": "00000:09990:09090:09990:00000", "RABBIT": "90900:90900:99990:99090:99990",
    "COW": "90009:90009:99999:09990:00900", "MUSIC_CROTCHET": "00900:00900:00900:99900:99900",
    "MUSIC_QUAVER": "00900:00990:00909:99900:99900", "MUSIC_QUAVERS": "09999:09009:09009:99099:99099",
    "PITCHFORK": "90909:90909:99999:00900:00900", "XMAS": "00900:09990:00900:09990:99999",
    "PACMAN": "09999:99090:99900:99990:09999", "TARGET": "00900:09990:99099:09990:00900",
    "TSHIRT": "99099:99999:09990:09990:09990", "ROLLERSKATE": "00099:00099:99999:99999:09090",
    "DUCK": "09900:99900:09999:09990:00000", "HOUSE": "00900:09990:99999:09990:09090",
    "TORTOISE": "00000:09990:99999:09090:00000", "BUTTERFLY": "99099:99999:00900:99999:99099",
    "STICKFIGURE": "00900:99999:00900:09090:90009", "GHOST": "99999:90909:99999:99999:90909",
    "SWORD": "00900:00900:00900:09990:00900", "GIRAFFE": "99000:09000:09000:09990:09090",
    "SKULL": "09990:90909:99999:09990:09990", "UMBRELLA": "09990:99999:00900:90900:09900",
    "SNAKE": "99000:99099:09090:09990:00000", "SCISSORS": "99009:99090:00900:99090:99009",
    "ARROW_N": "00900:09990:90909:00900:00900", "ARROW_NE": "00999:00099:00909:09000:90000",
    "ARROW_E": "00900:00090:99999:00090:00900", "ARROW_SE": "90000:09000:00909:00099:00999",
    "ARROW_S": "00900:00900:90909:09990:00900", "ARROW_SW": "00009:00090:90900:99000:99900",
    "ARROW_W": "00900:09000:99999:09000:00900", "ARROW_NW": "99900:99000:90900:00090:00009",
}
for _h in range(12):
    _hand = [(0, 2), (0, 3), (1, 4), (2, 4), (3, 4), (4, 3), (4, 2), (4, 1), (3, 0), (2, 0), (1, 0), (0, 1)][_h]
    _rows = [["0"] * 5 for _ in range(5)]
    _rows[2][2] = "9"
    _rows[_hand[0]][_hand[1]] = "9"
    IMAGES["CLOCK%d" % (12 if _h == 0 else _h)] = ":".join("".join(r) for r in _rows)

# A 5 by 5 font in the style of the micro:bit's own, for the letters a
# program shows or scrolls. Each glyph is five rows of five columns.
FONT = {
    " ": ".....|.....|.....|.....|.....", "!": ".#...|.#...|.#...|.....|.#...",
    "?": ".##..|...#.|..#..|.....|..#..", ".": ".....|.....|.....|.....|.#...",
    ",": ".....|.....|.....|.#...|#....", ":": ".....|.#...|.....|.#...|.....",
    "'": ".#...|.#...|.....|.....|.....", "-": ".....|.....|.###.|.....|.....",
    "+": ".....|..#..|.###.|..#..|.....", "=": ".....|.###.|.....|.###.|.....",
    "/": "....#|...#.|..#..|.#...|#....", "%": "##..#|#..#.|..#..|.#..#|#..##",
    "(": "..#..|.#...|.#...|.#...|..#..", ")": ".#...|..#..|..#..|..#..|.#...",
    "*": ".....|.#.#.|..#..|.#.#.|.....", "#": ".#.#.|#####|.#.#.|#####|.#.#.",
    "0": ".##..|#..#.|#..#.|#..#.|.##..", "1": "..#..|.##..|..#..|..#..|.###.",
    "2": "###..|...#.|.##..|#....|####.", "3": "####.|...#.|..#..|#..#.|.##..",
    "4": "..##.|.#.#.|#..#.|####.|...#.", "5": "####.|#....|###..|...#.|###..",
    "6": "...#.|..#..|.###.|#...#|.###.", "7": "#####|...#.|..#..|.#...|#....",
    "8": ".###.|#...#|.###.|#...#|.###.", "9": ".###.|#...#|.###.|..#..|.#...",
    "A": ".##..|#..#.|####.|#..#.|#..#.", "B": "###..|#..#.|###..|#..#.|###..",
    "C": ".###.|#....|#....|#....|.###.", "D": "###..|#..#.|#..#.|#..#.|###..",
    "E": "####.|#....|###..|#....|####.", "F": "####.|#....|###..|#....|#....",
    "G": ".###.|#....|#..##|#...#|.###.", "H": "#..#.|#..#.|####.|#..#.|#..#.",
    "I": "###..|.#...|.#...|.#...|###..", "J": "#####|...#.|...#.|#..#.|.##..",
    "K": "#..#.|#.#..|##...|#.#..|#..#.", "L": "#....|#....|#....|#....|####.",
    "M": "#...#|##.##|#.#.#|#...#|#...#", "N": "#...#|##..#|#.#.#|#..##|#...#",
    "O": ".##..|#..#.|#..#.|#..#.|.##..", "P": "###..|#..#.|###..|#....|#....",
    "Q": ".##..|#..#.|#..#.|.##..|...##", "R": "###..|#..#.|###..|#.#..|#..#.",
    "S": ".###.|#....|.##..|...#.|###..", "T": "#####|..#..|..#..|..#..|..#..",
    "U": "#..#.|#..#.|#..#.|#..#.|.##..", "V": "#...#|#...#|#...#|.#.#.|..#..",
    "W": "#...#|#...#|#.#.#|##.##|#...#", "X": "#..#.|#..#.|.##..|#..#.|#..#.",
    "Y": "#...#|.#.#.|..#..|..#..|..#..", "Z": "####.|..#..|.#...|#....|####.",
    "a": ".....|.###.|#..#.|#..#.|.####", "b": "#....|#....|###..|#..#.|###..",
    "c": ".....|.###.|#....|#....|.###.", "d": "...#.|...#.|.###.|#..#.|.###.",
    "e": ".##..|#..#.|###..|#....|.###.", "f": "..##.|.#...|###..|.#...|.#...",
    "g": ".###.|#..#.|.###.|...#.|.##..", "h": "#....|#....|###..|#..#.|#..#.",
    "i": ".#...|.....|.#...|.#...|.#...", "j": "...#.|.....|...#.|#..#.|.##..",
    "k": "#....|#.#..|##...|#.#..|#..#.", "l": ".#...|.#...|.#...|.#...|..##.",
    "m": ".....|##.#.|#.#.#|#...#|#...#", "n": ".....|###..|#..#.|#..#.|#..#.",
    "o": ".....|.##..|#..#.|#..#.|.##..", "p": ".....|###..|#..#.|###..|#....",
    "q": ".....|.###.|#..#.|.###.|...#.", "r": ".....|.###.|#....|#....|#....",
    "s": ".....|..##.|.#...|..#..|##...", "t": ".#...|.#...|.###.|.#...|..##.",
    "u": ".....|#..#.|#..#.|#..#.|.###.", "v": ".....|#...#|#...#|.#.#.|..#..",
    "w": ".....|#...#|#.#.#|#.#.#|.#.#.", "x": ".....|#..#.|.##..|.##..|#..#.",
    "y": ".....|#...#|.#.#.|..#..|##...", "z": ".....|####.|..#..|.#...|####.",
}


def glyph(ch, where=""):
    rows = FONT.get(ch)
    if rows is None:
        raise ProgramError("%s: the micro:bit picture has no letter %r yet" % (where, ch))
    return [[9 if c == "#" else 0 for c in r] for r in rows.split("|")]


class _Stop(Exception):
    """The end of the scene being pictured."""


class MicrobitSim(object):
    """A micro:bit with a clock that moves only when the program waits.

    scene: until (ms), presses {"a": [ms, ...], "b": [...], "ab": [...]},
    shakes [ms, ...], tilt [(ms, x, y), ...], temp, light, sound, logo [ms...],
    radio [(ms, message), ...] for messages from another micro:bit
    """

    def __init__(self, where, scene):
        self.where = where
        self.t = 0
        self.until = scene.get("until", 8000)
        self.scene = scene
        self.grid = [[0] * 5 for _ in range(5)]
        self.frames = [(0, self._snap())]
        self.notes = []
        self.read = {"a": 0, "b": 0, "shake": 0}
        self.calls = 0
        self.sent = []

    # the clock
    def _tick(self, ms):
        self.t += ms
        if self.t >= self.until:
            raise _Stop()

    def _poll(self):
        """Reading a sensor takes a moment, so a loop that only reads one
        still moves the clock on, as it would on the real board."""
        self.calls += 1
        if self.calls > 400000:
            raise ProgramError("%s: the loop never waits; add a sleep() so the picture has a moment to show"
                               % self.where)
        self._tick(1)

    def _snap(self):
        return tuple(tuple(r) for r in self.grid)

    def _show(self):
        snap = self._snap()
        if self.frames[-1][0] == self.t:
            self.frames[-1] = (self.t, snap)
        elif self.frames[-1][1] != snap:
            self.frames.append((self.t, snap))

    def frame_at(self, ms):
        best = self.frames[0][1]
        for t, snap in self.frames:
            if t <= ms:
                best = snap
        return best

    # buttons
    def _presses(self, key):
        times = list(self.scene.get("presses", {}).get(key, []))
        times += list(self.scene.get("presses", {}).get("ab", []))
        return sorted(times)

    def is_pressed(self, key):
        self._poll()
        return any(p <= self.t < p + 120 for p in self._presses(key))

    def pressed_since(self, key):
        self._poll()
        times = [p for p in self._presses(key) if p <= self.t]
        new = len(times) - self.read[key]
        self.read[key] = len(times)
        return new

    def gestures_since(self):
        self._poll()
        times = [p for p in self.scene.get("shakes", []) if p <= self.t]
        new = len(times) - self.read["shake"]
        self.read["shake"] = len(times)
        return new

    def shaking(self):
        self._poll()
        return any(p <= self.t < p + 300 for p in self.scene.get("shakes", []))

    def tilt(self, axis):
        self._poll()
        value = (0, 0, -1024)
        for t, x, y in self.scene.get("tilt", []):
            if t <= self.t:
                value = (x, y, -1024 + abs(x) // 2 + abs(y) // 2)
        return value[axis]

    def at(self, key, default):
        self._poll()
        timeline = self.scene.get(key, default)
        if isinstance(timeline, list):
            value = default
            for t, v in timeline:
                if t <= self.t:
                    value = v
            return value
        return timeline


def _microbit_modules(sim):
    """The microbit, music, audio and speech modules, run on the simulator."""
    where = sim.where

    class Image(object):
        def __init__(self, *args):
            if len(args) == 1 and isinstance(args[0], str):
                rows = args[0].rstrip(":").split(":")
                width = max(len(r) for r in rows) if rows else 0
                self.px = [[int(c) for c in r.ljust(width, "0")] for r in rows]
            elif len(args) == 2:
                self.px = [[0] * int(args[0]) for _ in range(int(args[1]))]
            elif not args:
                self.px = [[0] * 5 for _ in range(5)]
            else:
                raise ValueError("Image() takes a string or a width and height")
            for r in self.px:
                for v in r:
                    if not 0 <= v <= 9:
                        raise ValueError("brightness out of bounds")

        def width(self):
            return len(self.px[0]) if self.px else 0

        def height(self):
            return len(self.px)

        def get_pixel(self, x, y):
            return self.px[y][x]

        def set_pixel(self, x, y, v):
            if not 0 <= v <= 9:
                raise ValueError("brightness out of bounds")
            self.px[y][x] = v

        def copy(self):
            return Image(":".join("".join(str(v) for v in r) for r in self.px))

        def invert(self):
            return Image(":".join("".join(str(9 - v) for v in r) for r in self.px))

        def fill(self, v):
            self.px = [[v] * self.width() for _ in self.px]

        def shift_left(self, n):
            w = self.width()
            return Image(":".join("".join(str(r[x + n]) if 0 <= x + n < w else "0" for x in range(w))
                                  for r in self.px))

        def shift_right(self, n):
            return self.shift_left(-n)

        def shift_up(self, n):
            h = self.height()
            rows = [self.px[y + n] if 0 <= y + n < h else [0] * self.width() for y in range(h)]
            return Image(":".join("".join(str(v) for v in r) for r in rows))

        def shift_down(self, n):
            return self.shift_up(-n)

        def __add__(self, other):
            return Image(":".join("".join(str(min(9, a + b)) for a, b in zip(r1, r2))
                                  for r1, r2 in zip(self.px, other.px)))

        def __mul__(self, n):
            return Image(":".join("".join(str(max(0, min(9, int(round(v * n))))) for v in r) for r in self.px))

        def __repr__(self):
            return "Image('%s:')" % ":".join("".join(str(v) for v in r) for r in self.px)

    for name, rows in IMAGES.items():
        setattr(Image, name, Image(rows))
    Image.ALL_CLOCKS = [getattr(Image, "CLOCK%d" % h) for h in (12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)]
    Image.ALL_ARROWS = [getattr(Image, "ARROW_" + d) for d in ("N", "NE", "E", "SE", "S", "SW", "W", "NW")]

    def put(img):
        for y in range(5):
            for x in range(5):
                sim.grid[y][x] = img.px[y][x] if y < img.height() and x < img.width() else 0
        sim._show()

    def text_image(ch):
        g = glyph(ch, where)
        img = Image()
        img.px = g
        return img

    class Display(object):
        def show(self, value, delay=400, wait=True, loop=False, clear=False):
            if isinstance(value, Image):
                put(value)
                return
            if isinstance(value, (int, float)):
                value = str(value)
            if isinstance(value, str):
                frames = [text_image(c) for c in value]
                if len(frames) == 1:
                    put(frames[0])
                    return
            else:
                frames = list(value)
            while True:
                for f in frames:
                    put(f if isinstance(f, Image) else text_image(str(f)))
                    sim._tick(delay)
                if not loop:
                    break
            if clear:
                self.clear()

        def scroll(self, text, delay=150, wait=True, loop=False, monospace=False):
            text = str(text)
            cols = []
            for ch in text:
                g = glyph(ch, where)
                width = 5
                if not monospace:
                    used = [x for x in range(5) if any(g[y][x] for y in range(5))]
                    width = (max(used) + 1) if used else 3
                cols += [[g[y][x] for y in range(5)] for x in range(width)] + [[0] * 5]
            strip = [[0] * 5] * 5 + cols + [[0] * 5] * 5
            while True:
                for k in range(len(strip) - 4):
                    for x in range(5):
                        for y in range(5):
                            sim.grid[y][x] = strip[k + x][y]
                    sim._show()
                    sim._tick(delay)
                if not loop:
                    break

        def clear(self):
            for y in range(5):
                for x in range(5):
                    sim.grid[y][x] = 0
            sim._show()

        def set_pixel(self, x, y, value):
            if not (0 <= x < 5 and 0 <= y < 5):
                raise ValueError("index out of bounds")
            if not 0 <= value <= 9:
                raise ValueError("brightness out of bounds")
            sim.grid[y][x] = value
            sim._show()

        def get_pixel(self, x, y):
            if not (0 <= x < 5 and 0 <= y < 5):
                raise ValueError("index out of bounds")
            return sim.grid[y][x]

        def read_light_level(self):
            return sim.at("light", 120)

        def on(self):
            pass

        def off(self):
            pass

        def is_on(self):
            return True

    class Button(object):
        def __init__(self, key):
            self.key = key

        def is_pressed(self):
            return sim.is_pressed(self.key)

        def was_pressed(self):
            return sim.pressed_since(self.key) > 0

        def get_presses(self):
            return sim.pressed_since(self.key)

    class Accelerometer(object):
        def get_x(self):
            return sim.tilt(0)

        def get_y(self):
            return sim.tilt(1)

        def get_z(self):
            return sim.tilt(2)

        def get_values(self):
            return (sim.tilt(0), sim.tilt(1), sim.tilt(2))

        def get_strength(self):
            x, y, z = self.get_values()
            return int((x * x + y * y + z * z) ** 0.5)

        def was_gesture(self, name):
            if name == "shake":
                return sim.gestures_since() > 0
            sim._poll()
            return False

        def is_gesture(self, name):
            if name == "shake":
                return sim.shaking()
            x, y = sim.tilt(0), sim.tilt(1)
            return {"left": x < -400, "right": x > 400, "up": y < -400, "down": y > 400,
                    "face up": abs(x) < 400 and abs(y) < 400}.get(name, False)

        def current_gesture(self):
            if sim.shaking():
                return "shake"
            x, y = sim.tilt(0), sim.tilt(1)
            if x < -400:
                return "left"
            if x > 400:
                return "right"
            if y < -400:
                return "up"
            if y > 400:
                return "down"
            return "face up"

        def get_gestures(self):
            return ("shake",) * sim.gestures_since()

    class Pin(object):
        def __init__(self, name):
            self.name = name

        def is_touched(self):
            sim._poll()
            return any(p <= sim.t < p + 300 for p in sim.scene.get("logo", []))

        def read_digital(self):
            sim._poll()
            return 0

        def write_digital(self, v):
            pass

        def read_analog(self):
            sim._poll()
            return 0

        def write_analog(self, v):
            pass

        def set_touch_mode(self, mode):
            pass

    def sleep(ms):
        if ms < 0:
            raise ValueError("sleep() cannot wait for less than nothing")
        sim._tick(int(ms))

    def running_time():
        sim._poll()
        return sim.t

    def temperature():
        return sim.at("temp", 21)

    mb = types.ModuleType("microbit")
    mb.Image = Image
    mb.display = Display()
    mb.button_a = Button("a")
    mb.button_b = Button("b")
    mb.accelerometer = Accelerometer()
    mb.sleep = sleep
    mb.running_time = running_time
    mb.temperature = temperature
    for n in (0, 1, 2):
        setattr(mb, "pin%d" % n, Pin("pin%d" % n))
    mb.pin_logo = Pin("logo")

    class Microphone(object):
        def sound_level(self):
            return sim.at("sound", 30)

    class Speaker(object):
        def on(self):
            pass

        def off(self):
            pass

    mb.microphone = Microphone()
    mb.speaker = Speaker()

    class Sound(object):
        GIGGLE, HAPPY, HELLO, MYSTERIOUS, SAD, SLIDE, SOARING, SPRING, TWINKLE, YAWN = (
            "giggle", "happy", "hello", "mysterious", "sad", "slide", "soaring", "spring", "twinkle", "yawn")

    mb.Sound = Sound

    audio = types.ModuleType("audio")

    def play(source, wait=True, pin=None, return_pin=None):
        sim.notes.append(("sound", source))
        if wait:
            sim._tick(1200)

    audio.play = play
    audio.is_playing = lambda: False
    audio.stop = lambda: None
    mb.audio = audio

    music = types.ModuleType("music")
    tunes = {"DADADADUM": 2400, "ENTERTAINER": 6000, "PRELUDE": 8000, "ODE": 7000, "NYAN": 9000,
             "RINGTONE": 2000, "FUNK": 4000, "BLUES": 6000, "BIRTHDAY": 6000, "WEDDING": 5000,
             "FUNERAL": 5000, "PUNCHLINE": 1500, "PYTHON": 6000, "BADDY": 2000, "CHASE": 3000,
             "BA_DING": 250, "WAWAWAWAA": 2000, "JUMP_UP": 500, "JUMP_DOWN": 500, "POWER_UP": 1000,
             "POWER_DOWN": 1000}
    for name, ms in tunes.items():
        setattr(music, name, ("tune", name, ms))
    tempo = {"ticks": 4, "bpm": 120}

    def note_ms(n, last):
        n = str(n)
        if ":" in n:
            try:
                last = int(n.split(":")[1])
            except ValueError:
                raise ValueError("bad note %r: the number after : is how long the note lasts" % n)
        head = n.split(":")[0].upper()
        if not head or head[0] not in "ABCDEFGR":
            raise ValueError("bad note %r: a note starts with a letter from A to G, or R for a rest" % n)
        return last * 60000 / tempo["bpm"] / tempo["ticks"], last

    def mplay(m, pin=None, wait=True, loop=False):
        if isinstance(m, tuple) and m and m[0] == "tune":
            ms = m[2]
            sim.notes.append(("tune", m[1]))
        else:
            if isinstance(m, str):
                m = [m]
            ms, last = 0, 4
            for n in m:
                d, last = note_ms(n, last)
                ms += d
            sim.notes.append(("notes", list(m)))
        if wait:
            sim._tick(int(ms))
            while loop:
                sim._tick(int(ms))

    def pitch(frequency, duration=-1, pin=None, wait=True):
        sim.notes.append(("pitch", frequency))
        if duration > 0 and wait:
            sim._tick(int(duration))
        else:
            sim._poll()

    def set_tempo(ticks=4, bpm=120):
        tempo["ticks"], tempo["bpm"] = ticks, bpm

    music.play = mplay
    music.pitch = pitch
    music.stop = lambda pin=None: None
    music.reset = lambda: set_tempo()
    music.set_tempo = set_tempo
    music.get_tempo = lambda: (tempo["ticks"], tempo["bpm"])

    speech = types.ModuleType("speech")

    def say(words, **kw):
        sim.notes.append(("say", words))
        sim._tick(80 * len(str(words)))

    speech.say = say

    # the radio: what the program sends is kept in sim.sent, and the scene's
    # messages arrive at their times, as if another micro:bit sent them
    radio = types.ModuleType("radio")
    rstate = {"on": False, "got": 0}
    limits = {"group": 255, "channel": 83, "power": 7, "length": 251, "queue": 254}

    def r_on():
        rstate["on"] = True

    def r_off():
        rstate["on"] = False

    def r_config(**kw):
        for key, value in kw.items():
            if key not in limits and key not in ("address", "data_rate"):
                raise TypeError("unexpected keyword argument '%s'" % key)
            if key in limits and not (0 <= int(value) <= limits[key]):
                raise ValueError("value out of range for argument '%s'" % key)

    def r_send(message):
        if not rstate["on"]:
            raise ValueError("radio is not enabled")
        sim.sent.append((sim.t, str(message)))
        sim._poll()

    def r_receive():
        if not rstate["on"]:
            raise ValueError("radio is not enabled")
        sim._poll()
        arrived = [m for t, m in sorted(sim.scene.get("radio", []), key=lambda tm: tm[0]) if t <= sim.t]
        if rstate["got"] < len(arrived):
            rstate["got"] += 1
            return str(arrived[rstate["got"] - 1])
        return None

    radio.on = r_on
    radio.off = r_off
    radio.config = r_config
    radio.reset = lambda: None
    radio.send = r_send
    radio.receive = r_receive
    radio.RATE_1MBIT, radio.RATE_2MBIT = 1, 2
    return {"microbit": mb, "music": music, "audio": audio, "speech": speech, "radio": radio}


def run_microbit(code, where, scene=None, seed=7):
    """Run a micro:bit program through a scene; returns the simulator, whose
    frames say what the lights showed and when."""
    sim = MicrobitSim(where, scene or {})
    mods = _microbit_modules(sim)
    mods["utime"] = types.ModuleType("utime")
    mods["utime"].sleep_ms = mods["microbit"].sleep
    count = [0]

    def guard(frame, event, arg):
        if event == "line":
            count[0] += 1
            if count[0] > 3000000:
                raise ProgramError("%s: still running after three million lines without the clock moving: "
                                   "the loop needs a sleep()" % where)
        return guard

    sys.settrace(guard)
    try:
        _exec(code, where, mods, (), seed)
    except _Stop:
        pass
    except ProgramError:
        raise
    except Exception as e:
        raise ProgramError("%s stopped with %s: %s" % (where, type(e).__name__, e))
    finally:
        sys.settrace(None)
    sim.ended = sim.t
    return sim
