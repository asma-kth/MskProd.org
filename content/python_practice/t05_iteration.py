"""Practice 5: iteration with for and while loops."""
from . import Ex, PTopic

EXERCISES = [
    Ex("Times table", "warm",
       """Write a program that asks for a number and prints its times table from 1 to 12, laid out exactly like this.

```
Number: 7
1 x 7 = 7
2 x 7 = 14
...
12 x 7 = 84
```""",
       '''number = int(input("Number: "))
# range(1, 13) counts 1, 2, ... 12
''',
       '''number = int(input("Number: "))
for i in range(1, 13):
    print(i, "x", number, "=", i * number)
''',
       [("Starts with 1 x 7 = 7", 'lines(run(["7"]))[0] == "1 x 7 = 7"'),
        ("Ends with 12 x 7 = 84", 'lines(run(["7"]))[-1] == "12 x 7 = 84"'),
        ("Prints exactly 12 lines", 'len(lines(run(["3"]))) == 12'),
        ("Works for 9: the fifth line is 5 x 9 = 45", 'lines(run(["9"]))[4] == "5 x 9 = 45"')],
       hints=["`for i in range(1, 13):` runs 12 times, with `i` going from 1 to 12. The end number is never included.",
              "`print(i, \"x\", number, \"=\", i * number)` puts a space between each part."],
       explain="A `for` loop over a `range` is the way to repeat something a known number of times."),

    Ex("Countdown", "warm",
       """Write a program that asks for a starting number and counts down to 1, one number per line, then prints `Lift off!`.

```
Start: 3
3
2
1
Lift off!
```""",
       '''start = int(input("Start: "))
''',
       '''start = int(input("Start: "))
for n in range(start, 0, -1):
    print(n)
print("Lift off!")
''',
       [("Counts down from 3", 'lines(run(["3"])) == ["3", "2", "1", "Lift off!"]'),
        ("Counts down from 1", 'lines(run(["1"])) == ["1", "Lift off!"]'),
        ("Counts down from 10 in 11 lines", 'len(lines(run(["10"]))) == 11')],
       hints=["`range(start, 0, -1)` counts down from start, stopping before 0.",
              "Put the final print after the loop, not inside it, so it only happens once."],
       explain="The third number in `range` is the step. A negative step counts down."),

    Ex("Add until zero", "warm",
       """Write a program that keeps asking for numbers until the user types 0, then prints the total of all the numbers.

```
4
10
-2
0
12
```""",
       '''total = 0
number = int(input())
# keep going while the number is not 0
''',
       '''total = 0
number = int(input())
while number != 0:
    total = total + number
    number = int(input())
print(total)
''',
       [("4, 10, `-2` then 0 totals 12", 'nums(run(["4", "10", "-2", "0"]))[-1] == 12'),
        ("Typing 0 straight away totals 0", 'nums(run(["0"]))[-1] == 0'),
        ("Works for a long run of numbers", 'nums(run(["1"] * 20 + ["0"]))[-1] == 20')],
       hints=["A `while` loop repeats as long as its test is True: `while number != 0:`.",
              "Ask for the next number at the end of the loop body, so the test checks it before it is added."],
       explain="When you do not know how many times to repeat, use `while`. The value that ends it, here 0, is called a sentinel."),

    Ex("FizzBuzz", "core",
       """Write a program that asks for n and prints the numbers from 1 to n, one per line, except that multiples of 3 print `Fizz`, multiples of 5 print `Buzz`, and multiples of both print `FizzBuzz`.

```
n: 15
1
2
Fizz
4
Buzz
...
14
FizzBuzz
```""",
       '''n = int(input("n: "))
''',
       '''n = int(input("n: "))
for i in range(1, n + 1):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
''',
       [("The first 5 lines are 1, 2, Fizz, 4, Buzz", 'lines(run(["5"])) == ["1", "2", "Fizz", "4", "Buzz"]'),
        ("15 is FizzBuzz", 'lines(run(["15"]))[-1] == "FizzBuzz"'),
        ("All 15 lines are right", 'lines(run(["15"])) == ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"]')],
       hints=["Test for multiples of both 3 and 5 first. Otherwise 15 would print just Fizz.",
              "A multiple of both 3 and 5 is a multiple of 15: `i % 15 == 0`."],
       wrong=['''n = int(input("n: "))
for i in range(1, n + 1):
    if i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    elif i % 15 == 0:
        print("FizzBuzz")
    else:
        print(i)
'''],
       explain="A famous interview question, because the order of the tests matters: the most specific test has to come first."),

    Ex("Three tries", "core",
       """The password is `python`. Write a program that gives the user up to three tries. After each wrong try it prints `Wrong password`. A right try prints `Welcome` and stops asking. After three wrong tries it prints `Locked out`.

```
Password: snake
Wrong password
Password: python
Welcome
```""",
       '''tries = 0
''',
       '''tries = 0
while tries < 3:
    guess = input("Password: ")
    if guess == "python":
        print("Welcome")
        break
    print("Wrong password")
    tries = tries + 1
if tries == 3:
    print("Locked out")
''',
       [("Right first time prints Welcome", 'lines(run(["python"])) == ["Welcome"]'),
        ("Right on the third try", 'lines(run(["a", "b", "python"])) == ["Wrong password", "Wrong password", "Welcome"]'),
        ("Three wrong tries locks the user out", 'lines(run(["a", "b", "c"])) == ["Wrong password", "Wrong password", "Wrong password", "Locked out"]'),
        ("Does not ask a fourth time", 'lines(run(["a", "b", "c", "python"]))[-1] == "Locked out"')],
       hints=["Count the tries, and loop `while tries < 3`.",
              "`break` leaves the loop at once, which is what a right password should do."],
       explain="A loop with a counter and a `break` is the usual shape for limited attempts. The test after the loop tells which way it ended."),

    Ex("Longest word", "core",
       """Write a program that asks for a sentence and prints its longest word. If two words are equally long, print the first. Do it with a loop, without `max()`.

```
Sentence: the quick brown fox
quick
```""",
       '''words = input("Sentence: ").split()
longest = words[0]
''',
       '''words = input("Sentence: ").split()
longest = words[0]
for word in words:
    if len(word) > len(longest):
        longest = word
print(longest)
''',
       [("the quick brown fox gives quick, the first of the longest", 'lines(run(["the quick brown fox"]))[-1] == "quick"'),
        ("I love programming gives programming", 'lines(run(["I love programming"]))[-1] == "programming"'),
        ("A single word gives itself", 'lines(run(["hello"]))[-1] == "hello"'),
        ("Uses a loop instead of max()", 'not uses(r"\\bmax\\s*\\(") and count("For") + count("While") >= 1')],
       hints=["Start by assuming the first word is the longest, then look at each word in turn.",
              "Use `>` rather than `>=`, so a word only replaces the champion if it is strictly longer."],
       explain="Keeping a best so far and comparing each new item with it is how `max()` itself works."),

    Ex("Digit sum of any number", "core",
       """Write a program that asks for a whole number of any length and prints the sum of its digits, using a `while` loop with `%` and `//`, not text.

```
Number: 2024
8
```""",
       '''number = int(input("Number: "))
total = 0
''',
       '''number = int(input("Number: "))
total = 0
while number > 0:
    total = total + number % 10
    number = number // 10
print(total)
''',
       [("2024 has a digit sum of 8", 'nums(run(["2024"]))[-1] == 8'),
        ("123456789 has a digit sum of 45", 'nums(run(["123456789"]))[-1] == 45'),
        ("0 has a digit sum of 0", 'nums(run(["0"]))[-1] == 0'),
        ("Uses a while loop and no text", 'count("While") >= 1 and not uses(r"\\bstr\\s*\\(", r"\\[")')],
       hints=["`number % 10` is the last digit, and `number // 10` removes it.",
              "Repeat while there are digits left: `while number > 0:`."],
       explain="This loops once per digit, however long the number is, which a fixed calculation cannot do."),

    Ex("Primes up to n", "challenge",
       """A prime number has exactly two factors: 1 and itself. Write a program that asks for n and prints every prime from 2 up to n on one line, separated by spaces.

```
n: 20
2 3 5 7 11 13 17 19
```""",
       '''n = int(input("n: "))
primes = []
''',
       '''n = int(input("n: "))
primes = []
for number in range(2, n + 1):
    is_prime = True
    for d in range(2, int(number ** 0.5) + 1):
        if number % d == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(number)
print(*primes)
''',
       [("The primes up to 20", 'nums(run(["20"])) == [2, 3, 5, 7, 11, 13, 17, 19]'),
        ("Up to 2 there is just 2", 'nums(run(["2"])) == [2]'),
        ("Up to 1 there are none", 'nums(run(["1"])) == []'),
        ("There are 25 primes up to 100, the last being 97", 'len(nums(run(["100"]))) == 25 and nums(run(["100"]))[-1] == 97')],
       hints=["For each number, try dividing it by every whole number from 2 upwards. If any divides exactly, it is not prime.",
              "You only need to try divisors up to the square root: if 91 had a factor above 9.5 it would also have one below."],
       explain="A loop inside a loop. The square root limit makes it far faster: checking 997 takes 30 divisions instead of 995."),

    Ex("Collatz sequence", "challenge",
       """Start with any whole number. If it is even, halve it, and if it is odd, multiply by 3 and add 1. Repeat until you reach 1.

Write a program that asks for a starting number and prints the whole sequence on one line, separated by spaces, then the number of steps it took on the next line.

```
Start: 6
6 3 10 5 16 8 4 2 1
8
```""",
       '''n = int(input("Start: "))
sequence = [n]
''',
       '''n = int(input("Start: "))
sequence = [n]
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    sequence.append(n)
print(*sequence)
print(len(sequence) - 1)
''',
       [("6 takes 8 steps", 'nums(lines(run(["6"]))[0]) == [6, 3, 10, 5, 16, 8, 4, 2, 1] and nums(lines(run(["6"]))[1]) == [8]'),
        ("7 takes 16 steps", 'nums(lines(run(["7"]))[1]) == [16]'),
        ("1 takes 0 steps", 'lines(run(["1"])) == ["1", "0"]'),
        ("27 takes 111 steps and climbs to 9232", 'nums(lines(run(["27"]))[1]) == [111] and max(nums(lines(run(["27"]))[0])) == 9232')],
       hints=["Loop `while n != 1:`, and inside choose between halving and 3n + 1 with an `if`.",
              "Use `//` to halve, so n stays a whole number. The number of steps is one less than the length of the sequence."],
       explain="A `while` loop is the only choice when you cannot know in advance how many steps there will be."),

    Ex("Decimal to binary", "challenge",
       """To turn a whole number into binary, divide it by 2 again and again: the remainders, read from last to first, are the binary digits. Write a program that asks for a whole number and prints it in binary, using a loop, without `bin()`.

```
Number: 13
1101
```""",
       '''number = int(input("Number: "))
binary = ""
''',
       '''number = int(input("Number: "))
binary = ""
if number == 0:
    binary = "0"
while number > 0:
    binary = str(number % 2) + binary
    number = number // 2
print(binary)
''',
       [("13 is 1101", 'lines(run(["13"]))[-1] == "1101"'),
        ("255 is 11111111", 'lines(run(["255"]))[-1] == "11111111"'),
        ("8 is 1000", 'lines(run(["8"]))[-1] == "1000"'),
        ("0 is 0", 'lines(run(["0"]))[-1] == "0"'),
        ("Does not use bin() or a format code", 'not uses(r"\\bbin\\s*\\(", r"format", r":b")')],
       hints=["Each time round: the remainder `number % 2` is the next digit, then `number = number // 2`.",
              "The remainders come out last digit first, so put each new one on the front: `str(number % 2) + binary`."],
       explain="This is the method the exam calls repeated division by 2. 0 needs its own case, because the loop never runs for it."),
]

