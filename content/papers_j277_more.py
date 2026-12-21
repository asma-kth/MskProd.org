"""OCR GCSE Computer Science J277: Paper 1 C, Paper 1 D and Paper 2 C.

Each follows the layout of a recent J277 paper question by question, with new
contexts, numbers and wording: 80 marks in 1 hour 30 minutes. Paper 1 C ends
its systems half with an 8 mark discussion of a phone maker's decisions and
Paper 1 D with an 8 mark discussion of wired and wireless connections. Paper 2 C
has a 50 mark Section A and a 30 mark Section B, a fitness app, whose programs
are written in Python so they can be run and marked.
"""
from mskbuild.examkit import tick, rows, ans, boxes, table, calc, write, prog, db, sql
from mskbuild.models import Paper

ACC = "var(--teal)"


# ===================================================================== J277/01 C

J277_01_C = Paper(
    slug="j277-paper-1-c",
    title="GCSE Computer Science Paper 1 C: Computer Systems",
    course="GCSE Computer Science", board="OCR", code="J277/01",
    minutes=90, marks=80, accent=ACC, spec="J277", full=True,
    blurb="A full length J277/01 paper: sound and image files, choosing storage, operating systems and utilities, an 8 mark discussion of a phone maker's decisions, a library's network, the cloud, packet switching and copyright, then binary, hexadecimal and character sets.",
    calculator="No calculator is permitted.",
    instructions=["Use the units asked for. Where a calculation asks for kilobytes, 1 kilobyte = 1000 bytes is expected, and 1024 is also accepted."],
    questions=[
        # ---------------------------------------------------- 1 data and storage
        boxes("Complete the description of how a computer stores sound. Write one term from the list in each gap. Not all of the terms are used.\n\n"
              "*analogue, binary, bit depth, colour depth, digital, hertz, higher, lower, pixel, resolution, sample, sample rate*\n\n"
              "A microphone produces an **(1)** signal, which must be converted into digital data before a computer can store it. "
              "The amplitude of the sound wave is measured at regular intervals, and each measurement is called a **(2)**. "
              "The number of measurements taken each second is the **(3)**, which is measured in **(4)**. "
              "The number of bits used to store each measurement is the **(5)**. "
              "Using a **(6)** sample rate gives a recording that is closer to the original sound, but makes the file larger.",
              [("(1)", ["analogue", "analog"]), ("(2)", ["sample"]), ("(3)", ["sample rate", "sampling rate"]),
               ("(4)", ["hertz", "hz"]), ("(5)", ["bit depth"]), ("(6)", ["higher"])],
              model="An analogue signal is sampled: each measurement of the amplitude is a sample. The sample rate is the number of samples taken each second, measured in hertz, and the bit depth is the number of bits for each sample. A higher sample rate is closer to the original sound but needs more data.",
              label="1(a)", lead="A student is making a podcast about local history, with sound recordings and photographs."),
        write("Define the term colour depth.", 1, [
            ("The number of bits used to store the colour of each pixel", ["bits per pixel", "bits for each pixel", "bits used", "number of bits", "each pixel"]),
        ], "Colour depth is the number of bits used to store the colour of each pixel.",
              command="Define", label="1(b)(i)",
              lead="The student scans 5 photographs. Each image has a resolution of 1000 × 600 pixels and a colour depth of 16 bits."),
        calc("Calculate the total file size of the 5 images in kilobytes. Show your working.",
             ["6000", "5859.375"], 2, [
                 ("Multiplies the width by the height by the colour depth, or multiplies by 5 for the five images",
                  ["1000 x 600", "1000 × 600", "600000", "600 000", "600,000", "9600000", "9 600 000", "9,600,000", "48000000", "48 000 000", "48,000,000", "x 5", "× 5"])],
             model="1000 × 600 = 600,000 pixels. 600,000 × 16 = 9,600,000 bits for one image, and × 5 = 48,000,000 bits for all five. 48,000,000 ÷ 8 = 6,000,000 bytes, and ÷ 1000 = 6000 KB (5859.375 KB using 1024).",
             unit="KB", tol=0.05, label="1(b)(ii)"),
        ans("State the minimum number of bits needed to represent 500 different colours.", "9", numeric=True,
            model="8 bits give only 2 to the power 8 = 256 colours; 9 bits give 512, which is enough for 500.", width=6, label="1(b)(iii)"),
        write("The student wants to post a copy of the photographs and the podcast to a relative who lives abroad. Identify whether the student should use an optical or a solid state storage device, and justify your choice.", 4, [
            ("Durable: it is unlikely to be damaged when it is posted", ["durable", "robust", "damage", "scratch", "break", "moving parts", "survive"]),
            ("Enough capacity to hold all of the files", ["capacity", "enough space", "large", "big enough", "fit", "gb", "gigabyte", "store all"]),
            ("Small and light, so it is easy and cheap to post", ["small", "light", "portable", "envelope", "cheap to post", "easy to post"]),
            ("Can be read by most computers without a special drive, or is cheap enough to give away", ["usb", "compatible", "no drive", "any computer", "most computers", "cheap", "low cost", "cost"]),
        ], "Solid state, such as a USB memory stick. It has no moving parts, so it is unlikely to be damaged in the post, and its capacity is easily large enough for all of the photographs and the recording. It is small and light, so it is cheap to post, and it plugs into almost any computer through a USB port, whereas many computers no longer have an optical drive.",
              command="Justify", label="1(c)"),

        # ---------------------------------------------------- 2 systems software
        rows("Tick (✓) one box in each row to identify the operating system function that manages each task.",
             ["Memory management", "Peripheral management", "User management", "File management"],
             [("Sharing RAM between several programs that are open at once", "Memory management"),
              ("Moving a file into a different folder", "File management"),
              ("Checking a username and password when someone logs on", "User management"),
              ("Using a driver to communicate with a webcam", "Peripheral management"),
              ("Moving data between RAM and virtual memory", "Memory management")],
             model="Memory management shares out RAM and swaps data in and out of virtual memory. File management organises files and folders, user management controls accounts and logins, and peripheral management uses drivers to communicate with devices.",
             label="2(a)", lead="The computers at a school run an operating system and utility software."),
        write("State what is meant by utility software.", 1, [
            ("Software that maintains the computer: housekeeping tasks that keep it running well", ["maintain", "maintenance", "housekeeping", "running smoothly", "optimis", "optimiz", "performance", "manage"]),
        ], "Utility software carries out housekeeping tasks that maintain the computer and keep it running well, such as backing up, compressing, encrypting or defragmenting files.",
              command="State", label="2(b)(i)"),
        write("Explain the purpose and function of compression software.", 3, [
            ("It reduces the size of files", ["smaller", "reduce", "size", "compress"]),
            ("It uses an algorithm that stores repeated data only once, or removes data that is not needed", ["algorithm", "repeated", "repeat", "pattern", "remove", "lossless", "lossy", "unnecessary"]),
            ("So files take up less storage space and are quicker to send", ["less storage", "less space", "storage", "quicker", "faster", "send", "transfer", "download", "bandwidth"]),
        ], "Compression software makes files smaller. It uses an algorithm to find repeated patterns and store them only once (lossless), or to remove detail that is not needed (lossy). The smaller files take up less storage space and are quicker to send over a network.",
              command="Explain", label="2(b)(ii)"),

        # ---------------------------------------------------- 3 extended response
        write("A company designs and sells smartphones. To lower its costs, it decides to glue the battery inside its phones so that the battery cannot be replaced, and to stop selling spare parts two years after each phone is released. It will also release a new model every year.\n\n"
              "Discuss the impact of these decisions on the company and on its customers.\n\nIn your answer, include:\n\n- ethical issues\n- environmental issues\n- benefits and drawbacks.", 8, [
            ("Company benefit: phones are cheaper to make, so profits are higher or prices can be lower", ["cheaper", "lower cost", "profit", "save money", "reduce cost", "saves money"]),
            ("Company benefit: customers have to buy new phones more often, so sales increase", ["more sales", "sell more", "buy new", "upgrade", "more often", "repeat"]),
            ("Company drawback: its reputation may suffer and customers may switch to rivals", ["reputation", "switch", "rival", "competitor", "bad press", "lose customers", "boycott"]),
            ("Customer drawback: the whole phone must be replaced when only the battery fails, which is expensive", ["expensive", "replace the whole", "new phone", "whole phone", "money", "afford", "cost"]),
            ("Ethical: deliberately shortening a product's life (planned obsolescence) is unfair to customers", ["obsolescence", "unfair", "ethical", "exploit", "take advantage", "deliberate"]),
            ("Ethical: customers on low incomes may be unable to afford a replacement (the digital divide)", ["digital divide", "afford", "poorer", "low income", "excluded"]),
            ("Environmental: more electronic waste in landfill, containing toxic materials", ["waste", "landfill", "toxic", "thrown away", "dump"]),
            ("Environmental: making new phones uses more raw materials, rare metals and energy", ["raw materials", "mining", "rare", "energy", "carbon", "emissions", "resources", "metals"]),
        ], "The company benefits because phones without replaceable batteries are cheaper to build, which raises its profit, and because customers must buy a new phone when the battery wears out, which increases sales, helped by a new model every year. However, customers may see this as deliberately shortening the life of the product, planned obsolescence, which is unfair and could damage the company's reputation and send customers to rivals who sell repairable phones. Customers face the cost of replacing a whole phone when only the battery has failed, and those on low incomes may not be able to afford it, widening the digital divide. The environmental impact is serious: discarded phones add to electronic waste, which contains toxic materials that can leak from landfill, and every new phone uses more raw materials, rare metals mined at a high environmental cost, and energy. On balance the savings for the company are outweighed by the harm to customers and the environment, and the company risks losing customers who care about repairability.",
              command="Discuss", label="3"),

        # ---------------------------------------------------- 4 networks
        write("Identify **two** reasons why this network is a LAN and not a Wide Area Network (WAN).", 2, [
            ("It covers a small geographical area: one building or site", ["small", "one building", "single building", "one site", "small area", "geographical"]),
            ("The library owns the network hardware and infrastructure", ["owns", "own", "infrastructure", "hardware", "third party", "not leased"]),
        ], "It covers a small geographical area, one building, and the library owns all of the hardware and cabling rather than using infrastructure owned by a third party.",
              command="Identify", label="4(a)",
              lead="A public library is setting up a network of 30 computers in its building, connected as a Local Area Network (LAN)."),
        write("The network design uses a star topology. Describe what is meant by a star topology.", 2, [
            ("Every device is connected to a central device, such as a switch", ["central", "switch", "hub", "middle", "centre", "center"]),
            ("Each device has its own cable to the centre, and all data passes through the central device", ["own cable", "own connection", "separate", "individual", "each device", "through the switch", "passes through"]),
        ], "In a star topology every device has its own cable to a central switch, and all data between devices passes through the switch.",
              command="Describe", label="4(b)(i)"),
        write("Describe **one** benefit and **one** drawback of the network using a star topology instead of a mesh topology.", 4, [
            ("Benefit: it is cheaper and simpler, with less cabling, and new devices are easy to add", ["cheaper", "less cabl", "fewer cables", "less cable", "cost", "easier to add", "easy to add", "simpler"]),
            ("Because each device needs only one connection, to the switch", ["one connection", "only one", "one cable", "not connected to every", "fewer connections"]),
            ("Drawback: if the central switch fails, the whole network stops working", ["switch fails", "central", "whole network", "single point", "goes down", "stops"]),
            ("Because all data passes through the switch, with no other route as there is in a mesh", ["no other route", "no alternative", "only route", "all data", "through the switch", "other path", "redundant", "redundancy"]),
        ], "Benefit: a star needs much less cabling than a mesh, because each device needs only one connection, to the switch, so it is cheaper to install and new devices are easy to add. Drawback: all data passes through the central switch, so if it fails the whole network stops, whereas a mesh has other routes the data could take.",
              command="Describe", label="4(b)(ii)"),
        write("The library decides that the staff computers will use wired connections, while visitors will use wireless connections. Explain why wired connections are more suitable for the staff computers.", 3, [
            ("Wired connections are faster, with a higher bandwidth, and more reliable", ["faster", "bandwidth", "speed", "reliable", "stable"]),
            ("They suffer less interference, from walls or other devices, so fewer errors occur", ["interference", "walls", "fewer errors", "signal", "obstacle", "not affected by interference", "no interference", "fewer packets are lost", "packets lost"]),
            ("They are more secure, because data cannot be intercepted without physical access to a cable", ["secure", "securely", "intercept", "physical", "hack", "eavesdrop"]),
        ], "Wired connections have a higher bandwidth and are more reliable, so staff can work with members' records quickly. They are not affected by interference from walls or other devices, so fewer packets are lost. They are also more secure, because data can only be intercepted by someone with physical access to the cables, which matters for personal data.",
              command="Explain", label="4(c)(i)"),
        write("Explain how each of these factors can affect the performance of the library's network:\n\n- interference\n- the number of devices connected to a wireless access point.", 4, [
            ("Interference from walls, other devices or other networks weakens the wireless signal", ["walls", "weaken", "signal", "other devices", "microwave", "obstruct"]),
            ("So data is corrupted or lost and has to be sent again, which slows the network", ["corrupt", "resent", "sent again", "retransmit", "errors", "packet loss", "slower", "lost"]),
            ("The devices connected to one access point share its bandwidth", ["share", "bandwidth", "split", "divided"]),
            ("So the more devices there are, the less bandwidth each gets and the slower transfers become", ["less bandwidth", "slower", "collision", "congestion", "each device gets less", "wait"]),
        ], "Interference from walls, electrical equipment or neighbouring networks weakens the wireless signal, so packets are corrupted or lost and have to be sent again, which slows the network down. Every device connected to an access point shares its bandwidth, so the more devices there are, the less bandwidth each one gets and the slower its transfers become.",
              command="Explain", label="4(c)(ii)"),
        write("The library will store data about its members and the books they borrow using cloud storage. Describe the benefits to the library of storing the data on the cloud.", 5, [
            ("The data can be accessed from any device with an internet connection, anywhere", ["anywhere", "any device", "any location", "remote", "internet connection", "any computer"]),
            ("The library does not need to buy and maintain its own servers or storage hardware", ["buy", "hardware", "servers", "maintain", "maintenance", "equipment"]),
            ("The provider backs up the data, so it is less likely to be lost", ["backup", "back up", "backed up", "not lost", "recover", "disaster"]),
            ("Storage can easily be increased as needed, paying only for what is used", ["scalable", "scale", "increase", "more storage", "pay for what", "subscription", "as needed", "expand"]),
            ("The provider's specialist staff manage security and updates", ["security", "updates", "specialist", "expert", "provider manages", "maintained by"]),
        ], "Staff can reach the data from any device with an internet connection, including at other branches. The library does not have to buy, house and maintain its own servers, because the provider does this. The provider backs the data up, so it is unlikely to be lost, and the library can increase its storage whenever it needs to, paying only for what it uses. Security and updates are handled by the provider's specialist staff.",
              command="Describe", label="4(d)"),
        ans("Identify the device in the LAN that sends data only to the computer it is addressed to, using the MAC address.",
            ["switch", "network switch"], model="A switch reads the MAC address of each frame and sends it only to the device it is for.", width=14, label="4(e)(i)"),
        rows("Each computer is given an IPv4 address. Tick (✓) one box in each row to identify whether each IPv4 address is valid or invalid.",
             ["Valid", "Invalid"],
             [("172.16.254.1", "Valid"), ("192.168.1.256", "Invalid"), ("10.0.15", "Invalid"), ("8.8.4.4", "Valid")],
             model="An IPv4 address is four numbers, each from 0 to 255, separated by dots. 256 is too large, and 10.0.15 has only three numbers.",
             label="4(e)(ii)"),
        write("A member downloads a large electronic book from a web server. Describe how packet switching is used to send the book across the internet.", 4, [
            ("The file is split into small packets", ["split", "packets", "broken", "divided", "small"]),
            ("Each packet has a header holding the destination IP address and its packet number", ["header", "destination", "ip address", "sequence", "packet number", "order"]),
            ("Packets are sent independently and may take different routes, with routers forwarding each one", ["different routes", "router", "independent", "independently", "separately", "different paths", "fastest route"]),
            ("At the destination they are reassembled in order using the packet numbers, and any missing packet is requested again", ["reassembl", "put back", "in order", "correct order", "resent", "missing"]),
        ], "The book is split into small packets. Each packet is given a header containing the destination IP address and a packet number. Routers forward each packet independently along the best route available, so packets may take different routes and arrive out of order. The member's computer reassembles them in order using the packet numbers and requests any packet that is missing.",
              command="Describe", label="4(e)(iii)"),
        write("The library wants to put photographs taken by a local photographer on its website. Identify **one** piece of legislation the library must follow, and describe the steps it needs to take to meet the requirements of this legislation.", 4, [
            ("The Copyright, Designs and Patents Act 1988", ["copyright"]),
            ("Ask the photographer for permission to use the photographs", ["permission", "ask", "consent", "agree"]),
            ("Pay for a licence if one is needed, and use the photographs only as the licence allows", ["licence", "license", "pay", "fee", "terms"]),
            ("Credit the photographer by name alongside the photographs", ["credit", "acknowledge", "name", "attribut"]),
        ], "The Copyright, Designs and Patents Act 1988. The photographer owns the copyright, so the library must ask for permission before using the photographs, pay for a licence if the photographer requires one and keep to its terms, and credit the photographer by name on the website.",
              command="Identify", label="4(f)"),

        # ---------------------------------------------------- 5 binary
        tick("Tick (✓) one box to identify the number of megabytes that is the same as 3 terabytes.",
             ["3000 MB", "30 000 MB", "300 000 MB", "*3 000 000 MB"],
             "1 terabyte is 1000 gigabytes and 1 gigabyte is 1000 megabytes, so 3 TB = 3 × 1000 × 1000 = 3,000,000 MB.", label="5(a)"),
        table("Each row of the table holds one number written in denary, as an 8 bit binary value and as a 2 digit hexadecimal value. Complete the table by writing in the missing values.",
              ["Denary", "8 bit binary", "2 digit hexadecimal"],
              [["45", "=00101101", "2D"], ["=90", "01011010", "5A"], ["172", "10101100", "=AC"], ["233", "=11101001", "E9"]],
              model="45 = 32 + 8 + 4 + 1 = 0010 1101. 0101 1010 = 64 + 16 + 8 + 2 = 90. 1010 1100 splits into 1010, which is A, and 1100, which is C: AC. 233 = 128 + 64 + 32 + 8 + 1 = 1110 1001.",
              width=10, label="5(b)"),
        calc("Add these two 8 bit binary numbers. Show your working.\n\n0110 1011 + 0011 0110", "10100001", 2, [
            ("Shows the carries in the working", ["carry", "carries", "carried"])],
             model="Working from the right, every column where 1 + 1 makes 10 gives 0 and carries 1 to the next column. The answer is 1010 0001, which is 161 (107 + 54).",
             numeric=False, label="5(c)"),
        tick("Tick (✓) one box to identify the result of a left binary shift of 3 places on the binary number 0001 0110.",
             ["*1011 0000", "0000 0010", "0101 1000", "0010 1100"],
             "Each bit moves three places left and zeros fill the gaps: 0001 0110 (22) becomes 1011 0000 (176), which is 22 × 8.", label="5(d)"),
        write("Describe the binary shift that can be used to divide any number by 4.", 2, [
            ("A right shift", ["right"]),
            ("Of 2 places", ["2 places", "two places", "2"]),
        ], "Shift every bit 2 places to the right. Each place right halves the number, so two places divide it by 4, and any remainder is lost.",
              command="Describe", label="5(e)"),

        # ---------------------------------------------------- 6 characters and the CPU
        boxes("Write the binary codes that represent the word BIB in ASCII.",
              [("First letter", ["01000010"]), ("Second letter", ["01001001"]), ("Third letter", ["01000010"])],
              groups=[("B as 0100 0010, both times", [0, 2]), ("I as 0100 1001", [1])],
              model="Each letter's code is 1 more than the letter before. D is 0100 0100, so C is 0100 0011 and B is 0100 0010. G is 0100 0111, so H is 0100 1000 and I is 0100 1001.",
              figure="| Character | Binary code |\n|---|---|\n| D | 0100 0100 |\n| E | 0100 0101 |\n| F | 0100 0110 |\n| G | 0100 0111 |",
              label="6(a)", lead="A computer uses the ASCII character set. Part of the ASCII character set is shown."),
        write("A text file contains 100 basic Latin letters. Explain how its size in bytes compares when it is stored using UTF-8 and when it is stored using UTF-16.", 2, [
            ("UTF-8 uses one byte for each basic Latin letter, the same as 8 bit ASCII, so 100 bytes", ["100 bytes", "one byte", "1 byte", "same as ascii", "same size as ascii"]),
            ("UTF-16 uses two bytes for each letter, so 200 bytes, ignoring any byte order mark", ["200 bytes", "two bytes", "2 bytes", "16 bits", "twice", "double"]),
        ], "UTF-8 stores each basic Latin letter in one byte, with the same code as 8 bit ASCII, so the file is 100 bytes. UTF-16 uses two bytes for each of these letters, so the same file is 200 bytes, ignoring any byte order mark. The UTF-16 file is twice the size even though both encodings are Unicode.",
              command="Explain", label="6(b)"),
        write("State the purpose of the Memory Address Register (MAR) and the purpose of the accumulator in a CPU.", 2, [
            ("MAR: holds the address of the memory location to be read from or written to", ["address"]),
            ("Accumulator: holds the result of a calculation carried out by the ALU", ["result", "calculation", "alu", "answer", "temporary", "temporarily"]),
        ], "The MAR holds the address of the memory location that is about to be read from or written to. The accumulator holds the result of the calculation the ALU has just carried out.",
              command="State", label="6(c)"),
    ],
)


