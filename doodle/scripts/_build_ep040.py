#!/usr/bin/env python3
"""ep040 — What If the Sun Didn't Come Up? (written by the channel watchdog 2026-12-26). Writes cloud/queue/doodle/ep040.json."""
import json, os

ME = {"extras": ["hair"], "shirt": "teal"}
THEO = {"extras": ["cap"], "shirt": "orange"}
MOM = {"extras": ["bun"], "shirt": "pink"}
DAD = {"extras": ["glasses"], "shirt": "navy"}
INA = {"extras": ["bun", "glasses"], "shirt": "purple"}
WHO = {"n": (ME, 1.0), "t": (THEO, 0.7), "m": (MOM, 1.05), "d": (DAD, 1.1), "i": (INA, 0.95)}
VOICE = {"t": "af_nicole", "m": "af_sarah", "d": "am_adam", "i": "bf_emma"}

# chapter, background, then lines: (say, "who:pose:face ...", banner, colour, prop, speaker)
S = []
def ch(chapter, bg, lines):
    for line in lines:
        line = list(line) + [None] * (6 - len(line))
        S.append((chapter, bg, *line))

ch("7 AM", "navy", [
 ("Nora, wake up. The clock says seven, and the sky says midnight.", "t:panic:scream n:shrug:tired", "7:00 AM", "yellow", None, "t"),
 ("That was my little brother, shaking my shoulder. It was the middle of June, and the sun had not come up.", "t:point:worried n:stand:confused", "NO SUNRISE", "red"),
 ("No clouds. No smoke. Just stars, sharp and bright, over a street full of people in pajamas.", "n:pointup:shock t:pointup:shock", "STILL STARS", "white"),
 ("My phone had four hundred messages. Every one of them said some version of the same thing.", "n:hold:worried", "400 MESSAGES", "yellow"),
 ("Is it dark where you are? And the answer, from every city on Earth, was yes.", "n:hold:shock", "EVERYWHERE", "red", "globe"),
 ("I'm Nora. Seventeen. Until this morning, my biggest problem was a chemistry test.", "n:hips:smug", "NORA, 17", "yellow"),
 ("And my second biggest problem was that my dad had moved out in April, and I had stopped answering him.", "n:stand:sad d:wave:sad", "17 MISSED CALLS", "red"),
])
ch("Hour 1", "purple", [
 ("Mom made pancakes. That is what my mom does when she is terrified. She makes a lot of pancakes.", "m:hold:worried n:stand:worried", "PANCAKES", "yellow", "bread", None),
 ("It's an eclipse, she said, flipping number twelve. It has to be some kind of eclipse.", "m:present:neutral", "AN ECLIPSE?", "white", None, "m"),
 ("Outside, the streetlights were still on. They had been waiting for a morning that was supposed to switch them off.", "n:point:confused", "STILL ON", "gold", "house"),
 ("Then the woman from downstairs knocked. Mrs. Ina Solberg. Seventy four years old, and already wearing two sweaters.", "i:wave:neutral n:stand:confused", "MRS. INA", "pink"),
 ("Eclipses last a few minutes, dear. This one has lasted an hour. Fill your bathtub.", "i:point:neutral m:think:worried", "FILL THE TUB", "yellow", None, "i"),
 ("Why would we fill the bathtub? Because water pipes freeze, she said. And it is going to get very cold.", "i:hips:neutral n:shrug:confused", "PIPES FREEZE", "sky", None, "i"),
 ("I laughed. It was twenty four degrees outside. I was wearing shorts.", "n:shrug:grin", "24°C", "orange", "thermo"),
 ("Mrs. Ina didn't laugh. She had spent nine winters in Longyearbyen, a town so far north that the sun disappears for months.", "i:think:neutral", "9 POLAR WINTERS", "white", "house"),
 ("From late October to the middle of February, she said, nobody there sees a sunrise. So I know what the dark does to people.", "i:present:sad", "4 MONTHS DARK", "purple", None, "i"),
])
ch("Day 1", "navy", [
 ("By evening, although there was no evening, the scientists on TV had stopped pretending.", "n:stand:worried m:stand:worried", "DAY 1", "red", "tv"),
 ("Sunlight takes about eight minutes and twenty seconds to reach us. So whatever happened, happened just before seven.", "n:think:confused", "8 MIN 20 SEC", "yellow", "sun"),
 ("The sun was gone. Or blocked. Nobody knew which, and nobody could tell us when it was coming back.", "n:shrug:sad t:stand:worried", "GONE?", "red"),
 ("Theo asked if the moon was okay. The moon only reflects sunlight, so the moon had vanished too.", "t:think:sad n:stand:sad", "NO MOON", "white", None),
 ("He cried about that for an hour. Not about the sun. About the moon.", "t:cry:cry n:hold:sad", "POOR MOON", "sky"),
 ("Schools closed. Planes stayed on the ground. My chemistry test was cancelled, and somehow that scared me most.", "n:shrug:worried", "NO TEST", "white"),
 ("My phone buzzed. Dad. Are you two warm? I looked at it for a long time.", "n:hold:neutral", "DAD: WARM?", "yellow"),
 ("I typed yes. I deleted it. I put the phone face down and went to look for a sweater.", "n:facepalm:tired", "DELETED", "red"),
])
ch("Day 3", "dark", [
 ("On day three it was three degrees. In June. The trees still had all their leaves.", "n:stand:shock t:stand:worried", "3°C", "sky", "thermo"),
 ("Here's the strange part. The Earth does not freeze at once. The ground and the oceans hold their heat for a while.", "i:present:neutral n:think:neutral", "STORED HEAT", "orange", "globe", "i"),
 ("Think of a pan after you turn the stove off, Mrs. Ina told us. We are living on a warm pan.", "i:hold:neutral t:stand:confused", "A WARM PAN", "orange", None, "i"),
 ("Plants couldn't make food anymore. No light means no photosynthesis. Every farm on the planet had just stopped.", "n:think:sad", "FARMS STOPPED", "red", "cart"),
 ("So the shops emptied. I watched two grown men fight over the last bag of rice.", "n:panic:shock", "LAST BAG", "yellow", "cart"),
 ("Then I watched a third man take the bag while they were busy.", "n:shrug:confused", "WELL THEN", "white", "bread"),
 ("Our building had twenty flats and one old woman who knew what she was doing.", "i:stand:neutral", "20 FLATS", "yellow", "building"),
 ("Mrs. Ina had candles, blankets, forty cans of soup and a little gas stove. She had never stopped packing for the dark.", "i:present:smug n:stand:shock", "40 CANS", "orange", "fire"),
 ("No one goes to the shop alone, she said. And no one sits in the dark alone. That's the rule now.", "i:point:angry m:stand:neutral n:stand:neutral", "THE RULE", "red", None, "i"),
])
ch("Week 1", "navy", [
 ("One week in, it was below zero. The power came on for three hours a day.", "n:hold:tired", "WEEK 1: -6°C", "sky", "thermo"),
 ("We moved into Mrs. Ina's flat, because it was the smallest. Small rooms are easier to keep warm.", "i:present:happy m:stand:neutral n:stand:neutral t:stand:neutral", "ONE ROOM", "yellow", "house"),
 ("Nine neighbors slept on her floor. A nurse, a taxi driver, two students, and a man who only talked about his parrot.", "i:hips:smug n:shrug:confused", "9 NEIGHBORS", "orange"),
 ("The parrot also slept on the floor. The parrot did not sleep.", "t:panic:shock", "SQUAWK", "green"),
 ("Mrs. Ina made us get up at seven, wash our faces, and eat at a table. Every single day.", "i:point:neutral n:facepalm:tired", "7 AM. UP!", "yellow", None),
 ("What for? I asked. There is no morning. She lit one candle and put it in the middle of the table.", "n:shrug:angry i:hold:neutral", "WHAT FOR?", "red", None, None),
 ("There is now, she said. In the dark, you don't wait for morning. You make one.", "i:present:happy", "MAKE ONE", "gold", "fire", "i"),
 ("We washed. We sat. Each of us said one thing we would do that day, even if it was only fixing a sock.", "i:stand:neutral m:think:happy n:think:neutral", "ONE THING", "yellow"),
 ("So we made one. Then another. We even gave them names. This was Wednesday, the soup morning.", "i:wave:happy t:wave:grin n:stand:happy", "SOUP MORNING", "gold"),
])
ch("Week 3", "dark", [
 ("By week three it was minus thirty outside. The oak on our corner split open with a bang.", "n:panic:shock t:panic:scream", "-30°C", "sky", "thermo"),
 ("The sea was slowly growing a lid of ice. But underneath, it was still liquid, and it would be for a very long time.", "n:think:neutral", "ICE LID", "sky", "ship"),
 ("Deep down there, some creatures live on hot vents and have never needed the sun. I thought about them a lot.", "n:think:sad", "NO SUN NEEDED", "teal"),
 ("My dad lived across the river. Five kilometers. His last message was six days old.", "n:hold:worried", "6 DAYS", "red", "building"),
 ("It said, heating's out here. Don't worry about me. Which is exactly what you say when someone should worry.", "n:hold:sad d:shrug:sad", "DON'T WORRY", "white", None, None),
 ("I read it maybe fifty times. And I started counting every ignored message above it. There were sixteen.", "n:hold:sad", "16 IGNORED", "red"),
 ("I called him. For the first time since April, I called him. It rang and rang.", "n:hold:worried", "CALLING DAD", "yellow"),
 ("Then the network died.", "n:hold:cry", "NO SIGNAL", "red"),
 ("I hadn't said goodbye to him in April. I had slammed a door. That was the last thing he heard from me.", "n:cry:cry", "A DOOR", "red"),
])
ch("The River", "navy", [
 ("I put on four sweaters, my mom's coat and two pairs of ski socks, and I reached for the door.", "n:fist:neutral", "4 SWEATERS", "yellow"),
 ("Where do you think you're going? Mrs. Ina was awake. Mrs. Ina was always awake.", "i:hips:angry n:stand:shock", "CAUGHT", "red", None, "i"),
 ("To get my dad. You can't stop me. I wasn't going to, she said. I was going to tell you the rule.", "n:fist:angry i:stand:neutral", "THE RULE", "white", None, None),
 ("No one goes alone. Behind her, the taxi driver was already pulling on his boots.", "i:point:happy n:stand:happy", "NO ONE ALONE", "gold", "car", "i"),
 ("Mom hugged me so hard the coats squeaked. Bring him here, she said. She didn't even pretend she wasn't worried.", "m:hold:cry n:stand:sad", "BRING HIM", "pink", None, "m"),
 ("His car wouldn't start. So we walked. Five kilometers, with a rope tied between our waists.", "n:run:tired", "5 KM", "yellow", "car"),
 ("At minus thirty, your breath freezes on your eyelashes. You blink, and your eyes try to stay shut.", "n:panic:cry", "DON'T BLINK", "sky"),
 ("The city had no lights. Just the Milky Way, so bright that the snow looked blue.", "n:pointup:shock", "MILKY WAY", "white"),
 ("And then, halfway over the bridge, I saw a torch coming the other way.", "n:point:shock", "A TORCH", "gold", "fire"),
])
ch("The Bridge", "dark", [
 ("A man with a rope around his waist, tied to nobody. Walking alone. Very slowly.", "d:stand:tired", "ALONE", "red"),
 ("Nora? His glasses were completely frozen. He couldn't even see me. He just knew.", "d:think:shock n:stand:cry", "NORA?", "yellow", None, "d"),
 ("What are you doing out here, I shouted. Coming to you, he said. What are you doing out here?", "n:panic:angry d:shrug:happy", "BOTH OF US", "white", None, None),
 ("We had left our homes within ten minutes of each other. To cross the same bridge. In the dark.", "n:shrug:cry d:shrug:cry", "SAME BRIDGE", "gold"),
 ("His feet were numb, and he could barely stand. If we had both stayed home, or he had walked ten minutes more, well.", "d:panic:tired n:hold:worried", "10 MINUTES", "red"),
 ("The taxi driver took one arm. I took the other. Nobody said sorry yet. It was too cold to say long words.", "n:hold:neutral d:stand:tired", "LATER", "sky"),
])
ch("Home", "brown", [
 ("It took us two hours to get back. Theo had been standing at the window the whole time, holding the candle.", "t:hold:worried", "2 HOURS", "gold", "fire"),
 ("Mom opened the door, saw him, and didn't say anything for a very long time.", "m:stand:shock d:stand:sad", "...", "white"),
 ("Then she said, you absolute idiot, and put a blanket around him. Then she made pancakes.", "m:hips:angry d:hold:happy", "PANCAKES", "yellow", "bread", "m"),
 ("They did not get back together. I want to be honest about that. The sun going out doesn't fix a marriage.", "m:stand:neutral d:stand:neutral n:stand:sad", "NOT FIXED", "red"),
 ("But he sat at our table. And I sat next to him, and told him about the chemistry test I never took.", "d:think:happy n:present:happy", "OUR TABLE", "gold", "desk"),
 ("I'm sorry about the door, I said. He cleaned his glasses for a long time. They weren't dirty.", "n:stand:cry d:hold:cry", "SORRY", "white", None, None),
 ("I'd take a slammed door every morning, he said, over no mornings with you at all.", "d:present:cry n:cry:cry", "EVERY MORNING", "gold", None, "d"),
])
ch("Day 40", "navy", [
 ("On day forty, Theo woke me up again. Same hand on my shoulder. Same face.", "t:panic:shock n:stand:tired", "DAY 40", "yellow"),
 ("Nora. The sky is doing something.", "t:point:shock", "LOOK", "white", None, "t"),
 ("A thin grey line. Then pink. Twenty people and one parrot crowded around a single window.", "n:point:shock m:stand:shock d:stand:shock i:stand:happy", "PINK LINE", "pink"),
 ("When the sun came over the roofs, nobody cheered. We just stood there with our mouths open, crying.", "n:cry:cry t:cry:happy", "THE SUN", "gold", "sun"),
 ("Theo asked about the moon. That night it was back too, and he waved at it like an old friend.", "t:wave:grin n:stand:happy", "MOON IS OK", "white"),
 ("Nobody knows where it went. There are a thousand theories. The parrot man has three of them.", "n:shrug:smug", "WHERE WAS IT?", "purple"),
])
ch("After", "sky", [
 ("The thaw took months, and it was ugly. Burst pipes, dead trees, empty fields that had to be planted again.", "n:hold:neutral i:point:neutral", "THE THAW", "green", "house"),
 ("But every Wednesday, twenty people still meet at Mrs. Ina's for soup morning. My dad brings the bread.", "i:wave:happy d:hold:happy n:wave:happy", "WEDNESDAY", "gold", "bread"),
 ("I used to think morning was something that just happens to you. It's not. It's somebody lighting the candle.", "n:hold:happy i:stand:happy", "LIGHT ONE", "gold", "fire"),
 ("If the sun didn't come up tomorrow, whose door would you knock on first? Tell me in the comments.", "n:wave:grin", "WHOSE DOOR?", "yellow", None, None),
])

