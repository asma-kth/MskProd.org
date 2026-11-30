"""A turtle for the MskProd Coding Club.

It works like Python's own turtle module for everything the club's projects
use, but instead of opening a window it keeps a list of what it drew. The
site's build runs every club program with it to draw the pictures on the
project pages (and to prove every program runs), and the turtle runner on
those pages runs it in the browser and plays the drawing back on a canvas.

Moves, turns and circles follow Python's own turtle step for step, so a
drawing here ends up exactly where it would in IDLE or Thonny. Colours are
the names Python's turtle accepts in Tk 8.6, which match the colour names of
the web, with or without spaces, or "#rrggbb", or (r, g, b) numbers.

Key presses, mouse clicks and timers cannot work here, since the program has
finished before the drawing is played back: they are noted, and the runner
says to use Thonny or IDLE for them.
"""
import math

__all__ = ["Turtle", "RawTurtle", "Pen", "Screen", "TurtleGraphicsError", "Vec2D", "done", "mainloop",
           "exitonclick", "bye", "bgcolor", "title", "setup", "tracer", "update", "colormode", "screensize",
           "window_width", "window_height", "listen", "onkey", "onkeypress", "onkeyrelease", "onclick",
           "onscreenclick", "ontimer", "textinput", "numinput", "delay", "mode", "shape", "getscreen"]


class TurtleGraphicsError(Exception):
    """Raised for a bad colour, shape or speed, as Python's turtle does."""


