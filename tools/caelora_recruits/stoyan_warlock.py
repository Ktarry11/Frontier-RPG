# -*- coding: utf-8 -*-
"""Stoyan Kolev (stoyan_warlock): Waves 2 and 3, his group lines and voice sheet. The Caelora route, 18 Dec 2026.

Kyle, 18 Dec 2026: "Make him gay please", and "Feel free to include Stoyan into 'the 5' and Rafa. So he can get scenes
even benched when I knock on the barrels in orgrimmar. He'll join unlike rafa who jokes and watches." So his "bench_five"
lines join in rather than heckle, and his "five_guest" scenes (tools/group_lines/_ensembles.json) are flirty and warm,
fade to black, all behind the barrel lock (world/five_lock.py). With the lock shut he's an ordinary recruit."""
RID = "stoyan_warlock"

VOICE = """# Stoyan Kolev: voice sheet

From his record (tools/writing/caelora_recruits.py) and his Wave 2 and Wave 3 lines. Rodhaven, on the East Bank between
Rodmaster Elin Harrowgate and Kasimir Doyle, keeping the town's rods earthed. Profile: docs/recruits/stoyan_kolev.md.

- **Rhythm:** level, dry and unhurried, a man who's said the same safety rules ten thousand times and still means every
  one. Short plain statements, then a slow grin. Flirts openly and kindly with men he likes, the way a man of fifty who
  stopped hiding at thirty does. Not Einar (an Icelandic power engineer, cheerful and technical) or Diego (a phone fixer,
  quick and improvising): Stoyan climbed the towers, and he's been hit by lightning, and he doesn't hurry near anything
  that hums.
- **Words, across his whole life:**
  - The lines: twenty-six years with the grid company on the Thracian plain, 110 and 400 kilovolt towers, climbing,
    insulators, earthing sticks, "every wire is live until you've earthed it yourself", the strike in 2009 that left a
    red fern on his neck (he calls it the lightning's handwriting). About a third.
  - His son: Nikolai, twenty-four, on his ground crew that morning, who sang in the truck and tied a martenitsa on his
    father's wrist every first of March.
  - Home: Plovdiv, the Old Town on its hills, the Kapana quarter, Plamen (his partner of twelve years, a pastry chef who
    makes the best banitsa in the city, still there), Vesela (Nikolai's mother, a friend), rakia, shopska salad,
    kebapcheta, the first of March and Baba Marta.
  - Bulgarian, lightly: "Hayde" (come on, let's go), "Bravo", "Mersi", "Nazdrave" (cheers), "sladak" (sweet one) for
    men he's flirting with, "bate" for an older man. He nods for no and shakes his head for yes, and it confuses
    everyone. ASCII only. Never phonetic dialect.
- **Humour:** dry and electric, about current and about men.
- **To a group:** "team", "my beauties" when the five are in earshot, never "guys".
- **Never:** touches anything that hums without earthing it; goes up anything alone; talks about the Press Yards, until
  his arc lets him.
- **Instead of talking:** rubs the red and white thread on his wrist, or lays a hand flat on a rod to feel it.
- **Arc: let_go** (ties Nikolai's martenitsa beside his own on the last tree that blossoms on the Drowned Terraces).
  **Alt: burnout** (climbs the great rod in every storm, alone, until somebody has to talk him down).
- **With the five (Kyle, 18 Dec 2026):** he JOINS, behind the barrel lock: from the bench he flirts and invites himself
  in, and his scenes with any of the four are warm and flirty and fade to black. With the lock shut, nothing.
"""

