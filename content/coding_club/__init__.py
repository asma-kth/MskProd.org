"""The Coding Club: five tracks of eleven projects, one a session (six to
start with, then five more), then three advanced projects each, bigger
builds over two or three sessions.

A project is a list of steps, each with what to do, the code as it stands
after the step (the page highlights the lines that are new), and a picture
of what the student should see or click. The tracks are written in
python_track, microbit_track, web_track, games_track and apps_track; page
builds them.

Every program is run while the site is built (see runner): a step whose
code does not run, or does not draw what its picture claims, stops the
build. Pictures are drawn, not photographed (see draw and ai).
"""
from . import draw, runner, web, ai

# Days 1 to 6 are a track's first six projects and days 7 to 11 its five
# more; the days after those are its advanced projects.
FIRST = 6
DAYS = 11


def change(code, *pairs):
    """The code with each (old, new) pair swapped in, for a step built from
    the one before. Each old text must be in the code exactly once, so a
    step can never change the wrong line."""
    for old, new in pairs:
        if code.count(old) != 1:
            raise SystemExit("Coding Club: %r is in the code %d times, not once" % (old, code.count(old)))
        code = code.replace(old, new)
    return code


class Step(object):
    def __init__(self, title, text, code=None, files=None, pic=None, pics=None, caption=None, label=None,
                 tip=None, watch=None, actions=(), scene=None, at=None, hi=None, sensors=(), inputs=(), show=None,
                 pressed=None, values=None, height=None, fit=None):
        self.title = title
        self.text = text
        self.code = code
        self.files = files
        self.pic = pic
        self.pics = pics
        self.caption = caption
        self.label = label
        self.tip = tip
        self.watch = watch
        self.actions = actions
        self.scene = scene
        self.at = at
        self.hi = hi
        self.sensors = sensors
        self.inputs = inputs
        self.show = show
        self.pressed = pressed
        self.values = values
        self.height = height
        # (width, height, rest): a live page that is mostly a canvas, see draw.browser
        self.fit = fit


class Challenge(object):
    def __init__(self, title, text, hint=None, answer=None, files=None, pic=None, inputs=()):
        self.title = title
        self.text = text
        self.hint = hint
        self.answer = answer
        self.files = files
        self.pic = pic
        self.inputs = inputs


class Project(object):
    def __init__(self, day, slug, title, blurb, minutes, learn, need, steps, test, challenges, teacher,
                 words=(), file=None, result=None, result_caption=None, icon="i-code"):
        self.day = day
        self.slug = slug
        self.title = title
        self.blurb = blurb
        self.minutes = minutes
        self.learn = learn
        self.need = need
        self.steps = steps
        self.test = test
        self.challenges = challenges
        self.teacher = teacher
        self.words = words
        self.file = file
        self.result = result
        self.result_caption = result_caption
        self.icon = icon
        self.track = None

    @property
    def advanced(self):
        """Days 12 to 14 are the track's three advanced projects: bigger
        builds for students who have finished the eleven."""
        return self.day > DAYS

    @property
    def more(self):
        """Days 7 to 11: five more projects of one session each, after the
        first six."""
        return FIRST < self.day <= DAYS

    @property
    def label(self):
        return "Advanced %d" % (self.day - DAYS) if self.advanced else "Day %d" % self.day


class Track(object):
    def __init__(self, slug, name, short, blurb, icon, tool, tool_url, setup, teacher, projects, kit,
                 lang, colour, showcase=-1, games=False):
        self.slug = slug
        self.name = name
        self.short = short
        self.blurb = blurb
        self.icon = icon
        self.tool = tool
        self.tool_url = tool_url
        self.setup = setup
        self.teacher = teacher
        self.projects = projects
        self.kit = kit
        self.lang = lang
        self.colour = colour
        # the hub's picture for the track comes from its first six projects
        self.showcase = [p for p in projects if p.day <= FIRST][showcase]
        days = [p.day for p in projects]
        if days != sorted(days) or len(set(days)) != len(days):
            raise SystemExit("Coding Club %s: the projects' days are out of order or repeated: %s" % (slug, days))
        # games pause on their pages until clicked, and their thumbnails run
        self.games = games
        for p in projects:
            p.track = self