# The colour names of the web, which Tk 8.6 shares, with their values.
NAMED = {
    "aliceblue": "#f0f8ff", "antiquewhite": "#faebd7", "aqua": "#00ffff", "aquamarine": "#7fffd4", "azure": "#f0ffff",
    "beige": "#f5f5dc", "bisque": "#ffe4c4", "black": "#000000", "blanchedalmond": "#ffebcd", "blue": "#0000ff",
    "blueviolet": "#8a2be2", "brown": "#a52a2a", "burlywood": "#deb887", "cadetblue": "#5f9ea0",
    "chartreuse": "#7fff00", "chocolate": "#d2691e", "coral": "#ff7f50", "cornflowerblue": "#6495ed",
    "cornsilk": "#fff8dc", "crimson": "#dc143c", "cyan": "#00ffff", "darkblue": "#00008b", "darkcyan": "#008b8b",
    "darkgoldenrod": "#b8860b", "darkgray": "#a9a9a9", "darkgreen": "#006400", "darkgrey": "#a9a9a9",
    "darkkhaki": "#bdb76b", "darkmagenta": "#8b008b", "darkolivegreen": "#556b2f", "darkorange": "#ff8c00",
    "darkorchid": "#9932cc", "darkred": "#8b0000", "darksalmon": "#e9967a", "darkseagreen": "#8fbc8f",
    "darkslateblue": "#483d8b", "darkslategray": "#2f4f4f", "darkslategrey": "#2f4f4f",
    "darkturquoise": "#00ced1", "darkviolet": "#9400d3", "deeppink": "#ff1493", "deepskyblue": "#00bfff",
    "dimgray": "#696969", "dimgrey": "#696969", "dodgerblue": "#1e90ff", "firebrick": "#b22222",
    "floralwhite": "#fffaf0", "forestgreen": "#228b22", "fuchsia": "#ff00ff", "gainsboro": "#dcdcdc",
    "ghostwhite": "#f8f8ff", "gold": "#ffd700", "goldenrod": "#daa520", "gray": "#808080", "green": "#008000",
    "greenyellow": "#adff2f", "grey": "#808080", "honeydew": "#f0fff0", "hotpink": "#ff69b4",
    "indianred": "#cd5c5c", "indigo": "#4b0082", "ivory": "#fffff0", "khaki": "#f0e68c", "lavender": "#e6e6fa",
    "lavenderblush": "#fff0f5", "lawngreen": "#7cfc00", "lemonchiffon": "#fffacd", "lightblue": "#add8e6",
    "lightcoral": "#f08080", "lightcyan": "#e0ffff", "lightgoldenrodyellow": "#fafad2", "lightgray": "#d3d3d3",
    "lightgreen": "#90ee90", "lightgrey": "#d3d3d3", "lightpink": "#ffb6c1", "lightsalmon": "#ffa07a",
    "lightseagreen": "#20b2aa", "lightskyblue": "#87cefa", "lightslategray": "#778899",
    "lightslategrey": "#778899", "lightsteelblue": "#b0c4de", "lightyellow": "#ffffe0", "lime": "#00ff00",
    "limegreen": "#32cd32", "linen": "#faf0e6", "magenta": "#ff00ff", "maroon": "#800000",
    "mediumaquamarine": "#66cdaa", "mediumblue": "#0000cd", "mediumorchid": "#ba55d3",
    "mediumpurple": "#9370db", "mediumseagreen": "#3cb371", "mediumslateblue": "#7b68ee",
    "mediumspringgreen": "#00fa9a", "mediumturquoise": "#48d1cc", "mediumvioletred": "#c71585",
    "midnightblue": "#191970", "mintcream": "#f5fffa", "mistyrose": "#ffe4e1", "moccasin": "#ffe4b5",
    "navajowhite": "#ffdead", "navy": "#000080", "navyblue": "#000080", "oldlace": "#fdf5e6", "olive": "#808000",
    "olivedrab": "#6b8e23", "orange": "#ffa500", "orangered": "#ff4500", "orchid": "#da70d6",
    "palegoldenrod": "#eee8aa", "palegreen": "#98fb98", "paleturquoise": "#afeeee", "palevioletred": "#db7093",
    "papayawhip": "#ffefd5", "peachpuff": "#ffdab9", "peru": "#cd853f", "pink": "#ffc0cb", "plum": "#dda0dd",
    "powderblue": "#b0e0e6", "purple": "#800080", "rebeccapurple": "#663399", "red": "#ff0000",
    "rosybrown": "#bc8f8f", "royalblue": "#4169e1", "saddlebrown": "#8b4513", "salmon": "#fa8072",
    "sandybrown": "#f4a460", "seagreen": "#2e8b57", "seashell": "#fff5ee", "sienna": "#a0522d",
    "silver": "#c0c0c0", "skyblue": "#87ceeb", "slateblue": "#6a5acd", "slategray": "#708090",
    "slategrey": "#708090", "snow": "#fffafa", "springgreen": "#00ff7f", "steelblue": "#4682b4", "tan": "#d2b48c",
    "teal": "#008080", "thistle": "#d8bfd8", "tomato": "#ff6347", "turquoise": "#40e0d0", "violet": "#ee82ee",
    "wheat": "#f5deb3", "white": "#ffffff", "whitesmoke": "#f5f5f5", "yellow": "#ffff00",
    "yellowgreen": "#9acd32",
}

SPEEDS = {"fastest": 0, "fast": 10, "normal": 6, "slow": 3, "slowest": 1}

# The shapes Python's turtle knows, pointing up the y axis, as it draws them.
SHAPES = {
    "arrow": [(-10, 0), (10, 0), (0, 10)],
    "turtle": [(0, 16), (-2, 14), (-1, 10), (-4, 7), (-7, 9), (-9, 8), (-6, 5), (-7, 1), (-5, -3), (-8, -6),
               (-6, -8), (-4, -5), (0, -7), (4, -5), (6, -8), (8, -6), (5, -3), (7, 1), (6, 5), (9, 8), (7, 9),
               (4, 7), (1, 10), (2, 14)],
    "circle": [(10 * math.sin(math.radians(a)), 10 * math.cos(math.radians(a))) for a in range(0, 360, 10)],
    "square": [(10, -10), (10, 10), (-10, 10), (-10, -10)],
    "triangle": [(10, -5.77), (0, 11.55), (-10, -5.77)],
    "classic": [(0, 0), (-5, -9), (0, -7), (5, -9)],
    "blank": [],
}

