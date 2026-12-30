"""Standalone site pages: about, privacy, accessibility, how to revise, glossary."""
from mskbuild import markup
from mskbuild.render import (layout, crumbs, crumbs_ld, ico, esc, write,
                             SITE_URL, SITE_NAME, mascot_svg)


def _page(path, title, description, crumb, body_md, extra="", ld=None, slots=None):
    """slots maps a placeholder paragraph in body_md to HTML put in its place,
    for the odd control, such as a button, that the markup cannot express."""
    trail = [("Home", "/"), (crumb, None)]
    rendered = markup.render(body_md)
    for name, fragment in (slots or {}).items():
        if "<p>%s</p>" % name not in rendered:
            raise ValueError("%s: no placeholder %s" % (path, name))
        rendered = rendered.replace("<p>%s</p>" % name, fragment)
    body = """<div class="wrap">
  %s
  <div class="page-panel">
    <article class="prose">
      <header class="topic-header"><h1>%s</h1></header>
      %s
      %s
    </article>
  </div>
</div>""" % (crumbs(trail), esc(title), rendered, extra)
    return path, layout(title=title, description=description, path=path,
                        body=body,
                        jsonld=(ld or []) + [crumbs_ld(trail)])


# ============================================================ HOW TO REVISE

HOW_TO_REVISE = """
## The one idea that matters most

!key Retrieval beats review :: Recalling something from memory strengthens it far more than reading it again.

Read a page once, **close it**, write down everything you remember, then check what you missed.

## The five techniques that work

### 1. Retrieval practice

Test yourself from memory, without your notes.

- Answer from memory in [Recall Lab](/recall-lab/)
- Do the knowledge check on every topic
- Write exam answers before looking at the mark scheme
- Use flashcards, but say the answer before flipping

### 2. Spaced practice

Revisit each topic after **one day**, **three days**, **one week** and **one month**, for a few minutes each time.

### 3. Interleaving

Mix topics in one session, such as networks, algorithms and data representation, instead of spending hours on one.

### 4. Elaboration

Ask why and how, not just what, such as why virtual memory makes a computer slow.

### 5. Practice questions

Do lots of questions and mark them honestly against the mark scheme.

## What to stop doing

+ Rereading notes, which feels familiar but builds little recall.
+ Highlighting, which is close to passive.
+ Copying notes out neatly.
+ Watching videos without stopping to answer anything.
+ Making revision materials you never use.
+ Revising only the topics you like.

## Building a plan

1. **List every topic** on the specification, using this site as a checklist.
2. **Rate each one** red, amber or green by whether you could explain it now.
3. **Start with red.**
4. **Book specific sessions**, such as "Tuesday 5 to 5:40, networks".
5. **End every session with retrieval.**
6. **Rate again every week**, and let the ratings choose the next sessions.

## Exam technique

- **Underline the command word first**, as describe, explain, compare, evaluate and justify all want different things.
- **Count the marks**: four marks means four separate points.
- **Explain means because**, so give every point a reason or a consequence.
- **Compare means both**, so say what each one is like.
- **Discuss and evaluate mean both sides plus a conclusion.**
- **Show working in calculations**, with units, for the method marks.
- **Answer the question in front of you**, not the one you revised.
- **Leave nothing blank**, because a rough attempt can still earn marks.

!grade The biggest improvement for most students :: Write full answers from memory and mark them against the real mark scheme.

## A realistic weekly pattern

Consistency beats long nights.

| When | What | How long |
| Monday to Thursday | One topic: read it, do the knowledge check, then write five exam answers | 40 minutes |
| Friday | Retrieval only, on the topics from the past week and the past month | 20 minutes |
| Saturday | One full past paper, timed, or half a paper | 45 to 90 minutes |
| Sunday | Mark the paper, list every dropped mark and why | 30 minutes |

## If you are behind

Cover the highest value things first:

1. The topics on **every** paper: data representation, algorithms, programming fundamentals, networks
2. The **command words**, so you stop losing marks you already know
3. **Past paper questions** rather than notes
"""

# ================================================================= GLOSSARY

