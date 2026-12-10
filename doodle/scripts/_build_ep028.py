"""ep028 — What If You Never Had to Sleep?  (watchdog queue refill 2026-12-10: cloud/queue/doodle empty since 11-22,
the local 'doodle-yozuvchi' writer stopped). First-person What If story, STYLE.md 2026-11-15 rules (8-12 min,
chapters escalate in time, rule fires in the first 10 s, 3-5 checked facts, emotional twist).
Writes the worker job to cloud/queue/doodle/ep028.json.  Run: python3 doodle/scripts/_build_ep028.py
"""
import json, os, random

random.seed(28)
CH = {  # speaker -> (voice, guy look)
    "jay": ("am_adam", {"extras": ["cap"], "shirt": "green"}),
    "mom": ("af_nicole", {"extras": ["bun"], "shirt": "orange"}),
    "ines": ("af_bella", {"extras": ["hair"], "shirt": "purple"}),
    "prof": (None, {"extras": ["glasses"], "shirt": "grey"}),
}
ME = {"extras": ["hair"], "shirt": "blue"}
BGS = {"room": "navy", "campus": "yellow", "city": "teal", "bakery": "tan", "home": "sky", "drama": "purple", "bad": "dark"}
SETS = {
    "room": [{"prop": "desk", "x": 260, "y": 900, "s": 0.85}, {"prop": "laptop", "x": 1700, "y": 780, "s": 0.7}],
    "campus": [{"prop": "chalkboard", "x": 300, "y": 640, "s": 0.9}, {"prop": "backpack", "x": 1720, "y": 900, "s": 0.8}],
    "city": [{"prop": "building", "x": 260, "y": 900, "s": 0.9}, {"prop": "sign", "x": 1700, "y": 900, "s": 0.8}],
    "bakery": [{"prop": "bread", "x": 260, "y": 860, "s": 0.9}, {"prop": "coffee", "x": 1700, "y": 860, "s": 0.8}],
    "home": [{"prop": "house", "x": 230, "y": 900, "s": 0.9}, {"prop": "sun", "x": 1680, "y": 200, "s": 0.7}],
    "drama": [],
    "bad": [],
}
CAMS = [((960, 540, 1.0), (960, 540, 1.07)), ((930, 540, 1.07), (990, 530, 1.0)), ((990, 550, 1.0), (930, 525, 1.06)),
        ((960, 565, 1.13), (960, 540, 1.0)), ((890, 540, 1.0), (1030, 540, 1.05))]
FACES = {"sad", "shock", "happy", "angry", "worried", "confused", "grin", "neutral", "cry", "tired", "smug", "scream"}
POSES = ["stand", "point", "shrug", "hips", "think", "wave", "present", "hold"]

scenes = []
place = "room"
chapter = None


def guy(who, face="neutral", pose=None, x=1150, look=-1, s=1.0, at=0, label=None):
    if face not in FACES:
        face = "neutral"
    g = dict(ME if who == "me" else CH[who][1])
    g.update(pose=pose or random.choice(POSES), face=face, look=look)
    if label:
        g["label"] = label
    return {"guy": g, "x": x, "y": 900, "s": s, "at": at}


def num(a, b, x=1150, y=320, at=0.35, size=130, dur=1.6, color="blue", anim=None):
    """the ability: a glowing blue 'times missed' counter above a head"""
    d = {"count": [a, b], "fmt": "{:,.0f}", "x": x, "y": y, "size": size, "color": color, "outline": "white",
         "dur": dur, "at": at}
    if anim:
        d["anim"] = anim
    return d


def sc(say, items, who=None, cam=None, **kw):
    d = {"say": say, "items": [dict(i) for i in SETS[place]] + list(items), "bg": BGS[place], "whoosh": False}
    a, b = cam or random.choice(CAMS)
    d["cam"] = {"from": list(a), "to": list(b)}
    if who and who in CH and CH[who][0]:
        d["voice"] = CH[who][0]
    if chapter:
        d["chapter"] = chapter
    d.update(kw)
    scenes.append(d)


def talk(who, line, face="neutral", other=None, extra=(), pose=None):
    """a character speaks: speaker right (or left if it's me), optional listener opposite"""
    it = [guy(who, face, pose=pose, x=1150 if who != "me" else 760, look=-1 if who != "me" else 1)]
    if other:
        it.append(guy(other[0], other[1], x=650 if who != "me" else 1250, look=1 if who != "me" else -1, at=0.15))
    it += list(extra)
    sc(line, it, who=who)


