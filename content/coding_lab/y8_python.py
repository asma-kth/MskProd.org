"""Coding Lab, Year 8 Python: 21 tasks, seven for each lesson."""
from .model import C, H, Lab, PyTask, S

# -------------------------------------------------------------------- Loops
def _saving(goal, weekly):
    """The two answers for Savings goal, and one for a student who asks what they are saving for."""
    return [[["cost", "price", "goal", "target", "need", "worth", "want to save"], goal], [["week", "save", "savings"], weekly],
            [["how much", "how many", "amount"], goal], [["want", "buy", "item", "thing", "what"], "Bike"]]


_ROUNDS = ["how many round", "number of round", "rounds of"]      # "How many rounds of star jumps?" asks for the rounds

LOOPS = Lab(
    "python-loops", "python-loops-and-lists", "Loops", 8, "python",
    lead="Repeat code with `for` when you know how many times, and `while` when you do not.",
    tasks=[
        PyTask(
            "Times table helper",
            "Print any times table in three lines of code.",
            code='''
                number = int(input("Which times table? "))    #@1
                for i in range(1, 11)«:»                      #@2-5
                for i in range(1, 13):                        #@6
                    print(i, "x", number, "=", i * number)    #@3
                print("Well done!")                           #@5
            ''',
            demo=["7"],
            steps=[
                S("Ask which times table to print."),
                S("Start a loop that counts from 1 to 10: `range(1, 11)` stops just before 11."),
                S("Inside the loop, print one line of the table: `i` goes up by 1 each time round."),
                S("Run it and type `7`.", run=["7"], code=False),
                S("Go back to the edge and add a message: it prints once, because it is outside the loop."),
                S("Change one number in your code so that the table goes up to 12.", code=False),
            ],
            checks=[
                C("The 7 times table is right", "Start `range` at 1, and multiply `i` by `number` inside the loop.", type=["7"], has=[1, 7, 49, 70]),
                C("It goes up to 12 and stops there", "`range` stops before its last number, so to reach 12 it needs 13.",
                  tests=[{"type": ["7"], "has": [84], "hasnt": [91]}, {"type": ["9"], "has": [108], "hasnt": [117]}]),
                C("One `for` loop prints every line", "Let the loop do the repeating, with one `print` inside it.", uses={"for": 1}, type=["7"], lines=12),
            ],
            wrong=[
                ('n = int(input("Table? "))\nfor i in range(1, 13):\n    print(i, "x", n, "=", i + n)', 1),
                ('n = int(input("Table? "))\nfor i in range(1, 11):\n    print(i, "x", n, "=", i * n)', 2),
                ('n = int(input("Table? "))\nprint(n)\nprint(n * 2)\nprint(49)\nprint(70)\nprint(84)', 3),
            ]),
        PyTask(
            "Step counter",
            "Add up a week of steps, like a fitness watch does.",
            code='''
                total = {{0}}                                       #@1
                for day in range(1, {{8}}):                         #@2
                    print("Day", day)                               #@3
                    steps = int(input("How many steps? "))
                    total = total + {{steps}}                       #@4
                print("Steps this week:", total)                    #@5
                print("Average per day:", total / 7)
            ''',
            demo=["6000", "8200", "7500", "4300", "9000", "11000", "3000"],
            steps=[
                S("Make a total before the loop: what should it hold before you count anything?"),
                S("Loop once for each of the 7 days: which number must `range` stop before?"),
                S("Inside the loop, print the day and ask how many steps were walked."),
                S("Add that day's steps to the total: what goes in the gap?"),
                S("After the loop, print the total and the average for each day.",
                  run=["6000", "8200", "7500", "4300", "9000", "11000", "3000"]),
            ],
            checks=[
                C("It asks for 7 days, then stops", "Count from 1 to 7 with `range(1, 8)`.",
                  type=["1000", "2000", "3000", "4000", "5000", "6000", "7000"], asks=7, ends=True),
                C("The total is right", "Start `total` at 0, and add the steps inside the loop.",
                  type=["1000", "2000", "3000", "4000", "5000", "6000", "7000"], has=[28000]),
                C("The average is right", "Divide the total by 7, after the loop has finished.",
                  type=["1000", "2000", "3000", "4000", "5000", "6000", "7000"], last=True, has=[4000]),
            ],
            right=['total = 0\nfor d in range(7):\n    total += int(input("Steps? "))\nprint(total)\nprint(total / 7)'],
            wrong=[
                ('total = 0\nfor d in range(1, 7):\n    s = int(input("Steps? "))\n    total = total + s\nprint(total)\nprint(total / 7)', 1),
                ('total = 0\nfor d in range(1, 8):\n    s = int(input("Steps? "))\n    total = s\nprint(total)\nprint(total / 7)', 2),
                ('total = 0\nfor d in range(1, 8):\n    s = int(input("Steps? "))\n    total = total + s\nprint(total)\nprint(total / 5)', 3),
            ]),
        PyTask(
            "Vault door",
            "Change a vault lock so that it counts every try.",
            example='''
                pin = ""
                while pin != "2580":
                    pin = input("Enter the PIN: ")
                print("The door opens.")
            ''',
            code='''
                tries = 0                                #@3
                pin = ""                                 #@1
                while pin != "2580":
                    pin = input("Enter the PIN: ")
                    tries = tries + 1                    #@3
                    if pin != "2580":                    #@4
                        print("Wrong PIN, try again.")
                print("The door opens.")                 #@1
                print("Tries:", tries)                   #@3
            ''',
            demo=["1234", "2580"],
            steps=[
                S("How many times will this program ask for the PIN? Decide, then type it in.", code="example"),
                S("Run it with two wrong PINs and then `2580`: were you right?", run=["1111", "1234", "2580"], on="example"),
                S("Now count the tries: start `tries` at 0, add 1 inside the loop, and print it at the end.", run=["1234", "2580"]),
                S("Inside the loop, print `Wrong PIN, try again.` only when the PIN is wrong.", run=["1234", "2580"]),
                S("Get it right first time: it should say 1 try and give no warning.", run=["2580"], code=False),
            ],
            checks=[
                C("It keeps asking until the PIN is right", "The loop carries on while `pin != \"2580\"`.",
                  type=["1111", "2222", "3333", "2580"], ends=True),
                C("It counts the tries", "Add 1 to `tries` inside the loop, every time round.",
                  tests=[{"type": ["1111", "2222", "2580"], "last": True, "has": [3], "hasnt": [2, 4]}, {"type": ["2580"], "last": True, "has": [1]}]),
                C("It warns only when the PIN is wrong", "Put the warning inside an `if`, inside the loop.",
                  tests=[{"type": ["1111", "2222", "2580"], "times": ["wrong", 2]}, {"type": ["2580"], "hasnt": ["wrong"]}]),
            ],
            wrong=[
                ('pin = input("PIN: ")\nif pin != "2580":\n    print("Wrong PIN, try again.")\n    pin = input("PIN: ")\nprint("The door opens.")\nprint("Tries:", 1)', 1),
                ('tries = 0\npin = ""\nwhile pin != "2580":\n    pin = input("PIN: ")\n    if pin != "2580":\n        print("Wrong PIN, try again.")\ntries = tries + 1\nprint("Tries:", tries)', 2),
                ('tries = 0\npin = ""\nwhile pin != "2580":\n    pin = input("PIN: ")\n    tries = tries + 1\n    print("Wrong PIN, try again.")\nprint("Tries:", tries)', 3),
            ]),
        PyTask(
            "Savings goal",
            "Find out how many weeks it takes to save for something you want.",
            code='''
                goal = int(input("What does it cost? "))                #@1
                weekly = int(input("How much do you save a week? "))
                saved = 0                                               #@2
                weeks = 0
                while saved < goal:                                     #@3
                    saved = saved + weekly
                    weeks = weeks + 1
                    print("Week", weeks, "you have", saved)             #@4
                print("You can buy it after", weeks, "weeks")           #@5
            ''',
            demo=["100", "30"],
            steps=[
                S("Ask what it costs, then ask how much you save each week."),
                S("Start two variables at 0: one for the money saved, and one for the weeks."),
                S("While the money saved is less than the cost, add one week of savings and one week."),
                S("Inside the loop, print the week number and the money so far.", run=["100", "30"]),
                S("After the loop, print how many weeks it took.", run=["100", "30"]),
            ],
            checks=[
                C("Saving 30 a week reaches 100 in 4 weeks", "Go round again while `saved < goal`.",
                  type=_saving("100", "30"), has=[120, 4], hasnt=[150, 5], times=["4", 2]),
                C("Saving 20 a week reaches 60 in exactly 3 weeks", "Use `<`, not `<=`, so it stops as soon as there is enough.",
                  type=_saving("60", "20"), has=[60, 3], hasnt=[80, 4]),
                C("It prints a line for every week", "The `print` for each week is indented inside the `while` loop.",
                  type=_saving("50", "10"), has=[10, 20, 30, 40, 50], uses={"while": 1}),
            ],
            hints=[
                H("A `while` loop needs something inside it that changes.", '''
                    fuel = 30
                    while fuel > 0:
                        fuel = fuel - 10
                        print("Fuel left:", fuel)
                    print("Out of fuel")
                '''),
                H("If your loop never ends, check that `saved` goes up inside it."),
            ],
            wrong=[
                ('g = int(input("Cost? "))\nw = int(input("Save a week? "))\ns = 0\nn = 0\nwhile s < g:\n    s = s + w\n    print("Week", n, "you have", s)\n    n = n + 1\nprint("After", n - 1, "weeks")', 1),
                ('g = int(input("Cost? "))\nw = int(input("Save a week? "))\ns = 0\nn = 0\nwhile s <= g:\n    s = s + w\n    n = n + 1\n    print("Week", n, "you have", s)\nprint("After", n, "weeks")', 2),
                ('g = int(input("Cost? "))\nw = int(input("Save a week? "))\ns = 0\nn = 0\nwhile s < g:\n    s = s + w\n    n = n + 1\nprint("After", n, "weeks you have", s)', 3),
            ]),
        PyTask(
            "Guess the number",
            "Build a guessing game that gives clues until the player wins.",
            code='''
                import random
                secret = random.randint(1, 20)
                guess = 0
                count = 0
                print("I am thinking of a number from 1 to 20.")
                while guess != secret:
                    guess = int(input("Your guess: "))
                    count = count + 1
                    if guess < secret:
                        print("Too low")
                    elif guess > secret:
                        print("Too high")
                print("Correct! Guesses:", count)
            ''',
            demo=["10", "5", "8", "7"], random=[7],
            steps=[
                S("Let the computer pick a secret number from 1 to 20: the first hint shows how."),
                S("Keep asking for a guess until the player gets it right."),
                S("After every wrong guess, print `Too low` or `Too high`."),
                S("At the end, print how many guesses it took."),
            ],
            checks=[
                C("The computer picks a number from 1 to 20 at random", "Start with `import random`, then use `random.randint(1, 20)`.",
                  tests=[{"uses": {"import random": 1}, "code": r"\b(randint|randrange|choice)\("},
                         {"random": [99], "type": ["20"], "ends": True}, {"random": [0], "type": ["1"], "ends": True}]),
                C("It keeps asking until the guess is right", "Loop while the guess is not equal to the secret: `while guess != secret:`.",
                  type=["15", "3", "9", "7"], random=[7], ends=True),
                C("It says `Too high` and `Too low` at the right time", "Compare the guess with the secret using `<` and `>`.",
                  tests=[{"type": ["15", "3", "7"], "random": [7], "order": ["too high", "too low"]},
                         {"type": ["3", "15", "7"], "random": [7], "order": ["too low", "too high"]},
                         {"type": ["7"], "random": [7], "last": True, "hasnt": ["too low", "too high"]}]),
                C("It counts the guesses", "Start a count at 0, and add 1 inside the loop.",
                  tests=[{"type": ["15", "3", "9", "8", "7"], "random": [7], "has": [5]}, {"type": ["7"], "random": [7], "has": [1]}]),
            ],
            hints=[
                H("These lines pick a secret number and give the loop a wrong guess to start with.", '''
                    import random
                    secret = random.randint(1, 20)
                    guess = 0
                '''),
                H("Turn each guess into a whole number with `int`, or it can never match the secret."),
            ],
            wrong=[
                ('secret = 7\nguess = 0\nn = 0\nwhile guess != secret:\n    guess = int(input("? "))\n    n = n + 1\n    if guess < secret:\n        print("Too low")\n    elif guess > secret:\n        print("Too high")\nprint(n)', 1),
                ('import random\nsecret = random.randint(1, 20)\nfor i in range(2):\n    guess = int(input("? "))\n    if guess < secret:\n        print("Too low")\n    elif guess > secret:\n        print("Too high")\nprint(2)', 2),
                ('import random\nsecret = random.randint(1, 20)\nguess = 0\nn = 0\nwhile guess != secret:\n    guess = int(input("? "))\n    n = n + 1\n    if guess < secret:\n        print("Too high")\n    elif guess > secret:\n        print("Too low")\nprint(n)', 3),
                ('import random\nsecret = random.randint(1, 20)\nguess = 0\nn = 0\nwhile guess != secret:\n    guess = int(input("? "))\n    if guess < secret:\n        print("Too low")\n        n = n + 1\n    elif guess > secret:\n        print("Too high")\n        n = n + 1\nprint(n)', 4),
            ]),
        PyTask(
            "Workout coach",
            "Build a coach that counts every round, every star jump and every rest.",
            code='''
                rounds = int(input("How many rounds, 1 to 5? "))        #@1
                while rounds < 1 or rounds > 5:                         #@2
                    rounds = int(input("Choose from 1 to 5: "))
                jumps = int(input("Star jumps in each round? "))        #@3
                total = 0                                               #@7
                for number in range(1, rounds + 1):                     #@4
                    print("ROUND", number)
                    for jump in range(1, jumps + 1):                    #@5
                        print("Jump", jump)
                        total = total + 1                               #@7
                    if number < rounds:                                 #@6
                        for second in range(3, 0, -1):
                            print("Rest", second)
                print("Finished! Star jumps:", total)                   #@7
            ''',
            demo=["2", "3"],
            steps=[
                S("Ask how many rounds they want, from 1 to 5.", run=["2"]),
                S("While the answer is under 1 or over 5, ask again.", run=["9", "0", "2"],
                  code='''
                    month = int(input("Month, 1 to 12? "))
                    while month < 1 or month > 12:
                        month = int(input("Type 1 to 12: "))
                    print("Month", month)
                  '''),
                S("Ask how many star jumps they will do in each round.", run=["2", "3"]),
                S("Use a `for` loop to print `ROUND 1`, `ROUND 2` and so on. `range` stops before its last number, so add 1.", run=["2", "3"],
                  code='''
                    pages = 3
                    for page in range(1, pages + 1):
                        print("Page", page)
                  '''),
                S("Put a second loop inside the first: in every round it prints `Jump 1`, `Jump 2` and so on.", run=["2", "3"],
                  code='''
                    for week in range(1, 3):
                        print("WEEK", week)
                        for day in range(1, 4):
                            print("Day", day)
                  '''),
                S("After each round, count down `Rest 3`, `Rest 2`, `Rest 1`. The last round needs no rest.", run=["2", "3"],
                  code='''
                    for number in range(5, 0, -1):
                        print(number)
                    print("Lift off!")
                  '''),
                S("Count every jump: start `total` at 0, add 1 inside the inner loop, and print it at the end.", run=["2", "3"]),
                S("Make it real: put `import time` at the top, and `time.sleep(1)` after each count.",
                  code='''
                    import time
                    print("Ready...")
                    time.sleep(1)
                    print("Go!")
                  '''),
            ],
            checks=[
                C("It asks again until the rounds are from 1 to 5", "Use `while rounds < 1 or rounds > 5:`, and ask again inside the loop.",
                  tests=[{"type": [[_ROUNDS, "0"], [_ROUNDS, "9"], [_ROUNDS, "2"], [["jump", "star"], "3"]], "ends": True, "has": [["round 2", "round: 2"]], "hasnt": ["round 3", "round: 3"]},
                         {"type": [[_ROUNDS, "6"], [_ROUNDS, "5"], [["jump", "star"], "1"]], "ends": True, "has": [["round 5", "round: 5"]], "hasnt": ["round 6", "round: 6"]}]),
                C("Every round counts every jump", "The loop for the jumps is indented inside the loop for the rounds.",
                  type=[[_ROUNDS, "2"], [["jump", "star"], "3"]], uses={"nested loop": 1},
                  order=[["round 1", "round: 1"], ["jump 1", "jump: 1"], ["jump 2", "jump: 2"], ["jump 3", "jump: 3"], ["round 2", "round: 2"], ["jump 1", "jump: 1"], ["jump 2", "jump: 2"], ["jump 3", "jump: 3"]]),
                C("A rest counts down 3, 2, 1 between rounds, but not after the last one", "Put the countdown inside `if number < rounds:`, so that the last round skips it.",
                  tests=[{"type": [[_ROUNDS, "2"], [["jump", "star"], "1"]], "order": [["round 1", "round: 1"], ["rest 3", "rest: 3"], ["rest 2", "rest: 2"], ["rest 1", "rest: 1"], ["round 2", "round: 2"]], "hasnt": ["rest 4", "rest: 4"]},
                         {"type": [[_ROUNDS, "1"], [["jump", "star"], "1"]], "hasnt": ["rest 3", "rest: 3", "rest 1", "rest: 1"]}]),
                C("The total is right", "Add 1 to `total` inside the inner loop, once for every jump.",
                  tests=[{"type": [[_ROUNDS, "3"], [["jump", "star"], "5"]], "has": [15]}, {"type": [[_ROUNDS, "2"], [["jump", "star"], "10"]], "has": [20]}]),
            ],
            hints=[
                H("Count the spaces: 4 for what happens in every round, and 8 for what happens in every jump."),
                H("`range(3, 0, -1)` starts at 3 and goes down by 1 each time, stopping before 0."),
            ],
            right=['r = int(input("Rounds? "))\nwhile not 1 <= r <= 5:\n    r = int(input("Rounds? "))\nj = int(input("Star jumps? "))\nfor a in range(r):\n    print("Round", a + 1)\n    for b in range(j):\n'
                   '        print("Jump " + str(b + 1))\n    if a + 1 != r:\n        for c in [3, 2, 1]:\n            print("Rest", c)\nprint(r * j)',
                   '''
                    import time
                    print("WORKOUT TIME")
                    rounds = int(input("How many rounds of star jumps do you want to do? "))
                    while rounds > 5 or rounds < 1:
                        print("That is not allowed")
                        rounds = int(input("Try again: "))
                    star = int(input("How many star jumps in each round? "))
                    total = 0
                    for r in range(rounds):
                        print(f"Round {r + 1}")
                        for s in range(star):
                            print(f"Jump {s + 1}")
                            total += 1
                            time.sleep(1)
                        if r != rounds - 1:
                            for t in range(3):
                                print(f"Rest {3 - t}")
                                time.sleep(1)
                    print(f"You did {total} star jumps!")
                   '''],
            wrong=[
                ('r = int(input("Rounds? "))\nj = int(input("Star jumps? "))\nfor a in range(1, r + 1):\n    print("Round", a)\n    for b in range(1, j + 1):\n        print("Jump", b)', 1),
                ('r = int(input("Rounds? "))\nwhile r < 1 or r > 5:\n    r = int(input("Rounds? "))\nj = int(input("Star jumps? "))\nfor a in range(1, r + 1):\n    print("Round", a)\nfor b in range(1, j + 1):\n    print("Jump", b)', 2),
                ('r = int(input("Rounds? "))\nwhile r < 1 or r > 5:\n    r = int(input("Rounds? "))\nj = int(input("Star jumps? "))\nfor a in range(1, r + 1):\n    print("Round", a)\n    for b in range(1, j + 1):\n        print("Jump", b)\n'
                 '    for c in range(3, 0, -1):\n        print("Rest", c)', 3),
                ('r = int(input("Rounds? "))\nwhile r < 1 or r > 5:\n    r = int(input("Rounds? "))\nj = int(input("Star jumps? "))\nt = 0\nfor a in range(1, r + 1):\n    print("Round", a)\n    for b in range(1, j + 1):\n        print("Jump", b)\n'
                 '    t = t + 1\nprint(t)', 4),
            ]),
        PyTask(
            "Snakes and ladders",
            "Program a board game where the player races to square 30, up ladders and down snakes.",
            code='''
                import random
                place = 0
                rolls = 0
                while place < 30:
                    input("Press Enter to roll. ")
                    dice = random.randint(1, 6)
                    rolls = rolls + 1
                    print("You rolled", dice)
                    if place + dice <= 30:
                        place = place + dice
                    if place == 4:
                        print("A ladder! Climb to 14.")
                        place = 14
                    elif place == 9:
                        print("A ladder! Climb to 20.")
                        place = 20
                    elif place == 17:
                        print("A snake! Slide down to 6.")
                        place = 6
                    elif place == 28:
                        print("A snake! Slide down to 12.")
                        place = 12
                    print("You are on square", place)
                print("You win! Rolls:", rolls)
            ''',
            demo=[""] * 6, random=[4, 3, 3, 6, 5, 4],
            steps=[
                S("The player starts on square 0. Each time they press Enter, roll a dice from 1 to 6 and move that far."),
                S("Two ladders go up: from 4 to 14, and from 9 to 20."),
                S("Two snakes go down: from 17 to 6, and from 28 to 12."),
                S("To win, they must land on exactly 30: a roll that would go past 30 does not move them."),
                S("After every roll, print the number they rolled and the square they are on."),
                S("Count the rolls, and print how many it took to win."),
            ],
            checks=[
                C("The dice gives a random number from 1 to 6", "Start with `import random`, then use `random.randint(1, 6)` inside the loop.",
                  tests=[{"uses": {"import random": 1, "while": 1}, "code": r"\b(randint|randrange|choice)\("},
                         {"random": [995], "type": [""] * 60, "has": [5], "last": True},
                         {"random": [0, 995, 995, 995, 995, 5], "type": [""] * 60, "has": [6], "last": True}]),
                C("Both ladders take the player up", "After each move, test for square 4 and for square 9, and change `place`.",
                  tests=[{"random": [4, 6, 6, 3, 1], "type": [""] * 60, "has": [5], "last": True}, {"random": [6, 3, 5, 5], "type": [""] * 60, "has": [4], "last": True}]),
                C("Both snakes take the player down", "Test for square 17 and for square 28 in the same way as the ladders.",
                  tests=[{"random": [6, 6, 5, 6, 6, 6, 6], "type": [""] * 60, "has": [7], "last": True}, {"random": [6, 6, 6, 6, 4, 6, 6, 6], "type": [""] * 60, "has": [8], "last": True}]),
                C("Only a roll that lands on exactly 30 wins, and every roll counts", "Move only `if place + dice <= 30`, but add 1 to the count every time.",
                  random=[6, 6, 6, 6, 5, 2, 1], type=[""] * 60, has=[7], last=True),
                C("The square is on the screen after every roll", "Print `place` at the end of the loop, after the ladders and the snakes.",
                  random=[4, 6, 6, 3, 1], type=[""] * 60, order=["14", "20", "26", "29", "30"]),
            ],
            hints=[
                H("A loop can wait for the Enter key, and move something on a little each time.", '''
                    import random
                    metres = 0
                    while metres < 100:
                        input("Press Enter to run. ")
                        metres = metres + random.randint(20, 40)
                        print("You have run", metres)
                ''', run=["", "", "", ""]),
                H("A ladder is an `if` that changes the square: `if place == 4:` and then `place = 14`."),
                H("Before you move, test where the roll would take them. If it is past 30, leave `place` as it is."),
            ],
            right=['import random\np = 0\nn = 0\njump = {4: 14, 9: 20, 17: 6, 28: 12}\nwhile p != 30:\n    d = random.randint(1, 6)\n    n += 1\n    print("Roll", d)\n    if p + d > 30:\n        print("Too far")\n    else:\n'
                   '        p += d\n        p = jump.get(p, p)\n    print("Square", p)\nprint("Done in", n)'],
            wrong=[
                ('import random\np = 0\nn = 0\nd = 5\nwhile p < 30:\n    n = n + 1\n    p = p + d\n    print(d, p)\nprint(n)', 1),
                ('import random\np = 0\nn = 0\nwhile p < 30:\n    input("Enter ")\n    d = random.randint(1, 6)\n    n = n + 1\n    if p + d <= 30:\n        p = p + d\n    if p == 4:\n        p = 14\n    print(d, p)\nprint("Rolls", n)', 2),
                ('import random\np = 0\nn = 0\nwhile p < 30:\n    input("Enter ")\n    d = random.randint(1, 6)\n    n = n + 1\n    if p + d <= 30:\n        p = p + d\n    if p == 4:\n        p = 14\n    if p == 9:\n        p = 20\n    if p == 17:\n        p = 6\n    print(d, p)\nprint("Rolls", n)', 3),
                ('import random\np = 0\nn = 0\nwhile p < 30:\n    input("Enter ")\n    d = random.randint(1, 6)\n    n = n + 1\n    p = p + d\n    if p == 4:\n        p = 14\n    if p == 9:\n        p = 20\n    if p == 17:\n        p = 6\n    if p == 28:\n        p = 12\n    print(d, p)\nprint("Rolls", n)', 4),
                ('import random\np = 0\nn = 0\nwhile p < 30:\n    input("Enter ")\n    d = random.randint(1, 6)\n    n = n + 1\n    if p + d <= 30:\n        p = p + d\n    print(d, p)\n    if p == 4:\n        p = 14\n    if p == 9:\n        p = 20\n    if p == 17:\n        p = 6\n    if p == 28:\n        p = 12\nprint("Rolls", n)', 5),
            ]),
    ])

