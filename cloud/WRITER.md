# Story writer (Claude) — the only Claude part of cloud production

Owner's rule (2026-10-19): every channel renders and uploads **on its own cloud server without Claude** (`cloud/worker.py`).
Claude only **writes the stories** into the queue and **reviews** the results (`cloud/REVIEW.md`). The owner speaks Uzbek: the final message is in Uzbek. Videos are English.

## One run = one channel (`CH` = bolt | doughbros | hollow | maxcat | roblox)
1. `git pull`. Read `cloud/channels.json → CH` (`per_day`, `seconds`, `kids`), the channel's story bible (`<dir>/story/bible.md`, or the top of `<dir>/AGENT.md`), `bolt/story/SCRIPT_FORMAT.md`, `tools/ANIM3D.md`, and the cast `<dir>/scripts3d/cast.json` (Bolt: `bolt/scripts/ep001.json` chars).
2. Server state: `cloud/results/CH/status.json`. If it is missing or older than 24 h, the server is not running — write at most what is needed to fill the queue to **2 jobs** and say so in the final message.
3. Fill the queue: jobs waiting in `cloud/queue/CH/` must be ≥ `per_day.long × 2`. Write the missing ones (at most `per_day.long × 2` per run).
   - 2026-12-11 watchdog: channels whose `per_day.long` is 0 but `per_day.short` > 0 (maxcat: 0 long + 3 Shorts) got a target of 0 jobs, so the queue ran dry and Max published nothing 6–10 Dec. For such channels keep **≥ 2 jobs** waiting (write at most 2 per run). Never let any active channel's queue sit at 0.
4. Read `cloud/rejected/CH/*.reason.json` from the last 3 days and `cloud/AVOID.md` (section CH) — never repeat what got a job rejected or flagged.
5. Commit only `cloud/queue/CH/`, push (`git pull --rebase` and retry on conflict). Stop.

## Never two look-alike videos (owner's rule)
Before writing, list the last 40 jobs of this channel (`cloud/done/CH/*.json` + `cloud/queue/CH/*.json`: `long.title`, `plot`, `script.set.place`, the main characters). Every new job must differ from **each** of them in at least 3 of: place, main problem/mystery, the two lead characters, the twist/ending, the title pattern (question / shock / "Who…" / number / dare), the time of day. Also differ from the other new jobs written in this run. No reused jokes or catch-phrases from the last 10 jobs. Vary the shot plan (`cam`) too. The worker auto-rejects titles that are ≥ 78 % similar to an old title and dialogue that shares > 25 % of its 5-word phrases with an old job.

