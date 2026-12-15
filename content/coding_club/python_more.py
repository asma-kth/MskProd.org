"""Coding Club, Python track, days 7 to 11: five more projects of one
session each, two with the turtle and three with tkinter."""
from . import Step, Challenge, Project, Window, change


RUN_HERE = "A computer with Thonny or IDLE, or this page's **Run it here** button"

# ------------------------------------------------------ day 7: chart maker

CH1 = """import turtle

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

# the axes
t.pensize(2)
t.penup()
t.goto(-240, 130)
t.pendown()
t.goto(-240, -150)
t.goto(240, -150)

turtle.done()"""

CH_BAR = """
def bar(x, height, colour):
    t.penup()
    t.goto(x, -150)
    t.pendown()
    t.color("black", colour)
    t.begin_fill()
    t.goto(x, -150 + height)
    t.goto(x + 60, -150 + height)
    t.goto(x + 60, -150)
    t.goto(x, -150)
    t.end_fill()
"""

CH_LABEL = """
def label(x, y, text, size):
    t.penup()
    t.goto(x, y)
    t.write(text, align="center", font=("Arial", size, "normal"))
"""

CH2 = change(CH1, ("t.speed(0)\n", "t.speed(0)\n" + CH_BAR),
             ("\nturtle.done()", '\nbar(-210, 160, "orange")\n\nturtle.done()'))
CH3 = change(CH2, ("t.speed(0)\n", "t.speed(0)\n\nvotes = [8, 12, 3, 5, 4]\n"),
             ('bar(-210, 160, "orange")\n',
              '# the bars\nfor i in range(len(votes)):\n    x = -210 + i * 90\n    height = votes[i] * 20\n'
              '    bar(x, height, "orange")\n'))
CH4 = change(CH3, ("votes = [8, 12, 3, 5, 4]\n",
                   'votes = [8, 12, 3, 5, 4]\ncolours = ["orange", "royalblue", "gold", "plum", "lightgreen"]\n'),
             ('bar(x, height, "orange")', "bar(x, height, colours[i])"))
CH5 = change(CH4, ("votes = [8, 12, 3, 5, 4]\n", 'names = ["Cats", "Dogs", "Fish", "Rabbits", "Birds"]\n'
                                                 "votes = [8, 12, 3, 5, 4]\n"),
             ("    t.end_fill()\n", "    t.end_fill()\n" + CH_LABEL),
             ("bar(x, height, colours[i])\n", "bar(x, height, colours[i])\n    label(x + 30, -175, names[i], 12)\n"))
CH6 = change(CH5, ("label(x + 30, -175, names[i], 12)\n",
                   "label(x + 30, -175, names[i], 12)\n    label(x + 30, -150 + height + 5, str(votes[i]), 12)\n"))
CH7 = change(CH6, ("# the bars\nfor", "# the bars\nbiggest = max(votes)\nfor"),
             ("height = votes[i] * 20", "height = votes[i] / biggest * 250"))
CH8 = change(CH7, ("\nturtle.done()", '\n# the title\nlabel(0, 170, "Our favourite pets", 20)\n\nturtle.done()'))
CH9 = change(CH8, ("# the title\n", "# the title and the winner\n"),
             ('label(0, 170, "Our favourite pets", 20)\n',
              'label(0, 170, "Our favourite pets", 20)\ntotal = sum(votes)\nwinner = names[votes.index(biggest)]\n'
              'label(0, -210, winner + " won, with " + str(biggest) + " votes out of " + str(total), 12)\n'))

DAY7 = Project(
    7, "chart-maker", "Chart Maker",
    "Turn a class survey into a bar chart, with every bar the right height, its label and a winner.",
    "50 to 60 minutes",
    ["Keep data in lists, side by side, and reach each item by its index",
     "Draw shapes and text anywhere with `goto()` and `write()`",
     "Scale numbers so a chart always fits the window",
     "Use `max()`, `sum()` and `index()` to find out about a list"],
    [RUN_HERE, "Day 3's project, for functions with parameters"],
    [
        Step("Start with the axes",
             "Save a new file as `chart.py`. Every chart needs axes: a line up the side and a line along the "
             "bottom. `hideturtle()` hides the turtle and `speed(0)` makes it draw as fast as it can.\n\n"
             "`goto` draws a straight line to any point while the pen is down. The axes meet 240 steps left of the "
             "middle and 150 steps below it.",
             code=CH1,
             caption="Two axes, meeting at the bottom left.",
             watch="Call your file `chart.py`, never `turtle.py`."),
        Step("Draw one bar",
             "A bar is a filled rectangle standing on the bottom axis. The function `bar` takes three things: "
             "`x`, where the bar's left edge goes, `height`, how tall it is, and `colour`. It goes to the bottom "
             "left corner, then draws round the four corners with `goto`, filling as it goes. Every bar is 60 "
             "steps wide.",
             code=CH2,
             caption="One orange bar, 160 steps tall.",
             tip="`color(\"black\", colour)` gives the bar a black edge and fills it with its own colour."),
        Step("Put the data in a list",
             "This class voted for their favourite pet. Keep the votes in a list. `len(votes)` is how many items "
             "it has, 5, so the loop runs five times, with `i` going 0, 1, 2, 3, 4. `votes[i]` is item number `i`.\n\n"
             "Each bar is 90 steps to the right of the one before: 60 for the bar and 30 for a gap. Each vote is "
             "worth 20 steps of height.",
             code=CH3,
             caption="Five bars, one for each number in the list."),
        Step("A colour for each bar",
             "A second list holds a colour for each bar, in the same order. `colours[i]` is the colour of bar "
             "number `i`.",
             code=CH4,
             caption="Every bar has its own colour."),
        Step("Name the bars",
             "A chart is no use if nobody knows what the bars are. Add a third list with the pets' names, and a "
             "function `label` that writes text centred on a point. The names go 25 steps below the bottom axis, "
             "in the middle of each bar: `x + 30`.",
             code=CH5,
             caption="Each bar has its pet's name underneath.",
             watch="The three lists must have the same number of items. One item short, and Python stops with "
                   "*IndexError: list index out of range*."),
        Step("Show the numbers",
             "Write each bar's number just above its top. `write` needs text, so `str()` turns the number into "
             "text first.",
             code=CH6,
             caption="Each bar has its number on top."),
        Step("Scale it to fit",
             "Change Dogs' 12 to 40 and run it. The bar shoots off the top of the window, because 40 × 20 is 800 "
             "steps. Put the 12 back.\n\n"
             "To fit any numbers, find the biggest with `max(votes)`. Then make each bar `votes[i] / biggest * 250` "
             "steps tall. The tallest bar is always 250 steps, and the others are in proportion: a pet with half "
             "the votes gets a bar half as tall.",
             code=CH7,
             caption="Scaled: the tallest bar is 250 steps, and the others are in proportion.",
             tip="The numbers on top still say the real votes. Only the bars' heights are scaled."),
        Step("Add a title",
             "Write a title at the top, in a bigger size.",
             code=CH8,
             caption="The chart has a title."),
        Step("Who won?",
             "`sum(votes)` adds up all the votes. `votes.index(biggest)` finds where the biggest number is in "
             "the list, and the same position in `names` is the winner's name.",
             code=CH9,
             caption="The finished chart: Dogs won, with 12 votes out of 32."),
    ],
    ["Five bars, each its own colour, stand on the bottom axis.",
     "Each bar has its name underneath and its number on top.",
     "Dogs has the tallest bar, and every bar fits in the window.",
     "The title is at the top and the winner's line at the bottom.",
     "Change a number in `votes` and run it again: the chart changes to match, and still fits."],
    [Challenge("Gold for the winner",
               "Colour the winner's bar gold and every other bar light grey, so the winner stands out.",
               hint="Inside the loop, `if votes[i] == biggest:` draws the bar gold, and `else:` draws it "
                    "`\"lightgrey\"`.",
               answer=change(CH9, ("    bar(x, height, colours[i])\n",
                                   '    if votes[i] == biggest:\n        bar(x, height, "gold")\n    else:\n'
                                   '        bar(x, height, "lightgrey")\n'))),
     Challenge("Percentages",
               "Write each pet's share of the votes on top of its bar instead of the number, such as 25% for "
               "Cats.",
               hint="Work out `total = sum(votes)` before the loop. A share is `votes[i] / total * 100`, and "
                    "`round()` makes it a whole number. Add `\"%\"` to the end of the text.",
               answer=change(CH9, ("biggest = max(votes)\n", "biggest = max(votes)\ntotal = sum(votes)\n"),
                             ("    label(x + 30, -150 + height + 5, str(votes[i]), 12)\n",
                              "    percent = round(votes[i] / total * 100)\n"
                              '    label(x + 30, -150 + height + 5, str(percent) + "%", 12)\n'),
                             ("total = sum(votes)\nwinner", "winner"))),
     Challenge("Ask for the votes",
               "Run a survey in your club, then make the program ask for each pet's votes when it starts.",
               hint="Start with an empty list, `votes = []`. Loop through the names with `for name in names:`, "
                    "and add each answer to the list with `votes.append(int(input(\"Votes for \" + name + \"? \")))`.",
               answer=change(CH9, ("votes = [8, 12, 3, 5, 4]\n",
                                   'votes = []\nfor name in names:\n'
                                   '    votes.append(int(input("Votes for " + name + "? ")))\n')),
               inputs=("6", "9", "4", "7", "2"))],
    """
## Timing

1. 5 minutes: run a quick hands up survey (favourite pet, sport or food), so students can use their own data at the end.
2. 15 minutes: steps 1 to 3. Step 3 is the big idea: one list, one loop, one bar for each item.
3. 20 minutes: steps 4 to 7. Ask the class to predict step 7's problem before they try 20 votes.
4. 10 minutes: steps 8 and 9, the tests, then students put in their own survey data.

## Mistakes to look out for

1. Lists of different lengths: *IndexError: list index out of range* inside the loop.
2. `votes(i)` with round brackets: *TypeError: 'list' object is not callable*. Lists use square brackets.
3. `label(x, y, votes[i], 12)` without `str()` works for `write`, but `winner + " won, with " + biggest` crashes with *TypeError: can only concatenate str (not "int") to str*.
4. A line from one label to the next: `penup()` is missing before `goto` in `label`.
5. Every bar in the same place: `x = -210 + i * 90` was typed as `x = -210 + 90`.

## Going further

This is a good link to maths: bar charts, proportion and scale factors. Step 7 is the same idea as scaling a recipe. The three lists side by side are like the columns of a table, which leads well into records, CSV files and databases later on.
""",
    words=[("list", "Many values kept together in order, such as `[8, 12, 3, 5, 4]`."),
           ("index", "An item's position in a list, counting from 0. `votes[1]` is the second vote."),
           ("max and sum", "`max(votes)` is the biggest number in a list, and `sum(votes)` is all of them added up."),
           ("scale", "To make every number bigger or smaller by the same amount, so a drawing fits.")],
    file="chart.py", icon="i-chart")

