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

def calls(fn, inner):
    """A check that function fn calls function inner somewhere in its body."""
    return r'uses(r"def %s\b[^\n]*\n(?:[ \t][^\n]*\n)*?[ \t][^\n]*\b%s\s*\(")' % (fn, inner)


EXERCISES += [
    Ex("Is it prime?", "core",
       """Write a function `is_prime(n)` that returns `True` if n is a prime number and `False` if not. Numbers below 2 are not prime.

```
>>> is_prime(97), is_prime(91)
(True, False)
```""",
       '''def is_prime(n):
    pass
''',
       '''def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True
''',
       [("Primes give True", 'all(call("is_prime", n) is True for n in [2, 3, 5, 7, 11, 97])'),
        ("Composite numbers give False: 91 is 7 times 13", 'all(call("is_prime", n) is False for n in [4, 9, 15, 91, 100])'),
        ("0 and 1 are not prime", 'call("is_prime", 0) is False and call("is_prime", 1) is False'),
        ("Returns a value rather than printing", 'printed("is_prime", 7) == ""')],
       hints=["Return `False` as soon as you find a factor; only after checking them all can you return `True`.",
              "You only need to try factors d while `d * d <= n`."],
       wrong=['''def is_prime(n):
    for d in range(2, n):
        if n % d == 0:
            return False
        else:
            return True
'''],
       explain="Returning `True` inside the loop decides after testing just one factor, so 91 would be called prime. Wait until the loop has finished before saying yes."),

    Ex("HCF and LCM", "core",
       """Write `hcf(a, b)`, which returns the highest common factor of two positive whole numbers, using Euclid's algorithm. Then write `lcm(a, b)`, the lowest common multiple, which calls `hcf`: the LCM is a times b divided by their HCF. Do not use the `math` module.

```
>>> hcf(12, 18), lcm(4, 6)
(6, 12)
```""",
       '''def hcf(a, b):
    pass


def lcm(a, b):
    pass
''',
       '''def hcf(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a * b // hcf(a, b)
''',
       [("hcf(12, 18) is 6, and hcf(17, 5) is 1", 'call("hcf", 12, 18) == 6 and call("hcf", 17, 5) == 1'),
        ("lcm(4, 6) is 12, and lcm(21, 6) is 42", 'call("lcm", 4, 6) == 12 and call("lcm", 21, 6) == 42'),
        ("lcm(5, 7) is 35, and lcm(8, 8) is 8", 'call("lcm", 5, 7) == 35 and call("lcm", 8, 8) == 8'),
        ("lcm calls hcf, without the math module", calls("lcm", "hcf") + ' and not uses(r"\\bmath\\b")')],
       hints=["Euclid's algorithm: while b is not 0, replace a and b with b and `a % b`.",
              "`lcm` is one line: `return a * b // hcf(a, b)`."],
       wrong=['''def hcf(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a * b
'''],
       explain="Multiplying gives a common multiple, but not the lowest unless the numbers share no factor. Reusing `hcf` is the point: each function does one job well."),

    Ex("A box of characters", "core",
       """Write a procedure `print_box(width, height, char="#")` that prints a hollow rectangle: full rows at the top and bottom, and rows with the character only at each end in between. Width and height are at least 2.

```
>>> print_box(5, 3)
#####
#   #
#####
```""",
       '''def print_box(width, height, char="#"):
    pass
''',
       '''def print_box(width, height, char="#"):
    print(char * width)
    for row in range(height - 2):
        print(char + " " * (width - 2) + char)
    print(char * width)
''',
       [("print_box(5, 3) prints a 5 by 3 box", 'printed("print_box", 5, 3) == "#####\\n#   #\\n#####\\n"'),
        ("A different character: print_box(3, 4, \"*\")", 'printed("print_box", 3, 4, "*") == "***\\n* *\\n* *\\n***\\n"'),
        ("A 2 by 2 box has no middle rows", 'printed("print_box", 2, 2) == "##\\n##\\n"'),
        ("It is a procedure: it returns None", 'call("print_box", 4, 2) is None')],
       hints=["Print the top row, then `height - 2` middle rows, then the bottom row.",
              "A middle row is the character, `width - 2` spaces, then the character."],
       wrong=['''def print_box(width, height, char="#"):
    for row in range(height):
        print(char + " " * (width - 2) + char)
'''],
       explain="A procedure does a job, here printing, and returns nothing. The default parameter means `print_box(5, 3)` and `print_box(5, 3, \"#\")` do the same."),

    Ex("Range check with defaults", "core",
       """Write a function `in_range(n, low=0, high=100)` that returns `True` if n is between low and high, including both, and `False` if not. Called with just n it checks 0 to 100.

```
>>> in_range(50), in_range(101), in_range(5, 1, 10), in_range(5, high=4)
(True, False, True, False)
```""",
       '''def in_range(n, low=0, high=100):
    pass
''',
       '''def in_range(n, low=0, high=100):
    return low <= n <= high
''',
       [("With the defaults: 50 and 0 are in, 101 and `-1` are out", 'call("in_range", 50) is True and call("in_range", 0) is True and call("in_range", 101) is False and call("in_range", -1) is False'),
        ("in_range(5, 1, 10) is True, and in_range(10, 1, 10) includes the end", 'call("in_range", 5, 1, 10) is True and call("in_range", 10, 1, 10) is True'),
        ("A keyword argument: in_range(5, high=4) is False", 'test("result = in_range(5, high=4)") is False'),
        ("Has the parameters n, low and high", 'params("in_range") == ["n", "low", "high"]')],
       hints=["`low <= n <= high` is already True or False, so you can return it directly.",
              "Defaults go in the def line: `low=0, high=100`."],
       wrong=['''def in_range(n, low=0, high=100):
    return low < n < high
'''],
       explain="A range check usually includes its ends, so 100 out of 100 is valid. Keyword arguments let callers give only the values they want to change."),

    Ex("Clock times and minutes", "core",
       """Write two functions. `to_minutes(time)` takes a time as text, such as \"07:30\", and returns the minutes since midnight. `to_clock(minutes)` does the opposite, returning text with two digit hours and minutes, and wrapping past midnight.

```
>>> to_minutes("07:30"), to_clock(450), to_clock(1500)
(450, '07:30', '01:00')
```""",
       '''def to_minutes(time):
    pass


def to_clock(minutes):
    pass
''',
       '''def to_minutes(time):
    hours = int(time[:2])
    mins = int(time[3:])
    return hours * 60 + mins


def to_clock(minutes):
    minutes = minutes % 1440
    return f"{minutes // 60:02d}:{minutes % 60:02d}"
''',
       [("to_minutes: 07:30 is 450, 00:00 is 0, 23:59 is 1439", 'call("to_minutes", "07:30") == 450 and call("to_minutes", "00:00") == 0 and call("to_minutes", "23:59") == 1439'),
        ("to_clock: 450 is 07:30, and 5 is 00:05", 'call("to_clock", 450) == "07:30" and call("to_clock", 5) == "00:05"'),
        ("to_clock wraps past midnight: 1500 is 01:00", 'call("to_clock", 1500) == "01:00"'),
        ("They undo each other", 'all(call("to_minutes", call("to_clock", m)) == m for m in [0, 61, 720, 1439])')],
       hints=["The hours are the first two characters and the minutes the last two: slice, then `int()`.",
              "In `to_clock`, wrap with `% 1440` first, then `//` and `%` by 60. `{n:02d}` keeps two digits."],
       wrong=['''def to_minutes(time):
    hours = int(time[:2])
    mins = int(time[3:])
    return hours * 60 + mins


def to_clock(minutes):
    return f"{minutes // 60}:{minutes % 60}"
'''],
       explain="Converting to a single unit makes time arithmetic easy, and a pair of functions that undo each other can be tested by doing one then the other."),

    Ex("Roman numerals", "stretch",
       """Write `to_roman(n)`, which returns the Roman numeral for a whole number from 1 to 3999 as text. Use the values M 1000, CM 900, D 500, CD 400, C 100, XC 90, L 50, XL 40, X 10, IX 9, V 5, IV 4 and I 1: repeatedly take the largest value that still fits.

```
>>> to_roman(1994)
'MCMXCIV'
```""",
       '''def to_roman(n):
    values = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
              (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
''',
       '''def to_roman(n):
    values = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
              (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    roman = ""
    for value, letters in values:
        while n >= value:
            roman += letters
            n -= value
    return roman
''',
       [("Simple numbers: 3 is III, 8 is VIII, 2024 is MMXXIV", 'call("to_roman", 3) == "III" and call("to_roman", 8) == "VIII" and call("to_roman", 2024) == "MMXXIV"'),
        ("The subtractions: 4, 9, 40, 90, 400 and 900", '[call("to_roman", n) for n in [4, 9, 40, 90, 400, 900]] == ["IV", "IX", "XL", "XC", "CD", "CM"]'),
        ("1994 is MCMXCIV", 'call("to_roman", 1994) == "MCMXCIV"'),
        ("The ends of the range: 1 is I and 3999 is MMMCMXCIX", 'call("to_roman", 1) == "I" and call("to_roman", 3999) == "MMMCMXCIX"')],
       hints=["Go through the list of values in order. For each one, add its letters while n is at least that big, taking the value off n each time.",
              "Including the pairs such as 900 and 4 in the list means no special cases are needed."],
       wrong=['''def to_roman(n):
    values = [(1000, "M"), (500, "D"), (100, "C"), (50, "L"), (10, "X"), (5, "V"), (1, "I")]
    roman = ""
    for value, letters in values:
        while n >= value:
            roman += letters
            n -= value
    return roman
'''],
       explain="Without the subtractive pairs, 4 comes out as IIII. Putting 900, 400, 90, 40, 9 and 4 in the table turns the special cases into ordinary data, a greedy algorithm like giving change."),

    Ex("The Luhn check", "stretch",
       """Card numbers end with a check digit chosen by the Luhn algorithm. Starting from the rightmost digit, double every second digit, so the 2nd, 4th and so on from the right. If doubling gives more than 9, take 9 off. Add up all the digits: the number is valid if the total is a multiple of 10.

Write `luhn_valid(number)`, where number is a string of digits, returning `True` or `False`.

```
>>> luhn_valid("79927398713"), luhn_valid("79927398710")
(True, False)
```""",
       '''def luhn_valid(number):
    pass
''',
       '''def luhn_valid(number):
    total = 0
    for position, char in enumerate(number[::-1]):
        digit = int(char)
        if position % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total % 10 == 0
''',
       [("79927398713 is valid, 79927398710 is not", 'call("luhn_valid", "79927398713") is True and call("luhn_valid", "79927398710") is False'),
        ("Test card numbers: 4539148803436467 and 4111111111111111 are valid", 'call("luhn_valid", "4539148803436467") is True and call("luhn_valid", "4111111111111111") is True'),
        ("1234567812345678 is not valid", 'call("luhn_valid", "1234567812345678") is False'),
        ("Doubling starts at the second digit from the right: 18 is valid, 81 is not", 'call("luhn_valid", "18") is True and call("luhn_valid", "81") is False')],
       hints=["Work from the right: `number[::-1]` reverses it, and `enumerate` gives each digit's position.",
              "Positions 1, 3, 5 and so on in the reversed number are the ones to double."],
       wrong=['''def luhn_valid(number):
    total = 0
    for position, char in enumerate(number):
        digit = int(char)
        if position % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total % 10 == 0
'''],
       explain="Counting from the left only works for numbers of even length. The Luhn check catches every single mistyped digit and most swaps of two neighbouring digits."),

    Ex("Binary both ways", "stretch",
       """Write `to_binary(n)`, which returns the binary digits of a whole number n as text, and `from_binary(bits)`, which turns binary text back into a number. Do not use `bin()`, `int(..., 2)` or format codes. Both must raise a `ValueError` for bad input: a negative n, or bits that are empty or contain anything other than 0 and 1.

```
>>> to_binary(5), from_binary("101")
('101', 5)
```""",
       '''def to_binary(n):
    pass


def from_binary(bits):
    pass
''',
       '''def to_binary(n):
    if n < 0:
        raise ValueError("n must not be negative")
    if n == 0:
        return "0"
    bits = ""
    while n > 0:
        bits = str(n % 2) + bits
        n = n // 2
    return bits


def from_binary(bits):
    if bits == "":
        raise ValueError("no bits")
    value = 0
    for bit in bits:
        if bit not in "01":
            raise ValueError("not a binary digit: " + bit)
        value = value * 2 + int(bit)
    return value
''',
       [("to_binary: 5 is 101, 255 is 11111111, 0 is 0", 'call("to_binary", 5) == "101" and call("to_binary", 255) == "11111111" and call("to_binary", 0) == "0"'),
        ("from_binary: 101 is 5, 0 is 0, 10000000 is 128", 'call("from_binary", "101") == 5 and call("from_binary", "0") == 0 and call("from_binary", "10000000") == 128'),
        ("Bad input raises ValueError", 'test("bad = 0\\nfor arg in [\'102\', \'\', \'1a\']:\\n    try:\\n        from_binary(arg)\\n    except ValueError:\\n        bad += 1\\ntry:\\n    to_binary(-3)\\nexcept ValueError:\\n    bad += 1\\nresult = bad") == 4'),
        ("Does the conversions itself", 'not uses(r"\\bbin\\s*\\(", r",\\s*2\\s*\\)", r":0?\\d*b\\}", r"\\bformat\\s*\\(")')],
       hints=["To binary: `n % 2` is the last bit and `n // 2` drops it. Build the text from the right.",
              "From binary: for each bit, `value = value * 2 + int(bit)`. `raise ValueError(\"message\")` reports bad input."],
       wrong=['''def to_binary(n):
    bits = ""
    while n > 0:
        bits = str(n % 2) + bits
        n = n // 2
    return bits


def from_binary(bits):
    value = 0
    for bit in bits:
        value = value * 2 + int(bit)
    return value
'''],
       explain="Without validation, `from_binary(\"102\")` quietly returns 10, a wrong answer that looks right. Raising an error at once is far safer than carrying on with bad data."),

    Ex("Next date, by decomposition", "stretch",
       """Break the problem into three functions:

- `is_leap(year)` returns `True` for a leap year: divisible by 4, except years divisible by 100 that are not divisible by 400
- `days_in_month(month, year)` returns how many days the month has
- `next_date(day, month, year)` returns the next day's date as a tuple, using `days_in_month`

```
>>> next_date(28, 2, 2024), next_date(31, 12, 1999)
((29, 2, 2024), (1, 1, 2000))
```""",
       '''def is_leap(year):
    pass


def days_in_month(month, year):
    pass


def next_date(day, month, year):
    pass
''',
       '''def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def days_in_month(month, year):
    if month == 2:
        if is_leap(year):
            return 29
        return 28
    if month in [4, 6, 9, 11]:
        return 30
    return 31


def next_date(day, month, year):
    if day < days_in_month(month, year):
        return (day + 1, month, year)
    if month < 12:
        return (1, month + 1, year)
    return (1, 1, year + 1)
''',
       [("is_leap: 2024 and 2000 are leap years, 2023 and 1900 are not", 'call("is_leap", 2024) is True and call("is_leap", 2000) is True and call("is_leap", 2023) is False and call("is_leap", 1900) is False'),
        ("days_in_month: February has 29 days in 2024 and 28 in 2023; April has 30", 'call("days_in_month", 2, 2024) == 29 and call("days_in_month", 2, 2023) == 28 and call("days_in_month", 4, 2025) == 30 and call("days_in_month", 12, 2025) == 31'),
        ("next_date across the end of a month and of February", 'call("next_date", 30, 4, 2025) == (1, 5, 2025) and call("next_date", 28, 2, 2024) == (29, 2, 2024) and call("next_date", 28, 2, 2023) == (1, 3, 2023)'),
        ("next_date across New Year, and an ordinary day", 'call("next_date", 31, 12, 1999) == (1, 1, 2000) and call("next_date", 15, 6, 2025) == (16, 6, 2025)'),
        ("next_date uses days_in_month, which uses is_leap", calls("next_date", "days_in_month") + " and " + calls("days_in_month", "is_leap"))],
       hints=["Write and test `is_leap` first, then `days_in_month`, then `next_date`.",
              "In `next_date`: if the day is before the end of the month, add 1; otherwise go to day 1 of the next month, or of January next year."],
       wrong=['''def is_leap(year):
    return year % 4 == 0


def days_in_month(month, year):
    if month == 2:
        if is_leap(year):
            return 29
        return 28
    if month in [4, 6, 9, 11]:
        return 30
    return 31


def next_date(day, month, year):
    if day < days_in_month(month, year):
        return (day + 1, month, year)
    if month < 12:
        return (1, month + 1, year)
    return (1, 1, year + 1)
'''],
       explain="Each function is small enough to test on its own, so a mistake such as the simple leap year rule shows up in `is_leap` rather than somewhere deep inside `next_date`."),

    Ex("Word wrap", "stretch",
       """Write `word_wrap(text, width)`, which splits text into lines no longer than width characters, breaking only at spaces, and returns the lines as a list. Fit as many words as possible on each line before starting the next. A word longer than width goes on a line of its own.

```
>>> word_wrap("the quick brown fox jumps over the lazy dog", 10)
['the quick', 'brown fox', 'jumps over', 'the lazy', 'dog']
```""",
       '''def word_wrap(text, width):
    lines = []
    line = ""
''',
       '''def word_wrap(text, width):
    lines = []
    line = ""
    for word in text.split():
        if line == "":
            line = word
        elif len(line) + 1 + len(word) <= width:
            line += " " + word
        else:
            lines.append(line)
            line = word
    if line != "":
        lines.append(line)
    return lines
''',
       [("The quick brown fox at width 10", 'call("word_wrap", "the quick brown fox jumps over the lazy dog", 10) == ["the quick", "brown fox", "jumps over", "the lazy", "dog"]'),
        ("A line can be exactly width long", 'call("word_wrap", "ab cd ef", 5) == ["ab cd", "ef"]'),
        ("Long words get a line of their own", 'call("word_wrap", "a bb ccc dddd", 3) == ["a", "bb", "ccc", "dddd"]'),
        ("Everything fits on one line, and no text gives no lines", 'call("word_wrap", "hello there", 100) == ["hello there"] and call("word_wrap", "", 10) == []')],
       hints=["Build the current line word by word. A word fits if the line's length, plus 1 for the space, plus the word's length is at most width.",
              "When a word does not fit, store the line and start a new one with that word. Do not forget the last line."],
       wrong=['''def word_wrap(text, width):
    lines = []
    line = ""
    for word in text.split():
        if len(line) + len(word) <= width:
            line += word + " "
        else:
            lines.append(line)
            line = word + " "
    lines.append(line)
    return lines
'''],
       explain="Forgetting to count the space, or leaving a trailing space on each line, are the classic slips here. Text editors and e books run this greedy algorithm every time a window is resized."),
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

def show_line(width, symbol="="):    # a procedure, with a default parameter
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
