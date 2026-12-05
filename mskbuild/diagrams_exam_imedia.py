"""Resource material for the Creative iMedia R093 practice papers.

The R093 papers print the products and planning documents their questions ask
about: a flyer to analyse, a mood board or wireframe to judge, a storyboard to
improve. These are those resources. Like the other exam figures they present
and do not explain: nothing on them labels an answer, and each text
alternative describes what is printed, so a candidate using a screen reader
answers the same question as everyone else.

The finished products, the flyer, the poster and the social media post, use
fixed colours, because their colours are part of what is being asked about.
The planning documents are drawn in the site's palette, like a pencil sketch,
so they follow the reader's light or dark theme.
"""
from .diagrams import diagram, FILL, LINE, MUTED
from .svg import figure, esc, line, path

INK = "var(--dg-text)"
PAPER = "var(--dg-fill-2)"
SANS = "Arial, Helvetica, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"
SCRIPT = "'Brush Script MT', 'Segoe Script', 'Apple Chancery', cursive"
MONO = "'Courier New', Courier, monospace"
HAND = "'Comic Sans MS', 'Segoe Print', 'Bradley Hand', cursive"


def t(x, y, s, size, fill=INK, family=SANS, weight=400, anchor="middle", italic=False, spacing=None, rotate=None):
    """Text in a stated typeface: the typefaces are part of the resource."""
    extra = ' font-style="italic"' if italic else ""
    if spacing:
        extra += ' letter-spacing="%s"' % spacing
    if rotate is not None:
        extra += ' transform="rotate(%s %s %s)"' % (rotate, x, y)
    return ('<text x="%s" y="%s" text-anchor="%s" font-size="%s" font-weight="%s" fill="%s" font-family="%s"%s>%s</text>'
            % (x, y, anchor, size, weight, fill, esc(family), extra, esc(s)))


def rect(x, y, w, h, fill="none", stroke="none", r=0, sw=1.5, dash=None, rotate=None):
    extra = ' stroke-dasharray="%s"' % dash if dash else ""
    if rotate is not None:
        extra += ' transform="rotate(%s %s %s)"' % (rotate, x + w / 2, y + h / 2)
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>'
            % (x, y, w, h, r, fill, stroke, sw, extra))


def dot(cx, cy, r, fill, stroke="none", sw=1):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (cx, cy, r, fill, stroke, sw)


def oval(cx, cy, rx, ry, fill, stroke="none", sw=1.5, rotate=None):
    extra = ' transform="rotate(%s %s %s)"' % (rotate, cx, cy) if rotate is not None else ""
    return ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>'
            % (cx, cy, rx, ry, fill, stroke, sw, extra))


def group(body, rotate, cx, cy):
    return '<g transform="rotate(%s %s %s)">%s</g>' % (rotate, cx, cy, body)


def wavy(x0, x1, y, amp=3, step=14, stroke=LINE, w=1.6):
    """A scribbled line standing for text on a sketch."""
    d = "M%s %s" % (x0, y)
    x, up = x0, True
    while x < x1:
        nx = min(x + step, x1)
        d += " Q%s %s %s %s" % ((x + nx) / 2, y - amp if up else y + amp, nx, y)
        x, up = nx, not up
    return path(d, stroke=stroke, w=w)


def cross(x, y, w, h, stroke=LINE):
    return line(x, y, x + w, y + h, stroke=stroke, w=1.3) + line(x + w, y, x, y + h, stroke=stroke, w=1.3)


def label_dot(x, y, s):
    """A circled letter that marks part of a figure for a question."""
    return (dot(x, y, 15, FILL, stroke=INK, sw=1.8) + t(x, y + 5.5, s, 15, INK, SANS, 800))


# ============================================================ Paper D