# --------------------------------------------------- day 8: fractal forest

FF1 = """import turtle

t = turtle.Turtle()
t.speed(0)
t.color("sienna")
t.pensize(4)
t.left(90)

# the trunk
t.penup()
t.goto(0, -200)
t.pendown()
t.forward(100)

turtle.done()"""

FF2 = change(FF1, ("t.left(90)\n", "t.left(90)\n\ndef twig(length):\n    t.forward(length)\n    t.back(length)\n"),
             ("t.forward(100)\n", "t.forward(100)\n\n# two twigs\nt.left(30)\ntwig(70)\nt.right(60)\ntwig(70)\n"
                                  "t.left(30)\n"))

FF_BRANCH = """def branch(length):
    if length < 10:
        return
    t.forward(length)
    t.left(30)
    branch(length * 0.7)
    t.right(60)
    branch(length * 0.7)
    t.left(30)
    t.back(length)
"""

FF3 = change(FF2, ("def twig(length):\n    t.forward(length)\n    t.back(length)\n", FF_BRANCH),
             ("# the trunk\n", "# the tree\n"),
             ("t.forward(100)\n\n# two twigs\nt.left(30)\ntwig(70)\nt.right(60)\ntwig(70)\nt.left(30)\n",
              "branch(100)\n"))
FF4 = change(FF3, ("t.pensize(4)\n", ""),
             ("        return\n    t.forward(length)\n", "        return\n    t.pensize(length / 10)\n"
                                                         "    t.forward(length)\n"))
FF5 = change(FF4, ('t.color("sienna")\n', ""),
             ("    t.pensize(length / 10)\n", '    t.pensize(length / 10)\n    if length < 20:\n'
                                            '        t.color("olivedrab")\n    else:\n        t.color("sienna")\n'),
             ("    t.back(length)\n", "    t.penup()\n    t.back(length)\n    t.pendown()\n"))
FF6 = change(FF5, ("    if length < 10:\n        return\n", '    if length < 10:\n        t.dot(8, "forestgreen")\n'
                                                           "        return\n"))
FF7 = change(FF6, ("import turtle\n", "import turtle\nimport random\n"),
             ("    t.left(30)\n    branch(length * 0.7)\n    t.right(60)\n    branch(length * 0.7)\n    t.left(30)\n",
              "    left_angle = random.randint(15, 40)\n    right_angle = random.randint(15, 40)\n"
              "    t.left(left_angle)\n    branch(length * 0.7)\n    t.right(left_angle + right_angle)\n"
              "    branch(length * 0.7)\n    t.left(right_angle)\n"))
FF8 = change(FF7, ("t.speed(0)\nt.left(90)\n", "t.speed(0)\nt.hideturtle()\nturtle.tracer(0)\n"),
             ("    t.pendown()\n\n# the tree\nt.penup()\nt.goto(0, -200)\nt.pendown()\nbranch(100)\n",
              "    t.pendown()\n\ndef tree(x, y, size):\n    t.penup()\n    t.goto(x, y)\n    t.setheading(90)\n"
              "    t.pendown()\n    branch(size)\n\n# the forest\ntree(-170, -170, 70)\ntree(0, -190, 100)\n"
              "tree(170, -170, 80)\n\nturtle.update()\n"))
FF_RECT = """
def rectangle(left, bottom, right, top):
    t.penup()
    t.goto(left, bottom)
    t.pendown()
    t.goto(right, bottom)
    t.goto(right, top)
    t.goto(left, top)
    t.goto(left, bottom)
"""

FF9 = change(FF8, ("    branch(size)\n", "    branch(size)\n" + FF_RECT),
             ("# the forest\ntree(-170, -170, 70)\ntree(0, -190, 100)\ntree(170, -170, 80)\n",
              '# the sky and the grass\nt.color("lightblue")\nt.begin_fill()\nrectangle(-280, -210, 280, 210)\n'
              't.end_fill()\nt.color("seagreen")\nt.begin_fill()\nrectangle(-280, -210, 280, -150)\nt.end_fill()\n'
              "\n# the forest\ntree(-150, -170, 60)\ntree(0, -190, 90)\ntree(150, -170, 70)\n"
              '\n# the frame\nt.pensize(10)\nt.color("saddlebrown")\nrectangle(-280, -210, 280, 210)\n'))

