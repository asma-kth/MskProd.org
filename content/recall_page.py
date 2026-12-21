"""Recall Lab: the page at /recall-lab/ and its card on the home page.

The page ships as an empty shell with the index of every topic's bank inline;
static/js/recall.js draws the lab and fetches one topic's questions at a time
from /assets/data/recall/. The banks themselves live in content/recall and are
read and proved by mskbuild/recall.py.
"""
from mskbuild import cat
from mskbuild.levelup import PIXEL_HEAD
from mskbuild.render import layout, crumbs, crumbs_ld, write, esc, ico

TITLE = "Recall Lab: Free Retrieval Practice"
LEAD = ("Answer computing questions from memory, review what you missed, then prove you remember it. "
        "Spaced review for KS3, GCSE, A Level, Python and AI. Free, with no account.")


def _cat(x, y, size):
    """Pixel, drawn flat, placed inside a bigger picture."""
    svg = cat.flat()
    start = svg.index(">") + 1
    return ('<svg x="%d" y="%d" width="%d" height="%d" viewBox="0 0 100 100" aria-hidden="true">%s'
            % (x, y, size, size, svg[start:]))


def brain_art(cls="rl-art", label="Pixel the robot cat beside a glowing brain made of circuits"):
    """A brain made of circuits, with Pixel peeking round it."""
    return ('<svg class="%s" viewBox="0 0 340 260" role="img" aria-label="%s">'
            '<defs><radialGradient id="rlGlow" cx="50%%" cy="45%%" r="60%%"><stop offset="0" stop-color="#CDEDEF"/>'
            '<stop offset="1" stop-color="#E9DCEF" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="rlBrain" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F3EAF7"/>'
            '<stop offset="1" stop-color="#CAABD5"/></linearGradient></defs>'
            '<circle cx="152" cy="118" r="116" fill="url(#rlGlow)"/>'
            '<g class="rl-art-brain">'
            '<path d="M148 52c-14-12-38-10-48 4-16-2-30 10-30 26-12 6-16 22-9 34-8 12-4 30 10 36 2 16 18 26 34 22 '
            '8 10 26 12 36 4 4 0 7-2 7-6V58c0-2 0-4 0-6z" fill="url(#rlBrain)" stroke="#83749F" stroke-width="3" '
            'stroke-linejoin="round"/>'
            '<path d="M156 52c14-12 38-10 48 4 16-2 30 10 30 26 12 6 16 22 9 34 8 12 4 30-10 36-2 16-18 26-34 22'
            '-8 10-26 12-36 4-4 0-7-2-7-6V58c0-2 0-4 0-6z" fill="url(#rlBrain)" stroke="#83749F" stroke-width="3" '
            'stroke-linejoin="round"/>'
            '<path d="M98 84c10 0 16 6 16 14M82 118c12-2 20 4 22 14M116 152c0-10 8-16 18-16M206 84c-10 0-16 6-16 14'
            'M222 118c-12-2-20 4-22 14M188 152c0-10-8-16-18-16" fill="none" stroke="#A98BB8" stroke-width="3" '
            'stroke-linecap="round"/>'
            '<path d="M120 66v22h16M184 66v22h-16M100 138h26v14M204 138h-26v14M134 110h36" fill="none" '
            'stroke="#03969D" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
            '<g fill="#6BC4CA" stroke="#017279" stroke-width="2"><circle cx="120" cy="64" r="5"/>'
            '<circle cx="184" cy="64" r="5"/><circle cx="100" cy="138" r="5"/><circle cx="204" cy="138" r="5"/>'
            '<circle cx="134" cy="110" r="4.5"/><circle cx="170" cy="110" r="4.5"/></g></g>'
            '<g class="rl-art-spark" fill="#FDE047" stroke="#B45309" stroke-width="1.5" stroke-linejoin="round">'
            '<path d="M58 44l4 10 10 4-10 4-4 10-4-10-10-4 10-4z"/><path d="M262 36l3 7 7 3-7 3-3 7-3-7-7-3 7-3z"/>'
            '<path d="M40 176l3 6 6 3-6 3-3 6-3-6-6-3 6-3z"/></g>'
            '%s</svg>' % (cls, esc(label), _cat(222, 128, 118)))


SMALL_BRAIN = ('<svg class="stretch-cta-art" viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
               '<circle cx="25" cy="25" r="25" fill="#FDE68A"/>'
               '<path d="M24 12c-3-3-9-3-11 1-4 0-7 3-7 7-3 2-3 6-1 8-1 3 1 7 4 8 1 3 5 5 8 4 2 2 5 2 7 0z" '
               'fill="#CAABD5" stroke="#5F5478" stroke-width="1.6" stroke-linejoin="round"/>'
               '<path d="M26 12c3-3 9-3 11 1 4 0 7 3 7 7 3 2 3 6 1 8 1 3-1 7-4 8-1 3-5 5-8 4-2 2-5 2-7 0z" '
               'fill="#CAABD5" stroke="#5F5478" stroke-width="1.6" stroke-linejoin="round"/>'
               '<path d="M14 22h6v5M36 22h-6v5M18 33h5M32 33h-5" stroke="#017279" stroke-width="1.8" fill="none" '
               'stroke-linecap="round" stroke-linejoin="round"/>'
               '<circle cx="20" cy="27" r="1.8" fill="#017279"/><circle cx="30" cy="27" r="1.8" fill="#017279"/></svg>')

