"""Typing Expert: the three levels.

A lesson is a short list of steps. static/js/typing/ turns each step into
something to do; the kinds are:

  posture             tick off how to sit
  bumps               find F and J by touch
  hold  keys          rest several fingers on their keys at the same time
  tap   keys          press each key in turn, one finger at a time
  meet  key           one new key: the hands show the reach, then the student makes it
  hunt  keys n        one key at a time, in a random order: how quickly is it found?
  type  make          type a line that the rule in "make" builds

A "type" step may also have:
  time                seconds, for a step against the clock
  fix                 mistakes stay on the line and are fixed with Backspace
                      (otherwise the line waits for the right key)
  hide                "letters" blanks the keys, "hands" hides the hands, "all" both
  beat                beats a minute, for typing in time
  acc, wpm            what counts as a pass

Help fades on purpose. In the first steps of a lesson the next key lights up at
once; later it lights only after a pause, so the student has to remember it.
"""

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def keys(i, name, new, why):
    """A lesson on one pair of new keys. The steps are the same every time, so
    they are built in the browser from the keys and those met before."""
    return {"id": i, "cap": " ".join(new.upper()), "name": name, "new": new, "why": why}


def lesson(i, cap, name, why, steps, check=False, one=""):
    """cap is what its keycap says on the level's map. one replaces why for a
    student who types with one hand, where why names a hand."""
    d = {"id": i, "cap": cap, "name": name, "why": why, "steps": steps}
    if check:
        d["check"] = True
    if one:
        d["one"] = one
    return d


def typing(title, make, **more):
    d = {"k": "type", "t": title, "make": make}
    d.update(more)
    return d


BEGINNER = {
    "id": "beginner", "name": "Beginner", "world": "isles",
    "line": "Find every key without looking.",
    "goal": {"acc": 90, "wpm": 12},
    "parts": [
        ("Get ready", [
            lesson("b1", "\u2302", "Hands in place", "How to sit, and where your fingers live.", [
                {"k": "posture", "t": "Sit like a pilot"},
                {"k": "bumps", "t": "Find the bumps"},
                {"k": "hold", "t": "Left hand home", "keys": "asdf"},
                {"k": "hold", "t": "Right hand home", "keys": "jkl;"},
                {"k": "tap", "t": "Wake up each finger", "keys": "asdfjkl; "},
            ]),
        ]),
        ("Home row", [
            keys("b2", "F and J", "fj", "Your two pointing fingers, and Space."),
            keys("b3", "D and K", "dk", "Your middle fingers."),
            keys("b4", "S and L", "sl", "Your ring fingers."),
            keys("b5", "A and semicolon", "a;", "Your little fingers, then your first real words."),
            keys("b6", "G and H", "gh", "The two keys in the gap."),
            lesson("b7", "\u2713", "Home row check", "Can you do it with blank keys?", [
                {"k": "hunt", "t": "Find the key", "keys": "asdfghjkl;", "n": 20},
                typing("Words, with help", {"g": "words", "n": 12, "known": "asdfghjkl"}),
                typing("Words, with blank keys", {"g": "words", "n": 12, "known": "asdfghjkl"}, hide="letters"),
                typing("Home row test", {"g": "words", "n": 18, "known": "asdfghjkl"}, hide="hands", acc=88, last=True),
            ], check=True),
        ]),
        ("Top row", [
            keys("b8", "E and I", "ei", "Up from your middle fingers."),
            keys("b9", "R and U", "ru", "Up from your pointing fingers."),
            keys("b10", "T and O", "to", "A stretch for the left, a reach for the right."),
            keys("b11", "W and Y", "wy", "A ring finger reach and a long stretch."),
            keys("b12", "Q and P", "qp", "Up from your little fingers."),
            lesson("b13", "\u2713", "Top row check", "Two rows, no looking.", [
                {"k": "hunt", "t": "Find the key", "keys": "qwertyuiop", "n": 20},
                typing("Words, with help", {"g": "words", "n": 12, "known": "asdfghjklqwertyuiop", "with": "qwertyuiop"}),
                typing("Words, with blank keys", {"g": "words", "n": 12, "known": "asdfghjklqwertyuiop", "with": "qwertyuiop"},
                       hide="letters"),
                typing("Top row test", {"g": "words", "n": 20, "known": "asdfghjklqwertyuiop"}, hide="hands", acc=88, last=True),
            ], check=True),
        ]),
        ("Bottom row", [
            keys("b14", "V and M", "vm", "Down from your pointing fingers."),
            keys("b15", "C and comma", "c,", "Down from your middle fingers."),
            keys("b16", "B and N", "bn", "The two keys in the middle."),
            keys("b17", "X and full stop", "x.", "Down from your ring fingers."),
            keys("b18", "Z and slash", "z/", "Down from your little fingers. That is the whole alphabet."),
            lesson("b19", "\u2713", "Alphabet check", "Every letter, in any order.", [
                {"k": "hunt", "t": "Find the key", "keys": LETTERS, "n": 26},
                typing("Words, with help", {"g": "words", "n": 14, "known": LETTERS, "with": "zxcvbnm"}),
                typing("Words, with blank keys", {"g": "words", "n": 14, "known": LETTERS, "with": "zxcvbnm"}, hide="letters"),
                typing("Alphabet test", {"g": "pangram", "n": 1}, hide="hands", acc=88, last=True),
            ], check=True),
        ]),
    ],
    "test": lesson("btest", "Test", "Beginner test", "Three rounds, then your certificate.", [
        {"k": "hunt", "t": "Round one: find the key", "keys": LETTERS, "n": 26},
        typing("Round two: words", {"g": "words", "n": 20, "known": LETTERS}, hide="hands"),
        typing("Round three: one minute", {"g": "pangram", "n": 8}, time=60, hide="hands", acc=90, wpm=12, last=True),
    ], check=True),
}