DAY8 = Project(
    8, "fractal-forest", "Fractal Forest",
    "Grow a whole forest from one short function that calls itself.",
    "50 to 60 minutes",
    ["Write a **recursive** function: one that calls itself",
     "Stop recursion with a **base case**",
     "Change the pen as the branches get smaller",
     "Draw a big picture in a flash with `tracer(0)` and `update()`"],
    [RUN_HERE, "Day 3's project, for functions with parameters"],
    [
        Step("Start with a trunk",
             "Save a new file as `forest.py`. `left(90)` turns the turtle to face up the window. Lift the pen, "
             "move to 200 steps below the middle, and draw a trunk 100 steps tall.",
             code=FF1,
             caption="A brown trunk, standing up from the bottom of the window.",
             watch="Call your file `forest.py`, never `turtle.py`."),
        Step("Out and back again",
             "A twig goes out, then comes straight back with `back()`, so the turtle ends where it started. Turn "
             "left 30 degrees for one twig. Turn right 60 for the other: 30 to face straight up again and 30 more "
             "past it. Then left 30 to face straight up once more.",
             code=FF2,
             caption="A Y shape: a trunk with two twigs."),
        Step("Branches on branches",
             "Look at the Y: a stick with two smaller sticks on top. Now imagine each of those has two smaller "
             "sticks on top, and each of those has two more. A branch is a stick with two smaller branches on its "
             "end.\n\n"
             "So `branch` draws a stick, then calls **itself**, twice, to draw two branches 0.7 times as long. A "
             "function that calls itself is **recursive**. The `if` at the top is the **base case**: when a "
             "branch would be shorter than 10 steps, it stops. The trunk is just the first branch.",
             code=FF3,
             caption="A whole tree, from one function.",
             watch="Without the base case, the branches get smaller for ever and Python stops with "
                   "*RecursionError: maximum recursion depth exceeded*."),
        Step("Thinner and thinner",
             "Real branches get thinner as they go. Set the pen's size from the length: a branch 100 steps long "
             "is 10 wide, and one 20 steps long is 2 wide.",
             code=FF4,
             caption="A thick trunk and thin twigs."),
        Step("Brown wood, green twigs",
             "Make the short branches green and the long ones brown. There is a catch: after drawing its two "
             "small branches, the turtle walks back down with the pen it had at the tips, thin and green. Lift "
             "the pen for the walk back, so it does not draw over the brown wood.",
             code=FF5,
             caption="Brown wood with green twigs at the ends."),
        Step("Add the leaves",
             "The tips of the tree are where the base case stops. Put a leaf there: `dot(8, \"forestgreen\")` "
             "draws a dot 8 steps across.",
             code=FF6,
             caption="A leaf on the end of every twig."),
        Step("Grow it naturally",
             "Real trees are not perfect. Pick a random angle for each side. To end up facing the way it started, "
             "the turtle turns left by `left_angle`, right by both angles, then left by `right_angle`: the turns "
             "still cancel out.",
             code=FF7,
             caption="A tree with branches at random angles. Yours will look different.",
             tip="Run it a few times: every tree is different, like real ones."),
        Step("A forest in a flash",
             "Make a `tree` function that grows a tree of any size at any spot. `setheading(90)` points the "
             "turtle straight up, whichever way it faced before. Now grow three trees.\n\n"
             "`turtle.tracer(0)` stops the window showing every line as it is drawn, and `turtle.update()` shows "
             "the whole picture at the end, so even a big forest appears in a flash.",
             code=FF8,
             caption="Three trees of different sizes.",
             watch="With `tracer(0)`, nothing appears until `turtle.update()`. If your window stays empty, check "
                   "that line is there."),
        Step("Frame your forest",
             "Make it a picture to hang on the wall. A `rectangle` function draws a rectangle from its left, "
             "bottom, right and top edges. Fill one with sky and one with grass along the bottom, before the "
             "trees, so the trees grow in front of them. A thick brown rectangle drawn last is the frame.",
             code=FF9,
             caption="The finished forest, in its frame."),
    ],
    ["One function, `branch`, draws every tree.",
     "The branches get thinner, and green near the tips, with a leaf on every tip.",
     "No thin green lines run down the brown wood.",
     "Three trees of different sizes stand on the grass, inside a brown frame.",
     "Every run makes a slightly different forest."],
    [Challenge("Autumn",
               "Make it autumn: give every leaf a random colour from orange, gold, red and brown.",
               hint="Swap `\"forestgreen\"` for `random.choice([\"orange\", \"gold\", \"firebrick\", \"chocolate\"])`.",
               answer=change(FF9, ('t.dot(8, "forestgreen")',
                                   't.dot(8, random.choice(["orange", "gold", "firebrick", "chocolate"]))'))),
     Challenge("Three ways",
               "Make every branch split into three instead of two: left, straight on and right.",
               hint="Turn left, grow a branch, turn back to straight and grow another, then turn right and grow "
                    "the third, and turn back. With three branches each time, 0.6 instead of 0.7 keeps it tidy.",
               answer=change(FF9, ("    left_angle = random.randint(15, 40)\n    right_angle = random.randint(15, 40)\n"
                                   "    t.left(left_angle)\n    branch(length * 0.7)\n"
                                   "    t.right(left_angle + right_angle)\n    branch(length * 0.7)\n"
                                   "    t.left(right_angle)\n",
                                   "    angle = random.randint(25, 45)\n    t.left(angle)\n    branch(length * 0.6)\n"
                                   "    t.right(angle)\n    branch(length * 0.6)\n    t.right(angle)\n"
                                   "    branch(length * 0.6)\n    t.left(angle)\n"))),
     Challenge("Deep forest",
               "Grow ten trees at random places. Trees further away look smaller and higher up, so draw those "
               "first and the big near ones last.",
               hint="Raise the top of the grass to 30 steps below the middle. Then loop ten times: for tree `n`, "
                    "go 16 steps further down and make it 7 steps bigger than the one before, at a random `x`.",
               answer=change(FF9, ("rectangle(-280, -210, 280, -150)", "rectangle(-280, -210, 280, -30)"),
                             ("# the forest\ntree(-150, -170, 60)\ntree(0, -190, 90)\ntree(150, -170, 70)\n",
                              "# the forest, far trees first\nfor n in range(10):\n"
                              "    x = random.randint(-200, 200)\n    y = -40 - n * 16\n"
                              "    tree(x, y, 30 + n * 7)\n")))],
    """
## Timing

1. 10 minutes: steps 1 and 2. Make sure everyone sees that `back()` returns the turtle to where it started: it matters in step 3.
2. 15 minutes: step 3, the big idea. Act it out first: one student is the trunk and points to two "branches", who each point to two more, until the branches are too small.
3. 20 minutes: steps 4 to 7.
4. 10 minutes: steps 8 and 9 and the tests.

## Mistakes to look out for

1. No base case, or `if length > 10` the wrong way round: *RecursionError: maximum recursion depth exceeded*, or no tree at all.
2. Turns that do not cancel out, such as `left(30)`, `right(30)`, `left(30)`: the tree leans or curls round in a spiral.
3. `t.back(length)` missing: each branch starts from the tip of the one before and the tree turns into a tangle.
4. Calling `branch(length)` instead of `branch(length * 0.7)`: the branches never get shorter, so the base case is never reached.
5. An empty window after step 8: `turtle.update()` is missing.
6. Trees behind the sky in step 9: the sky and grass must be drawn before the trees, because whatever is drawn last is on top.

## Going further

Recursion comes back at A level, in sorting algorithms and searching trees of data. Fractals are everywhere in nature: ferns, broccoli, rivers seen from above and the tubes in our lungs all repeat the same shape at smaller sizes.
""",
    words=[("recursion", "When a function calls itself to do a smaller part of the same job."),
           ("base case", "The point where a recursive function stops calling itself."),
           ("fractal", "A shape made of smaller copies of itself, like a tree's branches."),
           ("tracer", "`turtle.tracer(0)` draws without showing each line, and `turtle.update()` shows the result.")],
    file="forest.py", icon="i-network")

# ---------------------------------------------------- day 9: pixel painter

PX1 = """import tkinter as tk

window = tk.Tk()
window.title("Pixel Painter")

canvas = tk.Canvas(window, width=320, height=320, bg="white", highlightthickness=0)
canvas.pack(padx=10, pady=10)

window.mainloop()"""

PX_ROW = """
for col in range(16):
    x = col * SIZE
    canvas.create_rectangle(x, 0, x + SIZE, SIZE, fill="white", outline="lightgrey")
"""

PX_GRID = """
for row in range(CELLS):
    for col in range(CELLS):
        x = col * SIZE
        y = row * SIZE
        canvas.create_rectangle(x, y, x + SIZE, y + SIZE, fill="white", outline="lightgrey")
"""

PX_PIXELS = """
pixels = []
for row in range(CELLS):
    squares = []
    for col in range(CELLS):
        x = col * SIZE
        y = row * SIZE
        square = canvas.create_rectangle(x, y, x + SIZE, y + SIZE, fill="white", outline="lightgrey")
        squares.append(square)
    pixels.append(squares)
"""

PX_CLICK = """
def click(event):
    col = event.x // SIZE
    row = event.y // SIZE
    canvas.itemconfig(pixels[row][col], fill=colour)
"""

PX_CLICK2 = """
def click(event):
    global colour
    col = event.x // SIZE
    row = event.y // SIZE
    if row < CELLS:
        canvas.itemconfig(pixels[row][col], fill=colour)
    elif event.y >= CELLS * SIZE + 20:
        colour = colours[event.x // 40]
        status.config(text="Painting in " + colour)
"""

