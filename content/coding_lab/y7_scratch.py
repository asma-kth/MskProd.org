"""Coding Lab, Year 7: fifteen Scratch tasks, five after each lesson of
Programming Essentials in Scratch. See scratch.py for how a scene is written."""
from .model import C, H, Lab, S, ScTask
from .scratch import Scene, Sprite, cat, dial, film, find, make_variable, menu, name_it, new, part, pick, see, stage, tour

# every new project already has one variable, which is why a new variable has
# to be chosen from the menu in its block
MINE = {"my variable": 0}


SEQUENCE = Lab("scratch-sequence", "programming-in-scratch", "Sequence", 7, "scratch", [
    ScTask(
        "Say hello", "Make a character that introduces itself to a new class.",
        Scene([cat(later={2: {"x": -95, "y": -75}}, code='''
when flag clicked @3
say [Hello!] for (2) seconds @4 | say [Hi, everyone!] for (2) seconds @5
say [My name is Milo.] for (2) seconds @6
say [I like football and maths.] for (2) seconds @6
''')], "School", since=2),
        steps=[
            S("Press **Open Scratch**, then find these five parts of the screen.", pics=[tour()]),
            S("Click **Choose a Backdrop**, type `school` in the search box and pick **School**.",
              pics=[part("backdrop", before=True), pick("backdrop", "School")]),
            S("Click **Events**, then drag `when flag clicked` into the empty space."),
            S("Click **Looks**, then drag `say Hello! for 2 seconds` underneath until it snaps on."),
            S("Click the word **Hello!** and type your own greeting."),
            S("Add two more `say` blocks: one for a name, and one for something your character likes."),
            S("Click the green flag and watch your blocks run in order, from top to bottom.",
              pics=[part("flag", seconds=1, alt="The green flag above the stage is ringed. The cat says: Hi, everyone!")]),
        ],
        checks=[
            C("It talks when you click the green flag", "Join `when flag clicked` to the top of your blocks."),
            C("It says three different things", "You need three `say` blocks, one under the other."),
            C("The words are your own", "Click the white box in each `say` block and type your own words."),
        ],
        goal=film(6.6, 3, alt="A cat outside a school says three things, one after another: Hi, everyone! My name is Milo. I like football and maths.")),

    ScTask(
        "Walk to school", "Make a character walk from home to the school door.",
        Scene([cat(gone=2),
               Sprite("Devin", since=2, x=-20, y=10, later={3: {"size": 50, "x": -170, "y": -95}, 6: {"x": 0, "y": -35}}, code='''
when flag clicked @4
go to x: (-170) y: (-95) @4
say [??Time for school!] for (2) seconds @5
glide (??3) secs to x: (0) y: (-35) @6
say [??Made it!] for (2) seconds @7
''')], "School", since=1),
        steps=[
            S("Choose the **School** backdrop, just like last time.", pics=[pick("backdrop", "School")]),
            S("Delete the cat with the bin, then click **Choose a Sprite** and pick **Devin**.",
              pics=[part("bin", "sprite", before=True), pick("sprite", "Devin")]),
            S("Type `50` in the **Size** box, then drag Devin to the bottom left of the stage.",
              pics=[part("size", crop="right", alt="Devin is small, at the bottom left of the stage. The Size box under the stage is ringed and holds 50.")]),
            S("Under a flag block, snap on `go to x: y:` from **Motion**: it already holds the place where Devin is standing.",
              pics=[new("motion_gotoxy")]),
            S("What does Devin say before leaving? Add a `say` block and fill the gap.", pics=[see()]),
            S("Drag Devin to the school door, then snap on `glide`: it now holds the x and y of the door.",
              pics=[part("place", crop="right", alt="Devin stands at the school door. The x and y under the stage are ringed: 0 and -35."), new()]),
            S("How many seconds should the walk take? Fill the gap, add what Devin says at the door, then click the flag.", pics=[see()]),
            S("Swap the `glide` and the first `say`. What do you think will change? Run it to check, then put them back.", pics=[]),
        ],
        checks=[
            C("The walk always starts in the same place", "`go to x: y:` comes first, straight after the flag."),
            C("Devin glides to the school door", "Use `glide`, with the x and y of the door."),
            C("Devin speaks before the walk and after it", "Put one `say` above the `glide` and one below it."),
        ],
        goal=film(7.6, 3.6, alt="Devin says Time for school!, walks from the path to the school door, then says Made it!")),

    ScTask(
        "Dance show", "Change a monster's dance for the school talent show.",
        Scene([cat(gone=1), Sprite("Frank", since=1, x=0, y=-55, size=90, code='''
when flag clicked @2
next costume
wait (0.5) seconds
turn right (15) degrees
wait (0.5) seconds
next costume
wait (0.5) seconds
turn left (15) degrees
wait (0.5) seconds
change y by (30) @3
wait (0.2) seconds @3
change y by (-30) @3
wait (0.5) seconds @4
change size by (20)
wait (0.4) seconds
change size by (-20)
wait (0.4) seconds
move (50) steps
wait (0.4) seconds
move (-50) steps
wait (0.4) seconds
play sound (Wolf Howl) until done @5
''')], "Spotlight", since=1),
        steps=[
            S("Choose the **Spotlight** backdrop and the **Frank** sprite, and delete the cat.", pics=[pick("backdrop", "Spotlight"), pick("sprite", "Frank")]),
            S("Read this script and predict the dance. Then build it and click the flag to check.", pics=[see()]),
            S("Add a jump at the end: up by 30, a short wait, then down by 30.", pics=[find("motion_changeyby")]),
            S("Add four more moves of your own, with a `wait` after each: try growing, spinning or sliding.", pics=[find("looks_changesizeby")]),
            S("Finish the show with a sound.", pics=[find("sound_playuntildone")]),
        ],
        checks=[
            C("There is a jump", "You need two `change y by` blocks: one with `30` and one with `-30`."),
            C("You added at least four more moves", "Count the moves, not the `wait` blocks."),
            C("Every move can be seen", "Put a short `wait` between two moves, or they happen at the same moment."),
            C("It ends with a sound", "Look in **Sound** for `play sound until done`."),
        ],
        goal=film(6.4, 1.8, alt="A green monster dances on a stage: it changes shape, leans, jumps, grows and slides from side to side.")),

    ScTask(
        "Shopping trip", "Program a shopper who collects everything on the list, in order, then goes home.",
        Scene([cat(gone=1),
               Sprite("Milk", since=1, x=20, y=40, later={2: {"size": 45, "x": -70, "y": -125}}),
               Sprite("Apple", since=1, x=60, y=20, later={2: {"size": 45, "x": 55, "y": -125}}),
               Sprite("Muffin", since=1, x=-60, y=-30, later={2: {"size": 45, "x": 180, "y": -125}}),
               Sprite("Abby", since=1, x=-40, y=0, later={2: {"size": 55, "x": -195, "y": -85}}, code='''
when flag clicked @3
go to x: (-195) y: (-85) @3
say [Milk, an apple and a muffin.] for (2) seconds @3
glide (1) secs to (Milk) @4
say [Got the milk!] for (1) seconds @4
glide (1) secs to (Apple) @5
say [Got the apple!] for (1) seconds
glide (1) secs to (Muffin)
say [Got the muffin!] for (1) seconds
glide (2) secs to x: (-195) y: (-85) @6
say [All done!] for (1) seconds
''')], "Colorful City", since=1),
        steps=[
            S("Delete the cat, choose the **Colorful City** backdrop, then add **Abby**, **Milk**, **Apple** and **Muffin**.",
              pics=[pick("backdrop", "Colorful City", search="colorful")]),
            S("Make each sprite about half its size, put Abby on the left and spread the shopping along the street.",
              pics=[part("sprites", crop="right", alt="Abby stands on the left of a street, with milk, an apple and a muffin spread out to the right.")]),
            S("When the flag is clicked, Abby goes to the left and reads out the shopping list.", pics=[]),
            S("Glide to **Milk**, chosen from the menu in the block, then say what went in the bag.", pics=[find("motion_glideto")]),
            S("Do the same for the apple, then the muffin, in the order of the list.", pics=[]),
            S("Glide back home and say that the shopping is done.", pics=[]),
        ],
        checks=[
            C("The shopping list is read out first", "The first `say` comes before any `glide`."),
            C("Three things are collected, one after another", "You need a `glide` for each thing on the list."),
            C("Abby says something at every stop", "Put a `say` after each `glide`."),
            C("Abby finishes back at the start", "The last `glide` uses the same x and y as the first `go to`."),
        ],
        goal=film(11.6, 5.6, alt="Abby reads out a shopping list, glides to the milk, the apple and the muffin, says what went in the bag each time, then glides home."),
        hints=[
            H("This is one stop of the trip.", code='''
glide (1) secs to (Milk)
say [Got the milk!] for (1) seconds
'''),
            H("When Abby stands at home, the `go to` and `glide` blocks in **Motion** already hold the x and y of home."),
        ]),

    ScTask(
        "Joke time", "Two friends tell a knock knock joke on stage.",
        Scene([cat(gone=1),
               Sprite("Devin", since=1, x=110, y=-65, size=75, code='''
when flag clicked @90
wait (1.5) seconds
say [Who is there?] for (1.5) seconds
wait (1.5) seconds
say [Lettuce who?] for (1.5) seconds
wait (2) seconds
next costume
say [Ha ha ha!] for (2) seconds
'''),
               Sprite("Abby", since=1, x=-110, y=-65, size=75, code='''
when flag clicked @90
say [Knock, knock!] for (1.5) seconds
wait (1.5) seconds
say [Lettuce.] for (1.5) seconds
wait (1.5) seconds
say [Lettuce in, it is cold!] for (2) seconds
''')], "Theater", since=1),
        steps=[
            S("Two sprites stand on a stage, and each one has a script that starts with the green flag."),
            S("Every line of the joke is said by the right sprite."),
            S("Nobody talks at the same time: each sprite uses `wait` while the other one is talking."),
            S("The joke has at least five lines."),
            S("It finishes with a laugh: a new costume, a sound or a spin."),
        ],
        checks=[
            C("Both sprites start with the green flag", "Each sprite needs its own script with `when flag clicked` at the top."),
            C("The joke has five lines or more", "Count the `say` blocks in both scripts."),
            C("Nobody talks at the same time", "Add up the seconds before each line: it should start just as the line before it ends."),
            C("There is a laugh at the end", "After the last line, change a costume, play a sound or turn a sprite."),
        ],
        goal=film(10.6, 0.8, alt="On a stage, Abby says Knock, knock! Devin asks Who is there? Abby says Lettuce. Devin asks Lettuce who? Abby says Lettuce in, it is cold! Devin laughs."),
        hints=[
            H("Plan it on paper first: who talks from 0 to 2 seconds, and who talks from 2 to 4?"),
            H("While one sprite says a line for 2 seconds, the other one waits for 2 seconds.", code='''
wait (2) seconds
say [Who is there?] for (2) seconds
'''),
        ]),
], "Put blocks in the right order, so that a character does what you planned.")


