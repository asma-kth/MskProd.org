"""MIT App Inventor, drawn: the Designer, the Blocks editor and the app on
a phone, for the Coding Club's mobile apps track.

A project's app is built up step by step, as a student builds it:

    app = App("TalkBack", Title="Talk Back")
    app.add("Label1", "Label", Text="Type something")
    pic = app.designer(drag="Label", props=["Text"])

Each picture is drawn from the app as it is at that moment, so later steps
see what earlier steps added. Blocks are written with the functions at the
end of this file (when, set_, get, call, text, num and the rest), named and
coloured as App Inventor names and colours them.
"""
import copy
import html
import random

from . import aimedia
from .ai_ref import REF
from .draw import esc, ring, figure, u

# App Inventor's own colours for each kind of block.
COLOURS = {
    "control": "#8F6F22", "logic": "#4E7F22", "math": "#3F71B5", "text": "#B32D5E", "lists": "#2A7AA3",
    "dict": "#2D1799", "colors": "#666666", "variables": "#A9481D", "procedures": "#7C5385",
    "event": "#8F6F22", "method": "#7C5385", "getter": "#2F7A55", "setter": "#266643",
}

BUILT_IN = [("Control", "control"), ("Logic", "logic"), ("Math", "math"), ("Text", "text"), ("Lists", "lists"),
            ("Dictionaries", "dict"), ("Colors", "colors"), ("Variables", "variables"), ("Procedures", "procedures")]

PALETTE = [
    ("User Interface", ["Button", "CheckBox", "DatePicker", "Image", "Label", "ListPicker", "ListView", "Notifier",
                        "PasswordTextBox", "Slider", "Spinner", "Switch", "TextBox", "TimePicker", "WebViewer"]),
    ("Layout", ["HorizontalArrangement", "HorizontalScrollArrangement", "TableArrangement", "VerticalArrangement",
                "VerticalScrollArrangement"]),
    ("Media", ["Camcorder", "Camera", "ImagePicker", "Player", "Sound", "SoundRecorder", "SpeechRecognizer",
               "TextToSpeech", "Translator", "VideoPlayer"]),
    ("Drawing and Animation", ["Ball", "Canvas", "ImageSprite"]),
    ("Maps", []), ("Sensors", ["AccelerometerSensor", "BarcodeScanner", "Barometer", "Clock", "GyroscopeSensor",
                               "LightSensor", "LocationSensor", "OrientationSensor", "Pedometer", "ProximitySensor"]),
    ("Social", []), ("Storage", ["CloudDB", "DataFile", "File", "Spreadsheet", "TinyDB", "TinyWebDB"]),
    ("Connectivity", []), ("LEGO® MINDSTORMS®", []), ("Experimental", []),
    ("Extension", []),
]
CATEGORY = {item: cat for cat, items in PALETTE for item in items}

VISIBLE = {"Button", "Label", "TextBox", "PasswordTextBox", "Image", "Canvas", "Ball", "ImageSprite", "Slider",
           "HorizontalArrangement", "VerticalArrangement", "CheckBox", "Switch", "ListView", "Spinner", "DatePicker"}

