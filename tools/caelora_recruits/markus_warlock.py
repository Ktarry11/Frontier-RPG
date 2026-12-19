# -*- coding: utf-8 -*-
"""Markus Leitner (markus_warlock): Waves 2 and 3, his group lines and voice sheet. The Caelora route, 18 Dec 2026."""
RID = "markus_warlock"

VOICE = """# Markus Leitner: voice sheet

From his record (tools/writing/caelora_recruits.py) and his Wave 2 and Wave 3 lines. The Veyrward March, at the Supply
Yards with Quartermaster Halvard Grieg, blasting stone for the wall's repairs. Profile: docs/recruits/markus_leitner.md.

- **Rhythm:** loud, cheerful and slightly too loud, because twenty years of blasting took the top off his hearing. He
  says "what?" a lot and laughs at it. Big plain sentences, a joke in most, and then sudden careful precision whenever
  anything explosive comes up. Not Marcelo (a Chilean demolition man, reckless and fast) or Einar (an Icelandic engineer,
  technical and dry): Markus is a quarry blaster from Styria, a happy noisy man who is never once careless with a charge.
- **Words, across his whole life:**
  - The quarry: twenty years as the blaster at a limestone quarry in the hills outside Graz, the drill pattern, the
    charges, the fuse, the siren, the safety distance, shouting "fire in the hole" three times, the last blast of the
    day at four o'clock, the dust cloud, the orange ear defenders round his neck. About a third.
  - His daughter Lena, twenty, a mechatronics student in Graz, sarcastic and clever, who used to draw a little stick man
    in ear defenders on his lunchbox every morning. Her mother Sabine, long divorced and still a friend.
  - Styria: pumpkin seed oil on everything, a Brettljause board of cold meats, Sturm (the cloudy young wine in autumn),
    the vineyards on the south Styrian hills, the clock tower on the Schlossberg in Graz, Backhendl on a Sunday.
  - Austrian German, lightly: "Servus" (hi and bye), "Oida" (mate), "Heast" (hey, listen), "Mahlzeit" at lunch, "Pfiat
    di" (goodbye). ASCII only. Never phonetic dialect.
- **Humour:** loud and warm, about his hearing, his belly and explosions.
- **To a group:** "the crew", "everybody behind the line", never "guys".
- **Never:** sets a charge without shouting the warning three times; lets anyone near the face before the all clear;
  says Lena's lost.
- **Instead of talking:** taps his ear defenders and points at the sky, meaning wait.
- **Arc: settle** (Lena found at Wardenrise, and the two of them on one crew). **Alt: homesick** (blasting stone all
  day so he doesn't have to think about Graz).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "The Veyrward March",
  "dials": {"warmth": 1.5, "nerve": 1.2, "pride": 1.1, "restless": 1.0},
  "likes": ["boss", "town"],
  "dislikes": ["quest_abandoned", "wipe"],
  "stages": {
   "stranger": "Servus, I'm Markus Leitner, the blaster. If you hear me shout fire in the hole, you run, and if you don't hear me, I'll shout louder.",
   "acquaintance": "Styria, in Austria, in the hills outside Graz, where the pumpkins grow and the wine's cloudy. Twenty years I blew up a limestone hill for a living, very carefully.",
   "companion": "That morning I'd just shouted fire in the hole the third time, with my thumb on the button and the siren going. I pressed it, and the world went white instead of loud, and I came through on the road into the Supply Yards with the detonator still in my hand.",
   "friend": "My daughter Lena was in a lecture hall in Graz that morning, studying how machines think. Twenty years old, cleverer than me, and she drew a little man in ear defenders on my lunchbox every single day. I blast stone for the wall all day so I don't have to think about where she is.",
   "sworn": "At the quarry nobody goes near the face until the blaster says all clear, and the blaster doesn't say it until he's counted everybody. I count you every time now, Oida, and you're always in the count."
  },
  "moments": [
   {
    "id": "the_lunchbox",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's sitting on a block of stone with a battered green metal lunchbox on his knees, running his thumb over a faded drawing scratched into the lid.",
    "options": [
     {"text": "Who drew that?", "trust": 12,
      "reply": "Lena, when she was seven, with a nail, because I told her pen washes off. A little stick man in ear defenders, that's me. Every morning after, she drew a new one in marker, and every evening I washed it off so she could do it again."},
     {"text": "It's just a tin box.", "trust": 0,
      "reply": "What was that? Oh, a tin box, yes, and the Schlossberg's just a hill."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's sitting up in the dust with his ear defenders knocked sideways, counting heads out loud on his fingers.",
    "line": "Everybody stay where you are, nobody goes to the face till I've counted. One, two, three.",
    "options": [
     {"text": "We're all here, Markus.", "trust": 8, "mood": 4,
      "reply": "What was that? Ah, all here, good, that's the only number that matters. All clear, the crew, up slowly."},
     {"text": "Can we skip the counting?", "trust": 2, "mood": 2,
      "reply": "Never, not once in twenty years. The day you skip the count is the day it's one short."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "Same hill, same rock, every day. Even a blaster wants a new face to drill.",
   "leaving_good": "Good work, the crew, and everybody's still got all their fingers. I'm going back to the yards to blast some stone.",
   "leaving_bored": "Walking round in circles isn't work, it's a stroll. Come and get me at the yards when there's something to blow up.",
   "after_wipe": "Nobody moves till I've counted. Then all clear, then we talk.",
   "wipe_warning": "Two misfires now. At the quarry, after the second one, you stop everything and find out why.",
   "wipe_leave": "No, enough, I'm going back to the yards. Three misfires on the same face and you close the face.",
   "zone_warning": "This rock's too hard for our charges yet. We back off and come back with more powder.",
   "zone_leave": "I'm going back to the yards where the rock knows me, and you should come along.",
   "gear_refuse": "Danke, but no. These robes have been through three blasts and they've only singed once.",
   "gear_taken": "Take it, take it, I've worked the face in a T-shirt and lived.",
   "gear_short": "This is a tourist's raincoat, not a blaster's gear. Find me something with a bit of fire in it.",
   "gear_upgrade": "Now that's proper work, Oida! Whoever made this knew what heat does.",
   "back": "Servus, you're back! I was going to shout for you, but you know how loud that gets.",
   "send_word": "Markus has sent word from the Supply Yards. The stone for the wall is cut and carted, and he's ready to go.",
   "walkout_talk": "I walked off the face before the all clear, and a blaster never does that. Sit down and I'll tell you why.",
   "neglect": "I waited so long I've blasted half a hill into wall stone. Grieg says I'm making the yards bigger, not the wall.",
   "asked_to_stay": "One more day, then. After that the wallwarden needs his stone.",
   "on_break": "Markus is at the Supply Yards on the Veyrward March with Quartermaster Halvard Grieg, blasting stone for the wall. He'll be ready again in a few days.",
   "mail_yes": "Your letter came up with the carts, and I read it twice because the first time I wasn't wearing my glasses. I'll be in {town} in a few days.",
   "mail_later": "Not this week, the wall's eating stone faster than I can blast it. Ask me again soon.",
   "mail_see_me": "That's a thing to say to a man's face, loud and clear. Come to the yards and say it there, I'll hear it eventually.",
   "quest_abandoned": "We walk off with the charge half set? Nobody leaves a half-set charge, ever, that's how quarries lose people."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Mahlzeit, everybody! Somewhere to eat, somewhere to sleep, and somewhere quiet for my ears.", "kind": "open"},
   {"text": "Not that my ears would notice the difference, but it's the principle.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "All clear, the crew! Everybody counted, nobody short, beautiful.", "kind": "open"}],
  "boss_down": [{"text": "And that's the last blast of the day. Lovely clean break.", "kind": "reply"}],
  "close_call": [{"text": "Fire in the hole! Down, everybody down!", "kind": "open"}],
  "zone_arrive": [{"text": "Look at that rock face, the crew. I'd love to know what it's made of, and then I'd love to blow it up.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "talker", "humour": "joker", "manner": "blunt", "pace": "careful",
  "is": ["worker", "outdoors", "easygoing", "maker"],
  "likes": ["funny", "worker", "careful", "honest"],
  "dislikes": ["reckless", "posh"],
  "tags": ["stone", "parent", "machines"],
  "warm_to": ["einar_tinker", "tobias_paladin", "gunnar_barbarian", "doina_starcaller"],
  "wary_of": ["emiliano_pyromancer"],
  "spar": ["marcelo_barbarian", "tibor_reaper"]
 },
 "lines": {
  "meet": "Markus Leitner, from Styria, a blaster! Twenty years I blew up one limestone hill, very carefully, and I've still got all ten fingers.",
  "meet_neighbour": "You walked past my safety line at the yards last week. Next time, wait for the all clear, please, I like you in one piece.",
  "ask_home": "And where's home for you, the crew? Hills, sea, a big loud city?",
  "ask_work": "What paid the bills, back then? Something loud, I hope.",
  "answer_home": "Styria, in the south of Austria, green hills, vineyards, pumpkin fields, and Graz with a clock tower on a rock in the middle.",
  "answer_work": "Blaster at a limestone quarry, twenty years. You drill the pattern, you set the charges, you shout three times, and you bring the hill down exactly where you meant to.",
  "chat_food": "A Brettljause, a wooden board with cold meats, cheese, horseradish and dark bread, and a green salad drowned in pumpkin seed oil, and a glass of Sturm in the autumn.",
  "chat_sleep": "Like a stone after a day at the face. Here the war drums start before dawn, which is the first time in twenty years I've been glad I'm half deaf.",
  "chat_missing": "The autumn in south Styria, the Sturm in every tavern, chestnuts roasting by the road, and Lena laughing at me trying to dance at the wine festival.",
  "chat_here": "Third shout, thumb on the button, siren going, and I pressed it, and the world went white instead of loud. Then the Supply Yards road, and a detonator in my hand with nothing on the end of it.",
  "tease_quiet": "Not a word from you, {name}! That's good, because I'd only have said WHAT anyway.",
  "tease_talker": "{name}, my siren could be heard in Graz, and you're louder.",
  "tease_careful": "Everything checked twice, {name}. A lovely blaster, you'd be, and you'd live to retire.",
  "tease_bold": "Straight at the face before the all clear, {name}. I've got a word for people like that, and it's on a gravestone.",
  "tease_any": "{name}, I'd put you on the safety line holding the flag, a long way from anything that goes bang.",
  "tease_back": "HA, beautiful shot, {name}! I'll be laughing about that one in my sleep.",
  "take_it_kindly": "Lena says exactly that to me, {name}, usually twice, because I don't hear it the first time.",
  "bristle": "Don't talk about my daughter, {name}. You don't know where she is, and neither do I.",
  "needle_quiet": "Speak up, loudly, please. A quiet crew means somebody's frightened of the charge.",
  "needle_talker": "Give the air a rest, please. Even I can hear you, and I can't hear anything.",
  "needle_careful": "It's drilled, it's packed, it's checked, and the siren's going. Now we go.",
  "needle_bold": "Wait for the all clear, please. The people who didn't are the reason we have one.",
  "needle_any": "Ach, enough, please. You're getting under my skin like dust under a collar.",
  "bite_back": "While you all run at things, I'm the one setting the charge and counting heads. That's work too, and nobody says danke to the blaster.",
  "hurt": "Ach, that one went off too close. I'm going to sit at the yards for a while.",
  "laugh_off": "The drillers at the quarry called me worse every lunchtime for twenty years, and I still shared my pumpkin seed oil.",
  "apologise": "I went off like a bad charge, and I'm sorry. My temper's got a short fuse when I'm worried.",
  "double_down": "Every word stands. Somebody was walking onto a live face, and the blaster has to shout.",
  "confide": "{name}, Lena was in a lecture hall in Graz when the light came. I blast stone all day so I don't have to think about where she is, and I'm very good at not thinking.",
  "listen": "Sit on the block here, {name}, and talk. Slowly and loudly, please, I want every word.",
  "look_out": "Fire in the hole, {name}, get down!",
  "accept": "Danke, {name}, really, danke schoen.",
  "deflect": "This is a scratch, {name}, a bit of flyrock gave me worse in 2011. Go and see to whoever's really bleeding.",
  "check_in": "Since that fight you're like a charge that didn't go off, {name}, and that makes me nervous. Talk to me.",
  "blame": "Somebody went to the face before the all clear, and the whole crew ate the dust for it.",
  "thank": "That would have flattened me, and you got me clear before I'd even heard it. I owe you a Sturm every autumn till I'm a hundred.",
  "brush_off": "At the quarry you pull a man clear, that's all. No danke needed.",
  "worry": "Don't move, stay down, {name}, I'm counting you, and you're in the count. I've got you.",
  "handed_down": "You found it first, so back in your bag it goes. Fair's fair at the quarry.",
  "hand_fine": "Keep it, Oida. Better gear always turns up in the next cart.",
  "hand_sulk": "So the blaster goes without again. Ach, that's quarrying.",
  "turn_friendly": "The face is more fun with you there, {name}. Come and set a charge with me at the yards, I'll show you the pattern.",
  "turn_friends": "At the quarry, {name}, the man who's stood behind the safety line with you a hundred times is family, and we've stood there more than that.",
  "turn_grating": "We go off at each other like two charges on one fuse, and still I'd pull you clear of any face.",
  "turn_rivals": "Whatever's between us, if the rock comes down I'm dragging you out first. Don't ask me to sing while I do it.",
  "make_up": "This is daft, {name}, and life's too short to stay angry at a blaster. Shake, and it's all clear.",
  "defend": "Leave off {name}, the crew. They took the worst of it today without a word.",
  "friend_left": "The crew's one short without {name}, and every time I count, I get it wrong.",
  "friend_back": "Servus, {name}, back behind the line! Come here, let me count you properly.",
  "common_stone": "You pick up rock like you want to know what's inside it. Did you work stone back home?",
  "common_parent": "You've got that face of somebody whose kid is somewhere else. Tell me about them, loudly.",
  "common_machines": "You look at a machine like it owes you an explanation. What did you build, before?"
 }
}

GROUP = {
 "voice": "markus_warlock.voice.md",
 "arc": {"shape": "settle", "alt": "homesick"},
 "lines": {
  "g_roast": ["That was the worst blast since the new driller wired the charges backwards and we brought down the canteen instead of the hill.",
              "The crew, that was a school trip to the quarry, all hard hats and nobody behind the line."],
  "g_fire_back": ["Try harder, Oida! The drillers roasted me every lunchtime for twenty years, and they had to shout to make sure I heard.",
                  "Is that all? Lena says worse to me about my dancing every single autumn."],
  "g_pile_on": ["What was that? No, go on, I heard that one, it's very good.",
                "And that's the friendly version, believe me."],
  "g_peacemake": ["Stop, both of you! Two men arguing at the face is how somebody forgets the fuse."],
  "g_take_side": ["Drill where {name} says, the crew. I'd put my thumb on the button for that pattern."],
  "g_left_out": ["Go on, go on, the charges and I have things to discuss."],
  "g_include": ["{name}, there's a block here with your name on it, so come and sit with the blaster."],
  "g_bad_plan": ["That way we're standing right on the face when it goes. We go round behind the line."],
  "g_plan_yes": ["Lovely, there's a safety line in that plan. Everybody behind me, here we go."],
  "g_plan_no": ["Not that way, please. You never walk under a face that's already cracked."],
  "g_hype": ["ALL CLEAR, the crew! Everybody counted, nobody short!"],
  "g_toast": ["Prost, to everybody behind the line, and to everybody I can't count yet."],
  "g_cheers": ["Prost to everybody who pulled a mate clear today, and I counted, that's all of you!"],
  "g_quiet_line": ["At the quarry the last blast of the day went at four o'clock, and the whole village could hear it. People set their clocks by it, and the farmers said it meant you could stop work and open the wine."],
  "g_after_wipe": ["Nobody moves till I've counted. Then all clear, then we talk."],
  "g_crew": ["This is a good crew, everybody. I'd stand behind the safety line with any one of you."],
  "g_exasperated": ["Ach, not this one again. Hand me something to blow up before I lose my temper."],
  "g_love_sharp": ["{name} hears the crack in the rock before it opens. At the quarry they'd have made them foreman by Friday."],
  "g_love_kind": ["Nobody's plate stays empty for long with {name} around. Lena would take them home to meet her mother."],
  "g_love_funny": ["I laugh at {name} so hard I can actually hear myself, which is a medical miracle."],
  "g_love_brave": ["The second the all clear goes, {name} is at the face. That's who I want on a crew."],
  "g_love_steady": ["{name}'s hands don't shake even with the siren going. I'd let them hold my detonator."],
  "g_love_clever": ["Before I've even drawn the blast pattern, {name} knows it. My head's full of dust, so danke."],
  "g_love_honest": ["{name} tells the blaster when he's wrong, plain and loud, like Lena does. I've missed that badly."],
  "g_love_quiet": ["From {name}, one word does the work of ten, and a long day at the face goes easily beside that."],
  "g_love_fierce": ["When {name} hits, it's a clean break, and nothing stands up after."],
  "g_love_warm": ["Sitting with {name}, even the March feels like a wine tavern in October. Keep it coming."],
  "g_loved": ["Stop, please, before the dust gets in my eyes.",
              "Danke, that goes in the lunchbox, next to Lena's drawing."],
  "g_hate_sharp": ["{name} throws words like flyrock and thinks it's clever. In Styria we'd say they've got no manners and leave it."],
  "g_hate_kind": ["With {name}'s manners, even a charge would get a please before the match."],
  "g_hate_funny": ["{name} cracks jokes while somebody's hurt. At the quarry we laugh after the ambulance leaves."],
  "g_hate_brave": ["{name} walks onto the face before the all clear every time. I've carried people like that off a quarry floor."],
  "g_hate_steady": ["{name} strolls about with the fuse burning, as if the charge were going to wait politely."],
  "g_hate_clever": ["One question to {name} gets a lecture back, and rock has never sat through a lecture in its life."],
  "g_hate_honest": ["Every hard thought {name} has goes off right away, no fuse at all. Some things should wait for the all clear."],
  "g_hate_quiet": ["{name} sees a misfire and says nothing. At the face, that kind of quiet kills people."],
  "g_hate_fierce": ["In a fight {name} is a charge with no pattern, rock everywhere, and the rest of us dig out after."],
  "g_hate_warm": ["Ach, {name} hovers like a mother at a school gate. Let people tie their own boots."],
  "g_respect": ["You and I go off at each other, {name}. Still, I've never seen you leave a charge unchecked, and I'll say so loudly."],
  "g_call_out": ["{name}, you went to the face before the all clear. Somebody nearly got buried today."],
  "g_stung": ["Ach, {name}, that one went off right next to me."],
  "g_concede": ["The blaster read the rock badly, and {name} read it well. Chalk it on the shed door."],
  "g_nod": ["Beautiful, {name}, a lovely clean break."],
  "g_callback_save": ["The roof came down on me in there, and {name} had me by the collar before it landed. A blaster doesn't forget a hand like that."],
  "g_callback_clutch": ["Alone, with the crew flat in the dust, {name} held the face. At the quarry they'd have Sturm free for a year."],
  "g_callback_callout": ["Once, at the fire, {name} told the blaster his pattern was wrong. It was, and that hurt more than my ears."],
  "g_former_rivals": ["{name} and I used to spark like two charges on one fuse. These days I count them first."],
  "g_changed": ["This crew has me saying Lena's name as if she'll be along by dinner. In the spring I had to stop work every time I said it."],
  "g_unguarded": ["When Lena was twelve she rewired my detonator box to play a tune when I pressed the button. I pressed it in front of the whole quarry and it played the Radetzky March, and nobody let me forget it.",
                  "I'm a bit deaf from the blasting, everybody knows that, but the truth is I hear perfectly well when somebody says Lena. It's the only word that always gets through."],
  "g_clipped": ["Ach, nothing, nothing at all. Hand me the fuse."],
  "g_noticed_open": ["Markus says Lena's name loudly at the fire now, like a man telling you she'll be along shortly. Nobody's remarked on it, and he hasn't stopped."],
  "arg_ask": ["Two patterns, {player}, and I can't pick. You're the foreman, so you call it.",
              "Your call, {player}, and quick, the fuse is burning."],
  "arg_backed_me": ["Danke, {player}, that's the pattern I'd have drilled."],
  "arg_backed_them": ["Their pattern it is, {player}, and the blaster stands on the safety line."],
  "arg_stayed_out": ["You kept behind the line on that one, {player}, and I saw you do it."],
  "arg_always_their_side": ["Always {name}, {player}. I'm keeping score on my ear defenders."],
  "arg_wallflower": ["If nobody calls it, the blaster calls it, and nobody argues with the man holding the button."],
  "arg_reject": ["No, {player}, not that. I'll blast almost anything you ask, but not that."],
  "arg_grumble": ["Their pattern, then, and the rock will tell us. If the blaster turns out right, you'll hear it once, very loudly."],
  "arg_settled": ["Good, that's decided. All clear, and no more talking at the face."],
  "seen_listens": ["Before calling it, {player} asks every man on the crew. The good foremen did that."],
  "seen_truth": ["Whatever the news, {player} says it plain and clear. I'd stand behind their safety line any day."],
  "seen_jokes": ["{player} gets a nervous crew laughing. My old foreman did that with the siren going."],
  "seen_stays_out": ["Any quarrel, and {player} stands well back. Sometimes the foreman has to walk in, though."],
  "seen_biased": ["Some on this crew always get the easy work from {player}, and the rest of us count shifts."],
  "seen_harsh": ["{player} talks to people like a siren. Some crews need it, and some just go deaf."],
  "seed_right": ["Your call at the face was spot on, {player}, and it's been ticking in my head all afternoon."],
  "seed_remember": ["Something you said at breakfast keeps going off in my skull, {player}, like the four o'clock blast."],
  "seed_wrong": ["Wrong call back there, {player}. The rock broke kindly, and kind rock isn't a plan."],
  "talk_aftermath_near_death": ["My pulse is wailing like the siren, {player}. Sit with me a minute."],
  "talk_aftermath_wipe": ["We lost that one. Pull up a block, and we'll write it up like a misfire report, charge by charge."],
  "talk_aftermath_blame_self": ["That one's on me, {player}. I misread the rock and set it wrong."],
  "talk_aftermath_first_clear": ["Done, and everybody counted! At the quarry that's a crate of beer and a Brettljause for the crew."],
  "talk_development": ["{player}, spare the blaster a minute? There's a fuse burning in my head all day."],
  "talk_relationship_hard_on": ["Lighter on {name}, {player}. That cart's heavier than it looks."],
  "talk_relationship_likes_me": ["{name} always ends up on the block beside mine, {player}. I blame the pumpkin seed oil."],
  "talk_relationship_respect_hate": ["{name} sends me up the quarry wall, {player}, yet I'd pull them out of any rockfall. How does that happen?"],
  "talk_relationship_acting_off": ["Watch {name} a moment, {player}. Silent as a charge that didn't go off, and that worries me."],
  "talk_confrontation_favour": ["The easy shifts are always {name}'s, {player}, and the crew can count."],
  "talk_confrontation_dislike": ["Your patience with {name} is gone, {player}, and it shows like orange on grey rock."],
  "talk_confrontation_risks": ["You go to the face too early, {player}. Blasters who did that have their names on the quarry office wall."],
  "talk_confrontation_trust": ["Would you trust me with the button, {player}? I need to hear it before we set the next charge."],
  "talk_confrontation_wrong": ["On {name} you've drilled in the wrong place, {player}, and the blaster has to say so."],
  "talk_confrontation_decided": ["So {name} is decided in your head, {player}. I hope the rock sees it the same."],
  "talk_lands_aftermath": ["Danke, {player}, that's better than the first Sturm of autumn."],
  "talk_lands_development": ["The blaster is taking advice, and Lena would call that a scientific breakthrough."],
  "talk_lands_relationship": ["Your ear for {name} is better than mine, {player}, and that's not difficult. They get the block next to me tonight."],
  "talk_lands_confrontation": ["Good, I heard that, and tomorrow we both drill straighter."],
  "talk_shrug_aftermath": ["Maybe so, and the dust will tell me by morning."],
  "talk_shrug_development": ["Who can say, Oida. Rock has its own opinions."],
  "talk_shrug_relationship": ["Could be, but {name} keeps a lot behind the face."],
  "talk_shrug_confrontation": ["We'll find out when it goes off, then, like always."],
  "talk_stings_aftermath": ["That's a heavy load for one night. The yards will have me a while."],
  "talk_stings_development": ["That landed hard, and the truth usually does."],
  "talk_stings_relationship": ["Ach, {name} didn't earn that, and neither did I. Drop it, please."],
  "talk_stings_confrontation": ["That one went off close, {player}. I'll be at the yards till my ears stop ringing, which could be a while."],
  "talk_door_closed": ["Not tonight, Oida. My head's in a lecture hall in Graz, and it'll be back tomorrow."],
  "talk_re_aftermath_comfort": ["Danke, {player}, that was kind, and I needed kind."],
  "talk_re_aftermath_honest": ["True, and it's softer at the fire than in a quarry inspector's report."],
  "talk_re_aftermath_joke": ["HA, that's dreadful, and I'm laughing, so you win."],
  "talk_re_aftermath_listen": ["You let me rattle on like a drill all evening, so danke."],
  "talk_re_aftermath_tough": ["Yes, it was a bad day, the dust's settled, and tomorrow there's a new face."],
  "talk_re_clear_comfort": ["Good day's work, wasn't it? Everybody counted, nobody short."],
  "talk_re_clear_honest": ["Good work, but one charge went kinder than it should have back there. Tomorrow, no kindness in the pattern."],
  "talk_re_clear_joke": ["For that the Sturm's on me, as soon as somebody on this March plants some grapes."],
  "talk_re_clear_listen": ["Thanks for letting me go on. A clean blast makes me even louder than usual."],
  "talk_re_clear_tough": ["Enough clapping, the crew, tomorrow there's another face."],
  "talk_re_confrontation_comfort": ["That's decent of you, {player}, and I'm glad of it."],
  "talk_re_confrontation_honest": ["Straight words, good. At the face nothing else is safe."],
  "talk_re_confrontation_joke": ["You'd tell jokes in a misfire. Fine, we leave it."],
  "talk_re_confrontation_listen": ["You heard all of it, even the quiet bits, and that's enough for me."],
  "talk_re_confrontation_tough": ["Agreed, it's set off, and I'm putting the button down."],
  "talk_re_development_comfort": ["Kind of you. That goes in the lunchbox with the drawing."],
  "talk_re_development_honest": ["True, and it wanted saying, so danke."],
  "talk_re_development_joke": ["HA, Lena says that, and she's only ever wrong about my dancing."],
  "talk_re_development_listen": ["You let me go on, and your eyes stayed on me and not the rock. That means something."],
  "talk_re_development_tough": ["Less moaning, more drilling, yes. My old foreman shouted that across the pit every morning."],
  "talk_re_relationship_comfort": ["Maybe I went off at {name} like a short fuse. I'll be gentler."],
  "talk_re_relationship_honest": ["That's {name}, every grain of them, and it's not nice to hear."],
  "talk_re_relationship_joke": ["HA, one long day at the face with {name} and there'd be too much dust in our mouths to argue."],
  "talk_re_relationship_listen": ["Danke for putting up with my moaning about {name}. The dust's settled now."],
  "talk_re_relationship_tough": ["Fine, I'll take {name} a Brettljause tonight and sort it out. Danke for the shove."],
  "arc_cracks": ["I drew a little man in ear defenders on my lunchbox this morning, {player}, with a nail, badly. Then I scratched it out before anybody saw."],
  "arc_turn": ["I blast stone for the wall every day, {player}, and I've not set foot inside it. I'm afraid of what I'd find, or wouldn't."],
  "arc_become": ["She's at Wardenrise, {player}, loading ballistae on the Rampart, and she's been drawing my face on her requisitions for a month. We're on one crew now, the two of us, and she laughs at how I shout."],
  "arc_failed": ["The yards will have me for a long while now. Leave me be, please."],
  "alt_turn": ["Just one more face tonight, {player}, and then I'll stop, I promise. Don't look at me like that."],
  "alt_become": ["Every blast sounds like the four o'clock at home. Leave me the button, and go to bed."],
  "g_roast_after": ["That was a mess, the crew, and I love every one of you, and tomorrow we drill straighter."],
  "g_after_wipe_after": ["Everybody's here, and everybody's counted. At the quarry we'd call that a good day."],
  "g_toast_after": ["Prost, to everybody here, and to Lena on the Rampart, who's the clever one. Name your own people too, loudly."],
  "g_crew_after": ["This is my crew now, and the next autumn I'm taking every one of you to Styria for Sturm and chestnuts."],
  "g_quiet_line_after": ["Lena and I fire the four o'clock now, on the Rampart, one ballista, her loading and me shouting. The whole wall sets its clocks by it."],
  "g_loved_after": ["Danke, all of you. Sit, there's a Brettljause, and Lena made the horseradish so it's dangerous."],
  "g_roast_alt_after": ["That was bad, all of it. My old foreman would have closed the face."],
  "g_after_wipe_alt_after": ["Up, everybody, back to the face, and no talking."],
  "g_toast_alt_after": ["Here's to Styria, and tonight I'm blasting another hill instead of thinking."],
  "g_crew_alt_after": ["You'll do as a crew, I suppose. The night shift in 2009 was worse."],
  "g_quiet_line_alt_after": ["In Styria autumn's coming, and the Sturm will be in every tavern, and I'll be at the face with the siren going."],
  "g_loved_alt_after": ["Yes, yes, danke. Where's my detonator? There's a face to finish."],
  "lately_lean": ["Says Lena's name loudly at the fire, like a man telling you she's on her way."],
  "lately_lean_alt": ["Blasts stone at the yards from first light to dark, and never once goes inside Wardenrise."],
  "lately_set": ["Fires the four o'clock bolt from the Rampart with his daughter every day, and the whole wall sets its clocks by it."],
  "lately_set_alt": ["Sets charges after dark now, and the quartermaster has started hiding the powder."],
  "lately_done": ["Laughs louder than anyone at the evening fire, and Lena laughs at him for it."],
  "lately_done_alt": ["Says every blast sounds like home, and won't stop setting them."],
  "lately_failed": ["Has stopped blasting altogether, and sits at the yards with his ear defenders on and nothing to listen to."],
  "t_raise": ["A question for the crew while we rest, and everybody answers loudly: {topic}",
              "One for the fire, the crew, and the blaster goes last: {topic}"],
  "t_react_warm": ["Beautiful, {name}, that answer's got some charge in it."],
  "t_react_laugh": ["HA, {name}, Lena would steal that for her friends!"],
  "t_react_tease": ["That's the answer for the quarry inspector, {name}, and we want the one for the canteen."],
  "t_react_same": ["What was that? Oh, I'd have said the same, {name}, to the letter."],
  "t_ask_player": ["Over to you, {player}, and loudly, please. The crew's waiting, and blasters are patient, but only till four o'clock."],
  "t_guess_player": ["I'd bet my ear defenders {player} gives a clever little answer and then grins at the fire."],
  "topic_miss_most": ["The autumn in south Styria, the Sturm in every tavern, chestnuts by the road, and Lena laughing at my dancing."],
  "topic_first_night": ["On the Supply Yards road with a detonator in my hand, pressing the button every few minutes, as if this time it would take me back."],
  "topic_worst_shift": ["A misfire in 2011, one charge that didn't go, and I had to walk to the face alone and deal with it. Forty minutes, and I didn't breathe for any of them."],
  "topic_last_meal": ["A Leberkaese roll from the petrol station at six, with mustard, eaten in the cab of the drill rig with the radio on."],
  "topic_useless_skill": ["Tap a rock with a hammer and the sound says how it'll break. Up here I can't hear the hammer, so it's useless twice."],
  "topic_here_better": ["Nobody at the Supply Yards has ever filed a noise complaint about me. In Styria, the neighbours had a whole folder."],
  "topic_kid_trouble": ["At ten I made a little bomb from my father's fireworks and blew up my mother's compost heap. She found eggshell in the gutters for a year, and I found my career."],
  "topic_settle_down": ["A little house in the vineyard hills, a Brettljause on the table, and Lena visiting on Sundays to tell me what I'm doing wrong."]
 },
 "history": [
  {"id": "fire_in_the_hole", "stage": 0,
   "open": "Before every blast you shout fire in the hole three times, {player}, loud enough for the whole quarry. Every blaster in the world does it.",
   "options": [
    {"text": "Why three times?", "reply": "Once so they hear it, twice so they believe it, three times so the one with headphones on finally looks up.", "trust": 2, "impression": "listens"},
    {"text": "Is that why you're deaf?", "reply": "What was that? HA, no, that's the blasts, not the shouting. Though the shouting didn't help.", "trust": 2, "impression": "jokes"},
    {"text": "You still shout it here.", "reply": "Every time, even when it's only magic. Habits are what keep you alive.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_last_blast", "stage": 1,
   "open": "The last blast of the day at our quarry went at four o'clock, {player}. The whole village set their clocks by it.",
   "options": [
    {"text": "Did they ever complain?", "reply": "Every day for twenty years, and then the one week the quarry was shut for repairs they phoned to ask if I was ill.", "trust": 2, "impression": "listens"},
    {"text": "So you were the village clock.", "reply": "The loudest clock in Styria, Oida, and the only one that ever made the cows run.", "trust": 2, "impression": "jokes"},
    {"text": "You miss it.", "reply": "I miss the quiet after it most, everybody counted, and the wine opening.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_lecture_hall", "stage": 2,
   "open": "Lena was in a lecture hall in Graz that morning, {player}, learning how machines think. Twenty years old and cleverer than both her parents put together.",
   "options": [
    {"text": "Do you think she came through?", "reply": "A whole lecture hall of clever young people doesn't simply vanish. She's somewhere on these islands fixing something, I'm sure of it.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about her.", "reply": "Sharp, funny, rude to me in the best way. She rewired my detonator to play the Radetzky March when she was twelve.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about her.", "reply": "No, I want to, for once, loudly. It's like taking the ear defenders off.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Only you get this, {player}. I blast stone for that wall every day, and I've not once gone inside it, because Lena might be in there and she might not, and I can't bear either answer.",
             "options": [
              {"text": "Then we'll go in together.", "reply": "Two of us through the gate is braver than one. Danke, Oida, really.", "trust": 3},
              {"text": "Whatever's in there, you won't face it alone.", "reply": "Now I need to go and check a fuse, because the blaster doesn't cry at the face.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. Before every all clear I count you, {player}, and you're always in the count.",
            "options": [
             {"text": "And I'll count you.", "reply": "Then the count's always right. That's all a blaster ever wanted.", "trust": 3},
             {"text": "I'll hold you to that.", "reply": "Hold me to it every day. A blaster's word is the safety line everything else stands behind.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel's a charge that's been sitting too long, {player}. Shall we make it safe and call it all clear?",
                 "options": [
                  {"text": "All clear.", "reply": "Lovely, then grab the other end of this stone, and that's the last of it.", "trust": 3},
                  {"text": "Only if there's a Brettljause.", "reply": "There's always a Brettljause, it's practically the law in Styria. Sit, and eat.", "trust": 3}
                 ]}
 }
}
