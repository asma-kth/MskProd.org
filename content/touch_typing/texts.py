"""Typing Expert: the sentences, paragraphs and programs students type.

All of it is written for this site. The paragraphs are short revision notes on
the site's own lessons, so a student revises computing while they practise
typing; each one links to its lesson. The programs are real Python, and
check() in __init__.py runs every one of them.

House style: British spelling, straight quotes, no dashes.
"""

# Lower case letters and spaces only, for the end of the Beginner level.
# Each uses every letter of the alphabet.
PANGRAMS = [
    "a quiet wizard mixed five black jugs of purple honey",
    "six brave zebras joined the quick fox who played grey music",
    "my lazy cat hid the quiz box while five kind jaguars picnic nearby",
    "we quickly judged the five tiny black boxes of amazing green maps",
    "the jolly baker will freeze six quiche pies and a very good mango cake",
    "eight foxes quickly jumped over a brown bench with lazy movements",
    "just before midnight a crazy penguin quickly waxed the ski lodge floor and van",
    "five wizards quickly brought my mango juice to the picnic box and kettle",
    "the grumpy owl jotted a quick memo about seven fuzzy pink boxes",
    "a jazz band quietly packed six violins from the big white van",
]

# A capital letter, commas and a full stop: nothing else to reach for.
SIMPLE = [
    "The robot waved at the crowd and took a bow.",
    "We packed sandwiches, apples, crisps and a flask of soup.",
    "My sister built a tiny boat from cork, string and tape.",
    "The library stays open late on Tuesday and Thursday.",
    "Rain tapped on the window all through the lesson.",
    "The team worked quietly, checked every line and found the bug.",
    "Our class planted beans, peas and sunflowers by the gate.",
    "A good password is long, private and hard to guess.",
    "The bus was late, so we walked home beside the river.",
    "Mia drew a map of the island and hid the treasure.",
    "The bridge glows green at night, then fades to gold.",
    "Save your work often, and keep a second copy somewhere safe.",
    "The drone rose slowly, turned left and flew over the pond.",
    "Every pixel in a picture is one small square of colour.",
    "Our band practised after school until the caretaker locked up.",
    "The kitten slept in a box, a drawer and then my hat.",
    "Snow fell all night, and by morning the hills had vanished.",
    "The train passed three farms, two lakes and a windmill.",
    "Good typists look at the screen, not at their hands.",
    "He opened the old atlas and traced a route to Peru.",
    "The baker shaped the dough, dusted it and waited.",
    "Clouds drifted over the harbour as the boats came in.",
    "A loop repeats the same steps until its job is done.",
    "The museum has a clock, a compass and a rocket engine.",
    "Two owls watched us from the roof of the barn.",
    "The coach smiled, blew her whistle and started the race.",
    "Computers follow instructions exactly, even the wrong ones.",
    "Omar tuned his guitar and played the song from memory.",
    "The lift was broken, so we climbed all nine floors.",
    "A quiet voice can still change a whole room.",
]

# Question marks, exclamation marks, apostrophes, speech marks and colons.
PUNCT = [
    "What's the quickest way to the science block?",
    "Don't forget your charger, your notes and your lunch!",
    "Can you hear the sea from here, or is that the wind?",
    "\"Follow the green line,\" said the guide, \"and keep close.\"",
    "It's raining again, isn't it?",
    "Who left the robot running all night?",
    "\"Is it finished?\" asked Kai. \"Nearly,\" said Rosa.",
    "That's the third time this week the printer's been jammed!",
    "Pack three things: a torch, a map and a warm hat.",
    "Wait! You've dropped your ticket.",
    "Why do cats always sit on the keyboard?",
    "She'd never seen snow before; now it was up to her knees.",
    "\"Ready?\" whispered Leah. \"One, two, three, jump!\"",
    "We can't start yet: the projector won't switch on.",
    "Isn't it strange that the moon has no wind?",
    "Here's the plan: you search the attic, I'll check the shed.",
    "Has anyone seen Amir's blue folder?",
    "They're late, but we'll save them some cake.",
    "\"Try turning it off and on again,\" she sighed.",
    "How many sides does a hexagon have? Six!",
    "I'd love to, but I've got rugby after school.",
    "The sign said: no ball games, no cycling, no dogs.",
    "What a view! You could see the whole valley.",
    "Didn't you say the library closes at six?",
    "\"Mind the gap,\" said the voice, \"and stand behind the yellow line.\"",
    "\"Who wants the last slice?\" asked Dad, holding up the plate.",
    "\"It works!\" shouted Priya, and the whole lab cheered.",
    "The note said: \"Look under the third stone.\"",
]

