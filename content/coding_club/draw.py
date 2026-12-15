"""The pictures on the Coding Club's pages.

Nothing here is a photograph of a screen: every picture is drawn from the
program it shows. A turtle's drawing is drawn from what the turtle did, a
tkinter window from the window the program built, and the micro:bit's
lights from what the simulated board showed. The editors (Thonny, the
micro:bit Python Editor, the Web Studio) are drawn in the browser's own
type, so a picture is sharp at any size and prints cleanly.

A picture is drawn at its own design width in "u", a unit the stylesheet
sets to the width the picture has on the page divided by that design width,
so the whole picture, words included, scales as one.

Something to click is ringed and numbered with `hi`: hi("run") rings the
Run button, and the caption says what to do.
"""
import html
import math
import re

from mskbuild import markup


def esc(s):
    return html.escape(str(s), quote=True)


def u(n):
    """A length in design pixels."""
    return "calc(%s*var(--u))" % ("%.2f" % n).rstrip("0").rstrip(".")


def ring(name, hi):
    """The class and number that ring a part of a picture to click."""
    if not hi:
        return ""
    names = [h.strip() for h in hi.split(",")] if isinstance(hi, str) else list(hi)
    if name in names:
        n = names.index(name) + 1
        return ' data-hi="%d"' % n if len(names) > 1 else ' data-hi=""'
    return ""


def figure(kind, inner, caption, label, design=None, extra_cls="", live=False):
    """A picture with its caption. `label` says in words what the picture
    shows, for anyone who cannot see it."""
    style = ' style="--dw:%d"' % design if design else ""
    if live:
        pic = '<div class="cc-pic">%s</div>' % inner
    else:
        pic = '<div class="cc-pic" role="img" aria-label="%s">%s</div>' % (esc(label), inner)
    cap = "<figcaption>%s</figcaption>" % markup.inline(caption) if caption else ""
    return '<figure class="cc-shot cc-shot--%s%s"%s>%s%s</figure>' % (kind, extra_cls, style, pic, cap)


WINDOW_BUTTONS = '<span class="tk-wb"><i class="tk-min"></i><i class="tk-max"></i><i class="tk-x"></i></span>'


# ------------------------------------------------------------- code lines

def highlight_line(line, lang):
    if lang == "python":
        return markup._highlight(line, "python")
    if lang in ("html", "css", "js"):
        from . import web
        return web.highlight(line, lang)
    return esc(line)


def code_window(code, lang, first=1, count=None, mark=()):
    """Numbered lines of code, as an editor shows them."""
    lines = code.split("\n")
    if count is None:
        count = len(lines)
    rows = []
    for i in range(first - 1, min(len(lines), first - 1 + count)):
        cls = ' class="is-new"' if (i + 1) in mark else ""
        rows.append('<span%s><b>%d</b>%s</span>' % (cls, i + 1, highlight_line(lines[i], lang) or " "))
    return "".join(rows)


def scroll_to(code, mark, rows, focus=False):
    """The first line an editor this many rows tall shows, scrolled so the
    marked lines are in view, as a student scrolling down would see it. With
    focus, when the marked lines do not all fit, it shows the window holding
    the most of them (the lower one on a tie), not the first."""
    n = len(code.split("\n"))
    if n <= rows or not mark:
        return 1
    if focus and max(mark) - min(mark) > rows - 4:
        def held(s):
            return [m for m in mark if s <= m < s + rows]
        mark = held(max(range(1, n - rows + 2), key=lambda s: (len(held(s)), s)))
    last = max(mark)
    first = min(mark)
    start = max(1, min(first - 2, last - rows + 2))
    if focus:
        # the last new line stays in view too
        start = max(start, last - rows + 1)
    return max(1, min(start, n - rows + 1))


# ------------------------------------------------------------------ turtle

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
FAMILIES = {"arial": "Arial, Helvetica, sans-serif", "courier": "'Courier New', monospace",
            "times": "'Times New Roman', serif", "comic sans ms": "'Comic Sans MS', cursive",
            "verdana": "Verdana, sans-serif", "helvetica": "Helvetica, Arial, sans-serif",
            "impact": "Impact, sans-serif", "georgia": "Georgia, serif"}


