"""Runs, explains and marks a student's Python program.

This one file is used twice. The Coding Lab's editor sends it to the browser,
where it runs inside Pyodide, in a worker; and the build runs it in ordinary
Python, to draw each task's pictures from real output and to prove that every
check passes the right programs and fails the wrong ones.

How input() works in a browser: a program cannot wait for typing there, so a
run that reaches input() stops, the page asks for the answer, and the program
is run again from the top with the answers so far. The second run is the same
as the first (the same random numbers, clock and files), what was already on
the screen is not printed again, and waits already waited are skipped, so to
the student it simply carries on.
"""
import ast
import builtins
import os
import random
import re
import sys
import time

NAME = "main.py"
MAX_OUT = 60000      # characters a program may print before it is stopped
MAX_LINES = 4000     # and lines
LOOP_SECS = 8        # seconds without printing, asking or waiting before a loop is called endless


class Waiting(BaseException):
    """input() needs an answer nobody has typed yet."""


class Halt(BaseException):
    """The program is stopped: an endless loop, or far too much printing."""

    def __init__(self, why, line=None):
        BaseException.__init__(self, why)
        self.why = why
        self.line = line


# ---------------------------------------------------------------- running

class _Out(object):
    """Stands in for the screen. Text goes out in small batches."""

    def __init__(self, run):
        self.run = run
        self.encoding = "utf-8"

    def write(self, s):
        self.run.write(str(s), "out")
        return len(str(s))

    def flush(self):
        self.run.flush()

    def isatty(self):
        return False


