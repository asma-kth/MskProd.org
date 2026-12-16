"""Coding Club, mobile apps track, days 7 to 11: five more apps of one
session each, with sums on typed numbers, else if and dialogs, lists that
match by position, a reaction timer that remembers and a mirrored canvas."""
import math

from . import Step, Challenge, Project
from .ai import (App, when, set_, get, call, callv, text, num, boolean, join, rand_int, make_list, select_item,
                 global_, getg, getp, setg, if_, ifs, compare, text_compare, add, sub, mul, div, proc, callp,
                 or_, is_empty, local_, round_, fmt_decimal, make_colour, minmax, colour)

COMPUTER = "A computer with a web browser"
PHONE = "A phone or tablet with the MIT AI2 Companion app"

# --------------------------------------------------------- day 7: bill splitter

a = App("BillSplitter")
d7 = []
a.set("Screen1", Title="Bill Splitter", AlignHorizontal="Center : 3", BackgroundColor="#E8F5E9")
d7.append(Step(
    "Start the project",
    "Eating out with friends ends with a sum: how much does each of you pay? This app works it out, tip and "
    "all.\n\n"
    "Start a new project called `BillSplitter`. Choose **Screen1** and set its **Title** to `Bill Splitter`, "
    "**AlignHorizontal** to **Center** and **BackgroundColor** to a pale green: choose **Custom** at the bottom "
    "of the colour list.",
    pic=a.designer("Screen1, with a pale green background.", "The Designer with Screen1's AlignHorizontal, "
                   "BackgroundColor and Title changed", select="Screen1",
                   props=["AlignHorizontal", "BackgroundColor", "Title"])))

a.add("LabelBill", "Label", Text="How much is the bill?", FontSize="18")
a.add("TextBoxBill", "TextBox", Hint="For example 42.50", NumbersOnly=True, FontSize="20", Width="Fill parent")
a.add("LabelPeople", "Label", Text="How many people?", FontSize="18")
a.add("TextBoxPeople", "TextBox", Hint="For example 4", NumbersOnly=True, FontSize="20", Width="Fill parent")
d7.append(Step(
    "Boxes for the numbers",
    "Drag a Label onto the phone, saying `How much is the bill?` with **FontSize** `18`. Under it, add a "
    "TextBox and rename it `TextBoxBill`. Give it the **Hint** `For example 42.50`, a **FontSize** of `20` and "
    "**Width** Fill parent, and tick **NumbersOnly**: now the phone shows a keyboard of numbers when the box is "
    "tapped.\n\n"
    "Then add a second Label and TextBox in the same way, for the number of people: the Label says "
    "`How many people?`, and the TextBox is called `TextBoxPeople`, with the **Hint** `For example 4`.",
    pic=a.designer("Two questions, each with a box that only takes numbers.", "The Designer with two labels and "
                   "two text boxes, and TextBoxPeople's Properties showing NumbersOnly ticked", drag="TextBox",
                   props=["FontSize", "Hint", "NumbersOnly", "Width"]),
    tip="To rename a component, choose it in **Components** and click **Rename**, as in Doodle Pad."))

a.add("ButtonSplit", "Button", Text="Split it", FontSize="20", Shape="rounded", BackgroundColor="Green",
      TextColor="White")
a.add("LabelResult", "Label", Text="", FontSize="26", FontBold=True, TextColor="#1B5E20")
d7.append(Step(
    "A button and an answer",
    "Add a Button called `ButtonSplit`, with the **Text** `Split it`, **FontSize** `20`, **Shape** rounded, "
    "**BackgroundColor** Green and **TextColor** White. Under it, add a Label called `LabelResult` for the "
    "answer. Delete its **Text**, so it starts empty, and make it stand out: **FontSize** `26`, **FontBold** "
    "ticked and a dark green **TextColor**.",
    pic=a.designer("A Split it button, and an empty label for the answer.", "The Designer with a green Split it "
                   "button and LabelResult chosen", select="LabelResult",
                   props=["FontBold", "FontSize", "Text", "TextColor"])))

BILL = get("TextBoxBill", "Text")
PEOPLE = get("TextBoxPeople", "Text")
split1 = when("ButtonSplit", "Click", set_("LabelResult", "Text", div(BILL, PEOPLE)))
a.add_blocks(split1)
d7.append(Step(
    "Share it out",
    "Go to **Blocks**. **when ButtonSplit.Click**, set LabelResult's text to the bill divided by the number of "
    "people. The **/** block is in the **Math** drawer: put **TextBoxBill.Text** in its first socket and "
    "**TextBoxPeople.Text** in its second.\n\n"
    "A TextBox's **Text** is text, but when a Math block needs a number, App Inventor reads text such as `45` "
    "as one. Connect the Companion and try a bill of `45` shared by `4`.",
    pics=[a.blocks_editor("The bill divided by the number of people.", "when ButtonSplit.Click set "
                          "LabelResult.Text to TextBoxBill.Text divided by TextBoxPeople.Text", new=[split1]),
          a.phone("45 shared by 4 is 11.25 each.", "The app on a phone with 45 and 4 typed in and 11.25 under the "
                  "button", state={"TextBoxBill": {"Text": "45"}, "TextBoxPeople": {"Text": "4"},
                                   "LabelResult": {"Text": "11.25"}}, tap="ButtonSplit")]))

split2 = when("ButtonSplit", "Click", set_("LabelResult", "Text", join(text("Each pays £"),
                                                                        fmt_decimal(div(BILL, PEOPLE), num(2)))))
a.replace_block(split1, split2)
d7.append(Step(
    "To the penny",
    "Now try `50` shared by `3`. The answer has far more decimal places than any coin! **format as decimal**, "
    "from **Math**, rounds a number to as many decimal places as you give it, so `2` places means to the "
    "penny.\n\n"
    "Drag the **/** block out of the set block and put **format as decimal** in its place, with the **/** block "
    "in its **number** socket and `2` in **places**. Then put a **join**, from **Text**, in front of it, to say "
    "`Each pays £` before the amount.",
    pics=[a.blocks_editor("Round the share to 2 decimal places, and say what it is.", "when ButtonSplit.Click set "
                          "LabelResult.Text to join Each pays £ and format as decimal number TextBoxBill.Text "
                          "divided by TextBoxPeople.Text places 2", new=[split2]),
          a.phone("50 shared by 3, to the penny.", "The app on a phone with 50 and 3 typed in and Each pays £16.67",
                  state={"TextBoxBill": {"Text": "50"}, "TextBoxPeople": {"Text": "3"},
                         "LabelResult": {"Text": "Each pays £16.67"}}, tap="ButtonSplit")]))

a.add("LabelTip", "Label", before="ButtonSplit", Text="Tip: 10%", FontSize="18")
a.add("SliderTip", "Slider", before="ButtonSplit", MinValue="0", MaxValue="20", ThumbPosition="10",
      Width="Fill parent")
TIP = round_(get("SliderTip", "ThumbPosition"))
tip_show = when("SliderTip", "PositionChanged",
                set_("LabelTip", "Text", join(text("Tip: "), round_(getp("thumbPosition")), text("%"))),
                params=("thumbPosition",))
SHARE = set_("LabelResult", "Text", join(text("Each pays £"), fmt_decimal(div(getp("total"), PEOPLE), num(2))))
WORK = local_("total", mul(BILL, div(add(num(100), TIP), num(100))), SHARE)
split3 = when("ButtonSplit", "Click", WORK)
a.add_blocks(tip_show)
a.replace_block(split2, split3)
d7.append(Step(
    "Add a tip",
    "Many restaurants add a tip for the staff. Drag a Label and a **Slider**, both from **User Interface**, in "
    "above the button. Call the Label `LabelTip`, saying `Tip: 10%`. Call the Slider `SliderTip`: it is a bar "
    "with a thumb to slide. Set its **MinValue** to `0`, **MaxValue** to `20` and **ThumbPosition** to `10`, so "
    "it starts at 10%, and its **Width** to Fill parent.\n\n"
    "In **Blocks**, **when SliderTip.PositionChanged** happens as the thumb slides, and **thumbPosition** says "
    "where it is. The thumb can stop anywhere, such as at 12.4, so **round** it, from **Math**, to a whole "
    "number before you show it.\n\n"
    "A 10% tip makes the bill 110% of what it was: the bill × 110 ÷ 100. **initialize local total**, from "
    "**Variables**, works that out and keeps it in `total`: a **local variable**, which only the blocks inside "
    "it can use. Then the set block shares out `total` instead of the bill.",
    pics=[a.designer("A label and a slider for the tip, from 0% to 20%.", "The Designer with LabelTip and SliderTip "
                     "above the button, and SliderTip's Properties", select="SliderTip", drag="Slider",
                     props=["MaxValue", "MinValue", "ThumbPosition", "Width"]),
          a.blocks_editor("Show the tip as it slides, and add it to the bill before sharing.", "when "
                          "SliderTip.PositionChanged set LabelTip.Text to join Tip, the rounded thumbPosition and a "
                          "percent sign; when ButtonSplit.Click initialize local total to TextBoxBill.Text times "
                          "100 plus the rounded SliderTip.ThumbPosition, divided by 100, in set LabelResult.Text "
                          "to Each pays £ and total divided by TextBoxPeople.Text to 2 places",
                          new=[tip_show, split3])]))

a.add("Notifier1", "Notifier")
CHECK = or_(is_empty(BILL), is_empty(PEOPLE))
split4 = when("ButtonSplit", "Click",
              if_(CHECK, [call("Notifier1", "ShowAlert", ("notice", text("Type both numbers first")))], [WORK]))
