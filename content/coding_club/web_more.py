"""Coding Club, web track, days 7 to 11: five more projects of one session
each, with sliders, forms, objects, dates and a card that flips."""
from . import Step, Challenge, Project, Browser, change

STUDIO = "The [Web Studio](/coding-club/web-studio/), or Notepad"
BROWSER = "A computer with a web browser"


def page(title, body):
    """index.html for a page whose body is given, with its two files linked."""
    return """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>%s</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
%s
    <script src="script.js"></script>
  </body>
</html>""" % (title, body)


# ---------------------------------------------------------- day 7: colour mixer

CM_BODY = """    <h1>Colour Mixer</h1>
    <div id="swatch"></div>
    <div class="slider">
      <label for="red">Red</label>
      <input type="range" id="red" min="0" max="255" value="255">
    </div>
    <div class="slider">
      <label for="green">Green</label>
      <input type="range" id="green" min="0" max="255" value="128">
    </div>
    <div class="slider">
      <label for="blue">Blue</label>
      <input type="range" id="blue" min="0" max="255" value="0">
    </div>"""

CM_HTML1 = page("Colour Mixer", CM_BODY)
CM_HTML3 = change(CM_HTML1, ('value="255">\n', 'value="255">\n      <span class="num" id="redNum">255</span>\n'),
                  ('value="128">\n', 'value="128">\n      <span class="num" id="greenNum">128</span>\n'),
                  ('value="0">\n', 'value="0">\n      <span class="num" id="blueNum">0</span>\n'))
CM_HTML4 = change(CM_HTML3, ('<div id="swatch"></div>', '<div id="swatch">\n      <p id="code"></p>\n    </div>'))
CM_HTML7 = change(CM_HTML4, ('      <span class="num" id="blueNum">0</span>\n    </div>\n',
                             '      <span class="num" id="blueNum">0</span>\n    </div>\n    <div class="buttons">\n'
                             '      <button id="save">Save colour</button>\n    </div>\n    <div id="palette"></div>\n'))
CM_HTML8 = change(CM_HTML7, ('      <button id="save">Save colour</button>\n',
                             '      <button id="save">Save colour</button>\n      <button id="surprise">Surprise me</button>\n'))

CM_CSS1 = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  padding: 20px;
}

#swatch {
  width: 240px;
  height: 140px;
  margin: 0 auto 20px;
  border: 3px solid #333;
  border-radius: 12px;
  background: rgb(255, 128, 0);
}

.slider {
  margin: 12px 0;
}

label {
  display: inline-block;
  width: 60px;
  font-weight: bold;
  text-align: right;
}

input {
  width: 140px;
  vertical-align: middle;
}"""

CM_CSS3 = CM_CSS1 + """

.num {
  display: inline-block;
  width: 32px;
  text-align: left;
}"""

CM_CSS4 = CM_CSS3 + """

#code {
  margin: 0;
  line-height: 140px;
  font-size: 26px;
  font-weight: bold;
}"""

CM_CSS7 = CM_CSS4 + """

button {
  font-size: 18px;
  padding: 10px 20px;
  margin: 10px 4px;
  border: none;
  border-radius: 8px;
  background: #333;
  color: white;
  cursor: pointer;
}

.chip {
  display: inline-block;
  width: 44px;
  height: 44px;
  margin: 4px;
  border: 2px solid #333;
  border-radius: 8px;
}"""

CMJ2 = """const red = document.getElementById("red");
const green = document.getElementById("green");
const blue = document.getElementById("blue");
const swatch = document.getElementById("swatch");

function mix() {
  swatch.style.background = "rgb(" + red.value + ", " + green.value + ", " + blue.value + ")";
}

red.addEventListener("input", mix);
green.addEventListener("input", mix);
blue.addEventListener("input", mix);"""

CMJ3 = change(CMJ2, ('const swatch = document.getElementById("swatch");\n',
                     'const swatch = document.getElementById("swatch");\n'
                     'const redNum = document.getElementById("redNum");\n'
                     'const greenNum = document.getElementById("greenNum");\n'
                     'const blueNum = document.getElementById("blueNum");\n'),
              ('blue.value + ")";\n}', 'blue.value + ")";\n  redNum.textContent = red.value;\n'
                                     '  greenNum.textContent = green.value;\n  blueNum.textContent = blue.value;\n}'))
CMJ4 = change(CMJ3, ('const blueNum = document.getElementById("blueNum");\n',
                     'const blueNum = document.getElementById("blueNum");\nconst code = document.getElementById("code");\n'),
              ('  swatch.style.background = "rgb(" + red.value + ", " + green.value + ", " + blue.value + ")";\n',
               '  const colour = "rgb(" + red.value + ", " + green.value + ", " + blue.value + ")";\n'
               '  swatch.style.background = colour;\n  code.textContent = colour;\n'),
              ('blue.addEventListener("input", mix);', 'blue.addEventListener("input", mix);\nmix();'))
CMJ5 = change(CMJ4, ('function mix() {\n', 'function hex(n) {\n  return Number(n).toString(16).padStart(2, "0").toUpperCase();\n'
                                          '}\n\nfunction mix() {\n'),
              ('  code.textContent = colour;\n',
               '  code.textContent = "#" + hex(red.value) + hex(green.value) + hex(blue.value);\n'))
CMJ6 = change(CMJ5, ('  blueNum.textContent = blue.value;\n',
                     '  blueNum.textContent = blue.value;\n'
                     '  const brightness = (red.value * 299 + green.value * 587 + blue.value * 114) / 1000;\n'
                     '  if (brightness > 128) {\n    code.style.color = "black";\n  } else {\n'
                     '    code.style.color = "white";\n  }\n'))
CMJ7 = CMJ6 + """

const palette = document.getElementById("palette");

document.getElementById("save").addEventListener("click", function () {
  const chip = document.createElement("div");
  chip.className = "chip";
  chip.style.background = code.textContent;
  chip.title = code.textContent;
  palette.appendChild(chip);
});"""
CMJ8 = CMJ7 + """

function randomValue() {
  return Math.floor(Math.random() * 256);
}

