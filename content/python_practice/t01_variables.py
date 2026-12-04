"""Practice 1: variables, operators and data types."""
from . import Ex, PTopic

EXERCISES = [
    Ex("Pocket money for a year", "warm",
       """Write a program that asks how many pounds of pocket money someone gets each week, as a whole number, and prints how much that is over a whole year of 52 weeks.

```
Pocket money each week: 5
260
```""",
       '''weekly = input("Pocket money each week: ")
# input() always gives back text: turn it into a whole number first

# then work out and print the total for 52 weeks
''',
       '''weekly = int(input("Pocket money each week: "))
yearly = weekly * 52
print(yearly)
''',
       [("Prints 260 for 5 pounds a week", 'nums(run(["5"]))[-1] == 260'),
        ("Prints 624 for 12 pounds a week", 'nums(run(["12"]))[-1] == 624'),
        ("Prints 0 for 0 pounds a week", 'nums(run(["0"]))[-1] == 0')],
       hints=["`int(\"5\")` turns the text \"5\" into the number 5.",
              "Multiply with `*`. Without `int()`, `\"5\" * 52` repeats the text 52 times instead."],
       wrong=['''weekly = input("Pocket money each week: ")
print(weekly * 52)
'''],
       explain="`input()` always returns text, so `int()` is needed before any sum. A multiplied string is repeated, which is why the wrong version prints 5555... ."),

    Ex("Celsius to Fahrenheit", "warm",
       """Write a program that asks for a temperature in degrees Celsius, which may be a decimal, and prints it in degrees Fahrenheit, rounded to 1 decimal place. To convert, multiply by 9, divide by 5, then add 32.

```
Celsius: 37
98.6
```""",
       '''celsius = float(input("Celsius: "))
# work out the Fahrenheit temperature

# print it rounded to 1 decimal place
''',
       '''celsius = float(input("Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print(round(fahrenheit, 1))
''',
       [("Prints 212 for 100 degrees Celsius", 'nums(run(["100"]))[-1] == 212'),
        ("Prints 98.6 for 37 degrees Celsius", 'nums(run(["37"]))[-1] == 98.6'),
        ("Prints minus 40 for minus 40 degrees Celsius", 'nums(run(["-40"]))[-1] == -40'),
        ("Works for a decimal temperature: 21.5 gives 70.7", 'nums(run(["21.5"]))[-1] == 70.7')],
       hints=["The formula in Python is `celsius * 9 / 5 + 32`. Multiplication and division happen before addition.",
              "`round(value, 1)` rounds to 1 decimal place."],
       explain="`float()` accepts decimals as well as whole numbers. Python follows the usual order of operations, so no brackets are needed."),

    Ex("Seconds into minutes", "warm",
       """Write a program that asks for a number of seconds, as a whole number, and prints how many whole minutes and how many seconds are left over, in that order.

```
Seconds: 150
2 minutes 30 seconds
```""",
       '''seconds = int(input("Seconds: "))
# // divides and throws away the remainder: 150 // 60 is 2
# % gives the remainder: 150 % 60 is 30
''',
       '''seconds = int(input("Seconds: "))
minutes = seconds // 60
left = seconds % 60
print(minutes, "minutes", left, "seconds")
''',
       [("150 seconds is 2 minutes 30 seconds", 'nums(run(["150"])) == [2, 30]'),
        ("59 seconds is 0 minutes 59 seconds", 'nums(run(["59"])) == [0, 59]'),
        ("3600 seconds is 60 minutes 0 seconds", 'nums(run(["3600"])) == [60, 0]')],
       hints=["`seconds // 60` is the number of whole minutes.",
              "`seconds % 60` is what is left over after taking out the whole minutes."],
       explain="`//` is integer division and `%` is the remainder. Together they split one number into two units, which you will use again and again."),

    Ex("Mean of three numbers", "core",
       """Write a program that asks for three whole numbers, one at a time, and prints their mean, rounded to 2 decimal places.

```
1
2
2
1.67
```""",
       '''a = int(input())
# ask for the other two numbers

# the mean is the total divided by how many numbers there are
''',
       '''a = int(input())
b = int(input())
c = int(input())
mean = (a + b + c) / 3
print(round(mean, 2))
''',
       [("The mean of 4, 5 and 6 is 5", 'nums(run(["4", "5", "6"]))[-1] == 5'),
        ("The mean of 1, 2 and 2 is 1.67", 'nums(run(["1", "2", "2"]))[-1] == 1.67'),
        ("The mean of 10, 0 and 0 is 3.33", 'nums(run(["10", "0", "0"]))[-1] == 3.33')],
       hints=["Brackets matter: `a + b + c / 3` only divides `c` by 3.",
              "`/` always gives a float, so 5 / 3 is 1.6666666666666667. Then round it."],
       wrong=['''a = int(input())
b = int(input())
c = int(input())
print(round(a + b + c / 3, 2))
'''],
       explain="Division happens before addition, so the brackets round the total are essential."),

    Ex("Rectangle measurements", "core",
       """Write a program that asks for the width and the height of a rectangle, which may be decimals, then prints its area on one line and its perimeter on the next.

```
Width: 4
Height: 2.5
10.0
13.0
```""",
       '''width = float(input("Width: "))
height = float(input("Height: "))
# print the area, then the perimeter, each on its own line
''',
       '''width = float(input("Width: "))
height = float(input("Height: "))
area = width * height
perimeter = 2 * (width + height)
print(area)
print(perimeter)
''',
       [("A 4 by 2.5 rectangle has area 10 and perimeter 13", 'nums(run(["4", "2.5"])) == [10, 13]'),
        ("A 3 by 3 square has area 9 and perimeter 12", 'nums(run(["3", "3"])) == [9, 12]'),
        ("The area and the perimeter are on separate lines", 'len(lines(run(["4", "2.5"]))) == 2')],
       hints=["The perimeter is the distance all the way round: two widths and two heights.",
              "Each `print()` starts a new line."],
       explain="Naming each result, `area` and `perimeter`, makes the program read like the problem it solves."),

    Ex("Sharing sweets", "core",
       """A bag of sweets is shared equally between some friends. Write a program that asks for the number of sweets, then the number of friends, and prints how many sweets each friend gets, then how many are left over.

```
Sweets: 23
Friends: 4
5
3
```""",
       '''sweets = int(input("Sweets: "))
friends = int(input("Friends: "))
# each friend's share, then the sweets left over
''',
       '''sweets = int(input("Sweets: "))
friends = int(input("Friends: "))
print(sweets // friends)
print(sweets % friends)
''',
       [("23 sweets between 4 friends: 5 each and 3 left over", 'nums(run(["23", "4"])) == [5, 3]'),
        ("30 sweets between 5 friends: 6 each and none left over", 'nums(run(["30", "5"])) == [6, 0]'),
        ("2 sweets between 3 friends: none each and 2 left over", 'nums(run(["2", "3"])) == [0, 2]')],
       hints=["This is the same idea as seconds into minutes: `//` then `%`."],
       explain="Whenever something is shared out in whole units, `//` gives each share and `%` gives what is left."),

    Ex("Even or odd, as a Boolean", "core",
       """Write a program that asks for a whole number and prints `True` if it is even and `False` if it is odd. Do it with a Boolean expression, without an `if`.

```
Number: 4
True
```""",
       '''number = int(input("Number: "))
# a comparison such as number > 3 is itself a value: True or False
''',
       '''number = int(input("Number: "))
is_even = number % 2 == 0
print(is_even)
''',
       [("Prints True for 4", 'lines(run(["4"]))[-1] == "True"'),
        ("Prints False for 7", 'lines(run(["7"]))[-1] == "False"'),
        ("Prints True for 0", 'lines(run(["0"]))[-1] == "True"'),
        ("Uses no if statement", 'count("If") == 0')],
       hints=["A number is even when the remainder after dividing by 2 is 0.",
              "`number % 2 == 0` is already `True` or `False`: store it in a variable or print it directly."],
       explain="A comparison produces a value of type `bool`. You can store it, print it, or combine it with `and`, `or` and `not`."),

    Ex("Compound interest", "challenge",
       """Money in a savings account earns interest every year, and each year's interest is added before the next is worked out. After n years, the balance is the starting amount times (1 + rate / 100) to the power n.

Write a program that asks for the starting amount, the yearly interest rate as a percentage, then the number of years, and prints the final balance rounded to 2 decimal places.

```
Amount: 1000
Rate: 5
Years: 3
1157.63
```""",
       '''amount = float(input("Amount: "))
rate = float(input("Rate: "))
years = int(input("Years: "))
# ** raises to a power: 2 ** 3 is 8
''',
       '''amount = float(input("Amount: "))
rate = float(input("Rate: "))
years = int(input("Years: "))
balance = amount * (1 + rate / 100) ** years
print(round(balance, 2))
''',
       [("1000 at 5 per cent for 3 years gives 1157.63", 'nums(run(["1000", "5", "3"]))[-1] == 1157.63'),
        ("500 at 2.5 per cent for 10 years gives 640.04", 'nums(run(["500", "2.5", "10"]))[-1] == 640.04'),
        ("After 0 years the balance is the starting amount", 'nums(run(["250", "4", "0"]))[-1] == 250')],
       hints=["The growth factor for 5 per cent is `1 + 5 / 100`, which is 1.05.",
              "`**` comes before `*` in the order of operations, but brackets round the growth factor are still needed."],
       wrong=['''amount = float(input("Amount: "))
rate = float(input("Rate: "))
years = int(input("Years: "))
print(round(amount * (1 + rate / 100 * years), 2))
'''],
       explain="The wrong version is simple interest: it adds the same amount every year. Compound interest multiplies, so the balance grows faster each year."),

    Ex("Digit sum without strings", "challenge",
       """Write a program that asks for a three digit whole number and prints the sum of its digits. Use `//` and `%` to pull the digits out: do not turn the number into text.

```
Number: 472
13
```""",
       '''number = int(input("Number: "))
# number % 10 is the last digit
# number // 10 removes the last digit
''',
       '''number = int(input("Number: "))
units = number % 10
tens = number // 10 % 10
hundreds = number // 100
print(hundreds + tens + units)
''',
       [("The digits of 472 add up to 13", 'nums(run(["472"]))[-1] == 13'),
        ("The digits of 100 add up to 1", 'nums(run(["100"]))[-1] == 1'),
        ("The digits of 999 add up to 27", 'nums(run(["999"]))[-1] == 27'),
        ("Does not turn the number into text", 'not uses(r"\\bstr\\s*\\(", r"\\bfor\\b", r"\\[")')],
       hints=["472 % 10 is 2, the units digit.",
              "472 // 10 is 47, and 47 % 10 is 7, the tens digit. 472 // 100 is 4."],
       explain="Dividing by 10 shifts every digit one place right, and the remainder after dividing by 10 is the units digit. Computers use the same trick to print numbers."),

    Ex("Arrival time", "challenge",
       """A flight leaves at a time on the 24 hour clock and lasts a number of minutes. Write a program that asks for the departure hour, the departure minute, then the flight time in minutes, and prints the arrival time as HH:MM, with a leading zero where needed. A flight can land after midnight.

```
Hour: 22
Minute: 30
Flight minutes: 150
01:00
```""",
       '''hour = int(input("Hour: "))
minute = int(input("Minute: "))
flight = int(input("Flight minutes: "))
# work in minutes since midnight, then wrap round with % (24 * 60)
# f"{n:02d}" prints n with at least 2 digits: 7 becomes 07
''',
       '''hour = int(input("Hour: "))
minute = int(input("Minute: "))
flight = int(input("Flight minutes: "))
total = (hour * 60 + minute + flight) % (24 * 60)
print(f"{total // 60:02d}:{total % 60:02d}")
''',
       [("22:30 plus 150 minutes lands at 01:00", 'lines(run(["22", "30", "150"]))[-1] == "01:00"'),
        ("09:05 plus 70 minutes lands at 10:15", 'lines(run(["9", "5", "70"]))[-1] == "10:15"'),
        ("23:59 plus 2 minutes lands at 00:01", 'lines(run(["23", "59", "2"]))[-1] == "00:01"'),
        ("A 25 hour flight from 12:00 lands at 13:00", 'lines(run(["12", "0", "1500"]))[-1] == "13:00"')],
       hints=["Turn the departure time into minutes since midnight: `hour * 60 + minute`. Add the flight.",
              "There are 1440 minutes in a day. `% 1440` wraps the total back into a single day, then `//` and `%` by 60 split it into hours and minutes."],
       explain="Converting to one unit, doing the sum, then converting back is far easier than adding hours and minutes separately and carrying."),
]

