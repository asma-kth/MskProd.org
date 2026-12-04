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

NO_BRANCH = 'count("If") + count("IfExp") + count("For") + count("While") == 0'

EXERCISES += [
    Ex("Coaches for a trip", "core",
       """A coach has a fixed number of seats. Write a program that asks how many people are going on a trip and how many seats each coach has, then prints how many coaches are needed and how many seats will be empty. Do not use `if`.

```
People: 130
Seats per coach: 50
3 coaches
20 empty seats
```""",
       '''people = int(input("People: "))
seats = int(input("Seats per coach: "))
''',
       '''people = int(input("People: "))
seats = int(input("Seats per coach: "))
coaches = (people + seats - 1) // seats
empty = coaches * seats - people
print(coaches, "coaches")
print(empty, "empty seats")
''',
       [("130 people, 50 seats: 3 coaches, 20 empty seats", 'nums(run(["130", "50"])) == [3, 20]'),
        ("100 people, 50 seats: 2 coaches, 0 empty seats", 'nums(run(["100", "50"])) == [2, 0]'),
        ("1 person, 50 seats: 1 coach, 49 empty seats", 'nums(run(["1", "50"])) == [1, 49]'),
        ("No if", NO_BRANCH)],
       hints=["`//` rounds down. Adding `seats - 1` before dividing makes it round up instead.",
              "Empty seats are all the seats on the coaches, take away the people."],
       wrong=['''people = int(input("People: "))
seats = int(input("Seats per coach: "))
coaches = people // seats + 1
print(coaches, "coaches")
print(coaches * seats - people, "empty seats")
'''],
       explain="`(people + seats - 1) // seats` rounds a division up using whole numbers only. Adding 1 to `people // seats` books a coach too many whenever the coaches are exactly full."),

    Ex("Distance between two points", "core",
       """Write a program that asks for the coordinates of two points, x1, y1, x2 and y2, which may be decimals, and prints the straight line distance between them, rounded to 2 decimal places. By Pythagoras, the distance is the square root of (x2 minus x1) squared plus (y2 minus y1) squared.

```
x1: 0
y1: 0
x2: 3
y2: 4
5.0
```""",
       '''x1 = float(input("x1: "))
y1 = float(input("y1: "))
x2 = float(input("x2: "))
y2 = float(input("y2: "))
''',
       '''x1 = float(input("x1: "))
y1 = float(input("y1: "))
x2 = float(input("x2: "))
y2 = float(input("y2: "))
distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print(round(distance, 2))
''',
       [("(0, 0) to (3, 4) is 5", 'nums(run(["0", "0", "3", "4"]))[-1] == 5'),
        ("`(-1, 2)` to `(3, -1)` is 5", 'nums(run(["-1", "2", "3", "-1"]))[-1] == 5'),
        ("(0, 0) to (1, 1) is 1.41", 'nums(run(["0", "0", "1", "1"]))[-1] == 1.41'),
        ("(1.5, 2.5) to (4, 6) is 4.3", 'nums(run(["1.5", "2.5", "4", "6"]))[-1] == 4.3')],
       hints=["Square with `** 2` and take a square root with `** 0.5`.",
              "Brackets matter: `(x2 - x1) ** 2`, not `x2 - x1 ** 2`."],
       wrong=['''x1 = float(input("x1: "))
y1 = float(input("y1: "))
x2 = float(input("x2: "))
y2 = float(input("y2: "))
print(round((x2 - x1 ** 2 + y2 - y1 ** 2) ** 0.5, 2))
'''],
       explain="Powers are worked out before subtraction, so without brackets only x1 and y1 would be squared."),

    Ex("Fuel for a journey", "core",
       """Write a program that asks for the length of a journey in miles, the car's miles per gallon, and the price of fuel in pence per litre, then prints the cost of the fuel in pounds with a pound sign and 2 decimal places. One gallon is 4.546 litres.

```
Miles: 150
Miles per gallon: 50
Pence per litre: 145
£19.78
```""",
       '''miles = float(input("Miles: "))
mpg = float(input("Miles per gallon: "))
pence = float(input("Pence per litre: "))
''',
       '''miles = float(input("Miles: "))
mpg = float(input("Miles per gallon: "))
pence = float(input("Pence per litre: "))
litres = miles / mpg * 4.546
cost = litres * pence / 100
print(f"£{cost:.2f}")
''',
       [("150 miles at 50 mpg and 145p a litre costs £19.78", 'lines(run(["150", "50", "145"]))[-1] == "£19.78"'),
        ("300 miles at 40 mpg and 152.9p a litre costs £52.13", 'lines(run(["300", "40", "152.9"]))[-1] == "£52.13"'),
        ("12 miles at 60 mpg and 139.9p a litre costs £1.27", 'lines(run(["12", "60", "139.9"]))[-1] == "£1.27"')],
       hints=["Gallons used are miles divided by miles per gallon. Multiply by 4.546 to get litres.",
              "Litres times pence per litre is the cost in pence: divide by 100 for pounds. `f\"£{cost:.2f}\"` shows 2 decimal places."],
       wrong=['''miles = float(input("Miles: "))
mpg = float(input("Miles per gallon: "))
pence = float(input("Pence per litre: "))
print(f"£{miles / mpg * 4.546 * pence:.2f}")
'''],
       explain="Keeping track of units, miles to gallons to litres to pence to pounds, is what makes this right. Forgetting the last step gives a bill a hundred times too big."),

    Ex("Mixed numbers", "core",
       """An improper fraction such as 17/5 can be written as a mixed number, 3 2/5. Write a program that asks for the numerator and the denominator and prints the mixed number in that form. The fraction is never a whole number.

```
Numerator: 17
Denominator: 5
3 2/5
```""",
       '''top = int(input("Numerator: "))
bottom = int(input("Denominator: "))
''',
       '''top = int(input("Numerator: "))
bottom = int(input("Denominator: "))
whole = top // bottom
left = top % bottom
print(f"{whole} {left}/{bottom}")
''',
       [("17/5 is 3 2/5", 'lines(run(["17", "5"]))[-1] == "3 2/5"'),
        ("22/7 is 3 1/7", 'lines(run(["22", "7"]))[-1] == "3 1/7"'),
        ("9/2 is 4 1/2", 'lines(run(["9", "2"]))[-1] == "4 1/2"'),
        ("101/10 is 10 1/10", 'lines(run(["101", "10"]))[-1] == "10 1/10"')],
       hints=["`top // bottom` is the whole number part and `top % bottom` is what is left over.",
              "An f string puts them together: `f\"{whole} {left}/{bottom}\"`."],
       wrong=['''top = int(input("Numerator: "))
bottom = int(input("Denominator: "))
print(f"{top / bottom} {top % bottom}/{bottom}")
'''],
       explain="`/` always gives a decimal, so 17 / 5 is 3.4. Whole number division, `//`, gives just the 3."),

    Ex("Fewest coins", "core",
       """Write a program that asks for an amount under 100 pence and prints how many 50p, 20p, 10p, 5p, 2p and 1p coins make it with the fewest coins, in that order, on one line separated by spaces. Do not use `if` or loops.

```
Pence: 99
1 2 0 1 2 0
```""",
       '''pence = int(input("Pence: "))
''',
       '''pence = int(input("Pence: "))
fifties = pence // 50
pence = pence % 50
twenties = pence // 20
pence = pence % 20
tens = pence // 10
pence = pence % 10
fives = pence // 5
pence = pence % 5
twos = pence // 2
ones = pence % 2
print(fifties, twenties, tens, fives, twos, ones)
''',
       [("99p is 1 2 0 1 2 0", 'nums(run(["99"])) == [1, 2, 0, 1, 2, 0]'),
        ("88p is one of every coin", 'nums(run(["88"])) == [1, 1, 1, 1, 1, 1]'),
        ("40p is two 20p coins", 'nums(run(["40"])) == [0, 2, 0, 0, 0, 0]'),
        ("7p is 0 0 0 1 1 0", 'nums(run(["7"])) == [0, 0, 0, 1, 1, 0]'),
        ("No if and no loops", NO_BRANCH)],
       hints=["Take as many 50p coins as fit with `pence // 50`, then keep what is left with `pence % 50`.",
              "Do the same two steps for each coin, biggest first."],
       wrong=['''pence = int(input("Pence: "))
print(pence // 50, pence // 20, pence // 10, pence // 5, pence // 2, pence)
'''],
       explain="Each coin works on what is left after the bigger coins, so the amount must be updated with `%` every time. Taking the biggest coin first always gives the fewest coins with British coins."),

    Ex("Binary up to 15", "stretch",
       """Write a program that asks for a whole number from 0 to 15 and prints it as 4 binary digits, such as `1101` for 13 and `0010` for 2. Do not use `bin()`, format codes for binary, `if` or loops: work out each bit with `//` and `%`.

```
Number: 13
1101
```""",
       '''n = int(input("Number: "))
''',
       '''n = int(input("Number: "))
eights = n // 8 % 2
fours = n // 4 % 2
twos = n // 2 % 2
ones = n % 2
print(f"{eights}{fours}{twos}{ones}")
''',
       [("13 is 1101", 'lines(run(["13"]))[-1] == "1101"'),
        ("2 is 0010, with its leading zeros", 'lines(run(["2"]))[-1] == "0010"'),
        ("0 is 0000 and 15 is 1111", 'lines(run(["0"]))[-1] == "0000" and lines(run(["15"]))[-1] == "1111"'),
        ("Works out the bits itself", 'not uses(r"\\bbin\\s*\\(", r"\\bformat\\s*\\(", r":0?\\d*b\\}") and ' + NO_BRANCH)],
       hints=["`n // 4 % 2` is the fours bit: dividing by 4 moves that bit to the end, and `% 2` keeps only it.",
              "Print the four bits side by side with one f string: `f\"{eights}{fours}{twos}{ones}\"`."],
       wrong=['''n = int(input("Number: "))
print(f"{n // 8}{n // 4}{n // 2}{n % 2}")
'''],
       explain="Without `% 2`, `n // 4` for 13 is 3, not a single bit. Dividing then taking the remainder is exactly how a computer picks out one bit."),

    Ex("Round to the nearest step", "stretch",
       """Write a program that asks for a whole number and a step, then prints the number rounded to the nearest multiple of the step, with exact halves rounding up: 37 to the nearest 5 is 35, and 35 to the nearest 10 is 40.

Do not use `round()` or `if`. Python's `round()` sends exact halves to the even number, so `round(2.5)` is 2: whole number arithmetic gives the rule you want.

```
Number: 113
Step: 25
125
```""",
       '''n = int(input("Number: "))
step = int(input("Step: "))
''',
       '''n = int(input("Number: "))
step = int(input("Step: "))
print((n + step // 2) // step * step)
''',
       [("37 to the nearest 5 is 35, and 38 is 40", 'nums(run(["37", "5"]))[-1] == 35 and nums(run(["38", "5"]))[-1] == 40'),
        ("Halves round up: 35 and 25 to the nearest 10 are 40 and 30", 'nums(run(["35", "10"]))[-1] == 40 and nums(run(["25", "10"]))[-1] == 30'),
        ("113 to the nearest 25 is 125, and 12 to the nearest 4 is 12", 'nums(run(["113", "25"]))[-1] == 125 and nums(run(["12", "4"]))[-1] == 12'),
        ("No round() and no if", 'not uses(r"\\bround\\s*\\(") and ' + NO_BRANCH)],
       hints=["`n // step * step` rounds down to a multiple of step.",
              "Add half a step first, `n + step // 2`, so anything from halfway up goes to the next multiple."],
       wrong=['''n = int(input("Number: "))
step = int(input("Step: "))
print(round(n / step) * step)
'''],
       explain="Rounding halves to even, called banker's rounding, stops totals drifting upwards, but it is not the rule taught in maths lessons."),

    Ex("A check digit", "stretch",
       """Product codes have 4 digits, then a check digit that catches typing mistakes. Multiply the 1st and 3rd digits by 3 and the 2nd and 4th by 1, and add them up. The check digit is the number that takes the total up to the next multiple of 10, or 0 if the total is already a multiple of 10.

Write a program that asks for the 4 digit code and prints all 5 digits. A code can start with 0. Work out the digits with `//` and `%`, without `str()`, `if` or loops.

```
Code: 4719
47199
```""",
       '''code = int(input("Code: "))
''',
       '''code = int(input("Code: "))
a = code // 1000
b = code // 100 % 10
c = code // 10 % 10
d = code % 10
total = 3 * a + b + 3 * c + d
check = (10 - total % 10) % 10
print(f"{code:04d}{check}")
''',
       [("4719 becomes 47199", 'lines(run(["4719"]))[-1] == "47199"'),
        ("9876 becomes 98768, and 1000 becomes 10007", 'lines(run(["9876"]))[-1] == "98768" and lines(run(["1000"]))[-1] == "10007"'),
        ("A total that is already a multiple of 10 gives 0: 5555 becomes 55550", 'lines(run(["5555"]))[-1] == "55550"'),
        ("A code starting with 0 keeps it: 0123 becomes 01230", 'lines(run(["0123"]))[-1] == "01230"'),
        ("Works out the digits with arithmetic", 'not uses(r"\\bstr\\s*\\(", r"\\[") and ' + NO_BRANCH)],
       hints=["The hundreds digit is `code // 100 % 10`: divide to bring it to the end, then keep the last digit.",
              "`(10 - total % 10) % 10` is 0 when the total is a multiple of 10. `f\"{code:04d}\"` keeps a leading zero."],
       wrong=['''code = int(input("Code: "))
a = code // 1000
b = code // 100 % 10
c = code // 10 % 10
d = code % 10
total = 3 * a + b + 3 * c + d
print(f"{code:04d}{10 - total % 10}")
'''],
       explain="Without the final `% 10`, a total of 40 gives a check digit of 10, which is two digits. Barcodes on food use this same weighting of 3 and 1."),

    Ex("Day of the week", "stretch",
       """Write a program that asks for a date, the day, month and year, and prints its day of the week as a number: 0 for Sunday, 1 for Monday, up to 6 for Saturday. Use this method, all whole number arithmetic:

- `a = (14 - month) // 12`
- `y = year - a`
- `m = month + 12 * a - 2`
- the answer is `(day + y + y // 4 - y // 100 + y // 400 + 31 * m // 12) % 7`

```
Day: 25
Month: 12
Year: 2025
4
```""",
       '''day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))
''',
       '''day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))
a = (14 - month) // 12
y = year - a
m = month + 12 * a - 2
print((day + y + y // 4 - y // 100 + y // 400 + 31 * m // 12) % 7)
''',
       [("25 December 2025 is a Thursday, 4", 'nums(run(["25", "12", "2025"]))[-1] == 4'),
        ("1 January 2000 is a Saturday, 6", 'nums(run(["1", "1", "2000"]))[-1] == 6'),
        ("29 February 2024 is a Thursday, 4", 'nums(run(["29", "2", "2024"]))[-1] == 4'),
        ("4 July 1776 is a Thursday, 4", 'nums(run(["4", "7", "1776"]))[-1] == 4'),
        ("No if and no loops", NO_BRANCH)],
       hints=["Type each line of the method exactly, with `//` for every division.",
              "`a` is 1 for January and February and 0 for the other months, so those two count as months 13 and 14 of the year before, without an `if`."],
       wrong=['''day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))
y = year
m = month - 2
print((day + y + y // 4 - y // 100 + y // 400 + 31 * m // 12) % 7)
'''],
       explain="This is a form of Zeller's congruence. Treating January and February as the end of the previous year puts the leap day last, which makes the formula work."),

    Ex("Years to double", "stretch",
       """Savings grow by a percentage rate each year. Write a program that asks for the rate and prints how many whole years it takes for the money to at least double. Do not use loops: after n years the money has been multiplied by (1 + rate / 100) ** n, and logarithms solve for n.

```
Rate: 7
11
```""",
       '''import math

rate = float(input("Rate: "))
''',
       '''import math

rate = float(input("Rate: "))
years = math.ceil(math.log(2) / math.log(1 + rate / 100))
print(years)
''',
       [("At 7% it takes 11 years, and at 10% it takes 8", 'nums(run(["7"]))[-1] == 11 and nums(run(["10"]))[-1] == 8'),
        ("At 1% it takes 70 years", 'nums(run(["1"]))[-1] == 70'),
        ("At 3.5% it takes 21 years, and at 100% just 1", 'nums(run(["3.5"]))[-1] == 21 and nums(run(["100"]))[-1] == 1'),
        ("No loops", 'count("For") + count("While") == 0')],
       hints=["Solve `(1 + r) ** n = 2`: `n = math.log(2) / math.log(1 + r)`, where `r` is the rate divided by 100.",
              "Part of a year is not enough, so round up with `math.ceil()`."],
       wrong=['''import math

rate = float(input("Rate: "))
print(round(math.log(2) / math.log(1 + rate / 100)))
'''],
       explain="At 7% the exact answer is 10.24 years, so after 10 years the money has not quite doubled. The rule of 72, 72 divided by the rate, gives a quick estimate."),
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