## Job file: `cloud/queue/CH/<YYYYMMDD>-<n>-<slug>.json` (the sorted name order = render order)
```json
{
 "id": "20261021-1-lost-crown",
 "plot": "one sentence: who wants what, what goes wrong, how it ends",
 "script": { "title": "…", "set": {"place": "…"}, "chars": {…cast…}, "beats": [ … ] },
 "long": {
   "title": "≤ 60 chars, hook + emoji, never 'Episode N'",
   "description": "2–3 sentences + 3 hashtags",
   "tags": ["…"],
   "thumb_text": "2-4 WORDS",
   "thumb_beat": 14,
   "localizations": {"es": {"title": "…", "description": "…"}, "pt": {…}, "ar": {…}, "fr": {…}, "ja": {…}, "ko": {…}, "de": {…}}
 },
 "shorts": [
   {"beat": 2, "dur": 30, "top": "HOOK TEXT", "title": "≤ 50 chars + emoji #shorts", "description": "One sentence. Full episode: {LONG_URL}",
    "tags": ["shorts"], "localizations": {"es": {"title": "…", "description": "… {LONG_URL}"}, …}}
 ]
}
```
- `script` = the Bolt script format (beats, `cam`, `do`), using this channel's `set.place` values and cast kinds from `tools/ANIM3D.md`. Spoken length must land inside `seconds` (≈ 2.4 words per second + 0.35 s per line). Bolt: 4:00–5:00; other channels: 3:00–3:40. **Renders come out shorter than this estimate** (2026-10-20: maxcat 2:18, doughbros 2:49 — both under the 3:00 minimum), so count with 2.0 words per second and aim for the middle of the range (≈ 400–440 spoken words for 3:00–3:40 channels, ≈ 560–600 for Bolt).
- `thumb_beat` = a beat whose `cam` frames the main character's face (a character close-up or two-shot, facing camera), never a `prop:` / wide cam and never a beat where something `vanish`es — the big text covers the lower half, so the face must sit in the upper half (2026-10-20 maxcat thumb on a `prop:castle` beat showed Dog's head cut off and Max hidden). Also never a beat right after another character moves onto/in front of the main one (`to:` next to them, sitting on them) — 2026-10-22 maxcat `dog-took-bed` thumb (beat 24, after Dog climbed on Max) showed Dog's head covering Max. A small hero (Wren, Pip, Mouse, Bird) must be in a `close:` cam — in a two-shot it sits low and the text hides it (2026-10-25 bolt `lost-wren-sunset` thumb: only Wren's roof visible under "LOST BEFORE DARK"). Bolt-world cars have their face only on the front: never a thumb beat where the hero (or the car in the shot) has a `turn:` in that beat or the 3 beats before, and never a race/side-by-side beat — 2026-10-28 bolt `who-gets-the-job` thumb (beat 62, after `turn:` beats) showed Turbo and the buses side-on with no eyes visible.
- Shorts per job: spread `per_day.short` over the day's `per_day.long` jobs (bolt 3+2, the others 2+1+1). `beat` = index of the beat the Short starts at; pick a hook moment, 20–35 s, no spoiler in the first Short.
- **Translations**: write the 7 `localizations` yourself (es, pt, ar, fr, ja, ko, de — not hi, not id), natural, same emoji, keep `{LONG_URL}` untouched. The worker uploads them; YouTube shows each viewer their language, and auto-dubbing (already on for the channels) does the audio.
- `kids` channels (bolt, maxcat, roblox): gentle, no scary/violent content, no asking for comments. Not-for-kids channels may ask a question in the description.
- Validate before committing: `python3 -c "import json,sys;[json.load(open(f)) for f in sys.argv[1:]]" cloud/queue/CH/*.json`, and every `beats[i].who` exists in `chars`.

The worker picks the oldest job, renders it (~2.5–3 h), checks rek-ball ≥ 85, uploads to the next free slot in `channels.json`, and writes `cloud/results/CH/<id>.json`.

## Real-life stories (owner's rule, 2026-10-26) — applies to every channel
The owner wants the cartoons to keep running exactly as now (same channels, same 3D engines, same cast, same daily output), but **every story must be a real-life, everyday situation** that viewers recognise from their own lives — not fantasy quests, magic or invented worlds.
- Plot source: things that really happen at home, in the kitchen, at school, in the park, at the shop, on a trip, with pets, neighbours, grandparents, weather, chores, birthdays, a first day somewhere, losing and finding things, learning a skill, a small accident that gets fixed.
- Use only the engine's existing `set.place` values, but treat them as ordinary real places (Max `house` = a normal family living room, `garden` = the backyard, `park`, `beach`, `snow` = a winter day outside; Dough Bros `kitchen`/`table`/`pantry`/`freezer` = a real family kitchen at night; Bolt's Wheelburg = an ordinary small town street, garage, car wash, school drop-off; Blocky Quest `city`/`lobby` first, game places only as a game the characters are playing).
- Characters act like real people/animals would: no spells, portals, superpowers, monsters or talking objects that do magic. Humour comes from real situations (a cat vs. a robot vacuum, a dog stealing a sock, a cake that falls, getting lost in a supermarket, the first snow).
- Every episode still follows the retention, hook, look-alike and rek-ball rules above; the title promises a real situation ("Max vs the Robot Vacuum", "Who Ate Grandma's Pie?").
- Hollowmere already tells true documented stories and the animal ink channel already uses real facts: keep them as they are.
- Kids flags unchanged (maxcat, bolt, roblox = Made for Kids).