# Sentences with figures in them, for the number row and the later levels.
NUMBERS = [
    "The match starts at 7:45, so meet me at 7:15.",
    "One byte is 8 bits, and one nibble is 4 bits.",
    "The train on platform 9 leaves at 10:26.",
    "People first walked on the Moon in 1969.",
    "There are 60 seconds in a minute and 3,600 in an hour.",
    "My locker is number 274, next to the stairs.",
    "She scored 38 out of 40 and wanted those 2 marks back.",
    "A leap year has 366 days instead of 365.",
    "The recipe needs 250 grams of flour and 3 eggs.",
    "Our school has 1,150 pupils and 84 teachers.",
    "The denary number 13 is 1101 in binary.",
    "We cycled 42 miles on Saturday and 17 on Sunday.",
    "An octopus has 8 arms and 3 hearts.",
    "The hall holds 320 people, and 295 tickets have gone.",
    "Turn to page 156 and answer questions 4 to 9.",
    "The largest whole number that 8 bits can store is 255.",
]

# Longer, for sentence tests once every key is known.
FULL = [
    "When the lights came back on, the last biscuit had vanished and nobody would admit a thing.",
    "Typing without looking down feels slow at first, then one day your fingers simply know the way.",
    "The new bridge took four years to build, and on its first morning a single fox walked across it.",
    "If you break a hard problem into small pieces, each piece starts to look possible.",
    "Nadia read the instructions twice, laid out every part in order, and still had one screw left over.",
    "The map was old, torn and stained with tea, but it was the only one we had.",
    "Some spiders can sail through the air on threads of silk, carried by the wind and electric fields.",
    "He wrote the program in an hour and then spent three days finding one missing bracket.",
    "Far below us, the city lights looked like a circuit board that somebody had left switched on.",
    "A search engine does not search the live web; it searches an index that it built earlier.",
    "The orchestra tuned up, the lights went down, and my little brother sneezed.",
    "Before you send a message, read it once as if you were the person who is about to open it.",
    "The lighthouse keeper counted ships in a green notebook and gave each of them a secret name.",
    "Every expert was once a beginner who kept going for ten more minutes.",
    "By the time we reached the summit, the clouds had closed in and there was nothing to see but white.",
    "Backups are dull right up until the moment that you need one.",
    "Our robot could climb stairs, open doors and make tea, but it was terrified of the cat.",
    "Sound travels further and faster through water than through air, so whales can call across huge distances.",
    "Grandad fixes radios for fun, and his shed hums with voices from all over the world.",
    "Write the test first, watch it fail, then write just enough code to make it pass.",
    "The storm blew itself out overnight and left the beach covered in smooth, silver driftwood.",
    "Keep your shoulders loose, your wrists level and your eyes on the words ahead.",
    "Nobody noticed the tiny door behind the bookcase until the day the library flooded.",
    "The best explanations use short words, clear pictures and one good example.",
]

