"""ep039 — What If You Woke Up in Your Dad's Body? (channel watchdog 2026-12-24 12 Bishkek, cloud/queue/doodle was empty)
Body 'What If' (cloud/AVOID.md: no 'see a number above people' power until 12-28). Writes cloud/queue/doodle/ep039.json.
"""
import json, os, random

random.seed(39)
NARR = "am_michael"
FLOOR = {"navy": "dark", "tan": "brown", "green": "green", "orange": "brown", "purple": "navy", "sky": "teal",
         "yellow": "tan", "pink": "brown", "teal": "navy"}


def g(who, pose="stand", face="neutral", x=960, y=900, s=1.0, look=1, at=0, anim=None):
    d = {"guy": dict(who, pose=pose, face=face, look=look), "x": x, "y": y, "s": s, "at": at}
    if anim:
        d["anim"] = anim
    return d




def t(text, x=960, y=250, size=100, color="yellow", at=0.3, anim=None):
    d = {"text": text, "x": x, "y": y, "size": size, "color": color, "outline": "white", "at": at}
    if anim:
        d["anim"] = anim
    return d


def p(prop, x, y, s=1.0, at=0, text=None, color=None):
    d = {"prop": prop, "x": x, "y": y, "s": s, "at": at}
    if text:
        d["text"] = text
    if color:
        d["color"] = color
    return d


SC = []
CH = [""]


def chap(name):
    CH[0] = name


def S(say, bg, items, who=None):
    cx, cy = random.choice([(960, 540), (930, 540), (990, 540), (960, 560)])
    z0, z1 = random.choice([(1.0, 1.08), (1.08, 1.0), (1.12, 1.0), (1.0, 1.06)])
    sc = {"say": say, "items": [{"box": [0, 905, 1920, 175], "color": FLOOR.get(bg, "brown")}] + items, "bg": bg,
          "whoosh": len(SC) == 0 or bool(SC and SC[-1]["chapter"] != CH[0]),
          "cam": {"from": [cx, cy, z0], "to": [cx + random.choice([-30, 0, 30]), cy - 10, z1]}, "chapter": CH[0]}
    if who:
        sc["voice"] = VO[who]
    SC.append(sc)

LEO = {"extras": ["cap"], "shirt": "blue"}            # Leo's body
DAD = {"extras": ["glasses", "hardhat"], "shirt": "orange"}   # Dad's body (warehouse)
DADH = {"extras": ["glasses"], "shirt": "grey"}       # Dad's body at home
MOM = {"extras": ["hair"], "shirt": "teal"}
JAY = {"extras": ["bun"], "shirt": "green"}
GRANT = {"extras": ["tie"], "shirt": "navy"}
ROSA = {"extras": ["hardhat", "hair"], "shirt": "purple"}
VO = {"dad": "am_adam", "mom": "af_bella", "grant": "bm_george", "rosa": "af_nicole", "jay": "am_puck"}

# ---------------------------------------------------------------- Part 1
chap("The Wrong Mirror")
S("Frank! Your alarm has been going off for twenty minutes! You're going to be late for the warehouse!", "tan",
  [g(MOM, "hips", "angry", 1250, look=-1), p("phone", 650, 820, 0.7), g(DADH, "panic", "shock", 700, anim="bob")], "mom")
S("That was my mom. Except she wasn't yelling at my dad. She was yelling at me.", "tan",
  [g(MOM, "point", "angry", 1300, look=-1), g(DADH, "shrug", "confused", 700), t("ME?", 700, 280, 110)])
S("I looked down. Hairy arms. A wedding ring. A back that cracked like a bag of chips when I sat up.", "navy",
  [g(DADH, "hold", "shock", 960), t("CRACK", 1300, 300, 110, "red", anim="pulse")])
S("I ran to the bathroom mirror. A tired man with glasses and a bald spot stared back at me.", "sky",
  [g(DADH, "panic", "scream", 800, anim="shake"), g(DADH, "panic", "scream", 1200, look=-1), t("MIRROR", 1200, 250, 90)])
