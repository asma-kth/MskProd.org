"""The progress dashboard page.

The page ships empty. Everything on it is drawn in the browser from the
manifest at /assets/data/progress.json and whatever this browser has saved in
local storage, so no score ever leaves the student's own machine and there is
nothing to sign in to. The Level Up Your Answer missions get their own part,
drawn by levelup-progress.js from the same local save as the lesson pages.
"""
from mskbuild.levelup import PIXEL_HEAD
from mskbuild.render import layout, crumbs, crumbs_ld, write

LEAD = "What you have covered, your weakest topics and what to revise today."

LEVEL_UP = """<section class="lup" id="level-up" aria-labelledby="lup-h">
    <div class="lup-head">%s
      <div>
        <h2 id="lup-h">Level Up Your Answer</h2>
        <p>Your writing missions from the KS3 lessons and the OCR and AQA GCSE lessons.</p>
      </div>
    </div>
    <p class="lup-private"><b>Private to you.</b> This is saved in this browser on this device only. Nothing is sent
    anywhere and you never need to give your name. Download your work to keep it or to use another device.</p>
    <div id="lup-app"><p class="muted">Loading your missions.</p></div>
    <noscript><p class="muted">This part needs JavaScript.</p></noscript>
    <div class="lup-tools">
      <h3 class="lup-h3">Your saved work</h3>
      <div class="lu-row">
        <button type="button" class="lu-btn lu-go" data-lup="report">Download a report for my teacher</button>
        <button type="button" class="lu-btn lu-quiet" data-lup="export">Download my work</button>
        <button type="button" class="lu-btn lu-quiet" data-lup="import">Load saved work</button>
        <input type="file" id="lup-import" accept="application/json,.json" hidden>
        <button type="button" class="lu-btn lu-quiet" data-lup="clear">Clear my Level Up work</button>
      </div>
      <p class="lup-small">The report shows every answer, each revision, the feedback and any targets still open,
      with space for a teacher comment.</p>
      <p class="lup-msg" id="lup-msg" role="status"></p>
    </div>
  </section>""" % PIXEL_HEAD


def build(register, add_search):
    trail = [("Home", "/"), ("Progress", None)]
    body = """<div class="wrap">
  %s
  <header class="section-head" style="margin-bottom:var(--sp-5)">
    <h1>Your progress</h1>
  </header>
  <div id="dash" class="dash">
    <noscript><p class="muted">This page needs JavaScript.</p></noscript>
    <p class="muted">Working out where you are.</p>
  </div>
  %s
</div>""" % (crumbs(trail), LEVEL_UP)
    path = "/progress/"
    write(path, layout(
        title="Your Revision Progress", description=LEAD, path=path, body=body,
        active="/progress/",
        extra_head='<link rel="stylesheet" href="/assets/css/levelup.css">',
        scripts=["/assets/js/dashboard.js", "/assets/js/levelup.js", "/assets/js/levelup-progress.js"],
        jsonld=[crumbs_ld(trail)]))
    register(path, 0.6, "weekly")
    add_search("Your progress", path,
               "Completion, weakest topics, what to revise today and your Level Up missions",
               "progress dashboard streak spaced repetition revision plan weakest "
               "topics what to revise today level up your answer writing missions badges report")
