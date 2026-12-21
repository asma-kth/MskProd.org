"""OCR Cambridge National Creative iMedia R093: three more full length papers, D, E and F.

Paper D follows the January 2026 paper question by question and Paper E the
June 2026 paper, with new briefs, products and wording. Paper F follows the
January layout with the kinds of resource the June paper uses, on a third
brief. Each is 70 marks in 1 hour 30 minutes: a 10 mark Section A, then a
60 mark Section B built around one brief, with two 9 mark responses. The
printed resources, a flyer, a mood board, a storyboard and so on, are the
exam-im figures in mskbuild/diagrams_exam_imedia.py.
"""
from mskbuild.examkit import tick, ans, boxes, write
from mskbuild.models import Paper

ACC = "var(--lilac-deep)"
NOTE_A = "Answer all the questions in this section."
NOTE_B = "Answer all the questions in this section."
LEVELS = ("The two 9 mark questions are extended responses. In the real exam they are marked in levels; here every "
          "relevant point you make earns a mark, up to 9.")
DRAW = ("Where the real paper asks you to improve a document by drawing on it, describe each improvement in words "
        "and explain how it helps.")


# ===================================================================== Paper D

NOVA = ("Nova is a new planetarium and science centre in a city centre. It will offer full dome star shows, hands on "
        "science galleries and evening stargazing events. A marketing campaign is being developed to raise awareness "
        "of Nova.")

NOVA_BRIEF = """**Client brief from Nova**

We want a marketing campaign that promotes the new planetarium and gives people a sense of wonder about space.

The campaign must focus on the three different experiences at Nova: the full dome star shows, the hands on science galleries and the evening stargazing events. These experiences must be the main content of the campaign. The other content we want to promote is the café on the roof terrace and the gift shop.

Nova will open in March 2028. Schools will be able to book visits from March 2027, so the campaign needs to be ready by March 2027."""

