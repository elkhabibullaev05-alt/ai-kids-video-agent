"""Funny Rank Daily — themes, titles, reactions.

Only mild slapstick: no injuries, blood, crashes, cruelty, scaring animals or pranks on people.
Each theme: (display name, search query, keywords — at least one must be in a source clip's title).
"""
import datetime as dt
import glob
import json
import os
import random
import re

THEMES = [
    ("Puppy Fails", "funny puppy fails", ["puppy", "puppies", "pup"]),
    ("Kitten Fails", "funny kitten fails", ["kitten", "kitty", "kittens"]),
    ("Cat Jump Fails", "cat jump fail funny", ["cat", "cats"]),
    ("Dog Zoomies", "dog zoomies funny", ["zoomies", "dog", "dogs"]),
    ("Trampoline Fails", "trampoline fails funny", ["trampoline"]),
    ("Skateboard Fails", "skateboard fail funny", ["skate", "skateboard", "skater"]),
    ("Gym Fails", "funny gym fails", ["gym", "workout", "exercise"]),
    ("Wedding Fails", "funny wedding fails", ["wedding", "bride", "groom"]),
    ("Snow Fails", "funny snow fails", ["snow", "snowy"]),
    ("Ice Slip Fails", "slipping on ice funny", ["ice", "icy", "slip", "slipping"]),
    ("Goat Moments", "funny goats", ["goat", "goats"]),
    ("Parrot Moments", "funny parrot talking", ["parrot", "parrots", "cockatoo", "macaw"]),
    ("Baby Laughs", "baby laughing funny", ["baby", "babies", "laugh"]),
    ("Pool Fails", "funny pool fails", ["pool", "swimming"]),
    ("Treadmill Fails", "treadmill fail funny", ["treadmill"]),
    ("Bike Fails", "funny bike fails", ["bike", "bicycle", "cycling"]),
    ("Scooter Fails", "scooter fail funny", ["scooter"]),
    ("Roller Skate Fails", "roller skating fail funny", ["roller", "skating", "skates"]),
    ("Ice Skating Fails", "ice skating fails funny", ["skating", "ice rink", "skater"]),
    ("Ski Fails", "funny ski fails", ["ski", "skiing", "skier"]),
    ("Sledding Fails", "sledding fail funny", ["sled", "sledding", "sledge"]),
    ("Surfing Fails", "funny surfing fails", ["surf", "surfing", "surfer"]),
    ("Paddle Board Fails", "paddle board fail funny", ["paddle", "sup", "paddleboard"]),
    ("Kayak Fails", "kayak fail funny", ["kayak", "canoe"]),
    ("Fishing Fails", "funny fishing fails", ["fishing", "fish"]),
    ("Golf Fails", "funny golf fails", ["golf"]),
    ("Basketball Fails", "funny basketball fails", ["basketball", "hoop", "dunk"]),
    ("Soccer Fails", "funny soccer fails", ["soccer", "football", "goal"]),
    ("Bowling Fails", "funny bowling fails", ["bowling"]),
    ("Baseball Bloopers", "funny baseball bloopers", ["baseball"]),
    ("Volleyball Fails", "funny volleyball fails", ["volleyball"]),
    ("Dance Fails", "funny dance fails", ["dance", "dancing"]),
    ("Cooking Fails", "funny cooking fails", ["cooking", "kitchen", "cook"]),
    ("Cake Fails", "cake fail funny", ["cake", "baking"]),
    ("DIY Fails", "funny diy fails", ["diy", "home", "repair"]),
    ("Rope Swing Fails", "rope swing fail funny", ["rope", "swing"]),
    ("Hammock Fails", "hammock fail funny", ["hammock"]),
    ("Water Slide Fails", "water slide fail funny", ["slide", "waterslide"]),
    ("Bounce House Fails", "bounce house funny", ["bounce", "bouncy", "inflatable"]),
    ("Swing Fails", "funny swing fails", ["swing", "swings"]),
    ("Slip N Slide Fails", "slip and slide fail funny", ["slip", "slide"]),
    ("Diving Board Fails", "diving board fail funny", ["diving", "dive", "board"]),
    ("Duck Moments", "funny ducks", ["duck", "ducks", "duckling"]),
    ("Chicken Moments", "funny chickens", ["chicken", "chickens", "hen", "rooster"]),
    ("Cow Moments", "funny cows", ["cow", "cows", "calf"]),
    ("Pig Moments", "funny pigs", ["pig", "pigs", "piglet"]),
    ("Sheep Moments", "funny sheep", ["sheep", "lamb"]),
    ("Hamster Moments", "funny hamster", ["hamster", "hamsters"]),
    ("Bunny Moments", "funny bunny rabbit", ["bunny", "rabbit", "bunnies"]),
    ("Squirrel Moments", "funny squirrel", ["squirrel", "squirrels"]),
    ("Raccoon Moments", "funny raccoon", ["raccoon", "raccoons"]),
    ("Penguin Moments", "funny penguins", ["penguin", "penguins"]),
    ("Husky Moments", "funny husky talking", ["husky", "huskies"]),
    ("Dog Mirror Moments", "dog mirror funny", ["mirror", "dog"]),
    ("Cats In Boxes", "cat box funny", ["box", "cat"]),
    ("Dog Bath Fails", "funny dog bath", ["bath", "dog", "puppy"]),
    ("Robot Vacuum Pets", "cat robot vacuum funny", ["vacuum", "roomba"]),
    ("Selfie Fails", "funny selfie fails", ["selfie"]),
    ("Hoverboard Fails", "hoverboard fail funny", ["hoverboard"]),
    ("Unicycle Fails", "unicycle fail funny", ["unicycle"]),
    ("Pogo Stick Fails", "pogo stick fail funny", ["pogo"]),
    ("Jump Rope Fails", "jump rope fail funny", ["jump rope", "skipping"]),
    ("Yoga Fails", "funny yoga fails", ["yoga"]),
    ("Snowboard Fails", "funny snowboard fails", ["snowboard", "snowboarding"]),
    ("Hockey Bloopers", "funny hockey bloopers", ["hockey"]),
    ("Frisbee Dog Fails", "dog frisbee fail funny", ["frisbee", "disc"]),
    ("Fetch Fails", "dog fetch fail funny", ["fetch", "ball", "dog"]),
    ("Lazy Dog Moments", "lazy dog funny", ["lazy", "dog", "dogs"]),
    ("Sleepy Cat Moments", "sleepy cat funny", ["sleepy", "sleeping", "cat"]),
    ("Dog Sneeze Moments", "dog sneeze funny", ["sneeze", "sneezing"]),
    ("Llama Moments", "funny llama alpaca", ["llama", "alpaca"]),
    ("Owl Moments", "funny owl", ["owl", "owls"]),
    ("Seagull Snack Thefts", "seagull steals food funny", ["seagull", "gull"]),
    ("Dog Costume Moments", "dog costume funny", ["costume", "dog"]),
    ("Mini Horse Moments", "funny mini horse pony", ["horse", "pony"]),
    ("Puppy Stairs Fails", "puppy stairs funny", ["stairs", "puppy", "steps"]),
    ("Pet Door Fails", "pet door fail funny", ["door", "pet", "flap"]),
    ("Mud Fails", "mud fail funny", ["mud", "muddy"]),
    ("Windy Day Fails", "windy day fail funny", ["wind", "windy"]),
    ("Umbrella Fails", "umbrella fail funny", ["umbrella"]),
    ("Balloon Fails", "balloon fail funny", ["balloon", "balloons"]),
    ("Gift Wrapping Fails", "funny christmas present fail", ["gift", "present", "wrapping"]),
    ("Christmas Tree Cats", "cat christmas tree funny", ["christmas", "tree", "cat"]),
    ("Pumpkin Carving Fails", "pumpkin carving fail funny", ["pumpkin"]),
    ("Snowman Fails", "snowman fail funny", ["snowman"]),
    ("Car Wash Pets", "dog car wash funny", ["car wash", "dog"]),
    ("Beach Fails", "funny beach fails", ["beach", "sand", "waves"]),
    ("Camping Fails", "funny camping fails", ["camping", "tent"]),
    ("Boat Fails", "funny boat fails", ["boat", "dock"]),
    ("Horse Moments", "funny horse", ["horse", "horses"]),
    ("Toddler Dance Moments", "toddler dancing funny", ["toddler", "dance", "dancing", "kid"]),
    ("Magic Trick Fails", "magic trick fail funny", ["magic", "trick"]),
    ("Talking Dog Moments", "talking dog funny", ["talking", "dog", "howl"]),
    ("Cat Vs Dog Moments", "cat vs dog funny", ["cat", "dog"]),
    ("Zipline Fails", "zipline fail funny", ["zipline", "zip line"]),
    ("Bowling Ball Bloopers", "bowling blooper funny", ["bowling"]),
    ("Piano Cat Moments", "cat playing piano funny", ["piano", "cat"]),
]