# Everything drawn, in the order it lands on the canvas: lines, fills, dots,
# stamps and writing. A fill takes the place it had when begin_fill() was
# called, as Tk's does, though it is only filled in at end_fill().
ITEMS = []
# Each step of the program as it ran, for the runner to play back in time:
# ("item", index) puts an item on the canvas, ("turtle", id, state) moves or
# turns a turtle, ("clear", id) wipes a turtle's drawing, ("bg", colour).
STEPS = []
NOTES = []
LIMIT = 200000          # steps before a runaway loop is stopped


def _note(text):
    if text not in NOTES:
        NOTES.append(text)


def _step(step):
    STEPS.append(step)
    if len(STEPS) > LIMIT:
        raise TurtleGraphicsError("Stopped after %d moves. That almost always means a loop with no way out: "
                                  "check the condition and anything that should be changing inside it." % LIMIT)


def _colour(value, mode):
    """A colour as '#rrggbb', from a name, a '#' code or numbers."""
    if isinstance(value, (tuple, list)):
        if len(value) != 3:
            raise TurtleGraphicsError("bad color sequence: %r" % (value,))
        try:
            nums = [float(v) for v in value]
        except (TypeError, ValueError):
            raise TurtleGraphicsError("bad color sequence: %r" % (value,))
        top = 255.0 if mode == 255 else 1.0
        if any(v < 0 or v > top for v in nums):
            raise TurtleGraphicsError("bad color sequence: %r" % (value,))
        return "#%02x%02x%02x" % tuple(int(round(v * 255 / top)) for v in nums)
    if not isinstance(value, str):
        raise TurtleGraphicsError("bad color arguments: %r" % (value,))
    text = value.strip()
    if text.startswith("#"):
        digits = text[1:]
        if len(digits) in (3, 6, 9, 12) and all(c in "0123456789abcdefABCDEF" for c in digits):
            if len(digits) == 3:
                digits = "".join(c * 2 for c in digits)
            elif len(digits) > 6:
                step = len(digits) // 3
                digits = "".join(digits[i * step:i * step + 2] for i in range(3))
            return "#" + digits.lower()
        raise TurtleGraphicsError("bad color string: %s" % value)
    key = text.lower().replace(" ", "")
    if key in NAMED:
        return NAMED[key]
    raise TurtleGraphicsError("bad color string: %s" % value)


class Vec2D(tuple):
    """A position: a pair of numbers that prints like Python's turtle's."""
    def __new__(cls, x, y):
        return tuple.__new__(cls, (x, y))

    def __add__(self, other):
        return Vec2D(self[0] + other[0], self[1] + other[1])

    def __sub__(self, other):
        return Vec2D(self[0] - other[0], self[1] - other[1])

    def __mul__(self, other):
        if isinstance(other, Vec2D):
            return self[0] * other[0] + self[1] * other[1]
        return Vec2D(self[0] * other, self[1] * other)

    __rmul__ = __mul__

    def __neg__(self):
        return Vec2D(-self[0], -self[1])

    def __abs__(self):
        return math.hypot(self[0], self[1])

    def __repr__(self):
        return "(%.2f,%.2f)" % (self[0], self[1])