def call(who, line, face="neutral", extra=(), narr=False):
    """a video call: the other person inside a phone-screen frame, me holding the phone (narr=True: narrator speaks)"""
    it = [{"box": [930, 150, 820, 780], "color": "white", "at": 0},
          {"text": "VIDEO CALL", "x": 1340, "y": 200, "size": 44, "color": "grey", "at": 0},
          guy(who, face, x=1340, look=-1, s=0.85), guy("me", "neutral", pose="hold", x=480, look=1, at=0.1)]
    sc(line, it + list(extra), who=None if narr else who)


def text_msg(line, msg, who=None, color="white", tcolor="dark"):
    """a text message on screen"""
    sc(line, [{"prop": "phone", "x": 420, "y": 820, "s": 1.6},
              {"box": [760, 330, 1000, 260], "color": color, "at": 0.1},
              {"text": msg, "x": 1260, "y": 470, "size": 58, "color": tcolor, "at": 0.25}], who=who)


def say(line, *items, cam=None, **kw):
    sc(line, list(items), cam=cam, **kw)


def banner(big, line, color="red"):
    sc(line, [{"box": [210, 330, 1500, 300], "color": color, "at": 0},
              {"text": big, "x": 960, "y": 480, "size": 96, "color": "white", "at": 0}], whoosh=True)


def fact(line, big, color="yellow"):
    sc(line, [{"box": [360, 250, 1200, 380], "color": "dark", "at": 0},
              {"text": big, "x": 960, "y": 440, "size": 120, "color": color, "at": 0.15}], whoosh=True)


def me(line, face="neutral", *extra, pose=None):
    if ":" in face:  # "face:pose" shorthand
        face, pose = face.split(":")
    sc(line, [guy("me", face, pose=pose, x=960, look=1)] + list(extra))


def big(word, color="blue", y=300, at=0.4, size=110, x=960):
    return {"text": word, "x": x, "y": y, "size": size, "color": color, "outline": "white", "at": at}


def clock(t, x=1500, y=300, color="white", at=0.2, size=120):
    return {"text": t, "x": x, "y": y, "size": size, "color": color, "outline": "dark", "at": at}


# =============== COLD OPEN (rule fires in the first 10 s) ===============
place = "room"
talk("jay", "Dude. It's four in the morning. Why is your lamp still on?", "tired", ("me", "grin"))
say("Because last night, I stopped needing sleep. Not less sleep. None. Zero.",
    guy("me", "grin", x=760, look=1, pose="present"), clock("4:00 AM", 1350, 300), big("0 HOURS", "yellow", 520, 0.5, 120, 1350))
talk("me", "I'm not tired, Jay. Like, at all. I feel like it's ten in the morning.", "happy", ("jay", "confused"))
talk("jay", "That's called caffeine. Go to bed. Some of us have an eight a.m.", "angry", ("me", "grin"), pose="facepalm")
say("He rolled over and was snoring in about nine seconds. I sat there, wide awake, grinning at the ceiling like an idiot.",
    guy("jay", "tired", x=1300, pose="stand", look=-1), {"text": "Z z z", "x": 1300, "y": 330, "size": 80, "color": "grey", "at": 0.3, "anim": "bob"},
    guy("me", "grin", x=600, look=1, pose="hold"))
me("I'm Sam. I'm nineteen, a college freshman, and I'd just been handed eight free hours. Every single day.", "grin:hips",
   big("+8 HOURS", "yellow", 280, 0.4, 130))

# =============== NIGHT 1 ===============
chapter = "Night 1"
say("The first night I just watched the clock, waiting for the crash. One o'clock. Three. Five. Nothing. My eyes didn't even sting.",
    guy("me", "neutral", x=700, look=1, pose="think"), {"prop": "stopwatch", "x": 1350, "y": 650, "s": 1.1, "anim": "shake"},
    clock("5:00 AM", 1350, 280))
fact("Here's why that was scary. In 1964, a seventeen-year-old named Randy Gardner stayed awake for about two hundred and sixty-four hours. Eleven days.",
     "264 HOURS")
fact("By the end he was moody, forgetting words, even seeing things that weren't there. Real people fall apart without sleep.",
     "11 DAYS", "orange")
me("But I wasn't falling apart. I felt amazing. So I did what any reasonable person would do.", "smug:point")
banner("I GOT TO WORK", "I got to work.", "navy")

