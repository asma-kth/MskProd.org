"""Practice 7: dictionaries, tuples and sets."""
from . import Ex, PTopic

EXERCISES = [
    Ex("Phone book lookup", "warm",
       """A phone book is a dictionary from names to numbers. Write a function `lookup(book, name)` that returns the number for name, or `Unknown` if the name is not in the book.

```
>>> book = {"Ada": "0123", "Alan": "0456"}
>>> lookup(book, "Ada")
'0123'
>>> lookup(book, "Grace")
'Unknown'
```""",
       '''def lookup(book, name):
    pass
''',
       '''def lookup(book, name):
    return book.get(name, "Unknown")
''',
       [("Finds Ada's number", 'call("lookup", {"Ada": "0123", "Alan": "0456"}, "Ada") == "0123"'),
        ("Gives Unknown for a missing name", 'call("lookup", {"Ada": "0123"}, "Grace") == "Unknown"'),
        ("Works on an empty book", 'call("lookup", {}, "Ada") == "Unknown"')],
       hints=["`book.get(name, default)` gives the default when name is not a key, instead of crashing."],
       explain="`book[name]` raises a `KeyError` for a missing key. `.get()` with a default, or a test with `in`, avoids the crash."),

    Ex("Word lengths", "warm",
       """Write a function `lengths(words)` that takes a list of words and returns a dictionary mapping each word to its number of letters.

```
>>> lengths(["cat", "horse"])
{'cat': 3, 'horse': 5}
```""",
       '''def lengths(words):
    result = {}
    return result
''',
       '''def lengths(words):
    result = {}
    for word in words:
        result[word] = len(word)
    return result
''',
       [("lengths([\"cat\", \"horse\"]) is {'cat': 3, 'horse': 5}", 'call("lengths", ["cat", "horse"]) == {"cat": 3, "horse": 5}'),
        ("An empty list gives an empty dictionary", 'call("lengths", []) == {}'),
        ("A repeated word appears once", 'call("lengths", ["a", "a", "bb"]) == {"a": 1, "bb": 2}')],
       hints=["`result[word] = len(word)` adds a key, or replaces it if it is already there."],
       explain="Assigning to a key that does not exist yet creates it, so building a dictionary in a loop needs no special first step."),

    Ex("How many different?", "warm",
       """Write a function `distinct(items)` that returns how many different values the list items contains, using a set.

```
>>> distinct([3, 1, 3, 2, 1])
3
```""",
       '''def distinct(items):
    pass
''',
       '''def distinct(items):
    return len(set(items))
''',
       [("[3, 1, 3, 2, 1] has 3 different values", 'call("distinct", [3, 1, 3, 2, 1]) == 3'),
        ("Works with words", 'call("distinct", ["a", "b", "a"]) == 2'),
        ("An empty list has 0", 'call("distinct", []) == 0'),
        ("Uses a set", 'uses(r"\\bset\\s*\\(", r"\\{[^:}]+\\}")')],
       hints=["`set(items)` keeps one copy of each value."],
       explain="A set cannot hold duplicates, so turning a list into a set and measuring it counts the distinct values."),

    Ex("Letter frequencies", "core",
       """Write a function `letter_counts(text)` that returns a dictionary of how many times each letter appears in text. Count capital and small letters together, as small letters, and ignore everything that is not a letter.

```
>>> letter_counts("Hello!")
{'h': 1, 'e': 1, 'l': 2, 'o': 1}
```""",
       '''def letter_counts(text):
    counts = {}
    return counts
''',
       '''def letter_counts(text):
    counts = {}
    for ch in text.lower():
        if ch.isalpha():
            counts[ch] = counts.get(ch, 0) + 1
    return counts
''',
       [("Hello! gives h 1, e 1, l 2, o 1", 'call("letter_counts", "Hello!") == {"h": 1, "e": 1, "l": 2, "o": 1}'),
        ("Capitals count as small letters", 'call("letter_counts", "AaA") == {"a": 3}'),
        ("Ignores spaces, digits and punctuation", 'call("letter_counts", "a 1, b?") == {"a": 1, "b": 1}'),
        ("An empty string gives an empty dictionary", 'call("letter_counts", "") == {}')],
       hints=["`ch.isalpha()` is True only for letters.",
              "`counts.get(ch, 0) + 1` adds one to the count, starting from 0 the first time a letter is seen."],
       explain="Counting with a dictionary is one of the most useful patterns in programming: the key is the thing, the value is how many."),

    Ex("Swap keys and values", "core",
       """Write a function `invert(d)` that returns a new dictionary with the keys and values of d swapped. You can assume no two keys share a value.

```
>>> invert({"red": "#f00", "green": "#0f0"})
{'#f00': 'red', '#0f0': 'green'}
```""",
       '''def invert(d):
    pass
''',
       '''def invert(d):
    result = {}
    for key, value in d.items():
        result[value] = key
    return result
''',
       [("Swaps colour names and codes", 'call("invert", {"red": "#f00", "green": "#0f0"}) == {"#f00": "red", "#0f0": "green"}'),
        ("Works with numbers", 'call("invert", {1: "one", 2: "two"}) == {"one": 1, "two": 2}'),
        ("Leaves the original dictionary unchanged", 'after("invert", {"a": 1})[0] == {"a": 1}')],
       hints=["`for key, value in d.items():` gives each pair in turn."],
       explain="`.items()` gives (key, value) tuples, and the `for` line unpacks each tuple into two names."),

    Ex("Friends in common", "core",
       """Write a function `common(a, b)` that returns a sorted list of the names that appear in both lists a and b, each once.

```
>>> common(["Sam", "Ali", "Jo"], ["Jo", "Ali", "Kim", "Jo"])
['Ali', 'Jo']
```""",
       '''def common(a, b):
    pass
''',
       '''def common(a, b):
    return sorted(set(a) & set(b))
''',
       [("Sam, Ali, Jo and Jo, Ali, Kim share Ali and Jo", 'call("common", ["Sam", "Ali", "Jo"], ["Jo", "Ali", "Kim", "Jo"]) == ["Ali", "Jo"]'),
        ("No names in common gives an empty list", 'call("common", ["A"], ["B"]) == []'),
        ("Duplicates appear only once", 'call("common", ["x", "x"], ["x"]) == ["x"]')],
       hints=["`set(a) & set(b)` is the intersection: what is in both.", "`sorted()` turns a set into a sorted list."],
       explain="Sets have the operations from maths: `&` for intersection, `|` for union and `-` for difference."),

    Ex("The oldest person", "core",
       """People are stored as a list of tuples, each `(name, age)`. Write a function `oldest(people)` that returns the name of the oldest person. If two are equally old, return the one that comes first.

```
>>> oldest([("Ada", 36), ("Alan", 41), ("Grace", 41)])
'Alan'
```""",
       '''def oldest(people):
    pass
''',
       '''def oldest(people):
    best_name, best_age = people[0]
    for name, age in people:
        if age > best_age:
            best_name, best_age = name, age
    return best_name
''',
       [("Alan is the first of the two oldest", 'call("oldest", [("Ada", 36), ("Alan", 41), ("Grace", 41)]) == "Alan"'),
        ("Works when the oldest is first", 'call("oldest", [("Tim", 70), ("Kid", 9)]) == "Tim"'),
        ("Works with one person", 'call("oldest", [("Solo", 20)]) == "Solo"')],
       hints=["Unpack each tuple in the `for` line: `for name, age in people:`.",
              "Only replace the best so far when an age is strictly bigger, so the first of a tie wins."],
       explain="A tuple is a fixed record of values. Unpacking gives each part a name, which reads far better than `person[1]`."),

    Ex("Group by first letter", "challenge",
       """Write a function `group_by_letter(words)` that returns a dictionary mapping each first letter to a list of the words starting with it, in the order they appear.

```
>>> group_by_letter(["apple", "bean", "avocado", "beet", "corn"])
{'a': ['apple', 'avocado'], 'b': ['bean', 'beet'], 'c': ['corn']}
```""",
       '''def group_by_letter(words):
    groups = {}
    return groups
''',
       '''def group_by_letter(words):
    groups = {}
    for word in words:
        first = word[0]
        if first not in groups:
            groups[first] = []
        groups[first].append(word)
    return groups
''',
       [("Groups apple and avocado, and bean and beet", 'call("group_by_letter", ["apple", "bean", "avocado", "beet", "corn"]) == {"a": ["apple", "avocado"], "b": ["bean", "beet"], "c": ["corn"]}'),
        ("Keeps the words in their original order", 'call("group_by_letter", ["zz", "za", "zb"]) == {"z": ["zz", "za", "zb"]}'),
        ("An empty list gives an empty dictionary", 'call("group_by_letter", []) == {}')],
       hints=["The first time you meet a letter, give it an empty list. Then append the word to its list.",
              "`if first not in groups:` checks whether a key exists yet."],
       explain="A dictionary of lists groups data by a key, which is exactly what a database does with GROUP BY."),

    Ex("Basket total", "challenge",
       """A shop keeps a dictionary of prices, and a basket is a dictionary of item names to quantities. Write a function `checkout(prices, basket)` that returns a tuple of two things: the total cost rounded to 2 decimal places, and a sorted list of any basket items the shop has no price for, which are left out of the total.

```
>>> prices = {"tea": 1.5, "cake": 2.25}
>>> checkout(prices, {"tea": 2, "cake": 1, "pie": 3})
(5.25, ['pie'])
```""",
       '''def checkout(prices, basket):
    pass
''',
       '''def checkout(prices, basket):
    total = 0
    missing = []
    for item, quantity in basket.items():
        if item in prices:
            total += prices[item] * quantity
        else:
            missing.append(item)
    return round(total, 2), sorted(missing)
''',
       [("Two teas and a cake cost 5.25, and pie is missing", 'call("checkout", {"tea": 1.5, "cake": 2.25}, {"tea": 2, "cake": 1, "pie": 3}) == (5.25, ["pie"])'),
        ("An empty basket costs 0 with nothing missing", 'call("checkout", {"tea": 1.5}, {}) == (0, [])'),
        ("Missing items are sorted", 'call("checkout", {}, {"z": 1, "a": 2}) == (0, ["a", "z"])'),
        ("Rounds the total: 3 at 0.1 is 0.3", 'call("checkout", {"pen": 0.1}, {"pen": 3}) == (0.3, [])')],
       hints=["Loop over `basket.items()` to get each item with its quantity.",
              "Check `item in prices` before looking its price up."],
       explain="Rounding matters: 0.1 times 3 is 0.30000000000000004 in binary floating point, so money should always be rounded, or kept in pence."),

    Ex("Anagram groups", "challenge",
       """Two words are anagrams if they use exactly the same letters, such as `listen` and `silent`. Write a function `anagram_groups(words)` that returns a list of groups of anagrams: each group a sorted list of two or more words, and the groups sorted by their first word. Words with no anagram in the list are left out.

```
>>> anagram_groups(["listen", "tea", "silent", "eat", "dog", "enlist"])
[['eat', 'tea'], ['enlist', 'listen', 'silent']]
```""",
       '''def anagram_groups(words):
    pass
''',
       '''def anagram_groups(words):
    groups = {}
    for word in words:
        key = "".join(sorted(word))
        groups.setdefault(key, []).append(word)
    result = [sorted(group) for group in groups.values() if len(group) >= 2]
    return sorted(result)
''',
       [("Finds the two groups of anagrams", 'call("anagram_groups", ["listen", "tea", "silent", "eat", "dog", "enlist"]) == [["eat", "tea"], ["enlist", "listen", "silent"]]'),
        ("No anagrams gives an empty list", 'call("anagram_groups", ["one", "two"]) == []'),
        ("Sorts the groups by their first word", 'call("anagram_groups", ["ba", "ab", "dc", "cd"]) == [["ab", "ba"], ["cd", "dc"]]')],
       hints=["Anagrams have the same letters in sorted order: `\"\".join(sorted(\"silent\"))` is `\"eilnst\"`, just like listen.",
              "Use that sorted string as a dictionary key, and collect the words that share it."],
       explain="Choosing a clever key turns a hard comparison problem into simple grouping, the same trick that makes hash tables fast."),
]