class _Screen(object):
    _the = None

    def __init__(self):
        self.bg = "#ffffff"
        self.name = "Python Turtle Graphics"
        self.size = (600, 450)
        self.cmode = 1.0
        self._all = []

    # what a program can set
    def bgcolor(self, *args):
        if not args:
            return self.bg
        value = args[0] if len(args) == 1 else args
        self.bg = _colour(value, self.cmode)
        _step(("bg", self.bg))

    def title(self, text):
        self.name = str(text)

    def setup(self, width=None, height=None, startx=None, starty=None):
        w, h = self.size
        if isinstance(width, int) and width > 0:
            w = width
        if isinstance(height, int) and height > 0:
            h = height
        self.size = (w, h)

    def screensize(self, canvwidth=None, canvheight=None, bg=None):
        if bg is not None:
            self.bgcolor(bg)
        if canvwidth is None and canvheight is None:
            return self.size

    def window_width(self):
        return self.size[0]

    def window_height(self):
        return self.size[1]

    def colormode(self, mode=None):
        if mode is None:
            return 255 if self.cmode == 255 else 1.0
        if mode not in (1, 1.0, 255):
            raise TurtleGraphicsError("colormode must be 1.0 or 255")
        self.cmode = 255 if mode == 255 else 1.0

    def mode(self, name=None):
        if name is None:
            return "standard"
        if name != "standard":
            _note("Only the standard turtle mode is shown here.")

    def tracer(self, n=None, delay=None):
        return 1 if n is None else None

    def delay(self, delay=None):
        return 10 if delay is None else None

    def update(self):
        pass

    def turtles(self):
        return list(self._all)

    def getcanvas(self):
        raise TurtleGraphicsError("The canvas is not available here: run this program in Thonny or IDLE.")

    # what cannot happen once the program has finished
    def _event(self, *args, **kwargs):
        _note("Key presses, mouse clicks and timers do not work here. Run this program in Thonny or IDLE "
              "to try them.")

    listen = onkey = onkeypress = onkeyrelease = onclick = onscreenclick = ontimer = _event

    def textinput(self, title, prompt):
        _note("Questions in a pop up box do not work here. Run this program in Thonny or IDLE to answer them.")
        return ""

    def numinput(self, title, prompt, default=None, minval=None, maxval=None):
        _note("Questions in a pop up box do not work here. Run this program in Thonny or IDLE to answer them.")
        return default if default is not None else 0

    # the end of a program
    def mainloop(self):
        pass

    done = exitonclick = bye = mainloop

    def clear(self):
        for t in self._all:
            t.clear()
        self.bgcolor("white")

    def reset(self):
        for t in self._all:
            t.reset()

    def register_shape(self, name, shape=None):
        if isinstance(shape, (tuple, list)) and len(shape) >= 3:
            SHAPES[name] = [(float(x), float(y)) for x, y in shape]
        else:
            _note("Pictures as turtle shapes are not shown here.")
            SHAPES.setdefault(name, SHAPES["classic"])

    addshape = register_shape

    def getshapes(self):
        return sorted(SHAPES)


def Screen():
    """The one screen every turtle draws on."""
    if _Screen._the is None:
        _Screen._the = _Screen()
    return _Screen._the