# =============== WEEK 1 ===============
chapter = "Week 1"
say("Midnight to eight a.m. became my secret shift. I finished every assignment for the month. In one week.",
    guy("me", "grin", x=760, look=1, pose="type"), {"prop": "clipboard", "x": 1400, "y": 700, "s": 1.0},
    big("DONE", "green", 330, 0.5, 120, 1400))
say("I taught myself guitar off videos. Badly, but quietly. I read four books. I cleaned the whole dorm room, including the mystery corner.",
    guy("me", "happy", x=960, look=1, pose="hold"), {"text": "4 BOOKS", "x": 500, "y": 300, "size": 80, "color": "yellow", "outline": "dark", "at": 0.3},
    {"text": "GUITAR", "x": 1420, "y": 300, "size": 80, "color": "sky", "outline": "dark", "at": 0.6})
talk("jay", "Did you... alphabetize my snacks?", "shock", ("me", "smug"), pose="present")
talk("me", "You're welcome.", "smug", ("jay", "shock"))
place = "campus"
say("In class I was the guy who had read everything. Professor Lane started calling on me just to watch the other kids sigh.",
    guy("prof", "happy", x=1250, pose="point", look=-1), guy("me", "grin", x=650, look=1, pose="pointup"),
    {"text": "A+", "x": 1250, "y": 320, "size": 140, "color": "green", "outline": "white", "at": 0.5})
fact("Fifty-six extra hours a week. That's more than a full-time job, every week, for free.", "56 H/WEEK", "green")
fact("And most people need that sleep badly. The CDC says adults need seven or more hours a night, and about a third of American adults don't get it.",
     "1 IN 3", "orange")
me("I felt sorry for them. Honestly. Look at all that time they were wasting with their eyes closed.", "smug:shrug")

# =============== WEEK 2 ===============
chapter = "Week 2"
place = "room"
say("Week two, I got ambitious. I made a spreadsheet of my nights. Midnight, physics. One a.m., Spanish. Two a.m., push-ups. Three a.m., learn to juggle.",
    guy("me", "grin", x=700, look=1, pose="type"), {"prop": "chart", "x": 1400, "y": 650, "s": 1.1},
    {"text": "PLAN", "x": 1400, "y": 300, "size": 100, "color": "yellow", "outline": "dark", "at": 0.4})
say("I dropped exactly one hundred and forty juggling balls. Jay counted. From bed. Because I kept waking him up.",
    guy("jay", "angry", x=1300, pose="facepalm", look=-1), guy("me", "grin", x=650, look=1, pose="pointup"),
    {"text": "140", "x": 1300, "y": 300, "size": 130, "color": "red", "outline": "white", "at": 0.4})
talk("jay", "New rule. After midnight you're a ghost. No noise. No juggling. No guitar. Ghost.", "angry", ("me", "sad"), pose="point")
talk("me", "Ghosts can still read, right?", "smug", ("jay", "angry"))
place = "campus"
say("Everyone kept asking how I looked so awake. I told them it was green tea. Three people switched to green tea. I felt a little bad about that.",
    guy("me", "smug", x=960, look=1, pose="shrug"), {"text": "GREEN TEA?", "x": 960, "y": 290, "size": 100, "color": "green", "outline": "white", "at": 0.4})
me("But here's the thing nobody tells you about having extra time. You run out of people before you run out of hours.", "neutral",
   {"prop": "stopwatch", "x": 1500, "y": 650, "s": 0.9, "at": 0.3})

# =============== NIGHT 9 ===============
chapter = "Night 9"
place = "city"
say("Around night nine, I ran out of things to do inside. So I went for a walk at two a.m.",
    guy("me", "neutral", x=700, look=1, pose="run"), clock("2:00 AM", 1400, 300, "sky"))
say("The city at two a.m. is a different planet. Traffic lights changing for nobody. Every window dark.",
    {"prop": "building", "x": 960, "y": 900, "s": 1.3}, {"text": "...", "x": 960, "y": 300, "size": 120, "color": "grey", "at": 0.4},
    guy("me", "neutral", x=1500, look=-1, s=0.7))
me("It's weird. You think free time is the dream. But it's only fun when there's somebody to spend it with.", "sad")
place = "bakery"
say("Then I smelled bread. On the corner, one shop was lit up. A tiny bakery, with flour on the windows.",
    guy("me", "confused", x=600, look=1), {"prop": "bread", "x": 1300, "y": 760, "s": 1.4, "anim": "bob"},
    {"text": "OPEN", "x": 1300, "y": 330, "size": 100, "color": "yellow", "outline": "dark", "at": 0.4})
