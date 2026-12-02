"""Coding Club, mobile apps track: the three advanced projects, bigger apps
built over two or three sessions in MIT App Inventor: a space shooter, a
mini golf game and a to do list app. Their pictures and sounds are drawn
and played by code (see aimedia), and students upload them to their app."""
from . import Step, Challenge, Project, aimedia
from .ai import (App, when, set_, get, call, callv, text, num, boolean, join, rand_int, make_list, select_item,
                 length, global_, getg, getp, setg, if_, compare, add, proc, callp, comp, lcompare, and_, or_,
                 not_, sub, mul, div, minmax, is_empty, trim, empty_list, add_items, insert_item, remove_item,
                 for_each, while_, local_, setv, ifs)


def media(project):
    """The paragraph that hands out a project's pictures and sounds."""
    links = ", ".join("[%s](%s)" % (n, aimedia.url(project, n)) for n in aimedia.files(project))
    return ("Download this app's files: %s. To save one, right click it and choose **Save link as**. Or "
            "download them all at once in [one zip file](%s) and unzip it." % (links, aimedia.zip_url(project)))


DRAG = ("startX", "startY", "prevX", "prevY", "currentX", "currentY", "draggedAnySprite")
FLUNG = ("x", "y", "speed", "heading", "xvel", "yvel")

# ------------------------------------------------------------ Star Patrol

SP = "star-patrol"
a = App("StarPatrol")
sp = []
a.upload(SP, *aimedia.files(SP))
a.set("Screen1", Title="Star Patrol", BackgroundColor="Black", ScreenOrientation="Portrait", TitleVisible=False)
a.add("HorizontalArrangement1", "HorizontalArrangement", Width="Fill parent")
a.add("LabelScore", "Label", parent="HorizontalArrangement1", Text="Score: 0", TextColor="White", FontSize="16",
      FontBold=True, Width="Fill parent")
a.add("LabelLives", "Label", parent="HorizontalArrangement1", Text="Lives: 3", TextColor="Yellow", FontSize="16",
      FontBold=True)
a.add("Canvas1", "Canvas", Width="Fill parent", Height="Fill parent", BackgroundImage="stars.png")
sp.append(Step(
    "Pictures, sounds and a sky full of stars",
    "Start a new project called `StarPatrol`. Everything in this game is a picture: the ship, an alien saucer, "
    "lasers, meteors, an explosion and the sky. " + media(SP) + "\n\n"
    "In the Designer, under the Components panel, find **Media** and press **Upload File ...** once for each "
    "file. Then set up **Screen1**: **Title** `Star Patrol`, **BackgroundColor** Black, **ScreenOrientation** "
    "Portrait, and untick **TitleVisible**, so the game fills the screen.\n\n"
    "Add a **HorizontalArrangement** with **Width** Fill parent, holding two bold, size 16 Labels: `LabelScore` "
    "saying `Score: 0` in white, with **Width** Fill parent so it pushes the other to the right, and "
    "`LabelLives` saying `Lives: 3` in yellow. Under it, add a **Canvas** from **Drawing and Animation**, with "
    "**Width** and **Height** both Fill parent and **BackgroundImage** `stars.png`.",
    pics=[a.designer("Upload each picture and sound: they appear in the Media list.", "The Designer with "
                     "the eight files in the Media list and Upload File ringed", select="Screen1", hi="upload"),
          a.designer("A score, the lives left, and a canvas full of stars.", "The Designer with Canvas1 "
                     "selected and its BackgroundImage set to stars.png", select="Canvas1",
                     props=["BackgroundImage", "Height", "Width"])],
    tip="Phones are different sizes, so Fill parent lets the canvas fill whatever space the phone has."))

a.add("Ship", "ImageSprite", parent="Canvas1", Picture="ship.png", Rotates=False, X="96", Y="200")
sp.append(Step(
    "Your ship",
    "A picture that moves around a canvas is an **ImageSprite**, found in **Drawing and Animation**. Drag one "
    "onto the canvas, rename it `Ship`, and set its **Picture** to `ship.png`.\n\n"
    "Untick **Rotates**. A sprite that rotates turns its picture to face the way it is heading, and in this "
    "game every picture should stay the right way up. Do the same for every sprite you add.",
    pic=a.designer("The ship, an ImageSprite with a picture.", "The Designer with the Ship sprite on the canvas",
                   drag="ImageSprite", select="Ship", props=["Picture", "Rotates"])))

new_game = proc("NewGame",
                call("Ship", "MoveTo", ("x", div(sub(get("Canvas1", "Width"), get("Ship", "Width")), num(2))),
                     ("y", sub(sub(get("Canvas1", "Height"), get("Ship", "Height")), num(10)))))
start = when("Screen1", "Initialize", callp("NewGame"))
a.add_blocks(new_game, start)
SHIP_X, SHIP_Y = "108", "416"
sp.append(Step(
    "Ship to the bottom",
    "Every phone's screen is a different size, so the ship cannot simply be put in one place. Instead, the app "
    "works out where the bottom middle is once it starts.\n\n"
    "In **Blocks**, make a procedure called `NewGame`, from **Procedures**. **call Ship.MoveTo** moves the ship's "
    "top left corner to the x and y you give it. For x, take the ship's width away from the canvas's width, "
    "which leaves the space either side, and divide by 2 to put half of it on each side. For y, take the ship's "
    "height and 10 more away from the canvas's height, so the ship sits just above the bottom edge.\n\n"
    "**when Screen1.Initialize** runs once, as the app opens, and calls `NewGame`. Later, `NewGame` will set up "
    "everything for a new game.",
    pics=[a.blocks_editor("Work out the bottom middle, whatever the size of the phone.", "to NewGame: call "
                          "Ship.MoveTo with x the canvas width take away the ship width, divided by 2, and y the "
                          "canvas height take away the ship height and 10; when Screen1.Initialize call NewGame",
                          new=[new_game, start]),
          a.phone("The ship waits at the bottom of the screen.", "The game on a phone, with the ship at the "
                  "bottom middle of a starry sky", state={"Ship": {"X": SHIP_X, "Y": SHIP_Y}})],
    tip="In the Companion, Screen1.Initialize only runs when the app opens. After changing it, choose **Connect**, "
        "then **Refresh Companion Screen**, to run it again."))

steer = when("Canvas1", "Dragged",
             call("Ship", "MoveTo", ("x", sub(getp("currentX"), div(get("Ship", "Width"), num(2)))),
                  ("y", get("Ship", "Y"))),
             call("Ship", "MoveIntoBounds"), params=DRAG)
a.add_blocks(steer)
sp.append(Step(
    "Steer with a finger",
    "**when Canvas1.Dragged** happens again and again as a finger slides across the canvas, and `currentX` is "
    "where the finger is now. Move the ship so its middle is under the finger: its x is `currentX` take away "
    "half its width. Its y stays the same, `Ship.Y`, so it only slides from side to side.\n\n"
    "**call Ship.MoveIntoBounds** pulls the ship back if part of it has gone off the edge of the canvas. Test it "
    "in the Companion: slide your finger anywhere on the screen.",
    pics=[a.blocks_editor("Slide a finger, and the ship follows it.", "when Canvas1.Dragged call Ship.MoveTo x "
                          "currentX take away half the ship's width, y Ship.Y, then call Ship.MoveIntoBounds",
                          new=[steer], only=[steer]),
          a.phone("The ship follows your finger, and never leaves the screen.", "The game on a phone, with the "
                  "ship moved to the right", state={"Ship": {"X": "176", "Y": SHIP_Y}}, tap="Ship")]))

a.add("Laser", "ImageSprite", parent="Canvas1", Picture="laser.png", Rotates=False, Visible=False, Heading="90",
      Interval="20", X="124", Y="240")
fire = when("Canvas1", "Touched",
            if_(not_(get("Laser", "Visible")),
                [call("Laser", "MoveTo",
                      ("x", add(get("Ship", "X"), div(sub(get("Ship", "Width"), get("Laser", "Width")), num(2)))),
                      ("y", sub(get("Ship", "Y"), get("Laser", "Height")))),
                 set_("Laser", "Visible", boolean(True)),
                 set_("Laser", "Speed", num(15))]), params=("x", "y", "touchedAnySprite"))
gone = when("Laser", "EdgeReached", set_("Laser", "Visible", boolean(False)), set_("Laser", "Speed", num(0)),
            params=("edge",))
a.add_blocks(fire, gone)
sp.append(Step(
    "Fire!",
    "Add another ImageSprite called `Laser`, with **Picture** `laser.png`. Untick **Rotates** and **Visible**: the "
    "laser stays hidden until you fire. Set **Heading** to `90`, which is straight up, and **Interval** to `20`.\n\n"
    "A sprite moves by itself: every **Interval** milliseconds it moves **Speed** pixels in the direction of its "
    "**Heading**. 0 is right, 90 is up, 180 is left and 270 is down.\n\n"
    "**when Canvas1.Touched** happens when you tap the canvas. If the laser is not already flying, move it to "
    "just above the middle of the ship, show it and give it a speed of 15. When it reaches the top, "
    "**when Laser.EdgeReached** hides it and stops it, ready to fire again. Only one laser flies at a time, so "
    "every shot counts.",
    pics=[a.designer("The laser: hidden, and pointing up.", "The Designer with the Laser sprite selected",
                     select="Laser", props=["Heading", "Interval", "Picture", "Rotates", "Visible"]),
          a.blocks_editor("Tap to fire; at the top, the laser hides again.", "when Canvas1.Touched, if not "
                          "Laser.Visible, move the laser above the ship, show it and set its speed to 15; when "
                          "Laser.EdgeReached hide it and set its speed to 0", new=[fire, gone], only=[fire, gone]),
          a.phone("Tap anywhere to fire.", "The game on a phone, with a laser shooting up from the ship",
                  state={"Ship": {"X": SHIP_X, "Y": SHIP_Y}, "Laser": {"Visible": True, "X": "136", "Y": "300"}})]))

a.add("Alien", "ImageSprite", parent="Canvas1", Picture="alien.png", Rotates=False, Interval="50", X="20",
      Y="10")
reset_alien = proc("ResetAlien",
                   call("Alien", "MoveTo",
                        ("x", rand_int(num(0), sub(get("Canvas1", "Width"), get("Alien", "Width")))), ("y", num(10))),
                   set_("Alien", "Speed", num(4)))
new_game2 = a.replace_block(new_game, proc("NewGame", new_game["body"][0], callp("ResetAlien")))
alien_edge = when("Alien", "EdgeReached",
                  call("Alien", "Bounce", ("edge", getp("edge"))),
                  call("Alien", "MoveTo", ("x", get("Alien", "X")), ("y", add(get("Alien", "Y"), num(20)))),
                  params=("edge",))
