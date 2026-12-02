"""Coding Club, mobile apps track: six apps in MIT App Inventor, built by
dragging components onto a phone screen and snapping blocks together, then
tested on a real phone or tablet with the MIT AI2 Companion app."""
from . import Step, Challenge, Project, Track, AppScreen, apps_adv
from .ai import (App, when, set_, get, call, text, num, boolean, join, rand_int, rand_item, make_list,
                 select_item, length, global_, getg, getp, setg, if_, compare, text_compare, add, colour, proc, callp)


def events(comp, names, params=None):
    """A component's drawer: its event blocks, as the flyout lists them."""
    return [when(comp, n, params=(params or {}).get(n, ())) for n in names]


BUTTON_EVENTS = ["Click", "GotFocus", "LongClick", "LostFocus"]

# --------------------------------------------------------------- setting up

_empty = App("TalkBack")

SETUP = [
    Step("Open App Inventor",
         "Go to [ai2.appinventor.mit.edu](https://ai2.appinventor.mit.edu) and sign in with a Google account, such "
         "as your school one.\n\n"
         "No Google account? Go to [code.appinventor.mit.edu](https://code.appinventor.mit.edu) and choose "
         "**Continue Without An Account**. App Inventor gives you a **revisit code**: write it down somewhere "
         "safe, because it is the only way back to your projects."),
    Step("Start a new project",
         "Click **Projects**, then **Start new project**. Type a name with no spaces, such as `TalkBack`, and "
         "click **OK**.",
         pics=[AppScreen("projects", "Projects, then Start new project.", "The Projects menu with Start new project "
                         "ringed"),
               AppScreen("new", "Type a name with no spaces (1), then OK (2).", "The new project box with TalkBack "
                         "typed in", name="TalkBack")]),
    Step("The Designer",
         "A new project opens in the **Designer**, where you design how the app looks.\n\n"
         "1. The **Palette** holds the components: buttons, labels, pictures, sensors and more.\n"
         "2. The **Viewer** shows the phone's screen. Drag components from the Palette onto it.\n"
         "3. **Components** lists everything in your app. Click one to choose it.\n"
         "4. **Properties** are the settings of the chosen component, such as its text, size and colour.",
         pic=_empty.designer("The Designer's four parts: Palette, Viewer, Components and Properties.",
                             "The App Inventor Designer with its four panels numbered",
                             select="Screen1", hi="pane-palette,pane-viewer,pane-comps,pane-props")),
    Step("The Blocks editor",
         "Click **Blocks** at the top right to switch to the **Blocks** editor, where you make the app work. The "
         "drawers on the left hold the blocks: drawers for maths, text, lists and more at the top, and a drawer "
         "for each component in your app. Click a drawer, then drag a block into the space on the right. "
         "**Designer** takes you back.",
         pic=_empty.blocks_editor("Click Blocks to switch to the Blocks editor.",
                                  "The App Inventor Blocks editor with the Blocks button ringed", hi="blocks")),
    Step("Get the Companion app",
         "To try your app on a phone or tablet, install the free **MIT AI2 Companion** app from the Google Play "
         "Store (Android) or the App Store (iPhone and iPad).",
         pic=AppScreen("companion", "The MIT AI2 Companion app, ready to connect.",
                       "The MIT AI2 Companion app on a phone")),
    Step("Connect your phone",
         "In App Inventor, click **Connect**, then **AI Companion**. A box appears with a QR code and a six letter "
         "code. Open the Companion app on your phone and tap **scan QR code**, or type the six letters and tap "
         "**connect with code**. Your app appears on the phone, and from now on it changes the moment you change "
         "it on the computer.",
         pics=[AppScreen("connect", "Connect, then AI Companion.", "The Connect menu with AI Companion ringed"),
               AppScreen("qr", "Scan this code with the Companion, or type the six letters.",
                         "The Connect to Companion box with a QR code and the code gdmrfa", code="gdmrfa"),
               AppScreen("companion", "Type the code and tap connect with code, or scan the QR code.",
                         "The Companion app with the code gdmrfa typed in", code="gdmrfa")],
         watch="The phone and the computer must be on the same WiFi network. If the school's network blocks it, "
               "ask your teacher about the emulator or a USB cable, under the same **Connect** menu."),
    Step("Your work saves itself",
         "App Inventor saves your project as you work. To keep a copy of your own, click **Projects**, then "
         "**Export selected project (.aia) to my computer**. On Android, **Build** makes an app you can install "
         "and keep on the phone.",
         pic=AppScreen("projects", "Export selected project keeps a copy on your computer.",
                       "The Projects menu with Export selected project ringed", hi="export")),
]

# ---------------------------------------------------------- day 1: talk back

a = App("TalkBack")
d1 = []
d1.append(Step("Start the project",
               "Open App Inventor, click **Projects**, then **Start new project**, and call it `TalkBack`.",
               pic=AppScreen("new", "Call the project TalkBack, then click OK.", "The new project box with TalkBack "
                             "typed in", name="TalkBack")))
a.set("Screen1", Title="Talk Back", AlignHorizontal="Center : 3")
d1.append(Step("Set up the screen",
               "Click **Screen1** in the Components list to choose it. In Properties, change **Title** to `Talk Back`, "
               "the words in the bar at the top of the app, and set **AlignHorizontal** to **Center**, so everything "
               "lines up down the middle.",
               pic=a.designer("Screen1's AlignHorizontal and Title, changed.", "The Designer with Screen1 chosen and "
                              "its Title set to Talk Back", select="Screen1", props=["AlignHorizontal", "Title"])))
a.add("Label1", "Label", Text="Type something and I will say it", FontSize="20")
d1.append(Step("Add a label",
               "A **Label** shows words. Drag a Label from the **User Interface** drawer of the Palette onto the "
               "phone in the Viewer. Then, in its Properties, change **Text** to `Type something and I will say it` "
               "and **FontSize** to `20`.",
               pic=a.designer("Drag a Label onto the phone, then set its Text and FontSize.",
                              "The Designer with a Label dragged from the Palette onto the phone", drag="Label",
                              props=["FontSize", "Text"])))
a.add("TextBox1", "TextBox", Hint="Type here", Width="Fill parent")
d1.append(Step("Add a text box",
               "A **TextBox** is a box to type in. Drag one under the label. Set its **Hint**, the grey words that "
               "show before you type, to `Type here`, and its **Width** to **Fill parent**, so it stretches across "
               "the screen.",
               pic=a.designer("A TextBox under the label, as wide as the screen.", "The Designer with a TextBox "
                              "added under the label", drag="TextBox", props=["Width", "Hint"])))
a.add("Button1", "Button", Text="Say it", FontSize="18")
d1.append(Step("Add a button",
               "Drag a **Button** under the text box, and change its **Text** to `Say it` and its **FontSize** to "
               "`18`.",
               pic=a.designer("A Say it button.", "The Designer with a Say it button added", drag="Button",
                              props=["FontSize", "Text"])))
