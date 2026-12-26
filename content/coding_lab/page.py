"""Coding Lab: the hub at /coding-lab/, one page for each lesson, and the
cards that lead to them.

Every step, picture, hint and list on a page is plain HTML made here, so a lab
can be read, printed and linked to without any script. static/js/lab.js then
shows one step at a time beside the editor, runs and marks the work, and keeps
it on the student's own device.
"""
import json

from content import coding_lab as lab
from mskbuild import markup
from mskbuild.markup import slugify
from mskbuild.render import crumbs, crumbs_ld, esc, ico, layout, write

from . import model, pictures, scratch

PATH = "/coding-lab/"
MANY = "Zero One Two Three Four Five Six Seven Eight Nine".split()[len(model.LEVELS)]
LEAD = "%s programming tasks after every Scratch and Python lesson, from step by step to an expert challenge." % MANY
SCRATCH = "https://scratch.mit.edu/projects/editor/"
TOOL = {"python": "Python", "scratch": "Scratch"}
ABOUT = {"python": "Type and run them in the page.", "scratch": "Every step has a picture."}
CREDIT = ('<p class="lab-credit">Scratch is a project of the Scratch Foundation, in collaboration with the Lifelong Kindergarten Group at the MIT Media Lab. '
          'It is available for free at <a href="https://scratch.mit.edu" rel="noopener">https://scratch.mit.edu</a>. Pictures of Scratch are used under '
          '<a href="https://creativecommons.org/licenses/by-sa/2.0/" rel="noopener">Creative Commons BY SA</a>.</p>')
NOSCRIPT = '<noscript><p class="lab-noscript">The editor needs JavaScript, so switch it on to type and run your programs here.</p></noscript>'


# ------------------------------------------------------------------ steps

def _run_pictures(task, step, code, home):
    """What the screen shows when this step's program is run."""
    out, files = [], task.files if step.given is None else step.given
    for typed in step.runs or []:
        shown, res = model.run(code, typed, files, task.seed, task.random, home)
        out.append(pictures.screen(shown, res.get("error")))
        files_after = res.get("files") or {}
    pics = '<div class="lab-screens">%s</div>' % "".join(out) if out else ""
    if step.files:
        pics += "".join(pictures.file(n, t) for n, t in (files_after if step.runs else files).items())
    return pics


def _python_step(task, level, k, home):
    step = task.steps[k - 1]
    lines = task.step_code(k)
    want = step.code if step.code is not None else (level < 2 or None)
    pics = ""
    if want == "example":
        pics += pictures.code([(x, False) for x in task.example.strip("\n").split("\n")], ticks=True)
    elif isinstance(want, str):
        pics += '<p class="lab-cap">The same idea in another program</p>' + \
            pictures.code([(x, False) for x in model.clean(want).strip("\n").split("\n")], name="example.py")
    elif want and any(new for _, new in lines):
        pics += pictures.code(lines, ticks=True)
    ran = _run_pictures(task, step, task.example if step.on == "example" else model.plain("\n".join(x for x, _ in lines)), home)
    if ran:
        n = len(step.runs or [])
        pics += '<p class="lab-cap">%s</p>%s' % ("You should see" if n == 1 else "You should see, each time" if n else "The file", ran)
    return '<p class="lab-say">%s</p>%s' % (markup.inline(step.text), pics)


def _goal(task, home):
    shown, res = model.run(task.final() if task.goal == "steps" else task.model(), task.demo, task.files, task.seed, task.random, home)
    pics = pictures.screen(shown, res.get("error"))
    if task.files or "open(" in task.model():
        pics += "".join(pictures.file(n, t) for n, t in (res.get("files") or {}).items())
    return pics


def _shot(k, alt, cap=None, lazy=True):
    """A picture of the Scratch editor, shown at half its size in pixels."""
    p = scratch.index()[k]
    return '%s<img class="lab-shot" src="%s%s" width="%d" height="%d" alt="%s"%s>' % (
        '<p class="lab-cap">%s</p>' % markup.inline(cap) if cap else "", scratch.WEB, p["file"], round(p["w"] / 2), round(p["h"] / 2), esc(alt),
        ' loading="lazy"' if lazy else "")