PX_PALETTE = """
for i in range(len(colours)):
    x = i * 40
    y = CELLS * SIZE + 20
    canvas.create_rectangle(x, y, x + 40, y + 40, fill=colours[i], outline="grey")
"""

PX_TOOLS = """
def clear():
    for line in pixels:
        for square in line:
            canvas.itemconfig(square, fill="white")

def fill():
    for line in pixels:
        for square in line:
            canvas.itemconfig(square, fill=colour)
"""

PX_BUTTONS = """
tools = tk.Frame(window)
tools.pack(pady=10)
clear_button = tk.Button(tools, text="Clear", width=8, command=clear)
clear_button.pack(side="left", padx=5)
fill_button = tk.Button(tools, text="Fill", width=8, command=fill)
fill_button.pack(side="left", padx=5)
"""

PX_MIRROR = """
def switch_mirror():
    global mirror
    mirror = not mirror
    if mirror:
        mirror_button.config(text="Mirror: on")
    else:
        mirror_button.config(text="Mirror: off")
"""

PX2 = change(PX1, ("import tkinter as tk\n", "import tkinter as tk\n\nSIZE = 20\n"),
             ("canvas.pack(padx=10, pady=10)\n", "canvas.pack(padx=10, pady=10)\n" + PX_ROW))
PX3 = change(PX2, ("SIZE = 20\n", "SIZE = 20\nCELLS = 16\n"),
             ("width=320, height=320", "width=CELLS * SIZE, height=CELLS * SIZE"), (PX_ROW, PX_GRID))
PX4 = change(PX3, (PX_GRID, PX_PIXELS + '\ncanvas.itemconfig(pixels[3][5], fill="red")\n'))
PX5 = change(PX4, ("CELLS = 16\n", 'CELLS = 16\ncolour = "black"\n' + PX_CLICK),
             ('\ncanvas.itemconfig(pixels[3][5], fill="red")\n', '\ncanvas.bind("<Button-1>", click)\n'))
PX6 = change(PX5, ('colour = "black"\n', 'colours = ["black", "white", "red", "orange", "yellow", "limegreen", '
                                         '"dodgerblue", "purple"]\ncolour = "black"\n'),
             (PX_CLICK, PX_CLICK2), ("height=CELLS * SIZE,", "height=CELLS * SIZE + 60,"),
             ('\ncanvas.bind("<Button-1>", click)\n', PX_PALETTE + '\ncanvas.bind("<Button-1>", click)\n\n'
              'status = tk.Label(window, text="Painting in black", font=("Arial", 12))\nstatus.pack()\n'))
PX7 = change(PX6, ('status.config(text="Painting in " + colour)\n',
                   'status.config(text="Painting in " + colour)\n' + PX_TOOLS),
             ("status.pack()\n", "status.pack()\n" + PX_BUTTONS))
PX8 = change(PX7, ('colour = "black"\n', 'colour = "black"\nmirror = False\n'),
             ("        canvas.itemconfig(pixels[row][col], fill=colour)\n",
              "        canvas.itemconfig(pixels[row][col], fill=colour)\n        if mirror:\n"
              "            canvas.itemconfig(pixels[row][CELLS - 1 - col], fill=colour)\n"),
             ("            canvas.itemconfig(square, fill=colour)\n",
              "            canvas.itemconfig(square, fill=colour)\n" + PX_MIRROR),
             ('fill_button.pack(side="left", padx=5)\n',
              'fill_button.pack(side="left", padx=5)\nmirror_button = tk.Button(tools, text="Mirror: off", '
              'width=10, command=switch_mirror)\nmirror_button.pack(side="left", padx=5)\n'))


def paint(rows, left, top):
    """Clicks that paint a pattern: rows of text, with X for a square to click."""
    return [("click", (left + c) * 20 + 10, (top + r) * 20 + 10)
            for r, line in enumerate(rows) for c, ch in enumerate(line) if ch == "X"]


def pick(i):
    """A click on colour number i of the palette under the grid."""
    return ("click", i * 40 + 20, 360)


SMILE = ["..XX....XX..",
         "..XX....XX..",
         "............",
         "............",
         "X..........X",
         ".X........X.",
         "..XXXXXXXX.."]
HEART = ["..XX...XX..",
         ".XXXX.XXXX.",
         "XXXXXXXXXXX",
         "XXXXXXXXXXX",
         ".XXXXXXXXX.",
         "..XXXXXXX..",
         "...XXXXX...",
         "....XXX....",
         ".....X....."]
SUN = ["XXX", "XXX", "XXX"]
GRASS = ["X" * 16] * 3
WINGS = [".XXX...",
         "XXXXX..",
         "XXXXXX.",
         "XXXXXX.",
         ".XXXXX.",
         "..XXXX.",
         "..XXXX.",
         ".XXXXX.",
         "XXXXXX.",
         "XXXXX..",
         ".XXX..."]
SPOTS = [("click", 50, 110), ("click", 70, 110), ("click", 50, 210)]
BODY = [("click", 110, 30), ("click", 130, 50)] + [("click", 150, 20 * r + 10) for r in range(3, 12)]

