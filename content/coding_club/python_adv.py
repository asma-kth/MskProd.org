"""Coding Club, Python track: the three advanced projects, bigger tkinter
games built over two or three sessions. Each program is written once, with
tags saying at which step each line arrives (see staged)."""
from . import Step, Challenge, Project, Thonny, Window, staged

# ---------------------------------------------------------- Galaxy Guard

GG = '''import tkinter as tk
import random

WIDTH = 560
HEIGHT = 420
@2|SHIP_Y = HEIGHT - 40

window = tk.Tk()
window.title("Galaxy Guard")
window.resizable(False, False)
canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg="#0b0f2a", highlightthickness=0)
canvas.pack()

# a sky full of stars: each one a tiny circle in a random place
@12|stars = []
for i in range(80):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.choice([2, 2, 2, 3, 4])
    colour = random.choice(["white", "#9fb4ff", "#ffe8a3"])
@-12|    canvas.create_oval(x, y, x + size, y + size, fill=colour, outline="")
@12|    star = canvas.create_oval(x, y, x + size, y + size, fill=colour, outline="")
@12|    stars.append({"id": star, "speed": size / 2})
@7{

# the score, top left
score = 0
score_text = canvas.create_text(12, 10, text="Score: 0", anchor="nw", fill="white", font=("Arial", 14, "bold"))
@}
@9{
lives = 3
lives_text = canvas.create_text(WIDTH - 12, 10, text="Lives: 3", anchor="ne", fill="white",
                                font=("Arial", 14, "bold"))
@}
@11{
wave = 1
wave_text = canvas.create_text(WIDTH / 2, 10, text="Wave 1", anchor="n", fill="#9fb4ff", font=("Arial", 14, "bold"))
@}
@2{

ship_x = WIDTH / 2
@}
@3|keys = set()
@4|lasers = []
@4|reload = 0
@5|aliens = []
@6|fleet_direction = 1
@6|fleet_speed = 1.5
@8|sparks = []
@9|bombs = []
@9|shield = 0
@10|playing = True
@2{

def draw_ship(x, y):
    # the ship is four shapes that share the tag "ship", so one move() moves them all
    canvas.create_polygon(x - 24, y + 14, x, y - 8, x + 24, y + 14, x, y + 6, fill="#2a9df4", outline="",
                          tags="ship")
    canvas.create_polygon(x - 7, y + 10, x, y - 24, x + 7, y + 10, fill="#e0f2ff", outline="", tags="ship")
    canvas.create_oval(x - 4, y - 10, x + 4, y, fill="#ff4f9a", outline="", tags="ship")
    canvas.create_rectangle(x - 4, y + 10, x + 4, y + 17, fill="orange", outline="", tags=("ship", "flame"))
@}
@3{

def key_down(event):
    keys.add(event.keysym)
@10|    if event.keysym in ("r", "R") and not playing:
@10|        new_game()

def key_up(event):
    keys.discard(event.keysym)

def move_ship():
    global ship_x
    if "Left" in keys and ship_x > 30:
        canvas.move("ship", -6, 0)
        ship_x = ship_x - 6
    if "Right" in keys and ship_x < WIDTH - 30:
        canvas.move("ship", 6, 0)
        ship_x = ship_x + 6
@4|    if "space" in keys:
@4|        fire()
@}
@4{

def fire():
    global reload
    # one laser at a time: reload counts down between shots
    if reload == 0:
        laser = canvas.create_rectangle(ship_x - 2, SHIP_Y - 34, ship_x + 2, SHIP_Y - 18, fill="#7df9ff",
                                        outline="", tags="laser")
        lasers.append(laser)
        reload = 10

def move_lasers():
    global reload
    if reload > 0:
        reload = reload - 1
    # loop over a copy of the list, lasers[:], because lasers may be removed from it
    for laser in lasers[:]:
        canvas.move(laser, 0, -12)
        if canvas.coords(laser)[3] < 0:
            canvas.delete(laser)
            lasers.remove(laser)
@}
@5{

def draw_alien(x, y, colour, tag):
    # a round head, two eyes and three legs, with the tag "alien" and a tag of its own
    tags = ("alien", tag)
    canvas.create_oval(x + 3, y, x + 31, y + 20, fill=colour, outline="", tags=tags)
    for leg in (0, 11, 22):
        canvas.create_polygon(x + leg, y + 26, x + leg + 6, y + 14, x + leg + 12, y + 26, fill=colour,
                              outline="", tags=tags)
    for eye in (9, 19):
        canvas.create_oval(x + eye, y + 5, x + eye + 7, y + 12, fill="white", outline="", tags=tags)
        canvas.create_oval(x + eye + 2, y + 7, x + eye + 5, y + 10, fill="black", outline="", tags=tags)

def make_fleet():
    colours = ["#ff4f9a", "#ffb000", "#4ade80", "#38bdf8"]
    for row in range(4):
        for col in range(8):
            x = 40 + col * 50
            y = 50 + row * 40
            tag = "a" + str(row) + str(col)
            draw_alien(x, y, colours[row], tag)
            # a dictionary keeps everything about one alien together
            aliens.append({"x": x, "y": y, "tag": tag, "colour": colours[row], "points": 40 - row * 10})
@}
@6{

def move_fleet():
    global fleet_direction
@-11|    step = fleet_speed * fleet_direction
@11|    # the fewer aliens are left, the faster they march
@11|    step = (fleet_speed + (32 - len(aliens)) * 0.06) * fleet_direction
    drop = 0
    # if any alien would go off the side, turn round and come down instead
    for alien in aliens:
        if alien["x"] + step < 10 or alien["x"] + 34 + step > WIDTH - 10:
            fleet_direction = -fleet_direction
            step = 0
            drop = 16
            break
    for alien in aliens:
        alien["x"] = alien["x"] + step
        alien["y"] = alien["y"] + drop
    canvas.move("alien", step, drop)
@10{
    # if the fleet gets down to the ship, the game is over
    for alien in aliens:
        if alien["y"] + 26 > SHIP_Y - 24:
            end_game("They landed!")
            break
@}
@}
@7{

def overlap(a, b):
    # two boxes (left, top, right, bottom) overlap unless one is
    # wholly to the left of, to the right of, above or below the other
    return a[0] < b[2] and a[2] > b[0] and a[1] < b[3] and a[3] > b[1]

def check_hits():
    global score
    for laser in lasers[:]:
        laser_box = canvas.coords(laser)
        for alien in aliens[:]:
            alien_box = (alien["x"], alien["y"], alien["x"] + 34, alien["y"] + 26)
            if overlap(laser_box, alien_box):
                canvas.delete(alien["tag"])
                aliens.remove(alien)
                canvas.delete(laser)
                lasers.remove(laser)
                score = score + alien["points"]
                canvas.itemconfig(score_text, text="Score: " + str(score))
@8|                explode(alien["x"] + 17, alien["y"] + 13, alien["colour"])
                break
@}
@8{

def explode(x, y, colour):
    # a burst of sparks, each with its own speed and direction
    for i in range(14):
        spark = canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill=colour, outline="", tags="spark")
        sparks.append({"id": spark, "dx": random.uniform(-6, 6), "dy": random.uniform(-6, 6), "life": 16})

def move_sparks():
    for spark in sparks[:]:
        canvas.move(spark["id"], spark["dx"], spark["dy"])
        spark["life"] = spark["life"] - 1
        if spark["life"] == 6:
            canvas.itemconfig(spark["id"], fill="white")
        if spark["life"] == 0:
            canvas.delete(spark["id"])
            sparks.remove(spark)
@}
@9{

def drop_bombs():
    # now and then a random alien drops a bomb
    if aliens and random.randint(1, 40) == 1:
        alien = random.choice(aliens)
        x = alien["x"] + 17
        y = alien["y"] + 26
        bomb = canvas.create_oval(x - 4, y, x + 4, y + 12, fill="#ff6b35", outline="#ffd166", tags="bomb")
        bombs.append(bomb)

def move_bombs():
    global lives, shield
    ship_box = (ship_x - 24, SHIP_Y - 24, ship_x + 24, SHIP_Y + 14)
    for bomb in bombs[:]:
        canvas.move(bomb, 0, 5)
        box = canvas.coords(bomb)
        if overlap(box, ship_box) and shield == 0:
            canvas.delete(bomb)
            bombs.remove(bomb)
            lives = lives - 1
            canvas.itemconfig(lives_text, text="Lives: " + str(lives))
            explode(ship_x, SHIP_Y, "#2a9df4")
            shield = 60
@10|            if lives == 0:
@10|                end_game("Game over")
        elif box[1] > HEIGHT:
            canvas.delete(bomb)
            bombs.remove(bomb)
    # after a hit the ship blinks, and bombs cannot hurt it, for 60 frames
    if shield > 0:
        shield = shield - 1
        if shield % 6 < 3:
            canvas.itemconfig("ship", state="hidden")
        else:
            canvas.itemconfig("ship", state="normal")
@}
@10{

def end_game(message):
    global playing
    playing = False
    # a dark panel behind the words, so they can be read whatever is under them
    canvas.create_rectangle(WIDTH / 2 - 190, HEIGHT / 2 - 66, WIDTH / 2 + 190, HEIGHT / 2 + 54, fill="#0b0f2a",
                            outline="#9fb4ff", width=2, tags="message")
    canvas.create_text(WIDTH / 2, HEIGHT / 2 - 20, text=message, fill="white", font=("Arial", 36, "bold"),
                       tags="message")
    canvas.create_text(WIDTH / 2, HEIGHT / 2 + 26, text="Press R to play again", fill="#9fb4ff",
                       font=("Arial", 14), tags="message")

def new_game():
@-11|    global score, lives, shield, playing, fleet_direction
@11|    global score, lives, shield, playing, fleet_direction, wave, fleet_speed
    # clear away the last game, then set everything back to the start
    canvas.delete("alien", "laser", "bomb", "spark", "message")
    aliens.clear()
    lasers.clear()
    bombs.clear()
    sparks.clear()
    score = 0
    lives = 3
    shield = 0
    fleet_direction = 1
@11|    wave = 1
@11|    fleet_speed = 1.5
    canvas.itemconfig(score_text, text="Score: 0")
    canvas.itemconfig(lives_text, text="Lives: 3")
@11|    canvas.itemconfig(wave_text, text="Wave 1")
    canvas.itemconfig("ship", state="normal")
    make_fleet()
    playing = True
@}
@11{

def check_wave():
    global wave, fleet_speed, fleet_direction
    # every alien gone: the next wave comes in faster
    if not aliens:
        wave = wave + 1
        fleet_speed = fleet_speed + 0.5
        fleet_direction = 1
        canvas.itemconfig(wave_text, text="Wave " + str(wave))
        canvas.create_text(WIDTH / 2, HEIGHT / 2, text="Wave " + str(wave), fill="#ffd166",
                           font=("Arial", 40, "bold"), tags="banner")
        window.after(1500, hide_banner)
        make_fleet()

def hide_banner():
    canvas.delete("banner")
@}
@12{

def move_stars():
    # stars drift down and wrap round to the top: the ship seems to fly
    for star in stars:
        canvas.move(star["id"], 0, star["speed"])
        if canvas.coords(star["id"])[1] > HEIGHT:
            canvas.move(star["id"], 0, -HEIGHT - 5)
    # the engine flickers
    canvas.itemconfig("flame", fill=random.choice(["orange", "#ffd166", "#ff5e00"]))
@}
@3{

def game_loop():
@12|    move_stars()
@-10|    move_ship()
@4-10|    move_lasers()
@6-10|    move_fleet()
@7-10|    check_hits()
@9-10|    drop_bombs()
@9-10|    move_bombs()
@10{
    if playing:
        move_ship()
        move_lasers()
        move_fleet()
        check_hits()
        drop_bombs()
        move_bombs()
@11|        check_wave()
@}
@8|    move_sparks()
    # do it all again in 30 milliseconds: about 33 times a second
    window.after(30, game_loop)
@}
@2{

draw_ship(ship_x, SHIP_Y)
@}
@5-10|make_fleet()
@10|new_game()
@3|window.bind("<KeyPress>", key_down)
@3|window.bind("<KeyRelease>", key_up)
@3|game_loop()

window.mainloop()'''

