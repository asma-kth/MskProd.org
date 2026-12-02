"""Coding Club, games track: the three advanced projects, bigger JavaScript
games built over two or three sessions. Each script is written once, with
tags saying at which step each line arrives (see staged)."""
from . import Step, Challenge, Project, Browser, staged


def page(title, canvas, help_text):
    """A game's index.html: a heading, the canvas and a line of help."""
    return """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>%s</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <h1>%s</h1>
    %s
    <p>%s</p>
    <script src="script.js"></script>
  </body>
</html>""" % (title, title, canvas, help_text)


def css(page_bg, canvas_bg, cursor="default"):
    return """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: %s;
  color: white;
  margin: 8px;
}

h1 {
  margin: 6px 0 10px;
}

canvas {
  background: %s;
  border-radius: 12px;
  max-width: 100%%;
  cursor: %s;
  touch-action: none;
}

p {
  margin: 8px 0 0;
  color: #cbd5e1;
}""" % (page_bg, canvas_bg, cursor)


# ----------------------------------------------------------- Turret Town

TT_HTML = page("Turret Town", '<canvas id="game" width="640" height="400"></canvas>',
               "Click the grass to build a turret for 50 coins. Click a turret to upgrade it.")
TT_HTML1 = page("Turret Town", '<canvas id="game" width="640" height="400"></canvas>',
                "Robots are coming. Keep them away from the core!")
TT_CSS = css("#14213d", "#69b85a", "pointer")

TT = '''// the canvas, and the pen that draws on it
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

// the map is 16 tiles across and 10 down, each 40 pixels square
const TILE = 40;
const COLS = 16;
const ROWS = 10;

// the path: the tiles where it turns, from the left edge to the core
const TURNS = [[0, 2], [4, 2], [4, 7], [9, 7], [9, 3], [13, 3], [13, 6], [15, 6]];
@6|const COST = 50;
@7|const RANGE = 110;
@12|const LAST_WAVE = 10;

// every tile on the path, written like "4,2", goes in a Set
const pathTiles = new Set();
for (let i = 0; i < TURNS.length - 1; i++) {
  let col = TURNS[i][0];
  let row = TURNS[i][1];
  // step one tile at a time towards the next turn
  while (col !== TURNS[i + 1][0] || row !== TURNS[i + 1][1]) {
    pathTiles.add(col + "," + row);
    col = col + Math.sign(TURNS[i + 1][0] - col);
    row = row + Math.sign(TURNS[i + 1][1] - row);
  }
}
pathTiles.add("15,6");
@2|let time = 0;
@3|let robots = [];
@4-9|let spawnTimer = 0;
@4-12|let lives = 10;
@6-12|let coins = 150;
@6|let turrets = [];
@8|let bolts = [];
@9-12|let wave = 0;
@9-12|let toSpawn = 0;
@9-12|let spawnTimer = 0;
@9-12|let restTimer = 120;
@10|let mouse = null;
@11|let sparks = [];
@12{
let lives, coins, wave, toSpawn, spawnTimer, restTimer;
let state = "playing";
@}

function drawMap() {
  for (let row = 0; row < ROWS; row++) {
    for (let col = 0; col < COLS; col++) {
      if (pathTiles.has(col + "," + row)) {
        ctx.fillStyle = "#e9cd94";
      } else if ((col + row) % 2 === 0) {
        ctx.fillStyle = "#74c365";
      } else {
        ctx.fillStyle = "#69b85a";
      }
      ctx.fillRect(col * TILE, row * TILE, TILE, TILE);
      // flowers on some of the grass: the sum picks the same tiles every frame, so they never jump about
      if (!pathTiles.has(col + "," + row) && (col * 7 + row * 3) % 5 === 0) {
        ctx.fillStyle = "#fef08a";
        ctx.beginPath();
        ctx.arc(col * TILE + 12, row * TILE + 27, 3, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = "#f9a8d4";
        ctx.beginPath();
        ctx.arc(col * TILE + 27, row * TILE + 14, 3, 0, Math.PI * 2);
        ctx.fill();
      }
    }
  }
}
@2{

function drawCore() {
  // the core sits on the last tile, and its glow grows and shrinks
  const x = 15 * TILE + TILE / 2;
  const y = 6 * TILE + TILE / 2;
  const glow = 17 + Math.sin(time / 12) * 5;
  ctx.fillStyle = "rgba(125, 249, 255, 0.35)";
  ctx.beginPath();
  ctx.arc(x, y, glow, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "#7df9ff";
  ctx.beginPath();
  ctx.moveTo(x, y - 15);
  ctx.lineTo(x + 10, y);
  ctx.lineTo(x, y + 15);
  ctx.lineTo(x - 10, y);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = "white";
  ctx.fillRect(x - 2, y - 8, 4, 6);
}
@}
@3{

// the middle of a tile, in pixels
function middle(tile) {
  return { x: tile[0] * TILE + TILE / 2, y: tile[1] * TILE + TILE / 2 };
}

@-9|function newRobot() {
@9|function newRobot(hp, speed) {
  const start = middle(TURNS[0]);
@-9|  return { x: start.x - TILE, y: start.y, next: 1, speed: 1, hp: 5, maxHp: 5, lookX: 1, lookY: 0, gone: false };
@9|  return { x: start.x - TILE, y: start.y, next: 1, speed: speed, hp: hp, maxHp: hp, lookX: 1, lookY: 0,
@9|           gone: false };
}

function moveRobots() {
  for (const r of robots) {
    // head for the next turn in the path
    const target = middle(TURNS[r.next]);
    const dx = target.x - r.x;
    const dy = target.y - r.y;
    const distance = Math.hypot(dx, dy);
    if (distance <= r.speed) {
      r.x = target.x;
      r.y = target.y;
      r.next = r.next + 1;
      if (r.next === TURNS.length) {
        // it reached the core
        r.gone = true;
@4|        lives = lives - 1;
@12{
        if (lives <= 0) {
          state = "lost";
        }
@}
      }
    } else {
      // dividing by the distance makes a step of 1 pixel towards the target
      r.lookX = dx / distance;
      r.lookY = dy / distance;
      r.x = r.x + r.lookX * r.speed;
      r.y = r.y + r.lookY * r.speed;
    }
  }
  robots = robots.filter(function (r) {
    return !r.gone;
  });
}

function drawRobot(r) {
@-5{
  ctx.fillStyle = "#9aa5b1";
  ctx.beginPath();
  ctx.arc(r.x, r.y, 12, 0, Math.PI * 2);
  ctx.fill();
@}
@5{
  // it bobs up and down as it walks
  const bob = Math.sin((time + r.x + r.y) / 4) * 2;
  // a shadow on the ground
  ctx.fillStyle = "rgba(0, 0, 0, 0.2)";
  ctx.beginPath();
  ctx.ellipse(r.x, r.y + 13, 12, 4, 0, 0, Math.PI * 2);
  ctx.fill();
  // the body
  ctx.fillStyle = "#9aa5b1";
  ctx.beginPath();
  ctx.arc(r.x, r.y - 2 + bob, 12, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "#c3cad3";
  ctx.beginPath();
  ctx.arc(r.x - 3, r.y - 6 + bob, 5, 0, Math.PI * 2);
  ctx.fill();
  // an antenna with a red light
  ctx.strokeStyle = "#5c6670";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(r.x, r.y - 14 + bob);
  ctx.lineTo(r.x, r.y - 21 + bob);
  ctx.stroke();
  ctx.fillStyle = "#ff4d4d";
  ctx.beginPath();
  ctx.arc(r.x, r.y - 22 + bob, 3, 0, Math.PI * 2);
  ctx.fill();
  // one big eye, looking the way it walks
  ctx.fillStyle = "#1d2b53";
  ctx.beginPath();
  ctx.arc(r.x + r.lookX * 4, r.y - 2 + r.lookY * 4 + bob, 5, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "#7df9ff";
  ctx.beginPath();
  ctx.arc(r.x + r.lookX * 6, r.y - 3 + r.lookY * 6 + bob, 2, 0, Math.PI * 2);
  ctx.fill();
@}
@8{
  // a health bar, once it has been hit
  if (r.hp < r.maxHp) {
    ctx.fillStyle = "#7f1d1d";
    ctx.fillRect(r.x - 13, r.y - 31, 26, 4);
    ctx.fillStyle = "#4ade80";
    ctx.fillRect(r.x - 13, r.y - 31, 26 * r.hp / r.maxHp, 4);
  }
@}
}
@}
@4{

function write(text, x, y, size, align) {
  ctx.fillStyle = "white";
  ctx.font = "bold " + size + "px Arial";
  ctx.textAlign = align;
  ctx.fillText(text, x, y);
}

function drawPanel() {
  // a dark strip along the top, see through, for the numbers
  ctx.fillStyle = "rgba(15, 23, 42, 0.75)";
  ctx.fillRect(0, 0, canvas.width, 30);
  write("Core " + lives, 12, 21, 16, "left");
@6|  write("Coins " + coins, 120, 21, 16, "left");
@9{
  if (wave > 0) {
    write("Wave " + wave, canvas.width - 12, 21, 16, "right");
  }
  if (toSpawn === 0 && robots.length === 0) {
    write("Next wave in " + Math.ceil(restTimer / 60), canvas.width / 2, 21, 16, "center");
  }
@}
}
@}
@6{

function canBuild(col, row) {
  // on the grass, below the strip at the top, and not on another turret
  if (row < 1 || col < 0 || col >= COLS || row >= ROWS || pathTiles.has(col + "," + row)) {
    return false;
  }
  for (const t of turrets) {
    if (t.col === col && t.row === row) {
      return false;
    }
  }
  return true;
}

function build(col, row) {
  if (canBuild(col, row) && coins >= COST) {
    coins = coins - COST;
@-13|    turrets.push({ col: col, row: row, x: col * TILE + TILE / 2, y: row * TILE + TILE / 2, angle: 0, cooldown: 0 });
@13|    turrets.push({ col: col, row: row, x: col * TILE + TILE / 2, y: row * TILE + TILE / 2, angle: 0, cooldown: 0,
@13|                   level: 1 });
  }
}

function drawTurret(t) {
  // the base
  ctx.fillStyle = "#475569";
  ctx.fillRect(t.x - 15, t.y - 15, 30, 30);
  ctx.fillStyle = "#64748b";
  ctx.beginPath();
  ctx.arc(t.x, t.y, 12, 0, Math.PI * 2);
  ctx.fill();
  // the barrel: move the pen to the turret, turn it, draw, then put the pen back
  ctx.save();
  ctx.translate(t.x, t.y);
  ctx.rotate(t.angle);
  ctx.fillStyle = "#1e293b";
  ctx.fillRect(0, -4, 22, 8);
@11{
  if (t.flash > 0) {
    // a flash at the end of the barrel as it fires
    ctx.fillStyle = "#fde047";
    ctx.beginPath();
    ctx.arc(25, 0, 6, 0, Math.PI * 2);
    ctx.fill();
    t.flash = t.flash - 1;
  }
@}
  ctx.restore();
@-13|  ctx.fillStyle = "#facc15";
@13{
  // the light on top shows its level: yellow, orange, then pink
  ctx.fillStyle = ["#facc15", "#fb923c", "#f472b6"][t.level - 1];
@}
  ctx.beginPath();
  ctx.arc(t.x, t.y, 5, 0, Math.PI * 2);
  ctx.fill();
}
@}
@7{

function nearestRobot(t) {
  // the closest robot in range, or null if there is none
  let best = null;
@-13|  let bestDistance = RANGE;
@13|  let bestDistance = RANGE + t.level * 10;
  for (const r of robots) {
    const d = Math.hypot(r.x - t.x, r.y - t.y);
    if (d < bestDistance) {
      best = r;
      bestDistance = d;
    }
  }
  return best;
}

function aimTurrets() {
  for (const t of turrets) {
    t.target = nearestRobot(t);
    if (t.target) {
      // atan2 gives the angle from the turret to the robot
      t.angle = Math.atan2(t.target.y - t.y, t.target.x - t.x);
    }
  }
}
@}
@8{

function fireTurrets() {
  for (const t of turrets) {
    if (t.cooldown > 0) {
      t.cooldown = t.cooldown - 1;
    } else if (t.target) {
      // a bolt from the end of the barrel, flying the way the barrel points
      bolts.push({ x: t.x + Math.cos(t.angle) * 22, y: t.y + Math.sin(t.angle) * 22,
                   dx: Math.cos(t.angle) * 7, dy: Math.sin(t.angle) * 7, life: 30, gone: false });
@-13|      t.cooldown = 30;
@13|      t.cooldown = 36 - t.level * 8;
@11|      t.flash = 4;
    }
  }
}

function moveBolts() {
  for (const b of bolts) {
    b.x = b.x + b.dx;
    b.y = b.y + b.dy;
    b.life = b.life - 1;
    if (b.life === 0) {
      b.gone = true;
    }
    for (const r of robots) {
      if (!b.gone && !r.gone && Math.hypot(r.x - b.x, r.y - b.y) < 14) {
        b.gone = true;
        r.hp = r.hp - 1;
        if (r.hp <= 0) {
          r.gone = true;
          coins = coins + 10;
@11|          explode(r.x, r.y);
        }
      }
    }
  }
  bolts = bolts.filter(function (b) {
    return !b.gone;
  });
  robots = robots.filter(function (r) {
    return !r.gone;
  });
}

function drawBolt(b) {
  ctx.fillStyle = "#fde047";
  ctx.beginPath();
  ctx.arc(b.x, b.y, 4, 0, Math.PI * 2);
  ctx.fill();
  // a short tail behind it
  ctx.strokeStyle = "rgba(253, 224, 71, 0.5)";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(b.x, b.y);
  ctx.lineTo(b.x - b.dx * 2, b.y - b.dy * 2);
  ctx.stroke();
}
@}
@9{

function updateWaves() {
  if (toSpawn > 0) {
    // the wave is still arriving: a robot every 50 frames
    spawnTimer = spawnTimer - 1;
    if (spawnTimer <= 0) {
      robots.push(newRobot(2 + wave * 2, Math.min(2, 0.8 + wave * 0.1)));
      toSpawn = toSpawn - 1;
      spawnTimer = 50;
    }
  } else if (robots.length === 0) {
@12{
    if (wave === LAST_WAVE) {
      state = "won";
      return;
    }
@}
    // the wave is over: rest, then start the next, with more robots
    restTimer = restTimer - 1;
    if (restTimer <= 0) {
      wave = wave + 1;
      toSpawn = 4 + wave * 2;
      restTimer = 240;
    }
  }
}
@}
@10{

function tileUnder(event) {
  // the tile under the mouse, in the canvas's own pixels
  const box = canvas.getBoundingClientRect();
  const x = (event.clientX - box.left) * canvas.width / box.width;
  const y = (event.clientY - box.top) * canvas.height / box.height;
  return { col: Math.floor(x / TILE), row: Math.floor(y / TILE) };
}

function drawPreview() {
  if (mouse === null) {
    return;
  }
  // light up the tile under the mouse: white if you can build, red if not
  if (canBuild(mouse.col, mouse.row)) {
    ctx.fillStyle = "rgba(255, 255, 255, 0.35)";
    ctx.fillRect(mouse.col * TILE, mouse.row * TILE, TILE, TILE);
    // and show how far a turret there would reach
    ctx.strokeStyle = "rgba(255, 255, 255, 0.8)";
    ctx.lineWidth = 2;
    ctx.setLineDash([6, 6]);
    ctx.beginPath();
    ctx.arc(mouse.col * TILE + TILE / 2, mouse.row * TILE + TILE / 2, RANGE, 0, Math.PI * 2);
    ctx.stroke();
    ctx.setLineDash([]);
  } else {
    ctx.fillStyle = "rgba(239, 68, 68, 0.4)";
    ctx.fillRect(mouse.col * TILE, mouse.row * TILE, TILE, TILE);
  }
}
@}
@11{

function explode(x, y) {
  // sparks fly out at random angles and speeds
  for (let i = 0; i < 18; i++) {
    const angle = Math.random() * Math.PI * 2;
    const speed = 1 + Math.random() * 3;
    sparks.push({ x: x, y: y, dx: Math.cos(angle) * speed, dy: Math.sin(angle) * speed, life: 30,
                  colour: ["#facc15", "#fb923c", "#cbd5e1"][i % 3] });
  }
}

function moveSparks() {
  for (const s of sparks) {
    s.x = s.x + s.dx;
    s.y = s.y + s.dy;
    s.dx = s.dx * 0.94;
    s.dy = s.dy * 0.94;
    s.life = s.life - 1;
  }
  sparks = sparks.filter(function (s) {
    return s.life > 0;
  });
}

function drawSpark(s) {
  // globalAlpha fades the spark out as its life runs down
  ctx.globalAlpha = s.life / 30;
  ctx.fillStyle = s.colour;
  ctx.beginPath();
  ctx.arc(s.x, s.y, 3, 0, Math.PI * 2);
  ctx.fill();
  ctx.globalAlpha = 1;
}
@}
@12{

function reset() {
  lives = 10;
  coins = 150;
  wave = 0;
  toSpawn = 0;
  spawnTimer = 0;
  restTimer = 120;
  robots = [];
  turrets = [];
  bolts = [];
  sparks = [];
  state = "playing";
  // two turrets to start you off
  build(3, 4);
  build(8, 5);
}

function drawEnd() {
  ctx.fillStyle = "rgba(15, 23, 42, 0.8)";
  ctx.fillRect(120, 130, 400, 140);
  if (state === "won") {
    write("Town saved!", canvas.width / 2, 190, 40, "center");
  } else {
    write("The core is lost", canvas.width / 2, 190, 40, "center");
  }
  write("Click to play again", canvas.width / 2, 235, 18, "center");
}
@}
@6{

canvas.addEventListener("click", function (event) {
@12{
  if (state !== "playing") {
    reset();
    return;
  }
@}
@-10|  // which tile was clicked, in the canvas's own pixels
@-10|  const box = canvas.getBoundingClientRect();
@-10|  const x = (event.clientX - box.left) * canvas.width / box.width;
@-10|  const y = (event.clientY - box.top) * canvas.height / box.height;
@-10|  build(Math.floor(x / TILE), Math.floor(y / TILE));
@10-13|  const tile = tileUnder(event);
@10-13|  build(tile.col, tile.row);
@13{
  const tile = tileUnder(event);
  // click a turret to upgrade it, up to level 3, or the grass to build one
  for (const t of turrets) {
    if (t.col === tile.col && t.row === tile.row) {
      if (t.level < 3 && coins >= t.level * 40) {
        coins = coins - t.level * 40;
        t.level = t.level + 1;
      }
      return;
    }
  }
  build(tile.col, tile.row);
@}
});
@}
@10{

canvas.addEventListener("mousemove", function (event) {
  mouse = tileUnder(event);
});

canvas.addEventListener("mouseleave", function () {
  mouse = null;
});
@}
@3{

@-12|function loop() {
@12|function update() {
@-12|  time = time + 1;
@4-9{
  spawnTimer = spawnTimer + 1;
  if (spawnTimer >= 70) {
    spawnTimer = 0;
@-9|    robots.push(newRobot());
  }
@}
@9|  updateWaves();
  moveRobots();
@7|  aimTurrets();
@8|  fireTurrets();
@8|  moveBolts();
@11|  moveSparks();
@12{
}

function loop() {
  time = time + 1;
  if (state === "playing") {
    update();
  }
@}
@}
@2{
@-3|
@-3|function loop() {
@-3|  time = time + 1;
  drawMap();
  drawCore();
@10|  drawPreview();
@6{
  for (const t of turrets) {
    drawTurret(t);
  }
@}
@3{
  for (const r of robots) {
    drawRobot(r);
  }
@}
@8{
  for (const b of bolts) {
    drawBolt(b);
  }
@}
@11{
  for (const s of sparks) {
    drawSpark(s);
  }
@}
@4|  drawPanel();
@12{
  if (state !== "playing") {
    drawEnd();
  }
@}
  requestAnimationFrame(loop);
}
@}

@3-9|robots.push(newRobot());
@6-12|// two turrets to start you off
@6-12|build(3, 4);
@6-12|build(8, 5);
@12|reset();
@-2|drawMap();
@2|loop();'''


