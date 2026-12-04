"""The practice section's pages: a hub listing every topic, and one page for
each topic with its twenty exercises, each marked by running the student's code.

An exercise's id comes from its place in its topic's list, which only ever grows
at the end, so saved code and progress stay with the right exercise. The page
shows the exercises by level, so the five stretch exercises always come last."""
import json
import os
import re

from mskbuild import markup, papercheck, render
from mskbuild.models import EQ, CodeTask, Check
from mskbuild.render import layout, crumbs, crumbs_ld, ico, esc, write, SITE_URL

from . import LEVELS, RANK, PER_TOPIC, BASE, load


class _Where:
    """papercheck names a question by its paper's slug."""

    def __init__(self, slug):
        self.slug = slug


def question(topic, n, ex):
    """An exercise as an exam question of the code kind, which quiz.js marks."""
    return EQ(stem=ex.task, marks=len(ex.checks), points=[], model=ex.explain, kind="code", label=str(n),
              code=CodeTask(starter=ex.starter, solution=ex.solution,
                            checks=[Check(text, expr) for text, expr in ex.checks],
                            wrong=list(ex.wrong), files=dict(ex.files)))


def validate():
    """Every topic has twenty exercises, the last five of them stretch exercises, and every exercise is sound."""
    problems = []
    slugs = set()
    for topic in load():
        if topic.slug in slugs:
            problems.append("practice: two topics called %s" % topic.slug)
        slugs.add(topic.slug)
        if len(topic.exercises) != PER_TOPIC:
            problems.append("practice %s: %d exercises, not %d" % (topic.slug, len(topic.exercises), PER_TOPIC))
        levels = [e.level for e in topic.exercises]
        if levels[10:] != ["core"] * 5 + ["stretch"] * 5 or "stretch" in levels[:10]:
            problems.append("practice %s: the ten added exercises must be five practice then five stretch" % topic.slug)
        titles = [e.title for e in topic.exercises]
        if len(set(titles)) != len(titles):
            problems.append("practice %s: two exercises have the same title" % topic.slug)
        for n, ex in enumerate(topic.exercises, 1):
            if ex.level not in LEVELS:
                problems.append("practice %s %d: unknown level %r" % (topic.slug, n, ex.level))
            if not ex.hints:
                problems.append("practice %s %d: no hints" % (topic.slug, n))
            if len(ex.checks) < 2:
                problems.append("practice %s %d: fewer than two checks" % (topic.slug, n))
            papercheck._check_question(_Where("practice %s exercise" % topic.slug), n - 1,
                                       question(topic, n, ex), problems)
    if problems:
        raise SystemExit("Python practice is not sound:\n  " + "\n  ".join(problems))
    return sum(len(t.exercises) for t in load())


def _harness():
    with open(os.path.join(render.ROOT, "mskbuild", "codemark.py"), encoding="utf-8") as fh:
        # JSON, because nothing inside a script element is unescaped: the text
        # has to reach Python exactly as it is in the file.
        return ('<script type="application/json" id="msk-codemark">%s</script>'
                % json.dumps(fh.read()).replace("</", "<\\/"))


def _hints(ex, qid):
    if not ex.hints:
        return ""
    return '<div class="px-hints">%s</div>' % "".join(
        '<details class="px-hint"><summary>%s</summary><div>%s</div></details>'
        % ("Hint" if len(ex.hints) == 1 else "Hint %d" % (k + 1), markup.model(h))
        for k, h in enumerate(ex.hints))


def order(topic):
    """The exercises' places in the list, in the order the page shows them."""
    return sorted(range(len(topic.exercises)), key=lambda i: (RANK[topic.exercises[i].level], i))