FUNNY_WORDS = ["fail", "fails", "funny", "funniest", "lol", "oops", "epic", "hilarious", "laugh", "laughing",
               "comedy", "blooper", "bloopers", "silly", "derp", "clumsy", "goofy", "cute", "crazy", "moment",
               "moments", "try not to", "compilation", "zoomies", "talking", "dramatic"]

# words that make a clip unusable (harm, cruelty, scary, not a funny clip)
BAD_WORDS = ["injur", "hurt", "blood", "hospital", "accident", "crash", "died", "death", "dead", "kill", "fight",
             "abuse", "cruel", "attack", "bite", "bitten", "broken", "ambulance", "war", "gun", "shoot", "scary",
             "horror", "nsfw", "sexy", "bikini", "tutorial", "how to", "review", "unboxing", "asmr", "podcast",
             "news", "reaction", "reacts", "prank", "pranks", "scare", "scared", "vomit", "puke", "drunk", "weed", "fire",
             "burn", "knife", "police", "cop", "arrest", "explosion", "explode", "tragic", "rip", "funeral",
             "cucumber", "1 hour", "livestream", "live stream", "trailer", "music video", "lyrics", "slaughter",
             "hunting", "rescue", "sick", "vet", "surgery", "storm", "flood", "tornado", "earthquake"]

BAD_PREFIX = {"injur", "explo", "crash", "burn", "kill", "attack", "bit", "scar"}

TITLE_PATTERNS = [
    "Ranking {n} (Wait for #1) 💀",
    "Ranking {n} (Wait for #1) 😂",
    "Ranking The FUNNIEST {n} 😂",
    "Ranking Best {n} (#1 is Wild) 💀",
    "Ranking Crazy {n} 😂",
    "Ranking {n} From Bad to WORST 💀",
    "Ranking Top 5 {n} 😂",
    "Ranking The Silliest {n} 🤯",
]

