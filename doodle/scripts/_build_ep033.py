#!/usr/bin/env python3
"""ep033 — What If You Could See Friendship Timers? (watchdog 2026-12-14: queue would be empty after ep032).
python3 doodle/scripts/_build_ep033.py  -> cloud/queue/doodle/ep033.json"""
import json, os, random

R = random.Random(33)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "cloud", "queue", "doodle", "ep033.json")

C = {  # character look + voice
    "leo": ({"extras": ["hair"], "shirt": "blue"}, None),
    "sam": ({"extras": ["cap"], "shirt": "red"}, "am_adam"),
    "nadia": ({"extras": ["bun"], "shirt": "purple"}, "af_bella"),
    "mom": ({"extras": ["bun"], "shirt": "green"}, "af_nicole"),
    "teach": ({"extras": ["tie"], "shirt": "grey"}, "bm_george"),
    "kid": ({"extras": ["glasses"], "shirt": "orange"}, None),
    "kid2": ({"extras": ["hair"], "shirt": "teal"}, None),
}
FLOOR = {"yellow": "brown", "tan": "brown", "sky": "green", "green": "brown", "teal": "brown",
         "purple": "dark", "dark": "dark"}
CAMS = [([960, 540, 1.0], [960, 530, 1.08]), ([930, 540, 1.08], [990, 540, 1.0]),
        ([960, 560, 1.12], [960, 540, 1.0]), ([1000, 540, 1.0], [920, 545, 1.06])]
scenes = []


def S(say, cast=(), bg="yellow", ch="Day 1", banner=None, sub=None, props=(), voice=None, whoosh=False):
    items = [{"box": [0, 905, 1920, 175], "color": FLOOR.get(bg, "brown")}]
    for p in props:
        items.append({"prop": p[0], "x": p[1], "y": p[2], "s": p[3] if len(p) > 3 else 0.8})
    for c in cast:
        name, pose, face, x = c[:4]
        look = 1 if x < 960 else -1
        g = dict(C[name][0], pose=pose, face=face, look=look)
        items.append({"guy": g, "x": x, "y": 900, "s": 1.0, "at": 0})
        if len(c) > 4 and c[4]:
            col = c[5] if len(c) > 5 else "green"
            items.append({"text": c[4], "x": x, "y": 470, "size": 52, "color": col, "outline": "white",
                          "at": 0.25, "anim": "pulse"})
    if banner:
        items.append({"text": banner[0], "x": 960, "y": 220 if sub else 250, "size": 100 if not sub else 90,
                      "color": banner[1], "outline": "white", "at": 0.3})
    if sub:
        items.append({"text": sub[0], "x": 960, "y": 340, "size": 110, "color": sub[1], "outline": "white", "at": 0.3})
    a, b = CAMS[len(scenes) % 4]
    s = {"say": say, "items": items, "bg": bg, "whoosh": whoosh, "cam": {"from": a, "to": b}, "chapter": ch}
    if voice:
        s["voice"] = C[voice][1]
    scenes.append(s)


L, Sm, N, M, T = "leo", "sam", "nadia", "mom", "teach"

# ---- Day 1: cafeteria
S("Leo. Saturday. My house. The new game drops at noon, and you are NOT bailing on me again.",
  [(L, "stand", "neutral", 600), (Sm, "point", "grin", 1300)], bg="yellow", voice=Sm, whoosh=True)
S("I was about to say yes when a little green number popped up over Sam's head. Like a game timer.",
  [(L, "stand", "shock", 600), (Sm, "stand", "grin", 1300, "3 DAYS", "green")])
S("Three days. Then I looked around the cafeteria, and everyone I knew had one.",
  [(L, "panic", "shock", 960)], banner=("EVERYONE HAD ONE", "yellow"), bg="purple")
S("Priya from chemistry: forty one days. Marcus from the bus: nine hundred and twelve days.",
  [("kid", "stand", "neutral", 500, "41 DAYS"), ("kid2", "wave", "happy", 1400, "912 DAYS")])