a.add("TextToSpeech1", "TextToSpeech")
d1.append(Step("Give the app a voice",
               "Open the **Media** drawer of the Palette and drag a **TextToSpeech** onto the phone. It is a "
               "**non visible** component: it has no button or box on the screen, so it shows up under the phone "
               "instead.",
               pic=a.designer("TextToSpeech1 appears under the phone, with the non visible components.",
                              "The Designer with TextToSpeech1 added from the Media drawer", drag="TextToSpeech")))
say = when("Button1", "Click", call("TextToSpeech1", "Speak", ("message", get("TextBox1", "Text"))))
flyout_pic = a.blocks_editor("Click Button1 (1), then drag when Button1.Click into the workspace (2).",
                             "The Button1 drawer open in the Blocks editor, with when Button1.Click ringed",
                             flyout=events("Button1", BUTTON_EVENTS), hi="drawer-Button1,pick", pick=0)
a.add_blocks(say)
d1.append(Step("Make the button talk",
               "Click **Blocks** at the top right. Then build this with three blocks:\n\n"
               "1. Click **Button1** in the Blocks panel and drag **when Button1.Click** into the workspace.\n"
               "2. Click **TextToSpeech1** and drag **call TextToSpeech1.Speak** inside it, so it clicks into place "
               "next to **do**.\n"
               "3. Click **TextBox1** and drag the **TextBox1.Text** block (light green) into the **message** "
               "socket.\n\n"
               "In words: when the button is clicked, speak whatever is in the text box.",
               pics=[flyout_pic,
                     a.blocks_editor("The finished blocks: click, then speak the text box's text.",
                                     "when Button1.Click do call TextToSpeech1.Speak message TextBox1.Text",
                                     new=[say])],
               tip="Getters, which read a property, are light green. Setters, which change one, are dark green."))
d1.append(Step("Try it on your phone",
               "Connect your phone with **Connect** then **AI Companion**, as in the setup steps. Type something in "
               "the box and tap **Say it**. Turn the volume up!",
               pic=a.phone("Type, tap Say it, and the phone reads it out.", "The app on a phone, saying Hello, "
                           "Coding Club!", state={"TextBox1": {"Text": "Hello, Coding Club!"}}, tap="Button1",
                           speech="Hello, Coding Club!")))

DAY1 = Project(
    1, "talk-back", "Talk Back",
    "Make your first app: type anything, tap a button, and the phone reads it out loud.",
    "45 to 60 minutes",
    ["Design a screen with a Label, a TextBox and a Button", "Change a component's properties",
     "Make a button do something with an event block", "Test an app on a real phone"],
    ["A computer with a web browser", "A phone or tablet with the free MIT AI2 Companion app",
     "A Google account, or an App Inventor revisit code"],
    "Today you will build a real app and run it on a phone. It is simple and surprisingly fun: whatever you type, "
    "the phone says out loud. You will design the screen by dragging, then make it work by snapping blocks "
    "together, with no typing of code at all.",
    d1,
    ["The bar at the top says Talk Back.", "The label, box and button are lined up in the middle.",
     "Tapping Say it reads out whatever is in the box.", "It works on a real phone."],
    [Challenge("A different voice",
               "Make the voice higher and faster.",
               hint="Choose TextToSpeech1 in the Designer. **Pitch** and **SpeechRate** go from 0 to 2: try 1.5 for "
                    "each."),
     Challenge("A hello button",
               "Add a second button that always says hello to you by name.",
               hint="A new Button, and a new `when Button2.Click` block. Put a pink text block with your greeting in "
                    "the **message** socket."),
     Challenge("Clear the box",
               "Empty the text box after the phone has spoken.",
               hint="Under the Speak block, add **set TextBox1.Text to** with an empty text block.")],
    """
## Timing

1. 15 minutes: everyone signed in and the project started. This always takes longer than you expect the first time.
2. 20 minutes: steps 2 to 6, the Designer.
3. 15 minutes: steps 7 and 8, the blocks and the phone.

## Mistakes to look out for

1. A block dropped near, but not inside, the event block: it stays apart and does nothing, and a warning triangle appears on it. Drag it until it clicks.
2. The wrong TextBox1 block: the light green getter **TextBox1.Text**, not the dark green setter.
3. The Companion will not connect: check the phone and the computer are on the same WiFi, and that the school network allows it. The emulator (Connect, then Emulator) is a fallback on Windows, after installing the aiStarter software.
4. No sound: the phone's media volume is down, or a silent switch is on.

## Accounts

App Inventor needs a Google account, such as a school Google Workspace account. Without one, students can use **Continue Without An Account** at code.appinventor.mit.edu, which gives a revisit code. Keep a list of the codes yourself: a lost code means lost projects.
""",
    words=[("component", "A part of an app: a button, a label, a sensor, a voice."),
           ("property", "A setting of a component, such as its Text or its FontSize."),
           ("event", "Something that happens, such as a click, which runs the blocks inside it."),
           ("non visible", "A component with nothing on the screen, such as TextToSpeech.")],
    icon="i-sound")

# ------------------------------------------------------- day 2: dice roller

a = App("DiceRoller")
d2 = []
a.set("Screen1", Title="Dice Roller", AlignHorizontal="Center : 3", BackgroundColor="Blue")
d2.append(Step("A new project",
               "Start a new project called `DiceRoller`. Choose **Screen1** and set its **Title** to `Dice Roller`, "
               "**AlignHorizontal** to **Center** and **BackgroundColor** to **Blue**.",
               pic=a.designer("Screen1, set up, with a blue background.", "The Designer with Screen1's Title, "
                              "AlignHorizontal and BackgroundColor changed", select="Screen1",
                              props=["AlignHorizontal", "BackgroundColor", "Title"])))
a.add("Label1", "Label", Text="Tap the button to roll", FontSize="22", TextColor="White")
a.add("Label2", "Label", Text="?", FontSize="120", FontBold=True, TextColor="White")
d2.append(Step("Two labels",
               "Drag two Labels onto the phone. The first is the message: set its **Text** to "
               "`Tap the button to roll`, its **FontSize** to `22` and its **TextColor** to **White**. The second "
               "will show the number, so make it huge: **Text** `?`, **FontSize** `120`, tick **FontBold** and set "
               "**TextColor** to **White** too.",
               pic=a.designer("A message, and a huge question mark for the number.", "The Designer with two labels "
                              "added", drag="Label", props=["FontBold", "FontSize", "Text", "TextColor"])))
a.add("Button1", "Button", Text="Roll", FontSize="24", Shape="rounded", BackgroundColor="Orange", Width="150px")
d2.append(Step("A roll button",
               "Drag a Button under the labels. Set its **Text** to `Roll`, **FontSize** to `24`, **Shape** to "
               "**rounded**, **BackgroundColor** to **Orange** and **Width** to `150` pixels.",
               pic=a.designer("A big orange Roll button.", "The Designer with an orange Roll button added",
                              drag="Button", props=["BackgroundColor", "FontSize", "Width", "Shape", "Text"])))