talk("ines", "We're not open till five. But you look lost. Coffee?", "smug", ("me", "neutral"), pose="hold")
say("Her name was Ines. She worked the night shift, baking for the whole morning rush, and she talked faster than anyone I'd ever met.",
    guy("ines", "happy", x=1150, pose="present", look=-1), guy("me", "happy", x=700, look=1), {"prop": "coffee", "x": 960, "y": 700, "s": 0.8, "at": 0.4})
talk("ines", "So what's your excuse? Insomnia? Heartbreak? Running from the law?", "grin", ("me", "grin"))
talk("me", "I just... don't sleep anymore.", "neutral", ("ines", "smug"))
talk("ines", "Lucky. Then you can knead. Wash your hands.", "grin", ("me", "shock"), pose="point")
me("That's how I got a night job. Unpaid. Payment was croissants and conversation.", "happy",
   {"prop": "bread", "x": 1450, "y": 700, "s": 0.9, "at": 0.3})
say("Every night from two to five, we talked. About her grandmother's recipes. About my mom back home. About why the sky gets dark blue before it gets light.",
    guy("ines", "happy", x=1150, pose="hold"), guy("me", "happy", x=750, look=1, pose="hold"),
    {"text": "2:00 - 5:00", "x": 960, "y": 280, "size": 90, "color": "white", "outline": "dark", "at": 0.4})
me("For the first time since I moved to college, I wasn't lonely. I didn't know yet what was coming.", "happy", pose="stand")

# =============== MONTH 1 ===============
chapter = "Month 1"
place = "room"
say("Then small things started slipping. I'd walk into a room and forget why. I'd read a page and couldn't tell you what was on it.",
    guy("me", "confused", x=960, look=1, pose="think"), big("WHY AM I HERE?", "white", 290, 0.4, 90))
talk("jay", "Sam, you asked me that exact question an hour ago. Word for word.", "worried", ("me", "confused"))
place = "campus"
say("Quiz day. I'd read the chapter three times. I stared at question one and the page in my head was just... blank.",
    guy("me", "shock", x=760, look=1, pose="hold"), {"prop": "clipboard", "x": 1350, "y": 700, "s": 1.2},
    {"text": "?", "x": 1350, "y": 330, "size": 160, "color": "red", "at": 0.5})
talk("prof", "Fifty-two percent, Sam. Everything all right?", "worried", ("me", "sad"))
fact("Here's what I didn't know. While you sleep, your brain replays the day and moves the important parts into long-term memory.",
     "SAVE FILE")
fact("Scientists studying mice in 2013 also found the brain flushes out waste much faster during sleep. Like a cleaning crew that only works at night.",
     "CLEANING CREW", "sky")
me("I'd been skipping both. Every day was being written in pencil. And nothing was ever being saved.", "worried",
   big("NOT SAVED", "red", 280, 0.4, 120))
fact("Even normal people feel this. After seventeen to nineteen hours awake, reaction time can be as bad as someone over the legal alcohol limit in some countries.",
     "17-19 HOURS", "orange")
me("I'd been awake for about seven hundred hours.", "shock", big("700 HOURS", "red", 280, 0.4, 130))

# =============== DAY 40 (the big problem) ===============
chapter = "Day 40"
place = "bakery"
say("On day forty, I walked into the bakery at two a.m. like always. She looked up and smiled.",
    guy("ines", "happy", x=1150, pose="wave"), guy("me", "neutral", x=700, look=1))
talk("ines", "There he is. Did you call her? Your mom? Today's her birthday, you said you'd call first thing.", "happy", ("me", "neutral"))
say("Her birthday.", guy("me", "shock", x=960, look=1, pose="panic"), {"prop": "calendar", "x": 1450, "y": 450, "s": 1.0, "at": 0.2},
    cam=((960, 440, 1.2), (960, 500, 1.04)))
me("I had told Ines about it three nights in a row. I had a reminder. I had a card. And it was gone. The whole day, gone.", "cry:cry",
   big("FORGOT", "red", 280, 0.4, 130))
place = "home"
call("mom", "Hi, sweetheart. No, no, it's fine. I know you're busy with school. I just wanted to hear your voice.", "sad")
talk("me", "Mom, I'm so sorry. Happy birthday. I... I don't know what's happening to me.", "cry", pose="hold")
call("mom", "You sound tired, honey. Are you sleeping?", "worried")
me("I almost laughed. Then I almost cried. Then I did both.", "cry:facepalm")
place = "bakery"
talk("ines", "Sam. What's my grandmother's name? I've told you like ten times.", "worried", ("me", "confused"))
say("I opened my mouth. Nothing came out. Forty nights of conversation, and I couldn't find one of them.",
    guy("me", "sad", x=760, look=1), guy("ines", "sad", x=1200, pose="stand"), {"cross": [960, 330, 120], "at": 0.5})
