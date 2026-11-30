"""A window toolkit for the MskProd Coding Club.

It works like Python's own tkinter for the windows the club's projects make:
labels, buttons, boxes to type in, frames and simple drawings on a canvas,
laid out with pack() or grid(). Instead of opening a real window it keeps a
model of the window, which it can draw as a web page. The site's build uses
that to draw the pictures on the project pages (and to prove every program
runs), and the runner on those pages uses it to run the program in the
browser: pressing a button there calls the program's own function, and the
window is drawn again.

The window is drawn the way tkinter draws it on Windows, quirks included: a
label keeps its grey background when the window behind it is a colour, and
grid() puts its rows in the top left corner of the window.
"""
import sys
import types

END = "end"
INSERT = "insert"
LEFT, RIGHT, TOP, BOTTOM = "left", "right", "top", "bottom"
BOTH, X, Y, NONE = "both", "x", "y", "none"
N, S, E, W = "n", "s", "e", "w"
NE, NW, SE, SW, NS, EW, NSEW, CENTER = "ne", "nw", "se", "sw", "ns", "ew", "nsew", "center"
NORMAL, DISABLED, ACTIVE, HIDDEN = "normal", "disabled", "active", "hidden"
RAISED, SUNKEN, FLAT, RIDGE, GROOVE, SOLID = "raised", "sunken", "flat", "ridge", "groove", "solid"
HORIZONTAL, VERTICAL = "horizontal", "vertical"
WORD, CHAR = "word", "char"
YES, NO, TRUE, FALSE = True, False, True, False
TkVersion = 8.6
TclVersion = 8.6


class TclError(Exception):
    """Raised for a bad option or colour, as Tk does."""


_NAMED = {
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
    # the colours Windows gives tkinter's own parts
    "systembuttonface": "#f0f0f0", "systemwindow": "#ffffff", "systembuttontext": "#000000",
    "systemwindowtext": "#000000", "systemhighlight": "#0078d7", "systemhighlighttext": "#ffffff",
}
for _n in range(101):
    _v = "#%02x%02x%02x" % ((int(round(_n * 2.55)),) * 3)
    _NAMED["gray%d" % _n] = _NAMED["grey%d" % _n] = _v

FACE = "#f0f0f0"


def _colour(value):
    """A Tk colour as '#rrggbb', or TclError, as Tk gives for a bad name."""
    if value is None or value == "":
        return None
    text = str(value).strip()
    if text.startswith("#"):
        digits = text[1:]
        if len(digits) in (3, 6, 9, 12) and all(c in "0123456789abcdefABCDEF" for c in digits):
            if len(digits) == 3:
                return "#" + "".join(c * 2 for c in digits).lower()
            step = len(digits) // 3
            return "#" + "".join(digits[i * step:i * step + 2] for i in range(3)).lower()
        raise TclError('invalid color name "%s"' % text)
    key = text.lower().replace(" ", "")
    if key in _NAMED:
        return _NAMED[key]
    raise TclError('unknown color name "%s"' % text)


def _font(spec):
    """(family, size in pixels, bold, italic, underline) from a Tk font."""
    family, points, bold, italic, under = "Segoe UI", 9, False, False, False
    if spec is None or spec == "":
        pass
    else:
        if isinstance(spec, str):
            if spec.startswith("{"):
                name, _, rest = spec[1:].partition("}")
                parts = [name] + rest.split()
            else:
                parts = spec.split()
        else:
            parts = list(spec)
        if parts:
            family = str(parts[0])
        if len(parts) > 1:
            try:
                points = int(parts[1])
            except (TypeError, ValueError):
                raise TclError('expected integer but got "%s"' % parts[1])
        for word in parts[2:]:
            for w in str(word).split():
                w = w.lower()
                bold = bold or w == "bold"
                italic = italic or w == "italic"
                under = under or w == "underline"
    px = -points if points < 0 else points * 4.0 / 3.0
    return family, px, bold, italic, under


_FAMILIES = {
    "arial": "Arial, Helvetica, sans-serif", "helvetica": "Helvetica, Arial, sans-serif",
    "verdana": "Verdana, Geneva, sans-serif", "tahoma": "Tahoma, Verdana, sans-serif",
    "comic sans ms": "'Comic Sans MS', 'Comic Sans', 'Chalkboard SE', cursive",
    "courier": "'Courier New', Courier, monospace", "courier new": "'Courier New', Courier, monospace",
    "times": "'Times New Roman', Times, serif", "times new roman": "'Times New Roman', Times, serif",
    "georgia": "Georgia, serif", "impact": "Impact, 'Arial Black', sans-serif",
    "segoe ui": "'Segoe UI', system-ui, sans-serif", "calibri": "Calibri, 'Segoe UI', sans-serif",
    "consolas": "Consolas, 'Courier New', monospace",
}

