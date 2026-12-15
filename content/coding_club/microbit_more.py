"""Coding Club, micro:bit track, days 7 to 11: five more projects of one
session each, with the tilt, the microphone, the clock, two players and a
dictionary."""
from . import Step, Challenge, Project, Board, change

EDITOR = "A computer with Chrome or Edge"
BOARD = "A micro:bit and a USB data cable, or the simulator"

# ----------------------------------------------------- day 7: spirit level

SL1 = """from microbit import *

while True:
    display.scroll(accelerometer.get_x())
    sleep(500)"""

SL2 = """from microbit import *

while True:
    display.clear()
    for x in range(5):
        display.set_pixel(x, 2, 2)
    display.set_pixel(2, 1, 4)
    display.set_pixel(2, 3, 4)
    sleep(100)"""

SL3 = change(SL2, ("while True:\n", "while True:\n    tilt = accelerometer.get_x()\n"
                                    "    column = 2 - round(tilt / 100)\n"),
             ("    sleep(100)", "    display.set_pixel(column, 2, 9)\n    sleep(100)"))
SL4 = change(SL3, ("    column = 2 - round(tilt / 100)\n",
                   "    column = 2 - round(tilt / 100)\n    column = max(0, min(4, column))\n"))
SL5 = change(SL4, ("    column = max(0, min(4, column))\n",
                   "    column = max(0, min(4, column))\n    if column == 2:\n        mark = 9\n    else:\n"
                   "        mark = 4\n"),
             ("    display.set_pixel(2, 1, 4)\n    display.set_pixel(2, 3, 4)\n",
              "    display.set_pixel(2, 1, mark)\n    display.set_pixel(2, 3, mark)\n"))
SL6 = change(SL5, ("from microbit import *\n", "from microbit import *\nimport math\n"),
             ("    tilt = accelerometer.get_x()\n",
              "    tilt = accelerometer.get_x()\n    if button_a.was_pressed():\n"
              "        tilt = max(-1024, min(1024, tilt))\n"
              "        angle = round(math.asin(tilt / 1024) * 180 / math.pi)\n"
              "        if angle > 0:\n            display.show(Image.ARROW_E)\n"
              "        elif angle < 0:\n            display.show(Image.ARROW_W)\n"
              "        sleep(500)\n        display.scroll(abs(angle))\n"))


def tilted(x, until=1000):
    return {"until": until, "tilt": [(0, x, 0)]}