a.replace_block(split3, split4)
d7.append(Step(
    "Nothing typed?",
    "Tap **Split it** with a box empty, and App Inventor shows an error: an empty box is not a number. Add a "
    "**Notifier** from **User Interface**. It is non visible, like TextToSpeech, and shows messages over the "
    "app.\n\n"
    "Then check the boxes first. Put an **if then** block inside the click block and use its gear to give it an "
    "**else**. The test is an **or** block, from **Logic**, which is true if either side is: is TextBoxBill's "
    "text empty, or TextBoxPeople's? **is empty** is in the **Text** drawer. If so, **call Notifier1.ShowAlert** "
    "shows a message for a few seconds. Else, drag the **initialize local total** block, with everything in it, "
    "into **else**.",
    pics=[a.blocks_editor("Check both boxes before doing any sums.", "when ButtonSplit.Click if is empty "
                          "TextBoxBill.Text or is empty TextBoxPeople.Text then call Notifier1.ShowAlert Type both "
                          "numbers first, else the sum from before", new=[split4]),
          a.phone("A box left empty: a message instead of an error.", "The app on a phone with both boxes empty and "
                  "the message Type both numbers first", state={"LabelResult": {"Text": ""}}, tap="ButtonSplit",
                  toast="Type both numbers first")]))

d7.append(Step(
    "Split the bill",
    "Try it on the phone with all sorts of bills, groups and tips. Next time you eat out with friends, you have "
    "an app for it.",
    pic=a.phone("50 shared by 3 with a 10% tip.", "The finished app on a phone: a bill of 50, 3 people, a 10% tip "
                "and Each pays £18.33", state={"TextBoxBill": {"Text": "50"}, "TextBoxPeople": {"Text": "3"},
                                               "SliderTip": {"ThumbPosition": "10"},
                                               "LabelResult": {"Text": "Each pays £18.33"}}, tap="ButtonSplit")))


def _answer(app, old, new, caption, label, *extra):
    """A challenge's answer: the app as it ends, with one block changed."""
    c = app.snapshot()
    for name, kind, props in extra:
        c.add(name, kind, before=props.pop("before", None), **props)
    if old is None:
        c.add_blocks(new)
    else:
        c.replace_block(old, new)
    return c.blocks_editor(caption, label, new=[new], only=[new])


CEIL = fmt_decimal(div(round_(mul(div(getp("total"), PEOPLE), num(100)), "ceiling"), num(100)), num(2))
up = when("ButtonSplit", "Click", if_(CHECK, split4["body"][0]["then"], [local_(
    "total", WORK["value"], set_("LabelResult", "Text", join(text("Each pays £"), CEIL)))]))
total_too = when("ButtonSplit", "Click", if_(CHECK, split4["body"][0]["then"], [local_(
    "total", WORK["value"], SHARE,
    set_("LabelTotal", "Text", join(text("Total £"), fmt_decimal(getp("total"), num(2)))))]))
nobody = when("ButtonSplit", "Click", ifs(
    (CHECK, split4["body"][0]["then"]),
    (compare(PEOPLE, "=", num(0)), [call("Notifier1", "ShowAlert", ("notice", text("Nobody to pay?")))]),
    else_=[WORK]))

DAY7 = Project(
    7, "bill-splitter", "Bill Splitter",
    "Make an app that splits a bill between friends, tip and all, and works out what each pays to the penny.",
    "45 to 60 minutes",
    ["Do sums with numbers typed into text boxes", "Round to the penny with format as decimal",
     "Choose a number with a Slider", "Keep a result in a local variable", "Check for empty boxes first"],
    [COMPUTER, PHONE, "Days 1 and 2, for text boxes, labels and Math blocks"],
    d7,
    ["A bill of 45 shared by 4, with the tip slid to 0%, shows Each pays £11.25.",
     "The answer always has two decimal places, such as £18.33.",
     "Sliding the thumb changes the tip in whole numbers, from 0% to 20%.",
     "With a box left empty, Split it shows a message instead of an error."],
    [Challenge("The total too",
               "Show the whole bill with the tip as well, such as `Total £55.00`.",
               hint="Add a Label called `LabelTotal` under `LabelResult`. Inside the **initialize local total** "
                    "block, set its text to a **join** of `Total £` and `total`, formatted to 2 places.",
               pic=_answer(a, split4, total_too, "One more set block, inside the local block.", "The click block "
                           "with a second set block that sets LabelTotal.Text to Total £ and total to 2 places",
                           ("LabelTotal", "Label", {"before": None, "FontSize": "18"}))),
     Challenge("Nobody short",
               "Rounding to the nearest penny can leave the bill short: 3 × £18.33 is £54.99, not £55. Round each "
               "share up to the next penny instead.",
               hint="The **round** block's drop down has **ceiling**, which always rounds up. Multiply the share by "
                    "100 to count in pennies, take the ceiling, divide by 100 again, then format it.",
               pic=_answer(a, split4, up, "Count in pennies, round up, then back to pounds.", "The click block with "
                           "format as decimal of the ceiling of total divided by TextBoxPeople.Text times 100, "
                           "divided by 100, to 2 places")),
     Challenge("Nobody to pay?",
               "Type 0 people and App Inventor shows an error, because nothing can be shared between nobody. Show "
               "a message instead.",
               hint="Click the if block's gear and drag an **else if** in above the **else**. Test whether "
                    "TextBoxPeople's text **=** `0`, with the Math compare block, and show a second message.",
               pic=_answer(a, split4, nobody, "A second test, before the sums.", "The click block with if the "
                           "boxes are empty, else if TextBoxPeople.Text equals 0 call Notifier1.ShowAlert Nobody to "
                           "pay?, else the sum"))],
    """
## Timing

1. 15 minutes: steps 1 to 3, the Designer. Renaming every component takes a while the first time, and it pays off in the Blocks editor.
2. 15 minutes: steps 4 and 5. Make sure everyone tries 50 shared by 3 and sees why it needs rounding.
3. 20 minutes: steps 6 to 8. The local variable is new: show where **initialize local** is in the Variables drawer, and that `get total` only works inside it.

## Mistakes to look out for

1. The two text boxes the wrong way round in the **/** block: the people divided by the bill, so the answer comes out far too small.
2. **NumbersOnly** not ticked: the phone shows the letters keyboard, and a letter typed by mistake gives an error.
3. The dark green setter **set TextBoxBill.Text** used instead of the light green getter **TextBoxBill.Text**.
4. **join** inside **format as decimal** instead of the other way round: the words are not a number, so App Inventor shows an error.
5. A **get total** block outside its **initialize local** block: a local variable only exists inside its own block, so App Inventor marks it with an error.

## Going further

Computers keep numbers in binary, and most decimals, such as 0.1, cannot be stored exactly in binary, just as a third cannot be written exactly in decimal. That is why banking apps count money in whole pennies and only turn it into pounds to show it. The Nobody short challenge does the same trick.
""",
    words=[("NumbersOnly", "A TextBox setting that brings up a keyboard of numbers."),
           ("Slider", "A bar with a thumb to slide, for choosing a number in a range."),
           ("format as decimal", "A Math block that rounds a number to so many decimal places."),
           ("local variable", "A variable that only the blocks inside its own block can use.")],
    icon="i-scales")

# ------------------------------------------------------ day 8: number detective

a = App("NumberDetective")
d8 = []
a.set("Screen1", Title="Number Detective", AlignHorizontal="Center : 3", BackgroundColor="#FFF3E0")
a.add("LabelClue", "Label", Text="I am thinking of a number from 1 to 100. Can you find it?", FontSize="20",
      Width="Fill parent", TextAlignment="center : 1")
d8.append(Step(
    "Set the scene",
    "The phone thinks of a secret number, and you are the detective: every guess gets a clue, too high or too "
    "low, until the case is closed.\n\n"
    "Start a new project called `NumberDetective`. Set Screen1's **Title** to `Number Detective`, "
    "**AlignHorizontal** to **Center** and **BackgroundColor** to a pale orange, with **Custom**. Add a Label "
    "called `LabelClue`, saying `I am thinking of a number from 1 to 100. Can you find it?`, with **FontSize** "
    "`20`, **Width** Fill parent and **TextAlignment** center.",
    pic=a.designer("The detective's question, across the top.", "The Designer with LabelClue on a pale orange "
                   "screen", select="LabelClue", props=["FontSize", "Text", "TextAlignment", "Width"])))

a.add("TextBoxGuess", "TextBox", Hint="Your guess", NumbersOnly=True, FontSize="24", Width="200px",
      TextAlignment="center : 1")
a.add("HorizontalArrangement1", "HorizontalArrangement")
a.add("ButtonGuess", "Button", parent="HorizontalArrangement1", Text="Guess", FontSize="18", BackgroundColor="Orange")
a.add("ButtonNew", "Button", parent="HorizontalArrangement1", Text="New game", FontSize="18")
a.add("LabelHint", "Label", Text="", FontSize="36", FontBold=True, TextColor="#BF360C")
a.add("LabelGuesses", "Label", Text="Guesses: 0", FontSize="16")
d8.append(Step(
    "A box, two buttons and two labels",
    "Add a TextBox called `TextBoxGuess`, with the **Hint** `Your guess`, **NumbersOnly** ticked, **FontSize** "
    "`24`, **Width** `200` pixels and **TextAlignment** center. Under it, put a **HorizontalArrangement** with "
    "two buttons in it: `ButtonGuess`, orange, saying `Guess`, and `ButtonNew`, saying `New game`, both with "
    "**FontSize** `18`.\n\n"
    "Then add two Labels. `LabelHint` will give the clues, so make it big: empty **Text**, **FontSize** `36`, "
    "bold, with a deep orange **TextColor**. `LabelGuesses` says `Guesses: 0`.",
    pic=a.designer("A box for the guess, two buttons, and labels for the clue and the count.", "The Designer with "
                   "TextBoxGuess, the Guess and New game buttons in a row, and LabelHint chosen", select="LabelHint",
                   props=["FontBold", "FontSize", "Text", "TextColor"])))

