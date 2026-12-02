"""Coding Club, micro:bit track: six MicroPython projects for the BBC
micro:bit, written in the micro:bit Python Editor and tried in its simulator
before they go onto a real board."""
from . import Step, Challenge, Project, Track, Microbit, Board, microbit_adv
from .runner import IMAGES

STARTER = """# Imports go at the top
from microbit import *


# Code in a 'while True:' loop repeats forever
while True:
    display.show(Image.HEART)
    sleep(1000)
    display.scroll('Hello')"""

SETUP = [
    Step("Open the micro:bit Python Editor",
         "Open **Chrome** or **Edge** and go to [python.microbit.org](https://python.microbit.org). It is free and "
         "needs no account. It opens with a short program already written, which shows a heart and then scrolls "
         "the word Hello.\n\n"
         "Your code goes in the middle. Down the left are **Reference**, **Ideas** and **API**, which are full of "
         "examples to copy, and on the right is a simulated micro:bit.",
         pic=Microbit("The editor: tabs on the left, your code in the middle, the simulator on the right.",
                      "The micro:bit Python Editor with its starter program", code=STARTER, at=400, mark=False)),
    Step("Try the simulator",
         "Press the simulator's play button. It runs the program in the editor, exactly as a real micro:bit would. "
         "You can press its A and B buttons with the mouse, and the controls under it can shake it, warm it up or "
         "shine a light on it. Press the button again to stop.",
         pic=Microbit("Press play, and the simulated micro:bit shows a heart.",
                      "The simulator running the starter program, with its play button ringed", code=STARTER,
                      at=400, hi="play", mark=False)),
    Step("Plug in your micro:bit",
         "Connect your micro:bit to the computer with its USB cable. A small yellow light on the back comes on. "
         "The cable must be a data cable: some phone charging cables only carry power, and then the computer "
         "never sees the micro:bit."),
    Step("Send a program to it",
         "Click **Send to micro:bit**. The first time, the editor shows you how to connect: choose your micro:bit "
         "in the box that pops up and click **Connect**. A few seconds later the program is running on your real "
         "micro:bit, and it stays there, even after you unplug it.",
         pic=Microbit("Send to micro:bit puts the program onto your real micro:bit.",
                      "The editor with the Send to micro:bit button ringed", code=STARTER, at=400, hi="send",
                      mark=False),
         watch="Sending this way needs Chrome or Edge. In any other browser, click **Save**, which saves a .hex "
               "file, then drag that file onto the **MICROBIT** drive, just like copying to a USB stick."),
    Step("Name and save your project",
         "Click the project name at the top to rename it. **Save** downloads your project as a .hex file, which "
         "you can open again next time with **Open…**. The editor also keeps your latest work in the browser.",
         pic=Microbit("Rename the project, then Save keeps a copy you can open again.",
                      "The editor with the Save button ringed", code=STARTER, at=400, hi="save", mark=False)),
]

# ------------------------------------------------------- day 1: hello

H1 = """from microbit import *

display.show(Image.HEART)"""

H2 = """from microbit import *

display.scroll("Hi, I am Sam")
display.show(Image.HEART)"""

H3 = """from microbit import *

display.scroll("Hi, I am Sam")
display.show(Image.HAPPY)
sleep(1000)
display.show(Image.SAD)
sleep(1000)
display.show(Image.HEART)"""

H4 = """from microbit import *

display.scroll("Hi, I am Sam")
display.show(Image.HAPPY)
sleep(1000)
display.show(Image.SAD)
sleep(1000)

while True:
    display.show(Image.HEART)
    sleep(500)
    display.show(Image.HEART_SMALL)
    sleep(500)"""

H5 = """from microbit import *

cat = Image("90009:"
            "99999:"
            "90909:"
            "99999:"
            "09990")

display.scroll("Hi, I am Sam")
display.show(Image.HAPPY)
sleep(1000)
display.show(cat)
sleep(1000)

while True:
    display.show(Image.HEART)
    sleep(500)
    display.show(Image.HEART_SMALL)
    sleep(500)"""