DAY9 = Project(
    9, "pixel-painter", "Pixel Painter",
    "Build a paint program: a grid of squares to click, a colour palette, and a mirror for perfect patterns.",
    "50 to 60 minutes",
    ["Draw a grid on a tkinter canvas with a loop inside a loop",
     "Keep every square in a list of lists, to find it again later",
     "Work out which square was clicked with `//`",
     "Switch a setting on and off with `True` and `False`"],
    [RUN_HERE, "Day 5's project, for windows and buttons"],
    [
        Step("An empty canvas",
             "Save a new file as `pixels.py`. A **Canvas** is a space to draw on, here 320 pixels square. "
             "`highlightthickness=0` takes away the thin border Tk puts round it, so a click's position matches "
             "the drawing exactly.",
             code=PX1,
             caption="A window with a white canvas.",
             watch="Call your file `pixels.py`, never `tkinter.py`."),
        Step("A row of squares",
             "`create_rectangle(x1, y1, x2, y2)` draws a rectangle from one corner to the opposite one. On a "
             "canvas, x goes across from the left edge and y goes **down** from the top edge.\n\n"
             "`SIZE = 20` is the size of a square. The loop draws 16 squares across the top, each 20 pixels to "
             "the right of the last.",
             code=PX2,
             caption="One row of 16 squares along the top."),
        Step("A whole grid",
             "Put the loop inside another loop. The outer loop goes down the rows and the inner loop goes across "
             "each row, so 16 rows of 16 squares: 256 squares from five lines of code. `CELLS = 16` is how many "
             "squares go across and down.",
             code=PX3,
             caption="A grid of 256 squares.",
             tip="Names in capitals, like `SIZE` and `CELLS`, are a way of saying: this number never changes "
                 "while the program runs."),
        Step("Remember every square",
             "`create_rectangle` gives back a number for each square it draws, its **id**. Keep each row's ids "
             "in a list, `squares`, and all the rows in a list of lists, `pixels`, like the quiz on Day 6.\n\n"
             "Now `pixels[3][5]` is the square in row 3, column 5. Counting starts at 0, so that is the fourth row "
             "down and the sixth square along. The last line paints it red, to test that it works.",
             code=PX4,
             caption="One red square: row 3, column 5."),
        Step("Paint with a click",
             "Take the test line out and paint with the mouse. `canvas.bind(\"<Button-1>\", click)` calls "
             "`click` whenever the left mouse button is clicked on the canvas, and `event.x` and `event.y` say "
             "where.\n\n"
             "`//` divides and throws away the remainder. A click 75 pixels across is in column 75 // 20 = 3, "
             "because 75 ÷ 20 is 3 remainder 15.",
             code=PX5, actions=paint(SMILE, 2, 4),
             caption="Click squares to paint them black."),
        Step("A colour palette",
             "Make the canvas 60 pixels taller and draw a strip of colours under the grid, each 40 pixels wide. "
             "Now `click` checks where the click was. In the grid, it paints. On the strip, it picks the colour "
             "under the mouse: `event.x // 40` is that colour's place in the list. A label says which colour is "
             "in use.",
             code=PX6, actions=[pick(2)] + paint(HEART, 2, 3),
             caption="Red picked from the strip, and a red heart.",
             watch="`click` now changes `colour`, so it needs `global colour` at the top. Without it, Python "
                   "stops with *UnboundLocalError*."),
        Step("Clear and fill",
             "Add two tools in a **Frame**, a box that holds other widgets. Buttons packed into it with "
             "`side=\"left\"` sit side by side.\n\n"
             "Both tools loop through every square: `for line in pixels` takes each row in turn, and `for square "
             "in line` each square in it. Clear paints them all white, and Fill paints them all the colour in use.",
             code=PX7,
             actions=[pick(6), ("press", "Fill"), pick(4)] + paint(SUN, 11, 1) + [pick(5)] + paint(GRASS, 0, 13),
             caption="Fill with blue for the sky, then paint a sun and grass."),
        Step("Mirror mode",
             "`mirror` is `True` or `False`: on or off. The Mirror button flips it with `not`, which turns "
             "`True` into `False` and `False` into `True`, and changes the button's words to match.\n\n"
             "When mirror is on, `click` paints the matching square on the other side too: column `CELLS - 1 - "
             "col`. Column 0 mirrors column 15, and column 3 mirrors column 12.",
             code=PX8,
             actions=[("press", "Mirror: off"), pick(7)] + paint(WINGS, 0, 2) + [pick(4)] + SPOTS + [pick(0)]
             + BODY,
             caption="With the mirror on, paint half a butterfly and get both halves."),
    ],
    ["The grid has 16 rows of 16 squares, with 8 colours underneath.",
     "A click paints the square under the mouse, and only that square.",
     "Clicking a colour changes the label and the colour of the next squares you paint.",
     "Clear makes every square white, and Fill paints every square the colour in use.",
     "With the mirror on, the matching square on the other side is painted too."],
    [Challenge("Drag to paint",
               "In Thonny, make holding the mouse button down and moving paint a line of squares.",
               hint="`canvas.bind(\"<B1-Motion>\", click)` calls `click` as the mouse moves with the button held "
                    "down. A drag can go past the canvas's edges, so make `click` stop at once with `return` when "
                    "the square would be off the grid. **Run it here** only takes clicks, so try this one in "
                    "Thonny.",
               answer=change(PX8, ("    if row < CELLS:\n", "    if col < 0 or col >= CELLS or row < 0:\n        return\n"
                                                           "    if row < CELLS:\n"),
                             ('canvas.bind("<Button-1>", click)\n',
                              'canvas.bind("<Button-1>", click)\ncanvas.bind("<B1-Motion>", click)\n'))),
     Challenge("Surprise me",
               "Add a Surprise button that paints every square a random colour from the palette.",
               hint="It is the Fill tool with one change: `random.choice(colours)` instead of `colour`. Remember "
                    "`import random` at the top.",
               answer=change(PX8, ("import tkinter as tk\n", "import tkinter as tk\nimport random\n"),
                             ("\ndef switch_mirror():", "\ndef surprise():\n    for line in pixels:\n"
                                                        "        for square in line:\n"
                                                        "            canvas.itemconfig(square, "
                                                        "fill=random.choice(colours))\n\ndef switch_mirror():"),
                             ('mirror_button.pack(side="left", padx=5)\n',
                              'mirror_button.pack(side="left", padx=5)\nsurprise_button = tk.Button(tools, '
                              'text="Surprise", width=8, command=surprise)\n'
                              'surprise_button.pack(side="left", padx=5)\n'))),
     Challenge("Kaleidoscope",
               "Make the mirror paint four squares at once: left and right, and top and bottom too.",
               hint="The square that mirrors row `row` from top to bottom is row `CELLS - 1 - row`. Paint the "
                    "square in that row in both columns as well.",
               answer=change(PX8, ("            canvas.itemconfig(pixels[row][CELLS - 1 - col], fill=colour)\n",
                                   "            canvas.itemconfig(pixels[row][CELLS - 1 - col], fill=colour)\n"
                                   "            canvas.itemconfig(pixels[CELLS - 1 - row][col], fill=colour)\n"
                                   "            canvas.itemconfig(pixels[CELLS - 1 - row][CELLS - 1 - col], "
                                   "fill=colour)\n")))],
    """
## Timing

1. 10 minutes: steps 1 to 3. Draw the canvas's coordinates on the board: y goes down on a canvas, the opposite of the turtle.
2. 15 minutes: steps 4 and 5. Act out `//` with numbers: which column is a click 75 pixels across? And 119? And 120?
3. 20 minutes: steps 6 to 8.
4. 10 minutes: the tests, then a pixel art gallery: everyone walks round and looks.

## Mistakes to look out for

1. `pixels.append(squares)` indented too far, inside the inner loop: the grid looks right but clicks paint the wrong squares or stop with *IndexError*.
2. `event.x / SIZE` with one slash: *TypeError: list indices must be integers or slices, not float*.
3. No `global colour` in `click`: *UnboundLocalError* at the first click.
4. `for row in pixels` in `clear` and `fill` is fine, but students who also use `row` as a number in `click` get confused: that is why the tools say `line`.
5. **Run it here** paints on click only. Dragging works in Thonny once students try the first stretch challenge.

## Going further

Every picture on a screen is a grid of pixels, each with one colour, which is exactly what students have built. A good link to how images are stored as binary: 8 colours need 3 bits for each square, so this 16 by 16 picture needs 768 bits.
""",
    words=[("canvas", "A tkinter widget to draw shapes on. Its x goes across and its y goes down."),
           ("pixel", "One dot of a picture. A screen is a grid of millions of pixels."),
           ("integer division", "`//` divides and throws away the remainder: `75 // 20` is 3."),
           ("Boolean", "A value that is `True` or `False`, like a switch that is on or off.")],
    file="pixels.py", icon="i-grid")

# -------------------------------------------------- day 10: password power

PW1 = """import tkinter as tk

window = tk.Tk()
window.title("Password Power")
window.config(padx=20, pady=20)

title = tk.Label(window, text="How strong is your password?", font=("Arial", 14, "bold"))
title.pack()

box = tk.Entry(window, font=("Arial", 14), width=24)
box.pack(pady=10)

window.mainloop()"""

PW_CHECK2 = """
def check():
    password = box.get()
    result.config(text=str(len(password)) + " characters")
"""

PW_CHECK3 = """
def check():
    password = box.get()
    score = 0
    if len(password) >= 8:
        score = score + 1
    if len(password) >= 12:
        score = score + 1
    result.config(text="Score: " + str(score) + " out of 6")
"""

PW_KINDS = """    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False
    for char in password:
        if char.islower():
            has_lower = True
        elif char.isupper():
            has_upper = True
        elif char.isdigit():
            has_digit = True
        else:
            has_symbol = True
    if has_lower:
        score = score + 1
    if has_upper:
        score = score + 1
    if has_digit:
        score = score + 1
    if has_symbol:
        score = score + 1
"""

PW_WORD = """    if score <= 2:
        word = "Weak"
        colour = "firebrick"
    elif score <= 4:
        word = "OK"
        colour = "chocolate"
    else:
        word = "Strong"
        colour = "green"
    result.config(text=word + ": " + str(score) + " out of 6", fg=colour)
"""

PW2 = change(PW1, ("import tkinter as tk\n", "import tkinter as tk\n" + PW_CHECK2),
             ("box.pack(pady=10)\n", 'box.pack(pady=10)\n\ncheck_button = tk.Button(window, text="Check", '
                                     'font=("Arial", 12), command=check)\ncheck_button.pack()\n\n'
                                     'result = tk.Label(window, text="", font=("Arial", 16, "bold"))\n'
                                     "result.pack(pady=10)\n"))
PW3 = change(PW2, (PW_CHECK2, PW_CHECK3))
PW4 = change(PW3, ('    result.config(text="Score: "', PW_KINDS + '    result.config(text="Score: "'))
PW5 = change(PW4, ('    result.config(text="Score: " + str(score) + " out of 6")\n', PW_WORD))
PW6 = change(PW5, ("out of 6\", fg=colour)\n", "out of 6\", fg=colour)\n    canvas.coords(bar, 0, 0, score * 50, 20)\n"
                                               "    canvas.itemconfig(bar, fill=colour)\n"),
             ("result.pack(pady=10)\n", 'result.pack(pady=10)\n\ncanvas = tk.Canvas(window, width=300, height=20, '
                                        'bg="lightgrey", highlightthickness=0)\ncanvas.pack()\n'
                                        'bar = canvas.create_rectangle(0, 0, 0, 20, fill="firebrick", outline="")\n'))