GLOSSARY = [
    ("Abstraction", "Removing detail that is not relevant to the problem being solved, so that only what matters remains.", "All"),
    ("ACID", "Atomicity, Consistency, Isolation and Durability, the guarantees a reliable database transaction provides.", "KS5"),
    ("Algorithm", "A finite sequence of unambiguous, correctly ordered steps that solves a problem.", "All"),
    ("ALU", "Arithmetic Logic Unit. Performs all arithmetic and logical operations inside the processor.", "KS4"),
    ("Amdahl's law", "The principle that the speedup from parallel processing is limited by the fraction of a task that must remain sequential.", "KS5"),
    ("ASCII", "A 7 bit character set representing 128 characters, sufficient for English text.", "KS3"),
    ("Bandwidth", "The amount of data that can be transmitted over a connection in a given time.", "KS4"),
    ("Big O notation", "A description of how an algorithm's time or memory use grows as its input grows, in the worst case.", "KS5"),
    ("Binary", "Base 2. A number system using only 0 and 1, matching the two states of electronic components.", "KS3"),
    ("Binary search", "Finding an item in sorted data by repeatedly halving the search range. O(log n).", "KS4"),
    ("Bit", "A binary digit, either 0 or 1. The smallest unit of data.", "KS3"),
    ("Boolean", "A data type with exactly two values, true and false.", "KS3"),
    ("Bubble sort", "Repeatedly comparing adjacent items and swapping them if out of order. Simple but O(n squared).", "KS4"),
    ("Byte", "Eight bits.", "KS3"),
    ("Cache", "Small, very fast memory close to the processor holding recently and frequently used data and instructions.", "KS4"),
    ("Casting", "Converting a value from one data type to another, such as int() or str() in Python.", "KS3"),
    ("CIR", "Current Instruction Register. Holds the instruction currently being decoded and executed.", "KS5"),
    ("Client server", "A network model where central servers provide resources to client computers.", "KS4"),
    ("Colour depth", "The number of bits used to store the colour of each pixel. n bits gives 2 to the power n colours.", "KS3"),
    ("Compiler", "A translator converting an entire program to machine code before execution, producing an executable.", "KS4"),
    ("Compression", "Reducing file size, either lossily by discarding data or losslessly by encoding it more efficiently.", "KS4"),
    ("Concurrency", "Carrying out parts of a task at the same time, or appearing to by switching rapidly between them.", "KS5"),
    ("Constant", "A named value fixed when set and not changeable afterwards.", "KS3"),
    ("Control Unit", "The processor component that decodes instructions and generates the control signals coordinating everything else.", "KS4"),
    ("Cookie", "A small file stored on a device by a website, used to remember settings or to track browsing.", "KS3"),
    ("Data Protection Act 2018", "UK legislation governing how organisations collect, store and use personal data.", "KS3"),
    ("Deadlock", "A state where two processes each hold a resource the other needs, so neither can proceed.", "KS5"),
    ("Decomposition", "Breaking a large problem into smaller sub problems that are easier to solve and test.", "All"),
    ("Defensive design", "Writing a program so it continues to work correctly despite unexpected input or misuse.", "KS4"),
    ("De Morgan's laws", "The rules that the negation of an AND is the OR of the negations, and vice versa.", "KS5"),
    ("Denary", "Base 10, the everyday number system. Also called decimal.", "KS3"),
    ("Digital divide", "The gap between those with reliable access to technology and the internet and those without.", "KS3"),
    ("Dijkstra's algorithm", "An algorithm finding the shortest path in a weighted graph with non negative weights.", "KS5"),
    ("DNS", "Domain Name System. Resolves human readable domain names into IP addresses.", "KS4"),
    ("Encapsulation", "Bundling data with the methods that act on it and controlling access, so an object protects its own state.", "KS5"),
    ("Encryption", "Scrambling data with a key so that intercepted data cannot be understood.", "KS4"),
    ("Firewall", "Hardware or software inspecting network traffic and blocking anything that does not meet its rules.", "KS4"),
    ("Fetch decode execute", "The cycle a processor repeats continuously to run instructions.", "KS4"),
    ("Hash function", "A function producing a fixed size output from any input, designed to be one way.", "KS5"),
    ("Hash table", "A structure using a hash function to map keys directly to array positions, giving average constant time lookup.", "KS5"),
    ("Heuristic", "A rule of thumb producing a good enough solution quickly, without guaranteeing the optimal one.", "KS5"),
    ("Hexadecimal", "Base 16, using 0 to 9 and A to F. One hex digit represents four bits.", "KS3"),
    ("HTTPS", "The encrypted version of HTTP, protecting web traffic from being read if intercepted.", "KS4"),
    ("Interpreter", "A translator converting and executing a program one statement at a time, each time it runs.", "KS4"),
    ("Interrupt", "A signal requesting the processor's attention, checked at the end of each fetch decode execute cycle.", "KS5"),
    ("IP address", "An address identifying a device on a network, assigned by the network and used for routing between networks.", "KS4"),
    ("Iteration", "Repeating a set of instructions, either a fixed number of times or until a condition is met.", "KS3"),
    ("Linked list", "A structure of nodes each holding data and a pointer to the next, allowing dynamic size and cheap insertion.", "KS5"),
    ("Lossless compression", "Compression that reduces size without losing any data, so the original is restored exactly.", "KS4"),
    ("Lossy compression", "Compression that permanently removes data, giving much smaller files at the cost of quality.", "KS4"),
    ("MAC address", "An address set for network hardware by its manufacturer and used to deliver data within a local network. Many devices can randomise it for privacy.", "KS4"),
    ("Malware", "Any software written with the intention of causing harm.", "KS3"),
    ("Merge sort", "A divide and conquer sort with consistent O(n log n) time but O(n) additional space.", "KS4"),
    ("Metadata", "Data about data, such as the dimensions and colour depth stored with an image.", "KS4"),
    ("MOD", "The modulus operator, which returns the remainder after a division.", "KS3"),
    ("Normalisation", "Organising a database to remove redundancy and eliminate update, insertion and deletion anomalies.", "KS5"),
    ("Object", "A specific instance created from a class, holding its own data and sharing the class's methods.", "KS5"),
    ("Operating system", "System software managing hardware and software and providing an environment for applications.", "KS4"),
    ("Overflow", "An error where a result requires more bits than are available, so the stored value is wrong.", "KS4"),
    ("Packet", "A small unit of data sent across a network, carrying addresses and a sequence number.", "KS3"),
    ("PageRank", "An algorithm ranking pages by importance derived from the weighted link structure of the web.", "KS5"),
    ("Paging", "Dividing memory into fixed size pages mapped to equally sized physical frames.", "KS5"),
    ("Peer to peer", "A network model where every computer is equal, acting as both client and server.", "KS4"),
    ("Phishing", "A fraudulent message imitating a trusted organisation to obtain personal information.", "KS3"),
    ("Pipelining", "Overlapping the fetch, decode and execute stages of consecutive instructions to raise throughput.", "KS5"),
    ("Pixel", "Picture element. The smallest single point of colour in a bitmap image.", "KS3"),
    ("Polymorphism", "Objects of different classes responding to the same method call, each in their own way.", "KS5"),
    ("Precondition", "A condition that must be true before a subroutine is called for it to work correctly.", "KS5"),
    ("Protocol", "An agreed set of rules governing how data is transmitted between devices.", "KS4"),
    ("RAM", "Random access memory. Volatile main memory holding the operating system, running programs and data in use.", "KS3"),
    ("Recursion", "A subroutine calling itself, with a base case that stops the process.", "KS5"),
    ("RISC", "Reduced Instruction Set Computer. Few simple fixed length instructions, pipelining well and using less power.", "KS5"),
    ("ROM", "Read only memory. Non volatile memory holding the boot program available at switch on.", "KS3"),
    ("Sampling", "Measuring the amplitude of a sound wave at regular intervals and storing each value in binary.", "KS3"),
    ("Selection", "Choosing between different paths through a program based on a condition.", "KS3"),
    ("SQL", "Structured Query Language, used to search and manipulate data held in a database.", "KS4"),
    ("Stack", "A last in first out data structure supporting push and pop. Used for the call stack and backtracking.", "KS5"),
    ("Subroutine", "A named block of code performing one task, callable from elsewhere. A function returns a value, a procedure does not.", "KS4"),
    ("Two's complement", "A signed integer representation where the most significant bit carries a negative place value.", "KS5"),
    ("Unicode", "A character set with room for over a million characters from all major scripts. UTF-8 stores each character in one to four bytes.", "KS3"),
    ("Validation", "Checking that input data is sensible and in the expected format before the program uses it.", "KS3"),
    ("Variable", "A named memory location holding a value that can change while the program runs.", "KS3"),
    ("Virtual memory", "An area of secondary storage used as an extension of RAM when physical memory is full.", "KS4"),
    ("Von Neumann architecture", "A design where instructions and data share one memory, fetched one instruction at a time.", "KS4"),
]


