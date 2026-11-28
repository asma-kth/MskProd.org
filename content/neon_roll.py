"""Neon Roll: a ball rolls down an endless neon slope, and questions keep it rolling.

The ball rolls on and on. The student steers it, jumps gaps and low blocks and
dodges tall ones. Every so often a question gate stops the ball, and only a
right answer lets it roll on; one wrong answer and it stops for good. A crash
asks a question too: answer it right and the ball goes back on the slope.

It asks City Run's questions, which are already checked: the quiz's pick one
questions, This or That, Memory Flash's pairs and Fact or Fib's statements
(content/city_run.py), so it needs no data of its own beyond how many right
answers win each diamond. Game text has no dashes, as in City Run.

Key Stage 3, Key Stage 4 and A Level lessons have Neon Roll, as they all
have City Run. A key stage joins by adding it to STAGES.
"""
STAGES = ("ks3", "ks4", "ks5")
GOALS = (8, 15)    # right answers in one run that win two and three diamonds


def available(stage, run):
    """Whether a lesson has Neon Roll: its key stage plays it, and it has
    City Run, whose questions it asks."""
    return stage in STAGES and run


def check(records, has_roll, has_run):
    """records: the stretch pages; has_roll(r) and has_run(r) say whether a
    page has Neon Roll and City Run. Returns a list of problems, and proves
    that every lesson with games in a key stage in STAGES has Neon Roll."""
    out = []
    if not 0 < GOALS[0] < GOALS[1]:
        out.append("Neon Roll's diamonds need more right answers for three than for two")
    for r in records:
        if has_roll(r):
            if not has_run(r):
                out.append("%s: Neon Roll asks City Run's questions, and this lesson has no City Run" % r["key"])
            if r["stage"] not in STAGES:
                out.append("%s: Neon Roll is only for %s" % (r["key"], ", ".join(s.upper() for s in STAGES)))
        elif r["stage"] in STAGES and r["stretch"].words:
            out.append("%s: a %s lesson with games has no Neon Roll" % (r["key"], r["stage"].upper()))
    return out