# The properties the Properties panel lists for each kind, in its order.
PROPS = {
    "Screen": ["AboutScreen", "AccentColor", "AlignHorizontal", "AlignVertical", "AppName", "BackgroundColor",
               "Icon", "PrimaryColor", "ScreenOrientation", "Sizing", "Theme", "Title", "TitleVisible"],
    "Button": ["BackgroundColor", "Enabled", "FontBold", "FontItalic", "FontSize", "FontTypeface", "Height",
               "Width", "Image", "Shape", "ShowFeedback", "Text", "TextAlignment", "TextColor", "Visible"],
    "Label": ["BackgroundColor", "FontBold", "FontItalic", "FontSize", "FontTypeface", "HTMLFormat", "HasMargins",
              "Height", "Width", "Text", "TextAlignment", "TextColor", "Visible"],
    "TextBox": ["BackgroundColor", "Enabled", "FontBold", "FontItalic", "FontSize", "FontTypeface", "Height",
                "Width", "Hint", "MultiLine", "NumbersOnly", "ReadOnly", "Text", "TextAlignment", "TextColor",
                "Visible"],
    "Canvas": ["BackgroundColor", "BackgroundImage", "FontSize", "Height", "Width", "LineWidth", "PaintColor",
               "TapThreshold", "TextAlignment", "Visible"],
    "Ball": ["Enabled", "Heading", "Interval", "OriginX", "OriginY", "PaintColor", "Radius", "Speed", "Visible",
             "X", "Y", "Z"],
    "Clock": ["TimerAlwaysFires", "TimerEnabled", "TimerInterval"],
    "TextToSpeech": ["Country", "Language", "Pitch", "SpeechRate"],
    "AccelerometerSensor": ["Enabled", "LegacyMode", "MinimumInterval", "Sensitivity"],
    "Sound": ["MinimumInterval", "Source"],
    "Slider": ["ColorLeft", "ColorRight", "Width", "MaxValue", "MinValue", "ThumbEnabled", "ThumbPosition",
               "Visible"],
    "HorizontalArrangement": ["AlignHorizontal", "AlignVertical", "BackgroundColor", "Height", "Width", "Image",
                              "Visible"],
    "VerticalArrangement": ["AlignHorizontal", "AlignVertical", "BackgroundColor", "Height", "Width", "Image",
                            "Visible"],
    "Image": ["AlternateText", "Clickable", "Height", "Width", "Picture", "RotationAngle", "ScalePictureToFit",
              "Visible"],
    "Notifier": ["BackgroundColor", "NotifierLength", "TextColor"],
    "ImageSprite": ["Enabled", "Heading", "Height", "Width", "Interval", "OriginX", "OriginY", "Picture", "Rotates",
                    "Speed", "Visible", "X", "Y", "Z"],
    "ListView": ["BackgroundColor", "DividerColor", "ElementsFromString", "FontSize", "Height", "Width", "HintText",
                 "SelectionColor", "ShowFilterBar", "TextColor", "Visible"],
    "Spinner": ["ElementsFromString", "FontSize", "Height", "Width", "Prompt", "Selection", "TextColor", "Visible"],
    "DatePicker": ["BackgroundColor", "Enabled", "FontBold", "FontItalic", "FontSize", "FontTypeface", "Height",
                   "Width", "Image", "Shape", "ShowFeedback", "Text", "TextAlignment", "TextColor", "Visible"],
    "TinyDB": ["Namespace"],
}
DEFAULTS = {
    "Button": {"Text": "Text for {name}", "FontSize": "14.0", "Width": "Automatic", "Height": "Automatic",
               "BackgroundColor": "Default", "TextColor": "Default", "Shape": "default", "Enabled": True,
               "Visible": True, "FontBold": False, "FontItalic": False, "ShowFeedback": True,
               "FontTypeface": "default", "TextAlignment": "center : 1", "Image": "None..."},
    "Label": {"Text": "Text for {name}", "FontSize": "14.0", "Width": "Automatic", "Height": "Automatic",
              "BackgroundColor": "None", "TextColor": "Default", "Visible": True, "FontBold": False,
              "FontItalic": False, "HasMargins": True, "HTMLFormat": False, "FontTypeface": "default",
              "TextAlignment": "left : 0"},
    "TextBox": {"Text": "", "Hint": "Hint for {name}", "FontSize": "14.0", "Width": "Automatic",
                "Height": "Automatic", "BackgroundColor": "Default", "TextColor": "Default", "Enabled": True,
                "Visible": True, "MultiLine": False, "NumbersOnly": False, "ReadOnly": False, "FontBold": False,
                "FontItalic": False, "FontTypeface": "default", "TextAlignment": "left : 0"},
    "Canvas": {"BackgroundColor": "White", "Width": "Automatic", "Height": "Automatic", "LineWidth": "2.0",
               "PaintColor": "Black", "FontSize": "14.0", "TapThreshold": "15", "Visible": True,
               "BackgroundImage": "None...", "TextAlignment": "center : 1"},
    "Ball": {"PaintColor": "Black", "Radius": "5", "Speed": "0.0", "Heading": "0", "Interval": "100", "X": "0",
             "Y": "0", "Z": "1.0", "Enabled": True, "Visible": True, "OriginX": "0.0", "OriginY": "0.0"},
    "Clock": {"TimerAlwaysFires": True, "TimerEnabled": True, "TimerInterval": "1000"},
    "TextToSpeech": {"Country": "", "Language": "", "Pitch": "1.0", "SpeechRate": "1.0"},
    "AccelerometerSensor": {"Enabled": True, "LegacyMode": False, "MinimumInterval": "400",
                            "Sensitivity": "moderate"},
    "Sound": {"MinimumInterval": "500", "Source": "None..."},
    "Slider": {"ColorLeft": "Orange", "ColorRight": "Gray", "Width": "Automatic", "MaxValue": "50.0",
               "MinValue": "10.0", "ThumbEnabled": True, "ThumbPosition": "30.0", "Visible": True},
    "HorizontalArrangement": {"AlignHorizontal": "Left : 1", "AlignVertical": "Top : 1",
                              "BackgroundColor": "Default", "Width": "Automatic", "Height": "Automatic",
                              "Image": "None...", "Visible": True},
    "VerticalArrangement": {"AlignHorizontal": "Left : 1", "AlignVertical": "Top : 1",
                            "BackgroundColor": "Default", "Width": "Automatic", "Height": "Automatic",
                            "Image": "None...", "Visible": True},
    "Image": {"AlternateText": "", "Clickable": False, "Width": "Automatic", "Height": "Automatic",
              "Picture": "None...", "RotationAngle": "0.0", "ScalePictureToFit": False, "Visible": True},
    "Notifier": {"BackgroundColor": "Dark Gray", "NotifierLength": "Long", "TextColor": "White"},
    "ImageSprite": {"Enabled": True, "Heading": "0", "Height": "Automatic", "Width": "Automatic", "Interval": "100",
                    "OriginX": "0.0", "OriginY": "0.0", "Picture": "None...", "Rotates": True, "Speed": "0.0",
                    "Visible": True, "X": "0", "Y": "0", "Z": "1.0"},
    "ListView": {"BackgroundColor": "Black", "DividerColor": "White", "ElementsFromString": "", "FontSize": "22.0",
                 "Height": "Automatic", "Width": "Automatic", "HintText": "Search list...",
                 "SelectionColor": "Light Gray", "ShowFilterBar": False, "TextColor": "White", "Visible": True},
    "Spinner": {"ElementsFromString": "", "FontSize": "14.0", "Height": "Automatic", "Width": "Automatic",
                "Prompt": "", "Selection": "", "TextColor": "Default", "Visible": True},
    "DatePicker": {"Text": "Text for {name}", "FontSize": "14.0", "Width": "Automatic", "Height": "Automatic",
                   "BackgroundColor": "Default", "TextColor": "Default", "Shape": "default", "Enabled": True,
                   "Visible": True, "FontBold": False, "FontItalic": False, "ShowFeedback": True,
                   "FontTypeface": "default", "TextAlignment": "center : 1", "Image": "None..."},
    "TinyDB": {"Namespace": "TinyDB1"},
    "Screen": {"AboutScreen": "", "AccentColor": "Default", "AlignHorizontal": "Left : 1",
               "AlignVertical": "Top : 1", "BackgroundColor": "Default", "Icon": "None...",
               "PrimaryColor": "Default", "ScreenOrientation": "Unspecified", "Sizing": "Responsive",
               "Theme": "Device Default", "TitleVisible": True},
}
# App Inventor's named colours, as its colour menus list them.
COLOUR_NAMES = {"None": None, "Default": None, "Black": "#000000", "Blue": "#1976D2", "Cyan": "#00BCD4",
                "Dark Gray": "#444444", "Gray": "#888888", "Green": "#2E7D32", "Light Gray": "#CCCCCC",
                "Magenta": "#C2185B", "Orange": "#FF9800", "Pink": "#FFAFAF", "Red": "#D32F2F",
                "White": "#FFFFFF", "Yellow": "#FFEB3B"}


class Comp(object):
    def __init__(self, name, kind, parent=None, **props):
        if kind not in DEFAULTS:
            raise SystemExit("App Inventor has no %s in this site's drawings" % kind)
        self.name = name
        self.kind = kind
        self.parent = parent
        self.props = {}
        for k, v in DEFAULTS[kind].items():
            self.props[k] = v.replace("{name}", name) if isinstance(v, str) else v
        for k, v in props.items():
            if k not in PROPS[kind]:
                raise SystemExit("%s has no property %s" % (kind, k))
            self.props[k] = v

    def get(self, key):
        return self.props.get(key)