def _scratch_step(task, k):
    pics = scratch.step_pictures(task, k)
    # two pictures of the stage sit side by side
    pair = len(pics) == 2 and all(scratch.index()[p[0]]["w"] <= 970 and p[2] for p in pics)
    shots = "".join(("<div>%s</div>" if pair else "%s") % _shot(*p) for p in pics)
    return '<p class="lab-say">%s</p>%s' % (markup.inline(task.steps[k - 1].text), '<div class="lab-pair">%s</div>' % shots if pair else shots)


def _film(task):
    """The finished project: a still picture, and a button that plays it."""
    r, alt = scratch.recipe(task, scratch.END, task.goal)
    p = scratch.index()[scratch.key(r)]
    return ('<div class="lab-film" data-film="%s%s"><img src="%s%s" width="480" height="360" alt="%s">'
            '<button type="button" class="lab-play" hidden>%s <span>Play</span></button></div>') % (
        scratch.WEB, p["file"], scratch.WEB, p["file"].replace(".webp", "-still.webp"), esc(alt), ico("i-play"))


def _hints(task, home):
    if not task.hints:
        return ""
    rows = []
    for i, h in enumerate(task.hints, 1):
        if h.code and task.tool == "scratch":
            r, alt = scratch.hint_recipe(task, h)
            pic = _shot(scratch.key(r), alt)
        else:
            pic = pictures.code([(x, False) for x in h.code.strip("\n").split("\n")], name="example.py") if h.code else ""
            if h.run is not None:
                pic += pictures.screen(model.run(h.code, h.run, None, task.seed, None, home)[0])
        rows.append('<details class="lab-hint"><summary>%s Hint %d</summary><p>%s</p>%s</details>' % (ico("i-bulb"), i, markup.inline(h.text), pic))
    return '<div class="lab-hints">%s</div>' % "".join(rows)


def _checks(task):
    if task.tool == "scratch":      # the work is on another website, so the student ticks these
        return '<ul class="lab-checks is-hand">%s</ul>' % "".join(
            '<li><label><input type="checkbox"><span class="lab-tick" aria-hidden="true"></span><span class="lab-want">%s</span></label>'
            '<details class="lab-not"><summary>Not yet?</summary><p class="lab-tip">%s</p></details></li>'
            % (markup.inline(c.say), markup.inline(c.tip)) for c in task.checks)
    return '<ul class="lab-checks">%s</ul>' % "".join(
        '<li><span class="lab-tick" aria-hidden="true"></span><div><span>%s</span><p class="lab-tip" hidden>%s</p></div></li>'
        % (markup.inline(c.say), markup.inline(c.tip)) for c in task.checks)


def _task(the_lab, i, task, home):
    level = model.LEVELS[i]
    hand = task.tool == "scratch"
    pages = ['<li class="lab-page is-goal"><h3>What you are making</h3>%s</li>' % (_film(task) if hand else _goal(task, home))]
    if i in model.BRIEF:
        items = "".join("<li>%s</li>" % markup.inline(s.text) for s in task.steps)
        pages.append('<li class="lab-page"><h3>What it must do</h3><ol class="lab-brief">%s</ol></li>' % items)
    else:
        for k in range(1, len(task.steps) + 1):
            pages.append('<li class="lab-page"><h3>Step %d</h3>%s</li>' % (k, _scratch_step(task, k) if hand else _python_step(task, i, k, home)))
    pages.append('<li class="lab-page is-check"><h3>Done when</h3>%s</li>' % _checks(task))
    return """<section class="lab-task" id="task-%d" aria-labelledby="t%d-h">
<header class="lab-task-head"><p class="lab-level">Task %d <span>%s</span></p><h2 id="t%d-h">%s</h2><p>%s</p></header>
<ol class="lab-pages">%s</ol>%s</section>""" % (
        i + 1, i + 1, i + 1, level, i + 1, esc(task.title), markup.inline(task.mission), "".join(pages), _hints(task, home))