def exercise_html(topic, n, idx, ex):
    """One exercise, shown as number n: the code question, with its hints above the code box.
    idx, its place in the topic's list, names it for saved code and progress."""
    pid = "pp-" + topic.slug
    q = question(topic, n, ex)
    html = render._examq_html(q, idx, pid)
    # Practice words, not exam words: tests, not marks, and no examiner override.
    html = html.replace("%s Mark my answer" % ico("i-check"), "%s Check my code" % ico("i-check"), 1)
    html = html.replace('<span class="marks">%d %s</span>' % (q.marks, "mark" if q.marks == 1 else "marks"),
                        '<span class="marks">%d %s</span>' % (q.marks, "test" if q.marks == 1 else "tests"), 1)
    html = html.replace("%s Mark scheme<span" % ico("i-paper"), "%s Tests passed<span" % ico("i-check"), 1)
    html = html.replace("A program that scores full marks", "A model answer", 1)
    html = re.sub(r'<div class="self-mark">.*?</div>', "", html, count=1, flags=re.S)
    html = html.replace('<div class="xq-code"', _hints(ex, pid) + '<div class="xq-code"', 1)
    qid = "%s-e%d" % (pid, idx)
    return ('<section class="px-ex" id="ex-%d" aria-labelledby="%s-h" data-px-ex="%s">'
            '<div class="px-ex-head"><span class="px-num" aria-hidden="true">%d</span>'
            '<h2 id="%s-h"><span class="sr-only">Exercise %d: </span>%s</h2>'
            '<span class="px-level is-%s">%s</span><span class="px-solved" hidden>%s Solved</span></div>%s</section>'
            % (n, qid, qid, n, qid, n, esc(ex.title), ex.level, LEVELS[ex.level], ico("i-check"), html))


def topic_page(i, topic):
    path = BASE + topic.slug + "/"
    trail = [("Home", "/"), ("Python", "/python/"), ("Practice", BASE), (topic.title, None)]
    shown = [(i, topic.exercises[i]) for i in order(topic)]
    exercises = "".join(exercise_html(topic, n, i, ex) for n, (i, ex) in enumerate(shown, 1))
    revise = ""
    if topic.revise:
        revise = ('<p class="px-revise">%s <span>Revise: %s</span></p>'
                  % (ico("i-book"), ", ".join('<a href="%s">%s</a>' % (esc(h), esc(t)) for t, h in topic.revise)))
    prev_t = load()[i - 1] if i > 0 else None
    next_t = load()[i + 1] if i + 1 < len(load()) else None
    nav = '<nav class="px-nav" aria-label="Practice topics">%s%s</nav>' % (
        ('<a class="px-prev" href="%s%s/"><span>Previous topic</span><b>%s</b></a>'
         % (BASE, prev_t.slug, esc(prev_t.title))) if prev_t else '<a class="px-prev" href="%s"><span>Back to</span><b>All practice topics</b></a>' % BASE,
        ('<a class="px-next" href="%s%s/"><span>Next topic</span><b>%s</b></a>'
         % (BASE, next_t.slug, esc(next_t.title))) if next_t else '<a class="px-next" href="%s"><span>Back to</span><b>All practice topics</b></a>' % BASE)
    jump = "".join('<li><a href="#ex-%d"><span class="px-jn">%d</span>%s<i class="is-%s" aria-hidden="true"></i></a></li>'
                   % (n, n, esc(ex.title), ex.level) for n, (i, ex) in enumerate(shown, 1))

    body = """<div class="wrap">%s</div>
<div class="wrap px-wrap" data-practice="%s" data-px-total="%d">
  <header class="px-header">
    <h1>%s</h1>
    <div class="px-progress" aria-live="polite"><span class="px-bar"><i data-px-bar></i></span><span data-px-count>0 of %d solved</span></div>
  </header>
  <div class="px-cols">
    <div class="px-main">
      <div class="px-intro">
        %s
        <details class="px-remind"><summary>%s Python reminder</summary><div class="prose">%s</div></details>
      </div>
      <div data-exam-set>%s</div>
      %s
    </div>
    <aside class="px-aside" aria-label="Exercises">
      <div class="px-jump"><h2 class="px-h">Exercises</h2><ol>%s</ol></div>
    </aside>
  </div>
</div>%s""" % (crumbs(trail), esc(topic.slug), len(topic.exercises),
              esc(topic.title), len(topic.exercises), revise,
              ico("i-book"), markup.render(topic.reminder),
              exercises, nav, jump, _harness())

    ld = [crumbs_ld(trail), {
        "@context": "https://schema.org", "@type": "LearningResource",
        "name": "%s: Python practice" % topic.title, "description": topic.blurb,
        "url": SITE_URL + path, "learningResourceType": "Exercise",
        "educationalLevel": "GCSE and A Level", "inLanguage": "en-GB",
        "isAccessibleForFree": True, "timeRequired": "PT%dM" % topic.minutes,
        "teaches": topic.skills,
    }]
    return path, layout(title="%s: Python Practice" % topic.title,
                        description="%d Python exercises on %s, from warm ups to stretch challenges, "
                                    "each checked in your browser, with hints and model answers."
                                    % (len(topic.exercises), topic.title.lower()),
                        path=path, body=body, active="/python/", jsonld=ld,
                        extra_head='<link rel="stylesheet" href="/assets/css/practice.css">',
                        scripts=["/assets/js/pyrun.js", "/assets/js/quiz.js", "/assets/js/practice.js"])


