"""Stretch tasks: games for every lesson at Key Stage 3, Key Stage 4 and A Level.

A Key Stage 3 lesson is a section of a unit's topic page; at Key Stage 4 and
A Level a lesson is a whole topic. Each lesson gets a page of its own. The Quiz
Challenge has three rounds: a quiz game against the clock, short written
answers, and long written answers marked against a mark scheme. In This or
That, Pixel the cat asks questions with two answers to choose from. Memory
Match is a card game: find each word's meaning. Key Stage 4 and A Level
lessons add Sort It: drag each statement into the right box, like the tick box
tables on exam papers. Then every lesson adds three games: Code Word, where each guess at a
secret word shows which letters are right; Link Up, where twelve tiles hide
three groups of four; and Bug Hunt, where two statements are true and one has
a mistake to catch. Last come three brain games, which replay the lesson as
brain training: Odd One Out (logic), Memory Flash (memory) and Fact or Fib
(speed); content/brain_games.py builds and checks them. Then comes City
Run: a robot cat races through a neon cyber city and every lane is an answer,
twenty questions from the lesson's own tasks; content/city_run.py builds and
checks them. Next is Neon Roll: a ball rolls down an endless
neon slope, and only right answers keep it rolling; it asks City Run's
questions (content/neon_roll.py). Key Stage 3 and A Level lessons add Turbo
Street, a street race whose fifty questions are its own (content/car_race.py). Every
lesson ends with Block Arena: a first person game in three blocky 3D
maps, where the robot carrying the right answer is the one to blast and a typed
answer breaks each boss's shield (content/block_arena.py). Every game has five
levels, each harder and faster than the last, and stops now and then for a short
answer to type (content/stretch_levels.py holds the short answers and the extra
questions, words and cards the levels need). Results are
rated out of three diamonds. The games themselves are static/js/stretch.js; this module writes
the pages, a hub for each key stage, and the links from the lessons to them.

Every page also carries the whole task as plain HTML: it is what a browser
without JavaScript shows, and what prints when a teacher wants it on paper.
"""
import importlib
import json

from mskbuild import cat, markup, render, robocat
from mskbuild.render import (SITE_NAME, SITE_URL, crumbs, crumbs_ld, esc, ico, layout, write)
from mskbuild.util import slugify
from mskbuild import stretchcheck
from content import ks3
from content import ks3_stretch
from content import ks4_stretch
from content import ks5
from content import ks5_stretch
from content import brain_games
from content import city_run
from content import neon_roll
from content import car_race
from content import block_arena
from content import level_up
from content import stretch_levels
from mskbuild import levelup as lu

HUB = "/ks3/stretch/"
DESC_LIMIT = 160   # characters a search result shows; a longer description is cut mid phrase


NUMBER = {3: "three", 4: "four", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen"}


def _desc(name, texts):
    """A lesson's description: the first of texts, longest first, that fits in
    a search result after the lesson's name, or else the last and shortest."""
    for t in texts:
        full = "%s. %s%s" % (name, t[0].upper(), t[1:])
        if len(full) <= DESC_LIMIT:
            return full
    return full


def _games_text(r):
    """What a lesson's description says of its games, longest first: every
    game by name, then from the quiz to the games with bands of their own."""
    tasks = [t for t, _ in _tasks(r)]
    names = dict(TASKS)
    if not r["stretch"].words:
        return (("a quiz challenge, This or That with Pixel the cat, Memory Match and Sort It." if "sort" in tasks else
                 "a quiz challenge, This or That with Pixel the cat, and Memory Match."),
                "%s stretch games." % NUMBER[len(tasks)])
    n = NUMBER[len(tasks)]
    listed = (["a quiz"] + [names[t] for t in tasks if t not in BRAIN and t not in BANDS and t != "quiz"] +
              (["three brain games"] if "odd" in tasks else []) + [names[t] for t in tasks if t in BANDS])
    bands = [names[t] for t in tasks if t in BANDS]
    return ("%s stretch games: %s." % (n, _and(listed)),
            "%s stretch games, from a quiz to %s." % (n, _and(bands)),
            "%s stretch games, from a quiz to %s." % (n, bands[-1]),
            "%s stretch games." % n)
HUB_TITLE = "Stretch tasks"
HUB_LEAD3 = "Three tasks for every Year 7, 8 and 9 lesson."
HUB_LEAD = "%s tasks for every Year 7, 8 and 9 lesson."

HUB4 = "/ks4/stretch/"
HUB4_TITLE = "Key Stage 4 stretch tasks"
HUB5 = "/ks5/stretch/"
HUB5_TITLE = "A Level stretch tasks"

ROUNDS = [("Quiz Blitz", "blitz"), ("Quick Fire", "short"), ("Big Think", "long")]

# The tasks on a lesson's page, in the order they are offered. The key is also
# what the game and the saved results call each one. Sort It is the fourth
# task at Key Stage 4. Code Word, Link Up and Bug Hunt follow: the fourth,
# fifth and sixth at Key Stage 3, the fifth, sixth and seventh at Key Stage 4.
# The three brain games come next, in a band of their own, then City Run,
# Neon Roll, at Key Stage 3 and A Level Turbo Street, and Block Arena.
TASKS = [("quiz", "Quiz Challenge"), ("cat", "This or That"), ("match", "Memory Match"), ("sort", "Sort It"),
         ("word", "Code Word"), ("link", "Link Up"), ("bug", "Bug Hunt"),
         ("odd", "Odd One Out"), ("flash", "Memory Flash"), ("fib", "Fact or Fib"), ("run", "City Run"),
         ("roll", "Neon Roll"), ("race", "Turbo Street"), ("arena", "Block Arena")]
# City Run, Neon Roll, Turbo Street and Block Arena each have a band of their own at the end of the lobby.
BANDS = ("run", "roll", "race", "arena")
GAMES = ("word", "link", "bug")
BRAIN = ("odd", "flash", "fib")
SKILL = {"odd": "Logic", "flash": "Memory", "fib": "Speed"}

# The module that defines each Key Stage 4 course.
KS4_SOURCES = {"ks4/computer-science": "ks4_cs", "ks4/aqa-computer-science": "aqa_gcse",
               "ks4/edexcel-computer-science": "edexcel_gcse", "ks4/imedia": "ks4_imedia"}


def _tasks(r):
    """The tasks one lesson has, in the order its page offers them."""
    st = r["stretch"]
    brain = bool(st.groups and st.bugs and len(st.pairs) >= max(brain_games.FLASH_LEVELS))
    run = city_run.available(r["stage"], brain)
    has = {"sort": bool(st.sort), "word": bool(st.words), "link": bool(st.groups), "bug": bool(st.bugs),
           "odd": brain, "flash": brain, "fib": brain, "run": run, "roll": neon_roll.available(r["stage"], run),
           "race": car_race.available(r["stage"], st), "arena": block_arena.available(r["stage"], run)}
    return [t for t in TASKS if has.get(t[0], True)]


def _has_run(r):
    return any(t == "run" for t, _ in _tasks(r))


def _has_race(r):
    return any(t == "race" for t, _ in _tasks(r))


def _has_roll(r):
    return any(t == "roll" for t, _ in _tasks(r))


def _has_arena(r):
    return any(t == "arena" for t, _ in _tasks(r))


def _band_words(r):
    """What a visitor might search for to find a lesson's race and arena."""
    return ((" turbo street car race racing cars" if _has_race(r) else "")
            + (" block arena shooter first person 3d robots blaster boss" if _has_arena(r) else ""))


def _tasks_of(recs):
    """The tasks any of these lessons has: what a hub's cards make room for."""
    keys = {k for r in recs for k, _ in _tasks(r)}
    return [t for t in TASKS if t[0] in keys]


def _lu(r):
    """A lesson's Level Up Your Answer challenge: every Key Stage 3 lesson and every OCR and AQA GCSE lesson has one."""
    return level_up.for_lesson(r["key"]) if r["stage"] in ("ks3", "ks4") else None


def _lu_where(r):
    return "%s: %s" % (r["where"], brain_games.tidy(r["title"]))


def _lu_lesson(r):
    return {"title": brain_games.tidy(r["title"]), "where": r["where"], "url": r["url"], "notes": r["lesson_url"],
            "stage": r["stage"]}


def _ks4_course(slug):
    return importlib.import_module("content." + KS4_SOURCES[slug]).COURSE

# Seconds on the clock for each kind of game question, before any extra for
# code to read or a long question.
TIME = {"choice": 20, "tf": 15, "multi": 30, "order": 40, "type": 30}

SHAPES = {
    "tri": '<path d="M12 3.5 21.5 20h-19Z"/>',
    "dia": '<path d="M12 2.5 21.5 12 12 21.5 2.5 12Z"/>',
    "cir": '<circle cx="12" cy="12" r="9.5"/>',
    "sq": '<rect x="3.5" y="3.5" width="17" height="17" rx="2.5"/>',
}


# The drifting shapes behind the lobby and the game.
BG = "".join('<i class="st-s-%s"></i>' % k for k in ("tri", "cir", "sq", "dia", "cir", "tri", "dia", "sq"))


# The bug of Bug Hunt, drawn in a 50 by 50 box: a green beetle seen from above.
BUG_ART = ('<path d="M14 20 6.5 15.5M12.5 28H4.5M14.5 36l-7 5.5M36 20l7.5-4.5M37.5 28h8M35.5 36l7 5.5" fill="none" '
           'stroke="#1E293B" stroke-width="2.6" stroke-linecap="round"/>'
           '<path d="M21 9.5C20 6 18 4.5 15.5 4M29 9.5C30 6 32 4.5 34.5 4" fill="none" stroke="#1E293B" stroke-width="2.2" '
           'stroke-linecap="round"/>'
           '<circle cx="25" cy="13.5" r="7" fill="#1E293B"/>'
           '<circle cx="22" cy="12" r="1.9" fill="#fff"/><circle cx="28" cy="12" r="1.9" fill="#fff"/>'
           '<ellipse cx="25" cy="30" rx="13" ry="15.5" fill="#84CC16" stroke="#1E293B" stroke-width="2.4"/>'
           '<path d="M25 15v30" stroke="#1E293B" stroke-width="2.2"/>'
           '<circle cx="19" cy="25" r="2.6" fill="#1E293B"/><circle cx="31" cy="25" r="2.6" fill="#1E293B"/>'
           '<circle cx="18.5" cy="35" r="2.2" fill="#1E293B"/><circle cx="31.5" cy="35" r="2.2" fill="#1E293B"/>'
           '<path d="M17.5 19.5c1.5-2 3.5-3 6-3.2" fill="none" stroke="#ECFCCB" stroke-width="2" stroke-linecap="round"/>')


# The brain of the brain games band: two halves and a bolt of lightning.
BRAIN_ART = ('<svg viewBox="0 0 64 56" aria-hidden="true" focusable="false">'
             '<path d="M30 6c-4-3-11-2-13 3-5-1-10 3-9 8-5 2-6 9-2 12-2 5 2 10 7 10 1 5 7 8 12 5 2 3 5 4 5 4V6Z" '
             'fill="#F9A8D4" stroke="#1E293B" stroke-width="2.4" stroke-linejoin="round"/>'
             '<path d="M34 6c4-3 11-2 13 3 5-1 10 3 9 8 5 2 6 9 2 12 2 5-2 10-7 10-1 5-7 8-12 5-2 3-5 4-5 4V6Z" '
             'fill="#F472B6" stroke="#1E293B" stroke-width="2.4" stroke-linejoin="round"/>'
             '<path d="M17 18c3 0 5 2 5 5M13 30c3-2 7-1 8 2M23 41c0-3 2-5 5-5M47 18c-3 0-5 2-5 5M51 30c-3-2-7-1-8 2'
             'M41 41c0-3-2-5-5-5" fill="none" stroke="#1E293B" stroke-width="2" stroke-linecap="round"/>'
             '<path d="M35.5 13 27 29.5h6.5l-3.2 12.5L41 25h-6.5l3.2-12Z" fill="#FDE047" stroke="#1E293B" '
             'stroke-width="2" stroke-linejoin="round"/></svg>')

# A cut diamond, for ratings out of three. Its facets are coloured by custom
# properties, so one drawing serves lit and unlit diamonds everywhere.
GEM_FACETS = ('<path d="M2 7.5 6.5 2h3L8 7.5Z" style="fill:var(--g2,#7DD3FC)"/>'
              '<path d="M9.5 2h5L16 7.5H8Z" style="fill:var(--g1,#E0F2FE)"/>'
              '<path d="M14.5 2h3L22 7.5h-6Z" style="fill:var(--g3,#38BDF8)"/>'
              '<path d="M2 7.5h6l4 13Z" style="fill:var(--g3,#38BDF8)"/>'
              '<path d="M8 7.5h8l-4 13Z" style="fill:var(--g2,#7DD3FC)"/>'
              '<path d="M16 7.5h6l-10 13Z" style="fill:var(--g4,#0284C7)"/>'
              '<path d="M6.5 2h11L22 7.5 12 20.5 2 7.5Z" fill="none" style="stroke:var(--g5,#075985)" stroke-width="1.3" '
              'stroke-linejoin="round"/>')
GEM_DEFS = ('<svg class="st-glyphs" width="0" height="0" aria-hidden="true" focusable="false">'
            '<symbol id="st-gem" viewBox="0 0 24 22">%s</symbol></svg>' % GEM_FACETS)


def _gem(cls="st-gem"):
    return '<svg class="%s" viewBox="0 0 24 22" aria-hidden="true" focusable="false"><use href="#st-gem"></use></svg>' % cls


def _round_icon(kind):
    """The drawn picture on each round's card."""
    if kind == "blitz":
        cells = [("tri", "#D7263D", "#fff", 0, 0), ("dia", "#1F5FD1", "#fff", 26, 0),
                 ("cir", "#F2B705", "#1F1A05", 0, 26), ("sq", "#1E7B34", "#fff", 26, 26)]
        inner = "".join('<g transform="translate(%d %d)"><rect width="24" height="24" rx="6" fill="%s"/>'
                        '<g transform="translate(4 4) scale(.67)" fill="%s">%s</g></g>' % (x, y, c, ink, SHAPES[s])
                        for s, c, ink, x, y in cells)
        return '<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">%s</svg>' % inner
    if kind == "short":
        return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
                '<rect x="3" y="6" width="44" height="30" rx="9" fill="#FDE68A" stroke="#1E293B" stroke-width="2.4"/>'
                '<path d="M13 36 9 45 21 36Z" fill="#FDE68A" stroke="#1E293B" stroke-width="2.4" stroke-linejoin="round"/>'
                '<path d="M12 16h18M12 25h12" stroke="#1E293B" stroke-width="3" stroke-linecap="round"/>'
                '<path d="M33 27 41 12l4 2-8 15-5 2Z" fill="#F97316" stroke="#1E293B" stroke-width="2" stroke-linejoin="round"/>'
                '</svg>')
    return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
            '<path d="M25 7a13 13 0 0 0-7.5 23.6c1.6 1.2 2.5 2.8 2.5 4.6V37h10v-1.8c0-1.8.9-3.4 2.5-4.6A13 13 0 0 0 25 7Z" '
            'fill="#C4B5FD" stroke="#1E293B" stroke-width="2.4" stroke-linejoin="round"/>'
            '<path d="M20 41h10M21.5 45h7" stroke="#1E293B" stroke-width="2.6" stroke-linecap="round"/>'
            '<path d="M21 20c1-3 3-4.5 5.5-4.5" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'
            '<path d="M5 20H1.5M48.5 20H45M9 6.5 6.5 4M41 6.5 43.5 4M25 2.5V0" stroke="#F59E0B" stroke-width="2.6" '
            'stroke-linecap="round"/></svg>')


