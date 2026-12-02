"""Coding Club, web track: six projects in HTML, CSS and JavaScript, built in
the site's Web Studio (or in Notepad and a browser)."""
from . import Step, Challenge, Project, Track, Studio, Html, draw, web_adv

# ---------------------------------------------------------------- setting up

HELLO = {"index.html": """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>My page</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <h1>Hello!</h1>
    <script src="script.js"></script>
  </body>
</html>""", "style.css": """body {
  font-family: Arial, sans-serif;
}""", "script.js": ""}

HELLO_PAGE = draw.mini_page(draw.mini_heading("Hello!"))

SETUP = [
    Step("Open the Web Studio",
         "Open the [Web Studio](/coding-club/web-studio/) in a new tab. It is part of this site, free, with "
         "nothing to install and no account. Pick a project from the **Project** list at the top: each day's "
         "project starts you off with its first step already typed in.",
         pic=Studio("Choose a project from the Project list.", "The Web Studio, with the Project list ringed",
                    files=HELLO, hi="project", preview=HELLO_PAGE, project_name="A blank page")),
    Step("Three files, three jobs",
         "A web page is made of three kinds of code, each in its own file, and each has a tab in the Studio.\n\n"
         "1. **index.html** holds the content: the headings, words, pictures and buttons, written in HTML.\n"
         "2. **style.css** holds the style: colours, fonts, sizes and layout, written in CSS.\n"
         "3. **script.js** holds the behaviour: what happens when you click, written in JavaScript.",
         pic=Studio("A tab for each file. The page on the right updates as you type.",
                    "The Web Studio with its three tabs ringed", files=HELLO,
                    hi="tab-index.html,tab-style.css,tab-script.js", preview=HELLO_PAGE, project_name="A blank page")),
    Step("Watch it change as you type",
         "Type in the code on the left, and the preview on the right changes as you type. Your work is saved in "
         "the browser on this computer, so it is still there next time. If you would rather run it by hand, untick "
         "**Run as I type** and press **Run**.",
         pic=Studio("The preview shows your page. Run updates it by hand.", "The Web Studio with the preview ringed",
                    files=HELLO, hi="preview", preview=HELLO_PAGE, project_name="A blank page")),
    Step("Keep a copy",
         "**Download** saves your page as one .html file that opens in any browser, so you can keep it, email it "
         "or put it on a memory stick. **Copy a link** makes a link with your whole page inside it: open the link on "
         "another computer to carry on there.",
         pic=Studio("Download saves your page as a file you can keep.", "The Web Studio with Download ringed",
                    files=HELLO, hi="download", preview=HELLO_PAGE, project_name="A blank page")),
    Step("No Studio? Use Notepad",
         "Every project also works with files on a computer. Make a folder, then use Notepad (or any text editor) "
         "to save three files in it: `index.html`, `style.css` and `script.js`. Double click `index.html` to open "
         "it in a browser, and press **F5** to reload it after each change.",
         watch="Notepad can add .txt to the end of a file's name. In the Save box, set **Save as type** to **All "
               "files** before you save."),
]

# -------------------------------------------------- day 1: all about me

ME1 = """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>All about me</title>
  </head>
  <body>
    <h1>Hello!</h1>
  </body>
</html>"""

ME2 = """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>All about me</title>
  </head>
  <body>
    <h1>Hi, I am Sam!</h1>
    <p>I am in Year 7 and I love coding, football and loud music.</p>
  </body>
</html>"""

ME3 = """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>All about me</title>
  </head>
  <body>
    <h1>Hi, I am Sam!</h1>
    <p>I am in Year 7 and I love coding, football and loud music.</p>

    <h2>My favourite things</h2>
    <ul>
      <li>Food: pizza</li>
      <li>Animal: otter</li>
      <li>Colour: green</li>
    </ul>
  </body>
</html>"""

ME4 = """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>All about me</title>
  </head>
  <body>
    <h1>Hi, I am Sam!</h1>
    <p>I am in Year 7 and I love <strong>coding</strong>, football and <em>very</em> loud music.</p>

    <h2>My favourite things</h2>
    <ul>
      <li>Food: pizza</li>
      <li>Animal: otter</li>
      <li>Colour: green</li>
    </ul>
  </body>
</html>"""

ME5 = """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>All about me</title>
  </head>
  <body>
    <h1>Hi, I am Sam!</h1>
    <p>I am in Year 7 and I love <strong>coding</strong>, football and <em>very</em> loud music.</p>

    <h2>My favourite things</h2>
    <ul>
      <li>Food: pizza</li>
      <li>Animal: otter</li>
      <li>Colour: green</li>
    </ul>

    <h2>Three facts about me</h2>
    <ol>
      <li>I have two cats.</li>
      <li>I can juggle three balls.</li>
      <li>I once ate ten pancakes.</li>
    </ol>
  </body>
</html>"""

ME6 = """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>All about me</title>
  </head>
  <body>
    <h1>Hi, I am Sam!</h1>
    <p>I am in Year 7 and I love <strong>coding</strong>, football and <em>very</em> loud music.</p>

    <h2>My favourite things</h2>
    <ul>
      <li>Food: pizza</li>
      <li>Animal: otter</li>
      <li>Colour: green</li>
    </ul>

    <h2>Three facts about me</h2>
    <ol>
      <li>I have two cats.</li>
      <li>I can juggle three balls.</li>
      <li>I once ate ten pancakes.</li>
    </ol>

    <h2>A website I like</h2>
    <p>I learn new things at <a href="https://www.bbc.co.uk/bitesize">BBC Bitesize</a>.</p>
  </body>
</html>"""

ME7 = ME6.replace("""    <h1>Hi, I am Sam!</h1>""", """    <h1>Hi, I am Sam! &#128075;</h1>""").replace(
    """    <h2>A website I like</h2>""", """    <hr>

    <h2>A website I like</h2>""")