# -------------------------------------------------------------------- Lists
LISTS = Lab(
    "python-lists", "python-loops-and-lists", "Lists", 8, "python",
    lead="Keep many values in one list, then loop through them.",
    tasks=[
        PyTask(
            "Camping bag",
            "Pack a bag for a camping trip and check what is inside.",
            goal="steps",
            code='''
                bag = «[»"torch", "map"«]»                #@1
                print("First item:", bag[0])              #@2
                bag.append("water")                       #@3
                print("Things packed:", len(bag))         #@4
                for item in bag:                          #@5
                    print("*", item)
            ''',
            steps=[
                S("Make a list called `bag` with two things in it: a list has square brackets."),
                S("Print the first item: positions in a list start at 0."),
                S("Add one more thing to the end of the list with `append`."),
                S("`len` counts the items, so print how many things are packed.", run=[]),
                S("Loop through the list to print every item on a line of its own.", run=[]),
                S("Make it yours: use `append` until there are at least five things for a trip you would like.", code=False),
            ],
            checks=[
                C("The bag holds at least five things, and `len` counts them", "Call your list `bag`, add more items with `append`, and print `len(bag)`.",
                  uses={"len()": 1}, gives=[["len(bag) >= 5", True]]),
                C("It uses `append`", "Write `bag.append(\"tent\")` with your own item.", uses={"append()": 1}),
                C("A loop prints every item", "Use `for item in bag:` with an indented `print(item)`.", uses={"for": 1},
                  shows=["bag[0]", "bag[1]", "bag[2]", "bag[-1]"], lines=6),
            ],
            answer='''
                bag = ["towel", "sun cream"]
                print("First item:", bag[0])
                bag.append("goggles")
                bag.append("water")
                bag.append("snacks")
                print("Things packed:", len(bag))
                for item in bag:
                    print("*", item)
            ''',
            wrong=[
                ('bag = ["torch", "map"]\nprint("First item:", bag[0])\nbag.append("water")\nprint("Things packed:", len(bag))\nfor item in bag:\n    print("*", item)', 1),
                ('bag = ["a1", "b1", "c1", "d1", "e1"]\nprint(len(bag))\nfor item in bag:\n    print(item)', 2),
                ('bag = ["a1", "b1", "c1", "d1"]\nbag.append("e1")\nprint(bag[0])\nprint(bag[1])\nprint(bag[2])\nprint(bag)', 3),
            ]),
        PyTask(
            "High scores",
            "Find the best, the worst and the average score in a list.",
            goal="steps",
            code='''
                scores = [45, 90, 30, 75, 60]                   #@1
                print("Games played:", {{len}}(scores))         #@2
                print("Best score:", {{max}}(scores))
                print("Worst score:", {{min}}(scores))
                average = {{sum}}(scores) / len(scores)         #@3
                print("Average:", average)
                print("In order:", {{sorted}}(scores))          #@4
            ''',
            steps=[
                S("Store five scores in a list."),
                S("Choose `len`, `max` or `min` for each gap."),
                S("An average is all the scores added up, then shared by how many there are: which word adds them up?"),
                S("Which word puts them in order? Now run it.", run=[]),
                S("Add a sixth score to the list and run it again: every answer should change by itself.", code=False),
            ],
            checks=[
                C("It shows how many, the best and the worst", "Use `len`, `max` and `min` with your list called `scores`.",
                  shows=["len(scores)", "max(scores)", "min(scores)"], uses={"max()": 1, "min()": 1}),
                C("The average is right", "Divide `sum(scores)` by `len(scores)`, not by a number you typed.",
                  shows=["(sum(scores) / len(scores), round(sum(scores) / len(scores), 1), round(sum(scores) / len(scores)))"],
                  uses={"sum()": 1, "len()": 1}, code=r"/\s*(?:len\(|[A-Za-z_])"),
                C("The scores are printed in order", "`sorted(scores)` gives them from smallest to largest.",
                  shows=["(str(sorted(scores)), str(sorted(scores, reverse=True)), ' '.join(str(s) for s in sorted(scores)), ' '.join(str(s) for s in sorted(scores, reverse=True)))"]),
                C("There are at least six scores", "Add one more number inside the square brackets.", gives=[["len(scores) >= 6", True]]),
            ],
            answer='''
                scores = [45, 90, 30, 75, 60, 84]
                print("Games played:", len(scores))
                print("Best score:", max(scores))
                print("Worst score:", min(scores))
                average = sum(scores) / len(scores)
                print("Average:", average)
                print("In order:", sorted(scores))
            ''',
            wrong=[
                ('scores = [45, 90, 30, 75, 60, 10]\nprint(len(scores))\nprint(min(scores))\nprint(sum(scores) / len(scores))\nprint("Best", 60)', 1),
                ('scores = [45, 90, 30, 75, 60, 10]\nprint(len(scores), max(scores), min(scores))\nprint(sum(scores) / 5)\nprint(sorted(scores))', 2),
                ('scores = [45, 90, 30, 75, 60, 10]\nprint(len(scores), max(scores), min(scores))\nprint(sum(scores) / len(scores))\nprint(scores)', 3),
                ('scores = [45, 90, 30, 75, 60]\nprint(len(scores), max(scores), min(scores))\nprint(sum(scores) / len(scores))\nprint(sorted(scores))', 4),
            ]),
        PyTask(
            "Party playlist",
            "Change a playlist by adding and removing songs.",
            example='''
                songs = ["Sunrise", "Big City", "Rain"]
                number = 1
                for song in songs:
                    print(number, song)
                    number = number + 1
            ''',
            code='''
                songs = ["Sunrise", "Big City", "Rain"]    #@1
                new = input("Add a song: ")                #@3
                songs.append(new)
                old = input("Skip a song: ")               #@4
                if old in songs:
                    songs.remove(old)
                number = 1                                 #@1
                for song in songs:
                    print(number, song)
                    number = number + 1
                print("Songs to play:", len(songs))        #@5
            ''',
            demo=["Thunder", "Big City"],
            steps=[
                S("What will this program print? Decide, then type it in.", code="example"),
                S("Run it: were you right?", run=[], on="example"),
                S("Now change it: before the loop, ask for a new song and add it to the end.", run=["Thunder"]),
                S("Ask for a song to skip and `remove` it, but only `if` it is in the list.", run=["Thunder", "Big City"],
                  code='''
                    colours = ["red", "green"]
                    old = "red"
                    if old in colours:
                        colours.remove(old)
                  '''),
                S("After the loop, print how many songs are left to play.", run=["Thunder", "Big City"]),
            ],
            checks=[
                C("A new song joins the end of the numbered list", "Use `songs.append( )` before the loop, and add 1 to `number` inside it.",
                  type=["Zebra Dance", "Rain"], has=[1, 2, 3], gives=[["songs[-1]", "Zebra Dance"]], order=["1", "Zebra Dance"]),
                C("The song to skip is taken out", "Use `songs.remove( )` before the loop.",
                  type=["Zebra Dance", "Rain"], gives=[["'Rain' in songs", False]], uses={"remove()": 1}),
                C("Skipping a song that is not there does not crash it", "Check first with `if old in songs:`.",
                  type=["Zebra Dance", "No Such Song"], lines=5, gives=[["len(songs) >= 4", True]]),
                C("It prints how many songs are left", "Print `len(songs)` after the loop.", uses={"len()": 1},
                  type=["Zebra Dance", "Rain"], shows=["len(songs)"]),
            ],
            wrong=[
                ('songs = ["Sunrise", "Big City", "Rain"]\nnew = input("Add: ")\nold = input("Skip: ")\nif old in songs:\n    songs.remove(old)\nn = 1\nfor s in songs:\n    print(n, s)\n    n = n + 1\nprint(len(songs), new)', 1),
                ('songs = ["Sunrise", "Big City", "Rain"]\nnew = input("Add: ")\nold = input("Skip: ")\nsongs.append(new)\nn = 1\nfor s in songs:\n    print(n, s)\n    n = n + 1\nprint(len(songs))', 2),
                ('songs = ["Sunrise", "Big City", "Rain"]\nsongs.append(input("Add: "))\nsongs.remove(input("Skip: "))\nn = 1\nfor s in songs:\n    print(n, s)\n    n = n + 1\nprint(len(songs))', 3),
                ('songs = ["Sunrise", "Big City", "Rain"]\nsongs.append(input("Add: "))\nold = input("Skip: ")\nif old in songs:\n    songs.remove(old)\nfor s in songs:\n    print("*", s)', 4),
            ]),
        PyTask(
            "Weather station",
            "Collect five temperatures and write a weather report.",
            code='''
                temps = []                                    #@1
                for day in range(5):                          #@2
                    temp = int(input("Temperature: "))
                    temps.append(temp)
                print("This week:", temps)                    #@3
                print("Hottest:", max(temps))                 #@4
                print("Coldest:", min(temps))
                print("Average:", sum(temps) / len(temps))
                warm = 0                                      #@5
                for temp in temps:
                    if temp > 20:
                        warm = warm + 1
                print("Warm days:", warm)
            ''',
            demo=["18", "21", "25", "16", "20"],
            steps=[
                S("Start with an empty list, which is a pair of square brackets with nothing inside."),
                S("Loop 5 times: ask for a temperature, and add it to the list each time."),
                S("After the loop, print the whole list.", run=["18", "21", "25", "16", "20"]),
                S("Print the hottest day, the coldest day and the average.", run=["18", "21", "25", "16", "20"]),
                S("Loop through the list to count the days above 20 degrees, then print how many there were.",
                  run=["18", "21", "25", "16", "20"]),
            ],
            checks=[
                C("Five answers go into one list", "Inside the loop, `append` each new temperature.",
                  type=["11", "24", "30", "9", "26"], ends=True, has=[["11, 24, 30, 9, 26", "11.0, 24.0, 30.0, 9.0, 26.0", "11 24 30 9 26"]]),
                C("It finds the hottest, the coldest and the average", "Use `max`, `min`, `sum` and `len` on the list.",
                  type=["11", "24", "30", "9", "26"], has=[30, 9, 20], uses={"max()": 1, "min()": 1, "sum()": 1}),
                C("It counts the days above 20", "Start a count at 0, loop through the list, and add 1 when a day is above 20.",
                  tests=[{"type": ["11", "24", "30", "9", "26"], "has": [3], "uses": {"if": 1}},
                         {"type": ["21", "22", "23", "24", "20"], "has": [4]}]),
            ],
            hints=[
                H("This fills an empty list with three names.", '''
                    team = []
                    for i in range(3):
                        name = input("Name: ")
                        team.append(name)
                    print(team)
                '''),
                H("To count, start at 0 and add 1 inside an `if`, inside the loop."),
            ],
            wrong=[
                ('temps = []\nfor d in range(5):\n    t = int(input("Temp: "))\ntemps.append(t)\nprint(temps)\nprint(max(temps), min(temps), sum(temps) / len(temps))\nw = 0\nfor t in temps:\n    if t > 20:\n        w = w + 1\nprint(w)', 1),
                ('temps = []\nfor d in range(5):\n    temps.append(int(input("Temp: ")))\nprint(temps)\nprint(max(temps), min(temps), sum(temps))\nw = 0\nfor t in temps:\n    if t > 20:\n        w = w + 1\nprint("Warm", w)', 2),
                ('temps = []\nfor d in range(5):\n    temps.append(int(input("Temp: ")))\nprint(temps)\nprint(max(temps), min(temps), sum(temps) / len(temps))\nw = 0\nfor t in temps:\n    if t >= 20:\n        w = w + 1\nprint("Warm", w)', 3),
            ]),
        PyTask(
            "Quiz master",
            "Keep questions and answers in two lists, and run a quiz from them.",
            code='''
                questions = ["Capital of France?",
                             "Legs on a spider?",
                             "What is 7 x 8?"]
                answers = ["paris", "8", "56"]
                score = 0
                for i in range(len(questions)):
                    print(questions[i])
                    reply = input("Your answer: ")
                    if reply.lower() == answers[i]:
                        print("Correct!")
                        score = score + 1
                    else:
                        print("The answer was", answers[i])
                print("You scored", score, "out of", len(questions))
            ''',
            demo=["Paris", "6", "56"],
            steps=[
                S("Put at least three questions in a list called `questions`, and their answers in the same order in `answers`."),
                S("Loop through them, asking one question at a time."),
                S("Say if each reply is right, and add 1 to the score when it is."),
                S("At the end, print the score out of the number of questions."),
            ],
            checks=[
                C("There are at least three questions, each with its answer", "Give both lists the same number of items, and show `questions[i]` inside the loop.",
                  type=["zzz"] * 30, shows=["questions[0]", "questions[-1]"], gives=[["len(questions) >= 3", True], ["len(questions) == len(answers)", True]]),
                C("All the right answers score full marks", "Compare each reply with `answers[i]`, and add 1 when they match.",
                  typefrom="answers", shows=["len(questions)"],
                  gives=[["len(questions) in ([score] if 'score' in globals() else [v for v in globals().values() if type(v) is int])", True,
                          "I typed all your answers, and the score was not full marks."]]),
                C("Wrong answers score nothing", "Only add to the score inside the `if`.",
                  type=["zzz"] * 30, has=[0],
                  gives=[["0 in ([score] if 'score' in globals() else [v for v in globals().values() if type(v) is int])", True,
                          "I typed only wrong answers, and the score was not 0."]]),
                C("One loop asks every question", "Use `for i in range(len(questions)):`, so new questions work by themselves.",
                  uses={"loop": 1, "square brackets": 2}),
            ],
            hints=[
                H("`i` picks the matching item from each list.", '''
                    names = ["Ali", "Bea"]
                    ages = [12, 13]
                    for i in range(len(names)):
                        print(names[i], "is", ages[i])
                '''),
                H("Store the answers as text, because `input` always gives text."),
            ],
            wrong=[
                ('questions = ["a?", "b?"]\nanswers = ["1", "2"]\nscore = 0\nfor i in range(len(questions)):\n    r = input(questions[i])\n    if r == answers[i]:\n        score = score + 1\nprint(score, "out of", len(questions))', 1),
                ('questions = ["a?", "b?", "c?"]\nanswers = [1, 2, 3]\nscore = 0\nfor i in range(len(questions)):\n    r = input(questions[i])\n    if r == answers[i]:\n        score = score + 1\nprint(score, "out of", len(questions))', 2),
                ('questions = ["a?", "b?", "c?"]\nanswers = ["1", "2", "3"]\nscore = 0\nfor i in range(len(questions)):\n    r = input(questions[i])\n    score = score + 1\nprint(score, "out of", len(questions))', 3),
                ('questions = ["a?", "b?", "c?"]\nanswers = ["1", "2", "3"]\nscore = 0\nr = input("a?")\nif r == "1":\n    score = score + 1\nr = input("b?")\nif r == "2":\n    score = score + 1\nr = input("c?")\nif r == "3":\n    score = score + 1\nprint(score, "out of", 3)', 4),
            ]),
        PyTask(
            "Corner shop",
            "Open a shop: show what you sell, fill a basket, and print the receipt.",
            code='''
                items = ["apple", "bread", "milk", "cake"]              #@1
                prices = [0.5, 1.25, 1.5, 3]
                for i in range(len(items)):                             #@2
                    print(i + 1, items[i], prices[i])
                basket = []                                             #@3
                total = 0
                choice = 1                                              #@4
                while choice != 0:
                    choice = int(input("Item number, or 0 to pay: "))
                    if choice >= 1 and choice <= len(items):            #@5
                        basket.append(items[choice - 1])
                        total = total + prices[choice - 1]
                    elif choice != 0:                                   #@6
                        print("We do not sell that.")
                print("YOUR RECEIPT")                                   #@7
                for item in basket:
                    print("*", item)
                print("Things bought:", len(basket))                    #@8
                print("Total to pay:", total)
            ''',
            demo=["1", "3", "3", "0"],
            steps=[
                S("Make two lists in the same order: four things to sell, called `items`, and what each one costs, called `prices`.",
                  code='''
                    names = ["Ali", "Bea"]
                    ages = [12, 13]
                    print(names[0], "is", ages[0])
                  '''),
                S("Print a numbered menu from both lists. Positions start at 0, so print `i + 1`.", run=[],
                  code='''
                    songs = ["Fire", "Rain"]
                    stars = [5, 3]
                    for i in range(len(songs)):
                        print(i + 1, songs[i], stars[i])
                  '''),
                S("Start an empty list called `basket`, and a `total` of 0."),
                S("Keep asking for an item number until they type 0 to pay.", run=["2", "4", "0"],
                  code='''
                    word = ""
                    while word != "stop":
                        word = input("A word, or stop: ")
                    print("Finished")
                  '''),
                S("Inside the loop, if the number is on the menu, add that item to `basket` and its price to `total`. Item 1 is at position 0."),
                S("If the number is not on the menu, and it is not 0, say that you do not sell it.", run=["9", "0"]),
                S("After the loop, print a heading, then everything in the basket.", run=["1", "3", "3", "0"]),
                S("Finish the receipt: print how many things they bought, and the total to pay.", run=["1", "3", "3", "0"]),
                S("Make it yours: change what you sell and what it costs. Everything else should still work."),
            ],
            checks=[
                C("You sell at least four things, and each one has a price", "`items` and `prices` must be the same length and in the same order.",
                  type=["0"], gives=[["len(items) >= 4 and len(items) == len(prices)", True, "I counted what is in `items` and in `prices`."]]),
                C("The menu shows a number, a name and a price for every item", "Loop with `for i in range(len(items)):`, and print `i + 1`, `items[i]` and `prices[i]`.",
                  type=["0"], has=[1, 2, 3, 4], shows=["items[0]", "prices[0]", "items[-1]", "prices[-1]"]),
                C("Buying items 1 and 3 fills `basket` and `total`", "Use `choice - 1` as the position in both lists.",
                  tests=[{"type": ["1", "3", "0"], "gives": [["basket == [items[0], items[2]]", True, "I bought items 1 and 3, and `basket` did not hold those two."],
                                                             ["abs(total - prices[0] - prices[2]) < 0.01", True, "I bought items 1 and 3, and `total` was not their two prices added together."]]},
                         {"type": ["4", "0"], "gives": [["basket == [items[3]]", True, "I bought item 4, and `basket` did not hold it."]]}]),
                C("A number that is not on the menu is refused, with a message", "Check that the number is not more than `len(items)` before you use it, and print a message if it is.",
                  tests=[{"type": ["99", "2", "0"], "ends": True, "gives": [["basket == [items[1]]", True, "I typed 99, then I bought item 2, and `basket` did not hold just that."]]},
                         {"type": ["99"], "open": True, "last": True, "lines": 2}]),
                C("The receipt lists the basket, how many things there are, and the total", "After the loop ends, print each item in `basket`, then `len(basket)`, then `total`.",
                  type=["1", "3", "3", "0"], last=True, has=[3], shows=["items[0]", "items[2]", "round(prices[0] + prices[2] * 2, 2)"]),
            ],
            hints=[
                H("The two lists work as a pair: `items[2]` and `prices[2]` belong to the same thing."),
                H("Everything that happens for each choice is indented inside the `while`. The receipt is not."),
            ],
            right=['items = ["pen", "ruler", "glue", "tape", "card"]\nprices = [1, 2, 0.75, 1.1, 0.2]\nn = 1\nfor i in items:\n    print(n, i, prices[n - 1])\n    n = n + 1\nbasket = []\ntotal = 0\nc = int(input("? "))\nwhile c > 0:\n'
                   '    if c > 5:\n        print("No")\n    else:\n        basket.append(items[c - 1])\n        total += prices[c - 1]\n    c = int(input("? "))\nprint(basket, len(basket), round(total, 2))'],
            wrong=[
                ('items = ["pen", "ruler", "glue", "tape"]\nprices = [1, 2, 3]\nfor i in range(len(prices)):\n    print(i + 1, items[i], prices[i])\nc = 1\nwhile c != 0:\n    c = int(input("? "))', 1),
                ('items = ["pen", "ruler", "glue", "tape"]\nprices = [5, 6, 7, 8]\nfor i in range(len(items)):\n    print(i, items[i], prices[i])\nc = 1\nwhile c != 0:\n    c = int(input("? "))', 2),
                ('items = ["pen", "ruler", "glue", "tape", "card"]\nprices = [5, 6, 7, 8, 9]\nfor i in range(len(items)):\n    print(i + 1, items[i], prices[i])\nbasket = []\ntotal = 0\nc = 1\nwhile c != 0:\n    c = int(input("? "))\n    if c > 0 and c < 5:\n'
                 '        basket.append(items[c])\n        total = total + prices[c]\nprint(basket, len(basket), total)', 3),
                ('items = ["pen", "ruler", "glue", "tape"]\nprices = [5, 6, 7, 8]\nfor i in range(len(items)):\n    print(i + 1, items[i], prices[i])\nbasket = []\ntotal = 0\nc = 1\nwhile c != 0:\n    c = int(input("? "))\n    if c > 0:\n'
                 '        basket.append(items[c - 1])\n        total = total + prices[c - 1]\nprint(basket, len(basket), total)', 4),
                ('items = ["pen", "ruler", "glue", "tape"]\nprices = [5, 6, 7, 8]\nfor i in range(len(items)):\n    print(i + 1, items[i], prices[i])\nbasket = []\ntotal = 0\nc = 1\nwhile c != 0:\n    c = int(input("? "))\n    if c > 0 and c < 5:\n'
                 '        basket.append(items[c - 1])\n        total = total + prices[c - 1]\nprint("Total", total)', 5),
            ]),
        PyTask(
            "Secret word",
            "Program a word game: find the hidden word one letter at a time, before the lives run out.",
            code='''
                import random
                words = ["banana", "planet", "guitar", "dragon"]
                secret = random.choice(words)
                shown = []
                for letter in secret:
                    shown.append("_")
                tried = []
                lives = 6
                while lives > 0 and "_" in shown:
                    print(" ".join(shown), "  Lives:", lives)
                    guess = input("Letter: ")
                    if guess in tried:
                        print("You have tried that one.")
                    elif guess in secret:
                        for i in range(len(secret)):
                            if secret[i] == guess:
                                shown[i] = guess
                    else:
                        lives = lives - 1
                        print("It is not in the word.")
                    tried.append(guess)
                if lives > 0:
                    print("You win! The word was", secret)
                else:
                    print("You lose. The word was", secret)
            ''',
            demo=["a", "e", "n", "b"], random=["banana"],
            steps=[
                S("Make a list of at least four words, with `banana` in it, and let the computer pick one with `random.choice`."),
                S("Show a `_` for every letter in the word, and give the player 6 lives."),
                S("A letter that is in the word appears in every place it belongs: `a` fills three places in `banana`."),
                S("A letter that is not in the word costs one life."),
                S("A letter they have already tried costs nothing."),
                S("Print `You win` or `You lose`, and show the word."),
            ],
            checks=[
                C("The computer picks a word from your list", "Start with `import random`, put `banana` in the list, and use `random.choice` with the list's name.",
                  uses={"import random": 1, "choice()": 1, "list": 1}, code=r"banana"),
                C("After `a`, the screen shows `_ a _ a _ a`", "Loop through every position in the word, and change each one that matches.",
                  random=["banana"], type=["a", "b", "n"], has=[["_ a _ a _ a", "_a_a_a", "'_', 'a', '_', 'a', '_', 'a'"]]),
                C("Finding `b`, `a` and `n` wins", "Keep going while there is still a `_` in the list you show.",
                  random=["banana"], type=["b", "a", "n"], ends=True, has=["you win"], hasnt=["you lose"]),
                C("Six wrong letters lose, but five do not", "Start with 6 lives, and take 1 away only when the letter is not in the word.",
                  tests=[{"random": ["banana"], "type": ["z", "x", "q", "w", "k", "j"], "ends": True, "has": ["you lose", "banana"], "hasnt": ["you win"]},
                         {"random": ["banana"], "type": ["z", "x", "q", "w", "k", "b", "a", "n"], "ends": True, "has": ["you win"]}]),
                C("Trying the same wrong letter again costs nothing", "Keep every letter in a second list, and look there first.",
                  random=["banana"], type=["z"] * 8 + ["b", "a", "n"], ends=True, has=["you win"], hasnt=["you lose"]),
            ],
            hints=[
                H("`random.choice` picks one item from a list.", '''
                    import random
                    pets = ["cat", "dog", "fish"]
                    print(random.choice(pets))
                ''', run=[]),
                H("Build the row of blanks with a loop, and print it with `join`.", '''
                    word = "fox"
                    row = []
                    for letter in word:
                        row.append("*")
                    print(" ".join(row))
                ''', run=[]),
                H("To find every place a letter belongs, look at each position in turn.", '''
                    name = "anna"
                    for i in range(len(name)):
                        if name[i] == "n":
                            print("There is an n at", i)
                ''', run=[]),
                H("The game goes on while two things are true: there are lives left, `and` there is a `_` in your list."),
            ],
            right=['import random\nwords = ["banana", "kite", "moon", "tiger"]\ns = random.choice(words)\nfound = []\nused = []\nlives = 6\nwhile True:\n    row = ""\n    for c in s:\n        if c in found:\n            row = row + c + " "\n        else:\n'
                   '            row = row + "_ "\n    print(row)\n    if "_" not in row:\n        print("You win", s)\n        break\n    if lives == 0:\n        print("You lose", s)\n        break\n    g = input("? ")\n    if g in used:\n        continue\n'
                   '    used.append(g)\n    if g in s:\n        found.append(g)\n    else:\n        lives -= 1'],
            wrong=[
                ('secret = "banana"\nprint("You win")', 1),
                ('import random\nwords = ["banana", "kite", "moon", "tiger"]\ns = random.choice(words)\nrow = ["_"] * len(s)\nlives = 6\nwhile lives > 0 and "_" in row:\n    print(" ".join(row))\n    g = input("? ")\n    if g in s:\n        row[s.index(g)] = g\n    else:\n        lives = lives - 1', 2),
                ('import random\nwords = ["banana", "kite", "moon", "tiger"]\ns = random.choice(words)\nrow = ["_"] * len(s)\nlives = 6\nwhile lives > 0:\n    print(" ".join(row))\n    g = input("? ")\n    if g in s:\n        for i in range(len(s)):\n            if s[i] == g:\n                row[i] = g\n'
                 '    else:\n        lives = lives - 1\nprint("You lose", s)', 3),
                ('import random\nwords = ["banana", "kite", "moon", "tiger"]\ns = random.choice(words)\nrow = ["_"] * len(s)\nlives = 5\nwhile lives > 0 and "_" in row:\n    print(" ".join(row))\n    g = input("? ")\n    if g in s:\n        for i in range(len(s)):\n            if s[i] == g:\n'
                 '                row[i] = g\n    else:\n        lives = lives - 1\nif lives > 0:\n    print("You win", s)\nelse:\n    print("You lose", s)', 4),
                ('import random\nwords = ["banana", "kite", "moon", "tiger"]\ns = random.choice(words)\nrow = ["_"] * len(s)\nlives = 6\nwhile lives > 0 and "_" in row:\n    print(" ".join(row))\n    g = input("? ")\n    if g in s:\n        for i in range(len(s)):\n            if s[i] == g:\n'
                 '                row[i] = g\n    else:\n        lives = lives - 1\nif lives > 0:\n    print("You win", s)\nelse:\n    print("You lose", s)', 5),
            ]),
    ])