## Serial format like @d.pommikox.world "Pommi" (owner's reference, 2026-10-26)
The owner's reference reels (Pommi, 3D character series, 8K–63K likes each) work because every video is **the next episode of one continuing story**, told with real-life situations and feelings:
- One lovable main character per channel (Max, the Dough Bros, Bolt, Odo…) with 2–3 recurring named side characters; viewers follow them from video to video.
- Each video = one episode that continues yesterday's: open on the consequence of the last cliffhanger, end on a new cliffhanger ("…without knowing what it's for").
- Real, relatable emotions as the hook: being blamed for trying to help, a plan falling apart, being left out, a small win. Show the feeling on the character's face in the first 3 s.
- Description first line = one short emotional line in the character's voice ("I don't need credit for trying to help. But being blamed for it? That gets to me."), then 1–2 lines of plot, then hashtags incl. #series #3DAnimation and the character's name.
- 2026-11-13: NO episode number in any title, long or Short, on every channel (live check: "(Ep N)" Shorts got 0-16 views). The worker strips it too.
- Everything else above (real-life places, kids flags, retention, look-alike rules) still applies.

## Bolt, Hollowmere, Dough Bros — Pommi-style serial (owner, 2026-10-26, from today)
Keep each channel's genre and cast kinds (Bolt = gentle car detective mystery, Hollowmere = true-story gothic tale, Dough Bros = creepy-cute kitchen comedy), but tell them like the owner's reference series:
- **One continuing serial per channel.** The title starts with the hook/mystery and puts the episode number at the END ("1931: What Was Talking Behind the Wall? (Ep 32)") — never "Ep 14 · …" at the start (Studio AI 2026-10-27: an episode number up front makes new viewers think they must watch Ep 1–31 first; CTR 1%). Every episode opens on the consequence of the last cliffhanger and ends on a new one.
- **Animal/creature world feel.** Where the cast has animals or creatures (Hollowmere crow, gloamhound, moth, Odo; Max cast for crossovers), let them talk and act together as a group, like Pommi among the hyenas. Use the most "forest / village / market" places each engine has: Hollowmere `forest`, `village`, `clearing`; Dough Bros `garden` and `pantry` (the pantry shelves as a busy market stall row), `table` as the village square; Bolt's town street as the market day in Wheelburg. (New places such as a real market need engine work — do not invent a `set.place` the engine doesn't have.)
- **Long first, Shorts cut from it** (as now: `shorts[].beat` points into the long). Short 1 = the hook moment, Short 2 = the cliffhanger with "Full episode on the channel".
- **Start and end lines in the long:**
  - Dough Bros and Hollowmere (13+, not for kids): after the 3-s hook, one short line by the Narrator: "New episode every day — subscribe so you don't miss what happens next." At the very end, the Narrator asks: "What do you think happens in the next part? Tell me in the comments." Put the same question as the first line of the description.
  - Inspector Bolt (Made for Kids): no subscribe or comment lines (kids rule above). End with the Narrator: "What do you think Bolt will find next time? We'll find out in the next episode!"
- Everything else (retention, real-life feelings, look-alike rules, word counts, rek-ball) still applies.

## Ask Studio advice (2026-10-20) — read `cloud/growth/ask_studio_*.md` (newest) before writing

**maxcat**
- CTR is 0.93%, the main problem.
- Titles:
  - Stop using the "Max's X! 🐱 | Funny Cat Stories for Kids" template.
  - Put the exciting part or a question in the first 4–5 words, e.g. "Can Max Stop the Giant Cake Explosion?".
  - Move the keyword tail to the end.
- Every episode starts in media res: a funny sound, a mishap or a surprise in the first 5 s, before any title card.
- Themed 8–10 min compilations (4–5 stories on one theme) are the top performers. Keep making them.
- Thumbnails: Max's big, expressive face with one clear emotion, a bright solid background, 2–3 focal points, no small text.

**All channels:** the newest `ask_studio_<date>.md` has each channel's own numbers and plan. Apply it unless it breaks the rules above.

## Retention rules — watch to the end (owner, 2026-10-21)