DAY1 = Project(
    1, "all-about-me", "All About Me",
    "Write your first web page in HTML: headings, a paragraph, lists, a link and an emoji, all about you.",
    "45 to 60 minutes",
    ["Write HTML tags, which open and close", "Make headings, paragraphs and lists",
     "Make words bold and italic", "Link to another website"],
    ["A computer with a web browser", "The [Web Studio](/coding-club/web-studio/), or Notepad"],
    "Every website you have ever visited is made of HTML, the language that tells a browser what is on a page. "
    "Today you will write a page about the most interesting person you know: you.",
    [
        Step("Open your project",
             "Open the [Web Studio](/coding-club/web-studio/) in a new tab and choose **Day 1: All About Me** from "
             "the **Project** list. It starts with this page.\n\n"
             "HTML is made of **tags** in angle brackets. Most come in pairs: `<h1>` starts a big heading and "
             "`</h1>` ends it. Everything you see goes between `<body>` and `</body>`. The part between `<head>` and "
             "`</head>` is information about the page, such as its `<title>`, which shows on the browser's tab.",
             files={"index.html": ME1},
             caption="The page so far: one heading."),
        Step("Say who you are",
             "Change the heading to say your name. Then add a paragraph, `<p>`, about you.",
             files={"index.html": ME2},
             caption="Your name in a heading, and a paragraph about you."),
        Step("A list of favourites",
             "`<h2>` is a smaller heading. `<ul>` makes an unordered list, one with bullet points, and each item "
             "goes in its own `<li>`, a list item.",
             files={"index.html": ME3},
             caption="A heading, then three favourite things with bullet points."),
        Step("Bold and italic",
             "Wrap a word in `<strong>` to make it bold, or in `<em>` (for emphasis) to make it italic.",
             files={"index.html": ME4},
             caption="Coding is now bold, and very is in italics."),
        Step("A numbered list",
             "`<ol>` is an ordered list: the browser numbers the items for you. Add three facts about yourself.",
             files={"index.html": ME5},
             caption="Three facts, numbered 1, 2 and 3."),
        Step("Link to a website",
             "`<a>` makes a link. Its `href` says where the link goes, and the words between the tags are what "
             "you click. `href` is an **attribute**: extra information written inside the opening tag.",
             files={"index.html": ME6},
             caption="BBC Bitesize is a link."),
        Step("Finishing touches",
             "Add a waving hand after your name: `&#128075;` is the code for the emoji. Then add `<hr>`, a line "
             "across the page, before the last section. `<hr>` is one of the few tags with no closing tag. Then "
             "click **Download** to keep your page.",
             files={"index.html": ME7},
             caption="Your finished page, all about you."),
    ],
    ["The tab in the browser says All about me.", "Your name is in the big heading.",
     "There is a list with bullets and a numbered list.", "One word is bold and one is in italics.",
     "The link is underlined and goes to the website when clicked."],
    [Challenge("More emoji",
               "Put an emoji next to each of your favourite things.",
               hint="Some codes: `&#127829;` pizza, `&#129446;` otter, `&#9917;` football, `&#127918;` games. "
                    "Or copy and paste an emoji straight into the code."),
     Challenge("A table",
               "Add a timetable of your week as a table.",
               hint="A table is `<table>`, each row is a `<tr>`, and each cell is a `<td>`. Use `<th>` for the "
                    "cells in the heading row.",
               files={"index.html": ME7.replace("""  </body>""", """    <h2>My week</h2>
    <table>
      <tr><th>Day</th><th>After school</th></tr>
      <tr><td>Monday</td><td>Coding Club</td></tr>
      <tr><td>Wednesday</td><td>Football</td></tr>
      <tr><td>Friday</td><td>Film night</td></tr>
    </table>
  </body>""")}),
     Challenge("A picture",
               "Add a picture with the `<img>` tag.",
               hint="`<img src=\"picture.png\" alt=\"What the picture shows\">` shows a picture. `src` is where the "
                    "picture is, and `alt` describes it for anyone who cannot see it. With Notepad, put the picture "
                    "file in the same folder as the page.")],
    """
## Timing

1. 10 minutes: open the Studio and look at the first page together. Point out the opening and closing tags.
2. 30 minutes: steps 2 to 7.
3. 10 minutes: the tests, then students swap computers and read each other's pages.

## Mistakes to look out for

1. A missing closing tag, such as `</h1>`: everything after it becomes part of the heading.
2. Tags closed in the wrong order, such as `<strong><em>hi</strong></em>`. Inner tags close first.
3. A missing `"` in `href="..."`: the link swallows the rest of the line.
4. Personal details: remind students not to put their full name, school or address on a page they might share.

## Going further

Right click any web page and choose **View page source** to see its HTML. Students are often amazed that a big site is made of the same tags they have just used.
""",
    words=[("HTML", "HyperText Markup Language: the code for what is on a web page."),
           ("tag", "A word in angle brackets, such as `<p>`. Most have a closing tag, such as `</p>`."),
           ("element", "An opening tag, its content and its closing tag, together."),
           ("attribute", "Extra information inside an opening tag, such as `href` in a link.")],
    icon="i-web")

# -------------------------------------------------- day 2: style studio

ME_LINKED = ME7.replace("""    <title>All about me</title>
  </head>""", """    <title>All about me</title>
    <link rel="stylesheet" href="style.css">
  </head>""")

ME_CLASS = ME_LINKED.replace(
    """    <p>I am in Year 7 and I love <strong>coding</strong>, football and <em>very</em> loud music.</p>""",
    """    <p class="intro">I am in Year 7 and I love <strong>coding</strong>, football and <em>very</em> loud music.</p>""")

CSS1 = """body {
  font-family: Arial, sans-serif;
}"""

CSS2 = """body {
  font-family: Arial, sans-serif;
  background: #fff8e7;
  color: #333333;
}

h1 {
  color: #b4461e;
}

h2 {
  color: #2f7d32;
}"""

CSS3 = """body {
  font-family: Arial, sans-serif;
  background: #fff8e7;
  color: #333333;
}

h1 {
  color: #b4461e;
  font-size: 48px;
  text-align: center;
}

h2 {
  color: #2f7d32;
}"""

CSS4 = CSS3 + """

ul, ol {
  background: white;
  border: 3px solid #f4a259;
  border-radius: 12px;
  padding: 16px 40px;
}"""

CSS5 = CSS4 + """

.intro {
  font-size: 20px;
  background: #ffe0b2;
  padding: 12px;
  border-radius: 8px;
}"""

CSS6 = CSS5 + """

a {
  color: #b4461e;
  font-weight: bold;
}

a:hover {
  background: yellow;
}"""

CSS7 = CSS6.replace("""body {
  font-family: Arial, sans-serif;
  background: #fff8e7;
  color: #333333;
}""", """body {
  font-family: Arial, sans-serif;
  background: #fff8e7;
  color: #333333;
  max-width: 700px;
  margin: 0 auto;
  padding: 20px;
}""")

