"""Coding Club, micro:bit track: the three advanced projects, bigger games
for the micro:bit, built over two or three sessions. Each program is
written once, with tags saying at which step each line arrives (see
staged)."""
from . import Step, Challenge, Project, Board, staged

# ------------------------------------------------------------ Pixel Snake

SN = '''from microbit import *
import random
@9|import music
@4{

# the ways the snake can go, as steps across and down: right, down, left and up
MOVES = [(1, 0), (0, 1), (-1, 0), (0, -1)]
@}

# the snake is a list of cells, each an (x, y) pair, with its head first
snake = [(2, 2), (1, 2), (0, 2)]
@4|direction = 0
@6|score = 0
@8|delay = 500
@10|glow = True
@11|best = 0
@5{

def new_food():
    # pick random cells until one is not part of the snake
    while True:
        cell = (random.randint(0, 4), random.randint(0, 4))
        if cell not in snake:
            return cell

food = new_food()
@}
@-2{

for cell in snake:
    display.set_pixel(cell[0], cell[1], 5)
@}
@2{

def draw():
    display.clear()
    for cell in snake:
        display.set_pixel(cell[0], cell[1], 3)
@5{
@-10|    display.set_pixel(food[0], food[1], 6)
@10{
    # the food glows brighter and dimmer, so it stands out from the snake
    if glow:
        display.set_pixel(food[0], food[1], 9)
    else:
        display.set_pixel(food[0], food[1], 2)
@}
@}
    # the head is the brightest
    head = snake[0]
    display.set_pixel(head[0], head[1], 9)
@}
@7{

def end_game(picture):
    global snake, direction, food, score
@8|    global delay
@11|    global best
    display.show(picture)
    sleep(1000)
@-11|    display.scroll("Score " + str(score))
@11{
    best = max(best, score)
    display.scroll("Score " + str(score) + " Best " + str(best))
@}
    # back to the start for the next game
    snake = [(2, 2), (1, 2), (0, 2)]
    direction = 0
    score = 0
@8|    delay = 500
    food = new_food()
    # forget any buttons pressed while the score was showing
    button_a.was_pressed()
    button_b.was_pressed()
@}
@2{

draw()
@}
@3{

while True:
@4{
    # A turns left and B turns right: one step round the list of ways, wrapping round with % 4
    if button_a.was_pressed():
        direction = (direction + 3) % 4
    if button_b.was_pressed():
        direction = (direction + 1) % 4
@}
    head = snake[0]
@-4|    # one cell to the right, wrapping round to the left edge with % 5
@-4|    new_head = ((head[0] + 1) % 5, head[1])
@4{
    step = MOVES[direction]
    # one cell that way, wrapping round the edges with % 5
    new_head = ((head[0] + step[0]) % 5, (head[1] + step[1]) % 5)
@}
@7{
    # crashed into its own body? The tail moves out of the way, so it does not count
    if new_head in snake[:-1]:
@9|        music.play(music.WAWAWAWAA, wait=False)
        end_game(Image.SKULL)
        continue
@}
    snake.insert(0, new_head)
@-6|    # the tail moves on, so the snake stays the same length
@-6|    snake.pop()
@6{
    if new_head == food:
        score = score + 1
@8|        delay = max(150, delay - 30)
@9|        music.play(["C6:1", "G6:1"], wait=False)
@7{
        if len(snake) == 25:
            # the snake fills the whole board: you win!
@9|            music.play(music.POWER_UP, wait=False)
            end_game(Image.HAPPY)
            continue
@}
        food = new_food()
    else:
        # not eating: the tail moves on, so the snake stays the same length
        snake.pop()
@}
@10|    glow = not glow
    draw()
@-8|    sleep(500)
@8|    sleep(delay)
@}'''

SN_STEPS = staged.steps(SN, 11, where="microbit/pixel-snake")

# --------------------------------------------------------- Sky Stacker

SK = '''from microbit import *
@9|import music

@3|# the lights placed in each row of the screen, top row first
@3|rows = [[], [], [], [], []]
# the moving block: where its left end is, how wide it is and which row it is on
x = 0
width = 3
level = 4
@2|# which way it is moving: 1 to the right, -1 to the left
@2|step = 1
@3|score = 0
@7|delay = 300
@10|best = 0

def draw():
    display.clear()
@3{
    # the lights already placed, dimmer
    for r in range(5):
        for c in rows[r]:
            display.set_pixel(c, r, 4)
@}
    # the moving block: every column from x up to, but not including, x + width
    for c in range(x, x + width):
        display.set_pixel(c, level, 9)
@5{

def game_over():
    global rows, x, width, step, level, score
@7|    global delay
@10|    global best
@9|    music.play(music.WAWAWAWAA, wait=False)
    display.show(Image.SAD)
    sleep(1000)
@-10|    display.scroll("Score " + str(score))
@10{
    best = max(best, score)
    display.scroll("Score " + str(score) + " Best " + str(best))
@}
    # everything back to the start
    rows = [[], [], [], [], []]
    x = 0
    width = 3
    step = 1
    level = 4
    score = 0
@7|    delay = 300
    button_a.was_pressed()
@}

@-2|draw()
@2{
while True:
    draw()
@-7|    sleep(300)
@7|    sleep(delay)
@-3|    x = x + step
@-3|    # gone past an edge? Turn round, and step back onto the board
@-3|    if x + width > 5 or x < 0:
@-3|        step = -step
@-3|        x = x + 2 * step
@3{
    if button_a.was_pressed():
@-4|        # drop the block where it is
@-4|        rows[level] = list(range(x, x + width))
@4{
        # keep the lights that have a light under them (on the bottom row, all of them)
        kept = []
        for c in range(x, x + width):
            if level == 4 or c in rows[level + 1]:
                kept.append(c)
@8{
        # the lights with nothing under them fall off, down the screen
        fallen = []
        for c in range(x, x + width):
            if c not in kept:
                fallen.append(c)
        for y in range(level, 5):
            draw()
            for c in fallen:
                # draw() lit the whole block, so switch this light off there, and light it dimmer in row y
                display.set_pixel(c, level, 0)
                display.set_pixel(c, y, 2)
            sleep(60)
@}
@9{
        if len(kept) == width:
            # a perfect drop: nothing fell off
            music.play(["C6:1", "E6:1", "G6:1"], wait=False)
        else:
            music.play(["C5:2"], wait=False)
@}
        rows[level] = kept
        width = len(kept)
@}
@5{
        if width == 0:
            game_over()
            continue
@}
        score = score + 1
@-6|        if level > 0:
@-6|            level = level - 1
@6{
        if level > 0:
            level = level - 1
        else:
            # at the top: every row moves down one, to make room above
            rows.pop()
            rows.insert(0, [])
@}
@7|        # each row a little faster, but never faster than 100 milliseconds a step
@7|        delay = max(100, delay - 15)
        x = 0
        step = 1
    else:
        x = x + step
        # gone past an edge? Turn round, and step back onto the board
        if x + width > 5 or x < 0:
            step = -step
            x = x + 2 * step
@}
@}'''