@diagram("exam-im-flyer")
def _flyer():
    navy, gold, pale = "#14213D", "#F2C14E", "#C9D1E8"
    body = [rect(10, 10, 400, 560, navy, r=8)]
    for x, y in [(42, 72), (88, 210), (352, 222), (382, 88), (58, 338), (364, 336), (34, 470), (392, 456),
                    (330, 372), (96, 372), (300, 62), (120, 60), (52, 250), (378, 270), (70, 520), (356, 524)]:
        body.append(dot(x, y, 1.6 if (x + y) % 3 else 2.4, "#FFFFFF"))
    body += [
        t(210, 50, "CITY SCIENCE MUSEUM PRESENTS", 11, pale, SANS, 700, spacing=2),
        t(210, 106, "SCIENCE", 46, "#FFFFFF", SANS, 800),
        t(210, 154, "AFTER DARK", 46, "#FFFFFF", SANS, 800),
        t(210, 190, "an evening among the stars", 22, gold, SCRIPT, 400, italic=True),
        oval(210, 286, 98, 21, "none", stroke="#F4D6C6", sw=5, rotate=-14),
        dot(210, 286, 54, "#E07A5F"),
        dot(190, 268, 9, "#C9634A"), dot(232, 300, 6, "#C9634A"), dot(204, 314, 4, "#C9634A"),
        path("M116 300 Q210 330 304 262", stroke="#F4D6C6", w=5),
        t(210, 392, "Friday 14 November", 17, "#FFFFFF", SERIF, 700),
        t(210, 416, "7pm until 10pm", 15, "#FFFFFF", SERIF),
        t(210, 443, "Talks · Telescopes · Live planetarium shows", 12.5, pale, SERIF),
        rect(125, 462, 170, 44, gold, r=22),
        t(210, 491, "Tickets £8", 21, navy, SANS, 800),
        t(210, 536, "Book at the museum or online", 11, pale, SANS),
        t(210, 554, "Ages 16 and over", 10, "#9AA6C7", SANS),
    ]
    desc = ("A portrait flyer with a dark navy background scattered with small white stars. At the top, in small, "
            "widely spaced pale blue capitals in a plain sans serif font: CITY SCIENCE MUSEUM PRESENTS. Below it, the "
            "largest text on the flyer, in very large, bold, white sans serif capitals on two lines: SCIENCE AFTER "
            "DARK. Under that, in gold, in a flowing italic script font: an evening among the stars. In the "
            "middle is an illustration of an orange ringed planet. Below the planet, in a white serif font: Friday 14 "
            "November, in bold, then 7pm until 10pm, then in smaller pale blue serif text: Talks, Telescopes, Live "
            "planetarium shows. Below that is a bright yellow rounded box containing, in bold navy sans serif text: "
            "Tickets £8. At the bottom, in small pale blue sans serif text: Book at the museum or online, and in "
            "even smaller text: Ages 16 and over.")
    return figure("ex-im-flyer", 420, 580, "".join(body), "A flyer for Science After Dark", desc, max_w=420)