# ===================================================================== J277/01 D

J277_01_D = Paper(
    slug="j277-paper-1-d",
    title="GCSE Computer Science Paper 1 D: Computer Systems",
    course="GCSE Computer Science", board="OCR", code="J277/01",
    minutes=90, marks=80, accent=ACC, spec="J277", full=True,
    blurb="A full length J277/01 paper: units, binary and hexadecimal, a supermarket's WAN, firewalls and protocols, character sets, the CPU and memory, storage, compression and the cloud, smart devices, an 8 mark discussion of wired and wireless connections, sound and the law.",
    calculator="No calculator is permitted.",
    instructions=["Use the units asked for. Where a calculation asks for kilobytes, 1 kilobyte = 1000 bytes is expected, and 1024 is also accepted."],
    questions=[
        # ---------------------------------------------------- 1 binary and hexadecimal
        tick("Tick (✓) one box to identify the statement that is false.",
             ["1000 kilobytes is equivalent to 1 megabyte", "4 bits is equivalent to 1 nibble",
              "*1000 terabytes is equivalent to 1 gigabyte", "8 bits is equivalent to 1 byte"],
             "1000 gigabytes make 1 terabyte; it is 1000 terabytes that make 1 petabyte.", label="1(a)"),
        ans("Convert the binary number 1011 0101 into denary.", "181", numeric=True,
            model="128 + 32 + 16 + 4 + 1 = 181.", width=6, label="1(b)"),
        ans("Convert the denary number 96 into hexadecimal.", ["60"],
            model="96 = 6 × 16 + 0, so it is 60 in hexadecimal.", width=6, label="1(c)(i)"),
        boxes("Give the largest 2 digit hexadecimal value, and its value in denary.",
              [("Largest 2 digit hexadecimal value", ["FF"]), ("Its value in denary", ["255"])],
              model="FF is 15 × 16 + 15 = 255, the same as 1111 1111 in binary.", label="1(c)(ii)"),
        write("Identify the binary shift that will divide the binary value 0110 1000 by 8.", 2, [
            ("A right shift", ["right"]),
            ("Of 3 places", ["3"]),
        ], "A right shift of 3 places: 0110 1000 (104) becomes 0000 1101 (13), and 104 ÷ 8 = 13.",
              command="Identify", label="1(d)"),
        write("State **one** reason why programmers often use hexadecimal instead of binary.", 1, [
            ("It is shorter and easier for people to read, remember and type, so mistakes are less likely", ["easier", "shorter", "fewer digits", "remember", "read", "less likely", "mistake", "error"]),
        ], "Hexadecimal is much shorter than binary, one digit for every four bits, so it is easier for people to read and remember and mistakes are less likely.",
              command="State", label="1(e)"),
        calc("Complete the binary addition of these two 8 bit numbers. Show your working.\n\n1001 1010 + 0101 0111", "11110001", 2, [
            ("Shows the carries in the working", ["carry", "carries", "carried"])],
             model="Working from the right, 0 + 1 = 1, then 1 + 1 = 10 gives 0 carry 1, and the carries move left until the answer is 1111 0001, which is 241 (154 + 87).",
             numeric=False, label="1(f)"),

        # ---------------------------------------------------- 2 networks
        write("Explain why the network is a Wide Area Network (WAN) and not a Local Area Network (LAN).", 2, [
            ("It covers a large geographical area: shops in many towns", ["large", "geographical", "many towns", "across the country", "different towns", "wide area", "different locations"]),
            ("It uses infrastructure owned by a third party, such as lines leased from a telecommunications company", ["third party", "leased", "telecom", "rented", "isp", "phone lines", "not own"]),
        ], "The network covers a large geographical area, shops in towns across the country, and it is connected using infrastructure owned by third parties, such as lines leased from telecommunications companies, rather than cables the supermarket owns.",
              command="Explain", label="2(a)",
              lead="A supermarket chain has 40 shops in towns across the country. The computers in every shop are connected in one network with the head office."),
        write("The network uses the TCP/IP protocols. State what is meant by a protocol.", 1, [
            ("A set of rules for how data is sent between devices", ["rules"]),
        ], "A protocol is a set of rules that devices follow when they communicate, so that data is sent and received in the same way.",
              command="State", label="2(b)"),
        write("Explain how a firewall helps to protect the network from unauthorised access.", 3, [
            ("It monitors the data coming into and going out of the network", ["monitor", "incoming", "outgoing", "traffic", "coming in", "going out"]),
            ("It checks each packet against a set of rules, such as the ports or addresses allowed", ["rules", "criteria", "port", "address", "filter", "check"]),
            ("It blocks data that does not meet the rules, such as attempts to connect from unknown sources", ["block", "stop", "prevent", "reject", "deny", "unknown", "suspicious"]),
        ], "A firewall sits between the network and the internet and monitors all data coming in and going out. It checks each packet against a set of rules, such as which ports and addresses are allowed, and blocks any packet that does not meet them, so unauthorised connections are stopped.",
              command="Explain", label="2(c)"),
        write("Product prices are stored on a server at the head office. Describe the role of the client and the role of the server when a till in a shop looks up the price of a product.", 4, [
            ("Client: sends a request for the price to the server", ["request", "asks", "sends a request"]),
            ("Client: receives the reply and displays the price at the till", ["display", "show", "receive", "output"]),
            ("Server: stores the data centrally and processes the request, looking up the price", ["store", "process", "looks up", "search", "central", "handles"]),
            ("Server: sends the price back to the client", ["sends back", "returns", "responds", "response", "back to the client", "sends the price"]),
        ], "The till is the client: it sends a request for the product's price to the server, then receives the reply and displays the price. The server stores the prices centrally; it processes the request by looking up the product and sends the price back to the till.",
              command="Describe", label="2(d)"),
        write("State the purpose of each of these protocols:\n\n- SMTP (Simple Mail Transfer Protocol)\n- HTTPS (Hypertext Transfer Protocol Secure)\n- FTP (File Transfer Protocol)", 3, [
            ("SMTP: sending email, from an email client to a server or between mail servers", ["sending email", "send email", "send mail", "outgoing email", "sending mail", "sends email"]),
            ("HTTPS: requesting and sending web pages securely, with encryption", ["web page", "secure", "securely", "encrypt", "website", "web"]),
            ("FTP: transferring files between computers", ["transfer files", "file transfer", "upload", "download", "files"]),
        ], "SMTP sends email from a client to a mail server and between mail servers. HTTPS requests and sends web pages, encrypting them so they cannot be read if intercepted. FTP transfers files between computers, for example uploading files to a web server.",
              command="State", label="2(e)"),

        # ---------------------------------------------------- 3 characters
        write("State why a computer needs a character set.", 1, [
            ("So that every character has a unique binary code that computers agree on", ["unique", "uniquely", "binary code", "code for each", "represent", "convert", "same code"]),
        ], "A character set gives every character a unique binary code, so that text can be stored in binary and every computer using the set agrees on what each code means.",
              command="State", label="3(a)"),
        boxes("Give the denary values that will be stored for the word Hid.",
              [("H", ["72"]), ("i", ["105"]), ("d", ["100"])], numeric=True,
              groups=[("72 for H", [0]), ("105 for i and 100 for d", [1, 2])],
              model="Each letter's code is 1 more than the letter before. G is 71, so H is 72. g is 103, so h is 104 and i is 105. d is 100.",
              figure="| Character | Denary value |\n|---|---|\n| D | 68 |\n| E | 69 |\n| F | 70 |\n| G | 71 |\n| d | 100 |\n| e | 101 |\n| f | 102 |\n| g | 103 |",
              label="3(b)", lead="Part of the ASCII character set is shown."),
        ans("Extended ASCII uses 8 bits for each character. Calculate how many different characters it can represent.", "256", numeric=True,
            model="2 to the power 8 = 256.", width=6, label="3(c)(i)"),
        write("Give **one** reason why 8 bits for each character is not enough for a website used by people around the world.", 1, [
            ("The world's languages use far more than 256 characters, such as thousands of Chinese characters, as well as emoji", ["more than 256", "languages", "chinese", "emoji", "alphabets", "thousands", "not enough", "symbols"]),
        ], "Only 256 characters can be represented, but the world's languages use far more, such as the thousands of characters in Chinese and Japanese, so Unicode is needed.",
              command="Give", label="3(c)(ii)"),

        # ---------------------------------------------------- 4 the CPU and memory
        boxes("Complete the description of the CPU using terms from the list. Not all of the terms are used.\n\n"
              "*accumulator, Arithmetic Logic Unit (ALU), billion, cache, Control Unit (CU), four, Memory Address Register (MAR), Memory Data Register (MDR), million, Program Counter (PC), RAM, two*\n\n"
              "The **(1)** decodes each instruction and sends signals to control the other components. "
              "The address of the next instruction to be fetched is held in the **(2)**. "
              "This address is copied into the **(3)**, and the instruction fetched from memory is held in the **(4)**. "
              "Instructions that are used often are kept in **(5)**, which is faster to access than RAM. "
              "A clock speed of 3.2 GHz means 3.2 **(6)** clock cycles every second. "
              "A dual core processor has **(7)** cores.",
              [("(1)", ["control unit", "cu", "control unit (cu)"]), ("(2)", ["program counter", "pc", "program counter (pc)"]),
               ("(3)", ["memory address register", "mar", "memory address register (mar)"]),
               ("(4)", ["memory data register", "mdr", "memory data register (mdr)"]),
               ("(5)", ["cache"]), ("(6)", ["billion"]), ("(7)", ["two", "2"])],
              model="The control unit decodes and controls. The program counter holds the address of the next instruction, which is copied into the MAR; the instruction fetched arrives in the MDR. Cache holds frequently used instructions. Giga means billion, so 3.2 GHz is 3.2 billion cycles a second, and dual core means two cores.",
              label="4(a)"),
        write("Give **two** differences between cache and RAM.", 2, [
            ("Cache is faster to access than RAM", ["faster", "quicker", "speed"]),
            ("Cache is much smaller and more expensive per byte, and is inside or next to the CPU", ["smaller", "less capacity", "expensive", "cost", "inside the cpu", "on the cpu", "closer", "near"]),
        ], "Cache is much faster to access than RAM. It is also much smaller and more expensive for each byte, and it is built into or right next to the CPU.",
              command="Give", label="4(b)(i)"),
        write("When RAM is full, the computer uses virtual memory. State **one** reason why using virtual memory slows the computer down.", 1, [
            ("Secondary storage is much slower than RAM, and data has to be swapped between them", ["slower", "secondary storage", "swap", "moved", "transfer", "disk"]),
        ], "Virtual memory is on secondary storage, which is much slower to read and write than RAM, and data has to keep being swapped between the two.",
              command="State", label="4(b)(ii)"),
        tick("Tick (✓) one box to identify an example of utility software.",
             ["A web browser", "*Defragmentation software", "An operating system", "A word processor"],
             "Defragmentation software maintains the computer, which makes it a utility. A browser and a word processor are applications.", label="4(c)(i)"),
        write("Explain why defragmentation software should not be used on a solid state drive.", 2, [
            ("A solid state drive has no moving parts, so data is read just as quickly wherever it is stored: defragmenting gives no benefit", ["no moving parts", "no read head", "any location", "same speed", "no benefit", "does not speed", "no difference", "wherever"]),
            ("Defragmenting makes many unnecessary writes, and flash memory can only be written a limited number of times, so it shortens the drive's life", ["writes", "write", "lifespan", "wear", "limited", "life", "shorten"]),
        ], "A solid state drive has no moving read head, so data is read just as quickly wherever it is stored and putting the pieces of a file together gives no speed benefit. Defragmenting also makes a large number of writes, and flash memory can only be written a limited number of times, so it would shorten the drive's life.",
              command="Explain", label="4(c)(ii)"),

        # ---------------------------------------------------- 5 storage
        write("State what is meant by non volatile storage.", 1, [
            ("Storage that keeps its data when the power is turned off", ["power", "turned off", "switched off", "keeps", "retains", "permanent", "permanently"]),
        ], "Non volatile storage keeps its data when the power is turned off.", command="State", label="5(a)"),
        write("Describe **two** reasons why magnetic storage is appropriate for storing the studio's video files.", 4, [
            ("Magnetic storage has a high capacity", ["capacity", "terabyte", "lots of data", "a lot of"]),
            ("Which is needed because video files are very large and the studio has many of them", ["large", "many", "big files", "lots of video", "video files"]),
            ("It has a low cost per gigabyte", ["cheap", "low cost", "cost per", "inexpensive", "per gigabyte", "price"]),
            ("So a great deal of data can be stored affordably; the drives stay in the server, so they do not need to be portable or durable", ["affordabl", "budget", "server", "not moved", "stays", "portable", "fixed", "save money"]),
        ], "Magnetic hard disks have a very high capacity, which the studio needs because video files are very large and it keeps many of them. They also have a low cost per gigabyte, so the studio can store a great deal of video affordably. Their moving parts are not a problem because the drives stay inside the server and never need to be carried around.",
              command="Describe", label="5(b)(i)",
              lead="A film studio stores its video files on magnetic hard disk drives in a server."),
        write("Identify the **two** other types of secondary storage.", 2, [
            ("Optical", ["optical", "cd", "dvd", "disc"]),
            ("Solid state (flash)", ["solid", "flash", "ssd", "usb"]),
        ], "Optical storage, such as a DVD, and solid state storage, such as an SSD.", command="Identify", label="5(b)(ii)"),

        # ---------------------------------------------------- 6 files, compression and the cloud
        write("Identify **two** other items of metadata that could be stored with the video.", 2, [
            ("Its length or the date and time it was recorded", ["length", "duration", "frame rate", "date", "time"]),
            ("Its location, file type, file size or the device that recorded it", ["location", "gps", "file type", "format", "device", "camera", "phone", "size", "author", "codec", "bit rate"]),
        ], "For example, the length of the video and the date it was recorded. The location, file type and the device that recorded it are also stored.",
              command="Identify", label="6(a)",
              lead="A student records a video on a smartphone. The video file contains metadata, such as its resolution."),
        write("Give **two** reasons why the video might be compressed before it is uploaded to a website.", 2, [
            ("The smaller file takes up less storage space", ["storage", "space", "less memory"]),
            ("It uploads and streams faster, using less bandwidth or mobile data", ["faster", "quicker", "bandwidth", "upload", "stream", "data allowance", "less data", "transfer"]),
        ], "A compressed file takes up less storage space on the phone and the website's server, and it uploads and streams faster, using less bandwidth and mobile data.",
              command="Give", label="6(b)(i)"),
        write("Describe **one** advantage of using lossy compression instead of lossless compression for the video.", 2, [
            ("Lossy compression makes the file much smaller", ["smaller", "much smaller", "reduces more", "greater reduction", "more compression"]),
            ("Because it permanently removes detail that viewers are unlikely to notice, so the video uploads and plays more quickly", ["removes", "permanently", "detail", "notice", "quicker", "faster", "stream"]),
        ], "Lossy compression produces a much smaller file than lossless, because it permanently removes detail that viewers are unlikely to notice, so the video uploads and streams far more quickly.",
              command="Describe", label="6(b)(ii)"),
        write("The student stores the video using cloud storage. State what is meant by cloud storage.", 1, [
            ("Storing files on remote servers owned by another company, accessed over the internet", ["remote", "internet", "online", "someone else", "third party", "servers", "data centre"]),
        ], "Cloud storage keeps files on remote servers owned by another company, which are accessed over the internet.",
              command="State", label="6(c)(i)"),
        write("Give **one** drawback of storing the video using cloud storage.", 1, [
            ("It cannot be reached without an internet connection, or the student must trust the provider's security, or there may be a charge", ["internet connection", "internet", "offline", "security", "hack", "provider", "cost", "subscription", "pay", "privacy", "without an internet connection", "cannot be reached without", "needs an internet connection", "no internet"]),
        ], "The video cannot be reached without an internet connection.", command="Give", label="6(c)(ii)"),

        # ---------------------------------------------------- 7 ethical and environmental issues
        write("Describe a privacy issue of smart doorbells.", 2, [
            ("They record people who have not agreed to it, such as visitors, neighbours or people walking past", ["consent", "permission", "agreed", "neighbour", "passers", "walking past", "visitors", "not know"]),
            ("The recordings are stored on the company's servers, where they could be hacked, shared or sold", ["server", "cloud", "hack", "sold", "leak", "shared with", "accessed by", "data breach", "third party", "stored by the company", "stored online", "company could"]),
        ], "A smart doorbell records everyone who comes near the door, including visitors and people walking past, who have not agreed to be recorded. The recordings are stored on the company's servers, where they could be hacked, shared with others or used in ways the people recorded would not expect.",
              command="Describe", label="7(a)(i)",
              lead="Smart doorbells contain a camera and a microphone. They record video of anyone who comes to the door and send it to an app on the owner's phone."),
        write("Describe an environmental issue of smart devices in homes.", 2, [
            ("They use electricity all the time, because they are always on and connected", ["electricity", "energy", "power", "always on", "standby"]),
            ("When they break or are replaced they become electronic waste, and making them uses raw materials", ["waste", "landfill", "toxic", "recycl", "raw materials", "thrown away", "replace", "mining"]),
        ], "Smart devices are always on and connected, so they use electricity all day, every day. They are often replaced when newer models appear, adding to electronic waste that contains toxic materials, and making each one uses raw materials and energy.",
              command="Describe", label="7(a)(ii)"),
        write("A smart thermostat controls the heating in a home. Give **two** reasons why it can be considered an embedded system.", 2, [
            ("It has one dedicated function: controlling the heating", ["dedicated", "one function", "single function", "one task", "specific", "only"]),
            ("It is built into a larger system, the heating, and its program is stored in ROM so it cannot be changed by the user", ["built into", "part of", "larger", "inside", "rom", "firmware", "cannot be changed", "cannot install", "limited"]),
        ], "It does one dedicated job, controlling the heating, and it is built into a larger system, the home's heating. Its program is fixed in ROM, so the user cannot install other software on it.",
              command="Give", label="7(b)"),

        # ---------------------------------------------------- 8 extended response
        write("Discuss whether the classroom should use wired connections, wireless connections or both.\n\nIn your answer, include:\n\n- how wired and wireless connections work\n- the benefits and drawbacks of each\n- a recommendation, with a justification.", 8, [
            ("Wired: devices connect by cables, such as Ethernet, to a switch", ["cable", "ethernet", "wire", "switch", "copper", "fibre"]),
            ("Wireless: devices connect using radio waves to a wireless access point", ["radio", "access point", "wap", "wifi", "airwaves", "signal"]),
            ("Wired benefit: faster and more reliable, with less interference", ["faster", "reliable", "interference", "stable", "bandwidth"]),
            ("Wired benefit: more secure, because a cable must be physically connected", ["secure", "securely", "physical", "intercept", "harder to hack"]),
            ("Wired drawback: cables cost money to install, can be a trip hazard, and tie each device to one place", ["install", "trip", "fixed", "tied", "one place", "cannot move", "cost of cabl"]),
            ("Wireless benefit: laptops can be used anywhere in the room and moved freely, with no cables", ["anywhere", "mobility", "portable", "no cables", "flexible", "flexibility", "moved", "freely"]),
            ("Wireless drawback: slower and affected by interference, with 30 laptops sharing the bandwidth; signals can be intercepted", ["slower", "share", "30", "range", "walls", "intercept", "congest"]),
            ("A justified recommendation, such as a wired connection for the teacher's desktop and wireless for the laptops", ["recommend", "both", "should use", "best", "i would", "conclusion", "overall", "on balance", "in conclusion", "to conclude", "i recommend", "would recommend", "my recommendation", "to sum up", "in summary", "all things considered"]),
        ], "A wired connection uses a cable, such as Ethernet, from each device to a switch, while a wireless connection uses radio waves between each device and a wireless access point. Wired connections are faster and more reliable, because they are not affected by interference, and more secure, because data can only be intercepted by someone with physical access to a cable. However, cables are costly to install, can be a trip hazard and tie each device to one place. Wireless lets students use their laptops anywhere in the room and move them freely, with no cabling to install, but it is slower, it is affected by walls and other devices, all 30 laptops share the access point's bandwidth, and the signal could be intercepted, so it must be encrypted. I recommend using both: a wired connection for the teacher's desktop, which never moves and needs a fast, reliable link, and wireless for the laptops, so they can be used flexibly, with an access point placed in the classroom so the signal is strong.",
              command="Discuss", label="8",
              lead="A school is setting up a new classroom with 30 laptops for students and a desktop computer for the teacher. All of them need to connect to the school network and the internet."),

        # ---------------------------------------------------- 9 sound
        calc("Calculate an estimate of the file size of the recording in kilobytes. Show your working.",
             ["9000", "8789.0625"], 2, [
                 ("Multiplies the sample rate by the bit depth by the length",
                  ["30000 x 2 x 150", "30 000 x 2", "30000 x 2", "30000 × 2", "9000000", "9 000 000", "9,000,000", "30000 x 16", "72000000", "72 000 000", "72,000,000"])],
             model="30,000 × 2 bytes × 150 seconds = 9,000,000 bytes, and 9,000,000 ÷ 1000 = 9000 KB (8789 KB using 1024).",
             unit="KB", tol=0.05, label="9(a)",
             lead="A song is recorded with a sample rate of 30 000 Hz and a bit depth of 2 bytes. It is 150 seconds long."),
        write("The song is recorded again with a sample rate of 48 000 Hz and a bit depth of 3 bytes. Describe **two** impacts of these changes on the recording and on the file.", 4, [
            ("The recording is of higher quality: closer to the original sound", ["quality", "closer", "accurate", "better", "original"]),
            ("Because more samples are taken each second", ["more samples", "samples per second", "sample rate", "more often"]),
            ("The file size increases", ["larger", "bigger", "file size", "more storage", "increase"]),
            ("Because each sample is stored with more bits, and there are more samples", ["more bits", "bits per sample", "bit depth", "3 bytes", "24 bits"]),
        ], "The recording is closer to the original sound, because more samples are taken every second and each one can take many more amplitude values. The file is much larger, because there are more samples and each is stored with 24 bits instead of 16: the size rises from 9000 KB to 21,600 KB.",
              command="Describe", label="9(b)"),

        # ---------------------------------------------------- 10 legislation
        rows("Tick (✓) one box in each row to identify the legislation that is being broken in each scenario.",
             ["Data Protection Act 2018", "Computer Misuse Act 1990", "Copyright, Designs and Patents Act 1988"],
             [("An online shop sells its customers' email addresses to an advertising company without their permission", "Data Protection Act 2018"),
              ("A student finds a teacher's password on a sticky note and uses it to change their own marks", "Computer Misuse Act 1990"),
              ("An employee copies the company's video editing software onto a home computer without a licence", "Copyright, Designs and Patents Act 1988"),
              ("A gym keeps the bank details of former members for ten years after they have left", "Data Protection Act 2018")],
             model="Passing on personal data without permission, and keeping it for longer than necessary, break the Data Protection Act. Using someone else's password is unauthorised access under the Computer Misuse Act. Copying software without a licence breaks copyright.",
             label="10"),
    ],
)


