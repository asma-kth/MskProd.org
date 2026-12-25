"""Coding Lab, Year 7 Python: fifteen tasks, five for each lesson."""
from .model import C, H, Lab, PyTask, S

# ------------------------------------------------------ Output and variables
OUTPUT = Lab(
    "python-output-and-variables", "introduction-to-python", "Output and variables", 7, "python",
    lead="Print words and numbers, and store them in variables.",
    tasks=[
        PyTask(
            "Game welcome screen",
            "Make the first screen a player sees when your game starts.",
            goal="steps",
            code='''
                print«("»=== DRAGON GOLD ===«")»         #@1
                print("Find the gold before dark.")      #@3
                print("Made by Sam")                     #@4
                print("Lives:")                          #@5
                print(3)
            ''',
            steps=[
                S("Type this line in the editor, with both brackets and both speech marks."),
                S("Press **Run**, and your title appears on the screen under the editor.", run=[], code=False),
                S("Press Enter at the end of line 1, and print what the player has to do."),
                S("Add a line that says who made the game."),
                S("Print a number too: numbers need no speech marks.", run=[]),
                S("Make it yours: change the title, the mission and the name to a game of your own.", code=False),
            ],
            checks=[
                C("It prints at least five lines", "Use one `print` for each line you want on the screen.", lines=5),
                C("It prints a number without speech marks", "Put a number in the brackets on its own, like `print(3)`.",
                  code=r"print\(\s*\d+\s*\)"),
                C("The title is my own", "Swap DRAGON GOLD for the name of your own game.", hasnt=["dragon gold"], lines=1),
            ],
            answer='''
                print("*** ROBOT RESCUE ***")
                print("Save every robot from the scrap yard.")
                print("Made by Priya")
                print("Robots to save:")
                print(12)
            ''',
            wrong=[
                ('print("*** ROBOT RESCUE ***")\nprint("Save the robots.")\nprint(3)', 1),
                ('print("A")\nprint("B")\nprint("C")\nprint("D")\nprint("3")', 2),
                ('print("=== DRAGON GOLD ===")\nprint("Go!")\nprint("By me")\nprint("Lives:")\nprint(3)', 3),
            ]),
        PyTask(
            "Player card",
            "Store a player's details in variables, then print them as a card.",
            code='''
                name = "Aisha"                 #@1
                level = {{7}}                  #@2
                health = {{100}}
                print("PLAYER CARD")           #@3
                print("Name:", name)
                print("Level:", {{level}})     #@4
                print("Health:", {{health}})
            ''',
            steps=[
                S("Store a player's name in a variable called `name`."),
                S("Make two more variables, `level` and `health`, and choose a number for each gap."),
                S("Print a heading, then the name: a comma joins words and a variable on one line."),
                S("Work out which variable goes in each gap, so the card shows the level and the health.", run=[]),
                S("Change the values at the top and run it again: the card changes by itself.", code=False),
            ],
            checks=[
                C("Three variables hold the details", "Make a variable for the name, the level and the health.", uses={"variable": 3}),
                C("The card prints all three variables", "Print the variable itself, with no speech marks: `print(\"Level:\", level)`.",
                  uses={"printed variable": 3}),
                C("The card has at least four lines", "Give the heading and each detail a `print` of its own.", lines=4),
            ],
            right=['name = "Leo"\nlevel = 3\nhealth = 55\nprint("CARD")\nprint("Name: " + name)\nprint("Level", level)\nprint("Health", health)',
                   'player = "Mia"\nlevel = 1\nhealth = 9\nprint("MY CARD")\nprint(player)\nprint(level)\nprint(health)'],
            wrong=[
                ('print("PLAYER CARD")\nprint("Name: Aisha")\nprint("Level: 7")\nprint("Health: 100")', 1),
                ('name = "Aisha"\nlevel = 7\nhealth = 100\nprint("PLAYER CARD")\nprint("Name:", name)\nprint("Level:", "level")\n'
                 'print("Health:", "health")', 2),
                ('name = "Aisha"\nlevel = 7\nhealth = 100\nprint(name, level, health)', 3),
            ]),
        PyTask(
            "Live scoreboard",
            "Keep score for a game by changing one variable again and again.",
            example='''
                score = 0
                print("Start:", score)
                score = score + 10
                print("Coin found:", score)
            ''',
            code='''
                score = 0                          #@1
                print("Start:", score)
                score = score + 10
                print("Coin found:", score)
                score = score + 50                 #@3
                print("Gem found:", score)
                score = score - 25                 #@4
                print("Trap hit:", score)
                score = score * 2                  #@5
                print("Double points:", score)
            ''',
            steps=[
                S("Look at this program and decide what it will print, then type it in.", code="example"),
                S("Run it: were you right?", run=[], on="example"),
                S("Now change it: add a gem worth 50 points, and print the new score.", run=[]),
                S("Add a trap that takes 25 points away.", run=[]),
                S("Finish with a bonus that doubles the score: `*` means multiply.", run=[]),
            ],
            checks=[
                C("The coin, the gem and the trap give 10, 60 and 35", "The gem adds 50 and the trap takes away 25, each with a `print` after it.",
                  order=["10", "60", "35"]),
                C("The bonus doubles the score to 70", "The last line of maths is `score = score * 2`.", has=[70]),
                C("Every new score is worked out from the old one", "Let Python do the maths: `score = score + 50`.",
                  uses={"variable maths": 4}),
            ],
            right=['score = 0\nprint(score)\nscore += 10\nprint(score)\nscore += 50\nprint(score)\nscore -= 25\nprint(score)\nscore *= 2\nprint(score)'],
            wrong=[
                ('score = 0\nscore = score + 10\nprint(score)\nscore = score + 5\nprint(score)\nscore = score - 25\nprint(score)', 1),
                ('score = 0\nscore = score + 10\nprint(score)\nscore = score + 50\nprint(score)\nscore = score - 25\nprint(score)\n'
                 'score = score + 2\nprint(score)', 2),
                ('score = 10\nprint(score)\nscore = 60\nprint(score)\nscore = 35\nprint(score)\nscore = 70\nprint(score)', 3),
            ]),
        PyTask(
            "Tuck shop receipt",
            "Work out what a snack order costs and print the receipt.",
            code='''
                drink = 1.50                                  #@1
                snack = 0.75
                drinks = 2                                    #@2
                snacks = 3
                total = drink * drinks + snack * snacks       #@3
                print("TUCK SHOP")                            #@4
                print("Drinks:", drinks)
                print("Snacks:", snacks)
                print("Total:", total)
                change = 10 - total                           #@5
                print("Change from 10 pounds:", change)
            ''',
            steps=[
                S("Store two prices: a drink costs 1.50 and a snack costs 0.75."),
                S("Store how many you want in two more variables: 2 drinks and 3 snacks."),
                S("Work out the cost of everything in a variable called `total`."),
                S("Print a heading, how many of each you bought, and the total.", run=[]),
                S("You pay with a 10 pound note, so work out the change and print it.", run=[]),
            ],
            checks=[
                C("The total is 5.25", "Multiply each price by how many you want, then add the two together.", has=[5.25]),
                C("The change is 4.75", "Take the total away from 10.", has=[4.75]),
                C("The receipt follows when the order changes", "Use your variables in the sum, not the numbers.",
                  swap=[2, 4], has=[8.25, 1.75]),
            ],
            hints=[
                H("Use `*` to multiply a price by an amount, like these cinema tickets.", '''
                    ticket = 4.50
                    people = 2
                    cost = ticket * people
                    print("Cost:", cost)
                '''),
                H("You need one sum for the drinks and one for the snacks, joined with `+`."),
            ],
            right=['drink = 1.5\nsnack = 0.75\nd = 2\ns = 3\na = drink * d\nb = snack * s\ntotal = a + b\nprint("Total", total)\n'
                   'print("Change", 10 - total)'],
            wrong=[
                ('drink = 1.50\nsnack = 0.75\ntotal = drink + snack\nprint(total)\nprint(10 - total)', 1),
                ('drink = 1.50\nsnack = 0.75\nd = 2\ns = 3\ntotal = drink * d + snack * s\nprint(total)\nprint(total - 10)', 2),
                ('d = 2\ns = 3\ntotal = 1.50 * 2 + 0.75 * 3\nprint(d, s)\nprint(total)\nprint(10 - total)', 3),
            ]),
        PyTask(
            "Party planner",
            "Plan a birthday party and find out how much money is left.",
            code='''
                friends = 12
                pizza = 3.50
                drink = 1.25
                hall = 30
                money = 100
                pizzas = friends * pizza
                drinks = friends * drink
                total = pizzas + drinks + hall
                print("PARTY FOR", friends)
                print("Pizza:", pizzas)
                print("Drinks:", drinks)
                print("Hall:", hall)
                print("Total:", total)
                print("Money left:", money - total)
            ''',
            steps=[
                S("Twelve friends are coming, and each one gets a pizza for 3.50 and a drink for 1.25."),
                S("The hall costs 30 pounds, and you have 100 pounds to spend."),
                S("Print the cost of the pizza, the cost of the drinks, the total, and the money left."),
                S("How many friends could you afford? Try other numbers, then put 12 back."),
            ],
            checks=[
                C("Pizza costs 42 and drinks cost 15", "Multiply each price by the number of friends, and print both answers.", has=[42, 15]),
                C("The total is 87, with 13 left", "Add the pizza, the drinks and the hall, then take that away from 100.", has=[87, 13]),
                C("Changing the number of friends changes everything", "Store 12 once, in a variable, and use that variable in every sum.",
                  swap=[12, 10], has=[77.5, 22.5]),
            ],
            hints=[
                H("Start with five variables: the friends, the two prices, the hall and the money."),
                H("Work out one thing at a time, and give each answer a name.", '''
                    buses = 3
                    seats = 40
                    places = buses * seats
                    print("Places:", places)
                '''),
            ],
            right=['n = 12\nprint("Pizza", n * 3.5)\nprint("Drinks", n * 1.25)\ncost = n * 3.5 + n * 1.25 + 30\nprint("Total", cost)\nprint("Left", 100 - cost)'],
            wrong=[
                ('friends = 12\ntotal = friends * 3.5 + friends * 1.25 + 30\nprint(total)\nprint(100 - total)', 1),
                ('friends = 12\nprint(friends * 3.5)\nprint(friends * 1.25)\nprint(friends * 3.5 + friends * 1.25)', 2),
                ('friends = 12\nprint(12 * 3.5)\nprint(12 * 1.25)\nprint(12 * 3.5 + 12 * 1.25 + 30)\nprint(100 - 87)', 3),
            ]),
    ])

