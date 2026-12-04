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

EXERCISES += [
    Ex("Word counts", "core",
       """Write `word_counts(text)`, which returns a dictionary of how many times each word appears. Count words in small letters, and ignore the punctuation marks . , ! and ?.

```
>>> word_counts("The cat and the hat.")
{'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
```""",
       '''def word_counts(text):
    counts = {}
''',
       '''def word_counts(text):
    counts = {}
    for mark in ".,!?":
        text = text.replace(mark, "")
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts
''',
       [("The cat and the hat.", 'call("word_counts", "The cat and the hat.") == {"the": 2, "cat": 1, "and": 1, "hat": 1}'),
        ("Capitals and punctuation do not make new words", 'call("word_counts", "Hi! hi? HI.") == {"hi": 3}'),
        ("Commas are ignored too", 'call("word_counts", "red, green, red") == {"red": 2, "green": 1}'),
        ("No text gives an empty dictionary", 'call("word_counts", "") == {}')],
       hints=["`counts.get(word, 0)` is the count so far, or 0 for a new word.",
              "Remove each punctuation mark with `.replace()` and make the text small before splitting it."],
       wrong=['''def word_counts(text):
    counts = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    return counts
'''],
       explain="Without cleaning, \"The\", \"the\" and \"hat.\" are all different keys. Cleaning the data before counting is the step that is easiest to forget."),

    Ex("Merge two score tables", "core",
       """Two dictionaries map names to points. Write `merge_scores(a, b)`, which returns a new dictionary with everyone from both, adding the points of anyone who is in both. Do not change a or b.

```
>>> merge_scores({"Ana": 5, "Ben": 2}, {"Ben": 3, "Cal": 4})
{'Ana': 5, 'Ben': 5, 'Cal': 4}
```""",
       '''def merge_scores(a, b):
    pass
''',
       '''def merge_scores(a, b):
    total = dict(a)
    for name, points in b.items():
        total[name] = total.get(name, 0) + points
    return total
''',
       [("Ben's points are added together", 'call("merge_scores", {"Ana": 5, "Ben": 2}, {"Ben": 3, "Cal": 4}) == {"Ana": 5, "Ben": 5, "Cal": 4}'),
        ("No one in common", 'call("merge_scores", {"X": 1}, {"Y": 2}) == {"X": 1, "Y": 2}'),
        ("Empty tables", 'call("merge_scores", {}, {"Z": 7}) == {"Z": 7} and call("merge_scores", {}, {}) == {}'),
        ("Neither table is changed", 'test("a = {\'Ana\': 5}\\nb = {\'Ana\': 1}\\nmerge_scores(a, b)\\nresult = (a, b)") == ({"Ana": 5}, {"Ana": 1})')],
       hints=["Start from a copy of a: `dict(a)`.",
              "Then go through b's items, adding each one's points to whatever is there already."],
       wrong=['''def merge_scores(a, b):
    for name, points in b.items():
        a[name] = a.get(name, 0) + points
    return a
'''],
       explain="Updating a directly changes the caller's dictionary as well, because both names refer to the same object. Copying first keeps the inputs safe."),

    Ex("In one but not both", "core",
       """Write `only_in_one(a, b)`, which takes two lists and returns a sorted list of the different items that are in exactly one of them. Use sets.

```
>>> only_in_one([1, 2, 3, 3], [3, 4])
[1, 2, 4]
```""",
       '''def only_in_one(a, b):
    pass
''',
       '''def only_in_one(a, b):
    return sorted(set(a) ^ set(b))
''',
       [("[1, 2, 3, 3] and [3, 4] give [1, 2, 4]", 'call("only_in_one", [1, 2, 3, 3], [3, 4]) == [1, 2, 4]'),
        ("Words: cat dog and dog emu give cat emu", 'call("only_in_one", ["cat", "dog"], ["dog", "emu"]) == ["cat", "emu"]'),
        ("The same items in both give an empty list", 'call("only_in_one", [1, 2], [2, 1, 1]) == []'),
        ("Uses sets", 'uses(r"\\bset\\s*\\(", r"\\{")')],
       hints=["`set(a)` removes repeats. The `^` operator keeps items in one set or the other but not both.",
              "`sorted()` turns the set back into an ordered list."],
       wrong=['''def only_in_one(a, b):
    return sorted(set(a) | set(b))
'''],
       explain="`|` is the union, everything in either; `&` is the intersection, everything in both; `^`, the symmetric difference, is the union without the intersection."),

    Ex("Rank by value", "core",
       """Write `rank(scores)`, which takes a dictionary of names and scores and returns the names in order of score, highest first. Equal scores are in alphabetical order. Sort tuples: tuples compare their first items, then their second.

```
>>> rank({"Cy": 7, "Al": 9, "Bo": 7})
['Al', 'Bo', 'Cy']
```""",
       '''def rank(scores):
    pass
''',
       '''def rank(scores):
    pairs = sorted((-score, name) for name, score in scores.items())
    return [name for minus, name in pairs]
''',
       [("Highest first, ties alphabetical", 'call("rank", {"Cy": 7, "Al": 9, "Bo": 7}) == ["Al", "Bo", "Cy"]'),
        ("Everyone equal: alphabetical", 'call("rank", {"Zoe": 1, "Ann": 1, "Max": 1}) == ["Ann", "Max", "Zoe"]'),
        ("Negative scores sort below 0", 'call("rank", {"a": -2, "b": 0, "c": -1}) == ["b", "c", "a"]'),
        ("One name, and none", 'call("rank", {"Solo": 3}) == ["Solo"] and call("rank", {}) == []')],
       hints=["Make a tuple `(-score, name)` for each name: sorting puts the highest score first, and then names A to Z.",
              "Then take just the names out of the sorted tuples."],
       wrong=['''def rank(scores):
    pairs = sorted(((score, name) for name, score in scores.items()), reverse=True)
    return [name for score, name in pairs]
'''],
       explain="Reversing the whole sort also reverses the names in a tie, giving Cy before Bo. Negating just the score sorts it high to low while names still go A to Z."),

    Ex("Stock after sales", "core",
       """A shop's stock is a dictionary of item names and quantities, and sales is a list of the items sold, one sale each. Write `after_sales(stock, sales)`, which returns a new dictionary with the quantities reduced. Items that reach 0 are removed, and sales of items not in stock are ignored. Do not change stock.

```
>>> after_sales({"pen": 3, "ink": 1}, ["pen", "ink", "cap"])
{'pen': 2}
```""",
       '''def after_sales(stock, sales):
    pass
''',
       '''def after_sales(stock, sales):
    left = dict(stock)
    for item in sales:
        if item in left:
            left[item] -= 1
            if left[item] == 0:
                del left[item]
    return left
''',
       [("A pen is left at 2 and the ink is gone", 'call("after_sales", {"pen": 3, "ink": 1}, ["pen", "ink", "cap"]) == {"pen": 2}'),
        ("Several sales of the same item", 'call("after_sales", {"mug": 5}, ["mug", "mug", "mug"]) == {"mug": 2}'),
        ("No sales: the stock is unchanged", 'call("after_sales", {"a": 1}, []) == {"a": 1}'),
        ("The original stock is not changed", 'test("s = {\'pen\': 1}\\nafter_sales(s, [\'pen\'])\\nresult = s") == {"pen": 1}')],
       hints=["Work on a copy, `dict(stock)`, so the original is left alone.",
              "Check `if item in left:` before reducing, and `del left[item]` once it reaches 0."],
       wrong=['''def after_sales(stock, sales):
    left = dict(stock)
    for item in sales:
        left[item] = left.get(item, 0) - 1
    return left
'''],
       explain="Without the checks, the cap sale creates a quantity of minus one and the sold out ink stays with 0. Missing and zero entries both need handling."),

    Ex("Two that add up", "stretch",
       """Write `two_sum(numbers, target)`, which returns the positions (i, j), with i before j, of the first pair of numbers that add up to target, or `None` if no pair does. \"First\" means the pair whose second number comes earliest. Use a dictionary of the numbers seen so far, so one pass through the list is enough: it must handle 20,000 numbers quickly.

```
>>> two_sum([2, 7, 11, 15], 9)
(0, 1)
```""",
       '''def two_sum(numbers, target):
    seen = {}
''',
       '''def two_sum(numbers, target):
    seen = {}
    for j, n in enumerate(numbers):
        if target - n in seen:
            return (seen[target - n], j)
        if n not in seen:
            seen[n] = j
    return None
''',
       [("[2, 7, 11, 15] with target 9 gives (0, 1)", 'call("two_sum", [2, 7, 11, 15], 9) == (0, 1)'),
        ("The pair need not be neighbours", 'call("two_sum", [3, 8, 1, 5], 8) == (0, 3)'),
        ("The same number twice", 'call("two_sum", [4, 1, 4], 8) == (0, 2)'),
        ("No pair gives None", 'call("two_sum", [1, 2, 3], 100) is None and call("two_sum", [], 5) is None'),
        ("Fast on 20,000 numbers", 'test("nums_ = list(range(0, 40000, 2))\\nresult = two_sum(nums_, 79994)") == (19998, 19999)')],
       hints=["For each number n, the partner it needs is `target - n`. Look it up in a dictionary of numbers already seen, mapped to their positions.",
              "Check for the partner before adding n to the dictionary, so a number cannot pair with itself."],
       wrong=['''def two_sum(numbers, target):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return (i, j)
    return None
'''],
       explain="Checking every pair takes about 200 million steps for 20,000 numbers. The dictionary lookup takes the same time however big it gets, so one pass is enough."),

    Ex("First letter that appears once", "stretch",
       """Write `first_unique(text)`, which returns the first character in text that appears exactly once, or `None` if every character repeats. Count first, then look.

```
>>> first_unique("swiss")
'w'
```""",
       '''def first_unique(text):
    pass
''',
       '''def first_unique(text):
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    for char in text:
        if counts[char] == 1:
            return char
    return None
''',
       [("swiss gives w", 'call("first_unique", "swiss") == "w"'),
        ("programming gives p", 'call("first_unique", "programming") == "p"'),
        ("aabbcc gives None, and so does empty text", 'call("first_unique", "aabbcc") is None and call("first_unique", "") is None'),
        ("Capitals are different characters: Aa gives A", 'call("first_unique", "Aa") == "A"'),
        ("Works on a long text", 'test("t = \'ab\' * 10000 + \'z\'\\nresult = first_unique(t)") == "z"')],
       hints=["First pass: count every character in a dictionary.",
              "Second pass: go through the text in order and return the first character with a count of 1."],
       wrong=['''def first_unique(text):
    for char in sorted(set(text)):
        if text.count(char) == 1:
            return char
    return None
'''],
       explain="Going through the characters in alphabetical order loses the order of the text. Two passes keep it, and each pass is a simple loop."),

    Ex("Roman numerals back to numbers", "stretch",
       """Write `from_roman(text)`, which turns a Roman numeral back into a number, using a dictionary of the values I 1, V 5, X 10, L 50, C 100, D 500 and M 1000. A letter worth less than the one after it is subtracted, as in IV, instead of added.

```
>>> from_roman("MCMXCIV")
1994
```""",
       '''def from_roman(text):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
''',
       '''def from_roman(text):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i in range(len(text)):
        value = values[text[i]]
        if i + 1 < len(text) and value < values[text[i + 1]]:
            total -= value
        else:
            total += value
    return total
''',
       [("Simple numerals: III is 3, VIII is 8, MMXXIV is 2024", 'call("from_roman", "III") == 3 and call("from_roman", "VIII") == 8 and call("from_roman", "MMXXIV") == 2024'),
        ("Subtractions: IV, IX, XL, XC, CD and CM", '[call("from_roman", r) for r in ["IV", "IX", "XL", "XC", "CD", "CM"]] == [4, 9, 40, 90, 400, 900]'),
        ("MCMXCIV is 1994", 'call("from_roman", "MCMXCIV") == 1994'),
        ("MMMCMXCIX is 3999", 'call("from_roman", "MMMCMXCIX") == 3999')],
       hints=["Look at each letter and the one after it.",
              "If this letter's value is less than the next letter's, subtract it; otherwise add it. The last letter is always added."],
       wrong=['''def from_roman(text):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for letter in text:
        total += values[letter]
    return total
'''],
       explain="Adding every letter reads IV as 6. Looking one letter ahead is enough to spot every subtraction, because Roman numerals only ever subtract a single letter."),

    Ex("Most common words", "stretch",
       """Write `top_words(text, k)`, which returns a list of the k most common words in text, in small letters, most common first. Words with the same count are in alphabetical order. If there are fewer than k different words, return them all.

```
>>> top_words("b a c a b a", 2)
['a', 'b']
```""",
       '''def top_words(text, k):
    counts = {}
''',
       '''def top_words(text, k):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    ordered = sorted((-n, word) for word, n in counts.items())
    return [word for minus, word in ordered[:k]]
''',
       [("b a c a b a gives a then b", 'call("top_words", "b a c a b a", 2) == ["a", "b"]'),
        ("Ties go alphabetically", 'call("top_words", "dog cat emu cat dog", 3) == ["cat", "dog", "emu"]'),
        ("Capitals are counted as small letters", 'call("top_words", "The the THE end", 1) == ["the"]'),
        ("Asking for more words than there are", 'call("top_words", "one two", 5) == ["one", "two"] and call("top_words", "", 3) == []')],
       hints=["Count the words in a dictionary, then sort tuples of `(-count, word)`.",
              "Slicing with `[:k]` never fails, even when there are fewer than k items."],
       wrong=['''def top_words(text, k):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    ordered = sorted(counts, key=counts.get, reverse=True)
    return ordered[:k]
'''],
       explain="Sorting by count alone leaves ties in whatever order the words first appeared. A tie rule makes the answer the same every time, which matters for testing."),

    Ex("An index of words", "stretch",
       """A search engine keeps an index: for every word, which documents contain it. Write `build_index(docs)`, which takes a list of documents, each a string, and returns a dictionary mapping every word, in small letters, to a sorted list of the numbers of the documents containing it, counting from 0. Each document appears once in a list, however often the word is in it.

```
>>> build_index(["The cat", "the dog and the cat"])
{'the': [0, 1], 'cat': [0, 1], 'dog': [1], 'and': [1]}
```""",
       '''def build_index(docs):
    index = {}
''',
       '''def build_index(docs):
    index = {}
    for number, doc in enumerate(docs):
        for word in set(doc.lower().split()):
            index.setdefault(word, []).append(number)
    for word in index:
        index[word].sort()
    return index
''',
       [("Two documents", 'call("build_index", ["The cat", "the dog and the cat"]) == {"the": [0, 1], "cat": [0, 1], "dog": [1], "and": [1]}'),
        ("A word repeated in one document lists it once", 'call("build_index", ["a a a", "b"]) == {"a": [0], "b": [1]}'),
        ("Document numbers are in order", 'call("build_index", ["x", "y", "x y"])["x"] == [0, 2]'),
        ("No documents give an empty index", 'call("build_index", []) == {}')],
       hints=["Go through the documents with `enumerate` to know each one's number.",
              "A set of a document's words visits each word once. `index.setdefault(word, [])` gives the word's list, making it if needed."],
       wrong=['''def build_index(docs):
    index = {}
    for number, doc in enumerate(docs):
        for word in doc.lower().split():
            index.setdefault(word, []).append(number)
    return index
'''],
       explain="Without the set, a word used three times in one document lists that document three times. Search engines build exactly this kind of inverted index so a search does not have to read every page."),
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