INTERMEDIATE = {
    "id": "intermediate", "name": "Intermediate", "world": "city",
    "line": "Capitals, numbers and whole sentences.",
    "goal": {"acc": 92, "wpm": 25},
    "parts": [
        ("Words that flow", [
            lesson("i1", "the", "Everyday words", "The words you will type most.", [
                typing("Short and common", {"g": "common", "n": 16, "max": 4}),
                typing("A little longer", {"g": "common", "n": 16, "min": 4}),
                typing("Everyday words check", {"g": "common", "n": 200}, time=45, fix=True, acc=90, wpm=14, last=True),
            ]),
            lesson("i2", "th er", "Letter teams", "Type common pairs as one move, not two.", [
                typing("th and he", {"g": "chunks", "of": ["th", "he"], "n": 14}),
                typing("in and er", {"g": "chunks", "of": ["in", "er"], "n": 14}),
                typing("an and re", {"g": "chunks", "of": ["an", "re"], "n": 14}),
                typing("ing and tion", {"g": "chunks", "of": ["ing", "tion"], "n": 12}),
                typing("st and ou", {"g": "chunks", "of": ["st", "ou"], "n": 14}),
                typing("Letter teams check", {"g": "chunks", "of": ["th", "er", "an", "ing", "st"], "n": 24}, fix=True, acc=91,
                       wpm=15, last=True),
            ]),
            lesson("i3", "ll ee", "Double letters", "Two quick taps, one relaxed finger.", [
                typing("Tap tap", {"g": "text", "s": "ll ee ss oo tt ff pp cc mm rr"}),
                typing("Double words", {"g": "list", "of": "doubles", "n": 14}),
                typing("Double letters check", {"g": "list", "of": "doubles", "n": 18}, fix=True, acc=91, wpm=15, last=True),
            ]),
        ]),
        ("Capitals and punctuation", [
            lesson("i4", "Aa", "Capital letters", "Shift with one hand, letter with the other.", [
                typing("Right Shift for the left hand", {"g": "caps", "side": "left", "n": 12}, one="One capital at a time"),
                typing("Left Shift for the right hand", {"g": "caps", "side": "right", "n": 12}, one="More capitals"),
                typing("Names and places", {"g": "list", "of": "names", "n": 14}),
                typing("Capital letters check", {"g": "list", "of": "names", "n": 18}, fix=True, acc=91, wpm=14, last=True),
            ], one="Hold Shift, then tap the letter."),
            lesson("i5", ". ,", "Full stops and commas", "Your first real sentences.", [
                typing("One sentence", {"g": "sentences", "of": "simple", "n": 1}),
                typing("Two more", {"g": "sentences", "of": "simple", "n": 2}),
                typing("Sentence check", {"g": "sentences", "of": "simple", "n": 3}, fix=True, acc=92, wpm=16, last=True),
            ]),
            lesson("i6", "? '", "Questions and apostrophes", "Three marks that give a sentence its voice.", [
                {"k": "meet", "t": "The question mark", "key": "?"},
                {"k": "meet", "t": "The exclamation mark", "key": "!"},
                {"k": "meet", "t": "The apostrophe", "key": "'"},
                typing("Short forms", {"g": "list", "of": "apostrophes", "n": 14}),
                typing("Questions check", {"g": "sentences", "of": "asks", "n": 4}, fix=True, acc=92, wpm=16, last=True),
            ]),
            lesson("i7", "\" :", "Speech marks and colons", "Everything you need to write a story.", [
                {"k": "meet", "t": "Speech marks", "key": "\""},
                {"k": "meet", "t": "The colon", "key": ":"},
                typing("A little dialogue", {"g": "sentences", "of": "says", "n": 2}),
                typing("Punctuation check", {"g": "sentences", "of": "punct", "n": 4}, fix=True, acc=92, wpm=16, last=True),
            ]),
        ]),
        ("Numbers", [
            lesson("i8", "1 5", "Numbers 1 to 5", "Long reaches for the left hand.", [
                typing("Four and five", {"g": "reach", "keys": "45"}),
                typing("Three, two and one", {"g": "reach", "keys": "321"}),
                typing("Mix them up", {"g": "digits", "of": "12345", "n": 14}),
                typing("Left numbers check", {"g": "digits", "of": "12345", "n": 20}, hide="letters", acc=88, last=True,
                       one="Low numbers check"),
            ], one="Long reaches up to the number row."),
            lesson("i9", "6 0", "Numbers 6 to 0", "Long reaches for the right hand.", [
                typing("Seven and six", {"g": "reach", "keys": "76"}),
                typing("Eight, nine and zero", {"g": "reach", "keys": "890"}),
                typing("Mix them up", {"g": "digits", "of": "67890", "n": 14}),
                typing("Number row check", {"g": "digits", "of": "1234567890", "n": 20}, hide="letters", acc=88, last=True),
            ], one="The other half of the number row."),
            lesson("i10", "\u00a39", "Numbers in sentences", "Prices, times and dates.", [
                typing("Two sentences", {"g": "sentences", "of": "numbers", "n": 2}),
                typing("Numbers check", {"g": "sentences", "of": "numbers", "n": 3}, fix=True, acc=91, wpm=16, last=True),
            ]),
        ]),
        ("Pick up speed", [
            lesson("i11", "8+", "Long words", "Keep the beat through eight letters or more.", [
                typing("Long words", {"g": "long", "n": 10}),
                typing("Long words check", {"g": "long", "n": 14}, fix=True, acc=92, wpm=18, last=True),
            ]),
            lesson("i12", "CPU", "Computing words", "The words from your lessons.", [
                typing("Key words", {"g": "list", "of": "computing", "n": 14}),
                typing("Computing words check", {"g": "list", "of": "computing", "n": 18}, fix=True, acc=92, wpm=18, last=True),
            ]),
            lesson("i13", "1:00", "One minute of words", "Settle in, breathe and keep going.", [
                typing("Warm up", {"g": "common", "n": 200}, time=20, fix=True),
                typing("One minute", {"g": "common", "n": 260}, time=60, fix=True, acc=92, wpm=20, last=True),
            ]),
            lesson("i14", "1:00", "One minute of sentences", "Capitals, commas and a clock.", [
                typing("Warm up", {"g": "sentences", "of": "simple", "n": 12}, time=20, fix=True),
                typing("One minute", {"g": "sentences", "of": "full", "n": 14}, time=60, fix=True, acc=92, wpm=20, last=True),
            ]),
        ]),
    ],
    "test": lesson("itest", "Test", "Intermediate test", "Two minutes of real writing.", [
        typing("Warm up", {"g": "common", "n": 200}, time=30, fix=True),
        typing("Two minutes", {"g": "sentences", "of": "mixed", "n": 34}, time=120, fix=True, hide="hands", acc=92, wpm=25, last=True),
    ], check=True),
}