# (on-screen tag for the 1-5 list, spoken + caption reaction)
REACTIONS = {
    5: [("WARM UP", "Okay, a gentle start."), ("ROUGH START", "That's a rough start."),
        ("CLASSIC", "A classic, but we're just warming up."), ("NOT BAD", "Not bad for number five."),
        ("SO CLOSE", "So close, and yet so far.")],
    4: [("BIG OOPS", "Oops, that did not go to plan."), ("NOPE", "Nope. Not today."),
        ("WOBBLY", "Look at that wobble!"), ("PLOT TWIST", "Did not see that coming."),
        ("CONFIDENT", "So confident. So wrong.")],
    3: [("NO WAY", "No way that just happened."), ("CHAOS", "Pure chaos."),
        ("THE FACE", "Look at the face after!"), ("BAD IDEA", "Somebody knew it was a bad idea."),
        ("TIMING", "The timing is perfect.")],
    2: [("TOTAL CHAOS", "This one almost took the top spot."), ("UNREAL", "How is this only number two?"),
        ("LEGEND", "Absolute legend behavior."), ("WAIT WHAT", "Wait, what just happened?"),
        ("REPLAY IT", "I had to watch this five times.")],
    1: [("LEGENDARY", "Absolutely legendary."), ("CHAMPION", "And the champion is..."),
        ("THE KING", "Nothing beats this one."), ("GOLD", "Pure gold. Number one."),
        ("UNBEATABLE", "Unbeatable. Watch it again.")],
}
NUM_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}
# 2026-11-14 owner (Ask Studio): frame 1 = the shock moment + a QUESTION, no "Top 5" countdown screen
HOOKS = ["Can you spot the mistake before it happens?", "Wait for number one!", "Guess what goes wrong!",
         "This was a terrible idea."]
HOOK_TEXT = {"Can you spot the mistake before it happens?": "SPOT THE MISTAKE?", "Wait for number one!": "WAIT FOR #1",
             "Guess what goes wrong!": "WHAT GOES WRONG?", "This was a terrible idea.": "TERRIBLE IDEA..."}
PHYSICS_HOOKS = ["Why did this fail? Physics explains.", "Can you guess the physics before it fails?",
                 "Which law of physics wins here?"]
PHYSICS_HOOK_TEXT = {"Why did this fail? Physics explains.": "WHY DID IT FAIL?",
                     "Can you guess the physics before it fails?": "GUESS THE PHYSICS",
                     "Which law of physics wins here?": "WHICH LAW WINS?"}
PHYSICS_END = [("WHICH LAW?", "Which law won? Comment!"), ("YOUR #1?", "What's your number one? Comment!")]

# 2026-11-14 owner: every clip gets our OWN spoken commentary (predict what happens + funny reaction + the cause),
# not just "Number five!" — clips without original commentary count as reused content. Short lines (<= ~7 words)
# keep the Short at 15-22 s.
COMMENT_PREDICT = ["Watch the back foot.", "Way too confident.", "Look at that speed.", "Wait for the landing.",
                   "This will not end well.", "Spot the mistake?", "Here it comes.", "He has no plan.",
                   "Nobody checked the ground.", "Too much speed. Watch."]
COMMENT_REACT = ["Gravity always wins.", "Zero grip, full send.", "The landing had other plans.",
                 "Momentum said no.", "Instant regret.", "That face says everything.", "Physics did not agree.",
                 "Full speed, no brakes.", "He trusted that? Brave."]
PHYSICS_PREDICT = ["Watch the center of gravity.", "Speed in, zero friction.", "Look where the weight is.",
                   "Watch the pivot point.", "Too much speed. Watch.", "Wet surface. Here it goes."]
PHYSICS_CAUSE = ["Inertia: the body keeps going.", "Weight past the base. Over.", "Low friction. Feet gone.",
                 "Momentum beats balance.", "Equal and opposite reaction.", "Gravity pulls, nothing pushes back.",
                 "Torque wins. Down it goes.", "Speed doubled, impact quadrupled.", "No grip, no stop."]
END_LINES = [("#1 OR #2?", "Number one or two? Comment!"), ("AGREE?", "Do you agree? Comment!"),
             ("YOUR #1?", "What's your number one? Comment!")]


# 2026-11-14 owner (Ask Studio): animal clips (parrot, goat, horse) kept only 19-29 % of viewers, dynamic risky
# action (trampoline, water slide, boat/car, extreme sport, DIY) kept 58-60 % -> no animal themes from now on.
ANIMAL_WORDS = ["puppy", "kitten", "cat", "dog", "goat", "parrot", "duck", "chicken", "cow", "pig", "sheep",
                "hamster", "bunny", "squirrel", "raccoon", "penguin", "husky", "llama", "owl", "seagull", "horse",
                "pet", "baby", "toddler"]
THEMES = [t for t in THEMES if not any(re.search(r"\b" + a + r"s?\b", t[0].lower()) for a in ANIMAL_WORDS)]
THEMES += [
    ("Jet Ski Fails", "jet ski fail funny", ["jet ski", "jetski", "waverunner"]),
    ("Boat Launch Fails", "boat ramp launch fail funny", ["boat", "ramp", "launch", "trailer"]),
    ("Wakeboard Fails", "wakeboard fail funny", ["wakeboard", "wakeboarding"]),
    ("BMX Fails", "bmx fail funny", ["bmx"]),
    ("Parkour Fails", "parkour fail funny", ["parkour", "freerunning"]),
    ("Dirt Bike Fails", "dirt bike fail funny", ["dirt bike", "dirtbike", "motocross"]),
    ("Car Stuck Fails", "car stuck mud snow fail funny", ["car", "truck", "stuck"]),
    ("Ladder Fails", "ladder fail funny diy", ["ladder"]),
    ("Tubing Fails", "tubing fail funny", ["tubing", "tube"]),
    ("Cliff Jump Fails", "cliff jumping fail funny", ["cliff", "jump", "jumping"]),
]

