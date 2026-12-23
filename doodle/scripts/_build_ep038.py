"""ep038 — What If You Shrank to the Size of an Ant? (channel watchdog 2026-12-24, cloud/queue/doodle was empty)
Body 'What If' (cloud/AVOID.md: no 'see a number above people' power until 12-28). Writes cloud/queue/doodle/ep038.json.
"""
import json, os, random

random.seed(38)
NARR = "am_michael"
SAM = {"extras": ["cap"], "shirt": "blue"}
LILY = {"extras": ["bun"], "shirt": "pink"}
MOM = {"extras": ["hair"], "shirt": "teal"}
MARCUS = {"extras": ["glasses"], "shirt": "orange"}
VO = {"lily": "af_nicole", "mom": "af_bella", "marcus": "am_adam"}
FLOOR = {"navy": "dark", "tan": "brown", "green": "green", "orange": "brown", "purple": "navy", "sky": "teal",
         "yellow": "tan", "pink": "brown", "teal": "navy"}


def g(who, pose="stand", face="neutral", x=960, y=900, s=1.0, look=1, at=0, anim=None):
    d = {"guy": dict(who, pose=pose, face=face, look=look), "x": x, "y": y, "s": s, "at": at}
    if anim:
        d["anim"] = anim
    return d


def tiny(pose="stand", face="neutral", x=960, y=900, look=1, at=0, anim=None, s=0.22):
    return g(SAM, pose, face, x, y, s, look, at, anim)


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


# ---------------------------------------------------------------- Part 1
chap("Six Millimeters")
S("Sam! If you took my phone charger again, you are grounded until summer!", "tan",
  [g(MOM, "hips", "angry", 1250, look=-1), p("phone", 600, 820, 0.7), tiny("panic", "shock", 640, 900, anim="bob")], "mom")
S("That was my mom. And I was right there, standing next to her shoe, waving both arms and screaming.", "tan",
  [g(MOM, "hips", "angry", 1350, look=-1), tiny("wave", "scream", 760, 900, anim="shake"), t("HERE!", 760, 640, 70, "red")])
S("She didn't hear me. Because I was six millimeters tall. About the size of an ant.", "tan",
  [tiny("shrug", "worried", 960, 900), t("6 MM", 960, 300, 140, "yellow", anim="pulse")])
S("I'm Sam. Fifteen. And yesterday I was a normal-sized kid who thought his little sister was the most annoying person alive.", "sky",
  [g(SAM, "hips", "smug", 800), g(LILY, "wave", "grin", 1200, s=0.7, look=-1), t("SAM, 15", 800, 250, 90)])
S("Her name is Lily. She's eight. She follows me everywhere and asks a hundred questions a minute.", "sky",
  [g(LILY, "pointup", "grin", 900, s=0.7), g(SAM, "facepalm", "tired", 1300, look=-1), t("LILY, 8", 900, 300, 80, "pink")])
S("Sam, why is the sky blue? Sam, can I play too? Sam, Sam, Sam!", "sky",
  [g(LILY, "wave", "happy", 960, s=0.7, anim="bob"), t("SAM? SAM? SAM?", 960, 260, 90, "pink")], "lily")
S("And every time, I said the same thing. Go away, Lily.", "sky",
  [g(SAM, "point", "angry", 800), g(LILY, "stand", "sad", 1200, s=0.7, look=-1), t("GO AWAY", 800, 260, 110, "red")])
S("The night it happened, I was in Grandpa's old garage, looking for a phone cable I could sell.", "navy",
  [g(SAM, "hold", "neutral", 960), p("desk", 1400, 900, 1.0), t("GRANDPA'S GARAGE", 960, 220, 80)])
S("Behind a box of rusty tools, I found a weird metal lamp with two buttons. One said GROW. The other said SHRINK.", "navy",
  [g(SAM, "think", "confused", 700), p("fan", 1250, 700, 1.1), t("GROW / SHRINK", 1250, 300, 90, "yellow")])
S("Grandpa used it for his tomato plants. His tomatoes were famous. Nobody ever asked why they were the size of basketballs.", "navy",
  [p("basketball", 800, 820, 0.9, color="red"), g(SAM, "shrug", "smug", 1300, look=-1), t("PLANT LAMP?", 960, 240, 90)])
