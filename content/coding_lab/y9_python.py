"""Coding Lab, Year 9 Python: fifteen tasks, five for each lesson."""
from .model import C, H, Lab, PyTask, S

# --------------------------------------------------- Structuring a program
STRUCTURE = Lab(
    "python-structuring-a-program", "python-programming", "Structuring a program", 9, "python",
    lead="Give every job in a program a function of its own.",
    tasks=[
        PyTask(
            "Delivery cost",
            "Work out what it costs to send a parcel.",
            code='''
                def delivery«(weight)»:                          #@1
                    if weight <= 2:                              #@2
                        «return» 3.50
                    elif weight <= 10:                           #@3
                        return 6.00
                    else:
                        return 12.00

                kilos = float(input("Weight in kg: "))           #@4
                print("Delivery costs", delivery(kilos))         #@5
            ''',
            demo=["7"],
            steps=[
                S("Start a function called `delivery`: `weight` is the value it will be given."),
                S("A parcel up to 2 kg costs 3.50, and `return` sends that answer back."),
                S("Up to 10 kg costs 6.00, and anything heavier costs 12.00."),
                S("Go back to the edge for the main program, and ask how heavy the parcel is."),
                S("Call the function inside `print`, then run it.", run=[["1.5"], ["7"]]),
                S("On your own: write `express(weight)`, which returns `delivery(weight) + 5`, and print that price too.", code=False),
            ],
            checks=[
                C("Up to 2 kg costs 3.50", "Check `weight <= 2` first, so that 2 itself counts.",
                  type=["1"], gives=[["delivery(0.5)", 3.5], ["delivery(2)", 3.5]]),
                C("Up to 10 kg costs 6.00, and heavier costs 12.00", "Use `elif weight <= 10:` and then `else:`.",
                  type=["1"], gives=[["delivery(2.5)", 6], ["delivery(10)", 6], ["delivery(10.5)", 12]]),
                C("The main program prints the cost", "Give the answer to your function: `delivery(kilos)`.", type=["7"], has=[6]),
                C("`express` costs 5 more, and is printed too", "`express` can call `delivery` and add 5 to the answer.",
                  type=["7"], gives=[["express(1)", 8.5], ["express(20)", 17]], has=[11]),
            ],
            answer='''
                def delivery(weight):
                    if weight <= 2:
                        return 3.50
                    elif weight <= 10:
                        return 6.00
                    else:
                        return 12.00

                def express(weight):
                    return delivery(weight) + 5

                kilos = float(input("Weight in kg: "))
                print("Delivery costs", delivery(kilos))
                print("Express costs", express(kilos))
            ''',
            wrong=[
                ('def delivery(w):\n    if w < 2:\n        return 3.5\n    elif w <= 10:\n        return 6\n    return 12\n\nk = float(input("? "))\nprint(delivery(k))\nprint(delivery(k) + 5)', 1),
                ('def delivery(w):\n    if w <= 2:\n        return 3.5\n    elif w < 10:\n        return 6\n    return 12\n\nk = float(input("? "))\nprint(delivery(k))\nprint(delivery(k) + 5)', 2),
                ('def delivery(w):\n    if w <= 2:\n        return 3.5\n    elif w <= 10:\n        return 6\n    return 12\n\nk = float(input("? "))\ndelivery(k)', 3),
                ('def delivery(w):\n    if w <= 2:\n        return 3.5\n    elif w <= 10:\n        return 6\n    return 12\n\ndef express(w):\n    print(delivery(w) + 5)\n\nk = float(input("? "))\nprint(delivery(k))\nexpress(k)', 4),
            ]),
        PyTask(
            "League table",
            "Work out a football team's points and goal difference.",
            code='''
                def points(wins, draws):                      #@1
                    return wins * {{3}} + {{draws}}           #@2

                def ask(question):                            #@3
                    return {{int}}(input(question))

                wins = ask("How many wins? ")                 #@4
                draws = ask("How many draws? ")
                total = points({{wins}}, {{draws}})           #@5
                print("Points:", total)
            ''',
            demo=["5", "2", "12", "8"],
            steps=[
                S("This function is given two numbers: how many games were won, and how many were drawn."),
                S("A win is worth 3 points and a draw is worth 1: what goes in each gap?"),
                S("This one asks any question and gives back a whole number: which word is missing?"),
                S("Use `ask` twice in the main program."),
                S("Which two values does `points` need, and in which order?", run=["5", "2"]),
                S("On your own: write `goal_difference(scored, let_in)`, ask for both numbers, and print the answer.", code=False),
            ],
            checks=[
                C("5 wins and 2 draws make 17 points", "Multiply the wins by 3, then add the draws.",
                  type=[[["win"], "5"], [["draw"], "2"], [["scored", "for"], "12"], [["let", "against", "conceded", "in"], "8"]],
                  gives=[["points(5, 2)", 17], ["points(0, 4)", 4]], has=[17]),
                C("It works for another team", "Send the variables to `points` in the right order: wins, then draws.",
                  type=[[["win"], "3"], [["draw"], "6"], [["scored", "for"], "12"], [["let", "against", "conceded", "in"], "8"]], has=[15]),
                C("Scoring 12 and letting in 7 is a goal difference of 5", "Take the goals let in away from the goals scored, and return the answer.",
                  type=[[["win"], "1"], [["draw"], "1"], [["scored", "for"], "12"], [["let", "against", "conceded", "in"], "7"]],
                  gives=[["goal_difference(12, 7)", 5], ["goal_difference(3, 7)", -4]], has=[5]),
                C("Every question goes through `ask`", "Call `ask` four times, and keep `int(input())` inside that one function.",
                  uses={"own call": 6, "def": 3}),
            ],
            answer='''
                def points(wins, draws):
                    return wins * 3 + draws

                def goal_difference(scored, let_in):
                    return scored - let_in

                def ask(question):
                    return int(input(question))

                wins = ask("How many wins? ")
                draws = ask("How many draws? ")
                total = points(wins, draws)
                print("Points:", total)
                scored = ask("Goals scored? ")
                let_in = ask("Goals let in? ")
                print("Goal difference:", goal_difference(scored, let_in))
            ''',
            wrong=[
                ('def points(w, d):\n    return w * 2 + d\ndef ask(q):\n    return int(input(q))\nw = ask("Wins? ")\nd = ask("Draws? ")\nprint(points(w, d))', 1),
                ('def points(w, d):\n    return w * 3 + d\ndef ask(q):\n    return int(input(q))\nw = ask("Wins? ")\nd = ask("Draws? ")\nprint(points(5, 2))', 2),
                ('def points(w, d):\n    return w * 3 + d\ndef goal_difference(a, b):\n    return b - a\ndef ask(q):\n    return int(input(q))\nw = ask("Wins? ")\nd = ask("Draws? ")\nprint(points(w, d))\na = ask("Scored? ")\nb = ask("Let in? ")\nprint(goal_difference(a, b))', 3),
                ('def points(w, d):\n    return w * 3 + d\ndef goal_difference(a, b):\n    return a - b\nw = int(input("Wins? "))\nd = int(input("Draws? "))\nprint(points(w, d))\na = int(input("Scored? "))\nb = int(input("Let in? "))\nprint(goal_difference(a, b))', 4),
            ]),
        PyTask(
            "Boss battle",
            "Change a game's health system so that it plays fair.",
            example='''
                def hit(health, damage):
                    return health - damage

                health = 100
                health = hit(health, 30)
                print("Health:", health)
                health = hit(health, 90)
                print("Health:", health)
            ''',
            code='''
                def hit(health, damage):                    #@1
                    return health - damage                  #@1-2
                    left = health - damage                  #@3
                    if left < 0:
                        left = 0
                    return left

                def heal(health, amount):                   #@4
                    more = health + amount
                    if more > 100:
                        more = 100
                    return more

                def is_alive(health):                       #@5
                    return health > 0

                health = 100                                #@1
                health = hit(health, 30)
                print("Health:", health)
                health = heal(health, 50)                   #@4
                print("After a potion:", health)
                health = hit(health, 90)                    #@1
                print("Health:", health)
                print("Still alive:", is_alive(health))     #@5
            ''',
            steps=[
                S("Which two numbers will this print? Decide, then type it in.", code="example"),
                S("Run it: were you right, and what is wrong with the second number?", run=[], on="example"),
                S("Change `hit` so that health stops at 0: work out what is left, check it, then return it.", run=[]),
                S("Write `heal(health, amount)`, which never goes above 100, and use it between the two hits.", run=[]),
                S("Write `is_alive(health)`, which returns `True` if there is any health left, and print the answer.", run=[]),
            ],
            checks=[
                C("A hit never takes health below 0", "Use an `if` to change anything under 0 to 0, before you return it.",
                  gives=[["hit(100, 30)", 70], ["hit(20, 50)", 0], ["hit(30, 30)", 0]]),
                C("A potion never takes health above 100", "Use an `if` to change anything over 100 to 100, before you return it.",
                  gives=[["heal(40, 25)", 65], ["heal(90, 50)", 100]]),
                C("`is_alive` returns `True` or `False`", "`return health > 0` gives `True` or `False` by itself.",
                  gives=[["is_alive(1)", True], ["is_alive(0)", False]]),
                C("The main program uses all three functions", "Two hits, one potion, then the final check.", uses={"own call": 4, "def": 3}, has=[70, 100, 10]),
            ],
            wrong=[
                ('def hit(h, d):\n    return h - d\ndef heal(h, a):\n    return min(100, h + a)\ndef is_alive(h):\n    return h > 0\nh = 100\nh = hit(h, 30)\nprint(h)\nh = heal(h, 50)\nprint(h)\nh = hit(h, 90)\nprint(h, is_alive(h))', 1),
                ('def hit(h, d):\n    return max(0, h - d)\ndef heal(h, a):\n    return h + a\ndef is_alive(h):\n    return h > 0\nh = 100\nh = hit(h, 30)\nprint(h)\nh = heal(h, 50)\nprint(h)\nh = hit(h, 90)\nprint(h, is_alive(h))', 2),
                ('def hit(h, d):\n    return max(0, h - d)\ndef heal(h, a):\n    return min(100, h + a)\ndef is_alive(h):\n    return h >= 0\nh = 100\nh = hit(h, 30)\nprint(h)\nh = heal(h, 50)\nprint(h)\nh = hit(h, 90)\nprint(h, is_alive(h))', 3),
                ('def hit(h, d):\n    return max(0, h - d)\ndef heal(h, a):\n    return min(100, h + a)\ndef is_alive(h):\n    return h > 0\nh = 100\nh = hit(h, 30)\nprint(h)\nh = hit(h, 90)\nprint(h, is_alive(h))', 4),
            ]),
        PyTask(
            "Cinema booking",
            "Build a booking system that no answer can break.",
            code='''
                def get_number(question, low, high):                           #@1
                    while True:
                        answer = input(question)
                        if answer.isdigit() and low <= int(answer) <= high:
                            return int(answer)
                        print("Type a number from", low, "to", high)

                def ticket_price(age):                                         #@3
                    if age < 16:
                        return 6
                    return 10

                people = get_number("How many people? ", 1, 8)                 #@2
                total = 0                                                      #@4
                for person in range(people):
                    age = get_number("Age: ", 0, 120)
                    total = total + ticket_price(age)
                print("Total to pay:", total)                                  #@5
            ''',
            demo=["lots", "3", "12", "40", "15"],
            steps=[
                S("Write `get_number(question, low, high)`, which keeps asking until it gets a whole number from `low` to `high`, then returns it."),
                S("Use it in the main program to ask how many people are coming, from 1 to 8.", run=["lots", "9", "3"]),
                S("Write `ticket_price(age)`: under 16 costs 6 pounds, and everyone else pays 10."),
                S("Ask for each person's age, from 0 to 120, and add the price of their ticket to a total."),
                S("Print the total to pay.", run=["3", "12", "40", "15"]),
            ],
            checks=[
                C("Words and numbers out of range are refused", "Test `isdigit()` first, then check that the number is from `low` to `high`.",
                  tests=[{"type": ["lots", "0", "9", "2", "30", "200", "", "10"], "ends": True, "has": [16]}, {"type": ["8"] + ["20"] * 8, "ends": True, "has": [80]}]),
                C("Under 16 pays 6, and everyone else pays 10", "Use `age < 16`, so that a person who is 16 pays full price.",
                  type=["1", "30"], gives=[["ticket_price(15)", 6], ["ticket_price(16)", 10]]),
                C("The total is right for any group", "Start a total at 0 and add each ticket inside the loop.",
                  tests=[{"type": ["3", "12", "40", "15"], "has": [22]}, {"type": ["2", "70", "50"], "has": [20]}]),
                C("One function checks every number", "Call `get_number` for the people and for the ages.", uses={"def": 2, "own call": 3},
                  type=["1", "30"], gives=[["callable(get_number)", True]]),
            ],
            hints=[
                H("`while True:` repeats until a `return` ends the function.", '''
                    def get_answer(question):
                        while True:
                            answer = input(question)
                            if answer == "yes" or answer == "no":
                                return answer
                            print("Type yes or no.")
                '''),
                H("The words `low` and `high` are filled in each time you call it, so one function can check any range."),
            ],
            wrong=[
                ('def get_number(q, low, high):\n    n = int(input(q))\n    while n < low or n > high:\n        n = int(input(q))\n    return n\ndef ticket_price(a):\n    if a < 16:\n        return 6\n    return 10\nt = 0\nfor i in range(get_number("How many? ", 1, 8)):\n    t = t + ticket_price(get_number("Age: ", 0, 120))\nprint(t)', 1),
                ('def get_number(q, low, high):\n    while True:\n        a = input(q)\n        if a.isdigit() and low <= int(a) <= high:\n            return int(a)\ndef ticket_price(a):\n    if a <= 16:\n        return 6\n    return 10\nt = 0\nfor i in range(get_number("How many? ", 1, 8)):\n    t = t + ticket_price(get_number("Age: ", 0, 120))\nprint(t)', 2),
                ('def get_number(q, low, high):\n    while True:\n        a = input(q)\n        if a.isdigit() and low <= int(a) <= high:\n            return int(a)\ndef ticket_price(a):\n    if a < 16:\n        return 6\n    return 10\nn = get_number("How many? ", 1, 8)\nfor i in range(n):\n    t = ticket_price(get_number("Age: ", 0, 120))\nprint(t)', 3),
                ('def ticket_price(a):\n    if a < 16:\n        return 6\n    return 10\nn = input("How many? ")\nwhile not n.isdigit() or int(n) < 1 or int(n) > 8:\n    n = input("How many? ")\nt = 0\nfor i in range(int(n)):\n    a = input("Age: ")\n    while not a.isdigit() or int(a) > 120:\n        a = input("Age: ")\n    t = t + ticket_price(int(a))\nprint(t)', 4),
            ]),
        PyTask(
            "Dice battle",
            "Program a dice game where the first player to win 3 rounds is the champion.",
            code='''
                import random

                def roll():
                    return random.randint(1, 6)

                def round_winner(one, two):
                    if one > two:
                        return 1
                    if two > one:
                        return 2
                    return 0

                def show_score(one, two):
                    print("Score:", one, "to", two)

                score1 = 0
                score2 = 0
                while score1 < 3 and score2 < 3:
                    first = roll()
                    second = roll()
                    print("Rolls:", first, "and", second)
                    winner = round_winner(first, second)
                    if winner == 1:
                        score1 = score1 + 1
                    elif winner == 2:
                        score2 = score2 + 1
                    show_score(score1, score2)
                if score1 == 3:
                    print("Player 1 wins!")
                else:
                    print("Player 2 wins!")
            ''',
            random=[6, 2, 3, 3, 1, 5, 4, 2, 6, 5],
            steps=[
                S("Write `roll()`, which returns a random number from 1 to 6."),
                S("Write `round_winner(one, two)`, which returns `1` or `2` for the player with the higher roll, or `0` for a draw."),
                S("Write a third function that prints the score."),
                S("Play rounds until somebody has won 3, then print `Player 1 wins!` or `Player 2 wins!`"),
            ],
            checks=[
                C("`roll` gives a random number from 1 to 6", "Use `return random.randint(1, 6)`.",
                  uses={"import random": 1, "def": 1}, gives=[["roll() in range(1, 7)", True, "I called `roll()`, and it was not a number from 1 to 6."]] * 8),
                C("`round_winner` returns 1, 2 or 0", "Compare the two rolls with `>`, and return 0 if neither is higher.",
                  gives=[["round_winner(6, 2)", 1], ["round_winner(2, 6)", 2], ["round_winner(4, 4)", 0]]),
                C("The first player to win 3 rounds wins", "Keep going while both scores are under 3.",
                  tests=[{"random": [6, 1], "has": ["player 1 wins", 3], "hasnt": ["player 2 wins", 4, 5]},
                         {"random": [1, 6], "has": ["player 2 wins", 3], "hasnt": ["player 1 wins", 4, 5]},
                         {"random": [3, 3, 6, 1], "has": ["player 1 wins"], "hasnt": ["player 2 wins"]}]),
                C("At least three functions share the work", "Give rolling, choosing the winner and showing the score a function each.",
                  uses={"def": 3, "own call": 4}),
            ],
            hints=[
                H("`and` keeps a loop going only while both parts are true.", '''
                    lives = 3
                    time_left = 10
                    while lives > 0 and time_left > 0:
                        time_left = time_left - 5
                        print("Time left:", time_left)
                '''),
                H("Write and test one function at a time, with a line like `print(roll())`."),
            ],
            wrong=[
                ('import random\ndef roll():\n    return random.randint(7, 12)\ndef round_winner(a, b):\n    if a > b:\n        return 1\n    if b > a:\n        return 2\n    return 0\nprint(roll())', 1),
                ('import random\ndef roll():\n    return random.randint(1, 6)\ndef round_winner(a, b):\n    if a > b:\n        return 1\n    return 2\nprint(roll())', 2),
                ('import random\ndef roll():\n    return random.randint(1, 6)\ndef round_winner(a, b):\n    if a > b:\n        return 1\n    if b > a:\n        return 2\n    return 0\ndef show(a, b):\n    print(a, "to", b)\na = 0\nb = 0\nwhile a < 5 and b < 5:\n    w = round_winner(roll(), roll())\n    if w == 1:\n        a = a + 1\n    if w == 2:\n        b = b + 1\n    show(a, b)\nif a > b:\n    print("Player 1 wins")\nelse:\n    print("Player 2 wins")', 3),
                ('import random\ndef roll():\n    return random.randint(1, 6)\ndef round_winner(a, b):\n    if a > b:\n        return 1\n    if b > a:\n        return 2\n    return 0\na = 0\nb = 0\nwhile a < 3 and b < 3:\n    w = round_winner(roll(), roll())\n    if w == 1:\n        a = a + 1\n    if w == 2:\n        b = b + 1\n    print(a, "to", b)\nif a > b:\n    print("Player 1 wins")\nelse:\n    print("Player 2 wins")', 4),
            ]),
    ])