TOPIC = PTopic(
    slug="dictionaries-tuples-and-sets",
    title="Dictionaries, Tuples and Sets",
    short="Key and value lookups, counting, records as tuples, and set operations.",
    icon="i-database",
    blurb="Python's other built in data structures: dictionaries that look values up by key, tuples as fixed records, and sets for membership and the operations from maths.",
    skills=["Creating, reading and updating dictionaries", "Looping over `.items()`, and `.get()` with a default",
            "Counting and grouping with a dictionary", "Tuples as records, and unpacking them",
            "Sets, with intersection, union and difference"],
    revise=[("Dictionaries, files and errors", "/python/dictionaries-files-and-errors/")],
    minutes=85,
    reminder="""
### Dictionaries

```python
ages = {"Ada": 36, "Alan": 41}
ages["Grace"] = 85               # add, or replace
print(ages["Ada"], ages.get("Tim", "none"), "Alan" in ages)
for name, age in ages.items():   # each key with its value
    print(name, age)
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)
```

### Tuples and sets

```python
point = (3, 4)                   # a tuple: a fixed record
x, y = point                     # unpacking
print(x + y)

a = {1, 2, 3}
b = {3, 4}
print(a & b, a | b, a - b)       # intersection, union, difference
print(len(set([1, 1, 2])))       # 2: a set keeps one copy of each
```

| Structure | Written | Changeable | Ordered | Duplicates |
| list | `[1, 2]` | yes | yes | yes |
| tuple | `(1, 2)` | no | yes | yes |
| dictionary | `{"a": 1}` | yes | by insertion | keys are unique |
| set | `{1, 2}` | yes | no | no |
""",
    exercises=EXERCISES,
)