DAY2 = Project(
    2, "style-studio", "Style Studio",
    "Give yesterday's page colours, fonts and boxes with CSS, and see how one file changes the whole look.",
    "45 to 60 minutes",
    ["Link a stylesheet to a page", "Choose colours and fonts with CSS rules",
     "Draw boxes with borders, padding and rounded corners", "Style one element with a class"],
    ["A computer with a web browser", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Day 1's page, or the one the Studio starts you with"],
    "Yesterday's page was all black text on white. Today you will style it with CSS, the language of colour and "
    "layout. The HTML hardly changes: one new line links it to a stylesheet, and the stylesheet does the rest.",
    [
        Step("Link a stylesheet",
             "In the Web Studio, choose **Day 2: Style Studio**. It starts with the All About Me page and one new "
             "line in its `<head>`: a `<link>` to `style.css`.\n\n"
             "Click the **style.css** tab. A CSS **rule** names what to style, then lists **properties** and "
             "**values** between curly brackets. This rule changes the font of the whole `body`.",
             files={"index.html": ME_LINKED, "style.css": CSS1},
             caption="The same page in a cleaner font."),
        Step("Add some colour",
             "Give the page a cream background and dark grey writing, then colour the headings. Colours can be "
             "names such as `green`, or codes such as `#b4461e`: a # and six digits for how much red, green and "
             "blue to mix.",
             files={"style.css": CSS2},
             caption="A cream page with coloured headings.",
             watch="Every property ends with a semicolon, and every rule ends with `}`. One missing `}` can stop "
                   "all the rules after it from working."),
        Step("A big centred heading",
             "Make the main heading bigger and put it in the middle of the page.",
             files={"style.css": CSS3},
             caption="The heading is big and centred.",
             tip="CSS uses the American spelling: `color` and `center`."),
        Step("Boxes round the lists",
             "One rule can style several things: `ul, ol` means both kinds of list. A `border` draws a line round "
             "each, `border-radius` rounds its corners, and `padding` adds space inside it.",
             files={"style.css": CSS4},
             caption="Each list sits in a white box with an orange border."),
        Step("A class for the introduction",
             "To style just one paragraph, give it a **class** in the HTML: `class=\"intro\"`. In CSS, a class name "
             "starts with a dot.",
             files={"index.html": ME_CLASS, "style.css": CSS5},
             caption="The introduction stands out in a box of its own."),
        Step("A link that lights up",
             "Style the link, then add a rule for `a:hover`, which only applies while the mouse is over the link. "
             "Point at the link in the preview to try it.",
             files={"style.css": CSS6},
             caption="Point at the link: it turns yellow."),
        Step("Keep it readable",
             "Lines of text that stretch across a wide screen are hard to read. `max-width` stops the page growing "
             "wider than 700 pixels, and `margin: 0 auto` puts it in the middle.",
             files={"style.css": CSS7},
             caption="The finished page, styled.", height=460),
    ],
    ["The page has a background colour and a new font.", "The headings are coloured, and the main one is centred.",
     "Both lists are in white boxes with rounded corners.", "The introduction has its own style.",
     "The link changes colour when you point at it."],
    [Challenge("Your colours",
               "Change every colour to make the page match your favourite team, game or season.",
               hint="Search for a colour picker, or try names such as `tomato`, `teal`, `gold` and `orchid`."),
     Challenge("A fancy font",
               "Use a different font for the headings than for the rest of the page.",
               hint="Add `font-family` to the `h1, h2` rule. Fonts most computers have include `Georgia`, "
                    "`Verdana`, `\"Comic Sans MS\"` and `\"Courier New\"`."),
     Challenge("Dark mode",
               "Make a dark version of the page: dark background, light text.",
               hint="Change the `body` background to a dark colour such as `#1e1e2e` and its `color` to "
                    "`#f0f0f0`. Then check every other colour still shows up.")],
    """
## Timing

1. 10 minutes: step 1. Explain the shape of a rule on the board: selector, braces, property, colon, value, semicolon.
2. 30 minutes: steps 2 to 6.
3. 10 minutes: step 7, the tests, and a gallery walk to see each other's colours.

## Mistakes to look out for

1. `colour` and `centre`: CSS ignores properties and values it does not recognise, so nothing happens and there is no error.
2. A missing `;` or `}`: the rule, and sometimes the rules after it, stop working.
3. `.intro` in the CSS but `class="Intro"` in the HTML: class names must match exactly.
4. The stylesheet not linked: in Notepad, check that `style.css` is in the same folder as `index.html`.

## Going further

The page's content and its look are now separate. Show how changing one file restyles every page that links to it: that is how a whole website stays consistent.
""",
    words=[("CSS", "Cascading Style Sheets: the code for how a page looks."),
           ("rule", "A selector and the properties it sets, such as `h1 { color: red; }`."),
           ("property", "What to change, such as `color` or `font-size`."),
           ("class", "A name you give elements so CSS can style them, such as `class=\"intro\"`.")],
    icon="i-palette")

# ---------------------------------------------------- day 3: fan site

CARDS = [("&#129418;", "Fox", "A fox's bushy tail is called a brush, and it wraps it round itself to keep warm."),
         ("&#128025;", "Octopus", "An octopus has three hearts and blue blood."),
         ("&#129446;", "Sea otter", "Sea otters sometimes hold hands while they sleep, so they do not drift apart."),
         ("&#128039;", "Emperor penguin", "Emperor penguins can dive more than 500 metres deep."),
         ("&#129417;", "Owl", "An owl cannot move its eyes, so it turns its whole head instead.")]


def _cards(n, emoji=True):
    out = []
    for e, name, fact in CARDS[:n]:
        out.append("""        <div class="card">
%s          <h3>%s</h3>
          <p>%s</p>
        </div>""" % ('          <div class="emoji">%s</div>\n' % e if emoji else "", name, fact))
    return "\n".join(out)


def _fan(cards, nav=True, facts=True):
    return """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>My Top 5 Animals</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <header>
      <h1>My Top 5 Animals</h1>
      <p>The five best animals on the planet, in my opinion.</p>
%s    </header>
    <main>
      <h2 id="top5">The top 5</h2>
      <div class="cards">
%s
      </div>
%s    </main>
    <footer>Made by Sam for Coding Club</footer>
  </body>
</html>""" % ("""      <nav>
        <a href="#top5">Top 5</a>
        <a href="#vote">Vote</a>
      </nav>
""" if nav else "", cards, """      <h2 id="vote">Which is your favourite?</h2>
      <p>Tell me at Coding Club, and I might change my list!</p>
""" if facts else "")


F_CSS1 = """body {
  font-family: Arial, sans-serif;
  margin: 0;
  background: #f4f7fb;
}"""

F_CSS2 = F_CSS1 + """

header {
  background: #1e5fa8;
  color: white;
  text-align: center;
  padding: 24px;
}

nav a {
  color: white;
  margin: 0 12px;
  font-weight: bold;
}"""

F_CSS3 = F_CSS2 + """

main {
  padding: 20px;
}

.cards {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
}

.card {
  width: 170px;
}"""

F_CSS4 = F_CSS3.replace(""".card {
  width: 170px;
}""", """.card {
  width: 170px;
  background: white;
  border-radius: 14px;
  padding: 14px;
  text-align: center;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.emoji {
  font-size: 64px;
}""")

F_CSS5 = F_CSS4 + """

.card:hover {
  transform: translateY(-6px);
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);
}"""

F_CSS6 = F_CSS5.replace(""".card {
  width: 170px;""", """.card {
  width: 170px;
  transition: transform 0.2s;""") + """

footer {
  text-align: center;
  padding: 16px;
  color: #555555;
}"""

DAY3 = Project(
    3, "top-5-fan-site", "Top 5 Fan Site",
    "Build a fan page for your five favourite animals, with a header, a menu and cards laid out side by side.",
    "50 to 60 minutes",
    ["Plan a page with `<header>`, `<main>` and `<footer>`", "Make links that jump to a part of the page",
     "Lay out cards side by side with flexbox", "Add shadows and a hover effect"],
    ["A computer with a web browser", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Days 1 and 2, for HTML and CSS"],
    "Real websites have a header, a menu, content laid out in a grid and a footer. Today you will build one: a fan "
    "site for your top five animals, each on its own card, side by side.",
    [
        Step("Plan the page",
             "In the Web Studio, choose **Day 3: Top 5 Fan Site**. The page has three parts: a `<header>` at the "
             "top, the `<main>` content, and a `<footer>` at the bottom. The cards will go in the empty `<div>` "
             "called `cards`.",
             files={"index.html": _fan("", nav=False, facts=False), "style.css": F_CSS1},
             caption="A heading, a line about the page and a footer.", height=320),
        Step("Five cards",
             "Each animal gets a `<div class=\"card\">`: a box holding an emoji, a name and a fact. Fill in all "
             "five. They stack one under another for now.",
             files={"index.html": _fan(_cards(5), nav=False, facts=False)},
             caption="Five animals, one under another.", height=460),
        Step("A header and a menu",
             "Colour the header, and add a `<nav>` menu with two links. `href=\"#top5\"` jumps to the element "
             "with `id=\"top5\"`. Add a section at the bottom for the second link to jump to.",
             files={"index.html": _fan(_cards(5)), "style.css": F_CSS2},
             caption="A blue header with a menu.", height=460),
        Step("Side by side",
             "**Flexbox** lays things out in a row. `display: flex` on the `cards` box puts the cards side by side, "
             "`flex-wrap: wrap` lets them move onto the next line when there is no room, and `gap` spaces them "
             "out.",
             files={"style.css": F_CSS3},
             caption="The cards sit side by side and wrap onto a new line.", height=460),
        Step("Make them look like cards",
             "A white background, rounded corners and a soft shadow make each box look like a card. Make the "
             "emoji big. `rgba(0, 0, 0, 0.15)` is black at 15% strength, a light shadow.",
             files={"style.css": F_CSS4},
             caption="Proper cards, with shadows.", height=480),
        Step("Lift on hover",
             "`transform: translateY(-6px)` moves a card up 6 pixels, but only while the mouse is over it. "
             "`transition` makes the move smooth instead of a jump. Finish with a footer style.",
             files={"style.css": F_CSS6},
             caption="Point at a card: it lifts up. Try the menu links too.", height=480),
    ],
    ["The header is coloured, with a menu of two links.", "Five cards sit side by side and wrap on a narrow screen.",
     "Each card has an emoji, a name and a fact.", "A card lifts when you point at it.",
     "The menu links jump to their sections."],
    [Challenge("Your own top 5",
               "Change the page to your own top five: films, games, foods or footballers.",
               hint="Change the text in each card, and pick new emoji. Keep the `class` names the same so the "
                    "styles still work."),
     Challenge("Number them",
               "Put a coloured number badge, 1 to 5, in the corner of each card.",
               hint="Add `<span class=\"rank\">1</span>` to each card. Give `.card` `position: relative`, and "
                    "`.rank` `position: absolute; top: 8px; left: 8px;` with a background and a `border-radius`."),
     Challenge("A favourite",
               "Make your number 1 card stand out from the rest.",
               hint="Give it a second class, `class=\"card top\"`, then style `.top` with a gold border.")],
    """
## Timing

1. 10 minutes: step 1. Sketch the page's boxes on the board: header, main, cards, footer.
2. 25 minutes: steps 2 to 4. Flexbox is the big idea: try changing the width of the preview to watch the cards wrap.
3. 15 minutes: steps 5 and 6, the tests, then students make it their own.

## Mistakes to look out for

1. A card's `</div>` missing: the cards nest inside each other and the layout goes strange.
2. `display: flex` on `.card` instead of `.cards`: it is the box holding the cards that lays them out.
3. `href="top5"` without the #: the link looks for a page called top5 instead of jumping down.
4. Facts copied from the internet without checking: a good moment to talk about reliable sources.

## Going further

Narrow the window and watch the cards move onto new lines: this is responsive design, the same page working on a phone and a computer.
""",
    words=[("layout", "How the parts of a page are arranged."),
           ("flexbox", "A CSS layout that puts things in a row and wraps them onto new lines."),
           ("id", "A unique name for one element, such as `id=\"top5\"`, which a link can jump to."),
           ("hover", "Pointing at something with the mouse. `:hover` styles only apply then.")],
    icon="i-grid")

# ---------------------------------------------------- day 4: magic button

MB_HTML1 = """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Magic Compliment Machine</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <h1>Magic Compliment Machine</h1>
    <button id="magic">Press me!</button>
    <p id="message">Press the button for a compliment.</p>
    <script src="script.js"></script>
  </body>
</html>"""

MB_HTML2 = MB_HTML1.replace("""    <p id="message">Press the button for a compliment.</p>""",
                            """    <p id="message">Press the button for a compliment.</p>
    <p id="counter">Compliments given: 0</p>""")

MB_CSS1 = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  padding: 30px;
}"""

MB_CSS2 = MB_CSS1 + """

#magic {
  font-size: 24px;
  padding: 20px 40px;
  border: none;
  border-radius: 50px;
  background: #8e44ad;
  color: white;
  cursor: pointer;
}