S("It was my dad. Forty-four years old. And I was inside him.", "sky",
  [g(DADH, "facepalm", "shock", 960), t("DAD, 44", 960, 250, 130, "yellow", anim="pulse")])
S("I'm Leo. Fifteen. Striker on the school soccer team. And until last night, I was sure my dad didn't care about anything I did.", "green",
  [g(LEO, "fist", "smug", 800), p("football", 1250, 860, 0.8), t("LEO, 15", 800, 250, 100)])
S("Last night was the semi-final. I scored twice. I looked up at the stands, like I always do. His seat was empty. Again.", "green",
  [p("scoreboard", 1300, 600, 1.0), g(LEO, "stand", "sad", 700), t("EMPTY SEAT", 1300, 250, 90, "red")])
S("He came home at eleven, smelling like cardboard and engine oil, and asked, how was the game?", "navy",
  [g(DADH, "hold", "tired", 1200, look=-1), p("coffee", 1330, 700, 0.6), g(LEO, "hips", "angry", 700)])
S("How was the game? You'd know if you ever came to one.", "navy",
  [g(LEO, "point", "angry", 800), g(DADH, "stand", "sad", 1250, look=-1)])
S("You think my life is easy, Leo? I wish for one day you knew what my life is like.", "navy",
  [g(DADH, "point", "angry", 1150, look=-1), g(LEO, "hips", "angry", 700)], "dad")
S("Yeah? I wish YOU knew what MY life is like.", "navy",
  [g(LEO, "point", "angry", 800, anim="shake"), t("I WISH...", 960, 250, 120, "yellow")])
S("Right then, the lights flickered. The whole house hummed. Then everything went black.", "purple",
  [g(LEO, "panic", "shock", 700, anim="shake"), g(DADH, "panic", "shock", 1250, look=-1, anim="shake"), t("BZZZT", 960, 250, 130, "purple")])
S("I thought it was a power cut. I went to bed angry. And I woke up as him.", "purple",
  [g(DADH, "shrug", "worried", 960), t("SWAPPED", 960, 250, 140, "red", anim="pulse")])

# ---------------------------------------------------------------- Part 2
chap("Two Of Us, Both Wrong")
S("I burst into my own bedroom. And there I was. Me. Fifteen, blue cap, sitting on my bed, staring at my own hands.", "sky",
  [g(DADH, "panic", "shock", 1300, look=-1), g(LEO, "hold", "shock", 700)])
S("Leo? Is that you in there? Why is my voice so squeaky?", "sky",
  [g(LEO, "panic", "scream", 700, anim="bob"), g(DADH, "facepalm", "tired", 1300, look=-1)], "dad")
S("My dad, in my body, was having the exact same morning I was. Except he had more hair.", "sky",
  [g(LEO, "think", "confused", 700), g(DADH, "shrug", "smug", 1300, look=-1), t("MORE HAIR", 700, 300, 80)])
S("We tried everything. We bumped our heads together. We said sorry. We switched off the lights and on again. Nothing.", "tan",
  [g(LEO, "fist", "angry", 750), g(DADH, "fist", "angry", 1200, look=-1), t("NOTHING", 960, 250, 120, "red")])
S("Then Mom shouted up the stairs. Leo! Bus in five minutes! Math test today!", "tan",
  [g(MOM, "hips", "angry", 960, anim="bob"), p("stopwatch", 1350, 500, 0.9), t("5 MIN", 1350, 260, 100, "red")], "mom")
S("Dad looked at me. I looked at him. We both knew there was only one way to survive today.", "tan",
  [g(LEO, "stand", "worried", 750), g(DADH, "stand", "worried", 1200, look=-1), t("DEAL?", 960, 250, 120)])
S("Okay. You go to school and be me. I go to the warehouse and be you. Don't get me fired.", "tan",
  [g(LEO, "point", "neutral", 750), g(DADH, "shrug", "worried", 1200, look=-1)], "dad")
S("And don't get me a girlfriend, I said. He didn't laugh. Neither did I.", "tan",
  [g(DADH, "point", "smug", 1200, look=-1), g(LEO, "facepalm", "tired", 750)])
