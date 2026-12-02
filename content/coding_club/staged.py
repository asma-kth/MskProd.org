"""A program written once, cut into the steps that build it.

The advanced projects are long, so instead of writing out the program again
for every step, each one is written once with tags saying when its lines
arrive and when they go:

    @3|    score = 0          this line arrives at step 3
    @3-6|  speed = 2          it arrives at step 3 and is gone from step 6
    @-6|   print("hi")        it is there from the start and gone from step 6
    @5{                       every line up to the matching @} arrives at step 5
    @}

Blocks nest, and a tagged line inside a block needs both to hold. Lines
with no tag are there from step 1. Blank lines left doubled where lines
were removed are closed up, so every step's program is tidy.
"""
import re

_LINE = re.compile(r"^@(\d*)(?:-(\d+))?\|")
_OPEN = re.compile(r"^@(\d*)(?:-(\d+))?\{\s*$")


def _range(a, b, where):
    lo = int(a) if a else 1
    hi = int(b) if b else 10 ** 6
    if hi <= lo:
        raise SystemExit("%s: a line that goes at step %d arrives at step %d" % (where, hi, lo))
    return lo, hi


def parse(text, where="a staged program"):
    """Each line with the steps it is there for: [(first, gone, line)]."""
    out = []
    stack = [(1, 10 ** 6)]
    for n, line in enumerate(text.split("\n"), 1):
        m = _OPEN.match(line)
        if m:
            lo, hi = _range(m.group(1), m.group(2), "%s line %d" % (where, n))
            stack.append((max(lo, stack[-1][0]), min(hi, stack[-1][1])))
            continue
        if line.strip() == "@}":
            if len(stack) == 1:
                raise SystemExit("%s line %d: @} closes no block" % (where, n))
            stack.pop()
            continue
        lo, hi = stack[-1]
        m = _LINE.match(line)
        if m:
            a, b = _range(m.group(1), m.group(2), "%s line %d" % (where, n))
            lo, hi = max(lo, a), min(hi, b)
            line = line[m.end():]
        if line.startswith("@") and re.match(r"^@\d", line):
            raise SystemExit("%s line %d: a tag that is not understood: %r" % (where, n, line[:20]))
        out.append((lo, hi, line))
    if len(stack) != 1:
        raise SystemExit("%s: a block opened with @{ is never closed" % where)
    return out


def at(text, step, blanks=1, where="a staged program"):
    """The program as it stands after this step: at most `blanks` blank
    lines in a row, and none at the start or the end."""
    lines = [line for lo, hi, line in parse(text, where) if lo <= step < hi]
    out = []
    run = 0
    for line in lines:
        if line.strip() == "":
            run += 1
            if run > blanks or not out:
                continue
            out.append("")
        else:
            run = 0
            out.append(line.rstrip())
    while out and out[-1] == "":
        out.pop()
    return "\n".join(out)


def last_step(text, where="a staged program"):
    """The last step at which any line arrives or goes."""
    most = 1
    for lo, hi, line in parse(text, where):
        most = max(most, lo, hi if hi < 10 ** 6 else 1)
    return most


def steps(text, count, blanks=1, where="a staged program"):
    """The program after each of steps 1 to count; the build stops if a tag
    names a step the project does not have."""
    if last_step(text, where) > count:
        raise SystemExit("%s: a tag names step %d, but there are %d steps" % (where, last_step(text, where), count))
    return [at(text, k, blanks, where) for k in range(1, count + 1)]
