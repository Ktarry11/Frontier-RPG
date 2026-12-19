# -*- coding: utf-8 -*-
"""Doina Rusu (doina_starcaller): Waves 2 and 3, her group lines and voice sheet. The Caelora route, 18 Dec 2026."""
RID = "doina_starcaller"

VOICE = """# Doina Rusu: voice sheet

From her record (tools/writing/caelora_recruits.py) and her Wave 2 and Wave 3 lines. The Millwater Isles, her eleven
rows of vines on the mill slope. Profile: docs/recruits/doina_rusu.md.

- **Rhythm:** warm and quick, a host who pours before she asks and talks while she works. Wry rather than jokey: she
  finds the funny side of a bad harvest and says it with a straight face. Practical to the bone. Not Gianluca (a
  restaurateur's showman) or Sebastian (a chef's easy charm): Doina is a farmer who happens to make wine, and the
  farming comes first.
- **Words, across her whole life:**
  - The vines: Feteasca Neagra, pruning, frost, the harvest, the press, the cellar, barrels, the moon. About a third.
  - Her family: her mother Elena (a guide at Cricova, sharp and stubborn), her grandfather Ion who planted the vines in
    1961, her father who made the wine and died in 2015.
  - Moldova: the Codru hills, Chisinau and the office job she left, placinte, mamaliga, the village church at Easter.
  - Romanian, lightly: "Doamne" (Lord), "draga" (dear), "noroc" (cheers). ASCII only. Never phonetic dialect.
- **Humour:** dry and generous, usually at her own expense or her mother's, never at somebody who's hurting.
- **To a group:** "everybody", "my dears", never "guys".
- **Never:** lets a guest sit with an empty glass; says out loud that her mother might be dead, until her arc lets her.
- **Instead of talking:** walks the rows, checks a leaf, pours.
- **Arc: let_go** (stops keeping a place at the table for her mother, and pours one for her instead). **Alt: burnout**
  (works the rows and the sick at the mills until there's nothing of her left for herself).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "The Tilting Fields",
  "dials": {"warmth": 1.5, "nerve": 1.1, "pride": 1.2, "restless": 0.8},
  "likes": ["full_party", "quest"],
  "dislikes": ["grinding", "undead"],
  "stages": {
   "stranger": "I'm Doina, from the vines on the mill slope. If you're hurt, come up and I'll fix it, and you can pay me by carrying water.",
   "acquaintance": "Moldova, in the Codru hills, between the Prut and the Dniester. My family made wine on the same slope for sixty years, and I'll tell you every vintage if you sit still long enough.",
   "companion": "My mother worked mornings as a guide in the galleries at Cricova, a hundred kilometres of wine tunnels under the hill. I dropped her at the gate that morning, early, and she told me to wear a hat in the rows. I said yes, and I didn't wear one.",
   "friend": "I keep a glass on the table for my mother every night, and every morning I pour it back into the bottle so it doesn't go to waste. She'd hate the waste more than the sentiment. I've never told anybody that, because it sounds mad when you say it out loud.",
   "sworn": "My grandfather said a vine only gives good fruit once it's been through a hard winter. I've had mine, and you were there for most of it. Noroc, my dear, to whatever we grow next."
  },
  "moments": [
   {
    "id": "the_cork",
    "stage": "friend",
    "when": "talk",
    "prompt": "She's rolling a cork between her fingers by the fire, the end of it stained nearly black.",
    "options": [
     {"text": "What was in that bottle?", "trust": 12,
      "reply": "The last of the 1987, my father's best year. My mother opened it the night I came home for his funeral and told her I was staying. We drank the whole thing and argued about whether it was any good. It was very good."},
     {"text": "You carry a cork around?", "trust": 0,
      "reply": "I carry a cork around, yes. Some people carry worse things, and they're heavier."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe she's on her knees beside whoever's worst off, moonlight already at her hands, talking to them the whole time.",
    "line": "Stay with me, my dear, stay with me. Everybody else, sit up slowly and tell me where it hurts.",
    "options": [
     {"text": "Look after yourself too.", "trust": 8, "mood": 4,
      "reply": "I will, when everyone else is done. My mother said the same thing, and she never did either."},
     {"text": "What went wrong?", "trust": 4, "mood": 2,
      "reply": "We'll talk about that when everybody can stand. First the bodies, then the arguments."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "We've been round this same patch so many times I could prune it with my eyes shut. Let's find something new.",
   "leaving_good": "That was a good run, all of you, and I'm proud of every one. The vines need me for a while, so come up to the mills and I'll pour you something.",
   "leaving_bored": "I can't keep doing the same row over and over, my dear. Come and find me at the mills when there's real work.",
   "after_wipe": "Everybody sit up slowly and let me look at you before anybody tries to be brave.",
   "wipe_warning": "Twice now we've gone down. My mother would say only a fool tastes the same bad wine three times.",
   "wipe_leave": "No, I'm going back to my vines. I won't watch the people I'm with go down three times in a row.",
   "zone_warning": "This country's too big for us yet, I can feel it in my hands. We should go back down while we can.",
   "zone_leave": "I'm going back to the mills, and you'd be wise to come with me. We'll try it again when we're grown.",
   "gear_refuse": "Thank you, but this plate fits me now, and I've stopped noticing the weight.",
   "gear_taken": "Take it, then. I'll manage, I've managed with less.",
   "gear_short": "This plate's thin as a cheap barrel. Get me something heavier and I'll stand where it's needed.",
   "gear_upgrade": "Oh, that's lovely work. Whoever made this was proud of it, and they should be.",
   "back": "There you are! I kept a glass back, and you're drinking it before you say anything.",
   "send_word": "Doina has sent word from the Millwater Isles. The vines are tied up for the season, and she's ready to go.",
   "walkout_talk": "I walked out on you, and that was wrong of me. Sit down, have a glass, and let me explain myself properly.",
   "neglect": "I've waited so long the millers started bringing me their arguments to settle. I'm very good at it, which is a problem.",
   "asked_to_stay": "One more, then, and after that the vines want me back.",
   "on_break": "Doina is tending her vines on the Millwater Isles. She'll be ready to go again in a few days.",
   "mail_yes": "Your letter came with the grain carts! I'll be in {town} in a few days, and I'm bringing a bottle.",
   "mail_later": "Not this week, my dear, the frost is coming and I'm sitting up with the vines. Ask me again soon.",
   "mail_see_me": "That's a thing to say across a table, not on paper. Come to the mills and we'll talk over a glass.",
   "quest_abandoned": "We just leave it? Somebody asked us for help, and they're still standing there waiting."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "First thing, somebody find me what passes for wine in this town, so I know what I'm up against.", "kind": "open"},
   {"text": "And bread, please, real bread. I can't heal anybody on an empty stomach.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "That's done, and everybody's walking out on their own feet. That deserves a glass.", "kind": "open"}],
  "boss_down": [{"text": "Down it goes, like a bad barrel down the cellar steps! Noroc, everybody!", "kind": "reply"}],
  "close_call": [{"text": "Hold on, my dear, hold on! The light's coming!", "kind": "open"}],
  "zone_arrive": [{"text": "Look at that slope. Whoever farms here has very strong knees.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "talker", "humour": "dry", "manner": "gentle", "pace": "steady",
  "is": ["host", "healer", "worker", "sentimental"],
  "likes": ["host", "funny", "honest", "worker"],
  "dislikes": ["posh", "cynic", "macabre"],
  "tags": ["growing", "kitchen", "hosts"],
  "warm_to": ["sebastian_bloodmage", "ines_druid", "lucia_suncleric", "alvaro_venomancer"],
  "wary_of": ["zofia_cultist", "sophia_mage"],
  "spar": ["ileana_necromancer", "gianluca_guardian"]
 },
 "lines": {
  "meet": "Doina Rusu, from Moldova. For eleven years I made wine on my grandfather's slope, and now I make it on a cloud, which is harder.",
  "meet_neighbour": "Last week you came past the mills and didn't stop for a glass. I noticed, and I was hurt.",
  "ask_home": "Where was home, and what grew there? That's how I learn a place.",
  "ask_work": "And for work, back then? Those are hands that have carried something.",
  "answer_home": "The Codru hills in Moldova, an hour from Chisinau. Forests, vines on every slope, and every grandmother makes her own wine and thinks it's the best.",
  "answer_work": "Wine, my family's, on vines my grandfather planted. Before that four years in an office in Chisinau, which I'd rather not talk about.",
  "chat_food": "My mother's placinte with cheese and dill, hot from the pan, eaten standing up in the kitchen because you can't wait.",
  "chat_sleep": "In the harvest I don't sleep at all, and the rest of the year I go out like a candle. Up here the moon wakes me, and I go out and talk to it.",
  "chat_missing": "Easter night in the village, everybody at the church with candles and baskets of bread and eggs, and my mother holding my arm on the walk home.",
  "chat_here": "Pruning in the rows, very early, frost on the wires. Then a white light, and I was standing in my own vines on a cloud, and the hill was gone, and my mother was under it.",
  "tease_quiet": "Six words all day, {name}. In my village we'd have sent for the priest.",
  "tease_talker": "Doamne, {name}, you could talk the cork out of a bottle without touching it.",
  "tease_careful": "Five checks on one barrel, {name}. Good, but meanwhile the wine's getting old.",
  "tease_bold": "Into every fight like it owes you money, {name}. My mother marched into the tax office the same way.",
  "tease_any": "As a winemaker, {name}, you'd drink the harvest before it saw a bottle.",
  "tease_back": "Ha, that one got me, {name}, and I'll be laughing about it while I prune.",
  "take_it_kindly": "My mother said that sort of thing, {name}, and half the time she was right.",
  "bristle": "Keep my mother off your tongue, {name}. You don't know the first thing about her.",
  "needle_quiet": "Say something, my dear, anything. We don't bite, most of us.",
  "needle_talker": "Somebody else's turn for a minute, my dear, please. My ears are tired.",
  "needle_careful": "The light's going while you weigh it. Decide, or let me decide.",
  "needle_bold": "Running in alone is how I end up kneeling in the mud over you. Wait for us.",
  "needle_any": "Stop that, please, my dear. It's getting under my skin.",
  "bite_back": "Every fight I'm the one keeping all of you on your feet. Don't tell me I don't carry my share.",
  "hurt": "That one hurt, I won't pretend. The rows will have me for a while.",
  "laugh_off": "My first vintage got a worse review from my mother, and I still made a second.",
  "apologise": "Doamne, that was a cruel thing to say, and I'm sorry. Tired isn't an excuse.",
  "double_down": "Every word, my dear, and twice over if you like. I'm the one who kneels in the mud when it goes wrong.",
  "confide": "{name}, my mother might be dead, and I can't make myself find out. I keep a glass on the table for her, and every morning I pour it back.",
  "listen": "Come, {name}, there's a glass here and an ear. I'll pour and be quiet, which is hard for me.",
  "look_out": "Behind you, {name}, get down!",
  "accept": "Bless you, {name}, I'll take it gladly.",
  "deflect": "My pruning knife bites deeper than this, {name}. Go and fuss over the wounded.",
  "check_in": "Since that fight you've been quiet, {name}. Is it the quiet kind, or the other kind?",
  "blame": "I spent that whole fight catching people who'd gone in with nobody behind them.",
  "thank": "When I couldn't get myself out of that, you did it for me. There's a case of the good wine coming your way.",
  "brush_off": "Anybody would have done it. You don't leave someone on the ground.",
  "worry": "Breathe, {name}, slowly, with me. The light's coming.",
  "handed_down": "Your pack had this before mine did. Here, my dear, take it back.",
  "hand_fine": "Keep it, my dear. Something better always comes along.",
  "hand_sulk": "So I go without again. That's fine, I'm used to it.",
  "turn_friendly": "Come up to the mills some evening, {name}, and I'll open something good.",
  "turn_friends": "In my village, {name}, once you've drunk from a family's own barrel you're family, and you've drunk from mine more than anyone.",
  "turn_grating": "We don't see eye to eye. My light still finds you when you fall.",
  "turn_rivals": "If you go down, the moonlight still comes for you, because that's who I am. I won't be pleased about it.",
  "make_up": "Life's too short for a cold table, {name}. Come and have a glass, and we'll call it done.",
  "defend": "Enough at {name}, please. They've done more for this party than you have, and I'd know.",
  "friend_left": "The table's wrong without {name}, and my hand keeps pouring one glass too many.",
  "friend_back": "{name}, at last! I kept your glass, and I knew you'd come back for it.",
  "common_growing": "Soil, roots, a season to wait for, you've known all that. What did you grow, back home?",
  "common_kitchen": "You hold a knife like a cook, my dear, I noticed. Which dish would you fight somebody over?",
  "common_hosts": "Guests were your trade once, weren't they? You checked everyone's plate before your own. Where was it?"
 }
}

GROUP = {
 "voice": "doina_starcaller.voice.md",
 "arc": {"shape": "let_go", "alt": "burnout"},
 "lines": {
  "g_roast": ["Doamne, that was worse than the year my uncle made wine from plums. Half the village spent a week in the outhouse.",
              "We looked like tourists at a tasting, my dears, all of us spitting into the wrong bucket."],
  "g_fire_back": ["You want to start on me? I was raised by a Moldovan mother, my dear, and next to her you're a beginner.",
                  "Go on, keep talking. I'm writing it all down for the next time you need the moonlight."],
  "g_pile_on": ["Oh, go on, finish it, I want the last part.",
                "Every word of that is true, and my manners were stopping me."],
  "g_peacemake": ["Both of you, enough, please. Nobody quarrels at my table, and tonight the whole island is my table."],
  "g_take_side": ["{name} is right on this, and I'd say it even if they'd poured my wine on the ground."],
  "g_left_out": ["Carry on, my dears, I'll stand here with the bottle like a waiter."],
  "g_include": ["{name}, there's a place on the bench beside me, and a glass with your name on it."],
  "g_bad_plan": ["That plan ends with me on my knees in the mud over somebody. Think again, please."],
  "g_plan_yes": ["Now that has some sense in it. Let's go while the moon's still up."],
  "g_plan_no": ["No, my dear, we take the slow road round. The quick one is quick because the dead don't walk it back."],
  "g_hype": ["Look at us, every one standing! That's a harvest worth singing about!"],
  "g_toast": ["Noroc, everybody, to good company and everyone coming home. A family doesn't need more."],
  "g_cheers": ["To whoever carries the water, which today was every one of you."],
  "g_quiet_line": ["In the harvest at home, when the light goes, the whole hill smells of crushed grapes and woodsmoke, and you can hear the presses working in every yard down the valley."],
  "g_after_wipe": ["Sit up gently, everybody, and let me see you before anyone decides to be a hero."],
  "g_crew": ["This is a good lot. Every one of you could work my harvest, and my grandfather wouldn't let the priest touch the grapes."],
  "g_exasperated": ["Doamne, not this again. I'm going to talk to the vines, they at least nod."],
  "g_love_sharp": ["{name} spots trouble before anybody else lifts their head. My mother had eyes like that in the cellar."],
  "g_love_kind": ["{name} feeds everyone first and eats the crust. My mother would sign the adoption papers on sight."],
  "g_love_funny": ["{name} has me laughing till the wine goes everywhere. I forgive you every single time."],
  "g_love_brave": ["{name} walks straight into whatever's coming, and I sleep better knowing it."],
  "g_love_steady": ["{name} never wobbles. You could age a good red in the cellar beside somebody like that."],
  "g_love_clever": ["{name} sees three moves ahead. I mostly see frost, so thank God for you."],
  "g_love_honest": ["{name} says it plainly when I've got it wrong. My mother did that every day, and I miss it terribly."],
  "g_love_quiet": ["{name} never has to talk, which suits me, since my mouth runs enough for a whole wedding."],
  "g_love_fierce": ["{name} in a fight is a grandmother guarding the last jar of jam. Nobody with sense goes near."],
  "g_love_warm": ["{name} turns a cold camp into a kitchen at Easter. Never stop, my dear."],
  "g_loved": ["Stop, please, or there'll be tears in the wine and a good bottle spoiled.",
              "That's sweet of you. Come and take another glass before somebody else gets it."],
  "g_hate_sharp": ["{name} dresses cruelty up as wit. My village had a ruder name for it."],
  "g_hate_kind": ["{name} is so nice they'd lend the fox a basket for the eggs."],
  "g_hate_funny": ["{name} makes jokes over somebody bleeding. Save them for after the bandages."],
  "g_hate_brave": ["{name} charges in blind, and then I'm the one on my knees in the mud, again."],
  "g_hate_steady": ["{name} dawdles with somebody bleeding at their feet. That's a mule, not a saint."],
  "g_hate_clever": ["{name} always has the cleverer answer. The frost never once listened to a clever answer."],
  "g_hate_honest": ["{name} pours out every bitter thought the moment it's in their head. Some wine should rest first."],
  "g_hate_quiet": ["{name} hides it when they're hurt, and then I find out on my knees with the light in my hands."],
  "g_hate_fierce": ["{name} fights furious and sloppy, and I'm the one stitching up what it costs."],
  "g_hate_warm": ["{name} fusses over everyone's supper, and feeding people is my job, my dear."],
  "g_respect": ["We fit like a cork in the wrong bottle, {name}, you and me. Still, you carry your share, and I'll say it."],
  "g_call_out": ["{name}, you went in with nobody ready behind you. I nearly lost somebody for it."],
  "g_stung": ["Doamne, {name}, that one found the bone."],
  "g_concede": ["{name} called it and I didn't, and I'm saying so where everybody can hear."],
  "g_nod": ["Beautiful work, {name}. Neat as a new label."],
  "g_callback_save": ["{name} dragged me out of that mess on the slope. There's a case of the good wine with your name on it."],
  "g_callback_clutch": ["The day {name} held the line by themselves, my grandfather owed them his best barrel."],
  "g_callback_callout": ["{name} set me straight before the whole party, once. Right, too, and I sulked for days."],
  "g_former_rivals": ["{name} and me fought like two cats over a cellar once. Now they'd be my first choice at harvest."],
  "g_changed": ["This lot has me saying my mother's name every night. Six months ago it stuck in my throat."],
  "g_unguarded": ["My mother used to taste the new wine with her eyes closed and say nothing for a whole minute. Then she'd tell me exactly what I'd done wrong, and she was always right, and I hated it.",
                  "At Easter my grandfather gave every child a red egg and told them to crack it against his, and his never broke. When he died we found out he'd been using a wooden one for forty years."],
  "g_clipped": ["Oh, never mind me, it's nothing at all. Who wants more?"],
  "g_noticed_open": ["Doina has been saying her mother's name in the evenings, and nobody's made a thing of it, so she carries on."],
  "arg_ask": ["Two roads, {player}, and I like neither. Choose for us, please, and soon.",
              "One of us has to pick, {player}, or the night will pick for us."],
  "arg_backed_me": ["Thank you, {player}. I had a feeling you'd taste it the way I did."],
  "arg_backed_them": ["Your way, then, {player}. I'll be right at your back with the moonlight."],
  "arg_stayed_out": ["You kept your glass out of that one, {player}. Wise, maybe, but I saw."],
  "arg_always_their_side": ["Whenever it comes to a choice, {player}, {name} wins it. I've started counting on my fingers."],
  "arg_wallflower": ["Everybody standing there like guests who've lost their coats. Fine, I'll pick, and no complaints at dinner."],
  "arg_reject": ["Not that, {player}, never that. I won't take people anywhere I can't bring them home from."],
  "arg_grumble": ["Your way, then, and we'll see. If I was right I'll mention it once, very sweetly."],
  "arg_settled": ["Good, then it's decided. Let's stop talking and walk."],
  "seen_listens": ["{player} lets every voice finish before choosing. My father made wine like that, slowly, and it was good."],
  "seen_truth": ["{player} gives the bitter news first and plain. My mother poured glasses for people like that."],
  "seen_jokes": ["{player} can pull a laugh out of a bad night. My mother could do that at a wake."],
  "seen_stays_out": ["{player} stays well back from a quarrel. Sometimes the host has to step between the guests."],
  "seen_biased": ["There are favourites in this party, {player}, and nobody here is blind to which."],
  "seen_harsh": ["{player} can be very hard on a person. Some nights a cellar needs that, and some nights it just cracks the barrel."],
  "seed_right": ["The choice you made on that slope was a good one, {player}. It's sat with me since, warm."],
  "seed_remember": ["Something you said on the road keeps coming back to me, {player}, like a taste I can't name yet."],
  "seed_wrong": ["That was a bad choice, {player}. Luck carried us, and I hate leaning on luck."],
  "talk_aftermath_near_death": ["Too close, {player}, far too close for my nerves. Sit, and let me see you properly."],
  "talk_aftermath_wipe": ["We lost that one. Sit, and we'll pick it over slowly, like a vintage that turned."],
  "talk_aftermath_blame_self": ["That one's on me, {player}. My light came too late, and someone bled for it."],
  "talk_aftermath_first_clear": ["We did it, all of us, and nobody's badly hurt! Tonight the good bottle comes out."],
  "talk_development": ["Could I steal you for a little, {player}? Something's been pressing on me like a stone in a shoe."],
  "talk_relationship_hard_on": ["You keep coming down on {name}, {player}, harder than they deserve, if you ask me."],
  "talk_relationship_likes_me": ["{name} keeps coming back to my end of the fire, {player}. It's either me or the wine, and I pray it's me."],
  "talk_relationship_respect_hate": ["{name} makes my blood boil, {player}, yet I'd kneel in the mud for them in a heartbeat. What is that?"],
  "talk_relationship_acting_off": ["{name} has been off their food all week, {player}. In my family that means the doctor."],
  "talk_confrontation_favour": ["All the good work lands on {name}, {player}. Every guest at the table has noticed who gets the best glass."],
  "talk_confrontation_dislike": ["You can't abide {name}, {player}, and you think nobody sees. The whole table sees it."],
  "talk_confrontation_risks": ["You gamble too much, {player}, and I'm the one who pays, on my knees, every time."],
  "talk_confrontation_wrong": ["About {name} you're mistaken, {player}. Somebody had to pour that out for you."],
  "talk_confrontation_trust": ["Do you trust me, {player}, with your life? Say it plainly, before we go back in."],
  "talk_confrontation_decided": ["So your mind's made on {name}, {player}. Doamne, I pray you're right about them."],
  "talk_lands_aftermath": ["Thank you, {player}. That goes down better than anything I've poured this week."],
  "talk_lands_development": ["That's wise, and I'll take it. My mother would fall off her chair."],
  "talk_lands_relationship": ["Your eyes are better than mine where {name} is concerned. Tonight they get a glass from me and a proper talk."],
  "talk_lands_confrontation": ["All right, I hear you. From here we both try harder."],
  "talk_shrug_aftermath": ["Perhaps, my dear. I'll think it through between the rows."],
  "talk_shrug_development": ["Perhaps yes, perhaps no. Only the harvest knows."],
  "talk_shrug_relationship": ["Perhaps, perhaps not. {name} keeps their cellar door shut some days."],
  "talk_shrug_confrontation": ["Then we'll wait and see, like for the first frost."],
  "talk_stings_aftermath": ["That's hard to drink down tonight. The rows will have me for an hour."],
  "talk_stings_development": ["Not what I wanted to hear, and maybe what I needed, which is worse."],
  "talk_stings_relationship": ["That's not kind to {name}, or to me. Let it rest, please."],
  "talk_stings_confrontation": ["That hurt, {player}. The vines are going to hear all about it."],
  "talk_door_closed": ["Not tonight, my dear. I'm sitting with something, and it wants quiet."],
  "talk_re_aftermath_comfort": ["Thank you, {player}, truly. That was exactly the warmth I was missing."],
  "talk_re_aftermath_honest": ["You're right, and I hate it. I'd still rather hear it from you than learn it on my knees."],
  "talk_re_aftermath_joke": ["Ha, you're dreadful, you know that? But I'm laughing, so you've won."],
  "talk_re_aftermath_listen": ["You let me go on, and I went on and on. Thank you for staying."],
  "talk_re_aftermath_tough": ["Yes, it was bad, it's behind us, and we try again tomorrow. That's fair, my dear."],
  "talk_re_clear_comfort": ["It was lovely, wasn't it? Not one of us left behind."],
  "talk_re_clear_honest": ["We did well, but once in there it was luck. Next time we plan as if there's none."],
  "talk_re_clear_joke": ["For that you get the first pour of the good bottle, and nobody else gets a vote."],
  "talk_re_clear_listen": ["Thank you for letting me chatter. A good day goes straight to my tongue."],
  "talk_re_clear_tough": ["Fine, no more patting ourselves on the back. There's tomorrow to get through."],
  "talk_re_confrontation_comfort": ["How kind, and I'll take it gladly."],
  "talk_re_confrontation_honest": ["Plain words, good. That's the only wine worth pouring."],
  "talk_re_confrontation_joke": ["Even a frost would get a smile out of you. Very well, we leave it there."],
  "talk_re_confrontation_listen": ["You heard me all the way out, and that's enough for me. We're even now."],
  "talk_re_confrontation_tough": ["All right, that's your piece said, and I'll stop pressing."],
  "talk_re_development_comfort": ["That's sweet of you. I'll keep it with the cork."],
  "talk_re_development_honest": ["That's true, and I needed it said plainly. Thank you, my dear."],
  "talk_re_development_joke": ["Ha, you might be right. My uncle with the plums used to say that, and he was never once right."],
  "talk_re_development_listen": ["You let me go on without one yawn. I won't forget it."],
  "talk_re_development_tough": ["Stop moping and work, yes. That's my mother's sentence, in my mother's voice."],
  "talk_re_relationship_comfort": ["Perhaps I came down on {name} like a late frost, and they wanted spring. I'll be gentler."],
  "talk_re_relationship_honest": ["That's the plain truth of {name}, and I don't enjoy it."],
  "talk_re_relationship_joke": ["Ha, give {name} a week of harvest with me and we'd be too tired to fight."],
  "talk_re_relationship_listen": ["Thank you for hearing out my grumbling over {name}. My shoulders feel lighter."],
  "talk_re_relationship_tough": ["Very well, {name} and I will mend it ourselves. You did well to push me."],
  "arc_cracks": ["I poured a glass for my mother again tonight, {player}, and this morning I poured it back into the bottle. Then I made a joke of it, so my face wouldn't give me away."],
  "arc_turn": ["I keep a place for her at the table, {player}, as if she's late. She was a hundred metres under the hill. I think I need to start saying what I don't know."],
  "arc_become": ["My mother's name was Elena, and she was the best guide Cricova ever had, and she was wrong about the 2018. Tonight I poured a glass for her and drank it myself, and it was good."],
  "arc_failed": ["I'll be out in the rows a while. Eat without me tonight."],
  "alt_turn": ["Just one more patient, {player}, and then the vines, and then I'll sleep. Don't look at me like that, I'm fine."],
  "alt_become": ["I'm fine, my dear, I'm always fine. Pass me the next one and stop asking."],
  "g_roast_after": ["That was a shambles, my dears, and I adore every one of you, and next time we do it properly."],
  "g_after_wipe_after": ["Sit up gently, everybody. Every one of us is here, and that's all I need tonight."],
  "g_toast_after": ["Noroc, to everybody here, and to the ones who aren't. Say their names if you want to."],
  "g_crew_after": ["You're my family now, every one of you. I'd take you all home to the Codru and feed you for a month."],
  "g_quiet_line_after": ["At home the harvest smelled of grapes and woodsmoke, and up here it smells of grapes and cloud. It's different, and it's mine, and I've stopped minding."],
  "g_loved_after": ["Thank you, my dear. Come and have a glass, there's always plenty in my house."],
  "g_roast_alt_after": ["That was bad, all of it, and I've nothing funny left to say about it."],
  "g_after_wipe_alt_after": ["Up, everybody, I'll see to you all, and then the next fight, I suppose."],
  "g_toast_alt_after": ["To the next one, and the one after. There's always another."],
  "g_crew_alt_after": ["You're a good party, I suppose. I've healed worse."],
  "g_quiet_line_alt_after": ["The harvest at home smelled of something, I remember. I haven't had time to think about it."],
  "g_loved_alt_after": ["Thank you, my dear. Is anybody else hurt? Somebody's always hurt."],
  "lately_lean": ["Has started talking about her mother in the past tense, and not taking it back after."],
  "lately_lean_alt": ["Has been sleeping in her plate between patients, and saying she isn't tired."],
  "lately_set": ["Pours one glass for her mother at supper now, and drinks it herself."],
  "lately_set_alt": ["Is up before everyone and still working after they're asleep, every night."],
  "lately_done": ["Speaks of Elena like a good vintage, gone and remembered."],
  "lately_done_alt": ["Says she's fine every time anyone asks, and her hands shake when she pours."],
  "lately_failed": ["Has stopped tending the vines, and sits in the rows at night without a light."],
  "t_raise": ["A question while the bottle breathes, and nobody hides: {topic}",
              "One for the fire, my dears, and the hostess goes last: {topic}"],
  "t_react_warm": ["Oh, {name}, that one gets a full glass and a kiss on both cheeks."],
  "t_react_laugh": ["Ha, {name}, that's dreadful, and I'm telling it at every wedding from now on!"],
  "t_react_tease": ["That's what you say to a tourist, {name}. Let's hear the honest one, please."],
  "t_react_same": ["Doamne, {name}, mine too, as if you'd read my mind!"],
  "t_ask_player": ["Now you, {player}, and don't be shy, I'm the nosiest woman in two countries."],
  "t_guess_player": ["I'd wager a bottle {player} says very little and then sits back like a cat at a cellar door."],
  "topic_miss_most": ["Easter night walking home from the church with my mother on my arm and a basket of bread, and the whole village singing badly."],
  "topic_first_night": ["Sitting in my own vines on a cloud with a pruning knife in my hand, waiting for somebody to tell me I was dreaming. Nobody came to say it."],
  "topic_worst_shift": ["The frost of 2020, a hard one in late April. We lit fires between the rows all night and lost most of the harvest anyway, and my mother didn't speak for two days."],
  "topic_last_meal": ["Coffee and a heel of bread in the car outside the Cricova gate at six in the morning, with my mother telling me to wear a hat."],
  "topic_useless_skill": ["I can tell you the year of a Moldovan red by smelling it, give or take two. Up here there's only one year, and it's mine."],
  "topic_here_better": ["Up here nobody had tasted wine before mine, so they think it's the best in the world. My mother would laugh until she cried."],
  "topic_kid_trouble": ["I drank from my grandfather's barrel when I was eight and fell asleep in the cellar. They searched the whole village for three hours, and he laughed about it for the rest of his life."],
  "topic_settle_down": ["A slope that faces south, a cellar under the house, and my mother at the table telling me I've done it wrong. That's all of it."]
 },
 "history": [
  {"id": "cricova", "stage": 0,
   "open": "Under the hill at Cricova there are a hundred kilometres of wine tunnels, {player}, with streets, and the streets have names. My mother could walk you through them in the dark.",
   "options": [
    {"text": "Streets named after what?", "reply": "After wines, my dear, what else? Cabernet Street, Feteasca Street. Tourists got lost every week, and my mother found them all.", "trust": 2, "impression": "listens"},
    {"text": "Sounds like a good place to hide a body.", "reply": "Ha, my mother said the same about her first husband. She was joking, I think, most of the time.", "trust": 2, "impression": "jokes"},
    {"text": "You think she came through down there.", "reply": "If anything came through whole, it was there. I say it to myself at breakfast, and on good days I believe it.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_office", "stage": 1,
   "open": "I worked in an office in Chisinau for four years, {player}, doing spreadsheets for a mobile phone company. I was very good at it, and I hated every minute.",
   "options": [
    {"text": "Why did you leave?", "reply": "My father died, and I came home for the funeral, and I walked out into the rows the next morning and never went back. I didn't even collect my mug.", "trust": 2, "impression": "listens"},
    {"text": "Spreadsheets are underrated.", "reply": "So is a dentist's drill, my dear, but I don't want one in my mouth every day.", "trust": 2, "impression": "jokes"},
    {"text": "Do you ever regret it?", "reply": "Not once, not for a single day, even in the frost years, and even now.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_gate", "stage": 2,
   "open": "I dropped her at the Cricova gate at six, {player}. She got out of the car and turned round and told me to wear a hat in the rows. I said yes, Mama, and I didn't.",
   "options": [
    {"text": "Do you think she's alive?", "reply": "I keep a glass for her at the table every night. That's the true answer, and nobody's heard it before you.", "trust": 2, "impression": "truth"},
    {"text": "What was she like?", "reply": "Small, sharp, never sat down in her life. She could quote you every vintage since 1961 and every mistake I'd made in each one.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to say more.", "reply": "I want to, though. That's new for me, and it's your doing.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "I'll tell you the thing I don't tell anyone, {player}. Every night I pour a glass for my mother, and every morning I pour it back. I don't know if she's alive, and I'm frightened to find out.",
             "options": [
              {"text": "Then let's find out together.", "reply": "Together, yes, I could do it like that. Thank you, my dear.", "trust": 3},
              {"text": "Whatever we find, you won't be alone with it.", "reply": "Excuse me, a vine needs checking, and you don't need to see my face.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. My grandfather said a vine only gives good fruit after a hard winter, {player}. Whatever comes for you from now on, I'll be standing behind you with the light.",
            "options": [
             {"text": "And I'll be standing in front of you.", "reply": "Then neither of us is alone out there. Noroc, my dear.", "trust": 3},
             {"text": "Promise me that.", "reply": "You won't need to. A Moldovan woman never forgets a promise or an insult.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel of ours has gone on long enough, {player}. Have a glass with me, and we'll call it finished?",
                 "options": [
                  {"text": "Finished.", "reply": "Then sit, and drink, and tell me everything I missed.", "trust": 3},
                  {"text": "Only if it's the good bottle.", "reply": "It's always the good bottle for you, my dear. That's the problem.", "trust": 3}
                 ]}
 }
}
