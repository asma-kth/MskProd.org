"""Practice 6: functions and procedures."""
from . import Ex, PTopic

EXERCISES = [
    Ex("Area of a circle", "warm",
       """Write a function `circle_area(radius)` that returns the area of a circle, pi times the radius squared, rounded to 2 decimal places. It should return the value, not print it.

```
>>> circle_area(1)
3.14
>>> circle_area(2.5)
19.63
```""",
       '''import math


def circle_area(radius):
    """Return the area of a circle of this radius, to 2 decimal places."""
    pass
''',
       '''import math


def circle_area(radius):
    """Return the area of a circle of this radius, to 2 decimal places."""
    return round(math.pi * radius ** 2, 2)
''',
       [("circle_area(1) returns 3.14", 'call("circle_area", 1) == 3.14'),
        ("circle_area(2.5) returns 19.63", 'call("circle_area", 2.5) == 19.63'),
        ("circle_area(0) returns 0", 'call("circle_area", 0) == 0'),
        ("Returns the area instead of printing it", 'printed("circle_area", 3) == ""')],
       hints=["`math.pi` is pi, and `radius ** 2` is the radius squared.",
              "Replace `pass` with `return round(..., 2)`."],
       explain="A function that returns its answer can be used anywhere: in a sum, in an `if`, or inside another function. One that only prints cannot."),

    Ex("Is it even?", "warm",
       """Write a function `is_even(n)` that returns `True` if n is even and `False` if it is odd.

```
>>> is_even(4)
True
>>> is_even(7)
False
```""",
       '''def is_even(n):
    pass
''',
       '''def is_even(n):
    return n % 2 == 0
''',
       [("is_even(4) is True", 'call("is_even", 4) is True'),
        ("is_even(7) is False", 'call("is_even", 7) is False'),
        ("`is_even(0)` is True and `is_even(-3)` is False", 'call("is_even", 0) is True and call("is_even", -3) is False')],
       hints=["`n % 2 == 0` is already True or False, so you can return it directly."],
       explain="`if n % 2 == 0: return True else: return False` works too, but returning the comparison itself says the same thing in one line."),

    Ex("A greeting procedure", "warm",
       """A procedure is a subroutine that does a job but returns nothing. Write a procedure `greet(name, times)` that prints `Hello, NAME!` the given number of times, one per line.

```
>>> greet("Sam", 2)
Hello, Sam!
Hello, Sam!
```""",
       '''def greet(name, times):
    pass
''',
       '''def greet(name, times):
    for _ in range(times):
        print(f"Hello, {name}!")
''',
       [("greet(\"Sam\", 2) prints Hello, Sam! twice", 'printed("greet", "Sam", 2) == "Hello, Sam!\\nHello, Sam!\\n"'),
        ("greet(\"Ada\", 3) prints three lines", 'lines(printed("greet", "Ada", 3)) == ["Hello, Ada!"] * 3'),
        ("greet(\"Al\", 0) prints nothing", 'printed("greet", "Al", 0) == ""'),
        ("Returns nothing, like any procedure", 'call("greet", "Sam", 1) is None')],
       hints=["A `for` loop over `range(times)` repeats the print the right number of times.",
              "An f string such as `f\"Hello, {name}!\"` puts the name inside the text."],
       explain="In Python both kinds of subroutine are written with `def`. A procedure just never uses `return` with a value, so calling it gives `None`."),

    Ex("Biggest of three", "core",
       """Write a function `biggest(a, b, c)` that returns the largest of its three numbers, using `if` statements, without `max()`.

```
>>> biggest(3, 9, 4)
9
```""",
       '''def biggest(a, b, c):
    pass
''',
       '''def biggest(a, b, c):
    best = a
    if b > best:
        best = b
    if c > best:
        best = c
    return best
''',
       [("biggest(3, 9, 4) is 9", 'call("biggest", 3, 9, 4) == 9'),
        ("Works when the biggest is first or last", 'call("biggest", 10, 2, 5) == 10 and call("biggest", 1, 2, 3) == 3'),
        ("Works with equal values and negatives", 'call("biggest", 7, 7, 2) == 7 and call("biggest", -5, -2, -9) == -2'),
        ("Does not use max()", 'not uses(r"\\bmax\\s*\\(")')],
       hints=["Keep a best so far: start with `a`, then compare it with `b`, then with `c`."],
       explain="Two separate `if` statements, not `elif`, because both comparisons have to be made."),

    Ex("VAT with a default", "core",
       """Write a function `with_vat(price, rate=20)` that returns the price with VAT added, rounded to 2 decimal places. The rate is a percentage, and when it is not given it should be 20.

```
>>> with_vat(100)
120.0
>>> with_vat(100, 5)
105.0
```""",
       '''def with_vat(price, rate):
    pass
''',
       '''def with_vat(price, rate=20):
    return round(price * (1 + rate / 100), 2)
''',
       [("with_vat(100) uses the default of 20 per cent", 'call("with_vat", 100) == 120'),
        ("with_vat(100, 5) uses 5 per cent", 'call("with_vat", 100, 5) == 105'),
        ("with_vat(9.99) is 11.99", 'call("with_vat", 9.99) == 11.99'),
        ("with_vat(50, 0) adds nothing", 'call("with_vat", 50, 0) == 50')],
       hints=["A default value goes in the parameter list: `def with_vat(price, rate=20):`."],
       explain="A default parameter makes the common case short to write, while still letting the caller choose."),

    Ex("Count without count", "core",
       """Write a function `count_item(items, target)` that returns how many times target appears in the list items, using a loop, without the `.count()` method.

```
>>> count_item([1, 3, 1, 2, 1], 1)
3
```""",
       '''def count_item(items, target):
    pass
''',
       '''def count_item(items, target):
    total = 0
    for item in items:
        if item == target:
            total += 1
    return total
''',
       [("Counts three 1s", 'call("count_item", [1, 3, 1, 2, 1], 1) == 3'),
        ("Counts words in a list", 'call("count_item", ["a", "b", "a"], "a") == 2'),
        ("Returns 0 when it is missing, or for an empty list", 'call("count_item", [1, 2], 9) == 0 and call("count_item", [], 1) == 0'),
        ("Does not use .count()", 'not uses(r"\\.count\\s*\\(")')],
       hints=["Start a counter at 0 and add 1 each time an item equals the target. Return the counter after the loop."],
       explain="Putting `return` after the loop, not inside it, means every item is looked at before the answer is given."),

    Ex("Strong password", "core",
       """Write a function `is_strong(password)` that returns `True` only if the password has at least 8 characters, at least one digit and at least one capital letter.

```
>>> is_strong("Secret123")
True
>>> is_strong("secret123")
False
```""",
       '''def is_strong(password):
    pass
''',
       '''def is_strong(password):
    has_digit = False
    has_capital = False
    for ch in password:
        if ch.isdigit():
            has_digit = True
        if ch.isupper():
            has_capital = True
    return len(password) >= 8 and has_digit and has_capital
''',
       [("Secret123 is strong", 'call("is_strong", "Secret123") is True'),
        ("secret123 has no capital", 'call("is_strong", "secret123") is False'),
        ("SecretPass has no digit", 'call("is_strong", "SecretPass") is False'),
        ("Sec12 is too short", 'call("is_strong", "Sec12") is False'),
        ("Exactly 8 characters is long enough", 'call("is_strong", "Abcdefg1") is True')],
       hints=["`ch.isdigit()` and `ch.isupper()` test a single character.",
              "Use two flags that start False and become True when you find what you are looking for."],
       explain="Flags are Boolean variables that remember whether something has been seen. The final `return` combines all three rules."),

    Ex("Bonus marks, changed in place", "challenge",
       """Write a procedure `add_bonus(scores, bonus)` that adds bonus to every score in the list, changing the list itself. It returns nothing.

```
>>> marks = [10, 20]
>>> add_bonus(marks, 5)
>>> marks
[15, 25]
```""",
       '''def add_bonus(scores, bonus):
    pass
''',
       '''def add_bonus(scores, bonus):
    for i in range(len(scores)):
        scores[i] = scores[i] + bonus
''',
       [("Changes [10, 20] to [15, 25]", 'after("add_bonus", [10, 20], 5)[0] == [15, 25]'),
        ("Works for a longer list", 'after("add_bonus", [1, 2, 3, 4], 10)[0] == [11, 12, 13, 14]'),
        ("Returns None", 'call("add_bonus", [1], 1) is None'),
        ("Changes the list the caller passed in", 'test("m = [1, 2]\\nadd_bonus(m, 3)\\nresult = m") == [4, 5]')],
       hints=["Loop over the positions with `range(len(scores))`, so you can assign back into `scores[i]`.",
              "`for s in scores: s = s + bonus` does not work: it only changes the loop variable."],
       wrong=['''def add_bonus(scores, bonus):
    for s in scores:
        s = s + bonus
''', '''def add_bonus(scores, bonus):
    return [s + bonus for s in scores]
'''],
       explain="A list is passed by reference: the function receives the same list object, so changing `scores[i]` changes the caller's list. Rebinding a name inside the function changes nothing outside."),

    Ex("Several results at once", "challenge",
       """Write a function `stats(numbers)` that returns three values together: the smallest number, the largest, and the mean rounded to 2 decimal places, in that order. Do it in one pass with a loop, without `min()`, `max()` or `sum()`.

```
>>> stats([3, 1, 2])
(1, 3, 2.0)
```""",
       '''def stats(numbers):
    pass
''',
       '''def stats(numbers):
    low = high = numbers[0]
    total = 0
    for n in numbers:
        if n < low:
            low = n
        if n > high:
            high = n
        total += n
    return low, high, round(total / len(numbers), 2)
''',
       [("stats([3, 1, 2]) returns (1, 3, 2.0)", 'call("stats", [3, 1, 2]) == (1, 3, 2.0)'),
        ("Works with negative numbers", 'call("stats", [-4, 10, 1]) == (-4, 10, 2.33)'),
        ("Works with one number", 'call("stats", [7]) == (7, 7, 7.0)'),
        ("Does not use min(), max() or sum()", 'not uses(r"\\bmin\\s*\\(", r"\\bmax\\s*\\(", r"\\bsum\\s*\\(")')],
       hints=["Start both the smallest and the largest at the first number, then update them as you loop.",
              "`return low, high, mean` returns a tuple of three values."],
       explain="Returning a tuple lets one function hand back several results, which the caller can unpack: `low, high, mean = stats(data)`."),

    Ex("Caesar cipher", "challenge",
       """Write a function `encrypt(text, shift)` that shifts every letter of text along the alphabet by shift places, wrapping round, keeping capitals as capitals and leaving everything that is not a letter alone. Then write `decrypt(text, shift)`, which undoes it, by calling `encrypt`.

```
>>> encrypt("Hello, World!", 3)
'Khoor, Zruog!'
>>> decrypt("Khoor, Zruog!", 3)
'Hello, World!'
```""",
       '''def encrypt(text, shift):
    pass


def decrypt(text, shift):
    pass
''',
       '''def encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isupper():
            result += chr((ord(ch) - ord("A") + shift) % 26 + ord("A"))
        elif ch.islower():
            result += chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))
        else:
            result += ch
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)
''',
       [("encrypt(\"Hello, World!\", 3) is Khoor, Zruog!", 'call("encrypt", "Hello, World!", 3) == "Khoor, Zruog!"'),
        ("Wraps round: xyz shifted by 3 is abc", 'call("encrypt", "xyz", 3) == "abc"'),
        ("decrypt undoes encrypt", 'call("decrypt", "Khoor, Zruog!", 3) == "Hello, World!"'),
        ("decrypt calls encrypt", 'uses(r"def decrypt\\b[^\\n]*\\n(?:[ \\t][^\\n]*\\n)*?[ \\t][^\\n]*\\bencrypt\\s*\\(")'),
        ("A shift of 26 changes nothing", 'call("encrypt", "Python 3", 26) == "Python 3"')],
       wrong=['''def decrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isupper():
            result += chr((ord(ch) - ord("A") - shift) % 26 + ord("A"))
        elif ch.islower():
            result += chr((ord(ch) - ord("a") - shift) % 26 + ord("a"))
        else:
            result += ch
    return result


def encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isupper():
            result += chr((ord(ch) - ord("A") + shift) % 26 + ord("A"))
        elif ch.islower():
            result += chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))
        else:
            result += ch
    return result
'''],
       hints=["Deal with capitals and small letters separately: they start at `ord(\"A\")` and `ord(\"a\")`.",
              "Decrypting with shift 3 is the same as encrypting with shift minus 3, and `%` copes with negative numbers."],
       explain="Reusing `encrypt` inside `decrypt` means the shifting logic lives in one place: fix it once and both are fixed."),
]