# ------------------------------------------------- Functions and validation
FUNCTIONS = Lab(
    "python-functions-and-validation", "python-loops-and-lists", "Functions and validation", 8, "python",
    lead="Write code once and use it many times, and never let a bad answer through.",
    tasks=[
        PyTask(
            "Game menu",
            "Put a game's menu in a function and show it whenever you need it.",
            goal="steps",
            code='''
                def show_menu()«:»                        #@1
                    print("1. Play")
                    print("2. Scores")
                    print("3. Quit")

                show_menu()                               #@2
                choice = input("Choose: ")                #@3
                while choice != "3":                      #@4
                    print("You chose", choice)
                    show_menu()
                    choice = input("Choose: ")
                print("Goodbye!")                         #@5
            ''',
            demo=["1", "3"],
            steps=[
                S("Define a function called `show_menu` that prints three choices."),
                S("Nothing happens until you call it, so go back to the edge and write its name with brackets.", run=[]),
                S("Ask the player to choose."),
                S("Keep going until they type `3`, showing the menu again each time."),
                S("Say goodbye after the loop, then run it.", run=["1", "3"]),
                S("Add a choice of your own to the menu: you only have to change it in one place.", code=False),
            ],
            checks=[
                C("The menu is in a function", "`def show_menu():` makes it, and `show_menu()` uses it.",
                  uses={"def": 1, "own call": 1}),
                C("The menu comes back after every choice, until the player quits", "Call `show_menu()` and ask again inside the `while` loop.",
                  type=["1", "2", "3"], ends=True, calls={"menu": 3}),
                C("The menu has at least four choices", "Add another `print` inside the function.",
                  type=["3"], lines=5),
            ],
            answer='''
                def show_menu():
                    print("1. Play")
                    print("2. Scores")
                    print("3. Quit")
                    print("4. Settings")

                show_menu()
                choice = input("Choose: ")
                while choice != "3":
                    print("You chose", choice)
                    show_menu()
                    choice = input("Choose: ")
                print("Goodbye!")
            ''',
            wrong=[
                ('print("1. Play\\n2. Scores\\n3. Quit\\n4. Help")\nc = input("Choose: ")\nwhile c != "3":\n    print("1. Play\\n2. Scores\\n3. Quit\\n4. Help")\n    c = input("Choose: ")\nprint("Bye")', 1),
                ('def show_menu():\n    print("1. Play")\n    print("2. Scores")\n    print("3. Quit")\n    print("4. Help")\n\nshow_menu()\nc = input("Choose: ")\nshow_menu()\nprint("Bye")', 2),
                ('def show_menu():\n    print("1. Play")\n    print("2. Scores")\n    print("3. Quit")\n\nshow_menu()\nc = input("Choose: ")\nwhile c != "3":\n    show_menu()\n    c = input("Choose: ")', 3),
            ]),
        PyTask(
            "Paint calculator",
            "Work out how much wall there is to paint in a bedroom.",
            code='''
                def area({{width}}, {{height}}):                    #@1
                    {{return}} width * height                       #@2

                wall = area(4, 2.5)                                 #@3
                door = area(1, 2)
                paint = wall - door                                 #@4
                print("Square metres to paint:", paint)
            ''',
            steps=[
                S("The function needs two values: look at step 2 and name the two gaps."),
                S("Which word sends the answer back to the main program?"),
                S("Go back to the edge and use it twice: the wall is 4 wide and 2.5 high, and the door is 1 wide and 2 high."),
                S("Take the door away from the wall, print what is left, and run it.", run=[]),
                S("There is a window too, 1.5 wide and 1 high: use the function again, and take that away as well.", code=False),
            ],
            checks=[
                C("`area` returns width times height", "The function needs `return width * height`.", gives=[["area(3, 4)", 12], ["area(2, 1.5)", 3]]),
                C("The function is used three times", "Call `area` for the wall, the door and the window.", uses={"own call": 3, "def": 1}),
                C("There are 6.5 square metres to paint", "Take the door and the window away from the wall.", has=[6.5]),
            ],
            answer='''
                def area(width, height):
                    return width * height

                wall = area(4, 2.5)
                door = area(1, 2)
                window = area(1.5, 1)
                paint = wall - door - window
                print("Square metres to paint:", paint)
            ''',
            wrong=[
                ('def area(w, h):\n    print(w * h)\n\narea(4, 2.5)\narea(1, 2)\narea(1.5, 1)\nprint(6.5)', 1),
                ('def area(w, h):\n    return w * h\n\nprint(area(4, 2.5) - 2 - 1.5)', 2),
                ('def area(w, h):\n    return w * h\n\nwall = area(4, 2.5)\ndoor = area(1, 2)\nwindow = area(1.5, 1)\nprint(wall - door)', 3),
            ]),
        PyTask(
            "Ticket office",
            "Change a ticket function so that it can price a whole group.",
            example='''
                def ticket_price(age):
                    if age < 12:
                        return 5
                    return 9

                print(ticket_price(8))
                print(ticket_price(30))
            ''',
            code='''
                def ticket_price(age):                   #@1
                    if age < 12:
                        return 5
                    if age >= 65:                        #@3
                        return 6
                    return 9                             #@1

                print(ticket_price(8))                   #@1-2
                print(ticket_price(30))
                print(ticket_price(70))                  #@3-3
                total = 0                                #@4
                for person in range(4):
                    age = int(input("Age: "))
                    total = total + ticket_price(age)
                print("Total for the group:", total)     #@5
            ''',
            demo=["8", "30", "70", "12"],
            steps=[
                S("What two numbers will this print? Decide, then type it in.", code="example"),
                S("Run it: were you right?", run=[], on="example"),
                S("Now change the function: anyone aged 65 or over pays 6.",
                  code='''
                    def speed_fine(speed):
                        if speed > 90:
                            return 200
                        if speed > 70:
                            return 100
                        return 0
                  '''),
                S("Swap the `print` lines for a loop that asks for four ages and adds up their tickets."),
                S("After the loop, print the total for the group.", run=["8", "30", "70", "12"]),
            ],
            checks=[
                C("11 pays 5, 12 and 64 pay 9, and 65 pays 6", "Add `if age >= 65:` with its own `return` before `return 9`.",
                  type=["8", "30", "70", "12"], gives=[["ticket_price(11)", 5], ["ticket_price(12)", 9], ["ticket_price(64)", 9], ["ticket_price(65)", 6]]),
                C("It asks for four ages", "Use `for person in range(4):` with an `input` inside.", type=["8", "30", "70", "12"], ends=True, asks=4),
                C("The group total is right", "Add `ticket_price(age)` to a total inside the loop.",
                  tests=[{"type": ["8", "30", "70", "12"], "has": [29]}, {"type": ["5", "5", "66", "40"], "has": [25]}]),
            ],
            wrong=[
                ('def ticket_price(age):\n    if age < 12:\n        return 5\n    return 9\n    if age >= 65:\n        return 6\n\nt = 0\nfor p in range(4):\n    t = t + ticket_price(int(input("Age: ")))\nprint(t)', 1),
                ('def ticket_price(age):\n    if age < 12:\n        return 5\n    if age >= 65:\n        return 6\n    return 9\n\nt = 0\nfor p in range(3):\n    t = t + ticket_price(int(input("Age: ")))\nprint(t)', 2),
                ('def ticket_price(age):\n    if age < 12:\n        return 5\n    if age >= 65:\n        return 6\n    return 9\n\nfor p in range(4):\n    t = ticket_price(int(input("Age: ")))\nprint(t)', 3),
            ]),
        PyTask(
            "Club sign up",
            "Build a sign up form that refuses answers that make no sense.",
            code='''
                def get_name():                                 #@1
                    name = input("Username: ")
                    while len(name) < 3:                        #@2
                        print("Use at least 3 letters.")
                        name = input("Username: ")
                    return name                                 #@1

                def get_age():                                  #@3
                    age = input("Age: ")
                    while not age.isdigit() or int(age) < 11 or int(age) > 16:
                        print("Type a whole number from 11 to 16.")
                        age = input("Age: ")
                    return int(age)

                name = get_name()                               #@4
                age = get_age()
                print("Welcome", name, "aged", age)
            ''',
            demo=["Al", "Alex", "twelve", "12"],
            steps=[
                S("Make a function called `get_name` that asks for a username and returns it."),
                S("Inside it, keep asking while the name has fewer than 3 letters: `len` counts them."),
                S("Make `get_age`, which keeps asking until it gets a whole number from 11 to 16, then returns it."),
                S("Call both functions, then welcome the new member by name and age.", run=["Al", "Alex", "twelve", "12"]),
                S("Try to break it: a blank name, a word for the age, and the ages 10 and 17.",
                  run=["", "Mia", "ten", "10", "17", "16"], code=False),
            ],
            checks=[
                C("A name under 3 letters is refused", "Use `while len(name) < 3:`, and ask again inside the loop.",
                  type=["", "Al", "Bob", "12"], ends=True, has=["bob", 12]),
                C("Words are refused as an age, without a crash", "Test `not age.isdigit()` before you use `int(age)`.",
                  type=["Bob", "twelve", "", "12"], ends=True, has=[12]),
                C("10 and 17 are refused, but 11 and 16 are fine", "Ask again while the age is under 11 or over 16.",
                  tests=[{"type": ["Bob", "10", "17", "11"], "ends": True, "has": [11]}, {"type": ["Bob", "16"], "ends": True, "has": [16]}]),
                C("Two functions return the answers", "`get_name` and `get_age` each finish with `return`.",
                  tests=[{"uses": {"def": 2, "return": 2, "own call": 2}}, {"type": ["Bob", "12"], "code": r"def\s+get_name[\s\S]*def\s+get_age|def\s+get_age[\s\S]*def\s+get_name"}]),
            ],
            hints=[
                H("A validation loop asks once, then asks again only if the answer is no good.", '''
                    size = input("S, M or L? ")
                    while size not in ["S", "M", "L"]:
                        print("Choose S, M or L.")
                        size = input("S, M or L? ")
                '''),
                H("Join the three tests for the age with `or`, because any one of them makes it wrong."),
                H("`isdigit()` is true only when every character is a digit, so test it before `int`."),
            ],
            wrong=[
                ('def get_name():\n    return input("Name: ")\n\ndef get_age():\n    a = input("Age: ")\n    while not a.isdigit() or int(a) < 11 or int(a) > 16:\n        a = input("Age: ")\n    return int(a)\n\nn = get_name()\na = get_age()\nprint("Welcome", n, a)', 1),
                ('def get_name():\n    n = input("Name: ")\n    while len(n) < 3:\n        n = input("Name: ")\n    return n\n\ndef get_age():\n    a = int(input("Age: "))\n    while a < 11 or a > 16:\n        a = int(input("Age: "))\n    return a\n\nn = get_name()\na = get_age()\nprint("Welcome", n, a)', 2),
                ('def get_name():\n    n = input("Name: ")\n    while len(n) < 3:\n        n = input("Name: ")\n    return n\n\ndef get_age():\n    a = input("Age: ")\n    while not a.isdigit() or int(a) <= 11 or int(a) > 16:\n        a = input("Age: ")\n    return int(a)\n\nn = get_name()\na = get_age()\nprint("Welcome", n, a)', 3),
                ('n = input("Name: ")\nwhile len(n) < 3:\n    n = input("Name: ")\na = input("Age: ")\nwhile not a.isdigit() or int(a) < 11 or int(a) > 16:\n    a = input("Age: ")\nprint("Welcome", n, a)', 4),
            ]),
        PyTask(
            "Rock, paper, scissors",
            "Program the computer to play against you, and to know who won.",
            code='''
                import random

                moves = ["rock", "paper", "scissors"]

                def get_move():
                    move = input("rock, paper or scissors? ")
                    while move not in moves:
                        print("Check your spelling.")
                        move = input("rock, paper or scissors? ")
                    return move

                def winner(you, computer):
                    if you == computer:
                        return "draw"
                    if you == "rock" and computer == "scissors":
                        return "win"
                    if you == "paper" and computer == "rock":
                        return "win"
                    if you == "scissors" and computer == "paper":
                        return "win"
                    return "lose"

                you = get_move()
                computer = random.choice(moves)
                print("The computer chose", computer)
                print("Result:", winner(you, computer))
            ''',
            demo=["stone", "rock"], random=["scissors"],
            steps=[
                S("Write `get_move`, which keeps asking until the player types `rock`, `paper` or `scissors`, then returns it."),
                S("Write `winner(you, computer)`, which returns `win`, `lose` or `draw` for the player."),
                S("Let the computer pick a move at random: the first hint shows how."),
                S("Print the computer's move and the result."),
            ],
            checks=[
                C("A move with a spelling mistake is refused", "Ask again while the move is not in your list of moves.",
                  type=["rok", "Rockk", "rock"], ends=True, random=[["paper", 1]]),
                C("`winner` knows who beats whom", "Rock beats scissors, scissors beat paper, and paper beats rock.",
                  type=["rock"] * 9, open=True, gives=[["winner('rock', 'scissors')", "win"], ["winner('scissors', 'paper')", "win"], ["winner('paper', 'rock')", "win"],
                                           ["winner('scissors', 'rock')", "lose"], ["winner('paper', 'scissors')", "lose"], ["winner('rock', 'paper')", "lose"]]),
                C("Two moves the same are a draw", "Test for a draw first, with `if you == computer:`.",
                  type=["rock"] * 9, open=True, gives=[["winner('rock', 'rock')", "draw"], ["winner('paper', 'paper')", "draw"]]),
                C("The computer's move is random, and you see it with the result", "Use `random.choice( )` with your list of moves, then print the move and what `winner` returns.",
                  tests=[{"uses": {"import random": 1, "own call": 2}, "code": r"random\.(choice|randint|randrange|sample|random)|\bchoice\(|\brandint\("},
                         {"type": ["rock"], "random": [["scissors", 2]], "open": True, "last": True, "has": ["scissors", "win"]}]),
            ],
            hints=[
                H("`random.choice` picks one item from a list.", '''
                    import random
                    snacks = ["apple", "toast", "grapes"]
                    print(random.choice(snacks))
                '''),
                H("Three `if` lines cover the three ways to win, and a last `return` covers losing."),
            ],
            wrong=[
                ('import random\nmoves = ["rock", "paper", "scissors"]\ndef get_move():\n    return input("Move? ")\ndef winner(a, b):\n    if a == b:\n        return "draw"\n    if a + b in ["rockscissors", "paperrock", "scissorspaper"]:\n        return "win"\n    return "lose"\nyou = get_move()\nc = random.choice(moves)\nprint(c, winner(you, c))', 1),
                ('import random\nmoves = ["rock", "paper", "scissors"]\ndef get_move():\n    m = input("Move? ")\n    while m not in moves:\n        m = input("Move? ")\n    return m\ndef winner(a, b):\n    if a == b:\n        return "draw"\n    if a == "rock":\n        return "win"\n    return "lose"\nyou = get_move()\nc = random.choice(moves)\nprint(c, winner(you, c))', 2),
                ('import random\nmoves = ["rock", "paper", "scissors"]\ndef get_move():\n    m = input("Move? ")\n    while m not in moves:\n        m = input("Move? ")\n    return m\ndef winner(a, b):\n    if a + b in ["rockscissors", "paperrock", "scissorspaper"]:\n        return "win"\n    return "lose"\nyou = get_move()\nc = random.choice(moves)\nprint(c, winner(you, c))', 3),
                ('moves = ["rock", "paper", "scissors"]\ndef get_move():\n    m = input("Move? ")\n    while m not in moves:\n        m = input("Move? ")\n    return m\ndef winner(a, b):\n    if a == b:\n        return "draw"\n    if a + b in ["rockscissors", "paperrock", "scissorspaper"]:\n        return "win"\n    return "lose"\nyou = get_move()\nc = "rock"\nprint(c, winner(you, c))', 4),
            ]),
        PyTask(
            "Travel app",
            "Build an app that turns miles into kilometres and Celsius into Fahrenheit, one tested function at a time.",
            code='''
                def show_menu():                                     #@1
                    print("1 Miles to kilometres")
                    print("2 Celsius to Fahrenheit")
                    print("3 Stop")

                def to_km(miles):                                    #@2
                    return round(miles * 1.6, 1)

                def to_fahrenheit(celsius):                          #@3
                    return round(celsius * 1.8 + 32, 1)

                def get_choice():                                    #@4
                    choice = input("Choose 1, 2 or 3: ")
                    while choice not in ["1", "2", "3"]:
                        choice = input("Type 1, 2 or 3: ")
                    return choice

                def get_number(question):                            #@5
                    answer = input(question)
                    while not answer.isdigit():
                        answer = input("Type a whole number: ")
                    return int(answer)

                show_menu()                                          #@1-1
                print(to_km(10))                                     #@2-2
                print(to_fahrenheit(20))                             #@3-3
                print("You chose", get_choice())                     #@4-4
                print("You typed", get_number("Miles: "))            #@5-5
                choice = ""                                          #@6
                while choice != "3":
                    show_menu()
                    choice = get_choice()
                    if choice == "1":                                #@7
                        miles = get_number("Miles: ")
                        print(miles, "miles is", to_km(miles), "km")
                    elif choice == "2":                              #@8
                        celsius = get_number("Celsius: ")
                        print(celsius, "C is", to_fahrenheit(celsius), "F")
                print("Have a good trip!")                           #@6
            ''',
            demo=["1", "26", "2", "37", "3"],
            steps=[
                S("Write `show_menu()`, which prints the three choices. Under it, call it once to test it.", run=[]),
                S("Write `to_km(miles)`: it returns the miles times 1.6, with `round` to keep one decimal place. Test it with 10.", run=[],
                  code='''
                    def to_minutes(seconds):
                        return round(seconds / 60, 1)

                    print(to_minutes(200))
                  '''),
                S("Write `to_fahrenheit(celsius)`: multiply by 1.8, then add 32. Test it: 20 degrees is 68.", run=[]),
                S("Write `get_choice()`, which keeps asking until the answer is 1, 2 or 3, then returns it. Test it with wrong answers.", run=["7", "two", "2"],
                  code='''
                    def get_size():
                        size = input("S, M or L? ")
                        while size not in ["S", "M", "L"]:
                            size = input("S, M or L? ")
                        return size
                  '''),
                S("Write `get_number(question)`, which asks that question until the answer is a whole number, then returns it as an `int`.", run=["ten", "10"]),
                S("Take the tests out. In the main program, show the menu and get a choice, again and again, until it is 3.", run=["1", "3"]),
                S("If the choice is 1, get the miles, convert them with `to_km`, and print the answer.", run=["1", "26", "3"]),
                S("If the choice is 2, do the same for a temperature.", run=["2", "37", "3"]),
            ],
            checks=[
                C("`to_km(10)` gives 16, and `to_km(26)` gives 41.6", "Multiply by 1.6 and use `return`, not `print`.",
                  type=["3"], gives=[["to_km(10)", 16], ["to_km(26)", 41.6]]),
                C("`to_fahrenheit` turns 0, 20 and 100 into 32, 68 and 212", "Multiply by 1.8 first, then add 32.",
                  type=["3"], gives=[["to_fahrenheit(0)", 32], ["to_fahrenheit(20)", 68], ["to_fahrenheit(100)", 212]]),
                C("The menu comes back until they choose to stop", "Loop with `while choice != \"3\":`, and call `show_menu` inside it.",
                  type=["1", "10", "2", "20", "3"], ends=True, has=[16, 68], calls={"menu": 3}),
                C("Answers that make no sense are refused", "`get_choice` and `get_number` each need a `while` loop that asks again.",
                  type=["7", "one", "1", "ten", "", "10", "3"], ends=True, has=[16]),
                C("Five functions share the work", "The menu, the two sums and the two questions each have a function of their own.",
                  uses={"def": 5, "return": 4, "own call": 5}),
            ],
            hints=[
                H("A test is a line at the bottom that calls one function. When it works, take the line out and write the next function."),
                H("A choice from `input` is text, so compare it with `\"1\"`, not with `1`."),
            ],
            right=['def menu():\n    print("1 km, 2 F, 3 stop")\ndef to_km(m):\n    return m * 1.6\ndef to_fahrenheit(c):\n    return c * 9 / 5 + 32\ndef number(q):\n    while True:\n        a = input(q)\n        if a.isdigit():\n            return int(a)\n'
                   'def pick():\n    while True:\n        a = input("? ")\n        if a in "1 2 3".split():\n            return int(a)\nwhile True:\n    menu()\n    c = pick()\n    if c == 3:\n        break\n    n = number("Number: ")\n    if c == 1:\n        print(to_km(n))\n    else:\n        print(to_fahrenheit(n))'],
            wrong=[
                ('def to_km(m):\n    print(m * 1.6)\ndef to_fahrenheit(c):\n    return c * 1.8 + 32\nc = ""\nwhile c != "3":\n    c = input("? ")', 1),
                ('def to_km(m):\n    return m * 1.6\ndef to_fahrenheit(c):\n    return c + 32 * 1.8\nc = ""\nwhile c != "3":\n    c = input("? ")', 2),
                ('def to_km(m):\n    return m * 1.6\ndef to_fahrenheit(c):\n    return c * 1.8 + 32\nc = input("? ")\nif c == "1":\n    print(to_km(int(input("? "))))\nelif c == "2":\n    print(to_fahrenheit(int(input("? "))))', 3),
                ('def to_km(m):\n    return m * 1.6\ndef to_fahrenheit(c):\n    return c * 1.8 + 32\nc = ""\nwhile c != "3":\n    c = input("? ")\n    if c == "1":\n        print(to_km(int(input("? "))))\n    elif c == "2":\n        print(to_fahrenheit(int(input("? "))))', 4),
                ('def to_km(m):\n    return m * 1.6\ndef to_fahrenheit(c):\n    return c * 1.8 + 32\nc = ""\nwhile c != "3":\n    c = input("? ")\n    while c not in ["1", "2", "3"]:\n        c = input("? ")\n    if c != "3":\n        n = input("? ")\n        while not n.isdigit():\n            n = input("? ")\n'
                 '        if c == "1":\n            print(to_km(int(n)))\n        else:\n            print(to_fahrenheit(int(n)))', 5),
            ]),
        PyTask(
            "Password checker",
            "Check a new password against four rules, and name every rule that it breaks.",
            code='''
                common = ["Password1", "Football1", "Qwerty123"]

                def has_number(password):
                    for letter in password:
                        if letter.isdigit():
                            return True
                    return False

                def has_capital(password):
                    for letter in password:
                        if letter.isupper():
                            return True
                    return False

                def check(password):
                    broken = 0
                    if len(password) < 8:
                        print("Too short")
                        broken = broken + 1
                    if not has_number(password):
                        print("No number")
                        broken = broken + 1
                    if not has_capital(password):
                        print("No capital")
                        broken = broken + 1
                    if password in common:
                        print("Too common")
                        broken = broken + 1
                    return broken

                password = input("New password: ")
                while check(password) > 0:
                    password = input("Try again: ")
                print("Password saved.")
            ''',
            demo=["cat", "Password1", "Purple7Tigers"],
            steps=[
                S("Write `has_number(password)` and `has_capital(password)`: each one returns `True` or `False`."),
                S("Write `check(password)`: it prints a line for every broken rule, then returns how many were broken."),
                S("The rules: `Too short` when it has under 8 characters, `No number`, `No capital`, and `Too common`."),
                S("A password is too common if it is in a list that you make. Put `Password1` in the list: it is one of the first that attackers try."),
                S("Keep asking for a new password until nothing is broken, then print `Password saved`."),
            ],
            checks=[
                C("`has_number` and `has_capital` return `True` or `False`", "Look at each letter in a loop: open the first two hints.",
                  type=["Purple7Tigers"], gives=[["has_number('cat5')", True], ["has_number('cat')", False], ["has_capital('caT')", True], ["has_capital('cat')", False]]),
                C("`check` returns how many rules are broken", "Start a count at 0, add 1 for each broken rule, and `return` it at the end.",
                  type=["Purple7Tigers"], gives=[["check('cat')", 3], ["check('sunflower')", 2], ["check('Sunflower')", 1], ["check('Sunflower24')", 0], ["check('Sunflo8')", 1], ["check('Sunflow8')", 0]]),
                C("`Password1` is refused, but only for being common", "Make a list of common passwords, and test `if password in common:`.",
                  type=["Password1", "Purple7Tigers"], ends=True, gives=[["check('Password1')", 1]], has=["too common"], hasnt=["too short", "no number", "no capital"]),
                C("Every broken rule is named", "Give each rule an `if` of its own. With `elif`, only the first one would be seen.",
                  tests=[{"type": ["cat", "Purple7Tigers"], "has": ["too short", "no number", "no capital"]},
                         {"type": ["purple7tigers", "Purple7Tigers"], "has": ["no capital"], "hasnt": ["too short", "no number"]}]),
                C("It keeps asking until the password passes", "Loop while `check(password) > 0`, and ask again inside the loop.",
                  tests=[{"type": ["cat", "catcatcat", "Catcatcat", "Catcatcat7"], "ends": True, "has": ["password saved"]}, {"type": ["Purple7Tigers"], "has": ["password saved"]}]),
            ],
            hints=[
                H("A function can look through some text, and stop as soon as it finds what it wants.", '''
                    def has_space(text):
                        for letter in text:
                            if letter == " ":
                                return True
                        return False

                    print(has_space("two words"))
                    print(has_space("one"))
                ''', run=[]),
                H("`letter.isdigit()` is true for a number, and `letter.isupper()` is true for a capital letter."),
                H("`return False` lines up with the `for`, so it happens only after every letter has been looked at."),
                H("`not` turns an answer round: `if not has_number(password):` means there is no number in it."),
            ],
            right=['bad = ["Password1", "Letmein1"]\ndef has_number(p):\n    return any(c in "0123456789" for c in p)\ndef has_capital(p):\n    return p != p.lower()\ndef check(p):\n    n = 0\n    if len(p) < 8:\n        print("Too short")\n        n += 1\n    if has_number(p) == False:\n'
                   '        print("No number")\n        n += 1\n    if has_capital(p) == False:\n        print("No capital")\n        n += 1\n    if p in bad:\n        print("Too common")\n        n += 1\n    return n\nwhile True:\n    p = input("Password? ")\n    if check(p) == 0:\n        break\nprint("Password saved")'],
            wrong=[
                ('def has_number(p):\n    for c in p:\n        if c.isdigit():\n            return True\n        return False\ndef has_capital(p):\n    for c in p:\n        if c.isupper():\n            return True\n    return False\np = input("? ")\nprint("Password saved")', 1),
                ('def has_number(p):\n    return any(c.isdigit() for c in p)\ndef has_capital(p):\n    return any(c.isupper() for c in p)\ndef check(p):\n    if len(p) < 8:\n        print("Too short")\n        return 1\n    if not has_number(p):\n        print("No number")\n        return 1\n'
                 '    if not has_capital(p):\n        print("No capital")\n        return 1\n    return 0\np = input("? ")\nwhile check(p) > 0:\n    p = input("? ")\nprint("Password saved")', 2),
                ('def has_number(p):\n    return any(c.isdigit() for c in p)\ndef has_capital(p):\n    return any(c.isupper() for c in p)\ndef check(p):\n    n = 0\n    if len(p) < 8:\n        print("Too short")\n        n = n + 1\n    if not has_number(p):\n        print("No number")\n        n = n + 1\n'
                 '    if not has_capital(p):\n        print("No capital")\n        n = n + 1\n    return n\np = input("? ")\nwhile check(p) > 0:\n    p = input("? ")\nprint("Password saved")', 3),
                ('bad = ["Password1"]\ndef has_number(p):\n    return any(c.isdigit() for c in p)\ndef has_capital(p):\n    return any(c.isupper() for c in p)\ndef check(p):\n    n = 0\n    if len(p) < 8:\n        n = n + 1\n    if not has_number(p):\n        n = n + 1\n'
                 '    if not has_capital(p):\n        n = n + 1\n    if p in bad:\n        n = n + 1\n    return n\np = input("? ")\nwhile check(p) > 0:\n    p = input("Broken rules! ")\nprint("Password saved")', 4),
                ('bad = ["Password1"]\ndef has_number(p):\n    return any(c.isdigit() for c in p)\ndef has_capital(p):\n    return any(c.isupper() for c in p)\ndef check(p):\n    n = 0\n    if len(p) < 8:\n        print("Too short")\n        n = n + 1\n    if not has_number(p):\n        print("No number")\n        n = n + 1\n'
                 '    if not has_capital(p):\n        print("No capital")\n        n = n + 1\n    if p in bad:\n        print("Too common")\n        n = n + 1\n    return n\np = input("? ")\nif check(p) > 0:\n    p = input("? ")\nprint("Password saved")', 5),
            ]),
    ])

LABS = [LOOPS, LISTS, FUNCTIONS]