S("People I'd never talked to had nothing at all. Just empty air.",
  [("kid", "stand", "neutral", 600), ("kid2", "stand", "neutral", 1300)], bg="tan")
S("Dude. You're staring at my forehead. Do I have ketchup on it?",
  [(L, "stand", "confused", 600), (Sm, "shrug", "confused", 1300, "3 DAYS")], voice=Sm)
S("Ketchup. Yeah. Right there. I said yes to Saturday and ran to the bathroom.",
  [(L, "run", "worried", 960)], bg="tan")
S("In the mirror, there was nothing over my own head. So the numbers were about me and other people.",
  [(L, "stand", "worried", 960)], banner=("NOTHING OVER ME", "dark"), bg="sky")
S("Every number counted down to one thing. The day that friendship would end.",
  [(L, "think", "worried", 960)], banner=("RULE 1:", "dark"), sub=("IT'S THE LAST DAY", "red"), bg="tan")

# ---- Home
S("Leo, you're home early. Everything okay? You look like you saw a ghost.",
  [(M, "hold", "worried", 1300, "FOREVER", "green"), (L, "stand", "worried", 600)], bg="tan", ch="Home", voice=M,
  props=[("coffee", 1500, 820)])
S("Over Mom's head it didn't say a number. It said FOREVER. In big, calm letters.",
  [(M, "stand", "happy", 1300, "FOREVER", "green"), (L, "stand", "shock", 600)], bg="tan", ch="Home")
S("Same over Grandma on our video call. FOREVER. Same over my little cousin, who bites people.",
  [(L, "hold", "happy", 960)], banner=("FAMILY:", "dark"), sub=("FOREVER", "green"), bg="tan", ch="Home",
  props=[("laptop", 960, 700, 1.0)])
S("That actually matches real research. Oxford scientists followed students who moved away to university.",
  [(L, "present", "neutral", 700)], banner=("OXFORD STUDY", "yellow"), bg="dark", ch="Home",
  props=[("chart", 1350, 650, 1.0)])
S("Friendships lost closeness fast when people stopped seeing each other. Family ties barely moved.",
  [(L, "pointup", "neutral", 700)], banner=("FRIENDS FADE", "red"), sub=("FAMILY STAYS", "green"), bg="dark",
  ch="Home")
S("So family was forever. Friends were on a clock. And Sam, my best friend since second grade, had three days.",
  [(L, "cry", "sad", 960)], banner=("3 DAYS", "red"), bg="purple", ch="Home")
S("Seventy two hours to fix something I didn't even know was broken.",
  [(L, "facepalm", "tired", 960)], bg="purple", ch="Home", props=[("stopwatch", 1400, 650, 1.0)])

# ---- Day 2
S("Next morning I tested it. I bought Sam his favorite chocolate milk. Big friendship move.",
  [(L, "hold", "grin", 600), (Sm, "stand", "happy", 1300, "2 DAYS")], ch="Day 2")
S("Thanks, man. Weird, but thanks. Two days now. The milk did nothing.",
  [(L, "stand", "sad", 600), (Sm, "wave", "happy", 1300, "2 DAYS")], ch="Day 2", voice=Sm)
S("Rule number two. Being nice doesn't change the number. Something bigger does.",
  [(L, "pointup", "worried", 960)], banner=("RULE 2:", "dark"), sub=("NICE ISN'T ENOUGH", "red"), bg="tan",
  ch="Day 2")
S("In chemistry, the new girl, Nadia, got put at my table. Over her head: two thousand one hundred and ninety days.",
  [(L, "stand", "shock", 600), (N, "wave", "happy", 1300, "2,190 DAYS")], bg="green", ch="Day 2")
S("Six years. With a girl I had literally never spoken to. My brain did not know what to do with that.",
  [(L, "shrug", "confused", 600), (N, "stand", "neutral", 1300, "2,190 DAYS")], bg="green", ch="Day 2")