class App(object):
    def __init__(self, name, **screen):
        self.name = name
        self.screen = Comp("Screen1", "Screen")
        self.screen.props["AppName"] = name
        self.screen.props["Title"] = "Screen1"
        for k, v in screen.items():
            self.screen.props[k] = v
        self.comps = []
        self.blocks = []
        self.changed = set()
        # files uploaded in the Designer's Media panel, from aimedia's folder for this project
        self.media = []
        self.media_project = None

    def upload(self, project, *names):
        known = aimedia.files(project)
        for n in names:
            if n not in known:
                raise SystemExit("%s: no media file %s for %s" % (self.name, n, project))
            if n not in self.media:
                self.media.append(n)
        self.media_project = project

    # building the app
    def add(self, name, kind, parent=None, before=None, **props):
        """A new component, at the end, or dragged in just above the one named before."""
        if any(c.name == name for c in self.comps):
            raise SystemExit("%s: two components called %s" % (self.name, name))
        c = Comp(name, kind, parent, **props)
        if before:
            self.comps.insert(self.comps.index(self.comp(before)), c)
        else:
            self.comps.append(c)
        return c

    def comp(self, name):
        if name == "Screen1":
            return self.screen
        for c in self.comps:
            if c.name == name:
                return c
        raise SystemExit("%s has no component %s" % (self.name, name))

    def set(self, name, **props):
        c = self.comp(name)
        for k, v in props.items():
            if k not in PROPS[c.kind]:
                raise SystemExit("%s has no property %s" % (c.kind, k))
            c.props[k] = v

    def rename(self, old, new):
        c = self.comp(old)
        c.name = new
        for other in self.comps:
            if other.parent == old:
                other.parent = new

    def add_blocks(self, *blocks, first=False):
        """Blocks dragged onto the workspace: at the end, or first at the top, as a new global usually is."""
        for b in blocks:
            _check(b, self)
        if first:
            self.blocks[0:0] = list(blocks)
        else:
            self.blocks.extend(blocks)
        return list(blocks)

    def replace_block(self, old, new):
        _check(new, self)
        self.blocks[self.blocks.index(old)] = new
        return new

    def snapshot(self):
        return copy.deepcopy(self)

    # pictures: each keeps the app as it is now
    def designer(self, caption="", label="", select=None, drag=None, props=(), hi=None, open_cat=None, focus=None):
        return Pic("designer", self.snapshot(), caption, label,
                   dict(select=select, drag=drag, props=list(props), hi=hi, open_cat=open_cat, focus=focus))

    def blocks_editor(self, caption="", label="", drawer=None, flyout=None, pick=None, new=(), hi=None, only=None):
        return Pic("blocks", self.snapshot(), caption, label,
                   dict(drawer=drawer, flyout=flyout, pick=pick, new=list(new), hi=hi,
                        only=None if only is None else [self.blocks.index(b) for b in only]))

    def phone(self, caption="", label="", state=None, tap=None, drawing=None, toast=None, speech=None,
              dialog=None):
        """dialog: (title, message, [buttons]) for a Notifier's dialog over the app."""
        return Pic("phone", self.snapshot(), caption, label,
                   dict(state=state or {}, tap=tap, drawing=drawing or [], toast=toast, speech=speech,
                        dialog=dialog))


class Pic(object):
    """A picture of the app, drawn when the page is built."""

    def __init__(self, kind, app, caption, label, opts):
        self.kind = kind
        self.app = app
        self.caption = caption
        self.label = label
        self.opts = opts

    def render(self):
        if self.kind == "designer":
            inner = designer_html(self.app, **self.opts)
            return figure("ai-designer", inner, self.caption, self.label or "The App Inventor Designer", 1000)
        if self.kind == "blocks":
            inner = blocks_html(self.app, **self.opts)
            return figure("ai-blocks", inner, self.caption, self.label or "The App Inventor Blocks editor", 1000)
        inner = phone_html(self.app, **self.opts)
        return figure("ai-phone", inner, self.caption, self.label or "The app running on a phone", 340)


# ------------------------------------------------------------- the phone

def _colour(value, fallback=None):
    if value in (None, "", "Default", "None"):
        return fallback
    if isinstance(value, str) and value.startswith("#"):
        return value
    if value in COLOUR_NAMES:
        return COLOUR_NAMES[value] or fallback
    raise SystemExit("App Inventor has no colour called %r" % value)


def _size(value, full):
    """A Width or Height: Automatic, Fill parent, a number of pixels or a percent."""
    if value in (None, "Automatic"):
        return None
    if value == "Fill parent":
        return "100%"
    v = str(value)
    if v.endswith("percent"):
        return v.replace(" percent", "%")
    if v.endswith("px"):
        v = v[:-2]
    return u(float(v))


def _src(app, name):
    """The address of an uploaded picture, or None when it is not one."""
    if name in (None, "", "None...") or name not in app.media:
        return None
    return aimedia.url(app.media_project, name)


def _px(value, natural):
    """A sprite's Width or Height in pixels: Automatic is the picture's own size."""
    if value in (None, "Automatic"):
        return natural
    return float(str(value).replace("px", ""))