DAY1 = Project(
    1, "hello-microbit", "Hello micro:bit",
    "Light up a heart, scroll your name, draw your own picture and make a heart that beats forever.",
    "45 to 60 minutes",
    ["Show pictures and scroll words on the micro:bit's 25 lights", "Wait with `sleep()`",
     "Repeat forever with `while True:`", "Design your own picture, light by light"],
    ["A computer with Chrome or Edge", "A micro:bit and a USB data cable, or just the editor's simulator"],
    "The micro:bit is a tiny computer with 25 red lights, two buttons and sensors that feel movement, light and "
    "heat. Today you will make it say hello: a heart, your name, some faces, a picture you design yourself, and a "
    "heart that beats for as long as it has power.",
    [
        Step("Light up a heart",
             "Open [python.microbit.org](https://python.microbit.org), click in the code, press **Ctrl+A** to "
             "select all of the starter program and delete it. Then type this.\n\n"
             "`from microbit import *` gives you everything the micro:bit can do. `display.show(Image.HEART)` "
             "lights up a heart. Press the simulator's play button.",
             code=H1, at=400, hi="play",
             caption="Press play: the simulator shows a heart."),
        Step("Scroll your name",
             "`display.scroll` slides words across the lights, one letter at a time. Put your own name in the "
             "quotes. When it has finished scrolling, the heart comes on.",
             code=H2, show="H",
             caption="Hi, I am Sam scrolls across, starting with the H."),
        Step("Pull some faces",
             "The micro:bit has dozens of pictures built in. Show a happy face, then a sad one. `sleep(1000)` "
             "waits 1000 milliseconds, which is one second. Without it, the faces would flash past too fast to "
             "see.",
             scene={"until": 15000}, code=H3, show="HAPPY",
             caption="After your name, a happy face for one second, then a sad one.",
             tip="Picture names are in capitals: `Image.HAPPY`, `Image.SAD`, `Image.SURPRISED`, `Image.ASLEEP`. "
                 "Open **Reference** in the editor to see them all."),
        Step("A heart that beats forever",
             "Code inside `while True:` repeats forever. A big heart, half a second, a small heart, half a second, "
             "and round again: a heartbeat. Replace the last line with the loop.",
             scene={"until": 15000}, code=H4, show="HEART_SMALL",
             caption="The heart beats: big, small, big, small.",
             watch="Indent the four lines inside the loop. If they are not indented, they are not inside it."),
        Step("Draw your own picture",
             "Make a picture of your own with `Image`. Each string is one row of lights, from the top, and each "
             "number is how bright one light is: 0 is off and 9 is the brightest. The rows are on separate lines "
             "so you can see the picture in the code. Show your picture instead of the sad face.",
             scene={"until": 15000}, code=H5, show="90009:99999:90909:99999:09990",
             caption="A cat face, drawn in code."),
        Step("Send it to your micro:bit",
             "Plug in your micro:bit and click **Send to micro:bit**. Watch your name scroll past on the real "
             "thing, then the faces, then the beating heart.",
             scene={"until": 15000}, code=H5, show="HEART", hi="send",
             caption="Send to micro:bit puts the program on your real micro:bit."),
    ],
    ["Your name scrolls across the lights.", "A happy face shows for one second, then your own picture.",
     "The heart beats for as long as the micro:bit has power.", "It all works on a real micro:bit."],
    [Challenge("Dim and bright",
               "Draw a picture that uses different brightnesses, such as a sunset that fades from 9 at the bottom "
               "to 1 at the top.",
               hint="Any number from 1 to 9 is a brightness. `Image(\"11111:33333:55555:77777:99999\")` fades from "
                    "the bottom up."),
     Challenge("Clock",
               "Make the hand of a clock go round and round.",
               hint="`Image.ALL_CLOCKS` is a list of twelve clock pictures. `display.show` can show a list, one "
                    "picture after another.",
               answer="""from microbit import *

display.show(Image.ALL_CLOCKS, delay=100, loop=True)"""),
     Challenge("Initials",
               "Design your initials as two pictures, and show them one after the other, forever.",
               hint="Make two `Image`s, one for each letter, then show them in a `while True:` loop with a "
                    "`sleep` after each.")],
    """
## Timing

1. 10 minutes: open the editor and step 1. Show the simulator on the board first.
2. 25 minutes: steps 2 to 5.
3. 10 minutes: send to the micro:bits, and the tests.

## Mistakes to look out for

1. Lower case picture names, such as `Image.heart`: the program stops with an *AttributeError*. On a real micro:bit, errors scroll across the lights, and in the simulator they appear under the board.
2. A missing `from microbit import *`: a *NameError* about `display`.
3. A custom picture with a row that is not exactly five digits, or a missing colon between rows.
4. Send to micro:bit does nothing: check the browser is Chrome or Edge, and the cable is a data cable. As a fallback, **Save** the .hex file and drag it onto the MICROBIT drive.

## Equipment

One micro:bit per pair is plenty. Everything in this project also works in the simulator alone, so students without a board are never stuck.
""",
    words=[("display", "The micro:bit's 25 lights, in five rows of five."),
           ("sleep", "Wait. `sleep(1000)` waits 1000 milliseconds, which is one second."),
           ("loop", "`while True:` repeats the code inside it forever."),
           ("simulator", "A pretend micro:bit on the screen that runs your code like a real one.")],
    icon="i-sparkle", result=Board("A heart beating on a micro:bit.", "A micro:bit showing a heart", IMAGES["HEART"]))

# ------------------------------------------------- day 2: button buddy

B1 = """from microbit import *

while True:
    if button_a.is_pressed():
        display.show(Image.HAPPY)
    sleep(100)"""

B2 = """from microbit import *

while True:
    if button_a.is_pressed():
        display.show(Image.HAPPY)
    else:
        display.show(Image.ASLEEP)
    sleep(100)"""

B3 = """from microbit import *

while True:
    if button_a.is_pressed():
        display.show(Image.HAPPY)
    elif button_b.is_pressed():
        display.show(Image.SAD)
    else:
        display.show(Image.ASLEEP)
    sleep(100)"""

B4 = """from microbit import *

while True:
    if button_a.is_pressed() and button_b.is_pressed():
        display.show(Image.SURPRISED)
    elif button_a.is_pressed():
        display.show(Image.HAPPY)
    elif button_b.is_pressed():
        display.show(Image.SAD)
    else:
        display.show(Image.ASLEEP)
    sleep(100)"""

B5 = """from microbit import *

hugs = 0

while True:
    if button_a.was_pressed():
        hugs = hugs + 1
    if pin_logo.is_touched():
        display.scroll(hugs)
    elif button_a.is_pressed() and button_b.is_pressed():
        display.show(Image.SURPRISED)
    elif button_a.is_pressed():
        display.show(Image.HAPPY)
    elif button_b.is_pressed():
        display.show(Image.SAD)
    else:
        display.show(Image.ASLEEP)
    sleep(100)"""

HELD_A = {"until": 2000, "presses": {"a": [300]}}
HELD_B = {"until": 2000, "presses": {"b": [300]}}
HELD_AB = {"until": 2000, "presses": {"ab": [300]}}