class Run(object):
    """One go at running a program. emit(kind, text) is called with what to
    show: kind is "out" for printing and "in" for what the student typed."""

    def __init__(self, src, answers=(), seed=1, clock=None, skip=0, files=None, emit=None, max_steps=None,
                 fast=True, pick=None, forced=None, home=None):
        self.src = src
        self.answers = list(answers)
        self.seed = seed
        self.clock = clock if clock is not None else {}      # every time the program read, for when it is run again
        self.skip = skip
        self.files = dict(files or {})
        self.emit = emit
        self.max_steps = max_steps
        self.fast = fast            # no real waiting: for marking and for the build
        self.pick = pick            # chooses the answer to a question, for marking
        self.forced = list(forced or [])
        self.home = home
        self.buf = []
        self.sent = 0
        self.total = 0
        self.lines = 0
        self.out = []               # everything printed, without what was typed
        self.screen = []            # everything on the screen, as (kind, text)
        self.asked = []             # each question's wording
        self.since = 0              # how much was printed before the last answer
        self.calls = {}             # how many times each of the program's own functions was used
        self.steps = 0
        self.stopped = None
        self.tick = 0
        self.last_flush = 0.0
        self.quiet_since = 0.0
        self.g = {}

    # -- the screen
    def write(self, s, kind):
        if not s:
            return
        if self.stopped:
            raise self.stopped
        if kind == "out":
            self.out.append(s)
        if self.screen and self.screen[-1][0] == kind:
            self.screen[-1][1].append(s)
        else:
            self.screen.append((kind, [s]))
        self.total += len(s)
        self.lines += s.count("\n")
        if self.total > self.skip:
            fresh = s[max(0, len(s) - (self.total - self.skip)):]
            self.buf.append((kind, fresh))
            now = _real["perf_counter"]()       # the program's own time may be one it has seen before
            self.quiet_since = now
            if now - self.last_flush > 0.05:
                self.flush()
        if self.total > MAX_OUT or self.lines > MAX_LINES:
            self.halt("flood")

    def flush(self):
        if self.emit and self.buf:
            for kind, text in _merge(self.buf):
                self.emit(kind, text)
        self.buf = []
        self.last_flush = _real["perf_counter"]()

    def halt(self, why):
        line, f = None, sys._getframe()
        while f:
            if f.f_code.co_filename == NAME:
                line = f.f_lineno
                break
            f = f.f_back
        self.stopped = Halt(why, line)
        raise self.stopped

    # -- what the program can call
    def input(self, prompt=""):
        if self.stopped:
            raise self.stopped
        text = str(prompt)
        above = [x for x in "".join(self.out[max(self.since, len(self.out) - 24):]).split("\n") if re.search(r"\w", x)][-3:]
        if text:
            self.write(text, "out")
        if not re.search(r"\w", text) and above:
            self.asked.append(above.pop())      # print the question, then input(), is a question too
        else:
            self.asked.append(text)
        if self.pick:
            v = self.pick(self.asked[-1], above[::-1])
        elif self.tick < len(self.answers):
            v = self.answers[self.tick]
        else:
            v = None
        if v is None:
            self.flush()
            self.stopped = Waiting()
            raise self.stopped
        self.tick += 1
        self.write(v + "\n", "in")
        self.since = len(self.out)
        self.quiet_since = _real["perf_counter"]()
        return v

    def sleep(self, secs=0):
        secs = float(secs)
        if secs < 0:
            raise ValueError("sleep length must be non-negative")
        if self.fast or self.tick < len(self.answers):
            return
        self.flush()
        _real["sleep"](min(secs, 60))
        self.quiet_since = _real["perf_counter"]()

    def timer(self, name):
        real = _real[name]
        spot = [0]

        def read():
            i = spot[0]
            spot[0] += 1
            key = (name, i)
            if key not in self.clock:
                self.clock[key] = real()
            return self.clock[key]
        return read

    def trace(self, frame, event, arg):
        if frame.f_code.co_filename != NAME:
            return None
        name = frame.f_code.co_name
        self.calls[name] = self.calls.get(name, 0) + 1
        return self.trace_line

    def trace_line(self, frame, event, arg):
        if event == "line":
            if self.stopped:       # a program may not catch its own stopping
                raise self.stopped
            self.steps += 1
            if self.max_steps:
                if self.steps > self.max_steps:
                    self.stopped = Halt("loop", frame.f_lineno)
                    raise self.stopped
            elif self.steps % 2000 == 0 and _real["perf_counter"]() - self.quiet_since > LOOP_SECS:
                self.stopped = Halt("loop", frame.f_lineno)
                raise self.stopped
        return self.trace_line

    # -- go
    def go(self):
        """Run it. The result says how it ended: done, wait or error."""
        try:
            code = compile(self.src, NAME, "exec")
        except (SyntaxError, ValueError) as e:
            return {"end": "error", "error": explain(e, self.src)}
        cwd, home = os.getcwd(), self.home
        if home:
            os.makedirs(home, exist_ok=True)
            os.chdir(home)
            for f in os.listdir(home):
                if os.path.isfile(f):
                    os.remove(f)
            for f, text in self.files.items():
                with open(f, "w", encoding="utf-8", newline="") as h:
                    h.write(text)
        old = (sys.stdout, sys.stderr, builtins.input, random.seed, random.randint, random.randrange, random.choice,
               random.random, random.shuffle)
        times = {k: getattr(time, k) for k in _real}
        g = self.g = {"__name__": "__main__", "__builtins__": builtins, "__file__": NAME}
        g["exit"] = g["quit"] = _leave
        try:
            sys.stdout = sys.stderr = _Out(self)
            builtins.input = self.input
            random.seed(self.seed)
            seeded = random.getstate()
            random.seed = lambda a=None, version=2: old[3](a, version) if a is not None else random.setstate(seeded)
            if self.forced:
                _force(self.forced)
            time.sleep = self.sleep
            for k in _real:
                if k != "sleep":
                    setattr(time, k, self.timer(k))
            self.quiet_since = self.last_flush = _real["perf_counter"]()
            sys.settrace(self.trace)
            try:
                exec(code, g)
            finally:
                sys.settrace(None)
            if self.stopped:
                raise self.stopped
            res = {"end": "done"}
        except SystemExit:
            res = {"end": "done"}
        except Waiting:
            res = {"end": "wait"}
        except Halt as e:
            res = {"end": "error", "error": _halted(e, self.src)}
        except BaseException as e:   # the student's own mistake, whatever it is
            if self.stopped:
                res = {"end": "wait"} if isinstance(self.stopped, Waiting) else \
                    {"end": "error", "error": _halted(self.stopped, self.src)}
            else:
                res = {"end": "error", "error": explain(e, self.src, g)}
        finally:
            sys.settrace(None)
            (sys.stdout, sys.stderr, builtins.input, random.seed, random.randint, random.randrange, random.choice,
             random.random, random.shuffle) = old
            for k, v in times.items():
                setattr(time, k, v)
        self.stopped = None
        self.flush()
        if home:
            res["files"] = _read_all(home)
            os.chdir(cwd)
        res["shown"] = max(self.total, self.skip)
        return res

    def text(self):
        return "".join(self.out)

    def reply(self):
        """What was printed after the last answer."""
        return "".join(self.out[self.since:])

    def console(self):
        return [(k, "".join(v)) for k, v in self.screen]


_real = {"sleep": time.sleep, "time": time.time, "perf_counter": time.perf_counter, "monotonic": time.monotonic}


def _leave(*_):
    raise SystemExit


def _merge(parts):
    out = []
    for kind, text in parts:
        if out and out[-1][0] == kind:
            out[-1][1].append(text)
        else:
            out.append((kind, [text]))
    return [(k, "".join(v)) for k, v in out]


def _read_all(home):
    files = {}
    for f in sorted(os.listdir(home)):
        if os.path.isfile(f) and os.path.getsize(f) < 200000:
            try:
                with open(f, encoding="utf-8", newline="") as h:
                    files[f] = h.read()
            except (UnicodeDecodeError, OSError):
                pass
    return files