# Revision paragraphs: (id, stage, title, lesson address, text).
PARAGRAPHS = [
    # ------------------------------------------------------------- Key Stage 3
    ("k-pass", "KS3", "Strong passwords", "/ks3/using-computers/",
     "A strong password is long and hard to guess. Three random words are easier to remember than a jumble of "
     "symbols, and much harder to crack than the name of your pet. Use a different password for every important "
     "account, so that one stolen password cannot open them all. Never tell a friend your password, and always "
     "log out when you leave a shared computer."),
    ("k-scratch", "KS3", "Sequence, selection and iteration", "/ks3/programming-in-scratch/",
     "Every program is built from three ideas. Sequence means the instructions run one after another, in order. "
     "Selection means the program makes a choice, such as checking whether a sprite is touching the edge. Iteration "
     "means repeating steps with a loop, so you do not have to write them out again and again. Once you can spot "
     "these three ideas, you can read almost any program."),
    ("k-python", "KS3", "Variables in Python", "/ks3/introduction-to-python/",
     "A variable is a name for a value that the program needs to remember. You might store a score, a player's name "
     "or the number of lives left. The value can change while the program runs, which is why it is called a variable. "
     "Choose clear names, because a line that says score is far easier to understand than a line that just says x."),
    ("k-computers", "KS3", "Input, process, output", "/ks3/understanding-computers/",
     "Every computer takes in data, does something with it and gives back a result. A keyboard, a microphone and a "
     "touch screen are input devices. The processor carries out the instructions. A screen, a speaker and a printer "
     "are output devices. A washing machine works in the same way: you press a button, it follows a program and the "
     "drum begins to turn."),
    ("k-vector", "KS3", "Vector graphics", "/ks3/vector-graphics/",
     "A vector graphic is made from shapes and lines that are stored as instructions. When you make it bigger, the "
     "computer works out the shapes again, so the edges stay sharp at any size. That is why logos are drawn as "
     "vectors: the same file works on a pen, a poster or the side of a bus. A photograph is different, because it is "
     "made of tiny squares called pixels."),
    ("k-think", "KS3", "Computational thinking", "/ks3/computational-thinking/",
     "Computational thinking is a way of solving problems. Decomposition means breaking a big problem into smaller "
     "ones. Abstraction means keeping the details that matter and leaving out the ones that do not. Pattern "
     "recognition means noticing what is the same as something you have solved before. An algorithm is the set of "
     "steps that solves the problem, written clearly enough for anyone to follow."),
    ("k-sheets", "KS3", "Spreadsheets", "/ks3/spreadsheets/",
     "A spreadsheet is a grid of cells, and each cell has an address such as B4. A formula begins with an equals sign "
     "and can use other cells, so when a number changes the answer updates by itself. Functions such as SUM and "
     "AVERAGE save time and prevent slips. A chart then turns rows of numbers into a picture that people can "
     "understand at a glance."),
    ("k-phish", "KS3", "Phishing", "/ks3/networks-and-cyber-security/",
     "A phishing message pretends to come from someone you trust. It often says that something is urgent, asks you to "
     "click a link, and wants a password or bank details. Look closely at the address of the sender and at the "
     "spelling. If you are not sure, do not click. Go to the real website yourself, or ask an adult, because a real "
     "company will never mind you checking."),
    ("k-web", "KS3", "HTML and CSS", "/ks3/web-development/",
     "A web page is written in two languages that work together. HTML describes what is on the page: the headings, "
     "the paragraphs, the pictures and the links. CSS describes how it looks: the colours, the fonts and the space "
     "around things. Keeping them apart is useful, because one CSS file can style a whole website, and one small "
     "change can give every page a new look."),
    ("k-binary", "KS3", "Binary", "/ks3/data-representation/",
     "Computers store everything as binary, which uses only two digits, 0 and 1. Each digit is called a bit, and "
     "eight bits make a byte. Reading from the right, each place is worth double the one before it: 1, 2, 4, 8 and so "
     "on. Numbers, letters, pictures and sounds are all turned into long patterns of bits before a computer can "
     "work with them."),
    ("k-ai", "KS3", "Machine learning", "/ks3/artificial-intelligence/",
     "Machine learning is a kind of artificial intelligence. Instead of being given every rule, the computer is given "
     "many examples and finds patterns in them. If the examples are unfair or leave people out, the results will be "
     "unfair too, and this is called bias. That is why people must choose training data with care and check what the "
     "system decides."),
    # ------------------------------------------------------------- GCSE
    ("g-cpu", "GCSE", "The fetch, decode, execute cycle", "/ks4/computer-science/architecture-of-the-cpu/",
     "The processor runs a program by repeating three steps. First it fetches the next instruction from memory, using "
     "the address in the program counter. Then the control unit decodes the instruction to work out what it means. "
     "Finally the instruction is executed, which might mean adding two numbers in the arithmetic logic unit. A "
     "modern processor repeats this cycle billions of times every second."),
    ("g-perf", "GCSE", "CPU performance", "/ks4/computer-science/cpu-performance/",
     "Three things affect how fast a processor works. A higher clock speed means more cycles are carried out each "
     "second. More cores can work on different instructions at the same time, although some tasks cannot be shared "
     "out. A larger cache keeps more frequently used data close to the processor, so it waits less often for main "
     "memory, which is much slower."),
    ("g-ram", "GCSE", "RAM and ROM", "/ks4/computer-science/primary-storage/",
     "RAM holds the programs and data that are being used now. It is volatile, so its contents are lost when the power "
     "goes off. ROM is not volatile, and it holds the instructions that start the computer. If RAM is nearly full, "
     "the computer can use part of the hard disk or solid state drive as virtual memory. This keeps programs open, "
     "but it is slower."),
    ("g-store", "GCSE", "Secondary storage", "/ks4/computer-science/secondary-storage/",
     "Secondary storage keeps data when the power is off. Magnetic hard disks give a lot of space for a low price, but "
     "they have moving parts that can be damaged. Solid state storage has no moving parts, so it is fast and "
     "strong, but it costs more for the same space. Optical discs are cheap to make and easy to post, but they "
     "scratch and hold less data."),
    ("g-hex", "GCSE", "Hexadecimal", "/ks4/computer-science/binary-and-hexadecimal/",
     "Hexadecimal uses sixteen digits: 0 to 9, then A to F. One hexadecimal digit stands for four bits, so a byte can "
     "be written with just two digits. People use it because it is shorter than binary, easier to read and less easy "
     "to copy wrongly. You will see it in colour codes, MAC addresses and error messages. The computer itself still "
     "works in binary."),
    ("g-image", "GCSE", "Storing images", "/ks4/computer-science/storing-images/",
     "A bitmap image is a grid of pixels, and each pixel is stored as a binary number that gives its colour. The "
     "resolution is the number of pixels wide by the number of pixels high. The colour depth is the number of bits "
     "used for each pixel. Raising either one improves the quality, but it also makes the file larger. Metadata "
     "stores extra facts, such as the date."),
    ("g-sound", "GCSE", "Storing sound", "/ks4/computer-science/storing-sound/",
     "Sound is an analogue wave, so it must be sampled before a computer can store it. The height of the wave is "
     "measured many times a second, and each measurement is saved as a binary number. The sample rate is how many "
     "samples are taken each second. The bit depth is how many bits each sample uses. Higher values sound closer to "
     "the original, but they need more storage."),
    ("g-comp", "GCSE", "Compression", "/ks4/computer-science/compression/",
     "Compression makes a file smaller, so it takes up less space and is quicker to send. Lossy compression removes "
     "data for good, usually detail that people are unlikely to notice. It suits photographs, music and video. "
     "Lossless compression removes nothing for good, so the original can be rebuilt exactly. It must be used for "
     "programs and text, where one missing character could matter."),
    ("g-net", "GCSE", "Star and mesh networks", "/ks4/computer-science/networks-and-topologies/",
     "In a star network, every device is connected to a central switch. If one cable fails, only that device is cut "
     "off, but if the switch fails the whole network stops. In a mesh network, devices are connected to several "
     "others, so data can take another route when a link breaks. That makes a mesh reliable, but a wired one needs a "
     "great deal of cable."),
    ("g-sec", "GCSE", "Protecting a network", "/ks4/computer-science/network-security/",
     "Networks face many threats, including malware, phishing and brute force attacks. No single defence is enough. A "
     "firewall checks the traffic going in and out. Encryption scrambles data so that it means nothing to anyone who "
     "intercepts it. User access levels limit what each person can see or change. Penetration testing looks for "
     "weaknesses so that they can be fixed before a criminal finds them."),
    ("g-os", "GCSE", "The operating system", "/ks4/computer-science/systems-software/",
     "The operating system looks after the hardware and gives programs a place to run. It shares out memory, so that "
     "several programs can be open at once without using the same space. It uses device drivers to talk to printers "
     "and other peripherals. It also manages files and user accounts, and it provides the interface that lets people "
     "control the computer."),
    ("g-search", "GCSE", "Linear and binary search", "/ks4/computer-science/searching-and-sorting/",
     "A linear search checks each item in turn until it finds the one it wants or reaches the end. It is simple, and "
     "it works on any list. A binary search starts in the middle and throws away the half that cannot contain the "
     "item, then does the same again. It is much faster on a long list, but it only works if the list is already "
     "in order."),
    ("g-robust", "GCSE", "Robust programs", "/ks4/computer-science/producing-robust-programs/",
     "A robust program copes with whatever people type. Validation checks that input is sensible, for example that an "
     "age is a whole number between 0 and 120. Good programs also use clear names, comments and subprograms, so that "
     "other people can maintain them. Test with normal data, boundary data and data that should be rejected, and "
     "write down what you expect before you run each test."),
    ("g-impact", "GCSE", "Technology and the environment", "/ks4/computer-science/ethical-legal-cultural-environmental/",
     "Computers affect the environment in good ways and bad ones. Making a device uses energy and rare metals, and old "
     "devices can release harmful chemicals if they are dumped. Data centres use a lot of electricity, some of it just "
     "to keep the machines cool. On the other hand, video calls can replace journeys and smart controls can cut waste. Repairing "
     "a device usually does less harm than replacing it."),
    # ------------------------------------------------------------- A Level
    ("a-pipe", "A Level", "Pipelining", "/ks5/structure-and-function-of-the-processor/",
     "Pipelining lets a processor work on several instructions at once. While one instruction is being executed, the "
     "next is being decoded and a third is being fetched, so the parts of the processor are rarely idle. The gain is "
     "lost when a branch is taken, because the instructions already in the pipeline may be the wrong ones. The "
     "pipeline must then be flushed, and the correct instructions fetched instead."),
    ("a-risc", "A Level", "RISC and CISC", "/ks5/types-of-processor/",
     "A reduced instruction set computer has a small set of simple instructions, and most of them take one clock "
     "cycle. This makes pipelining easier and tends to use less power, but the compiler has more work to do and "
     "programs need more instructions. A complex instruction set computer has many instructions, and a single one "
     "may take several cycles. Its programs can be shorter, but the hardware is more complicated."),
    ("a-page", "A Level", "Paging and segmentation", "/ks5/systems-software/",
     "Paging splits memory into blocks of a fixed size, while segmentation splits it into logical sections of "
     "different lengths, such as a subroutine. Both allow a program to be stored in separate places in memory. When "
     "memory is full, pages that are not needed can be moved to secondary storage as virtual memory. If the system "
     "spends more time swapping pages than doing useful work, this is called disk thrashing."),
    ("a-compile", "A Level", "The stages of compilation", "/ks5/applications-generation/",
     "A compiler works in stages. Lexical analysis removes comments and white space, then turns the source code into a "
     "stream of tokens. Syntax analysis checks the tokens against the rules of the language and builds an abstract "
     "syntax tree. Code generation produces object code from the tree. Optimisation then looks for ways to make the "
     "program run faster or use less memory, although it can make compiling take longer."),
    ("a-oop", "A Level", "Object oriented programming", "/ks5/programming-paradigms/",
     "In object oriented programming, a class is a template for objects that have attributes and methods. "
     "Encapsulation keeps attributes private, so that they can only be changed through the methods of the class. "
     "Inheritance lets a new class take on the attributes and methods of another and add its own. Polymorphism means "
     "that the same method call can behave in different ways, depending on the object that receives it."),
    ("a-crypt", "A Level", "Symmetric and asymmetric encryption", "/ks5/compression-encryption-and-hashing/",
     "Symmetric encryption uses the same key to encrypt and decrypt, so the key must somehow be shared in secret. "
     "Asymmetric encryption uses a pair of keys. Anyone can encrypt a message with the public key, but only the "
     "private key can decrypt it. Hashing is different, because it is designed to work in one direction only. That "
     "makes it suitable for storing passwords and for checking that a file has not changed."),
    ("a-db", "A Level", "Normalisation", "/ks5/databases/",
     "Normalisation organises a database so that data is not repeated without need. In first normal form, every field "
     "holds a single value and each record has a primary key. In second normal form, no field depends on only part of "
     "a composite key. In third normal form, no field depends on another field that is not a key. The result is a "
     "database with fewer errors when records are added, changed or deleted."),
    ("a-tcp", "A Level", "The TCP/IP stack", "/ks5/networks-and-web-technologies/",
     "The TCP/IP stack splits the job of communication into four layers. The application layer chooses a suitable "
     "protocol, such as HTTP. The transport layer splits the data into numbered packets and adds port numbers. The "
     "network layer adds the source and destination IP addresses. The link layer adds the MAC addresses and sends the "
     "data over the physical connection. Each layer can be changed without rewriting the others."),
    ("a-hash", "A Level", "Hash tables", "/ks5/data-structures/",
     "A hash table stores items so that they can be found almost at once. A hashing algorithm turns each key into a "
     "position in the table. Sometimes two keys give the same position, which is called a collision. The item can "
     "then be placed in the next free space, or added to a list that hangs from that position. A good hashing "
     "algorithm is quick to calculate and spreads the items evenly."),
    ("a-bigo", "A Level", "Big O notation", "/ks5/algorithms-and-complexity/",
     "Big O notation describes how the time or space that an algorithm needs grows with the size of its input. A "
     "linear search is linear, because doubling the list doubles the worst case. A binary search is logarithmic, so "
     "doubling the list adds only one more comparison. A bubble sort is polynomial, because it compares items inside "
     "nested loops. Constants are ignored, since growth matters most for large inputs."),
    ("a-float", "A Level", "Floating point numbers", "/ks5/data-types-and-boolean-algebra/",
     "A floating point number is stored as a mantissa and an exponent. More bits for the mantissa give greater "
     "precision, and more bits for the exponent give a greater range. Normalising the number gives the most precision "
     "for the bits available. In two's complement, a normalised mantissa starts with 01 if the number is positive and "
     "10 if it is negative. Some values, such as 0.1, can never be stored exactly."),
    ("a-conc", "A Level", "Thinking concurrently", "/ks5/elements-of-computational-thinking/",
     "Thinking concurrently means working out which parts of a problem can be done at the same time. It can reduce the "
     "total time and make better use of the hardware, but some steps must wait for the results of others. Data that "
     "is shared by two tasks needs care, because one may change it while the other is using it. For that reason, "
     "adding more processors does not always make a program faster."),
]