DAY2 = Project(
    2, "button-buddy", "Button Buddy",
    "Make a little pet that sleeps until you press its buttons, then smiles, frowns or gasps.",
    "45 to 60 minutes",
    ["Read the A and B buttons", "Make decisions with `if`, `elif` and `else`",
     "Check two things at once with `and`", "Count with a variable"],
    ["A computer with Chrome or Edge", "A micro:bit and a USB data cable, or the simulator",
     "A micro:bit V2 for step 5, which uses the touch logo"],
    "Your micro:bit is about to become a pet. Left alone, it sleeps. Press A and it smiles, press B and it is sad, "
    "press both and it is amazed. Then it starts counting how many times you have pressed A.",
    [
        Step("Smile when A is pressed",
             "Start a new project and call it Button Buddy. `button_a.is_pressed()` is `True` while you hold "
             "button A down. The `while True:` loop checks the button ten times a second, forever. In the "
             "simulator, press A on the board with the mouse.",
             code=B1, scene=HELD_A, at=360, hi="button-a",
             caption="Hold A: a happy face."),
        Step("Asleep the rest of the time",
             "Once the face is happy, it stays happy. `else` runs when the `if` is not true, so when A is not "
             "pressed, the pet goes back to sleep.",
             code=B2, scene=HELD_A, at=1000,
             caption="Let go of A, and the pet falls asleep again."),
        Step("Sad when B is pressed",
             "`elif` means \"else if\": it is only checked when the `if` above it was false. Add one for button B.",
             code=B3, scene=HELD_B, at=360, hi="button-b",
             caption="Hold B: a sad face."),
        Step("Amazed by both",
             "`and` is true only if both sides are true. Put the check for both buttons first. If it came after "
             "the check for A on its own, pressing both would match A first, and the pet would just smile.",
             code=B4, scene=HELD_AB, at=360, pressed=("a", "b"),
             caption="Hold A and B together: a surprised face."),
        Step("Count the hugs",
             "A press of A is a hug, so count them in a variable called `hugs`. `was_pressed()` is `True` once for "
             "each press, however long it is held, which makes it right for counting. Touch the gold logo to see "
             "the count. In the simulator, click the gold logo at the top of the board.",
             code=B5, scene={"until": 5000, "presses": {"a": [300, 700, 1100]}, "logo": [1600]}, show="3",
             hi="logo",
             caption="Three hugs, then touch the logo: it scrolls 3.",
             watch="The touch logo is only on a micro:bit V2. On an older V1, use `button_b.was_pressed()` to show "
                   "the count instead, and take B's sad face out."),
        Step("Try it on the real thing",
             "Send it to your micro:bit and give it to a friend to play with. Can they work out every face without "
             "being told?",
             code=B5, scene={"until": 1000}, at=500, hi="send",
             caption="Send it to your micro:bit and pass it round."),
    ],
    ["With no buttons pressed, the pet is asleep.", "Holding A shows a happy face, and B a sad one.",
     "Holding both shows a surprised face.", "Touching the logo scrolls how many times A has been pressed."],
    [Challenge("Sound effects",
               "On a micro:bit V2, give each face a sound.",
               hint="`audio.play(Sound.HAPPY)` plays a built in sound. Use `was_pressed()` for this, so the sound "
                    "plays once per press, not ten times a second."),
     Challenge("Reaction timer",
               "Wait a random time, show a heart, and time how fast you can press A.",
               hint="`running_time()` is the number of milliseconds since the micro:bit started. Read it when the "
                    "heart appears, and again when A is pressed: the difference is your reaction time.",
               answer="""from microbit import *
import random

display.show(Image.ASLEEP)
sleep(random.randint(2000, 5000))
display.show(Image.HEART)
start = running_time()
while not button_a.is_pressed():
    sleep(1)
display.scroll(running_time() - start)"""),
     Challenge("Mood ring",
               "Each press of A changes to the next face in a list of moods, going back to the first after the "
               "last.",
               hint="Keep the faces in a list and the number of the current one in a variable. Add 1 on each press, "
                    "and use `% len(moods)` to go back to 0 at the end.")],
    """
## Timing

1. 5 minutes: recap the editor and the simulator from day 1.
2. 30 minutes: steps 1 to 4. Step 4's order question is worth stopping the class for: ask what happens if the check for both buttons comes last, then try it.
3. 15 minutes: step 5, the tests, then sending to the micro:bits.

## Mistakes to look out for

1. `elif` or `else` not lined up with its `if`: an *IndentationError*, or code that never runs.
2. Missing brackets: `button_a.is_pressed` without `()` is always true, so the pet always smiles.
3. Counting with `is_pressed()` instead of `was_pressed()`: one long press counts several times.
4. A V1 micro:bit has no touch logo, so step 5 needs the change in its "Watch out" box.

## Going further

This is selection: the program picks one path out of several. Draw the `if`, `elif`, `else` chain as a flowchart with the class, and show why its order matters.
""",
    words=[("if", "Runs code only when a condition is true."),
           ("elif", "Short for else if: checked only when everything above it was false."),
           ("else", "Runs when none of the conditions above it were true."),
           ("and", "True only when the conditions on both sides of it are true.")],
    icon="i-flow", result=Board("Button Buddy, happy because A is pressed.", "A micro:bit showing a happy face with button A pressed", IMAGES["HAPPY"], pressed=("a",)))

# ---------------------------------------------------- day 3: shake dice

FACES = """faces = [
    Image("00000:00000:00900:00000:00000"),
    Image("90000:00000:00000:00000:00009"),
    Image("90000:00000:00900:00000:00009"),
    Image("90009:00000:00000:00000:90009"),
    Image("90009:00000:00900:00000:90009"),
    Image("90009:00000:90009:00000:90009"),
]
"""

S1 = """from microbit import *

while True:
    if accelerometer.was_gesture("shake"):
        display.show(Image.SURPRISED)
    sleep(100)"""

S2 = """from microbit import *
import random

while True:
    if accelerometer.was_gesture("shake"):
        number = random.randint(1, 6)
        display.show(number)
    sleep(100)"""

S3 = """from microbit import *
import random

""" + FACES + """
while True:
    if accelerometer.was_gesture("shake"):
        number = random.randint(1, 6)
        display.show(faces[number - 1])
    sleep(100)"""

S4 = """from microbit import *
import random

""" + FACES + """
while True:
    if accelerometer.was_gesture("shake"):
        for i in range(8):
            display.show(random.choice(faces))
            sleep(80)
        number = random.randint(1, 6)
        display.show(faces[number - 1])
    sleep(100)"""

S5 = """from microbit import *
import random
import music

""" + FACES + """
display.show(Image.SQUARE_SMALL)

while True:
    if accelerometer.was_gesture("shake"):
        for i in range(8):
            display.show(random.choice(faces))
            sleep(80)
        number = random.randint(1, 6)
        display.show(faces[number - 1])
        music.play(music.BA_DING)
    sleep(100)"""

SHAKE = {"until": 1600, "shakes": [300]}