DAY7 = Project(
    7, "spirit-level", "Spirit Level",
    "Make a builder's spirit level: a bubble that floats to the high side, marks that light up when it is "
    "level, and the angle in degrees.",
    "45 to 60 minutes",
    ["Read the tilt with `accelerometer.get_x()`",
     "Turn a reading into a position on the lights",
     "Keep a number inside a range with `max()` and `min()`",
     "Work out an angle with the `math` module"],
    [EDITOR, BOARD, "Day 6's project, for `set_pixel()`"],
    [
        Step("How tilted is it?",
             "Start a new project called Spirit Level. `accelerometer.get_x()` measures the tilt from side to side: "
             "0 when the micro:bit is level, up to about 1024 when it is tipped right, and below zero when it is "
             "tipped left. Scroll it to see. In the simulator, slide the **x** control under **Accelerometer**.",
             code=SL1, scene=tilted(500, 3000), show="5", sensors=("tilt",), values={"x": 500}, hi="tilt",
             caption="Tipped to the right, the reading is 500."),
        Step("Draw the tube",
             "A spirit level is a tube of liquid with a bubble in it. Draw the tube along the middle row, dim, at "
             "brightness 2. Two marks above and below the middle show where the bubble should be when it is "
             "level.",
             code=SL2, at=300,
             caption="A dim tube across the middle, with a mark above and below its centre."),
        Step("Add the bubble",
             "Tip a level to the right and its left end is higher, so the bubble floats left. The bubble starts in "
             "column 2, the middle, and moves one column for every 100 of tilt: `round(tilt / 100)` turns the "
             "tilt into a whole number of columns. Taking it away moves the bubble the opposite way to the tilt.",
             code=SL3, scene=tilted(100), at=500, sensors=("tilt",), values={"x": 100},
             caption="Tipped a little to the right: the bubble floats one column left."),
        Step("Keep it in the tube",
             "Tip it a long way and the program stops with *ValueError: index out of bounds*: the bubble's column "
             "is off the board. `min(4, column)` is never more than 4 and `max(0, ...)` is never less than 0, so "
             "together they keep the bubble in the tube.",
             code=SL4, scene=tilted(600), at=500, sensors=("tilt",), values={"x": 600},
             caption="Tipped a long way: the bubble waits at the end of the tube."),
        Step("Level!",
             "When the bubble is in the middle, light the marks up brightly, so you can see it is level from "
             "across the room. `mark` is the brightness for the marks: 9 when level, 4 when not.",
             code=SL5, scene=tilted(30), at=500, sensors=("tilt",), values={"x": 30},
             caption="Level: the bubble is between the marks, and they light up."),
        Step("Measure the angle",
             "Press A to find the angle in degrees. `math.asin` works backwards from the tilt to the angle, and "
             "`* 180 / math.pi` turns the answer into degrees. `max` and `min` keep the reading inside the range "
             "`asin` can take.\n\n"
             "An arrow points down the slope, then the size of the angle scrolls. `abs()` drops the sign, so "
             "an angle to the left scrolls as a plain number too.",
             code=SL6, scene={"until": 1500, "tilt": [(0, 500, 0)], "presses": {"a": [300]}}, show="ARROW_E",
             sensors=("tilt",), values={"x": 500}, hi="button-a",
             caption="Press A: the arrow points down the slope, then the angle scrolls: 29 degrees."),
        Step("Level the real world",
             "Send it to your micro:bit and test it on tables, books and window sills. Lay it flat on its back, "
             "with the lights facing up. Which is the most level thing in the room?",
             code=SL6, scene={"until": 400}, at=300, hi="send",
             caption="Send it, then check how level things really are."),
    ],
    ["The bubble moves to the high side, the opposite way to the tilt.",
     "However far you tip it, the bubble stays in the tube.",
     "The marks light up when the bubble is in the middle.",
     "Pressing A shows an arrow down the slope, then the angle in degrees.",
     "Flat on a level table, the marks are lit and A scrolls 0."],
    [Challenge("Beep when level",
               "Play a short beep at the moment the level becomes level, but not again until it has been tipped.",
               hint="Keep `was_level = False` before the loop. When `column == 2` and `was_level` is still "
                    "`False`, beep with `music.pitch(880, 100)`. Then set `was_level` to match whether it is level "
                    "now.",
               answer=change(SL6, ("import math\n", "import math\nimport music\n\nwas_level = False\n"),
                             ("    if column == 2:\n        mark = 9\n",
                              "    if column == 2:\n        mark = 9\n        if not was_level:\n"
                              "            music.pitch(880, 100)\n        was_level = True\n"),
                             ("    else:\n        mark = 4\n", "    else:\n        mark = 4\n        was_level = False\n"))),
     Challenge("Fine or rough",
               "Press B to switch between a fine level, which moves a column for every 100 of tilt, and a rough "
               "one, which needs 300.",
               hint="Keep the 100 in a variable, `step = 100`, and use `round(tilt / step)`. When B is pressed, "
                    "set `step` to 300 if it is 100, and back to 100 if it is not.",
               answer=change(SL6, ("import math\n", "import math\n\nstep = 100\n"),
                             ("    column = 2 - round(tilt / 100)\n",
                              "    if button_b.was_pressed():\n        if step == 100:\n            step = 300\n"
                              "        else:\n            step = 100\n    column = 2 - round(tilt / step)\n"))),
     Challenge("Tip alarm",
               "Make an alarm for a tray of drinks: sound a siren whenever it is tipped more than 30 degrees "
               "either way.",
               hint="30 degrees of tilt reads about 512. `abs(tilt) > 512` is true for a big tip either way. Play "
                    "two notes, such as `music.pitch(880, 200)` then `music.pitch(660, 200)`.",
               answer=change(SL6, ("import math\n", "import math\nimport music\n"),
                             ("    column = 2 - round(tilt / 100)\n",
                              "    if abs(tilt) > 512:\n        display.show(Image.NO)\n"
                              "        music.pitch(880, 200)\n        music.pitch(660, 200)\n"
                              "    column = 2 - round(tilt / 100)\n")))],
    """
## Timing

1. 10 minutes: steps 1 and 2. Let students tip the micro:bit and watch the number change before anything else.
2. 20 minutes: steps 3 and 4. Draw the five columns on the board and work out a few bubbles together: tilt 100 gives column 1, tilt 200 gives column 0, and a tilt of 100 to the left, which reads below zero, gives column 3.
3. 15 minutes: steps 5 to 7, then a hunt for the most level surface in the room.

## Mistakes to look out for

1. `2 + round(...)` instead of `2 - round(...)`: the bubble sinks to the low side, like a ball rather than a bubble.
2. `max(0, min(4, column))` missing or written as `min(0, max(4, column))`: *ValueError: index out of bounds* when tipped, or a bubble stuck at one end.
3. `tilt / 100` without `round()`: *TypeError*, because a column must be a whole number.
4. `math` used without `import math`: *NameError*.
5. The angle is wrong when the micro:bit is moving: the accelerometer feels movement as well as tilt, so hold it still.

## Going further

The angle uses the inverse of sine, which students meet in trigonometry later. A link to science: the accelerometer measures the pull of gravity, which is why all three readings drop to about 0 in free fall.
""",
    words=[("accelerometer", "A sensor that feels which way gravity pulls, and any movement."),
           ("tilt", "How far something is tipped. `get_x()` is about 1024 when tipped right on its side."),
           ("round", "`round(1.7)` is 2: the nearest whole number."),
           ("range", "The values a number is allowed to have, such as 0 to 4 for a column.")],
    icon="i-scales", result=Board("Level: the bubble sits between the marks.",
                                  "A micro:bit with a dim tube across the middle, the bright bubble in its centre "
                                  "and bright marks above and below it", "00000:00900:22922:00900:00000"))

# ------------------------------------------------------ day 8: noise meter

NM1 = """from microbit import *

while True:
    display.scroll(microphone.sound_level())
    sleep(500)"""

NM_BAR = """
def bar(height):
    display.clear()
    for y in range(height):
        for x in range(5):
            display.set_pixel(x, 4 - y, 9)
"""

NM2 = """from microbit import *
""" + NM_BAR + """
while True:
    level = microphone.sound_level()
    bar(level // 51)
    sleep(100)"""

NM3 = change(NM2, ("from microbit import *\n", "from microbit import *\n\nlimit = 150\n"),
             ("    bar(level // 51)\n", "    if level > limit:\n        display.show(Image.ANGRY)\n        sleep(1000)\n"
                                      "    else:\n        bar(level // 51)\n"))
NM4 = change(NM3, ("limit = 150\n", "limit = 150\nloud = 0\n"),
             ("    if level > limit:\n        display.show(Image.ANGRY)\n        sleep(1000)\n",
              "    if level > limit:\n        loud = loud + 1\n    else:\n        loud = 0\n"
              "    if loud >= 20:\n        display.show(Image.ANGRY)\n        sleep(2000)\n        loud = 0\n"))
NM5 = change(NM4, ("from microbit import *\n", "from microbit import *\nimport music\n"),
             ("        display.show(Image.ANGRY)\n        sleep(2000)\n",
              "        display.show(Image.ANGRY)\n        for i in range(3):\n            music.pitch(880, 200)\n"
              "            music.pitch(660, 200)\n        sleep(1000)\n"))
NM6 = change(NM5, ("    level = microphone.sound_level()\n",
                   "    if button_a.was_pressed():\n        limit = max(25, limit - 25)\n        display.scroll(limit)\n"
                   "    if button_b.was_pressed():\n        limit = min(250, limit + 25)\n        display.scroll(limit)\n"
                   "    level = microphone.sound_level()\n"))

LOUD = {"until": 3000, "sound": 200}