document.getElementById("surprise").addEventListener("click", function () {
  red.value = randomValue();
  green.value = randomValue();
  blue.value = randomValue();
  mix();
});"""

DAY7 = Project(
    7, "colour-mixer", "Colour Mixer",
    "Mix any colour from red, green and blue light with three sliders, see its hex code, and save the ones you "
    "like.",
    "45 to 60 minutes",
    ["Read sliders, made with `<input type=\"range\">`, as they move",
     "Mix a colour from red, green and blue",
     "Write numbers in hexadecimal with `toString(16)`",
     "Make new elements with `createElement`"],
    [BROWSER, STUDIO, "Days 4 and 5, for buttons and events"],
    [
        Step("Three sliders",
             "In the Web Studio, choose **Day 7: Colour Mixer**. The page has a box for the colour, called the "
             "swatch, and three sliders. `<input type=\"range\">` makes a slider, and `min`, `max` and `value` "
             "give its lowest, highest and starting numbers: 0 to 255, the same range a screen uses for each "
             "colour of light.",
             files={"index.html": CM_HTML1, "style.css": CM_CSS1, "script.js": ""},
             caption="A swatch and three sliders. They move, but nothing changes yet.", height=400),
        Step("Mix!",
             "Every colour on a screen is mixed from red, green and blue light. In CSS, `rgb(255, 128, 0)` is "
             "red at full power, green at half and no blue: orange.\n\n"
             "An `input` event happens every time a slider moves, not just when you let go. Each one calls "
             "`mix`, which builds the `rgb(...)` text from the three sliders and colours the swatch with it.",
             files={"script.js": CMJ2},
             caption="Drag the sliders: the swatch mixes the colour as you go.", height=400),
        Step("Show the numbers",
             "Put a number beside each slider, so you can see exactly how much of each colour is in the mix. "
             "Each `<span>` has an id, and `mix` copies the slider's value into it.",
             files={"index.html": CM_HTML3, "style.css": CM_CSS3, "script.js": CMJ3},
             caption="Each slider shows its number as it moves.", height=400),
        Step("The colour's code",
             "Show the colour's CSS code inside the swatch. `colour` keeps the text, so it is only built once. "
             "`mix()` on the last line runs once when the page opens, so the code is there from the start.",
             files={"index.html": CM_HTML4, "style.css": CM_CSS4, "script.js": CMJ4},
             caption="The swatch shows the code for its colour.", height=400),
        Step("Hex codes",
             "Web designers usually write a colour as a hex code, such as `#FF8000`: a hash, then two "
             "**hexadecimal** digits each for red, green and blue. Hexadecimal counts in sixteens, with A to F "
             "for ten to fifteen, so 255 is FF and 128 is 80.\n\n"
             "`toString(16)` writes a number in hexadecimal. `padStart(2, \"0\")` adds a 0 to the front of a "
             "single digit, so 8 becomes 08 and every colour has exactly two digits.",
             files={"script.js": CMJ5},
             caption="Orange is #FF8000.", height=400,
             watch="A slider's value is text, such as `\"255\"`, and turning text into hexadecimal leaves it "
                   "unchanged. `Number(n)` turns it into a number first."),
        Step("Readable on any colour",
             "Black writing is hard to read on dark blue, and white is hard to read on yellow. Work out how "
             "bright the colour is, and choose the writing to suit. Our eyes see green as brighter than red, and "
             "red as brighter than blue, so each counts for a different amount.",
             files={"script.js": CMJ6},
             caption="Slide the colour dark, and the writing turns white.", height=400,
             tip="`*` turns text into numbers before it multiplies, so `red.value * 299` works without "
                 "`Number()`. `+` is different: with text, it joins instead of adding."),
        Step("Save your colours",
             "Add a Save button and an empty `palette`. Each press makes a new element with "
             "`document.createElement(\"div\")`, gives it the `chip` class and the colour, and adds it to the end "
             "of the palette with `appendChild`. `title` is the words that appear when you point at a chip.",
             files={"index.html": CM_HTML7, "style.css": CM_CSS7, "script.js": CMJ7},
             caption="Mix a colour, press Save colour, and a chip of it joins the palette.", height=480),
        Step("Surprise me",
             "A button for a random colour. `Math.random() * 256` rounded down picks a whole number from 0 to "
             "255. Setting a slider's `value` moves it, but does not cause an `input` event, so call `mix()` "
             "yourself.",
             files={"index.html": CM_HTML8, "script.js": CMJ8},
             caption="The finished Colour Mixer. Press Surprise me!", height=480),
    ],
    ["Each slider changes its own amount of colour, and its number.",
     "The swatch shows the colour's hex code, such as #FF8000.",
     "The writing is black on light colours and white on dark ones.",
     "Save colour adds a chip of the colour to the palette.",
     "Surprise me moves all three sliders to a random colour."],
    [Challenge("Load a saved colour",
               "Make each chip in the palette clickable, to load its colour back onto the sliders.",
               hint="When a chip is saved, keep the three slider values in `const` variables. Give the chip a "
                    "click listener that puts them back into the sliders and calls `mix()`. Each chip's function "
                    "remembers its own three numbers.",
               files={"script.js": change(CMJ8, ('  palette.appendChild(chip);\n',
                                                 '  const r = red.value;\n  const g = green.value;\n'
                                                 '  const b = blue.value;\n  chip.addEventListener("click", function () {\n'
                                                 '    red.value = r;\n    green.value = g;\n    blue.value = b;\n'
                                                 '    mix();\n  });\n  palette.appendChild(chip);\n'))}),
     Challenge("The opposite colour",
               "Show a second swatch with the opposite colour: 255 take away each amount.",
               hint="Add `<div id=\"opposite\" class=\"chip\"></div>` under the swatch. In `mix`, colour it with "
                    "`\"rgb(\" + (255 - red.value) + \", \" ...`, and the same for green and blue.",
               files={"index.html": change(CM_HTML8, ('    </div>\n    <div class="slider">\n      <label for="red">',
                                                      '    </div>\n    <div id="opposite" class="chip"></div>\n'
                                                      '    <div class="slider">\n      <label for="red">')),
                      "script.js": change(CMJ8, ('  swatch.style.background = colour;\n',
                                                 '  swatch.style.background = colour;\n'
                                                 '  document.getElementById("opposite").style.background = "rgb(" + '
                                                 '(255 - red.value) + ", " +\n    (255 - green.value) + ", " + '
                                                 '(255 - blue.value) + ")";\n'))}),
     Challenge("Match it",
               "Turn it into a game: show a random target colour, and the player mixes the closest match they "
               "can.",
               hint="Keep three random numbers for the target and colour a second box with them. A Check button "
                    "adds up how far each slider is from its target, using `Math.abs()`, for a score where 0 is "
                    "perfect.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Ask what colour they think 255, 255, 0 makes before anyone tries it: yellow surprises most people, who expect mixing paints.
2. 20 minutes: steps 3 to 5. Hexadecimal is on the GCSE specifications, so step 5 is worth a few minutes at the board: 255 is 15 sixteens and 15 ones, FF.
3. 20 minutes: steps 6 to 8, and the tests.

## Mistakes to look out for

1. `"input"` misspelt in `addEventListener`: there is no error, and nothing happens. Events with a wrong name never happen.
2. `mix` written as `mix()` in `addEventListener`: it runs once straight away instead of on every move.
3. `toString(16)` used on the slider's text without `Number()`: the code shows 255 instead of FF.
4. `padStart` missing: colours with a small amount come out with five digits, such as #FF800, which is not a colour.
5. A chip with no size: an empty `div` is 0 pixels tall, so check the `.chip` CSS has a width and a height.

## Going further

Each amount from 0 to 255 fits in one byte, 8 bits, so a colour is 24 bits: over 16 million colours. This links straight to binary, hexadecimal and how images are stored, which the GCSE specifications cover.
""",
    words=[("RGB", "Red, green and blue: the three colours of light a screen mixes every colour from."),
           ("hexadecimal", "Counting in sixteens, with the digits 0 to 9 and A to F. FF is 255."),
           ("slider", "A control you drag, made with `<input type=\"range\">`."),
           ("element", "One part of a page, such as a `div` or a button. `createElement` makes a new one.")],
    icon="i-palette", result=Browser("", "The Colour Mixer, mixing orange", files={"index.html": CM_HTML8,
                                                                                   "style.css": CM_CSS7,
                                                                                   "script.js": CMJ8},
                                     height=480, scripts=True))

# ------------------------------------------------------ day 8: silly story maker

SS_BODY = """    <h1>Silly Story Maker</h1>
    <div id="form">
      <label for="name">A name</label>
      <input id="name" type="text">
      <label for="animal">An animal</label>
      <input id="animal" type="text">
      <label for="place">A place</label>
      <input id="place" type="text">
      <label for="food">A food</label>
      <input id="food" type="text">
      <label for="number">A number from 2 to 99</label>
      <input id="number" type="number" min="2" max="99">
    </div>
    <div class="buttons">
      <button id="make">Make my story</button>
    </div>
    <p id="story"></p>"""

SS_HTML1 = page("Silly Story Maker", SS_BODY)
SS_HTML7 = change(SS_HTML1, ('      <button id="make">Make my story</button>\n',
                             '      <button id="fill">Fill it for me</button>\n      <button id="make">Make my story</button>\n'))
SS_HTML8 = change(SS_HTML7, ('      <button id="make">Make my story</button>\n',
                             '      <button id="make">Make my story</button>\n      <button id="clear">Start again</button>\n'))

SS_CSS1 = """body {
  font-family: Arial, sans-serif;
  max-width: 560px;
  margin: 0 auto;
  padding: 20px;
  background: #fff8e7;
}

h1 {
  text-align: center;
  color: #c2410c;
}

#form {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  align-items: center;
}

input {
  width: 100%;
  box-sizing: border-box;
  font-size: 18px;
  padding: 6px;
}

.buttons {
  text-align: center;
  margin: 20px 0;
}

button {
  font-size: 18px;
  padding: 12px 20px;
  margin: 4px;
  border: none;
  border-radius: 30px;
  background: #c2410c;
  color: white;
  cursor: pointer;
}

#story {
  font-size: 20px;
  line-height: 1.5;
}"""