# --------------------------------------------- 2D lists and dictionaries
GRIDS = Lab(
    "python-2d-lists-and-dictionaries", "python-programming", "Lists, 2D lists and dictionaries", 9, "python",
    lead="Store a grid in a 2D list, and look things up by name in a dictionary.",
    tasks=[
        PyTask(
            "Cinema seats",
            "Make a seating plan for a small cinema and book some seats.",
            code='''
                seats = [«[»"O", "O", "O"«]»,          #@1
                         ["O", "X", "O"],
                         ["O", "O", "X"]]

                print("Middle seat:", seats[1][1])     #@2
                seats«[0][2]» = "X"                    #@3
                for row in seats:                      #@4
                    for seat in row:
                        print(seat, end=" ")
                    print()                            #@5
            ''',
            steps=[
                S("Make a list of three lists: each one is a row of seats, where O is free and X is taken."),
                S("Rows and columns both start at 0, so this prints the middle seat of the middle row.", run=[]),
                S("Book a seat by changing it to X: the row comes first, then the column."),
                S("Print the plan with a loop inside a loop: `end=\" \"` keeps the seats on one line.", run=[]),
                S("Move back one step and add an empty `print()`, which starts a new line after each row.", run=[]),
                S("On your own: add a fourth row to the list, and book two more seats.", code=False),
            ],
            checks=[
                C("There are at least four rows, all the same length", "Add another list of seats, with a comma between the rows.",
                  gives=[["len(seats) >= 4", True, "I counted the rows in `seats`."], ["len(set(len(row) for row in seats)) == 1", True, "One row is longer than another."]]),
                C("Three seats are booked by row and column", "Book a seat like this: `seats[0][2] = \"X\"`.",
                  code=r"(?s)(?:seats\s*\[\s*-?\d+\s*\]\s*\[\s*-?\d+\s*\]\s*=[^=].*?){3}"),
                C("A loop inside a loop prints every row on its own line", "The empty `print()` goes inside the first loop, but not inside the second.",
                  uses={"nested loop": 1}, shows=["' '.join(seats[0])", "' '.join(seats[1])", "' '.join(seats[-1])"], lines=5),
            ],
            answer='''
                seats = [["O", "O", "O"],
                         ["O", "X", "O"],
                         ["O", "O", "X"],
                         ["O", "O", "O"]]

                print("Middle seat:", seats[1][1])
                seats[0][2] = "X"
                seats[3][0] = "X"
                seats[3][1] = "X"
                for row in seats:
                    for seat in row:
                        print(seat, end=" ")
                    print()
            ''',
            wrong=[
                ('seats = [["O", "O", "O"],\n         ["O", "X", "O"],\n         ["O", "O", "X"]]\nprint(seats[1][1])\nseats[0][2] = "X"\nseats[0][1] = "X"\nseats[2][0] = "X"\nfor row in seats:\n    for seat in row:\n        print(seat, end=" ")\n    print()', 1),
                ('seats = [["O", "O", "X"], ["O", "X", "O"], ["O", "O", "X"], ["X", "X", "O"]]\nprint(seats[1][1])\nfor row in seats:\n    for seat in row:\n        print(seat, end=" ")\n    print()', 2),
                ('seats = [["O", "O"], ["O", "X"], ["O", "O"], ["O", "O"]]\nprint(seats[1][1])\nseats[0][1] = "X"\nseats[0][0] = "X"\nseats[2][0] = "X"\nfor row in seats:\n    for seat in row:\n        print(seat, end=" ")', 3),
            ]),
        PyTask(
            "Cafe menu",
            "Keep a cafe's prices in a dictionary and take an order.",
            code='''
                prices = {"tea": 1.20, "cake": 2.50, "juice": 1.80}    #@1

                print("A cake costs", prices[{{"cake"}}])              #@2
                prices["toast"] = {{1.50}}                             #@3
                for item in {{prices}}:                                #@4
                    print(item, "costs", prices[{{item}}])
                order = input("What would you like? ")                 #@5
                if order {{in}} prices:
                    print("That will be", prices[order])
                else:
                    print("Sorry, we do not sell that.")
            ''',
            demo=["cake"],
            steps=[
                S("A dictionary stores pairs: here each item is a key, and its price is the value."),
                S("Look up one price by its key: which key goes in the gap?"),
                S("Add toast to the menu, at a price you choose."),
                S("Loop through the menu to print each item with its price: work out both gaps.", run=[]),
                S("Take an order, and check that it is on the menu: which small word is missing?", run=[["cake"], ["pizza"]]),
            ],
            checks=[
                C("There are at least four things on the menu", "Add a new pair like this: `prices[\"toast\"] = 1.50`.",
                  type=["cake"], gives=[["len(prices) >= 4", True, "I counted the pairs in `prices`."]]),
                C("A loop prints every item with its price", "Inside the loop, print `item` and `prices[item]`.", uses={"for": 1},
                  type=["spaceship"], shows=["list(prices)[0]", "list(prices)[2]", "list(prices)[-1]", "prices[list(prices)[2]]", "prices[list(prices)[-1]]"]),
                C("Ordering `cake` gives its price", "Look up the answer in the dictionary: `prices[order]`.", type=["cake"], reply=[2.5]),
                C("Ordering something else gives a polite reply", "Check `if order in prices:` before you look up the price.",
                  tests=[{"type": ["spaceship"], "has": [""]}, {"differs": [["cake"], ["spaceship"]]}]),
            ],
            wrong=[
                ('prices = {"tea": 1.20, "cake": 2.50, "juice": 1.80}\nfor item in prices:\n    print(item, prices[item])\no = input("? ")\nif o in prices:\n    print(prices[o])\nelse:\n    print("Sorry")', 1),
                ('prices = {"tea": 1.20, "cake": 2.50, "juice": 1.80, "toast": 1}\nfor item in prices:\n    print(item)\no = input("? ")\nif o in prices:\n    print(prices[o])\nelse:\n    print("Sorry")', 2),
                ('prices = {"tea": 1.20, "cake": 2.50, "juice": 1.80, "toast": 1}\nfor item in prices:\n    print(item, prices[item])\no = input("? ")\nif o in prices:\n    print("Coming up")\nelse:\n    print("Sorry")', 3),
                ('prices = {"tea": 1.20, "cake": 2.50, "juice": 1.80, "toast": 1}\nfor item in prices:\n    print(item, prices[item])\no = input("? ")\nprint(prices[o])', 4),
            ]),
        PyTask(
            "Treasure island",
            "Change a map so that the player can dig for treasure.",
            example='''
                island = [["~", "~", "~", "~"],
                          ["~", "~", "~", "~"],
                          ["~", "~", "~", "~"]]
                island[1][2] = "X"
                for line in island:
                    for spot in line:
                        print(spot, end=" ")
                    print()
            ''',
            code='''
                island = [["~", "~", "~", "~"],              #@1
                          ["~", "~", "~", "~"],
                          ["~", "~", "~", "~"]]
                island[1][2] = "X"                           #@1-2
                row = int(input("Row to dig: "))             #@3-4
                col = int(input("Column to dig: "))
                island[row][col] = "X"
                if row == 2 and col == 1:                    #@4-4
                    print("Treasure!")
                else:
                    print("Just sand.")
                for line in island:                          #@1-4
                    for spot in line:
                        print(spot, end=" ")
                    print()
                for dig in range(3):                         #@5
                    row = int(input("Row to dig: "))
                    col = int(input("Column to dig: "))
                    island[row][col] = "X"
                    if row == 2 and col == 1:
                        print("Treasure!")
                    else:
                        print("Just sand.")
                    for line in island:
                        for spot in line:
                            print(spot, end=" ")
                        print()
            ''',
            demo=["0", "3", "2", "1", "1", "0"],
            steps=[
                S("Where on the map will the X appear? Sketch it, then type the program in.", code="example"),
                S("Run it: were you right? The row comes first, then the column.", run=[], on="example"),
                S("Now change it: ask the player for a row and a column, and put the X there.", run=["0", "3"]),
                S("The treasure is at row 2, column 1: print `Treasure!` if they dig there, and `Just sand.` if not.", run=["2", "1"]),
                S("Give the player 3 digs, and show the map after each one: a `for` loop goes round it all.", run=["0", "3", "2", "1", "1", "0"]),
            ],
            checks=[
                C("The X goes where the player digs", "Use both answers: `island[row][col] = \"X\"`.",
                  type=["0", "3", "1", "0", "2", "2"], gives=[["island[0][3]", "X"], ["island[1][0]", "X"], ["island[2][2]", "X"], ["island[1][2]", "~"]]),
                C("Only row 2, column 1 has the treasure", "Check the row and the column together, joined with `and`.",
                  tests=[{"type": ["0", "0", "2", "1", "0", "1"], "times": ["treasure", 1], "order": ["just sand", "treasure", "just sand"]},
                         {"type": ["1", "2", "0", "1", "2", "3"], "hasnt": ["treasure"], "times": ["just sand", 3]}]),
                C("The player has 3 digs", "Indent the digging inside `for dig in range(3):`.", type=["0", "0", "1", "1", "2", "2"], ends=True, asks=6),
                C("The map is shown after every dig", "The two loops that print the map belong inside the loop for the digs.",
                  type=["0", "0", "1", "1", "2", "2"], times=["~", 30]),
            ],
            wrong=[
                ('island = [["~"] * 4, ["~"] * 4, ["~"] * 4]\nfor d in range(3):\n    r = int(input("Row? "))\n    c = int(input("Column? "))\n    if r == 2 and c == 1:\n        print("Treasure!")\n    else:\n        print("Just sand.")\n    island[1][2] = "X"\n    for l in island:\n        for s in l:\n            print(s, end=" ")\n        print()', 1),
                ('island = [["~"] * 4, ["~"] * 4, ["~"] * 4]\nfor d in range(3):\n    r = int(input("Row? "))\n    c = int(input("Column? "))\n    island[r][c] = "X"\n    if r == 2 or c == 1:\n        print("Treasure!")\n    else:\n        print("Just sand.")\n    for l in island:\n        for s in l:\n            print(s, end=" ")\n        print()', 2),
                ('island = [["~"] * 4, ["~"] * 4, ["~"] * 4]\nfor d in range(2):\n    r = int(input("Row? "))\n    c = int(input("Column? "))\n    island[r][c] = "X"\n    if r == 2 and c == 1:\n        print("Treasure!")\n    else:\n        print("Just sand.")\n    for l in island:\n        for s in l:\n            print(s, end=" ")\n        print()', 3),
                ('island = [["~"] * 4, ["~"] * 4, ["~"] * 4]\nfor d in range(3):\n    r = int(input("Row? "))\n    c = int(input("Column? "))\n    island[r][c] = "X"\n    if r == 2 and c == 1:\n        print("Treasure!")\n    else:\n        print("Just sand.")\nfor l in island:\n    for s in l:\n        print(s, end=" ")\n    print()', 4),
            ]),
        PyTask(
            "Game backpack",
            "Build the backpack for an adventure game, where items can be picked up and used.",
            code='''
                bag = {"coin": 10, "potion": 2, "key": 1}        #@1

                def show_bag():                                  #@2
                    for item in bag:
                        print(item, "x", bag[item])

                def pick_up(item):                               #@3
                    if item in bag:
                        bag[item] = bag[item] + 1
                    else:
                        bag[item] = 1

                def use(item):                                   #@4
                    if item in bag and bag[item] > 0:
                        bag[item] = bag[item] - 1
                        print("You used 1", item)
                    else:
                        print("You have none left")

                show_bag()                                       #@2
                pick_up(input("Pick up: "))                      #@3
                show_bag()
                use(input("Use: "))                              #@4
                show_bag()
            ''',
            demo=["sword", "potion"],
            steps=[
                S("Make a dictionary called `bag` with three items, and how many of each you have."),
                S("Write `show_bag()`, which prints every item and its number, then call it.", run=[]),
                S("Write `pick_up(item)`: add 1 if it is in the bag already, or put it in with 1 if it is new. Ask, then show the bag.",
                  run=[["coin"], ["sword"]]),
                S("Write `use(item)`: take 1 away if there is at least one, or else say there are none left.", run=["sword", "potion"]),
                S("Test the awkward cases: use something you never had, and use your last key.", run=[["coin", "dragon"]], code=False),
            ],
            checks=[
                C("Picking up something you have adds 1", "Use `bag[item] = bag[item] + 1`.", type=["gem", "gem"],
                  gives=[["(bag.update(gem=2), pick_up('gem'), bag['gem'])[2]", 3, "I had 2 gems, picked up 1 more, and did not have 3."]]),
                C("Picking up something new puts 1 in the bag", "Check `if item in bag:`, and use `else` for new items.", type=["gem", "gem"],
                  gives=[["(bag.pop('gem', 0), pick_up('gem'), bag['gem'])[2]", 1, "I picked up my first gem, and it did not go in the bag."]]),
                C("Using an item takes 1 away, but never goes below 0", "Take 1 away only if `bag[item] > 0`.", type=["gem", "gem"],
                  gives=[["(bag.update(gem=2), use('gem'), bag['gem'])[2]", 1, "I had 2 gems, used 1, and did not have 1 left."],
                         ["(bag.update(gem=0), use('gem'), bag['gem'])[2]", 0, "I had 0 gems, used 1, and did not have 0."]]),
                C("Using something you never had does not crash it", "Check that the item is in the bag first.", type=["gem", "dragon"],
                  gives=[["(use('unicorn'), 'ok')[1]", "ok", "I used a unicorn, and the program stopped."]]),
                C("`show_bag` prints every item with its number", "Loop through `bag`, and print `item` and `bag[item]`.",
                  type=["ruby", "ruby"], shows=["list(bag)[0]", "list(bag)[1]", "list(bag)[2]", "bag[list(bag)[0]]"], uses={"def": 3, "for": 1}),
            ],
            hints=[
                H("This counts votes in a dictionary, and starts each new name at 1.", '''
                    votes = {"Ali": 2}
                    name = input("Vote for: ")
                    if name in votes:
                        votes[name] = votes[name] + 1
                    else:
                        votes[name] = 1
                    print(votes)
                '''),
                H("Test two things at once, in this order: is it in the bag, and is there more than 0?"),
            ],
            wrong=[
                ('bag = {"coin": 10, "potion": 2, "key": 1}\ndef show_bag():\n    for i in bag:\n        print(i, bag[i])\ndef pick_up(i):\n    bag[i] = 1\ndef use(i):\n    if i in bag and bag[i] > 0:\n        bag[i] = bag[i] - 1\nshow_bag()\npick_up(input("?"))\nuse(input("?"))\nshow_bag()', 1),
                ('bag = {"coin": 10, "potion": 2, "key": 1}\ndef show_bag():\n    for i in bag:\n        print(i, bag[i])\ndef pick_up(i):\n    if i in bag:\n        bag[i] = bag[i] + 1\ndef use(i):\n    if i in bag and bag[i] > 0:\n        bag[i] = bag[i] - 1\nshow_bag()\npick_up(input("?"))\nuse(input("?"))\nshow_bag()', 2),
                ('bag = {"coin": 10, "potion": 2, "key": 1}\ndef show_bag():\n    for i in bag:\n        print(i, bag[i])\ndef pick_up(i):\n    if i in bag:\n        bag[i] = bag[i] + 1\n    else:\n        bag[i] = 1\ndef use(i):\n    if i in bag:\n        bag[i] = bag[i] - 1\nshow_bag()\npick_up(input("?"))\nuse(input("?"))\nshow_bag()', 3),
                ('bag = {"coin": 10, "potion": 2, "key": 1}\ndef show_bag():\n    for i in bag:\n        print(i, bag[i])\ndef pick_up(i):\n    if i in bag:\n        bag[i] = bag[i] + 1\n    else:\n        bag[i] = 1\ndef use(i):\n    if bag[i] > 0:\n        bag[i] = bag[i] - 1\nshow_bag()\npick_up(input("?"))\nuse(input("?"))\nshow_bag()', 4),
                ('bag = {"coin": 10, "potion": 2, "key": 1}\ndef show_bag():\n    for i in bag:\n        print(i)\ndef pick_up(i):\n    if i in bag:\n        bag[i] = bag[i] + 1\n    else:\n        bag[i] = 1\ndef use(i):\n    if i in bag and bag[i] > 0:\n        bag[i] = bag[i] - 1\nshow_bag()\npick_up(input("?"))\nuse(input("?"))\nshow_bag()', 5),
            ]),
        PyTask(
            "Battleships",
            "Build a game of battleships against the computer.",
            code='''
                import random

                sea = []
                for i in range(5):
                    sea.append(["~", "~", "~", "~", "~"])
                ship_row = random.randint(0, 4)
                ship_col = random.randint(0, 4)

                def show_sea():
                    for row in sea:
                        for spot in row:
                            print(spot, end=" ")
                        print()

                def get_number(question):
                    while True:
                        answer = input(question)
                        if answer.isdigit() and int(answer) < 5:
                            return int(answer)
                        print("Type a number from 0 to 4.")

                shots = 0
                hit = False
                while not hit:
                    show_sea()
                    row = get_number("Row: ")
                    col = get_number("Column: ")
                    shots = shots + 1
                    if row == ship_row and col == ship_col:
                        hit = True
                        sea[row][col] = "X"
                    else:
                        sea[row][col] = "o"
                        print("Miss!")
                show_sea()
                print("Hit! Shots:", shots)
            ''',
            demo=["1", "3", "2", "2"], random=[2, 2],
            steps=[
                S("Make a 5 by 5 grid called `sea`, filled with `~`, and hide a ship at a random row and column from 0 to 4."),
                S("Keep asking for a row and a column until the ship is hit, and mark each miss on the grid with an `o`."),
                S("Refuse anything that is not a number from 0 to 4."),
                S("Show the grid before every shot, then print `Hit!` and the number of shots at the end."),
            ],
            checks=[
                C("The ship hides somewhere new each time", "Use `random.randint(0, 4)` for the row, and again for the column.",
                  tests=[{"uses": {"import random": 1}, "random": [2, 2], "type": ["2", "2"], "has": ["hit"]},
                         {"random": [4, 4], "type": ["4", "4"], "has": ["hit"]}]),
                C("It keeps asking until the ship is hit", "Loop until the row and the column both match the ship.",
                  random=[2, 2], type=["0", "2", "2", "0", "4", "4", "2", "2"], ends=True, reply=["hit"]),
                C("Every miss is marked with an `o`", "After a miss, use `sea[row][col] = \"o\"`: the row comes first.",
                  random=[2, 2], type=["0", "3", "4", "1", "2", "2"], gives=[["sea[0][3]", "o"], ["sea[4][1]", "o"], ["sea[3][0]", "~"]], times=["~ ~ ~", 12]),
                C("Words and numbers off the grid are refused", "Test `isdigit()` first, then check that the number is less than 5.",
                  random=[2, 2], type=[[["row"], "five"], [["row"], "9"], [["row"], "2"], [["col"], "5"], [["col"], "2"], [["col"], "2"]], reply=["hit"]),
                C("It counts the shots", "Add 1 to a count after each shot, but not for an answer you refuse.",
                  tests=[{"random": [2, 2], "type": ["0", "0", "4", "4", "1", "1", "2", "2"], "reply": [4]}, {"random": [2, 2], "type": ["2", "2"], "reply": [1]}]),
            ],
            hints=[
                H("A loop can build a grid one row at a time.", '''
                    grid = []
                    for i in range(3):
                        grid.append(["~", "~", "~"])
                    print(grid)
                '''),
                H("Start with a tiny 2 by 2 sea while you test, because it is much quicker to win."),
                H("Use your work from the last lab: a `get_number` function can check the row and the column."),
            ],
            wrong=[
                ('sea = []\nfor i in range(5):\n    sea.append(["~"] * 5)\nn = 0\nr = c = 9\nwhile r != 2 or c != 2:\n    for l in sea:\n        for s in l:\n            print(s, end=" ")\n        print()\n    r = int(input("Row? "))\n    c = int(input("Col? "))\n    n = n + 1\n    sea[r][c] = "o"\nprint("Hit!", n)', 1),
                ('import random\nsea = []\nfor i in range(5):\n    sea.append(["~"] * 5)\na = random.randint(0, 4)\nb = random.randint(0, 4)\nr = int(input("Row? "))\nc = int(input("Col? "))\nif r == a and c == b:\n    print("Hit! 1")\nelse:\n    print("Miss")', 2),
                ('import random\nsea = []\nfor i in range(5):\n    sea.append(["~"] * 5)\na = random.randint(0, 4)\nb = random.randint(0, 4)\nn = 0\nr = c = 9\nwhile r != a or c != b:\n    for l in sea:\n        for s in l:\n            print(s, end=" ")\n        print()\n    r = int(input("Row? "))\n    c = int(input("Col? "))\n    n = n + 1\n    sea[c][r] = "o"\nprint("Hit!", n)', 3),
                ('import random\nsea = []\nfor i in range(5):\n    sea.append(["~"] * 5)\na = random.randint(0, 4)\nb = random.randint(0, 4)\nn = 0\nr = c = 9\nwhile r != a or c != b:\n    for l in sea:\n        for s in l:\n            print(s, end=" ")\n        print()\n    r = int(input("Row? "))\n    c = int(input("Col? "))\n    n = n + 1\n    sea[r][c] = "o"\nprint("Hit!", n)', 4),
                ('import random\nsea = []\nfor i in range(5):\n    sea.append(["~"] * 5)\na = random.randint(0, 4)\nb = random.randint(0, 4)\nn = 0\nr = c = 9\nwhile r != a or c != b:\n    for l in sea:\n        for s in l:\n            print(s, end=" ")\n        print()\n    r = int(input("Row? "))\n    c = int(input("Col? "))\n    sea[r][c] = "o"\nprint("Hit!", n)', 5),
            ]),
    ])