DAY8 = Project(
    8, "noise-meter", "Noise Meter",
    "Turn the micro:bit into a noise meter for your classroom, with a bar graph and an alarm when it stays too "
    "loud.",
    "45 to 60 minutes",
    ["Measure sound with the microphone",
     "Draw a bar graph with a function and two loops",
     "Count how long something has lasted",
     "Change a setting with the buttons while the program runs"],
    [EDITOR, "A micro:bit V2, which has a microphone, or the simulator", "Day 6's project, for `set_pixel()`"],
    [
        Step("How loud is it?",
             "Start a new project called Noise Meter. `microphone.sound_level()` measures the sound around the "
             "micro:bit, from 0 for silence to 255 for very loud. Scroll it to see. In the simulator, slide "
             "**Sound level**.",
             code=NM1, scene={"until": 3000, "sound": 120}, show="1", sensors=("sound",), hi="sound",
             caption="A medium sound: the level is 120.",
             watch="Only a micro:bit V2 has a microphone. On a V1, make a light meter instead: use "
                   "`display.read_light_level()`, which also goes from 0 to 255, in place of "
                   "`microphone.sound_level()` all the way through."),
        Step("A bar graph",
             "Numbers are slow to read. Show the level as a bar that grows up from the bottom. The function `bar` "
             "lights `height` rows: the inner loop lights a whole row, and `4 - y` counts up from the bottom row, "
             "row 4.\n\n"
             "`level // 51` turns 0 to 255 into a height of 0 to 5 rows, because 255 ÷ 51 = 5.",
             code=NM2, scene={"until": 1000, "sound": 120}, at=500, sensors=("sound",),
             caption="Level 120 lights two rows."),
        Step("Too loud!",
             "`limit` is how loud is too loud. Above it, show an angry face for a second instead of the bar.",
             code=NM3, scene=LOUD, at=500, sensors=("sound",),
             caption="Level 200 is over the limit of 150, so the face is angry."),
        Step("Not just a cough",
             "One cough should not count. `loud` counts the loops in a row that were over the limit, and goes "
             "back to 0 as soon as one is not. The loop runs about ten times a second, so 20 loops is two "
             "seconds of noise.",
             code=NM4, scene={"until": 3000, "sound": [(0, 200), (400, 100)]}, at=1500, sensors=("sound",),
             values={"sound": 100},
             caption="A short burst of noise is not enough: the bar stays, with no angry face."),
        Step("Sound the alarm",
             "When it has been loud for too long, play a siren as well: two notes, three times over. "
             "`music.pitch(880, 200)` plays a note of 880 vibrations a second for 200 milliseconds.",
             code=NM5, scene=LOUD, show="ANGRY", sensors=("sound",),
             caption="Two seconds of noise: an angry face and a siren.",
             tip="A micro:bit V2 plays the siren on its own speaker."),
        Step("Set the limit",
             "Every room is different. A lowers the limit by 25 and B raises it by 25, and the new limit scrolls "
             "so you can see it. `max` and `min` keep it between 25 and 250.",
             code=NM6, scene={"until": 3000, "sound": 60, "presses": {"b": [300]}}, show="1", sensors=("sound",),
             hi="button-b",
             caption="Press B: the limit goes up to 175, and scrolls."),
        Step("Test it in a real room",
             "Send it to your micro:bit and leave it on a desk during a lesson or club. Adjust the limit until it "
             "only complains when the room really is too loud.",
             code=NM6, scene={"until": 400}, at=300, hi="send",
             caption="Send it, then let it listen."),
    ],
    ["The bar grows with the sound, from no rows to five.",
     "A short noise does not set it off, but two seconds of noise do.",
     "The angry face and the siren come together, then the bar returns.",
     "A and B change the limit, which never goes below 25 or above 250."],
    [Challenge("Quiet reward",
               "Show a happy face when the room has been quiet, under 50, for ten seconds.",
               hint="Count quiet loops in `quiet` the same way `loud` counts loud ones. Ten seconds is 100 loops.",
               answer=change(NM6, ("limit = 150\nloud = 0\n", "limit = 150\nloud = 0\nquiet = 0\n"),
                             ("    if loud >= 20:\n",
                              "    if level < 50:\n        quiet = quiet + 1\n    else:\n        quiet = 0\n"
                              "    if quiet >= 100:\n        display.show(Image.HAPPY)\n        sleep(2000)\n"
                              "        quiet = 0\n    elif loud >= 20:\n"))),
     Challenge("Clap counter",
               "Count claps. A clap is a sudden jump to over 200 after a quiet moment. Touch the logo to see the "
               "count.",
               hint="Keep `last`, the level from the loop before. A clap is when `level > 200` and `last < 100`. "
                    "Set `last = level` at the end of each loop.",
               answer="""from microbit import *

claps = 0
last = 0

while True:
    level = microphone.sound_level()
    if level > 200 and last < 100:
        claps = claps + 1
        display.show(Image.HEART)
    else:
        display.clear()
    if pin_logo.is_touched():
        display.scroll(claps)
    last = level
    sleep(50)"""),
     Challenge("Sound history",
               "Instead of a bar, draw a graph that moves across the lights, with the newest level on the right.",
               hint="Keep a picture, `graph = Image(5, 5)`. Each loop, `graph = graph.shift_left(1)` moves it all "
                    "left, then `graph.set_pixel(4, 4 - y, 9)` lights the newest column, and "
                    "`display.show(graph)` shows it.",
               answer="""from microbit import *

graph = Image(5, 5)

while True:
    level = microphone.sound_level()
    graph = graph.shift_left(1)
    for y in range(level // 51):
        graph.set_pixel(4, 4 - y, 9)
    display.show(graph)
    sleep(200)""")],
    """
## Timing

1. 10 minutes: step 1. Let the room make some noise and watch the numbers.
2. 15 minutes: step 2. Draw the bar graph on the board: rows 4, 3, 2, 1, 0 from the bottom up.
3. 20 minutes: steps 3 to 5. Step 4's counter is the big idea: a variable that counts how long something has gone on.
4. 10 minutes: steps 6 and 7, and the tests.

## Mistakes to look out for

1. `level / 51` with one slash: *TypeError* in `range()`, because the height must be a whole number.
2. `set_pixel(x, y, 9)` in `bar` instead of `set_pixel(x, 4 - y, 9)`: the bar hangs down from the top.
3. `loud = 0` inside the loop, before the test: it never reaches 20.
4. `import music` forgotten: a *NameError*, but only when the alarm first goes off, not when the program starts.
5. No microphone on a V1 micro:bit: use the light meter swap in the first step's Watch out box.

## Going further

Sound level meters measure in decibels, a scale where every 10 more is ten times the power. A discussion point: should a noise meter in a classroom be used, and who decides the limit?
""",
    words=[("microphone", "A sensor that measures sound. The micro:bit V2 has one beside its logo."),
           ("bar graph", "A chart where the height of a bar shows how big a number is."),
           ("counter", "A variable that goes up by 1 each time something happens."),
           ("integer division", "`//` divides and drops the remainder: `120 // 51` is 2.")],
    icon="i-sound", result=Board("A loud moment: three rows of the bar are lit.",
                                 "A micro:bit with its bottom three rows lit as a bar graph",
                                 "00000:00000:99999:99999:99999"))