def hub_page():
    path = BASE
    trail = [("Home", "/"), ("Python", "/python/"), ("Practice", None)]
    total = sum(len(t.exercises) for t in load())
    cards = []
    for i, t in enumerate(load()):
        cards.append('<a class="px-card" href="%s%s/" data-px-topic="%s" data-px-total="%d">'
                     '<span class="px-card-top"><span class="px-card-n">%d</span><span class="px-card-ico">%s</span></span>'
                     '<h2>%s</h2><p>%s</p>'
                     '<span class="px-card-foot"><span class="px-bar"><i></i></span><span data-px-count>%d exercises</span></span></a>'
                     % (BASE, t.slug, esc(t.slug), len(t.exercises), i + 1, ico(t.icon), esc(t.title), esc(t.short),
                        len(t.exercises)))
    body = """<div class="wrap">%s</div>
<div class="wrap px-wrap" data-practice-hub>
  <header class="px-header">
    <h1>Python Practice</h1>
    <p class="px-lead">Twenty exercises per topic, checked in your browser.</p>
  </header>
  <div class="px-cards">%s</div>
</div>""" % (crumbs(trail), "".join(cards))
    ld = [crumbs_ld(trail), {
        "@context": "https://schema.org", "@type": "LearningResource",
        "name": "Python Practice", "url": SITE_URL + path,
        "description": "%d Python coding exercises and challenges in %d topics, checked in the browser." % (total, len(load())),
        "learningResourceType": "Exercise", "educationalLevel": "KS3 to A Level", "inLanguage": "en-GB",
        "isAccessibleForFree": True,
    }]
    return path, layout(title="Python Practice: %d Coding Exercises and Challenges" % total,
                        description="%d Python coding exercises and challenges in %d topics, from variables and strings "
                                    "to recursion, OOP, stacks, queues, trees and graphs, each checked in your browser "
                                    "with hints and model answers." % (total, len(load())),
                        path=path, body=body, active="/python/", jsonld=ld,
                        extra_head='<link rel="stylesheet" href="/assets/css/practice.css">',
                        scripts=["/assets/js/practice.js"])


def build(register, add_search):
    n = validate()
    print("Python practice proved: %d topics, %d exercises; every model answer passes and every starter fails"
          % (len(load()), n))
    path, html = hub_page()
    write(path, html)
    register(path, 0.8, "monthly")
    add_search("Python Practice", path, "%d coding exercises and challenges, checked in your browser" % n,
               "python practice exercises challenges coding problems tasks " + " ".join(t.title.lower() for t in load()))
    for i, t in enumerate(load()):
        path, html = topic_page(i, t)
        write(path, html)
        register(path, 0.7, "monthly")
        add_search("%s: Python practice" % t.title, path, "%d exercises, checked in your browser" % len(t.exercises),
                   (t.title + " " + t.short + " python practice exercises " + " ".join(e.title for e in t.exercises)).lower())