PW7 = change(PW6, ("    score = 0\n", '    score = 0\n    tips = ""\n'),
             ("    if len(password) >= 12:\n        score = score + 1\n",
              '    if len(password) >= 12:\n        score = score + 1\n    else:\n'
              '        tips = tips + "Use at least 12 characters\\n"\n'),
             ("    if has_lower:\n        score = score + 1\n",
              '    if has_lower:\n        score = score + 1\n    else:\n        tips = tips + "Add a small letter\\n"\n'),
             ("    if has_upper:\n        score = score + 1\n",
              '    if has_upper:\n        score = score + 1\n    else:\n        tips = tips + "Add a capital letter\\n"\n'),
             ("    if has_digit:\n        score = score + 1\n",
              '    if has_digit:\n        score = score + 1\n    else:\n        tips = tips + "Add a number\\n"\n'),
             ("    if has_symbol:\n        score = score + 1\n",
              '    if has_symbol:\n        score = score + 1\n    else:\n'
              '        tips = tips + "Add a symbol, such as ! or #\\n"\n'),
             ("    canvas.itemconfig(bar, fill=colour)\n", "    canvas.itemconfig(bar, fill=colour)\n"
                                                         "    tips_label.config(text=tips)\n"),
             ('outline="")\n', 'outline="")\n\ntips_label = tk.Label(window, text="", font=("Arial", 12))\n'
                               "tips_label.pack(pady=10)\n"))
PW8 = change(PW7, ("import tkinter as tk\n", 'import tkinter as tk\n\ncommon = ["password", "123456", "12345678", '
                                             '"qwerty", "letmein", "football", "iloveyou", "welcome"]\n'),
             ("    if score <= 2:\n", '    if password.lower() in common:\n        score = 0\n'
                                    '        tips = "That is one of the most used passwords.\\nPick one nobody '
                                    'would guess."\n    if score <= 2:\n'))
PW9 = change(PW8, ("def check():", "def check(event=None):"),
             ('width=24)\nbox.pack(pady=10)\n', 'width=24, show="*")\nbox.pack(pady=10)\n'
                                                'box.bind("<Return>", check)\n'))


def typed(password):
    return [("type", 0, password), ("press", "Check")]


DAY10 = Project(
    10, "password-power", "Password Power",
    "Build a password checker that scores a password out of 6, draws a strength bar and gives tips.",
    "50 to 60 minutes",
    ["Read what someone typed with an **Entry** box",
     "Look at every character in a string with a `for` loop",
     "Use `True` and `False` to remember what you have found",
     "Build up a message, one tip at a time"],
    [RUN_HERE, "Day 5's project, for windows, labels and buttons"],
    [
        Step("A box to type in",
             "Save a new file as `password.py`. An **Entry** is a box to type one line in. "
             "`window.config(padx=20, pady=20)` leaves a margin round everything in the window.",
             code=PW1,
             caption="A title and an empty box to type in.",
             watch="Only ever test made up passwords. Never type your real password into a program, even one you "
                   "wrote yourself."),
        Step("Count the characters",
             "`box.get()` gives whatever is in the box, as a string. `len()` counts its characters. The Check "
             "button calls `check`, which shows the count on a label.",
             code=PW2, actions=typed("sunshine"),
             caption="sunshine has 8 characters."),
        Step("Points for length",
             "Longer passwords take much longer to guess. Start the score at 0, give a point for 8 characters or "
             "more, and another for 12 or more. A score out of 6 leaves four points for what is in the password.",
             code=PW3, actions=typed("sunshine"),
             caption="sunshine scores 1: it is 8 characters long, but not 12."),
        Step("Look at every character",
             "`for char in password` takes each character in turn. `islower()` is `True` for a small letter, "
             "`isupper()` for a capital and `isdigit()` for a number. Anything else is a symbol.\n\n"
             "The four variables start `False` and turn `True` when the loop finds that kind of character. Each "
             "kind found is worth a point.",
             code=PW4, actions=typed("Sunshine2026"),
             caption="Sunshine2026 scores 5: 12 characters, a small letter, a capital and a number."),
        Step("Weak, OK or Strong",
             "Turn the score into a word and a colour. `elif` means else if: it is only checked when the `if` "
             "above it was false. So 0 to 2 is Weak, 3 or 4 is OK, and 5 or 6 is Strong.",
             code=PW5,
             pics=[Window("cat123 is weak: too short, with only small letters and numbers.",
                          "The checker saying Weak, 2 out of 6, in red", actions=typed("cat123")),
                   Window("Sunshine2026 is strong.", "The checker saying Strong, 5 out of 6, in green",
                          actions=typed("Sunshine2026"))]),
        Step("A strength bar",
             "A bar shows the score at a glance. The canvas is 300 pixels wide, so each point is worth 50. "
             "`canvas.coords(bar, 0, 0, score * 50, 20)` moves the bar's corners to make it the right length, "
             "and `itemconfig` gives it the colour to match.",
             code=PW6, actions=typed("Purple!Tiger42"),
             caption="Purple!Tiger42 scores the full 6, so the bar goes all the way across."),
        Step("Tips to do better",
             "A good checker says how to do better. `tips` starts as an empty string, and each `else` adds a tip "
             "for something missing. `\\n` inside a string starts a new line.",
             code=PW7, actions=typed("tiger42"),
             caption="tiger42 is weak, and three tips say how to fix it."),
        Step("Spot the common ones",
             "Some passwords are so common that people trying to break in try them first. `password.lower()` is "
             "the password in small letters, so QWERTY and Qwerty count too. `in common` is `True` when it is in "
             "the list. Then the score is 0, whatever else is in it.",
             code=PW8, actions=typed("Qwerty"),
             caption="Qwerty is one of the most used passwords, so it scores 0."),
        Step("Hide it, and press Enter",
             "`show=\"*\"` shows a star for each character, so nobody can read the password over your shoulder. "
             "`box.bind(\"<Return>\", check)` calls `check` when Enter is pressed in the box.\n\n"
             "A function called by a key gets told about the key press, but one called by a button does not. "
             "`event=None` lets `check` work both ways.",
             code=PW9, actions=typed("Purple!Tiger42"),
             caption="Stars hide the password. Press Enter or click Check."),
    ],
    ["The box shows a star for each character typed.",
     "Check and the Enter key both give a score out of 6.",
     "The word, its colour and the bar all match the score.",
     "The tips list only what is missing, and a strong password gets none.",
     "Every password in the `common` list scores 0, whatever capitals it has."],
    [Challenge("Show and hide",
               "Add a Show button that shows the password, and changes to Hide to put the stars back.",
               hint="Keep `hidden = True` at the top, and flip it with `not`, like Pixel Painter's mirror. "
                    "`box.config(show=\"\")` shows the characters and `box.config(show=\"*\")` hides them.",
               answer=change(PW9, ("\ndef check(event=None):", "\nhidden = True\n\ndef show_hide():\n    global hidden\n"
                                                              "    hidden = not hidden\n    if hidden:\n"
                                                              '        box.config(show="*")\n'
                                                              '        show_button.config(text="Show")\n    else:\n'
                                                              '        box.config(show="")\n'
                                                              '        show_button.config(text="Hide")\n'
                                                              "\ndef check(event=None):"),
                             ('box.bind("<Return>", check)\n', 'box.bind("<Return>", check)\n\nshow_button = '
                                                               'tk.Button(window, text="Show", command=show_hide)\n'
                                                               "show_button.pack()\n"))),
     Challenge("Too easy to guess",
               "Take a point away when a password has 123, abc or qwerty anywhere inside it, with a tip saying "
               "why.",
               hint="`if \"123\" in password.lower():` is `True` when 123 is anywhere in the password. Loop "
                    "through the three with `for easy in [\"123\", \"abc\", \"qwerty\"]:`. Only take a point when "
                    "`score > 0`, so the score never goes below 0.",
               answer=change(PW9, ("    if password.lower() in common:\n",
                                   '    for easy in ["123", "abc", "qwerty"]:\n'
                                   "        if easy in password.lower() and score > 0:\n"
                                   "            score = score - 1\n"
                                   '            tips = tips + "Avoid " + easy + ", it is easy to guess\\n"\n'
                                   "    if password.lower() in common:\n"))),
     Challenge("Password maker",
               "Add a Make one button that makes a random password 14 characters long, shows it and checks it.",
               hint="`random.choice(letters)` picks one character from a string of letters, numbers and symbols. "
                    "Add 14 of them together in a loop. `box.delete(0, \"end\")` empties the box and "
                    "`box.insert(0, new)` puts the new password in.",
               answer=change(PW9, ("import tkinter as tk\n", "import tkinter as tk\nimport random\n"),
                             ("\nwindow = tk.Tk()", '\ndef make():\n    letters = "abcdefghjkmnpqrstuvwxyz'
                                                 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789!#?*"\n    new = ""\n'
                                                 "    for i in range(14):\n        new = new + "
                                                 "random.choice(letters)\n    box.config(show=\"\")\n"
                                                 '    box.delete(0, "end")\n    box.insert(0, new)\n    check()\n'
                                                 "\nwindow = tk.Tk()"),
                             ("check_button.pack()\n", 'check_button.pack()\nmake_button = tk.Button(window, '
                                                       'text="Make one", font=("Arial", 12), command=make)\n'
                                                       "make_button.pack(pady=5)\n")))],
    """
## Timing

1. 10 minutes: steps 1 and 2. Make the safety point at once: only made up passwords, ever.
2. 20 minutes: steps 3 to 5. Step 4 is the big idea: a loop over a string, and flags that start `False`.
3. 15 minutes: steps 6 to 8.
4. 10 minutes: step 9 and the tests. Students challenge each other to make up a password that scores 6 but is easy to remember, such as three random words with a number and a symbol.

## Mistakes to look out for

1. `password = box.get` without brackets: *TypeError: object of type 'method' has no len()*.
2. `if char.islower:` without brackets is always true, so every password seems to have a small letter.
3. The four `has_` variables set to `False` inside the `for` loop instead of before it: only the last character counts.
4. `elif score <= 4` above `if score <= 2`: the order of the tests matters, the first true one wins.
5. Pressing Enter does nothing: `box.bind("<Return>", check)` is missing, or `check` has no `event=None` and stops with *TypeError: check() takes 0 positional arguments but 1 was given*.

## Going further

This is a good way into cyber security at GCSE: brute force attacks, why length matters most (each extra character multiplies the number of guesses), and why services store passwords as hashes. Real checkers also look for dictionary words and names, which is the second stretch challenge's idea.
""",
    words=[("Entry", "A tkinter box to type one line of text in. `get()` reads what is in it."),
           ("string", "Text in a program, such as a password. A `for` loop can take its characters one by one."),
           ("flag", "A variable that starts `False` and turns `True` when something is found."),
           ("brute force", "Breaking a password by trying every possible one. Longer passwords take far longer.")],
    file="password.py", icon="i-lock")

