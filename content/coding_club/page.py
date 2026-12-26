"""The Coding Club's pages: the club's front page, a page for each track
with its setup guide, a page for each project, and the Web Studio."""
import difflib
import json
import re

from mskbuild import markup
from mskbuild.render import layout, crumbs, crumbs_ld, ico, esc, write, SITE_URL

from . import tracks, render_pic, runner, web, draw, Step, FIRST
from . import Turtle, Window, Microbit, Browser

BASE = "/coding-club/"


def _py_version():
    """A fingerprint of the turtle and tkinter files the runner downloads,
    so a browser that kept an old copy fetches the new one after a change."""
    import hashlib
    import os
    h = hashlib.sha256()
    for name in ("turtle.py", "tkinter.py"):
        with open(os.path.join(runner.PY, name), "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:10]


PYV = _py_version()
STUDIO = BASE + "web-studio/"
CSS = '<link rel="stylesheet" href="/assets/css/club.css">'
NUMBER = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine",
          10: "Ten", 11: "Eleven", 12: "Twelve"}
LANG_NAME = {"python": "Python", "microbit": "MicroPython", "html": "HTML", "css": "CSS", "js": "JavaScript"}


def md(text):
    return markup.render(text) if text else ""


def inline(text):
    return markup.inline(text) if text else ""


def plain(text):
    return re.sub(r"[*`]", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text or ""))


def kind_of(code):
    if code is None:
        return None
    if re.search(r"^\s*(import tkinter|from tkinter)", code, re.M):
        return "tk"
    if re.search(r"^\s*(from microbit|import microbit)", code, re.M):
        return "microbit"
    if re.search(r"^\s*(import turtle|from turtle)", code, re.M):
        return "turtle"
    return "python"


def new_lines(prev, code):
    """The line numbers (from 1) of code that are new since prev."""
    if prev is None:
        return ()
    a, b = prev.split("\n"), code.split("\n")
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op in ("replace", "insert"):
            out.extend(range(j1 + 1, j2 + 1))
    return tuple(out)


def ranges(lines):
    """5, 6, 7, 10, 11 as "5 to 7, 10 and 11"."""
    lines = sorted(lines)
    groups = []
    for n in lines:
        if groups and n == groups[-1][1] + 1:
            groups[-1][1] = n
        else:
            groups.append([n, n])
    words = []
    for a, b in groups:
        if a == b:
            words.append("%d" % a)
        elif b == a + 1:
            words += ["%d" % a, "%d" % b]
        else:
            words.append("%d to %d" % (a, b))
    if len(words) == 1:
        return words[0]
    return ", ".join(words[:-1]) + " and " + words[-1]


# ------------------------------------------------------------ preparing

def prepare(project):
    """Number the steps, work out what each one changes, and run every
    program, so the build stops on one that does not work."""
    prev_code = None
    prev_files = {}
    for i, step in enumerate(project.steps):
        step.number = i + 1
        step.new_lines = ()
        step.new_lines_in = {}
        step.changed = []
        if step.files is not None:
            files = dict(prev_files)
            files.update(step.files)
            step.files = files
            for name in web.FILES:
                if name in step.files and step.files.get(name) != prev_files.get(name):
                    step.changed.append(name)
                    step.new_lines_in[name] = new_lines(prev_files.get(name), step.files[name]) \
                        if prev_files.get(name) else ()
            web.check(step.files, runner_where(project, step))
            prev_files = files
        elif step.code is not None:
            step.code = step.code.strip("\n")
            step.same = step.code == prev_code
            step.new_lines = new_lines(prev_code, step.code) if prev_code is not None else ()
            step.prev_code = prev_code
            check_program(step.code, project, step)
            prev_code = step.code
    project.final_code = prev_code
    project.final_files = prev_files
    for c in project.challenges:
        if c.answer:
            check_program(c.answer, project, None, c.inputs)
        if c.files:
            merged = dict(prev_files)
            merged.update(c.files)
            web.check(merged, runner_where(project, None) + " challenge " + c.title)


def runner_where(project, step):
    from . import where
    return where(project, step)


def check_program(code, project, step, inputs=()):
    where = runner_where(project, step)
    k = kind_of(code)
    runner.check_syntax(code, where)
    if k == "turtle":
        runner.run_turtle(code, where, step.inputs if step else inputs)
    elif k == "tk":
        runner.run_tk(code, where, step.actions if step else ())
    elif k == "microbit":
        runner.run_microbit(code, where, dict(step.scene or {}) if step else {"until": 6000})