_STATE = {"windows": [], "widgets": {}, "timers": {}, "next": 0, "timer": 0, "dialogs": [], "notes": [],
          "default": None}

# What the runner in the browser sets, so a pop up box or a timer reaches
# the page: hook(kind, title, message) returns the answer to a question.
DIALOG = None
TIMER = None


def _note(text):
    if text not in _STATE["notes"]:
        _STATE["notes"].append(text)


def _u(n):
    """A length in the window's pixels, which the picture scales to fit."""
    return "calc(%s*var(--u))" % ("%.2f" % n).rstrip("0").rstrip(".")


def _esc(text):
    return (str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def _pads(value):
    if value is None:
        return 0, 0
    if isinstance(value, (tuple, list)):
        a = float(value[0])
        b = float(value[1]) if len(value) > 1 else a
        return a, b
    try:
        v = float(value)
    except (TypeError, ValueError):
        raise TclError('bad screen distance "%s"' % value)
    return v, v


class Variable(object):
    _default = ""

    def __init__(self, master=None, value=None, name=None):
        self._value = self._default if value is None else value
        self._watchers = []

    def get(self):
        return self._value

    def set(self, value):
        self._value = value
        for f in list(self._watchers):
            f()

    def trace_add(self, mode, callback):
        self._watchers.append(lambda: callback(str(id(self)), "", mode))

    def trace(self, mode, callback):
        self._watchers.append(lambda: callback(str(id(self)), "", mode))


class StringVar(Variable):
    _default = ""

    def get(self):
        return str(self._value)


class IntVar(Variable):
    _default = 0

    def get(self):
        try:
            return int(self._value)
        except (TypeError, ValueError):
            raise TclError('expected integer but got "%s"' % self._value)


class DoubleVar(Variable):
    _default = 0.0

    def get(self):
        return float(self._value)


class BooleanVar(Variable):
    _default = False

    def get(self):
        return bool(self._value)


class Event(object):
    def __init__(self, widget, keysym="", char="", x=0, y=0):
        self.widget = widget
        self.keysym = keysym
        self.char = char
        self.x = x
        self.y = y
        self.num = 1


class Misc(object):
    _kind = "widget"
    _opts = {}
    _known = set()

    def __init__(self, master=None, cnf=None, **kw):
        if master is None:
            master = _STATE["default"] or Tk()
        self.master = master
        self._id = _STATE["next"]
        _STATE["next"] += 1
        _STATE["widgets"][self._id] = self
        self.children_list = []
        self._manager = None
        self._place = {}
        self._binds = {}
        self._dead = False
        self.options = dict(self._opts)
        settings = dict(cnf or {})
        settings.update(kw)
        self.configure(**settings)
        if master is not None:
            master.children_list.append(self)

    # options
    def configure(self, cnf=None, **kw):
        settings = dict(cnf or {})
        settings.update(kw)
        for key, value in settings.items():
            key = {"bg": "background", "fg": "foreground", "bd": "borderwidth"}.get(key, key)
            if key not in self._known:
                raise TclError('unknown option "-%s"' % key)
            if key in ("background", "foreground", "activebackground", "activeforeground",
                       "disabledforeground", "highlightbackground", "insertbackground", "fill", "outline"):
                _colour(value)
            if key == "font":
                _font(value)
            self.options[key] = value
        return None

    config = configure

    def cget(self, key):
        key = {"bg": "background", "fg": "foreground", "bd": "borderwidth"}.get(key, key)
        if key not in self._known:
            raise TclError('unknown option "-%s"' % key)
        value = self.options.get(key, "")
        if key == "text" and self.options.get("textvariable") is not None:
            return self.options["textvariable"].get()
        return value

    __getitem__ = cget

    def __setitem__(self, key, value):
        self.configure(**{key: value})

    def keys(self):
        return sorted(self._known)

    # geometry managers
    def pack(self, cnf=None, **kw):
        settings = dict(cnf or {})
        settings.update(kw)
        self._manager = "pack"
        self._place = settings
        return None

    def grid(self, cnf=None, **kw):
        settings = dict(cnf or {})
        settings.update(kw)
        self._manager = "grid"
        self._place = settings
        return None

    def place(self, cnf=None, **kw):
        settings = dict(cnf or {})
        settings.update(kw)
        self._manager = "place"
        self._place = settings
        return None

    pack_configure = pack
    grid_configure = grid

    def pack_forget(self):
        self._manager = None

    grid_forget = grid_remove = place_forget = pack_forget

    def destroy(self):
        self._dead = True
        if self.master is not None and self in self.master.children_list:
            self.master.children_list.remove(self)
        for child in list(self.children_list):
            child.destroy()
        _STATE["widgets"].pop(self._id, None)

    def winfo_children(self):
        return list(self.children_list)

    def winfo_exists(self):
        return 0 if self._dead else 1

    def winfo_width(self):
        return 1

    winfo_height = winfo_reqwidth = winfo_reqheight = winfo_width

    def update(self):
        pass

    update_idletasks = focus = focus_set = focus_force = lift = tkraise = update

    def bind(self, sequence=None, func=None, add=None):
        if sequence and func:
            self._binds[sequence] = func
        return sequence

    def unbind(self, sequence, funcid=None):
        self._binds.pop(sequence, None)

    def bind_all(self, sequence=None, func=None, add=None):
        root = self._root()
        root.bind(sequence, func)

    def after(self, ms, func=None, *args):
        if func is None:
            return None
        _STATE["timer"] += 1
        tid = "after#%d" % _STATE["timer"]
        _STATE["timers"][tid] = (int(ms), func, args)
        if TIMER is not None:
            TIMER(tid, int(ms))
        return tid

    def after_cancel(self, tid):
        _STATE["timers"].pop(tid, None)

    def _root(self):
        w = self
        while w.master is not None:
            w = w.master
        return w

    def mainloop(self, n=0):
        pass

    def quit(self):
        self._root().destroy()

    # drawing
    def _font_css(self, default=None):
        spec = self.options.get("font") or default
        family, px, bold, italic, under = _font(spec)
        css = "font-family:%s;font-size:%s;" % (_FAMILIES.get(family.lower(), "'%s', sans-serif" % family),
                                                 _u(px))
        if bold:
            css += "font-weight:700;"
        if italic:
            css += "font-style:italic;"
        if under:
            css += "text-decoration:underline;"
        return css

    def _colours(self, bg_default=FACE, fg_default="#000000"):
        bg = _colour(self.options.get("background")) or bg_default
        fg = _colour(self.options.get("foreground")) or fg_default
        if self.options.get("state") == DISABLED:
            fg = "#6d6d6d"
        return "background:%s;color:%s;" % (bg, fg) if bg else "color:%s;" % fg

    def _size_css(self, chars=True):
        css = ""
        width = self.options.get("width")
        height = self.options.get("height")
        if width:
            css += ("width:%sch;" % float(width)) if chars else ("width:%s;" % _u(float(width)))
        if height:
            css += ("min-height:%sem;" % (1.33 * float(height))) if chars else ("height:%s;" % _u(float(height)))
        return css

    def _text(self):
        if self.options.get("textvariable") is not None:
            return str(self.options["textvariable"].get())
        return str(self.options.get("text", ""))

    def _pad_css(self, ix=1, iy=1):
        px, _ = _pads(self.options.get("padx", ix))
        py, _ = _pads(self.options.get("pady", iy))
        bd = float(self.options.get("borderwidth") or 0)
        return "padding:%s %s;" % (_u(py + bd), _u(px + bd))

    def _relief_css(self):
        relief = self.options.get("relief") or FLAT
        bd = float(self.options.get("borderwidth") or 0)
        if relief == FLAT or bd <= 0:
            return ""
        style = {"raised": "outset", "sunken": "inset", "ridge": "ridge", "groove": "groove", "solid": "solid"}
        return "border:%s %s #a0a0a0;" % (_u(bd), style.get(relief, "solid"))

    def _anchor_css(self):
        anchor = str(self.options.get("anchor") or CENTER)
        anchor = "" if anchor == CENTER else anchor
        just = self.options.get("justify") or CENTER
        h = "flex-start" if "w" in anchor else "flex-end" if "e" in anchor else "center"
        v = "flex-start" if "n" in anchor else "flex-end" if "s" in anchor else "center"
        return "justify-content:%s;align-items:%s;text-align:%s;" % (h, v, just)

    def _wrap_css(self):
        wl = self.options.get("wraplength")
        return "max-width:%s;" % _u(float(wl)) if wl else ""

    def _html(self, live):
        return ""

    def _layout(self, live, body_css=""):
        """The children, laid out by pack() or grid() as Tk would."""
        kids = [k for k in self.children_list if k._manager and not k._dead and not isinstance(k, Toplevel)]
        if any(k._manager == "grid" for k in kids):
            if any(k._manager == "pack" for k in kids):
                raise TclError("cannot use geometry manager pack inside %s which already has slaves managed "
                               "by grid" % self._path())
            cells = []
            for k in kids:
                if k._manager != "grid":
                    continue
                p = k._place
                row = int(p.get("row", 0))
                col = int(p.get("column", 0))
                rs = int(p.get("rowspan", 1))
                cs = int(p.get("columnspan", 1))
                sticky = str(p.get("sticky", "")).lower()
                hx = "stretch" if "e" in sticky and "w" in sticky else "start" if "w" in sticky else \
                    "end" if "e" in sticky else "center"
                vy = "stretch" if "n" in sticky and "s" in sticky else "start" if "n" in sticky else \
                    "end" if "s" in sticky else "center"
                padx = _pads(p.get("padx"))
                pady = _pads(p.get("pady"))
                cells.append('<div class="tk-cell" style="grid-row:%d/span %d;grid-column:%d/span %d;'
                             'justify-self:%s;align-self:%s;margin:%s %s %s %s">%s</div>'
                             % (row + 1, rs, col + 1, cs, hx, vy, _u(pady[0]), _u(padx[1]), _u(pady[1]),
                                _u(padx[0]), k._html(live)))
            return '<div class="tk-grid" style="%s">%s</div>' % (body_css, "".join(cells))
        parts = []
        group = []
        for k in kids:
            if k._manager == "place":
                p = k._place
                parts.append('<div class="tk-placed" style="left:%s;top:%s">%s</div>'
                             % (_u(float(p.get("x", 0))), _u(float(p.get("y", 0))), k._html(live)))
                continue
            side = str(k._place.get("side", TOP))
            item = self._packed(k, live, side)
            if side in (LEFT, RIGHT):
                group.append((side, item))
                continue
            if group:
                parts.append(self._row(group))
                group = []
            parts.append(item if side == TOP else item.replace('class="tk-pk', 'class="tk-pk is-bottom', 1))
        if group:
            parts.append(self._row(group))
        return '<div class="tk-pack" style="%s">%s</div>' % (body_css, "".join(parts))

    @staticmethod
    def _row(group):
        left = "".join(i for s, i in group if s == LEFT)
        right = "".join(i for s, i in reversed(group) if s == RIGHT)
        return '<div class="tk-row">%s<span class="tk-gap"></span>%s</div>' % (left, right)

    @staticmethod
    def _packed(k, live, side):
        p = k._place
        fill = str(p.get("fill", NONE))
        expand = p.get("expand", False) in (True, 1, "1", "yes", "true", YES)
        anchor = str(p.get("anchor", CENTER))
        anchor = "" if anchor == CENTER else anchor
        padx = _pads(p.get("padx"))
        pady = _pads(p.get("pady"))
        if side in (TOP, BOTTOM):
            stretch = fill in (X, BOTH)
            align = "stretch" if stretch else "flex-start" if "w" in anchor else "flex-end" if "e" in anchor \
                else "center"
        else:
            stretch = fill in (Y, BOTH)
            align = "stretch" if stretch else "flex-start" if "n" in anchor else "flex-end" if "s" in anchor \
                else "center"
        grow = "flex-grow:1;" if expand else ""
        return ('<div class="tk-pk" style="align-self:%s;%smargin:%s %s %s %s">%s</div>'
                % (align, grow, _u(pady[0]), _u(padx[1]), _u(pady[1]), _u(padx[0]), k._html(live)))

    def _path(self):
        return "." if self.master is None else ".!%s%d" % (self._kind, self._id)


class Tk(Misc):
    _kind = "tk"
    _known = {"background", "borderwidth", "relief", "padx", "pady", "cursor", "height", "width",
              "highlightthickness", "menu"}

    def __init__(self, screenName=None, baseName=None, className="Tk", useTk=1, sync=0, use=None):
        self.master = None
        self._id = _STATE["next"]
        _STATE["next"] += 1
        _STATE["widgets"][self._id] = self
        self.children_list = []
        self._manager = None
        self._place = {}
        self._binds = {}
        self._dead = False
        self.options = {}
        self._title = "tk"
        self._size = None
        _STATE["windows"].append(self)
        if _STATE["default"] is None:
            _STATE["default"] = self

    def title(self, text=None):
        if text is None:
            return self._title
        self._title = str(text)

    wm_title = title

    def geometry(self, spec=None):
        if spec is None:
            return "%dx%d+0+0" % (self._size or (200, 200))
        size = str(spec).split("+")[0]
        if "x" in size:
            w, _, h = size.partition("x")
            try:
                self._size = (int(w), int(h))
            except ValueError:
                raise TclError('bad geometry specifier "%s"' % spec)
        elif size:
            raise TclError('bad geometry specifier "%s"' % spec)

    wm_geometry = geometry

    def resizable(self, width=None, height=None):
        pass

    def minsize(self, width=None, height=None):
        pass

    maxsize = minsize

    def attributes(self, *args):
        pass

    def iconbitmap(self, *args, **kwargs):
        pass

    iconphoto = wm_attributes = overrideredirect = iconbitmap

    def protocol(self, name=None, func=None):
        pass

    def destroy(self):
        self._dead = True
        for child in list(self.children_list):
            child.destroy()
        if _STATE["default"] is self:
            _STATE["default"] = None

    def winfo_screenwidth(self):
        return 1366

    def winfo_screenheight(self):
        return 768

    def _window_html(self, live):
        bg = _colour(self.options.get("background")) or FACE
        if self._size:
            w, h = self._size
            body = "width:%s;height:%s;" % (_u(w), _u(h))
            outer = w + 2
        else:
            body = "min-width:%s;min-height:%s;" % (_u(150), _u(40))
            outer = 302
        pad = self._pad_css(0, 0) if (self.options.get("padx") or self.options.get("pady")) else ""
        inner = self._layout(live)
        return ('<div class="tk-win" style="--w:%d"><div class="tk-bar"><span class="tk-ico"></span>'
                '<span class="tk-title">%s</span><span class="tk-wb"><i class="tk-min"></i><i class="tk-max">'
                '</i><i class="tk-x"></i></span></div><div class="tk-body" style="%sbackground:%s;%s">%s</div></div>'
                % (outer, _esc(self._title), body, bg, pad, inner))


class Toplevel(Tk):
    _kind = "toplevel"

    def __init__(self, master=None, cnf=None, **kw):
        Tk.__init__(self)
        if _STATE["default"] is self:
            _STATE["default"] = None
        self.configure(cnf, **kw)


class Frame(Misc):
    _kind = "frame"
    _known = {"background", "borderwidth", "relief", "padx", "pady", "cursor", "height", "width",
              "highlightthickness", "highlightbackground", "class"}

    def _html(self, live):
        bg = _colour(self.options.get("background")) or FACE
        css = "background:%s;%s%s%s" % (bg, self._relief_css(), self._pad_css(0, 0), self._size_css(False))
        return '<div class="tk-frame" style="%s">%s</div>' % (css, self._layout(live))


class LabelFrame(Frame):
    _kind = "labelframe"
    _known = Frame._known | {"text", "font", "foreground", "labelanchor"}

    def _html(self, live):
        bg = _colour(self.options.get("background")) or FACE
        css = "background:%s;%s%s" % (bg, self._pad_css(4, 4), self._size_css(False))
        return ('<fieldset class="tk-frame tk-lf" style="%s"><legend style="%s">%s</legend>%s</fieldset>'
                % (css, self._font_css() + self._colours(bg), _esc(self.options.get("text", "")),
                   self._layout(live)))


_TEXTUAL = {"text", "textvariable", "font", "foreground", "background", "width", "height", "padx", "pady",
            "relief", "borderwidth", "anchor", "justify", "wraplength", "image", "compound", "cursor", "state",
            "activebackground", "activeforeground", "disabledforeground", "highlightthickness",
            "highlightbackground", "underline", "takefocus"}


class Label(Misc):
    _kind = "label"
    _known = _TEXTUAL
    _opts = {"borderwidth": 2, "padx": 1, "pady": 1}

    def _html(self, live):
        if self.options.get("image"):
            _note("Pictures in a window are shown as an empty box here.")
        css = (self._font_css() + self._colours() + self._pad_css(1, 1) + self._relief_css()
               + self._size_css() + self._anchor_css() + self._wrap_css())
        return '<span class="tk-label" style="%s">%s</span>' % (css, _esc(self._text()))


class Message(Label):
    _kind = "message"
    _known = _TEXTUAL | {"aspect"}


class Button(Misc):
    _kind = "button"
    _known = _TEXTUAL | {"command", "default", "overrelief", "repeatdelay", "repeatinterval"}
    _opts = {"borderwidth": 2, "padx": 1, "pady": 1}

    def invoke(self):
        if self.options.get("state") == DISABLED:
            return None
        command = self.options.get("command")
        if command is not None:
            return command()

    def flash(self):
        pass

    def _html(self, live):
        bg = _colour(self.options.get("background")) or "#e1e1e1"
        custom = self.options.get("background") is not None
        px, _ = _pads(self.options.get("padx", 1))
        py, _ = _pads(self.options.get("pady", 1))
        bd = float(self.options.get("borderwidth") or 0)
        css = (self._font_css() + self._colours(bg) + "padding:%s %s;" % (_u(py + bd + 1), _u(px + bd + 4))
               + self._size_css() + self._anchor_css() + self._wrap_css())
        cls = "tk-btn" + (" is-coloured" if custom else "")
        if self.options.get("state") == DISABLED:
            cls += " is-off"
        if live:
            return ('<button type="button" class="%s" data-tk="%d" style="%s"%s>%s</button>'
                    % (cls, self._id, css, " disabled" if self.options.get("state") == DISABLED else "",
                       _esc(self._text())))
        return '<span class="%s" style="%s">%s</span>' % (cls, css, _esc(self._text()))


class Entry(Misc):
    _kind = "entry"
    _known = {"textvariable", "font", "foreground", "background", "width", "relief", "borderwidth", "justify",
              "show", "state", "cursor", "insertbackground", "highlightthickness", "highlightbackground",
              "disabledforeground", "readonlybackground", "takefocus", "exportselection", "validate",
              "validatecommand"}

    def __init__(self, master=None, cnf=None, **kw):
        self._value = ""
        Misc.__init__(self, master, cnf, **kw)

    def _get(self):
        var = self.options.get("textvariable")
        return var.get() if var is not None else self._value

    def _put(self, text):
        var = self.options.get("textvariable")
        if var is not None:
            var.set(text)
        else:
            self._value = text

    def _index(self, index):
        text = self._get()
        if index in (END, "end"):
            return len(text)
        if index in (INSERT, "insert"):
            return len(text)
        try:
            return max(0, min(len(text), int(index)))
        except (TypeError, ValueError):
            raise TclError('bad entry index "%s"' % index)

    def get(self):
        return self._get()

    def insert(self, index, string):
        text = self._get()
        i = self._index(index)
        self._put(text[:i] + str(string) + text[i:])

    def delete(self, first, last=None):
        text = self._get()
        a = self._index(first)
        b = a + 1 if last is None else self._index(last)
        if b > a:
            self._put(text[:a] + text[b:])

    def _html(self, live):
        bg = _colour(self.options.get("background")) or "#ffffff"
        css = (self._font_css() + self._colours(bg) + "width:%sch;" % float(self.options.get("width") or 20)
               + "text-align:%s;" % (self.options.get("justify") or LEFT))
        shown = self._get()
        if self.options.get("show"):
            shown = str(self.options["show"])[:1] * len(shown)
        if live:
            kind = "password" if self.options.get("show") else "text"
            return ('<input class="tk-entry" type="%s" data-tk="%d" style="%s" value="%s" autocomplete="off" '
                    'spellcheck="false" aria-label="Box to type in"%s>'
                    % (kind, self._id, css, _esc(self._get()),
                       " disabled" if self.options.get("state") == DISABLED else ""))
        return '<span class="tk-entry" style="%s">%s</span>' % (css, _esc(shown) or "&#8203;")


class Canvas(Misc):
    _kind = "canvas"
    _known = {"background", "width", "height", "borderwidth", "relief", "highlightthickness",
              "highlightbackground", "cursor", "scrollregion", "confine", "takefocus"}

    def __init__(self, master=None, cnf=None, **kw):
        self._items = []
        Misc.__init__(self, master, cnf, **kw)

    def _add(self, kind, coords, kw):
        flat = []
        for c in coords:
            if isinstance(c, (tuple, list)):
                flat.extend(float(v) for v in c)
            else:
                flat.append(float(c))
        for key in ("fill", "outline"):
            if key in kw and kw[key] != "":
                _colour(kw[key])
        self._items.append({"kind": kind, "xy": flat, "opts": dict(kw), "id": len(self._items) + 1})
        return len(self._items)

    def create_line(self, *coords, **kw):
        return self._add("line", coords, kw)

    def create_rectangle(self, *coords, **kw):
        return self._add("rect", coords, kw)

    def create_oval(self, *coords, **kw):
        return self._add("oval", coords, kw)

    def create_polygon(self, *coords, **kw):
        return self._add("poly", coords, kw)

    def create_text(self, *coords, **kw):
        return self._add("text", coords, kw)

    def _item(self, item):
        for it in self._items:
            if it["id"] == item:
                return it
        return None

    def coords(self, item, *coords):
        it = self._item(item)
        if it is None:
            return []
        if coords:
            flat = []
            for c in coords:
                if isinstance(c, (tuple, list)):
                    flat.extend(float(v) for v in c)
                else:
                    flat.append(float(c))
            it["xy"] = flat
        return list(it["xy"])

    def move(self, item, dx, dy):
        targets = self._items if item == "all" else [self._item(item)]
        for it in targets:
            if it:
                it["xy"] = [v + (dx if i % 2 == 0 else dy) for i, v in enumerate(it["xy"])]

    def itemconfig(self, item, **kw):
        it = self._item(item)
        if it:
            it["opts"].update(kw)

    itemconfigure = itemconfig

    def delete(self, *items):
        if "all" in items:
            self._items = []
        else:
            self._items = [it for it in self._items if it["id"] not in items]

    def _html(self, live):
        w = float(self.options.get("width") or 378)
        h = float(self.options.get("height") or 265)
        bg = _colour(self.options.get("background")) or FACE
        out = []
        for it in self._items:
            o = it["opts"]
            xy = it["xy"]
            fill = _colour(o.get("fill")) if o.get("fill") not in (None, "") else None
            outline = _colour(o.get("outline")) if o.get("outline") not in (None, "") else None
            width = float(o.get("width", 1))
            if it["kind"] == "line" and len(xy) >= 4:
                pts = " ".join("%g,%g" % (xy[i], xy[i + 1]) for i in range(0, len(xy) - 1, 2))
                out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%g"/>'
                           % (pts, fill or "#000000", width))
            elif it["kind"] in ("rect", "oval") and len(xy) >= 4:
                x1, y1, x2, y2 = min(xy[0], xy[2]), min(xy[1], xy[3]), max(xy[0], xy[2]), max(xy[1], xy[3])
                stroke = outline if "outline" in o else "#000000"
                paint = 'fill="%s" stroke="%s" stroke-width="%g"' % (fill or "none", stroke or "none", width)
                if it["kind"] == "rect":
                    out.append('<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x1, y1, x2 - x1, y2 - y1, paint))
                else:
                    out.append('<ellipse cx="%g" cy="%g" rx="%g" ry="%g" %s/>'
                               % ((x1 + x2) / 2, (y1 + y2) / 2, (x2 - x1) / 2, (y2 - y1) / 2, paint))
            elif it["kind"] == "poly" and len(xy) >= 6:
                pts = " ".join("%g,%g" % (xy[i], xy[i + 1]) for i in range(0, len(xy) - 1, 2))
                out.append('<polygon points="%s" fill="%s" stroke="%s"/>'
                           % (pts, fill or ("#000000" if "fill" not in o else "none"), outline or "none"))
            elif it["kind"] == "text" and len(xy) >= 2:
                family, px, bold, italic, _ = _font(o.get("font"))
                out.append('<text x="%g" y="%g" fill="%s" font-size="%g" font-family="%s" text-anchor="middle" '
                           'dominant-baseline="central"%s>%s</text>'
                           % (xy[0], xy[1], fill or "#000000", px,
                              _esc(_FAMILIES.get(family.lower(), family)), ' font-weight="700"' if bold else "",
                              _esc(o.get("text", ""))))
        return ('<svg class="tk-canvas" viewBox="0 0 %g %g" style="width:%s;height:%s;background:%s" '
                'aria-hidden="true">%s</svg>' % (w, h, _u(w), _u(h), bg, "".join(out)))


class _Unsupported(Misc):
    _known = _TEXTUAL | {"command", "variable", "value", "from_", "to", "orient", "length", "resolution",
                         "onvalue", "offvalue", "selectmode", "listvariable", "wrap", "tickinterval",
                         "showvalue", "label", "sliderlength", "indicatoron", "selectcolor", "values"}

    def __init__(self, master=None, cnf=None, **kw):
        _note("This program uses a %s, which is not shown here. Run it in Thonny or IDLE to see it."
              % type(self).__name__)
        Misc.__init__(self, master, cnf, **kw)

    def get(self, *args):
        return ""

    def insert(self, *args):
        pass

    def delete(self, *args):
        pass

    def set(self, *args):
        pass

    def select(self):
        pass

    deselect = invoke = select


class Checkbutton(_Unsupported):
    pass


class Radiobutton(_Unsupported):
    pass


class Scale(_Unsupported):
    pass


class Listbox(_Unsupported):
    pass


class Text(_Unsupported):
    pass


class Spinbox(_Unsupported):
    pass


class Scrollbar(_Unsupported):
    pass


class Menu(_Unsupported):
    pass


class PhotoImage(object):
    def __init__(self, *args, **kwargs):
        _note("Pictures in a window are shown as an empty box here.")

    def subsample(self, *args):
        return self

    zoom = subsample

    def width(self):
        return 0

    height = width


# ---------------------------------------------------------------- dialogs

def _dialog(kind, title, message):
    _STATE["dialogs"].append({"kind": kind, "title": str(title or ""), "message": str(message or "")})
    if DIALOG is not None:
        return DIALOG(kind, str(title or ""), str(message or ""))
    return {"askyesno": True, "askokcancel": True, "askquestion": "yes", "askretrycancel": True,
            "askyesnocancel": True}.get(kind, "ok")


messagebox = types.ModuleType("tkinter.messagebox")
for _kind in ("showinfo", "showwarning", "showerror", "askyesno", "askokcancel", "askquestion",
              "askretrycancel", "askyesnocancel"):
    setattr(messagebox, _kind, (lambda k: lambda title=None, message=None, **kw: _dialog(k, title, message))(_kind))

simpledialog = types.ModuleType("tkinter.simpledialog")


def _ask(kind):
    def ask(title, prompt, **kw):
        answer = _dialog(kind, title, prompt)
        if answer in (None, True, "ok"):
            return kw.get("initialvalue")
        if kind == "askinteger":
            try:
                return int(answer)
            except (TypeError, ValueError):
                return None
        if kind == "askfloat":
            try:
                return float(answer)
            except (TypeError, ValueError):
                return None
        return answer
    return ask


simpledialog.askstring = _ask("askstring")
simpledialog.askinteger = _ask("askinteger")
simpledialog.askfloat = _ask("askfloat")

font = types.ModuleType("tkinter.font")


class _Font(object):
    def __init__(self, root=None, font=None, name=None, exists=False, **options):
        self.options = options

    def configure(self, **kw):
        self.options.update(kw)

    config = configure


font.Font = _Font
font.families = lambda root=None: ("Arial", "Comic Sans MS", "Courier New", "Segoe UI", "Times New Roman")

ttk = types.ModuleType("tkinter.ttk")
for _name in ("Label", "Button", "Entry", "Frame", "LabelFrame"):
    setattr(ttk, _name, globals()[_name])
for _name in ("Checkbutton", "Radiobutton", "Scale", "Spinbox", "Scrollbar"):
    setattr(ttk, _name, globals()[_name])
ttk.Combobox = type("Combobox", (_Unsupported,), {})
ttk.Progressbar = type("Progressbar", (_Unsupported,), {})
ttk.Style = type("Style", (object,), {"__init__": lambda self, *a, **k: None,
                                      "configure": lambda self, *a, **k: None,
                                      "theme_use": lambda self, *a, **k: None})

constants = sys.modules[__name__]
for _sub in ("messagebox", "simpledialog", "font", "ttk"):
    sys.modules[__name__ + "." + _sub] = globals()[_sub]
sys.modules[__name__ + ".constants"] = constants


# ------------------------------------------------- what the runner calls

def _start():
    """Forget every window, before the next program runs."""
    _STATE.update({"windows": [], "widgets": {}, "timers": {}, "next": 0, "timer": 0, "dialogs": [], "notes": [],
                   "default": None})


def _open():
    return [w for w in _STATE["windows"] if not w._dead]


def _html(live=False):
    """Every open window, drawn."""
    return "".join(w._window_html(live) for w in _open())


def _click(wid):
    w = _STATE["widgets"].get(int(wid))
    if w is None or w._dead:
        return
    if isinstance(w, Button):
        w.invoke()
    func = w._binds.get("<Button-1>") or w._binds.get("<Button>") or w._binds.get("<ButtonPress-1>")
    if func:
        func(Event(w))


def _typed(wid, text):
    w = _STATE["widgets"].get(int(wid))
    if isinstance(w, Entry):
        w._put(str(text))


def _key(wid, keysym, char):
    """A key pressed in a box, or anywhere in the window."""
    w = _STATE["widgets"].get(int(wid)) if wid is not None and str(wid) != "" else None
    names = ["<Key-%s>" % keysym, "<KeyPress-%s>" % keysym, "<%s>" % keysym, "<Key>", "<KeyPress>"]
    if keysym == "Return":
        names.insert(0, "<Return>")
    for target in ([w] if w is not None else []) + _open():
        for name in names:
            func = target._binds.get(name)
            if func:
                func(Event(w or target, keysym, char))
                return


def _fire(tid):
    timer = _STATE["timers"].pop(tid, None)
    if timer is not None:
        ms, func, args = timer
        func(*args)


def _press(text):
    """Press the button showing this text: the build's way of clicking."""
    for w in list(_STATE["widgets"].values()):
        if isinstance(w, Button) and not w._dead and w._text() == text:
            w.invoke()
            return
    raise TclError("no button says %r" % text)


def _type_into(n, text):
    """Type into the nth box to type in (counting from 0)."""
    boxes = [w for w in _STATE["widgets"].values() if isinstance(w, Entry) and not w._dead]
    boxes[n]._put(str(text))


def _notes():
    return list(_STATE["notes"])


def _dialogs():
    return list(_STATE["dialogs"])