def build(register, add_search, courses):
    # ------------------------------------------------------ how to revise
    path, html = _page(
        "/how-to-revise/", "How to Revise Properly",
        "What actually works in revision, based on evidence rather than on what feels productive, plus exam technique worth several grades.",
        "How to revise", HOW_TO_REVISE)
    write(path, html)
    register(path, 0.8, "monthly")
    add_search("How to revise properly", path, "Evidence based revision technique",
               "revision retrieval practice spaced interleaving exam technique command words how to revise")

    # ---------------------------------------------------------- glossary
    stages = sorted({s for _, _, s in GLOSSARY})
    rows = "".join(
        '<div class="keyterm" data-term><dt>%s <span class="badge" style="font-size:.65rem;vertical-align:middle">%s</span></dt><dd>%s</dd></div>'
        % (esc(t), esc(s), esc(d)) for t, d, s in sorted(GLOSSARY, key=lambda x: x[0].lower()))
    extra = ('<div class="card" style="margin-bottom:var(--sp-4);padding:var(--sp-3) var(--sp-4)">'
             '<label for="glossaryFilter" class="sr-only">Filter the glossary</label>'
             '<input id="glossaryFilter" type="search" placeholder="Type to filter, for example binary or recursion" '
             'style="width:100%%;border:0;font:inherit;font-size:1rem;background:transparent;color:var(--ink);outline:none">'
             '</div>'
             '<dl class="keyterms" id="glossaryList">%s</dl>'
             '<p class="muted" id="glossaryEmpty" hidden>No terms matched, so try a shorter word.</p>'
             '<script>(function(){var i=document.getElementById("glossaryFilter"),'
             'l=document.getElementById("glossaryList"),e=document.getElementById("glossaryEmpty");'
             'if(!i)return;i.addEventListener("input",function(){var q=i.value.toLowerCase(),n=0;'
             'l.querySelectorAll("[data-term]").forEach(function(r){var m=r.textContent.toLowerCase().indexOf(q)>-1;'
             'r.hidden=!m;if(m)n++;});e.hidden=n>0;});})();</script>' % rows)
    path, html = _page(
        "/glossary/", "Computing Glossary",
        "Every key term across Key Stage 3, GCSE and A Level computing, each defined in one sentence you could write in an exam.",
        "Glossary", "", extra=extra)
    write(path, html)
    register(path, 0.7, "monthly")
    add_search("Computing glossary", path, "%d key terms defined" % len(GLOSSARY),
               "glossary definitions key terms vocabulary " + " ".join(t.lower() for t, _, _ in GLOSSARY))

    # ------------------------------------------------------------- about
    total_topics = sum(len(u.topics) for c in courses for u in c.units)
    total_quiz = sum(len(t.quiz) for c in courses for u in c.units for t in u.topics)
    about = """
Free computing revision for Key Stage 3, GCSE and A Level: **%d topics**, **%d knowledge check questions** and timed exam papers for OCR, AQA and Pearson Edexcel.

Written by Ms Kethiri, head of the computing department at a school in London.

No account and no subscription, as the site is paid for by advertising (see the [privacy policy](/privacy/)).

Independent of the exam boards, with original exam papers written to the structure of the real ones.

Corrections: [mskprod8@gmail.com](mailto:mskprod8@gmail.com).
"""
    path, html = _page(
        "/about/", "About MskProd Computing",
        "Free computing revision from Key Stage 3 to A Level, written by Ms Kethiri, head of the computing department at a school in London.",
        "About", about % (total_topics, total_quiz),
        extra='<div class="center" style="max-width:220px;margin:var(--sp-6) auto 0">%s</div>' % mascot_svg(),
        ld=[{"@context": "https://schema.org", "@type": "AboutPage",
             "name": "About " + SITE_NAME, "url": SITE_URL + "/about/",
             "mainEntity": {"@type": "Person", "name": "Ms Kethiri", "jobTitle": "Head of the computing department",
                            "email": "mailto:mskprod8@gmail.com"}}])
    write(path, html)
    register(path, 0.6, "yearly")
    add_search("About", path, "Who writes this site, and why",
               "about author ms kethiri head of computing department london teacher contact")

    # ----------------------------------------------------------- privacy
    privacy = """
**Last updated: December 2026**

MskProd Computing is run by Ms Kethiri, who is responsible for this policy and can be contacted at [mskprod8@gmail.com](mailto:mskprod8@gmail.com).

## What this site does not do

+ There are no user accounts and no sign up. You cannot create one.
+ The site owner runs no analytics. There is no Google Analytics, no visitor counter and no fingerprinting by this site.
+ Your quiz scores, exam answers and progress are never uploaded. They stay in your browser.
+ Nothing you type into the exam answer boxes is transmitted anywhere or read by anybody.
+ Nothing about you is sold by the site owner.

## Advertising

This site carries adverts supplied by **Google AdSense**, and that is how it stays free to use.

To show adverts, Google receives your IP address, information about your browser and device, and the page you are reading. Google and its partners may store and read cookies or similar identifiers on your device to measure how adverts perform and, where you have agreed to it, to choose adverts based on your interests.

This means the honest position is: **the site owner collects nothing about you, but Google does.** What Google does with it is governed by [Google's own privacy policy](https://policies.google.com/privacy) and by [how Google uses data from sites that use its services](https://policies.google.com/technologies/partner-sites).

If you are in the UK or the EEA, you will be asked on your first visit whether you agree to advertising cookies. You can decline, and you can change your answer later. Declining does not restrict any part of the site: every topic, quiz, exam question and tool works exactly the same either way.

You can also opt out of personalised advertising across the whole web at [Google's Ads Settings](https://adssettings.google.com), and most browsers let you block or delete cookies for individual sites.

## Data stored on your own device

The quizzes, exam papers and games remember a few things between visits. These are stored in your browser's **local storage**, on your own device.

The following may be stored locally:

| What | Why |
| Your quiz scores | So you can see which topics you have completed and how you did |
| Your exam style answer marks | So your progress on written questions is not lost when you close the tab |
| Your answers and the time left on a timed exam paper | So a paper you are part way through is still there if you close the tab or lose power |
| Which topics you have opened | So the course pages can show a small marker next to topics you have visited |
| Whether you asked Pixel to stay quiet | So the mascot respects that |
| Whether you switched focus reading off | So every page stays the way you chose |
| Your Pixel Run progress: the level you reached, your stars, which challenges you have solved, and whether you chose quiz mode or calm mode | So the game can pick up where you stopped |
| Your Computational Thinking Adventure progress: levels finished, stars, XP, badges, chests, your daily streak and your sound, voice and animation settings | So the adventure can pick up where you stopped |
| The name you type on an adventure certificate | So it is still there next time you print it |
| Your Typing Expert progress: stars, speeds, how you do on each key, the days you practised, your settings and the name on your certificate, but never the words you type | So lessons can pick up where you stopped and train the keys you miss |
| Your Coding Lab work: the programs and files you make, the step you are on and the tasks you have finished | So you can carry on where you stopped |
| Your Coding Club programs: what you type on a Python project's page and in the Web Studio | So you can carry on where you stopped |
| Your Level Up Your Answer missions: your plans, answers and revisions, Pixel's feedback, the evidence you picked, your XP and badges, and what Pixel is wearing | So you can come back to a mission, see how your answer improved and download a report for your teacher |

**This data never leaves your device.** It is not transmitted to any server, it is not accessible to the site owner, and there is no mechanism by which it could be. It is stored by your browser under this website's address and is readable only by this website on this device.

You can delete all of it at any time by clearing site data for this website in your browser settings, or by using the button below.

RESETBUTTON

## If you contact me

The contact form on this site sends nothing itself: it writes a message and opens your own email program, so the email is sent from your own account and you see it before it goes.

If you email [mskprod8@gmail.com](mailto:mskprod8@gmail.com), your email address and your message are used only to reply to you and to deal with what you raised. They are never added to a mailing list or passed to anyone else, and they are deleted once they are no longer needed. You can ask for them to be deleted at any time.

## The mascot

Pixel, the robot cat, runs entirely in your browser. The facts, tips and messages are all contained in a JavaScript file downloaded with the page. Nothing you do is analysed and no request is made to any server when Pixel speaks.

The writing feedback in Level Up Your Answer works the same way: Pixel compares your answer with criteria written by a teacher, inside your own browser. Your writing is not sent anywhere and nobody else can see it unless you choose to download a report and share it.

The Screenshot buttons on results and marked answers make the picture inside your browser too. It goes onto your clipboard, or into your downloads, ready for you to paste or add to your class notebook; it is not sent anywhere.

In a Scratch task of the Coding Lab, the Screenshot button asks your browser for one picture of the tab you choose. Your browser asks you first, the sharing stops as soon as the picture is taken, and the picture stays on your device.

Save a copy, in Typing Expert, puts your progress in a file in your downloads so you can load it on another computer. That file is not sent anywhere either.

## Third party services

The site's typefaces are served from mskprod.org itself. They used to come from Google Fonts, which meant your browser made a request to Google's servers for every page; that request no longer happens.

The runnable Python examples download the Python engine from a public code network (jsDelivr) the first time you press Run on a page. That request is only made if you press Run. The Pixel Run game makes the same request when you press Start, because it marks your code in your own browser. If you choose quiz mode it makes no request at all. The Coding Lab makes it when you click in its editor, so that Python is ready when you press Run. In every case the code you write stays on your device.

Besides these and the advertising described above, the site makes no other third party requests.

Links to external websites, such as the exam board pages in the exam papers section and the Scratch website in the Coding Lab, are clearly marked and open in a new tab. Once you follow such a link, that website's own privacy policy applies and this one does not.

## Hosting

The site is a set of static files served by a hosting provider. Like almost all web servers, the host may keep standard server logs recording requests, which typically include IP addresses, for a limited period for security and operational purposes. This is normal infrastructure logging outside the site owner's control and is not used to identify or profile visitors.

## Your rights under UK GDPR

The UK General Data Protection Regulation and the Data Protection Act 2018 give individuals rights over personal data held about them, including the rights of access, rectification and erasure.

The site owner holds no personal data about visitors to the site, so for most people there is nothing held here to request access to, correct or erase. The one exception is an email you choose to send, which you can ask to see or to have deleted at any time. The data stored in your browser is under your own control and can be deleted at any time using the button above or your browser's settings.

For the data Google collects through the adverts, Google is the data controller. Requests about that data should go to Google, using the contacts in [its privacy policy](https://policies.google.com/privacy). You can withdraw your consent to advertising cookies at any time, and doing so does not affect anything else on the site.

## Children

This site is written for school age students, including Key Stage 3 pupils who may be as young as eleven, and it asks for no personal information from anybody of any age.

Because the site carries advertising, adverts here are served as non personalised: they are chosen from the content of the page rather than from any profile of the reader, and they are not used to build one. If you are a parent or a teacher and have a question about this, please email [mskprod8@gmail.com](mailto:mskprod8@gmail.com).

## Changes to this policy

If this policy ever changes, the date at the top of this page will be updated, and any change that affects what is collected about you will be stated here plainly.

## Contact

If you have a question about privacy on this site, email [mskprod8@gmail.com](mailto:mskprod8@gmail.com) or use the [contact page](/contact/).
"""
    path, html = _page(
        "/privacy/", "Privacy Policy",
        "The site owner collects no personal data and your quiz scores never leave your device. The site is funded by Google adverts, which do set cookies. Explained in full here.",
        "Privacy", privacy,
        ld=[{"@context": "https://schema.org", "@type": "WebPage",
             "name": "Privacy Policy", "url": SITE_URL + "/privacy/"}],
        slots={"RESETBUTTON": '<p><button class="btn btn-secondary" type="button" data-reset-progress>'
                              'Clear everything this site has stored on my device</button></p>'})
    write(path, html)
    register(path, 0.5, "yearly")
    add_search("Privacy policy", path, "What is stored, what Google collects for adverts, and your rights",
               "privacy policy gdpr data cookies tracking advertising adsense consent")

    # ----------------------------------------------------- accessibility
    access = """
## What has been done

### Structure and semantics

+ Every page uses proper heading levels in order, so screen reader users can navigate by heading
+ Landmarks are used correctly: header, nav, main and footer
+ A skip to content link is the first focusable element on every page
+ Every page has a descriptive, unique title
+ Lists, tables and definition lists are marked up as such rather than styled to look like them

### Keyboard access

+ Every interactive element can be reached and operated with the keyboard alone
+ Quiz options respond to Enter and Space as well as to a click
+ Focus is always visible, with a clear high contrast outline
+ The search dialog can be opened with the forward slash key and closed with Escape
+ Nothing traps keyboard focus

### Visual design

+ Body text and interface text meet or exceed the WCAG AA contrast requirement
+ Text uses relative units and reflows correctly when zoomed to 200 per cent
+ Colour is never the only way information is conveyed. Correct and incorrect quiz answers are marked with a symbol and text as well as a colour
+ Line length is limited to around 68 characters, and line height is generous, both of which materially help readers with dyslexia
+ The typeface is chosen for legibility rather than for style
+ **Focus reading** bolds the start of each word, which some readers with ADHD find easier to follow, and the **Aa** button at the top of every page switches it off or on

### Motion

+ Animation is decorative only and never conveys information. The one exception is the Pixel Run game, where every event is also written out in text
+ All animation, including the mascot, is disabled automatically if your system is set to prefer reduced motion
+ Nothing flashes, blinks or moves unexpectedly

### Content

+ Language is kept as plain as the subject allows, and technical terms are defined when first used
+ Explanations are broken into short sections with clear headings
+ Code blocks scroll horizontally within their own container rather than forcing the whole page to scroll
+ Tables scroll within their own container on narrow screens

### The Pixel Run game

+ The scene is drawn on a canvas, so each event in it (reaching an obstacle, clearing it, failing it, finishing a level) is also written out and announced to screen readers
+ It is played entirely from the keyboard. Tab indents inside the code box, and Esc followed by Tab leaves it, so focus is never trapped
+ Calm mode removes the scrolling and the jumps, and switches on by itself if your system prefers reduced motion
+ Nothing is against the clock
+ Passing and failing are shown in words as well as colour, and quiz mode replaces typing code with choosing an answer

### The Computational Thinking Adventure

+ Every drag and drop also works by tapping a card and then a box, or entirely from the keyboard with Tab, Enter and Escape
+ Movement games can be played one step at a time with buttons, arrow keys or swipes, and nothing is against the clock
+ Animation follows your system setting and can be switched to calm in the adventure's settings; celebrations can be skipped with Escape
+ Sound is off until you switch it on, and instructions can be read aloud by your browser
+ Colour is never the only clue: colour patterns carry letters, and right and wrong answers are written in words

### Typing Expert

+ Every screen works from the keyboard, and each main button shows the key that presses it
+ It can be learned with the left hand, the right hand or both, and speed goals can be made gentler
+ A simple picture can replace the 3D one, and does so by itself on a computer that finds 3D hard work
+ Movement follows your system setting and can be switched off, and sound is off until you switch it on
+ Each step can be read aloud, and the line to type comes in three sizes
+ Each finger has a name as well as a colour, and a slip is underlined as well as red

### The Coding Lab

+ Every step is written in words, every picture of Scratch has a description, and code is shown as text rather than as an image
+ The editor works from the keyboard: Tab moves a line in, and Esc followed by Tab leaves it, so focus is never trapped
+ The program and the screen come in five sizes, and a mistake is explained in words with its line number
+ Pictures move only when you press Play, and nothing is against the clock

### Without JavaScript

Every explanation, key term, quiz question and exam question is present in the HTML and fully readable with JavaScript disabled. JavaScript adds instant marking and the search dialog, but nothing that is needed to read and learn from the content.

## Known limitations

Being honest about what is not perfect is more useful than claiming everything is.

+ Some tables of technical comparison are wide by nature. They scroll horizontally on a narrow screen, which is a compromise rather than an ideal solution.
+ Diagrams and illustrations carry text descriptions, but a few detailed ones are easier to follow by looking than by listening to the description.
+ The exam answer marker requires typing. There is currently no alternative input method for students who would find that difficult, and voice input from the operating system is the only workaround.
+ The Pixel Run scene is a picture on a canvas with no description beyond the text announcements, and its coding challenges need typing unless quiz mode is chosen.
+ The Coding Lab and the Coding Club do not allow pasting, because their purpose is to practise typing programs. Code in the Coding Club cannot be selected either, so a tool that reads aloud what you select will skip it, although a screen reader will not.
+ The Coding Lab's Scratch tasks depend on how well the Scratch website works with your browser and your assistive technology.
+ Typing Expert is built around watching the line you type. Listen and type reads sentences aloud instead, but the lessons are hard to follow without some sight, and its timed lessons and comet game are against the clock.
+ In the Computational Thinking Adventure, a few board pictures (the maze, the snake board and the car tracks) are easier to follow by looking than by listening, although every level can be completed with the keyboard.

## Standards

The site aims to meet **WCAG 2.2 level AA**. If you find something that does not, that is a fault to be fixed rather than a limitation to be explained away.

## Reporting a problem

If any part of this site is difficult or impossible for you to use, please tell me: email [mskprod8@gmail.com](mailto:mskprod8@gmail.com), or use the [contact page](/contact/?type=access), which fills in the page you were on. Accessibility problems are treated as bugs and are prioritised as such.
"""
    path, html = _page(
        "/accessibility/", "Accessibility",
        "How this site is built to be usable by everybody, what has been done, what standard it aims for, and what is not yet perfect.",
        "Accessibility", access)
    write(path, html)
    register(path, 0.5, "yearly")
    add_search("Accessibility", path, "Accessibility statement",
               "accessibility screen reader keyboard contrast wcag")