SS_CSS4 = SS_CSS1 + """

.error {
  color: firebrick;
  font-weight: bold;
}"""

SS_CSS8 = change(SS_CSS4, ("""#story {
  font-size: 20px;
  line-height: 1.5;
}""", """#story {
  font-size: 20px;
  line-height: 1.5;
  padding: 16px 20px;
  background: white;
  border: 3px solid #c2410c;
  border-radius: 12px;
}

#story:empty {
  display: none;
}"""))

SSJ2 = """const story = document.getElementById("story");

document.getElementById("make").addEventListener("click", function () {
  const name = document.getElementById("name").value;
  const animal = document.getElementById("animal").value;
  const place = document.getElementById("place").value;
  story.textContent = name + " took their pet " + animal + " to " + place + ".";
});"""

SSJ3 = change(SSJ2, ('  const place = document.getElementById("place").value;\n',
                     '  const place = document.getElementById("place").value;\n'
                     '  const food = document.getElementById("food").value;\n'
                     '  const number = document.getElementById("number").value;\n'),
              ('  story.textContent = name + " took their pet " + animal + " to " + place + ".";\n',
               '  story.textContent =\n'
               '    `One day, ${name} took their pet ${animal} to ${place}. ` +\n'
               '    `The ${animal} was so hungry that it ate ${number} bowls of ${food}! ` +\n'
               '    `Then it fell fast asleep, and ${name} had to carry it all the way home.`;\n'))
SSJ4 = change(SSJ3, ('  story.textContent =\n',
                     '  if (name === "" || animal === "" || place === "" || food === "" || number === "") {\n'
                     '    story.textContent = "Fill in every box first!";\n    story.className = "error";\n'
                     '    return;\n  }\n  story.className = "";\n  story.textContent =\n'))
SSJ5 = change(SSJ4, ('  story.className = "";\n',
                     '  if (Number(number) < 2 || Number(number) > 99) {\n'
                     '    story.textContent = "The number must be from 2 to 99.";\n    story.className = "error";\n'
                     '    return;\n  }\n  story.className = "";\n'))
SSJ6 = change(SSJ5, ('  story.className = "";\n',
                     '  story.className = "";\n  const endings = [\n'
                     '    `Then it fell fast asleep, and ${name} had to carry it all the way home.`,\n'
                     '    `Then it burped so loudly that everyone in ${place} clapped.`,\n'
                     '    `Then it asked for pudding.`\n  ];\n'
                     '  const ending = endings[Math.floor(Math.random() * endings.length)];\n'),
              ("    `The ${animal} was so hungry that it ate ${number} bowls of ${food}! ` +\n"
               "    `Then it fell fast asleep, and ${name} had to carry it all the way home.`;\n",
               "    `The ${animal} was so hungry that it ate ${number} bowls of ${food}! ` +\n"
               "    ending;\n"))
SSJ7 = change(SSJ6, ('const story = document.getElementById("story");\n',
                     'const story = document.getElementById("story");\n\n'
                     'const names = ["Captain Pickles", "Granny Zoom", "Sir Wobbles", "Ziggy"];\n'
                     'const animals = ["penguin", "giraffe", "hamster", "octopus"];\n'
                     'const places = ["the moon", "a castle", "the swimming pool", "Paris"];\n'
                     'const foods = ["spaghetti", "jelly", "custard", "pickled onions"];\n\n'
                     'function pick(list) {\n  return list[Math.floor(Math.random() * list.length)];\n}\n'),
              ('  const ending = endings[Math.floor(Math.random() * endings.length)];\n',
               '  const ending = pick(endings);\n'))
SSJ7 += """

document.getElementById("fill").addEventListener("click", function () {
  document.getElementById("name").value = pick(names);
  document.getElementById("animal").value = pick(animals);
  document.getElementById("place").value = pick(places);
  document.getElementById("food").value = pick(foods);
  document.getElementById("number").value = Math.floor(Math.random() * 98) + 2;
});"""
SSJ8 = SSJ7 + """

document.getElementById("clear").addEventListener("click", function () {
  for (const box of document.querySelectorAll("input")) {
    box.value = "";
  }
  story.textContent = "";
});"""

