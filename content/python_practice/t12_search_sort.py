"""Practice 12: searching and sorting."""
from . import Ex, PTopic

NO_SORT = 'not uses(r"\\.sort\\s*\\(", r"\\bsorted\\s*\\(")'

# A list that counts every item it is asked for, and refuses to be looped through.
SPY = ("class Spy(list):\\n    looks = 0\\n    def __getitem__(self, i):\\n        Spy.looks += 1\\n"
       "        return list.__getitem__(self, i)\\n    def __iter__(self):\\n"
       "        raise RuntimeError('this search should not go through every item')\\n"
       "    def __contains__(self, x):\\n        raise RuntimeError('this search should not use in')\\n"
       "    def index(self, *args):\\n        raise RuntimeError('this search should not use index')\\n")

# Numbers that count how often they are compared.
NUM = ("class Num:\\n    compares = 0\\n    def __init__(self, v):\\n        self.v = v\\n"
       "    def __lt__(self, other):\\n        Num.compares += 1\\n        return self.v < other.v\\n"
       "    def __gt__(self, other):\\n        Num.compares += 1\\n        return self.v > other.v\\n"
       "    def __le__(self, other):\\n        Num.compares += 1\\n        return self.v <= other.v\\n"
       "    def __ge__(self, other):\\n        Num.compares += 1\\n        return self.v >= other.v\\n")


def recursive(name):
    """A check that the function `name` calls itself."""
    return r'uses(r"def %s\b[^\n]*\n(?:[ \t][^\n]*\n)*?[ \t][^\n]*\b%s\s*\(")' % (name, name)


MERGE = '''def merge(a, b):
    result = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result
'''

