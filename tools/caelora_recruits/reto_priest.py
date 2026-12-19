# -*- coding: utf-8 -*-
"""Reto Brunner (reto_priest): Waves 2 and 3, his group lines and voice sheet. The Caelora route, 18 Dec 2026."""
RID = "reto_priest"

VOICE = """# Reto Brunner: voice sheet

From his record (tools/writing/caelora_recruits.py) and his Wave 2 and Wave 3 lines. Kindlewatch, in the inner ring by
Mender Isolde Varrow's infirmary, bringing people in out of the cold. Profile: docs/recruits/reto_brunner.md.

- **Rhythm:** calm, warm and methodical, a rescuer's voice on a radio: the plan in three short clauses, then a kind
  word, then a dry joke when everyone's safe. He never raises his voice and never hurries his hands. Not Pasang (a
  Sherpa guide, slow and spare) or Ximena (a bossy guide): Reto is the man who comes down the cable when the guide
  has already called for help.
- **Words, across his whole life:**
  - The rescue: twenty winters as winchman and paramedic on the air rescue helicopter at Samedan, the cable, the hook,
    the rotor wash, the golden hour, the avalanche probe and transceiver, the vacuum mattress, "scene safe", "winch is
    clear". About a third.
  - Home: Scuol in the Lower Engadine, the Inn river, the painted sgraffito houses, ski touring at dawn, capuns, nut
    tart, hot chocolate at the hut, Chalandamarz on the first of March when the children ring cowbells to chase the
    winter out.
  - His husband Dominik, who teaches the little ones at the village school in Ftan, in Romansh, and their old Bernese,
    Ursina.
  - Romansh and Swiss German, lightly: "Allegra" (hello), "grazcha fich" (thank you very much), "Chau", "Hoi",
    "merci vielmal", "gopferdammi" when it goes badly. ASCII only. Never phonetic dialect.
- **Humour:** deadpan, about mountains, tourists in trainers and his own grey hairs.
- **To a group:** "people", "everyone on the rope", never "guys".
- **Never:** leaves anyone on a mountain; hurries a casualty; lets anyone go out without telling someone where.
- **Instead of talking:** checks everybody's buckles, one by one, without asking.
- **Arc: rise** (the camp's rescue leader, and Dominik found). **Alt: burnout** (out on the ice every night, saving
  everyone but himself).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "Kindlewatch",
  "dials": {"warmth": 1.4, "nerve": 1.5, "pride": 0.9, "restless": 0.8},
  "likes": ["dungeon", "quest"],
  "dislikes": ["quest_abandoned", "wipe"],
  "stages": {
   "stranger": "Allegra, and welcome in from the cold. Reto Brunner, rescue, and before you go out past the braziers you tell me where you're going.",
   "acquaintance": "Scuol, in the Lower Engadine, in the Swiss Alps. Twenty winters I hung off the end of a helicopter's cable and brought people down off mountains.",
   "companion": "That morning I was forty metres under the helicopter on the cable, over a crevasse on the Silvretta, with a climber clipped to my harness. The light came, and the cable above me simply ended, and we dropped into the snow at the top of the Hollow Stair.",
   "friend": "My husband Dominik was in his classroom in Ftan, teaching eleven small children to write in Romansh. I've pulled four hundred people off mountains, and I can't find one schoolteacher.",
   "sworn": "On the mountain there's one rule that matters, and it's simple. Nobody gets left up there, nobody, ever. You're on my rope now, and that's not something I let go of."
  },
  "moments": [
   {
    "id": "the_buckles",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's going round the camp in the dark with a lantern, checking the buckles on everyone's packs and pulling each strap a little tighter.",
    "options": [
     {"text": "Why do you check everyone's straps?", "trust": 12,
      "reply": "Because a loose strap is how a pack goes over an edge, and then the person goes after the pack. Twenty winters, and I've never once stopped doing it. Dominik says I check his scarf like a harness."},
     {"text": "I can do my own buckles.", "trust": 0,
      "reply": "I'm sure you can. Humour me anyway, it's how I sleep."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's already on his knees beside the nearest of you, two fingers at your throat, counting under his breath in Romansh.",
    "line": "The scene's safe now. Nobody stands until I've checked them, and I'll be quick about it.",
    "options": [
     {"text": "I'm fine, Reto.", "trust": 8, "mood": 4,
      "reply": "Everybody's fine until I've looked, that's the rule. There, your pulse is good and your pupils match. Up you get, slowly."},
     {"text": "Check yourself first.", "trust": 2, "mood": 2,
      "reply": "The rescuer checks himself last, that's the job. I'll get to me eventually, probably."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "We've walked this same ground so often I could draw it from memory. There are people out there who need finding.",
   "leaving_good": "Good work, people, and everyone's off the mountain in one piece. I'm going back to Isolde's door for a few days.",
   "leaving_bored": "Walking in circles in the cold is how tourists get frostbite. Come and get me at the infirmary when there's real work.",
   "after_wipe": "Nobody stands until I've checked them. Pulse, breathing, then we talk about what happened.",
   "wipe_warning": "Twice we've gone down. On the mountain, after the second slip you rope up properly or you turn back.",
   "wipe_leave": "No, I'm turning back to Kindlewatch. A third avalanche on the same slope isn't bad luck, it's a decision.",
   "zone_warning": "This slope is beyond us today. Turn round now, while it's still a choice.",
   "zone_leave": "I'm heading back to the furnace while I can still feel my fingers, and you should come too.",
   "gear_refuse": "Merci vielmal, but no. This coat has been through two winters with me, and I know every pocket of it.",
   "gear_taken": "Take it, it's fine. I've stood on a summit ridge in January in less, and I lived to complain about it.",
   "gear_short": "This is a ski tourist's jacket, not a rescuer's. Find me something that'll stand up to a night outside.",
   "gear_upgrade": "Now that's proper kit. Whoever made this has slept outside in winter.",
   "back": "Allegra, you're back, and you've got all your fingers. I kept a lamp in the window for you.",
   "send_word": "Reto has sent word from Kindlewatch. Everyone who went out this week came back in, and he's ready to go.",
   "walkout_talk": "I walked away from the team, and a rescuer never does that. Sit down by the stove, and I'll explain.",
   "neglect": "I've waited so long I've brought in half the outer ring with frostbite. Isolde's started giving me my own bed.",
   "asked_to_stay": "One more day, then. After that Isolde needs me before the next storm comes down.",
   "on_break": "Reto is working out of Mender Isolde Varrow's infirmary in Kindlewatch, bringing people in out of the cold. He'll be ready again in a few days.",
   "mail_yes": "Your letter came on the sled-skiff and I read it by the furnace. I'll be in {town} in a few days, with my kit.",
   "mail_later": "Not this week, the cold's taking people faster than we can bring them in. Ask me again soon.",
   "mail_see_me": "That's a conversation for a warm room and a face, not for paper. Come to Kindlewatch, I'll make hot chocolate.",
   "quest_abandoned": "We turn back halfway? Sometimes that's right, but if there's somebody at the top, we don't."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Warm room first, hot drink second, and then everybody shows me their feet.", "kind": "open"},
   {"text": "Yes, your feet, it's not optional, I've seen what boots hide.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Everyone off the mountain, and everyone counted. That's a good day.", "kind": "open"}],
  "boss_down": [{"text": "Down, and staying down, and the scene's safe.", "kind": "reply"}],
  "close_call": [{"text": "Clear the slope, now, everyone clear!", "kind": "open"}],
  "zone_arrive": [{"text": "Listen to the snow here. When it goes quiet like this, something's about to move.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "middle", "humour": "dry", "manner": "gentle", "pace": "careful",
  "is": ["healer", "outdoors", "patient", "teacher"],
  "likes": ["careful", "honest", "patient", "healer"],
  "dislikes": ["reckless", "showoff"],
  "tags": ["mountains", "rescue", "medic", "snow"],
  "warm_to": ["pasang_primalist", "skye_pyromancer", "iker_guardian", "elie_bloodmage"],
  "wary_of": ["raul_barbarian"],
  "spar": ["wyatt_ranger", "ximena_primalist"]
 },
 "lines": {
  "meet": "Reto Brunner, from Scuol in the Swiss Alps. Twenty winters on a rescue helicopter's cable, and now I pull people out of the snow on foot.",
  "meet_neighbour": "You went past the outer braziers last week without telling anybody. Please don't do that again, I'd have had to come and find you.",
  "ask_home": "And you, which valley made you? Mountains, sea, a city?",
  "ask_work": "Your old trade, what was it? I'll tell you if it's any use out on the ice.",
  "answer_home": "Scuol, at the bottom of the Lower Engadine, with painted houses, a river the colour of glacier milk, and mountains on every side.",
  "answer_work": "Winchman and paramedic on the air rescue. When somebody falls somewhere a helicopter can't land, I'm the one on the end of the cable.",
  "chat_food": "Capuns, little parcels of chard with dough and dried meat inside, the way Dominik's mother makes them, and a slice of nut tart after.",
  "chat_sleep": "Lightly, always, with my boots by the door. Twenty winters of the pager going off before dawn does that.",
  "chat_missing": "Chalandamarz, the first of March, when every child in the village goes from house to house ringing cowbells to chase the winter away, and Dominik leading his class at the front, ringing the biggest bell.",
  "chat_here": "On the cable over the Silvretta with a climber clipped to me, and then no helicopter, no cable, only falling, into snow I'd never seen, with her still clipped on.",
  "tease_quiet": "Not a word out of you, {name}. In the helicopter, that made you my favourite passenger.",
  "tease_talker": "{name}, you'd talk a casualty awake from a coma, which actually is a medical technique.",
  "tease_careful": "Belt and braces, {name}, every time. I'd let you clip me in.",
  "tease_bold": "Up the slope in trainers, {name}, like a tourist on the Diavolezza. I've carried your type down.",
  "tease_any": "{name}, I'd put you on the snow shovel and nowhere near the rope, and you'd thank me later.",
  "tease_back": "Fair hit, {name}, very fair. I'll be laughing at that one in the night.",
  "take_it_kindly": "Dominik tells me the same, {name}, usually while I'm checking his scarf, so it lands softer than you'd think.",
  "bristle": "Don't talk about Dominik, {name}. You don't get to guess where he is.",
  "needle_quiet": "Talk to me, please. Silence on a rope means somebody's scared and pretending not to be.",
  "needle_talker": "Give the radio a rest, please. Some of us are listening for the slope.",
  "needle_careful": "It's checked, it's double checked, and the weather won't wait for a third look.",
  "needle_bold": "Easy on the pace, please. Every summit has a stretcher at the bottom of it somewhere.",
  "needle_any": "Stop that, please. It's getting under my collar like spindrift.",
  "bite_back": "While you all run at things, I'm the one counting heads and watching for the slide. That counts as work, and nobody thanks the man at the back.",
  "hurt": "Gopferdammi, that one hurt. I'm going to go and roll bandages for a while.",
  "laugh_off": "The pilots ribbed me every single shift about my grey hairs, and I still flew with them.",
  "apologise": "I snapped at you like a cold morning, and I'm sorry. I get short when I'm worried.",
  "double_down": "Every word stands. That slope was loaded, and pretending otherwise gets people buried.",
  "confide": "{name}, Dominik was in his classroom in Ftan that morning with eleven children. I've found four hundred people on mountains, and I can't find the one I married.",
  "listen": "Sit here by the stove, {name}. Talk as long as you like, and I'll listen like I'm waiting for a transceiver to beep.",
  "look_out": "Slide, {name}, move!",
  "accept": "Grazcha fich, {name}, truly.",
  "deflect": "A scratch, {name}, a crampon did worse to me on the Piz Palu. Go and check the others, they're more frightened than hurt.",
  "check_in": "Ever since that fight you've been far away, {name}, the way a casualty drifts just before they get worse. Talk to me.",
  "blame": "Somebody walked out onto a loaded slope, and the whole team paid for it.",
  "thank": "That would have buried me, and you dug me out before I'd even worked out what happened. I'll owe you for that for the rest of my life.",
  "brush_off": "On a rope, you hold the other man. There's nothing to thank anybody for.",
  "worry": "Keep still, {name}, still, let me look. I'm here, I've got you, and you're not going anywhere without me.",
  "handed_down": "Your find, your kit, so it's going straight back in your pack.",
  "hand_fine": "Keep it, really, because better kit always turns up at the next hut.",
  "hand_sulk": "Fine, the man at the back of the rope goes without again, and that's rescue for you.",
  "turn_friendly": "You're steady on a rope, {name}. Come out on the next search with me, I'll teach you the probe line.",
  "turn_friends": "In the mountains, {name}, the people you've been roped to are family, and we've been on the same rope a hundred times.",
  "turn_grating": "We grate like crampons on rock, you and me, and still I'd come down the cable for you.",
  "turn_rivals": "Whatever happens between us, a fall gets you a rescuer on the cable, every time. Enjoying it isn't in the contract.",
  "make_up": "We're both too old to carry this up the mountain, {name}. Here's my hand, and let's be done.",
  "defend": "Enough at {name}, please. They held the rope for all of us today and never said a word.",
  "friend_left": "The rope's short a person without {name}. Every head count comes out one under.",
  "friend_back": "Allegra, {name}, back down off the mountain! Come here, and let me check you over properly.",
  "common_mountains": "You walk uphill like someone who grew up on a slope. Which mountains were yours?",
  "common_rescue": "You've pulled people out of something before, I saw it in how you moved. What was it, water, fire, rubble?",
  "common_medic": "Your hands go straight to the pulse, like mine. Where did you train?",
  "common_snow": "You don't flinch at the cold, which means you've lived in it. Where was your winter?"
 }
}

GROUP = {
 "voice": "reto_priest.voice.md",
 "arc": {"shape": "rise", "alt": "burnout"},
 "lines": {
  "g_roast": ["That was the worst rescue since a German stag party called us out because one of them sat on a cow. The cow was fine.",
              "People, that was a school ski trip, everyone falling over and nobody on the rope."],
  "g_fire_back": ["Try harder, please. The pilots at Samedan roasted me every shift with the rotors running, and I couldn't get out.",
                  "Is that your best? Dominik's class of seven-year-olds is meaner, and they do it in Romansh."],
  "g_pile_on": ["Carry on, please, I'm enjoying this very much.",
                "Believe me, the pilots would have put it far worse."],
  "g_peacemake": ["Stop, both of you. Two people arguing on a rope is how they both go off the ridge."],
  "g_take_side": ["Go with {name} on this, people. I'd sign the incident report agreeing."],
  "g_left_out": ["Carry on, people, I'll go and roll some bandages."],
  "g_include": ["Over here, {name}, by the stove, there's hot chocolate, and the seat's warm."],
  "g_bad_plan": ["That slope is loaded and it'll go the minute we're on it. We pick a ridge instead."],
  "g_plan_yes": ["Good, that plan has an escape route in it. Rope up, people, we go."],
  "g_plan_no": ["No, the ridge, please, not the gully. Gullies are where avalanches go to finish."],
  "g_hype": ["Everyone off the mountain, people, and every one of you counted! Hot chocolate for the whole rope!"],
  "g_toast": ["Viva, people, for every one of us off the mountain, and for everybody still up there waiting for a cable."],
  "g_cheers": ["To the rope, and to every hand on it, which today was all of you."],
  "g_quiet_line": ["At Chalandamarz the children in our village go from house to house with cowbells as big as their heads, ringing the winter out of the valley, and every door gives them nuts and sweets. Dominik's class rings the loudest every year, and they're the smallest."],
  "g_after_wipe": ["Nobody stands yet. I check every one of you, then we talk."],
  "g_crew": ["This is a good team, people. I'd go down a cable into anything with any of you on the winch."],
  "g_exasperated": ["Gopferdammi, this again. Somebody give me a buckle to check before I lose my temper."],
  "g_admire": ["Look at {name} on that ridge, people. I spent twenty winters looking at climbers from above, and I'd have flown an extra lap for that one."],
  "g_love_sharp": ["{name} reads a slope before it moves. That's the gift every rescuer prays for and most never get."],
  "g_love_kind": ["Every casualty on this rope gets {name}'s coat before they ask. Dominik would set them a place at our table every Sunday."],
  "g_love_funny": ["I'd laugh at {name} even halfway up a frozen waterfall, and I don't laugh on ice."],
  "g_love_brave": ["Into the crevasse, the gully, wherever, {name} is already clipped on and going. That's who I'd want on my winch."],
  "g_love_steady": ["Not a tremor out of {name}, even with the slope groaning. I'd trust that pair of hands on my belay any day."],
  "g_love_clever": ["{name} sees the whole route before we've left the hut. My head is all knots and buckles, so grazcha fich."],
  "g_love_honest": ["No sugar on anything {name} says, the same as Dominik, and it turns out I was starving for it."],
  "g_love_quiet": ["{name} never wastes a word, and I could wait out a storm in a snow hole with that kind of quiet."],
  "g_love_fierce": ["When {name} strikes, it's a cornice coming down, and nothing underneath it stays standing."],
  "g_love_warm": ["With {name} at the stove, even Kindlewatch feels like the hut at the end of a long day. Keep it coming."],
  "g_loved": ["Please, stop, before I get the bandages wet.",
              "Grazcha fich, that goes in my chest pocket, next to the radio."],
  "g_hate_sharp": ["There's a crampon point on everything {name} says, and they think it's wit. In Scuol we'd call it rude and go home."],
  "g_hate_kind": ["{name} is so polite they'd apologise to an avalanche for being in its way."],
  "g_hate_funny": ["{name} jokes while somebody's on the ground hurt. We laugh in the helicopter after the patient's handed over."],
  "g_hate_brave": ["{name} goes out onto every slope without a look at the snowpack. I've zipped people like that into bags."],
  "g_hate_steady": ["{name} dawdles with the weather closing in, as if the cloud were going to wait politely."],
  "g_hate_clever": ["Ask {name} anything and a lecture comes out, and the mountain has never once attended a lecture."],
  "g_hate_honest": ["The first thought in {name}'s head is out of their mouth, unbandaged. Some things should wait for the debrief."],
  "g_hate_quiet": ["{name} sees a crack in the snow and says nothing. On the mountain, that kind of quiet gets people buried."],
  "g_hate_fierce": ["In a fight {name} is a loose boulder, and loose boulders take the whole rope with them."],
  "g_hate_warm": ["Gopferdammi, {name} hovers over everyone like a mother at a ski school. Let people put their own gloves on."],
  "g_respect": ["You and I chafe like a bad harness, {name}. Still, nobody's ever been left on a slope behind you, and I'll put that in writing."],
  "g_call_out": ["{name}, you went out on that slope with nobody on your rope. Someone nearly went down a crevasse today."],
  "g_stung": ["Fair, {name}, that one landed."],
  "g_concede": ["The rescuer read the slope wrong and {name} read it right. Put it in the logbook, in ink."],
  "g_nod": ["Very clean, {name}, textbook work."],
  "g_callback_save": ["The snow buried me in there, and {name} was digging before I'd stopped moving. A rescuer remembers who rescued him."],
  "g_callback_clutch": ["With the rest of us on the ground, {name} held the slope alone. The crew at Samedan would have stood them dinner for a month."],
  "g_callback_callout": ["Once, in front of everyone, {name} told the rescuer his route was wrong. It was wrong, which was the worst part."],
  "g_former_rivals": ["{name} and I used to grate like ice on a windscreen. Now they're on my rope before anybody else."],
  "g_changed": ["This team has me saying Dominik's name as if I'll see him at dinner. Last winter I couldn't say it at all."],
  "g_unguarded": ["When Dominik and I met, I was winching a tourist off the ridge above his school, and his whole class watched from the playground and cheered. He came up to the hut that evening to tell me the children had voted me their hero, and I asked him to dinner on the spot.",
                  "Ursina, our old Bernese, once found a lost skier in a snowdrift before the transceivers did. We gave her a medal from the chocolate shop, and she ate it, foil and all."],
  "g_clipped": ["No, it's nothing. Hand me that buckle."],
  "g_noticed_open": ["Reto talks about Dominik in the present tense again, these days. Nobody's remarked on it, and he hasn't stopped."],
  "arg_ask": ["Ridge or gully, {player}, and I can't call it. You're the guide today, so pick.",
              "Pick a line, {player}, while the weather's still giving us a choice."],
  "arg_backed_me": ["Grazcha fich, {player}, that's the route I'd have taken."],
  "arg_backed_them": ["Their route it is, {player}, and the rescuer takes the back of the rope."],
  "arg_stayed_out": ["You stayed off that one, {player}. Sensible, perhaps, and I noticed it."],
  "arg_always_their_side": ["Once more it's {name}, {player}. My ice axe is getting notches."],
  "arg_wallflower": ["If nobody picks the route, the rescuer picks it, and nobody argues on the mountain."],
  "arg_reject": ["No, {player}, not that one. I'll go almost anywhere you send me, but not that way."],
  "arg_grumble": ["Their way, then, and we'll find out. If the slope agrees with me, I'll say so once, gently."],
  "arg_settled": ["Good, that's decided. Rope up, and no more debate on the slope."],
  "seen_listens": ["Before choosing, {player} lets everybody on the rope say their piece. The good guides do that."],
  "seen_truth": ["Bad weather or good, {player} tells you exactly what it is. I'd follow them up any ridge."],
  "seen_jokes": ["{player} makes frightened people laugh. My old pilot could do that in a whiteout."],
  "seen_stays_out": ["When we argue, {player} stays off the slope entirely. Sometimes the guide has to step in, though."],
  "seen_biased": ["Some on this rope get more from {player} than others, and everybody on it can count."],
  "seen_harsh": ["{player} speaks to people like a north wind. Some teams need that, and some just freeze."],
  "seed_right": ["Your route back there was the right one, {player}, and I've been going over it all afternoon."],
  "seed_remember": ["A thing you said this morning stays with me, {player}, like a tune from the hut radio."],
  "seed_wrong": ["That was the wrong route, {player}. The snow held, and snow holding isn't a plan."],
  "talk_aftermath_near_death": ["My pulse is still going like a rotor, {player}. Sit with me a minute."],
  "talk_aftermath_wipe": ["We lost that one. Come by the stove, and we'll debrief it like a callout, minute by minute."],
  "talk_aftermath_blame_self": ["That one's on me, {player}. I read the slope and I read it wrong."],
  "talk_aftermath_first_clear": ["Done, and everyone came down! At the base that's a round of hot chocolate with schnapps in it."],
  "talk_development": ["{player}, could I borrow you by the stove? There's a weight on my chest that won't shift."],
  "talk_relationship_hard_on": ["Go easier on {name}, {player}. Their pack is heavier than it looks."],
  "talk_relationship_likes_me": ["{name} keeps finding the seat next to mine at the stove, {player}. Perhaps a first aid kit is attractive."],
  "talk_relationship_respect_hate": ["{name} tests every bit of my patience, {player}, yet I'd go down any cable for them. Explain that to me."],
  "talk_relationship_acting_off": ["Have you noticed {name}, {player}? Pale and quiet, the way people go before hypothermia."],
  "talk_confrontation_favour": ["The warm seat by the stove always has {name} in it, {player}, and the cold ones notice."],
  "talk_confrontation_dislike": ["You've no patience for {name}, {player}, and it shows like a red jacket on snow."],
  "talk_confrontation_risks": ["You go out too fast, {player}. People who did that are names on a plaque at the base."],
  "talk_confrontation_trust": ["Would you trust me on the other end of your rope, {player}? I need to hear it before we go out on the ice."],
  "talk_confrontation_wrong": ["Your picture of {name} is off, {player}, and it's kinder to hear that at the stove than on a ridge."],
  "talk_confrontation_decided": ["So {name} is settled in your head, {player}. The mountain may have a different opinion."],
  "talk_lands_aftermath": ["Grazcha fich, {player}, that beats hot chocolate."],
  "talk_lands_development": ["The rescuer is taking advice for once, and Dominik would call that a miracle."],
  "talk_lands_relationship": ["Your eyes are better on {name} than mine, {player}. They'll get the warm seat tonight."],
  "talk_lands_confrontation": ["Agreed, then, and tomorrow we both climb cleaner."],
  "talk_shrug_aftermath": ["Possibly, and I'll know more once I've slept on it."],
  "talk_shrug_development": ["Possibly, possibly not. The mountain decides half of everything anyway."],
  "talk_shrug_relationship": ["Could be, but {name} keeps a lot under the snow."],
  "talk_shrug_confrontation": ["We find out on the slope, then, the way you always do."],
  "talk_stings_aftermath": ["That's a heavy pack to carry for one night. The infirmary will have me a while."],
  "talk_stings_development": ["I didn't want that, which is usually a sign it's true."],
  "talk_stings_relationship": ["That's harsh on {name}, and on me too. Bury it, please."],
  "talk_stings_confrontation": ["That cut, {player}. I'll be rolling bandages until it stops."],
  "talk_door_closed": ["Not tonight, please. My head is still out on the ice, and it'll come in tomorrow."],
  "talk_re_aftermath_comfort": ["Grazcha fich, {player}, that was kind, and I needed kind."],
  "talk_re_aftermath_honest": ["Correct, and it's gentler at the stove than at an inquest."],
  "talk_re_aftermath_joke": ["Ha, awful, and I'm laughing anyway, so you win."],
  "talk_re_aftermath_listen": ["You let me ramble on like a pilot after a night callout, so grazcha fich."],
  "talk_re_aftermath_tough": ["Yes, it was a bad day, the callout's over, and tomorrow we go out again."],
  "talk_re_clear_comfort": ["A good day out, wasn't it? Everyone came down."],
  "talk_re_clear_honest": ["Solid work, but the snow held for us once when it shouldn't have. Tomorrow we plan as if it won't."],
  "talk_re_clear_joke": ["For that the schnapps is on me, if Kindlewatch ever learns to make schnapps."],
  "talk_re_clear_listen": ["Thanks for letting me go on. A good callout makes me chatty."],
  "talk_re_clear_tough": ["Hands down, people, tomorrow there's another mountain."],
  "talk_re_confrontation_comfort": ["That's decent of you, {player}, and I accept it gladly."],
  "talk_re_confrontation_honest": ["Plain words, good. On a rope nothing else holds."],
  "talk_re_confrontation_joke": ["You'd find something funny at the bottom of a crevasse. Fine, we leave it there."],
  "talk_re_confrontation_listen": ["You took in all of it, and that's enough for me."],
  "talk_re_confrontation_tough": ["Agreed, it's said, and the radio goes back on its hook."],
  "talk_re_development_comfort": ["Kind of you. That goes in the chest pocket with the radio."],
  "talk_re_development_honest": ["That's true, and it wanted saying, so grazcha fich."],
  "talk_re_development_joke": ["Ha, Dominik's class would say that, and they're only ever right about snowmen."],
  "talk_re_development_listen": ["You let me go on, and your eyes stayed on me and not the weather. That means something."],
  "talk_re_development_tough": ["Less sulking, more searching, yes. My mother had a saying like that for every winter morning."],
  "talk_re_relationship_comfort": ["Perhaps I came at {name} like an avalanche. I'll go gentler."],
  "talk_re_relationship_honest": ["That's {name} to the last buckle, and I don't enjoy hearing it."],
  "talk_re_relationship_joke": ["Ha, one night in a snow hole with {name} and we'd be too cold to argue."],
  "talk_re_relationship_listen": ["Grazcha fich for hearing out my complaints about {name}. The pack's lighter now."],
  "talk_re_relationship_tough": ["Fine, I'll patch it up with {name} myself, tonight. Merci for the shove."],
  "arc_cracks": ["I set the stove for two this morning, {player}, out of habit, and poured two cups. Then I drank them both before anybody saw."],
  "arc_turn": ["Every night I go out on the ice for somebody else's missing person, {player}. Maybe now I go out for mine."],
  "arc_become": ["He's alive, {player}. The whole village came through, Ftan, the school, the painted houses, on an island north of the Frozen Cloud, and he's been ringing the school bell every evening so somebody would hear it."],
  "arc_failed": ["I'm going out on the ice for some time. No search party, please, I'm the search party."],
  "alt_turn": ["Just one more search tonight, {player}, then bed, on my honour. Don't look at me like that."],
  "alt_become": ["There's always somebody else out there in the cold, and I can't stop while there is. Leave me the lantern and go to sleep."],
  "g_roast_after": ["That was a shambles, people, and I love every one of you, and tomorrow we rope up properly."],
  "g_after_wipe_after": ["Everyone's here, and every pulse is strong. On the mountain we'd call that a good day."],
  "g_toast_after": ["Viva, to everybody here, and to Dominik, ringing his school bell up north. Add whoever you're missing."],
  "g_crew_after": ["This is my team now, and you're all coming to Scuol for Chalandamarz, each of you with a cowbell."],
  "g_quiet_line_after": ["Dominik says I can keep my team and him both, as long as I'm home on the first of March to carry the big bell. So that's the plan, and I don't miss callouts."],
  "g_loved_after": ["Grazcha fich, all of you. Sit, there's hot chocolate, and Dominik sent nut tart on the skiff."],
  "g_roast_alt_after": ["That was bad, all of it. The pilots would have grounded us."],
  "g_after_wipe_alt_after": ["Up, everyone, back out there, and no debrief."],
  "g_toast_alt_after": ["To whoever's still out in the cold. Tonight I'm going back for them."],
  "g_crew_alt_after": ["You're a team, more or less. The night shift at Samedan was worse."],
  "g_quiet_line_alt_after": ["At home it's nearly Chalandamarz, and the children will ring the winter out, and I'll be out on the ice instead."],
  "g_loved_alt_after": ["Yes, yes, grazcha fich. Has anyone seen my probe? There's a party overdue."],
  "lately_lean": ["Talks about Dominik as if he'll be home for dinner, checking buckles all the while."],
  "lately_lean_alt": ["Goes out past the outer braziers every night on his own, and comes back in at dawn with frost in his beard."],
  "lately_set": ["Runs Kindlewatch's searches now, and nobody goes out on the ice without telling him first."],
  "lately_set_alt": ["Sleeps in his boots by the gate, so he can be first out if anyone's overdue."],
  "lately_done": ["Writes to Ftan on every skiff, and reads Dominik's letters out loud at the stove, the funny parts twice."],
  "lately_done_alt": ["Won't come in from the ice while anyone in the camp is unaccounted for, and somebody always is."],
  "lately_failed": ["Has stopped going out on searches at all, and sits by Isolde's stove with his kit still packed."],
  "t_raise": ["A question for the rope while we're warm, and nobody gets to pass: {topic}",
              "One for the stove, people, and the rescuer answers last: {topic}"],
  "t_react_warm": ["Lovely, {name}, there's real weight in that one."],
  "t_react_laugh": ["Ha, {name}, Dominik would steal that for his class!"],
  "t_react_tease": ["That's a press statement, {name}, and we want the version from the hut."],
  "t_react_same": ["Gopferdammi, {name}, you took mine before I could open my mouth."],
  "t_ask_player": ["Over to you, {player}. The rope's waiting, and rescuers are patient, but only to a point."],
  "t_guess_player": ["I'd bet my transceiver {player} answers in one careful sentence and then checks the weather."],
  "topic_miss_most": ["Chalandamarz, the cowbells in the lanes, and Dominik in his red scarf at the front of the smallest, loudest class in the valley."],
  "topic_first_night": ["In a snow hole at the top of the Hollow Stair with a climber I'd never met, both of us clipped together, telling each other our whole lives to stay awake."],
  "topic_worst_shift": ["An avalanche on a school trip in 2014. Fourteen children under the snow, and we had every one of them out alive inside the hour, and I was sick in the helicopter afterwards."],
  "topic_last_meal": ["A slice of nut tart and a thermos of hot chocolate in the hangar at half past five, and Dominik's note in my pocket telling me to come home in one piece."],
  "topic_useless_skill": ["My hands can put on a harness, in the dark, upside down, in a gale, in eleven seconds. Up here nobody's invented the harness yet."],
  "topic_here_better": ["Nobody in Kindlewatch has ever called a helicopter because they were tired of walking. In Switzerland that happens every summer."],
  "topic_kid_trouble": ["At ten I skied off the marked piste to prove I could, and the rescue team had to come and fetch me. That's how I met the man who taught me the job."],
  "topic_settle_down": ["Our house in Ftan with the painted front, Dominik marking homework at the kitchen table, and Ursina asleep on my feet."]
 },
 "history": [
  {"id": "the_cable", "stage": 0,
   "open": "Twenty winters I hung forty metres under a helicopter on a steel cable, {player}. When people fell where nothing could land, I went down to them.",
   "options": [
    {"text": "Weren't you afraid?", "reply": "Every single time, and that's correct. The ones who stop being afraid are the ones I had to go and fetch.", "trust": 2, "impression": "listens"},
    {"text": "Sounds like a fairground ride.", "reply": "A fairground ride where the other passenger is bleeding and the rotor wash takes your hat. Yes, exactly like that.", "trust": 2, "impression": "jokes"},
    {"text": "And now you do it on foot.", "reply": "On foot, in the cold, with a rope and a lantern. It's slower, and it still works.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_probe_line", "stage": 1,
   "open": "After an avalanche we stand in a line, {player}, shoulder to shoulder, and push long thin poles into the snow, step by step, feeling for a body.",
   "options": [
    {"text": "How long can someone survive under there?", "reply": "Fifteen minutes and most of them live, after that it falls away fast. So you probe like it's the first minute, every time.", "trust": 2, "impression": "listens"},
    {"text": "That sounds grim.", "reply": "It's the most hopeful thing I know, a line of strangers searching for someone none of them have met.", "trust": 2, "impression": "jokes"},
    {"text": "You're still probing.", "reply": "For Dominik, yes, every day, in my head. I haven't found the edge of the debris yet.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_classroom", "stage": 2,
   "open": "Dominik teaches the little ones at the school in Ftan, {player}, eleven of them, in Romansh. That morning he was teaching them to write their names.",
   "options": [
    {"text": "Do you think he came through?", "reply": "If a whole helicopter can vanish from over my head, a whole classroom can come through somewhere. I hold on to that, very tight.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about him.", "reply": "Patient, stubborn, terrible at skiing, and the children adore him. He reads them stories with all the voices, even the cow.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about him.", "reply": "I'd like to, actually, which is new. It feels like taking a glove off in the cold.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Here's what I keep from everybody, {player}. Every search I lead, I'm searching for Dominik, and every face I dig out of the snow, I hope for one heartbeat that it's his.",
             "options": [
              {"text": "Then we'll search for him together.", "reply": "Two on a probe line cover twice the snow, and grazcha fich for standing in it.", "trust": 3},
              {"text": "Wherever he is, you won't look alone.", "reply": "Now I need to go and check some buckles, because a rescuer's face isn't for an audience.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. On the mountain the people on your rope are yours, {player}, and nobody on my rope gets left anywhere, ever.",
            "options": [
             {"text": "I'm on your rope.", "reply": "Then I'll come down the cable for you every time, without asking why.", "trust": 3},
             {"text": "I'll hold you to that.", "reply": "Hold me to it every day. A rescuer's word is the anchor everything else hangs off.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel weighs more than a casualty on a stretcher, {player}. Here's my hand, and we're done?",
                 "options": [
                  {"text": "We're done.", "reply": "Good, then help me with this kit, and we won't mention it again.", "trust": 3},
                  {"text": "Only if you make hot chocolate.", "reply": "Proper hot chocolate, with the skin on top, the way the huts make it. That's a deal I'd sign twice.", "trust": 3}
                 ]}
 }
}
