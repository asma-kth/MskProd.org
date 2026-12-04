"""Practice 3: lists and arrays, in one, two and three dimensions."""
from . import Ex, PTopic

READ = '''numbers = [int(x) for x in input("Numbers: ").split()]
# that line turns "4 8 15" into the list [4, 8, 15]: the iteration topic explains how
'''

EXERCISES = [
    Ex("Shopping list", "warm",
       """Write a program that asks for a shopping list, all on one line with spaces between the items. Then it asks for one item to add and one item to take off. It prints the list in alphabetical order.

```
Items: milk bread eggs
Add: jam
Remove: milk
['bread', 'eggs', 'jam']
```""",
       '''items = input("Items: ").split()
add = input("Add: ")
remove = input("Remove: ")
# use the list methods append, remove and sort
''',
       '''items = input("Items: ").split()
add = input("Add: ")
remove = input("Remove: ")
items.append(add)
items.remove(remove)
items.sort()
print(items)
''',
       [("Adds jam, takes off milk and sorts the list", 'lines(run(["milk bread eggs", "jam", "milk"]))[-1] == "[\'bread\', \'eggs\', \'jam\']"'),
        ("Works for another list", 'lines(run(["tea sugar", "apples", "sugar"]))[-1] == "[\'apples\', \'tea\']"'),
        ("Uses the append method", 'uses(r"\\.append\\(")')],
       hints=["`items.append(add)` puts `add` on the end of the list.",
              "`items.remove(remove)` takes the first copy of that item out, and `items.sort()` puts the list in order."],
       explain="`append`, `remove` and `sort` change the list itself and give back nothing, so they are used on a line of their own."),

    Ex("Biggest, smallest and total", "warm",
       """Write a program that reads a list of whole numbers and prints the largest, then the smallest, then their total, each on its own line.

```
Numbers: 4 8 15 16 23 42
42
4
108
```""",
       READ,
       READ + '''print(max(numbers))
print(min(numbers))
print(sum(numbers))
''',
       [("Prints 42, 4 and 108 for 4 8 15 16 23 42", 'nums(run(["4 8 15 16 23 42"])) == [42, 4, 108]'),
        ("Works with negative numbers", 'nums(run(["-3 7 -10 2"])) == [7, -10, -4]'),
        ("Works with a single number", 'nums(run(["5"])) == [5, 5, 5]')],
       hints=["Python has built in functions for all three: `max()`, `min()` and `sum()`."],
       explain="Built in functions work on any list, however long, so the program never needs to know how many numbers there are."),

    Ex("Front, back and middle", "warm",
       """Write a program that reads a list of words, then prints the first word, the last word, then a list of every word except the first and the last.

```
Words: the quick brown fox jumps
the
jumps
['quick', 'brown', 'fox']
```""",
       '''words = input("Words: ").split()
# index 0 is the first item and index -1 is the last
''',
       '''words = input("Words: ").split()
print(words[0])
print(words[-1])
print(words[1:-1])
''',
       [("Prints the, then jumps", 'lines(run(["the quick brown fox jumps"]))[:2] == ["the", "jumps"]'),
        ("Prints the middle three words as a list", 'lines(run(["the quick brown fox jumps"]))[2] == "[\'quick\', \'brown\', \'fox\']"'),
        ("With two words the middle is an empty list", 'lines(run(["hello world"])) == ["hello", "world", "[]"]')],
       hints=["A negative index counts from the end: `words[-1]` is the last word.",
              "Slices work on lists just as on strings: `words[1:-1]` leaves out the first and the last."],
       explain="Indexing gives one item, and slicing gives a new, shorter list."),

    Ex("Mean and range", "core",
       """Write a program that reads a list of whole numbers and prints their mean, rounded to 2 decimal places, then their range: the largest take away the smallest.

```
Numbers: 3 7 7 19
9.0
16
```""",
       READ,
       READ + '''mean = sum(numbers) / len(numbers)
print(round(mean, 2))
print(max(numbers) - min(numbers))
''',
       [("The mean of 3 7 7 19 is 9 and the range is 16", 'nums(run(["3 7 7 19"])) == [9, 16]'),
        ("The mean of 1 2 2 is 1.67 and the range is 1", 'nums(run(["1 2 2"])) == [1.67, 1]'),
        ("Works for any number of values", 'nums(run(["10 20 30 40 50 60"])) == [35, 50]')],
       hints=["The mean is the total divided by how many there are: `sum(numbers) / len(numbers)`."],
       explain="`len()` makes the program work for a list of any length, instead of dividing by a fixed number."),

    Ex("Top three scores", "core",
       """Write a program that reads a list of scores and prints the three highest, from highest to lowest, as a list.

```
Numbers: 12 45 7 45 30 22
[45, 45, 30]
```""",
       READ,
       READ + '''top = sorted(numbers, reverse=True)[:3]
print(top)
''',
       [("Prints [45, 45, 30] for 12 45 7 45 30 22", 'lines(run(["12 45 7 45 30 22"]))[-1] == "[45, 45, 30]"'),
        ("Prints [9, 8, 7] for 1 9 2 8 3 7", 'lines(run(["1 9 2 8 3 7"]))[-1] == "[9, 8, 7]"'),
        ("Prints the whole list, sorted, when there are only two scores", 'lines(run(["4 10"]))[-1] == "[10, 4]"')],
       hints=["`sorted(numbers, reverse=True)` gives a new list from highest to lowest.",
              "Then slice off the first three with `[:3]`."],
       explain="`sorted()` gives back a new list and leaves the original alone, while `.sort()` changes the list itself."),

    Ex("Cinema seats", "core",
       """A small cinema has 3 rows of 4 seats, stored as a two dimensional list where 0 is a free seat and 1 is booked. Rows and seats are numbered from 1 for customers.

Write a program that asks for a row number and a seat number, books that seat, then prints each row of the cinema on its own line.

```
Row: 2
Seat: 3
[0, 0, 0, 0]
[0, 0, 1, 0]
[0, 0, 0, 0]
```""",
       '''seats = [[0, 0, 0, 0],
         [0, 0, 0, 0],
         [0, 0, 0, 0]]
row = int(input("Row: "))
seat = int(input("Seat: "))
# customers count from 1, but list indexes start at 0
''',
       '''seats = [[0, 0, 0, 0],
         [0, 0, 0, 0],
         [0, 0, 0, 0]]
row = int(input("Row: "))
seat = int(input("Seat: "))
seats[row - 1][seat - 1] = 1
print(seats[0])
print(seats[1])
print(seats[2])
''',
       [("Row 2 seat 3 books the third seat of the middle row", 'lines(run(["2", "3"])) == ["[0, 0, 0, 0]", "[0, 0, 1, 0]", "[0, 0, 0, 0]"]'),
        ("Row 1 seat 1 books the very first seat", 'lines(run(["1", "1"]))[0] == "[1, 0, 0, 0]"'),
        ("Row 3 seat 4 books the very last seat", 'lines(run(["3", "4"]))[2] == "[0, 0, 0, 1]"')],
       hints=["`seats[1]` is the whole second row, and `seats[1][2]` is the third seat in it.",
              "Take 1 off each number the customer types to get the index."],
       wrong=['''seats = [[0, 0, 0, 0],
         [0, 0, 0, 0],
         [0, 0, 0, 0]]
row = int(input("Row: "))
seat = int(input("Seat: "))
seats[row][seat] = 1
print(seats[0])
print(seats[1])
print(seats[2])
'''],
       explain="A two dimensional list is a list of rows. The first index picks the row and the second picks the item in it."),

    Ex("Row and column totals", "core",
       """A grid of 3 rows of 3 numbers is read one row per line. Write a program that then asks for a row number and a column number, each counted from 0, and prints the total of that row, then the total of that column.

```
1 2 3
4 5 6
7 8 9
Row: 1
Column: 2
15
18
```""",
       '''grid = [[int(x) for x in input().split()] for _ in range(3)]
row = int(input("Row: "))
col = int(input("Column: "))
# grid[row] is a whole row; a column has one item from each row
''',
       '''grid = [[int(x) for x in input().split()] for _ in range(3)]
row = int(input("Row: "))
col = int(input("Column: "))
print(sum(grid[row]))
print(grid[0][col] + grid[1][col] + grid[2][col])
''',
       [("Row 1 totals 15 and column 2 totals 18", 'nums(run(["1 2 3", "4 5 6", "7 8 9", "1", "2"]))[-2:] == [15, 18]'),
        ("Row 0 totals 6 and column 0 totals 12", 'nums(run(["1 2 3", "4 5 6", "7 8 9", "0", "0"]))[-2:] == [6, 12]'),
        ("Works for another grid", 'nums(run(["5 0 0", "0 5 0", "1 1 9", "2", "1"]))[-2:] == [11, 6]')],
       hints=["`sum(grid[row])` adds up a whole row.",
              "A column is `grid[0][col]`, `grid[1][col]` and `grid[2][col]`: the same position in each row."],
       explain="Rows are lists of their own, so they can be summed directly. Columns cut across the rows, so they need one item from each."),

    Ex("Diagonal win", "challenge",
       """A noughts and crosses board is read as three lines of three characters, such as `XOX`. Write a program that prints `True` if X has three in a line along either diagonal, and `False` if not. Use a Boolean expression, without an `if`.

```
XOO
OXO
OOX
True
```""",
       '''board = [input(), input(), input()]
# board[1][1] is the middle square: each row is a string
''',
       '''board = [input(), input(), input()]
down = board[0][0] == board[1][1] == board[2][2] == "X"
up = board[0][2] == board[1][1] == board[2][0] == "X"
print(down or up)
''',
       [("X down the main diagonal is a win", 'lines(run(["XOO", "OXO", "OOX"]))[-1] == "True"'),
        ("X up the other diagonal is a win", 'lines(run(["OOX", "OXO", "XOO"]))[-1] == "True"'),
        ("No diagonal line is not a win", 'lines(run(["XOX", "OOX", "XXO"]))[-1] == "False"'),
        ("A diagonal of O is not a win for X", 'lines(run(["OXX", "XOX", "XXO"]))[-1] == "False"')],
       hints=["Python lets you chain comparisons: `a == b == c == \"X\"` is True only when all four are equal.",
              "There are two diagonals: corners `[0][0]` to `[2][2]`, and `[0][2]` to `[2][0]`. Combine them with `or`."],
       explain="A list of strings is two dimensional too: the first index picks the row, the second the character."),

    Ex("A three dimensional building", "challenge",
       """A building has 2 floors, each with 2 rows of 3 rooms, and each room holds a number of people. The 12 numbers are read on one line, floor 0 first, row by row.

Build a three dimensional list called `building`, indexed as `building[floor][row][room]`. Then ask for a floor, a row and a room, each counted from 0, and print how many people are in that room, then how many are on that whole floor.

```
Rooms: 1 2 3 4 5 6 7 8 9 10 11 12
Floor: 1
Row: 0
Room: 2
9
57
```""",
       READ.replace("Numbers: ", "Rooms: ") + '''# build building from slices of numbers: numbers[0:3] is floor 0, row 0
''',
       READ.replace("Numbers: ", "Rooms: ") + '''building = [[numbers[0:3], numbers[3:6]],
            [numbers[6:9], numbers[9:12]]]
floor = int(input("Floor: "))
row = int(input("Row: "))
room = int(input("Room: "))
print(building[floor][row][room])
print(sum(building[floor][0]) + sum(building[floor][1]))
''',
       [("building is the right three dimensional list", 'ns(["1 2 3 4 5 6 7 8 9 10 11 12", "1", "0", "2"])["building"] == [[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]]'),
        ("Floor 1, row 0, room 2 holds 9, and floor 1 holds 57", 'nums(run(["1 2 3 4 5 6 7 8 9 10 11 12", "1", "0", "2"])) == [9, 57]'),
        ("Floor 0, row 1, room 0 holds 4, and floor 0 holds 21", 'nums(run(["1 2 3 4 5 6 7 8 9 10 11 12", "0", "1", "0"])) == [4, 21]'),
        ("Works for other numbers", 'nums(run(["0 0 0 0 0 5 2 2 2 2 2 2", "0", "1", "2"])) == [5, 5]')],
       hints=["Floor 0 is a list of two rows: `[numbers[0:3], numbers[3:6]]`. Floor 1 uses the next six numbers.",
              "A floor's total is the total of its two rows: `sum(building[floor][0]) + sum(building[floor][1])`."],
       explain="Each extra dimension is one more level of lists inside lists, and one more index to reach a single value."),

    Ex("Rotate a list", "challenge",
       """Rotating a list to the right by k places moves its last k items to the front. Write a program that reads a list of whole numbers and then k, and prints the rotated list. k can be bigger than the length of the list: rotating 5 items by 7 places is the same as rotating them by 2.

```
Numbers: 1 2 3 4 5
k: 2
[4, 5, 1, 2, 3]
```""",
       READ + '''k = int(input("k: "))
''',
       READ + '''k = int(input("k: "))
k = k % len(numbers)
rotated = numbers[len(numbers) - k:] + numbers[:len(numbers) - k]
print(rotated)
''',
       [("Rotating 1 2 3 4 5 by 2 gives [4, 5, 1, 2, 3]", 'lines(run(["1 2 3 4 5", "2"]))[-1] == "[4, 5, 1, 2, 3]"'),
        ("Rotating by 7 is the same as rotating by 2", 'lines(run(["1 2 3 4 5", "7"]))[-1] == "[4, 5, 1, 2, 3]"'),
        ("Rotating by 0 leaves the list alone", 'lines(run(["1 2 3 4 5", "0"]))[-1] == "[1, 2, 3, 4, 5]"'),
        ("Rotating by the length leaves the list alone", 'lines(run(["9 8 7", "3"]))[-1] == "[9, 8, 7]"')],
       hints=["`k % len(numbers)` turns a big k into one smaller than the length.",
              "The new list is the last k items followed by the rest: two slices joined with `+`."],
       wrong=[READ + '''k = int(input("k: "))
print(numbers[-k:] + numbers[:-k])
'''],
       explain="The wrong version breaks when k is 0 or a multiple of the length, because `numbers[-0:]` is the whole list. Working out the split point as `len(numbers) - k` avoids the problem."),
]