ADVANCED = {
    "id": "advanced", "name": "Advanced", "world": "space",
    "line": "Paragraphs, Python and real speed.",
    "goal": {"acc": 95, "wpm": 40},
    "parts": [
        ("Longer flights", [
            lesson("a1", "\u00b6", "First paragraphs", "Revise computing while you type.", [
                typing("One paragraph, no clock", {"g": "para", "stage": "KS3", "n": 1}, fix=True),
                typing("One minute", {"g": "para", "stage": "KS3", "n": 4}, time=60, fix=True, acc=93, wpm=25, last=True),
            ]),
            lesson("a2", "\u266a", "Rhythm", "Even beats make fast fingers.", [
                typing("80 beats a minute", {"g": "common", "n": 12, "max": 4}, beat=80),
                typing("110 beats a minute", {"g": "common", "n": 14, "max": 5}, beat=110),
                typing("140 beats a minute", {"g": "common", "n": 16, "max": 5}, beat=140, acc=90, last=True),
            ]),
            lesson("a3", "\u25a1", "Eyes up", "The letters are gone. Trust your fingers.", [
                typing("Words on blank keys", {"g": "common", "n": 18}, hide="letters"),
                typing("Sentences on blank keys", {"g": "sentences", "of": "simple", "n": 2}, hide="letters"),
                typing("Eyes up check", {"g": "sentences", "of": "full", "n": 2}, fix=True, hide="all", acc=94, wpm=25, last=True),
            ]),
        ]),
        ("Type like a programmer", [
            lesson("a4", "@ #", "Symbols", "At signs, hashes and the rest of the top row.", [
                {"k": "meet", "t": "The at sign", "key": "@"},
                {"k": "meet", "t": "The hash", "key": "#"},
                {"k": "meet", "t": "The equals sign", "key": "="},
                {"k": "meet", "t": "The underscore", "key": "_"},
                typing("Mix them up", {"g": "list", "of": "symbols", "n": 10}),
                typing("Symbols check", {"g": "list", "of": "symbols", "n": 14}, fix=True, acc=90, wpm=12, last=True),
            ]),
            lesson("a5", "{ }", "Brackets", "Round, square, curly and pointed.", [
                {"k": "meet", "t": "Open round bracket", "key": "("},
                {"k": "meet", "t": "Close round bracket", "key": ")"},
                {"k": "meet", "t": "Square brackets", "key": "["},
                {"k": "meet", "t": "Curly brackets", "key": "{"},
                typing("Mix them up", {"g": "list", "of": "brackets", "n": 9}),
                typing("Brackets check", {"g": "list", "of": "brackets", "n": 12}, fix=True, acc=90, wpm=12, last=True),
            ]),
            lesson("a6", "if", "Lines of Python", "Every colon, quote and indent.", [
                typing("Four lines", {"g": "code", "of": "lines", "n": 3}),
                typing("Python check", {"g": "code", "of": "lines", "n": 5}, fix=True, acc=92, wpm=16, last=True),
            ]),
            lesson("a7", "def", "Whole programs", "Type it, and read it as you go.", [
                typing("A short program", {"g": "code", "of": "short", "n": 1}, fix=True),
                typing("A longer program", {"g": "code", "of": "long", "n": 1}, fix=True, acc=92, wpm=18, last=True),
            ]),
        ]),
        ("Real speed", [
            lesson("a8", "0:15", "Fifteen second sprints", "Four short bursts. The best one counts.", [
                typing("Sprint one", {"g": "common", "n": 120}, time=15, fix=True),
                typing("Sprint two", {"g": "common", "n": 120}, time=15, fix=True),
                typing("Sprint three", {"g": "common", "n": 120}, time=15, fix=True),
                typing("Sprint four", {"g": "common", "n": 120}, time=15, fix=True, acc=92, wpm=35, last=True, best=True),
            ]),
            lesson("a9", "\u2191", "The speed ladder", "Each rung is a little faster than the last.", [
                {"k": "ladder", "t": "Climb the ladder", "make": {"g": "common", "n": 6, "min": 3, "max": 6}, "rungs": 8,
                 "acc": 90, "wpm": 30, "last": True},
            ]),
            lesson("a10", "2:00", "GCSE paragraphs", "Two minutes of revision at speed.", [
                typing("Warm up", {"g": "para", "stage": "GCSE", "n": 2}, time=30, fix=True),
                typing("Two minutes", {"g": "para", "stage": "GCSE", "n": 6}, time=120, fix=True, acc=94, wpm=32, last=True),
            ]),
            lesson("a11", "3:00", "The three minute flight", "Hold your speed from start to finish.", [
                typing("Three minutes", {"g": "para", "stage": "GCSE", "n": 9}, time=180, fix=True, acc=94, wpm=34, last=True),
            ]),
            lesson("a12", "\u2605", "Exam conditions", "No hands, no letters, no live score.", [
                typing("Two minutes", {"g": "para", "stage": "A Level", "n": 6}, time=120, fix=True, hide="all", quiet=True, acc=95,
                       wpm=36, last=True),
            ]),
        ]),
    ],
    "test": lesson("atest", "Test", "Expert test", "Three minutes. Forty words a minute. Are you ready?", [
        typing("Warm up", {"g": "common", "n": 200}, time=30, fix=True),
        typing("Three minutes", {"g": "para", "stage": "any", "n": 10}, time=180, fix=True, hide="hands", acc=95, wpm=40, last=True),
    ], check=True),
}

LEVELS = [BEGINNER, INTERMEDIATE, ADVANCED]


def lessons(level):
    """Every lesson of a level in order, its test last."""
    return [l for _, ls in level["parts"] for l in ls] + [level["test"]]