# 2026-11-13 owner: the "Money Story" channel becomes a ranked funny-PHYSICS channel (same engine, own theme list)
PHYSICS_THEMES = [
    ("Physics Fails", "physics fail funny", ["physics", "fail"]),
    ("Gravity Fails", "gravity fail funny", ["gravity", "fall", "drop"]),
    ("Balance Fails", "balance fail funny", ["balance", "balancing"]),
    ("Slingshot Fails", "slingshot fail funny", ["slingshot"]),
    ("Catapult Fails", "catapult fail funny", ["catapult", "trebuchet"]),
    ("Seesaw Fails", "seesaw fail funny", ["seesaw", "see-saw"]),
    ("Ramp Jump Fails", "ramp jump fail funny", ["ramp", "jump"]),
    ("Science Experiment Fails", "science experiment fail funny", ["experiment", "science"]),
    # 2026-11-14 owner: dynamic topics only (falls, jumps, cars, water); calm experiments (magnets, pendulum,
    # dominoes, egg drop) dropped
    ("Slip And Fall Physics", "slip and fall fail funny", ["slip", "slipping", "fall"]),
    ("Water Splash Fails", "water splash fail funny", ["water", "splash", "lake", "river"]),
    ("Bike Jump Fails", "bike jump fail funny", ["bike", "jump"]),
    ("RC Car Jump Fails", "rc car jump fail", ["rc", "car", "jump"]),
    ("Car Mud Fails", "car stuck in mud fail", ["car", "truck", "mud"]),
    ("Rope Swing Physics", "rope swing fail funny", ["rope", "swing"]),
    ("Dock Jump Fails", "dock jump fail funny", ["dock", "jump", "lake"]),
    ("Ski Jump Fails", "ski jump fail funny", ["ski", "jump"]),
    # 2026-11-18: the 16 themes above ran dry (every run 18:30-21:50 UTC 11-17: "themes with <5 CC clips 4",
    # 0 Shorts). More dynamic, physics-explainable themes that Funny Rank does not use (clips are never shared).
    ("Backflip Fails", "backflip fail funny", ["backflip", "flip"]),
    ("Wheelie Fails", "wheelie fail funny", ["wheelie"]),
    ("Tug Of War Fails", "tug of war fail funny", ["tug of war", "tug-of-war"]),
    ("Drift Fails", "drift fail funny", ["drift", "drifting"]),
    ("Ice Driving Fails", "car ice slide fail", ["ice", "icy", "car", "slide"]),
    ("Wave Wipeouts", "wave wipeout funny", ["wave", "wipeout"]),
    ("Tire Swing Fails", "tire swing fail funny", ["tire", "tyre", "swing"]),
    ("Trick Shot Fails", "trick shot fail funny", ["trick shot", "trickshot"]),
    ("Box Jump Fails", "box jump fail funny", ["box jump", "box"]),
    ("Shopping Cart Fails", "shopping cart fail funny", ["shopping cart", "cart", "trolley"]),
    ("Tree Cutting Fails", "tree falling fail funny", ["tree", "chainsaw", "timber"]),
    ("Office Chair Fails", "office chair fail funny", ["chair"]),
    ("Model Rocket Fails", "model rocket launch fail", ["rocket"]),
    ("Pole Vault Fails", "pole vault fail funny", ["pole vault", "vault"]),
    ("Long Jump Fails", "long jump fail funny", ["long jump", "jump"]),
    ("Motorcycle Fails", "motorcycle fail funny", ["motorcycle", "motorbike", "moto"]),
    # 2026-12-10 watchdog: Physics Rank made 0 Shorts since 12-09 ("searches 0" = every theme marked dry). Fresh,
    # physics-explainable themes Funny Rank does not use (winter ones fit December).
    ("Snowball Fails", "snowball fail funny", ["snowball"]),
    ("Snow Roof Slide Fails", "snow sliding off roof fail", ["roof", "snow", "avalanche"]),
    ("Frozen Lake Fails", "frozen lake ice fail funny", ["frozen", "lake", "ice"]),
    ("Sled Ramp Fails", "sled ramp jump fail", ["sled", "ramp"]),
    ("Leaf Blower Fails", "leaf blower fail funny", ["leaf blower", "blower"]),
    ("Fire Extinguisher Fails", "fire extinguisher fail funny", ["extinguisher"]),
    ("Pressure Washer Fails", "pressure washer fail funny", ["pressure washer", "washer"]),
    ("Fountain Fails", "fountain fail funny", ["fountain"]),
    ("Bridge Jump Fails", "bridge jump water fail", ["bridge", "jump"]),
    ("Go Kart Fails", "go kart crash funny", ["go kart", "kart", "karting"]),
    ("Water Balloon Fails", "water balloon fail funny", ["water balloon"]),
    ("Kite Fails", "kite flying fail funny", ["kite"]),
    # 2026-12-12 review: Physics Rank again made 0 Shorts for hours ("themes with <5 CC clips 4" every run, 12-12 slots
    # 16:15/20:15/22:15 empty). Another batch of dynamic, physics-explainable themes Funny Rank does not use.
    ("Cheese Rolling Fails", "cheese rolling race crash", ["cheese rolling", "cheese"]),
    ("Water Rocket Fails", "water bottle rocket fail", ["water rocket", "bottle rocket", "rocket"]),
    ("Bungee Fails", "bungee jump fail funny", ["bungee"]),
    ("Blob Launch Fails", "water blob launch fail", ["blob"]),
    ("Forklift Fails", "forklift fail funny", ["forklift"]),
    ("Lawn Mower Fails", "lawn mower fail funny", ["mower"]),
    ("Monster Truck Fails", "monster truck crash fail", ["monster truck"]),
    ("Demolition Fails", "building demolition fail", ["demolition", "implosion"]),
    ("Ice Bucket Fails", "ice bucket challenge fail", ["ice bucket"]),
    ("Sandboarding Fails", "sandboarding fail funny", ["sandboard", "sand"]),
    ("Playground Slide Fails", "playground slide fail funny", ["slide"]),
    ("Bottle Flip Fails", "bottle flip fail", ["bottle flip", "flip"]),
    # 2026-12-12 18:30 watchdog: still "themes with <5 CC clips 4" at 17:30 UTC (Catapult/Seesaw dry, 0 Shorts).
    # Another batch of dynamic, physics-explainable themes Funny Rank does not use.
    ("Snowmobile Fails", "snowmobile crash fail funny", ["snowmobile", "skidoo"]),
    ("Inflatable Fails", "inflatable obstacle course fail", ["inflatable", "bounce"]),
    ("Sumo Suit Fails", "sumo suit wrestling fail funny", ["sumo"]),
    ("Hay Bale Fails", "hay bale fail funny", ["hay", "bale"]),
    ("Car Wash Fails", "car wash fail funny", ["car wash"]),
    ("Garage Door Fails", "garage door fail funny", ["garage"]),
    ("Belly Flop Fails", "belly flop pool fail", ["belly flop", "bellyflop"]),
    ("Mechanical Bull Fails", "mechanical bull ride fail", ["mechanical bull", "bull"]),
    ("Zorb Ball Fails", "zorb ball rolling fail", ["zorb", "hamster ball"]),
    ("Rodeo Fails", "rodeo bull riding fall", ["rodeo"]),
    ("Tractor Stuck Fails", "tractor stuck mud fail", ["tractor"]),
    ("Snow Tubing Crash Fails", "snow tubing crash funny", ["snow tubing"]),
    # 2026-12-14 daily watchdog: money/Physics Rank failing every 20 min since 04:30 UTC ("searches 8; themes with <5
    # CC clips 4", 0 Shorts). Another batch of dynamic, physics-explainable themes Funny Rank does not use.
    ("Snow Plow Fails", "snow plow fail funny", ["snow plow", "plow", "plough"]),
    ("Wheelbarrow Fails", "wheelbarrow fail funny", ["wheelbarrow"]),
    ("Canoe Tip Over Fails", "canoe tip over fail funny", ["canoe"]),
    ("Downhill Cart Fails", "downhill cart race crash", ["downhill", "soapbox", "cart"]),
    ("Car Jump Fails", "car jump crash fail", ["car jump"]),
    ("Ice Hill Slide Fails", "icy hill slide fail funny", ["icy hill", "hill"]),
    ("Truck Unloading Fails", "truck unloading fail funny", ["unloading", "truck"]),
    ("Wrecking Ball Fails", "wrecking ball fail", ["wrecking ball"]),
    ("Giant Swing Fails", "giant swing ride fail", ["giant swing"]),
    ("Ice Fishing Fails", "ice fishing fail funny", ["ice fishing"]),
    ("Waterskiing Fails", "water skiing fail funny", ["water ski", "waterski", "skiing"]),
    # 2026-12-15 daily watchdog: Physics Rank maker failed again 12-14 23:00 UTC ("themes with <5 CC clips 5", 0 Shorts;
    # only ~1 day of Shorts booked). Another batch of non-winter, physics-explainable themes Funny Rank does not use.
    ("Rollerblade Fails", "rollerblade fail funny", ["rollerblade", "inline skate"]),
    ("Moving Furniture Fails", "moving furniture fail funny", ["furniture", "couch", "sofa"]),
    ("Hurdle Fails", "hurdle fail funny", ["hurdle"]),
    ("Pallet Jack Fails", "pallet jack fail", ["pallet"]),
    ("Rope Bridge Fails", "rope bridge fail funny", ["rope bridge", "bridge"]),
    ("Mud Run Fails", "mud run obstacle fail funny", ["mud run", "obstacle"]),
    ("Cannonball Splash Fails", "cannonball jump pool fail", ["cannonball"]),
    ("Javelin Fails", "javelin throw fail", ["javelin"]),
    ("Golf Cart Fails", "golf cart fail funny", ["golf cart"]),
    ("Bumper Car Fails", "bumper car crash funny", ["bumper car"]),
    ("Rope Climb Fails", "rope climb fail funny", ["rope climb"]),
    ("Balance Beam Fails", "balance beam fail funny", ["balance beam", "beam"]),
    ("Limbo Fails", "limbo fail funny", ["limbo"]),
    ("Mattress Slide Fails", "mattress stairs slide fail", ["mattress"]),
    # 2026-12-16 watchdog: Physics Rank maker failed 6x on 12-15 19:40-20:30 UTC ("0 CC BY candidates", 0 Shorts;
    # only 3 of 6 Shorts booked for 12-16). Another batch of physics-explainable themes Funny Rank does not use.
    ("Domino Fails", "domino fall fail", ["domino"]),
    ("Rube Goldberg Fails", "rube goldberg machine fail", ["rube goldberg", "chain reaction"]),
    ("Stilt Walking Fails", "stilt walking fail funny", ["stilt"]),
    ("Pendulum Swing Fails", "pendulum swing fail", ["pendulum"]),
    ("Tug of War Fails", "tug of war fail funny", ["tug of war", "rope"]),
    ("Leaf Blower Fails", "leaf blower fail funny", ["leaf blower", "blower"]),
    ("Pinata Fails", "pinata fail funny", ["pinata"]),
    ("Spinning Chair Fails", "office chair spin fail", ["chair"]),
    ("Barrel Roll Fails", "barrel rolling fail", ["barrel"]),
    ("Inflatable Slide Fails", "inflatable slide fail funny", ["inflatable", "slide"]),
    ("Egg Drop Fails", "egg drop experiment fail", ["egg drop", "egg"]),
    ("Bottle Rocket Fails", "water bottle rocket fail", ["bottle rocket", "rocket"]),
    ("Hammock Fails", "hammock fail funny", ["hammock"]),
    ("Tablecloth Trick Fails", "tablecloth trick fail", ["tablecloth"]),
]
if os.environ.get("FR_THEMES") == "physics":
    THEMES = PHYSICS_THEMES

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def _norm(t):
    return re.sub(r"\s+", " ", re.sub(r"[^\w#\s]", " ", (t or "").lower())).strip()


