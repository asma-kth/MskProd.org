"""Coding Lab: five programming tasks after every Scratch and Python lesson in
Key Stage 3. See model.py for how a task is written and proven."""
from . import y7_python, y8_python, y9_python

LABS = y7_python.LABS + y8_python.LABS + y9_python.LABS


def check(topics, home):
    """Every problem with the labs, as a list of sentences for the build to
    stop on. topics: {slug: [the titles of its lessons]}."""
    from . import model
    out, seen = [], set()
    for x in LABS:
        if x.slug in seen:
            out.append("two labs are called %s" % x.slug)
        seen.add(x.slug)
        if x.lesson not in topics.get(x.topic, []):
            out.append("%s: there is no lesson called %r in %s" % (x.slug, x.lesson, x.topic))
        if len(x.tasks) != 5:
            out.append("%s has %d tasks, not 5" % (x.slug, len(x.tasks)))
        for i, t in enumerate(x.tasks, 1):
            where = "%s task %d" % (x.slug, i)
            if t.tool == "python":
                out += model.check_python(where, t, home)
    return out
