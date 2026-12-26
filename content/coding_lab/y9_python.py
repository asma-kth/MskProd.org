"""Coding Lab, Year 9 Python: 21 tasks, seven for each lesson."""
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
                  type=[[["win"], "5"], [["draw"], "2"], [["score", "for"], "12"], [["let", "against", "conceded", "in"], "8"]],
                  gives=[["points(5, 2)", 17], ["points(0, 4)", 4]], has=[17]),
                C("It works for another team", "Send the variables to `points` in the right order: wins, then draws.",
                  type=[[["win"], "3"], [["draw"], "6"], [["score", "for"], "12"], [["let", "against", "conceded", "in"], "8"]], has=[15]),
                C("Scoring 12 and letting in 7 is a goal difference of 5", "Take the goals let in away from the goals scored, and return the answer.",
                  type=[[["win"], "1"], [["draw"], "1"], [["score", "for"], "12"], [["let", "against", "conceded", "in"], "7"]],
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
                C("The main program uses all three functions", "Two hits, one potion, then the final check.", uses={"own call": 4, "def": 3}, has=[70]),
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
                  tests=[{"type": ["lots", "0", "9", "2", "30", "200", "", "10"], "ends": True, "has": [16]}, {"type": ["8"] + ["20"] * 8, "ends": True, "has": [80]},
                         {"type": ["2", "0", "121", "120"], "ends": True, "has": [16]}]),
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
                  uses={"import random": 1, "def": 1}, gives=[["(lambda r: (min(r), max(r)) == (1, 6))([roll() for turn in range(300)])", True,
                                                               "I called `roll` 300 times, and the numbers did not go from 1 to 6."]]),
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
        PyTask(
            "Vending machine",
            "Program a machine that takes real coins, sells a snack and pays back the change.",
            code='''
                def show_items():                                       #@1
                    print("1 Water     80p")
                    print("2 Crisps    95p")
                    print("3 Flapjack 120p")

                def price_of(item):                                     #@2
                    if item == 1:
                        return 80
                    if item == 2:
                        return 95
                    return 120

                def get_item():                                         #@3
                    while True:
                        answer = input("Choose 1, 2 or 3: ")
                        if answer in ["1", "2", "3"]:
                            return int(answer)
                        print("That item is not here.")

                def get_coin():                                         #@4
                    while True:
                        answer = input("Coin: ")
                        if answer in ["5", "10", "20", "50", "100", "200"]:
                            return int(answer)
                        print("Coin returned.")

                def take_money(price):                                  #@5
                    paid = 0
                    while paid < price:
                        print("Still to pay:", price - paid)
                        paid = paid + get_coin()
                    return paid - price

                def give_change(amount):                                #@7
                    for coin in [100, 50, 20, 10, 5]:
                        while amount >= coin:
                            print("Coin back:", coin)
                            amount = amount - coin

                show_items()                                            #@1
                print(price_of(2))                                      #@2-2
                print("You chose", get_item())                          #@3-3
                print("You put in", get_coin())                         #@4-4
                print("Change:", take_money(95))                        #@5-5
                item = get_item()                                       #@6
                change = take_money(price_of(item))
                print("Here is your snack. Change:", change)
                give_change(change)                                     #@8
            ''',
            demo=["2", "50", "3", "100"],
            steps=[
                S("Write `show_items()`, which prints three snacks and their prices in pence. Under it, call it.", run=[]),
                S("Write `price_of(item)`, which returns 80, 95 or 120 for item 1, 2 or 3. Test it with item 2.", run=[],
                  code='''
                    def seats_in(room):
                        if room == 1:
                            return 30
                        return 60

                    print(seats_in(1))
                  '''),
                S("Write `get_item()`, which keeps asking until it gets 1, 2 or 3, then returns it as an `int`. Test it.", run=["9", "two", "2"],
                  code='''
                    def get_day():
                        while True:
                            answer = input("Day, 1 to 3: ")
                            if answer in ["1", "2", "3"]:
                                return int(answer)
                            print("Not a day.")
                  '''),
                S("Write `get_coin()` in the same way: it takes only 5, 10, 20, 50, 100 and 200 pence.", run=["3", "50"]),
                S("Write `take_money(price)`: while there is still money to pay, take another coin, then return the change. Test it with 95.", run=["50", "20", "50"]),
                S("Take the tests out, and join it all up: get an item, take the money for it, and say what the change is.", run=["2", "50", "3", "50"]),
                S("Write `give_change(amount)`: go through the coins from big to small, and use each one while it still fits.",
                  code='''
                    def bag_up(apples):
                        for size in [12, 6, 1]:
                            while apples >= size:
                                print("Bag of", size)
                                apples = apples - size

                    bag_up(20)
                  '''),
                S("Call `give_change` at the end of the main program.", run=["2", "50", "3", "100"]),
            ],
            checks=[
                C("`price_of` returns 80, 95 and 120", "Use an `if` for each item, and `return` the price as a number.",
                  type=["1", "100"], gives=[["price_of(1)", 80], ["price_of(2)", 95], ["price_of(3)", 120]]),
                C("Items and coins that are not real are refused", "Test the answer with `in` and a list of what is allowed, before you use `int`.",
                  type=["7", "two", "2", "3", "", "fifty", "100"], ends=True, has=[5]),
                C("It asks for coins until there is enough, then works out the change", "Keep a total of what has been paid, and loop while it is less than the price.",
                  tests=[{"type": ["2", "50", "20", "50"], "ends": True, "has": [25]}, {"type": ["1", "50", "20", "10"], "ends": True}]),
                C("The change comes back in as few coins as possible", "Start with the biggest coin, and use it while the amount is at least that much.",
                  tests=[{"type": ["1", "200"], "last": True, "order": ["100", "20"], "hasnt": [50, 10]},
                         {"type": ["2", "50", "200"], "last": True, "order": ["155", "100", "50", "5"], "hasnt": [20, 10]},
                         {"type": ["1", "50", "20", "20"], "last": True, "has": [10], "hasnt": [5]}]),
                C("Six functions share the work", "Showing, pricing, asking twice, paying and giving change have a function each.",
                  uses={"def": 6, "return": 4, "own call": 6}),
            ],
            hints=[
                H("Work in pence, so that every number is whole. One pound is 100."),
                H("`take_money` calls `get_coin` inside its loop, so one function does part of another one's job."),
            ],
            right=['def show():\n    print("Water, crisps, flapjack")\ndef price_of(i):\n    return [80, 95, 120][i - 1]\ndef ask(q, ok):\n    a = input(q)\n    while a not in ok:\n        a = input(q)\n    return int(a)\ndef item():\n    return ask("Item? ", ["1", "2", "3"])\n'
                   'def pay(p):\n    t = 0\n    while t < p:\n        t += ask("Coin? ", ["5", "10", "20", "50", "100", "200"])\n    return t - p\ndef back(a):\n    print("Change", a)\n    for c in [200, 100, 50, 20, 10, 5]:\n        for n in range(a // c):\n            print(c)\n        a = a % c\n'
                   'show()\nback(pay(price_of(item())))'],
            wrong=[
                ('def price_of(i):\n    print([80, 95, 120][i - 1])\ni = int(input("Item? "))\nprice_of(i)\nc = input("Coin? ")', 1),
                ('def price_of(i):\n    return [80, 95, 120][i - 1]\ni = int(input("Item? "))\nt = 0\nwhile t < price_of(i):\n    t = t + int(input("Coin? "))\nprint("Change", t - price_of(i))', 2),
                ('def price_of(i):\n    return [80, 95, 120][i - 1]\ni = int(input("Item? "))\nt = int(input("Coin? "))\nprint("Change", t - price_of(i))', 3),
                ('def price_of(i):\n    return [80, 95, 120][i - 1]\ni = int(input("Item? "))\nt = 0\nwhile t < price_of(i):\n    t = t + int(input("Coin? "))\nc = t - price_of(i)\nprint("Change", c)\nfor x in [5, 10, 20, 50, 100]:\n    while c >= x:\n        print(x)\n        c = c - x', 4),
                ('def price_of(i):\n    return [80, 95, 120][i - 1]\ni = input("Item? ")\nwhile i not in ["1", "2", "3"]:\n    i = input("Item? ")\ni = int(i)\nt = 0\nwhile t < price_of(i):\n    c = input("Coin? ")\n    if c in ["5", "10", "20", "50", "100", "200"]:\n        t = t + int(c)\n'
                 'c = t - price_of(i)\nprint("Change", c)\nfor x in [100, 50, 20, 10, 5]:\n    while c >= x:\n        print(x)\n        c = c - x', 5),
            ]),
        PyTask(
            "Secret code machine",
            "Build a machine that hides a message by sliding every letter along the alphabet, and gets it back again.",
            code='''
                ALPHABET = "abcdefghijklmnopqrstuvwxyz"

                def shift(letter, key):
                    if letter not in ALPHABET:
                        return letter
                    place = (ALPHABET.index(letter) + key) % 26
                    return ALPHABET[place]

                def encrypt(message, key):
                    secret = ""
                    for letter in message.lower():
                        secret = secret + shift(letter, key)
                    return secret

                def decrypt(secret, key):
                    return encrypt(secret, 26 - key)

                def crack(secret):
                    for key in range(1, 26):
                        print(key, decrypt(secret, key))

                def get_key():
                    while True:
                        answer = input("Key, 1 to 25: ")
                        if answer.isdigit() and 1 <= int(answer) <= 25:
                            return int(answer)
                        print("Type a whole number from 1 to 25.")

                job = input("encrypt, decrypt or crack? ")
                message = input("Message: ")
                if job == "encrypt":
                    print("Result:", encrypt(message, get_key()))
                elif job == "decrypt":
                    print("Result:", decrypt(message, get_key()))
                else:
                    crack(message)
            ''',
            demo=["encrypt", "meet me at 5", "30", "3"],
            steps=[
                S("Write `shift(letter, key)`: it returns the letter that many places along the alphabet, and goes round from `z` to `a`."),
                S("Anything that is not a letter, such as a space or a number, comes back unchanged."),
                S("Write `encrypt(message, key)`, which shifts every letter and returns the whole message, and `decrypt(secret, key)`, which undoes it."),
                S("The key must be a whole number from 1 to 25: keep asking until it is."),
                S("Ask which job to do: `encrypt` or `decrypt` asks for a message and a key, then prints the result."),
                S("The last job is `crack`, for when the key is lost: print all 25 keys, each with the message it gives."),
            ],
            checks=[
                C("`shift` moves a letter along, and round from `z` to `a`", "Find its place with `index`, add the key, then use `% 26` to go round.",
                  type=["encrypt", [["key", "number", "shift"], "3"], "hi"], gives=[["shift('a', 3)", "d"], ["shift('m', 1)", "n"], ["shift('z', 1)", "a"], ["shift('y', 5)", "d"]]),
                C("`encrypt('hello', 3)` gives `khoor`, and spaces and numbers stay", "Build the answer one letter at a time, starting from an empty string.",
                  type=["encrypt", [["key", "number", "shift"], "3"], "hi"], gives=[["encrypt('hello', 3)", "khoor"], ["encrypt('see you at 9', 1)", "tff zpv bu 9"]]),
                C("`decrypt` gives back what was hidden, with any key", "Shift the other way: going on by `26 - key` is the same as going back by `key`.",
                  tests=[{"type": ["encrypt", [["key", "number", "shift"], "3"], "hi"], "gives": [["decrypt('khoor', 3)", "hello"], ["decrypt(encrypt('meet at noon', 19), 19)", "meet at noon"]]},
                         {"type": ["decrypt", [["key", "number", "shift"], "3"], "khoor"], "has": ["hello"]}]),
                C("A key that makes no sense is refused", "Test `isdigit()` first, then check that the number is from 1 to 25.",
                  tests=[{"type": ["encrypt", [["key", "number", "shift"], "0"], [["key", "number", "shift"], "26"], [["key", "number", "shift"], "x"], [["key", "number", "shift"], "2"], "cab"], "ends": True, "has": ["ecd"]},
                         {"type": ["encrypt", [["key", "number", "shift"], "1"], "cab"], "has": ["dbc"]}, {"type": ["encrypt", [["key", "number", "shift"], "25"], "cab"], "has": ["bza"]}]),
                C("`crack` shows all 25 answers, and the real message is one of them", "Loop with `for key in range(1, 26):`, and print the key with `decrypt(secret, key)`.",
                  type=["crack", "khoor zruog"], ends=True, has=["hello world"], order=["1", "jgnnq", "2", "3", "hello world", "24", "25"], lines=25),
            ],
            hints=[
                H("A string has positions, just like a list.", '''
                    DAYS = "MTWTF"
                    print(DAYS.index("W"))
                    print(DAYS[2])
                    print((4 + 3) % 5)
                ''', run=[]),
                H("Build up an answer one piece at a time, and return it after the loop.", '''
                    def spaced(word):
                        answer = ""
                        for letter in word:
                            answer = answer + letter + " "
                        return answer

                    print(spaced("code"))
                ''', run=[]),
                H("Turn the message into small letters first with `message.lower()`, so that one alphabet is enough."),
                H("`decrypt` can be one line long, because `encrypt` already does nearly all of the work."),
            ],
            right=['def shift(c, k):\n    if c.isalpha():\n        return chr((ord(c) - 97 + k) % 26 + 97)\n    return c\ndef encrypt(m, k):\n    return "".join(shift(c, k) for c in m.lower())\ndef decrypt(m, k):\n    return encrypt(m, -k)\njob = input("encrypt, decrypt or crack? ")\nm = input("Message? ")\n'
                   'if job == "crack":\n    for k in range(1, 26):\n        print("Key", k, decrypt(m, k))\nelse:\n    k = input("Key? ")\n    while not k.isdigit() or int(k) < 1 or int(k) > 25:\n        k = input("Key? ")\n    print(encrypt(m, int(k)) if job == "encrypt" else decrypt(m, int(k)))',
                   '''
                    letters = "abcdefghijklmnopqrstuvwxyz"
                    def shift(letter, key):
                        if letter in letters:
                            place = letters.index(letter) + key
                            if place > 25:
                                place = place - 26
                            return letters[place]
                        return letter
                    def encrypt(message, key):
                        new = ""
                        for character in message:
                            new = new + shift(character, key)
                        return new
                    def decrypt(secret, key):
                        return encrypt(secret, 26 - key)
                    job = input("Job: ")
                    if job == "crack":
                        text = input("Text: ")
                        key = 1
                        while key <= 25:
                            print(key, "=", decrypt(text, key))
                            key = key + 1
                    else:
                        key = input("Key: ")
                        while not key.isdigit() or int(key) < 1 or int(key) > 25:
                            key = input("Try again: ")
                        text = input("Text: ")
                        if job == "encrypt":
                            print(encrypt(text, int(key)))
                        else:
                            print(decrypt(text, int(key)))
                   '''],
            wrong=[
                ('A = "abcdefghijklmnopqrstuvwxyz"\ndef shift(c, k):\n    return A[A.index(c) + k]\njob = input("Job? ")\nm = input("Message? ")\nk = int(input("Key? "))\nprint(m)', 1),
                ('A = "abcdefghijklmnopqrstuvwxyz"\ndef shift(c, k):\n    return A[(A.index(c) + k) % 26]\ndef encrypt(m, k):\n    s = ""\n    for c in m:\n        s = s + shift(c, k)\n    return s\njob = input("Job? ")\nm = input("Message? ")\nk = int(input("Key? "))\nprint(encrypt(m, k))', 2),
                ('A = "abcdefghijklmnopqrstuvwxyz"\ndef shift(c, k):\n    if c not in A:\n        return c\n    return A[(A.index(c) + k) % 26]\ndef encrypt(m, k):\n    s = ""\n    for c in m:\n        s = s + shift(c, k)\n    return s\ndef decrypt(m, k):\n    return encrypt(m, k)\n'
                 'job = input("Job? ")\nm = input("Message? ")\nk = int(input("Key? "))\nprint(encrypt(m, k))', 3),
                ('A = "abcdefghijklmnopqrstuvwxyz"\ndef shift(c, k):\n    if c not in A:\n        return c\n    return A[(A.index(c) + k) % 26]\ndef encrypt(m, k):\n    s = ""\n    for c in m:\n        s = s + shift(c, k)\n    return s\ndef decrypt(m, k):\n    return encrypt(m, -k)\n'
                 'job = input("Job? ")\nm = input("Message? ")\nk = int(input("Key? "))\nprint(encrypt(m, k))', 4),
                ('A = "abcdefghijklmnopqrstuvwxyz"\ndef shift(c, k):\n    if c not in A:\n        return c\n    return A[(A.index(c) + k) % 26]\ndef encrypt(m, k):\n    s = ""\n    for c in m:\n        s = s + shift(c, k)\n    return s\ndef decrypt(m, k):\n    return encrypt(m, -k)\n'
                 'job = input("Job? ")\nm = input("Message? ")\nif job == "crack":\n    for k in range(25):\n        print(k, decrypt(m, k))\nelse:\n    k = int(input("Key? "))\n    print(encrypt(m, k))', 5),
            ]),
    ])