S("I pressed SHRINK, just to see what it did. The lamp hummed, the light turned purple, and the garage started to grow.", "purple",
  [g(SAM, "panic", "shock", 960, anim="shake"), p("fan", 1400, 650, 1.2), t("BZZZZT", 960, 230, 120, "purple")])
S("The ceiling went up. The walls went out. The floor rushed toward my face.", "purple",
  [g(SAM, "panic", "scream", 960, y=900, s=0.6, anim="shake"), t("WHOOSH", 960, 260, 120)])
S("And when the humming stopped, a single grain of sand was as big as my head.", "tan",
  [tiny("hold", "shock", 900), p("egg", 1060, 880, 0.18), t("SAND", 1060, 700, 60, "brown")])

# ---------------------------------------------------------------- Part 2
chap("The Giant House")
S("It took me four hours to walk from the garage to the house. Four hours. For thirty meters.", "green",
  [tiny("run", "tired", 400, anim="bob"), p("house", 1500, 820, 1.2), t("30 M = 4 HOURS", 960, 250, 90)])
S("The grass was a jungle. Every blade was taller than a tree. A beetle walked past me like a tank.", "green",
  [tiny("panic", "worried", 700), p("tank", 1300, 880, 0.6), t("BEETLE", 1300, 640, 70, "dark")])
S("I slid under the front door, through a gap I had never even noticed, and I was home.", "tan",
  [p("house", 960, 860, 1.6), tiny("run", "happy", 960, 900, anim="bob"), t("HOME", 960, 230, 110)])
S("Except home was now a planet. The carpet was a field of grey ropes. The couch was a mountain.", "tan",
  [tiny("stand", "shock", 700), p("building", 1300, 860, 1.4, text="COUCH"), t("COUCH MOUNTAIN", 960, 220, 80)])
S("I found a cracker crumb under the table. It was the best meal of my life. It lasted three days.", "orange",
  [tiny("hold", "grin", 900), p("bread", 1080, 880, 0.35), t("1 CRUMB = 3 DAYS", 960, 250, 90)])
S("Then I heard it. A soft, heavy thump. Then another.", "navy",
  [tiny("stand", "worried", 960, look=-1), t("THUMP", 960, 250, 120, "red", anim="pulse")])
S("Biscuit. Our cat. My cat, actually. The cat I had fed every morning for six years.", "navy",
  [t("BISCUIT", 1250, 250, 110, "orange"), tiny("panic", "shock", 600), p("eye", 1250, 600, 1.4)])
S("From down here, Biscuit was the size of a dinosaur, and she looked at me exactly the way she looks at a fly.", "navy",
  [p("eye", 1100, 560, 2.0), p("eye", 1450, 560, 2.0), tiny("panic", "scream", 600, anim="shake")])
S("I ran. I have never run like that. I dove into a sock under the bed and stayed there until it got dark.", "purple",
  [tiny("run", "scream", 700, anim="bob"), t("RUN!", 1200, 260, 130, "red")])
S("That's when I noticed something worse than the cat.", "navy", [tiny("think", "worried", 960), t("WAIT...", 960, 260, 110)])
S("The sock looked bigger than it did in the morning. Not a little bigger. A lot bigger.", "navy",
  [tiny("hold", "confused", 960), t("BIGGER?", 960, 260, 110, "yellow")])
S("I measured myself against a pencil line on the floor. Six millimeters yesterday. Five today.", "tan",
  [tiny("stand", "shock", 900), t("6 MM -> 5 MM", 960, 260, 120, "red", anim="pulse")])
S("I wasn't just small. I was still shrinking. One millimeter every day.", "tan",
  [tiny("panic", "shock", 960, anim="shake"), p("arrowdown", 1300, 650, 1.2, color="red"), t("-1 MM A DAY", 960, 250, 110, "red")])
S("Five days. That's how long I had before there was nothing left of me at all.", "navy",
  [p("calendar", 1300, 700, 1.2, text="5"), tiny("cry", "sad", 800), t("5 DAYS LEFT", 960, 230, 120, "red")])

