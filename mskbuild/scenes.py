"""The 3D figures on the Key Stage 3, OCR GCSE and OCR A Level pages.

One list for each course says where every figure goes, its steps and the controls
of the interactive ones: scenes_ks3.txt for Key Stage 3, scenes.txt for GCSE and
scenes_ks5.txt for A Level. This module reads them, puts `!scene <name>` into the topic text and turns that marker
into HTML. The page works without JavaScript: each figure is a still picture with
all of its steps written underneath. static/js/scene.js then makes it move. The 3D
itself is built by tools/scenes/build.mjs and the stills by tools/scenes/stills.mjs.
"""

import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
STATIC = os.path.join(os.path.dirname(HERE), "static")

# The names start with "k-" at Key Stage 3 and "a-" at A Level, so that every course can have a "bubble-sort".
COURSES = {
    "ks3": dict(list="scenes_ks3.txt", alts=None, live="live", size=(960, 720), prefix="k-", pro=False),
    "ks4/computer-science": dict(list="scenes.txt", alts="scenes_alt.json", live="live", size=(960, 720), prefix="", pro=False),
    "ks5": dict(list="scenes_ks5.txt", alts=None, live="alevel", size=(1280, 720), prefix="a-", pro=True),
}
# The three colours of an A Level figure depend on its lesson, as they do in the 3D.
SIGNAL = set(range(14, 24))
CODE = set(range(26, 35))


def _link(url, words):
    return '<a href="%s" rel="nofollow noopener">%s</a>' % (url, words)


CC2 = _link("https://creativecommons.org/licenses/by/2.0/", "CC BY 2.0")
CREDITS = {
    "cat": "Cat photo: %s by thatredhead4, %s, turned into blocks" % (
        _link("https://www.flickr.com/photos/40850489@N03/4697468468", "Pixel Best"), CC2),
    "castle": "Photo: %s by Bill, %s, cropped and compressed" % (
        _link("https://www.flickr.com/photos/danceswithlight/7236805402", "Sunset over Bamburgh Castle"), CC2),
    "ship": "Photo: %s by Daniel Ramirez, %s, cropped and turned into large pixels" % (
        _link("https://www.flickr.com/photos/danramarch/4423023837", "Container Ship MSC Texas"), CC2),
    "earth": "Earth at night: NASA Earth Observatory",
    "snow": "Map data: John Snow, 1854, digitised by Rusty Dodson and Waldo Tobler",
    "roads": "Town names and positions: %s, %s. Coastline: Natural Earth" % (
        _link("https://www.geonames.org/", "GeoNames"), _link("https://creativecommons.org/licenses/by/4.0/", "CC BY 4.0")),
}