a.add_blocks(reset_alien, alien_edge)
sp.append(Step(
    "The alien saucer",
    "Add an ImageSprite called `Alien`, with **Picture** `alien.png`, **Interval** `50`, and **Rotates** "
    "unticked. Its **Heading** stays at 0, so it flies to the right.\n\n"
    "The procedure `ResetAlien` puts the saucer at the top, at a random x: anywhere from 0 to the canvas width "
    "take away the saucer's width, so all of it is on the screen. Then it gives it a speed of 4. Add "
    "**call ResetAlien** to the end of `NewGame`.\n\n"
    "**when Alien.EdgeReached** happens when the saucer hits an edge. **call Alien.Bounce** with that edge turns "
    "it round, and moving it 20 pixels down brings it a little closer every time.",
    pics=[a.blocks_editor("The saucer starts at the top, bounces at the edges and creeps down.", "to ResetAlien "
                          "moves the alien to a random x at the top and sets its speed to 4; NewGame calls it; "
                          "when Alien.EdgeReached call Alien.Bounce, then move it 20 pixels down",
                          new=[reset_alien, alien_edge, new_game2], only=[new_game2, reset_alien, alien_edge]),
          a.phone("The saucer sweeps across the sky.", "The game on a phone, with the saucer near the top",
                  state={"Ship": {"X": SHIP_X, "Y": SHIP_Y}, "Alien": {"X": "150", "Y": "50"}})]))

score = global_("score", num(0))
hit = when("Laser", "CollidedWith",
           if_(lcompare(getp("other"), "=", comp("Alien")),
               [set_("Laser", "Visible", boolean(False)), set_("Laser", "Speed", num(0)),
                setg("score", add(getg("score"), num(10))),
                set_("LabelScore", "Text", join(text("Score: "), getg("score"))),
                callp("ResetAlien")]), params=("other",))
a.add_blocks(score, first=True)
a.add_blocks(hit)
sp.append(Step(
    "Hit it!",
    "**when Laser.CollidedWith** happens when the laser touches another sprite, and `other` is the sprite it "
    "touched. App Inventor checks the boxes round the two pictures: when they overlap, they have collided.\n\n"
    "To check that `other` is the saucer, use the **=** block from **Logic**, with the `Alien` block from the very "
    "bottom of Alien's drawer: a block that stands for the sprite itself. On a hit, hide and stop the laser, add "
    "10 to a global `score`, show it, and send the saucer back to the top.",
    pic=a.blocks_editor("Laser meets saucer: 10 points, and a new saucer.", "initialize global score to 0; when "
                        "Laser.CollidedWith, if other = Alien, hide and stop the laser, add 10 to score, show it "
                        "and call ResetAlien", new=[score, hit], only=[score, hit])))

a.add("ClockBoom", "Clock", TimerEnabled=False, TimerInterval="400")
a.add("SoundLaser", "Sound", Source="laser.wav", MinimumInterval="100")
a.add("SoundBoom", "Sound", Source="boom.wav")
alien_speed = global_("alienSpeed", num(4))
reset_alien2 = a.replace_block(reset_alien, proc(
    "ResetAlien", set_("Alien", "Picture", text("alien.png")), reset_alien["body"][0],
    set_("Alien", "Speed", getg("alienSpeed")), set_("Alien", "Enabled", boolean(True))))
hit2 = a.replace_block(hit, when(
    "Laser", "CollidedWith",
    if_(lcompare(getp("other"), "=", comp("Alien")),
        [set_("Laser", "Visible", boolean(False)), set_("Laser", "Speed", num(0)),
         setg("score", add(getg("score"), num(10))),
         set_("LabelScore", "Text", join(text("Score: "), getg("score"))),
         set_("Alien", "Picture", text("boom.png")), set_("Alien", "Enabled", boolean(False)),
         set_("ClockBoom", "TimerEnabled", boolean(True)), call("SoundBoom", "Play")]), params=("other",)))
boom_over = when("ClockBoom", "Timer", set_("ClockBoom", "TimerEnabled", boolean(False)),
                 setg("alienSpeed", add(getg("alienSpeed"), num(1))), callp("ResetAlien"))
fire2 = a.replace_block(fire, when("Canvas1", "Touched", if_(fire["body"][0]["cond"],
                                                             fire["body"][0]["then"] + [call("SoundLaser", "Play")]),
                                   params=("x", "y", "touchedAnySprite")))
a.add_blocks(alien_speed, first=True)
a.add_blocks(boom_over)
sp.append(Step(
    "Explosions and sound",
    "Add three non visible components: a **Clock** called `ClockBoom` with **TimerEnabled** unticked and "
    "**TimerInterval** `400`, and two **Sound** components from **Media**: `SoundLaser`, with **Source** "
    "`laser.wav` and **MinimumInterval** `100`, and `SoundBoom`, with **Source** `boom.wav`.\n\n"
    "Now a hit changes the saucer's **Picture** to `boom.png` and switches off its **Enabled**, so it stops "
    "where it is and cannot be hit again. It starts `ClockBoom`, and plays the explosion. 400 milliseconds "
    "later, **when ClockBoom.Timer** stops the clock and sends in a new saucer.\n\n"
    "`ResetAlien` now puts back the saucer's picture, switches it on again, and uses a global `alienSpeed`, "
    "which goes up by 1 after every explosion. The better you play, the faster they come. Add "
    "**call SoundLaser.Play** to the end of the firing blocks too.",
    pics=[a.blocks_editor("Boom: a new picture, a sound, and a clock to clear it away.", "when Laser.CollidedWith "
                          "with the Alien, change its picture to boom.png, disable it, start ClockBoom and play "
                          "SoundBoom; when ClockBoom.Timer stop the clock, add 1 to alienSpeed and call "
                          "ResetAlien", new=[hit2, boom_over, reset_alien2, alien_speed],
                          only=[alien_speed, reset_alien2, hit2, boom_over]),
          a.phone("A hit! The saucer bursts, and the score goes up.", "The game on a phone, with an explosion "
                  "where the saucer was and the score at 30",
                  state={"Ship": {"X": SHIP_X, "Y": SHIP_Y}, "LabelScore": {"Text": "Score: 30"},
                         "Alien": {"Picture": "boom.png", "X": "112", "Y": "120"}})]))

a.add("Rock", "ImageSprite", parent="Canvas1", Picture="rock.png", Rotates=False, Heading="270", Interval="50",
      X="180", Y="60")
reset_rock = proc("ResetRock",
                  call("Rock", "MoveTo",
                       ("x", rand_int(num(0), sub(get("Canvas1", "Width"), get("Rock", "Width")))), ("y", num(0))),
                  set_("Rock", "Speed", rand_int(num(3), num(6))))
rock_edge = when("Rock", "EdgeReached", callp("ResetRock"), params=("edge",))
new_game3 = a.replace_block(new_game2, proc("NewGame", *(new_game2["body"] + [callp("ResetRock")])))
alien_hit = hit2["body"][0]["then"]
hit3 = a.replace_block(hit2, when(
    "Laser", "CollidedWith",
    ifs((lcompare(getp("other"), "=", comp("Alien")), alien_hit),
        (lcompare(getp("other"), "=", comp("Rock")),
         [set_("Laser", "Visible", boolean(False)), set_("Laser", "Speed", num(0)),
          setg("score", add(getg("score"), num(5))),
          set_("LabelScore", "Text", join(text("Score: "), getg("score"))),
          call("SoundBoom", "Play"), callp("ResetRock")])), params=("other",)))
ship_hit = when("Ship", "CollidedWith",
                if_(lcompare(getp("other"), "=", comp("Rock")),
                    [call("SoundBoom", "Vibrate", ("millisecs", num(300))), callp("ResetRock")]), params=("other",))
a.add_blocks(reset_rock, rock_edge, ship_hit)
sp.append(Step(
    "Meteors",
    "Add one more ImageSprite, `Rock`, with **Picture** `rock.png`, **Heading** `270`, which is straight down, "
    "**Interval** `50`, and **Rotates** unticked.\n\n"
    "`ResetRock` drops the meteor in from the top at a random x, with a random speed from 3 to 6, so no two "
    "meteors are quite the same. **when Rock.EdgeReached** sends it round again when it reaches the bottom, and "
    "`NewGame` calls `ResetRock` to start the first one.\n\n"
    "A laser can hit a meteor too, for 5 points: click the blue gear on the **if** block and drag in an "
    "**else if**, then check whether `other` is `Rock`. And **when Ship.CollidedWith** a meteor, the phone "
    "vibrates for 300 milliseconds and the meteor starts again at the top.",
    pics=[a.blocks_editor("Meteors fall; shoot them, or dodge them.", "to ResetRock moves the rock to a random x "
                          "at the top with a random speed; when Rock.EdgeReached call ResetRock; Laser.CollidedWith "
                          "has else if other = Rock for 5 points; when Ship.CollidedWith a Rock, vibrate and call "
                          "ResetRock", new=[reset_rock, rock_edge, hit3, ship_hit],
                          only=[reset_rock, rock_edge, hit3, ship_hit]),
          a.phone("Dodge the meteors, or shoot them for 5 points.", "The game on a phone, with a meteor falling "
                  "towards the ship", state={"Ship": {"X": "60", "Y": SHIP_Y}, "LabelScore": {"Text": "Score: 45"},
                                              "Alien": {"X": "170", "Y": "90"}, "Rock": {"X": "150", "Y": "270"}})]))

lives = global_("lives", num(3))
playing = global_("playing", boolean(False))
lose = proc("LoseLife",
            setg("lives", sub(getg("lives"), num(1))),
            set_("LabelLives", "Text", join(text("Lives: "), getg("lives"))),
            if_(compare(getg("lives"), "=", num(0)), [callp("EndGame")]))
end_game = proc("EndGame",
                setg("playing", boolean(False)),
                set_("Alien", "Enabled", boolean(False)), set_("Rock", "Speed", num(0)),
                set_("Laser", "Visible", boolean(False)), set_("ClockBoom", "TimerEnabled", boolean(False)))
new_game4 = a.replace_block(new_game3, proc("NewGame", *(new_game3["body"] + [setg("playing", boolean(True))])))
ship_hit2 = a.replace_block(ship_hit, when(
    "Ship", "CollidedWith",
    if_(lcompare(getp("other"), "=", comp("Rock")),
        [call("SoundBoom", "Vibrate", ("millisecs", num(300))), callp("ResetRock"), callp("LoseLife")]),
    params=("other",)))