#magic:hover {
  background: #a95fd0;
}

#message {
  font-size: 28px;
  font-weight: bold;
}"""

JS1 = """const button = document.getElementById("magic");
const message = document.getElementById("message");

button.addEventListener("click", function () {
  message.textContent = "You are awesome!";
});"""

JS2 = """const button = document.getElementById("magic");
const message = document.getElementById("message");

const compliments = [
  "You are awesome!",
  "Your code is amazing!",
  "You make the world brighter.",
  "You are a great friend.",
  "You could build anything!",
  "Your ideas are brilliant."
];

button.addEventListener("click", function () {
  const i = Math.floor(Math.random() * compliments.length);
  message.textContent = compliments[i];
});"""

JS3 = """const button = document.getElementById("magic");
const message = document.getElementById("message");

const compliments = [
  "You are awesome!",
  "Your code is amazing!",
  "You make the world brighter.",
  "You are a great friend.",
  "You could build anything!",
  "Your ideas are brilliant."
];
const colours = ["#ffd6e0", "#d6f5ff", "#e2ffd6", "#fff3c4", "#e9dcff"];

button.addEventListener("click", function () {
  const i = Math.floor(Math.random() * compliments.length);
  message.textContent = compliments[i];
  const c = Math.floor(Math.random() * colours.length);
  document.body.style.background = colours[c];
});"""

JS4 = """const button = document.getElementById("magic");
const message = document.getElementById("message");
const counter = document.getElementById("counter");