DAY8 = Project(
    8, "story-maker", "Silly Story Maker",
    "Fill in a name, an animal, a place, a food and a number, and the page writes a silly story with them.",
    "45 to 60 minutes",
    ["Read what is typed into a box with `.value`",
     "Build text from variables with template literals",
     "Check the input before using it: validation",
     "Pick random words from arrays"],
    [BROWSER, STUDIO, "Days 4 and 6, for buttons and boxes"],
    [
        Step("The form",
             "In the Web Studio, choose **Day 8: Silly Story Maker**. Each box has a `<label>`, whose `for` "
             "matches the box's id: clicking the words then puts the cursor in the box. `display: grid` with two "
             "columns lines each label up beside its box.",
             files={"index.html": SS_HTML1, "style.css": SS_CSS1, "script.js": ""},
             caption="Five boxes to fill in, and a button.", height=440),
        Step("A first sentence",
             "When the button is pressed, read three of the boxes with `.value` and join them into a sentence "
             "with `+`. Remember the spaces inside the quotes, or the words run together.",
             files={"script.js": SSJ2},
             caption="Fill in the first three boxes and press Make my story.", height=460),
        Step("Template literals",
             "Joining lots of text with `+` gets messy. A **template literal** is text between backticks, the key "
             "to the left of 1 on most keyboards, and `${name}` inside it drops in the value of `name`. Three of "
             "them, joined with `+`, make the whole story.",
             files={"script.js": SSJ3},
             caption="Fill in every box for the whole story.", height=500,
             watch="Backticks, not quotes: `${name}` inside ordinary quotes appears just as it is, dollar sign and "
                   "all."),
        Step("Fill in every box",
             "Press the button with an empty box and the story has a gap. Checking input before using it is "
             "called **validation**, and this is a presence check: is there anything there? `||` means or, so "
             "the message shows if any box is empty, and `return` stops the function there.",
             files={"style.css": SS_CSS4, "script.js": SSJ4},
             caption="Press the button with a box empty: a message, not a story.", height=500),
        Step("A range check",
             "The number box asks for 2 to 99, but nothing stops someone typing 5000. A **range check** makes "
             "sure the number is between two limits. The box's value is text, so `Number()` turns it into a "
             "number first.",
             files={"script.js": SSJ5},
             caption="Type 5000 and the page asks for a number from 2 to 99.", height=500),
        Step("A random ending",
             "Give the story three possible endings, in an array of template literals, and pick one at random. "
             "The endings are made inside the function, so they can use the words that were typed.",
             files={"script.js": SSJ6},
             caption="Press the button again: the ending can change.", height=500),
        Step("Fill it for me",
             "Stuck for ideas? A second button fills every box with a random choice. `pick` gives back a random "
             "item from any array, so it works for names, animals, places, foods and endings alike. "
             "`Math.random() * 98` rounded down, plus 2, gives a number from 2 to 99.",
             files={"index.html": SS_HTML7, "script.js": SSJ7},
             caption="Press Fill it for me, then Make my story.", height=520),
        Step("Start again",
             "A last button clears everything. `document.querySelectorAll(\"input\")` finds every `<input>` on "
             "the page, and the loop empties each one. In the CSS, the story gets a white page with a border, and "
             "`#story:empty` hides it when there is nothing in it.",
             files={"index.html": SS_HTML8, "style.css": SS_CSS8, "script.js": SSJ8},
             caption="The finished Silly Story Maker.", height=560),
    ],
    ["An empty box shows a message instead of a story.",
     "A number outside 2 to 99 shows a message too.",
     "With every box filled in, the story uses all five words.",
     "The ending changes at random.",
     "Fill it for me fills every box, and Start again empties them."],
    [Challenge("A capital name",
               "Make sure the name always starts with a capital letter in the story, even if it was typed in "
               "small letters.",
               hint="`name[0]` is the first letter and `name.slice(1)` is the rest. Join `name[0].toUpperCase()` "
                    "and the rest back together. Use `let` for `name`, so it can change.",
               files={"script.js": change(SSJ8, ('  const name = document.getElementById("name").value;\n',
                                                 '  let name = document.getElementById("name").value;\n'),
                                          ('  story.className = "";\n  const endings',
                                           '  story.className = "";\n'
                                           '  name = name[0].toUpperCase() + name.slice(1);\n  const endings'))}),
     Challenge("Count the words",
               "Under the story, show how many words it has.",
               hint="`story.textContent.split(\" \")` cuts the story into an array at every space, and `.length` "
                    "says how many pieces there are."),
     Challenge("Two stories",
               "Write a second story, and choose one of the two at random each time.",
               hint="Make both stories, as template literals, into an array called `stories`, and use "
                    "`pick(stories)`, just as the endings do.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Have students read each other's first sentences aloud.
2. 15 minutes: step 3. Show where the backtick key is: on UK keyboards it is to the left of 1, under Esc.
3. 15 minutes: steps 4 and 5. These are the presence and range checks from the GCSE specifications, so name them.
4. 15 minutes: steps 6 to 8, and the tests.

## Mistakes to look out for

1. Quotes instead of backticks round a template literal: the story shows `${name}` instead of the name.
2. A missing space between sentences, at the end of each template literal before the `+`.
3. `=` instead of `===` in the presence check: `=` sets a value instead of comparing, so the console shows *Assignment to constant variable*.
4. `return` missing after the error message: the message flashes and the story replaces it straight away.
5. A box's id and its `getElementById` not matching: *Cannot read properties of null* in the console, and nothing happens.

## Going further

Validation is everywhere: sign up forms, online shops and the school's own systems check presence, range, length and format. Ask students which checks they have met on websites, and what happens without them.
""",
    words=[("template literal", "Text between backticks, where `${...}` drops in a value."),
           ("validation", "Checking input is sensible before it is used."),
           ("presence check", "Validation that makes sure something was entered."),
           ("range check", "Validation that makes sure a number is between two limits.")],
    icon="i-book")

# ---------------------------------------------------------- day 9: tuck shop

TS_BODY = """    <h1>Tuck Shop</h1>
    <div id="shop">
      <div class="panel">
        <h2>Menu</h2>
        <div id="menu"></div>
      </div>
      <div class="panel">
        <h2>Basket</h2>
        <ul id="basket"></ul>
        <p id="total">Total: £0.00</p>
      </div>
    </div>"""

TS_HTML1 = page("Tuck Shop", TS_BODY)
TS_HTML7 = change(TS_HTML1, ('        <p id="total">Total: £0.00</p>\n',
                             '        <p id="total">Total: £0.00</p>\n        <p id="left">Money left: £3.00</p>\n'
                             '        <p id="message"></p>\n'))
TS_HTML8 = change(TS_HTML7, ('        <p id="message"></p>\n',
                             '        <button id="pay">Pay</button>\n        <p id="message"></p>\n'))

TS_CSS1 = """body {
  font-family: Arial, sans-serif;
  background: #eef6ff;
  padding: 20px;
}

h1 {
  text-align: center;
}

#shop {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  justify-content: center;
}

.panel {
  flex: 1 1 160px;
  max-width: 260px;
  background: white;
  border-radius: 12px;
  padding: 10px 20px 20px;
}

#total {
  font-size: 20px;
  font-weight: bold;
}"""

TS_CSS2 = TS_CSS1 + """

#menu button {
  display: block;
  width: 100%;
  margin: 8px 0;
  padding: 10px;
  font-size: 17px;
  text-align: left;
  border: 2px solid #1971c2;
  border-radius: 8px;
  background: white;
  cursor: pointer;
}

#menu button:hover {
  background: #d0ebff;
}"""

TS_CSS6 = TS_CSS2 + """

#basket button {
  margin-left: 8px;
  font-size: 13px;
  cursor: pointer;
}"""

TS_CSS7 = TS_CSS6 + """

#message {
  color: firebrick;
  font-weight: bold;
}"""

TS_CSS8 = TS_CSS7 + """

#pay {
  font-size: 18px;
  padding: 10px 30px;
  border: none;
  border-radius: 8px;
  background: #2f9e44;
  color: white;
  cursor: pointer;
}"""

TS_ITEMS = """const items = [
  { name: "Apple", price: 40, emoji: "🍎" },
  { name: "Banana", price: 35, emoji: "🍌" },
  { name: "Cookie", price: 60, emoji: "🍪" },
  { name: "Popcorn", price: 80, emoji: "🍿" },
  { name: "Smoothie", price: 95, emoji: "🥤" },
  { name: "Water", price: 50, emoji: "💧" }
];
"""

TSJ2 = TS_ITEMS + """
const menu = document.getElementById("menu");

for (const item of items) {
  const button = document.createElement("button");
  button.textContent = item.emoji + " " + item.name;
  menu.appendChild(button);
}"""

TSJ3 = change(TSJ2, ('const menu = document.getElementById("menu");\n',
                     'const menu = document.getElementById("menu");\n\n'
                     'function money(pence) {\n  return "£" + (pence / 100).toFixed(2);\n}\n'),
              ('  button.textContent = item.emoji + " " + item.name;\n',
               '  button.textContent = item.emoji + " " + item.name + " " + money(item.price);\n'))
TSJ4 = change(TSJ3, ('const menu = document.getElementById("menu");\n',
                     'const menu = document.getElementById("menu");\nconst basketList = document.getElementById("basket");\n'
                     'const basket = [];\n'),
              ('  return "£" + (pence / 100).toFixed(2);\n}\n',
               '  return "£" + (pence / 100).toFixed(2);\n}\n\nfunction showBasket() {\n  basketList.innerHTML = "";\n'
               '  for (const item of basket) {\n    const line = document.createElement("li");\n'
               '    line.textContent = item.emoji + " " + item.name + " " + money(item.price);\n'
               '    basketList.appendChild(line);\n  }\n}\n'),
              ('  menu.appendChild(button);\n', '  button.addEventListener("click", function () {\n'
                                               '    basket.push(item);\n    showBasket();\n  });\n'
                                               '  menu.appendChild(button);\n'))
TSJ5 = change(TSJ4, ('const basket = [];\n', 'const totalText = document.getElementById("total");\nconst basket = [];\n'),
              ('\nfunction showBasket() {\n', '\nfunction basketTotal() {\n  let total = 0;\n'
                                             '  for (const item of basket) {\n    total = total + item.price;\n  }\n'
                                             '  return total;\n}\n\nfunction showBasket() {\n'),
              ('    basketList.appendChild(line);\n  }\n}\n',
               '    basketList.appendChild(line);\n  }\n  totalText.textContent = "Total: " + money(basketTotal());\n}\n'))
TSJ6 = change(TSJ5, ('  for (const item of basket) {\n    const line = document.createElement("li");\n'
                     '    line.textContent = item.emoji + " " + item.name + " " + money(item.price);\n'
                     '    basketList.appendChild(line);\n',
                     '  for (let i = 0; i < basket.length; i++) {\n    const item = basket[i];\n'
                     '    const line = document.createElement("li");\n'
                     '    line.textContent = item.emoji + " " + item.name + " " + money(item.price);\n'
                     '    const remove = document.createElement("button");\n    remove.textContent = "Remove";\n'
                     '    remove.addEventListener("click", function () {\n      basket.splice(i, 1);\n'
                     '      showBasket();\n    });\n    line.appendChild(remove);\n'
                     '    basketList.appendChild(line);\n'))
TSJ7 = change(TSJ6, ('const basket = [];\n', 'const leftText = document.getElementById("left");\n'
                                             'const message = document.getElementById("message");\n'
                                             'const basket = [];\nconst budget = 300;\n'),
              ('  totalText.textContent = "Total: " + money(basketTotal());\n',
               '  totalText.textContent = "Total: " + money(basketTotal());\n'
               '  leftText.textContent = "Money left: " + money(budget - basketTotal());\n'),
              ('    basket.push(item);\n', '    if (basketTotal() + item.price > budget) {\n'
                                           '      message.textContent = "Not enough money left for that!";\n'
                                           '      return;\n    }\n    message.textContent = "";\n'
                                           '    basket.push(item);\n'))
TSJ8 = TSJ7 + """