# ===================================================================== J277/02 C

DICE = """```pseudo
score = 0
while score > 20
    roll = random(1, 5)
    score = score + roll
    print(score)
endwhile
```"""

TICKET = """```pseudo
01 age = int(input("Enter your age"))
02 if age >= 16 then
03     ticket = "Adult"
04     print("Ticket: " + ticket)
05 endif
06 if age >= 60 then
07     ticket = "Senior"
08     print("Ticket: " + ticket)
09 endif
```"""

OUTPUTS = """**Algorithm A**

```pseudo
total = 7
total = total * 3
print(total)
```

**Algorithm B**

```pseudo
word = "cat"
word = "dog"
print(word)
```

**Algorithm C**

```pseudo
p = 4
q = 6
if p > q then
    print(p + 1)
else
    print(q + 1)
endif
```

**Algorithm D**

```pseudo
n = 100
while n > 10
    n = n DIV 2
endwhile
print(n)
```"""

PAGES = '''total = 0
pages = int(input("Enter the number of pages: "))
while pages >= 1 and pages <= 300:
    total = total + pages
    pages = int(input("Enter the number of pages: "))
print("Total pages:", total)
'''

CHECK_AGE = '''def checkAge(age):
    if age >= 13:
        signup = True
    else:
        signup = False
    return signup
'''