alien_edge2 = a.replace_block(alien_edge, when(
    "Alien", "EdgeReached", *(alien_edge["body"] + [
        if_(compare(add(get("Alien", "Y"), get("Alien", "Height")), ">", get("Ship", "Y")),
            [callp("ResetAlien"), callp("LoseLife")])]), params=("edge",)))
steer2 = a.replace_block(steer, when("Canvas1", "Dragged", if_(getg("playing"), steer["body"]), params=DRAG))
fire3 = a.replace_block(fire2, when("Canvas1", "Touched",
                                    if_(and_(getg("playing"), fire2["body"][0]["cond"]), fire2["body"][0]["then"]),
                                    params=("x", "y", "touchedAnySprite")))
a.add_blocks(lives, playing, first=True)
a.add_blocks(lose, end_game)
sp.append(Step(
    "Three lives",
    "Make a global `lives`, starting at 3. The procedure `LoseLife` takes one away and shows it, and at 0 it "
    "calls `EndGame`. You lose a life when a meteor hits the ship, so add **call LoseLife** to "
    "**when Ship.CollidedWith**, and when the saucer creeps down as low as the ship. After the saucer drops, "
    "check whether its bottom, `Alien.Y` add `Alien.Height`, has gone below the top of the ship, `Ship.Y`. If it "
    "has, send it back to the top, then lose a life.\n\n"
    "A global `playing` is `true` only while a game is on. `NewGame` sets it to `true`, and `EndGame` sets it to "
    "`false` and stops everything: the saucer, the meteor, the laser and the explosion clock. Then the drag and "
    "touch blocks check `playing` first, with an **and** from **Logic** in the firing block, so the ship cannot "
    "move or fire once the game is over.",
    pics=[a.blocks_editor("Three lives, and a game that can end.", "globals lives and playing; to LoseLife takes "
                          "one from lives, shows it, and calls EndGame at 0; to EndGame sets playing to false and "
                          "stops the sprites and the clock", new=[lives, playing, lose, end_game],
                          only=[lives, playing, lose, end_game]),
          a.blocks_editor("Lose a life to a meteor, or to a saucer that gets too low.", "when Ship.CollidedWith a "
                          "Rock also calls LoseLife; when Alien.EdgeReached checks whether the alien is as low as "
                          "the ship, and if so calls ResetAlien and LoseLife", new=[ship_hit2, alien_edge2],
                          only=[ship_hit2, alien_edge2])]))

a.add("Notifier1", "Notifier")
end_game2 = a.replace_block(end_game, proc("EndGame", *(end_game["body"] + [call(
    "Notifier1", "ShowChooseDialog", ("message", join(text("Your score: "), getg("score"))),
    ("title", text("Game over")), ("button1Text", text("Play again")), ("button2Text", text("Not now")),
    ("cancelable", boolean(False)))])))
new_game5 = a.replace_block(new_game4, proc(
    "NewGame", setg("score", num(0)), setg("lives", num(3)), setg("alienSpeed", num(4)),
    set_("LabelScore", "Text", text("Score: 0")), set_("LabelLives", "Text", text("Lives: 3")),
    *new_game4["body"]))
again = when("Notifier1", "AfterChoosing",
             if_(lcompare(getp("choice"), "=", text("Play again")), [callp("NewGame")]), params=("choice",))
fire4 = a.replace_block(fire3, when("Canvas1", "Touched",
                                    if_(getg("playing"), [if_(fire2["body"][0]["cond"], fire2["body"][0]["then"])],
                                        [callp("NewGame")]),
                                    params=("x", "y", "touchedAnySprite")))
a.add_blocks(again)
sp.append(Step(
    "Game over, and play again",
    "Add a **Notifier**, from **User Interface**. It shows messages over the app. At the end of `EndGame`, "
    "**call Notifier1.ShowChooseDialog** shows the score in a box with two buttons, Play again and Not now. "
    "When one is pressed, **when Notifier1.AfterChoosing** happens, and `choice` is the text on the button.\n\n"
    "For a new game, `NewGame` now sets the score, the lives and the saucer's speed back to the start, and shows "
    "them, before it places the ship. If you choose Not now, the last game stays on the screen, and the firing "
    "block starts a new game when you tap: if `playing` is `true` it fires, else it calls `NewGame`.",
    pics=[a.blocks_editor("Game over: a dialog, and a fresh start.", "EndGame ends with call "
                          "Notifier1.ShowChooseDialog; NewGame resets score, lives and alienSpeed; when "
                          "Notifier1.AfterChoosing, if choice = Play again call NewGame; a tap when not playing "
                          "calls NewGame", new=[end_game2, new_game5, again, fire4],
                          only=[new_game5, end_game2, again, fire4]),
          a.phone("Out of lives: play again?", "The game on a phone with the Game over dialog over it",
                  state={"Ship": {"X": "150", "Y": SHIP_Y}, "LabelScore": {"Text": "Score: 85"},
                         "LabelLives": {"Text": "Lives: 0"}, "Alien": {"X": "40", "Y": "200"},
                         "Rock": {"X": "190", "Y": "120"}},
                  dialog=("Game over", "Your score: 85", ["Not now", "Play again"]), tap="dialog-Play again")]))

a.add("TinyDB1", "TinyDB", Namespace="StarPatrol")
best = global_("best", num(0))
start2 = a.replace_block(start, when("Screen1", "Initialize",
                                     setg("best", callv("TinyDB1", "GetValue", ("tag", text("best")),
                                                        ("valueIfTagNotThere", num(0)))),
                                     callp("NewGame")))
end_game3 = a.replace_block(end_game2, proc(
    "EndGame", *(end_game["body"] + [
        if_(compare(getg("score"), ">", getg("best")),
            [setg("best", getg("score")),
             call("TinyDB1", "StoreValue", ("tag", text("best")), ("valueToStore", getg("best")))]),
        call("Notifier1", "ShowChooseDialog",
             ("message", join(text("Your score: "), getg("score"), text("   Best: "), getg("best"))),
             ("title", text("Game over")), ("button1Text", text("Play again")), ("button2Text", text("Not now")),
             ("cancelable", boolean(False)))])))
a.add_blocks(best, first=True)
sp.append(Step(
    "The best score",
    "A **TinyDB**, from **Storage**, keeps values on the phone, even after the app is closed. Add one and set "
    "its **Namespace** to `StarPatrol`, which keeps this app's values apart from other apps that use TinyDB.\n\n"
    "Make a global `best`. When the app opens, **call TinyDB1.GetValue** reads the value stored under the tag "
    "`best`, or gives 0 if nothing has been stored yet. In `EndGame`, a score higher than `best` becomes the new "
    "best, and **call TinyDB1.StoreValue** saves it. The dialog shows both.\n\n"
    "Now play: how far can you get before the saucers are too fast?",
    pics=[a.blocks_editor("The best score, kept on the phone.", "when Screen1.Initialize set best to "
                          "TinyDB1.GetValue tag best, or 0; EndGame stores a new best with TinyDB1.StoreValue and "
                          "shows it in the dialog", new=[best, start2, end_game3], only=[best, start2, end_game3]),
          a.phone("The finished Star Patrol.", "The finished game on a phone: the ship firing at a saucer, with a "
                  "meteor falling", state={"Ship": {"X": "96", "Y": SHIP_Y}, "LabelScore": {"Text": "Score: 120"},
                                            "LabelLives": {"Text": "Lives: 2"},
                                            "Laser": {"Visible": True, "X": "124", "Y": "200"},
                                            "Alien": {"X": "100", "Y": "110"}, "Rock": {"X": "210", "Y": "300"}})]))