def frames(files, n, update="update();"):
    """The finished game as it is after n frames of play, for its hero
    picture: the same code, run on a little before it is first drawn."""
    js = files["script.js"]
    last = js.rindex("\nloop();")
    ahead = ("\n// for the picture only: play on %d frames before drawing\nfor (let i = 0; i < %d; i++) {\n"
             "  time = time + 1;\n  %s\n}" % (n, n, update))
    out = dict(files)
    out["script.js"] = js[:last] + ahead + js[last:]
    return out


TT_STEPS = staged.steps(TT, 13, where="games/turret-town")
TT_FILES = [{"index.html": TT_HTML, "style.css": TT_CSS, "script.js": js} for js in TT_STEPS]
TT_H = 530
TT_FIT = (640, 400, 130)

ADV1 = Project(
    7, "turret-town", "Turret Town",
    "Defend your power core from waves of marching robots: build and upgrade turrets that aim and fire by "
    "themselves, with a winding path, coins, sparks and a game over.",
    "2 to 3 hours",
    ["Build a map from tiles, and a path from a list of turns",
     "Move things straight towards a target with `Math.hypot`",
     "Aim with `Math.atan2`, and draw at an angle with `rotate`",
     "Keep robots, turrets, bolts and sparks in arrays of objects",
     "Run waves, coins, upgrades, and winning and losing"],
    ["A computer with a web browser and a mouse",
     "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Days 1 to 6 of the games track, especially Balloon Pop and Gem Jumper"],
    "In a tower defence game, enemies march along a path towards something you must protect, and you stop "
    "them by building towers beside the path. You never fire a shot yourself: the skill is in where you build, "
    "and what you spend your coins on.\n\n"
    "Turret Town has a winding path, a glowing power core, robots that march in waves, getting tougher each "
    "time, and turrets that find the nearest robot, turn to face it and fire. Destroyed robots pay coins, which "
    "build more turrets and upgrade them. The finished game is about 500 lines of JavaScript, built in thirteen "
    "steps over about three sessions.",
    [
        Step("The map",
             "Choose **Advanced 1: Turret Town** in the Web Studio. The map is 16 tiles across and 10 down, each "
             "40 pixels square, drawn by two loops, one inside the other.\n\n"
             "The path is kept as `TURNS`: only the tiles where it turns, from the left edge to the core. A loop "
             "walks from each turn to the next, one tile at a time, and adds every tile it passes to `pathTiles`. "
             "That is a **Set**: a collection you can ask whether something is in it, with `has`. `Math.sign` "
             "gives 1, minus 1 or 0, so adding it takes one step towards the next turn.\n\n"
             "`drawMap` colours path tiles sandy and grass tiles in two greens. Flowers go on the grass tiles "
             "where `(col * 7 + row * 3) % 5` is 0: a pattern that looks random, but picks the same tiles every "
             "time, so the flowers never jump about.",
             files=TT_FILES[0], caption="The map: grass, flowers and a winding path.", height=TT_H, fit=TT_FIT),
        Step("The power core",
             "Here comes the game loop, as in Balloon Pop: `loop` draws everything, then asks for the next "
             "frame. `time` counts the frames.\n\n"
             "The core is a crystal on the last tile, with a see through glow round it. An `rgba` colour has a "
             "fourth number, from 0 for invisible to 1 for solid. `Math.sin(time / 12)` swings smoothly between "
             "minus 1 and 1, so the glow grows and shrinks.",
             files=TT_FILES[1], caption="The core glows at the end of the path.", height=TT_H, fit=TT_FIT),
        Step("A robot on the march",
             "A robot is an object: where it is, `next`, the number of the turn it is heading for, and its "
             "speed. Each frame, `moveRobots` works out how far it is to that turn: `Math.hypot(dx, dy)` uses "
             "Pythagoras to give the straight line distance.\n\n"
             "Dividing `dx` and `dy` by the distance gives a step exactly 1 pixel long, pointing straight at the "
             "turn, so multiplying by `speed` moves the robot that many pixels towards it. Close enough, and it "
             "heads for the next turn instead. After the last turn it has reached the core, and it is marked "
             "`gone`, so `filter` takes it out of the array.",
             files=TT_FILES[2], caption="A robot marches along the path, turning at each corner.", height=TT_H, fit=TT_FIT),
        Step("Robot after robot",
             "`spawnTimer` counts frames, and every 70 frames a new robot joins the end of `robots`. Each robot "
             "that reaches the core takes one of its 10 lives.\n\n"
             "A strip along the top shows the lives. Its colour is see through, so the map shows underneath, and "
             "`write` puts the words on it, lined up on the left.",
             files=TT_FILES[3], caption="A robot every 70 frames. Each one that reaches the core costs a life.",
             height=TT_H, fit=TT_FIT),
        Step("Robots with character",
             "Time to make the robots look the part: a shadow, drawn with `ellipse`, a round body with a shine, "
             "an antenna with a red light, and one big eye.\n\n"
             "The eye looks the way the robot is walking, using `lookX` and `lookY`, the direction worked out in "
             "`moveRobots`. Every robot bobs up and down with `Math.sin`, and adding its x and y to the time means "
             "they do not all bob together.",
             files=TT_FILES[4], caption="Robots with shadows, antennas and eyes that look where they are going.",
             height=TT_H, fit=TT_FIT),
        Step("Build turrets",
             "A click on the canvas becomes a tile: the mouse's position in the canvas's own pixels, divided by "
             "the size of a tile and rounded down with `Math.floor`. `canBuild` says no to path tiles, to tiles "
             "under the strip at the top, and to tiles that already have a turret.\n\n"
             "A turret costs 50 coins, out of the 150 you start with, and two are built for you at the bottom of "
             "the script. For now the turrets just sit there.",
             files=TT_FILES[5], caption="Click the grass to build a turret for 50 coins.", height=TT_H, fit=TT_FIT),
        Step("Take aim",
             "`nearestRobot` checks every robot and keeps the closest one within `RANGE`, 110 pixels, or gives "
             "back `null` if there is none. `Math.atan2(dy, dx)` gives the angle from the turret to that robot, in "
             "radians.\n\n"
             "To draw the barrel at that angle, `ctx.save()` remembers how the pen is set up, `ctx.translate` "
             "moves the pen's starting point to the turret, and `ctx.rotate` turns the canvas round that point. A "
             "rectangle drawn pointing right now points at the robot. `ctx.restore()` puts the pen back, so "
             "nothing else comes out turned.",
             files=TT_FILES[6], caption="Each turret turns to face the nearest robot in range.", height=TT_H, fit=TT_FIT),
        Step("Fire!",
             "When its `cooldown` reaches 0, a turret with a target fires a bolt from the end of its barrel. The "
             "cosine and sine of the angle say how far across and how far down to go, so the bolt flies exactly "
             "the way the barrel points, 7 pixels a frame.\n\n"
             "A bolt that comes within 14 pixels of a robot hits it: the robot loses one health and the bolt is "
             "gone. A robot with no health left is destroyed, and pays 10 coins. Once a robot has been hit, a "
             "health bar shows over it, its green part as wide as the health it has left.",
             files=TT_FILES[7], caption="Turrets fire, robots lose health, and destroyed robots pay 10 coins.",
             height=TT_H, fit=TT_FIT),
        Step("Waves",
             "Robots now come in **waves**. While `toSpawn` is more than 0, a robot arrives every 50 frames. "
             "When a wave has all arrived and every robot is gone, `restTimer` counts down a short rest, then the "
             "next wave starts with two more robots than the last.\n\n"
             "Every wave's robots have more health and walk a little faster, up to 2 pixels a frame, so you will "
             "need more turrets as the game goes on. `Math.min` gives the smaller of two numbers.",
             files=TT_FILES[8], caption="The robots come in waves, each bigger and tougher than the last.",
             height=TT_H, fit=TT_FIT),
        Step("Show where you can build",
             "Moving the mouse over the map now lights up the tile under it: white where you could build, with a "
             "dashed circle showing how far a turret there would reach, and red where you cannot. "
             "`ctx.setLineDash([6, 6])` draws lines as 6 pixel dashes with 6 pixel gaps, and `setLineDash([])` "
             "goes back to solid lines.\n\n"
             "`tileUnder` turns the mouse's position into a tile, and now both the click and the mouse moving use "
             "it, so that sum is only written once.",
             files=TT_FILES[9],
             caption="Move the mouse over the grass: the circle shows how far a turret there would reach.",
             height=TT_H, fit=TT_FIT),
        Step("Flashes and explosions",
             "Each shot makes a yellow flash at the end of the barrel for 4 frames. A destroyed robot bursts into "
             "18 sparks, each flying off at a random angle and speed.\n\n"
             "Every frame the sparks slow down, by multiplying their speed by 0.94, and fade: "
             "`ctx.globalAlpha` makes everything drawn after it see through, so setting it from the spark's life "
             "takes it from solid to invisible. It must go back to 1 afterwards, or everything would fade.",
             files=TT_FILES[10], caption="Flashes as the turrets fire, and sparks as robots are destroyed.",
             height=TT_H, fit=TT_FIT),
        Step("Win or lose",
             "`state` says whether the game is \"playing\", \"won\" or \"lost\". The core losing its last life "
             "loses the game, and clearing all ten waves wins it.\n\n"
             "The loop is split in two. `update` moves everything, and only runs while playing; the drawing "
             "carries on, so the end panel can sit over the frozen game. `reset` sets every variable back to the "
             "start, and a click on the end panel calls it.",
             files=TT_FILES[11], caption="Lose the core and it is all over. Click to try again.", height=TT_H, fit=TT_FIT),
        Step("Upgrades",
             "Clicking a turret now upgrades it, up to level 3, for 40 coins times its level. Each level fires "
             "faster, because its `cooldown` is shorter, and reaches 10 pixels further.\n\n"
             "The light on top shows the level: an array of three colours, picked with `t.level - 1`, because "
             "arrays count from 0. Now play: can you save the town from all ten waves?",
             files=TT_FILES[12], caption="The finished Turret Town. Click a turret to upgrade it.", height=TT_H, fit=TT_FIT),
    ],
    ["The path winds from the left edge to the core, and the core's glow grows and shrinks.",
     "Robots follow the path, turning at every corner, and look the way they walk.",
     "Clicking the grass builds a turret for 50 coins, but clicking the path does not.",
     "Turrets turn to face the nearest robot in range, and fire.",
     "A hit robot shows a health bar, and a destroyed one bursts into sparks and pays 10 coins.",
     "Each wave is bigger and tougher, with a rest between waves.",
     "Losing all ten lives ends the game, and a click starts it again.",
     "Clicking a turret upgrades it, and its light changes colour."],
    [Challenge("Sell a turret",
               "Right click a turret to sell it for 25 coins.",
               hint="Listen for `\"contextmenu\"` on the canvas, and call `event.preventDefault()` so the "
                    "browser's own menu does not open. Find the turret on that tile, add 25 coins, and remove it "
                    "with `filter`."),
     Challenge("A frost turret",
               "Add a second kind of turret, built with F held down, that slows robots instead of hurting them.",
               hint="Give each turret a `kind`. A frost bolt sets the robot's `slow` to 120 frames instead of "
                    "taking health. In `moveRobots`, use half the speed while `slow` is more than 0, and count "
                    "it down. Draw frost turrets in pale blue."),
     Challenge("Aim ahead",
               "Fast robots dodge bolts, because a turret aims where a robot is, not where it will be. Make the "
               "turrets aim ahead.",
               hint="A bolt takes about `distance / 7` frames to arrive. Aim at the robot's position plus "
                    "`lookX * speed` and `lookY * speed`, times that many frames.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 5: the map, the core, and robots that walk the path. Step 3's moving towards a target is the big idea: draw the right angled triangle of `dx`, `dy` and the distance on the board.
2. Session 2, steps 6 to 9: building, aiming, firing and waves. Before step 7, show what the angle from a turret to a robot means with a protractor: `atan2` is the computer's protractor.
3. Session 3, steps 10 to 13: the build preview, effects, winning and losing, and upgrades. Then let students balance their games, changing costs, health and speeds, and test them on a partner.

Each step's game can be opened in the Web Studio from its page, so a student who misses a session can pick up from the last step they finished.

## Mistakes to look out for

1. Robots fly off the map at the first corner: `dx` and `dy` are not divided by the distance, or `r.next` is not moved on.
2. *TypeError: Cannot read properties of undefined*: a robot is still moving after the last turn. `gone` must be set when `next` reaches `TURNS.length`, and `filter` must remove it.
3. The barrel never turns, or the whole map spins: `ctx.save()` and `ctx.restore()` must go in pairs round the turn.
4. Clicks build in the wrong tile on a small screen: the click position must be scaled by `canvas.width / box.width`.
5. Everything slowly fades away: `ctx.globalAlpha` was not set back to 1 after drawing a spark.

## Going further

Tower defence is a game of balance: cost, health, speed and range all trade off against each other. Ask students to change one number at a time and predict what will happen before they test it. That is exactly how professional designers tune their games.
""",
    words=[("tile", "One square of the map: here, 40 pixels square."),
           ("Set", "A collection that can quickly say whether something is in it."),
           ("Math.hypot", "The straight line distance from how far across and how far down, by Pythagoras."),
           ("Math.atan2", "The angle of a line, from how far down and how far across it goes."),
           ("rotate", "Turning the canvas, so that shapes are drawn at an angle."),
           ("wave", "A group of enemies that arrive together.")],
    result=Browser("", "Turret Town, part way through a game",
                   files=frames(TT_FILES[12], 1500, 'if (state === "playing") {\n    update();\n  }'), height=TT_H, fit=TT_FIT),
    icon="i-shield")

# ----------------------------------------------------------- Sling Smash

SS_HTML = page("Sling Smash", '<canvas id="game" width="640" height="400"></canvas>',
               "Drag the ball back, aim, and let go to pop every slime.")
SS_CSS = css("#1e293b", "#cde7ff", "grab")

SS = '''// the canvas, and the pen that draws on it
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const GROUND = 350;
@2|// where the ball sits in the slingshot
@2|const ANCHOR = { x: 120, y: 262 };
@3|const MAX_PULL = 90;
@4|const GRAVITY = 0.25;
@4|const POWER = 0.18;
@7-11|// the tower: each block is [x, y, width, height]
@7-11|const TOWER = [[420, 290, 20, 60], [500, 290, 20, 60], [410, 272, 120, 18], [450, 232, 40, 40]];
@10-11|const SLIMES = [[470, 335], [470, 217]];
@11{
// each level: blocks as [x, y, width, height], with "stone" for stone blocks, and slimes as [x, y]
const LEVELS = [
  { blocks: [[420, 290, 20, 60], [500, 290, 20, 60], [410, 272, 120, 18], [450, 232, 40, 40]],
    slimes: [[470, 335], [470, 217]] },
  { blocks: [[380, 270, 40, 80, "stone"], [540, 270, 40, 80, "stone"], [370, 252, 60, 18], [530, 252, 60, 18],
             [470, 310, 40, 40]],
    slimes: [[400, 237], [560, 237], [490, 295]] },
  { blocks: [[430, 310, 40, 40], [470, 310, 40, 40], [510, 310, 40, 40], [450, 270, 40, 40], [490, 270, 40, 40],
             [470, 230, 40, 40, "stone"]],
    slimes: [[490, 215], [400, 335], [585, 335]] }
];
@}
@2|let time = 0;
@2-4|let ball = { x: ANCHOR.x, y: ANCHOR.y, r: 11, state: "ready" };
@4|let ball;
@7|let blocks = [];
@10|let slimes = [];
@10|let drops = [];
@10|let score = 0;
@11|let level = 0;
@11|let ballsLeft = 3;
@11|let state = "playing";
@11|let clearTimer = 0;
@12{
let clouds = [{ x: 60, y: 60, size: 1 }, { x: 300, y: 40, size: 1.3 }, { x: 470, y: 120, size: 0.8 }];
@}

function drawScene() {
  // the sky: a gradient, from deep blue at the top to pale blue at the ground
  const sky = ctx.createLinearGradient(0, 0, 0, GROUND);
  sky.addColorStop(0, "#4f86f7");
  sky.addColorStop(1, "#cde7ff");
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, canvas.width, GROUND);
  // the sun
  ctx.fillStyle = "#fff4b0";
  ctx.beginPath();
  ctx.arc(560, 70, 32, 0, Math.PI * 2);
  ctx.fill();
@12{
  // clouds, each made of three circles
  ctx.fillStyle = "rgba(255, 255, 255, 0.9)";
  for (const c of clouds) {
    ctx.beginPath();
    ctx.arc(c.x, c.y, 16 * c.size, 0, Math.PI * 2);
    ctx.arc(c.x + 20 * c.size, c.y - 8 * c.size, 20 * c.size, 0, Math.PI * 2);
    ctx.arc(c.x + 42 * c.size, c.y, 15 * c.size, 0, Math.PI * 2);
    ctx.fill();
  }
@}
  // hills: big circles, mostly under the ground, so only their tops show
  ctx.fillStyle = "#9ad897";
  ctx.beginPath();
  ctx.arc(170, GROUND + 140, 230, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "#86cc82";
  ctx.beginPath();
  ctx.arc(520, GROUND + 190, 280, 0, Math.PI * 2);
  ctx.fill();
  // the ground, with a darker edge of grass
  ctx.fillStyle = "#5aa651";
  ctx.fillRect(0, GROUND, canvas.width, canvas.height - GROUND);
  ctx.fillStyle = "#4a9442";
  ctx.fillRect(0, GROUND, canvas.width, 6);
}
@2{

function drawSlingshot() {
  // a wooden Y: thick lines with round ends
  ctx.strokeStyle = "#7c4a21";
  ctx.lineCap = "round";
  ctx.lineWidth = 12;
  ctx.beginPath();
  ctx.moveTo(ANCHOR.x, GROUND);
  ctx.lineTo(ANCHOR.x, ANCHOR.y + 40);
  ctx.lineTo(ANCHOR.x - 16, ANCHOR.y);
  ctx.moveTo(ANCHOR.x, ANCHOR.y + 40);
  ctx.lineTo(ANCHOR.x + 16, ANCHOR.y);
  ctx.stroke();
}
@3{

function drawBand(fromX) {
  // an elastic band from the top of one prong to the ball
  ctx.strokeStyle = "#3b2414";
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.moveTo(fromX, ANCHOR.y);
  ctx.lineTo(ball.x, ball.y);
  ctx.stroke();
}
@}

function drawBall() {
  ctx.fillStyle = "#ff4f9a";
  ctx.beginPath();
  ctx.arc(ball.x, ball.y, ball.r, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "rgba(255, 255, 255, 0.7)";
  ctx.beginPath();
  ctx.arc(ball.x - 4, ball.y - 4, 4, 0, Math.PI * 2);
  ctx.fill();
}
@}
@3{

function pointer(event) {
  // where the pointer is, in the canvas's own pixels
  const box = canvas.getBoundingClientRect();
  return { x: (event.clientX - box.left) * canvas.width / box.width,
           y: (event.clientY - box.top) * canvas.height / box.height };
}

canvas.addEventListener("pointerdown", function (event) {
@11{
  if (state !== "playing") {
    // a click on the end panel: the next level, or this one again
    if (state === "cleared") {
      level = (level + 1) % LEVELS.length;
    }
    startLevel();
    return;
  }
@}
  const p = pointer(event);
  // grab the ball if the pointer is near it
  if (ball.state === "ready" && Math.hypot(p.x - ball.x, p.y - ball.y) < 40) {
    ball.state = "aiming";
    canvas.setPointerCapture(event.pointerId);
  }
});

canvas.addEventListener("pointermove", function (event) {
  if (ball.state !== "aiming") {
    return;
  }
  const p = pointer(event);
  // how far back it is pulled, but never more than MAX_PULL
  let dx = p.x - ANCHOR.x;
  let dy = p.y - ANCHOR.y;
  const pull = Math.hypot(dx, dy);
  if (pull > MAX_PULL) {
    dx = dx / pull * MAX_PULL;
    dy = dy / pull * MAX_PULL;
  }
  ball.x = ANCHOR.x + dx;
  ball.y = ANCHOR.y + dy;
});

canvas.addEventListener("pointerup", function () {
  if (ball.state !== "aiming") {
    return;
  }
@-4{
  // for now, the ball springs back
  ball.x = ANCHOR.x;
  ball.y = ANCHOR.y;
  ball.state = "ready";
@}
@4{
  // let go: the further it was pulled, the faster it flies, the opposite way
  ball.vx = (ANCHOR.x - ball.x) * POWER;
  ball.vy = (ANCHOR.y - ball.y) * POWER;
  ball.state = "flying";
@}
});
@}
@4{

function loadBall() {
  ball = { x: ANCHOR.x, y: ANCHOR.y, vx: 0, vy: 0, r: 11, state: "ready", rest: 0 };
}

function moveBall() {
  if (ball.state !== "flying") {
    return;
  }
  // gravity adds a little to the speed down, every frame
  ball.vy = ball.vy + GRAVITY;
  ball.x = ball.x + ball.vx;
  ball.y = ball.y + ball.vy;
@5{
  // bounce on the ground, losing some speed each time
  if (ball.y + ball.r > GROUND) {
    ball.y = GROUND - ball.r;
    ball.vy = -ball.vy * 0.55;
    ball.vx = ball.vx * 0.8;
  }
  // count the frames it has been almost still on the ground
  if (Math.abs(ball.vx) < 0.3 && Math.abs(ball.vy) < 1 && ball.y + ball.r >= GROUND - 1) {
    ball.rest = ball.rest + 1;
  }
@}
@8{
  // crash into any standing block
  for (const b of blocks) {
    if (!b.flying && circleHitsBox(ball, b)) {
      knock(b, ball.vx * 0.5, ball.vy * 0.5 - 1);
      ball.vx = -ball.vx * 0.3;
      ball.vy = ball.vy * 0.5;
    }
  }
@}
  // off the side, or still for a while: load the next ball
@-5|  if (ball.x > canvas.width + 40 || ball.y > canvas.height + 40) {
@5|  if (ball.x > canvas.width + 40 || ball.x < -40 || ball.rest > 40) {
@-11|    loadBall();
@11|    nextBall();
  }
}
@}
@6{

function drawPath() {
  // pretend to fly the ball, without really moving it, and put a dot every third frame
  let x = ball.x;
  let y = ball.y;
  let vx = (ANCHOR.x - ball.x) * POWER;
  let vy = (ANCHOR.y - ball.y) * POWER;
  ctx.fillStyle = "rgba(255, 255, 255, 0.9)";
  for (let i = 1; i <= 45; i++) {
    vy = vy + GRAVITY;
    x = x + vx;
    y = y + vy;
    if (i % 3 === 0) {
      ctx.beginPath();
      ctx.arc(x, y, 3 - i / 30, 0, Math.PI * 2);
      ctx.fill();
    }
  }
}
@}
@7{

function makeBlocks() {
  blocks = [];
@-11|  for (const b of TOWER) {
@11|  for (const b of LEVELS[level].blocks) {
    blocks.push({ x: b[0], y: b[1], w: b[2], h: b[3], stone: b[4] === "stone", vx: 0, vy: 0, angle: 0, spin: 0,
                  flying: false });
  }
}

function drawBlock(b) {
  // move the pen to the middle of the block and turn it, so a spinning block is drawn turned
  ctx.save();
  ctx.translate(b.x + b.w / 2, b.y + b.h / 2);
  ctx.rotate(b.angle);
  if (b.stone) {
    ctx.fillStyle = "#9ca3af";
    ctx.strokeStyle = "#6b7280";
  } else {
    ctx.fillStyle = "#d39b5b";
    ctx.strokeStyle = "#8a5a2b";
  }
  ctx.lineWidth = 3;
  ctx.fillRect(-b.w / 2, -b.h / 2, b.w, b.h);
  ctx.strokeRect(-b.w / 2 + 1.5, -b.h / 2 + 1.5, b.w - 3, b.h - 3);
  // a line across the middle, like a plank or a crack
  ctx.lineWidth = 2;
  ctx.beginPath();
  if (b.w > b.h) {
    ctx.moveTo(-b.w / 2 + 4, 0);
    ctx.lineTo(b.w / 2 - 4, 0);
  } else {
    ctx.moveTo(0, -b.h / 2 + 4);
    ctx.lineTo(0, b.h / 2 - 4);
  }
  ctx.stroke();
  ctx.restore();
}
@}
@8{

function circleHitsBox(c, b) {
  // the point of the box closest to the middle of the circle: if that is nearer than the radius, they touch
  const nearX = Math.max(b.x, Math.min(c.x, b.x + b.w));
  const nearY = Math.max(b.y, Math.min(c.y, b.y + b.h));
  return Math.hypot(c.x - nearX, c.y - nearY) < c.r;
}

function knock(b, vx, vy) {
  // a block that is knocked flies off, spinning
  b.flying = true;
  b.vx = vx;
  b.vy = vy;
  b.spin = vx * 0.03;
}

function settle(b) {
  // land lying flat, whichever way round is nearest
  const quarter = Math.round(b.angle / (Math.PI / 2));
  if (quarter % 2 !== 0) {
    // on its side: swap the width and the height, keeping its middle
    const middle = b.x + b.w / 2;
    const w = b.h;
    b.h = b.w;
    b.w = w;
    b.x = middle - b.w / 2;
  }
  b.y = GROUND - b.h;
  b.angle = 0;
  b.flying = false;
}

function moveBlocks() {
  for (const b of blocks) {
    if (b.flying) {
      b.vy = b.vy + GRAVITY;
      b.x = b.x + b.vx;
      b.y = b.y + b.vy;
      b.angle = b.angle + b.spin;
      if (b.y + b.h > GROUND) {
        settle(b);
      }
@9{
      // a flying block knocks any standing block it hits
      for (const other of blocks) {
        if (!other.flying && other !== b && overlap(b, other)) {
          knock(other, b.vx * 0.7, b.vy * 0.4);
        }
      }
@}
    }
  }
@9{
  // a standing block with nothing under it falls
  for (const b of blocks) {
    if (!b.flying && b.y + b.h < GROUND - 1 && !supported(b)) {
      knock(b, 0, 0);
    }
  }
@}
}
@}
@9{

function overlap(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

function supported(b) {
  // is a standing block right under this one?
  for (const other of blocks) {
    if (other !== b && !other.flying && other.x < b.x + b.w && other.x + other.w > b.x &&
        Math.abs(other.y - (b.y + b.h)) < 2) {
      return true;
    }
  }
  return false;
}
@}
@10{

function makeSlimes() {
  slimes = [];
@-11|  for (const s of SLIMES) {
@11|  for (const s of LEVELS[level].slimes) {
    slimes.push({ x: s[0], y: s[1], r: 15, vy: 0, falling: false, popped: false });
  }
}

function drawSlime(s) {
  // a green blob that wobbles, with a shine and two eyes
  const wobble = Math.sin(time / 8 + s.x) * 1.5;
  ctx.fillStyle = "#4ade80";
  ctx.beginPath();
  ctx.ellipse(s.x, s.y, s.r + wobble, s.r - wobble, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "rgba(255, 255, 255, 0.6)";
  ctx.beginPath();
  ctx.arc(s.x - 6, s.y - 7, 3, 0, Math.PI * 2);
  ctx.fill();
@12|  // every few seconds the eyes blink shut
@12|  const blink = (time + s.x) % 180 < 6;
  for (const side of [-5, 5]) {
@12{
    if (blink) {
      ctx.fillStyle = "#14532d";
      ctx.fillRect(s.x + side - 3, s.y - 2, 6, 2);
      continue;
    }
@}
    ctx.fillStyle = "white";
    ctx.beginPath();
    ctx.arc(s.x + side, s.y - 2, 4, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#14532d";
    ctx.beginPath();
    ctx.arc(s.x + side, s.y - 1, 2, 0, Math.PI * 2);
    ctx.fill();
  }
}

function slimeSupported(s) {
  for (const b of blocks) {
    if (!b.flying && s.x > b.x && s.x < b.x + b.w && Math.abs(b.y - (s.y + s.r)) < 2) {
      return true;
    }
  }
  return false;
}

function pop(s) {
  // a splash of green drops, and 100 points
  s.popped = true;
  score = score + 100;
  for (let i = 0; i < 14; i++) {
    const angle = Math.random() * Math.PI * 2;
    drops.push({ x: s.x, y: s.y, dx: Math.cos(angle) * 3, dy: Math.sin(angle) * 3 - 2, life: 35 });
  }
}

function moveSlimes() {
  for (const s of slimes) {
    // touched by the ball, or by a flying block: pop!
    let hit = ball.state === "flying" && Math.hypot(ball.x - s.x, ball.y - s.y) < ball.r + s.r;
    for (const b of blocks) {
      if (b.flying && circleHitsBox(s, b)) {
        hit = true;
      }
    }
    // with nothing under it, it falls, and pops when it lands
    if (!s.falling && s.y + s.r < GROUND - 1 && !slimeSupported(s)) {
      s.falling = true;
    }
    if (s.falling) {
      s.vy = s.vy + GRAVITY;
      s.y = s.y + s.vy;
      if (s.y + s.r >= GROUND) {
        hit = true;
      }
    }
    if (hit) {
      pop(s);
    }
  }
  slimes = slimes.filter(function (s) {
    return !s.popped;
  });
  // the drops fly, fall and fade
  for (const d of drops) {
    d.dy = d.dy + GRAVITY;
    d.x = d.x + d.dx;
    d.y = d.y + d.dy;
    d.life = d.life - 1;
  }
  drops = drops.filter(function (d) {
    return d.life > 0;
  });
}

function drawDrop(d) {
  ctx.globalAlpha = d.life / 35;
  ctx.fillStyle = "#22c55e";
  ctx.beginPath();
  ctx.arc(d.x, d.y, 4, 0, Math.PI * 2);
  ctx.fill();
  ctx.globalAlpha = 1;
}

function write(text, x, y, size) {
  ctx.fillStyle = "white";
  ctx.font = "bold " + size + "px Arial";
  ctx.textAlign = "center";
  ctx.fillText(text, x, y);
}
@}
@11{

function startLevel() {
  makeBlocks();
  makeSlimes();
  drops = [];
  ballsLeft = 3;
  clearTimer = 0;
  state = "playing";
  nextBall();
}

function nextBall() {
  // the level is over when the balls run out; otherwise the next one goes in the slingshot
  if (ballsLeft === 0) {
    loadBall();
    ball.state = "used";
    if (slimes.length > 0) {
      state = "failed";
    }
    return;
  }
  ballsLeft = ballsLeft - 1;
  loadBall();
}

function drawPanel() {
  ctx.fillStyle = "rgba(15, 23, 42, 0.75)";
  ctx.fillRect(170, 120, 300, 120);
  if (state === "cleared") {
    write("Level cleared!", canvas.width / 2, 170, 32);
    write("Click for the next level", canvas.width / 2, 210, 18);
  } else {
    write("Out of balls", canvas.width / 2, 170, 32);
    write("Click to try again", canvas.width / 2, 210, 18);
  }
}
@}
@12{

function moveClouds() {
  for (const c of clouds) {
    c.x = c.x + 0.15 * c.size;
    if (c.x > canvas.width + 20) {
      c.x = -80;
    }
  }
}
@}
@2{

function loop() {
  time = time + 1;
@12|  moveClouds();
@11|  if (state === "playing") {
@4-11|  moveBall();
@8-11|  moveBlocks();
@10-11|  moveSlimes();
@11{
    moveBall();
    moveBlocks();
    moveSlimes();
    // every slime popped: the level is cleared, a moment later
    if (slimes.length === 0) {
      clearTimer = clearTimer + 1;
      if (clearTimer > 60) {
        state = "cleared";
      }
    }
  }
@}
  drawScene();
@7{
  for (const b of blocks) {
    drawBlock(b);
  }
@}
@10{
  for (const s of slimes) {
    drawSlime(s);
  }
  for (const d of drops) {
    drawDrop(d);
  }
@}
@6{
  if (ball.state === "aiming") {
    drawPath();
  }
@}
@-3|  drawSlingshot();
@3{
  // the back band, the slingshot, the ball, then the front band, so the ball sits between them
@-11|  if (ball.state === "flying") {
@11|  if (ball.state !== "ready" && ball.state !== "aiming") {
    // empty: the bands go straight across
    drawSlingshot();
    ctx.strokeStyle = "#3b2414";
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(ANCHOR.x - 16, ANCHOR.y);
    ctx.lineTo(ANCHOR.x + 16, ANCHOR.y);
    ctx.stroke();
  } else {
    drawBand(ANCHOR.x + 16);
    drawSlingshot();
    drawBall();
    drawBand(ANCHOR.x - 16);
  }
  if (ball.state === "flying") {
    drawBall();
  }
@}
@-3|  drawBall();
@10|  write("Score " + score, 90, 32, 20);
@11{
  // one small ball for every ball left
  for (let i = 0; i < ballsLeft; i++) {
    ctx.fillStyle = "#ff4f9a";
    ctx.beginPath();
    ctx.arc(30 + i * 22, 56, 7, 0, Math.PI * 2);
    ctx.fill();
  }
  if (state !== "playing") {
    drawPanel();
  }
@}
  requestAnimationFrame(loop);
}
@}

@4-11|loadBall();
@7-11|makeBlocks();
@10-11|makeSlimes();
@11|startLevel();
@-2|drawScene();
@2|loop();'''

# ---------------------------------------------------------- Fruit Frenzy

FF_HTML = page("Fruit Frenzy", '<canvas id="game" width="640" height="400"></canvas>',
               "Drag across the fruit to slice it. Never slice a bomb!")
FF_CSS = css("#0f0c29", "#1e1b4b", "crosshair")

FF = '''// the canvas, and the pen that draws on it
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
@2|const GRAVITY = 0.22;
@3{
// each kind of fruit: its peel and flesh colours, its size, and its details
const FRUITS = [
  { peel: "#2f9e44", flesh: "#ef4444", r: 34, seeds: "#111827", stripes: true, leaf: false },
  { peel: "#fb923c", flesh: "#fdba74", r: 26, seeds: null, stripes: false, leaf: true },
  { peel: "#ef4444", flesh: "#fef3c7", r: 24, seeds: "#78350f", stripes: false, leaf: true },
  { peel: "#84cc16", flesh: "#d9f99d", r: 22, seeds: null, stripes: false, leaf: false },
  { peel: "#7c3aed", flesh: "#f5d0fe", r: 22, seeds: "#4c1d95", stripes: false, leaf: true }
];
@}

// stars at random places, picked once, so they stay still
const stars = [];
for (let i = 0; i < 60; i++) {
  stars.push({ x: Math.random() * canvas.width, y: Math.random() * canvas.height, size: Math.random() * 2 + 0.5 });
}
@2|let time = 0;
@2|let fruits = [];
@4|let trail = [];
@4|let swipe = 0;
@4|let pointerDown = false;
@5|let score = 0;
@6|let halves = [];
@7|let drops = [];
@7|let splats = [];
@8|let state = "playing";
@8|let flash = 0;
@9|let lives = 3;
@10|let combo = 0;
@10|let popups = [];
@11|let best = 0;
@12|let throwTimer = 60;

function drawSky() {
  // a gradient from deep purple at the top to blue at the bottom, and the stars
  const sky = ctx.createLinearGradient(0, 0, 0, canvas.height);
  sky.addColorStop(0, "#1e1b4b");
  sky.addColorStop(1, "#4338ca");
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "rgba(255, 255, 255, 0.7)";
  for (const s of stars) {
    ctx.fillRect(s.x, s.y, s.size, s.size);
  }
}
@2{

function throwFruit() {
  // from below the bottom edge, upwards, a little to one side, spinning
  fruits.push({ x: 120 + Math.random() * 400, y: canvas.height + 40, vx: Math.random() * 4 - 2,
@-3|                vy: -11 - Math.random() * 3, angle: 0, spin: Math.random() * 0.1 - 0.05, gone: false });
@3-8|                vy: -11 - Math.random() * 3, angle: 0, spin: Math.random() * 0.1 - 0.05,
@3-8|                kind: Math.floor(Math.random() * FRUITS.length), gone: false });
@8{
                vy: -11 - Math.random() * 3, angle: 0, spin: Math.random() * 0.1 - 0.05,
                kind: Math.floor(Math.random() * FRUITS.length), bomb: Math.random() < 0.15, gone: false });
@}
}

function moveFruits() {
  for (const f of fruits) {
    // gravity, as in Gem Jumper: the speed down grows every frame
    f.vy = f.vy + GRAVITY;
    f.x = f.x + f.vx;
    f.y = f.y + f.vy;
    f.angle = f.angle + f.spin;
    // fallen back out of the bottom
    if (f.vy > 0 && f.y > canvas.height + 60) {
      f.gone = true;
@9{
      if (!f.bomb) {
        // a fruit that got away costs a life
        lives = lives - 1;
        if (lives === 0) {
          endGame();
        }
      }
@}
    }
  }
  fruits = fruits.filter(function (f) {
    return !f.gone;
  });
}

function drawFruit(f) {
@-3{
  ctx.fillStyle = "#fb923c";
  ctx.beginPath();
  ctx.arc(f.x, f.y, 26, 0, Math.PI * 2);
  ctx.fill();
@}
@3{
@8{
  if (f.bomb) {
    drawBomb(f);
    return;
  }
@}
  const kind = FRUITS[f.kind];
  // move the pen to the fruit and turn it, so the fruit spins
  ctx.save();
  ctx.translate(f.x, f.y);
  ctx.rotate(f.angle);
  ctx.fillStyle = kind.peel;
  ctx.beginPath();
  ctx.arc(0, 0, kind.r, 0, Math.PI * 2);
  ctx.fill();
  if (kind.stripes) {
    // dark stripes on the melon, each a curve
    ctx.strokeStyle = "#166534";
    ctx.lineWidth = 4;
    for (const x of [-16, 0, 16]) {
      ctx.beginPath();
      ctx.moveTo(x, -kind.r + 6);
      ctx.quadraticCurveTo(x + 8, 0, x, kind.r - 6);
      ctx.stroke();
    }
  }
  if (kind.leaf) {
    ctx.fillStyle = "#16a34a";
    ctx.beginPath();
    ctx.ellipse(5, -kind.r - 2, 8, 3, -0.5, 0, Math.PI * 2);
    ctx.fill();
  }
  // a shine, so it looks round
  ctx.fillStyle = "rgba(255, 255, 255, 0.35)";
  ctx.beginPath();
  ctx.arc(-kind.r / 3, -kind.r / 3, kind.r / 4, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
@}
}
@}
@4{

function pointer(event) {
  // where the pointer is, in the canvas's own pixels
  const box = canvas.getBoundingClientRect();
  return { x: (event.clientX - box.left) * canvas.width / box.width,
           y: (event.clientY - box.top) * canvas.height / box.height };
}

canvas.addEventListener("pointerdown", function (event) {
@11{
  if (state === "over") {
    // a click on the end panel: back to the start
    newGame();
    return;
  }
@}
  pointerDown = true;
  canvas.setPointerCapture(event.pointerId);
  // a new swipe: its points are not joined to the last swipe's
  swipe = swipe + 1;
@10|  combo = 0;
  const p = pointer(event);
  trail.push({ x: p.x, y: p.y, life: 12, swipe: swipe });
});

canvas.addEventListener("pointermove", function (event) {
  if (!pointerDown) {
    return;
  }
  const p = pointer(event);
@5|  const last = trail[trail.length - 1];
  trail.push({ x: p.x, y: p.y, life: 12, swipe: swipe });
@5{
  if (last && last.swipe === swipe) {
    sliceAlong(last, p);
  }
@}
});

canvas.addEventListener("pointerup", function (event) {
  pointerDown = false;
@10{
  // three or more fruits in one swipe: a combo, worth a point for each
  if (combo >= 3) {
    score = score + combo;
    const p = pointer(event);
    popups.push({ text: "Combo x" + combo + "!", x: p.x, y: p.y, life: 50 });
  }
@}
});

function moveTrail() {
  for (const t of trail) {
    t.life = t.life - 1;
  }
  trail = trail.filter(function (t) {
    return t.life > 0;
  });
}

function drawTrail() {
  // join each point to the one before it in the same swipe: newer parts are thicker and brighter
  ctx.lineCap = "round";
  for (let i = 1; i < trail.length; i++) {
    const a = trail[i - 1];
    const b = trail[i];
    if (a.swipe === b.swipe) {
      ctx.strokeStyle = "rgba(255, 255, 255, " + b.life / 12 + ")";
      ctx.lineWidth = b.life / 2 + 1;
      ctx.beginPath();
      ctx.moveTo(a.x, a.y);
      ctx.lineTo(b.x, b.y);
      ctx.stroke();
    }
  }
}
@}
@5{

function write(text, x, y, size) {
  ctx.fillStyle = "white";
  ctx.font = "bold " + size + "px Arial";
  ctx.textAlign = "center";
  ctx.fillText(text, x, y);
}

function distanceToLine(px, py, a, b) {
  // how far the point (px, py) is from the nearest point on the line from a to b
  const dx = b.x - a.x;
  const dy = b.y - a.y;
  const lengthSquared = dx * dx + dy * dy;
  let t = 0;
  if (lengthSquared > 0) {
    // t says how far along the line the nearest point is: 0 at a, 1 at b
    t = ((px - a.x) * dx + (py - a.y) * dy) / lengthSquared;
    t = Math.max(0, Math.min(1, t));
  }
  return Math.hypot(px - (a.x + t * dx), py - (a.y + t * dy));
}

function sliceAlong(a, b) {
  for (const f of fruits) {
@-8|    if (!f.gone && distanceToLine(f.x, f.y, a, b) < FRUITS[f.kind].r) {
@8|    if (f.gone || state === "over") {
@8|      continue;
@8|    }
@8{
    if (f.bomb && distanceToLine(f.x, f.y, a, b) < 22) {
      f.gone = true;
      flash = 25;
      endGame();
    } else if (!f.bomb && distanceToLine(f.x, f.y, a, b) < FRUITS[f.kind].r) {
@}
      f.gone = true;
      score = score + 1;
@6|      cut(f, Math.atan2(b.y - a.y, b.x - a.x));
@7|      splash(f);
@10|      combo = combo + 1;
    }
  }
}
@}
@6{

function cut(f, angle) {
  // two halves, pushed apart at right angles to the cut, spinning opposite ways
  for (const side of [1, -1]) {
    halves.push({ x: f.x, y: f.y, vx: f.vx - Math.sin(angle) * 2 * side, vy: f.vy + Math.cos(angle) * 2 * side,
                  angle: angle, spin: 0.06 * side, side: side, kind: f.kind });
  }
}

function moveHalves() {
  for (const h of halves) {
    h.vy = h.vy + GRAVITY;
    h.x = h.x + h.vx;
    h.y = h.y + h.vy;
    h.angle = h.angle + h.spin;
  }
  halves = halves.filter(function (h) {
    return h.y < canvas.height + 80;
  });
}

function drawHalf(h) {
  const kind = FRUITS[h.kind];
  ctx.save();
  ctx.translate(h.x, h.y);
  ctx.rotate(h.angle);
  // half a circle of peel, then a smaller half circle of flesh on top of it
  let start = 0;
  if (h.side === -1) {
    start = Math.PI;
  }
  ctx.fillStyle = kind.peel;
  ctx.beginPath();
  ctx.arc(0, 0, kind.r, start, start + Math.PI);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = kind.flesh;
  ctx.beginPath();
  ctx.arc(0, 0, kind.r - 4, start, start + Math.PI);
  ctx.closePath();
  ctx.fill();
  if (kind.seeds) {
    ctx.fillStyle = kind.seeds;
    for (const x of [-kind.r / 3, 0, kind.r / 3]) {
      ctx.beginPath();
      ctx.ellipse(x, h.side * kind.r * 0.45, 2, 3.5, 0, 0, Math.PI * 2);
      ctx.fill();
    }
  }
  ctx.restore();
}
@}
@7{

function splash(f) {
  const kind = FRUITS[f.kind];
  // drops of juice fly out, and a splat stays on the wall for a while
  for (let i = 0; i < 14; i++) {
    const angle = Math.random() * Math.PI * 2;
    const speed = 1 + Math.random() * 4;
    drops.push({ x: f.x, y: f.y, dx: Math.cos(angle) * speed, dy: Math.sin(angle) * speed, life: 40,
                 colour: kind.flesh });
  }
  splats.push({ x: f.x, y: f.y, r: kind.r * 1.3, colour: kind.flesh, life: 150 });
}

function moveJuice() {
  for (const d of drops) {
    d.dy = d.dy + GRAVITY;
    d.x = d.x + d.dx;
    d.y = d.y + d.dy;
    d.life = d.life - 1;
  }
  drops = drops.filter(function (d) {
    return d.life > 0;
  });
  for (const s of splats) {
    s.life = s.life - 1;
  }
  splats = splats.filter(function (s) {
    return s.life > 0;
  });
}

function drawJuice() {
  // splats first, so they are behind everything, then the drops; both fade as their life runs out
  for (const s of splats) {
    ctx.globalAlpha = s.life / 150 * 0.4;
    ctx.fillStyle = s.colour;
    ctx.beginPath();
    ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
    ctx.fill();
  }
  for (const d of drops) {
    ctx.globalAlpha = d.life / 40;
    ctx.fillStyle = d.colour;
    ctx.beginPath();
    ctx.arc(d.x, d.y, 3, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.globalAlpha = 1;
}
@}
@8{

function drawBomb(f) {
  ctx.save();
  ctx.translate(f.x, f.y);
  ctx.rotate(f.angle);
  ctx.fillStyle = "#111827";
  ctx.beginPath();
  ctx.arc(0, 0, 22, 0, Math.PI * 2);
  ctx.fill();
  ctx.fillStyle = "rgba(255, 255, 255, 0.25)";
  ctx.beginPath();
  ctx.arc(-7, -7, 6, 0, Math.PI * 2);
  ctx.fill();
  // the fuse, and a spark that flickers
  ctx.strokeStyle = "#a16207";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(0, -22);
  ctx.quadraticCurveTo(6, -32, 12, -30);
  ctx.stroke();
  ctx.fillStyle = ["#fde047", "#fb923c", "#ffffff"][time % 3];
  ctx.beginPath();
  ctx.arc(13, -31, 4, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}

function endGame() {
  state = "over";
@11|  if (score > best) {
@11|    best = score;
@11|  }
}
@}
@9{

function drawLives() {
  // three crosses, top right: red for each fruit that got away
  for (let i = 0; i < 3; i++) {
    if (i < 3 - lives) {
      ctx.strokeStyle = "#ef4444";
    } else {
      ctx.strokeStyle = "rgba(255, 255, 255, 0.3)";
    }
    ctx.lineWidth = 4;
    const x = canvas.width - 90 + i * 28;
    ctx.beginPath();
    ctx.moveTo(x - 8, 18);
    ctx.lineTo(x + 8, 34);
    ctx.moveTo(x + 8, 18);
    ctx.lineTo(x - 8, 34);
    ctx.stroke();
  }
}
@}
@10{

function movePopups() {
  for (const p of popups) {
    p.y = p.y - 1;
    p.life = p.life - 1;
  }
  popups = popups.filter(function (p) {
    return p.life > 0;
  });
}
@}
@11{

function newGame() {
  fruits = [];
  halves = [];
  score = 0;
  lives = 3;
  state = "start";
@12|  throwTimer = 60;
  // the start melon floats in the middle until you slice it
  fruits.push({ x: canvas.width / 2, y: 230, vx: 0, vy: 0, angle: 0, spin: 0.01, kind: 0, bomb: false,
                start: true, gone: false });
}
@}
@12{

function throwSome() {
  // the gaps get shorter and the throws get bigger as your score grows
  throwTimer = throwTimer - 1;
  if (throwTimer <= 0) {
    const count = 1 + Math.floor(Math.random() * Math.min(4, 1 + score / 15));
    for (let i = 0; i < count; i++) {
      throwFruit();
    }
    throwTimer = Math.max(40, 100 - score);
  }
}
@}
@2{

function loop() {
  time = time + 1;
@-12|  if (time % 90 === 0) {
@-8|    throwFruit();
@8-12|    if (state === "playing") {
@8-12|      throwFruit();
@8-12|    }
@-12|  }
@12{
  if (state === "playing") {
    throwSome();
  }
@}
@-11|  moveFruits();
@11{
  if (state === "start") {
    // the start melon just spins; slicing it starts the game
    fruits[0].angle = fruits[0].angle + 0.01;
    if (fruits[0].gone) {
      state = "playing";
      score = 0;
      fruits = [];
    }
  } else {
    moveFruits();
  }
@}
@4|  moveTrail();
@6|  moveHalves();
@7|  moveJuice();
@10|  movePopups();
  drawSky();
@7|  drawJuice();
  for (const f of fruits) {
    drawFruit(f);
  }
@6{
  for (const h of halves) {
    drawHalf(h);
  }
@}
@4|  drawTrail();
@5|  write("" + score, 40, 42, 32);
@9|  drawLives();
@10{
  for (const p of popups) {
    ctx.globalAlpha = p.life / 50;
    write(p.text, p.x, p.y, 22);
    ctx.globalAlpha = 1;
  }
@}
@8{
  if (flash > 0) {
    // the bomb's flash: a white sheet that fades away
    ctx.fillStyle = "rgba(255, 255, 255, " + flash / 25 + ")";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    flash = flash - 1;
  }
@}
@11{
  if (state === "start") {
    write("Fruit Frenzy", canvas.width / 2, 120, 48);
    write("Slice the melon to start", canvas.width / 2, 160, 20);
  }
@}
@8{
  if (state === "over") {
    ctx.fillStyle = "rgba(15, 12, 41, 0.75)";
    ctx.fillRect(170, 130, 300, 140);
    write("Game over", canvas.width / 2, 185, 40);
@-11|    write("Score " + score, canvas.width / 2, 225, 20);
@11|    write("Score " + score + "   Best " + best, canvas.width / 2, 222, 20);
@11|    write("Click to play again", canvas.width / 2, 252, 16);
  }
@}
  requestAnimationFrame(loop);
}
@}

@-2|drawSky();
@11|newGame();
@2|loop();'''


def demo(files, wrap, at, code):
    """The finished game for its hero picture: at frame `at`, `code` runs
    once, by wrapping the function `wrap` that the loop calls every frame.
    The step pages show the game exactly as the student builds it."""
    js = files["script.js"]
    last = js.rindex("\nloop();")
    hook = ("\n// for the picture only: a moment of play\nconst played = %s;\n%s = function () {\n"
            "  if (time === %d) {\n%s\n  }\n  played();\n};" % (wrap, wrap, at, code))
    out = dict(files)
    out["script.js"] = js[:last] + hook + js[last:]
    return out


SS_STEPS = staged.steps(SS, 12, where="games/sling-smash")
SS_FILES = [{"index.html": SS_HTML, "style.css": SS_CSS, "script.js": js} for js in SS_STEPS]
SS_H = 530
SS_FIT = (640, 400, 130)
SS_SHOT = """    ball.x = 40;
    ball.y = 290;
    ball.vx = (ANCHOR.x - ball.x) * POWER;
    ball.vy = (ANCHOR.y - ball.y) * POWER;
    ball.state = "flying";"""

ADV2 = Project(
    8, "sling-smash", "Sling Smash",
    "Drag back a slingshot and launch a ball at towers of crates and stone to pop every slime: gravity, a "
    "predicted flight path, bounces, toppling towers and three levels.",
    "2 to 3 hours",
    ["Drag with pointer events, and limit a pull with `Math.hypot`",
     "Launch with a speed, and fly in a curve under gravity",
     "Bounce, losing some speed every time",
     "Draw a flight path before it happens, by running the physics ahead",
     "Find out when a circle hits a box, and make towers topple",
     "Keep levels as data, so a new level needs no new code"],
    ["A computer with a web browser, and a mouse, trackpad or touch screen",
     "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Gem Jumper, day 6, for gravity"],
    "Launching things at wobbly towers is one of the best known kinds of physics game: pull back, aim, let go, "
    "and watch the tower come crashing down. Getting it to feel right takes real physics: a launch speed that "
    "comes from how far you pull, gravity that curves the flight, bounces that lose energy, and blocks that fall "
    "when whatever holds them up is knocked away.\n\n"
    "In Sling Smash you drag a ball back in a slingshot, see a dotted line showing where it will fly, and "
    "launch it at towers of wooden crates and stone that guard green slimes. Pop every slime with three balls to "
    "clear the level.",
    [
        Step("A sunny scene",
             "Choose **Advanced 2: Sling Smash** in the Web Studio. The sky is a **gradient**, a colour that "
             "blends into another: `createLinearGradient(0, 0, 0, GROUND)` blends from the top of the canvas down "
             "to the ground, and the colour stops say which colour is where, 0 at the top and 1 at the ground. A "
             "gradient is used as a `fillStyle`, just like a colour.\n\n"
             "The hills are two huge circles, mostly below the ground, so only their tops show. The ground is a "
             "strip of green with a darker edge.",
             files=SS_FILES[0], caption="A sunny scene: a gradient sky, hills and grass.", height=SS_H, fit=SS_FIT),
        Step("The slingshot",
             "The game loop arrives, and with it the slingshot: a Y of thick lines with round ends, "
             "`lineCap = \"round\"`. `ANCHOR` is the point between the prongs where the ball sits, and the ball "
             "is an object with its position, its size and its `state`: \"ready\" for now.",
             files=SS_FILES[1], caption="The slingshot, with the ball ready.", height=SS_H, fit=SS_FIT),
        Step("Pull it back",
             "**Pointer events** work for a mouse, a trackpad and a finger on a touch screen alike. "
             "`pointerdown` near the ball, within 40 pixels, grabs it, and `setPointerCapture` keeps the moves "
             "coming even if the pointer leaves the canvas.\n\n"
             "`pointermove` puts the ball where the pointer is, but never more than `MAX_PULL` from the anchor. "
             "If the pull is longer, `dx` and `dy` are divided by its length and multiplied by `MAX_PULL`: the "
             "same direction, but exactly 90 pixels long.\n\n"
             "The elastic bands go from each prong to the ball: one is drawn before the slingshot and the ball, "
             "and one after, so the ball sits between them. For now, letting go springs the ball back.",
             files=SS_FILES[2], caption="Drag the ball back: the bands stretch, up to 90 pixels.", height=SS_H, fit=SS_FIT),
        Step("Let go!",
             "Letting go gives the ball a speed. It comes from the pull: the distance from the ball back to the "
             "anchor, times `POWER`. Pull further for a faster ball, and pull down and to the left to fly up and to "
             "the right.\n\n"
             "Every frame, gravity adds a little to `vy`, the speed downwards, as in Gem Jumper, so the flight "
             "curves. When the ball leaves the canvas, `loadBall` puts a new one in the slingshot.",
             files=SS_FILES[3], caption="Let go, and the ball flies in a curve.", height=SS_H, fit=SS_FIT),
        Step("Bounce and roll",
             "When the ball hits the ground, `vy` flips to go up and is multiplied by 0.55, so each bounce keeps "
             "just over half the speed. That number is how bouncy the ball is, its **restitution**. `vx` is "
             "multiplied by 0.8, like friction, so the ball rolls to a stop.\n\n"
             "`rest` counts the frames the ball has been almost still on the ground: after 40, the next ball "
             "goes in. `Math.abs` gives a number without its minus sign, so a small speed either way counts as "
             "almost still.",
             files=SS_FILES[4], caption="The ball bounces lower each time, and rolls to a stop.", height=SS_H, fit=SS_FIT),
        Step("See the flight path",
             "The dotted line is the physics run ahead of time. `drawPath` copies the ball's position and the "
             "speed it would be launched with, then runs 45 frames of gravity on the copies, drawing a dot every "
             "third frame, each a little smaller than the last.\n\n"
             "Nothing really moves: `x`, `y`, `vx` and `vy` are copies inside the function. Because the line uses "
             "exactly the same sums as the real flight, the ball follows it.",
             files=SS_FILES[5], caption="Pull back to see where the ball will fly.", height=SS_H, fit=SS_FIT),
        Step("A tower to knock down",
             "`TOWER` lists the blocks as `[x, y, width, height]`, and `makeBlocks` turns each into an object "
             "with room for a speed, an angle and a spin. Each block sits exactly on the one below: a block's y "
             "plus its height is the y of the block under it.\n\n"
             "`drawBlock` moves the pen to the middle of the block and turns it by the block's angle, so that "
             "later a spinning block can be drawn turned. A line across the middle makes it look like a plank.",
             files=SS_FILES[6], caption="A tower of wooden blocks.", height=SS_H, fit=SS_FIT),
        Step("Smash!",
             "To find out whether the ball hits a block, `circleHitsBox` finds the point of the block nearest to "
             "the middle of the ball: `Math.max` and `Math.min` squeeze the ball's middle into the box. If that "
             "point is nearer than the ball's radius, they are touching.\n\n"
             "A hit **knocks** the block: it flies off with part of the ball's speed, spinning, and the ball "
             "bounces back slower. When a flying block reaches the ground, `settle` lands it lying flat, "
             "whichever way round is nearest. If that is on its side, its width and height swap.",
             files=SS_FILES[7], caption="Hit a block and it flies off, spinning.", height=SS_H, fit=SS_FIT),
        Step("Topple",
             "Two rules turn one hit into a collapse. A flying block knocks any standing block it touches, "
             "checked with `overlap`, the boxes test. And a standing block with nothing under it falls: "
             "`supported` looks for a standing block right underneath, touching it.\n\n"
             "Knock out a pillar, and the plank on it falls, and the crate on the plank falls with it: a **chain "
             "reaction**.",
             files=SS_FILES[8], caption="Knock out a pillar, and everything on it comes down.", height=SS_H, fit=SS_FIT),
        Step("Slimes",
             "Now for something to aim at. A slime is a green ellipse whose width and height swap a little, "
             "back and forth, with `Math.sin`, so it wobbles.\n\n"
             "A slime pops when the ball or a flying block touches it, or when whatever holds it up is knocked "
             "away and it falls to the ground. Each pop splashes 14 green drops and scores 100 points.",
             files=SS_FILES[9], caption="Pop the slimes: 100 points each.", height=SS_H, fit=SS_FIT),
        Step("Three balls, three levels",
             "`LEVELS` keeps every level as data: its blocks and its slimes. `startLevel` builds the level and "
             "`nextBall` counts the balls down. When every slime is popped, a moment later the level is cleared; "
             "out of balls with slimes left, you try again. A click on the panel starts the next level, or the "
             "same one again.\n\n"
             "`level = (level + 1) % LEVELS.length` goes back to the first level after the last. Adding a level "
             "is just adding data: no new code at all.",
             files=SS_FILES[10], caption="Three balls to pop every slime. Clear the level for the next one.",
             height=SS_H, fit=SS_FIT),
        Step("Clouds and blinks",
             "Finally, some life in the scene. Clouds made of three circles drift slowly across the sky and wrap "
             "round to the left. The slimes blink: `(time + s.x) % 180 < 6` is true for 6 frames in every 180, at a "
             "different moment for each slime, because each has a different x. `continue` skips straight to the "
             "next eye, so a blinking eye is drawn as a line instead.",
             files=SS_FILES[11], caption="The finished Sling Smash.", height=SS_H, fit=SS_FIT),
    ],
    ["Dragging pulls the ball back, but never more than 90 pixels from the slingshot.",
     "The dotted line shows where the ball will fly, and it flies there.",
     "The ball bounces lower each time, and rolls to a stop.",
     "A ball that hits a block knocks it flying, and the blocks it was holding up fall.",
     "Slimes pop when hit, or when they fall, and score 100 each.",
     "Popping every slime clears the level, and running out of balls offers another go."],
    [Challenge("Star rating",
               "Give one, two or three stars when a level is cleared, for the balls left over.",
               hint="In `drawPanel`, when the level is cleared, write `\"★\".repeat(ballsLeft + 1)`: `repeat` "
                    "makes a string of that many stars."),
     Challenge("Your own level",
               "Add a fourth level to `LEVELS`.",
               hint="Design it on squared paper first, one square for 10 pixels. Every block must sit exactly on "
                    "the one below, so its y plus its height is the y of the block under it, and a slime's y is "
                    "the top of what it sits on, minus 15."),
     Challenge("Heavy stone",
               "Make stone blocks harder to shift: only a fast ball can knock one over.",
               hint="In `moveBall`, work out the ball's speed with `Math.hypot(ball.vx, ball.vy)`. For a stone "
                    "block, only call `knock` if the speed is over 9; otherwise just bounce the ball back.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 5: the scene, the slingshot, dragging, launching and bouncing. For step 3, draw a circle of radius 90 round the slingshot on the board: the ball can go anywhere inside it.
2. Session 2, steps 6 to 9: the flight path, blocks, smashing and toppling. Step 6 is a lovely idea to discuss: the program predicts the future by running its own physics ahead, without moving anything.
3. Session 3, steps 10 to 12: slimes, levels and the finishing touches. Then students design levels for each other.

## Mistakes to look out for

1. The ball flies the wrong way: the speed must be the anchor minus the ball, not the ball minus the anchor.
2. The ball never stops bouncing: the bounce must multiply `vy` by a number less than 1.
3. The dotted line and the real flight disagree: `drawPath` must use the same `GRAVITY` and `POWER`, in the same order, speed first and then position.
4. A block falls through the ground or floats above it: in `settle`, y must be worked out from the height after the swap.
5. A new level falls down by itself at the start: a block or slime is not exactly on what holds it up.

## Going further

The physics here is simple on purpose: blocks only lie flat, and they do not push each other properly. Real games use a physics engine, a library that handles mass, friction and rotation for every object. Students who enjoyed this may like to find out how a physics engine works out what happens when two things collide.
""",
    words=[("pointer events", "Events for a mouse, a trackpad or a finger on a touch screen, all in one."),
           ("vector", "A distance in a direction, kept as how far across and how far down: here, the pull."),
           ("restitution", "How bouncy something is: the part of its speed it keeps after a bounce."),
           ("gradient", "A colour that blends smoothly into another."),
           ("chain reaction", "One thing knocking another, which knocks another, and so on.")],
    result=Browser("", "Sling Smash, as a shot hits the tower", files=demo(SS_FILES[11], "moveBall", 40, SS_SHOT),
                   height=SS_H, fit=SS_FIT),
    icon="i-target")

FF_STEPS = staged.steps(FF, 12, where="games/fruit-frenzy")
FF_FILES = [{"index.html": FF_HTML, "style.css": FF_CSS, "script.js": js} for js in FF_STEPS]
FF_H = 530
FF_FIT = (640, 400, 130)
FF_SLICE = """    state = "playing";
    score = 12;
    fruits = [
      { x: 170, y: 220, vx: 0.8, vy: -5.5, angle: 0.3, spin: 0.03, kind: 0, bomb: false, gone: false },
      { x: 300, y: 165, vx: -0.4, vy: -5, angle: 0, spin: -0.04, kind: 1, bomb: false, gone: false },
      { x: 455, y: 230, vx: 0.6, vy: -6, angle: 1, spin: 0.05, kind: 2, bomb: false, gone: false },
      { x: 560, y: 150, vx: -0.8, vy: -4, angle: 0, spin: 0.04, kind: 0, bomb: true, gone: false },
      { x: 250, y: 320, vx: 0.5, vy: -7, angle: 0, spin: 0.02, kind: 4, bomb: false, gone: false }
    ];
    swipe = swipe + 1;
    trail = [{ x: 240, y: 100, life: 12, swipe: swipe }, { x: 330, y: 190, life: 12, swipe: swipe },
             { x: 400, y: 250, life: 12, swipe: swipe }];
    sliceAlong(trail[0], trail[1]);
    sliceAlong(trail[1], trail[2]);"""

ADV3 = Project(
    9, "fruit-frenzy", "Fruit Frenzy",
    "Slice flying fruit with a swipe, and never touch a bomb: a glowing trail, the maths of where a line meets a "
    "circle, fruit cut in two, juice, combos and lives.",
    "2 to 3 hours",
    ["Follow a swipe with pointer events, and draw a fading trail",
     "Throw things up, and let gravity bring them down",
     "Work out how near a point is to a line, to find what a swipe cuts",
     "Cut a shape in half at any angle with `rotate` and `arc`",
     "Make juice and splats with particles and see through colour",
     "Add bombs, lives, combos and a game that speeds up"],
    ["A computer with a web browser, and a mouse, trackpad or touch screen",
     "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Balloon Pop and Gem Jumper, days 1 and 6"],
    "In a slicing game, fruit is thrown up from the bottom of the screen and you swipe across it to cut it in "
    "two before it falls away. Miss three and the game is over, and slice a bomb and it is over at once. It is a "
    "perfect game for a touch screen, and it is full of maths: curves under gravity, the distance from a point "
    "to a line, and angles to cut along.\n\n"
    "Fruit Frenzy has five kinds of fruit, each with its own peel, flesh and seeds, a glowing trail behind your "
    "swipe, halves that fly apart spinning, juice that splashes, bombs with fizzing fuses, combos for slicing "
    "three at once, and a game that speeds up as you score.",
    [
        Step("A night sky",
             "Choose **Advanced 3: Fruit Frenzy** in the Web Studio. The sky is a gradient from deep purple to "
             "blue, with 60 stars. Each star's place and size are picked at random once, when the game starts, "
             "and kept in the array `stars`. If they were picked again every time the sky was drawn, the stars "
             "would jump about and flicker.",
             files=FF_FILES[0], caption="A night sky, with stars that stay still.", height=FF_H, fit=FF_FIT),
        Step("Throw a fruit",
             "The game loop arrives. `time % 90 === 0` is true when the remainder of `time` divided by 90 is "
             "0, which happens every 90th frame, so a fruit is thrown every second and a half.\n\n"
             "A fruit starts just below the bottom edge with a speed upwards, `vy`, between minus 11 and minus 14. "
             "Gravity, as in Gem Jumper, slows it down, stops it at the top of its flight, and brings it back down. "
             "Once it has fallen back out of the bottom, it is gone.",
             files=FF_FILES[1], caption="A fruit is thrown up, and gravity brings it back down.", height=FF_H, fit=FF_FIT),
        Step("A basket of fruit",
             "`FRUITS` is an array of objects, one for each kind of fruit: a melon, an orange, an apple, a lime "
             "and a plum, each with its peel and flesh colours, its size, and whether it has seeds, stripes or a "
             "leaf. `Math.floor(Math.random() * FRUITS.length)` picks a whole number from 0 to 4, so each fruit "
             "is a random kind.\n\n"
             "`drawFruit` moves the pen to the fruit and turns it by the fruit's angle, which grows each frame, "
             "so the fruit spins. The melon's stripes are curves: `quadraticCurveTo` bends a line towards a "
             "control point.",
             files=FF_FILES[2], caption="Five kinds of fruit, spinning as they fly.", height=FF_H, fit=FF_FIT),
        Step("The swipe trail",
             "While the pointer is down, every move adds a point to `trail`, with a life of 12 frames. "
             "`drawTrail` joins each point to the one before it: newer parts are thicker and brighter, so the "
             "trail tapers and fades like the streak of a blade.\n\n"
             "Each swipe gets its own number, so a new swipe is never joined on to the end of the last one.",
             files=FF_FILES[3], caption="Drag across the game: the trail tapers and fades.", height=FF_H, fit=FF_FIT),
        Step("Slice!",
             "Each new piece of the trail is a short line, from the last point to the new one. "
             "`distanceToLine` finds the point on that line nearest to a fruit's middle: `t` says how far along "
             "the line it is, from 0 at one end to 1 at the other, and `Math.max` and `Math.min` keep it on the "
             "line. If the fruit's middle is nearer to that point than the fruit's radius, the swipe went through "
             "the fruit.\n\n"
             "A sliced fruit is gone, and scores a point. `write` shows the score in the top left corner.",
             files=FF_FILES[4], caption="Swipe through a fruit to slice it: a point for each.", height=FF_H, fit=FF_FIT),
        Step("Two halves",
             "The angle of the swipe, from `Math.atan2`, is the angle of the cut. Each half is half a circle of "
             "peel with a slightly smaller half circle of flesh on it: `arc` from 0 to `Math.PI` is half a turn. "
             "Both are drawn turned to the angle of the cut.\n\n"
             "The halves are pushed apart at right angles to the cut and spin opposite ways: `side` is 1 for one "
             "half and minus 1 for the other, which flips every push. Seeds sit on the flesh.",
             files=FF_FILES[5], caption="Each sliced fruit falls apart in two halves.", height=FF_H, fit=FF_FIT),
        Step("Juice",
             "Every sliced fruit sprays 14 drops of juice, the colour of its flesh, which fall with gravity and "
             "fade. A big see through splat stays on the sky for a few seconds, fading too.\n\n"
             "`ctx.globalAlpha` makes everything drawn after it see through, from 1, solid, down to 0, "
             "invisible. It must be set back to 1 afterwards, or the whole game would fade.",
             files=FF_FILES[6], caption="Juice splashes, and a splat stays on the sky for a while.", height=FF_H, fit=FF_FIT),
        Step("Bombs!",
             "`Math.random() < 0.15` is true 15 times in every 100, so about one throw in seven is a bomb, with "
             "a fuse and a spark whose colour changes every frame: `time % 3` counts 0, 1, 2 over and over, and "
             "picks one of three colours.\n\n"
             "Slicing a bomb flashes the screen white, fading over 25 frames, and ends the game. `state` is now "
             "\"playing\" or \"over\", and nothing more is thrown once it is over.",
             files=FF_FILES[7], caption="Bombs have a fizzing fuse. Slice one and it is all over.", height=FF_H, fit=FF_FIT),
        Step("Three lives",
             "Each fruit that falls away without being sliced costs a life, and turns one of the crosses at the "
             "top right red. Bombs that fall away cost nothing: leaving them alone is the right thing to do. "
             "The third miss ends the game.",
             files=FF_FILES[8], caption="Three crosses: each fruit you miss turns one red.", height=FF_H, fit=FF_FIT),
        Step("Combos",
             "`combo` counts the fruit sliced in one swipe. When the pointer comes up, three or more is a "
             "**combo**, worth an extra point for each fruit, and a message floats up from where the swipe "
             "ended, fading as it goes.",
             files=FF_FILES[9], caption="Slice three or more in one swipe for a combo.", height=FF_H, fit=FF_FIT),
        Step("Start and game over",
             "The game now begins with a melon floating in the middle: slice it to start, so you learn to swipe "
             "before anything is thrown at you. `state` has a third value, \"start\".\n\n"
             "At the game over panel, a click calls `newGame`, which clears everything and puts the start melon "
             "back. `best` keeps the best score since the page was opened.",
             files=FF_FILES[10], caption="Slice the melon to start.", height=FF_H, fit=FF_FIT),
        Step("Faster and faster",
             "`throwSome` throws up to 4 fruits at once, with shorter gaps as your score grows. The gap is 100 "
             "frames take away your score, but never less than 40, and the most fruit at once grows by one for "
             "every 15 points. Now: what is your best?",
             files=FF_FILES[11], caption="The finished Fruit Frenzy.", height=FF_H, fit=FF_FIT),
    ],
    ["Fruit is thrown up from the bottom, slows down, and falls back.",
     "Every kind of fruit looks different, and spins.",
     "Dragging leaves a trail that tapers and fades.",
     "A swipe through a fruit cuts it into two halves that fly apart, with juice.",
     "Missing three fruits, or slicing one bomb, ends the game.",
     "Slicing three or more fruits in one swipe shows a combo and scores extra.",
     "The game starts when you slice the melon, and speeds up as the score grows."],
    [Challenge("Frozen fruit",
               "Add a blue fruit that slows everything down for three seconds when it is sliced.",
               hint="Add it to `FRUITS` with `freeze: true`. When one is sliced, set `slow = 180`. In "
                    "`moveFruits`, while `slow` is more than 0, use half the gravity and half the speeds, and count "
                    "`slow` down."),
     Challenge("Perfect slice",
               "Score double for slicing a fruit right through its middle.",
               hint="`sliceAlong` already works out how far the line is from the fruit's middle. If it is less "
                    "than a quarter of the radius, add 2 points instead of 1, and show a popup saying Perfect!"),
     Challenge("A best score that lasts",
               "Keep the best score after the page is closed.",
               hint="`localStorage.setItem(\"best\", best)` saves it in the browser, and "
                    "`localStorage.getItem(\"best\")` reads it back as text: use `Number()` on it. The Web "
                    "Studio's preview does not allow `localStorage`, so try it in your downloaded game, inside "
                    "`try` and `catch`.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 4: the sky, throwing, the fruit and the trail.
2. Session 2, steps 5 to 8: slicing, halves, juice and bombs. Step 5's distance from a point to a line is the hardest maths in the project. Draw a line, a dot, and the shortest path from the dot to the line, which always meets the line at a right angle.
3. Session 3, steps 9 to 12: lives, combos, the start melon and speeding up. Then hold a class tournament.

## Mistakes to look out for

1. Fruit flies off the top and never comes back: `vy` must start negative, and `GRAVITY` must be added every frame.
2. Swipes slice nothing: the pointer position is not turned into the canvas's own pixels, or `last` is read after the new point has been added to the trail.
3. The halves fly into each other: the push on one half must be the opposite of the other's, using `side`.
4. The whole game fades away: `ctx.globalAlpha` was not set back to 1.
5. Two swipes are joined by a long line: each swipe needs its own number.

## Going further

The distance from a point to a line, in step 5, is used everywhere: in drawing programs to pick the line you clicked near, in games for lasers and swords, and in maps to find the nearest road. A good question for keen students: could a very fast swipe skip right over a small fruit between two frames? It cannot here, because each piece of the trail joins the last point to the new one. Ask them to explain why.
""",
    words=[("trail", "The fading line that follows a swipe, made from the pointer's recent positions."),
           ("distance to a line", "How far a point is from the nearest place on a line."),
           ("combo", "Several hits in one go, worth extra points."),
           ("particle", "One of many tiny moving shapes, here drops of juice."),
           ("radius", "The distance from the middle of a circle to its edge.")],
    result=Browser("", "Fruit Frenzy, as a swipe slices an orange",
                   files=demo(FF_FILES[11], "moveTrail", 112, FF_SLICE), height=FF_H, fit=FF_FIT),
    icon="i-star")

ADVANCED = [ADV1, ADV2, ADV3]