DAY3 = Project(
    3, "shake-dice", "Shake Dice",
    "Turn the micro:bit into a dice: shake it, watch it roll, and see where it lands.",
    "45 to 60 minutes",
    ["Sense movement with the accelerometer", "Pick random numbers with `random.randint()`",
     "Keep pictures in a list and pick one by its number", "Animate with a `for` loop"],
    ["A computer with Chrome or Edge", "A micro:bit and a USB data cable, or the simulator",
     "Optional: a battery pack, so the dice works away from the computer"],
    "Board games need dice, and your micro:bit can be one. It feels you shake it, spins through a few faces, then "
    "lands on a random number with a ding. Fair, fast and impossible to lose under the sofa.",
    [
        Step("Feel a shake",
             "Start a new project called Shake Dice. The **accelerometer** senses movement. "
             "`accelerometer.was_gesture(\"shake\")` is `True` if the micro:bit has been shaken since the last "
             "time you asked. In the simulator, choose **shake** under **Accelerometer** and send the gesture.",
             code=S1, scene=SHAKE, at=600, sensors=("shake",), hi="shake",
             caption="Send a shake: the micro:bit looks surprised."),
        Step("Roll a number",
             "`import random` brings in Python's random numbers, and `random.randint(1, 6)` picks a whole number "
             "from 1 to 6, just like a dice. Show it instead of the face.",
             code=S2, scene=SHAKE, at=600, sensors=("shake",),
             caption="Each shake shows a number from 1 to 6."),
        Step("Real dice faces",
             "Dice show dots, not digits. Put six pictures of dots in a list called `faces`. Lists count from 0, "
             "so the face for 1 is `faces[0]`, and the face for any `number` is `faces[number - 1]`.",
             code=S3, scene=SHAKE, at=600, sensors=("shake",),
             caption="Now the dice shows dots."),
        Step("Make it roll",
             "Before the real number, flash eight random faces, 80 milliseconds each, so the dice looks as if it "
             "is tumbling. `random.choice(faces)` picks any item from the list.",
             code=S4, scene=SHAKE, at=500, sensors=("shake",),
             caption="Shake, and the faces tumble before the dice lands."),
        Step("Ready, roll, ding!",
             "Show a small square while the dice waits to be shaken, and play a ding when it lands. "
             "`import music` brings in the micro:bit's sounds.",
             code=S5, scene=SHAKE, at=1500, sensors=("shake",),
             caption="It lands, with a ding.",
             tip="A micro:bit V2 has a speaker built in. A V1 needs headphones or a small speaker clipped to pin 0 "
                 "and GND."),
        Step("Roll the real thing",
             "Send it to your micro:bit and play a game with a friend. With a battery pack, the dice works away "
             "from the computer.",
             code=S5, scene={"until": 400}, at=300, hi="send",
             caption="Send it, then shake your real micro:bit."),
    ],
    ["A small square shows until the micro:bit is shaken.", "Every shake tumbles through faces, then lands on one.",
     "Every number from 1 to 6 comes up if you roll enough times.", "A ding plays when the dice lands."],
    [Challenge("Rock, paper, scissors",
               "Make a shake pick rock, paper or scissors, each as a picture you design.",
               hint="Make three `Image`s and put them in a list. On a shake, show `random.choice()` of the list.",
               answer="""from microbit import *
import random

rock = Image("00000:09990:99999:09990:00000")
paper = Image("99999:90009:90009:90009:99999")
scissors = Image("99009:99090:00900:99090:99009")
hands = [rock, paper, scissors]

while True:
    if accelerometer.was_gesture("shake"):
        display.show(random.choice(hands))
    sleep(100)"""),
     Challenge("Two dice",
               "Roll two numbers and scroll their total.",
               hint="Roll `a` and `b` with two calls to `random.randint(1, 6)`, then `display.scroll(a + b)`."),
     Challenge("Secret cheat",
               "If button A is held down during the shake, always roll a 6. Do not tell anyone!",
               hint="Before you show the face: `if button_a.is_pressed():` then `number = 6`.")],
    """
## Timing

1. 15 minutes: steps 1 and 2.
2. 20 minutes: steps 3 and 4. The list index (`number - 1`) is the tricky idea: write the list on the board with its numbers 0 to 5 underneath.
3. 15 minutes: step 5, sending, the tests, and a quick game.

## Mistakes to look out for

1. `faces[number]` instead of `faces[number - 1]`: a 6 crashes with *IndexError*, and a 1 shows two dots.
2. A missing comma between the pictures in the list.
3. `import random` forgotten: a *NameError*.
4. No sound on a V1 micro:bit, which has no speaker.

## Going further

Is the dice fair? Roll 60 times and tally the results as a class. Then compare with what probability says to expect, about 10 of each.
""",
    words=[("accelerometer", "A sensor that feels movement, tilting and shaking."),
           ("random", "Unpredictable. `random.randint(1, 6)` could be any whole number from 1 to 6."),
           ("list", "Many values in one variable. The first item is number 0."),
           ("animation", "Pictures shown quickly one after another, so they seem to move.")],
    icon="i-shuffle", result=Board("The dice has landed on five.", "A micro:bit showing the five dots of a dice", "90009:00000:00900:00000:90009"))

# --------------------------------------------------- day 4: music maker

TWINKLE = """twinkle = ["C4:4", "C4:4", "G4:4", "G4:4", "A4:4", "A4:4", "G4:8",
           "F4:4", "F4:4", "E4:4", "E4:4", "D4:4", "D4:4", "C4:8"]
"""

M1 = """from microbit import *
import music

display.show(Image.MUSIC_QUAVERS)
music.play(music.ENTERTAINER)"""

M2 = """from microbit import *
import music

""" + TWINKLE + """
while True:
    if button_a.was_pressed():
        music.play(twinkle)
    sleep(10)"""

M3 = """from microbit import *
import music

""" + TWINKLE + """
while True:
    if button_a.was_pressed():
        display.show(Image.MUSIC_QUAVERS)
        music.play(twinkle)
        display.clear()
    sleep(10)"""