S("You're Leo, right? You sit with the guy in the red cap. You two are always laughing.",
  [(L, "stand", "neutral", 600), (N, "point", "happy", 1300, "2,190 DAYS")], bg="green", ch="Day 2", voice=N)
S("We were. Lately he's been weird. Leaving early. Not answering texts.",
  [(L, "shrug", "sad", 600), (N, "think", "neutral", 1300)], bg="green", ch="Day 2")
S("Maybe ask him, instead of guessing? People usually tell you if you ask the right way.",
  [(L, "stand", "neutral", 600), (N, "present", "neutral", 1300, "2,190 DAYS")], bg="green", ch="Day 2", voice=N)
S("Ask him. Genius. Obvious. Terrifying.",
  [(L, "facepalm", "tired", 960)], banner=("JUST ASK", "yellow"), bg="purple", ch="Day 2")

# ---- Day 2 evening: the overheard call
S("After practice I went to find Sam behind the gym. He was on the phone, and he didn't see me.",
  [(L, "stand", "neutral", 500), (Sm, "hold", "worried", 1400, "2 DAYS")], bg="sky", ch="The call",
  props=[("phone", 1520, 640, 0.6)])
S("No, I'm not telling Leo. He'd make it a whole thing. It's easier if he finds out after.",
  [(Sm, "hold", "worried", 1300, "2 DAYS")], bg="sky", ch="The call", voice=Sm, props=[("phone", 1420, 640, 0.6)])
S("Finds out after. After what? I walked away before he turned around.",
  [(L, "run", "sad", 960)], bg="purple", ch="The call")
S("That night I made a list of every reason my best friend could be dumping me.",
  [(L, "type", "worried", 960)], bg="dark", ch="The call", props=[("clipboard", 1400, 650, 1.0)])
S("New friends. I'm boring. He's tired of carrying me in every game. The list was long.",
  [(L, "think", "sad", 700)], banner=("REASONS", "red"), sub=("TOO MANY", "yellow"), bg="dark", ch="The call")
S("Here's the thing nobody tells you. Friendships don't usually end with a fight.",
  [(L, "pointup", "neutral", 960)], bg="tan", ch="The call")
S("Researchers who study this say most of them just drift. Less contact, then less, then none.",
  [(L, "present", "neutral", 700)], banner=("MOST FRIENDSHIPS", "dark"), sub=("JUST DRIFT", "red"), bg="tan",
  ch="The call", props=[("arrowdown", 1350, 650, 1.0)])
S("And I was about to let ours drift on purpose. Because I was scared of one question.",
  [(L, "cry", "sad", 960)], bg="purple", ch="The call")

# ---- Day 3
S("Day three. One day left. I woke up angry, which is a bad way to wake up.",
  [(L, "fist", "worried", 960)], banner=("1 DAY", "red"), bg="sky", ch="Day 3", whoosh=True,
  props=[("calendar", 1450, 650, 1.0)])
S("At lunch Sam sat down like nothing was happening. Over his head: ONE DAY.",
  [(L, "stand", "sad", 600), (Sm, "wave", "grin", 1300, "1 DAY", "red")], ch="Day 3")
S("So Saturday is still on? I'm bringing the snacks this time. The good ones.",
  [(L, "stand", "worried", 600), (Sm, "point", "happy", 1300, "1 DAY", "red")], ch="Day 3", voice=Sm)
S("And instead of asking him, I exploded.",
  [(L, "fist", "scream", 960)], banner=("BAD IDEA", "red"), bg="purple", ch="Day 3")
S("Why don't you just say it? You don't want to be friends. I heard you behind the gym.",
  [(L, "point", "scream", 600), (Sm, "stand", "shock", 1300, "1 DAY", "red")], ch="Day 3")
S("Leo, that's not, you don't get it.",
  [(L, "fist", "worried", 600), (Sm, "shrug", "worried", 1300, "1 DAY", "red")], ch="Day 3", voice=Sm)
S("Then explain it! Oh wait, you'd rather I find out after.",
  [(L, "point", "scream", 600), (Sm, "stand", "sad", 1300, "1 DAY", "red")], ch="Day 3")
