"""Coding Club, games track, days 7 to 11: five more games of one session
each, with sound, a fishing line, a growing worm, a board game for two and an
endless climb. Each script is written once, with tags saying at which step
each line arrives (see staged)."""
from . import Step, Challenge, Project, Browser, staged, change

STUDIO = "The [Web Studio](/coding-club/web-studio/), or Notepad"
BROWSER = "A computer with a web browser"
KEYBOARD = "A computer with a web browser and a keyboard"


def page(title, body_extra=""):
    """A game's index.html: a heading, then the rest of the page."""
    return """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>%s</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <h1>%s</h1>
%s    <script src="script.js"></script>
  </body>
</html>""" % (title, title, body_extra)


CANVAS = '    <canvas id="game" width="480" height="360"></canvas>\n'


def files(html, css, scripts):
    """Each step's three files, from a list of each step's script."""
    return [{"index.html": html, "style.css": css, "script.js": js} for js in scripts]


def picture_only(files_, extra):
    """The finished game with a few lines added at the end, for the picture
    at the top of the page only."""
    out = dict(files_)
    out["script.js"] = files_["script.js"] + "\n\n// for the picture only\n" + extra
    return out


# ------------------------------------------------------------ day 7: echo pads

EP_HTML1 = page("Echo Pads", """    <p id="message">Click the pads.</p>
    <div id="pads">
      <button class="pad" id="pad0" aria-label="Frog">\U0001F438</button>
      <button class="pad" id="pad1" aria-label="Bee">\U0001F41D</button>
      <button class="pad" id="pad2" aria-label="Whale">\U0001F433</button>
      <button class="pad" id="pad3" aria-label="Parrot">\U0001F99C</button>
    </div>
""")
EP_HTML4 = change(EP_HTML1, ('<p id="message">Click the pads.</p>', '<p id="message">Press Start, watch, then copy.</p>'),
                  ("    </div>\n", '    </div>\n    <button id="start">Start</button>\n'))

EP_CSS1 = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #22223b;
  color: white;
}

#message {
  font-size: 18px;
}

#pads {
  display: grid;
  grid-template-columns: repeat(2, 120px);
  gap: 14px;
  justify-content: center;
  margin: 20px auto;
}

.pad {
  width: 120px;
  height: 120px;
  font-size: 56px;
  border: none;
  border-radius: 24px;
  cursor: pointer;
  opacity: 0.5;
  transition: opacity 0.1s, transform 0.1s;
}

.pad.lit {
  opacity: 1;
  transform: scale(1.08);
  box-shadow: 0 0 24px white;
}

#pad0 {
  background: #7ee0b5;
}

#pad1 {
  background: #ffc75f;
}

#pad2 {
  background: #7ec8ff;
}

#pad3 {
  background: #ff9aa2;
}"""

EP_CSS4 = EP_CSS1 + """

#start {
  font-size: 18px;
  padding: 8px 28px;
  border: none;
  border-radius: 20px;
  background: #f2e9e4;
  color: #22223b;
  cursor: pointer;
}"""

EP_CSS6 = EP_CSS4 + """

#start:disabled {
  opacity: 0.4;
  cursor: default;
}"""

EP = '''// the four pads, and the message above them
const pads = document.querySelectorAll(".pad");
const message = document.getElementById("message");
@4|const startButton = document.getElementById("start");
@3{

// each pad's note, in hertz: C, E, G and a high C
const notes = [262, 330, 392, 523];
let sound = null;
@}
@4{

// the pads to remember, in order
let sequence = [];
@}
@5|let place = 0;
@5|let state = "waiting";
@7|let best = 0;
@3{

// play a note: how high it is, and how many seconds it lasts
function beep(frequency, seconds) {
  // a browser only allows sound after a click, so make the sound maker then
  if (sound === null) {
    sound = new AudioContext();
  }
  sound.resume();
  const tone = sound.createOscillator();
  const volume = sound.createGain();
  tone.frequency.value = frequency;
  volume.gain.value = 0.2;
  tone.connect(volume);
  volume.connect(sound.destination);
  tone.start();
  tone.stop(sound.currentTime + seconds);
}
@}
@2{

@-3|// light a pad up for a moment
@3|// light a pad up, and play its note
function flash(i) {
  pads[i].classList.add("lit");
@3|  beep(notes[i], 0.3);
  setTimeout(function () {
    pads[i].classList.remove("lit");
  }, 300);
}
@}
@4{

// add a random pad to the sequence, then play the whole sequence
function nextRound() {
  sequence.push(Math.floor(Math.random() * 4));
@5|  place = 0;
@5|  state = "watch";
  message.textContent = "Watch...";
@7|  // the longer the sequence, the less time between flashes
@7|  const gap = Math.max(400, 700 - sequence.length * 30);
  for (let n = 0; n < sequence.length; n++) {
    setTimeout(function () {
      flash(sequence[n]);
@-7|    }, 700 * (n + 1));
@7|    }, gap * (n + 1));
  }
@5{
  // after the last flash, it is your turn
  setTimeout(function () {
    state = "copy";
    message.textContent = "Your turn!";
@-7|  }, 700 * (sequence.length + 1));
@7|  }, gap * (sequence.length + 1));
@}
}
@}
@5{

// the player presses pad i
function press(i) {
  if (state !== "copy") {
    return;
  }
  if (i !== sequence[place]) {
@-6|    state = "over";
@-6|    message.textContent = "Not that one! Press Start to try again.";
@6|    gameOver();
    return;
  }
  flash(i);
  place = place + 1;
  if (place === sequence.length) {
    state = "watch";
    message.textContent = "Well done! " + sequence.length + " in a row.";
    setTimeout(nextRound, 1000);
  }
}
@}
@6{

function gameOver() {
  state = "over";
  beep(110, 0.6);
@-7|  message.textContent = "Game over! You remembered " + (sequence.length - 1) + ".";
@7{
  const score = sequence.length - 1;
  best = Math.max(best, score);
  message.textContent = "Game over! You remembered " + score + ". Best: " + best;
@}
  startButton.textContent = "Play again";
  startButton.disabled = false;
}
@}
@2{

for (let i = 0; i < pads.length; i++) {
  pads[i].addEventListener("click", function () {
@-5|    flash(i);
@5|    press(i);
  });
}
@}
@4-5|
@4-5|startButton.addEventListener("click", nextRound);
@5{

startButton.addEventListener("click", function () {
  sequence = [];
@6|  startButton.disabled = true;
  nextRound();
});
@}'''

EP_JS = staged.steps(EP, 7, where="games/echo-pads")
EP_FILES = (files(EP_HTML1, EP_CSS1, EP_JS[:3]) + files(EP_HTML4, EP_CSS4, EP_JS[3:5])
            + files(EP_HTML4, EP_CSS6, EP_JS[5:]))
EP_FINAL = EP_FILES[-1]
# the page is shorter before step 4 adds the Start button
EP_H1 = 400
EP_H = 446

DAY7 = Project(
    7, "echo-pads", "Echo Pads",
    "Watch the pads light up and sing, then copy them in the same order. Every round adds one more: how many "
    "can you remember?",
    "45 to 60 minutes",
    ["Make sounds in the browser with the Web Audio API", "Plan things to happen later with `setTimeout`",
     "Keep a growing sequence in an array", "Take turns with a variable that holds the game's state"],
    [BROWSER, STUDIO, "Day 4, for buttons and `setTimeout`", "Headphones, if you have them"],
    [
        Step("Four pads",
             "In the Web Studio, choose **Day 7: Echo Pads** under **Games**. Like Day 4's Pair Up, this game is "
             "made of buttons, not drawn on a canvas. The four pads sit in a grid, each with an animal and a "
             "colour of its own. The CSS makes them dim, and a pad with the class `lit` bright, bigger and "
             "glowing.\n\n"
             "In **script.js**, `querySelectorAll(\".pad\")` finds every element with the class `pad`, and gives "
             "them as a list: `pads[0]` is the frog and `pads[3]` the parrot.",
             files=EP_FILES[0], caption="Four dim pads, waiting to light up.", height=EP_H1),
        Step("Light them up",
             "`flash` lights up pad number `i` by adding the class `lit`, and `setTimeout` takes it away again "
             "300 milliseconds later. The loop gives every pad a click listener. Because the loop's `i` is made "
             "with `let`, each pad's function keeps its own `i`: 0 for the frog, up to 3 for the parrot.",
             files=EP_FILES[1], caption="Click a pad and it lights up for a moment.", height=EP_H1),
        Step("Every pad sings",
             "A browser can make sounds by itself, with no sound files. An **AudioContext** is its sound maker, "
             "and an **oscillator** makes a steady note at one **frequency**: how many times a second the sound "
             "vibrates, in hertz. The bigger the number, the higher the note. `beep` sends the note through a "
             "volume control set to 0.2, so it is not too loud, and stops it after a number of seconds.\n\n"
             "Browsers only allow sound once the page has been clicked, so the sound maker is made the first time "
             "`beep` is needed, not at the top, and `resume` wakes it up if the browser has put it to sleep.",
             files=EP_FILES[2], caption="Click the pads to hear their notes.", height=EP_H1,
             tip="The four notes are C, E, G and a higher C. Together they make a chord, so any order of them "
                 "sounds like a tune.",
             watch="Turn the volume down a little before you test it, and use headphones if you have them."),
        Step("Watch me",
             "The game needs a Start button, so it arrives in the HTML and the CSS. `sequence` is the list of "
             "pads to remember. `nextRound` adds a random pad to the end of it, then plays the whole list.\n\n"
             "It does not wait between flashes. Instead it sets a timer for every flash at once, each one 700 "
             "milliseconds later than the one before, like a timetable: the first at 700, the next at 1400, and "
             "so on.",
             files=EP_FILES[3], caption="Press Start again and again: each time, one more pad joins the sequence.",
             height=EP_H,
             watch="If every pad flashes at the same moment, every timer has the same wait. The wait must grow "
                   "with `n`."),
        Step("Your turn",
             "`state` says whose turn it is: `\"watch\"` while the computer plays, and `\"copy\"` while you copy. "
             "One more timer, after the last flash, makes it your turn. Clicks at any other time are ignored.\n\n"
             "`place` counts how far through the sequence you are. Each press is checked against "
             "`sequence[place]`. The right pad moves `place` on, and when you have copied the whole sequence, the "
             "next round starts, one longer. Start now empties the sequence, for a fresh game.",
             files=EP_FILES[4], caption="Press Start, watch, then copy. Each round adds one more pad.",
             height=EP_H),
        Step("Game over",
             "A wrong pad calls `gameOver`, which plays a low buzz at 110 hertz and says how many you "
             "remembered: the sequence's length, take away the one you were copying when it went wrong.\n\n"
             "The Start button is turned off with `disabled` while a game is on, so it cannot start a second game "
             "on top of the first, and the CSS greys it out. When the game ends, it turns back on and says Play "
             "again.",
             files=EP_FILES[5], caption="Press the wrong pad, and it is game over.", height=EP_H),
        Step("Faster, and a best score",
             "The longer the sequence, the less time between flashes: 700 milliseconds, take away 30 for every "
             "pad, but never less than 400. A flash lasts 300 milliseconds, so there is always a moment of "
             "darkness between two flashes of the same pad. `best` keeps your best score until the page is "
             "closed.",
             files=EP_FILES[6], caption="The finished Echo Pads. How many can you remember?", height=EP_H),
    ],
    ["Start plays one pad, and every round adds one more to the end.",
     "Each pad has its own note, and lights up when it plays.",
     "Clicking the pads while the computer is playing does nothing.",
     "A wrong pad buzzes and shows how many you remembered, and Play again starts a new game.",
     "The sequence plays faster as it grows, and the best score is kept."],
    [Challenge("Keys to play",
               "Let the player press 1, 2, 3 or 4 on the keyboard instead of clicking the pads.",
               hint="Listen for `\"keydown\"` on the `document`. `Number(event.key)` turns the key into a number, "
                    "so the 1 key gives 1. If it is from 1 to 4, call `press` with one less, because the pads "
                    "count from 0.",
               files={"script.js": EP_JS[-1] + '''

// the keys 1 to 4 press the pads too
document.addEventListener("keydown", function (event) {
  const n = Number(event.key);
  if (n >= 1 && n <= 4) {
    press(n - 1);
  }
});'''}),
     Challenge("Backwards",
               "Make the game harder: copy the sequence backwards, from the last pad to the first.",
               hint="Only the check in `press` changes. The first pad to press is the last one in the list, "
                    "`sequence[sequence.length - 1]`, then the one before it, and so on as `place` goes up.",
               files={"script.js": change(EP_JS[-1], ("  if (i !== sequence[place]) {",
                                                       "  // count back from the end of the list\n"
                                                       "  if (i !== sequence[sequence.length - 1 - place]) {"))}),
     Challenge("A fifth pad",
               "Add a fifth pad, with its own animal, colour and note.",
               hint="Add a button with the id `pad4` to the HTML, and give it a colour in the CSS. Change the grid "
                    "to `repeat(3, 120px)` so the pads fit. Add a fifth note to `notes`, such as 659, a high E. "
                    "Finally, change `Math.random() * 4` to `Math.random() * pads.length`, so the computer uses "
                    "every pad.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Point out that the game is made of buttons, like Day 4: not every game needs a canvas.
2. 20 minutes: steps 3 and 4. Sound and timers are the big ideas. Act out step 4's timetable: one student sets several alarms at once, at 1, 2 and 3 minutes, rather than setting one and waiting for it.
3. 20 minutes: steps 5 to 7, then a class competition for the longest sequence.

## Mistakes to look out for

1. No sound at all: the sound maker only starts after a click on the page, and many school computers are muted. Check the volume, and check `beep` was copied exactly.
2. Every flash in the sequence happens at once: each timer needs a longer wait, `700 * (n + 1)`, not just `700`.
3. `var i` instead of `let i` in the loop that adds the click listeners: every pad then gets the same `i`, 4, which is not a pad at all. Clicking any pad gives a *TypeError*, or from step 5 always counts as wrong. `let` gives each pad its own `i`.
4. Pressing Start in the middle of a game in step 5 starts a second game on top of the first. Step 6 fixes this by turning the button off.

## Going further

The computer never waits in step 4: it sets every timer straight away, and the browser runs each one when its time comes. This is how a computer can do many things at once. Ask students to predict how long a sequence they can remember, then test it. Then try it with the sound off: is a tune easier to remember than the pictures alone?
""",
    words=[("sequence", "Things in a particular order. Here, the pads to copy."),
           ("frequency", "How many times a second a sound vibrates, in hertz. A higher frequency is a higher note."),
           ("oscillator", "Something that makes a steady note at one frequency."),
           ("state", "What the game is doing right now: here, watching, copying, or over.")],
    result=Browser("", "Echo Pads, with the bee pad lit", files=picture_only(EP_FINAL, 'pads[1].classList.add("lit");'),
                   height=EP_H),
    icon="i-brain")