SK_STEPS = staged.steps(SK, 10, where="microbit/sky-stacker")

# ---------------------------------------------------------- Radio Duel

RD = '''from microbit import *
import radio
@8|import random
@9|import music

radio.on()
# both players use the same group, from 0 to 255; choose your own, so other pairs do not join in
radio.config(group=7)
@2{

# rock, paper and scissors, as pictures
PICTURES = {
    "R": Image("00000:09990:99999:99999:09990"),
    "P": Image("99990:90009:90009:90009:99999"),
    "S": Image("99009:99090:00900:99090:99009"),
}
CHOICES = ["R", "P", "S"]
pick = 0
@}
@5{
# what each choice beats: rock blunts scissors, paper wraps rock, scissors cut paper
BEATS = {"R": "S", "P": "R", "S": "P"}
@}
@3|mine = None
@4|theirs = None
@7|wins = 0
@7|losses = 0
@10{
# the lights round the edge, in order, for a light that runs round while you wait
EDGE = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (4, 1), (4, 2), (4, 3),
        (4, 4), (3, 4), (2, 4), (1, 4), (0, 4), (0, 3), (0, 2), (0, 1)]
spin = 0
@}
@3{

def lock_in(choice):
    # my choice is made: send it to the other micro:bit
    global mine
    mine = choice
    radio.send(mine)
    display.show(PICTURES[mine])
@}
@6{

def play_round():
    global mine, theirs
@7|    global wins, losses
    # my choice, then theirs, then the result
    display.show(PICTURES[mine])
    sleep(700)
    display.show(PICTURES[theirs])
    sleep(700)
    if mine == theirs:
@9|        music.play(["C5:2", "C5:2"], wait=False)
        display.show(Image.ASLEEP)
    elif BEATS[mine] == theirs:
@7|        wins = wins + 1
@9|        music.play(music.POWER_UP, wait=False)
        display.show(Image.HAPPY)
    else:
@7|        losses = losses + 1
@9|        music.play(music.POWER_DOWN, wait=False)
        display.show(Image.SAD)
    sleep(1000)
@7{
    display.scroll(str(wins) + ":" + str(losses))
    # the first to three wins the match
    if wins == 3 or losses == 3:
        if wins == 3:
            display.scroll("Champion!")
        else:
            display.scroll("Next time!")
        wins = 0
        losses = 0
@}
    mine = None
    theirs = None
@-8|    # forget any buttons pressed while the round was showing
@8|    # forget any buttons pressed, or shakes, while the round was showing
    button_a.was_pressed()
    button_b.was_pressed()
@8|    accelerometer.was_gesture("shake")
@}

while True:
@-2{
    # A sends a message; any message that arrives scrolls across
    if button_a.was_pressed():
        radio.send("hi")
    message = radio.receive()
    if message:
        display.scroll(message)
@}
@2{
@-3|    # A shows the next choice: + 1, wrapping round to the first with % 3
@-3|    if button_a.was_pressed():
@-3|        pick = (pick + 1) % 3
@-3|    display.show(PICTURES[CHOICES[pick]])
@3{
    if mine is None:
        # A shows the next choice, wrapping round with % 3, and B locks it in
        if button_a.was_pressed():
            pick = (pick + 1) % 3
        display.show(PICTURES[CHOICES[pick]])
        if button_b.was_pressed():
            lock_in(CHOICES[pick])
@8{
        elif accelerometer.was_gesture("shake"):
            # a shake picks for you, at random
            lock_in(random.choice(CHOICES))
@}
@}
@4{
    # the other player's choice, when it arrives
    message = radio.receive()
    if message in CHOICES:
        theirs = message
@}
@4-5{
    if mine is not None and theirs is not None:
        # for now, just show both choices: v for versus
        display.scroll(mine + " v " + theirs)
        mine = None
        theirs = None
@}
@5-6{
    if mine is not None and theirs is not None:
        if mine == theirs:
            display.scroll("Draw")
        elif BEATS[mine] == theirs:
            display.scroll("Win")
        else:
            display.scroll("Lose")
        mine = None
        theirs = None
@}
@6{
    if mine is not None and theirs is not None:
        play_round()
@10{
    elif mine is not None:
        # waiting for the other player: a light runs round the edge
        display.clear()
        display.set_pixel(2, 2, 5)
        cell = EDGE[spin % len(EDGE)]
        display.set_pixel(cell[0], cell[1], 9)
        spin = spin + 1
@}
@}
@}
    sleep(50)'''