# ---------------------------------------------------------------- Part 3
chap("The Only One Who Looked Down")
S("The next morning, the whole house was loud. My mom was on the phone with the police.", "orange",
  [g(MOM, "hold", "cry", 1100), p("phone", 1240, 650, 0.6), tiny("stand", "worried", 600)])
S("My son didn't come home. He's fifteen. Blue cap. He's never done this before.", "orange",
  [g(MOM, "hold", "cry", 960, anim="bob"), t("MISSING", 960, 240, 120, "red")], "mom")
S("I had never heard my mom's voice shake like that. Not once. Not even when Dad left.", "orange",
  [g(MOM, "cry", "cry", 1200, look=-1), tiny("stand", "sad", 650), t("SHAKING", 960, 250, 90)])
S("I yelled until my voice was gone. Nobody heard. Nobody ever looks at the floor.", "tan",
  [tiny("wave", "scream", 960, anim="shake"), g(MOM, "stand", "sad", 1500, look=-1), t("LOOK DOWN!", 960, 260, 110, "red")])
S("Nobody, except one person.", "tan", [tiny("stand", "neutral", 960), t("EXCEPT...", 960, 260, 110)])
S("Lily always looks at the floor. She looks for bugs, buttons, lost coins. Mom calls her the vacuum cleaner.", "sky",
  [g(LILY, "think", "happy", 1100, s=0.7, look=-1), tiny("wave", "shock", 700), t("FLOOR EXPERT", 1100, 280, 80, "pink")])
S("She crouched down, put her giant face right next to me, and squinted.", "sky",
  [p("eye", 1150, 600, 2.2), p("eye", 1500, 600, 2.2), tiny("wave", "shock", 700)])
S("Sam? Is that you? Why are you so tiny?", "sky", [g(LILY, "think", "shock", 1200, s=0.7, look=-1), tiny("wave", "grin", 700, anim="bob")], "lily")
S("I screamed yes as loud as I could. She leaned closer. Closer. Then she smiled.", "sky",
  [g(LILY, "stand", "grin", 1200, s=0.7, look=-1), tiny("fist", "happy", 700), t("YES!", 700, 650, 80, "green")])
S("I knew it. You always wear that silly cap.", "sky", [g(LILY, "point", "grin", 1200, s=0.7, look=-1), t("SILLY CAP", 960, 250, 90, "pink")], "lily")
S("She scooped me up on a playing card and carried me to her room like I was made of glass.", "pink",
  [g(LILY, "hold", "happy", 960, s=0.7), tiny("stand", "grin", 1000, y=640, s=0.12)])
S("Her room. The room I hadn't walked into for maybe a year. Because she was eight, and I was too cool.", "pink",
  [p("desk", 1200, 900, 1.0), tiny("stand", "sad", 700), t("1 YEAR", 960, 250, 110)])
S("There was a drawing on her wall. Two stick figures holding hands. Under it, she had written: me and Sam.", "pink",
  [p("chalkboard", 960, 600, 1.3, text="ME + SAM"), tiny("stand", "cry", 960, y=900)])
S("I looked at that drawing for a long time. I couldn't remember the last time I'd held her hand.", "pink",
  [tiny("cry", "sad", 960), t("WHEN?", 960, 260, 110)])
S("Lily built me a house out of a shoebox. A bottle cap for a bathtub. A cotton ball for a bed.", "yellow",
  [p("house", 1150, 860, 1.0, text="SHOEBOX"), tiny("present", "happy", 700), t("5-STAR HOTEL", 960, 230, 90)])
S("To talk, she put her ear right on the table, and I shouted into it like a microphone.", "yellow",
  [g(LILY, "think", "happy", 1250, y=900, s=0.7, look=-1), tiny("wave", "grin", 700), p("megaphone", 900, 760, 0.4)])
S("I told her about the lamp. GROW and SHRINK. In Grandpa's garage. Top shelf.", "yellow",
  [p("fan", 1250, 650, 1.0), tiny("point", "worried", 700), t("TOP SHELF", 1250, 260, 100)])
S("Top shelf? I can't reach the top shelf. I can't even reach the cookies.", "yellow",
  [g(LILY, "shrug", "worried", 960, s=0.7), t("TOO SHORT", 960, 260, 110, "pink")], "lily")