roll = when("Button1", "Click", set_("Label2", "Text", rand_int(num(1), num(6))))
math_fly = [rand_int(num(1), num(100)), num(0), compare(None, "=", None), add(None, None)]
pic_fly = a.blocks_editor("Click Math (1) and drag the random integer block (2).", "The Math drawer open, with "
                          "random integer from 1 to 100 ringed", flyout=math_fly, hi="drawer-Math,pick", pick=0)
a.add_blocks(roll)
d2.append(Step("Roll a number",
               "Go to **Blocks**. Build: **when Button1.Click** (from Button1), with **set Label2.Text to** (from "
               "Label2, dark green) inside it. From the **Math** drawer, drag **random integer from 1 to 100** into "
               "the socket, then click the 100 and change it to 6.",
               pics=[pic_fly, a.blocks_editor("Each click sets the number to a random whole number from 1 to 6.",
                                              "when Button1.Click do set Label2.Text to random integer from 1 to 6",
                                              new=[roll])]))
d2.append(Step("Roll it on your phone",
               "Connect the Companion and tap **Roll** a few times. Every tap shows a new number from 1 to 6.",
               pic=a.phone("Tap Roll: a random number from 1 to 6.", "The app on a phone showing a 4",
                           state={"Label2": {"Text": "4"}}, tap="Button1")))
check6 = when("Button1", "Click", set_("Label2", "Text", rand_int(num(1), num(6))),
              if_(compare(get("Label2", "Text"), "=", num(6)),
                  [set_("Label1", "Text", text("A six! You win!"))],
                  [set_("Label1", "Text", text("Roll again"))]))
a.replace_block(roll, check6)
d2.append(Step("Celebrate a six",
               "Make the app cheer when you roll a six. From **Control**, drag an **if then** block under the set "
               "block. Click its blue gear and drag an **else** into it. Then build the test from **Math**: the "
               "**=** block, with **Label2.Text** on one side and the number **6** on the other.\n\n"
               "If it is a six, set Label1's text to `A six! You win!`, and otherwise to `Roll again`. Text blocks "
               "are in the **Text** drawer.",
               pic=a.blocks_editor("If the number is 6, cheer. Otherwise, roll again.", "when Button1.Click, set "
                                   "Label2.Text to a random integer from 1 to 6, then if Label2.Text equals 6 set "
                                   "Label1.Text to A six! You win! else set Label1.Text to Roll again",
                                   new=[check6]),
               tip="Blocks run from top to bottom, so the number is rolled before it is checked."))
d2.append(Step("Roll for a six",
               "Try it on the phone. How many rolls does it take to get a six?",
               pic=a.phone("A six!", "The app on a phone showing a 6 and A six! You win!",
                           state={"Label2": {"Text": "6"}, "Label1": {"Text": "A six! You win!"}})))

DAY2 = Project(
    2, "dice-roller", "Dice Roller",
    "Build a dice app: tap Roll for a random number, and the app cheers when you roll a six.",
    "45 to 60 minutes",
    ["Style components with colours, sizes and shapes", "Set a label's text with a block",
     "Use random numbers", "Make a decision with an if then else block"],
    ["A computer with a web browser", "A phone or tablet with the MIT AI2 Companion app",
     "Day 1, for the Designer and the Blocks editor"],
    "No more lost dice under the sofa. Today's app rolls a dice every time you tap a button, with a huge number "
    "you can read from across the table, and it cheers when you roll a six.",
    d2,
    ["The screen is blue, with the title Dice Roller.", "Roll shows a random whole number from 1 to 6.",
     "Every number from 1 to 6 comes up if you roll enough.", "A six shows A six! You win!, and anything else Roll again."],
    [Challenge("Two dice",
               "Roll two dice at once and show the total.",
               hint="Add Label3 for the second dice. Then set Label1's text to a **join** of `Total: ` and "
                    "Label2.Text **+** Label3.Text, using the **+** block from Math."),
     Challenge("Shake to roll",
               "Roll when the phone is shaken, as well as when Roll is tapped.",
               hint="Add an **AccelerometerSensor** from Sensors. Its **when AccelerometerSensor1.Shaking** event can "
                    "hold the same blocks as the button."),
     Challenge("A different dice",
               "Make it a 20 sided dice, as some board games use.",
               hint="Change the 6 in the random block to 20, and the test to 20.")],
    """
## Timing

1. 15 minutes: steps 1 to 3, styling the screen.
2. 20 minutes: steps 4 and 5, the first blocks, and testing.
3. 15 minutes: steps 6 and 7. Adding **else** with the gear (the mutator) is fiddly the first time: demonstrate it.

## Mistakes to look out for

1. **set Label1.Text** instead of **set Label2.Text**: the message changes instead of the number.
2. The **=** block from Logic instead of Math: both work for numbers, but the Math one is the one in the picture.
3. A number left as 100 in the random block.

## Going further

Is it fair? Each student rolls 30 times and tallies. Pool the class results: each number should come up about one time in six.
""",
    words=[("random", "Unpredictable: any of the numbers could come up."),
           ("setter", "A dark green block that changes a property, such as set Label2.Text."),
           ("if then else", "Runs one set of blocks if a test is true, and another if it is false."),
           ("mutator", "The gear on some blocks, which adds parts such as else.")],
    icon="i-shuffle")

# ------------------------------------------------------- day 3: doodle pad

a = App("DoodlePad")
d3 = []
a.set("Screen1", Title="Doodle Pad")
a.add("HorizontalArrangement1", "HorizontalArrangement", Width="Fill parent", AlignHorizontal="Center : 3")
d3.append(Step("A row for the buttons",
               "Start a new project called `DoodlePad` and set Screen1's **Title** to `Doodle Pad`. From the "
               "**Layout** drawer, drag a **HorizontalArrangement** onto the phone. It is a row: whatever you put in "
               "it sits side by side. Set its **Width** to **Fill parent** and **AlignHorizontal** to **Center**.",
               pic=a.designer("A HorizontalArrangement across the top of the screen.", "The Designer with a "
                              "HorizontalArrangement added from the Layout drawer", drag="HorizontalArrangement",
                              props=["AlignHorizontal", "Width"])))
for name, label, col, fg in (("RedButton", "Red", "Red", "White"), ("BlueButton", "Blue", "Blue", "White"),
                             ("GreenButton", "Green", "Green", "White"), ("ClearButton", "Clear", "Default", "Default")):
    a.add(name, "Button", parent="HorizontalArrangement1", Text=label, BackgroundColor=col, TextColor=fg)