talk("ines", "Hey. It's okay. But you need to sleep. Like, tonight.", "worried", ("me", "sad"), pose="hold")
talk("me", "I can't. I lie down and my body just... waits. Like a computer that forgot how to turn off.", "sad", ("ines", "worried"))
place = "drama"
banner("THE PROBLEM", "That was the real problem. I didn't have eight extra hours. I had eight hours that were quietly eating all the others.", "red")

# =============== NIGHT 41 (the fix) ===============
chapter = "Night 41"
place = "room"
say("So I tried everything. Warm milk. Boring documentaries. Counting backwards from a thousand. I got to zero. Twice.",
    guy("me", "tired", x=700, look=1, pose="shrug"), {"text": "1000... 0", "x": 1350, "y": 300, "size": 90, "color": "white", "outline": "dark", "at": 0.3})
say("No screens. Dark room. Same time every night. The boring stuff every sleep doctor tells you. Nothing.",
    guy("me", "tired", x=960, look=1), {"prop": "phone", "x": 1500, "y": 760, "s": 1.0, "at": 0.2}, {"cross": [1500, 700, 120], "at": 0.6})
text_msg("At three a.m. my phone buzzed. A voice message. From Ines.", "Ines: voice message 4:12")
call("ines", "Hey. It's me. Don't answer, just lie there. I'm going to tell you about my grandmother. Her name is Rosa. Again.", "happy")
say("She told me how Rosa got up at three every morning for forty years to make bread for a village that never knew her name.",
    guy("ines", "happy", x=1150, pose="hold"), {"prop": "bread", "x": 600, "y": 760, "s": 1.1, "at": 0.3},
    {"text": "ROSA", "x": 1150, "y": 300, "size": 110, "color": "yellow", "outline": "dark", "at": 0.5})
call("ines", "She used to say: the dough has to rest, or the bread comes out hard. People too, Sam. People too.", "smug")
say("And somewhere in the middle of that sentence, for the first time in forty-one days, everything went dark.",
    {"box": [0, 0, 1920, 1080], "color": "dark", "at": 0.5}, guy("me", "tired", x=960, look=1, pose="stand"))
banner("SLEEP", "", "navy")

# =============== MORNING ===============
chapter = "Morning"
say("I woke up at noon. Eleven hours. I missed two classes. Jay was standing over me holding a spoon like a weapon.",
    guy("jay", "shock", x=1150, pose="fist", look=-1), guy("me", "confused", x=700, look=1), clock("12:00 PM", 1150, 300, "yellow"))
talk("jay", "Oh thank God. I was about to poke you. You were snoring. You. Snoring.", "happy", ("me", "grin"))
me("And the craziest part? I remembered. Rosa. Three a.m. Forty years. The dough has to rest.", "happy:pointup",
   big("ROSA", "yellow", 280, 0.4, 130))
say("Slowly, over the next weeks, more came back. Not everything. But the important things. The bakery. The dark blue sky. Her laugh.",
    guy("me", "happy", x=960, look=1), {"text": "SAVED", "x": 960, "y": 280, "size": 120, "color": "green", "outline": "white", "at": 0.4})
place = "home"
call("mom", "You sound different, honey. Like yourself again.", "happy")
talk("me", "I slept, Mom. Like, actually slept. Happy late birthday. I'm coming home this weekend, and I'm bringing bread.", "happy", pose="hold")
call("mom", "Bread?", "confused")
talk("me", "Long story. A good one. I remember all of it.", "grin")

# =============== YEAR 1 ===============
chapter = "Year 1"
place = "bakery"
say("A year later, I sleep eight hours a night. Every night. My grades are fine. Not perfect. Fine.",
    guy("me", "happy", x=760, look=1, pose="hips"), {"text": "8 HOURS", "x": 1350, "y": 300, "size": 110, "color": "green", "outline": "white", "at": 0.3})
say("And once a week, I set an alarm for two a.m., walk to a little bakery, and knead dough next to a girl who talks faster than anyone alive.",
    guy("ines", "happy", x=1150, pose="present"), guy("me", "happy", x=750, look=1, pose="hold"), {"prop": "bread", "x": 960, "y": 760, "s": 1.0, "at": 0.4})