TOPIC = PTopic(
    slug="variables-operators-and-data-types",
    title="Variables, Operators and Data Types",
    short="Variables, input, conversion and the arithmetic operators, including // and %.",
    icon="i-play",
    blurb="Store values in variables, convert input into numbers, and use every arithmetic operator: the building blocks of every program you will write.",
    skills=["Storing values in variables with clear names", "Converting text with `int()` and `float()`",
            "The arithmetic operators, including `//`, `%` and `**`", "Rounding and formatting numbers",
            "Boolean expressions that are `True` or `False`"],
    revise=[("Variables and data types", "/python/variables-and-data-types/"),
            ("Input and operators", "/python/input-and-operators/")],
    minutes=60,
    reminder="""
### Variables and the four basic types

```python
age = 15            # int: a whole number
height = 1.68       # float: a number with a decimal point
name = "Sam"        # str: text
is_member = True    # bool: True or False
print(type(age), type(height), type(name), type(is_member))
```

### Input is always text

`input()` gives back a string, even when the user types digits, so convert it before doing any sums.

```python
text = "42"           # what input() would give you
number = int(text)    # now a whole number
print(number + 8)
print(float("2.5") * 2)
print("5" * 3)        # a string times a number repeats it
```

### Operators

| Operator | Meaning | Example | Result |
| `+`, `-`, `*` | add, subtract, multiply | `7 * 3` | 21 |
| `/` | divide, always gives a float | `7 / 2` | 3.5 |
| `//` | whole number division | `7 // 2` | 3 |
| `%` | remainder | `7 % 2` | 1 |
| `**` | power | `2 ** 5` | 32 |

```python
print(round(2 / 3, 2))      # 0.67
print(17 // 5, 17 % 5)      # 3 2
hours = 7
print(f"{hours:02d}:05")    # 07:05, a number padded to 2 digits
print(10 > 3, 4 == 5)       # comparisons are True or False
```
""",
    exercises=EXERCISES,
)