# ------------------------------------------------------- day 9: hot potato

HP1 = """from microbit import *

potato = Image("09900:99990:99999:09999:00990")

display.show(potato)"""

HP2 = change(HP1, ("from microbit import *\n", "from microbit import *\nimport random\n"),
             ("display.show(potato)", "display.show(potato)\nwhile not button_a.was_pressed():\n    sleep(50)\n\n"
                                      "fuse = random.randint(5000, 15000)\nstart = running_time()\n"
                                      "while running_time() - start < fuse:\n    sleep(100)\n"
                                      "display.show(Image.SKULL)"))
HP3 = change(HP2, ("import random\n", "import random\nimport music\n"),
             ("while running_time() - start < fuse:\n    sleep(100)\n",
              "while running_time() - start < fuse:\n    display.clear()\n    music.pitch(1000, 50)\n"
              "    display.show(potato)\n    sleep(450)\n"))
HP4 = change(HP3, ("while running_time() - start < fuse:\n    display.clear()\n",
                   "while running_time() - start < fuse:\n    left = fuse - (running_time() - start)\n"
                   "    display.clear()\n"),
             ("    sleep(450)\n", "    sleep(max(50, left // 10))\n"))
HP_BOOM = """boom = [Image("00000:00000:00900:00000:00000"),
        Image("00000:09990:09090:09990:00000"),
        Image("90909:09990:99099:09990:90909"),
        Image("90009:00000:00000:00000:90009")]
"""
HP5 = change(HP4, ('potato = Image("09900:99990:99999:09999:00990")\n',
                   'potato = Image("09900:99990:99999:09999:00990")\n' + HP_BOOM),
             ("display.show(Image.SKULL)", "display.show(boom, delay=150)\nmusic.play(music.WAWAWAWAA)\n"
                                           "display.show(Image.SKULL)"))
HP6 = change(HP5, ("display.show(potato)\nwhile not button_a.was_pressed():\n    sleep(50)\n\n"
                   "fuse = random.randint(5000, 15000)\nstart = running_time()\n"
                   "while running_time() - start < fuse:\n    left = fuse - (running_time() - start)\n"
                   "    display.clear()\n    music.pitch(1000, 50)\n    display.show(potato)\n"
                   "    sleep(max(50, left // 10))\n"
                   "display.show(boom, delay=150)\nmusic.play(music.WAWAWAWAA)\ndisplay.show(Image.SKULL)",
                   "while True:\n    display.show(potato)\n    while not button_a.was_pressed():\n        sleep(50)\n\n"
                   "    fuse = random.randint(5000, 15000)\n    start = running_time()\n"
                   "    while running_time() - start < fuse:\n        left = fuse - (running_time() - start)\n"
                   "        display.clear()\n        music.pitch(1000, 50)\n        display.show(potato)\n"
                   "        sleep(max(50, left // 10))\n"
                   "    display.show(boom, delay=150)\n    music.play(music.WAWAWAWAA)\n"
                   "    display.show(Image.SKULL)\n    sleep(2000)"))

POTATO = "09900:99990:99999:09999:00990"
STARTED = {"until": 20000, "presses": {"a": [300]}}