class Turtle(object):
    _next = 0

    def __init__(self, shape="classic", undobuffersize=1000, visible=True):
        self.screen = Screen()
        self.id = Turtle._next
        Turtle._next += 1
        self.screen._all.append(self)
        self._x = 0.0
        self._y = 0.0
        self._h = 0.0
        self._down = True
        self._pen = "black"
        self._fill = "black"
        self._penhex = "#000000"
        self._fillhex = "#000000"
        self._width = 1
        self._shape = shape if shape in SHAPES else "classic"
        self._stretch = (1.0, 1.0, 1)
        self._visible = bool(visible)
        self._speed = 3
        self._filling = None
        self._mine = []
        self._quick = False
        self._show()

    # ------------------------------------------------------------ the record
    def _state(self):
        state = {"x": self._x, "y": self._y, "h": self._h, "shape": self._shape, "visible": self._visible,
                 "pen": self._penhex, "fill": self._fillhex, "stretch": list(self._stretch[:2]),
                 "outline": self._stretch[2], "speed": self._speed, "down": self._down}
        if self._quick:
            state["quick"] = True      # a turn inside a circle, which Python makes at once
        return state

    def _show(self):
        _step(("turtle", self.id, self._state()))

    def _add(self, item):
        item["t"] = self.id
        ITEMS.append(item)
        self._mine.append(len(ITEMS) - 1)
        _step(("item", len(ITEMS) - 1))
        return len(ITEMS) - 1

    # ---------------------------------------------------------------- moving
    def _goto(self, x, y):
        x, y = float(x), float(y)
        if self._down and (x, y) != (self._x, self._y):
            self._add({"kind": "line", "x1": self._x, "y1": self._y, "x2": x, "y2": y, "colour": self._penhex,
                       "width": self._width})
        if self._filling is not None:
            self._filling.append((x, y))
        self._x, self._y = x, y
        self._show()

    def forward(self, distance):
        d = float(distance)
        a = math.radians(self._h)
        self._goto(self._x + d * math.cos(a), self._y + d * math.sin(a))

    def back(self, distance):
        self.forward(-float(distance))

    def _turn(self, angle):
        self._h = (self._h + float(angle)) % 360.0
        self._show()

    def left(self, angle):
        self._turn(angle)

    def right(self, angle):
        self._turn(-float(angle))

    def goto(self, x, y=None):
        if y is None:
            x, y = x
        self._goto(x, y)

    def setx(self, x):
        self._goto(x, self._y)

    def sety(self, y):
        self._goto(self._x, y)

    def setheading(self, to_angle):
        self._h = float(to_angle) % 360.0
        self._show()

    def home(self):
        self._goto(0, 0)
        self.setheading(0)

    def circle(self, radius, extent=None, steps=None):
        """As Python's turtle draws one: a polygon of short straight steps."""
        radius = float(radius)
        if extent is None:
            extent = 360.0
        extent = float(extent)
        if steps is None:
            frac = abs(extent) / 360.0
            steps = 1 + int(min(11 + abs(radius) / 6.0, 59.0) * frac)
        steps = int(steps)
        w = extent / steps
        w2 = 0.5 * w
        length = 2.0 * radius * math.sin(math.radians(w2))
        if radius < 0:
            length, w, w2 = -length, -w, -w2
        self._quick = True
        self._turn(w2)
        for _ in range(steps):
            self._quick = False
            self.forward(length)
            self._quick = True
            self._turn(w)
        self._turn(-w2)
        self._quick = False

    def teleport(self, x=None, y=None, fill_gap=False):
        down = self._down
        self._down = False
        self._goto(self._x if x is None else x, self._y if y is None else y)
        self._down = down

    # ---------------------------------------------------------------- the pen
    def penup(self):
        self._down = False
        self._show()

    def pendown(self):
        self._down = True
        self._show()

    def isdown(self):
        return self._down

    def pensize(self, width=None):
        if width is None:
            return self._width
        self._width = max(0, float(width)) if not isinstance(width, int) else max(0, width)

    def speed(self, speed=None):
        if speed is None:
            return self._speed
        if isinstance(speed, str):
            if speed not in SPEEDS:
                raise TurtleGraphicsError("bad speed: %r" % speed)
            speed = SPEEDS[speed]
        speed = float(speed)
        self._speed = int(round(speed)) if 0.5 < speed < 10.5 else 0
        self._show()

    def pencolor(self, *args):
        if not args:
            return self._pen
        value = args[0] if len(args) == 1 else args
        self._penhex = _colour(value, self.screen.cmode)
        self._pen = value if isinstance(value, str) else tuple(value)
        self._show()

    def fillcolor(self, *args):
        if not args:
            return self._fill
        value = args[0] if len(args) == 1 else args
        self._fillhex = _colour(value, self.screen.cmode)
        self._fill = value if isinstance(value, str) else tuple(value)
        self._show()

    def color(self, *args):
        if not args:
            return (self._pen, self._fill)
        if len(args) == 1:
            self.pencolor(args[0])
            self.fillcolor(args[0])
        elif len(args) == 2:
            self.pencolor(args[0])
            self.fillcolor(args[1])
        elif len(args) == 3:
            self.pencolor(args)
            self.fillcolor(args)
        else:
            raise TurtleGraphicsError("bad color arguments: %r" % (args,))

    def begin_fill(self):
        self._filling = [(self._x, self._y)]
        self._fillat = self._add({"kind": "fill", "points": [], "colour": self._fillhex, "pending": True})

    def end_fill(self):
        if self._filling is None:
            return
        item = ITEMS[self._fillat]
        item["points"] = [list(p) for p in self._filling]
        item["colour"] = self._fillhex
        item["pending"] = False
        self._filling = None
        _step(("fill", self._fillat))

    def filling(self):
        return self._filling is not None

    def dot(self, size=None, *color):
        if size is not None and not isinstance(size, (int, float)):
            color = (size,) + color
            size = None
        if size is None:
            size = max(self._width + 4, 2 * self._width)
        hexc = self._penhex
        if color:
            hexc = _colour(color[0] if len(color) == 1 else color, self.screen.cmode)
        self._add({"kind": "dot", "x": self._x, "y": self._y, "size": float(size), "colour": hexc})

    def write(self, arg, move=False, align="left", font=("Arial", 8, "normal")):
        if align not in ("left", "center", "right"):
            raise TurtleGraphicsError("align must be left, center or right")
        family, size, style = (list(font) + ["Arial", 8, "normal"][len(font):])[:3]
        self._add({"kind": "text", "x": self._x, "y": self._y, "text": str(arg), "align": align,
                   "font": [str(family), int(size), str(style)], "colour": self._penhex})
        if move:
            self._goto(self._x + len(str(arg)) * int(size) * 0.6, self._y)

    def stamp(self):
        return self._add({"kind": "stamp", "x": self._x, "y": self._y, "h": self._h, "shape": self._shape,
                          "pen": self._penhex, "fill": self._fillhex, "stretch": list(self._stretch[:2]),
                          "outline": self._stretch[2]})

    def clearstamps(self, n=None):
        stamps = [i for i in self._mine if ITEMS[i]["kind"] == "stamp" and not ITEMS[i].get("gone")]
        if n is not None:
            stamps = stamps[:n] if n >= 0 else stamps[n:]
        for i in stamps:
            ITEMS[i]["gone"] = True
        _step(("clear", self.id))

    def clear(self):
        for i in self._mine:
            ITEMS[i]["gone"] = True
        _step(("clear", self.id))

    def reset(self):
        self.clear()
        self._x = self._y = self._h = 0.0
        self._down = True
        self._pen = self._fill = "black"
        self._penhex = self._fillhex = "#000000"
        self._width = 1
        self._filling = None
        self._show()

    # ---------------------------------------------------------- how it looks
    def hideturtle(self):
        self._visible = False
        self._show()

    def showturtle(self):
        self._visible = True
        self._show()

    def isvisible(self):
        return self._visible

    def shape(self, name=None):
        if name is None:
            return self._shape
        if name not in SHAPES:
            raise TurtleGraphicsError("There is no shape named %s" % name)
        self._shape = name
        self._show()

    def shapesize(self, stretch_wid=None, stretch_len=None, outline=None):
        if stretch_wid is None and stretch_len is None and outline is None:
            return self._stretch
        wid, length, out = self._stretch
        if stretch_wid is not None:
            wid = float(stretch_wid)
            length = float(stretch_len) if stretch_len is not None else wid
        elif stretch_len is not None:
            length = float(stretch_len)
        if outline is not None:
            out = outline
        self._stretch = (wid, length, out)
        self._show()

    turtlesize = shapesize

    # --------------------------------------------------------- where it is
    def position(self):
        return Vec2D(self._x, self._y)

    def xcor(self):
        return self._x

    def ycor(self):
        return self._y

    def heading(self):
        return self._h

    def distance(self, x, y=None):
        if y is None:
            if isinstance(x, Turtle):
                x, y = x._x, x._y
            else:
                x, y = x
        return math.hypot(float(x) - self._x, float(y) - self._y)

    def towards(self, x, y=None):
        if y is None:
            if isinstance(x, Turtle):
                x, y = x._x, x._y
            else:
                x, y = x
        return math.degrees(math.atan2(float(y) - self._y, float(x) - self._x)) % 360.0

    def getscreen(self):
        return self.screen

    def clone(self):
        twin = Turtle(shape=self._shape, visible=False)
        for name in ("_x", "_y", "_h", "_down", "_pen", "_fill", "_penhex", "_fillhex", "_width", "_stretch",
                     "_speed"):
            setattr(twin, name, getattr(self, name))
        twin._visible = self._visible
        twin._show()
        return twin

    def onclick(self, fun, btn=1, add=None):
        self.screen._event()

    onrelease = ondrag = onclick

    def undo(self):
        _note("Undo is not shown here.")

    # the other names Python's turtle gives the same commands
    fd = forward
    bk = backward = back
    lt = left
    rt = right
    setpos = setposition = goto
    seth = setheading
    pu = up = penup
    pd = down = pendown
    width = pensize
    ht = hideturtle
    st = showturtle
    pos = position


