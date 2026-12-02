"""Coding Club, games track: six games in JavaScript, written in the site's
Web Studio. A browser is all a game needs, so they run on any school
computer, a Chromebook or a computer at home, with nothing to install, and
Download saves a game as one file that plays offline."""
from . import Step, Challenge, Project, Track, Studio, draw, games_adv


class S(str):
    """Text whose replace stops the build if the old text is not there
    exactly once, so a later step can never silently miss a change."""

    def replace(self, old, new, count=-1):
        n = str.count(self, old)
        if n != 1:
            raise SystemExit("games track: %r is there %d times" % (old[:60], n))
        return S(str.replace(self, old, new))


def page(title, body_extra=""):
    """A game's index.html: a heading, the canvas, a line of help."""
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

WRITE = """
function write(text, x, y, size) {
  ctx.fillStyle = "white";
  ctx.font = "bold " + size + "px Arial";
  ctx.textAlign = "center";
  ctx.fillText(text, x, y);
}
"""

# Balloon Pop writes in dark blue, which is easy to read on its pale sky.
WRITE_NAVY = WRITE.replace('ctx.fillStyle = "white";', 'ctx.fillStyle = "#1d2b53";')
assert "#1d2b53" in WRITE_NAVY

# ------------------------------------------------------------ setting up

BALLOONS_SVG = ('<svg viewBox="0 0 480 360" style="display:block;width:100%;background:#8fd3ff;border-radius:10px" '
                'aria-hidden="true"><g stroke="white" stroke-width="3"><line x1="140" y1="230" x2="140" y2="275"/>'
                '<line x1="250" y1="170" x2="250" y2="215"/><line x1="350" y1="250" x2="350" y2="295"/></g>'
                '<circle cx="140" cy="200" r="30" fill="gold"/><circle cx="250" cy="140" r="30" fill="red"/>'
                '<circle cx="350" cy="220" r="30" fill="hotpink"/><text x="240" y="40" fill="#1d2b53" font-size="26" '
                'font-weight="700" text-anchor="middle" font-family="Arial">Score: 7</text></svg>')
STUDIO_PREVIEW = draw.mini_page('<div class="ws-h1" style="color:#fff;text-align:center">Balloon Pop</div>'
                                + BALLOONS_SVG, "#1d2b53")

SETUP = [
    Step("Open the Web Studio",
         "Every game is made in the [Web Studio](/coding-club/web-studio/), which is part of this site: nothing to "
         "install and no account. Open it in a new tab, then choose the day's game under **Games** in the "
         "**Project** list. Each game starts you off with its first step already typed in.",
         pic=Studio("Choose the day's game from the Project list.", "The Web Studio with the Project list ringed",
                    files={"index.html": page("Balloon Pop", CANVAS)}, hi="project", preview=STUDIO_PREVIEW,
                    project_name="Day 1: Balloon Pop")),
    Step("Where the code goes",
         "A game is a web page. **index.html** holds the canvas, the box the game is drawn in. **style.css** sets "
         "the colours round it. **script.js** is the game itself, in JavaScript, and it is where you will spend "
         "most of your time. Each step says which tab its code goes in.",
         pic=Studio("Most of each game is in the script.js tab.", "The Web Studio with the script.js tab ringed",
                    files={"script.js": "const canvas = document.getElementById(\"game\");\n"
                                        "const ctx = canvas.getContext(\"2d\");\n\nfunction loop() {\n"
                                        "  ctx.clearRect(0, 0, canvas.width, canvas.height);\n  // move things, "
                                        "then draw them\n  requestAnimationFrame(loop);\n}\n\nloop();"},
                    tab="script.js", hi="tab-script.js", preview=STUDIO_PREVIEW, project_name="Day 1: Balloon Pop")),
    Step("Click the game to play it",
         "The preview runs your game as you type. A game only hears the keyboard once you have clicked it, so "
         "click the preview, then press the keys. Every step on these pages also has the game running in it: "
         "click it and play.",
         tip="If a game stops working, an error has usually crept in. Look back at the step's highlighted lines, "
             "and check every bracket and quote."),
    Step("Keep your game",
         "**Download** saves your game as one .html file. Double click it on any computer and it plays in the "
         "browser, even without the internet, so you can take it home on a memory stick or email it to a friend. "
         "**Copy a link** makes a link with the whole game inside it.",
         pic=Studio("Download saves the whole game as one file.", "The Web Studio with Download ringed",
                    files={"index.html": page("Balloon Pop", CANVAS)}, hi="download", preview=STUDIO_PREVIEW,
                    project_name="Day 1: Balloon Pop")),
]

# --------------------------------------------------------- day 1: balloons

BP_HTML = page("Balloon Pop", CANVAS)
BP_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #1d2b53;
  color: white;
}

canvas {
  background: #8fd3ff;
  border-radius: 12px;
  max-width: 100%;
  cursor: crosshair;
}"""

BP_TOP = """// the canvas, and the pen that draws on it
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
"""

BP_DRAW = """
function drawBalloon(x, y, colour) {
  // the string
  ctx.strokeStyle = "white";
  ctx.beginPath();
  ctx.moveTo(x, y + 30);
  ctx.lineTo(x, y + 70);
  ctx.stroke();
  // the balloon
  ctx.fillStyle = colour;
  ctx.beginPath();
  ctx.arc(x, y, 30, 0, Math.PI * 2);
  ctx.fill();
}
"""

BP1 = BP_TOP

BP2 = BP_TOP + BP_DRAW + """
drawBalloon(240, 160, "red");
drawBalloon(150, 200, "gold");
drawBalloon(330, 220, "hotpink");"""

BP3 = BP_TOP + BP_DRAW + """
let balloon = { x: 240, y: 420, speed: 2, colour: "red" };

function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  balloon.y = balloon.y - balloon.speed;
  if (balloon.y < -80) {
    balloon.y = 420;
    balloon.x = Math.random() * 400 + 40;
  }
  drawBalloon(balloon.x, balloon.y, balloon.colour);
  requestAnimationFrame(loop);
}

loop();"""

BP_STATE4 = """
const colours = ["red", "gold", "hotpink", "limegreen", "orange", "purple"];
let balloons = [];
let frames = 0;
"""

BP_NEW = """
function newBalloon() {
  return {
    x: Math.random() * 400 + 40,
    y: 420,
    speed: Math.random() * 1.5 + 1,
    colour: colours[Math.floor(Math.random() * colours.length)],
    gone: false
  };
}
"""

BP4 = BP_TOP + BP_STATE4 + BP_DRAW + BP_NEW + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  frames = frames + 1;
  if (frames % 50 === 0) {
    balloons.push(newBalloon());
  }
  for (const b of balloons) {
    b.y = b.y - b.speed;
    if (b.y < -80) {
      b.gone = true;
    }
  }
  balloons = balloons.filter(function (b) {
    return !b.gone;
  });
  for (const b of balloons) {
    drawBalloon(b.x, b.y, b.colour);
  }
  requestAnimationFrame(loop);
}

loop();"""

BP_CLICK = """
canvas.addEventListener("click", function (event) {
  // where the click was, in the canvas's own pixels
  const box = canvas.getBoundingClientRect();
  const x = (event.clientX - box.left) * canvas.width / box.width;
  const y = (event.clientY - box.top) * canvas.height / box.height;
  for (const b of balloons) {
    const dx = x - b.x;
    const dy = y - b.y;
    if (Math.sqrt(dx * dx + dy * dy) < 30) {
      b.gone = true;
      score = score + 1;
    }
  }
});
"""

BP5 = BP_TOP + BP_STATE4 + "let score = 0;\n" + BP_DRAW + BP_NEW + WRITE_NAVY + BP_CLICK + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  frames = frames + 1;
  if (frames % 50 === 0) {
    balloons.push(newBalloon());
  }
  for (const b of balloons) {
    b.y = b.y - b.speed;
    if (b.y < -80) {
      b.gone = true;
    }
  }
  balloons = balloons.filter(function (b) {
    return !b.gone;
  });
  for (const b of balloons) {
    drawBalloon(b.x, b.y, b.colour);
  }
  write("Score: " + score, 240, 34, 24);
  requestAnimationFrame(loop);
}

loop();"""

BP_CLICK6 = """
canvas.addEventListener("click", function (event) {
  if (!playing) {
    start();
    return;
  }
  // where the click was, in the canvas's own pixels
  const box = canvas.getBoundingClientRect();
  const x = (event.clientX - box.left) * canvas.width / box.width;
  const y = (event.clientY - box.top) * canvas.height / box.height;
  for (const b of balloons) {
    const dx = x - b.x;
    const dy = y - b.y;
    if (Math.sqrt(dx * dx + dy * dy) < 30) {
      b.gone = true;
      score = score + 1;
    }
  }
});