d3.append(Step("Four buttons, with names",
               "Drag four Buttons into the arrangement, side by side. A good name tells you what a component is for, "
               "so rename each one: choose it in Components, click **Rename** and type its new name. Call them "
               "`RedButton`, `BlueButton`, `GreenButton` and `ClearButton`. Set each one's **Text**, and give the "
               "colour buttons their own **BackgroundColor** with white **TextColor**.",
               pic=a.designer("Four buttons in a row, renamed.", "The Designer with four buttons in a row: Red, "
                              "Blue, Green and Clear", select="ClearButton", props=["Text"],
                              hi="comp-RedButton,comp-BlueButton,comp-GreenButton,comp-ClearButton")))
a.add("Canvas1", "Canvas", Width="Fill parent", Height="Fill parent", LineWidth="6.0")
d3.append(Step("A canvas to draw on",
               "From **Drawing and Animation**, drag a **Canvas** under the buttons. Set its **Width** and **Height** "
               "to **Fill parent**, so it covers the rest of the screen, and its **LineWidth** to `6`, for a thick "
               "pen.",
               pic=a.designer("A Canvas filling the rest of the screen.", "The Designer with a Canvas added",
                              drag="Canvas", props=["Height", "Width", "LineWidth"])))
DRAG = ("startX", "startY", "prevX", "prevY", "currentX", "currentY", "draggedAnySprite")
draw_line = when("Canvas1", "Dragged",
                 call("Canvas1", "DrawLine", ("x1", getp("prevX")), ("y1", getp("prevY")), ("x2", getp("currentX")),
                      ("y2", getp("currentY"))), params=DRAG)
a.add_blocks(draw_line)
d3.append(Step("Draw with your finger",
               "Go to **Blocks**. From **Canvas1**, drag **when Canvas1.Dragged**. As your finger moves, this event "
               "happens again and again, and each time it tells you where the finger was a moment ago (**prevX**, "
               "**prevY**) and where it is now (**currentX**, **currentY**).\n\n"
               "Drag **call Canvas1.DrawLine** inside it. To get the **get prevX** block, point at **prevX** on the "
               "event block and drag the orange block that appears. Fill all four sockets: a short line from where "
               "the finger was to where it is. Thousands of short lines make a smooth drawing.",
               pic=a.blocks_editor("Draw a line from the finger's last position to where it is now.",
                                   "when Canvas1.Dragged do call Canvas1.DrawLine from prevX, prevY to currentX, currentY",
                                   new=[draw_line])))
colour_blocks = [when(b, "Click", set_("Canvas1", "PaintColor", colour(c)))
                 for b, c in (("RedButton", "Red"), ("BlueButton", "Blue"), ("GreenButton", "Green"))]
a.add_blocks(*colour_blocks)
d3.append(Step("Choose a colour",
               "Each colour button changes the pen's colour, the Canvas's **PaintColor**. Build one block for "
               "**RedButton**, using **set Canvas1.PaintColor to** with a red block from the **Colors** drawer. Then "
               "right click it, choose **Duplicate**, and change the copy for blue, and again for green.",
               pic=a.blocks_editor("Three buttons, three colours.", "Three click events, each setting "
                                   "Canvas1.PaintColor to red, blue or green", new=colour_blocks, only=colour_blocks),
               tip="Duplicate saves a lot of dragging. Remember to change both the button and the colour in the copy."))
clear = when("ClearButton", "Click", call("Canvas1", "Clear"))
dots = when("Canvas1", "Touched", call("Canvas1", "DrawCircle", ("centerX", getp("x")), ("centerY", getp("y")),
                                       ("radius", num(8)), ("fill", boolean(True))), params=("x", "y", "touchedAnySprite"))
a.add_blocks(clear, dots)
d3.append(Step("Clear and dots",
               "**ClearButton** wipes the canvas with **call Canvas1.Clear**. And **when Canvas1.Touched**, a tap that "
               "does not move, draws a dot with **call Canvas1.DrawCircle** where the finger touched.",
               pic=a.blocks_editor("Clear wipes the canvas, and a tap draws a dot.", "when ClearButton.Click call "
                                   "Canvas1.Clear, and when Canvas1.Touched call Canvas1.DrawCircle at x, y with radius "
                                   "8, filled", new=[clear, dots], only=[clear, dots])))
SMILE = [(150, 60, 104, 74, "#2196F3", 6), (104, 74, 78, 116, "#2196F3", 6), (78, 116, 76, 166, "#2196F3", 6),
         (76, 166, 100, 214, "#2196F3", 6), (100, 214, 150, 236, "#2196F3", 6), (150, 236, 200, 214, "#2196F3", 6),
         (200, 214, 224, 166, "#2196F3", 6), (224, 166, 222, 116, "#2196F3", 6), (222, 116, 196, 74, "#2196F3", 6),
         (196, 74, 150, 60, "#2196F3", 6), (110, 172, 130, 192, "#F44336", 6), (130, 192, 170, 192, "#F44336", 6),
         (170, 192, 190, 172, "#F44336", 6), (122, 122, 8, "#4CAF50"), (178, 122, 8, "#4CAF50")]
d3.append(Step("Doodle on your phone",
               "Connect the Companion and draw with your finger. Try every colour, tap for dots, then **Clear**.",
               pic=a.phone("A doodle in three colours.", "The app on a phone with a smiley face drawn in blue, red "
                           "and green", drawing=SMILE)))

DAY3 = Project(
    3, "doodle-pad", "Doodle Pad",
    "Make a drawing app: drag a finger to draw, tap for dots, pick a colour, and wipe it clean.",
    "50 to 60 minutes",
    ["Arrange components in a row", "Rename components so blocks are easy to read",
     "Use an event's own information, such as where a finger is", "Draw lines and circles on a Canvas"],
    ["A computer with a web browser", "A phone or tablet with the MIT AI2 Companion app",
     "Days 1 and 2, for the Designer and blocks"],
    "Today's app turns the phone into a sketch pad. Drag your finger to draw, tap to make dots, choose red, blue "
    "or green, and clear the screen to start again. It takes only six events.",
    d3,
    ["Dragging a finger draws a smooth line.", "Each colour button changes the pen's colour.",
     "A tap draws a dot.", "Clear wipes the whole canvas."],
    [Challenge("Pen size",
               "Add a Slider to change how thick the pen is.",
               hint="Add a **Slider** from User Interface. In **when Slider1.PositionChanged**, "
                    "**set Canvas1.LineWidth to** the **thumbPosition** it gives you."),
     Challenge("A rubber",
               "Add a rubber that draws in the background colour.",
               hint="A RubberButton that sets **PaintColor** to white, the same as the canvas."),
     Challenge("Save your picture",
               "Save the drawing as a picture on the phone.",
               hint="**call Canvas1.Save** saves the canvas and gives back where the file went. Show it in a Label.")],
    """
## Timing

1. 15 minutes: steps 1 to 3, the Designer.
2. 20 minutes: step 4. Show how to get the orange **get prevX** blocks by pointing at the event's parameters.
3. 15 minutes: steps 5 to 7.

## Mistakes to look out for

1. Dots instead of lines, or lines from the top corner: the DrawLine sockets are filled with the wrong parameters. They must be prevX, prevY, then currentX, currentY.
2. A duplicated colour block that still says RedButton: both blocks then do the same thing, and App Inventor marks one with an error.
3. The canvas too small to draw on: check its Height is Fill parent.

## Going further

An event's parameters are information the event hands to your blocks, just like a function's parameters in Python.
""",
    words=[("Canvas", "A component to draw on, with lines, circles and text."),
           ("parameter", "Information an event gives your blocks, such as the finger's currentX."),
           ("arrangement", "A Layout component that puts things side by side or one above another."),
           ("PaintColor", "The colour the Canvas draws with.")],
    icon="i-pen")

