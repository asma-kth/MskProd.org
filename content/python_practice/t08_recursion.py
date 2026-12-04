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