M4 = """from microbit import *
import music

""" + TWINKLE + """
while True:
    if button_a.was_pressed():
        display.show(Image.MUSIC_QUAVERS)
        music.play(twinkle)
        display.clear()
    elif button_b.is_pressed():
        display.show(Image.MUSIC_CROTCHET)
        music.pitch(accelerometer.get_x() + 1100, 50)
    else:
        display.clear()
    sleep(10)"""

M5 = """from microbit import *
import music

""" + TWINKLE + """
while True:
    if button_a.was_pressed():
        display.show(Image.MUSIC_QUAVERS)
        music.play(twinkle)
        display.clear()
    elif button_b.is_pressed():
        display.show(Image.MUSIC_CROTCHET)
        music.pitch(accelerometer.get_x() + 1100, 50)
    elif accelerometer.was_gesture("shake"):
        display.show(Image.SURPRISED)
        music.play(music.POWER_UP)
    else:
        display.clear()
    sleep(10)"""

DAY4 = Project(
    4, "music-maker", "Music Maker",
    "Play a tune you write note by note, then bend the pitch by tilting the micro:bit, like a real instrument.",
    "45 to 60 minutes",
    ["Play the built in tunes", "Write a tune as a list of notes",
     "Change a sound's pitch with a sensor", "Add sound effects to events"],
    ["A computer with Chrome or Edge", "A micro:bit V2, which has a speaker, or a V1 with headphones",
     "The simulator plays sound through the computer's speakers"],
    "Today the micro:bit makes music. You will play a famous tune, write your own note by note, and turn the "
    "micro:bit into an instrument that you play by tilting it from side to side.",
    [
        Step("Play a tune",
             "Start a new project called Music Maker. `import music` brings in the micro:bit's music, and it knows "
             "plenty of tunes already. Play one, with a music picture while it plays. Turn your speakers up and "
             "press play in the simulator.",
             code=M1, at=400,
             caption="A music picture while the tune plays.",
             tip="A micro:bit V2 plays sound from its own speaker. A V1 needs headphones or a speaker clipped to "
                 "pin 0 and GND."),
        Step("Write your own tune",
             "A tune is a list of notes. Each note is a letter, the octave and how long it lasts: `\"G4:8\"` is a G "
             "that lasts twice as long as `\"G4:4\"`. This is Twinkle Twinkle Little Star. It plays each time you "
             "press A. Replace the two lines that played the tune at the start.",
             code=M2, scene={"until": 900, "presses": {"a": [300]}}, at=800, hi="button-a",
             caption="Press A to hear Twinkle Twinkle."),
        Step("Show the music",
             "Show the music picture while the tune plays, then clear the lights.",
             code=M3, scene={"until": 1200, "presses": {"a": [300]}}, at=1000,
             caption="The music picture shows while Twinkle Twinkle plays."),
        Step("Tilt to play",
             "Now make an instrument. While B is held, `accelerometer.get_x()` measures the tilt from side to "
             "side: 0 when the micro:bit is level, up to about 1024 when it is tipped right, and below zero when it "
             "is tipped left, down to about 1024 below zero. Adding 1100 turns that into a pitch "
             "from very low to very high, and `music.pitch` plays it for 50 milliseconds, again and again as the "
             "loop goes round. In the simulator, hold B and slide the **x** control under **Accelerometer**.",
             code=M4, scene={"until": 900, "presses": {"b": [300]}, "tilt": [(0, 500, 0)]}, at=360,
             sensors=("tilt",), values={"x": 500}, pressed=("b",),
             caption="Hold B and tilt: the more you tip it right, the higher the note."),
        Step("Shake for a surprise",
             "Add a sound effect: a shake plays the built in power up sound.",
             code=M5, scene={"until": 900, "shakes": [300]}, at=600, sensors=("shake",), hi="shake",
             caption="Shake it for a power up sound."),
        Step("Play the real thing",
             "Send it to your micro:bit. Practise Twinkle Twinkle on the tilt instrument, then play a duet with a "
             "friend: one presses A for the tune, the other tilts along.",
             code=M5, scene={"until": 400}, at=300, hi="send",
             caption="Send it, then play your micro:bit like an instrument."),
    ],
    ["A plays your Twinkle Twinkle, with the music picture.", "Holding B and tilting changes the pitch.",
     "A shake plays the power up sound.", "The lights are clear when nothing is playing."],
    [Challenge("Your own song",
               "Write a different tune, such as Happy Birthday, and play it on button A instead.",
               hint="Notes are A to G with an octave number, such as `\"C4:4\"`. `\"R:4\"` is a rest, a silent "
                    "note. Hum the tune and work out each note."),
     Challenge("Speed it up",
               "Make Twinkle Twinkle play twice as fast.",
               hint="`music.set_tempo(bpm=240)` doubles the speed, from the normal 120 beats a minute."),
     Challenge("Siren",
               "Make a siren that slides up and down on its own while the logo is touched.",
               hint="A `for` loop can count up through pitches: `for freq in range(880, 1760, 16):` then "
                    "`music.pitch(freq, 6)`. Then count back down.")],
    """
## Timing

1. 10 minutes: step 1. Warn students about volume first.
2. 20 minutes: steps 2 and 3. Letting them choose their own tune is a good stretch.
3. 20 minutes: steps 4 to 6.

## Practical points

1. A room of micro:bit speakers is loud. Agree a signal for silence, and try one table at a time.
2. A V1 micro:bit has no speaker: headphones with crocodile clips on pin 0 and GND work well.
3. The simulator plays through the computer's speakers or headphones.

## Mistakes to look out for

1. A note written as `"C4 4"` or `"C4;4"` instead of `"C4:4"`.
2. `music.play` waits until the tune ends, so the buttons do nothing while it plays. That is expected, and a good talking point.
3. A missing comma in the list of notes joins two notes together.
""",
    words=[("pitch", "How high or low a sound is, measured in hertz: vibrations a second."),
           ("tempo", "How fast music plays, in beats a minute."),
           ("octave", "The number after a note's letter: C5 is one octave higher than C4."),
           ("sensor", "Something that measures the world around it, such as the accelerometer.")],
    icon="i-sound", result=Board("Music Maker, playing a tune.", "A micro:bit showing two music notes", IMAGES["MUSIC_QUAVERS"]))