# ------------------------------------------------- day 4: true or false quiz

a = App("TrueFalseQuiz")
d4 = []
a.set("Screen1", Title="True or False?", AlignHorizontal="Center : 3")
a.add("LabelQuestion", "Label", Text="Question", FontSize="22", Width="Fill parent", TextAlignment="center : 1")
d4.append(Step("A label for the question",
               "Start a new project called `TrueFalseQuiz`. Set Screen1's **Title** to `True or False?` and "
               "**AlignHorizontal** to **Center**. Add a Label and rename it `LabelQuestion`. Set its **FontSize** "
               "to `22`, **Width** to **Fill parent** and **TextAlignment** to **center**.",
               pic=a.designer("LabelQuestion will show each question.", "The Designer with LabelQuestion added",
                              drag="Label", props=["FontSize", "Width", "Text", "TextAlignment"])))
a.add("HorizontalArrangement1", "HorizontalArrangement")
a.add("ButtonTrue", "Button", parent="HorizontalArrangement1", Text="True", BackgroundColor="Green", TextColor="White",
      FontSize="20")
a.add("ButtonFalse", "Button", parent="HorizontalArrangement1", Text="False", BackgroundColor="Red",
      TextColor="White", FontSize="20")
a.add("LabelFeedback", "Label", Text="", FontSize="20")
a.add("LabelScore", "Label", Text="Score: 0", FontSize="16")
d4.append(Step("Buttons and labels",
               "Add a **HorizontalArrangement** with two buttons in it, renamed `ButtonTrue` and `ButtonFalse`: "
               "green and red, with white text. Under the row, add two more Labels, `LabelFeedback`, with its Text "
               "empty, and `LabelScore`, with the Text `Score: 0`.",
               pic=a.designer("True and False side by side, then the feedback and the score.", "The Designer with "
                              "True and False buttons and two more labels", select="LabelScore", props=["Text"])))
lists = [global_("questions", make_list(text("The Sun is a star."), text("A byte is 4 bits."),
                                        text("Python is a programming language."),
                                        text("A micro:bit has 30 lights."), text("Bats are mammals."))),
         global_("answers", make_list(text("true"), text("false"), text("true"), text("false"), text("true"))),
         global_("number", num(1)), global_("score", num(0))]
a.add_blocks(*lists)
d4.append(Step("The questions and answers",
               "Go to **Blocks**. Variables made with **initialize global** keep their value for as long as the app "
               "runs. Make four: a list of questions, a list of the answers in the same order (`true` or `false`), "
               "the number of the question you are on, and the score.\n\n"
               "**make a list** is in the **Lists** drawer. Use its blue gear to give it five sockets.",
               pic=a.blocks_editor("Five questions, their five answers, and two numbers to keep track.",
                                   "Four initialize global blocks: questions, answers, number and score",
                                   new=lists))
         )
show = proc("showQuestion",
            set_("LabelQuestion", "Text", select_item(getg("questions"), getg("number"))),
            set_("LabelScore", "Text", join(text("Score: "), getg("score"))))
start = when("Screen1", "Initialize", callp("showQuestion"))
a.add_blocks(show, start)
d4.append(Step("Show a question",
               "A **procedure** is your own block, made from other blocks: like a function in Python. From the "
               "**Procedures** drawer, drag **to procedure do** and rename it `showQuestion`. Inside, set "
               "LabelQuestion's text to item number `number` of the questions list, with **select list item**, and "
               "show the score.\n\n"
               "**when Screen1.Initialize** happens once, when the app starts: make it call `showQuestion`.",
               pic=a.blocks_editor("showQuestion puts the current question on the screen, and runs when the app "
                                   "starts.", "to showQuestion: set LabelQuestion.Text to select list item from "
                                   "questions at number, and set LabelScore.Text to join Score: and score. When "
                                   "Screen1.Initialize, call showQuestion", new=[show, start], only=[show, start])))
nxt = proc("nextQuestion",
           setg("number", add(getg("number"), num(1))),
           if_(compare(getg("number"), ">", length(getg("questions"))),
               [set_("LabelQuestion", "Text", text("Quiz over!")),
                set_("ButtonTrue", "Enabled", boolean(False)),
                set_("ButtonFalse", "Enabled", boolean(False)),
                set_("LabelScore", "Text", join(text("Final score: "), getg("score")))],
               [callp("showQuestion")]))


def _answer_block(button, word):
    return when(button, "Click",
                if_(text_compare(select_item(getg("answers"), getg("number")), "=", text(word)),
                    [setg("score", add(getg("score"), num(1))), set_("LabelFeedback", "Text", text("Correct!"))],
                    [set_("LabelFeedback", "Text", text("Wrong!"))]),
                callp("nextQuestion"))


t_block = _answer_block("ButtonTrue", "true")
f_block = _answer_block("ButtonFalse", "false")
a.add_blocks(nxt, t_block, f_block)
d4.append(Step("Check the answer",
               "When **True** is tapped, compare the right answer for this question with `true`, using **compare "
               "texts** from the Text drawer. If they match, add 1 to the score and say Correct!, otherwise say "
               "Wrong!. Then call `nextQuestion`.\n\n"
               "`nextQuestion` adds 1 to `number`. If that goes past the length of the list, the quiz is over, so "
               "it switches the buttons off. Otherwise it shows the next question. Duplicate the True block for "
               "False, and change both `ButtonTrue` and `true`.",
               pic=a.blocks_editor("Check the answer, score it, then move on.", "to nextQuestion, and the click "
                                   "events for ButtonTrue and ButtonFalse that check the answer",
                                   new=[nxt, t_block, f_block], only=[nxt, t_block])))
d4.append(Step("Take the quiz",
               "Connect the Companion and play. Then swap phones with a friend and take each other's quizzes.",
               pic=a.phone("Question 3, with two right so far.", "The app on a phone showing the third question",
                           state={"LabelQuestion": {"Text": "Python is a programming language."},
                                  "LabelFeedback": {"Text": "Correct!"}, "LabelScore": {"Text": "Score: 2"}},
                           tap="ButtonTrue")))