S("And telling Mom was useless. Mom would think Lily was making up stories. Lily always made up stories.", "yellow",
  [g(MOM, "stand", "tired", 1300, look=-1), g(LILY, "pointup", "happy", 700, s=0.7), t("NOBODY BELIEVES HER", 960, 230, 80)])
S("That was day two. Four millimeters.", "navy", [tiny("stand", "worried", 960, s=0.18), t("4 MM", 960, 260, 140, "red", anim="pulse")])

# ---------------------------------------------------------------- Part 4
chap("Four Millimeters")
S("Lily had a plan. Lily always had a plan. Most of her plans involved glitter.", "purple",
  [g(LILY, "pointup", "grin", 960, s=0.7), t("THE PLAN", 960, 250, 120, "yellow")])
S("Step one: tie my dad's old fishing line to my waist. Step two: climb the shelf like a mountain. Step three: press GROW.", "purple",
  [p("clipboard", 1250, 650, 1.1, text="1 2 3"), g(LILY, "present", "happy", 700, s=0.7)])
S("We waited until Mom fell asleep on the couch, still holding her phone, still waiting for the police to call.", "navy",
  [g(MOM, "stand", "tired", 1250, look=-1), p("phone", 1380, 700, 0.5), t("2:00 AM", 960, 240, 100)])
S("Lily carried my shoebox across the backyard in the dark. Her flashlight was the only light in the world.", "navy",
  [g(LILY, "hold", "worried", 960, s=0.7, anim="bob"), p("sun", 1400, 300, 0.5), t("FLASHLIGHT", 1400, 450, 60)])
S("In the garage, she put me on the bottom shelf and held the fishing line with both hands.", "navy",
  [g(LILY, "hold", "worried", 1300, s=0.7, look=-1), tiny("hold", "worried", 700, y=780)])
S("If you fall, I'll catch you. I promise.", "navy", [g(LILY, "fist", "worried", 1100, s=0.7, look=-1), t("I PROMISE", 960, 250, 110, "pink")], "lily")
S("For a four-millimeter boy, one shelf is a cliff. Each rusty screw was a ledge. Each splinter was a spear.", "brown",
  [tiny("hold", "worried", 960, y=700), t("CLIFF", 960, 250, 120)])
S("It took me forty minutes to climb the first shelf. There were five shelves.", "brown",
  [tiny("hold", "tired", 960, y=650), t("1 / 5", 960, 250, 140, "yellow")])
S("On the third shelf, something moved in the dark. Eight legs. Each one longer than a ladder.", "dark",
  [tiny("panic", "scream", 700, y=650, anim="shake"), t("SPIDER", 1250, 250, 120, "red", anim="pulse")])
S("I let go.", "dark", [tiny("panic", "scream", 960, y=500, anim="shake"), t("NO!", 960, 250, 140, "red")])
S("And I fell. Past the second shelf. Past the first. Straight toward the concrete floor.", "dark",
  [tiny("panic", "scream", 960, y=700, anim="spin"), p("arrowdown", 1300, 650, 1.4, color="red")])
S("The fishing line snapped tight. Lily had pulled it so hard she fell backwards into a bucket of tennis balls.", "dark",
  [g(LILY, "panic", "shock", 1250, s=0.7, look=-1), tiny("hold", "shock", 700, y=600), t("SNAP!", 960, 250, 120)])
S("I was hanging one centimeter above the floor. She caught me. Just like she promised.", "dark",
  [tiny("hold", "cry", 960, y=880), t("1 CM", 960, 250, 120, "green")])
S("We didn't reach the lamp that night. We sat on the cold floor together, and she cried, and I cried, and the spider watched.", "navy",
  [g(LILY, "cry", "cry", 1150, s=0.7, look=-1), tiny("cry", "cry", 750)])
S("That was day three. Three millimeters. About the size of a grain of rice.", "navy",
  [tiny("stand", "sad", 960, s=0.14), t("3 MM", 960, 260, 140, "red", anim="pulse")])

# ---------------------------------------------------------------- Part 5
chap("The Vacuum")
S("The next morning, I woke up to a sound like a jet engine landing on the house.", "orange",
  [tiny("panic", "shock", 700, s=0.14), t("VRRRRRRR", 1200, 250, 120, "red", anim="shake")])
