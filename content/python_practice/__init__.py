"""Python practice: coding exercises and challenges, ten for each topic.

Each exercise is a small program or function to write. It is marked in the
browser by running the student's code against its checks, with the same
marker the exam papers use (mskbuild/codemark.py). The build proves every
exercise before it is published: the model solution must pass every check,
and the starter code, and each listed wrong answer, must fail at least one.

The topics follow one another, so a later topic may use anything from an
earlier one, but never something that comes later.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Tuple

from mskbuild.models import Section


@dataclass
class Ex:
    """One exercise: a task to code, marked by running it."""
    title: str
    level: str                 # "warm", "core" or "challenge"
    task: str                  # the question: paragraphs, "- " lists and ``` examples
    starter: str               # the code the student starts from
    solution: str              # a model answer: must pass every check
    checks: List[Tuple[str, str]]   # (what is tested, a codemark expression)
    hints: List[str] = field(default_factory=list)
    wrong: List[str] = field(default_factory=list)   # near misses that must lose a mark
    explain: str = ""          # shown above the model answer
    files: Dict[str, str] = field(default_factory=dict)


@dataclass
class PTopic:
    slug: str
    title: str
    short: str                 # a few words for the topic cards
    icon: str
    blurb: str
    skills: List[str]          # what the ten exercises practise
    reminder: str              # a quick reminder of the Python needed, in the site's markup
    exercises: List[Ex]
    revise: List[Tuple[str, str]] = field(default_factory=list)   # (title, address) to read first
    minutes: int = 90

    # The Python examples checker (tools/check_python_examples.py) reads
    # topics through these two names, so the reminder's examples are proved
    # to run, just like the course's.
    @property
    def sections(self):
        return [Section("Quick reminder", self.reminder)]

    @property
    def exam(self):
        return []


LEVELS = {"warm": "Warm up", "core": "Practice", "challenge": "Challenge", "stretch": "Stretch"}
RANK = {level: k for k, level in enumerate(LEVELS)}   # the order exercises are shown in
PER_TOPIC = 20

# The topics, in order. They are loaded on first use, so a single topic's
# module can be imported, and checked, on its own.
NAMES = ["t01_variables", "t02_strings", "t03_lists", "t04_selection", "t05_iteration", "t06_functions",
         "t07_dictionaries", "t08_recursion", "t09_oop", "t10_stacks_queues", "t11_trees", "t12_search_sort",
         "t13_linked_hash", "t14_graphs", "t15_functional"]
_loaded = []


def load():
    if not _loaded:
        import importlib
        for name in NAMES:
            _loaded.append(importlib.import_module(__name__ + "." + name).TOPIC)
    return _loaded


def __getattr__(name):
    # TOPICS, read by the page builder and by tools/check_python_examples.py
    if name == "TOPICS":
        return load()
    raise AttributeError(name)


INPUTS = {}
EXPECT = {}

BASE = "/python/practice/"

# The course topics each practice topic belongs with: their pages link here.
COURSE_LINKS = {
    "variables-operators-and-data-types": ["variables-and-data-types", "input-and-operators"],
    "string-manipulation": ["string-manipulation"],
    "lists-and-arrays": ["lists", "arrays-records-and-files"],
    "selection": ["selection"],
    "iteration": ["loops"],
    "functions-and-procedures": ["functions", "subprograms-and-parameters"],
    "dictionaries-tuples-and-sets": ["dictionaries-files-and-errors"],
    "recursion": ["recursion"],
    "object-oriented-programming": ["classes-and-objects", "inheritance-and-polymorphism", "oop-design"],
    "stacks-and-queues": ["stacks-and-queues"],
    "trees": ["trees-and-graphs"],
    "searching-and-sorting": ["searching-and-sorting", "sorting-algorithms"],
    "linked-lists-and-hash-tables": ["linked-lists-and-hash-tables"],
    "graphs": ["trees-and-graphs", "dijkstra-and-a-star"],
    "functional-programming": ["functional-programming"],
}


def attach_links():
    """Give each course topic that has practice a link to it, before its page is written."""
    from content.python_course import COURSE
    by_slug = {t.slug: t for u in COURSE.units for t in u.topics}
    for topic in load():
        for slug in COURSE_LINKS.get(topic.slug, []):
            ct = by_slug.get(slug)
            if ct is None:
                raise SystemExit("python practice: no course topic %r to link to %s" % (slug, topic.slug))
            links = list(getattr(ct, "practice", []) or [])
            links.append((topic.title, BASE + topic.slug + "/", len(topic.exercises)))
            ct.practice = links


def build(register, add_search):
    from . import page
    page.build(register, add_search)