SELECTION = Lab("scratch-selection-and-variables", "programming-in-scratch", "Selection and variables", 7, "scratch", [
    ScTask(
        "Muffin clicker", "Make a game where every click scores a point and ten points wins.",
        Scene([cat(gone=1), Sprite("Muffin", since=1, x=50, y=-20, size=150, code='''
when flag clicked @3
set [score] to [0] @3

when this sprite clicked @4
change [score] by (1) @5
if <> then @6 | if <[] = []> then @7 | if <(score) = [10]> then @8
  say [You win!] for (2) seconds @9
end
''')], variables=dict(MINE, score=2)),
        steps=[
            S("Press **Open Scratch**, delete the cat, then choose the **Muffin** sprite.", pics=[part("bin", "sprite", before=True), pick("sprite", "Muffin")]),
            S("Click **Variables**, then **Make a Variable**. Call it `score` and click **OK**.", pics=[make_variable(), name_it("score")]),
            S("Under a flag block, snap on `set my variable to 0`, then click its arrow and choose `score`.", pics=[new("data_setvariableto")]),
            S("From **Events**, start a second script with `when this sprite clicked`."),
            S("Add `change my variable by 1` and choose `score`. Click the flag, then click the muffin.",
              pics=[new(), stage(1.9, [0, "flag"], [0.6, "click", "Muffin"], [1.1, "click", "Muffin"], [1.6, "click", "Muffin"], alt="The muffin has been clicked three times and the score is 3.")]),
            S("From **Control**, snap an `if then` block underneath."),
            S("From **Operators**, drag the `=` block into the gap in the `if`."),
            S("Drag `score` into the left side of the `=`, and type `10` in the right side."),
            S("Put a `say` block inside the `if`, then play until you win.",
              pics=[new(), stage(3.6, [0, "flag"], *[[0.4 + 0.3 * i, "click", "Muffin"] for i in range(10)], alt="The score is 10 and the muffin says You win!")]),
        ],
        checks=[
            C("The score starts at 0 when the flag is clicked", "`set score to 0` goes under the flag block."),
            C("Every click adds 1 to the score", "`change score by 1` goes under `when this sprite clicked`."),
            C("Ten points wins", "The `if` needs `score = 10`, with a `say` block inside it."),
        ],
        goal=film(6, 4.4, [0, "flag"], *[[0.6 + 0.35 * i, "click", "Muffin"] for i in range(10)],
                  alt="A big muffin is clicked again and again. The score goes up by 1 each time, and at 10 the muffin says You win!")),

    ScTask(
        "Castle guard", "A guard only opens the castle for people who know the password.",
        Scene([cat(gone=1), Sprite("Frank", since=1, x=-20, y=-70, size=90, code='''
when flag clicked @2
ask [What is the password?] and wait @2
if <(??answer) = [dragon]> then @3
  say [??Come in!] for (2) seconds @4
else
  say [??Go away!] for (2) seconds @4
end
''')], "Castle 2", since=1, variables=MINE),
        steps=[
            S("Choose the **Castle 2** backdrop and the **Frank** sprite, and delete the cat.", pics=[pick("backdrop", "Castle 2"), pick("sprite", "Frank")]),
            S("Under a flag block, snap on `ask` from **Sensing** and type the question.", pics=[new("sensing_askandwait")]),
            S("Add `if then else` with an `=` inside it. Which block holds what the player typed?", pics=[see()]),
            S("What does Frank say when the password is right, and when it is wrong? Fill both gaps.", pics=[see()]),
            S("Click the flag and test it twice: with the right password, then with a wrong one.",
              pics=[stage(3, [0, "flag"], [0.5, "answer", "dragon"], alt="After the right password, the guard says Come in!"),
                    stage(3, [0, "flag"], [0.5, "answer", "cheese"], alt="After a wrong password, the guard says Go away!", cap="With a wrong password")]),
            S("Change the password to a secret word of your own, and test it again.", pics=[]),
        ],
        checks=[
            C("It asks for the password", "Use `ask` from **Sensing**, under the flag block."),
            C("The right password gets a welcome", "Put `answer` in one side of the `=` and the password in the other. The welcome goes in the first gap."),
            C("Any other word is turned away", "What goes under `else` happens when the password is wrong."),
            C("The password is your own", "Change `dragon` to a word that only you know."),
        ],
        goal=film(4.6, 3.4, [0, "flag"], [0.8, "answer", "dragon"], alt="A guard asks What is the password? The player types dragon, and the guard says Come in!"),
        hints=[H("It is round and light blue, and it is in **Sensing**, just under `ask`.")]),

    ScTask(
        "Ticket machine", "Change a ticket machine so that everybody pays the right price.",
        Scene([cat(gone=1), Sprite("Dinosaur1", since=1, x=-40, y=-60, code='''
when this sprite clicked @2
ask [How old are you?] and wait @2
if <(answer) < [12]> then @2 | if <(answer) < [16]> then @3
  if <(answer) < [3]> then @5
    say [You get in free!] for (2) seconds @5
  else
    say [That is 5 pounds.] for (2) seconds @2 | say [That is 6 pounds.] for (2) seconds @3
  end
else
  say [That is 9 pounds.] for (2) seconds @2
end
change [tickets] by (1) @4

when flag clicked @4
set [tickets] to [0] @4
''')], "Jurassic", since=1, variables=dict(MINE, tickets=4)),
        steps=[
            S("Choose the **Jurassic** backdrop and the **Dinosaur1** sprite, and delete the cat.", pics=[pick("backdrop", "Jurassic"), pick("sprite", "Dinosaur1")]),
            S("What does this script say to someone aged 11, and to someone aged 12? Build it, then click the dinosaur to check.", pics=[see()]),
            S("The dinosaur park has new prices: everyone under 16 is a child, and a child ticket is 6 pounds.", pics=[]),
            S("Make a variable called `tickets`. Set it to 0 when the flag is clicked, and add 1 for each ticket sold.", pics=[find("data_changevariableby")]),
            S("Children under 3 get in free: put a second `if then else` inside the child part.", pics=[find("control_if_else")]),
            S("Test it with the ages 2, 3, 15 and 16. Is every price right?",
              pics=[stage(2.6, [0, "flag"], [0.2, "click", "Dinosaur1"], [0.5, "answer", "2"], alt="For the age 2, the dinosaur says You get in free!", cap="With the age 2")]),
        ],
        checks=[
            C("Children under 3 get in free", "Inside the child part, ask if the `answer` is less than `3`."),
            C("Ages 3 to 15 pay 6 pounds", "A child is anyone under 16, so test for less than `16`."),
            C("Everybody else pays 9 pounds", "The last price goes under the `else` of the first `if`."),
            C("The machine counts the tickets, from 0", "Set `tickets` to `0` under the flag, and change it by `1` after each sale."),
        ],
        goal=film(8.4, 3, [0, "flag"], [0.4, "click", "Dinosaur1"], [0.8, "answer", "2"], [4.4, "click", "Dinosaur1"], [4.8, "answer", "15"],
                  alt="A dinosaur asks How old are you? For 2 it says You get in free! and for 15 it says That is 6 pounds. The number of tickets goes up each time.")),

    ScTask(
        "Quiz show", "Host a quiz with three questions and a score.",
        Scene([cat(gone=1), Sprite("Kiran", since=1, x=-60, y=-40, code='''
when flag clicked @2
set [score] to [0] @2
say [Welcome to the space quiz!] for (1.5) seconds
ask [Which planet is closest to the Sun?] and wait @3
if <(answer) = [Mercury]> then
  change [score] by (1)
else
  say [It was Mercury.] for (1.5) seconds
end
ask [How many planets go round the Sun?] and wait @4
if <(answer) = [8]> then
  change [score] by (1)
else
  say [There are 8.] for (1.5) seconds
end
ask [Which planet is called the Red Planet?] and wait
if <(answer) = [Mars]> then
  change [score] by (1)
else
  say [It was Mars.] for (1.5) seconds
end
if <(score) = [3]> then @5
  say [Full marks!] for (2) seconds
else
  say [Good try!] for (2) seconds
end
''')], "Space", since=1, variables=dict(MINE, score=1)),
        steps=[
            S("Choose a backdrop and a host for your quiz, and make a variable called `score`.", pics=[part("sprites", crop="right", alt="An astronaut stands on a planet. The score is 0.")]),
            S("When the flag is clicked, set the score to 0 and welcome the player.", pics=[]),
            S("Ask the first question. If the answer is right add 1 to the score, or else say what the answer was.", pics=[find("sensing_askandwait")]),
            S("Do the same for two more questions.", pics=[]),
            S("At the end, say one thing if the score is 3 and something different if it is not.", pics=[]),
        ],
        checks=[
            C("The score starts at 0", "Set the score under the flag block, before the first question."),
            C("There are three questions, and each answer is checked", "Each question needs `ask`, then an `if` that looks at `answer`."),
            C("A right answer adds 1, and a wrong one shows the right answer", "Use `if then else`: `change score by 1` goes in the first part, and a `say` goes under `else`."),
            C("The ending depends on the score", "After the last question, use an `if` that looks at `score`."),
        ],
        goal=film(10.6, 7.5, [0, "flag"], [1.9, "answer", "Mercury"], [4.2, "answer", "9"], [6.9, "answer", "Mars"],
                  alt="An astronaut asks three space questions. Right answers add 1 to the score, a wrong answer is put right, and at the end the astronaut says Good try!"),
        hints=[
            H("This is one question from start to finish.", code='''
ask [How many legs has a spider?] and wait
if <(answer) = [8]> then
  change [score] by (1)
else
  say [A spider has 8.] for (2) seconds
end
'''),
            H("Capital letters do not matter in Scratch: `mars` and `Mars` count as the same answer."),
        ]),

    ScTask(
        "Virtual pet", "Look after a pet that gets hungry when it plays.",
        Scene([cat(gone=1),
               Sprite("Apple", since=1, x=165, y=-105, size=80, code='''
when this sprite clicked @90
change [energy] by (3)
if <(energy) > [10]> then
  set [energy] to [10]
end
'''),
               Sprite("Parrot", since=1, x=-60, y=0, code='''
when flag clicked @90
set [energy] to [5]

when this sprite clicked @90
if <(energy) < [3]> then
  say [I am hungry!] for (1.5) seconds
else
  change [energy] by (-2)
  next costume
  say [Wheee!] for (1) seconds
  next costume
end
''')], "Room 1", since=1, variables=dict(MINE, energy=1)),
        steps=[
            S("A variable called `energy` starts at 5 when the flag is clicked."),
            S("Click the pet and it plays: it says or does something fun, and its energy goes down by 2."),
            S("If its energy is less than 3 when you click, it says that it is hungry and does not play."),
            S("Click some food and the energy goes up by 3."),
            S("The energy never goes above 10."),
        ],
        checks=[
            C("The energy starts at 5", "Use `set energy to 5` under the flag block."),
            C("Playing uses up 2 energy", "Under `when this sprite clicked`, change the energy by `-2`."),
            C("A tired pet says it is hungry and will not play", "Use `if then else`: check for less than `3` before the pet plays."),
            C("Food gives 3 energy, but never more than 10", "On the food sprite, add 3 and then check: if the energy is more than `10`, set it to `10`."),
        ],
        goal=film(9.2, 5.2, [0, "flag"], [0.6, "click", "Parrot"], [2.2, "click", "Parrot"], [3.9, "click", "Parrot"], [5.8, "click", "Apple"], [6.6, "click", "Apple"], [7.5, "click", "Parrot"],
                  alt="A parrot plays when it is clicked and its energy goes down from 5 to 3 to 1. Then it says I am hungry! Clicking the apple brings the energy up to 7, and it plays again."),
        hints=[
            H("The food needs a script of its own, on its own sprite."),
            H("To take away, change by a number below zero.", code='''
change [energy] by (-2)
'''),
            H("To stop a number at a limit, change it first and check it afterwards.", code='''
if <(energy) > [10]> then
  set [energy] to [10]
end
'''),
        ]),
], "Keep a score, ask questions, and let your program choose what happens.")


