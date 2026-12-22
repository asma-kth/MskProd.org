"""OCR A Level Computer Science: H446 Paper 1 C and Paper 2 C, and AS Level H046 Paper 1 A and Paper 2 A.

Each follows the layout of a recent OCR paper question by question, with new
contexts, numbers and wording. The H446 papers are 140 marks in 2 hours 30
minutes; Paper 2 C has a 100 mark Section A and a 40 mark Section B built on a
music app, with its programs written in Python so they can be run and marked.
The AS papers, H046/01 Computing principles and H046/02 Algorithms and problem
solving, are 70 marks in 1 hour 15 minutes each.
"""
from mskbuild.examkit import tick, rows, ans, boxes, table, calc, write, prog, db, sql
from mskbuild.models import Paper

ACC = "var(--deep)"


def T(code, expected):
    """A check that runs test code after the program and compares its result."""
    return "test(%r) == %r" % (code, expected)


# ===================================================================== H446/01 C

COUNT_HALF = """```pseudo
function countAtLeastHalf(data)
    largest = data[ (1) ]
    for i = 1 to data.length - 1
        if data[i] > (2) then
            largest = data[i]
        endif
    next i
    half = largest / (3)
    count = (4)
    for j = 0 to data.length - 1
        if data[j] >= half then
            (5) = count + 1
        endif
    next j
    (6) count
endfunction
```"""

LMC_LARGEST = """```text
loop    INP
        BRZ done
        STA num
        LDA count
        ADD one
        STA count
        LDA num
        SUB largest
        BRP bigger
        BRA loop
bigger  LDA num
        STA largest
        BRA loop
done    LDA largest
        OUT
        LDA count
        OUT
        HLT
num     DAT
largest DAT 0
count   DAT 0
one     DAT 1
```"""

GYM = db(
    ("tblMember", ["memberID INTEGER", "surname TEXT", "phone TEXT"],
     [(1, "Okoro", "01632 960184"), (2, "Lewis", "01632 960733"), (3, "Kaur", "01632 960259"), (4, "Moreau", "01632 960921")]),
    ("tblClass", ["classID INTEGER", "className TEXT", "instructor TEXT"],
     [(10, "Yoga", "Patel"), (11, "Spin", "Grant"), (12, "Pilates", "Novak"), (13, "Boxing", "Reid")]),
    ("tblBooking", ["bookingID INTEGER", "memberID INTEGER", "classID INTEGER", "bookingDate TEXT"],
     [(501, 1, 10, "02/03/2026"), (502, 2, 11, "02/03/2026"), (503, 3, 10, "03/03/2026"), (504, 1, 12, "04/03/2026"),
      (505, 4, 10, "05/03/2026"), (506, 2, 13, "05/03/2026"), (507, 3, 11, "06/03/2026")]),
)

BANK_HTML = """```text
<html>
<body>
<(1)>Northgate Bank</(1)>
<p>Bank safely from home.</p>
<img (2)="logo.png" alt="Northgate logo">
<a (3)="https://www.northgatebank.co.uk/login.html">(4)</a>
<(5)>
  <(6)>Current account</(6)>
  <(6)>Savings account</(6)>
</(5)>
</body>
</html>
```"""

NOT_A = ["¬A ∨ ¬B", "NOT A OR NOT B", "¬A v ¬B", "~A ∨ ~B", "~A v ~B", "(NOT A) OR (NOT B)", "(¬A) ∨ (¬B)",
         "¬B ∨ ¬A", "NOT B OR NOT A", "!A || !B", "A' + B'"]
A_NOT_B = ["A ∧ ¬B", "A AND NOT B", "A ^ ¬B", "A ∧ ~B", "A ^ ~B", "A AND (NOT B)", "¬B ∧ A", "NOT B AND A",
           "A.¬B", "A && !B", "A.B'", "AB'"]

