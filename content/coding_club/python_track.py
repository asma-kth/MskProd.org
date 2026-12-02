"""Coding Club, Python track: four turtle projects, then two with tkinter."""
from . import Step, Challenge, Project, Track, Thonny, Turtle, Window, python_adv

# --------------------------------------------------------------- setting up

SETUP = [
    Step("Open Thonny",
         "Thonny is a free Python editor made for learning. On a school computer, click **Start**, type "
         "**Thonny** and press **Enter**. At home, download it free from [thonny.org](https://thonny.org).\n\n"
         "The big white area at the top is the **editor**, where you write your program. The area underneath "
         "is the **Shell**, where Python shows anything your program prints.",
         pic=Thonny("Thonny: the editor at the top, the Shell underneath.",
                    "Thonny with an empty editor and an empty Shell", code="", file="untitled")),
    Step("Make a new file and save it",
         "Click **New**, then **Save**. Choose a folder you can find again, such as your Documents folder or "
         "your school drive, type a name for the file, such as `hello.py`, and click **Save**.",
         pics=[Thonny("Click New (1), then Save (2).", "Thonny with the New and Save buttons ringed",
                      code="", file="untitled", hi="new,save"),
               Thonny("Type the name of the file and click Save.", "The Save As box with hello.py typed in",
                      code="", file="hello.py", dialog="save", hi="name,save-ok")],
         watch="Never call a file `turtle.py` or `tkinter.py`. Python would load your file instead of its own "
               "turtle or tkinter, and nothing would work."),
    Step("Write a program and run it",
         "Type this line into the editor, exactly as it is. Then click the green **Run** button, or press **F5**. "
         "The Shell shows what the program prints.",
         code='print("Hello, Coding Club!")',
         pic=Thonny("Click Run: the Shell says Hello, Coding Club!", "Thonny running hello.py, with the Run "
                    "button ringed and Hello, Coding Club! in the Shell", code='print("Hello, Coding Club!")',
                    file="hello.py", shell=[">>> %Run hello.py", "Hello, Coding Club!"], hi="run"),
         tip="Thonny saves your file every time you press Run, so you never lose your work."),
    Step("No Thonny? Run it on this page",
         "Every turtle and tkinter program on these pages has a **Run it here** button, which runs it in your "
         "browser: handy at home, or to check what a step should do.\n\n"
         "IDLE, which comes with Python, works too. Open it from the Start menu, click **File** then **New File**, "
         "type your program, save it, and press **F5** to run it."),
]

# -------------------------------------------------------- day 1: shapes

D1 = [
    """import turtle

t = turtle.Turtle()
t.forward(100)

turtle.done()""",
    """import turtle

t = turtle.Turtle()
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)

turtle.done()""",
    """import turtle

t = turtle.Turtle()

for i in range(4):
    t.forward(100)
    t.left(90)

turtle.done()""",
    """import turtle

t = turtle.Turtle()
t.shape("turtle")
t.color("blue")
t.pensize(5)

for i in range(4):
    t.forward(100)
    t.left(90)

turtle.done()""",
    """import turtle

t = turtle.Turtle()
t.shape("turtle")
t.color("blue", "lightblue")
t.pensize(5)

t.begin_fill()
for i in range(4):
    t.forward(100)
    t.left(90)
t.end_fill()

turtle.done()""",
    """import turtle

t = turtle.Turtle()
t.shape("turtle")
t.pensize(5)

# a blue square on the left
t.penup()
t.goto(-250, -50)
t.pendown()
t.color("blue", "lightblue")
t.begin_fill()
for i in range(4):
    t.forward(100)
    t.left(90)
t.end_fill()

# a green triangle in the middle
t.penup()
t.goto(-75, -50)
t.pendown()
t.color("green", "lightgreen")
t.begin_fill()
for i in range(3):
    t.forward(100)
    t.left(120)
t.end_fill()

turtle.done()""",
    """import turtle

t = turtle.Turtle()
t.shape("turtle")
t.pensize(5)

# a blue square on the left
t.penup()
t.goto(-250, -50)
t.pendown()
t.color("blue", "lightblue")
t.begin_fill()
for i in range(4):
    t.forward(100)
    t.left(90)
t.end_fill()

# a green triangle in the middle
t.penup()
t.goto(-75, -50)
t.pendown()
t.color("green", "lightgreen")
t.begin_fill()
for i in range(3):
    t.forward(100)
    t.left(120)
t.end_fill()

# a gold star on the right
t.penup()
t.goto(100, 0)
t.pendown()
t.color("orange", "gold")
t.begin_fill()
for i in range(5):
    t.forward(150)
    t.right(144)
t.end_fill()

t.hideturtle()
turtle.done()""",
]

