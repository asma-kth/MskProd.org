"""Practice 4: selection with if, elif, else and match case."""
from . import Ex, PTopic

EXERCISES = [
    Ex("Pass or fail", "warm",
       """Write a program that asks for a test mark and prints `Pass` if it is 50 or more, and `Fail` if it is less.

```
Mark: 64
Pass
```""",
       '''mark = int(input("Mark: "))
''',
       '''mark = int(input("Mark: "))
if mark >= 50:
    print("Pass")
else:
    print("Fail")
''',
       [("64 is a pass", 'lines(run(["64"]))[-1] == "Pass"'),
        ("50 exactly is a pass", 'lines(run(["50"]))[-1] == "Pass"'),
        ("49 is a fail", 'lines(run(["49"]))[-1] == "Fail"')],
       hints=["`if mark >= 50:` then an indented `print`, then `else:` and another indented `print`.",
              "Test the boundary: is 50 a pass? `>=` includes it, `>` does not."],
       wrong=['''mark = int(input("Mark: "))
if mark > 50:
    print("Pass")
else:
    print("Fail")
'''],
       explain="Boundaries are where programs go wrong, so always test the value right on the line, here 50."),

    Ex("Positive, negative or zero", "warm",
       """Write a program that asks for a whole number and prints `Positive`, `Negative` or `Zero`.

```
Number: -4
Negative
```""",
       '''number = int(input("Number: "))
''',
       '''number = int(input("Number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
''',
       [("7 is Positive", 'lines(run(["7"]))[-1] == "Positive"'),
        ("`-4` is Negative", 'lines(run(["-4"]))[-1] == "Negative"'),
        ("0 is Zero", 'lines(run(["0"]))[-1] == "Zero"')],
       hints=["Three outcomes need `if`, `elif` and `else`."],
       explain="Only one branch of an `if`, `elif`, `else` chain ever runs: the first whose test is True."),

    Ex("Cinema ticket", "warm",
       """A cinema charges 5 pounds for children under 12, 6 pounds for anyone 65 or over, and 9 pounds for everyone else. Write a program that asks for an age and prints the price.

```
Age: 70
6
```""",
       '''age = int(input("Age: "))
''',
       '''age = int(input("Age: "))
if age < 12:
    price = 5
elif age >= 65:
    price = 6
else:
    price = 9
print(price)
''',
       [("An 8 year old pays 5", 'nums(run(["8"]))[-1] == 5'),
        ("A 12 year old pays 9", 'nums(run(["12"]))[-1] == 9'),
        ("A 40 year old pays 9", 'nums(run(["40"]))[-1] == 9'),
        ("A 65 year old pays 6", 'nums(run(["65"]))[-1] == 6')],
       hints=["Check each group in turn: under 12, then 65 or over, and `else` catches everyone left."],
       explain="Setting a variable in each branch and printing once at the end keeps the output in one place."),

    Ex("Grade boundaries", "core",
       """Write a program that asks for a mark out of 100 and prints its grade: `A` for 70 or more, `B` for 60 or more, `C` for 50 or more, `D` for 40 or more, and `U` below that. A mark below 0 or above 100 prints `Invalid`.

```
Mark: 65
B
```""",
       '''mark = int(input("Mark: "))
''',
       '''mark = int(input("Mark: "))
if mark < 0 or mark > 100:
    print("Invalid")
elif mark >= 70:
    print("A")
elif mark >= 60:
    print("B")
elif mark >= 50:
    print("C")
elif mark >= 40:
    print("D")
else:
    print("U")
''',
       [("70 is an A and 100 is an A", 'lines(run(["70"]))[-1] == "A" and lines(run(["100"]))[-1] == "A"'),
        ("65 is a B and 50 is a C", 'lines(run(["65"]))[-1] == "B" and lines(run(["50"]))[-1] == "C"'),
        ("40 is a D and 39 is a U", 'lines(run(["40"]))[-1] == "D" and lines(run(["39"]))[-1] == "U"'),
        ("`101` and `-1` are Invalid", 'lines(run(["101"]))[-1] == "Invalid" and lines(run(["-1"]))[-1] == "Invalid"')],
       hints=["Deal with invalid marks first, then the grades from the top down.",
              "Going from the highest grade down means each `elif` only needs one comparison."],
       explain="Because only the first true branch runs, checking from the top grade down means `elif mark >= 60` already knows the mark is below 70."),

    Ex("Leap years", "core",
       """A year is a leap year if it divides exactly by 4, except that years dividing by 100 are not, unless they also divide by 400. Write a program that asks for a year and prints `Leap year` or `Not a leap year`.

```
Year: 2000
Leap year
```""",
       '''year = int(input("Year: "))
''',
       '''year = int(input("Year: "))
if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
    print("Leap year")
else:
    print("Not a leap year")
''',
       [("2024 is a leap year", 'lines(run(["2024"]))[-1] == "Leap year"'),
        ("2023 is not", 'lines(run(["2023"]))[-1] == "Not a leap year"'),
        ("1900 is not, because it divides by 100", 'lines(run(["1900"]))[-1] == "Not a leap year"'),
        ("2000 is, because it divides by 400", 'lines(run(["2000"]))[-1] == "Leap year"')],
       hints=["\"Divides exactly by 4\" means `year % 4 == 0`.",
              "Put the exception in brackets: `year % 100 != 0 or year % 400 == 0`, then join it to the first test with `and`."],
       wrong=['''year = int(input("Year: "))
if year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")
'''],
       explain="`and` and `or` combine tests. Brackets make sure the exception is worked out before it is combined with the divisible by 4 test."),

    Ex("Day of the week, with match", "core",
       """Python's `match` statement is its version of the switch statement found in other languages. Write a program that asks for a day number from 1 to 7 and uses `match` to print the day's name, Monday to Sunday. Any other number prints `Invalid day`.

```
Day: 3
Wednesday
```""",
       '''day = int(input("Day: "))
match day:
    case 1:
        print("Monday")
    # add a case for each of the other days, and one for anything else
''',
       '''day = int(input("Day: "))
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day")
''',
       [("1 is Monday and 3 is Wednesday", 'lines(run(["1"]))[-1] == "Monday" and lines(run(["3"]))[-1] == "Wednesday"'),
        ("5 is Friday and 7 is Sunday", 'lines(run(["5"]))[-1] == "Friday" and lines(run(["7"]))[-1] == "Sunday"'),
        ("8 and 0 are Invalid day", 'lines(run(["8"]))[-1] == "Invalid day" and lines(run(["0"]))[-1] == "Invalid day"'),
        ("Uses a match statement", 'count("Match") >= 1')],
       hints=["Each `case` is followed by a value and a colon, with its code indented underneath.",
              "`case _:` matches anything not matched already, like `else`."],
       explain="`match` compares one value against many cases, which reads more clearly than a long chain of `elif day == ...` tests."),

    Ex("Calculator", "core",
       """Write a calculator that asks for a number, an operator (`+`, `-`, `*` or `/`), then another number, and prints the answer. Dividing by zero prints `Cannot divide by zero`, and any other operator prints `Unknown operator`.

```
First: 7
Operator: *
Second: 6
42.0
```""",
       '''a = float(input("First: "))
op = input("Operator: ")
b = float(input("Second: "))
''',
       '''a = float(input("First: "))
op = input("Operator: ")
b = float(input("Second: "))
match op:
    case "+":
        print(a + b)
    case "-":
        print(a - b)
    case "*":
        print(a * b)
    case "/":
        if b == 0:
            print("Cannot divide by zero")
        else:
            print(a / b)
    case _:
        print("Unknown operator")
''',
       [("`7 * 6` is 42 and `7 - 10` is `-3`", 'nums(run(["7", "*", "6"]))[-1] == 42 and nums(run(["7", "-", "10"]))[-1] == -3'),
        ("2.5 + 1 is 3.5 and 9 / 2 is 4.5", 'nums(run(["2.5", "+", "1"]))[-1] == 3.5 and nums(run(["9", "/", "2"]))[-1] == 4.5'),
        ("Dividing by zero is caught", 'lines(run(["5", "/", "0"]))[-1] == "Cannot divide by zero"'),
        ("An unknown operator is caught", 'lines(run(["5", "^", "2"]))[-1] == "Unknown operator"')],
       hints=["`match op:` with a `case` for each operator string, such as `case \"+\":`.",
              "Inside the division case, an ordinary `if` can check for zero before dividing."],
       explain="Selection can be nested: the division case contains an `if` of its own, to guard against a crash."),

    Ex("Triangle types", "challenge",
       """Three lengths only make a triangle if each one is shorter than the other two added together. Write a program that asks for three lengths and prints `Not a triangle`, `Equilateral` (all three sides equal), `Isosceles` (exactly two equal) or `Scalene` (none equal).

```
3
4
5
Scalene
```""",
       '''a = float(input())
b = float(input())
c = float(input())
''',
       '''a = float(input())
b = float(input())
c = float(input())
if a >= b + c or b >= a + c or c >= a + b:
    print("Not a triangle")
elif a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")
''',
       [("3, 4, 5 is Scalene", 'lines(run(["3", "4", "5"]))[-1] == "Scalene"'),
        ("2, 2, 2 is Equilateral", 'lines(run(["2", "2", "2"]))[-1] == "Equilateral"'),
        ("5, 3, 5 is Isosceles", 'lines(run(["5", "3", "5"]))[-1] == "Isosceles"'),
        ("1, 2, 3 is Not a triangle, because 1 + 2 is not more than 3", 'lines(run(["1", "2", "3"]))[-1] == "Not a triangle"'),
        ("10, 1, 1 is Not a triangle", 'lines(run(["10", "1", "1"]))[-1] == "Not a triangle"')],
       hints=["Check for an impossible triangle first, otherwise 1, 1, 10 would be called isosceles.",
              "Test equilateral before isosceles: three equal sides also have two equal sides."],
       explain="The order of the tests matters. Each later test can rely on everything the earlier ones ruled out."),

    Ex("Rock, paper, scissors judge", "challenge",
       """Write a program that asks for player 1's choice and then player 2's, each `rock`, `paper` or `scissors`, and prints `Draw`, `Player 1 wins` or `Player 2 wins`. Rock blunts scissors, scissors cut paper and paper wraps rock. If either choice is not one of the three, print `Invalid`.

```
Player 1: paper
Player 2: rock
Player 1 wins
```""",
       '''p1 = input("Player 1: ")
p2 = input("Player 2: ")
''',
       '''p1 = input("Player 1: ")
p2 = input("Player 2: ")
choices = ["rock", "paper", "scissors"]
if p1 not in choices or p2 not in choices:
    print("Invalid")
elif p1 == p2:
    print("Draw")
else:
    match (p1, p2):
        case ("rock", "scissors") | ("scissors", "paper") | ("paper", "rock"):
            print("Player 1 wins")
        case _:
            print("Player 2 wins")
''',
       [("paper beats rock", 'lines(run(["paper", "rock"]))[-1] == "Player 1 wins"'),
        ("rock against paper: player 2 wins", 'lines(run(["rock", "paper"]))[-1] == "Player 2 wins"'),
        ("scissors against scissors is a Draw", 'lines(run(["scissors", "scissors"]))[-1] == "Draw"'),
        ("scissors beat paper, and rock beats scissors", 'lines(run(["scissors", "paper"]))[-1] == "Player 1 wins" and lines(run(["scissors", "rock"]))[-1] == "Player 2 wins"'),
        ("A choice of lizard is Invalid", 'lines(run(["lizard", "rock"]))[-1] == "Invalid" and lines(run(["rock", "Rock"]))[-1] == "Invalid"')],
       hints=["Deal with invalid choices and draws first. Then only the three winning pairs for player 1 are left to test.",
              "`match (p1, p2):` can test both at once: `case (\"rock\", \"scissors\") | (\"scissors\", \"paper\") | (\"paper\", \"rock\"):`."],
       explain="Matching a pair, with `|` for or, lists the three winning combinations in one case. Anything else that is not a draw must be a win for player 2."),

    Ex("Quadratic roots", "challenge",
       """The equation ax² + bx + c = 0 has two real roots when the discriminant b² take away 4ac is more than 0, one when it is 0, and none when it is less than 0. The roots are (minus b plus or minus the square root of the discriminant) divided by 2a.

Write a program that asks for a, b and c, then prints the roots rounded to 2 decimal places, smallest first, one per line, or `No real roots`.

```
a: 1
b: -3
c: 2
1.0
2.0
```""",
       '''a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
# the square root of d is d ** 0.5
''',
       '''a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
d = b * b - 4 * a * c
if d > 0:
    r1 = (-b - d ** 0.5) / (2 * a)
    r2 = (-b + d ** 0.5) / (2 * a)
    print(round(min(r1, r2), 2))
    print(round(max(r1, r2), 2))
elif d == 0:
    print(round(-b / (2 * a), 2))
else:
    print("No real roots")
''',
       [("x² minus 3x plus 2 has roots 1 and 2", 'nums(run(["1", "-3", "2"])) == [1, 2]'),
        ("x² plus 2x plus 1 has one root, minus 1", 'nums(run(["1", "2", "1"])) == [-1]'),
        ("x² plus 1 has no real roots", 'lines(run(["1", "0", "1"]))[-1] == "No real roots"'),
        ("Prints the smaller root first, even when a is negative", 'nums(run(["-1", "0", "4"])) == [-2, 2]'),
        ("Rounds to 2 decimal places: 2x² minus 3 gives `-1.22` and `1.22`", 'nums(run(["2", "0", "-3"])) == [-1.22, 1.22]')],
       hints=["Work out the discriminant once, store it in `d`, then choose a branch on it.",
              "When a is negative the plus root is the smaller one, so use `min()` and `max()` to print them in order."],
       explain="Storing the discriminant avoids working it out three times, and comparing it with 0 picks between the three cases."),
]