S("Mom was cleaning. Mom cleans when she can't sleep. And she hadn't slept for three days.", "orange",
  [g(MOM, "hold", "tired", 1250, look=-1), t("NO SLEEP", 1250, 250, 100)])
S("Lily was at school. My shoebox was on the floor. And Mom was vacuuming Lily's room.", "orange",
  [p("house", 700, 880, 0.6, text="BOX"), g(MOM, "hold", "neutral", 1350, look=-1), t("UH OH", 960, 240, 110, "red")])
S("The wind came first. My cotton bed flew away. The bottle cap tumbled across the carpet. I grabbed one carpet rope with both hands.", "orange",
  [tiny("hold", "scream", 800, s=0.14, anim="shake"), t("WIND", 1200, 260, 130)])
S("The nozzle came closer. It was a black hole with a roar. My fingers started to slip.", "dark",
  [p("drop", 1250, 700, 1.6, color="dark"), tiny("hold", "scream", 700, s=0.14, anim="shake")])
S("And then the front door slammed, and a small voice screamed louder than any vacuum in the world.", "dark",
  [t("SLAM!", 960, 250, 130, "yellow")])
S("MOM! STOP! SAM IS ON THE FLOOR!", "orange",
  [g(LILY, "panic", "scream", 700, s=0.7, anim="shake"), g(MOM, "stand", "shock", 1300, look=-1), t("STOP!", 960, 240, 140, "red")], "lily")
S("Lily had faked a stomach ache to come home early. Eight-year-olds know things.", "orange",
  [g(LILY, "fist", "angry", 960, s=0.7), t("FAKE STOMACH ACHE", 960, 250, 80)])
S("Mom turned off the vacuum. The silence was enormous.", "tan", [g(MOM, "stand", "confused", 1100, look=-1), t("...", 960, 250, 140)])
S("Lily, please. Not today. I can't do stories today.", "tan", [g(MOM, "facepalm", "cry", 1100, look=-1), g(LILY, "stand", "sad", 700, s=0.7)], "mom")
S("It's not a story! Look down! Just once, look down!", "tan", [g(LILY, "point", "cry", 700, s=0.7), t("LOOK DOWN", 960, 250, 120, "pink")], "lily")

# ---------------------------------------------------------------- Part 6
chap("Look Down")
S("And my mom, who had stared at her phone for three days, slowly knelt down.", "sky",
  [g(MOM, "think", "sad", 1200, y=900, look=-1), tiny("wave", "worried", 700, s=0.14)])
S("Lily handed her a magnifying glass from her bug kit.", "sky",
  [p("magnifier", 1000, 650, 1.2), g(LILY, "present", "worried", 650, s=0.7), g(MOM, "think", "confused", 1400, look=-1)])
S("Through the glass, my mom saw a tiny boy in a tiny blue cap, waving like his life depended on it. Because it did.", "sky",
  [p("magnifier", 960, 600, 2.0), tiny("wave", "cry", 960, y=700, s=0.2, anim="bob")])
S("Sam? Oh my God. Sam?", "sky", [g(MOM, "panic", "shock", 1100, look=-1), t("SAM?!", 960, 240, 130)], "mom")
S("She didn't scream. She didn't faint. She just started crying, and laughing, and crying again.", "sky",
  [g(MOM, "cry", "cry", 1100, look=-1, anim="bob"), g(LILY, "hips", "smug", 650, s=0.7)])
S("I told you. Nobody ever believes me.", "sky", [g(LILY, "hips", "smug", 960, s=0.7), t("TOLD YOU", 960, 250, 120, "pink")], "lily")
S("Mom put her ear on the floor, and I told her everything. The garage. The lamp. One millimeter a day.", "tan",
  [g(MOM, "think", "worried", 1250, y=900, look=-1), tiny("point", "worried", 700, s=0.14)])
S("How many days are left?", "tan", [g(MOM, "stand", "worried", 1100, look=-1), t("HOW MANY?", 960, 250, 110)], "mom")
S("Two. Maybe less.", "navy", [tiny("shrug", "sad", 960, s=0.12), t("2 DAYS", 960, 260, 140, "red", anim="pulse")])
S("My mom stood up. She wiped her face. And she got the look she gets when the car breaks down on the highway.", "navy",
  [g(MOM, "fist", "angry", 960), t("MOM MODE", 960, 240, 120, "yellow")])