CALORIES = '''minutes = int(input("Enter the minutes exercised: "))
perMinute = int(input("Enter the calories burned each minute: "))
calories = minutes * perMinute
file = open("calories.txt", "w")
file.write(str(calories))
file.close()
'''

USER = 'username = "RunFast22"\nworkouts = 15\n'

RATINGS = '''def compareRatings(easy, hard):
    easyCount = 0
    hardCount = 0
    for i in range(len(easy)):
        if easy[i] != "":
            easyCount = easyCount + 1
    for i in range(len(hard)):
        if hard[i] != "":
            hardCount = hardCount + 1
    print("Rated easy:", easyCount)
    print("Rated hard:", hardCount)
    if easyCount > hardCount:
        print("More easy")
    elif hardCount > easyCount:
        print("More hard")
    else:
        print("Equal")
'''

# Test arrays for compareRatings: 50 elements each, with gaps among the names.
E3 = '["Ann", "", "Bo", "Cy"] + [""] * 46'
H1 = '["Di"] + [""] * 49'
H3 = '["Jo", "Kim", "", "Lee"] + [""] * 46'
H5 = '["Ed", "Flo", "", "Gus", "Hal", "Ivy"] + [""] * 44'


def _rated(easy, hard):
    return 'printed("compareRatings", %s, %s)' % (easy, hard)