TOPIC = PTopic(
    slug="selection",
    title="Selection: if and match",
    short="if, elif and else, Boolean logic, and match case: Python's switch.",
    icon="i-flow",
    blurb="Make programs decide: `if`, `elif` and `else`, combining tests with `and`, `or` and `not`, nesting, and the `match` statement, Python's version of switch.",
    skills=["`if`, `elif` and `else`, and testing boundaries", "Combining tests with `and`, `or` and `not`",
            "Choosing the order of tests", "Nested selection", "`match` and `case`, including `case _` and patterns joined with `|`"],
    revise=[("Selection", "/python/selection/")],
    minutes=75,
    reminder="""
### if, elif and else

```python
temperature = 23
if temperature >= 25:
    print("Hot")
elif temperature >= 15:
    print("Warm")          # only the first true branch runs
else:
    print("Cold")

age, member = 15, True
if age >= 13 and member:
    print("Welcome")
if not (age < 13 or age > 18):
    print("Teen")
```

| Comparison | Meaning | Logic | Meaning |
| `==`, `!=` | equal, not equal | `and` | both true |
| `<`, `<=` | less, less or equal | `or` | at least one true |
| `>`, `>=` | more, more or equal | `not` | the opposite |

### match and case: Python's switch

```python
command = "go"
match command:
    case "stop":
        print("Stopping")
    case "go" | "start":          # either value
        print("Going")
    case _:                       # anything else, like else
        print("Unknown")

point = (0, 3)
match point:
    case (0, y):
        print("On the y axis at", y)
    case _:
        print("Somewhere else")
```
""",
    exercises=EXERCISES,
)