# ---------------------------------------------------------------- pictures
# A picture is drawn when its page is built, from the step it belongs to.

class Pic(object):
    caption = ""
    label = ""

    def html(self, step, project):
        raise NotImplementedError


class Thonny(Pic):
    """Thonny, with the step's program (or the one given) in the editor."""

    def __init__(self, caption, label, code=None, file=None, shell=None, hi=None, dialog=None, mark=True):
        self.caption, self.label = caption, label
        self.code, self.file, self.shell, self.hi, self.dialog, self.mark = code, file, shell, hi, dialog, mark

    def html(self, step, project):
        code = self.code if self.code is not None else (step.code if step else "")
        marks = step.new_lines if (step is not None and self.mark and self.code is None) else ()
        inner = draw.thonny(code, self.file or (project.file if project else "untitled"), self.shell, self.hi,
                            marks, dialog=self.dialog)
        return draw.figure("thonny", inner, self.caption, self.label, 640)


class Turtle(Pic):
    """The turtle's window after the program has run."""

    def __init__(self, caption="", label="", code=None, inputs=()):
        self.caption, self.label, self.code, self.inputs = caption, label, code, inputs

    def html(self, step, project):
        code = self.code if self.code is not None else step.code
        rec = runner.run_turtle(code, where(project, step), self.inputs or (step.inputs if step else ()))
        return draw.figure("turtle", draw.turtle_window(rec), self.caption, self.label, 640)


class Window(Pic):
    """The tkinter window after the program has run and the actions are done."""

    def __init__(self, caption="", label="", code=None, actions=()):
        self.caption, self.label, self.code, self.actions = caption, label, code, actions

    def html(self, step, project):
        code = self.code if self.code is not None else step.code
        body, dialogs = runner.run_tk(code, where(project, step), self.actions)
        width = 340
        import re
        m = re.search(r'--w:(\d+)', body)
        if m:
            width = int(m.group(1)) + 40
        return draw.figure("tk", draw.tk_window(body, dialogs), self.caption, self.label, width)


class Microbit(Pic):
    """The micro:bit Python Editor with the program, and the simulator's
    board at a moment of a scene: at is the time in milliseconds, or show
    picks the first moment the lights show a picture (a built in image's
    name, five rows of 0 to 9 joined by colons, or a single letter)."""

    def __init__(self, caption="", label="", code=None, scene=None, at=None, hi=None, sensors=(), editor=True,
                 values=None, pressed=None, mark=True, show=None, focus=False):
        self.caption, self.label, self.code, self.scene, self.at = caption, label, code, scene, at
        self.hi, self.sensors, self.editor, self.values, self.pressed, self.mark = (hi, sensors, editor, values,
                                                                                     pressed, mark)
        # focus: scroll the code to the biggest group of new lines when they do not all fit
        self.show, self.focus = show, focus

    def html(self, step, project):
        code = self.code if self.code is not None else step.code
        scene = dict(self.scene or {})
        at = self.at if self.at is not None else scene.get("until", 8000) - 1
        scene.setdefault("until", at + 1)
        sim = runner.run_microbit(code, where(project, step), scene)
        if self.show is not None:
            want = picture_grid(self.show, where(project, step))
            hits = [t for t, g in sim.frames if [list(r) for r in g] == want]
            if not hits:
                raise SystemExit("%s: the lights never show %r in this scene" % (where(project, step), self.show))
            grid = want
        else:
            grid = sim.frame_at(at)
        marks = step.new_lines if (step is not None and self.mark and self.code is None) else ()
        values = dict(self.values or {})
        for key in ("temp", "light", "sound"):
            if key in scene and key not in values and not isinstance(scene[key], list):
                values[key] = scene[key]
        if not self.editor:
            return draw.figure("mb-board", draw.microbit_board(grid, self.hi, pressed=self.pressed), self.caption,
                               self.label, 360)
        inner = draw.microbit_editor(code, grid, self.hi, marks, self.sensors,
                                     project=project.title if project else "My project", pressed=self.pressed,
                                     values=values, focus=self.focus)
        return draw.figure("mb-editor", inner, self.caption, self.label, 860)


