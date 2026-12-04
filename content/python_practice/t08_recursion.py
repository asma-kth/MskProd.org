"""Practice 8: recursion."""
from . import Ex, PTopic


def recursive(name, loops=False):
    """A check that the function calls itself, and, unless loops is True, uses no loop.

    The pattern reads the function's own indented lines one at a time, so it
    takes time in proportion to the program's length, whatever is typed."""
    check = r'uses(r"def %s\b[^\n]*\n(?:[ \t][^\n]*\n)*?[ \t][^\n]*\b%s\s*\(")' % (name, name)
    return check if loops else check + ' and count("For") + count("While") == 0'


EXERCISES = [
    Ex("Factorial", "warm",
       """The factorial of n, written n!, is n × (n minus 1) × ... × 1, and 0! is 1. Write a recursive function `factorial(n)`, with no loop.

```
>>> factorial(5)
120
```""",
       '''def factorial(n):
    # base case: when can you answer straight away?
    # recursive case: n! is n times (n - 1)!
    pass
''',
       '''def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
''',
       [("factorial(5) is 120", 'call("factorial", 5) == 120'),
        ("factorial(0) and factorial(1) are 1", 'call("factorial", 0) == 1 and call("factorial", 1) == 1'),
        ("factorial(10) is 3628800", 'call("factorial", 10) == 3628800'),
        ("Calls itself, with no loop", recursive("factorial"))],
       hints=["The base case is n == 0, which returns 1.",
              "Otherwise return `n * factorial(n - 1)`: the same problem, one size smaller."],
       explain="Every recursive function needs a base case that stops it, and a recursive case that moves towards the base case."),

    Ex("Add up to n", "warm",
       """Write a recursive function `sum_to(n)` that returns 1 + 2 + ... + n, and 0 when n is 0. Use no loop.

```
>>> sum_to(4)
10
```""",
       '''def sum_to(n):
    pass
''',
       '''def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n - 1)
''',
       [("sum_to(4) is 10", 'call("sum_to", 4) == 10'),
        ("sum_to(0) is 0", 'call("sum_to", 0) == 0'),
        ("sum_to(100) is 5050", 'call("sum_to", 100) == 5050'),
        ("Calls itself, with no loop", recursive("sum_to"))],
       hints=["The sum up to n is n plus the sum up to n minus 1."],
       explain="Each call waits for the smaller call to return, then adds its own n. The waiting calls are kept on the call stack."),

    Ex("Power", "warm",
       """Write a recursive function `power(base, exp)` that returns base to the power exp, for exp of 0 or more, using only multiplication: no `**` and no loop.

```
>>> power(2, 10)
1024
```""",
       '''def power(base, exp):
    pass
''',
       '''def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)
''',
       [("power(2, 10) is 1024", 'call("power", 2, 10) == 1024'),
        ("power(5, 0) is 1", 'call("power", 5, 0) == 1'),
        ("power(3, 4) is 81", 'call("power", 3, 4) == 81'),
        ("Calls itself, with no loop and no **", recursive("power") + ' and not uses(r"\\*\\*", r"\\bpow\\s*\\(")')],
       hints=["Anything to the power 0 is 1. Otherwise base to the exp is base times base to the exp minus 1."],
       explain="The same shape as factorial: a base case, then one multiplication on the way back up."),

    Ex("Reverse a string", "core",
       """Write a recursive function `reverse(text)` that returns text backwards, with no loop and no slicing step of minus 1.

```
>>> reverse("hello")
'olleh'
```""",
       '''def reverse(text):
    pass
''',
       '''def reverse(text):
    if text == "":
        return ""
    return reverse(text[1:]) + text[0]
''',
       [("reverse(\"hello\") is olleh", 'call("reverse", "hello") == "olleh"'),
        ("An empty string reverses to an empty string", 'call("reverse", "") == ""'),
        ("A single letter reverses to itself", 'call("reverse", "a") == "a"'),
        ("Calls itself, with no loop and no `[::-1]`", recursive("reverse") + ' and not uses(r"::\\s*-1", r"reversed")')],
       hints=["The reverse of a string is the reverse of everything after the first letter, followed by the first letter.",
              "`text[1:]` is everything after the first character, and `text[0]` is the first."],
       explain="Each call peels one character off the front and adds it to the end of the reversed rest."),

    Ex("Digit sum, recursively", "core",
       """Write a recursive function `digit_sum(n)` that returns the sum of the digits of a whole number n of 0 or more, using `%` and `//`, with no loop.

```
>>> digit_sum(2024)
8
```""",
       '''def digit_sum(n):
    pass
''',
       '''def digit_sum(n):
    if n < 10:
        return n
    return n % 10 + digit_sum(n // 10)
''',
       [("digit_sum(2024) is 8", 'call("digit_sum", 2024) == 8'),
        ("digit_sum(7) is 7 and digit_sum(0) is 0", 'call("digit_sum", 7) == 7 and call("digit_sum", 0) == 0'),
        ("digit_sum(987654321) is 45", 'call("digit_sum", 987654321) == 45'),
        ("Calls itself, with no loop", recursive("digit_sum"))],
       hints=["A single digit number is its own digit sum: that is the base case.",
              "Otherwise it is the last digit, `n % 10`, plus the digit sum of the rest, `n // 10`."],
       explain="Compare this with the `while` loop version: recursion replaces the loop, and the call stack holds the partial sums."),

    Ex("Fibonacci", "core",
       """The Fibonacci numbers start 0, 1, and each one after is the sum of the two before: 0, 1, 1, 2, 3, 5, 8, 13 ... Write a recursive function `fib(n)` that returns the nth, counting from fib(0) = 0, with no loop.

```
>>> fib(7)
13
```""",
       '''def fib(n):
    pass
''',
       '''def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
''',
       [("fib(0) is 0 and fib(1) is 1", 'call("fib", 0) == 0 and call("fib", 1) == 1'),
        ("fib(7) is 13", 'call("fib", 7) == 13'),
        ("fib(15) is 610", 'call("fib", 15) == 610'),
        ("Calls itself, with no loop", recursive("fib"))],
       hints=["There are two base cases: fib(0) is 0 and fib(1) is 1.",
              "The recursive case calls itself twice: `fib(n - 1) + fib(n - 2)`."],
       explain="Two recursive calls per call makes this slow: fib(30) makes over a million calls. The dynamic programming topic shows how to remember answers instead."),

    Ex("Palindromes, recursively", "core",
       """Write a recursive function `is_palindrome(text)` that returns `True` if text reads the same forwards and backwards. Compare the first and last characters, then check the middle. No loop, and no reversing.

```
>>> is_palindrome("racecar")
True
```""",
       '''def is_palindrome(text):
    pass
''',
       '''def is_palindrome(text):
    if len(text) < 2:
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])
''',
       [("racecar is a palindrome", 'call("is_palindrome", "racecar") is True'),
        ("python is not", 'call("is_palindrome", "python") is False'),
        ("An empty string and a single letter are palindromes", 'call("is_palindrome", "") is True and call("is_palindrome", "x") is True'),
        ("abca is not, though its ends match", 'call("is_palindrome", "abca") is False'),
        ("Calls itself, with no loop and no reversing", recursive("is_palindrome") + ' and not uses(r"::\\s*-1", r"reversed")')],
       hints=["A string of 0 or 1 characters is always a palindrome.",
              "If the ends differ the answer is False. If they match, the answer depends on `text[1:-1]`, the middle."],
       explain="There are two ways to stop: running out of characters, which means True, or finding a mismatch, which means False."),

    Ex("Flatten a nested list", "challenge",
       """A list can contain other lists, nested to any depth. Write a recursive function `flatten(items)` that returns one flat list of every value, in order.

```
>>> flatten([1, [2, [3, 4]], [], 5])
[1, 2, 3, 4, 5]
```""",
       '''def flatten(items):
    pass
''',
       '''def flatten(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result += flatten(item)
        else:
            result.append(item)
    return result
''',
       [("Flattens [1, [2, [3, 4]], [], 5]", 'call("flatten", [1, [2, [3, 4]], [], 5]) == [1, 2, 3, 4, 5]'),
        ("A flat list stays the same", 'call("flatten", [1, 2, 3]) == [1, 2, 3]'),
        ("Copes with very deep nesting", 'call("flatten", [[[[["deep"]]]], "end"]) == ["deep", "end"]'),
        ("Calls itself", recursive("flatten", loops=True))],
       hints=["`isinstance(item, list)` tells you whether an item is itself a list.",
              "Loop over the items. A plain value goes straight into the result; a list is flattened by a recursive call first."],
       explain="A loop handles one level, and recursion handles the depth. Without recursion you would need a loop for every level of nesting, and nobody knows how many there are."),

    Ex("Binary search, recursively", "challenge",
       """Write a recursive binary search `search(items, target, low=0, high=None)` that returns the index of target in the sorted list items, or minus 1 if it is not there. Look at the middle item, then search only the half that could hold the target. Use no loop.

```
>>> search([2, 5, 8, 12, 16, 23], 12)
3
```""",
       '''def search(items, target, low=0, high=None):
    if high is None:
        high = len(items) - 1
''',
       '''def search(items, target, low=0, high=None):
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return search(items, target, mid + 1, high)
    return search(items, target, low, mid - 1)
''',
       [("Finds 12 at index 3", 'call("search", [2, 5, 8, 12, 16, 23], 12) == 3'),
        ("Finds the first and the last items", 'call("search", [2, 5, 8, 12, 16, 23], 2) == 0 and call("search", [2, 5, 8, 12, 16, 23], 23) == 5'),
        ("Returns minus 1 when the target is missing", 'call("search", [2, 5, 8], 6) == -1 and call("search", [], 1) == -1'),
        ("Finds every item of a long list", 'all(call("search", list(range(0, 200, 2)), k) == k // 2 for k in range(0, 200, 2))'),
        ("Calls itself, with no loop", recursive("search"))],
       hints=["If low has passed high, the part left to search is empty: return minus 1.",
              "Compare the middle item with the target, then call `search` again with either `mid + 1, high` or `low, mid - 1`."],
       explain="Each call halves the part of the list still to search, so even a million items take about 20 calls."),

    Ex("Towers of Hanoi", "challenge",
       """In the Towers of Hanoi puzzle, n discs of different sizes sit on peg A, largest at the bottom. They must all move to peg C, one disc at a time, never putting a bigger disc on a smaller one, using peg B to help.

Write a recursive function `hanoi(n, source, target, spare)` that returns the list of moves, each a tuple `(from_peg, to_peg)`.

```
>>> hanoi(2, "A", "C", "B")
[('A', 'B'), ('A', 'C'), ('B', 'C')]
```""",
       '''def hanoi(n, source, target, spare):
    # to move n discs: move n - 1 out of the way, move the biggest, then move the n - 1 back on top
    pass
''',
       '''def hanoi(n, source, target, spare):
    if n == 0:
        return []
    return (hanoi(n - 1, source, spare, target)
            + [(source, target)]
            + hanoi(n - 1, spare, target, source))
''',
       [("Two discs take the three moves shown", 'call("hanoi", 2, "A", "C", "B") == [("A", "B"), ("A", "C"), ("B", "C")]'),
        ("One disc takes one move", 'call("hanoi", 1, "A", "C", "B") == [("A", "C")]'),
        ("Five discs take 31 moves, the least possible", 'len(call("hanoi", 5, "A", "C", "B")) == 31'),
        ("The moves really solve the puzzle", 'test("pegs = {\'A\': [3, 2, 1], \'B\': [], \'C\': []}\\nok = True\\nfor a, b in hanoi(3, \'A\', \'C\', \'B\'):\\n    disc = pegs[a].pop()\\n    if pegs[b] and pegs[b][-1] < disc:\\n        ok = False\\n    pegs[b].append(disc)\\nresult = ok and pegs[\'C\'] == [3, 2, 1]")'),
        ("Calls itself, with no loop", recursive("hanoi"))],
       hints=["The base case is 0 discs: no moves at all.",
              "Move n minus 1 discs from source to spare, then one move from source to target, then n minus 1 from spare to target. Join the three lists with `+`."],
       explain="n discs need 2 to the power n, minus 1, moves. The recursive solution is short because it trusts the smaller case to work."),
]