def default_pic(step, project):
    if step.files is not None and step.changed:
        return Browser(step.caption or "", step.label or ("The game so far" if project.track.games else
                                                          "The page so far"), height=step.height or 380,
                       fit=step.fit)
    if step.code is None:
        return None
    k = kind_of(step.code)
    if k == "turtle":
        return Turtle(step.caption or "", step.label or "The turtle window", inputs=step.inputs)
    if k == "tk":
        return Window(step.caption or "", step.label or "The program's window", actions=step.actions)
    if k == "microbit":
        return Microbit(step.caption or "", step.label or "The micro:bit Python Editor with the simulator",
                        scene=step.scene, at=step.at, hi=step.hi, sensors=step.sensors, show=step.show,
                        pressed=step.pressed, values=step.values, focus=project.more)
    return None


# ----------------------------------------------------------------- code

def code_block(code, prev_lines_new, lang, file, buttons, label=None, note=True):
    """A program with its lines numbered and the new ones marked. A long
    program folds away runs of lines the student already has. There is no
    copy button: students type the code themselves (see club.js)."""
    lines = code.split("\n")
    marks = set(prev_lines_new)
    fold = set()
    if len(lines) > 24 and marks:
        near = set()
        for m in marks:
            near.update(range(m - 3, m + 4))
        run = []
        for n in range(1, len(lines) + 2):
            if n <= len(lines) and n not in near:
                run.append(n)
                continue
            if len(run) >= 8:
                fold.update(run)
            run = []
    rows = []
    folded = []

    def flush():
        if folded:
            rows.append('<button class="cc-unfold" type="button">Show %d line%s you already have</button>'
                        % (len(folded), "" if len(folded) == 1 else "s"))
            rows.extend(folded)
            del folded[:]

    hl = "python" if lang in ("python", "microbit") else lang
    for i, line in enumerate(lines):
        n = i + 1
        cls = "cc-l" + (" is-new" if n in marks else "") + (" is-fold" if n in fold else "")
        row = '<span class="%s"><b aria-hidden="true">%d</b><span>%s</span></span>' % (
            cls, n, draw.highlight_line(line, hl) or " ")
        if n in fold:
            folded.append(row)
        else:
            flush()
            rows.append(row)
    flush()
    said = ""
    if note and marks and len(marks) < len(lines):
        said = '<p class="cc-new-note">%s New: line%s %s.</p>' % (
            ico("i-sparkle"), "" if len(marks) == 1 else "s", ranges(marks))
    bar = ('<div class="cc-code-bar"><span class="cc-file">%s</span><span class="cc-lang">%s</span>%s</div>'
           % (esc(file or ""), esc(label or LANG_NAME.get(lang, lang)),
              '<span class="cc-acts">%s</span>' % buttons if buttons else ""))
    return '%s<div class="cc-code%s" data-lang="%s">%s<pre><code>%s</code></pre></div>' % (
        said, " can-fold" if fold else "", lang, bar, "".join(rows))


def run_buttons(kind, own=True):
    """Run the program as it is, and write your own (one editor a page)."""
    if kind in ("turtle", "tk"):
        return ('<button class="cc-btn cc-run" type="button" data-run="%s">%s Run it here</button>%s'
                % (kind, ico("i-play"), '<button class="cc-btn cc-write" type="button" aria-expanded="false">%s Write it '
                                        'here</button>' % ico("i-pen") if own else ""))
    if kind == "microbit":
        return ('<a class="cc-btn cc-ext" href="https://python.microbit.org/v/3" target="_blank" rel="noopener">%s '
                'micro:bit editor</a>' % ico("i-external"))
    return ""


def studio_link(project, name):
    """To the student's own work in the Web Studio, on the file to type in.
    The named tab is used again each time, not a new one for every step."""
    return ('<a class="cc-btn cc-tostudio" href="%s#project=%s&amp;file=%s" target="webstudio">%s Write it in the Web '
            'Studio</a>' % (STUDIO, project.slug, name, ico("i-pen")))


# ---------------------------------------------------------------- pages

def chips(project):
    return ('<div class="cc-chips"><span class="cc-chip is-day%s">%s</span><span class="cc-chip">%s %s</span>'
            '<span class="cc-chip">%s %d steps</span><span class="cc-chip">%s Key Stage 3</span></div>'
            % (" is-adv" if project.advanced else "", project.label, ico("i-clock"), esc(project.minutes),
               ico("i-list"), len(project.steps), ico("i-user")))