def _force(values):
    """Random numbers a test chooses: each call takes the next value. A value to
    choose by name comes with its usual place in the list, as ["paper", 1], for
    programs that pick a number instead."""
    spot = [0]

    def take():
        v = values[spot[0] % len(values)]
        spot[0] += 1
        return v if isinstance(v, (list, tuple)) else (v, None)

    def randint(a, b):
        v, place = take()
        return min(max(int(v) if place is None else a + place, a), b)

    def randrange(a, b=None, step=1):
        r = range(a) if b is None else range(a, b, step)
        v, place = take()
        v = int(v) if place is None else r[place % len(r)]
        return v if v in r else r[v % len(r)]

    def choice(seq):
        v, place = take()
        return v if v in seq else seq[(int(v) if isinstance(v, (int, float)) else place or 0) % len(seq)]

    random.randint, random.randrange, random.choice = randint, randrange, choice
    random.random = lambda: (lambda v, place: (float(v) % 100) / 100 if place is None else (place + .5) / 3)(*take())
    random.shuffle = lambda x: None


# ------------------------------------------------------------- explaining

def _halted(e, src):
    where = " on line %d" % e.line if e.line else ""
    if e.why == "flood":
        return {"kind": "Stopped", "line": e.line, "said": "",
                "tip": "Your program printed thousands of lines, so the loop%s needs a way to end." % where}
    return {"kind": "Stopped", "line": e.line, "said": "",
            "tip": "The loop%s never ended, so check that something inside it changes the condition." % where}


def _close(word, options):
    """The option a student most likely meant, or None."""
    low = word.lower()
    for o in options:
        if o.lower() == low and o != word:
            return o
    best = None
    for o in options:
        if abs(len(o) - len(word)) > 1 or min(len(o), len(word)) < 3:
            continue
        d = _distance(word.lower(), o.lower())
        if d <= (1 if len(word) < 6 else 2) and (best is None or d < best[0]):
            best = (d, o)
    return best[1] if best else None


def _distance(a, b):
    """How many slips apart two words are; two letters swapped is one slip."""
    prev2, prev = None, list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        row = [i]
        for j, y in enumerate(b, 1):
            v = min(prev[j] + 1, row[j - 1] + 1, prev[j - 1] + (x != y))
            if prev2 and j > 1 and x == b[j - 2] and a[i - 2] == y:
                v = min(v, prev2[j - 2] + 1)
            row.append(v)
        prev2, prev = prev, row
    return prev[-1]


COMMON = ["print", "input", "int", "float", "str", "len", "range", "sum", "max", "min", "sorted", "round", "open", "list",
          "True", "False", "None"]
KEYWORDS = ["if", "elif", "else", "for", "while", "def", "return", "import", "in", "and", "or", "not", "with", "try", "except"]
OPENERS = ("if", "elif", "else", "for", "while", "def", "with", "try", "except", "finally", "class")


def _strip(line):
    """A line without its comment and with its text blanked, to look at its shape."""
    out, q = "", None
    for i, c in enumerate(line):
        if q:
            if c == q:
                q = None
                out += c
            else:
                out += "_"
        elif c in "\"'":
            q = c
            out += c
        elif c == "#":
            break
        else:
            out += c
    return out, q