EXERCISES += [
    Ex("Highest common factor, recursively", "core",
       """Euclid's algorithm is naturally recursive: the highest common factor of a and 0 is a, and the highest common factor of a and b is the same as that of b and the remainder of a divided by b. Write `hcf(a, b)` recursively, with no loops and no `math` module.

```
>>> hcf(48, 18)
6
```""",
       '''def hcf(a, b):
    pass
''',
       '''def hcf(a, b):
    if b == 0:
        return a
    return hcf(b, a % b)
''',
       [("hcf(48, 18) is 6, and hcf(17, 5) is 1", 'call("hcf", 48, 18) == 6 and call("hcf", 17, 5) == 1'),
        ("Either order: hcf(75, 100) is 25", 'call("hcf", 75, 100) == 25'),
        ("The base case: hcf(7, 0) is 7", 'call("hcf", 7, 0) == 7'),
        ("Calls itself, with no loops or math module", recursive("hcf") + ' and not uses(r"\\bmath\\b")')],
       hints=["The base case is `b == 0`: return a.",
              "Otherwise return `hcf(b, a % b)`."],
       wrong=['''def hcf(a, b):
    if b == 0:
        return a
    return hcf(a % b, b)
'''],
       explain="The arguments must move: swapping their order makes b shrink towards 0. Keeping b in second place loops for ever, which Python stops with a RecursionError."),

    Ex("Add up a list, recursively", "core",
       """Write `total(items)`, which adds up a list of numbers recursively: the total of an empty list is 0, and the total of any other list is its first item plus the total of the rest. Do not use `sum()` or loops.

```
>>> total([1, 2, 3, 4])
10
```""",
       '''def total(items):
    pass
''',
       '''def total(items):
    if len(items) == 0:
        return 0
    return items[0] + total(items[1:])
''',
       [("total([1, 2, 3, 4]) is 10", 'call("total", [1, 2, 3, 4]) == 10'),
        ("An empty list totals 0", 'call("total", []) == 0'),
        ("Negative numbers and decimals", 'call("total", [5, -8, 2.5]) == -0.5'),
        ("Calls itself, with no sum() or loops", recursive("total") + ' and not uses(r"\\bsum\\s*\\(")')],
       hints=["The base case: an empty list has a total of 0.",
              "`items[1:]` is the rest of the list, everything after the first item."],
       wrong=['''def total(items):
    if len(items) == 1:
        return items[0]
    return items[0] + total(items[1:])
'''],
       explain="With a base case of one item, an empty list recurses for ever. The smallest possible input, the empty list, makes the safest base case."),

    Ex("Biggest in a list, recursively", "core",
       """Write `biggest(items)`, which returns the largest number in a list that is never empty, recursively: a list of one item has that item as its biggest; otherwise compare the first item with the biggest of the rest. Do not use `max()`, `sorted()` or loops.

```
>>> biggest([3, 9, 2, 7])
9
```""",
       '''def biggest(items):
    pass
''',
       '''def biggest(items):
    if len(items) == 1:
        return items[0]
    rest = biggest(items[1:])
    if items[0] > rest:
        return items[0]
    return rest
''',
       [("biggest([3, 9, 2, 7]) is 9", 'call("biggest", [3, 9, 2, 7]) == 9'),
        ("The biggest can be first or last", 'call("biggest", [10, 1, 2]) == 10 and call("biggest", [1, 2, 30]) == 30'),
        ("All negative: `biggest([-5, -2, -9])` is `-2`", 'call("biggest", [-5, -2, -9]) == -2'),
        ("One item", 'call("biggest", [4]) == 4'),
        ("Calls itself, with no max(), sorting or loops", recursive("biggest") + ' and not uses(r"\\bmax\\s*\\(", r"\\bsorted\\s*\\(", r"\\.sort\\s*\\(")')],
       hints=["The base case is a list of one item.",
              "Work out `biggest(items[1:])` once, store it, then compare it with `items[0]`."],
       wrong=['''def biggest(items):
    best = 0
    if len(items) == 1:
        return items[0]
    if items[0] > best:
        best = items[0]
    return biggest(items[1:])
'''],
       explain="The wrong version throws away the first item's comparison and only ever returns the last item. Each call must return its answer to the call that made it."),

    Ex("Count a letter, recursively", "core",
       """Write `count_char(text, char)`, which returns how many times char appears in text, recursively. Do not use `.count()` or loops.

```
>>> count_char("banana", "a")
3
```""",
       '''def count_char(text, char):
    pass
''',
       '''def count_char(text, char):
    if text == "":
        return 0
    rest = count_char(text[1:], char)
    if text[0] == char:
        return 1 + rest
    return rest
''',
       [("banana has 3 as", 'call("count_char", "banana", "a") == 3'),
        ("Capitals are different: Mississippi has 4 ss but no S", 'call("count_char", "Mississippi", "s") == 4 and call("count_char", "Mississippi", "S") == 0'),
        ("Empty text has none", 'call("count_char", "", "x") == 0'),
        ("Calls itself, with no count() or loops", recursive("count_char") + ' and not uses(r"\\.count\\s*\\(")')],
       hints=["The base case is empty text, which contains 0 of anything.",
              "Count the rest of the text recursively, then add 1 if the first character matches."],
       wrong=['''def count_char(text, char):
    if text == "":
        return 0
    if text[0] == char:
        return 1
    return count_char(text[1:], char)
'''],
       explain="Returning 1 at the first match stops counting there. Every call has to combine its own answer with the answer for the rest."),

    Ex("Binary, recursively", "core",
       """Write `to_binary(n)`, which returns the binary digits of a whole number n as text, recursively: 0 and 1 are themselves, and any bigger number is the binary of n // 2 followed by the last bit, n % 2. Do not use `bin()`, format codes or loops.

```
>>> to_binary(13)
'1101'
```""",
       '''def to_binary(n):
    pass
''',
       '''def to_binary(n):
    if n < 2:
        return str(n)
    return to_binary(n // 2) + str(n % 2)
''',
       [("13 is 1101, and 5 is 101", 'call("to_binary", 13) == "1101" and call("to_binary", 5) == "101"'),
        ("Powers of two: 8 is 1000 and 256 is 100000000", 'call("to_binary", 8) == "1000" and call("to_binary", 256) == "100000000"'),
        ("0 is 0 and 1 is 1", 'call("to_binary", 0) == "0" and call("to_binary", 1) == "1"'),
        ("Calls itself, with no bin(), format codes or loops", recursive("to_binary") + ' and not uses(r"\\bbin\\s*\\(", r"\\bformat\\s*\\(", r":0?\\d*b\\}")')],
       hints=["Base case: `if n < 2: return str(n)`.",
              "The last bit goes at the end, after the binary of everything else: `to_binary(n // 2) + str(n % 2)`."],
       wrong=['''def to_binary(n):
    if n < 2:
        return str(n)
    return str(n % 2) + to_binary(n // 2)
'''],
       explain="Putting the last bit first writes the number backwards, 1011 for 13. The recursion goes down to the most significant bit and builds the text on the way back up."),

    Ex("Every permutation", "stretch",
       """Write `permutations(text)`, which returns a sorted list of every way of arranging the letters of text, which are all different. Recursively, each letter in turn goes first, followed by every arrangement of the other letters. Loops are allowed inside the recursion, but not the `itertools` module.

```
>>> permutations("abc")
['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
```""",
       '''def permutations(text):
    pass
''',
       '''def permutations(text):
    if len(text) <= 1:
        return [text]
    result = []
    for i in range(len(text)):
        rest = text[:i] + text[i + 1:]
        for tail in permutations(rest):
            result.append(text[i] + tail)
    return sorted(result)
''',
       [("abc has 6 permutations", 'call("permutations", "abc") == ["abc", "acb", "bac", "bca", "cab", "cba"]'),
        ("ab has 2", 'call("permutations", "ab") == ["ab", "ba"]'),
        ("Empty text has one arrangement, itself", 'call("permutations", "") == [""] and call("permutations", "z") == ["z"]'),
        ("4 letters have 24 different arrangements", 'len(call("permutations", "abcd")) == 24 and len(set(call("permutations", "abcd"))) == 24'),
        ("Calls itself, without itertools", recursive("permutations", loops=True) + ' and not uses(r"\\bitertools\\b")')],
       hints=["Base case: text of 0 or 1 letters has one arrangement.",
              "For each position i, take that letter out, `text[:i] + text[i + 1:]`, and put it in front of every permutation of what is left."],
       wrong=['''def permutations(text):
    if len(text) <= 1:
        return [text]
    result = []
    for i in range(len(text)):
        result.append(text[i] + text[:i] + text[i + 1:])
    return sorted(result)
'''],
       explain="Moving each letter to the front once gives only n arrangements. Recursing on the rest gives all n factorial of them: 3 letters have 6 and 10 letters have over 3 million."),

    Ex("Every subset", "stretch",
       """Write `subsets(items)`, which returns a list of every subset of a list, the power set, each subset keeping the items in their original order. Recursively: the subsets of a list are the subsets of the rest, plus the same subsets with the first item added.

```
>>> sorted(subsets([1, 2, 3]))
[[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
```""",
       '''def subsets(items):
    pass
''',
       '''def subsets(items):
    if len(items) == 0:
        return [[]]
    rest = subsets(items[1:])
    return rest + [[items[0]] + s for s in rest]
''',
       [("[1, 2, 3] has these 8 subsets", 'sorted(call("subsets", [1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]'),
        ("An empty list has one subset, the empty list", 'call("subsets", []) == [[]]'),
        ("Items keep their order: [b, a] has [b, a], not [a, b]", '["b", "a"] in call("subsets", ["b", "a"]) and ["a", "b"] not in call("subsets", ["b", "a"])'),
        ("5 items have 32 different subsets", 'len(call("subsets", [1, 2, 3, 4, 5])) == 32 and len(set(tuple(s) for s in call("subsets", [1, 2, 3, 4, 5]))) == 32'),
        ("Calls itself", recursive("subsets", loops=True))],
       hints=["Base case: the only subset of an empty list is the empty list, so return `[[]]`.",
              "Get the subsets of `items[1:]` once. Every one of them is a subset, and so is every one with `items[0]` put in front."],
       wrong=['''def subsets(items):
    if len(items) == 0:
        return []
    rest = subsets(items[1:])
    return rest + [[items[0]] + s for s in rest]
'''],
       explain="Returning `[]` instead of `[[]]` for the base case means there are no subsets to build on, so the answer is always empty. Each extra item doubles the number of subsets."),

    Ex("How deep?", "stretch",
       """Lists can hold lists. Write `depth(nested)`, which returns how deeply a list is nested: a list with no lists inside it, even an empty one, has depth 1, and otherwise the depth is 1 more than its deepest inner list.

```
>>> depth([1, [2, [3]], [4]])
3
```""",
       '''def depth(nested):
    pass
''',
       '''def depth(nested):
    deepest = 0
    for item in nested:
        if isinstance(item, list):
            deepest = max(deepest, depth(item))
    return 1 + deepest
''',
       [("[1, [2, [3]], [4]] has depth 3", 'call("depth", [1, [2, [3]], [4]]) == 3'),
        ("A flat list, and an empty one, have depth 1", 'call("depth", [1, 2, 3]) == 1 and call("depth", []) == 1'),
        ("[[], []] has depth 2", 'call("depth", [[], []]) == 2'),
        ("The deepest branch wins, wherever it is", 'call("depth", [[[[1]]], 2, [3]]) == 4 and call("depth", [1, [2], [[[[5]]]]]) == 5'),
        ("Calls itself", recursive("depth", loops=True))],
       hints=["`isinstance(item, list)` says whether an item is itself a list.",
              "Find the depth of every inner list, keep the biggest, and add 1 for this level."],
       wrong=['''def depth(nested):
    for item in nested:
        if isinstance(item, list):
            return 1 + depth(item)
    return 1
'''],
       explain="Returning at the first inner list ignores the others, so a deeper list later on is missed. The answer depends on every branch, which is why trees and nested data suit recursion."),

    Ex("Ways to make change", "stretch",
       """Write `ways(amount, coins)`, which returns how many different ways amount can be made from coins of the values in the list coins, using as many of each as needed. Order does not matter: 1 + 2 and 2 + 1 are the same way. Recursively, either use at least one of the first coin, or none of it at all.

```
>>> ways(4, [1, 2])
3
```""",
       '''def ways(amount, coins):
    pass
''',
       '''def ways(amount, coins):
    if amount == 0:
        return 1
    if amount < 0 or len(coins) == 0:
        return 0
    return ways(amount - coins[0], coins) + ways(amount, coins[1:])
''',
       [("4 from 1s and 2s: 3 ways", 'call("ways", 4, [1, 2]) == 3'),
        ("10 from 1, 2 and 5: 10 ways", 'call("ways", 10, [1, 2, 5]) == 10'),
        ("Impossible amounts give 0, and 0 can be made 1 way", 'call("ways", 3, [2]) == 0 and call("ways", 0, [1, 2]) == 1 and call("ways", 5, []) == 0'),
        ("50p from British coins: 451 ways", 'call("ways", 50, [1, 2, 5, 10, 20, 50]) == 451'),
        ("Calls itself", recursive("ways", loops=True))],
       hints=["Two base cases: an amount of 0 has exactly one way, using nothing; a negative amount or no coins left has none.",
              "Add the ways that use the first coin, `ways(amount - coins[0], coins)`, to the ways that never use it, `ways(amount, coins[1:])`."],
       wrong=['''def ways(amount, coins):
    if amount == 0:
        return 1
    if amount < 0:
        return 0
    total = 0
    for c in coins:
        total += ways(amount - c, coins)
    return total
'''],
       explain="Trying every coin at every step counts 1 + 2 and 2 + 1 separately, giving 5 for 4 from 1s and 2s. Deciding about one coin at a time counts each combination once."),

    Ex("Flood fill", "stretch",
       """A paint program's fill tool changes a whole area of one colour. Write `flood_fill(grid, row, col, new)`, where grid is a list of lists of characters. It changes the character at (row, col), and every character joined to it by a path of up, down, left and right steps through the same character, to new, in place, and returns nothing.

```
grid = [list("..#"),
        list(".##"),
        list("#..")]
flood_fill(grid, 0, 0, "o")
# grid is now [o o #] [o # #] [# . .]
```""",
       '''def flood_fill(grid, row, col, new):
    old = grid[row][col]
''',
       '''def flood_fill(grid, row, col, new):
    old = grid[row][col]
    if old == new:
        return
    fill(grid, row, col, old, new)


def fill(grid, row, col, old, new):
    if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]):
        return
    if grid[row][col] != old:
        return
    grid[row][col] = new
    fill(grid, row + 1, col, old, new)
    fill(grid, row - 1, col, old, new)
    fill(grid, row, col + 1, old, new)
    fill(grid, row, col - 1, old, new)
''',
       [("Fills the top left area only", 'test("g = [list(\'..#\'), list(\'.##\'), list(\'#..\')]\\nflood_fill(g, 0, 0, \'o\')\\nresult = [\'\'.join(r) for r in g]") == ["oo#", "o##", "#.."]'),
        ("Diagonals do not join areas", 'test("g = [list(\'.#\'), list(\'#.\')]\\nflood_fill(g, 0, 0, \'x\')\\nresult = [\'\'.join(r) for r in g]") == ["x#", "#."]'),
        ("Fills a winding area", 'test("g = [list(\'....\'), list(\'###.\'), list(\'....\')]\\nflood_fill(g, 2, 0, \'*\')\\nresult = [\'\'.join(r) for r in g]") == ["****", "###*", "****"]'),
        ("Filling with the same character changes nothing and does not loop for ever", 'test("g = [list(\'ab\'), list(\'aa\')]\\nflood_fill(g, 0, 0, \'a\')\\nresult = [\'\'.join(r) for r in g]") == ["ab", "aa"]'),
        ("Returns nothing", 'test("g = [list(\'a\')]\\nresult = flood_fill(g, 0, 0, \'b\')") is None')],
       hints=["Recursively fill the four neighbours. Stop if a square is outside the grid or is not the old character.",
              "Change the square before recursing, so it is never visited twice. If old and new are the same, do nothing at all."],
       wrong=['''def flood_fill(grid, row, col, new):
    old = grid[row][col]
    grid[row][col] = new
    if row + 1 < len(grid) and grid[row + 1][col] == old:
        flood_fill(grid, row + 1, col, new)
    if col + 1 < len(grid[0]) and grid[row][col + 1] == old:
        flood_fill(grid, row, col + 1, new)
'''],
       explain="Filling only down and right misses areas that wind back up or left. All four directions are needed, and changing each square as you go stops the recursion revisiting it."),
]