DAY4 = Project(
    4, "true-or-false", "True or False Quiz",
    "Build a quiz app that asks questions from a list, checks each answer, keeps score and knows when it is over.",
    "50 to 60 minutes",
    ["Keep questions and answers in lists", "Make variables that keep their value",
     "Make your own blocks with procedures", "Check answers with if then else and keep score"],
    ["A computer with a web browser", "A phone or tablet with the MIT AI2 Companion app",
     "Days 1 to 3, for components and blocks"],
    "A quiz app is a great way to revise, and a great way to learn how real apps keep data. The questions live in "
    "a list, the app works through them one by one, and it keeps your score. Swap in your own questions and you "
    "have a revision app for any subject.",
    d4,
    ["The first question shows when the app starts.", "A right answer says Correct! and adds 1 to the score.",
     "A wrong answer says Wrong!.", "After the last question it says Quiz over! and the buttons stop working."],
    [Challenge("Your own questions",
               "Change the questions and answers to a subject you are revising.",
               hint="Keep the two lists in the same order, and the same length. Use the gear to add more sockets."),
     Challenge("Play again",
               "Add a Play again button that starts the quiz from the beginning.",
               hint="Set `number` to 1 and `score` to 0, switch both buttons back on with **Enabled** true, and call "
                    "`showQuestion`."),
     Challenge("Speak the questions",
               "Make the app read each question out loud.",
               hint="Add a TextToSpeech, and call its Speak block at the end of `showQuestion`.")],
    """
## Timing

1. 15 minutes: steps 1 and 2.
2. 15 minutes: step 3. Lists in App Inventor count from 1, unlike Python, which counts from 0. Worth pointing out to anyone who did the Python track.
3. 20 minutes: steps 4 to 6. Procedures are the big idea: one `showQuestion`, used in two places.

## Mistakes to look out for

1. The lists of questions and answers in different orders, so right answers are marked wrong.
2. `true` typed with a capital T in one list: **compare texts** is case sensitive.
3. A procedure renamed after it is called: the call blocks update themselves, but a typo in a new name is easy to miss.
4. Variables initialised inside an event instead of with **initialize global**: they reset every time.

## Going further

This is the same quiz as the Python track's Quiz Master, built a different way. Comparing the two is a strong lesson in how ideas carry across languages.
""",
    words=[("list", "Many values in order. App Inventor counts a list's items from 1."),
           ("global variable", "A variable every block in the app can use, which keeps its value."),
           ("procedure", "Your own block, made from other blocks, that you can call by name."),
           ("compare texts", "Checks whether two pieces of text are the same.")],
    icon="i-check-circle")

# --------------------------------------------------------- day 5: shake it

a = App("ShakeIt")
d5 = []
a.set("Screen1", Title="Shake It", AlignHorizontal="Center : 3", AlignVertical="Center : 2",
      BackgroundColor="#1B1035")
a.add("Label1", "Label", Text="Ask a question, then shake the phone", FontSize="20", TextColor="White",
      Width="Fill parent", TextAlignment="center : 1")
a.add("LabelAnswer", "Label", Text="?", FontSize="44", FontBold=True, TextColor="Yellow")
d5.append(Step("A dark, mysterious screen",
               "Start a new project called `ShakeIt`. Set Screen1's **Title** to `Shake It`, both **AlignHorizontal** "
               "and **AlignVertical** to **Center**, and **BackgroundColor** to a dark purple: choose **Custom** in "
               "the colour list. Add two Labels: an instruction in white, and `LabelAnswer`, a big yellow question "
               "mark.",
               pic=a.designer("A dark screen with a big question mark in the middle.", "The Designer with two labels "
                              "on a dark purple screen", select="LabelAnswer",
                              props=["FontBold", "FontSize", "Text", "TextColor"])))
a.add("AccelerometerSensor1", "AccelerometerSensor")
a.add("TextToSpeech1", "TextToSpeech")
a.add("Sound1", "Sound")
d5.append(Step("Three hidden helpers",
               "Add three non visible components: an **AccelerometerSensor** from **Sensors**, which feels the phone "
               "move, and a **TextToSpeech** and a **Sound** from **Media**, for speaking and buzzing.",
               pic=a.designer("Three non visible components, under the phone.", "The Designer with an "
                              "AccelerometerSensor, a TextToSpeech and a Sound added", drag="AccelerometerSensor",
                              open_cat="Sensors")))
answers = global_("answers", make_list(text("Yes!"), text("No way!"), text("Maybe"), text("Ask again later"),
                                       text("Definitely"), text("I doubt it")))
shaking = when("AccelerometerSensor1", "Shaking", set_("LabelAnswer", "Text", rand_item(getg("answers"))))
a.add_blocks(answers, shaking)
d5.append(Step("Answers on a shake",
               "In **Blocks**, make a global list of answers. Then **when AccelerometerSensor1.Shaking**, set "
               "LabelAnswer's text to **pick a random item** from the list.",
               pic=a.blocks_editor("Shake the phone: a random answer appears.", "initialize global answers to a list "
                                   "of six answers, and when AccelerometerSensor1.Shaking set LabelAnswer.Text to pick "
                                   "a random item from answers", new=[answers, shaking])))
shaking2 = when("AccelerometerSensor1", "Shaking", set_("LabelAnswer", "Text", rand_item(getg("answers"))),
                call("TextToSpeech1", "Speak", ("message", get("LabelAnswer", "Text"))),
                call("Sound1", "Vibrate", ("millisecs", num(300))))
a.replace_block(shaking, shaking2)
d5.append(Step("Speak and buzz",
               "Add two more blocks to the Shaking event: speak the answer, and make the phone vibrate for 300 "
               "milliseconds.",
               pic=a.blocks_editor("The answer is shown, spoken, and felt.", "The Shaking event now also speaks "
                                   "LabelAnswer.Text and vibrates for 300 milliseconds", new=[shaking2],
                                   only=[shaking2])))
a.add("Button1", "Button", Text="Ask", FontSize="18", Shape="rounded")
answer = proc("answer", set_("LabelAnswer", "Text", rand_item(getg("answers"))),
              call("TextToSpeech1", "Speak", ("message", get("LabelAnswer", "Text"))),
              call("Sound1", "Vibrate", ("millisecs", num(300))))
shaking3 = when("AccelerometerSensor1", "Shaking", callp("answer"))
ask = when("Button1", "Click", callp("answer"))
a.replace_block(shaking2, shaking3)
a.add_blocks(answer, ask)
d5.append(Step("A button too",
               "Not every device can be shaken easily, so add an **Ask** button as well. Both should do exactly the "
               "same thing, so move the three blocks into a procedure called `answer`, and call it from the "
               "Shaking event and from the button. Now there is only one place to change if you improve it.",
               pics=[a.designer("An Ask button under the answer.", "The Designer with an Ask button added",
                                drag="Button", props=["Text"]),
                     a.blocks_editor("One procedure, called from two events.", "to answer, called from "
                                     "AccelerometerSensor1.Shaking and from Button1.Click", new=[answer, shaking3, ask],
                                     only=[answer, shaking3, ask])]))