document.getElementById("pay").addEventListener("click", function () {
  if (basket.length === 0) {
    message.textContent = "Your basket is empty.";
    return;
  }
  message.textContent = "Thank you! You paid " + money(basketTotal()) + ". Enjoy your snacks!";
  basket.splice(0, basket.length);
  showBasket();
});"""

TS_FINAL = {"index.html": TS_HTML8, "style.css": TS_CSS8, "script.js": TSJ8}

DAY9 = Project(
    9, "tuck-shop", "Tuck Shop",
    "Run a tuck shop: a menu made by code, a basket that adds up, and a budget of £3 that you cannot go over.",
    "50 to 60 minutes",
    ["Keep data in **objects**, with a name for each value",
     "Build a page from an array with a loop",
     "Add up money exactly by counting in pence",
     "Remove things from an array with `splice`"],
    [BROWSER, STUDIO, "Day 7, for `createElement`"],
    [
        Step("The shop",
             "In the Web Studio, choose **Day 9: Tuck Shop**. The page has a Menu, which is empty for now, and a "
             "Basket. `flex-wrap: wrap` puts the two panels side by side when there is room, and one above the "
             "other on a phone. `flex: 1 1 160px` lets each panel grow or shrink from 160 pixels wide.",
             files={"index.html": TS_HTML1, "style.css": TS_CSS1, "script.js": ""},
             caption="An empty menu and an empty basket.", height=400),
        Step("A menu from data",
             "Each item is an **object**: values in curly brackets, each with a name, such as `name`, `price` and "
             "`emoji`. `item.price` reads one of them. The loop `for (const item of items)` takes each object in "
             "turn and makes a button for it.\n\n"
             "Prices are in pence: 40 is 40p. Whole numbers add up exactly, but money in pounds, such as 0.1 and "
             "0.2, does not always.",
             files={"style.css": TS_CSS2, "script.js": TSJ2},
             caption="Six buttons, made by code from the data.", height=560,
             tip="Adding a seventh item to the array adds a seventh button, with no new HTML. That is the point "
                 "of building a page from data."),
        Step("Show the prices",
             "`money` turns pence into pounds for people to read. Dividing by 100 makes 40 into 0.4, and "
             "`toFixed(2)` writes it with exactly two decimal places: 0.40.",
             files={"script.js": TSJ3},
             caption="Every item shows its price in pounds.", height=560),
        Step("Into the basket",
             "`basket` starts as an empty array. Clicking an item `push`es it onto the end of the basket, then "
             "`showBasket` empties the list and makes a line, `<li>`, for each item in the basket.",
             files={"script.js": TSJ4},
             caption="Click items to add them to the basket.", height=560,
             tip="`basket` is `const`, yet it changes. `const` means it is always the same array, but what is in "
                 "the array can change."),
        Step("The total",
             "`basketTotal` adds up the prices, starting from 0 and adding each one in turn, then gives back the "
             "answer with `return`. `showBasket` shows it, in pounds, under the basket.",
             files={"script.js": TSJ5},
             caption="The total adds up as you shop.", height=560),
        Step("Changed your mind?",
             "Give each line a Remove button. This loop counts with `i`, so each button knows its item's "
             "position. `basket.splice(i, 1)` takes 1 item out of the array at position `i`, and the basket is "
             "drawn again.",
             files={"style.css": TS_CSS6, "script.js": TSJ6},
             caption="Remove takes an item back out, and the total drops.", height=560),
        Step("A budget",
             "You have £3, which is 300 pence. Before an item goes in the basket, check it would not take the "
             "total over the budget. If it would, show a message and `return` without adding it. The money left "
             "is the budget take away the total.",
             files={"index.html": TS_HTML7, "style.css": TS_CSS7, "script.js": TSJ7},
             caption="Try to spend more than £3: the shop says no.", height=560),
        Step("Pay",
             "A Pay button thanks you, then empties the basket with `splice(0, basket.length)`: every item, from "
             "position 0. An empty basket cannot be paid for.",
             files={"index.html": TS_HTML8, "style.css": TS_CSS8, "script.js": TSJ8},
             caption="The finished Tuck Shop. Fill a basket and pay.", height=580),
    ],
    ["The menu shows six items, each with its price.",
     "Clicking an item adds it to the basket, and the total goes up.",
     "Remove takes an item out, and the total goes down.",
     "The total can never go over £3.00.",
     "Pay empties the basket, but only when there is something in it."],
    [Challenge("Cheapest first",
               "Sort the menu so the cheapest item comes first.",
               hint="Before the loop, `items.sort(function (a, b) { return a.price - b.price; });` puts the items "
                    "in order of price. `sort` uses the function to compare two items at a time.",
               files={"script.js": change(TSJ8, ('\nfor (const item of items) {\n',
                                                 '\nitems.sort(function (a, b) {\n  return a.price - b.price;\n});\n\n'
                                                 'for (const item of items) {\n'))}),
     Challenge("Counts, not copies",
               "Show \"Apple × 2\" in the basket, instead of two lines that say Apple.",
               hint="Before making the lines, count each item with an object: `counts[item.name]` goes up by 1 "
                    "for each one in the basket. Then make one line for each name."),
     Challenge("Meal deal",
               "Any drink with any snack costs £1.00. Take the right amount off the total.",
               hint="Give each item a `type`, such as `\"drink\"` or `\"snack\"`. Count each type in the basket: "
                    "the number of deals is the smaller count, `Math.min(drinks, snacks)`.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Objects are the big idea of the day: compare one to a record in a database, with its fields.
2. 20 minutes: steps 3 to 5.
3. 20 minutes: steps 6 to 8, then swap shops and test each other's budgets.

## Mistakes to look out for

1. A missing comma between objects in the array, or after the last value in one: *SyntaxError*, and no menu at all.
2. `item.Price` instead of `item.price`: names are case sensitive, and a missing one gives `undefined`, so the prices show NaN.
3. `basket.push(item)` without `showBasket()` after it: the item is in the basket, but the page has not been drawn again.
4. Prices in pounds, such as 0.4: then 0.1 + 0.2 comes out as 0.30000000000000004. Open the console and try it.
5. `toFixed` used on text: it only works on numbers.

## Going further

Computers store most decimals in binary, which cannot hold 0.1 exactly, just as 1 ÷ 3 cannot be written exactly in decimal. Real shops and banks count in pence for this reason. Objects lead straight to records in the GCSE specifications, and to the JSON that apps use to send data.
""",
    words=[("object", "Values in curly brackets, each with a name: `{ name: \"Apple\", price: 40 }`."),
           ("property", "One named value in an object, such as `price`. Read it with `item.price`."),
           ("push", "Adds a value to the end of an array."),
           ("splice", "Takes values out of an array. `splice(i, 1)` takes 1 value at position `i`.")],
    icon="i-list", result=Browser("", "The Tuck Shop, with its menu", files=TS_FINAL, height=580, scripts=True))

# ------------------------------------------------------ day 10: countdown clock

CC_BODY = """    <h1>Countdown to <span id="event">New Year</span></h1>
    <div id="clock">
      <div class="box"><span id="days">0</span>days</div>
      <div class="box"><span id="hours">0</span>hours</div>
      <div class="box"><span id="minutes">0</span>minutes</div>
      <div class="box"><span id="seconds">0</span>seconds</div>
    </div>"""