def _f(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


def _shape_points(x, y, h, shape, stretch):
    pts = SHAPES.get(shape, SHAPES["classic"])
    wid, ln = stretch
    a = math.radians(h)
    c, s = math.cos(a), math.sin(a)
    out = []
    for sx, sy in pts:
        sx, sy = sx * wid, sy * ln
        wx = x + sy * c + sx * s
        wy = y + sy * s - sx * c
        out.append("%s,%s" % (_f(wx), _f(-wy)))
    return " ".join(out)


def turtle_bounds(rec):
    xs, ys = [0.0], [0.0]
    for it in rec["items"]:
        if it.get("gone") or it.get("pending"):
            continue
        k = it["kind"]
        if k == "line":
            xs += [it["x1"], it["x2"]]
            ys += [it["y1"], it["y2"]]
        elif k == "fill":
            xs += [p[0] for p in it["points"]]
            ys += [p[1] for p in it["points"]]
        elif k == "dot":
            r = it["size"] / 2
            xs += [it["x"] - r, it["x"] + r]
            ys += [it["y"] - r, it["y"] + r]
        elif k == "text":
            px = it["font"][1] * 4 / 3
            w = len(it["text"]) * px * 0.56
            left = {"left": 0, "center": -w / 2, "right": -w}[it["align"]]
            xs += [it["x"] + left, it["x"] + left + w]
            ys += [it["y"], it["y"] + px * 1.15]
        elif k == "stamp":
            r = 18 * max(it["stretch"])
            xs += [it["x"] - r, it["x"] + r]
            ys += [it["y"] - r, it["y"] + r]
    for t in rec["turtles"]:
        if t["visible"]:
            r = 18 * max(t["stretch"])
            xs += [t["x"] - r, t["x"] + r]
            ys += [t["y"] - r, t["y"] + r]
    return xs, ys


def turtle_svg(rec, cls="tw-canvas"):
    """The turtle's drawing as an SVG, centred on the middle of the window
    where the turtle starts, with room round the drawing."""
    xs, ys = turtle_bounds(rec)
    half_w = max(240.0, max(abs(v) for v in xs) + 30)
    half_h = max(180.0, max(abs(v) for v in ys) + 30)
    if half_w / half_h < 4 / 3:
        half_w = half_h * 4 / 3
    else:
        half_h = half_w * 3 / 4
    out = []
    poly = None

    def flush():
        if poly:
            pts = " ".join("%s,%s" % (_f(x), _f(-y)) for x, y in poly["pts"])
            out.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"/>'
                       % (pts, poly["colour"], _f(max(1, poly["width"]))))

    for it in rec["items"]:
        if it.get("gone") or it.get("pending"):
            continue
        k = it["kind"]
        if k == "line":
            if poly and poly["colour"] == it["colour"] and poly["width"] == it["width"] \
                    and abs(poly["pts"][-1][0] - it["x1"]) < 1e-6 and abs(poly["pts"][-1][1] - it["y1"]) < 1e-6:
                poly["pts"].append((it["x2"], it["y2"]))
                continue
            flush()
            poly = {"colour": it["colour"], "width": it["width"], "pts": [(it["x1"], it["y1"]), (it["x2"], it["y2"])]}
            continue
        flush()
        poly = None
        if k == "fill":
            if len(it["points"]) > 2:
                d = "M" + "L".join("%s,%s" % (_f(x), _f(-y)) for x, y in it["points"]) + "Z"
                out.append('<path d="%s" fill="%s" fill-rule="evenodd"/>' % (d, it["colour"]))
        elif k == "dot":
            out.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'
                       % (_f(it["x"]), _f(-it["y"]), _f(it["size"] / 2), it["colour"]))
        elif k == "text":
            family, size, style = it["font"]
            px = size * 4 / 3
            anchor = {"left": "start", "center": "middle", "right": "end"}[it["align"]]
            weight = ' font-weight="700"' if "bold" in style else ""
            italic = ' font-style="italic"' if "italic" in style else ""
            out.append('<text x="%s" y="%s" fill="%s" font-family="%s" font-size="%s" text-anchor="%s"%s%s>%s</text>'
                       % (_f(it["x"] - 1), _f(-it["y"] - 0.212 * px), it["colour"],
                          esc(FAMILIES.get(family.lower(), family)), _f(px), anchor, weight, italic, esc(it["text"])))
        elif k == "stamp":
            out.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width="%s"/>'
                       % (_shape_points(it["x"], it["y"], it["h"], it["shape"], it["stretch"]), it["fill"],
                          it["pen"], _f(it["outline"])))
    flush()
    for t in rec["turtles"]:
        if t["visible"] and t["shape"] != "blank":
            out.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width="%s"/>'
                       % (_shape_points(t["x"], t["y"], t["h"], t["shape"], t["stretch"]), t["fill"], t["pen"],
                          _f(t["outline"])))
    return ('<svg class="%s" viewBox="%s %s %s %s" style="background:%s" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>'
            % (cls, _f(-half_w), _f(-half_h), _f(2 * half_w), _f(2 * half_h), rec["bg"], "".join(out)))


