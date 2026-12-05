"""Level Up Your Answer: the shared component.

One function draws the challenge at the end of a lesson's page, one the
mission card that leads to it from the lesson's notes, and one its part of
the printed sheet. The challenge's words come from content/level_up/; this
module only lays them out, so a future lesson gets the same feature by
adding a challenge for its key. static/js/levelup.js runs it, and
static/css/levelup.css styles it.

The section works without JavaScript as far as it can: the mission, the
question, the criteria, the hints and the answer box are all plain HTML.
"""
import json

from mskbuild import cat
from mskbuild.render import esc, ico

# Set this to the address of a school's own feedback server to offer
# personalised AI feedback (see the README). Empty: Pixel's self check only.
AI_URL = ""

STEPS = (("read", "Read"), ("plan", "Plan"), ("write", "Write"), ("feedback", "Feedback"), ("improve", "Improve"),
         ("done", "Level up"))

BADGE = {"explain": "Clear Explainer", "compare": "Strong Comparer", "justify": "Convincing Justifier"}

# A small mark for each skill: a lamp for explaining, scales for comparing, a
# tick in a shield for justifying.
SKILL_ART = {
    "explain": ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 '
                '10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3Z" fill="#FDE047" stroke="#7C5E10" '
                'stroke-width="1.6" stroke-linejoin="round"/></svg>'),
    "compare": ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 3v17M6 20h12M4 7h16" stroke="#0E4F5C" '
                'stroke-width="1.8" stroke-linecap="round"/><path d="M4 7l-2.5 6a2.5 2.5 0 0 0 5 0L4 7Zm16 0-2.5 6a2.5 2.5 0 0 0 5 '
                '0L20 7Z" fill="#7DD3FC" stroke="#0E4F5C" stroke-width="1.4" stroke-linejoin="round"/></svg>'),
    "justify": ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 2.5 20 5.5v6c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10v-6Z" '
                'fill="#C4B5FD" stroke="#4C1D95" stroke-width="1.5" stroke-linejoin="round"/><path d="m8.3 12 2.6 2.6 5-5.2" '
                'fill="none" stroke="#4C1D95" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'),
}