# ------------------------------------------------------ Input and data types
INPUT = Lab(
    "python-input-and-data-types", "introduction-to-python", "Input and data types", 7, "python",
    lead="Ask questions, and turn the answers into numbers you can use.",
    tasks=[
        PyTask(
            "Chatbot",
            "Make a chatbot that asks questions and talks back.",
            code='''
                name = input("What is your name? ")            #@1
                print("Hello", name)                           #@2
                hobby = input("What do you like doing? ")      #@4
                print("I like", hobby, "too!")
                food = input("What is your favourite food? ")  #@5
                print("Yum! Save some", food, "for me.")
            ''',
            demo=["Zara", "dancing", "noodles"],
            steps=[
                S("Ask a question with `input`, and leave a space after the question mark."),
                S("Print a reply that uses the answer."),
                S("Press **Run**, type your name on the screen, then press Enter.", run=["Zara"], code=False),
                S("Ask a second question, and use the answer in a reply.", run=["Zara", "dancing"]),
                S("Make up a third question of your own, with its own reply.", code=False),
            ],
            checks=[
                C("It asks at least three questions", "Each question needs an `input` of its own.",
                  type=["Zed", "chess", "grapes", "purple", "Rex", "Kyle", "tennis", "Mars"], asks=3),
                C("Every answer is used in a reply", "Put the variable after a comma in `print`, with no speech marks.",
                  type=["Zed", "chess", "grapes", "purple", "Rex", "Kyle", "tennis", "Mars"], echo=True),
            ],
            right=['a = input("Name? ")\nprint("Hi " + a)\nb = input("Pet? ")\nprint("Aw", b)\nc = input("Team? ")\nprint("Go", c)\nd = input("Age? ")\nprint(d)'],
            wrong=[
                ('a = input("Name? ")\nprint("Hi", a)\nb = input("Pet? ")\nprint("Aw", b)', 1),
                ('name = input("Name? ")\nprint("Hello name")\nb = input("Pet? ")\nprint("Aw", b)\nc = input("Team? ")\nprint(c)', 2),
            ]),
        PyTask(
            "Time machine",
            "Tell travellers how old they will be in ten years.",
            code='''
                name = input("What is your name? ")                    #@1
                age = {{int}}(input("How old are you? "))              #@2
                future = age {{+ 10}}                                  #@3
                print(name, "in ten years you will be", {{future}})    #@4
            ''',
            demo=["Omar", "12"],
            steps=[
                S("Ask for the traveller's name."),
                S("`input` always gives text, so which word turns the age into a whole number?"),
                S("Work out the age ten years from now: what goes in the gap?"),
                S("Print the answer: which variable goes in the gap?", run=["Omar", "12"]),
                S("Run it again, type `twelve` in letters, and read what Python tells you.", run=["Omar", "twelve"], code=False, fails=True),
            ],
            checks=[
                C("Age 12 gives 22", "Add 10 to the age, then print the new number.",
                  type=[[["name", "called"], "Zed"], [["old", "age"], "12"]], has=[22]),
                C("It works for any age", "Do the maths with your variable: `age + 10`.",
                  type=[[["name", "called"], "Zed"], [["old", "age"], "40"]], has=[50]),
                C("It uses the traveller's name", "Put `name` in the last `print`, with no speech marks.",
                  type=[[["name", "called"], "Zed"], [["old", "age"], "12"]], has=["Zed"]),
            ],
            right=['age = int(input("How old are you? "))\nname = input("Name? ")\nprint(name + " will be " + str(age + 10))'],
            wrong=[
                ('name = input("Name? ")\nage = int(input("Age? "))\nprint(name, age + 1)', 1),
                ('name = input("Name? ")\nage = int(input("Age? "))\nprint(name, "you will be 22")', 2),
                ('name = input("Name? ")\nage = int(input("Age? "))\nprint("You will be", age + 10)', 3),
            ]),
        PyTask(
            "Pocket money saver",
            "Change a savings calculator so that it works for anyone.",
            example='''
                weekly = float(input("How much do you save a week? "))
                total = weekly * 10
                print("After 10 weeks you will have", total)
            ''',
            code='''
                weekly = float(input("How much do you save a week? "))     #@1
                weeks = int(input("How many weeks? "))                     #@3
                start = float(input("How much have you got already? "))    #@4
                total = weekly * 10                                        #@1-2
                total = weekly * weeks                                     #@3-3
                total = start + weekly * weeks                             #@4
                print("After 10 weeks you will have", total)               #@1-2
                print("After", weeks, "weeks you will have", total)        #@3
            ''',
            demo=["2.50", "8", "15"],
            steps=[
                S("Look at this program and decide what it prints for `2.50`, then type it in.", code="example"),
                S("Run it with `2.50`: were you right?", run=["2.50"], on="example"),
                S("Now change it: ask how many weeks to save for, and use that everywhere instead of 10.", run=["2.50", "8"]),
                S("Ask how much the person has already, and add that to the total.", run=["2.50", "8", "15"]),
            ],
            checks=[
                C("2.50 a week for 8 weeks, with 15 already, gives 35", "Multiply the weekly money by the weeks, then add the money they had already.",
                  type=[[["how many", "number of weeks"], "8"], [["already", "start", "now", "got"], "15"], [["save", "week", "much"], "2.50"]], has=[35]),
                C("It works with other numbers", "Use the variables in the sum, with no numbers of your own.",
                  type=[[["how many", "number of weeks"], "4"], [["already", "start", "now", "got"], "5"], [["save", "week", "much"], "3"]], has=[17]),
                C("The answer says how many weeks", "Put `weeks` in the last `print`, with commas around it.",
                  type=[[["how many", "number of weeks"], "9"], [["already", "start", "now", "got"], "5"], [["save", "week", "much"], "3"]], has=[9, 32]),
            ],
            hints=[
                H("Weeks are whole numbers, so use `int`; money can have pence, so use `float`."),
            ],
            wrong=[
                ('weekly = float(input("Save a week? "))\nweeks = int(input("How many weeks? "))\nstart = float(input("Got already? "))\n'
                 'print("After", weeks, "weeks:", weekly * weeks)', 1),
                ('weekly = float(input("Save a week? "))\nweeks = int(input("How many weeks? "))\nstart = float(input("Got already? "))\n'
                 'print("After", weeks, "weeks:", start + weekly * 8)', 2),
                ('weekly = float(input("Save a week? "))\nweeks = int(input("How many weeks? "))\nstart = float(input("Got already? "))\n'
                 'print("You will have", start + weekly * weeks)', 3),
            ]),
        PyTask(
            "Split the bill",
            "Share the cost of a meal fairly between friends.",
            code='''
                bill = float(input("How much is the bill? "))      #@1
                tip = float(input("How much is the tip? "))        #@2
                friends = int(input("How many friends? "))         #@3
                total = bill + tip                                 #@4
                each = total / friends
                print("Total to pay:", total)                      #@5
                print("Each friend pays:", each)
            ''',
            demo=["36.50", "3.50", "4"],
            steps=[
                S("Ask how much the bill is: pounds and pence need `float`, not `int`."),
                S("Ask how much tip to leave."),
                S("Ask how many friends are sharing."),
                S("Add the tip to the bill, then divide by the number of friends with `/`."),
                S("Print the total, and what each friend pays.", run=["36.50", "3.50", "4"]),
            ],
            checks=[
                C("36.50 with a 3.50 tip between 4 is 40 in total and 10 each", "Add the tip before you divide by the number of friends.",
                  type=[[["bill", "cost", "meal", "food"], "36.50"], [["tip"], "3.50"], [["friend", "people", "many", "sharing"], "4"]], has=[40, 10]),
                C("It works for another table", "Use the variables in both sums.",
                  type=[[["bill", "cost", "meal", "food"], "20"], [["tip"], "1"], [["friend", "people", "many", "sharing"], "3"]], has=[21, 7]),
                C("Money uses `float` and people use `int`", "Wrap each money question in `float( )` and the friends question in `int( )`.",
                  uses={"float()": 2, "int()": 1}),
            ],
            hints=[
                H("A number question has two pairs of brackets, one inside the other.", '''
                    price = float(input("Price? "))
                '''),
                H("Sharing sweets works the same way.", '''
                    sweets = 24
                    children = 6
                    each = sweets / children
                    print("Each child gets", each)
                '''),
            ],
            right=['f = int(input("How many people? "))\nb = float(input("Bill? "))\nt = float(input("Tip? "))\nprint("Total", b + t)\nprint("Each", (b + t) / f)'],
            wrong=[
                ('b = float(input("Bill? "))\nt = float(input("Tip? "))\nf = int(input("How many? "))\nprint(b + t)\nprint(b + t / f)', 1),
                ('b = float(input("Bill? "))\nt = float(input("Tip? "))\nf = int(input("How many? "))\nprint(b + t)\nprint((b + t) / 4)', 2),
                ('b = float(input("Bill? "))\nt = float(input("Tip? "))\nf = float(input("How many? "))\nprint(b + t)\nprint((b + t) / f)', 3),
            ]),
        PyTask(
            "School trip",
            "Work out what every student has to pay for a school trip.",
            code='''
                place = input("Where are you going? ")
                students = int(input("How many students? "))
                ticket = float(input("Price of one ticket? "))
                coach = float(input("Price of the coach? "))
                total = students * ticket + coach
                each = total / students
                print("Trip to", place)
                print("Total cost:", total)
                print("Each student pays:", each)
            ''',
            demo=["the zoo", "30", "12.50", "300"],
            steps=[
                S("Ask where the trip is going, how many students are going, the price of a ticket and the price of the coach."),
                S("Work out the total: a ticket for every student, and one coach for them all."),
                S("Share the total equally between the students."),
                S("Print the place, the total and the price for each student in clear sentences."),
            ],
            checks=[
                C("30 students, tickets at 12.50 and a 300 coach cost 675, or 22.50 each", "The tickets cost `students * ticket`, and the coach is added once.",
                  type=[[["where", "place", "going"], "York"], [["students", "many", "pupils", "people"], "30"], [["ticket"], "12.50"], [["coach", "bus"], "300"]],
                  has=[675, 22.5]),
                C("It works for another trip", "Use the variables in every sum.",
                  type=[[["where", "place", "going"], "York"], [["students", "many", "pupils", "people"], "20"], [["ticket"], "8"], [["coach", "bus"], "100"]],
                  has=[260, 13]),
                C("It names the place", "Use the first answer in a `print`.",
                  type=[[["where", "place", "going"], "York"], [["students", "many", "pupils", "people"], "30"], [["ticket"], "12.50"], [["coach", "bus"], "300"]],
                  has=["York"]),
            ],
            hints=[
                H("The place is text, the students are a whole number, and the prices need `float`."),
                H("Python does `*` before `+`, so `students * ticket + coach` adds the coach only once."),
            ],
            wrong=[
                ('p = input("Where? ")\ns = int(input("Students? "))\nt = float(input("Ticket? "))\nc = float(input("Coach? "))\n'
                 'total = s * (t + c)\nprint(p, total, total / s)', 1),
                ('p = input("Where? ")\ns = int(input("Students? "))\nt = float(input("Ticket? "))\nc = float(input("Coach? "))\n'
                 'total = s * t + c\nprint(p, total, total / 30)', 2),
                ('p = input("Where? ")\ns = int(input("Students? "))\nt = float(input("Ticket? "))\nc = float(input("Coach? "))\n'
                 'total = s * t + c\nprint(total, total / s)', 3),
            ]),
    ])