# ------------------------------------------------------------------- desk

def _desk():
    """The editor, empty until lab.js fills it."""
    keys = "".join('<button type="button" data-key="%s"%s>%s</button>' % (esc(k), ' aria-label="%s"' % n if n else "", esc(t)) for k, t, n in (
        ("    ", "Tab", ""), (":", ":", "colon"), ('"', '"', "speech mark"), ("(", "(", "open bracket"), (")", ")", "close bracket"),
        ("=", "=", "equals"), ("+", "+", "plus"), ("-", "-", "minus"), ("*", "*", "times"), ("/", "/", "divide"), ("<", "<", "less than"),
        (">", ">", "more than"), ("[", "[", "open square bracket"), ("]", "]", "close square bracket"), ("{", "{", "open curly bracket"),
        ("}", "}", "close curly bracket"), (",", ",", "comma"), ("_", "_", "underscore"), ("#", "#", "hash")))
    return """<section class="lab-desk" aria-label="Python editor" hidden>
<div class="lab-ed">
  <div class="lab-bar"><span class="lab-name">main.py</span>
    <span class="lab-bar-tools"><button type="button" class="lab-small" data-do="smaller" aria-label="Smaller text">A</button><button type="button" class="lab-small is-big" data-do="bigger" aria-label="Bigger text">A</button><button type="button" class="lab-small" data-do="clear">Start again</button></span>
    <button type="button" class="lab-run" data-do="run">%s <span>Run</span></button></div>
  <div class="lab-keys" role="group" aria-label="Symbols">%s</div>
  <div class="lab-code"><pre class="lab-nums" aria-hidden="true">1</pre><div class="lab-paper"><pre class="lab-ink" aria-hidden="true"></pre><textarea class="lab-type" aria-label="Your Python program" aria-describedby="lab-help" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" data-gramm="false" placeholder="Type your program here"></textarea></div></div>
  <p class="lab-toast" role="status"></p>
</div>
<div class="lab-out"><div class="lab-bar"><span class="lab-name">Screen</span><span class="lab-state" role="status"></span></div>
  <div class="lab-screen" tabindex="0" role="log" aria-label="Screen"></div>
  <div class="lab-files" hidden></div></div>
<div class="lab-acts"><button type="button" class="btn btn-primary" data-do="check">%s Check my work</button><button type="button" class="btn btn-secondary snap-btn" data-snap data-snap-own data-do="snap">%s Screenshot</button></div>
<p class="sr-only" id="lab-help">Tab moves a line in. To leave the editor, press Escape and then Tab.</p>
</section>""" % (ico("i-play"), keys, ico("i-check"), ico("i-camera"))


def _side():
    """Beside a Scratch task: the way into Scratch, and what to do at the end."""
    return """<aside class="lab-side" aria-label="Scratch">
<div class="lab-open"><a class="btn btn-primary" href="%s" target="_blank" rel="noopener">%s Open Scratch</a>
<p>It opens <b>scratch.mit.edu</b> in a new tab. You do not need an account.</p></div>
<div class="lab-end" hidden><h3>When you finish</h3>
<p>Save it: in Scratch, click <b>File</b>, then <b>Save to your computer</b>.</p>
<p>Then press Screenshot and choose the Scratch tab.</p>
<button type="button" class="btn btn-secondary snap-btn" data-snap data-snap-own data-do="snap">%s Screenshot</button>
<div class="lab-view" hidden></div></div>
</aside>""" % (SCRATCH, ico("i-external"), ico("i-camera"))


# -------------------------------------------------------------- one lab

def _strip(the_lab):
    return '<nav class="lab-strip" aria-label="The %s tasks"><ol>%s</ol></nav>' % (MANY.lower(), "".join(
        '<li><a href="#task-%d"><span class="lab-n" aria-hidden="true">%d</span><span class="lab-lv">%s</span><b>%s</b></a></li>'
        % (i, i, model.LEVELS[i - 1], esc(t.title)) for i, t in enumerate(the_lab.tasks, 1)))