@diagram("exam-im-moodboard")
def _moodboard():
    body = [rect(10, 10, 740, 420, "#7A5230", r=10), rect(26, 26, 708, 388, "#C9A27A", r=4)]
    seed = 7
    for i in range(80):
        seed = (seed * 1103515245 + 12345) % 2147483648
        x = 34 + seed % 690
        seed = (seed * 1103515245 + 12345) % 2147483648
        y = 34 + seed % 372
        body.append(dot(x, y, 1.4, "#B48C63"))
    cafe = (rect(60, 52, 170, 196, "#FFFFFF", stroke="#D8D2C8", r=3) + rect(72, 64, 146, 132, "#8D6E63")
            + oval(145, 170, 50, 9, "#F5F0E6") + rect(122, 128, 46, 40, "#FFFFFF", r=4)
            + path("M168 138 Q186 140 168 158", stroke="#FFFFFF", w=5) + oval(145, 130, 23, 5, "#5D4037")
            + t(145, 228, "café", 18, "#2B2B2B", HAND))
    beach = (rect(256, 48, 200, 140, "#F4A261") + rect(256, 118, 200, 70, "#2A9D8F")
             + path("M316 118 A40 40 0 0 1 396 118 Z", stroke="none", fill="#FFD166")
             + path("M256 140 Q300 134 350 140 T456 140", stroke="#BDE0DA", w=2))
    planet = (rect(392, 132, 150, 150, "#1D3557") + dot(467, 207, 34, "#A8DADC")
              + oval(467, 207, 62, 12, "none", stroke="#F1FAEE", sw=4, rotate=-18)
              + dot(420, 150, 1.6, "#FFFFFF") + dot(520, 160, 1.6, "#FFFFFF") + dot(410, 262, 1.6, "#FFFFFF")
              + dot(522, 260, 2.2, "#FFFFFF"))
    sale = (rect(566, 70, 166, 64, "#FFFFFF", stroke="#E0DDD5", r=2)
            + t(649, 112, "SALE 50% OFF", 20, "#D62828", SANS, 900))
    note = (rect(584, 252, 124, 112, "#FFE066", r=2) + t(646, 298, "space??", 20, "#3A3A3A", HAND)
            + t(646, 332, "stars??", 20, "#3A3A3A", HAND))
    body += [group(cafe, -4, 145, 150), group(beach, 3, 356, 118), group(planet, -2, 467, 207),
             group(sale, 7, 649, 102), group(note, -6, 646, 308)]
    for x, y, c in [(145, 58, "#D62828"), (356, 54, "#1D4ED8"), (467, 138, "#D62828"), (649, 76, "#1D4ED8"),
                    (646, 258, "#D62828")]:
        body.append(dot(x, y, 6, c, stroke="#00000040"))
    desc = ("A photograph of a cork pin board in a dark wooden frame. Five items are pinned to it, each at a slight "
            "angle. Top left: an instant photograph of a cup of coffee on a saucer, with the word café handwritten "
            "underneath. Top centre: a photograph of a beach at sunset, with an orange sky, a yellow sun on the "
            "horizon and a green sea. Overlapping the lower right corner of the beach photograph: a photograph of a "
            "pale blue ringed planet against a dark blue sky. Top right: a cutting from a magazine reading SALE 50% "
            "OFF in bold red capitals. Lower right: a yellow sticky note with the handwritten words space?? and "
            "stars?? on two lines. The lower left half of the board is empty, and the board has no heading.")
    return figure("ex-im-mood", 760, 440, "".join(body), "A physical mood board", desc)


@diagram("exam-im-vis")
def _vis():
    body = [rect(10, 10, 740, 500, PAPER, stroke=LINE, r=10),
            rect(240, 34, 280, 452, "none", stroke=INK, sw=1.8, r=2),
            rect(260, 56, 240, 56, "none", stroke=INK, r=2),
            wavy(276, 484, 76), wavy(300, 460, 96),
            rect(260, 132, 240, 176, "none", stroke=INK, r=2), cross(260, 132, 240, 176, stroke=INK),
            wavy(268, 492, 336), wavy(268, 470, 358), wavy(268, 488, 380), wavy(268, 440, 402),
            dot(468, 448, 20, "none", stroke=INK, sw=1.6), t(468, 455, "?", 18, INK, HAND),
            t(118, 88, "big writing", 18, INK, HAND), line(176, 84, 252, 84, stroke=INK, w=1.3, arrow=True),
            t(628, 222, "picture", 18, INK, HAND), line(586, 218, 508, 218, stroke=INK, w=1.3, arrow=True),
            t(126, 372, "some info", 18, INK, HAND), line(180, 368, 260, 368, stroke=INK, w=1.3, arrow=True),
            t(618, 454, "logo?", 18, INK, HAND), line(582, 450, 496, 450, stroke=INK, w=1.3, arrow=True)]
    desc = ("A rough pencil sketch on a sheet of paper. In the middle is a tall rectangle, the outline of the flyer. "
            "Near its top is a wide box containing two wavy lines, with an arrow from the handwritten label big "
            "writing. Below it is a large box with a cross drawn through it, with an arrow from the label picture. "
            "Below that are four wavy lines, with an arrow from the label some info. In the bottom right corner of the "
            "flyer is a small circle containing a question mark, with an arrow from the label logo?. Nothing else is "
            "written on the sheet.")
    return figure("ex-im-vis", 760, 520, "".join(body), "A visualisation diagram for a flyer", desc)