d5.append(Step("Ask it anything",
               "Connect the Companion, ask a question out loud, and shake the phone. Hold on tight!",
               pic=a.phone("Shake, and the phone gives its answer.", "The app on a phone showing the answer "
                           "Definitely", state={"LabelAnswer": {"Text": "Definitely"}}, speech="Definitely")))

DAY5 = Project(
    5, "shake-it", "Shake It",
    "Make a fortune telling app: ask a question, shake the phone, and it shows, speaks and buzzes its answer.",
    "45 to 60 minutes",
    ["Use the phone's accelerometer", "Pick a random item from a list",
     "Use speech and vibration together", "Tidy repeated blocks into a procedure"],
    ["A computer with a web browser", "A phone or tablet with the MIT AI2 Companion app",
     "Days 1 and 4, for TextToSpeech and lists"],
    "Ask the app anything. Will it rain tomorrow? Will I win the match? Shake the phone and it answers: on the "
    "screen, out loud, and with a buzz. Its answers are random, of course, so do not plan your life by it.",
    d5,
    ["The screen is dark, with a big question mark.", "Shaking shows a random answer.",
     "The answer is spoken, and the phone vibrates.", "The Ask button does exactly the same as a shake."],
    [Challenge("Your own answers",
               "Write six answers of your own, as funny as you like.",
               hint="Change the text blocks in the list. Use the gear to add more sockets."),
     Challenge("A colour for every answer",
               "Change the background to a random colour on every answer.",
               hint="In `answer`, set Screen1's **BackgroundColor** to a **pick a random item** from a list of "
                    "colour blocks."),
     Challenge("Less sensitive",
               "Make it need a bigger shake.",
               hint="Choose AccelerometerSensor1 in the Designer and change **Sensitivity**.")],
    """
## Timing

1. 10 minutes: steps 1 and 2.
2. 20 minutes: steps 3 and 4.
3. 15 minutes: step 5, the refactor into a procedure. Ask: why is one procedure better than the same blocks twice?
4. 5 minutes: testing, with phones held firmly!

## Mistakes to look out for

1. Shaking does nothing in the emulator: that is why step 5 adds a button.
2. No vibration on an iPad or iPod: they cannot vibrate.
3. The answer is spoken before it changes: the set block must come first.

## Going further

This is refactoring: changing how code is organised without changing what it does. Programmers do it all the time to keep code easy to change.
""",
    words=[("accelerometer", "A sensor that feels the phone move, tilt and shake."),
           ("pick a random item", "A Lists block that gives any one item from a list."),
           ("refactor", "Tidy code so it does the same thing in a better way."),
           ("Vibrate", "A Sound block that makes the phone buzz for a number of milliseconds.")],
    icon="i-shuffle")

# ----------------------------------------------------- day 6: catch the ball

a = App("CatchTheBall")
d6 = []
a.set("Screen1", Title="Catch the Ball", AlignHorizontal="Center : 3")
a.add("HorizontalArrangement1", "HorizontalArrangement", Width="Fill parent", AlignHorizontal="Center : 3")
a.add("LabelScore", "Label", parent="HorizontalArrangement1", Text="Score: 0", FontSize="18", FontBold=True)
a.add("LabelTime", "Label", parent="HorizontalArrangement1", Text="Time: 0", FontSize="18", FontBold=True)
d6.append(Step("Score and time",
               "Start a new project called `CatchTheBall`, with the **Title** `Catch the Ball` and **AlignHorizontal** "
               "**Center**. Add a **HorizontalArrangement** with two Labels in it, `LabelScore` saying `Score: 0` and "
               "`LabelTime` saying `Time: 0`, both bold, size 18.",
               pic=a.designer("The score and the time, side by side.", "The Designer with LabelScore and LabelTime "
                              "in a row", select="LabelTime", props=["FontBold", "FontSize", "Text"])))
a.add("Canvas1", "Canvas", Width="Fill parent", Height="320px", BackgroundColor="#E3F2FD")
a.add("Ball1", "Ball", parent="Canvas1", Radius="20", PaintColor="Red", Speed="10", Heading="45", Interval="50",
      X="100", Y="100")
d6.append(Step("A canvas and a ball",
               "Add a **Canvas** from **Drawing and Animation**: **Width** Fill parent, **Height** 320 pixels, and a "
               "pale blue **BackgroundColor**, which is under **Custom** in the colour list. Then drag a **Ball** onto the canvas. Set its **Radius** to `20` and "
               "**PaintColor** to **Red**. Set **Speed** to `10`, **Heading** to `45` and **Interval** to `50`: "
               "now it moves on its own, 10 pixels every 50 milliseconds, towards the top right.",
               pic=a.designer("A red ball on a pale blue canvas.", "The Designer with a Ball on a Canvas", drag="Ball",
                              props=["Heading", "Interval", "PaintColor", "Radius", "Speed"])))
bounce = when("Ball1", "EdgeReached", call("Ball1", "Bounce", ("edge", getp("edge"))), params=("edge",))
a.add_blocks(bounce)
d6.append(Step("Bounce off the edges",
               "Test it now and the ball flies off and sticks at the edge. In **Blocks**, add "
               "**when Ball1.EdgeReached**, which tells you which edge it hit, and **call Ball1.Bounce** with that "
               "edge.",
               pic=a.blocks_editor("Hit an edge, bounce off it.", "when Ball1.EdgeReached call Ball1.Bounce edge",
                                   new=[bounce])))
score = global_("score", num(0))
touched = when("Ball1", "Touched",
               setg("score", add(getg("score"), num(1))),
               set_("LabelScore", "Text", join(text("Score: "), getg("score"))),
               call("Ball1", "MoveTo", ("x", rand_int(num(0), num(250))), ("y", rand_int(num(0), num(250)))),
               set_("Ball1", "Speed", add(get("Ball1", "Speed"), num(2))), params=("x", "y"))
a.add_blocks(score, touched)
d6.append(Step("Catch it!",
               "Make a global `score`. **when Ball1.Touched**: add 1 to the score, show it, jump the ball to a random "
               "place with **call Ball1.MoveTo**, and make it 2 faster. The better you get, the harder it gets.",
               pic=a.blocks_editor("Each catch scores, moves the ball and speeds it up.", "initialize global score to "
                                   "0, and when Ball1.Touched add 1 to score, show it, move the ball to a random place "
                                   "and add 2 to its speed", new=[score, touched], only=[score, touched])))