CC_HTML1 = page("Countdown Clock", CC_BODY)
CC_HTML6 = change(CC_HTML1, ('      <div class="box"><span id="seconds">0</span>seconds</div>\n    </div>\n',
                             '      <div class="box"><span id="seconds">0</span>seconds</div>\n    </div>\n'
                             '    <div id="setup">\n      <input id="nameBox" type="text" placeholder="What is it?">\n'
                             '      <input id="dateBox" type="date">\n      <button id="set">Count down</button>\n'
                             '    </div>\n    <p id="message"></p>\n'))

CC_CSS1 = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #1b1f3b;
  color: white;
  padding: 20px;
}

#clock {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 12px;
}

.box {
  width: 90px;
  padding: 12px 0;
  border-radius: 12px;
  background: #3b4a9f;
  font-size: 16px;
}

.box span {
  display: block;
  font-size: 40px;
  font-weight: bold;
}"""

CC_CSS6 = CC_CSS1 + """

#setup {
  margin-top: 30px;
}

#setup input, #setup button {
  font-size: 16px;
  padding: 8px;
  margin: 4px;
  border-radius: 6px;
  border: none;
}

#message {
  font-size: 20px;
  font-weight: bold;
}"""

CC_CSS7 = CC_CSS6 + """

.arrived {
  background: #e67700;
}"""

CCJ2 = """const now = new Date();
const target = new Date(now.getFullYear() + 1, 0, 1);
const left = target - now;

document.getElementById("days").textContent = Math.floor(left / 86400000);"""

CCJ3 = """const now = new Date();
const target = new Date(now.getFullYear() + 1, 0, 1);
const left = target - now;

let seconds = Math.floor(left / 1000);
const days = Math.floor(seconds / 86400);
seconds = seconds % 86400;
const hours = Math.floor(seconds / 3600);
seconds = seconds % 3600;
const minutes = Math.floor(seconds / 60);
seconds = seconds % 60;

document.getElementById("days").textContent = days;
document.getElementById("hours").textContent = hours;
document.getElementById("minutes").textContent = minutes;
document.getElementById("seconds").textContent = seconds;"""

CCJ4 = """const target = new Date(new Date().getFullYear() + 1, 0, 1);

function update() {
  const now = new Date();
  const left = target - now;

  let seconds = Math.floor(left / 1000);
  const days = Math.floor(seconds / 86400);
  seconds = seconds % 86400;
  const hours = Math.floor(seconds / 3600);
  seconds = seconds % 3600;
  const minutes = Math.floor(seconds / 60);
  seconds = seconds % 60;

  document.getElementById("days").textContent = days;
  document.getElementById("hours").textContent = hours;
  document.getElementById("minutes").textContent = minutes;
  document.getElementById("seconds").textContent = seconds;
}

update();
setInterval(update, 1000);"""

CCJ5 = change(CCJ4, ('function update() {\n', 'function two(n) {\n  return String(n).padStart(2, "0");\n}\n\n'
                                              'function update() {\n'),
              ('textContent = hours;', 'textContent = two(hours);'),
              ('textContent = minutes;', 'textContent = two(minutes);'),
              ('textContent = seconds;', 'textContent = two(seconds);'))
CCJ6 = change(CCJ5, ('const target = new Date(new Date().getFullYear() + 1, 0, 1);\n',
                     'let target = new Date(new Date().getFullYear() + 1, 0, 1);\n'
                     'const message = document.getElementById("message");\n'))
CCJ6 += """

document.getElementById("set").addEventListener("click", function () {
  const name = document.getElementById("nameBox").value;
  const date = document.getElementById("dateBox").value;
  if (name === "" || date === "") {
    message.textContent = "Type what it is, and pick a date.";
    return;
  }
  const parts = date.split("-");
  const chosen = new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]));
  if (chosen <= new Date()) {
    message.textContent = "Pick a date in the future.";
    return;
  }
  target = chosen;
  document.getElementById("event").textContent = name;
  message.textContent = "";
  update();
});"""
CCJ7 = change(CCJ6, ('  const left = target - now;\n',
                     '  let left = target - now;\n  if (left <= 0) {\n    left = 0;\n'
                     '    message.textContent = "It\'s here!";\n    document.body.className = "arrived";\n'
                     '  } else {\n    document.body.className = "";\n  }\n'))

DAY10 = Project(
    10, "countdown-clock", "Countdown Clock",
    "A clock that counts down the days, hours, minutes and seconds to New Year, or to any day you choose.",
    "50 to 60 minutes",
    ["Work with dates and times using `Date`",
     "Split a number of seconds into days, hours and minutes with `%`",
     "Write numbers with two digits using `padStart`",
     "Read a date from a date picker"],
    [BROWSER, STUDIO, "Day 5, for `setInterval`"],
    [
        Step("Four boxes",
             "In the Web Studio, choose **Day 10: Countdown Clock**. There is a box each for days, hours, "
             "minutes and seconds. `.box span` styles only the `<span>` inside each box, with the big number.",
             files={"index.html": CC_HTML1, "style.css": CC_CSS1, "script.js": ""},
             caption="Four boxes, all at 0 for now.", height=300),
        Step("How many days?",
             "`new Date()` is the date and time right now. `new Date(year, 0, 1)` makes a date: month 0, because "
             "JavaScript counts months from 0, is January. So `target` is the first of January next year.\n\n"
             "Taking one date from another gives the milliseconds between them. A day is 24 × 60 × 60 × 1000 = "
             "86,400,000 milliseconds, so dividing by that and rounding down gives whole days.",
             files={"script.js": CCJ2},
             caption="The number of whole days until New Year.", height=300),
        Step("Hours, minutes and seconds",
             "Turn the milliseconds into whole seconds. A day has 86,400 seconds, so dividing by 86,400 gives "
             "the days. `%` gives the **remainder** after dividing: the seconds left over that do not make a "
             "whole day. Do the same for hours, with 3,600 seconds each, then minutes, with 60.",
             files={"script.js": CCJ3},
             caption="All four boxes are filled in, but they do not move.", height=300,
             tip="`Math.floor(a / b)` and `a % b` are DIV and MOD in exam pseudocode: 7 DIV 2 is 3, and 7 MOD 2 "
                 "is 1."),
        Step("Make it tick",
             "Put the sums inside a function, `update`, which works everything out from the time now. "
             "`setInterval(update, 1000)` runs it every second, and calling `update()` once first fills the "
             "boxes straight away.",
             files={"script.js": CCJ4},
             caption="Now the seconds tick down.", height=300),
        Step("Two digits",
             "Clocks show 09, not 9. `String(n)` turns a number into text, and `padStart(2, \"0\")` adds 0s to "
             "the front until it is 2 characters long. Days can be more than 99, so they stay as they are.",
             files={"script.js": CCJ5},
             caption="Hours, minutes and seconds always have two digits.", height=300),
        Step("Your own event",
             "Count down to anything: a birthday, a holiday, the end of term. `<input type=\"date\">` shows a date "
             "picker. Its value is text such as `\"2027-07-23\"`, and `split(\"-\")` cuts it into three parts: the "
             "year, the month and the day. Take 1 from the month, because months count from 0.\n\n"
             "`target` is now made with `let`, so it can change, and a date in the past is turned away.",
             files={"index.html": CC_HTML6, "style.css": CC_CSS6, "script.js": CCJ6},
             caption="Type a name, pick a date and press Count down.", height=400),
        Step("It's here!",
             "When the time left reaches 0, stop at 0 instead of counting below it, and celebrate: a message, and "
             "the page turns orange.",
             files={"style.css": CC_CSS7, "script.js": CCJ7},
             caption="The finished Countdown Clock.", height=400),
    ],
    ["The days, hours, minutes and seconds go down every second.",
     "Hours, minutes and seconds always show two digits.",
     "An empty name or date shows a message.",
     "A date in the past is turned away.",
     "Choosing a new event changes the heading and the countdown."],
    [Challenge("Weeks too",
               "Add a box for weeks, so the days box only shows the days left over.",
               hint="Divide the days by 7 for the weeks, and use `%` for the days left over, just as the other "
                    "boxes do.",
               files={"index.html": change(CC_HTML6, ('      <div class="box"><span id="days">0</span>days</div>\n',
                                                      '      <div class="box"><span id="weeks">0</span>weeks</div>\n'
                                                      '      <div class="box"><span id="days">0</span>days</div>\n')),
                      "script.js": change(CCJ7, ('  const days = Math.floor(seconds / 86400);\n',
                                                 '  const weeks = Math.floor(seconds / 604800);\n'
                                                 '  seconds = seconds % 604800;\n'
                                                 '  const days = Math.floor(seconds / 86400);\n'),
                                          ('  document.getElementById("days").textContent = days;\n',
                                           '  document.getElementById("weeks").textContent = weeks;\n'
                                           '  document.getElementById("days").textContent = days;\n'))}),
     Challenge("Next birthday",
               "Make a button that counts down to your next birthday, this year or next.",
               hint="Make the date for this year with `new Date(year, month, day)`. If it is not in the future, "
                    "add 1 to the year."),
     Challenge("How old in days",
               "Count up instead: show how many days old you are.",
               hint="Take your birthday from `new Date()`, the other way round, and divide by 86,400,000.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Ask students to guess the number of milliseconds in a day before working it out.
2. 20 minutes: step 3. Work through one example on the board: 100,000 seconds is 1 day, 3 hours, 46 minutes and 40 seconds.
3. 10 minutes: steps 4 and 5.
4. 15 minutes: steps 6 and 7. Each student counts down to something that matters to them.

## Mistakes to look out for

1. Months from 1 instead of 0: `new Date(2027, 7, 23)` is in August, not July. It is the most common date mistake in JavaScript.
2. `/` without `Math.floor`: the boxes show long decimals.
3. `%` used before the division instead of after: each box needs the remainder from the box before it.
4. `const target` left as `const` in step 6: *Assignment to constant variable* when Count down is pressed.
5. `setInterval(update(), 1000)`: with the brackets, `update` runs once and the clock never ticks.

## Going further

Computers store a date as the number of milliseconds since the start of 1970. Every date sum on a website, from delivery times to the time left in an auction, is done the same way as this clock.
""",
    words=[("Date", "JavaScript's way of holding a date and a time. `new Date()` is now."),
           ("millisecond", "A thousandth of a second. A day has 86,400,000 of them."),
           ("remainder", "What is left over after dividing. `%` gives it: `7 % 2` is 1."),
           ("padStart", "Adds characters to the front of text until it is long enough.")],
    icon="i-clock", result=Browser("", "The Countdown Clock, counting down to New Year",
                                   files={"index.html": CC_HTML6, "style.css": CC_CSS7, "script.js": CCJ7},
                                   height=400, scripts=True))

