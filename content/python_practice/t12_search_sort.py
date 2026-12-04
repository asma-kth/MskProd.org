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

A binary search of a thousand items should look at about ten of them. The last test checks that.""",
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

Insertion sort is quick on a list that is already nearly sorted: given a sorted list it makes just one comparison per item. The last test checks that. Do not use `sort` or `sorted`.""",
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

When the middle item matches, do not stop: remember its index and keep searching the left half, in case there is an earlier copy. Like any binary search it should look at only a few items, even when there are a thousand copies of the target.""",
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