# ============================================================== ATTRIBUTIONS

def build_attributions(write, register):
    """Credit every photograph in one place.

    Only built once there are photographs to credit: an empty page listing
    nothing would be a thin page with no reason to exist. The credit under
    each picture is what the licence actually requires; this page is so that
    somebody checking can see the whole set at once.
    """
    from mskbuild import photos as ph
    have = ph.available()
    if not have:
        return
    items = []
    for slug in sorted(have):
        p = have[slug]
        bits = [x for x in (p.credit, p.licence) if x]
        src = (' &middot; <a href="%s" rel="nofollow noopener">source</a>' % esc(p.source)
               if p.source else "")
        items.append('<li><b>%s</b><span>%s%s</span></li>'
                     % (esc(p.caption.split(".")[0]),
                        esc(" \u00b7 ".join(bits)) or "credit pending", src))
    from mskbuild.scenes import CAT_SOURCE
    items.append('<li><b>Pixel Best, the cat in the 3D figures</b><span>thatredhead4 \u00b7 CC BY 2.0 '
                 '&middot; <a href="%s" rel="nofollow noopener">source</a></span></li>' % CAT_SOURCE)
    extra = ('<ul class="attribution-list">%s</ul>' % "".join(items))
    path, html = _page(
        "/attributions/", "Image attributions",
        "Where the photographs on this site came from, and the licence each one "
        "is used under.",
        "Attributions",
        "Every photograph on this site is used under a licence that permits "
        "commercial use, and each one is credited underneath the picture it "
        "appears on. They are all listed here as well.\n",
        extra=extra)
    write(path, html)
    register(path, 0.3, "monthly")