def _task_icon(task):
    """The drawn picture on each task's card: the quiz's four shapes, Pixel's
    head for This or That, two playing cards for Memory Match, two boxes for
    Sort It, a board of letter tiles for Code Word, four joined tiles for Link
    Up and a beetle for Bug Hunt."""
    if task == "quiz":
        return _round_icon("blitz")
    if task == "cat":
        head = cat.flat(head_only=True, cls="st-cat-head")
        return head.replace(' role="img" aria-label="Pixel the robot cat"', ' aria-hidden="true" focusable="false"')
    if task == "word":
        # A board of letter tiles: two guesses closing in, then the word found.
        rows = [("#64748B", "#F59E0B", "#64748B"), ("#F59E0B", "#16A34A", "#64748B"), ("#16A34A", "#16A34A", "#16A34A")]
        tiles = "".join('<rect x="%d" y="%d" width="13" height="13" rx="3.2" fill="%s" stroke="#1E293B" stroke-width="1.8"/>'
                        % (3.5 + 15 * c, 3.5 + 15 * r, colour) for r, row in enumerate(rows) for c, colour in enumerate(row))
        return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">%s'
                '<path d="M7.2 40.2l2.3 2.3 4-4.4M22.2 40.2l2.3 2.3 4-4.4M37.2 40.2l2.3 2.3 4-4.4" fill="none" stroke="#fff" '
                'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>' % tiles)
    if task == "link":
        # Four tiles that belong together, joined by a ring, with a tick where they meet.
        return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
                '<path d="M14 14h22v22H14Z" fill="none" stroke="#F59E0B" stroke-width="4" stroke-linejoin="round"/>'
                '<rect x="5" y="5" width="18" height="18" rx="4.5" fill="#DC2626" stroke="#1E293B" stroke-width="2.2"/>'
                '<rect x="27" y="5" width="18" height="18" rx="4.5" fill="#DC2626" stroke="#1E293B" stroke-width="2.2"/>'
                '<rect x="5" y="27" width="18" height="18" rx="4.5" fill="#DC2626" stroke="#1E293B" stroke-width="2.2"/>'
                '<rect x="27" y="27" width="18" height="18" rx="4.5" fill="#DC2626" stroke="#1E293B" stroke-width="2.2"/>'
                '<path d="M10 14h8M32 14h8M10 36h8M32 36h8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>'
                '<circle cx="25" cy="25" r="6.5" fill="#FDE047" stroke="#1E293B" stroke-width="2.2"/>'
                '<path d="M22 25.2l2.2 2.2 3.9-4.2" fill="none" stroke="#1E293B" stroke-width="2.2" stroke-linecap="round" '
                'stroke-linejoin="round"/></svg>')
    if task == "bug":
        return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">%s</svg>' % BUG_ART)
    if task == "race":
        return RACE_ICON
    if task == "arena":
        return ARENA_ICON
    if task == "odd":
        # Three violet tiles that match, and one amber tile that does not, tipped out of line.
        same = "".join('<rect x="%d" y="%d" width="19" height="19" rx="5" fill="#7C3AED" stroke="#1E293B" stroke-width="2.2"/>'
                       '<circle cx="%.1f" cy="%.1f" r="4.6" fill="#fff"/>' % (x, y, x + 9.5, y + 9.5)
                       for x, y in ((4, 4), (4, 27), (27, 27)))
        return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">%s'
                '<g transform="rotate(14 36.5 13)"><rect x="27" y="3.5" width="19" height="19" rx="5" fill="#F59E0B" '
                'stroke="#1E293B" stroke-width="2.2"/><path d="M36.5 8.2l5 8.6h-10Z" fill="#fff"/></g>'
                '<path d="M25 22.5l1 2.2 2.2 1-2.2 1-1 2.2-1-2.2-2.2-1 2.2-1Z" fill="#FDE047" stroke="#1E293B" '
                'stroke-width=".9"/></svg>' % same)
    if task == "flash":
        # A card face down, and one turned over in a flash.
        return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
                '<g transform="rotate(-10 17 26)"><rect x="5" y="10" width="23" height="31" rx="5" fill="#0891B2" '
                'stroke="#1E293B" stroke-width="2.2"/><rect x="9" y="14" width="15" height="23" rx="3" fill="none" '
                'stroke="#fff" stroke-opacity=".55" stroke-width="1.6" stroke-dasharray="3 2"/></g>'
                '<g transform="rotate(9 33 25)"><rect x="21" y="9" width="23" height="31" rx="5" fill="#fff" '
                'stroke="#1E293B" stroke-width="2.2"/><path d="M34.5 13.5 27 26h5.2l-2.6 9.5 8.4-13.6h-5.7Z" '
                'fill="#FDE047" stroke="#1E293B" stroke-width="1.7" stroke-linejoin="round"/></g>'
                '<path d="M44.5 7.5l3-3M46 13.5h3.5M40.5 3.5 41.5.8" stroke="#F59E0B" stroke-width="2.4" '
                'stroke-linecap="round"/></svg>')
    if task == "fib":
        # A statement card with a red fib stamp and a green fact stamp.
        return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
                '<rect x="5" y="3.5" width="40" height="27" rx="6" fill="#fff" stroke="#1E293B" stroke-width="2.2"/>'
                '<path d="M11.5 11.5h27M11.5 17.5h21M11.5 23.5h14" stroke="#1E293B" stroke-width="2.6" stroke-linecap="round"/>'
                '<circle cx="14" cy="38.5" r="9" fill="#DC2626" stroke="#1E293B" stroke-width="2.2"/>'
                '<path d="M10.6 35.1l6.8 6.8M17.4 35.1l-6.8 6.8" stroke="#fff" stroke-width="2.8" stroke-linecap="round"/>'
                '<circle cx="36" cy="38.5" r="9" fill="#16A34A" stroke="#1E293B" stroke-width="2.2"/>'
                '<path d="M31.8 38.7l3 3 5.4-5.8" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" '
                'stroke-linejoin="round"/></svg>')
    if task == "run":
        # The silver robot cat's head at speed, a neon arch behind it: tall
        # ears with panels of cyan lights, and goggles with pixel eyes.
        return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
                '<path d="M30 48V24a9 9 0 0 1 18 0v24" fill="none" stroke="#E879F9" stroke-width="3"/>'
                '<path d="M33.5 48V25a5.5 5.5 0 0 1 11 0v23" fill="none" stroke="#22D3EE" stroke-width="2"/>'
                '<path d="M1.5 22h5M0.5 29h5.5M1.5 36h4.5" stroke="#22D3EE" stroke-width="2.6" stroke-linecap="round"/>'
                '<path d="M10.5 25 11.8 5Q12.4 3 14.2 4.4L24.5 14Z" fill="#D5D8EA" stroke="#2A2D4A" stroke-width="2" '
                'stroke-linejoin="round"/>'
                '<path d="M13.6 20.5 14.3 8.8 20.8 14.6Z" fill="#67E8F9"/>'
                '<path d="M39.5 25 38.2 5Q37.6 3 35.8 4.4L25.5 14Z" fill="#D5D8EA" stroke="#2A2D4A" stroke-width="2" '
                'stroke-linejoin="round"/>'
                '<path d="M36.4 20.5 35.7 8.8 29.2 14.6Z" fill="#67E8F9"/>'
                '<path d="M14.6 18.6h3M14.6 15.6h4.2M14.8 12.6h3M35.4 18.6h-3M35.4 15.6h-4.2M35.2 12.6h-3" stroke="#0E7490" '
                'stroke-width=".9" stroke-dasharray="1 1"/>'
                '<ellipse cx="25" cy="29.5" rx="17" ry="14.5" fill="#CDD0E3" stroke="#2A2D4A" stroke-width="2.2"/>'
                '<path d="M12.5 22.5Q25 14.5 37.5 22.5" fill="none" stroke="#8A8EAE" stroke-width="1.6"/>'
                '<ellipse cx="18" cy="19.6" rx="5" ry="2" fill="#F4F5FB" opacity=".8"/>'
                '<circle cx="18.6" cy="30.5" r="6.4" fill="#5A5F86" stroke="#2A2D4A" stroke-width="1.6"/>'
                '<circle cx="18.6" cy="30.5" r="4.4" fill="#071420"/>'
                '<circle cx="31.4" cy="30.5" r="6.4" fill="#5A5F86" stroke="#2A2D4A" stroke-width="1.6"/>'
                '<circle cx="31.4" cy="30.5" r="4.4" fill="#071420"/>'
                '<path d="M16.6 28.2v4.6M20.6 28.2v4.6M16.6 30.5h4M29.4 28.2v4.6M33.4 28.2v4.6M29.4 30.5h4" stroke="#67E8F9" '
                'stroke-width="1.4" stroke-linecap="round"/>'
                '<path d="M23.6 37.2h2.8L25 38.8Z" fill="#3B3346" stroke="#3B3346" stroke-width="1" stroke-linejoin="round"/>'
                '<path d="M12.5 37.5 6 36.5M12.5 39.5 6.5 41M37.5 37.5 44 36.5M37.5 39.5 43.5 41" stroke="#7A7E9E" '
                'stroke-width="1" stroke-linecap="round"/>'
                '</svg>')
    if task == "roll":
        # A glowing pink ball on a neon slope that runs away into the dark.
        return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
                '<rect x="1" y="1" width="48" height="48" rx="12" fill="#09020A"/>'
                '<path d="M5 47 20.5 17h9L45 47Z" fill="#1A0612"/>'
                '<path d="M5 47 20.5 17h9L45 47M8.8 39.6h32.4M12.75 32h24.5M16.7 24.3h16.6M23.5 17l-5.17 30M26.5 17l5.17 30" '
                'fill="none" stroke="#FF2E9A" stroke-width="1.3" stroke-linejoin="round"/>'
                '<circle cx="25" cy="31" r="10.5" fill="#FF2E9A" opacity=".25"/>'
                '<circle cx="25" cy="31" r="7.6" fill="#FF2E9A"/>'
                '<path d="M17.5 32.4a7.6 7.6 0 0 0 15 0Z" fill="#B3105F" opacity=".7"/>'
                '<circle cx="22.4" cy="28.2" r="3" fill="#FF8FCB"/>'
                '<ellipse cx="22" cy="27.4" rx="1.7" ry="1" fill="#fff" transform="rotate(-30 22 27.4)"/>'
                '<path d="M17.8 30.6q7.2 2.6 14.4 0" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="1"/>'
                '<circle cx="25" cy="31" r="7.6" fill="none" stroke="#FFD9EE" stroke-width=".9"/>'
                '<path d="M40 6.5l1 2.2 2.2 1-2.2 1-1 2.2-1-2.2-2.2-1 2.2-1Z" fill="#FFD9EE"/></svg>')
    if task == "sort":
        return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
                '<path d="M2.5 30h19.5l-2.3 16.5H4.8Z" fill="#F97316" stroke="#1E293B" stroke-width="2.2" stroke-linejoin="round"/>'
                '<path d="M28 30h19.5l-2.3 16.5H30.3Z" fill="#1F5FD1" stroke="#1E293B" stroke-width="2.2" stroke-linejoin="round"/>'
                '<path d="M7 35.5h10.5M32.5 35.5H43" stroke="#fff" stroke-opacity=".65" stroke-width="2" stroke-linecap="round"/>'
                '<g transform="rotate(-12 21 13)"><rect x="9" y="4" width="24" height="17" rx="3.5" fill="#fff" '
                'stroke="#1E293B" stroke-width="2.2"/><path d="M14 10h14M14 15h9" stroke="#1E293B" stroke-width="2.4" '
                'stroke-linecap="round"/></g>'
                '<path d="M34 15.5c5.5 0 8.4 3.8 8.4 9.4" fill="none" stroke="#16A34A" stroke-width="3" stroke-linecap="round"/>'
                '<path d="M38.4 22.6l4 4.4 4-4.4" fill="none" stroke="#16A34A" stroke-width="3" stroke-linecap="round" '
                'stroke-linejoin="round"/></svg>')
    return ('<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
            '<g transform="rotate(-11 17 27)"><rect x="4" y="9" width="25" height="33" rx="5" fill="#1F5FD1" '
            'stroke="#1E293B" stroke-width="2.2"/><rect x="8" y="13" width="17" height="25" rx="3" fill="none" '
            'stroke="#fff" stroke-opacity=".5" stroke-width="1.6" stroke-dasharray="3 2"/>'
            '<path d="M13.4 21.6a3.6 3.6 0 1 1 5 3.3c-1.1.5-1.6 1.2-1.6 2.4" fill="none" stroke="#fff" stroke-width="2.6" '
            'stroke-linecap="round"/><circle cx="16.8" cy="31.4" r="1.6" fill="#fff"/></g>'
            '<g transform="rotate(9 33 25)"><rect x="21" y="8" width="25" height="33" rx="5" fill="#fff" '
            'stroke="#1E293B" stroke-width="2.2"/><path d="M26.5 17h14M26.5 23h10M26.5 29h12" stroke="#1E293B" '
            'stroke-width="2.6" stroke-linecap="round"/></g>'
            '<circle cx="40" cy="40" r="7.5" fill="#16A34A" stroke="#fff" stroke-width="2.2"/>'
            '<path d="M36.4 40.2l2.5 2.5 4.6-4.8" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" '
            'stroke-linejoin="round"/></svg>')