def turtle_window(rec):
    return ('<div class="tw-win"><div class="tk-bar"><span class="tw-ico"></span><span class="tk-title">%s</span>%s'
            '</div>%s</div>' % (esc(rec["title"]), WINDOW_BUTTONS, turtle_svg(rec)))


# ---------------------------------------------------------------- tkinter

def tk_window(html_text, dialogs=()):
    """The window a tkinter program opened, with a pop up box over it if
    the program showed one last."""
    box = ""
    if dialogs:
        d = dialogs[-1]
        icon = {"showinfo": "i", "showwarning": "!", "showerror": "x"}.get(d["kind"], "?")
        buttons = {"askyesno": ["Yes", "No"], "askokcancel": ["OK", "Cancel"], "askquestion": ["Yes", "No"],
                   "askretrycancel": ["Retry", "Cancel"], "askyesnocancel": ["Yes", "No", "Cancel"]}.get(d["kind"], ["OK"])
        box = ('<div class="tk-dialog"><div class="tk-bar"><span class="tk-title">%s</span><span class="tk-wb">'
               '<i class="tk-x"></i></span></div><div class="tk-dbody"><span class="tk-dicon is-%s">%s</span>'
               '<span class="tk-dmsg">%s</span></div><div class="tk-dfoot">%s</div></div>'
               % (esc(d["title"]), d["kind"], icon, esc(d["message"]).replace("\n", "<br>"),
                  "".join('<span class="tk-btn">%s</span>' % b for b in buttons)))
    return '<div class="tk-stage">%s%s</div>' % (html_text, box)


# ------------------------------------------------------------------ Thonny

def _icon(name):
    """Small toolbar pictures for the drawn editors."""
    paths = {
        "new": '<path d="M5 2h8l5 5v14H5z" fill="#fff" stroke="#6b7a86" stroke-width="1.4"/>'
               '<path d="M13 2v5h5" fill="none" stroke="#6b7a86" stroke-width="1.4"/>'
               '<circle cx="17" cy="17" r="5" fill="#3aa757"/><path d="M17 14v6M14 17h6" stroke="#fff" stroke-width="2"/>',
        "load": '<path d="M2 6h7l2 2h10v12H2z" fill="#f2c14e" stroke="#b8862b" stroke-width="1.3"/>'
                '<path d="M2 10h19" stroke="#b8862b" stroke-width="1.1"/>',
        "save": '<rect x="3" y="3" width="18" height="18" rx="2" fill="#4a78c2"/><rect x="7" y="3" width="10" height="6" '
                'fill="#dfe8f7"/><rect x="6" y="13" width="12" height="7" fill="#fff"/>',
        "run": '<circle cx="12" cy="12" r="10" fill="#2e9e4f"/><path d="M9.5 7.5v9l7.5-4.5z" fill="#fff"/>',
        "debug": '<ellipse cx="12" cy="13" rx="5.5" ry="7" fill="#8c6a3f"/><path d="M12 6v14M6 10l-3-2M18 10l3-2M6 '
                 '15H2M18 15h4M7 19l-3 2M17 19l3 2" stroke="#5b4426" stroke-width="1.5"/>',
        "over": '<path d="M4 15a8 8 0 0 1 15-4" fill="none" stroke="#2c6fbb" stroke-width="2.2"/>'
                '<path d="M20 6v6h-6" fill="none" stroke="#2c6fbb" stroke-width="2.2"/><circle cx="12" cy="19" r="2" fill="#2c6fbb"/>',
        "into": '<path d="M12 3v12M7 10l5 5 5-5" fill="none" stroke="#2c6fbb" stroke-width="2.2"/><circle cx="12" cy="20" '
                'r="2" fill="#2c6fbb"/>',
        "out": '<path d="M12 17V5M7 10l5-5 5 5" fill="none" stroke="#2c6fbb" stroke-width="2.2"/><circle cx="12" cy="20" '
               'r="2" fill="#2c6fbb"/>',
        "resume": '<path d="M5 5v14l10-7z" fill="#2c6fbb"/><rect x="16" y="5" width="3" height="14" fill="#2c6fbb"/>',
        "stop": '<path d="M8 2h8l6 6v8l-6 6H8l-6-6V8z" fill="#d23b3b"/><rect x="8" y="8" width="8" height="8" fill="#fff"/>',
    }
    return '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % paths[name]