# ------------------------------------------------------- day 8: deep sea catch

DS_HTML = page("Deep Sea Catch", CANVAS + "    <p>Click the game. Arrow keys to sail, Space to drop the line.</p>\n")
DS_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #03045e;
  color: white;
}

canvas {
  border-radius: 12px;
  max-width: 100%;
}"""

DS = '''// the canvas, and the pen that draws on it
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const boat = { x: 240, speed: 4 };
@2|const keys = {};
@3|const hook = { y: 70, state: "ready", fish: null };
@7{
// three jellyfish, each bobbing round its own depth
const jellies = [
  { x: 40, y: 230, home: 230, phase: 0 },
  { x: 200, y: 290, home: 290, phase: 2 },
  { x: 440, y: 160, home: 160, phase: 4 }
];
@}
@4|let fish = [];
@4|let frames = 0;
@5|let score = 0;
@6|let timeLeft = 0;
@6|let playing = false;

function drawSea() {
  // the sky
  ctx.fillStyle = "#bde0fe";
  ctx.fillRect(0, 0, canvas.width, 60);
  // the sea, darker the deeper it goes
  const sea = ctx.createLinearGradient(0, 60, 0, 340);
  sea.addColorStop(0, "#219ebc");
  sea.addColorStop(1, "#023047");
  ctx.fillStyle = sea;
  ctx.fillRect(0, 60, canvas.width, 280);
  // the sand
  ctx.fillStyle = "#e9c46a";
  ctx.fillRect(0, 340, canvas.width, 20);
}

function drawBoat() {
  // the cabin
  ctx.fillStyle = "white";
  ctx.fillRect(boat.x - 22, 28, 30, 22);
  // the hull
  ctx.fillStyle = "#e63946";
  ctx.beginPath();
  ctx.moveTo(boat.x - 40, 48);
  ctx.lineTo(boat.x + 40, 48);
  ctx.lineTo(boat.x + 28, 68);
  ctx.lineTo(boat.x - 28, 68);
  ctx.closePath();
  ctx.fill();
}
@3{

function drawHook() {
  // the line, from the boat down to the hook
  ctx.strokeStyle = "white";
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(boat.x, 68);
  ctx.lineTo(boat.x, hook.y);
  ctx.stroke();
  // the hook: the bottom half of a small circle
  ctx.strokeStyle = "silver";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.arc(boat.x - 5, hook.y, 5, 0, Math.PI);
  ctx.stroke();
}
@}
@4{

function drawFish(f) {
  ctx.save();
  // move the pen to the fish, and flip it if it swims to the left
  ctx.translate(f.x, f.y);
  ctx.scale(f.dir, 1);
  ctx.fillStyle = f.colour;
  // the body
  ctx.beginPath();
  ctx.ellipse(0, 0, f.size, f.size * 0.6, 0, 0, Math.PI * 2);
  ctx.fill();
  // the tail
  ctx.beginPath();
  ctx.moveTo(-f.size * 0.8, 0);
  ctx.lineTo(-f.size * 1.5, -f.size * 0.6);
  ctx.lineTo(-f.size * 1.5, f.size * 0.6);
  ctx.closePath();
  ctx.fill();
  // the eye
  ctx.fillStyle = "black";
  ctx.beginPath();
  ctx.arc(f.size * 0.5, -f.size * 0.15, f.size * 0.12, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}
@}
@7{

function drawJelly(j) {
  // four tentacles
  ctx.strokeStyle = "#ffc8dd";
  ctx.lineWidth = 2;
  for (let t = -9; t <= 9; t = t + 6) {
    ctx.beginPath();
    ctx.moveTo(j.x + t, j.y);
    ctx.lineTo(j.x + t, j.y + 22);
    ctx.stroke();
  }
  // the top: half a circle
  ctx.fillStyle = "#ff8fab";
  ctx.beginPath();
  ctx.arc(j.x, j.y, 16, Math.PI, 0);
  ctx.fill();
}
@}
@5{

function write(text, x, y, size, colour) {
  ctx.fillStyle = colour;
  ctx.font = "bold " + size + "px Arial";
  ctx.textAlign = "center";
  ctx.fillText(text, x, y);
}
@}
@4{

function newFish() {
  const f = {
    x: -30,
    y: Math.random() * 200 + 110,
    dir: 1,
    speed: Math.random() + 1,
    size: 20,
    colour: "coral",
    points: 1,
@5|    caught: false,
    gone: false
  };
  // half of them start on the right, and swim the other way
  if (Math.random() < 0.5) {
    f.x = canvas.width + 30;
    f.dir = -1;
  }
  // three in ten are small, fast gold fish, worth 3 points
  if (Math.random() < 0.3) {
    f.size = 12;
    f.speed = f.speed + 1.5;
    f.colour = "gold";
    f.points = 3;
  }
  return f;
}
@}
@2{

document.addEventListener("keydown", function (event) {
  keys[event.key] = true;
@-3|  if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
@3|  if (event.key === "ArrowLeft" || event.key === "ArrowRight" || event.key === " ") {
    event.preventDefault();
  }
@3-6|  // Space drops the line, but only while the hook is up
@3-6|  if (event.key === " " && hook.state === "ready") {
@3-6|    hook.state = "down";
@3-6|  }
@6{
  // Space starts a game, or drops the line while the hook is up
  if (event.key === " ") {
    if (!playing) {
      start();
    } else if (hook.state === "ready") {
      hook.state = "down";
    }
  }
@}
});

document.addEventListener("keyup", function (event) {
  keys[event.key] = false;
});
@6{

canvas.addEventListener("click", function () {
  if (!playing) {
    start();
  }
});
@}

function moveBoat() {
@3{
  // the boat stays still while the line is out
  if (hook.state !== "ready") {
    return;
  }
@}
  if (keys.ArrowLeft && boat.x > 40) {
    boat.x = boat.x - boat.speed;
  }
  if (keys.ArrowRight && boat.x < canvas.width - 40) {
    boat.x = boat.x + boat.speed;
  }
}
@}
@3{

// the hook does what its state says
function moveHook() {
  if (hook.state === "down") {
    hook.y = hook.y + 4;
    // at the sea bed, it turns round
    if (hook.y >= 330) {
      hook.state = "up";
    }
  } else if (hook.state === "up") {
    hook.y = hook.y - 3;
    // back at the boat, it is ready again
    if (hook.y <= 70) {
      hook.y = 70;
      hook.state = "ready";
@5{
      // a fish on the hook is landed
      if (hook.fish !== null) {
        score = score + hook.fish.points;
        hook.fish.gone = true;
        hook.fish = null;
      }
@}
    }
  }
}
@}
@4{

function moveFish() {
  for (const f of fish) {
@5{
    if (f.caught) {
      // a caught fish comes up with the hook
      f.x = boat.x;
      f.y = hook.y + 8;
    } else {
@}
@-5|    f.x = f.x + f.speed * f.dir;
@-5|    if (f.x < -40 || f.x > canvas.width + 40) {
@-5|      f.gone = true;
@-5|    }
@5|      f.x = f.x + f.speed * f.dir;
@5|      if (f.x < -40 || f.x > canvas.width + 40) {
@5|        f.gone = true;
@5|      }
@5|    }
  }
  fish = fish.filter(function (f) {
    return !f.gone;
  });
}
@}
@5{

// a hook on its way down catches the first fish it touches
function catchFish() {
  for (const f of fish) {
    const dx = f.x - boat.x;
    const dy = f.y - hook.y;
    if (hook.state === "down" && Math.sqrt(dx * dx + dy * dy) < f.size) {
      f.caught = true;
      hook.fish = f;
      hook.state = "up";
    }
  }
}
@}
@7{

function moveJellies() {
  for (const j of jellies) {
    // drift slowly across, and bob up and down
    j.x = j.x + 0.4;
    if (j.x > canvas.width + 20) {
      j.x = -20;
    }
    j.y = j.home + Math.sin(frames / 25 + j.phase) * 20;
    // a sting sends the hook back up, empty, and costs 2 points
    const dx = j.x - boat.x;
    const dy = j.y - hook.y;
    if (hook.state === "down" && Math.sqrt(dx * dx + dy * dy) < 20) {
      hook.state = "up";
      score = Math.max(0, score - 2);
    }
  }
}
@}
@6{

function start() {
  fish = [];
  frames = 0;
  score = 0;
  timeLeft = 60 * 60;
  boat.x = 240;
  hook.y = 70;
  hook.state = "ready";
  hook.fish = null;
  playing = true;
  loop();
}
@}
@2{

function loop() {
@4|  frames = frames + 1;
@6|  timeLeft = timeLeft - 1;
@4{
  if (frames % 40 === 0) {
    fish.push(newFish());
  }
@}
  moveBoat();
@3|  moveHook();
@4|  moveFish();
@7|  moveJellies();
@5|  catchFish();
  drawSea();
@7{
  for (const j of jellies) {
    drawJelly(j);
  }
@}
@4{
  for (const f of fish) {
    drawFish(f);
  }
@}
  drawBoat();
@3|  drawHook();
@5-6|  write("Score: " + score, canvas.width / 2, 22, 18, "#023047");
@6{
  write("Score: " + score + "   Time: " + Math.ceil(timeLeft / 60), canvas.width / 2, 22, 18, "#023047");
  if (timeLeft <= 0) {
    playing = false;
    write("Time's up!", canvas.width / 2, 170, 44, "white");
    write("You scored " + score, canvas.width / 2, 210, 24, "white");
    write("Click or press Space to play again", canvas.width / 2, 250, 18, "white");
    return;
  }
@}
  requestAnimationFrame(loop);
}
@}
@-2|
@-2|drawSea();
@-2|drawBoat();
@2-6|
@2-6|loop();
@6{

// the start screen
drawSea();
@7{
for (const j of jellies) {
  drawJelly(j);
}
@}
drawFish({ x: 150, y: 270, dir: 1, size: 20, colour: "coral" });
drawFish({ x: 330, y: 300, dir: -1, size: 12, colour: "gold" });
drawBoat();
write("Deep Sea Catch", canvas.width / 2, 160, 40, "white");
write("Click or press Space to start", canvas.width / 2, 200, 18, "white");
@}'''

DS_JS = staged.steps(DS, 7, where="games/deep-sea-catch")
DS_FILES = files(DS_HTML, DS_CSS, DS_JS)
DS_FIT = (480, 360, 156)
DS_H = 498

DAY8 = Project(
    8, "deep-sea-catch", "Deep Sea Catch",
    "Sail a little boat, drop your line and reel in the fish that swim by, but mind the jellyfish: as many points "
    "as you can in a minute.",
    "50 to 60 minutes",
    ["Fill shapes with a gradient", "Control a hook with a state machine: ready, down and up",
     "Flip a drawing round with `translate` and `scale`", "Count down the time left in a game"],
    [KEYBOARD, STUDIO, "Day 2, for the arrow keys"],
    [
        Step("Sea, sky and a boat",
             "Choose **Day 8: Deep Sea Catch** under **Games**. `drawSea` paints the sky, the sea and the sand as "
             "three rectangles. The sea is filled with a **gradient**: `createLinearGradient` makes a fill that "
             "fades from one colour to another, here from bright blue at the surface to dark blue at the bottom, "
             "so the sea looks deep. `drawBoat` draws a white cabin and a red hull with four corners.",
             files=DS_FILES[0], caption="A little red boat on a deep blue sea.", height=DS_H, fit=DS_FIT),
        Step("Set sail",
             "The arrow keys sail the boat, just like the ship in Meteor Dodge. `keys` remembers which keys are "
             "held down, and the game loop moves the boat while an arrow is held, but never past the edges.",
             files=DS_FILES[1], caption="Click the game, then sail with the arrow keys.", height=DS_H, fit=DS_FIT),
        Step("Drop the line",
             "The hook is always in one of three **states**, kept in `hook.state` as a word: `\"ready\"` at the "
             "boat, `\"down\"` while it sinks, and `\"up\"` while it is wound back in. Each frame, `moveHook` does "
             "what the state says. Three things change the state: Space drops a hook that is ready, the sea bed "
             "turns it round, and reaching the boat makes it ready again.\n\n"
             "This is a **state machine**, and games are full of them. The boat stays still while the line is "
             "out, so there is a choice to make: where to fish.",
             files=DS_FILES[2], caption="Press Space to drop the line, and watch it come back up.", height=DS_H,
             fit=DS_FIT,
             watch="A state must be spelt exactly the same everywhere: `\"down\"` and `\"Down\"` are different "
                   "words to JavaScript."),
        Step("Here come the fish",
             "Every 40 frames a fish swims in from one side, at a random depth, and three in ten are small, fast "
             "gold ones. Each fish has a `dir`: 1 if it swims right, and minus 1 if it swims left.\n\n"
             "`drawFish` draws every fish facing right, then flips the ones swimming left. `translate` moves the "
             "pen to the fish, so the fish can be drawn round the point 0, 0. Then `scale(f.dir, 1)` turns the "
             "drawing back to front when `dir` is minus 1. `save` and `restore` put the pen back as it was, ready "
             "for the next fish.",
             files=DS_FILES[3], caption="Fish of two kinds swim both ways.", height=DS_H, fit=DS_FIT),
        Step("Catch!",
             "While the hook is going down, `catchFish` finds the distance from the hook to every fish, by "
             "Pythagoras as in Balloon Pop. A fish that is close enough is caught: the hook turns round and the "
             "fish comes up with it. When the hook reaches the boat, the fish is landed: a coral fish scores 1 "
             "point, and a gold one 3. `write` takes a colour this time, because the score sits on the pale sky "
             "and later words sit on the dark sea.",
             files=DS_FILES[4], caption="Drop the hook just in front of a fish to catch it. Gold fish score 3.",
             height=DS_H, fit=DS_FIT),
        Step("Against the clock",
             "`timeLeft` counts down from 60 times 60 frames, which is a minute, and the time shown is that "
             "divided by 60, rounded up by `Math.ceil`. At 0 the loop shows the score and stops. Space now has two "
             "jobs: it starts a game, or drops the line during one. The game opens on a start screen, with two "
             "fish drawn by the same `drawFish`.",
             files=DS_FILES[5], caption="Click or press Space to start. How many points in a minute?",
             height=DS_H, fit=DS_FIT),
        Step("Jellyfish",
             "Three jellyfish drift slowly across and bob up and down. `Math.sin` makes the bobbing: as the "
             "frames count up, it goes smoothly from 0 up to 1, down to minus 1 and back again, over and over. "
             "Each jellyfish has its own `phase`, so they do not all bob together. A hook that touches one on its "
             "way down is stung: it comes back empty, and the sting costs 2 points.",
             files=DS_FILES[6], caption="The finished Deep Sea Catch. Steer clear of the jellyfish!",
             height=DS_H, fit=DS_FIT),
    ],
    ["The boat sails with the arrow keys, and stops at the edges.",
     "Space drops the line, which turns round at the sea bed, and the boat cannot move while the line is out.",
     "Fish swim both ways, each one facing the way it swims.",
     "A hook going down catches a fish, and landing it scores 1 point, or 3 for a gold one.",
     "The game lasts a minute, and a jellyfish sting sends the hook back empty and costs 2 points."],
    [Challenge("A rare prize",
               "Add a rare purple fish, worth 10 points, that is small and very fast.",
               hint="In `newFish`, after the gold fish, add one more `if` with `Math.random() < 0.05`, one in "
                    "twenty. Make the fish smaller and faster, give it the colour `\"orchid\"`, and set its "
                    "`points` to 10.",
               files={"script.js": change(DS_JS[-1], ('''    f.points = 3;
  }
''', '''    f.points = 3;
  }
  // one in twenty is a rare purple fish, worth 10 points
  if (Math.random() < 0.05) {
    f.size = 10;
    f.speed = f.speed + 3;
    f.colour = "orchid";
    f.points = 10;
  }
'''))}),
     Challenge("Extra time",
               "Make every gold fish you land add 3 seconds to the clock.",
               hint="Where a fish is landed in `moveHook`, check whether its `points` are 3. Three seconds is "
                    "3 times 60 frames, so add 180 to `timeLeft`.",
               files={"script.js": change(DS_JS[-1], ('''        score = score + hook.fish.points;
''', '''        score = score + hook.fish.points;
        // a gold fish adds 3 seconds
        if (hook.fish.points === 3) {
          timeLeft = timeLeft + 180;
        }
'''))}),
     Challenge("Shark!",
               "Add a shark that swims across now and then. If it touches the line, it bites through it: the hook "
               "and any fish on it are lost, and the hook is ready again.",
               hint="Draw the shark with `drawFish`, bigger and grey. The line runs from the boat, at 68, down to "
                    "`hook.y`, so the shark touches it when its x is close to `boat.x` and its y is between 68 and "
                    "`hook.y`. Then set the caught fish's `gone` to true, `hook.fish` to `null`, `hook.y` to 70 "
                    "and `hook.state` to `\"ready\"`.")],
    """