def explain(e, src, g=None):
    """An error as a student needs it: which line, what Python said and one
    sentence on what to do."""
    lines = src.split("\n")
    kind, said = type(e).__name__, str(e)
    line = None
    if isinstance(e, SyntaxError):
        said = e.msg or ""
        line = e.lineno
    else:
        tb = e.__traceback__
        while tb:
            if tb.tb_frame.f_code.co_filename == NAME:
                line = tb.tb_lineno
            tb = tb.tb_next
    if line and line > len(lines):
        line = len(lines)
    text = lines[line - 1] if line else ""
    tip = None
    if isinstance(e, SyntaxError):
        line, tip = _syntax(e, said, lines, line or 1)
    elif isinstance(e, NameError):
        m = re.search(r"'([^']+)'", said)
        name = m.group(1) if m else ""
        mine = [k for k in (g or {}) if not k.startswith("__")]
        bare, _ = _strip(text)
        called = re.search(r"\b%s\s*\(" % re.escape(name), bare)
        same = [k for k in COMMON if k.lower() == name.lower()]
        near = _close(name, mine) or (_close(name, COMMON) if called or same else None)
        if isinstance(e, UnboundLocalError):
            tip = "Give `%s` a value inside the function, or pass it in through the brackets." % name
        elif near:
            tip = "Python cannot find `%s`: did you mean `%s`?" % (name, near)
        elif called:
            tip = "Python cannot find a function called `%s`: check the spelling, and that its `def` comes first." % name
        elif re.search(r"(print|input)\s*\(\s*%s\b" % re.escape(name), bare) or re.search(r"=\s*%s\s*$" % re.escape(name), bare):
            tip = "If `%s` is text it needs speech marks, and if it is a variable it needs a value first." % name
        else:
            tip = "`%s` has no value yet: check the spelling, or give it a value on an earlier line." % name
    elif isinstance(e, TypeError):
        if "can only concatenate str" in said or ("unsupported operand" in said and "'str'" in said) or "must be str, not" in said:
            if re.search(r"concatenate str", said) and re.search(r"[\"']\s*\+|\+\s*[\"']", text):
                tip = "`+` cannot join text and a number, so use a comma instead, or `str()` around the number."
            else:
                tip = "One of these is text, so put `int()` around it before you do any maths."
        elif "not supported between instances" in said:
            tip = "You are comparing text with a number, so put `int()` around the text first."
        elif "missing" in said and "argument" in said:
            tip = "This function needs more values in its brackets: check them against the `def` line."
        elif "positional argument" in said:
            tip = "This function was given too many values: check the brackets against the `def` line."
        elif "is not callable" in said:
            tip = "Only functions take round brackets: is a variable using the same name, or is there a missing comma or `*`?"
        elif "is not subscriptable" in said:
            tip = "Square brackets only work on a list, some text or a dictionary, and this is something else."
        elif "indices must be integers" in said:
            tip = "The number in square brackets must be a whole number: try `int()` around it."
        elif "is not iterable" in said:
            tip = "A `for` loop needs a list or `range()`, so `for i in range(5):` rather than `for i in 5:`."
        elif "unsupported operand" in said and "NoneType" in said:
            tip = "One of these is empty: does your function `return` its answer?"
        elif "write() argument must be str" in said:
            tip = "Files only hold text, so put `str()` around the number."
    elif isinstance(e, ValueError):
        m = re.search(r"invalid literal for int\(\) with base 10: (.*)$", said)
        if m:
            got = m.group(1)
            tip = "`int()` needs a whole number, but it was given %s." % ("nothing" if got in ("''", '""') else got) \
                if got.count("\\n") == 0 else "`int()` needs a whole number: check the text you gave it."
        elif "could not convert string to float" in said:
            tip = "`float()` needs a number, but it was given text."
        elif "unpack" in said:
            tip = "The line did not split into that many parts: check the commas in the data."
        elif "not in list" in said:
            tip = "That item is not in the list: check the spelling, or test with `in` first."
    elif isinstance(e, IndexError):
        tip = "There is no item at that position: a list of 3 items has positions 0, 1 and 2."
    elif isinstance(e, KeyError):
        tip = "The dictionary has no key %s: check the spelling and the capital letters." % said
    elif isinstance(e, ZeroDivisionError):
        tip = "Nothing can be divided by zero: is a list empty, or a number still 0?"
    elif isinstance(e, FileNotFoundError):
        tip = "There is no file with that name yet: check the spelling, or write the file first."
    elif isinstance(e, AttributeError):
        m = re.search(r"'(\w+)' object has no attribute '(\w+)'", said)
        if m:
            what, name = m.group(1), m.group(2)
            real = {"list": "append remove insert sort index pop count reverse", "str": "upper lower strip split isdigit replace title",
                    "dict": "keys values items get pop"}.get(what, "").split()
            near = _close(name, real) or {"add": "append", "push": "append"}.get(name if what == "list" else "")
            tip = "There is no `.%s`%s." % (name, ": did you mean `.%s`?" % near if near else " here: check the spelling") if not near \
                else "There is no `.%s`: did you mean `.%s`?" % (name, near)
            if what == "NoneType":
                tip = "This is empty: does your function `return` its answer?"
        elif "has no attribute" in said:
            tip = "Check the spelling after the dot."
    elif isinstance(e, ModuleNotFoundError):
        m = re.search(r"\b(?:import|from)\s+(\w+)", text) or re.search(r"'([\w.]+)'", said)
        name = m.group(1) if m else "that"
        near = _close(name, ["random", "time", "math", "datetime"])
        tip = "Did you mean `import %s`?" % near if near else "This editor does not have `%s`." % name
    elif isinstance(e, MemoryError):
        tip = "Something on this line grew until the memory was full: check the loop round it."
    elif isinstance(e, RecursionError):
        tip = "A function keeps calling itself: call it from the main program instead."
    elif isinstance(e, EOFError):
        tip = "The program asked a question that nobody answered."
    if not tip:
        tip = "Read this line slowly, and check each word and symbol."
    return {"kind": kind, "line": line, "said": said, "tip": tip}