DAY9 = Project(
    9, "hot-potato", "Hot Potato",
    "Play hot potato with a micro:bit: pass it round as it ticks faster and faster, and hope it does not go "
    "off in your hands.",
    "45 to 60 minutes",
    ["Measure time with `running_time()`",
     "Work out how much time has passed, and how much is left",
     "Show an animation from a list of pictures",
     "Wrap a whole game in a loop to play again"],
    [EDITOR, BOARD, "Day 3's project, for random numbers"],
    [
        Step("Draw the potato",
             "Start a new project called Hot Potato. Design a potato as an `Image`: five rows of five numbers, "
             "each the brightness of one light, with a colon between the rows.",
             code=HP1, at=300,
             caption="A lumpy potato, ready to pass."),
        Step("A secret fuse",
             "The game starts when A is pressed: `while not button_a.was_pressed()` waits until it is. Then the "
             "fuse is a random time from 5 to 15 seconds, in milliseconds.\n\n"
             "`running_time()` is how many milliseconds the micro:bit has been on. Keep the time at the start in "
             "`start`, and `running_time() - start` is how long the game has lasted. When that reaches the fuse, "
             "the potato is done.",
             code=HP2, scene=STARTED, show="SKULL", hi="button-a",
             caption="Press A, and some seconds later, it is all over."),
        Step("Tick, tock",
             "A silent potato is no fun. Each time round the loop, blink the lights off for a tick, a short high "
             "note, then show the potato again for the rest of half a second.",
             code=HP3, scene=STARTED, at=1000,
             caption="The potato ticks twice a second while it is passed round."),
        Step("Faster and faster",
             "Make the ticks speed up as the fuse burns down. `left` is how long is left. Waiting `left // 10` "
             "between ticks means a whole second with 10 seconds to go, and a tenth of a second with 1 second "
             "left. `max(50, ...)` stops it ever waiting less than 50 milliseconds.",
             code=HP4, scene=STARTED, at=1000,
             caption="Still ticking. Listen for the ticks getting faster."),
        Step("Boom!",
             "An explosion is four pictures shown quickly, one after the other. `display.show(boom, delay=150)` "
             "shows each picture in the list for 150 milliseconds. Then a sad trombone plays.",
             code=HP5, scene=STARTED, show="90909:09990:99099:09990:90909",
             caption="Boom! The explosion, part way through."),
        Step("Play again",
             "Put the whole game inside `while True:`, so after each explosion the potato waits for A again. "
             "Select every line from `display.show(potato)` down, and press **Tab** to indent them all at once.",
             code=HP6, scene=STARTED, at=17000,
             caption="Ready for the next round: press A to start again.",
             watch="Every line of the game must be indented under `while True:`, including the lines in the loops "
                   "inside it, which move in one more step."),
        Step("Pass it on",
             "Send it to your micro:bit, sit in a circle and pass it round. Whoever is holding it when it goes off "
             "is out!",
             code=HP6, scene={"until": 400}, at=300, hi="send",
             caption="Send it, then press A and start passing."),
    ],
    ["The potato shows until A is pressed.",
     "It ticks, faster and faster, for between 5 and 15 seconds.",
     "The explosion plays, then the skull and the sad trombone.",
     "After two seconds, the potato is back and A starts a new round.",
     "Every round lasts a different time."],
    [Challenge("Rising pitch",
               "Make the tick higher as time runs out, as well as faster.",
               hint="Use `left` for the pitch too: `music.pitch(2000 - left // 10, 50)` rises from 500 with 15 "
                    "seconds to go to nearly 2000 at the end.",
               answer=change(HP6, ("        music.pitch(1000, 50)\n", "        music.pitch(2000 - left // 10, 50)\n"))),
     Challenge("Nearly gone",
               "For the last three seconds, show an angry face instead of the potato, so everyone knows it is "
               "about to go.",
               hint="Inside the loop, `if left < 3000:` shows `Image.ANGRY`, and `else:` shows the potato.",
               answer=change(HP6, ("        music.pitch(1000, 50)\n        display.show(potato)\n",
                                   "        music.pitch(1000, 50)\n        if left < 3000:\n"
                                   "            display.show(Image.ANGRY)\n        else:\n"
                                   "            display.show(potato)\n"))),
     Challenge("Quick game",
               "Press B instead of A for a quick game, with a fuse of just 2 to 5 seconds.",
               hint="Make the waiting loop check both buttons, and `break` out of it when either is pressed. "
                    "Set `quick = True` first if it was B. Then choose the fuse with `if quick:`.",
               answer=change(HP6, ("    while not button_a.was_pressed():\n        sleep(50)\n\n"
                                   "    fuse = random.randint(5000, 15000)\n",
                                   "    quick = False\n    while True:\n        if button_a.was_pressed():\n"
                                   "            break\n        if button_b.was_pressed():\n            quick = True\n"
                                   "            break\n        sleep(50)\n\n    if quick:\n"
                                   "        fuse = random.randint(2000, 5000)\n    else:\n"
                                   "        fuse = random.randint(5000, 15000)\n")))],
    """
## Timing

1. 10 minutes: steps 1 and 2. Ask: why must the fuse be secret and random?
2. 20 minutes: steps 3 to 5. Step 4's `left` is the key idea: time left is the fuse minus the time gone.
3. 10 minutes: step 6. Indenting a whole block at once with Tab is a skill worth showing on the board.
4. 10 minutes: play it! Then the tests.

## Mistakes to look out for

1. `start = running_time()` before the wait for A: the time spent waiting for A counts too, so the potato can explode as soon as the game starts.
2. `while running_time() < fuse:` without `- start`: the time since the micro:bit was switched on is counted, so later rounds explode at once.
3. `sleep(left // 10)` without the `max`: the last ticks come so fast that they blur into one buzz.
4. In step 6, the explosion lines left unindented: they run once, after the first game, and never again.

## Going further

Timers like this are everywhere: the screen that switches off after a minute, a microwave, a traffic light. They all store the start time and compare it with the time now, exactly as the potato does.
""",
    words=[("running time", "`running_time()` is how many milliseconds the micro:bit has been switched on."),
           ("millisecond", "A thousandth of a second. 5000 milliseconds is 5 seconds."),
           ("animation", "Pictures shown quickly one after another, so they seem to move."),
           ("fuse", "Here, the secret random time before the potato goes off.")],
    icon="i-sparkle", result=Board("The hot potato, ready to pass.", "A micro:bit showing a lumpy potato shape",
                                   POTATO))

# ------------------------------------------------------- day 10: tug of war

TW1 = """from microbit import *

pull = 10

while True:
    display.clear()
    for x in range(5):
        display.set_pixel(x, 2, 3)
    knot = round(pull / 5)
    for y in range(1, 4):
        display.set_pixel(knot, y, 9)
    sleep(100)"""

TW2 = change(TW1, ("    sleep(100)", "    sleep(100)\n    pull = pull - button_a.get_presses() + button_b.get_presses()"))
TW3 = change(TW2, ("while True:\n", "while 0 < pull < 20:\n"),
             ("button_b.get_presses()", "button_b.get_presses()\n\nif pull <= 0:\n    display.show(Image.ARROW_W)\n"
                                        '    winner = "A"\nelse:\n    display.show(Image.ARROW_E)\n    winner = "B"\n'
                                        'sleep(1000)\ndisplay.scroll(winner + " wins!")'))
TW4 = change(TW3, ("pull = 10\n\n", 'pull = 10\n\nfor n in "321":\n    display.show(n)\n    sleep(700)\n'
                                    "button_a.get_presses()\nbutton_b.get_presses()\n\n"))
TW_ROUND = """    pull = 10
    for n in "321":
        display.show(n)
        sleep(700)
    button_a.get_presses()
    button_b.get_presses()

    while 0 < pull < 20:
        display.clear()
        for x in range(5):
            display.set_pixel(x, 2, 3)
        knot = round(pull / 5)
        for y in range(1, 4):
            display.set_pixel(knot, y, 9)
        sleep(100)
        pull = pull - button_a.get_presses() + button_b.get_presses()

    if pull <= 0:
        a_score = a_score + 1
        display.show(Image.ARROW_W)
    else:
        b_score = b_score + 1
        display.show(Image.ARROW_E)
    sleep(1000)
    display.scroll(str(a_score) + ":" + str(b_score))
"""
TW5 = ("from microbit import *\n\na_score = 0\nb_score = 0\n\nwhile a_score < 2 and b_score < 2:\n" + TW_ROUND
       + '\nif a_score == 2:\n    display.scroll("A wins!")\nelse:\n    display.scroll("B wins!")')