## Timing

1. 10 minutes: steps 1 and 2.
2. 15 minutes: step 3, the big idea. Draw the state machine on the board: three circles labelled ready, down and up, with arrows between them labelled Space, sea bed and boat.
3. 25 minutes: steps 4 to 7, then a high score table.

## Mistakes to look out for

1. The hook never comes back: a state is spelt differently in two places, such as `"up"` and `"Up"`.
2. Every fish faces right: `ctx.scale(f.dir, 1)` is missing, or `f.dir` is never set to `-1` for the fish that start on the right.
3. Everything after the first fish is drawn in the wrong place, or back to front: `ctx.restore()` is missing, so the pen is never put back.
4. The time shows a long decimal: it needs `Math.ceil`.

## Going further

State machines are everywhere: traffic lights, lifts, washing machines and the enemies in almost every game. Ask students to draw the state machine for a lift, with its states (waiting, going up, going down, doors open) and the events that move it from one to another.
""",
    words=[("gradient", "A fill that fades smoothly from one colour to another."),
           ("state machine", "Something that is always in one of a few states, and moves between them when certain "
                             "things happen."),
           ("translate", "Moving the point the pen draws from, so a shape can be drawn round 0, 0."),
           ("Math.sin", "Gives a number that goes smoothly up and down between 1 and minus 1, for bobbing and "
                        "waving.")],
    icon="i-timer")

# ------------------------------------------------------------ day 9: glow worm

GW_HTML = page("Glow Worm", CANVAS + "    <p>Click the game, then steer with the arrow keys.</p>\n")
GW_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #081c15;
  color: white;
}

canvas {
  border: 3px solid #2d6a4f;
  border-radius: 8px;
  max-width: 100%;
}"""