# Python, typed a line or two at a time.
CODE_LINES = [
    'print("Hello, world!")',
    'name = input("Name? ")',
    'age = int("14") + 1',
    'scores = [12, 15, 9, 20]',
    'total = sum([4, 8, 15])',
    'print(len("typing"))',
    'for i in range(5):\n    print(i * 2)',
    'x = 7\nif x > 5:\n    print("big")',
    'word = "keyboard"\nprint(word.upper())',
    'colours = ["red", "green"]\ncolours.append("blue")',
    'x = 10\nwhile x > 0:\n    x = x - 3',
    'def double(n):\n    return n * 2',
    'price = 4.5\nprint(f"Cost: {price}")',
    'ages = {"Mia": 14, "Sam": 15}\nprint(ages["Mia"])',
    'passed = 62 >= 50\nprint(passed)',
    'text = "a,b,c"\nparts = text.split(",")',
    'even = 8 % 2 == 0\nprint(even)',
    'half = 9 // 2\nprint(half)',
    'first = "Python"[0]\nprint(first)',
    'x = 3\nif x != 4:\n    x += 1',
]

# Whole programs: (id, title, what input() is given when it is tested, code).
CODE_PROGRAMS = [
    ("table", "Times table", ["7"],
     'number = int(input("Which table? "))\n'
     'for i in range(1, 13):\n'
     '    print(i, "x", number, "=", i * number)'),
    ("average", "Average score", [],
     'scores = [14, 9, 17, 12, 20]\n'
     'total = 0\n'
     'for score in scores:\n'
     '    total = total + score\n'
     'average = total / len(scores)\n'
     'print("Average:", round(average, 1))'),
    ("vowels", "Count the vowels", [],
     'word = "keyboard"\n'
     'count = 0\n'
     'for letter in word:\n'
     '    if letter in "aeiou":\n'
     '        count += 1\n'
     'print(count, "vowels in", word)'),
    ("guess", "Guess the number", ["3", "9", "6"],
     'secret = 6\n'
     'guess = 0\n'
     'while guess != secret:\n'
     '    guess = int(input("Guess: "))\n'
     '    if guess < secret:\n'
     '        print("Too low")\n'
     '    elif guess > secret:\n'
     '        print("Too high")\n'
     'print("Correct!")'),
    ("password", "Password check", ["cat", "purple tractor"],
     'password = input("New password: ")\n'
     'while len(password) < 8:\n'
     '    print("Too short.")\n'
     '    password = input("Try again: ")\n'
     'print("Saved.")'),
    ("search", "Linear search", [],
     'def find(items, target):\n'
     '    for i in range(len(items)):\n'
     '        if items[i] == target:\n'
     '            return i\n'
     '    return None\n'
     '\n'
     'names = ["Ava", "Kai", "Zara"]\n'
     'print(find(names, "Kai"))'),
    ("bubble", "Bubble sort", [],
     'items = [5, 1, 4, 2, 8]\n'
     'swapped = True\n'
     'while swapped:\n'
     '    swapped = False\n'
     '    for i in range(len(items) - 1):\n'
     '        if items[i] > items[i + 1]:\n'
     '            temp = items[i]\n'
     '            items[i] = items[i + 1]\n'
     '            items[i + 1] = temp\n'
     '            swapped = True\n'
     'print(items)'),
    ("binary", "Denary to binary", [],
     'number = 13\n'
     'bits = ""\n'
     'while number > 0:\n'
     '    bits = str(number % 2) + bits\n'
     '    number = number // 2\n'
     'print(bits)'),
    ("capitals", "Capital cities", ["Japan"],
     'capitals = {"France": "Paris", "Japan": "Tokyo"}\n'
     'country = input("Country? ")\n'
     'if country in capitals:\n'
     '    print(capitals[country])\n'
     'else:\n'
     '    print("Not in my list yet.")'),
    ("factorial", "Recursion", [],
     'def factorial(n):\n'
     '    if n <= 1:\n'
     '        return 1\n'
     '    return n * factorial(n - 1)\n'
     '\n'
     'print(factorial(5))'),
    ("stack", "A stack", [],
     'class Stack:\n'
     '    def __init__(self):\n'
     '        self.items = []\n'
     '\n'
     '    def push(self, item):\n'
     '        self.items.append(item)\n'
     '\n'
     '    def pop(self):\n'
     '        return self.items.pop()\n'
     '\n'
     's = Stack()\n'
     's.push("A")\n'
     'print(s.pop())'),
    ("bsearch", "Binary search", [],
     'def search(items, target):\n'
     '    low = 0\n'
     '    high = len(items) - 1\n'
     '    while low <= high:\n'
     '        mid = (low + high) // 2\n'
     '        if items[mid] == target:\n'
     '            return mid\n'
     '        if items[mid] < target:\n'
     '            low = mid + 1\n'
     '        else:\n'
     '            high = mid - 1\n'
     '    return None\n'
     '\n'
     'print(search([2, 5, 8, 12, 16], 12))'),
]