secret = global_("secret", num(0))
guesses = global_("guesses", num(0))
new_game = proc("newGame", setg("secret", rand_int(num(1), num(100))), setg("guesses", num(0)),
                set_("LabelGuesses", "Text", text("Guesses: 0")), set_("LabelHint", "Text", text("")))
start = when("Screen1", "Initialize", callp("newGame"))
new_btn = when("ButtonNew", "Click", callp("newGame"))
a.add_blocks(secret, guesses, new_game, start, new_btn)
d8.append(Step(
    "Think of a number",
    "Go to **Blocks** and make two globals: `secret`, the number to find, and `guesses`, how many tries so far. "
    "Both start at 0.\n\n"
    "Then a procedure, `newGame`, starts a case: it sets `secret` to a **random integer from 1 to 100**, sets "
    "`guesses` back to 0, and resets the two labels. Call it in **when Screen1.Initialize**, so a game starts "
    "when the app opens, and in **when ButtonNew.Click**.",
    pic=a.blocks_editor("A secret number, chosen when the app starts and for every new game.", "globals secret and "
                        "guesses; to newGame sets secret to a random integer from 1 to 100, guesses to 0 and resets "
                        "the labels; Screen1.Initialize and ButtonNew.Click both call newGame",
                        new=[secret, guesses, new_game, start, new_btn])))

GUESS = get("TextBoxGuess", "Text")
FOUND = [set_("LabelHint", "Text", text("Found it!"))]
clue = ifs((compare(GUESS, ">", getg("secret")), [set_("LabelHint", "Text", text("Too high!"))]),
           (compare(GUESS, "<", getg("secret")), [set_("LabelHint", "Text", text("Too low!"))]),
           else_=FOUND)
check1 = when("ButtonGuess", "Click", clue)
a.add_blocks(check1)
d8.append(Step(
    "Higher or lower?",
    "A guess can be too high, too low or right: three answers, but **if then else** only has two. So drag an "
    "**if then** block into **when ButtonGuess.Click**, click its blue gear, and drag an **else if** and then an "
    "**else** into the small if block that pops up. Now it has three parts.\n\n"
    "They are tested from the top. If the guess is more than `secret`, say `Too high!`. Else, if it is less, say "
    "`Too low!`. Else it must be equal, so say `Found it!`. The **>** and **<** are on the drop down of the "
    "**=** block in **Math**.",
    pics=[a.blocks_editor("Three parts: too high, too low, or found it.", "when ButtonGuess.Click if "
                          "TextBoxGuess.Text is more than secret set LabelHint.Text to Too high!, else if it is less "
                          "set it to Too low!, else set it to Found it!", new=[check1], only=[check1]),
          a.phone("70 is too high.", "The app on a phone with 70 typed in and the clue Too high!",
                  state={"TextBoxGuess": {"Text": "70"}, "LabelHint": {"Text": "Too high!"}}, tap="ButtonGuess")],
    tip="Only one part ever runs: an **else if** is tested only if every test above it was false."))

a.add("Notifier1", "Notifier")
COUNT = [setg("guesses", add(getg("guesses"), num(1))),
         set_("LabelGuesses", "Text", join(text("Guesses: "), getg("guesses")))]
EMPTY = is_empty(GUESS)
ASK = [call("Notifier1", "ShowAlert", ("notice", text("Type a number first")))]
check2 = when("ButtonGuess", "Click", if_(EMPTY, ASK, COUNT + [clue, set_("TextBoxGuess", "Text", text(""))]))
a.replace_block(check1, check2)
d8.append(Step(
    "Count the guesses",
    "Every guess should add 1 to `guesses`, show it, and empty the box ready for the next one. But as in Bill "
    "Splitter, an empty box gives an error, so add a **Notifier** from **User Interface** and check first.\n\n"
    "Put an **if then else** in the click block. If the box **is empty**, **call Notifier1.ShowAlert** asks for "
    "a number. Else, count the guess and show it, then drag in the whole three part if block from the last step, "
    "and last of all set the box's text to an empty text block.",
    pics=[a.blocks_editor("Check the box, count the guess, give a clue, empty the box.", "when ButtonGuess.Click if "
                          "TextBoxGuess.Text is empty show an alert, else add 1 to guesses, show it, give the clue "
                          "and empty the box", new=[check2], only=[check2]),
          a.phone("Three guesses so far, and the last was too low.", "The app on a phone with an empty box, the clue "
                  "Too low! and Guesses: 3", state={"LabelHint": {"Text": "Too low!"},
                                                    "LabelGuesses": {"Text": "Guesses: 3"}})]))

closed = [set_("LabelHint", "Text", text("Found it!")),
          call("Notifier1", "ShowChooseDialog",
               ("message", join(text("You found "), getg("secret"), text(" in "), getg("guesses"),
                                text(" guesses."))),
               ("title", text("Case closed!")), ("button1Text", text("Play again")), ("button2Text", text("Not now")),
               ("cancelable", boolean(False)))]
clue2 = ifs(clue["branches"][0], clue["branches"][1], else_=closed)
check3 = when("ButtonGuess", "Click", if_(EMPTY, ASK, COUNT + [clue2, set_("TextBoxGuess", "Text", text(""))]))
again = when("Notifier1", "AfterChoosing",
             if_(text_compare(getp("choice"), "=", text("Play again")), [callp("newGame")]), params=("choice",))
a.replace_block(check2, check3)
a.add_blocks(again)
d8.append(Step(
    "Case closed",
    "When the number is found, a **dialog** closes the case. In the **else** part, under the set block, add "
    "**call Notifier1.ShowChooseDialog**. It shows a title and a message, here made with a **join**, in a box "
    "with two buttons. **cancelable** `false` means it has no Cancel button as well.\n\n"
    "When a button is tapped, **when Notifier1.AfterChoosing** happens, and `choice` is the words on that "
    "button. If it is `Play again`, call `newGame`. Not now just closes the dialog, and New game is there "
    "whenever you want it.",
    pics=[a.blocks_editor("Found it: a dialog, and a new game if you want one.", "The else part now also calls "
                          "Notifier1.ShowChooseDialog with the message You found, secret, in, guesses, guesses, the "
                          "title Case closed! and the buttons Play again and Not now; when Notifier1.AfterChoosing "
                          "if choice is Play again call newGame", new=[check3, again], only=[check3, again]),
          a.phone("Case closed!", "The app on a phone with a dialog saying You found 42 in 6 guesses.",
                  state={"LabelHint": {"Text": "Found it!"}, "LabelGuesses": {"Text": "Guesses: 6"}},
                  dialog=("Case closed!", "You found 42 in 6 guesses.", ["Not now", "Play again"]),
                  tap="dialog-Play again")]))

d8.append(Step(
    "Crack the case",
    "Connect the Companion and play. A good detective starts in the middle, with 50. If that is too low, the "
    "number is from 51 to 100, so the next guess goes in the middle of those, at 75, and so on. That way you "
    "can always find it in 7 guesses or fewer. Can you?",
    pic=a.phone("Start in the middle: 50 is too low, so it is from 51 to 100.", "The finished app on a phone with "
                "50 typed in and the clue Too low!", state={"TextBoxGuess": {"Text": "50"},
                                                           "LabelHint": {"Text": "Too low!"},
                                                           "LabelGuesses": {"Text": "Guesses: 1"}},
                tap="ButtonGuess")))

low, high = global_("low", num(1)), global_("high", num(100))
RANGE = set_("LabelClue", "Text", join(text("It is between "), getg("low"), text(" and "), getg("high")))
notebook = ifs((clue["branches"][0][0], [clue["branches"][0][1][0],
                                         setg("high", minmax("min", getg("high"), sub(GUESS, num(1))))]),
               (clue["branches"][1][0], [clue["branches"][1][1][0],
                                         setg("low", minmax("max", getg("low"), add(GUESS, num(1))))]),
               else_=closed)
note = when("ButtonGuess", "Click", if_(EMPTY, ASK, COUNT + [notebook, RANGE, set_("TextBoxGuess", "Text",
                                                                                    text(""))]))
new_game2 = proc("newGame", *(new_game["body"] + [setg("low", num(1)), setg("high", num(100)), RANGE]))
nb = a.snapshot()
nb.add_blocks(low, high, first=True)
nb.replace_block(new_game, new_game2)
nb.replace_block(check3, note)
CLOSE = 5
nearly = ifs((compare(GUESS, ">", getg("secret")),
              [if_(compare(sub(GUESS, getg("secret")), "≤", num(CLOSE)),
                   [set_("LabelHint", "Text", text("A little too high!"))],
                   [set_("LabelHint", "Text", text("Too high!"))])]),
             (compare(GUESS, "<", getg("secret")),
              [if_(compare(sub(getg("secret"), GUESS), "≤", num(CLOSE)),
                   [set_("LabelHint", "Text", text("A little too low!"))],
                   [set_("LabelHint", "Text", text("Too low!"))])]),
             else_=closed)
near = when("ButtonGuess", "Click", if_(EMPTY, ASK, COUNT + [nearly, set_("TextBoxGuess", "Text", text(""))]))

