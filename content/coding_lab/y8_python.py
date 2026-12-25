"""Coding Lab, Year 8 Python: fifteen tasks, five for each lesson."""
from .model import C, H, Lab, PyTask, S

# -------------------------------------------------------------------- Loops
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
                C("The 7 times table is right", "Multiply `i` by `number` inside the loop.", type=["7"], has=[7, 49, 70]),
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
                  type=["1000", "2000", "3000", "4000", "5000", "6000", "7000"], has=[4000], order=["28000", "4000"]),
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
                  tests=[{"type": ["1111", "2222", "2580"], "has": [3], "hasnt": [2, 4]}, {"type": ["2580"], "has": [1]}]),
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
                  type=[[["cost", "price", "goal"], "100"], [["save", "week"], "30"]], has=[120, 4], hasnt=[150]),
                C("Saving 20 a week reaches 60 in exactly 3 weeks", "Use `<`, not `<=`, so it stops as soon as there is enough.",
                  type=[[["cost", "price", "goal"], "60"], [["save", "week"], "20"]], has=[60, 3], hasnt=[80]),
                C("It prints a line for every week", "The `print` for each week is indented inside the `while` loop.",
                  type=[[["cost", "price", "goal"], "50"], [["save", "week"], "10"]], has=[10, 20, 30, 40, 50], uses={"while": 1}),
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
                C("The computer picks the number at random", "Start with `import random`, then use `random.randint(1, 20)`.",
                  uses={"import random": 1, "randint()": 1}),
                C("It keeps asking until the guess is right", "Loop while the guess is not equal to the secret: `while guess != secret:`.",
                  type=["15", "3", "9", "7"], random=[7], ends=True),
                C("It says `Too high` and `Too low` at the right time", "Compare the guess with the secret using `<` and `>`.",
                  tests=[{"type": ["15", "3", "7"], "random": [7], "order": ["too high", "too low"]},
                         {"type": ["3", "15", "7"], "random": [7], "order": ["too low", "too high"]}]),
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
                C("The bag holds at least five things", "Call your list `bag`, and add more items with `append`.", gives=[["len(bag) >= 5", True]]),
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
                  shows=["len(scores)", "max(scores)", "min(scores)"]),
                C("The average is right", "Divide `sum(scores)` by `len(scores)`, not by a number you typed.",
                  shows=["sum(scores) / len(scores)"], uses={"sum()": 1, "len()": 2}),
                C("The scores are printed in order", "`sorted(scores)` gives them from smallest to largest.", shows=["str(sorted(scores))"]),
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
                C("A new song joins the end of the list", "Use `songs.append( )` before the loop.",
                  type=["Zebra Dance", "Rain"], gives=[["songs[-1]", "Zebra Dance"]], order=["1", "Zebra Dance"]),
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
                  type=["11", "24", "30", "9", "26"], ends=True, has=["11, 24, 30, 9, 26"]),
                C("It finds the hottest, the coldest and the average", "Use `max`, `min`, `sum` and `len` on the list.",
                  type=["11", "24", "30", "9", "26"], has=[30, 9, 20], uses={"max()": 1, "min()": 1, "sum()": 1}),
                C("It counts the days above 20", "Start a count at 0, loop through the list, and add 1 when a day is above 20.",
                  tests=[{"type": ["11", "24", "30", "9", "26"], "has": [3], "uses": {"for": 2, "if": 1}},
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
                C("There are at least three questions, each with its answer", "Give both lists the same number of items.",
                  type=["zzz"] * 30, gives=[["len(questions) >= 3", True], ["len(questions) == len(answers)", True]]),
                C("All the right answers score full marks", "Compare each reply with `answers[i]`, and add 1 when they match.",
                  typefrom="answers", shows=["len(questions)", "score"], gives=[["score == len(questions)", True]]),
                C("Wrong answers score nothing", "Only add to the score inside the `if`.",
                  type=["zzz"] * 30, gives=[["score", 0]], has=[0]),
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
                C("The menu is in a function that is called twice", "`def show_menu():` makes it, and `show_menu()` uses it.",
                  uses={"def": 1, "own call": 2}),
                C("The menu comes back after every choice, until the player quits", "Call `show_menu()` and ask again inside the `while` loop.",
                  type=["1", "2", "3"], ends=True, times=["quit", 3]),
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
                  type=["rok", "Rockk", "rock"], ends=True, random=["paper"]),
                C("`winner` knows who beats whom", "Rock beats scissors, scissors beat paper, and paper beats rock.",
                  type=["rock"] * 9, open=True, gives=[["winner('rock', 'scissors')", "win"], ["winner('scissors', 'paper')", "win"], ["winner('paper', 'rock')", "win"],
                                           ["winner('scissors', 'rock')", "lose"], ["winner('paper', 'scissors')", "lose"], ["winner('rock', 'paper')", "lose"]]),
                C("Two moves the same are a draw", "Test for a draw first, with `if you == computer:`.",
                  type=["rock"] * 9, open=True, gives=[["winner('rock', 'rock')", "draw"], ["winner('paper', 'paper')", "draw"]]),
                C("The computer's move is random", "Use `random.choice( )` with your list of moves.",
                  uses={"import random": 1, "own call": 2}, code=r"random\.(choice|randint|randrange|sample|random)|\bchoice\(|\brandint\("),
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
    ])

LABS = [LOOPS, LISTS, FUNCTIONS]