# City Run's picture: a robot cat dashing along the tracks of the neon city,
# past a train and on towards the tunnel, for its band in the lobby and the
# start of a run.
RUN_ART = ('<img class="st-run-shot" src="/assets/img/city-run-scene.jpg" width="1440" height="772" alt="" '
           'loading="lazy" decoding="async">')

# Neon Roll's picture: the ball rolling into a leaning turn between towers lit
# with neon signs of Pixel the cat, drawn by static/js/neonroll.js itself, for
# its band in the lobby and the start of a run.
ROLL_ART = ('<img class="st-roll-shot" src="/assets/img/neon-roll-slope.jpg" width="1440" height="772" alt="" '
            'loading="lazy" decoding="async">')
# Turbo Street's picture: three cars racing down a palm lined boulevard at
# sunset towards a gantry of answers, drawn by static/js/carrace.js itself.
RACE_ART = ('<img class="st-race-shot" src="/assets/img/turbo-street.jpg" width="1440" height="772" alt="" '
            'loading="lazy" decoding="async">')
# A silver car with blue stripes, from behind, for its card, its link and the hubs.
RACE_CAR = ('<path d="M6 10.5h38" stroke="#1E293B" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M6 10.5h38" stroke="#E2E8F0" stroke-width="2.6" stroke-linecap="round"/>'
            '<rect x="3.5" y="6" width="5" height="10" rx="1.6" fill="#1F63E0" stroke="#1E293B" stroke-width="1.2"/>'
            '<rect x="41.5" y="6" width="5" height="10" rx="1.6" fill="#1F63E0" stroke="#1E293B" stroke-width="1.2"/>'
            '<path d="M16 12v6M34 12v6" stroke="#1E293B" stroke-width="2.2"/>'
            '<rect x="7" y="37" width="8" height="8" rx="2" fill="#1E293B"/><rect x="35" y="37" width="8" height="8" rx="2" fill="#1E293B"/>'
            '<path d="M7 40V28.5l5.5-7.5h25l5.5 7.5V40Z" fill="#D4DAE2" stroke="#1E293B" stroke-width="2" stroke-linejoin="round"/>'
            '<path d="M14.5 26.5l3.4-4.5h14.2l3.4 4.5Z" fill="#1E293B"/>'
            '<path d="M22.5 21.5V40M27.5 21.5V40" stroke="#1F63E0" stroke-width="3"/>'
            '<circle cx="12.5" cy="31.5" r="2.6" fill="#EF4444" stroke="#1E293B" stroke-width="1.1"/>'
            '<circle cx="18" cy="31.5" r="2.6" fill="#EF4444" stroke="#1E293B" stroke-width="1.1"/>'
            '<circle cx="32" cy="31.5" r="2.6" fill="#EF4444" stroke="#1E293B" stroke-width="1.1"/>'
            '<circle cx="37.5" cy="31.5" r="2.6" fill="#EF4444" stroke="#1E293B" stroke-width="1.1"/>'
            '<path d="M30.5 42.5q1.5 3.2 0 6M34.5 42.5q1.5 3.2 0 6" stroke="#38BDF8" stroke-width="2" fill="none" stroke-linecap="round"/>')
RACE_ICON = '<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">%s</svg>' % RACE_CAR
RACE_TEASER = ('<svg class="st-race-teaser-car" viewBox="0 0 50 50" aria-hidden="true" focusable="false">'
               '<rect width="50" height="50" rx="25" fill="#2A1458"/><g transform="translate(5 5) scale(.8)">%s</g></svg>' % RACE_CAR)
# Block Arena's picture: the view over a blaster at three robots carrying
# answers, taken from the game itself.
ARENA_ART = ('<img class="st-arena-shot" src="/assets/img/block-arena.jpg" width="1440" height="772" alt="" '
             'loading="lazy" decoding="async">')
# A robot carrying the letter A, in the corners of a sight, for its card, its link and the hubs.
ARENA_SIGHT = ('<rect x="1" y="1" width="48" height="48" rx="12" fill="#10263F"/>'
               '<path d="M6 15V6h9M35 6h9v9M44 35v9h-9M15 44H6v-9" fill="none" stroke="#FDE047" stroke-width="2.8"/>'
               '<rect x="23.6" y="6.5" width="2.8" height="4" fill="#0B1220"/><rect x="22.6" y="4.4" width="4.8" height="3.4" fill="#2F9BFF"/>'
               '<rect x="14" y="10" width="22" height="16" fill="#F4F7FC"/><rect x="12" y="14" width="2" height="7" fill="#2F9BFF"/>'
               '<rect x="36" y="14" width="2" height="7" fill="#2F9BFF"/><rect x="16.5" y="13" width="17" height="10" fill="#0B1220"/>'
               '<rect x="19.5" y="15.6" width="3" height="4.4" fill="#7DF3FF"/><rect x="27.5" y="15.6" width="3" height="4.4" fill="#7DF3FF"/>'
               '<rect x="14.5" y="27" width="21" height="16" fill="#2F9BFF"/><rect x="10" y="27.6" width="4" height="12" fill="#F4F7FC"/>'
               '<rect x="36" y="27.6" width="4" height="12" fill="#F4F7FC"/><rect x="18.5" y="29.2" width="13" height="12" fill="#0B1220"/>'
               '<path d="M21.6 39.6v-6.2l1.8-1.8h3.2l1.8 1.8v6.2M21.6 36h6.8" fill="none" stroke="#fff" stroke-width="2.2"/>')
ARENA_ICON = '<svg viewBox="0 0 50 50" aria-hidden="true" focusable="false">%s</svg>' % ARENA_SIGHT
ARENA_TEASER = ('<svg class="st-arena-teaser-sight" viewBox="0 0 50 50" aria-hidden="true" focusable="false">%s</svg>'
                % ARENA_SIGHT)
# The ball on its own, for the link to Neon Roll at the top of the lobby.
ROLL_BALL = ('<svg class="st-roll-teaser-ball" viewBox="0 0 40 40" aria-hidden="true" focusable="false">'
             '<circle cx="20" cy="20" r="19" fill="#09020A"/><circle cx="20" cy="20" r="13" fill="#FF2E9A"/>'
             '<path d="M7.2 21.6a13 13 0 0 0 25.6 0Z" fill="#B3105F" opacity=".7"/>'
             '<circle cx="16" cy="15.5" r="5" fill="#FF8FCB"/>'
             '<ellipse cx="15.2" cy="14.2" rx="2.8" ry="1.6" fill="#fff" transform="rotate(-30 15.2 14.2)"/>'
             '<path d="M7.6 18.6q12.4 4.6 24.8 0" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="1.4"/>'
             '<circle cx="20" cy="20" r="13" fill="none" stroke="#FFD9EE" stroke-width="1.2"/></svg>')


def ks3_records():
    """Every Key Stage 3 stretch task in teaching order, with what its pages need to know."""
    topics = {t.slug: (u, t) for u in ks3.COURSE.units for t in u.topics}
    out = []
    for slug, lessons in ks3_stretch.units():
        unit, topic = topics[slug]
        for n, st in enumerate(lessons, 1):
            sec = next(s for s in topic.sections if s.title == st.lesson)
            url = "%s%s/lesson-%d/" % (HUB, slug, n)
            rec = {
                "stage": "ks3", "stretch": st, "topic": topic, "unit": unit, "n": n, "title": st.lesson,
                "key": "%s/%d" % (slug, n), "url": url,
                "lesson_url": "/ks3/%s/#%s" % (slug, sec.id or slugify(sec.title)),
                "year": unit.title,
                "kicker": [unit.title, "%s %s" % (topic.spec, topic.title), "Lesson %d" % n],
                "where": "%s %s, lesson %d" % (topic.spec, topic.title, n),
                "trail": [("Home", "/"), ("Key Stage 3", "/ks3/"), (HUB_TITLE, HUB),
                          (topic.title, "%s#%s" % (HUB, slug)), ("Lesson %d" % n, None)],
                "hub": HUB, "active": "/ks3/", "level": "Key Stage 3, %s" % unit.title,
                "course_name": ks3.COURSE.title, "course_url": "/ks3/",
            }
            rec["desc"] = _desc("%s (%s, lesson %d)" % (st.lesson, topic.title, n), _games_text(rec))
            out.append(rec)
    return out


def _topic_records(stage, hub, courses, course_of):
    """Stretch tasks where a lesson is a whole topic, Key Stage 4 or A Level,
    course by course in teaching order."""
    level = {"ks4": "Key Stage 4", "ks5": "Key Stage 5"}[stage]
    out = []
    for key, slug, name, lessons in courses:
        course = course_of(slug)
        topics = {t.slug: (u, t) for u in course.units for t in u.topics}
        order = list(topics)
        unknown = [st.lesson for st in lessons if st.lesson not in topics]
        if unknown:
            raise SystemExit("content/%s_stretch: %s has no topic called %s" % (stage, slug, ", ".join(unknown)))
        for n, st in enumerate(sorted(lessons, key=lambda st: order.index(st.lesson)), 1):
            unit, topic = topics[st.lesson]
            # A GCSE topic is named with its board; an A Level one with its specification code too
            ref = (course.board, topic.spec) if stage == "ks4" else (course.board, course.code + " " + topic.spec)
            rec = {
                "stage": stage, "stretch": st, "topic": topic, "unit": unit, "n": n, "title": topic.title,
                "course": course, "ckey": key, "cname": name,
                "key": "%s/%s/%s" % (stage, key, topic.slug), "url": "%s%s/%s/" % (hub, key, topic.slug),
                "lesson_url": "/%s/%s/" % (slug, topic.slug),
                "kicker": [name, unit.title],
                "where": "%s %s" % (course.code, topic.spec),
                "trail": [("Home", "/"), (course.short, "/%s/" % slug), (HUB_TITLE, "%s#%s" % (hub, key)),
                          (topic.title, None)],
                "hub": hub, "active": "/%s/" % slug, "level": "%s, %s" % (level, name),
                "course_name": course.title, "course_url": "/%s/" % slug,
            }
            rec["desc"] = _desc(topic.title if topic.title.startswith(topic.spec)
                                else "%s (%s %s)" % ((topic.title,) + ref), _games_text(rec))
            out.append(rec)
    return out


def ks4_records():
    """Every Key Stage 4 stretch task, course by course in teaching order."""
    return _topic_records("ks4", HUB4, ks4_stretch.courses(), _ks4_course)


def ks5_records():
    """Every A Level stretch task, in teaching order."""
    return _topic_records("ks5", HUB5, ks5_stretch.courses(), lambda slug: ks5.COURSE)


def records():
    """Every stretch task on the site: Key Stage 3, then Key Stage 4, then A Level."""
    return ks3_records() + ks4_records() + ks5_records()