S("He wrote three rules on a sticky note. Clock in by six. Never argue with Mr. Grant. Rosa knows everything.", "orange",
  [p("clipboard", 960, 700, 1.1, text="RULES"), g(DADH, "hold", "confused", 1400, look=-1), t("3 RULES", 960, 250, 100)])
S("I wrote mine. Sit at the back in math. Don't talk to Coach Ray. And never, ever hug me in front of Jay.", "orange",
  [p("clipboard", 960, 700, 1.1, text="LEO"), g(LEO, "hold", "smug", 600), t("NO HUGS", 960, 250, 100, "red")])

# ---------------------------------------------------------------- Part 3
chap("Six A.M.")
S("My dad's truck smelled like coffee and old receipts. The seat had a dent exactly the shape of him.", "navy",
  [p("truck", 960, 820, 1.3), g(DAD, "hold", "tired", 1450, look=-1), p("coffee", 600, 820, 0.6)])
S("The warehouse was the size of three football fields, full of boxes, beeping forklifts and people who all looked tired.", "orange",
  [p("building", 960, 820, 1.7, text="WAREHOUSE"), g(DAD, "stand", "shock", 600, s=0.6), t("3 FIELDS", 960, 230, 100)])
S("Frank! You're two minutes late. Two minutes is two hundred boxes.", "orange",
  [g(GRANT, "point", "angry", 1250, look=-1), g(DAD, "shrug", "worried", 700), t("MR. GRANT", 1250, 250, 90, "red")], "grant")
S("That was Mr. Grant. Rule number two. I didn't argue. I just nodded like a scared bobblehead.", "orange",
  [g(GRANT, "hips", "angry", 1250, look=-1), g(DAD, "stand", "worried", 700, anim="bob"), t("NOD. NOD.", 700, 300, 80)])
S("By eight o'clock I had lifted more boxes than I had lifted in my entire life.", "tan",
  [g(DAD, "hold", "tired", 900), p("barrel", 1300, 860, 0.8), t("BOX 312", 960, 240, 100)])
S("By ten, my dad's knees were screaming. By noon, my dad's back had stopped talking to me.", "tan",
  [g(DAD, "facepalm", "cry", 960, anim="shake"), t("OUCH", 960, 250, 130, "red")])
S("Every forklift beeped like it was angry with me personally. A man yelled, Frank, aisle nine! I didn't even know where aisle one was.", "tan",
  [g(DAD, "panic", "worried", 800), p("truck", 1350, 860, 0.8), t("AISLE 9?!", 960, 250, 110, "red")])
S("I followed the yellow lines on the floor like a lost kid at the airport. Which, to be fair, I was.", "tan",
  [g(DAD, "run", "confused", 960, anim="bob"), t("LOST", 960, 260, 110)])
S("A woman in a purple shirt handed me a coffee without asking. Two sugars. Exactly how he takes it.", "orange",
  [g(ROSA, "present", "happy", 1200, look=-1), p("coffee", 1080, 700, 0.6), g(DAD, "stand", "confused", 700)])
S("You look terrible, Frank. Worse than usual. Your kid's game again?", "orange",
  [g(ROSA, "hips", "smug", 1200, look=-1), g(DAD, "shrug", "worried", 700)], "rosa")
S("That was Rosa. Rule number three. And she said it like she'd heard about my games a hundred times.", "orange",
  [g(ROSA, "stand", "happy", 1200, look=-1), g(DAD, "think", "confused", 700), t("ROSA", 1200, 250, 100, "purple")])
S("What do you mean, again, I asked. Rosa laughed.", "orange",
  [g(DAD, "shrug", "confused", 700), g(ROSA, "facepalm", "grin", 1200, look=-1)])
S("Every Friday you ask Grant for the afternoon off. Every Friday he says no. Every Monday you show me the goals on your phone.", "orange",
  [g(ROSA, "point", "neutral", 1200, look=-1), p("phone", 900, 650, 0.8), g(DAD, "stand", "shock", 650)], "rosa")