TW6 = change(TW5, ("from microbit import *\n", "from microbit import *\nimport music\n"),
             ("    sleep(1000)\n    display.scroll(str(a_score)",
              "    music.play(music.BA_DING)\n    sleep(1000)\n    display.scroll(str(a_score)"),
             ('\nif a_score == 2:\n', "\nmusic.play(music.POWER_UP)\nif a_score == 2:\n"))

EVERY = [100 * i for i in range(1, 400)]
B_WINS = {"until": 6000, "presses": {"b": [100 * i for i in range(1, 30)]}}
A_MATCH = {"until": 40000, "presses": {"a": EVERY}}

DAY10 = Project(
    10, "tug-of-war", "Tug of War",
    "A two player game: one player on A, one on B, pressing as fast as they can to pull the knot to their side.",
    "45 to 60 minutes",
    ["Count every press with `get_presses()`",
     "Turn a score into a position on the lights",
     "Test a number against two limits at once",
     "Play rounds until someone has won two"],
    [EDITOR, BOARD, "A friend to play against", "Day 6's project, for `set_pixel()`"],
    [
        Step("The rope and the knot",
             "Start a new project called Tug of War. The rope is the dim middle row, and the knot is a bright "
             "upright line. `pull` says where the knot is, from 0, all the way to A's side, to 20, all the way to "
             "B's. It starts at 10, the middle.\n\n"
             "There are only five columns, so `round(pull / 5)` turns 0 to 20 into a column from 0 to 4.",
             code=TW1, at=300,
             caption="The rope, with the knot in the middle."),
        Step("Pull!",
             "`button_b.get_presses()` is how many times B has been pressed since the last time you asked, so no "
             "press is missed however fast it comes. Every press of A pulls the knot one place towards A, and "
             "every press of B one place towards B.",
             code=TW2, scene={"until": 1000, "presses": {"b": [200, 300, 400, 500]}}, at=800, hi="button-b",
             caption="Four presses of B pull the knot towards B's side.",
             watch="Keep pressing one button and the program stops with *ValueError*: the knot has been pulled off "
                   "the board. The next step stops the game in time."),
        Step("A winner",
             "`while 0 < pull < 20:` keeps the game going while `pull` is between 0 and 20, so it stops as soon "
             "as one side reaches its end. After the loop, an arrow points to the winner, and their letter "
             "scrolls.",
             code=TW3, scene=B_WINS, show="ARROW_E",
             caption="B pulled the knot all the way: the arrow points to B."),
        Step("Ready, steady, go!",
             "A fair start: count down 3, 2, 1 first. `for n in \"321\"` takes each character of the string in "
             "turn. Anyone pressing early gains nothing, because the two `get_presses()` straight after the "
             "countdown throw those presses away.",
             code=TW4, scene={"until": 2500}, show="3",
             caption="3, 2, 1, then pull!"),
        Step("Best of three",
             "Now play rounds until someone has won two. `a_score` and `b_score` count the rounds each player has "
             "won, and the whole round goes inside `while a_score < 2 and b_score < 2:`. After each round, the "
             "scores scroll, such as 1:0.",
             code=TW5, scene=A_MATCH, show="A", hi="button-a",
             caption="A has won two rounds, and the match.",
             watch="Every line of the round must be indented under the new `while`. `pull = 10` goes inside it "
                   "too, so each round starts in the middle."),
        Step("Ding, and a fanfare",
             "Add sound: a ding for each round won, and a fanfare for the match.",
             code=TW6, scene=A_MATCH, show="ARROW_W",
             caption="A wins a round: the arrow points left, with a ding."),
        Step("Play a friend",
             "Send it to your micro:bit. Hold it between you, one player on A and one on B, and pull!",
             code=TW6, scene={"until": 400}, at=300, hi="send",
             caption="Send it, then challenge a friend."),
    ],
    ["The countdown shows 3, 2, 1, and early presses do not count.",
     "A pulls the knot left and B pulls it right, one place a press.",
     "The knot never leaves the board.",
     "Each round ends with an arrow to its winner, and the score scrolls.",
     "The first to win two rounds wins the match, with a fanfare."],
    [Challenge("Handicap",
               "Give a younger player a head start: B's presses count double.",
               hint="Multiply B's presses by 2: `button_b.get_presses() * 2`.",
               answer=change(TW6, ("+ button_b.get_presses()", "+ button_b.get_presses() * 2"))),
     Challenge("Long rope",
               "Make the rope longer, so a round lasts longer: `pull` goes from 0 to 40.",
               hint="Start `pull` at 20, test `0 < pull < 40`, and divide by 10 instead of 5 to find the column.",
               answer=change(TW6, ("    pull = 10\n", "    pull = 20\n"), ("    while 0 < pull < 20:\n",
                                                                            "    while 0 < pull < 40:\n"),
                             ("round(pull / 5)", "round(pull / 10)"))),
     Challenge("First to three",
               "Play first to three instead of best of three.",
               hint="The 2s in the `while` test and in `if a_score == 2` become 3s.",
               answer=change(TW6, ("while a_score < 2 and b_score < 2:", "while a_score < 3 and b_score < 3:"),
                             ("if a_score == 2:", "if a_score == 3:")))],
    """
## Timing

1. 10 minutes: step 1. Work out a few knots together: `pull` 10 is column 2, 13 is column 3, 2 is column 0.
2. 15 minutes: steps 2 and 3. Let pairs play after step 3, before the countdown is added: they soon ask for a fair start.
3. 20 minutes: steps 4 and 5. Indenting a whole round under the new `while` is the tricky part.
4. 10 minutes: steps 6 and 7, then a class tournament.

## Mistakes to look out for

1. `button_a.was_pressed()` instead of `get_presses()`: fast presses are lost, and the game feels unfair.
2. `pull + button_a...`: A pulls the wrong way. A must take away and B must add.
3. `while 0 < pull < 20` written as `while pull > 0 or pull < 20`: always true, so the game never ends and the knot runs off the board.
4. `pull = 10` left above the outer loop in step 5: every round after the first starts at an end and finishes at once.

## Going further

Two players on one device is a good way into fairness in game design. Is pressing a button fair to everyone? What else could players do, such as shaking or tilting, and how would you measure it?
""",
    words=[("get_presses", "How many times a button has been pressed since the program last asked."),
           ("round", "`round(2.8)` is 3: the nearest whole number."),
           ("condition", "A test that is true or false, such as `0 < pull < 20`."),
           ("match", "A set of rounds. Here, the first to win two rounds wins the match.")],
    icon="i-swap", result=Board("The knot in the middle of the rope, ready for a tug of war.",
                                "A micro:bit with a dim line across the middle and a bright upright knot in its "
                                "centre", "00000:00900:33933:00900:00000"))