# ------------------------------------------------ day 5: weather station

W_IMAGES = """sun = Image("90909:"
            "09990:"
            "99999:"
            "09990:"
            "90909")

snow = Image("00500:"
             "50505:"
             "05550:"
             "50505:"
             "00500")
"""

W1 = """from microbit import *

while True:
    if button_a.was_pressed():
        display.scroll(temperature())
    sleep(100)"""

W2 = """from microbit import *

while True:
    if button_a.was_pressed():
        display.scroll(str(temperature()) + "C")
    sleep(100)"""

W3 = """from microbit import *

while True:
    if button_a.was_pressed():
        display.scroll(str(temperature()) + "C")
    if button_b.was_pressed():
        display.scroll(display.read_light_level())
    sleep(100)"""

W4 = """from microbit import *

""" + W_IMAGES + """
while True:
    if button_a.was_pressed():
        display.scroll(str(temperature()) + "C")
    if button_b.was_pressed():
        display.scroll(display.read_light_level())
    temp = temperature()
    if temp > 24:
        display.show(sun)
    elif temp < 18:
        display.show(snow)
    else:
        display.show(Image.HAPPY)
    sleep(500)"""

W5 = """from microbit import *

""" + W_IMAGES + """
all_on = Image("99999:99999:99999:99999:99999")

while True:
    if button_a.was_pressed():
        display.scroll(str(temperature()) + "C")
    if button_b.was_pressed():
        display.scroll(display.read_light_level())
    temp = temperature()
    if display.read_light_level() < 30:
        display.show(all_on)
    elif temp > 24:
        display.show(sun)
    elif temp < 18:
        display.show(snow)
    else:
        display.show(Image.HAPPY)
    sleep(500)"""

DAY5 = Project(
    5, "weather-station", "Weather Station",
    "Measure the temperature and the light, show a sun or a snowflake, and switch on a night light in the dark.",
    "45 to 60 minutes",
    ["Read the temperature and light level sensors", "Turn numbers into text with `str()`",
     "Compare readings with `>` and `<`", "Make the micro:bit react to the world on its own"],
    ["A computer with Chrome or Edge", "A micro:bit and a USB data cable, or the simulator"],
    "The micro:bit can feel how warm it is and how bright the room is. Today you will turn it into a weather "
    "station: it tells you the temperature and the light level, shows a sun when it is warm and a snowflake when "
    "it is cold, and lights up like a night light when the room goes dark.",
    [
        Step("Take the temperature",
             "Start a new project called Weather Station. `temperature()` reads the micro:bit's thermometer, in "
             "degrees Celsius. Press A to scroll it. In the simulator, the **Temperature** control sets how warm "
             "the pretend micro:bit is.",
             code=W1, scene={"until": 2000, "presses": {"a": [200]}, "temp": 21}, show="2", sensors=("temp",),
             hi="button-a",
             caption="Press A: it scrolls 21, the temperature."),
        Step("Add the units",
             "A temperature needs its units. To join a number to some text with `+`, turn the number into text "
             "first with `str()`.",
             code=W2, scene={"until": 2500, "presses": {"a": [200]}, "temp": 21}, show="C", sensors=("temp",),
             caption="Now it scrolls 21C.",
             watch="Without `str()`, the program stops with a *TypeError*: Python cannot add a number to text."),
        Step("Measure the light",
             "`display.read_light_level()` measures how bright it is, from 0 in the dark to 255 in bright light. "
             "Press B to scroll it.",
             code=W3, scene={"until": 2000, "presses": {"b": [200]}, "light": 120}, show="1", sensors=("light",),
             hi="button-b",
             caption="Press B: it scrolls the light level, 120.",
             tip="The micro:bit measures light with its own lights, used backwards as sensors."),
        Step("Sunny or snowy?",
             "Now the station reports the weather by itself. Every half a second it reads the temperature: above "
             "24 degrees it shows a sun, below 18 a snowflake, and in between a happy face. Draw the sun and "
             "snowflake pictures at the top.",
             code=W4, scene={"until": 900, "temp": 28}, at=600, sensors=("temp",), hi="temp",
             caption="Slide the temperature up to 28: a sun."),
        Step("A night light",
             "When the room goes dark, light every light. Check the light level first, so the night light wins "
             "over the weather pictures.",
             code=W5, scene={"until": 900, "light": 10, "temp": 21}, at=600, sensors=("light", "temp"), hi="light",
             caption="Slide the light level right down: every light comes on."),
        Step("Test it for real",
             "Send it to your micro:bit. Hold it in your hands for a minute to warm it up. Then cover it with your "
             "hand to make it dark.",
             code=W5, scene={"until": 900, "temp": 21}, at=600, hi="send",
             caption="Send it, then warm it in your hands or cover it up.",
             tip="The micro:bit measures the temperature of its own processor, so it often reads a degree or two "
                 "warmer than the room."),
    ],
    ["A scrolls the temperature with a C after it.", "B scrolls the light level.",
     "Warm: a sun. Cold: a snowflake. In between: a happy face.", "In the dark, every light comes on."],
    [Challenge("Fahrenheit",
               "Show the temperature in Fahrenheit too, on button B held with A.",
               hint="Fahrenheit is Celsius × 9 ÷ 5 + 32: `temperature() * 9 / 5 + 32`."),
     Challenge("Warm or cold alarm",
               "Play a sound when it gets too hot, as a fridge alarm would.",
               hint="Inside the hot branch, `music.play(music.BA_DING)`. Do not forget `import music`."),
     Challenge("Light meter",
               "Show the light level as a bar: one row lit for dim light, all five rows for bright light.",
               hint="`rows = display.read_light_level() // 51` gives a number from 0 to 5. Light that many rows "
                    "from the bottom with `display.set_pixel()` in two loops.")],
    """
## Timing

1. 15 minutes: steps 1 and 2. The `str()` error is worth letting students hit on purpose.
2. 20 minutes: steps 3 to 5.
3. 15 minutes: step 6 and the tests. Hands warm the micro:bit faster than you might think.

## Mistakes to look out for

1. `display.scroll(temperature() + "C")`: a *TypeError*, which step 2 explains.
2. `temperature` without brackets shows nothing useful: it is the function itself, not a reading.
3. The night light flickers if the light level is close to 30: try a lower number, or hold a hand right over it.
4. The order of the `if` and `elif` checks decides what wins: the night light must come first.

## Going further

A real weather station logs readings over time. The micro:bit V2 can save data with its data logging feature (`import log`), a good extension for a keen pair.
""",
    words=[("temperature", "How hot or cold something is, measured here in degrees Celsius."),
           ("light level", "How bright it is, from 0 in the dark to 255 in bright light."),
           ("str()", "Turns a number into text, so it can be joined to other text."),
           ("threshold", "The value that decides a change, such as 24 degrees for the sun.")],
    icon="i-sun", result=Board("Warm today: the weather station shows a sun.", "A micro:bit showing a sun", "90909:09990:99999:09990:90909"))

