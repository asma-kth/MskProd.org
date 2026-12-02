"""Coding Club, web track: the three advanced projects, bigger web apps in
HTML, CSS and JavaScript, built over two or three sessions. Each file is
written once, with tags saying at which step each line arrives (see
staged)."""
from . import Step, Challenge, Project, Browser, staged


def files_at(html, css, js, count, where):
    """The three files after each step."""
    h = staged.steps(html, count, where=where + " index.html")
    c = staged.steps(css, count, where=where + " style.css")
    j = staged.steps(js, count, where=where + " script.js")
    return [{"index.html": h[i], "style.css": c[i], "script.js": j[i]} for i in range(count)]


# -------------------------------------------------------------- Beat Lab

BL_HTML = '''<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Beat Lab</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <main class="lab">
      <header>
        <h1>Beat Lab</h1>
        <p>Click the pads to make a beat, then press Play.</p>
      </header>
      <div class="controls">
        <button id="play" class="big">Play</button>
        <label class="tempo">Tempo
          <input id="tempo" type="range" min="60" max="180" value="110">
          <span id="bpm">110</span> BPM
        </label>
@8|        <button id="random">Random beat</button>
@8|        <button id="clear">Clear</button>
      </div>
@10|      <canvas id="scope" width="640" height="80"></canvas>
      <div class="grid-wrap">
        <div id="grid" class="grid"></div>
      </div>
    </main>
    <script src="script.js"></script>
  </body>
</html>'''

BL_CSS = '''body {
  margin: 0;
  min-height: 100vh;
  font-family: Arial, sans-serif;
  color: #e2e8f0;
  background: radial-gradient(circle at 20% 0%, #312e81, #0f172a 60%);
}

.lab {
  max-width: 760px;
  margin: 0 auto;
  padding: 16px;
}

/* the title is filled with a gradient, cut out to the shape of the letters */
h1 {
  display: inline-block;
  margin: 0;
  font-size: 34px;
  letter-spacing: 2px;
  background: linear-gradient(90deg, #f43f5e, #f59e0b, #22d3ee, #a78bfa);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}

header p {
  margin: 4px 0 12px;
  color: #94a3b8;
}

.controls {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
  margin-bottom: 12px;
}

button {
  font: inherit;
  font-weight: bold;
  color: white;
  background: #334155;
  border: 0;
  border-radius: 10px;
  padding: 8px 14px;
  cursor: pointer;
}

button:hover {
  background: #475569;
}

button:focus-visible,
input:focus-visible {
  outline: 3px solid #fde047;
  outline-offset: 2px;
}

.big {
  min-width: 84px;
  background: linear-gradient(135deg, #22c55e, #15803d);
}

.tempo {
  display: flex;
  align-items: center;
  gap: 8px;
}

input[type="range"] {
  accent-color: #22d3ee;
}
@10{

#scope {
  display: block;
  width: 100%;
  height: 80px;
  margin-bottom: 12px;
  background: #0b1020;
  border-radius: 12px;
}
@}

/* on a narrow screen the grid scrolls sideways instead of squashing */
.grid-wrap {
  overflow-x: auto;
  padding-bottom: 6px;
}

.grid {
  display: grid;
  grid-template-columns: 96px repeat(16, 1fr);
  gap: 6px;
  min-width: 600px;
  align-items: center;
}
@2{

.label {
  font-weight: bold;
  font-size: 14px;
}
@9{

.label input {
  display: block;
  width: 84px;
  margin-top: 4px;
}
@}

.pad {
  aspect-ratio: 1;
  padding: 0;
  border-radius: 8px;
  background: #1e293b;
@-11|  transition: background 0.1s, box-shadow 0.1s;
@11|  transition: background 0.1s, box-shadow 0.1s, transform 0.08s;
}

/* the first pad of every beat is a little lighter, so the beats are easy to count */
.pad.beat {
  background: #2b3a52;
}
@}
@3{

.pad.on {
  background: var(--c);
  box-shadow: 0 0 12px var(--c);
}
@}
@6{

.pad.now {
  outline: 2px solid white;
}
@}
@11{

.pad.hit {
  transform: scale(1.18);
}
@}'''

BL_JS = '''@2{
// the four drums, each with a name and a colour
const ROWS = [
  { name: "Kick", colour: "#f43f5e" },
  { name: "Snare", colour: "#f59e0b" },
  { name: "Hi hat", colour: "#22d3ee" },
  { name: "Clap", colour: "#a78bfa" }
];
const STEPS = 16;
@3{
// a beat to start you off: for each drum, the steps that are on
const START = [[0, 8, 10], [4, 12], [0, 2, 4, 6, 8, 10, 12, 14], [12]];
@}

@3|// pattern[row][step] is true when that pad is on, and pads[row][step] is its button
@3|const pattern = [];
const pads = [];
const grid = document.getElementById("grid");
@4{
let audio = null;
let output = null;
@}
@6{
let playing = false;
let step = 0;
let timer = null;
@}
@7|let tempo = 110;
@9|const volumes = [];

for (let r = 0; r < ROWS.length; r++) {
@3|  pattern.push([]);
  pads.push([]);
  // the drum's name, at the start of its row
  const label = document.createElement("div");
  label.className = "label";
  label.textContent = ROWS[r].name;
@9{
  // a volume slider for the drum, under its name
  const slider = document.createElement("input");
  slider.type = "range";
  slider.min = "0";
  slider.max = "1";
  slider.step = "0.05";
  slider.value = "0.8";
  slider.setAttribute("aria-label", ROWS[r].name + " volume");
  slider.addEventListener("input", function () {
    if (volumes[r]) {
      volumes[r].gain.value = Number(slider.value);
    }
  });
  label.appendChild(slider);
@}
  grid.appendChild(label);
  // then its 16 pads
  for (let s = 0; s < STEPS; s++) {
    const pad = document.createElement("button");
    pad.className = "pad";
    if (s % 4 === 0) {
      pad.classList.add("beat");
    }
    // each pad knows its drum's colour, for the CSS to use
    pad.style.setProperty("--c", ROWS[r].colour);
    pad.setAttribute("aria-label", ROWS[r].name + ", step " + (s + 1));
@3{
    pad.setAttribute("aria-pressed", "false");
    pad.addEventListener("click", function () {
      toggle(r, s);
@4|      startAudio();
@4|      if (pattern[r][s]) {
@4|        play(r, audio.currentTime);
@4|      }
    });
@}
    grid.appendChild(pad);
@3|    pattern[r].push(false);
    pads[r].push(pad);
  }
}
@}
@3{

function setPad(r, s, on) {
  pattern[r][s] = on;
  pads[r][s].classList.toggle("on", on);
  pads[r][s].setAttribute("aria-pressed", String(on));
}

function toggle(r, s) {
  setPad(r, s, !pattern[r][s]);
}

// switch on the pads of the starting beat
for (let r = 0; r < ROWS.length; r++) {
  for (const s of START[r]) {
    setPad(r, s, true);
  }
}
@}
@4{

function startAudio() {
  // browsers only let a page make sound after a click, so the sound starts on the first one
  if (audio === null) {
    audio = new AudioContext();
@-9|    output = audio.destination;
@9-10|    output = audio.destination;
@10{
    // everything goes through a master volume, then an analyser, which the picture of the sound reads
    output = audio.createGain();
    analyser = audio.createAnalyser();
    analyser.fftSize = 64;
    output.connect(analyser);
    analyser.connect(audio.destination);
@}
@9{
    // a volume for each drum, all joining the output
    for (let r = 0; r < ROWS.length; r++) {
      const gain = audio.createGain();
      gain.gain.value = Number(document.querySelectorAll(".label input")[r].value);
      gain.connect(output);
      volumes.push(gain);
    }
@}
  }
}

@-9|function kick(time) {
@9|function kick(time, out) {
  // a low note that falls fast and fades: a sine wave, sliding from 150 Hz down to 40 Hz
  const osc = audio.createOscillator();
  const gain = audio.createGain();
  osc.frequency.setValueAtTime(150, time);
  osc.frequency.exponentialRampToValueAtTime(40, time + 0.3);
  gain.gain.setValueAtTime(1, time);
  gain.gain.exponentialRampToValueAtTime(0.001, time + 0.35);
  osc.connect(gain);
@-9|  gain.connect(output);
@9|  gain.connect(out);
  osc.start(time);
  osc.stop(time + 0.35);
}
@}
@5{

function noise(seconds) {
  // white noise: a sound made of random numbers, the hiss in a snare, a hi hat and a clap
  const buffer = audio.createBuffer(1, Math.floor(audio.sampleRate * seconds), audio.sampleRate);
  const data = buffer.getChannelData(0);
  for (let i = 0; i < data.length; i++) {
    data[i] = Math.random() * 2 - 1;
  }
  const source = audio.createBufferSource();
  source.buffer = buffer;
  return source;
}

@-9|function burst(time, seconds, type, frequency, volume) {
@9|function burst(time, seconds, type, frequency, volume, out) {
  // noise through a filter, which keeps only some of its pitches, fading out
  const source = noise(seconds);
  const filter = audio.createBiquadFilter();
  filter.type = type;
  filter.frequency.value = frequency;
  const gain = audio.createGain();
  gain.gain.setValueAtTime(volume, time);
  gain.gain.exponentialRampToValueAtTime(0.001, time + seconds);
  source.connect(filter);
  filter.connect(gain);
@-9|  gain.connect(output);
@9|  gain.connect(out);
  source.start(time);
}

function play(r, time) {
@9|  const out = volumes[r];
  if (r === 0) {
@-9|    kick(time);
@9|    kick(time, out);
  } else if (r === 1) {
    // a snare: noise without its low pitches
@-9|    burst(time, 0.2, "highpass", 1500, 0.7);
@9|    burst(time, 0.2, "highpass", 1500, 0.7, out);
  } else if (r === 2) {
    // a hi hat: only the highest pitches, and very short
@-9|    burst(time, 0.05, "highpass", 7000, 0.35);
@9|    burst(time, 0.05, "highpass", 7000, 0.35, out);
  } else {
    // a clap: three quick bursts of middle pitches
    for (let i = 0; i < 3; i++) {
@-9|      burst(time + i * 0.012, 0.12, "bandpass", 1200, 0.6);
@9|      burst(time + i * 0.012, 0.12, "bandpass", 1200, 0.6, out);
    }
  }
}
@}
@4-5{

function play(r, time) {
  // only the kick has a sound so far
  if (r === 0) {
    kick(time);
  }
}
@}
@6{

function showStep(s) {
  // outline the column being played, and no other
  for (let r = 0; r < ROWS.length; r++) {
    for (let i = 0; i < STEPS; i++) {
      pads[r][i].classList.toggle("now", i === s);
    }
  }
}

function tick() {
  // play every pad that is on in this column, then move on to the next column
  for (let r = 0; r < ROWS.length; r++) {
    if (pattern[r][step]) {
      play(r, audio.currentTime);
@11|      flash(pads[r][step]);
    }
  }
  showStep(step);
  step = (step + 1) % STEPS;
}

function stepTime() {
  // a beat lasts 60000 / tempo milliseconds, and every beat has 4 steps
@-7|  return 60000 / 110 / 4;
@7|  return 60000 / tempo / 4;
}

@-12|document.getElementById("play").addEventListener("click", function () {
@12|function playOrStop() {
  startAudio();
  const button = document.getElementById("play");
  if (playing) {
    clearInterval(timer);
    playing = false;
    button.textContent = "Play";
    showStep(-1);
  } else {
    step = 0;
    timer = setInterval(tick, stepTime());
    playing = true;
    button.textContent = "Stop";
  }
@-12|});
@12|}
@12{

document.getElementById("play").addEventListener("click", playOrStop);
@}
@}
@7{

document.getElementById("tempo").addEventListener("input", function () {
  tempo = Number(this.value);
  document.getElementById("bpm").textContent = tempo;
  // if it is playing, start the timer again at the new speed
  if (playing) {
    clearInterval(timer);
    timer = setInterval(tick, stepTime());
  }
});
@}
@8{

document.getElementById("clear").addEventListener("click", function () {
  for (let r = 0; r < ROWS.length; r++) {
    for (let s = 0; s < STEPS; s++) {
      setPad(r, s, false);
    }
  }
});

document.getElementById("random").addEventListener("click", function () {
  // each drum has its own chance of being on: hi hats often, claps rarely
  const chances = [0.25, 0.15, 0.6, 0.12];
  for (let r = 0; r < ROWS.length; r++) {
    for (let s = 0; s < STEPS; s++) {
      setPad(r, s, Math.random() < chances[r]);
    }
  }
  // a beat sounds best with a kick on the very first step
  setPad(0, 0, true);
});
@}
@10{

let analyser = null;
const scope = document.getElementById("scope");
const pen = scope.getContext("2d");

function drawScope() {
  pen.clearRect(0, 0, scope.width, scope.height);
  const bars = 32;
  const width = scope.width / bars;
  // how loud each band of pitches is right now, from low to high, each 0 to 255
  const levels = new Uint8Array(bars);
  if (analyser) {
    analyser.getByteFrequencyData(levels);
  }
  for (let i = 0; i < bars; i++) {
    // a gentle wave when it is quiet, so the picture is never empty
    const quiet = 6 + Math.sin(Date.now() / 400 + i / 3) * 4;
    const height = Math.max(quiet, levels[i] / 255 * scope.height);
    pen.fillStyle = "hsl(" + (i * 10 + 180) + ", 90%, 60%)";
    pen.fillRect(i * width + 2, scope.height - height, width - 4, height);
  }
  requestAnimationFrame(drawScope);
}

drawScope();
@}
@11{

function flash(pad) {
  // the pad grows for a moment as it plays
  pad.classList.add("hit");
  setTimeout(function () {
    pad.classList.remove("hit");
  }, 90);
}
@}
@12{

// Space plays and stops, as in music apps, unless a button or slider has the keyboard
document.addEventListener("keydown", function (event) {
  if (event.code === "Space" && event.target === document.body) {
    event.preventDefault();
    playOrStop();
  }
});
@}'''