def _syntax(e, said, lines, n):
    """The line to look at, and the tip, for a mistake in how the code is written."""
    text = lines[n - 1] if 0 < n <= len(lines) else ""
    bare, open_quote = _strip(text)
    word = re.match(r"\s*(\w+)", bare)
    word = word.group(1) if word else ""
    if re.search(r"'[^'\"]*\w'\w", text) and "\"" not in text and ("unterminated" in said or "invalid syntax" in said or "comma" in said):
        return n, "The apostrophe ends the text too soon, so put double speech marks `\"` around this text instead."
    if "unterminated" in said and "string" in said or (open_quote and "EOL" in said):
        return n, "A speech mark is missing: text needs one at each end."
    if "was never closed" in said:
        return n, "A bracket is opened on this line but never closed."
    m = re.search(r"unmatched '(.)'", said)
    if m:
        return n, "There is one `%s` too many on this line." % m.group(1)
    if "does not match opening" in said:
        return n, "The brackets on this line do not match: each kind closes with its own partner."
    if word == "else" and re.search(r"else\s+[^:\s]", bare):
        return n, "`else` has no question of its own: use `elif` if you need to test something."
    if "expected ':'" in said and not bare.rstrip().endswith(":"):
        return n, "Add a colon `:` at the end of this line."
    m = re.search(r"(\+|-|\*|/|=|<|>|,|\band|\bor|\bnot|\bin)\s*$", bare)
    if m and "invalid syntax" in said:
        return n, "This line is not finished: something must come after `%s`." % m.group(1)
    if word == "def" and re.search(r"\([^)]*\w\s+\w", bare):
        return n, "Put a comma between the names in the brackets."
    if isinstance(e, IndentationError):
        if "expected an indented block" in said:
            m = re.search(r"after .* on line (\d+)", said)
            what = " because it belongs inside line %s" % m.group(1) if m else ""
            return n, "Press Tab at the start of this line%s." % what
        if "unexpected indent" in said:
            return n, "This line has extra spaces at the start: delete them."
        if "unindent does not match" in said:
            return n, "Line this up with the lines above: each step in is 4 spaces, or one press of Tab."
        return n, "Check the spaces at the start of this line."
    if "cannot assign to" in said or "Maybe you meant '=='" in said:
        if re.match(r"\s*(if|elif|while)\b", bare):
            return n, "Use two equals signs `==` to compare: one `=` stores a value."
        return n, "The name goes on the left of `=` and the value on the right, and a name has no spaces."
    if word in ("if", "elif", "while") and re.search(r"[^=!<>]=[^=]", bare):
        return n, "Use two equals signs `==` to compare: one `=` stores a value."
    if "Perhaps you forgot a comma" in said:
        if bare.count('"') % 2 or bare.count("'") % 2:
            return n, "Check the speech marks: text needs one at each end."
        return n, "Something is missing between two parts of this line: a comma, a `+` or a speech mark."
    if "Missing parentheses in call to 'print'" in said:
        return n, "`print` needs round brackets, like `print(\"Hello\")`."
    if "invalid decimal literal" in said or re.match(r"\s*\d\w*\s*=", bare):
        return n, "A variable name cannot start with a number."
    if "invalid character" in said:
        return n, "One of the symbols on this line is not the plain one: type the speech marks and brackets again."
    if word.lower() in OPENERS and word not in OPENERS:
        return n, "Python needs small letters here: `%s`, not `%s`." % (word.lower(), word)
    if word in OPENERS and not bare.rstrip().endswith(":"):
        return n, "Add a colon `:` at the end of this line."
    if word in ("else", "elif", "except"):
        return n, "`%s` must line up with its `%s`, with only indented lines between them." % (word, "try" if word == "except" else "if")
    near = _close(word, KEYWORDS + COMMON) if word else None
    if near and near != word:
        return n, "Did you mean `%s`?" % near
    if re.match(r"\s*\w+\s+\w+\s*=", bare):
        return n, "A variable name cannot have a space in it: join the words with an underscore `_`."
    if n > 1 and "invalid syntax" in said:
        above, _ = _strip(lines[n - 2])
        if above.count("(") > above.count(")"):
            return n - 1, "A bracket is opened on this line but never closed."
    return n, "Python cannot read this line: check the brackets, speech marks and colon."


# ---------------------------------------------------------------- marking

def _calls(tree, name):
    out = []
    for x in ast.walk(tree):
        if isinstance(x, ast.Call):
            f = x.func
            if isinstance(f, ast.Name) and f.id == name or isinstance(f, ast.Attribute) and f.attr == name:
                out.append(x)
    return out


def _assigned(tree):
    names = set()
    for x in ast.walk(tree):
        if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store):
            names.add(x.id)
    return names