NO_BRANCH = 'count("If") + count("IfExp") + count("For") + count("While") == 0'

EXERCISES += [
    Ex("The canteen queue", "core",
       """Write a program that asks for the names in a queue, separated by spaces, then the name of someone who joins the back. The person at the front is then served. Print who was served, the queue that is left, and how many are waiting.

```
Queue: Ali Bea Cy
Joins: Dev
Ali is served
Bea Cy Dev
3 waiting
```""",
       '''queue = input("Queue: ").split()
''',
       '''queue = input("Queue: ").split()
queue.append(input("Joins: "))
served = queue.pop(0)
print(served, "is served")
print(" ".join(queue))
print(len(queue), "waiting")
''',
       [("Ali is served, leaving Bea Cy Dev", 'lines(run(["Ali Bea Cy", "Dev"])) == ["Ali is served", "Bea Cy Dev", "3 waiting"]'),
        ("A queue of one: Zed is served, leaving Amy", 'lines(run(["Zed", "Amy"])) == ["Zed is served", "Amy", "1 waiting"]'),
        ("Uses append and pop", 'uses(r"\\.append\\s*\\(") and uses(r"\\.pop\\s*\\(")')],
       hints=["`.append(name)` adds to the back and `.pop(0)` removes and returns the front.",
              "`\" \".join(queue)` turns the list back into one line of names."],
       wrong=['''queue = input("Queue: ").split()
queue.append(input("Joins: "))
served = queue.pop()
print(served, "is served")
print(" ".join(queue))
print(len(queue), "waiting")
'''],
       explain="`.pop()` with no position takes from the end, so the person who has only just joined would be served first."),

    Ex("Is it sorted?", "core",
       """Write a program that asks for some numbers and prints `True` or `False` for whether they are in ascending order, then `True` or `False` for whether they are in descending order. Equal neighbours are allowed in both.

```
Numbers: 1 2 2 5
True
False
```""",
       '''numbers = [int(x) for x in input("Numbers: ").split()]
''',
       '''numbers = [int(x) for x in input("Numbers: ").split()]
print(numbers == sorted(numbers))
print(numbers == sorted(numbers, reverse=True))
''',
       [("1 2 2 5 is ascending, not descending", 'lines(run(["1 2 2 5"])) == ["True", "False"]'),
        ("9 4 1 is descending, not ascending", 'lines(run(["9 4 1"])) == ["False", "True"]'),
        ("3 1 2 is neither", 'lines(run(["3 1 2"])) == ["False", "False"]'),
        ("A single number is both", 'lines(run(["7"])) == ["True", "True"]')],
       hints=["`sorted(numbers)` gives a sorted copy and leaves `numbers` alone.",
              "`sorted(numbers, reverse=True)` sorts from biggest to smallest."],
       wrong=['''numbers = [int(x) for x in input("Numbers: ").split()]
numbers.sort()
print(numbers == sorted(numbers))
print(numbers == sorted(numbers, reverse=True))
'''],
       explain="`.sort()` changes the list itself, so comparing it with a sorted copy afterwards is always True. `sorted()` makes a new list and keeps the original for comparing."),

    Ex("Count and position", "core",
       """Write a program that asks for some words, then a word that is always among them. Print how many times it appears, the position of its first appearance and the position of its last, counting from 0. Do not use loops.

```
Words: the cat sat on the mat the end
Find: the
3
0
6
```""",
       '''words = input("Words: ").split()
find = input("Find: ")
''',
       '''words = input("Words: ").split()
find = input("Find: ")
print(words.count(find))
print(words.index(find))
print(len(words) - 1 - words[::-1].index(find))
''',
       [("the appears 3 times, first at 0 and last at 6", 'nums(run(["the cat sat on the mat the end", "the"])) == [3, 0, 6]'),
        ("A word that appears once has the same first and last position", 'nums(run(["a b c d", "c"])) == [1, 2, 2]'),
        ("Works when the word is last", 'nums(run(["x y x", "x"])) == [2, 0, 2]'),
        ("No loops", 'count("For") + count("While") == 0')],
       hints=["`.count()` and `.index()` do the first two jobs.",
              "For the last position, search the reversed list, `words[::-1]`, and turn its position round: `len(words) - 1 - position`."],
       wrong=['''words = input("Words: ").split()
find = input("Find: ")
print(words.count(find))
print(words.index(find))
print(words[::-1].index(find))
'''],
       explain="A position found in the reversed list counts from the other end, so it has to be converted back before it means anything in the original list."),

    Ex("Every other item", "core",
       """Write a program that asks for some words and prints three lines: the words in even positions (0, 2, 4 and so on), the words in odd positions, then all the words in reverse order, each line with the words separated by spaces.

```
Words: a b c d e
a c e
b d
e d c b a
```""",
       '''words = input("Words: ").split()
''',
       '''words = input("Words: ").split()
print(" ".join(words[::2]))
print(" ".join(words[1::2]))
print(" ".join(words[::-1]))
''',
       [("a b c d e splits into a c e and b d", 'lines(run(["a b c d e"])) == ["a c e", "b d", "e d c b a"]'),
        ("An even number of words", 'lines(run(["red green blue pink"])) == ["red blue", "green pink", "pink blue green red"]'),
        ("No loops", 'count("For") + count("While") == 0')],
       hints=["A slice can have a step: `words[::2]` takes every second item from the start.",
              "`words[1::2]` starts from position 1, and a step of `-1` goes backwards."],
       wrong=['''words = input("Words: ").split()
print(" ".join(words[::2]))
print(" ".join(words[2::2]))
print(" ".join(words[::-1]))
'''],
       explain="The odd positions start at 1, not 2. A slice's three parts are start, stop and step, and any of them can be left out."),

    Ex("Swap the ends", "core",
       """Write a program that asks for some numbers, swaps the first and last, and prints the list separated by spaces. A list of one number stays as it is.

```
Numbers: 1 2 3 4
4 2 3 1
```""",
       '''numbers = input("Numbers: ").split()
''',
       '''numbers = input("Numbers: ").split()
numbers[0], numbers[-1] = numbers[-1], numbers[0]
print(" ".join(numbers))
''',
       [("1 2 3 4 becomes 4 2 3 1", 'lines(run(["1 2 3 4"]))[-1] == "4 2 3 1"'),
        ("Two numbers swap", 'lines(run(["8 9"]))[-1] == "9 8"'),
        ("One number stays the same", 'lines(run(["5"]))[-1] == "5"')],
       hints=["`a, b = b, a` swaps two variables in one line.",
              "The same works with list positions: `numbers[0], numbers[-1] = numbers[-1], numbers[0]`."],
       wrong=['''numbers = input("Numbers: ").split()
numbers[0] = numbers[-1]
numbers[-1] = numbers[0]
print(" ".join(numbers))
'''],
       explain="Doing it in two lines copies the last value over the first, then copies it straight back, losing the first value. Python works out the whole right hand side before assigning anything."),

    Ex("The median", "stretch",
       """The median is the middle value once the numbers are sorted. With an even count there are two middle values, and the median is their mean. Write a program that asks for some numbers and prints the median, without `if`: one formula works for both odd and even counts.

```
Numbers: 4 1 3 2
2.5
```""",
       '''numbers = [int(x) for x in input("Numbers: ").split()]
''',
       '''numbers = [int(x) for x in input("Numbers: ").split()]
ordered = sorted(numbers)
n = len(ordered)
print((ordered[(n - 1) // 2] + ordered[n // 2]) / 2)
''',
       [("The median of 4 1 3 2 is 2.5", 'nums(run(["4 1 3 2"]))[-1] == 2.5'),
        ("The median of 3 1 2 is 2", 'nums(run(["3 1 2"]))[-1] == 2'),
        ("The median of 10 2 38 23 38 23 21 is 23", 'nums(run(["10 2 38 23 38 23 21"]))[-1] == 23'),
        ("A single number is its own median", 'nums(run(["7"]))[-1] == 7'),
        ("No if", 'count("If") + count("IfExp") == 0')],
       hints=["For an odd count, `(n - 1) // 2` and `n // 2` are the same position.",
              "For an even count they are the two middle positions. Add the two values and halve."],
       wrong=['''numbers = [int(x) for x in input("Numbers: ").split()]
ordered = sorted(numbers)
print(ordered[len(ordered) // 2])
'''],
       explain="Taking just `n // 2` picks the upper of the two middle values. The median is often better than the mean because one huge value cannot drag it."),

    Ex("The missing number", "stretch",
       """The whole numbers from 1 to n have been written in some order, but one is missing. Write a program that asks for the numbers that are left and prints the missing one. Do not use `if`, loops or sorting: there is a formula for 1 + 2 + ... + n.

```
Numbers: 3 1 4
2
```""",
       '''numbers = [int(x) for x in input("Numbers: ").split()]
''',
       '''numbers = [int(x) for x in input("Numbers: ").split()]
n = len(numbers) + 1
print(n * (n + 1) // 2 - sum(numbers))
''',
       [("3 1 4 is missing 2", 'nums(run(["3 1 4"]))[-1] == 2'),
        ("1 2 3 4 5 6 8 is missing 7", 'nums(run(["1 2 3 4 5 6 8"]))[-1] == 7'),
        ("2 3 4 5 is missing 1, and 2 is missing 1", 'nums(run(["2 3 4 5"]))[-1] == 1 and nums(run(["2"]))[-1] == 1'),
        ("1 is missing 2", 'nums(run(["1"]))[-1] == 2'),
        ("No if, loops or sorting", 'not uses(r"\\bsorted\\s*\\(", r"\\.sort\\s*\\(") and ' + NO_BRANCH)],
       hints=["With one number missing, n is one more than the length of the list.",
              "1 + 2 + ... + n is `n * (n + 1) // 2`. The missing number is that total minus the total of the list."],
       wrong=['''numbers = [int(x) for x in input("Numbers: ").split()]
n = len(numbers)
print(n * (n + 1) // 2 - sum(numbers))
'''],
       explain="The formula is said to have been found by Gauss as a schoolboy: pair 1 with n, 2 with n minus 1, and so on. One pass to add up the list is all the work needed."),

    Ex("Rotate a grid", "stretch",
       """Write a program that asks for 9 numbers, row by row, as a 3 by 3 grid, then prints the grid turned 90 degrees clockwise, one row per line with the numbers separated by spaces. Do not use loops.

```
Numbers: 1 2 3 4 5 6 7 8 9
7 4 1
8 5 2
9 6 3
```""",
       '''numbers = input("Numbers: ").split()
grid = [numbers[0:3], numbers[3:6], numbers[6:9]]
''',
       '''numbers = input("Numbers: ").split()
grid = [numbers[0:3], numbers[3:6], numbers[6:9]]
turned = [[grid[2][0], grid[1][0], grid[0][0]],
          [grid[2][1], grid[1][1], grid[0][1]],
          [grid[2][2], grid[1][2], grid[0][2]]]
print(" ".join(turned[0]))
print(" ".join(turned[1]))
print(" ".join(turned[2]))
''',
       [("1 to 9 turns into 7 4 1 / 8 5 2 / 9 6 3", 'lines(run(["1 2 3 4 5 6 7 8 9"])) == ["7 4 1", "8 5 2", "9 6 3"]'),
        ("Letters turn the same way", 'lines(run(["a b c d e f g h i"])) == ["g d a", "h e b", "i f c"]'),
        ("No loops", 'count("For") + count("While") == 0')],
       hints=["The new first row is the old first column, read from the bottom up.",
              "So the new `turned[r][c]` is the old `grid[2 - c][r]`."],
       wrong=['''numbers = input("Numbers: ").split()
grid = [numbers[0:3], numbers[3:6], numbers[6:9]]
print(" ".join([grid[0][0], grid[1][0], grid[2][0]]))
print(" ".join([grid[0][1], grid[1][1], grid[2][1]]))
print(" ".join([grid[0][2], grid[1][2], grid[2][2]]))
'''],
       explain="Reading each column top to bottom swaps rows and columns, which is a transpose, a reflection rather than a turn. Image editors rotate photos this way, pixel by pixel."),

    Ex("Multiply two matrices", "stretch",
       """Write a program that asks for 8 numbers: a 2 by 2 matrix A, row by row, then a 2 by 2 matrix B. Print A times B as two rows of two numbers. Each entry is a row of A times a column of B: the top left is A[0][0] × B[0][0] + A[0][1] × B[1][0]. Do not use loops.

```
Numbers: 1 2 3 4 5 6 7 8
19 22
43 50
```""",
       '''n = [int(x) for x in input("Numbers: ").split()]
a = [[n[0], n[1]], [n[2], n[3]]]
b = [[n[4], n[5]], [n[6], n[7]]]
''',
       '''n = [int(x) for x in input("Numbers: ").split()]
a = [[n[0], n[1]], [n[2], n[3]]]
b = [[n[4], n[5]], [n[6], n[7]]]
c = [[a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
     [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]]]
print(c[0][0], c[0][1])
print(c[1][0], c[1][1])
''',
       [("1 2 3 4 times 5 6 7 8 is 19 22 / 43 50", 'nums(run(["1 2 3 4 5 6 7 8"])) == [19, 22, 43, 50]'),
        ("Times the identity matrix changes nothing", 'nums(run(["2 7 1 8 1 0 0 1"])) == [2, 7, 1, 8]'),
        ("The order matters: 5 6 7 8 times 1 2 3 4 is 23 34 / 31 46", 'nums(run(["5 6 7 8 1 2 3 4"])) == [23, 34, 31, 46]'),
        ("No loops", 'count("For") + count("While") == 0')],
       hints=["Entry `c[i][j]` is row i of A times column j of B: `a[i][0] * b[0][j] + a[i][1] * b[1][j]`.",
              "Write out all four entries, keeping i and j straight."],
       wrong=['''n = [int(x) for x in input("Numbers: ").split()]
a = [[n[0], n[1]], [n[2], n[3]]]
b = [[n[4], n[5]], [n[6], n[7]]]
print(a[0][0] * b[0][0], a[0][1] * b[0][1])
print(a[1][0] * b[1][0], a[1][1] * b[1][1])
'''],
       explain="Multiplying matching entries is not matrix multiplication. Real matrix multiplication combines rows with columns, which is why A times B and B times A usually differ."),

    Ex("The runner up", "stretch",
       """Write a program that asks for some numbers, always with at least two different values, and prints the second highest different value: for 5 9 9 3 that is 5, not 9. Do not use `if`, loops or sets. Sort, then use `.count()` to skip every copy of the highest value.

```
Numbers: 5 9 9 3
5
```""",
       '''numbers = [int(x) for x in input("Numbers: ").split()]
''',
       '''numbers = [int(x) for x in input("Numbers: ").split()]
ordered = sorted(numbers)
copies = ordered.count(ordered[-1])
print(ordered[-1 - copies])
''',
       [("5 9 9 3 gives 5", 'nums(run(["5 9 9 3"]))[-1] == 5'),
        ("7 7 7 2 7 gives 2", 'nums(run(["7 7 7 2 7"]))[-1] == 2'),
        ("4 8 6 gives 6, and 1 2 gives 1", 'nums(run(["4 8 6"]))[-1] == 6 and nums(run(["1 2"]))[-1] == 1'),
        ("No if, loops or sets", 'not uses(r"\\bset\\s*\\(", r"\\{") and ' + NO_BRANCH)],
       hints=["After sorting, the highest value and all its copies are at the end.",
              "If the highest value appears c times, the runner up is at position `-1 - c`."],
       wrong=['''numbers = [int(x) for x in input("Numbers: ").split()]
print(sorted(numbers)[-2])
'''],
       explain="`sorted(numbers)[-2]` is wrong whenever the highest value is repeated, which is exactly the case that is easy to forget when testing."),
]

