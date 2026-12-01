"""Web pages in the Coding Club: colouring their code, and putting a page's
three files together so it can be shown, live, on a project page.

A project's page is three files, as it would be in a folder on a computer:
index.html links style.css and script.js by name. To show the page, those
two links are replaced with the files themselves, which is also what the Web
Studio does.
"""
import html
import re
from html.parser import HTMLParser

from mskbuild.markup import _slot

FILES = ("index.html", "style.css", "script.js")
LANG = {"index.html": "html", "style.css": "css", "script.js": "js"}

JS_KW = ("break case catch class const continue default do else export false finally for function if import in "
         "instanceof let new null of return switch this throw true try typeof undefined var while").split()


def _span(cls, text):
    return '<span class="tok-%s">%s</span>' % (cls, html.escape(text, quote=False))


def _hl_html(line):
    out, i, n, in_tag = [], 0, len(line), False
    while i < n:
        if line.startswith("<!--", i):
            j = line.find("-->", i)
            j = n if j < 0 else j + 3
            out.append(_span("com", line[i:j]))
            i = j
            continue
        if not in_tag and line[i] == "<":
            m = re.match(r"</?[a-zA-Z][\w-]*|<!doctype|<!DOCTYPE", line[i:])
            if m:
                out.append(_span("kw", m.group(0)))
                i += len(m.group(0))
                in_tag = True
                continue
        if in_tag:
            if line.startswith("/>", i) or line[i] == ">":
                t = "/>" if line.startswith("/>", i) else ">"
                out.append(_span("kw", t))
                i += len(t)
                in_tag = False
                continue
            if line[i] in "\"'":
                j = line.find(line[i], i + 1)
                j = n if j < 0 else j + 1
                out.append(_span("str", line[i:j]))
                i = j
                continue
            m = re.match(r"[a-zA-Z_:][\w:.-]*", line[i:])
            if m:
                out.append(_span("fn", m.group(0)))
                i += len(m.group(0))
                continue
        out.append(html.escape(line[i], quote=False))
        i += 1
    return "".join(out)


def _hl_css(line):
    tokens = []

    def stash(cls, text):
        tokens.append('<span class="tok-%s">%s</span>' % (cls, text))
        return _slot(len(tokens) - 1)

    out = html.escape(line, quote=False)
    out = re.sub(r"(/\*.*?\*/)", lambda m: stash("com", m.group(1)), out)
    if "{" in out:
        sel, _, rest = out.partition("{")
        out = (stash("kw", sel) if sel.strip() else sel) + "{" + rest
    out = re.sub(r'("[^"]*"|\'[^\']*\')', lambda m: stash("str", m.group(1)), out)
    out = re.sub(r"([a-zA-Z-]+)(\s*:)", lambda m: stash("fn", m.group(1)) + m.group(2), out)
    out = re.sub(r"(#[0-9a-fA-F]{3,8}\b|(?<![\w-])\d+\.?\d*(?:px|em|rem|%|s|ms|deg|vh|vw|fr)?(?![\w-]))",
                 lambda m: stash("num", m.group(1)), out)
    for i in range(len(tokens) - 1, -1, -1):
        out = out.replace(_slot(i), tokens[i])
    return out


def _hl_js(line):
    esc = html.escape(line, quote=False)
    tokens = []

    def stash(cls, text):
        tokens.append('<span class="tok-%s">%s</span>' % (cls, text))
        return _slot(len(tokens) - 1)

    esc = re.sub(r"(//[^\n]*)$", lambda m: stash("com", m.group(1)), esc)
    esc = re.sub(r'(&quot;.*?&quot;|"[^"]*"|\'[^\']*\'|`[^`]*`)', lambda m: stash("str", m.group(1)), esc)
    esc = re.sub(r"\b(\d+\.?\d*)\b", lambda m: stash("num", m.group(1)), esc)
    esc = re.sub(r"\b(" + "|".join(JS_KW) + r")\b", lambda m: stash("kw", m.group(1)), esc)
    esc = re.sub(r"\b([a-zA-Z_$][\w$]*)(?=\s*\()", lambda m: stash("fn", m.group(1)), esc)
    for i in range(len(tokens) - 1, -1, -1):
        esc = esc.replace(_slot(i), tokens[i])
    return esc