GW = '''// the canvas, and the pen that draws on it
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

// the garden is a grid of squares, 20 pixels each: 24 across and 18 down
const SIZE = 20;
const COLS = canvas.width / SIZE;
const ROWS = canvas.height / SIZE;

// the worm is a list of squares, head first
let worm = [{ x: 3, y: 9 }, { x: 2, y: 9 }, { x: 1, y: 9 }];
@2|let dir = { x: 1, y: 0 };
@3|let next = { x: 1, y: 0 };
const berry = { x: 16, y: 9 };
@2|let frames = 0;
@4|let score = 0;
@6|let best = 0;
@5|let playing = false;

function drawGarden() {
  for (let y = 0; y < ROWS; y++) {
    for (let x = 0; x < COLS; x++) {
      // a chequered lawn
      if ((x + y) % 2 === 0) {
        ctx.fillStyle = "#0b2b1e";
      } else {
        ctx.fillStyle = "#0f3524";
      }
      ctx.fillRect(x * SIZE, y * SIZE, SIZE, SIZE);
    }
  }
}

// a circle in the middle of the square at x, y
function dot(x, y, radius) {
  ctx.beginPath();
  ctx.arc(x * SIZE + SIZE / 2, y * SIZE + SIZE / 2, radius, 0, Math.PI * 2);
  ctx.fill();
}

function drawBerry() {
@7|  ctx.shadowColor = "#ff4d6d";
@7|  ctx.shadowBlur = 15;
  ctx.fillStyle = "#ff4d6d";
  dot(berry.x, berry.y, 7);
@7|  ctx.shadowBlur = 0;
}

function drawWorm() {
@7|  // everything drawn now glows, until shadowBlur is back to 0
@7|  ctx.shadowColor = "#9ef01a";
@7|  ctx.shadowBlur = 15;
  ctx.fillStyle = "#9ef01a";
  for (const part of worm) {
    dot(part.x, part.y, 9);
  }
@7{
  ctx.shadowBlur = 0;
  // the eyes: a little ahead of the middle of the head, one each side
  const head = worm[0];
  const ahead = { x: head.x * SIZE + SIZE / 2 + dir.x * 3, y: head.y * SIZE + SIZE / 2 + dir.y * 3 };
  ctx.fillStyle = "black";
  ctx.beginPath();
  ctx.arc(ahead.x + dir.y * 4, ahead.y + dir.x * 4, 2.5, 0, Math.PI * 2);
  ctx.fill();
  ctx.beginPath();
  ctx.arc(ahead.x - dir.y * 4, ahead.y - dir.x * 4, 2.5, 0, Math.PI * 2);
  ctx.fill();
@}
}
@4{

function write(text, x, y, size) {
  ctx.fillStyle = "white";
  ctx.font = "bold " + size + "px Arial";
  ctx.textAlign = "center";
  ctx.fillText(text, x, y);
}

// is part of the worm on the square at x, y?
function onWorm(x, y) {
  for (const part of worm) {
    if (part.x === x && part.y === y) {
      return true;
    }
  }
  return false;
}

// put the berry on a random square, but never on the worm
function placeBerry() {
  berry.x = Math.floor(Math.random() * COLS);
  berry.y = Math.floor(Math.random() * ROWS);
  while (onWorm(berry.x, berry.y)) {
    berry.x = Math.floor(Math.random() * COLS);
    berry.y = Math.floor(Math.random() * ROWS);
  }
}
@}
@5{

// is the square at x, y outside the garden, or part of the worm?
function crashed(x, y) {
  if (x < 0 || x >= COLS || y < 0 || y >= ROWS) {
    return true;
  }
  return onWorm(x, y);
}
@}
@2{

// one square on: a new head at the front, and the end of the tail goes
function move() {
@3|  dir = next;
  const head = { x: worm[0].x + dir.x, y: worm[0].y + dir.y };
@5{
  // a crash ends the game
  if (crashed(head.x, head.y)) {
    playing = false;
@6|    best = Math.max(best, score);
    return;
  }
@}
  worm.unshift(head);
@-4|  worm.pop();
@4{
  if (head.x === berry.x && head.y === berry.y) {
    // a berry! The tail stays, so the worm is one square longer
    score = score + 1;
    placeBerry();
  } else {
    worm.pop();
  }
@}
}
@}
@3{

document.addEventListener("keydown", function (event) {
  // the arrow keys must not scroll the page
@-5|  if (event.key.startsWith("Arrow")) {
@5|  if (event.key.startsWith("Arrow") || event.key === " ") {
    event.preventDefault();
  }
  // turn, but never straight back the way it came
  if (event.key === "ArrowUp" && dir.y === 0) {
    next = { x: 0, y: -1 };
  }
  if (event.key === "ArrowDown" && dir.y === 0) {
    next = { x: 0, y: 1 };
  }
  if (event.key === "ArrowLeft" && dir.x === 0) {
    next = { x: -1, y: 0 };
  }
  if (event.key === "ArrowRight" && dir.x === 0) {
    next = { x: 1, y: 0 };
  }
@5{
  if (event.key === " " && !playing) {
    start();
  }
@}
});
@}
@5{

canvas.addEventListener("click", function () {
  if (!playing) {
    start();
  }
});

function start() {
  worm = [{ x: 3, y: 9 }, { x: 2, y: 9 }, { x: 1, y: 9 }];
  dir = { x: 1, y: 0 };
  next = { x: 1, y: 0 };
  berry.x = 16;
  berry.y = 9;
  frames = 0;
  score = 0;
  playing = true;
  loop();
}
@}
@2{

function loop() {
  frames = frames + 1;
@-6|  if (frames % 10 === 0) {
@6|  // a move every 10 frames at first, and one frame less for every 3 berries
@6|  const gap = Math.max(4, 10 - Math.floor(score / 3));
@6|  if (frames % gap === 0) {
    move();
  }
  drawGarden();
  drawBerry();
  drawWorm();
@4-6|  write("Score: " + score, canvas.width / 2, 26, 20);
@6|  write("Score: " + score + "   Best: " + best, canvas.width / 2, 26, 20);
@5{
  if (!playing) {
    write("Game over!", canvas.width / 2, 110, 44);
    write("Click or press Space to play again", canvas.width / 2, 150, 18);
    return;
  }
@}
  requestAnimationFrame(loop);
}
@}
@-2|
@-2|drawGarden();
@-2|drawBerry();
@-2|drawWorm();
@2-5|
@2-5|loop();
@5{

// the start screen
drawGarden();
drawBerry();
drawWorm();
write("Glow Worm", canvas.width / 2, 110, 44);
write("Click or press Space to start", canvas.width / 2, 150, 18);
@}'''