# --------------------------------------------- 2D lists and dictionaries
def _moves(*places):
    """The answers to a game of noughts and crosses: a row and a column for each move, or None to leave one out."""
    return [[[word], str(x)] for move in places for word, x in zip(("row", "col"), move) if x is not None]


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
                  tests=[{"type": ["spaceship"], "last": True, "lines": 1}, {"differs": [["cake"], ["spaceship"]]}]),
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
                         {"type": ["1", "2", "0", "1", "2", "3"], "times": ["just sand", 3]},
                         {"type": ["1", "2", "0", "1", "2", "3"], "hasnt": ["treasure"], "last": True}]),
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
                C("Picking up something you have adds 1", "Use `bag[item] = bag[item] + 1`.", type=["gem", "gem"], calls={"pick_up": 1},
                  gives=[["(bag.update(gem=2), pick_up('gem'), bag['gem'])[2]", 3, "I had 2 gems, picked up 1 more, and did not have 3."]]),
                C("Picking up something new puts 1 in the bag", "Check `if item in bag:`, and use `else` for new items.", type=["gem", "gem"],
                  gives=[["(bag.pop('gem', 0), pick_up('gem'), bag['gem'])[2]", 1, "I picked up my first gem, and it did not go in the bag."]]),
                C("Using an item takes 1 away, but never goes below 0", "Take 1 away only if `bag[item] > 0`.", type=["gem", "gem"], calls={"use": 1},
                  gives=[["(bag.update(gem=2), use('gem'), bag['gem'])[2]", 1, "I had 2 gems, used 1, and did not have 1 left."],
                         ["(bag.update(gem=1), use('gem'), bag['gem'])[2]", 0, "I had 1 gem, used it, and did not have 0 left."],
                         ["(bag.update(gem=0), use('gem'), bag['gem'])[2]", 0, "I had 0 gems, used 1, and did not have 0."]]),
                C("Using something you never had does not crash it", "Check that the item is in the bag first.", type=["gem", "dragon"],
                  gives=[["(use('unicorn'), 'ok')[1]", "ok", "I used a unicorn, and the program stopped."]]),
                C("`show_bag` prints every item with its number", "Loop through `bag`, and print `item` and `bag[item]`.",
                  type=["ruby", "ruby"], shows=["list(bag)[0]", "list(bag)[1]", "list(bag)[2]", "bag[list(bag)[0]]"], uses={"def": 3, "for": 1}, calls={"show_bag": 2}),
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
                         {"random": [99, 99], "type": ["4", "4"], "has": ["hit"]}, {"random": [0, 0], "type": ["0", "0"], "has": ["hit"]}]),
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
        PyTask(
            "Music charts",
            "Keep the plays of every song for every day, and find out which one is number one.",
            code='''
                plays = {                                               #@1
                    "Neon Rain": [120, 150, 180],
                    "Paper Boats": [200, 170, 140],
                    "Glass River": [90, 160, 230],
                }

                def total(song):                                        #@2
                    return sum(plays[song])

                def trend(song):                                        #@3
                    days = plays[song]
                    if days[-1] > days[0]:
                        return "up"
                    if days[-1] < days[0]:
                        return "down"
                    return "same"

                def show_chart():                                       #@4
                    for song in plays:
                        print(song, total(song), trend(song))

                def number_one():                                       #@5
                    best = ""
                    most = -1
                    for song in plays:
                        if total(song) > most:
                            most = total(song)
                            best = song
                    return best

                def add_day(song, amount):                              #@6
                    if song in plays:
                        plays[song].append(amount)
                    else:
                        plays[song] = [amount]

                print(total("Neon Rain"))                               #@2-2
                print(trend("Neon Rain"), trend("Paper Boats"))         #@3-3
                show_chart()                                            #@4
                print("Number one:", number_one())                      #@5
                add_day("Neon Rain", 300)                               #@6-6
                print(plays["Neon Rain"])
                song = input("Which song was played? ")                 #@7
                amount = int(input("How many plays today? "))
                add_day(song, amount)
                show_chart()
                print("Number one:", number_one())
            ''',
            demo=["Neon Rain", "400"],
            steps=[
                S("Make a dictionary called `plays` with three songs of your own: each value is a list of plays for three days.",
                  code='''
                    steps = {
                        "Ali": [5000, 7200],
                        "Bea": [8100, 6400],
                    }
                    print(steps["Bea"])
                    print(steps["Bea"][0])
                  '''),
                S("Write `total(song)`, which returns all the plays of one song added up. Test it.", run=[]),
                S("Write `trend(song)`: compare the last day, at position `-1`, with the first, and return `up`, `down` or `same`.", run=[]),
                S("Write `show_chart()`, which prints every song with its total and its trend. Take the tests out, and call it.", run=[]),
                S("Write `number_one()`, which returns the song with the highest total.", run=[],
                  code='''
                    heights = {"Ali": 150, "Bea": 162}
                    tallest = ""
                    most = 0
                    for name in heights:
                        if heights[name] > most:
                            most = heights[name]
                            tallest = name
                    print(tallest)
                  '''),
                S("Write `add_day(song, amount)`: it adds to the list of a song you have, or starts a new list for a new song. Test it.", run=[]),
                S("Take the test out. Ask for a song and its plays today, add them, then show the chart and the number one again.", run=["Neon Rain", "400"]),
                S("Test it with a song that is not in the chart yet.", run=["Night Bus", "999"], code=False),
            ],
            checks=[
                C("`plays` holds three songs, each with a list of three days", "Put square brackets round the numbers for each song, inside the curly brackets.",
                  type=[[["many", "amount", "number"], "5"], [["song", "which", "name", "title"], "Zest"]],
                  gives=[["sum(type(plays[s]) == list and len(plays[s]) >= 3 for s in plays) >= 3", True, "I looked in `plays` for three songs with a list of three numbers each."]]),
                C("`total` adds up the plays of one song", "Use `return sum(plays[song])`.",
                  type=[[["many", "amount", "number"], "5"], [["song", "which", "name", "title"], "Zest"]],
                  gives=[["(plays.update({'Test': [1, 2, 30]}), total('Test'))[1]", 33, "I made a song with 1, 2 and 30 plays, and `total` did not return 33."]]),
                C("`trend` returns `up`, `down` or `same`", "Compare `plays[song][-1]` with `plays[song][0]`.",
                  type=[[["many", "amount", "number"], "5"], [["song", "which", "name", "title"], "Zest"]],
                  gives=[["(plays.update({'Test': [1, 9, 3]}), trend('Test'))[1]", "up", "I made a song with 1, 9 and 3 plays, and `trend` did not return `up`."],
                         ["(plays.update({'Test': [3, 1, 2]}), trend('Test'))[1]", "down", "I made a song with 3, 1 and 2 plays, and `trend` did not return `down`."],
                         ["(plays.update({'Test': [4]}), trend('Test'))[1]", "same", "I made a song with one day of plays, and `trend` did not return `same`."]]),
                C("`number_one` returns the song with the highest total", "Keep the best total so far, and change it when a song beats it.",
                  type=[[["many", "amount", "number"], "5"], [["song", "which", "name", "title"], "Zest"]],
                  gives=[["(plays.update({'Test': [7, 999999, 7]}), number_one())[1]", "Test", "I made a song with far more plays than the rest, and `number_one` did not find it."],
                         ["(plays.update({'Test': [0]}), sum(plays[number_one()]))[1] == max(sum(d) for d in plays.values())", True, "I gave my song 0 plays, and `number_one` did not return your best one."]]),
                C("`add_day` adds to a song, or starts a new one", "Test `if song in plays:`, then use `append`. In the `else`, make a new list.",
                  type=[[["many", "amount", "number"], "5"], [["song", "which", "name", "title"], "Zest"]],
                  gives=[["(plays.update({'Test': [1]}), add_day('Test', 7), plays['Test'])[2] == [1, 7]", True, "I added 7 plays to a song that had 1, and the list was not `[1, 7]`."],
                         ["(add_day('Brand New', 4), plays['Brand New'])[1] == [4]", True, "I added 4 plays to a new song, and its list was not `[4]`."]]),
                C("The chart comes back with today's plays in it", "After `add_day`, call `show_chart()` again and print `number_one()`.",
                  type=[[["many", "amount", "number"], "999999"], [["song", "which", "name", "title"], "Zest"]], last=True, has=["zest", 999999], shows=["list(plays)[0]", "total(list(plays)[0])"],
                  times=["zest", 2]),
            ],
            hints=[
                H("`plays[song]` is a whole list, so everything that works on a list works on it: `sum`, `append` and `[-1]`."),
                H("Each function does one small job, and `show_chart` calls two of the others."),
            ],
            right=['plays = {"A": [1, 2, 3], "B": [9, 9, 9], "C": [4, 4, 4]}\ndef total(s):\n    t = 0\n    for n in plays[s]:\n        t = t + n\n    return t\ndef trend(s):\n    a = plays[s][0]\n    b = plays[s][-1]\n    if a == b:\n        return "same"\n    return "up" if b > a else "down"\n'
                   'def show_chart():\n    for s, d in plays.items():\n        print(s, d, sum(d), trend(s))\ndef number_one():\n    return max(plays, key=total)\ndef add_day(s, n):\n    plays.setdefault(s, []).append(n)\ns = input("Song? ")\nadd_day(s, int(input("How many? ")))\nshow_chart()\nprint(number_one())',
                   # two songs with the same total: either may be number one
                   'plays = {"A": [1, 2, 3], "B": [9, 9, 9], "C": [9, 9, 9]}\ndef total(s):\n    return sum(plays[s])\ndef trend(s):\n    if plays[s][-1] > plays[s][0]:\n        return "up"\n    elif plays[s][-1] < plays[s][0]:\n        return "down"\n    else:\n        return "same"\n'
                   'def show_chart():\n    for s in plays:\n        print(s, total(s), trend(s))\ndef number_one():\n    top = "A"\n    for s in plays:\n        if total(s) >= total(top):\n            top = s\n    return top\ndef add_day(s, n):\n    if s not in plays:\n        plays[s] = []\n    plays[s].append(n)\n'
                   'show_chart()\nsong = input("Which song? ")\nn = int(input("Plays today? "))\nadd_day(song, n)\nshow_chart()\nprint("Top:", number_one())'],
            wrong=[
                ('plays = {"A": 1, "B": 9, "C": 4}\ns = input("Song? ")\nn = int(input("How many? "))\nplays[s] = n\nprint(plays)', 1),
                ('plays = {"A": [1, 2, 3], "B": [9, 9, 9], "C": [4, 4, 4]}\ndef total(s):\n    return len(plays[s])\ns = input("Song? ")\nn = int(input("How many? "))', 2),
                ('plays = {"A": [1, 2, 3], "B": [9, 9, 9], "C": [4, 4, 4]}\ndef trend(s):\n    if plays[s][-1] > plays[s][0]:\n        return "up"\n    return "down"\ns = input("Song? ")\nn = int(input("How many? "))', 3),
                ('plays = {"A": [1, 2, 3], "B": [9, 9, 9], "C": [4, 4, 4]}\ndef number_one():\n    best = ""\n    most = 0\n    for s in plays:\n        if plays[s][-1] > most:\n            most = plays[s][-1]\n            best = s\n    return best\ns = input("Song? ")\nn = int(input("How many? "))', 4),
                ('plays = {"A": [1, 2, 3], "B": [9, 9, 9], "C": [4, 4, 4]}\ndef add_day(s, n):\n    plays[s] = [n]\ns = input("Song? ")\nn = int(input("How many? "))\nadd_day(s, n)', 5),
                ('plays = {"A": [1, 2, 3], "B": [9, 9, 9], "C": [4, 4, 4]}\nprint(plays)\ndef add_day(s, n):\n    if s in plays:\n        plays[s].append(n)\n    else:\n        plays[s] = [n]\ns = input("Song? ")\nn = int(input("How many? "))\nadd_day(s, n)\nprint("Added")', 6),
            ]),
        PyTask(
            "Noughts and crosses",
            "Program the whole game for two players: the board, the rules, the winner and the draw.",
            code='''
                board = [[".", ".", "."],
                         [".", ".", "."],
                         [".", ".", "."]]

                def show_board():
                    for row in board:
                        print(row[0], row[1], row[2])

                def get_place(question):
                    while True:
                        answer = input(question)
                        if answer in ["1", "2", "3"]:
                            return int(answer) - 1
                        print("Type 1, 2 or 3.")

                def has_won(player):
                    lines = []
                    for i in range(3):
                        lines.append(board[i])
                        lines.append([board[0][i], board[1][i], board[2][i]])
                    lines.append([board[0][0], board[1][1], board[2][2]])
                    lines.append([board[0][2], board[1][1], board[2][0]])
                    return [player, player, player] in lines

                player = "X"
                moves = 0
                won = False
                while not won and moves < 9:
                    show_board()
                    print("Your turn,", player)
                    row = get_place("Row: ")
                    column = get_place("Column: ")
                    if board[row][column] == ".":
                        board[row][column] = player
                        moves = moves + 1
                        won = has_won(player)
                        if not won:
                            if player == "X":
                                player = "O"
                            else:
                                player = "X"
                    else:
                        print("That square is taken.")
                show_board()
                if won:
                    print(player, "wins!")
                else:
                    print("Draw!")
            ''',
            demo=["1", "1", "2", "1", "1", "2", "1", "1", "2", "2", "1", "3"],
            steps=[
                S("Keep the board in a 2D list with 3 rows of 3, with a `.` in every empty square, and print it before each turn."),
                S("X goes first. Ask for a row, then for a column: each one must be 1, 2 or 3, so refuse anything else."),
                S("A square that is taken is refused, and the same player goes again."),
                S("Three in a line wins: across, down, or along either diagonal."),
                S("Stop as soon as there is a winner, and print `X wins` or `O wins`."),
                S("After nine moves with no winner, print `Draw`."),
                S("Use at least three functions: one shows the board, one gets a number, and one tests for a win."),
            ],
            checks=[
                C("Three across wins, for X and for O", "Test all three rows: `board[0]`, `board[1]` and `board[2]`.",
                  tests=[{"type": _moves((1, 1), (2, 1), (1, 2), (2, 2), (1, 3)), "ends": True, "has": ["x wins"], "hasnt": ["o wins"]},
                         {"type": _moves((1, 1), (3, 1), (1, 2), (3, 2), (2, 1), (3, 3)), "ends": True, "has": ["o wins"], "hasnt": ["x wins"]}]),
                C("Three down and both diagonals win too", "A column is `board[0][i]`, `board[1][i]` and `board[2][i]`. The diagonals both go through `board[1][1]`.",
                  tests=[{"type": _moves(*m), "ends": True, "has": [w]} for m, w in (
                      (((1, 1), (1, 2), (2, 1), (2, 2), (3, 3), (3, 2)), "o wins"), (((1, 1), (1, 2), (2, 2), (1, 3), (3, 3)), "x wins"), (((1, 3), (1, 1), (2, 2), (1, 2), (3, 1)), "x wins"))]),
                C("A taken square is refused, and the same player goes again", "Swap the players only after a move that worked.",
                  type=_moves((1, 1), (1, 1), (2, 1), (1, 2), (2, 2), (1, 3)), ends=True, has=["x wins"]),
                C("Rows and columns outside 1 to 3 are refused", "Test the answer against `[\"1\", \"2\", \"3\"]` before you use `int`, then take 1 away.",
                  # the last move goes wrong first: checking the row at once, or the row and the column together, both come out right
                  tests=[{"type": _moves((1, 1), (2, 1), (1, 2), (2, 2), *last), "has": ["x wins"]}
                         for last in [((bad, None), (1, 3), (1, 3)) for bad in (0, 4, "x")] + [((1, ""), (None, 3), (1, 3))]]),
                C("Nine moves with no line is a draw", "Count the moves, and stop at nine.",
                  type=_moves((1, 1), (1, 2), (1, 3), (2, 2), (2, 1), (2, 3), (3, 2), (3, 1), (3, 3)),
                  ends=True, has=["draw"], hasnt=["x wins", "o wins"]),
                C("The board shows before every turn, and at least three functions share the work", "Show the board at the top of the loop. Showing it, asking for a number and testing for a win are a function each.",
                  tests=[{"uses": {"def": 3, "own call": 4, "square brackets": 2}}, {"type": [], "open": True, "times": [".", 9]},
                         {"type": _moves((1, 1)), "open": True, "last": True, "times": [".", 8], "has": ["x"]}]),
            ],
            hints=[
                H("A row is one of the lists, but you pick out a column or a diagonal yourself.", '''
                    grid = [["a", "b"],
                            ["c", "d"]]
                    print("Row:", grid[0])
                    print("Column:", [grid[0][1], grid[1][1]])
                    print("Diagonal:", [grid[0][0], grid[1][1]])
                ''', run=[]),
                H("There are eight lines to test. Put them all in one list, then use `in` to look for three the same.", '''
                    lines = [["X", "O", "X"], ["O", "O", "O"]]
                    print(["X", "X", "X"] in lines)
                    print(["O", "O", "O"] in lines)
                ''', run=[]),
                H("Players type 1 to 3, but positions go from 0 to 2, so take 1 away before you use the number."),
                H("Build it in this order: show the board, take one good move, swap players, then look for a winner."),
            ],
            right=['b = [["." for c in range(3)] for r in range(3)]\ndef show():\n    for r in b:\n        print(" ".join(r))\ndef ask(q):\n    a = input(q)\n    while a not in ("1", "2", "3"):\n        a = input(q)\n    return int(a) - 1\n'
                   'def win(p):\n    for i in range(3):\n        if b[i][0] == b[i][1] == b[i][2] == p or b[0][i] == b[1][i] == b[2][i] == p:\n            return True\n    return b[1][1] == p and (b[0][0] == b[2][2] == p or b[0][2] == b[2][0] == p)\n'
                   'turn = 0\nwhile turn < 9:\n    p = "XO"[turn % 2]\n    show()\n    r = ask("Row? ")\n    c = ask("Column? ")\n    if b[r][c] != ".":\n        print("Taken")\n        continue\n    b[r][c] = p\n    turn += 1\n    if win(p):\n        break\nshow()\nprint("Player " + p + " wins" if win(p) else "It is a draw")',
                   '''
                    board = [[".", ".", "."], [".", ".", "."], [".", ".", "."]]
                    def show():
                        for r in board:
                            print(" ".join(r))
                    def get_move():
                        row = input("Which row? ")
                        col = input("Which column? ")
                        while row not in ["1", "2", "3"] or col not in ["1", "2", "3"]:
                            print("It has to be 1, 2 or 3")
                            row = input("Which row? ")
                            col = input("Which column? ")
                        return int(row) - 1, int(col) - 1
                    def winner(p):
                        for i in range(3):
                            if board[i] == [p, p, p]:
                                return True
                            if board[0][i] == p and board[1][i] == p and board[2][i] == p:
                                return True
                        if board[0][0] == p and board[1][1] == p and board[2][2] == p:
                            return True
                        if board[0][2] == p and board[1][1] == p and board[2][0] == p:
                            return True
                        return False
                    turn = "X"
                    count = 0
                    show()
                    while True:
                        print("It is the turn of", turn)
                        r, c = get_move()
                        if board[r][c] != ".":
                            print("Somebody is there already")
                            continue
                        board[r][c] = turn
                        count += 1
                        show()
                        if winner(turn):
                            print(turn, "wins")
                            break
                        if count == 9:
                            print("Draw")
                            break
                        turn = "O" if turn == "X" else "X"
                   '''],
            wrong=[
                ('b = [["."] * 3, ["."] * 3, ["."] * 3]\np = "X"\nfor t in range(9):\n    for r in b:\n        print(r)\n    r = int(input("Row? ")) - 1\n    c = int(input("Col? ")) - 1\n    b[r][c] = p\n    if p == "X":\n        p = "O"\n    else:\n        p = "X"\nprint("Draw")', 1),
                ('b = [["."] * 3, ["."] * 3, ["."] * 3]\np = "X"\nw = ""\nt = 0\nwhile w == "" and t < 9:\n    r = int(input("Row? ")) - 1\n    c = int(input("Col? ")) - 1\n    b[r][c] = p\n    t = t + 1\n    for r in b:\n        if r == [p, p, p]:\n            w = p\n    if p == "X":\n        p = "O"\n    else:\n        p = "X"\n'
                 'if w == "":\n    print("Draw")\nelse:\n    print(w, "wins")', 2),
                ('b = [["."] * 3, ["."] * 3, ["."] * 3]\np = "X"\nw = ""\nt = 0\nwhile w == "" and t < 9:\n    r = int(input("Row? ")) - 1\n    c = int(input("Col? ")) - 1\n    if b[r][c] == ".":\n        b[r][c] = p\n        t = t + 1\n    for r in b:\n        if r == [p, p, p]:\n            w = p\n    if p == "X":\n        p = "O"\n    else:\n        p = "X"\n'
                 'if w == "":\n    print("Draw")\nelse:\n    print(w, "wins")', 3),
                ('b = [["."] * 3, ["."] * 3, ["."] * 3]\np = "X"\nw = ""\nt = 0\nwhile w == "" and t < 9:\n    r = int(input("Row? ")) - 1\n    c = int(input("Col? ")) - 1\n    if b[r][c] == ".":\n        b[r][c] = p\n        t = t + 1\n        for r in b:\n            if r == [p, p, p]:\n                w = p\n        if p == "X":\n            p = "O"\n        else:\n            p = "X"\n'
                 'if w == "":\n    print("Draw")\nelse:\n    print(w, "wins")', 4),
                ('b = [["."] * 3, ["."] * 3, ["."] * 3]\np = "X"\nw = ""\nwhile w == "":\n    r = int(input("Row? ")) - 1\n    c = int(input("Col? ")) - 1\n    if b[r][c] == ".":\n        b[r][c] = p\n        for r in b:\n            if r == [p, p, p]:\n                w = p\n        if p == "X":\n            p = "O"\n        else:\n            p = "X"\nprint(w, "wins")', 5),
                ('b = [["."] * 3, ["."] * 3, ["."] * 3]\ndef show():\n    print(b)\nshow()\nr = int(input("Row? ")) - 1\nc = int(input("Col? ")) - 1\nb[r][c] = "X"\nshow()', 6),
            ]),
    ])