DAY8 = Project(
    8, "number-detective", "Number Detective",
    "Find the phone's secret number from 1 to 100 with clues, too high or too low, in as few guesses as you can.",
    "45 to 60 minutes",
    ["Make a choice between three or more answers with else if", "Show a dialog with buttons, and act on the choice",
     "Start a new game from two places with one procedure", "Find a number fast by halving the choices"],
    [COMPUTER, PHONE, "Days 2 and 4, for random numbers, globals and procedures"],
    d8,
    ["Every new game picks a new secret number from 1 to 100.",
     "A guess gives the clue Too high!, Too low! or Found it!.",
     "Each guess adds 1 to the count, and the box empties ready for the next.",
     "An empty box shows Type a number first, and does not count as a guess.",
     "Finding the number shows a dialog, and Play again starts a new game."],
    [Challenge("Nearly!",
               "When a guess is within 5 of the number, say `A little too high!` or `A little too low!` instead.",
               hint="Inside the too high part, put an **if then else**: if the guess minus `secret` is **≤** 5, say "
                    "A little too high!, else say Too high!. In the too low part, test `secret` minus the guess.",
               pic=_answer(a, check3, near, "Each clue part now has its own if then else.", "The click block where "
                           "the too high part tests whether the guess minus secret is at most 5, and the too low "
                           "part tests secret minus the guess")),
     Challenge("A detective's notebook",
               "Show where the number must be, such as `It is between 51 and 100`, after every guess.",
               hint="Two more globals, `low` and `high`, start at 1 and 100: set them back in `newGame` too. Too "
                    "high means the number is below the guess, so `high` becomes the guess minus 1; too low means "
                    "`low` becomes the guess plus 1. A careless guess outside the range must not widen it, so take "
                    "the **min** or **max**, from Math, with the old value. Then show both in `LabelClue`.",
               pic=nb.blocks_editor("Narrow the range with min and max, then show it.", "globals low and high; "
                                    "newGame also sets them to 1 and 100 and shows the range; the click block sets "
                                    "high to the min of high and the guess minus 1, or low to the max of low and "
                                    "the guess plus 1, then shows It is between low and high",
                                    new=[low, high, new_game2, note], only=[low, high, new_game2, note])),
     Challenge("Hard cases",
               "Add a hard level, with a number from 1 to 1000.",
               hint="Keep the top number in a global `top`, and use it in the random block and in LabelClue's "
                    "text. A second button, or a Spinner, can set `top` to 100 or 1000 and call `newGame`. How "
                    "many guesses does halving need for 1000?")],
    """
## Timing

1. 10 minutes: steps 1 and 2, the Designer.
2. 10 minutes: step 3, the globals and `newGame`.
3. 20 minutes: steps 4 and 5. The gear (the mutator) is fiddly the first time: show adding **else if** and **else** on the board.
4. 10 minutes: step 6, then play.

## Mistakes to look out for

1. An **else if** added in the gear's small block, but no **else**: when the guess is right, nothing happens.
2. **>** and **<** swapped, so every clue is the wrong way round.
3. The box emptied before the clue is worked out: the clue then compares an empty box, which gives an error. Emptying the box comes last.
4. `newGame` not called in **when Screen1.Initialize**: `secret` stays 0, so every guess is too high.
5. `Play again` typed with a small p in the test: **compare texts** checks capitals too, so the button never starts a game.

## Going further

Halving the choices every time is called **binary search**. Each guess halves the numbers left, so 100 numbers take at most 7 guesses, and a million take at most 20. It is how computers search a sorted list, and it is on every GCSE Computer Science specification.
""",
    words=[("else if", "One more test, tried only when the tests above it were false."),
           ("Notifier", "A non visible component that shows messages and dialogs."),
           ("dialog", "A box over the app with a message and buttons to tap."),
           ("binary search", "Finding something by halving the choices every time.")],
    icon="i-search")

# ---------------------------------------------------- day 9: talking phrasebook

a = App("Phrasebook")
d9 = []
a.set("Screen1", Title="Talking Phrasebook", AlignHorizontal="Center : 3")
a.add("LabelTop", "Label", Text="Choose a language, then tap a phrase.", FontSize="16")
a.add("LanguagePicker", "Spinner", ElementsFromString="French,Spanish,German", Selection="French",
      Prompt="Choose a language", Width="Fill parent")
d9.append(Step(
    "Choose a language",
    "This app is a phrasebook for a trip abroad: choose a language, tap a phrase, and the phone shows it and "
    "says it out loud.\n\n"
    "Start a new project called `Phrasebook`. Set Screen1's **Title** to `Talking Phrasebook` and "
    "**AlignHorizontal** to **Center**, and add a Label saying `Choose a language, then tap a phrase.`, with "
    "**FontSize** `16`.\n\n"
    "Under it, drag a **Spinner** from **User Interface** and call it `LanguagePicker`. A Spinner is a drop down "
    "list: tap it and the choices pop up. Set its **ElementsFromString** to `French,Spanish,German`, the choices "
    "with commas between them, its **Selection** to `French`, the choice it starts on, its **Prompt** to "
    "`Choose a language` and its **Width** to Fill parent.",
    pic=a.designer("A Spinner with three languages, starting on French.", "The Designer with LanguagePicker "
                   "chosen", drag="Spinner", props=["ElementsFromString", "Prompt", "Selection", "Width"])))

PHRASES = ["Hello", "Thank you", "Please", "How much is it?", "Where is the station?", "I would like an ice cream"]
a.add("LabelSaid", "Label", Text="", FontSize="26", FontBold=True, TextColor="#0D47A1", Width="Fill parent",
      TextAlignment="center : 1")
a.add("PhraseList", "ListView", ElementsFromString=",".join(PHRASES), Width="Fill parent", Height="Fill parent",
      BackgroundColor="White", TextColor="Black", FontSize="18", DividerColor="Light Gray")
a.add("TextToSpeech1", "TextToSpeech")
d9.append(Step(
    "A list of phrases",
    "Add a Label called `LabelSaid`, which will show each phrase in the new language: empty **Text**, "
    "**FontSize** `26`, bold, with a dark blue **TextColor**, **Width** Fill parent and **TextAlignment** "
    "center.\n\n"
    "Under it, add a **ListView** from **User Interface** and call it `PhraseList`. A ListView is a list you can "
    "scroll and tap. Set its **ElementsFromString** to the phrases, again with commas between them:\n\n"
    "`" + ",".join(PHRASES) + "`\n\n"
    "Then set its **Width** and **Height** to Fill parent, **BackgroundColor** White, **TextColor** Black, "
    "**FontSize** `18` and **DividerColor** Light Gray. Last of all, add a **TextToSpeech** from **Media**.",
    pic=a.designer("A label for the translation, and the phrases in a ListView.", "The Designer with LabelSaid, "
                   "the PhraseList ListView and TextToSpeech1", select="PhraseList", drag="ListView",
                   props=["BackgroundColor", "DividerColor", "ElementsFromString", "FontSize", "Height",
                          "TextColor", "Width"])))

SAY = call("TextToSpeech1", "Speak", ("message", get("LabelSaid", "Text")))
pick1 = when("PhraseList", "AfterPicking", set_("LabelSaid", "Text", get("PhraseList", "Selection")), SAY)
a.add_blocks(pick1)
d9.append(Step(
    "Tap and speak",
    "Go to **Blocks**. **when PhraseList.AfterPicking** happens when a phrase is tapped, and "
    "**PhraseList.Selection** is the phrase. Set LabelSaid's text to it, then speak LabelSaid's text with "
    "**call TextToSpeech1.Speak**, as in Talk Back.\n\n"
    "Connect the Companion and tap a phrase. It works, but only in English so far.",
    pics=[a.blocks_editor("Show the phrase that was tapped, and say it.", "when PhraseList.AfterPicking set "
                          "LabelSaid.Text to PhraseList.Selection, then call TextToSpeech1.Speak with "
                          "LabelSaid.Text", new=[pick1]),
          a.phone("So far, every phrase is in English.", "The app on a phone saying Where is the station?",
                  state={"LabelSaid": {"Text": "Where is the station?"}},
                  speech="Where is the station?")]))

LANGS = [("French", "fr", "french", ["Bonjour", "Merci", "S'il vous plaît", "C'est combien ?", "Où est la gare ?",
                                     "Je voudrais une glace"]),
         ("Spanish", "es", "spanish", ["Hola", "Gracias", "Por favor", "¿Cuánto cuesta?",
                                       "¿Dónde está la estación?", "Quisiera un helado"]),
         ("German", "de", "german", ["Hallo", "Danke", "Bitte", "Wie viel kostet das?", "Wo ist der Bahnhof?",
                                     "Ich möchte ein Eis"])]
lists = [global_(var, make_list(*[text(p) for p in words])) for _, _, var, words in LANGS]
a.add_blocks(*lists, first=True)
d9.append(Step(
    "The translations",
    "Make three global lists, one for each language, with **make a list** from **Lists**. Use its gear to give "
    "it six sockets. The phrases must be in exactly the same order as in the ListView: Hello first, then Thank "
    "you, and so on. Then item 5 of every list is Where is the station?, each in a different language.\n\n"
    "For letters such as é and ñ on a computer, copy them from here: é è ê à â ç ô î ù á í ó ú ñ ü ö ä ß ¿",
    pic=a.blocks_editor("The same six phrases in French, Spanish and German.", "Three initialize global blocks, "
                        "french, spanish and german, each a list of the six phrases in that language",
                        new=lists, only=lists),
    watch="The lists must match the ListView exactly. If one phrase is missing, every phrase after it comes out "
          "wrong."))