def load_hist(home):
    p = os.path.join(home, "funny_themes.json")
    try:
        return json.load(open(p))
    except Exception:
        return {}


def save_hist(home, hist):
    p = os.path.join(home, "funny_themes.json")
    json.dump(hist, open(p + ".tmp", "w"), indent=1)
    os.replace(p + ".tmp", p)


def load_dry(home):
    try:
        return json.load(open(os.path.join(home, "funny_dry_themes.json")))
    except Exception:
        return {}


def mark_dry(home, name):
    d = load_dry(home)
    d[name] = dt.date.today().isoformat()
    p = os.path.join(home, "funny_dry_themes.json")
    json.dump(d, open(p + ".tmp", "w"), indent=1)
    os.replace(p + ".tmp", p)


WINNERS = {"Fishing Fails", "Sledding Fails", "Wedding Fails", "Bike Fails"}


def pick_themes(titles, home, n, rng=random, skip=()):
    """Themes not in the last ~30 titles and not used in the last 12 days (oldest-used first)."""
    recent = " | ".join(_norm(t) for t in titles[:30] + titles[-30:])
    hist = load_hist(home)
    cut = (dt.date.today() - dt.timedelta(days=12)).isoformat()
    cut3 = (dt.date.today() - dt.timedelta(days=3)).isoformat()
    # 2026-11-18: a theme that just returned <5 CC BY clips is skipped for 5 days (it was re-searched every 20 min
    # and burned the 100-searches/day limit with no Short made)
    dry = load_dry(home)
    dcut = (dt.date.today() - dt.timedelta(days=5)).isoformat()
    skip = set(skip) | {k for k, v in dry.items() if v >= dcut}
    # 2026-11-18 owner + Studio data: the channel's top Shorts were Fishing (2463), Sledding (1839), Wedding (963) and
    # Bike (916) fails — these come back after 6 days instead of 12 and go first. Same number of Shorts per day.
    wcut = (dt.date.today() - dt.timedelta(days=6)).isoformat()
    ok = [t for t in THEMES if _norm(t[0]) not in recent and t[0] not in skip
          and hist.get(t[0], "") < (wcut if t[0] in WINNERS else cut)]
    rng.shuffle(ok)
    ok.sort(key=lambda t: (t[0] not in WINNERS, hist.get(t[0], "")))  # winners, then never-used first
    if len(ok) < n:  # almost everything used lately → add least recently used themes not in recent titles first
        # 2026-12-11 review: Physics Rank made 'Snow Roof Slide Fails' twice on 12-10 (2nd one in the fallback after
        # the 1st sat in pending/quota_wait, so it was not in `titles` yet). Never reuse a theme made in the last 3 days.
        rest = [t for t in THEMES if t not in ok and t[0] not in skip and hist.get(t[0], "") < cut3]
        rest.sort(key=lambda t: (_norm(t[0]) in recent, hist.get(t[0], "")))
        ok += rest
    if len(ok) < n:  # 2026-12-10 watchdog: every theme was marked dry -> 0 searches, 0 Shorts for a day. Retry the
        # themes that went dry longest ago instead of stopping (a dry theme can have new CC BY uploads by now).
        stale = [t for t in THEMES if t not in ok and hist.get(t[0], "") < cut3]
        stale.sort(key=lambda t: (dry.get(t[0], ""), hist.get(t[0], "")))
        ok += stale[:max(0, n - len(ok))]
    # 2026-11-15 review: Physics Rank ran Ramp Jump, Bike Jump, RC Car Jump, Ski Jump in 3 days (one look).
    # Keep the order above, but move a theme that shares a key word ("jump", "car", "water"...) with the
    # newest titles or with a theme already picked in this run behind the others. Nothing is dropped.
    gen = {"fails", "fail", "physics", "funny", "the", "and", "of", "moments", "best"}
    # 2026-12-15 review: Physics Rank posted Snow Roof Slide, Ski Jump, Ice Fishing and Snow Plow inside 22 h (one
    # winter look, no shared word). Words of one look also count as a shared tag.
    look = {"snow": "#winter", "ski": "#winter", "ice": "#winter", "icy": "#winter", "sled": "#winter",
            "sledding": "#winter", "frozen": "#winter", "snowboard": "#winter", "snowball": "#winter", "snowman": "#winter", "plow": "#winter",
            "skating": "#winter", "hockey": "#winter", "winter": "#winter", "jump": "#air", "trampoline": "#air",
            "diving": "#air", "dive": "#air", "cliff": "#air", "bungee": "#air",
            # 2026-12-24 review: Funny Rank ran Beach + Pool (12-23) and Cliff Jump + Kayak (12-24) inside a day, Physics
            # Rank Dock Jump + Waterskiing 14 h apart — one 'people falling into water' look with no shared word.
            "water": "#water", "pool": "#water", "beach": "#water", "kayak": "#water", "canoe": "#water",
            "boat": "#water", "dock": "#water", "fishing": "#water", "swimming": "#water", "surf": "#water",
            "surfing": "#water", "waterskiing": "#water", "lake": "#water", "river": "#water", "raft": "#water",
            "rafting": "#water", "paddle": "#water", "splash": "#water", "jetski": "#water", "wakeboard": "#water", "tubing": "#water",
            # 2026-12-26 review: Funny Rank ran BMX (12-25 20:15), Skateboard (12-26 00:15), Bike (12:45) and Scooter
            # (17:45) inside 22 h — one 'rider crashes on wheels' look with no shared word.
            "bike": "#wheels", "bmx": "#wheels", "scooter": "#wheels", "skateboard": "#wheels", "motorcycle": "#wheels",
            "kart": "#wheels", "atv": "#wheels", "unicycle": "#wheels", "rollerblade": "#wheels", "longboard": "#wheels",
            "wheelie": "#wheels", "rollerskate": "#wheels", "segway": "#wheels", "hoverboard": "#wheels", "roller": "#wheels"}
    kw = lambda s: {x for w in _norm(s).split() if w not in gen for x in (w.rstrip("s"), look.get(w.rstrip("s")))
                    if x}
    seen = set()
    # 2026-11-21 review: titles are newest first; 5 titles = 1 day on Physics Rank, so 'Ski Jump' came back 2 days after
    # 'Long Jump'/'Box Jump' (AVOID.md 11-19 said no jump theme until 11-26). Look at ~3 days of Shorts.
    for t in titles[:15]:
        seen |= kw(t)
    out, left = [], list(ok)
    while left:
        i = next((j for j, t in enumerate(left) if not (kw(t[0]) & seen)), 0)
        t = left.pop(i)
        out.append(t)
        seen |= kw(t[0])
    # 2026-11-17 review: Physics Rank made 'Science Experiment Fails' and 'Physics Fails' twice on 11-16 — with 16
    # themes every theme is inside the 12-day window, and a theme made earlier the same day is not yet in the
    # uploaded titles, so the fallback sort put it first again. Themes made in the last 2 days always go last.
    two = (dt.date.today() - dt.timedelta(days=1)).isoformat()
    return [t for t in out if hist.get(t[0], "") < two] + [t for t in out if hist.get(t[0], "") >= two]