# ============================================================ Paper E

@diagram("exam-im-flowchart")
def _flowchart():
    tx = 380
    body = [
        rect(tx - 80, 24, 160, 42, FILL, stroke=INK, r=21), t(tx, 51, "Start", 15, INK, SANS, 600),
        line(tx, 66, tx, 96, stroke=INK, arrow=True),
        path("M%s 98 L%s 98 L%s 146 L%s 146 Z" % (tx - 82, tx + 112, tx + 82, tx - 112), stroke=INK, fill=FILL),
        t(tx, 127, "Choose an episode", 14, INK, SANS, 600),
        line(tx, 146, tx, 176, stroke=INK, arrow=True),
        path("M%s 178 L%s 230 L%s 282 L%s 230 Z" % (tx, tx + 112, tx, tx - 112), stroke=INK, fill=FILL),
        t(tx, 226, "Episode", 13.5, INK, SANS, 600), t(tx, 244, "downloaded?", 13.5, INK, SANS, 600),
        line(tx, 282, tx, 316, stroke=INK, arrow=True), t(tx + 18, 304, "Yes", 12.5, MUTED, SANS, 700, anchor="start"),
        rect(tx - 90, 318, 180, 46, FILL, stroke=INK, r=4), t(tx, 346, "Play the episode", 14, INK, SANS, 600),
        line(tx, 364, tx, 394, stroke=INK, arrow=True),
        rect(tx - 80, 396, 160, 42, FILL, stroke=INK, r=21), t(tx, 423, "End", 15, INK, SANS, 600),
        line(tx + 112, 230, tx + 168, 230, stroke=INK, arrow=True), t(tx + 140, 220, "No", 12.5, MUTED, SANS, 700),
        rect(tx + 170, 207, 180, 46, FILL, stroke=INK, r=4), t(tx + 260, 235, "Download the episode", 13.5, INK, SANS, 600),
        path("M%s 253 L%s 341 L%s 341" % (tx + 260, tx + 260, tx + 92), stroke=INK, arrow=True),
        label_dot(tx - 160, 122, "A"), line(tx - 145, 122, tx - 112, 122, stroke=MUTED, w=1.2, dash="3 4"),
        label_dot(tx - 160, 230, "B"), line(tx - 145, 230, tx - 114, 230, stroke=MUTED, w=1.2, dash="3 4"),
    ]
    desc = ("A flow chart. It begins with a box with rounded ends containing the word Start. An arrow leads down to "
            "a slanted box, a parallelogram, containing Choose an episode; this box is marked with the letter A. An "
            "arrow leads down to a diamond containing Episode downloaded?; the diamond is marked with the letter B. "
            "From the bottom of the diamond an arrow labelled Yes leads down to a rectangle containing Play the "
            "episode. From the right of the diamond an arrow labelled No leads to a rectangle containing Download the "
            "episode, and an arrow from that rectangle leads back to Play the episode. From Play the episode an arrow "
            "leads down to a box with rounded ends containing the word End.")
    return figure("ex-im-flow", 760, 452, "".join(body), "A flow chart for watching an episode", desc)