a.add("Clock1", "Clock")
time = global_("time", num(0))
timer = when("Clock1", "Timer",
             setg("time", add(getg("time"), num(1))),
             set_("LabelTime", "Text", join(text("Time: "), getg("time"))),
             if_(compare(getg("time"), "=", num(30)),
                 [set_("Clock1", "TimerEnabled", boolean(False)), set_("Ball1", "Enabled", boolean(False)),
                  set_("LabelTime", "Text", text("Game over!"))]))
a.add_blocks(time, timer)
d6.append(Step("Thirty seconds",
               "A **Clock** from **Sensors** is a timer: its **Timer** event happens every 1000 milliseconds, once a "
               "second. Add one, then count the seconds in a global `time`. At 30, stop the clock, stop the ball by "
               "switching off its **Enabled**, and say Game over!",
               pics=[a.designer("Clock1, a non visible timer.", "The Designer with Clock1 added", drag="Clock",
                                open_cat="Sensors"),
                     a.blocks_editor("Count the seconds, and stop at 30.", "when Clock1.Timer add 1 to time, show it, "
                                     "and if time is 30 stop the clock and the ball and show Game over!",
                                     new=[time, timer], only=[time, timer])]))
d6.append(Step("Play it",
               "Connect the Companion and play. How many can you catch in 30 seconds?",
               pic=a.phone("Tap the ball to catch it, before time runs out.", "The game on a phone, with the score at "
                           "7 and 18 seconds gone", state={"LabelScore": {"Text": "Score: 7"},
                                                           "LabelTime": {"Text": "Time: 18"},
                                                           "Ball1": {"X": "180", "Y": "60"}}, tap="Ball1")))

DAY6 = Project(
    6, "catch-the-ball", "Catch the Ball",
    "Make a phone game: a ball bounces round the screen, getting faster with every catch, and you have 30 seconds.",
    "50 to 60 minutes",
    ["Animate a Ball with its Speed, Heading and Interval", "Bounce off the edges of a Canvas",
     "Use a Clock as a timer", "End a game by switching things off"],
    ["A computer with a web browser", "A phone or tablet with the MIT AI2 Companion app",
     "Days 2 and 4, for random numbers and global variables"],
    "Time for a game. A red ball bounces round the screen, and you tap it to catch it. Every catch sends it "
    "somewhere new, a little faster than before, and a clock counts down the 30 seconds you have to get the best "
    "score you can.",
    d6,
    ["The ball moves and bounces off every edge.", "Tapping the ball adds 1 to the score and moves it.",
     "The ball gets faster with each catch.", "After 30 seconds the ball stops and the screen says Game over!"],
    [Challenge("Play again",
               "Add a Play again button.",
               hint="Set `score` and `time` to 0, update both labels, set the ball's Speed back to 10, and switch "
                    "**Enabled** back on for the ball and **TimerEnabled** for the clock."),
     Challenge("A bad ball",
               "Add a second, black ball that loses a point when caught.",
               hint="A Ball2 with its own EdgeReached and Touched events. Take 1 away from the score instead of "
                    "adding."),
     Challenge("Sound effects",
               "Play a sound on every catch, and buzz when the game ends.",
               hint="A Sound component can play a sound file you upload in **Media**, and `call Sound1.Vibrate` buzzes.")],
    """
## Timing

1. 15 minutes: steps 1 and 2.
2. 20 minutes: steps 3 and 4. Watch the ball stick at the edge before adding the bounce block: it makes the point.
3. 15 minutes: step 5, then play.

## Mistakes to look out for

1. The ball does not move: Speed is 0, or the Ball is not on the Canvas.
2. The score label shows the score before adding 1, because the blocks are in the wrong order.
3. The game never ends: the test is `time = 30` in the Math compare block, and the Clock's Timer is enabled.
4. A Ball's X and Y are its top left corner, so MoveTo up to 250 keeps a ball of radius 20 inside a 300 pixel wide canvas on most phones.

## Going further

The Clock's Timer is the game loop, like `setInterval` in the web track and `while True:` on the micro:bit. Every game needs one.
""",
    words=[("sprite", "A moving object on a Canvas, such as a Ball."),
           ("heading", "The direction a sprite moves, in degrees: 0 is right and 90 is up."),
           ("Clock", "A non visible timer whose Timer event happens again and again."),
           ("Enabled", "A property that switches a component on or off.")],
    icon="i-target")

TRACK = Track(
    "apps", "Mobile apps with App Inventor", "Mobile apps",
    "Design apps by dragging, program them with blocks in MIT App Inventor, and run them on a real phone: a "
    "talking app, a dice, a doodle pad, a quiz, a fortune teller and a game, then a space shooter, a mini golf "
    "game and a to do list app.",
    "Six apps for phones and tablets, built in MIT App Inventor, a free tool that runs in your browser. You design "
    "each screen by dragging buttons and labels onto a phone, make it work by snapping blocks together, and test "
    "it on a real phone with the free Companion app. Then three advanced projects build bigger apps with "
    "pictures and sounds to download: a space shooter, a mini golf game and a to do list that saves your tasks.",
    "i-sparkle", "MIT App Inventor in a browser, and the free MIT AI2 Companion app on a phone",
    "https://ai2.appinventor.mit.edu",
    SETUP,
    """
## Before the first session

1. Open [ai2.appinventor.mit.edu](https://ai2.appinventor.mit.edu) on a club computer to check the school's filter allows it.
2. Decide on accounts. Students can sign in with a Google account, such as a school Google Workspace account. Students without one can use **Continue Without An Account** at code.appinventor.mit.edu, which gives each of them a revisit code. Keep a copy of every code: a lost code means lost projects.
3. Phones or tablets need the free **MIT AI2 Companion** app, and must be on the same WiFi as the computers. School networks sometimes block the connection: test one device first. If they do, the emulator (Connect, then Emulator) works on Windows after installing aiStarter.
4. One phone between two or three students is enough, since apps are tested in short bursts.

## How the six projects build up

Day 1 introduces the Designer, events and the Companion. Day 2 adds random numbers and if then else, day 3 event parameters and drawing, day 4 lists, global variables and procedures, day 5 sensors and refactoring, and day 6 animation and a timer in a game.

## The advanced projects

Star Patrol, Garden Golf and Task Planner are bigger apps, each two or three sessions long, for students who have finished the six or for a second half term, in any order. Each page links to the pictures and sounds its app needs, drawn for this site, in one zip file or one at a time: download them before the session if the network is slow, since uploading them is the first step. Star Patrol and Garden Golf are games with sprites and collisions; Task Planner is a to do list app with lists of lists and TinyDB, and suits students who prefer apps to games.
""",
    [DAY1, DAY2, DAY3, DAY4, DAY5, DAY6] + apps_adv.ADVANCED,
    ["A computer with a web browser", "A Google account, or an App Inventor revisit code",
     "An Android phone or tablet, or an iPhone or iPad, with the free MIT AI2 Companion app",
     "The phone and the computer on the same WiFi"],
    "apps", "#2A6E2D", showcase=2)