# ------------------------------------------------- day 11: morse code machine

MC1 = """from microbit import *

dot = Image("00000:00000:00900:00000:00000")
dash = Image("00000:00000:09990:00000:00000")

while True:
    if button_a.was_pressed():
        display.show(dot)
    elif button_b.was_pressed():
        display.show(dash)
    sleep(50)"""

MC_DRAW = """code = ""

def draw():
    display.clear()
    for row in range(len(code)):
        if code[row] == ".":
            display.set_pixel(2, row, 9)
        else:
            display.set_pixel(1, row, 9)
            display.set_pixel(2, row, 9)
            display.set_pixel(3, row, 9)
"""

MC2 = """from microbit import *

""" + MC_DRAW + """
while True:
    if button_a.was_pressed():
        code = code + "."
        draw()
    elif button_b.was_pressed():
        code = code + "-"
        draw()
    sleep(50)"""

MC_FEW = """morse = {".": "E", "-": "T", "..": "I", ".-": "A", "-.": "N", "--": "M", "...": "S", "---": "O"}
"""

MC_ALL = """morse = {
    ".-": "A", "-...": "B", "-.-.": "C", "-..": "D", ".": "E", "..-.": "F",
    "--.": "G", "....": "H", "..": "I", ".---": "J", "-.-": "K", ".-..": "L",
    "--": "M", "-.": "N", "---": "O", ".--.": "P", "--.-": "Q", ".-.": "R",
    "...": "S", "-": "T", "..-": "U", "...-": "V", ".--": "W", "-..-": "X",
    "-.--": "Y", "--..": "Z",
}
"""

MC3 = change(MC2, ('code = ""\n', MC_FEW + 'code = ""\n'),
             ('        draw()\n    sleep(50)', '        draw()\n    elif accelerometer.was_gesture("shake"):\n'
                                             "        if code in morse:\n            display.show(morse[code])\n"
                                             "        else:\n            display.show(\"?\")\n"
                                             '        code = ""\n    sleep(50)'))
MC4 = change(MC3, (MC_FEW, MC_ALL))
MC5 = change(MC4, ('code = ""\n\ndef draw', 'code = ""\nmessage = ""\n\ndef draw'),
             ("        if code in morse:\n            display.show(morse[code])\n",
              '        if code == "":\n            message = message + " "\n        elif code in morse:\n'
              "            letter = morse[code]\n            message = message + letter\n"
              "            display.show(letter)\n"),
             ('        code = ""\n    sleep(50)', '        code = ""\n    elif pin_logo.is_touched():\n'
                                                '        display.scroll(message)\n        message = ""\n'
                                                "    sleep(50)"))
MC6 = change(MC5, ('        message = ""\n    sleep(50)', '        message = ""\n    if len(code) > 4:\n'
                                                       "        display.show(Image.NO)\n        sleep(500)\n"
                                                       '        display.clear()\n        code = ""\n    sleep(50)'))


def morse_presses(letters, start=300):
    """The presses and shakes that tap out some letters: A for a dot, B for a
    dash, and a shake after each letter."""
    table = {"A": ".-", "C": "-.-.", "S": "...", "O": "---"}
    a, b, shakes, t = [], [], [], start
    for letter in letters:
        for sym in table[letter]:
            (a if sym == "." else b).append(t)
            t += 150
        shakes.append(t + 100)
        t += 400
    return {"a": a, "b": b}, shakes, t


SOS_KEYS, SOS_SHAKES, SOS_END = morse_presses("SOS")
C_KEYS, C_SHAKES, C_END = morse_presses("C")