R093_D = Paper(
    slug="r093-paper-d",
    title="Creative iMedia R093 Paper D: Creative iMedia in the Media Industry",
    course="Creative iMedia", board="OCR", code="R093",
    minutes=90, marks=70, accent=ACC, spec="R093", full=True,
    blurb="A full length R093 paper following the January 2026 paper. Section A: ten marks of short questions. Section B: a marketing campaign for a new planetarium, with a flyer to analyse, a physical mood board to discuss and a visualisation diagram to improve.",
    calculator="You do not need a calculator.",
    instructions=[LEVELS, DRAW],
    questions=[
        # ---------------------------------------------------- Section A
        write("Identify **two** examples of traditional media sectors.", 2, [
            ("Film", ["film", "cinema"]),
            ("Television", ["television", "tv"]),
            ("Radio", ["radio"]),
            ("Print publishing, such as newspapers, magazines or books", ["print", "newspaper", "magazine", "book", "publishing"]),
        ], "For example, television and print publishing. The other traditional sectors are film and radio.",
              command="Identify", label="1", section="Section A", section_note=NOTE_A),
        tick("Which is a senior job role? Tick (✓) one box.", ["Animator", "Camera operator", "*Creative director", "Sound editor"],
             "A creative director leads the creative team and has the final say on the style of a product. An animator is a creative role, and camera operators and sound editors are technical roles.",
             label="2"),
        write("Identify **one** way of segmenting an audience, other than by age.", 1, [
            ("A demographic or psychographic category, such as gender, location, income, occupation, ethnicity, education, interests or lifestyle",
             ["gender", "location", "where they live", "income", "occupation", "job", "ethnicity", "education", "interest", "hobby", "lifestyle", "values", "religion", "social class"]),
        ], "Location: where the audience lives.", command="Identify", label="3"),
        tick("A close up shot of a character's face is an example of which type of media code? Tick (✓) one box.",
             ["Audio", "Symbolic", "*Technical", "Written"],
             "Shot types, camera angles, camera movement, lighting and editing are technical codes.", label="4"),
        ans("Complete the sentence by writing one of the words from the list in the space.\n\n*contingency, milestone, resources*\n\nWhen planning work, a ............ is a point in a project by which an important stage must be complete.",
            ["milestone", "milestones"], model="Milestone.", width=14, label="5"),
        write("Identify **two** components of a script.", 2, [
            ("Scene headings or locations", ["scene", "location", "heading", "setting"]),
            ("Character names", ["character", "names", "who is speaking", "speaker"]),
            ("Dialogue", ["dialogue", "speech", "lines", "what they say"]),
            ("Stage or action directions", ["stage direction", "action", "direction", "movement"]),
            ("Camera directions or shot types", ["camera", "shot", "angle"]),
            ("Sound effects, music cues or transitions", ["sound", "music", "transition", "cut to", "fade"]),
        ], "For example, the dialogue and the stage directions.", command="Identify", label="6"),
        ans("Complete the sentence by writing one of the words from the list in the space.\n\n*copyright, patent, watermark*\n\nA ............ is a faint logo or text placed over an image to show who owns it and to discourage people from copying it.",
            ["watermark", "watermarks"], model="Watermark.", width=14, label="7"),
        write("Identify **one** property of compressed audio file formats, such as MP3.", 1, [
            ("A smaller file size", ["smaller", "small file", "less storage", "less space"]),
            ("Lossy: some of the audio data and quality is lost", ["lossy", "quality", "lost", "removed"]),
            ("Quicker to download or stream", ["quicker", "quickly", "faster", "stream", "download"]),
        ], "A smaller file size than an uncompressed format such as WAV.", command="Identify", label="8"),

        # ---------------------------------------------------- Section B
        write("Identify **three** new media products that could be used in the marketing campaign.", 3, [
            ("A website or web page", ["website", "web page", "webpage", "web site"]),
            ("Social media posts", ["social media", "post", "instagram", "tiktok", "facebook", "snapchat"]),
            ("An app", ["app", "application"]),
            ("A podcast", ["podcast"]),
            ("An online video advert", ["video", "advert online", "youtube", "online advert"]),
            ("A game", ["game"]),
            ("A virtual or augmented reality experience", ["virtual reality", "vr", "augmented", "ar"]),
            ("An email newsletter", ["email", "newsletter"]),
            ("A blog or vlog", ["blog", "vlog"]),
        ], "A website, social media posts and an app.", command="Identify", label="9",
              section="Section B", section_note=NOTE_B, lead=NOVA),
        write("The development of a media product requires several different job roles. Describe **one** responsibility of a copywriter.", 2, [
            ("Writes the text for the campaign, such as slogans, headlines and the words on adverts", ["text", "words", "slogan", "headline", "write", "copy"]),
            ("In a style and tone that suits the audience and persuades them, checking that it is accurate", ["persuade", "persuasive", "persuasion", "tone", "style", "audience", "accurate", "proofread", "catch", "attention"]),
        ], "A copywriter writes the words for the campaign, such as the slogans and headlines on adverts, in a tone that suits the audience and persuades them to visit.",
              command="Describe", label="10(a)"),
        write("Identify **two** responsibilities of a creative director.", 2, [
            ("Decides the overall creative vision or style of the campaign", ["vision", "style", "look", "creative direction", "idea", "concept"]),
            ("Leads and manages the creative team", ["lead", "manage", "team", "staff", "oversee"]),
            ("Approves the designs and final products, making sure they meet the brief", ["approve", "sign off", "check", "meet the brief", "quality", "final say"]),
            ("Works with the client and presents ideas to them", ["client", "present", "pitch", "liaise"]),
        ], "Deciding the creative vision for the whole campaign, and approving the designs before they go to the client.",
              command="Identify", label="10(b)"),
        write("Use the client brief to answer the following question. Identify **one** purpose of the marketing campaign.", 1, [
            ("To promote Nova, raise awareness of it or persuade people to visit or book", ["promote", "awareness", "advertise", "persuade", "visit", "book", "wonder"]),
        ], "To promote the new planetarium and persuade people to visit.", quote=True, command="Identify", label="11(a)(i)", lead=NOVA_BRIEF),
        write("Identify **one** timescale for the marketing campaign.", 1, [
            ("Ready by March 2027, when schools can book, or Nova opening in March 2028", ["march 2027", "2027", "march 2028", "2028"]),
        ], "The campaign must be ready by March 2027.", quote=True, command="Identify", label="11(a)(ii)"),
        write("Identify **two** examples of content that must be included in the marketing campaign.", 2, [
            ("The full dome star shows", ["star show", "dome", "show"]),
            ("The hands on science galleries", ["gallery", "hands on", "science"]),
            ("The evening stargazing events", ["stargazing", "evening", "telescope"]),
            ("The café on the roof terrace or the gift shop", ["café", "cafe", "roof", "terrace", "gift shop", "shop"]),
        ], "The full dome star shows and the evening stargazing events.", quote=True, command="Identify", label="11(a)(iii)"),
        write("After reading the brief, the agency sends the client a questionnaire. Explain **one** way the questionnaire could help inform planning.", 2, [
            ("It gathers details the brief leaves out, such as the budget, the target audience or the house style", ["detail", "requirement", "budget", "audience", "house style", "colours", "logo", "clarify", "missing"]),
            ("So the plans and products meet the client's needs, and time is not wasted on work the client rejects", ["meet the brief", "meets", "needs", "waste", "reject", "accurate", "plan", "correct"]),
        ], "The brief does not give a budget or describe the target audience. The questionnaire can ask for both, so the agency plans a campaign it can afford and aims it at the right people, rather than wasting time on ideas the client would reject.",
              command="Explain", label="11(b)"),
        write("Explain **one** way the music used in the campaign's video advert could help the campaign achieve its purpose.", 2, [
            ("Music such as a slow, soaring orchestral or ambient piece", ["orchestra", "ambient", "slow", "soaring", "dramatic", "calm", "epic", "music", "score"]),
            ("Creates a sense of wonder and excitement about space, so people want to visit", ["wonder", "awe", "excite", "mood", "atmosphere", "emotion", "want to visit", "feel"]),
        ], "A slow orchestral score that builds as the camera moves through the stars creates a sense of awe, matching the brief's aim of wonder, so viewers feel they want to experience the dome for themselves.",
              command="Explain", label="11(c)"),
        write("Describe **one** way books or magazines could be used as secondary research sources.", 2, [
            ("Reading published books or magazines, such as astronomy or marketing magazines", ["read", "published", "book", "magazine", "article"]),
            ("To find information that someone else has collected, such as facts about space, visitor trends or examples of other campaigns", ["facts", "information", "statistic", "example", "trend", "ideas", "inspiration", "already", "other campaigns"]),
        ], "The team could read astronomy magazines to check facts for the campaign, or marketing magazines for examples of successful campaigns by other attractions.",
              command="Describe", label="11(d)"),
        write("When researching marketing campaigns, a flyer was found. Describe how the font type changes on the flyer.", 2, [
            ("The title is in a large, bold sans serif font, in capitals", ["sans serif", "bold", "capital", "title", "heading"]),
            ("The slogan is in an italic script font, and the event details are in a serif font", ["serif", "script", "handwrit", "italic", "cursive", "decorative", "different"]),
        ], "The title, SCIENCE AFTER DARK, is in a bold sans serif font in capitals. The slogan underneath changes to a flowing italic script font, and the date and times change again to a serif font.",
              command="Describe", label="12(a)", figure="!diagram exam-im-flyer"),
        write("Explain **one** reason why different font sizes are used on the flyer.", 2, [
            ("The event name is the largest text, so it is read first, and less important details are smaller", ["largest", "biggest", "large", "first", "hierarchy", "important", "stand out", "catch"]),
            ("So viewers take in the key information quickly, even at a glance or from a distance", ["quick", "glance", "distance", "notice", "attention", "easy to read"]),
        ], "The event name is by far the largest text, so it is the first thing anyone notices, even from a distance; the times and booking details are smaller because people only read them once they are interested.",
              command="Explain", label="12(b)"),
        write("Explain **one** way colour could be used on the flyer to emphasise information.", 2, [
            ("A bright contrasting colour, such as yellow on dark blue, behind or on key information like the price", ["contrast", "bright", "yellow", "gold", "highlight", "colour", "box", "background"]),
            ("So that information stands out from the rest of the flyer and is noticed first", ["stand out", "noticed", "draw", "eye", "attention", "first"]),
        ], "The ticket price sits in a bright yellow box that contrasts with the dark navy background, so it stands out and draws the reader's eye to it.",
              command="Explain", label="12(c)"),
        write("Nova has provided a physical mood board for the marketing campaign's creative director. Discuss the suitability of the physical mood board for use by the creative director.\n\nMarks will be awarded for:\n\n- suggesting changes that improve the physical mood board\n- explaining how the changes you suggest will improve the effectiveness of the physical mood board for the creative director.", 9, [
            ("Add a title stating the campaign and its theme, a sense of wonder", ["title", "heading", "name of the campaign", "theme"]),
            ("Add images of the three experiences: the star shows, the galleries and the stargazing", ["star show", "dome", "gallery", "stargazing", "experiences", "telescope"]),
            ("Remove the items that do not fit the brief, such as the beach photograph and the sale cutting", ["remove", "beach", "sale", "irrelevant", "not relevant", "unrelated", "take off"]),
            ("Add a colour palette with colour codes, such as deep blues and gold", ["colour", "palette", "swatch", "colour code"]),
            ("Add font and typography samples", ["font", "typography", "typeface", "lettering"]),
            ("Add textures or materials, such as a starry night texture", ["texture", "material", "fabric", "pattern"]),
            ("Add annotations explaining why each item was chosen", ["annotat", "label", "notes", "explain", "caption"]),
            ("Arrange the items clearly, without overlapping, so nothing is hidden", ["overlap", "arrange", "layout", "space", "clutter", "organis", "neat"]),
            ("These changes give the creative director a clear, accurate guide to the look and feel, so the team designs a campaign that matches the brief", ["look and feel", "guide", "clear", "consistent", "matches the brief", "understand", "team"]),
            ("A judgement: as it stands the mood board is not suitable", ["not suitable", "unsuitable", "not fit", "suitable", "judgement", "overall", "on balance", "in conclusion", "to conclude", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "As it stands the mood board is not suitable for the creative director. It has no title, so it does not say which campaign or theme it is for; a title such as Nova: a sense of wonder would make its purpose clear at a glance. Half of its images do not fit the brief: the beach at sunset and the magazine sale cutting suggest a holiday or a shop, so they should be removed before they mislead the design team. The board only hints at space through one planet and a note saying space??, and it shows the café, which is the least important content, so it should be given photographs of the three experiences the brief says must be the focus: the dome star shows, the hands on galleries and the evening stargazing. There is no colour palette, so swatches of deep blues, purples and starlight gold with their colour codes should be added, giving the creative director a palette the whole team can use consistently. Samples of fonts and textures, such as a starry night texture and a clean modern sans serif, would set the style of the text and the feel of the campaign. The items overlap, so the planet partly hides the beach, and they should be spread out with space between them, each with a short annotation explaining why it was chosen. With these changes the creative director would have a clear guide to the look and feel that matches the brief, and could brief the designers with confidence.",
              command="Discuss", label="13(a)", figure="!diagram exam-im-moodboard"),
        write("Identify **two** pieces of software that could be used to create a digital mood board.", 2, [
            ("Presentation software, such as PowerPoint or Google Slides", ["powerpoint", "slides", "keynote", "presentation"]),
            ("Image editing software, such as Photoshop or GIMP", ["photoshop", "gimp", "affinity", "image editing", "paint"]),
            ("Design or layout software, such as Canva, InDesign, Illustrator or Publisher", ["canva", "indesign", "illustrator", "publisher", "figma", "design"]),
            ("Online boards, such as Pinterest or Miro", ["pinterest", "miro", "padlet", "milanote"]),
            ("A word processor, such as Word", ["word", "word processor", "docs"]),
        ], "For example, Canva and Photoshop.", command="Identify", label="13(b)"),
        write("A mood board contains several images found online. Explain how a Creative Commons licence allows an image to be used.", 2, [
            ("The creator keeps the copyright but gives permission for others to use the image, often for free", ["permission", "allow", "free", "creator", "owner", "keeps"]),
            ("As long as the conditions of the licence are followed, such as crediting the creator or not using it commercially", ["condition", "credit", "attribut", "non commercial", "commercial", "share alike", "no derivatives", "follow"]),
        ], "With a Creative Commons licence the creator keeps the copyright but gives everyone permission to use the image, as long as they follow the licence's conditions, for example crediting the photographer or not using it for commercial purposes.",
              command="Explain", label="13(c)"),
        write("Explain **two** ways that an animator could contribute to the Nova marketing campaign.", 6, [
            ("Create an animated advert, such as a journey through the solar system", ["advert", "journey", "solar system", "planets", "fly through"]),
            ("Animate the Nova logo or title for the videos and the website", ["logo", "title", "ident", "intro"]),
            ("Make short animated posts or GIFs for social media", ["social media", "gif", "post", "short", "loop"]),
            ("Animation can show things that cannot be filmed, such as galaxies, bringing the sense of wonder to life", ["cannot be filmed", "impossible", "galaxy", "space", "wonder", "imagin"]),
            ("Movement catches the audience's attention more than still images, so more people notice the campaign", ["movement", "attention", "eye catching", "notice", "engag", "stand out"]),
            ("Animation can explain the science simply for school groups, encouraging bookings", ["explain", "simpl", "simply", "school", "educat", "book", "booking", "children"]),
        ], "The animator could create an animated advert that flies the viewer from Earth past the planets to a distant galaxy. Space cannot be filmed close up, so animation is the only way to show it, and it creates exactly the sense of wonder the brief asks for. The animator could also make short looping animations for social media, such as the Nova logo forming from stars; movement catches the eye as people scroll far more than a still image, so more people would notice the campaign and visit. Animations like these could also explain the science simply for school groups, encouraging teachers to book.",
              command="Explain", label="14"),
        write("A visualisation diagram for a flyer has been given to the graphic artist. Improve the effectiveness of the visualisation diagram for use by the graphic artist: describe the improvements you would make, and explain how each would help the graphic artist.\n\nMarks will be awarded for:\n\n- relevant components and conventions used\n- layout\n- annotations that explain how the improvements help the graphic artist in their role.", 9, [
            ("Add a title with the client, the product and its version or date", ["title", "client", "version", "date", "nova"]),
            ("State the size and orientation, such as A5 portrait", ["size", "a5", "a4", "dimension", "portrait", "orientation"]),
            ("Annotate the colour scheme with colour codes", ["colour", "hex", "cmyk", "rgb", "palette"]),
            ("Name the fonts and their sizes for the headings and the body text", ["font", "typeface", "typography", "point size"]),
            ("Describe each image, such as a photograph of the dome show", ["describe the image", "photograph", "image of", "which image", "star show", "picture of"]),
            ("Include all the content the brief needs: the three experiences, the opening date and how to book", ["content", "experiences", "date", "book", "opening", "gallery", "stargazing"]),
            ("Show the position of the logo", ["logo"]),
            ("Use clear labels and arrows linking each annotation to its element", ["label", "arrow", "annotat"]),
            ("Explain why each choice suits the audience and the sense of wonder", ["audience", "wonder", "reason", "justify", "justified", "justification"]),
            ("So the graphic artist knows exactly what to produce, without guessing or going back to the client", ["exactly", "guess", "clear", "understand", "accurate", "consistent", "without asking", "saves time"]),
        ], "I would add a title block giving the client, Nova, the product, a flyer, and a version number and date, so the graphic artist knows which design is current. The diagram should state the size, A5 portrait, so the artist sets up the document correctly. Each vague label needs replacing: big writing becomes the heading Nova: the night sky, up close, with its font named, a bold sans serif at 48 point, and the body font and size given too; picture becomes a description of the image, a photograph of the dome during a star show; and some info becomes the actual content the brief requires: the three experiences, the opening date and how schools can book. The colour scheme should be annotated with colour codes, a deep navy background with gold for the heading, so the colours match exactly when printed. The logo's position should be fixed rather than marked with a question mark. Every annotation should be linked to its element by an arrow and say why the choice was made, for example that the dark background suggests the night sky. With these changes the graphic artist can produce the flyer exactly as intended without guessing or going back to the client.",
              command="Improve", label="15(a)", figure="!diagram exam-im-vis"),
        write("Identify **two** pieces of hardware that could be used to create a visualisation diagram.", 2, [
            ("Pencil and paper", ["pencil", "pen", "paper"]),
            ("A computer or laptop", ["computer", "laptop", "pc"]),
            ("A graphics tablet and stylus, or a tablet", ["graphics tablet", "tablet", "stylus", "drawing pad"]),
            ("A scanner or camera, to turn a sketch into a digital file", ["scanner", "camera"]),
            ("A printer", ["printer"]),
        ], "For example, a graphics tablet with a stylus, and a computer.", command="Identify", label="15(b)"),
        write("Identify **one** online platform that could be used to distribute a digital version of the flyer.", 1, [
            ("A website, social media, email or an app", ["website", "web", "social media", "email", "app", "instagram", "facebook"]),
        ], "Nova's social media accounts.", command="Identify", label="15(c)"),
        write("Explain **one** advantage of using kiosks to distribute information at Nova.", 2, [
            ("Visitors can find information or book tickets for themselves, whenever the building is open", ["themselves", "self service", "book", "touch", "interactive", "find information", "any time"]),
            ("So queues are shorter and fewer staff are needed, and the information can be updated instantly", ["queue", "staff", "wait", "updated", "instantly", "quick", "busy"]),
        ], "Visitors can use a touch screen kiosk in the entrance hall to check show times and book themselves onto a show, so queues at the desk are shorter and fewer staff are needed at busy times.",
              command="Explain", label="15(d)"),
        write("The campaign will include video filmed during a science lesson in a school. Explain **one** action needed before the filming can take place.", 2, [
            ("Get signed release forms from everyone who can be identified in the video", ["release", "consent", "permission", "signed", "agree"]),
            ("Parents or guardians must sign for pupils under 18, and the school must give permission to film on its premises", ["parent", "guardian", "under 18", "school", "premises", "location"]),
        ], "Every pupil who can be identified needs a signed release form, and because the pupils are under 18 their parents or guardians must sign it, so the footage can legally be used in the campaign.",
              command="Explain", label="16(a)"),
        write("Explain **one** property of raster static image file formats, such as JPG.", 2, [
            ("A raster image is made of a grid of pixels, each with its own colour", ["pixel", "grid", "dot"]),
            ("So it becomes pixelated or blurred when enlarged, although it can store detailed photographs", ["pixelat", "blur", "enlarg", "scale", "zoom", "photograph", "detail", "large file"]),
        ], "A raster image is a grid of pixels, so when it is enlarged beyond its resolution the pixels become visible and the image looks blocky.",
              command="Explain", label="16(b)"),
    ],
)


# ===================================================================== Paper E

SERIES = ("A new TV series, Byte Size History, is being made about the history of computing, from Ada Lovelace to the "
          "first home computers. The target audience is 14 to 16 year olds, and the series aims to help them with their "
          "GCSE Computer Science exams. Each episode will be 30 minutes long and combine live action, animation and "
          "interactive quizzes.")

SCRIPT_E = """A script has been created for the opening sequence of episode 3.

**Byte Size History, episode 3: The first program. Opening sequence.**

**SCENE 1. INTERIOR. A VICTORIAN STUDY, LONDON. NIGHT.**

WIDE SHOT: a candlelit room. The desk is piled high with papers and drawings of gears.

ADA LOVELACE, aged 27, sits at the desk. She dips her pen in the ink and writes quickly.

CLOSE UP: Ada's handwriting, a column of numbers under the heading Note G.

**ADA (VOICE OVER):** If the engine can work with numbers, why not with music, or with pictures?

SPECIAL EFFECT: the numbers lift off the page and glow, turning into the moving gears of a great machine.

SOUND: the steady ticking of a clock, growing louder.

Ada stands, walks to the window and looks down at the gas lamps in the street below.

CUT TO:

**SCENE 2. EXTERIOR. A LONDON STREET. NIGHT.**

TRACKING SHOT: following a horse drawn carriage through the fog."""

R093_E = Paper(
    slug="r093-paper-e",
    title="Creative iMedia R093 Paper E: Creative iMedia in the Media Industry",
    course="Creative iMedia", board="OCR", code="R093",
    minutes=90, marks=70, accent=ACC, spec="R093", full=True,
    blurb="A full length R093 paper following the June 2026 paper. Section A: ten marks of short questions, including a flow chart. Section B: a TV series about the history of computing, with a poster to analyse, a script to read, a storyboard to improve and a wireframe to discuss.",
    calculator="You do not need a calculator.",
    instructions=[LEVELS, DRAW],
    questions=[
        # ---------------------------------------------------- Section A
        tick("Which media product is interactive? Tick (✓) one box.", ["Comic", "*Video game", "Film poster", "Radio advert"],
             "A video game responds to what the player does. The others are read, seen or heard but do not respond.",
             label="1", section="Section A", section_note=NOTE_A),
        ans("Complete the sentence by writing one of the words from the list in the space.\n\n*Client, Purpose, Style*\n\n............ is the reason a media product is made, such as to inform, educate or entertain.",
            ["purpose"], model="Purpose.", width=12, label="2"),
        write("Identify **one** secondary research source.", 1, [
            ("A source of information someone else has already collected, such as books, magazines, websites, newspapers, journals or published statistics",
             ["book", "magazine", "website", "internet", "newspaper", "journal", "statistic", "census", "report", "documentary", "article", "online"]),
        ], "A published book on the subject.", command="Identify", label="3"),
        tick("A horror film trailer uses a slow, high pitched violin note. What does this sound suggest to the audience? Tick (✓) one box.",
             ["That the film is a comedy", "*That something frightening is about to happen", "That the film is set in the past",
              "That the characters are happy"],
             "A slow, high, thin note builds tension, so the audience expects something frightening.", label="4"),
        ans("Which phase of a workplan includes the tasks of editing, adding effects and exporting the final product?",
            ["post production", "post-production", "postproduction", "the post production phase"], model="Post production.", width=16, label="5"),
        boxes("Identify the components of the flow chart labelled A and B.",
              [("A", ["input/output", "input", "output", "input output", "input or output", "data", "parallelogram"]),
               ("B", ["decision", "decision box", "condition", "diamond", "selection"])],
              model="A is an input or output, shown as a parallelogram. B is a decision, shown as a diamond, with one path for each answer.",
              figure="!diagram exam-im-flowchart", label="6"),
        write("Identify **one** physical media used to distribute a film.", 1, [
            ("A DVD, a Blu ray disc, a USB memory stick or a film reel", ["dvd", "blu", "bluray", "blu-ray", "usb", "memory stick", "film reel", "reel", "disc", "disk", "vhs"]),
        ], "A DVD.", command="Identify", label="7"),
        write("Identify **two** file formats that could be used for audio files.", 2, [
            ("MP3", ["mp3"]), ("WAV", ["wav"]), ("AAC", ["aac", "m4a"]), ("FLAC", ["flac"]), ("OGG", ["ogg"]), ("AIFF", ["aiff", "aif"]),
            ("WMA", ["wma"]),
        ], "MP3 and WAV.", command="Identify", label="8"),

        # ---------------------------------------------------- Section B
        write("Identify **two** examples of audio visual media products that could be used on the internet to promote the series.", 2, [
            ("A trailer", ["trailer"]),
            ("Short clips or highlights", ["clip", "highlight", "short", "teaser", "sneak peek"]),
            ("A behind the scenes video or interviews with the cast", ["behind the scenes", "interview", "making of", "cast"]),
            ("An animation", ["animation", "animated"]),
            ("A live stream or a video on social media", ["live stream", "livestream", "stream", "social media", "youtube", "tiktok", "reel", "vlog"]),
        ], "A trailer for the series, and short clips of the animations posted on social media.",
              command="Identify", label="9(a)", section="Section B", section_note=NOTE_B, lead=SERIES),
        write("Explain **one** responsibility of a camera operator.", 2, [
            ("Sets up and operates the camera to film each shot", ["film", "operate", "record", "shoot", "set up", "camera"]),
            ("Following the storyboard and the director's instructions, framing each shot and keeping it in focus", ["storyboard", "director", "frame", "framing", "focus", "angle", "composition"]),
        ], "A camera operator films each shot, framing it and keeping it in focus as the storyboard and the director require, so the editor has the footage needed.",
              command="Explain", label="9(b)"),
        write("Explain **one** responsibility of a director.", 2, [
            ("Directs the actors and the crew during filming", ["direct", "actors", "crew", "instruct", "instruction", "tell"]),
            ("Makes the creative decisions about how each scene is filmed, so the episode matches the script and the vision for the series", ["creative", "vision", "decide", "how scenes", "script", "approve", "style", "interpret"]),
        ], "The director tells the actors and the crew what to do on set, deciding how each scene is performed and filmed so that the episode matches the script and the vision for the series.",
              command="Explain", label="9(c)"),
        write("During research for the series, a poster for a museum exhibition was found. What is the purpose of the poster?", 1, [
            ("To promote the exhibition, or to inform people about it and persuade them to visit", ["promote", "advertise", "inform", "persuade", "visit", "attract", "awareness"]),
        ], "To promote the new codebreaking exhibition and persuade people to visit it.",
              command="State", label="10(a)", figure="!diagram exam-im-poster"),
        write("Describe **one** way typography has been used to meet the purpose of the poster.", 2, [
            ("The title is in huge, bold capitals in a typewriter style font", ["large", "bold", "capital", "typewriter", "monospace", "title", "heading", "huge"]),
            ("It catches attention and suggests secret wartime codes and documents, making people curious to visit", ["attention", "stand out", "secret", "code", "wartime", "theme", "curious", "visit", "notice"]),
        ], "The title CRACK THE CODE is in huge bold capitals in a typewriter style font, which looks like a secret wartime document. It grabs attention and suits the theme, making people curious enough to visit.",
              command="Describe", label="10(b)"),
        write("Describe **one** way imagery has been used to meet the purpose of the poster.", 2, [
            ("An image of a codebreaking machine with rotor wheels and letter keys, or a TOP SECRET stamp", ["machine", "rotor", "wheel", "keys", "image", "picture", "stamp", "top secret"]),
            ("It shows what visitors will see and creates mystery, attracting people to the exhibition", ["mystery", "intrigue", "curious", "will see", "interest", "visit", "exhibition", "attract", "secret"]),
        ], "The centre of the poster shows a codebreaking machine with rotor wheels, stamped TOP SECRET. It shows the kind of object visitors will see and adds a sense of mystery that attracts them to the exhibition.",
              command="Describe", label="10(c)"),
        write("Explain **one** way the museum could legally use a photograph of a real wartime codebreaking machine on the poster.", 2, [
            ("A legal way: get permission or buy a licence from the copyright owner, use a photograph that is in the public domain or has a Creative Commons licence, or take its own photograph", ["permission", "licence", "license", "buy", "pay", "owner", "photographer", "archive", "public domain", "expired", "creative commons", "own photograph", "take its own"]),
            ("Explained: the copyright owner has agreed to this use, or the licence conditions, such as giving credit, are followed, so the copyright is not infringed", ["as the licence allows", "licence allows", "license allows", "only as", "conditions", "credit", "agreed", "agrees", "allowed", "allows", "infring", "not breach", "not break", "owns the copyright", "own the copyright"]),
        ], "The photograph is protected by copyright, so the museum must ask the photographer or the archive that owns it for permission, usually by buying a licence, and use it only as the licence allows.",
              command="Explain", label="10(d)"),
        write("Use the script to answer the following questions. Identify **one** location.", 1, [
            ("A Victorian study in London, or a London street", ["study", "victorian", "london", "street", "room"]),
        ], "A Victorian study in London.", quote=True, command="Identify", label="11(a)(i)", lead=SCRIPT_E),
        write("Identify **one** camera shot.", 1, [
            ("A wide shot, a close up or a tracking shot", ["wide shot", "close up", "tracking shot", "wide", "close", "tracking"]),
        ], "A close up of Ada's handwriting.", quote=True, command="Identify", label="11(a)(ii)"),
        write("Identify **one** special effect.", 1, [
            ("The numbers lifting off the page, glowing and turning into moving gears", ["numbers", "glow", "lift", "gears", "float", "machine"]),
        ], "The numbers lift off the page, glow and turn into the gears of a machine.", quote=True, command="Identify", label="11(a)(iii)"),
        write("Identify **one** example of stage direction.", 1, [
            ("Ada dips her pen in the ink and writes quickly, or stands, walks to the window and looks down at the street", ["dips", "pen", "writes", "stands", "walks", "window", "looks", "sits"]),
        ], "Ada stands, walks to the window and looks down at the gas lamps in the street below.", quote=True, command="Identify", label="11(a)(iv)"),
        write("Explain **one** reason why a risk assessment must be carried out before filming scene 1.", 2, [
            ("To identify hazards, such as the lit candles, a fire risk, or trailing cables in a dark room", ["hazard", "candle", "fire", "cable", "dark", "trip", "risk", "danger"]),
            ("So precautions can be put in place to keep the cast and crew safe, as the law requires", ["precaution", "safe", "safety", "injur", "law", "legal", "reduce", "prevent", "insurance"]),
        ], "Scene 1 is filmed in a dark room lit by real candles, which are a fire risk. A risk assessment identifies hazards like this in advance so that precautions, such as having a fire extinguisher on set and keeping the candles away from the papers, keep the cast and crew safe.",
              command="Explain", label="11(b)"),
        write("Explain **two** ways the characteristics of the target audience could influence the planning and production of the new series.", 6, [
            ("Their age: content and language must suit 14 to 16 year olds, with a suitable age rating", ["age", "rating", "suitable", "12", "teen", "language"]),
            ("A pace and style they relate to, such as short sections, modern references and presenters close to their age", ["short", "pace", "relate", "young presenter", "modern", "engag", "attention", "fast"]),
            ("Their need to revise for GCSE: content matched to the specification, with key terms and exam style questions", ["gcse", "exam", "specification", "revise", "key terms", "questions", "syllabus", "curriculum"]),
            ("Interactive quizzes and animations to explain difficult ideas, such as binary or algorithms", ["quiz", "interactive", "animation", "explain", "binary", "algorithm"]),
            ("How they watch: on phones and laptops, so episodes are available online and as short clips", ["phone", "online", "stream", "clips", "social media", "youtube", "mobile", "device"]),
            ("So students stay interested, learn more and do better in their exams", ["interest", "better", "grades", "effective", "learn", "remember", "results"]),
        ], "First, the audience is revising for GCSE Computer Science, so each episode must be planned around the specification: the script should use the exact key terms the exam uses and end with exam style questions in the interactive quiz, so watching it really helps them in the exam. Second, 14 to 16 year olds lose interest quickly in long explanations, so the production should use language that suits their age, keep sections short and fast paced, use animation to make difficult ideas such as binary visual, and use presenters they can relate to. They mostly watch on phones, so each episode should also be released online and cut into short clips for social media, keeping them engaged and making them more likely to keep watching.",
              command="Explain", label="12"),
        write("A Gantt chart is created when planning the new series. Identify **two** components of a Gantt chart.", 2, [
            ("The tasks, listed down the side", ["task", "activity"]),
            ("A timeline or dates across the top", ["timeline", "dates", "time scale", "timescale", "weeks", "days"]),
            ("Bars showing when each task starts and how long it takes", ["bar", "duration", "how long", "start"]),
            ("Milestones", ["milestone"]),
            ("Dependencies between tasks, or contingency time", ["depend", "contingency", "order", "link"]),
        ], "The list of tasks down the side, and bars against a timeline showing when each task starts and how long it lasts.",
              command="Identify", label="13"),
        write("A storyboard is created for the start of episode 1. Improve the effectiveness of the storyboard for use by a video editor: describe the improvements you would make, and explain how each would help the video editor.\n\nMarks will be awarded for:\n\n- relevant components and conventions used\n- layout\n- annotations that explain how the improvements help the video editor in their role.", 9, [
            ("Add a title block: the series, episode 1, the opening sequence, a version number and the date", ["title", "episode", "version", "date", "page"]),
            ("Number every shot or scene clearly, in order", ["number", "order", "sequence", "scene number"]),
            ("Give the shot type for each frame, such as wide shot or close up", ["shot type", "wide shot", "close up", "mid shot", "long shot", "shot size"]),
            ("Give the camera angle or movement", ["angle", "movement", "pan", "zoom", "track", "tilt", "static"]),
            ("Give the duration of each shot, adding up to the length of the sequence", ["duration", "timing", "seconds", "how long", "length"]),
            ("Give the transition between frames, such as a cut or a fade", ["transition", "cut", "fade", "dissolve", "wipe"]),
            ("Add the audio for each frame: speech, music and sound effects", ["audio", "sound", "music", "speech", "dialogue", "voice over", "effects"]),
            ("Show whether each frame is live action or animation, and its location and lighting", ["live action", "animation", "location", "lighting", "source"]),
            ("Replace vague captions such as Animation bit with precise descriptions of what happens", ["vague", "precise", "describe", "detail", "caption", "clear"]),
            ("So the editor can assemble the sequence correctly, to time, without guessing", ["assemble", "edit", "to time", "guess", "correct", "accurate", "sync", "clear"]),
        ], "The storyboard needs a title block giving the series, Byte Size History, episode 1, the opening sequence, a version number and the date, so the video editor knows exactly which plan to follow. Each frame should be numbered as a shot, with a clear description in place of the vague captions: Start should say what the classroom shot shows, and Animation bit should describe the binary numbers flying across the screen and say that this frame comes from the animator's file, not the filmed footage. Under every frame I would add the shot type, such as a wide shot of the classroom and a close up of the presenter, the camera movement, and the duration in seconds, adding up to the length of the opening sequence, so the editor can cut each shot to time. The transition between frames, for example a cut from the classroom to the presenter and a fade into the title, tells the editor which effect to apply. The audio for each frame, the presenter's lines, the music and any sound effects, lets the editor sync the sound to the pictures. Laid out with the same fields under every frame, the storyboard would let the editor assemble the sequence correctly without guessing.",
              command="Improve", label="14(a)", figure="!diagram exam-im-storyboard"),
        write("Describe **one** way camera movement could be used to create impact in the live action scenes.", 2, [
            ("A movement such as a slow zoom or track in towards a character, or a pan across the machine", ["zoom", "track", "dolly", "push in", "pan", "tilt", "crane", "handheld", "movement"]),
            ("Which builds tension or draws attention to an important moment or detail", ["tension", "drama", "attention", "important", "reveal", "focus", "emotion", "impact"]),
        ], "A slow track in towards Ada as she realises what the engine could do draws the audience's attention to her face and makes the moment feel important.",
              command="Describe", label="14(b)"),
        write("Describe **one** way sound effects could be used in the animation.", 2, [
            ("Sounds that match the action, such as gears whirring or an early computer beeping", ["whir", "whirr", "whirring", "click", "beep", "gears", "machine", "match", "action"]),
            ("Which make the animation more realistic and engaging, or signal a change of scene or a correct quiz answer", ["realistic", "believ", "engag", "immersive", "signal", "attention", "correct", "atmosphere"]),
        ], "The clicking and whirring of gears can be added as the machine turns, which makes the animated machine feel real and keeps viewers engaged.",
              command="Describe", label="14(c)"),
        write("Identify **two** file formats that could be used for an animation.", 2, [
            ("MP4", ["mp4"]), ("MOV", ["mov"]), ("AVI", ["avi"]), ("GIF", ["gif"]), ("WMV", ["wmv"]), ("MKV", ["mkv"]),
            ("WebM", ["webm"]),
        ], "MP4 and MOV.", command="Identify", label="14(d)"),
        write("Explain **one** way frame rate affects the file size of an animation.", 2, [
            ("A higher frame rate stores more frames every second", ["more frames", "frames per second", "fps", "higher frame rate"]),
            ("So the file is larger and takes longer to download or stream, although the movement is smoother", ["larger", "bigger", "file size", "longer", "download", "stream", "smoother"]),
        ], "At 50 frames per second the animation stores twice as many frames as at 25, so the file is roughly twice as large and takes longer to download, although the movement looks smoother.",
              command="Explain", label="14(e)"),
        ans("Which organisation regulates television and radio broadcasting in the UK?",
            ["ofcom", "the office of communications", "office of communications"], model="Ofcom.", width=12, label="14(f)"),
        write("A wireframe is produced showing the opening title credits for the series. The wireframe will be used by a graphic artist to create the title credits. Discuss the suitability of the wireframe for use by the graphic artist.\n\nMarks will be awarded for:\n\n- suggested changes that improve the wireframe\n- explaining how the changes you suggest will improve the effectiveness of the wireframe for the graphic artist.", 9, [
            ("Add a title saying which screen and product it is, with a version and date", ["title", "which screen", "version", "date"]),
            ("State the aspect ratio or dimensions, such as 16:9 at 1920 by 1080, and the safe area", ["16:9", "aspect", "1920", "1080", "dimension", "resolution", "safe area"]),
            ("Replace TITLE? with the actual title, Byte Size History, and its font, size and colour", ["byte size history", "actual title", "font", "typeface", "size"]),
            ("Describe the picture, such as an animated Victorian machine or a portrait of Ada Lovelace", ["describe the picture", "image of", "machine", "portrait", "ada", "which image"]),
            ("Give the colour scheme with colour codes", ["colour", "hex", "palette", "rgb"]),
            ("List the names and roles in the credits, in order", ["names", "roles", "credits", "presenter", "list"]),
            ("Add timings and animation notes: when each element appears and how it moves", ["timing", "seconds", "animat", "appears", "moves", "fade", "transition"]),
            ("Annotate the music cue: its style and when it starts", ["music", "cue", "soundtrack", "starts"]),
            ("Explain how each choice suits 14 to 16 year olds", ["audience", "14 to 16", "teen", "appeal", "suit"]),
            ("A judgement: as it stands it is not suitable, but with these changes the artist could create the credits without guessing", ["not suitable", "unsuitable", "suitable", "guess", "judgement", "overall", "on balance", "in conclusion", "to conclude", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "As it stands the wireframe is not suitable for the graphic artist, because almost everything on it is vague. It does not say which screen it is or give a version or date, so a title block is needed. It gives no size, so it should state 16:9 at 1920 by 1080 pixels and mark the safe area, so nothing important is cut off on a television. TITLE? should be replaced by the real title, Byte Size History, with its font, size and colour, for example a bold modern sans serif in white with a glowing outline, so the artist sets the text exactly as intended. The crossed box labelled picture should say what the image is, such as an animated Victorian calculating machine whose gears turn, and the names box should list the actual credits in order. Because title credits move, the wireframe needs timings and animation notes: when each element appears, how it enters and how long it stays on screen, and the note music somewhere? should become a clear cue saying which track starts when, so the artist can time the animation to it. A colour scheme with colour codes would keep the credits consistent with the rest of the series. Annotating why each choice appeals to 14 to 16 year olds would help the artist understand the intent. With these changes the artist could create the credits correctly first time.",
              command="Discuss", label="15(a)", figure="!diagram exam-im-wireframe"),
        write("Identify **two** pieces of software that could be used to create a wireframe.", 2, [
            ("Figma or Adobe XD", ["figma", "xd", "sketch", "balsamiq"]),
            ("Graphics software, such as Photoshop, Illustrator or Canva", ["photoshop", "illustrator", "canva", "gimp", "affinity"]),
            ("Presentation or office software, such as PowerPoint or Word", ["powerpoint", "word", "slides", "publisher", "keynote"]),
            ("Diagramming software, such as Visio, draw.io or Lucidchart", ["visio", "draw.io", "drawio", "lucidchart", "miro"]),
        ], "For example, Figma and PowerPoint.", command="Identify", label="15(b)"),
        write("Explain **one** way a games programmer could contribute to the series' interactive quizzes.", 2, [
            ("Writes the code that makes the quizzes work, such as checking answers and keeping scores", ["code", "program", "checking answers", "score", "logic", "functionality", "interactive"]),
            ("And tests it and fixes bugs so the quizzes work on phones and laptops, keeping viewers engaged", ["test", "bug", "fix", "device", "phone", "work", "engag", "smooth"]),
        ], "A games programmer writes the code that runs each quiz, checking the viewer's answers and keeping their score, and tests it on phones and laptops so it works smoothly and keeps viewers engaged.",
              command="Explain", label="16(a)"),
        write("Explain how bit depth affects the quality of recorded audio.", 2, [
            ("Bit depth is the number of bits used to store each sample", ["bits", "each sample", "per sample"]),
            ("A higher bit depth records more possible amplitude levels, so the sound is more accurate, with a wider dynamic range and less noise, although the file is larger", ["more levels", "amplitude", "accurate", "dynamic range", "noise", "detail", "better quality", "higher quality", "larger file"]),
        ], "Bit depth is the number of bits stored for each sample. A higher bit depth can record many more amplitude levels, so the recording is closer to the original sound, with less background noise, although the file is larger.",
              command="Explain", label="16(b)"),
    ],
)


# ===================================================================== Paper F

WILDSIDE = ("Wildside is a wildlife rescue charity that cares for injured hedgehogs, owls and foxes. It is running a "
            "fundraising campaign that will include a 30 second radio advert, social media posts and a donation page on "
            "its website.")

WILDSIDE_BRIEF = """**Client brief from Wildside**

We want a fundraising campaign that moves people to donate to our new animal hospital.

The campaign must show the animals we rescue and the volunteers who care for them, and it must make clear what a donation achieves: £10 feeds a hedgehog for a week. It is aimed at adults aged 25 to 45 who live within 20 miles of our centre.

We need to raise £20,000 by the end of June 2027, so the campaign must start by 1 March 2027. The budget for the campaign is £3,000."""

SCRIPT_F = """A script has been written for the 30 second radio advert.

**Radio advert, Wildside**

Someone: Every night, injured animals are brought to our door.

(sound of an animal)

Someone: Hedgehogs, owls, foxes. We look after them all.

(music plays)

Someone: But we have run out of room. We need a new hospital.

Please give what you can. Thank you."""

R093_F = Paper(
    slug="r093-paper-f",
    title="Creative iMedia R093 Paper F: Creative iMedia in the Media Industry",
    course="Creative iMedia", board="OCR", code="R093",
    minutes=90, marks=70, accent=ACC, spec="R093", full=True,
    blurb="A full length R093 paper following the January and June 2026 papers. Section A: ten marks of short questions. Section B: a fundraising campaign for a wildlife charity, with a social media post to analyse, a mind map to discuss and a radio script to improve.",
    calculator="You do not need a calculator.",
    instructions=[LEVELS, DRAW],
    questions=[
        # ---------------------------------------------------- Section A
        write("Identify **two** examples of new media sectors.", 2, [
            ("Computer games", ["game"]),
            ("Interactive media", ["interactive"]),
            ("The internet or the web", ["internet", "web", "online"]),
            ("Digital imaging and graphics", ["digital imaging", "graphics", "digital image"]),
            ("Social media or apps", ["social media", "app"]),
        ], "Computer games and the internet.", command="Identify", label="1", section="Section A", section_note=NOTE_A),
        tick("Which is a creative job role? Tick (✓) one box.", ["Camera operator", "*Copywriter", "Games programmer", "Campaign manager"],
             "A copywriter writes the words for a product, a creative role. Camera operators and games programmers are technical roles, and a campaign manager is a senior role.",
             label="2"),
        write("Identify **one** primary research method.", 1, [
            ("A questionnaire or survey, an interview, a focus group, an observation or a field trial", ["questionnaire", "survey", "interview", "focus group", "observ", "field trial", "test", "poll"]),
        ], "A focus group.", command="Identify", label="3"),
        tick("A heart symbol on a charity advert is an example of which type of media code? Tick (✓) one box.",
             ["Audio", "*Symbolic", "Technical", "Written"],
             "A heart stands for love and care, a meaning the audience recognises: a symbolic code.", label="4"),
        ans("Complete the sentence by writing one of the words from the list in the space.\n\n*critical path, Gantt chart, workflow*\n\nA ............ shows the tasks of a project as bars against a timeline.",
            ["Gantt chart", "gantt", "gantt charts"], model="Gantt chart.", width=14, label="5"),
        write("Identify **two** components of a storyboard.", 2, [
            ("Frames or panels showing each shot", ["frame", "panel", "drawing", "sketch", "image"]),
            ("The shot type or camera angle", ["shot type", "shot", "angle", "camera"]),
            ("Camera movement", ["movement", "pan", "zoom", "track"]),
            ("The duration or timing of each shot", ["duration", "timing", "seconds", "length"]),
            ("Transitions", ["transition", "cut", "fade"]),
            ("Audio, dialogue or sound effects", ["audio", "sound", "dialogue", "music", "speech"]),
            ("Lighting, location or scene numbers", ["lighting", "location", "scene"]),
        ], "Frames showing each shot, and the duration of each shot.", command="Identify", label="6"),
        write("Identify **one** online platform used to distribute podcasts.", 1, [
            ("A streaming service or podcast app, such as Spotify, Apple Podcasts or YouTube, or a website", ["streaming", "spotify", "apple", "podcast app", "soundcloud", "website", "youtube", "audible", "app", "amazon"]),
        ], "A streaming service such as Spotify.", command="Identify", label="7"),
        write("Identify **one** property of lossless compression.", 1, [
            ("No data is lost, so the original quality is kept and the file can be restored exactly", ["no data", "not lost", "original", "quality", "restored", "exactly", "nothing is lost"]),
        ], "No data is lost, so the original can be restored exactly.", command="Identify", label="8"),

        # ---------------------------------------------------- Section B
        write("Identify **three** traditional media products that could be used in the fundraising campaign.", 3, [
            ("A radio advert", ["radio"]),
            ("A newspaper advert or article", ["newspaper"]),
            ("Leaflets or flyers", ["leaflet", "flyer"]),
            ("Posters or billboards", ["poster", "billboard"]),
            ("A television advert", ["television", "tv"]),
            ("A magazine advert or article", ["magazine"]),
            ("Letters sent by post", ["letter", "post", "mail"]),
        ], "A radio advert, a local newspaper advert and leaflets.", quote=True, command="Identify", label="9",
              section="Section B", section_note=NOTE_B, lead=WILDSIDE),
        write("Describe **one** responsibility of a campaign manager.", 2, [
            ("Plans and manages the whole campaign: the schedule, the budget and the team", ["plan", "manage", "schedule", "budget", "team", "organis", "whole campaign"]),
            ("Making sure the campaign meets its aims on time and within budget, and measuring its success", ["on time", "within budget", "aims", "meets", "success", "measure", "results", "deadline"]),
        ], "A campaign manager plans and runs the whole campaign, scheduling the radio advert, posts and web page and controlling the £3,000 budget, so it starts on time and raises the money it is meant to.",
              command="Describe", label="10(a)"),
        write("Identify **two** responsibilities of a web designer.", 2, [
            ("Designs the layout and look of the donation page", ["layout", "look", "design", "visual", "page"]),
            ("Makes the page easy to use and navigate", ["easy to use", "navigat", "usable", "usability", "user friendly", "simple"]),
            ("Makes sure it works on phones and other devices", ["phone", "mobile", "device", "responsive"]),
            ("Makes it accessible to all users", ["accessible", "accessibility", "screen reader", "disabled", "disability", "impair", "impairment"]),
            ("Matches the charity's colours, fonts and branding", ["colour", "font", "brand", "house style", "logo"]),
        ], "Designing the layout of the donation page, and making sure it is easy to use on a phone.",
              command="Identify", label="10(b)"),
        write("Use the client brief to answer the following question. Identify **one** purpose of the campaign.", 1, [
            ("To raise money or persuade people to donate to the new animal hospital", ["raise", "money", "donat", "fund", "persuade", "£20,000", "20,000", "hospital"]),
        ], "To persuade people to donate towards the new animal hospital.", quote=True, command="Identify", label="11(a)(i)", lead=WILDSIDE_BRIEF),
        write("Identify **one** constraint on the campaign.", 1, [
            ("The budget of £3,000, or the deadlines: starting by 1 March 2027 and raising the money by the end of June 2027", ["3,000", "3000", "budget", "1 march", "march 2027", "june 2027", "deadline", "start by"]),
        ], "The budget of £3,000.", quote=True, command="Identify", label="11(a)(ii)"),
        write("Identify **two** examples of content that must be included in the campaign.", 2, [
            ("The animals the charity rescues", ["animal", "hedgehog", "owl", "fox", "rescue"]),
            ("The volunteers who care for them", ["volunteer"]),
            ("What a donation achieves: £10 feeds a hedgehog for a week", ["£10", "10", "feeds", "a week", "what a donation", "achieves"]),
        ], "The animals the charity rescues, and what a donation achieves: £10 feeds a hedgehog for a week.",
              quote=True, command="Identify", label="11(a)(iii)"),
        write("Explain **one** way a focus group of local residents could help inform the planning of the campaign.", 2, [
            ("The group can say which ideas, images or messages would persuade them to donate, and why", ["opinion", "ideas", "images", "message", "persuade", "feedback", "views", "what they think"]),
            ("So the campaign is aimed at what the target audience actually responds to, and money is not wasted on ideas that would not work", ["target audience", "responds", "effective", "waste", "budget", "work", "aimed", "better"]),
        ], "A focus group of local adults aged 25 to 45 could be shown draft ideas, such as the owl photograph or the line about feeding a hedgehog, and say which would make them donate and why, so the charity spends its small budget on the messages that work.",
              command="Explain", label="11(b)"),
        write("Explain **one** way the voice used in the radio advert could help the campaign achieve its purpose.", 2, [
            ("A warm, sincere and calm voice, perhaps one of the charity's own volunteers", ["warm", "sincere", "calm", "gentle", "genuine", "volunteer", "real", "emotional", "soft", "local accent"]),
            ("Which builds trust and sympathy, so listeners feel moved to donate", ["trust", "sympathy", "empathy", "moved", "donate", "believ", "emotion", "care"]),
        ], "Using one of the charity's own volunteers, speaking warmly and sincerely, makes the appeal sound genuine rather than like an advert, so listeners trust it and are more likely to donate.",
              command="Explain", label="11(c)"),
        write("Describe **one** way records of past donations could be used as secondary research.", 2, [
            ("Looking at the charity's records of earlier appeals: who gave, how much and when", ["records", "who gave", "how much", "previous", "past", "earlier"]),
            ("To find out which kinds of appeal or times of year raised most, and who to target", ["most", "best", "which appeal", "time of year", "target", "trend", "successful"]),
        ], "The charity could look back at the records of its earlier appeals to see which raised the most and which age groups gave, so it can aim the new campaign at the people most likely to donate.",
              command="Describe", label="11(d)"),
        write("When researching fundraising campaigns, a social media post by another charity was found. Describe how colour has been used in the post.", 2, [
            ("Warm, natural colours, such as the browns and pale yellow of the owl photograph", ["warm", "brown", "yellow", "natural", "orange", "earthy"]),
            ("A bright orange button that contrasts with the white background, so it stands out", ["orange", "button", "contrast", "stand out", "bright", "donate"]),
        ], "The photograph uses warm browns and a pale yellow background, which feel gentle and natural, while the Donate button is bright orange, contrasting with the white card so it stands out.",
              command="Describe", label="12(a)", figure="!diagram exam-im-post"),
        write("Explain **one** reason why the post uses a close up photograph of the owl looking at the camera.", 2, [
            ("The owl looks straight at the viewer, filling the frame", ["look", "eyes", "eye contact", "straight", "close up", "fills"]),
            ("Which creates an emotional connection, so viewers feel sympathy for the animal and want to help", ["emotion", "connection", "sympathy", "empathy", "care", "help", "donate", "feel"]),
        ], "The owl fills the frame and looks straight at the viewer, which creates an emotional connection, as if it is asking for help, so people feel sympathy and are more likely to donate.",
              command="Explain", label="12(b)"),
        write("Explain **one** way the layout of the post helps users to donate.", 2, [
            ("A large Donate button sits at the bottom, after the story and the photograph", ["button", "bottom", "end", "after", "large", "donate"]),
            ("So once users have read the story, the next step is obvious and takes one tap", ["obvious", "one tap", "one click", "easy", "quick", "next step", "call to action"]),
        ], "The short story and the photograph come first, and the large Donate £5 now button sits at the bottom right, so once users have been moved by the story the way to help is obvious and takes one tap.",
              command="Explain", label="12(c)"),
        write("The campaign manager has produced a mind map to plan the campaign. Discuss the suitability of the mind map for planning the campaign.\n\nMarks will be awarded for:\n\n- suggesting changes that improve the mind map\n- explaining how the changes you suggest will improve the effectiveness of the mind map for the campaign team.", 9, [
            ("Make the central idea specific: the campaign's aim, raising £20,000 for the new hospital", ["central", "specific", "aim", "20,000", "hospital", "middle"]),
            ("Add a branch for the target audience: adults aged 25 to 45 within 20 miles", ["audience", "25 to 45", "adults", "20 miles"]),
            ("Add branches for the budget and the timescale", ["budget", "3,000", "timescale", "deadline", "march", "june"]),
            ("Add the content the brief requires: the animals, the volunteers and what £10 achieves", ["content", "animals", "volunteer", "£10", "hedgehog"]),
            ("Add sub branches to each product, such as script, voice and music for the radio advert", ["sub branch", "sub branches", "script", "voice", "music", "expand", "detail", "more branches"]),
            ("Replace vague entries such as money? with clear words", ["vague", "money?", "question mark", "clear", "specific"]),
            ("Use colours or icons to group related branches", ["colour", "icon", "group", "key", "code"]),
            ("Link related ideas, such as the posts leading to the donation page", ["link", "connect", "related"]),
            ("These changes give the team a clear plan to work from, so nothing in the brief is missed", ["clear", "plan", "missed", "team", "understand", "organis", "work from"]),
            ("A judgement: as it stands the mind map is not suitable", ["not suitable", "unsuitable", "suitable", "judgement", "overall", "on balance", "in conclusion", "to conclude", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "As it stands the mind map is not suitable for planning the campaign, because it holds almost no information. The centre just says Campaign; it should state the aim, Raise £20,000 for the new hospital, so every branch is linked to the purpose. There is no branch for the target audience, so one should be added for adults aged 25 to 45 living within 20 miles, and branches for the £3,000 budget and the deadlines of 1 March and the end of June, so the team plans something it can afford and deliver in time. The products are listed but never broken down: radio needs sub branches for the script, the voice and the music, posts for the photographs, video and captions, and website for the donation page and payments, so the team can see every task. The content the brief requires is missing entirely, so a branch for the rescued animals, the volunteers and the £10 message would make sure it is not forgotten. money? should be replaced by clear entries such as the budget and the target. Using a different colour for each group of branches, and linking related ideas such as the posts leading to the donation page, would make it quick to read. With these changes the mind map would give the whole team a clear plan that covers everything in the brief.",
              command="Discuss", label="13(a)", figure="!diagram exam-im-mindmap"),
        write("Identify **two** pieces of software that could be used to create a mind map.", 2, [
            ("Mind mapping software, such as MindMeister or Coggle", ["mindmeister", "coggle", "mind map", "imindmap", "xmind", "mindnode"]),
            ("Online whiteboards, such as Miro or Padlet", ["miro", "padlet", "whiteboard", "jamboard"]),
            ("Office software, such as Word or PowerPoint", ["word", "powerpoint", "publisher", "slides", "docs"]),
            ("Diagramming or design software, such as Visio, Lucidchart or Canva", ["visio", "lucidchart", "canva", "draw.io", "drawio"]),
        ], "For example, MindMeister and PowerPoint.", command="Identify", label="13(b)"),
        write("The donation page will collect donors' names, addresses and payment details. Explain how the Data Protection Act affects the way the charity must handle this data.", 2, [
            ("The data must be stored securely and only used for the purpose donors agreed to", ["secure", "securely", "purpose", "agreed", "consent", "only used"]),
            ("And kept no longer than necessary, kept accurate, and shown to donors if they ask", ["no longer", "necessary", "accurate", "ask", "right", "access", "delete"]),
        ], "The charity must keep the data secure, for example encrypted, and only use it for the purposes donors agreed to, such as processing the donation, not selling it on. It must keep it no longer than necessary and let donors see what is held about them.",
              command="Explain", label="13(c)"),
        write("Explain **two** ways a content creator could contribute to the fundraising campaign.", 6, [
            ("Create social media posts, short videos or stories about the rescued animals", ["post", "video", "stories", "reel", "photo", "content"]),
            ("Share regular updates, such as an animal's recovery or the hospital's progress", ["update", "recovery", "progress", "regular", "behind the scenes", "volunteer"]),
            ("Reply to comments and messages, building a community of supporters", ["reply", "comment", "messages", "community", "engag", "followers"]),
            ("Real stories make people care about individual animals, so they are more likely to donate", ["care", "emotion", "story", "sympathy", "donate", "connect"]),
            ("Fresh, regular content keeps followers coming back and sharing, so the appeal reaches more people at no cost", ["share", "reach", "more people", "free", "no cost", "viral", "coming back"]),
            ("Each post can link to the donation page, turning interest into donations", ["link", "donation page", "call to action", "donate button", "turn"]),
        ], "A content creator could make short videos following one rescued animal, such as a hedgehog from arrival to release. Stories about individual animals make people care, and each video can end with a link to the donation page. They could also post regular updates on the new hospital and reply to followers' comments; fresh content keeps people coming back and sharing the posts, which spreads the appeal to more local people without using the budget.",
              command="Explain", label="14"),
        write("Improve the effectiveness of the script for use by the voice actor and the sound editor: describe the improvements you would make, and explain how each would help them.\n\nMarks will be awarded for:\n\n- relevant components and conventions used\n- layout\n- annotations that explain how the improvements help the voice actor and the sound editor in their roles.", 9, [
            ("Add a title block: the product, the client, the length of 30 seconds, a version and the date", ["title", "30 seconds", "version", "date", "length"]),
            ("Name each speaker instead of Someone", ["name", "speaker", "narrator", "character", "someone"]),
            ("Add directions for how each line is delivered, such as warm, slow or urgent", ["tone", "delivery", "warm", "slow", "pace", "emotion", "how to say", "direction"]),
            ("Give timings for each line so the advert lasts exactly 30 seconds", ["timing", "seconds", "time", "30"]),
            ("Name each sound effect precisely, such as an owl hooting", ["owl", "hoot", "hedgehog", "precise", "sound effect", "sfx", "which animal"]),
            ("Give music cues: the style of music, when it starts and fades, and its volume under the speech", ["music", "cue", "fade", "volume", "style", "starts"]),
            ("Include the content the brief requires: what £10 achieves and how to donate", ["£10", "feeds", "website", "how to donate", "text", "phone number", "donation page"]),
            ("End with a clear call to action, repeated", ["call to action", "donate today", "repeat", "end"]),
            ("Lay it out using script conventions, such as numbered cues and sound effects in capitals", ["layout", "convention", "capitals", "numbered", "format", "sfx"]),
            ("So the actor performs it as intended and the editor builds the sound to time, first time", ["intended", "first time", "to time", "guess", "clear", "understand", "studio", "record"]),
        ], "I would add a title block giving the product, a 30 second radio advert for Wildside, with a version number and date, so everyone records the right draft. Someone should be replaced by named speakers, such as a narrator and a volunteer called Amy, so the voice actors know which lines are theirs, and each line needs a direction for its delivery, for example warm and unhurried, then urgent for the call to action. Each line should have a timing so the whole advert fits exactly into 30 seconds. The vague cues need to be precise for the sound editor: (sound of an animal) should become SFX: a tawny owl hooting, close, and (music plays) should say which style of music, a gentle piano, when it fades in, and that it sits quietly under the speech. The script is also missing content the brief requires, so I would add the line £10 feeds a hedgehog for a week and say exactly how to donate, for example the website address, repeated at the end as a clear call to action. Laid out with numbered cues, speakers' names in capitals and sound effects marked SFX, the script would let the actor perform it as intended and the editor build the soundtrack to time, first time.",
              command="Improve", label="15(a)", lead=SCRIPT_F),
        write("Identify **two** pieces of hardware that could be used to record the radio advert.", 2, [
            ("A microphone", ["microphone", "mic"]),
            ("Headphones", ["headphone", "headset"]),
            ("An audio interface or mixing desk", ["interface", "mixing desk", "mixer", "desk"]),
            ("A computer or laptop", ["computer", "laptop", "pc"]),
            ("A digital audio recorder", ["recorder", "dictaphone", "zoom"]),
            ("A pop filter or microphone stand", ["pop filter", "pop shield", "stand"]),
        ], "A microphone and headphones.", command="Identify", label="15(b)"),
        ans("Identify **one** uncompressed audio file format.", ["WAV", "AIFF", "PCM", "BWF", ".wav", ".aiff", "wave"],
            model="WAV.", width=10, label="15(c)"),
        write("Explain **one** disadvantage of using radio to distribute the advert.", 2, [
            ("Radio has no pictures, so it cannot show the animals, or listeners cannot click to donate straight away", ["no pictures", "no visual", "cannot show", "see", "click", "straight away", "remember", "visual"]),
            ("So it may be less moving, or listeners may forget the website before they can donate", ["less moving", "forget", "remember", "less effective", "fewer", "lose", "donate", "forgotten", "forgot", "cannot donate", "cannot click to donate", "not donate"]),
        ], "Radio has no pictures, so listeners cannot see the injured animals, and they cannot click to donate; by the time they reach a phone or computer many will have forgotten the website.",
              command="Explain", label="15(d)"),
        write("The advert will include part of a well known song. Explain **one** action needed before the song can be used.", 2, [
            ("Get permission, a licence, from the copyright owners, such as the record label and songwriters", ["permission", "licence", "license", "copyright", "owner", "record label", "songwriter", "prs", "ppl"]),
            ("And usually pay a fee or royalties, or else use royalty free music instead", ["fee", "pay", "royalty", "royalty free", "instead"]),
        ], "The song is protected by copyright, so the charity must get a licence from the copyright owners, usually paying a fee, before it can be used; if that costs too much for a £3,000 budget, it should use royalty free music.",
              command="Explain", label="16(a)"),
        write("Explain **one** property of the MP3 audio file format.", 2, [
            ("MP3 uses lossy compression", ["lossy", "compress"]),
            ("So files are much smaller and quicker to stream or download, although some quality is lost", ["smaller", "small", "stream", "download", "quality", "lost", "quick"]),
        ], "MP3 uses lossy compression, removing sounds people are unlikely to notice, so the files are much smaller and quick to stream, although some quality is permanently lost.",
              command="Explain", label="16(b)"),
    ],
)

PAPERS = [R093_D, R093_E, R093_F]