XS = {1: [960], 2: [700, 1220], 3: [520, 960, 1400], 4: [400, 770, 1150, 1520]}
scenes = []
for i, (chapter, bg, say, who, banner, col, prop, voice) in enumerate(S):
    items = [{"box": [0, 905, 1920, 175], "color": "brown" if bg in ("navy", "dark", "purple") else "green"}]
    cast = who.split()
    for x, c in zip(XS[len(cast)], cast):
        k, pose, face = c.split(":")
        base, s = WHO[k]
        g = {"guy": dict(base, pose=pose, face=face, look=1 if x <= 960 else -1), "x": x, "y": 900, "s": s, "at": 0}
        if pose == "run": g["anim"] = "bob"
        if pose == "panic": g["anim"] = "shake"
        items.append(g)
    if prop:
        items.append({"prop": prop, "x": 1700 if len(cast) < 4 else 1780, "y": 330 if prop in ("sun", "globe", "thermo") else 890,
                      "s": 0.6 if prop == "sun" else 0.8, "at": 0.15})
    items.append({"text": banner, "x": 960, "y": 230, "size": 100, "color": col or "yellow", "outline": "dark" if col in ("white", "sky", "yellow", "gold") and bg == "sky" else "white", "at": 0.25})
    z = 1.0 if len(cast) > 2 else 1.08
    cam = {"from": [960, 540, 1.0], "to": [960, 535, z + 0.04]} if i % 2 == 0 else {"from": [930 + 30 * (i % 3), 545, z + 0.03], "to": [960, 540, 1.0]}
    sc = {"say": say, "items": items, "bg": bg, "cam": cam, "chapter": chapter, "whoosh": i == 0 or S[i - 1][0] != chapter}
    if voice: sc["voice"] = VOICE[voice]
    scenes.append(sc)