def attach_links():
    """Link the lessons to their stretch tasks, before the topic pages are built.

    A Key Stage 3 lesson ends with a link to its own; a Key Stage 4 or A Level
    topic closes with one, and its course's page gets a button to the hub."""
    recs = records()
    for r in recs:
        ch = _lu(r)
        if r["stage"] == "ks3":
            links = getattr(r["topic"], "stretch", None)
            if links is None:
                links = r["topic"].stretch = {}
            links[r["stretch"].lesson] = (r["url"], r["n"])
            if ch:
                cards = getattr(r["topic"], "levelup_cards", None)
                if cards is None:
                    cards = r["topic"].levelup_cards = {}
                cards[r["stretch"].lesson] = lu.card(ch, r["url"])
        else:
            if ch:
                r["topic"].levelup_card = lu.card(ch, r["url"], heading=True)
            r["topic"].stretch_all = r["url"]
            r["topic"].stretch_games = len(_tasks(r))
            r["course"].extra_cta = ("Stretch tasks", "%s#%s" % (r["hub"], r["ckey"]), "i-target")
    for stage, link in (("ks4", ("KS4 stretch tasks", HUB4)), ("ks5", ("A Level stretch tasks", HUB5))):
        if any(r["stage"] == stage for r in recs) and link not in render.PRACTISE_LINKS:
            render.PRACTISE_LINKS.append(link)


def check():
    """Prove every task, and that every lesson has one: every Key Stage 3
    lesson, and every lesson of a published Key Stage 4 or A Level course."""
    units = ks3_stretch.units()
    topics = {t.slug: t for u in ks3.COURSE.units for t in u.topics}
    stretchcheck.validate(units, topics)
    have = {(slug, st.lesson) for slug, lessons in units for st in lessons}
    missing = []
    for u in ks3.COURSE.units:
        for t in u.topics:
            for s in t.sections:
                if (t.slug, s.title) not in have and (t.slug, s.title) not in ks3_stretch.NOT_LESSONS:
                    missing.append("%s: %s" % (t.slug, s.title))
    if ks3_stretch.GAMES_COMPLETE:
        missing += ["%s: %s has no Code Word, Link Up and Bug Hunt" % (slug, st.lesson)
                    for slug, lessons in units for st in lessons if not st.words]
    lessons4, topics4 = [], {}
    for key, slug, name, lessons in ks4_stretch.courses():
        course = _ks4_course(slug)
        mine = [t.slug for u in course.units for t in u.topics]
        topics4.update({(slug, t.slug): t for u in course.units for t in u.topics})
        lessons4 += [(slug, st) for st in lessons]
        if ks4_stretch.complete(slug):
            done = {st.lesson for st in lessons}
            missing += ["%s: %s" % (slug, t) for t in mine if t not in done and (slug, t) not in ks4_stretch.NOT_LESSONS]
        if ks4_stretch.games_complete(slug):
            missing += ["%s: %s has no Code Word, Link Up and Bug Hunt" % (slug, st.lesson)
                        for st in lessons if not st.words]
    for key, slug, name, lessons in ks5_stretch.courses():
        mine = [t.slug for u in ks5.COURSE.units for t in u.topics]
        topics4.update({(slug, t.slug): t for u in ks5.COURSE.units for t in u.topics})
        lessons4 += [(slug, st) for st in lessons]
        if ks5_stretch.complete(slug):
            done = {st.lesson for st in lessons}
            missing += ["%s: %s" % (slug, t) for t in mine if t not in done and (slug, t) not in ks5_stretch.NOT_LESSONS]
            missing += ["%s: %s has no Code Word, Link Up and Bug Hunt" % (slug, st.lesson)
                        for st in lessons if not st.words]
    stretchcheck.validate_ks4(lessons4, topics4)
    brain = brain_games.check(records())
    if brain:
        raise SystemExit("The brain games failed their checks:\n  " + "\n  ".join(brain))
    run = city_run.check(records(), _has_run)
    if run:
        raise SystemExit("City Run failed its checks:\n  " + "\n  ".join(run))
    roll = neon_roll.check(records(), _has_roll, _has_run)
    if roll:
        raise SystemExit("Neon Roll failed its checks:\n  " + "\n  ".join(roll))
    race = car_race.check(records(), _has_race, ks3_stretch.RACE_COMPLETE)
    if race:
        raise SystemExit("Turbo Street failed its checks:\n  " + "\n  ".join(race))
    arena = block_arena.check(records(), _has_arena)
    if arena:
        raise SystemExit("Block Arena failed its checks:\n  " + "\n  ".join(arena))
    levels = stretch_levels.check(records)
    if levels:
        raise SystemExit("The stretch levels failed their checks:\n  " + "\n  ".join(levels))
    return missing


# ------------------------------------------------------------------ payload

def _code(code, lang):
    if not code:
        return ""
    if lang in ("python", "pseudo"):
        return markup._highlight(code.strip("\n"), lang)
    return esc(code.strip("\n"))


def _seconds(b):
    t = b.time or TIME[b.kind]
    if not b.time:
        if b.code:
            t += 10 + 5 * max(0, b.code.count("\n") - 3)
        if len(b.q) > 140:
            t += 5
    return t


def _blitz(b):
    d = {"k": b.kind, "q": markup.inline(b.q), "x": markup.inline(b.explain), "t": _seconds(b)}
    if b.code:
        d["c"] = _code(b.code, b.lang)
    if b.kind in ("choice", "multi", "order"):
        d["o"] = [markup.inline(o) for o in b.options]
    if b.kind == "multi":
        d["n"] = b.n
    if b.kind == "tf":
        d["a"] = bool(b.answer)
    if b.kind == "type":
        d["a"] = list(b.accept)
    return d


def _written(w):
    d = {"q": markup.inline(w.q), "m": w.marks, "cmd": w.command,
         "p": [{"t": markup.inline(p.text), "a": p.any} for p in w.points],
         "model": markup.model(w.model)}
    if w.frame:
        d["f"] = list(w.frame)
    if w.code:
        d["c"] = _code(w.code, w.lang)
    return d


def _pick(p):
    d = {"q": markup.inline(p.q), "r": markup.inline(p.right), "w": markup.inline(p.wrong), "x": markup.inline(p.why)}
    if p.code:
        d["c"] = _code(p.code, p.lang)
    return d


def payload(r, nxt):
    st = r["stretch"]
    d = {
        # Inside the games a title is written without dashes, as all game text is
        "key": r["key"], "lesson": brain_games.tidy(r["title"]), "where": r["where"],
        "back": r["lesson_url"],
        "next": {"t": brain_games.tidy(nxt["title"]), "u": nxt["url"]} if nxt else None,
        "blitz": [_blitz(b) for b in st.blitz],
        "short": [_written(w) for w in st.short],
        "long": [_written(w) for w in st.long],
        "picks": [_pick(p) for p in st.picks],
        "pairs": [{"a": markup.inline(p.a), "b": markup.inline(p.b)} for p in st.pairs],
        "pn": list(st.pair_names),
    }
    if st.sort:
        d["sort"] = {"p": markup.inline(st.sort.prompt), "b": [markup.inline(b) for b in st.sort.bins],
                     "i": [{"t": markup.inline(i.text), "b": i.bin, "x": markup.inline(i.why)} for i in st.sort.items]}
    if st.words:
        d["words"] = [{"w": w.word, "c": markup.inline(w.clue)} for w in st.words]
    if st.groups:
        d["link"] = [{"n": markup.inline(g.name), "t": [markup.inline(t) for t in g.tiles]} for g in st.groups]
    if st.bugs:
        d["bugs"] = [{"t": [markup.inline(t) for t in b.truths], "b": markup.inline(b.bug), "x": markup.inline(b.fix)}
                     for b in st.bugs]
    if any(t == "odd" for t, _ in _tasks(r)):
        # Odd One Out: for each group, the tiles of other groups that may be the odd one out among three of its tiles
        d["odd"] = [[[g, t] for g, t in ok] for ok in brain_games.odd_intruders(r["key"], st)]
        # Fact or Fib: every statement it may deal, whether it is true, and the fix or explanation
        d["fib"] = [{"s": markup.inline(t), "t": 1 if ok else 0, "x": markup.inline(why)}
                    for t, ok, why in brain_games.fib_deck(st)]
        # Memory Flash: its question, the cards at each level, and the pairs it plays
        fp = brain_games.flash_pairs(r["key"], st)
        d["flash"] = {"q": brain_games.flash_ask(st), "l": brain_games.flash_levels(len(fp)),
                      "p": [{"a": markup.inline(a), "b": markup.inline(b)} for a, b in fp]}
    if _has_run(r):
        # City Run: the quiz's and This or That's questions it may ask, the right
        # answer first, and how many of each kind a run asks. Its statements and
        # pairs are Fact or Fib's and Memory Flash's, above.
        def opt(t):
            return markup.inline(t)
        d["run"] = {
            "c": [dict({"q": opt(q), "o": [opt(right)] + [opt(w) for w in wrongs], "x": opt(why)},
                       **({"c": _code(code, lang)} if code else {}))
                  for q, right, wrongs, why, code, lang in city_run.choices(st)],
            "p": [dict({"q": opt(q), "o": [opt(right), opt(wrong)], "x": opt(why)},
                       **({"c": _code(code, lang)} if code else {}))
                  for q, right, wrong, why, code, lang in city_run.picks(st)],
            "n": city_run.QUESTIONS, "mix": [list(m) for m in city_run.MIX], "d": list(city_run.DISTRICTS),
        }
    if _has_roll(r):
        # Neon Roll asks City Run's questions, above: all it needs is how many
        # right answers win two and three diamonds
        d["roll"] = {"g": list(neon_roll.GOALS)}
    if _has_race(r):
        # Turbo Street's own questions, each with its right answer first, how many a
        # Sprint and a lap ask, how many laps a Grand Prix runs, and the share of
        # right answers that wins two and three diamonds
        d["race"] = {"q": [[markup.inline(t) for t in item] for item in st.race], "s": car_race.SPRINT,
                     "laps": car_race.LAPS, "g": list(car_race.GOALS)}
    if _has_arena(r):
        # Block Arena: its three maps and the kind of rival, and which of City
        # Run's questions, Memory Flash's pairs and Fact or Fib's statements,
        # above, its robots carry (c: a question and the answers short enough;
        # p: This or That's), the pairs whose term can be typed and what is
        # accepted, the questions to type at a boss, how many maps a run has
        # and questions a map has, and the right answers that win two and
        # three diamonds
        def typed(item):
            out = {"q": markup.inline(item["q"]), "a": item["a"], "x": markup.inline(item["x"]), "k": item["k"]}
            if item.get("c"):
                out["c"] = _code(item["c"], item["lang"])
            return out
        d["arena"] = {"m": list(block_arena.ROUTE[block_arena.theme(r)]), "r": block_arena.RIVALS[block_arena.theme(r)],
                      "c": [[i, fit] for i, fit in block_arena.choices(st)],
                      "p": block_arena.picks(st), "k": [[i, a] for i, a in block_arena.terms(r["key"], st)],
                      "y": [typed(item) for item in block_arena.typed(st)],
                      "l": block_arena.LEVELS, "w": block_arena.WAVES, "g": list(block_arena.GOALS)}
    # the levels: short answers for every game, and more pairs, words and choices for the harder ones
    d.update(stretch_levels.payload(r, records, _code))
    return d


# -------------------------------------------------------------- the sheet

def _sheet_code(code, lang):
    return '<pre class="st-sheet-code"><code>%s</code></pre>' % _code(code, lang) if code else ""