BL_FILES = files_at(BL_HTML, BL_CSS, BL_JS, 12, "web/beat-lab")

BL_H = 480

ADV1 = Project(
    7, "beat-lab", "Beat Lab",
    "Build a drum machine: a grid of glowing pads made by JavaScript, drums made from nothing but numbers with "
    "the Web Audio API, a sequencer, a mixer and bars that dance to the sound.",
    "2 to 3 hours",
    ["Build a whole interface from code with `createElement`",
     "Keep a pattern in an array of arrays, and keep the page in step with it",
     "Make sounds from sine waves and noise with the Web Audio API",
     "Play a loop with `setInterval`, at a tempo you can change",
     "Mix sounds with gain nodes, and see them with an analyser",
     "Lay out a page with CSS grid, gradients and custom properties"],
    ["A computer with a web browser, and headphones or speakers",
     "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Days 4 to 6, for events, timers and state"],
    "Drum machines and beat making apps all work the same way: a grid of pads, one row for each drum and one "
    "column for each step of the beat, and a sequencer that sweeps across the grid, playing every pad that is "
    "switched on.\n\n"
    "Beat Lab builds that from scratch. JavaScript makes the 64 pads, and the drums are not recordings: each one "
    "is made from numbers, with a sine wave for the kick and random noise for the snare, hi hat and clap, shaped by "
    "filters and fades. Then come a tempo slider, random beats, a mixer, and bars that dance to the sound.",
    [
        Step("The page",
             "Choose **Advanced 1: Beat Lab** in the Web Studio. The page has a header, a row of controls, and an "
             "empty box with the id `grid`, where JavaScript will build the pads.\n\n"
             "The background is a `radial-gradient`: colour spreading out in a circle from near the top left. The "
             "title is filled with a `linear-gradient` through four colours and cut out to the shape of its "
             "letters by `background-clip: text`, with the text itself `transparent` so the gradient shows "
             "through. The controls sit in a row with flexbox, and `flex-wrap` lets them wrap onto two lines on a "
             "small screen. Nothing works yet: the script is empty.",
             files=BL_FILES[0], caption="The page: a header and the controls, which do nothing yet.",
             height=BL_H),
        Step("Build the grid with code",
             "64 pads are too many to type, so JavaScript makes them. `ROWS` lists the drums, each an object with "
             "a name and a colour. For each drum, the loop makes a label with `document.createElement` and adds "
             "it to the grid with `appendChild`, then makes 16 buttons, one for each step.\n\n"
             "Each pad gets its drum's colour in a CSS **custom property**, `--c`, which the CSS can use later as "
             "`var(--c)`. The first pad of every beat gets the class `beat`, which makes it a little lighter.\n\n"
             "The grid is a CSS grid with 17 columns: 96 pixels for the names, then 16 equal columns of `1fr` "
             "each, and `aspect-ratio: 1` keeps every pad square. `pads` is an array of arrays, so "
             "`pads[row][step]` is the button for that drum and step.",
             files=BL_FILES[1], caption="64 pads in four rows, all made by JavaScript.", height=BL_H),
        Step("Pads on and off",
             "`pattern` is the beat itself: an array of arrays of `true` and `false`, the same shape as `pads`. "
             "Clicking a pad calls `toggle`, which flips its value, and `setPad` makes the button match: the class "
             "`on` lights it in its drum's colour with a glow, and `aria-pressed` tells a screen reader whether it "
             "is on.\n\n"
             "`START` is a beat to begin with: for each drum, the steps that are on. Kicks on steps 0, 8 and 10, "
             "snares on 4 and 12, a hi hat on every other step, and one clap.",
             files=BL_FILES[2], caption="A starting beat, lit up. Click any pad to switch it on or off.",
             height=BL_H),
        Step("The first sound",
             "The **Web Audio API** makes sound from code, with no sound files at all. `new AudioContext()` starts "
             "it. Browsers only allow that after a click, so `startAudio` runs on the first one.\n\n"
             "A kick drum is a low note that drops fast and fades. An **oscillator** makes a sine wave, and its "
             "**frequency** slides from 150 down to 40 vibrations a second, or hertz, in 0.3 seconds. A **gain** "
             "node, a volume control, fades from 1 to almost nothing. `connect` joins them like cables: the "
             "oscillator to the gain, the gain to the speakers. Click a kick pad, and you hear it as it switches "
             "on.",
             files=BL_FILES[3], caption="Click a kick pad: you hear a kick drum as it switches on.",
             height=BL_H, tip="Put headphones on, and check the computer's sound is turned up."),
        Step("Snare, hi hat and clap",
             "The other drums are made from **noise**: a buffer, a stretch of sound, filled with random numbers "
             "between minus 1 and 1. On its own, that is a hiss.\n\n"
             "`burst` sends noise through a filter, which keeps only some of its pitches, and fades it out. A "
             "snare keeps everything above 1500 hertz. A hi hat keeps only the very highest pitches, above 7000, "
             "and is very short. A clap is three quick bursts of middle pitches, 12 milliseconds apart. `play` "
             "picks the sound for each row with `if` and `else if`.",
             files=BL_FILES[4], caption="Click any pad to hear its drum.", height=BL_H),
        Step("Play!",
             "Now the **sequencer**. `tick` plays every pad that is on in the current column, outlines that "
             "column, then moves `step` on, back to 0 after 15 with `% STEPS`. `setInterval(tick, stepTime())` "
             "calls `tick` over and over.\n\n"
             "At 110 beats a minute, a beat lasts 60000 / 110 milliseconds, and each beat has four steps, so a step "
             "is about 136 milliseconds. Pressing the button again stops the timer with `clearInterval`.",
             files=BL_FILES[5], caption="Press Play: the outline sweeps across, playing the beat.", height=BL_H),
        Step("Tempo",
             "A slider fires an `input` event as it moves. `tempo` takes its value, which `Number` turns from text "
             "into a number, and the label shows it. If the beat is playing, the timer starts again at the new "
             "speed. Try 70 for a slow groove and 170 for something frantic.",
             files=BL_FILES[6], caption="Drag the tempo slider to speed the beat up or slow it down.",
             height=BL_H),
        Step("Random beats",
             "Random beat gives every pad its own chance of being on: `Math.random() < 0.6` is true 60 times in "
             "100, so hi hats come up often, while claps, at 12 in 100, are rare. A kick always goes on the very "
             "first step, which keeps a random beat feeling like a beat. Clear switches every pad off.",
             files=BL_FILES[7], caption="Random beat makes a new pattern, and Clear empties the grid.",
             height=BL_H),
        Step("A mixer",
             "Each drum now has a volume slider under its name. In the sound, each drum gets a gain node of its "
             "own, joined to the output, so the chain is the drum, then its own volume, then the speakers, like "
             "the channels of a mixing desk.\n\n"
             "Moving a slider sets that drum's gain, from 0 for silent to 1 for full. `play` hands each drum its "
             "own volume to connect to, called `out`.",
             files=BL_FILES[8], caption="A volume slider under each drum's name.", height=BL_H),
        Step("See the sound",
             "An **analyser** node listens to everything on its way to the speakers. Every frame, "
             "`getByteFrequencyData` fills an array with how loud each band of pitches is, from the lowest to the "
             "highest, each from 0 to 255, and `drawScope` draws them as bars on a canvas.\n\n"
             "The colours come from `hsl`: a hue that goes round the colour wheel from 180, cyan, bar by bar. When "
             "it is quiet, a gentle sine wave keeps the picture moving.",
             files=BL_FILES[9], caption="The bars show the sound: low pitches on the left, high on the right.",
             height=BL_H),
        Step("Pads that bounce",
             "Each pad that plays now grows for a moment. `flash` adds the class `hit`, which scales it up by 18 "
             "percent, and `setTimeout` takes the class away again 90 milliseconds later. The CSS `transition` on "
             "`transform` makes it grow and shrink smoothly instead of jumping.",
             files=BL_FILES[10], caption="Each pad bounces as it plays.", height=BL_H),
        Step("Space to play",
             "Music apps play and stop with Space, so Beat Lab does too. The Play button's job moves into a "
             "function of its own, `playOrStop`, so that the button and the key can both use it. The page only "
             "listens for Space when nothing else has the keyboard, so Space still presses a button that has the "
             "keyboard, and `preventDefault` stops it scrolling the page.",
             files=BL_FILES[11], caption="The finished Beat Lab: press Space to play and stop.", height=BL_H),
    ],
    ["64 pads in four coloured rows, with the starting beat lit up.",
     "Clicking a pad switches it on and off, and an on kick plays as you click it.",
     "Play sweeps across the 16 steps, playing every pad that is on.",
     "The tempo slider changes the speed, even while it plays.",
     "Random beat and Clear both work.",
     "Each drum's slider changes its volume.",
     "The bars move with the sound, and Space plays and stops."],
    [Challenge("A bass line",
               "Add a fifth row that plays a low note.",
               hint="Add it to `ROWS` and `START`. In `play`, make an oscillator with `type = \"sawtooth\"` at 55 "
                    "hertz, send it through a `\"lowpass\"` filter at 400 hertz, and fade it out over 0.25 "
                    "seconds."),
     Challenge("Save a beat",
               "Save a beat as text, and load it back later.",
               hint="`JSON.stringify(pattern)` turns the array into text. Put it in a text box with a Save "
                    "button, and use `JSON.parse` to turn it back, calling `setPad` for every pad."),
     Challenge("Swing",
               "Make every second step come a little late, for a swung, jazzy feel.",
               hint="In `tick`, when `step` is odd, play the sounds at `audio.currentTime + stepTime() / 1000 * "
                    "0.3`, a third of a step later. Web Audio can schedule a sound for a moment in the future.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 4: the page, the grid made by code, and the first sound. Spend time on step 2: building a page from code, with a loop, is the big idea of the whole project.
2. Session 2, steps 5 to 8: the other drums, the sequencer, tempo and random beats. Draw the chain of nodes on the board, oscillator to gain to speakers, like cables on a mixing desk.
3. Session 3, steps 9 to 12: the mixer, the bars, the bounce and the keyboard. Then hold a beat battle.

## Mistakes to look out for

1. No sound at all: the browser blocks sound until a click, so check `startAudio` is called in the click handlers, and that the computer's sound is on. Headphones make a club room much calmer.
2. *TypeError: Cannot read properties of null*: an id in `getElementById` does not match the one in the HTML.
3. A beat that speeds up every time Play is pressed: `clearInterval` is missing, so two timers are running.
4. *RangeError* from a ramp: `exponentialRampToValueAtTime` cannot reach exactly 0, which is why the fades end at 0.001.

## Going further

Every sound here is made from nothing but numbers: sine waves and random noise, shaped by filters and volume. That is exactly how synthesisers and drum machines work. Students who enjoy it can try the other oscillator types, `square`, `sawtooth` and `triangle`, and hear the difference.
""",
    words=[("Web Audio API", "The part of every browser that makes and mixes sound from code."),
           ("oscillator", "Something that makes a steady wave: here, a note."),
           ("frequency", "How many times a second a sound wave vibrates, in hertz. Higher sounds higher."),
           ("gain", "Volume. A gain node makes a sound louder or quieter."),
           ("sequencer", "A machine that plays a pattern step by step, over and over."),
           ("tempo", "The speed of music, in beats per minute.")],
    result=Browser("", "Beat Lab with its starting beat", files=BL_FILES[11], height=BL_H, scripts=True),
    icon="i-sound")

# --------------------------------------------------------- Filter Studio

FS_HTML = '''<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Filter Studio</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <main class="app">
      <header>
        <h1>Filter Studio</h1>
        <p>Pick a filter, fine tune it, then save your picture.</p>
      </header>
      <div class="studio">
        <div class="photo">
          <canvas id="photo" width="480" height="320"></canvas>
@10|          <label class="split">Before and after <input id="split" type="range" min="0" max="100" value="100"></label>
        </div>
        <aside class="panel">
          <h2>Filters</h2>
          <div id="filters" class="filters"></div>
@6{
          <h2>Adjust</h2>
          <label>Brightness <input id="brightness" type="range" min="-100" max="100" value="0"></label>
          <label>Contrast <input id="contrast" type="range" min="-100" max="100" value="0"></label>
          <label>Saturation <input id="saturation" type="range" min="0" max="200" value="100"></label>
@}
@12{
          <label>Frame
            <select id="frame">
              <option value="none">None</option>
              <option value="instant">Instant photo</option>
              <option value="film">Film strip</option>
            </select>
          </label>
@}
@9{
          <h2>Your own photo</h2>
          <input id="file" type="file" accept="image/*" aria-label="Choose a photo">
@}
@11|          <button id="save" class="save">Save picture</button>
        </aside>
      </div>
    </main>
    <script src="script.js"></script>
  </body>
</html>'''

FS_CSS = '''body {
  margin: 0;
  font-family: Arial, sans-serif;
  color: #e5e7eb;
  background: #0b1120;
}

.app {
  max-width: 820px;
  margin: 0 auto;
  padding: 16px;
}

h1 {
  margin: 0;
  font-size: 32px;
}

header p {
  margin: 4px 0 14px;
  color: #9ca3af;
}

/* the photo on the left and the panel on the right, or one under the other on a small screen */
.studio {
  display: grid;
  grid-template-columns: 1fr 250px;
  gap: 16px;
  align-items: start;
}

@media (max-width: 700px) {
  .studio {
    grid-template-columns: 1fr;
  }
}

canvas#photo {
  display: block;
  width: 100%;
  height: auto;
  border-radius: 14px;
  background: #1f2937;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
}

.panel {
  background: #111827;
  border: 1px solid #1f2937;
  border-radius: 14px;
  padding: 12px 14px;
}

h2 {
  margin: 4px 0 8px;
  font-size: 13px;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: #f472b6;
}
@3{

.filters {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
  margin-bottom: 10px;
}

.filter {
  font: inherit;
  font-size: 12px;
  color: #e5e7eb;
  background: #1f2937;
  border: 2px solid transparent;
  border-radius: 10px;
  padding: 4px;
  cursor: pointer;
}
@8{

.filter canvas {
  display: block;
  width: 100%;
  border-radius: 6px;
  margin-bottom: 3px;
}
@}
@}
@4{

.filter.active {
  border-color: #f472b6;
}
@}

button:focus-visible,
input:focus-visible,
select:focus-visible {
  outline: 3px solid #fde047;
  outline-offset: 2px;
}
@6{

label {
  display: block;
  font-size: 14px;
  margin-bottom: 8px;
}

label input[type="range"] {
  display: block;
  width: 100%;
  accent-color: #f472b6;
}
@}
@10{

.split {
  margin-top: 10px;
}
@}
@11{

.save {
  width: 100%;
  margin-top: 10px;
  padding: 10px;
  font: inherit;
  font-weight: bold;
  color: white;
  background: linear-gradient(135deg, #f472b6, #f97316);
  border: 0;
  border-radius: 10px;
  cursor: pointer;
}
@}
@12{

select {
  display: block;
  width: 100%;
  margin-top: 4px;
  padding: 4px;
  font: inherit;
}
@}'''

FS_JS = '''@2{
// the canvas, and the pen that draws on it
const canvas = document.getElementById("photo");
const ctx = canvas.getContext("2d");
@4|// the picture as it was before any filter, to start from every time
@4|let original = null;
@4|let current = 0;
@8|// a canvas that is never shown, holding the original, to shrink for the previews
@8|const source = document.createElement("canvas");

function mountains(colour, points) {
  // a range of mountains: points are pairs of across and up, as parts of the canvas, from left to right
  const w = canvas.width;
  const ground = canvas.height * 0.6;
  ctx.fillStyle = colour;
  ctx.beginPath();
  ctx.moveTo(0, ground);
  for (let i = 0; i < points.length; i += 2) {
    ctx.lineTo(points[i] * w, ground - points[i + 1] * canvas.height);
  }
  ctx.lineTo(w, ground);
  ctx.closePath();
  ctx.fill();
}

function tree(x, ground, size) {
  // a pine tree: a dark triangle on a short trunk
  ctx.fillStyle = "#3b1d0f";
  ctx.fillRect(x - 2, ground - 6, 4, 8);
  ctx.fillStyle = "#14281d";
  ctx.beginPath();
  ctx.moveTo(x, ground - size - 6);
  ctx.lineTo(x + size / 3, ground - 4);
  ctx.lineTo(x - size / 3, ground - 4);
  ctx.closePath();
  ctx.fill();
}

function paintScene() {
  // a sunset over mountains and a lake, painted in code, so there is always a picture to try filters on
  const w = canvas.width;
  const h = canvas.height;
  let sky = ctx.createLinearGradient(0, 0, 0, h * 0.6);
  sky.addColorStop(0, "#1e3a8a");
  sky.addColorStop(0.55, "#db2777");
  sky.addColorStop(1, "#fbbf24");
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, w, h * 0.6);
  ctx.fillStyle = "#fff7ae";
  ctx.beginPath();
  ctx.arc(w * 0.62, h * 0.52, 36, 0, Math.PI * 2);
  ctx.fill();
  mountains("#9d4edd", [0, 0.22, 0.14, 0.34, 0.27, 0.2, 0.4, 0.38, 0.55, 0.18, 0.72, 0.3, 0.88, 0.16, 1, 0.26]);
  mountains("#5a189a", [0, 0.1, 0.1, 0.2, 0.22, 0.08, 0.33, 0.16, 0.5, 0.04, 0.82, 0.14, 1, 0.06]);
  // the lake: like the sky upside down, but darker
  sky = ctx.createLinearGradient(0, h * 0.6, 0, h);
  sky.addColorStop(0, "#f59e0b");
  sky.addColorStop(0.35, "#be185d");
  sky.addColorStop(1, "#1e1b4b");
  ctx.fillStyle = sky;
  ctx.fillRect(0, h * 0.6, w, h * 0.4);
  // the sun shining on the water, in shorter and shorter lines
  ctx.fillStyle = "rgba(255, 247, 174, 0.75)";
  for (let i = 0; i < 6; i++) {
    ctx.fillRect(w * 0.62 - 34 + i * 5, h * 0.63 + i * 14, 68 - i * 10, 3);
  }
  // pine trees along the near shore
  for (let i = 0; i < 9; i++) {
    tree(18 + i * 21, h * 0.62, 16 + (i % 3) * 9);
  }
}
@}
@3-4{

// a button that turns the picture grey
const mono = document.createElement("button");
mono.className = "filter";
mono.textContent = "Mono";
document.getElementById("filters").appendChild(mono);

mono.addEventListener("click", function () {
  // every pixel is four numbers in a row: red, green, blue and alpha (how solid it is)
  const image = ctx.getImageData(0, 0, canvas.width, canvas.height);
  const data = image.data;
  for (let i = 0; i < data.length; i += 4) {
    // the same brightness of grey, made by mixing the three colours in the right amounts
    const grey = 0.3 * data[i] + 0.59 * data[i + 1] + 0.11 * data[i + 2];
    data[i] = grey;
    data[i + 1] = grey;
    data[i + 2] = grey;
  }
  ctx.putImageData(image, 0, 0);
});
@}
@4{

// every filter: a name, and what it does to one pixel's red, green and blue
const FILTERS = [
  { name: "Original", pixel: null },
  { name: "Mono", pixel: function (r, g, b) {
    const grey = 0.3 * r + 0.59 * g + 0.11 * b;
    return [grey, grey, grey];
  } },
  { name: "Sepia", pixel: function (r, g, b) {
    return [0.39 * r + 0.77 * g + 0.19 * b, 0.35 * r + 0.69 * g + 0.17 * b, 0.27 * r + 0.53 * g + 0.13 * b];
  } },
  { name: "Invert", pixel: function (r, g, b) {
    return [255 - r, 255 - g, 255 - b];
  } },
@5{
  { name: "Warm", pixel: function (r, g, b) {
    return [r + 30, g + 10, b - 25];
  } },
  { name: "Cool", pixel: function (r, g, b) {
    return [r - 25, g + 5, b + 35];
  } },
  { name: "Pop", pixel: function (r, g, b) {
    // only four levels of each colour: 0, 85, 170 or 255
    return [Math.round(r / 85) * 85, Math.round(g / 85) * 85, Math.round(b / 85) * 85];
  } },
@}
@7{
  { name: "Vignette", pixel: function (r, g, b, x, y, w, h) {
    // darker the further from the middle: d is 0 in the middle and 1 in a corner
    const d = Math.hypot(x - w / 2, y - h / 2) / Math.hypot(w / 2, h / 2);
    const k = 1 - d * d * 0.85;
    return [r * k, g * k, b * k];
  } },
  { name: "Pixels", pixel: null, draw: function (pen, w, h) {
    // shrink the picture to a tenth, then stretch it back without smoothing: big square pixels
    const small = document.createElement("canvas");
    small.width = Math.max(1, Math.floor(w / 10));
    small.height = Math.max(1, Math.floor(h / 10));
    small.getContext("2d").drawImage(pen.canvas, 0, 0, small.width, small.height);
    pen.imageSmoothingEnabled = false;
    pen.drawImage(small, 0, 0, w, h);
    pen.imageSmoothingEnabled = true;
  } },
@}
];

@-8|function changePixels(image, filter) {
@8|function changePixels(image, filter, adjust) {
  const data = image.data;
@6{
@8|  // the sliders' settings, or none for the previews
@-8|  const brightness = Number(document.getElementById("brightness").value);
@-8|  const contrast = Number(document.getElementById("contrast").value);
@-8|  const saturation = Number(document.getElementById("saturation").value) / 100;
@8|  const brightness = adjust ? Number(document.getElementById("brightness").value) : 0;
@8|  const contrast = adjust ? Number(document.getElementById("contrast").value) : 0;
@8|  const saturation = adjust ? Number(document.getElementById("saturation").value) / 100 : 1;
  // how much to stretch the colours away from the middle, 128, for the contrast
  const stretch = (259 * (contrast + 255)) / (255 * (259 - contrast));
@}
  for (let i = 0; i < data.length; i += 4) {
    let r = data[i];
    let g = data[i + 1];
    let b = data[i + 2];
    if (filter.pixel) {
@-7|      const out = filter.pixel(r, g, b);
@7{
      // where this pixel is: there are 4 numbers for each pixel, and image.width pixels in each row
      const x = (i / 4) % image.width;
      const y = Math.floor(i / 4 / image.width);
      const out = filter.pixel(r, g, b, x, y, image.width, image.height);
@}
      r = out[0];
      g = out[1];
      b = out[2];
    }
@6{
    r = r + brightness;
    g = g + brightness;
    b = b + brightness;
    r = stretch * (r - 128) + 128;
    g = stretch * (g - 128) + 128;
    b = stretch * (b - 128) + 128;
    // saturation: mix each colour with the grey of the same brightness, or push it further away
    const grey = 0.3 * r + 0.59 * g + 0.11 * b;
    r = grey + (r - grey) * saturation;
    g = grey + (g - grey) * saturation;
    b = grey + (b - grey) * saturation;
@}
    // the data array is "clamped": anything below 0 is stored as 0, and above 255 as 255
    data[i] = r;
    data[i + 1] = g;
    data[i + 2] = b;
  }
}

function render() {
  // start again from the original, then change every pixel
  ctx.putImageData(original, 0, 0);
@7{
  if (FILTERS[current].draw) {
    FILTERS[current].draw(ctx, canvas.width, canvas.height);
  }
@}
  const image = ctx.getImageData(0, 0, canvas.width, canvas.height);
@-8|  changePixels(image, FILTERS[current]);
@8|  changePixels(image, FILTERS[current], true);
  ctx.putImageData(image, 0, 0);
@10|  splitView();
@12|  drawFrame();
}

// a button for every filter
const list = document.getElementById("filters");
for (let n = 0; n < FILTERS.length; n++) {
  const button = document.createElement("button");
  button.className = "filter";
@-8|  button.textContent = FILTERS[n].name;
@8{
  // a small preview of the filter, then its name
  const preview = document.createElement("canvas");
  preview.width = 96;
  preview.height = 64;
  button.appendChild(preview);
  button.appendChild(document.createTextNode(FILTERS[n].name));
@}
  button.setAttribute("aria-pressed", String(n === 0));
  if (n === 0) {
    button.classList.add("active");
  }
  button.addEventListener("click", function () {
    current = n;
    // light up this button, and only this one
    const all = list.querySelectorAll(".filter");
    for (let k = 0; k < all.length; k++) {
      all[k].classList.toggle("active", k === n);
      all[k].setAttribute("aria-pressed", String(k === n));
    }
    render();
  });
  list.appendChild(button);
}
@}
@6{

// moving any slider shows the picture again with its new setting
for (const id of ["brightness", "contrast", "saturation"]) {
  document.getElementById(id).addEventListener("input", render);
}
@}
@8{

function drawPreviews() {
  // every filter's preview: the original, shrunk, with the filter on it
  source.width = canvas.width;
  source.height = canvas.height;
  source.getContext("2d").putImageData(original, 0, 0);
  const previews = list.querySelectorAll("canvas");
  for (let n = 0; n < FILTERS.length; n++) {
    const pen = previews[n].getContext("2d");
    pen.drawImage(source, 0, 0, previews[n].width, previews[n].height);
    if (FILTERS[n].draw) {
      FILTERS[n].draw(pen, previews[n].width, previews[n].height);
    }
    const image = pen.getImageData(0, 0, previews[n].width, previews[n].height);
    changePixels(image, FILTERS[n], false);
    pen.putImageData(image, 0, 0);
  }
}
@}
@9{

document.getElementById("file").addEventListener("change", function () {
  const file = this.files[0];
  if (!file) {
    return;
  }
  const photo = new Image();
  photo.onload = function () {
    // cover the canvas with the photo, cut to the same shape, keeping its middle
    const scale = Math.max(canvas.width / photo.width, canvas.height / photo.height);
    const w = photo.width * scale;
    const h = photo.height * scale;
    ctx.drawImage(photo, (canvas.width - w) / 2, (canvas.height - h) / 2, w, h);
    original = ctx.getImageData(0, 0, canvas.width, canvas.height);
    drawPreviews();
    render();
  };
  // a web address for the file, which only this page can use
  photo.src = URL.createObjectURL(file);
});
@}
@10{

function splitView() {
  // right of the split, put the original back: after on the left, before on the right
  const x = Math.round(canvas.width * Number(document.getElementById("split").value) / 100);
  if (x >= canvas.width) {
    return;
  }
  ctx.putImageData(original, 0, 0, x, 0, canvas.width - x, canvas.height);
  ctx.fillStyle = "white";
  ctx.fillRect(x - 1, 0, 3, canvas.height);
  ctx.font = "bold 14px Arial";
  ctx.textAlign = "center";
  ctx.fillText("After", x / 2, 46);
  ctx.fillText("Before", (x + canvas.width) / 2, 46);
}

document.getElementById("split").addEventListener("input", render);
@}
@11{

document.getElementById("save").addEventListener("click", function () {
  // a link to the picture as a PNG file, clicked by the code, which downloads it
  const link = document.createElement("a");
  link.download = "my_photo.png";
  link.href = canvas.toDataURL("image/png");
  link.click();
});
@}
@12{

function drawFrame() {
  const kind = document.getElementById("frame").value;
  const w = canvas.width;
  const h = canvas.height;
  if (kind === "instant") {
    // a white border, deeper at the bottom, with words written on it
    ctx.fillStyle = "#fafaf9";
    ctx.fillRect(0, 0, w, 14);
    ctx.fillRect(0, 0, 14, h);
    ctx.fillRect(w - 14, 0, 14, h);
    ctx.fillRect(0, h - 54, w, 54);
    ctx.fillStyle = "#334155";
    ctx.font = "italic 22px Georgia";
    ctx.textAlign = "center";
    ctx.fillText("Filter Studio", w / 2, h - 20);
  } else if (kind === "film") {
    // black strips along the top and bottom, with a row of holes in each
    ctx.fillStyle = "#0c0a09";
    ctx.fillRect(0, 0, w, 28);
    ctx.fillRect(0, h - 28, w, 28);
    ctx.fillStyle = "#f5f5f4";
    for (let x = 10; x < w; x += 30) {
      ctx.fillRect(x, 8, 14, 12);
      ctx.fillRect(x, h - 20, 14, 12);
    }
  }
}

document.getElementById("frame").addEventListener("change", render);
@}
@2|
@2|paintScene();
@4|original = ctx.getImageData(0, 0, canvas.width, canvas.height);
@8|drawPreviews();'''

FS_FILES = files_at(FS_HTML, FS_CSS, FS_JS, 12, "web/filter-studio")

# ----------------------------------------------------------- Speed Typer

ST_HTML = '''<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Speed Typer</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <main class="app">
      <header>
        <h1>Speed Typer</h1>
        <p>Click here, then type the words as fast as you can. The clock starts with your first key.</p>
      </header>
      <div class="stats">
        <div class="stat"><span id="wpm">0</span><small>words a minute</small></div>
        <div class="stat"><span id="accuracy">100%</span><small>accuracy</small></div>
@-6|        <div class="stat"><span id="time">60</span><small>seconds</small></div>
@6{
        <div class="stat">
          <div id="ring" class="ring"><span id="time">60</span></div>
          <small>seconds</small>
        </div>
@}
      </div>
@-2|      <div id="text" class="text">the cat sat on a warm mat</div>
@2|      <div id="text" class="text" aria-live="off"></div>
@12|      <div id="keyboard" class="keyboard" aria-hidden="true"></div>
      <div class="buttons">
        <button id="restart">New text</button>
@11{
        <button class="level" data-level="0" aria-pressed="true">Easy</button>
        <button class="level" data-level="1" aria-pressed="false">Medium</button>
        <button class="level" data-level="2" aria-pressed="false">Hard</button>
@}
      </div>
@8{
      <section id="results" class="results" hidden>
        <h2>Time!</h2>
        <p id="summary"></p>
@10|        <p id="practise"></p>
@9|        <canvas id="chart" width="560" height="200"></canvas>
      </section>
@}
    </main>
    <script src="script.js"></script>
  </body>
</html>'''

ST_CSS = '''body {
  margin: 0;
  font-family: Arial, sans-serif;
  color: #e2e8f0;
  background: linear-gradient(160deg, #0f172a, #1e1b4b);
  min-height: 100vh;
}

.app {
  max-width: 720px;
  margin: 0 auto;
  padding: 16px;
}

h1 {
  margin: 0;
  font-size: 32px;
  color: #67e8f9;
}

header p {
  margin: 4px 0 14px;
  color: #94a3b8;
}

/* three stats side by side, each a card */
.stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
  margin-bottom: 14px;
}

.stat {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 10px;
  background: rgba(255, 255, 255, 0.06);
  border-radius: 14px;
}

.stat span {
  font-size: 30px;
  font-weight: bold;
}

.stat small {
  color: #94a3b8;
}
@6{

/* the clock: a ring whose coloured part shrinks as time runs out */
.ring {
  --p: 100;
  display: grid;
  place-items: center;
  width: 64px;
  height: 64px;
  border-radius: 50%;
  background: conic-gradient(#22d3ee calc(var(--p) * 1%), rgba(255, 255, 255, 0.12) 0);
}

.ring span {
  display: grid;
  place-items: center;
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: #17173a;
  font-size: 22px;
}
@}

.text {
  font-family: "Courier New", monospace;
  font-size: 24px;
  line-height: 1.6;
  padding: 16px;
  background: rgba(15, 23, 42, 0.8);
  border: 1px solid #334155;
  border-radius: 14px;
  color: #64748b;
  margin-bottom: 12px;
}
@3{

.right {
  color: #e2e8f0;
}

.wrong {
  color: #fecaca;
  background: #7f1d1d;
  border-radius: 3px;
}
@}
@4{

/* the letter to type next has a blinking line under it */
.now {
  border-bottom: 3px solid #22d3ee;
  animation: blink 1s infinite;
}

@keyframes blink {
  50% {
    border-color: transparent;
  }
}
@}

.buttons {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

button {
  font: inherit;
  font-weight: bold;
  color: white;
  background: #334155;
  border: 0;
  border-radius: 10px;
  padding: 8px 14px;
  cursor: pointer;
}

button:hover {
  background: #475569;
}

button:focus-visible {
  outline: 3px solid #fde047;
  outline-offset: 2px;
}
@11{

.level[aria-pressed="true"] {
  background: #0891b2;
}
@}
@8{

.results {
  margin-top: 14px;
  padding: 14px;
  background: rgba(255, 255, 255, 0.06);
  border-radius: 14px;
}

.results h2 {
  margin: 0 0 6px;
  color: #fde047;
}
@9{

.results canvas {
  display: block;
  width: 100%;
  height: auto;
  margin-top: 8px;
}
@}
@}
@12{

/* the keyboard: three rows of keys and a space bar */
.keyboard {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 5px;
  margin-bottom: 12px;
}

.row {
  display: flex;
  gap: 5px;
}

.key {
  width: 34px;
  height: 34px;
  display: grid;
  place-items: center;
  border-radius: 7px;
  background: #1e293b;
  color: #94a3b8;
  font-weight: bold;
  transition: background 0.15s;
}

.key.space {
  width: 220px;
}

.key.next {
  background: #0891b2;
  color: white;
}

.key.oops {
  background: #b91c1c;
  color: white;
}
@}'''

ST_JS = '''@2{
// texts to type, at three levels
@-11|const TEXTS = [
@11|const TEXTS = [[
  "the cat sat on a warm mat and the dog ran to the park to play with a big red ball",
  "we went to the beach and saw a crab hide in the sand as the waves came in",
  "my best friend can juggle three balls and ride a bike with no hands at the same time",
  "a small green frog sat on a log by the pond and sang to the moon all night long"
@11{
], [
  "Computers follow instructions one at a time. A program is a list of those steps, written so a machine can understand them.",
  "The first email was sent in 1971. Today, people send hundreds of billions of emails every single day.",
  "A byte is eight bits. That is enough to store one letter, such as the A at the start of this sentence.",
  "Passwords should be long and hard to guess. Three random words make a strong password that is easy to remember."
], [
  "In 1843, Ada Lovelace wrote what many call the first program; it was for a machine that was never finished!",
  "Is 0.1 + 0.2 equal to 0.3? Not quite, in most computers: the answer comes out as 0.30000000000000004.",
  "Alan Turing (1912 to 1954) asked a famous question: \\"Can machines think?\\" We still argue about it today.",
  "The web's first site went online in 1991; by 2026 there were more than a billion, though most are not active."
]];
@}
@-11|];
@3|// the span for every letter, and how many letters have been typed
@-3|let chars = [];
@3|let chars = [];
@3|let position = 0;
@6|let started = false;
@6|let timeLeft = 60;
@6|let timer = null;
@7|let startTime = 0;
@8|let finished = false;
@9|let history = [];
@10|let mistakes = {};
@11|let level = 0;
@12|let keys = {};

function showText() {
  // a random text, split into one span for each letter, so each letter can be coloured on its own
@-11|  const text = TEXTS[Math.floor(Math.random() * TEXTS.length)];
@11|  const texts = TEXTS[level];
@11|  const text = texts[Math.floor(Math.random() * texts.length)];
  const box = document.getElementById("text");
  box.innerHTML = "";
  chars = [];
  for (const letter of text) {
    const span = document.createElement("span");
    span.textContent = letter;
    box.appendChild(span);
    chars.push(span);
  }
@3|  position = 0;
@4|  chars[0].classList.add("now");
@12|  showNextKey();
}
@}
@3{

document.addEventListener("keydown", function (event) {
@8{
  if (finished) {
    return;
  }
@}
@5{
  if (event.key === "Backspace") {
    // go back one letter, and take its colour off
    event.preventDefault();
    if (position > 0) {
      chars[position].classList.remove("now");
      position = position - 1;
      chars[position].classList.remove("right", "wrong");
      chars[position].classList.add("now");
@7|      showStats();
@12|      showNextKey();
    }
    return;
  }
@}
  // keys such as Shift and the arrows have long names: only single letters count
  if (event.key.length !== 1 || event.ctrlKey || event.metaKey) {
    return;
  }
  // stop Space scrolling the page
  event.preventDefault();
@6{
  if (!started) {
    startClock();
  }
@}
  const span = chars[position];
  if (event.key === span.textContent) {
    span.classList.add("right");
  } else {
    span.classList.add("wrong");
@10|    // count the mistakes for each letter
@10|    mistakes[span.textContent] = (mistakes[span.textContent] || 0) + 1;
@12|    oops(event.key);
  }
@4|  span.classList.remove("now");
  position = position + 1;
@-8|  if (position < chars.length) {
@-8|    chars[position].classList.add("now");
@-8|  }
@8{
  if (position === chars.length) {
    finish();
  } else {
    chars[position].classList.add("now");
  }
@}
@7|  showStats();
@12|  showNextKey();
});
@}
@6{

function startClock() {
  started = true;
@7|  startTime = Date.now();
  timer = setInterval(function () {
    timeLeft = timeLeft - 1;
    document.getElementById("time").textContent = timeLeft;
    // the ring's coloured part, as a percentage of the minute left
    document.getElementById("ring").style.setProperty("--p", timeLeft / 60 * 100);
@9|    history.push(wpm());
    if (timeLeft === 0) {
@-8|      clearInterval(timer);
@8|      finish();
    }
  }, 1000);
}
@}
@7{

function countRight() {
  let right = 0;
  for (let i = 0; i < position; i++) {
    if (chars[i].classList.contains("right")) {
      right = right + 1;
    }
  }
  return right;
}

function wpm() {
  // a word is counted as 5 letters, so words a minute is right letters, divided by 5, divided by minutes
  const minutes = (Date.now() - startTime) / 60000;
  if (minutes < 0.02) {
    return 0;
  }
  return Math.round(countRight() / 5 / minutes);
}

function showStats() {
  document.getElementById("wpm").textContent = started ? wpm() : 0;
  // accuracy: the letters typed right, out of all the letters typed
  let accuracy = 100;
  if (position > 0) {
    accuracy = Math.round(countRight() / position * 100);
  }
  document.getElementById("accuracy").textContent = accuracy + "%";
}
@}
@8{

function finish() {
  finished = true;
  clearInterval(timer);
@9|  history.push(wpm());
  document.getElementById("summary").textContent = "You typed " + wpm() + " words a minute, with " +
    document.getElementById("accuracy").textContent + " accuracy.";
@10|  showMistakes();
  document.getElementById("results").hidden = false;
@9|  drawChart();
}

function restart() {
  // a new text, and everything back to the start
  clearInterval(timer);
  started = false;
  finished = false;
  timeLeft = 60;
@9|  history = [];
@10|  mistakes = {};
  document.getElementById("time").textContent = 60;
  document.getElementById("ring").style.setProperty("--p", 100);
  document.getElementById("results").hidden = true;
  showText();
  showStats();
}

document.getElementById("restart").addEventListener("click", function () {
  restart();
  // the button would keep the keyboard, so give it back to the page
  this.blur();
});
@}
@9{

function drawChart() {
  // a line chart of words a minute, second by second, with a shaded area under the line
  const chart = document.getElementById("chart");
  const pen = chart.getContext("2d");
  const w = chart.width;
  const h = chart.height;
  const pad = 30;
  pen.clearRect(0, 0, w, h);
  const top = Math.max(20, Math.max(...history) * 1.2);
  // faint lines across, every 20 words a minute
  pen.strokeStyle = "rgba(255, 255, 255, 0.12)";
  pen.fillStyle = "#94a3b8";
  pen.font = "11px Arial";
  for (let v = 0; v <= top; v += 20) {
    const y = h - pad - v / top * (h - 2 * pad);
    pen.beginPath();
    pen.moveTo(pad, y);
    pen.lineTo(w - 10, y);
    pen.stroke();
    pen.fillText(v, 4, y + 4);
  }
  if (history.length < 2) {
    return;
  }
  // x for each second, y for its words a minute
  const points = [];
  for (let i = 0; i < history.length; i++) {
    points.push({ x: pad + i / (history.length - 1) * (w - pad - 10),
                  y: h - pad - history[i] / top * (h - 2 * pad) });
  }
  const shade = pen.createLinearGradient(0, pad, 0, h - pad);
  shade.addColorStop(0, "rgba(34, 211, 238, 0.45)");
  shade.addColorStop(1, "rgba(34, 211, 238, 0)");
  pen.fillStyle = shade;
  pen.beginPath();
  pen.moveTo(points[0].x, h - pad);
  for (const p of points) {
    pen.lineTo(p.x, p.y);
  }
  pen.lineTo(points[points.length - 1].x, h - pad);
  pen.closePath();
  pen.fill();
  pen.strokeStyle = "#22d3ee";
  pen.lineWidth = 3;
  pen.beginPath();
  for (const p of points) {
    pen.lineTo(p.x, p.y);
  }
  pen.stroke();
}
@}
@10{

function showMistakes() {
  // the letters with the most mistakes, most first
  const letters = Object.keys(mistakes);
  letters.sort(function (a, b) {
    return mistakes[b] - mistakes[a];
  });
  const names = letters.slice(0, 3).map(function (letter) {
    return letter === " " ? "space" : letter;
  });
  document.getElementById("practise").textContent = names.length
    ? "Keys to practise: " + names.join(", ") + "."
    : "No mistakes at all. Brilliant!";
}
@}
@11{

for (const button of document.querySelectorAll(".level")) {
  button.addEventListener("click", function () {
    level = Number(this.dataset.level);
    for (const other of document.querySelectorAll(".level")) {
      other.setAttribute("aria-pressed", String(other === this));
    }
    restart();
    this.blur();
  });
}
@}
@12{

function buildKeyboard() {
  // three rows of letters and a space bar, each key a div that remembers its letter
  const board = document.getElementById("keyboard");
  for (const letters of ["qwertyuiop", "asdfghjkl", "zxcvbnm", " "]) {
    const row = document.createElement("div");
    row.className = "row";
    for (const letter of letters) {
      const key = document.createElement("div");
      key.className = letter === " " ? "key space" : "key";
      key.textContent = letter === " " ? "space" : letter;
      row.appendChild(key);
      keys[letter] = key;
    }
    board.appendChild(row);
  }
}

function showNextKey() {
  // light up the key for the next letter (lower case, as capitals are on the same key)
  for (const letter in keys) {
    keys[letter].classList.remove("next");
  }
  if (position < chars.length) {
    const key = keys[chars[position].textContent.toLowerCase()];
    if (key) {
      key.classList.add("next");
    }
  }
}

function oops(letter) {
  // the wrong key flashes red for a moment
  const key = keys[letter.toLowerCase()];
  if (key) {
    key.classList.add("oops");
    setTimeout(function () {
      key.classList.remove("oops");
    }, 200);
  }
}

buildKeyboard();
@}
@2|
@2|showText();'''

ST_FILES = files_at(ST_HTML, ST_CSS, ST_JS, 12, "web/speed-typer")

FS_H = [500] * 7 + [560, 600, 600, 650, 710]

ADV2 = Project(
    8, "filter-studio", "Filter Studio",
    "Make a photo filter app: a sunset painted in code, filters that change every pixel, sliders, live previews "
    "on every button, before and after, frames, and your own photos.",
    "2 to 3 hours",
    ["Paint a scene in code with gradients and shapes",
     "Read and change every pixel of a picture with `getImageData`",
     "Keep filters in a table of functions, and build buttons from it",
     "Change brightness, contrast and saturation with simple sums",
     "Open a photo from the computer, and save the result as a file",
     "Lay out an app with a CSS grid that rearranges itself on a small screen"],
    ["A computer with a web browser",
     "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Days 4 to 6, for events and functions. A photo of your own is a bonus."],
    "Every photo app has filters: one tap and your picture turns black and white, warm and golden, or old "
    "fashioned brown. Underneath, a filter is a little sum done to every one of the picture's pixels, hundreds of "
    "thousands of times in the blink of an eye.\n\n"
    "Filter Studio paints its own picture in code, a sunset over mountains and a lake, so there is always "
    "something to work on. Then you will read its pixels, write nine filters, add sliders for brightness, "
    "contrast and saturation, show a preview of every filter on its button, open your own photos, compare "
    "before and after, add frames, and save the result.",
    [
        Step("The layout",
             "Choose **Advanced 2: Filter Studio** in the Web Studio. The page has a header, a canvas for the photo "
             "and a panel. A CSS grid puts the photo and the panel side by side: the photo's column takes all the "
             "space that is left, `1fr`, and the panel has 250 pixels. A **media query** switches to one column "
             "when the screen is narrower than 700 pixels, so it works on a phone.\n\n"
             "The canvas is 480 by 320 pixels inside, but `width: 100%` shows it as wide as its column, and "
             "`height: auto` keeps its shape.",
             files=FS_FILES[0], caption="The layout: the photo on the left, the panel on the right.",
             height=FS_H[0]),
        Step("Paint a picture",
             "`paintScene` paints a sunset in code. The sky is a gradient with three colour stops, the sun a "
             "circle, and the lake another gradient, like the sky upside down but darker. The sun's reflection "
             "is a pile of lines that get shorter as they go down.\n\n"
             "`mountains` draws a range from a list of points, each a pair of numbers that are parts of the "
             "canvas: 0.5 across means halfway. That way the picture fits a canvas of any size. Nine pine trees "
             "come from a loop, with `i % 3` making their sizes go small, middle, large, small, and so on.",
             files=FS_FILES[1], caption="A sunset over mountains and a lake, painted in code.", height=FS_H[1]),
        Step("Every pixel is a number",
             "`getImageData` gives the picture's pixels as one long list of numbers: red, green, blue and alpha, "
             "how solid it is, four numbers for every pixel, each from 0 to 255. 480 times 320 is 153,600 pixels, "
             "so that is 614,400 numbers, and the loop goes through them 4 at a time.\n\n"
             "Grey of the same brightness is 30 percent of the red, 59 percent of the green and 11 percent of the "
             "blue, because our eyes are most sensitive to green. `putImageData` puts the changed pixels back. "
             "Click Mono, and every pixel turns grey. Notice there is no way back yet!",
             files=FS_FILES[2], caption="Click Mono: every pixel becomes the grey of the same brightness.",
             height=FS_H[2]),
        Step("A table of filters",
             "`FILTERS` is a table: each filter has a name and a function that takes one pixel's red, green and "
             "blue, and gives back new ones in an array. The buttons are made from the table by a loop, so a new "
             "filter needs no new button code.\n\n"
             "The trick that makes it work is keeping the **original**. `original` holds the pixels as they were "
             "painted, and `render` always starts from them, so filters never pile up on top of each other, and "
             "Original takes you back. The chosen button gets the class `active` and `aria-pressed`.",
             files=FS_FILES[3], caption="Four filters, and Original always takes you back.", height=FS_H[3]),
        Step("More looks",
             "Warm adds red and takes away blue, and Cool does the opposite. Pop rounds every colour to the "
             "nearest of four levels, 0, 85, 170 or 255, for a poster look: `Math.round(r / 85) * 85`.\n\n"
             "Some sums go below 0 or above 255, which is fine: the pixel list is **clamped**, so it stores "
             "anything below 0 as 0, and anything above 255 as 255.",
             files=FS_FILES[4], caption="Pop: every colour rounded to one of four levels.", height=FS_H[4]),
        Step("Brightness, contrast and saturation",
             "Three sliders, used after the filter. Brightness adds the same amount to all three colours. "
             "Contrast stretches colours away from the middle, 128, or squeezes them towards it, by a factor "
             "worked out from the slider with a standard formula. Saturation mixes each colour with the grey of "
             "the same brightness: 0 percent is grey, 100 percent is unchanged, and 200 percent is extra "
             "vivid.\n\n"
             "Each slider's `input` event calls `render`, so the picture changes as you drag.",
             files=FS_FILES[5], caption="Drag the sliders to fine tune the picture.", height=FS_H[5]),
        Step("Filters that know where they are",
             "A pixel's place comes from its place in the list. `i / 4` is the pixel's number, `% image.width` "
             "gives how far along its row it is, x, and dividing by the width gives its row, y. Vignette uses them "
             "to darken pixels more the further they are from the middle, as old cameras did.\n\n"
             "Pixels is a different kind of filter. Its `draw` function shrinks the picture to a tenth of its size "
             "on a canvas that is never shown, then stretches it back with smoothing turned off, so every little "
             "pixel becomes a big square.",
             files=FS_FILES[6], caption="Vignette darkens the edges, and Pixels makes big square pixels.",
             height=FS_H[6]),
        Step("Previews",
             "Each button now shows a small preview of its filter, on a canvas of its own, 96 by 64 pixels. "
             "`drawPreviews` puts the original on a canvas that is never shown, `source`, draws it shrunk into "
             "each preview, and runs that filter on it. `changePixels` gets a third argument, `adjust`, so the "
             "previews ignore the sliders.",
             files=FS_FILES[7], caption="Every filter button shows a preview.", height=FS_H[7]),
        Step("Your own photo",
             "An `input` with `type=\"file\"` lets you choose a photo. `URL.createObjectURL` makes a web address "
             "for the chosen file that only this page can use. When the photo has loaded, it covers the canvas: "
             "scaled by the larger of the two ratios, so no part of the canvas is left empty, and centred. Then "
             "it becomes the new original.\n\n"
             "Your photo stays on your computer: nothing is sent anywhere.",
             files=FS_FILES[8], caption="Choose a photo of your own to filter.", height=FS_H[8]),
        Step("Before and after",
             "A slider splits the picture: the filtered picture on the left, and the original on the right, put "
             "back with `putImageData`'s extra numbers, which choose just a part of it. A white line marks the "
             "split, with labels either side.",
             files=FS_FILES[9], caption="Drag the slider to compare before and after.", height=FS_H[9]),
        Step("Save your picture",
             "`toDataURL` turns the canvas into a PNG picture, written out as text. A link with `download` makes "
             "the browser save what it links to as a file, instead of opening it, and `click()` clicks the link "
             "from the code.",
             files=FS_FILES[10], caption="Save picture saves your work as a PNG file.", height=FS_H[10],
             tip="The Web Studio's preview is not allowed to save files. Download your project from the Studio and "
                 "open that file: there, Save picture works."),
        Step("Frames",
             "Finally, frames: an instant photo border, deeper at the bottom with words on it, and a film strip "
             "with a row of holes made by a loop. `drawFrame` runs last in `render`, on top of everything "
             "else.",
             files=FS_FILES[11], caption="The finished Filter Studio, with a film strip frame.", height=FS_H[11]),
    ],
    ["The sunset scene appears when the page opens.",
     "Every filter button shows a preview, and clicking one changes the picture.",
     "Original always brings back the painted picture.",
     "The three sliders change the picture as they move.",
     "Choosing a photo of your own replaces the scene.",
     "The before and after slider splits the picture.",
     "The frames draw round the picture, and Save picture saves a PNG file from a downloaded copy."],
    [Challenge("A filter of your own",
               "Invent a filter and add it to the table, such as Night or Gold.",
               hint="Copy one of the filters in `FILTERS` and change its sums. For Night, keep a fifth of the "
                    "red and green, and half of the blue."),
     Challenge("Soft focus",
               "Add a filter that blurs the picture.",
               hint="The canvas can blur by itself: in a `draw` function like Pixels, set `pen.filter = "
                    "\"blur(4px)\"` before drawing the picture back onto itself, then set it back to "
                    "`\"none\"`."),
     Challenge("Stickers",
               "Click the photo to stamp an emoji on it.",
               hint="Listen for clicks on the canvas, and turn the click into canvas pixels as in the games. Keep "
                    "a list of stamps, and in `render`, after the filter and before the frame, draw each one with "
                    "`fillText` in a large font.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 4: the layout, the painting, pixels and the table of filters. Step 3 is the key idea: draw a few pixels on the board as a table of numbers.
2. Session 2, steps 5 to 8: more filters, the sliders, filters that use position, and the previews.
3. Session 3, steps 9 to 12: photos, before and after, saving and frames. Students can photograph something in school, with permission, and filter it.

## Mistakes to look out for

1. Filters pile up: `render` must start with `putImageData(original, 0, 0)`.
2. Strange colours everywhere: the loop must count up in 4s, using `i`, `i + 1` and `i + 2`.
3. *SecurityError* when reading pixels: this only happens with pictures from other websites. Photos chosen with the file box, and pictures painted in code, are fine.
4. Save picture does nothing in the Studio: that is expected, as the tip explains.

## Going further

Real photo apps do exactly this, but on the graphics card, millions of pixels at once. Ask students to try equal thirds of red, green and blue for the grey, and see why it looks wrong next to the 30, 59 and 11 mix.
""",
    words=[("pixel", "One dot of a picture, with red, green and blue values from 0 to 255."),
           ("getImageData", "Reads a canvas's pixels as one long list of numbers."),
           ("filter", "A sum done to every pixel, to change the look of a picture."),
           ("saturation", "How strong the colours are: none is grey, and more is more vivid."),
           ("contrast", "How far apart the dark and light parts of a picture are."),
           ("media query", "CSS that only applies when the screen is a certain size.")],
    result=Browser("", "Filter Studio with its filter previews", files=FS_FILES[11], height=FS_H[11],
                   scripts=True),
    icon="i-image")

ST_H = [430] * 11 + [570]

ADV3 = Project(
    9, "speed-typer", "Speed Typer",
    "Build a typing speed test: every letter its own span, live words a minute and accuracy, a countdown ring, "
    "a keyboard that lights up the next key, and a chart of your speed.",
    "2 to 3 hours",
    ["Split text into letters, and colour each one as it is typed",
     "Listen to the keyboard, and tell letters from other keys",
     "Time things with `Date.now` and `setInterval`",
     "Work out words a minute and accuracy",
     "Draw a line chart on a canvas",
     "Count mistakes in an object, and sort them"],
    ["A computer with a web browser and a keyboard",
     "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Days 4 to 6, for events, timers and state"],
    "Typing tests are some of the most popular little apps on the web: a passage of text, a clock, and letters "
    "lighting up as you type them right or wrong. They are also a good way to get faster at typing, which makes "
    "all your coding quicker.\n\n"
    "Speed Typer splits its text into single letters so each one can be coloured, listens to every key, works "
    "out your words a minute and accuracy as you go, and counts down a minute on a ring. At the end it draws a "
    "chart of your speed, second by second, and tells you which keys to practise. An on screen keyboard lights "
    "up the next key to press.",
    [
        Step("The layout",
             "Choose **Advanced 3: Speed Typer** in the Web Studio. The page has three stat cards in a CSS grid, a "
             "box for the text, and a New text button. The text uses Courier New, a **monospace** font, where "
             "every letter is the same width, as typing tests usually do. The cards are a see through white, "
             "`rgba(255, 255, 255, 0.06)`, which lets the background gradient show through.",
             files=ST_FILES[0], caption="The layout: three stats, the text and a button.", height=ST_H[0]),
        Step("Text from code",
             "`TEXTS` holds the passages to type. `showText` picks one at random and puts every letter in a "
             "`span` of its own, so that each letter can be coloured on its own later. `for...of` goes through a "
             "string letter by letter, and `chars` keeps all the spans in an array, so `chars[5]` is the sixth "
             "letter.",
             files=ST_FILES[1], caption="A random text, every letter in its own span.", height=ST_H[1]),
        Step("Type!",
             "The `keydown` event fires for every key. `event.key` is what the key types: a letter such as "
             "`\"a\"`, or a name such as `\"Shift\"` or `\"ArrowLeft\"`. Only single letters count, so "
             "`event.key.length !== 1` skips the rest.\n\n"
             "If the key matches the letter at `position`, that letter's span gets the class `right`, and "
             "otherwise `wrong`. Then `position` moves on. `preventDefault` stops Space from scrolling the page.",
             files=ST_FILES[2], caption="Click the page and type: right letters turn white, wrong ones red.",
             height=ST_H[2]),
        Step("Where am I?",
             "The next letter to type gets the class `now`: a line under it that blinks. The blink is a CSS "
             "**animation**: `@keyframes blink` makes the line's colour transparent halfway through, and "
             "`animation: blink 1s infinite` plays it once a second, for ever.",
             files=ST_FILES[3], caption="A blinking line shows the next letter.", height=ST_H[3]),
        Step("Backspace",
             "Backspace goes back one letter and takes its colour off, so a mistake can be put right. Its check "
             "comes before the single letters check, because `\"Backspace\"` is a long name and would be "
             "skipped.",
             files=ST_FILES[4], caption="Backspace goes back and clears a letter.", height=ST_H[4]),
        Step("The clock",
             "The clock starts with the first key: `setInterval` counts `timeLeft` down once a second. The ring "
             "is a `conic-gradient`: colour sweeping round a point, like the hand of a clock. Its custom property "
             "`--p` says how much of the ring is coloured, as a percentage, and the code sets it to the part of the "
             "minute that is left.",
             files=ST_FILES[5], caption="The ring counts down a minute from your first key.", height=ST_H[5]),
        Step("Words a minute and accuracy",
             "Typing speed is measured in **words a minute**, counting every five letters as a word. "
             "`Date.now()` gives the time in milliseconds, so the minutes since the start are "
             "`(Date.now() - startTime) / 60000`, and the right letters, divided by 5, divided by the minutes, is "
             "the speed.\n\n"
             "**Accuracy** is the letters typed right out of all the letters typed, as a percentage. `countRight` "
             "counts the spans with the class `right`, and `showStats` runs after every key.",
             files=ST_FILES[6], caption="Words a minute and accuracy change with every key.", height=ST_H[6]),
        Step("Time's up",
             "The test ends when the clock reaches 0 or the last letter is typed. `finish` stops the clock and "
             "shows the results, a section that was `hidden`. New text calls `restart`, which sets everything back, "
             "and `blur()` takes the keyboard away from the button, so the next keys go to the test.",
             files=ST_FILES[7], caption="When time is up, the results appear below.", height=ST_H[7]),
        Step("A chart of your speed",
             "Every second, `history` gets the words a minute so far, and `finish` draws them as a line chart on a "
             "canvas: faint lines every 20 words a minute, the speed as a line, and the area under it shaded with "
             "a gradient that fades to see through. `Math.max(...history)` finds the biggest number: `...` spreads "
             "the array out into separate numbers.",
             files=ST_FILES[8], caption="Finish a test to see a chart of your speed, second by second.",
             height=ST_H[8]),
        Step("Keys to practise",
             "`mistakes` is an **object** that counts the mistakes for each letter, such as `{ e: 3, w: 1 }`. "
             "`(mistakes[letter] || 0)` gives 0 for a letter with no count yet. At the end, `Object.keys` lists "
             "the letters, `sort` with a compare function puts the most mistakes first, and `slice(0, 3)` keeps "
             "the top three.",
             files=ST_FILES[9], caption="The results name the keys to practise.", height=ST_H[9]),
        Step("Easy, medium and hard",
             "`TEXTS` becomes an array of three arrays: easy texts all in lower case, medium ones with capitals "
             "and full stops, and hard ones with numbers and punctuation. Each level button has a `data-level` "
             "attribute, which the code reads as `this.dataset.level`, and `aria-pressed` shows which level is "
             "chosen.",
             files=ST_FILES[10], caption="Easy, medium and hard texts.", height=ST_H[10]),
        Step("An on screen keyboard",
             "`buildKeyboard` makes a keyboard from three strings of letters and a space bar, keeping every key in "
             "the object `keys`, so `keys[\"e\"]` is the E key. `showNextKey` lights up the key for the next "
             "letter, in lower case, because capitals are on the same key, and a wrong key flashes red for a "
             "fifth of a second. Now: how fast can you type?",
             files=ST_FILES[11], caption="The finished Speed Typer, with a keyboard that lights the next key.",
             height=ST_H[11]),
    ],
    ["A random text appears, one span for each letter.",
     "Right letters turn white and wrong ones red, and a blinking line shows the next letter.",
     "Backspace goes back and clears a letter.",
     "The ring counts down a minute from the first key.",
     "Words a minute and accuracy change as you type.",
     "At the end, the results show your speed, a chart and the keys to practise.",
     "The level buttons change the texts, and the keyboard lights the next key."],
    [Challenge("Personal best",
               "Keep your best words a minute, and show it with the results.",
               hint="Make a variable `best`. In `finish`, if `wpm()` is more than `best`, it becomes the new "
                    "best. Add it to the summary."),
     Challenge("Your own texts",
               "Add a box to paste in a text of your own to type.",
               hint="Add a `textarea` and a Use my text button. Give `showText` the text as an argument, and use a "
                    "random one when it is given nothing."),
     Challenge("Thirty seconds or two minutes",
               "Let the player choose how long the test lasts.",
               hint="Replace 60 everywhere with a variable, `length`, set by buttons, and use it for `timeLeft`, "
                    "the ring's percentage and `restart`.")],
    """
## Timing

Three sessions of about an hour:

1. Session 1, steps 1 to 5: the layout, letters as spans, typing, the blinking line and Backspace.
2. Session 2, steps 6 to 9: the clock, the maths of words a minute, the results and the chart. Work through the words a minute sum with real numbers on the board.
3. Session 3, steps 10 to 12: mistakes, levels and the keyboard. Then hold a class typing competition, and challenge students to beat their first score by the end of term.

## Mistakes to look out for

1. Typing does nothing: the page needs a click first, so that it has the keyboard. In the Web Studio, click the preview.
2. *TypeError* on the last letter: `chars[position]` is read after `position` has passed the end, so `finish` must come first.
3. A huge words a minute at the start: dividing by a tiny number of minutes, which is why `wpm` gives 0 for the first second.
4. The clock runs twice as fast after New text: `clearInterval` is missing from `restart`, so two clocks are running.

## Going further

Typing speed is a real skill: adults type about 40 words a minute on average, and fast typists over 80. Students can record their scores over a term, which makes a good data handling exercise: plot them on a chart like the one in step 9.
""",
    words=[("span", "An HTML element for a piece of text, here one letter, that can be styled on its own."),
           ("event.key", "What the key just pressed types, such as a, or its name, such as Shift."),
           ("words a minute", "Typing speed, counting every five letters as one word."),
           ("accuracy", "The part of what you typed that was right, as a percentage."),
           ("conic gradient", "Colours that sweep round a point, like the hand of a clock."),
           ("object", "Named values kept together, such as the mistakes for each letter.")],
    result=Browser("", "Speed Typer, ready to type", files=ST_FILES[11], height=ST_H[11], scripts=True),
    icon="i-timer")

ADVANCED = [ADV1, ADV2, ADV3]