def _view(c, app, state, tap, drawing):
    p = dict(c.props)
    p.update(state.get(c.name, {}))
    hit = ' data-hi=""' if tap == c.name else ""
    if p.get("Visible") is False:
        return ""
    w = _size(p.get("Width"), True)
    h = _size(p.get("Height"), False)
    sz = ("width:%s;" % w if w else "") + ("height:%s;" % h if h else "")
    fs = "font-size:%s;" % u(float(p.get("FontSize", "14.0")) * 1.05)
    bold = "font-weight:700;" if p.get("FontBold") else ""
    if c.kind == "Label":
        bg = _colour(p.get("BackgroundColor"))
        css = sz + fs + bold + "color:%s;" % _colour(p.get("TextColor"), "#000000")
        css += ("background:%s;" % bg) if bg else ""
        align = {"left : 0": "left", "center : 1": "center", "right : 2": "right"}.get(p.get("TextAlignment"), "left")
        css += "text-align:%s;" % align
        return '<div class="aiv aiv-label%s" style="%s"%s>%s</div>' % (
            " has-margin" if p.get("HasMargins", True) else "", css, hit, esc(p.get("Text", "")))
    if c.kind in ("Button", "DatePicker"):
        bg = _colour(p.get("BackgroundColor"), "#E0E0E0")
        fg = _colour(p.get("TextColor"), "#000000")
        shape = {"rounded": " is-rounded", "rectangular": " is-rect", "oval": " is-oval"}.get(p.get("Shape"), "")
        # a button given a height keeps its words in the middle, as on a phone
        shape += " has-height" if h else ""
        return '<div class="aiv aiv-button%s" style="%s%s%sbackground:%s;color:%s"%s>%s</div>' % (
            shape, sz, fs, bold, bg, fg, hit, esc(p.get("Text", "")))
    if c.kind in ("TextBox", "PasswordTextBox"):
        text = p.get("Text", "")
        inner = esc(text) if text else '<span class="aiv-hint">%s</span>' % esc(p.get("Hint", ""))
        return '<div class="aiv aiv-textbox" style="%s%s"%s>%s</div>' % (sz or "width:%s;" % u(160), fs, hit, inner)
    if c.kind == "Canvas":
        bg = _colour(p.get("BackgroundColor"), "#FFFFFF")
        kids = "".join(_view(k, app, state, None, []) for k in app.comps if k.parent == c.name)
        lines = "".join('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" stroke-linecap="round"/>'
                        % (d[0], d[1], d[2], d[3], d[4], d[5]) if len(d) == 6 else
                        '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % d[:4] for d in drawing)
        tall = "flex:1 1 auto;min-height:%s;" % u(120) if p.get("Height") == "Fill parent" else \
            "height:%s;flex:none;" % (h or u(300))
        src = _src(app, p.get("BackgroundImage"))
        back = '<img class="aiv-bgimg" src="%s" alt="">' % src if src else ""
        return ('<div class="aiv aiv-canvas" style="%s%sbackground:%s"%s>%s<svg viewBox="0 0 300 300" '
                'preserveAspectRatio="xMinYMin slice" aria-hidden="true">%s</svg>%s</div>'
                % (("width:%s;" % w) if w else "width:%s;" % u(160), tall, bg, hit, back, lines, kids))
    if c.kind == "ImageSprite":
        src = _src(app, p.get("Picture"))
        nat = aimedia.size(app.media_project, p.get("Picture")) if src else (32, 32)
        box = "left:%s;top:%s;width:%s;height:%s" % (u(float(p.get("X", 0))), u(float(p.get("Y", 0))),
                                                     u(_px(p.get("Width"), nat[0])), u(_px(p.get("Height"), nat[1])))
        if not src:
            return '<span class="aiv-sprite is-empty" style="%s"%s></span>' % (box, hit)
        return '<img class="aiv-sprite" src="%s" alt="" style="%s"%s>' % (src, box, hit)
    if c.kind == "ListView":
        items = p.get("Elements")
        if items is None:
            items = [x.strip() for x in p.get("ElementsFromString", "").split(",") if x.strip()]
        bg = _colour(p.get("BackgroundColor"), "#000000")
        fg = _colour(p.get("TextColor"), "#FFFFFF")
        line = _colour(p.get("DividerColor"), "#FFFFFF")
        filt = ('<div class="aiv-filter"><span class="aiv-hint">%s</span></div>' % esc(p.get("HintText", ""))
                if p.get("ShowFilterBar") else "")
        rows = "".join('<div class="aiv-li" style="border-color:%s">%s</div>' % (line, esc(t)) for t in items)
        tall = "flex:1 1 auto;min-height:%s;" % u(60) if p.get("Height") == "Fill parent" else sz
        return ('<div class="aiv aiv-list" style="%s%sbackground:%s;color:%s;font-size:%s"%s>%s%s</div>'
                % (("width:%s;" % w) if w else "", tall, bg, fg, u(float(p.get("FontSize", "22.0")) * 0.72),
                   hit, filt, rows))
    if c.kind == "Spinner":
        return ('<div class="aiv aiv-spinner" style="%s%s"%s><span>%s</span><i></i></div>'
                % (sz, fs, hit, esc(p.get("Selection", ""))))
    if c.kind == "Ball":
        r = float(p.get("Radius", "5"))
        return ('<span class="aiv-ball" style="left:%s;top:%s;width:%s;height:%s;background:%s"%s></span>'
                % (u(float(p.get("X", 0))), u(float(p.get("Y", 0))), u(2 * r), u(2 * r),
                   _colour(p.get("PaintColor"), "#000000"), hit))
    if c.kind == "Image":
        return '<div class="aiv aiv-image" style="%s"%s><i></i></div>' % (sz or "width:%s;height:%s;" % (u(64), u(64)), hit)
    if c.kind == "Slider":
        pos = (float(p.get("ThumbPosition", 30)) - float(p.get("MinValue", 10))) / \
              max(1.0, float(p.get("MaxValue", 50)) - float(p.get("MinValue", 10)))
        return ('<div class="aiv aiv-slider" style="%s"%s><i style="width:%s%%;background:%s"></i><em style="left:%s%%;'
                'background:%s"></em></div>' % (sz or "width:%s;" % u(160), hit, round(pos * 100),
                                                 _colour(p.get("ColorLeft"), "#FF9800"), round(pos * 100),
                                                 _colour(p.get("ColorLeft"), "#FF9800")))
    if c.kind in ("HorizontalArrangement", "VerticalArrangement"):
        kids = "".join(_view(k, app, state, tap, drawing) for k in app.comps if k.parent == c.name)
        bg = _colour(p.get("BackgroundColor"))
        align = {"Left : 1": "flex-start", "Center : 3": "center", "Right : 2": "flex-end"}.get(
            p.get("AlignHorizontal"), "flex-start")
        return '<div class="aiv aiv-%s" style="%s%sjustify-content:%s"%s>%s</div>' % (
            "row" if c.kind.startswith("H") else "col", sz, ("background:%s;" % bg) if bg else "", align, hit, kids)
    return ""


def screen_html(app, state=None, tap=None, drawing=None, designer=False):
    state = state or {}
    sp = dict(app.screen.props)
    sp.update(state.get("Screen1", {}))
    bg = _colour(sp.get("BackgroundColor"), "#FFFFFF")
    primary = _colour(sp.get("PrimaryColor"), "#3F51B5")
    align = {"Left : 1": "flex-start", "Center : 3": "center", "Right : 2": "flex-end"}.get(
        sp.get("AlignHorizontal"), "flex-start")
    valign = {"Top : 1": "flex-start", "Center : 2": "center", "Bottom : 3": "flex-end"}.get(
        sp.get("AlignVertical"), "flex-start")
    kids = "".join(_view(c, app, state, tap, drawing or []) for c in app.comps
                   if c.parent is None and c.kind in VISIBLE)
    title = ('<div class="aip-title" style="background:%s">%s</div>' % (primary, esc(sp.get("Title", "Screen1")))
             if sp.get("TitleVisible", True) else "")
    return ('<div class="aip-screen"><div class="aip-status" style="background:%s"><span>9:41</span><i></i></div>%s'
            '<div class="aip-body" style="background:%s;align-items:%s;justify-content:%s">%s</div></div>'
            % (primary, title, bg, align, valign, kids))


def phone_html(app, state=None, tap=None, drawing=None, toast=None, speech=None, dialog=None):
    extra = ""
    if toast:
        extra += '<div class="aip-toast">%s</div>' % esc(toast)
    if speech:
        extra += '<div class="aip-speech"><i></i>%s</div>' % esc(speech)
    if dialog:
        title, message, buttons = dialog
        extra += ('<div class="aip-dim"></div><div class="aip-dialog"><b>%s</b><p>%s</p><div class="aip-dbtns">%s'
                  '</div></div>' % (esc(title), esc(message), "".join(
                      '<span%s>%s</span>' % (' data-hi=""' if tap == "dialog-" + b else "", esc(b)) for b in buttons)))
    return '<div class="aip-phone"><div class="aip-notch"></div>%s%s</div>' % (
        screen_html(app, state, tap, drawing), extra)


# ------------------------------------------------------------ the Designer

def _value(v):
    if v is True:
        return '<span class="aid-check is-on"></span>'
    if v is False:
        return '<span class="aid-check"></span>'
    s = str(v)
    if s in COLOUR_NAMES or (s.startswith("#") and len(s) == 7):
        sw = COLOUR_NAMES.get(s) if s in COLOUR_NAMES else s
        return '<span class="aid-colour"><i style="background:%s"></i>%s</span>' % (sw or "transparent", esc(s))
    return '<span class="aid-box">%s</span>' % (esc(s) if s else "&#8203;")


def designer_html(app, select=None, drag=None, props=(), hi=None, open_cat=None, focus=None):
    comps = app.comps
    sel = app.comp(select) if select else (comps[-1] if comps else app.screen)
    cat = open_cat or (CATEGORY.get(drag) if drag else None) or (CATEGORY.get(sel.kind) if sel.kind != "Screen"
                                                                   else "User Interface")
    pal = []
    for name, items in PALETTE:
        is_open = name == cat
        pal.append('<div class="aid-cat%s">%s</div>' % (" is-open" if is_open else "", esc(name)))
        if is_open:
            for item in items:
                pal.append('<div class="aid-item"%s><i class="aid-ico ico-%s"></i>%s<b>?</b></div>'
                           % (ring("palette-" + item, hi) or (' data-hi=""' if item == drag and not hi else ""),
                              item.lower(), item))
    tree = ['<div class="aid-node is-root%s"%s><i class="aid-ico ico-screen"></i>Screen1</div>'
            % (" is-sel" if sel is app.screen else "", ring("comp-Screen1", hi))]

    def walk(parent, depth):
        for c in comps:
            if c.parent == parent:
                tree.append('<div class="aid-node%s" style="padding-left:%s"%s><i class="aid-ico ico-%s"></i>%s</div>'
                            % (" is-sel" if c is sel else "", u(14 + 16 * depth), ring("comp-" + c.name, hi),
                               c.kind.lower(), esc(c.name)))
                walk(c.name, depth + 1)
    walk(None, 1)
    rows = []
    for key in PROPS[sel.kind]:
        if key not in sel.props:
            continue
        mark = ' data-hi=""' if key in props and not hi else ring("prop-" + key, hi)
        rows.append('<div class="aid-prop%s"%s><span>%s</span>%s</div>'
                    % (" is-changed" if key in props else "", mark, key, _value(sel.props[key])))
    nonvis = [c for c in comps if c.kind not in VISIBLE]
    nv = ""
    if nonvis:
        nv = '<div class="aid-nonvis">Non-visible components<div>%s</div></div>' % "".join(
            '<span><i class="aid-ico ico-%s"></i>%s</span>' % (c.kind.lower(), esc(c.name)) for c in nonvis)
    arrow = ""
    if drag and not hi:
        arrow = '<span class="aid-arrow" aria-hidden="true"></span>'
    media = ""
    if app.media or hi == "upload":
        media = ('<div class="aid-media"><div class="aid-h">Media</div><div class="aid-files">%s</div>'
                 '<span class="aid-upload"%s>Upload File ...</span></div>'
                 % ("".join('<span>%s</span>' % esc(n) for n in app.media), ring("upload", hi)))
    return ('<div class="ai-win%s">%s<div class="aid-grid"><div class="aid-pane aid-palette"%s><div class="aid-h">Palette</div>'
            '<div class="aid-search">Search Components...</div>%s</div><div class="aid-pane aid-viewer"%s><div class="aid-h">'
            'Viewer</div><div class="aid-viewopts"><span class="aid-check"></span>Display hidden components in Viewer</div>'
            '<div class="aid-phone"%s>%s</div>%s%s</div><div class="aid-pane aid-comps"%s><div class="aid-h">Components</div>'
            '<div class="aid-tree">%s</div><div class="aid-btns"><span>Rename</span><span>Delete</span></div>%s</div>'
            '<div class="aid-pane aid-props"%s><div class="aid-h">Properties</div><div class="aid-pname">%s <small>(%s)</small>'
            '</div>%s</div></div></div>'
            % (" focus-" + focus if focus else "", _top(app, "designer", hi), ring("pane-palette", hi), "".join(pal),
               ring("pane-viewer", hi), ring("viewer", hi), screen_html(app, designer=True), nv, arrow,
               ring("pane-comps", hi), "".join(tree), media, ring("pane-props", hi), esc(sel.name), sel.kind,
               "".join(rows)))


def _top(app, mode, hi):
    return ('<div class="ai-top"><span class="ai-brand"><i></i>App Inventor</span><span class="ai-menu"><span%s>Projects'
            '</span><span%s>Connect</span><span%s>Build</span><span>Settings</span><span>Help</span></span>'
            '<span class="ai-right"><span>My Projects</span><span>Guide</span></span></div><div class="ai-bar">'
            '<span class="ai-proj">%s</span><span class="ai-screen">Screen1</span><span class="ai-mode"><span class="%s"%s>'
            'Designer</span><span class="%s"%s>Blocks</span></span></div>'
            % (ring("menu-projects", hi), ring("menu-connect", hi), ring("menu-build", hi), esc(app.name),
               "is-on" if mode == "designer" else "", ring("designer", hi), "is-on" if mode == "blocks" else "",
               ring("blocks", hi)))


# ------------------------------------------------------------- the blocks

def when(comp, event, *body, params=()):
    return {"t": "event", "comp": comp, "event": event, "params": list(params), "body": list(body)}


def set_(comp, prop, value):
    return {"t": "set", "comp": comp, "prop": prop, "value": value}


def get(comp, prop):
    return {"t": "get", "comp": comp, "prop": prop}


def call(comp, method, *args):
    """A method call: args are (socket name, block) pairs."""
    return {"t": "call", "comp": comp, "method": method, "args": list(args)}


def callv(comp, method, *args):
    return {"t": "callv", "comp": comp, "method": method, "args": list(args)}


def text(s):
    return {"t": "text", "v": s}


def num(n):
    return {"t": "num", "v": n}


def boolean(v):
    return {"t": "bool", "v": v}


def join(*parts):
    return {"t": "join", "parts": list(parts)}


def rand_int(a, b):
    return {"t": "randint", "a": a, "b": b}


def rand_item(lst):
    return {"t": "randitem", "list": lst}


def make_list(*items):
    return {"t": "list", "items": list(items)}


def select_item(lst, index):
    return {"t": "select", "list": lst, "index": index}


def length(lst):
    return {"t": "length", "list": lst}


def global_(name, value):
    return {"t": "global", "name": name, "value": value}


def getg(name):
    return {"t": "getv", "name": "global " + name}


def getp(name):
    return {"t": "getv", "name": name}


def setg(name, value):
    return {"t": "setv", "name": "global " + name, "value": value}


def if_(cond, then, else_=None):
    return {"t": "if", "cond": cond, "then": list(then), "else": list(else_) if else_ is not None else None}


def compare(a, op, b):
    return {"t": "compare", "a": a, "op": op, "b": b}


def text_compare(a, op, b):
    return {"t": "tcompare", "a": a, "op": op, "b": b}


def add(a, b):
    return {"t": "math", "op": "+", "a": a, "b": b}


def colour(name):
    return {"t": "colour", "v": name}


def comp(name):
    """A component itself, the last block in its drawer."""
    return {"t": "comp", "comp": name}


def lcompare(a, op, b):
    """Logic's = and \u2260, which compare anything, components too."""
    return {"t": "lcompare", "a": a, "op": op, "b": b}


def and_(a, b):
    return {"t": "logic2", "op": "and", "a": a, "b": b}


def or_(a, b):
    return {"t": "logic2", "op": "or", "a": a, "b": b}


def not_(a):
    return {"t": "not", "a": a}


def sub(a, b):
    return {"t": "math", "op": "-", "a": a, "b": b}


def mul(a, b):
    return {"t": "math", "op": "\u00d7", "a": a, "b": b}


def div(a, b):
    return {"t": "math", "op": "/", "a": a, "b": b}


def minmax(fn, a, b):
    """Math's min or max of two numbers."""
    return {"t": "minmax", "fn": fn, "a": a, "b": b}


def rand_frac():
    return {"t": "randfrac"}


def round_(a, fn="round"):
    """Math's round block, or its ceiling or floor."""
    return {"t": "round", "a": a, "fn": fn}


def fmt_decimal(number, places):
    """Math's format as decimal: a number rounded to so many decimal places."""
    return {"t": "fmtdec", "number": number, "places": places}


def make_colour(lst):
    """Colors' make color, from a list of red, green and blue, each 0 to 255."""
    return {"t": "makecolour", "list": lst}


def is_empty(a):
    return {"t": "isempty", "a": a}


def trim(a):
    return {"t": "trim", "a": a}


def empty_list():
    return {"t": "emptylist"}


def add_items(lst, *items):
    return {"t": "additems", "list": lst, "items": list(items)}


def insert_item(lst, index, item):
    return {"t": "insertitem", "list": lst, "index": index, "item": item}


def remove_item(lst, index):
    return {"t": "removeitem", "list": lst, "index": index}


def is_list_empty(lst):
    return {"t": "islistempty", "list": lst}


def for_each(var, lst, *body):
    return {"t": "foreach", "var": var, "list": lst, "body": list(body)}


def while_(cond, *body):
    return {"t": "while", "cond": cond, "body": list(body)}


def local_(name, value, *body):
    """initialize local name to value in: body, a stack of blocks that can use it."""
    return {"t": "local", "name": name, "value": value, "body": list(body)}


def setv(name, value):
    """set a local variable or an event's parameter."""
    return {"t": "setv", "name": name, "value": value}


def ifs(*branches, else_=None):
    """if, else if, ..., else: branches are (test, [blocks]) pairs."""
    return {"t": "ifs", "branches": [(c, list(t)) for c, t in branches],
            "else": list(else_) if else_ is not None else None}


def proc(name, *body):
    return {"t": "proc", "name": name, "body": list(body)}


def callp(name):
    return {"t": "callp", "name": name}


def _check(b, app):
    """A block may only name components the app has, and only events,
    methods and properties App Inventor gives that kind of component, with
    its own names for their parameters."""
    if isinstance(b, dict):
        if "comp" in b:
            c = app.comp(b["comp"])
            t = b["t"]
            if t != "comp":
                ref = REF.get(c.kind)
                if ref is None:
                    raise SystemExit("%s: no reference for %s" % (app.name, c.kind))
                where = "%s: %s.%s" % (app.name, c.name, b.get("event") or b.get("method") or b.get("prop"))
                if t == "event":
                    want = ref["events"].get(b["event"])
                    if want is None or list(b["params"]) != want:
                        raise SystemExit("%s: App Inventor's event is %s(%s)" % (where, b["event"], want))
                elif t in ("call", "callv"):
                    want = ref["methods"].get(b["method"])
                    if want is None or [k for k, v in b["args"]] != want:
                        raise SystemExit("%s: App Inventor's method is %s(%s)" % (where, b["method"], want))
                else:
                    flags = ref["props"].get(b["prop"])
                    if flags is None or "do" in flags.split() or \
                            ("wo" if t == "get" else "ro") in flags.split():
                        raise SystemExit("%s: App Inventor has no block to %s it" % (where, t))
        for v in b.values():
            _check(v, app)
    elif isinstance(b, (list, tuple)):
        for v in b:
            _check(v, app)


def _dd(name):
    return '<span class="aib-dd">%s</span>' % esc(name)


def _sock(v):
    return '<span class="aib-sock">%s</span>' % _block(v) if v is not None else '<span class="aib-sock is-empty"></span>'


def _stack(blocks):
    return "".join(_block(b) for b in blocks) or '<span class="aib-hole"></span>'


def _block(b, new=False):
    t = b["t"]
    glow = " is-new" if new else ""
    if t == "event":
        params = ""
        if b["params"]:
            params = '<div class="aib-params">%s</div>' % "".join('<span class="aib-param">%s</span>' % esc(p)
                                                                 for p in b["params"])
        return ('<div class="aib aib-c c-event%s"><div class="aib-head">when %s<b>.%s</b></div>%s<div class="aib-do">'
                '<span class="aib-lab">do</span><div class="aib-stack">%s</div></div><div class="aib-foot"></div></div>'
                % (glow, _dd(b["comp"]), esc(b["event"]), params, _stack(b["body"])))
    if t == "proc":
        return ('<div class="aib aib-c c-procedures%s"><div class="aib-head">to <b>%s</b></div><div class="aib-do">'
                '<span class="aib-lab">do</span><div class="aib-stack">%s</div></div><div class="aib-foot"></div></div>'
                % (glow, esc(b["name"]), _stack(b["body"])))
    if t == "global":
        return ('<div class="aib aib-s c-variables%s">initialize global <b class="aib-name">%s</b> to %s</div>'
                % (glow, esc(b["name"]), _sock(b["value"])))
    if t == "set":
        return ('<div class="aib aib-s c-setter%s">set %s<b>.%s</b> to %s</div>'
                % (glow, _dd(b["comp"]), esc(b["prop"]), _sock(b["value"])))
    if t == "setv":
        return '<div class="aib aib-s c-variables%s">set %s to %s</div>' % (glow, _dd(b["name"]), _sock(b["value"]))
    if t == "call":
        args = "".join('<span class="aib-arg"><em>%s</em>%s</span>' % (esc(k), _sock(v)) for k, v in b["args"])
        return ('<div class="aib aib-s c-method%s"><span class="aib-callhead">call %s<b>.%s</b></span>%s</div>'
                % (glow, _dd(b["comp"]), esc(b["method"]), args))
    if t == "callp":
        return '<div class="aib aib-s c-procedures%s">call <b>%s</b></div>' % (glow, esc(b["name"]))
    if t == "ifs":
        out = '<div class="aib aib-c c-control%s">' % glow
        for i, (cond, then) in enumerate(b["branches"]):
            out += ('<div class="aib-head">%s %s</div><div class="aib-do"><span class="aib-lab">then</span><div '
                    'class="aib-stack">%s</div></div>' % ("if" if i == 0 else "else if", _sock(cond), _stack(then)))
        if b["else"] is not None:
            out += ('<div class="aib-do"><span class="aib-lab">else</span><div class="aib-stack">%s</div></div>'
                    % _stack(b["else"]))
        return out + '<div class="aib-foot"></div></div>'
    if t == "foreach":
        return ('<div class="aib aib-c c-control%s"><div class="aib-head">for each <b class="aib-name">%s</b> in list %s'
                '</div><div class="aib-do"><span class="aib-lab">do</span><div class="aib-stack">%s</div></div>'
                '<div class="aib-foot"></div></div>' % (glow, esc(b["var"]), _sock(b["list"]), _stack(b["body"])))
    if t == "while":
        return ('<div class="aib aib-c c-control%s"><div class="aib-head">while test %s</div><div class="aib-do">'
                '<span class="aib-lab">do</span><div class="aib-stack">%s</div></div><div class="aib-foot"></div></div>'
                % (glow, _sock(b["cond"]), _stack(b["body"])))
    if t == "local":
        return ('<div class="aib aib-c c-variables%s"><div class="aib-head">initialize local <b class="aib-name">%s</b> to '
                '%s</div><div class="aib-do"><span class="aib-lab">in</span><div class="aib-stack">%s</div></div>'
                '<div class="aib-foot"></div></div>' % (glow, esc(b["name"]), _sock(b["value"]), _stack(b["body"])))
    if t == "additems":
        return ('<div class="aib aib-s c-lists%s">add items to list <span class="aib-arg"><em>list</em>%s</span>%s</div>'
                % (glow, _sock(b["list"]), "".join('<span class="aib-arg"><em>item</em>%s</span>' % _sock(i)
                                                    for i in b["items"])))
    if t == "insertitem":
        return ('<div class="aib aib-s c-lists%s">insert list item <span class="aib-arg"><em>list</em>%s</span><span '
                'class="aib-arg"><em>index</em>%s</span><span class="aib-arg"><em>item</em>%s</span></div>'
                % (glow, _sock(b["list"]), _sock(b["index"]), _sock(b["item"])))
    if t == "removeitem":
        return ('<div class="aib aib-s c-lists%s">remove list item <span class="aib-arg"><em>list</em>%s</span><span '
                'class="aib-arg"><em>index</em>%s</span></div>' % (glow, _sock(b["list"]), _sock(b["index"])))
    if t == "if":
        out = ('<div class="aib aib-c c-control%s"><div class="aib-head">if %s</div><div class="aib-do"><span '
               'class="aib-lab">then</span><div class="aib-stack">%s</div></div>'
               % (glow, _sock(b["cond"]), _stack(b["then"])))
        if b["else"] is not None:
            out += ('<div class="aib-do"><span class="aib-lab">else</span><div class="aib-stack">%s</div></div>'
                    % _stack(b["else"]))
        return out + '<div class="aib-foot"></div></div>'
    # values
    if t == "get":
        return '<span class="aib aib-v c-getter">%s<b>.%s</b></span>' % (_dd(b["comp"]), esc(b["prop"]))
    if t == "getv":
        return '<span class="aib aib-v c-variables">get %s</span>' % _dd(b["name"])
    if t == "text":
        return '<span class="aib aib-v c-text">“ <span class="aib-field">%s</span> ”</span>' % (
            esc(b["v"]) or "&#8203;")
    if t == "num":
        return '<span class="aib aib-v c-math"><span class="aib-field">%s</span></span>' % esc(b["v"])
    if t == "bool":
        return '<span class="aib aib-v c-logic">%s</span>' % _dd("true" if b["v"] else "false")
    if t == "join":
        return '<span class="aib aib-v c-text aib-tall"><span>join</span><span class="aib-socks">%s</span></span>' % \
            "".join(_sock(p) for p in b["parts"])
    if t == "randint":
        return '<span class="aib aib-v c-math">random integer from %s to %s</span>' % (_sock(b["a"]), _sock(b["b"]))
    if t == "randitem":
        return '<span class="aib aib-v c-lists">pick a random item list %s</span>' % _sock(b["list"])
    if t == "list":
        return ('<span class="aib aib-v c-lists aib-tall"><span>make a list</span><span class="aib-socks">%s</span></span>'
                % "".join(_sock(p) for p in b["items"]))
    if t == "select":
        return ('<span class="aib aib-v c-lists aib-tall"><span>select list item</span><span class="aib-socks">'
                '<span class="aib-arg"><em>list</em>%s</span><span class="aib-arg"><em>index</em>%s</span></span></span>'
                % (_sock(b["list"]), _sock(b["index"])))
    if t == "length":
        return '<span class="aib aib-v c-lists">length of list list %s</span>' % _sock(b["list"])
    if t == "compare":
        return '<span class="aib aib-v c-math">%s %s %s</span>' % (_sock(b["a"]), _dd(b["op"]), _sock(b["b"]))
    if t == "tcompare":
        return '<span class="aib aib-v c-text">compare texts %s %s %s</span>' % (_sock(b["a"]), _dd(b["op"]),
                                                                               _sock(b["b"]))
    if t == "math":
        return '<span class="aib aib-v c-math">%s %s %s</span>' % (_sock(b["a"]), esc(b["op"]), _sock(b["b"]))
    if t == "colour":
        return '<span class="aib aib-v c-colors"><i class="aib-swatch" style="background:%s"></i></span>' % (
            _colour(b["v"], "#000000"))
    if t == "comp":
        return '<span class="aib aib-v c-getter">%s</span>' % esc(b["comp"])
    if t == "lcompare":
        return '<span class="aib aib-v c-logic">%s %s %s</span>' % (_sock(b["a"]), _dd(b["op"]), _sock(b["b"]))
    if t == "logic2":
        return '<span class="aib aib-v c-logic">%s %s %s</span>' % (_sock(b["a"]), _dd(b["op"]), _sock(b["b"]))
    if t == "not":
        return '<span class="aib aib-v c-logic">not %s</span>' % _sock(b["a"])
    if t == "minmax":
        return '<span class="aib aib-v c-math">%s %s %s</span>' % (_dd(b["fn"]), _sock(b["a"]), _sock(b["b"]))
    if t == "randfrac":
        return '<span class="aib aib-v c-math">random fraction</span>'
    if t == "round":
        return '<span class="aib aib-v c-math">%s %s</span>' % (_dd(b.get("fn", "round")), _sock(b["a"]))
    if t == "fmtdec":
        return ('<span class="aib aib-v c-math aib-tall"><span>format as decimal</span><span class="aib-socks">'
                '<span class="aib-arg"><em>number</em>%s</span><span class="aib-arg"><em>places</em>%s</span></span>'
                '</span>' % (_sock(b["number"]), _sock(b["places"])))
    if t == "makecolour":
        return '<span class="aib aib-v c-colors">make color %s</span>' % _sock(b["list"])
    if t == "isempty":
        return '<span class="aib aib-v c-text">is empty %s</span>' % _sock(b["a"])
    if t == "trim":
        return '<span class="aib aib-v c-text">trim %s</span>' % _sock(b["a"])
    if t == "emptylist":
        return '<span class="aib aib-v c-lists">create empty list</span>'
    if t == "islistempty":
        return '<span class="aib aib-v c-lists">is list empty? list %s</span>' % _sock(b["list"])
    if t == "callv":
        args = "".join('<span class="aib-arg"><em>%s</em>%s</span>' % (esc(k), _sock(v)) for k, v in b["args"])
        return '<span class="aib aib-v c-method aib-tall">call %s<b>.%s</b>%s</span>' % (
            _dd(b["comp"]), esc(b["method"]), args)
    raise SystemExit("unknown block %r" % t)


def blocks_html(app, drawer=None, flyout=None, pick=None, new=(), hi=None, only=None):
    built = "".join('<div class="aik-item"%s><i style="background:%s"></i>%s</div>'
                    % (ring("drawer-" + n, hi) or (' data-hi=""' if drawer == n and not hi else ""), COLOURS[k], n)
                    for n, k in BUILT_IN)
    comps = "".join('<div class="aik-item is-comp"%s><i class="aid-ico ico-%s"></i>%s</div>'
                    % (ring("drawer-" + c.name, hi) or (' data-hi=""' if drawer == c.name and not hi else ""),
                       c.kind.lower(), esc(c.name)) for c in app.comps)
    fly = ""
    if flyout:
        items = []
        for i, b in enumerate(flyout):
            mark = ""
            if pick is not None and i == pick:
                mark = ring("pick", hi) if hi else ' data-hi=""'
            items.append('<div class="aik-fly-item"%s>%s</div>' % (mark, _block(b)))
        fly = '<div class="aik-fly">%s</div>' % "".join(items)
    new_ids = [id(b) for b in new]
    work = []
    for i, b in enumerate(app.blocks):
        if only is not None and i not in only:
            continue
        is_new = any(b == n for n in new)
        work.append('<div class="aik-top">%s</div>' % _block(b, is_new))
    return ('<div class="ai-win">%s<div class="aik-grid"><div class="aik-pane"><div class="aid-h">Blocks</div><div class='
            '"aik-tree"><div class="aik-group">Built-in</div>%s<div class="aik-group">Screen1</div>%s<div class="aik-item">'
            '<i class="aid-ico ico-any"></i>Any component</div></div><div class="aid-btns"><span>Rename</span><span>'
            'Delete</span></div></div><div class="aik-work"%s>%s<div class="aik-blocks">%s</div><span class="aik-bin">'
            '</span><span class="aik-warn">Show Warnings</span></div></div></div>'
            % (_top(app, "blocks", hi), built, comps, ring("workspace", hi), fly, "".join(work)))


# ------------------------------------------------------------ other screens

def projects_menu(hi="start"):
    """The Projects menu, with Start new project ringed."""
    items = ["My projects", "Start new project", "Import project (.aia) from my computer",
             "Import project (.aia) from a repository", "Delete Project", "Move To Trash", "Save project",
             "Save project as...", "Checkpoint", "Export selected project (.aia) to my computer"]
    rows = "".join('<span%s>%s</span>' % (' data-hi=""' if (hi == "start" and i == 1) or (hi == "export" and i == 9)
                                          or (hi == "save" and i == 6) else "", esc(t)) for i, t in enumerate(items))
    return ('<div class="ai-win ai-small"><div class="ai-top"><span class="ai-brand"><i></i>App Inventor</span>'
            '<span class="ai-menu"><span class="is-open">Projects</span><span>Connect</span><span>Build</span>'
            '<span>Settings</span><span>Help</span></span></div><div class="ai-drop">%s</div><div class="ai-empty">'
            '</div></div>' % rows)


def new_project_dialog(name):
    return ('<div class="ai-win ai-small"><div class="ai-top"><span class="ai-brand"><i></i>App Inventor</span>'
            '<span class="ai-menu"><span>Projects</span><span>Connect</span><span>Build</span><span>Settings</span>'
            '<span>Help</span></span></div><div class="ai-empty"><div class="ai-dialog"><b>Create new App Inventor '
            'project</b><label>Project name:</label><span class="ai-input" data-hi="1">%s</span><span class="ai-dbtns">'
            '<span>Cancel</span><span class="is-ok" data-hi="2">OK</span></span></div></div></div>' % esc(name))


def connect_menu():
    items = ["AI Companion", "Emulator", "USB", "Refresh Companion Screen", "Reset Connection", "Hard Reset"]
    rows = "".join('<span%s>%s</span>' % (' data-hi=""' if i == 0 else "", t) for i, t in enumerate(items))
    return ('<div class="ai-win ai-small"><div class="ai-top"><span class="ai-brand"><i></i>App Inventor</span>'
            '<span class="ai-menu"><span>Projects</span><span class="is-open">Connect</span><span>Build</span>'
            '<span>Settings</span><span>Help</span></span></div><div class="ai-drop is-connect">%s</div>'
            '<div class="ai-empty"></div></div>' % rows)


def _qr(seed):
    rnd = random.Random(seed)
    cells = []
    n = 21
    for y in range(n):
        for x in range(n):
            finder = any(x0 <= x < x0 + 7 and y0 <= y < y0 + 7 for x0, y0 in ((0, 0), (14, 0), (0, 14)))
            if finder:
                fx = x if x < 7 else x - 14
                fy = y if y < 7 else y - 14
                on = fx in (0, 6) or fy in (0, 6) or (2 <= fx <= 4 and 2 <= fy <= 4)
            else:
                on = rnd.random() < 0.48
            if on:
                cells.append('<rect x="%d" y="%d" width="1" height="1"/>' % (x, y))
    return '<svg class="ai-qr" viewBox="-1 -1 23 23" aria-hidden="true"><rect x="-1" y="-1" width="23" height="23" ' \
           'fill="#fff"/><g fill="#111">%s</g></svg>' % "".join(cells)


def connect_dialog(code="gdmrfa"):
    return ('<div class="ai-win ai-small"><div class="ai-top"><span class="ai-brand"><i></i>App Inventor</span>'
            '<span class="ai-menu"><span>Projects</span><span>Connect</span><span>Build</span><span>Settings</span>'
            '<span>Help</span></span></div><div class="ai-empty"><div class="ai-dialog is-qr"><b>Connect to Companion'
            '</b><span class="ai-qrrow">%s<span>Launch the MIT AI2 Companion on your device and then scan the barcode '
            'or type in the code to connect for live testing of your app.<br>Your code is: <strong>%s</strong>'
            '</span></span><span class="ai-dbtns"><span>Cancel</span></span></div></div></div>' % (_qr(code), code))


def companion(code=""):
    """The MIT AI2 Companion app on the phone."""
    return ('<div class="aip-phone"><div class="aip-notch"></div><div class="aip-screen"><div class="aip-status" '
            'style="background:#3b6416"><span>9:41</span><i></i></div><div class="aip-title" style="background:#4a7a1e">'
            'MIT AI2 Companion</div><div class="aip-body aic-body"><span class="aic-logo"></span><span class="aic-box">%s'
            '</span><span class="aic-btn is-orange" data-hi="1">connect with code</span><span class="aic-or">or'
            '</span><span class="aic-btn is-blue" data-hi="2">scan QR code</span></div></div></div>'
            % (esc(code) if code else '<span class="aiv-hint">Six Character Code</span>'))


def screen_pic(kind, caption, label, **kw):
    """One of the other App Inventor screens, as a figure."""
    if kind == "projects":
        return figure("ai-small", projects_menu(**kw), caption, label, 640)
    if kind == "new":
        return figure("ai-small", new_project_dialog(**kw), caption, label, 640)
    if kind == "connect":
        return figure("ai-small", connect_menu(), caption, label, 640)
    if kind == "qr":
        return figure("ai-small", connect_dialog(**kw), caption, label, 640)
    if kind == "companion":
        return figure("ai-phone", companion(**kw), caption, label, 340)
    raise SystemExit("unknown App Inventor screen %r" % kind)