S("Goals on his phone? My dad had never once told me he watched my goals.", "navy",
  [g(DAD, "hold", "shock", 960), p("phone", 1120, 680, 0.7), t("HE WATCHED?", 960, 250, 110, "yellow")])

S("I checked. His phone had one album. It was called Leo. Two hundred and six videos, all filmed by other parents and sent to him.", "navy",
  [p("phone", 960, 640, 1.2), t("ALBUM: LEO", 960, 250, 110, "yellow", anim="pulse"), g(DAD, "stand", "shock", 1450, look=-1)])
S("He had watched every single one of my games. Just never from the stands.", "navy",
  [g(DAD, "facepalm", "sad", 960), t("206 VIDEOS", 960, 250, 120)])
# ---------------------------------------------------------------- Part 4
chap("The Locker")
S("At lunch, I opened his locker to find his sandwich. Instead I found a piece of paper taped inside the door.", "dark",
  [p("lock", 1300, 620, 1.1), g(DAD, "hold", "confused", 700), t("LOCKER 47", 1300, 260, 90)])
S("It was my soccer schedule. Every game of the season. Written in his terrible handwriting.", "dark",
  [p("calendar", 960, 620, 1.4, text="GAMES"), g(DAD, "stand", "shock", 1400, look=-1)])
S("Next to every date was a word. Asked. Asked. Asked. And next to every one of them, in red, the same word. No.", "dark",
  [p("clipboard", 960, 640, 1.3, text="ASKED"), t("NO. NO. NO.", 960, 250, 120, "red", anim="pulse"), g(DAD, "cry", "sad", 1450, look=-1)])
S("Eleven games. He had asked eleven times. I had thought he never even tried.", "dark",
  [t("11 TIMES", 960, 260, 150, "yellow", anim="pulse"), g(DAD, "facepalm", "sad", 960)])
S("Under the schedule was an envelope. Inside, folded money, and a note. Leo's new boots. Almost there.", "dark",
  [p("envelope", 900, 650, 1.0), p("dollar", 1200, 650, 0.8), g(DAD, "hold", "cry", 1500, look=-1)])
S("My old boots had a hole in the left toe. I had never told him. He had noticed anyway.", "navy",
  [g(DAD, "stand", "sad", 960), t("HE NOTICED", 960, 250, 110)])
S("Then my dad's phone buzzed. A text from the bank. Your payment is overdue. Please call us today.", "navy",
  [p("phone", 960, 650, 1.1), t("OVERDUE", 960, 250, 120, "red", anim="pulse"), g(DAD, "panic", "worried", 1450, look=-1)])
S("I sat on a box and felt something I had never felt about my dad before. I felt sorry for him.", "navy",
  [g(DAD, "stand", "sad", 960, s=0.9), p("barrel", 1300, 880, 0.7)])

# ---------------------------------------------------------------- Part 5
chap("Meanwhile, At School")
S("At the same time, across town, my dad was having his own terrible day. In my body.", "yellow",
  [p("school", 960, 820, 1.4), g(LEO, "stand", "worried", 1450, look=-1), t("MEANWHILE", 960, 230, 110)])
S("He told me everything later. He got a C in my math test. He said it was the hardest test of his life.", "yellow",
  [p("chalkboard", 1250, 620, 1.1), g(LEO, "facepalm", "tired", 650), t("C", 1250, 300, 150, "red")])
S("Then he walked into the cafeteria with my tray, and he did what I do every day. He looked for somewhere to sit.", "tan",
  [g(LEO, "hold", "neutral", 960), p("desk", 1400, 880, 1.0), t("LUNCH", 960, 250, 110)])
S("My friend Jay was at the big table with the team. There was no seat for me. There never is.", "tan",
  [g(JAY, "wave", "grin", 1350, look=-1), g(LEO, "stand", "sad", 650), t("NO SEAT", 1350, 260, 100, "red")])
S("So he did what I do. He sat alone by the window, with my headphones in, pretending it didn't matter.", "sky",
  [g(LEO, "stand", "sad", 960, s=0.9), p("phone", 1150, 700, 0.5), t("ALONE", 960, 250, 120)])
