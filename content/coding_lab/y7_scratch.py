"""Coding Lab, Year 7: 21 Scratch tasks, seven after each lesson of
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

    ScTask(
        "Moon mission", "Fly an astronaut to the Moon in a film with three scenes.",
        Scene([cat(gone=1),
               Sprite("Kiran", since=1, x=60, y=40, later={3: {"size": 60, "x": -120, "y": -75}, 5: {"sounds": ["Space Ripple"]}}, code='''
when flag clicked @3
switch costume to (Kiran-a) @9
switch backdrop to (Space City 2) @3
go to x: (-120) y: (-75) @3
set size to (60) % @3
say [3] for (1) seconds @4
say [2] for (1) seconds
say [1] for (1) seconds
say [Lift off!] for (1) seconds
start sound (Space Ripple) @5
glide (2) secs to x: (-120) y: (250) @5
switch backdrop to (Stars) @6
set size to (25) %
go to x: (-210) y: (-130)
glide (3) secs to x: (210) y: (130)
switch backdrop to (Moon) @7
set size to (60) %
go to x: (-120) y: (160)
glide (2) secs to x: (-120) y: (-60)
say [I am on the Moon!] for (2) seconds
wait (2.5) seconds @8
switch costume to (Kiran-d) @9
say [No, but I found a star!] for (2) seconds @9
'''),
               Sprite("Gobo", since=8, x=130, y=-85, size=90, code='''
when flag clicked @8
hide @8

when backdrop switches to [Moon] @8
show @8
wait (4.3) seconds
say [Hello! Did you bring any cheese?] for (2) seconds
''')], "Space City 2", since=1, more={"Stars": 2, "Moon": 2}, variables=MINE),
        steps=[
            S("Press **Open Scratch**, delete the cat, then choose the **Space City 2** backdrop and the **Kiran** sprite.", pics=[pick("backdrop", "Space City 2"), pick("sprite", "Kiran")]),
            S("The film has three scenes, so add two more backdrops: **Stars**, then **Moon**.", pics=[pick("backdrop", "Stars"), pick("backdrop", "Moon")]),
            S("Set up the first scene under a flag block: switch to **Space City 2**, go to a starting place, and set the size to 60.",
              pics=[find("looks_switchbackdropto"), stage(0.3, alt="An astronaut stands in a purple city in space.")]),
            S("Count down: say **3**, **2** and **1** for 1 second each, then **Lift off!**", pics=[stage(1.5, alt="The astronaut says 2.")]),
            S("In the **Sounds** tab, add **Space Ripple**. Back in **Code**, start it, then glide straight up and off the top of the stage.",
              pics=[part("sounds", before=True), pick("sound", "Space Ripple"), find("sound_play")]),
            S("Scene two: switch to **Stars**, shrink to 25, start in one corner and glide slowly to the other.", pics=[stage(7.6, alt="The astronaut is tiny and flies across a sky full of stars.")]),
            S("Scene three: switch to **Moon**, grow back to 60, glide down from the top, then say something.", pics=[stage(11.8, alt="The astronaut stands on the Moon and says I am on the Moon!")]),
            S("Add **Gobo**, who lives there: hide when the flag is clicked, then show when the backdrop switches to **Moon**. Speak after Kiran.",
              pics=[pick("sprite", "Gobo"), find("event_whenbackdropswitchesto"), stage(14.2, alt="A yellow creature on the Moon says Hello! Did you bring any cheese?")]),
            S("End with a new costume for Kiran. Now play the film twice: what is wrong the second time? Fix it at the top of the script.",
              pics=[stage(16.4, alt="The astronaut holds a yellow star and says No, but I found a star!")]),
        ],
        checks=[
            C("The film starts in the same way every time", "Set the costume, the backdrop, the place and the size straight after the flag."),
            C("Three scenes follow each other", "Use `switch backdrop to` three times, with something happening in between."),
            C("The sound plays while Kiran flies", "Use `start sound`, which does not wait. `play sound until done` makes everything else wait."),
            C("Gobo is only seen on the Moon", "Put `hide` under the flag, and `show` under `when backdrop switches to Moon`."),
            C("Only one of them talks at a time", "Count the seconds: Gobo waits while Kiran lands and speaks, then Kiran waits for Gobo."),
        ],
        goal=film(17.4, 14.2, alt="An astronaut counts down in a space city, flies up, crosses a sky full of stars and lands on the Moon, where a yellow creature asks for cheese."),
        hints=[
            H("Drag Kiran to where you want to be first: the `go to` and `glide` blocks in **Motion** then hold that place."),
            H("This starts a script when the scene changes.", code='''
when backdrop switches to [Moon]
show
wait (4) seconds
'''),
        ]),

    ScTask(
        "Short film", "Write, direct and program a film with two scenes and three characters.",
        Scene([cat(gone=1),
               Sprite("Devin", since=1, x=-90, y=-75, size=70, code='''
when flag clicked @90
switch backdrop to (Woods)
switch costume to (Devin-a)
go to x: (-230) y: (-75)
glide (1.5) secs to x: (-100) y: (-75)
say [Is this really a short cut?] for (2) seconds
wait (2.4) seconds
say [Shall we knock?] for (1.5) seconds
switch backdrop to (Witch House)

when backdrop switches to [Witch House] @90
go to x: (-190) y: (-75)
wait (2.2) seconds
switch costume to (Devin-b)
say [Argh! A ghost!] for (1.5) seconds
'''),
               Sprite("Abby", since=1, x=0, y=-75, size=70, code='''
when flag clicked @90
go to x: (-150) y: (-75)
glide (1.5) secs to x: (0) y: (-75)
wait (2.2) seconds
say [Yes! Look, there is a house.] for (2) seconds

when backdrop switches to [Witch House] @90
go to x: (-110) y: (-75)
wait (6.2) seconds
say [Do you like pizza?] for (1.5) seconds
'''),
               Sprite("Ghost", since=1, x=110, y=-30, size=80, code='''
when flag clicked @90
hide

when backdrop switches to [Witch House] @90
wait (0.5) seconds
switch costume to (Ghost-c)
show
start sound (Space Ripple)
say [BOO!] for (1.5) seconds
wait (1.9) seconds
switch costume to (Ghost-a)
say [Wait! I only want a friend.] for (2) seconds
wait (1.9) seconds
glide (1) secs to x: (0) y: (-40)
say [I love pizza!] for (2) seconds
''')], "Woods", since=1, more={"Witch House": 1}),
        steps=[
            S("The film has two scenes, each with its own backdrop, and three characters."),
            S("Every character has scripts of its own, and there are at least eight lines to say."),
            S("Nobody talks at the same time: every line starts when the one before it ends."),
            S("One character stays hidden until the second scene."),
            S("Use a move, a new costume and a sound, each at the right moment of the story."),
            S("The film plays in exactly the same way every time the flag is clicked."),
        ],
        checks=[
            C("There are two scenes and three characters", "The story moves on with `switch backdrop to`, about half way through."),
            C("There are at least eight lines, and nobody talks over anybody else", "Write down the second each line starts and ends, then check your `wait` blocks against the list."),
            C("One character appears only in the second scene", "Use `hide` under the flag, and `show` when the scene changes."),
            C("Something moves, something changes costume and something makes a sound", "Look in **Motion**, **Looks** and **Sound**."),
            C("It plays the same way twice", "At the start, put back every place, costume and backdrop that the film changes."),
        ],
        goal=film(18.4, 8.6, alt="Devin and Abby walk through dark woods to a house. Inside, a ghost says Boo! Devin is scared, but the ghost only wants a friend, and it loves pizza."),
        hints=[
            H("Plan it on paper first, in a table: who speaks, what they say, and from which second to which second."),
            H("Every character can start counting from zero again when the scene changes.", code='''
when backdrop switches to [Witch House]
wait (2) seconds
say [Who is there?] for (1.5) seconds
'''),
            H("A hidden character needs two scripts.", code='''
when flag clicked
hide

when backdrop switches to [Witch House]
show
'''),
            H("Make the first scene work before you start the second. Click a script to test it on its own."),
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
              pics=[stage(2.6, [0, "flag"], [0.2, "click", "Dinosaur1"], [0.5, "answer", "2"], alt="For age 2, the dinosaur says You get in free!", cap="With age 2")]),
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

    ScTask(
        "Penalty shoot out", "Take five shots at a goalkeeper who dives a different way every time.",
        Scene([cat(gone=1),
               Sprite("Frank", since=1, x=0, y=20, size=55, code='''
when I receive [message1] @6
glide (0.4) secs to x: ((pick random (-1) to (1)) * (150)) y: (20)
wait (1.5) seconds
glide (0.4) secs to x: (0) y: (20)
'''),
               Sprite("Ball", since=1, x=0, y=-140, size=80, code='''
when flag clicked @3
set [goals] to [0] @3
set [shots] to [0]
go to x: (0) y: (-140)

when this sprite clicked @4
ask [1 left, 2 middle or 3 right?] and wait @4
broadcast (message1) @6
if <(answer) = [??1]> then @5
  glide (0.5) secs to x: (??-150) y: (30)
else
  if <(answer) = [??3]> then
    glide (0.5) secs to x: (??150) y: (30)
  else
    glide (0.5) secs to x: (0) y: (30)
  end
end
if <touching (Frank)> then @7
  say [Saved!] for (1) seconds
else
  change [goals] by (1)
  say [GOAL!] for (1) seconds
end
change [shots] by (1) @8
go to x: (0) y: (-140)
if <(shots) = [5]> then @9
  if <(goals) > [2]> then
    say [You win the cup!] for (2) seconds
  else
    say [Good try!] for (2) seconds
  end
  set [goals] to [0]
  set [shots] to [0]
end
''')], "Wall 1", since=1, variables=dict(MINE, goals=2, shots=2)),
        steps=[
            S("Choose the **Wall 1** backdrop, then **Frank** and the **Ball**. Make Frank about half size, and put the ball at the bottom.",
              pics=[part("sprites", crop="right", alt="A green goalkeeper stands in front of a brick wall, with a yellow ball at the bottom of the stage.")]),
            S("Make two variables: `goals` and `shots`.", pics=[make_variable()]),
            S("When the flag is clicked, set both to 0 and put the ball on its spot.", pics=[]),
            S("When the ball is clicked, ask where to shoot: **1 left, 2 middle or 3 right?**", pics=[stage(1, [0, "flag"], [0.3, "click", "Ball"], alt="The ball has been clicked and asks 1 left, 2 middle or 3 right?")]),
            S("Now shoot: glide left for one answer, right for another, and up the middle for anything else. Fill the gaps.", pics=[see(on="Ball")]),
            S("Before the ball moves, it sends a message. Frank starts when the message arrives, and dives to a random place: `-150`, `0` or `150`.",
              pics=[find("event_broadcast"), see(on="Frank")]),
            S("If the ball is touching Frank it is saved, or else it is a goal and the score goes up by 1.", pics=[find("sensing_touchingobject")]),
            S("Count the shot, then put the ball back on its spot.", pics=[]),
            S("After five shots, say one thing for 3 goals or more and another for fewer. Then set both back to 0 for a new game.",
              pics=[see(on="Ball", code='''
if <(shots) = [5]> then
  if <(goals) > [??2]> then
    say [??You win the cup!] for (2) seconds
  else
    say [??Good try!] for (2) seconds
  end
end
''')]),
        ],
        checks=[
            C("The ball goes left, right or up the middle, as the player chooses", "Use one `if then else` inside the `else` of another."),
            C("Frank dives a different way every time", "`pick random -1 to 1` times 150 gives left, middle or right."),
            C("The program knows a save from a goal", "Look at `touching Frank` after the ball has landed. Only a goal adds 1 to `goals`."),
            C("Every shot counts, and the ball goes back to its spot", "Change `shots` by `1` in both cases, so put it under the `if`, not inside it."),
            C("The ending depends on the number of goals", "When `shots` is 5, test whether `goals` is more than 2."),
        ],
        goal=film(16, 1.9, [0, "flag"], *[x for i, n in enumerate("13213") for x in ([0.3 + 2.7 * i, "click", "Ball"], [0.5 + 2.7 * i, "answer", n])], luck=[1, 1, 0, 0, 0.5],
                  alt="The player types 1, 2 or 3 and a yellow ball flies to the left, the middle or the right. A green goalkeeper dives at random: two shots are saved, three are goals, and the ball says You win the cup!"),
        hints=[
            H("`broadcast` sends a message to every sprite, and `when I receive` starts a script when it arrives. You can keep the name `message1`."),
            H("If Frank never moves, check that both blocks use the same message."),
        ]),

    ScTask(
        "Escape room", "Trap the player in a locked room with three puzzles, a secret code and only three lives.",
        Scene([cat(gone=1),
               Sprite("Laptop", since=1, x=-150, y=-90, size=80, code='''
when this sprite clicked @90
if <(clues) = [0]> then
  ask [What is 7 times 8?] and wait
  if <(answer) = [56]> then
    change [clues] by (1)
    say (join [The first number is ] (letter (1) of (code))) for (2) seconds
  else
    change [lives] by (-1)
    say [Wrong!] for (1) seconds
  end
end
'''),
               Sprite("Button2", since=1, x=10, y=70, size=80, code='''
when this sprite clicked @90
if <(clues) = [1]> then
  ask [Which key do you hold for a capital letter?] and wait
  if <(answer) = [shift]> then
    change [clues] by (1)
    say (join [The second number is ] (letter (2) of (code))) for (2) seconds
  else
    change [lives] by (-1)
    say [Wrong!] for (1) seconds
  end
end
'''),
               Sprite("Lightning", since=1, x=165, y=60, size=60, code='''
when this sprite clicked @90
if <(clues) = [2]> then
  ask [How many sides has a hexagon?] and wait
  if <(answer) = [6]> then
    change [clues] by (1)
    say (join [The last number is ] (letter (3) of (code))) for (2) seconds
  else
    change [lives] by (-1)
    say [Wrong!] for (1) seconds
  end
end
'''),
               Sprite("Pico", since=1, x=130, y=-90, code='''
when flag clicked @90
switch backdrop to (Neon Tunnel)
hide variable [code]
set [code] to (pick random (100) to (999))
set [clues] to [0]
set [lives] to [3]
say [You are locked in. What is my code?] for (2) seconds
wait until <(lives) = [0]>
say [No lives left. You lose!] for (2) seconds
stop [all]

when this sprite clicked @90
if <(clues) < [3]> then
  say [Find all three clues first.] for (2) seconds
else
  ask [What is the code?] and wait
  if <(answer) = (code)> then
    switch backdrop to (Party)
    say [You are free!] for (2) seconds
  else
    change [lives] by (-1)
    say [Wrong code!] for (1) seconds
  end
end
''')], "Neon Tunnel", since=1, variables=dict(MINE, code=1, clues=1, lives=1), more={"Party": 1}),
        steps=[
            S("When the flag is clicked, the computer picks a secret code from 100 to 999. The player starts with 3 lives and no clues."),
            S("Three objects in the room each ask a question of your own. A right answer gives away one number of the code, and a wrong one costs a life."),
            S("The objects only work in order, and each one only gives its clue once."),
            S("A guard asks for the code, but only when all three clues have been found."),
            S("The right code opens the room: a new backdrop shows that the player is out."),
            S("With no lives left, the game is over."),
        ],
        checks=[
            C("The code is new every time, and the player never sees it", "Use `pick random 100 to 999`, and `hide variable` for the code."),
            C("A right answer gives one number of the code, and a wrong one costs a life", "`letter 1 of code` is the first number. Use `join` to put it in a sentence."),
            C("The objects work in order, and only once each", "Before an object asks anything, test how many clues have been found."),
            C("The guard waits for three clues, then tests the code", "You need one `if then else` inside another."),
            C("The game can be won and lost", "Play it twice: once with every answer right, and once with every answer wrong."),
        ],
        goal=film(17.6, 5.2, [0, "flag"], [2.2, "click", "Laptop"], [2.5, "answer", "56"], [5.5, "click", "Button2"], [5.8, "answer", "shift"], [9.2, "click", "Lightning"], [9.5, "answer", "6"],
                  [12.5, "click", "Pico"], [12.8, "answer", "472"], luck=[0.4138],
                  alt="In a neon room, a laptop, a button and a flash of lightning each ask a question and give one number of the code. The guard asks for the code, the right one is typed, and the room turns into a party."),
        hints=[
            H("This picks one letter or number out of a longer one, and joins it to a sentence.", code='''
say (join [It starts with ] (letter (1) of (code))) for (2) seconds
'''),
            H("This object works only when it is its turn.", code='''
when this sprite clicked
if <(clues) = [1]> then
  ask [What is 9 times 6?] and wait
end
'''),
            H("Build one object that works, then duplicate it. Change its question, its turn and its number of the code."),
            H("One script can wait for the end of the game.", code='''
wait until <(lives) = [0]>
say [Game over!] for (2) seconds
stop [all]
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
            C("A loop draws a closed shape", "Multiply the repeats by the turn: the answer should be 360."),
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

    ScTask(
        "Dino run", "Jump over a rolling hedgehog that gets faster every time.",
        Scene([cat(gone=1),
               Sprite("Hedgehog", since=1, x=190, y=-95, size=40, later={4: {"costume": 4}}, code='''
when flag clicked @5
set [score] to [0] @6
set [speed] to [-8] @7
forever @5
  go to x: (220) y: (-95) @5
  wait (pick random (0) to (2)) seconds @9
  repeat until <(x position) < [??-220]> @5
    change x by (-8) @5 | change x by (speed) @7
    turn left (15) degrees @5
    if <touching (Dinosaur1)> then @8
      broadcast (message1) @8
      stop [this script] @8
    end
  end
  change [score] by (1) @6
  change [speed] by (-1) @7
end
'''),
               Sprite("Dinosaur1", since=1, x=-130, y=-60, size=50, code='''
when [space] key pressed @2
repeat (??15) @2
  change y by (??10)
end
repeat (??15)
  change y by (??-10)
end

when flag clicked @3
go to x: (-130) y: (-60) @3
forever
  switch costume to (Dinosaur1-a)
  wait (0.2) seconds
  switch costume to (Dinosaur1-d)
  wait (0.2) seconds
end

when I receive [message1] @8
say [Game over!] for (2) seconds
stop [all]
''')], "Desert", since=1, variables=dict(MINE, score=6, speed=7)),
        steps=[
            S("Choose the **Desert** backdrop, then **Dinosaur1** and **Hedgehog**. Make both about half size, with the dinosaur on the left and the hedgehog on the right.",
              pics=[part("sprites", crop="right", alt="A small green dinosaur stands at the left of a desert, and a hedgehog at the right.")]),
            S("Jump: when the space key is pressed, one loop goes up and the next comes down. How big is each step, and how many are there? Fill the gaps.",
              pics=[see(on="Dinosaur1"), stage(0.6, [0, "key", " ", 0.8], alt="The space key is pressed and the dinosaur is high in the air.", on="Dinosaur1")]),
            S("When the flag is clicked, put the dinosaur back on the ground, then walk forever: swap between two costumes, with a short wait after each.", pics=[find("looks_switchcostumeto")]),
            S("Open **Costumes** and pick the curled up hedgehog, ready to roll.", pics=[part("costumes", on="Hedgehog", crop="side")]),
            S("Roll: start on the right, then repeat a small step left and a small turn until the left side is reached. Do all of that forever.", pics=[see(on="Hedgehog")]),
            S("Make a variable called `score`. It starts at 0, and goes up by 1 each time the hedgehog gets across.", pics=[]),
            S("Make a variable called `speed` for the size of the hedgehog's step. It starts at `-8`, and changes by `-1` after every crossing.", pics=[find("data_setvariableto")]),
            S("If the hedgehog touches the dinosaur, send a message and stop this script. When it arrives, the dinosaur says **Game over!** and stops everything.",
              pics=[find("event_broadcast"), stage(1.7, [0, "flag"], alt="The hedgehog has rolled into the dinosaur, which says Game over!", on="Hedgehog")]),
            S("Wait a random time before each roll, so that nobody can guess when to jump. Then play!", pics=[find("operator_random")]),
        ],
        checks=[
            C("The space key makes a smooth jump that ends on the ground", "Use two loops. The number of steps and the size of each step must match, up and down."),
            C("The hedgehog rolls across again and again", "Put a `repeat until` inside a `forever`, and go back to the right at the top of the `forever`."),
            C("Every crossing adds a point and makes the next one faster", "Change `score` and `speed` after the `repeat until`, but still inside the `forever`."),
            C("A crash ends the game", "Test `touching Dinosaur1` inside the inner loop, so that it is checked at every step."),
        ],
        goal=film(9.2, 1.4, [0, "flag"], [1, "key", " ", 0.2], [2.7, "key", " ", 0.2], [5.3, "key", " ", 0.2], luck=[0, 0, 0.5, 0],
                  alt="A dinosaur walks through a desert and jumps over a hedgehog that rolls past again and again. The score goes up and the hedgehog gets faster, until it hits the dinosaur, which says Game over!"),
        hints=[
            H("A step of `-10` goes down or left, and a step of `10` goes up or right."),
            H("If the jump is too short to clear the hedgehog, make both loops longer."),
        ]),

    ScTask(
        "Spell caster", "Defend a city from waves of bats, with a new spell for every press of a key.",
        Scene([cat(gone=1),
               Sprite("Witch", since=1, x=-130, y=0, size=45, code='''
when flag clicked @90
set [score] to [0]
set [lives] to [3]
go to x: (-130) y: (0)
wait until <<(lives) = [0]> or <(score) = [10]>>
if <(score) = [10]> then
  say [The city is safe!] for (2) seconds
else
  say [The bats have won!] for (2) seconds
end
stop [all]

when [up arrow] key pressed @90
change y by (15)

when [down arrow] key pressed @90
change y by (-15)
'''),
               Sprite("Lightning", since=1, x=-70, y=0, size=30, direction=0, code='''
when flag clicked @90
hide

when [space] key pressed @90
create clone of (myself)

when I start as a clone @90
go to (Witch)
show
repeat until <touching (edge)>
  change x by (15)
end
delete this clone
'''),
               Sprite("Bat", since=1, x=120, y=30, size=40, code='''
when flag clicked @90
hide
hide variable [speed]
set [speed] to [-4]
forever
  wait (1.5) seconds
  create clone of (myself)
end

when I start as a clone @90
go to x: (220) y: (pick random (-120) to (120))
show
repeat until <(x position) < [-200]>
  change x by (speed)
  if <touching (Lightning)> then
    change [score] by (1)
    change [speed] by (-0.5)
    delete this clone
  end
end
change [lives] by (-1)
delete this clone
''')], "Night City With Street", since=1, variables=dict(MINE, score=1, lives=1, speed=1)),
        steps=[
            S("The up and down arrow keys move a witch at the left of the stage."),
            S("Every press of the space key casts a new spell. It flies across the stage, then disappears."),
            S("Bats keep flying in from the right, each one at a random height."),
            S("A spell that hits a bat scores a point and the bat disappears. After every hit, all the bats fly a little faster."),
            S("A bat that gets past the witch costs one of 3 lives."),
            S("The game ends with a message: won at 10 points, or lost with no lives left."),
        ],
        checks=[
            C("The arrow keys move the witch, and the space key casts a spell", "Each key needs a script of its own: the first two on the witch, the last one on the spell."),
            C("Many spells and many bats can fly at once", "Use `create clone of myself`, and say what each copy does under `when I start as a clone`."),
            C("A hit scores a point, and the bat disappears", "Test `touching Lightning` inside the bat's loop. Change the score first, then delete the clone."),
            C("The bats get faster, and a bat that gets past costs a life", "Keep the size of the bat's step in a variable. What comes after its loop happens only to a bat that was never hit."),
            C("The game can be won and lost", "The witch can wait until one of two things is true: join them with `or`."),
        ],
        goal=film(12.6, 5.6, [0, "flag"], [2, "key", " ", 0.1], [3, "key", "ArrowUp", 0.5], [3.9, "key", " ", 0.1], [4.6, "key", "ArrowDown", 0.9], [5.6, "key", " ", 0.1], [7.4, "key", "ArrowUp", 0.4], [7.9, "key", " ", 0.1],
                  [9.2, "key", "ArrowDown", 0.3], [9.8, "key", " ", 0.1], luck=[0.5, 0.8, 0.25, 0.95, 0.5, 0.4, 0.7, 0.3],
                  alt="A witch flies up and down beside a city at night and casts flashes of lightning at bats that fly in from the right. Every hit scores a point, and a bat that gets past takes a life."),
        hints=[
            H("A clone is a copy of a sprite that is made while the program runs, and it follows a script of its own. This makes snow fall.", code='''
when flag clicked
hide
forever
  create clone of (myself)
  wait (0.5) seconds
end

when I start as a clone
go to x: (pick random (-200) to (200)) y: (170)
show
repeat until <(y position) < [-160]>
  change y by (-4)
end
delete this clone
'''),
            H("A spell starts where the witch is: use `go to`, and choose **Witch** from its menu."),
            H("This waits for one of two things to happen.", code='''
wait until <<(lives) = [0]> or <(score) = [10]>>
'''),
            H("Build it in this order: the witch, one spell, many spells, one bat, many bats, then the score and the lives."),
        ]),
], "Repeat blocks with loops, and start scripts with keys, clicks and messages.")


LABS = [SEQUENCE, SELECTION, ITERATION]
