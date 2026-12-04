"""Practice 15: functional programming."""
from . import Ex, PTopic

NO_LOOPS = 'count("For") + count("While") == 0'


def recursive(name):
    """A check that the function `name` calls itself."""
    return r'uses(r"def %s\b[^\n]*\n(?:[ \t][^\n]*\n)*?[ \t][^\n]*\b%s\s*\(")' % (name, name)


EXERCISES = [
    Ex("Map and filter", "warm",
       """`map(f, items)` applies the function f to every item, and `filter(f, items)` keeps the items for which f gives `True`. Both hand back their results one at a time, so wrap them in `list(...)`.

Write two functions without any loops, each using a lambda:

- `squares(numbers)` returns the square of every number, using `map`
- `evens(numbers)` returns only the even numbers, using `filter`

```
>>> squares([1, 2, 3]), evens([1, 2, 3, 4, 6])
([1, 4, 9], [2, 4, 6])
```""",
       '''def squares(numbers):
    pass


def evens(numbers):
    pass
''',
       '''def squares(numbers):
    return list(map(lambda n: n * n, numbers))


def evens(numbers):
    return list(filter(lambda n: n % 2 == 0, numbers))
''',
       [("squares([1, 2, 3]) gives [1, 4, 9]", 'call("squares", [1, 2, 3]) == [1, 4, 9] and call("squares", []) == []'),
        ("evens([1, 2, 3, 4, 6]) gives [2, 4, 6]", 'call("evens", [1, 2, 3, 4, 6]) == [2, 4, 6] and call("evens", [1, 3]) == []'),
        ("Uses map, filter and lambdas", 'uses(r"\\bmap\\s*\\(") and uses(r"\\bfilter\\s*\\(") and count("Lambda") >= 2'),
        ("No loops", NO_LOOPS)],
       hints=["`lambda n: n * n` is a function that squares its input.",
              "`list(map(lambda n: n * n, numbers))` turns the results into a list."],
       wrong=['''def squares(numbers):
    return map(lambda n: n * n, numbers)


def evens(numbers):
    return filter(lambda n: n % 2 == 0, numbers)
'''],
       explain="Without `list(...)` you get a map object, which makes each value only when asked for it. That laziness saves memory on huge data, but it is not a list."),

    Ex("Lambda functions", "warm",
       """A lambda is a small function with no name, written in one expression: `lambda x: x + 1`. Store these four lambdas in variables, without using `def`:

- `double` doubles a number
- `add` adds two numbers
- `is_long` gives `True` for a word longer than 5 letters
- `initial` gives the first letter of a name as a capital

```
>>> double(4), add(2, 3), is_long("banana"), initial("ada")
(8, 5, True, 'A')
```""",
       '''double = lambda x: x
add = None
is_long = None
initial = None
''',
       '''double = lambda x: x * 2
add = lambda a, b: a + b
is_long = lambda word: len(word) > 5
initial = lambda name: name[0].upper()
''',
       [("double and add", 'call("double", 4) == 8 and call("double", -1.5) == -3 and call("add", 2, 3) == 5'),
        ("is_long", 'call("is_long", "banana") is True and call("is_long", "apple") is False'),
        ("initial", 'call("initial", "ada") == "A" and call("initial", "Zed") == "Z"'),
        ("Four lambdas and no def", 'count("Lambda") >= 4 and not uses(r"\\bdef\\b")')],
       hints=["A lambda with two inputs: `lambda a, b: a + b`.",
              "The part after the colon is returned automatically: there is no `return`."],
       explain="Lambdas are handy where a short function is needed only once, such as a sort key. Anything longer than one expression is clearer as a `def`."),

    Ex("List comprehensions", "warm",
       """A list comprehension builds a list in one line: `[n * 2 for n in numbers if n > 0]`. Write each of these functions as a single return of a list comprehension, with no loops:

- `cubes(n)` returns the cubes of 1 to n: `cubes(3)` gives `[1, 8, 27]`
- `odd_cubes(n)` returns the cubes of only the odd numbers from 1 to n
- `shout_all(words)` returns every word in capitals with `!` on the end""",
       '''def cubes(n):
    pass


def odd_cubes(n):
    pass


def shout_all(words):
    pass
''',
       '''def cubes(n):
    return [i ** 3 for i in range(1, n + 1)]


def odd_cubes(n):
    return [i ** 3 for i in range(1, n + 1) if i % 2 == 1]


def shout_all(words):
    return [word.upper() + "!" for word in words]
''',
       [("cubes(4) gives [1, 8, 27, 64]", 'call("cubes", 4) == [1, 8, 27, 64] and call("cubes", 0) == []'),
        ("odd_cubes(6) gives [1, 27, 125]", 'call("odd_cubes", 6) == [1, 27, 125]'),
        ("shout_all([\"hi\", \"go\"]) gives ['HI!', 'GO!']", 'call("shout_all", ["hi", "go"]) == ["HI!", "GO!"] and call("shout_all", []) == []'),
        ("Three list comprehensions and no loops", 'count("ListComp") >= 3 and ' + NO_LOOPS)],
       hints=["`range(1, n + 1)` gives 1 to n.",
              "A filter goes at the end: `[... for i in range(1, n + 1) if i % 2 == 1]`."],
       explain="A comprehension says what the list contains rather than how to build it step by step, which is the functional way of thinking."),

    Ex("Folding with reduce", "core",
       """`reduce(f, items, start)` from `functools` folds a list into one value: it works out `f(start, first item)`, then f of that answer and the second item, and so on. Without loops, write:

- `product(numbers)` multiplies all the numbers together; the product of an empty list is 1
- `longest(words)` returns the longest word; if several tie, the first of them

```
>>> product([2, 3, 4]), longest(["fig", "banana", "kiwi"])
(24, 'banana')
```""",
       '''from functools import reduce


def product(numbers):
    pass


def longest(words):
    pass
''',
       '''from functools import reduce


def product(numbers):
    return reduce(lambda a, b: a * b, numbers, 1)


def longest(words):
    return reduce(lambda a, b: b if len(b) > len(a) else a, words)
''',
       [("product([2, 3, 4]) is 24, and an empty list gives 1", 'call("product", [2, 3, 4]) == 24 and call("product", []) == 1'),
        ("longest finds banana", 'call("longest", ["fig", "banana", "kiwi"]) == "banana"'),
        ("A tie gives the first of the longest words", 'call("longest", ["ab", "cd", "e"]) == "ab"'),
        ("Uses reduce, with no loops", 'uses(r"\\breduce\\s*\\(") and ' + NO_LOOPS)],
       hints=["`reduce(lambda a, b: a * b, numbers, 1)` starts from 1 and multiplies each number in.",
              "For `longest`, the lambda keeps the longer of the best so far and the next word."],
       wrong=['''from functools import reduce


def product(numbers):
    return reduce(lambda a, b: a * b, numbers, 1)


def longest(words):
    return reduce(lambda a, b: b if len(b) >= len(a) else a, words)
'''],
       explain="With `>=` a later word of the same length would replace the best so far, so the last of the longest would win instead of the first."),

    Ex("Functions as values", "core",
       """Functions are values: they can be passed in and handed back like numbers. Write two higher order functions:

- `apply_twice(f, x)` returns f applied to x, then applied again to the result
- `compose(f, g)` returns a new function that applies g first, then f, to whatever it is given

```
>>> apply_twice(lambda n: n + 3, 10)
16
>>> double_then_add_one = compose(lambda n: n + 1, lambda n: n * 2)
>>> double_then_add_one(5)
11
```""",
       '''def apply_twice(f, x):
    pass


def compose(f, g):
    pass
''',
       '''def apply_twice(f, x):
    return f(f(x))


def compose(f, g):
    return lambda x: f(g(x))
''',
       [("apply_twice adds 3 twice", 'call("apply_twice", lambda n: n + 3, 10) == 16'),
        ("apply_twice works with any function", 'call("apply_twice", lambda s: s + "!", "hi") == "hi!!" and call("apply_twice", abs, -7) == 7'),
        ("compose applies g first, then f", 'test("h = compose(lambda n: n + 1, lambda n: n * 2)\\nresult = (h(5), h(0))") == (11, 1)'),
        ("compose hands back a function that can be used again", 'test("size = compose(len, str.strip)\\nresult = (callable(size), size(\'  hi  \'), size(\'abc \'))") == (True, 2, 3)')],
       hints=["`apply_twice` is one line: call f, then call f on the answer.",
              "`compose` must return a function, not a value: `return lambda x: ...`."],
       wrong=['''def apply_twice(f, x):
    return f(f(x))


def compose(f, g):
    return lambda x: g(f(x))
'''],
       explain="Order matters: adding 1 and then doubling 5 gives 12, not 11. In maths, f after g is written f ∘ g, and g happens first."),

    Ex("Function factories", "core",
       """A function defined inside another function remembers the variables around it, even after the outer function has finished. This is a closure. Write two factories, functions that make and return new functions:

- `make_multiplier(n)` returns a function that multiplies its input by n
- `make_counter()` returns a function that gives 1 the first time it is called, then 2, then 3, and so on; every counter counts on its own

```
>>> triple = make_multiplier(3)
>>> triple(5)
15
```""",
       '''def make_multiplier(n):
    pass


def make_counter():
    count = 0
''',
       '''def make_multiplier(n):
    def multiply(x):
        return x * n
    return multiply


def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count
    return counter
''',
       [("A multiplier by 3 turns 5 into 15", 'test("triple = make_multiplier(3)\\nresult = (triple(5), triple(-2), make_multiplier(0)(9))") == (15, -6, 0)'),
        ("Different multipliers keep their own n", 'test("a = make_multiplier(2)\\nb = make_multiplier(10)\\nresult = (a(4), b(4), a(1))") == (8, 40, 2)'),
        ("A counter gives 1, 2, 3", 'test("c = make_counter()\\nresult = [c(), c(), c()]") == [1, 2, 3]'),
        ("Two counters count on their own", 'test("c = make_counter()\\nd = make_counter()\\nc()\\nc()\\nresult = (d(), c(), d())") == (1, 3, 2)')],
       hints=["Define a function inside, then `return` it without calling it: no brackets after its name.",
              "To change `count` from the inner function, declare it with `nonlocal count` first."],
       wrong=['''count = 0


def make_multiplier(n):
    def multiply(x):
        return x * n
    return multiply


def make_counter():
    def counter():
        global count
        count += 1
        return count
    return counter
'''],
       explain="A global variable would be shared by every counter. Each call of `make_counter` makes a fresh `count`, and only the counter made with it can see it."),

    Ex("Sorting with keys", "core",
       """`sorted(items, key=f)` sorts by the value f gives for each item. Python's sort is stable: items with equal keys stay in their original order. Without loops, write:

- `by_length(words)`: shortest first
- `by_last_letter(words)`: in alphabetical order of their last letters
- `by_score(players)`: players are `(name, score)` pairs; return the names, highest score first

```
>>> by_score([("Ann", 12), ("Bo", 30), ("Cy", 21)])
['Bo', 'Cy', 'Ann']
```""",
       '''def by_length(words):
    pass


def by_last_letter(words):
    pass


def by_score(players):
    pass
''',
       '''def by_length(words):
    return sorted(words, key=len)


def by_last_letter(words):
    return sorted(words, key=lambda word: word[-1])


def by_score(players):
    return [name for name, score in sorted(players, key=lambda p: p[1], reverse=True)]
''',
       [("by_length, with ties kept in order", 'call("by_length", ["kiwi", "fig", "banana", "plum"]) == ["fig", "kiwi", "plum", "banana"]'),
        ("by_last_letter", 'call("by_last_letter", ["ham", "egg", "tea"]) == ["tea", "egg", "ham"]'),
        ("by_score gives the names, highest score first", 'call("by_score", [("Ann", 12), ("Bo", 30), ("Cy", 21)]) == ["Bo", "Cy", "Ann"]'),
        ("Equal scores keep their order", 'call("by_score", [("Ann", 5), ("Bo", 9), ("Cy", 5)]) == ["Bo", "Ann", "Cy"]'),
        ("No loops", NO_LOOPS)],
       hints=["`key=len` sorts by length: pass the function itself, without brackets.",
              "`reverse=True` sorts high to low, and the sort stays stable."],
       wrong=['''def by_length(words):
    return sorted(words, key=len)


def by_last_letter(words):
    return sorted(words, key=lambda word: word[-1])


def by_score(players):
    return [name for name, score in sorted(players, key=lambda p: p[1])][::-1]
'''],
       explain="Sorting low to high and then reversing the list also reverses the order of equal scores. `reverse=True` keeps ties in their original order."),

    Ex("Build a pipeline", "challenge",
       """Write `pipeline(*functions)`, which returns one function that passes its input through each of the functions in turn, left to right. With no functions, the input comes out unchanged. The `*` collects any number of arguments into a tuple. Use no loops: `reduce` can do the passing along.

```
>>> clean = pipeline(str.strip, str.lower, lambda s: s.replace(" ", "_"))
>>> clean("  Hello World ")
'hello_world'
```""",
       '''from functools import reduce


def pipeline(*functions):
    pass
''',
       '''from functools import reduce


def pipeline(*functions):
    return lambda value: reduce(lambda result, f: f(result), functions, value)
''',
       [("Cleans up text", 'test("clean = pipeline(str.strip, str.lower, lambda s: s.replace(\' \', \'_\'))\\nresult = clean(\'  Hello World \')") == "hello_world"'),
        ("Runs left to right", 'test("result = pipeline(lambda n: n + 1, lambda n: n * 10)(4)") == 50'),
        ("One function, or none at all", 'test("result = (pipeline(abs)(-3), pipeline()(7))") == (3, 7)'),
        ("The pipeline can be used again", 'test("p = pipeline(lambda n: n * 2, str)\\nresult = (p(1), p(21))") == ("2", "42")'),
        ("No loops", NO_LOOPS)],
       hints=["Return a lambda that takes the value. Inside it, fold the functions over the value.",
              "`reduce(lambda result, f: f(result), functions, value)` starts from value and applies each function to the result so far."],
       wrong=['''from functools import reduce


def pipeline(*functions):
    return lambda value: reduce(lambda result, f: f(result), functions[::-1], value)
'''],
       explain="A pipeline is composition read left to right, like a production line. Data science libraries are built round this idea."),

    Ex("Map, filter and reduce from scratch", "challenge",
       """Write your own versions of the three great higher order functions using recursion, with no loops, no list comprehensions, and without the built in `map`, `filter` or `reduce`:

- `my_map(f, items)` returns a list of f applied to every item
- `my_filter(test, items)` returns a list of the items for which test gives `True`
- `my_reduce(f, items, start)` folds from the left: `my_reduce(f, [a, b], s)` is `f(f(s, a), b)`

Deal with the first item, then call the same function on the rest, `items[1:]`. An empty list is the base case.""",
       '''def my_map(f, items):
    if len(items) == 0:
        return []


def my_filter(test, items):
    if len(items) == 0:
        return []


def my_reduce(f, items, start):
    if len(items) == 0:
        return start
''',
       '''def my_map(f, items):
    if len(items) == 0:
        return []
    return [f(items[0])] + my_map(f, items[1:])


def my_filter(test, items):
    if len(items) == 0:
        return []
    rest = my_filter(test, items[1:])
    if test(items[0]):
        return [items[0]] + rest
    return rest


def my_reduce(f, items, start):
    if len(items) == 0:
        return start
    return my_reduce(f, items[1:], f(start, items[0]))
''',
       [("my_map doubles [1, 2, 3]", 'call("my_map", lambda x: x * 2, [1, 2, 3]) == [2, 4, 6] and call("my_map", len, []) == []'),
        ("my_filter keeps the numbers over 2", 'call("my_filter", lambda x: x > 2, [1, 5, 2, 8]) == [5, 8] and call("my_filter", bool, []) == []'),
        ("my_reduce adds up, and works left to right", 'call("my_reduce", lambda a, b: a + b, [1, 2, 3, 4], 0) == 10 and call("my_reduce", lambda a, b: a + b, ["a", "b", "c"], "") == "abc" and call("my_reduce", lambda a, b: a - b, [1, 2, 3], 10) == 4'),
        ("All three call themselves", recursive("my_map") + " and " + recursive("my_filter") + " and " + recursive("my_reduce")),
        ("No loops, comprehensions or built in versions", NO_LOOPS + ' and count("ListComp") == 0 and not uses(r"\\bmap\\s*\\(", r"\\bfilter\\s*\\(", r"\\breduce\\s*\\(")')],
       hints=["`my_map`: a list holding `f(items[0])`, joined to `my_map(f, items[1:])`.",
              "`my_reduce`: fold the first item into start, `f(start, items[0])`, and pass that as the new start."],
       wrong=['''def my_map(f, items):
    if len(items) == 0:
        return []
    return [f(items[0])] + my_map(f, items[1:])


def my_filter(test, items):
    if len(items) == 0:
        return []
    rest = my_filter(test, items[1:])
    if test(items[0]):
        return [items[0]] + rest
    return rest


def my_reduce(f, items, start):
    if len(items) == 0:
        return start
    return f(my_reduce(f, items[1:], start), items[0])
'''],
       explain="Folding from the right gives `cba` for the letters and the wrong answer for subtraction. Functional languages such as Haskell have both folds, foldl and foldr, because the order matters."),

    Ex("Memoize", "challenge",
       """Write `memoize(f)` for a function f of one argument. It returns a new function that keeps a dictionary of answers: given an argument it has seen before, it returns the stored answer instead of calling f again.

Writing `@memoize` on the line above a `def` replaces the function with its memoized version, and that turns this hopelessly slow Fibonacci function into a fast one:

```
@memoize
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```""",
       '''def memoize(f):
    memory = {}
''',
       '''def memoize(f):
    memory = {}

    def remembering(n):
        if n not in memory:
            memory[n] = f(n)
        return memory[n]
    return remembering
''',
       [("Gives the same answers as the function", 'test("square = memoize(lambda n: n * n)\\nresult = (square(4), square(4), square(5))") == (16, 16, 25)'),
        ("Calls the function only once for each argument", 'test("calls = []\\ndef slow_square(n):\\n    calls.append(n)\\n    return n * n\\nfast = memoize(slow_square)\\nresults = [fast(3), fast(3), fast(4), fast(3)]\\nresult = (results, calls)") == ([9, 9, 16, 9], [3, 4])'),
        ("Each memoized function has its own memory", 'test("a = memoize(lambda n: n + 1)\\nb = memoize(lambda n: n + 2)\\nresult = (a(1), b(1))") == (2, 3)'),
        ("Makes fib(80) fast", 'test("@memoize\\ndef fib(n):\\n    if n < 2:\\n        return n\\n    return fib(n - 1) + fib(n - 2)\\nresult = fib(80)") == 23416728348467685')],
       hints=["Define an inner function that checks `if n not in memory:` before calling f, then return the inner function.",
              "Make the dictionary inside `memoize`, so each memoized function gets its own."],
       wrong=['''memory = {}


def memoize(f):
    def remembering(n):
        if n not in memory:
            memory[n] = f(n)
        return memory[n]
    return remembering
'''],
       explain="Plain recursive `fib(80)` would make more than 10 to the power 16 calls. With a memory, each of the 81 answers from `fib(0)` to `fib(80)` is worked out just once. This is dynamic programming, and Python has it built in as `functools.cache`."),
]