talk("ines", "You know, for a guy who never sleeps, you yawn a lot.", "smug", ("me", "grin"))
talk("me", "I'm making up for lost time.", "grin", ("ines", "happy"))
place = "drama"
say("Here's what I learned. Sleep isn't the time you lose. It's the time that saves everything else.",
    {"box": [360, 300, 1200, 360], "color": "dark"},
    {"text": "SLEEP ISN'T LOST TIME", "x": 960, "y": 420, "size": 70, "color": "white", "at": 0.1},
    {"text": "IT'S THE SAVE BUTTON", "x": 960, "y": 540, "size": 70, "color": "yellow", "at": 0.5}, whoosh=True)
say("You can stay up and get more done. But a day you can't remember is a day you didn't really get to keep.",
    guy("me", "neutral", x=960, look=1, pose="stand"), big("KEEP IT", "teal", 280, 0.4, 120))
place = "room"
me("If you never had to sleep, what would you do with the extra eight hours? Tell me in the comments. Then go to bed.", "grin",
   {"text": "+8 HOURS?", "x": 960, "y": 280, "size": 120, "color": "yellow", "outline": "dark", "at": 0.3}, pose="point")


# =============== JOB ===============
def est_start(idx):
    """rough voice-time estimate (~2.6 spoken words/s + 0.28 s gap per scene)"""
    return sum(len(s["say"].split()) / 2.6 + 0.28 for s in scenes[:idx])


for s in scenes:
    if not s["say"].strip():
        s["say"] = "..."
twist = next(i for i, s in enumerate(scenes) if s["say"].startswith("There he is. Did you call her?"))
job = {
    "id": "ep028",
    "title": "What If You Never Had to Sleep?",
    "voice": "am_michael",
    "speed": 1.0,
    "hook": "I stopped needing sleep. Then I started forgetting.",
    "description": ("Sam, a college freshman, wakes up one day and never needs to sleep again. Eight free hours every "
                    "night: every assignment done, four books read, and a night-shift bakery where he meets Ines. But "
                    "after forty days without sleep, his days stop being saved, and he forgets the one call that "
                    "mattered most. An original animated story about time, memory and the people who stay up with you.\n\n"
                    "Facts in this story: in 1964 Randy Gardner stayed awake for about 264 hours (11 days) and showed "
                    "mood, memory and perception problems; the CDC recommends 7 or more hours of sleep for adults and "
                    "reports that about a third of US adults sleep less; sleep helps the brain consolidate memories; a "
                    "2013 study in mice (Xie et al., Science) found the brain clears waste much faster during sleep; and "
                    "Williamson & Feyer (2000) found 17-19 hours without sleep can impair performance about as much as a "
                    "blood alcohol level of 0.05%.\n\n#whatif #story #animation"),
    "tags": ["what if", "what if you never had to sleep", "never sleep", "no sleep", "sleep deprivation", "randy gardner",
             "animated story", "2d animation", "story time", "college life", "night shift", "life lesson", "the doodle desk"],
    "thumbnail": {"bg": "dark", "text": "0 HOURS|OF SLEEP", "size": 160, "color": "yellow",
                  "guy": {"pose": "panic", "face": "shock", "look": -1, "extras": ["hair"], "shirt": "blue"},
                  "guy_x": 1450, "guy_y": 1250, "guy_s": 2.2,
                  "items": [{"text": "DAY 40", "x": 1450, "y": 170, "size": 180, "color": "red", "outline": "white"}]},
    "scenes": scenes,
    "shorts": [{"start": 0, "dur": 32, "top": "I stopped needing sleep. Forever.", "title": "I Woke Up and Never Needed Sleep Again"},
               {"start": int(est_start(twist)) - 1, "dur": 34, "top": "40 days awake. Then I forgot her birthday.",
                "title": "40 Days Without Sleep Made Me Forget My Mom"}],
}

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(here))
qdir = os.path.join(root, "cloud", "queue", "doodle")
os.makedirs(qdir, exist_ok=True)
out = os.path.join(qdir, job["id"] + ".json")
json.dump(job, open(out, "w"), indent=1, ensure_ascii=False)
words = sum(len(s["say"].split()) for s in scenes)
print(out, len(scenes), "scenes,", words, "words, ~%.1f min est" % (est_start(len(scenes)) / 60),
      "| short2 start ~%ds" % job["shorts"][1]["start"], "| rule at ~%.0fs" % est_start(1))