DAY1 = Project(
    1, "shape-shifter", "Shape Shifter",
    "Teach a turtle to draw a square, a triangle and a star, then fill them with colour.",
    "45 to 60 minutes",
    ["Give the turtle orders with `forward()`, `left()` and `right()`",
     "Repeat code with a `for` loop instead of typing it again",
     "Change the pen's colour and thickness, and fill shapes in",
     "Move the turtle to any spot with `goto()`"],
    ["A computer with Thonny or IDLE, or this page's **Run it here** button", "About 45 minutes"],
    "Python's turtle is a robot pen. You give it orders in code, such as *go forward 100 steps* or *turn left*, "
    "and it draws a line wherever it goes. Today you will teach it three shapes and finish with a gold star.",
    [
        Step("Start a new file",
             "Open Thonny. Click **New**, then **Save**, and call the file `shapes.py`.",
             pic=Thonny("Save the new file as shapes.py.", "The Save As box with shapes.py typed in",
                        code="", file="shapes.py", dialog="save", hi="name,save-ok"),
             watch="Not `turtle.py`! A file with that name stops the turtle working."),
        Step("Wake up the turtle",
             "Type these lines into the editor and click **Run**. A window opens with the turtle in the middle, "
             "facing right. `t.forward(100)` moves it 100 steps forward, and it draws a line as it goes.",
             code=D1[0],
             caption="The turtle draws a line 100 steps long, from the middle of the window to the right.",
             tip="`turtle.done()` keeps the window open at the end. Keep it as the last line of every turtle "
                 "program."),
        Step("Turn a corner",
             "To draw a square, the turtle goes forward, turns left 90 degrees (a quarter turn), and does the same "
             "again: four times in all. Add the new lines and run it.",
             code=D1[1],
             caption="Four sides and four quarter turns make a square."),
        Step("Let a loop do the work",
             "That was a lot of typing for one square. A `for` loop repeats the lines inside it, and `range(4)` "
             "means four times. Replace the eight lines of moves and turns with this loop.",
             code=D1[2],
             caption="The same square, drawn by a loop.",
             watch="The two lines inside the loop must be indented: press **Tab**, or type four spaces. Do not "
                   "forget the colon at the end of the `for` line."),
        Step("Change the pen",
             "Now give the turtle a new look. `shape(\"turtle\")` swaps the arrow for a turtle, `color(\"blue\")` "
             "changes the pen's colour and `pensize(5)` makes the line thicker.",
             code=D1[3],
             caption="A thick blue square, drawn by a turtle.",
             tip="Python uses the American spelling: `color`, not `colour`."),
        Step("Fill it with colour",
             "`color` can take two colours: the first is for the pen, the second fills the shape. Put "
             "`begin_fill()` before the loop and `end_fill()` after it, and the square is filled in when it is "
             "finished.",
             code=D1[4],
             caption="A light blue square with a blue edge."),
        Step("Move without drawing",
             "To draw somewhere else, lift the pen with `penup()`, `goto` the new spot, then put the pen down "
             "again with `pendown()`. The middle of the window is `goto(0, 0)`: a negative x is to the left of it, "
             "and a negative y is below it.\n\n"
             "Move the square over to the left, then add a green triangle: three sides, turning 120 degrees each "
             "time. Lines starting with `#` are comments, notes for people that Python skips.",
             code=D1[5],
             caption="The square has moved left, and a green triangle sits beside it."),
        Step("Finish with a star",
             "A star is five lines, turning 144 degrees each time. Draw it on the right, then hide the turtle so "
             "it does not sit on your drawing.",
             code=D1[6],
             caption="Three filled shapes: a square, a triangle and a star.",
             tip="On some computers the middle of the star stays white. That is how Python fills a shape whose "
                 "lines cross over each other."),
    ],
    ["The window opens and stays open until you close it.",
     "There is a blue square, a green triangle and a gold star.",
     "Every shape is filled with colour.",
     "No lines join the shapes to each other.",
     "The turtle is hidden at the end."],
    [Challenge("Shape collector",
               "Draw a purple hexagon, which has six sides. How far must the turtle turn at each corner?",
               hint="The turns of any shape add up to 360 degrees. Six sides means 360 ÷ 6 = 60 degrees a turn.",
               answer="""import turtle

t = turtle.Turtle()
t.color("purple", "plum")
t.begin_fill()
for i in range(6):
    t.forward(80)
    t.left(60)
t.end_fill()

turtle.done()"""),
     Challenge("Shape factory",
               "Ask the user how many sides they want, then draw that shape. Try 3, 5, 8 and 20 sides.",
               hint="`sides = int(input(\"How many sides? \"))` asks a question and turns the answer into a whole "
                    "number. Use `range(sides)`, and turn `360 / sides` each time.",
               answer="""import turtle

sides = int(input("How many sides? "))

t = turtle.Turtle()
for i in range(sides):
    t.forward(80)
    t.left(360 / sides)

turtle.done()""", inputs=("8",)),
     Challenge("Star field",
               "Fill the window with ten stars of different colours, each in a random place.",
               hint="Put the star's code inside another loop that runs ten times. `import random` at the top, then "
                    "`random.randint(-250, 250)` picks a whole number between those two, and "
                    "`random.choice(colours)` picks an item from a list.",
               answer="""import turtle
import random

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
colours = ["red", "gold", "orange", "purple", "blue"]

for n in range(10):
    t.penup()
    t.goto(random.randint(-250, 250), random.randint(-200, 200))
    t.pendown()
    t.color(random.choice(colours))
    t.begin_fill()
    for i in range(5):
        t.forward(40)
        t.right(144)
    t.end_fill()

turtle.done()""")],
    """
## Timing

1. 5 minutes: open Thonny and save `shapes.py`.
2. 25 minutes: steps 2 to 6.
3. 15 minutes: steps 7 and 8, then the tests.
4. Any time left: the stretch challenges.

## Mistakes to look out for

1. A file saved as `turtle.py`. Python imports the student's own file instead of the turtle module and stops with *AttributeError: partially initialized module 'turtle' has no attribute 'Turtle'*. Rename the file, and delete any `turtle.py` left in the same folder.
2. `colour` for `color`: *AttributeError: 'Turtle' object has no attribute 'colour'*.
3. No colon after `for i in range(4)`, or the lines under it not indented: a *SyntaxError* or an *IndentationError*.
4. `begin_fill()` with no `end_fill()`: the shape is drawn but never filled.
5. A window that closes at once, or stops responding: check that `turtle.done()` is the last line.

## Going further

The turn at each corner of a regular shape is 360 ÷ the number of sides, which links well to angles in maths. The star turns 144 degrees because the turtle goes round twice while drawing it: 720 ÷ 5 = 144.
""",
    words=[("turtle", "A pen you move with code. It draws a line wherever it goes."),
           ("loop", "Code that repeats. `for i in range(4):` runs the lines under it four times."),
           ("indent", "The spaces at the start of a line. Indented lines belong to the loop above them."),
           ("coordinates", "Two numbers for a place: x across, y up. The middle of the window is (0, 0).")],
    file="shapes.py", icon="i-palette")

# -------------------------------------------------------- day 2: spirals

D2 = [
    """import turtle

t = turtle.Turtle()
t.speed(0)

for i in range(100):
    t.forward(i * 2)
    t.left(90)

turtle.done()""",
    """import turtle

t = turtle.Turtle()
t.speed(0)

for i in range(100):
    t.forward(i * 2)
    t.left(91)

turtle.done()""",
    """import turtle

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
colours = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(100):
    t.color(colours[i % 6])
    t.forward(i * 2)
    t.left(91)

turtle.done()""",
    """import turtle

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
colours = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(120):
    t.color(colours[i % 6])
    t.forward(i * 2)
    t.left(59)

turtle.done()""",
    """import turtle

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
colours = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(120):
    t.color(colours[i % 6])
    t.pensize(i / 30 + 1)
    t.forward(i * 2)
    t.left(59)

turtle.done()""",
    """import turtle

turtle.bgcolor("black")
turtle.title("Spiral Party")
t = turtle.Turtle()
t.speed(0)
colours = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(120):
    t.color(colours[i % 6])
    t.pensize(i / 30 + 1)
    t.forward(i * 2)
    t.left(59)

t.hideturtle()
t.penup()
t.goto(0, 260)
t.color("white")
t.write("Spiral Party!", align="center", font=("Arial", 28, "bold"))

turtle.done()""",
]