S("The whole cafeteria went quiet. Sam picked up his tray and left.",
  [(Sm, "run", "sad", 1400), ("kid", "stand", "shock", 500), ("kid2", "stand", "shock", 800)], ch="Day 3")
S("And the number over his head, as he walked away, flipped from ONE DAY to something worse.",
  [(Sm, "stand", "sad", 1300, "0 DAYS", "red"), (L, "stand", "shock", 500)], bg="dark", ch="Day 3")
S("Zero.",
  [(L, "stand", "shock", 960)], banner=("0", "red"), bg="dark", ch="Day 3", whoosh=True)
S("I had done it myself. The thing I was trying to stop, I caused in about forty seconds.",
  [(L, "cry", "cry", 960)], bg="purple", ch="Day 3")

# ---- The truth
S("That evening Nadia found me on the bleachers. Her six years were still there, which felt rude.",
  [(L, "stand", "sad", 600), (N, "stand", "worried", 1300, "2,190 DAYS")], bg="sky", ch="The truth")
S("You know Sam's family is moving, right? To Denver. His dad got a job. They leave tomorrow morning.",
  [(L, "stand", "shock", 600), (N, "present", "worried", 1300)], bg="sky", ch="The truth", voice=N)
S("Moving. Not new friends. Not boring. Moving.",
  [(L, "facepalm", "shock", 960)], banner=("HE'S MOVING", "yellow"), bg="purple", ch="The truth")
S("He told our coach he didn't want you to know until after. He said goodbyes make you cry.",
  [(L, "stand", "sad", 600), (N, "shrug", "sad", 1300)], bg="sky", ch="The truth", voice=N)
S("Which was true. I cried at the end of every dog movie. He knew that about me.",
  [(L, "cry", "cry", 960)], bg="purple", ch="The truth")
S("So the timer wasn't about Denver. Denver is just a city. The timer was about what I did next.",
  [(L, "think", "worried", 960)], banner=("RULE 3:", "dark"), sub=("DISTANCE ISN'T THE END", "green"), bg="tan",
  ch="The truth")
S("Silence is.",
  [(L, "stand", "neutral", 960)], banner=("SILENCE IS", "red"), bg="dark", ch="The truth")

# ---- Night: the plan
S("I had one night. And I knew one weird fact that suddenly mattered a lot.",
  [(L, "pointup", "neutral", 960)], bg="dark", ch="The plan")
S("A University of Kansas study tried to measure how long it takes to build a friendship.",
  [(L, "present", "neutral", 700)], banner=("HOW LONG?", "yellow"), bg="dark", ch="The plan",
  props=[("magnifier", 1350, 650, 1.0)])
S("About fifty hours together to go from stranger to casual friend. Around two hundred hours for a close one.",
  [(L, "pointup", "neutral", 700)], banner=("50 HOURS", "yellow"), sub=("200+ CLOSE", "green"), bg="dark",
  ch="The plan")
S("Sam and I had way more than two hundred. Nine years of bus rides, sleepovers and terrible video games.",
  [(L, "hold", "happy", 960)], banner=("9 YEARS", "green"), bg="tan", ch="The plan")
S("You don't throw that away over one phone call. I wrote it all down. Every dumb memory.",
  [(L, "type", "happy", 960)], bg="tan", ch="The plan", props=[("envelope", 1400, 650, 1.0)])
S("The time he fell in the pond in third grade. The fort we built that lasted forty minutes.",
  [(L, "type", "grin", 700)], banner=("THE POND", "teal"), sub=("THE FORT", "yellow"), bg="tan", ch="The plan")
S("And at the bottom, the only sentence that mattered. Same time every Sunday, no matter where you live.",
  [(L, "hold", "neutral", 960)], banner=("EVERY SUNDAY", "green"), bg="tan", ch="The plan")