# Symbol practice. The hyphen and minus key is taught here, so it appears.
SYMBOLS = [
    "sam@home", "mia@school", "#coding", "#python", "50%", "100%", "9% off", "you & me", "salt & pepper",
    "3 + 4", "2 + 2 = 4", "9 - 5 = 4", "6 * 7", "8 / 2", "and/or", "my_file", "high_score", "user_name",
    "£5", "£12.50", "half-term", "x = y", "a + b", "10 - 3", "1/2", "Q&A", "class_list",
]
BRACKETS = [
    "(a + b)", "[1, 2, 3]", "{x: 1}", "<html>", "<p>", "</p>", "x == y", "x != 0", "a <= b", "b >= a",
    "i += 1", "n -= 1", "list[0]", "print()", "len(word)", "(3 + 4) * 2", "items[i + 1]", "{\"id\": 7}",
    "range(1, 11)", "a % 2 == 0", "x // 2", "[]", "{}", "f(x)", "[[1, 2], [3, 4]]",
]

# One idea at a time, shown while a lesson loads and beside results.
TIPS = [
    "Go for right before fast. Speed comes by itself once your fingers stop guessing.",
    "Ten minutes a day beats an hour once a week.",
    "After every reach, bring your finger back to its home key.",
    "Keep your eyes on the words. If you lose your place, feel for the bumps on F and J.",
    "Type at an even beat. Smooth and steady beats fast and jerky.",
    "Let your wrists float. Resting them on the desk bends them.",
    "Press lightly. A key needs a tap, not a thump.",
    "Read a word or two ahead, so your fingers always know what is next.",
    "Use the Shift key on the opposite side from the letter.",
    "Drop your shoulders and breathe out before you start.",
    "Missed a key? Slow down for the next three words, then speed up again.",
    "Fast typists start pressing the next key before the last one is back up.",
    "Put a sheet of paper over your hands if you keep peeking.",
    "Tap Space with the thumb of the hand that did not type the last letter.",
    "Sit back, feet flat, elbows by your sides, and the keyboard close to you.",
    "Tired hands make mistakes. Shake them out and take a short break.",
]