DAY11 = Project(
    11, "morse-code", "Morse Code Machine",
    "Tap out Morse code on A and B, and the micro:bit turns it into letters and spells out your message.",
    "50 to 60 minutes",
    ["Build up a string one character at a time",
     "Look things up in a **dictionary**",
     "Draw a string's characters on the lights",
     "Use the buttons, a shake and the logo for different jobs"],
    [EDITOR, BOARD, "Day 6's project, for `set_pixel()`"],
    [
        Step("Dots and dashes",
             "Start a new project called Morse Code. Morse code spells every letter with short and long signals, "
             "called dots and dashes, and was sent along telegraph wires long before phones. Here, A is a dot and "
             "B is a dash.",
             code=MC1, scene={"until": 800, "presses": {"b": [300]}}, at=500, hi="button-b",
             caption="Press B for a dash."),
        Step("Build up the code",
             "Keep the dots and dashes for the letter so far in a string, `code`: A adds a dot, written `\".\"`, "
             "and B adds a dash. `draw` shows the code, one symbol a row: a single light for a dot and three in a "
             "row for a dash. `code[row]` is the character at position `row` in the string.",
             code=MC2, scene={"until": 1000, "presses": {"a": [300], "b": [500]}}, at=800,
             caption="A dot then a dash, one to a row: the code for A."),
        Step("Look it up",
             "A **dictionary** pairs each code with its letter. `morse[\".-\"]` is `\"A\"`, and `code in morse` is "
             "`True` when the code is in the dictionary. Shake the micro:bit when a letter is finished: it shows "
             "the letter, or a question mark for a code it does not know, and starts the next letter.",
             code=MC3, scene={"until": 1500, "presses": {"a": [300], "b": [500]}, "shakes": [800]}, show="A",
             sensors=("shake",), hi="shake",
             caption="Dot, dash, shake: the letter A."),
        Step("The whole alphabet",
             "Now give the dictionary all 26 letters. Spread the pairs over several lines, with a comma after each "
             "pair: a long dictionary is much easier to check like this.",
             code=MC4, scene={"until": C_END + 800, "presses": C_KEYS, "shakes": C_SHAKES}, show="C",
             sensors=("shake",),
             caption="Dash, dot, dash, dot, shake: the letter C.",
             watch="A wrong dot or dash in the dictionary means a letter that can never be made. Check each one "
                   "against a Morse code chart."),
        Step("Spell a message",
             "Add each letter to `message`, and touch the logo to scroll the whole message. A shake with no dots "
             "or dashes at all adds a space, for the gap between words.",
             code=MC5, scene={"until": SOS_END + 4000, "presses": SOS_KEYS, "shakes": SOS_SHAKES,
                              "logo": [SOS_END + 200]}, at=SOS_END + 1750, sensors=("shake", "logo"), hi="logo",
             caption="S, O and S, then touch the logo: SOS scrolls across.",
             watch="The touch logo is only on a micro:bit V2. On a V1, use `pin0.is_touched()`: hold the GND pin "
                   "with one hand and touch pin 0 with the other."),
        Step("Too long",
             "Until now, a sixth dot or dash stopped the program with *ValueError*, because there is no sixth row "
             "to draw it on. No letter has more than four dots and dashes, so a fifth must be a mistake: show a "
             "cross, and start the letter again.",
             code=MC6, scene={"until": 2000, "presses": {"a": [300, 450, 600, 750, 900]}}, show="NO",
             caption="Five dots: that is not a letter, so a cross shows."),
        Step("Send a secret message",
             "Send it to your micro:bit. Tap out a message for a friend to read, or a word for them to guess.",
             code=MC6, scene={"until": 400}, at=300, hi="send",
             caption="Send it, then tap out a message."),
    ],
    ["A adds a dot and B a dash, drawn one to a row.",
     "A shake turns the code into its letter, or a question mark.",
     "Every letter from A to Z can be made.",
     "Touching the logo scrolls the whole message, with spaces between words.",
     "A fifth dot or dash shows a cross and starts the letter again."],
    [Challenge("Morse trainer",
               "Turn it into a trainer: it shows a random letter, you tap out its code and shake, and it shows a "
               "tick if you were right or a cross if not.",
               hint="`random.choice(letters)` picks one character from a string of the alphabet. When you shake, "
                    "`code in morse and morse[code] == target` is `True` only for the right code. Then pick and "
                    "show a new letter.",
               answer="""from microbit import *
import random

""" + MC_ALL + """letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
code = ""

def draw():
    display.clear()
    for row in range(len(code)):
        if code[row] == ".":
            display.set_pixel(2, row, 9)
        else:
            display.set_pixel(1, row, 9)
            display.set_pixel(2, row, 9)
            display.set_pixel(3, row, 9)

target = random.choice(letters)
display.show(target)

while True:
    if button_a.was_pressed():
        code = code + "."
        draw()
    elif button_b.was_pressed():
        code = code + "-"
        draw()
    elif accelerometer.was_gesture("shake"):
        if code in morse and morse[code] == target:
            display.show(Image.YES)
        else:
            display.show(Image.NO)
        sleep(1000)
        code = ""
        target = random.choice(letters)
        display.show(target)
    if len(code) > 4:
        display.show(Image.NO)
        sleep(500)
        display.clear()
        code = ""
    sleep(50)"""),
     Challenge("Hear it",
               "Beep as you tap: a short beep for a dot and a long one for a dash.",
               hint="`import music` at the top, then `music.pitch(700, 100)` for a dot and `music.pitch(700, 300)` "
                    "for a dash.",
               answer=change(MC6, ("from microbit import *\n", "from microbit import *\nimport music\n"),
                             ('        code = code + "."\n', '        code = code + "."\n        music.pitch(700, 100)\n'),
                             ('        code = code + "-"\n', '        code = code + "-"\n        music.pitch(700, 300)\n'))),
     Challenge("Radio Morse",
               "Send each letter by radio to a friend's micro:bit running the same program, which shows it.",
               hint="`import radio`, then `radio.on()` and `radio.config(group=7)`, with the same group on both "
                    "micro:bits. Send each letter with `radio.send(letter)`. In the loop, `incoming = "
                    "radio.receive()` is a letter when one has arrived, or `None`.",
               answer=change(MC6, ("from microbit import *\n", "from microbit import *\nimport radio\n\n"
                                                              "radio.on()\nradio.config(group=7)\n"),
                                  ("            display.show(letter)\n",
                                   "            display.show(letter)\n            radio.send(letter)\n"),
                                  ("    if len(code) > 4:\n", "    incoming = radio.receive()\n"
                                                             "    if incoming:\n        display.show(incoming)\n"
                                                             "    if len(code) > 4:\n")))],
    """
## Timing

1. 10 minutes: step 1, and a quick look at a Morse code chart. Everyone tries to tap their initials.
2. 15 minutes: step 2. A string is a sequence of characters: `code[0]` is its first symbol, just as with a list.
3. 20 minutes: steps 3 and 4. The dictionary is the big idea: a phone's contacts, where you look up a name and get a number, are a good comparison.
4. 10 minutes: steps 5 to 7. Pairs send each other short words to decode.

## Mistakes to look out for

1. A missing comma, colon or quote in the dictionary: *SyntaxError*, often on the line after the real mistake.
2. `morse[code]` for a code that is not in the dictionary: *KeyError*. That is why `code in morse` is checked first.
3. `code = ""` forgotten after a shake: the next letter's dots and dashes are added to the last one.
4. `draw` without its brackets: the function is named but never called, so nothing is drawn.

## Going further

Morse code is a real code that is still used: a dot and a dash are like the 0 and 1 of binary, and the most common letters, E and T, have the shortest codes, an idea that file compression uses too.
""",
    words=[("Morse code", "A way of spelling letters with short and long signals: dots and dashes."),
           ("dictionary", "Pairs of keys and values. `morse[\".-\"]` looks up the key `\".-\"` and gives `\"A\"`."),
           ("string", "Text, such as the dots and dashes so far. `code[0]` is its first character."),
           ("key", "What you look up in a dictionary. Each key has one value.")],
    icon="i-binary", result=Board("Dash, dot, dash, dot: C in Morse code.",
                                  "A micro:bit showing four rows: three lights, one, three, then one",
                                  "09990:00900:09990:00900:00000"))

MORE = [DAY7, DAY8, DAY9, DAY10, DAY11]