GW_JS = staged.steps(GW, 7, where="games/glow-worm")
GW_FILES = files(GW_HTML, GW_CSS, GW_JS)
GW_FIT = (480, 360, 162)
GW_H = 504

GW_GOLD = change(
    GW_JS[-1],
    ("let best = 0;\n", "let best = 0;\n// a golden berry is worth 5, and grows the worm by 3\nlet golden = false;\nlet grow = 0;\n"),
    ('''  ctx.shadowColor = "#ff4d6d";
  ctx.shadowBlur = 15;
  ctx.fillStyle = "#ff4d6d";
''', '''  ctx.shadowColor = "#ff4d6d";
  ctx.shadowBlur = 15;
  ctx.fillStyle = "#ff4d6d";
  if (golden) {
    ctx.shadowColor = "gold";
    ctx.fillStyle = "gold";
  }
'''),
    ('''function placeBerry() {
''', '''function placeBerry() {
  // one berry in five is golden
  golden = Math.random() < 0.2;
'''),
    ('''    // a berry! The tail stays, so the worm is one square longer
    score = score + 1;
    placeBerry();
  } else {
    worm.pop();
  }''', '''    // a berry! The tail stays, so the worm is one square longer
    if (golden) {
      score = score + 5;
      grow = grow + 2;
    } else {
      score = score + 1;
    }
    placeBerry();
  } else if (grow > 0) {
    // still growing from a golden berry: the tail stays again
    grow = grow - 1;
  } else {
    worm.pop();
  }'''),
    ("  score = 0;\n  playing = true;\n", "  score = 0;\n  golden = false;\n  grow = 0;\n  playing = true;\n"))

DAY9 = Project(
    9, "glow-worm", "Glow Worm",
    "Steer a glowing worm round a garden at night, eating berries to grow longer and longer, without crashing "
    "into a wall or your own tail.",
    "45 to 60 minutes",
    ["Move a game in steps, every few frames", "Use a list as a queue: add at the front, take from the end",
     "Check whether a square is free before using it", "Make things glow with canvas shadows"],
    [KEYBOARD, STUDIO, "Day 5, for grids and loops inside loops"],
    [
        Step("The garden",
             "Choose **Day 9: Glow Worm** under **Games**. The garden is a grid of squares 20 pixels wide: the "
             "canvas's width divided by `SIZE` gives 24 squares across, and its height 18 down. Two loops, one "
             "inside the other, draw it as a chequered lawn, as Treasure Maze drew its maze.\n\n"
             "The worm is a **list of squares**, head first, and the berry is one square. `dot` draws a circle in "
             "the middle of any square, so drawing the worm is just a dot for every square in the list.",
             files=GW_FILES[0], caption="A worm three squares long, and a berry.", height=GW_H, fit=GW_FIT),
        Step("Crawl",
             "Every 10 frames the worm moves one square in its direction, `dir`. Moving a whole worm sounds "
             "hard, but it takes just two changes to the list. `unshift` adds a new head at the front, one square "
             "on from the old head, and `pop` takes the last square off the end of the tail. Every square in "
             "between stays exactly where it is.\n\n"
             "A list used like this, with squares joining at one end and leaving from the other in the order they "
             "joined, is a **queue**.",
             files=GW_FILES[1], caption="The worm crawls to the right, and off the edge, for now.", height=GW_H,
             fit=GW_FIT),
        Step("Steer",
             "The arrow keys set `next`, the way to go at the next move, and `move` copies it into `dir` just "
             "before moving. A worm must never turn straight back into itself, so Up and Down only work while it "
             "is going sideways, when `dir.y` is 0, and Left and Right only while it is going up or down. On a "
             "canvas, up is minus 1, because y counts down from the top.",
             files=GW_FILES[2], caption="Click the game, then steer with the arrow keys.", height=GW_H,
             fit=GW_FIT,
             tip="`dir` only changes when the worm moves, so two quick presses between moves, such as Up then "
                 "Left, cannot turn it right round."),
        Step("Berries",
             "When the new head lands on the berry, the score goes up and the tail is not popped this time, so "
             "the worm is one square longer. `placeBerry` puts the berry on a random square, and keeps trying "
             "again while that square is part of the worm. `onWorm` checks every square of the worm in turn, and "
             "`write`, as in Balloon Pop, shows the score at the top.",
             files=GW_FILES[3], caption="Eat the berries to grow.", height=GW_H, fit=GW_FIT),
        Step("Crash!",
             "Before the head moves, `crashed` checks the square it is moving into. Outside the garden, or part "
             "of the worm itself, and the game is over. The game now opens on a start screen, and Space or a "
             "click starts it, with `start` putting the worm and the berry back where they began.",
             files=GW_FILES[4], caption="Hit a wall or your own tail, and it is game over.", height=GW_H,
             fit=GW_FIT,
             watch="`worm` is made with `let`, not `const`, because `start` puts a whole new worm in it."),
        Step("Faster and faster",
             "The gap between moves shrinks as the score grows: 10 frames, take away 1 for every 3 berries, but "
             "never less than 4. `best` keeps your best score.",
             files=GW_FILES[5], caption="The worm speeds up as it grows.", height=GW_H, fit=GW_FIT),
        Step("Glow in the dark",
             "Canvas shadows make things glow. `shadowColor` and `shadowBlur` blur a halo of colour round "
             "everything drawn after them, until `shadowBlur` is set back to 0.\n\n"
             "The eyes sit a little ahead of the middle of the head, one on each side. Swapping `dir.x` and "
             "`dir.y` gives a direction at right angles to the way the worm is going, and that is where its sides "
             "are.",
             files=GW_FILES[6], caption="The finished Glow Worm. How long can you grow?", height=GW_H, fit=GW_FIT),
    ],
    ["The worm moves one square at a time, and the arrow keys steer it.",
     "Pressing the opposite way does nothing: the worm never turns back into itself.",
     "Eating a berry makes the worm one square longer, and the new berry is never on the worm.",
     "Hitting a wall or the worm's own body ends the game, and Space or a click starts a new one.",
     "The worm speeds up as the score grows, and the best score is kept."],
    [Challenge("Wrap round",
               "Make the worm come back on the other side when it goes off an edge, instead of crashing.",
               hint="In `move`, before the crash check, change the new head: if `head.x` is below 0 it becomes "
                    "`COLS - 1`, and if it is `COLS` it becomes 0. Do the same for `head.y` with `ROWS`. Only "
                    "the worm itself can end the game now.",
               files={"script.js": change(GW_JS[-1], ('''  const head = { x: worm[0].x + dir.x, y: worm[0].y + dir.y };
''', '''  const head = { x: worm[0].x + dir.x, y: worm[0].y + dir.y };
  // off one edge, and back on the other
  if (head.x < 0) {
    head.x = COLS - 1;
  }
  if (head.x >= COLS) {
    head.x = 0;
  }
  if (head.y < 0) {
    head.y = ROWS - 1;
  }
  if (head.y >= ROWS) {
    head.y = 0;
  }
'''))}),
     Challenge("Golden berries",
               "Make one berry in five golden: worth 5 points, and it makes the worm 3 squares longer.",
               hint="Keep `golden`, true or false, and set it in `placeBerry` with `Math.random() < 0.2`. Draw a "
                    "golden berry in gold. To grow by more than one, keep a `grow` count: eating a golden berry "
                    "adds 2 to it, and while it is above 0, a move takes 1 off it instead of popping the tail.",
               files={"script.js": GW_GOLD}),
     Challenge("Rocks",
               "Put five rocks in the garden for the worm to avoid.",
               hint="Keep the rocks in a list of squares, like the worm, and draw each as a grey dot. `crashed` "
                    "should also check the rocks, and `placeBerry` should keep trying while the berry lands on a "
                    "rock as well as on the worm.")],
    """
## Timing

1. 10 minutes: step 1.
2. 20 minutes: steps 2 and 3. The queue is the big idea. Line up four students as a worm, then move it: a new head joins at the front and the last student goes back to their seat. Nobody else moves at all!
3. 20 minutes: steps 4 to 7, then a best score challenge.

## Mistakes to look out for

1. The worm stretches longer and longer without eating: `worm.pop()` is missing.
2. The worm turns back into itself and the game ends at once: the turn checks look at `next` instead of `dir`, or are missing.
3. *Assignment to constant variable* when a game starts: `worm` was made with `const`.
4. The worm crashes one square before the right wall, or goes one square past it: the check must be `x >= COLS`, because the squares are numbered 0 to 23.

## Going further

Queues are everywhere in computing: documents waiting for a printer, messages waiting to be sent and key presses waiting to be read all join a queue and leave it in order, first in, first out. The worm is a queue too: its oldest square, the end of the tail, is always the first to go.
""",
    words=[("queue", "A list that things join at one end and leave from the other, in the order they joined."),
           ("unshift", "Adds something to the front of a list."),
           ("pop", "Takes the last thing off the end of a list."),
           ("shadow", "A blurred halo of colour round what is drawn, set with `shadowColor` and `shadowBlur`.")],
    icon="i-route")

# ---------------------------------------------------------- day 10: four in a row

FR_HTML = page("Four in a Row", CANVAS + '    <p id="message">Pink to play.</p>\n')
FR_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #240046;
  color: white;
}

canvas {
  max-width: 100%;
  cursor: pointer;
}

