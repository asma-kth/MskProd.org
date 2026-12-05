"""Level Up Your Answer challenges: OCR GCSE Computer Science J277, one for each
of the 25 topics, in the order of the specification."""
from content.level_up import C, K, M, B

CHALLENGES = [

C("ks4/ocr/secondary-storage",
  mission="The laptop trolley",
  scenario="Hillside Academy keeps 30 laptops on a trolley. Pupils carry them between classrooms every lesson, and a few "
           "get knocked or dropped each week. The IT technician is replacing the laptops' storage and must choose "
           "between solid state drives and magnetic hard disk drives.",
  question="Recommend which type of secondary storage the technician should choose for these laptops. Justify your "
           "recommendation.",
  command="Recommend",
  criteria=[
      K("point", "Identifies a relevant feature of the storage, such as an SSD having no moving parts",
        ["no moving parts", "not have moving parts", "without moving parts", "nothing moves", "no mechanical parts",
         "flash memory", "no spinning", "not spin", "faster", "quicker", "speed", "uses less power", "less power",
         "cheaper", "cost less", "costs less", "higher capacity", "more capacity", "hold more", "more storage"],
        good="You identified a relevant feature.",
        next="Name one feature of either type of drive that matters for these laptops."),
      K("apply", "Explains why that feature matters when pupils carry the laptops between classrooms",
        ["damage", "break", "broken", "durable", "durability", "robust", "survive", "resist", "fail", "lose data",
         "data loss", "shock", "safer", "protect", "harm"],
        good="You explained why the feature matters for laptops that are carried around.",
        next="Explain why this matters when pupils carry laptops between classrooms.",
        dev="You mentioned the scenario. Now say what happens to each type of drive when a laptop is knocked or "
            "dropped."),
      K("judge", "Gives a clear recommendation, with a reason, that also weighs the alternative or a drawback such as "
                 "cost",
        ["ssd", "solid state", "hard drive", "hard disk", "hdd", "magnetic"],
        good="You made a clear, justified recommendation.",
        next="Finish with a clear recommendation: which type should the technician buy, and why?",
        dev="You made a choice. Now weigh it: what is its drawback, such as cost, and why is it still the right choice?",
        look2=["cost", "price", "expensive", "cheaper", "per gigabyte", "capacity", "drawback", "disadvantage"]),
  ],
  scene=["pupil", "student", "carry", "classroom", "trolley", "drop", "dropped", "knock", "bump", "jolt",
         "rooms"],
  ideas=["An SSD has no moving parts because it stores data in flash memory.",
         "With no moving parts, an SSD is more durable and far less likely to be damaged when a laptop is knocked or "
         "dropped.",
         "A hard drive has spinning platters and a moving read write head, which a jolt can damage.",
         "SSDs read and write faster, so the laptops start up and open files quickly.",
         "SSDs use less power, so the batteries last longer between charges.",
         "Hard drives are cheaper per gigabyte, but these laptops do not need a huge capacity."],
  alternatives=["Recommending hard drives can earn credit if it is justified by cost or capacity, as long as it deals "
                "with the risk of damage when the laptops are carried.",
                "Battery life is a valid reason: an SSD uses less power than a hard drive."],
  misconceptions=[
      M("An SSD has a spinning disk or other moving parts",
        [["ssd", "solid state"], ["spin", "spinning", "platter", "moving part", "read write head", "motor"]],
        "Check this sentence: does an SSD have any moving parts at all? What does it store data in instead?",
        unless=["no", "not", "without", "never", "nothing", "unlike", "whereas", "hard drive", "hdd", "hard disk",
                "magnetic"],
        example="An SSD has a disk that spins very fast, so it can find files quickly."),
      M("An SSD can never fail or break",
        [["ssd", "solid state", "flash"], ["never fail", "never break", "last forever", "can not fail", "can not break",
                                         "never wear", "indestructible", "unbreakable", "never lose", "never get damaged",
                                         "impossible to break"]],
        "Is that always true? Flash memory can only be written a limited number of times, and any drive can fail. "
        "How could you say it more accurately?",
        unless=["not true", "myth"],
        example="An SSD will never break even if a pupil drops the laptop."),
      M("RAM is a type of secondary storage",
        [["ram"], ["secondary", "permanent", "non volatile", "keeps the data when", "save their work"]],
        "Check this: is RAM primary or secondary storage, and what happens to its data when a laptop is switched off?",
        unless=["not", "unlike", "whereas", "primary", "volatile"],
        example="The laptops could save pupils' work on RAM because it is secondary storage."),
  ],
  hints=["Think about what happens to the laptops every lesson. Which characteristic matters most here: capacity, "
         "speed, durability or cost?",
         "Name a feature, then use because or so to say what it means for a laptop that gets knocked.",
         "A strong recommendation admits the drawback of its choice, then explains why it is still right."],
  starters=["I recommend ... because ...", "This matters because pupils ...", "The drawback is ..., but ..."],
  model="I recommend solid state drives. An SSD has no moving parts because it stores data in flash memory. This "
        "matters because pupils carry the laptops between classrooms and sometimes knock or drop them, so an SSD is far "
        "less likely to be damaged than a hard drive, whose spinning platters and moving read write head can be broken "
        "by a jolt. SSDs also read and write data faster, so the laptops start up and open files more quickly at the "
        "start of a lesson. The drawback is that SSDs cost more per gigabyte than hard drives, but the laptops only need "
        "enough space for the operating system and pupils' work, so a smaller SSD is affordable. Overall, the SSD is "
        "the better choice because durability matters most for laptops that are moved every lesson.",
  features=["It names a feature, then explains what that feature leads to.",
            "It links each point to pupils carrying the laptops between classrooms.",
            "It admits a drawback before giving its final recommendation."],
  followup="The school also wants to back up every pupil's work each night and keep copies for a year. Would you "
           "recommend SSDs, hard drives or magnetic tape for the backup, and why might your answer be different from "
           "the laptops?",
  weak="An SSD has no moving parts.",
  scaffold="Finish this sentence, then add it to your answer: Pupils carry the laptops between classrooms, so an SSD is "
           "better because ...",
),

]