DAY2 = Project(
    2, "spiral-party", "Spiral Party",
    "Make the turtle spin rainbow spirals that grow and twist across a black sky.",
    "45 to 60 minutes",
    ["Use the loop counter `i` to make each line longer than the last",
     "Store colours in a list and pick them in turn",
     "Change the speed, the background and the title of the window",
     "Write words in the turtle's window"],
    ["A computer with Thonny or IDLE, or this page's **Run it here** button",
     "Day 1's project helps, but you can start here"],
    "Yesterday every line was the same length. Today each line will be a little longer than the one before, so "
    "the turtle spirals outwards. Tiny changes to one number make wild new patterns, so keep experimenting.",
    [
        Step("Start a new file",
             "Open Thonny, click **New** and save the file as `spirals.py`.",
             pic=Thonny("Save the new file as spirals.py.", "The Save As box with spirals.py typed in",
                        code="", file="spirals.py", dialog="save", hi="name,save-ok")),
        Step("A square spiral",
             "In `for i in range(100)`, the variable `i` counts 0, 1, 2 and so on up to 99, one number each time "
             "round the loop. So `forward(i * 2)` makes every line 2 steps longer than the one before.\n\n"
             "`speed(0)` is the turtle's fastest speed, so you do not have to wait.",
             code=D2[0],
             caption="Each line is a little longer, so the square turns into a spiral."),
        Step("Give it a twist",
             "Change the turn from 90 degrees to 91. One degree more makes every corner miss the last one slightly, "
             "and the spiral twists.",
             code=D2[1],
             caption="91 degree turns: the square spiral twists round."),
        Step("Turn on the party lights",
             "Make the background black with `turtle.bgcolor(\"black\")`, and keep six colours in a **list**. "
             "`i % 6` is the remainder when `i` is divided by 6, which goes 0, 1, 2, 3, 4, 5, 0, 1, 2... so "
             "`colours[i % 6]` picks the colours in turn, again and again.",
             code=D2[2],
             caption="Each line takes the next colour from the list."),
        Step("Make it a hexagon",
             "A hexagon turns 60 degrees at each corner, so 59 makes a twisting hexagon. Change the turn to 59 "
             "and the loop to 120 times. With six colours and six sides, each colour lines up on its own side.",
             code=D2[3],
             caption="Six colours, six sides: a rainbow hexagon spiral."),
        Step("Thicker and thicker",
             "`pensize` can change inside the loop too. `i / 30 + 1` starts at 1 and grows to 5 by the end, so the "
             "lines get thicker as the spiral grows.",
             code=D2[4],
             caption="The outer lines are thicker than the inner ones."),
        Step("Sign your work",
             "Give the window a title, hide the turtle, then lift the pen, go to the top of the window and "
             "`write` a message. `align=\"center\"` puts the middle of the words at the turtle, and `font` sets "
             "the font, the size and the style.",
             code=D2[5],
             caption="The finished Spiral Party, with its title."),
    ],
    ["The spiral has six colours, which repeat in the same order.",
     "The lines get longer and thicker as the spiral grows.",
     "The background is black and the window's title is Spiral Party.",
     "The words Spiral Party! are at the top, in white.",
     "The turtle is hidden at the end."],
    [Challenge("Angle explorer",
               "Change 59 to other angles: try 89, 121, 144 and 175. Which makes your favourite pattern?",
               hint="Angles just under 360 ÷ sides make that shape twist: 89 for squares, 119 for triangles, "
                    "71 for pentagons."),
     Challenge("Circle flower",
               "Draw 36 circles, turning 10 degrees after each one, to make a flower.",
               hint="`t.circle(100)` draws a circle 100 steps across from the middle. 36 turns of 10 degrees "
                    "make a full turn.",
               answer="""import turtle

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
colours = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(36):
    t.color(colours[i % 6])
    t.circle(100)
    t.left(10)

turtle.done()"""),
     Challenge("Your choice",
               "Ask the user for the angle, then draw their spiral.",
               hint="`angle = int(input(\"Pick an angle: \"))` gets a whole number. Then use `t.left(angle)`.",
               answer="""import turtle

angle = int(input("Pick an angle between 45 and 150: "))

turtle.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
colours = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(120):
    t.color(colours[i % 6])
    t.forward(i * 2)
    t.left(angle)

turtle.done()""", inputs=("121",))],
    """
## Timing

1. 5 minutes: a new file, and the square spiral.
2. 25 minutes: steps 3 to 6.
3. 10 minutes: step 7 and the tests.
4. The rest: the angle explorer is a good whole class finish. Ask students to share their best angle.

## Mistakes to look out for

1. `colours[i % 6]` with a list of five colours: one colour is missed out, and with more than six the code crashes with *IndexError: list index out of range*. The 6 must match the number of colours in the list.
2. `turtle.bgcolor` written as `t.bgcolor`: *AttributeError*. The background belongs to the screen, not the turtle.
3. Writing the message before hiding the turtle leaves it sitting on the words: hide it first.

## Going further

`%` (modulo) is worth a minute at the board: 7 % 6 is 1, 12 % 6 is 0. It is the same idea as a clock going round, and it appears again in the micro:bit and web tracks.
""",
    words=[("variable", "A name that stores a value. In the loop, `i` stores the number of the line."),
           ("list", "Many values in one variable: `[\"red\", \"orange\"]`. The first item is number 0."),
           ("remainder", "What is left over after dividing. `i % 6` is the remainder of `i` divided by 6."),
           ("speed", "How fast the turtle moves: 1 is slowest, 10 is fast and 0 is fastest of all.")],
    file="spirals.py", icon="i-repeat")

# -------------------------------------------------------- day 3: a town

D3_HEAD = """import turtle

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("skyblue")
"""

RECT = """
def rectangle(width, height, colour):
    t.color("black", colour)
    t.begin_fill()
    for i in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()
"""

MOVE = """
def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()
"""

TRI = """
def triangle(size, colour):
    t.color("black", colour)
    t.begin_fill()
    for i in range(3):
        t.forward(size)
        t.left(120)
    t.end_fill()
"""

HOUSE = """
def house(x, y, colour):
    move(x, y)
    rectangle(100, 80, colour)
    move(x, y + 80)
    triangle(100, "brown")
    move(x + 40, y)
    rectangle(20, 40, "saddlebrown")
"""

TREE = """
def tree(x, y):
    move(x, y)
    rectangle(16, 40, "saddlebrown")
    move(x + 8, y + 40)
    t.color("darkgreen")
    t.begin_fill()
    t.circle(30)
    t.end_fill()
"""

SUN = """
def sun(x, y):
    move(x, y)
    t.color("orange", "yellow")
    t.begin_fill()
    t.circle(40)
    t.end_fill()
"""

D3 = [
    D3_HEAD + "\nturtle.done()",
    D3_HEAD + RECT + """
rectangle(100, 80, "tomato")

turtle.done()""",
    D3_HEAD + RECT + MOVE + """
move(-400, -150)
rectangle(800, 100, "green")

turtle.done()""",
    D3_HEAD + RECT + MOVE + TRI + """
move(-400, -150)
rectangle(800, 100, "green")

move(-250, -50)
rectangle(100, 80, "tomato")
move(-250, 30)
triangle(100, "brown")

turtle.done()""",
    D3_HEAD + RECT + MOVE + TRI + HOUSE + """
move(-400, -150)
rectangle(800, 100, "green")

house(-250, -50, "tomato")

turtle.done()""",
    D3_HEAD + RECT + MOVE + TRI + HOUSE + """
move(-400, -150)
rectangle(800, 100, "green")

house(-250, -50, "tomato")
house(-100, -50, "gold")
house(150, -50, "violet")

turtle.done()""",
    D3_HEAD + RECT + MOVE + TRI + HOUSE + TREE + """
move(-400, -150)
rectangle(800, 100, "green")

house(-250, -50, "tomato")
house(-100, -50, "gold")
house(150, -50, "violet")
tree(50, -50)
tree(300, -50)

turtle.done()""",
    D3_HEAD + RECT + MOVE + TRI + HOUSE + TREE + SUN + """
move(-400, -150)
rectangle(800, 100, "green")

house(-250, -50, "tomato")
house(-100, -50, "gold")
house(150, -50, "violet")
tree(50, -50)
tree(300, -50)
sun(250, 150)

t.hideturtle()
turtle.done()""",
]

