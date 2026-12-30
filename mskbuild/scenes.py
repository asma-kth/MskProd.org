"""The 3D figures on the OCR GCSE Computer Science pages.

scenes.txt lists every figure: where it goes, its steps and the controls of the
interactive ones. This module reads it, puts `!scene <name>` into the topic text
and turns that marker into HTML. The page works without JavaScript: each figure
is a still picture with all of its steps written underneath. static/js/scene.js
then makes it move. The 3D itself is built by tools/scenes/build.mjs and the
stills by tools/scenes/stills.mjs.
"""

import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
STATIC = os.path.join(os.path.dirname(HERE), "static")
COURSE = "ks4/computer-science"
SIZE = (960, 720)
CAT_SOURCE = "https://www.flickr.com/photos/40850489@N03/4697468468"
CAT = ('<p class="scene-credit">Cat photo: <a href="%s" rel="nofollow noopener">Pixel Best</a> by thatredhead4, '
       '<a href="https://creativecommons.org/licenses/by/2.0/" rel="nofollow noopener">CC BY 2.0</a>, turned into blocks</p>' % CAT_SOURCE)


def _load():
    with open(os.path.join(HERE, "scenes_alt.json"), encoding="utf-8") as fh:
        alts = json.load(fh)
    figs, topic, no, fig = {}, None, None, None
    with open(os.path.join(HERE, "scenes.txt"), encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("@ "):
                topic, no = line[2:].split()
            elif line.startswith("= "):
                bits = [b.strip() for b in line[2:].split(" | ")]
                section, _, head = bits[0].partition(" > ")
                name = bits[1]
                if name in figs:
                    raise ValueError("scenes.txt line %d: %r is used twice" % (n, name))
                fig = figs[name] = dict(name=name, topic=topic, no=no, section=section.strip(),
                                        head=head.strip(), title=bits[2], turn="all" in bits[3:], cat="cat" in bits[3:],
                                        steps=[], model=None, controls=None)
            elif line.startswith("! "):
                model, _, spec = line[2:].partition(" | ")
                fig["model"], fig["controls"] = model.strip(), json.loads(spec)
            else:
                bits = [b.strip() for b in line.split(" | ")]
                if len(bits) != 3:
                    raise ValueError("scenes.txt line %d needs three parts: %s" % (n, line))
                if bits[0] not in alts.get(no, {}):
                    raise ValueError("scenes.txt line %d: no picture description for %s %s" % (n, no, bits[0]))
                fig["steps"].append(dict(beat=bits[0], title=bits[1], text=bits[2], alt=alts[no][bits[0]]))
    return figs


FIGURES = _load()


def place(course):
    """Put each figure into its section, at the end of the part it belongs to."""
    if course.slug != COURSE:
        return
    topics = {t.slug: t for u in course.units for t in u.topics}
    todo = {}
    for f in FIGURES.values():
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


def render(name):
    f = FIGURES[name]
    e = lambda s: html.escape(s, quote=True)
    steps = "".join(
        '<li data-beat="%s" data-still="%s" data-alt="%s"><b>%s</b> <span>%s</span></li>'
        % (s["beat"], still(f["no"], s["beat"]), e(s["alt"]), e(s["title"]), e(s["text"]))
        for s in f["steps"])
    first = f["steps"][0]
    spec = ""
    if f["model"]:
        spec = ' data-controls="%s"' % e(json.dumps({"model": f["model"], "controls": f["controls"]}, separators=(",", ":")))
    return (
        '<figure class="scene" id="scene-%s" data-scene="%s" data-live="/assets/js/scenes/live.js"%s%s>'
        '<figcaption class="scene-title">%s</figcaption>'
        '<div class="scene-stage"><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></div>'
        '<ol class="scene-steps">%s</ol>%s</figure>'
        % (name, f["no"], ' data-turn="all"' if f["turn"] else "", spec, e(f["title"]),
           still(f["no"], first["beat"]), e(first["alt"]), SIZE[0], SIZE[1], steps, CAT if f["cat"] else ""))


def check():
    """Every still picture and script a figure needs is there."""
    lost = [still(f["no"], s["beat"]) for f in FIGURES.values() for s in f["steps"]
            if not os.path.exists(STATIC + still(f["no"], s["beat"])[len("/assets"):])]
    if lost:
        raise SystemExit("3D figures with no still picture (run tools/scenes/stills.mjs):\n  " + "\n  ".join(lost[:20]))
    if not os.path.exists(os.path.join(STATIC, "js", "scenes", "live.js")):
        raise SystemExit("static/js/scenes/live.js is missing (run tools/scenes/build.mjs)")


if __name__ == "__main__":
    json.dump(FIGURES, __import__("sys").stdout)