FISH = '''
when flag clicked @2
set rotation style [left-right] @5
forever @2
  move (10) steps @3 | move (3) steps @6
  if on edge, bounce @4
end
'''


def fish(speed):
    return FISH.replace(" | move (3) steps @6", "").replace("move (10) steps @3", "move (%d) steps @3" % speed)


FALL = "go to x: (pick random (-200) to (200)) y: (160)"

ITERATION = Lab("scratch-iteration-and-events", "programming-in-scratch", "Iteration and events", 7, "scratch", [
    ScTask(
        "Fish tank", "Build an aquarium where the fish never stop swimming.",
        Scene([cat(gone=1),
               Sprite("Fish", since=1, x=-60, y=45, code=FISH),
               Sprite("Fish", fish(5), since=7, name="Fish2", x=40, y=-45, later={8: {"costume": 1}}),
               Sprite("Fish", fish(2), since=7, name="Fish3", x=90, y=130, later={8: {"costume": 3}})], "Underwater 1", since=1),
        steps=[
            S("Press **Open Scratch**, delete the cat, then choose the **Underwater 1** backdrop and the **Fish** sprite.",
              pics=[pick("backdrop", "Underwater 1"), pick("sprite", "Fish")]),
            S("Under a flag block, snap on `forever` from **Control**.", pics=[new("control_forever")]),
            S("Put `move 10 steps` inside the loop, then click the flag."),
            S("The fish gets stuck at the edge, so put `if on edge, bounce` inside the loop too."),
            S("Now it swims upside down: put `set rotation style left-right` above the loop."),
            S("Change `10` to a smaller number, so that the fish swims slowly."),
            S("Right click the fish and choose **duplicate** until you have three fish.", pics=[menu("duplicate", before=True)]),
            S("Give each fish its own speed, and pick a new look for it in **Costumes**.", pics=[part("costumes", on="Fish2")]),
            S("Click the flag: three loops now run at the same time.",
              pics=[stage(2.4, [0, "flag"], alt="Three different fish swim in the tank at the same time.")]),
        ],
        checks=[
            C("The fish never stop swimming", "`move` has to be inside `forever`."),
            C("They turn round at the edge and stay the right way up", "Put `if on edge, bounce` inside the loop, and set the rotation style to `left-right`."),
            C("There are three fish with different speeds", "Change the number in `move` for each fish."),
        ],
        goal=film(8, 2.4, alt="Three fish swim at different speeds and turn round when they reach the side of the tank.")),

    ScTask(
        "Logo designer", "Draw a logo with a loop inside a loop.",
        Scene([cat(gone=2), Sprite("Arrow1", since=2, x=0, y=0, size=40, code='''
when flag clicked @3
erase all @3
set pen size to (3) @3
pen down @3
repeat (??12) @7
  repeat (??4) @4
    move (90) steps @4
    turn right (??90) degrees @4
  end
  change pen (color) by (10) @8
  turn right (30) degrees @7
end
pen up @5
''')]),
        steps=[
            S("Click **Add Extension**, bottom left, and choose **Pen**.", pics=[part("extension", before=True), pick("extension", "Pen")]),
            S("Delete the cat, choose the **Arrow1** sprite and make it small: it is your pen.", pics=[pick("sprite", "Arrow1")]),
            S("Start with a clean page, make the pen thicker and put it down.", pics=[new("pen_clear", "pen_setPenSizeTo", "pen_penDown")]),
            S("Draw a square. How many times does the loop repeat, and how far does the pen turn at each corner?", pics=[see()]),
            S("Add `pen up` at the end, then click the flag.",
              pics=[stage(1.5, [0, "flag"], alt="The arrow has drawn a square.")]),
            S("Now draw a triangle, then a hexagon. The turn is always 360 divided by the number of sides.",
              pics=[stage(1.5, [0, "flag"], alt="The arrow has drawn a hexagon, a shape with six sides.", cap="A hexagon, with 6 sides", code={"Arrow1": '''
when flag clicked
erase all
set pen size to (3)
pen down
repeat (6)
  move (60) steps
  turn right (60) degrees
end
pen up
'''})]),
            S("Put your shape inside a second loop, and turn 30 degrees each time. How many repeats make a full circle?", pics=[see()]),
            S("Give your logo some colour, then change the shape and the numbers to make it your own.", pics=[find("pen_changePenColorParamBy")]),
        ],
        checks=[
            C("A loop draws a closed shape", "The number of repeats times the turn should make 360."),
            C("A second loop makes the pattern", "Put the whole of the first loop inside another `repeat`, with a `turn` after it."),
            C("The pattern goes all the way round", "A turn of 30 degrees needs 12 repeats, because 12 times 30 is 360."),
            C("The page is wiped first, and the pen is lifted at the end", "`erase all` comes first and `pen up` comes last."),
        ],
        goal=film(4, 3.4, alt="An arrow draws twelve squares that turn round one point, in changing colours, and make a flower pattern.")),

    ScTask(
        "Bug hunt", "Steer a hungry beetle to its lunch with the arrow keys.",
        Scene([cat(gone=1),
               Sprite("Orange", since=1, x=130, y=70, code='''
when flag clicked @6
go to (random position) @6
'''),
               Sprite("Beetle", since=1, x=-180, y=-120, size=60, code='''
when [right arrow] key pressed @2
point in direction (90) @2
move (10) steps @2

when [left arrow] key pressed @3
point in direction (-90)
move (10) steps

when [up arrow] key pressed @3
point in direction (0)
move (10) steps

when [down arrow] key pressed @3
point in direction (180)
move (10) steps

when flag clicked @4
go to x: (-180) y: (-120) @4
wait until <touching (Orange)> @5
say [Yum!] for (2) seconds @5
''')], "Forest", since=1),
        steps=[
            S("Choose the **Forest** backdrop, then the **Beetle** and the **Orange**. Make the beetle smaller and put it in a corner.",
              pics=[part("sprites", crop="right", alt="A small beetle is in the bottom left corner of a forest, and an orange is at the top right.")]),
            S("What happens when you press the right arrow key? Build this script and check.", pics=[see(on="Beetle")]),
            S("Make three more scripts, for left, up and down. Click the number in `point in direction` to see which way it points.", pics=[dial(on="Beetle")]),
            S("When the flag is clicked, send the beetle back to its corner.", pics=[]),
            S("Under that, wait until the beetle is touching the orange, then say **Yum!**", pics=[find("control_wait_until"), find("sensing_touchingobject")]),
            S("Make a new hunt every time: when the flag is clicked, the orange goes to a random position.", pics=[find("motion_goto")]),
        ],
        checks=[
            C("All four arrow keys steer the beetle", "You need four scripts, each with its own key and its own direction."),
            C("The beetle starts in the same place every time", "Under the flag block, use `go to x: y:`."),
            C("It says something when it reaches the orange", "Use `wait until` with `touching Orange` inside it, then `say`."),
            C("The orange hides somewhere new each time", "The orange needs its own script: `go to random position` under a flag block."),
        ],
        goal=film(7, 2, [0, "flag"], [0.8, "key", "ArrowRight", 2.4], [3.4, "key", "ArrowUp", 1.4], luck=[0.63, 0.62],
                  alt="A beetle crawls through a forest when the arrow keys are pressed. When it reaches the orange it says Yum!")),

    ScTask(
        "Catch the apples", "Catch the falling apples before they hit the ground.",
        Scene([cat(gone=1),
               Sprite("Hedgehog", since=1, x=0, y=-125, size=80, code='''
when [right arrow] key pressed @2
change x by (20)

when [left arrow] key pressed @2
change x by (-20)
'''),
               Sprite("Apple", since=1, x=60, y=120, size=60, code='''
when flag clicked @3
set [score] to [0]
''' + FALL + '''
forever @4
  change y by (-6)
  if <touching (Hedgehog)> then @5
    change [score] by (1)
    ''' + FALL + '''
  end
  if <(y position) < [-160]> then @6
    ''' + FALL + '''
  end
end
''')], "Farm", since=1, variables=dict(MINE, score=1)),
        steps=[
            S("Choose the **Farm** backdrop, then the **Hedgehog** and the **Apple**, and make a variable called `score`.",
              pics=[part("sprites", crop="right", alt="A hedgehog is on the ground of a farm, with an apple in the sky above it.")]),
            S("Make the left and right arrow keys move the hedgehog along the ground.", pics=[find("motion_changexby")]),
            S("When the flag is clicked, set the score to 0 and send the apple to a random x at the top.", pics=[find("operator_random")]),
            S("Then make the apple fall forever, a little at a time.", pics=[]),
            S("If it touches the hedgehog, add 1 to the score and send it back to the top.", pics=[]),
            S("If it falls past the hedgehog, send it back to the top without a point.", pics=[find("motion_yposition")]),
        ],
        checks=[
            C("The arrow keys move the hedgehog left and right", "You need two scripts: `change x by 20` and `change x by -20`."),
            C("Apples fall again and again, each time from a new place", "Use `forever`, and `pick random` for the x at the top."),
            C("A catch adds 1 to the score", "Inside the loop, use an `if` with `touching Hedgehog`."),
            C("A miss goes back to the top with no point", "Inside the loop, use an `if` that looks at `y position`."),
        ],
        goal=film(7.8, 2.1, [0, "flag"], [0.3, "key", "ArrowRight", 0.3], [1.7, "key", "ArrowLeft", 0.8], [3.2, "key", "ArrowRight", 0.5], [4.9, "key", "ArrowRight", 0.2], [6.3, "key", "ArrowLeft", 0.5],
                  luck=[0.65, 0.25, 0.85, 0.6, 0.35, 0.7], alt="A hedgehog runs left and right to catch apples that fall from the sky. The score goes up with each catch."),
        hints=[
            H("This sends the apple to a new place at the top of the stage.", code=FALL),
            H("Falling is a small step down, over and over again.", code='''
forever
  change y by (-6)
end
'''),
            H("Both `if` blocks go inside the `forever` loop, so that they are checked all the time."),
        ]),

    ScTask(
        "Dodge the rocks", "Survive the falling space rocks for as long as you can.",
        Scene([cat(gone=1),
               Sprite("Kiran", since=1, x=0, y=-105, size=55, code='''
when [right arrow] key pressed @90
change x by (20)

when [left arrow] key pressed @90
change x by (-20)

when I receive [game over] @90
say [Game over!] for (2) seconds
stop [all]
'''),
               Sprite("Rocks", since=1, x=40, y=120, size=45, code='''
when flag clicked @90
set [lives] to [3]
''' + FALL + '''
repeat until <(lives) = [0]>
  change y by (-9)
  if <touching (Kiran)> then
    change [lives] by (-1)
    ''' + FALL + '''
  end
  if <(y position) < [-160]> then
    ''' + FALL + '''
  end
end
broadcast (game over)
''')], "Moon", since=1, variables=dict(MINE, lives=1)),
        steps=[
            S("The arrow keys move a player left and right."),
            S("Rocks keep falling from random places at the top of the stage."),
            S("The player starts with 3 lives, and every hit takes one away."),
            S("The loop is `repeat until lives = 0`, so the rocks stop when the lives run out."),
            S("Then the rock broadcasts a message, and the player says that the game is over when it arrives."),
        ],
        checks=[
            C("The arrow keys move the player", "You need one script for each key."),
            C("Rocks fall from random places until the lives run out", "Use `repeat until` with `lives = 0`, and `pick random` for the x at the top."),
            C("A hit takes away one life, starting from 3", "Set `lives` to `3` under the flag, and change it by `-1` when the rock touches the player."),
            C("A message ends the game", "After the loop use `broadcast`. The player needs a script with `when I receive`."),
        ],
        goal=film(8.6, 1.9, [0, "flag"], [0.2, "key", "ArrowLeft", 0.4], [1.4, "key", "ArrowRight", 0.5], [3.5, "key", "ArrowRight", 0.3], [4.3, "key", "ArrowLeft", 0.5],
                  luck=[0.5, 0.3, 0.55, 0.75, 0.7, 0.45, 0.9], alt="An astronaut on the Moon dodges falling rocks. Each hit takes away a life, and when there are none left the astronaut says Game over!"),
        hints=[
            H("This is the shape of the rock's loop. Everything that happens again and again goes inside it.", code='''
repeat until <(lives) = [0]>
  change y by (-9)
end
'''),
            H("In `broadcast`, open the menu and choose **New message** to give it a name."),
            H("To make it harder, let the rocks fall faster, or make a second rock."),
        ]),
], "Repeat blocks with loops, and start scripts with keys, clicks and messages.")


LABS = [SEQUENCE, SELECTION, ITERATION]