# 2026-11-07 competitors (fail channels at 250k-1M views/week): the title names the OUTCOME/feeling, not "Ranking …".
# Only for "… Fails" themes (the video is a ranked top 5 of fails, so these deliver). Tried before TITLE_PATTERNS.
FAIL_PATTERNS = [
    "{n} That Went Horribly Wrong 💀",
    "Instant Regret: Top 5 {n} 😂",
    "{n} Ranked From Bad to WORST 💀",
    "Top 5 {n}… #1 Hurts 💀",
    # 2026-11-08 competitors: situation/feeling titles ("HE THOUGHT NO ONE WAS WATCHING 😭" 268k/2 d)
    "{n} Nobody Saw Coming 😭",
    "Worst Day Ever? {n} 💀",
    # 2026-12-14 vidIQ outliers ('funny fails ranked' Shorts): "Ranking Funniest Fail Caught On Camera 💀" 236k/1 wk,
    # "Ranking Most Diabolical Fails Pt. 37 😭", "Ranking The Worst Fails Of The Week 📉🤣" — fresh templates
    "Ranking The Most Diabolical {n} 😭",
    "Ranking {n} Caught On Camera 💀",
    "Ranking The Worst {n} Of The Week 🤣",
]
if os.environ.get("FR_THEMES") == "physics":
    # 2026-12-14 vidIQ outliers (physics Shorts): "RANKING BEST PHYSICS MOMENTS👑" 484k (18 s),
    # "Ranking the Best Physics Moments 🤯" 174k — physics named in the title
    FAIL_PATTERNS += ["Ranking {n}: Physics Wins 👑", "{n} Ranked by Physics 🤯"]