function start() {
  balloons = [];
  frames = 0;
  score = 0;
  escaped = 0;
  playing = true;
  loop();
}
"""

BP_LOOP6 = """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  frames = frames + 1;
  if (frames % 50 === 0) {
    balloons.push(newBalloon());
  }
  for (const b of balloons) {
    b.y = b.y - b.speed;
    if (b.y < -80) {
      b.gone = true;
      escaped = escaped + 1;
    }
  }
  balloons = balloons.filter(function (b) {
    return !b.gone;
  });
  for (const b of balloons) {
    drawBalloon(b.x, b.y, b.colour);
  }
  write("Score: " + score + "   Missed: " + escaped, 240, 34, 22);
  if (escaped >= 5) {
    playing = false;
    write("Game over!", 240, 170, 44);
    write("Click to play again", 240, 215, 22);
    return;
  }
  requestAnimationFrame(loop);
}
"""

BP6 = (BP_TOP + BP_STATE4 + "let score = 0;\nlet escaped = 0;\nlet playing = true;\n" + BP_DRAW + BP_NEW + WRITE_NAVY
       + BP_CLICK6 + BP_LOOP6 + "\nstart();")

BP_NEW7 = S(BP_NEW).replace("speed: Math.random() * 1.5 + 1,", "speed: Math.random() * 1.5 + 1 + score / 20,")
BP_LOOP7 = S(BP_LOOP6).replace("""  frames = frames + 1;
  if (frames % 50 === 0) {""", """  frames = frames + 1;
  // balloons come faster as the score goes up
  const gap = Math.max(15, 50 - score);
  if (frames % gap === 0) {""")

BP7 = (BP_TOP + BP_STATE4 + "let score = 0;\nlet escaped = 0;\nlet playing = false;\n" + BP_DRAW + BP_NEW7 + WRITE_NAVY
       + BP_CLICK6 + BP_LOOP7 + """
// the start screen
drawBalloon(140, 230, "gold");
drawBalloon(340, 210, "hotpink");
write("Balloon Pop", 240, 150, 44);
write("Click to start", 240, 195, 22);""")

DAY1 = Project(
    1, "balloon-pop", "Balloon Pop",
    "Pop the balloons before they float away: your first game, drawn and animated on a canvas.",
    "45 to 60 minutes",
    ["Draw shapes on a canvas with JavaScript", "Animate them with a game loop",
     "Keep lots of things in an array of objects", "Hit test a mouse click, and keep score"],
    ["A computer with a web browser", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "A mouse makes popping easier than a touchpad"],
    "Balloons drift up from the bottom of the sky. Click one to pop it and score a point, but let five get away "
    "and the game is over. Along the way you will learn the idea at the heart of every video game: the game "
    "loop, which moves everything a little and draws it again, sixty times a second.",
    [
        Step("A sky to play in",
             "Open the [Web Studio](/coding-club/web-studio/) and choose **Day 1: Balloon Pop** under **Games**. "
             "The page has a `<canvas>`: a box 480 pixels wide and 360 high that JavaScript can draw on. The CSS "
             "colours it sky blue.\n\n"
             "In **script.js**, `getContext(\"2d\")` gives you `ctx`, the pen that draws on the canvas.",
             files={"index.html": BP_HTML, "style.css": BP_CSS, "script.js": BP1},
             caption="An empty blue sky.", height=456),
        Step("Draw a balloon",
             "A function draws a balloon anywhere you like. `arc` draws a circle: the middle's x and y, the radius, "
             "then where to start and end, all the way round from 0 to `Math.PI * 2`. On a canvas, x counts across "
             "from the left and y counts **down** from the top.",
             files={"script.js": BP2},
             caption="Three balloons, each drawn by the same function.", height=456),
        Step("Float away",
             "A balloon is now an **object**, with its x, its y, its speed and its colour together. `loop` clears "
             "the canvas, moves the balloon up a little, and draws it again. `requestAnimationFrame(loop)` asks the "
             "browser to run `loop` again for the next frame, about sixty times a second. When the balloon leaves "
             "the top, it starts again at the bottom, somewhere new.",
             files={"script.js": BP3},
             caption="One balloon floats up, again and again.", height=456,
             tip="`balloon.y - balloon.speed` moves it up, because y counts down from the top."),
        Step("A sky full of balloons",
             "Now keep many balloons in an **array**. `newBalloon` makes one with a random place, speed and colour. "
             "`frames` counts the frames, and every 50th frame, nearly a second, a new balloon is pushed into the "
             "array. Balloons that float off the top are marked `gone`, and `filter` keeps only the ones that are "
             "not.",
             files={"script.js": BP4},
             caption="Balloons of every colour, at every speed.", height=456),
        Step("Pop!",
             "When the canvas is clicked, work out where, in the canvas's own pixels, then check every balloon. "
             "The distance from the click to the balloon's middle comes from Pythagoras: if it is less than the "
             "radius, 30, the click was inside, so the balloon is popped and the score goes up. `write` puts the "
             "score at the top.",
             files={"script.js": BP5},
             caption="Click the balloons in the game above to pop them.", height=456),
        Step("Don't let them get away",
             "Count the balloons that escape off the top. At five, the game stops: `loop` writes Game over and "
             "returns without asking for another frame, so nothing moves. A click then calls `start`, which "
             "resets everything and starts the loop again.",
             files={"script.js": BP6},
             caption="Five balloons escape, and it is game over. Click to play again.", height=456),
        Step("Start screen, and faster",
             "Begin with a start screen, so the game waits for the player. Then make it harder as you get better: "
             "the gap between balloons shrinks as the score goes up, down to 15 frames, and every balloon floats a "
             "little faster.",
             files={"script.js": BP7},
             caption="The finished Balloon Pop. Click to start!", height=456),
    ],
    ["Balloons of different colours float up at different speeds.", "Clicking a balloon pops it and scores a point.",
     "Five escaped balloons end the game.", "Clicking after game over starts a new game from 0.",
     "The balloons come faster as your score goes up."],
    [Challenge("Golden balloons",
               "Make one balloon in ten gold, worth five points.",
               hint="In `newBalloon`, use `Math.random() < 0.1` to decide whether it is golden. Give the object "
                    "`points: 5` or `points: 1`, and add `b.points` to the score when it is popped."),
     Challenge("Pop sound",
               "Make a pop sound with the browser's own sound maker.",
               hint="Make one `const sound = new AudioContext();` at the top. To pop, make an oscillator with "
                    "`sound.createOscillator()`, connect it to `sound.destination`, start it, and stop it 0.05 "
                    "seconds later."),
     Challenge("Bombs",
               "Add black balloons that end the game if you pop one.",
               hint="Give each balloon a `bomb` property that is true one time in eight. In the click handler, if "
                    "the balloon is a bomb, set `escaped` to 5.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Draw the canvas's coordinates on the board: x across, y **down**, which surprises everyone.
2. 20 minutes: steps 3 and 4. The game loop is the big idea of the whole track: clear, move, draw, repeat.
3. 20 minutes: steps 5 to 7, then high score battles.

## Mistakes to look out for

1. `getcontext` or `GetContext`: JavaScript is case sensitive, so nothing draws. Press F12 in the browser and look at the Console for the error.
2. A missing `}` at the end of `loop`: everything after it stops working.
3. Forgetting `ctx.beginPath()`: every balloon joins up with the last one.
4. A balloon that goes down, not up: `+` instead of `-` when moving.

## Going further

The distance check is Pythagoras' theorem, which most students meet in Year 8 or 9 maths. It is worth pointing out: games are full of maths.
""",
    words=[("canvas", "A box on a web page that JavaScript can draw on."),
           ("game loop", "Code that clears the screen, moves everything and draws it again, many times a second."),
           ("object", "Several values kept together, such as a balloon's x, y, speed and colour."),
           ("array", "A list. `balloons` holds every balloon in the sky.")],
    icon="i-target")

# ----------------------------------------------------- day 2: meteor dodge

MD_HTML = page("Meteor Dodge", CANVAS + "    <p>Click the game, then use the arrow keys.</p>\n")
MD_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #10002b;
  color: white;
}

canvas {
  background: black;
  border: 3px solid #7b2cbf;
  border-radius: 10px;
  max-width: 100%;
}"""

MD_TOP = """const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

// 60 stars, each at a random place
const stars = [];
for (let i = 0; i < 60; i++) {
  stars.push({
    x: Math.random() * canvas.width,
    y: Math.random() * canvas.height,
    size: Math.random() * 2 + 1
  });
}
"""

MD_STARS = """
function drawStars() {
  ctx.fillStyle = "white";
  for (const s of stars) {
    ctx.fillRect(s.x, s.y, s.size, s.size);
  }
}
"""

MD_SHIP = """
function drawShip() {
  ctx.fillStyle = "deepskyblue";
  ctx.beginPath();
  ctx.moveTo(ship.x, ship.y - 20);
  ctx.lineTo(ship.x - 16, ship.y + 14);
  ctx.lineTo(ship.x + 16, ship.y + 14);
  ctx.closePath();
  ctx.fill();
}
"""

MD_METEOR = """
function drawMeteor(m) {
  ctx.fillStyle = "sienna";
  ctx.beginPath();
  ctx.arc(m.x, m.y, m.r, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "saddlebrown";
  ctx.beginPath();
  ctx.arc(m.x - m.r / 3, m.y - m.r / 4, m.r / 4, 0, Math.PI * 2);
  ctx.fill();
}
"""

MD_KEYS = """
document.addEventListener("keydown", function (event) {
  keys[event.key] = true;
  if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
    event.preventDefault();
  }
});

document.addEventListener("keyup", function (event) {
  keys[event.key] = false;
});
"""

MD_KEYS6 = """
document.addEventListener("keydown", function (event) {
  keys[event.key] = true;
  if (event.key === "ArrowLeft" || event.key === "ArrowRight" || event.key === " ") {
    event.preventDefault();
  }
  if (event.key === " " && !playing) {
    start();
  }
});

document.addEventListener("keyup", function (event) {
  keys[event.key] = false;
});

canvas.addEventListener("click", function () {
  if (!playing) {
    start();
  }
});
"""

MD_MOVE = """  if (keys.ArrowLeft && ship.x > 20) {
    ship.x = ship.x - ship.speed;
  }
  if (keys.ArrowRight && ship.x < canvas.width - 20) {
    ship.x = ship.x + ship.speed;
  }
"""

MD1 = MD_TOP + MD_STARS + "\ndrawStars();"
MD2 = MD_TOP + "const ship = { x: 240, y: 320, speed: 5 };\n" + MD_STARS + MD_SHIP + "\ndrawStars();\ndrawShip();"
MD3 = (MD_TOP + "const ship = { x: 240, y: 320, speed: 5 };\nconst keys = {};\n" + MD_STARS + MD_SHIP + MD_KEYS + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  drawStars();
""" + MD_MOVE + """  drawShip();
  requestAnimationFrame(loop);
}

loop();""")

MD_SPAWN = """  frames = frames + 1;
  if (frames % 30 === 0) {
    meteors.push({
      x: Math.random() * canvas.width,
      y: -20,
      r: Math.random() * 12 + 10,
      speed: Math.random() * 2 + 2,
      gone: false
    });
  }
"""

MD4 = (MD_TOP + "const ship = { x: 240, y: 320, speed: 5 };\nconst keys = {};\nlet meteors = [];\nlet frames = 0;\n"
       + MD_STARS + MD_SHIP + MD_METEOR + MD_KEYS + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  drawStars();
""" + MD_MOVE + MD_SPAWN + """  for (const m of meteors) {
    m.y = m.y + m.speed;
    if (m.y > canvas.height + 30) {
      m.gone = true;
    }
  }
  meteors = meteors.filter(function (m) {
    return !m.gone;
  });
  for (const m of meteors) {
    drawMeteor(m);
  }
  drawShip();
  requestAnimationFrame(loop);
}

loop();""")

MD_HIT = """  for (const m of meteors) {
    m.y = m.y + m.speed;
    if (m.y > canvas.height + 30) {
      m.gone = true;
    }
    // has it hit the ship?
    const dx = m.x - ship.x;
    const dy = m.y - ship.y;
    if (Math.sqrt(dx * dx + dy * dy) < m.r + 14) {
      m.gone = true;
      lives = lives - 1;
    }
  }
  meteors = meteors.filter(function (m) {
    return !m.gone;
  });
  for (const m of meteors) {
    drawMeteor(m);
  }
  drawShip();
  if (frames % 10 === 0) {
    score = score + 1;
  }
"""

MD5 = (MD_TOP + "const ship = { x: 240, y: 320, speed: 5 };\nconst keys = {};\nlet meteors = [];\nlet frames = 0;\n"
       "let score = 0;\nlet lives = 3;\n" + MD_STARS + MD_SHIP + MD_METEOR + WRITE + MD_KEYS + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  drawStars();
""" + MD_MOVE + MD_SPAWN + MD_HIT + """  write("Score: " + score + "   Lives: " + lives, canvas.width / 2, 28, 20);
  requestAnimationFrame(loop);
}

loop();""")