LOOPS = 'count("For") + count("While") >= 1'

EXERCISES += [
    Ex("A triangle of stars", "core",
       """Write a program that asks for a number of rows and prints a triangle of stars, one star on the first row, two on the second, and so on.

```
Rows: 4
*
**
***
****
```""",
       '''rows = int(input("Rows: "))
''',
       '''rows = int(input("Rows: "))
for n in range(1, rows + 1):
    print("*" * n)
''',
       [("4 rows", 'lines(run(["4"])) == ["*", "**", "***", "****"]'),
        ("1 row is a single star", 'lines(run(["1"])) == ["*"]'),
        ("7 rows end with 7 stars", 'lines(run(["7"]))[-1] == "*******" and len(lines(run(["7"]))) == 7'),
        ("Uses a loop", LOOPS)],
       hints=["`range(1, rows + 1)` counts 1, 2, ... up to rows.",
              "`\"*\" * n` is a row of n stars."],
       wrong=['''rows = int(input("Rows: "))
for n in range(rows):
    print("*" * n)
'''],
       explain="`range(rows)` starts at 0, so the first row would be empty and the last one short. Off by one errors in ranges are the most common loop bug of all."),

    Ex("Average until minus one", "core",
       """Write a program that keeps asking for numbers until the user types `-1`, then prints how many numbers were typed and their mean, rounded to 1 decimal place. The `-1` is not one of the numbers. If `-1` is the first thing typed, print `No numbers`.

```
Number: 5
Number: 7
Number: 9
Number: -1
3 numbers
Mean 7.0
```""",
       '''number = int(input("Number: "))
''',
       '''total = 0
count = 0
number = int(input("Number: "))
while number != -1:
    total += number
    count += 1
    number = int(input("Number: "))
if count == 0:
    print("No numbers")
else:
    print(count, "numbers")
    print("Mean", round(total / count, 1))
''',
       [("5, 7 and 9 have a mean of 7", 'nums(run(["5", "7", "9", "-1"])) == [3, 7]'),
        ("10 and 15 have a mean of 12.5", 'nums(run(["10", "15", "-1"])) == [2, 12.5]'),
        ("Stopping straight away prints No numbers", 'lines(run(["-1"]))[-1] == "No numbers"'),
        ("A single 0 counts as a number", 'nums(run(["0", "-1"])) == [1, 0]')],
       hints=["Ask once before the loop, then again at the end of each pass: `while number != -1:`.",
              "Keep a running total and a count, and divide only after the loop. Check the count first, so you never divide by 0."],
       wrong=['''total = 0
count = 0
number = 0
while number != -1:
    number = int(input("Number: "))
    total += number
    count += 1
print(count, "numbers")
print("Mean", round(total / count, 1))
'''],
       explain="The `-1` is a rogue value, a sentinel that ends the input. Reading before the loop and at the end of the loop is what stops the `-1` being added in."),

    Ex("Reverse the digits", "core",
       """Write a program that asks for a positive whole number and prints its digits in reverse order, as a number: 1234 gives 4321 and 1200 gives 21. Use a `while` loop with `//` and `%`, not strings or slicing.

```
Number: 1234
4321
```""",
       '''n = int(input("Number: "))
''',
       '''n = int(input("Number: "))
reverse = 0
while n > 0:
    reverse = reverse * 10 + n % 10
    n = n // 10
print(reverse)
''',
       [("1234 reverses to 4321", 'nums(run(["1234"]))[-1] == 4321'),
        ("1200 reverses to 21", 'nums(run(["1200"]))[-1] == 21'),
        ("A single digit stays the same", 'nums(run(["7"]))[-1] == 7'),
        ("Uses a loop and arithmetic, not strings", 'count("While") >= 1 and not uses(r"\\bstr\\s*\\(", r"\\[")')],
       hints=["`n % 10` is the last digit and `n // 10` removes it.",
              "Build the answer up: multiply it by 10 to make room, then add the digit."],
       wrong=['''n = int(input("Number: "))
reverse = 0
while n > 0:
    reverse = reverse + n % 10
    n = n // 10
print(reverse)
'''],
       explain="Without multiplying by 10 the loop just adds the digits up. Shifting the answer one place left each time is the same idea as reading a number digit by digit."),

    Ex("All the factors", "core",
       """Write a program that asks for a positive whole number and prints all its factors in order, separated by spaces, then how many there are on the next line.

```
Number: 12
1 2 3 4 6 12
6
```""",
       '''n = int(input("Number: "))
''',
       '''n = int(input("Number: "))
factors = []
for d in range(1, n + 1):
    if n % d == 0:
        factors.append(d)
print(" ".join(str(f) for f in factors))
print(len(factors))
''',
       [("12 has factors 1 2 3 4 6 12, which is 6 of them", 'lines(run(["12"])) == ["1 2 3 4 6 12", "6"]'),
        ("A prime has two factors", 'lines(run(["13"])) == ["1 13", "2"]'),
        ("1 has one factor", 'lines(run(["1"])) == ["1", "1"]'),
        ("A square number has an odd number of factors: 36 has 9", 'lines(run(["36"]))[-1] == "9"')],
       hints=["d is a factor of n when `n % d == 0`.",
              "Try every d from 1 to n, including n itself."],
       wrong=['''n = int(input("Number: "))
factors = []
for d in range(1, n):
    if n % d == 0:
        factors.append(d)
print(" ".join(str(f) for f in factors))
print(len(factors))
'''],
       explain="Every number is a factor of itself, so the range must go up to n inclusive. Square numbers have an odd number of factors because their square root pairs with itself."),

    Ex("Highest common factor", "core",
       """Euclid's algorithm finds the highest common factor of two numbers: while the second number is not 0, replace the pair (a, b) with (b, the remainder of a divided by b). The first number is then the answer. Write a program that asks for two whole numbers and prints their highest common factor, without `math.gcd`.

```
a: 48
b: 18
6
```""",
       '''a = int(input("a: "))
b = int(input("b: "))
''',
       '''a = int(input("a: "))
b = int(input("b: "))
while b != 0:
    a, b = b, a % b
print(a)
''',
       [("48 and 18 have HCF 6", 'nums(run(["48", "18"]))[-1] == 6'),
        ("17 and 5 have HCF 1", 'nums(run(["17", "5"]))[-1] == 1'),
        ("100 and 75 have HCF 25, either way round", 'nums(run(["100", "75"]))[-1] == 25 and nums(run(["75", "100"]))[-1] == 25'),
        ("7 and 0 have HCF 7", 'nums(run(["7", "0"]))[-1] == 7'),
        ("Uses a loop, not math.gcd", 'count("While") + count("For") >= 1 and not uses(r"\\bgcd\\b")')],
       hints=["`a, b = b, a % b` does both replacements at once.",
              "Loop `while b != 0:`, then print `a`."],
       wrong=['''a = int(input("a: "))
b = int(input("b: "))
while b != 0:
    a = b
    b = a % b
print(a)
'''],
       explain="Updating a first means `a % b` uses the new a, which is just b, so the remainder is always 0. Euclid described this algorithm over 2000 years ago, and it is still one of the fastest."),

    Ex("Prime factors", "stretch",
       """Write a program that asks for a whole number of at least 2 and prints its prime factors from smallest to largest, separated by spaces: 360 gives 2 2 2 3 3 5. Divide out each factor as many times as it goes, and stop trying factors once the factor squared is bigger than what is left. It must handle 999983, which is prime, quickly.

```
Number: 360
2 2 2 3 3 5
```""",
       '''n = int(input("Number: "))
''',
       '''n = int(input("Number: "))
factors = []
d = 2
while d * d <= n:
    while n % d == 0:
        factors.append(d)
        n = n // d
    d += 1
if n > 1:
    factors.append(n)
print(" ".join(str(f) for f in factors))
''',
       [("360 is 2 2 2 3 3 5", 'lines(run(["360"]))[-1] == "2 2 2 3 3 5"'),
        ("A prime is its own only factor: 97", 'lines(run(["97"]))[-1] == "97"'),
        ("1024 is ten 2s", 'lines(run(["1024"]))[-1] == "2 2 2 2 2 2 2 2 2 2"'),
        ("A big factor left at the end: 2 times 999983", 'lines(run(["1999966"]))[-1] == "2 999983"'),
        ("Handles the prime 999983 quickly", 'lines(run(["999983"]))[-1] == "999983"')],
       hints=["Keep dividing by d while it goes: `while n % d == 0:`. Then try the next d.",
              "Loop `while d * d <= n:`. Anything bigger than 1 left at the end is itself a prime factor."],
       wrong=['''n = int(input("Number: "))
factors = []
d = 2
while d * d <= n:
    if n % d == 0:
        factors.append(d)
        n = n // d
    d += 1
if n > 1:
    factors.append(n)
print(" ".join(str(f) for f in factors))
'''],
       explain="Dividing each factor out only once misses repeated factors, so 360 loses two of its 2s. Stopping at the square root is why the loop is fast: a number with no factor up to its square root is prime."),

    Ex("Pascal's triangle", "stretch",
       """In Pascal's triangle each row starts and ends with 1, and every other number is the sum of the two numbers above it. Write a program that asks for a number of rows and prints them, with the numbers on each row separated by spaces.

```
Rows: 5
1
1 1
1 2 1
1 3 3 1
1 4 6 4 1
```""",
       '''rows = int(input("Rows: "))
''',
       '''rows = int(input("Rows: "))
row = [1]
for r in range(rows):
    print(" ".join(str(n) for n in row))
    nxt = [1]
    for i in range(len(row) - 1):
        nxt.append(row[i] + row[i + 1])
    nxt.append(1)
    row = nxt
''',
       [("5 rows", 'lines(run(["5"])) == ["1", "1 1", "1 2 1", "1 3 3 1", "1 4 6 4 1"]'),
        ("1 row is just 1", 'lines(run(["1"])) == ["1"]'),
        ("The 10th row is 1 9 36 84 126 126 84 36 9 1", 'lines(run(["10"]))[-1] == "1 9 36 84 126 126 84 36 9 1"'),
        ("Uses a loop", LOOPS)],
       hints=["Keep the current row in a list. Print it, then build the next row from it.",
              "The next row is 1, then each pair of neighbours added, then 1: `row[i] + row[i + 1]`."],
       wrong=['''rows = int(input("Rows: "))
row = [1]
for r in range(rows):
    print(" ".join(str(n) for n in row))
    nxt = [1]
    for i in range(len(row) - 1):
        nxt.append(row[i] + row[i + 1])
    row = nxt
'''],
       explain="Each row is built from the one before, so only one row needs storing at a time. Row n holds the number of ways of choosing items from n, which is why the triangle turns up in probability."),

    Ex("Run length encoding", "stretch",
       """Run length encoding compresses text by writing each run of the same character as the character and the length of the run: aaabccdddd becomes a3b1c2d4. Write a program that asks for some text and prints it encoded.

```
Text: aaabccdddd
a3b1c2d4
```""",
       '''text = input("Text: ")
''',
       '''text = input("Text: ")
encoded = ""
i = 0
while i < len(text):
    char = text[i]
    run = 0
    while i < len(text) and text[i] == char:
        run += 1
        i += 1
    encoded += char + str(run)
print(encoded)
''',
       [("aaabccdddd becomes a3b1c2d4", 'lines(run(["aaabccdddd"]))[-1] == "a3b1c2d4"'),
        ("abc becomes a1b1c1", 'lines(run(["abc"]))[-1] == "a1b1c1"'),
        ("Twelve zs become z12", 'lines(run(["zzzzzzzzzzzz"]))[-1] == "z12"'),
        ("Runs of the same letter apart are counted separately: aabaa becomes a2b1a2", 'lines(run(["aabaa"]))[-1] == "a2b1a2"')],
       hints=["Walk along the text. At each new character, count how far its run goes with an inner loop.",
              "Lengths over 9 must stay whole: z12, not z1z2."],
       wrong=['''text = input("Text: ")
encoded = ""
for char in text:
    if char not in encoded:
        encoded += char + str(text.count(char))
print(encoded)
'''],
       explain="Counting every copy of a letter in the whole text joins separate runs together, so aabaa would come out as a4b1. Run length encoding is used in fax machines and simple image formats where long runs are common."),

    Ex("Perfect numbers", "stretch",
       """A perfect number equals the sum of its factors other than itself: 6 = 1 + 2 + 3. Write a program that asks for a limit of up to 500 and prints every perfect number up to and including it, separated by spaces, or `None` if there are none.

```
Limit: 30
6 28
```""",
       '''limit = int(input("Limit: "))
''',
       '''limit = int(input("Limit: "))
perfect = []
for n in range(2, limit + 1):
    total = 0
    for d in range(1, n // 2 + 1):
        if n % d == 0:
            total += d
    if total == n:
        perfect.append(n)
if perfect:
    print(" ".join(str(n) for n in perfect))
else:
    print("None")
''',
       [("Up to 30: 6 28", 'lines(run(["30"]))[-1] == "6 28"'),
        ("Up to 500: 6 28 496", 'lines(run(["500"]))[-1] == "6 28 496"'),
        ("The limit itself counts: up to 28 includes 28", 'lines(run(["28"]))[-1] == "6 28"'),
        ("Up to 5 there are none", 'lines(run(["5"]))[-1] == "None"')],
       hints=["For each number, add up its factors from 1 to half of it: no factor other than itself is bigger than that.",
              "A loop inside a loop: the outer one goes through the numbers, the inner one through their possible factors."],
       wrong=['''limit = int(input("Limit: "))
perfect = []
for n in range(2, limit):
    total = 0
    for d in range(1, n // 2 + 1):
        if n % d == 0:
            total += d
    if total == n:
        perfect.append(n)
if perfect:
    print(" ".join(str(n) for n in perfect))
else:
    print("None")
'''],
       explain="Only 51 perfect numbers are known, and the fifth is 33,550,336. Whether an odd perfect number exists is one of the oldest unsolved problems in mathematics."),

    Ex("Square roots by hand", "stretch",
       """Newton's method finds a square root by improving a guess: start with half the number, then keep replacing the guess with the mean of the guess and the number divided by the guess. Stop when the guess changes by less than 0.000001. Write a program that asks for a positive number and prints its square root rounded to 5 decimal places, without `math.sqrt` or `**`.

```
Number: 2
1.41421
```""",
       '''n = float(input("Number: "))
guess = n / 2
''',
       '''n = float(input("Number: "))
guess = n / 2
while True:
    better = (guess + n / guess) / 2
    if abs(better - guess) < 0.000001:
        break
    guess = better
print(round(better, 5))
''',
       [("The square root of 2 is 1.41421", 'nums(run(["2"]))[-1] == 1.41421'),
        ("The square root of 10 is 3.16228", 'nums(run(["10"]))[-1] == 3.16228'),
        ("144 and 1 give 12 and 1", 'nums(run(["144"]))[-1] == 12 and nums(run(["1"]))[-1] == 1'),
        ("Works for numbers below 1: 0.25 gives 0.5", 'nums(run(["0.25"]))[-1] == 0.5'),
        ("No sqrt and no powers", 'not uses(r"\\bsqrt\\b", r"\\*\\*", r"\\bpow\\s*\\(") and count("While") + count("For") >= 1')],
       hints=["The improved guess is `(guess + n / guess) / 2`.",
              "Loop until `abs(better - guess) < 0.000001`, then round the last guess."],
       wrong=['''n = float(input("Number: "))
guess = n / 2
for step in range(3):
    guess = (guess + n / guess) / 2
print(round(guess, 5))
'''],
       explain="A fixed number of steps is enough for small numbers but not for big ones. Newton's method roughly doubles the number of correct digits each step, so it needs very few."),
]