# --------------------------------------------------- day 11: flashcard flipper

FC_BODY = """    <h1>Flashcard Flipper</h1>
    <div id="card">
      <div class="face front" id="front">CPU</div>
      <div class="face back" id="back">The part of a computer that carries out a program's instructions</div>
    </div>
    <div class="controls">
      <button id="flip">Flip</button>
    </div>"""

FC_HTML1 = page("Flashcard Flipper", FC_BODY)
FC_HTML3 = change(FC_HTML1, ('      <button id="flip">Flip</button>\n',
                             '      <button id="flip">Flip</button>\n      <button id="next">Next</button>\n'))
FC_HTML4 = change(FC_HTML3, ('      <button id="flip">Flip</button>\n',
                             '      <button id="prev">Previous</button>\n      <button id="flip">Flip</button>\n'))
FC_HTML5 = change(FC_HTML4, ('    <div class="controls">\n', '    <p id="counter"></p>\n    <div class="controls">\n'))
FC_HTML7 = change(FC_HTML5, ('      <button id="next">Next</button>\n',
                             '      <button id="next">Next</button>\n    </div>\n    <div class="controls">\n'
                             '      <button id="shuffle">Shuffle</button>\n'))
FC_HTML8 = change(FC_HTML7, ('      <button id="shuffle">Shuffle</button>\n',
                             '      <button id="gotIt">Got it</button>\n      <button id="shuffle">Shuffle</button>\n'))

FC_CSS1 = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #f3f0ff;
  padding: 20px;
}

#card {
  position: relative;
  width: 320px;
  max-width: 100%;
  height: 200px;
  margin: 20px auto;
}

.face {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  border-radius: 16px;
  font-size: 22px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
  backface-visibility: hidden;
}

.front {
  background: #ffd43b;
  font-size: 40px;
  font-weight: bold;
}

.back {
  background: #74c0fc;
  transform: rotateY(180deg);
}

button {
  font-size: 18px;
  padding: 10px 20px;
  margin: 4px;
  border: none;
  border-radius: 8px;
  background: #5f3dc4;
  color: white;
  cursor: pointer;
}"""

FC_CSS2 = change(FC_CSS1, ("""  height: 200px;
  margin: 20px auto;
}""", """  height: 200px;
  margin: 20px auto;
  transition: transform 0.6s;
  transform-style: preserve-3d;
  cursor: pointer;
}

#card.flipped {
  transform: rotateY(180deg);
}"""))

FC_CARDS = """const cards = [
  { front: "CPU", back: "The part of a computer that carries out a program's instructions" },
  { front: "RAM", back: "Memory that holds the programs and data in use, wiped when the power goes off" },
  { front: "Algorithm", back: "A set of steps to solve a problem" },
  { front: "Bit", back: "A single binary digit: 0 or 1" },
  { front: "Byte", back: "A group of 8 bits" },
  { front: "Variable", back: "A named place in memory that holds a value, which can change" },
  { front: "Selection", back: "Choosing which steps to run, with if" },
  { front: "Iteration", back: "Repeating steps, with a loop" }
];
"""

FCJ2 = """const card = document.getElementById("card");

function flip() {
  card.classList.toggle("flipped");
}

card.addEventListener("click", flip);
document.getElementById("flip").addEventListener("click", flip);"""

FCJ3 = FC_CARDS + """let index = 0;

const card = document.getElementById("card");
const front = document.getElementById("front");
const back = document.getElementById("back");

function show() {
  card.classList.remove("flipped");
  front.textContent = cards[index].front;
}

function flip() {
  back.textContent = cards[index].back;
  card.classList.toggle("flipped");
}

card.addEventListener("click", flip);
document.getElementById("flip").addEventListener("click", flip);

document.getElementById("next").addEventListener("click", function () {
  index = index + 1;
  show();
});"""

FCJ4 = change(FCJ3, ('  index = index + 1;\n  show();\n});',
                     '  index = (index + 1) % cards.length;\n  show();\n});\n\n'
                     'document.getElementById("prev").addEventListener("click", function () {\n'
                     '  index = (index + cards.length - 1) % cards.length;\n  show();\n});'))
FCJ5 = change(FCJ4, ('const back = document.getElementById("back");\n',
                     'const back = document.getElementById("back");\nconst counter = document.getElementById("counter");\n'),
              ('  front.textContent = cards[index].front;\n}\n',
               '  front.textContent = cards[index].front;\n'
               '  counter.textContent = "Card " + (index + 1) + " of " + cards.length;\n}\n'),
              ('document.getElementById("flip").addEventListener("click", flip);\n',
               'document.getElementById("flip").addEventListener("click", flip);\nshow();\n'))
FCJ6 = FCJ5 + """

document.addEventListener("keydown", function (event) {
  if (event.key === "ArrowRight") {
    index = (index + 1) % cards.length;
    show();
  } else if (event.key === "ArrowLeft") {
    index = (index + cards.length - 1) % cards.length;
    show();
  } else if (event.key === "ArrowUp" || event.key === "ArrowDown") {
    event.preventDefault();
    flip();
  }
});"""
FCJ7 = FCJ6 + """