const compliments = [
  "You are awesome!",
  "Your code is amazing!",
  "You make the world brighter.",
  "You are a great friend.",
  "You could build anything!",
  "Your ideas are brilliant."
];
const colours = ["#ffd6e0", "#d6f5ff", "#e2ffd6", "#fff3c4", "#e9dcff"];
let clicks = 0;

button.addEventListener("click", function () {
  const i = Math.floor(Math.random() * compliments.length);
  message.textContent = compliments[i];
  const c = Math.floor(Math.random() * colours.length);
  document.body.style.background = colours[c];
  clicks = clicks + 1;
  counter.textContent = "Compliments given: " + clicks;
});"""

DAY4 = Project(
    4, "magic-button", "Magic Button",
    "Write your first JavaScript: a button that gives a random compliment and changes the colour of the page.",
    "45 to 60 minutes",
    ["Find an element on the page with `getElementById`", "Run code when a button is clicked",
     "Pick at random from an array", "Change words and colours with code"],
    ["A computer with a web browser", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Days 1 and 2, for HTML and CSS"],
    "HTML says what is on a page and CSS how it looks. JavaScript makes it do things. Today you will build a "
    "Magic Compliment Machine: press the button and it says something nice about you, in a new colour every "
    "time.",
    [
        Step("A button on the page",
             "In the Web Studio, choose **Day 4: Magic Button**. The page has a button and a paragraph, each with "
             "an `id`, a unique name the code can find it by. The `<script>` line at the end of the body runs "
             "`script.js`, which is empty for now.",
             files={"index.html": MB_HTML1, "style.css": MB_CSS1, "script.js": ""},
             caption="A button that does nothing yet.", height=260),
        Step("Make it do something",
             "Click the **script.js** tab. `document.getElementById(\"magic\")` finds the element whose id is "
             "`magic`, and `const` keeps it in a variable called `button`. `addEventListener(\"click\", ...)` runs "
             "the function whenever the button is clicked, and the function changes the paragraph's text.",
             files={"script.js": JS1},
             caption="Press the button in the page above: a compliment appears.", height=260,
             watch="Capital letters matter in JavaScript: `getElementById`, with a capital E, B and I."),
        Step("A random compliment",
             "An **array** is JavaScript's list: values in square brackets, separated by commas. "
             "`Math.random()` gives a random number from 0 up to 1, so multiplying by the length of the array and "
             "rounding down with `Math.floor` picks a random position: 0, 1, 2, 3, 4 or 5.",
             files={"script.js": JS2},
             caption="Every press picks one of six compliments.", height=260),
        Step("A splash of colour",
             "Pick a random colour from a second array, and set the page's background to it with "
             "`document.body.style.background`.",
             files={"script.js": JS3},
             caption="Each press changes the background colour too.", height=260),
        Step("Count the compliments",
             "Add a paragraph to count with. `let` makes a variable that can change, unlike `const`, and every "
             "click adds one to it.",
             files={"index.html": MB_HTML2, "script.js": JS4},
             caption="A running total under the compliment.", height=280),
        Step("A magic looking button",
             "Finally, style it. `#magic` in CSS styles the element with the id `magic`. `border-radius: 50px` "
             "makes the button pill shaped, and `cursor: pointer` shows a hand when you point at it.",
             files={"style.css": MB_CSS2},
             caption="The finished Magic Compliment Machine. Press it!", height=300),
    ],
    ["Pressing the button shows a compliment.", "The compliment and the background colour change at random.",
     "The counter goes up by one with every press.", "The button is big, round and purple, and changes when you point at it."],
    [Challenge("More compliments",
               "Add five more compliments of your own to the array.",
               hint="Each one is in quotes, with a comma after it, except the last."),
     Challenge("Never the same twice",
               "Make sure the same compliment never comes up twice in a row.",
               hint="Keep the last number in a variable. Pick again in a `while` loop as long as the new number is "
                    "the same as the last one."),
     Challenge("Compliment for a name",
               "Add a box to type a name into, and put the name in front of the compliment.",
               hint="Add `<input id=\"name\">` to the page. In the click function, "
                    "`document.getElementById(\"name\").value` is what was typed. Join it on with `+`.")],
    """
## Timing

1. 10 minutes: step 1. Look at the `id` attributes, and point out the `<script>` at the end of the body.
2. 25 minutes: steps 2 to 4. Step 2 is the big idea: an event listener waits for a click, then runs a function.
3. 15 minutes: steps 5 and 6, and the tests.

## Mistakes to look out for

1. `getElementByID` or `getelementbyid`: JavaScript is case sensitive, so nothing works. Open the browser's console (F12) to see the error.
2. The `id` in the HTML and the one in the JavaScript do not match: `getElementById` gives `null`, and the next line fails.
3. A missing bracket or brace at the end: `});` closes the function, then the call to `addEventListener`.
4. Curly quotes pasted from a document instead of straight quotes.

## Going further

