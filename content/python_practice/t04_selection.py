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

EXERCISES += [
    Ex("Postage", "core",
       """Write a program that asks for the weight of a parcel in grams and prints the cost of posting it:

- up to 100 g: £0.85
- up to 250 g: £1.55
- up to 750 g: £2.70
- up to 2000 g: £3.40
- heavier: `Too heavy`

Print prices with a pound sign and 2 decimal places.

```
Weight: 300
£2.70
```""",
       '''weight = int(input("Weight: "))
''',
       '''weight = int(input("Weight: "))
if weight <= 100:
    print("£0.85")
elif weight <= 250:
    print("£1.55")
elif weight <= 750:
    print("£2.70")
elif weight <= 2000:
    print("£3.40")
else:
    print("Too heavy")
''',
       [("300 g costs £2.70", 'lines(run(["300"]))[-1] == "£2.70"'),
        ("Exactly 100 g costs £0.85, and 101 g costs £1.55", 'lines(run(["100"]))[-1] == "£0.85" and lines(run(["101"]))[-1] == "£1.55"'),
        ("Exactly 750 g costs £2.70, and 2000 g costs £3.40", 'lines(run(["750"]))[-1] == "£2.70" and lines(run(["2000"]))[-1] == "£3.40"'),
        ("2001 g is too heavy", 'lines(run(["2001"]))[-1] == "Too heavy"')],
       hints=["Test the bands from the lightest up with `if`, `elif` and `else`.",
              "\"Up to 100 g\" includes 100, so use `<=`."],
       wrong=['''weight = int(input("Weight: "))
if weight < 100:
    print("£0.85")
elif weight < 250:
    print("£1.55")
elif weight < 750:
    print("£2.70")
elif weight < 2000:
    print("£3.40")
else:
    print("Too heavy")
'''],
       explain="Boundary values are where bugs hide, so always test the exact edge of each band: 100, 101, 750, 2000 and 2001."),

    Ex("A valid time", "core",
       """Write a program that asks for an hour and a minute and prints `Valid` if they make a real time on the 24 hour clock, from 00:00 to 23:59, and `Invalid` if not.

```
Hour: 24
Minute: 0
Invalid
```""",
       '''hour = int(input("Hour: "))
minute = int(input("Minute: "))
''',
       '''hour = int(input("Hour: "))
minute = int(input("Minute: "))
if 0 <= hour <= 23 and 0 <= minute <= 59:
    print("Valid")
else:
    print("Invalid")
''',
       [("23:59 and 00:00 are valid", 'lines(run(["23", "59"]))[-1] == "Valid" and lines(run(["0", "0"]))[-1] == "Valid"'),
        ("24:00 is invalid", 'lines(run(["24", "0"]))[-1] == "Invalid"'),
        ("12:60 is invalid", 'lines(run(["12", "60"]))[-1] == "Invalid"'),
        ("A negative hour or minute is invalid", 'lines(run(["-1", "30"]))[-1] == "Invalid" and lines(run(["5", "-5"]))[-1] == "Invalid"')],
       hints=["Python allows `0 <= hour <= 23`, which is the same as `0 <= hour and hour <= 23`.",
              "Both parts must be right, so join them with `and`."],
       wrong=['''hour = int(input("Hour: "))
minute = int(input("Minute: "))
if hour <= 23 and minute <= 59:
    print("Valid")
else:
    print("Invalid")
'''],
       explain="A range check needs both ends. Forgetting the lower limit lets negative numbers through, a mistake that often turns up in real validation code."),

    Ex("Which quadrant?", "core",
       """Write a program that asks for the x and y coordinates of a point and prints `Quadrant 1` (top right), `Quadrant 2` (top left), `Quadrant 3` (bottom left) or `Quadrant 4` (bottom right). A point on the x axis or the y axis prints `On an axis`, except the point (0, 0), which prints `Origin`.

```
x: -3
y: 5
Quadrant 2
```""",
       '''x = int(input("x: "))
y = int(input("y: "))
''',
       '''x = int(input("x: "))
y = int(input("y: "))
if x == 0 and y == 0:
    print("Origin")
elif x == 0 or y == 0:
    print("On an axis")
elif x > 0 and y > 0:
    print("Quadrant 1")
elif x < 0 and y > 0:
    print("Quadrant 2")
elif x < 0:
    print("Quadrant 3")
else:
    print("Quadrant 4")
''',
       [("The four quadrants", 'lines(run(["2", "3"]))[-1] == "Quadrant 1" and lines(run(["-3", "5"]))[-1] == "Quadrant 2" and lines(run(["-1", "-1"]))[-1] == "Quadrant 3" and lines(run(["4", "-2"]))[-1] == "Quadrant 4"'),
        ("Points on the axes", 'lines(run(["0", "7"]))[-1] == "On an axis" and lines(run(["-6", "0"]))[-1] == "On an axis"'),
        ("(0, 0) is the origin", 'lines(run(["0", "0"]))[-1] == "Origin"')],
       hints=["Deal with the special cases first: the origin, then the axes.",
              "Once you know neither coordinate is 0, the signs of x and y decide the quadrant."],
       wrong=['''x = int(input("x: "))
y = int(input("y: "))
if x == 0 or y == 0:
    print("On an axis")
elif x == 0 and y == 0:
    print("Origin")
elif x > 0 and y > 0:
    print("Quadrant 1")
elif x < 0 and y > 0:
    print("Quadrant 2")
elif x < 0:
    print("Quadrant 3")
else:
    print("Quadrant 4")
'''],
       explain="Order matters in an `elif` chain: the first true test wins. The origin is also on both axes, so its test must come first."),

    Ex("Seasons, with match", "core",
       """Write a program that asks for a month number and uses `match` to print its season: `Winter` for 12, 1 and 2, `Spring` for 3 to 5, `Summer` for 6 to 8 and `Autumn` for 9 to 11. Any other number prints `Not a month`.

```
Month: 1
Winter
```""",
       '''month = int(input("Month: "))
''',
       '''month = int(input("Month: "))
match month:
    case 12 | 1 | 2:
        print("Winter")
    case 3 | 4 | 5:
        print("Spring")
    case 6 | 7 | 8:
        print("Summer")
    case 9 | 10 | 11:
        print("Autumn")
    case _:
        print("Not a month")
''',
       [("12, 1 and 2 are winter", 'all(lines(run([m]))[-1] == "Winter" for m in ["12", "1", "2"])'),
        ("3 is spring, 8 is summer and 11 is autumn", 'lines(run(["3"]))[-1] == "Spring" and lines(run(["8"]))[-1] == "Summer" and lines(run(["11"]))[-1] == "Autumn"'),
        ("0 and 13 are not months", 'lines(run(["0"]))[-1] == "Not a month" and lines(run(["13"]))[-1] == "Not a month"'),
        ("Uses match", 'count("Match") >= 1')],
       hints=["`case 12 | 1 | 2:` matches any of the three values.",
              "`case _:` catches everything else, like `else`."],
       wrong=['''month = int(input("Month: "))
match month:
    case 1 | 2 | 3:
        print("Winter")
    case 4 | 5 | 6:
        print("Spring")
    case 7 | 8 | 9:
        print("Summer")
    case 10 | 11 | 12:
        print("Autumn")
    case _:
        print("Not a month")
'''],
       explain="`match` with `|` lists every value a case covers, which reads far more clearly than a long `or` chain."),

    Ex("The 12 hour clock", "core",
       """Write a program that asks for an hour from 0 to 23 and a minute, and prints the time on the 12 hour clock with `am` or `pm`. Midnight is 12 am and noon is 12 pm. Show the minutes with two digits.

```
Hour: 13
Minute: 5
1:05 pm
```""",
       '''hour = int(input("Hour: "))
minute = int(input("Minute: "))
''',
       '''hour = int(input("Hour: "))
minute = int(input("Minute: "))
if hour < 12:
    suffix = "am"
else:
    suffix = "pm"
twelve = hour % 12
if twelve == 0:
    twelve = 12
print(f"{twelve}:{minute:02d} {suffix}")
''',
       [("13:05 is 1:05 pm, and 9:07 is 9:07 am", 'lines(run(["13", "5"]))[-1] == "1:05 pm" and lines(run(["9", "7"]))[-1] == "9:07 am"'),
        ("Midnight: 0:05 is 12:05 am", 'lines(run(["0", "5"]))[-1] == "12:05 am"'),
        ("Noon: 12:00 is 12:00 pm", 'lines(run(["12", "0"]))[-1] == "12:00 pm"'),
        ("23:59 is 11:59 pm", 'lines(run(["23", "59"]))[-1] == "11:59 pm"')],
       hints=["Hours before 12 are am. `hour % 12` gives the hour on the 12 hour clock, except it gives 0 for midnight and noon.",
              "`{minute:02d}` shows the minute with two digits."],
       wrong=['''hour = int(input("Hour: "))
minute = int(input("Minute: "))
if hour < 12:
    print(f"{hour}:{minute:02d} am")
else:
    print(f"{hour - 12}:{minute:02d} pm")
'''],
       explain="Midnight and noon are the special cases: subtracting 12 gives 0 for noon, and 0 for midnight is never right on a 12 hour clock."),

    Ex("Sort three numbers", "stretch",
       """Write a program that asks for three numbers and prints them from smallest to largest, on one line separated by spaces. Use `if` statements only: no `sorted()`, `sort()`, `min()`, `max()` or lists.

```
a: 7
b: 2
c: 5
2 5 7
```""",
       '''a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
''',
       '''a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
if a > b:
    a, b = b, a
if b > c:
    b, c = c, b
if a > b:
    a, b = b, a
print(a, b, c)
''',
       [("Every order of 1, 2 and 3 comes out as 1 2 3", 'all(nums(run([str(p[0]), str(p[1]), str(p[2])])) == [1, 2, 3] for p in [(1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)])'),
        ("7, 2, 5 gives 2 5 7", 'nums(run(["7", "2", "5"])) == [2, 5, 7]'),
        ("Copes with equal numbers and negatives", 'nums(run(["4", "-1", "4"])) == [-1, 4, 4]'),
        ("Uses if, without sorting functions or lists", 'count("If") >= 1 and not uses(r"\\bsorted\\s*\\(", r"\\.sort\\s*\\(", r"\\bmin\\s*\\(", r"\\bmax\\s*\\(", r"\\[")')],
       hints=["Compare neighbours and swap them if they are the wrong way round: `if a > b: a, b = b, a`.",
              "Three compare and swap steps are enough: a with b, b with c, then a with b again."],
       wrong=['''a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
if a > b:
    a, b = b, a
if b > c:
    b, c = c, b
print(a, b, c)
'''],
       explain="After the first two swaps the largest is in place, but the smallest may still be second, as 3 2 1 shows. This is a bubble sort written out by hand."),

    Ex("Income tax", "stretch",
       """In this simplified system the first £12,570 of a salary is tax free. Pay between £12,570 and £50,270 is taxed at 20%, pay between £50,270 and £125,140 at 40%, and pay above £125,140 at 45%. Write a program that asks for a salary in whole pounds and prints the tax, with 2 decimal places.

```
Salary: 60000
11432.00
```""",
       '''salary = int(input("Salary: "))
''',
       '''salary = int(input("Salary: "))
if salary <= 12570:
    tax = 0
elif salary <= 50270:
    tax = (salary - 12570) * 0.2
elif salary <= 125140:
    tax = (50270 - 12570) * 0.2 + (salary - 50270) * 0.4
else:
    tax = (50270 - 12570) * 0.2 + (125140 - 50270) * 0.4 + (salary - 125140) * 0.45
print(f"{tax:.2f}")
''',
       [("£10,000 and £12,570 pay no tax", 'lines(run(["10000"]))[-1] == "0.00" and lines(run(["12570"]))[-1] == "0.00"'),
        ("£30,000 pays 3486.00", 'lines(run(["30000"]))[-1] == "3486.00"'),
        ("£60,000 pays 11432.00", 'lines(run(["60000"]))[-1] == "11432.00"'),
        ("£150,000 pays 48675.00", 'lines(run(["150000"]))[-1] == "48675.00"')],
       hints=["Each rate only applies to the slice of pay inside its band, not the whole salary.",
              "For a salary in the 40% band, add the full 20% band, £37,700 at 20%, to the part above £50,270 at 40%."],
       wrong=['''salary = int(input("Salary: "))
if salary <= 12570:
    tax = 0
elif salary <= 50270:
    tax = salary * 0.2
elif salary <= 125140:
    tax = salary * 0.4
else:
    tax = salary * 0.45
print(f"{tax:.2f}")
'''],
       explain="A higher rate only applies to the pay above its threshold. Taxing the whole salary at the top rate would mean a pay rise could leave you worse off."),

    Ex("Overlapping ranges", "stretch",
       """Two ranges of whole numbers are given by their first and last values, such as 1 to 5 and 3 to 9. Write a program that asks for the four values and prints the overlap, such as `3 to 5`, or `No overlap`. Ranges include both ends, so 1 to 4 and 4 to 9 overlap at `4 to 4`.

```
First start: 1
First end: 5
Second start: 3
Second end: 9
3 to 5
```""",
       '''a1 = int(input("First start: "))
a2 = int(input("First end: "))
b1 = int(input("Second start: "))
b2 = int(input("Second end: "))
''',
       '''a1 = int(input("First start: "))
a2 = int(input("First end: "))
b1 = int(input("Second start: "))
b2 = int(input("Second end: "))
low = max(a1, b1)
high = min(a2, b2)
if low <= high:
    print(f"{low} to {high}")
else:
    print("No overlap")
''',
       [("1 to 5 and 3 to 9 overlap at 3 to 5", 'lines(run(["1", "5", "3", "9"]))[-1] == "3 to 5"'),
        ("A range inside another: 2 to 8 and 4 to 5 overlap at 4 to 5", 'lines(run(["2", "8", "4", "5"]))[-1] == "4 to 5"'),
        ("Ranges that touch overlap at one value, in either order", 'lines(run(["1", "4", "4", "9"]))[-1] == "4 to 4" and lines(run(["5", "9", "1", "5"]))[-1] == "5 to 5"'),
        ("1 to 3 and 4 to 6 do not overlap", 'lines(run(["1", "3", "4", "6"]))[-1] == "No overlap" and lines(run(["7", "8", "1", "2"]))[-1] == "No overlap"')],
       hints=["The overlap starts at the later of the two starts, `max(a1, b1)`, and ends at the earlier of the two ends.",
              "If that start is after that end, there is no overlap."],
       wrong=['''a1 = int(input("First start: "))
a2 = int(input("First end: "))
b1 = int(input("Second start: "))
b2 = int(input("Second end: "))
if b1 <= a2:
    print(f"{b1} to {a2}")
else:
    print("No overlap")
'''],
       explain="Checking just one pair of ends only works when the first range starts first. The max and min version works for every arrangement, which is how calendar apps find clashing bookings."),

    Ex("Rectangles that overlap", "stretch",
       """A rectangle is given by its bottom left corner and its top right corner: x1 y1 x2 y2. Write a program that asks for two rectangles and prints `Overlap` if they share any area, or `No overlap`. Rectangles that only touch along an edge do not overlap.

```
Rectangle A: 0 0 4 4
Rectangle B: 2 2 6 6
Overlap
```""",
       '''a = [int(n) for n in input("Rectangle A: ").split()]
b = [int(n) for n in input("Rectangle B: ").split()]
''',
       '''a = [int(n) for n in input("Rectangle A: ").split()]
b = [int(n) for n in input("Rectangle B: ").split()]
if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
    print("Overlap")
else:
    print("No overlap")
''',
       [("Overlapping corners", 'lines(run(["0 0 4 4", "2 2 6 6"]))[-1] == "Overlap"'),
        ("One inside the other, either way round", 'lines(run(["0 0 10 10", "2 2 3 3"]))[-1] == "Overlap" and lines(run(["2 2 3 3", "0 0 10 10"]))[-1] == "Overlap"'),
        ("A cross shape overlaps, though no corner is inside the other", 'lines(run(["0 4 10 6", "4 0 6 10"]))[-1] == "Overlap"'),
        ("Apart, or only touching, is no overlap", 'lines(run(["0 0 2 2", "3 3 5 5"]))[-1] == "No overlap" and lines(run(["0 0 2 2", "2 0 4 2"]))[-1] == "No overlap"')],
       hints=["Think about when they do NOT overlap: one is completely left of, right of, above or below the other.",
              "They overlap when the x ranges overlap and the y ranges overlap: `a[0] < b[2] and b[0] < a[2]` for x."],
       wrong=['''a = [int(n) for n in input("Rectangle A: ").split()]
b = [int(n) for n in input("Rectangle B: ").split()]
if a[0] <= b[0] <= a[2] and a[1] <= b[1] <= a[3]:
    print("Overlap")
else:
    print("No overlap")
'''],
       explain="Checking whether a corner is inside the other rectangle misses the cross shape. Games use this same test to see whether two sprites have collided."),

    Ex("Tomorrow's date", "stretch",
       """Write a program that asks for a date, the day, month and year, and prints the next day's date as day/month/year with no leading zeros. February has 29 days in a leap year: a year divisible by 4, except years divisible by 100 that are not divisible by 400.

```
Day: 28
Month: 2
Year: 2024
29/2/2024
```""",
       '''day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))
''',
       '''day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))
if month == 2:
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        days = 29
    else:
        days = 28
elif month in [4, 6, 9, 11]:
    days = 30
else:
    days = 31
day += 1
if day > days:
    day = 1
    month += 1
    if month > 12:
        month = 1
        year += 1
print(f"{day}/{month}/{year}")
''',
       [("An ordinary day: 15/6/2025 becomes 16/6/2025", 'lines(run(["15", "6", "2025"]))[-1] == "16/6/2025"'),
        ("Month ends: 30/4/2025 becomes 1/5/2025", 'lines(run(["30", "4", "2025"]))[-1] == "1/5/2025"'),
        ("Leap years: 28/2/2024 becomes 29/2/2024, and 29/2/2024 becomes 1/3/2024", 'lines(run(["28", "2", "2024"]))[-1] == "29/2/2024" and lines(run(["29", "2", "2024"]))[-1] == "1/3/2024"'),
        ("Century years: 1900 is not a leap year but 2000 is", 'lines(run(["28", "2", "1900"]))[-1] == "1/3/1900" and lines(run(["28", "2", "2000"]))[-1] == "29/2/2000"'),
        ("New Year: 31/12/1999 becomes 1/1/2000", 'lines(run(["31", "12", "1999"]))[-1] == "1/1/2000"')],
       hints=["First work out how many days this month has. Then add 1 to the day.",
              "If the day is now past the end of the month, go to day 1 of the next month, and past month 12 go to January of the next year."],
       wrong=['''day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))
if month == 2:
    if year % 4 == 0:
        days = 29
    else:
        days = 28
elif month in [4, 6, 9, 11]:
    days = 30
else:
    days = 31
day += 1
if day > days:
    day = 1
    month += 1
    if month > 12:
        month = 1
        year += 1
print(f"{day}/{month}/{year}")
'''],
       explain="The simple divisible by 4 rule gets 1900 wrong. The full Gregorian rule keeps the calendar in step with the Earth's orbit, which is about 365.2425 days."),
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