def step_html(step, project):
    parts = ['<li class="cc-step" id="step-%d"><div class="cc-step-head"><span class="cc-num" aria-hidden="true">%d</span>'
             '<h3><span class="sr-only">Step %d: </span>%s</h3></div><div class="cc-step-body">'
             % (step.number, step.number, step.number, inline(step.title))]
    parts.append('<div class="cc-say">%s</div>' % md(step.text))
    if step.files is not None:
        for name in step.changed:
            parts.append(code_block(step.files[name], step.new_lines_in.get(name, ()), web.LANG[name], name,
                                    studio_link(project, name)))
    elif step.code is not None and not step.same:
        kind = kind_of(step.code)
        lang = "microbit" if kind == "microbit" else "python"
        file = project.file if kind != "microbit" else "main.py"
        parts.append(code_block(step.code, step.new_lines, lang, file, run_buttons(kind)))
    pics = step.pics if step.pics is not None else ([step.pic] if step.pic else [])
    if step.pic is None and step.pics is None:
        dp = default_pic(step, project)
        pics = [dp] if dp else []
    if pics:
        parts.append(pics_html(pics, step, project))
    if step.tip:
        parts.append('<div class="cc-tip">%s<div><b>Tip</b> %s</div></div>' % (ico("i-bulb"), inline(step.tip)))
    if step.watch:
        parts.append('<div class="cc-watch">%s<div><b>Watch out</b> %s</div></div>' % (ico("i-warn"), inline(step.watch)))
    parts.append("</div></li>")
    return "".join(parts)


def pics_html(pics, step, project):
    """Pictures side by side when they are narrow enough to share a row,
    and one under another when they are wide screens."""
    rendered = [render_pic(p, step, project) for p in pics]
    widths = [int(w) for r in rendered for w in re.findall(r'--dw:(\d+)', r[:300])]
    side = len(rendered) > 1 and all(w <= 700 for w in widths) and len(widths) == len(rendered)
    return '<div class="cc-pics%s">%s</div>' % (" is-two" if side else "", "".join(rendered))


def result_pic(project, thumb=False):
    """The picture of the finished project: given, or the last step's."""
    if project.result is not None:
        pic = project.result
        if thumb and isinstance(pic, Browser):
            # a card shows the same game, as a still picture after two seconds
            pic = Browser(pic.caption, pic.label, files=pic.files, height=320, address=pic.address, thumb=True,
                          scripts=pic.scripts)
        return render_pic(pic, project.steps[-1], project)
    for step in reversed(project.steps):
        if step.pic is None and step.pics is None:
            dp = default_pic(step, project)
            if dp is not None:
                dp.caption = project.result_caption or ""
                dp.label = "The finished %s" % project.title
                if isinstance(dp, Browser) and thumb:
                    dp.thumb = True
                    dp.height = 320
                return render_pic(dp, step, project)
        else:
            pics = step.pics if step.pics is not None else [step.pic]
            if pics:
                return render_pic(pics[-1], step, project)
    return ""


def thumb(project):
    """A small picture of the finished project for the cards."""
    return result_pic(project, thumb=True)


def finished_html(project):
    """The end of a project: the finished program to download, and to read.
    The file is made on the page from the code shown here (see club.js)."""
    if project.final_code:
        kind = kind_of(project.final_code)
        name = "main.py" if kind == "microbit" else project.file
        whole = "program"
        file = (project.slug if kind == "microbit" else name[:-3]) + "-finished.py"
        how = ("In the micro:bit editor, press **Open…** and choose it." if kind == "microbit" else
               "Open it in Thonny or IDLE and run it.")
        code = code_block(project.final_code, (), "microbit" if kind == "microbit" else "python", name,
                          run_buttons(kind, own=False), note=False)
    elif project.final_files:
        whole = "game" if project.track.games else "page"
        file = project.slug + "-finished.html"
        how = "Double click it to %s it in a browser." % ("play" if project.track.games else "open")
        code = "".join(code_block(project.final_files[n], (), web.LANG[n], n, "", note=False)
                       for n in web.FILES if project.final_files.get(n))
    else:
        return ""   # an app is pictures of blocks, with no file to give
    return ('<section class="cc-final" aria-labelledby="final"><h2 id="final">The finished %s</h2><p class="cc-get">'
            '<button class="btn btn-primary cc-download" type="button" data-file="%s">%s Download the finished %s</button> '
            '<span>%s</span></p><details><summary>%s Show the whole %s</summary>%s</details></section>'
            % (whole, file, ico("i-download"), whole, inline(how), ico("i-code"), whole, code))