def thonny(code="", file="untitled", shell=None, hi=None, mark=(), rows=14, dialog=None, running=None):
    """Thonny's window: the toolbar, the editor with the file open and the
    Shell below. shell is the lines after the >>> prompt; dialog="save"
    draws the Save As box over it, asking for the file name."""
    tools = []
    for name, label in (("new", "New"), ("load", "Load"), ("save", "Save"), (None, None), ("run", "Run"),
                        ("debug", "Debug"), ("over", "Step over"), ("into", "Step into"), ("out", "Step out"),
                        ("resume", "Resume"), (None, None), ("stop", "Stop")):
        if name is None:
            tools.append('<i class="th-sep"></i>')
            continue
        cls = "th-tool" + (" is-debug" if name in ("debug", "over", "into", "out", "resume") else "")
        tools.append('<span class="%s"%s>%s<small>%s</small></span>' % (cls, ring(name, hi), _icon(name), label))
    lines = code.split("\n") if code else [""]
    first = scroll_to(code, mark, rows)
    editor = code_window(code if code else "", "python", first, rows, mark) if code else '<span><b>1</b> </span>'
    title = file if file != "untitled" else "&lt;untitled&gt;"
    if shell is None:
        shell = []
    shell_html = ""
    for line in shell:
        if line.startswith(">>> "):
            shell_html += '<span class="th-prompt">&gt;&gt;&gt; <em>%s</em></span>' % esc(line[4:])
        elif line.startswith("!"):
            shell_html += '<span class="th-err">%s</span>' % esc(line[1:])
        else:
            shell_html += '<span>%s</span>' % esc(line)
    shell_html += '<span class="th-prompt">&gt;&gt;&gt; <i class="th-caret"></i></span>'
    box = ""
    if dialog == "save":
        box = ('<div class="th-dialog"><div class="tk-bar"><span class="tk-title">Save As</span><span class="tk-wb">'
               '<i class="tk-x"></i></span></div><div class="th-dbody"><span class="th-dfolder">Documents</span>'
               '<span class="th-dlabel">File name:</span><span class="th-dname"%s>%s</span>'
               '<span class="th-dlabel">Save as type:</span><span class="th-dtype">Python files (*.py)</span></div>'
               '<div class="tk-dfoot"><span class="tk-btn is-default"%s>Save</span><span class="tk-btn">Cancel</span>'
               '</div></div>' % (ring("name", hi), esc(file), ring("save-ok", hi)))
    return ('<div class="th-win"><div class="tk-bar is-thonny"><span class="th-logo"></span><span class="tk-title">'
            'Thonny <span class="th-path">%s</span></span>%s</div><div class="th-menu"><span>File</span><span>Edit</span>'
            '<span>View</span><span%s>Run</span><span>Tools</span><span>Help</span></div><div class="th-tools">%s</div>'
            '<div class="th-ed"><div class="th-tab"%s><span>%s</span><i></i></div><div class="th-code"%s>%s</div></div>'
            '<div class="th-shell"><div class="th-tab"><span>Shell</span></div><div class="th-out"%s>%s</div></div>%s</div>'
            % (esc(file), WINDOW_BUTTONS, ring("menu-run", hi), "".join(tools), ring("tab", hi), title,
               ring("editor", hi), editor, ring("shell", hi), shell_html, box))


# -------------------------------------------------------------- micro:bit

_BOARDS = [0]