document.getElementById("shuffle").addEventListener("click", function () {
  for (let i = cards.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    const swap = cards[i];
    cards[i] = cards[j];
    cards[j] = swap;
  }
  index = 0;
  show();
});"""
FCJ8 = change(FCJ7, ('function show() {\n  card.classList.remove("flipped");\n',
                     'function show() {\n  card.classList.remove("flipped");\n  if (cards.length === 0) {\n'
                     '    front.textContent = "Well done!";\n    counter.textContent = "You know them all.";\n'
                     '    return;\n  }\n'),
              ('function flip() {\n', 'function flip() {\n  if (cards.length === 0) {\n    return;\n  }\n'))
FCJ8 += """

document.getElementById("gotIt").addEventListener("click", function () {
  if (cards.length === 0) {
    return;
  }
  cards.splice(index, 1);
  if (index >= cards.length) {
    index = 0;
  }
  show();
});"""

FC_FINAL = {"index.html": FC_HTML8, "style.css": FC_CSS2, "script.js": FCJ8}

DAY11 = Project(
    11, "flashcards", "Flashcard Flipper",
    "Revise with flashcards that flip over when you click them, with a deck of computing words to learn.",
    "50 to 60 minutes",
    ["Turn an element in 3D with a CSS `transform`, and animate it with a `transition`",
     "Switch a class on and off with `classList`",
     "Go round and round an array with `%`",
     "Control a page with the keyboard"],
    [BROWSER, STUDIO, "Day 9, for arrays of objects"],
    [
        Step("A card with two sides",
             "In the Web Studio, choose **Day 11: Flashcard Flipper**. The card has two faces, one exactly on top "
             "of the other, using `position: absolute`. The back face is turned round with "
             "`transform: rotateY(180deg)`, so it faces away, and `backface-visibility: hidden` hides any face "
             "that faces away. So only the front shows.",
             files={"index.html": FC_HTML1, "style.css": FC_CSS1, "script.js": ""},
             caption="The front of a card, with a Flip button.", height=410),
        Step("Flip it",
             "Turn the whole card round to show the back. In the CSS, the card turns by 180 degrees when it has "
             "the class `flipped`, and `transition` makes the turn take 0.6 seconds instead of happening at once. "
             "`classList.toggle(\"flipped\")` adds the class if it is not there, and takes it away if it is.",
             files={"style.css": FC_CSS2, "script.js": FCJ2},
             caption="Click the card, or press Flip, to turn it over.", height=410),
        Step("A deck of cards",
             "The cards are an array of objects, each with a `front` and a `back`, and `index` is the position of "
             "the card on show. `show` turns the card face up and writes its front. `flip` writes the back just "
             "before turning, so the next answer is never on the back of a card waiting to be seen.",
             files={"index.html": FC_HTML3, "script.js": FCJ3},
             caption="Press Next to go through the deck.", height=410,
             watch="Press Next on the last card and nothing more happens: there is no card at position 8, so "
                   "`cards[index]` is `undefined`, and the browser's console shows a *TypeError*. The next step "
                   "fixes it."),
        Step("Round and round",
             "`%` gives the remainder after dividing. `(index + 1) % cards.length` counts 0, 1, 2 and so on to 7, "
             "then back to 0, because 8 divided by 8 leaves nothing over. Previous adds `cards.length` before "
             "taking 1 away, so it never goes below 0: from card 0 it goes round to card 7.",
             files={"index.html": FC_HTML4, "script.js": FCJ4},
             caption="Next and Previous go round and round the deck.", height=410),
        Step("Which card?",
             "Show where you are in the deck. Positions count from 0, so add 1 for people: position 0 is card 1. "
             "`show()` now also runs once when the page opens, to fill in the counter.",
             files={"index.html": FC_HTML5, "script.js": FCJ5},
             caption="Card 1 of 8.", height=445),
        Step("Use the keys",
             "A `keydown` event on the whole `document` hears every key pressed on the page. `event.key` says "
             "which one: the left and right arrows move through the deck, and the up and down arrows flip the "
             "card. `preventDefault()` stops those two keys scrolling the page as well.",
             files={"script.js": FCJ6},
             caption="Click the page, then use the arrow keys.", height=445),
        Step("Shuffle",
             "Learning cards in the same order is too easy. To shuffle, go through the deck from the last card "
             "down, and swap each card with a random card at or before it. Swapping needs a spare variable, "
             "`swap`, to hold one card while the other moves.",
             files={"index.html": FC_HTML7, "script.js": FCJ7},
             caption="Shuffle mixes the deck, and starts from the new first card.", height=495),
        Step("Got it!",
             "When you know a card, take it out of the deck with `splice`, so only the cards you still need to "
             "learn are left. If the last card goes, `index` starts again from 0, and an empty deck says well "
             "done.",
             files={"index.html": FC_HTML8, "script.js": FCJ8},
             caption="The finished Flashcard Flipper. Press Got it for each card you know.", height=495),
    ],
    ["Clicking the card, or Flip, turns it over to show the answer.",
     "Next and Previous go round the deck in both directions.",
     "The counter shows which card you are on.",
     "The arrow keys move and flip.",
     "Got it removes a card, and an empty deck says well done."],
    [Challenge("Not yet",
               "Add a Not yet button that moves the card on show to the end of the deck, so it comes round "
               "again last.",
               hint="`cards.splice(index, 1)` gives back an array of the card it took out. `push` its first item, "
                    "`[0]`, back onto the end of `cards`, then `show()`.",
               files={"index.html": change(FC_HTML8, ('      <button id="gotIt">Got it</button>\n',
                                                      '      <button id="gotIt">Got it</button>\n'
                                                      '      <button id="notYet">Not yet</button>\n')),
                      "script.js": FCJ8 + """

document.getElementById("notYet").addEventListener("click", function () {
  if (cards.length === 0) {
    return;
  }
  const taken = cards.splice(index, 1);
  cards.push(taken[0]);
  if (index >= cards.length) {
    index = 0;
  }
  show();
});"""}),
     Challenge("Your own deck",
               "Make a deck for another subject: French words, times tables or capital cities.",
               hint="Only the `cards` array changes. Keep each card's `front` short, so it fits on the card in big "
                    "letters."),
     Challenge("Type the answer",
               "Add a box to type the answer into before flipping, and say whether it was right.",
               hint="Compare the box's `value` with `cards[index].front` after `.toLowerCase()` on both, so "
                    "capital letters do not matter. Show the front words on the back of the card, and type the "
                    "word.")],
    """
## Timing

1. 10 minutes: steps 1 and 2. Hold up a real card and turn it: the back face is there all along, facing away.
2. 15 minutes: steps 3 and 4. `%` for wrapping round is worth working through on the board: 7 + 1 is 8, and 8 % 8 is 0.
3. 15 minutes: steps 5 and 6.
4. 15 minutes: steps 7 and 8, then students test each other with their decks.

## Mistakes to look out for

1. `backface-visibility: hidden` missing: the back shows through, back to front, when the card turns.
2. `transform-style: preserve-3d` missing on the card: the faces flatten, and the back never shows.
3. `classList.toggle("flipped")` with a dot, `".flipped"`: class names in `classList` have no dot.
4. The keys do nothing in the preview: click inside the page first, so it hears the keyboard.
5. In the shuffle, swapping without the spare variable: `cards[i] = cards[j]` first loses the card that was at `i`.

## Going further

Flashcards that bring back the cards you do not know yet are how many revision apps work. The deck of computing words also makes a revision tool for the classroom: ask students to write cards for the topic they are studying in lessons.
""",
    words=[("transform", "A CSS property that moves, turns or resizes an element."),
           ("transition", "A CSS property that makes a change happen smoothly over time."),
           ("classList", "The classes an element has. `toggle` adds a class, or takes it away if it is there."),
           ("modulo", "`%`, the remainder after dividing. `8 % 8` is 0.")],
    icon="i-layers", result=Browser("", "The Flashcard Flipper, showing its first card", files=FC_FINAL, height=495,
                                    scripts=True))

MORE = [DAY7, DAY8, DAY9, DAY10, DAY11]
