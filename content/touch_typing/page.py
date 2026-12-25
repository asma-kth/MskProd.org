"""Typing Expert: the page at /typing-expert/ and its card on the home page.

The page ships the lessons, words and texts inline; static/js/typing draws the
3D keyboard and runs the lessons. Below the stage is a plain list of every
lesson, so that each one can be found, linked to and set as homework.
"""
import json

from content import touch_typing
from content.touch_typing import course
from mskbuild.render import layout, crumbs, crumbs_ld, write, esc, ico

PATH = "/typing-expert/"
TITLE = "Typing Expert: Learn to Touch Type in 3D"
LEAD = ("Free 3D typing course. Learn finger positions one key at a time, then build speed and accuracy from single "
        "words to timed paragraphs and Python.")


def home_band():
    n = touch_typing.counts()
    return """<section class="section ty-band-sec" aria-labelledby="ty-band-h">
  <div class="wrap">
    <div class="ty-band">
      <a class="ty-band-art" href="%s" tabindex="-1" aria-hidden="true"><img src="/assets/img/typing-expert.webp" width="1120" height="630" loading="lazy" decoding="async" alt=""></a>
      <div class="ty-band-text">
        <span class="eyebrow">%s 3D typing course</span>
        <h2 id="ty-band-h">Typing Expert</h2>
        <p class="lead">Learn to type fast without looking down, on a 3D keyboard that shows every finger.</p>
        <p class="ty-band-meta">%d lessons and %d tests, from your first key to timed paragraphs.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="%s">%s Start typing</a>
          <a class="btn btn-secondary" href="%s#speed">%s Test my speed</a>
        </div>
      </div>
    </div>
  </div>
</section>""" % (PATH, ico("i-keyboard"), n["lessons"], n["tests"], PATH, ico("i-play"), PATH, ico("i-timer"))


def _list():
    out = []
    for lv in course.LEVELS:
        rows = "".join('<li><a data-ty href="#%s">%s</a></li>' % (les["id"], esc(les["name"])) for les in course.lessons(lv))
        out.append('<div><h3>%s</h3><ol>%s</ol></div>' % (esc(lv["name"]), rows))
    return '<div class="ty-list">%s</div>' % "".join(out)


def page_body():
    trail = [("Home", "/"), ("Typing Expert", None)]
    data = json.dumps(touch_typing.payload(), separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    return """<div class="ty-page">
  <div id="ty" class="ty" data-screen="loading" data-size="1" tabindex="-1" role="region" aria-label="Typing Expert">
    <div class="ty-title"><h1>Typing Expert</h1><p>Learn to type fast without looking down.</p></div>
    <div class="ty-ui"><p class="ty-wait">Warming up the keyboard.</p></div>
    <div class="ty-tools" role="group" aria-label="View and sound"></div>
    <input class="ty-keys" type="text" inputmode="none" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" tabindex="-1" aria-label="Type here">
    <p class="ty-toast" role="status"></p>
    <noscript><p class="ty-wait">Typing Expert needs JavaScript to run.</p></noscript>
  </div>
  <section class="wrap ty-below" aria-labelledby="ty-list-h">
    %s
    <h2 id="ty-list-h">Every lesson</h2>
    <p>Each lesson has its own link to share, and your scores are never sent anywhere.</p>
    %s
  </section>
  <script type="application/json" id="ty-data">%s</script>
</div>""" % (crumbs(trail), _list(), data)


def build(register, add_search):
    trail = [("Home", "/"), ("Typing Expert", None)]
    n = touch_typing.counts()
    ld = [crumbs_ld(trail), {
        "@context": "https://schema.org", "@type": "LearningResource", "name": "Typing Expert", "description": LEAD,
        "learningResourceType": "Interactive course", "educationalLevel": ["Beginner", "Intermediate", "Advanced"],
        "teaches": "Touch typing", "isAccessibleForFree": True, "inLanguage": "en-GB"}]
    write(PATH, layout(title=TITLE, description=LEAD, path=PATH, body=page_body(),
                       extra_head='<link rel="stylesheet" href="/assets/css/typing.css">',
                       scripts=["/assets/js/snap.js", "/assets/js/typing.js"], jsonld=ld))
    register(PATH, 0.9, "monthly")
    add_search("Typing Expert", PATH, "%d touch typing lessons on a 3D keyboard, with speed tests and a game" % n["lessons"],
               "typing touch type keyboard fingers home row wpm words per minute accuracy speed test typing test typing game "
               "learn to type practice beginner intermediate advanced paragraphs python keyboard skills")
    for lv in course.LEVELS:
        add_search("Typing Expert: %s" % lv["name"], PATH + "#" + lv["id"], lv["line"], "typing touch type lessons " + lv["name"].lower())