EXERCISES = [
    Ex("Linear search", "warm",
       """Write a function `linear_search(items, target)` that checks each item in turn and returns the index of the first one equal to target, or `-1` if there is none. Do not use `in`, `index` or `find` to do the searching for you.

```
>>> linear_search([4, 2, 7, 1], 7)
2
```""",
       '''def linear_search(items, target):
    pass
''',
       '''def linear_search(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1
''',
       [("Finds 7 at index 2", 'call("linear_search", [4, 2, 7, 1], 7) == 2'),
        ("Gives the index of the first match", 'call("linear_search", [5, 3, 5, 3], 3) == 1'),
        ("Gives `-1` when the target is missing or the list is empty", 'call("linear_search", [1, 2], 9) == -1 and call("linear_search", [], 1) == -1'),
        ("Works with words", 'call("linear_search", ["ant", "bee", "cat"], "cat") == 2'),
        ("Does its own searching", 'not uses(r"\\.index\\s*\\(", r"\\.find\\s*\\(", r"\\btarget\\s+in\\b")')],
       hints=["Loop through the indexes with `for i in range(len(items)):`.",
              "Return as soon as you find a match; only return `-1` after the loop has finished."],
       wrong=['''def linear_search(items, target):
    found = -1
    for i in range(len(items)):
        if items[i] == target:
            found = i
    return found
'''],
       explain="Returning straight away gives the first match and stops early. A linear search works on any list, sorted or not, but may have to look at every item."),

    Ex("Bubble sort", "warm",
       """Write a function `bubble_sort(items)` that sorts a list into ascending order, changing the list itself. Go through the list comparing each pair of neighbours and swap them if they are the wrong way round; repeat the pass until the list is sorted. Do not use `sort` or `sorted`.

```
>>> numbers = [5, 1, 4, 2, 8]
>>> bubble_sort(numbers)
>>> numbers
[1, 2, 4, 5, 8]
```""",
       '''def bubble_sort(items):
    pass
''',
       '''def bubble_sort(items):
    n = len(items)
    for p in range(n - 1):
        for i in range(n - 1 - p):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
''',
       [("Sorts [5, 1, 4, 2, 8] in place", 'after("bubble_sort", [5, 1, 4, 2, 8])[0] == [1, 2, 4, 5, 8]'),
        ("Copes with repeats, negative numbers and lists in reverse", 'after("bubble_sort", [3, -1, 3, 0])[0] == [-1, 0, 3, 3] and after("bubble_sort", [9, 7, 5, 3, 1])[0] == [1, 3, 5, 7, 9]'),
        ("Copes with empty and already sorted lists", 'after("bubble_sort", [])[0] == [] and after("bubble_sort", [1, 2, 3])[0] == [1, 2, 3]'),
        ("Sorts words", 'after("bubble_sort", ["pear", "apple", "fig"])[0] == ["apple", "fig", "pear"]'),
        ("Does its own sorting", NO_SORT)],
       hints=["Swap two items in one line: `items[i], items[i + 1] = items[i + 1], items[i]`.",
              "One pass is not enough: a list of n items needs up to n minus 1 passes."],
       wrong=['''def bubble_sort(items):
    for i in range(len(items) - 1):
        if items[i] > items[i + 1]:
            items[i], items[i + 1] = items[i + 1], items[i]
'''],
       explain="Each pass carries the biggest remaining item to the end, so after pass p the last p items are in place and the next pass can stop earlier."),

    Ex("Merge two sorted lists", "warm",
       """Write a function `merge(a, b)` that takes two lists that are already sorted and returns one sorted list of all their items. Compare the front items of the two lists, take the smaller one, and repeat; when one list runs out, add what is left of the other. Do not use `sort` or `sorted`.

```
>>> merge([1, 4, 9], [2, 3, 10])
[1, 2, 3, 4, 9, 10]
```""",
       '''def merge(a, b):
    result = []
    i = 0
    j = 0
''',
       MERGE,
       [("merge([1, 4, 9], [2, 3, 10]) gives [1, 2, 3, 4, 9, 10]", 'call("merge", [1, 4, 9], [2, 3, 10]) == [1, 2, 3, 4, 9, 10]'),
        ("Adds the rest when one list runs out", 'call("merge", [1, 2], [3, 4, 5, 6]) == [1, 2, 3, 4, 5, 6] and call("merge", [5, 6, 7], [1]) == [1, 5, 6, 7]'),
        ("Copes with empty lists and repeats", 'call("merge", [], [1, 2]) == [1, 2] and call("merge", [], []) == [] and call("merge", [2, 2], [2]) == [2, 2, 2]'),
        ("Does its own sorting", NO_SORT)],
       hints=["`i` and `j` mark the front of each list. Loop while both lists still have items left.",
              "After the loop, `a[i:]` and `b[j:]` are what is left; one of them is empty."],
       wrong=['''def merge(a, b):
    result = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    return result
'''],
       explain="Merging looks at each item once, which is why merge sort, built on it, is so fast."),

    Ex("Binary search", "core",
       """Write a function `binary_search(items, target)` for a sorted list. Keep two markers, `low` and `high`, round the part still to search. Look at the middle item: if it is the target, return its index; if it is too small, search the right half; if too big, the left half. Return `-1` if the part to search becomes empty.

It must not look at every item.""",
       '''def binary_search(items, target):
    low = 0
    high = len(items) - 1
''',
       '''def binary_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
''',
       [("Finds items in the middle and at both ends", 'call("binary_search", [2, 5, 8, 12, 16, 23, 38], 23) == 5 and call("binary_search", [2, 5, 8, 12, 16, 23, 38], 2) == 0 and call("binary_search", [2, 5, 8, 12, 16, 23, 38], 38) == 6'),
        ("Gives `-1` for missing items", 'call("binary_search", [2, 5, 8, 12], 10) == -1 and call("binary_search", [2, 5, 8, 12], 1) == -1 and call("binary_search", [2, 5, 8, 12], 40) == -1'),
        ("Gives `-1` for an empty list", 'call("binary_search", [], 3) == -1'),
        ("Looks at only a few of a thousand items", 'test("' + SPY + 's = Spy(range(0, 2000, 2))\\nresult = (binary_search(s, 1234), binary_search(s, 1235), Spy.looks <= 80)") == (617, -1, True)')],
       hints=["The middle index is `(low + high) // 2`.",
              "Move a marker past the middle: `low = mid + 1` or `high = mid - 1`. Loop while `low <= high`."],
       wrong=['''def binary_search(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1
'''],
       explain="Each look halves what is left, so doubling the list adds just one more look. A million items take about 20 looks; a linear search might take a million."),

    Ex("Insertion sort", "core",
       """Write a function `insertion_sort(items)` that sorts the list in place. Take each item from the second one onwards; shift the bigger items in the sorted part before it one place right, then drop the item into the gap.

On a list that is already sorted it should make one comparison per item. Do not use `sort` or `sorted`.""",
       '''def insertion_sort(items):
    for i in range(1, len(items)):
        current = items[i]
''',
       '''def insertion_sort(items):
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current
''',
       [("Sorts [5, 2, 9, 1, 5, 6] in place", 'after("insertion_sort", [5, 2, 9, 1, 5, 6])[0] == [1, 2, 5, 5, 6, 9]'),
        ("Copes with lists in reverse, single items and empty lists", 'after("insertion_sort", [4, 3, 2, 1])[0] == [1, 2, 3, 4] and after("insertion_sort", [7])[0] == [7] and after("insertion_sort", [])[0] == []'),
        ("Sorts words", 'after("insertion_sort", ["dog", "ant", "cat", "bee"])[0] == ["ant", "bee", "cat", "dog"]'),
        ("A sorted list takes about one comparison per item", 'test("' + NUM + 'items = [Num(v) for v in range(20)]\\ninsertion_sort(items)\\nresult = (Num.compares <= 38, [n.v for n in items] == list(range(20)))") == (True, True)'),
        ("Does its own sorting", NO_SORT)],
       hints=["`j` walks left from `i - 1` while `items[j] > current`, copying each item one place right.",
              "When the loop stops, the gap is at `j + 1`: put `current` there."],
       wrong=['''def insertion_sort(items):
    n = len(items)
    for p in range(n - 1):
        for i in range(n - 1 - p):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
'''],
       explain="A bubble sort also sorts correctly, but it makes every comparison every time. Insertion sort stops each shift as soon as it finds the place, so nearly sorted data is fast."),

    Ex("A smarter bubble sort", "core",
       """Plain bubble sort keeps making passes even when the list is already sorted. Write `bubble_passes(items)`, which sorts the list in place with a bubble sort that stops after the first pass that makes no swaps, and returns how many passes it made, counting that last one.

```
>>> numbers = [2, 1, 3, 4]
>>> bubble_passes(numbers)
2
>>> numbers
[1, 2, 3, 4]
```""",
       '''def bubble_passes(items):
    passes = 0
    swapped = True
''',
       '''def bubble_passes(items):
    passes = 0
    swapped = True
    while swapped:
        swapped = False
        passes += 1
        for i in range(len(items) - passes):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
    return passes
''',
       [("A sorted list takes 1 pass", 'test("items = [1, 2, 3, 4]\\nresult = (bubble_passes(items), items)") == (1, [1, 2, 3, 4])'),
        ("[2, 1, 3, 4] takes 2 passes", 'test("items = [2, 1, 3, 4]\\nresult = (bubble_passes(items), items)") == (2, [1, 2, 3, 4])'),
        ("[5, 1, 2, 3, 4] takes 2 passes", 'test("items = [5, 1, 2, 3, 4]\\nresult = (bubble_passes(items), items)") == (2, [1, 2, 3, 4, 5])'),
        ("Sorts a jumbled list", 'test("items = [9, 4, 7, 1, 8, 2]\\nbubble_passes(items)\\nresult = items") == [1, 2, 4, 7, 8, 9]')],
       hints=["Use a flag: set `swapped = False` at the start of each pass and `True` whenever you swap.",
              "Keep going `while swapped:` and add 1 to `passes` each time round."],
       wrong=['''def bubble_passes(items):
    n = len(items)
    passes = 0
    for p in range(n - 1):
        passes += 1
        for i in range(n - 1 - p):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
    return passes
'''],
       explain="One pass with no swaps proves the list is sorted, so a sorted list now takes one pass instead of n minus 1."),

    Ex("League table", "core",
       """Each team is a tuple `(name, points, goal_difference)`. Write `league_table(teams)`, which returns the names in league order: most points first; then the bigger goal difference; then the name, A to Z. Do not change the list you are given.

Use `sorted` with a `key` function that returns a tuple. A minus sign in front of a number, as in `-points`, puts the biggest first.

```
>>> league_table([("Ayr", 3, 1), ("Bath", 9, 0), ("Cork", 6, 2)])
['Bath', 'Cork', 'Ayr']
```""",
       '''def order(team):
    name, points, goal_difference = team


def league_table(teams):
    pass
''',
       '''def order(team):
    name, points, goal_difference = team
    return (-points, -goal_difference, name)


def league_table(teams):
    return [team[0] for team in sorted(teams, key=order)]
''',
       [("Most points first", 'call("league_table", [("Ayr", 3, 1), ("Bath", 9, 0), ("Cork", 6, 2)]) == ["Bath", "Cork", "Ayr"]'),
        ("Equal points: the bigger goal difference first", 'call("league_table", [("Ayr", 6, -1), ("Bath", 6, 4)]) == ["Bath", "Ayr"]'),
        ("Equal points and goal difference: A to Z", 'call("league_table", [("York", 4, 2), ("Derby", 4, 2), ("Hull", 4, 3)]) == ["Hull", "Derby", "York"]'),
        ("The list passed in is not changed", 'test("teams = [(\'B\', 1, 0), (\'A\', 3, 0)]\\nleague_table(teams)\\nresult = teams") == [("B", 1, 0), ("A", 3, 0)]')],
       hints=["Tuples are compared item by item, so `(-points, -goal_difference, name)` sorts by points, then goal difference, then name.",
              "`sorted` returns a new list and leaves the original alone, unlike `.sort()`."],
       wrong=['''def order(team):
    name, points, goal_difference = team
    return (points, goal_difference, name)


def league_table(teams):
    return [team[0] for team in sorted(teams, key=order, reverse=True)]
'''],
       explain="`reverse=True` would also reverse the names, putting York before Derby. Negating just the numbers sorts them high to low while the names stay A to Z."),

    Ex("Merge sort", "challenge",
       """Write a recursive function `merge_sort(items)` that returns a new sorted list, leaving the original alone. A list of 0 or 1 items is already sorted; return a copy of it. Otherwise split the list in half, merge sort each half, and merge the two sorted halves with the `merge` function in the starter. Do not use `sort` or `sorted`.

```
>>> merge_sort([38, 27, 43, 3, 9, 82, 10])
[3, 9, 10, 27, 38, 43, 82]
```""",
       MERGE + '''

def merge_sort(items):
    pass
''',
       MERGE + '''

def merge_sort(items):
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    left = merge_sort(items[:middle])
    right = merge_sort(items[middle:])
    return merge(left, right)
''',
       [("Sorts [38, 27, 43, 3, 9, 82, 10]", 'call("merge_sort", [38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]'),
        ("Copes with repeats, empty lists and single items", 'call("merge_sort", [3, 1, 3, 1]) == [1, 1, 3, 3] and call("merge_sort", []) == [] and call("merge_sort", [5]) == [5]'),
        ("Leaves the original list alone", 'test("items = [3, 1, 2]\\nmerge_sort(items)\\nresult = items") == [3, 1, 2]'),
        ("Sorts a big list quickly", 'test("items = [(i * 7919) % 2000 for i in range(2000)]\\nresult = merge_sort(items) == list(range(2000))") is True'),
        ("Calls itself and does its own sorting", recursive("merge_sort") + " and " + NO_SORT)],
       hints=["`items[:middle]` and `items[middle:]` are the two halves.",
              "Sort both halves first, by calling `merge_sort` on each, then merge the results."],
       wrong=[MERGE + '''

def merge_sort(items):
    if len(items) <= 1:
        return list(items)
    middle = len(items) // 2
    return merge(items[:middle], items[middle:])
'''],
       explain="`merge` only works on sorted lists, so each half must be sorted first. Splitting in half over and over gives about log n levels of n steps each: n log n in total."),

    Ex("Quick sort", "challenge",
       """Write a recursive function `quick_sort(items)` that returns a new sorted list. A list of 0 or 1 items is already sorted. Otherwise take the first item as the pivot, put every other item into one of two lists, those smaller than the pivot and the rest, quick sort both lists, and join them with the pivot in between. Do not use `sort` or `sorted`.

```
>>> quick_sort([7, 2, 9, 4, 7, 1])
[1, 2, 4, 7, 7, 9]
```""",
       '''def quick_sort(items):
    if len(items) <= 1:
        return list(items)
    pivot = items[0]
''',
       '''def quick_sort(items):
    if len(items) <= 1:
        return list(items)
    pivot = items[0]
    smaller = []
    rest = []
    for item in items[1:]:
        if item < pivot:
            smaller.append(item)
        else:
            rest.append(item)
    return quick_sort(smaller) + [pivot] + quick_sort(rest)
''',
       [("Sorts [7, 2, 9, 4, 7, 1], keeping both 7s", 'call("quick_sort", [7, 2, 9, 4, 7, 1]) == [1, 2, 4, 7, 7, 9]'),
        ("Copes with lists of one value, negative numbers and empty lists", 'call("quick_sort", [5, 5, 5]) == [5, 5, 5] and call("quick_sort", [0, -4, 6, -1]) == [-4, -1, 0, 6] and call("quick_sort", []) == []'),
        ("Leaves the original list alone", 'test("items = [3, 1, 2]\\nquick_sort(items)\\nresult = items") == [3, 1, 2]'),
        ("Sorts words", 'call("quick_sort", ["kiwi", "fig", "apple", "lime"]) == ["apple", "fig", "kiwi", "lime"]'),
        ("Calls itself and does its own sorting", recursive("quick_sort") + " and " + NO_SORT)],
       hints=["Loop through `items[1:]`, everything after the pivot, sorting each item into `smaller` or `rest`.",
              "Return `quick_sort(smaller) + [pivot] + quick_sort(rest)`."],
       wrong=['''def quick_sort(items):
    if len(items) <= 1:
        return list(items)
    pivot = items[0]
    smaller = []
    bigger = []
    for item in items[1:]:
        if item < pivot:
            smaller.append(item)
        elif item > pivot:
            bigger.append(item)
    return quick_sort(smaller) + [pivot] + quick_sort(bigger)
'''],
       explain="Items equal to the pivot must go somewhere, or repeats vanish. Quick sort is usually very fast, but on a list that is already sorted the first item makes a bad pivot and it slows to n squared."),

    Ex("First of many", "challenge",
       """A sorted list can hold repeats, such as `[1, 2, 2, 2, 3, 5]`. Write `first_index(items, target)`, which returns the index of the first copy of target, or `-1`, using a binary search.

When the middle item matches, do not stop: remember its index and keep searching the left half, in case there is an earlier copy. It must look at only a few items, even with a thousand copies of the target.""",
       '''def first_index(items, target):
    low = 0
    high = len(items) - 1
    answer = -1
''',
       '''def first_index(items, target):
    low = 0
    high = len(items) - 1
    answer = -1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            answer = mid
            high = mid - 1
        elif items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return answer
''',
       [("Finds the first of three 2s", 'call("first_index", [1, 2, 2, 2, 3, 5], 2) == 1'),
        ("Works at both ends", 'call("first_index", [4, 4, 4], 4) == 0 and call("first_index", [1, 1, 2], 2) == 2'),
        ("Gives `-1` when the target is missing or the list is empty", 'call("first_index", [1, 3, 5], 4) == -1 and call("first_index", [], 4) == -1'),
        ("Looks at only a few items, even with a thousand copies", 'test("' + SPY + 's = Spy([7] * 1000 + [9] * 1000)\\nresult = (first_index(s, 7), first_index(s, 9), Spy.looks <= 80)") == (0, 1000, True)')],
       hints=["On a match, store `answer = mid`, then carry on with `high = mid - 1`.",
              "The loop ends when `low` passes `high`; `answer` then holds the earliest match seen."],
       wrong=['''def first_index(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            while mid > 0 and items[mid - 1] == target:
                mid -= 1
            return mid
        elif items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
'''],
       explain="Stepping left one item at a time after a match gives the right answer, but with a thousand copies it is a slow linear search again. Halving all the way keeps it to about ten looks."),
]

