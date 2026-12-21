# -*- coding: utf-8 -*-
"""Djeni Fortes (djeni_tideweaver): Waves 2 and 3, her group lines and voice sheet. The Tideweaver recruits, 21 Dec 2026."""
RID = "djeni_tideweaver"

VOICE = """# Djeni Fortes: voice sheet

From her record (tools/writing/tideweaver_recruits.py) and her Wave 2 and Wave 3 lines. The Northern Barrens, on the
Merchant Coast beach by Beachmaster Kizzle Fuseblast, flying her patched kite as a lookout. Profile:
docs/recruits/djeni_fortes.md.

- **Rhythm:** quick, bright and teasing, sentences that run downhill and pick up speed. She talks to the wind as if it's
  a rude cousin and to people as if she's known them a year. Not Carolina (a Brazilian shaman, sunny and easy) or
  Rafael (a Brazilian tinker who shows off): Djeni is Cape Verdean, wind-mad and restless, and fierce under the grin.
- **Words, across her whole life:**
  - The wind and the water: the trade wind from November to June, Kite Beach, the kite and the bar and the lines, the
    harness hook, a gust she can feel coming on the back of her neck, the reef at Ponta Preta, the lemon sharks in the
    shallows at Shark Bay that won't hurt you if you stand still. About a third.
  - Sal: Santa Maria's pier where the fishermen land tuna, the salt crater at Pedra de Lume where tourists float,
    Espargos with its one traffic light, Palmeira where her father fished.
  - Home: her grandmother Nha Bia, her little brother Edson who swims like a stone, her mother in Lisbon and the Sunday
    voice notes, cachupa on Sundays, pastel com diabo dentro (fish pasties with a devil of chilli inside), grogue, funana
    on the radio, morna when Nha Bia's sad.
  - Kriolu, lightly: "Oi" (hi), "obrigada" (thanks), "sodade" (the longing for somewhere you can't get to), "morabeza"
    (the island's warmth to strangers), "Nha" before her grandmother's name, "mano" for anyone she likes. Sal's tourist
    slogan "no stress", always said ironically. ASCII only. Never phonetic dialect.
- **Humour:** teasing, quick, physical, and aimed at anybody standing still too long.
- **To a group:** "everybody", "my people" when she's happy, never "guys".
- **Never:** turns her back on the water for long; ties a knot she can't undo with one hand; says Edson might have been
  in the sea.
- **Instead of talking:** licks a finger and holds it up to the wind, or checks her lines.
- **Arc: settle** (Edson found on the Echo Isles, and she makes a beach of her own on the Merchant Coast). **Alt:
  homesick** (the trade wind and Sal, and the wrong wind here every morning).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "Northern Barrens",
  "dials": {"warmth": 1.4, "nerve": 1.4, "pride": 1.1, "restless": 1.4},
  "likes": ["new_ground", "boss"],
  "dislikes": ["grinding", "quest_abandoned"],
  "stages": {
   "stranger": "Oi, a new face on my beach! Djeni Fortes, from Sal in Cape Verde, and if you can hold a line, you can help me fix this kite.",
   "acquaintance": "Sal is a flat little island in the Atlantic with more wind than water and more tourists than both. I taught kitesurfing on Kite Beach for eight years, and the wind and I argued every single day.",
   "companion": "That morning I was out with a beginner on the flat water, and the whole sea lit up white under us. The kite went straight up into it with me hanging off the bar, and I came down in a goblin crane, screaming at it in three languages.",
   "friend": "My little brother Edson was on the sand behind me, selling his shell bracelets. He's sixteen and he swims like a stone, so he was on the sand, not in the water, and that means he's somewhere dry. I tell myself that every morning before I fly.",
   "sworn": "On Sal we say morabeza, the warmth you give a stranger till they aren't one. You stopped being a stranger a long way back, and now you're stuck with me, so hold the line."
  },
  "moments": [
   {
    "id": "the_kite",
    "stage": "friend",
    "when": "talk",
    "prompt": "She's sitting in the sand with the kite spread out over her knees, sewing a patch onto it with fishing line and a sail needle Kizzle lent her.",
    "options": [
     {"text": "Why not just make a new one?", "trust": 2,
      "reply": "Because this one brought me here, and I want it to take me somewhere better. Also because the goblins want forty gold for silk, and I'm not paying forty gold to a goblin."},
     {"text": "What do you see from up there?", "trust": 12,
      "reply": "Everything, all the way down the coast, the Southsea sails and the crabs and the fishing boats. Every morning I look at every beach for a boy in a red cap, and every morning I don't see him, and tomorrow I'll look again."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe she's flat on her back in the dirt laughing, and then she isn't laughing, and she sits up very fast to count everybody.",
    "line": "Okay, okay, that was a wipeout, everybody. On the water you just get back on the board and the sea forgets it happened.",
    "options": [
     {"text": "The sea forgets. Does Djeni?", "trust": 8, "mood": 4,
      "reply": "Djeni remembers everything and pretends she doesn't. Come on, up, before the wind changes."},
     {"text": "Let's not do that again.", "trust": 2, "mood": 2,
      "reply": "That's what my students always said, and then the next day they did it again. Up you get, everybody."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "We keep going round the same bit of sand like a kite with a tangled line. There's a whole coast out there, everybody.",
   "leaving_good": "That was a good run and everybody's still got all their fingers. I'm going back to my beach for a bit to fly, so come and find me.",
   "leaving_bored": "Round and round and round, and the wind's not even interesting. Come and find me on the Merchant Coast when there's somewhere new.",
   "after_wipe": "Wipeout, everybody up, and after that somebody tells me who let go of the bar.",
   "wipe_warning": "That's twice now we've gone down on the same wave. On the water, the third time is when you go home and sit in the shade.",
   "wipe_leave": "No, I'm done for today, my people. Three wipeouts and even I sit in the shade and sulk.",
   "zone_warning": "The wind's far too big out here for us yet, and I'd tell a student to pack the kite away. Let's go somewhere smaller first.",
   "zone_leave": "I'm going back to the coast before this place eats me. Come with me, Kizzle's got fried crab.",
   "gear_refuse": "No, obrigada, I can't move in that. If I can't swim in it, I don't wear it.",
   "gear_taken": "Take it, take it, I taught for three years in one pair of shorts and a rash vest.",
   "gear_short": "This robe's thinner than a tourist's excuse. Find me something with a bit more weather in it, please.",
   "gear_upgrade": "Oi, look at this, somebody knew what they were doing! It moves with me and everything.",
   "back": "There you are! I was up on the kite looking for you, and you walked in from the wrong side of the beach.",
   "send_word": "Djeni has sent word from the Merchant Coast. The wind's good and she's ready to go.",
   "walkout_talk": "I walked out on the crew, and I know that's not how it's done. Sit in the sand with me and I'll tell you why.",
   "neglect": "I waited so long I taught a goblin kid to stand up on a plank. He falls off every time, but he's very proud.",
   "asked_to_stay": "One more day, then, but after that the wind's turning and I want to be up in it.",
   "on_break": "Djeni is flying her kite over the Merchant Coast for Beachmaster Kizzle Fuseblast. She'll be ready again in a few days.",
   "mail_yes": "Your letter came on the coast road with sand in it, like everything here. I'll be in {town} in a few days, and I'll bring Kizzle's fried crab.",
   "mail_later": "Not yet, the Southsea boats are back and Kizzle needs my eyes in the sky. Ask me again in a week.",
   "mail_see_me": "That one wants saying to my face, not on paper. Come down to the beach and say it there.",
   "quest_abandoned": "We just let it go? You don't let go of a kite in a strong wind, because it ends up in somebody's face."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Okay, first something to eat, then the beach, then I'll tell you if this place is any good.", "kind": "open"},
   {"text": "And if there's no beach, I'm complaining to somebody important.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "We're out and everybody's still on the board, so that's a good session. No stress!", "kind": "open"}],
  "boss_down": [{"text": "Down it goes like a beginner in a gust! Who's next?", "kind": "reply"}],
  "close_call": [{"text": "Hold on to something, everybody, here comes a big one!", "kind": "open"}],
  "zone_arrive": [{"text": "Feel that wind on the back of your neck? It's telling us something, and I don't like its tone.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "talker", "humour": "joker", "manner": "blunt", "pace": "bold",
  "is": ["young", "sporty", "outdoors", "teacher"],
  "likes": ["funny", "honest", "young", "sporty"],
  "dislikes": ["posh", "cynic"],
  "tags": ["portuguese", "sport", "boats", "sky"],
  "warm_to": ["carolina_shaman", "lucia_suncleric", "rafael_tinker", "hana_shaman"],
  "wary_of": ["esteban_bloodmage"],
  "spar": ["hugo_guardian"]
 },
 "lines": {
  "meet": "Djeni Fortes, from Sal in Cape Verde, kitesurf instructor, and the only person on this coast who can see over the horizon before breakfast.",
  "meet_neighbour": "You walked right under my kite yesterday and didn't look up once. I could've dropped a crab on you.",
  "ask_home": "Was it hot where you come from, or cold, or wet? Tell me the weather first, I always want the weather first.",
  "ask_work": "Go on, how did you pay the rent back home? Your hands look like they had a boss and hated him.",
  "answer_home": "Sal, a flat brown island off the coast of Africa with the whitest beaches you've ever seen and a wind that never stops from November to June.",
  "answer_work": "I taught kitesurfing on Kite Beach in Santa Maria, mostly to Germans and Italians who didn't listen until the wind picked them up and dropped them.",
  "chat_food": "Cachupa on Sunday, beans and corn and whatever fish there is, cooked all morning, and Nha Bia's is the best on the island, and I'll fight you about it.",
  "chat_sleep": "On Sal I slept till the wind woke me, which was early, because it rattled the tin roof. Here the goblins wake me, and they're louder than the wind.",
  "chat_missing": "My mother's voice notes on a Sunday, from Lisbon, ten minutes of gossip about her neighbours, and I played them twice every time.",
  "chat_here": "The sea lit up white under my board and the kite took me straight up into it. I came down in a goblin crane, and they tried to sell me back to myself.",
  "tease_quiet": "So quiet, {name}! On Sal the tourists would pay you to sit on their beach and not talk.",
  "tease_talker": "Oi, {name}, my mother does twelve minutes on a voice note without breathing, and you'd beat her.",
  "tease_careful": "Three checks before every step, {name}. Good, there's an instructor hiding in you somewhere.",
  "tease_bold": "Straight into it, every time, {name}! On Kite Beach I'd have shouted at you most and liked you best.",
  "tease_any": "{name}, you walk like you've never had sand in your shoes in your whole life.",
  "tease_back": "Ha, {name}, that one's going straight to the next German who can't stand on a board.",
  "take_it_kindly": "My grandmother says worse to me every Sunday, {name}, so that's practically a hug.",
  "bristle": "Don't talk about my brother like that, {name}. He's sixteen and he isn't here to answer, so leave him out of it.",
  "needle_quiet": "Say a word, please, anything at all. A quiet beach means somebody's in trouble.",
  "needle_talker": "Take a breath, please, even the wind takes a breath sometimes.",
  "needle_careful": "Every line's been checked twice, and the wind won't wait while you check it a third time.",
  "needle_bold": "Hold on a second, please, even I wait for the gust before I jump.",
  "needle_any": "Enough with that now, it's getting under my skin like sand in a wetsuit.",
  "bite_back": "I'm up on that kite every single morning watching for all of you, and nobody ever looks up and says obrigada.",
  "hurt": "That one got me under the ribs. I'm going down to the water for a while.",
  "laugh_off": "I've been laughed at by forty Germans in one week when the wind dropped me on my face, so go on, keep going.",
  "apologise": "I came in too fast and hard, and I'm sorry. The wind gets into my mouth sometimes.",
  "double_down": "No, every word stays. The wind doesn't apologise, and it was right too.",
  "confide": "{name}, my little brother was on the sand behind me that morning, and he can't swim, not really. I say he's somewhere dry because I can't say anything else and still fly in the morning.",
  "listen": "Come and sit in the sand, {name}, it's still warm. Tell me, and I'll be quiet for once, I promise.",
  "look_out": "Watch out, {name}, it's coming right at you!",
  "accept": "Obrigada, {name}, from the bottom of my heart.",
  "deflect": "Pfft, {name}, a kite bar to the teeth hurts more than this. Save your bandages for somebody who's actually bleeding.",
  "check_in": "{name}, ever since the fight you look like a kite with no wind under it. What's sitting on you?",
  "blame": "Somebody jumped before the gust came, and everybody else got dragged along behind the kite.",
  "thank": "I didn't see it coming at all and you pulled me clear. That's twice my life's been saved by somebody I barely knew, and I'm keeping count.",
  "brush_off": "Anybody on a beach would've grabbed me, and I'd grab you tomorrow. Come on, back to work.",
  "worry": "Easy, {name}, just breathe with me, slow, like when you float. I've got you and you're going nowhere.",
  "handed_down": "It washed up at your feet first, so it goes in your bag. That's fair, even on Sal.",
  "hand_fine": "No, no, you have it. The tide always brings something better in tomorrow.",
  "hand_sulk": "So the kite girl gets the empty bag again. Okay, okay, no stress.",
  "turn_friendly": "The days go faster with you around, {name}. Come down to the beach some morning and I'll get you up on a plank.",
  "turn_friends": "On Sal we'd say you've got morabeza, {name}, and there's nothing better to have, so don't let it go to your head.",
  "turn_grating": "We're like two kites flown too close together, always tangling, and I still fly mine next to yours.",
  "turn_rivals": "If you go in the water I'll pull you out, because that's the rule on any beach. Just don't expect a smile while I do it.",
  "make_up": "This is stupid, and it's heavier than a wet kite. Give me your hand and we'll eat together tonight.",
  "defend": "Oi, back off {name}, please. They carried half of us today and I watched every minute of it.",
  "friend_left": "The crew's been flying crooked with {name} gone. I keep looking round for them and finding an empty bit of beach.",
  "friend_back": "Oi, {name}, you're back! Come here so I can see you're all in one piece.",
  "common_portuguese": "That word you just said, that's how my mother says it. Where did you grow up speaking Portuguese?",
  "common_sport": "You warm your shoulders up before a fight like an athlete. What did you play, back home?",
  "common_boats": "You've got sea legs, I saw it when the ground moved. What did you sail, or what did you fish?",
  "common_sky": "You keep looking up at the sky before we go anywhere, like you're reading it. What did you fly, back home?"
 }
}

GROUP = {
 "voice": "djeni_tideweaver.voice.md",
 "arc": {"shape": "settle", "alt": "homesick"},
 "lines": {
  "g_roast": ["Everybody, that was the worst session since the Italian who flew his kite straight into the beach bar and asked for a drink on the way down.",
              "That was a whole crowd of beginners in a gust, everybody, all arms and no steering."],
  "g_fire_back": ["Go on, Nha Bia says worse to me over a pot of cachupa, and she's holding a wooden spoon when she says it.",
                  "Is that all you've got? The fishermen on Santa Maria pier would eat you for breakfast with the tuna."],
  "g_pile_on": ["Go on, go on, it's the truest thing anybody's said all week.",
                "Ha, and they left out the part where it fell over! Tell everybody the whole thing."],
  "g_peacemake": ["Both of you, stop, please. Two kites crossing lines is how everybody ends up in the water."],
  "g_take_side": ["Do what {name} says, my people. The wind would agree with them, and the wind never agrees with anybody."],
  "g_left_out": ["Carry on without me, then. The wind listens to me about as well as you lot, so I'm used to it."],
  "g_include": ["Oi, {name}, scoot over here, there's space on the blanket and the sand's still warm from the afternoon."],
  "g_bad_plan": ["That way's an onshore wind straight into the rocks. Sensible people go round, so we go round."],
  "g_plan_yes": ["Good plan, that one has somewhere to land at the end of it, so let's go."],
  "g_plan_no": ["No, no, please, not that way. Nobody goes out in that, not even me, and I go out in everything."],
  "g_hype": ["Everybody's still on the board! That's a good session, my people!"],
  "g_toast": ["To everybody who got back to the beach, and to everybody still out there looking, saude to every one of them."],
  "g_cheers": ["To the crew, and to every pair of hands that held a line today, which was all of you."],
  "g_quiet_line": ["On New Year's Eve the whole of Santa Maria goes down to the pier at midnight and runs into the sea in their clothes, and my grandmother does it too, at seventy-one, and nobody can stop her."],
  "g_after_wipe": ["Count your fingers, everybody, and your toes, and then somebody can tell me who let go of the bar."],
  "g_crew": ["My first class who actually listened was eleven Germans in 2019, and you lot are better. Forty knots of wind and I'd still take all of you out on the water."],
  "g_exasperated": ["Ai, not this again. Pass me a tangled line, please, so my hands have something better to do."],
  "g_love_sharp": ["{name} sees the gust coming before the water ripples. My father had that, and he always came home with fish."],
  "g_love_kind": ["Everybody gets looked after by {name}, and nobody ever gets a bill. Nha Bia would like them very much."],
  "g_love_funny": ["My ribs hurt from laughing at {name}, and I'm meant to be the funny one on this beach."],
  "g_love_brave": ["Into the wind first, every single time, that's {name}. I'd take them out in a storm."],
  "g_love_steady": ["{name} doesn't wobble when everything else does. I'd tie my kite to that and sleep."],
  "g_love_clever": ["It's like {name} is up on a kite and sees the whole coast at once. My head's full of wind, so obrigada."],
  "g_love_honest": ["Nha Bia always told me when I was talking rubbish, and now {name} does it, and I've missed it."],
  "g_love_quiet": ["Not one wasted word from {name}, ever, and I'd sit on a quiet beach with that all day."],
  "g_love_fierce": ["{name} goes at an enemy like a lemon shark at a fish. Nothing gets in the way and keeps all its fingers."],
  "g_love_warm": ["With {name} by the fire it feels like a Sunday on Sal with the music on. Keep it up, please."],
  "g_loved": ["Stop it, please, or I'll cry like my mother on a voice note.",
              "Obrigada, that goes in my pocket next to my harness hook."],
  "g_hate_sharp": ["{name} says the sharpest thing in the room and waits for a laugh. On Sal nobody would laugh, they'd just give you the look."],
  "g_hate_kind": ["{name} is so nice they'd hold a door open for a shark. The shark wouldn't say obrigada."],
  "g_hate_funny": ["{name} makes jokes while somebody's bleeding. On my beach you laugh once everybody's back on the sand."],
  "g_hate_brave": ["{name} goes out with no feel for the wind at all, and I've pulled tourists like that out of the reef, crying."],
  "g_hate_steady": ["{name} dawdles while the tide comes in and calls it calm. The tide calls it lunch."],
  "g_hate_clever": ["Ask {name} anything at all and out comes an answer. The wind never once gave me an answer in eight years."],
  "g_hate_honest": ["Every thought in {name}'s head is out loud before it's finished. Some things belong folded in the kite bag till morning."],
  "g_hate_quiet": ["{name} sees trouble coming and says nothing. On a beach that's how somebody drowns."],
  "g_hate_fierce": ["In a fight {name} is a dog let off a lead, and the rest of us chase after with a towel."],
  "g_hate_warm": ["Everybody gets mothered by {name} whether they asked or not, like a grandmother at a christening. Let people breathe, please."],
  "g_respect": ["You and me, {name}, we're a wetsuit full of sand. Still, you finish every single thing you start, and I'll tell the whole beach so."],
  "g_call_out": ["Past the break with nobody watching, {name}? Somebody nearly didn't come back today, and you know who."],
  "g_stung": ["Okay, {name}, that one landed."],
  "g_concede": ["Okay, {name} was right and the kite girl was wrong. Write it on the sand before the tide takes it."],
  "g_nod": ["Oi, {name}, beautiful, like a jump with a clean landing."],
  "g_callback_save": ["When that came in, it was {name} who pulled me clear. You don't forget who pulled you out of the water."],
  "g_callback_clutch": ["{name} stood alone in there while the rest of us got back up, so they drink free grogue in every bar in Santa Maria, on my grandmother's name."],
  "g_callback_callout": ["{name} once told me I was wrong with the whole crew listening, and worst of all, they had it exactly right."],
  "g_former_rivals": ["Me and {name} used to tangle like two kites in a crosswind. These days, if a storm came, I'd pick them for the next board over."],
  "g_changed": ["I laugh at the fire with this crew, really laugh. Last winter I only laughed when the tourists were looking."],
  "g_unguarded": ["When I was nine I stole a tourist's broken board out of the bin behind the hotel and taught myself on it, and I fell off about a thousand times before I stood up once.",
                  "Edson was born the year our father didn't come home, and I carried him round on my hip for two years because Nha Bia was working, and he still thinks that means I'm his boss."],
  "g_clipped": ["It's nothing, it's fine. Pass me that line, please."],
  "g_noticed_open": ["Djeni says Edson's name now like somebody she'll see at the weekend. Nobody's asked her why, so she keeps on saying it."],
  "arg_ask": ["Left or right, {player}? I can't pick, so you choose, you're the one with the map.",
              "Okay, {player}, which way, before the wind decides for us?"],
  "arg_backed_me": ["Obrigada, {player}, I'd have flown that way myself."],
  "arg_backed_them": ["Okay, we go with them, {player}, and I'll be up watching the sky in case."],
  "arg_stayed_out": ["You ducked that one, {player}, like a kid ducking a wave. I saw you."],
  "arg_always_their_side": ["Siding with {name} one more time, {player}? I keep a tally on my kite bar now, and it's getting long."],
  "arg_wallflower": ["If nobody's going to choose, the kite girl chooses, and nobody gets to complain at dinner."],
  "arg_reject": ["No, {player}, not that way. For you I'd go almost anywhere, but not there."],
  "arg_grumble": ["Their way, fine, we'll see. If I'm right, you get one very small told you so, with a smile."],
  "arg_settled": ["Okay, it's decided, back to work, everybody."],
  "seen_listens": ["{player} lets everybody talk before they choose. Good instructors do that, and so do good friends."],
  "seen_truth": ["Good news or bad, {player} gives it to you plain, and I'd go out on the water with that any day."],
  "seen_jokes": ["{player} can make scared people laugh, and that's the best trick there is on a bad day."],
  "seen_stays_out": ["{player} never picks a side when we fight. Sometimes somebody has to grab the bar, though."],
  "seen_biased": ["Some of us get {player}'s best smile and some get the leftovers, and the whole beach knows who."],
  "seen_harsh": ["{player} comes down hard on everybody. Some crews need that, and some just sink."],
  "seed_right": ["That call in there was right, {player}. It's been going round my head all afternoon like a gull."],
  "seed_remember": ["A thing you said this morning is stuck in me, {player}, like a funana song on the radio."],
  "seed_wrong": ["Bad call in there, {player}. The wind was kind to us, and the wind is not a plan."],
  "talk_aftermath_near_death": ["My heart's still out on the water somewhere, {player}. Sit with me a minute, please."],
  "talk_aftermath_wipe": ["We went down hard on that one. Come and help me untangle it like a set of lines after a crash."],
  "talk_aftermath_blame_self": ["That one's on me, {player}. I read the wind and I read it wrong."],
  "talk_aftermath_first_clear": ["We did it and everybody's still here! On Sal that's music on the pier till morning."],
  "talk_development": ["Have you got a minute for me, {player}? There's something going round in my head like a kite in a gust."],
  "talk_relationship_hard_on": ["Easy on {name}, {player}, please. You've been coming down on them like a squall, and they haven't earned it."],
  "talk_relationship_likes_me": ["Wherever I sit, {name} sits next to me, {player}. Perhaps they enjoy a loud mouth for company."],
  "talk_relationship_respect_hate": ["Some days {name} makes me want to scream into the wind, {player}, and if they went in the water I'd be in after them first. Explain that to me."],
  "talk_relationship_acting_off": ["{name} looks wrong to me today, {player}, as flat as the sea before a big wind."],
  "talk_confrontation_favour": ["Whatever shiny thing we find, {player}, you hand it to {name}, and nobody on this crew is blind."],
  "talk_confrontation_dislike": ["Everybody knows {name} gets on your nerves, {player}. It shows like a tourist's sunburn."],
  "talk_confrontation_risks": ["You rush into weather, {player}, and on Sal people who rush end up on the reef at Ponta Preta."],
  "talk_confrontation_wrong": ["You've read {name} upside down, {player}, the way a beginner reads the wind, and somebody has to tell you."],
  "talk_confrontation_trust": ["Would you trust me to read the wind for you, {player}? Say so now, while we're still on the sand."],
  "talk_confrontation_decided": ["You've settled what you think of {name}, then, {player}. Let the wind agree with you."],
  "talk_lands_aftermath": ["Obrigada, {player}, from my whole heart. That's nearly as good as a bowl of Nha Bia's cachupa, and nothing beats that."],
  "talk_lands_development": ["The kite girl is taking advice, and Nha Bia would light a candle in the church for it."],
  "talk_lands_relationship": ["You read {name} clearer than I can, {player}. They can sit on my blanket tonight."],
  "talk_lands_confrontation": ["Okay, I hear you, and tomorrow we both do it cleaner."],
  "talk_shrug_aftermath": ["Maybe, maybe not, and the wind always gives me an answer by breakfast."],
  "talk_shrug_development": ["Who knows, the wind decides most things, and it decides this too."],
  "talk_shrug_relationship": ["Could be, but {name} keeps whatever's under their water a long way down."],
  "talk_shrug_confrontation": ["Then we find out, like a new beach you've never flown before."],
  "talk_stings_aftermath": ["That's too much for one night. I'm going down to the water for a while."],
  "talk_stings_development": ["Ouch, and on Sal the things that hurt to hear are usually true."],
  "talk_stings_relationship": ["That's unfair on {name}, and on me too, and I'd like it to sink now, please."],
  "talk_stings_confrontation": ["That one went in deep, {player}. I'll be at the water till it stops stinging."],
  "talk_door_closed": ["Not now, please. My head's up in the wind somewhere and it isn't down yet."],
  "talk_re_aftermath_comfort": ["Obrigada, {player}, that was kind, and I needed kind today."],
  "talk_re_aftermath_honest": ["Yes, that's true, and from a friend it lands softer than from the sea."],
  "talk_re_aftermath_joke": ["Ha, that joke's awful, and I laughed, so you win."],
  "talk_re_aftermath_listen": ["I went on and on like a voice note from my mother and you stayed for every minute, so obrigada."],
  "talk_re_aftermath_tough": ["Yes, it was a bad day, the sea had its fun, and tomorrow we go out again."],
  "talk_re_clear_comfort": ["What a beautiful day, and every one of us came home."],
  "talk_re_clear_honest": ["Good work, but in there luck held us up once, and tomorrow luck doesn't get a vote."],
  "talk_re_clear_joke": ["For that, the grogue's on me, if anybody on this coast has ever heard of grogue."],
  "talk_re_clear_listen": ["Obrigada for letting me go on. When the day's good my mouth runs like the tide."],
  "talk_re_clear_tough": ["Enough clapping, everybody. Tomorrow there's another day of it."],
  "talk_re_confrontation_comfort": ["That's decent of you, {player}, and I'm keeping it."],
  "talk_re_confrontation_honest": ["Straight words are good, because on the water nothing else floats."],
  "talk_re_confrontation_joke": ["You'd crack jokes on a sinking boat. Okay, we leave it there."],
  "talk_re_confrontation_listen": ["You heard me out, all of it, and on Sal that settles it."],
  "talk_re_confrontation_tough": ["Okay, it's said, and now I drop it in the sea."],
  "talk_re_development_comfort": ["That's kind of you, and it goes in my pocket with the hook."],
  "talk_re_development_honest": ["That's true, and somebody needed to say it to me, so obrigada."],
  "talk_re_development_joke": ["Ha, my brother says that, and he's wrong about everything except football."],
  "talk_re_development_listen": ["You let me go on and your eyes never once went to the sea, and that means a lot."],
  "talk_re_development_tough": ["Less moaning, more flying, yes. Nha Bia shouted that across the yard every morning."],
  "talk_re_relationship_comfort": ["Maybe I came at {name} like a gust at a beginner. I'll be gentler."],
  "talk_re_relationship_honest": ["Yes, that's {name} to the bone, and I hate it."],
  "talk_re_relationship_joke": ["Ha, put me and {name} on boards for an afternoon, and nobody would have the breath to argue."],
  "talk_re_relationship_listen": ["Obrigada, I needed to shout about {name} at somebody who isn't the sea. The wind's dropped a bit now."],
  "talk_re_relationship_tough": ["Okay, I'll go and find {name} and fix it. Obrigada for the push."],
  "arc_cracks": ["I bought two shell bracelets from a troll trader today, {player}, without thinking, one for me and one for my brother. Then I hid his at the bottom of my bag, under the kite."],
  "arc_turn": ["Every morning I fly the kite to look for him, {player}, and every morning I come down. Time I went looking on the ground, with my own feet."],
  "arc_become": ["He's on the Echo Isles, {player}, spear fishing with the trolls and selling shell bracelets to anybody who stands still. Sixteen years old, and he's taught a whole island to haggle."],
  "arc_failed": ["The kite can do the looking from now on. Leave it, please, and don't send anybody for me."],
  "alt_turn": ["Next week I'll find a boat going west and I'll go home, {player}, you'll see. Don't look at me like that."],
  "alt_become": ["The trade wind's out there somewhere past the horizon, and I can feel it some mornings. Leave me the beach and go on without me."],
  "g_roast_after": ["That was a disaster, my people, and I love every one of you, and tomorrow we steer better."],
  "g_after_wipe_after": ["Nobody's in the water and everybody's on the sand, so that counts as a good day."],
  "g_toast_after": ["Saude, everybody, and to Edson on the Echo Isles robbing tourists with his bracelets. Lift your cups for whoever you're missing too."],
  "g_crew_after": ["This is my crew now. I'd take all of you to Sal on New Year's Eve and throw you in the sea in your clothes."],
  "g_quiet_line_after": ["Edson's decided I'm allowed the crew and him at once, on one condition, that I watch him fish every full moon. So I fly in the morning and sail on the full moon, and that's my life now."],
  "g_loved_after": ["Obrigada from the bottom of my heart. Sit down, there's fried crab, and Edson sent a bracelet for everybody."],
  "g_roast_alt_after": ["That was bad, all of it. In Palmeira they'd have thrown us back."],
  "g_after_wipe_alt_after": ["Up, everybody, and back to work. Nobody mentions it at dinner."],
  "g_toast_alt_after": ["Here's to Sal and the trade wind, and next week I'm finding a boat home, you'll see."],
  "g_crew_alt_after": ["You'll do, I suppose. My first class was worse."],
  "g_quiet_line_alt_after": ["At home the wind's turning, and the season's starting on Kite Beach, and somebody else is teaching my Germans."],
  "g_loved_alt_after": ["Yes, yes, obrigada. Where's my sail needle gone? This kite won't fix itself."],
  "lately_lean": ["Talks about Edson the way you talk about somebody you'll see at the weekend."],
  "lately_lean_alt": ["Spends every spare hour up on the kite, looking west at nothing."],
  "lately_set": ["Sails to the Echo Isles on every full moon, and comes back with shell bracelets for the whole crew."],
  "lately_set_alt": ["Talks about Sal as if she's sailing home next week, every week."],
  "lately_done": ["Teaches anybody who'll stand still to read the wind, and laughs loudest at the fire."],
  "lately_done_alt": ["Has stopped going into town, and sleeps on the beach with the kite over her like a blanket."],
  "lately_failed": ["Has stopped flying the kite, and sits on the sand with her back to the crew."],
  "t_raise": ["Okay, everybody answers this one, no skipping: {topic}",
              "Okay, one for the fire, and the kite girl goes last: {topic}"],
  "t_react_warm": ["Beautiful, {name}, there's sea in that answer."],
  "t_react_laugh": ["Ha, {name}, my mother needs to hear that one on Sunday!"],
  "t_react_tease": ["Oh come on, {name}, that's what you'd tell a tourist. Now the real one."],
  "t_react_same": ["That's exactly what I was going to say, {name}, you took it right out of my mouth."],
  "t_ask_player": ["Okay, {player}, everybody's waiting for you, and I'm not very patient."],
  "t_guess_player": ["I bet my good kite {player} answers soft and true and then pretends they never said anything."],
  "topic_miss_most": ["Sunday on Sal, cachupa on the stove all morning, funana on the radio, and Nha Bia dancing in the kitchen when she thinks nobody's looking."],
  "topic_first_night": ["I slept under the goblins' crane wrapped in my own kite, with the sea going in and out, and I talked to Edson all night as if he could hear me."],
  "topic_worst_shift": ["A gust came through at forty knots with three beginners on the water, and I had to get all three in on my own. I got all three, and then I was sick behind the shop."],
  "topic_last_meal": ["A pastel com diabo dentro from the woman by the pier, a fish pasty with a devil of chilli inside, and a cold coffee, at seven in the morning."],
  "topic_useless_skill": ["I can tell you the wind speed to one knot by the feel of it on my neck. Here nobody even knows what a knot is."],
  "topic_here_better": ["Not one person in this world wants a selfie with me and my kite. On Sal that was every single day."],
  "topic_kid_trouble": ["At twelve I swam out to the Shark Bay rocks on a dare to touch a lemon shark, and I touched it, and Nha Bia didn't speak to me for a week."],
  "topic_settle_down": ["A little kite school on a windy beach, Edson selling bracelets at the door, and my grandmother in a chair in the shade telling everybody they're doing it wrong."]
 },
 "history": [
  {"id": "the_trade_wind", "stage": 0,
   "open": "On Sal the trade wind blows from November to June without stopping once, {player}. You don't fight it, you lean on it.",
   "options": [
    {"text": "Does it ever stop?", "reply": "In the summer, for a few weeks, and the whole island goes quiet and strange and nobody knows what to do with their hands.", "trust": 2, "impression": "listens"},
    {"text": "Sounds exhausting.", "reply": "It's heaven if you've got a kite, and terrible if you've got a hat.", "trust": 2, "impression": "jokes"},
    {"text": "The wind here feels different to you.", "reply": "It does, it's lazy and then it's rude. I'm still learning it, like a new student.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "nha_bia", "stage": 1,
   "open": "My grandmother raised me and Edson in two rooms behind the church, {player}, after our father didn't come home from a squall.",
   "options": [
    {"text": "What's she like?", "reply": "Small, loud and seventy-one, and she runs into the sea in her clothes every New Year's Eve, and she thinks I'm a terrible cook.", "trust": 2, "impression": "listens"},
    {"text": "She sounds terrifying.", "reply": "She is, and she'd like you for saying so. She thinks fear is a kind of respect.", "trust": 2, "impression": "jokes"},
    {"text": "You miss her.", "reply": "Every Sunday, when I'd usually be eating her cachupa and telling her she put too much salt in it.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "edson", "stage": 2,
   "open": "My brother Edson sells shell bracelets on the beach to the tourists, {player}. He haggles like a goblin and swims like a stone.",
   "options": [
    {"text": "He was on the beach that morning.", "reply": "On the sand behind me, with his tray. I saw his red cap a second before everything went white. I haven't told anybody that part.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about him.", "reply": "Sixteen, skinny, all elbows, and he thinks he's going to be a footballer. He's terrible at football too.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about it.", "reply": "No, I want to, for once. It's like letting out a line that's been wound too tight.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Only you get this one, {player}. Up on the kite each morning, I'm looking for a red cap on a beach, because Edson was on the sand behind me when the sea went white.",
             "options": [
              {"text": "Then we'll look on the ground too.", "reply": "Feet on the ground and a kite in the sky, that's a proper search, and obrigada for it.", "trust": 3},
              {"text": "Wherever he is, you won't look alone.", "reply": "Now I have to go and check my lines, because instructors don't cry in front of students.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. On Sal, the people you'd hand your kite to in a storm are family, {player}, and I'd hand you mine.",
            "options": [
             {"text": "I'll hold the line.", "reply": "Yes, you will. That's exactly why it's yours.", "trust": 3},
             {"text": "Even in a storm?", "reply": "Especially in a storm. That's the only time it matters who's holding it.", "trust": 3}
            ]},
  "reconciled": {"open": "This fight is heavy as a soaked kite, {player}, and I'm sick of dragging it. Give me your hand, and it's finished?",
                 "options": [
                  {"text": "It's over.", "reply": "Bom, then help me with these lines, and it's buried in the sand.", "trust": 3},
                  {"text": "Only if you make cachupa.", "reply": "Find me corn and beans and a big pot and I'll make enough for the whole coast. That's a promise on Nha Bia's spoon.", "trust": 3}
                 ]}
 }
}