TOPIC = PTopic(
    slug="functional-programming",
    title="Functional Programming",
    short="Lambdas, map, filter and reduce, comprehensions, higher order functions and closures.",
    icon="i-logic",
    blurb="Program with functions as values: lambdas, map, filter and reduce, list comprehensions, higher order functions, closures, pipelines and memoization.",
    skills=["Lambda functions", "map, filter and reduce", "List comprehensions",
            "Higher order functions and composition", "Closures and function factories",
            "Recursion instead of loops, and memoization"],
    revise=[("Functional programming", "/python/functional-programming/")],
    minutes=100,
    reminder="""
### Functions are values

```python
def shout(text):
    return text.upper() + "!"

say = shout                     # a function stored in a variable
print(say("hi"))

double = lambda x: x * 2        # a lambda: a small function with no name
print(double(21))
```

### map, filter, reduce and comprehensions

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]
print(list(map(lambda n: n * n, numbers)))          # change every item
print(list(filter(lambda n: n % 2 == 1, numbers)))  # keep some items
print(reduce(lambda a, b: a + b, numbers))          # fold into one value
print([n * n for n in numbers if n > 2])            # a list comprehension
```

!key Pure functions :: A pure function's answer depends only on its arguments, and it changes nothing outside itself. Pure functions are easy to test and safe to run in parallel.
""",
    exercises=EXERCISES,
)