def _sheet(r):
    """The whole task as a worksheet, with its answers after it."""
    st = r["stretch"]
    qs, keys = [], []
    for i, b in enumerate(st.blitz, 1):
        body = ""
        if b.kind in ("choice", "multi"):
            body = '<ul class="st-sheet-opts">%s</ul>' % "".join(
                "<li><span class=\"st-box\"></span><span>%s</span></li>" % markup.inline(o) for o in _sheet_order(b))
            if b.kind == "multi":
                body = '<p class="st-sheet-hint">Tick %d.</p>' % b.n + body
        elif b.kind == "tf":
            body = '<ul class="st-sheet-opts st-sheet-tf"><li><span class="st-box"></span>True</li><li><span class="st-box"></span>False</li></ul>'
        elif b.kind == "order":
            body = ('<p class="st-sheet-hint">Number these 1 to %d.</p><ul class="st-sheet-opts">%s</ul>'
                    % (len(b.options), "".join("<li><span class=\"st-box\"></span><span>%s</span></li>" % markup.inline(o)
                                               for o in _sheet_order(b))))
        else:
            body = '<p class="st-line"></p>'
        qs.append('<li class="st-sheet-q"><p>%s</p>%s%s</li>' % (markup.inline(b.q), _sheet_code(b.code, b.lang), body))
        if b.kind == "choice":
            ans = markup.inline(b.options[0])
        elif b.kind == "multi":
            ans = "; ".join(markup.inline(o) for o in b.options[:b.n])
        elif b.kind == "tf":
            ans = "True" if b.answer else "False"
        elif b.kind == "order":
            ans = " &rarr; ".join(markup.inline(o) for o in b.options)
        else:
            ans = esc(b.accept[0])
        keys.append("<li><b>%s</b> %s</li>" % (ans, markup.inline(b.explain)))

    def written(items, lines):
        out, key = [], []
        for w in items:
            out.append('<li class="st-sheet-q"><p>%s <span class="st-sheet-marks">[%d mark%s]</span></p>%s%s</li>'
                       % (markup.inline(w.q), w.marks, "" if w.marks == 1 else "s", _sheet_code(w.code, w.lang),
                          '<p class="st-line"></p>' * lines))
            key.append('<li><ul class="st-sheet-ms">%s</ul><div class="st-sheet-model"><b>Model answer</b>%s</div></li>'
                       % ("".join("<li>%s</li>" % markup.inline(p.text) for p in w.points), markup.model(w.model)))
        return "".join(out), "".join(key)

    sq, sk = written(st.short, 3)
    lq, lk = written(st.long, 9)

    picks, pick_keys = [], []
    for p in st.picks:
        two = [p.right, p.wrong] if _seed(p.q) % 2 else [p.wrong, p.right]
        picks.append('<li class="st-sheet-q"><p>%s</p>%s<ul class="st-sheet-opts st-sheet-tf">%s</ul></li>'
                     % (markup.inline(p.q), _sheet_code(p.code, p.lang),
                        "".join('<li><span class="st-box"></span><span>%s</span></li>' % markup.inline(o) for o in two)))
        pick_keys.append("<li><b>%s</b> %s</li>" % (markup.inline(p.right), markup.inline(p.why)))

    # Meanings in a fixed order in which none sits beside its own word.
    n_pairs = len(st.pairs)
    mixed = sorted(range(n_pairs), key=lambda i: _seed(st.pairs[i].b))
    order = next((mixed[r:] + mixed[:r] for r in range(n_pairs)
                  if all(i != k for k, i in enumerate(mixed[r:] + mixed[:r]))),
                 [(k + 1) % n_pairs for k in range(n_pairs)])
    letters = "ABCDEFGH"
    rows = "".join('<tr><td><b>%s</b> %s</td><td><b>%d</b> %s</td></tr>'
                   % (letters[k], markup.inline(st.pairs[k].a), n + 1, markup.inline(st.pairs[i].b))
                   for n, (k, i) in enumerate(zip(range(len(st.pairs)), order)))
    match_key = "".join("<li><b>%s %d</b> %s: %s</li>" % (letters[k], order.index(k) + 1, markup.inline(p.a), markup.inline(p.b))
                        for k, p in enumerate(st.pairs))
    word, meaning = (_in_sentence(n) for n in st.pair_names)
    sort_q, sort_k = _sheet_sort(st.sort) if st.sort else ("", "")
    if st.words:
        games_q, games_k = _sheet_games(st)
        sort_q, sort_k = sort_q + games_q, sort_k + games_k
    if any(t == "odd" for t, _ in _tasks(r)):
        brain_q, brain_k = _sheet_brain(r)
        sort_q, sort_k = sort_q + brain_q, sort_k + brain_k
    short_q, short_k = _sheet_shorts(r)
    sort_q, sort_k = sort_q + short_q, sort_k + short_k
    if _has_race(r):
        race_q, race_k = _sheet_race(st)
        sort_q += race_q
        sort_k += race_k
    if _lu(r):
        lu_q, lu_k = lu.sheet(_lu(r))
        sort_q += lu_q
        sort_k += lu_k
    return """<section class="st-sheet" id="st-sheet" aria-labelledby="st-sheet-title">
  <h2 id="st-sheet-title">%s: the questions</h2>
  <h3>Quiz Challenge, round 1: Quiz Blitz</h3><ol class="st-sheet-list">%s</ol>
  <h3>Quiz Challenge, round 2: Quick Fire</h3><ol class="st-sheet-list">%s</ol>
  <h3>Quiz Challenge, round 3: Big Think</h3><ol class="st-sheet-list">%s</ol>
  <h3>This or That: tick the right answer</h3><ol class="st-sheet-list">%s</ol>
  <h3>Memory Match: match each %s to its %s</h3>
  <table class="st-sheet-match"><thead><tr><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table>
  %s
  <details class="st-key" id="st-key">
    <summary>Answers</summary>
    <h3>Round 1: Quiz Blitz</h3><ol class="st-sheet-list">%s</ol>
    <h3>Round 2: Quick Fire</h3><ol class="st-sheet-list">%s</ol>
    <h3>Round 3: Big Think</h3><ol class="st-sheet-list">%s</ol>
    <h3>This or That</h3><ol class="st-sheet-list">%s</ol>
    <h3>Memory Match</h3><ul class="st-sheet-list st-sheet-pairs">%s</ul>
    %s
  </details>
</section>""" % (esc(r["title"]), "".join(qs), sq, lq, "".join(picks), esc(word), esc(meaning),
                 esc(st.pair_names[0]), esc(st.pair_names[1]), rows, sort_q,
                 "".join(keys), sk, lk, "".join(pick_keys), match_key, sort_k)


def _sheet_shorts(r):
    """The games' short answers on paper: four easy, four harder and four hard,
    each with a line to write on, and the model answers for the key."""
    qs = stretch_levels.on_paper(r, records)
    q = "".join('<li class="st-sheet-q"><p>%s</p><p class="st-line"></p></li>' % x["q"] for x in qs)
    key = "".join("<li><b>%s</b>%s</li>" % (x["m"], " " + x["x"] if x.get("x") else "") for x in qs)
    return ('<h3>Short answers: they get harder</h3><ol class="st-sheet-list">%s</ol>' % q,
            '<h3>Short answers</h3><ol class="st-sheet-list">%s</ol>' % key)


def _sheet_race(st):
    """Turbo Street's fifty questions for the sheet, each with its three
    answers in a fixed shuffled order to tick, and the right ones for the key."""
    qs, ks = [], []
    for n, (q, right, w1, w2) in enumerate(st.race):
        order = [right, w1, w2]
        k = _seed(q) % 3
        order = order[k:] + order[:k]
        qs.append('<li>%s<ul class="st-sheet-opts">%s</ul></li>'
                  % (markup.inline(q), "".join('<li><span class="st-box"></span><span>%s</span></li>' % markup.inline(o)
                                              for o in order)))
        ks.append("<li>%s</li>" % markup.inline(right))
    return (('<h3>Turbo Street: %d race questions</h3><p class="st-sheet-hint">Tick the right answer.</p>'
             '<ol class="st-sheet-list">%s</ol>'
             % (len(st.race), "".join(qs))),
            '<h3>Turbo Street</h3><ol class="st-sheet-list">%s</ol>' % "".join(ks))


def _sheet_sort(so):
    """Sort It on paper: a table with a box to tick in each row, as GCSE papers set it."""
    order = sorted(range(len(so.items)), key=lambda i: _seed(so.items[i].text))
    head = "".join('<th scope="col">%s</th>' % markup.inline(b) for b in so.bins)
    tick = '<td class="st-sheet-tick"><span class="st-box"></span></td>' * len(so.bins)
    rows = "".join("<tr><td>%s</td>%s</tr>" % (markup.inline(so.items[i].text), tick) for i in order)
    q = ('<h3>Sort It: tick one box in each row</h3><p class="st-sheet-hint">%s</p>'
         '<table class="st-sheet-sort"><thead><tr><th scope="col">Statement</th>%s</tr></thead><tbody>%s</tbody></table>'
         % (markup.inline(so.prompt), head, rows))
    key = ('<h3>Sort It</h3><ol class="st-sheet-list">%s</ol>'
           % "".join("<li><b>%s</b> %s %s</li>" % (markup.inline(so.bins[so.items[i].bin]), markup.inline(so.items[i].text),
                                                  markup.inline(so.items[i].why)) for i in order))
    return q, key


def _sheet_games(st):
    """Code Word, Link Up and Bug Hunt on paper: a clue and a box for each
    letter, twelve tiles to copy into three groups, and a box to tick beside
    the statement that is wrong."""
    words = "".join('<li class="st-sheet-q"><p>%s <span class="st-sheet-marks">(%d letters)</span></p>'
                    '<p class="st-letters" aria-hidden="true">%s</p></li>'
                    % (markup.inline(w.clue), len(w.word), "<span></span>" * len(w.word)) for w in st.words)
    word_key = "".join("<li><b>%s</b> %s</li>" % (esc(w.word), markup.inline(w.clue)) for w in st.words)

    tiles = sorted((t for g in st.groups for t in g.tiles), key=_seed)
    n, each = len(st.groups), len(st.groups[0].tiles)
    rows = "".join('<tr><th scope="row">Group %d</th><td></td><td></td></tr>' % (k + 1) for k in range(n))
    link = ('<p class="st-sheet-hint">Sort these %d tiles into %d groups of %d and write what links each group.</p>'
            '<ul class="st-sheet-tiles">%s</ul>'
            '<table class="st-sheet-link"><thead><tr><th scope="col">Group</th><th scope="col">The %d tiles</th>'
            '<th scope="col">What links them</th></tr></thead><tbody>%s</tbody></table>'
            % (len(tiles), n, each, "".join("<li>%s</li>" % markup.inline(t) for t in tiles), each, rows))
    link_key = "".join("<li><b>%s</b> %s</li>" % (markup.inline(g.name), "; ".join(markup.inline(t) for t in g.tiles))
                       for g in st.groups)

    bugs, bug_key = [], []
    for b in st.bugs:
        three = sorted(list(b.truths) + [b.bug], key=_seed)
        bugs.append('<li class="st-sheet-q"><ul class="st-sheet-opts">%s</ul></li>'
                    % "".join('<li><span class="st-box"></span><span>%s</span></li>' % markup.inline(t) for t in three))
        bug_key.append("<li><b>%s</b> %s</li>" % (markup.inline(b.bug), markup.inline(b.fix)))

    q = ('<h3>Code Word: write the word that fits each clue</h3><ol class="st-sheet-list">%s</ol>'
         '<h3>Link Up: find the three groups</h3>%s'
         '<h3>Bug Hunt: tick the statement that is wrong</h3>'
         '<p class="st-sheet-hint">In each set, two statements are true and one has a mistake in it.</p>'
         '<ol class="st-sheet-list">%s</ol>'
         % (words, link, "".join(bugs)))
    key = ('<h3>Code Word</h3><ol class="st-sheet-list">%s</ol>'
           '<h3>Link Up</h3><ul class="st-sheet-list st-sheet-pairs">%s</ul>'
           '<h3>Bug Hunt: the wrong statement, and why</h3><ol class="st-sheet-list">%s</ol>'
           % (word_key, link_key, "".join(bug_key)))
    return q, key