@diagram("exam-im-poster")
def _poster():
    bg, cream, gold, red = "#1E1E24", "#F3E9D2", "#E9C46A", "#C0392B"
    body = [rect(10, 10, 400, 560, bg, r=8),
            t(210, 46, "RIVERSIDE MUSEUM OF COMPUTING", 11, cream, SANS, 700, spacing=2),
            t(210, 110, "CRACK", 54, cream, MONO, 800),
            t(210, 162, "THE CODE", 54, cream, MONO, 800),
            t(210, 194, "The secret story of the wartime codebreakers", 14, gold, SERIF, italic=True),
            rect(95, 226, 230, 176, "#3A3A44", r=10)]
    for i, (cx, letter) in enumerate([(152, "K"), (210, "Q"), (268, "X")]):
        body.append(dot(cx, 270, 25, "#C9B79C", stroke="#8A7A60", sw=2))
        body.append(t(cx, 276, letter, 18, "#2B2620", MONO, 800))
    rows_ = ["QWERTZUIO", "ASDFGHJK", "PYXCVBNML"]
    for r, keys in enumerate(rows_):
        y = 322 + r * 26
        x0 = 210 - (len(keys) - 1) * 23 / 2
        for k, ch in enumerate(keys):
            body.append(dot(x0 + k * 23, y, 9, "#56565F", stroke="#7A7A85", sw=1))
            body.append(t(x0 + k * 23, y + 3.5, ch, 9, cream, MONO, 700))
    body.append(group(rect(272, 202, 124, 36, "none", stroke=red, r=4, sw=3)
                      + t(334, 226, "TOP SECRET", 16, red, SANS, 900), -12, 334, 220))
    body += [t(210, 446, "NEW EXHIBITION", 19, gold, SANS, 800, spacing=3),
             t(210, 474, "Open daily 10am to 5pm", 14, cream, SANS),
             t(210, 497, "Free entry", 14, cream, SANS, 700),
             t(210, 534, "Can you break a message in five minutes?", 11, "#B9B2A3", SANS),
             t(210, 551, "Try our codebreaking challenge.", 11, "#B9B2A3", SANS)]
    desc = ("A portrait poster with a very dark grey background. At the top, in small, widely spaced cream capitals "
            "in a plain sans serif font: RIVERSIDE MUSEUM OF COMPUTING. Below it, the largest text, in huge bold "
            "cream capitals in a typewriter style font on two lines: CRACK THE CODE. Under that, in a gold italic "
            "serif font: The secret story of the wartime codebreakers. In the centre is an illustration of a "
            "codebreaking machine: a dark case with three round, cream coloured rotor wheels across the top showing "
            "the letters K, Q and X, and three rows of round letter keys below them. Stamped at an angle across the "
            "top right corner of the machine is a red rectangle containing the words TOP SECRET in bold red capitals. "
            "Below the machine, in widely spaced bold gold capitals: NEW EXHIBITION, then in cream sans serif text: "
            "Open daily 10am to 5pm, and in bold: Free entry. At the bottom, in small grey text on two lines: Can you "
            "break a message in five minutes? Try our codebreaking challenge.")
    return figure("ex-im-poster", 420, 580, "".join(body), "A poster for an exhibition about codebreaking", desc,
                  max_w=420)