Compare the click event with tkinter's `command=` in the Python track: two languages, the same idea of event driven programming.
""",
    words=[("JavaScript", "The language that makes web pages do things."),
           ("event", "Something that happens, such as a click, that code can respond to."),
           ("array", "A list of values in square brackets. The first one is number 0."),
           ("variable", "A named value. `const` never changes; `let` can.")],
    icon="i-sparkle")

# --------------------------------------------------- day 5: star catcher

SC_HTML = """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Star Catcher</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <h1>Star Catcher</h1>
    <p class="stats">Score: <span id="score">0</span> &middot; Time: <span id="time">20</span></p>
    <div id="game">
      <button id="star" aria-label="Star">&#11088;</button>
    </div>
%s    <script src="script.js"></script>
  </body>
</html>"""

SC_HTML1 = SC_HTML % ""
SC_HTML2 = SC_HTML % """    <button id="start">Start</button>
    <p id="message"></p>
"""

SC_CSS1 = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #0b1026;
  color: white;
}

#game {
  position: relative;
  width: 100%;
  max-width: 420px;
  height: 260px;
  margin: 0 auto;
  background: #1b2452;
  border-radius: 14px;
}

#star {
  position: absolute;
  left: 180px;
  top: 100px;
  font-size: 34px;
  background: none;
  border: none;
  cursor: pointer;
}"""

SC_CSS2 = SC_CSS1 + """

#start {
  margin-top: 14px;
  font-size: 18px;
  padding: 10px 30px;
  border: none;
  border-radius: 30px;
  background: #f5b83d;
  cursor: pointer;
}"""

SCJ1 = """const star = document.getElementById("star");
const game = document.getElementById("game");
const scoreText = document.getElementById("score");

let score = 0;

function moveStar() {
  const x = Math.random() * (game.clientWidth - 50);
  const y = Math.random() * (game.clientHeight - 50);
  star.style.left = x + "px";
  star.style.top = y + "px";
}

star.addEventListener("click", function () {
  score = score + 1;
  scoreText.textContent = score;
  moveStar();
});"""

SCJ2 = SCJ1 + """

setInterval(moveStar, 1000);"""

SCJ3 = """const star = document.getElementById("star");
const game = document.getElementById("game");
const scoreText = document.getElementById("score");
const timeText = document.getElementById("time");

let score = 0;
let timeLeft = 20;

function moveStar() {
  const x = Math.random() * (game.clientWidth - 50);
  const y = Math.random() * (game.clientHeight - 50);
  star.style.left = x + "px";
  star.style.top = y + "px";
}

star.addEventListener("click", function () {
  score = score + 1;
  scoreText.textContent = score;
  moveStar();
});

function tick() {
  timeLeft = timeLeft - 1;
  timeText.textContent = timeLeft;
  if (timeLeft === 0) {
    clearInterval(mover);
    clearInterval(clock);
    star.hidden = true;
  }
}

const mover = setInterval(moveStar, 1000);
const clock = setInterval(tick, 1000);"""

SCJ4 = """const star = document.getElementById("star");
const game = document.getElementById("game");
const scoreText = document.getElementById("score");
const timeText = document.getElementById("time");
const startButton = document.getElementById("start");
const message = document.getElementById("message");

let score = 0;
let timeLeft = 20;
let mover = null;
let clock = null;
star.hidden = true;

function moveStar() {
  const x = Math.random() * (game.clientWidth - 50);
  const y = Math.random() * (game.clientHeight - 50);
  star.style.left = x + "px";
  star.style.top = y + "px";
}

star.addEventListener("click", function () {
  score = score + 1;
  scoreText.textContent = score;
  moveStar();
});

function tick() {
  timeLeft = timeLeft - 1;
  timeText.textContent = timeLeft;
  if (timeLeft === 0) {
    endGame();
  }
}

function endGame() {
  clearInterval(mover);
  clearInterval(clock);
  star.hidden = true;
  message.textContent = "Time's up! You caught " + score + " stars.";
  startButton.disabled = false;
}

startButton.addEventListener("click", function () {
  score = 0;
  timeLeft = 20;
  scoreText.textContent = score;
  timeText.textContent = timeLeft;
  message.textContent = "";
  star.hidden = false;
  startButton.disabled = true;
  moveStar();
  mover = setInterval(moveStar, 1000);
  clock = setInterval(tick, 1000);
});"""