def highlight(line, lang):
    return {"html": _hl_html, "css": _hl_css, "js": _hl_js}[lang](line)


# A game on a project page plays for three seconds and then waits for a
# click, so a page of games is not all moving at once; a thumbnail plays
# for two seconds and stops. Only the game's animation frames wait: the
# first click or key press lets them run on, and the game never pauses
# again.
PAUSE = """<script>(function () {
  var raf = window.requestAnimationFrame.bind(window), held = [], n = 0, live = false, note = null;
  window.requestAnimationFrame = function (f) {
    if (live || n < %(limit)d) { n++; return raf(f); }
    held.push(f);
    if (%(note)s && !note && document.body) {
      note = document.createElement("div");
      note.textContent = "Paused: click the game to play";
      note.setAttribute("style", "position:fixed;left:50%%;top:50%%;transform:translate(-50%%,-50%%);" +
        "background:rgba(0,0,0,.8);color:#fff;font:600 14px/1.3 Arial,sans-serif;padding:6px 14px;" +
        "border-radius:999px;pointer-events:none;z-index:9");
      document.body.appendChild(note);
    }
    return 0;
  };
  function wake() {
    if (live) return;
    live = true;
    if (note) note.remove();
    var h = held;
    held = [];
    h.forEach(function (f) { raf(f); });
  }
  addEventListener("pointerdown", wake, true);
  addEventListener("keydown", wake, true);
})();</script>"""


def srcdoc(files, pause=None):
    """The page, with its stylesheet and script put inside it. pause is
    "step" or "thumb" for a game (see PAUSE)."""
    page = files.get("index.html", "")
    css = files.get("style.css", "")
    js = files.get("script.js", "").replace("</script", "<\\/script")
    page = re.sub(r'<link[^>]*href="style\.css"[^>]*>', lambda m: "<style>\n" + css + "\n</style>", page)
    page = re.sub(r'<script src="script\.js"></script>', lambda m: "<script>\n" + js + "\n</script>", page)
    if pause:
        hold = PAUSE % {"limit": 180 if pause == "step" else 120, "note": "true" if pause == "step" else "false"}
        if "<head>" in page:
            page = page.replace("<head>", "<head>\n" + hold, 1)
        else:
            page = hold + page
    return page


VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class _Checker(HTMLParser):
    def __init__(self, where):
        HTMLParser.__init__(self, convert_charrefs=True)
        self.where = where
        self.stack = []
        self.problems = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == "id":
                if v in self.ids:
                    self.problems.append("two elements have the id %r" % v)
                self.ids.add(v)
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1][0] != tag:
            self.problems.append("</%s> on line %d does not close the last tag opened (%s)"
                                 % (tag, self.getpos()[0], self.stack[-1] if self.stack else "none"))
            return
        self.stack.pop()


def check(files, where):
    """Fail the build on a page whose tags do not match, or a page that
    uses an id twice, or one that does not link its own files."""
    page = files.get("index.html", "")
    c = _Checker(where)
    c.feed(page)
    c.close()
    if c.stack:
        c.problems.append("these tags are never closed: %s" % ", ".join("<%s> (line %d)" % t for t in c.stack))
    if files.get("style.css") and 'href="style.css"' not in page:
        c.problems.append("the page has a stylesheet but no <link> to style.css")
    if files.get("script.js") and '<script src="script.js"></script>' not in page:
        c.problems.append('the page has a script but no <script src="script.js"></script>')
    css = files.get("style.css", "")
    if css.count("{") != css.count("}"):
        c.problems.append("style.css has %d { but %d }" % (css.count("{"), css.count("}")))
    js = files.get("script.js", "")
    for a, b in ("()", "[]", "{}"):
        if js.count(a) != js.count(b):
            c.problems.append("script.js has %d %s but %d %s" % (js.count(a), a, js.count(b), b))
    if c.problems:
        raise SystemExit("%s: %s" % (where, "; ".join(c.problems)))
    return c.ids