def _say(lang, code, var, *extra):
    return (text_compare(get("LanguagePicker", "Selection"), "=", text(lang)),
            [set_("TextToSpeech1", "Language", text(code)),
             set_("LabelSaid", "Text", select_item(getg(var), get("PhraseList", "SelectionIndex")))] + list(extra))


fr, es, de = (_say(lang, code, var) for lang, code, var, _ in LANGS)
pick2 = when("PhraseList", "AfterPicking", ifs(fr, es, else_=de[1]), SAY)
a.replace_block(pick1, pick2)
d9.append(Step(
    "Speak the right language",
    "**PhraseList.SelectionIndex** is the position of the phrase that was tapped: 1 for Hello, 5 for Where is "
    "the station?. **select list item**, from **Lists**, takes the item at that position from a list, so it finds "
    "the same phrase in another language.\n\n"
    "Which list? That depends on the Spinner's **Selection**, so test it with **if**, **else if** and **else**, "
    "as in Number Detective, using **compare texts**. Each part sets LabelSaid's text from its own list, and sets "
    "the voice's **Language** too: `fr` for French, `es` for Spanish and `de` for German, which is Deutsch in "
    "German. Then the speak block, after the if block, says the phrase in the right accent.",
    pics=[a.blocks_editor("Pick the list, and the voice, by the language chosen.", "when PhraseList.AfterPicking: "
                          "if LanguagePicker.Selection is French set TextToSpeech1.Language to fr and LabelSaid.Text "
                          "to the item of french at PhraseList.SelectionIndex; else if Spanish, es and spanish; else "
                          "de and german; then speak LabelSaid.Text", new=[pick2], only=[pick2]),
          a.phone("Where is the station?, in Spanish.", "The app on a phone with Spanish chosen, saying ¿Dónde está la "
                  "estación?", state={"LanguagePicker": {"Selection": "Spanish"},
                                       "LabelSaid": {"Text": "¿Dónde está la estación?"}},
                  speech="¿Dónde está la estación?")]))

d9.append(Step(
    "Bon voyage!",
    "Connect the Companion, choose a language and tap away. If the voice still sounds English, the phone needs "
    "a voice for that language: it can be added in the phone's settings, under text to speech or spoken content.",
    pic=a.phone("Ich möchte ein Eis: I would like an ice cream.", "The finished app on a phone with German chosen, "
                "saying Ich möchte ein Eis", state={"LanguagePicker": {"Selection": "German"},
                                                    "LabelSaid": {"Text": "Ich möchte ein Eis"}},
                speech="Ich möchte ein Eis")))

ITALIAN = ["Ciao", "Grazie", "Per favore", "Quanto costa?", "Dov'è la stazione?", "Vorrei un gelato"]
it_list = global_("italian", make_list(*[text(p) for p in ITALIAN]))
it_pick = when("PhraseList", "AfterPicking", ifs(fr, es, _say("Italian", "it", "italian"), else_=de[1]), SAY)
it_app = a.snapshot()
it_app.set("LanguagePicker", ElementsFromString="French,Spanish,Italian,German")
it_app.add_blocks(it_list, first=True)
it_app.replace_block(pick2, it_pick)
slow_pick = when("PhraseList", "AfterPicking", pick2["body"][0], set_("TextToSpeech1", "SpeechRate", num(1)), SAY)
slow_btn = when("ButtonSlow", "Click", set_("TextToSpeech1", "SpeechRate", num(0.6)), SAY)
slow_app = a.snapshot()
slow_app.add("ButtonSlow", "Button", before="PhraseList", Text="Slowly, please")
slow_app.replace_block(pick2, slow_pick)
slow_app.add_blocks(slow_btn)

DAY9 = Project(
    9, "talking-phrasebook", "Talking Phrasebook",
    "Build a phrasebook for a trip abroad: choose French, Spanish or German, tap a phrase, and the phone says it "
    "with the right accent.",
    "45 to 60 minutes",
    ["Offer choices with a Spinner and a ListView", "Find the same position in another list with SelectionIndex",
     "Choose between three lists with if, else if and else", "Change the voice's language"],
    [COMPUTER, PHONE, "Days 4 and 8, for lists and else if"],
    d9,
    ["The Spinner offers French, Spanish and German, and starts on French.",
     "Tapping a phrase shows it in the chosen language.",
     "The phone says it with that language's accent.",
     "Every phrase matches: Thank you is Merci, Gracias or Danke."],
    [Challenge("Slowly, please",
               "Add a button that says the phrase again, slowly.",
               hint="A new Button that sets TextToSpeech1's **SpeechRate** to `0.6`, then speaks LabelSaid's text. "
                    "In AfterPicking, set **SpeechRate** back to `1` before speaking, so taps on the list are at "
                    "normal speed.",
               pic=slow_app.blocks_editor("A slow button, and normal speed for the list.", "when "
                                          "PhraseList.AfterPicking now sets TextToSpeech1.SpeechRate to 1 before "
                                          "speaking; when ButtonSlow.Click sets it to 0.6 and speaks LabelSaid.Text",
                                          new=[slow_pick, slow_btn], only=[slow_pick, slow_btn])),
     Challenge("Italiano",
               "Add Italian. The six phrases are " + ", ".join(ITALIAN) + ".",
               hint="Add `Italian` to the Spinner's **ElementsFromString**, make a global list `italian` in the "
                    "same order, and give the if block one more **else if**, with the language code `it`.",
               pic=it_app.blocks_editor("One more list and one more else if.", "A global italian list, and an else "
                                        "if in AfterPicking that sets the Language to it and LabelSaid.Text from "
                                        "italian", new=[it_list, it_pick], only=[it_list, it_pick])),
     Challenge("Test yourself",
               "Make a quiz: the phone says a phrase in the language, and you tap the English.",
               hint="A Quiz button picks a **random integer from 1 to 6**, keeps it in a global and speaks that "
                    "item of the language's list. Then AfterPicking checks whether **PhraseList.SelectionIndex** "
                    "is the same number, and says whether you were right.")],
    """
## Timing

1. 15 minutes: steps 1 and 2, the Designer. The phrases are easy to mistype: check them before moving on.
2. 15 minutes: steps 3 and 4. Typing the accents takes time on a computer: let students copy them from the page.
3. 20 minutes: steps 5 and 6.

## Mistakes to look out for

1. A list in a different order from the ListView, or with a phrase missing: the wrong translations come up.
2. **PhraseList.Selection** in **select list item** instead of **SelectionIndex**: Selection is the phrase's words, not a position, so App Inventor shows an error.
3. A language name in the **Language** block, such as `French`, instead of its code, `fr`: the voice keeps its English accent.
4. A different spelling in the test and the Spinner, such as `german` and `German`: compare texts checks capitals, so that language falls into the wrong part.
5. No voice for a language on the phone: it reads the phrase with an English accent. Voices can be added in the phone's settings.

## Going further

Ask a languages teacher for the phrases their classes are learning, and build a phrasebook for a school trip. App Inventor also has a **Translator** component, which sends words to a translation service over the internet: comparing its answers with phrases written by a person makes a good discussion about how reliable machine translation is.
""",
    words=[("Spinner", "A drop down list that shows one choice and pops up the rest."),
           ("ListView", "A list on the screen that you can scroll and tap."),
           ("SelectionIndex", "The position of the chosen item in a list, from 1."),
           ("language code", "A short name for a language, such as fr for French.")],
    icon="i-language")

# ------------------------------------------------------- day 10: reaction timer

a = App("ReactionTimer")
d10 = []
a.set("Screen1", Title="Reaction Timer", AlignHorizontal="Center : 3", BackgroundColor="#212121")
a.add("LabelInfo", "Label", Text="Tap the pad to start. When it turns green, tap it as fast as you can!",
      FontSize="18", TextColor="White", Width="Fill parent", TextAlignment="center : 1")
a.add("ButtonPad", "Button", Text="Tap to start", FontSize="30", FontBold=True, Width="Fill parent",
      Height="300px", Shape="rounded", BackgroundColor="Gray", TextColor="White")
a.add("LabelTime", "Label", Text="", FontSize="28", FontBold=True, TextColor="Yellow")
a.add("LabelBest", "Label", Text="Best: none yet", FontSize="18", TextColor="White")
d10.append(Step(
    "The pad",
    "How fast are your reactions? Tap a pad, wait for it to turn green, then tap it again as fast as you can: "
    "the app times you to the millisecond.\n\n"
    "Start a new project called `ReactionTimer`. Set Screen1's **Title** to `Reaction Timer`, "
    "**AlignHorizontal** to **Center** and **BackgroundColor** to a dark grey, with **Custom**. Add a white "
    "Label with the instructions, then a Button called `ButtonPad`, the pad: **Text** `Tap to start`, "
    "**FontSize** `30`, bold, **Width** Fill parent, **Height** `300` pixels, **Shape** rounded, "
    "**BackgroundColor** Gray and **TextColor** White.\n\n"
    "Under it, add two Labels: `LabelTime`, empty, big, bold and yellow, for each time, and `LabelBest`, white, "
    "saying `Best: none yet`.",
    pic=a.designer("A big grey pad, with labels for the time and the best.", "The Designer with the instructions, "
                   "a big grey Tap to start button and two labels", select="ButtonPad",
                   props=["BackgroundColor", "FontBold", "FontSize", "Height", "Width", "Shape", "Text",
                          "TextColor"])))

a.add("ClockWait", "Clock", TimerEnabled=False)
d10.append(Step(
    "A clock that waits",
    "The pad must turn green after a wait you cannot guess. Add a **Clock** from **Sensors** and call it "
    "`ClockWait`. Untick its **TimerEnabled**, so it does not start ticking when the app opens: the blocks will "
    "start it.",
    pic=a.designer("ClockWait, switched off until the blocks need it.", "The Designer with ClockWait chosen and "
                   "TimerEnabled unticked", drag="Clock", props=["TimerEnabled"])))

