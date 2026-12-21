"""Prove every written answer's mark scheme before it is published.

Every written question on the site, in topic exam questions, practice papers
and stretch tasks, is marked in the browser by the marker in static/js/quiz.js,
and here by its Python twin, mskbuild/marker.py (tools/check_marking.mjs proves
the two agree on every question). For each question the build checks that:

  the model answer earns full marks, so every mark can be reached;
  copying the question back as the answer, with or without the context printed
  above it, earns nothing;
  a blank answer, or one that only says the student does not know, earns
  nothing;
  every phrasing says something: none is empty, and none is a single little
  word such as "and", "the" or "cannot", which almost any answer contains.

The build stops on any problem.
"""
import html
import re

from mskbuild import marker, markup

# Answers that say nothing.
IDK = ("I don't know", "I do not know", "not sure", "no idea", "idk", "yes")


def shown(text):
    """Text as the page shows it: the mini markup rendered, tags removed and
    entities decoded, so the build marks what the browser marks."""
    return html.unescape(re.sub(r"<[^>]+>", "", markup.inline(str(text or ""))))


def typed(text):
    """Text as a student would type what the page shows: the markup gone, and a
    power written with ^, as in 10^16."""
    s = re.sub(r"```[a-z]*\n?", " ", str(text or ""))
    s = re.sub(r"(?m)^!\w+\s+\S+.*$", " ", s)
    s = markup._INLINE_CODE.sub(r"\1", s)
    s = markup._LINK.sub(r"\1", s)
    s = markup._BOLD.sub(r"\1", s)
    s = markup._ITAL.sub(r"\1", s)
    s = markup._SUB.sub(r" \1", s)
    s = markup._SUP.sub(r"^\1", s)
    return s


# A tag that starts or ends a block, or one of the spans the stem's blocks sit in.
_BLOCK_TAG = re.compile(r'<(?:/?(?:p|div|li|ul|ol|pre|table|thead|tbody|tr|td|th|br|h[1-6]|figure|figcaption'
                        r'|blockquote|dl|dt|dd)\b|span class="examq-)[^>]*>', re.I)


def _page_text(fragment):
    """Rendered HTML as the browser marker reads it (blockText in quiz.js): a
    space where a block starts or ends, every other tag removed."""
    return html.unescape(re.sub(r"<[^>]+>", "", _BLOCK_TAG.sub(" ", fragment)))


def page_stem(stem):
    """A question's stem as the page prints it: list items without their
    dashes and code without its fences, read as the browser marker reads it."""
    from mskbuild import render
    return _page_text(render._stem_html(str(stem or "")))


def page_lead(lead):
    """The context printed above a question, as the browser marker reads it."""
    return _page_text(markup.render(str(lead))) if lead else ""


def page_leads(questions):
    """The context the page prints above each question in a list: the
    question's own lead, or else the latest lead since its section began. The
    browser marker reads the same context (promptOf in quiz.js), so a later
    part of a question is marked with the scenario its first part introduced."""
    out, current = [], ""
    for q in questions:
        if getattr(q, "section", ""):
            current = ""
        if getattr(q, "lead", ""):
            current = q.lead
        out.append(current)
    return out


def weak(phrase):
    """A phrasing that is a single little word, found in almost any answer."""
    if marker.STRUCTURED.match(phrase):
        return False
    toks = marker.tokens(phrase)
    return len(toks) == 1 and not toks[0].op and (toks[0].n in marker.STOP or toks[0].neg)


def problems(where, marks, points, model, stem, lead="", quote=False):
    """Everything wrong with one written question's mark scheme."""
    out = []
    if marks < 1:
        out.append("%s: no marks" % where)
    if len(points) < marks:
        out.append("%s: %d marks but only %d mark points" % (where, marks, len(points)))
    for p in points:
        if not p.any or any(not str(ph).strip() for ph in p.any):
            out.append("%s: mark point with no phrasing or an empty one: %s" % (where, p.text))
        bad = [ph for ph in p.any if weak(str(ph))]
        if bad:
            out.append("%s: phrasing found in almost any answer %s, for: %s" % (where, bad, p.text))
    if not str(model or "").strip():
        out.append("%s: no model answer" % where)
        return out
    phrases = [p.any for p in points]
    texts = [shown(p.text) for p in points]
    question = page_stem(stem)
    prompt = (page_lead(lead) + " " + question).strip() if lead else question

    def score(answer):
        return min(marks, sum(marker.hits(answer, phrases, prompt, texts, quote)))

    got = score(typed(model))
    if got < marks:
        hit = marker.hits(typed(model), phrases, prompt, texts, quote)
        missed = [p.text for p, h in zip(points, hit) if not h]
        out.append("%s: the model answer earns %d of %d; it misses: %s" % (where, got, marks, "; ".join(missed)))
    for copied in {question, prompt}:
        echo = score(copied)
        if echo:
            out.append("%s: copying the question earns %d mark(s)" % (where, echo))
    for idk in ("",) + IDK:
        if score(idk):
            out.append("%s: the answer %r earns a mark" % (where, idk))
    return out


def check_courses(courses):
    """Every topic exam question of these courses."""
    out = []
    for c in courses:
        for u in c.units:
            for t in u.topics:
                for i, (q, lead) in enumerate(zip(t.exam, page_leads(t.exam)), 1):
                    if (q.kind or "text") == "text":
                        out += problems("%s %s exam question %d" % (c.slug, t.slug, i), q.marks, q.points, q.model,
                                        q.stem, lead, q.quote)
    return out
