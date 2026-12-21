# -*- coding: utf-8 -*-
"""Kit Ashby (kit_tideweaver): Waves 2 and 3, her group lines and voice sheet. The Tideweaver recruits, 21 Dec 2026."""
RID = "kit_tideweaver"

VOICE = """# Kit Ashby: voice sheet

From her record (tools/writing/tideweaver_recruits.py) and her Wave 2 and Wave 3 lines. Zoram Strand, on the
Boatwrights' Beach beside Boatwright Illyen, fixing everything on the Strand and watching the sea road south. Profile:
docs/recruits/kit_ashby.md.

- **Rhythm:** wry, level and economical, like a pilot on a headset at four in the morning. Status reports, dry asides,
  and a habit of saying "copy" for yes. The tender things come out sideways and fast, then she changes the subject.
  Not Skye (a loud Ballarat firefighter) or Liam (a warm Blue Mountains paramedic): Kit is a Tasmanian engineer, deadpan,
  calm under pressure, and funny the way a technical manual would be if it had a grudge.
- **Words, across her whole life:**
  - The deep: the robot she flew on a four kilometre tether, the pilot's chair, thrusters, the manipulator arm, the dive
    log, the seabed at four thousand metres, anglerfish, sea spiders as big as dinner plates, marine snow. About a third.
  - The ship: the icebreaker, the galley, the four o'clock bread, a force nine, the ice edge, penguins being rude.
  - Hobart: kunanyi (Mount Wellington) with snow on it in summer, Salamanca market on a Saturday, scallop pies, the
    Derwent, Sandy Bay, MONA, which she pretends not to understand.
  - Her people: Ben, the ship's cook, and the pavlova he made in a gale; their son Harry, fifteen, with Ben's mum.
  - "Copy", "righto", "too easy", "strewth" only when something's truly awful. ASCII only. Never phonetic dialect.
- **Humour:** deadpan, technical, self-deprecating.
- **To a group:** "team", "crew", "everyone".
- **Never:** leaves a tool on the floor; panics on the radio; says Ben might be lost for good.
- **Instead of talking:** takes something apart and puts it back together.
- **Arc: thaw** (she keeps everybody at the length of a joke, and Ben's found cooking for the orcs at Zoram'gar).
  **Alt: burnout** (she fixes everything for everyone and never stops).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "Zoram Strand",
  "dials": {"warmth": 1.1, "nerve": 1.5, "pride": 1.1, "restless": 1.0},
  "likes": ["dungeon", "new_ground"],
  "dislikes": ["grinding", "quest_abandoned"],
  "stages": {
   "stranger": "G'day, and mind the planks, they're mostly holes. Kit Ashby, from Hobart, and if you've got a screwdriver I'll love you forever.",
   "acquaintance": "I flew a robot four kilometres down off Antarctica for fifteen seasons, on a cable thinner than my wrist. You sit in a dark room on the ship watching a seabed nobody's ever seen, and every now and then something swims past the camera that hasn't got a name yet.",
   "companion": "Four in the morning, robot parked on the seabed, me with a cold coffee. Then every screen went white, and in the last frame something pale and the size of a church drifted past the camera. Next thing I was on this beach with my headset on and an elf pointing a boat hook at me.",
   "friend": "Ben was in the galley two decks up, making the four o'clock bread. He's the ship's cook, my husband, and he makes a pavlova that'll stop your heart. If there's a kitchen anywhere on this coast, he's found it, and he's already arguing with whoever owns it.",
   "sworn": "On the ship we say the pilot's only as good as the tether. You've been mine for a while now, so I'm clipping you on for keeps, and I check my knots."
  },
  "moments": [
   {
    "id": "the_thermos",
    "stage": "friend",
    "when": "talk",
    "prompt": "She's sitting on an overturned hull with a battered steel thermos in her hands, unscrewing the lid, sniffing it, and screwing it shut again without drinking.",
    "options": [
     {"text": "Is there anything left in it?", "trust": 2,
      "reply": "About two hundred millilitres of Ben's coffee, cold since the day we came through. I'm rationing it. It's terrible coffee, he's a cook, not a barista, and I'd fight a naga for it."},
     {"text": "Who are you saving it for?", "trust": 12,
      "reply": "I'm saving it for Ben. I've decided we're drinking the last of it together, the morning I find him. Bit daft, I know, but an engineer's allowed one daft thing a year."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe she lies flat on her back for a moment, eyes open, then calmly runs down a list of everybody's names under her breath like a pre-dive check.",
    "line": "Right, systems check, everybody, call out if anything's missing that should be attached.",
    "options": [
     {"text": "All present, Kit.", "trust": 8, "mood": 4,
      "reply": "Copy, all present. Log it as an unscheduled stop on the seabed and keep moving."},
     {"text": "My pride's missing.", "trust": 2, "mood": 2,
      "reply": "Mine went years ago, mate, you get used to it. Up you get."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "We've surveyed this patch of ground three times, team. Even the robot would get bored, and it doesn't have feelings.",
   "leaving_good": "Good dive, that, everyone back on board. I'm going back to the Strand to fix Illyen's winch before it kills someone.",
   "leaving_bored": "Same seabed, same rocks, same everything. I'll be on the Strand when you've got somewhere new to send me.",
   "after_wipe": "Systems check, everyone, then we debrief.",
   "wipe_warning": "That's two failures on the same dive profile. A third and I'm calling the mission and recovering the vehicle.",
   "wipe_leave": "No, that's three, and three is when you bring the robot up and ask what you did wrong. I'm off to the Strand.",
   "zone_warning": "This is well outside our rated depth, team. Things implode down here, and one of them could be us.",
   "zone_leave": "I'm aborting the dive before this place crushes us. Come back up with me, Cook Faela's got soup.",
   "gear_refuse": "No thanks, I can't work in that. If I can't bend my elbows, I can't hold a spanner.",
   "gear_taken": "Take it, take it. I wore the same fleece for six Antarctic seasons and it never once complained.",
   "gear_short": "This is about as warm as a tea bag. Anything with more insulation in it, please, I've done six winters on the ice.",
   "gear_upgrade": "Oh, that's nicely made, look at the seams. Somebody knew what they were doing.",
   "back": "There you are, back on the surface. I was about to send a search pattern.",
   "send_word": "Kit has sent word from Zoram Strand. The winch is fixed, mostly, and she's ready to go.",
   "walkout_talk": "I walked off the crew, and I don't do that, so you deserve an explanation. Sit down on the hull and I'll give you one.",
   "neglect": "I waited long enough to rebuild Illyen's steam box twice. It works brilliantly now, and he's furious, because it's faster than him.",
   "asked_to_stay": "One more shift, then, and after that the Strand needs its winch back.",
   "on_break": "Kit is fixing everything on Zoram Strand for Boatwright Illyen. She'll be ready again in a few days.",
   "mail_yes": "Your letter arrived via an elf, a bird and a very confused fisherman. I'll be in {town} in a few days, and I'll bring my tools.",
   "mail_later": "Not yet, sorry, Illyen's keel's split and I promised. Write again next week and I'll be free.",
   "mail_see_me": "That one wants saying in person, not on bark. Come to the Strand and say it there.",
   "quest_abandoned": "We just cut the tether and left it? You don't abandon a vehicle on the seabed, team, you go back for it."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Right, first a workshop, then a pie, then I'll decide if this place is any good.", "kind": "open"},
   {"text": "And if there's no pie, I'm making a formal complaint.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Dive complete, all crew recovered, vehicle intact. Logging that as a good day.", "kind": "open"}],
  "boss_down": [{"text": "And it's down, like a sea spider off the end of the manipulator arm.", "kind": "reply"}],
  "close_call": [{"text": "Brace, brace, brace, everybody get low!", "kind": "open"}],
  "zone_arrive": [{"text": "New survey area, team. Nobody touches anything that glows until I've looked at it.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "middle", "humour": "dry", "manner": "blunt", "pace": "careful",
  "is": ["maker", "scholar", "outdoors", "worker"],
  "likes": ["honest", "careful", "funny", "maker"],
  "dislikes": ["reckless", "showoff"],
  "tags": ["machines", "aussie", "boats", "parent"],
  "warm_to": ["diego_tinker", "mantas_witchhunter", "marta_tinker", "skye_pyromancer"],
  "wary_of": ["rafael_tinker"],
  "spar": ["liam_suncleric"]
 },
 "lines": {
  "meet": "Kit Ashby, deep-sea robot pilot, from Hobart in Tasmania. That's the island at the bottom of Australia that the maps keep forgetting.",
  "meet_neighbour": "Your tent's three metres from mine and your snoring registers on my seismograph, if I had one.",
  "ask_home": "Was home somewhere cold, or somewhere with a sea, or ideally both? I'm biased towards both.",
  "ask_work": "And what kept you fed before this? You've got the hands of somebody who fixes things.",
  "answer_home": "Hobart, in Tasmania, at the bottom of everything. A harbour, a mountain with snow on it in January, and the Southern Ocean starting at the end of the street.",
  "answer_work": "I flew a remote robot four kilometres down off the Antarctic icebreaker. Sitting in a dark room steering a submarine with two joysticks, for fifteen years, on purpose.",
  "chat_food": "Scallop pies from the bakery in Salamanca on a Saturday morning, curry sauce, the works. And Ben's pavlova, obviously, which he once made in a force nine gale to prove a point.",
  "chat_sleep": "On the ship you sleep in a bunk with a strap so you don't fall out when she rolls. Here the bed stays still and I keep waking up suspicious of it.",
  "chat_missing": "Harry texting me photos of his terrible school lunches while I'm at the ice edge, and Ben reading them out over the galley radio.",
  "chat_here": "The screens went white and I was on a beach with my headset on, talking to a robot that wasn't there. The elves thought I was praying.",
  "tease_quiet": "Not much chatter from you, {name}. You'd do well on a twelve-hour dive watch.",
  "tease_talker": "Oi, {name}, there's a word limit on the ship's radio and you'd blow it before breakfast.",
  "tease_careful": "{name} checks the seals three times before a dive, and I like a person who distrusts water properly.",
  "tease_bold": "{name} goes straight off the deck without checking the depth. On the ice we'd call that a short career.",
  "tease_any": "{name}, you swing that thing like a first-year student holding a soldering iron.",
  "tease_back": "Ha, fair cop, {name}. I'll be thinking of a comeback till Tuesday.",
  "take_it_kindly": "My son's said worse at fifteen without looking up from his phone, {name}, so you're well within tolerance.",
  "bristle": "Ben isn't gone, {name}, so please stop saying it like he is. He's very hard to get rid of.",
  "needle_quiet": "Speak up, please. Silence on the comms is how you lose a vehicle.",
  "needle_talker": "Bit less, please. I need some bandwidth for thinking.",
  "needle_careful": "It's been checked, it's been checked again, and the battery's running down while we check it a third time.",
  "needle_bold": "Hold, please, and wait for my go before you dive.",
  "needle_any": "Righto, that's enough of that, it's grinding like sand in a bearing.",
  "bite_back": "I keep every bit of kit this crew owns running, and nobody's once said thanks to the engineer.",
  "hurt": "Copy that, going quiet for a bit. I'll be on the beach.",
  "laugh_off": "I once dropped a whole robot arm off the back of the ship in front of a documentary crew, so laugh away.",
  "apologise": "Bad transmission from me back there, and I'm sorry. When I'm worried I get short, like a bad cable.",
  "double_down": "No, it stays in the log. Somebody nearly got hurt, and that needed writing down.",
  "confide": "{name}, the morning it happened, Ben brought me a coffee at three, then went back up to make bread. I didn't say thanks, because I was busy. It was a thermos of coffee and I didn't say thanks.",
  "listen": "Pull up an upturned bucket, {name}. Go on, I'm off the clock, I'll just listen.",
  "look_out": "Contact on your six, {name}, move!",
  "accept": "Thanks, {name}, I mean that, and it's going in the log.",
  "deflect": "Only a graze, {name}, the robot arm's caught me worse. Patch up somebody squishier.",
  "check_in": "{name}, you've gone quiet as a dead radio since the fight. What's happened to your signal?",
  "blame": "Somebody dived without waiting for the all-clear, and the rest of us followed them down.",
  "thank": "That would've had me, no question. You pulled me clear, so I owe you a full service on anything you own.",
  "brush_off": "Standard procedure, anybody on the crew would've done it. Back to work.",
  "worry": "Easy, {name}, breathe with me, nice and slow, like we're decompressing. I've got you, you're coming up fine.",
  "handed_down": "You spotted it first on the sonar, so it's yours, fair's fair.",
  "hand_fine": "It's yours, there'll be more salvage at the next site.",
  "hand_sulk": "Right, engineer gets nothing, as usual. I'll make my own out of scrap.",
  "turn_friendly": "Decent sort, you, {name}. Come and help me with Illyen's winch one morning, it's very therapeutic.",
  "turn_friends": "On the ship we'd say you're good crew, {name}, and down south there's no higher praise.",
  "turn_grating": "We grind like two gears that were never meant to mesh. I'll still keep you running.",
  "turn_rivals": "Fall in the water and I'll still fish you out, because that's protocol. Don't expect a cuddle.",
  "make_up": "This feud's draining the battery and I'm sick of it. Have a pie with me tonight, my shout, and it's done.",
  "defend": "Back off, please. {name} carried the dive and I've got every metre of it on record.",
  "friend_left": "Crew's running one short since {name} left, and every system's noticed.",
  "friend_back": "{name}, back on the surface! Over here, please, I want to run a full inspection.",
  "common_machines": "You looked at that hinge before you looked at the door. Engineer, or just a tinkerer?",
  "common_aussie": "Hang on, that accent. Which bit of Australia, and don't say Sydney?",
  "common_boats": "You walk like a deck's moving under you. What were you on, and how far south did it go?",
  "common_parent": "You talk about your kids the way I talk about Harry, constantly and with photos you haven't got. How old are yours?"
 }
}

GROUP = {
 "voice": "kit_tideweaver.voice.md",
 "arc": {"shape": "thaw", "alt": "burnout"},
 "lines": {
  "g_roast": ["Team, that was the worst piece of work since the summer we lowered the robot without plugging the tether in.",
              "That was like watching a first-year undergrad pilot a submarine in a washing machine."],
  "g_fire_back": ["Go on, the chief engineer on the icebreaker called me worse on the radio with forty people listening.",
                  "That's your best? Harry does better before his first coffee, and he's fifteen and doesn't drink coffee."],
  "g_pile_on": ["Too right, and they've left out the best bit, go on.",
                "Ha, it's true, I was there, I've got the dive log."],
  "g_peacemake": ["Right, the pair of you, power down. Two pilots fighting over one joystick is how you crash the vehicle."],
  "g_take_side": ["Go with {name}, team. Their numbers check out, and I've run them twice."],
  "g_left_out": ["Fine, you lot carry on, I'll go and take something apart."],
  "g_include": ["{name}, grab that crate and come over here. I've got a spare cup and the kettle's nearly there."],
  "g_bad_plan": ["That way's a debris field with a current running through it. We'd lose the vehicle and half the crew."],
  "g_plan_yes": ["Copy, that plan has a recovery stage built in, so count me in."],
  "g_plan_no": ["No, sorry, that's outside the rated depth. I won't sign off on it."],
  "g_hype": ["All crew recovered, all systems green! That's a cracking dive, team."],
  "g_toast": ["Here's to all of us back on the surface, and to anybody still down in the dark, cheers."],
  "g_cheers": ["Cheers to the crew, every last pilot, deckhand and cook among you."],
  "g_quiet_line": ["Four kilometres down off Antarctica there's a sea spider as big as a dinner plate that walks across the mud like a very slow, very elegant old man. I named one Kevin. I'm not allowed to name things officially."],
  "g_after_wipe": ["Systems check, everyone, sound off by name, and after that we trace the fault."],
  "g_crew": ["I've worked with better-funded crews, team, but never a better one. I'd take you all to the ice edge in a gale."],
  "g_exasperated": ["Oh, here we go. Somebody pass me a broken thing so I can fix it and stay calm."],
  "g_love_sharp": ["{name} spots the fault before the warning light comes on. That's a pilot's instinct, and you can't train it."],
  "g_love_kind": ["{name} feeds the crew before themselves, every time. Ben would put them on the galley roster tomorrow."],
  "g_love_funny": ["{name} cracked me up at the worst possible moment, mid-fight, and I love them for it."],
  "g_love_brave": ["{name} dives first and asks about the depth on the way down. Terrifying, and very useful."],
  "g_love_steady": ["{name} is the steadiest hand on this crew. I'd let them fly the robot, and I don't let anybody fly the robot."],
  "g_love_clever": ["{name} worked that out like a fault tree, top to bottom, in about four seconds. I'm a bit jealous."],
  "g_love_honest": ["If I'm being a goose, {name} says so to my face. Ben does that too, and I've missed it."],
  "g_love_quiet": ["{name} can keep a twelve-hour watch without a word, and that's the highest compliment a pilot pays."],
  "g_love_fierce": ["{name} goes at a fight like a thruster on full power. Remind me never to get between them and anything."],
  "g_love_warm": ["With {name} at the fire it's like the galley on a calm night, everyone in their socks. Keep it up."],
  "g_loved": ["Stop it, you'll short-circuit me, and I haven't got spare parts.",
              "Thanks, team, that's going in the dive log in capitals."],
  "g_hate_sharp": ["{name} says the cutting thing on purpose and waits for the laugh. On the ship they'd get a week of night watches."],
  "g_hate_kind": ["{name} gives the spare parts away to anybody who asks, then we're stuck on the seabed with nothing."],
  "g_hate_funny": ["The fault light's still blinking and {name} is doing comedy. Debrief first, team, jokes after."],
  "g_hate_brave": ["No tether, no check, straight over the side, that's {name}. I've read dive logs of people like that, and they're short."],
  "g_hate_steady": ["{name} takes so long deciding that the battery's flat before the dive starts."],
  "g_hate_clever": ["{name} explains my own robot to me. Very kind of them, very unnecessary."],
  "g_hate_honest": ["{name} reads out every bad reading over the open channel, with the whole crew listening. Some things go on the private line."],
  "g_hate_quiet": ["{name} saw the warning light and kept mum. Vehicles get lost exactly like that."],
  "g_hate_fierce": ["In a fight {name} is a robot with the safety interlocks pulled out, and the rest of us do damage control."],
  "g_hate_warm": ["{name} mothers everybody like a galley hand with a ladle. Let the crew breathe, please."],
  "g_respect": ["You and I mesh like two different thread pitches, {name}, no secret there. Still, every job you take on gets finished, and I'll put that in any report."],
  "g_call_out": ["{name}, you went off on your own with no comms and no tether. Somebody nearly got hurt coming after you."],
  "g_stung": ["Copy that, {name}. That one hit the hull."],
  "g_concede": ["Logging it officially, team, I was wrong and {name} was right. It won't happen twice this season."],
  "g_nod": ["Nicely flown, {name}."],
  "g_callback_save": ["That one would've had me, and {name} winched me out like an emergency recovery. I won't forget it."],
  "g_callback_clutch": ["{name} kept the whole thing running on their own in there while we rebooted. They get free pies at Salamanca for life."],
  "g_callback_callout": ["{name} told me in front of the whole crew that my plan was rubbish, and I sulked for a day, and the plan was rubbish."],
  "g_former_rivals": ["{name} and I were two badly cut gears once, all noise and sparks. Now I'd put them in the co-pilot's chair."],
  "g_changed": ["I tell the crew things at the fire now. Ben would faint, he says I only open up to robots."],
  "g_unguarded": ["The first time I went south, Ben made me a pavlova in a force nine gale, standing braced in the galley with one foot on the bench. That was the whole proposal, really. We got married the next spring.",
                  "When Harry was born I was supposed to be on the ice. I gave the dive to a colleague and stayed home, and she found a new species that season. I've never once regretted it, and I've told her so about four hundred times."],
  "g_clipped": ["Nothing to report. Pass the spanner, please."],
  "g_noticed_open": ["Kit says Ben's name in the present tense again now, without stopping first. Nobody's mentioned it, and she keeps doing it."],
  "arg_ask": ["Two possible dive sites, {player}, and I can argue both. You pick, you're mission lead.",
              "Mission lead's call, {player}, so which way are we going?"],
  "arg_backed_me": ["Copy, {player}, that's the profile I'd have chosen."],
  "arg_backed_them": ["Their profile, then, {player}. I'll monitor and stay ready."],
  "arg_stayed_out": ["You ducked that one neatly, {player}. Noted in the log."],
  "arg_always_their_side": ["Backing {name}'s plan for the umpteenth time, {player}? Every decision goes in my logbook, professional habit."],
  "arg_wallflower": ["If nobody's flying, I'll take the controls, and the crew can file complaints in writing."],
  "arg_reject": ["Sorry, {player}, no. I'll fly most places for you, but not into that."],
  "arg_grumble": ["Fine, their plan. If it goes wrong I'm writing a very polite report."],
  "arg_settled": ["Copy, mission set. Back to work, everyone."],
  "seen_listens": ["Before calling a dive, {player} lets every pilot speak. The best mission leads I worked with did that."],
  "seen_truth": ["{player} gives you the bad readings straight, no rounding. I'd fly under that lead any day."],
  "seen_jokes": ["{player} can get a nervous crew laughing before a dive, and I'd trade a new thruster for that."],
  "seen_stays_out": ["{player} never gets involved in a crew squabble. Some days the mission lead has to, though."],
  "seen_biased": ["Some of this crew get {player}'s ear and some don't, and it's visible on every sensor."],
  "seen_harsh": ["{player} runs the crew hard. Some people work best like that, and some burn out."],
  "seed_right": ["Good call back there, {player}. I've been replaying it like dive footage since lunch."],
  "seed_remember": ["Something you said this morning's stuck in my memory buffer, {player}, and it won't clear."],
  "seed_wrong": ["Bad call back there, {player}, sorry. Fortune covered for us, and fortune's not a safety system."],
  "talk_aftermath_near_death": ["My hands are doing something they don't normally do, {player}. Sit with me a minute, would you?"],
  "talk_aftermath_wipe": ["That was a hard landing on the seabed. Help me run the fault tree on it, branch by branch."],
  "talk_aftermath_blame_self": ["Put that one on the pilot, {player}. I misjudged the current, and there's no excuse."],
  "talk_aftermath_first_clear": ["Mission complete, everybody up! On the ship that means the good biscuits come out."],
  "talk_development": ["Got a spare half hour, {player}? Something's been looping in my head, and a second engineer would help."],
  "talk_relationship_hard_on": ["{player}, you've been running {name} at full power for weeks, and they haven't earned it. Ease up, please."],
  "talk_relationship_likes_me": ["{name} always parks themselves next to my workbench, {player}. Must be the smell of grease."],
  "talk_relationship_respect_hate": ["Some days {name} gets under every panel I've got, {player}, and if they went in the water I'd be diving after them before the splash settled. Explain that one."],
  "talk_relationship_acting_off": ["{name}'s signal is weak today, {player}, flat, the way the Derwent goes before a southerly."],
  "talk_confrontation_favour": ["Salvage, rations, the comfy bunk, {player}, all of it lands with {name}, and the crew has noticed."],
  "talk_confrontation_dislike": ["{player}, {name} grates on you, and you're broadcasting it on every channel."],
  "talk_confrontation_risks": ["You push past rated depth with no warm-up, {player}, and I've read the incident reports of people who did."],
  "talk_confrontation_wrong": ["{player}, I think your read on {name} is miscalibrated, and an engineer's job is to say so."],
  "talk_confrontation_trust": ["Would you trust me with the controls, {player}? I want a straight answer before the next dive."],
  "talk_confrontation_decided": ["Your mind's made up about {name}, then, {player}. The data will tell us soon enough."],
  "talk_lands_aftermath": ["Thanks, {player}, honestly. A hot cuppa after a night watch on the ice isn't as good."],
  "talk_lands_development": ["The engineer is accepting advice. Ben will want that in writing, with a witness."],
  "talk_lands_relationship": ["Your read on {name} is cleaner than mine, {player}. Tonight they get my full attention, no tools in hand."],
  "talk_lands_confrontation": ["Copy, heard, and we both fly cleaner tomorrow."],
  "talk_shrug_aftermath": ["Maybe, maybe not, the readings will settle by morning."],
  "talk_shrug_development": ["No idea, honestly. The ocean decides a lot of things, and it'll decide this."],
  "talk_shrug_relationship": ["Possibly, though {name} runs most of their systems on a private channel."],
  "talk_shrug_confrontation": ["Then we test it, like anything else, and look at the results."],
  "talk_stings_aftermath": ["That's more weight than the winch is rated for. The beach and I need some time."],
  "talk_stings_development": ["That hurt to hear, which in my experience means the reading's accurate."],
  "talk_stings_relationship": ["That's not a fair reading on {name}, nor on me, and I'd rather it got dropped overboard."],
  "talk_stings_confrontation": ["That one went through the hull, {player}, so leave me be till morning."],
  "talk_door_closed": ["Not tonight, sorry. I'm still four kilometres down somewhere."],
  "talk_re_aftermath_comfort": ["Thanks, {player}, I needed that, though I'd never say so on the radio."],
  "talk_re_aftermath_honest": ["Yeah, true, and you're gentler about it than a fault light."],
  "talk_re_aftermath_joke": ["Strewth, that's awful, and I laughed, so you win."],
  "talk_re_aftermath_listen": ["You let me drone on like a technical manual and didn't fall asleep. Thanks for that."],
  "talk_re_aftermath_tough": ["Yep, rough day, and tomorrow we dive again."],
  "talk_re_clear_comfort": ["Lovely dive, and the whole crew came home."],
  "talk_re_clear_honest": ["Good work, though fortune covered one gap back there, and fortune doesn't do every shift."],
  "talk_re_clear_joke": ["For that, pies are on me, the minute I find a bakery in this world."],
  "talk_re_clear_listen": ["Thanks for letting me ramble. A clean dive makes me chatty."],
  "talk_re_clear_tough": ["Righto, that's enough celebrating, crew. Maintenance in the morning."],
  "talk_re_confrontation_comfort": ["Decent of you, {player}, and it's going in the log."],
  "talk_re_confrontation_honest": ["Those are straight readings, and down in the deep nothing else is worth recording."],
  "talk_re_confrontation_joke": ["You'd find a punchline in a flooded control room. Fine, we leave it."],
  "talk_re_confrontation_listen": ["You let me get it all out, and for me that closes the incident."],
  "talk_re_confrontation_tough": ["Copy, it's logged, and the log's closed."],
  "talk_re_development_comfort": ["Thanks, I'll keep that in the thermos."],
  "talk_re_development_honest": ["Fair, and the engineer needed telling, so cheers."],
  "talk_re_development_joke": ["Ha, Harry says that, and he's fifteen and insufferable, so you're in good company."],
  "talk_re_development_listen": ["You let me go on without checking the time once. That means a lot, honestly."],
  "talk_re_development_tough": ["Less fretting, more fixing, yeah. My dad said that on the boat every morning."],
  "talk_re_relationship_comfort": ["Maybe I've been running {name} like a robot with no off switch. I'll ease off."],
  "talk_re_relationship_honest": ["Yep, that's {name} to the last bolt, and I don't love it."],
  "talk_re_relationship_joke": ["Ha, stick {name} and me in a control room for a twelve-hour watch and we'd run out of bicker by hour three."],
  "talk_re_relationship_listen": ["Thanks for hearing me out on {name}. Pressure's back in the green."],
  "talk_re_relationship_tough": ["Righto, tonight {name} and I sort it out properly. Thanks for the nudge."],
  "arc_cracks": ["An orc from Zoram'gar was trading on the Strand today, {player}, and he had a slice of meringue in his pack with cream on it. I asked him where he got it, and my voice did something strange."],
  "arc_turn": ["The orcs at Zoram'gar have a human cook, {player}, Grukk says, who makes cloud cake and says no worries to the warchief's face. There's only one man in any world who'd do that."],
  "arc_become": ["He's at Zoram'gar, {player}, in an orc kitchen, in an apron made from a tent, bossing three grunts about. We drank the last of the coffee on the beach, cold, and it was terrible, and I'll never taste anything better."],
  "arc_failed": ["I'd rather not talk about Ben, if that's okay. Change of subject, please."],
  "alt_turn": ["I've fixed every hinge on this coast twice, {player}, and I can't stop. Stopping means thinking, and thinking's off the table."],
  "alt_become": ["I'll stay on the Strand a while and work. Go on without me, I'll keep the boats running for you."],
  "g_roast_after": ["That was a shambles, team, and I'd still fly every one of you to the ice edge. Ben says hi."],
  "g_after_wipe_after": ["All crew up and accounted for, and that's the only number that matters."],
  "g_toast_after": ["Here's to Ben, who found an orc kitchen in a strange world and made it his. Name your own people, team."],
  "g_crew_after": ["This is my crew now, permanently, and Ben's cooking for you whether you like it or not."],
  "g_quiet_line_after": ["Ben's ruling is that I fly with you lot all week and eat at Zoram'gar on Sundays. He's making pavlova. The orcs have opinions about pavlova."],
  "g_loved_after": ["Thanks, team, really. Sit down, Ben's sent food, and you're all eating it."],
  "g_roast_alt_after": ["Bad dive, all of it. The chief engineer would've grounded us for a week."],
  "g_after_wipe_alt_after": ["Up, back to work, no debrief."],
  "g_toast_alt_after": ["Here's to the ice, and the robot, and the galley I'm not in."],
  "g_crew_alt_after": ["You'll do as a crew, I suppose. I've flown with worse."],
  "g_quiet_line_alt_after": ["Harry's birthday was last week, by my reckoning. I fixed a pump instead of thinking about it."],
  "g_loved_alt_after": ["Yeah, yeah, thanks. Where's my small spanner walked off to?"],
  "lately_lean": ["Talks about Ben in the present tense again, and smiles when she does it."],
  "lately_lean_alt": ["Works on the boats until after dark, every night, and doesn't stop to eat."],
  "lately_set": ["Goes to Zoram'gar every Sunday and comes back full of pavlova and complaints about orcs."],
  "lately_set_alt": ["Has stopped coming to the fire, and the light in her workshop's on all night."],
  "lately_done": ["Teaches the crew to fix their own gear at the fire, and laughs at their soldering."],
  "lately_done_alt": ["Stays on the Strand for days and sends word that she's busy."],
  "lately_failed": ["Won't talk about home at all now, and goes very quiet near kitchens."],
  "t_raise": ["Question for the crew while the kettle's on, and the pilot answers last: {topic}",
              "Right, survey time, everybody answers this one honestly: {topic}"],
  "t_react_warm": ["Lovely, {name}, that one's going in the log."],
  "t_react_laugh": ["Ha, {name}, Ben would read that out on the galley radio!"],
  "t_react_tease": ["Pull the other one, {name}. That's your public answer, now the real one."],
  "t_react_same": ["Snap, {name}, you've pinched my answer nearly to the word. Get out of my head."],
  "t_ask_player": ["Over to you, {player}, and no rush, the battery's full."],
  "t_guess_player": ["Ten bucks says {player} answers it straight and then goes pink."],
  "topic_miss_most": ["Saturday at Salamanca market, Harry eating a scallop pie on the steps, Ben haggling over mushrooms, and snow on the mountain behind it all."],
  "topic_first_night": ["I slept under Illyen's half-built hull with my headset still on, because it was the last thing from the ship, and I kept hearing the radio hiss."],
  "topic_worst_shift": ["The tether snagged on a rock four kilometres down in a rising swell, and I spent nine hours freeing it a centimetre at a time. Got it back. Didn't eat for a day."],
  "topic_last_meal": ["Half a cold toastie and Ben's terrible coffee at three in the morning in the control room."],
  "topic_useless_skill": ["I can fly a robot through a hole the size of a dinner plate four kilometres down without touching the sides. In this world nobody's even heard of a robot."],
  "topic_here_better": ["The sea here's warm. Do you know how good warm sea is after fifteen years on the ice?"],
  "topic_kid_trouble": ["At twelve I stripped Dad's outboard motor down to the last bolt, the night before the fishing season opened. It ran better afterwards, and he still grounded me for a month."],
  "topic_settle_down": ["A workshop by the water with a crane in it, a boat of my own, Ben's kitchen next door, and Harry visiting in the holidays to tell me I'm embarrassing."]
 },
 "history": [
  {"id": "the_robot", "stage": 0,
   "open": "The robot's about the size of a small car, {player}, and it hangs off a cable four kilometres long. You fly it from a dark room on the ship with two joysticks and about forty screens.",
   "options": [
    {"text": "What did you find down there?", "reply": "Sea spiders, glass sponges, fish with lights on their heads, and mud that's been settling for ten million years. Nobody's been there before you, ever. That's the bit that gets you.", "trust": 2, "impression": "listens"},
    {"text": "So you played video games for a living.", "reply": "Basically, yes, except the game cost twenty million dollars and if I crashed it I'd be on the evening news.", "trust": 2, "impression": "jokes"},
    {"text": "You miss it.", "reply": "Every time I see deep water I want to know what's at the bottom. That doesn't switch off.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "ben", "stage": 1,
   "open": "Ben's the cook on the icebreaker, {player}. We met on my first trip south, when he made a pavlova in a force nine gale just because I'd said it couldn't be done.",
   "options": [
    {"text": "Did it work?", "reply": "It collapsed completely. He served it anyway, called it Southern Ocean Mess, and the whole crew asked for seconds. I married him two years later.", "trust": 2, "impression": "listens"},
    {"text": "So he's stubborn.", "reply": "Stubborn, loud, and permanently covered in flour. He once argued with a penguin over a sandwich and lost.", "trust": 2, "impression": "jokes"},
    {"text": "He was on board when it happened.", "reply": "Two decks up, making the four o'clock bread. He brought me a coffee at three. I was busy and didn't say thanks.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "harry", "stage": 2,
   "open": "Our son Harry's fifteen, {player}. He stays with Ben's mum in Sandy Bay when we're both at sea, and he thinks it's the best deal in the world, because Nan lets him do anything.",
   "options": [
    {"text": "He's safe with her.", "reply": "Safer than with us, honestly. Nan will be feeding him and telling everybody at church we're on a long trip. Which we are.", "trust": 2, "impression": "truth"},
    {"text": "What's he like?", "reply": "Tall, sarcastic, and secretly very kind. He wants to be a marine biologist and pretends it's not because of me.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to say more.", "reply": "No, I'd like to, actually. Saying his name out loud is like checking a light's still on.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "I don't say this out loud much, {player}. Every evening I watch the sea road south, because if Ben came through, he's looking for me, and he'll come by water. He always comes by water.",
             "options": [
              {"text": "Then we'll watch the road together.", "reply": "Copy that, and thank you. Two observers on the road double the coverage.", "trust": 3},
              {"text": "We'll find him, Kit.", "reply": "Right, something needs fixing urgently, on the far side of that boat where nobody can see my face. Back in a minute.", "trust": 3}
             ]},
  "sworn": {"open": "That's it, then, we're sworn. On the ship the pilot doesn't trust anybody with the tether except one person, {player}, and today that person is you.",
            "options": [
             {"text": "I won't let go of it.", "reply": "I know you won't. I've watched your hands, and I don't hand my tether to just anybody.", "trust": 3},
             {"text": "Even four kilometres down?", "reply": "Down there most of all, because that's where it matters who's holding the other end.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel's been running down my battery for days, {player}, and I'm at about four percent. Shall we call a truce?",
                 "options": [
                  {"text": "Truce.", "reply": "Logged, signed, filed, and we never speak of it again.", "trust": 3},
                  {"text": "Only if you fix my gear.", "reply": "Bring me everything you own that rattles. You'll regret it, I'm very thorough.", "trust": 3}
                 ]}
 }
}