# ---------------------------------------------- day 6: catch the star

G1 = """from microbit import *

player = 2

while True:
    display.clear()
    display.set_pixel(player, 4, 9)
    sleep(100)"""

G2 = """from microbit import *

player = 2

while True:
    if button_a.was_pressed() and player > 0:
        player = player - 1
    if button_b.was_pressed() and player < 4:
        player = player + 1

    display.clear()
    display.set_pixel(player, 4, 9)
    sleep(100)"""

G3 = """from microbit import *
import random

player = 2
star_x = random.randint(0, 4)
star_y = 0
tick = 0

while True:
    if button_a.was_pressed() and player > 0:
        player = player - 1
    if button_b.was_pressed() and player < 4:
        player = player + 1

    tick = tick + 1
    if tick == 5:
        tick = 0
        star_y = star_y + 1
        if star_y == 4:
            star_x = random.randint(0, 4)
            star_y = 0

    display.clear()
    display.set_pixel(player, 4, 9)
    display.set_pixel(star_x, star_y, 5)
    sleep(100)"""

G4 = """from microbit import *
import random

player = 2
star_x = random.randint(0, 4)
star_y = 0
tick = 0
score = 0

while True:
    if button_a.was_pressed() and player > 0:
        player = player - 1
    if button_b.was_pressed() and player < 4:
        player = player + 1

    tick = tick + 1
    if tick == 5:
        tick = 0
        star_y = star_y + 1
        if star_y == 4:
            if star_x == player:
                score = score + 1
            star_x = random.randint(0, 4)
            star_y = 0

    display.clear()
    display.set_pixel(player, 4, 9)
    display.set_pixel(star_x, star_y, 5)
    sleep(100)"""

G5 = """from microbit import *
import random

player = 2
star_x = random.randint(0, 4)
star_y = 0
tick = 0
score = 0
lives = 3

while lives > 0:
    if button_a.was_pressed() and player > 0:
        player = player - 1
    if button_b.was_pressed() and player < 4:
        player = player + 1

    tick = tick + 1
    if tick == 5:
        tick = 0
        star_y = star_y + 1
        if star_y == 4:
            if star_x == player:
                score = score + 1
            else:
                lives = lives - 1
            star_x = random.randint(0, 4)
            star_y = 0

    display.clear()
    display.set_pixel(player, 4, 9)
    display.set_pixel(star_x, star_y, 5)
    sleep(100)

display.show(Image.SKULL)
sleep(1000)
display.scroll("Score: " + str(score))"""

G6 = """from microbit import *
import random

player = 2
star_x = random.randint(0, 4)
star_y = 0
tick = 0
score = 0
lives = 3
speed = 5

while lives > 0:
    if button_a.was_pressed() and player > 0:
        player = player - 1
    if button_b.was_pressed() and player < 4:
        player = player + 1

    tick = tick + 1
    if tick >= speed:
        tick = 0
        star_y = star_y + 1
        if star_y == 4:
            if star_x == player:
                score = score + 1
                if speed > 2:
                    speed = speed - 1
            else:
                lives = lives - 1
            star_x = random.randint(0, 4)
            star_y = 0

    display.clear()
    display.set_pixel(player, 4, 9)
    display.set_pixel(star_x, star_y, 5)
    sleep(100)

display.show(Image.SKULL)
sleep(1000)
display.scroll("Score: " + str(score))"""