# ---------------------------------------------------- day 11: maths racer

MR1 = """import tkinter as tk

window = tk.Tk()
window.title("Maths Racer")
window.config(padx=20, pady=20)

question = tk.Label(window, text="7 × 8 = ?", font=("Arial", 36, "bold"))
question.pack(pady=10)

box = tk.Entry(window, font=("Arial", 24), width=6, justify="center")
box.pack()

window.mainloop()"""

MR_NEW = """
answer = 0

def new_question():
    global answer
    a = random.randint(2, 12)
    b = random.randint(2, 12)
    answer = a * b
    question.config(text=str(a) + " × " + str(b) + " = ?")
"""

MR_CHECK = """
def check():
    guess = int(box.get())
    if guess == answer:
        feedback.config(text="Correct!", fg="green")
    else:
        feedback.config(text="No, the answer was " + str(answer), fg="firebrick")
    box.delete(0, "end")
    new_question()
"""

MR_TICK = """
def tick():
    global time_left, playing
    time_left = time_left - 1
    timer.config(text=str(time_left) + " seconds left")
    if time_left > 0:
        window.after(1000, tick)
    else:
        playing = False
        box.config(state="disabled")
        answer_button.config(state="disabled")
        feedback.config(text="Time's up! You scored " + str(score), fg="black")
"""

MR_START = """
def start():
    global score, time_left, playing
    score = 0
    time_left = 30
    playing = True
    score_label.config(text="Score: 0")
    timer.config(text="30 seconds left")
    feedback.config(text="Go!", fg="black")
    box.config(state="normal")
    box.delete(0, "end")
    box.focus_set()
    answer_button.config(state="normal")
    start_button.config(state="disabled")
    new_question()
    window.after(1000, tick)
"""

MR2 = change(MR1, ("import tkinter as tk\n", "import tkinter as tk\nimport random\n" + MR_NEW),
             ('text="7 × 8 = ?"', 'text=""'), ("\nwindow.mainloop()", "\nnew_question()\nwindow.mainloop()"))
MR3 = change(MR2, ('    question.config(text=str(a) + " × " + str(b) + " = ?")\n',
                   '    question.config(text=str(a) + " × " + str(b) + " = ?")\n' + MR_CHECK),
             ("box.pack()\n", 'box.pack()\n\nanswer_button = tk.Button(window, text="Answer", font=("Arial", 14), '
                              'command=check)\nanswer_button.pack(pady=10)\n\nfeedback = tk.Label(window, text="", '
                              'font=("Arial", 14))\nfeedback.pack()\n'))
MR4 = change(MR3, ("answer = 0\n", "answer = 0\nscore = 0\n"),
             ("def check():\n", "def check():\n    global score\n"),
             ('        feedback.config(text="Correct!"', '        score = score + 1\n        feedback.config(text="Correct!"'),
             ('    box.delete(0, "end")\n', '    score_label.config(text="Score: " + str(score))\n'
                                           '    box.delete(0, "end")\n'),
             ("\nquestion = tk.Label(", '\ninfo = tk.Frame(window)\ninfo.pack(fill="x")\nscore_label = tk.Label(info, '
                                      'text="Score: 0", font=("Arial", 12))\nscore_label.pack(side="left")\n'
                                      "\nquestion = tk.Label("))
MR5 = change(MR4, ("    guess = int(box.get())\n", '    try:\n        guess = int(box.get())\n    except ValueError:\n'
                                                   '        feedback.config(text="Type a number, such as 42", '
                                                   'fg="black")\n        return\n'))
MR6 = change(MR5, ("def check():", "def check(event=None):"),
             ("box.pack()\n", 'box.pack()\nbox.bind("<Return>", check)\n'))
MR7 = change(MR6, ("\nscore = 0\n", "\nscore = 0\ntime_left = 30\nplaying = True\n"),
             ("    global score\n", "    global score\n    if not playing:\n        return\n"),
             ("    new_question()\n", "    new_question()\n" + MR_TICK),
             ('score_label.pack(side="left")\n', 'score_label.pack(side="left")\ntimer = tk.Label(info, '
                                                 'text="30 seconds left", font=("Arial", 12))\n'
                                                 'timer.pack(side="right")\n'),
             ("\nnew_question()\nwindow.mainloop()", "\nnew_question()\nwindow.after(1000, tick)\nwindow.mainloop()"))
MR8 = change(MR7, ("playing = True\n", "playing = False\n"),
             ('        answer_button.config(state="disabled")\n        feedback',
              '        answer_button.config(state="disabled")\n        start_button.config(state="normal")\n'
              "        feedback"),
             ('fg="black")\n\nwindow = tk.Tk()', 'fg="black")\n' + MR_START + "\nwindow = tk.Tk()"),
             ('question = tk.Label(window, text=""', 'question = tk.Label(window, text="Press Start"'),
             ('justify="center")', 'justify="center", state="disabled")'),
             ("command=check)", 'command=check, state="disabled")'),
             ("feedback.pack()\n", 'feedback.pack()\n\nstart_button = tk.Button(window, text="Start", '
                                   'font=("Arial", 14), command=start)\nstart_button.pack(pady=10)\n'),
             ("\nnew_question()\nwindow.after(1000, tick)\nwindow.mainloop()", "\nwindow.mainloop()"))