S("He said the worst part wasn't the sitting alone. It was how good I had become at looking like I didn't care.", "sky",
  [g(LEO, "stand", "neutral", 960), t("DON'T CARE", 960, 250, 110)])
S("He texted me from the bathroom. Why didn't you tell me you eat lunch alone?", "sky",
  [p("phone", 960, 650, 1.2), t("WHY DIDN'T YOU TELL ME?", 960, 250, 80, "yellow")], "dad")
S("I texted back. Why didn't you tell me you asked for every game?", "navy",
  [g(DAD, "hold", "sad", 960), p("phone", 1130, 680, 0.6), t("11 TIMES", 960, 250, 110)])
S("Neither of us answered for a long time.", "navy", [t("...", 960, 300, 200), g(DAD, "stand", "sad", 960)])
S("Then he sent one more message. Coach Ray says if you don't start in the final today, they'll cut you from the team.", "navy",
  [p("phone", 960, 650, 1.2), t("THE FINAL", 960, 250, 120, "red", anim="pulse")], "dad")
S("The final. I had completely forgotten. The championship final was today. Five o'clock.", "navy",
  [p("stopwatch", 960, 620, 1.2), t("5:00 PM", 960, 250, 130, "red", anim="pulse"), g(DAD, "panic", "shock", 1450, look=-1)])
S("And my dad, in my body, had never kicked a soccer ball in his life.", "green",
  [g(LEO, "run", "scream", 900, anim="bob"), p("football", 1250, 880, 0.7), t("MISS", 1250, 600, 80, "red")])

# ---------------------------------------------------------------- Part 6
chap("The Biggest Problem")
S("At three o'clock, I knocked on Mr. Grant's door. I had to leave at four. I had to get to that game.", "orange",
  [g(DAD, "stand", "worried", 700), p("desk", 1300, 880, 1.0), g(GRANT, "hips", "neutral", 1350, look=-1)])
S("Frank, you've asked me this eleven times. The answer is still no. Leave before six and don't come back.", "orange",
  [g(GRANT, "point", "angry", 1250, look=-1), g(DAD, "stand", "shock", 700), t("FIRED", 1250, 250, 120, "red")], "grant")
S("I wanted to yell at him. I wanted to throw my dad's hard hat on his desk and walk out like a movie hero.", "orange",
  [g(DAD, "fist", "angry", 900, anim="shake"), t("QUIT?", 900, 250, 130, "red")])
S("Then I thought about the envelope. The boots. The text from the bank.", "navy",
  [p("envelope", 750, 650, 0.8), p("phone", 1200, 650, 0.8), g(DAD, "think", "sad", 960)])
S("This wasn't my job to lose. It was his. And I finally understood why he never walked out.", "navy",
  [g(DAD, "stand", "sad", 960), t("HIS JOB", 960, 250, 120)])
S("So I said, okay, Mr. Grant. And I went back to the boxes. And it was the worst okay of my life.", "tan",
  [g(DAD, "hold", "cry", 960), p("barrel", 1300, 880, 0.8), t("OKAY.", 960, 250, 120)])
S("Rosa found me ten minutes later, stacking the same box over and over.", "orange",
  [g(ROSA, "hips", "worried", 1250, look=-1), g(DAD, "hold", "sad", 700)])
S("Go. I'll cover your shift. Grant won't even notice, he can't tell us apart under the hard hats.", "orange",
  [g(ROSA, "point", "grin", 1250, look=-1), g(DAD, "stand", "shock", 700)], "rosa")
S("Why would you do that, I asked. She looked at me like I had forgotten my own name.", "orange",
  [g(DAD, "shrug", "confused", 700), g(ROSA, "think", "smug", 1250, look=-1)])
S("Because you covered for me thirty times when my daughter was in hospital. You never told anybody. Go see your boy.", "pink",
  [g(ROSA, "present", "happy", 1200, look=-1), g(DAD, "cry", "cry", 700), t("30 TIMES", 1200, 250, 110)], "rosa")