def _sheet_brain(r):
    """The brain games on paper: six odd ones out to circle, a word to write
    for each meaning from memory, and twelve statements to mark fact or fib.
    The choices are fixed by the lesson, so a printout always matches its key."""
    st = r["stretch"]
    intruders = brain_games.odd_intruders(r["key"], st)
    usable = [b for b, ok in enumerate(intruders) if ok]
    rounds, seen = [], set()
    k = 0
    while len(rounds) < 6 and k < 60:
        b = usable[k % len(usable)]
        seed = _seed("%s odd %d" % (r["key"], k))
        k += 1
        keep = [i for i in range(len(st.groups[b].tiles)) if i != seed % len(st.groups[b].tiles)]
        g, t = intruders[b][(seed // 7) % len(intruders[b])]
        key = (b, tuple(keep), g, t)
        if key in seen:
            continue
        seen.add(key)
        four = [st.groups[b].tiles[i] for i in keep] + [st.groups[g].tiles[t]]
        rounds.append((b, g, st.groups[g].tiles[t], sorted(four, key=_seed)))
    odd_q = "".join('<li class="st-sheet-q"><ul class="st-sheet-opts st-sheet-four">%s</ul>'
                    '<p class="st-sheet-hint">What links the other three?</p><p class="st-line"></p></li>'
                    % "".join('<li><span class="st-box"></span><span>%s</span></li>' % markup.inline(x) for x in four)
                    for _, _, _, four in rounds)
    odd_k = "".join("<li><b>%s</b> is the odd one out: it goes with %s. The other three: %s.</li>"
                    % (markup.inline(t), markup.inline(st.groups[g].name), markup.inline(st.groups[b].name))
                    for b, g, t, _ in rounds)

    word, meaning = (_in_sentence(n) for n in st.pair_names)
    fp = sorted(brain_games.flash_pairs(r["key"], st), key=lambda p: _seed(p[1]))
    flash_q = "".join('<li class="st-sheet-q"><p>%s</p><p class="st-line"></p></li>' % markup.inline(b) for _, b in fp)
    flash_k = "".join("<li><b>%s</b> %s</li>" % (markup.inline(a), markup.inline(b)) for a, b in fp)

    deck = brain_games.fib_deck(st)
    fibs = sorted((x for x in deck if not x[1]), key=lambda x: _seed(x[0]))[:brain_games.FIB_MAX_FIBS]
    facts = sorted((x for x in deck if x[1]), key=lambda x: _seed(x[0]))[:brain_games.FIB_DEAL - len(fibs)]
    dealt = sorted(fibs + facts, key=lambda x: _seed("fib " + x[0]))
    fib_q = "".join('<li class="st-sheet-q"><p>%s</p><ul class="st-sheet-opts st-sheet-tf"><li><span class="st-box">'
                    '</span>Fact</li><li><span class="st-box"></span>Fib</li></ul></li>' % markup.inline(t)
                    for t, _, _ in dealt)
    fib_k = "".join("<li><b>%s</b> %s%s</li>" % ("Fact" if ok else "Fib", markup.inline(t),
                                                 (" <i>The fix:</i> %s" % markup.inline(why)) if not ok else "")
                    for t, ok, why in dealt)
    q = ('<h3>Brain game: Odd One Out</h3><p class="st-sheet-hint">Tick the odd one out in each set and write '
         'what links the other three.</p><ol class="st-sheet-list">%s</ol>'
         '<h3>Brain game: Memory Flash, on paper</h3><p class="st-sheet-hint">%s</p>'
         '<ol class="st-sheet-list">%s</ol>'
         '<h3>Brain game: Fact or Fib</h3><p class="st-sheet-hint">Tick Fact if the statement is true and Fib if it '
         'is not.</p><ol class="st-sheet-list">%s</ol>' % (odd_q, esc(brain_games.flash_ask(st)), flash_q, fib_q))
    key = ('<h3>Odd One Out</h3><ol class="st-sheet-list">%s</ol>'
           '<h3>Memory Flash</h3><ol class="st-sheet-list">%s</ol>'
           '<h3>Fact or Fib</h3><ol class="st-sheet-list">%s</ol>' % (odd_k, flash_k, fib_k))
    return q, key


def _in_sentence(name):
    """A card label inside a sentence: Tag reads as tag, but CSS stays CSS."""
    return name if name.isupper() else name.lower()


def _seed(text):
    import hashlib
    return int(hashlib.sha256(text.encode("utf-8")).hexdigest(), 16)


def _sheet_order(b):
    """A fixed, deterministic order for options on paper, never the written one."""
    opts = list(b.options)
    seed = _seed(b.q)
    shifted = opts[seed % len(opts):] + opts[:seed % len(opts)]
    if b.kind == "order" and shifted == opts:
        shifted = opts[1:] + opts[:1]
    return shifted


# -------------------------------------------------------------- the pages

def _lobby(r):
    st = r["stretch"]
    counts = {"blitz": "%d questions against the clock" % len(st.blitz),
              "short": "%d short answers" % len(st.short),
              "long": "%d long answers" % len(st.long)}
    rounds = "".join(
        '<li class="st-round st-round-%s"><span class="st-round-ico">%s</span>'
        '<span class="st-round-txt"><b>%s</b><span>%s</span></span></li>'
        % (kind, _round_icon(kind), name, counts[kind]) for name, kind in ROUNDS)
    word, meaning = (_in_sentence(n) for n in st.pair_names)

    def each(minutes):
        return "%d levels, about %d minutes each" % (stretch_levels.LEVELS, minutes)
    about = {
        "quiz": ("Beat four computer players, then write short and long answers.", each(20)),
        "cat": ("Pick the right answer of two.", each(4)),
        "match": ("Match each %s to its %s." % (word, meaning), each(4)),
        "sort": ("Sort each statement into the right box.", each(4)),
        "word": ("Guess the secret words.", each(4)),
        "link": ("Find the %d groups of %d." % (len(st.groups), len(st.groups[0].tiles) if st.groups else 0),
                 each(3)),
        "bug": ("Find the statement with the mistake.", each(4)),
        "odd": ("Spot the odd one out.", each(3)),
        "flash": ("Remember the cards, then find each one from its clue.",
                  each(4)),
        "fib": ("Fact or fib? Decide fast.", each(3)),
        "run": ("Skate through the gate with the right answer.", each(6)),
        "roll": ("Roll through the gate with the right answer.", "%d levels, endless" % stretch_levels.LEVELS),
        "race": ("Drive under the right answer.", "%d levels, %d questions" % (stretch_levels.LEVELS, car_race.PER_LESSON)),
        "arena": ("Blast the robot carrying the right answer.", each(6)),
    }
    tasks = _tasks(r)

    def card(task, name, tag, h):
        return """<div class="st-task st-task-%(t)s" role="group" aria-labelledby="st-t-%(t)s">
        <div class="st-task-head"><span class="st-task-art" data-st-art="%(t)s" aria-hidden="true">%(art)s</span><span class="st-task-n">%(tag)s</span></div>
        <%(h)s id="st-t-%(t)s">%(name)s</%(h)s>
        <p class="st-task-sum">%(sum)s</p>
        %(rounds)s<p class="st-task-time">%(clock)s %(time)s</p>
        <p class="st-best" data-st-best="%(t)s" hidden></p>
        <button class="st-start" type="button" data-st-start="%(t)s">%(play)s Play<span class="sr-only"> %(name)s</span></button>
      </div>""" % dict(t=task, tag=tag, h=h, name=name, art=_task_icon(task), sum=esc(about[task][0]), time=about[task][1],
                       rounds='<ol class="st-rounds">%s</ol>' % rounds if task == "quiz" else "",
                       clock=ico("i-clock"), play=ico("i-play"))
    main = [t for t in tasks if t[0] not in BRAIN and t[0] not in BANDS]
    cards = [card(task, name, "Task %d" % n, "h2") for n, (task, name) in enumerate(main, 1)]
    brain = [t for t in tasks if t[0] in BRAIN]
    band = ""
    if brain:
        band = """<section class="st-brain" aria-labelledby="st-brain-h">
    <div class="st-brain-head">
      <span class="st-brain-ico" aria-hidden="true">%s</span>
      <div><h2 id="st-brain-h">Brain games</h2></div>
      <span class="st-brain-gems" aria-hidden="true">%s</span>
    </div>
    <div class="st-tasks st-brain-tasks" data-n="%d">
      %s
    </div>
  </section>""" % (BRAIN_ART, _gem("st-gem is-on") * 3, len(brain),
                   "\n      ".join(card(task, name, SKILL[task], "h3") for task, name in brain))
    run = teaser = ""
    if any(t == "run" for t, _ in tasks):
        run = """<section class="st-run-band st-task-run" id="st-run" aria-labelledby="st-run-h">
    <div class="st-run-art" aria-hidden="true">%s</div>
    <div class="st-run-body">
      <h2 class="st-run-tag" id="st-run-h"><span class="st-run-ico" data-st-art="run">%s</span>The final challenge</h2>
      <h3 id="st-t-run">City Run</h3>
      <p class="st-task-sum">%s</p>
      <p class="st-task-time">%s %s</p>
      <p class="st-best" data-st-best="run" hidden></p>
      <button class="st-start" type="button" data-st-start="run">%s Play<span class="sr-only"> City Run</span></button>
    </div>
  </section>""" % (RUN_ART, _task_icon("run"), esc(about["run"][0]),
                   ico("i-clock"), about["run"][1], ico("i-play"))
        teaser = ('\n    <a class="st-run-teaser" href="#st-run">%s<span><b>City Run</b></span></a>'
                  % robocat.head(cls="rc rc-head-only st-run-teaser-cat"))
    roll = ""
    if any(t == "roll" for t, _ in tasks):
        roll = """<section class="st-roll-band st-task-roll" id="st-roll" aria-labelledby="st-roll-h">
    <div class="st-roll-art" aria-hidden="true">%s</div>
    <div class="st-roll-body">
      <h2 class="st-roll-tag" id="st-roll-h"><span class="st-roll-ico" data-st-art="roll">%s</span>Bonus challenge</h2>
      <h3 id="st-t-roll">Neon Roll</h3>
      <p class="st-task-sum">%s</p>
      <p class="st-task-time">%s %s</p>
      <p class="st-best" data-st-best="roll" hidden></p>
      <button class="st-start" type="button" data-st-start="roll">%s Play<span class="sr-only"> Neon Roll</span></button>
    </div>
  </section>""" % (ROLL_ART, _task_icon("roll"), esc(about["roll"][0]),
                    ico("i-clock"), about["roll"][1], ico("i-play"))
        # two links to the bands, side by side
        teaser = ('\n    <div class="st-teasers">%s\n    <a class="st-roll-teaser" href="#st-roll">%s<span><b>Neon Roll</b></span></a></div>' % (teaser, ROLL_BALL))
    race = ""
    if any(t == "race" for t, _ in tasks):
        race = """<section class="st-race-band st-task-race" id="st-race" aria-labelledby="st-race-h">
    <div class="st-race-art" aria-hidden="true">%s</div>
    <div class="st-race-body">
      <h2 class="st-race-tag" id="st-race-h"><span class="st-race-ico" data-st-art="race">%s</span>Race challenge</h2>
      <h3 id="st-t-race">Turbo Street</h3>
      <p class="st-task-sum">%s</p>
      <p class="st-task-time">%s %s</p>
      <p class="st-best" data-st-best="race" hidden></p>
      <button class="st-start" type="button" data-st-start="race">%s Play<span class="sr-only"> Turbo Street</span></button>
    </div>
  </section>""" % (RACE_ART, _task_icon("race"), esc(about["race"][0]),
                    ico("i-clock"), about["race"][1], ico("i-play"))
        link = ('\n    <a class="st-race-teaser" href="#st-race">%s<span><b>Turbo Street</b></span></a>' % RACE_TEASER)
        teaser = (teaser[:-len("</div>")] + link + "</div>") if teaser.endswith("</div>") else teaser + link
    arena = ""
    if any(t == "arena" for t, _ in tasks):
        arena = """<section class="st-arena-band st-task-arena" id="st-arena" aria-labelledby="st-arena-h">
    <div class="st-arena-art" aria-hidden="true">%s</div>
    <div class="st-arena-body">
      <h2 class="st-arena-tag" id="st-arena-h"><span class="st-arena-ico" data-st-art="arena">%s</span>Arena challenge</h2>
      <h3 id="st-t-arena">Block Arena</h3>
      <p class="st-task-sum">%s</p>
      <p class="st-task-time">%s %s</p>
      <p class="st-best" data-st-best="arena" hidden></p>
      <button class="st-start" type="button" data-st-start="arena">%s Play<span class="sr-only"> Block Arena</span></button>
    </div>
  </section>""" % (ARENA_ART, _task_icon("arena"), esc(about["arena"][0]),
                    ico("i-clock"), about["arena"][1], ico("i-play"))
        link = ('\n    <a class="st-arena-teaser" href="#st-arena">%s<span><b>Block Arena</b></span></a>' % ARENA_TEASER)
        teaser = (teaser[:-len("</div>")] + link + "</div>") if teaser.endswith("</div>") else teaser + link
    if _lu(r):
        chip = "\n    " + lu.teaser()
        teaser = ((teaser[:-len("</div>")] + chip + "</div>") if teaser.endswith("</div>")
                  else '\n    <div class="st-teasers">%s%s</div>' % (teaser, chip))
    return """<section class="st-lobby" id="st-lobby" aria-labelledby="st-title">
  <div class="st-bg" aria-hidden="true">%s</div>
  <div class="st-lobby-host" aria-hidden="true">%s</div>
  <div class="st-lobby-main">
    <p class="st-kicker">%s</p>
    <h1 id="st-title"><span class="st-h1-tag">Stretch tasks</span> %s</h1>
    <div class="st-setup">
      <label class="st-name"><span>Your name</span><input type="text" id="st-name" maxlength="16" autocomplete="off" spellcheck="false" placeholder="Player"></label>
      <div class="st-toggles" role="group" aria-label="Game settings">
        <button type="button" class="st-toggle" data-st-opt="timer" aria-pressed="true">%s Timer</button>
        <button type="button" class="st-toggle" data-st-opt="sound" aria-pressed="false">%s Sound</button>
      </div>
    </div>%s
  </div>
  <div class="st-tasks" data-n="%d">
      %s
  </div>
  %s
  %s%s%s%s
  <div class="st-lobby-go">
    <button class="st-link" type="button" data-st-print="sheet">%s Print the questions</button>
    <button class="st-link" type="button" data-st-print="answers">%s Print with answers</button>
  </div>
  <p class="st-nojs">Turn on JavaScript to play, or use the questions below.</p>
</section>""" % (BG, cat.rig(cls="px st-px"), " &middot; ".join(esc(k) for k in r["kicker"]),
                 esc(r["title"]), ico("i-timer"), ico("i-sound"), teaser, len(main), "\n      ".join(cards), band, run,
                 ("\n  " + roll) if roll else "", ("\n  " + race) if race else "", ("\n  " + arena) if arena else "",
                 ico("i-paper"), ico("i-check"))


# Block Arena is a big game, so its files wait here until a student presses
# Play. Nothing inside a template is fetched, and the build still gives each
# address its version.
ARENA_FILES = ('\n<template id="st-arena-files"><link rel="stylesheet" href="/assets/css/arena.css">'
               '<script src="/assets/js/arena.js"></script></template>')


def _lesson_page(r, nxt, prev):
    trail = r["trail"]
    data = json.dumps(payload(r, nxt), separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    ch = _lu(r)
    mission = lu.section(ch, level_up.payload(ch, _lu_lesson(r)), _lu_where(r)) if ch else ""
    nav = []
    if prev:
        nav.append('<a class="prev" href="%s"><span>%s Previous</span><b>%s</b></a>' % (prev["url"], ico("i-arrow-left"), esc(prev["title"])))
    else:
        back = r["hub"] + ("#" + r["ckey"] if r["stage"] != "ks3" else "")
        nav.append('<a class="prev" href="%s"><span>%s Back</span><b>%s</b></a>' % (back, ico("i-arrow-left"), HUB_TITLE))
    if nxt:
        nav.append('<a class="next" href="%s"><span>Next %s</span><b>%s</b></a>' % (nxt["url"], ico("i-arrow-right"), esc(nxt["title"])))
    body = """<div class="wrap">%s</div>
<div class="wrap st-page">
  <div class="st" id="st" data-motion="full">
    %s
    <div class="st-stage" id="st-stage" hidden></div>
  </div>
  %s
  <p class="st-back"><a href="%s">%s Read the lesson: %s</a></p>
  %s
  <nav class="topic-nav" aria-label="Stretch tasks">%s</nav>
</div>
<template id="st-pixel">%s</template>%s%s
%s
<script type="application/json" id="st-data">%s</script>""" % (
        crumbs(trail), _lobby(r), mission, r["lesson_url"], ico("i-book"), esc(r["title"]), _sheet(r), "".join(nav),
        cat.rig(), ('\n<template id="st-robocat">%s</template>' % robocat.svg("idle")) if _has_run(r) else "",
        ARENA_FILES if _has_arena(r) else "", GEM_DEFS, data)
    title = "Stretch tasks: %s" % r["title"]
    ld = [crumbs_ld(trail), {
        "@context": "https://schema.org", "@type": "LearningResource",
        "name": title, "description": r["desc"], "url": SITE_URL + r["url"], "inLanguage": "en-GB",
        "isAccessibleForFree": True, "learningResourceType": "Quiz",
        "educationalLevel": r["level"], "teaches": r["title"],
        "isPartOf": {"@type": "Course", "name": r["course_name"], "url": SITE_URL + r["course_url"]},
        "provider": {"@type": "Organization", "name": SITE_NAME, "url": SITE_URL},
    }]
    return layout(title=title, description=r["desc"], path=r["url"], body=body, active=r["active"],
                  extra_head='<link rel="stylesheet" href="/assets/css/stretch.css">' +
                  ('<link rel="stylesheet" href="/assets/css/levelup.css">' if ch else ""),
                  scripts=["/assets/js/quiz.js", "/assets/js/shortmark.js", "/assets/js/snap.js"] + (["/assets/js/cityrun.js"] if _has_run(r) else []) +
                  (["/assets/js/neonroll.js"] if _has_roll(r) else []) +
                  (["/assets/js/carrace.js"] if _has_race(r) else []) +
                  ["/assets/js/stretch.js"] +
                  (["/assets/js/levelup.js"] if ch else []),
                  jsonld=ld)


# Small marks for the tasks on the hub's cards, drawn once and reused.
GLYPHS = ('<svg class="st-glyphs" width="0" height="0" aria-hidden="true" focusable="false">'
          '<symbol id="st-g-quiz" viewBox="0 0 24 24"><rect x="2" y="2" width="9" height="9" rx="2.4" fill="#D7263D"/>'
          '<rect x="13" y="2" width="9" height="9" rx="2.4" fill="#1F5FD1"/><rect x="2" y="13" width="9" height="9" rx="2.4" '
          'fill="#F2B705"/><rect x="13" y="13" width="9" height="9" rx="2.4" fill="#1E7B34"/></symbol>'
          '<symbol id="st-g-cat" viewBox="0 0 24 24"><path d="M3.6 10 4.3 2.8l5.2 3.6h5L19.7 2.8l.7 7.2A8.6 8.2 0 0 1 '
          '12 21.6 8.6 8.2 0 0 1 3.6 10Z" fill="#02848B"/><circle cx="8.8" cy="12.6" r="1.7" fill="#fff"/>'
          '<circle cx="15.2" cy="12.6" r="1.7" fill="#fff"/><path d="M10.9 15.8h2.2L12 17.1Z" fill="#fff"/></symbol>'
          '<symbol id="st-g-match" viewBox="0 0 24 24"><rect x="1.5" y="4" width="11" height="15" rx="2.4" fill="#1F5FD1" '
          'transform="rotate(-9 7 11.5)"/><rect x="11" y="3.5" width="11" height="15" rx="2.4" fill="#fff" stroke="#1E293B" '
          'stroke-width="1.6" transform="rotate(8 16.5 11)"/><path d="M14 8.5h5M14 11.5h3.6" stroke="#1E293B" '
          'stroke-width="1.6" stroke-linecap="round" transform="rotate(8 16.5 11)"/></symbol>'
          '<symbol id="st-g-sort" viewBox="0 0 24 24"><path d="M1.5 14h9l-1 8.5h-7Z" fill="#F97316"/>'
          '<path d="M13.5 14h9l-1 8.5h-7Z" fill="#1F5FD1"/><rect x="7" y="2" width="10" height="8" rx="1.8" fill="#fff" '
          'stroke="#1E293B" stroke-width="1.5" transform="rotate(-10 12 6)"/></symbol>'
          '<symbol id="st-g-word" viewBox="0 0 24 24"><rect x="1.5" y="8" width="6.4" height="8" rx="1.6" fill="#64748B"/>'
          '<rect x="8.8" y="8" width="6.4" height="8" rx="1.6" fill="#F59E0B"/><rect x="16.1" y="8" width="6.4" height="8" '
          'rx="1.6" fill="#16A34A"/></symbol>'
          '<symbol id="st-g-link" viewBox="0 0 24 24"><rect x="2" y="2" width="9" height="9" rx="2.4" fill="#DC2626"/>'
          '<rect x="13" y="2" width="9" height="9" rx="2.4" fill="#DC2626"/><rect x="2" y="13" width="9" height="9" rx="2.4" '
          'fill="#DC2626"/><rect x="13" y="13" width="9" height="9" rx="2.4" fill="#DC2626"/>'
          '<circle cx="12" cy="12" r="3.6" fill="#FDE047" stroke="#1E293B" stroke-width="1.4"/></symbol>'
          '<symbol id="st-g-bug" viewBox="0 0 24 24"><path d="M6.5 9.5 2.5 7.5M5.5 14H1.5M6.5 18l-4 2.5M17.5 9.5l4-2M18.5 14h4'
          'M17.5 18l4 2.5" fill="none" stroke="#1E293B" stroke-width="1.6" stroke-linecap="round"/>'
          '<circle cx="12" cy="6.5" r="3.4" fill="#1E293B"/><ellipse cx="12" cy="14.5" rx="6.4" ry="7.4" fill="#65A30D" '
          'stroke="#1E293B" stroke-width="1.4"/><path d="M12 7.5v14.2" stroke="#1E293B" stroke-width="1.3"/></symbol>'
          '<symbol id="st-g-odd" viewBox="0 0 24 24"><rect x="2" y="2" width="9" height="9" rx="2.4" fill="#7C3AED"/>'
          '<rect x="2" y="13" width="9" height="9" rx="2.4" fill="#7C3AED"/><rect x="13" y="13" width="9" height="9" rx="2.4" '
          'fill="#7C3AED"/><rect x="13" y="2" width="9" height="9" rx="2.4" fill="#F59E0B" transform="rotate(14 17.5 6.5)"/>'
          '</symbol>'
          '<symbol id="st-g-flash" viewBox="0 0 24 24"><rect x="4" y="1.5" width="16" height="21" rx="3" fill="#0891B2"/>'
          '<path d="M13.5 4.5 8 13h3.6l-1.8 6.5 6.2-9.4h-3.9Z" fill="#FDE047" stroke="#1E293B" stroke-width="1.1" '
          'stroke-linejoin="round"/></symbol>'
          '<symbol id="st-g-fib" viewBox="0 0 24 24"><circle cx="7" cy="12" r="6" fill="#DC2626"/>'
          '<path d="M4.8 9.8l4.4 4.4M9.2 9.8l-4.4 4.4" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>'
          '<circle cx="17" cy="12" r="6" fill="#16A34A"/><path d="M14.3 12.2l2 2 3.6-3.8" fill="none" stroke="#fff" '
          'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>'
          '<symbol id="st-g-run" viewBox="0 0 24 24"><path d="M3.3 11.6 3.6 2.6Q3.9 1.6 4.8 2.3L10.6 6.6Z" fill="#D5D8EA" '
          'stroke="#2A2D4A" stroke-width="1" stroke-linejoin="round"/><path d="M5 9.4 5.2 4.5 8.6 7.2Z" fill="#22D3EE"/>'
          '<path d="M20.7 11.6 20.4 2.6Q20.1 1.6 19.2 2.3L13.4 6.6Z" fill="#D5D8EA" stroke="#2A2D4A" stroke-width="1" '
          'stroke-linejoin="round"/><path d="M19 9.4 18.8 4.5 15.4 7.2Z" fill="#22D3EE"/>'
          '<ellipse cx="12" cy="14" rx="9.4" ry="8.2" fill="#CDD0E3" stroke="#2A2D4A" stroke-width="1"/>'
          '<circle cx="8.4" cy="14.6" r="3.5" fill="#5A5F86" stroke="#2A2D4A" stroke-width=".8"/>'
          '<circle cx="8.4" cy="14.6" r="2.4" fill="#071420"/>'
          '<circle cx="15.6" cy="14.6" r="3.5" fill="#5A5F86" stroke="#2A2D4A" stroke-width=".8"/>'
          '<circle cx="15.6" cy="14.6" r="2.4" fill="#071420"/>'
          '<path d="M7.3 13.3v2.6M9.5 13.3v2.6M7.3 14.6h2.2M14.5 13.3v2.6M16.7 13.3v2.6M14.5 14.6h2.2" stroke="#67E8F9" '
          'stroke-width=".8" stroke-linecap="round"/><path d="M11.3 18.9h1.4l-.7.8Z" fill="#3B3346"/></symbol>'
          '<symbol id="st-gem" viewBox="0 0 24 22">' + GEM_FACETS + '</symbol></svg>')
# Turbo Street's mark, added to the hubs whose lessons have it.
GLYPH_RACE = '<symbol id="st-g-race" viewBox="0 0 50 50">%s</symbol>' % RACE_CAR
# Neon Roll's mark, added to the hubs whose lessons have it.
GLYPH_ROLL = ('<symbol id="st-g-roll" viewBox="0 0 24 24"><rect x="1" y="1" width="22" height="22" rx="6" fill="#09020A"/>'
              '<path d="M3 22 9.6 8.5h4.8L21 22M6.4 15.6h11.2" fill="none" stroke="#FF2E9A" stroke-width="1.1" '
              'stroke-linejoin="round"/><circle cx="12" cy="14.2" r="5" fill="#FF2E9A"/>'
              '<circle cx="10.3" cy="12.5" r="1.8" fill="#FFD9EE"/></symbol>')


# Block Arena's mark, added to the hubs whose lessons have it.
GLYPH_ARENA = '<symbol id="st-g-arena" viewBox="0 0 50 50">%s</symbol>' % ARENA_SIGHT


def _glyphs(tasks):
    extra = ((GLYPH_ROLL if any(t == "roll" for t, _ in tasks) else "") +
             (GLYPH_RACE if any(t == "race" for t, _ in tasks) else "") +
             (GLYPH_ARENA if any(t == "arena" for t, _ in tasks) else ""))
    return GLYPHS.replace('<symbol id="st-gem"', extra + '<symbol id="st-gem"', 1) if extra else GLYPHS


def _hub_tasks(tasks):
    """Each task's best diamonds on a hub card, filled in from this device's
    results. The brain games take a row of their own, with City Run, Neon
    Roll and the other games with bands of their own on the lines under them."""
    def badge(task, name):
        return ('<span class="st-hub-task" data-st-task="%s"><svg class="st-g" aria-hidden="true" focusable="false">'
                '<use href="#st-g-%s"></use></svg><span class="st-gems" data-st-gems aria-hidden="true">%s</span>'
                '<span class="sr-only" data-st-sr>%s: not played yet.</span></span>' % (task, task, _gem() * 3, name))
    main = [t for t in tasks if t[0] not in BRAIN and t[0] not in BANDS]
    brain = [t for t in tasks if t[0] in BRAIN or t[0] in BANDS]
    cls = {4: " is-four", 6: " is-six", 7: " is-seven"}.get(len(main), "")
    out = '<span class="st-hub-tasks%s">%s</span>' % (cls, "".join(badge(*t) for t in main))
    if brain:
        out += ('<span class="st-hub-tasks is-brain%s">%s</span>'
                % ({5: " is-five", 6: " is-six", 7: " is-seven"}.get(len(brain), ""), "".join(badge(*t) for t in brain)))
    return out


def _hub_card(r, label):
    return ('<a class="st-hub-card" href="%s" data-st-key="%s"><span class="st-hub-n">%s</span><b>%s</b>%s</a>'
            % (r["url"], esc(r["key"]), esc(label), esc(_card_title(r)), _hub_tasks(_tasks(r))))


def _card_title(r):
    """A Creative iMedia topic's title starts with its specification reference,
    which its hub card already shows."""
    t, spec = r["title"], r["topic"].spec
    return t[len(spec) + 2:] if r["stage"] != "ks3" and spec and t.startswith(spec + ": ") else t


def _hub_page(*, path, title, h1, lead, trail, sections, tasks, course_name, course_url, active, jump="", summary=""):
    body = """<div class="wrap">%s</div>
<section class="hero st-hub-hero"><div class="wrap">
  <div class="st-hub-head">
    <div>
      <h1>%s</h1>
      <p class="lead">%s</p>%s
    </div>
    <div class="st-hub-art" data-n="%d" aria-hidden="true">%s</div>
  </div>
</div></section>
<div class="wrap st-hub">%s%s</div>""" % (crumbs(trail), esc(h1), esc(lead), jump, len(tasks),
                                          "".join(_task_icon(t) for t, _ in tasks), _glyphs(tasks), sections)
    ld = [crumbs_ld(trail), {
        "@context": "https://schema.org", "@type": "CollectionPage", "name": h1,
        "description": lead, "url": SITE_URL + path, "inLanguage": "en-GB",
        "isPartOf": {"@type": "Course", "name": course_name, "url": SITE_URL + course_url},
    }]
    return layout(title=title, description=(summary or lead) + " Free, no account needed.", path=path, body=body, active=active,
                  extra_head='<link rel="stylesheet" href="/assets/css/stretch.css">',
                  scripts=["/assets/js/stretch.js"], jsonld=ld)


def _hub(recs):
    years = []
    for year in ("Year 7", "Year 8", "Year 9"):
        units = []
        seen = []
        for r in recs:
            if r["year"] != year or r["topic"].slug in seen:
                continue
            seen.append(r["topic"].slug)
            cards = "".join(_hub_card(x, "Lesson %d" % x["n"]) for x in recs if x["topic"].slug == r["topic"].slug)
            units.append('<div class="st-hub-unit" id="%s"><h3><span class="badge badge-spec">%s</span> %s</h3>'
                         '<div class="st-hub-cards">%s</div></div>'
                         % (esc(r["topic"].slug), esc(r["topic"].spec), esc(r["topic"].title), cards))
        if units:
            years.append('<section class="section st-hub-year" id="%s"><h2>%s</h2>%s</section>'
                         % (slugify(year), year, "".join(units)))
    tasks = _tasks_of(recs)
    n = NUMBER.get(len(tasks), str(len(tasks))).capitalize()
    # The lead is too long for a search snippet, so the description says it shorter
    bands = [name for t, name in tasks if t in BANDS]
    summary = ("%s stretch tasks for every Year 7, 8 and 9 lesson, from a quiz to %s, with diamonds to win."
               % (n, _and(bands[-2:])) if len(tasks) > 3 else "")
    return _hub_page(path=HUB, title="KS3 Computing stretch tasks", h1=HUB_TITLE, summary=summary,
                     lead=HUB_LEAD % n if len(tasks) > 3 else HUB_LEAD3,
                     trail=[("Home", "/"), ("Key Stage 3", "/ks3/"), (HUB_TITLE, None)],
                     sections="".join(years), tasks=tasks, course_name=ks3.COURSE.title, course_url="/ks3/",
                     active="/ks3/")


def _and(names):
    names = list(names)
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def _hub4_lead(recs):
    """recs: the stretch pages of a key stage where a lesson is a whole topic."""
    courses = [(c, all(r["stretch"].words for r in recs if r["cname"] == c)) for c in dict.fromkeys(r["cname"] for r in recs)]
    names = [n for n, _ in courses]
    played = [n for n, g in courses if g]
    if played and len(played) == len(names):
        mine = {c: set.intersection(*(set(t for t, _ in _tasks(r)) for r in recs if r["cname"] == c)) for c in names}
        common = set.intersection(*mine.values())
        lead = "%s tasks for every lesson." % NUMBER.get(len(common), str(len(common))).capitalize()
        for task, name in TASKS:
            having = [c for c in names if task in mine[c]]
            if task not in common and having:
                lead = lead[:-1] + ", and %s for every %s lesson too." % (name, _and(having))
        return lead
    lead = "Four tasks for every lesson."
    if played:
        lead += " Lessons of %s have three more." % _and(played)
    return lead


def _topic_hub(recs, *, path, h1, title, summary, trail):
    """The hub of a key stage where a lesson is a whole topic: a section for
    each course, a row of cards for each of its units."""
    courses = []
    for r in recs:
        if r["ckey"] not in [c[0] for c in courses]:
            courses.append((r["ckey"], r["cname"]))
    sections = []
    for key, name in courses:
        mine = [r for r in recs if r["ckey"] == key]
        units = []
        for u in mine[0]["course"].units:
            cards = "".join(_hub_card(r, r["topic"].spec) for r in mine if r["unit"] is u)
            if cards:
                units.append('<div class="st-hub-unit" id="%s-%s"><h3>%s</h3><div class="st-hub-cards">%s</div></div>'
                             % (key, esc(u.slug), esc(u.title), cards))
        sections.append('<section class="section st-hub-year" id="%s"><h2>%s</h2>%s</section>'
                        % (key, esc(name), "".join(units)))
    jump = ""
    if len(courses) > 1:
        jump = ('\n      <p class="st-hub-jump">%s</p>'
                % "".join('<a class="btn btn-secondary" href="#%s">%s</a>' % (k, esc(n)) for k, n in courses))
    first = recs[0]
    return _hub_page(path=path, title=title, h1=h1,
                     lead=_hub4_lead(recs),
                     trail=trail, sections="".join(sections), tasks=_tasks_of(recs), jump=jump, summary=summary,
                     course_name=first["course_name"], course_url=first["course_url"], active=first["active"])


def _hub4(recs):
    courses = list(dict.fromkeys(r["ckey"] for r in recs))
    title = "GCSE Computer Science%s stretch tasks" % (" and Creative iMedia" if "imedia" in courses else "")
    # The lead names every course, too long for a search snippet once all four carry the games
    n = len(set.intersection(*(set(t for t, _ in _tasks(r)) for r in recs)))
    summary = ("%s stretch tasks for every %s lesson, from a quiz to %s."
               % (NUMBER.get(n, str(n)).capitalize(), title[:-len(" stretch tasks")],
                  _and([name for t, name in _tasks(recs[0]) if t in BANDS][-2:]))
               if all(r["stretch"].words for r in recs) else "")
    return _topic_hub(recs, path=HUB4, h1=HUB4_TITLE, title=title, summary=summary,
                      trail=[("Home", "/"), (HUB4_TITLE, None)])


def _hub5(recs):
    n = len(set.intersection(*(set(t for t, _ in _tasks(r)) for r in recs)))
    summary = ("%s stretch tasks for every %s topic, from a quiz to %s."
               % (NUMBER.get(n, str(n)).capitalize(), recs[0]["cname"],
                  _and([name for t, name in _tasks(recs[0]) if t in BANDS][-2:]))
               if all(r["stretch"].words for r in recs) else "")
    return _topic_hub(recs, path=HUB5, h1=HUB5_TITLE, title="A Level Computer Science stretch tasks", summary=summary,
                      trail=[("Home", "/"), (ks5.COURSE.short, "/ks5/"), (HUB5_TITLE, None)])


def _publish(recs, register, add_search):
    for i, r in enumerate(recs):
        nxt = recs[i + 1] if i + 1 < len(recs) else None
        prev = recs[i - 1] if i else None
        write(r["url"], _lesson_page(r, nxt, prev))
        register(r["url"], 0.6, "monthly")
        if r["stage"] == "ks3":
            add_search("Stretch tasks: %s" % r["title"], r["url"],
                       "%s %s, lesson %d" % (r["topic"].spec, r["topic"].title, r["n"]),
                       ("stretch task challenge quiz game this or that pixel cat memory match pairs code word "
                        "link up bug hunt word puzzle brain games odd one out memory flash fact or fib diamonds "
                        "city run cyber city neon runner robot cat inline skates neon roll rolling ball slope "
                        "%sks3 %s %s %s" % (_band_words(r).lstrip() + " ", r["year"],
                                            r["topic"].title, r["title"])).lower())
        else:
            add_search("Stretch tasks: %s" % r["title"], r["url"], "%s %s" % (r["cname"], r["topic"].spec),
                       ("stretch task challenge quiz game this or that pixel cat memory match sort it code word link up "
                        "bug hunt brain games odd one out memory flash fact or fib diamonds city run cyber city neon "
                        "runner robot cat inline skates neon roll rolling ball slope %s%s %s %s %s"
                        % (_band_words(r).lstrip() + " ",
                           "ks4 gcse" if r["stage"] == "ks4" else "ks5 a level", r["cname"], r["topic"].spec,
                           r["title"])).lower())


# Every mission, written by build.py to /assets/data/levelup.json once the
# static files are in place.
LEVELUP_INDEX = {}


def _levelup_index(recs):
    """Every mission, for the progress page: no student data, only what each mission is and where."""
    out = {}
    for r in recs:
        ch = _lu(r)
        if ch:
            out[ch.key] = {"m": ch.mission, "lesson": brain_games.tidy(r["title"]), "where": r["where"],
                           "url": r["url"], "skill": ch.skill, "cmd": ch.command, "boss": bool(ch.boss),
                           "stage": r["stage"], "course": r.get("cname") or r.get("year", "")}
    return out


def build(register, add_search):
    missing = check()
    if missing:
        raise SystemExit("Lessons with no stretch task:\n  " + "\n  ".join(missing))
    recs = records()
    import os
    if not os.environ.get("LEVELUP_PARTIAL"):
        level_up.check([r["key"] for r in recs if r["stage"] in ("ks3", "ks4") and level_up.covers(r["key"])])
    LEVELUP_INDEX.update(_levelup_index(recs))
    ks3r = [r for r in recs if r["stage"] == "ks3"]
    ks4r = [r for r in recs if r["stage"] == "ks4"]
    ks5r = [r for r in recs if r["stage"] == "ks5"]
    _publish(ks3r, register, add_search)
    write(HUB, _hub(ks3r))
    register(HUB, 0.8, "weekly")
    add_search(HUB_TITLE, HUB, "Years 7, 8 and 9: %s tasks for every lesson"
               % NUMBER.get(len(_tasks_of(ks3r)), str(len(_tasks_of(ks3r)))),
               "stretch tasks challenge extension fast finishers quiz game kahoot this or that pixel cat "
               "memory match pairs code word link up bug hunt word puzzle games brain games odd one out "
               "memory flash fact or fib diamonds city run cyber city neon runner robot cat inline skates "
               "neon roll rolling ball slope turbo street block arena shooter first person 3d ks3 year 7 year 8 year 9 lessons")
    if ks4r:
        for key in dict.fromkeys(r["ckey"] for r in ks4r):
            _publish([r for r in ks4r if r["ckey"] == key], register, add_search)
        write(HUB4, _hub4(ks4r))
        register(HUB4, 0.8, "weekly")
        games4 = all(r["stretch"].words for r in ks4r)
        n4 = len(set.intersection(*(set(t for t, _ in _tasks(r)) for r in ks4r)))
        add_search(HUB4_TITLE, HUB4, "GCSE: %s tasks for every topic" % NUMBER.get(n4, str(n4)),
                   "stretch tasks challenge extension fast finishers quiz game kahoot this or that pixel cat "
                   "memory match sort it ks4 gcse computer science revision games"
                   + (" code word link up bug hunt word puzzle connections brain games odd one out memory flash "
                      "fact or fib diamonds city run cyber city neon runner robot cat inline skates neon roll"
                      if games4 else "")
                   + (" block arena shooter first person 3d" if any(_has_arena(r) for r in ks4r) else ""))
    if ks5r:
        for key in dict.fromkeys(r["ckey"] for r in ks5r):
            _publish([r for r in ks5r if r["ckey"] == key], register, add_search)
        write(HUB5, _hub5(ks5r))
        register(HUB5, 0.8, "weekly")
        games5 = all(r["stretch"].words for r in ks5r)
        n5 = len(set.intersection(*(set(t for t, _ in _tasks(r)) for r in ks5r)))
        add_search(HUB5_TITLE, HUB5, "A Level: %s tasks for every topic" % NUMBER.get(n5, str(n5)),
                   "stretch tasks challenge extension fast finishers quiz game kahoot this or that pixel cat "
                   "memory match sort it ks5 a level ocr h446 computer science revision games"
                   + (" code word link up bug hunt word puzzle connections brain games odd one out memory flash "
                      "fact or fib diamonds city run cyber city neon runner robot cat inline skates neon roll"
                      if games5 else "")
                   + "".join(sorted({_band_words(r) for r in ks5r}, key=len)[-1:]))
    n_q = sum(len(r["stretch"].blitz) + len(r["stretch"].short) + len(r["stretch"].long) for r in recs)
    n_p = sum(len(r["stretch"].picks) for r in recs)
    n_m = sum(len(r["stretch"].pairs) for r in recs)
    n_s = sum(len(r["stretch"].sort.items) for r in recs if r["stretch"].sort)
    n_w = sum(len(r["stretch"].words) for r in recs)
    n_g = sum(len(r["stretch"].groups) for r in recs)
    n_b = sum(len(r["stretch"].bugs) for r in recs)
    n_odd = sum(brain_games.odd_puzzles(brain_games.odd_intruders(r["key"], r["stretch"]), r["stretch"].groups)
                for r in recs if r["stretch"].groups)
    n_fib = sum(len(brain_games.fib_deck(r["stretch"])) for r in recs if r["stretch"].bugs)
    print("Stretch tasks: %d lessons (%d at Key Stage 4, %d at A Level), %d quiz questions, %d This or That questions, "
          "%d Memory Match pairs, %d Sort It cards, %d Code Word words, %d Link Up groups and %d Bug Hunt rounds checked"
          % (len(recs), len(ks4r), len(ks5r), n_q, n_p, n_m, n_s, n_w, n_g, n_b))
    print("Brain games: %d possible Odd One Out rounds and %d Fact or Fib statements checked" % (n_odd, n_fib))
    runs = [r for r in recs if _has_run(r)]
    n_run = sum(sum(city_run.counts(r["key"], r["stretch"]).values()) for r in runs)
    print("City Run: %d lessons, %d questions to draw from checked" % (len(runs), n_run))
    print("Neon Roll: %d lessons" % len([r for r in recs if _has_roll(r)]))
    races = [r for r in recs if _has_race(r)]
    print("Turbo Street: %d lessons, %d race questions checked" % (len(races), sum(len(r["stretch"].race) for r in races)))
    arenas = [r for r in recs if _has_arena(r)]
    n_typed = sum(len(block_arena.typed(r["stretch"])) + len(block_arena.terms(r["key"], r["stretch"])) for r in arenas)
    print("Block Arena: %d lessons, %d questions to type checked" % (len(arenas), n_typed))