def microbit_board(grid, hi=None, cls="mb-board", pressed=None):
    """The front of a micro:bit, its 25 lights showing grid (5 rows of 0 to 9)."""
    leds = []
    for y in range(5):
        for x in range(5):
            v = grid[y][x]
            cx, cy = 132 + x * 24, 72 + y * 24
            if v:
                op = 0.35 + 0.65 * v / 9
                leds.append('<rect x="%d" y="%d" width="7" height="12" rx="1.5" fill="#ff3b30" opacity="%s" '
                            'filter="url(#mbglow)"/>' % (cx - 3.5, cy - 6, _f(op)))
            else:
                leds.append('<rect x="%d" y="%d" width="7" height="12" rx="1.5" fill="#4a4a4a"/>' % (cx - 3.5, cy - 6))
    pads = []
    big = [(42, "0"), (106, "1"), (180, "2"), (254, "3V"), (318, "GND")]
    for x in range(24, 340, 6):
        if all(abs(x - bx) > 22 for bx, _ in big):
            pads.append('<rect x="%d" y="216" width="3.4" height="26" fill="#d9a441"/>' % x)
    for bx, label in big:
        pads.append('<rect x="%d" y="208" width="40" height="40" rx="5" fill="#d9a441"/><circle cx="%d" cy="222" r="9" '
                    'fill="#1d1d1d"/><text x="%d" y="243" font-size="10" text-anchor="middle" fill="#3a2a08" '
                    'font-family="Arial, sans-serif" font-weight="700">%s</text>' % (bx - 20, bx, bx, label))

    def button(x, letter, key):
        down = ' class="is-down"' if pressed and key in pressed else ""
        return ('<g%s%s><text x="%d" y="88" font-size="15" text-anchor="middle" fill="#e6e6e6" '
                'font-family="Arial, sans-serif" font-weight="700">%s</text><rect x="%d" y="98" width="36" height="36" '
                'rx="4" fill="#3c3c3c"/><circle cx="%d" cy="116" r="12" fill="#111"/><circle cx="%d" cy="116" r="12" '
                'fill="none" stroke="#5a5a5a" stroke-width="1.5"/></g>'
                % (ring("button-" + key, hi), down, x, letter, x - 18, x, x))
    _BOARDS[0] += 1
    glow = "mbglow%d" % _BOARDS[0]
    return ('<svg class="%s" viewBox="0 0 360 252" aria-hidden="true" focusable="false"><defs><filter id="%s" '
            'x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode '
            'in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
            '<rect x="2" y="2" width="356" height="248" rx="22" fill="#222"/>'
            '<g%s><rect x="158" y="18" width="44" height="20" rx="10" fill="none" stroke="#d9a441" stroke-width="3.5"/>'
            '</g>%s%s%s%s</svg>' % (cls, glow, ring("logo", hi), "".join(leds).replace("url(#mbglow)", "url(#%s)" % glow),
                                    button(56, "A", "a"), button(304, "B", "b"), "".join(pads)))


def microbit_editor(code, grid, hi=None, mark=(), sensors=(), rows=13, project="My project", pressed=None,
                    running=True, values=None, focus=False):
    """The micro:bit Python Editor: the code, the buttons under it, and the
    simulator with the board, its play button and the sensors in use."""
    values = values or {}
    side = "".join('<span class="mb-tab%s"%s><i></i>%s</span>' % (" is-on" if n == "Reference" else "",
                                                                   ring("tab-" + n.lower(), hi), n)
                   for n in ("Reference", "Ideas", "API", "Project"))
    first = scroll_to(code, mark, rows, focus)
    lines = code_window(code, "python", first, rows, mark)
    sens = []
    for s in sensors:
        if s == "shake":
            sens.append('<div class="mb-sensor"><b>Accelerometer</b><span class="mb-select">shake</span>'
                        '<span class="mb-sbtn"%s>Send gesture</span></div>' % ring("shake", hi))
        elif s in ("light", "temp", "sound"):
            name, unit, lo, top = {"light": ("Light level", "", 0, 255), "temp": ("Temperature", "°C", -5, 50),
                                   "sound": ("Sound level", "", 0, 255)}[s]
            v = values.get(s, {"light": 127, "temp": 21, "sound": 0}[s])
            pc = 100.0 * (v - lo) / (top - lo)
            sens.append('<div class="mb-sensor"%s><b>%s</b><span class="mb-slider"><i style="width:%s%%"></i>'
                        '<em style="left:%s%%"></em></span><span class="mb-val">%s%s</span></div>'
                        % (ring(s, hi), name, _f(pc), _f(pc), v, unit))
        elif s == "tilt":
            sens.append('<div class="mb-sensor"%s><b>Accelerometer</b><span class="mb-axis">x <span class="mb-slider">'
                        '<i style="width:%s%%"></i><em style="left:%s%%"></em></span></span></div>'
                        % (ring("tilt", hi), _f(50 + values.get("x", 0) / 41), _f(50 + values.get("x", 0) / 41)))
        elif s == "logo":
            sens.append('<div class="mb-sensor"><b>Logo</b><span class="mb-sbtn"%s>Touch</span></div>' % ring("logo", hi))
        elif s == "radio":
            # the radio: the group, the last message heard, and a box to send one, as another micro:bit would
            sens.append('<div class="mb-sensor"%s><b>Radio</b><span class="mb-select">group %s</span>'
                        '<span class="mb-radio">%s</span><span class="mb-sbtn">Send</span></div>'
                        % (ring("radio", hi), esc(str(values.get("group", 7))), esc(str(values.get("radio", "")))))
    return ('<div class="mb-ed"><div class="mb-side"><span class="mb-mark"><i></i></span>%s</div><div class="mb-main">'
            '<div class="mb-head"><span class="mb-proj">%s</span><span class="mb-zoom"><i></i><i></i></span></div>'
            '<div class="mb-code"%s>%s</div><div class="mb-foot"><span class="mb-send"%s><i></i>Send to micro:bit</span>'
            '<span class="mb-save"%s>Save</span><span class="mb-open"%s>Open…</span></div></div>'
            '<div class="mb-sim"><div class="mb-simhead">Simulator</div>%s<div class="mb-ctl"><span class="mb-play%s"%s>'
            '<i></i></span><span class="mb-ctl2"></span><span class="mb-ctl3"></span></div>%s</div></div>'
            % (side, esc(project), ring("code", hi), lines, ring("send", hi), ring("save", hi), ring("open", hi),
               microbit_board(grid, hi, pressed=pressed), " is-stop" if running else "", ring("play", hi),
               "".join(sens)))


