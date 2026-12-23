#!/usr/bin/env python3
"""ep036 — What If You Swapped Bodies With Your Dad? (channel watchdog 2026-12-23: cloud/queue/doodle empty after ep035).
Body 'What If' (AVOID.md doodle: no 'see info above people' power until 12-28; not rewind/sleep/past/pencil again).
python3 doodle/scripts/_build_ep036.py  -> cloud/queue/doodle/ep036.json"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "cloud", "queue", "doodle", "ep036.json")

C = {  # character look + voice (the voice follows the PERSON speaking, the look follows the BODY)
    "omar": ({"extras": ["hair"], "shirt": "teal"}, None),          # narrator am_michael
    "dad": ({"extras": ["glasses"], "shirt": "navy"}, "bm_george"),
    "lina": ({"extras": ["bun"], "shirt": "pink"}, "af_bella"),
    "boss": ({"extras": ["tie"], "shirt": "grey"}, "am_adam"),
    "teach": ({"extras": ["bun"], "shirt": "purple"}, "af_nicole"),
    "jay": ({"extras": ["cap"], "shirt": "red"}, "am_puck"),
    "kid": ({"extras": ["hair"], "shirt": "orange"}, None),
}
FLOOR = {"yellow": "brown", "tan": "brown", "sky": "green", "green": "brown", "teal": "brown", "orange": "brown",
         "purple": "dark", "dark": "dark", "navy": "grey", "grey": "dark", "red": "dark", "paper": "brown"}
CAMS = [([960, 540, 1.0], [960, 530, 1.08]), ([930, 540, 1.08], [990, 540, 1.0]),
        ([960, 560, 1.12], [960, 540, 1.0]), ([1000, 540, 1.0], [920, 545, 1.06])]
scenes = []


def S(say, cast=(), bg="yellow", ch="Midnight", banner=None, sub=None, props=(), voice=None, whoosh=False):
    items = [{"box": [0, 905, 1920, 175], "color": FLOOR.get(bg, "brown")}]
    for p in props:
        items.append({"prop": p[0], "x": p[1], "y": p[2], "s": p[3] if len(p) > 3 else 0.8})
    for c in cast:
        name, pose, face, x = c[:4]
        look = 1 if x < 960 else -1
        g = dict(C[name][0], pose=pose, face=face, look=look)
        items.append({"guy": g, "x": x, "y": 900, "s": 0.75 if name == "lina" else 1.0, "at": 0})
        if len(c) > 4 and c[4]:
            items.append({"text": c[4], "x": x, "y": 470, "size": 52, "color": c[5] if len(c) > 5 else "yellow",
                          "outline": "white", "at": 0.25, "anim": "pulse"})
    if banner:
        items.append({"text": banner[0], "x": 960, "y": 220 if sub else 250, "size": 90 if sub else 100,
                      "color": banner[1], "outline": "white", "at": 0.3})
    if sub:
        items.append({"text": sub[0], "x": 960, "y": 340, "size": 110, "color": sub[1], "outline": "white", "at": 0.3})
    a, b = CAMS[len(scenes) % 4]
    s = {"say": say, "items": items, "bg": bg, "whoosh": whoosh, "cam": {"from": a, "to": b}, "chapter": ch}
    if voice:
        s["voice"] = C[voice][1]
    scenes.append(s)


O, D, Li, B, T, J = "omar", "dad", "lina", "boss", "teach", "jay"
# Labels over heads show WHO is inside which body (the body look stays the body's own)
IN_D = "(OMAR)"   # Omar inside Dad's body
IN_O = "(DAD)"    # Dad inside Omar's body

# ---- Midnight: the fight
S("You don't get to tell me what I want to be. You're never even here!",
  [(O, "point", "angry", 600), (D, "stand", "tired", 1300)], bg="navy", voice=None, whoosh=True)
S("That was me. Omar. Fifteen. Yelling at my dad in the kitchen at eleven fifty nine at night.",
  [(O, "point", "angry", 600), (D, "stand", "tired", 1300)], bg="navy", banner=("11:59 PM", "yellow"))
S("I work so you can have a choice, Omar. And your choice is drawing cartoons instead of studying?",
  [(O, "stand", "angry", 600), (D, "point", "angry", 1300)], bg="navy", voice=D)
S("He'd found my sketchbook. The one with the comic I'd been drawing for a year. He'd found it under my math book.",
  [(O, "stand", "worried", 960)], bg="navy", props=[("clipboard", 1450, 640, 0.8)])
S("Dad worked at Kemal's Garage all day, then drove a night delivery van. I saw him for about ten minutes a day.",
  [(D, "tired", "tired", 960)], bg="navy", props=[("truck", 1500, 760, 0.9)], banner=("2 JOBS", "red"))
S("On the table was his old wristwatch. The one that stopped years ago. He never fixed it. He never threw it away.",
  [(O, "stand", "neutral", 600), (D, "stand", "tired", 1300)], bg="navy", props=[("stopwatch", 960, 700, 0.7)])
S("We both grabbed it at the same time. I don't even remember why. I think I wanted to throw it.",
  [(O, "fist", "angry", 700), (D, "fist", "angry", 1220)], bg="navy", props=[("stopwatch", 960, 600, 0.7)])
S("I wish you had to live my life for one day, I said. Just one day.",
  [(O, "point", "angry", 600), (D, "stand", "angry", 1300)], bg="navy")
S("And I wish you had to live mine, he said.",
  [(O, "stand", "angry", 600), (D, "point", "angry", 1300)], bg="navy", voice=D)
S("The watch ticked. Once. For the first time in eight years. Then the kitchen went white.",
  [(O, "panic", "shock", 600), (D, "panic", "shock", 1300)], bg="paper", banner=("TICK", "dark"), whoosh=True,
  props=[("stopwatch", 960, 620, 0.9)])

# ---- Day 1 morning
S("I woke up on the couch with a sore back, a scratchy chin and feet that were way too big.",
  [(D, "tired", "confused", 960, IN_D)], bg="tan", ch="Day 1", whoosh=True)
S("My hands were huge. They had grease under the nails. There was a wedding ring on one finger.",
  [(D, "hold", "shock", 960, IN_D)], bg="tan", ch="Day 1", banner=("NOT MY HANDS", "red"))
S("I ran to the bathroom mirror. My dad's face looked back at me. With my exact expression of panic.",
  [(D, "panic", "scream", 960, IN_D)], bg="sky", ch="Day 1")
S("Then someone screamed in my bedroom. In my voice. Which was very weird to hear from the outside.",
  [(D, "stand", "shock", 600, IN_D)], bg="tan", ch="Day 1", banner=("AAAAH!", "purple"))
S("Omar? Is that you in there? Why am I so skinny? Why does my neck hurt? Is this your posture?",
  [(D, "stand", "shock", 600, IN_D), (O, "panic", "shock", 1300, IN_O)], bg="tan", ch="Day 1", voice=D)
S("My body was standing in my doorway. With my dad inside it. Holding the watch.",
  [(D, "stand", "shock", 600, IN_D), (O, "hold", "worried", 1300, IN_O)], bg="tan", ch="Day 1",
  props=[("stopwatch", 1450, 700, 0.5)])
S("We swapped, I said. With his deep voice. The watch swapped us.",
  [(D, "point", "panic", 600, IN_D), (O, "stand", "shock", 1300, IN_O)], bg="tan", ch="Day 1",
  banner=("WE SWAPPED", "yellow"))
S("The watch had stopped again. Both hands pointed at midnight.",
  [(O, "hold", "worried", 960, IN_O)], bg="tan", ch="Day 1", props=[("stopwatch", 960, 560, 0.9)])
S("Okay. Okay. We just grab it again and wish it back. Together. Ready?",
  [(D, "fist", "worried", 600, IN_D), (O, "fist", "worried", 1300, IN_O)], bg="tan", ch="Day 1", voice=D)
S("We grabbed it. We wished. We wished so hard my dad's face turned red. Nothing happened.",
  [(D, "fist", "angry", 700, IN_D), (O, "fist", "angry", 1220, IN_O)], bg="tan", ch="Day 1",
  banner=("NOTHING", "red"))
S("Then my little sister Lina walked in, eating cereal out of the box.",
  [(Li, "hold", "neutral", 960)], bg="yellow", ch="Day 1", props=[("cart", 1500, 820, 0.4)])
S("Dad, why are you hiding behind the door? And Omar, why are you wearing Dad's slippers?",
  [(Li, "point", "confused", 960), (D, "shrug", "worried", 1450, IN_D)], bg="yellow", ch="Day 1", voice=Li)
S("Lina was eight. She noticed everything. We had to act normal. We were terrible at it.",
  [(Li, "hips", "smug", 600), (D, "stand", "worried", 1300, IN_D)], bg="yellow", ch="Day 1")
S("Rule one, Dad whispered. You go to the garage and be me. I go to school and be you. Until tonight.",
  [(O, "pointup", "worried", 1300, IN_O), (D, "stand", "worried", 600, IN_D)], bg="tan", ch="Day 1", voice=D,
  banner=("RULE 1:", "dark"), sub=("BE EACH OTHER", "purple"))
S("I can't fix cars, I said. And you can't pass a biology test. We are both going to fail.",
  [(D, "shrug", "worried", 600, IN_D), (O, "facepalm", "tired", 1300, IN_O)], bg="tan", ch="Day 1")

# ---- The garage
S("Kemal's Garage smelled like oil and burnt coffee. A radio played songs older than me.",
  [(D, "stand", "worried", 960, IN_D)], bg="orange", ch="The Garage", props=[("car", 1450, 800, 1.0)],
  whoosh=True)
S("Karim! You're late. You are never late. Mrs. Doyle's car, the brakes, she needs it by noon.",
  [(B, "point", "angry", 1300), (D, "stand", "shock", 600, IN_D)], bg="orange", ch="The Garage", voice=B)
S("Mr. Kemal was the boss. He had a mustache like a broom and he did not smile.",
  [(B, "hips", "angry", 960)], bg="orange", ch="The Garage")
S("I looked at the car. The car looked at me. I had no idea which end the brakes were on.",
  [(D, "think", "confused", 600, IN_D)], bg="orange", ch="The Garage", props=[("car", 1350, 800, 1.0)],
  banner=("WHERE ARE THE BRAKES?", "red"))
S("So I did what any fifteen year old would do. I hid in the bathroom and watched a video.",
  [(D, "hold", "worried", 960, IN_D)], bg="sky", ch="The Garage", props=[("phone", 1350, 640, 0.8)])
S("The phone buzzed. A message from my own number. Don't touch anything. I'll text you every step. Dad.",
  [(D, "hold", "shock", 960, IN_D)], bg="sky", ch="The Garage", props=[("phone", 1350, 640, 0.8)],
  banner=("DON'T TOUCH ANYTHING", "purple"))
S("Lift the car. Wheel off. Look for the thin metal plates. Those are the brake pads. If they're thin, replace them.",
  [(D, "type", "neutral", 960, IN_D)], bg="orange", ch="The Garage", props=[("car", 1450, 800, 1.0)])
S("For three hours my dad taught me brakes from a biology classroom, one text at a time.",
  [(D, "type", "happy", 600, IN_D), (O, "type", "neutral", 1300, IN_O)], bg="orange", ch="The Garage")
S("And honestly? It was kind of fun. It was like a puzzle you can hold in your hands.",
  [(D, "hold", "grin", 960, IN_D)], bg="orange", ch="The Garage")
S("Mrs. Doyle picked up her car at eleven fifty. She gave me a cookie. Nobody had ever given me a cookie for work.",
  [(D, "present", "happy", 600, IN_D), ("teach", "wave", "happy", 1300)], bg="orange", ch="The Garage",
  props=[("bread", 960, 640, 0.5)])

# ---- School (Dad as Omar)
S("Meanwhile, at my school, my dad was having the worst morning of his life.",
  [(O, "stand", "worried", 960, IN_O)], bg="green", ch="School", props=[("school", 1500, 760, 0.9)],
  whoosh=True)
S("He told me later. He walked into class and sat in my seat, and a kid named Tyler threw a paper ball at his head.",
  [(O, "stand", "shock", 600, IN_O), ("kid", "smug", "smug", 1300)], bg="green", ch="School")
S("Nice comic, cartoon boy. Draw me a picture of your dad. Oh wait, you never see him.",
  [("kid", "point", "smug", 1300), (O, "stand", "sad", 600, IN_O)], bg="green", ch="School")
S("The whole row laughed. Dad said he almost stood up and did the scary dad voice. But it was my voice now.",
  [(O, "fist", "angry", 960, IN_O)], bg="green", ch="School", banner=("HA HA HA", "red"))
S("Then my friend Jay sat next to him. Ignore Tyler. He's jealous because your comic is actually good.",
  [(J, "stand", "happy", 1300), (O, "stand", "confused", 600, IN_O)], bg="green", ch="School", voice=J)
S("What comic? Dad asked. Jay laughed. The one the whole class reads. You put a new page in the group chat every Friday.",
  [(J, "shrug", "grin", 1300), (O, "stand", "shock", 600, IN_O)], bg="green", ch="School", voice=J)
S("Forty kids read my comic every week. My dad had no idea. I'd never told him.",
  [(O, "stand", "shock", 960, IN_O)], bg="green", ch="School", banner=("40 READERS", "yellow"))
S("At lunch, Jay showed him the pages on his phone. A mechanic who fixes broken robots at night.",
  [(J, "hold", "happy", 1300), (O, "hold", "shock", 600, IN_O)], bg="green", ch="School",
  props=[("robot", 960, 600, 0.6)])
S("The mechanic wears glasses. And a navy shirt. And a broken watch.",
  [(O, "hold", "cry", 960, IN_O)], bg="green", ch="School", props=[("robot", 1450, 600, 0.6)],
  banner=("IT WAS HIM", "purple"))
S("Then came biology. Dad had not studied biology since 1998. He got four out of twenty.",
  [(O, "facepalm", "tired", 960, IN_O)], bg="green", ch="School", banner=("4 / 20", "red"))
S("Ms. Reyes kept him after class. Omar, this isn't like you. Is everything okay at home?",
  [("teach", "stand", "worried", 1300), (O, "stand", "sad", 600, IN_O)], bg="green", ch="School", voice=T)
S("And my dad, in my body, said: I don't know. I think my dad doesn't really know me.",
  [(O, "stand", "sad", 600, IN_O), ("teach", "stand", "worried", 1300)], bg="green", ch="School", voice=D)
S("He told me that night he didn't plan to say it. It just came out. In my voice. Like it was true.",
  [(O, "stand", "sad", 960, IN_O)], bg="navy", ch="School")

# ---- Night 1
S("At midnight we stood in the kitchen and held the watch. One day was over. That was the deal.",
  [(D, "hold", "worried", 600, IN_D), (O, "hold", "worried", 1300, IN_O)], bg="navy", ch="Night 1",
  props=[("stopwatch", 960, 600, 0.7)], banner=("12:00 AM", "yellow"))
S("Tick. The kitchen went white. And I woke up on the couch. Again. With the sore back.",
  [(D, "tired", "shock", 960, IN_D)], bg="tan", ch="Night 1", whoosh=True)
S("It didn't work. It's not one day, Dad said, staring at my face. Maybe it's until we learn something.",
  [(O, "think", "worried", 1300, IN_O), (D, "stand", "worried", 600, IN_D)], bg="tan", ch="Night 1", voice=D)
S("Learn what? I said. That your back hurts? I learned that in four seconds.",
  [(D, "shrug", "angry", 600, IN_D), (O, "stand", "tired", 1300, IN_O)], bg="tan", ch="Night 1")
S("Then I remembered the second job. The night van. It left at nine. And I was the one in his body.",
  [(D, "stand", "shock", 960, IN_D)], bg="navy", ch="Night 1", props=[("truck", 1500, 760, 0.9)],
  banner=("THE NIGHT JOB", "red"))

# ---- Day 2: the night van
S("Day two. Garage until six. Then the delivery van until two in the morning.",
  [(D, "tired", "tired", 960, IN_D)], bg="orange", ch="Day 2", props=[("truck", 1450, 780, 1.0)],
  whoosh=True)
S("Dad was not allowed to drive in my body. So he sat in the passenger seat and read the map. Fifteen years old, giving directions to himself.",
  [(D, "hold", "tired", 600, IN_D), (O, "hold", "neutral", 1300, IN_O)], bg="navy", ch="Day 2",
  props=[("car", 960, 780, 1.0)])
S("We carried boxes up stairs. Bakeries at midnight. A hospital at one. A tired nurse who said thank you without looking up.",
  [(D, "hold", "tired", 960, IN_D)], bg="navy", ch="Day 2", props=[("building", 1450, 760, 0.9)])
S("By box sixty, my dad's arms were shaking. My arms. His arms. You know what I mean.",
  [(D, "tired", "tired", 960, IN_D)], bg="navy", ch="Day 2", banner=("BOX 60", "yellow"))
S("How do you do this every night? I asked. He shrugged with my shoulders.",
  [(D, "stand", "tired", 600, IN_D), (O, "shrug", "neutral", 1300, IN_O)], bg="navy", ch="Day 2")
S("You do it the first night because you have to. Then you just keep doing it. You stop asking.",
  [(O, "stand", "tired", 1300, IN_O), (D, "stand", "sad", 600, IN_D)], bg="navy", ch="Day 2", voice=D)
S("At a red light, I saw his wallet on the dashboard. Inside was a picture I drew when I was six.",
  [(D, "hold", "shock", 960, IN_D)], bg="navy", ch="Day 2", props=[("wallet", 1400, 640, 0.7)])
S("A crayon car. With a stick man in glasses. It said MY DAD FIXES EVERYTHING. He'd kept it for nine years.",
  [(D, "hold", "cry", 960, IN_D)], bg="paper", ch="Day 2", banner=("MY DAD FIXES", "dark"),
  sub=("EVERYTHING", "purple"))
S("I didn't say anything. I put it back. I don't think he saw.",
  [(D, "stand", "sad", 960, IN_D)], bg="navy", ch="Day 2")
S("We got home at two fifteen. Lina was asleep on the couch with a drawing for Dad on her chest.",
  [(Li, "tired", "tired", 960)], bg="navy", ch="Day 2", props=[("clipboard", 1400, 700, 0.6)])
S("It said: Dad, you missed my show again. Here is a drawing of it so you can see.",
  [(Li, "tired", "sad", 960)], bg="navy", ch="Day 2", banner=("YOU MISSED IT AGAIN", "red"))
S("Dad picked it up with my hands. He didn't say anything for a long time.",
  [(O, "hold", "sad", 960, IN_O)], bg="navy", ch="Day 2")

# ---- Day 3: the mistake
S("Day three was the day everything broke.",
  [(D, "stand", "worried", 960, IN_D)], bg="red", ch="The Mistake", whoosh=True, banner=("DAY 3", "yellow"))
S("At the garage, Dad's texts stopped. He was in an exam. I was alone with a customer's van and a lot of confidence.",
  [(D, "hold", "smug", 960, IN_D)], bg="orange", ch="The Mistake", props=[("truck", 1450, 780, 1.0)])
S("I'd done brakes once. How hard could it be twice? I skipped a step. A small one. I forgot to tighten one bolt.",
  [(D, "hold", "grin", 960, IN_D)], bg="orange", ch="The Mistake", banner=("ONE BOLT", "red"))
S("Mr. Kemal checked it before the customer left. He always checks. The wheel wobbled in his hand.",
  [(B, "hold", "shock", 1300), (D, "stand", "worried", 600, IN_D)], bg="orange", ch="The Mistake",
  props=[("truck", 960, 780, 1.0)])
S("Karim. In twenty two years you have never done this. If that van had left, someone could have been hurt.",
  [(B, "point", "angry", 1300), (D, "stand", "sad", 600, IN_D)], bg="orange", ch="The Mistake", voice=B)
S("Go home. Take tomorrow off. And Monday, we will talk about whether you still work here.",
  [(B, "point", "angry", 1300), (D, "stand", "cry", 600, IN_D)], bg="orange", ch="The Mistake", voice=B,
  banner=("FIRED?", "red"))
S("I sat in the van in the parking lot for an hour. My dad's job. Twenty two years. Gone because of me.",
  [(D, "tired", "cry", 960, IN_D)], bg="grey", ch="The Mistake", props=[("truck", 1450, 780, 1.0)])
S("When Dad came home, I told him. I waited for him to yell. That was the scary part. He didn't.",
  [(D, "stand", "cry", 600, IN_D), (O, "stand", "shock", 1300, IN_O)], bg="tan", ch="The Mistake")
S("He sat down at the kitchen table, in my skinny body, and he looked so tired. Older than my face should look.",
  [(O, "tired", "sad", 960, IN_O)], bg="tan", ch="The Mistake")
S("I'm sorry, I said. I'm so sorry. Grab the watch. Please. I'll say sorry a thousand times.",
  [(D, "hold", "cry", 600, IN_D), (O, "stand", "sad", 1300, IN_O)], bg="tan", ch="The Mistake",
  props=[("stopwatch", 960, 620, 0.6)])
S("We held it and said sorry. Both of us. Nothing happened. Sorry wasn't the thing.",
  [(D, "hold", "cry", 700, IN_D), (O, "hold", "sad", 1220, IN_O)], bg="tan", ch="The Mistake",
  banner=("SORRY", "dark"), sub=("WASN'T IT", "red"))

# ---- The big problem
S("Then Lina came in with a flyer. Tomorrow was the school art night. My comic was in it. Jay had entered it for me.",
  [(Li, "present", "happy", 960)], bg="yellow", ch="Art Night", props=[("sign", 1450, 640, 0.7)], whoosh=True)
S("And Dad had a meeting with Mr. Kemal at the same time. If nobody went, he'd lose the job for sure.",
  [(D, "think", "worried", 600, IN_D), (O, "think", "worried", 1300, IN_O)], bg="tan", ch="Art Night",
  banner=("SAME TIME", "red"))
S("So which one of us goes where? I asked. And for the first time, neither of us had an answer.",
  [(D, "shrug", "worried", 600, IN_D), (O, "shrug", "worried", 1300, IN_O)], bg="tan", ch="Art Night")
S("If I went to the meeting, I'd have to explain a mistake I made in a body I didn't own.",
  [(D, "stand", "worried", 960, IN_D)], bg="grey", ch="Art Night", props=[("desk", 1450, 860, 0.8)])
S("If Dad went to art night, he'd have to stand on a stage and talk about a comic he'd called a waste of time.",
  [(O, "stand", "worried", 960, IN_O)], bg="purple", ch="Art Night", props=[("trophy", 1450, 640, 0.6)])
S("That night I couldn't sleep. In the dark, Dad's voice came from my bedroom. My voice.",
  [(D, "tired", "worried", 960, IN_D)], bg="navy", ch="Art Night")
S("Omar. I read your whole comic today. All fifty pages. Jay sent it to me.",
  [(O, "hold", "sad", 960, IN_O)], bg="navy", ch="Art Night", voice=D, props=[("phone", 1400, 640, 0.7)])
S("The mechanic in your comic. He fixes the robots at night so nobody sees how tired he is. Is that me?",
  [(O, "stand", "cry", 960, IN_O)], bg="navy", ch="Art Night", voice=D)
S("I said yes. That's you. I just never knew how to say it out loud.",
  [(D, "stand", "sad", 960, IN_D)], bg="navy", ch="Art Night")
S("He was quiet. Then he said: I'll go to art night. You go to the garage. You know Kemal now. Tell him the truth.",
  [(O, "stand", "neutral", 1300, IN_O), (D, "stand", "shock", 600, IN_D)], bg="navy", ch="Art Night", voice=D,
  banner=("TELL THE TRUTH", "yellow"))

# ---- The meeting
S("Saturday. Six PM. Kemal's office. A desk, a calendar from 2019, and a man with a broom mustache.",
  [(B, "hips", "angry", 1300), (D, "stand", "worried", 600, IN_D)], bg="grey", ch="The Meeting",
  props=[("calendar", 960, 560, 0.6)], whoosh=True)
S("I couldn't tell him I was a teenager inside his best mechanic. So I told him the part that was true.",
  [(D, "stand", "worried", 600, IN_D), (B, "stand", "neutral", 1300)], bg="grey", ch="The Meeting")
S("I said: I've been working two jobs for six years. I'm tired. I'm so tired that I skipped a step. That's on me.",
  [(D, "present", "sad", 600, IN_D), (B, "stand", "neutral", 1300)], bg="grey", ch="The Meeting")
S("It felt strange. I was saying my dad's words. But I'd only learned them three days ago.",
  [(D, "stand", "sad", 960, IN_D)], bg="grey", ch="The Meeting", banner=("HIS WORDS", "purple"))
S("Mr. Kemal looked at me for a long time. Then he took off his glasses and rubbed his eyes.",
  [(B, "think", "neutral", 1300), (D, "stand", "worried", 600, IN_D)], bg="grey", ch="The Meeting")
S("Karim. Why didn't you tell me? I need a shop manager. Day shift. More money than the van. You could drop the night job.",
  [(B, "present", "happy", 1300), (D, "stand", "shock", 600, IN_D)], bg="grey", ch="The Meeting", voice=B,
  banner=("SHOP MANAGER?", "yellow"))
S("I almost said yes right there. Then I stopped. It wasn't my job to say yes to. It was his life.",
  [(D, "think", "worried", 960, IN_D)], bg="grey", ch="The Meeting")
S("Can I give you my answer Monday? I said. I need to talk to my son first.",
  [(D, "stand", "happy", 600, IN_D), (B, "stand", "happy", 1300)], bg="grey", ch="The Meeting")

# ---- Art night (Dad as Omar)
S("Across town, my dad was standing on a school stage in my body, in front of two hundred people.",
  [(O, "stand", "worried", 960, IN_O)], bg="purple", ch="Art Night", whoosh=True, props=[("tv", 1500, 600, 0.8)])
S("Lina told me everything. She was in the front row. She said Omar looked like he was going to throw up.",
  [(Li, "stand", "happy", 960)], bg="purple", ch="Art Night")
S("Ms. Reyes said: Omar, tell us about your comic. And my dad took a breath and said something I'd never said.",
  [("teach", "present", "happy", 1300), (O, "stand", "worried", 600, IN_O)], bg="purple", ch="Art Night")
S("This comic is about my dad. He's a mechanic. He works two jobs. And I think he's a superhero, but I never told him.",
  [(O, "present", "cry", 960, IN_O)], bg="purple", ch="Art Night", voice=D, banner=("SUPERHERO", "yellow"))
S("He said it in my voice. But they were his words about himself, through my eyes. Lina said half the room cried.",
  [(O, "stand", "cry", 960, IN_O)], bg="purple", ch="Art Night")
S("Even Tyler clapped. Slowly. Like he was angry about it. But he clapped.",
  [("kid", "wave", "smug", 1300), (O, "stand", "happy", 600, IN_O)], bg="purple", ch="Art Night")
S("The comic won second place. Second. Out of a hundred and twelve. The prize was a real art class at the city college.",
  [(O, "hold", "happy", 960, IN_O)], bg="purple", ch="Art Night", props=[("trophy", 1450, 640, 0.7)],
  banner=("2ND PLACE", "yellow"))

# ---- Midnight again
S("At eleven fifty eight, we met in the kitchen. Same spot as the fight. Same broken watch.",
  [(D, "stand", "neutral", 600, IN_D), (O, "stand", "neutral", 1300, IN_O)], bg="navy", ch="Midnight Again",
  props=[("stopwatch", 960, 620, 0.6)], whoosh=True, banner=("11:58 PM", "yellow"))
S("I told him about the manager job. He told me about second place. We both just stood there.",
  [(D, "present", "happy", 600, IN_D), (O, "present", "happy", 1300, IN_O)], bg="navy", ch="Midnight Again")
S("Then he said it. Not sorry. Something else. I'm proud of you, Omar. I should have said it every day.",
  [(O, "stand", "cry", 1300, IN_O), (D, "stand", "shock", 600, IN_D)], bg="navy", ch="Midnight Again",
  voice=D, banner=("I'M PROUD", "yellow"), sub=("OF YOU", "purple"))
S("And I said the thing I never said. Thank you, Dad. For every box. Every night. I see it now.",
  [(D, "stand", "cry", 600, IN_D), (O, "stand", "cry", 1300, IN_O)], bg="navy", ch="Midnight Again",
  banner=("THANK YOU", "yellow"))
S("The watch ticked. Once. Twice. Then it kept going. Tick, tick, tick. Like a heartbeat.",
  [(D, "hold", "shock", 700, IN_D), (O, "hold", "shock", 1220, IN_O)], bg="paper", ch="Midnight Again",
  props=[("stopwatch", 960, 600, 0.9)], banner=("TICK TICK TICK", "dark"))
S("The kitchen went white. And I woke up in my own bed. Skinny arms. No sore back. My own face in the window.",
  [(O, "stand", "happy", 960)], bg="sky", ch="Midnight Again", whoosh=True, banner=("ME AGAIN", "green"))
S("I ran downstairs. Dad was at the table in his own body, rubbing his own back. He laughed when he saw me.",
  [(O, "run", "happy", 600), (D, "stand", "happy", 1300)], bg="tan", ch="Midnight Again")
S("Your back is fine, he said. Mine is terrible. I forgot how terrible.",
  [(D, "shrug", "grin", 1300), (O, "stand", "grin", 600)], bg="tan", ch="Midnight Again", voice=D)
S("Lina came in with her cereal box, looked at us, and said: Okay, good. You're both back to normal. Finally.",
  [(Li, "hips", "smug", 960), (O, "stand", "shock", 500), (D, "stand", "shock", 1450)], bg="yellow",
  ch="Midnight Again", voice=Li)
S("We never found out how she knew. She still won't tell us.",
  [(Li, "smug", "smug", 960)], bg="yellow", ch="Midnight Again", banner=("SHE KNEW", "purple"))

# ---- After
S("Monday, Dad took the manager job. The night van went to someone who needed it more.",
  [(D, "present", "happy", 600), (B, "wave", "happy", 1300)], bg="orange", ch="After", whoosh=True,
  props=[("car", 960, 800, 0.9)])
S("Now he gets home at six. Every day. He went to Lina's next show. He sat in the front row and cried the whole time.",
  [(D, "wave", "cry", 600), (Li, "wave", "happy", 1300)], bg="purple", ch="After")
S("I still draw the comic. But now, on Saturdays, I help at the garage. Brakes are my thing. I tighten every bolt twice.",
  [(O, "hold", "grin", 960)], bg="orange", ch="After", props=[("truck", 1450, 780, 1.0)],
  banner=("EVERY BOLT TWICE", "yellow"))
S("And Dad reads every new page on Friday night. He leaves comments. Very long ones. With too many exclamation marks.",
  [(D, "hold", "happy", 600), (O, "stand", "facepalm", 1300)], bg="tan", ch="After", props=[("phone", 960, 640, 0.7)])
S("The watch sits on the kitchen table. It still works. We don't touch it. Just in case.",
  [(O, "stand", "smug", 600), (D, "stand", "smug", 1300)], bg="tan", ch="After", props=[("stopwatch", 960, 640, 0.6)])
S("Here's what I learned. Most people you love are carrying something you can't see. A second job. A bad back. A comic under a math book.",
  [(O, "stand", "neutral", 960)], bg="sky", ch="After", banner=("WHAT I LEARNED", "dark"))
S("You don't need a magic watch to find out. You just have to ask. And then actually listen to the answer.",
  [(O, "stand", "happy", 960)], bg="sky", ch="After", banner=("JUST ASK", "yellow"))
S("If you swapped bodies with your mom or dad for one day, what do you think would surprise you most? Tell me in the comments.",
  [(O, "point", "happy", 600), (D, "wave", "happy", 1300)], bg="yellow", ch="After")

# ---- extra beats to keep the story 12+ minutes (inserted where they belong would change Short timing; kept as an
# epilogue scene list that reads naturally after 'Just ask')
words = sum(len(s["say"].split()) for s in scenes)
t = z = 0.0
for s in scenes:
    if s["say"].startswith("Karim. In twenty two years"):
        z = t
    t += len(s["say"].split()) / 2.45 + 0.35
ep = {
    "id": "ep036",
    "title": "What If You Swapped Bodies With Your Dad?",
    "voice": "am_michael",
    "speed": 1.0,
    "hook": "I yelled I wish you had to live my life. The next morning I woke up in my dad's body.",
    "description": ("Omar is fifteen. His dad works two jobs and thinks drawing comics is a waste of time. After a "
                    "midnight fight over an old broken wristwatch, they wake up in each other's bodies: Omar has to "
                    "run a car garage and a night delivery van, his dad has to survive high school, a biology test "
                    "and the kid who mocks Omar's comic. Then one loose bolt puts his dad's job on the line, on the "
                    "same night as the school art show. An original animated story about parents, kids and the "
                    "things we never say out loud.\n\nIf you swapped bodies with your mom or dad for one day, what "
                    "would surprise you most?\n\n#whatif #story #animation"),
    "tags": ["what if", "what if you swapped bodies with your dad", "body swap", "body swap story",
             "animated story", "2d animation", "story time", "dad and son", "life lesson", "family story",
             "high school story", "comic", "the doodle desk"],
    "thumbnail": {"bg": "dark", "text": "I'M MY|DAD NOW", "size": 150, "color": "yellow",
                  "guy": {"pose": "panic", "face": "shock", "look": -1, "extras": ["glasses"], "shirt": "navy"},
                  "guy_x": 1450, "guy_y": 1250, "guy_s": 2.2,
                  "items": [{"text": "(OMAR)", "x": 1450, "y": 190, "size": 120, "color": "purple",
                             "outline": "white"}]},
    "scenes": scenes,
    "shorts": [{"start": 0, "dur": 32, "top": "I woke up in my dad's body", "title":
                "I Woke Up in My Dad's Body"},
               {"start": int(z), "dur": 34, "top": "One loose bolt. My dad's job. Gone?", "title":
                "I Almost Got My Dad Fired"}],
    "_written_by": "channel watchdog 2026-12-23 09 UTC (cloud/queue/doodle empty after ep035)",
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(ep, open(OUT, "w"), ensure_ascii=False, indent=1)
print("scenes", len(scenes), "words", words, "est min", round(t / 60, 1), "short2", int(z))