TOPIC = PTopic(
    slug="recursion",
    title="Recursion",
    short="Base cases, recursive cases and the call stack, from factorial to Hanoi.",
    icon="i-repeat",
    blurb="Functions that call themselves: base cases, recursive cases and the call stack, from factorial and Fibonacci to binary search, nested lists and the Towers of Hanoi.",
    skills=["Writing a base case and a recursive case", "Recursion on numbers, strings and lists",
            "Two recursive calls in one function", "Recursion with extra parameters, as in binary search",
            "Building a result list on the way back up"],
    revise=[("Recursion", "/python/recursion/")],
    minutes=90,
    reminder="""
### Base case and recursive case

```python
def countdown(n):
    if n == 0:                   # base case: stop here
        print("Lift off!")
    else:
        print(n)
        countdown(n - 1)         # recursive case: a smaller problem

countdown(3)

def total(items):
    if not items:                # an empty list adds up to 0
        return 0
    return items[0] + total(items[1:])

print(total([4, 8, 15]))
```

!key Three rules :: Every recursive function needs a base case, a recursive case, and each call must move closer to the base case. Without that, it calls itself until Python stops it with a RecursionError.

### The call stack

Each call waits on the call stack until the smaller call returns. `total([4, 8, 15])` waits for `total([8, 15])`, which waits for `total([15])`, which waits for `total([])`, which returns 0. Then the answers come back up: 15, then 23, then 27.
""",
    exercises=EXERCISES,
)