# Short 2 = the meeting on the bridge (a different moment from Short 1); ~2.6 words a second incl. pauses
cut = next(i for i, s in enumerate(S) if s[2].startswith("And then, halfway"))
start = round(sum(len(s[2].split()) / 2.7 + 0.28 for s in S[:cut]))

job = {"id": "ep040", "title": "What If the Sun Didn't Come Up?", "voice": "af_bella", "speed": 1.0,
 "hook": "Nora, wake up. The clock says seven, and the sky says midnight.",
 "description": "It is the middle of June, seven in the morning, and the sun has not come up anywhere on Earth. Seventeen-year-old Nora has a little brother crying about the moon, a downstairs neighbor who survived nine polar winters, and a dad across the river she stopped answering in April. An original animated story about making your own morning.\n\nIf the sun didn't come up tomorrow, whose door would you knock on first?\n\n#whatif #story #animation",
 "tags": ["what if", "what if the sun disappeared", "no sunrise", "sun goes out", "polar night", "animated story", "2d animation", "story time", "family story", "life lesson", "survival story", "the doodle desk"],
 "thumbnail": {"bg": "navy", "text": "7 AM|NO SUN", "size": 190, "color": "yellow", "guy": {"pose": "panic", "face": "scream", "look": -1, "extras": ["hair"], "shirt": "teal"}, "guy_x": 1450, "guy_y": 1250, "guy_s": 2.2, "items": [{"text": "-30°C", "x": 1450, "y": 190, "size": 120, "color": "sky", "outline": "white"}]},
 "scenes": scenes,
 "shorts": [{"start": 0, "dur": 34, "top": "7 AM and the sun never came up", "title": "7 AM. The Sun Never Came Up"},
            {"start": start, "dur": 36, "top": "We were both crossing the bridge", "title": "I Found Him on the Frozen Bridge"}],
 "_written_by": "channel watchdog 2026-12-26 (cloud/queue/doodle empty)"}
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
json.dump(job, open(os.path.join(root, "cloud", "queue", "doodle", "ep040.json"), "w"), ensure_ascii=False, indent=1)
print(len(scenes), "scenes", sum(len(s[2].split()) for s in S), "words; short2 at", start)
