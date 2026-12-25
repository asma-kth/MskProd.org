"""The pictures in a Python lab: the editor, the screen and a file.

They are drawn as HTML that looks like the lab's own editor, from the task's
real code and from what it really printed when the build ran it, so a picture
can never be out of step with the program. Each one is a single picture to a
screen reader, with the code or the words read out, and none of it can be
selected or copied.
"""
import html
import re

KEYWORDS = ("False None True and as break class continue def del elif else except finally for from global if import in is "
            "lambda not or pass raise return try while with").split()
BUILTINS = ("print input int str float bool list dict tuple set len range open abs round min max sum sorted enumerate zip type "
            "append pop insert remove index split join strip upper lower replace randint choice sort reverse isdigit keys "
            "values items get read write sleep").split()
# static/js/lab.js colours what a student types with the same pattern
TOKEN = re.compile(r"(?P<com>#.*)"
                   r"|(?P<str>[fFrR]?(?:\"(?:\\.|[^\"\\])*\"?|'(?:\\.|[^'\\])*'?))"
                   r"|(?P<num>\b\d[\d_]*(?:\.\d+)?\b)"
                   r"|(?P<word>[A-Za-z_]\w*)")
MARKS = re.compile(r"\{\{(.*?)\}\}|«(.*?)»")


def colours(text):
    """The colour of each character of a line of Python."""
    out = [""] * len(text)
    for m in TOKEN.finditer(text):
        kind = m.lastgroup
        if kind == "word":
            w, after = m.group(), text[m.end():].lstrip()[:1]
            kind = "kw" if w in KEYWORDS else "bi" if w in BUILTINS and after == "(" else "fn" if after == "(" else ""
        for i in range(m.start(), m.end()):
            out[i] = kind
    return out


def split_marks(raw):
    """A line without its marks, and where its gaps and rings are."""
    text, gaps, rings, pos = "", [], [], 0
    for m in MARKS.finditer(raw):
        text += raw[pos:m.start()]
        inner = m.group(1) if m.group(1) is not None else m.group(2)
        (gaps if m.group(1) is not None else rings).append((len(text), len(text) + len(inner)))
        text += inner
        pos = m.end()
    return text + raw[pos:], gaps, rings


def line_html(raw, ringed=True):
    text, gaps, rings = split_marks(raw)
    rings = rings if ringed else []
    tint = colours(text)
    out, run, cls = [], "", None

    def flush():
        nonlocal run
        if run:
            t = html.escape(run, quote=False)
            out.append('<span class="tok-%s">%s</span>' % (cls, t) if cls else t)
        run = ""
    i = 0
    while i < len(text):
        for a, b in rings:
            if i == a:
                flush()
                out.append('<span class="lab-ring">')
        gap = next((g for g in gaps if g[0] == i), None)
        if gap:
            flush()
            out.append('<span class="lab-gap">?</span>')
            i = gap[1]
        else:
            if tint[i] != cls:
                flush()
                cls = tint[i]
            run += text[i]
            i += 1
        for a, b in rings:
            if i == b:
                flush()
                out.append("</span>")
    flush()
    return "".join(out)


def _said(raw):
    """A line as a screen reader should say it."""
    text = re.sub(r"\{\{.*?\}\}", " a gap to fill ", raw)
    text = re.sub(r"[«»]", "", text)
    deep = (len(text) - len(text.lstrip())) // 4
    return ("moved in %s, " % ("once" if deep == 1 else "%d times" % deep) if deep else "") + text.strip()


def code(lines, name="main.py", ticks=False):
    """The editor with these lines in it: [(line, is it new)]."""
    rows, said, cols = [], [], 12
    for n, (raw, new) in enumerate(lines, 1):
        text, gaps, _ = split_marks(raw)
        cols = max(cols, len(text))
        cls = "lab-line" + (" is-new" if new else "") + (" has-gap" if gaps else "")
        deep = len(text) - len(text.lstrip())
        rows.append('<div class="%s"%s><span class="lab-no">%d</span><code>%s</code></div>'
                    % (cls, ' style="--in:%d"' % deep if deep and text.strip() else "", n, line_html(raw, new) or " "))
        if raw.strip():
            said.append("Line %d: %s" % (n, _said(raw)))
    return ('<figure class="lab-pic lab-pic-code%s" role="img" aria-label="%s" style="--cols:%d">'
            '<div class="lab-pic-bar"><i></i><i></i><i></i><span>%s</span></div><div class="lab-lines">%s</div></figure>'
            % (" has-ticks" if ticks else "", html.escape("Picture of the editor. " + ". ".join(said) + "."), cols, html.escape(name), "".join(rows)))


def screen(parts, error=None, name="Screen"):
    """The screen under the editor after a run: [(kind, text)]."""
    text = "".join(t for _, t in parts).rstrip("\n")
    cols = max([12] + [len(x) for x in text.split("\n")])
    body, left = [], len(text)
    for kind, t in parts:
        t = t[:left]
        left -= len(t)
        t = html.escape(t, quote=False)
        body.append('<b class="lab-typed">%s</b>' % t if kind == "in" else t)
    said = " ".join(text.split("\n"))
    if error:
        where = "Line %d: " % error["line"] if error["line"] else ""
        body.append('%s<span class="lab-err">%s</span>' % ("\n" if text and not text.endswith("\n") else "", html.escape(where + re.sub("`", "", error["tip"]), quote=False)))
        said += " " + where + re.sub("`", "", error["tip"])
        cols = max(cols, 34)
    return ('<figure class="lab-pic lab-pic-screen" role="img" aria-label="%s" style="--cols:%d">'
            '<div class="lab-pic-bar"><span>%s</span></div><pre class="lab-shown">%s</pre></figure>'
            % (html.escape("Picture of the screen: " + said), min(cols, 62), html.escape(name), "".join(body)))


def file(name, text):
    lines = text.rstrip("\n").split("\n")
    return ('<figure class="lab-pic lab-pic-file" role="img" aria-label="%s" style="--cols:%d">'
            '<div class="lab-pic-bar"><span>%s</span></div><pre class="lab-shown">%s</pre></figure>'
            % (html.escape("Picture of the file %s: %s" % (name, ", ".join(lines))), max([12] + [len(x) for x in lines]),
               html.escape(name), html.escape("\n".join(lines), quote=False)))