S("Thirty times. My dad. The man I thought only cared about his job.", "pink",
  [g(DAD, "facepalm", "cry", 960), t("MY DAD", 960, 250, 120, "yellow")])
S("I ran to the truck. My dad's knees screamed the whole way. I didn't care.", "green",
  [g(DAD, "run", "tired", 700, anim="bob"), p("truck", 1350, 840, 1.1), t("GO!", 960, 250, 130, "green")])

# ---------------------------------------------------------------- Part 7
chap("The Final")
S("I got to the field at five past five. The game had already started. I climbed into the stands, into his empty seat.", "green",
  [p("scoreboard", 1300, 560, 1.0, text="0 - 1"), g(DAD, "stand", "tired", 700), t("HIS SEAT", 700, 300, 90)])
S("Down on the field, my body was running in circles. My dad was playing like a lost shopping cart.", "green",
  [g(LEO, "run", "scream", 900, anim="bob"), p("cart", 1350, 860, 0.8), t("LOST", 960, 250, 110, "red")])
S("He tripped over the ball. Twice. Coach Ray put his hands on his head. Jay pretended not to know him.", "green",
  [g(LEO, "panic", "shock", 800, anim="shake"), g(JAY, "facepalm", "tired", 1300, look=-1), p("football", 1050, 880, 0.6)])
S("The other team scored again. Zero to two. A kid behind me said, number nine is having the worst day of his life.", "green",
  [p("scoreboard", 1300, 560, 1.0, text="0 - 2"), g(DAD, "facepalm", "tired", 700), t("#9", 700, 300, 110, "red")])
S("Number nine was me. Technically. I wanted to stand up and say, he's doing his best, he's forty-four.", "green",
  [g(DAD, "point", "angry", 960, anim="shake"), t("HE'S 44!", 960, 250, 120)])
S("Then he looked up at the stands. He saw me. His own body. In his own seat. Waving like an idiot.", "green",
  [g(DAD, "wave", "grin", 1250, look=-1, anim="bob"), g(LEO, "stand", "shock", 650), t("HE SAW ME", 960, 250, 100)])
S("And something changed in his face. He wasn't scared any more. He looked like someone finally showed up.", "green",
  [g(LEO, "fist", "happy", 960), t("SOMEONE CAME", 960, 250, 100, "yellow")])
S("Two minutes later, a cross bounced off his knee and rolled into the net. He didn't even see it. It still counted. One to two.", "green",
  [p("scoreboard", 1300, 560, 1.0, text="1 - 2"), g(LEO, "shrug", "grin", 700), t("KNEE GOAL", 960, 250, 110, "yellow")])
S("Then Jay tapped one in from a corner. Two to two. Suddenly the whole crowd was standing.", "green",
  [p("scoreboard", 1300, 560, 1.0, text="2 - 2"), g(JAY, "fist", "grin", 700, anim="bob"), t("2 - 2", 960, 250, 130)])
S("I yelled the only advice I had. Don't shoot! Pass to Jay! Jay never misses from the left!", "green",
  [g(DAD, "pointup", "scream", 960, anim="shake"), t("PASS TO JAY!", 960, 250, 120, "red")])
S("Last minute. Two to two. My dad got the ball, closed his eyes, and kicked it as hard as a forty-four-year-old soul can kick.", "green",
  [g(LEO, "run", "scream", 800, anim="bob"), p("football", 1150, 820, 0.7), p("scoreboard", 1500, 520, 0.8, text="2 - 2")])
S("It wasn't a shot. It was a pass. A beautiful accident, straight to Jay's left foot.", "green",
  [g(JAY, "run", "grin", 1250, look=-1, anim="bob"), p("football", 1000, 860, 0.6), t("PASS", 960, 250, 120)])
S("Jay scored. Three to two. The whole team piled on top of my body, and my dad disappeared under twelve screaming teenagers.", "green",
  [p("goal", 1300, 780, 1.2), p("scoreboard", 700, 520, 0.9, text="3 - 2"), t("GOAL!", 960, 230, 150, "yellow", anim="pulse")])