RawTurtle = RawPen = Pen = Turtle

_anon = None


def _the_turtle():
    global _anon
    if _anon is None:
        _anon = Turtle()
    return _anon


def _turtle_function(name):
    def f(*args, **kwargs):
        return getattr(_the_turtle(), name)(*args, **kwargs)
    f.__name__ = name
    return f


def _screen_function(name):
    def f(*args, **kwargs):
        return getattr(Screen(), name)(*args, **kwargs)
    f.__name__ = name
    return f


for _name in ("forward", "fd", "back", "bk", "backward", "left", "lt", "right", "rt", "goto", "setpos",
              "setposition", "setx", "sety", "setheading", "seth", "home", "circle", "teleport", "penup", "pu",
              "up", "pendown", "pd", "down", "isdown", "pensize", "width", "speed", "pencolor", "fillcolor",
              "color", "begin_fill", "end_fill", "filling", "dot", "write", "stamp", "clearstamps", "clear",
              "reset", "hideturtle", "ht", "showturtle", "st", "isvisible", "shape", "shapesize", "turtlesize",
              "position", "pos", "xcor", "ycor", "heading", "distance", "towards", "undo", "clone"):
    globals()[_name] = _turtle_function(_name)
    __all__.append(_name)

for _name in ("bgcolor", "title", "setup", "screensize", "window_width", "window_height", "colormode", "mode",
              "tracer", "delay", "update", "listen", "onkey", "onkeypress", "onkeyrelease", "onscreenclick",
              "ontimer", "textinput", "numinput", "mainloop", "done", "exitonclick", "bye", "register_shape",
              "addshape", "getshapes"):
    globals()[_name] = _screen_function(_name)
    if _name not in __all__:
        __all__.append(_name)


def clearscreen():
    Screen().clear()


def resetscreen():
    Screen().reset()


__all__ += ["clearscreen", "resetscreen", "getturtle", "getpen"]


def onclick(fun, btn=1, add=None):
    Screen()._event()


def getscreen():
    return Screen()


def getturtle():
    return _the_turtle()


getpen = getturtle


def _start():
    """Forget every drawing and turtle, before the next program runs."""
    global _anon
    del ITEMS[:]
    del STEPS[:]
    del NOTES[:]
    _Screen._the = None
    Turtle._next = 0
    _anon = None


def _record():
    """What the last program drew, for the runner and the build."""
    screen = Screen()
    return {"items": ITEMS, "steps": STEPS, "notes": NOTES, "bg": screen.bg, "title": screen.name,
            "size": list(screen.size),
            "turtles": [t._state() for t in screen._all]}