# 2026-12-14 review: 'Ranking X From Bad to WORST' and 'X Ranked From Bad to WORST' are different patterns with one look
# (bike/slip-n-slide 12.5 h apart, physics snow-roof/ski-jump back to back) — a template now also counts as used in the
# last day when any of these key phrases of it is in a recent title (own channel or the sister channel).
TITLE_FAMILIES = ["from bad to worst", "wait for #1", "#1 is wild", "#1 hurts", "horribly wrong", "nobody saw coming",
                  "worst day ever", "instant regret", "top 5", "funniest", "silliest", "ranking crazy",
                  "diabolical", "caught on camera", "of the week", "physics wins", "ranked by physics"]


def sister_titles(repo, n=8):
    """2026-12-14 review: Funny Rank and Physics Rank both posted 'Top 5 X… #1 Hurts 💀' at 12-14 20:15 (11-19 rule:
    no template shared the same day). Newest-scheduled titles of the other channel of this engine."""
    other = "funny" if os.environ.get("FR_THEMES") == "physics" else "money"
    rows = []
    for f in glob.glob(os.path.join(repo or ".", "cloud", "results", other, "*.json")):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        for s in (d.get("shorts") or []) if isinstance(d, dict) else []:
            if isinstance(s, dict) and s.get("publish_at") and s.get("title"):
                rows.append((s["publish_at"], s["title"]))
    return [t for _, t in sorted(rows, reverse=True)[:n]]