# A list that counts how often it is written to.
WRITES = ("class Count(list):\\n    writes = 0\\n    def __setitem__(self, i, v):\\n        Count.writes += 1\\n"
          "        list.__setitem__(self, i, v)\\n")
# Rows of a grid that note every cell looked at, and refuse to be scanned.
LOOK = ("class Look(list):\\n    seen = set()\\n    def __getitem__(self, i):\\n        Look.seen.add((id(self), repr(i)))\\n"
        "        return list.__getitem__(self, i)\\n    def __iter__(self):\\n"
        "        raise RuntimeError('this search should not go through a whole row')\\n"
        "    def __contains__(self, x):\\n        raise RuntimeError('this search should not use in')\\n"
        "    def index(self, *args):\\n        raise RuntimeError('this search should not use index')\\n")

# A list that notes every position looked at, and refuses to be scanned.
SEEN = ("class Seen(list):\\n    seen = set()\\n    def __getitem__(self, i):\\n        Seen.seen.add(repr(i))\\n"
        "        return list.__getitem__(self, i)\\n    def __iter__(self):\\n"
        "        raise RuntimeError('this search should not go through every item')\\n"
        "    def __contains__(self, x):\\n        raise RuntimeError('this search should not use in')\\n"
        "    def index(self, *args):\\n        raise RuntimeError('this search should not use index')\\n")