# ---- Moving day
S("Six a.m. A moving truck in front of Sam's house. I ran the whole way, in pajama pants.",
  [(L, "run", "worried", 500)], bg="sky", ch="Moving day", props=[("truck", 1350, 850, 1.0), ("house", 1700, 820, 1.0)],
  whoosh=True)
S("Over his head, still. Zero days. Blinking, like it was waiting.",
  [(Sm, "hold", "sad", 1300, "0 DAYS", "red"), (L, "stand", "worried", 600)], bg="sky", ch="Moving day")
S("Leo? What are you doing here? It's six in the morning.",
  [(Sm, "stand", "shock", 1300, "0 DAYS", "red"), (L, "stand", "tired", 600)], bg="sky", ch="Moving day", voice=Sm)
S("I'm sorry I yelled. I should have asked. I know about Denver.",
  [(L, "stand", "sad", 600), (Sm, "stand", "sad", 1300, "0 DAYS", "red")], bg="sky", ch="Moving day")
S("I didn't tell you because I didn't want it to be real. If you didn't know, it wasn't happening yet.",
  [(Sm, "cry", "sad", 1300), (L, "stand", "sad", 600)], bg="sky", ch="Moving day", voice=Sm)
S("I handed him the letter. He read it right there, next to a box that said KITCHEN STUFF.",
  [(L, "hold", "neutral", 600), (Sm, "hold", "sad", 1300, "0 DAYS", "red")], bg="sky", ch="Moving day",
  props=[("envelope", 1300, 640, 0.6)])
S("He laughed at the pond part. He cried at the fort part. So did I. Dog movie rules.",
  [(L, "cry", "happy", 600), (Sm, "cry", "happy", 1300)], bg="sky", ch="Moving day")
S("Every Sunday? Even when I'm two time zones away and you're bad at math?",
  [(Sm, "point", "grin", 1300), (L, "stand", "happy", 600)], bg="sky", ch="Moving day", voice=Sm)
S("Every Sunday. I'll do the time zone math. Badly.",
  [(L, "fist", "grin", 600), (Sm, "stand", "happy", 1300)], bg="sky", ch="Moving day")
S("And the zero over his head flickered, and started counting. Not down. Up.",
  [(Sm, "stand", "happy", 1300, "1 DAY...", "green"), (L, "stand", "shock", 600)], bg="dark", ch="Moving day")
S("Then the numbers spun so fast I couldn't read them, and stopped on one word.",
  [(Sm, "stand", "happy", 1300, "FOREVER", "green"), (L, "stand", "happy", 600)], bg="dark", ch="Moving day")
S("Forever. Like Mom. Like Grandma. Like family.",
  [(L, "cry", "happy", 960)], banner=("FOREVER", "green"), bg="purple", ch="Moving day", whoosh=True)

# ---- One year later
S("One year later, Sam lives in Denver. We have missed exactly two Sundays. Both were his fault.",
  [(L, "type", "happy", 700)], bg="tan", ch="One year later", props=[("laptop", 1300, 700, 1.0)])
S("You said Sunday at seven. It's seven fifteen. The timer over my head is dropping, man.",
  [(Sm, "point", "grin", 1300, "FOREVER", "green"), (L, "shrug", "grin", 600)], bg="tan", ch="One year later",
  voice=Sm)
S("I told him about the timers eventually. He believed me, which says a lot about our friendship.",
  [(L, "present", "happy", 960)], bg="tan", ch="One year later")
S("Nadia still has her six years, by the way. Now at about five years and three hundred days.",
  [(L, "stand", "happy", 600), (N, "wave", "happy", 1300, "2,105 DAYS")], bg="green", ch="One year later")
S("I used to think that was sad. A friendship with an ending, already written.",
  [(L, "think", "neutral", 600), (N, "stand", "happy", 1300, "2,105 DAYS")], bg="green", ch="One year later")
S("Then I figured it out. Every timer I've ever seen went up when somebody reached out, and down when they went quiet.",
  [(L, "pointup", "neutral", 960)], banner=("REACH OUT", "green"), sub=("OR GO QUIET", "red"), bg="tan",
  ch="One year later")