def uses(tree, src, what):
    """How many times a program uses something. what is a function's name with
    brackets, 'print()', or one of the words below."""
    if what.endswith("()"):
        return len(_calls(tree, what[:-2]))
    walk = list(ast.walk(tree))
    if what == "variable":
        return len(_assigned(tree))
    if what == "printed number":
        return sum(_number(a) for c in _calls(tree, "print") for a in c.args)
    if what == "printed variable":
        mine, seen = _assigned(tree), set()
        for c in _calls(tree, "print"):
            for a in list(c.args) + [k.value for k in c.keywords]:
                for x in ast.walk(a):
                    if isinstance(x, ast.Name) and x.id in mine:
                        seen.add(x.id)
        return len(seen)
    if what == "if":
        return sum(isinstance(x, ast.If) for x in walk) - uses(tree, src, "elif")
    if what == "elif":
        n = 0
        for x in walk:
            if isinstance(x, ast.If) and len(x.orelse) == 1 and isinstance(x.orelse[0], ast.If) \
                    and x.orelse[0].col_offset == x.col_offset:
                n += 1
        return n
    if what == "else":
        n = 0
        for x in walk:
            if isinstance(x, ast.If) and x.orelse and not (len(x.orelse) == 1 and isinstance(x.orelse[0], ast.If)
                                                           and x.orelse[0].col_offset == x.col_offset):
                n += 1
        return n
    if what == "for":
        return sum(isinstance(x, ast.For) for x in walk)
    if what == "while":
        return sum(isinstance(x, ast.While) for x in walk)
    if what == "loop":
        return sum(isinstance(x, (ast.For, ast.While)) for x in walk)
    if what == "nested loop":
        return sum(isinstance(x, (ast.For, ast.While)) and any(isinstance(y, (ast.For, ast.While)) and y is not x
                                                              for y in ast.walk(x)) for x in walk)
    if what == "def":
        return sum(isinstance(x, ast.FunctionDef) for x in walk)
    if what == "return":
        return sum(isinstance(x, ast.Return) and x.value is not None for x in walk)
    if what == "parameter":
        return sum(len(x.args.args) for x in walk if isinstance(x, ast.FunctionDef))
    if what == "own call":
        mine = {x.name for x in walk if isinstance(x, ast.FunctionDef)}
        return sum(isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id in mine for x in walk)
    if what == "list":
        return sum(isinstance(x, ast.List) and isinstance(x.ctx, ast.Load) for x in walk)
    if what == "2D list":
        return sum(isinstance(x, ast.List) and any(isinstance(y, ast.List) for y in x.elts) for x in walk)
    if what == "dictionary":
        return sum(isinstance(x, ast.Dict) for x in walk)
    if what == "square brackets":
        return sum(isinstance(x, ast.Subscript) for x in walk)
    if what == "with":
        return sum(isinstance(x, ast.With) for x in walk)
    if what == "try":
        return sum(isinstance(x, ast.Try) for x in walk)
    if what == "maths":
        return sum(isinstance(x, (ast.BinOp, ast.AugAssign)) and not _text(x) for x in walk)
    if what == "variable maths":
        return sum(isinstance(x, (ast.BinOp, ast.AugAssign)) and not _text(x)
                   and any(isinstance(y, ast.Name) for y in ast.walk(x)) for x in walk)
    if what == "comment":
        return sum(bool(re.search(r"#\s*\w", line)) and "#" in line[len(_strip(line)[0]):] for line in src.split("\n"))
    if what == "import random":
        return sum(isinstance(x, ast.Import) and any(a.name == "random" for a in x.names)
                   or isinstance(x, ast.ImportFrom) and x.module == "random" for x in walk)
    raise ValueError("no such thing to look for: %s" % what)


def _number(x):
    """Is this a number typed as it is, or a sum of them?"""
    if isinstance(x, ast.BinOp):
        return _number(x.left) and _number(x.right)
    if isinstance(x, ast.UnaryOp):
        return _number(x.operand)
    return isinstance(x, ast.Constant) and type(x.value) in (int, float)


def _text(x):
    """Is this + joining text, rather than doing maths?"""
    if isinstance(x, ast.AugAssign):
        return isinstance(x.value, ast.Constant) and isinstance(x.value.value, str)
    return any(isinstance(y, ast.Constant) and isinstance(y.value, str) or isinstance(y, ast.JoinedStr)
               or isinstance(y, ast.Call) and isinstance(y.func, ast.Name) and y.func.id == "str" for y in ast.walk(x))


NUMBER = re.compile(r"(?<![\w.])-?\d[\d,]*(?:\.\d+)?|(?<![\w.])-?\.\d+")


def numbers(text):
    out = []
    for m in NUMBER.finditer(text):
        try:
            out.append(float(m.group(0).replace(",", "").rstrip(".")))
        except ValueError:
            pass
    return out


def _squash(text):
    return re.sub(r"\s+", " ", text).lower()


def found(text, want):
    """Is this in what was printed? A number is looked for as a number, so 12,
    12.0 and 12.00 are all the same; a list means any one of these."""
    if isinstance(want, (list, tuple)):
        return any(found(text, w) for w in want)
    if isinstance(want, (int, float)):
        return any(abs(n - want) < 0.006 for n in numbers(text))
    return _squash(want) in _squash(text)


class _Pick(object):
    """Answers a program's questions. Each answer can carry the words that show
    which question it belongs to, so the order of the questions does not matter.
    A question about the student's name that the task did not ask for is
    answered too, unless one of the answers could be meant for it."""
    NAME = re.compile(r"\b(name|called|who are you)\b(?! (?:a|an|the|one|of)\b)")

    def __init__(self, answers):
        self.left = [(tuple(a[0]), a[1]) if isinstance(a, (list, tuple)) else ((), a) for a in answers]
        self.last = ()
        self.used = []
        self.short = False
        self.names = 3 if self.left and all(words or re.match(r"[\d.]+$", v) for words, v in self.left) else 0

    def _about(self, text):
        q = _squash(text)
        for i, (words, v) in enumerate(self.left):
            if any(re.search(r"(?<!\w)" + re.escape(_squash(w)), q) for w in words):
                return i
        return None

    def __call__(self, question, above=()):
        spot = self._about(question)
        if spot is None and self.names and self.NAME.search(_squash(question)):
            self.names -= 1
            return "Sam"
        if spot is None and self.left and self.last and self.left[0][0] == self.last:
            spot = 0                                # "Try again:" is the last question once more
        if spot is None:
            for i, (words, v) in enumerate(self.left):
                if not words:
                    spot = i
                    break
        for line in above:                          # the question may be a line or two above "Answer:"
            if spot is None:
                spot = self._about(line)
        if spot is None and self.left:
            spot = 0
        if spot is None:
            self.short = True
            return None
        self.last, v = self.left.pop(spot)
        self.used.append(v)
        return v