WORKOUTS = db(
    ("TblWorkout", ["UserID TEXT", "Activity TEXT", "Minutes INTEGER", "Completed BOOLEAN"],
     [("RF22", "Running", 35, True), ("JM07", "Cycling", 50, False), ("AK19", "Swimming", 20, True),
      ("RF22", "Yoga", 45, False), ("TS30", "Running", 15, False)]),
)

J277_02_C = Paper(
    slug="j277-paper-2-c",
    title="GCSE Computer Science Paper 2 C: Computational Thinking, Algorithms and Programming",
    course="GCSE Computer Science", board="OCR", code="J277/02",
    minutes=90, marks=80, accent=ACC, spec="J277", full=True,
    blurb="A full length J277/02 paper: outputs and identifiers, refining an algorithm, IDEs, binary search and insertion sort, a trace table with a logic error, abstraction, a truth table and a validation loop in Section A, then a fitness app to program, test and query in Section B.",
    calculator="No calculator is permitted.",
    instructions=["Write the programs in Python, so they can be run and marked here.",
                  "Section A is worth 50 marks and Section B is worth 30 marks."],
    questions=[
        # ---------------------------------------------------- Section A
        table("Complete the table to show the output from each algorithm.", ["Algorithm", "Output"],
              [["A", "=21"], ["B", "=dog"], ["C", "=7"], ["D", "=6"]],
              figure=OUTPUTS,
              model="A: 7 × 3 = 21. B: the second assignment replaces cat, so dog is printed. C: 4 > 6 is false, so q + 1 = 7 is printed. D: n is halved to 50, 25, 12 and then 6, which is not more than 10, so 6 is printed.",
              label="1(a)", section="Section A", section_note="Answer all the questions in this section."),
        rows("Tick (✓) one box in each row to identify whether each identifier is valid or not valid for a variable in a high level language.",
             ["Valid", "Not valid"],
             [("total_score", "Valid"), ("2ndPlace", "Not valid"), ("first name", "Not valid"), ("highScore3", "Valid")],
             marks=2, model="An identifier cannot start with a digit or contain a space. Letters, underscores and digits after the first character are allowed.",
             label="1(b)"),
        write("The algorithm contains **two** errors. Identify each error and describe how the algorithm can be refined to remove it.", 4, [
            ("Error 1: the condition score > 20 is false at the start, so the loop never runs", ["never run", "never start", "score > 20", "> 20", "condition", "false"]),
            ("Refinement: change the condition to while score < 20", ["< 20", "score < 20", "less than 20", "<20"]),
            ("Error 2: random(1, 5) can never give a 6", ["random 1 5", "never 6", "cannot give 6", "not include 6", "only up to 5", "1 to 5"]),
            ("Refinement: change it to random(1, 6)", ["random 1 6", "1 to 6", "1 and 6", "random(1, 6)", "random (1, 6)"]),
        ], "The condition score > 20 is false when score is 0, so the loop body never runs: it should be while score < 20. random(1, 5) can never give a 6: it should be random(1, 6).",
              command="Identify", label="2(a)", figure=DICE,
              lead="A dice game is being developed. Each turn, the algorithm should roll a dice by generating a random number from 1 to 6 inclusive, add it to the player's score and output the score. Turns repeat until the score is 20 or more."),
        write("Describe what is meant by a low level language.", 2, [
            ("A language close to the instructions the processor carries out: machine code or assembly language", ["machine code", "assembly", "binary", "close to", "processor"]),
            ("It is specific to one type of processor and harder for people to read and write", ["specific", "one type of processor", "architecture", "harder", "difficult", "not portable", "hardware"]),
        ], "A low level language, machine code or assembly language, is close to the instructions the processor itself carries out. Each instruction does very little, the code only works on one type of processor, and it is much harder for people to read and write.",
              command="Describe", label="2(b)(i)",
              lead="The game is written in a high level language using an Integrated Development Environment (IDE)."),
        write("Explain how breakpoints help the programmer when testing the game.", 2, [
            ("A breakpoint pauses the program at a chosen line", ["pause", "stop", "halt", "chosen line", "particular line", "specific line"]),
            ("So the programmer can check the values of the variables at that point, and step through, to find logic errors", ["values", "variables", "step", "logic error", "inspect", "check"]),
        ], "A breakpoint pauses the running program at a chosen line, so the programmer can check the values of the variables at that point and step through the code line by line to find where a logic error happens.",
              command="Explain", label="2(b)(ii)"),
        write("Explain how the editor in the IDE helps the programmer to write the code.", 2, [
            ("It has features such as syntax highlighting, automatic indentation, line numbers or auto completion", ["highlight", "colour", "indent", "line number", "auto", "complet", "suggest", "bracket"]),
            ("These make the code easier to read and write, so mistakes are spotted and fixed sooner", ["easier", "read", "spot", "fewer", "mistake", "error", "quicker", "faster"]),
        ], "The editor colours keywords, indents automatically, numbers the lines and suggests names as the programmer types. This makes the code easier to read and write, so mistakes are spotted sooner and fewer are made.",
              command="Explain", label="2(b)(iii)"),
        write("Describe the steps a binary search would take to find one title in the array.", 4, [
            ("Look at the middle item of the array", ["middle", "midpoint", "centre", "center", "median"]),
            ("If it is the title being searched for, stop: it has been found", ["found", "stop", "equal", "matches"]),
            ("If the title comes before the middle item alphabetically, discard the middle item and the upper half; otherwise discard the lower half", ["discard", "lower half", "upper half", "left half", "right half", "half", "ignore", "remove"]),
            ("Repeat with the half that is left until the title is found or there are no items left", ["repeat", "until", "no items", "not found", "again", "remaining"]),
        ], "Look at the middle title. If it is the one wanted, the search stops. If the wanted title comes before it alphabetically, the middle title and every title after it are discarded; if it comes after, the middle and every title before it are discarded. The search repeats on the half that is left until the title is found or no titles remain.",
              command="Describe", label="3(a)(i)",
              lead="A library stores the titles of its 50 000 books in an array, in alphabetical order."),
        write("New books are added to a separate list of 12 titles that is not sorted. A programmer chooses a linear search to find a title in this list. State whether you agree or disagree with this choice, and justify your answer.", 1, [
            ("Agree: a binary search only works on a sorted list, and this list is short and not sorted", ["not sorted", "unsorted", "isn't sorted", "not in order", "small", "short", "only 12"]),
        ], "Agree. A binary search only works on a sorted list, and this list is not sorted; with only 12 titles a linear search is quick anyway.",
              command="Justify", label="3(a)(ii)"),
        write("Describe the steps an insertion sort would take to sort these codes into ascending alphabetical order.\n\nMKT, BRA, ZOL, DEF", 4, [
            ("Start with the second item, BRA, treating the first item as a sorted list", ["second", "bra", "sorted list", "sorted part", "start"]),
            ("Compare it with the items before it and insert it in the right place: BRA goes before MKT", ["bra before mkt", "insert", "bra mkt", "move", "shift", "swap"]),
            ("ZOL is compared with MKT and stays where it is", ["zol stays", "zol does not move", "zol is not moved", "zol remains", "zol is already", "zol in place"]),
            ("DEF is inserted between BRA and MKT, giving BRA, DEF, MKT, ZOL", ["bra def mkt zol", "def between", "def after bra", "def before mkt", "def is inserted"]),
        ], "The first item, MKT, is a sorted list of one. BRA is compared with MKT and inserted before it: BRA, MKT, ZOL, DEF. ZOL is compared with MKT and stays where it is. DEF is compared with ZOL and MKT, which both move up one place, then with BRA, and is inserted after BRA: BRA, DEF, MKT, ZOL.",
              command="Describe", label="3(b)(i)"),
        ans("Give the name of the sorting algorithm that splits a list into single items and then merges them back together in order.",
            ["merge sort", "merge", "mergesort"], model="Merge sort.", width=14, label="3(b)(ii)"),
        table("Complete the trace table for the algorithm when 30 is input. Only the lines that change a variable or produce output are shown.",
              ["Line", "age", "ticket", "Output"],
              [["01", "=30", "", ""], ["03", "", "=Adult", ""], ["04", "", "", "=Ticket: Adult"]],
              figure=TICKET,
              model="Line 01 stores 30 in age. 30 >= 16 is true, so line 03 sets ticket to Adult and line 04 outputs Ticket: Adult. 30 >= 60 is false, so lines 07 and 08 are skipped.",
              label="4(a)",
              lead="A leisure centre sells adult tickets to people aged 16 or over, and senior tickets to people aged 60 or over. This algorithm should output the type of ticket for one person."),
        write("The algorithm contains a logic error when an age of 60 or over is input. Describe the logic error.", 2, [
            ("Both if conditions are true for an age of 60 or over, so both blocks run", ["both", "also true", "both true", "both conditions", "two if"]),
            ("So it outputs Ticket: Adult and then Ticket: Senior, instead of only Senior", ["adult and senior", "adult then senior", "two tickets", "both messages", "twice", "two outputs", "outputs adult"]),
        ], "For an age of 60 or over, age >= 16 and age >= 60 are both true, so both blocks run: the algorithm outputs Ticket: Adult and then Ticket: Senior, when it should only output Ticket: Senior.",
              command="Describe", label="4(b)(i)"),
        write("State **one** way the logic error can be corrected.", 1, [
            ("Use elseif so only one branch runs, or change line 02 to age >= 16 AND age < 60", ["elseif", "else if", "elif", "< 60", "less than 60", "nested", "else"]),
        ], "Check for 60 or over first and use elseif for the adult ticket, so only one branch can run. Alternatively, change line 02 to if age >= 16 AND age < 60 then.",
              command="State", label="4(b)(ii)"),
        boxes("Complete the statements by writing the missing terms.",
              [("A programming construct that has been used in the algorithm", ["selection", "sequence", "if", "if statement", "if statements"]),
               ("A programming construct that has not been used in the algorithm", ["iteration", "loop", "loops", "repetition", "while loop", "for loop", "count controlled iteration", "condition controlled iteration"]),
               ("A method of improving maintainability that has been used in the algorithm", ["indentation", "indenting", "meaningful variable names", "meaningful identifiers", "sensible variable names", "descriptive variable names", "meaningful names", "white space"]),
               ("A method of improving maintainability that has not been used in the algorithm", ["comments", "commenting", "subroutines", "functions", "procedures", "constants", "subprograms"])],
              model="Selection (if statements) is used, but there is no iteration. The code is indented and its variables have meaningful names, but it has no comments.",
              label="4(c)"),
        write("Give **two** examples of how abstraction can be used in the design of the program.", 2, [
            ("Only store the details that are needed, such as name, date and time, ignoring others such as a patient's hobbies", ["only store", "only the details", "ignore", "remove", "unnecessary", "not needed", "irrelevant", "only need"]),
            ("Represent the diary as a simple list of time slots, or show patients a simple menu that hides how the data is stored", ["time slots", "slots", "menu", "hide", "simplify", "simplified", "simpler", "symbols", "icons"]),
        ], "Only the details needed to book an appointment are stored, the patient's name, the date and the time, and everything else about the patient is ignored. The dentist's diary can be represented simply as a list of time slots that are free or booked.",
              command="Give", label="5(a)",
              lead="A dentist wants a program that lets patients book an appointment, cancel an appointment or view their next appointment."),
        write("A structure diagram for the program has Dentist booking system at the top. Give the **three** modules that should appear on the level below it.", 2, [
            ("Book an appointment and cancel an appointment", ["book cancel"]),
            ("View the next appointment", ["view", "see", "display", "show"]),
        ], "The level below Dentist booking system holds three modules: Book appointment, Cancel appointment and View next appointment. Each could be broken down further, for example Book appointment into Find a free slot and Save the booking.",
              command="Give", label="5(b)"),
        table("Complete the truth table for S.", ["T", "M", "B", "S"],
              [["0", "0", "0", "=0"], ["0", "0", "1", "=1"], ["0", "1", "0", "=0"], ["0", "1", "1", "=1"],
               ["1", "0", "0", "=0"], ["1", "0", "1", "=1"], ["1", "1", "0", "=1"], ["1", "1", "1", "=1"]],
              groups=[("Rows 1 to 3", [0, 1, 2]), ("Rows 4 to 6", [3, 4, 5]), ("Rows 7 and 8", [6, 7])], numeric=True,
              model="S = (T AND M) OR B. S is 1 whenever B is 1, and also when T and M are both 1, which adds the row 1, 1, 0.",
              label="6(a)",
              lead="A garden sprinkler (S) turns on when the timer (T) is on and the soil sensor (M) detects dry soil, or when the manual button (B) is pressed. Each input is 1 when it is on, dry or pressed."),
        ans("Give the name of the logic gate that produces this truth table.", ["AND", "AND gate"],
            model="The output is 1 only when both inputs are 1, so it is an AND gate.", width=10, label="6(b)",
            figure="| Input A | Input B | Output |\n|---|---|---|\n| 0 | 0 | 0 |\n| 0 | 1 | 0 |\n| 1 | 0 | 0 |\n| 1 | 1 | 1 |"),
        prog("A school records how many pages each student reads in a week. A valid number of pages is from 1 to 300 inclusive.\n\nWrite a program that:\n\n- takes a number of pages as input\n- adds the number to a total if it is valid\n- repeats until a number that is not valid is entered\n- outputs the total of the valid numbers entered.",
             "# Write your program here\n",
             PAGES,
             [("Takes a number as input and adds a valid number to the total", 'nums(run(["50", "0"]))[-1:] == [50]'),
              ("Repeats, adding every valid number", 'nums(run(["50", "120", "30", "0"]))[-1:] == [200]'),
              ("Stops at the first number that is not valid, without adding it", 'nums(run(["40", "301", "60", "0"]))[-1:] == [40]'),
              ("1 and 300 are both valid", 'nums(run(["1", "300", "0"]))[-1:] == [301]'),
              ("0 and 301 are not valid", 'nums(run(["0"]))[-1:] == [0] and nums(run(["301"]))[-1:] == [0]'),
              ("Outputs the total once, after the loop has finished", 'len(lines(run(["5", "6", "7", "0"]))) == 1 and nums(run(["5", "6", "7", "0"]))[-1:] == [18]')],
             model="Read the first number before the loop and the next one at the end of each pass, so a number that is not valid ends the loop without being added. 1 and 300 are both valid, so the condition is pages >= 1 and pages <= 300.",
             wrong=[PAGES.replace("pages >= 1 and pages <= 300", "pages > 1 and pages < 300"),
                    'total = 0\nvalid = True\nwhile valid:\n    pages = int(input("Enter the number of pages: "))\n    total = total + pages\n    if pages < 1 or pages > 300:\n        valid = False\nprint("Total pages:", total)\n'],
             label="6(c)", filename="pages.py"),

        # ---------------------------------------------------- Section B
        prog("The function checkAge takes the age of a user as a parameter. It returns True if the user is 13 or over, and False otherwise.\n\nComplete the function checkAge.",
             "def checkAge(age):\n    # return True if the user is 13 or over, otherwise False\n    pass\n",
             CHECK_AGE,
             [("Returns True for 13, the youngest age allowed", "call('checkAge', 13) is True"),
              ("Returns False for ages under 13, such as 12 and 5", "call('checkAge', 12) is False and call('checkAge', 5) is False"),
              ("Returns True for older users, such as 40", "call('checkAge', 40) is True")],
             model="13 itself is allowed, so the condition is age >= 13. The function must return the Boolean value, not print it.",
             wrong=["def checkAge(age):\n    if age > 13:\n        return True\n    else:\n        return False\n",
                    "def checkAge(age):\n    if age >= 13:\n        print(True)\n    else:\n        print(False)\n"],
             label="7(a)(i)", filename="checkage.py", section="Section B",
             section_note="TrackFit is a fitness app. Users record their workouts, follow friends and earn badges. Users must be at least 13 years old to sign up. Answer all the questions in this section. Write your programs in Python."),
        ans("Give the most appropriate data type for age.", ["integer", "int"],
            model="An age is a whole number, so integer.", width=12, label="7(a)(ii)"),
        ans("Give the most appropriate data type for the value returned by checkAge.", ["boolean", "bool"],
            model="It can only be True or False, so Boolean.", width=12, label="7(a)(iii)"),
        rows("Tick (✓) one box in each row to identify the type of each test value for checkAge.",
             ["Normal", "Boundary", "Invalid", "Erroneous"],
             [("25", "Normal"), ("13", "Boundary"), ("9", "Invalid"), ("thirteen", "Erroneous")],
             model="25 is a typical accepted age, 13 is at the edge of what is accepted, 9 is the right type but should be rejected, and thirteen is the wrong type of data altogether.",
             label="7(a)(iv)"),
        prog("When a workout ends, the app writes the number of calories burned to the text file calories.txt.\n\nWrite a program that:\n\n- asks the user to enter the number of minutes exercised and the number of calories burned each minute, and takes both as input\n- calculates the calories burned by multiplying the two numbers\n- writes the calories burned to the text file calories.txt",
             "# Write your program here\n",
             CALORIES,
             [("Writes to the text file calories.txt", 'read("calories.txt", ["30", "8"]) is not None'),
              ("Calculates the calories: 30 minutes at 8 a minute is 240", 'nums(read("calories.txt", ["30", "8"])) == [240]'),
              ("Works for other values: 45 minutes at 10 a minute is 450", 'nums(read("calories.txt", ["45", "10"])) == [450]'),
              ("Converts the inputs to numbers before multiplying", 'uses(r"\\bint\\s*\\(", r"\\bfloat\\s*\\(")')],
             model="Cast both inputs with int() before multiplying, then open the file for writing and write the result as a string.",
             wrong=['minutes = int(input())\nperMinute = int(input())\nfile = open("calories.txt", "w")\nfile.write(str(minutes + perMinute))\nfile.close()\n',
                    'minutes = input()\nperMinute = input()\nprint(minutes * perMinute)\n'],
             label="7(b)", filename="calories.py"),
        sql("Data about workouts is stored in the table TblWorkout. The Completed field shows whether the user finished the workout.\n\nWrite an SQL statement to show the fields UserID and Activity for all workouts that have not been completed.",
            WORKOUTS, "SELECT UserID, Activity\nFROM TblWorkout\nWHERE Completed = False",
            [("SELECT UserID, Activity", "sorted(fields()) == ['activity', 'userid']"),
             ("FROM TblWorkout", "tables() == ['tblworkout']"),
             ("WHERE Completed = False", "same_where('TblWorkout', 'Completed = 0')"),
             ("Returns the three workouts that were not completed", "same_rows('SELECT UserID, Activity FROM TblWorkout WHERE Completed = 0')")],
            model="False is written without quotation marks, because it is a Boolean value, not text.",
            wrong=["SELECT UserID, Activity FROM TblWorkout WHERE Completed = True", "SELECT * FROM TblWorkout WHERE Completed = False"],
            label="7(c)"),
        prog("The app stores data about the current user in two variables: username, a string such as RunFast22, and workouts, an integer such as 15.\n\nWrite code that:\n\n- casts workouts as a string\n- joins it with username to make a string in the format: [username] has completed [workouts] workouts, for example RunFast22 has completed 15 workouts\n- assigns the joined string to the variable message",
             USER + "# write your code below\n",
             USER + 'message = username + " has completed " + str(workouts) + " workouts"\n',
             [("Casts workouts as a string with str()", 'uses(r"\\bstr\\s*\\(\\s*workouts\\s*\\)")'),
              ("message holds RunFast22 has completed 15 workouts, with the spaces in the right places", 'ns().get("message") == "RunFast22 has completed 15 workouts"'),
              ("Builds message from the two variables rather than typing in their values", 'not uses(r"RunFast22\\s+has", r"\\b15\\s+workouts")')],
             model='message = username + " has completed " + str(workouts) + " workouts". The spaces go inside the quotation marks.',
             wrong=[USER + 'message = username + "has completed" + str(workouts) + "workouts"\n',
                    USER + 'message = "RunFast22 has completed 15 workouts"\n'],
             label="7(d)", filename="message.py"),
        write("Give **three** inputs that could be used when a user logs in to the app, to check the identity of the user.", 3, [
            ("A username or email address", ["username", "user name", "email", "user id"]),
            ("A password or PIN", ["password", "pin", "passcode"]),
            ("A second check, such as a code sent to the user's phone, or a fingerprint or face scan", ["code", "fingerprint", "face", "biometric", "two factor", "2fa", "one time", "security question"]),
        ], "A username, a password, and a second factor such as a one time code sent to the user's phone or a fingerprint scan.",
              command="Give", label="7(e)(i)"),
        write("Give **one** example of input validation that could be used in the app.", 1, [
            ("A named check with an example, such as a range check that age is between 13 and 120, a presence check on the username or a length check on the password", ["range", "presence", "length", "format", "type check", "lookup", "between", "not empty", "blank", "at least"]),
        ], "A length check that the password has at least 8 characters.", command="Give", label="7(e)(ii)"),
        prog("After a workout, users rate it as easy or hard. The usernames of the users who rated a workout easy are stored in the array easy, and those who rated it hard are stored in the array hard. Both arrays have 50 elements, and every element that is not used holds an empty string.\n\nComplete the function compareRatings(easy, hard) so that it:\n\n- uses iteration to count how many users rated the workout easy and how many rated it hard\n- outputs both counts with suitable messages, the easy count first\n- outputs More easy, More hard or Equal to show which rating more users gave.",
             "def compareRatings(easy, hard):\n    pass\n",
             RATINGS,
             [("Counts the users who rated it easy, skipping the empty elements", 'nums(%s)[:1] == [3]' % _rated(E3, H1)),
              ("Counts the users who rated it hard", 'nums(%s)[1:2] == [5]' % _rated(E3, H5)),
              ("Uses iteration to count", 'count("For") + count("While") + count("comprehension") >= 1'),
              ("Outputs More easy when more users rated it easy", 'has(lines(%s)[-1], "more easy")' % _rated(E3, H1)),
              ("Outputs More hard when more users rated it hard", 'has(lines(%s)[-1], "more hard")' % _rated(E3, H5)),
              ("Outputs Equal when the counts are the same, including when nobody has rated it",
               'has(lines(%s)[-1], "equal") and has(lines(%s)[-1], "equal")' % (_rated(E3, H3), _rated('[""] * 50', '[""] * 50')))],
             model="Loop through each array, adding 1 to a counter for every element that is not an empty string. Output both counts, then compare them with if, elif and else.",
             wrong=[RATINGS.replace('if easy[i] != "":\n            easyCount', 'if True:\n            easyCount'),
                    RATINGS.replace("if easyCount > hardCount:", "if easyCount >= hardCount:")],
             label="7(f)", filename="ratings.py"),
    ],
)

PAPERS = [J277_01_C, J277_01_D, J277_02_C]