MR9 = change(MR8, ("\nscore = 0\n", "\nscore = 0\nbest = 0\n"),
             ("    global time_left, playing\n", "    global time_left, playing, best\n"),
             ('        feedback.config(text="Time\'s up! You scored " + str(score), fg="black")\n',
              "        if score > best:\n            best = score\n"
              '            feedback.config(text="Time\'s up! A new best: " + str(score), fg="green")\n'
              "        else:\n"
              '            feedback.config(text="Time\'s up! You scored " + str(score), fg="black")\n'
              '        best_label.config(text="Best: " + str(best))\n'),
             ("start_button.pack(pady=10)\n", 'start_button.pack(pady=10)\n\nbest_label = tk.Label(window, '
                                              'text="Best: 0", font=("Arial", 12))\nbest_label.pack()\n'))


def right(g):
    """One right answer, typed and sent, as a player would."""
    return [("type", 0, str(g["answer"])), ("press", "Answer")]


def answers(n):
    return [("play", n, right, 0)]


WRONG = [("type", 0, "1"), ("press", "Answer")]

DAY11 = Project(
    11, "maths-racer", "Maths Racer",
    "Race the clock: answer as many times tables as you can in 30 seconds, and beat your best.",
    "50 to 60 minutes",
    ["Make random questions and check the answers",
     "Catch a mistake with `try` and `except`, so the program never crashes",
     "Count down with a timer, using `after()`",
     "Switch buttons and boxes off and on as a game starts and ends"],
    [RUN_HERE, "Day 5's project, for windows, buttons and `after()`"],
    [
        Step("A question and a box",
             "Save a new file as `racer.py`. A big label shows the question, and an Entry box takes the answer. "
             "`justify=\"center\"` puts what is typed in the middle of the box.",
             code=MR1,
             caption="One question and a box for the answer.",
             tip="The × sign is just text on a label. If you cannot type it, a letter x works too."),
        Step("Random questions",
             "`new_question` picks two random numbers from 2 to 12, keeps their product in `answer` and shows "
             "the question. `answer` is made outside the function, so the function needs `global answer` to "
             "change it.",
             code=MR2,
             caption="A random question. Run it again for another."),
        Step("Check the answer",
             "`int(box.get())` turns what was typed into a whole number, to compare with `answer`. The feedback "
             "label says whether it was right. Then `box.delete(0, \"end\")` empties the box, from the first "
             "character to the end, ready for the next question.",
             code=MR3, actions=answers(1),
             caption="A right answer, and the next question is ready."),
        Step("Keep score",
             "Add a score that goes up by 1 for each right answer. A **Frame** along the top holds the score "
             "label, ready for a timer beside it later. `fill=\"x\"` stretches the frame across the window.",
             code=MR4, actions=answers(3) + WRONG,
             caption="Three right and one wrong: the score is 3."),
        Step("Not a number?",
             "Type `seven` and click Answer: the program stops with *ValueError*, because `int()` cannot turn "
             "seven into a number. `try` runs the risky line, and if it goes wrong, the lines under `except "
             "ValueError` run instead. `return` leaves the function early, so the question stays the same.",
             code=MR5, actions=[("type", 0, "seven"), ("press", "Answer")],
             caption="seven is not digits, so the program asks again instead of crashing."),
        Step("Press Enter to answer",
             "Racers have no time for the mouse. `box.bind(\"<Return>\", check)` calls `check` when Enter is "
             "pressed in the box. `event=None` lets `check` be called by the button, which sends nothing, and "
             "by the key, which sends the key press.",
             code=MR6, actions=answers(2),
             caption="The same game, but now Enter answers too."),
        Step("Race the clock",
             "`window.after(1000, tick)` calls `tick` in 1000 milliseconds, one second. `tick` takes a second "
             "off and calls `after` again, until the time runs out. Then the game is over: `playing` becomes "
             "`False`, and the box and button are switched off.\n\n"
             "Enter still works in a switched off box, so `check` stops at once with `return` when the game is "
             "not playing.",
             code=MR7, actions=answers(4) + [("run", 31000)],
             caption="Time's up: four right in 30 seconds."),
        Step("A Start button",
             "Now the game waits for Start. The box and Answer button start switched off. `start` sets "
             "everything back to the beginning, switches them on, and starts the clock. `focus_set()` puts the "
             "cursor in the box, ready to type.\n\n"
             "Start is switched off while the game runs. Two clicks would start two timers, and the clock would "
             "run twice as fast.",
             code=MR8, actions=[("press", "Start")] + answers(3) + [("run", 5000)],
             caption="The game is under way: 25 seconds left."),
        Step("Beat your best",
             "`best` remembers the highest score since the program started. At the end of a game, a score higher "
             "than `best` becomes the new best, and the feedback says so.",
             code=MR9, actions=[("press", "Start")] + answers(6) + [("run", 31000)],
             caption="A new best score of 6. Start again and try to beat it."),
    ],
    ["Start begins a 30 second countdown, and Start is off until the game ends.",
     "A right answer adds 1 to the score, and a wrong one shows the right answer.",
     "Typing a word instead of a number gives a message, not a crash.",
     "Enter and the Answer button both work.",
     "At 0 seconds the box and Answer button switch off, and the best score updates."],
    [Challenge("One table at a time",
               "Practise just one times table, such as the 7 times table, in a random order.",
               hint="Keep `table = 7` at the top, and in `new_question` use `a = table` instead of a random number.",
               answer=change(MR9, ("answer = 0\n", "table = 7\nanswer = 0\n"),
                             ("    a = random.randint(2, 12)\n", "    a = table\n"))),
     Challenge("Time bonus",
               "Give 2 extra seconds for every right answer, so a fast racer can keep going for longer.",
               hint="In `check`, add `time_left` to the `global` line. When the answer is right, add 2 to "
                    "`time_left` and update the timer label.",
               answer=change(MR9, ("    global score\n", "    global score, time_left\n"),
                             ("        score = score + 1\n", "        score = score + 1\n        time_left = time_left + 2\n"
                                                           '        timer.config(text=str(time_left) + " seconds '
                                                           'left")\n'))),
     Challenge("Mixed sums",
               "Mix up the questions: some adding, some times and some dividing.",
               hint="`sign = random.choice([\"+\", \"×\", \"÷\"])` picks one, and an `if` for each sign works "
                    "out the answer and the question. To divide exactly, start from the answer: show `a * b` ÷ "
                    "`b`, and the answer is `a`.",
               answer=change(MR9, ("    answer = a * b\n    question.config(text=str(a) + \" × \" + str(b) + \" = ?\")\n",
                                   '    sign = random.choice(["+", "×", "÷"])\n    if sign == "+":\n'
                                   "        answer = a + b\n"
                                   '        question.config(text=str(a) + " + " + str(b) + " = ?")\n'
                                   '    elif sign == "×":\n        answer = a * b\n'
                                   '        question.config(text=str(a) + " × " + str(b) + " = ?")\n'
                                   "    else:\n        answer = a\n"
                                   '        question.config(text=str(a * b) + " ÷ " + str(b) + " = ?")\n')))],
    """
## Timing

1. 10 minutes: steps 1 and 2.
2. 15 minutes: steps 3 to 5. Let students crash the program on purpose in step 5 before they add `try`: the error message is the point.
3. 20 minutes: steps 6 to 8. Draw the timer on the board: `tick` runs, then waits a second, then runs again.
4. 10 minutes: step 9, then a class race: everyone plays three games and calls out their best.

## Mistakes to look out for

1. `int(box.get())` outside the `try`, or `except` misspelled: the program still crashes on a word.
2. `window.after(1000, tick())` with brackets: the clock jumps straight to 0, or Python stops with *RecursionError*.
3. Clicking Start twice in step 8 if the button is not switched off: two timers, and the clock runs at double speed.
4. `global time_left, playing` missing in `tick`: *UnboundLocalError* after one second.
5. In real tkinter, `box.delete` does nothing while the box is switched off. That is why `start` switches the box on before emptying it.

## Going further

`try` and `except` are how real programs cope with bad input, a big idea for robust programs at GCSE. Students can test their racer with normal, boundary and erroneous data: 56, 0 and seven.
""",
    words=[("random", "`random.randint(2, 12)` picks a whole number from 2 to 12, different each time."),
           ("exception", "An error while a program runs, such as `int(\"seven\")`. `try` and `except` catch it."),
           ("timer", "`window.after(1000, tick)` runs `tick` after 1000 milliseconds, one second."),
           ("disabled", "A widget that is switched off: it is greyed out and cannot be used.")],
    file="racer.py", icon="i-timer")

MORE = [DAY7, DAY8, DAY9, DAY10, DAY11]