ADV1 = Project(
    7, "star-patrol", "Star Patrol",
    "A space shooter for your phone: slide to steer, tap to fire at the alien saucers, and dodge the meteors.",
    "2 to 3 hours",
    ["Upload pictures and sounds, and use them in an app", "Move ImageSprites with Speed, Heading and Interval",
     "Fit a game to any size of screen with sums", "Detect collisions between sprites",
     "Organise a game with procedures and global variables", "Save a best score with TinyDB"],
    ["A computer with a web browser", "A phone or tablet with the MIT AI2 Companion app",
     "Day 6, Catch the Ball, for sprites, canvases and clocks"],
    "Shooting games have been in arcades and on phones for as long as there have been video games. In this one "
    "you fly a ship along the bottom of the screen, slide your finger to steer and tap to fire. Alien saucers "
    "sweep across the sky, creeping lower every time they turn, and meteors fall from above.\n\n"
    "Every picture and sound in the game is ready to download, and you build the game in twelve steps over "
    "about three sessions: a ship that fits any phone, lasers, a saucer that bounces and explodes, meteors, "
    "lives, a game over dialog and a best score that is saved on the phone.",
    sp,
    ["Sliding a finger steers the ship, which never leaves the screen.",
     "Tapping fires one laser at a time, with a sound.",
     "The saucer bounces at the edges, drops lower, explodes when hit and comes back faster.",
     "Meteors fall at different speeds; they score 5 when shot and cost a life when they hit the ship.",
     "At 0 lives, a dialog shows the score and the best score, and Play again starts a new game.",
     "The best score is still there after the app is closed and opened again."],
    [Challenge("Shields",
               "Give the ship a shield after it loses a life: for 2 seconds, nothing can hurt it.",
               hint="Add a global `shield`. In `LoseLife`, set it to `true` and start a Clock with **TimerInterval** "
                    "2000. In **when Ship.CollidedWith**, only lose a life if `shield` is `false`. When the clock "
                    "fires, set `shield` back to `false` and stop the clock."),
     Challenge("Two saucers",
               "Add a second saucer that flies the other way.",
               hint="Copy the Alien sprite and set its **Heading** to `180`. It needs its own reset procedure, "
                    "edge block and explosion, and the laser's collision block needs one more **else if**."),
     Challenge("Tilt to steer",
               "Steer the ship by tilting the phone instead of sliding a finger.",
               hint="An **OrientationSensor** has a **Roll** that changes as the phone tips left and right. Read it "
                    "in a Clock's Timer every 50 milliseconds, and move the ship by a few pixels the way it "
                    "tips.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 5: the files, the screen, the ship and firing. Upload the files before the session if time is short: it is the slowest part.
2. Session 2, steps 6 to 9: the saucer, collisions, explosions, sound and meteors.
3. Session 3, steps 10 to 12: lives, game over, play again and the best score. Then play each other's games and try the challenges.

Every step shows the blocks it adds or changes, so a student who misses a session can catch up from the pictures.

## Mistakes to look out for

1. A picture that turns upside down or sideways: **Rotates** is still ticked on that sprite.
2. Nothing moves: a sprite's **Speed** is 0, it is not on the canvas, or its **Enabled** is unticked.
3. The laser never fires again: **when Laser.EdgeReached** is missing, so the laser stays visible at the top.
4. The ship starts in the wrong place: **Screen1.Initialize** has not run again after a change. Use **Connect**, then **Refresh Companion Screen**.
5. Score jumps by 20: the score is added in both **Laser.CollidedWith** and an **Alien.CollidedWith** block. Collisions happen to both sprites, so only handle each one once.
6. The sounds do not play: the files were not uploaded, or the Sound's **Source** is not set.

## Going further

Each procedure has one job: `NewGame`, `ResetAlien`, `ResetRock`, `LoseLife` and `EndGame`. Ask students why calling `ResetAlien` from three places is better than copying its blocks three times: one change then fixes all of them.
""",
    words=[("ImageSprite", "A picture on a Canvas that can move by itself and collide with other sprites."),
           ("heading", "The direction a sprite moves, in degrees: 0 is right, 90 is up, 180 left and 270 down."),
           ("collision", "Two sprites touching: App Inventor checks whether the boxes round their pictures "
                         "overlap."),
           ("procedure", "A named stack of blocks, such as `NewGame`, that runs whenever it is called."),
           ("TinyDB", "Storage on the phone that keeps values, even after the app is closed.")],
    icon="i-shield")

# ------------------------------------------------------------ Garden Golf

GG = "garden-golf"
b = App("GardenGolf")
gg = []
b.upload(GG, *aimedia.files(GG))
b.set("Screen1", Title="Garden Golf", ScreenOrientation="Portrait")
b.add("HorizontalArrangement1", "HorizontalArrangement", Width="Fill parent")
b.add("LabelHole", "Label", parent="HorizontalArrangement1", Text="Hole 1 of 3, par 2", FontSize="16",
      FontBold=True, Width="Fill parent")
b.add("LabelStrokes", "Label", parent="HorizontalArrangement1", Text="Strokes: 0", FontSize="16")
b.add("Canvas1", "Canvas", Width="Fill parent", Height="Fill parent", BackgroundImage="grass.png")
gg.append(Step(
    "The course",
    "Start a new project called `GardenGolf`. " + media(GG) + " Upload every file with **Upload File ...** "
    "under **Media**.\n\n"
    "Give **Screen1** the **Title** `Garden Golf` and **ScreenOrientation** Portrait. Add a "
    "**HorizontalArrangement** with **Width** Fill parent, holding two Labels of size 16: `LabelHole`, bold, "
    "saying `Hole 1 of 3, par 2`, with **Width** Fill parent, and `LabelStrokes` saying `Strokes: 0`. Under "
    "it, add a **Canvas** with **Width** and **Height** Fill parent and **BackgroundImage** `grass.png`: a lawn "
    "with a hedge round it.",
    pic=b.designer("A lawn to play on, and a place for the score.", "The Designer with the six files uploaded "
                   "and Canvas1 showing the grass", select="Canvas1", props=["BackgroundImage", "Height", "Width"])))

b.add("Hole", "ImageSprite", parent="Canvas1", Picture="hole.png", Rotates=False, X="114", Y="50")
b.add("GolfBall", "Ball", parent="Canvas1", PaintColor="White", Radius="8", Interval="20", Z="2.0", X="120",
      Y="280")
gg.append(Step(
    "A ball and a hole",
    "Add an **ImageSprite** called `Hole` with **Picture** `hole.png`, and untick **Rotates**. Then add a "
    "**Ball** called `GolfBall`: **PaintColor** White, **Radius** `8`, and **Interval** `20`, so it moves "
    "smoothly. Set its **Z** to `2`: sprites with a bigger Z are drawn in front, so the ball rolls over the hole, "
    "not under it.",
    pic=b.designer("A white ball and a hole, ready to play.", "The Designer with GolfBall selected on the "
                   "canvas", select="GolfBall", props=["Interval", "PaintColor", "Radius", "Z"])))

fling = when("GolfBall", "Flung", set_("GolfBall", "Heading", getp("heading")),
             set_("GolfBall", "Speed", minmax("min", mul(getp("speed"), num(5)), num(15))), params=FLUNG)
edge = when("GolfBall", "EdgeReached", call("GolfBall", "Bounce", ("edge", getp("edge"))), params=("edge",))
b.add_blocks(fling, edge)
TEE = {"X": "132", "Y": "360"}
HOLE1 = {"X": "126", "Y": "52"}
gg.append(Step(
    "Fling it",
    "A **fling** is a quick swipe. Put your finger on the ball and flick it, and **when GolfBall.Flung** happens. "
    "Its `heading` is the direction of the flick, and its `speed` is how fast your finger moved, in pixels a "
    "millisecond.\n\n"
    "Set the ball's **Heading** to the flick's heading, and its **Speed** to the flick's speed times 5. The "
    "**min** block, from **Math**, gives the smaller of two numbers, so the speed is never more than 15, however "
    "hard you flick. **when GolfBall.EdgeReached** bounces it off the hedge. Try it: the ball flies, but never "
    "stops.",
    pics=[b.blocks_editor("Flick the ball, and it flies.", "when GolfBall.Flung set its Heading to heading and its "
                          "Speed to the smaller of speed times 5 and 15; when GolfBall.EdgeReached call Bounce",
                          new=[fling, edge]),
          b.phone("Put a finger on the ball and flick it towards the hole.", "The game on a phone, with the ball "
                  "near the bottom and the hole near the top", state={"GolfBall": TEE, "Hole": HOLE1},
                  tap="GolfBall")]))

b.add("ClockFriction", "Clock", TimerInterval="100")
friction = when("ClockFriction", "Timer",
                if_(compare(get("GolfBall", "Speed"), ">", num(0)),
                    [set_("GolfBall", "Speed", mul(get("GolfBall", "Speed"), num(0.95))),
                     if_(compare(get("GolfBall", "Speed"), "<", num(0.5)), [set_("GolfBall", "Speed", num(0))])]))
b.add_blocks(friction)
gg.append(Step(
    "Friction",
    "A real ball slows down as it rolls, because of **friction** with the grass. Add a **Clock** called "
    "`ClockFriction` with **TimerInterval** `100`. Ten times a second, **when ClockFriction.Timer** multiplies "
    "the ball's speed by 0.95, which takes away a twentieth of it. A fast ball loses a lot of speed and a slow "
    "ball only a little, just like a real one.\n\n"
    "Multiplying never quite reaches 0, so once the speed is below 0.5, set it to 0: the ball has stopped.",
    pic=b.blocks_editor("Ten times a second, the ball loses a twentieth of its speed.", "when ClockFriction.Timer, "
                        "if the speed is more than 0, multiply it by 0.95, and if it is below 0.5 set it to 0",
                        new=[friction], only=[friction])))

strokes = global_("strokes", num(0))
fling2 = b.replace_block(fling, when(
    "GolfBall", "Flung",
    if_(compare(get("GolfBall", "Speed"), "=", num(0)),
        fling["body"] + [setg("strokes", add(getg("strokes"), num(1))),
                         set_("LabelStrokes", "Text", join(text("Strokes: "), getg("strokes")))]), params=FLUNG))
b.add_blocks(strokes, first=True)
gg.append(Step(
    "Count the strokes",
    "In golf, every hit is a **stroke**, and the fewer you take, the better. Make a global `strokes`. Then change "
    "**when GolfBall.Flung**: only if the ball is still, with a speed of 0, does it take the flick, add 1 to "
    "`strokes` and show it. No more pushing a ball that is already rolling!",
    pic=b.blocks_editor("Only a ball that has stopped can be hit, and every hit counts.", "when GolfBall.Flung, if "
                        "its speed is 0, set its heading and speed, add 1 to strokes and show it",
                        new=[strokes, fling2], only=[strokes, fling2])))

b.add("SoundPlop", "Sound", Source="plop.wav")
b.add("Notifier1", "Notifier")
hole_in = proc("HoleIn", set_("GolfBall", "Speed", num(0)), set_("GolfBall", "Visible", boolean(False)),
               call("SoundPlop", "Play"),
               call("Notifier1", "ShowAlert", ("notice", join(text("In the hole in "), getg("strokes"),
                                                              text("!")))))
collide = when("GolfBall", "CollidedWith",
               if_(lcompare(getp("other"), "=", comp("Hole")),
                   [if_(compare(get("GolfBall", "Speed"), "<", num(6)), [callp("HoleIn")],
                        [call("Notifier1", "ShowAlert", ("notice", text("Too fast!")))])]), params=("other",))
b.add_blocks(hole_in, collide)
gg.append(Step(
    "In the hole",
    "Add a **Sound** called `SoundPlop` with **Source** `plop.wav`, and a **Notifier**.\n\n"
    "**when GolfBall.CollidedWith** the hole, check the ball's speed. A slow ball drops in, so `HoleIn` stops "
    "it, hides it, plays the plop and shows how many strokes it took with **ShowAlert**, a message that fades "
    "away by itself. A ball going 6 or faster skips right over the hole, just as it would in real golf.",
    pics=[b.blocks_editor("Slow enough, and it drops in.", "to HoleIn stops and hides the ball, plays the sound "
                          "and shows In the hole in, strokes; when GolfBall.CollidedWith the Hole, if its speed is "
                          "below 6 call HoleIn, else show Too fast!", new=[hole_in, collide],
                          only=[hole_in, collide]),
          b.phone("In the hole!", "The game on a phone, with the message In the hole in 2!",
                  state={"GolfBall": {"Visible": False}, "Hole": HOLE1, "LabelStrokes": {"Text": "Strokes: 2"}},
                  toast="In the hole in 2!")]))

courses = global_("courses", make_list(
    make_list(num(0.47), num(0.82), num(0.45), num(0.12), num(0.5), num(0.08), num(0.3), num(2)),
    make_list(num(0.15), num(0.85), num(0.75), num(0.1), num(0.4), num(0.55), num(0.62), num(3)),
    make_list(num(0.8), num(0.85), num(0.1), num(0.12), num(0.28), num(0.35), num(0.55), num(4))))
hole_no = global_("hole", num(1))


def item(i):
    return select_item(getp("layout"), num(i))


def layout(*body):
    return local_("layout", select_item(getg("courses"), getg("hole")), *body)


W, H = get("Canvas1", "Width"), get("Canvas1", "Height")
place = proc("PlaceBall", layout(
    call("GolfBall", "MoveTo", ("x", mul(item(1), W)), ("y", mul(item(2), H))),
    set_("GolfBall", "Speed", num(0)), set_("GolfBall", "Visible", boolean(True))))
setup = proc("SetUpHole", callp("PlaceBall"), layout(
    call("Hole", "MoveTo", ("x", mul(item(3), W)), ("y", mul(item(4), H))),
    set_("LabelHole", "Text", join(text("Hole "), getg("hole"), text(" of 3, par "), item(8)))),
    setg("strokes", num(0)), set_("LabelStrokes", "Text", text("Strokes: 0")))
start_g = when("Screen1", "Initialize", callp("SetUpHole"))
b.add_blocks(courses, hole_no, place, setup, start_g)
gg.append(Step(
    "Three holes, as lists",
    "Each hole is described by eight numbers in a list: where the tee is, across and down, where the hole is, "
    "the rows for the wall and the pond you will add next, and the hole's par, the number of strokes a good "
    "player needs. `courses` is a list of three of those lists: a **list of lists**.\n\n"
    "The positions are fractions of the canvas, not pixels: 0.5 across is halfway, on any phone. Multiplying by "
    "**Canvas1.Width** or **Canvas1.Height** turns a fraction into pixels for this phone.\n\n"
    "`PlaceBall` and `SetUpHole` both start with **initialize local layout to**, from **Variables**, which picks "
    "this hole's list out of `courses` into a variable that only the blocks inside can use. `PlaceBall` puts the "
    "ball on the tee, and `SetUpHole` also moves the hole, shows the hole number and par, and sets the strokes "
    "back to 0.",
    pics=[b.blocks_editor("Every hole, kept in a list of lists.", "initialize global courses to a list of three "
                          "lists of eight numbers, and global hole to 1", new=[courses, hole_no],
                          only=[courses, hole_no]),
          b.blocks_editor("Set up the hole from its list.", "to PlaceBall moves the ball to the tee from the "
                          "layout list; to SetUpHole calls PlaceBall, moves the hole, shows the hole and par, and "
                          "sets strokes to 0; Screen1.Initialize calls SetUpHole", new=[place, setup, start_g],
                          only=[place, setup, start_g])],
    tip="To find a number in a list of lists, select twice: first the hole's list from `courses`, then the "
        "number from that list."))

b.add("ClockNext", "Clock", TimerEnabled=False, TimerInterval="1500")
hole_in2 = b.replace_block(hole_in, proc("HoleIn", *(hole_in["body"] + [
    set_("ClockNext", "TimerEnabled", boolean(True))])))
next_hole = when("ClockNext", "Timer", set_("ClockNext", "TimerEnabled", boolean(False)),
                 if_(compare(getg("hole"), "<", num(3)), [setg("hole", add(getg("hole"), num(1)))],
                     [setg("hole", num(1))]),
                 callp("SetUpHole"))
b.add_blocks(next_hole)
gg.append(Step(
    "The next hole",
    "Add a **Clock** called `ClockNext`, with **TimerEnabled** unticked and **TimerInterval** `1500`. `HoleIn` "
    "now starts it, so a second and a half after the ball drops, **when ClockNext.Timer** stops the clock, moves "
    "on to the next hole and sets it up. For now, after hole 3 it goes back to hole 1.",
    pics=[b.blocks_editor("A pause to enjoy it, then on to the next hole.", "HoleIn also starts ClockNext; when "
                          "ClockNext.Timer stops it, adds 1 to hole, or goes back to 1 after hole 3, and calls "
                          "SetUpHole", new=[hole_in2, next_hole], only=[hole_in2, next_hole]),
          b.phone("Hole 2: the tee and the hole have moved.", "The game on a phone at hole 2, with the ball at "
                  "the bottom left and the hole at the top right",
                  state={"GolfBall": {"X": "42", "Y": "373"}, "Hole": {"X": "210", "Y": "44"},
                         "LabelHole": {"Text": "Hole 2 of 3, par 3"}})]))

b.add("Wall", "ImageSprite", parent="Canvas1", Picture="wall.png", Rotates=False, Interval="50", Speed="2",
      X="40", Y="170")
wall_edge = when("Wall", "EdgeReached", call("Wall", "Bounce", ("edge", getp("edge"))), params=("edge",))
setup2 = b.replace_block(setup, proc("SetUpHole", callp("PlaceBall"), layout(
    *(setup["body"][1]["body"] + [call("Wall", "MoveTo", ("x", get("Wall", "X")), ("y", mul(item(5), H)))])),
    *setup["body"][2:]))
hole_test = collide["body"][0]["then"]
collide2 = b.replace_block(collide, when(
    "GolfBall", "CollidedWith",
    ifs((lcompare(getp("other"), "=", comp("Hole")), hole_test),
        (lcompare(getp("other"), "=", comp("Wall")),
         [set_("GolfBall", "Heading", sub(num(0), get("GolfBall", "Heading")))])), params=("other",)))
b.add_blocks(wall_edge)
gg.append(Step(
    "A moving wall",
    "Add an ImageSprite called `Wall`, with **Picture** `wall.png`, **Rotates** unticked, **Interval** `50` and "
    "**Speed** `2`. It slides along and **when Wall.EdgeReached** bounces it back. `SetUpHole` moves it to this "
    "hole's row: the fifth number in the list.\n\n"
    "When the ball hits the wall, it should bounce off. The wall is flat, so the ball's direction across stays "
    "the same and its direction up or down flips: a heading of 60, up and to the right, becomes minus 60, down "
    "and to the right. So the new heading is 0 take away the old one. Add an **else if** for the wall to "
    "**when GolfBall.CollidedWith**.",
    pics=[b.blocks_editor("Bounce off the wall: up becomes down.", "when GolfBall.CollidedWith has else if other "
                          "= Wall, set GolfBall.Heading to 0 take away GolfBall.Heading; SetUpHole moves the wall "
                          "to its row; when Wall.EdgeReached call Wall.Bounce", new=[collide2, setup2, wall_edge],
                          only=[collide2, wall_edge, setup2]),
          b.phone("Time your putt to get past the wall.", "The game on a phone, with a wooden wall sliding "
                  "across between the ball and the hole",
                  state={"GolfBall": TEE, "Hole": HOLE1, "Wall": {"X": "70", "Y": "211"}})]))

b.add("Pond", "ImageSprite", parent="Canvas1", Picture="pond.png", Rotates=False, X="20", Y="120")
b.add("SoundSplash", "Sound", Source="splash.wav")
setup3 = b.replace_block(setup2, proc("SetUpHole", callp("PlaceBall"), layout(
    *(setup2["body"][1]["body"] + [call("Pond", "MoveTo", ("x", mul(item(6), W)), ("y", mul(item(7), H)))])),
    *setup2["body"][2:]))
collide3 = b.replace_block(collide2, when(
    "GolfBall", "CollidedWith",
    ifs(*(collide2["body"][0]["branches"] + [
        (lcompare(getp("other"), "=", comp("Pond")),
         [call("SoundSplash", "Play"), setg("strokes", add(getg("strokes"), num(1))),
          set_("LabelStrokes", "Text", join(text("Strokes: "), getg("strokes"))),
          call("Notifier1", "ShowAlert", ("notice", text("Splash! One stroke penalty"))), callp("PlaceBall")])])),
    params=("other",)))
gg.append(Step(
    "Water hazard",
    "Add an ImageSprite called `Pond`, with **Picture** `pond.png` and **Rotates** unticked, and a Sound called "
    "`SoundSplash` with **Source** `splash.wav`. `SetUpHole` moves the pond to its place from numbers 6 and 7 "
    "of the list.\n\n"
    "Land in the pond and it costs you: one more **else if** splashes, adds a penalty stroke, says so, and calls "
    "`PlaceBall` to put the ball back on the tee.",
    pics=[b.blocks_editor("Splash: a penalty stroke, and back to the tee.", "when GolfBall.CollidedWith has else if "
                          "other = Pond: play the splash, add 1 to strokes, show a message and call PlaceBall; "
                          "SetUpHole moves the pond", new=[collide3, setup3], only=[collide3, setup3]),
          b.phone("Steer clear of the pond.", "The game on a phone, with a pond beside the path to the hole",
                  state={"GolfBall": TEE, "Hole": HOLE1, "Wall": {"X": "150", "Y": "211"},
                         "Pond": {"X": "22", "Y": "125"}})]))

total = global_("total", num(0))
best_g = global_("best", num(0))
b.add("TinyDB1", "TinyDB", Namespace="GardenGolf")
hole_in3 = b.replace_block(hole_in2, proc("HoleIn", *(hole_in2["body"] + [
    setg("total", add(getg("total"), getg("strokes")))])))
end_round = proc("EndRound",
                 if_(or_(compare(getg("best"), "=", num(0)), compare(getg("total"), "<", getg("best"))),
                     [setg("best", getg("total")),
                      call("TinyDB1", "StoreValue", ("tag", text("best")), ("valueToStore", getg("best")))]),
                 call("Notifier1", "ShowChooseDialog",
                      ("message", join(text("You took "), getg("total"), text(" strokes, and par is 9. Your best "
                                                                              "round: "), getg("best"))),
                      ("title", text("Round over")), ("button1Text", text("Play again")),
                      ("button2Text", text("Not now")), ("cancelable", boolean(False))))
next_hole2 = b.replace_block(next_hole, when(
    "ClockNext", "Timer", set_("ClockNext", "TimerEnabled", boolean(False)),
    if_(compare(getg("hole"), "<", num(3)), [setg("hole", add(getg("hole"), num(1))), callp("SetUpHole")],
        [callp("EndRound")])))
again_g = when("Notifier1", "AfterChoosing",
               if_(lcompare(getp("choice"), "=", text("Play again")),
                   [setg("hole", num(1)), setg("total", num(0)), callp("SetUpHole")]), params=("choice",))
start_g2 = b.replace_block(start_g, when("Screen1", "Initialize",
                                         setg("best", callv("TinyDB1", "GetValue", ("tag", text("best")),
                                                            ("valueIfTagNotThere", num(0)))),
                                         callp("SetUpHole")))
b.add_blocks(total, best_g, first=True)
b.add_blocks(end_round, again_g)
gg.append(Step(
    "The scorecard",
    "A round is three holes, and the score is the total of all the strokes. Make globals `total` and `best`, and "
    "add a **TinyDB** with **Namespace** `GardenGolf`. `HoleIn` adds each hole's strokes to `total`.\n\n"
    "After hole 3, **when ClockNext.Timer** calls `EndRound` instead of going back to hole 1. In golf a lower "
    "score is better, so a round is a new best if there is no best yet, when `best` is still 0, **or** if "
    "`total` is less than `best`. Save it with **StoreValue**, and show the round in a dialog. Play again starts "
    "from hole 1, with the total back at 0. **Screen1.Initialize** reads the best round when the app opens.",
    pics=[b.blocks_editor("Add up the round, and keep the best.", "HoleIn adds strokes to total; to EndRound saves "
                          "a new best with TinyDB1.StoreValue and shows a dialog; ClockNext.Timer calls EndRound "
                          "after hole 3; AfterChoosing Play again sets hole to 1 and total to 0",
                          new=[total, best_g, hole_in3, end_round, next_hole2, again_g, start_g2],
                          only=[total, best_g, hole_in3, end_round, next_hole2, again_g]),
          b.phone("The finished Garden Golf: three holes, and your best round.", "The game on a phone with the "
                  "Round over dialog", state={"GolfBall": {"Visible": False}, "Hole": {"X": "28", "Y": "53"},
                                               "Wall": {"X": "120", "Y": "125"}, "Pond": {"X": "98", "Y": "245"},
                                               "LabelHole": {"Text": "Hole 3 of 3, par 4"},
                                               "LabelStrokes": {"Text": "Strokes: 4"}},
                  dialog=("Round over", "You took 10 strokes, and par is 9. Your best round: 10",
                          ["Not now", "Play again"]))]))

ADV2 = Project(
    8, "garden-golf", "Garden Golf",
    "Mini golf for your phone: flick the ball, dodge the moving wall and the pond, and sink it in as few strokes "
    "as you can.",
    "2 to 3 hours",
    ["Use the fling gesture's speed and heading", "Slow a ball down with friction, using a Clock",
     "Make a ball bounce off a wall with a little geometry", "Keep a game's levels in a list of lists",
     "Use local variables and fractions of the screen", "Keep the best round with TinyDB"],
    ["A computer with a web browser", "A phone or tablet with the MIT AI2 Companion app",
     "Day 6, Catch the Ball, for sprites, canvases and clocks"],
    "Mini golf is all about the perfect putt: hit the ball too softly and it stops short, too hard and it skips "
    "right over the hole. In this game you flick the ball with your finger, and it rolls, bounces off the hedge "
    "and slows down, just like a real ball.\n\n"
    "There are three holes, each with a wall sliding across and a pond to avoid, and the course is kept in a list "
    "of lists, so adding more holes is easy. You will build it in eleven steps over two or three sessions, and "
    "finish with a scorecard that remembers your best round.",
    gg,
    ["Flicking a still ball sends it the way you flicked, faster for a faster flick.",
     "The ball bounces off the edges and slows down until it stops.",
     "A slow ball drops into the hole; a fast one skips over it.",
     "The wall slides to and fro, and the ball bounces off it.",
     "The pond costs a stroke and puts the ball back on the tee.",
     "After three holes, a dialog shows the total and the best round, which is still there next time."],
    [Challenge("More holes",
               "Design a fourth hole, and a fifth.",
               hint="Add more lists of eight numbers to `courses`. Then change the 3 in **ClockNext.Timer** to "
                    "**length of list** `courses`, so the game works for any number of holes. Fix the label and "
                    "the par of 9 in the dialog too."),
     Challenge("Aim line",
               "While your finger is on the ball, draw a line showing which way it will go.",
               hint="Use the ball's **TouchDown** and **TouchUp** events and the canvas's **Dragged** event: draw "
                    "a line from the ball to your finger with **call Canvas1.DrawLine**, and **call Canvas1.Clear** "
                    "to rub it out."),
     Challenge("Sand trap",
               "Add a bunker of sand that slows the ball right down.",
               hint="Draw a sand picture and add it as a sprite. When the ball collides with it, multiply the "
                    "ball's speed by 0.5.")],
    """
## Timing

Three sessions of about an hour, or two longer ones:

1. Session 1, steps 1 to 5: the course, flinging, bouncing, friction and strokes. Let students try different numbers for the 5, the 15 and the 0.95, and agree which feel best.
2. Session 2, steps 6 to 8: the hole, the list of lists and the next hole. Draw `courses` on the board as a table, one row for each hole.
3. Session 3, steps 9 to 11: the wall, the pond and the scorecard. Then hold a tournament.

Every step shows the blocks it adds or changes, so a student who misses a session can catch up from the pictures.

## Mistakes to look out for

1. The ball cannot be flung: the finger must start on the ball, and the ball must be still. A Radius of 8 is small, so a tablet or a bigger ball helps.
2. The ball never stops: the friction clock's **TimerEnabled** is unticked, or the speed is multiplied by more than 1.
3. Nothing is where it should be: in `courses`, x numbers are fractions of the width and y numbers of the height. A number above 1 is off the screen.
4. The wrong hole appears: `select list item` is given `hole` and `courses` the wrong way round.
5. The ball sticks inside the wall: the heading is set to 180 take away the heading, which bounces off a side wall, not a flat one.

## Going further

`courses` keeps the game's data apart from its blocks, so new holes need no new code. Ask students what else games keep in lists like this: levels, maps and high score tables.
""",
    words=[("fling", "A quick swipe across the screen, with a speed and a direction."),
           ("friction", "A force that slows things down as they rub, here the ball on the grass."),
           ("list of lists", "A list whose items are lists, such as one list of numbers for each hole."),
           ("local variable", "A variable that only the blocks inside its block can use."),
           ("par", "The number of strokes a good player needs for a hole.")],
    icon="i-flag")

# ------------------------------------------------------------ Task Planner

TP = "task-planner"
c = App("TaskPlanner")
tp = []
c.upload(TP, *aimedia.files(TP))
c.set("Screen1", Title="Task Planner", Icon="icon.png")
c.add("HorizontalArrangement1", "HorizontalArrangement", Width="Fill parent")
c.add("TaskBox", "TextBox", parent="HorizontalArrangement1", Hint="What needs doing?", Width="Fill parent")
c.add("AddButton", "Button", parent="HorizontalArrangement1", Text="Add")
c.add("LabelCount", "Label", Text="No tasks yet", FontBold=True)
c.add("TaskList", "ListView", Width="Fill parent", Height="Fill parent", BackgroundColor="White",
      TextColor="Black", FontSize="18", DividerColor="Light Gray")
tp.append(Step(
    "Design the screen",
    "To do list apps are some of the most popular apps there are. They all do the same few things: add a task, "
    "tick it off, sort by what matters most, and remember everything. You will build your own.\n\n"
    "Start a new project called `TaskPlanner`. " + media(TP) + " Upload both, then set **Screen1**'s **Title** "
    "to `Task Planner` and its **Icon** to `icon.png`: the picture the app has on the phone's home screen.\n\n"
    "Add a **HorizontalArrangement** with **Width** Fill parent, holding a TextBox called `TaskBox`, with "
    "**Hint** `What needs doing?` and **Width** Fill parent, and a Button called `AddButton` saying `Add`. Under "
    "it add a bold Label, `LabelCount`, saying `No tasks yet`, then a **ListView** from **User Interface** called "
    "`TaskList`: **Width** and **Height** Fill parent, **BackgroundColor** White, **TextColor** Black, "
    "**FontSize** `18` and **DividerColor** Light Gray.",
    pic=c.designer("A box to type in, a button, a count and a list.", "The Designer with TaskList selected",
                   select="TaskList", props=["BackgroundColor", "DividerColor", "FontSize", "Height", "TextColor",
                                             "Width"])))

tasks = global_("tasks", empty_list())
show = proc("ShowTasks", set_("TaskList", "Elements", getg("tasks")),
            set_("LabelCount", "Text", join(length(getg("tasks")), text(" tasks to do"))))
add_task = when("AddButton", "Click", add_items(getg("tasks"), get("TaskBox", "Text")),
                set_("TaskBox", "Text", text("")), callp("ShowTasks"))
c.add_blocks(tasks, show, add_task)
tp.append(Step(
    "Add a task",
    "The app keeps its tasks in a global list, `tasks`, which starts as **create empty list**, from **Lists**. "
    "**when AddButton.Click** uses **add items to list** to put the text from the box on the end of the list, "
    "then empties the box.\n\n"
    "The procedure `ShowTasks` puts the list on the screen: a ListView's **Elements** is the list it shows. It "
    "also shows how many tasks there are, using **length of list**. Any time the list changes, call "
    "`ShowTasks`.",
    pics=[c.blocks_editor("Add the task to the list, then show the list.", "initialize global tasks to create "
                          "empty list; to ShowTasks sets TaskList.Elements and the count; when AddButton.Click add "
                          "the text to tasks, empty the box and call ShowTasks", new=[tasks, show, add_task]),
          c.phone("Type a task and press Add.", "The app on a phone with three tasks in the list",
                  state={"TaskList": {"Elements": ["Maths homework", "Pack PE kit", "Tidy desk"]},
                         "LabelCount": {"Text": "3 tasks to do"}})]))

c.add("Notifier1", "Notifier")
add_task2 = c.replace_block(add_task, when(
    "AddButton", "Click",
    if_(is_empty(trim(get("TaskBox", "Text"))),
        [call("Notifier1", "ShowAlert", ("notice", text("Type a task first")))],
        [add_items(getg("tasks"), trim(get("TaskBox", "Text"))), set_("TaskBox", "Text", text("")),
         callp("ShowTasks")])))
tp.append(Step(
    "No empty tasks",
    "Pressing Add with nothing in the box adds an empty task. Stop it: **trim**, from **Text**, takes away any "
    "spaces at the start and the end, and **is empty** is `true` when nothing is left. Then a **Notifier**'s "
    "**ShowAlert** says so instead. Otherwise, add the trimmed text.",
    pics=[c.blocks_editor("Only real tasks get on the list.", "when AddButton.Click: if is empty trim "
                          "TaskBox.Text, ShowAlert Type a task first, else add the trimmed text, empty the box and "
                          "call ShowTasks", new=[add_task2], only=[add_task2]),
          c.phone("Nothing to add.", "The app on a phone showing the message Type a task first",
                  state={"TaskList": {"Elements": ["Maths homework", "Pack PE kit", "Tidy desk"]},
                         "LabelCount": {"Text": "3 tasks to do"}}, toast="Type a task first", tap="AddButton")]))

picked = global_("picked", num(0))
pick = when("TaskList", "AfterPicking", setg("picked", get("TaskList", "SelectionIndex")),
            call("Notifier1", "ShowChooseDialog", ("message", get("TaskList", "Selection")),
                 ("title", text("Task")), ("button1Text", text("Done")), ("button2Text", text("Delete")),
                 ("cancelable", boolean(True))))
choose = when("Notifier1", "AfterChoosing",
              if_(or_(lcompare(getp("choice"), "=", text("Done")), lcompare(getp("choice"), "=", text("Delete"))),
                  [remove_item(getg("tasks"), getg("picked")), callp("ShowTasks")]), params=("choice",))
c.add_blocks(picked, first=True)
c.add_blocks(pick, choose)
tp.append(Step(
    "Tick it off",
    "Tap a task and **when TaskList.AfterPicking** happens. **SelectionIndex** is its position in the list, "
    "1 for the first, so keep it in a global `picked`. Then **ShowChooseDialog** asks what to do with the task, "
    "whose text is the list's **Selection**. With **cancelable** `true`, the dialog has a Cancel button too.\n\n"
    "**when Notifier1.AfterChoosing**, `choice` is the text on the button pressed. Done or Delete, the task "
    "comes off the list with **remove list item**, at the position in `picked`.",
    pics=[c.blocks_editor("Tap a task to finish it.", "when TaskList.AfterPicking set picked to SelectionIndex and "
                          "show a dialog with Done and Delete; when Notifier1.AfterChoosing, if choice is Done or "
                          "Delete, remove list item picked from tasks and call ShowTasks",
                          new=[picked, pick, choose], only=[picked, pick, choose]),
          c.phone("Done, deleted, or cancel.", "The app on a phone with a dialog asking about Pack PE kit",
                  state={"TaskList": {"Elements": ["Maths homework", "Pack PE kit", "Tidy desk"]},
                         "LabelCount": {"Text": "3 tasks to do"}},
                  dialog=("Task", "Pack PE kit", ["Cancel", "Delete", "Done"]), tap="dialog-Done")]))

c.add("HorizontalArrangement2", "HorizontalArrangement", before="LabelCount", Width="Fill parent")
c.add("PriorityPicker", "Spinner", parent="HorizontalArrangement2", ElementsFromString="High,Medium,Low",
      Selection="Medium", Prompt="Priority")
line = join(select_item(get("PriorityPicker", "Elements"), select_item(getp("task"), num(2))), text(": "),
            select_item(getp("task"), num(1)))
show2 = c.replace_block(show, proc(
    "ShowTasks",
    local_("lines", empty_list(),
           for_each("task", getg("tasks"), add_items(getp("lines"), line)),
           set_("TaskList", "Elements", getp("lines"))),
    show["body"][1]))
add_task3 = c.replace_block(add_task2, when(
    "AddButton", "Click",
    if_(add_task2["body"][0]["cond"], add_task2["body"][0]["then"],
        [add_items(getg("tasks"), make_list(trim(get("TaskBox", "Text")), get("PriorityPicker", "SelectionIndex"))),
         set_("TaskBox", "Text", text("")), callp("ShowTasks")])))
tp.append(Step(
    "Priorities",
    "Some tasks matter more than others. Add a second HorizontalArrangement, with **Width** Fill parent, and drag "
    "it above `LabelCount`. In it, put a **Spinner** called `PriorityPicker`: a drop down list. Set its "
    "**ElementsFromString** to `High,Medium,Low`, its **Selection** to `Medium` and its **Prompt** to "
    "`Priority`.\n\n"
    "Now each task is a list of its own, made with **make a list**: its text, then its priority, the "
    "Spinner's **SelectionIndex**, which is 1 for High, 2 for Medium and 3 for Low. So `tasks` becomes a list of "
    "lists.\n\n"
    "`ShowTasks` turns them into lines of text. **for each task in list** runs its blocks once for each task. "
    "Each time, it looks up the priority's name in the Spinner's **Elements** and joins it to the task's text, "
    "such as `High: Maths homework`, and adds the line to a local list, `lines`. Then it shows `lines`.",
    pics=[c.blocks_editor("Each task is now a list: its text and its priority.", "when AddButton.Click adds make a "
                          "list of the trimmed text and PriorityPicker.SelectionIndex", new=[add_task3],
                          only=[add_task3]),
          c.blocks_editor("Turn every task into a line of text.", "to ShowTasks: initialize local lines to create "
                          "empty list, for each task in tasks add a join of the priority name, a colon and the "
                          "text, then set TaskList.Elements to lines", new=[show2], only=[show2]),
          c.phone("Every task shows its priority.", "The app on a phone with a priority on every task",
                  state={"PriorityPicker": {"Selection": "High"},
                         "TaskList": {"Elements": ["Medium: Maths homework", "High: Pack PE kit", "Low: Tidy desk"]},
                         "LabelCount": {"Text": "3 tasks to do"}})]))

add_proc = proc("AddTask", local_(
    "task", make_list(trim(get("TaskBox", "Text")), get("PriorityPicker", "SelectionIndex")),
    local_("position", num(1),
           while_(and_(compare(getp("position"), "≤", length(getg("tasks"))),
                       compare(select_item(select_item(getg("tasks"), getp("position")), num(2)), "≤",
                               select_item(getp("task"), num(2)))),
                  setv("position", add(getp("position"), num(1)))),
           insert_item(getg("tasks"), getp("position"), getp("task")))))
add_task4 = c.replace_block(add_task3, when(
    "AddButton", "Click",
    if_(add_task2["body"][0]["cond"], add_task2["body"][0]["then"],
        [callp("AddTask"), set_("TaskBox", "Text", text("")), callp("ShowTasks")])))
c.add_blocks(add_proc)
tp.append(Step(
    "Most important first",
    "Popular apps put the most important tasks at the top. Instead of adding a new task at the end, put it in "
    "its place: after every task with the same priority or a higher one, and before the rest.\n\n"
    "The procedure `AddTask` makes the new task, then starts a local `position` at 1. **while** repeats its "
    "blocks for as long as its test is `true`: here, while there is a task at `position` and that task's "
    "priority number, its second item, is less than or equal to the new one's, it moves `position` on by 1. "
    "When the loop stops, **insert list item** puts the new task in at `position`. "
    "**and** checks its first test first, and stops if it is `false`, so the loop never looks past the end of "
    "the list.\n\n"
    "**when AddButton.Click** now calls `AddTask`.",
    pics=[c.blocks_editor("Find the new task's place, then insert it.", "to AddTask: local task is the text and "
                          "priority, local position starts at 1; while position is no more than the length of "
                          "tasks and the priority at position is no more than the new one, add 1 to position; "
                          "then insert the task at position", new=[add_proc, add_task4],
                          only=[add_proc, add_task4]),
          c.phone("High first, then Medium, then Low.", "The app on a phone with the tasks sorted by priority",
                  state={"PriorityPicker": {"Selection": "Medium"},
                         "TaskList": {"Elements": ["High: Pack PE kit", "High: Science project", "Medium: Maths "
                                                   "homework", "Low: Tidy desk"]},
                         "LabelCount": {"Text": "4 tasks to do"}})],
    tip="Priority numbers go the opposite way to importance: 1 is High. Sorting by the number, smallest first, "
        "puts High at the top."))

c.add("DueButton", "DatePicker", parent="HorizontalArrangement2", Text="Due date")
due = global_("due", text(""))
due_set = when("DueButton", "AfterDateSet",
               setg("due", join(text(" (due "), get("DueButton", "Day"), text(" "), get("DueButton", "MonthInText"),
                                text(")"))),
               set_("DueButton", "Text", join(text("Due "), get("DueButton", "Day"), text(" "),
                                              get("DueButton", "MonthInText"))))
add_proc2 = c.replace_block(add_proc, proc("AddTask", local_(
    "task", make_list(trim(get("TaskBox", "Text")), get("PriorityPicker", "SelectionIndex"), getg("due")),
    add_proc["body"][0]["body"][0])))
line3 = join(select_item(get("PriorityPicker", "Elements"), select_item(getp("task"), num(2))), text(": "),
             select_item(getp("task"), num(1)), select_item(getp("task"), num(3)))
show3 = c.replace_block(show2, proc(
    "ShowTasks",
    local_("lines", empty_list(),
           for_each("task", getg("tasks"), add_items(getp("lines"), line3)),
           set_("TaskList", "Elements", getp("lines"))),
    show2["body"][1]))
add_task5 = c.replace_block(add_task4, when(
    "AddButton", "Click",
    if_(add_task2["body"][0]["cond"], add_task2["body"][0]["then"],
        [callp("AddTask"), set_("TaskBox", "Text", text("")), setg("due", text("")),
         set_("DueButton", "Text", text("Due date")), callp("ShowTasks")])))
c.add_blocks(due, first=True)
c.add_blocks(due_set)
tp.append(Step(
    "Due dates",
    "Add a **DatePicker** called `DueButton` next to the Spinner, saying `Due date`. It looks like a button, and "
    "tapping it opens a calendar. **when DueButton.AfterDateSet** happens once a date is picked, and its **Day** "
    "and **MonthInText** say which: 5 and December, say.\n\n"
    "Keep the date as text in a global `due`, such as ` (due 5 December)`, and show the date on the button. "
    "`AddTask` adds `due` as a third item of each task, and `ShowTasks` joins it on the end of the line. After "
    "adding a task, set `due` back to empty text and the button back to `Due date`, so the next task does not "
    "get the same date by mistake.",
    pics=[c.blocks_editor("Pick a date, and it goes with the task.", "when DueButton.AfterDateSet set due to the "
                          "day and month in brackets and show it on the button; AddTask adds due as item 3; "
                          "ShowTasks joins it on the end", new=[due, due_set, add_proc2, show3, add_task5],
                          only=[due, due_set, add_proc2, show3]),
          c.phone("Tasks with due dates.", "The app on a phone with due dates after some tasks",
                  state={"DueButton": {"Text": "Due 8 December"},
                         "TaskList": {"Elements": ["High: Pack PE kit", "High: Science project (due 5 December)",
                                                   "Medium: Maths homework (due 8 December)", "Low: Tidy desk"]},
                         "LabelCount": {"Text": "4 tasks to do"}})]))

c.add("TinyDB1", "TinyDB", Namespace="TaskPlanner")
save = proc("SaveTasks", call("TinyDB1", "StoreValue", ("tag", text("tasks")), ("valueToStore", getg("tasks"))))
start_t = when("Screen1", "Initialize",
               setg("tasks", callv("TinyDB1", "GetValue", ("tag", text("tasks")),
                                   ("valueIfTagNotThere", empty_list()))),
               callp("ShowTasks"))
add_task6 = c.replace_block(add_task5, when(
    "AddButton", "Click",
    if_(add_task2["body"][0]["cond"], add_task2["body"][0]["then"],
        [callp("AddTask"), callp("SaveTasks"), set_("TaskBox", "Text", text("")), setg("due", text("")),
         set_("DueButton", "Text", text("Due date")), callp("ShowTasks")])))
choose2 = c.replace_block(choose, when(
    "Notifier1", "AfterChoosing",
    if_(choose["body"][0]["cond"], [remove_item(getg("tasks"), getg("picked")), callp("SaveTasks"),
                                    callp("ShowTasks")]), params=("choice",)))
c.add_blocks(save, start_t)
tp.append(Step(
    "Remember everything",
    "Close the app and open it again, and every task has gone. A list in a variable only lasts while the app "
    "runs. Add a **TinyDB** and set its **Namespace** to `TaskPlanner`.\n\n"
    "The procedure `SaveTasks` stores the whole list of lists under the tag `tasks`. Call it after every change: "
    "after adding a task, and after removing one. **when Screen1.Initialize** reads the list back, or an empty "
    "list the very first time, and shows it.",
    pic=c.blocks_editor("Save after every change, and load when the app opens.", "to SaveTasks calls "
                        "TinyDB1.StoreValue tag tasks; when Screen1.Initialize set tasks to TinyDB1.GetValue, or "
                        "an empty list, and call ShowTasks; AddButton.Click and AfterChoosing call SaveTasks",
                        new=[save, start_t, add_task6, choose2], only=[save, start_t, add_task6, choose2]),
    tip="Testing in the Companion, TinyDB keeps its values between tests. If an earlier version saved tasks that "
        "were plain text, **call TinyDB1.ClearAll** once to start afresh."))

c.add("SoundDing", "Sound", Source="ding.wav")
done = global_("done", num(0))
choose3 = c.replace_block(choose2, when(
    "Notifier1", "AfterChoosing",
    ifs((lcompare(getp("choice"), "=", text("Done")),
         [remove_item(getg("tasks"), getg("picked")), setg("done", add(getg("done"), num(1))),
          call("SoundDing", "Play"), call("Notifier1", "ShowAlert", ("notice", text("Well done!")))]),
        (lcompare(getp("choice"), "=", text("Delete")), [remove_item(getg("tasks"), getg("picked"))])),
    callp("SaveTasks"), callp("ShowTasks"), params=("choice",)))
save2 = c.replace_block(save, proc("SaveTasks", save["body"][0],
                                   call("TinyDB1", "StoreValue", ("tag", text("done")), ("valueToStore", getg("done")))))
start_t2 = c.replace_block(start_t, when("Screen1", "Initialize", start_t["body"][0],
                                         setg("done", callv("TinyDB1", "GetValue", ("tag", text("done")),
                                                            ("valueIfTagNotThere", num(0)))),
                                         callp("ShowTasks")))
show4 = c.replace_block(show3, proc("ShowTasks", show3["body"][0], set_(
    "LabelCount", "Text", join(length(getg("tasks")), text(" to do, "), getg("done"), text(" done")))))
c.add_blocks(done, first=True)
tp.append(Step(
    "Well done!",
    "Finishing a task should feel good. Add a Sound called `SoundDing` with **Source** `ding.wav`, and a global "
    "`done` that counts finished tasks.\n\n"
    "Now Done and Delete do different things, so **when Notifier1.AfterChoosing** checks each one. Done removes "
    "the task, adds 1 to `done`, plays the ding and says Well done!, while Delete just removes it. Either way the "
    "list is saved and shown. `SaveTasks` stores `done` too, **Screen1.Initialize** reads it back, and "
    "`ShowTasks` shows both counts, such as `4 to do, 7 done`.",
    pics=[c.blocks_editor("Done: a ding, a message and one more on the count.", "when Notifier1.AfterChoosing: if "
                          "choice = Done remove the task, add 1 to done, play the ding and show Well done!, else "
                          "if choice = Delete remove the task; then save and show", new=[done, choose3],
                          only=[done, choose3]),
          c.blocks_editor("Save the count, load it, and show it.", "SaveTasks also stores done; Screen1.Initialize "
                          "reads it; ShowTasks shows to do and done", new=[save2, start_t2, show4],
                          only=[save2, start_t2, show4]),
          c.phone("Well done!", "The app on a phone showing Well done! after a task is ticked off",
                  state={"TaskList": {"Elements": ["High: Science project (due 5 December)", "Medium: Maths "
                                                   "homework (due 8 December)", "Low: Tidy desk"]},
                         "LabelCount": {"Text": "3 to do, 7 done"}}, toast="Well done!")]))

c.add("ClearButton", "Button", Text="Clear all")
clear = when("ClearButton", "Click",
             call("Notifier1", "ShowChooseDialog", ("message", text("Delete every task on the list?")),
                  ("title", text("Clear all")), ("button1Text", text("Delete all")),
                  ("button2Text", text("Keep them")), ("cancelable", boolean(False))))
choose4 = c.replace_block(choose3, when(
    "Notifier1", "AfterChoosing",
    ifs(*(choose3["body"][0]["branches"] + [(lcompare(getp("choice"), "=", text("Delete all")),
                                             [setg("tasks", empty_list())])])),
    callp("SaveTasks"), callp("ShowTasks"), params=("choice",)))
c.add_blocks(clear)
tp.append(Step(
    "Clear the list",
    "Last, a way to start afresh. Add a Button called `ClearButton`, saying `Clear all`, under the list. "
    "Deleting everything cannot be undone, so the app checks first: **ShowChooseDialog** asks, with the buttons "
    "Delete all and Keep them.\n\n"
    "The same **when Notifier1.AfterChoosing** handles this dialog too, because `choice` says which button was "
    "pressed. One more **else if**: for Delete all, set `tasks` to an empty list, then save and show it as "
    "usual.\n\n"
    "Your planner is finished. Add your real homework, and see how it does.",
    pics=[c.blocks_editor("Check before deleting everything.", "when ClearButton.Click show a dialog Delete every "
                          "task on the list?; AfterChoosing has else if choice = Delete all, set tasks to an empty "
                          "list", new=[clear, choose4], only=[clear, choose4]),
          c.phone("The finished Task Planner.", "The finished app on a phone, with tasks sorted by priority and due "
                  "dates", state={"PriorityPicker": {"Selection": "High"},
                                  "TaskList": {"Elements": ["High: Pack PE kit", "High: Science project (due 5 "
                                                            "December)", "Medium: Maths homework (due 8 "
                                                            "December)", "Medium: Practise piano",
                                                            "Low: Tidy desk"]},
                                  "LabelCount": {"Text": "5 to do, 7 done"}})]))

ADV3 = Project(
    9, "task-planner", "Task Planner",
    "Build your own to do list app: add tasks with a priority and a due date, tick them off, and keep them on "
    "the phone.",
    "2 to 3 hours",
    ["Show a list on screen with a ListView", "Keep data as a list of lists",
     "Loop through a list with for each, and search one with while",
     "Use dialogs, a Spinner and a DatePicker", "Save and load data with TinyDB",
     "Keep the data apart from how it is shown"],
    ["A computer with a web browser", "A phone or tablet with the MIT AI2 Companion app",
     "Day 4, True or False Quiz, for lists and global variables"],
    "To do list apps are on millions of phones, and they all work in much the same way. You type a task and "
    "add it, choose how important it is and when it is due, and tick it off when it is finished. The list is "
    "sorted with the most important tasks first, and it is still there tomorrow.\n\n"
    "Behind the screen, the app keeps every task as a small list inside one big list, and turns them into lines "
    "of text to show. That is how real apps are built: the data in one place and the screen in another. You "
    "will build it in ten steps over two or three sessions.",
    tp,
    ["Adding a task puts it on the list; an empty box gives a message instead.",
     "Tapping a task gives Done, Delete and Cancel.",
     "Tasks show their priority and due date, with High at the top.",
     "Done plays a sound and adds to the done count.",
     "Clear all asks first, then empties the list.",
     "Closing and opening the app keeps every task and the count."],
    [Challenge("Edit a task",
               "Add an Edit button under the list: tap a task, choose Cancel, then press Edit to put the task back "
               "in the box to change it.",
               hint="`picked` still holds the position of the task you tapped. When Edit is pressed, put item 1 of "
                    "that task into `TaskBox`, remove it from `tasks`, and call `ShowTasks`. Pressing Add puts the "
                    "changed task back in its place."),
     Challenge("Overdue",
               "Show tasks that are past their due date in a different way, such as with a star before them.",
               hint="Add a **Clock**. As a fourth item of each task, keep **call Clock1.GetMillis** of the "
                    "DatePicker's **Instant**: the date as a number of milliseconds. In `ShowTasks`, compare it "
                    "with **GetMillis** of **call Clock1.Now**."),
     Challenge("Share the list",
               "Send the whole list to a friend.",
               hint="The **Sharing** component, in **Social**, has **ShareMessage**: join every line of the list "
                    "into one piece of text and share it.")],
    """
## Timing

Three sessions of about an hour, or two longer ones:

1. Session 1, steps 1 to 4: the screen, adding, checking and ticking off tasks. Most students will want to test with their own real tasks, which is a good thing.
2. Session 2, steps 5 to 7: priorities, sorting and due dates. Act out step 6 with students standing in a line holding priority cards, and a new student finding their place.
3. Session 3, steps 8 to 10: saving, the done count and clearing. Then try the challenges.

Every step shows the blocks it adds or changes, so a student who misses a session can catch up from the pictures.

## Mistakes to look out for

1. The list shows strange brackets after step 5: `TaskList.Elements` is set to `tasks`, a list of lists, instead of `lines`.
2. The app stops with an error about select list item after step 8: TinyDB still holds tasks saved before they were lists. Call **TinyDB1.ClearAll** once.
3. The wrong task is removed: `picked` is set somewhere other than **AfterPicking**, or the list was changed between picking and choosing.
4. Every task gets the same date: `due` is not set back to empty text after adding.
5. New tasks go to the bottom: in `AddTask`, the test compares item 1, the text, instead of item 2, the priority.

## Going further

`tasks` is the app's data and `ShowTasks` is how it is shown: change one without the other, and the app still works. Ask students how they could show the tasks differently, such as Low first, without changing how they are stored.
""",
    words=[("ListView", "A component that shows a list of text, one item to a row, which can be tapped."),
           ("list of lists", "A list whose items are lists, such as one list for each task."),
           ("for each", "A loop that runs its blocks once for every item in a list."),
           ("while", "A loop that repeats its blocks for as long as its test is true."),
           ("TinyDB", "Storage on the phone that keeps values, even after the app is closed.")],
    icon="i-check-circle")

ADVANCED = [ADV1, ADV2, ADV3]