H446_01_C = Paper(
    slug="h446-paper-1-c",
    title="A Level Computer Science Paper 1 C: Computer Systems",
    course="A Level Computer Science", board="OCR", code="H446/01",
    minutes=150, marks=140, accent=ACC, spec="H446", full=True,
    blurb="A full length H446/01 paper: programming terms, completing a function, the waterfall lifecycle, assembly language and an LMC program, a 9 mark discussion of open and closed source; multicore processors, memory, scheduling, the BIOS and intermediate code; databases, SQL run against a gym's tables, ACID and dictionary coding; HTML, hashing and a 9 mark discussion of encryption; binary, Boolean algebra and adders; and networks, DNS and a 12 mark discussion of cyber threats.",
    calculator="You must not use a calculator.",
    instructions=["The 9 and 12 mark questions earn a mark for each relevant point here; the real exam marks them in levels.",
                  "SQL answers are run against the tables printed in question 3, so they must be valid SQL."],
    questions=[
        # ---------------------------------------------------- 1 software and programming
        rows("Tick (✓) one box in each row to identify the programming term that matches each definition.",
             ["procedure", "record", "do until", "switch case", "constant"],
             [("A named block of code that carries out a task but does not return a value", "procedure"),
              ("A loop whose condition is checked at the end, so its code always runs at least once", "do until"),
              ("A data structure that groups related fields, which can have different data types", "record"),
              ("Chooses one of several blocks of code by comparing a single value with a list of possible values", "switch case"),
              ("A named value that cannot change while the program is running", "constant")],
             model="A procedure does not return a value. A do until loop tests its condition at the end, so it always runs at least once. A record groups fields of different types. A switch case statement compares one value with a list of cases. A constant cannot change while the program runs.",
             label="1(a)"),
        boxes("The function countAtLeastHalf takes a 1 dimensional array of numbers called data as a parameter. It:\n\n- finds the largest value in the array\n- counts how many of the numbers are at least half of the largest value\n- returns the count.\n\nComplete the function by writing the missing items (1) to (6).",
              [("(1)", ["0"]), ("(2)", ["largest"]), ("(3)", ["2"]), ("(4)", ["0"]), ("(5)", ["count"]), ("(6)", ["return"])],
              model="The largest value starts as the first item, data[0], and is replaced whenever data[i] > largest. Half the largest is largest / 2. The count starts at 0 and becomes count + 1 for each number that is at least half, and the function ends with return count.",
              figure=COUNT_HALF, label="1(b)(i)"),
        write("An array is an example of a static data structure. Give **one** advantage and **one** disadvantage of using a static data structure instead of a dynamic data structure.", 2, [
            ("Advantage: its memory is allocated once and items are reached directly by index, with no pointers to store, so it is fast and simple to program", ["fast", "quick", "quickly", "index", "no pointers", "pointer", "simpler", "easier", "known size", "allocated once", "contiguous", "predictable", "predictably"]),
            ("Disadvantage: its size is fixed, so memory is wasted when it is not full, and it cannot grow when more items are needed", ["waste", "wasted", "cannot grow", "can't grow", "full", "overflow", "run out", "fixed"]),
        ], "Advantage: the memory is allocated once and every item can be reached directly by its index, with no pointers to store, so it is fast and easy to program. Disadvantage: its size is fixed, so memory is wasted if it is not full, and it cannot grow if more items need to be stored.",
              command="Give", label="1(b)(ii)"),
        boxes("Complete the description of the waterfall lifecycle using terms from the list. Not all of the terms are used.\n\n"
              "*agile, documentation, flexible, frequently, iterative, rarely, sequential, sprints, stage, stakeholders, testing, user*\n\n"
              "The waterfall lifecycle is a **(1)** approach to development: each **(2)** must be completed and signed off before the next one begins. "
              "The client and the other **(3)** are mainly involved at the start and at the end of the project, so their feedback is given **(4)**.",
              [("(1)", ["sequential"]), ("(2)", ["stage"]), ("(3)", ["stakeholders"]), ("(4)", ["rarely"])],
              model="Waterfall is sequential: each stage is finished before the next starts. Stakeholders are involved mainly at the start and the end, so they give feedback rarely, which is why a late change of requirements is costly.",
              label="1(c)",
              lead="Tessellate Software develops apps using high level programming languages. For some projects it follows the waterfall lifecycle."),
        write("Describe the relationship between assembly language and machine code.", 3, [
            ("Each assembly language instruction is a mnemonic that matches one machine code instruction", ["one to one", "one machine code instruction", "mnemonic", "each instruction", "corresponds", "1 to 1"]),
            ("An assembler translates the mnemonics into the binary opcodes and operands of machine code", ["assembler", "translat", "opcode", "binary"]),
            ("Both are specific to the instruction set of one type of processor", ["instruction set", "specific", "processor", "architecture", "cpu"]),
        ], "Assembly language uses mnemonics, such as ADD and STA, and each instruction matches exactly one machine code instruction. An assembler translates the mnemonics into the binary opcodes and operands that the processor executes. Both depend on the instruction set of one type of processor.",
              command="Describe", label="1(d)(i)"),
        write("State **two** reasons why most of the company's software is written in high level languages rather than in assembly language.", 2, [
            ("High level code is easier and quicker to write, read, debug and maintain", ["easier", "quicker", "faster to write", "read", "maintain", "debug", "english"]),
            ("It is portable, because it can be translated for different processors, and it can use libraries and built in functions", ["portable", "different processors", "any processor", "different machines", "libraries", "built in", "functions"]),
        ], "High level code is much easier and quicker to write, read and maintain, and it is portable: the same source code can be compiled for different processors, and it can use libraries of ready made functions.",
              command="State", label="1(d)(ii)"),
        write("Write a program using the Little Man Computer (LMC) instruction set to:\n\n- input a sequence of numbers until a 0 is input\n- then output the largest number that was input\n- and then output how many numbers were input, not counting the 0.\n\nYou may assume that every number input is positive.", 7, [
            ("Inputs each number with INP inside a loop that returns with BRA", ["seq: inp & bra loop", "seq: loop inp & bra loop", "inp bra"]),
            ("Uses BRZ to leave the loop when 0 is input", ["brz"]),
            ("Adds 1 to a count for each number, using ADD with a DAT holding 1", ["add one", "add 1", "dat 1"]),
            ("Compares each number with the largest so far using SUB", ["sub"]),
            ("Uses BRP to replace the largest only when the new number is at least as big", ["brp"]),
            ("After the loop, loads and outputs the largest and then the count with OUT", ["out"]),
            ("Stops with HLT, and declares the variables with DAT, the largest and the count starting at 0", ["seq: hlt & dat", "hlt dat"]),
        ], "One possible program:\n\n" + LMC_LARGEST + "\n\nBRZ leaves the loop as soon as 0 is input. SUB largest leaves a result that is zero or positive when the new number is at least as big, so BRP jumps to store it as the new largest.",
              label="1(d)(iii)"),
        write("Tessellate Software is deciding whether to release its new revision app as open source software or as closed source software.\n\n"
              "Discuss which type of software the company should release.\n\nYou should include the following in your answer:\n\n"
              "- what is meant by open source and closed source software\n- the benefits and drawbacks of each for the company and its users\n- a conclusion that justifies which type should be used in this scenario.", 9, [
            ("Open source: the source code is published, and users may view, change and share it", ["source code", "view", "modify", "change", "redistribut", "available"]),
            ("Closed source: only the compiled program is supplied; the code stays private and a licence restricts its use", ["compiled", "executable", "private", "hidden", "cannot see", "licence", "license", "restrict", "proprietary"]),
            ("Closed source benefit: the company can charge for licences, earning income", ["charge", "sell", "income", "revenue", "profit", "money", "pay"]),
            ("Closed source benefit: the company's ideas and code are protected from competitors", ["competitor", "rival", "protect", "intellectual property"]),
            ("Closed source drawback: the company must pay for all development, testing and support itself", ["fund", "all development", "support", "expensive", "own staff", "pay for"]),
            ("Open source benefit: a community can find and fix bugs and add features for free", ["community", "bugs", "fix", "volunteers", "contribut"]),
            ("Open source benefit: schools can adapt it and use it without licence fees, so it spreads quickly and is trusted", ["adapt", "customis", "customiz", "no licence fee", "no cost", "free to use", "popular", "spread", "trust"]),
            ("Open source drawback: rivals can copy the code, and the company must earn money another way, such as support or donations", ["copy", "less income", "no income", "support contracts", "donation", "harder to make money", "another way"]),
            ("A justified conclusion for this scenario", ["recommend", "conclusion", "overall", "best", "should release", "should therefore release", "release it as", "release the app as", "on balance", "in conclusion", "to conclude", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "Open source software is released with its source code, which anyone may view, change and share under the licence. Closed source software is supplied only as a compiled program; the code stays private and the licence restricts how it is used. Closed source lets Tessellate charge for licences and keeps its ideas away from rival companies, but it must pay for all development, testing and support itself. Open source lets a community of teachers and programmers find and fix bugs and add features at no cost, and schools can adapt the app and use it without licence fees, so it could spread quickly and be trusted. However, rivals could copy the code, and Tessellate would have to earn money in other ways, such as paid support, hosting or donations. Open source would help the app spread quickly in schools with tight budgets, but Tessellate is a company whose income depends on its apps. It should therefore release the app as closed source, perhaps with a free version that has fewer features, so that it can fund development and support while still reaching schools.",
              command="Discuss", label="1(e)"),

        # ---------------------------------------------------- 2 processors and systems software
        rows("Tick (✓) one box in each row to identify whether each statement about multicore processors is true or false.",
             ["True", "False"],
             [("A quad core processor will always run a program four times as fast as a single core processor", "False"),
              ("Each core can fetch, decode and execute instructions independently of the others", "True"),
              ("To benefit fully from several cores, a program must be written so that parts of it can run at the same time", "True"),
              ("Parallel processing suits tasks in which every step depends on the result of the step before", "False"),
              ("The cores in one processor usually share some resources, such as one level of cache", "True")],
             model="Extra cores only help when work can be split into parts that run at the same time, so a quad core processor is rarely four times as fast, and tasks where each step needs the last result cannot be shared out. Each core is a complete processor, but the cores share resources such as a level of cache.",
             label="2(a)", lead="A modern laptop has a multicore processor."),
        write("Identify the purpose of cache memory and the purpose of virtual memory, and give a characteristic of each that makes it suitable for its purpose.", 4, [
            ("Cache: holds frequently used instructions and data for the CPU", ["frequently", "often", "instructions", "recently"]),
            ("Characteristic: it is very fast, and built into or next to the CPU", ["fast", "quick", "quickly", "inside the cpu", "on the cpu", "close", "near"]),
            ("Virtual memory: extends RAM when it is full, holding data that is not currently needed", ["ram is full", "full", "extend", "more memory", "not currently", "swap"]),
            ("Characteristic: it is part of secondary storage, so it has a large capacity", ["secondary storage", "large capacity", "hard disk", "disk", "ssd", "capacity"]),
        ], "Cache holds the instructions and data the CPU uses most often; it is very fast because it is built into the processor. Virtual memory is used when RAM is full, holding pages that are not currently needed; it is part of secondary storage, so it has a large capacity, although it is much slower.",
              command="Identify", label="2(b)"),
        write("A car's engine management computer uses a real time operating system. Describe what is meant by a real time operating system, and explain why one is needed here.", 3, [
            ("It processes inputs and responds within a guaranteed, very short time", ["guaranteed", "short time", "immediately", "within", "time limit", "real time", "instantly"]),
            ("It is designed to be reliable, responding in the same predictable way every time", ["reliable", "predictable", "predictably", "deterministic", "consistent", "always"]),
            ("A late response to the engine's sensors could damage the engine or cause an accident", ["accident", "danger", "damage", "safety", "crash", "late", "delay"]),
        ], "A real time operating system guarantees to process inputs and respond within a fixed, very short time, and it is designed to behave predictably every time. The engine management computer must react to its sensors at once: a late response could damage the engine or cause an accident.",
              command="Describe", label="2(c)(i)"),
        write("An operating system can schedule processes using round robin or first come first served. Describe **two** differences between these two scheduling algorithms.", 4, [
            ("Round robin gives each process a fixed time slice in turn", ["time slice", "time slot", "quantum", "fixed time", "in turn"]),
            ("First come first served runs each process to completion in the order it arrived", ["completion", "until it finishes", "order they arrive", "order of arrival", "first to arrive", "finish"]),
            ("Round robin interrupts a process when its time slice ends and returns it to the back of the queue; first come first served never interrupts a process", ["back of the queue", "end of the queue", "interrupt", "preempt", "stopped", "pause"]),
            ("So round robin keeps the system responsive, while under first come first served a long process makes short ones wait", ["responsive", "short jobs wait", "wait", "long process", "starv", "fair"]),
        ], "Round robin gives every process a fixed time slice in turn; when the slice ends the process is interrupted and sent to the back of the queue. First come first served runs each process to completion in the order it arrived and never interrupts it. Round robin therefore keeps the system responsive when many processes are running, while under first come first served one long process makes all the short ones behind it wait.",
              command="Describe", label="2(c)(ii)"),
        write("Describe the purpose of the BIOS.", 3, [
            ("It runs when the computer is switched on, from ROM or flash memory", ["switched on", "turned on", "starts", "rom", "flash", "boot"]),
            ("It carries out the power on self test (POST), checking that the hardware is working", ["post", "self test", "check", "hardware", "test"]),
            ("It loads the bootstrap loader, which loads the operating system from secondary storage into RAM", ["load", "operating system", "bootstrap", "boot loader", "into ram"]),
        ], "The BIOS is stored in ROM or flash memory and runs as soon as the computer is switched on. It carries out the power on self test to check that the hardware is working, then runs the bootstrap loader, which loads the operating system from secondary storage into RAM.",
              command="Describe", label="2(c)(iii)"),
        write("State **one** use of a virtual machine, other than running intermediate code.", 1, [
            ("Running a different operating system inside the current one, testing software safely in isolation, or running old software", ["different operating system", "another operating system", "test", "isolat", "sandbox", "old software", "legacy", "server", "emulat", "emulator"]),
        ], "Running another operating system inside the current one, for example to test software safely without affecting the real computer.",
              command="State", label="2(d)(i)"),
        write("Some programs are compiled into intermediate code rather than into machine code. Explain **one** advantage of this.", 3, [
            ("The same intermediate code can run on any platform that has a virtual machine for it", ["any processor", "any platform", "different platforms", "portable", "any computer", "virtual machine", "cross platform"]),
            ("So the program only needs to be compiled once, not once for every type of processor", ["compiled once", "once", "not recompile", "every type", "single version"]),
            ("And the source code does not have to be distributed, so it stays protected", ["source code", "protect", "not distributed", "hidden", "cannot see"]),
        ], "Intermediate code, such as bytecode, runs on any platform that has a virtual machine for it, so the program is compiled once rather than separately for every type of processor. The source code does not have to be shared, so it stays protected.",
              command="Explain", label="2(d)(ii)"),

        # ---------------------------------------------------- 3 databases and compression
        write("Define each of these database terms:\n\n- entity\n- field\n- primary key\n- index", 4, [
            ("Entity: a thing about which data is stored, such as a member, represented by a table", ["thing", "object", "about which", "table", "real world"]),
            ("Field: one item of data stored about every record, a column of a table, such as surname", ["column", "attribute", "single item", "one item", "category"]),
            ("Primary key: a field that uniquely identifies each record", ["unique", "uniquely"]),
            ("Index: a list of key values and where each record is stored, used to find records quickly", ["quick", "quickly", "fast", "location", "position", "look up", "lookup", "search"]),
        ], "An entity is a thing about which data is stored, such as a member, and becomes a table. A field is one item of data stored for every record, a column such as surname. A primary key is a field whose value uniquely identifies each record. An index is a list of key values with the position of each record, so records can be found quickly.",
              command="Define", label="3(a)"),
        rows("Tick (✓) one box in each row to identify the type of relationship between each pair of tables.",
             ["One to one", "One to many", "Many to many"],
             [("tblMember to tblBooking", "One to many"), ("tblClass to tblBooking", "One to many")],
             model="One member can make many bookings, but each booking is for one member. In the same way one class can have many bookings, but each booking is for one class.",
             figure="**tblMember** (memberID, surname, phone)\n\n**tblClass** (classID, className, instructor)\n\n**tblBooking** (bookingID, memberID, classID, bookingDate)",
             label="3(b)(i)",
             lead="A gym uses a relational database to store its members, its classes and the bookings members make. Each booking is for one member and one class."),
        sql("Write the SQL to select the memberID and bookingDate from tblBooking for every booking of the class whose className is Yoga.",
            GYM, "SELECT memberID, bookingDate\nFROM tblBooking, tblClass\nWHERE tblBooking.classID = tblClass.classID\nAND className = 'Yoga'",
            [("SELECT memberID, bookingDate", "sorted(fields()) == ['bookingdate', 'memberid']"),
             ("FROM tblBooking and tblClass, or an INNER JOIN of the two tables", "sorted(tables()) == ['tblbooking', 'tblclass']"),
             ("Joins the tables: tblBooking.classID = tblClass.classID", "uses(r'tblbooking\\.classid\\s*=\\s*tblclass\\.classid', r'tblclass\\.classid\\s*=\\s*tblbooking\\.classid')"),
             ("Picks out the Yoga class: className = 'Yoga'", "uses(r'classname\\s*=\\s*.yoga.')"),
             ("Returns the member and date of every Yoga booking, and nothing else", "same_rows(\"SELECT memberID, bookingDate FROM tblBooking, tblClass WHERE tblBooking.classID = tblClass.classID AND className = 'Yoga'\")")],
            model="The join condition matches each booking with its own class. An INNER JOIN tblClass ON tblBooking.classID = tblClass.classID with WHERE className = 'Yoga' is equally correct. Bookings 501, 503 and 505 are returned.",
            wrong=["SELECT memberID, bookingDate FROM tblBooking, tblClass WHERE className = 'Yoga'",
                   "SELECT memberID, bookingDate FROM tblBooking WHERE classID = 10"],
            label="3(b)(ii)"),
        write("Give **two** problems that can occur in a database that has not been normalised.", 2, [
            ("Data is duplicated, which wastes storage space", ["duplicat", "redundant", "redundancy", "repeated", "same data stored", "wast"]),
            ("Updates can leave different copies of the data inconsistent, or data can be lost when a record is deleted", ["inconsistent", "inconsistency", "inconsistencies", "anomaly", "anomalies", "update", "out of date", "deleted", "lost", "integrity"]),
        ], "The same data is stored many times, which wastes space, and when it changes some copies may be updated and others not, leaving the database inconsistent. Deleting a record can also remove data that is still needed.",
              command="Give", label="3(c)"),
        write("The database follows the ACID rules. Define the meaning of these rules:\n\n- consistency\n- durability", 4, [
            ("Consistency: a transaction can only take the database from one valid state to another", ["valid state", "valid", "rules", "consistent state"]),
            ("A transaction that would break the rules, such as referential integrity, is not allowed", ["integrity", "break the rules", "not allowed", "rejected", "constraints"]),
            ("Durability: once a transaction has been committed, its changes are permanent", ["committed", "permanent", "permanently", "remain", "saved"]),
            ("Even if there is a power cut or a system failure straight afterwards, because the changes are stored in non volatile storage", ["power", "failure", "crash", "non volatile", "secondary storage", "written to disk"]),
        ], "Consistency: every transaction takes the database from one valid state to another, so a transaction that would break its rules, such as referential integrity, is not allowed. Durability: once a transaction has been committed its changes are permanent, kept in non volatile storage, so they survive a power cut or crash.",
              command="Define", label="3(d)(i)"),
        boxes("Name the other **two** ACID rules.", [("A", ["atomicity"]), ("I", ["isolation"])],
              model="Atomicity and isolation.", label="3(d)(ii)"),
        table("Complete the table to show the compressed description. The codes for positions 1 to 3 have been given.",
              ["Position", "Code"],
              [["1", "0000"], ["2", "0001"], ["3", "0010"], ["4", "=0001"], ["5", "=0011"], ["6", "=0001"],
               ["7", "=0100"], ["8", "=0001"], ["9", "=0010"]],
              model="The description is gym, space, mat, space, and, space, yoga, space, mat, so the codes are 0000 0001 0010 0001 0011 0001 0100 0001 0010.",
              figure="| Code | Entry |\n|---|---|\n| 0000 | gym |\n| 0001 | (a space) |\n| 0010 | mat |\n| 0011 | and |\n| 0100 | yoga |\n| 0101 | bag |",
              width=8, label="3(e)",
              lead="The gym's online shop compresses its product descriptions using dictionary coding. Each word and each space is replaced by its code from the dictionary below. The description of one product is: gym mat and yoga mat"),

        # ---------------------------------------------------- 4 the web and security
        boxes("Complete the HTML for the page by writing the missing items (1) to (6).",
              [("(1)", ["h1"]), ("(2)", ["src"]), ("(3)", ["href"]), ("(4)", ["Login here"]), ("(5)", ["ul"]), ("(6)", ["li"])],
              model="The main heading uses h1, an image's file is given by src, a link's address by href and the link text sits between the a tags. A bulleted list is a ul, and each item in it is an li.",
              figure=BANK_HTML, label="4(a)",
              lead="Northgate Bank is an online bank. Its home page shows the main heading \"Northgate Bank\", the paragraph \"Bank safely from home.\", the image logo.png with the alternative text \"Northgate logo\", the words \"Login here\" as a link to the login page at https://www.northgatebank.co.uk/login.html, and a bulleted list of two accounts: \"Current account\" and \"Savings account\"."),
        write("Explain why the bank stores a hash of each customer's password rather than the password itself.", 2, [
            ("A hash cannot be reversed to find the password", ["cannot be reversed", "one way", "irreversible", "cannot be undone", "cannot get the password", "cannot work out"]),
            ("So if the database is stolen the passwords are not revealed; at login the password entered is hashed and compared with the stored hash", ["stolen", "hacked", "breach", "compared", "compare", "matches"]),
        ], "Hashing is one way: the hash cannot be turned back into the password. If the database were stolen the passwords would not be revealed. When a customer logs in, the password they enter is hashed and compared with the stored hash.",
              command="Explain", label="4(b)(i)"),
        write("The bank's app sends customers' payment instructions to the bank's servers. Discuss how symmetric and asymmetric encryption can be used to protect this data.\n\n"
              "You should include the following in your answer:\n\n- how encryption works, and the difference between symmetric and asymmetric encryption\n"
              "- the benefits and drawbacks of each type in this scenario\n- a conclusion that justifies how the bank should use them.", 9, [
            ("Encryption uses an algorithm and a key to turn plaintext into ciphertext that cannot be understood without the key", ["algorithm", "key", "ciphertext", "plaintext", "scrambl", "cannot be understood", "meaningless"]),
            ("Symmetric: the same key is used to encrypt and decrypt", ["same key"]),
            ("Asymmetric: data encrypted with the recipient's public key can only be decrypted with their private key", ["public key", "private key"]),
            ("Symmetric benefit: it is fast, so it suits large amounts of data", ["fast", "quick", "quickly", "efficient", "efficiently", "large amounts", "less processing"]),
            ("Symmetric drawback: the key must be shared, and if it is intercepted the data can be read", ["shared", "share the key", "intercept", "key exchange", "send the key", "distribut"]),
            ("Asymmetric benefit: the private key is never sent, so keys can be exchanged securely", ["never sent", "never shared", "kept secret", "secure exchange", "only the bank"]),
            ("Asymmetric drawback: it is much slower, needing more processing", ["slower", "slow", "more processing", "computational", "intensive"]),
            ("Asymmetric keys also let the bank prove its identity with digital signatures or certificates", ["signature", "certificate", "authenticat", "verify", "genuine"]),
            ("Conclusion: use asymmetric encryption to exchange a symmetric session key, then symmetric encryption for the data, as TLS does", ["both", "session key", "hybrid", "exchange the key", "tls", "https", "combination", "on balance", "in conclusion", "to conclude", "overall", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "Encryption uses an algorithm and a key to turn plaintext into ciphertext, which is meaningless to anyone without the key. In symmetric encryption the same key encrypts and decrypts. It is fast, which suits the large number of payments the bank handles, but both sides need the key, and if it is intercepted while being shared every message can be read. In asymmetric encryption the app encrypts with the bank's public key, and only the bank's private key, which is never sent anywhere, can decrypt it, so no secret has to be shared; the bank's keys can also sign data and certificates, so the app knows it is really talking to the bank. However, asymmetric encryption needs far more processing and is too slow for every message. The bank should use both, as TLS does: asymmetric encryption to agree a symmetric session key securely, then fast symmetric encryption with that key for the payment data.",
              command="Discuss", label="4(b)(ii)"),

        # ---------------------------------------------------- 5 data representation and logic
        calc("Perform binary addition on these two unsigned binary numbers. Show your working.\n\n0110 1101 + 0101 1011", "11001000", 2, [
            ("Shows the carries in the working", ["carry", "carries", "carried"])],
             model="Working from the right, each column where the bits and the carry make 2 or 3 writes 0 or 1 and carries 1. The answer is 1100 1000, which is 200 (109 + 91).",
             numeric=False, label="5(a)"),
        calc("Perform binary subtraction on these two unsigned binary numbers: subtract 0011 1001 from 1011 0100. Show your working.", ["01111011", "1111011"], 2, [
            ("Shows the borrows in the working", ["borrow", "borrows", "borrowed"])],
             model="Working from the right and borrowing where the top bit is smaller, the answer is 0111 1011, which is 123 (180 subtract 57).",
             numeric=False, label="5(b)"),
        ans("Convert the denary number 205 into 8 bit binary.", ["11001101"], model="205 = 128 + 64 + 8 + 4 + 1, so 1100 1101.", width=10, label="5(c)"),
        ans("Convert the binary number 1110 0011 into a denary number.", "227", numeric=True,
            model="128 + 64 + 32 + 2 + 1 = 227.", width=6, label="5(d)"),
        ans("Identify the name of the logic gate from this truth table.", ["XOR", "XOR gate", "exclusive or", "EOR"],
            model="The output is 1 when exactly one input is 1, so it is XOR.", width=10, label="5(e)",
            figure="| A | B | P |\n|---|---|---|\n| 0 | 0 | 0 |\n| 0 | 1 | 1 |\n| 1 | 0 | 1 |\n| 1 | 1 | 0 |"),
        ans("Use De Morgan's law to simplify P = ¬(¬A ∨ B)", A_NOT_B,
            model="Change ∨ to ∧ and negate each term: ¬¬A ∧ ¬B, and the double negation cancels, giving A ∧ ¬B.", width=16, label="5(f)(i)"),
        ans("Use De Morgan's law to write P = ¬(A ∧ B) without brackets.", NOT_A,
            model="Change ∧ to ∨ and negate each term: ¬A ∨ ¬B.", width=16, label="5(f)(ii)"),
        table("Logic gates can be combined to make an adder. Complete the truth table for a half adder.", ["A", "B", "Sum", "Carry"],
              [["0", "0", "=0", "=0"], ["0", "1", "=1", "=0"], ["1", "0", "=1", "=0"], ["1", "1", "=0", "=1"]],
              groups=[("Sum column: 0, 1, 1, 0", [0, 2, 4, 6]), ("Carry column: 0, 0, 0, 1", [1, 3, 5, 7])], numeric=True,
              model="The sum is A XOR B and the carry is A AND B: 1 + 1 is 10 in binary, sum 0 carry 1.", label="5(g)(i)"),
        write("State how full adders are combined to add two 8 bit numbers.", 1, [
            ("Eight full adders are chained, with the carry out of each connected to the carry in of the next", ["carry out", "carry in", "chain", "connected", "ripple", "cascade", "next adder"]),
        ], "Eight full adders are chained together, the carry out of each one becoming the carry in of the next.",
              command="State", label="5(g)(ii)"),

        # ---------------------------------------------------- 6 networks
        tick("Tick (✓) one box to identify whether the lessons are delivered over a Local Area Network (LAN) or a Wide Area Network (WAN).",
             ["LAN", "*WAN"], "The students are spread around the world, so the lessons travel over a WAN, the internet.", label="6(a)",
             lead="Cloudberry Tutors runs live online lessons that students around the world join from their web browsers at https://www.cloudberrytutors.co.uk."),
        write("Describe the purpose of each of these devices in a student's home network:\n\n- a router\n- a wireless access point", 6, [
            ("Router: forwards packets between the home network and the internet", ["forward", "between networks", "internet", "other networks", "route"]),
            ("It uses IP addresses to send each packet towards its destination", ["ip address", "destination", "address"]),
            ("It gives devices local IP addresses and acts as the gateway to the internet service provider", ["assign", "dhcp", "gateway", "isp", "service provider", "nat"]),
            ("Wireless access point: lets wireless devices join the network", ["wireless devices", "wirelessly", "join", "connect"]),
            ("It sends and receives data as radio waves (WiFi)", ["radio", "wifi", "signal", "waves"]),
            ("It links the wireless devices to the wired network or router", ["wired network", "router", "switch", "wired", "links"]),
        ], "The router connects the home network to the internet: it forwards packets between the two networks, using IP addresses to send each one towards its destination, gives each device in the home a local IP address and acts as the gateway to the service provider. The wireless access point lets laptops and phones join the network: it sends and receives data as radio waves and links the wireless devices to the wired part of the network and the router.",
              command="Describe", label="6(b)"),
        write("Explain how a student's computer finds the IP address of www.cloudberrytutors.co.uk using the Domain Name System (DNS), including what happens when the first DNS server does not hold the address.", 6, [
            ("The computer checks its own cache, then sends the domain name to a DNS server, usually its service provider's", ["cache", "resolver", "isp", "sends the domain", "dns server", "request"]),
            ("The DNS server looks the domain name up in its records", ["look", "records", "table", "database", "matches"]),
            ("If it holds the address, it returns the IP address to the computer", ["returns", "sends back", "ip address"]),
            ("If not, the request is passed on to other DNS servers: a root server, then the server for .uk, then the server for the domain", ["passed", "another dns", "other dns", "root", "top level", "tld", "higher", "authoritative", "uk"]),
            ("The IP address is returned and stored in caches so later requests are faster", ["cache", "stored", "saved", "later", "next time"]),
            ("The browser then sends its request to the web server at that IP address, which returns the page", ["https", "http", "request", "web server", "page", "connect"]),
        ], "The computer first checks its own cache. If the address is not there, it sends the domain name to a DNS server, usually its service provider's, which looks the name up in its records. If that server does not hold it, the request is passed on: a root server directs it to the server for .uk, which directs it to the server responsible for cloudberrytutors.co.uk, which holds the IP address. The address is sent back to the computer, and is cached along the way so that later requests are answered faster. The browser then sends its HTTPS request to the web server at that IP address, which returns the page.",
              command="Explain", label="6(c)"),
        write("Cloudberry Tutors stores students' names, ages, contact details and recordings of lessons. Discuss the different cyber threats to the company and its students, and the measures it could take to keep its systems and users as safe as possible.\n\n"
              "You should include the following in your answer:\n\n- the different types of threats that exist online and the risks they may pose\n"
              "- the different methods that can be used to reduce or prevent each threat\n- how effective each method is at protecting the systems and users in this scenario.", 12, [
            ("Malware, such as viruses, worms or ransomware", ["malware", "virus", "worm", "trojan", "ransomware", "spyware"]),
            ("Which could corrupt or encrypt data, steal it, or stop lessons running", ["corrupt", "encrypt", "delete", "steal", "stop", "damage", "lock"]),
            ("Phishing emails or messages that trick staff or students into revealing passwords", ["phishing", "trick", "fake email", "fake website", "social engineering"]),
            ("Hackers gaining unauthorised access, for example by brute force or SQL injection", ["hack", "unauthorised", "unauthorized", "brute force", "sql injection"]),
            ("Denial of service attacks that flood the servers so students cannot join lessons", ["denial of service", "dos", "ddos", "flood", "overload"]),
            ("Interception of data, such as lesson recordings, as it crosses the internet", ["intercept", "eavesdrop", "sniff", "man in the middle"]),
            ("Anti malware software kept up to date, with regular backups so data can be restored", ["anti", "antivirus", "backup", "back up", "restore", "update", "patch"]),
            ("A firewall to block unauthorised traffic", ["firewall"]),
            ("Strong passwords and two factor authentication for staff and students", ["two factor", "2fa", "strong password", "multi factor", "authentication"]),
            ("Encrypting data in transit with HTTPS, and encrypting stored data", ["encrypt", "https", "tls", "ssl"]),
            ("Training staff and students to recognise phishing, and access levels so users see only what they need", ["training", "educat", "access level", "permissions", "least privilege", "aware"]),
            ("Evaluation: no single measure is enough, so a layered combination is most effective, and training matters because technology cannot stop people being tricked", ["no single", "combination", "layer", "most effective", "effective", "evaluat", "overall", "conclusion"]),
        ], "Malware such as ransomware could encrypt the company's data and recordings and stop lessons running until a ransom is paid, while spyware could steal students' personal data. Up to date anti malware software reduces this risk, and regular backups kept offline mean data can be restored without paying, which makes ransomware far less damaging. Phishing emails could trick staff or students into giving away passwords; training people to recognise them is effective but never complete, so two factor authentication is needed as well, because a stolen password alone is then not enough. Hackers might try brute force attacks or SQL injection to reach the database: strong passwords, limits on login attempts, input sanitisation and a firewall that blocks unauthorised traffic all reduce this. A denial of service attack could flood the servers so no lessons can run; the company can use a provider that filters this traffic, although a large attack is hard to stop completely. Lesson recordings and logins could be intercepted, so all traffic should use HTTPS and stored data should be encrypted, which makes stolen data useless. Access levels should mean each person can only see what they need. Because these students are children, the data is especially sensitive. No single measure is enough: the most effective approach is layered, combining technical measures with training and backups so that if one layer fails, another still protects the students.",
              command="Discuss", label="6(d)"),
    ],
)


# ===================================================================== H446/02 C

MERGE_SORT = """```pseudo
01 procedure mergeSort(items, low, high)
02     if low < high then
03         middle = (low + high) DIV 2
04         mergeSort(items, low, middle)
05         mergeSort(items, middle + 1, high)
06         merge(items, low, middle, high)
07     endif
08 endprocedure
09
10 procedure merge(items, low, middle, high)
11     temp = []
12     i = low
13     j = middle + 1
14     while i <= middle AND j <= high
15         if items[i] <= items[j] then
16             temp.append(items[i])
17             i = i + 1
18         else
19             temp.append(items[j])
20             j = j + 1
21         endif
22     endwhile
23     while i <= middle
24         temp.append(items[i])
25         i = i + 1
26     endwhile
27     while j <= high
28         temp.append(items[j])
29         j = j + 1
30     endwhile
31     for k = 0 to temp.length - 1
32         items[low + k] = temp[k]
33     next k
34 endprocedure
```"""

DESCENDING = ["if items[i] >= items[j] then", "if items[i] > items[j] then", "if items[j] <= items[i] then",
              "if items[j] < items[i] then", "if items[i] >= items[j]", "if items[i] > items[j]",
              "if items[j] <= items[i]", "if items[j] < items[i]", "if items[i] >= items[j]:", "if items[i] > items[j]:"]

SEARCHES = """| Search algorithm | Worst case time | Average case time | Worst case space |
|---|---|---|---|
| Linear | O(n) | O(n) | O(1) |
| Binary | O(log n) | O(log n) | O(1) |"""

STACK_INIT = '''class UndoStack:
    def __init__(self, size):
        self.items = [""] * size
        self.top = -1
'''

PUSH = '''
    def push(self, data):
        if self.top == len(self.items) - 1:
            return False
        self.top = self.top + 1
        self.items[self.top] = data
        return True
'''

POP = '''
    def pop(self):
        if self.top == -1:
            return False
        data = self.items[self.top]
        self.top = self.top - 1
        return data
'''

MAIN = '''

stack = UndoStack(8)
for i in range(8):
    action = input("Enter an action: ")
    stack.push(action)
for i in range(8):
    print(stack.pop())
'''

ACTIONS = ["Type", "Bold", "Cut", "Paste", "Italic", "Font", "Colour", "Delete"]

ROUTES = """**Fig. 5**: the routes. Each route can only be flown from the first depot to the second.

| From | To | Cost (£) |
|---|---|---|
| A | B | 3 |
| A | C | 6 |
| A | D | 9 |
| B | C | 2 |
| B | E | 8 |
| C | D | 1 |
| C | F | 7 |
| D | F | 3 |
| D | G | 10 |
| E | H | 6 |
| F | G | 2 |
| F | H | 9 |
| G | H | 3 |"""

READINGS = """```pseudo
01 array readings[8]
02 readings = [12, 7, 19, 4, 15, 9, 21, 6]
03 total = 1
04 for i = 0 to readings.length
05     total = total + readings[i]
06 next i
07 average = total / readings.length
08 array high[8]
09 count = 0
10 for j = 0 to readings.length - 1
11     if readings[j] < average then
12         high[count] = readings[j]
13         count = count + 1
14     endif
15 next i
16 print(count)
```"""

TREE_INSERT = r"""```text
            50
          /    \
        25      75
       /  \    /  \
     12   37  62   88
```"""

TREE_WALK = r"""```text
          M
        /   \
       F     T
      / \     \
     B   H     W
        /
       G
```"""

TRACK = '''class Track:
    def __init__(self, title):
        self.title = title        # private
        self.nextTrack = None     # private

    def getTitle(self):
        return self.title

    def setNextTrack(self, track):
        self.nextTrack = track
'''

GET_NEXT = '''
    def getNextTrack(self):
        return self.nextTrack
'''

SET_TITLE = '''
    def setTitle(self, newTitle):
        self.title = newTitle
'''

TRACK_FULL = TRACK + GET_NEXT + SET_TITLE

PLAYLIST_INIT = '''

class Playlist:
    def __init__(self):
        self.headTrack = None     # private
'''

OUTPUT_LIST = '''
    def outputList(self):
        returnValue = ""
        current = self.headTrack
        while current is not None:
            returnValue = returnValue + current.getTitle() + " "
            current = current.getNextTrack()
        return returnValue
'''

INSERT = '''
    def insertTrack(self, title):
        newTrack = Track(title)
        if self.headTrack is None:
            self.headTrack = newTrack
        else:
            current = self.headTrack
            while current.getNextTrack() is not None:
                current = current.getNextTrack()
            current.setNextTrack(newTrack)
'''

TRACK_DESIGN = """```pseudo
class: Track
attributes:
    private title : string
    private nextTrack : Track
methods:
    new(title)
    getTitle()
    getNextTrack()
    setTitle(newTitle)
    setNextTrack(track)
```"""

PLAYLIST_DESIGN = """```pseudo
class: Playlist
attributes:
    private headTrack : Track
methods:
    new()
    insertTrack(title)
    outputList()
```"""

# Three tracks linked by hand, for testing outputList before insertTrack exists.
BUILT = ("p = Playlist()\na = Track('Intro')\nb = Track('Rise')\nc = Track('Outro')\n"
         "a.setNextTrack(b)\nb.setNextTrack(c)\np.headTrack = a\n")

METHODS = ["decomposition", "backtracking", "data mining", "heuristics", "heuristic", "performance modelling",
           "performance modeling", "pipelining", "visualisation", "visualization", "problem recognition",
           "divide and conquer", "thinking ahead", "thinking procedurally", "thinking logically", "thinking concurrently",
           "concurrency", "problem decomposition"]

H446_02_C = Paper(
    slug="h446-paper-2-c",
    title="A Level Computer Science Paper 2 C: Algorithms and Programming",
    course="A Level Computer Science", board="OCR", code="H446/02",
    minutes=150, marks=140, accent=ACC, spec="H446", full=True,
    blurb="A full length H446/02 paper: bubble, insertion and merge sorts; a 9 mark comparison of linear and binary search with Big O; performance modelling; a stack class to write and use; a 9 mark discussion of a four stage pipeline; Dijkstra's algorithm and A*; IDEs, scope and parameters; finding errors in an algorithm; binary search trees; then a Section B on a playlist stored as a linked list of objects, ending with a 12 mark comparison.",
    calculator="You must not use a calculator.",
    instructions=["Write program code in Python, so it can be run and marked here.",
                  "The 9 and 12 mark questions earn a mark for each relevant point here; the real exam marks them in levels."],
    questions=[
        # ---------------------------------------------------- Section A
        write("Describe the steps a bubble sort takes to sort items into descending order.", 5, [
            ("It compares each pair of adjacent items, starting with the first two", ["adjacent", "pair", "neighbour", "next to", "first two"]),
            ("If the first item is smaller than the second, they are swapped", ["smaller", "less than", "swap"]),
            ("It moves along one place and repeats to the end of the list, which completes one pass", ["moves along", "next pair", "end of the list", "pass"]),
            ("After each pass the smallest unsorted item has reached its final place at the end", ["smallest", "final place", "at the end", "last"]),
            ("Passes are repeated until a pass makes no swaps, or until n minus 1 passes have been made", ["no swaps", "repeat", "until", "sorted", "passes"]),
        ], "Starting at the first two items, compare each pair of adjacent items and swap them if the first is smaller than the second. Move along one place and repeat until the end of the list: that is one pass, and the smallest item has now reached the end. Repeat the passes, each one stopping one place earlier, until a pass makes no swaps or n minus 1 passes have been made.",
              command="Describe", label="1(a)(i)", section="Section A", section_note="Answer all the questions in this section."),
        write("Ali and Bea have both written a bubble sort to put these numbers into descending order:\n\n9 8 7 6 5 3 4 2 1\n\nAli's version always completes eight passes. Bea's version completes only two. Explain how Bea may have made her version more efficient than Ali's.", 2, [
            ("Bea uses a flag to record whether any swap is made during a pass", ["flag", "swapped", "record whether", "boolean", "variable"]),
            ("The sort stops after a pass with no swaps: the first pass swaps 3 and 4, and the second pass finds nothing to swap", ["no swaps", "stops", "terminates", "ends", "second pass", "3 and 4"]),
        ], "Bea's sort sets a flag whenever a swap is made and stops after any pass in which no swaps were made. The first pass swaps 3 and 4, which sorts the list, and the second pass makes no swaps, so the sort ends.",
              command="Explain", label="1(a)(ii)"),
        write("Describe how an insertion sort can be used to put the following data into ascending order.\n\n42 17 29 8", 5, [
            ("The first item, 42, is treated as a sorted list, and 17 is taken next", ["42 is sorted", "sorted list", "second item", "17"]),
            ("17 is compared with 42 and inserted before it: 17, 42, 29, 8", ["17 42 29 8", "17 before 42"]),
            ("29 is compared with 42, which moves up one place, then with 17, and is inserted between them: 17, 29, 42, 8", ["17 29 42 8", "29 between", "between 17 and 42"]),
            ("8 is compared with 42, 29 and 17 in turn, and each of them moves up one place", ["each move", "moves up", "shift", "compared with 42", "8 is compared"]),
            ("8 is inserted at the front, giving 8, 17, 29, 42", ["8 17 29 42"]),
        ], "42 on its own is a sorted list. 17 is compared with 42 and inserted before it: 17, 42, 29, 8. 29 is compared with 42, which moves up a place, then with 17, so it is inserted between them: 17, 29, 42, 8. 8 is compared with 42, 29 and 17, each of which moves up a place, and it is inserted at the front: 8, 17, 29, 42.",
              command="Describe", label="1(b)"),
        boxes("The merge sort in Fig. 1 sorts an array of integers into ascending order. Identify which of the two procedures is recursive, and give the line numbers of the recursive calls.",
              [("Recursive procedure", ["mergeSort", "merge sort"]), ("Line of the first recursive call", ["04", "4", "line 4", "line 04"]),
               ("Line of the second recursive call", ["05", "5", "line 5", "line 05"])],
              groups=[("mergeSort", [0]), ("Lines 04 and 05", [1, 2])],
              model="mergeSort calls itself on lines 04 and 05, once for each half. merge is not recursive.",
              figure="**Fig. 1**\n\n" + MERGE_SORT, label="1(c)(i)"),
        ans("Identify the type of iteration used in lines 14 to 22.",
            ["condition controlled", "condition controlled iteration", "condition controlled loop", "condition-controlled",
             "condition-controlled iteration", "while", "while loop", "indefinite", "indefinite iteration"],
            model="A while loop, which is condition controlled iteration.", width=22, label="1(c)(ii)"),
        write("Describe the role of the procedure merge in the merge sort.", 3, [
            ("It combines two adjacent sections of the array that are already sorted, low to middle and middle + 1 to high", ["sorted", "sections", "halves", "sublists", "combine", "adjacent"]),
            ("It repeatedly compares the front items of the two sections and copies the smaller into temp", ["compare", "smaller", "front", "temp", "first item"]),
            ("It copies any items left over, then copies temp back so that the whole section is sorted", ["left over", "remaining", "copies back", "copy back", "back into", "sorted section"]),
        ], "merge takes two neighbouring sections of the array that are each already sorted. It repeatedly compares the front item of each section and copies the smaller into temp, then copies whatever is left in either section, and finally copies temp back over the two sections, which are now one sorted section.",
              command="Describe", label="1(c)(iii)"),
        boxes("The algorithm needs to be changed to sort the array into descending order. Identify the line number that needs to be changed and write the amended line of code.",
              [("Line number", ["15"]), ("Amended line of code", DESCENDING)],
              model="Line 15 becomes if items[i] >= items[j] then, so the larger front item is copied first.", label="1(c)(iv)"),
        write("Explain why merge sort is described as a divide and conquer algorithm.", 2, [
            ("The problem is repeatedly divided into smaller problems: the list is split in half until each part holds one item", ["divid", "split", "half", "smaller", "one item", "subproblem"]),
            ("The solutions to the smaller problems are then combined, by merging, to solve the whole problem", ["combin", "merg", "solution", "whole"]),
        ], "Merge sort divides the problem into smaller problems, splitting the list in half again and again until each part holds one item, which is already sorted. It then conquers by combining the solutions, merging the parts back together in order until the whole list is sorted.",
              command="Explain", label="1(c)(v)"),
        write("A national library catalogue holds 30 million records in an array, sorted by ISBN. Librarians search for records by ISBN many times a day, and new records are added every week. The catalogue can be searched using a linear search or a binary search.\n\n"
              "Compare the use of a linear search and a binary search in this scenario.\n\nYou should include the following in your answer:\n\n"
              "- the features and preconditions of a linear search and a binary search\n- the benefits and drawbacks of each search in this scenario\n"
              "- a conclusion justifying which search should be used.\n\nYou should refer to the Big O complexities in your answer.", 9, [
            ("Linear search checks each record in turn from the start until the target is found or the end is reached", ["in turn", "one by one", "sequential", "every record", "from the start"]),
            ("Linear search has no precondition: it works on data in any order", ["unsorted", "no precondition", "any order", "not sorted", "does not need"]),
            ("Binary search repeatedly checks the middle record and discards the half that cannot contain the target", ["middle", "discard", "half", "halves"]),
            ("Binary search requires the data to be sorted, which the catalogue already is", ["sorted", "precondition", "in order"]),
            ("Linear search is O(n): in the worst case all 30 million records are checked", ["o(n)", "30 million", "linear time", "every record", "worst case"]),
            ("Binary search is O(log n): at most about 25 comparisons for 30 million records", ["log", "25", "24", "logarithmic"]),
            ("Both need O(1) space, so memory does not decide between them", ["o(1)", "space", "memory", "constant"]),
            ("Drawback of binary search: each new record must be inserted in the right place to keep the array sorted", ["insert", "keep it sorted", "re sort", "resort", "sorted after", "new records", "maintain"]),
            ("Conclusion: binary search, because searches happen many times a day and it is far faster on so many records", ["conclusion", "should use binary", "binary search should", "binary is better", "recommend", "on balance", "in conclusion", "to conclude", "overall", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "A linear search checks each record in turn from the start until it finds the ISBN or reaches the end. It has no precondition, so it works on unsorted data, but it is O(n): in the worst case all 30 million records are checked. A binary search checks the middle record and discards the half that cannot contain the ISBN, repeating until it is found. Its precondition is that the data is sorted, which the catalogue already is, and it is O(log n): at most about 25 comparisons for 30 million records. Both use O(1) space. The drawback of binary search is that every new record must be inserted in the correct place to keep the array sorted, which takes time, but that happens weekly while searches happen many times a day. Binary search should be used, because it is millions of times faster on a catalogue of this size.",
              command="Compare", label="2(a)", figure=SEARCHES),
        write("The library wants to launch a new online search system. Describe what is meant by performance modelling.", 3, [
            ("Using mathematical or simulated models to predict how a system will behave", ["model", "simulat", "predict", "mathematical", "estimate"]),
            ("Under different loads, such as many users at once, without having to test the real system", ["load", "many users", "stress", "before", "real system", "different conditions"]),
            ("So that problems such as bottlenecks can be found early, and the system's speed and capacity can be judged", ["bottleneck", "problem", "slow", "capacity", "response time", "speed", "early"]),
        ], "Performance modelling uses mathematical models or simulations to predict how a system will behave under different loads, such as thousands of users at once, without needing to build or risk the real system. It shows up bottlenecks early and lets the designers judge whether the system will be fast enough.",
              command="Describe", label="2(b)(i)"),
        write("Explain how the library could use performance modelling before it launches the new search system.", 2, [
            ("Simulate thousands of people searching at the same time to measure the response times", ["simulat", "thousands", "many users", "at the same time", "response time", "peak"]),
            ("So it can decide whether more servers or a faster search method are needed before launch, avoiding a slow or crashing system", ["more servers", "upgrade", "before launch", "avoid", "crash", "capacity", "bottleneck", "improve"]),
        ], "The library could simulate thousands of people searching at the same busy time and measure the response times, so that it can add servers or improve the search before launch rather than finding out when the real system slows down or crashes.",
              command="Explain", label="2(b)(ii)"),
        boxes("Show the contents of the stack and the value of top after one item is popped, and then Cut and Paste are pushed, in that order.",
              [("Index 2", ["Cut"]), ("Index 3", ["Paste"]), ("top", ["3"])],
              groups=[("Cut at index 2 and Paste at index 3", [0, 1]), ("top = 3", [2])],
              model="Popping removes Delete and sets top to 1. Cut is pushed into index 2, over the old Delete, and Paste into index 3, so top is 3.",
              figure="| Index | Item |\n|---|---|\n| 3 | |\n| 2 | Delete |\n| 1 | Bold |\n| 0 | Type |\n\ntop = 2",
              label="3(a)",
              lead="A text editor keeps the actions a user carries out in a stack, so that they can be undone. The stack is held in an array called items, indexed from 0, and top holds the index of the item at the top of the stack. top is `-1` when the stack is empty."),
        prog("The stack is implemented as a class, UndoStack. The method push takes an item as a parameter. If the stack is full it returns False; otherwise it adds the item at the next free position, updates top and returns True.\n\nWrite the method push.",
             STACK_INIT + "\n    def push(self, data):\n        pass\n",
             STACK_INIT + PUSH,
             [("Adds an item at index 0 of an empty stack and moves top to 0", T("s = UndoStack(3)\ns.push('Type')\nresult = (s.items[0], s.top)", ("Type", 0))),
              ("Each new item goes above the one before", T("s = UndoStack(3)\ns.push('Type')\ns.push('Bold')\nresult = (s.items[:2], s.top)", (["Type", "Bold"], 1))),
              ("Returns True when the item is added", T("s = UndoStack(3)\nresult = s.push('Type')", True)),
              ("Returns False and changes nothing when the stack is full", T("s = UndoStack(2)\ns.push('a')\ns.push('b')\nresult = (s.push('c'), s.items, s.top)", (False, ["a", "b"], 1)))],
             model="The stack is full when top is the last index, `len(self.items) - 1`. Otherwise add 1 to top first, then store the item at `items[top]`.",
             wrong=[STACK_INIT + PUSH.replace("len(self.items) - 1", "len(self.items)"),
                    STACK_INIT + PUSH.replace("        self.top = self.top + 1\n        self.items[self.top] = data\n",
                                              "        self.items[self.top] = data\n        self.top = self.top + 1\n")],
             label="3(b)", filename="undostack.py"),
        prog("The method pop returns the item at the top of the stack and updates top. If the stack is empty, it returns False.\n\nWrite the method pop.",
             STACK_INIT + PUSH + "\n    def pop(self):\n        pass\n",
             STACK_INIT + PUSH + POP,
             [("Returns the item at the top", T("s = UndoStack(3)\ns.push('Type')\ns.push('Bold')\nresult = s.pop()", "Bold")),
              ("Moves top down by one", T("s = UndoStack(3)\ns.push('Type')\ns.push('Bold')\ns.pop()\nresult = s.top", 0)),
              ("Items come off in the reverse of the order they went on", T("s = UndoStack(3)\nfor a in ['Type', 'Bold', 'Cut']:\n    s.push(a)\nresult = [s.pop(), s.pop(), s.pop()]", ["Cut", "Bold", "Type"])),
              ("Returns False when the stack is empty", T("s = UndoStack(3)\nresult = s.pop()", False)),
              ("top stays at `-1` when an empty stack is popped", T("s = UndoStack(3)\ns.pop()\ns.pop()\nresult = s.top", -1)),
              ("The stack still works after it has been emptied", T("s = UndoStack(3)\ns.push('a')\ns.pop()\ns.pop()\ns.push('z')\nresult = (s.pop(), s.top)", ("z", -1)))],
             model="Check for an empty stack first. Otherwise read items[top] before taking 1 off top, then return the item.",
             wrong=[STACK_INIT + PUSH + POP.replace("        if self.top == -1:\n            return False\n", ""),
                    STACK_INIT + PUSH + POP.replace("        data = self.items[self.top]\n        self.top = self.top - 1\n",
                                                    "        self.top = self.top - 1\n        data = self.items[self.top]\n")],
             label="3(c)", filename="undostack.py"),
        prog("The main program asks the user to enter 8 actions, one at a time, and pushes each one onto an UndoStack that can hold 8 items. It then pops all 8 actions and outputs them, one on each line, so that they come out in the reverse of the order they were entered.\n\nWrite the main program. The class UndoStack is given.",
             STACK_INIT + PUSH + POP + "\n\n# write the main program here\n",
             STACK_INIT + PUSH + POP + MAIN,
             [("Takes 8 actions as input, one at a time", "len(lines(run(%r))) == 8" % ACTIONS),
              ("Outputs the last action entered first", "lines(run(%r))[0] == 'Delete'" % ACTIONS),
              ("Outputs all 8 actions in the reverse of the order entered", "lines(run(%r)) == %r" % (ACTIONS, ACTIONS[::-1])),
              ("Uses the push and pop methods of an UndoStack object", "uses(r'UndoStack\\s*\\(') and uses(r'\\.push\\s*\\(') and uses(r'\\.pop\\s*\\(')"),
              ("Uses iteration rather than repeating the same lines", "count('For') + count('While') >= 2")],
             model="Create stack = UndoStack(8). One loop runs 8 times, inputting an action and pushing it; a second loop runs 8 times, printing stack.pop(). The stack reverses the order.",
             wrong=[STACK_INIT + PUSH + POP + "\n\nactions = []\nfor i in range(8):\n    actions.append(input())\nfor a in actions:\n    print(a)\n"],
             label="3(d)", filename="undostack.py"),
        write("A processor is being designed with a four stage pipeline. Each instruction is (A) fetched, (B) decoded, (C) executed and (D) has its result written back to a register, and each stage takes one time interval. The first five instructions to be processed are instructions 1, 2, 3, 4 and 5.\n\n"
              "Discuss the use of pipelining by this processor.\n\nYou should include the following in your answer:\n\n"
              "- the features of pipelining\n- how pipelining can be used to process the first five instructions\n- a conclusion justifying the use of pipelining in this scenario.", 9, [
            ("Pipelining overlaps the stages of different instructions, so several instructions are being processed at once", ["overlap", "at the same time", "simultaneous", "simultaneously", "several instructions", "different stages"]),
            ("While one instruction is decoded the next is fetched, so no stage of the processor is left idle", ["while", "idle", "next is fetched", "each stage", "busy"]),
            ("Interval 1: instruction 1 is fetched; interval 2: instruction 1 is decoded while instruction 2 is fetched", ["interval 1", "interval 2", "time 1", "1 is fetched", "2 is fetched"]),
            ("From interval 4 all four stages are busy, with instructions 1 to 4 each at a different stage", ["interval 4", "all four", "four stages", "full", "every stage"]),
            ("All five instructions are finished after 8 intervals, compared with 20 without pipelining", ["8", "eight", "20", "twenty"]),
            ("Once the pipeline is full, one instruction is completed every interval, increasing throughput", ["one instruction", "every interval", "each interval", "throughput"]),
            ("A branch means the instructions already in the pipeline may be the wrong ones, so it must be flushed", ["branch", "jump", "flush", "wrong instruction"]),
            ("An instruction that needs the result of the one before may have to wait, stalling the pipeline", ["depend", "stall", "wait", "hazard", "bubble"]),
            ("Conclusion: pipelining is worthwhile, because millions of instructions are processed, so the gain far outweighs the cost of occasional flushes", ["conclusion", "worthwhile", "justified", "outweigh", "millions", "overall", "on balance", "in conclusion", "to conclude", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "Pipelining overlaps the stages of different instructions: while one instruction is being decoded the next is being fetched, so no part of the processor is idle. In interval 1 instruction 1 is fetched; in interval 2 it is decoded while instruction 2 is fetched; by interval 4 all four stages are busy, with instruction 1 writing back, 2 executing, 3 being decoded and 4 being fetched. Instruction 5 is fetched in interval 5 and written back in interval 8, so all five finish after 8 intervals instead of the 20 needed without pipelining, and once the pipeline is full one instruction completes every interval. The gain is lost when a branch is taken, because the instructions already fetched may be the wrong ones and the pipeline must be flushed, and when an instruction needs a result that is not ready yet, which stalls it. Because this processor will handle millions of instructions, and most do not branch, pipelining greatly increases throughput and is well worth using.",
              command="Discuss", label="4"),
        write("Explain why the graph in Fig. 5 is an abstraction of the problem.", 2, [
            ("It removes details that do not matter, such as the real positions of the depots and the drones themselves", ["remov", "ignore", "unnecessary", "detail", "position", "location", "not needed", "hide", "leaves out", "does not affect the choice", "where the depots really are"]),
            ("It keeps only what is needed to find the cheapest route: depots as nodes, routes as directed edges and costs as weights", ["nodes", "edges", "weights", "costs", "only what", "keeps", "direction"]),
        ], "The graph leaves out everything that does not affect the choice of route, such as where the depots really are, the weather and the drones themselves. It keeps only what is needed: the depots as nodes, the routes as directed edges and the cost of each route as its weight.",
              command="Explain", label="5(a)", figure=ROUTES,
              lead="A delivery company's drones fly between depots along set routes. Some routes can only be flown one way because of air traffic rules. The routes, and the cost of flying each one in pounds, are shown in Fig. 5 as a weighted directed graph."),
        table("Dijkstra's algorithm is used to find the cheapest route from depot A to depot H. Complete the table to show the final cost and the previous node for each depot, then give the final path and its cost.",
              ["Node", "Cost from A", "Previous node"],
              [["A", "0", ""], ["B", "3", "A"], ["C", "=5", "=B"], ["D", "=6", "=C"], ["E", "11", "B"],
               ["F", "=9", "=D"], ["G", "=11", "=F"], ["H", "=14", "=G"],
               ["Final path", "=A, B, C, D, F, G, H|ABCDFGH|A>B>C>D>F>G>H|A→B→C→D→F→G→H|A-B-C-D-F-G-H", ""],
               ["Cost of the path", "=14", ""]],
              per_row=True,
              model="A is finished first: B costs 3, C 6 and D 9. B (3) improves C to 5 and sets E to 11. C (5) improves D to 6 and sets F to 12. D (6) improves F to 9 and sets G to 16. F (9) improves G to 11 and sets H to 18. E (11) improves H to 17, and G (11) improves H to 14. Following the previous nodes back from H gives A, B, C, D, F, G, H, costing £14.",
              figure=ROUTES, width=8, label="5(b)"),
        write("Explain why the A* algorithm may find the cheapest route to H after visiting fewer nodes than Dijkstra's algorithm.", 2, [
            ("A* adds a heuristic, an estimate of the remaining cost from each node to the goal, to the cost so far", ["heuristic", "estimate", "remaining", "to the goal", "g + h"]),
            ("So it explores the nodes that look closest to the goal first, rather than spreading out in every direction, and can stop sooner", ["closest", "towards the goal", "fewer nodes", "first", "promising", "not every", "direction"]),
        ], "A* chooses which node to visit next using the cost so far plus a heuristic, an estimate of the cost still to go to the goal. It therefore heads towards the goal instead of spreading out in every direction as Dijkstra's algorithm does, so it usually visits fewer nodes before it finds the route.",
              command="Explain", label="5(c)"),
        write("A student is writing a program in a high level language using an Integrated Development Environment (IDE). Identify and describe **three** features of an IDE that help the student to write and organise their code.", 6, [
            ("Syntax highlighting", ["highlight"]),
            ("Which colours keywords, strings and variables so the structure is clear and mistakes are easy to spot", ["colour", "keywords", "easier to read", "spot", "different colours"]),
            ("Auto completion", ["auto", "complet", "suggest", "intellisense"]),
            ("Which suggests variable and function names while typing, saving time and avoiding spelling mistakes", ["typing", "spelling", "saves time", "names", "while you type"]),
            ("Automatic indentation, or code folding", ["indent", "fold", "collapse"]),
            ("Which keeps the structure of each block clear, or hides blocks so a long program is easier to navigate", ["structure", "blocks", "hide", "navigate", "readable", "readability"]),
        ], "Syntax highlighting shows keywords, strings and variables in different colours, so the structure of the code is clear and mistakes stand out. Auto completion suggests the names of variables and functions while the student types, saving time and preventing spelling mistakes. Automatic indentation keeps every block laid out correctly, and code folding hides blocks that are not being worked on, so a long program is easier to navigate.",
              command="Identify", label="6(a)"),
        write("Explain what is meant by the scope of a variable.", 2, [
            ("The scope is the part of the program in which the variable can be accessed", ["part of the program", "accessed", "visible"]),
            ("A local variable's scope is the subroutine it is declared in; a global variable's scope is the whole program", ["local", "global", "subroutine", "function", "whole program"]),
        ], "The scope of a variable is the part of the program in which it can be used. A local variable can only be used inside the subroutine where it is declared, while a global variable can be used anywhere in the program.",
              command="Explain", label="6(b)(i)"),
        write("Describe **one** benefit of using local variables.", 2, [
            ("A local variable can only be changed inside its own subroutine", ["only", "inside", "own subroutine", "cannot be changed", "elsewhere"]),
            ("So subroutines cannot accidentally change each other's data, making them easier to test and reuse, and its memory is freed when the subroutine ends", ["accidental", "side effect", "test", "reuse", "independent", "independently", "memory", "freed", "same name"]),
        ], "A local variable can only be changed by the subroutine it belongs to, so one subroutine cannot accidentally change another's data. Each subroutine is then self contained, which makes it easier to test and to reuse.",
              command="Describe", label="6(b)(ii)"),
        write("Describe **one** situation in which it would be sensible to use a global variable.", 2, [
            ("A value that many subroutines need to read, such as a setting, a constant or the size of the game window", ["many subroutines", "whole program", "setting", "constant", "throughout", "everywhere", "shared"]),
            ("Because it avoids passing the same value into every subroutine as a parameter", ["passing", "parameter", "every subroutine", "avoid"]),
        ], "A value that many parts of the program need to read, such as the size of the game window or a constant like the VAT rate. Making it global avoids passing the same value into every subroutine as a parameter.",
              command="Describe", label="6(b)(iii)"),
        write("Describe what is meant by passing a parameter by reference.", 2, [
            ("The address of the original variable is passed to the subroutine, not a copy of its value", ["address", "reference", "location", "not a copy", "pointer"]),
            ("So any change made to the parameter inside the subroutine changes the original variable", ["changes the original", "original", "affect", "outside", "caller"]),
        ], "Passing by reference gives the subroutine the address of the original variable rather than a copy of its value, so any change the subroutine makes to the parameter changes the original variable.",
              command="Describe", label="6(c)"),
        write("An algorithm should add up the numbers in the array readings, work out their average, copy every reading that is above the average into the array high, and output how many readings are above the average. The pseudocode contains **four** errors.\n\nIdentify the line number of each error and write the corrected line.", 4, [
            ("Line 03: `total = 0`", ["total = 0", "total=0"]),
            ("Line 04: `for i = 0 to readings.length - 1`", ["length - 1", "length-1", "length -1"]),
            ("Line 11: `if readings[j] > average then`", ["> average", ">average", "greater than average", "more than average", "greater than the average"]),
            ("Line 15: `next j`", ["next j"]),
        ], "Line 03 should be `total = 0`, or the total is 1 too high. Line 04 should be `for i = 0 to readings.length - 1`, because the last index is 7. Line 11 should be `if readings[j] > average then`, to find readings above the average. Line 15 should be `next j`, to match the loop that starts on line 10.",
              command="Identify", label="6(d)", figure=READINGS),
        boxes("The values 30, 68 and 95 are added, in that order, to this ordered binary search tree. For each value, give the node it becomes a child of, and whether it is the left or the right child.",
              [("30: parent node", ["37"]), ("30: left or right", ["left"]), ("68: parent node", ["62"]), ("68: left or right", ["right"]),
               ("95: parent node", ["88"]), ("95: left or right", ["right"])],
              groups=[("30 is the left child of 37", [0, 1]), ("68 is the right child of 62", [2, 3]), ("95 is the right child of 88", [4, 5])],
              model="30 is less than 50, more than 25 and less than 37: left child of 37. 68 is more than 50, less than 75 and more than 62: right child of 62. 95 is more than 50, 75 and 88: right child of 88.",
              figure=TREE_INSERT, label="7(a)"),
        write("Explain why adding the values 10, 20, 30, 40 and 50, in that order, to an empty binary search tree gives a tree that is slow to search.", 2, [
            ("Each value is larger than the one before, so each new node becomes the right child of the last: the tree is a single unbalanced chain, like a linked list", ["right", "chain", "linked list", "unbalanced", "one side", "line"]),
            ("So a search may have to visit every node, O(n), instead of discarding about half the tree at each step, O(log n)", ["every node", "o(n)", "linear", "half", "log", "all nodes", "each node"]),
        ], "Each value is larger than every value before it, so each new node is added as the right child of the last one and the tree becomes a single chain. Searching it is like searching a linked list: a search may visit every node, O(n), instead of discarding about half of the tree at each step, O(log n).",
              command="Explain", label="7(b)"),
        boxes("Give the order in which the nodes of this binary search tree are visited by each traversal.",
              [("Depth first, pre order", ["M, F, B, H, G, T, W", "M-F-B-H-G-T-W"]), ("Depth first, in order", ["B, F, G, H, M, T, W", "B-F-G-H-M-T-W"]),
               ("Depth first, post order", ["B, G, H, F, W, T, M", "B-G-H-F-W-T-M"]), ("Breadth first", ["M, F, T, B, H, W, G", "M-F-T-B-H-W-G"])],
              model="Pre order visits a node before its subtrees: M, F, B, H, G, T, W. In order visits the left subtree, the node, then the right subtree, which gives sorted order: B, F, G, H, M, T, W. Post order visits the node after its subtrees: B, G, H, F, W, T, M. Breadth first visits level by level: M, F, T, B, H, W, G.",
              figure=TREE_WALK, label="7(c)"),

        # ---------------------------------------------------- Section B
        write("Describe how a linked list stores its data.", 3, [
            ("Each item is stored in a node, which holds the data and a pointer to the next node", ["node", "pointer", "next", "link"]),
            ("A head pointer holds the location of the first node, and the last node's pointer is null", ["head", "start", "first node", "null", "last node"]),
            ("The nodes do not have to be next to each other in memory, and the list grows and shrinks as nodes are added or removed", ["anywhere in memory", "not contiguous", "not next to each other", "dynamic", "grow", "shrink", "any order"]),
        ], "Each item is stored in a node that holds the data and a pointer to the next node. A head pointer gives the first node, and the last node's pointer is null. The nodes can be anywhere in memory, and the list grows and shrinks as nodes are added and removed.",
              command="Describe", label="8(a)", section="Section B",
              section_note="A music app stores each playlist as a linked list, using object oriented programming. The design has two classes, Track and Playlist. Answer all the questions in this section, writing your code in Python."),
        prog("The constructor takes a title as a parameter and assigns it to the attribute title. The method getNextTrack returns the attribute nextTrack.\n\nWrite the method getNextTrack.",
             TRACK + "\n    def getNextTrack(self):\n        pass\n",
             TRACK + GET_NEXT,
             [("Returns the next track", T("a = Track('Intro')\nb = Track('Rise')\na.setNextTrack(b)\nresult = a.getNextTrack() is b", True)),
              ("Returns None for the last track in a list", T("result = Track('Intro').getNextTrack()", None))],
             model="def getNextTrack(self): return self.nextTrack. A getter simply returns the private attribute.",
             wrong=[TRACK + "\n    def getNextTrack(self):\n        return self.title\n"],
             label="8(b)(i)", filename="playlist.py", figure="**The class design for Track**\n\n" + TRACK_DESIGN),
        prog("The method setTitle takes a string as a parameter and assigns it to the attribute title.\n\nWrite the method setTitle.",
             TRACK + GET_NEXT + "\n    # write the method setTitle here\n",
             TRACK + GET_NEXT + SET_TITLE,
             [("Defines setTitle with a parameter for the new title", "len(params('setTitle')) == 2"),
              ("Assigns the parameter to the attribute title", T("t = Track('Intro')\nt.setTitle('Rise')\nresult = t.getTitle()", "Rise")),
              ("Changes nothing else and returns nothing", T("a = Track('Intro')\nb = Track('Rise')\na.setNextTrack(b)\nr = a.setTitle('Outro')\nresult = (r, a.getNextTrack() is b)", (None, True)))],
             model="def setTitle(self, newTitle): self.title = newTitle. A setter assigns its parameter to the private attribute.",
             wrong=[TRACK + GET_NEXT + "\n    def setTitle(self, newTitle):\n        title = newTitle\n"],
             label="8(b)(ii)", filename="playlist.py"),
        prog("The constructor of Playlist initialises the attribute headTrack to null, which is None in Python.\n\nWrite the constructor method.",
             TRACK_FULL + "\n\nclass Playlist:\n    # write the constructor here\n    pass\n",
             TRACK_FULL + PLAYLIST_INIT,
             [("Defines the constructor, __init__, with no parameter other than self", "uses(r'def\\s+__init__\\s*\\(\\s*self\\s*\\)')"),
              ("Sets headTrack to None", T("p = Playlist()\nresult = p.headTrack", None))],
             model="def __init__(self): self.headTrack = None. A new playlist is empty.",
             wrong=[TRACK_FULL + "\n\nclass Playlist:\n    def __init__(self):\n        self.headTrack = ''\n"],
             label="8(c)(i)", filename="playlist.py", figure="**The class design for Playlist**\n\n" + PLAYLIST_DESIGN),
        prog("The method outputList traverses the linked list, starting at headTrack. It joins the title of each track, followed by a space, and returns the joined string.\n\nWrite the method outputList.",
             TRACK_FULL + PLAYLIST_INIT + "\n    def outputList(self):\n        returnValue = \"\"\n        # traverse the list from headTrack\n        return returnValue\n",
             TRACK_FULL + PLAYLIST_INIT + OUTPUT_LIST,
             [("Starts at headTrack: one track gives its title and a space", T("p = Playlist()\np.headTrack = Track('Intro')\nresult = p.outputList()", "Intro ")),
              ("Follows the nextTrack pointers to the end of the list", T(BUILT + "result = p.outputList()", "Intro Rise Outro ")),
              ("Returns an empty string for an empty playlist", T("result = Playlist().outputList()", "")),
              ("Returns the string rather than printing it", T(BUILT + "import io, contextlib\nbuf = io.StringIO()\nwith contextlib.redirect_stdout(buf):\n    r = p.outputList()\nresult = (r, buf.getvalue())", ("Intro Rise Outro ", ""))),
              ("Leaves the list unchanged, so it can be output again", T(BUILT + "p.outputList()\nresult = (p.headTrack is a, p.outputList())", (True, "Intro Rise Outro ")))],
             model="Use a separate variable, current, that starts at self.headTrack. While it is not None, add its title and a space, then move it on with getNextTrack(). Moving headTrack itself would lose the list.",
             wrong=[TRACK_FULL + PLAYLIST_INIT + "\n    def outputList(self):\n        returnValue = \"\"\n        while self.headTrack is not None:\n            returnValue = returnValue + self.headTrack.getTitle() + \" \"\n            self.headTrack = self.headTrack.getNextTrack()\n        return returnValue\n",
                    TRACK_FULL + PLAYLIST_INIT + "\n    def outputList(self):\n        current = self.headTrack\n        while current is not None:\n            print(current.getTitle())\n            current = current.getNextTrack()\n"],
             label="8(c)(ii)", filename="playlist.py"),
        prog("The method insertTrack takes a title as a parameter, creates a new Track with that title and adds it to the end of the playlist.\n\nWrite a program that:\n\n- creates a new Playlist object with the identifier myList\n- inserts the titles Intro, Rise and Outro, in that order\n- outputs the contents of the playlist using the appropriate method.",
             TRACK_FULL + PLAYLIST_INIT + INSERT + OUTPUT_LIST + "\n\n# write your program here\n",
             TRACK_FULL + PLAYLIST_INIT + INSERT + OUTPUT_LIST + '\n\nmyList = Playlist()\nmyList.insertTrack("Intro")\nmyList.insertTrack("Rise")\nmyList.insertTrack("Outro")\nprint(myList.outputList())\n',
             [("Creates a Playlist object called myList", "isinstance(ns().get('myList'), ns()['Playlist'])"),
              ("Inserts Intro first", "ns()['myList'].headTrack.getTitle() == 'Intro'"),
              ("Inserts all three titles in the order given", "ns()['myList'].outputList() == 'Intro Rise Outro '"),
              ("Uses the insertTrack method rather than making the tracks itself", "uses(r'\\.insertTrack\\s*\\(')"),
              ("Outputs the playlist using outputList", "has(run(), 'Intro Rise Outro') and uses(r'\\.outputList\\s*\\(')")],
             model="myList = Playlist(), then myList.insertTrack(\"Intro\"), and the same for Rise and Outro, then print(myList.outputList()).",
             wrong=[TRACK_FULL + PLAYLIST_INIT + INSERT + OUTPUT_LIST + '\n\nmyList = Playlist()\nmyList.insertTrack("Outro")\nmyList.insertTrack("Rise")\nmyList.insertTrack("Intro")\nprint(myList.outputList())\n',
                    TRACK_FULL + PLAYLIST_INIT + INSERT + OUTPUT_LIST + '\n\nmyList = Playlist()\nmyList.insertTrack("Intro")\nmyList.insertTrack("Rise")\nmyList.insertTrack("Outro")\n'],
             label="8(d)", filename="playlist.py"),
        write("A new method, removeTrack, takes a title as a parameter, finds the first track with that title and removes it from the playlist. Describe the steps the method needs to follow, and the decisions it needs to make, to remove the correct track.", 5, [
            ("If headTrack is null the playlist is empty, so there is nothing to remove", ["empty", "null", "nothing to remove"]),
            ("If the head track has the title, set headTrack to the head's next track", ["head", "headtrack", "first track"]),
            ("Otherwise traverse the list, keeping a pointer to the previous track as well as the current one", ["previous", "traverse", "current", "follow", "loop"]),
            ("When the current track has the title, set the previous track's nextTrack to the current track's nextTrack, so it is bypassed", ["bypass", "skip", "point to the next", "setnexttrack", "nexttrack"]),
            ("If the end of the list is reached without finding the title, report that it was not found", ["not found", "end of the list", "reached the end", "not in the list", "return false"]),
        ], "If headTrack is null, the playlist is empty and there is nothing to remove. If the first track has the title, headTrack is set to that track's nextTrack. Otherwise the method walks along the list with two pointers, previous and current. When current's title matches, previous's nextTrack is set to current's nextTrack, so the track is bypassed and removed. If current reaches null without a match, the title is not in the list and the method reports that, for example by returning False.",
              command="Describe", label="8(e)"),
        boxes("The developer used abstraction when designing the program. Identify **three** other computational methods the developer could have used.",
              [("Method 1", METHODS), ("Method 2", METHODS), ("Method 3", METHODS)],
              model="Any three of: decomposition, divide and conquer, backtracking, data mining, heuristics, performance modelling, pipelining, visualisation, problem recognition, or thinking ahead, procedurally, logically or concurrently.",
              label="8(f)"),
        write("An alternative design stores the playlist as a 1 dimensional array of titles in play order. To insert or remove a title, the titles after it are moved along one place.\n\n"
              "Compare the two designs for storing a playlist: the linked list of Track objects, and the array of titles.\n\nYou should include the following in your answer:\n\n"
              "- the features of both designs, including the reusability of program components\n- the benefits and drawbacks of each design for this program\n"
              "- a conclusion evaluating the efficiency of each design for a program that often inserts and removes tracks.", 12, [
            ("Linked list: each track is an object holding its title and a pointer to the next track", ["object", "pointer", "next track", "node"]),
            ("The Track and Playlist classes can be reused in other programs, and extended through inheritance", ["reuse", "reusable", "reusability", "inherit", "other programs", "class"]),
            ("Encapsulation: the private attributes can only be changed through methods, so the list is not corrupted by mistake", ["encapsulat", "private", "methods", "getter", "setter", "corrupt"]),
            ("Array: the titles are stored next to each other in memory and reached directly by index", ["contiguous", "next to each other", "index", "direct", "directly", "position"]),
            ("Array benefit: any track can be reached at once, O(1), for example to jump to the fiftieth track", ["o(1)", "immediately", "jump", "directly", "constant"]),
            ("Linked list drawback: reaching a track means following the pointers from the head, O(n)", ["o(n)", "follow", "traverse", "from the head", "linear"]),
            ("Array drawback: inserting or removing a title means moving every later title along one place, O(n)", ["move", "shift", "every later", "along one place"]),
            ("Linked list benefit: once the position is found, inserting or removing only changes one or two pointers", ["only changes", "one or two", "relink", "no moving", "no shifting"]),
            ("A fixed size array may fill up or waste memory, while a linked list grows and shrinks as needed", ["fixed size", "fill up", "full", "waste", "grow", "shrink", "dynamic"]),
            ("Linked list drawback: each node needs extra memory for its pointer", ["extra memory", "more memory", "memory for the pointer", "overhead"]),
            ("The array design is simpler to write and to understand", ["simpler", "easier", "less code", "simple"]),
            ("A justified conclusion: for frequent insertions and removals the linked list is more efficient, while an array suits a playlist that is mostly read in order or by position", ["conclusion", "more efficient", "overall", "recommend", "best", "on balance", "in conclusion", "to conclude", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "In the object oriented design each track is an object holding its title and a pointer to the next track, and the Playlist object holds a pointer to the first. The classes can be reused in other programs, for example for a queue of videos, and extended through inheritance, and because the attributes are private they can only be changed through methods, which protects the list from accidental damage. The array design stores the titles next to each other in memory, so any track can be reached directly by its index in O(1) time, which suits jumping to a track or shuffling, and it is simpler to write. However, inserting or removing a title means moving every later title along one place, which is O(n), and a fixed size array can fill up or waste memory. In the linked list, finding a position means following the pointers from the head, which is O(n), and every node needs extra memory for its pointer, but once the position is found an insertion or removal only changes one or two pointers and nothing has to be moved, and the list grows and shrinks as needed. For a program that often inserts and removes tracks, the linked list of objects is the more efficient and the more maintainable design; the array is only better for playlists that are mostly read in order or accessed by position.",
              command="Compare", label="8(g)"),
    ],
)


# ===================================================================== H046/01 A

LMC_TOTAL = """```text
01  INP
02  STA numA
03  INP
04  STA numB
05  LDA numA
06  ...............
07  OUT
08  HLT
09  numA DAT
10  numB DAT
```"""

LMC_DIVIDE = """```text
01        INP
02        STA num
03        INP
04        STA div
05  loop  LDA num
06        SUB div
07        BRP add
08        BRA end
09  add   STA num
10        LDA count
11        ADD one
12        STA count
13        BRA loop
14  end   LDA count
15        OUT
16        HLT
17  num   DAT
18  div   DAT
19  count DAT 0
20  one   DAT 1
```"""

SHOP_HTML = """```text
<html>
<body>
<h1>About Us</h1>
<(1)>Our shop</(1)>
<(2)>We sell rackets, balls and nets.</(2)>
<img (3)="shop.jpg" alt="Our shop">
<p>Contact us <a (4)="contact_us.html">(5)</a></p>
</body>
</html>
```"""

DEQUEUE = """```pseudo
function dequeue()
    if headPointer > (1) then
        return (2)
    else
        item = numbers[(3)]
        headPointer = headPointer (4)
        return (5)
    endif
endfunction
```"""

H046_01_A = Paper(
    slug="h046-paper-1-a",
    title="AS Level Computer Science Paper 1 A: Computing Principles",
    course="AS Level Computer Science", board="OCR", code="H046/01",
    minutes=75, marks=70, accent=ACC, spec="H046", full=True,
    blurb="A full length H046/01 paper: memory and storage, the law, floating point and binary subtraction, processor architecture, interrupts, scheduling and the BIOS, a 9 mark discussion of peer to peer and client server networks, HTML and a 9 mark discussion of compression, assembly language and LMC programs, then lists, stacks and queues.",
    calculator="You must not use a calculator.",
    instructions=["The 9 mark questions earn a mark for each relevant point here; the real exam marks them in levels."],
    questions=[
        # ---------------------------------------------------- 1 memory and storage
        write("State why RAM is described as volatile.", 1, [
            ("Its contents are lost when the power is turned off", ["lost", "power", "turned off", "switched off", "erased", "cleared"]),
        ], "RAM loses its contents when the power is turned off.", command="State", label="1(a)(i)",
              lead="Computer systems contain RAM, ROM and secondary storage."),
        write("State **one** item that is stored in ROM.", 1, [
            ("The BIOS, or the bootstrap program that starts the computer", ["bios", "boot", "start up", "startup", "firmware", "post", "uefi"]),
        ], "The BIOS, which starts the computer when it is switched on.", command="State", label="1(a)(ii)"),
        rows("Tick (✓) one box in each row to identify the type of secondary storage each device uses.",
             ["Magnetic", "Optical", "Flash (solid state)"],
             [("Hard disk drive", "Magnetic"), ("SD card", "Flash (solid state)"), ("CD", "Optical"), ("USB memory stick", "Flash (solid state)")],
             model="A hard disk stores data magnetically on spinning platters, a CD is read by a laser, and SD cards and memory sticks use flash memory.",
             label="1(b)"),

        # ---------------------------------------------------- 2 legislation
        write("Read this scenario.\n\nPriya works for a company that makes computer games. Her friend Sam works for a rival company and wants to see the code of a new game. Priya copies the source code of the unreleased game onto a memory stick and gives it to Sam. Priya has also written down her username and password for Sam, who uses them to log in to her company's server and read its plans for future games.\n\n"
              "Identify the **two** pieces of legislation that have been broken, and explain your reasons.", 6, [
            ("The Copyright, Designs and Patents Act 1988", ["copyright"]),
            ("Priya copies the game's source code, which belongs to her company", ["source code", "copies", "copied", "copy"]),
            ("And gives it to someone else without the company's permission", ["without permission", "permission", "gives", "distribut", "rival"]),
            ("The Computer Misuse Act 1990", ["computer misuse"]),
            ("Sam logs in to the server using Priya's username and password", ["log", "username", "password", "login", "her account"]),
            ("Which is unauthorised access to computer material", ["unauthorised", "unauthorized", "not allowed", "not authorised"]),
        ], "The Copyright, Designs and Patents Act 1988: the source code belongs to the company, and Priya copies it and passes it to someone outside the company without permission. The Computer Misuse Act 1990: Sam logs in to the company's server with another person's username and password, which is unauthorised access to computer material.",
              command="Identify", label="2"),

        # ---------------------------------------------------- 3 data representation
        boxes("Show the denary value `-3.25` as a floating point binary number, using 5 bits for the mantissa and 3 bits for the exponent. Both are stored in two's complement, and the mantissa must be normalised.",
              [("3.25 in fixed point binary", ["11.01", "011.01"]), ("Final 5 bit mantissa", ["10011", "1.0011"]), ("Final 3 bit exponent", ["010"])],
              model="3.25 is 11.01 in binary. As a normalised positive number it is 0.1101 × 2 to the power 2. Its two's complement, for the negative value, is 1.0011, so the mantissa is 10011 and the exponent, 2, is 010.",
              label="3(a)"),
        calc("Calculate the binary subtraction of these two unsigned 8 bit binary numbers: subtract 0010 1101 from 0110 0110. Show your working.", ["00111001", "111001"], 2, [
            ("Shows the borrows in the working", ["borrow", "borrows", "borrowed"])],
             model="Working from the right and borrowing where needed, the answer is 0011 1001, which is 57 (102 subtract 45).",
             numeric=False, label="3(b)"),

        # ---------------------------------------------------- 4 processors and operating systems
        write("Compare **one** difference between the von Neumann architecture and the Harvard architecture.", 2, [
            ("Von Neumann stores instructions and data in the same memory, using the same buses", ["same memory", "shared memory", "same bus", "shared bus", "one memory"]),
            ("Harvard has separate memories and buses for instructions and data, so both can be fetched at the same time", ["separate", "different memories", "two memories", "at the same time", "simultaneous", "simultaneously"]),
        ], "In the von Neumann architecture instructions and data share one memory and one set of buses, so they must be fetched one after the other. The Harvard architecture has separate memories and buses for instructions and data, so an instruction and its data can be fetched at the same time.",
              command="Compare", label="4(a)(i)",
              lead="Mei is starting a new job and will work from home. Her employer is sending her a computer, keyboard, mouse, monitor and printer."),
        write("Mei's computer uses pipelining. Describe what is meant by pipelining.", 2, [
            ("The fetch, decode and execute stages of different instructions overlap", ["overlap", "at the same time", "simultaneous", "simultaneously", "different stages", "different instructions"]),
            ("So the next instruction is fetched while the current one is decoded or executed, increasing the number of instructions completed each second", ["while", "next instruction", "throughput", "idle", "more instructions", "faster"]),
        ], "Pipelining overlaps the stages of different instructions: while one instruction is being executed, the next is being decoded and the one after that fetched, so more instructions are completed every second.",
              command="Describe", label="4(a)(ii)"),
        write("The processor finishes executing its current instruction when an interrupt is raised. Explain what happens next if the interrupt has a higher priority than the current task.", 2, [
            ("The contents of the registers, including the program counter, are saved, for example on a stack", ["save", "stack", "registers", "program counter", "pc", "push"]),
            ("The interrupt service routine runs; then the saved values are restored and the original task continues", ["interrupt service routine", "isr", "routine", "restore", "resume", "continue", "carries on"]),
        ], "The contents of the registers, including the program counter, are saved on a stack. The program counter is loaded with the address of the interrupt service routine, which runs. When it has finished, the saved values are restored and the original task carries on from where it stopped.",
              command="Explain", label="4(a)(iii)"),
        write("The operating system can schedule tasks using round robin or first come first served. Describe **one** difference between these two scheduling algorithms.", 2, [
            ("Round robin gives each task a fixed time slice in turn, then moves it to the back of the queue", ["time slice", "quantum", "time slot", "in turn", "back of the queue"]),
            ("First come first served runs each task to completion in the order the tasks arrived", ["completion", "order", "arrived", "finish", "until it ends"]),
        ], "Round robin gives each task a fixed time slice in turn and then moves it to the back of the queue, whereas first come first served runs each task until it finishes, in the order the tasks arrived.",
              command="Describe", label="4(a)(iv)"),
        write("State what is meant by a real time operating system.", 1, [
            ("An operating system that responds to inputs within a guaranteed, very short time", ["guaranteed", "immediately", "within", "short time", "instantly", "time limit", "real time"]),
        ], "An operating system that is guaranteed to respond to inputs within a very short, fixed time.", command="State", label="4(b)(i)"),
        write("Give **one** reason why Mei's computer needs a BIOS.", 1, [
            ("To start the computer: it checks the hardware (POST) and then loads the operating system", ["start", "boot", "post", "load the operating system", "load the os", "checks the hardware", "self test"]),
        ], "To start the computer: the BIOS checks the hardware and then loads the operating system.", command="Give", label="4(b)(ii)"),

        # ---------------------------------------------------- 5 networks
        write("A small design studio has 6 computers. The staff need to share large video files and one printer, and the studio does not plan to grow.\n\n"
              "Discuss which type of network the studio should use: peer to peer or client server.\n\nYou should include the following in your answer:\n\n"
              "- how computers are connected and share resources in a peer to peer network and in a client server network\n- the benefits and drawbacks of each type for the studio\n"
              "- a conclusion justifying which type should be used in this scenario.", 9, [
            ("Peer to peer: every computer has equal status and shares its own files and devices directly with the others", ["equal", "directly", "each computer", "no server", "peer"]),
            ("Client server: a central server stores the files and provides services, and client computers send requests to it", ["central", "server", "request", "client"]),
            ("Peer to peer benefit: cheap and simple to set up, with no server or specialist network manager needed", ["cheap", "low cost", "no server", "simple", "easy to set up", "no network manager"]),
            ("Peer to peer drawback: files are spread across the computers, so backups and security must be managed on each one", ["spread", "each computer", "backup", "back up", "security", "no central"]),
            ("Peer to peer drawback: a shared file cannot be reached when the computer holding it is switched off, and sharing large files slows that computer", ["switched off", "unavailable", "slows", "performance", "turned off"]),
            ("Client server benefit: backups, security and user accounts are managed centrally in one place", ["central", "one place", "backup", "security", "user accounts", "managed"]),
            ("Client server benefit: the server can be powerful, with large storage for the video files, and the network can grow easily", ["powerful", "large storage", "scale", "grow", "add more"]),
            ("Client server drawback: the server is expensive and needs managing, and if it fails nobody can reach the files", ["expensive", "cost", "manage", "single point", "fails", "failure", "specialist"]),
            ("A justified conclusion for 6 computers that will not grow", ["conclusion", "recommend", "should use", "overall", "best", "on balance", "in conclusion", "to conclude", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "In a peer to peer network every computer has equal status and shares its own files and devices, such as the printer, directly with the others. In a client server network a central server stores the files and provides services, and the clients send requests to it. Peer to peer is cheap and simple to set up, with no server or network manager to pay for, which suits 6 computers. However, the files are spread across the computers, so each must be backed up and secured separately, a file is unavailable when the computer holding it is off, and copying large videos slows down whoever is sharing them. Client server keeps every file, backup and user account in one place, and a powerful server with large storage would handle the videos well, but it costs more, needs managing, and if it fails no one can reach the files. With only 6 computers and no plans to grow, peer to peer would work and would cost least. However, the files are large and valuable, so they need reliable central backups and must always be available, which peer to peer cannot guarantee. The studio should therefore use a small client server network with a single file server, which is worth its extra cost.",
              command="Discuss", label="5"),

        # ---------------------------------------------------- 6 the web and compression
        boxes("Complete the HTML for this part of the About Us page by writing the missing items (1) to (5).",
              [("(1)", ["h2", "h3", "h4", "h5", "h6"]), ("(2)", ["p"]), ("(3)", ["src"]), ("(4)", ["href"]), ("(5)", ["here"])],
              model="A subheading uses h2, a paragraph p, the image file is given by src, the link's address by href, and the link text, here, sits between the a tags.",
              figure=SHOP_HTML, label="6(a)",
              lead="A shop that sells sports equipment is designing its website. Part of its About Us page shows the main heading \"About Us\", the subheading \"Our shop\", the paragraph \"We sell rackets, balls and nets.\", the image shop.jpg with the alternative text \"Our shop\", and the sentence \"Contact us here\", in which the word \"here\" links to the page contact_us.html."),
        write("Another page of the website lets customers buy products. It contains photographs of the products, videos of them in use, CSS code and JavaScript code. The shop would like to compress these files.\n\n"
              "Discuss which methods of compression the shop should use and how it can use them.\n\nYou should include the following in your answer:\n\n"
              "- the different methods of compression that are available\n- the benefits and drawbacks of compressing the files and code in this scenario\n"
              "- a conclusion that justifies which type of compression should be used for each type of file.", 9, [
            ("Lossy compression permanently removes data that people are less likely to notice", ["lossy", "permanently", "removes", "less noticeable", "notice"]),
            ("Lossless compression makes files smaller without losing any data, so the original can be recreated exactly", ["lossless", "no data", "exactly", "recreat", "original"]),
            ("Run length encoding stores a repeated value once, with the number of times it repeats", ["run length", "rle", "count", "repeated", "runs"]),
            ("Dictionary coding replaces repeated words or patterns with short codes listed in a dictionary", ["dictionary", "codes", "patterns", "repeated words"]),
            ("Benefit: smaller files make the pages load faster and use less bandwidth and server storage", ["faster", "load", "bandwidth", "storage", "smaller"]),
            ("Lossy compression suits the photographs and videos, which become much smaller while still looking good enough", ["photo", "image", "video", "good enough", "quality"]),
            ("Drawback: too much lossy compression makes the products look blurred or blocky, which could put customers off", ["blur", "block", "artefact", "pixelat", "poor quality", "put off", "customers"]),
            ("The CSS and JavaScript must use lossless compression, because losing a single character would stop the code working", ["code", "css", "javascript", "stop working", "every character", "must be lossless", "break"]),
            ("Conclusion: lossy compression for the photographs and videos, lossless for the CSS and JavaScript", ["conclusion", "lossy for", "lossless for", "overall", "should use", "on balance", "in conclusion", "to conclude", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "Lossy compression permanently removes data that people are unlikely to notice, such as fine detail or colours that differ only slightly, giving much smaller files. Lossless compression makes files smaller without losing anything, so the original can be rebuilt exactly; run length encoding stores a repeated value once with a count, and dictionary coding replaces repeated words with short codes. Compressing the files makes the pages load faster, especially on phones, and uses less bandwidth and storage, which matters for large videos. The photographs and videos should use lossy compression, because they shrink greatly and still look good, although compressing them too much would make the products look blurred or blocky and could put customers off, so the level must be chosen carefully. The CSS and JavaScript must use lossless compression, because removing even one character would stop the code working; dictionary coding works well on code, where the same keywords appear many times. So the shop should use lossy compression for photographs and videos and lossless compression for its code.",
              command="Discuss", label="6(b)"),

        # ---------------------------------------------------- 7 software and LMC
        write("State **two** characteristics of assembly language.", 2, [
            ("It uses mnemonics, such as ADD and LDA, for its instructions", ["mnemonic", "add", "lda", "sta", "short words", "codes"]),
            ("Each instruction translates to one machine code instruction, and it is specific to one type of processor", ["one machine code", "one to one", "specific", "processor", "low level", "assembler", "architecture"]),
        ], "It uses mnemonics, such as ADD and STA, and each instruction translates into exactly one machine code instruction for one particular type of processor.",
              command="State", label="7(a)(i)"),
        write("Describe **one** difference between an assembler and a compiler.", 2, [
            ("An assembler translates assembly language, one instruction into one machine code instruction", ["assembly", "one to one", "one instruction", "mnemonic"]),
            ("A compiler translates a high level language, where one statement can become many machine code instructions", ["high level", "many", "several", "statement"]),
        ], "An assembler translates assembly language, turning each mnemonic into one machine code instruction, whereas a compiler translates a high level language, where a single statement may become many machine code instructions.",
              command="Describe", label="7(a)(ii)"),
        ans("Figure 7.1 shows a program written using the Little Man Computer (LMC) instruction set. It outputs the total of two numbers. Complete line 06.",
            ["ADD numB", "ADD 09", "ADD 9"], model="ADD numB adds the second number to the first, which is already in the accumulator.", width=12, label="7(b)(i)",
            figure="**Figure 7.1**\n\n" + LMC_TOTAL),
        rows("Tick (✓) one box in each row to show whether each programming construct is used in Figure 7.1.", ["Used", "Not used"],
             [("Sequence", "Used"), ("Selection (branching)", "Not used"), ("Iteration", "Not used")], marks=1,
             model="The instructions simply run one after another: there are no branch instructions, so there is no selection or iteration.",
             label="7(b)(ii)"),
        boxes("Figure 7.2 shows a different LMC program. It is run with the inputs 14 and 4. State, in order, all of the values that are assigned to count while the program runs.",
              [("First value", ["1"]), ("Second value", ["2"]), ("Third value", ["3"])], numeric=True,
              model="14 subtract 4 is 10, so count becomes 1; 10 subtract 4 is 6, so count becomes 2; 6 subtract 4 is 2, so count becomes 3; 2 subtract 4 is negative, so the program jumps to end and outputs 3.",
              figure="**Figure 7.2**\n\n" + LMC_DIVIDE, label="7(c)(i)"),
        write("State the purpose of the program in Figure 7.2.", 1, [
            ("It works out how many whole times the second number goes into the first: integer division", ["div", "quotient", "how many times", "whole times", "divides", "division"]),
        ], "It calculates how many whole times the second number goes into the first, which is integer division (14 DIV 4 = 3).",
              command="State", label="7(c)(ii)"),

        # ---------------------------------------------------- 8 data structures
        write("A programmer is deciding which data structure to use. Describe **one** difference between a list and an array.", 2, [
            ("An array has a fixed size, set when it is declared, and holds items of one data type", ["fixed size", "fixed", "static", "same data type", "one data type", "set when"]),
            ("Whereas a list can grow and shrink as items are added or removed, and can hold items of different data types", ["grow", "shrink", "dynamic", "change size", "different data types", "mixed", "any type"]),
        ], "An array has a fixed size, set when it is declared, whereas a list can grow and shrink as items are added and removed.",
              command="Describe", label="8(a)"),
        rows("Tick (✓) one box in each row to show whether a stack or a queue would be used for each task.", ["Stack", "Queue"],
             [("Holding key presses until the program is ready to process them, in the order they were typed", "Queue"),
              ("Storing the return addresses of subroutine calls, so the program goes back to the right place", "Stack"),
              ("Storing the pages a user visits, so the Back button returns to the page before", "Stack")],
             model="Key presses must be processed first in, first out, so a queue. Return addresses and Back button history are needed in reverse order, last in, first out, so a stack.",
             label="8(b)(i)"),
        boxes("A queue is stored in a 1 dimensional array called numbers, indexed from 0, with space for 100 elements. headPointer holds the index of the item at the front of the queue and tailPointer the index of the item added last. The queue is empty when headPointer is greater than tailPointer.\n\n"
              "The function dequeue() returns the item at the front of the queue and moves headPointer on, or returns false if the queue is empty.\n\nComplete the function dequeue() by writing the missing items (1) to (5).",
              [("(1)", ["tailPointer"]), ("(2)", ["false"]), ("(3)", ["headPointer"]), ("(4)", ["+ 1"]), ("(5)", ["item"])],
              model="The queue is empty if headPointer > tailPointer, so return false. Otherwise read numbers[headPointer] into item, add 1 to headPointer and return item.",
              figure=DEQUEUE, label="8(b)(ii)"),
    ],
)


# ===================================================================== H046/02 A

COMES_FIRST = """```pseudo
function comesFirst(name1, (1))
    letter1 = name1.substring(0, 1)
    letter2 = name2.substring(0, 1)
    if (2) then
        return true
    else
        return (3)
    endif
endfunction
```"""

COMES_FIRST_PY = '''def comesFirst(name1, name2):
    return name1[0] < name2[0]
'''

SORT_NAMES = '''

def sortNames(names):
    swapped = True
    end = len(names) - 1
    while swapped:
        swapped = False
        for i in range(end):
            if not comesFirst(names[i], names[i + 1]):
                names[i], names[i + 1] = names[i + 1], names[i]
                swapped = True
        end = end - 1
'''

# A list that counts how many items are read from it.
READS = ("class Look(list):\n    reads = 0\n    def __getitem__(self, i):\n        Look.reads += 1\n"
         "        return list.__getitem__(self, i)\n")

ANIMALS = ["ant", "bee", "crab", "deer", "moth", "owl", "wren"]

PUSH_FN = """```pseudo
function push(newItem:byVal, stack:byRef, top:byRef)
    if top == 499 then
        return false
    else
        top = top + 1
        stack[top] = newItem
        return true
    endif
endfunction
```"""

PUSH_PY = '''stack = [None] * 500
top = -1


def push(newItem):
    global top
    if top == 499:
        return False
    top = top + 1
    stack[top] = newItem
    return True
'''

ADD_ITEM = '''

def addItem(item):
    if push(item):
        print("Added")
    else:
        print("Stack full")


addItem(815)
'''

HEX = '''digits = "0123456789ABCDEF"
number = input("Enter a 2 digit hexadecimal number: ")
denary = digits.index(number[0]) * 16 + digits.index(number[1])
print(denary)
'''

EMPTIERS = '''emptied = []


def emptyX():
    emptied.append("X")


def emptyY():
    emptied.append("Y")


def emptyZ():
    emptied.append("Z")
'''

FILL_BAG = '''

def fillBag(x, y, z):
    if 1990 <= x + y + z <= 2010:
        emptyX()
        emptyY()
        emptyZ()
        return True
    if 1990 <= x + y <= 2010:
        emptyX()
        emptyY()
        return True
    if 1990 <= x + z <= 2010:
        emptyX()
        emptyZ()
        return True
    if 1990 <= y + z <= 2010:
        emptyY()
        emptyZ()
        return True
    return False
'''


def _bag(x, y, z):
    return "emptied.clear()\nr = fillBag(%d, %d, %d)\nresult = (r, sorted(emptied))" % (x, y, z)


H046_02_A = Paper(
    slug="h046-paper-2-a",
    title="AS Level Computer Science Paper 2 A: Algorithms and Problem Solving",
    course="AS Level Computer Science", board="OCR", code="H046/02",
    minutes=75, marks=70, accent=ACC, spec="H046", full=True,
    blurb="A full length H046/02 paper: decomposition and components for a farming game, extreme programming, waterfall and spiral; an insertion sort to trace and a bubble sort to write; a stack, its parameters and pop; a 9 mark comparison of linear and binary search; converting hexadecimal to denary with black box and white box testing; and a function that fills bags of rice.",
    calculator="You must not use a calculator.",
    instructions=["Write program code in Python, so it can be run and marked here.",
                  "The 9 mark question earns a mark for each relevant point here; the real exam marks it in levels."],
    questions=[
        # ---------------------------------------------------- 1 computational thinking and methodologies
        write("State the meaning of the term decomposition.", 1, [
            ("Breaking a problem down into smaller sub problems that are easier to solve", ["break", "smaller", "sub problem", "subproblem", "parts", "split", "divid"]),
        ], "Decomposition is breaking a large problem down into smaller sub problems, each of which is easier to solve.",
              command="State", label="1(a)(i)",
              lead="An online farming game is being designed. Players run a farm: they plant and harvest crops, look after animals and sell what they produce at a market to earn coins."),
        write("Identify **two** sub problems that the farming game could be decomposed into.", 2, [
            ("Growing crops: planting, watering and harvesting them", ["crop", "plant", "harvest", "grow", "water", "seed"]),
            ("Another part, such as looking after the animals, the market, the player's coins, saving progress or drawing the farm", ["animal", "market", "sell", "coins", "money", "save", "graphics", "display", "login", "account", "trade", "draw"]),
        ], "For example, growing crops (planting, watering and harvesting), and the market, where players sell produce for coins.",
              command="Identify", label="1(a)(ii)"),
        write("Explain **one** benefit of using decomposition when designing a program.", 2, [
            ("Each sub problem is smaller, so it is easier to solve, test and debug", ["easier", "smaller", "simpler", "test", "debug", "manageable"]),
            ("So the program can be built one part at a time, by different programmers at once, and parts can be reused", ["one part at a time", "different programmers", "team", "same time", "at once", "find errors", "reuse", "reused", "sooner"]),
        ], "Each sub problem is small enough to be solved, tested and debugged on its own, so different programmers can work on different parts at the same time and the game is finished sooner.",
              command="Explain", label="1(a)(iii)"),
        write("Identify **two** component parts of this feature, each of which will become a function or procedure, and state the purpose of each.", 2, [
            ("A part that lets the player choose the crop and how many to sell, checking that they have enough", ["choose", "select", "input", "quantity", "how many", "menu", "enough"]),
            ("A part that calculates the price, or one that updates the player's balance and store", ["price", "calculat", "balance", "coins", "update", "remove", "store", "total"]),
        ], "chooseCrop lets the player pick a crop and a quantity and checks they have that many in their store. calculatePrice works out how many coins the sale is worth. A third part, updateAccounts, could add the coins to the balance and remove the crops from the store.",
              command="Identify", label="1(b)",
              lead="The game needs a feature that lets a player sell crops at the market. The player chooses a crop and how many to sell, the price is calculated, the coins are added to the player's balance and the crops are removed from their store."),
        write("The developers plan to use extreme programming (XP). Describe the key features of extreme programming.", 3, [
            ("Programmers work in pairs, one writing the code while the other reviews it", ["pair"]),
            ("The program is developed in short iterations, with working versions released often", ["short", "iteration", "frequent", "small releases", "regular", "often"]),
            ("The customer is closely involved all the way through, writing user stories and giving feedback", ["customer", "client", "user stories", "feedback", "involved"]),
            ("Tests are written before the code they test, and run continually", ["test first", "tests are written", "test driven", "before the code", "unit test"]),
            ("The code is kept simple and is improved (refactored) as it changes, and everyone owns all of it", ["refactor", "simple", "collective", "everyone owns", "shared ownership", "improved"]),
        ], "In extreme programming, programmers work in pairs, one writing while the other reviews. The program is built in short iterations, with a working version released every week or two. The customer works closely with the team, describing the requirements as user stories and giving feedback on each release. Tests are written before the code, and the code is kept simple and refactored as it grows.",
              command="Describe", label="1(c)(i)"),
        write("Describe the waterfall lifecycle and the spiral model.", 6, [
            ("Waterfall: the stages, such as analysis, design, implementation, testing and evaluation, are completed in order", ["stages", "in order", "sequential", "one after", "linear"]),
            ("Each stage is finished and signed off before the next begins, so it is hard to go back and make changes", ["finished before", "signed off", "cannot go back", "hard to go back", "before the next", "difficult to change"]),
            ("The user is involved mainly at the start and the end, so it suits projects with clear, fixed requirements", ["start and the end", "little user", "fixed requirements", "clear requirements", "stable", "at the start"]),
            ("Spiral: the project goes round a series of repeated loops", ["loop", "spiral", "repeat", "cycle", "iteration"]),
            ("Each loop plans, analyses the risks, builds and evaluates a version", ["risk"]),
            ("It suits large, high risk projects because risks are found early, but it can be expensive and needs risk assessment expertise", ["large", "high risk", "expensive", "expert", "early"]),
        ], "In the waterfall lifecycle the stages, analysis, design, implementation, testing and evaluation, are completed one after another, and each is finished and signed off before the next begins, so going back to change something is difficult. The user is involved mainly at the start and the end, so it suits projects whose requirements are clear and fixed. The spiral model goes round a series of loops. In each loop the team plans, analyses the risks, builds a version and evaluates it before starting the next loop. Because risks are found and dealt with early, it suits large, high risk projects, but it is expensive and needs people skilled in risk assessment.",
              command="Describe", label="1(c)(ii)"),

        # ---------------------------------------------------- 2 sorting
        table("A program stores seven words in an unordered 1 dimensional array. It sorts them into ascending alphabetical order using an insertion sort. The array starts as:\n\nmoth, bee, wren, ant, owl, crab, deer\n\nComplete the table to show the contents of the array after each pass of the insertion sort. Write the words separated by commas.",
              ["Pass", "Contents of the array"],
              [["1", "=bee, moth, wren, ant, owl, crab, deer|bee moth wren ant owl crab deer"],
               ["2", "=bee, moth, wren, ant, owl, crab, deer|bee moth wren ant owl crab deer"],
               ["3", "=ant, bee, moth, wren, owl, crab, deer|ant bee moth wren owl crab deer"],
               ["4", "=ant, bee, moth, owl, wren, crab, deer|ant bee moth owl wren crab deer"],
               ["5", "=ant, bee, crab, moth, owl, wren, deer|ant bee crab moth owl wren deer"],
               ["6", "=ant, bee, crab, deer, moth, owl, wren|ant bee crab deer moth owl wren"]],
              groups=[("Pass 1", [0]), ("Passes 2 and 3", [1, 2]), ("Pass 4", [3]), ("Pass 5", [4]), ("Pass 6", [5])],
              model="Each pass takes the next word and inserts it into the sorted words before it: bee goes before moth, wren stays, ant goes to the front, owl goes between moth and wren, crab goes between bee and moth, and deer goes between crab and moth.",
              width=40, label="2(a)"),
        boxes("The function comesFirst():\n\n- takes two lowercase strings as parameters\n- compares the first character of each string\n- returns true if the first string comes first alphabetically, and false otherwise.\n\nYou can assume that no two strings start with the same character. Complete the function by writing the missing items (1) to (3).",
              [("(1)", ["name2"]), ("(2)", ["letter1 < letter2", "letter2 > letter1"]), ("(3)", ["false"])],
              model="The second parameter is name2. The first string comes first when letter1 < letter2, and the function returns false otherwise.",
              figure=COMES_FIRST, label="2(b)(i)"),
        prog("The array names holds seven lowercase strings, and no two of them start with the same character.\n\nWrite the procedure sortNames(names), which sorts the array into ascending alphabetical order using a bubble sort. It must:\n\n- compare neighbouring strings using the function comesFirst, which is given in Python\n- swap two strings when the second one comes first\n- be efficient, stopping as soon as a pass makes no swaps.",
             COMES_FIRST_PY + "\n\ndef sortNames(names):\n    # sort names into alphabetical order using a bubble sort\n    pass\n",
             COMES_FIRST_PY + SORT_NAMES,
             [("Sorts the names into alphabetical order", T("n = ['wren', 'ant', 'owl', 'bee', 'moth', 'crab', 'deer']\nsortNames(n)\nresult = n", ANIMALS)),
              ("Compares the names with comesFirst", 'uses(r"(?<!def )comesFirst\\s*\\(")'),
              ("Swaps two names when the second comes first", T("n = ['bee', 'ant']\nsortNames(n)\nresult = n", ["ant", "bee"])),
              ("Works when the names start in reverse order", T("n = ['wren', 'owl', 'moth', 'deer', 'crab', 'bee', 'ant']\nsortNames(n)\nresult = n", ANIMALS)),
              ("Leaves names that are already in order unchanged", T("n = ['ant', 'bee', 'crab']\nsortNames(n)\nresult = n", ["ant", "bee", "crab"])),
              ("Is efficient: a list already in order takes only one pass", T(READS + "n = Look(%r)\nsortNames(n)\nresult = (list(n), Look.reads <= 20)" % ANIMALS, (ANIMALS, True)))],
             model="Repeat passes while a swap has been made. In each pass compare each pair of neighbours with comesFirst and swap them when it returns False, setting a flag. When a pass makes no swaps the list is sorted and the loop stops; each pass can also stop one place earlier than the last.",
             wrong=[COMES_FIRST_PY + "\n\ndef sortNames(names):\n    for p in range(len(names) - 1):\n        for i in range(len(names) - 1):\n            if not comesFirst(names[i], names[i + 1]):\n                names[i], names[i + 1] = names[i + 1], names[i]\n",
                    COMES_FIRST_PY + "\n\ndef sortNames(names):\n    names.sort()\n"],
             label="2(b)(ii)", filename="sortnames.py"),

        # ---------------------------------------------------- 3 stacks
        write("A stack is Last In First Out (LIFO), while a queue is First In First Out (FIFO). Describe **one** other difference between a stack and a queue.", 2, [
            ("Items are added to and removed from the same end of a stack, the top, but a queue adds at the back and removes from the front", ["same end", "one end", "top", "front", "back", "rear", "head", "tail", "other end"]),
            ("So a stack needs only one pointer, while a queue needs two and may be circular so that space at the front is reused", ["one pointer", "two pointers", "circular", "wrap", "reuse"]),
        ], "A stack adds and removes items at the same end, the top, so it needs only one pointer. A queue adds items at the back and removes them from the front, so it needs two pointers, and it is often circular so that the spaces freed at the front can be reused.",
              command="Describe", label="3(a)",
              lead="A program uses a stack to store the screens a user has opened, so that the Back button can return to the previous screen. The stack is a 1 dimensional array of 500 elements, indexed from 0, and top holds the index of the item at the top of the stack. top is `-1` when the stack is empty."),
        ans("Identify the data type of the value returned by the function push().", ["boolean", "bool"],
            model="It returns true or false, so Boolean.", width=12, label="3(b)(i)", figure=PUSH_FN),
        write("Explain why stack and top are passed by reference but newItem is passed by value.", 3, [
            ("stack and top are changed by the function", ["changed", "updated", "modified", "altered"]),
            ("Passing them by reference means the changes are made to the originals, so they are kept after the function ends", ["original", "kept", "after the function", "main program", "persist", "remain"]),
            ("newItem is only read, so a copy is enough, and passing by value stops the original being changed by mistake", ["only read", "not changed", "copy", "cannot be changed", "protect", "accident", "only used"]),
        ], "push() changes stack and top, and passing them by reference means it changes the original variables, so the new item and the new top are still there when the function ends. newItem is only read, so a copy of its value is all that is needed, and the original cannot be changed by accident.",
              command="Explain", label="3(b)(ii)"),
        write("Describe the decision that is made in the function push() and how it affects the outcome.", 2, [
            ("It checks whether the stack is full, which is when top is 499", ["full", "499", "top == 499"]),
            ("If it is full, the item is not added and false is returned; otherwise the item is added at the new top and true is returned", ["not added", "return false", "returns false", "added", "returns true", "true"]),
        ], "push() checks whether the stack is full, which is when top is 499. If it is, the item is not added and false is returned. If not, top goes up by 1, the item is stored there and true is returned.",
              command="Describe", label="3(b)(iii)"),
        prog("In Python, push() uses the global variables stack and top. Write a procedure addItem(item) that calls push() to store item, and outputs Added if it was stored or Stack full if it was not. Then call addItem to store the number 815.",
             PUSH_PY + "\n\n# write the procedure addItem here, then call it to store 815\n",
             PUSH_PY + ADD_ITEM,
             [("Calls push from addItem, so 815 is stored at the top of the stack", 'ns()["stack"][0] == 815 and ns()["top"] == 0'),
              ("Outputs Added when the item is stored", 'has(run(), "added")'),
              ("Outputs Stack full when push returns False", 'has((lambda g: (g.__setitem__("top", 499), printed("addItem", 7))[1])(ns()), "stack full")')],
             model="if push(item): print(\"Added\") else: print(\"Stack full\"). The value push() returns decides which message is output.",
             wrong=[PUSH_PY + '\n\ndef addItem(item):\n    push(item)\n    print("Added")\n\n\naddItem(815)\n',
                    PUSH_PY + '\n\ndef addItem(item):\n    stack[0] = item\n    print("Added")\n\n\naddItem(815)\n'],
             label="3(b)(iv)", filename="stack.py"),
        write("The function pop() returns the item at the top of the stack, or `-999` if the stack is empty. Describe the steps that will be taken in the function pop().", 4, [
            ("Check whether the stack is empty: whether top is `-1`", ["all: check & empty", "all: test & empty", "all: check & -1", "all: test & -1", "if top", "whether top", "top == -1", "top = -1", "top equals"]),
            ("If it is empty, return `-999`", ["-999", "999"]),
            ("Otherwise copy the item at stack[top] into a variable", ["copy", "store", "read", "saves", "into a variable", "in a variable", "retrieve", "gets the item", "takes the item", "return stack[top]", "item at stack[top]", "value at stack[top]", "= stack[top]", "item at the top"]),
            ("Take 1 off top, then return the item", ["subtract", "decrease", "minus", "decrement", "take 1", "1 off top", "one off top", "top = top - 1", "top -= 1", "to top - 1", "return the item"]),
        ], "pop() first checks whether the stack is empty, which is when top is `-1`, and if so returns `-999`. Otherwise it copies the item at stack[top] into a variable, takes 1 off top, and returns the item.",
              command="Describe", label="3(c)"),

        # ---------------------------------------------------- 4 searching
        write("Compare the suitability of a binary search and a linear search for finding a parcel's record.\n\nYou should include the following in your answer:\n\n"
              "- the features of a binary search and a linear search, and any preconditions\n- the benefits and drawbacks of each search, including the preconditions, in this scenario\n"
              "- a conclusion that justifies the most appropriate algorithm for this scenario.", 9, [
            ("Linear search checks each record in turn until the tracking number is found or the end is reached", ["in turn", "one by one", "sequential", "every record", "from the start"]),
            ("Linear search has no precondition, so it works on this unordered array", ["unsorted", "unordered", "no precondition", "any order", "not sorted", "does not need"]),
            ("Linear search is slow here: up to 500 000 comparisons, O(n)", ["500 000", "500000", "slow", "o(n)", "every record", "worst case", "linear time"]),
            ("Binary search repeatedly checks the middle record and discards the half that cannot contain the tracking number", ["middle", "discard", "half", "halves"]),
            ("Binary search needs the array to be sorted by tracking number first", ["sorted", "precondition", "in order", "sort first"]),
            ("Sorting 500 000 records takes a long time, O(n log n), and must be repeated as new parcels are added", ["sorting takes", "time to sort", "n log n", "new parcels", "re sort", "resort", "added", "long time"]),
            ("Once the array is sorted, a binary search needs at most about 19 comparisons, O(log n)", ["19", "20", "log", "logarithmic", "few comparisons"]),
            ("With many searches, and customers entering several numbers at once, the cost of sorting is soon outweighed", ["many searches", "several", "multiple", "outweigh", "worth", "repeated"]),
            ("A justified conclusion for this scenario", ["conclusion", "recommend", "overall", "best", "should be kept sorted", "should use a binary search", "records should", "binary search is better", "on balance", "in conclusion", "to conclude", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "A linear search checks each record in turn until it finds the tracking number or reaches the end. It has no precondition, so it works on the unordered array as it is, but it is O(n): a search may need all 500 000 comparisons, and a customer who enters several numbers waits for several full searches. A binary search checks the middle record and discards the half that cannot contain the number, repeating until it is found. It needs the array to be sorted by tracking number first, which takes O(n log n) time for 500 000 records and has to be maintained as new parcels are added. Once sorted, though, each search needs at most about 19 comparisons, O(log n). Because the company searches constantly and customers often enter several numbers, the one off cost of sorting is soon outweighed, so the records should be kept sorted and searched with a binary search.",
              command="Compare", label="4",
              lead="A delivery company stores the records of 500 000 parcels in an unordered 1 dimensional array. Each record holds 15 data items, including a unique integer tracking number. A customer enters a tracking number, and the program outputs the parcel's details or a message saying it was not found. Some customers enter several tracking numbers at once."),

        # ---------------------------------------------------- 5 programming and testing
        prog("A program is being written to convert 2 digit hexadecimal numbers into denary. For example, 3C is 3 × 16 + 12 = 60.\n\nWrite a program that:\n\n- takes a 2 digit hexadecimal number as a string input, using capital letters for the digits A to F\n- converts the number to denary, working out the value of each digit itself\n- outputs the denary number.",
             "# Write your program here\n",
             HEX,
             [("Converts a number with no letters: 10 is 16", 'nums(run(["10"]))[-1:] == [16]'),
              ("Converts a letter digit: 1A is 26", 'nums(run(["1A"]))[-1:] == [26]'),
              ("Multiplies the first digit by 16: A0 is 160", 'nums(run(["A0"]))[-1:] == [160]'),
              ("Converts the largest value, FF, to 255", 'nums(run(["FF"]))[-1:] == [255]'),
              ("Works out the value itself, without int(..., 16) or hex", 'not uses(r"int\\s*\\([^)]*,\\s*16", r"0x", r"\\bhex\\s*\\(")')],
             model="Find each digit's value, for example with \"0123456789ABCDEF\".index(digit), then the denary value is the first digit's value × 16 + the second digit's value.",
             wrong=['number = input()\nprint(int(number[0]) * 16 + int(number[1]))\n',
                    'digits = "0123456789ABCDEF"\nnumber = input()\nprint(digits.index(number[0]) + digits.index(number[1]) * 16)\n'],
             label="5(a)", filename="hex.py"),
        write("The program will be extended to convert hexadecimal numbers of any length. Describe how black box testing and white box testing could be used to test the program.", 4, [
            ("Black box testing checks the output for each input against the expected output, without looking at the code", ["black box", "without looking", "inputs and outputs", "expected output"]),
            ("For example, entering 00, 1A, FF and 3E8 and checking that the outputs are 0, 26, 255 and 1000", ["00", "ff", "1a", "expected", "compare", "test data", "check the output"]),
            ("White box testing uses knowledge of the code to test every path through it", ["white box", "every path", "each path", "structure", "knowledge of the code", "all paths", "branch"]),
            ("For example, choosing data so every branch and loop runs, such as digits with and without letters, and numbers of one and several digits", ["every branch", "loop", "with and without letters", "each branch", "trace", "all routes"]),
        ], "Black box testing treats the program as a box whose inside is not seen: inputs such as 00, 1A, FF and 3E8 are entered and the outputs checked against the expected 0, 26, 255 and 1000. White box testing uses knowledge of the code to test every path through it, choosing data so that every branch and loop runs, such as digits with and without letters and numbers of different lengths.",
              command="Describe", label="5(b)"),

        # ---------------------------------------------------- 6 problem solving
        prog("A machine fills bags of rice. Each bag must weigh between 1990 grams and 2010 grams inclusive. Three containers, X, Y and Z, slowly fill with rice. When two or three of them together hold a weight in that range, they are emptied into the bag.\n\n"
             "The function fillBag(x, y, z) takes the weight in each container. It checks the containers in this order: all three together, then X and Y, then X and Z, then Y and Z. For the first combination whose total is in range, it empties each container in it by calling emptyX(), emptyY() or emptyZ(), and returns True. If no combination is in range, it returns False.\n\n"
             "You can assume that one container never holds enough rice on its own. Write the function fillBag.",
             EMPTIERS + "\n\ndef fillBag(x, y, z):\n    pass\n",
             EMPTIERS + FILL_BAG,
             [("X and Y in range: empties X and Y and returns True", T(_bag(1000, 995, 700), (True, ["X", "Y"]))),
              ("X and Z in range: empties X and Z", T(_bag(1200, 300, 800), (True, ["X", "Z"]))),
              ("Y and Z in range: empties Y and Z", T(_bag(500, 1100, 900), (True, ["Y", "Z"]))),
              ("Only all three together in range: empties all three", T(_bag(700, 650, 650), (True, ["X", "Y", "Z"]))),
              ("1990 and 2010 are both in range", T(_bag(1000, 990, 50), (True, ["X", "Y"])) + " and " + T(_bag(1010, 1000, 50), (True, ["X", "Y"]))),
              ("1989 and 2011 are out of range", T(_bag(1000, 989, 2000), (False, [])) + " and " + T(_bag(1011, 1000, 3000), (False, []))),
              ("Returns False and empties nothing when no combination is in range", T(_bag(500, 500, 500), (False, [])))],
             model="Test the total of all three first, then each pair in the order given, using >= 1990 and <= 2010 so that both limits count. Call the empty function for each container in the first combination that fits and return True; if none fits, return False.",
             wrong=[EMPTIERS + FILL_BAG.replace("1990 <=", "1990 <").replace("<= 2010", "< 2010"),
                    EMPTIERS + FILL_BAG.replace("    if 1990 <= x + y + z <= 2010:\n        emptyX()\n        emptyY()\n        emptyZ()\n        return True\n", "")],
             label="6", filename="fillbag.py"),
    ],
)

PAPERS = [H446_01_C, H446_02_C, H046_01_A, H046_02_A]