# ---------------------------------------- Files and building a real program
RACE = "Amir,14.2\nBeth,13.5\nChen,15.1\nDana,13.9\n"

MENU = ["choose", "choice", "menu", "option", "pick", "select", "3"]      # what the question under a menu says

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
                  filelines=["diary.txt", [r"^(?!.*It rained)(?=.*\bMonday\b).*We won the match", r"^(?!.*We won)(?=.*\bTuesday\b).*It rained"]]),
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
                C("Two functions look after the file", "`load_best` reads it and `save_best` writes it.", uses={"def": 2, "own call": 2, "open()": 2}),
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
                  type=[[["done", "finished", "remove", "complete"], "zzz"], "Feed the cat"], file=["jobs.txt", ["feed the cat"]]),
                C("The jobs are still there next time", "Load the old jobs before you add a new one, then save the whole list.",
                  before=[[[["done", "finished", "remove", "complete"], "zzz"], "Feed the cat"]],
                  type=[[["done", "finished", "remove", "complete"], "zzz"], "Walk the dog"],
                  has=["feed the cat"], file=["jobs.txt", ["feed the cat", "walk the dog"]]),
                C("Every job has a line of its own", "Add `\"\\n\"` when you write a job, and use `strip()` when you read it.",
                  before=[[[["done", "finished", "remove", "complete"], "zzz"], "Feed the cat"]],
                  type=[[["done", "finished", "remove", "complete"], "zzz"], "Walk the dog"],
                  filelines=["jobs.txt", [r"^Feed the cat$", r"^Walk the dog$"]]),
                C("A finished job is taken off the list", "Use `jobs.remove(done)`, but only `if done in jobs`.",
                  files={"jobs.txt": "Feed the cat\nPack my bag\n"},
                  type=[[["done", "finished", "remove", "complete"], "Feed the cat"], "Walk the dog"],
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
        PyTask(
            "Spending tracker",
            "Save everything you spend in a file, and see where the money goes.",
            code='''
                def load():                                                 #@3
                    spending = []
                    try:                                                    #@4
                        with open("spending.txt", "r") as file:             #@3
                            for line in file:
                                kind, amount = line.strip().split(",")
                                spending.append([kind, float(amount)])
                    except FileNotFoundError:                               #@4
                        print("Nothing saved yet.")
                    return spending                                         #@3

                def save(kind, amount):                                     #@1
                    with open("spending.txt", "a") as file:
                        file.write(kind + "," + str(amount) + "\\n")

                def by_kind(spending):                                      #@6
                    kinds = {}
                    for kind, amount in spending:
                        if kind in kinds:
                            kinds[kind] = kinds[kind] + amount
                        else:
                            kinds[kind] = amount
                    return kinds

                spending = load()                                           #@3
                kind = input("What was it for? ")                           #@2
                amount = float(input("How much was it? "))
                save(kind, amount)
                spending.append([kind, amount])                             #@5
                total = 0
                for item in spending:
                    total = total + item[1]
                print("Total:", total)
                kinds = by_kind(spending)                                   #@7
                for kind in kinds:
                    print(kind, kinds[kind])
                if total > 20:                                              #@8
                    print("Over budget! You planned to spend 20.")
            ''',
            demo=["fun", "9.5"], files={"spending.txt": "food,3.5\ntravel,2.0\nfood,6.25\n"},
            steps=[
                S("Write `save(kind, amount)`, which adds one line to `spending.txt`, such as `food,3.5`.",
                  code='''
                    def save_pet(name, age):
                        with open("pets.txt", "a") as file:
                            file.write(name + "," + str(age) + "\\n")

                    save_pet("Rex", 4)
                  '''),
                S("In the main program, ask what the money was for and how much it was, then save it.", run=["food", "3.5"], given={}, files=True),
                S("Write `load()`, which returns every line as a small list, such as `[\"food\", 3.5]`. Call it before the questions.",
                  code='''
                    pets = []
                    with open("pets.txt", "r") as file:
                        for line in file:
                            name, age = line.strip().split(",")
                            pets.append([name, int(age)])
                    print(pets)
                  '''),
                S("The first time there is no file, so put the reading inside `try:`, and catch `FileNotFoundError`.", run=["food", "3.5"], given={}),
                S("Add the new spending to the list as well, then add up every amount and print the total.", run=["fun", "9.5"]),
                S("Write `by_kind(spending)`, which returns a dictionary with one total for each kind of spending.",
                  code='''
                    goals = [["Ali", 2], ["Bea", 1], ["Ali", 3]]
                    totals = {}
                    for name, number in goals:
                        if name in totals:
                            totals[name] = totals[name] + number
                        else:
                            totals[name] = number
                    print(totals)
                  '''),
                S("Print the total for each kind.", run=["fun", "9.5"]),
                S("You plan to spend 20 pounds: when the total goes over that, print `Over budget`.", run=["fun", "9.5"], files=True),
            ],
            checks=[
                C("It saves what you type, even when there is no file yet", "Open the file with `\"a\"`, and write the kind, a comma, the amount and `\"\\n\"`.",
                  type=[[["how much", "cost", "amount", "price"], "3.5"], "food"], filelines=["spending.txt", [r"^food, ?3\.50?$"]]),
                C("Earlier spending is still there, and the total counts it", "Load the whole file into a list first, then add the new spending to that list.",
                  before=[[[["how much", "cost", "amount", "price"], "3.5"], "food"], [[["how much", "cost", "amount", "price"], "2.25"], "travel"]],
                  type=[[["how much", "cost", "amount", "price"], "4"], "food"], has=[9.75], filelines=["spending.txt", [r"^food, ?3\.50?$", r"^travel, ?2\.25$", r"^food, ?4(\.0+)?$"]]),
                C("`by_kind` returns one total for each kind", "If the kind is already in the dictionary, add to it. If not, start it with this amount.",
                  type=[[["how much", "cost", "amount", "price"], "1"], "food"],
                  gives=[["by_kind([['food', 2.5], ['fun', 5], ['food', 3]]) == {'food': 5.5, 'fun': 5}", True, "I gave `by_kind` food 2.5, fun 5 and food 3, and it did not return food 5.5 and fun 5."]]),
                C("The report shows the total for each kind", "Loop through the dictionary, and print each kind with `kinds[kind]`.",
                  files={"spending.txt": "food,3.5\ntravel,2\nfood,4.25\n"}, type=[[["how much", "cost", "amount", "price"], "1"], "travel"], has=["food", 7.75, "travel", 3, 10.75]),
                C("Over 20 pounds it says `Over budget`, but not at exactly 20", "Test `total > 20` after everything has been added up.",
                  tests=[{"files": {"spending.txt": "fun,18\n"}, "type": [[["how much", "cost", "amount", "price"], "2.5"], "food"], "has": ["over budget"]},
                         {"files": {"spending.txt": "fun,18\n"}, "type": [[["how much", "cost", "amount", "price"], "2"], "food"], "hasnt": ["over budget"]}]),
            ],
            hints=[
                H("Look at the file under the screen after each run: every line should hold one kind, one comma and one amount."),
                H("Everything read from a file is text, so turn the amount into a number with `float` before you add it up."),
            ],
            right=['def save(k, a):\n    with open("spending.txt", "a") as f:\n        f.write(f"{k},{a}\\n")\ndef load():\n    try:\n        with open("spending.txt") as f:\n            return [[l.split(",")[0], float(l.split(",")[1])] for l in f]\n    except FileNotFoundError:\n        return []\n'
                   'def by_kind(s):\n    d = {}\n    for k, a in s:\n        d[k] = d.get(k, 0) + a\n    return d\nk = input("What on? ")\na = float(input("Cost? "))\nsave(k, a)\ns = load()\nt = sum(a for k, a in s)\nprint(t)\nd = by_kind(s)\nfor k in d:\n    print(k, d[k])\nif t > 20:\n    print("Over budget")'],
            wrong=[
                ('k = input("What on? ")\na = float(input("Cost? "))\nprint(k, a)', 1),
                ('k = input("What on? ")\na = float(input("Cost? "))\nwith open("spending.txt", "w") as f:\n    f.write(k + "," + str(a) + "\\n")\nprint(a)', 2),
                ('def by_kind(s):\n    d = {}\n    for k, a in s:\n        d[k] = a\n    return d\nk = input("What on? ")\na = float(input("Cost? "))\nwith open("spending.txt", "a") as f:\n    f.write(k + "," + str(a) + "\\n")', 3),
                ('k = input("What on? ")\na = float(input("Cost? "))\nwith open("spending.txt", "a") as f:\n    f.write(k + "," + str(a) + "\\n")\nt = 0\nwith open("spending.txt", "r") as f:\n    for l in f:\n        k, a = l.strip().split(",")\n        t = t + float(a)\n        print(k, a)\nprint(t)', 4),
                ('k = input("What on? ")\na = float(input("Cost? "))\nwith open("spending.txt", "a") as f:\n    f.write(k + "," + str(a) + "\\n")\nt = 0\nwith open("spending.txt", "r") as f:\n    for l in f:\n        k, a = l.strip().split(",")\n        t = t + float(a)\nprint(t)\nif t >= 20:\n    print("Over budget")', 5),
            ]),
        PyTask(
            "Revision cards",
            "Build a revision app that saves your questions in a file, tests you, and remembers your best score.",
            code='''
                def load_cards():
                    cards = []
                    try:
                        with open("cards.txt", "r") as file:
                            for line in file:
                                question, answer = line.strip().split(",")
                                cards.append([question, answer])
                    except FileNotFoundError:
                        print("There are no cards yet.")
                    return cards

                def add_card():
                    question = input("Question: ")
                    answer = input("Answer: ")
                    with open("cards.txt", "a") as file:
                        file.write(question + "," + answer + "\\n")

                def load_best():
                    try:
                        with open("best.txt", "r") as file:
                            return int(file.read())
                    except FileNotFoundError:
                        return 0

                def save_best(score):
                    with open("best.txt", "w") as file:
                        file.write(str(score))

                def quiz():
                    score = 0
                    for question, answer in load_cards():
                        reply = input(question + "? ")
                        if reply.lower() == answer.lower():
                            print("Correct")
                            score = score + 1
                        else:
                            print("The answer is", answer)
                    print("Your score:", score)
                    if score > load_best():
                        print("New best!")
                        save_best(score)

                choice = ""
                while choice != "3":
                    print("1 Add a card, 2 Quiz me, 3 Stop")
                    choice = input("Choose: ")
                    if choice == "1":
                        add_card()
                    elif choice == "2":
                        quiz()
            ''',
            demo=["1", "Capital of Peru", "Lima", "2", "paris", "24", "Lima", "3"], files={"cards.txt": "Capital of France,Paris\n5 times 5,25\n"},
            steps=[
                S("Show a menu again and again: 1 adds a card, 2 starts the quiz, and 3 stops."),
                S("A card is a question and its answer: save each card on a line of its own in `cards.txt`, such as `Capital of France,Paris`."),
                S("The quiz reads the file, asks every question, and does not mind about capital letters in the answer."),
                S("After each question, print `Correct`, or show the right answer. At the end, print the score."),
                S("Keep the best score in `best.txt`: when somebody beats it, print `New best` and save the new one."),
                S("Nothing may crash the very first time, when there are no files."),
            ],
            checks=[
                C("A new card gets a line of its own in `cards.txt`", "Open the file with `\"a\"`, and write the question, a comma, the answer and `\"\\n\"`.",
                  type=[[MENU, "1"], [["question"], "Capital of France"], [["answer"], "Paris"], [MENU, "1"], [["question"], "5 times 5"], [["answer"], "25"], [MENU, "3"]], ends=True,
                  filelines=["cards.txt", [r"^Capital of France, ?Paris$", r"^5 times 5, ?25$"]]),
                C("The quiz asks every card, and capital letters do not matter", "Compare `reply.lower()` with `answer.lower()`.",
                  tests=[{"files": {"cards.txt": "Capital of France,Paris\n5 times 5,25\nOpposite of hot,cold\n"},
                          "type": [[MENU, "2"], [["france"], "PARIS"], [["times"], "25"], [["opposite"], "Cold"], [MENU, "3"]], "ends": True, "times": ["correct", 3], "has": [3]},
                         {"files": {"cards.txt": "Capital of France,Paris\nColour of grass,green\nOpposite of hot,cold\nBaby cat,kitten\n"},
                          "type": [[MENU, "2"], [["france"], "paris"], [["grass"], "green"], [["opposite"], "cold"], [["baby"], "kitten"], [MENU, "3"]], "ends": True, "has": [4]}]),
                C("A wrong answer is shown the right one, and scores nothing", "Use `else:` to print the answer from the card, and add to the score only when it is correct.",
                  files={"cards.txt": "Capital of France,Paris\n5 times 5,25\nOpposite of hot,cold\n"},
                  type=[[MENU, "2"], [["france"], "Rome"], [["times"], "24"], [["opposite"], "cold"], [MENU, "3"]], ends=True, has=["paris", 25, 1]),
                C("The best score is saved, and only a better one replaces it", "Read `best.txt` before you compare, and write to it with `\"w\"` only when the score is higher.",
                  tests=[{"files": {"cards.txt": "Capital of France,Paris\n5 times 5,25\n"}, "type": [[MENU, "2"], [["france"], "paris"], [["times"], "9"], [MENU, "3"]], "has": ["new best"], "file": ["best.txt", [1]]},
                         {"files": {"cards.txt": "Capital of France,Paris\n5 times 5,25\n", "best.txt": "1"}, "type": [[MENU, "2"], [["france"], "paris"], [["times"], "25"], [MENU, "3"]], "has": ["new best"], "file": ["best.txt", [2]]},
                         {"files": {"cards.txt": "Capital of France,Paris\n5 times 5,25\n", "best.txt": "2"}, "type": [[MENU, "2"], [["france"], "paris"], [["times"], "9"], [MENU, "3"]], "hasnt": ["new best"], "file": ["best.txt", [2]]}]),
                C("The quiz does not crash when there are no files", "Read each file inside `try:`, and catch `FileNotFoundError`.",
                  type=[[MENU, "2"], [MENU, "3"]], ends=True),
            ],
            hints=[
                H("A function can read one number from a file, or give you a starting value when there is no file.", '''
                    def load_level():
                        try:
                            with open("level.txt", "r") as file:
                                return int(file.read())
                        except FileNotFoundError:
                            return 1

                    print("You are on level", load_level())
                ''', run=[]),
                H("A loop can take a question and an answer out of a list of pairs.", '''
                    pairs = [["cat", "kitten"], ["dog", "puppy"]]
                    for animal, baby in pairs:
                        print("A young", animal, "is a", baby)
                ''', run=[]),
                H("Write one job at a time: add a card first, check the file under the screen, then write the quiz."),
                H("Give each job a function: load the cards, add a card, load the best score, save it, and run the quiz."),
            ],
            right=['def read(name):\n    try:\n        with open(name) as f:\n            return f.read()\n    except FileNotFoundError:\n        return ""\nwhile True:\n    c = input("add 1, quiz 2, stop 3: ")\n    if c == "3":\n        break\n    if c == "1":\n        q = input("Question? ")\n        a = input("Answer? ")\n'
                   '        with open("cards.txt", "a") as f:\n            f.write(q + "," + a + "\\n")\n    if c == "2":\n        s = 0\n        for line in read("cards.txt").split("\\n"):\n            if line:\n                q, a = line.split(",")\n                if input(q + " ").lower() == a.lower():\n                    print("Correct!")\n                    s += 1\n'
                   '                else:\n                    print("No, it is", a)\n        print("Score", s)\n        if s > int(read("best.txt") or 0):\n            print("New best", s)\n            with open("best.txt", "w") as f:\n                f.write(str(s))',
                   '''
                    import random
                    def load():
                        cards = []
                        try:
                            f = open("cards.txt", "r")
                            for line in f:
                                cards.append(line.strip().split(","))
                            f.close()
                        except FileNotFoundError:
                            print("No cards yet, add some first")
                        return cards
                    def best():
                        try:
                            with open("best.txt") as f:
                                return int(f.read())
                        except FileNotFoundError:
                            return 0
                    while True:
                        choice = input("1 Add a question  2 Quiz  3 Stop: ")
                        if choice == "1":
                            q = input("Type the question: ")
                            a = input("Type the answer: ")
                            with open("cards.txt", "a") as f:
                                f.write(f"{q},{a}\\n")
                            print("Saved")
                        elif choice == "2":
                            cards = load()
                            random.shuffle(cards)
                            score = 0
                            for card in cards:
                                print(card[0])
                                guess = input("Your answer: ")
                                if guess.lower().strip() == card[1].lower():
                                    print("Correct!")
                                    score += 1
                                else:
                                    print("Wrong, it was", card[1])
                            print("You got", score)
                            if score > best():
                                print("New best score!")
                                with open("best.txt", "w") as f:
                                    f.write(str(score))
                        elif choice == "3":
                            print("Bye")
                            break
                        else:
                            print("Type 1, 2 or 3")
                   ''',
                   '''
                    def show_menu():
                        print("MENU")
                        print("1 - Add card")
                        print("2 - Start quiz")
                        print("3 - Exit")
                    def add():
                        print("What is the question?")
                        question = input()
                        print("What is the answer?")
                        answer = input()
                        file = open("cards.txt", "a")
                        file.write(question + "," + answer + "\\n")
                        file.close()
                    def quiz():
                        try:
                            file = open("cards.txt", "r")
                        except FileNotFoundError:
                            print("You have no cards")
                            return
                        lines = file.readlines()
                        file.close()
                        score = 0
                        number = 1
                        for line in lines:
                            question, answer = line.strip().split(",")
                            print("Question", number, ":", question)
                            reply = input("> ")
                            if reply.upper() == answer.upper():
                                print("Correct")
                                score = score + 1
                            else:
                                print("No, the answer was", answer)
                            number = number + 1
                        print("Score:", score, "out of", len(lines))
                        try:
                            file = open("best.txt", "r")
                            best = int(file.read())
                            file.close()
                        except FileNotFoundError:
                            best = 0
                        if score > best:
                            print("New best!")
                            file = open("best.txt", "w")
                            file.write(str(score))
                            file.close()
                    show_menu()
                    option = input()
                    while option != "3":
                        if option == "1":
                            add()
                        if option == "2":
                            quiz()
                        show_menu()
                        option = input()
                   '''],
            wrong=[
                ('c = ""\nwhile c != "3":\n    c = input("? ")\n    if c == "1":\n        q = input("Question? ")\n        a = input("Answer? ")\n        with open("cards.txt", "w") as f:\n            f.write(q + "," + a + "\\n")', 1),
                ('c = ""\nwhile c != "3":\n    c = input("? ")\n    if c == "2":\n        s = 0\n        with open("cards.txt", "r") as f:\n            for l in f:\n                q, a = l.strip().split(",")\n                if input(q) == a:\n                    print("Correct")\n                    s = s + 1\n        print(s)', 2),
                ('c = ""\nwhile c != "3":\n    c = input("? ")\n    if c == "2":\n        s = 0\n        with open("cards.txt", "r") as f:\n            for l in f:\n                q, a = l.strip().split(",")\n                if input(q).lower() == a.lower():\n                    print("Correct")\n                    s = s + 1\n                else:\n                    print("Wrong")\n        print(s)', 3),
                ('c = ""\nwhile c != "3":\n    c = input("? ")\n    if c == "2":\n        s = 0\n        with open("cards.txt", "r") as f:\n            for l in f:\n                q, a = l.strip().split(",")\n                if input(q).lower() == a.lower():\n                    print("Correct")\n                    s = s + 1\n                else:\n                    print("It is", a)\n        print(s)\n'
                 '        print("New best")\n        with open("best.txt", "w") as f:\n            f.write(str(s))', 4),
                ('c = ""\nwhile c != "3":\n    c = input("? ")\n    if c == "2":\n        with open("cards.txt", "r") as f:\n            print(f.read())', 5),
            ]),
    ])

LABS = [STRUCTURE, GRIDS, FILES]