STATE = getg("state")


def is_state(name):
    return text_compare(STATE, "=", text(name))


def pad(words, colour_name):
    return [set_("ButtonPad", "Text", text(words)), set_("ButtonPad", "BackgroundColor", colour(colour_name))]


state = global_("state", text("ready"))
WAIT = [setg("state", text("waiting"))] + pad("Wait for green", "Red") + [
    set_("ClockWait", "TimerInterval", rand_int(num(2000), num(5000))),
    set_("ClockWait", "TimerEnabled", boolean(True))]
press1 = when("ButtonPad", "TouchDown", if_(is_state("ready"), WAIT))
go1 = when("ClockWait", "Timer", set_("ClockWait", "TimerEnabled", boolean(False)), setg("state", text("go")),
           *pad("TAP!", "Green"))
a.add_blocks(state, press1, go1)
d10.append(Step(
    "Wait for green",
    "The app is always in one of three **states**: `ready` to start, `waiting` for green, or `go`. A global "
    "`state` keeps track, and starts as `ready`.\n\n"
    "**when ButtonPad.TouchDown** happens the moment a finger touches the pad, sooner than **Click**, which "
    "waits for the finger to lift. If the state is `ready`, it becomes `waiting`: the pad turns red, and the "
    "clock's **TimerInterval** is set to a random 2000 to 5000 milliseconds, 2 to 5 seconds, before it is "
    "switched on.\n\n"
    "**when ClockWait.Timer** happens when that time is up. It switches the clock off, so it only ticks once, "
    "then makes the state `go` and turns the pad green.",
    pics=[a.blocks_editor("Touch to start the wait; the clock turns the pad green.", "global state is ready; when "
                          "ButtonPad.TouchDown if state is ready, set it to waiting, make the pad red, set "
                          "ClockWait.TimerInterval to a random integer from 2000 to 5000 and switch the clock on; "
                          "when ClockWait.Timer switch it off, set state to go and make the pad green",
                          new=[state, press1, go1]),
          a.phone("Waiting for green.", "The app on a phone with a red pad saying Wait for green",
                  state={"ButtonPad": {"Text": "Wait for green", "BackgroundColor": "Red"}}, tap="ButtonPad")]))

start_time = global_("startTime", num(0))
NOW = callv("ClockWait", "SystemTime")
go2 = when("ClockWait", "Timer", *(go1["body"] + [setg("startTime", NOW)]))
SHOW = [set_("LabelTime", "Text", join(getp("time"), text(" ms")))]
DONE = [setg("state", text("ready"))] + pad("Tap to go again", "Gray")
TIMED = [local_("time", sub(NOW, getg("startTime")), *SHOW)] + DONE
press2 = when("ButtonPad", "TouchDown", ifs((is_state("ready"), WAIT), (is_state("go"), TIMED)))
a.add_blocks(start_time, first=True)
a.replace_block(go1, go2)
a.replace_block(press1, press2)
d10.append(Step(
    "How fast?",
    "**call ClockWait.SystemTime** gives the phone's clock in milliseconds. Make a global `startTime`, and set "
    "it to the clock's time at the end of **when ClockWait.Timer**, the moment the pad turns green.\n\n"
    "Then give the if block in TouchDown an **else if**, with its gear, for the `go` state. The time now minus "
    "`startTime` is how long you took: your **reaction time**. A local variable, `time`, keeps it while it is "
    "shown in milliseconds, then the state goes back to `ready` and the pad to grey.",
    pics=[a.blocks_editor("Note the time at green, and take it away from the time of the touch.", "global startTime; "
                          "ClockWait.Timer now also sets startTime to ClockWait.SystemTime; TouchDown has an else "
                          "if for go that sets a local time to SystemTime minus startTime, shows it in ms, and goes "
                          "back to ready", new=[start_time, go2, press2], only=[start_time, go2, press2]),
          a.phone("312 milliseconds: about a third of a second.", "The app on a phone with a grey pad saying Tap to "
                  "go again and 312 ms under it", state={"ButtonPad": {"Text": "Tap to go again"},
                                                         "LabelTime": {"Text": "312 ms"}})]))

SOON = [set_("ClockWait", "TimerEnabled", boolean(False)), setg("state", text("ready"))] + \
    pad("Too soon! Tap to try again", "Gray")
press3 = when("ButtonPad", "TouchDown", ifs((is_state("ready"), WAIT), (is_state("go"), TIMED),
                                            (is_state("waiting"), SOON)))
a.replace_block(press2, press3)
d10.append(Step(
    "Too soon!",
    "Now try to cheat: tap the red pad again and again, as fast as you can. One tap is bound to land just after "
    "it turns green, for a time no one could really manage.\n\n"
    "So add one more **else if**, for the `waiting` state. Touching the pad while it is red switches the clock "
    "off before it can turn the pad green, sets the state back to `ready`, and says `Too soon!`.",
    pics=[a.blocks_editor("A touch while waiting stops the clock: no cheating.", "TouchDown has a third part: else "
                          "if state is waiting, switch ClockWait off, set state to ready and make the pad say Too "
                          "soon! Tap to try again", new=[press3], only=[press3]),
          a.phone("Too soon!", "The app on a phone with the pad saying Too soon! Tap to try again",
                  state={"ButtonPad": {"Text": "Too soon! Tap to try again"}}, tap="ButtonPad")]))

a.add("TinyDB1", "TinyDB", Namespace="ReactionTimer")
best = global_("best", num(0))
BEST_TEXT = set_("LabelBest", "Text", join(text("Best: "), getg("best"), text(" ms")))
init = when("Screen1", "Initialize",
            setg("best", callv("TinyDB1", "GetValue", ("tag", text("best")), ("valueIfTagNotThere", num(0)))),
            if_(compare(getg("best"), ">", num(0)), [BEST_TEXT]))
NEW_BEST = if_(or_(compare(getg("best"), "=", num(0)), compare(getp("time"), "<", getg("best"))),
               [setg("best", getp("time")),
                call("TinyDB1", "StoreValue", ("tag", text("best")), ("valueToStore", getg("best"))), BEST_TEXT])
TIMED2 = [local_("time", sub(NOW, getg("startTime")), *(SHOW + [NEW_BEST]))] + DONE
press4 = when("ButtonPad", "TouchDown", ifs((is_state("ready"), WAIT), (is_state("go"), TIMED2),
                                            (is_state("waiting"), SOON)))
a.add_blocks(best, first=True)
a.add_blocks(init)
a.replace_block(press3, press4)
d10.append(Step(
    "Your best time",
    "A **TinyDB**, from **Storage**, keeps values on the phone, even after the app is closed. Add one and set "
    "its **Namespace** to `ReactionTimer`, which keeps this app's values apart from other apps'.\n\n"
    "A global `best` holds the best time so far, with 0 meaning there is none yet. When the app opens, **call "
    "TinyDB1.GetValue** reads the value stored under the tag `best`, or gives 0 if nothing has been stored, and "
    "shows it if there is one.\n\n"
    "After each go, inside the local block, check: if there is no best yet, **or** this time is lower than "
    "`best`, it becomes the new best. **call TinyDB1.StoreValue** saves it under the tag `best`, and LabelBest "
    "shows it.",
    pics=[a.designer("TinyDB1, storage on the phone.", "The Designer with TinyDB1 chosen and its Namespace set to "
                     "ReactionTimer", drag="TinyDB", props=["Namespace"]),
          a.blocks_editor("Read the best time when the app opens, and save a new one.", "global best; when "
                          "Screen1.Initialize set best to TinyDB1.GetValue tag best, or 0, and show it if it is more "
                          "than 0; in the go part, if best is 0 or time is less than best, set best to time, store it "
                          "with TinyDB1.StoreValue and show it", new=[best, init, press4],
                          only=[best, init, press4])]))

d10.append(Step(
    "Test your reactions",
    "Connect the Companion and have a go. Most people take about a quarter of a second, 250 milliseconds, and "
    "the phone itself adds a little. To check the best time is saved, close the Companion, then connect it "
    "again: when the app opens, it reads the best time back.",
    pic=a.phone("A new go, and the best so far.", "The finished app on a phone: a grey pad, 268 ms, and Best: 241 ms",
                state={"ButtonPad": {"Text": "Tap to go again"}, "LabelTime": {"Text": "268 ms"},
                       "LabelBest": {"Text": "Best: 241 ms"}})))

rate = [set_("LabelTime", "Text", join(getp("time"), text(" ms")))]
RATING = ifs((compare(getp("time"), "<", num(250)), [set_("LabelInfo", "Text", text("Lightning!"))]),
             (compare(getp("time"), "<", num(350)), [set_("LabelInfo", "Text", text("Quick!"))]),
             else_=[set_("LabelInfo", "Text", text("Keep practising"))])
press_rate = when("ButtonPad", "TouchDown", ifs(
    (is_state("ready"), WAIT),
    (is_state("go"), [local_("time", sub(NOW, getg("startTime")), *(rate + [RATING, NEW_BEST]))] + DONE),
    (is_state("waiting"), SOON)))
reset = when("ButtonReset", "Click", call("TinyDB1", "ClearTag", ("tag", text("best"))), setg("best", num(0)),
             set_("LabelBest", "Text", text("Best: none yet")))