S("I was crying in the stands. A grown man with a hard hat, crying at a school soccer game. I didn't care at all.", "green",
  [g(DAD, "cry", "cry", 960, anim="bob"), p("trophy", 1400, 760, 0.9)])

# ---------------------------------------------------------------- Part 8
chap("The Truck")
S("After the game, we sat in his truck in the dark parking lot. Me in his body, him in mine.", "navy",
  [p("truck", 960, 830, 1.5), t("THE TRUCK", 960, 230, 110)])
S("I never knew you eat lunch alone, he said. Why didn't you tell me?", "navy",
  [g(LEO, "stand", "sad", 750), g(DAD, "stand", "sad", 1200, look=-1)], "dad")
S("Because you were never home, I said. And then I said the thing I should have said first. I found the list. All eleven.", "navy",
  [g(DAD, "hold", "sad", 1200, look=-1), p("clipboard", 960, 650, 0.9, text="11"), g(LEO, "stand", "shock", 700)])
S("He went quiet. I didn't want you to know I kept losing, he said. A dad is supposed to win for his kid.", "navy",
  [g(LEO, "facepalm", "cry", 750), g(DAD, "stand", "sad", 1200, look=-1)], "dad")
S("You didn't lose, I said. You asked eleven times. That's eleven times more than I thought.", "navy",
  [g(DAD, "present", "cry", 1200, look=-1), g(LEO, "cry", "cry", 750), t("11 > 0", 960, 250, 120, "yellow")])
S("And you were at all my games, I said. Two hundred and six times. On your phone. That counts too.", "navy",
  [p("phone", 960, 650, 0.9), g(LEO, "stand", "sad", 700), g(DAD, "stand", "happy", 1250, look=-1)])
S("We didn't hug. It was a truck. There was a gear stick in the way. But it was close enough.", "navy",
  [g(LEO, "stand", "happy", 800), g(DAD, "stand", "happy", 1150, look=-1), t("CLOSE ENOUGH", 960, 250, 100)])
S("Somewhere around ten, we both fell asleep in the front seats.", "purple",
  [p("truck", 960, 840, 1.4), t("ZZZ", 960, 280, 140, "purple")])
S("And when I woke up, my arms weren't hairy. My back didn't crack. My cap was on my head.", "sky",
  [g(LEO, "fist", "happy", 750, anim="bob"), g(DADH, "shrug", "grin", 1200, look=-1), t("BACK!", 960, 250, 140, "green")])
S("We never figured out what happened. Maybe it was the power cut. Maybe it was the wish. Maybe it was both of us meaning it.", "sky",
  [g(LEO, "think", "confused", 800), g(DADH, "think", "confused", 1150, look=-1), t("WHY?", 960, 250, 120)])

# ---------------------------------------------------------------- Part 9
chap("Next Friday")
S("Here's what I do know. The next Friday, Dad asked Mr. Grant one more time. Grant said no. Rosa said, I'll cover.", "orange",
  [g(GRANT, "hips", "angry", 700), g(ROSA, "wave", "grin", 1250, look=-1), t("I'LL COVER", 1250, 250, 100, "purple")])
S("And when I looked up at the stands, his seat wasn't empty. He was in it. Still in his hard hat.", "green",
  [g(DAD, "wave", "grin", 1250, look=-1, anim="bob"), g(LEO, "fist", "happy", 700), t("HIS SEAT", 1250, 250, 100, "yellow")])
S("I scored one goal. I looked up. He was already on his feet, yelling my name, louder than anybody.", "green",
  [p("goal", 700, 780, 1.0), g(DAD, "pointup", "scream", 1250, look=-1, anim="bob"), t("LEO!", 1250, 250, 140)])
S("Now I sit with him in the truck on Monday mornings and I bring him coffee. Two sugars.", "navy",
  [p("truck", 960, 840, 1.3), p("coffee", 700, 760, 0.6), t("2 SUGARS", 960, 250, 110)])
S("Mom says we both started saying thank you more. She thinks it's weird. She also thinks it's the best weird thing that ever happened in this house.", "tan",
  [g(MOM, "hips", "grin", 960, anim="bob"), t("BEST WEIRD", 960, 250, 110, "pink")], "mom")