ROUNDS = ('<ol class="rl-steps">'
          '<li class="rl-r1"><span aria-hidden="true">\U0001F534</span> <b>Recall</b><span>Answer from memory</span></li>'
          '<li class="rl-r2"><span aria-hidden="true">\U0001F7E0</span> <b>Review</b><span>See what you missed</span></li>'
          '<li class="rl-r3"><span aria-hidden="true">\U0001F7E2</span> <b>Remember</b><span>Prove it stuck</span></li>'
          '</ol>')


def home_band(total):
    """The home page's way into Recall Lab, between the courses and the games."""
    return """<section class="section rl-home-sec" aria-labelledby="rl-home-h">
  <div class="wrap">
    <div class="rl-home">
      <figure class="rl-home-art">%s</figure>
      <div class="rl-home-text">
        <span class="eyebrow">%s Free revision tool</span>
        <h2 id="rl-home-h">Recall Lab</h2>
        <p class="lead">Answer from memory, review what you missed, then prove you remember it. Spaced review
        brings each question back just before you would forget it.</p>
        <ul class="rl-home-rounds" aria-label="Three rounds">
          <li class="rl-r1"><span aria-hidden="true">\U0001F534</span> Recall</li>
          <li class="rl-r2"><span aria-hidden="true">\U0001F7E0</span> Review</li>
          <li class="rl-r3"><span aria-hidden="true">\U0001F7E2</span> Remember</li>
        </ul>
        <p class="rl-home-meta">%s questions for every course on the site. No account and nothing to sign up for.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="/recall-lab/">%s Open Recall Lab</a>
          <a class="btn btn-secondary" href="/recall-lab/?mode=daily"><span aria-hidden="true">\U0001F525</span> Daily Challenge
            <span class="rl-due-badge" data-recall-due hidden></span></a>
        </div>
      </div>
    </div>
  </div>
</section>""" % (brain_art("rl-home-svg"), ico("i-sparkle"), "{:,}".format(total), ico("i-play"))


def topic_card(href, n, tid):
    """The way from a topic page into Recall Lab with that topic chosen."""
    return ('<h2 id="recall-lab">Recall Lab</h2>'
            '<a class="stretch-cta recall-cta" href="%s">%s<span class="stretch-cta-txt"><b>Recall Lab: %d questions '
            'on this topic</b><span>Answer from memory, review, then remember. '
            '<span class="rl-due-badge" data-recall-due="%s" hidden></span></span></span>'
            '<span class="stretch-cta-go">Recall %s</span></a>' % (esc(href), SMALL_BRAIN, n, esc(tid), ico("i-arrow-right")))


def build(register, add_search, index, total):
    import json
    trail = [("Home", "/"), ("Recall Lab", None)]
    data = json.dumps({"courses": index}, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    body = """<div class="wrap rl-page">
  %s
  <header class="rl-hero">
    <div class="rl-hero-text">
      <span class="eyebrow">%s Free revision tool</span>
      <h1>Recall Lab</h1>
      <p class="lead">Answer from memory, review what you missed, then prove you remember it.</p>
      %s
    </div>
    <figure class="rl-hero-art">%s</figure>
  </header>
  <div id="recall-app" class="rl-app" aria-live="off">
    <noscript><p class="rl-note">Recall Lab needs JavaScript to run.</p></noscript>
    <p class="rl-loading">Opening Recall Lab.</p>
  </div>
  <p id="recall-live" class="sr-only" aria-live="polite" role="status"></p>
  <section class="rl-about" aria-labelledby="rl-about-h">
    <h2 id="rl-about-h">How Recall Lab works</h2>
    <div class="rl-about-grid">
      <div><h3>Round 1: Recall</h3><p>Closed book, one question at a time. If you do not know, say so: finding the
      gaps is the point.</p></div>
      <div><h3>Round 2: Review</h3><p>Your answer beside the model answer, with the key terms picked out, why it
      is right, and the mistake people often make. Rewrite it in your own words.</p></div>
      <div><h3>Round 3: Remember</h3><p>The same questions, shuffled, with no help. Then extra practice on anything
      still missing, until you have it or decide to stop.</p></div>
      <div><h3>Spaced review</h3><p>Get a question right and it comes back after 1, 3, 7, 14 and then 30 days.
      Forget it and it comes back sooner. Your Daily Challenge collects whatever is due.</p></div>
    </div>
    <p class="rl-privacy"><b>Private to you.</b> Your answers are never saved or sent anywhere. Review dates, XP,
    streaks and badges are kept in this browser on this device only, and you can switch that off or reset it at
    any time. There is no account and no leaderboard.</p>
    <p class="rl-privacy">Most answers are marked automatically, by the same marker as every written question on
    this site. Longer answers, and any answer the marker cannot be sure about, you mark yourself against a
    checklist, and your results always show which marks are which.</p>
  </section>
  <template id="rl-pixel-art">%s</template>
  <script type="application/json" id="recall-index">%s</script>
</div>""" % (crumbs(trail), ico("i-sparkle"), ROUNDS, brain_art("rl-hero-svg"), PIXEL_HEAD, data)
    path = "/recall-lab/"
    write(path, layout(
        title=TITLE, description=LEAD, path=path, body=body,
        extra_head='<link rel="stylesheet" href="/assets/css/recall.css">',
        scripts=["/assets/js/quiz.js", "/assets/js/snap.js", "/assets/js/recall.js"],
        jsonld=[crumbs_ld(trail)]))
    register(path, 0.8, "weekly")
    add_search("Recall Lab", path,
               "Answer from memory, review, then remember: spaced retrieval practice for every course",
               "recall lab retrieval practice spaced repetition memory revision daily challenge quick recall "
               "mastery mixed timed exam recall flashcards remember review gcse a level ks3 python ai")