@diagram("exam-im-storyboard")
def _storyboard():
    body = [rect(10, 10, 740, 230, PAPER, stroke=LINE, r=10)]
    captions = ["Start", "Presenter talks", "Animation bit", "Title"]
    for i in range(4):
        x = 34 + i * 180
        body.append(rect(x, 44, 160, 112, FILL, stroke=INK, sw=1.6, r=2))
        body.append(t(x + 10, 36, str(i + 1), 14, INK, HAND, anchor="start"))
        body.append(t(x + 80, 186, captions[i], 17, INK, HAND))
    x = 34
    body.append(rect(x + 30, 54, 100, 26, "none", stroke=INK, sw=1.4))
    for r in range(2):
        for c in range(4):
            body.append(rect(x + 20 + c * 32, 96 + r * 26, 22, 12, "none", stroke=INK, sw=1.3))
    x = 214
    body += [dot(x + 80, 76, 12, "none", stroke=INK, sw=1.6), line(x + 80, 88, x + 80, 126, stroke=INK, w=1.6),
             line(x + 80, 100, x + 60, 114, stroke=INK, w=1.6), line(x + 80, 100, x + 102, 92, stroke=INK, w=1.6),
             line(x + 80, 126, x + 66, 148, stroke=INK, w=1.6), line(x + 80, 126, x + 94, 148, stroke=INK, w=1.6)]
    x = 394
    body += [t(x + 80, 92, "1011 0010", 18, INK, MONO, 700), t(x + 64, 124, "0110", 14, INK, MONO, 700),
             t(x + 112, 140, "1001", 12, INK, MONO, 700),
             line(x + 22, 132, x + 42, 116, stroke=INK, w=1.3, arrow=True)]
    x = 574
    body += [t(x + 80, 96, "BYTE SIZE", 19, INK, SANS, 800), t(x + 80, 122, "HISTORY", 19, INK, SANS, 800)]
    desc = ("A storyboard drawn in pencil: four frames in a row, numbered 1 to 4, each with one handwritten word or "
            "phrase underneath. Frame 1 shows a rough drawing of a classroom, with a board at the front and two rows "
            "of desks; underneath it says Start. Frame 2 shows a stick figure with one arm raised; underneath it says "
            "Presenter talks. Frame 3 shows binary numbers floating in space, 1011 0010, 0110 and 1001, with a small "
            "arrow; underneath it says Animation bit. Frame 4 shows the words BYTE SIZE HISTORY in bold capitals; "
            "underneath it says Title. There is no other writing on the page.")
    return figure("ex-im-story", 760, 250, "".join(body), "A storyboard for the start of episode 1", desc)


@diagram("exam-im-wireframe")
def _wireframe():
    body = [rect(10, 10, 740, 430, PAPER, stroke=LINE, r=10),
            rect(120, 40, 520, 292, FILL, stroke=INK, sw=1.8, r=2),
            rect(260, 66, 240, 60, "none", stroke=INK, dash="6 5", r=2), t(380, 103, "TITLE?", 20, INK, HAND),
            rect(170, 156, 170, 120, "none", stroke=INK, r=2), cross(170, 156, 170, 120, stroke=INK),
            t(255, 300, "picture", 16, INK, HAND),
            rect(384, 170, 200, 92, "none", stroke=INK, r=2),
            wavy(400, 568, 196), wavy(400, 540, 218), wavy(400, 556, 240),
            t(484, 290, "names", 16, INK, HAND),
            t(380, 386, "music somewhere?", 18, INK, HAND)]
    desc = ("A wireframe drawn in pencil: a wide rectangle representing the screen. Near the top of the screen is a "
            "dashed box containing the handwritten word TITLE?. Below it on the left is a box with a cross drawn "
            "through it, labelled picture. On the right is a box containing three wavy lines, labelled names. "
            "Underneath the screen is the handwritten note music somewhere?. There is no other writing.")
    return figure("ex-im-wire", 760, 450, "".join(body), "A wireframe for the opening title credits", desc)


# ============================================================ Paper F