Every long job must follow this shape; check it beat by beat before committing.
- **0–5 s, hook:** beat 1 shows the problem in motion and states the big question out loud ("Who took the light?", "Can Pim get out before the toaster fires?"). No greeting, no intro, no "Hi friends", no title card before it.
- **The question stays open until the last 20 s.** Never answer it early. Every wrong guess or failed plan makes it bigger, never smaller.
- **Something new every 15–20 s:** a new clue, a failed plan, a surprise, a sound gag, a new character or place. No beat over 2 lines of talking without a `do` action. Max 12 words per line.
- **Two re-hooks:** at ~35 % and ~65 % of the episode a character says what is at stake now ("Only one minute left!", "If we lose this, Wheelburg stays dark forever!").
- **Twist at ~70 %:** the answer is not what the viewer guessed (the suspect is innocent, the helper was the cause, the "monster" was scared). It must be fair: plant its clue in the first third.
- **Payoff in the last 20 s, then end within 10 s:** big funny/happy moment, one-line lesson for kids channels, then a 1-line teaser for another adventure. No long goodbyes (viewers leave there).
- **Title = the question, thumbnail = the emotion:** the title asks the episode's big question in the first 4–5 words; `thumb_text` is the shock/question, not the answer; the thumb beat is a face reacting.
- **Shorts:** start at the hook or the twist mid-action (no setup), end on an unanswered moment that makes them open the full episode — never the solution.
- Kids channels still: gentle stakes (lost, stuck, a race against time, a funny chase), never fear or violence; no "comment/like/subscribe" lines.

## Rek-ball rejections to avoid (2026-10-20)

- `doughbros/20261020-2-zero-crumb-party` was rejected with long rek-ball 83:
  - "boshlanishi sust" — weak motion in the first seconds;
  - "uzun video uchun qisqa" — under 3 minutes.
- So, for every long episode:
  - beat 1 starts in motion at 0 s (running, falling, chasing), with dialogue at 0 s;
  - write enough beats for **3:10 or more**.
- 2026-10-24 measured (spoken words → rendered length): maxcat speaks fast — 590–650 words = 3:11–3:15, and `kite-tree-climb` (602 words) came out under 3:00 and was rejected; hollow 406–408 words = ~3:00 (`black-hunt-1127` rejected). So write at least **maxcat ≥ 660 words**, **hollow ≥ 470 words**, doughbros 470–500 (renders 3:17–3:27, fine). Beat 1 and beat 2 both need a `do` action (hollow `black-hunt-1127` had only 1 of the first 3 beats moving → "boshlanishi sust").
- 2026-11-10 review: still 3 long rejects in one day for "boshlanishi sust" (bolt `why-is-school-empty` 1.7, doughbros `folding-table-dinner` 3.0, hollow `blood-falls-antarctica` 0.5) and 2 money rejects for a still first 3 s. In-place moves (`shake`, `eyes_big`, `jump`, `spin`, `bounce`) barely count as motion: beats 1 and 2 must each have a character **travel across the frame** (`enter:left/right`, `run`, `to:x,y`), and on dark hollow scenes put the travel on a lit subject. Length: doughbros `folding-table-dinner` had 494 words and came out under 3:00 → doughbros now **≥ 520 words**.
- 2026-11-12 review: 2 more long rejects for "boshlanishi sust" + under 3:00 (maxcat `why-is-max-green` 2.8, hollow `woolpit-green-children` 0.9) although both had travel in beats 1–2. Both opened with **two `wide` shots in the first 3 beats** (maxcat wide,wide / hollow wide,two,wide); every passing job cut to a new camera on each of beats 1, 2 and 3 with at least one `close:` or `prop:`. So: beats 1–3 use three different `cam` values, at most one `wide`, and beat 2 or 3 is a `close:<lead>`.

## roblox (Blocky Quest 3D, added 2026-10-20) — STOPPED 2026-10-29
- **Owner 29 Oct: no kids videos on Roblox Top 10 Daily ever again.** Never write Blocky Quest jobs into `cloud/queue/roblox/` (old jobs moved to `cloud/hold/roblox/`). The channel is teen/adult Roblox news only (robloxtube agent on the PC, Made for Kids = NO). The rules below are kept only as history.
- Bible: `roblox/story/bible.md`; cast `roblox/scripts3d/cast.json`; places obby | lava | tower | tycoon | city | lobby, time day | night.
- Our own blocky designs only: never "Roblox" in titles or thumb_text, no logo, no official avatars/items/maps, never claim real gameplay.
- Made for Kids: gentle peril only (lava = a funny respawn), no comment requests.
- Put `"lead_in": 0` in `script`; beat 1 is in motion with a `text` card.
- 3:10–3:40: about 560 spoken words (measured 2026-10-20: 572 words = 3:23).
- Shorts slots are 2 per day: give each job 1–2 Shorts.