def total_time(minutes):
    """ "45 to 60 minutes" as PT60M and "3 to 4 hours" as PT4H."""
    most = int(re.findall(r"\d+", minutes)[-1])
    return ("PT%dH" if "hour" in minutes else "PT%dM") % most


def project_page(project, prev, nxt):
    track = project.track
    path = "%s%s/%s/" % (BASE, track.slug, project.slug)
    trail = [("Home", "/"), ("Coding Club", BASE), (track.short, BASE + track.slug + "/"),
             (project.label, None)]
    learn = "".join("<li>%s</li>" % inline(x) for x in project.learn)
    need = "".join("<li>%s</li>" % inline(x) for x in project.need)
    words = ""
    if project.words:
        words = ('<section class="cc-words" aria-labelledby="words"><h2 id="words">Words to know</h2><dl>%s</dl></section>'
                 % "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (inline(w), inline(d)) for w, d in project.words))
    steps = "".join(step_html(s, project) for s in project.steps)
    tests = "".join('<li><label><input type="checkbox"> <span>%s</span></label></li>' % inline(t) for t in project.test)
    chal = []
    for i, c in enumerate(project.challenges):
        body = md(c.text)
        if c.hint:
            body += ('<details class="cc-hint"><summary>%s Show a hint</summary><div>%s</div></details>'
                     % (ico("i-bulb"), md(c.hint)))
        if c.answer:
            kind = kind_of(c.answer)
            lang = "microbit" if kind == "microbit" else "python"
            body += ('<details class="cc-hint"><summary>%s Show one answer</summary><div>%s</div></details>'
                     % (ico("i-key"), code_block(c.answer, new_lines(project.final_code, c.answer), lang,
                                                 "main.py" if kind == "microbit" else project.file, run_buttons(kind))))
        if c.files:
            blocks = "".join(code_block(v, new_lines(project.final_files.get(k), v), web.LANG[k], k,
                                        studio_link(project, k)) for k, v in c.files.items())
            body += ('<details class="cc-hint"><summary>%s Show one answer</summary><div>%s</div></details>'
                     % (ico("i-key"), blocks))
        if c.pic is not None:
            # an app's answer is a picture of its blocks
            body += ('<details class="cc-hint"><summary>%s Show one answer</summary><div>%s</div></details>'
                     % (ico("i-key"), render_pic(c.pic, project.steps[-1], project)))
        chal.append('<li class="cc-chal"><h3><span class="cc-star" aria-hidden="true">%s</span>%s</h3>%s</li>'
                    % ("★" * (i + 1 if i < 3 else 3), inline(c.title), body))
    finished = finished_html(project)
    nav = '<nav class="cc-daynav" aria-label="Other projects">%s%s</nav>' % (
        '<a class="is-prev" href="%s%s/%s/"><small>%s</small><span>%s</span></a>'
        % (BASE, track.slug, prev.slug, prev.label, esc(prev.title)) if prev else
        '<a class="is-prev" href="%s%s/"><small>Back to</small><span>%s</span></a>' % (BASE, track.slug, esc(track.short)),
        '<a class="is-next" href="%s%s/%s/"><small>%s</small><span>%s</span></a>'
        % (BASE, track.slug, nxt.slug, nxt.label, esc(nxt.title)) if nxt else
        '<a class="is-next" href="%s"><small>All done?</small><span>Try another track</span></a>' % BASE)
    body = """<div class="wrap cc-page cc-%(track)s" data-pyv="%(pyv)s">
  %(crumbs)s
  <article class="cc-project">
    <header class="cc-hero">
      <div class="cc-hero-text">
        <p class="cc-kicker">%(trackname)s</p>
        <h1>%(title)s</h1>
        <p class="cc-lead">%(blurb)s</p>
        %(chips)s
        <div class="cc-hero-btns"><a class="btn btn-primary btn-sm" href="#step-1">%(go)s Start step 1</a><button class="btn btn-secondary btn-sm cc-print" type="button">%(printer)s Print this project</button></div>
      </div>
      <div class="cc-hero-pic">%(result)s</div>
    </header>
    <div class="cc-know">
      <section aria-labelledby="learn"><h2 id="learn">%(target)s You will learn</h2><ul>%(learn)s</ul></section>
      <section aria-labelledby="need"><h2 id="need">%(box)s You will need</h2><ul>%(need)s</ul></section>
    </div>
    %(words)s
    <section class="cc-steps-wrap" aria-labelledby="steps"><h2 id="steps">Step by step</h2><ol class="cc-steps">%(steps)s</ol></section>
    <section class="cc-test" aria-labelledby="test"><h2 id="test">%(check)s Test it</h2><ul>%(tests)s</ul></section>
    <section class="cc-challenges" aria-labelledby="chal"><h2 id="chal">%(trophy)s Stretch challenges</h2><ol>%(chal)s</ol></section>
    %(finished)s
    <details class="cc-teacher"><summary>%(teach)s Notes for the teacher</summary><div class="cc-teacher-body">%(teacher)s</div></details>
    %(nav)s
  </article>
</div>""" % {
        "track": track.slug, "crumbs": crumbs(trail), "trackname": esc(track.name), "title": esc(project.title),
        "blurb": inline(project.blurb), "chips": chips(project), "go": ico("i-play"), "printer": ico("i-print"),
        "result": result_pic(project), "target": ico("i-target"), "learn": learn,
        "box": ico("i-tools"), "need": need, "words": words, "steps": steps, "check": ico("i-check"), "tests": tests,
        "trophy": ico("i-trophy"), "chal": "".join(chal), "finished": finished, "teach": ico("i-user"),
        "teacher": md(project.teacher), "nav": nav, "pyv": PYV}
    title = "%s: %s %s" % (track.short, project.label, project.title)
    ld = [crumbs_ld(trail), {
        "@context": "https://schema.org", "@type": "HowTo", "name": "%s (Coding Club, %s)" % (project.title, track.short),
        "description": plain(project.blurb), "url": SITE_URL + path, "totalTime": total_time(project.minutes),
        "step": [{"@type": "HowToStep", "position": s.number, "name": plain(s.title),
                  "text": plain(s.text)[:500], "url": SITE_URL + path + "#step-%d" % s.number} for s in project.steps]}]
    scripts = ["/assets/js/club.js"]
    if track.slug == "python":
        scripts.insert(0, "/assets/js/pyrun.js")
    write(path, layout(title=title, description=plain(project.blurb), path=path, body=body, active=BASE,
                       jsonld=ld, extra_head=CSS, scripts=scripts))
    return path


def track_page(track):
    path = "%s%s/" % (BASE, track.slug)
    trail = [("Home", "/"), ("Coding Club", BASE), (track.short, None)]
    setup = "".join(step_html(s, None) if False else _setup_step(s, i + 1, track) for i, s in enumerate(track.setup))
    def card(p):
        return ('<div class="cc-card"><div class="cc-card-pic">%s</div><div class="cc-card-text"><small>%s'
                '</small><a class="cc-card-link" href="%s%s/%s/">%s</a><span>%s</span></div></div>'
                % (thumb(p), p.label, BASE, track.slug, p.slug, esc(p.title), inline(p.blurb)))
    cards = [card(p) for p in track.projects if p.day <= FIRST]
    more = [p for p in track.projects if p.more]
    adv = [p for p in track.projects if p.advanced]
    moresec = ""
    morebtn = ""
    if more:
        moresec = ('<section class="cc-days cc-more" id="more" aria-labelledby="more-h"><h2 id="more-h">%s more '
                   'projects</h2><div class="cc-cards">%s</div></section>'
                   % (NUMBER[len(more)], "".join(card(p) for p in more)))
        morebtn = ('<a class="btn btn-secondary btn-sm" href="#more">%s %s more projects</a>'
                   % (ico("i-layers"), NUMBER[len(more)]))
    advanced = ""
    advbtn = ""
    if adv:
        advanced = ('<section class="cc-days cc-adv" id="advanced" aria-labelledby="adv-h"><h2 id="adv-h">Advanced '
                    'projects</h2><div class="cc-cards">%s</div></section>' % "".join(card(p) for p in adv))
        advbtn = ('<a class="btn btn-secondary btn-sm" href="#advanced">%s Advanced projects</a>' % ico("i-trophy"))
    kit = "".join("<li>%s</li>" % inline(k) for k in track.kit)
    body = """<div class="wrap cc-page cc-%(slug)s">
  %(crumbs)s
  <header class="cc-track-hero">
    <p class="cc-kicker">Coding Club</p>
    <h1>%(name)s</h1>
    <p class="cc-lead">%(lead)s</p>
    <div class="cc-hero-btns"><a class="btn btn-primary btn-sm" href="#days">%(go)s See the six projects</a>%(morebtn)s%(advbtn)s<a class="btn btn-secondary btn-sm" href="#setup">%(tools)s Get set up</a></div>
  </header>
  <section class="cc-days" id="days" aria-labelledby="days-h"><h2 id="days-h">Six days, six projects</h2><div class="cc-cards">%(cards)s</div></section>
  %(more)s
  %(advanced)s
  <section class="cc-setup" id="setup" aria-labelledby="setup-h"><h2 id="setup-h">Get set up before day 1</h2><div class="cc-kit"><h3>You will need</h3><ul>%(kit)s</ul></div><ol class="cc-steps">%(setup)s</ol></section>
  <details class="cc-teacher"><summary>%(teach)s Notes for the teacher</summary><div class="cc-teacher-body">%(teacher)s</div></details>
</div>""" % {"slug": track.slug, "crumbs": crumbs(trail), "name": esc(track.name), "lead": inline(track.blurb),
             "go": ico("i-play"), "tools": ico("i-tools"), "cards": "".join(cards), "kit": kit, "setup": setup,
             "advanced": advanced, "advbtn": advbtn, "more": moresec, "morebtn": morebtn,
             "teach": ico("i-user"), "teacher": md(track.teacher)}
    ld = [crumbs_ld(trail)]
    write(path, layout(title="Coding Club: %s" % track.name, description=plain(track.blurb), path=path, body=body,
                       active=BASE, jsonld=ld, extra_head=CSS, scripts=["/assets/js/club.js"]))
    return path


def _setup_step(step, n, track):
    step.number = n
    step.new_lines = ()
    step.new_lines_in = {}
    step.changed = []
    step.same = False
    pics = step.pics if step.pics is not None else ([step.pic] if step.pic else [])
    code = ""
    if step.code:
        kind = kind_of(step.code)
        if kind:
            check_program(step.code, None, None)
        lang = "microbit" if kind == "microbit" else "python"
        code = code_block(step.code, (), lang, "", run_buttons(kind), note=False)
    return ('<li class="cc-step" id="setup-%d"><div class="cc-step-head"><span class="cc-num" aria-hidden="true">%d'
            '</span><h3><span class="sr-only">Setup step %d: </span>%s</h3></div><div class="cc-step-body"><div '
            'class="cc-say">%s</div>%s%s%s%s</div></li>'
            % (n, n, n, inline(step.title), md(step.text), code,
               pics_html(pics, step, None) if pics else "",
               '<div class="cc-tip">%s<div><b>Tip</b> %s</div></div>' % (ico("i-bulb"), inline(step.tip))
               if step.tip else "",
               '<div class="cc-watch">%s<div><b>Watch out</b> %s</div></div>' % (ico("i-warn"), inline(step.watch))
               if step.watch else ""))


HUB_TEACHER = """
## Running the club

Each track has eleven projects, most of them one session of about an hour, then three advanced projects of two to four sessions each.

1. Show the finished project at the top of its page and read the "You will learn" list together.
2. Students work through the numbered steps at their own pace, in pairs if you like.
3. When a screen does not match the step's picture, the tip or "Watch out" box usually says why.
4. Finish with the "Test it" list, then the stretch challenges for early finishers.
5. The teacher notes at the bottom of each project list common mistakes and timings.
6. The code cannot be copied: students type it themselves, or download the finished program at the end of its page.

## Printing

Press **Print this project** to print any project as a handout (hints, answers and teacher notes print only if open).

## Equipment and accounts

| Track | Software | Hardware | Accounts |
|---|---|---|---|
| Python | Thonny (free) or IDLE | Any Windows, Mac or Linux computer | None |
| micro:bit | The micro:bit Python Editor in Chrome or Edge | A micro:bit V2 and a USB data cable per pair, or the editor's simulator alone | None |
| Web | The Web Studio on this site, or Notepad and a browser | Any computer | None |
| Games | The Web Studio on this site, or Notepad and a browser | Any computer with a keyboard, Chromebooks included | None |
| Mobile apps | MIT App Inventor in a browser | Android phones or tablets, or iPhones and iPads, with the free MIT AI2 Companion app | A Google account, or App Inventor's own revisit code |
"""


def hub_page(all_tracks):
    path = BASE
    count = sum(len(t.projects) for t in all_tracks)
    trail = [("Home", "/"), ("Coding Club", None)]
    cards = []
    for t in all_tracks:
        def day(p):
            return '<li><a href="%s%s/%s/"><b>Day %d</b> %s</a></li>' % (BASE, t.slug, p.slug, p.day, esc(p.title))
        days = "".join(day(p) for p in t.projects if p.day <= FIRST)
        more = [p for p in t.projects if p.more]
        if more:
            days += ('</ol><p class="cc-advh">%s %s more projects</p><ol class="cc-daylist">%s'
                     % (ico("i-layers"), NUMBER[len(more)], "".join(day(p) for p in more)))
        adv = [p for p in t.projects if p.advanced]
        if adv:
            days += ('</ol><p class="cc-advh">%s Advanced projects</p><ol class="cc-daylist cc-advlist">%s'
                     % (ico("i-trophy"), "".join('<li><a href="%s%s/%s/"><b>%d</b> %s</a></li>'
                                                 % (BASE, t.slug, p.slug, i + 1, esc(p.title))
                                                 for i, p in enumerate(adv))))
        cards.append('<section class="cc-track cc-%s" aria-labelledby="t-%s"><div class="cc-track-pic">%s</div>'
                     '<div class="cc-track-text"><h2 id="t-%s"><a href="%s%s/">%s</a></h2><p class="cc-tool">'
                     '%s %s</p><ol class="cc-daylist">%s</ol></div></section>'
                     % (t.slug, t.slug, thumb(t.showcase), t.slug, BASE, t.slug, esc(t.name),
                        ico("i-tools"), inline(t.tool), days))
    body = """<div class="wrap cc-page">
  %(crumbs)s
  <header class="cc-track-hero cc-hub-hero">
    <p class="cc-kicker">Key Stage 3</p>
    <h1>Coding Club</h1>
    <p class="cc-lead">Step by step projects in five tracks.</p>
  </header>
  <div class="cc-tracks">%(cards)s</div>
  <details class="cc-teacher"><summary>%(teach)s Notes for the teacher</summary><div class="cc-teacher-body">%(teacher)s</div></details>
</div>""" % {"crumbs": crumbs(trail), "cards": "".join(cards), "teach": ico("i-user"), "teacher": md(HUB_TEACHER)}
    ld = [crumbs_ld(trail), {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Coding Club",
                             "url": SITE_URL + path,
                             "description": "%d step by step coding projects for Key Stage 3 clubs." % count}]
    write(path, layout(title="Coding Club: %d Step by Step Projects for KS3" % count,
                       description="%d step by step coding projects for a Key Stage 3 club: Python turtle and "
                                   "tkinter, micro:bit, web pages, JavaScript games and phone apps, with a picture "
                                   "for every step." % count,
                       path=path, body=body, active=BASE, jsonld=ld, extra_head=CSS, scripts=["/assets/js/club.js"]))
    return path


def studio_page(all_tracks):
    path = STUDIO
    trail = [("Home", "/"), ("Coding Club", BASE), ("Web Studio", None)]
    groups = [t for t in all_tracks if any(s.files for p in t.projects for s in p.steps)]
    starters = {"blank": {"title": "A blank page", "files": {
        "index.html": "<!DOCTYPE html>\n<html>\n  <head>\n    <title>My page</title>\n    <link rel=\"stylesheet\" "
                      "href=\"style.css\">\n  </head>\n  <body>\n    <h1>Hello!</h1>\n    <script src=\"script.js\">"
                      "</script>\n  </body>\n</html>",
        "style.css": "body {\n  font-family: Arial, sans-serif;\n}", "script.js": ""}}}
    for t in groups:
        for p in t.projects:
            first = [s for s in p.steps if s.files][0]
            starters[p.slug] = {"title": "%s: %s" % (p.label, p.title), "files": dict(first.files)}
    options = '<option value="blank">%s</option>' % esc(starters["blank"]["title"]) + "".join(
        '<optgroup label="%s">%s</optgroup>' % (esc(t.short), "".join(
            '<option value="%s">%s</option>' % (p.slug, esc(starters[p.slug]["title"])) for p in t.projects))
        for t in groups)
    body = """<div class="wrap cc-page cc-web">
  %(crumbs)s
  <header class="cc-studio-head">
    <h1>Web Studio</h1>
    <p class="cc-lead">Write HTML, CSS and JavaScript and see the result as you type.</p>
  </header>
  <div class="cc-studio" data-studio>
    <div class="cs-bar">
      <label class="cs-pick">Project <select data-cs-project>%(options)s</select></label>
      <span class="cs-btns">
        <button class="cc-btn" type="button" data-cs-run>%(play)s Run</button>
        <label class="cs-auto"><input type="checkbox" data-cs-auto checked> Run as I type</label>
        <button class="cc-btn" type="button" data-cs-download>%(down)s Download</button>
        <button class="cc-btn" type="button" data-cs-open>%(paper)s Open</button>
        <button class="cc-btn" type="button" data-cs-reset>Start again</button>
      </span>
    </div>
    <div class="cs-body">
      <div class="cs-edit">
        <div class="cs-tabs" role="tablist" aria-label="Files">
          <button type="button" role="tab" id="cs-tab-html" aria-controls="cs-panel" aria-selected="true" data-cs-tab="index.html">index.html</button>
          <button type="button" role="tab" id="cs-tab-css" aria-controls="cs-panel" aria-selected="false" data-cs-tab="style.css" tabindex="-1">style.css</button>
          <button type="button" role="tab" id="cs-tab-js" aria-controls="cs-panel" aria-selected="false" data-cs-tab="script.js" tabindex="-1">script.js</button>
        </div>
        <div class="cs-panel" id="cs-panel" role="tabpanel" aria-labelledby="cs-tab-html">
          <textarea class="cs-code" data-cs-code data-lang="html" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" aria-label="Code for index.html"></textarea>
        </div>
      </div>
      <div class="cs-view"><div class="cs-viewbar">Preview</div><iframe class="cs-frame" data-cs-frame title="Preview of your page" sandbox="allow-scripts allow-modals"></iframe></div>
    </div>
    <p class="cs-status" data-cs-status aria-live="polite"></p>
    <noscript><p>The Web Studio needs JavaScript, but you can build every project in Notepad (see <a href="/coding-club/web/#setup">getting set up</a>).</p></noscript>
  </div>
  <script type="application/json" id="cs-starters">%(starters)s</script>
</div>""" % {"crumbs": crumbs(trail), "options": options, "play": ico("i-play"), "down": ico("i-download"),
             "paper": ico("i-paper"), "starters": json.dumps(starters).replace("</", "<\\/")}
    write(path, layout(title="Web Studio: Write HTML, CSS and JavaScript", path=path, body=body, active=BASE,
                       description="Write HTML, CSS and JavaScript in three files and see your page or game change "
                                   "as you type. Free, with nothing to install, for the Coding Club web and games "
                                   "projects.",
                       jsonld=[crumbs_ld(trail)], extra_head=CSS, scripts=["/assets/js/club.js", "/assets/js/studio.js"]))
    return path


def build(register, add_search):
    all_tracks = tracks()
    for t in all_tracks:
        for p in t.projects:
            prepare(p)
    register(hub_page(all_tracks), 0.8, "monthly")
    add_search("Coding Club", BASE, "%d step by step projects: Python, micro:bit, web, games and apps"
               % sum(len(t.projects) for t in all_tracks),
               "coding club code club ks3 projects python turtle tkinter microbit micro:bit web html css javascript "
               "games game making canvas app inventor mobile apps step by step")
    for t in all_tracks:
        register(track_page(t), 0.7, "monthly")
        add_search("Coding Club: " + t.name, BASE + t.slug + "/",
                   "%s projects, then %s advanced projects"
                   % (NUMBER[len([p for p in t.projects if not p.advanced])],
                      NUMBER[len([p for p in t.projects if p.advanced])].lower())
                   if any(p.advanced for p in t.projects)
                   else "%s projects" % NUMBER[len(t.projects)],
                   "coding club " + t.name.lower() + " " + t.slug + " advanced")
        for i, p in enumerate(t.projects):
            prev = t.projects[i - 1] if i else None
            nxt = t.projects[i + 1] if i + 1 < len(t.projects) else None
            path = project_page(p, prev, nxt)
            register(path, 0.6, "monthly")
            add_search("%s (%s)" % (p.title, p.label), path, "Coding Club, " + t.short,
                       " ".join([p.title, plain(p.blurb), t.name, "coding club project"] + [plain(x) for x in p.learn]
                                ).lower())
    register(studio_page(all_tracks), 0.6, "monthly")
    add_search("Web Studio", STUDIO, "Write HTML, CSS and JavaScript and see your page or game as you type",
               "web studio html css javascript editor code playground live preview games coding club")