#message {
  font-size: 20px;
  font-weight: bold;
}"""

FR = '''// the canvas, and the pen that draws on it
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
@3|const message = document.getElementById("message");

// 7 columns and 6 rows of holes, each in a square 50 pixels wide
const COLS = 7;
const ROWS = 6;
const SIZE = 50;
const LEFT = 65;
const TOP = 50;
@2{
// the colours of an empty hole, a pink counter and a blue counter
const colours = ["#240046", "#ff70a6", "#70d6ff"];
@}
@3|const names = ["", "Pink", "Blue"];
@2{

// the board: 0 for an empty hole, 1 for pink and 2 for blue
let grid = [];
@}
@3|let player = 1;
@4|let mouseX = 240;
@5|let over = false;
@6|let moves = 0;
@7|let falling = null;
@2{

// an empty board: 6 rows, each a list of 7 zeros
function newGrid() {
  grid = [];
  for (let r = 0; r < ROWS; r++) {
    const row = [];
    for (let c = 0; c < COLS; c++) {
      row.push(0);
    }
    grid.push(row);
  }
}
@}

function drawCounter(x, y, colour) {
  ctx.fillStyle = colour;
  ctx.beginPath();
  ctx.arc(x, y, 20, 0, Math.PI * 2);
  ctx.fill();
}

function drawBoard() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "#7b2cbf";
  ctx.fillRect(LEFT - 10, TOP - 5, COLS * SIZE + 20, ROWS * SIZE + 10);
  // a hole in every square: r counts the rows down, c the columns across
  for (let r = 0; r < ROWS; r++) {
    for (let c = 0; c < COLS; c++) {
@-2|      drawCounter(LEFT + c * SIZE + SIZE / 2, TOP + r * SIZE + SIZE / 2, "#240046");
@2|      drawCounter(LEFT + c * SIZE + SIZE / 2, TOP + r * SIZE + SIZE / 2, colours[grid[r][c]]);
    }
  }
}
@3{

// the column at x on the canvas: below 0 or above 6 is off the board
function columnAt(x) {
  return Math.floor((x - LEFT) / SIZE);
}

// the lowest empty row in a column, or -1 if the column is full
function lowestEmpty(col) {
  for (let r = ROWS - 1; r >= 0; r--) {
    if (grid[r][col] === 0) {
      return r;
    }
  }
  return -1;
}

// where the mouse is across the canvas, in the canvas's own pixels
function mouseIn(event) {
  const box = canvas.getBoundingClientRect();
  return (event.clientX - box.left) * canvas.width / box.width;
}
@}
@5{

// count the player's counters in a line from row, col, going one way
function count(row, col, dr, dc) {
  let n = 0;
  let r = row + dr;
  let c = col + dc;
  while (r >= 0 && r < ROWS && c >= 0 && c < COLS && grid[r][c] === player) {
    n = n + 1;
    r = r + dr;
    c = c + dc;
  }
  return n;
}

// does the counter at row, col make four in a row, in any direction?
function isWin(row, col) {
  // across, down, and the two diagonals
  const ways = [[0, 1], [1, 0], [1, 1], [1, -1]];
  for (const w of ways) {
    // the counter itself, and its line both ways
    const line = 1 + count(row, col, w[0], w[1]) + count(row, col, -w[0], -w[1]);
    if (line >= 4) {
      return true;
    }
  }
  return false;
}
@}
@3{

// a counter lands in the grid
function land(row, col) {
  grid[row][col] = player;
@6|  moves = moves + 1;
@5{
  if (isWin(row, col)) {
@-6|    message.textContent = names[player] + " wins!";
@6|    message.textContent = names[player] + " wins! Click to play again.";
    over = true;
    return;
  }
@}
@6{
  if (moves === ROWS * COLS) {
    message.textContent = "A draw! Click to play again.";
    over = true;
    return;
  }
@}
  // the other player's turn: 3 take away 1 is 2, and 3 take away 2 is 1
  player = 3 - player;
  message.textContent = names[player] + " to play.";
}
@}
@6{

function restart() {
  newGrid();
  player = 1;
  moves = 0;
  over = false;
  message.textContent = "Pink to play.";
}
@}
@3{

canvas.addEventListener("click", function (event) {
@6{
  if (over) {
    restart();
    return;
  }
@}
@5-6|  if (over) {
@5-6|    return;
@5-6|  }
@7{
  if (falling !== null) {
    return;
  }
@}
  const col = columnAt(mouseIn(event));
  if (col < 0 || col >= COLS) {
    return;
  }
  const row = lowestEmpty(col);
  if (row === -1) {
    return;
  }
@-7|  land(row, col);
@-4|  drawBoard();
@7|  // it starts falling from above the board
@7|  falling = { row: row, col: col, y: TOP - 25, speed: 0 };
});
@}
@4{

canvas.addEventListener("mousemove", function (event) {
  mouseX = mouseIn(event);
});

function loop() {
@7{
  if (falling !== null) {
    // it falls faster and faster, as in Gem Jumper
    falling.speed = falling.speed + 1.2;
    falling.y = falling.y + falling.speed;
    // until it reaches the middle of its hole
    if (falling.y >= TOP + falling.row * SIZE + SIZE / 2) {
      land(falling.row, falling.col);
      falling = null;
    }
  }
@}
  drawBoard();
@7{
  if (falling !== null) {
    drawCounter(LEFT + falling.col * SIZE + SIZE / 2, falling.y, colours[player]);
  }
@}
  // the next counter waits over the column the mouse is over
  const col = columnAt(mouseX);
@-5|  if (col >= 0 && col < COLS) {
@5-7|  if (!over && col >= 0 && col < COLS) {
@7|  if (falling === null && !over && col >= 0 && col < COLS) {
    drawCounter(LEFT + col * SIZE + SIZE / 2, TOP - 25, colours[player]);
  }
  requestAnimationFrame(loop);
}
@}

@2|newGrid();
@2-3|// two counters, to test the drawing
@2-3|grid[5][3] = 1;
@2-3|grid[4][3] = 2;
@-4|drawBoard();
@4|loop();'''

FR_JS = staged.steps(FR, 7, where="games/four-in-a-row")
FR_FILES = files(FR_HTML, FR_CSS, FR_JS)
FR_FIT = (480, 360, 151)
FR_H = 511

DAY10 = Project(
    10, "four-in-a-row", "Four in a Row",
    "A board game for two: take turns to drop counters into the columns, and be the first to get four in a row "
    "across, down or on a slant.",
    "50 to 60 minutes",
    ["Keep a board in a list of lists", "Find the lowest empty hole in a column",
     "Check for four in a row in every direction", "Take turns between two players"],
    [BROWSER, STUDIO, "A friend to play against", "Day 5, for grids and loops inside loops"],
    [
        Step("The board",
             "Choose **Day 10: Four in a Row** under **Games**. Two players share one computer and take turns. "
             "`drawBoard` draws a purple board, then a hole in every square: two loops, one inside the other, as "
             "in Treasure Maze, with `r` counting the rows and `c` the columns. A hole is just a circle the "
             "colour of the page behind. The message under the board will say whose turn it is.",
             files=FR_FILES[0], caption="An empty board: 7 columns and 6 rows of holes.", height=FR_H, fit=FR_FIT),
        Step("A board in memory",
             "The game must remember every hole, so `grid` holds the board as a **list of lists**: 6 rows, each a "
             "list of 7 numbers, where 0 is an empty hole, 1 a pink counter and 2 a blue one. `grid[5][3]` is "
             "row 5, the bottom row, and column 3, the middle one: both count from 0.\n\n"
             "The numbers are also places in the `colours` list, so `colours[grid[r][c]]` is the right colour "
             "for every hole: the page's colour for 0, pink for 1 and blue for 2. Two counters are put in by "
             "hand, to test it.",
             files=FR_FILES[1], caption="Two test counters, drawn from the grid.", height=FR_H, fit=FR_FIT,
             watch="It is `grid[r][c]`: the row first, then the column."),
        Step("Drop a counter",
             "A click finds its column from the mouse's x: take away the board's left edge, then divide by the "
             "width of a column. `lowestEmpty` looks up the column from the bottom row and gives the first empty "
             "row it finds, or minus 1 if the column is full. `land` puts the counter there.\n\n"
             "Then it is the other player's turn. `player = 3 - player` turns 1 into 2 and 2 into 1, and the "
             "message under the board says whose turn it is.",
             files=FR_FILES[2], caption="Click a column to drop a counter. Pink and blue take turns.", height=FR_H,
             fit=FR_FIT),
        Step("Whose turn?",
             "A game loop now draws the board every frame, with the next counter waiting above the column the "
             "mouse is over, in the colour of the player whose turn it is. `mouseX` remembers where the mouse "
             "last moved.",
             files=FR_FILES[3], caption="The next counter follows the mouse.", height=FR_H, fit=FR_FIT),
        Step("Four in a row!",
             "After every counter, `isWin` looks along the four lines through it: across, down and the two "
             "diagonals. Each line is a direction: a step in rows and a step in columns. `[0, 1]` goes across, "
             "`[1, 0]` down, and `[1, 1]` and `[1, -1]` go along the diagonals.\n\n"
             "`count` walks from the new counter one way along a line, counting the player's counters until it "
             "meets something else or the edge. Then the line is counted the other way too. The counter itself, "
             "plus both ways, making 4 or more is a win, and the game is over.",
             files=FR_FILES[4], caption="Get four in a row in any direction to win.", height=FR_H, fit=FR_FIT),
        Step("A draw, and play again",
             "`moves` counts the counters. When all 42 holes are full and nobody has won, it is a draw. Once the "
             "game is over, a click calls `restart`, which empties the grid for a new game, with pink to start.",
             files=FR_FILES[5], caption="Fill the board with no winner, and it is a draw. Click to play again.",
             height=FR_H, fit=FR_FIT),
        Step("Let them fall",
             "A counter now falls into place instead of just appearing there. `falling` holds the counter on its "
             "way down: its row and column, its y and its speed. The speed grows a little every frame, just like "
             "the gravity in Gem Jumper, and when the counter reaches the middle of its hole, it lands. Clicks "
             "are ignored while a counter falls, so nobody can drop two at once.",
             files=FR_FILES[6], caption="The finished Four in a Row. Challenge a friend!", height=FR_H, fit=FR_FIT),
    ],
    ["Clicking a column drops a counter into its lowest empty hole.",
     "Pink and blue take turns, and the next counter follows the mouse.",
     "A full column takes no more counters.",
     "Four in a row across, down or diagonally wins, and the message says who won.",
     "A full board with no winner is a draw, and a click then starts a new game."],
    [Challenge("Take turns to start",
               "Pink always starts, which is not fair. Make the players take turns to start each new game.",
               hint="Keep `starter`, the player who started the last game. In `restart`, change it with "
                    "`starter = 3 - starter`, as for turns, then set `player` to `starter`, and use "
                    "`names[player]` in the message.",
               files={"script.js": change(FR_JS[-1], ("let player = 1;\n", "let player = 1;\nlet starter = 1;\n"),
                                          ("  player = 1;\n", "  // the other player starts this time\n"
                                                              "  starter = 3 - starter;\n  player = starter;\n"),
                                          ('  message.textContent = "Pink to play.";\n',
                                           '  message.textContent = names[player] + " to play.";\n'))}),
     Challenge("Show the winning line",
               "Draw a white ring round the four counters that won.",
               hint="When `count` finds a counter in the line, it can also push its row and column into a list. "
                    "In `isWin`, start the list with the new counter, and keep it in a variable such as `winners` "
                    "when the line is long enough. `drawBoard` then draws a white ring, with `stroke`, round "
                    "every hole in `winners`."),
     Challenge("Play the computer",
               "Make blue a computer player.",
               hint="When it is blue's turn, try every column in turn: put a blue counter in its lowest empty "
                    "hole, check `isWin`, then take it out again. If one wins, play it. If not, try pink's "
                    "counters the same way, to block a win. Otherwise, choose a column at random.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Draw the grid on the board as a table with its rows and columns numbered from 0, and ask what `grid[5][3]` and `grid[0][6]` are.
2. 15 minutes: steps 3 and 4.
3. 25 minutes: steps 5 to 7. Before step 5, ask how students would check for a win by hand, and draw the four directions as arrows from one counter.

## Mistakes to look out for

1. Counters stack from the top of the board, not the bottom: `lowestEmpty` counts up from row 0 instead of down from `ROWS - 1`.
2. `grid[c][r]` instead of `grid[r][c]`: the row comes first.
3. Three in a row wins, or five are needed: the `1 +` for the counter itself is missing or counted twice.
4. *TypeError: Cannot read properties of undefined*: `count` has looked outside the grid. In the `while`, the checks on `r` and `c` must come before `grid[r][c]`, so the grid is only read once they are known to be inside it.

## Going further

The third challenge, a computer player, is a good one to finish on. A player that wins when it can, blocks when it must and otherwise picks at random is surprisingly hard to beat. Real game programs go much further, trying every move several turns ahead, which is where game AI begins.
""",
    words=[("list of lists", "A list whose items are lists: here, 6 rows of 7 holes. It is also called a two "
                             "dimensional array."),
           ("direction", "A step in rows and a step in columns, such as `[1, 1]` for down and to the right."),
           ("diagonal", "A line that goes across and down at the same time."),
           ("turn", "Whose go it is: `player` is 1 for pink, or 2 for blue.")],
    result=Browser("", "Four in a Row, part way through a game", files=picture_only(FR_FILES[-1], """grid[5][2] = 1;
grid[5][3] = 2;
grid[5][4] = 1;
grid[4][3] = 1;
grid[4][2] = 2;
moves = 5;
player = 2;
message.textContent = "Blue to play.";"""), height=FR_H, fit=FR_FIT),
    icon="i-trophy")