DAY3 = Project(
    3, "build-a-town", "Build a Town",
    "Write your own turtle commands, called functions, and use them to build a street of houses.",
    "50 to 60 minutes",
    ["Make your own commands with `def`", "Give a function **parameters**, so it can draw different things",
     "Use functions inside other functions", "Plan a picture with x and y coordinates"],
    ["A computer with Thonny or IDLE, or this page's **Run it here** button",
     "Day 1's project, for `goto` and filling shapes"],
    "Drawing a house takes a lot of code. Drawing ten houses would take ten times as much. A **function** is a "
    "command you make yourself: write the code once, give it a name, and use the name whenever you need it. "
    "Today you will make a `rectangle`, a `triangle`, a `house`, a `tree` and a `sun`, then build a town with "
    "them.",
    [
        Step("Start a new file with a sky",
             "Click **New**, save the file as `town.py`, and type this. `speed(0)` makes the turtle draw at full "
             "speed, and the background is the colour of the sky.",
             code=D3[0],
             caption="An empty blue sky, with the turtle in the middle."),
        Step("Make a rectangle command",
             "`def` defines a new function called `rectangle`. The names in brackets are its **parameters**: the "
             "width, the height and the colour, which are different every time you use it. The code indented "
             "under `def` is what the function does. It only runs when you **call** the function, as the last new "
             "line does.",
             code=D3[1],
             caption="rectangle(100, 80, \"tomato\") draws a red rectangle 100 wide and 80 high.",
             watch="The function must come before the line that calls it. Python reads from the top down."),
        Step("Lay the ground",
             "Moving without drawing takes three lines, so make that a function too: `move(x, y)`. Then use both "
             "functions to lay a wide green strip of ground at the bottom. Delete the red rectangle line.",
             code=D3[2],
             caption="A strip of green ground across the bottom of the sky."),
        Step("Add a roof",
             "Add a `triangle` function, then draw the walls of a house standing on the ground, and a brown roof "
             "on top of the walls. The ground's top edge is at y = 50 below the middle, so the walls start at "
             "`move(-250, -50)`.",
             code=D3[3],
             caption="Walls and a roof: one house."),
        Step("A house command",
             "Now wrap the walls, the roof and a door into one function called `house`. Its parameters say where "
             "the house goes and what colour its walls are. `y + 80` is 80 above the bottom of the walls, the top "
             "of the walls, where the roof goes. Replace the four lines that drew the house with one call to "
             "`house`.",
             code=D3[4],
             caption="One call to house() draws the walls, the roof and the door."),
        Step("Build a street",
             "This is where functions pay off: two more houses take two more lines.",
             code=D3[5],
             caption="Three houses, each a different colour."),
        Step("Plant some trees",
             "A tree is a brown trunk with a green circle on top. `circle(30)` draws a circle with the turtle on "
             "its bottom edge, so it sits on top of the trunk.",
             code=D3[6],
             caption="Two trees between the houses."),
        Step("Here comes the sun",
             "Add a `sun` function and put the sun in the sky. Hide the turtle at the end.",
             code=D3[7],
             caption="The finished town: three houses, two trees and the sun."),
    ],
    ["Three houses stand on the ground, each with a roof and a door.",
     "The walls of each house are a different colour.",
     "Two trees stand on the ground between the houses.",
     "The sun is in the top right of the sky.",
     "No stray lines join the pieces together."],
    [Challenge("Windows",
               "Add two windows to the `house` function, so every house gets them at once.",
               hint="Inside `house`, `move` to a spot inside the walls and draw a small `rectangle(20, 20, "
                    "\"lightyellow\")`. Try `move(x + 10, y + 45)` and `move(x + 70, y + 45)`."),
     Challenge("A long street",
               "Use a loop to draw a street of six houses, each a different colour.",
               hint="Make a list of six colours. Then `for i in range(6):` and "
                    "`house(-380 + i * 130, -50, colours[i])` spaces the houses 130 steps apart.",
               answer=D3_HEAD + RECT + MOVE + TRI + HOUSE + """
move(-400, -150)
rectangle(800, 100, "green")

colours = ["tomato", "gold", "violet", "orange", "pink", "lightgreen"]
for i in range(6):
    house(-380 + i * 130, -50, colours[i])

t.hideturtle()
turtle.done()"""),
     Challenge("Clouds",
               "Write a `cloud(x, y)` function from three white circles side by side, and put clouds in the sky.",
               hint="Draw three filled white circles, each one 30 steps to the right of the last: "
                    "`move(x, y)`, `move(x + 30, y)` and `move(x + 60, y)`.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Spend time on the idea of parameters: the same function, different values.
2. 25 minutes: steps 3 to 6.
3. 15 minutes: steps 7 and 8, then the tests.

## Mistakes to look out for

1. Calling a function before its `def`: *NameError: name 'house' is not defined*. Functions go at the top.
2. Forgetting the brackets on a call: `house` on its own does nothing at all.
3. The wrong number of values in a call: *TypeError: house() missing 1 required positional argument: 'colour'*.
4. Code indented under `def` by mistake, such as the calls at the bottom: then nothing is drawn, because the calls are now inside a function that is never called.

## Going further

This is decomposition in action: a town is broken into houses, a house into rectangles and triangles. Ask students to sketch their town on squared paper first, with coordinates, before they code it.
""",
    words=[("function", "A command you make yourself, with `def`. Write it once, use it many times."),
           ("parameter", "A name in a function's brackets that takes a different value each time it is used."),
           ("call", "Using a function: `house(-250, -50, \"tomato\")`."),
           ("decomposition", "Breaking a big problem into smaller ones: a town into houses, a house into shapes.")],
    file="town.py", icon="i-grid")

# -------------------------------------------------------- day 4: a race

RACE_HEAD = """import turtle
import random

turtle.bgcolor("lightgreen")
turtle.title("Turtle Race")
"""

FINISH = """
# the finish line
judge = turtle.Turtle()
judge.hideturtle()
judge.speed(0)
judge.penup()
judge.goto(200, 150)
judge.right(90)
judge.pendown()
judge.pensize(4)
judge.forward(300)
"""

ONE = """
red = turtle.Turtle()
red.shape("turtle")
red.color("red")
red.penup()
red.goto(-250, 100)
red.pendown()
"""

FOUR = """
colours = ["red", "blue", "orange", "purple"]
racers = []

for i in range(4):
    racer = turtle.Turtle()
    racer.shape("turtle")
    racer.color(colours[i])
    racer.penup()
    racer.goto(-250, 100 - i * 60)
    racer.pendown()
    racers.append(racer)
"""

MOVE_ONCE = """
for racer in racers:
    racer.forward(random.randint(1, 10))
"""

LOOP = """
winner = None
while winner is None:
    for racer in racers:
        racer.forward(random.randint(1, 10))
        if racer.xcor() >= 200:
            winner = racer
            break
"""

ANNOUNCE = """
colour = winner.pencolor()
judge.penup()
judge.goto(0, 170)
judge.write("The " + colour + " turtle wins!", align="center", font=("Arial", 20, "bold"))
"""

D4 = [
    RACE_HEAD + "\nturtle.done()",
    RACE_HEAD + FINISH + "\nturtle.done()",
    RACE_HEAD + FINISH + ONE + "\nturtle.done()",
    RACE_HEAD + FINISH + FOUR + "\nturtle.done()",
    RACE_HEAD + FINISH + FOUR + MOVE_ONCE + "\nturtle.done()",
    RACE_HEAD + FINISH + FOUR + LOOP + "\nturtle.done()",
    RACE_HEAD + FINISH + FOUR + LOOP + ANNOUNCE + "\nturtle.done()",
    RACE_HEAD + FINISH + FOUR + """
guess = input("Which colour will win? red, blue, orange or purple: ")
""" + LOOP + ANNOUNCE + """
if guess == colour:
    print("You guessed right!")
else:
    print("Better luck next time.")

turtle.done()""",
]

DAY4 = Project(
    4, "turtle-race", "Turtle Race",
    "Line up four racing turtles, let random numbers decide who wins, and guess the winner first.",
    "50 to 60 minutes",
    ["Make several turtles and keep them in a list", "Use random numbers so every race is different",
     "Repeat with a `while` loop until something happens", "Make a decision with `if` and `else`"],
    ["A computer with Thonny or IDLE, or this page's **Run it here** button"],
    "Four turtles, one finish line, and nobody knows who will win, not even you. Each turtle moves forward a "
    "random number of steps at a time, so every race is different. Before the race starts, you will guess the "
    "winner.",
    [
        Step("Start a new file",
             "Click **New** and save the file as `race.py`. `import random` gives you Python's random numbers, "
             "which you will need later.",
             code=D4[0],
             caption="A green field with an arrow in the middle: the turtle every program starts with."),
        Step("Draw the finish line",
             "A turtle called `judge` draws the finish line, then hides. It goes to the top of the line, turns "
             "right to face down the window, and draws a thick line 300 steps long.",
             code=D4[1],
             caption="A black finish line on the right."),
        Step("Your first racer",
             "Make a red turtle and walk it, without drawing, to the start on the left.",
             code=D4[2],
             caption="A red turtle waits at the start."),
        Step("Four racers",
             "Four turtles could take four copies of that code. A loop is shorter. Each time round, it makes a "
             "turtle, gives it the next colour, puts it 60 steps lower than the last, and adds it to the list "
             "`racers` with `append`. Replace the red turtle's lines with the loop.",
             code=D4[3],
             caption="Four turtles on their marks, one above the other."),
        Step("They're off!",
             "`random.randint(1, 10)` picks a whole number from 1 to 10. Loop through the list and move each "
             "racer forward that many steps. Run it a few times: the turtles only move once, but never quite the "
             "same.",
             code=D4[4],
             caption="One hop each, all slightly different."),
        Step("Race to the finish",
             "A `while` loop repeats for as long as its condition is true. `winner` starts as `None`, which means "
             "nobody yet. Every turtle hops, and as soon as one reaches x = 200, the finish line, it becomes the "
             "winner. `break` stops the `for` loop there, and because `winner` is no longer `None`, the `while` "
             "loop ends too. Replace the one hop loop with this.",
             code=D4[5],
             caption="The race runs until one turtle crosses the line."),
        Step("Announce the winner",
             "`pencolor()` tells you the winner's colour. The judge writes it above the race.",
             code=D4[6],
             caption="The judge names the winner at the top."),
        Step("Place your bet",
             "Before the race, ask the player to guess. `input` waits for them to type in the Shell. After the "
             "race, `if` checks whether the guess was right, and `else` covers every other case.",
             code=D4[7],
             inputs=("red",),
             pics=[Thonny("Type your guess in the Shell and press Enter.", "Thonny's Shell asking which colour "
                          "will win, with red typed as the answer", file="race.py",
                          shell=[">>> %Run race.py", "Which colour will win? red, blue, orange or purple: red",
                                 "You guessed right!"], hi="shell"),
                   Turtle("Then the race runs, and this time red won. Every race is different!",
                          "The race after the guess, won by the red turtle", inputs=("red",))],
             watch="Type the colour exactly as it is written, all in small letters: `Blue` is not the same as "
                   "`blue`."),
    ],
    ["Four turtles line up at the start, one above the other, in four colours.",
     "The race is different every time you run it.",
     "The race stops as soon as one turtle reaches the finish line.",
     "The winner's colour is written at the top.",
     "The Shell says whether your guess was right."],
    [Challenge("Five racers",
               "Add a green turtle to the race.",
               hint="Add `\"green\"` to the list, loop `range(5)`, and space the turtles 50 steps apart instead of 60 "
                    "so they fit."),
     Challenge("Victory spin",
               "Make the winner grow bigger and spin round to celebrate.",
               hint="`winner.shapesize(3)` makes it three times bigger. A loop with `winner.right(10)` 36 times "
                    "spins it all the way round."),
     Challenge("Best of three",
               "Run three races, put the turtles back at the start each time, and count each colour's wins.",
               hint="Put the race in a `for race in range(3):` loop. Before each race, `penup()`, "
                    "`goto(-250, 100 - i * 60)` and `pendown()` each racer. Keep the wins in a list of four "
                    "numbers, or a dictionary.",
               answer=RACE_HEAD + FINISH + FOUR + """
wins = [0, 0, 0, 0]

for race in range(3):
    for i in range(4):
        racers[i].penup()
        racers[i].goto(-250, 100 - i * 60)
        racers[i].pendown()
    winner = None
    while winner is None:
        for racer in racers:
            racer.forward(random.randint(1, 10))
            if racer.xcor() >= 200:
                winner = racer
                break
    wins[racers.index(winner)] += 1

for i in range(4):
    print(colours[i], "won", wins[i], "races")

turtle.done()""")],
    """
## Timing

1. 10 minutes: steps 1 to 3.
2. 20 minutes: steps 4 to 6. The `while` loop is the big idea of the day; talk it through before they type it.
3. 15 minutes: steps 7 and 8, then the tests. Run a class race at the end: everyone guesses, then one student runs it on the board.

## Mistakes to look out for

1. `random.randint(1, 10)` without `import random`: *NameError: name 'random' is not defined*.
2. `if racer.xcor() >= 200` with the wrong indent: it must be inside the `for` loop, under the line that moves the racer.
3. In Thonny, the race waits until the guess is typed in the Shell. Students sometimes look at the turtle window and think it has frozen.
4. A guess typed with a capital letter is always wrong. A stretch: `guess.lower()` turns the answer into small letters.

## Going further

Ask: is the race fair? Every turtle has the same chance of each number, but the first turtle in the list gets to hop first in every round, so it wins ties. A good discussion of how the order of code changes results.
""",
    words=[("random", "Unpredictable. `random.randint(1, 10)` picks any whole number from 1 to 10."),
           ("while loop", "A loop that repeats for as long as its condition is true."),
           ("condition", "A question that is true or false, such as `racer.xcor() >= 200`."),
           ("None", "Python's word for nothing at all, used here to mean there is no winner yet.")],
    file="race.py", icon="i-flag")

# ------------------------------------------------- day 5: click counter

C_HEAD = """import tkinter as tk
"""

C_WIN = """
window = tk.Tk()
window.title("Click Counter")
window.geometry("300x250")
"""

C_LABEL = """
label = tk.Label(window, text="0", font=("Arial", 48, "bold"))
label.pack()
"""

C_TITLE = """
title = tk.Label(window, text="How fast can you click?", font=("Arial", 14))
title.pack(pady=10)
"""

C_BUTTON = """
button = tk.Button(window, text="Click me!", font=("Arial", 14))
button.pack(pady=5)
"""

C_BUTTON2 = """
button = tk.Button(window, text="Click me!", font=("Arial", 14), command=add_one)
button.pack(pady=5)
"""

C_ADD = """
count = 0

def add_one():
    global count
    count = count + 1
    label.config(text=str(count))
"""

C_ADD10 = """
count = 0

def add_one():
    global count
    count = count + 1
    label.config(text=str(count))
    if count >= 10:
        label.config(fg="green")
"""

C_RESET = """
def reset():
    global count
    count = 0
    label.config(text="0")
"""

C_RESET10 = """
def reset():
    global count
    count = 0
    label.config(text="0", fg="black")
"""

C_RBTN = """
reset_button = tk.Button(window, text="Reset", command=reset)
reset_button.pack()
"""

C_END = """
window.mainloop()"""

D5 = [
    C_HEAD + C_WIN + C_END,
    C_HEAD + C_WIN + C_LABEL + C_END,
    C_HEAD + C_WIN + C_LABEL + C_BUTTON + C_END,
    C_HEAD + C_ADD + C_WIN + C_LABEL + C_BUTTON2 + C_END,
    C_HEAD + C_ADD + C_WIN + C_TITLE + C_LABEL + C_BUTTON2 + C_END,
    C_HEAD + C_ADD + C_RESET + C_WIN + C_TITLE + C_LABEL + C_BUTTON2 + C_RBTN + C_END,
    C_HEAD + C_ADD10 + C_RESET10 + C_WIN + C_TITLE + C_LABEL + C_BUTTON2 + C_RBTN + C_END,
]

DAY5 = Project(
    5, "click-counter", "Click Counter",
    "Build a real window with a button and a counter, and see how fast you can click.",
    "45 to 60 minutes",
    ["Open a window with tkinter", "Show text with a **Label** and add a **Button**",
     "Run a function when a button is clicked", "Change what a label says while the program runs"],
    ["A computer with Thonny or IDLE, or this page's **Run it here** button",
     "Day 3's project, for functions"],
    "So far the turtle has drawn pictures. Today you will make an app with a window, a big number and a button. "
    "Every click adds one, and the number turns green when you reach 10. The windows, labels and buttons come "
    "from **tkinter**, which is built into Python.",
    [
        Step("An empty window",
             "Save a new file as `counter.py` and type this. `tk.Tk()` makes a window, `title` and `geometry` set "
             "its title and its size in pixels, 300 wide and 250 high, and `mainloop()` keeps it open, waiting for "
             "clicks.",
             code=D5[0],
             caption="An empty window called Click Counter.",
             watch="Call your file `counter.py`, never `tkinter.py`."),
        Step("Show a number",
             "A **Label** shows text in the window. `font=(\"Arial\", 48, \"bold\")` makes it big. Nothing appears "
             "until you `pack()` it, which places it in the window, under anything packed before it.",
             code=D5[1],
             caption="A big 0 at the top of the window."),
        Step("Add a button",
             "A **Button** works the same way. Run it and click the button: nothing happens yet, because it has "
             "no job to do.",
             code=D5[2],
             caption="A button under the number. Clicking it does nothing yet.",
             tip="`pady=5` adds 5 pixels of space above and below the button."),
        Step("Make it count",
             "The function `add_one` adds 1 to `count` and puts the new number on the label. "
             "`label.config(text=...)` changes what a label says, and `str` turns the number into text. "
             "`command=add_one` tells the button to call the function when it is clicked: no brackets after "
             "`add_one`, because the button calls it later, not now.\n\n"
             "`global count` lets the function change the `count` made outside it.",
             code=D5[3], actions=[("press", "Click me!")] * 3,
             caption="After three clicks, the label says 3.",
             watch="Write `command=add_one`, not `command=add_one()`. With brackets, the function runs once when "
                   "the window opens, and never again."),
        Step("Add a title",
             "Things appear in the order you pack them, so to put a title at the top, make and pack it before "
             "the number.",
             code=D5[4], actions=[("press", "Click me!")] * 3,
             caption="A title over the counter."),
        Step("Start again",
             "A second button resets the count. Its function sets `count` back to 0, and the label back to \"0\".",
             code=D5[5], actions=[("press", "Click me!")] * 5,
             caption="A Reset button under Click me!"),
        Step("Turn green at 10",
             "`if count >= 10` means if the count is 10 or more. Then `fg=\"green\"` turns the number's text green. "
             "`fg` stands for foreground, the colour of the text. Reset must turn it black again.",
             code=D5[6], actions=[("press", "Click me!")] * 12,
             caption="After 12 clicks the number is green."),
    ],
    ["The window is called Click Counter and has a title, a number and two buttons.",
     "Every click of Click me! adds exactly 1.",
     "The number turns green at 10 and stays green.",
     "Reset puts the number back to a black 0, and counting starts again from 1."],
    [Challenge("Count down",
               "Add a third button that takes 1 away.",
               hint="Copy `add_one` and call the copy `take_one`. Change `count + 1` to `count - 1`, and make a "
                    "button with `command=take_one`."),
     Challenge("Super clicker",
               "Add a +10 button for when you are in a hurry.",
               hint="One more function, one more button. The function adds 10 instead of 1."),
     Challenge("Ten second challenge",
               "Count down from 10 seconds, then switch off the Click me! button so the score cannot change.",
               hint="`window.after(1000, tick)` calls the function `tick` in 1000 milliseconds, one second. Inside "
                    "`tick`, take 1 off the time and call `window.after(1000, tick)` again, until the time is up. "
                    "Then `button.config(state=\"disabled\")` switches the button off.",
               answer=C_HEAD + C_ADD + """
time_left = 10

def tick():
    global time_left
    time_left = time_left - 1
    timer.config(text=str(time_left) + " seconds left")
    if time_left > 0:
        window.after(1000, tick)
    else:
        button.config(state="disabled")
""" + C_WIN + """
timer = tk.Label(window, text="10 seconds left", font=("Arial", 14))
timer.pack(pady=10)
""" + C_LABEL + C_BUTTON2 + """
window.after(1000, tick)
window.mainloop()""")],
    """
## Timing

1. 10 minutes: steps 1 to 3. The window appears quickly, which students enjoy.
2. 20 minutes: step 4 is the big idea, a button calling a function. Draw it on the board: click, then `add_one` runs, then the label changes.
3. 15 minutes: steps 5 to 7 and the tests.

## Mistakes to look out for

1. `command=add_one()` with brackets: the count goes to 1 as the window opens and the button then does nothing.
2. No `global count` in the function: an *UnboundLocalError* about `count`, the first time the button is clicked.
3. `label.config(text=count)` without `str()` works in tkinter, but `label.config(text="Score: " + count)` crashes with *TypeError: can only concatenate str (not "int") to str*.
4. Forgetting `pack()`: the widget is made but never appears.
5. Code after `window.mainloop()` does not run until the window is closed.

## Going further

This is event driven programming: the program sets things up, then waits for events (clicks) and runs a function for each one. Compare it with the turtle programs, which ran from top to bottom and stopped.
""",
    words=[("tkinter", "Python's built in toolkit for windows, labels, buttons and boxes to type in."),
           ("widget", "A part of a window: a label, a button or a box to type in."),
           ("event", "Something that happens while the program runs, such as a click."),
           ("global", "Lets a function change a variable made outside it.")],
    file="counter.py", icon="i-target")

# ---------------------------------------------------- day 6: quiz master

Q_HEAD = """import tkinter as tk
from tkinter import messagebox
"""

Q_LIST = """
questions = [
    ["Which of these is an input device?", "Keyboard", "Monitor", "Speaker", "Keyboard"],
    ["What does CPU stand for?", "Central Processing Unit", "Computer Power Unit",
     "Core Program Utility", "Central Processing Unit"],
    ["How many bits are in a byte?", "4", "8", "16", "8"],
    ["Which language is this quiz written in?", "Scratch", "HTML", "Python", "Python"],
    ["What is the binary number 1010 in denary?", "10", "12", "1010", "10"],
]
"""

Q_LIST6 = """
questions = [
    ["Which of these is an input device?", "Keyboard", "Monitor", "Speaker", "Keyboard"],
    ["What does CPU stand for?", "Central Processing Unit", "Computer Power Unit",
     "Core Program Utility", "Central Processing Unit"],
    ["How many bits are in a byte?", "4", "8", "16", "8"],
    ["Which language is this quiz written in?", "Scratch", "HTML", "Python", "Python"],
    ["What is the binary number 1010 in denary?", "10", "12", "1010", "10"],
    ["Which of these is the fastest to get data from?", "RAM", "A hard disk", "A USB stick", "RAM"],
]
"""

Q_WIN = """
window = tk.Tk()
window.title("Quiz Master")
window.geometry("420x330")
"""

Q_STATIC = """
question_label = tk.Label(window, text="Which of these is an input device?",
                          font=("Arial", 14), wraplength=380)
question_label.pack(pady=15)
"""

Q_BUTTONS_STATIC = """
button1 = tk.Button(window, text="Keyboard", width=24)
button1.pack(pady=3)
button2 = tk.Button(window, text="Monitor", width=24)
button2.pack(pady=3)
button3 = tk.Button(window, text="Speaker", width=24)
button3.pack(pady=3)
"""

Q_LABEL = """
question_label = tk.Label(window, text="", font=("Arial", 14), wraplength=380)
question_label.pack(pady=15)
"""

Q_BUTTONS = """
button1 = tk.Button(window, text="", width=24, command=choose1)
button1.pack(pady=3)
button2 = tk.Button(window, text="", width=24, command=choose2)
button2.pack(pady=3)
button3 = tk.Button(window, text="", width=24, command=choose3)
button3.pack(pady=3)
"""

Q_BUTTONS_PLAIN = """
button1 = tk.Button(window, text="", width=24)
button1.pack(pady=3)
button2 = tk.Button(window, text="", width=24)
button2.pack(pady=3)
button3 = tk.Button(window, text="", width=24)
button3.pack(pady=3)
"""

Q_SHOW = """
number = 0

def show_question():
    q = questions[number]
    question_label.config(text=q[0])
    button1.config(text=q[1])
    button2.config(text=q[2])
    button3.config(text=q[3])
"""

Q_SHOW_SCORE = """
number = 0
score = 0

def show_question():
    q = questions[number]
    question_label.config(text=q[0])
    button1.config(text=q[1])
    button2.config(text=q[2])
    button3.config(text=q[3])
    score_label.config(text="Score: " + str(score))
"""


def _check(scored, finish):
    body = """
def check(choice):
    global number%s
    right = questions[number][4]
    if questions[number][choice] == right:
%s        feedback.config(text="Correct!", fg="green")
    else:
        feedback.config(text="The answer was " + right, fg="firebrick")
    number = number + 1
    if number < len(questions):
        show_question()
%s
def choose1():
    check(1)

def choose2():
    check(2)

def choose3():
    check(3)
""" % (", score" if scored else "", "        score = score + 1\n" if scored else "",
       "    else:\n        finish()\n" if finish else "")
    return body


Q_FINISH = """
def finish():
    score_label.config(text="Score: " + str(score))
    question_label.config(text="Quiz over!")
    button1.config(state="disabled")
    button2.config(state="disabled")
    button3.config(state="disabled")
    messagebox.showinfo("Quiz Master", "You scored " + str(score) + " out of " + str(len(questions)))
"""

Q_FEEDBACK = """
feedback = tk.Label(window, text="", font=("Arial", 12))
feedback.pack(pady=10)
"""

Q_SCORE = """
score_label = tk.Label(window, text="Score: 0", font=("Arial", 12, "bold"))
score_label.pack()
"""

Q_START = """
show_question()
window.mainloop()"""

D6 = [
    Q_HEAD + Q_WIN + Q_STATIC + "\nwindow.mainloop()",
    Q_HEAD + Q_WIN + Q_STATIC + Q_BUTTONS_STATIC + "\nwindow.mainloop()",
    Q_HEAD + Q_LIST + Q_SHOW + Q_WIN + Q_LABEL + Q_BUTTONS_PLAIN + Q_START,
    Q_HEAD + Q_LIST + Q_SHOW + _check(False, False) + Q_WIN + Q_LABEL + Q_BUTTONS + Q_FEEDBACK + Q_START,
    Q_HEAD + Q_LIST + Q_SHOW_SCORE + _check(True, False) + Q_WIN + Q_LABEL + Q_BUTTONS + Q_FEEDBACK + Q_SCORE
    + Q_START,
    Q_HEAD + Q_LIST + Q_SHOW_SCORE + _check(True, True) + Q_FINISH + Q_WIN + Q_LABEL + Q_BUTTONS + Q_FEEDBACK
    + Q_SCORE + Q_START,
    Q_HEAD + Q_LIST6 + Q_SHOW_SCORE + _check(True, True) + Q_FINISH + Q_WIN + Q_LABEL + Q_BUTTONS + Q_FEEDBACK
    + Q_SCORE + Q_START,
]

PLAY5 = [("press", "Keyboard"), ("press", "Central Processing Unit"), ("press", "4"), ("press", "Python"),
         ("press", "10")]

DAY6 = Project(
    6, "quiz-master", "Quiz Master",
    "Make a quiz app with questions in a list, answer buttons, a score and a pop up box at the end.",
    "50 to 60 minutes",
    ["Keep a whole quiz in a list of lists", "Use one function to show any question",
     "Check an answer and keep score", "Switch buttons off and show a pop up message"],
    ["A computer with Thonny or IDLE, or this page's **Run it here** button",
     "Day 5's project, for labels, buttons and `command`"],
    "Today's app asks five questions, one at a time. Click an answer and it tells you straight away whether you "
    "were right, adds to your score, and moves on. At the end a pop up box gives your final score. Then you can "
    "swap in questions of your own and test your friends.",
    [
        Step("A window with a question",
             "Save a new file as `quiz.py`. The question is a **Label**. `wraplength=380` wraps long questions "
             "onto a new line instead of running off the side. The second import is for the pop up box at the end.",
             code=D6[0],
             caption="The first question, at the top of the window."),
        Step("Three answer buttons",
             "`width=24` makes every button the same width, 24 letters wide. The buttons do nothing yet.",
             code=D6[1],
             caption="Three answers under the question."),
        Step("Put the questions in a list",
             "Each question is a small list of five things: the question, three answers and the right answer. "
             "`questions` is a list of those lists. `show_question` takes question number `number` and puts its "
             "parts on the label and buttons. `q[0]` is the question, `q[1]` to `q[3]` the answers.\n\n"
             "The widgets now start empty, and `show_question()` fills them in just before the window opens.",
             code=D6[2],
             caption="The same first question, now read from the list."),
        Step("Check the answer",
             "`check(choice)` gets the number of the button that was clicked, 1, 2 or 3. If that answer matches "
             "the right answer, `q[4]`, the feedback says Correct! in green, and otherwise it shows the right "
             "answer in dark red, `firebrick`. Then `number` goes up by 1 and the next question appears.\n\n"
             "A button's `command` cannot pass a number to a function, so each button has a tiny function of its "
             "own, `choose1`, `choose2` or `choose3`, which calls `check` with its number.",
             code=D6[3], actions=[("press", "Keyboard")],
             caption="Keyboard was right, and question 2 is up."),
        Step("Keep score",
             "Add a `score` that goes up by 1 for each right answer, and a label to show it. `show_question` "
             "updates the score label every time.",
             code=D6[4], actions=[("press", "Keyboard"), ("press", "Central Processing Unit"), ("press", "4")],
             caption="Two right and one wrong: the score is 2."),
        Step("The end of the quiz",
             "After the last question, `number` is no longer less than `len(questions)`, the number of questions, "
             "so `check` calls `finish`. It switches the buttons off with `state=\"disabled\"` and opens a pop up "
             "box with the final score.",
             code=D6[5], actions=PLAY5,
             caption="The quiz is over: a pop up box gives the score."),
        Step("Add your own question",
             "Now make the quiz yours. Add a question to the list, in the same pattern: the question, three "
             "answers and the right answer, all in quotes. The quiz works out how many questions there are by "
             "itself.",
             code=D6[6], actions=PLAY5 + [("press", "RAM")],
             caption="Six questions now, and the pop up box says out of 6.",
             watch="Every item ends with a comma, except the last in each list. A missing comma or quote is the "
                   "most common bug today."),
    ],
    ["The first question and its three answers appear when the window opens.",
     "A right answer says Correct! in green and adds 1 to the score.",
     "A wrong answer shows the right answer in dark red.",
     "After the last question the buttons switch off and a pop up box shows the score.",
     "Your own question appears in the quiz."],
    [Challenge("Shuffle",
               "Ask the questions in a different order every time.",
               hint="`import random` at the top, then `random.shuffle(questions)` just before `show_question()` at "
                    "the bottom."),
     Challenge("Play again",
               "Add a Play again button that starts the quiz from the first question with a score of 0.",
               hint="Its function sets `number` and `score` back to 0 (both `global`), switches the answer buttons "
                    "on again with `state=\"normal\"` and calls `show_question()`."),
     Challenge("Four answers",
               "Give every question four answers instead of three.",
               hint="Every question needs one more answer, so the right answer moves to `q[5]`. Add a `button4` "
                    "with a `choose4` function, and set its text in `show_question`.")],
    """
## Timing

1. 10 minutes: steps 1 and 2.
2. 15 minutes: step 3. Lists of lists are new for most students: draw the list as a table on the board, one row a question.
3. 20 minutes: steps 4 to 6.
4. 10 minutes: step 7, then students swap seats and take each other's quizzes.

## Mistakes to look out for

1. A missing comma or quote inside the list: *SyntaxError*, often reported on the line after the real mistake.
2. A right answer that does not exactly match one of the three answers, such as `"keyboard"` against `"Keyboard"`: the question can never be answered correctly.
3. `global number, score` missing from `check`: *UnboundLocalError*.
4. `check` defined after the buttons that use it is fine, but `choose1` and the others must be defined before the buttons are made, because `command=choose1` needs the function to exist already.

## Going further

The data (the questions) is kept apart from the code that uses it. Adding a question changes no code at all, which is how real apps are built. A good link to files: a stretch for keen students is to read the questions from a text file.
""",
    words=[("list of lists", "A list whose items are lists, like the rows of a table."),
           ("index", "The position of an item in a list. The first item is number 0."),
           ("len", "`len(questions)` is how many items a list has."),
           ("disabled", "A button that is switched off: it is greyed out and cannot be clicked.")],
    file="quiz.py", icon="i-check-circle")

TRACK = Track(
    "python", "Python turtle and tkinter", "Python",
    "Draw shapes, spirals and a whole town with Python's turtle, build apps with windows and buttons in tkinter, "
    "then make three complete games.",
    "Six projects in Python, the language professional programmers use every day. The turtle draws as you code, "
    "so you see every line work, and tkinter lets you build real apps with windows and buttons. Then three "
    "advanced projects use tkinter's canvas for complete games: a space shooter, an endless flyer and a match "
    "three puzzle.",
    "i-python", "Thonny or IDLE, free on any computer", "https://thonny.org",
    SETUP,
    """
## Before the first session

1. Check that Thonny is installed on the club's computers. It is free from [thonny.org](https://thonny.org) and comes with its own Python, so nothing else is needed. If installing is not possible, IDLE, which comes with every Python for Windows, works for all six projects.
2. Make sure students can save to a folder they can find again, such as a Coding Club folder on the school drive.
3. Every turtle and tkinter program on these pages has a **Run it here** button that runs it in the browser, so students can also work at home without installing anything.

## How the six projects build up

Days 1 to 4 use the turtle: sequence and loops, then variables and lists, then functions with parameters, then random numbers, `while` and `if`. Days 5 and 6 use tkinter for event driven apps with buttons. Each day reuses something from the day before, but every project starts from an empty file, so a student who missed a session can still join in.

## The advanced projects

Galaxy Guard, Rocket Hop and Crystal Swap are complete games on a tkinter canvas, each about three sessions long. They suit students who have finished the six, or a second half term. Galaxy Guard is the best one to start with, because it introduces the game loop, tags, dictionaries and collisions that the other two reuse; Crystal Swap adds lists of lists and mouse clicks, and Rocket Hop adds physics, files and trigonometry. On the page, **Run it here** plays every step's game in the browser: click the game's window first, so it hears the keys.
""",
    [DAY1, DAY2, DAY3, DAY4, DAY5, DAY6] + python_adv.ADVANCED,
    ["A computer with Thonny (free from thonny.org) or IDLE",
     "A folder to save your programs in", "No account and no internet once Thonny is installed"],
    "python", "#03969D", showcase=1)