GG_STEPS = staged.steps(GG, 12, where="python/galaxy-guard")
GG_FILE = "galaxy_guard.py"
# play a little: the fleet marches, the ship glides left and fires
GG_PLAY = [("run", 900), ("key", "Left"), ("run", 450), ("release", "Left"), ("key", "space"), ("run", 520),
           ("release", "space")]

ADV1 = Project(
    7, "galaxy-guard", "Galaxy Guard",
    "Defend the galaxy from a marching alien fleet: a fixed shooter with lasers, explosions, lives and waves, "
    "built from shapes on a tkinter canvas.",
    "2 to 3 hours",
    ["Run a game loop 33 times a second with `after()`",
     "Read keys that are held down, using a set",
     "Move a group of shapes at once with tags",
     "Keep each alien in a dictionary, and all of them in a list",
     "Detect collisions between boxes",
     "Add particle explosions, lives, waves and a restart"],
    ["A computer with Thonny or IDLE, or this page's **Run it here** button",
     "A keyboard: you play with the arrow keys and Space",
     "Days 5 and 6, for windows, functions and `global`"],
    "In a fixed shooter your ship slides along the bottom of the screen while a fleet of aliens marches down "
    "from above. Games like this filled the first video arcades, and they are still one of the best ways to learn "
    "how every video game works.\n\n"
    "You will build the whole game from shapes on a tkinter canvas: a starry sky, a ship that glides and fires, "
    "a fleet of 32 aliens that marches and drops bombs, explosions, a score, lives, a game over screen and waves "
    "that get faster and faster. It is a big project, so it is split into twelve steps over about three "
    "sessions, and every step ends with a game you can run.",
    [
        Step("A window full of stars",
             "Save a new file as `galaxy_guard.py`. `WIDTH` and `HEIGHT` are in capitals because they never "
             "change while the game runs: programmers call them **constants**. The **canvas** is a drawing area "
             "inside the window, and `highlightthickness=0` takes away the thin border Tk puts round it.\n\n"
             "The loop draws 80 stars. Each one is a tiny circle at a random place, with a random size and colour "
             "from a list: `random.randint` picks a whole number and `random.choice` picks an item from a list. "
             "`create_oval(x1, y1, x2, y2)` draws a circle inside the box from (x1, y1) to (x2, y2), and "
             "`outline=\"\"` leaves off its black edge. Remember that on a canvas (0, 0) is the top left corner, "
             "and y grows **down** the screen.",
             code=GG_STEPS[0], caption="A dark sky with 80 stars, different every time you run it."),
        Step("Build the ship from shapes",
             "`create_polygon` joins a list of points with straight lines and fills the shape inside. The ship "
             "is four shapes: the wings, the body, a pink cockpit and an orange engine.\n\n"
             "`draw_ship(x, y)` draws every shape around the point (x, y), so the same function could draw a ship "
             "anywhere. Each shape gets `tags=\"ship\"`. A **tag** is a name you give to shapes, and from now on "
             "the whole ship can be moved, hidden or recoloured at once by its tag. `ship_x` remembers where the "
             "middle of the ship is.",
             code=GG_STEPS[1], caption="The ship, ready at the bottom of the screen."),
        Step("Steer with the arrow keys",
             "Every video game has a **game loop**: a function that moves everything a tiny amount, then runs "
             "again, many times a second. `window.after(30, game_loop)` asks the window to call `game_loop` again "
             "in 30 milliseconds, so it runs about 33 times a second. Each run is called a **frame**.\n\n"
             "The keys are kept in a **set**, `keys`. When a key goes down, `key_down` adds its name, and when it "
             "comes up, `key_up` takes it out again, so the set always holds exactly the keys being held. That "
             "lets you hold two keys at once later, to move and fire together.\n\n"
             "`move_ship` checks the set every frame. `canvas.move(\"ship\", -6, 0)` moves every shape tagged "
             "ship 6 pixels left. `ship_x` is changed too, so the program always knows where the ship is, and it "
             "stops at the edges. `global ship_x` lets the function change the variable made outside it.",
             code=GG_STEPS[2], actions=[("key", "Left"), ("run", 1500), ("release", "Left")],
             caption="Click the window, then hold Left or Right: the ship glides and stops at the edge.",
             tip="The window only hears the keys once it has been clicked. Key names have capitals: `Left` and "
                 "`Right`, but `space` is all lower case."),
        Step("Fire lasers",
             "`fire` makes a thin cyan rectangle just above the ship's nose. `canvas.create_rectangle` gives "
             "back a number for the new shape, its **id**, and the id goes into the list `lasers`.\n\n"
             "Each frame, `move_lasers` moves every laser 12 pixels up. `canvas.coords(laser)` gives its box as "
             "[left, top, right, bottom], so `[3]` is its bottom edge: once that is above the top of the window, "
             "the laser is deleted and taken out of the list. The loop runs over a copy of the list, `lasers[:]`, "
             "because taking items out of a list while you loop through it makes the loop skip some.\n\n"
             "`reload` counts down from 10 after each shot, and you can only fire at 0, so holding Space fires "
             "three lasers a second, not 33.",
             code=GG_STEPS[3], actions=[("key", "space"), ("run", 950), ("release", "space")],
             caption="Hold Space: a stream of lasers, three a second."),
        Step("The alien fleet",
             "`draw_alien(x, y, colour, tag)` draws one alien from shapes, with (x, y) its top left corner: a "
             "round head, three pointed legs made in a loop, and two eyes, each a white circle with a black one "
             "inside.\n\n"
             "Every alien gets two tags: `alien`, which all of them share, and one of its own, such as `a23` for "
             "row 2, column 3, so that it can be deleted alone. `make_fleet` uses a loop inside a loop: 4 rows of 8 "
             "columns is 32 aliens, and each row has its own colour.\n\n"
             "Everything the game needs to know about one alien goes in a **dictionary**: a set of named values, "
             "such as `alien[\"x\"]` or `alien[\"points\"]`. The top row is worth 40 points and the bottom row 10. "
             "All 32 dictionaries go in the list `aliens`.",
             code=GG_STEPS[4], caption="Four rows of aliens, each colour worth different points."),
        Step("The fleet marches",
             "Each frame, `move_fleet` moves the fleet by `step` pixels: `fleet_speed` times `fleet_direction`, "
             "which is 1 to go right and minus 1 to go left.\n\n"
             "Before it moves, it checks every alien: if one would go past either side, the fleet turns round "
             "instead, by flipping the sign of `fleet_direction`, and drops 16 pixels down. `break` stops "
             "checking once one alien has hit the side.\n\n"
             "Each alien's `x` and `y` in its dictionary are changed, then one `canvas.move(\"alien\", step, "
             "drop)` moves every alien shape on the screen. The game needs to know where each alien is for the "
             "next step: hitting them.",
             code=GG_STEPS[5], actions=[("run", 4200)],
             caption="The fleet marches to the side, drops a row, and turns back."),
        Step("Hit them, and score",
             "To know whether a laser has hit an alien, the game treats both as boxes: (left, top, right, "
             "bottom). Two boxes overlap unless one is completely to the left of the other, completely to the "
             "right, completely above or completely below. `overlap(a, b)` checks all four: when it is `True`, "
             "something has been hit. This is called **collision detection**, and nearly every game has it.\n\n"
             "`check_hits` tests every laser against every alien. On a hit, it deletes the alien by its own tag, "
             "deletes the laser, adds the alien's points to `score`, and changes the score's text with "
             "`itemconfig`. `break` moves on to the next laser, because this one is gone.\n\n"
             "The score's text has `anchor=\"nw\"`, north west, so its top left corner sits at (12, 10).",
             code=GG_STEPS[6], actions=[("key", "space"), ("run", 1300), ("release", "space"), ("run", 300)],
             caption="Lasers knock aliens out of the fleet, and the score goes up."),
        Step("Explosions",
             "A hit alien bursts into 14 sparks. Each spark is a small circle in a dictionary with its own speed "
             "across, `dx`, and down, `dy`. `random.uniform(-6, 6)` picks a decimal number between minus 6 and 6, "
             "so every spark flies off in a different direction at a different speed.\n\n"
             "Every frame each spark moves, and loses one from its `life`. At 6 it turns white, as if it is "
             "burning out, and at 0 it is deleted. Lots of tiny moving shapes like this are called "
             "**particles**: games use them for fire, smoke, rain and explosions.",
             code=GG_STEPS[7], actions=[("key", "space"), ("run", 520), ("release", "space")],
             caption="A hit alien bursts into sparks that fly apart and burn out."),
        Step("The aliens fight back",
             "`random.randint(1, 40) == 1` is `True` about once in every 40 frames, so a bomb falls a little "
             "more than once a second, from a random alien.\n\n"
             "`move_bombs` moves each bomb down. A bomb that hits the ship's box costs a life, explodes in blue "
             "sparks and starts a **shield**: for the next 60 frames bombs cannot hurt the ship, and it blinks so "
             "you can see. `shield % 6` is the remainder after dividing by 6, which counts 0 to 5 over and over: "
             "the ship is hidden for three frames, then shown for three. Bombs that fall off the bottom are "
             "deleted, so the game never fills up with shapes nobody can see.",
             code=GG_STEPS[8], actions=[("run", 5200)],
             caption="Bombs fall from the fleet. One hit, and a life is gone."),
        Step("Game over, and play again",
             "`playing` is `True` while the game is on, and the game loop only moves things while it is. There "
             "are two ways to lose: running out of lives, or letting the fleet march all the way down to the "
             "ship. Either way `end_game` sets `playing` to `False` and writes the message, tagged `message`.\n\n"
             "`new_game` sets everything back to the start: one `delete` with several tags clears every alien, "
             "laser, bomb, spark and message, `clear()` empties the lists, and the numbers go back to their "
             "first values. Pressing R calls it when the game is over, and the program now calls `new_game()` "
             "to start, instead of `make_fleet()`.",
             code=GG_STEPS[9], actions=[("run", 60000)],
             caption="Game over. Press R to play again."),
        Step("Wave after wave",
             "`not aliens` is `True` when the list is empty: the whole fleet is destroyed. `check_wave` then "
             "starts the next wave with a fleet that marches half a pixel faster, shows a big banner, and asks "
             "the window to call `hide_banner` in 1500 milliseconds, a second and a half, to delete it.\n\n"
             "The fleet also speeds up as it shrinks: every alien destroyed adds 0.06 to the speed, so the last "
             "alien of a wave races across the screen. Try it!",
             code=GG_STEPS[10], actions=GG_PLAY,
             caption="Wave 1 at the top. Clear the fleet and wave 2 marches in faster."),
        Step("Fly through space",
             "Last, some movement in the sky. The stars now go in a list, each with a speed that depends on its "
             "size, and every frame they drift down and wrap round to the top. Big stars move faster than small "
             "ones, so the small ones seem further away: games call this **parallax**, and it makes a flat screen "
             "feel deep.\n\n"
             "The engine flickers too, by giving every shape tagged `flame` a random colour each frame. Now play: "
             "how many waves can you survive?",
             code=GG_STEPS[11], actions=GG_PLAY,
             caption="The finished Galaxy Guard: stars streaming past, and the fleet coming down."),
    ],
    ["Holding Left or Right glides the ship, and it stops at the edges.",
     "Holding Space fires a laser three times a second.",
     "The fleet marches to one side, drops a row and turns back.",
     "A laser that hits an alien makes it burst into sparks, and adds its points to the score.",
     "A bomb that hits the ship takes a life, and the ship blinks while it is safe.",
     "Losing every life, or letting the fleet land, ends the game, and R starts a new one.",
     "Clearing the fleet brings in a faster wave, with a banner."],
    [Challenge("Bunkers",
               "Put three bunkers above the ship that stop bombs.",
               hint="Draw each bunker as a rectangle and keep their boxes in a list. In `move_bombs`, delete any "
                    "bomb that overlaps a bunker. For more of a challenge, give each bunker 5 hits before it "
                    "crumbles away."),
     Challenge("Triple lasers",
               "Now and then a destroyed alien drops a star. Catch it, and you fire three lasers at once for five "
               "seconds.",
               hint="A star falls like a bomb, but catching it sets `power = 165`, which is 165 frames. In `fire`, "
                    "while `power` is more than 0, make lasers at `ship_x - 14`, `ship_x` and `ship_x + 14`, and "
                    "count `power` down in the game loop."),
     Challenge("A mothership",
               "Every so often a big saucer flies across the top of the screen, worth 100 points.",
               hint="Draw it just off the left edge with its own tag, keep its x in a variable, and move it right "
                    "each frame. Check it for laser hits just like an alien, and delete it when it leaves the "
                    "right side.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 4: the sky, a ship that steers and fires. Spend time on the game loop in step 3: act it out, with one student as the loop calling itself every 30 milliseconds.
2. Session 2, steps 5 to 8: the fleet, collisions, the score and explosions. Draw two overlapping boxes on the board to explain `overlap`.
3. Session 3, steps 9 to 12: bombs, lives, game over, waves and the moving sky. Then let students play each other's games and try the challenges.

Every step shows the whole program so far, so a student who misses a session can copy the last step they finished and carry on.

## Mistakes to look out for

1. The ship does not move: the window has not been clicked, so it does not have the keyboard, or a key name is misspelt. `Left` and `Right` start with capitals, `space` does not.
2. *UnboundLocalError*: a function changes a variable made outside it, but the `global` line is missing or does not list it.
3. The game gets slower and slower: lasers, bombs or sparks that leave the screen are not being deleted, so the program moves thousands of shapes nobody can see.
4. Taking items out of a list while looping over it: always loop over a copy, such as `lasers[:]`.
5. Part of the ship stays behind when it moves: every part needs `tags="ship"`.

## Going further

The game loop here reads the keys, moves everything, checks for collisions and draws, and that is the shape of almost every video game ever written. Ask students to find each of those four jobs in the finished `game_loop`. The game draws about 300 shapes, so on a slow computer it may stutter: fewer stars helps.
""",
    words=[("game loop", "A function that moves everything a little, then runs again, many times a second."),
           ("frame", "One run of the game loop: here, 33 a second."),
           ("tag", "A name given to shapes on a canvas, so they can be moved or deleted together."),
           ("dictionary", "Named values kept together, such as `alien[\"x\"]` and `alien[\"points\"]`."),
           ("collision detection", "Checking whether two things in a game are touching."),
           ("particles", "Lots of tiny moving shapes that make fire, smoke or explosions.")],
    file=GG_FILE, icon="i-shield")


# ------------------------------------------------------------ Rocket Hop

RH = '''import tkinter as tk
import random
@8|import math

WIDTH = 560
HEIGHT = 420
GROUND = HEIGHT - 34
@2|ROCKET_X = 140
@3|GRAVITY = 0.45
@4|BOOST = -7.5
@5|GAP = 150
@5|PILLAR_W = 64

window = tk.Tk()
window.title("Rocket Hop")
window.resizable(False, False)
canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, highlightthickness=0)
canvas.pack()

def mix(colour1, colour2, t):
    # a colour part of the way from colour1 to colour2: t = 0 gives colour1, and t = 1 gives colour2
    red = int(colour1[0] + (colour2[0] - colour1[0]) * t)
    green = int(colour1[1] + (colour2[1] - colour1[1]) * t)
    blue = int(colour1[2] + (colour2[2] - colour1[2]) * t)
    return f"#{red:02x}{green:02x}{blue:02x}"

# a sunset sky: 42 bands, each a little more orange than the one above
for band in range(42):
    colour = mix((27, 20, 100), (255, 126, 95), band / 41)
    canvas.create_rectangle(0, band * 10, WIDTH, band * 10 + 10, fill=colour, outline="")
@12{

# far away stars and a ringed planet, which drift slowly by
stars = []
for i in range(40):
    x = random.randint(0, WIDTH)
    y = random.randint(0, 220)
    stars.append(canvas.create_oval(x, y, x + 2, y + 2, fill="white", outline=""))
canvas.create_oval(390, 46, 460, 116, fill="#f59e9e", outline="", tags="planet")
canvas.create_oval(368, 76, 482, 88, outline="#fde68a", width=3, tags="planet")
@}

# the ground: dark rock with a bumpy top
points = [0, HEIGHT]
for x in range(0, WIDTH + 40, 40):
    points.append(x)
    points.append(GROUND + random.randint(-6, 6))
points.append(WIDTH)
points.append(HEIGHT)
canvas.create_polygon(points, fill="#2b1650", outline="")
@2{

# the rocket's shapes, as points round its middle, (0, 0), each with its colour
ROCKET = [
    ([-22, -9, 10, -9, 26, 0, 10, 9, -22, 9], "#f1f5f9"),
    ([-22, -9, -31, -20, -12, -9], "#ef4444"),
    ([-22, 9, -31, 20, -12, 9], "#ef4444"),
    ([1, -5, 7, -5, 10, 0, 7, 5, 1, 5, -2, 0], "#38bdf8"),
    ([-22, -6, -36, 0, -22, 6], "orange"),
]
rocket_y = HEIGHT / 2
rocket_parts = []
@}
@3|vy = 0
@5|pillars = []
@5|speed = 3
@5|count = 0
@6-8|state = "playing"
@8|state = "ready"
@8|frames = 0
@8|crashed_at = 0
@7|score = 0
@10|puffs = []
@6{
message = canvas.create_text(WIDTH / 2, 115, text="", fill="white", font=("Arial", 32, "bold"), tags="hud")
info = canvas.create_text(WIDTH / 2, 160, text="", fill="white", font=("Arial", 14, "bold"), justify="center",
                          tags="hud")
@}
@7{
score_shadow = canvas.create_text(WIDTH / 2 + 3, 43, text="0", fill="#1b1464", font=("Arial", 36, "bold"),
                                  tags="hud")
score_text = canvas.create_text(WIDTH / 2, 40, text="0", fill="white", font=("Arial", 36, "bold"), tags="hud")
@}
@2{

@-11|def place(points):
@-11|    # the points moved from round (0, 0) to where the rocket is
@11|def place(points, angle):
@11|    # the points turned by angle, then moved from round (0, 0) to where the rocket is
@11|    c = math.cos(angle)
@11|    s = math.sin(angle)
    moved = []
    for i in range(0, len(points), 2):
@-11|        moved.append(ROCKET_X + points[i])
@-11|        moved.append(rocket_y + points[i + 1])
@11|        x = points[i]
@11|        y = points[i + 1]
@11|        moved.append(ROCKET_X + x * c - y * s)
@11|        moved.append(rocket_y + x * s + y * c)
    return moved

def draw_rocket():
    for shape in ROCKET:
@-11|        part = canvas.create_polygon(place(shape[0]), fill=shape[1], outline="", tags="rocket")
@11|        part = canvas.create_polygon(place(shape[0], 0), fill=shape[1], outline="", tags="rocket")
        rocket_parts.append(part)
@}
@3{

def update_rocket():
@11|    # nose up when climbing, nose down when falling
@11|    angle = vy * 0.06
@11|    if angle > 0.9:
@11|        angle = 0.9
    # put every shape of the rocket where it now is
    for i in range(len(ROCKET)):
@-11|        canvas.coords(rocket_parts[i], place(ROCKET[i][0]))
@11|        canvas.coords(rocket_parts[i], place(ROCKET[i][0], angle))

def move_rocket():
    global vy, rocket_y
    # gravity: the speed downwards grows a little every frame
    vy = vy + GRAVITY
@4|    if vy > 10:
@4|        vy = 10
    rocket_y = rocket_y + vy
@3-6|    if rocket_y > GROUND - 12:
@3-6|        rocket_y = GROUND - 12
@3-6|        vy = 0
@4|    if rocket_y < 16:
@4|        rocket_y = 16
@4|        vy = 0
    update_rocket()
@}
@4{

def boost(event):
@-8|    global vy
@-8|    vy = BOOST
@8{
    global vy, state
    if state == "ready":
        state = "playing"
        canvas.itemconfig(message, text="")
        canvas.itemconfig(info, text="")
    if state == "playing":
        vy = BOOST
    elif state == "over" and frames - crashed_at > 25:
        reset_game()
@}
@}
@5{

def rock_column(x, top, bottom, tag):
    # a column of rock from top to bottom, with bumpy sides
    points = []
    y = top
    while y < bottom:
        points.append(x + random.randint(-4, 4))
        points.append(y)
        y = y + 20
    points.extend([x, bottom, x + PILLAR_W, bottom])
    y = bottom - 20
    while y > top:
        points.append(x + PILLAR_W + random.randint(-4, 4))
        points.append(y)
        y = y - 20
    points.extend([x + PILLAR_W, top])
    canvas.create_polygon(points, fill="#6b5b7b", outline="#3b2f4a", width=3, tags=("pillar", tag))
    # three craters
    for i in range(3):
        cx = x + random.randint(14, PILLAR_W - 14)
        cy = random.randint(int(top) + 12, int(bottom) - 12)
        canvas.create_oval(cx - 7, cy - 7, cx + 7, cy + 7, fill="#57496a", outline="", tags=("pillar", tag))

def make_pillar():
    global count
    # each pair of columns gets its own tag, so they move together
    count = count + 1
    tag = "p" + str(count)
    gap = random.randint(110, GROUND - 120)
    x = WIDTH + 10
    rock_column(x, 0, gap - GAP / 2, tag)
    rock_column(x, gap + GAP / 2, GROUND + 8, tag)
    pillars.append({"x": x, "gap": gap, "tag": tag, "scored": False})

def move_pillars():
    for pillar in pillars[:]:
        pillar["x"] = pillar["x"] - speed
        canvas.move(pillar["tag"], -speed, 0)
        if pillar["x"] < -PILLAR_W - 10:
            canvas.delete(pillar["tag"])
            pillars.remove(pillar)
    # a new pair whenever the last one is far enough in
    if not pillars or pillars[-1]["x"] < WIDTH - 250:
        make_pillar()
@}
@6{

def overlap(a, b):
    return a[0] < b[2] and a[2] > b[0] and a[1] < b[3] and a[3] > b[1]

def crashed():
    # True if the rocket has hit the ground or a column
    box = (ROCKET_X - 24, rocket_y - 10, ROCKET_X + 24, rocket_y + 10)
    if box[3] > GROUND:
        return True
    for pillar in pillars:
        top_box = (pillar["x"], 0, pillar["x"] + PILLAR_W, pillar["gap"] - GAP / 2)
        bottom_box = (pillar["x"], pillar["gap"] + GAP / 2, pillar["x"] + PILLAR_W, HEIGHT)
        if overlap(box, top_box) or overlap(box, bottom_box):
            return True
    return False

def crash():
@-8|    global state
@8-9|    global state, crashed_at
@9|    global state, crashed_at, best
    state = "over"
@8|    crashed_at = frames
    canvas.itemconfig(message, text="Crashed!")
@-8|    canvas.itemconfig(info, text="Run the program again for another go.")
@8-9|    canvas.itemconfig(info, text="Press Space to play again")
@9{
    if score > best:
        best = score
        save_best(best)
    canvas.itemconfig(info, text=f"Score {score}    Best {best}\\nPress Space to play again")
@}
@10{
    # a burst of smoke and fire
    for i in range(24):
        add_puff(ROCKET_X, rocket_y, random.uniform(-5, 5), random.uniform(-5, 5))
@}
@}
@7{

def show_score():
    canvas.itemconfig(score_text, text=str(score))
    canvas.itemconfig(score_shadow, text=str(score))

def check_score():
@-12|    global score
@12|    global score, speed
    # a point for every pair of columns the rocket gets past
    for pillar in pillars:
        if not pillar["scored"] and pillar["x"] + PILLAR_W < ROCKET_X - 24:
            pillar["scored"] = True
            score = score + 1
            show_score()
@12|            # faster and faster, up to 6 pixels a frame
@12|            speed = min(6, 3 + score * 0.1)
@}
@8{

def hover():
    global rocket_y
    # bob up and down while waiting: sin goes smoothly between -1 and 1
    rocket_y = HEIGHT / 2 + 8 * math.sin(frames / 8)
    update_rocket()

def reset_game():
@-12|    global state, score, vy, rocket_y
@12|    global state, score, vy, rocket_y, speed
    canvas.delete("pillar")
    pillars.clear()
    state = "ready"
    score = 0
    vy = 0
@12|    speed = 3
    rocket_y = HEIGHT / 2
    show_score()
    canvas.itemconfig(message, text="Rocket Hop")
    canvas.itemconfig(info, text="Press Space to fly")
@}
@9{

def load_best():
    # the best score is kept in a file, so it is still there next time
    try:
        with open("rocket_best.txt") as file:
            return int(file.read())
    except (FileNotFoundError, ValueError):
        return 0

def save_best(value):
    with open("rocket_best.txt", "w") as file:
        file.write(str(value))

best = load_best()
@}
@10{

def add_puff(x, y, dx, dy):
    puff = canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill="#fff3b0", outline="")
    puffs.append({"id": puff, "x": x, "y": y, "dx": dx, "dy": dy, "size": 4, "life": 20})

def move_puffs():
    # each puff drifts, grows, and cools from yellow to grey before it goes
    for puff in puffs[:]:
        puff["x"] = puff["x"] + puff["dx"]
        puff["y"] = puff["y"] + puff["dy"]
        puff["size"] = puff["size"] + 0.4
        puff["life"] = puff["life"] - 1
        x, y, r = puff["x"], puff["y"], puff["size"]
        canvas.coords(puff["id"], x - r, y - r, x + r, y + r)
        if puff["life"] == 14:
            canvas.itemconfig(puff["id"], fill="#ffb347")
        elif puff["life"] == 8:
            canvas.itemconfig(puff["id"], fill="#c9c9d6")
        elif puff["life"] == 0:
            canvas.delete(puff["id"])
            puffs.remove(puff)
@}
@12{

def move_sky():
    for star in stars:
        canvas.move(star, -0.3, 0)
        if canvas.coords(star)[2] < 0:
            canvas.move(star, WIDTH + 4, 0)
    canvas.move("planet", -0.15, 0)
    if canvas.coords("planet")[2] < -30:
        canvas.move("planet", WIDTH + 150, 0)
@}
@3{

def game_loop():
@8|    global frames
@8|    frames = frames + 1
@12|    move_sky()
@-6|    move_rocket()
@5-6|    move_pillars()
@8|    if state == "ready":
@8|        hover()
@6-8|    if state == "playing":
@8|    elif state == "playing":
@6{
        move_rocket()
        move_pillars()
@7|        check_score()
@10|        add_puff(ROCKET_X - 36, rocket_y, -speed - 1, random.uniform(-0.6, 0.6))
        if crashed():
            crash()
@}
@10|    move_puffs()
@5|    # keep the rocket and the writing in front of the columns
@5|    canvas.tag_raise("rocket")
@6|    canvas.tag_raise("hud")
    window.after(30, game_loop)
@}
@2{

draw_rocket()
@}
@8|reset_game()
@4|window.bind("<space>", boost)
@3|game_loop()

window.mainloop()'''

RH_STEPS = staged.steps(RH, 12, where="python/rocket-hop")

# ---------------------------------------------------------- Crystal Swap

CS = '''import tkinter as tk
import random

GRID = 8
SIZE = 56
TOP = 72
WIDTH = GRID * SIZE
HEIGHT = TOP + GRID * SIZE
@11|TARGET = 1000

window = tk.Tk()
window.title("Crystal Swap")
window.resizable(False, False)
canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg="#1e1033", highlightthickness=0)
canvas.pack()

# the board: a square for every cell, in two colours like a chessboard
for row in range(GRID):
    for col in range(GRID):
        x = col * SIZE
        y = TOP + row * SIZE
        if (row + col) % 2 == 0:
            colour = "#2e1a4f"
        else:
            colour = "#3a2266"
        canvas.create_rectangle(x, y, x + SIZE, y + SIZE, fill=colour, outline="")
canvas.create_text(14, TOP / 2, text="Crystal Swap", anchor="w", fill="white", font=("Arial", 20, "bold"))
@9|score_text = canvas.create_text(WIDTH - 14, TOP / 2 - 12, text="Score 0", anchor="e", fill="#fde68a",
@9|                                font=("Arial", 14, "bold"))
@11|moves_text = canvas.create_text(WIDTH - 14, TOP / 2 + 12, text="Moves 25", anchor="e", fill="#c4b5fd",
@11|                                font=("Arial", 12, "bold"))
@2{

# each kind of crystal: its colour, its edge colour, and its shape as points round its middle
CRYSTALS = [
    ("#ef4444", "#fecaca", [0, -22, 19, 0, 0, 22, -19, 0]),
    ("#f97316", "#fed7aa", [-11, -19, 11, -19, 22, 0, 11, 19, -11, 19, -22, 0]),
    ("#facc15", "#fef9c3", [0, -23, 6, -8, 22, -7, 9, 3, 14, 19, 0, 10, -14, 19, -9, 3, -22, -7, -6, -8]),
    ("#22c55e", "#bbf7d0", [-18, -18, 18, -18, 18, 18, -18, 18]),
    ("#3b82f6", "#bfdbfe", [0, -21, 11, -18, 18, -11, 21, 0, 18, 11, 11, 18, 0, 21, -11, 18, -18, 11, -21, 0,
                            -18, -11, -11, -18]),
    ("#a855f7", "#e9d5ff", [0, -22, 21, 17, -21, 17]),
]
@}
@3|grid = []
@5|selected = None
@7|matched = set()
@9|score = 0
@10|busy = False
@10|combo = 0
@11|moves = 25
@11|over = False
@12|popups = []
@2{

def draw_crystal(row, col, kind):
    # the middle of the cell
    x = col * SIZE + SIZE / 2
    y = TOP + row * SIZE + SIZE / 2
@7{
    if (row, col) in matched:
        # a crystal in a line of three flashes as a white burst
        canvas.create_polygon(x, y - 24, x + 7, y - 7, x + 24, y, x + 7, y + 7, x, y + 24, x - 7, y + 7, x - 24, y,
                              x - 7, y - 7, fill="white", outline="", tags="pieces")
        return
@}
    colour, edge, shape = CRYSTALS[kind]
    points = []
    for i in range(0, len(shape), 2):
        points.append(x + shape[i])
        points.append(y + shape[i + 1])
    canvas.create_polygon(points, fill=colour, outline=edge, width=2, tags="pieces")
    # a glint of light near the top left
    canvas.create_oval(x - 7, y - 7, x - 1, y - 1, fill="white", outline="", tags="pieces")
@}
@3{

def new_board():
    grid.clear()
    for row in range(GRID):
        grid.append([])
        for col in range(GRID):
            kind = random.randint(0, 5)
@4{
            # pick again while it would make three in a row with the two to its left, or the two above
            while ((col >= 2 and grid[row][col - 1] == kind and grid[row][col - 2] == kind) or
                   (row >= 2 and grid[row - 1][col] == kind and grid[row - 2][col] == kind)):
                kind = random.randint(0, 5)
@}
            grid[row].append(kind)

def draw_board():
    # rub out every crystal, then draw them all again from the grid
    canvas.delete("pieces")
    for row in range(GRID):
        for col in range(GRID):
            draw_crystal(row, col, grid[row][col])
@5{
    # a white frame round the crystal that has been picked
    if selected is not None:
        x = selected[1] * SIZE
        y = TOP + selected[0] * SIZE
        canvas.create_rectangle(x + 3, y + 3, x + SIZE - 3, y + SIZE - 3, outline="white", width=3,
                                tags="pieces")
@}
@12|    # keep the floating points in front
@12|    canvas.tag_raise("popup")
@}
@6{

def swap(r1, c1, r2, c2):
    # Python can swap two things in one line
    grid[r1][c1], grid[r2][c2] = grid[r2][c2], grid[r1][c1]
@}
@7{

def find_matches():
    # every cell in a line of three or more the same, across or down
    found = set()
    for row in range(GRID):
        for col in range(GRID - 2):
            kind = grid[row][col]
            if kind is not None and grid[row][col + 1] == kind and grid[row][col + 2] == kind:
                found.update([(row, col), (row, col + 1), (row, col + 2)])
    for row in range(GRID - 2):
        for col in range(GRID):
            kind = grid[row][col]
            if kind is not None and grid[row + 1][col] == kind and grid[row + 2][col] == kind:
                found.update([(row, col), (row + 1, col), (row + 2, col)])
    return found

def try_swap(r1, c1, r2, c2):
@-9|    global matched
@11|    global moves
    swap(r1, c1, r2, c2)
@7-8|    # light up any lines of three, to check they are found
@7-9|    matched = find_matches()
@8-9|    if not matched:
@9|    if find_matches():
@11|        moves = moves - 1
@11|        show_moves()
@9-10|        clear_and_fall()
@10|        check_board()
@9|    else:
@8|        # no line made: swap them back
@8|        swap(r1, c1, r2, c2)
@}
@9{

def show_score():
@-11|    canvas.itemconfig(score_text, text="Score " + str(score))
@11|    canvas.itemconfig(score_text, text="Score " + str(score) + " of " + str(TARGET))

def drop():
    # in each column, the crystals left fall to the bottom, and new ones fill the top
    for col in range(GRID):
        kept = []
        for row in range(GRID):
            if grid[row][col] is not None:
                kept.append(grid[row][col])
        column = []
        for i in range(GRID - len(kept)):
            column.append(random.randint(0, 5))
        column = column + kept
        for row in range(GRID):
            grid[row][col] = column[row]
@}
@9-10{

def clear_and_fall():
    global score
    # 10 points for every crystal cleared
    found = find_matches()
    score = score + len(found) * 10
    show_score()
    for row, col in found:
        grid[row][col] = None
    drop()
@}
@10{

def check_board():
    global matched, busy, combo, score
    matched = find_matches()
    if matched:
        # each clear in a chain scores more: 10, then 20, then 30 a crystal
        busy = True
        combo = combo + 1
        score = score + len(matched) * 10 * combo
        show_score()
@12{
        row, col = min(matched)
        popup("+" + str(len(matched) * 10 * combo), col * SIZE + SIZE / 2, TOP + row * SIZE + SIZE / 2, 18)
        if combo > 1:
            popup("Chain x" + str(combo) + "!", WIDTH / 2, TOP + GRID * SIZE / 2, 34)
@}
        draw_board()
        window.after(300, clear_and_fall)
    else:
        busy = False
        combo = 0
        draw_board()
@11|        check_end()

def clear_and_fall():
    global matched
    for row, col in matched:
        grid[row][col] = None
    matched = set()
    drop()
    draw_board()
    # then look again: the fall may have made new lines
    window.after(250, check_board)
@}
@11{

def show_moves():
    canvas.itemconfig(moves_text, text="Moves " + str(moves))

def check_end():
    if score >= TARGET:
        end_game("You did it!")
    elif moves == 0:
        end_game("Out of moves")

def end_game(message):
    global over
    over = True
    canvas.create_rectangle(WIDTH / 2 - 180, HEIGHT / 2 - 62, WIDTH / 2 + 180, HEIGHT / 2 + 58, fill="#1e1033",
                            outline="#c4b5fd", width=2, tags="message")
    canvas.create_text(WIDTH / 2, HEIGHT / 2 - 20, text=message, fill="white", font=("Arial", 30, "bold"),
                       tags="message")
    canvas.create_text(WIDTH / 2, HEIGHT / 2 + 26, text="Score " + str(score) + ". Press R to play again.",
                       fill="#c4b5fd", font=("Arial", 13, "bold"), tags="message")

def new_game():
    global score, moves, over, selected, combo
    canvas.delete("message")
    score = 0
    moves = 25
    over = False
    selected = None
    combo = 0
    show_score()
    show_moves()
    new_board()
    draw_board()

def key(event):
    if event.keysym in ("r", "R") and over:
        new_game()
@}
@12{

def popup(text, x, y, size):
    # a dark copy just behind the words makes them easy to read on any colour
    shadow = canvas.create_text(x + 2, y + 2, text=text, fill="#1e1033", font=("Arial", size, "bold"), tags="popup")
    words = canvas.create_text(x, y, text=text, fill="#fde68a", font=("Arial", size, "bold"), tags="popup")
    popups.append({"ids": [shadow, words], "life": 24})

def move_popups():
    # each popup floats up, then disappears
    for p in popups[:]:
        for item in p["ids"]:
            canvas.move(item, 0, -2)
        p["life"] = p["life"] - 1
        if p["life"] == 0:
            for item in p["ids"]:
                canvas.delete(item)
            popups.remove(p)
    window.after(30, move_popups)
@}
@5{

def click(event):
    global selected
@10-11|    if busy:
@10-11|        return
@11|    if busy or over:
@11|        return
    # which cell was clicked: // divides and drops any remainder
    col = event.x // SIZE
    row = (event.y - TOP) // SIZE
    # a click outside the board does nothing
    if row < 0 or row >= GRID or col < 0 or col >= GRID:
        return
@-6|    selected = (row, col)
@6{
    if selected is None:
        selected = (row, col)
    elif selected == (row, col):
        selected = None
    elif abs(selected[0] - row) + abs(selected[1] - col) == 1:
        # next to the first one picked: swap them
        first_row, first_col = selected
        selected = None
@-7|        swap(first_row, first_col, row, col)
@7|        try_swap(first_row, first_col, row, col)
    else:
        selected = (row, col)
@}
    draw_board()
@}
@2-3{

# one of each kind, to see them
for kind in range(6):
    draw_crystal(0, kind, kind)
@}
@3{

@-11|new_board()
@-11|draw_board()
@11|new_game()
@}
@5|canvas.bind("<Button-1>", click)
@11|window.bind("<Key>", key)
@12|move_popups()

window.mainloop()'''

CS_STEPS = staged.steps(CS, 12, where="python/crystal-swap")
RH_FILE = "rocket_hop.py"
# for the pictures: boost whenever the rocket is falling below the middle of the next gap
RH_AUTO = "vy > -2 and rocket_y > ([p['gap'] for p in pillars if p['x'] + 64 > 116] or [210])[0] + 14"
RH_FLY = [("run", 300), ("key", "space"), ("drive", 9000, RH_AUTO, "space")]
RH_FLY5 = [("drive", 7500, RH_AUTO, "space")]

ADV2 = Project(
    8, "rocket-hop", "Rocket Hop",
    "Steer a rocket through gaps in towers of space rock with one key: gravity, a sunset sky blended in code, a "
    "best score saved in a file, smoke trails and a rocket that tilts with trigonometry.",
    "2 to 3 hours",
    ["Blend colours in code from red, green and blue",
     "Make things fall with gravity, and fly with a boost",
     "Build a shape from a list of points, and move it anywhere",
     "Run a game in states: ready, playing and over",
     "Save a best score in a file, with `try` and `except`",
     "Turn a shape with sine and cosine"],
    ["A computer with Thonny or IDLE, or this page's **Run it here** button",
     "A keyboard: Space boosts the rocket",
     "Galaxy Guard, Advanced 1, helps: it explains the game loop, tags and collisions"],
    "In an endless flyer you tap one key to keep your craft in the air while the world scrolls past, and one "
    "touch of an obstacle ends the run. It sounds simple, but making it feel right takes real physics: gravity "
    "that pulls harder the longer you fall, and a boost that kicks you back up.\n\n"
    "You will build Rocket Hop from nothing: a sunset sky blended in code, a rocket made from a list of shapes, "
    "columns of space rock with craters, a score, a best score saved in a file so it is still there tomorrow, "
    "smoke trails, and a rocket that tips its nose up as it climbs and down as it dives.",
    [
        Step("A sunset sky",
             "Save a new file as `rocket_hop.py`. Every colour on a screen is a mix of red, green and blue light, "
             "each from 0 to 255: (255, 126, 95) is a sunset orange. `mix` works out a colour part of the way "
             "between two others: `t` is 0 for the first colour, 1 for the second and 0.5 for halfway.\n\n"
             "Tk wants colours written like `#ff7e5f`: each number as two **hexadecimal** digits. The f-string "
             "`f\"#{red:02x}{green:02x}{blue:02x}\"` does exactly that, because `02x` means two hex digits.\n\n"
             "The sky is 42 bands, 10 pixels tall, each a little further from deep blue to orange. The ground is "
             "a polygon: `points` starts with the bottom left corner, the loop adds a bump every 40 pixels, each a "
             "random few pixels up or down, and then comes the bottom right corner.",
             code=RH_STEPS[0], caption="The sky blends from deep blue to sunset orange, over a bumpy ground."),
        Step("A rocket from a list of shapes",
             "`ROCKET` is a list of the rocket's five shapes: the body, two fins, a window and the flame. Each "
             "one is a pair: a list of points and a colour. The points are written round (0, 0), the middle of "
             "the rocket, so the same list can put the rocket anywhere.\n\n"
             "`place` adds the rocket's position to every point. In the list, x and y take turns, so the loop "
             "counts up in twos with `range(0, len(points), 2)`: `points[i]` is an x and `points[i + 1]` the y "
             "after it. `draw_rocket` makes each shape, tags it, and keeps its id in `rocket_parts`.",
             code=RH_STEPS[1], caption="The rocket, built from five shapes."),
        Step("Gravity",
             "`vy` is the rocket's speed down the screen, its **velocity**. Every frame, gravity adds 0.45 to "
             "`vy`, and the rocket moves down by `vy`, so it falls faster and faster, as things really do. For now, "
             "the ground just stops it.\n\n"
             "`update_rocket` puts the rocket where it now is: for each shape, `canvas.coords` gives it a new set "
             "of points from `place`. The game loop does it all 33 times a second, as in Galaxy Guard.",
             code=RH_STEPS[2], actions=[("run", 450)],
             caption="Gravity pulls the rocket down, faster and faster, to the ground."),
        Step("Boost!",
             "Pressing Space sets `vy` to `BOOST`, minus 7.5: a fast speed **up** the screen, because y grows "
             "downwards. Gravity then slows the rocket, stops it and pulls it back down, in a smooth curve. "
             "`window.bind(\"<space>\", boost)` calls `boost` every time Space is pressed.\n\n"
             "Two limits keep things under control: `vy` never goes past 10, so a long fall does not get silly, "
             "and the rocket cannot fly off the top of the window.",
             code=RH_STEPS[3], actions=[("run", 700), ("key", "space"), ("run", 300)],
             caption="Click the window, then press Space: up goes the rocket, and back down."),
        Step("Columns of space rock",
             "`rock_column` builds a polygon down the left side of a column and back up the right, with a point "
             "every 20 pixels, each nudged a few pixels at random so the sides look rough. `extend` adds several "
             "items to the end of a list at once. Three craters finish it off.\n\n"
             "`make_pillar` makes a pair: a column from the top and one from the ground, with a gap of 150 pixels "
             "between them at a random height. Both share a tag, such as `p7`, so they move together. "
             "`move_pillars` slides every pair left by `speed`, deletes pairs that have gone off the left side, "
             "and makes a new pair once the last one, `pillars[-1]`, is 250 pixels in, so the gaps between them "
             "stay even.\n\n"
             "New shapes are drawn on top of old ones, so each frame `tag_raise` brings the rocket back to the "
             "front.",
             code=RH_STEPS[4], actions=RH_FLY5,
             caption="Columns of rock slide in from the right, each pair with its gap at a different height."),
        Step("Crash!",
             "`state` says what the game is doing: \"playing\" or \"over\". `crashed` checks the rocket's box "
             "against the ground, and against the top and bottom column of every pair, with the same `overlap` "
             "as Galaxy Guard, and gives back `True` or `False`. The rocket's box is a little smaller than its "
             "picture, which feels fairer when you skim past a rock.\n\n"
             "When it crashes, the game loop stops moving things and the message says Crashed! The messages are "
             "tagged `hud`, short for heads up display, and raised to the front with the rocket.",
             code=RH_STEPS[5], actions=[("run", 1500)],
             caption="Touch the ground or a column, and it is all over."),
        Step("Keep score",
             "A pair scores a point once its right edge has passed the back of the rocket. `\"scored\"` in each "
             "pair's dictionary makes sure a pair is only counted once.\n\n"
             "The score is written twice: a dark copy 3 pixels down and to the right, then the white one on top. "
             "That makes a drop shadow, so the score stands out against the sky and the rocks.",
             code=RH_STEPS[6], actions=RH_FLY5,
             caption="Fly through the gaps: one point for every pair."),
        Step("Ready, fly, crash, again",
             "Now the game has three **states**: \"ready\" while it waits for Space, \"playing\" and \"over\". "
             "`boost` does a different job in each one: it starts the game, gives a boost, or, after a crash, "
             "calls `reset_game`, which clears the columns and sets everything back. `crashed_at` remembers the "
             "frame of the crash, so a frantic Space does not start a new game straight away.\n\n"
             "While it waits, the rocket bobs. `math.sin` goes smoothly up and down between minus 1 and 1 as "
             "`frames` counts up, and multiplying by 8 makes the bob 8 pixels each way.",
             code=RH_STEPS[7], actions=[("run", 500)],
             caption="Rocket Hop waits, bobbing gently, until you press Space."),
        Step("A best score that lasts",
             "Variables vanish when a program closes, but a **file** stays on the computer. "
             "`open(\"rocket_best.txt\", \"w\")` opens the file for writing, and `file.write` puts the score in it. "
             "`with` closes the file again afterwards, even if something goes wrong. Reading is the same, without "
             "the \"w\".\n\n"
             "The very first time there is no file yet, and opening it would stop the program with an error, a "
             "*FileNotFoundError*. `try` and `except` catch that error, and a file with something odd in it, and "
             "use 0 instead. Close the game, run it again, and your best score is still there.",
             code=RH_STEPS[8], actions=[("run", 300), ("key", "space"), ("drive", 6000, RH_AUTO, "space"),
                                        ("run", 2500)],
             caption="The best score is saved in a file, so it is still there next time.",
             tip="The file is saved in the same folder as `rocket_hop.py`. Open it in Notepad to see your best "
                 "score written inside."),
        Step("Smoke and fire",
             "Every frame a puff of smoke leaves the engine. Each puff is a dictionary like Galaxy Guard's "
             "sparks, but it also grows, and changes colour as it cools: pale yellow, then orange, then grey, "
             "then gone. A crash makes a burst of 24 puffs flying every way.\n\n"
             "`x, y, r = puff[\"x\"], puff[\"y\"], puff[\"size\"]` sets three variables in one line, which keeps "
             "the `coords` line short.",
             code=RH_STEPS[9], actions=RH_FLY,
             caption="A trail of smoke streams from the engine."),
        Step("Tilt with trigonometry",
             "Real rockets point where they are going. The angle comes from `vy`: climbing tips the nose up and "
             "falling tips it down, up to 0.9, about 50 degrees. Python measures angles in **radians**: a whole "
             "turn is about 6.28, two times pi.\n\n"
             "To turn a point (x, y) round the middle, the new x is `x * cos - y * sin` and the new y is "
             "`x * sin + y * cos`, using the cosine and sine of the angle. Every game and graphics program turns "
             "shapes with this rule. `place` now does it to every point, before moving it to the rocket.",
             code=RH_STEPS[10], actions=RH_FLY,
             caption="The rocket tips its nose up as it climbs, and down as it dives."),
        Step("Faster, and far away planets",
             "Each point now adds a tenth of a pixel a frame to `speed`, up to 6, so the game gets harder as you "
             "do better. `min` gives the smaller of two numbers.\n\n"
             "Far behind, 40 tiny stars and a ringed planet drift left much more slowly than the columns, so "
             "they seem a long way off. This is **parallax**, as in Galaxy Guard's stars. The planet is two "
             "ovals with the same tag: a pink one, and a yellow outline across it for the ring. Now try to beat "
             "your best!",
             code=RH_STEPS[11], actions=RH_FLY,
             caption="The finished Rocket Hop."),
    ],
    ["The sky blends smoothly from deep blue at the top to orange at the bottom.",
     "The rocket bobs until Space is pressed.",
     "Each press of Space boosts the rocket up, and it falls back down in a curve.",
     "Columns of rock slide in, with gaps at different heights.",
     "Each pair of columns passed scores a point.",
     "Touching a column or the ground crashes, with a burst of smoke, and shows the score and the best.",
     "The best score is still there after closing the program and running it again.",
     "The rocket tips up as it climbs and down as it falls."],
    [Challenge("Coins in the gaps",
               "Put a gold coin in the middle of each gap, worth 5 points.",
               hint="In `make_pillar`, draw a gold circle in the middle of the gap with the pair's tag, so it "
                    "scrolls with the columns, and keep its id in the pair's dictionary. In `check_score`, if "
                    "the rocket's box overlaps the coin, delete it and add 5."),
     Challenge("Medals",
               "At the end of a run, award a bronze, silver or gold medal for 10, 20 or 40 points.",
               hint="In `crash`, use `if`, `elif` and `else` on the score to choose a colour, then draw a circle "
                    "with a ribbon above it next to the message, tagged `hud`. Delete it in `reset_game`."),
     Challenge("Moving gaps",
               "After 15 points, make the gaps drift slowly up and down.",
               hint="Give each pair a `\"dy\"` of 1 or minus 1. In `move_pillars`, also move its tag by `dy` and "
                    "add `dy` to its `\"gap\"`, and turn it round when the gap gets near the top or the ground. "
                    "`crashed` already uses `\"gap\"`, so the crashes still work.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 4: the sky, the rocket, gravity and the boost. Steps 1 and 2 hold the session's new ideas, colours as numbers and shapes as lists of points, so slow down there.
2. Session 2, steps 5 to 8: columns, crashes, the score and the game's three states. Draw the three states as boxes on the board with arrows between them, labelled with what moves the game from one to the next.
3. Session 3, steps 9 to 12: the saved best score, smoke, tilting and the moving sky.

## Mistakes to look out for

1. In step 3 the rocket falls out of the window: `GRAVITY` is added to `rocket_y` instead of `vy`, or `update_rocket()` is missing.
2. A boost that pushes the rocket down: `BOOST` must be negative, because y grows down the screen.
3. *FileNotFoundError* in step 9: the `try` is missing, or the error's name is misspelt.
4. The rocket flies apart in step 11: `x * c - y * s` and `x * s + y * c` mixed up.
5. Columns cover the rocket: the `tag_raise` lines are missing from the game loop.

## Going further

Rocket Hop is built from the same parts as Galaxy Guard, which is the point: once students know the game loop, tags, lists of dictionaries and `overlap`, they can build almost any 2D game. Step 11 is real trigonometry, which students meet properly in Year 10 or 11; turning a rocket with it gives the maths a reason. On the page, **Run it here** keeps the best score only until the page is closed, because the browser has no folder to save it in.
""",
    words=[("velocity", "Speed in a direction: here `vy`, the speed down the screen."),
           ("gravity", "A pull that adds a little to the speed downwards every frame."),
           ("state", "What the game is doing at the moment: ready, playing or over."),
           ("hexadecimal", "Counting in sixteens, with the digits 0 to 9 and a to f. `ff` is 255."),
           ("file", "Data saved on the computer, which is still there after the program closes."),
           ("radian", "Python's unit for angles: a whole turn is about 6.28 radians.")],
    file=RH_FILE, icon="i-gauge")

CS_FILE = "crystal_swap.py"


def _lines(grid):
    """The cells in lines of three, worked out here for the pictures, so the
    picture helper does not rely on the program having find_matches yet."""
    found = set()
    for r in range(8):
        for c in range(8):
            k = grid[r][c]
            if k is None:
                continue
            if c < 6 and grid[r][c + 1] == k and grid[r][c + 2] == k:
                found |= {(r, c), (r, c + 1), (r, c + 2)}
            if r < 6 and grid[r + 1][c] == k and grid[r + 2][c] == k:
                found |= {(r, c), (r + 1, c), (r + 2, c)}
    return found


def cs_move(g):
    """For the pictures: the swap that clears the most crystals, as two
    clicks, or None when the game is over or busy, or no swap works."""
    if g.get("over") or g.get("busy"):
        return None
    grid, best = g["grid"], None
    for r in range(8):
        for c in range(8):
            for r2, c2 in ((r, c + 1), (r + 1, c)):
                if r2 > 7 or c2 > 7:
                    continue
                grid[r][c], grid[r2][c2] = grid[r2][c2], grid[r][c]
                n = len(_lines(grid))
                grid[r][c], grid[r2][c2] = grid[r2][c2], grid[r][c]
                if n and (best is None or n > best[0]):
                    best = (n, r, c, r2, c2)
    if best is None:
        return None
    n, r, c, r2, c2 = best
    return [("click", c * 56 + 28, 72 + r * 56 + 28), ("click", c2 * 56 + 28, 72 + r2 * 56 + 28)]


ADV3 = Project(
    9, "crystal-swap", "Crystal Swap",
    "Swap crystals to line up three or more: a match three puzzle with the board in a list of lists, mouse "
    "clicks, falling crystals, chain reactions, moves and a target.",
    "2 to 3 hours",
    ["Keep a whole board in a list of lists",
     "Turn a mouse click into a row and a column",
     "Find every line of three with loops inside loops, and a set",
     "Make crystals fall and refill, a column at a time",
     "Run chain reactions one stage at a time with `after()`",
     "Make a puzzle fair: no lines at the start, and only swaps that match"],
    ["A computer with Thonny or IDLE, or this page's **Run it here** button",
     "A mouse or trackpad: you play by clicking",
     "Day 6, Quiz Master, for lists of lists"],
    "Match three puzzles are some of the most played games in the world. Swap two neighbouring gems, and any "
    "line of three or more the same vanishes, the gems above fall into the gap, and new ones drop in from the "
    "top. Sometimes the falling gems make new lines by themselves, and a chain reaction rattles down the "
    "board.\n\n"
    "Under the colours, a game like this is a grid of numbers and a few clever loops. You will keep the board "
    "in a list of lists, turn mouse clicks into rows and columns, search the grid for lines, make crystals fall "
    "and run chain reactions, then add moves, a target and floating points.",
    [
        Step("The board",
             "Save a new file as `crystal_swap.py`. The board is 8 rows of 8 cells, each 56 pixels square, under "
             "a bar 72 pixels tall for the title and the score.\n\n"
             "A loop inside a loop visits every cell: the outer loop counts the rows, and for each row the inner "
             "loop counts the columns, 64 cells in all. `(row + col) % 2` is 0 and 1 in turn, which colours the "
             "cells like a chessboard. The title has `anchor=\"w\"`, west, so it starts at its left end.",
             code=CS_STEPS[0], caption="An 8 by 8 board, chequered like a chessboard."),
        Step("Six kinds of crystal",
             "`CRYSTALS` is a list of six **tuples**, fixed groups of values in round brackets: a colour, a "
             "lighter edge colour, and a shape as a list of points round the crystal's middle. Each kind has its "
             "own shape as well as its own colour, so the game works for players who cannot tell red from "
             "green.\n\n"
             "`colour, edge, shape = CRYSTALS[kind]` unpacks a tuple into three variables in one go. "
             "`draw_crystal` works out the middle of a cell from its row and column, moves the shape there, and "
             "adds a white glint. For now, one of each kind sits along the top row.",
             code=CS_STEPS[1], caption="The six crystals: each kind has its own colour and its own shape."),
        Step("A board full of crystals",
             "The game keeps the board as numbers, not pictures. `grid` is a list of 8 lists, one for each row, "
             "and each of those holds 8 numbers from 0 to 5, one for each crystal. `grid[2][5]` is row 2, "
             "column 5, counting from 0.\n\n"
             "`new_board` fills the grid with random numbers. `draw_board` deletes every shape tagged `pieces` and "
             "draws them all again from the grid. Keeping the data apart from the drawing like this means the "
             "game never has to look at the screen: it just reads the grid.",
             code=CS_STEPS[2], caption="A random board, different every time you run it."),
        Step("No free lines",
             "A random board can start with lines of three already made, which would be free points. So while a "
             "new crystal would make a line with the two to its left, or the two above it, the `while` loop picks "
             "again. Only the left and above need checking: the board fills from the top left, so the cells to "
             "the right and below are still empty.",
             code=CS_STEPS[3], caption="Every board now starts with no lines of three."),
        Step("Click to pick a crystal",
             "`canvas.bind(\"<Button-1>\", click)` calls `click` whenever the board is clicked, and `event.x` "
             "and `event.y` say where. Dividing by the size of a cell turns a position into a cell: `//` divides "
             "and throws away the remainder, so x = 130 is column `130 // 56`, which is 2. The rows start 72 "
             "pixels down, so `TOP` is taken off first.\n\n"
             "`selected` keeps the (row, column) of the crystal picked, as a tuple, and `draw_board` puts a white "
             "frame round it.",
             code=CS_STEPS[4], actions=[("click", 6 * 56 + 28, 72 + 28)],
             caption="Click a crystal, and a white frame shows it is picked."),
        Step("Swap neighbours",
             "The second click decides what happens. Clicking the same crystal lets it go. Clicking a "
             "neighbour, one row or one column away, swaps the two. Anything else picks the new crystal "
             "instead.\n\n"
             "Two cells are neighbours when the differences between their rows and their columns add up to "
             "exactly 1. `abs` gives a number without its minus sign. `a, b = b, a` swaps two things in one line, "
             "and `swap` uses it to swap two cells of the grid.",
             code=CS_STEPS[5], actions=[("play", 1, cs_move, 0)],
             caption="Pick a crystal, then a neighbour, and the two swap places."),
        Step("Find the lines",
             "`find_matches` looks along every row for three the same side by side, then down every column. It "
             "checks every group of three, so a line of four or five is found as threes that overlap. The loops "
             "stop two cells before the edge, `range(GRID - 2)`, so that `col + 2` is still on the board.\n\n"
             "The cells found go in a **set**: like a list, but each item can only be in it once, so a cell in two "
             "overlapping threes is only counted once. For now, the crystals in every line light up as white "
             "bursts after a swap, so you can see the search works.",
             code=CS_STEPS[6], actions=[("play", 1, cs_move, 0)],
             caption="Swap to make a line, and the crystals in it light up."),
        Step("Only swaps that match",
             "In a match three game, a swap has to make a line. `try_swap` swaps, looks for lines, and if there "
             "are none, swaps straight back, so nothing changes. An empty set counts as `False`, so "
             "`if not matched` means that no lines were found.",
             code=CS_STEPS[7], actions=[("play", 1, cs_move, 0)],
             caption="A swap that makes no line swaps straight back. This one made a line."),
        Step("Clear, fall and fill",
             "Clearing sets each cell in a line to `None`, Python's value for nothing: an empty cell. `drop` then "
             "takes one column at a time. It collects the crystals left in it, from the top down, makes enough new "
             "random crystals to fill the column again, and puts the new ones at the top and the old ones below "
             "them. That is exactly what falling looks like.\n\n"
             "Each crystal cleared scores 10 points.",
             code=CS_STEPS[8], actions=[("play", 4, cs_move, 0)],
             caption="Lines clear, the crystals above fall, and new ones fill the top."),
        Step("Chain reactions",
             "Crystals that fall can make new lines on their own. `check_board` looks for lines: if there are "
             "any, they flash, and 300 milliseconds later `clear_and_fall` clears them and lets the crystals "
             "fall. 250 milliseconds after that, `check_board` looks again, and so on until the board is still. "
             "Using `after` between the stages means you see each one happen.\n\n"
             "Each clear in a chain scores more: 10 a crystal, then 20, then 30. `busy` is `True` while the board "
             "is moving, and `click` ignores clicks until it is still.",
             code=CS_STEPS[9], actions=[("play", 5, cs_move, 2000), ("play", 1, cs_move, 120)],
             caption="A line flashes, then clears, and the board looks again for new lines."),
        Step("Moves and a target",
             "You have 25 moves to reach 1000 points, and only a swap that makes a line uses one. When the board "
             "is still, `check_end` looks for a win or for no moves left, and `end_game` shows a panel and sets "
             "`over`, which stops the clicks. Pressing R calls `new_game`, which sets everything back, makes a new "
             "board and draws it. The program now starts with `new_game()` too.",
             code=CS_STEPS[10], actions=[("play", 25, cs_move, 2500)],
             caption="25 moves to reach 1000 points. Can you do it?"),
        Step("Floating points",
             "When crystals clear, their points float up from the line, and a chain shows Chain x2! in the middle "
             "of the board. Each popup is two texts, a dark one just behind a yellow one, so the words can be read "
             "on any colour. `move_popups` runs on its own timer, moving each popup up and deleting it after 24 "
             "frames, and `draw_board` keeps the popups in front with `tag_raise`.",
             code=CS_STEPS[11], actions=[("play", 3, cs_move, 2000), ("play", 1, cs_move, 150)],
             caption="The finished Crystal Swap, with points floating up from every line."),
    ],
    ["The board starts full, with no lines of three.",
     "Clicking a crystal puts a white frame round it, and clicking it again lets it go.",
     "Swapping two neighbours to make a line clears it, and the crystals above fall into the gap.",
     "A swap that makes no line swaps straight back, and does not use a move.",
     "Lines made by falling crystals clear by themselves, for more points.",
     "Reaching 1000 points, or running out of moves, ends the game, and R starts a new one."],
    [Challenge("Big line bonus",
               "Give a bonus of 50 points for clearing four or more crystals at once.",
               hint="In `check_board`, if `len(matched)` is 4 or more, add 50 to the score and show a Bonus! "
                    "popup. An L or T shape of crystals counts too, which seems fair."),
     Challenge("A hint key",
               "Press H to make one possible swap flash.",
               hint="Try every pair of neighbours: swap them, call `find_matches`, and swap them back. The first "
                    "pair that makes a line is a hint: draw a yellow frame round both, tagged `pieces`, so the "
                    "next `draw_board` removes it."),
     Challenge("Stuck? Shuffle",
               "Very rarely, no swap can make a line. Spot this, and shuffle the board.",
               hint="Use the search from the hint key. If no pair works, put all 64 crystals in one list, "
                    "`random.shuffle` it, and put them back into the grid row by row. A shuffle can make lines "
                    "straight away, so call `check_board` afterwards.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 4: the board, the crystals and the grid. The list of lists is the key idea: draw the grid on the board as a table of numbers, and ask students to find `grid[2][5]`.
2. Session 2, steps 5 to 8: clicks, swaps and finding lines. Act out `find_matches`, with a student walking along a row of the table checking groups of three.
3. Session 3, steps 9 to 12: falling, chains, moves and popups. Act out `drop` with a column of playing cards.

## Mistakes to look out for

1. Rows and columns the wrong way round. `grid[row][col]` puts the row first, but a position on the screen puts x, the column, first. Most bugs in this project are this one.
2. *IndexError* in `find_matches`: the loops must stop two cells before the edge, with `range(GRID - 2)`.
3. A click picks the wrong cell: `TOP` has not been taken off `event.y`.
4. Crystals never fall: `drop` puts the new crystals after the old ones instead of before.
5. Clicking during a chain breaks the board: the `busy` check at the top of `click` is missing.

## Going further

Nothing in the game is ever read from the screen: the grid is the game, and the drawing only shows it. Keeping the data (the model) apart from the drawing (the view) is how almost every real app is built. A keen student can prove it by writing a function that prints the grid as numbers in the shell, and watching it change as they play.
""",
    words=[("list of lists", "A list whose items are lists: here, 8 rows of 8 numbers."),
           ("tuple", "A fixed group of values in round brackets, such as `(row, col)`."),
           ("set", "A collection in which each item can only appear once."),
           ("None", "Python's value for nothing: here, an empty cell."),
           ("chain reaction", "New lines made by falling crystals, which clear on their own.")],
    file=CS_FILE, icon="i-swap")

ADVANCED = [ADV1, ADV2, ADV3]