TOPIC = PTopic(
    slug="iteration",
    title="Iteration: for and while",
    short="Counting loops, condition loops, break, accumulators and nested loops.",
    icon="i-repeat",
    blurb="Repeat code: `for` loops over a range or a list, `while` loops that run until something changes, running totals, `break`, and loops inside loops.",
    skills=["`for` loops with `range`, including counting down", "`for` loops over lists and strings",
            "`while` loops, sentinels and `break`", "Running totals and keeping a best so far",
            "Loops inside loops"],
    revise=[("Loops", "/python/loops/")],
    minutes=90,
    reminder="""
### for loops

```python
for i in range(5):              # 0, 1, 2, 3, 4
    print(i, end=" ")
print()
for i in range(10, 0, -2):      # 10, 8, 6, 4, 2: start, stop, step
    print(i, end=" ")
print()
for letter in "abc":            # over a string
    print(letter.upper())
total = 0
for n in [4, 8, 15]:            # over a list, keeping a running total
    total += n
print(total)
```

### while loops

```python
n = 1
while n < 100:                  # repeat while the test is True
    n = n * 2
print(n)                        # 128

for n in [3, 8, 5, 12]:
    if n % 2 == 0:
        print("First even number:", n)
        break                   # leave the loop at once
```

| Use | When |
| `for` | you know how many times, or you are going through every item |
| `while` | you repeat until something happens, such as the right answer |
| `break` | you have found what you need and can stop early |
""",
    exercises=EXERCISES,
)