def _load(slug, spec, figs):
    alts = {}
    if spec["alts"]:
        with open(os.path.join(HERE, spec["alts"]), encoding="utf-8") as fh:
            alts = json.load(fh)
    topic, no, fig = None, None, None
    with open(os.path.join(HERE, spec["list"]), encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = line.strip()
            where = "%s line %d" % (spec["list"], n)
            if not line or line.startswith("#"):
                continue
            if line.startswith("@ "):
                topic, _, no = line[2:].partition(" ")
            elif line.startswith("= "):
                bits = [b.strip() for b in line[2:].split(" | ")]
                section, _, head = bits[0].partition(" > ")
                name, extra = spec["prefix"] + bits[1], bits[3:]
                if spec["pro"]:
                    no, extra = extra[0], extra[1:]
                if name in figs:
                    raise ValueError("%s: %r is used twice" % (where, name))
                odd = [x for x in extra if x not in CREDITS and x not in ("all", "free")]
                if odd:
                    raise ValueError("%s: unknown option %r" % (where, odd[0]))
                fig = figs[name] = dict(name=name, course=slug, topic=topic, no=no, section=section.strip(), head=head.strip(),
                                        title=bits[2], turn="all" if "all" in extra else "75" if "free" in extra else "25" if spec["pro"] else "",
                                        credits=[x for x in extra if x in CREDITS], steps=[], model=None, controls=None)
            elif line.startswith("! "):
                model, _, controls = line[2:].partition(" | ")
                fig["model"], fig["controls"] = model.strip(), json.loads(controls)
            else:
                bits = [b.strip() for b in line.split(" | ")]
                if not spec["alts"] and len(bits) == 4:
                    alts.setdefault(no, {})[bits[0]] = bits.pop()
                if len(bits) != 3:
                    raise ValueError("%s has the wrong number of parts: %s" % (where, line))
                if bits[0] not in alts.get(no, {}):
                    raise ValueError("%s: no picture description for %s %s" % (where, no, bits[0]))
                fig["steps"].append(dict(beat=bits[0], title=bits[1], text=bits[2], alt=alts[no][bits[0]]))


FIGURES = {}
for _slug, _spec in COURSES.items():
    _load(_slug, _spec, FIGURES)


def place(course):
    """Put each figure into its section, at the end of the part it belongs to."""
    if course.slug not in COURSES:
        return
    topics = {t.slug: t for u in course.units for t in u.topics}
    todo = {}
    for f in FIGURES.values():
        if f["course"] == course.slug:
            todo.setdefault((f["topic"], f["section"], f["head"]), []).append(f["name"])
    for (slug, section, head), names in todo.items():
        sec = next((s for s in topics[slug].sections if s.title == section), None)
        if sec is None:
            raise KeyError("3D figure on %s names section %r, which does not exist" % (slug, section))
        lines, fence, start, end = sec.body.rstrip().split("\n"), False, None if head else 0, None
        for i, line in enumerate(lines):
            if line.strip().startswith("```"):
                fence = not fence
            if fence or not line.startswith("### "):
                continue
            if start is None:
                if line[4:].strip() == head:
                    start = i
            elif end is None and i > start:
                end = i
        if start is None:
            raise KeyError("3D figure on %s names heading %r in %r, which does not exist" % (slug, head, section))
        end = len(lines) if end is None else end
        # tools and photographs placed at the end of the section stay last
        while head == "" and end and re.match(r"^(!(photo|tool)\b.*)?$", lines[end - 1].strip()):
            end -= 1
        lines[end:end] = [""] + [x for n in names for x in ("!scene " + n, "")]
        sec.body = "\n".join(lines) + "\n"


def still(no, beat):
    return "/assets/img/scenes/%s/%s.webp" % (no, beat)


def palette(no):
    n = int(no.lstrip("a"))
    return "signal" if n in SIGNAL else "code" if n in CODE else "silicon"


def render(name):
    f = FIGURES[name]
    course = COURSES[f["course"]]
    e = lambda s: html.escape(s, quote=True)
    steps = "".join(
        '<li data-beat="%s" data-still="%s" data-alt="%s"><b>%s</b> <span>%s</span></li>'
        % (s["beat"], still(f["no"], s["beat"]), e(s["alt"]), e(s["title"]), e(s["text"]))
        for s in f["steps"])
    first = f["steps"][0]
    spec = ' data-turn="%s"' % f["turn"] if f["turn"] else ""
    if course["pro"]:
        spec += ' data-pal="%s"' % palette(f["no"])
    if f["model"]:
        spec += ' data-controls="%s"' % e(json.dumps({"model": f["model"], "controls": f["controls"]}, separators=(",", ":")))
    credit = "".join('<p class="scene-credit">%s</p>' % CREDITS[c] for c in f["credits"])
    return (
        '<figure class="scene%s" id="scene-%s" data-scene="%s" data-live="/assets/js/scenes/%s.js"%s>'
        '<figcaption class="scene-title">%s</figcaption>'
        '<div class="scene-stage"><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></div>'
        '<ol class="scene-steps">%s</ol>%s</figure>'
        % (" pro" if course["pro"] else "", name, f["no"], course["live"], spec, e(f["title"]),
           still(f["no"], first["beat"]), e(first["alt"]), course["size"][0], course["size"][1], steps, credit))


def check():
    """Every still picture and script a figure needs is there."""
    lost = [still(f["no"], s["beat"]) for f in FIGURES.values() for s in f["steps"]
            if not os.path.exists(STATIC + still(f["no"], s["beat"])[len("/assets"):])]
    if lost:
        raise SystemExit("3D figures with no still picture (run tools/scenes/stills.mjs):\n  " + "\n  ".join(lost[:20]))
    for c in COURSES.values():
        if not os.path.exists(os.path.join(STATIC, "js", "scenes", c["live"] + ".js")):
            raise SystemExit("static/js/scenes/%s.js is missing (run tools/scenes/build.mjs)" % c["live"])


if __name__ == "__main__":
    json.dump(FIGURES, __import__("sys").stdout)