TOPIC = PTopic(
    slug="functions-and-procedures",
    title="Functions and Procedures",
    short="Parameters, return values, defaults, procedures and passing by reference.",
    icon="i-code",
    blurb="Write your own subroutines: functions that return values, procedures that do a job, parameters with defaults, several return values at once, and what happens when a list is passed in.",
    skills=["Defining functions with `def`, parameters and `return`", "Procedures, which return nothing",
            "Default parameter values", "Returning several values as a tuple",
            "Lists passed by reference and changed in place", "Calling one function from another"],
    revise=[("Functions", "/python/functions/"), ("Subprograms and parameters", "/python/subprograms-and-parameters/")],
    minutes=90,
    reminder="""
### Functions return a value, procedures do a job

```python
def square(n):                   # a function: gives back a value
    return n * n

def show_line(width, symbol="-"):    # a procedure, with a default parameter
    print(symbol * width)

print(square(7) + 1)             # the value can be used in a sum
show_line(5)
show_line(5, "*")
print(show_line(1))              # a procedure gives back None
```

### Several results, and lists passed in

```python
def min_max(values):
    return min(values), max(values)      # a tuple of two values

low, high = min_max([4, 9, 2])
print(low, high)

def double_all(values):
    for i in range(len(values)):
        values[i] *= 2                   # changes the caller's list

data = [1, 2, 3]
double_all(data)
print(data)
```

| Word | Meaning |
| parameter | the name in the `def` line that receives a value |
| argument | the value passed in when the function is called |
| local variable | made inside a function, gone when it returns |
| global variable | made outside every function; avoid changing it inside one |
""",
    exercises=EXERCISES,
)