@diagram("exam-im-post")
def _post():
    clip = ('<defs><clipPath id="ex-im-post-clip"><rect x="10" y="140" width="460" height="318"/></clipPath></defs>')
    owl = (rect(10, 140, 460, 318, "#E9D8A6")
           + dot(400, 190, 60, "#F3E3B8") + oval(240, 360, 132, 150, "#8D5524")
           + path("M150 228 L132 168 L196 212 Z", stroke="none", fill="#8D5524")
           + path("M330 228 L348 168 L284 212 Z", stroke="none", fill="#8D5524")
           + oval(240, 292, 104, 84, "#C68B59")
           + dot(196, 286, 33, "#FFFFFF") + dot(284, 286, 33, "#FFFFFF")
           + dot(196, 286, 27, "#F4A261") + dot(284, 286, 27, "#F4A261")
           + dot(196, 286, 15, "#1B1B1B") + dot(284, 286, 15, "#1B1B1B")
           + dot(202, 279, 5, "#FFFFFF") + dot(290, 279, 5, "#FFFFFF")
           + path("M240 310 L226 336 L240 350 L254 336 Z", stroke="none", fill="#5C3A1E")
           + path("M170 400 Q200 410 210 430 M250 410 Q270 420 280 440 M300 392 Q320 404 324 424",
                  stroke="#6B4423", w=3))
    body = [clip, rect(10, 10, 460, 580, "#FFFFFF", stroke="#D5D9DF", r=14),
            dot(46, 50, 20, "#2D6A4F"), t(46, 57, "H", 18, "#FFFFFF", SANS, 800),
            t(76, 46, "Hollybrook Animal Sanctuary", 15, "#1B1B1B", SANS, 700, anchor="start"),
            t(76, 65, "Sponsored", 11.5, "#6B7280", SANS, anchor="start"),
            t(24, 104, "Luna was found with a broken wing.", 15, "#1B1B1B", SANS, anchor="start"),
            t(24, 126, "Thanks to you, tonight she flew again.", 15, "#1B1B1B", SANS, anchor="start"),
            '<g clip-path="url(#ex-im-post-clip)">%s</g>' % owl,
            t(24, 488, "2,341 likes · 418 shares", 12.5, "#374151", SANS, anchor="start"),
            t(24, 532, "Every £5 feeds a patient for a week", 13, "#374151", SANS, 600, anchor="start"),
            rect(304, 506, 150, 44, "#D9480F", r=22), t(379, 534, "Donate £5 now", 16, "#FFFFFF", SANS, 800)]
    desc = ("A social media post shown as a white card. At the top left is a small round dark green logo with the "
            "letter H, next to the name Hollybrook Animal Sanctuary in bold, with the word Sponsored underneath in "
            "small grey text. Below, in plain black text on two lines: Luna was found with a broken wing. Thanks to "
            "you, tonight she flew again. Most of the post is a close up photograph of a brown owl on a pale, warm "
            "yellow background; the owl fills the picture and looks straight out at the viewer with large orange "
            "eyes. Under the photograph, in small grey text: 2,341 likes, 418 shares. At the bottom left, in grey "
            "text: Every £5 feeds a patient for a week. At the bottom right is a bright orange rounded button "
            "with the words Donate £5 now in bold white text.")
    return figure("ex-im-post", 480, 600, "".join(body), "A social media post by an animal charity", desc, max_w=480)


@diagram("exam-im-mindmap")
def _mindmap():
    cx, cy = 380, 220
    body = [rect(10, 10, 740, 420, PAPER, stroke=LINE, r=10)]
    nodes = [(170, 96, "radio"), (590, 96, "posts"), (170, 344, "website"), (590, 344, "money?")]
    for x, y, s in nodes:
        body.append(path("M%s %s Q%s %s %s %s" % (cx, cy, (cx + x) / 2, (cy + y) / 2 + 18, x, y), stroke=INK, w=1.6))
    body.append(path("M590 96 Q650 120 672 172", stroke=INK, w=1.4))
    body.append(oval(cx, cy, 92, 44, FILL, stroke=INK, sw=1.8))
    body.append(t(cx, cy + 7, "Campaign", 22, INK, HAND))
    for x, y, s in nodes:
        body.append(oval(x, y, 62, 28, FILL, stroke=INK, sw=1.5))
        body.append(t(x, y + 6, s, 18, INK, HAND))
    body.append(oval(672, 196, 52, 24, FILL, stroke=INK, sw=1.4))
    body.append(t(672, 202, "photos?", 16, INK, HAND))
    desc = ("A hand drawn mind map. In the centre is an oval containing the word Campaign. Four curved lines lead "
            "from it to four smaller ovals: radio at the top left, posts at the top right, website at the bottom "
            "left and money? at the bottom right. One more line leads from posts to a small oval containing "
            "photos?. There is nothing else on the page, and everything is written in the same colour.")
    return figure("ex-im-mind", 760, 440, "".join(body), "A mind map for planning the campaign", desc)