def _data(payload):
    return json.dumps(payload, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")


def section(ch, payload, where):
    """The challenge itself, at the end of a lesson's page."""
    hints = "".join('<details class="lu-hint"><summary>Hint %d</summary><p>%s</p></details>' % (i, esc(h))
                    for i, h in enumerate(ch.hints, 1))
    starters = "".join('<button type="button" class="lu-starter" data-lu-start="%s">%s</button>' % (esc(s), esc(s))
                       for s in ch.starters)
    steps = "".join('<li data-step="%s"><span class="lu-step-n" aria-hidden="true">%d</span>%s<span class="sr-only"></span></li>'
                    % (k, n, name) for n, (k, name) in enumerate(STEPS, 1))
    crit = "".join("<li>%s</li>" % esc(c.text) for c in ch.criteria)
    skill = ch.skill
    return """<section class="lu" id="level-up" aria-labelledby="lu-title"%(ai)s>
  <div class="lu-head">
    <div class="lu-coach" aria-hidden="true">%(pixel)s</div>
    <div class="lu-head-main">
      <p class="lu-kicker"><span class="lu-kicker-tag">Level Up Your Answer</span> <span class="lu-where">%(where)s</span></p>
      <h2 id="lu-title" class="lu-title"><span class="lu-title-tag">Mission</span> %(mission)s</h2>
      <p class="lu-bubble" id="lu-say" role="status">Read the mission and the three success criteria. Plan if it helps, then write.</p>
    </div>
    <div class="lu-stats">
      <p class="lu-skill"><span class="lu-skill-art">%(art)s</span><span><b>%(command)s</b> %(badge)s</span></p>
      <p class="lu-xpbox"><b data-lu-mxp>0</b> <span>XP this mission</span></p>
      <p class="lu-xpbox"><b data-lu-xp>0</b> <span>XP in total</span></p>
    </div>
  </div>
  <ol class="lu-steps" aria-label="Mission progress">%(steps)s</ol>
  <div class="lu-grid">
    <div class="lu-mission">
      <h3 class="lu-h3">The mission</h3>
      <p class="lu-scenario">%(scenario)s</p>
      <p class="lu-question"><span class="lu-cmd">%(command)s</span> %(question)s</p>
      <h3 class="lu-h3">Success criteria</h3>
      <ol class="lu-criteria">%(crit)s</ol>
    </div>
    <div class="lu-work">
      <details class="lu-plan">
        <summary>Plan your answer <span>(optional)</span></summary>
        <label for="lu-plan" class="lu-label">Jot down your ideas</label>
        <p class="lu-help-txt" id="lu-plan-help">Notes are fine. Try: point, reason, link to the scenario.</p>
        <textarea id="lu-plan" class="lu-area" rows="3" aria-describedby="lu-plan-help" spellcheck="true"></textarea>
      </details>
      <label for="lu-answer" class="lu-label lu-label-main">Your answer</label>
      <p class="lu-help-txt" id="lu-answer-help">Write in full sentences. Ask for feedback when you have finished thinking.</p>
      <textarea id="lu-answer" class="lu-area" rows="8" aria-describedby="lu-answer-help" spellcheck="true"></textarea>
      <div class="lu-help">
        <p class="lu-help-h">Help if you want it: hints never cost you anything.</p>
        %(hints)s
        <div class="lu-starters" role="group" aria-label="Sentence starters: press one to add it to your answer">
          <p class="lu-help-h">Sentence starters</p>%(starters)s
        </div>
      </div>
      <div class="lu-actions"><button type="button" class="lu-btn lu-go" data-lu-act="feedback">Get feedback</button><span class="lu-saved" aria-live="polite"></span></div>
    </div>
  </div>
  <div class="lu-out" id="lu-out"></div>
  <div class="lu-foot">
    <p><b>Saved in this browser only.</b> Your writing stays on this device and is not sent anywhere. Download it to keep a copy or to carry on using another device.</p>
    <div class="lu-row">
      <button type="button" class="lu-btn lu-quiet" data-lu-act="export">Download my work</button>
      <button type="button" class="lu-btn lu-quiet" data-lu-act="import">Load saved work</button>
      <input type="file" id="lu-import" accept="application/json,.json" hidden>
      <button type="button" class="lu-btn lu-quiet" data-lu-act="clear">Clear my Level Up work</button>
      <a class="lu-link" href="/progress/#level-up">All my missions</a>
    </div>
  </div>
  <noscript><p class="lu-nojs">Feedback and saving need JavaScript. You can still plan and write your answer here, then check it against the three success criteria yourself.</p></noscript>
  <script type="application/json" id="lu-data">%(data)s</script>
</section>""" % dict(
        ai=(' data-lu-ai="%s"' % esc(AI_URL)) if AI_URL else "",
        pixel=cat.rig(label="Pixel the robot cat, your writing coach", cls="px lu-px is-wave"),
        where=esc(where), mission=esc(ch.mission), art=SKILL_ART[skill], command=esc(ch.command),
        badge=BADGE[skill], steps=steps, scenario=esc(ch.scenario), question=esc(ch.question), crit=crit,
        hints=hints, starters=starters, data=_data(payload))


PIXEL_HEAD = ('<svg class="lu-card-art" viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
              '<circle cx="25" cy="25" r="25" fill="#FDE68A"/>'
              '<path d="M11 19 12 8l8 6M39 19l-1-11-8 6" fill="#02848B"/>'
              '<rect x="9" y="13" width="32" height="26" rx="12" fill="#02848B"/>'
              '<rect x="13" y="17" width="24" height="14" rx="7" fill="#EFE4F4"/>'
              '<circle cx="19.5" cy="24" r="3.4" fill="#2E2545"/><circle cx="30.5" cy="24" r="3.4" fill="#2E2545"/>'
              '<circle cx="20.6" cy="22.8" r="1.1" fill="#fff"/><circle cx="31.6" cy="22.8" r="1.1" fill="#fff"/>'
              '<path d="M22 34q3 2.6 6 0" fill="none" stroke="#FBF4E2" stroke-width="1.8" stroke-linecap="round"/>'
              '<path d="m36.5 37.5 3 3 6-6.5" fill="none" stroke="#7C3AED" stroke-width="2.6" stroke-linecap="round" '
              'stroke-linejoin="round"/></svg>')


def card(ch, href, heading=False):
    """The way from a lesson's notes to its mission."""
    head = '<h2 id="level-up-mission">Level Up Your Answer</h2>' if heading else ""
    return ('%s<a class="lu-card" href="%s#level-up">%s<span class="lu-card-txt"><span class="lu-card-tag">Level Up '
            'Your Answer</span><b>Mission: %s</b><span>%s %s</span></span><span class="lu-card-go">Take the '
            'mission %s</span></a>' % (head, esc(href), PIXEL_HEAD, esc(ch.mission), esc(ch.command),
                                       esc(_short(ch.question)), ico("i-arrow-right")))


def _short(q, n=90):
    """The question without its command word, cut to fit a card."""
    words = q.split()
    if words and words[0].rstrip(",") == words[0] and words[0][0].isupper():
        words[0] = words[0].lower()
    s = " ".join(words)
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " ..."


def sheet(ch):
    """The challenge on the printed sheet, and its answer key."""
    crit = "".join("<li>%s</li>" % esc(c.text) for c in ch.criteria)
    q = ('<h3>Level Up Your Answer: %s</h3><div class="st-sheet-q st-sheet-lu"><p>%s</p><p><b>%s</b> %s</p>'
         '<p class="st-sheet-hint">Success criteria:</p><ol>%s</ol>%s</div>'
         % (esc(ch.mission), esc(ch.scenario), esc(ch.command), esc(ch.question), crit, '<p class="st-line"></p>' * 10))
    ideas = "".join("<li>%s</li>" % esc(i) for i in ch.ideas)
    alts = "".join("<li>%s</li>" % esc(a) for a in ch.alternatives)
    mis = "".join("<li>%s</li>" % esc(m.text) for m in ch.misconceptions)
    k = ('<h3>Level Up Your Answer: %s</h3><p><b>Ideas a good answer uses</b></p><ul class="st-sheet-list">%s</ul>'
         '<p><b>Also right</b></p><ul class="st-sheet-list">%s</ul><p><b>Misconceptions to watch for</b></p>'
         '<ul class="st-sheet-list">%s</ul><div class="st-sheet-model"><b>Model answer</b><p>%s</p></div>'
         '<p><b>Go deeper:</b> %s</p>' % (esc(ch.mission), ideas, alts, mis, esc(ch.model), esc(ch.followup)))
    return q, k


def teaser():
    """A link from the top of a lesson's page down to its mission."""
    return ('<a class="lu-teaser" href="#level-up"><span class="lu-teaser-ico" aria-hidden="true">%s</span>'
            '<span><b>Level Up</b></span></a>' % SKILL_ART["explain"])