DAY10 = Project(
    10, "reaction-timer", "Reaction Timer",
    "Test your reactions: wait for the pad to turn green, tap it as fast as you can, and try to beat your best "
    "time.",
    "50 to 60 minutes",
    ["Time things with the clock's SystemTime", "Keep track of what an app is doing with a state",
     "Use TouchDown for a fast response", "Save a best time with TinyDB, even when the app closes"],
    [COMPUTER, PHONE, "Day 6, for the Clock, and day 8, for else if"],
    d10,
    ["Tapping the pad turns it red, and 2 to 5 seconds later it turns green.",
     "Tapping it when it is green shows the time in milliseconds.",
     "Tapping it while it is red says Too soon!, and that go does not count.",
     "A faster time becomes the best, and the best is still there when the app opens again."],
    [Challenge("Rate it",
               "Rate every go: under 250 ms says `Lightning!`, under 350 ms `Quick!`, and slower than that `Keep "
               "practising`.",
               hint="In the go part, inside the local block, add an if with an **else if** and an **else**, and "
                    "set the instructions label, `LabelInfo`, in each part.",
               pic=_answer(a, press4, press_rate, "Three ratings, from the fastest down.", "The go part now also "
                           "sets LabelInfo.Text to Lightning! if time is less than 250, else Quick! if less than "
                           "350, else Keep practising")),
     Challenge("A fresh start",
               "Add a button that wipes the best time, for a new player.",
               hint="**call TinyDB1.ClearTag** removes what is stored under a tag. Then set `best` back to 0 and "
                    "LabelBest back to `Best: none yet`.",
               pic=_answer(a, None, reset, "Clear the tag, the global and the label.", "when ButtonReset.Click call "
                           "TinyDB1.ClearTag best, set best to 0 and set LabelBest.Text to Best: none yet",
                           ("ButtonReset", "Button", {"Text": "Reset best"}))),
     Challenge("Two players",
               "Make it a race: two pads side by side, and whoever touches theirs first after green wins.",
               hint="A HorizontalArrangement with two buttons. Both TouchDown blocks check the state: in `go`, the "
                    "first touch wins and sets the state back to `ready`, so the other touch does nothing. A touch "
                    "while `waiting` loses straight away.")],
    """
## Timing

1. 15 minutes: steps 1 and 2, the Designer.
2. 20 minutes: steps 3 and 4. States are the big idea: draw the three states on the board as circles, with an arrow for each thing that moves the app from one to the next.
3. 15 minutes: steps 5 and 6, then a class competition.

## Mistakes to look out for

1. **TimerEnabled** left ticked in the Designer: the pad turns green on its own a second after the app opens.
2. The clock not switched off in **when ClockWait.Timer**: it keeps ticking, so `startTime` keeps moving and the times come out too short.
3. A state spelt differently in two places, such as `Waiting` and `waiting`: compare texts checks capitals, so that part never runs.
4. **Click** instead of **TouchDown**: it works, but every time is longer, because Click waits for the finger to lift.
5. The best time never comes back: **StoreValue** and **GetValue** must use exactly the same tag.

## Going further

Drawing the states and the arrows between them is called a **state diagram**, and it is how many apps and games are designed. The app also makes a good science investigation: compare times with the other hand, or before and after exercise, and talk about a fair test.
""",
    words=[("state", "What an app is doing at the moment, such as waiting for green."),
           ("TouchDown", "An event that happens the moment a finger touches a button."),
           ("SystemTime", "The phone's clock in milliseconds, for timing things."),
           ("TinyDB", "Storage on the phone that keeps values after the app is closed.")],
    icon="i-gauge")

# --------------------------------------------------------- day 11: kaleidoscope

a = App("Kaleidoscope")
d11 = []
a.set("Screen1", Title="Kaleidoscope", AlignHorizontal="Center : 3", BackgroundColor="Black")
a.add("Canvas1", "Canvas", Width="Fill parent", Height="300px", BackgroundColor="Black", PaintColor="White",
      LineWidth="4.0")
d11.append(Step(
    "A black canvas",
    "A kaleidoscope uses mirrors to turn a few coloured shapes into a pattern. This app does it with sums: draw "
    "one line, and the app draws its mirror images too.\n\n"
    "Start a new project called `Kaleidoscope`. Set Screen1's **Title** to `Kaleidoscope`, **AlignHorizontal** "
    "to **Center** and **BackgroundColor** to Black. Add a **Canvas** from **Drawing and Animation**, with "
    "**Width** Fill parent, **Height** `300` pixels, **BackgroundColor** Black, **PaintColor** White and "
    "**LineWidth** `4`.",
    pic=a.designer("A black canvas, with a white pen.", "The Designer with a black Canvas on a black screen",
                   drag="Canvas", props=["BackgroundColor", "Height", "Width", "LineWidth", "PaintColor"])))

W, H = 280, 300  # the canvas in the phone pictures, in its own pixels


def curve(f, steps=24):
    """Points along a curve, for t from 0 to 1."""
    return [f(i / steps) for i in range(steps + 1)]


def polar(r, degrees):
    """A point at distance r from the middle of the canvas, at an angle."""
    return (W / 2 + r * math.cos(math.radians(degrees)), H / 2 + r * math.sin(math.radians(degrees)))


def lines(points, colour, width):
    return [(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), colour, width)
            for (x1, y1), (x2, y2) in zip(points, points[1:])]


def mirror(drawing, ways):
    """The drawing with its mirror images: 2 ways left and right, 4 ways top and bottom too."""
    out = []
    for x1, y1, x2, y2, c, w in drawing:
        out.append((x1, y1, x2, y2, c, w))
        out.append((round(W - x1, 1), y1, round(W - x2, 1), y2, c, w))
        if ways == 4:
            out.append((x1, round(H - y1, 1), x2, round(H - y2, 1), c, w))
            out.append((round(W - x1, 1), round(H - y1, 1), round(W - x2, 1), round(H - y2, 1), c, w))
    return out


WAVE = lines(curve(lambda t: (30 + 90 * t, 45 + 60 * t + 18 * math.sin(2 * math.pi * t))), "#FFFFFF", 4)
PETALS = (lines(curve(lambda t: polar(118 * math.sin(math.pi * t), 188 + 74 * t), 30), "#FF5E7E", 4) +
          lines(curve(lambda t: polar(70 * math.sin(math.pi * t), 200 + 50 * t)), "#FFD166", 4) +
          lines(curve(lambda t: polar(25 + 95 * t, 182 + 86 * t)), "#5EE6B0", 4) +
          lines(curve(lambda t: polar(128, 190 + 70 * t)), "#7FB2FF", 4))
FINAL = (PETALS + lines(curve(lambda t: polar(40 + 20 * math.sin(4 * math.pi * t), 180 + 90 * t), 36), "#C77DFF", 6)
         + lines(curve(lambda t: polar(90 + 12 * math.sin(6 * math.pi * t), 181 + 88 * t), 36), "#FF9F5A", 3))

DRAG = ("startX", "startY", "prevX", "prevY", "currentX", "currentY", "draggedAnySprite")
WIDE, TALL = get("Canvas1", "Width"), get("Canvas1", "Height")


def line(x1, y1, x2, y2):
    return call("Canvas1", "DrawLine", ("x1", x1), ("y1", y1), ("x2", x2), ("y2", y2))


PX, PY, CX, CY = getp("prevX"), getp("prevY"), getp("currentX"), getp("currentY")
LINE1 = line(PX, PY, CX, CY)
LINE2 = line(sub(WIDE, PX), PY, sub(WIDE, CX), CY)
LINE3 = line(PX, sub(TALL, PY), CX, sub(TALL, CY))
LINE4 = line(sub(WIDE, PX), sub(TALL, PY), sub(WIDE, CX), sub(TALL, CY))
drag1 = when("Canvas1", "Dragged", LINE1, params=DRAG)
a.add_blocks(drag1)
d11.append(Step(
    "Draw with a finger",
    "Start the same way as Doodle Pad. In **Blocks**, **when Canvas1.Dragged** happens again and again as a "
    "finger moves, and **call Canvas1.DrawLine** draws a short line from where the finger was, **prevX** and "
    "**prevY**, to where it is now, **currentX** and **currentY**. Point at a name on the event block to get its "
    "orange **get** block.",
    pics=[a.blocks_editor("A line from where the finger was to where it is.", "when Canvas1.Dragged call "
                          "Canvas1.DrawLine from prevX, prevY to currentX, currentY", new=[drag1]),
          a.phone("One finger, one line.", "The app on a phone with one white wavy line on the black canvas",
                  drawing=WAVE)]))

drag2 = when("Canvas1", "Dragged", LINE1, LINE2, params=DRAG)
a.replace_block(drag1, drag2)
d11.append(Step(
    "A mirror",
    "Now imagine a mirror down the middle of the canvas. A point 40 pixels from the left edge has its mirror "
    "image 40 pixels from the right edge. The right edge is at **Canvas1.Width**, the canvas's width, so the "
    "mirror image is at the width minus 40. Its height stays the same.\n\n"
    "Right click the DrawLine block, choose **Duplicate**, and put the copy under the first. In the copy, swap "
    "each x for the width minus that x: a subtract block from **Math**, with **Canvas1.Width** in its first "
    "socket and **get prevX** or **get currentX** in its second. Leave the y sockets as they are.",
    pics=[a.blocks_editor("The second line: each x becomes the width minus x.", "when Canvas1.Dragged draws the line, "
                          "then a second line from Canvas1.Width minus prevX, prevY to Canvas1.Width minus currentX, "
                          "currentY", new=[drag2], only=[drag2]),
          a.phone("Every line has a mirror image.", "The app on a phone with the white wavy line and its mirror "
                  "image on the right", drawing=mirror(WAVE, 2))],
    tip="The width is the canvas's real width on the phone, so the mirror is always in the middle, whatever the "
        "size of the screen."))