def picture_grid(show, where_):
    if show in runner.IMAGES:
        rows = runner.IMAGES[show]
    elif len(show) == 1:
        return runner.glyph(show, where_)
    else:
        rows = show
    return [[int(c) for c in r] for r in rows.split(":")]


class Browser(Pic):
    """The page as it is after the step, live, in a browser window."""

    def __init__(self, caption="", label="", files=None, height=380, address=None, thumb=False, fit=None,
                 scripts=False):
        self.caption, self.label, self.files, self.height, self.address = caption, label, files, height, address
        self.thumb = thumb
        self.fit = fit
        # a page whose picture needs its script even as a thumbnail, because the script builds it
        self.scripts = scripts

    def html(self, step, project):
        files = self.files or step.files
        title = "%s after step %d" % (project.title, step.number) if step else project.title
        game = bool(project is not None and getattr(project.track, "games", False))
        pause = ("thumb" if self.thumb else "step") if game else None
        inner = draw.browser(web.srcdoc(files, pause), self.address or "%s/index.html" % project.slug, self.height,
                             title, self.thumb, scripts=game or self.scripts, fit=None if self.thumb else self.fit)
        return draw.figure("browser", inner, self.caption, self.label, None, live=not self.thumb)


class Studio(Pic):
    """The Web Studio, with a file open."""

    def __init__(self, caption, label, tab="index.html", hi=None, files=None, preview=None, project_name=None,
                 mark=True):
        self.caption, self.label, self.tab, self.hi, self.files = caption, label, tab, hi, files
        self.preview, self.project_name, self.mark = preview, project_name, mark

    def html(self, step, project):
        files = self.files or (step.files if step else {"index.html": ""})
        marks = step.new_lines_in.get(self.tab, ()) if (step is not None and self.mark and not self.files) else ()
        inner = draw.studio(files, self.tab, self.hi, marks, preview=self.preview,
                            project=self.project_name or (project.title if project else "My page"))
        return draw.figure("studio", inner, self.caption, self.label, 900)


class AppScreen(Pic):
    """One of App Inventor's other screens: its menus, dialogs and the
    Companion app."""

    def __init__(self, kind, caption, label, **kw):
        self.kind, self.caption, self.label, self.kw = kind, caption, label, kw

    def html(self, step, project):
        return ai.screen_pic(self.kind, self.caption, self.label, **self.kw)


class Board(Pic):
    """Just a micro:bit, lit as given (rows of 0 to 9)."""

    def __init__(self, caption, label, rows, hi=None, pressed=None):
        self.caption, self.label, self.rows, self.hi, self.pressed = caption, label, rows, hi, pressed

    def html(self, step, project):
        grid = [[int(c) for c in r] for r in self.rows.split(":")]
        return draw.figure("mb-board", draw.microbit_board(grid, self.hi, pressed=self.pressed), self.caption,
                           self.label, 360)


class Html(Pic):
    """A picture written by hand."""

    def __init__(self, kind, inner, caption, label, design=None):
        self.kind, self.inner, self.caption, self.label, self.design = kind, inner, caption, label, design

    def html(self, step, project):
        return draw.figure(self.kind, self.inner, self.caption, self.label, self.design)


def where(project, step):
    if project is None:
        return "a Coding Club picture"
    if step is None:
        return "%s/%s" % (project.track.slug, project.slug)
    return "%s/%s step %d" % (project.track.slug, project.slug, step.number)


def render_pic(pic, step, project):
    if isinstance(pic, ai.Pic):
        return pic.render()
    return pic.html(step, project)


def tracks():
    from . import python_track, microbit_track, web_track, games_track, apps_track
    return [python_track.TRACK, microbit_track.TRACK, web_track.TRACK, games_track.TRACK, apps_track.TRACK]


def count():
    """How many projects the club has, in all its tracks."""
    return sum(len(t.projects) for t in tracks())