S("Get your shoes, Lily. We're going to the garage.", "navy", [g(MOM, "point", "angry", 960), g(LILY, "fist", "grin", 600, s=0.7)], "mom")

# ---------------------------------------------------------------- Part 7
chap("Grow")
S("This time, nobody had to climb anything. Mom just reached up and took the lamp off the top shelf.", "purple",
  [g(MOM, "pointup", "neutral", 1100), p("fan", 1250, 450, 1.0), t("TOP SHELF", 1250, 250, 90)])
S("Five seconds. Something I had almost died trying to do for forty minutes, she did in five seconds.", "purple",
  [t("40 MIN vs 5 SEC", 960, 250, 100), g(MOM, "hold", "neutral", 1200, look=-1), tiny("stand", "shock", 700, s=0.12)])
S("Lily put me on the floor in the middle of the garage. Mom pointed the lamp at me.", "purple",
  [p("fan", 1350, 650, 1.0), tiny("stand", "worried", 700, s=0.12), g(LILY, "hold", "worried", 400, s=0.7)])
S("Wait. What if it doesn't work? What if it makes him even smaller?", "purple",
  [g(LILY, "panic", "worried", 700, s=0.7), t("WHAT IF?", 960, 250, 120, "pink")], "lily")
S("That was the scariest question anyone had asked all week. Mom looked at the buttons for a long time.", "purple",
  [g(MOM, "think", "worried", 1250, look=-1), t("GROW?", 960, 250, 120)])
S("Then she pressed GROW.", "purple", [p("fan", 1250, 600, 1.2), t("GROW", 1250, 300, 140, "green", anim="pulse")])
S("The lamp hummed. The light turned green. And the garage began to shrink around me.", "green",
  [tiny("panic", "shock", 960, s=0.3, anim="shake"), t("BZZZZT", 960, 240, 120, "green")])
S("The tennis balls went from boulders to balls. The spider went from monster to just a spider.", "green",
  [g(SAM, "stand", "shock", 960, s=0.55), p("basketball", 1400, 860, 0.3, color="yellow")])
S("And then I was standing on the cold concrete floor, in my blue cap, normal size, looking down at my little sister.", "green",
  [g(SAM, "stand", "cry", 1100, look=-1), g(LILY, "wave", "cry", 700, s=0.7)])
S("She was so small. I had never noticed how small she was. And she had carried me for four days.", "green",
  [g(LILY, "stand", "grin", 700, s=0.7), g(SAM, "think", "cry", 1200, look=-1), t("SO SMALL", 960, 250, 110)])
S("I picked her up and hugged her so hard her glitter shoes fell off.", "pink",
  [g(SAM, "hold", "cry", 960), g(LILY, "hold", "happy", 1000, y=640, s=0.45)])
S("Then Mom hugged both of us, and the three of us stood there in the garage until the sun came up.", "pink",
  [g(MOM, "hold", "cry", 1300, look=-1), g(SAM, "hold", "happy", 900), g(LILY, "hold", "happy", 1100, s=0.6)])

# ---------------------------------------------------------------- Part 8
chap("Small Things")
S("We put the lamp in a box, taped it shut, and Mom wrote NEVER on it in giant red letters.", "tan",
  [p("house", 1150, 860, 0.8, text="NEVER"), g(MOM, "point", "smug", 700), t("NEVER", 1150, 300, 120, "red")])
S("Mom told the police I'd been at a friend's house. Technically, I'd been in a shoebox.", "tan",
  [p("phone", 1250, 650, 0.6), g(MOM, "shrug", "smug", 900), t("TECHNICALLY TRUE", 960, 240, 80)])
S("I learned a lot that week. A crumb is three days of food. A cat is a dinosaur.", "yellow",
  [g(SAM, "present", "grin", 960), t("LESSONS", 960, 240, 110)])
S("But the biggest thing I learned was the smallest thing in our house.", "yellow", [g(SAM, "think", "neutral", 960), t("THE SMALLEST THING", 960, 250, 90)])
S("When I was tiny, every grown-up looked right past me. Not because they were mean. Because they never looked down.", "sky",
  [g(MOM, "stand", "neutral", 1300, look=-1), tiny("wave", "sad", 700), t("NOBODY LOOKED", 960, 240, 90)])