# --------------------------------------------------------- Making decisions
DECIDE = Lab(
    "python-making-decisions", "introduction-to-python", "Making decisions", 7, "python",
    lead="Use `if`, `elif` and `else` to make programs that choose.",
    tasks=[
        PyTask(
            "Roller coaster gate",
            "Decide who is tall enough to ride.",
            code='''
                height = int(input("How tall are you in cm? "))    #@1
                if height >= 120«:»                                #@2
                    print("Climb aboard!")                         #@3
                else«:»                                            #@4
                    print("Sorry, you are too small today.")
            ''',
            demo=["150"],
            steps=[
                S("Ask for the rider's height as a whole number."),
                S("Check if the height is 120 or more, and finish the line with a colon."),
                S("Press Enter, and the editor moves in for you: this line runs only when the check is true."),
                S("Press Backspace to go back to the edge, then say what happens to everyone else."),
                S("Run it with `150`, then `119`, then `120`: who gets on?", run=[["150"], ["119"], ["120"]], code=False),
                S("Make it yours: change both messages to suit your own ride.", code=False),
            ],
            checks=[
                C("120 or more gets on, and 119 or less does not", "The check is `height >= 120`, which includes 120 itself.",
                  groups=[[["150"], ["120"], ["121"]], [["119"], ["90"]]]),
                C("It uses `if` with `else`", "`else:` goes under the `if` block, back at the edge.", uses={"if": 1, "else": 1}),
            ],
            right=['h = int(input("Height? "))\nif h < 120:\n    print("No")\nelse:\n    print("Yes")'],
            wrong=[
                ('h = int(input("Height? "))\nif h > 120:\n    print("Yes")\nelse:\n    print("No")', 1),
                ('h = int(input("Height? "))\nif h >= 120:\n    print("Yes")\nif h < 120:\n    print("No")', 2),
            ]),
        PyTask(
            "Unlock the phone",
            "Make a lock screen that opens for only one PIN.",
            code='''
                pin = "2580"                                 #@1
                guess = input("Enter your PIN: ")
                if guess {{==}} pin:                         #@2
                    print("Unlocked")
                {{else}}:                                    #@3
                    print("Wrong PIN")
            ''',
            demo=["2580"],
            steps=[
                S("Store the PIN as text, and ask the user for theirs."),
                S("Which symbol checks if two things are the same? It is not a single `=`."),
                S("Which word catches every other answer?"),
                S("Test it with the right PIN and with a wrong one.", run=[["2580"], ["1234"]], code=False),
                S("Add a second line inside each part: a welcome for the owner and a warning for everyone else.", code=False),
            ],
            checks=[
                C("`2580` unlocks it", "Compare `guess` with `pin`, and print `Unlocked` when they match.", type=["2580"], has=["unlocked"]),
                C("Any other PIN stays locked", "The word `Unlocked` belongs only inside the `if`.",
                  tests=[{"type": ["1234"], "hasnt": ["unlocked"], "lines": 1}, {"type": [""], "hasnt": ["unlocked"], "lines": 1}]),
                C("Each part has two lines", "Indent both lines, so they belong to the `if` or to the `else`.",
                  tests=[{"type": ["2580"], "lines": 2, "uses": {"else": 1}}, {"type": ["1234"], "lines": 2, "uses": {"print()": 4}}]),
            ],
            answer='''
                pin = "2580"
                guess = input("Enter your PIN: ")
                if guess == pin:
                    print("Unlocked")
                    print("Welcome back, Sam")
                else:
                    print("Wrong PIN")
                    print("This phone belongs to Sam")
            ''',
            wrong=[
                ('pin = 2580\nguess = input("PIN: ")\nif guess == pin:\n    print("Unlocked")\nelse:\n    print("Wrong")', 1),
                ('pin = "2580"\nguess = input("PIN: ")\nif guess == pin:\n    print("Welcome")\nprint("Unlocked")', 2),
                ('pin = "2580"\nguess = input("PIN: ")\nif guess == pin:\n    print("Unlocked")\nelse:\n    print("Wrong PIN")', 3),
            ]),
        PyTask(
            "What shall I wear?",
            "Change a weather program so that it gives better advice.",
            example='''
                temp = int(input("What is the temperature? "))
                if temp < 10:
                    print("Wear a coat")
                else:
                    print("Wear a light top")
            ''',
            code='''
                temp = int(input("What is the temperature? "))    #@1
                if temp < 10:
                    print("Wear a coat")
                elif temp < 20:                                   #@3
                    print("Wear a jumper")
                else:                                             #@1
                    print("Wear a light top")
                rain = input("Is it raining? ")                   #@4
                if rain == "yes":
                    print("Take an umbrella")
            ''',
            demo=["15", "yes"],
            steps=[
                S("Look at this program and decide what it says for `8` and for `15`, then type it in.", code="example"),
                S("Run it with both numbers: were you right?", run=[["8"], ["15"]], on="example"),
                S("Now change it: from 10 to 19 degrees it should say to wear a jumper, so add an `elif`.", run=[["8"], ["15"], ["25"]]),
                S("At the end, ask if it is raining, and tell people to take an umbrella if they type `yes`.", run=["15", "yes"]),
            ],
            checks=[
                C("9 gives a coat, 10 and 19 a jumper, and 20 a light top", "Check for under 10 first, then `elif temp < 20`, then `else`.", tests=[
                    {"type": [[["temp", "degree", "hot", "warm", "cold"], "9"], [["rain"], "no"]], "has": ["coat"], "hasnt": ["jumper", "light top"]},
                    {"type": [[["temp", "degree", "hot", "warm", "cold"], "10"], [["rain"], "no"]], "has": ["jumper"], "hasnt": ["coat", "light top"]},
                    {"type": [[["temp", "degree", "hot", "warm", "cold"], "19"], [["rain"], "no"]], "has": ["jumper"], "hasnt": ["coat", "light top"]},
                    {"type": [[["temp", "degree", "hot", "warm", "cold"], "20"], [["rain"], "no"]], "has": ["light top"], "hasnt": ["coat", "jumper"]}]),
                C("It uses `elif`", "`elif` goes between the `if` block and the `else` block.", uses={"elif": 1}),
                C("Only `yes` to rain gives an umbrella", "Compare the answer with `\"yes\"`, using two equals signs.", tests=[
                    {"type": [[["temp", "degree", "hot", "warm", "cold"], "15"], [["rain"], "yes"]], "has": ["umbrella"]},
                    {"type": [[["temp", "degree", "hot", "warm", "cold"], "15"], [["rain"], "no"]], "hasnt": ["umbrella"], "asks": 2}]),
            ],
            wrong=[
                ('t = int(input("Temperature? "))\nif t < 10:\n    print("Wear a coat")\nelif t <= 20:\n    print("Wear a jumper")\nelse:\n    print("Wear a light top")\n'
                 'r = input("Is it raining? ")\nif r == "yes":\n    print("Take an umbrella")', 1),
                ('t = int(input("Temperature? "))\nif t < 10:\n    print("Wear a coat")\nelse:\n    print("Wear a light top")\n'
                 'r = input("Is it raining? ")\nif r == "yes":\n    print("Take an umbrella")', 2),
                ('t = int(input("Temperature? "))\nif t < 10:\n    print("Wear a coat")\nelif t < 20:\n    print("Wear a jumper")\nelse:\n    print("Wear a light top")\n'
                 'r = input("Is it raining? ")\nprint("Take an umbrella")', 3),
            ]),
        PyTask(
            "Medal maker",
            "Give each player the medal their points deserve.",
            code='''
                points = int(input("How many points? "))    #@1
                if points >= 90:                            #@2
                    print("Gold medal")
                elif points >= 70:                          #@3
                    print("Silver medal")
                elif points >= 50:
                    print("Bronze medal")
                else:                                       #@4
                    print("Keep training")
            ''',
            demo=["75"],
            steps=[
                S("Ask how many points the player scored."),
                S("Give 90 points or more a gold medal.", run=["95"]),
                S("Use `elif` for silver at 70 or more, and `elif` again for bronze at 50 or more.", run=[["75"], ["52"]]),
                S("Tell everyone else to keep training.", run=["20"]),
                S("Test the edges, because that is where mistakes hide.", run=[["90"], ["89"], ["50"], ["49"]]),
            ],
            checks=[
                C("90 is gold and 89 is silver", "Use `>=` so that 90 itself counts, and test for gold first.", tests=[
                    {"type": ["90"], "has": ["gold"], "hasnt": ["silver", "bronze"]}, {"type": ["89"], "has": ["silver"], "hasnt": ["gold", "bronze"]}]),
                C("70 is silver, 69 and 50 are bronze", "Silver starts at 70 and bronze starts at 50.", tests=[
                    {"type": ["70"], "has": ["silver"]}, {"type": ["69"], "has": ["bronze"], "hasnt": ["silver"]}, {"type": ["50"], "has": ["bronze"]}]),
                C("49 gets no medal, only a message", "Finish with `else:` and one more `print`.",
                  type=["49"], hasnt=["gold", "silver", "bronze"], lines=1),
                C("It uses `elif` twice", "One `if`, two `elif` and one `else` cover all four results.", uses={"elif": 2, "else": 1}),
            ],
            hints=[
                H("A speed camera works in the same way.", '''
                    speed = 65
                    if speed > 70:
                        print("Too fast")
                    elif speed > 60:
                        print("Careful")
                    else:
                        print("Safe")
                '''),
                H("Python stops at the first check that is true, so the hardest one goes first."),
            ],
            wrong=[
                ('p = int(input("Points? "))\nif p > 90:\n    print("Gold")\nelif p >= 70:\n    print("Silver")\nelif p >= 50:\n    print("Bronze")\nelse:\n    print("Try again")', 1),
                ('p = int(input("Points? "))\nif p >= 50:\n    print("Bronze")\nelif p >= 70:\n    print("Silver")\nelif p >= 90:\n    print("Gold")\nelse:\n    print("Try again")', 2),
                ('p = int(input("Points? "))\nif p >= 90:\n    print("Gold")\nelif p >= 70:\n    print("Silver")\nelse:\n    print("Bronze")', 3),
                ('p = int(input("Points? "))\nif p >= 90:\n    print("Gold")\nif p >= 70 and p < 90:\n    print("Silver")\nif p >= 50 and p < 70:\n    print("Bronze")\n'
                 'if p < 50:\n    print("Try again")', 4),
            ]),
        PyTask(
            "Escape the castle",
            "Write an adventure where the player's choices change the story.",
            code='''
                print("You wake up in a dark castle.")
                door = input("Go left or right? ")
                if door == "left":
                    print("You find a spiral staircase.")
                    stairs = input("Go up or down? ")
                    if stairs == "up":
                        print("You reach the roof and slide down a rope.")
                        print("YOU ESCAPED!")
                    else:
                        print("Splash! You fall into the moat.")
                        print("GAME OVER")
                else:
                    print("A sleeping dragon opens one eye.")
                    print("GAME OVER")
            ''',
            demo=["left", "up"],
            steps=[
                S("Set the scene with a sentence or two."),
                S("Ask the player to type `left` or `right`, and tell a different part of the story for each."),
                S("On one of those paths, ask a second question that leads to two different endings."),
                S("Tell the player at every ending if they escaped or not."),
            ],
            checks=[
                C("`left` and `right` tell different stories", "Compare the answer with `\"left\"`, and put the other story under `else`.",
                  differs=[["left", "up", "a", "b"], ["right", "up", "a", "b"]]),
                C("There is a second question inside a path", "Indent the second `input` and its `if`, so they sit inside the first `if`.",
                  uses={"input()": 2, "if": 2}),
                C("Every question has an `else`", "`else` catches any other answer, so nobody is stuck.", uses={"else": 2}),
            ],
            hints=[
                H("An `if` can sit inside another `if`, one step further in.", '''
                    drink = input("Tea or juice? ")
                    if drink == "juice":
                        fruit = input("Apple or orange? ")
                        if fruit == "apple":
                            print("Here is apple juice")
                        else:
                            print("Here is orange juice")
                    else:
                        print("Here is your tea")
                '''),
                H("Plan the story as a tree on paper first: two branches, then two more on one of them."),
            ],
            wrong=[
                ('d = input("left or right? ")\nif d == "up":\n    e = input("?")\n    if e == "a":\n        print("x")\n    else:\n        print("y")\nelse:\n    print("You are lost")', 1),
                ('d = input("left or right? ")\nif d == "left":\n    print("You win")\nelse:\n    print("You lose")', 2),
                ('d = input("left or right? ")\nif d == "left":\n    e = input("Up? ")\n    if e == "up":\n        print("Win")\nelse:\n    print("Lose")', 3),
            ]),
    ])

LABS = [OUTPUT, INPUT, DECIDE]