RD_STEPS = staged.steps(RD, 10, where="microbit/radio-duel")

# the presses that steer the snake into two pieces of food, then round into itself
SN_CRASH = {"a": [2260], "b": [3264, 3766, 4268]}
# the same, once the snake speeds up with every piece of food (step 8 on)
SN_FAST = {"a": [2260], "b": [3219, 3676, 4118]}

ADV1 = Project(
    7, "pixel-snake", "Pixel Snake",
    "Steer a snake round the 25 lights with A and B: eat the food, grow longer and faster, and never bite "
    "yourself.",
    "2 to 3 hours",
    ["Keep the snake in a list of (x, y) pairs, head first",
     "Turn with A and B, using a list of moves and `%`",
     "Wrap round the edges of the screen",
     "Grow by adding a new head, and only sometimes losing the tail",
     "Change the game from inside functions with `global`",
     "Add speed, sound, glowing food and a best score"],
    ["A computer with Chrome or Edge",
     "A micro:bit and a USB data cable, or the simulator. A micro:bit V2 plays the sounds through its speaker",
     "Day 6, Catch the Star, for `set_pixel()` and game loops"],
    "Snake games go back to the arcades of the 1970s, and millions of people played one on their first mobile "
    "phone. The snake slides along by itself, you steer it, and every piece of food makes it longer, until it is "
    "so long that it is hard not to run into yourself.\n\n"
    "On the micro:bit the snake is a line of lights: a bright head and a dimmer body. You will build it in eleven "
    "steps over about three sessions: a snake that moves, turns and wraps round the edges, food in random places, "
    "growing, crashing, speed, sound, glowing food and a best score. Every step ends with a game you can run.",
    [
        Step("A snake of lights",
             "Start a new project called Pixel Snake. The snake is a **list** of cells, and each cell is a pair of "
             "numbers in round brackets, (x, y), called a **tuple**. x is the column, from 0 on the left to 4 on "
             "the right, and y is the row, from 0 at the top to 4 at the bottom. The head comes first in the list: "
             "(2, 2) is the middle of the screen, and the body trails off to the left.\n\n"
             "The `for` loop takes the cells one at a time. `cell[0]` is the first number in the pair, its x, and "
             "`cell[1]` is the second, its y, so `set_pixel` lights each cell at brightness 5. `import random` is "
             "for later: the food will appear in random places.",
             code=SN_STEPS[0], at=300,
             caption="The snake: three lights in the middle row."),
        Step("A bright head",
             "Put the drawing in a **function**, `draw()`, because the game will draw the snake again and again. "
             "It clears the screen, lights every cell dimly, at 3, then lights the head, `snake[0]`, at 9, so you "
             "can always see which end is the front. The last line calls the function.",
             code=SN_STEPS[1], at=300,
             caption="The head is bright, and the body is dim."),
        Step("On the move",
             "The snake moves by growing a new head and losing its tail. Each time round the loop, `new_head` is "
             "the cell one to the right of the head: x plus 1, and the same y. `snake.insert(0, new_head)` puts it "
             "at the front of the list, and `snake.pop()` takes the last cell, the tail, off the end. Then the "
             "snake is drawn, and `sleep(500)` waits half a second.\n\n"
             "What happens at the right edge? `%` gives the **remainder** after dividing, so `% 5` turns 5 into "
             "0: when x would be 5, it becomes 0, and the snake comes back round on the left.",
             code=SN_STEPS[2], at=1300,
             caption="The snake slides right, and comes back round on the left."),
        Step("Turn with A and B",
             "`MOVES` lists the four ways the snake can go, as steps across and down: right is (1, 0), down "
             "(0, 1), left (minus 1, 0) and up (0, minus 1). `direction` is a position in that list, so 0 means "
             "right.\n\n"
             "B turns right, which is the next way round the list: right, down, left, up, and back to right. "
             "`(direction + 1) % 4` adds 1, and `% 4` turns 4 back into 0. A turns left, the way before in the "
             "list: adding 3 and wrapping round lands on the same place as going back 1, and never goes below 0.\n\n"
             "The new head is now one step the way `MOVES[direction]` says, and `% 5` wraps both x and y, so the "
             "snake can leave by any edge and come back on the other side.",
             code=SN_STEPS[3], scene={"until": 1700, "presses": {"b": [760]}}, at=1600, hi="button-b",
             caption="Press B, and the snake turns right, down the screen.",
             tip="Turning is always from the snake's point of view: if it is heading down the screen, B turns it "
                 "to its right, which is your left."),
        Step("Food",
             "`new_food()` picks a random cell for the food, and keeps picking until it finds one the snake is not "
             "on: `cell not in snake` is `True` when the pair is nowhere in the list. `while True:` would repeat "
             "for ever, but `return` leaves the function as soon as it has a good cell.\n\n"
             "`draw()` lights the food at 6, brighter than the body and dimmer than the head, so the three are easy "
             "to tell apart. The food is drawn before the head, so the head is always on top.",
             code=SN_STEPS[4], at=300,
             caption="The food: a light at brightness 6, never under the snake."),
        Step("Eat and grow",
             "When the new head lands on the food, the snake eats it: `score` goes up by 1, and new food appears "
             "somewhere else. The trick is the tail. When the snake eats, its tail stays where it is, so the snake "
             "is one cell longer. When it does not eat, the tail is popped off as before, and the snake stays the "
             "same length.\n\n"
             "Steer into the food with A and B, and watch the snake grow.",
             code=SN_STEPS[5], scene={"until": 2800, "presses": {"a": [2260]}}, at=2700, hi="button-a",
             caption="Press A to turn up into the food: the snake eats it, grows to four, and new food appears."),
        Step("Game over, and a win",
             "If the new head is already part of the snake, the snake has bitten itself. `snake[:-1]` is every "
             "cell except the last one, the tail, because the tail moves out of the way on the same move, so "
             "running into it is safe.\n\n"
             "`end_game(picture)` shows a picture, scrolls the score and puts everything back for a new game. It "
             "changes variables made outside the function, so they are listed after `global`. Asking "
             "`button_a.was_pressed()` and `button_b.was_pressed()` without using the answers forgets any presses "
             "made while the score was scrolling.\n\n"
             "A snake 25 cells long fills the whole screen, so that is a win, with a happy face. After "
             "`end_game`, `continue` jumps straight back to the top of the loop to start the new game.",
             code=SN_STEPS[6], scene={"until": 6000, "presses": SN_CRASH}, show="SKULL",
             caption="Three right turns in a row, and the snake runs into its own body."),
        Step("Faster and faster",
             "`delay` is how long the snake waits between moves, in milliseconds. It starts at 500, and every "
             "piece of food takes 30 off, so the snake speeds up as it grows. `max(150, delay - 30)` gives "
             "whichever is bigger, so the delay never goes below 150 and the game never gets impossibly fast. "
             "`end_game` sets it back to 500.",
             code=SN_STEPS[7], scene={"until": 4100, "presses": {"a": [2260], "b": [3219]}}, at=4000,
             caption="Two pieces of food eaten: the snake is five long, and a little faster."),
        Step("Sound effects",
             "`import music` brings in the micro:bit's notes and tunes. A quick two note chirp plays for every "
             "bite, a sad tune for a crash and a happy one for a win. `wait=False` plays each sound while the game "
             "carries on, so the snake never stops to wait for the music. A micro:bit V2 plays them through its "
             "speaker; a V1 needs headphones on pin 0.",
             code=SN_STEPS[8], scene={"until": 2800, "presses": {"a": [2260]}}, at=2700, hi="play",
             caption="Press play in the simulator, and listen for the chirp as the snake eats."),
        Step("Glowing food",
             "Make the food blink, so it stands out. `glow` is `True` or `False`, and `glow = not glow` flips it "
             "on every move. When it is `True` the food is drawn at 9, and when it is `False` at 2, so it pulses, "
             "and the faster the snake goes, the faster it pulses.",
             code=SN_STEPS[9], at=600,
             caption="The food blinks between bright and dim: here it is at its brightest."),
        Step("Best score",
             "Last, keep the best score. `best` starts at 0, and after each game `max(best, score)` keeps the "
             "bigger of the two. The score and the best scroll together, so you know what to beat next time.\n\n"
             "Send it to your micro:bit and play. How long can you make your snake?",
             code=SN_STEPS[10], scene={"until": 12000, "presses": SN_FAST}, show="B", hi="send",
             caption="After a crash, Score 2 Best 2 scrolls past. Send it to your micro:bit and play."),
    ],
    ["The snake moves one cell at a time, and comes back round at every edge.",
     "A turns the snake left and B turns it right, from the snake's point of view.",
     "Eating the food makes the snake one cell longer, and new food appears where the snake is not.",
     "Running into its own body shows a skull and scrolls the score, then a new game starts.",
     "Every piece of food makes the snake faster, and the food blinks.",
     "The best score is kept from game to game."],
    [Challenge("Walls",
               "Make the edges into walls: going off the screen ends the game.",
               hint="Work out the new head without `% 5`, then check whether its x or y is below 0 or above 4. If "
                    "it is, call `end_game(Image.SKULL)` and `continue`."),
     Challenge("Golden food",
               "Now and then, put a golden piece of food on the board that is worth 3 points, but vanishes after "
               "20 moves.",
               hint="Keep `bonus` as a cell, or `None` when there is none, and `bonus_time` to count down the "
                    "moves. `random.randint(1, 30) == 1` gives a 1 in 30 chance each move of a new one. Draw it at "
                    "9, and when the head lands on it, add 3 to the score."),
     Challenge("Tilt to steer",
               "Steer by tilting the micro:bit instead of pressing buttons.",
               hint="`accelerometer.get_x()` is below `-300` when the micro:bit is tipped left and above `300` when "
                    "it is tipped right, and `accelerometer.get_y()` does the same forwards and backwards. Set "
                    "`direction` to match, but never to the opposite of the way the snake is going, or it will "
                    "bite itself at once.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 4: a list of pairs, drawing, moving and turning. Act out step 3 on the board: write the list, add a new head at the front, rub out the tail.
2. Session 2, steps 5 to 7: food, growing and crashing. The idea that the tail only moves when the snake does not eat is the heart of the game: draw the list before and after a move.
3. Session 3, steps 8 to 11: speed, sound, glowing food and the best score. Then play, and try the challenges.

Every step shows the whole program so far, so a student who misses a session can copy the last step they finished and carry on.

## Mistakes to look out for

1. `snake[0]` and `snake[-1]` mixed up: the head is first in the list, and the tail is last.
2. A snake that grows for ever: `snake.pop()` is missing from the `else`, or the `else` is lined up with the wrong `if`.
3. A snake that crashes at once: the crash check uses `snake` instead of `snake[:-1]`, or comes after `insert`, when the new head is always in the list.
4. *UnboundLocalError* in `end_game`: a variable it changes is missing from its `global` lines.
5. Brackets: a cell is `(x, y)` in round brackets, inside a list in square brackets.

## Going further

The snake is a **queue**: cells join at the front and leave from the back, first in, first out. Ask students where else they have met a queue, such as the line for lunch or the jobs waiting for a printer.
""",
    words=[("list", "Values kept in order in square brackets, such as the snake's cells."),
           ("tuple", "Values kept together in round brackets, such as a cell `(x, y)`."),
           ("remainder", "What is left over after dividing: `7 % 5` is 2. It makes the snake wrap round."),
           ("function", "A named block of code, such as `draw()`, that runs whenever it is called."),
           ("global", "Lets a function change a variable that was made outside it."),
           ("queue", "Items that join at one end and leave from the other: first in, first out.")],
    icon="i-route",
    result=Board("The finished Pixel Snake: the snake turns towards the food.",
                 "A micro:bit with a bent line of lights, its bright head, and a dimmer food light near the top",
                 "00060:00000:03339:03000:03000"))

ADV2 = Project(
    8, "sky-stacker", "Sky Stacker",
    "Drop a sliding block on top of the tower at just the right moment: any part that hangs over falls off, and "
    "the blocks get smaller and faster.",
    "About 2 hours",
    ["Move a block that bounces between the edges",
     "Keep the tower in a list of lists, one list for each row",
     "Work with a block of columns using `range()`",
     "Keep only the lights that have a light under them",
     "Animate falling lights, and move the tower down at the top",
     "Add speed, sound and a best score"],
    ["A computer with Chrome or Edge",
     "A micro:bit and a USB data cable, or the simulator. A micro:bit V2 plays the sounds through its speaker",
     "Day 6, Catch the Star, for `set_pixel()` and game loops"],
    "Stacking games are all about timing. A block slides from side to side, and you drop it on top of the tower. "
    "Line it up perfectly and the next block is just as wide. Miss by a little and the part that hangs over the "
    "edge falls off, so the next block is smaller. Miss completely, and the game is over.\n\n"
    "You will build it in ten steps over about two sessions: a sliding block, a tower that remembers every light, "
    "overhangs that fall, a tower that moves down when it reaches the top, speed, sound and a best score.",
    [
        Step("The block",
             "Start a new project called Sky Stacker. Three numbers describe the moving block: `x` is the column "
             "of its left end, `width` is how many lights wide it is, and `level` is its row, 4 at the bottom.\n\n"
             "`range(x, x + width)` counts from `x` up to, but not including, `x + width`: with x at 0 and width "
             "3, that is 0, 1 and 2. So the `for` loop in `draw()` lights three columns, side by side.",
             code=SK_STEPS[0], at=300,
             caption="The block: three bright lights on the bottom row."),
        Step("Slide and bounce",
             "`step` is the way the block is moving: 1 to the right, and minus 1 to the left. Each time round the "
             "loop, the block is drawn, then `x = x + step` moves it one column.\n\n"
             "If the block has gone past an edge, its right end, `x + width`, is more than 5, or its left end, "
             "`x`, is less than 0. Then `step = -step` turns it round, and `x = x + 2 * step` moves it back two "
             "columns: one to undo the move off the edge, and one to carry on the other way.",
             code=SK_STEPS[1], at=650,
             caption="The block slides right until it reaches the edge, then back again."),
        Step("Drop it",
             "`rows` remembers the lights already dropped: a list of five lists, one for each row, top row first. "
             "Each one holds the columns lit in that row, so `rows[4]` is the bottom row. `draw()` lights the "
             "tower first, dimmer, at 4.\n\n"
             "When you press A, `list(range(x, x + width))` makes a list of the block's columns and stores it in "
             "the block's row. The score goes up, and the next block starts at the left of the row above, "
             "`level - 1`, unless it is already on the top row: `if level > 0` stops it leaving the screen.",
             code=SK_STEPS[2], scene={"until": 800, "presses": {"a": [250]}}, at=700, hi="button-a",
             caption="Press A: the block stays put, dimmer, and the next one slides along the row above."),
        Step("Only what lands stays",
             "Now for the rule that makes the game. A light only stays if there is a light under it, in the row "
             "below: `c in rows[level + 1]` is `True` when column `c` is lit in that row. On the bottom row, "
             "`level == 4`, there is nothing below, so every light stays.\n\n"
             "`kept` collects the lights that stay, and they go into the tower. `width = len(kept)` makes the next "
             "block as wide as what was kept, so a careless drop makes the rest of the game harder.",
             code=SK_STEPS[3], scene={"until": 1400, "presses": {"a": [250, 850]}}, at=1300,
             caption="Dropped one column to the right: the light that hung over is lost, and the next block is "
                     "two wide."),
        Step("Game over",
             "If no lights are kept, the block missed the tower completely, and `width` is 0. `game_over()` shows "
             "a sad face, scrolls the score and puts every variable back to the start, so they are all listed "
             "after `global`. `button_a.was_pressed()` forgets any press made while the score was scrolling, and "
             "`continue` jumps back to the top of the loop for a new game.",
             code=SK_STEPS[4], scene={"until": 3000, "presses": {"a": [250, 850, 1900]}}, show="SAD",
             caption="The block, now two lights wide, lands to the right of the tower: nothing is kept, and "
                     "the game is over."),
        Step("Higher and higher",
             "So far the tower stops at the top row. To keep going, when a block is dropped on the top row the "
             "whole tower moves down. `rows.pop()` takes away the last list, the bottom row, and "
             "`rows.insert(0, [])` puts an empty list at the front, a new empty top row. Every row has moved down "
             "one, and the next block slides along the top again.",
             code=SK_STEPS[5], scene={"until": 3000, "presses": {"a": [250, 850, 1450, 2050, 2650]}}, at=2900,
             caption="The tower reaches the top and moves down a row, and the next block slides in above it."),
        Step("Faster and faster",
             "`sleep(delay)` takes the place of `sleep(300)`. `delay` starts at 300 milliseconds, and every drop "
             "takes 15 off, so each row slides a little faster than the last. `max(100, delay - 15)` gives "
             "whichever is bigger, so it never goes below 100, which is fast, but still possible.",
             code=SK_STEPS[6], scene={"until": 2100, "presses": {"a": [250, 850, 1550]}}, at=2000,
             caption="Three rows up, the block is down to one light, and it slides faster with every row."),
        Step("Falling lights",
             "Make the lost lights fall. `fallen` collects the block's lights that were not kept. Then the `for` "
             "loop goes down from the block's row to the bottom, one row at a time. `draw()` lights the whole "
             "block, so each fallen light is switched off in the block's row and lit, dimmer, in row `y`. "
             "`sleep(60)` is short, so the lights drop quickly, as if they really fell.",
             code=SK_STEPS[7], scene={"until": 1001, "presses": {"a": [250, 850]}}, at=1000,
             caption="The light that hung over drops to the bottom row, dimmer, before it vanishes."),
        Step("Sound",
             "`import music`, then a sound for every drop: three rising notes for a perfect drop, when every light "
             "was kept, and one low note when some fell. A sad tune plays when the game is over. `wait=False` "
             "keeps the block sliding while the notes play.",
             code=SK_STEPS[8], scene={"until": 800, "presses": {"a": [250]}}, at=700, hi="play",
             caption="Press play in the simulator: the first drop is always perfect, so listen for three rising "
                     "notes."),
        Step("Best score",
             "Last, keep the best score: `best` starts at 0, and after each game `max(best, score)` keeps the "
             "bigger of the two.\n\n"
             "Send it to your micro:bit and play. How high can you build?",
             code=SK_STEPS[9], scene={"until": 12000, "presses": {"a": [250, 850, 2000]}}, show="B", hi="send",
             caption="After the game, Score 2 Best 2 scrolls past. Send it to your micro:bit and play."),
    ],
    ["The block slides from side to side, and never leaves the screen.",
     "A drops the block. Lights with nothing under them fall off, and the next block is smaller.",
     "A complete miss shows a sad face and scrolls the score, then a new game starts.",
     "At the top, the tower moves down a row and the game carries on.",
     "Each row is faster, a perfect drop sounds different, and the best score is kept."],
    [Challenge("Starting anywhere",
               "Start each new block at a random place, moving a random way.",
               hint="After `import random`, use `x = random.randint(0, 5 - width)` and "
                    "`step = random.choice([1, -1])` instead of `x = 0` and `step = 1`."),
     Challenge("Perfect streak",
               "Count perfect drops in a row, and give a bonus point for every third one.",
               hint="Keep a variable `streak`. Where the perfect drop plays its notes, add 1 to it, and in the "
                    "`else`, set it back to 0. When it reaches 3, add 1 more to the score and set it back to 0."),
     Challenge("A reward",
               "Every 10 rows, flash a happy face and make the block 3 wide again.",
               hint="After the score goes up, `if score % 10 == 0:` show `Image.HAPPY`, `sleep(500)` and set "
                    "`width = 3`.")],
    """
## Timing

Two sessions of about an hour:

1. Session 1, steps 1 to 5: the block, bouncing, the tower and the rule for which lights stay. Draw a 5 by 5 grid on the board and play a few drops on paper: which lights stay?
2. Session 2, steps 6 to 10: the tower moving down, speed, falling lights, sound and the best score. Finish with a competition for the highest tower.

Every step shows the whole program so far, so a student who misses a session can copy the last step they finished and carry on.

## Mistakes to look out for

1. A block that sticks at an edge or runs off it: the bounce must turn `step` round and move `x` back by `2 * step`.
2. *IndexError* on the bottom row: there is no row 5, which is why `level == 4` is tested first. `or` stops as soon as the first test is `True`, so `rows[level + 1]` is never looked at.
3. A block one light too wide: `range(x, x + width + 1)` instead of `range(x, x + width)`.
4. The tower is not wiped at game over: `rows` is set to a new list inside `game_over()`, but is missing from its `global` line.
5. Rows and columns mixed up: `rows[r]` is a row, and the numbers inside it are columns.

## Going further

`rows` is a list of lists: the same idea, a **2D array**, stores the board in every grid game, from noughts and crosses to chess. Ask students how they would store a whole 5 by 5 picture, with a brightness for every light.
""",
    words=[("list of lists", "A list whose items are lists, such as `rows`: one list of columns for each row."),
           ("range", "`range(a, b)` counts from a up to, but not including, b."),
           ("len", "`len(kept)` is how many items are in the list."),
           ("animation", "Pictures shown one after another, quickly, so that things seem to move."),
           ("2D array", "A grid of values in rows and columns, such as a list of lists.")],
    icon="i-layers",
    result=Board("The finished Sky Stacker: a tower of drops, and the next block sliding in above.",
                 "A micro:bit with a stepped tower of dim lights and a bright block of two above it",
                 "00000:09900:04400:04440:44440"))

# the other player's choice, arriving by radio after this player has locked in rock
RD_ROUND = {"until": 12000, "presses": {"b": [900]}, "radio": [(1500, "S")]}

ADV3 = Project(
    9, "radio-duel", "Radio Duel",
    "Play rock, paper, scissors against a friend: each micro:bit sends its choice by radio, and both work out "
    "who won.",
    "About 2 hours",
    ["Send and receive messages by radio",
     "Keep pictures in a dictionary, and look them up by a letter",
     "Use `None` for a choice not made yet",
     "Decide the winner with a dictionary of what beats what",
     "Keep score over a match, first to three",
     "Pick at random with a shake, and animate while you wait"],
    ["A computer with Chrome or Edge",
     "Two micro:bits, one for each player, with USB data cables. No micro:bits? The simulator's Radio panel can "
     "play the other micro:bit",
     "Days 2 and 3, for buttons and random choices"],
    "Rock, paper, scissors is played all over the world, and it needs two players. So does this project: each "
    "player has a micro:bit, and the two talk to each other by **radio**, through the air, with no wires. You "
    "press A to choose rock, paper or scissors and B to lock it in, and your micro:bit sends your choice to your "
    "friend's. As soon as both choices have arrived, both micro:bits show the result.\n\n"
    "You will build it in ten steps over about two sessions: messages by radio, pictures for the three choices, "
    "locking in, deciding the winner, a match of rounds, shaking for luck, sound and a light that runs round "
    "while you wait. No second micro:bit? In the simulator, the Radio panel lets you be the other player: type R, "
    "P or S and press Send.",
    [
        Step("Talk by radio",
             "Start a new project called Radio Duel. `import radio` gives you the radio, and `radio.on()` switches "
             "it on. A **group** is like a channel: a micro:bit only hears messages sent in its own group, from 0 "
             "to 255. Every pair of players in the room needs its own group, or they will hear each other's "
             "games, so choose your own number instead of 7.\n\n"
             "Press A to send `hi`. `radio.receive()` gives the next message that has arrived, or `None` if there "
             "is none, and `if message:` is only `True` when there is one, so each message scrolls across once. "
             "Try it with two micro:bits in the same group. In the simulator, type a message in the Radio panel "
             "and press Send.",
             code=RD_STEPS[0], scene={"until": 1500, "radio": [(300, "hi")]}, show="h", sensors=("radio",),
             values={"radio": "hi"}, hi="radio",
             caption="A message from the other micro:bit scrolls across: this is the h of hi."),
        Step("Rock, paper, scissors",
             "The three choices are pictures, each made with `Image` from five rows of brightness. They go in a "
             "**dictionary**, `PICTURES`, which looks up a value by its key: `PICTURES[\"P\"]` is the picture of "
             "paper. The keys R, P and S are what the micro:bits will send each other, because short messages are "
             "quick to send.\n\n"
             "`CHOICES` lists the keys in order, and `pick` is the position of the one showing. A moves on to the "
             "next: `(pick + 1) % 3` counts 0, 1, 2 and back to 0.",
             code=RD_STEPS[1], scene={"until": 1200, "presses": {"a": [400, 900]}}, at=1100, hi="button-a",
             caption="Press A twice: rock, then paper, then scissors."),
        Step("Lock it in",
             "`mine` is your choice, or `None` while you have not chosen. `None` is Python's way of saying there "
             "is no value yet. While `mine is None`, A steps through the choices and B locks one in.\n\n"
             "`lock_in(choice)` stores the choice in `mine`, sends it by radio and shows it. After that, `mine` is "
             "not `None` any more, so the buttons stop changing it.",
             code=RD_STEPS[2], scene={"until": 1600, "presses": {"a": [400], "b": [900]}}, at=1500,
             hi="button-b",
             caption="B locks in paper, and sends P by radio."),
        Step("Hear their choice",
             "`theirs` is the other player's choice, `None` until it arrives. Each time round the loop, "
             "`radio.receive()` checks for a message, and `message in CHOICES` makes sure it really is R, P or S "
             "before it is kept.\n\n"
             "When both choices are in, show them, for now: `mine + \" v \" + theirs` joins them into one message, "
             "such as P v S. Then both go back to `None`, ready for the next round.",
             code=RD_STEPS[3], scene={"until": 5000, "presses": {"a": [400], "b": [900]}, "radio": [(1500, "S")]},
             show="v", sensors=("radio",), values={"radio": "S"}, hi="radio",
             caption="The other player sent S: P v S scrolls across."),
        Step("Who wins?",
             "`BEATS` is a dictionary of what each choice beats: rock beats scissors, paper beats rock, and "
             "scissors beat paper. So `BEATS[mine] == theirs` is `True` when you win. If the two choices are the "
             "same it is a draw, and anything else is a loss.\n\n"
             "Both micro:bits run the same program, and each works out the result from its own side, so one says "
             "Win and the other says Lose.",
             code=RD_STEPS[4], scene=RD_ROUND, show="W", sensors=("radio",), values={"radio": "S"},
             caption="Rock against scissors: Win!"),
        Step("Show the round",
             "`play_round()` makes each round more exciting: it shows your choice, then theirs, then a face: happy "
             "for a win, sad for a loss and asleep for a draw. It changes `mine` and `theirs`, so they are listed "
             "after `global`.\n\n"
             "The last two lines forget any presses made while the round was showing, or while you were waiting, "
             "so the next round starts fresh.",
             code=RD_STEPS[5], scene=RD_ROUND, show="HAPPY",
             caption="Rock, then scissors, then a happy face: you won the round."),
        Step("First to three",
             "`wins` and `losses` count the rounds in a match. After each round the score scrolls, such as 2:1, "
             "with your wins first. When either reaches 3 the match is over: Champion! for the winner and Next "
             "time! for the other player, and both counts go back to 0 for a new match.",
             code=RD_STEPS[6], scene=RD_ROUND, show="1",
             caption="The score after one round: 1:0 to you."),
        Step("Shake for luck",
             "Can't decide? Shake the micro:bit and it picks for you. `random.choice(CHOICES)` picks one item from "
             "the list at random, and `lock_in` sends it as usual. Because of `elif`, the shake is only checked "
             "when B was not pressed.\n\n"
             "`accelerometer.was_gesture(\"shake\")` remembers a shake until it is asked, so `play_round` now "
             "forgets shakes made during a round too.",
             code=RD_STEPS[7], scene={"until": 1300, "shakes": [800]}, at=1200, sensors=("shake",), hi="shake",
             caption="A shake picks at random: this time, paper."),
        Step("Sound",
             "Add `import music` and a sound for each result: `POWER_UP` for a win, `POWER_DOWN` for a loss, and "
             "two low notes for a draw. As before, `wait=False` lets the pictures carry on while the sound plays.",
             code=RD_STEPS[8], scene=RD_ROUND, show="HAPPY", hi="play",
             caption="Press play in the simulator to hear each result."),
        Step("While you wait",
             "After you lock in, nothing happens until the other player chooses, so make the wait look alive. "
             "`EDGE` lists the 16 lights round the edge of the screen in order, clockwise. Each time round the "
             "loop `spin` goes up by 1, and `spin % len(EDGE)` wraps it round the list, so one light chases round "
             "the edge, with a dim light in the middle. As soon as their choice arrives, `play_round()` takes "
             "over.\n\n"
             "Now find a friend, agree on a group, send the program to both micro:bits and play a match.",
             code=RD_STEPS[9], scene={"until": 1400, "presses": {"b": [900]}}, at=1300, hi="send",
             caption="Locked in and waiting: a light runs round the edge until their choice arrives."),
    ],
    ["A steps through rock, paper and scissors, and B locks in a choice.",
     "Each micro:bit sends its choice, and receives the other's.",
     "The two micro:bits agree: one wins and the other loses, or both draw.",
     "The score scrolls after each round, and the first to three wins the match.",
     "A shake picks at random, and a light runs round the edge while you wait."],
    [Challenge("Five choices",
               "Invent two new choices, with pictures, so there are five. To keep it fair, each choice must beat "
               "two others and lose to the other two.",
               hint="Make each value in `BEATS` a list of the two choices it beats, and test "
                    "`theirs in BEATS[mine]`. Put the five in a circle: rock, scissors, a new one, paper, the other "
                    "new one. If each beats the next two round the circle, rock still beats scissors, scissors "
                    "still beat paper and paper still beats rock."),
     Challenge("Scoreboard lights",
               "Show the match score as lights: your wins along the top row, and theirs along the bottom.",
               hint="After each round, `display.clear()`, then `display.set_pixel(i, 0, 9)` for each `i` in "
                    "`range(wins)`, `display.set_pixel(i, 4, 9)` for each `i` in `range(losses)`, and "
                    "`sleep(1500)`."),
     Challenge("Send a heart",
               "On a micro:bit V2, touching the gold logo sends a heart that pops up on the other micro:bit.",
               hint="When `pin_logo.is_touched()`, send `H`, which is not one of the choices. Where messages "
                    "arrive, add `elif message == \"H\":` to show `Image.HEART` for a moment.")],
    """
## Timing

Two sessions of about an hour:

1. Session 1, steps 1 to 5: the radio, the pictures, locking in and deciding the winner. Before step 1, give every pair its own group number and write them on the board.
2. Session 2, steps 6 to 10: the round, the match, shaking, sound and the waiting light. Finish with a class tournament.

Every step shows the whole program so far, so a student who misses a session can copy the last step they finished and carry on.

## Micro:bits and pairs

Both micro:bits in a duel run the same program, with the same group. With one micro:bit per pair, two pairs can play each other: they agree a group, and each pair sends the program to its micro:bit. With no micro:bits at all, every step works in the simulator, where the Radio panel plays the other micro:bit.

## Mistakes to look out for

1. Hearing another duel: two pairs chose the same group.
2. Nothing arrives: one micro:bit is missing `radio.on()`, the groups do not match, or one of them still has an old program.
3. *UnboundLocalError*: a function sets `mine`, `theirs`, `wins` or `losses`, but the variable is missing from its `global` line.
4. The two micro:bits disagree about who won: one of the `BEATS` entries is wrong. Check it against the rules on the board.
5. A new round locks in by itself: presses made during the last round were not forgotten.

## Going further

The radio sends each message to every micro:bit in range on the same group: it is a **broadcast**, and anyone listening can hear it. Ask students how a third micro:bit could be used to cheat, and how the game could stop it.
""",
    words=[("radio", "Sending messages through the air as radio waves, with no wires."),
           ("group", "A number from 0 to 255: a micro:bit only hears messages sent in its own group."),
           ("dictionary", "Values looked up by a key, such as `PICTURES[\"R\"]`."),
           ("None", "Python's value for nothing yet, such as a choice not made."),
           ("broadcast", "A message sent to everyone listening, not to just one receiver.")],
    icon="i-network",
    result=Board("The finished Radio Duel: scissors, ready to lock in.", "A micro:bit showing a picture of "
                 "scissors", "99009:99090:00900:99090:99009"))

ADVANCED = [ADV1, ADV2, ADV3]