EXERCISES += [
    Ex("Selection sort", "core",
       """Write `selection_sort(items)`, which sorts a list in place: for each position from the start, find the smallest item in the rest of the list and swap it into that position. Selection sort makes at most one swap per position. Do not use `sort` or `sorted`.

```
>>> numbers = [29, 10, 14, 37, 13]
>>> selection_sort(numbers)
>>> numbers
[10, 13, 14, 29, 37]
```""",
       '''def selection_sort(items):
    pass
''',
       '''def selection_sort(items):
    for i in range(len(items) - 1):
        smallest = i
        for j in range(i + 1, len(items)):
            if items[j] < items[smallest]:
                smallest = j
        if smallest != i:
            items[i], items[smallest] = items[smallest], items[i]
''',
       [("Sorts [29, 10, 14, 37, 13] in place", 'after("selection_sort", [29, 10, 14, 37, 13])[0] == [10, 13, 14, 29, 37]'),
        ("Copes with repeats, empty lists and single items", 'after("selection_sort", [3, 1, 3, 2])[0] == [1, 2, 3, 3] and after("selection_sort", [])[0] == [] and after("selection_sort", [5])[0] == [5]'),
        ("Sorts words", 'after("selection_sort", ["pear", "fig", "kiwi"])[0] == ["fig", "kiwi", "pear"]'),
        ("At most one swap per position", 'test("' + WRITES + 'items = Count([5, 4, 3, 2, 1, 0, 9, 8, 7, 6])\\nselection_sort(items)\\nresult = (list(items), Count.writes <= 20)") == ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], True)'),
        ("Does its own sorting", NO_SORT)],
       hints=["The inner loop only finds the position of the smallest item; swap once, after it has finished.",
              "`items[i], items[smallest] = items[smallest], items[i]` swaps two items."],
       wrong=['''def selection_sort(items):
    for i in range(len(items) - 1):
        for j in range(i + 1, len(items)):
            if items[j] < items[i]:
                items[i], items[j] = items[j], items[i]
'''],
       explain="Swapping every time a smaller item turns up sorts correctly but makes many more swaps. Selection sort's few swaps make it useful when writing to memory is slow."),

    Ex("Every position", "core",
       """Write `positions(items, target)`, a linear search that returns a list of every position where target appears, or an empty list if it is not there.

```
>>> positions([4, 7, 4, 1, 4], 4)
[0, 2, 4]
```""",
       '''def positions(items, target):
    pass
''',
       '''def positions(items, target):
    found = []
    for i in range(len(items)):
        if items[i] == target:
            found.append(i)
    return found
''',
       [("4 is at 0, 2 and 4", 'call("positions", [4, 7, 4, 1, 4], 4) == [0, 2, 4]'),
        ("A single match", 'call("positions", ["a", "b", "c"], "b") == [1]'),
        ("No match, or an empty list, gives []", 'call("positions", [1, 2], 9) == [] and call("positions", [], 1) == []'),
        ("Every item matches", 'call("positions", [0, 0, 0], 0) == [0, 1, 2]')],
       hints=["Do not stop at the first match: go through the whole list.",
              "Add each matching position to a list and return the list at the end."],
       wrong=['''def positions(items, target):
    found = []
    for i in range(len(items)):
        if items[i] == target:
            found.append(i)
            return found
    return found
'''],
       explain="Returning inside the loop stops at the first match. Finding every match always means looking at every item."),

    Ex("Binary search, counting the looks", "core",
       """Write `search_steps(items, target)` for a sorted list. Use exactly this binary search: `low = 0`, `high = len(items) - 1`; while low is at most high, look at the item at `mid = (low + high) // 2`; stop if it is the target, else set `low = mid + 1` or `high = mid - 1`. Return a tuple: the position, or `-1` if the target is missing, and how many items were looked at.

```
>>> search_steps(list(range(1, 16)), 1)
(0, 4)
```""",
       '''def search_steps(items, target):
    low = 0
    high = len(items) - 1
    looks = 0
''',
       '''def search_steps(items, target):
    low = 0
    high = len(items) - 1
    looks = 0
    while low <= high:
        mid = (low + high) // 2
        looks += 1
        if items[mid] == target:
            return (mid, looks)
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return (-1, looks)
''',
       [("In 1 to 15, the middle value 8 takes 1 look", 'call("search_steps", list(range(1, 16)), 8) == (7, 1)'),
        ("In 1 to 15, the value 1 takes 4 looks", 'call("search_steps", list(range(1, 16)), 1) == (0, 4)'),
        ("A missing value takes 4 looks and gives `-1`", 'call("search_steps", list(range(1, 16)), 16) == (-1, 4)'),
        ("An empty list takes 0 looks", 'call("search_steps", [], 3) == (-1, 0)'),
        ("A thousand items never take more than 10 looks", 'max(call("search_steps", list(range(1000)), t)[1] for t in range(0, 1000, 7)) <= 10')],
       hints=["Add 1 to the count each time round the loop, when the middle item is looked at.",
              "Return the count both when the target is found and when the loop ends without it."],
       wrong=['''def search_steps(items, target):
    looks = 0
    for i in range(len(items)):
        looks += 1
        if items[i] == target:
            return (i, looks)
    return (-1, looks)
'''],
       explain="Each look halves what is left, so 1000 items need at most 10 looks and a million need at most 20. A linear search might need all of them."),

    Ex("Counting sort", "core",
       """Test marks are whole numbers from 0 to 100. Write `counting_sort(marks)`, which returns a new sorted list without comparing marks at all: count how many times each mark appears in a list of 101 counts, then write each mark out as many times as it was counted. Do not use `sort` or `sorted`.

```
>>> counting_sort([70, 45, 70, 100, 0])
[0, 45, 70, 70, 100]
```""",
       '''def counting_sort(marks):
    counts = [0] * 101
''',
       '''def counting_sort(marks):
    counts = [0] * 101
    for mark in marks:
        counts[mark] += 1
    result = []
    for mark in range(101):
        result += [mark] * counts[mark]
    return result
''',
       [("Sorts [70, 45, 70, 100, 0]", 'call("counting_sort", [70, 45, 70, 100, 0]) == [0, 45, 70, 70, 100]'),
        ("The ends of the range, 0 and 100, are included", 'call("counting_sort", [100, 0, 100]) == [0, 100, 100]'),
        ("An empty list gives an empty list", 'call("counting_sort", []) == []'),
        ("Sorts 10,000 marks quickly", 'test("m = [(i * 37) % 101 for i in range(10000)]\\nr = counting_sort(m)\\nresult = (len(r), r[0], r[-1], r == list(sorted(m)))") == (10000, 0, 100, True)'),
        ("Does its own sorting", NO_SORT)],
       hints=["`counts[mark] += 1` counts each mark.",
              "Then go through the marks 0 to 100 in order, adding each one to the result as many times as it was counted."],
       wrong=['''def counting_sort(marks):
    counts = [0] * 100
    for mark in marks:
        counts[mark] += 1
    result = []
    for mark in range(100):
        result += [mark] * counts[mark]
    return result
'''],
       explain="With only 100 counts a mark of 100 has nowhere to go. Counting sort takes time in proportion to the number of items plus the range of values, so it beats any comparison sort when the range is small."),

    Ex("Bubble sort, biggest first", "core",
       """Write `bubble_desc(items)`, which sorts a list in place from biggest to smallest with a bubble sort and returns how many swaps it made. Do not use `sort` or `sorted`.

```
>>> numbers = [2, 1, 3]
>>> bubble_desc(numbers), numbers
(2, [3, 2, 1])
```""",
       '''def bubble_desc(items):
    swaps = 0
''',
       '''def bubble_desc(items):
    swaps = 0
    for p in range(len(items) - 1):
        for i in range(len(items) - 1 - p):
            if items[i] < items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swaps += 1
    return swaps
''',
       [("[2, 1, 3] takes 2 swaps", 'test("n = [2, 1, 3]\\nresult = (bubble_desc(n), n)") == (2, [3, 2, 1])'),
        ("Smallest first takes the most swaps: 3 for 1 2 3", 'test("n = [1, 2, 3]\\nresult = (bubble_desc(n), n)") == (3, [3, 2, 1])'),
        ("Already in order takes none", 'test("n = [9, 5, 1]\\nresult = (bubble_desc(n), n)") == (0, [9, 5, 1])'),
        ("Equal items are never swapped", 'test("n = [4, 4, 4]\\nresult = (bubble_desc(n), n)") == (0, [4, 4, 4])'),
        ("Does its own sorting", NO_SORT)],
       hints=["Swap neighbours when the left one is smaller.",
              "Add 1 to a counter at every swap, and return it at the end."],
       wrong=['''def bubble_desc(items):
    swaps = 0
    for p in range(len(items) - 1):
        for i in range(len(items) - 1 - p):
            if items[i] <= items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swaps += 1
    return swaps
'''],
       explain="Swapping equal neighbours wastes work and makes the sort unstable. The number of swaps is always the number of pairs that are out of order, called inversions."),

    Ex("Quick sort in place", "stretch",
       """Write `quick_sort(items, low=0, high=None)`, which sorts the list in place, making no new lists. Partition the part from low to high around its last item, the pivot: move every smaller item to the front of the part, then put the pivot just after them. Then quick sort the parts either side of the pivot. Do not use `sort` or `sorted`.

```
>>> numbers = [7, 2, 9, 4, 7, 1]
>>> quick_sort(numbers)
>>> numbers
[1, 2, 4, 7, 7, 9]
```""",
       '''def quick_sort(items, low=0, high=None):
    if high is None:
        high = len(items) - 1
''',
       '''def quick_sort(items, low=0, high=None):
    if high is None:
        high = len(items) - 1
    if low >= high:
        return
    pivot = items[high]
    i = low
    for j in range(low, high):
        if items[j] < pivot:
            items[i], items[j] = items[j], items[i]
            i += 1
    items[i], items[high] = items[high], items[i]
    quick_sort(items, low, i - 1)
    quick_sort(items, i + 1, high)
''',
       [("Sorts [7, 2, 9, 4, 7, 1] in place", 'after("quick_sort", [7, 2, 9, 4, 7, 1])[0] == [1, 2, 4, 7, 7, 9]'),
        ("Copes with repeats, empty lists and one item", 'after("quick_sort", [3, 3, 3, 1])[0] == [1, 3, 3, 3] and after("quick_sort", [])[0] == [] and after("quick_sort", [8])[0] == [8]'),
        ("Sorts 2000 jumbled numbers", 'test("n = [(i * 7919) % 2000 for i in range(2000)]\\nquick_sort(n)\\nresult = n == list(range(2000))") is True'),
        ("Sorts in place and returns None", 'test("n = [3, 1, 2]\\nr = quick_sort(n)\\nresult = (r, n)") == (None, [1, 2, 3])'),
        ("Calls itself and does its own sorting", recursive("quick_sort") + " and " + NO_SORT)],
       hints=["Keep i as the next place for a smaller item. Go through the part with j, swapping each item smaller than the pivot into position i.",
              "Finally swap the pivot into position i, then sort `low` to `i - 1` and `i + 1` to `high`."],
       wrong=['''def quick_sort(items, low=0, high=None):
    if high is None:
        high = len(items) - 1
    if low >= high:
        return
    pivot = items[high]
    i = low
    for j in range(low, high):
        if items[j] < pivot:
            items[i], items[j] = items[j], items[i]
            i += 1
    quick_sort(items, low, i - 1)
    quick_sort(items, i + 1, high)
'''],
       explain="Forgetting to swap the pivot into place leaves it at the end of its part, out of order. This partition scheme is Lomuto's; sorting in place needs no extra lists at all."),

    Ex("Count the inversions", "stretch",
       """An inversion is a pair of positions i before j where `items[i] > items[j]`: it measures how far a list is from sorted. Write `inversions(items)`, which counts them without changing items. Checking every pair is far too slow for long lists: adapt merge sort, because when an item from the right half is merged before items still waiting in the left half, it forms an inversion with each of them.

```
>>> inversions([2, 4, 1, 3, 5])
3
```""",
       '''def inversions(items):
    pass
''',
       '''def sort_count(items):
    if len(items) <= 1:
        return list(items), 0
    mid = len(items) // 2
    left, a = sort_count(items[:mid])
    right, b = sort_count(items[mid:])
    merged = []
    count = a + b
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            count += len(left) - i
            j += 1
    merged += left[i:] + right[j:]
    return merged, count


def inversions(items):
    return sort_count(items)[1]
''',
       [("[2, 4, 1, 3, 5] has 3", 'call("inversions", [2, 4, 1, 3, 5]) == 3'),
        ("A sorted list has none, a reversed one has the most", 'call("inversions", [1, 2, 3, 4]) == 0 and call("inversions", [4, 3, 2, 1]) == 6'),
        ("Equal items are not inversions", 'call("inversions", [2, 2, 1]) == 2'),
        ("The list is not changed", 'test("n = [3, 1, 2]\\ninversions(n)\\nresult = n") == [3, 1, 2]'),
        ("Counts while merging, not by checking every pair", 'test("' + NUM + 'n = [Num(v) for v in range(200, 0, -1)]\\nresult = (inversions(n), Num.compares <= 3000)") == (19900, True)')],
       hints=["Write a helper that returns two things: the sorted list and the count.",
              "When the merge takes `right[j]` before `left[i]`, every one of the `len(left) - i` items left in the left half is bigger: add that many."],
       wrong=['''def inversions(items):
    count = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] > items[j]:
                count += 1
    return count
'''],
       explain="For a million items, checking every pair takes 500 billion comparisons; the merge sort version needs about 20 million. Recommendation sites use inversions to measure how alike two people's rankings are."),

    Ex("Search a sorted grid", "stretch",
       """In a grid where every row and every column is sorted in ascending order, start at the top right. If that cell is the target, stop; if it is bigger, move left, since everything below it is bigger too; if smaller, move down. Write `grid_search(grid, target)`, which returns `(row, column)` or `None`, looking at no more than rows plus columns cells.

```
>>> grid_search([[1, 4, 7], [2, 5, 8], [3, 6, 9]], 6)
(2, 1)
```""",
       '''def grid_search(grid, target):
    if len(grid) == 0:
        return None
    row = 0
    col = len(grid[0]) - 1
''',
       '''def grid_search(grid, target):
    if len(grid) == 0:
        return None
    row = 0
    col = len(grid[0]) - 1
    while row < len(grid) and col >= 0:
        value = grid[row][col]
        if value == target:
            return (row, col)
        if value > target:
            col -= 1
        else:
            row += 1
    return None
''',
       [("Finds 6 at (2, 1)", 'call("grid_search", [[1, 4, 7], [2, 5, 8], [3, 6, 9]], 6) == (2, 1)'),
        ("Finds the corners", 'call("grid_search", [[1, 4, 7], [2, 5, 8], [3, 6, 9]], 1) == (0, 0) and call("grid_search", [[1, 4, 7], [2, 5, 8], [3, 6, 9]], 9) == (2, 2)'),
        ("Missing values give None", 'call("grid_search", [[1, 4, 7], [2, 5, 8], [3, 6, 9]], 10) is None and call("grid_search", [[1, 4, 7], [2, 5, 8], [3, 6, 9]], 0) is None and call("grid_search", [], 3) is None'),
        ("Works on a grid that is not square", 'call("grid_search", [[1, 3, 5, 7], [10, 11, 16, 20]], 16) == (1, 2)'),
        ("Looks at no more than rows plus columns cells", 'test("' + LOOK + 'g = [Look(2 * (r * 100 + c) for c in range(100)) for r in range(100)]\\na = grid_search(g, 2 * (42 * 100 + 42))\\nb = grid_search(g, 4243)\\nresult = (a, b, len(Look.seen) <= 400)") == ((42, 42), None, True)')],
       hints=["From the top right corner, one comparison rules out a whole row or a whole column.",
              "Loop while the row is inside the grid and the column has not gone past the left edge."],
       wrong=['''def grid_search(grid, target):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == target:
                return (row, col)
    return None
'''],
       explain="Each step moves left or down, so it finishes within rows plus columns steps: 200 for a 100 by 100 grid of 10,000 cells. This is sometimes called a staircase search."),

    Ex("Square root by binary search", "stretch",
       """Write `int_sqrt(n)`, which returns the largest whole number k with k × k at most n, for any whole number n from 0 upwards. Binary search over the answer: start with the range 0 to n and halve it each time. It must handle `n = 10 ** 18` quickly. Do not use `math`, `**` or `pow`.

```
>>> int_sqrt(15), int_sqrt(16)
(3, 4)
```""",
       '''def int_sqrt(n):
    low = 0
    high = n
''',
       '''def int_sqrt(n):
    low = 0
    high = n
    while low < high:
        mid = (low + high + 1) // 2
        if mid * mid <= n:
            low = mid
        else:
            high = mid - 1
    return low
''',
       [("15 gives 3 and 16 gives 4", 'call("int_sqrt", 15) == 3 and call("int_sqrt", 16) == 4'),
        ("0 and 1 give themselves, and 2 gives 1", 'call("int_sqrt", 0) == 0 and call("int_sqrt", 1) == 1 and call("int_sqrt", 2) == 1'),
        ("A perfect square and the number just below it", 'call("int_sqrt", 99980001) == 9999 and call("int_sqrt", 99980000) == 9998'),
        ("Huge numbers quickly: 10 to the power 18", 'call("int_sqrt", 10 ** 18) == 10 ** 9 and call("int_sqrt", 10 ** 18 - 1) == 10 ** 9 - 1'),
        ("No math module, powers or pow", 'not uses(r"\\bmath\\b", r"\\*\\*", r"\\bpow\\s*\\(")')],
       hints=["If mid × mid is at most n, the answer is mid or more; otherwise it is less than mid.",
              "Use `mid = (low + high + 1) // 2` so the range always shrinks when low moves up to mid."],
       wrong=['''def int_sqrt(n):
    k = 0
    while (k + 1) * (k + 1) <= n:
        k += 1
    return k
'''],
       explain="Counting up from 0 needs a billion steps for 10 to the power 18; halving the range needs about 60. Binary search works on any question whose answer flips from yes to no just once."),

    Ex("Interpolation search", "stretch",
       """When a sorted list's values are spread evenly, you can guess where a target is, as you would open a dictionary near the back for Z. Write `interpolation_search(items, target)`, which returns its position or `-1`. While the target is between `items[low]` and `items[high]`, guess `pos = low + (target - items[low]) * (high - low) // (items[high] - items[low])`, then narrow the range as in a binary search. Watch out for `items[high]` equal to `items[low]`.

On evenly spread data it should find any item in a handful of looks.""",
       '''def interpolation_search(items, target):
    low = 0
    high = len(items) - 1
''',
       '''def interpolation_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high and items[low] <= target <= items[high]:
        if items[high] == items[low]:
            if items[low] == target:
                return low
            return -1
        pos = low + (target - items[low]) * (high - low) // (items[high] - items[low])
        if items[pos] == target:
            return pos
        if items[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    return -1
''',
       [("Finds values in an evenly spread list", 'call("interpolation_search", [10, 20, 30, 40, 50], 40) == 3 and call("interpolation_search", [10, 20, 30, 40, 50], 10) == 0'),
        ("Finds values in an uneven list too", 'call("interpolation_search", [1, 2, 3, 50, 99, 100], 50) == 3'),
        ("Missing values give `-1`", 'call("interpolation_search", [10, 20, 30], 25) == -1 and call("interpolation_search", [10, 20, 30], 99) == -1 and call("interpolation_search", [], 1) == -1'),
        ("Equal values do not divide by zero", 'call("interpolation_search", [7, 7, 7], 7) in [0, 1, 2] and call("interpolation_search", [7, 7, 7], 8) == -1'),
        ("A handful of looks on evenly spread data", 'test("' + SEEN + 's = Seen(range(0, 100000, 10))\\nr = [interpolation_search(s, t) for t in [0, 37770, 99990, 50000]]\\nresult = (r, len(Seen.seen) <= 12)") == ([0, 3777, 9999, 5000], True)')],
       hints=["The guess is the position the target would have if the values rose in a perfectly straight line from `items[low]` to `items[high]`.",
              "Stop when the target is outside `items[low]` to `items[high]`: it cannot be in the range."],
       wrong=['''def interpolation_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
'''],
       explain="A binary search needs about 14 looks for 10,000 items whatever the data; on evenly spread data interpolation search needs one or two. On badly uneven data it can be much slower, so binary search is the safer default."),
]