# ----------------------------------------------------------- day 11: sky bounce

SB_HTML = page("Sky Bounce", '    <canvas id="game" width="360" height="480"></canvas>\n'
                             "    <p>Click the game, then steer with the arrow keys.</p>\n")
SB_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #023e8a;
  color: white;
}

canvas {
  background: linear-gradient(#48cae4, #caf0f8);
  border-radius: 12px;
  max-width: 100%;
}"""

SB = '''// the canvas, and the pen that draws on it
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

@2|const GRAVITY = 0.35;
@2|const BOUNCE = -10;
@6|const SPRING = -16;
@3|const keys = {};
// the player starts standing on the bottom cloud
const player = { x: 180, y: 424, vx: 0, vy: 0, size: 16 };
let clouds = [];
@4|let height = 0;
@5|let best = 0;
@5|let playing = false;

// a filled circle
function circle(x, y, r) {
  ctx.beginPath();
  ctx.arc(x, y, r, 0, Math.PI * 2);
  ctx.fill();
}

// a new cloud at height y, somewhere across the sky
function addCloud(y) {
@-7|  const w = 70;
@7|  // higher up, the clouds are narrower, down to 45 pixels
@7|  const w = Math.max(45, 70 - height / 200);
@-6|  const c = { x: Math.random() * (canvas.width - w), y: y, w: w };
@6-7|  const c = { x: Math.random() * (canvas.width - w), y: y, w: w, spring: Math.random() < 0.15 };
@7{
  const c = { x: Math.random() * (canvas.width - w), y: y, w: w, spring: Math.random() < 0.15, dx: 0 };
  // above a height of 200, 4 clouds in 10 slide from side to side
  if (height > 2000 && Math.random() < 0.4) {
    c.dx = 1.5;
  }
@}
  clouds.push(c);
}

// a wide cloud to start on, then one every 80 pixels up the sky
function makeClouds() {
@-6|  clouds = [{ x: 120, y: 440, w: 120 }];
@6-7|  clouds = [{ x: 120, y: 440, w: 120, spring: false }];
@7|  clouds = [{ x: 120, y: 440, w: 120, spring: false, dx: 0 }];
  for (let y = 360; y > 0; y = y - 80) {
    addCloud(y);
  }
}

function drawCloud(c) {
  // a flat bottom with round ends, and two puffs on top
  ctx.fillStyle = "white";
  ctx.fillRect(c.x + 8, c.y, c.w - 16, 16);
  circle(c.x + 8, c.y + 8, 8);
  circle(c.x + c.w - 8, c.y + 8, 8);
  circle(c.x + c.w / 3, c.y + 4, 9);
  circle(c.x + c.w * 2 / 3, c.y + 4, 9);
@6{
  // a spring: a zigzag with a red pad on top
  if (c.spring) {
    const sx = c.x + c.w / 2;
    ctx.strokeStyle = "#6c757d";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(sx - 6, c.y);
    ctx.lineTo(sx + 6, c.y - 4);
    ctx.lineTo(sx - 6, c.y - 8);
    ctx.lineTo(sx + 6, c.y - 12);
    ctx.stroke();
    ctx.fillStyle = "#e63946";
    ctx.fillRect(sx - 9, c.y - 16, 18, 5);
  }
@}
}

function drawPlayer() {
  // a round, pink blob with big eyes
  ctx.fillStyle = "#ef476f";
  circle(player.x, player.y, player.size);
  ctx.fillStyle = "white";
  circle(player.x - 6, player.y - 4, 5);
  circle(player.x + 6, player.y - 4, 5);
  ctx.fillStyle = "black";
@-3|  circle(player.x - 6, player.y - 4, 2.5);
@-3|  circle(player.x + 6, player.y - 4, 2.5);
@3|  // the eyes look the way it is moving
@3|  circle(player.x - 6 + player.vx / 2, player.y - 4, 2.5);
@3|  circle(player.x + 6 + player.vx / 2, player.y - 4, 2.5);
}
@4{

function write(text, x, y, size) {
  ctx.fillStyle = "#023e8a";
  ctx.font = "bold " + size + "px Arial";
  ctx.textAlign = "center";
  ctx.fillText(text, x, y);
}
@}
@5{

// a pale band across the sky, so the words on it are easy to read
function band() {
  ctx.fillStyle = "rgba(255, 255, 255, 0.7)";
  ctx.fillRect(0, 170, canvas.width, 100);
}
@}
@3{

document.addEventListener("keydown", function (event) {
  keys[event.key] = true;
@-5|  if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
@5|  if (event.key === "ArrowLeft" || event.key === "ArrowRight" || event.key === " ") {
    event.preventDefault();
  }
@5{
  if (event.key === " " && !playing) {
    start();
  }
@}
});

document.addEventListener("keyup", function (event) {
  keys[event.key] = false;
});
@}
@5{

canvas.addEventListener("click", function () {
  if (!playing) {
    start();
  }
});

function start() {
  player.x = 180;
  player.y = 424;
  player.vx = 0;
  player.vy = 0;
  height = 0;
  makeClouds();
  playing = true;
  loop();
}
@}
@2{

function movePlayer() {
@3{
  // steer with the arrow keys
  player.vx = 0;
  if (keys.ArrowLeft) {
    player.vx = -4;
  }
  if (keys.ArrowRight) {
    player.vx = 4;
  }
  player.x = player.x + player.vx;
  // off one side, and back on the other
  if (player.x < 0) {
    player.x = canvas.width;
  }
  if (player.x > canvas.width) {
    player.x = 0;
  }
@}
  // gravity, as in Gem Jumper
  const oldBottom = player.y + player.size;
  player.vy = player.vy + GRAVITY;
  player.y = player.y + player.vy;
  // landing on a cloud while falling bounces straight back up
  if (player.vy > 0) {
    for (const c of clouds) {
      const bottom = player.y + player.size;
      if (oldBottom <= c.y && bottom >= c.y && player.x > c.x && player.x < c.x + c.w) {
        player.y = c.y - player.size;
@-6|        player.vy = BOUNCE;
@6{
        if (c.spring) {
          player.vy = SPRING;
        } else {
          player.vy = BOUNCE;
        }
@}
      }
    }
  }
}
@}
@4{

function scrollSky() {
  // above the middle, the clouds move down instead of the player moving up
  if (player.y < 240) {
    const shift = 240 - player.y;
    player.y = 240;
    height = height + shift;
    for (const c of clouds) {
      c.y = c.y + shift;
    }
  }
  // clouds that drop off the bottom are thrown away
  clouds = clouds.filter(function (c) {
    return c.y < canvas.height;
  });
  // the highest cloud is the last in the list: add more above it
  while (clouds[clouds.length - 1].y > 0) {
@-7|    addCloud(clouds[clouds.length - 1].y - 80);
@7|    // the gaps grow from 80 pixels to 120 as you climb
@7|    addCloud(clouds[clouds.length - 1].y - Math.min(120, 80 + height / 100));
  }
}
@}
@7{

// moving clouds slide across, and turn round at the edges
function moveClouds() {
  for (const c of clouds) {
    c.x = c.x + c.dx;
    if (c.x < 0 || c.x + c.w > canvas.width) {
      c.dx = -c.dx;
    }
  }
}
@}
@2{

function loop() {
  movePlayer();
@4|  scrollSky();
@7|  moveClouds();
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  for (const c of clouds) {
    drawCloud(c);
  }
  drawPlayer();
@4-5|  write("Height: " + Math.floor(height / 10), canvas.width / 2, 34, 22);
@5{
  write("Height: " + Math.floor(height / 10) + "   Best: " + best, canvas.width / 2, 34, 22);
  // falling off the bottom ends the game
  if (player.y > canvas.height + player.size) {
    playing = false;
    best = Math.max(best, Math.floor(height / 10));
    band();
    write("Game over!", canvas.width / 2, 210, 40);
    write("Click or press Space to play again", canvas.width / 2, 250, 16);
    return;
  }
@}
  requestAnimationFrame(loop);
}
@}

makeClouds();
@-2|for (const c of clouds) {
@-2|  drawCloud(c);
@-2|}
@-2|drawPlayer();
@2-5|loop();
@5{

// the start screen
for (const c of clouds) {
  drawCloud(c);
}
drawPlayer();
band();
write("Sky Bounce", canvas.width / 2, 210, 40);
write("Click or press Space to start", canvas.width / 2, 250, 18);
@}'''

SB_JS = staged.steps(SB, 7, where="games/sky-bounce")
SB_FILES = files(SB_HTML, SB_CSS, SB_JS)
SB_FIT = (360, 480, 158)
SB_H = 618

DAY11 = Project(
    11, "sky-bounce", "Sky Bounce",
    "Bounce from cloud to cloud and climb as high as you can, in an endless sky with springs and sliding clouds. "
    "Just don't fall!",
    "50 to 60 minutes",
    ["Scroll the world as the player climbs", "Wrap round from one side of the screen to the other",
     "Make a level that never ends, while the game is played", "Reuse gravity and landing from Gem Jumper"],
    [KEYBOARD, STUDIO, "Day 6, for gravity and landing on platforms"],
    [
        Step("Clouds in the sky",
             "Choose **Day 11: Sky Bounce** under **Games**. This canvas is tall and thin, 360 by 480, because "
             "the game goes up. The sky is a CSS gradient behind the canvas, so the script only has to draw the "
             "clouds and the player.\n\n"
             "`makeClouds` puts a wide cloud at the bottom, then one every 80 pixels up the sky, each at a random "
             "place across: `addCloud` makes one cloud and adds it to the list. The player is a round blob, "
             "standing on the bottom cloud.",
             files=SB_FILES[0], caption="Clouds up the sky, and the blob on the bottom one.", height=SB_H,
             fit=SB_FIT),
        Step("Bounce!",
             "Gravity pulls the blob down, as in Gem Jumper: its fall speed, `vy`, grows a little every frame. The "
             "landing check is Gem Jumper's too: if the blob's bottom was above a cloud last frame and is level "
             "with it or below it now, while the blob is across the cloud, it has landed.\n\n"
             "Here, landing does not stop the blob: it bounces straight back up, with `vy` set to `BOUNCE`. "
             "Clouds are only checked while the blob is falling, so it jumps up through them from below.",
             files=SB_FILES[1], caption="The blob bounces, and lands on any cloud it falls onto.", height=SB_H,
             fit=SB_FIT),
        Step("Steer, and wrap round",
             "The arrow keys steer, as in Meteor Dodge, and the eyes look the way the blob is moving. Going off "
             "one side of the screen brings the blob back on the other: below 0, it jumps to the right edge, and "
             "past the right edge, it jumps to 0. This is called **wrapping**.",
             files=SB_FILES[2], caption="Click the game, then steer the blob from cloud to cloud.", height=SB_H,
             fit=SB_FIT),
        Step("Climb!",
             "Now the screen follows the climb. In `scrollSky`, when the blob rises above the middle of the "
             "screen, it stays there, and every cloud moves down by the same amount instead: the world "
             "**scrolls**. `height` adds up every move, so it is how far the blob has climbed.\n\n"
             "Clouds that drop off the bottom are thrown away. The highest cloud is always the last one in the "
             "list, and while it is still below the top of the screen, a new one is added 80 pixels above it. The "
             "clouds never run out.",
             files=SB_FILES[3], caption="Climb, and the clouds scroll down to meet you.", height=SB_H, fit=SB_FIT,
             watch="New clouds must go above the highest one, `- 80`. With `+ 80`, the `while` loop never ends "
                   "and the page freezes."),
        Step("Don't fall",
             "Falling off the bottom ends the game, and `best` keeps the best height. The game now opens on a "
             "start screen, and Space or a click starts it: `start` puts the blob back on the bottom cloud and "
             "makes a new sky. `band` paints a pale band behind the words, in white you can see through, so they "
             "are easy to read over the clouds.",
             files=SB_FILES[4], caption="Fall off the bottom, and it is game over.", height=SB_H, fit=SB_FIT),
        Step("Springs",
             "Some clouds, 15 in every 100, have a spring. Landing on one bounces the blob up at a speed of 16 "
             "instead of 10. That takes it more than twice as high, because the height of a bounce grows with "
             "the square of its speed.",
             files=SB_FILES[5], caption="Land on a spring for a giant bounce.", height=SB_H, fit=SB_FIT),
        Step("Higher is harder",
             "The higher you climb, the harder it gets. The gaps between clouds grow from 80 pixels to 120, the "
             "clouds shrink from 70 pixels wide to 45, and once the height reaches 200, 4 clouds in 10 slide "
             "from side to side, turning round at the edges.",
             files=SB_FILES[6], caption="The finished Sky Bounce. How high can you go?", height=SB_H, fit=SB_FIT),
    ],
    ["The blob bounces whenever it lands on a cloud, and passes up through clouds from below.",
     "The arrow keys steer, and going off one side brings the blob back on the other.",
     "Climbing above the middle scrolls the clouds down, and new clouds keep appearing at the top.",
     "Falling off the bottom ends the game, and the best height is kept.",
     "Springs bounce much higher, and higher up the gaps grow and some clouds slide."],
    [Challenge("Breaking clouds",
               "Make some clouds grey and weak: they break the moment you bounce on them.",
               hint="Give each new cloud `weak: Math.random() < 0.2`, and draw weak clouds grey. When the blob "
                    "lands on a weak cloud, it still bounces, but the cloud gets `gone: true`. In `scrollSky`, "
                    "throw away gone clouds along with the ones below the screen.",
               files={"script.js": change(
                   SB_JS[-1],
                   ("spring: Math.random() < 0.15, dx: 0 };\n",
                    "spring: Math.random() < 0.15, dx: 0, weak: Math.random() < 0.2 };\n"),
                   ("  ctx.fillStyle = \"white\";\n  ctx.fillRect(c.x + 8, c.y, c.w - 16, 16);\n",
                    "  ctx.fillStyle = \"white\";\n  // a weak cloud is grey\n  if (c.weak) {\n"
                    "    ctx.fillStyle = \"#adb5bd\";\n  }\n  ctx.fillRect(c.x + 8, c.y, c.w - 16, 16);\n"),
                   ("        player.y = c.y - player.size;\n",
                    "        player.y = c.y - player.size;\n        // a weak cloud breaks\n        if (c.weak) {\n"
                    "          c.gone = true;\n        }\n"),
                   ("    return c.y < canvas.height;\n", "    return c.y < canvas.height && !c.gone;\n"))}),
     Challenge("Night falls",
               "Make the sky grow darker as the blob climbs, until it is night.",
               hint="After `clearRect`, fill the whole canvas with dark blue that you can see through. "
                    "`\"rgba(3, 4, 94, 0.5)\"` is dark blue at half strength: make the last number grow with "
                    "`height`, but never past 0.8.",
               files={"script.js": change(SB_JS[-1], ('''  ctx.clearRect(0, 0, canvas.width, canvas.height);
''', '''  ctx.clearRect(0, 0, canvas.width, canvas.height);
  // the sky darkens as you climb
  const dark = Math.min(0.8, height / 20000);
  ctx.fillStyle = "rgba(3, 4, 94, " + dark + ")";
  ctx.fillRect(0, 0, canvas.width, canvas.height);
'''))}),
     Challenge("Monsters",
               "Add a monster that floats across the sky now and then. Touching it from below or the side ends "
               "the game, but landing on top of it squashes it and bounces you up.",
               hint="Keep the monster in a variable, or `null` when there is none, and scroll it down with the "
                    "clouds. Check the distance from the blob to the monster, by Pythagoras. If they touch while "
                    "the blob is falling and is above the monster, set `vy` to `BOUNCE` and the monster to "
                    "`null`. Any other touch is game over.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Students who made Gem Jumper will recognise the landing check: ask them what is different this time (it bounces instead of stopping).
2. 20 minutes: steps 3 and 4. Scrolling is the big idea. Hold a pencil still and slide a sheet of paper down behind it: the pencil seems to climb.
3. 20 minutes: steps 5 to 7, then a height competition.

## Mistakes to look out for

1. The blob falls straight through the clouds: the landing check needs `oldBottom`, from before the move, as in Gem Jumper.
2. The blob climbs off the top of the screen: `player.y = 240` is missing from `scrollSky`, so the player moves as well as the world.
3. The page freezes: new clouds are being added below the highest one, with `+ 80` instead of `- 80`, so the `while` loop never ends. Close the tab, open the Studio again and fix it.
4. The blob stops at the edge instead of coming back on the other side: below 0, `player.x` must be set to `canvas.width`, the other side, not to 0.

## Going further

Moving the world instead of the player is how almost every scrolling game works, from side scrollers to racing games. Students who like maths can check the springs: the height of a bounce is the speed squared, divided by twice the gravity. A speed of 10 lifts the blob about 140 pixels, and a speed of 16 about 360.
""",
    words=[("scroll", "Moving the whole world on the screen, so the player stays in view."),
           ("wrap", "Going off one side of the screen and coming back on the other."),
           ("procedural generation", "Making a level with code while the game is played, instead of designing "
                                     "it all by hand."),
           ("velocity", "Speed in a direction. `vy` is below zero going up, and above zero going down.")],
    icon="i-sun")

MORE = [DAY7, DAY8, DAY9, DAY10, DAY11]