TOPIC = PTopic(
    slug="lists-and-arrays",
    title="Lists and Arrays",
    short="List methods, slicing, and arrays in two and three dimensions.",
    icon="i-list",
    blurb="Store many values under one name: list methods, indexing and slicing, built in functions, and arrays in two and three dimensions, indexed by row, column and layer.",
    skills=["Creating lists and reading them from input", "The list methods `append`, `remove`, `sort` and friends",
            "Indexing and slicing lists, including from the end", "`len`, `sum`, `max`, `min` and `sorted`",
            "Two dimensional lists, indexed by row and column", "Three dimensional lists, built from slices"],
    revise=[("Lists", "/python/lists/"), ("Arrays, records and files", "/python/arrays-records-and-files/")],
    minutes=80,
    reminder="""
### Lists and their methods

```python
fruit = ["apple", "pear"]
fruit.append("kiwi")        # add to the end
fruit.insert(0, "fig")      # add at a position
fruit.remove("pear")        # take out the first copy
last = fruit.pop()          # take out and give back the last item
fruit.sort()                # put in order, changing the list
print(fruit, last, len(fruit))
print("fig" in fruit, fruit.index("fig"), fruit.count("apple"))
```

| Function | Gives back | Example |
| `len(a)` | how many items | `len([4, 7])` is 2 |
| `sum(a)`, `max(a)`, `min(a)` | the total, largest and smallest | `max([4, 7])` is 7 |
| `sorted(a)` | a new sorted list | `sorted([3, 1, 2])` |
| `a[1:3]`, `a[-1]` | a slice, the last item | `[5, 6, 7][1:]` is `[6, 7]` |

### Two and three dimensions

```python
grid = [[1, 2, 3],
        [4, 5, 6]]          # 2 rows of 3
print(grid[1][2])           # row 1, column 2: 6
grid[0][0] = 9              # change one item
print(grid[0], sum(grid[1]))

cube = [[[1, 2], [3, 4]],
        [[5, 6], [7, 8]]]   # 2 layers of 2 rows of 2
print(cube[1][0][1])        # layer 1, row 0, column 1: 6

words = "red green blue".split()    # split text into a list
print(words, " and ".join(words))
```
""",
    exercises=EXERCISES,
)
