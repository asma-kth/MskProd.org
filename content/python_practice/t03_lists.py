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