# ------------------------------------------------------------- web pages

def browser(srcdoc, address="my-page.html", height=360, title="The finished page", thumb=False, scripts=False,
            fit=None):
    """A browser window showing a live page: the step's code, run. A
    thumbnail shows the page as it first loads, with its scripts off unless
    it needs them to draw (a game), and nobody can click or tab into it.
    fit=(width, height, rest) is for a page that is mostly a canvas of that
    size which shrinks to fit: the window is then as tall as the canvas
    shrunk to the window's width, plus rest pixels for the words, up to
    height. Browsers without container units keep the plain height."""
    if thumb:
        frame = 'sandbox="%s" tabindex="-1" aria-hidden="true" inert' % ("allow-scripts" if scripts else "")
    else:
        frame = 'sandbox="allow-scripts allow-modals"'
    style = "height:%dpx" % height
    if fit:
        w, h, rest = fit
        style += ";height:calc(min(%dpx, (100cqw - 18px) * %s) + %dpx)" % (h, ("%.4f" % (h / w)).rstrip("0"), rest)
    return ('<div class="wb-win"><div class="wb-bar"><span class="wb-dots"><i></i><i></i><i></i></span>'
            '<span class="wb-addr">%s</span></div><iframe class="wb-frame" %s loading="lazy" title="%s" '
            'style="%s" srcdoc="%s"></iframe></div>'
            % (esc(address), frame, esc(title), style, esc(srcdoc)))


def studio(files, tab="index.html", hi=None, mark=(), rows=13, preview=None, project="My page"):
    """The Web Studio: a tab for each file, the code, and the page beside it."""
    tabs = "".join('<span class="ws-tab%s"%s>%s</span>' % (" is-on" if n == tab else "", ring("tab-" + n, hi), n)
                   for n in ("index.html", "style.css", "script.js"))
    lang = {"index.html": "html", "style.css": "css", "script.js": "js"}[tab]
    code = files.get(tab, "")
    first = scroll_to(code, mark, rows)
    lines = code_window(code, lang, first, rows, mark)
    pv = preview or ""
    return ('<div class="ws-win"><div class="ws-head"><span class="ws-name">Web Studio</span><span class="ws-proj"%s>%s</span>'
            '<span class="ws-btns"><span class="ws-btn"%s>Run</span><span class="ws-btn"%s>Download</span>'
            '<span class="ws-btn"%s>Copy a link</span><span class="ws-btn"%s>Start again</span></span></div>'
            '<div class="ws-body"><div class="ws-left"><div class="ws-tabs">'
            '%s</div><div class="ws-code"%s>%s</div></div><div class="ws-right"%s><div class="ws-addr">Preview</div>'
            '<div class="ws-page">%s</div></div></div></div>'
            % (ring("project", hi), esc(project), ring("run", hi), ring("download", hi), ring("share", hi),
               ring("reset", hi), tabs, ring("code", hi), lines, ring("preview", hi), pv))


def mini_page(inner, bg="#ffffff"):
    """A drawn page for the studio picture (not a live one)."""
    return '<div class="ws-mini" style="background:%s">%s</div>' % (bg, inner)


def mini_heading(text):
    return '<div class="ws-h1">%s</div>' % esc(text)