DAY5 = Project(
    5, "star-catcher", "Star Catcher",
    "Make a game: a star jumps around a night sky, and you have 20 seconds to click it as many times as you can.",
    "50 to 60 minutes",
    ["Place things anywhere with `position: absolute`", "Move an element with code",
     "Repeat code every second with `setInterval`", "Start, stop and restart a game"],
    ["A computer with a web browser", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Day 4, for buttons and click events"],
    "Today you will make a real game. A star appears somewhere in a night sky. Click it and it jumps somewhere "
    "else, and you score a point. But the star moves on its own every second, and the clock is ticking.",
    [
        Step("The night sky",
             "In the Web Studio, choose **Day 5: Star Catcher**. The game area is a `<div>` with the id `game`, "
             "and the star is a button inside it. In the CSS, `position: relative` on the game and "
             "`position: absolute` on the star let `left` and `top` put the star anywhere inside the game.",
             files={"index.html": SC_HTML1, "style.css": SC_CSS1, "script.js": ""},
             caption="A star in a night sky.", height=380),
        Step("Click to score",
             "`moveStar` picks a random spot inside the game and moves the star there. `clientWidth` is the game's "
             "width in pixels, and taking away 50 keeps the whole star inside. Clicking the star scores a point "
             "and moves it.",
             files={"script.js": SCJ1},
             caption="Click the star: it jumps, and the score goes up.", height=380),
        Step("It moves by itself",
             "`setInterval(moveStar, 1000)` calls `moveStar` every 1000 milliseconds, so the star jumps once a "
             "second even if you miss.",
             files={"script.js": SCJ2},
             caption="The star jumps every second. Can you catch it?", height=380),
        Step("Beat the clock",
             "Another interval counts down the time. `setInterval` gives back a number for each timer, kept in "
             "`mover` and `clock`, and `clearInterval` stops a timer by its number. At zero, both stop and the "
             "star hides. `===` checks whether two things are equal.",
             files={"script.js": SCJ3},
             caption="20 seconds, then the game stops.", height=380),
        Step("Start and play again",
             "Add a Start button and a message. The game now waits for Start, and Start resets the score and the "
             "time, so you can play again and again. The end of the game moves into its own function, `endGame`.",
             files={"index.html": SC_HTML2, "style.css": SC_CSS2, "script.js": SCJ4},
             caption="Press Start, then catch as many stars as you can.", height=460),
    ],
    ["The star waits until Start is pressed.", "Clicking the star adds 1 to the score and moves it.",
     "The star jumps once a second on its own.", "After 20 seconds the star hides and the score is shown.",
     "Start plays again from a score of 0."],
    [Challenge("Faster and faster",
               "Make the star jump faster as the score goes up.",
               hint="Use `setTimeout` instead of `setInterval`, so each jump schedules the next one, and wait "
                    "`1000 - score * 30` milliseconds, but never less than 300."),
     Challenge("High score",
               "Remember the best score, even after the page is closed.",
               hint="`localStorage.setItem(\"best\", score)` saves a value in the browser, and "
                    "`localStorage.getItem(\"best\")` reads it back. It only works when the page is opened from a "
                    "file or a website, not inside a preview."),
     Challenge("A bad star",
               "Add a second button, a skull, that loses a point when clicked.",
               hint="Copy the star's HTML with a new id, and give it its own `move` function and click listener.")],
    """
## Timing

1. 10 minutes: step 1. Explain relative and absolute positioning with two sheets of paper.
2. 25 minutes: steps 2 to 4.
3. 15 minutes: step 5, then a class tournament.

## Mistakes to look out for

1. The star does not move: check `position: absolute` is in the CSS, and that `"px"` is added to the numbers.
2. Pressing Start twice before the end, in step 4, makes two timers and the clock runs at double speed. Step 5's `disabled` button fixes this: a good debugging discussion.
3. `timeLeft == 0` against `timeLeft === 0`: both work here, but `===` is the safer habit in JavaScript.

## Going further

`setInterval` is the heartbeat of a game, like the `while True:` loop with `sleep()` on the micro:bit. Ask students to find the game loop in each.
""",
    words=[("position", "`absolute` places an element at `left` and `top` inside a box that is `relative`."),
           ("interval", "A timer that repeats. `setInterval(f, 1000)` calls `f` every second."),
           ("function", "A named block of code that runs when it is called."),
           ("game loop", "Code that runs again and again to keep a game moving.")],
    icon="i-star")

# ------------------------------------------------------ day 6: pet pal

PET_HTML = """<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Pet Pal</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <h1><span id="name">Mochi</span> the cat</h1>
    <div id="pet">&#128049;</div>
    <p id="mood">Mochi is happy.</p>
    <div class="bar"><span>Food</span><div class="track"><div id="food" class="fill"></div></div></div>
    <div class="bar"><span>Fun</span><div class="track"><div id="fun" class="fill"></div></div></div>
    <p>
      <button id="feed">Feed &#128031;</button>
      <button id="play">Play &#129526;</button>
    </p>
%s    <script src="script.js"></script>
  </body>
</html>"""

PET_HTML1 = PET_HTML % ""
PET_HTML2 = PET_HTML % """    <p>
      <input id="newname" placeholder="A new name" aria-label="A new name">
      <button id="rename">Rename</button>
    </p>
"""

PET_CSS = """body {
  font-family: Arial, sans-serif;
  text-align: center;
  background: #fdf3e7;
}

#pet {
  font-size: 110px;
}

.bar {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 300px;
  margin: 8px auto;
}

.bar span {
  width: 50px;
  text-align: right;
  font-weight: bold;
}

.track {
  flex: 1;
  height: 18px;
  background: #e3d5c5;
  border-radius: 9px;
  overflow: hidden;
}

.fill {
  height: 100%;
  width: 100%;
  background: #2f9e44;
}

button {
  font-size: 18px;
  padding: 8px 18px;
  border-radius: 20px;
  border: 2px solid #8a5a2b;
  background: white;
  cursor: pointer;
}"""

PJ1 = """let food = 100;
let fun = 100;

function update() {
  document.getElementById("food").style.width = food + "%";
  document.getElementById("fun").style.width = fun + "%";
}

update();"""

PJ2 = """let food = 100;
let fun = 100;

function update() {
  document.getElementById("food").style.width = food + "%";
  document.getElementById("fun").style.width = fun + "%";
}

const timer = setInterval(function () {
  food = Math.max(0, food - 2);
  fun = Math.max(0, fun - 3);
  update();
}, 1000);

update();"""

PJ3 = """let food = 100;
let fun = 100;

function update() {
  document.getElementById("food").style.width = food + "%";
  document.getElementById("fun").style.width = fun + "%";
}

const timer = setInterval(function () {
  food = Math.max(0, food - 2);
  fun = Math.max(0, fun - 3);
  update();
}, 1000);

document.getElementById("feed").addEventListener("click", function () {
  food = Math.min(100, food + 20);
  update();
});

document.getElementById("play").addEventListener("click", function () {
  fun = Math.min(100, fun + 20);
  update();
});

update();"""

PJ4 = """let food = 100;
let fun = 100;
let petName = "Mochi";
const pet = document.getElementById("pet");
const mood = document.getElementById("mood");

function update() {
  document.getElementById("food").style.width = food + "%";
  document.getElementById("fun").style.width = fun + "%";
  if (food === 0 && fun === 0) {
    clearInterval(timer);
    pet.textContent = "\\u{1F4A8}";
    mood.textContent = petName + " ran away to find a better owner!";
  } else if (food < 30 || fun < 30) {
    pet.textContent = "\\u{1F63F}";
    mood.textContent = petName + " is sad. Look after me!";
  } else {
    pet.textContent = "\\u{1F431}";
    mood.textContent = petName + " is happy.";
  }
}

const timer = setInterval(function () {
  food = Math.max(0, food - 2);
  fun = Math.max(0, fun - 3);
  update();
}, 1000);

document.getElementById("feed").addEventListener("click", function () {
  food = Math.min(100, food + 20);
  update();
});

document.getElementById("play").addEventListener("click", function () {
  fun = Math.min(100, fun + 20);
  update();
});

update();"""

PJ5 = PJ4.replace("""document.getElementById("play").addEventListener("click", function () {
  fun = Math.min(100, fun + 20);
  update();
});
""", """document.getElementById("play").addEventListener("click", function () {
  fun = Math.min(100, fun + 20);
  update();
});

document.getElementById("rename").addEventListener("click", function () {
  const box = document.getElementById("newname");
  if (box.value !== "") {
    petName = box.value;
    document.getElementById("name").textContent = petName;
    box.value = "";
    update();
  }
});
""")
assert PJ5 != PJ4

PET_CSS2 = PET_CSS + """

input {
  font-size: 16px;
  padding: 8px;
  border-radius: 8px;
  border: 2px solid #8a5a2b;
}"""

DAY6 = Project(
    6, "pet-pal", "Pet Pal",
    "Look after a virtual pet: its food and fun drop every second, so feed it and play with it, or it gets sad.",
    "50 to 60 minutes",
    ["Draw bars whose width comes from a variable", "Change values over time with `setInterval`",
     "Keep numbers between limits with `Math.min` and `Math.max`", "Change a pet's mood with `if` and `else if`"],
    ["A computer with a web browser", "The [Web Studio](/coding-club/web-studio/), or Notepad",
     "Days 4 and 5, for events and intervals"],
    "Meet Mochi, a cat who lives in your browser. Every second Mochi gets a little hungrier and a little more "
    "bored. Two bars show how Mochi is doing, and it is up to you to keep them filled up. Leave Mochi alone too "
    "long and you might come back to an empty basket.",
    [
        Step("Meet your pet",
             "In the Web Studio, choose **Day 6: Pet Pal**. The page has the pet, a line about its mood, two bars "
             "and two buttons. Each bar is a grey `track` with a green `fill` inside: the fill's width will show "
             "how full the bar is.",
             files={"index.html": PET_HTML1, "style.css": PET_CSS, "script.js": ""},
             caption="Mochi, with full Food and Fun bars.", height=420),
        Step("Bars from numbers",
             "`food` and `fun` start at 100. `update` sets each bar's width from its number: 100 is `100%` wide, "
             "and 50 would be half full. `update()` on the last line draws the bars when the page opens.",
             files={"script.js": PJ1},
             caption="The bars are full: both numbers are 100.", height=420),
        Step("Time passes",
             "Every second, food drops by 2 and fun by 3. `Math.max(0, ...)` picks the bigger of two numbers, so "
             "they never go below 0.",
             files={"script.js": PJ2},
             caption="Watch the bars shrink, second by second.", height=420),
        Step("Feed and play",
             "Each button adds 20 to its bar. `Math.min(100, ...)` picks the smaller number, so a bar never goes "
             "over 100.",
             files={"script.js": PJ3},
             caption="Click Feed and Play to fill the bars up again.", height=420),
        Step("Moods",
             "Now Mochi reacts. If both bars are empty, Mochi runs away and the timer stops. Otherwise, if either "
             "bar is below 30, Mochi is sad. `&&` means and, `||` means or. `\\u{1F63F}` is the code for the sad "
             "cat emoji.",
             files={"script.js": PJ4},
             caption="Let a bar get low and Mochi looks sad.", height=420),
        Step("Name your pet",
             "Add a box to type a new name into, and a Rename button. `.value` is whatever was typed in the box. "
             "The name is kept in `petName`, so the mood messages use it too.",
             files={"index.html": PET_HTML2, "style.css": PET_CSS2, "script.js": PJ5},
             caption="Type a name and press Rename.", height=480),
    ],
    ["Both bars start full and shrink every second.", "Feed and Play fill their bars, never past full.",
     "Mochi looks sad when a bar is below 30.", "If both bars run out, Mochi runs away and everything stops.",
     "Rename changes the name in the heading and the messages."],
    [Challenge("A sleep bar",
               "Add a third bar, Sleep, with a Sleep button.",
               hint="Copy a bar in the HTML with the id `sleep`, then copy the code for `fun` in every place it "
                    "appears, changing `fun` to `sleep`."),
     Challenge("Colour warnings",
               "Turn a bar red when it is below 30.",
               hint="In `update`, set `document.getElementById(\"food\").style.background` to `\"red\"` or "
                    "`\"#2f9e44\"` with an `if`."),
     Challenge("Choose a pet",
               "Let the player choose a dog, a rabbit or a hamster at the start.",
               hint="Add buttons for each pet. Keep the happy and sad emoji in variables, and change them when a "
                    "pet is chosen.")],
    """
## Timing

1. 10 minutes: step 1, and how a bar is a box inside a box.
2. 25 minutes: steps 2 to 4.
3. 15 minutes: steps 5 and 6, then leave the pets running and see whose survives longest.

## Mistakes to look out for

1. `food + "%"` without the `"%"`: the width is a bare number, which CSS ignores.
2. `Math.min` and `Math.max` the wrong way round: the bars stick at 0 or 100.
3. `update()` called before `timer` exists: keep the order as it is in the steps.
4. In step 5, the check for both bars empty must come before the check for low bars.

## Going further

This is state: a few numbers that describe the pet, changed by time and by events, and drawn by one `update` function. Most apps and games are organised exactly this way.
""",
    words=[("state", "The values that describe something right now, such as `food` and `fun`."),
           ("interval", "A timer that repeats, here once a second."),
           ("Math.min", "Gives the smaller of two numbers, used to stop a bar going over 100."),
           ("else if", "A second test, checked only when the first was false.")],
    icon="i-user")

TRACK = Track(
    "web", "Web development", "Web",
    "Build web pages in HTML, style them with CSS and bring them to life with JavaScript, from a page about you "
    "to a virtual pet, then three advanced apps: a drum machine, a photo filter app and a typing test.",
    "Six projects in the three languages of the web: HTML for content, CSS for style and JavaScript to make "
    "things happen. Everything runs in the site's own Web Studio, so there is nothing to install, and every page "
    "you make can be downloaded and opened in any browser. Then three advanced projects build real apps, with "
    "sound made from code, photos changed pixel by pixel, and a typing test that charts your speed.",
    "i-web", "The Web Studio on this site, or Notepad and a browser", "/coding-club/web-studio/",
    SETUP,
    """
## Before the first session

1. Open the [Web Studio](/coding-club/web-studio/) on a club computer to check it works through the school's filter. It runs entirely in the browser.
2. Work is saved in each browser, on that computer. If students change computers between sessions, they should use **Download** or **Copy a link** at the end of each session, or start each day from its own starter, which is how the projects are written.
3. Without the Studio, any text editor and browser will do: see the last setup step.

## How the six projects build up

Days 1 and 2 are HTML then CSS, on the same page. Day 3 is layout. Days 4 to 6 add JavaScript: events, then timers, then state. Every day starts from its own starter in the Studio, so a student who missed a session can still join in.

## The advanced projects

Beat Lab, Filter Studio and Speed Typer are bigger apps, each about three sessions long, for students who have finished the six or for a second half term, in any order. Beat Lab builds a page from code and makes sound with the Web Audio API, so headphones help. Filter Studio works with the pixels of a picture and with files. Speed Typer works with the keyboard, timing and a chart, and needs a real keyboard.
""",
    [DAY1, DAY2, DAY3, DAY4, DAY5, DAY6] + web_adv.ADVANCED,
    ["Any computer with a web browser", "The Web Studio on this site, or Notepad", "No account needed"],
    "web", "#A63F1B")