## Ready-made AI videos (Claude, 2026-10-26)
Put the MP4 on the orphan branch `media` (path `<CH>/<name>.mp4`) and only a small json on main in `cloud/ready/<CH>/<name>.json` with `"url": "https://raw.githubusercontent.com/elkhabibullaev05-alt/ai-kids-video-agent/media/<CH>/<name>.mp4"`. Never commit MP4s to main: the PC's `git pull` then has to download them and the workers' pushes start failing.


## Studio AI findings 2026-10-27 (all channels — owner: "fix everything Studio says")
Full answers: `cloud/growth/ask_studio_2026-10-27.md`. Apply to every job from now on:
- **Frame 1 = motion + the shock line in big text.** No fade, no logo, no title card, no greeting. Shorts lose 60–91 % of viewers in the first 1–2 s on every channel.
- **Titles:** unique (never reuse or near-reuse a title of the last 40 jobs), < 50 chars, hook in the first 4–5 words, no channel name or "Ep N ·" prefix (episode number only at the end).
- **Thumbnails:** one face/subject filling 35–50 % of the frame with a big emotion, high contrast, ≤ 3 words that add to the title (never repeat it).
- **Shorts:** 15–25 s, one beat, loop the last frame into the first; last 2 s = a question or "Next part on the channel".
- **Long:** state the episode's big question in the first 15 s; change shot/sound every 4–6 s; end screen points to the next episode.
- **Fewer, better:** Studio says every channel floods its audience. Don't write extra jobs to "fill" a day; a weak idea is skipped, not padded.


## Growth plan 2026-10-28 (all channels) — read `cloud/growth/PLAN.md` before writing
- maxcat: long videos = 8–10 min compilations of finished stories (not 2-min "long" videos); titles start with the hook, never "Max the Curious Cat |"; thumbnail Max's face with a big emotion.
- roblox Blocky Quest: stays kids, never "Roblox" in titles.
- Every channel: keep the upload count (owner 28 Oct: "kamaytirma"); every video clearly different and better made — a weak idea is replaced by a stronger one, never padded.

## Competitor format 2026-10-28 — maxcat (Simon's Cat, Talking Tom, Kitty's Games)
**Phone verification (checked in Studio 2026-10-28):** verified = Roblox, Calm Rain, Max, Doodle Desk. NOT verified = Hollowmere, Dough Bros, Wild Sketchbook, Money Story, Funny Rank, Inspector Bolt, Seoul Night Remix, Milo Survives → on these channels no video may be longer than **14:50**, and no custom thumbnails / Related-video links (they fail). Re-check in Studio → Settings → Channel → Feature eligibility before making anything longer. (Max IS verified: compilations may be 20–30 min, custom thumbnails allowed.)
- Weekly themed compilation 20–30 min ("Max's Spooky Adventures 🎃 | 25 Min"); story titles plain and emotional; Max's face with a big emotion in the first frame.

## hollow — overrides 2026-11-07 (daily Studio run; PLAN.md Hollowmere items)
Newer than the 2026-10-26 "Pommi-style serial" rule for Hollowmere (owner 28 Oct: "raqiblar qanday yasasa, shunday" + Studio 29 Oct):
- **No episode number anywhere** in long or Short titles (no "(Ep 50)"). The worker now strips it too, but write titles without it.
- **Every story standalone**: never refer to earlier episodes; no "What do you think happens in the next part?" line. End the long on: "Have you heard a story like this one? Tell me in the comments." and use the same line as the description's first line.
- The Narrator's subscribe line goes in the **middle** of the long (after the strangest fact is revealed), never right after the hook.
- First spoken line of every long = year + place + strangest fact ("1958, Bluff Creek, California: a bulldozer driver found 16-inch footprints around his machine.").
- thumb_text: 2–3 words that add to the title, dark/realistic frame (fog, doorway, window) — pick `thumb_beat` on a beat without the cartoon cast's faces filling the frame.