DAY6 = Project(
    6, "catch-the-star", "Catch the Star",
    "Program a real game: move left and right with the buttons to catch the falling stars before you run out "
    "of lives.",
    "50 to 60 minutes",
    ["Light single lights with `set_pixel()`", "Move a player and keep it on the board",
     "Use variables for the game's score, lives and speed", "End a game with a `while` loop's condition"],
    ["A computer with Chrome or Edge", "A micro:bit and a USB data cable, or the simulator",
     "Days 2 and 3, for buttons and random numbers"],
    "Stars fall from the top of the micro:bit, one at a time. Your player is the bright light at the bottom. "
    "Press A and B to move left and right, and catch each star before it lands. Miss three and the game is over, "
    "and every catch makes the stars fall faster.",
    [
        Step("Put the player on the board",
             "Start a new project called Catch the Star. `display.set_pixel(x, y, 9)` lights one light at "
             "brightness 9. `x` counts the columns from 0 on the left to 4 on the right, and `y` counts the rows "
             "from 0 at the top to 4 at the bottom. The player starts in the middle of the bottom row.",
             code=G1, at=400,
             caption="The player: one bright light in the middle of the bottom row."),
        Step("Move left and right",
             "A moves the player left by taking 1 from `player`, and B moves it right by adding 1. `player > 0` "
             "stops it going off the left edge, and `player < 4` stops it going off the right.",
             code=G2, scene={"until": 1500, "presses": {"b": [300, 700]}}, at=1000, hi="button-b",
             caption="Press B twice: the player moves to the right edge, and no further."),
        Step("A falling star",
             "The star has its own x and y. The loop runs ten times a second, which is too fast for a star, so "
             "`tick` counts the loops, and the star moves down a row every fifth one. When it reaches the bottom, "
             "a new star starts at the top, in a random column. The star is dimmer than the player, at 5.",
             code=G3, at=1300,
             caption="A dim star falls towards the bright player."),
        Step("Catch it!",
             "When the star reaches the bottom row, check whether it is in the same column as the player. If it "
             "is, that is a catch: add 1 to `score`.",
             code=G4, at=1700,
             caption="The star is right above the player, so this one will be caught."),
        Step("Three lives",
             "Now the game can end. Every miss costs one of three lives, and the loop changes to "
             "`while lives > 0:`, so it stops when the lives run out. After the loop, show a skull, then scroll "
             "the score.",
             code=G5, scene={"until": 20000}, show="SKULL",
             caption="Three misses, and the game is over."),
        Step("Faster and faster",
             "Make it harder as you get better. `speed` is how many loops the star waits between rows. Every catch "
             "takes 1 off it, down to 2, so the stars fall faster and faster. The test becomes `tick >= speed`.",
             code=G6, scene={"until": 1200}, at=1100,
             caption="Each catch makes the next star fall faster."),
        Step("Play the real thing",
             "Send it to your micro:bit and play. What is your best score? Challenge a friend to beat it.",
             code=G6, scene={"until": 400}, at=300, hi="send",
             caption="Send it, then play Catch the Star on your micro:bit."),
    ],
    ["The player moves with A and B and never leaves the board.", "Stars fall one row at a time, from a random column.",
     "Catching a star adds to the score, and the stars fall faster.", "Three misses end the game, then the score scrolls."],
    [Challenge("Lives left",
               "Show how many lives are left: blink the lives as lights along the top row whenever one is lost.",
               hint="After `lives = lives - 1`, clear the display, light `lives` pixels in row 0 with a `for` loop, "
                    "and `sleep(500)`."),
     Challenge("Two stars",
               "Have two stars falling at once.",
               hint="Give the second star its own `star2_x` and `star2_y`, and copy the code that moves and checks "
                    "the first star."),
     Challenge("High score",
               "Play again after game over, and remember the best score.",
               hint="Put the whole game inside another `while True:` loop. Keep `best` outside it, and after each "
                    "game, `if score > best: best = score`.")],
    """
## Timing

1. 15 minutes: steps 1 and 2. Draw the 5 by 5 grid with its x and y numbers on the board.
2. 20 minutes: steps 3 and 4. The `tick` counter is the tricky part: compare it with counting seconds on a clock.
3. 15 minutes: steps 5 to 7. Leave time to play!

## Mistakes to look out for

1. `set_pixel(4, 2, 9)` instead of `set_pixel(2, 4, 9)`: x comes first, then y.
2. A player that wraps off the edge: check the `player > 0` and `player < 4` tests.
3. `while lives > 0:` with lives never going down, because the `else` is lined up with the wrong `if`.
4. A star that never moves: `tick == 5` with `tick` reset in the wrong place.

## Going further

This is a game loop: read the input, update the game, draw it, wait, repeat. Every video game works this way, many times a second.
""",
    words=[("pixel", "One light on the micro:bit's display."),
           ("coordinates", "x across, from 0 to 4, then y down, from 0 to 4."),
           ("game loop", "Read the buttons, update the game, draw it, wait, and repeat."),
           ("variable", "A named value that changes as the game goes on, such as `score`.")],
    icon="i-star", result=Board("A star falls towards the player.", "A micro:bit with a dim star near the top and the bright player at the bottom", "00000:00050:00000:00000:00900"))

TRACK = Track(
    "microbit", "BBC micro:bit", "micro:bit",
    "Program the micro:bit's lights, buttons, sensors and speaker in MicroPython: a beating heart, a pet, a dice, "
    "an instrument, a weather station and a game, then three advanced games, one played by radio.",
    "Six projects for the BBC micro:bit, a tiny computer with 25 lights, two buttons, a speaker and sensors for "
    "movement, light and temperature. You write real Python in the free micro:bit Python Editor and try it in "
    "the simulator, then send it to a micro:bit and hold it in your hand. Then three advanced projects make "
    "complete games: a snake that grows, a tower of falling blocks, and a duel between two micro:bits by radio.",
    "i-cpu", "The micro:bit Python Editor in Chrome or Edge, free at python.microbit.org",
    "https://python.microbit.org",
    SETUP,
    """
## Before the first session

1. Open [python.microbit.org](https://python.microbit.org) on a club computer in **Chrome** or **Edge**, to check it is not blocked by the school's filter. Sending straight to a micro:bit needs one of these two browsers.
2. Check each micro:bit's USB cable carries data: plug it in and look for a MICROBIT drive.
3. A micro:bit V2 is best: it has a speaker, a microphone and a touch logo. A V1 does everything except the sounds and day 2's logo, which have notes saying what to do instead.
4. No micro:bits at all? Every project works in the editor's simulator.

## How the six projects build up

Day 1 is sequence and loops, day 2 selection with the buttons, day 3 random numbers and lists, day 4 sound and a sensor, day 5 more sensors and comparisons, and day 6 puts it all together in a game.

## The advanced projects

Pixel Snake, Sky Stacker and Radio Duel are bigger games, each two or three sessions long, for students who have finished the six or for a second half term. Pixel Snake is the best one to start with: it introduces lists of pairs, functions and `global`, which the other two reuse. Sky Stacker adds a list of lists and a little animation. Radio Duel needs two micro:bits, so pairs play each other; give every pair its own radio group. With no micro:bits, every step works in the simulator, whose Radio panel plays the other micro:bit.
""",
    [DAY1, DAY2, DAY3, DAY4, DAY5, DAY6] + microbit_adv.ADVANCED,
    ["A computer with Chrome or Edge (for sending programs to the micro:bit)",
     "A micro:bit (V2 is best) and a USB data cable, one per pair",
     "No micro:bit? The editor's simulator runs every project", "No account needed"],
    "microbit", "#5B3FA8", showcase=0)