# ---------------------------------------- Files and building a real program
RACE = "Amir,14.2\nBeth,13.5\nChen,15.1\nDana,13.9\n"

FILES = Lab(
    "python-files", "python-programming", "Files and building a real program", 9, "python",
    lead="Save data in a file, so your program remembers it next time.",
    tasks=[
        PyTask(
            "Secret diary",
            "Keep a diary that remembers every entry you write.",
            code='''
                entry = input("Dear diary: ")                #@1
                with open("diary.txt", «"a"») as file:       #@2
                    file.write(entry + «"\\n"»)               #@3
                print("My diary so far")                     #@4
                with open("diary.txt", «"r"») as file:       #@5
                    for line in file:
                        print("*", line.strip())
            ''',
            demo=["Monday", "I learned to use files."],
            steps=[
                S("Ask for today's diary entry."),
                S("Open a file called `diary.txt`: the `\"a\"` is for append, which adds to the end and keeps what is there."),
                S("Write the entry, with `\"\\n\"` to start a new line after it."),
                S("Go back to the edge and print a heading."),
                S("Open the file again with `\"r\"` for read, and print it line by line.", run=["I learned to use files."], files=True),
                S("Run it three times with three entries, and watch the file grow under the screen.",
                  run=["We won the match!"], given={"diary.txt": "I learned to use files.\nIt rained all day.\n"}, files=True, code=False),
                S("On your own: ask which day it is too, and write the day and the entry on the same line.", code=False),
            ],
            checks=[
                C("The entry is saved in `diary.txt`", "Use `file.write( )` inside the first `with`.",
                  type=[[["day", "date", "today", "when"], "Monday"], "We won the match"], file=["diary.txt", ["we won the match"]]),
                C("Old entries are kept", "Open the file with `\"a\"`, because `\"w\"` wipes it clean.",
                  files={"diary.txt": "Sunday I baked a cake\n"}, type=[[["day", "date", "today", "when"], "Monday"], "We won the match"],
                  file=["diary.txt", ["baked a cake", "won the match"]]),
                C("The whole diary is read back", "Loop through the file and print every line.",
                  files={"diary.txt": "Sunday I baked a cake\n"}, type=[[["day", "date", "today", "when"], "Monday"], "We won the match"],
                  has=["baked a cake", "won the match"]),
                C("Each entry has its own line, with the day", "Join them in one `write`: `day + \" \" + entry + \"\\n\"`.",
                  before=[[[["day", "date", "today", "when"], "Monday"], "We won the match"]], type=[[["day", "date", "today", "when"], "Tuesday"], "It rained"],
                  filelines=["diary.txt", [r"^\W*Monday\b.*We won the match\W*$", r"^\W*Tuesday\b.*It rained\W*$"]]),
            ],
            answer='''
                day = input("What day is it? ")
                entry = input("Dear diary: ")
                with open("diary.txt", "a") as file:
                    file.write(day + ": " + entry + "\\n")
                print("My diary so far")
                with open("diary.txt", "r") as file:
                    for line in file:
                        print("*", line.strip())
            ''',
            wrong=[
                ('day = input("Day? ")\nentry = input("Dear diary: ")\nprint(day, entry)', 1),
                ('day = input("Day? ")\nentry = input("Dear diary: ")\nwith open("diary.txt", "w") as f:\n    f.write(day + " " + entry + "\\n")\nwith open("diary.txt", "r") as f:\n    for l in f:\n        print(l)', 2),
                ('day = input("Day? ")\nentry = input("Dear diary: ")\nwith open("diary.txt", "a") as f:\n    f.write(day + " " + entry + "\\n")\nprint(entry)', 3),
                ('day = input("Day? ")\nentry = input("Dear diary: ")\nwith open("diary.txt", "a") as f:\n    f.write(day + " " + entry)\nwith open("diary.txt", "r") as f:\n    for l in f:\n        print(l)', 4),
            ]),
        PyTask(
            "High score file",
            "Save the best score in a file, so it is still there tomorrow.",
            files={"best.txt": "50\n"},
            code='''
                def load_best():                                   #@1
                    with open("best.txt", {{"r"}}) as file:
                        return int(file.read())

                def save_best(score):                              #@2
                    with open("best.txt", {{"w"}}) as file:
                        file.write({{str}}(score))

                best = load_best()                                 #@3
                print("Score to beat:", best)
                score = int(input("Your score: "))                 #@4
                if score {{>}} best:                               #@5
                    print("New high score!")
                    save_best(score)
                else:
                    print("Not this time.")
            ''',
            demo=["75"],
            steps=[
                S("The file `best.txt` holds the best score so far: which letter opens a file to read it?"),
                S("Saving swaps the old score for the new one: which letter does that, and which word turns a number into text?"),
                S("Load the best score and show it to the player.", run=[]),
                S("Ask for the player's score as a whole number."),
                S("When is it a new high score? Fill the gap, then run it.", run=[["40"], ["75"]], files=True),
                S("Run it again: the score to beat is now your own.", run=["60"], given={"best.txt": "75"}, code=False),
            ],
            checks=[
                C("It shows the score in the file", "Print `best` before you ask for the new score.",
                  tests=[{"files": {"best.txt": "50\n"}, "type": ["10"], "has": [50]}, {"files": {"best.txt": "320"}, "type": ["10"], "has": [320]}]),
                C("A higher score takes its place", "Open the file with `\"w\"`, so the new score wipes out the old one.",
                  files={"best.txt": "50\n"}, type=["75"], filelines=["best.txt", [r"^75$"]], filehasnt=["best.txt", [50]]),
                C("A lower score, or the same score, changes nothing", "Save only when `score > best`.",
                  tests=[{"files": {"best.txt": "50\n"}, "type": ["40"], "file": ["best.txt", [50]], "hasnt": ["new high score"]},
                         {"files": {"best.txt": "50\n"}, "type": ["50"], "file": ["best.txt", [50]], "hasnt": ["new high score"]}]),
                C("Two functions look after the file", "`load_best` reads it and `save_best` writes it.", uses={"def": 2, "own call": 2, "with": 2}),
            ],
            wrong=[
                ('def load_best():\n    with open("best.txt", "r") as f:\n        return int(f.read())\ndef save_best(s):\n    with open("best.txt", "w") as f:\n        f.write(str(s))\nb = load_best()\ns = int(input("? "))\nif s > b:\n    save_best(s)', 1),
                ('def load_best():\n    with open("best.txt", "r") as f:\n        return int(f.read())\ndef save_best(s):\n    with open("best.txt", "a") as f:\n        f.write(str(s))\nb = load_best()\nprint(b)\ns = int(input("? "))\nif s > b:\n    save_best(s)', 2),
                ('def load_best():\n    with open("best.txt", "r") as f:\n        return int(f.read())\ndef save_best(s):\n    with open("best.txt", "w") as f:\n        f.write(str(s))\nb = load_best()\nprint(b)\ns = int(input("? "))\nsave_best(s)', 3),
                ('with open("best.txt", "r") as f:\n    b = int(f.read())\nprint(b)\ns = int(input("? "))\nif s > b:\n    with open("best.txt", "w") as f:\n        f.write(str(s))', 4),
            ]),
        PyTask(
            "Sports day results",
            "Change a results program so that it finds the winner.",
            files={"results.txt": RACE},
            example='''
                with open("results.txt", "r") as file:
                    for line in file:
                        name, time = line.strip().split(",")
                        print(name, "took", time, "seconds")
            ''',
            code='''
                runners = 0                                          #@3
                best_time = 100                                      #@4
                best_name = ""
                with open("results.txt", "r") as file:               #@1
                    for line in file:
                        name, time = line.strip().split(",")
                        print(name, "took", time, "seconds")
                        runners = runners + 1                        #@3
                        if float(time) < best_time:                  #@4
                            best_time = float(time)
                            best_name = name
                print("Runners:", runners)                           #@3
                print("Winner:", best_name, "in", best_time)         #@4
                with open("winner.txt", "w") as file:                #@5
                    file.write(best_name + "," + str(best_time))
            ''',
            steps=[
                S("The file `results.txt` has a name and a time on each line: what will this print? Decide, then type it in.", code="example",
                  files=True, given=None),
                S("Run it: were you right?", run=[], on="example"),
                S("Now change it: count the runners, and print how many there were at the end.", run=[]),
                S("Find the fastest runner: remember the best name and time so far, and change them when a line beats them.", run=[]),
                S("Save the winner's name and time in a new file called `winner.txt`.", run=[], files=True),
            ],
            checks=[
                C("It counts the runners", "Start a count at 0 before the file is opened, and add 1 for every line.",
                  tests=[{"files": {"results.txt": RACE}, "has": [4]}, {"files": {"results.txt": RACE + "Eve,14.6\nFinn,16.3\nGus,14.9\n"}, "has": [7]}]),
                C("It finds the fastest runner", "The lowest time wins, so check `float(time) < best_time`.",
                  tests=[{"files": {"results.txt": RACE}, "times": ["beth", 2]}, {"files": {"results.txt": "Sam,20.5\nTia,22.0\nUma,19.1\n"}, "times": ["uma", 2]}]),
                C("Times are compared as numbers", "Use `float(time)`, because as text `10.4` comes before `9.8`.",
                  files={"results.txt": "Vic,10.4\nWes,9.8\nXia,11.2\n"}, times=["wes", 2]),
                C("The winner is saved in `winner.txt`", "Open `winner.txt` with `\"w\"` after the loop has finished.",
                  files={"results.txt": RACE}, file=["winner.txt", ["beth", 13.5]], filehasnt=["winner.txt", ["dana"]]),
            ],
            hints=[
                H("This finds the biggest number in a list by remembering the best so far.", '''
                    best = 0
                    for score in [30, 75, 60]:
                        if score > best:
                            best = score
                    print("Best:", best)
                '''),
                H("The fastest time is the smallest, so start `best_time` with a number bigger than any time."),
            ],
            wrong=[
                ('with open("results.txt", "r") as f:\n    for l in f:\n        n = 0\n        name, time = l.strip().split(",")\n        print(name, time)\n        n = n + 1\nprint("Runners:", n)', 1),
                ('b = 0\nw = ""\nn = 0\nwith open("results.txt", "r") as f:\n    for l in f:\n        name, time = l.strip().split(",")\n        print(name, time)\n        n = n + 1\n        if float(time) > b:\n            b = float(time)\n            w = name\nprint(n, "Winner:", w)', 2),
                ('b = "999"\nw = ""\nn = 0\nwith open("results.txt", "r") as f:\n    for l in f:\n        name, time = l.strip().split(",")\n        print(name, time)\n        n = n + 1\n        if time < b:\n            b = time\n            w = name\nprint(n, "Winner:", w)', 3),
                ('b = 999\nw = ""\nn = 0\nwith open("results.txt", "r") as f:\n    for l in f:\n        name, time = l.strip().split(",")\n        print(name, time)\n        n = n + 1\n        if float(time) < b:\n            b = float(time)\n            w = name\nprint(n, "Winner:", w)', 4),
            ]),
        PyTask(
            "To do list",
            "Build a to do list that keeps its jobs between runs.",
            code='''
                def load_jobs():                                 #@1
                    jobs = []
                    try:
                        with open("jobs.txt", "r") as file:
                            for line in file:
                                jobs.append(line.strip())
                    except FileNotFoundError:
                        print("Starting a new list.")
                    return jobs

                def save_jobs(jobs):                             #@4
                    with open("jobs.txt", "w") as file:
                        for job in jobs:
                            file.write(job + "\\n")

                jobs = load_jobs()                               #@2
                for job in jobs:
                    print("*", job)
                jobs.append(input("New job: "))                  #@3
                done = input("Which job is done? ")              #@5
                if done in jobs:
                    jobs.remove(done)
                save_jobs(jobs)                                  #@4
                print("Jobs to do:", len(jobs))
            ''',
            demo=["Walk the dog", "Feed the cat"],
            steps=[
                S("Write `load_jobs()`, which returns every line of `jobs.txt` in a list, or an empty list if there is no file yet."),
                S("In the main program, load the jobs and print them all.", run=[]),
                S("Ask for a new job, and add it to the list.", run=["Feed the cat"]),
                S("Write `save_jobs(jobs)`, which puts each job on a line of its own, and call it at the end.", run=["Feed the cat"], files=True),
                S("Before you save, ask which job is done, and remove it if it is in the list.",
                  run=["Walk the dog", "Feed the cat"], given={"jobs.txt": "Feed the cat\nPack my bag\n"}, files=True),
            ],
            checks=[
                C("It works the first time, when there is no file", "Put the reading inside `try:`, and catch `FileNotFoundError`.",
                  type=[[["done", "finished", "remove", "complete"], "zzz"], [["new", "add", "job"], "Feed the cat"]], file=["jobs.txt", ["feed the cat"]]),
                C("The jobs are still there next time", "Load the old jobs before you add a new one, then save the whole list.",
                  before=[[[["done", "finished", "remove", "complete"], "zzz"], [["new", "add", "job"], "Feed the cat"]]],
                  type=[[["done", "finished", "remove", "complete"], "zzz"], [["new", "add", "job"], "Walk the dog"]],
                  has=["feed the cat"], file=["jobs.txt", ["feed the cat", "walk the dog"]]),
                C("Every job has a line of its own", "Add `\"\\n\"` when you write a job, and use `strip()` when you read it.",
                  before=[[[["done", "finished", "remove", "complete"], "zzz"], [["new", "add", "job"], "Feed the cat"]]],
                  type=[[["done", "finished", "remove", "complete"], "zzz"], [["new", "add", "job"], "Walk the dog"]],
                  filelines=["jobs.txt", [r"^Feed the cat$", r"^Walk the dog$"]]),
                C("A finished job is taken off the list", "Use `jobs.remove(done)`, but only `if done in jobs`.",
                  files={"jobs.txt": "Feed the cat\nPack my bag\n"},
                  type=[[["done", "finished", "remove", "complete"], "Feed the cat"], [["new", "add", "job"], "Walk the dog"]],
                  filehasnt=["jobs.txt", ["feed the cat"]], file=["jobs.txt", ["pack my bag", "walk the dog"]]),
            ],
            hints=[
                H("`try` and `except` stop a missing file from ending your program.", '''
                    try:
                        with open("notes.txt", "r") as file:
                            print(file.read())
                    except FileNotFoundError:
                        print("There are no notes yet.")
                '''),
                H("Save with `\"w\"`, because you are writing the whole list again each time."),
            ],
            wrong=[
                ('def load_jobs():\n    jobs = []\n    with open("jobs.txt", "r") as f:\n        for l in f:\n            jobs.append(l.strip())\n    return jobs\njobs = load_jobs()\nprint(jobs)\njobs.append(input("New job: "))\nd = input("Done? ")\nif d in jobs:\n    jobs.remove(d)\nwith open("jobs.txt", "w") as f:\n    for j in jobs:\n        f.write(j + "\\n")', 1),
                ('jobs = []\nprint(jobs)\njobs.append(input("New job: "))\nd = input("Done? ")\nif d in jobs:\n    jobs.remove(d)\nwith open("jobs.txt", "w") as f:\n    for j in jobs:\n        f.write(j + "\\n")', 2),
                ('jobs = []\ntry:\n    with open("jobs.txt", "r") as f:\n        for l in f:\n            jobs.append(l.strip())\nexcept FileNotFoundError:\n    pass\nprint(jobs)\njobs.append(input("New job: "))\nd = input("Done? ")\nif d in jobs:\n    jobs.remove(d)\nwith open("jobs.txt", "w") as f:\n    for j in jobs:\n        f.write(j)', 3),
                ('jobs = []\ntry:\n    with open("jobs.txt", "r") as f:\n        for l in f:\n            jobs.append(l.strip())\nexcept FileNotFoundError:\n    pass\nprint(jobs)\njobs.append(input("New job: "))\nd = input("Done? ")\nwith open("jobs.txt", "w") as f:\n    for j in jobs:\n        f.write(j + "\\n")', 4),
            ]),
        PyTask(
            "Arcade leaderboard",
            "Build a leaderboard that saves every score and shows the top three.",
            code='''
                def load_scores():
                    scores = []
                    try:
                        with open("scores.txt", "r") as file:
                            for line in file:
                                name, points = line.strip().split(",")
                                scores.append([int(points), name])
                    except FileNotFoundError:
                        print("You are the first player!")
                    return scores

                def save_score(name, points):
                    with open("scores.txt", "a") as file:
                        file.write(name + "," + str(points) + "\\n")

                def get_points():
                    points = input("Your score: ")
                    while not points.isdigit():
                        points = input("Type a whole number: ")
                    return int(points)

                scores = load_scores()
                name = input("Your name: ")
                points = get_points()
                save_score(name, points)
                scores.append([points, name])
                scores.sort()
                scores.reverse()
                print("TOP THREE")
                for place in range(3):
                    if place < len(scores):
                        print(place + 1, scores[place][1], scores[place][0])
            ''',
            demo=["Zara", "80"], files={"scores.txt": "Leo,65\nMia,90\nKofi,100\nRuby,45\n"},
            steps=[
                S("Ask for the player's name and score, and add them to a file as one line."),
                S("Refuse a score that is not a whole number."),
                S("Read every score back from the file, and print the top three, best first."),
                S("Make sure it works the very first time, when there is no file."),
            ],
            checks=[
                C("A new score is saved with its name", "Open the file with `\"a\"`, and write the name, a comma, the score and `\"\\n\"`.",
                  type=[[["name", "who", "player"], "Zoe"], [["score", "points", "number"], "88"]], file=[None, ["zoe", 88]], has=["zoe"]),
                C("Scores from earlier games count too", "Read the whole file into a list before you print.",
                  before=[[[["name", "who", "player"], "Ann"], [["score", "points", "number"], "40"]], [[["name", "who", "player"], "Ben"], [["score", "points", "number"], "90"]]],
                  type=[[["name", "who", "player"], "Zoe"], [["score", "points", "number"], "60"]], order=["ben", "zoe", "ann"]),
                C("Only the top three are shown, best first", "Turn each score into a number with `int`, so that 100 beats 90.",
                  before=[[[["name", "who", "player"], n], [["score", "points", "number"], p]] for n, p in (("Ann", "40"), ("Ben", "90"), ("Cat", "70"), ("Dan", "100"))],
                  type=[[["name", "who", "player"], "Zoe"], [["score", "points", "number"], "80"]], order=["dan", "ben", "zoe"], hasnt=["ann", "cat"]),
                C("A score that is not a number is refused", "Keep asking while `not points.isdigit()`.",
                  type=[[["name", "who", "player"], "Zoe"], [["score", "points", "number"], "ten"], [["score", "points", "number"], "80"]], has=["zoe", 80], file=[None, [80]]),
            ],
            hints=[
                H("Put the points first in each small list, and Python can sort by them.", '''
                    scores = [[30, "Ali"], [75, "Bea"], [50, "Cal"]]
                    scores.sort()
                    scores.reverse()
                    print(scores[0])
                '''),
                H("`line.strip().split(\",\")` turns a line like `Zoe,88` into a name and a score."),
                H("Use `try` with `except FileNotFoundError`, as you did in the to do list."),
            ],
            wrong=[
                ('n = input("Name? ")\np = input("Score? ")\nwhile not p.isdigit():\n    p = input("Score? ")\nprint("1", n, p)', 1),
                ('n = input("Name? ")\np = input("Score? ")\nwhile not p.isdigit():\n    p = input("Score? ")\nwith open("s.txt", "w") as f:\n    f.write(n + "," + p + "\\n")\ns = []\nwith open("s.txt", "r") as f:\n    for l in f:\n        a, b = l.strip().split(",")\n        s.append([int(b), a])\ns.sort()\ns.reverse()\nfor x in s[:3]:\n    print(x[1], x[0])', 2),
                ('n = input("Name? ")\np = input("Score? ")\nwhile not p.isdigit():\n    p = input("Score? ")\nwith open("s.txt", "a") as f:\n    f.write(n + "," + p + "\\n")\ns = []\nwith open("s.txt", "r") as f:\n    for l in f:\n        a, b = l.strip().split(",")\n        s.append([b, a])\ns.sort()\ns.reverse()\nfor x in s[:3]:\n    print(x[1], x[0])', 3),
                ('n = input("Name? ")\np = int(input("Score? "))\nwith open("s.txt", "a") as f:\n    f.write(n + "," + str(p) + "\\n")\ns = []\nwith open("s.txt", "r") as f:\n    for l in f:\n        a, b = l.strip().split(",")\n        s.append([int(b), a])\ns.sort()\ns.reverse()\nfor x in s[:3]:\n    print(x[1], x[0])', 4),
            ]),
    ])

LABS = [STRUCTURE, GRIDS, FILES]