WAVE2 = {
 "bond": {
  "home": "Rodhaven",
  "dials": {"warmth": 1.2, "nerve": 1.5, "pride": 1.0, "restless": 0.7},
  "likes": ["dungeon", "town"],
  "dislikes": ["quest_abandoned", "wipe"],
  "stages": {
   "stranger": "Don't touch that rod, please, it isn't earthed yet. Stoyan Kolev, lineman, and that's your first and last safety talk.",
   "acquaintance": "Plovdiv, in Bulgaria, a city on seven hills that's older than Rome. Twenty-six years I climbed towers for the grid company on the plain outside it.",
   "companion": "That morning I was forty metres up a 110 kilovolt tower changing insulators, clipped on, and the sky went white. When it cleared I was clipped to the top of a Kharad rod in the middle of this storm, and the ground crew wasn't under me any more.",
   "friend": "My son Nikolai was on the ground crew. Twenty-four, my apprentice, singing in the truck all the way out of Plovdiv. I came through up a rod, and he came through somewhere on the ground, and I've looked at every face off every skiff since.",
   "sworn": "Linemen have one rule older than all the others. Nobody goes up alone, ever, and somebody on the ground always has your rope. Mine's in your hands now, sladak."
  },
  "moments": [
   {
    "id": "the_thread",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's sitting under the great rod with his sleeve pushed up, rubbing a frayed red and white thread on his wrist between his finger and thumb.",
    "options": [
     {"text": "What's the thread?", "trust": 12,
      "reply": "It's a martenitsa. On the first of March you tie one on the people you love, for health, and you wear it until you see a stork. Nikolai tied this one on me, and I never saw a stork."},
     {"text": "It's falling apart.", "trust": 0,
      "reply": "Then it falls apart on my wrist, where he put it. I'm not taking it off for anybody."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's flat on his back in the mud, laughing very quietly at the sky.",
    "line": "Second time in my life I've been knocked flat and got up again. The sky owes me a drink.",
    "options": [
     {"text": "What was the first time?", "trust": 8, "mood": 4,
      "reply": "Lightning, in 2009, on a tower in the Rhodopes. It wrote its name on my neck, look, and I was back up a tower in a month. Hayde, up, all of you."},
     {"text": "Stop laughing and get up.", "trust": 2, "mood": 2,
      "reply": "If you don't laugh after that, you cry, and I'm too old and too handsome to cry in a puddle."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "Same ground, same fights, same puddles. A lineman gets restless if nothing's humming.",
   "leaving_good": "Good work, team, and everyone's still in one piece. I'm going back to check Elin's rods.",
   "leaving_bored": "Walking circles isn't work, it's exercise. Come and find me in Rodhaven when there's a job.",
   "after_wipe": "Nobody touch anything yet. Breathe, check yourselves, then check each other.",
   "wipe_warning": "That's twice we've gone down. On the lines, after the second fault, you shut it off and find out why.",
   "wipe_leave": "Ne, that's enough, I'm going back to Rodhaven. You don't put your hand on the same live wire three times.",
   "zone_warning": "This place hums too loud for us yet. Back off before it notices.",
   "zone_leave": "I'm going back to Rodhaven, where the rods are earthed and the beer's warm. Are you coming with me?",
   "gear_refuse": "Mersi, but no. This robe's been rained on so much it's practically part of me now.",
   "gear_taken": "Take it, take it. I've worked up a tower in January in less.",
   "gear_short": "This is as thin as a bad insulator. Find me something heavier, I'm not twenty any more.",
   "gear_upgrade": "Bravo, look at that! Good work, and somebody's hands knew what they were doing.",
   "back": "There you are. I kept a rope on the ground for you the whole time, and now I can coil it.",
   "send_word": "Stoyan has sent word from Rodhaven. Every rod on the East Bank is earthed, and he's ready to go.",
   "walkout_talk": "I walked off the job, and a lineman never leaves the crew on the ground. Sit down, and I'll tell you why.",
   "neglect": "I've waited so long I re-earthed every rod in Rodhaven twice. Elin's started calling me her husband.",
   "asked_to_stay": "One more day, then. After that Elin needs her rods checked before the big storm.",
   "on_break": "Stoyan is checking the rods on Rodhaven's East Bank with Rodmaster Elin Harrowgate. He'll be ready again in a few days.",
   "mail_yes": "Your letter came on Doran's skiff, soaked through, and I dried it on the stove to read it. I'll be in {town} in a few days.",
   "mail_later": "Not this week, the storm's building and Elin needs every pair of hands on the rods. Ask me again soon.",
   "mail_see_me": "That's something you say to a man's face, not on wet paper. Come to Rodhaven and say it there.",
   "quest_abandoned": "We walk away from it half finished? On the lines, half finished is how somebody gets killed."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Hayde, somewhere dry first, then something hot, and then I'll look at their wiring.", "kind": "open"},
   {"text": "They won't have any wiring, but I'll look anyway, it's a habit.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Line's dead, job's done, and every one of you came down off the tower. Bravo.", "kind": "open"}],
  "boss_down": [{"text": "Earthed it. That's the last time it hums.", "kind": "reply"}],
  "close_call": [{"text": "Back, back, everybody off the line, now!", "kind": "open"}],
  "zone_arrive": [{"text": "Feel that on your teeth? Something here is carrying a charge.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "middle", "humour": "dry", "manner": "blunt", "pace": "careful",
  "is": ["worker", "outdoors", "honest", "patient"],
  "likes": ["careful", "honest", "funny", "worker"],
  "dislikes": ["reckless", "showoff"],
  "tags": ["machines", "parent", "sky"],
  "warm_to": ["einar_tinker", "ileana_necromancer", "doina_starcaller", "tarek_templar"],
  "wary_of": ["emiliano_pyromancer"],
  "spar": ["luka_stormbringer", "diego_tinker"]
 },
 "lines": {
  "meet": "Stoyan Kolev, from Plovdiv, a lineman. Twenty-six years up the towers, one lightning strike, and I'm still better looking than the tower.",
  "meet_neighbour": "You walked under Elin's great rod during a storm last week. Don't do that, please, I'd have had to scrape you off the cobbles.",
  "ask_home": "So, what's your town like? Was there anything there worth climbing?",
  "ask_work": "Hands or a desk, back then, which was it? Tell me about the job.",
  "answer_home": "Plovdiv, in the south of Bulgaria, a city on seven hills with a Roman theatre in the middle of it where they still put on operas.",
  "answer_work": "Lineman for the grid, twenty-six years. You climb the towers, you fix what the weather broke, and you don't die, in that order.",
  "chat_food": "Banitsa, warm, the way Plamen makes it at his bakery in Kapana, with white cheese and too much butter, and a cup of ayran on the side.",
  "chat_sleep": "Like a stone, after a day up a tower. Here the storm keeps going all night and I wake up counting the seconds between the flash and the bang.",
  "chat_missing": "The first of March, everybody in the city with red and white threads on their wrists, and the old women at the market tying them on strangers for luck.",
  "chat_here": "Forty metres up, clipped on, changing an insulator. The sky went white, and when it came back I was hanging off a Kharad rod in this storm, and Ghorvald had to climb up and get me.",
  "tease_quiet": "Not much talk out of you, {name}. That's fine, the quiet ones are usually the dangerous ones.",
  "tease_talker": "{name}, all that talk would drain a battery flat. Take a breath, sladak.",
  "tease_careful": "Twice over, every buckle, {name}. Good, I'd let you hold my rope.",
  "tease_bold": "Straight at it with no gloves on, {name}. Lightning loves people like you, it told me so.",
  "tease_any": "{name}, I'd keep you on the ground crew, carrying tea. Pretty, but not near the wires.",
  "tease_back": "Ha, bravo, {name}, straight through my insulation. I'll be smiling about it all night.",
  "take_it_kindly": "Plamen said that to me too once, {name}, and he was right, though I made him wait a week to hear it.",
  "bristle": "Not my son, {name}. You don't get to say his name.",
  "needle_quiet": "Say something, please. Silence on a crew means somebody's scared and won't admit it.",
  "needle_talker": "Give the air a rest for a minute. Some of us are listening for the hum.",
  "needle_careful": "It's earthed, it's checked, and it's checked again. Now we climb, or we go home.",
  "needle_bold": "Slow down, please. Every lineman who hurried has a picture on the wall at the depot.",
  "needle_any": "Please stop that. It's crawling under my skin like a bad current.",
  "bite_back": "Somebody has to watch the whole field while you all charge in, and it's me. That's work too, and nobody notices it.",
  "hurt": "That one went through me. I'm going to go and check a rod for a while.",
  "laugh_off": "The boys at the depot called me worse every morning for twenty-six years, and I still bought them coffee.",
  "apologise": "I spoke like a short circuit, and I'm sorry. I get sharp when I'm tired.",
  "double_down": "Ne, I meant it. That was a live wire, and somebody had to shout before it bit.",
  "confide": "{name}, my son came through somewhere on the ground the morning I came through up a rod. I've asked about him on every skiff landing, and I've never once asked at the Press Yards, because I'm afraid of the answer.",
  "listen": "Sit down here out of the rain, {name}. Talk, and I'll listen the way I listen to a line before I touch it.",
  "look_out": "Get clear, {name}, it's on your back!",
  "accept": "Mersi, {name}, really, mersi.",
  "deflect": "This is nothing, {name}, lightning did worse to me in 2009. Go and help whoever's really hurt.",
  "check_in": "You've been quiet since that fight, {name}, the way a line goes quiet before it trips. Tell me what's sitting on you.",
  "blame": "The line wasn't dead and somebody grabbed it anyway, and the whole crew paid for it.",
  "thank": "Bozhe, I never saw that coming, and you got me off it. I owe you a rope on the ground for the rest of my life.",
  "brush_off": "On the lines, you don't leave a man hanging. That's all it was.",
  "worry": "Breathe first, {name}, then we'll see about moving. I've got you, it's quiet, and you're staying right here with me.",
  "handed_down": "You found this before I did, sladak, so take it back, please.",
  "hand_fine": "Keep it, sladak. Something better always comes down the line.",
  "hand_sulk": "Fine, the man holding the ropes goes without again. That's the job.",
  "turn_friendly": "You're good on a crew, {name}. Come and help me earth the rods sometime, I'll teach you.",
  "turn_friends": "Where I'm from, {name}, a man who's held your rope is a brother, and you've held mine a hundred times.",
  "turn_grating": "We spark off each other like two bare wires, and still I hold your rope.",
  "turn_rivals": "If you fall I'll still catch the rope, because that's the rule up a tower. Don't expect a smile with it.",
  "make_up": "This is foolish, {name}, and I'm too old to carry it. Give me your hand, and it's earthed.",
  "defend": "Ease off {name}, please. They carried the whole crew today and didn't say a word about it.",
  "friend_left": "The crew's a man short without {name}. Every time I check the ropes, theirs is hanging slack.",
  "friend_back": "Bravo, {name}, back down off the tower at last. Come here and give me a hug, I've earned it.",
  "common_machines": "You look at a machine like it's going to tell you its secrets. What did you fix, back then?",
  "common_parent": "You've got that look of somebody who left a child somewhere. Tell me about them, if you want to.",
  "common_sky": "You watch the sky like it owes you money. Weather work, was it, or just a habit?"
 }
}

GROUP = {
 "voice": "stoyan_warlock.voice.md",
 "arc": {"shape": "let_go", "alt": "burnout"},
 "lines": {
  "g_roast": ["That was the worst job since a new boy at the depot earthed his own trousers. He lived, and he never lived it down.",
              "Team, that was a training day for apprentices, everybody holding the ladder and nobody on it."],
  "g_fire_back": ["Keep trying, sladak. The boys at the depot roasted me every morning of my working life, forty metres up, with no way down.",
                  "Is that it? Plamen says worse to me when I eat his banitsa before it's cooled."],
  "g_pile_on": ["Go on, please, it's just getting to the good part.",
                "Every word true, and they were being polite about it."],
  "g_peacemake": ["Enough, both of you. Two men fighting up a tower is how one of them comes down the quick way."],
  "g_take_side": ["Listen to {name}, team, because that's the correct call, and I'd tell the whole depot so."],
  "g_left_out": ["Carry on, team, me and the rods have plenty to talk about."],
  "g_include": ["{name}, come over here out of the rain, there's room under the rod, and it's earthed."],
  "g_bad_plan": ["That way, somebody gets cooked. Pick a route that isn't humming."],
  "g_plan_yes": ["Bravo, that plan has an earth on it. Hayde, we go."],
  "g_plan_no": ["Ne, not the shortcut, please. Nobody takes it because nobody switched it off."],
  "g_hype": ["Bravo, all of you! Everybody down off the tower and nobody smoking!"],
  "g_toast": ["Nazdrave, to the crew that came down, and to every man still up a tower somewhere."],
  "g_cheers": ["To whoever held the rope today, which was every single one of you, nazdrave and mersi."],
  "g_quiet_line": ["On the first of March in Plovdiv everybody ties red and white threads on the people they love, and you wear yours until you see the first stork come back. Then you tie it on a tree that's blossoming, and you make a wish."],
  "g_after_wipe": ["Nobody moves until they've checked themselves. Then check the person next to you."],
  "g_admire": ["Look at {name} up there in the rain, team. Twenty-six years on the towers, and nobody I worked with ever climbed that well, or looked that good doing it."],
  "g_crew": ["This is a good crew, team. I'd go up any tower with any one of you holding my rope, and a lineman doesn't say that lightly."],
  "g_exasperated": ["Bozhe, not this again. Somebody hand me a rod to earth before my tongue sparks."],
  "g_love_sharp": ["{name} hears the fault before it trips. On the lines we'd have made them foreman in a week."],
  "g_love_kind": ["Nobody on this crew goes without while {name} is near, and they never ask for a thing. Plamen would feed them banitsa until they burst."],
  "g_love_funny": ["Even in a storm I'm laughing at {name}, and I've been hit by lightning, so I'm a hard audience."],
  "g_love_brave": ["Up the steel ahead of everybody, that's {name}, and I like a brave one beside me up there."],
  "g_love_steady": ["{name} never shakes, even when the whole sky is humming. I'd put my life on their rope."],
  "g_love_clever": ["{name} thinks three faults ahead. My head's full of wire, so mersi for the rest of it."],
  "g_love_honest": ["Plamen never let me get away with nonsense, and neither does {name}. I've missed that badly."],
  "g_love_quiet": ["No noise out of {name} unless it matters. I could sit out a long storm next to that."],
  "g_love_fierce": ["{name} hits like a fault current, and nothing stays standing after it."],
  "g_love_warm": ["With {name} near, even the Stormbelt feels like the first of March. Keep it coming, sladak."],
  "g_loved": ["Stop, please, or I'm going to be checking rods with wet eyes.",
              "Mersi, sladak, that's going in my pocket next to the thread."],
  "g_hate_sharp": ["That tongue on {name} draws blood, and they call it honesty. In Plovdiv we called it something shorter."],
  "g_hate_kind": ["{name} is so polite they'd say sorry to a live wire before grabbing it."],
  "g_hate_funny": ["{name} makes jokes while somebody's hurt. On the lines, we laugh after the ambulance leaves."],
  "g_hate_brave": ["{name} grabs at things before they're earthed. I've carried men like that down off towers."],
  "g_hate_steady": ["{name} takes their time with the storm coming. They call it calm, and the lightning calls it a target."],
  "g_hate_clever": ["There's always an answer from {name}, and current has never once listened to anybody's answer."],
  "g_hate_honest": ["Whatever hard thing {name} thinks, out it comes. Some things should stay in the truck overnight."],
  "g_hate_quiet": ["{name} sees a fault and says nothing. Up a tower, that's how people die."],
  "g_hate_fierce": ["{name} fights in a rage, and rage makes mistakes near anything live. The rest of us clean up after."],
  "g_hate_warm": ["Bozhe, {name} hovers over us like a mother at a school gate. Let people work."],
  "g_respect": ["You and me, {name}, we spark. Still, there's never been a live line left behind you, and I'll say that."],
  "g_call_out": ["{name}, you went in before anybody had your rope. Somebody nearly came down the quick way."],
  "g_stung": ["Ne, {name}, that one landed."],
  "g_concede": ["The old lineman got it wrong and {name} got it right. Put it in the log book."],
  "g_nod": ["Bravo, {name}, that was beautiful work."],
  "g_callback_save": ["{name} pulled me clear in there before it hit. A lineman never forgets the hand on his rope."],
  "g_callback_clutch": ["Every man at my depot would pour {name} rakia for standing that ground by themselves."],
  "g_callback_callout": ["Once, in front of the crew, {name} said the old lineman had it wrong. Correct, too, and that stung worse."],
  "g_former_rivals": ["Me and {name} used to spark like two bare wires. Now my rope goes to them before anybody."],
  "g_changed": ["This crew has me saying my son's name out loud. Last spring I couldn't get it past my teeth."],
  "g_unguarded": ["Nikolai fell asleep in the truck on his first day and the whole crew drew a moustache on him with a marker. He kept it on all week to prove he didn't care.",
                  "Plamen and I met when he dropped a tray of banitsa on my boots outside his bakery. He was so embarrassed he gave me a free one every morning for a year, and by then it was too late for both of us."],
  "g_clipped": ["Ne, it's nothing. Pass me that rod."],
  "g_noticed_open": ["Stoyan has started saying Nikolai's name in the evenings, plainly, like a man telling you about his son. Nobody's said anything, so he keeps on doing it."],
  "bench_five": ["From the bench, my beauties, I can see everything, and I mean everything. Save me a place.",
                 "Kesten, if you're writing all this down, put my name in the margin. I'm coming over there in a minute.",
                 "Tarek, feed me next, sladak, I've been sitting on this bench since lunch looking at you.",
                 "Faris, you're blushing, and I'm close enough to feel it. Shove up, I'm joining you.",
                 "Kourosh, whatever the odds are, add one. I'm not sitting this one out on a bench.",
                 "Is there room in that tent for a lineman? Keeping people warm in a storm is a talent of mine.",
                 "Somebody take me off this bench before I climb over it. I've climbed taller things for less.",
                 "Five of you is lovely, my beauties. Six is a party, and I'm bringing the rakia.",
                 "Don't mind me, I'm only earthing the rod over here and listening to every single word.",
                 "Faris, Tarek, you two are going to set this whole storm off. Wait for me.",
                 "Kesten, take your spectacles off, sladak, I want to see your eyes from over here.",
                 "Kourosh, you're standing forty centimetres too far from me, and I've done the maths too.",
                 "Tarek, if you lick that spoon one more time, I'm coming over there to check it's clean myself.",
                 "Kesten, you've written my name four times on that page, sladak. I can read it upside down from here.",
                 "Faris, keep humming like that and I'll stop pretending this bench is comfortable.",
                 "Kourosh, you worked out the tent, so work out how fast I can cross this camp. I'll give you a head start.",
                 "Twenty-six years on the towers taught me patience, my beauties, and I'm spending every year of it right now.",
                 "A grown lineman alone on a bench in the rain while four handsome men keep warm without him is a scandal in Plovdiv.",
                 "Plamen always said I was terrible at waiting. He was right, and I'm getting worse by the minute.",
                 "Whoever kisses Faris next owes me one as well, and I collect my debts in person."],
  "arg_ask": ["Two ways up this tower, {player}, and I don't like either. You pick, and pick quickly.",
              "Call it, {player}, before the storm calls it for us."],
  "arg_backed_me": ["Mersi, {player}, that's the way I'd have climbed."],
  "arg_backed_them": ["Their way, then, {player}, and I'll hold everybody's rope."],
  "arg_stayed_out": ["You kept out of that one, {player}. Clever, maybe, and I noticed."],
  "arg_always_their_side": ["{name} again, {player}? I'm starting to keep score on the back of my hand."],
  "arg_wallflower": ["If nobody will call it, the oldest lineman calls it, and nobody argues on the steel."],
  "arg_reject": ["Ne, {player}, not that. For you I'd climb almost anything, but not that."],
  "arg_grumble": ["Their way, fine, we'll see. If the old lineman had it right, he'll mention it once."],
  "arg_settled": ["Good, it's decided. No more arguing near the line."],
  "seen_listens": ["Before deciding, {player} lets every man on the crew speak. The good foremen did that."],
  "seen_truth": ["{player} tells you the bad news straight. I'd climb anything with them on the rope."],
  "seen_jokes": ["{player} makes a scared crew laugh. My old foreman did that in thunderstorms."],
  "seen_stays_out": ["When we fight, {player} keeps clear. Sometimes the foreman has to step in."],
  "seen_biased": ["{player} has favourites on this crew, and everybody can see who."],
  "seen_harsh": ["Hard words from {player}, every time. Some crews need it, and some just break."],
  "seed_right": ["Your call in there was correct, {player}, and it's been buzzing in my head all afternoon."],
  "seed_remember": ["A thing you said this morning won't let go of me, {player}, like a song stuck in the truck."],
  "seed_wrong": ["That was the wrong call, {player}. Luck saved us, and luck isn't an earth."],
  "talk_aftermath_near_death": ["My heart's still going like a generator, {player}. Sit with me a minute."],
  "talk_aftermath_wipe": ["We lost that one. Come and sit, and we'll write it up like a fault report, one line at a time."],
  "talk_aftermath_blame_self": ["That one's mine, {player}. I misread the charge and called it wrong."],
  "talk_aftermath_first_clear": ["Done, and everybody came down off the tower! At the depot that's rakia for the whole crew."],
  "talk_development": ["{player}, spare me a minute? There's something humming in my head all day."],
  "talk_relationship_hard_on": ["Ease off {name}, {player}. They're carrying more load than you think."],
  "talk_relationship_likes_me": ["{name} always ends up next to me at the fire, {player}. Maybe they like the strong silent type."],
  "talk_relationship_respect_hate": ["{name} makes my teeth itch, {player}, yet I'd hold their rope with my life. How does a man explain that?"],
  "talk_relationship_acting_off": ["Look at {name}, {player}, silent like a line that's about to trip."],
  "talk_confrontation_favour": ["The best of everything lands with {name}, {player}, and the crew notices."],
  "talk_confrontation_dislike": ["You've got no time for {name}, {player}, and it shows from forty metres up."],
  "talk_confrontation_risks": ["You go in too fast, {player}. The linemen who did that are photographs on the depot wall now."],
  "talk_confrontation_wrong": ["Your picture of {name} is wrong, {player}, and better I say it on the ground than the steel says it later."],
  "talk_confrontation_trust": ["Do you trust me to hold your rope, {player}? Tell me straight, before we go up."],
  "talk_confrontation_decided": ["So {name} is settled, in your head, {player}. I hope you're right."],
  "talk_lands_aftermath": ["Mersi, {player}, that warms me better than rakia."],
  "talk_lands_development": ["The old lineman is taking advice, sladak, which Plamen would call a first."],
  "talk_lands_relationship": ["Your eye for {name} is sharper than mine, {player}. They get the dry seat next to me tonight."],
  "talk_lands_confrontation": ["Fine, I hear you, and tomorrow we both work cleaner."],
  "talk_shrug_aftermath": ["Could be, and the rods will help me think it through."],
  "talk_shrug_development": ["Who knows, sladak. The storm decides half of everything here."],
  "talk_shrug_relationship": ["Maybe, but {name} doesn't let you see the wiring."],
  "talk_shrug_confrontation": ["We'll see, then, the way you see with a line you haven't tested."],
  "talk_stings_aftermath": ["That's a lot to carry for one night. The rods will have me for a while."],
  "talk_stings_development": ["I didn't want that, and that's how I know it's true."],
  "talk_stings_relationship": ["Bozhe, {name} didn't earn that, and neither did I. Drop it, please."],
  "talk_stings_confrontation": ["That one got through, {player}. I'll be at the rods until it stops buzzing."],
  "talk_door_closed": ["Not now, sladak. My head's up a tower in Plovdiv tonight, and it'll be back tomorrow."],
  "talk_re_aftermath_comfort": ["Mersi, {player}, that was kind, and I needed it."],
  "talk_re_aftermath_honest": ["Correct, and a friend's voice stings less than a fault report."],
  "talk_re_aftermath_joke": ["Ha, that's wicked, and I'm laughing, so you win."],
  "talk_re_aftermath_listen": ["You let me run on longer than I have in a month, so mersi."],
  "talk_re_aftermath_tough": ["Yes, it was a bad day, the line's dead now, and tomorrow we go up again."],
  "talk_re_clear_comfort": ["Good day, no? Everybody came down."],
  "talk_re_clear_honest": ["Good work, but luck carried us once back there. Tomorrow, no luck in the plan."],
  "talk_re_clear_joke": ["For that the rakia's on me, if anybody on this island knew how to make it."],
  "talk_re_clear_listen": ["Mersi for letting me go on. A good day makes me chatty."],
  "talk_re_clear_tough": ["Put your hands down, team, tomorrow there's another tower."],
  "talk_re_confrontation_comfort": ["That's decent of you. I'll take it."],
  "talk_re_confrontation_honest": ["Straight words, good. Up a tower nothing else holds."],
  "talk_re_confrontation_joke": ["You'd crack wise in a substation fire. Fine, we leave it."],
  "talk_re_confrontation_listen": ["You listened to all of it, and that's enough for me."],
  "talk_re_confrontation_tough": ["All right, it's out, and I'm putting the tools down."],
  "talk_re_development_comfort": ["Kind of you, sladak. That goes in the pocket with the thread."],
  "talk_re_development_honest": ["That's true, sladak, and it wanted saying, so mersi."],
  "talk_re_development_joke": ["Ha, Nikolai used to say that, and he was right about nothing except the radio."],
  "talk_re_development_listen": ["You let me go on, and your eyes stayed on me, not the sky. That means something."],
  "talk_re_development_tough": ["Less moping, more work, yes. My father shouted that down the stairs every morning before the bus."],
  "talk_re_relationship_comfort": ["Maybe I hit {name} like a fault current. I'll go easier."],
  "talk_re_relationship_honest": ["That's {name} to the last wire, and I don't like it."],
  "talk_re_relationship_joke": ["Ha, a week up one tower with {name}, and neither of us would have breath to argue."],
  "talk_re_relationship_listen": ["Mersi for letting me grumble on about {name}. It's earthed now."],
  "talk_re_relationship_tough": ["Fine, I'll go and splice it back together with {name} myself. Mersi for the shove."],
  "arc_cracks": ["I tied a new martenitsa this morning, {player}, red and white, out of a frayed rope, and I couldn't tell you who it's for. It's in my pocket, where nobody can ask about it."],
  "arc_turn": ["I've asked about Nikolai at every skiff landing in the Stormbelt, {player}, and never once at the Press Yards. I think it's time to ask the question I'm afraid of."],
  "arc_become": ["I tied his thread beside mine on the pear tree on Ansel's terraces, the last tree up there that still blossoms. There are no storks here, so it'll have to do, and I made the wish, and it was for him."],
  "arc_failed": ["I'm going up the great rod for a while. Don't send anybody after me."],
  "alt_turn": ["Just one more storm on the rod tonight, {player}, and after that I'll rest, I promise. Stop looking at me like that."],
  "alt_become": ["From the top of the rod in a storm every landing in the Stormbelt is under me. If he's out there I'll see him first. Leave me the rope and go to bed."],
  "g_roast_after": ["That was a mess, team, and I love every one of you, and next time we earth it properly."],
  "g_after_wipe_after": ["Everybody's here, everybody's breathing, and nobody's smoking. On the lines we'd call that perfect."],
  "g_toast_after": ["Nazdrave, to everybody here, and to Nikolai, who sang in the truck. Say your own people's names too."],
  "g_crew_after": ["This is my crew now. On the first of March I'd take you all to Plovdiv and tie a thread on each wrist."],
  "g_quiet_line_after": ["I tied his thread on the last tree that blossoms up on the terraces. Every crew should have somebody who ties threads on them, so on the first of March I'll do yours."],
  "g_loved_after": ["Mersi, sladak, from the heart. Sit down, there's banitsa, Doran found me the cheese."],
  "g_roast_alt_after": ["That was bad, all of it. The depot would have pinned it on the noticeboard."],
  "g_after_wipe_alt_after": ["Up, everybody, back to it, and no talking."],
  "g_toast_alt_after": ["To the storm. Tonight I'm going up again."],
  "g_crew_alt_after": ["You'll do as a crew, maybe. The night shift in 2012 was worse."],
  "g_quiet_line_alt_after": ["At home the first of March is coming, and nobody's going to tie a thread on me this year."],
  "g_loved_alt_after": ["Yes, yes, mersi for that. Has anybody seen my harness? The storm's coming in."],
  "lately_lean": ["Says his son's name at the fire, and tells a story about him, and smiles at it."],
  "lately_lean_alt": ["Goes up the great rod in Rodhaven whenever a storm comes in, alone, and comes down soaked and silent."],
  "lately_set": ["Ties red and white threads on people's wrists when he thinks they need luck."],
  "lately_set_alt": ["Sleeps at the foot of the great rod with his harness on, in case the storm comes in the night."],
  "lately_done": ["Talks about Nikolai like a son he's proud of, and laughs at the stories."],
  "lately_done_alt": ["Says every landing in the Stormbelt is visible from the top of the rod, and won't come down while it's raining."],
  "lately_failed": ["Has stopped earthing the rods, and sits under the great one through every storm with his face turned up."],
  "t_raise": ["A question for the crew while we're dry, and nobody gets to skip it: {topic}",
              "Hayde, one for the fire, and the lineman answers last: {topic}"],
  "t_react_warm": ["Bravo, {name}, that answer has some charge in it."],
  "t_react_laugh": ["Ha, {name}, Plamen would love that, and so do I."],
  "t_react_tease": ["That's the safe answer, {name}. Now give us the live one."],
  "t_react_same": ["Bozhe, {name}, that was going to be my answer."],
  "t_ask_player": ["Hayde, {player}, everybody's waiting on you, and linemen are patient, but only up to a point."],
  "t_guess_player": ["I'd bet my harness {player} answers in five words and then looks at the sky."],
  "topic_miss_most": ["The first of March in Plovdiv, threads on every wrist, and Nikolai tying one on me with his big clumsy hands."],
  "topic_first_night": ["Hanging off a Kharad rod at the top of this storm, clipped on, for six hours, until a giant climbed up and unclipped me like a kitten off a curtain."],
  "topic_worst_shift": ["The ice storm of 2012, when the towers on the plain came down like matchsticks, and we worked eleven days straight to get the villages lit."],
  "topic_last_meal": ["Plamen's banitsa from the bakery at half past five in the morning, still hot, eaten in the truck with Nikolai singing over the radio."],
  "topic_useless_skill": ["I can tell the voltage of a line by the sound it makes in the rain. Up here everything hums at once, so I'm deaf as a post."],
  "topic_here_better": ["Nobody in Rodhaven has ever asked me if I'm married yet. In Plovdiv my aunts asked every Christmas for thirty years."],
  "topic_kid_trouble": ["At eleven I climbed the old radio mast on Bunardzhika hill on a dare. My father had to call the fire brigade, and then he called me a lot of things."],
  "topic_settle_down": ["A flat in Kapana above Plamen's bakery, a balcony with tomatoes, and Sunday lunch with my son, forever."]
 },
 "history": [
  {"id": "the_lightning", "stage": 0,
   "open": "See the red fern on my neck, {player}? Lightning, 2009, on a tower in the Rhodopes. It went in through my hand and out through my boots.",
   "options": [
    {"text": "How did you survive that?", "reply": "Luck, a good harness, and a ground crew who did everything right. I was back up a tower in a month.", "trust": 2, "impression": "listens"},
    {"text": "It's quite a tattoo.", "reply": "The lightning's own handwriting, sladak. Men ask where I got it done all the time.", "trust": 2, "impression": "jokes"},
    {"text": "And now you live in a lightning storm.", "reply": "Believe me, I've noticed. Plamen would say I'm courting it, and maybe I am.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_rope", "stage": 1,
   "open": "Up a tower, {player}, there's one rule older than all the others. Nobody goes up alone, and somebody on the ground always has your rope.",
   "options": [
    {"text": "Who held yours?", "reply": "Twenty years, a man called Bozhidar. The last two years, my son. He was very proud of it.", "trust": 2, "impression": "listens"},
    {"text": "And you broke that rule plenty.", "reply": "Not one time, sladak. I broke every other rule they ever gave me, but never that one.", "trust": 2, "impression": "jokes"},
    {"text": "Nobody's holding it now.", "reply": "Nobody is, and up there in the storm that scares me more than the lightning, if you want the honest answer.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_ground_crew", "stage": 2,
   "open": "Nikolai was on the ground under my tower that morning, {player}, feeding the rope up and singing along to the radio, terribly.",
   "options": [
    {"text": "Do you think he came through?", "reply": "Something on the ground came through, I know it. Whether it was him and where he landed, I don't know, and I haven't asked everywhere.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about him.", "reply": "Tall, clumsy, kind, couldn't hold a tune in a bucket. He came out to his old dad's crew to learn the job, and he was good at it.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about him.", "reply": "No, I want to, now. That's new, and I'm not sure I like it.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Here's my secret, {player}, and only you get it. I've asked for Nikolai at every skiff landing in the Stormbelt, and not once have I gone near the Press Yards, because that's where they take people off the ground.",
             "options": [
              {"text": "Then we'll ask there together.", "reply": "With somebody holding my rope, maybe I can, and mersi for being the somebody.", "trust": 3},
              {"text": "Whatever's there, you won't hear it alone.", "reply": "Now I have to go and check a rod, because a lineman's face isn't for everybody to see.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. Nobody goes up alone, {player}, and I'll hold your rope as long as I've got hands.",
            "options": [
             {"text": "And I'll hold yours.", "reply": "Then nobody on our rope falls. That's all a lineman asks for.", "trust": 3},
             {"text": "I'll hold you to that.", "reply": "You won't need to. A lineman's word is the earth everything else runs to.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel weighs more than a coil of cable, {player}. Give me your hand, and we earth it?",
                 "options": [
                  {"text": "It's earthed.", "reply": "That's the end of it, then. Now help me with this rod, and we won't talk about it again.", "trust": 3},
                  {"text": "Only if you pour the rakia.", "reply": "If I had any I'd pour you three. Take a thread for your wrist instead, it's the same promise.", "trust": 3}
                 ]}
 }
}