S("So it isn't a prophecy. It's a to-do list.",
  [(L, "hold", "grin", 960)], banner=("A TO-DO LIST", "yellow"), bg="dark", ch="One year later")
S("Hey Leo. You're doing the forehead stare again. Is it ketchup?",
  [(N, "point", "grin", 1300, "2,105 DAYS"), (L, "stand", "grin", 600)], bg="green", ch="One year later", voice=N)
S("Ketchup. Right there. Do you want to grab food after school? Like, every Thursday?",
  [(L, "wave", "happy", 600), (N, "stand", "happy", 1300, "2,105 DAYS")], bg="green", ch="One year later")
S("And her number shivered a little. I'm not telling you which way. I'm still finding out.",
  [(N, "stand", "happy", 1300, "???", "yellow"), (L, "stand", "grin", 600)], bg="dark", ch="One year later")
S("If you could see the timer over your best friend's head right now, what would it say?",
  [(L, "present", "neutral", 960)], banner=("WHAT WOULD", "dark"), sub=("YOURS SAY?", "yellow"), bg="tan",
  ch="One year later")
S("Maybe don't wait to find out. Text them. It takes ten seconds. Silence takes years.",
  [(L, "hold", "happy", 960)], banner=("TEXT THEM", "green"), bg="tan", ch="One year later",
  props=[("phone", 1350, 640, 0.8)])

words = sum(len(s["say"].split()) for s in scenes)
# Short 2 starts at the 'Zero.' reveal: estimate ~2.45 words/s + 0.35 s per scene gap
t = 0.0
z = 0.0
for s in scenes:
    if s["say"].startswith("And the number over his head, as he walked"):
        z = t
    t += len(s["say"].split()) / 2.45 + 0.35
ep = {
    "id": "ep033",
    "title": "What If You Could See Friendship Timers?",
    "voice": "am_michael",
    "speed": 1.0,
    "hook": "A green number popped up over my best friend's head. Three days until our friendship ended.",
    "description": ("Leo is sixteen when green numbers appear over the heads of everyone he knows: how many days until "
                    "each friendship ends. His mom says FOREVER. His best friend Sam says three days. A new girl he has "
                    "never spoken to says six years. An original animated story about friendship, moving away and "
                    "the one thing that actually ends friendships.\n\nFacts in the story: Oxford research on how "
                    "friendships lose closeness without contact while family ties hold; University of Kansas research "
                    "(Jeffrey Hall, 2018) on the hours it takes to build a friendship (~50 casual, 200+ close).\n\n"
                    "What would the timer over your best friend's head say?\n\n#whatif #story #animation"),
    "tags": ["what if", "what if you could see friendship timers", "friendship timer", "animated story",
             "2d animation", "story time", "high school story", "superpower story", "life lesson", "best friend",
             "moving away", "friendship", "the doodle desk"],
    "thumbnail": {"bg": "dark", "text": "3 DAYS|LEFT?", "size": 150, "color": "yellow",
                  "guy": {"pose": "panic", "face": "shock", "look": -1, "extras": ["cap"], "shirt": "red"},
                  "guy_x": 1450, "guy_y": 1250, "guy_s": 2.2,
                  "items": [{"text": "3 DAYS", "x": 1450, "y": 190, "size": 120, "color": "green",
                             "outline": "white"}]},
    "scenes": scenes,
    "shorts": [{"start": 0, "dur": 32, "top": "A timer appeared over my best friend", "title":
                "My Best Friend Had 3 Days Left"},
               {"start": int(z), "dur": 34, "top": "I broke our friendship in 40 seconds", "title":
                "His Friendship Timer Hit Zero"}],
    "_written_by": "daily watchdog 2026-12-14 (cloud/queue/doodle would be empty after ep032; no long for 12-15 23:45)",
}
json.dump(ep, open(OUT, "w"), ensure_ascii=False, indent=1)
print("scenes", len(scenes), "words", words, "est min", round(t / 60, 1), "short2", int(z))