def _data(the_lab, following):
    tasks = []
    for t in the_lab.tasks:
        tasks.append({"title": t.title} if t.tool == "scratch" else {"title": t.title, "checks": [c.data() for c in t.checks], "files": t.files})
    return json.dumps({"slug": the_lab.slug, "kind": the_lab.tool, "name": "Year %d %s: %s" % (the_lab.year, TOOL[the_lab.tool], the_lab.lesson),
                       "tasks": tasks, "next": following and {"url": following.url, "name": following.lesson}},
                      separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")


def lab_body(the_lab, before, after, topic, home):
    trail = [("Home", "/"), ("Coding Lab", PATH), ("%s: %s" % (TOOL[the_lab.tool], the_lab.lesson), None)]
    tasks = "\n".join(_task(the_lab, i, t, home) for i, t in enumerate(the_lab.tasks))
    ways = []
    if before:
        ways.append('<a class="lab-way" href="%s">%s<span>Lab before<b>%s</b></span></a>' % (before.url, ico("i-arrow-left"), esc(before.lesson)))
    ways.append('<a class="lab-way is-mid" href="/ks3/%s/#%s">%s<span>Back to the lesson<b>%s</b></span></a>' % (
        topic.slug, next(s.id or slugify(s.title) for s in topic.sections if s.title == the_lab.lesson), ico("i-book"), esc(topic.title)))
    if after:
        ways.append('<a class="lab-way is-next" href="%s"><span>Next lab<b>%s</b></span>%s</a>' % (after.url, esc(after.lesson), ico("i-arrow-right")))
    return """<div class="lab" data-kind="%s" data-worker="/assets/js/lab-worker.js">
<div class="lab-wrap">
%s
<header class="lab-head"><h1>%s</h1><p class="lab-tag">Year %d %s</p><p class="lab-lead">%s</p></header>
%s
<div class="lab-room">
<div class="lab-guide">%s</div>
%s
</div>
%s
<nav class="lab-ways" aria-label="More labs">%s</nav>
</div>
<script type="application/json" id="lab-data">%s</script>
</div>""" % (the_lab.tool, crumbs(trail), esc(the_lab.lesson), the_lab.year, TOOL[the_lab.tool], markup.inline(the_lab.lead), _strip(the_lab), tasks,
             _desk() if the_lab.tool == "python" else _side(), NOSCRIPT if the_lab.tool == "python" else CREDIT, "".join(ways), _data(the_lab, after))


# ------------------------------------------------------------------- hub

def hub_body():
    years = []
    for year in (7, 8, 9):
        cards = []
        for x in lab.LABS:
            if x.year != year:
                continue
            tasks = "".join("<li>%s</li>" % esc(t.title) for t in x.tasks)
            cards.append('<li><a class="lab-card is-%s" href="%s" data-lab="%s" data-tasks="%d"><span class="lab-card-tool">%s</span><b>%s</b>'
                         '<ol>%s</ol><span class="lab-card-done"></span></a></li>'
                         % (x.tool, x.url, x.slug, len(x.tasks), TOOL[x.tool], esc(x.lesson), tasks))
        years.append('<section class="lab-year" aria-labelledby="y%d"><h2 id="y%d">Year %d</h2><ul>%s</ul></section>' % (year, year, year, "".join(cards)))
    return """<div class="lab lab-hub"><div class="lab-wrap">
%s
<header class="lab-head"><h1>Coding Lab</h1><p class="lab-lead">%s</p></header>
%s
</div></div>""" % (crumbs([("Home", "/"), ("Coding Lab", None)]), LEAD, "".join(years))


def home_band():
    """The home page's way into the Coding Lab."""
    return """<section class="section" aria-labelledby="lab-band-h">
  <div class="wrap">
    <div class="ty-band is-flip">
      <div class="ty-band-text">
        <span class="eyebrow">%s Years 7, 8 and 9</span>
        <h2 id="lab-band-h">Coding Lab</h2>
        <p class="lead">%d Scratch and Python tasks, from step by step to an expert challenge.</p>
        <div class="btn-row"><a class="btn btn-primary" href="%s">%s Start coding</a></div>
      </div>
      <a class="ty-band-art" href="%s" tabindex="-1" aria-hidden="true"><img src="/assets/img/coding-lab.webp" width="1120" height="630" loading="lazy" decoding="async" alt=""></a>
    </div>
  </div>
</section>""" % (ico("i-code"), count(), PATH, ico("i-play"), PATH)


# ----------------------------------------------------------------- build

def count():
    return sum(len(x.tasks) for x in lab.LABS)


def build(register, add_search, topics, home):
    topics = {t.slug: t for t in topics}
    n = count()
    head = '<link rel="stylesheet" href="/assets/css/lab.css">'
    ld = [crumbs_ld([("Home", "/"), ("Coding Lab", None)])]
    write(PATH, layout(title="Coding Lab: Scratch and Python Tasks for KS3", path=PATH, extra_head=head, scripts=["/assets/js/lab.js"], jsonld=ld, active="/ks3/",
                       description="%d Scratch and Python programming tasks for Years 7, 8 and 9, with step by step pictures and a Python editor built in." % n,
                       body=hub_body()))
    register(PATH, 0.9, "monthly")
    add_search("Coding Lab", PATH, "%d Scratch and Python programming tasks for Years 7 to 9" % n,
               "coding lab programming tasks practice python scratch editor online ide ks3 year 7 year 8 year 9 projects challenges")
    for i, x in enumerate(lab.LABS):
        before, after = lab.LABS[i - 1] if i else None, lab.LABS[i + 1] if i + 1 < len(lab.LABS) else None
        name = "%s: %s" % (TOOL[x.tool], x.lesson)
        write(x.url, layout(
            title="%s: Year %d %s Tasks" % (x.lesson, x.year, TOOL[x.tool]), path=x.url, extra_head=head, active="/ks3/",
            description="%s %s tasks on %s for Year %d, from %s to %s. %s" % (
                MANY, TOOL[x.tool], x.lesson.lower(), x.year, x.tasks[0].title, x.tasks[-1].title, ABOUT[x.tool]),
            scripts=["/assets/js/snap.js", "/assets/js/lab.js"], body=lab_body(x, before, after, topics[x.topic], home),
            jsonld=[crumbs_ld([("Home", "/"), ("Coding Lab", PATH), (name, None)]), {
                "@context": "https://schema.org", "@type": "LearningResource", "name": "Coding Lab: %s" % name, "learningResourceType": "Programming tasks",
                "educationalLevel": "Key Stage 3, Year %d" % x.year, "teaches": x.lesson, "isAccessibleForFree": True, "inLanguage": "en-GB"}]))
        register(x.url, 0.8, "monthly")
        add_search("Coding Lab, %s" % name, x.url, "%s Year %d tasks: %s" % (MANY, x.year, ", ".join(t.title for t in x.tasks)),
                   "coding lab %s tasks practice programming editor year %d ks3" % (x.tool, x.year))


# ---------------------------------------------- cards that lead to a lab

def card(the_lab):
    """After a lesson on its topic page: the way into its tasks."""
    return ('<a class="lab-cta" href="%s" data-lab="%s" data-tasks="%d"><span class="lab-cta-art" aria-hidden="true">%s</span>'
            '<span class="lab-cta-txt"><b>Coding Lab</b><span>%s %s tasks: %s to %s</span><span class="lab-card-done"></span></span>'
            '<span class="lab-cta-go">Code it %s</span></a>') % (
        the_lab.url, the_lab.slug, len(the_lab.tasks), ico("i-code"), MANY, TOOL[the_lab.tool], esc(the_lab.tasks[0].title), esc(the_lab.tasks[-1].title), ico("i-arrow-right"))


def attach_cards(topics):
    """Give each Key Stage 3 topic the card for each of its lessons."""
    for t in topics:
        mine = {x.lesson: card(x) for x in lab.LABS if x.topic == t.slug}
        if mine:
            t.lab_cards = mine