def make_title(name, titles, rng=random, other=()):
    used = {_norm(t) for t in titles}
    pats = TITLE_PATTERNS[:]
    rng.shuffle(pats)
    if name.lower().endswith(" fails"):
        fp = FAIL_PATTERNS[:]
        rng.shuffle(fp)
        pats = fp[:2] + pats
    # 2026-11-13 review: "X Fails That Went Horribly Wrong 💀" 4x in two days → least-used template among recent titles first
    recent = [_norm(t) for t in titles[:12] + titles[-12:]]

    def _uses(p):
        a, _, b = p.partition("{n}")
        a, b = _norm(a), _norm(b)
        return sum(1 for t in recent if (not a or t.startswith(a)) and (not b or t.endswith(b)))
    # 2026-12-10 review: 'Worst Day Ever?' and 'That Went Horribly Wrong' twice within 24 h again (12-10/11) — ties in
    # _uses let a template from yesterday win. A template seen in the newest ~8 titles (≈ one day; titles are newest
    # first, titles made in this run are appended at the end) now always sorts after every unused one.
    day = [_norm(t) for t in titles[:8] + titles[-3:] + list(other)]
    day_fams = {f for f in TITLE_FAMILIES if any(f in t for t in day)}

    def _in_day(p):
        a, _, b = p.partition("{n}")
        a, b = _norm(a), _norm(b)
        if any(f in _norm(p) for f in day_fams):
            return True
        return any((not a or t.startswith(a)) and (not b or t.endswith(b)) for t in day)
    pats.sort(key=lambda p: (_in_day(p), _uses(p)))
    # 2026-12-25 review: 'Fetch Fails Ranked From Bad to WORST 💀' (12-25 10:15) came 11.5 h after Funny's
    # 'Ranking Bowling Fails From Bad to WORST 💀' — every template not used in the last day had already been used
    # with "Fetch Fails" (6th fetch Short), so the loop fell through to a same-day template. A numbered variant of a
    # fresh template now wins over any template seen in the last day.
    fresh = [p for p in pats if not _in_day(p)]
    for p in fresh:
        t = p.format(n=name)
        if len(t) <= 50 and _norm(t) not in used:
            return t
    for k in range(2, 10):
        for p in fresh:
            t = p.format(n=f"{name} {k}")
            if len(t) <= 55 and _norm(t) not in used:
                return t
    for p in pats:
        t = p.format(n=name)
        if len(t) <= 50 and _norm(t) not in used:
            return t
    for p in pats:  # all patterns used for this name (rare) → add "Part N"
        for k in range(2, 30):
            t = p.format(n=f"{name} {k}")
            if len(t) <= 55 and _norm(t) not in used:
                return t
    return f"Ranking {name} #{rng.randint(100, 999)} 😂"


def script(rng=random):
    physics = os.environ.get("FR_THEMES") == "physics"
    hook = rng.choice(PHYSICS_HOOKS if physics else HOOKS)
    hook_text = (PHYSICS_HOOK_TEXT if physics else HOOK_TEXT)[hook]
    end = rng.choice(PHYSICS_END if physics else END_LINES)
    pred = rng.sample(PHYSICS_PREDICT if physics else COMMENT_PREDICT, 3)
    cause = rng.sample(PHYSICS_CAUSE if physics else COMMENT_REACT, 2)
    ranks = {}
    for r in range(5, 0, -1):
        tag, _ = rng.choice(REACTIONS[r])
        # 2026-11-14 owner: own commentary on every clip — #5-#3 predict what is coming, #2/#1 react + say why
        line = pred[5 - r] if r >= 3 else cause[2 - r]
        num = NUM_WORDS[r].capitalize() if r > 1 else "Number one"
        ranks[r] = {"tag": tag, "line": line, "say": f"{num}. {line}"}
    return {"hook": hook, "hook_text": hook_text, "end_text": end[0], "end_say": end[1], "ranks": ranks}


def clip_ok(title, desc, kws, loose=False):
    """loose=True (2026-12-23 watchdog): theme keyword in the title is enough, no 'funny word' needed — used only to
    top up a theme that found 1-4 strict clips (money/funny made 0 Shorts for hours: 'themes with <5 CC clips 4')."""
    t = " " + (title or "").lower() + " "
    if any(re.search(r"\b" + re.escape(b) + ("" if b in BAD_PREFIX else r"s?\b"), t) for b in BAD_WORDS):
        return False
    if not any(k in t for k in kws):
        return False
    if loose:
        return True
    return any(w in t or w in (desc or "").lower()[:300] for w in FUNNY_WORDS)
