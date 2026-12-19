# -*- coding: utf-8 -*-
"""Karmenu Borg (karmenu_runemaster): Waves 2 and 3, his group lines and voice sheet. The Caelora route, 18 Dec 2026."""
RID = "karmenu_runemaster"

VOICE = """# Karmenu Borg: voice sheet

From his record (tools/writing/caelora_recruits.py) and his Wave 2 and Wave 3 lines. The Stormbelt, on the Breakwater by
Stormwarden Hale Brennick, rebuilding the sea wall in dry stone. Profile: docs/recruits/karmenu_borg.md.

- **Rhythm:** big, warm and running on, a storyteller who starts a sentence with his hands and finishes it with a laugh.
  Exaggerates every fish and every storm, then tells you the true size without being asked. Pious in the easy way of a
  man who goes to the early mass and then swears at the outboard. Not Yiannis (a Cretan octopus diver, proud and
  devout) or Connor (an Aran lobsterman, dry and few-worded): Karmenu is loud, sunny and Maltese, and he builds walls
  in the afternoon.
- **Words, across his whole life:**
  - The sea: the luzzu (his painted wooden boat, the Marija, yellow and blue and red), the eye painted on her bow so she
    can see the way home, lampuki season in the autumn, the kannizzati (rafts of palm fronds the dorado shelter under),
    the Gozo channel, the Inland Sea at Dwejra. About a third.
  - Stone: rubble walls built without mortar, every stone with a face and a back, the terraced fields above Xlendi,
    the farmer who taught him at fourteen.
  - Home: his wife Marija, whose family works the salt pans at Xwejni, their two grown boys in Malta proper, the festa
    of Santa Marija on the fifteenth of August with the petards going off, pastizzi, Gozitan ftira, gbejniet (little
    sheep's cheeses), rabbit stew.
  - Maltese, lightly: "Mela" (well then, so), "Iva" (yes), "Grazzi" (thanks), "Sahha" (health, and goodbye), "qalbi"
    (my heart) for people he likes, "ajma" when things go wrong. ASCII only. Never phonetic dialect.
- **Humour:** fish stories, the size of them, and teasing the young about their hands.
- **To a group:** "the whole crew", "my hearts" when he's happy, never "guys".
- **Never:** builds anything with mortar if he can help it; puts out to sea without crossing himself; says Marija is
  gone.
- **Instead of talking:** picks up a stone, turns it in his hand to find its face, and sets it somewhere better.
- **Arc: belonging** (Marija found, and he keeps his place with the crew as well). **Alt: homesick** (the wall and the
  sea are all he looks at, and he talks about Gozo as if he's going back next week).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "The Stormbelt",
  "dials": {"warmth": 1.5, "nerve": 1.1, "pride": 1.1, "restless": 0.9},
  "likes": ["town", "quest"],
  "dislikes": ["quest_abandoned", "wipe"],
  "stages": {
   "stranger": "Mela, a new face on the Breakwater! Karmenu Borg, from Gozo, and if you can lift a stone, I've got a wall that needs you.",
   "acquaintance": "Gozo, the little island next to Malta, in the middle of the sea. Fishing in the morning and walls in the afternoon, thirty years, and my wife's salt on the table every night.",
   "companion": "That morning I was out in the channel on the Marija at first light, pulling the lampuki nets, and the sea went white as milk. When it cleared, my boat was on top of this wall in pieces, and I was in the water beside it, swearing at the Madonna.",
   "friend": "Marija was at the salt pans that morning, on the rocks at Xwejni right on the edge of the sea. I tell everybody she's safe at home, qalbi, because if I say anything else out loud, I'll have to think it.",
   "sworn": "On Gozo, when you build a wall with a man, you're bound to him as long as the wall stands, and my walls stand three hundred years. Sahha, my friend. You're stuck with me now."
  },
  "moments": [
   {
    "id": "the_eye",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's crouched on the wall with a pot of blue paint and a brush from Doran Pike's yard, painting a big careful eye on a plank.",
    "options": [
     {"text": "What's the eye for?", "trust": 12,
      "reply": "Every luzzu has one, on both sides of the bow, so the boat can see where it's going and find the way home. The Phoenicians did it, and my grandfather did it, and now Rodhaven's skiffs have them too."},
     {"text": "Doran won't like paint on his planks.", "trust": 0,
      "reply": "Doran already said yes, he only pretended to say no. Every boatman knows a boat with no eyes is a blind boat."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's sitting in the mud with his hand flat on his chest, and he crosses himself before he looks round.",
    "line": "Ajma, everybody count your fingers. My nanna said if you still have ten, God isn't finished with you.",
    "options": [
     {"text": "Ten here, Karmenu.", "trust": 8, "mood": 4,
      "reply": "Mela, ten for you, ten for me, and the Madonna gets a candle when we find a church. Up, slowly, the whole crew."},
     {"text": "Let's not do that again.", "trust": 2, "mood": 2,
      "reply": "That's what I said to the sea every winter for thirty years, and every winter she did it again anyway."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "We keep sailing the same bit of water, and even the gulls are bored of us. There's a whole sea out there.",
   "leaving_good": "Good work, the whole crew, and nobody drowned. I'm going back to my wall for a bit, the stones miss me.",
   "leaving_bored": "Round and round like a boat with no eyes. Come and find me on the Breakwater when there's somewhere to go.",
   "after_wipe": "Count your fingers, everybody, then we stand, then we talk about it.",
   "wipe_warning": "Twice in the water now. On Gozo, the second time the sea knocks you down, you go home and mend nets.",
   "wipe_leave": "Le, that's enough for me, I'm going back to the Breakwater. Even a fool doesn't put out three times into the same squall.",
   "zone_warning": "This water is too deep for our little boat yet. Turn the bow round before it gets ideas.",
   "zone_leave": "I'm turning back to the Breakwater, qalbi. Come with me, there's rabbit if Doran caught one.",
   "gear_refuse": "Grazzi, but no. This coat has seen me through two storms already, and I don't change coats in a storm.",
   "gear_taken": "Take it, take it, my nanna fished in a cardigan, and I'll manage fine.",
   "gear_short": "This robe is thinner than a priest's patience. Find me something with a bit of weather in it.",
   "gear_upgrade": "Mela, look at that, proper work! Whoever stitched this knew the sea.",
   "back": "There you are! I was painting an eye on everything so you'd find the way back, and look, it worked.",
   "send_word": "Karmenu has sent word from the Breakwater. Another length of wall is up, and he's ready to go.",
   "walkout_talk": "I walked off the crew, and that's not like me. Sit on the wall, and I'll tell you why.",
   "neglect": "I waited so long I built forty metres of sea wall. Hale Brennick says he's going to name it after me.",
   "asked_to_stay": "One more day, then. After that the wall needs me before the next big sea.",
   "on_break": "Karmenu is rebuilding the sea wall on the Breakwater beside Stormwarden Hale Brennick. He'll be ready again in a few days.",
   "mail_yes": "Your letter came on Doran's skiff, wet, like everything here. I'll be in {town} in a few days, and I'll bring salt.",
   "mail_later": "Not yet, the big seas are coming and the wall's half done. Ask me again when it's built.",
   "mail_see_me": "Le, that one wants saying with a face. Come down to the Breakwater and say it there.",
   "quest_abandoned": "We leave it half built? A half wall is worse than no wall, because people trust it."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Mela, first a church, then a baker, then I'll tell you if this place is any good.", "kind": "open"},
   {"text": "And if there's no church, the baker will do for both.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Back in harbour, the whole crew, and every boat with its eyes open. Sahha!", "kind": "open"}],
  "boss_down": [{"text": "Bigger than a tuna and twice as stupid. Down it goes!", "kind": "reply"}],
  "close_call": [{"text": "Ajma, hold on to something, here comes the wave!", "kind": "open"}],
  "zone_arrive": [{"text": "Smell that air, qalbi, it tells you what the weather's going to do before the sky does.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "talker", "humour": "joker", "manner": "gentle", "pace": "steady",
  "is": ["host", "worker", "pious", "maker", "outdoors"],
  "likes": ["funny", "honest", "worker", "host"],
  "dislikes": ["posh", "cynic"],
  "tags": ["boats", "stone", "faith", "parent"],
  "warm_to": ["connor_shaman", "yiannis_paladin", "luka_stormbringer", "bashir_witchhunter"],
  "wary_of": ["silas_rogue"],
  "spar": ["tobias_paladin"]
 },
 "lines": {
  "meet": "Karmenu Borg, from Gozo, fisherman and waller, and the best pastizzi maker on this whole island, because I'm the only one.",
  "meet_neighbour": "You walked past my wall yesterday and didn't put a single stone on it. I forgive you, but the wall remembers.",
  "ask_home": "Is there sea where you come from, qalbi, or only land? Describe it for me, the colour of it.",
  "ask_work": "Show me your hands, qalbi, and I'll guess your trade before you tell me. Go on, what was it?",
  "answer_home": "Gozo, the small island beside Malta, with terraced fields, a citadel on the hill and the sea all round it, so blue it hurts.",
  "answer_work": "Fisherman in the mornings on my luzzu, and in the afternoons I built rubble walls for the farmers, the old way, with no mortar.",
  "chat_food": "Gozitan ftira from the wood oven, potatoes and capers and a little anchovy, and a gbejna cheese on the side. Marija's mother made the best on the island.",
  "chat_sleep": "In bed by nine and up at four for the boat, like a good fisherman. Up here the storm decides, and the storm is a bad fisherman.",
  "chat_missing": "The festa of Santa Marija in August, the whole village out in the square, the band playing, and the petards going off until the dogs hide under the beds.",
  "chat_here": "On the Marija at dawn, nets half in, and the sea went white as milk. Then the boat came apart on top of this wall, and I was in the water calling for my wife.",
  "tease_quiet": "So quiet, {name}! Back home we'd think you were a priest or a policeman.",
  "tease_talker": "Mela, {name}, you've out-talked me, and my wife says nobody's done that since the bishop.",
  "tease_careful": "You test every stone before you stand on it, {name}. Good, there's a waller hiding in you.",
  "tease_bold": "Straight out into the weather, {name}, like a tourist in a rented boat. The sea loves those, for lunch.",
  "tease_any": "{name}, with those soft hands, the farmers on Gozo would give you a broom and point at the church steps.",
  "tease_back": "Ha, {name}, good one! I'll tell that to Marija, and she'll laugh at me for a week.",
  "take_it_kindly": "My nanna said the same thing to me, {name}, and she hit me with a spoon after, so you're being kind.",
  "bristle": "Watch your mouth about my wife, {name}. You've never met her, and that's your loss, not mine.",
  "needle_quiet": "Say something, qalbi, please. A quiet crew on a boat means somebody's about to be sick.",
  "needle_talker": "Mela, let somebody else steer the conversation for one minute. Even I need to breathe.",
  "needle_careful": "Every rope's been checked, qalbi, and the sea won't wait for you to check them twice more.",
  "needle_bold": "Slow down, please. The sea rewards a patient man and drowns the other kind.",
  "needle_any": "Enough with that, please. It's getting into me like salt into a cut.",
  "bite_back": "All day I hold the wall together while the rest of you run about. That's work too, and nobody says grazzi.",
  "hurt": "Ajma, that hit the hull below the waterline. I'm going to sit with my stones for a while.",
  "laugh_off": "Every Christmas for twenty years my brothers-in-law have roasted me harder than the turkey, and I still eat their food.",
  "apologise": "I spoke like a squall, and I'm sorry for it. The salt gets into my temper sometimes.",
  "double_down": "Le, I meant it, every word. Somebody has to say it before the boat goes over.",
  "confide": "{name}, Marija was standing on the rocks at the salt pans right on the edge of the sea that morning. I say she's safe at home because I'm afraid of what else is true.",
  "listen": "Sit on the wall, {name}, the stones are warm. Tell me, and I'll keep my big mouth shut for once.",
  "look_out": "Watch out, {name}, it's coming at you!",
  "accept": "Grazzi, {name}, from my whole heart.",
  "deflect": "Ajma, this is nothing, {name}, a moray bit me worse in ninety-six. Go and help somebody who's actually bleeding.",
  "check_in": "You've gone quiet since that fight, {name}, like a boat that's taking on water. What's sitting on you?",
  "blame": "Somebody went out past the wall before the weather turned, and we all got wet for it.",
  "thank": "Madonna, I never saw that coming, and you dragged me clear of it. I'll light a candle for you in every church I find, for life.",
  "brush_off": "Any fisherman does the same for another, and so would you. There's no grazzi in the water.",
  "worry": "Easy, {name}, like a boat on a mooring, easy. I've got you, the sea's calm, and you're not going anywhere.",
  "handed_down": "You found this before I did, qalbi, so back it goes into your bag, and that's only fair.",
  "hand_fine": "Keep it, qalbi. The sea always brings something better in on the next tide.",
  "hand_sulk": "Mela, the waller gets the empty net again, and that's fishing for you.",
  "turn_friendly": "A long day goes quicker with you in the boat, {name}. Come and lift stones with me on the Breakwater sometime.",
  "turn_friends": "On Gozo, {name}, once you've built a wall with a man, he's family, and we've built a hundred.",
  "turn_grating": "Like two cats in one fishing basket, us, and still I keep the wall up for you.",
  "turn_rivals": "If the boat goes over, it's my hand on your collar, because that's the sea's law. Don't ask me to smile while I do it.",
  "make_up": "This is stupid, {name}, and my back's too old to carry it round. Give me your hand, and we'll eat together tonight.",
  "defend": "Basta, off {name}'s back. They carried half the crew today, and I watched them do it.",
  "friend_left": "The crew's lopsided without {name}. Every time I look round for them I find the empty side of the boat.",
  "friend_back": "Sahha, {name}, back in harbour at last! Come here, so I can see you're all in one piece.",
  "common_boats": "When the ground rolls, your knees go soft like a sailor's. What did you sail, back home?",
  "common_stone": "You pick up a stone like you're looking for its face. Did you build walls back home?",
  "common_faith": "I saw you bow your head before we went in. Which saint looks after you?",
  "common_parent": "You've got the look of somebody whose children are somewhere else. How many, and how old?"
 }
}

GROUP = {
 "voice": "karmenu_runemaster.voice.md",
 "arc": {"shape": "belonging", "alt": "homesick"},
 "lines": {
  "g_roast": ["Mela, that was the worst day's fishing since my brother-in-law took the boat out drunk at the festa and came back with a pram.",
              "The whole crew, that was a regatta of tourists in pedal boats, all splashing and no steering."],
  "g_fire_back": ["Keep going, qalbi, Marija's mother says worse over a plate of rabbit, and she says it holding a wooden spoon.",
                  "Is that all? On Gozo, the old men on the church steps would eat you alive before mass."],
  "g_pile_on": ["Go on, go on, it's the truest thing anybody's said all week.",
                "Ha, and they left out the bit with the anchor! Tell them all of it."],
  "g_peacemake": ["Basta, both of you, sit down. Two men arguing in a small boat is how the boat goes over."],
  "g_take_side": ["Listen to {name}, everybody, because they've got it right, and I'd tell the bishop the same."],
  "g_left_out": ["Carry on, carry on, I'll talk to my stones, they're better listeners anyway."],
  "g_include": ["{name}, come here, there's room on the wall and the stones are still warm from the sun."],
  "g_bad_plan": ["That way the boat goes on the rocks, qalbi. Sensible fishermen take the coast road, so we do too."],
  "g_plan_yes": ["Mela, good, that plan has a harbour at the end of it, so cast off."],
  "g_plan_no": ["Le, le, please, we hug the coast. Nobody takes that channel because it's full of teeth."],
  "g_hype": ["Sahha, the whole crew! Everybody's still in the boat! Light the petards!"],
  "g_toast": ["To the boats that came home, and to the ones still looking, Sahha to every one of them."],
  "g_cheers": ["To the wall, and to every pair of hands that put a stone in it, which today was all of you."],
  "g_quiet_line": ["On the eve of the festa the whole village climbs the church roof and hangs lights in the shape of the saint, and when they switch them on, the old women cry, every year, and so do I."],
  "g_after_wipe": ["Everybody count your fingers, then we stand, then we talk."],
  "g_crew": ["This is a good crew, the best I've sailed with since my father. I'd take any one of you out into the channel in winter."],
  "g_exasperated": ["Madonna, this again. Somebody hand me a stone so I've got something to do with my hands."],
  "g_love_sharp": ["{name} sees the squall coming before the gulls do. My father had that, and he never lost a net."],
  "g_love_kind": ["Everybody gets looked after by {name}, and nobody ever sees a bill. Marija would feed you until you begged her to stop."],
  "g_love_funny": ["My ribs hurt from laughing at {name}, and I'm supposed to be the funny one on this boat."],
  "g_love_brave": ["Into the weather first, every time, that's {name}. I'd put that one in the bow of my boat."],
  "g_love_steady": ["{name} doesn't shake when the deck rolls under them. I'd build a wall beside that any day."],
  "g_love_clever": ["{name} sees three moves ahead, like a man playing cards with the priest. My head is full of fish, so grazzi."],
  "g_love_honest": ["Marija always called my rubbish rubbish, and now {name} does it, and the Madonna knows I've missed it."],
  "g_love_quiet": ["Not a word wasted from {name}, ever, and I'd share a long night's fishing with that kind of quiet."],
  "g_love_fierce": ["{name} goes at an enemy like a dentex at a lure. Nothing gets in the way and lives."],
  "g_love_warm": ["With {name} beside the fire, even the Stormbelt feels like August in the square. Keep it up, qalbi."],
  "g_loved": ["Basta, stop, or I'll cry like an old woman at the festa lights.",
              "Grazzi, qalbi, that goes in my pocket next to my rosary."],
  "g_hate_sharp": ["That tongue of {name}'s draws blood, and they think it's clever. On Gozo we'd call it rude and leave it there."],
  "g_hate_kind": ["{name} is so nice they'd hold the door open for a shark. The shark wouldn't say grazzi."],
  "g_hate_funny": ["{name} cracks jokes while somebody's bleeding. In my village we laugh after the doctor's gone home."],
  "g_hate_brave": ["{name} goes out past the wall with no weather sense at all. I've pulled men like that out of the channel, not always alive."],
  "g_hate_steady": ["{name} dawdles while the tide comes in. They call it calm, and the tide calls it lunch."],
  "g_hate_clever": ["Ask {name} anything and out comes an answer, and the sea's never asked anybody for an answer in its life."],
  "g_hate_honest": ["Every sharp word in {name}'s head is out on the deck before it's cooled. Some words should sit in the boat until the morning."],
  "g_hate_quiet": ["{name} sees trouble and says nothing about it. On a boat, a quiet man who saw the rock is the worst kind."],
  "g_hate_fierce": ["In a fight {name} is a bull loose at the festa, and the rest of us sweep up the broken plates."],
  "g_hate_warm": ["Ajma, {name} fusses over us like a nanna at a christening. Let the people breathe."],
  "g_respect": ["We rub, {name}, you and me, like a rope on a gunwale. Still, no job of yours was ever left half done, and I'll say that in front of anybody."],
  "g_call_out": ["{name}, you went out past the wall with nobody behind you. The sea nearly had somebody today."],
  "g_stung": ["Le, {name}, that one landed."],
  "g_concede": ["The old fisherman was wrong and {name} was right. Write it on the church door."],
  "g_nod": ["Mela, {name}, beautiful work, like a wall that'll stand three hundred years."],
  "g_callback_save": ["When the fall came in there, it was {name} who dragged me clear. A fisherman never forgets who pulled him out of the water."],
  "g_callback_clutch": ["For keeping the line by themselves in there, {name} drinks free in every bar in Victoria, on my father's name."],
  "g_callback_callout": ["Once, in front of everybody, {name} told the old fisherman he was wrong. Correctly, which was worse."],
  "g_former_rivals": ["Me and {name} used to grind like two stones set wrong in a wall. Now I'd want them in the boat beside me in a gregale."],
  "g_changed": ["This crew has me laughing again at the fire. Last winter I only laughed when people were looking."],
  "g_unguarded": ["My nanna crossed herself at every chapel on the road from Xaghra to Victoria, eleven of them, and she made the bus driver slow down for every one.",
                  "Marija did the proposing, not me. On the salt pans, with salt in her hair, and she said if I didn't say yes she'd push me in the sea, and I believed her."],
  "g_clipped": ["Le, it's nothing, qalbi. Pass me that stone."],
  "g_noticed_open": ["Karmenu has started saying Marija's name like somebody who's coming home soon. Nobody's asked him why, so he keeps on saying it."],
  "arg_ask": ["Two ways to steer, {player}, and I can't pick between them. You're the skipper, so you choose.",
              "Mela, {player}, steer us, before the weather grabs the tiller."],
  "arg_backed_me": ["Grazzi, {player}, that's the way I'd have steered too."],
  "arg_backed_them": ["Their way, then, {player}, and I'll sit in the bow and watch for rocks."],
  "arg_stayed_out": ["You kept your hands off that one, {player}. Smart, maybe, and I noticed it."],
  "arg_always_their_side": ["{name} again, {player}? I've started cutting little marks into the gunwale."],
  "arg_wallflower": ["If nobody will steer, the oldest fisherman steers, and nobody complains about it at dinner."],
  "arg_reject": ["Le, {player}, not that. For you I'd sail almost anywhere, but I won't sail that way."],
  "arg_grumble": ["Their way, mela, and we'll see. If the old fisherman turns out right, you'll get one small told you so, with a smile."],
  "arg_settled": ["Mela, it's decided. Back to work, the whole crew."],
  "seen_listens": ["Before steering, {player} lets everybody in the boat have their say. Good skippers do that."],
  "seen_truth": ["Bad weather, good weather, {player} tells it plainly. I'd sail with them through any squall."],
  "seen_jokes": ["{player} can make a frightened crew laugh. My father could do that in a gale."],
  "seen_stays_out": ["{player} keeps clear of quarrels. Sometimes the skipper has to step in, though."],
  "seen_biased": ["There are favourites in this boat, and {player} picked them, and the whole harbour knows who."],
  "seen_harsh": ["Heavy hands from {player}, on everyone. Some crews need that, and some just sink."],
  "seed_right": ["You steered us true in there, {player}. It's been in my head the whole afternoon."],
  "seed_remember": ["A thing you said this morning won't leave me, {player}, like a tune from the festa band."],
  "seed_wrong": ["That was the wrong way to steer, {player}. The weather was kind, and the weather is not a plan."],
  "talk_aftermath_near_death": ["My heart's still in the water, {player}. Sit with me a minute, please."],
  "talk_aftermath_wipe": ["We went under on that one. Come, we'll untangle it like a net after a storm, knot by knot."],
  "talk_aftermath_blame_self": ["That one's on me, {player}. I read the weather and I read it wrong."],
  "talk_aftermath_first_clear": ["Done, and the whole crew came home! On Gozo, that's petards and a band."],
  "talk_development": ["{player}, have you got a minute for me? Something's been turning over in my head like a stone in the surf."],
  "talk_relationship_hard_on": ["You've been heavy on {name}, {player}, heavier than they've earned, I think."],
  "talk_relationship_likes_me": ["{name} always finds the bit of wall next to mine, {player}. Maybe they like a big mouth for company."],
  "talk_relationship_respect_hate": ["{name} drives me mad, {player}, yet if they went overboard I'd be in the water first. Explain that to me."],
  "talk_relationship_acting_off": ["Have you seen {name} today, {player}? Flat like the sea before a blow."],
  "talk_confrontation_favour": ["Every good catch lands in {name}'s basket, {player}, and the boat notices."],
  "talk_confrontation_dislike": ["There's no love from you for {name}, {player}, and you hide it worse than a priest hides a hangover."],
  "talk_confrontation_risks": ["You put out into weather too fast, {player}. At home, the fishermen who did that have plaques on the church wall."],
  "talk_confrontation_wrong": ["Your chart of {name} is wrong, {player}, and as the oldest in the boat, I'm saying so."],
  "talk_confrontation_trust": ["Do you trust me to read the weather for you, {player}? Tell me straight, before we sail."],
  "talk_confrontation_decided": ["So {name} is decided, {player}. Let's hope the sea is of the same opinion."],
  "talk_lands_aftermath": ["Grazzi, {player}, that's warmer than a bowl of Marija's soup."],
  "talk_lands_development": ["Mela, the old fisherman is taking advice, and my wife would call that a miracle."],
  "talk_lands_relationship": ["You've got a better eye for {name} than mine, {player}. They'll get the bit of wall next to mine tonight."],
  "talk_lands_confrontation": ["Mela, I hear you, and tomorrow we both sail cleaner."],
  "talk_shrug_aftermath": ["Could be, qalbi, and the stones will tell me by morning."],
  "talk_shrug_development": ["Who knows, qalbi, the sea will decide like it decides everything."],
  "talk_shrug_relationship": ["Maybe so, but {name} doesn't show what's under the water easily."],
  "talk_shrug_confrontation": ["Then we find out, like sailing a new stretch of coast."],
  "talk_stings_aftermath": ["That's a heavy net to pull in one night. I'm going to the wall for a while."],
  "talk_stings_development": ["Not what I wanted to hear, and that's usually how I know it's true."],
  "talk_stings_relationship": ["Ajma, that's not just, to {name} or to me. Let it sink, please."],
  "talk_stings_confrontation": ["That one went in, {player}. I'll be at the wall until it stops stinging."],
  "talk_door_closed": ["Not now, qalbi. My head's out on the water somewhere, and it isn't back yet."],
  "talk_re_aftermath_comfort": ["Grazzi, {player}, that was kind, and I needed kind."],
  "talk_re_aftermath_honest": ["Iva, true, and a friend says it softer than the sea would."],
  "talk_re_aftermath_joke": ["Ha, that's terrible, and I'm laughing anyway, so you win."],
  "talk_re_aftermath_listen": ["You let me run on longer than a priest at a wedding, so grazzi."],
  "talk_re_aftermath_tough": ["Iva, it was a bad day, the sea's had its fun, and tomorrow we put out again."],
  "talk_re_clear_comfort": ["It was a beautiful day, no? Everybody came home."],
  "talk_re_clear_honest": ["Good work, but in there luck held the wall up once. Tomorrow, no luck in the plan."],
  "talk_re_clear_joke": ["For that, the Kinnie's on me, if anybody on this island had ever heard of Kinnie."],
  "talk_re_clear_listen": ["Grazzi for letting me go on. A good catch makes my mouth run like the tide."],
  "talk_re_clear_tough": ["Basta with the clapping. Tomorrow there's another day's work."],
  "talk_re_confrontation_comfort": ["That's decent of you, {player}, and I'm putting it in my pocket."],
  "talk_re_confrontation_honest": ["Straight words, good. In a boat nothing else floats."],
  "talk_re_confrontation_joke": ["You'd find a joke in a sinking boat. Mela, we leave it there."],
  "talk_re_confrontation_listen": ["Every word, you listened to, and that's enough to make us square."],
  "talk_re_confrontation_tough": ["Mela, it's out, and I'll leave it alone now."],
  "talk_re_development_comfort": ["That's kind of you. It goes in the pocket with my rosary."],
  "talk_re_development_honest": ["That's true, qalbi, and somebody needed to say it, so grazzi."],
  "talk_re_development_joke": ["Ha, my brother-in-law says that, and he's wrong about everything except rabbit."],
  "talk_re_development_listen": ["You let me go on, and your eyes never went to the sea once. That means a lot."],
  "talk_re_development_tough": ["Less moaning and more fishing, iva. My father shouted that across the harbour every morning."],
  "talk_re_relationship_comfort": ["Maybe I hit {name} like a wave hits a dinghy. I'll be gentler."],
  "talk_re_relationship_honest": ["That's {name} exactly, and I don't like it one bit."],
  "talk_re_relationship_joke": ["Ha, one week in a small boat with {name} and we'd be too seasick to argue."],
  "talk_re_relationship_listen": ["Grazzi for letting me moan about {name}. The water's calmer now."],
  "talk_re_relationship_tough": ["Mela, I'll go and mend the net with {name} myself. Grazzi for the shove."],
  "arc_cracks": ["I set two plates tonight, {player}, without thinking, one for me and one for her. Then I ate both before anybody noticed."],
  "arc_turn": ["Every boat I paint an eye on, {player}, I'm telling it to find her. I think it's time I went looking with my own eyes."],
  "arc_become": ["She's in Aurelion, {player}, in the Earthborn market, selling salt in paper twists with an eye drawn on every one. Thirty years married, and she found me with a drawing."],
  "arc_failed": ["The wall will have me for a long time now. Don't send anybody, please."],
  "alt_turn": ["Next week I'll find a boat and go home, {player}, you'll see. Don't look at me like that."],
  "alt_become": ["Gozo's just past the storm, I can smell it some mornings. Leave me the wall, and go on without me."],
  "g_roast_after": ["That was a disaster, my hearts, and I love every one of you, and tomorrow we steer better."],
  "g_after_wipe_after": ["Nobody's in the water, and everybody's in the boat. Mela, that's a good catch."],
  "g_toast_after": ["Sahha, to everybody here, and to Marija in Aurelion selling her salt. Say your own people's names too."],
  "g_crew_after": ["This is my crew now. I'd take you all to Gozo for the festa and feed you until you couldn't walk."],
  "g_quiet_line_after": ["Marija says I can keep the crew and her both, as long as I'm home for the fifteenth of August. So I'll ask the Madonna for one good boat and two good harbours."],
  "g_loved_after": ["Grazzi from the heart, qalbi. Sit, there's ftira, and Marija sent salt for it."],
  "g_roast_alt_after": ["That was bad, all of it. My old man would have thrown his cap in the sea."],
  "g_after_wipe_alt_after": ["Up, everybody, and back to work, and no talking about it."],
  "g_toast_alt_after": ["Here's to Gozo, and next week I'm sailing home, you'll see."],
  "g_crew_alt_after": ["You'll do as a crew, maybe. My cousin's boat was worse."],
  "g_quiet_line_alt_after": ["At home the festa's coming, and the lights will go up on the church, and I won't be there to see them."],
  "g_loved_alt_after": ["Iva, iva, grazzi. Has anybody seen where I left my brush? I've got a wall to finish."],
  "lately_lean": ["Talks about Marija the way you talk about somebody you'll see at the weekend."],
  "lately_lean_alt": ["Spends every spare hour on the Breakwater, looking out at the water toward nothing."],
  "lately_set": ["Writes to Aurelion on every skiff, and reads the answers out to anybody who'll listen."],
  "lately_set_alt": ["Talks about Gozo as if he's sailing home next week, every week."],
  "lately_done": ["Laughs at the fire most nights, and has started teaching the crew to build a dry wall."],
  "lately_done_alt": ["Has stopped going into town, and sleeps on the Breakwater with the sea in his ears."],
  "lately_failed": ["Has stopped painting eyes on anything, and sits on the wall with his back to the crew."],
  "t_raise": ["A question for the whole crew while we sit, and nobody gets to pass: {topic}",
              "Mela, one for the fire, and the fisherman goes last: {topic}"],
  "t_react_warm": ["Beautiful, {name}, there's salt in that answer."],
  "t_react_laugh": ["Ha, {name}, Marija would steal that for her mother!"],
  "t_react_tease": ["Ajma, {name}, that's what you'd tell a man selling postcards. Now the real one."],
  "t_react_same": ["Madonna, {name}, you took that out of my own mouth."],
  "t_ask_player": ["Mela, {player}, everybody's waiting on you, and fishermen are patient, but not that patient."],
  "t_guess_player": ["I'd bet my best net {player} answers soft and true and then pretends they never spoke."],
  "topic_miss_most": ["Santa Marija in August, the band in the square, the petards, and my wife in a yellow dress laughing at my dancing."],
  "topic_first_night": ["I slept in the wreck of the Marija on top of this wall, under the deck boards, with the storm going over, and I prayed the whole rosary twice."],
  "topic_worst_shift": ["A gregale in ninety-nine came up out of nowhere, and we lost my cousin's boat on the rocks at Mgarr. Everybody lived, but nobody slept for a week."],
  "topic_last_meal": ["A pastizz with peas, still hot, from the bakery by the harbour, at half past four in the morning, and coffee from a flask."],
  "topic_useless_skill": ["The colour of the water at seven in the morning tells me where the lampuki are. Up here the water's the colour of an old sock, always."],
  "topic_here_better": ["Nobody on this island has ever tried to sell me a timeshare. Gozo has too many people selling timeshares."],
  "topic_kid_trouble": ["At nine I took my father's boat out alone to prove I could, and the coastguard brought me back, and my father didn't speak to me until Easter."],
  "topic_settle_down": ["A little house by the salt pans, Marija on the rocks raking salt, and a boat on the slip with fresh eyes on her bow."]
 },
 "history": [
  {"id": "the_eye_on_the_bow", "stage": 0,
   "open": "Every luzzu on Gozo has an eye painted on each side of the bow, {player}. So she can see the way home in bad weather.",
   "options": [
    {"text": "Does it work?", "reply": "Thirty years and I always came home, so I'm not arguing with an eye.", "trust": 2, "impression": "listens"},
    {"text": "Sounds like a very old superstition.", "reply": "Iva, three thousand years old, from the Phoenicians. Superstitions that last that long earned their place.", "trust": 2, "impression": "jokes"},
    {"text": "You've been painting them on the skiffs here.", "reply": "Every one Doran lets me near. Somebody should make sure the boats here come home too.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_rubble_walls", "stage": 1,
   "open": "On Gozo we build our field walls with no mortar at all, {player}. Every stone has a face and a back, and you find which is which before you set it.",
   "options": [
    {"text": "How do they stay up?", "reply": "Each stone leans on the ones round it. Take one out and the wall complains, but it stays. Like a village.", "trust": 2, "impression": "listens"},
    {"text": "Mortar would be quicker.", "reply": "Quicker, and in thirty years cracked, and in a hundred years gone. My walls are older than the bishop.", "trust": 2, "impression": "jokes"},
    {"text": "You think about home when you build.", "reply": "Every stone, qalbi. It's the only time my hands and my head are in the same place.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_salt_pans", "stage": 2,
   "open": "Marija's family has worked the salt pans at Xwejni for five generations, {player}. Square pools cut into the rock at the edge of the sea, and the sun does the rest.",
   "options": [
    {"text": "Was she there, that morning?", "reply": "On the rocks, raking, right at the edge of the water. I've told nobody that part, because the sea was right there.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about her.", "reply": "Short, loud, and stronger than me. She can carry two baskets of wet salt up the rocks and still shout at me the whole way.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about it.", "reply": "No, I want to, for once. It's strange, it feels like letting a net out.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Here's my secret, {player}, and only you get it. Every eye I paint, I'm telling it to find Marija. She was on the rocks at the edge of the sea when the white came over the water.",
             "options": [
              {"text": "Then we'll look for her together.", "reply": "Two pairs of eyes beat one painted pair, and grazzi for that, qalbi.", "trust": 3},
              {"text": "Wherever she is, you won't look alone.", "reply": "Now I have to go and find a stone to turn, because fishermen don't cry where people can watch.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. On Gozo, the man you build a wall with is family while the wall stands, {player}, and mine stand three hundred years.",
            "options": [
             {"text": "Three hundred years it is.", "reply": "Mela, then you'll have to come to the festa, every August, forever.", "trust": 3},
             {"text": "I'll hold you to that.", "reply": "You won't have to. A waller's word is the stone everything else leans on.", "trust": 3}
            ]},
  "reconciled": {"open": "This fight between us is heavier than any stone I've lifted, {player}. Give me your hand, and it's over?",
                 "options": [
                  {"text": "It's over.", "reply": "Good, then help me with this stone, and we won't talk about it again.", "trust": 3},
                  {"text": "Only if you make pastizzi.", "reply": "Find me flour and peas and I'll make you forty, and that's a promise on my nanna's grave.", "trust": 3}
                 ]}
 }
}