S("And at lunch, I don't sit alone. I sit with Jay. Turns out he thought I didn't want to sit with them.", "tan",
  [g(LEO, "wave", "happy", 750), g(JAY, "wave", "grin", 1200, look=-1), t("FRIENDS", 960, 250, 110, "green")])
S("Because that's the thing about other people's lives. Everybody is carrying something you can't see from where you're standing.", "pink",
  [g(LEO, "stand", "neutral", 760), g(DADH, "stand", "neutral", 1160, look=-1), t("CAN'T SEE IT", 960, 250, 110)])
S("I only saw an empty seat. I never saw the list taped inside his locker.", "pink",
  [p("lock", 1250, 650, 1.0), g(LEO, "stand", "sad", 700), t("THE LIST", 1250, 280, 100)])
S("My new boots came last week. He'd finished the envelope. The left toe doesn't have a hole any more.", "yellow",
  [g(LEO, "present", "happy", 960, anim="bob"), t("NEW BOOTS", 960, 250, 120, "green")])
S("If you woke up in your mom's or your dad's body for one day, what do you think you'd find out first? Tell me in the comments.", "yellow",
  [g(LEO, "wave", "grin", 760, anim="bob"), g(DADH, "wave", "grin", 1160, look=-1), t("WHAT WOULD YOU FIND?", 960, 240, 90)])

# ---------------------------------------------------------------- assemble
words = sum(len(s["say"].split()) for s in SC)
starts, tsec = [], 0.0
for s in SC:
    starts.append(tsec)
    tsec += len(s["say"].split()) / 2.55 + 0.35
lock = next(i for i, s in enumerate(SC) if s["say"].startswith("At lunch, I opened his locker"))
job = {
    "id": "ep039",
    "title": "What If You Woke Up in Your Dad's Body?",
    "voice": NARR, "speed": 1.0,
    "hook": "My mom was yelling at my dad to get up for work. Except she was yelling at me. I had woken up in his body.",
    "description": "Leo is fifteen, a striker on the school soccer team, and sure his dad doesn't care: his seat in the "
                   "stands is always empty. After one angry wish and a strange power cut, Leo wakes up inside his dad's "
                   "body, and his dad wakes up inside his. One day at a 6 a.m. warehouse job, one locker with a list "
                   "nobody was supposed to see, one school lunch table with no seat, and a championship final at five "
                   "o'clock that neither of them can afford to miss. An original animated story about the things the "
                   "people we love carry without telling us.\n\nIf you woke up in your mom's or dad's body for one day, "
                   "what would you find out first?\n\n#whatif #story #animation",
    "tags": ["what if", "what if you woke up in your dad's body", "body swap", "body swap story", "dad and son",
             "animated story", "2d animation", "story time", "life lesson", "family story", "father son story",
             "the doodle desk"],
    "thumbnail": {"bg": "yellow", "text": "I'M MY|DAD?!", "size": 150, "color": "yellow",
                  "guy": {"pose": "panic", "face": "shock", "look": -1, "extras": ["glasses"], "shirt": "grey"},
                  "guy_x": 1450, "guy_y": 1250, "guy_s": 2.2,
                  "items": [{"text": "AGE 44", "x": 1450, "y": 190, "size": 120, "color": "red", "outline": "white"}]},
    "scenes": SC,
    "shorts": [{"start": 0, "dur": 33, "top": "I woke up in my dad's body", "title": "I Woke Up in My Dad's Body"},
               {"start": int(starts[lock]), "dur": 34, "top": "What I found in my dad's locker", "title": "What I Found in My Dad's Locker"}],
    "_written_by": "channel watchdog 2026-12-24 12 Bishkek (cloud/queue/doodle empty after ep038)",
}
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out = os.path.join(root, "cloud", "queue", "doodle", "ep039.json")
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(job, open(out, "w"), indent=1, ensure_ascii=False)
print(f"{out}: {len(SC)} scenes, {words} words, ~{tsec/60:.1f} min, short2 at {int(starts[lock])} s")