S("And for a whole year, I had looked right past Lily, the exact same way.", "sky",
  [g(SAM, "facepalm", "sad", 1100, look=-1), g(LILY, "wave", "happy", 700, s=0.7), t("SAME WAY", 960, 240, 110)])
S("The person everyone thought was too small to matter was the only one who saved me.", "pink",
  [g(LILY, "hips", "smug", 960, s=0.75, anim="bob"), t("TOO SMALL?", 960, 250, 120, "pink")])
S("So now, when Lily asks why the sky is blue, I tell her. Even when I don't know. Especially when I don't know.", "sky",
  [g(SAM, "pointup", "happy", 1100, look=-1), g(LILY, "think", "grin", 700, s=0.7), p("sun", 1500, 300, 0.6)])
S("Sam, can I play too?", "sky", [g(LILY, "wave", "grin", 960, s=0.7), t("CAN I PLAY?", 960, 250, 110, "pink")], "lily")
S("Yeah, Lily. You can always play too.", "green", [g(SAM, "wave", "happy", 1100, look=-1), g(LILY, "fist", "happy", 700, s=0.7, anim="bob")])
S("If you shrank to the size of an ant for one day, who do you think would be the first person to find you? Tell me in the comments.", "yellow",
  [tiny("wave", "grin", 960, s=0.3, anim="bob"), t("WHO WOULD FIND YOU?", 960, 240, 90)])

# ---------------------------------------------------------------- assemble
words = sum(len(s["say"].split()) for s in SC)
# rough timing for the Short starts: ~2.55 words/s + ~0.35 s pause a scene
starts, tsec = [], 0.0
for s in SC:
    starts.append(tsec)
    tsec += len(s["say"].split()) / 2.55 + 0.35
vac = next(i for i, s in enumerate(SC) if s["say"].startswith("The next morning, I woke up to a sound"))
job = {
    "id": "ep038",
    "title": "What If You Shrank to the Size of an Ant?",
    "voice": NARR, "speed": 1.0,
    "hook": "I was standing right next to my mom's shoe, screaming. She couldn't hear me. I was six millimeters tall.",
    "description": "Sam is fifteen and thinks his little sister Lily is the most annoying person alive. Then he presses the "
                   "SHRINK button on his grandpa's old plant lamp and wakes up six millimeters tall. The carpet is a "
                   "jungle, the family cat is a dinosaur, his mom is calling the police, and he is still shrinking one "
                   "millimeter every day. Nobody ever looks at the floor... except the one person he kept telling to go "
                   "away. An original animated story about the people we overlook, and who is really big in a family.\n\n"
                   "If you shrank to the size of an ant for one day, who would find you first?\n\n#whatif #story #animation",
    "tags": ["what if", "what if you shrank", "what if you were the size of an ant", "tiny", "shrinking", "animated story",
             "2d animation", "story time", "life lesson", "sibling story", "family story", "little sister", "the doodle desk"],
    "thumbnail": {"bg": "yellow", "text": "I'M 6 MM|TALL", "size": 150, "color": "yellow",
                  "guy": {"pose": "panic", "face": "shock", "look": -1, "extras": ["cap"], "shirt": "blue"},
                  "guy_x": 1450, "guy_y": 1250, "guy_s": 2.2,
                  "items": [{"text": "6 MM", "x": 1450, "y": 190, "size": 120, "color": "red", "outline": "white"}]},
    "scenes": SC,
    "shorts": [{"start": 0, "dur": 34, "top": "I shrank to the size of an ant", "title": "I Shrank to the Size of an Ant"},
               {"start": int(starts[vac]), "dur": 33, "top": "My mom almost vacuumed me", "title": "My Mom Almost Vacuumed Me"}],
    "_written_by": "channel watchdog 2026-12-24 03 Bishkek (cloud/queue/doodle empty after ep037)",
}
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out = os.path.join(root, "cloud", "queue", "doodle", "ep038.json")
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(job, open(out, "w"), indent=1, ensure_ascii=False)
print(f"{out}: {len(SC)} scenes, {words} words, ~{tsec/60:.1f} min, short2 at {int(starts[vac])} s")