TOPIC = PTopic(
    slug="searching-and-sorting",
    title="Searching and Sorting",
    short="Linear and binary search, bubble, insertion, merge and quick sort, sorting with keys.",
    icon="i-search",
    blurb="Write the standard algorithms yourself: linear and binary search, bubble, insertion, merge and quick sort, then sort records by several keys and search lists with repeats.",
    skills=["Linear search and binary search", "Bubble sort, with and without the early stop",
            "Insertion sort", "Merging, merge sort and quick sort", "Sorting records with a key function",
            "Counting how much work an algorithm does"],
    revise=[("Searching and sorting", "/python/searching-and-sorting/"),
            ("Sorting algorithms", "/python/sorting-algorithms/")],
    minutes=110,
    reminder="""
### Binary search

```python
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1           # the target is in the right half
        else:
            high = mid - 1          # the target is in the left half
    return -1

print(binary_search([3, 8, 15, 21, 40], 21))
```

### The sorting algorithms

| Algorithm | How it works | Time |
| --- | --- | --- |
| Bubble sort | swap neighbours, pass after pass | n squared |
| Insertion sort | slot each item into the sorted part | n squared, fast when nearly sorted |
| Merge sort | split in half, sort each half, merge | n log n |
| Quick sort | split round a pivot, sort each side | n log n on average |

### Sorting with a key

```python
people = [("Zoe", 15), ("Adam", 17), ("Mia", 15)]

def by_age_then_name(person):
    name, age = person
    return (age, name)

print(sorted(people, key=by_age_then_name))
```
""",
    exercises=EXERCISES,
)