def trial(src, test, home=None):
    """Run a program for one test. before holds the answers for earlier runs,
    whose files the run that counts then finds waiting."""
    files = test.get("files")
    for typed in test.get("before") or []:
        first = trial(src, dict(test, type=typed, before=None, files=files), home)
        if first["end"] != "done":
            return first
        files = first["files"]
    pick = _Pick(test.get("type", []))
    r = Run(src, pick=pick, files=files, forced=test.get("random"), max_steps=60000, home=home)
    res = r.go()
    res["run"] = r
    res["typed"] = pick.used
    res["short"] = pick.short
    res["unused"] = len(pick.left)
    return res


def _quote(xs):
    xs = ["`%s`" % x if x else "nothing" for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " then " + xs[-1]


def _passes(src, tree, test, home):
    """Does the program pass one test? Returns (yes or no, what to say)."""
    for what, least in (test.get("uses") or {}).items():
        if uses(tree, src, what) < least:
            return False, None
    for what in test.get("without") or []:
        if uses(tree, src, what):
            return False, None
    if test.get("code"):
        if not re.search(test["code"], src):
            return False, None
    if not any(k in test for k in ("has", "hasnt", "lines", "asks", "order", "gives", "file", "differs", "ends", "times", "groups", "calls",
                                   "echo", "shows", "reply", "filelines", "filehasnt")):
        return True, None
    if test.get("typefrom"):
        # type the answers the student's own list holds
        name = test["typefrom"]
        first = trial(src, dict(test, type=["zzz"] * 40), home)
        if first["end"] == "error":
            return False, _went_wrong(first)
        mine = first["run"].g.get(name)
        if not isinstance(mine, list) or not mine:
            return False, "I looked for a list called `%s`." % name
        asked = first["run"].g.get("questions")
        test = dict(test, type=[[[str(q)], str(x)] for q, x in zip(asked, mine)]
                    if isinstance(asked, list) and len(asked) == len(mine) else [str(x) for x in mine])
    if test.get("swap"):
        # change one stored number and see whether everything else follows
        a, b = test["swap"]
        src, n = re.subn(r"(=\s*(?:int\(|float\()?)%s(?![\d.])" % re.escape(str(a)), r"\g<1>%s" % b, src, count=1)
        if not n:
            return False, "I looked for a variable set to `%s`." % a
        ok, why = _passes(src, ast.parse(src), {k: v for k, v in test.items() if k not in ("swap", "uses", "code")}, home)
        return ok, why or (None if ok else "I changed `%s` to `%s` where it is stored, and the answers did not follow." % (a, b))
    if test.get("groups"):
        # answers in one group must all give the same screen, and each group a different one
        seen = []
        for group in test["groups"]:
            outs = []
            for typed in group:
                r = trial(src, dict(test, type=typed), home)
                if r["end"] == "error":
                    return False, _went_wrong(r)
                shown = _squash(r["run"].text())
                for t in r["typed"]:
                    shown = shown.replace(_squash(t), "#")
                outs.append((shown, r["typed"]))
            for shown, typed in outs[1:]:
                if shown != outs[0][0]:
                    return False, "I typed %s, then %s, and they should give the same answer." % (_quote(outs[0][1]), _quote(typed))
            for before in seen:
                if before[0] == outs[0][0]:
                    return False, "I typed %s, then %s, and they should give different answers." % (_quote(before[1]), _quote(outs[0][1]))
            seen.append(outs[0])
        return True, None
    if test.get("differs"):
        seen = [trial(src, dict(test, type=t), home) for t in test["differs"]]
        for r in seen:
            if r["end"] == "error":
                return False, _went_wrong(r)
        outs = {_squash(r["run"].text()) for r in seen}
        return len(outs) == len(seen), None
    r = trial(src, test, home)
    if r["end"] == "error":
        return False, _went_wrong(r)
    typed = "I typed %s." % _quote(r["typed"]) if r["typed"] else None
    if r["end"] == "wait" and not test.get("open"):
        n = len(r["run"].asked)
        return False, ("It asked for another answer after I typed %s." % _quote(r["typed"])) if r["typed"] \
            else "It asked a question that this task does not need." if n else None
    text = r["run"].reply() if test.get("last") else r["run"].text()     # last: only what follows the final answer
    if test.get("reply"):
        last = r["run"].reply()
        for w in test["reply"]:
            if not found(last, w):
                return False, typed
    if test.get("asks") and len(r["typed"]) < test["asks"]:
        return False, "It asked %d question%s, and I was waiting for %d." % (len(r["typed"]), "" if len(r["typed"]) == 1 else "s", test["asks"])
    for name, n in (test.get("calls") or {}).items():
        mine = {k: v for k, v in r["run"].calls.items() if name in k.lower()}       # menu counts show_menu and print_menu
        used, name = sum(mine.values()), max(mine, key=mine.get) if mine else name
        if used < n:
            return False, "When I ran it, `%s` was used %s." % (name, {0: "no times", 1: "once"}.get(used, "%d times" % used))
    if test.get("ends") and r["unused"]:
        return False, typed
    if test.get("echo"):
        for t in r["typed"]:
            if not found(text, t):
                return False, "I typed `%s`, and no reply used it." % t
    for expr in test.get("shows") or []:
        try:
            want = _quiet(expr, r["run"], home)
        except BaseException:
            return False, "I could not work out `%s` from your variables." % expr
        if not found(text, want):
            return False, "I looked for `%s` on the screen." % (want[0] if isinstance(want, tuple) else want,)
    for w in test.get("has") or []:
        if not found(text, w):
            return False, typed
    for w in test.get("hasnt") or []:
        if found(text, w):
            return False, typed
    if test.get("lines") and len([x for x in text.split("\n") if x.strip()]) < test["lines"]:
        return False, typed
    if test.get("times"):
        w, n = test["times"]
        seen = _squash(text).count(_squash(str(w)))
        if seen < n:
            return False, (typed + " " if typed else "") + "I looked for `%s` %d times on the screen, and saw it %s." % (
                w, n, {0: "no times", 1: "once"}.get(seen, "%d times" % seen))
    if test.get("order"):
        spot, low = 0, _squash(text)
        for w in test["order"]:
            opts = [low.find(_squash(str(o)), spot) for o in (w if isinstance(w, (list, tuple)) else [w])]
            opts = [o for o in opts if o >= 0]
            if not opts:
                return False, typed
            spot = min(opts) + 1
    for call, want, *say in test.get("gives") or []:
        try:
            got = _quiet(call, r["run"], home)
        except BaseException:
            return False, say[0] if say else "I tried `%s`." % call
        if isinstance(want, (int, float)) and not isinstance(want, bool):
            ok = isinstance(got, (int, float)) and abs(got - want) < 0.006
        elif isinstance(want, str):
            ok = isinstance(got, str) and _squash(want) in _squash(got)
        else:
            ok = got == want
        if not ok:
            return False, say[0] if say else "I tried `%s` and got `%s`." % (call, got)
    files = r.get("files") or {}
    for key in ("file", "filehasnt", "filelines"):
        if test.get(key):
            name, wants = test[key]
            body = files.get(name) if name else "\n".join(files.values())
            if body is None:
                return False, "I looked for a file called `%s`." % name if name not in files else typed
            for w in wants:
                if key == "filelines":
                    ok = any(re.search(w, x, re.I) for x in body.split("\n"))
                else:
                    ok = found(body, w) == (key == "file")
                if not ok:
                    return False, typed
    return True, None


def _quiet(call, run, home):
    """Call one of the student's own functions, with nothing on the screen."""
    old = sys.stdout, builtins.input
    count = [0]

    def guard(frame, event, arg):
        if frame.f_code.co_filename != NAME:
            return None
        count[0] += 1
        if count[0] > 60000:
            raise Halt("loop", frame.f_lineno)
        return guard

    class Hush(object):
        def write(self, s):
            return len(s)

        def flush(self):
            pass
    try:
        sys.stdout = Hush()
        builtins.input = lambda p="": ""
        sys.settrace(guard)
        return eval(call, run.g)
    finally:
        sys.settrace(None)
        sys.stdout, builtins.input = old


def _went_wrong(r):
    e = r["error"]
    where = "Line %d: " % e["line"] if e["line"] else ""
    typed = "When I typed %s, it stopped. " % _quote(r["typed"]) if r["typed"] else ""
    return typed + where + e["tip"]


def mark(src, checks, home=None):
    """Mark a program against a task's checks. Returns, for each, whether it
    passed and what to say if it did not."""
    try:
        tree = ast.parse(src)
    except (SyntaxError, ValueError) as e:
        err = explain(e, src)
        why = ("Line %d: " % err["line"] if err["line"] else "") + err["tip"]
        return {"error": err, "results": [{"ok": False, "why": why if i == 0 else None} for i, c in enumerate(checks)]}
    if not tree.body:
        return {"error": None, "results": [{"ok": False, "why": "Type your program in the editor first." if i == 0 else None}
                                           for i, c in enumerate(checks)]}
    out = []
    for c in checks:
        ok, why = True, None
        for t in c["tests"]:
            ok, why = _passes(src, tree, t, home)
            if not ok:
                break
        out.append({"ok": ok, "why": why})
    return {"error": None, "results": out}