MD_START = """
function start() {
  meteors = [];
  frames = 0;
  score = 0;
  lives = 3;
  ship.x = 240;
  playing = true;
  loop();
}
"""

MD6 = (MD_TOP + "const ship = { x: 240, y: 320, speed: 5 };\nconst keys = {};\nlet meteors = [];\nlet frames = 0;\n"
       "let score = 0;\nlet lives = 3;\nlet playing = false;\n" + MD_STARS + MD_SHIP + MD_METEOR + WRITE + MD_KEYS6
       + MD_START + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  drawStars();
""" + MD_MOVE + MD_SPAWN + MD_HIT + """  write("Score: " + score + "   Lives: " + lives, canvas.width / 2, 28, 20);
  if (lives <= 0) {
    playing = false;
    write("Game over!", canvas.width / 2, 170, 44);
    write("Click or press Space to play again", canvas.width / 2, 210, 18);
    return;
  }
  requestAnimationFrame(loop);
}

// the start screen
drawStars();
drawShip();
write("Meteor Dodge", canvas.width / 2, 160, 44);
write("Click or press Space to start", canvas.width / 2, 200, 18);""")

MD7 = (S(MD6).replace("let playing = false;\n", "let playing = false;\nlet best = 0;\n")
       .replace("""  frames = frames + 1;
  if (frames % 30 === 0) {""", """  frames = frames + 1;
  // meteors come faster and more often as the score goes up
  const gap = Math.max(8, 30 - Math.floor(score / 10));
  if (frames % gap === 0) {""")
       .replace("      speed: Math.random() * 2 + 2,\n", "      speed: Math.random() * 2 + 2 + score / 50,\n")
       .replace("""  write("Score: " + score + "   Lives: " + lives, canvas.width / 2, 28, 20);
  if (lives <= 0) {
    playing = false;""", """  write("Score: " + score + "   Best: " + best + "   Lives: " + lives, canvas.width / 2, 28, 20);
  if (lives <= 0) {
    playing = false;
    if (score > best) {
      best = score;
    }""")
       .replace("""    write("Click or press Space to play again", canvas.width / 2, 210, 18);""",
                """    write("Best score: " + best, canvas.width / 2, 210, 22);
    write("Click or press Space to play again", canvas.width / 2, 245, 18);"""))
assert MD7.count("best") >= 4 and "const gap" in MD7

DAY2 = Project(
    2, "meteor-dodge", "Meteor Dodge",
    "Steer a spaceship with the arrow keys and dodge a storm of meteors that gets faster the longer you last.",
    "45 to 60 minutes",
    ["Read the keyboard with key events", "Move a player and keep it on the screen",
     "Spot a collision between two things", "Make a game harder as it goes on"],
    ["A computer with a web browser and a keyboard", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Day 1, for the canvas and the game loop"],
    "Meteors rain down on your ship. Slide left and right to dodge them: three hits and you are done. The longer "
    "you survive, the higher your score, and the harder the storm gets. Today's new idea is the keyboard: the game "
    "remembers which keys are held down, so the ship glides smoothly while you hold an arrow.",
    [
        Step("A sky full of stars",
             "Choose **Day 2: Meteor Dodge** in the Web Studio. The page has a black canvas. The script fills an "
             "array with 60 stars, each with a random place and size, and `drawStars` draws each one as a tiny "
             "square with `fillRect`.",
             files={"index.html": MD_HTML, "style.css": MD_CSS, "script.js": MD1},
             caption="A starry sky.", height=504),
        Step("Your ship",
             "The ship is a triangle, drawn as a path: `moveTo` the nose, `lineTo` each back corner, then "
             "`closePath` and `fill`. Its position is in the `ship` object, so moving it later is just changing "
             "`ship.x`.",
             files={"script.js": MD2},
             caption="A blue ship at the bottom of the sky.", height=504),
        Step("Steer with the arrow keys",
             "`keys` remembers which keys are down. `keydown` sets a key to `true` and `keyup` sets it back to "
             "`false`. Then the game loop moves the ship while an arrow is held, unless it is already at the edge. "
             "`preventDefault` stops the arrow keys scrolling the page. Click the game, then try it.",
             files={"script.js": MD3},
             caption="Click the game, then hold the arrow keys to steer.", height=504,
             watch="Key names are written exactly: `\"ArrowLeft\"`, with a capital A and a capital L."),
        Step("Here come the meteors",
             "Every 30 frames, half a second, a meteor starts just above the top with a random place, size and "
             "speed. Each frame they all fall, and the ones that have fallen off the bottom are filtered out, just "
             "like Day 1's balloons.",
             files={"script.js": MD4},
             caption="Meteors fall. They pass straight through the ship, for now.", height=504),
        Step("Crash!",
             "A meteor hits the ship if the distance between their middles is less than the meteor's radius plus "
             "14, about the size of the ship. Then it is removed and you lose a life. The score goes up by 1 every "
             "10 frames you survive, and `write`, like the one in Balloon Pop but in white, shows the score and "
             "lives at the top.",
             files={"script.js": MD5},
             caption="Hits cost lives, and the score counts up as you survive.", height=504),
        Step("Game over, and play again",
             "When the lives run out, the loop writes Game over and stops. `start` resets everything, so a click or "
             "Space starts a new game. The game now opens on a start screen and waits for you.",
             files={"script.js": MD6},
             caption="Click or press Space to start, then dodge!", height=504),
        Step("Harder and harder",
             "Make the storm grow. The gap between meteors shrinks from 30 frames to as few as 8 as the score rises, "
             "and every meteor falls faster. `best` remembers your best score until the page is closed.",
             files={"script.js": MD7},
             caption="The finished Meteor Dodge. How long can you last?", height=504),
    ],
    ["The ship glides while an arrow key is held, and stops at the edges.", "Meteors of different sizes fall at different speeds.",
     "A hit costs a life, and three hits end the game.", "Space or a click starts a new game.",
     "Meteors come faster as the score goes up."],
    [Challenge("Up and down",
               "Let the ship move up and down too, but only in the bottom half of the sky.",
               hint="Copy the `ArrowLeft` code for `\"ArrowUp\"` and `\"ArrowDown\"`, changing `ship.y`. Keep "
                    "`ship.y` between 180 and 340."),
     Challenge("Shield",
               "Collect a power up that makes the ship safe from hits for five seconds.",
               hint="Make a falling green circle like a meteor. Catching it sets `shield = 300` (frames). Each frame, "
                    "take 1 off, and only lose a life when `shield` is 0. Draw a ring round the ship while it is on."),
     Challenge("Explosions",
               "Draw a quick orange flash where a meteor hits.",
               hint="Push `{ x, y, life: 20 }` into an array of flashes on a hit. Each frame, draw each flash as a "
                    "circle that grows as its life runs out, and filter out the ones that are finished.")],
    """
## Timing

1. 10 minutes: steps 1 and 2.
2. 15 minutes: step 3. Talk through why the game remembers held keys instead of moving once per key press: try it the other way and the ship stutters.
3. 25 minutes: steps 4 to 7.

## Mistakes to look out for

1. The arrow keys do nothing: the game must be clicked first, so it hears the keyboard.
2. `"arrowleft"` or `"Left"` instead of `"ArrowLeft"`.
3. Lives that vanish all at once: the meteor is not marked `gone` after it hits, so it hits again on every frame it overlaps.
4. `frames % gap` with a gap that is not a whole number never equals 0. `Math.floor` keeps it whole.

## Going further

Collision detection is a central idea in games programming. Circles are the easiest case: compare the distance between centres with the sum of the radii.
""",
    words=[("event", "Something that happens, such as a key going down, that code can respond to."),
           ("collision", "Two things on the screen touching, which the game has to notice."),
           ("difficulty curve", "How a game gets harder as you play."),
           ("frame", "One picture of the game. The game loop draws about sixty frames every second.")],
    icon="i-star")

# ----------------------------------------------------- day 3: paddle rally

PR_HTML = page("Paddle Rally", CANVAS + "    <p>Move the mouse, or click the game and use the arrow keys.</p>\n")
PR_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #073b2a;
  color: white;
}

canvas {
  background: #0b6e4f;
  border-radius: 10px;
  max-width: 100%;
}"""

PR_TOP = """const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
"""

PR_COURT = """
function drawCourt() {
  ctx.strokeStyle = "rgba(255, 255, 255, 0.6)";
  ctx.lineWidth = 3;
  ctx.strokeRect(6, 6, canvas.width - 12, canvas.height - 12);
  ctx.beginPath();
  ctx.moveTo(6, canvas.height / 2);
  ctx.lineTo(canvas.width - 6, canvas.height / 2);
  ctx.stroke();
}
"""

PR_BALL = """
function drawBall() {
  ctx.fillStyle = "yellow";
  ctx.beginPath();
  ctx.arc(ball.x, ball.y, ball.r, 0, Math.PI * 2);
  ctx.fill();
}
"""

PR_PADDLE = """
function drawPaddle() {
  ctx.fillStyle = "white";
  ctx.fillRect(paddle.x, paddle.y, paddle.w, paddle.h);
}

canvas.addEventListener("mousemove", function (event) {
  const box = canvas.getBoundingClientRect();
  const x = (event.clientX - box.left) * canvas.width / box.width;
  paddle.x = x - paddle.w / 2;
});
"""

PR_WALLS = """  ball.x = ball.x + ball.dx;
  ball.y = ball.y + ball.dy;
  // bounce off the walls
  if (ball.x < ball.r) {
    ball.dx = Math.abs(ball.dx);
  }
  if (ball.x > canvas.width - ball.r) {
    ball.dx = -Math.abs(ball.dx);
  }
  if (ball.y < ball.r) {
    ball.dy = Math.abs(ball.dy);
  }
"""

PR_FLOOR = """  if (ball.y > canvas.height - ball.r) {
    ball.dy = -Math.abs(ball.dy);
  }
"""

PR1 = PR_TOP + PR_COURT + "\ndrawCourt();"
PR2 = (PR_TOP + "const ball = { x: 240, y: 120, dx: 3, dy: 3, r: 9 };\n" + PR_COURT + PR_BALL + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  drawCourt();
""" + PR_WALLS + PR_FLOOR + """  drawBall();
  requestAnimationFrame(loop);
}

loop();""")
PR3 = (PR_TOP + "const ball = { x: 240, y: 120, dx: 3, dy: 3, r: 9 };\nconst paddle = { x: 195, y: 330, w: 90, h: 12 };\n"
       + PR_COURT + PR_BALL + PR_PADDLE + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  drawCourt();
""" + PR_WALLS + PR_FLOOR + """  drawBall();
  drawPaddle();
  requestAnimationFrame(loop);
}

loop();""")

PR_RESET = """
function resetBall() {
  ball.x = 240;
  ball.y = 120;
  ball.dx = Math.random() * 6 - 3;
  ball.dy = 3;
}
"""

PR_HIT4 = """  // bounce off the paddle
  if (ball.dy > 0 && ball.y + ball.r >= paddle.y && ball.y < paddle.y + paddle.h &&
      ball.x > paddle.x && ball.x < paddle.x + paddle.w) {
    ball.dy = -Math.abs(ball.dy);
  }
  // missed it
  if (ball.y > canvas.height + 20) {
    resetBall();
  }
"""

PR4 = (PR_TOP + "const ball = { x: 240, y: 120, dx: 3, dy: 3, r: 9 };\nconst paddle = { x: 195, y: 330, w: 90, h: 12 };\n"
       + PR_COURT + PR_BALL + PR_PADDLE + PR_RESET + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  drawCourt();
""" + PR_WALLS + PR_HIT4 + """  drawBall();
  drawPaddle();
  requestAnimationFrame(loop);
}

loop();""")

PR_HIT5 = """  // bounce off the paddle
  if (ball.dy > 0 && ball.y + ball.r >= paddle.y && ball.y < paddle.y + paddle.h &&
      ball.x > paddle.x && ball.x < paddle.x + paddle.w) {
    // a little faster every time, up to a limit
    ball.dy = -Math.min(12, Math.abs(ball.dy) * 1.05);
    // hitting near the ends sends the ball off at an angle
    const hit = (ball.x - (paddle.x + paddle.w / 2)) / (paddle.w / 2);
    ball.dx = hit * 6;
    score = score + 1;
  }
"""

PR5 = (PR_TOP + "const ball = { x: 240, y: 120, dx: 3, dy: 3, r: 9 };\nconst paddle = { x: 195, y: 330, w: 90, h: 12 };\n"
       "let score = 0;\n" + PR_COURT + PR_BALL + PR_PADDLE + PR_RESET + WRITE + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  drawCourt();
""" + PR_WALLS + PR_HIT5 + """  // missed it
  if (ball.y > canvas.height + 20) {
    resetBall();
  }
  drawBall();
  drawPaddle();
  write("Score: " + score, canvas.width / 2, 40, 24);
  requestAnimationFrame(loop);
}

loop();""")

PR_KEYS = """
document.addEventListener("keydown", function (event) {
  keys[event.key] = true;
  if (event.key === "ArrowLeft" || event.key === "ArrowRight" || event.key === " ") {
    event.preventDefault();
  }
  if (event.key === " " && !playing) {
    start();
  }
});

document.addEventListener("keyup", function (event) {
  keys[event.key] = false;
});

canvas.addEventListener("click", function () {
  if (!playing) {
    start();
  }
});

function start() {
  score = 0;
  lives = 3;
  resetBall();
  playing = true;
  loop();
}
"""

PR6 = (PR_TOP + "const ball = { x: 240, y: 120, dx: 3, dy: 3, r: 9 };\nconst paddle = { x: 195, y: 330, w: 90, h: 12 };\n"
       "const keys = {};\nlet score = 0;\nlet lives = 3;\nlet playing = false;\n" + PR_COURT + PR_BALL + PR_PADDLE
       + PR_RESET + WRITE + PR_KEYS + """
function loop() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  drawCourt();
  // the arrow keys move the paddle too
  if (keys.ArrowLeft) {
    paddle.x = paddle.x - 8;
  }
  if (keys.ArrowRight) {
    paddle.x = paddle.x + 8;
  }
  // keep the paddle on the court
  paddle.x = Math.max(0, Math.min(canvas.width - paddle.w, paddle.x));
""" + PR_WALLS + PR_HIT5 + """  // missed it
  if (ball.y > canvas.height + 20) {
    lives = lives - 1;
    resetBall();
  }
  drawBall();
  drawPaddle();
  write("Score: " + score + "   Lives: " + lives, canvas.width / 2, 40, 22);
  if (lives <= 0) {
    playing = false;
    write("Game over!", canvas.width / 2, 170, 44);
    write("Click or press Space to play again", canvas.width / 2, 210, 18);
    return;
  }
  requestAnimationFrame(loop);
}

// the start screen
drawCourt();
write("Paddle Rally", canvas.width / 2, 160, 44);
write("Click or press Space to start", canvas.width / 2, 200, 18);""")

DAY3 = Project(
    3, "paddle-rally", "Paddle Rally",
    "Keep a bouncing ball in play with a paddle. Hit it near the ends to send it flying off at an angle.",
    "45 to 60 minutes",
    ["Move a ball with a speed across and a speed down", "Bounce off walls by changing direction",
     "Control a paddle with the mouse and the keyboard", "Change the angle of a bounce with a little maths"],
    ["A computer with a web browser and a mouse", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Days 1 and 2, for the game loop and the keyboard"],
    "A ball races round a court, and your paddle is all that stops it escaping. Every hit scores a point and makes "
    "the ball a little faster. Where it hits the paddle matters: the middle sends it straight up, the ends send it "
    "off at an angle. Today's new idea is velocity: a ball's speed across and its speed down.",
    [
        Step("The court",
             "Choose **Day 3: Paddle Rally**. `drawCourt` draws white lines with `strokeRect`, a rectangle that is "
             "outlined instead of filled, and a line across the middle. `rgba` is a colour you can partly see "
             "through: here, white at 60%.",
             files={"index.html": PR_HTML, "style.css": PR_CSS, "script.js": PR1},
             caption="A green court with white lines.", height=498),
        Step("A bouncing ball",
             "The ball has a speed across, `dx`, and a speed down, `dy`. Each frame it moves by both. When it "
             "reaches a wall, the speed towards that wall turns round: `Math.abs` makes a number positive, so "
             "`dx` becomes positive, moving right, off the left wall, and negative off the right wall.",
             files={"script.js": PR2},
             caption="The ball bounces round all four walls.", height=498),
        Step("A paddle",
             "The paddle follows the mouse across the canvas. `mousemove` happens every time the mouse moves, and "
             "the paddle's middle goes to the mouse's x.",
             files={"script.js": PR3},
             caption="Move the mouse over the game: the paddle follows.", height=498),
        Step("Bounce off the paddle",
             "Remove the bounce off the bottom wall: that is where the paddle has to save the ball now. The ball "
             "bounces off the paddle if it is moving down and touching the paddle's top, between its two ends. If "
             "it falls off the bottom, it starts again at the top, heading a random way.",
             files={"script.js": PR4},
             caption="Save the ball with the paddle, or it starts again.", height=498),
        Step("Score, speed and angles",
             "Each save scores a point and makes the ball 5% faster, up to a speed of 12. Then a little maths: "
             "`hit` is how far from the middle of the paddle the ball landed, from minus 1 at the left end to 1 at the "
             "right end. Multiplying by 6 makes that the new speed across, so the ends send the ball off sideways. "
             "`write`, as in Meteor Dodge, shows the score in white.",
             files={"script.js": PR5},
             caption="Hit near the ends to aim the ball.", height=498),
        Step("Lives, and the arrow keys",
             "Three lives, then game over, and a start screen that waits for a click or Space. The arrow keys move "
             "the paddle as well as the mouse, and `Math.min` and `Math.max` keep it on the court whichever way it "
             "moves.",
             files={"script.js": PR6},
             caption="The finished Paddle Rally. Click or press Space to start.", height=498),
    ],
    ["The ball bounces off the top and side walls.", "The paddle follows the mouse and the arrow keys, and stays on the court.",
     "A save scores a point and speeds the ball up.", "Hitting near the ends sends the ball off at an angle.",
     "Three misses end the game, and a click starts again."],
    [Challenge("Two players",
               "Turn it into a game for two: a second paddle at the top, moved with A and D.",
               hint="Add `paddle2` at `y: 18`. Check `keys.a` and `keys.d` to move it, and copy the paddle bounce "
                    "for the top, with the ball moving up. Each player scores when the other misses."),
     Challenge("Shrinking paddle",
               "Make the paddle 2 pixels narrower with every save, down to 40.",
               hint="After `score = score + 1`, set `paddle.w = Math.max(40, paddle.w - 2)`."),
     Challenge("Bricks",
               "Add a row of bricks at the top that break when the ball hits them.",
               hint="Keep the bricks in an array of rectangles. Each frame, check whether the ball is inside each one. "
                    "If it is, remove the brick and turn the ball round with `ball.dy = Math.abs(ball.dy)`.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Act out dx and dy with a student walking across the room.
2. 20 minutes: steps 3 and 4.
3. 20 minutes: steps 5 and 6, then a class rally record.

## Mistakes to look out for

1. A ball stuck juddering in a wall: using `ball.dx = -ball.dx` instead of `Math.abs` can flip it back and forth every frame. The steps avoid this on purpose.
2. A paddle that ignores the mouse: `mousemove` must be added to the canvas, and the code needs `getBoundingClientRect` to turn the mouse position into canvas pixels.
3. The ball passing through the paddle at high speed: the speed limit of 12 is less than the paddle's height plus the ball's radius, which stops this.

## Going further

`hit` maps a position onto the range from minus one to one: the same idea as a percentage, and very common in games and graphics.
""",
    words=[("velocity", "Speed in a direction: here a speed across, `dx`, and a speed down, `dy`."),
           ("bounce", "Turning a speed round when something hits a wall."),
           ("Math.abs", "Makes a number positive: `Math.abs(-3)` is 3."),
           ("Math.min and Math.max", "Pick the smaller or the larger of two numbers, which keeps values in a range.")],
    icon="i-gauge")

# --------------------------------------------------------- day 4: pair up

PU_HTML1 = page("Pair Up", '    <p id="message">Find all eight pairs.</p>\n    <div id="board"></div>\n')
PU_HTML6 = page("Pair Up", '    <p id="message">Find all eight pairs.</p>\n    <div id="board"></div>\n'
                           '    <button id="again">Play again</button>\n')
PU_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #fff4e6;
}

#board {
  display: grid;
  grid-template-columns: repeat(4, 68px);
  gap: 8px;
  justify-content: center;
  margin: 20px auto;
}

.card {
  width: 68px;
  height: 68px;
  font-size: 34px;
  border: none;
  border-radius: 12px;
  background: #6a4c93;
  color: white;
  cursor: pointer;
}

.card.flipped {
  background: white;
  box-shadow: inset 0 0 0 4px #6a4c93;
}

.card.matched {
  background: #b9fbc0;
  box-shadow: none;
}"""

PU_CSS6 = PU_CSS + """

#again {
  font-size: 18px;
  padding: 8px 20px;
  border: 2px solid #6a4c93;
  border-radius: 20px;
  background: white;
  cursor: pointer;
}"""

PU_TOP = """const emoji = ["\U0001F419", "\U0001F98A", "\U0001F422", "\U0001F984", "\U0001F355", "\U0001F680", "⚽", "\U0001F3B8"];
const board = document.getElementById("board");
const message = document.getElementById("message");
"""

PU_SHUFFLE = """
// shuffle a list: swap each item with a random one at or before it
function shuffle(list) {
  for (let i = list.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    const swap = list[i];
    list[i] = list[j];
    list[j] = swap;
  }
}
"""

PU1 = PU_TOP
PU2 = PU_TOP + """
const cards = emoji.concat(emoji);

for (let i = 0; i < cards.length; i++) {
  const card = document.createElement("button");
  card.className = "card";
  card.textContent = cards[i];
  board.appendChild(card);
}"""
PU3 = PU_TOP + PU_SHUFFLE + """
const cards = emoji.concat(emoji);
shuffle(cards);

for (let i = 0; i < cards.length; i++) {
  const card = document.createElement("button");
  card.className = "card";
  card.textContent = cards[i];
  board.appendChild(card);
}"""

PU_MAKE4 = """
const cards = emoji.concat(emoji);
shuffle(cards);

for (let i = 0; i < cards.length; i++) {
  const card = document.createElement("button");
  card.className = "card";
  card.dataset.emoji = cards[i];
  card.dataset.number = i + 1;
  card.textContent = "?";
  card.setAttribute("aria-label", "Card " + (i + 1) + ", face down");
  card.addEventListener("click", function () {
    flip(card);
  });
  board.appendChild(card);
}
"""

PU4 = PU_TOP + PU_SHUFFLE + """
function flip(card) {
  card.textContent = card.dataset.emoji;
  card.classList.add("flipped");
  card.setAttribute("aria-label", "Card " + card.dataset.number + ", " + card.dataset.emoji);
}
""" + PU_MAKE4

PU_FLIP5 = """
function flip(card) {
  if (busy || card === first || card.classList.contains("matched")) {
    return;
  }
  card.textContent = card.dataset.emoji;
  card.classList.add("flipped");
  card.setAttribute("aria-label", "Card " + card.dataset.number + ", " + card.dataset.emoji);
  if (first === null) {
    first = card;
    return;
  }
  second = card;
  if (first.dataset.emoji === second.dataset.emoji) {
    first.classList.add("matched");
    second.classList.add("matched");
    first = null;
    second = null;
  } else {
    busy = true;
    setTimeout(hide, 900);
  }
}

// turn the two cards face down again
function hide() {
  for (const card of [first, second]) {
    card.textContent = "?";
    card.classList.remove("flipped");
    card.setAttribute("aria-label", "Card " + card.dataset.number + ", face down");
  }
  first = null;
  second = null;
  busy = false;
}
"""

PU5 = PU_TOP + "let first = null;\nlet second = null;\nlet busy = false;\n" + PU_SHUFFLE + PU_FLIP5 + PU_MAKE4

PU6 = PU_TOP + """let first = null;
let second = null;
let busy = false;
let moves = 0;
let pairs = 0;
""" + PU_SHUFFLE + """
function flip(card) {
  if (busy || card === first || card.classList.contains("matched")) {
    return;
  }
  card.textContent = card.dataset.emoji;
  card.classList.add("flipped");
  card.setAttribute("aria-label", "Card " + card.dataset.number + ", " + card.dataset.emoji);
  if (first === null) {
    first = card;
    return;
  }
  second = card;
  moves = moves + 1;
  if (first.dataset.emoji === second.dataset.emoji) {
    first.classList.add("matched");
    second.classList.add("matched");
    first = null;
    second = null;
    pairs = pairs + 1;
    if (pairs === emoji.length) {
      message.textContent = "You found every pair in " + moves + " moves!";
    } else {
      message.textContent = "A pair! Moves: " + moves;
    }
  } else {
    busy = true;
    message.textContent = "Not a pair. Moves: " + moves;
    setTimeout(hide, 900);
  }
}

// turn the two cards face down again
function hide() {
  for (const card of [first, second]) {
    card.textContent = "?";
    card.classList.remove("flipped");
    card.setAttribute("aria-label", "Card " + card.dataset.number + ", face down");
  }
  first = null;
  second = null;
  busy = false;
}

function deal() {
  // wait while two cards are showing
  if (busy) {
    return;
  }
  board.innerHTML = "";
  first = null;
  second = null;
  busy = false;
  moves = 0;
  pairs = 0;
  message.textContent = "Find all eight pairs.";
  const cards = emoji.concat(emoji);
  shuffle(cards);
  for (let i = 0; i < cards.length; i++) {
    const card = document.createElement("button");
    card.className = "card";
    card.dataset.emoji = cards[i];
    card.dataset.number = i + 1;
    card.textContent = "?";
    card.setAttribute("aria-label", "Card " + (i + 1) + ", face down");
    card.addEventListener("click", function () {
      flip(card);
    });
    board.appendChild(card);
  }
}

document.getElementById("again").addEventListener("click", deal);
deal();"""

DAY4 = Project(
    4, "pair-up", "Pair Up",
    "A memory game: turn over two cards at a time and find all eight matching pairs in as few moves as you can.",
    "45 to 60 minutes",
    ["Build a page from JavaScript with `createElement`", "Shuffle an array fairly",
     "Remember the state of a game in variables", "Wait before acting with `setTimeout`"],
    ["A computer with a web browser", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Day 1, for arrays and click events"],
    "Sixteen cards lie face down. Turn over two: if they match, they stay up. If not, they turn back over, and you "
    "have to remember where they were. This game needs no canvas: every card is a button that JavaScript makes, "
    "and the clever part is remembering which cards are turned over at each moment.",
    [
        Step("The board",
             "Choose **Day 4: Pair Up**. The page has a message and an empty `board`. The CSS makes the board a "
             "grid of four columns, and styles each card: purple face down, white when flipped, and green once "
             "matched. The script starts with the eight pictures, written as emoji.",
             files={"index.html": PU_HTML1, "style.css": PU_CSS, "script.js": PU1},
             caption="An empty board, waiting for its cards.", height=160),
        Step("Make the cards",
             "`emoji.concat(emoji)` joins the list to a copy of itself: sixteen cards, two of each. A loop makes a "
             "`button` for each with `createElement`, gives it the class `card` and its emoji, and adds it to the "
             "board with `appendChild`. They are face up for now, so you can see them.",
             files={"script.js": PU2},
             caption="Sixteen cards, face up and in order.", height=440),
        Step("Shuffle them",
             "A fair shuffle goes through the list from the end, swapping each card with a random card at or "
             "before it. Every order is equally likely, just like shuffling real cards well.",
             files={"script.js": PU3},
             caption="The same cards, shuffled. Run it again for a new order.", height=440),
        Step("Face down, and flip",
             "Now each card shows `?`, and keeps its emoji hidden in `card.dataset.emoji`, information stored on "
             "the button itself. Clicking a card calls `flip`, which shows the emoji. `aria-label` tells a screen "
             "reader what each card is.",
             files={"script.js": PU4},
             caption="Click any card to turn it over.", height=440),
        Step("Find the pairs",
             "`first` and `second` remember the two cards turned over. When the second is turned, compare them. A "
             "match stays face up and turns green. Otherwise `setTimeout` waits 900 milliseconds, so you can see "
             "both, then calls `hide` to turn them back. `busy` stops you turning a third card while you wait.",
             files={"script.js": PU5},
             caption="Turn over two cards: a pair stays, anything else turns back.", height=440,
             tip="`null` means nothing: no card has been turned over yet."),
        Step("Moves, and a winner",
             "Count every two cards as one move, and count the pairs. When all eight pairs are found, the message "
             "says how many moves it took. The cards are now made by a function, `deal`, so the Play again button "
             "can deal a fresh shuffled board.",
             files={"index.html": PU_HTML6, "style.css": PU_CSS6, "script.js": PU6},
             caption="The finished Pair Up. Can you do it in 12 moves?", height=496),
    ],
    ["Sixteen cards appear face down, in a different order every game.", "A matching pair stays face up and turns green.",
     "Two cards that do not match turn back after a moment.", "You cannot turn over a third card while two are showing.",
     "Finding all eight pairs shows the number of moves, and Play again deals a new game."],
    [Challenge("Bigger board",
               "Make a board of 24 cards, twelve pairs, in six columns.",
               hint="Add four more emoji to the list, and change the grid to `repeat(6, 68px)` in the CSS."),
     Challenge("Against the clock",
               "Show how many seconds the game takes.",
               hint="Remember `Date.now()` when the cards are dealt. When the last pair is found, take that from "
                    "`Date.now()` again and divide by 1000 for seconds."),
     Challenge("Best score",
               "Remember the fewest moves ever, even after the page is closed.",
               hint="`localStorage.setItem(\"best\", moves)` saves a value in the browser, and "
                    "`localStorage.getItem(\"best\")` reads it back. It only works when the game is opened from a "
                    "file or a website, not inside the step's preview.")],
    """
## Timing

1. 10 minutes: steps 1 and 2.
2. 15 minutes: step 3. Act out the shuffle with real cards: it is a lovely algorithm to see.
3. 25 minutes: steps 4 to 6.

## Mistakes to look out for

1. Clicking the same card twice counts as a pair: the check `card === first` stops this.
2. Clicking very fast turns over three cards: the `busy` flag stops this.
3. `setTimeout(hide(), 900)` with brackets runs `hide` at once instead of after 900 milliseconds.
4. Emoji showing as empty boxes: an old computer's fonts may lack them. Letters or numbers work just as well.

## Going further

This is a state machine: the game is always in one of a few states (no card turned, one card turned, two cards turned and waiting) and each click moves it to the next. Drawing the states as a flowchart is a great extension.
""",
    words=[("state", "What the game is doing right now, kept in variables such as `first` and `busy`."),
           ("shuffle", "Putting a list in a random order, so that every order is equally likely."),
           ("createElement", "Makes a new part of the page, such as a button, from JavaScript."),
           ("setTimeout", "Runs a function once, after a wait in milliseconds.")],
    icon="i-grid")

# ------------------------------------------------------ day 5: treasure maze

TM_HTML = page("Treasure Maze", CANVAS + '    <p id="info">Click the maze, then use the arrow keys.</p>\n')
TM_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #2b2d42;
  color: white;
}

canvas {
  border-radius: 8px;
  max-width: 100%;
}"""

LEVEL1 = """  "############",
  "#P...#....C#",
  "#.##.#.##..#",
  "#.#C...#.#.#",
  "#.####.#.#.#",
  "#......#...#",
  "###.##.#.#.#",
  "#C....#..#E#",
  "############\""""

LEVEL2 = """  "############",
  "#P.#...#..C#",
  "#..#.#.#.#.#",
  "#.##.#...#.#",
  "#....###.#.#",
  "##.#...#...#",
  "#C.#.#.#.###",
  "#..#.#C...E#",
  "############\""""

TM_TOP = """const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const SIZE = 40;

// # is a wall, . is floor, P is the player, C is a coin and E is the exit
const level = [
""" + LEVEL1 + """
];
"""

TM1 = TM_TOP + """
function draw() {
  for (let y = 0; y < level.length; y++) {
    for (let x = 0; x < level[y].length; x++) {
      if (level[y][x] === "#") {
        ctx.fillStyle = "#3d348b";
      } else {
        ctx.fillStyle = "#f7ede2";
      }
      ctx.fillRect(x * SIZE, y * SIZE, SIZE, SIZE);
    }
  }
}

draw();"""

TM_LOAD = """
// turn the level into a grid of tiles we can change, and find the player
function load() {
  map = [];
  for (let y = 0; y < level.length; y++) {
    const row = level[y].split("");
    for (let x = 0; x < row.length; x++) {
      if (row[x] === "P") {
        player.x = x;
        player.y = y;
        row[x] = ".";
      }
    }
    map.push(row);
  }
}
"""

TM_DRAW2 = """
function draw() {
  for (let y = 0; y < map.length; y++) {
    for (let x = 0; x < map[y].length; x++) {
      const tile = map[y][x];
      if (tile === "#") {
        ctx.fillStyle = "#3d348b";
      } else {
        ctx.fillStyle = "#f7ede2";
      }
      ctx.fillRect(x * SIZE, y * SIZE, SIZE, SIZE);
      if (tile === "C") {
        ctx.fillStyle = "gold";
        ctx.beginPath();
        ctx.arc(x * SIZE + 20, y * SIZE + 20, 10, 0, Math.PI * 2);
        ctx.fill();
      }
      if (tile === "E") {
        ctx.fillStyle = "saddlebrown";
        ctx.fillRect(x * SIZE + 8, y * SIZE + 4, 24, 32);
      }
    }
  }
  // the player
  ctx.fillStyle = "tomato";
  ctx.beginPath();
  ctx.arc(player.x * SIZE + 20, player.y * SIZE + 20, 14, 0, Math.PI * 2);
  ctx.fill();
}
"""

TM2 = TM_TOP + "let map = [];\nconst player = { x: 0, y: 0 };\n" + TM_LOAD + TM_DRAW2 + "\nload();\ndraw();"

TM_KEYS3 = """
document.addEventListener("keydown", function (event) {
  let dx = 0;
  let dy = 0;
  if (event.key === "ArrowLeft") {
    dx = -1;
  }
  if (event.key === "ArrowRight") {
    dx = 1;
  }
  if (event.key === "ArrowUp") {
    dy = -1;
  }
  if (event.key === "ArrowDown") {
    dy = 1;
  }
  if (dx === 0 && dy === 0) {
    return;
  }
  event.preventDefault();
%s
  draw();
});
"""

TM3 = (TM_TOP + "let map = [];\nconst player = { x: 0, y: 0 };\n" + TM_LOAD + TM_DRAW2 + TM_KEYS3 % """  player.x = player.x + dx;
  player.y = player.y + dy;""" + "\nload();\ndraw();")

TM4 = (TM_TOP + "let map = [];\nconst player = { x: 0, y: 0 };\n" + TM_LOAD + TM_DRAW2 + TM_KEYS3 % """  // walls are solid
  if (map[player.y + dy][player.x + dx] === "#") {
    return;
  }
  player.x = player.x + dx;
  player.y = player.y + dy;""" + "\nload();\ndraw();")

TM_LOAD5 = S(TM_LOAD).replace("""      if (row[x] === "P") {
        player.x = x;
        player.y = y;
        row[x] = ".";
      }""", """      if (row[x] === "P") {
        player.x = x;
        player.y = y;
        row[x] = ".";
      }
      if (row[x] === "C") {
        coins = coins + 1;
      }""").replace("""  map = [];
  for""", """  map = [];
  coins = 0;
  for""")

TM_DRAW5 = S(TM_DRAW2).replace("""      if (tile === "E") {
        ctx.fillStyle = "saddlebrown";""", """      if (tile === "E") {
        // the exit is locked, brown, until every coin is collected
        if (coins > 0) {
          ctx.fillStyle = "saddlebrown";
        } else {
          ctx.fillStyle = "limegreen";
        }""").replace("""  ctx.arc(player.x * SIZE + 20, player.y * SIZE + 20, 14, 0, Math.PI * 2);
  ctx.fill();
}""", """  ctx.arc(player.x * SIZE + 20, player.y * SIZE + 20, 14, 0, Math.PI * 2);
  ctx.fill();
  info.textContent = "Coins left: " + coins + ". Moves: " + moves + ".";
}""")

TM_MOVE5 = """  const nx = player.x + dx;
  const ny = player.y + dy;
  const tile = map[ny][nx];
  // walls are solid, and the exit is locked while there are coins left
  if (tile === "#" || (tile === "E" && coins > 0)) {
    return;
  }
  player.x = nx;
  player.y = ny;
  moves = moves + 1;
  if (tile === "C") {
    map[ny][nx] = ".";
    coins = coins - 1;
  }"""

TM_STATE5 = """let map = [];
const player = { x: 0, y: 0 };
const info = document.getElementById("info");
let coins = 0;
let moves = 0;
"""

TM5 = TM_TOP + TM_STATE5 + TM_LOAD5 + TM_DRAW5 + TM_KEYS3 % TM_MOVE5 + "\nload();\ndraw();"

TM_WIN = """  if (won) {
    ctx.fillStyle = "rgba(0, 0, 0, 0.6)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "white";
    ctx.textAlign = "center";
    ctx.font = "bold 44px Arial";
    ctx.fillText("You escaped!", canvas.width / 2, 170);
    ctx.font = "bold 22px Arial";
    ctx.fillText("in " + moves + " moves", canvas.width / 2, 210);
    info.textContent = "You escaped in " + moves + " moves.";
  }
}"""

TM_DRAW6 = S(TM_DRAW5).replace("""  info.textContent = "Coins left: " + coins + ". Moves: " + moves + ".";
}""", """  info.textContent = "Coins left: " + coins + ". Moves: " + moves + ".";
""" + TM_WIN)

TM_MOVE6 = TM_MOVE5 + """
  if (tile === "E") {
    won = true;
  }"""

TM_KEYS6 = S(TM_KEYS3).replace("""  event.preventDefault();
%s""", """  event.preventDefault();
  if (won) {
    return;
  }
%s""")

TM6 = (TM_TOP + TM_STATE5 + "let won = false;\n" + TM_LOAD5 + TM_DRAW6 + TM_KEYS6 % TM_MOVE6 + "\nload();\ndraw();")

TM_TOP7 = """const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const SIZE = 40;

// # is a wall, . is floor, P is the player, C is a coin and E is the exit
const levels = [
  [
""" + "\n".join("  " + l for l in LEVEL1.split("\n")) + """
  ],
  [
""" + "\n".join("  " + l for l in LEVEL2.split("\n")) + """
  ]
];
"""

TM_LOAD7 = S(TM_LOAD5).replace("function load() {", "function load(n) {").replace(
    "  for (let y = 0; y < level.length; y++) {\n    const row = level[y].split(\"\");",
    "  for (let y = 0; y < levels[n].length; y++) {\n    const row = levels[n][y].split(\"\");")

TM_MOVE7 = TM_MOVE5 + """
  if (tile === "E") {
    if (level < levels.length - 1) {
      level = level + 1;
      load(level);
    } else {
      won = true;
    }
  }"""

TM_DRAW7 = S(TM_DRAW6).replace("""    ctx.fillText("You escaped!", canvas.width / 2, 170);""",
                            """    ctx.fillText("You escaped both!", canvas.width / 2, 170);""").replace(
    """    info.textContent = "You escaped in " + moves + " moves.";""",
    """    info.textContent = "You escaped both mazes in " + moves + " moves.";""").replace(
    """  info.textContent = "Coins left: " + coins + ". Moves: " + moves + ".";
  if (won) {""", """  info.textContent = "Maze " + (level + 1) + ". Coins left: " + coins + ". Moves: " + moves + ".";
  if (won) {""")

TM7 = (TM_TOP7 + TM_STATE5 + "let won = false;\nlet level = 0;\n" + TM_LOAD7 + TM_DRAW7 + TM_KEYS6 % TM_MOVE7
       + "\nload(level);\ndraw();")
assert "level[" not in TM7.replace("levels[", "")

DAY5 = Project(
    5, "treasure-maze", "Treasure Maze",
    "Build a maze from a few lines of text, then collect every coin to unlock the exit. Then design your own.",
    "50 to 60 minutes",
    ["Build a level from a grid of characters", "Use loops inside loops to draw a grid",
     "Move a player one square at a time, with solid walls", "Use game state to lock and unlock the exit"],
    ["A computer with a web browser and a keyboard", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Day 2, for the keyboard"],
    "This maze is drawn from text: each `#` is a wall, each `.` is floor, `C` is a coin and `E` is the exit. "
    "Change the letters and you have a new level, which is exactly how many real games store theirs. Collect "
    "every coin to open the exit, in as few moves as you can.",
    [
        Step("Draw the maze",
             "Choose **Day 5: Treasure Maze**. The level is a list of nine strings, twelve characters each: one "
             "string a row. Two loops, one inside the other, visit every square: `y` counts the rows and `x` the "
             "squares across each row. Walls are purple and floor is cream, 40 pixels a square, which makes a "
             "maze 480 by 360, the size of the canvas.",
             files={"index.html": TM_HTML, "style.css": TM_CSS, "script.js": TM1},
             caption="The maze, drawn from the text.", height=498),
        Step("Coins, an exit and you",
             "Strings cannot be changed, and coins will disappear as you collect them, so `load` turns each string "
             "into an array of single characters with `split(\"\")`. It also finds `P`, remembers where the player "
             "is, and puts floor there. `draw` adds gold coins, a brown door and the player.",
             files={"script.js": TM2},
             caption="Gold coins, the brown exit, and the player in the top left.", height=498),
        Step("Move with the arrow keys",
             "Each arrow key sets `dx` or `dy` to 1 or minus 1: which way to move across and down. The player moves "
             "one square, and the maze is drawn again. Try it: you can walk straight through the walls!",
             files={"script.js": TM3},
             caption="Click the maze and press the arrow keys. The walls do not stop you yet.", height=498),
        Step("Solid walls",
             "Before moving, look at the square you are moving into: `map[y][x]` is the tile at row `y`, square "
             "`x`. If it is a wall, do nothing.",
             files={"script.js": TM4},
             caption="Now the walls are solid.", height=498,
             watch="It is `map[y][x]`, the row first, then the square across. The other way round finds the wrong "
                   "square."),
        Step("Collect the coins",
             "Count the coins as the level loads. Stepping on a coin turns it into floor and takes one off the "
             "count. The exit stays shut while any coins are left: brown means locked, and it turns green when you "
             "have them all. The line under the maze shows the coins left and your moves.",
             files={"script.js": TM5},
             caption="Collect all three coins, and the exit turns green.", height=498),
        Step("Escape!",
             "Stepping onto the open exit wins. `won` stops the arrow keys, and `draw` darkens the maze and shows "
             "how many moves you took.",
             files={"script.js": TM6},
             caption="Reach the green exit to escape.", height=498),
        Step("A second maze",
             "Put both mazes in a list called `levels`, and keep the number of the current one in `level`. The "
             "exit of the first maze loads the second, and the exit of the last one wins. Adding a third maze now "
             "takes no new code at all: just another nine strings.",
             files={"script.js": TM7},
             caption="The finished Treasure Maze: two mazes to escape.", height=498),
    ],
    ["The maze matches the text, square for square.", "The player moves one square per key press and cannot go through walls.",
     "Coins disappear when collected, and the count goes down.", "The exit only opens once every coin is collected.",
     "Escaping the first maze loads the second, and escaping that one wins."],
    [Challenge("Your own maze",
               "Design a third maze and add it to the list.",
               hint="Plan it on squared paper first: 12 squares across and 9 down, with walls all round the edge, "
                    "one `P` and one `E`. Every string must be exactly 12 characters long."),
     Challenge("Keys and doors",
               "Add a key, `K`, that opens locked doors, `D`.",
               hint="Keep `let hasKey = false;`. Stepping on `K` sets it to true. A `D` square is solid while "
                    "`hasKey` is false, just like the locked exit."),
     Challenge("Enemies",
               "Add a ghost, `G`, that moves one square towards the player after every move.",
               hint="After the player moves, compare the ghost's x and y with the player's and move it one square "
                    "closer, unless a wall is in the way. If it lands on the player, restart the level.")],
    """
## Timing

1. 15 minutes: steps 1 and 2. Nested loops are the big idea: trace them on the board for a tiny 3 by 3 grid.
2. 20 minutes: steps 3 to 5.
3. 15 minutes: steps 6 and 7, then students design and swap mazes.

## Mistakes to look out for

1. A row with 11 or 13 characters: the maze draws crooked. Count them!
2. `map[x][y]` instead of `map[y][x]`.
3. A coin the player can never reach. Ask students to check each other's mazes.
4. The arrow keys scroll the page instead of moving the player: the game must be clicked first.

## Going further

A level stored as text is data, kept apart from the code that plays it. Professional games load their levels from files in just this way, and some let players build and share their own.
""",
    words=[("grid", "Rows and columns of squares, like a chess board."),
           ("nested loop", "A loop inside another loop: for every row, visit every square in it."),
           ("tile", "One square of the maze: a wall, floor, a coin or the exit."),
           ("level design", "Planning a game's maps so they are fun, fair and possible.")],
    icon="i-map")

# ------------------------------------------------------- day 6: gem jumper

GJ_HTML = page("Gem Jumper", CANVAS + "    <p>Click the game. Arrow keys to run, Up or Space to jump.</p>\n")
GJ_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #1b263b;
  color: white;
}

canvas {
  background: linear-gradient(#87ceeb, #e0f7ff);
  border-radius: 10px;
  max-width: 100%;
}"""

GJ_TOP = """const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const player = { x: 30, y: 200, w: 24, h: 24, vx: 0, vy: 0, onGround: false };

// each platform is a rectangle: the x and y of its top left corner, its width and its height
const platforms = [
%s  { x: 80, y: 260, w: 90, h: 14 },
  { x: 220, y: 210, w: 90, h: 14 },
  { x: 360, y: 160, w: 90, h: 14 },
  { x: 200, y: 110, w: 80, h: 14 },
  { x: 40, y: 90, w: 90, h: 14 }
];
"""
GROUND = "  { x: 0, y: 330, w: 480, h: 30 },\n"
GROUND5 = "  { x: 0, y: 330, w: 200, h: 30 },\n  { x: 280, y: 330, w: 200, h: 30 },\n"

GJ_DRAW_PLATFORMS = """  for (const p of platforms) {
    ctx.fillStyle = "sienna";
    ctx.fillRect(p.x, p.y, p.w, p.h);
    ctx.fillStyle = "limegreen";
    ctx.fillRect(p.x, p.y, p.w, 5);
  }
"""

GJ1 = GJ_TOP % GROUND + """
function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
""" + GJ_DRAW_PLATFORMS + """  ctx.fillStyle = "orange";
  ctx.fillRect(player.x, player.y, player.w, player.h);
}

draw();"""

GJ_GRAVITY = """  // gravity pulls down a little more every frame
  player.vy = player.vy + GRAVITY;
  const oldBottom = player.y + player.h;
  player.y = player.y + player.vy;
  // land on a platform if we were above it and have now gone through its top
  player.onGround = false;
  for (const p of platforms) {
    const across = player.x + player.w > p.x && player.x < p.x + p.w;
    if (across && player.vy >= 0 && oldBottom <= p.y && player.y + player.h >= p.y) {
      player.y = p.y - player.h;
      player.vy = 0;
      player.onGround = true;
    }
  }
"""

GJ_DRAW1 = """
function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
""" + GJ_DRAW_PLATFORMS + """  ctx.fillStyle = "orange";
  ctx.fillRect(player.x, player.y, player.w, player.h);
}
"""

GJ2 = (GJ_TOP % GROUND + "const GRAVITY = 0.5;\n" + GJ_DRAW1 + """
function update() {
""" + GJ_GRAVITY + """}

function loop() {
  update();
  draw();
  requestAnimationFrame(loop);
}

loop();""")

GJ_KEYS = """
document.addEventListener("keydown", function (event) {
  keys[event.key] = true;
  if (event.key === "ArrowLeft" || event.key === "ArrowRight" || event.key === "ArrowUp" || event.key === " ") {
    event.preventDefault();
  }
});

document.addEventListener("keyup", function (event) {
  keys[event.key] = false;
});
"""

GJ_RUN = """  // run left and right
  player.vx = 0;
  if (keys.ArrowLeft) {
    player.vx = -4;
  }
  if (keys.ArrowRight) {
    player.vx = 4;
  }
  // jump, but only from the ground
  if ((keys.ArrowUp || keys[" "]) && player.onGround) {
    player.vy = -10;
  }
  player.x = player.x + player.vx;
  // stay on the screen
  if (player.x < 0) {
    player.x = 0;
  }
  if (player.x > canvas.width - player.w) {
    player.x = canvas.width - player.w;
  }
"""

GJ3 = (GJ_TOP % GROUND + "const GRAVITY = 0.5;\nconst keys = {};\n" + GJ_DRAW1 + GJ_KEYS + """
function update() {
""" + GJ_RUN + GJ_GRAVITY + """}

function loop() {
  update();
  draw();
  requestAnimationFrame(loop);
}

loop();""")

GJ_GEMS = """
function makeGems() {
  gems = [
    { x: 125, y: 235, taken: false },
    { x: 265, y: 185, taken: false },
    { x: 405, y: 135, taken: false },
    { x: 240, y: 85, taken: false },
    { x: 85, y: 65, taken: false }
  ];
  collected = 0;
}
"""

GJ_COLLECT = """  // collect any gem the player touches
  for (const g of gems) {
    const touching = player.x < g.x + 8 && player.x + player.w > g.x - 8 &&
                     player.y < g.y + 10 && player.y + player.h > g.y - 10;
    if (!g.taken && touching) {
      g.taken = true;
      collected = collected + 1;
    }
  }
"""

GJ_DRAW_GEMS = """  for (const g of gems) {
    if (!g.taken) {
      ctx.fillStyle = "deepskyblue";
      ctx.beginPath();
      ctx.moveTo(g.x, g.y - 10);
      ctx.lineTo(g.x + 8, g.y);
      ctx.lineTo(g.x, g.y + 10);
      ctx.lineTo(g.x - 8, g.y);
      ctx.closePath();
      ctx.fill();
    }
  }
"""

GJ_DRAW4 = """
function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
""" + GJ_DRAW_PLATFORMS + GJ_DRAW_GEMS + """  ctx.fillStyle = "orange";
  ctx.fillRect(player.x, player.y, player.w, player.h);
  write("Gems: " + collected + " of " + gems.length, canvas.width / 2, 30, 20);
}
"""

WRITE_DARK = S(WRITE).replace('ctx.fillStyle = "white";', 'ctx.fillStyle = "#1b263b";')

GJ4 = (GJ_TOP % GROUND + "const GRAVITY = 0.5;\nconst keys = {};\nlet gems = [];\nlet collected = 0;\n" + WRITE_DARK
       + GJ_GEMS + GJ_DRAW4 + GJ_KEYS + """
function update() {
""" + GJ_RUN + GJ_GRAVITY + GJ_COLLECT + """}

function loop() {
  update();
  draw();
  requestAnimationFrame(loop);
}

makeGems();
loop();""")

GJ_WATER_DRAW = """  // the water
  ctx.fillStyle = "royalblue";
  ctx.fillRect(200, 340, 80, 20);
"""

GJ_FALL = """  // fell in the water: back to the start
  if (player.y > canvas.height) {
    player.x = 30;
    player.y = 200;
    player.vy = 0;
  }
"""

GJ_DRAW5 = S(GJ_DRAW4).replace("""  ctx.clearRect(0, 0, canvas.width, canvas.height);
""", """  ctx.clearRect(0, 0, canvas.width, canvas.height);
""" + GJ_WATER_DRAW, 1)

GJ5 = (GJ_TOP % GROUND5 + "const GRAVITY = 0.5;\nconst keys = {};\nlet gems = [];\nlet collected = 0;\n" + WRITE_DARK
       + GJ_GEMS + GJ_DRAW5 + GJ_KEYS + """
function update() {
""" + GJ_RUN + GJ_GRAVITY + GJ_COLLECT + GJ_FALL + """}

function loop() {
  update();
  draw();
  requestAnimationFrame(loop);
}

makeGems();
loop();""")

GJ_KEYS6 = S(GJ_KEYS).replace("""  if (event.key === "ArrowLeft" || event.key === "ArrowRight" || event.key === "ArrowUp" || event.key === " ") {
    event.preventDefault();
  }
""", """  if (event.key === "ArrowLeft" || event.key === "ArrowRight" || event.key === "ArrowUp" || event.key === " ") {
    event.preventDefault();
  }
  if ((event.key === "r" || event.key === "R") && won) {
    restart();
  }
""")

GJ_RESTART = """
function restart() {
  player.x = 30;
  player.y = 200;
  player.vy = 0;
  frames = 0;
  won = false;
  makeGems();
}
"""

GJ_DRAW6 = S(GJ_DRAW5).replace("""  write("Gems: " + collected + " of " + gems.length, canvas.width / 2, 30, 20);
}""", """  write("Gems: " + collected + " of " + gems.length + "   Time: " + Math.floor(frames / 60), canvas.width / 2, 30, 20);
  if (won) {
    write("You got every gem!", canvas.width / 2, 150, 36);
    write("in " + Math.floor(frames / 60) + " seconds. Press R to play again.", canvas.width / 2, 185, 18);
  }
}""")

GJ6 = (GJ_TOP % GROUND5 + "const GRAVITY = 0.5;\nconst keys = {};\nlet gems = [];\nlet collected = 0;\nlet frames = 0;\n"
       "let won = false;\n" + WRITE_DARK + GJ_GEMS + GJ_DRAW6 + GJ_KEYS6 + GJ_RESTART + """
function update() {
""" + GJ_RUN + GJ_GRAVITY + GJ_COLLECT + GJ_FALL + """  if (collected === gems.length) {
    won = true;
  }
}

function loop() {
  if (!won) {
    update();
    frames = frames + 1;
  }
  draw();
  requestAnimationFrame(loop);
}

makeGems();
loop();""")

GJ7 = S(GJ6).replace("""const player = { x: 30, y: 200, w: 24, h: 24, vx: 0, vy: 0, onGround: false };""",
                  """const player = { x: 30, y: 200, w: 24, h: 24, vx: 0, vy: 0, onGround: false, facing: 1 };""").replace(
    """  if (keys.ArrowLeft) {
    player.vx = -4;
  }
  if (keys.ArrowRight) {
    player.vx = 4;
  }""", """  if (keys.ArrowLeft) {
    player.vx = -4;
    player.facing = -1;
  }
  if (keys.ArrowRight) {
    player.vx = 4;
    player.facing = 1;
  }""").replace("""  ctx.fillStyle = "orange";
  ctx.fillRect(player.x, player.y, player.w, player.h);
  write(""", """  ctx.fillStyle = "orange";
  ctx.fillRect(player.x, player.y, player.w, player.h);
  // eyes that look the way the player is facing
  ctx.fillStyle = "white";
  ctx.fillRect(player.x + 5, player.y + 6, 6, 7);
  ctx.fillRect(player.x + 13, player.y + 6, 6, 7);
  ctx.fillStyle = "black";
  ctx.fillRect(player.x + 7 + player.facing, player.y + 8, 3, 4);
  ctx.fillRect(player.x + 15 + player.facing, player.y + 8, 3, 4);
  write(""")
assert "facing" in GJ7 and GJ7.count("player.facing") >= 4

DAY6 = Project(
    6, "gem-jumper", "Gem Jumper",
    "Make a platform game: run, jump between ledges, mind the water, and collect all five gems against the clock.",
    "50 to 60 minutes",
    ["Make things fall with gravity", "Jump, and land on platforms",
     "Check whether two rectangles overlap", "Put a whole game together: a goal, a hazard, a timer and a restart"],
    ["A computer with a web browser and a keyboard", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Days 1 to 3, for the game loop, keys and velocity"],
    "Every platform game needs the same few ideas: gravity pulls you down, the ground stops you, and a jump "
    "launches you up until gravity wins again. Today you will build them all, then add five gems to collect, "
    "water to avoid and a clock to beat.",
    [
        Step("The scene",
             "Choose **Day 6: Gem Jumper**. The CSS paints a sky behind the canvas. The platforms are an array of "
             "rectangles, each with a grassy green top, and the player is an orange square, for now floating in "
             "the air.",
             files={"index.html": GJ_HTML, "style.css": GJ_CSS, "script.js": GJ1},
             caption="The ground, five ledges and the player.", height=498),
        Step("Gravity",
             "Gravity is a speed downwards, `vy`, that grows a little every frame, so the player falls faster and "
             "faster. To land, check every platform: if the player's bottom was above the platform's top last frame "
             "and is level with it or below now, while it is across the platform, put the player on top and stop "
             "the fall.",
             files={"script.js": GJ2},
             caption="The player falls and lands on the ground.", height=498),
        Step("Run and jump",
             "The arrow keys set a speed across, `vx`. A jump sets `vy` to minus 10, a fast speed upwards, and gravity "
             "slows it, stops it and brings the player back down: a curve, just like a real jump. Only jump when "
             "`onGround`, or you could fly by pressing jump in mid air. Click the game and try to climb the "
             "ledges.",
             files={"script.js": GJ3},
             caption="Click the game, then run and jump up the ledges.", height=498),
        Step("Gems to collect",
             "Five gems, one above each ledge. Each frame, check whether the player's square overlaps each gem: two "
             "boxes overlap when each one's left edge is left of the other's right edge, and the same for top and "
             "bottom. A touched gem is taken. `write`, as in Balloon Pop, shows the count at the top in dark blue, "
             "which stands out on the pale sky.",
             files={"script.js": GJ4},
             caption="Collect the blue gems. The count is at the top.", height=498),
        Step("Mind the water",
             "Split the ground in two with a gap of water between. Falling below the canvas puts the player back at "
             "the start.",
             files={"script.js": GJ5},
             caption="Fall in the water and you start again.", height=498),
        Step("Win against the clock",
             "Count the frames since the start: sixty frames is one second. When every gem is collected the game "
             "stops and shows your time, and R starts again with all the gems back.",
             files={"script.js": GJ6},
             caption="Collect all five gems as fast as you can, then press R to try again.", height=498),
        Step("Give it a face",
             "Finally, some character. `facing` remembers which way the player last ran, 1 for right and minus 1 for "
             "left, and the eyes look that way.",
             files={"script.js": GJ7},
             caption="The finished Gem Jumper. Every gem, as fast as you can!", height=498),
    ],
    ["Gravity pulls the player down, and the player lands on top of platforms.", "The arrow keys run, and Up or Space jumps, only from the ground.",
     "Touching a gem collects it, and the count goes up.", "Falling in the water sends the player back to the start.",
     "Collecting every gem shows the time, and R starts again."],
    [Challenge("Double jump",
               "Let the player jump once more in mid air.",
               hint="Count jumps since the player last landed. Allow a jump when `onGround` or the count is 1, and "
                    "reset the count on landing. Use `keydown` for jumping, so holding the key does not use both "
                    "jumps at once."),
     Challenge("A moving platform",
               "Make one ledge slide left and right.",
               hint="Give it a `dx`. Each frame, add `dx` to its `x` and turn it round at the ends. A player standing "
                    "on it should move by `dx` too."),
     Challenge("A bigger world",
               "Make the level wider than the screen, with the view following the player.",
               hint="Keep a `cameraX`. Draw everything at `x - cameraX`, and set `cameraX` so the player stays near "
                    "the middle of the screen.")],
    """
## Timing

1. 10 minutes: step 1.
2. 20 minutes: steps 2 and 3. Gravity and jumping are the big ideas: sketch the jump's curve on the board, frame by frame.
3. 20 minutes: steps 4 to 7, then speedrun the level.

## Mistakes to look out for

1. The player falls through platforms: the landing check needs `oldBottom`, the bottom before this frame's move. Checking only the new position misses platforms at high speed.
2. Infinite jumping: the jump must check `player.onGround`.
3. `player.vy = 10` instead of `-10`: on a canvas, up is negative.
4. Gems that cannot be collected: check every gem can be reached from a platform.

## Going further

These few lines are a tiny physics engine. Changing `GRAVITY` and the jump speed changes how the whole game feels: let students tune them and discuss which settings are the most fun.
""",
    words=[("gravity", "A pull downwards, added to the fall speed every frame."),
           ("platform", "Something to stand on: here, a rectangle the player lands on from above."),
           ("overlap", "Two rectangles overlap when they cover some of the same space."),
           ("hazard", "Something to avoid, such as the water.")],
    icon="i-flag")

# The steps go back to holding plain text, so the rest of the site never
# meets S and its strict replace.
for _day in (DAY1, DAY2, DAY3, DAY4, DAY5, DAY6):
    for _step in _day.steps:
        if _step.files:
            _step.files = {k: str(v) for k, v in _step.files.items()}

TRACK = Track(
    "games", "Game making in JavaScript", "Games",
    "Make six games in JavaScript that run in any browser, from Balloon Pop to Gem Jumper, then three advanced "
    "ones: a tower defence, a slingshot physics game and a fruit slicer.",
    "Six games, written in JavaScript, the language every web browser understands. They are built in the site's "
    "Web Studio, so they work on any school computer, a Chromebook or a computer at home, with nothing to install "
    "and no account. Each step's game runs on its page, so you can play it as you build it, and Download saves "
    "your finished game as one file that plays anywhere. Then three advanced games add real game maths: aiming "
    "turrets, slingshot physics and slicing with a swipe.",
    "i-gamepad", "The Web Studio on this site, or Notepad and a browser: nothing to install",
    "/coding-club/web-studio/",
    SETUP,
    """
## Before the first session

1. Open the [Web Studio](/coding-club/web-studio/) on a club computer and play one of the finished games, to check the school's filter allows the site. Everything runs in the browser, so nothing needs installing, and it works on Chromebooks too.
2. Work is saved in each browser, on that computer. If students change computers between sessions, they should use **Download** or **Copy a link** at the end of each session. Every day also starts from its own starter, so nobody is ever stuck.
3. Keyboard games need a keyboard, and the game must be clicked before it hears the keys. Remind students of this every session!
4. The Web track's first days (HTML and CSS) help but are not needed: each game explains what it uses.

## Why JavaScript?

JavaScript runs in every web browser, so these games need no Python, no installer and no permission from IT. A downloaded game is one .html file that runs offline on any computer, which students love to take home and share.

## How the six games build up

Day 1 is drawing, the game loop and the mouse. Day 2 adds the keyboard and collisions, day 3 velocity and bouncing, day 4 state and a page built from code, day 5 grids and level design, and day 6 gravity and platforms.

## The advanced games

Turret Town, Sling Smash and Fruit Frenzy are bigger games, each about three sessions long, for students who have finished the six or for a second half term. They can be done in any order. Turret Town brings in angles and aiming with `Math.atan2` and drawing at an angle; Sling Smash brings in dragging, launch speeds, bouncing and toppling towers; Fruit Frenzy brings in swipes, the distance from a point to a line, and cutting shapes in half. Sling Smash and Fruit Frenzy work well on touch screens and tablets as well as with a mouse.
""",
    [DAY1, DAY2, DAY3, DAY4, DAY5, DAY6] + games_adv.ADVANCED,
    ["Any computer with a web browser, including a Chromebook", "A mouse and a keyboard",
     "The Web Studio on this site, or Notepad", "Nothing to install and no account"],
    "web", "#A3195B", games=True)