drag3 = when("Canvas1", "Dragged", LINE1, LINE2, LINE3, LINE4, params=DRAG)
a.replace_block(drag2, drag3)
d11.append(Step(
    "Four ways",
    "Add a second mirror, across the middle from left to right. This time the y changes: the mirror image of a "
    "point is at **Canvas1.Height** minus its y, and its x stays the same. Duplicate the first DrawLine again, "
    "and swap each y for the height minus y.\n\n"
    "The fourth line mirrors both ways at once: duplicate the second line, which already has the width minus x, "
    "and swap its y sockets for the height minus y too.",
    pics=[a.blocks_editor("Four lines: as drawn, mirrored left and right, top and bottom, and both.", "when "
                          "Canvas1.Dragged draws four lines: as drawn, with Canvas1.Width minus each x, with "
                          "Canvas1.Height minus each y, and with both", new=[drag3], only=[drag3]),
          a.phone("One line, four times over.", "The app on a phone with the white wavy line mirrored into all four "
                  "corners", drawing=mirror(WAVE, 4))]))

BRIGHT = make_colour(make_list(rand_int(num(80), num(255)), rand_int(num(80), num(255)),
                               rand_int(num(80), num(255))))
paint = when("Canvas1", "TouchDown", set_("Canvas1", "PaintColor", BRIGHT), params=("x", "y"))
a.add_blocks(paint)
d11.append(Step(
    "Rainbow colours",
    "Every colour on a screen is a mix of red, green and blue light. **make color**, from **Colors**, makes a "
    "colour from a list of three numbers: how much red, green and blue, each from 0 to 255.\n\n"
    "**when Canvas1.TouchDown** happens when a finger first touches the canvas, so it is the start of every new "
    "line. Set Canvas1's **PaintColor** to **make color** with a list of three **random integers**. Random "
    "numbers from 80 to 255, not 0, make bright colours that show up on black.",
    pics=[a.blocks_editor("A new random colour for every line.", "when Canvas1.TouchDown set Canvas1.PaintColor to "
                          "make color with a list of three random integers from 80 to 255", new=[paint],
                          only=[paint]),
          a.phone("Each line in a different colour.", "The app on a phone with a flower pattern of four coloured "
                  "lines, each mirrored four ways", drawing=mirror(PETALS, 4))]))

a.add("HorizontalArrangement1", "HorizontalArrangement", Width="Fill parent", AlignVertical="Center : 2")
a.add("ButtonClear", "Button", parent="HorizontalArrangement1", Text="Clear", FontSize="16")
a.add("SliderPen", "Slider", parent="HorizontalArrangement1", MinValue="1", MaxValue="20", ThumbPosition="4",
      Width="Fill parent")
a.add("AccelerometerSensor1", "AccelerometerSensor")
clear = when("ButtonClear", "Click", call("Canvas1", "Clear"))
shake = when("AccelerometerSensor1", "Shaking", call("Canvas1", "Clear"))
pen = when("SliderPen", "PositionChanged", set_("Canvas1", "LineWidth", getp("thumbPosition")),
           params=("thumbPosition",))
a.add_blocks(clear, shake, pen)
d11.append(Step(
    "Clear it, shake it, change the pen",
    "Under the canvas, add a **HorizontalArrangement** with **Width** Fill parent and **AlignVertical** "
    "**Center**. In it, put a Button called `ButtonClear`, saying `Clear`, and a Slider called `SliderPen`, with "
    "**MinValue** `1`, **MaxValue** `20`, **ThumbPosition** `4` and **Width** Fill parent. Then add an "
    "**AccelerometerSensor** from **Sensors**.\n\n"
    "In **Blocks**, the button wipes the canvas with **call Canvas1.Clear**, and so does a shake, as in Shake "
    "It. **when SliderPen.PositionChanged** sets the canvas's **LineWidth** to **thumbPosition**, from a fine "
    "pen at 1 to a fat one at 20.",
    pics=[a.designer("A Clear button and a slider for the pen, under the canvas.", "The Designer with ButtonClear "
                     "and SliderPen in a row under the canvas, and AccelerometerSensor1", select="SliderPen",
                     props=["MaxValue", "MinValue", "ThumbPosition", "Width"]),
          a.blocks_editor("Clear on a tap or a shake, and a pen as thick as the slider says.", "when "
                          "ButtonClear.Click and when AccelerometerSensor1.Shaking both call Canvas1.Clear; when "
                          "SliderPen.PositionChanged set Canvas1.LineWidth to thumbPosition", new=[clear, shake, pen],
                          only=[clear, shake, pen])],
    watch="Hold the phone steady while you draw: a shake wipes the picture!"))

d11.append(Step(
    "Make patterns",
    "Connect the Companion and draw. Short, curly lines near the middle make flowers; long lines from the edges "
    "make frames. Try thick lines, then thin ones on top.",
    pic=a.phone("A pattern with two lines of symmetry.", "The finished app on a phone with a colourful flower "
                "pattern, mirrored four ways", drawing=mirror(FINAL, 4))))

rainbow = when("Canvas1", "Dragged", set_("Canvas1", "PaintColor", BRIGHT), LINE1, LINE2, LINE3, LINE4,
               params=DRAG)
rb = a.snapshot()
rb.replace_block(drag3, rainbow)
rb.blocks.remove(paint)
X, Y = getp("x"), getp("y")


def dot(x, y):
    return call("Canvas1", "DrawCircle", ("centerX", x), ("centerY", y), ("radius", num(6)), ("fill", boolean(True)))


dots = when("Canvas1", "Touched", dot(X, Y), dot(sub(WIDE, X), Y), dot(X, sub(TALL, Y)), dot(sub(WIDE, X), sub(TALL, Y)),
            params=("x", "y", "touchedAnySprite"))

DAY11 = Project(
    11, "kaleidoscope", "Kaleidoscope",
    "Draw with one finger and the app draws three mirror images at once, in bright random colours, for patterns "
    "full of symmetry.",
    "45 to 60 minutes",
    ["Use the canvas's Width and Height in sums", "Mirror a drawing left and right, and top and bottom",
     "Make colours from red, green and blue", "Change the pen with a Slider, and clear with a shake"],
    [COMPUTER, PHONE, "Day 3, Doodle Pad, for drawing on a Canvas"],
    d11,
    ["Dragging a finger draws four lines at once, mirrored left and right and top and bottom.",
     "Every new line is a new, bright colour.",
     "The slider makes the pen thinner or thicker.",
     "Clear, or a shake, wipes the canvas."],
    [Challenge("Rainbow lines",
               "Make the colour change all the time as you draw, not just at the start of each line.",
               hint="Move the **set Canvas1.PaintColor** block from TouchDown into the top of Dragged, so every "
                    "short line gets its own colour.",
               pic=rb.blocks_editor("A new colour for every tiny line.", "when Canvas1.Dragged first sets "
                                    "Canvas1.PaintColor to a random bright colour, then draws the four lines",
                                    new=[rainbow], only=[rainbow])),
     Challenge("Dots too",
               "A tap that does not move draws nothing yet. Make a tap draw four mirrored dots.",
               hint="**when Canvas1.Touched** gives the tap's x and y. Call **DrawCircle** four times, with the "
                    "same mirror sums as the lines, a **radius** of 6 and **fill** `true`.",
               pic=_answer(a, None, dots, "Four dots, mirrored like the lines.", "when Canvas1.Touched call "
                           "Canvas1.DrawCircle four times: at x, y; at Canvas1.Width minus x, y; at x, "
                           "Canvas1.Height minus y; and at both, each with radius 6 and fill true")),
     Challenge("Eight ways",
               "Real kaleidoscopes mirror across the diagonals too. Draw eight lines instead of four.",
               hint="Mirroring across a diagonal swaps x and y, so the canvas must be square: set its **Width** and "
                    "**Height** both to `300` pixels. Then draw four more lines, copies of the four you have with "
                    "the x and y of each point swapped over.")],
    """
## Timing

1. 10 minutes: step 1, the Designer.
2. 20 minutes: steps 2 to 4. Before step 3, draw a canvas and its mirror line on the board and work out some mirror images together: 40 pixels from the left edge is the width minus 40.
3. 20 minutes: steps 5 to 7.

## Mistakes to look out for

1. **Canvas1.Width** and **Canvas1.Height** mixed up: the width goes with x and the height with y. Mixed up, the copies land in the wrong place, or off the canvas.
2. The subtraction the wrong way round, x minus the width: the answer is below zero, off the left edge, so the copy never appears.
3. A copied DrawLine with one socket left unchanged: that copy draws long lines across the canvas, from the pattern to its mirror image.
4. Random colours from 0: some lines come out almost black, and vanish on the black canvas.
5. The picture keeps clearing: shaking the phone while drawing counts as a shake. Hold it steady, or set the sensor's **Sensitivity** to weak.

## Going further

Mirroring in a vertical line through the middle maps x to the width minus x: this is reflection from KS3 maths, done by the computer. The finished patterns have two lines of symmetry and rotational symmetry of order 2. Ask why the two mirrors together give a half turn.
""",
    words=[("reflection", "A mirror image, flipped over a mirror line."),
           ("symmetry", "When a shape matches itself after a reflection or a turn."),
           ("RGB", "Red, green and blue: how much of each light makes a colour, from 0 to 255."),
           ("make color", "A Colors block that makes a colour from a list of red, green and blue.")],
    icon="i-palette")

MORE = [DAY7, DAY8, DAY9, DAY10, DAY11]
