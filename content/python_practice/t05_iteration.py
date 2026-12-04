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
       """Start with any whole number. If it is even, halve it, and if it is odd, multiply by 3 and add 1. Repeat until you reach 1. Nobody has ever proved this always reaches 1, but it always has.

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