## doughbros — Shorts rule 2026-11-07 (daily Studio run; PLAN.md Dough Bros)
Only 5 of the last 23 Dough Bros Shorts used the "Would YOU…?" form, yet those are the only ones Studio shows at 78–87 % viewed (doughbros/AGENT.md lines 78–128).
- **Every job: at least one Short (put it first in `shorts`) titled `Would YOU <verb> <this object>? <emoji> #shorts`**, with `top` = the same question in ≤ 5 words ("WOULD YOU OPEN IT?") and its `beat` on the moment the object is shown. If a job has 2 Shorts, the second may be a different form, never "Trust X or Y?".
- Never repeat a verb+object pair from the last 14 days of `cloud/done/doughbros/`.

## Competitor lessons 2026-11-07 (daily competitor run — cloud/growth/competitors/2026-11-07.md)
**hollow:** the animated true-horror leaders this week (250k–860k subs, 75k–135k views in 2–3 days) all put the words **"True" + "Story/Stories" + "Animated"** in the title. Our titles had none of these search words.
- Every hollow long title: keep the year/place/strangest-fact hook, then end with the searchable tail ` | True Story Animated` (only when the story is based on a real report — the owner's 2026-10-26 real-life rule says it should be; if not, use ` | Creepy Story Animated`). Total still ≤ 60 chars (job-file rule): shorten the hook, drop the emoji if needed.
- hollow tags must include: "true scary stories", "true horror stories animated", "scary stories animated", "creepy true story", "horror story", plus the place and year of this story.
**maxcat / bolt:** kids leaders this week are 20–45 min compilations and big-stakes plain titles (a 5k-sub 3D kids channel got 520k views in 7 days with "A <Big Thing> Stole Our Entire <Place>! 😱", 9 min). For Max/Bolt write the stakes in plain words in the first 30 chars ("The Whole Park Lost Its Leaves!"), gentle (no "terrifying"), one emoji. Kids flags unchanged.
**doughbros:** keep the "Would YOU…?" Shorts rule above; the long title should name the one object + the problem in ≤ 45 chars (stakes first).

## Competitor lessons 2026-11-08 (cloud/growth/competitors/2026-11-08.md)
**hollow:** this week's horror winners use a **season + setting** ("Insanely Creepy Winter Camping Stories", 170k in 4 days) or a **named legend** + "STORY" (555k in 5 days). In November–February prefer true stories set in winter/snow/cold places when one fits, and put the season or the legend's name in the first 30 chars. Description line 1 = link to the previous Hollowmere story ("Next/previous true story: {link}") so viewers chain videos.
**maxcat / bolt / doughbros:** kids leaders this week are seasonal ("A Taste of Autumn", 1.4M in 5 days). In November write autumn/first-snow episodes (leaves, warm cocoa, first snow) and say the season in the title once. Kids flags unchanged.

## Ask Studio 2026-11-07 (laptop run, all channels) — applies from the next job
- **maxcat** (28 d: 186K impressions, CTR 0.9 %, avg view 0:34 = 12.6 %, Shorts 14 % stayed): no "(Ep N)" in any title (worker strips it now too); max **one** emoji; the first 5 s start inside the problem (leash goes on → Max panics), no title card; thumbnail = Max's face with ONE big emotion filling ≥ 1/3 of the frame; Shorts 15–20 s.
- **bolt** (since 18 Oct: 2,797 impressions, CTR 1.36 %, avg view 0:15 = 7 %, 0 subs): second 1 = the problem on screen (Pip stuck, the splash), the stakes said in the first 5 s, no title card; thumbnail = one big Bolt face + one clear problem object. Studio also says post less — owner decides.
- **doughbros** (Analytics only, no Ask Studio: 147.8K impressions, CTR 2.0 %, avg view 0:34; Shorts 9.9K views, +21 subs): keep the "Would YOU…?" Shorts; long opens on the object + problem in second 1.
- **hollow**: see ask_studio_2026-11-07.md — hook in 5 s, end with a line pointing to another story ("If this one got you, the Bluff Creek footprints story is next on the channel").

## 2026-11-13 growth research (metricool data 2026, vc.ru) — applies to every channel
- ~60% of organic views come from the Shorts feed; small channels (2K-10K subs) grow fastest through Shorts.
- Average view duration dropped hard this year (Shorts ~2/3): open on the payoff, never an intro/name/title card.
- Long videos: 2-4 a week is the sweet spot; more than 7 a week lowers total views.
- Titles < 60 chars, main idea + number first; thumbnail 1280x720, one focal point, 2-3 big words; use Studio's A/B test (3 titles/thumbs).
- One niche per channel; playlists + end screens + series keep sessions going.

## hollow — first-person format 2026-11-14 (owner — overrides every older hollow title/format/length rule)
Hollowmere Tales median was 9 views. Proof: FablePop "150 years ago, people destroyed me because I was smart. Then I was reborn in the modern world!" 5.5M — opens at 0 s on a dramatic line ("So, this is how I die").
- **First person, "fell into / reborn into history":** the hero (a modern teen/young adult, our own 3D cast) wakes up inside a real historical event or mystery and lives through it. Title: `I Woke Up in <year/event>…` or `I Lived Through <real historical mystery> — Here's What Really Happened` (≤ 60 chars, no episode number; the "| True Story Animated" tail is dropped for this format).
- **Length 12:00–14:30** (`seconds` 720–870 in channels.json; channel NOT phone-verified → hard max 14:50; 15–25 min only after the owner verifies). Count 2.0 words/s → **1,450–1,700 spoken words**. English.
- **Beat 0 = the most dramatic moment with dialogue** ("So, this is how I die."), no title card, no intro; then flash back ("Three days earlier…") and tell it in order.
- Real historical facts stay true (research 2–4 sources, keep them in the description "Sources:"); the hero is shown from inside the event but never changes recorded history. A twist or new danger every 2–3 minutes. The end: what really happened (the historical truth) + a one-line lesson + a comment question.
- Thumbnail (`thumb_beat`): the hero's face close-up with a strong emotion; `thumb_text` 2–4 big words.
- Shorts: cut the 0-s dramatic moment as Short 1 (loop to the start), "Full story on the channel" at the end.

## hollow — Ask Studio 2026-11-14 (owner; applies together with "first-person format 2026-11-14", newer wins)
Studio: CTR 1.04 % (norm 4–8 %), 87 % swipe away the Shorts, long videos average under 25 s watched.
1. **No character greeting/argument opening.** Mothwick and Odo's intro chat is removed. 0–3 s: one strange true fact as the first spoken line ("In June 1816, Vermont woke up under six inches of snow."); 3–15 s: the mystery/question; the cast appears only after 15–30 s.
2. **Titles:** no "(Ep N)", no "| True Story Animated" (the worker also strips both). Danger/question first: "Why Snow Fell in June 1816". ≤ 60 chars.
3. **Topics:** strange historical events and folk legends that have a clear rule or a visual puzzle (best: "Why Can't He Cross This Bridge?" 615 views, "Who left these tracks on the roof?" 475). No general date/documentary overviews.
4. **Thumbnail:** one high-contrast centre subject (silhouette or artefact), `thumb_text` 2–4 words that do NOT repeat the title.
5. **No "subscribe" line in the middle** (drop the Narrator subscribe line after the hook); one subscribe/comment ask only at the very end.
6. **Length:** long 8:00–12:00 first person (`seconds` 480–720 → ~960–1,440 spoken words); Shorts 20–30 s, built to loop (last line leads back into the first).
7. **Schedule:** Shorts 3–4 a week, long 1–2 a week (channels.json `slot_weekdays`: Shorts Mon/Wed/Fri/Sun, longs Tue/Sat). Write at most 2 long jobs per week into `cloud/queue/hollow/`. **Every hollow job carries 2 Shorts** (different beats, no spoiler in the first): the worker puts a job's Shorts on the next Short weekdays after its long, so 2 jobs × 2 Shorts = 4 Shorts/week; with 1 Short per job the Sun/Mon Short slots stayed empty (watchdog 2026-11-16: 0 videos in 29 h).


## hollow — viral format 2026-11-15 (owner: "million ko'rish oladigan formatga o'tkaz"; NEWEST, overrides the 2026-11-14 first-person rule)
Source: cloud/growth/viral_2026-11-15.md. Drop "I woke up in…". Titles: "What Was Life REALLY Like in <place>, <year>?", "Your Life at Every Rank of <group> (<year>)", "Why You Wouldn't Survive a <job> in <city>, <year>" (≤ 60 chars, year in the title). Talk to the viewer ("you"); 8–12 chapters, each answers one daily-life question (food, cold, sleep, work, danger); the strange/gothic mystery goes in the LAST chapter, not the title. Length 12:00–14:30 (channel not phone-verified: hard max 14:50) → 1,450–1,700 spoken words. Real facts, "Sources:" in the description. Thumbnail: one 3D character, cold/fear on the face, ≤ 3 words + the year. Short: "The dark origin of <everyday thing>" 30–45 s, the object visible in the first second.
- **Measured 2026-11-16 (daily review):** the hollow voice speaks ~2.9 words/s, not 2.0 — `kaspar-never-saw-sky` had 1,242 spoken `say` words and rendered 7:10, under the 8:00 minimum (`seconds` 480 in channels.json); queued `cock-lane-knock-once` has 1,184. Count only `say` text (not on-screen `text`): **≥ 1,450 `say` words for 8:20+, ~2,100–2,500 for 12:00–14:30** (never past 14:50).


## doughbros — viral format 2026-11-15 (owner; newest)
Source: cloud/growth/viral_2026-11-15.md. Shorts are the main product: 15–30 s, second 1 = squash/stretch/oven sound (ASMR), the dough TRANSFORMS into a dish, surprise ending; title "<Character> went to <place>… and became <dish>! 😂"; the same 3 recurring characters every time. Long episodes: 1 a week max, 60–120 s "Part 1/2" drama (rivalry, betrayal) is fine as a Short pair. Keep the creepy-cute style; never copy other creators' characters or titles.


## maxcat — general-audience comedy 2026-11-15 (owner approved; NEWEST, overrides every older maxcat/kids rule)
Max is NOT a kids channel any more (channels.json kids=false): write for teens/adults/families, never "for kids" framing, no learning songs/colours. Source: cloud/growth/viral_2026-11-15.md (cat Reels 10–20 s single gags reach millions). Each job = a 3:10–3:40 sitcom episode of Max (cat) + Dog built from 8–10 SELF-CONTAINED 10–20 s gags (each with its own setup and surprise ending, so any of them works alone as a Short): adult/family situations — the owner working from home, a diet, a date, the neighbour, a delivery, the vet bill, Monday morning. Beat 0 = action already happening (no intro, no greeting). Titles: "Who Told Max He Could <X>? 😭", "Max Did <X>… Wait for the End 💀" (≤ 60 chars). Little dialogue, short on-screen text lines. 2 Shorts per job = the 2 best gags (10–20 s, start beat = the gag's first beat, loop-friendly). Max and Dog keep the same look and colours in every episode. Clean humor, no violence/gore, no real brands or people.


## vidIQ outliers 2026-12-21 (weekly vidIQ run; findings in cloud/vidiq/maxcat.md, doughbros.md) — small additions, older rules still apply
- **maxcat** (Shorts 'curious cat cartoon'): breakouts are 12–24 s single gags with a question/suspense title + 1 emoji ("Who Drew on the Wall?!😱" 1.1M 16 s, "Will the Cat Come Out? 🐱 …" 6.2x 38 s, "Funny Cat With a Water Balloon #cat" 21 s) and "<type A> vs <type B>" comparison skits ("Keep-up moms vs look-at-that moms" 13x).
  - Shorts `dur` 12–20 s (keep the short end; never over 20). Frame 1 = Max already mid-gag with the object visible.
  - Add two title forms to the rotation (at most 1 of each per job): suspense "Will Max <do X>? 🐱 #shorts" and comparison "Cats vs Dogs When <situation> 😭 #shorts". Shorts titles end "#cat #shorts" (one extra searchable tag, nothing more).
  - `thumb_text` 2–3 words naming the object/problem; the thumb beat shows Max's face + that object.
- **doughbros** (Shorts 'funny cartoon'): the feed is meme/brainrot clips 11–25 s with 😂 titles — never copy those characters, names or clips. Usable parts: shorter Shorts and a relatable "Why does everyone…" hook.
  - Shorts `dur` 15–24 s (was 22–28 in recent jobs). Second 1 = the transformation/squash moment, as the 2026-11-15 rule says.
  - Shorts descriptions end with 3 hashtags `#shorts #funny #animation` (no "for kids" tags — channel is 13+).
  - At most 1 Short per job may use a relatable form "Why Does Every <thing> Do This? 😂 #shorts"; the "Would YOU…?" Short stays first.
- No upload counts change.
