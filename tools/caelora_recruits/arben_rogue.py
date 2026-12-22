# -*- coding: utf-8 -*-
"""Arben Kola (arben_rogue): Waves 2 and 3, his group lines and voice sheet. The Caelora route, 18 Dec 2026."""
RID = "arben_rogue"

VOICE = """# Arben Kola: voice sheet

From his record (tools/writing/caelora_recruits.py) and his Wave 2 and Wave 3 lines. The Veyrward March, in the Trenches
beside Sergeant Bram Okonkwo, slipping through the Veyr lines at night. Profile: docs/recruits/arben_kola.md.

- **Rhythm:** easy, low and hospitable, a cafe owner who has all afternoon. Stories that start sideways and arrive
  somewhere true. Pours before he asks. Quiet in a fight, and then he's behind you. Not Gianluca (a Bologna barman,
  never stops talking) or Vuk (a Novi Sad kafana man, blunt and sweary): Arben is slow coffee on a lake shore, and a man
  who learned as a boy how to go where people can't see him.
- **Words, across his whole life:**
  - The bunkers: his grandfather's concrete mushrooms on the hill above Lake Shkodra, a hundred and seventy thousand of
    them across the country, built for a war that never came. He played in them as a boy and ran a cafe in one, the
    Bunker, espresso and raki and a view of the lake. About a third.
  - His brother Dritan, four years older, who captained the ferry through the gorge on Lake Koman, where the fog sits on
    the water till ten every morning.
  - Shkodra: Rozafa castle on its rock, bicycles everywhere, the lake, fergese and burek, the old men playing dominoes
    outside his door, his mother's fig tree.
  - Albanian, lightly: "Miredita" (good day), "faleminderit" (thank you), "gezuar" (cheers), "vella" (brother) for men
    he trusts, "besa" (a sworn word, which is sacred). He shakes his head for yes and nods for no, like a proper
    Albanian. ASCII only. Never phonetic dialect.
- **Humour:** sly and slow, about coffee, bunkers and his own laziness.
- **To a group:** "my table", "everyone at the table", never "guys".
- **Never:** breaks his besa; drinks a coffee in less than an hour if he can help it; lets anyone see him coming.
- **Instead of talking:** pours two coffees and pushes one across.
- **Arc: let go** (keeps his brother's besa, and lets him rest). **Alt: fray** (goes over the wall into the Fallen
  Bastion every night, alone, looking for a man who isn't there).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "The Veyrward March",
  "dials": {"warmth": 1.3, "nerve": 1.3, "pride": 1.1, "restless": 0.7},
  "likes": ["town", "dungeon"],
  "dislikes": ["quest_abandoned", "new_ground"],
  "stages": {
   "stranger": "Miredita, and you didn't hear me come up behind you, did you? Sit down, there's coffee, and I'm Arben.",
   "acquaintance": "Shkodra, in Albania, on a lake as big as a sea. My grandfather's hill was covered in concrete bunkers, and I made a cafe out of one of them.",
   "companion": "That morning I was opening the shutters on the Bunker, with the lake still grey and the machine warming up. My brother Dritan was taking the first ferry through the gorge at Koman, in the fog. Then white, and I came through on the road into the Supply Yards with a coffee cup in my hand.",
   "friend": "Dritan was in the fog on Lake Koman that morning, with his ferry full of tourists and a pot of coffee on the stove in the wheelhouse. I've asked every Earthborn face on this March about a ferry captain. Nobody looks me in the eye when I ask, and I don't know why.",
   "sworn": "In my country there's a word that's older than the law, besa, a promise you keep with your life. You have mine now, vella, and I've never once broken it."
  },
  "moments": [
   {
    "id": "the_cup",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's turning a small chipped espresso cup over in his fingers, white with a faded blue rim, the kind cafes buy by the hundred.",
    "options": [
     {"text": "Is that from your cafe?", "trust": 12,
      "reply": "The first cup I served at the Bunker, to Dritan, eleven years ago. He told me the coffee was terrible and drank three. I came through holding it, so I've decided it's his."},
     {"text": "It's only a cup.", "trust": 0,
      "reply": "Everything's only something, until it's the last one you have."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's crouched in the shadow of a rock, perfectly still, watching the way you came before he moves at all.",
    "line": "Nobody stand up yet. Lie still, and let whatever's out there forget we're here.",
    "options": [
     {"text": "Is it safe?", "trust": 8, "mood": 4,
      "reply": "Safer, now it's stopped looking. My grandfather taught me this in the bunkers, the best place to hide is where you already are."},
     {"text": "We should move.", "trust": 2, "mood": 2,
      "reply": "We move when nobody's watching, not before. Patience is the cheapest armour there is."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "Same road, same walls, same faces. Even I get restless, and I once sat over one coffee for four hours.",
   "leaving_good": "Good work, my table, and nobody saw us coming. I'm going back to the Trenches for a few days.",
   "leaving_bored": "Walking circles isn't patience, it's only walking. Find me in the Trenches when there's somewhere to go.",
   "after_wipe": "Nobody stand up. Lie still, wait, and then we talk.",
   "wipe_warning": "We've been seen twice now. When the border guards saw you twice, you went home and tried another night.",
   "wipe_leave": "No, I'm going back to the Trenches. Three times caught on the same road isn't bad luck, it's a bad road.",
   "zone_warning": "Too many eyes on this ground for us yet. Back off quietly, while nobody's looking.",
   "zone_leave": "I'm slipping back to the Trenches, and you should come, before they notice us.",
   "gear_refuse": "Faleminderit, but no. This cloak and I understand each other, and it doesn't rustle.",
   "gear_taken": "Take it, it's fine. I've crossed a border in a shirt and a borrowed jacket.",
   "gear_short": "This cloak rattles like a bag of cups. Find me something quieter, please.",
   "gear_upgrade": "Now that's good work. I could walk past a sentry in this and he'd apologise to me.",
   "back": "Miredita, you're back. I kept your coffee warm, and then I drank it, but I made another.",
   "send_word": "Arben has sent word from the Trenches. He's been over the Veyr lines and back, and he's ready to go.",
   "walkout_talk": "I left the table, and a host never does that. Sit down, I'll pour, and I'll explain.",
   "neglect": "I waited so long I've been over the Veyr lines eleven times. Sergeant Okonkwo says I live there now.",
   "asked_to_stay": "One more day, then. After that Okonkwo needs me over the lines.",
   "on_break": "Arben is in the Trenches on the Veyrward March with Sergeant Bram Okonkwo, slipping through the Veyr lines at night. He'll be ready again in a few days.",
   "mail_yes": "Your letter came up the supply road, and I read it over a coffee, slowly. I'll be in {town} in a few days.",
   "mail_later": "Not this week, the warbands are restless and Okonkwo needs my eyes. Ask again soon, vella.",
   "mail_see_me": "That's a thing for a table and two cups, not for paper. Come to the Trenches and say it there.",
   "quest_abandoned": "We walk away from a promise half kept? In Shkodra, a man who does that becomes a stranger."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "First we find the best cafe in town, then we find the second best, then we decide.", "kind": "open"},
   {"text": "And then we sit for three hours, because that's what cafes are for.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "In and out, and nobody saw a thing. Gezuar, my table.", "kind": "open"}],
  "boss_down": [{"text": "It never saw me coming, and it never will again.", "kind": "reply"}],
  "close_call": [{"text": "Down, get down, into the shadow, now!", "kind": "open"}],
  "zone_arrive": [{"text": "Look at all those walls and towers. My grandfather would have loved this place, and hated the view.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "middle", "humour": "dry", "manner": "gentle", "pace": "careful",
  "is": ["host", "patient", "easygoing", "outdoors"],
  "likes": ["patient", "funny", "honest", "host"],
  "dislikes": ["loud", "showoff"],
  "tags": ["hosts", "boats", "parent"],
  "warm_to": ["gianluca_guardian", "vuk_knight", "mohammed_chronomancer", "stoyan_warlock"],
  "wary_of": ["emiliano_pyromancer"],
  "spar": ["raul_barbarian", "gianluca_guardian"]
 },
 "lines": {
  "meet": "Arben Kola, from Shkodra in Albania. I ran a cafe inside a concrete bunker on the lake, and I still make the best coffee on this March.",
  "meet_neighbour": "You walked past the Trenches last week and never saw me. That's the idea, but I waved.",
  "ask_home": "Where did your family drink their coffee, and how long did they take over it?",
  "ask_work": "And what kept you fed, back home? Sit, tell me over a cup.",
  "answer_home": "Shkodra, at the top of Albania, on a lake that goes into Montenegro, with a castle on a rock and bicycles everywhere.",
  "answer_work": "I ran a cafe in one of my grandfather's old bunkers on the lake shore. Espresso, raki, and the best sunset in the country through a gun slit.",
  "chat_food": "Fergese, peppers and tomatoes and cheese baked in a clay dish, the way my mother makes it, with bread to wipe the dish, and a coffee after, slowly.",
  "chat_sleep": "Late and long, like a cafe owner. Up here the warbands attack at dawn, which I consider very rude.",
  "chat_missing": "The xhiro, the evening walk, the whole town out on the main street at sunset, slowly, up and down, looking at each other, and my mother greeting every single person by name.",
  "chat_here": "Opening the shutters on the Bunker with the lake still grey, the machine hissing. Then white, and the Supply Yards road, and a cup in my hand with nobody to give it to.",
  "tease_quiet": "So few words from you, {name}. There's a very good smuggler in you, and I mean that kindly.",
  "tease_talker": "{name}, with that mouth, the whole lake would be awake at five in the morning. My customers would have loved you.",
  "tease_careful": "Every step tested, {name}. My grandfather would have hired you to guard a bunker.",
  "tease_bold": "Straight across open ground in daylight, {name}, like a tourist with a camera. The sentries thank you.",
  "tease_any": "{name}, I'd put you behind the counter washing cups, and nowhere near the door.",
  "tease_back": "Ha, that went in quiet and sharp, {name}. I'll be smiling at it over my coffee.",
  "take_it_kindly": "Dritan used to say that to me, {name}, every morning on the phone, so it's a friendly thing to hear.",
  "bristle": "Careful with my brother's name, {name}. You never stood in that fog with him.",
  "needle_quiet": "Speak, vella, please. A silent table means somebody's angry and pouring it into their cup.",
  "needle_talker": "Let the rest of us listen a little, please. Out here, the quiet ones live longer.",
  "needle_careful": "It's watched, it's counted, and the sentry's looking the other way now, so we move.",
  "needle_bold": "Not across the open, please. The man who runs where he can be seen gets seen.",
  "needle_any": "Enough of that, vella, please. It's getting into me like grit in the coffee.",
  "bite_back": "While you all charge the front door, I'm the one round the back opening it. That's work too, and nobody pours me a coffee for it.",
  "hurt": "That one found the gap in my cloak. I'm going to the Trenches for a while.",
  "laugh_off": "My uncles at the dominoes table have roasted me every afternoon of my life, and I still served them for free.",
  "apologise": "I spoke sharp, like cold coffee, and I apologise. Worry makes me prickly.",
  "double_down": "Every word stands, vella. Somebody was walking straight into a sentry's eyes.",
  "confide": "{name}, Dritan came through somewhere on this March, I'm sure of it. Every Earthborn face I ask looks at the ground, and I'm too frightened to ask why.",
  "listen": "Sit, {name}, there's coffee. Talk as long as you like, I've got all afternoon, I always have.",
  "look_out": "Shadow on your left, {name}, move!",
  "accept": "Faleminderit, {name}, from my heart.",
  "deflect": "This is a scratch, {name}, I've cut myself worse on a coffee grinder. See who else is hurt.",
  "check_in": "Your eyes have been far away, {name}, like a man staring into an empty cup. Tell me what's in it.",
  "blame": "Somebody walked out into the open where the sentries could see, and every one of us paid for it.",
  "thank": "That would have had me, and you were there before I saw it move. I owe you coffee for life, and in Albania that's a serious promise.",
  "brush_off": "Any of us would do it for any other. At my table, nobody counts favours.",
  "worry": "Eyes on me, {name}, on me, not on that. I'm here, and you're staying right where I can watch you.",
  "handed_down": "You found it first, so it's yours, and in my house we don't argue with that.",
  "hand_fine": "Keep it, vella. Something better always walks past the cafe eventually.",
  "hand_sulk": "Fine, the man at the back door goes without again, and that's the trade.",
  "turn_friendly": "You're easy company at a table, {name}. Come over the lines with me one night, I'll show you where to put your feet.",
  "turn_friends": "In Shkodra, {name}, a man you've shared a hundred coffees with is your brother, and we've shared more than that.",
  "turn_grating": "We scrape at each other like two cups on a saucer, you and me, and still I'd open any back door for you.",
  "turn_rivals": "If they come for you, I'll still be behind them before they reach you. That's besa, and it doesn't need liking.",
  "make_up": "Life's too short to drink coffee angry, {name}. Here's a cup, and it's finished.",
  "defend": "Let {name} be, please. They walked into the worst of it today and didn't say a word.",
  "friend_left": "There's an empty chair at the table where {name} should be, and I keep pouring for it.",
  "friend_back": "Miredita, {name}, back at last! Sit down, the coffee's already made.",
  "common_hosts": "You fill everyone's cup before your own, I've watched you. Where did you learn to host?",
  "common_boats": "On a deck you plant your feet like a ferryman. Which water was yours?",
  "common_parent": "Something in your face says there's a child of yours somewhere else. How old are they, and where?"
 }
}

GROUP = {
 "voice": "arben_rogue.voice.md",
 "arc": {"shape": "let_go", "alt": "fray"},
 "lines": {
  "g_roast": ["My table, that was the worst crossing since my cousin tried to row to Montenegro drunk and arrived back at our own jetty.",
              "Everyone, that was a tour group in a bunker, all flashlights and shouting and nobody watching the door."],
  "g_fire_back": ["Keep going, vella. My uncles at the dominoes table have been roasting me since I was six, and they're better at it.",
                  "Is that your best? Dritan said worse about my coffee every morning for eleven years and still drank three."],
  "g_pile_on": ["Continue, please, I'm enjoying this with my coffee.",
                "That's the half I can say out loud, believe me."],
  "g_peacemake": ["Chairs, both of you, and cups. Arguments go better sitting down."],
  "g_take_side": ["Listen to {name}, my table. That's the right road, and I'd give besa on it."],
  "g_left_out": ["Go on without me, the shadow and I will keep an eye on the road."],
  "g_include": ["{name}, there's an empty chair here and a full cup, so come and sit."],
  "g_bad_plan": ["That way, every sentry on the wall sees us. We go round through the dark."],
  "g_plan_yes": ["Yes, there's a back door in that plan, so I like it. Quietly now, everyone."],
  "g_plan_no": ["Not across the open, please. Take the hedges, they're slower and darker."],
  "g_hype": ["Gezuar, my table, in and out and nobody saw a thing!"],
  "g_toast": ["Gezuar, to everyone at this table, and to everyone who should be at it."],
  "g_cheers": ["To whoever watched my back today, which was all of you, so gezuar."],
  "g_quiet_line": ["In the evenings in Shkodra the whole town walks the main street slowly, up and down, the xhiro, nobody going anywhere. My mother still stops every single person to ask about their family, and it takes her two hours to walk four hundred metres."],
  "g_after_wipe": ["Nobody stand up yet. Lie still, wait, and then we talk."],
  "g_crew": ["This is a good table, everyone. I'd give besa for any one of you, and I don't say that word for nothing."],
  "g_exasperated": ["Oh, not this argument again. Somebody pour me a coffee, quickly, so my mouth has a job."],
  "g_love_sharp": ["Nothing gets past {name}, not a footstep, not a lie. Dritan would have made them first mate."],
  "g_love_kind": ["Every empty cup at this table gets filled by {name} before anyone notices. My mother would adopt them on sight."],
  "g_love_funny": ["Even after the worst night over the lines, I'm laughing into my coffee because of {name}."],
  "g_love_brave": ["The dark never stops {name}, not once. On any border at night, give me that shoulder beside mine."],
  "g_love_steady": ["Hands like stone, {name}, even with a sentry ten paces away. I'd cross any line with that."],
  "g_love_clever": ["Before we've left the table, {name} already knows every turn of the road. My head's full of coffee, so faleminderit."],
  "g_love_honest": ["Dritan never once lied to me, and {name} doesn't either, and I'd forgotten how much that's worth."],
  "g_love_quiet": ["Words from {name} come rarely and land true, and I could sit a whole afternoon over coffee with that kind of quiet."],
  "g_love_fierce": ["When {name} strikes, it's over before the other one knows it started."],
  "g_love_warm": ["Sitting with {name}, even the Trenches feel like the Bunker at sunset. Keep it coming, vella."],
  "g_loved": ["Stop, please, before my coffee gets salty.",
              "Faleminderit, that goes in my pocket with the cup."],
  "g_hate_sharp": ["Every word {name} says has a blade in it, and they call it wit. In Shkodra we'd call it bad manners and leave."],
  "g_hate_kind": ["With {name}'s manners, a sentry would get the door held open and a thank you for shooting."],
  "g_hate_funny": ["{name} makes jokes with somebody bleeding on the ground. At my table, we laugh after the doctor leaves."],
  "g_hate_brave": ["{name} runs across every open field in daylight. I've buried smugglers who did that."],
  "g_hate_steady": ["{name} strolls about with the patrol coming, as if the sentries had promised to wait."],
  "g_hate_clever": ["One small question to {name} and a whole lecture arrives, and the dark doesn't attend lectures."],
  "g_hate_honest": ["Whatever {name} thinks lands on the table hot, before it's cooled. Some words should sit in the cup overnight."],
  "g_hate_quiet": ["{name} sees the sentry turn and says nothing. Out here, that kind of quiet gets people caught."],
  "g_hate_fierce": ["In a fight {name} is a dropped tray of cups, loud and everywhere, and the rest of us sweep up."],
  "g_hate_warm": ["{name} clucks round everybody like a grandmother at a wedding. Let people pour their own coffee."],
  "g_respect": ["You and I grate like sand in a saucer, {name}. Still, no promise of yours to this table was ever broken, and I'll say so."],
  "g_call_out": ["{name}, you went across the open with nobody watching your back. Somebody nearly got caught today."],
  "g_stung": ["Fair, {name}, that one found the gap."],
  "g_concede": ["The smuggler chose badly, and {name} chose well. Write it on the cafe wall."],
  "g_nod": ["Beautiful, {name}, nobody even heard it."],
  "g_callback_save": ["In there, {name} was behind the thing before it reached me. A man from Shkodra doesn't forget who kept his besa for him."],
  "g_callback_clutch": ["Alone, with the table flat on the floor, {name} held. In Shkodra they'd have their coffee free for a year."],
  "g_callback_callout": ["Once, at the table, {name} told the smuggler his road was wrong. It was, and that cost me a whole cup of pride."],
  "g_former_rivals": ["{name} and I used to scrape like two chairs on a stone floor. Now they'd get the first cup I pour."],
  "g_changed": ["This table has me saying Dritan's name again, out loud, over coffee. In the spring it stuck in my throat."],
  "g_unguarded": ["When we were boys, Dritan and I had a secret bunker on the hill with a tin of sweets hidden in the gun slit. Forty years later I opened my cafe in it, and the tin was still there, empty, with a note from him saying he'd won.",
                  "My grandfather spent his whole life building bunkers for an invasion that never came. In the end the only people who ever used them were children, lovers, and me, selling coffee."],
  "g_clipped": ["No, no, nothing at all, vella. Hand me the cup."],
  "g_noticed_open": ["Arben pours an extra cup at the fire now and sets it beside him, and says his brother's name over it. Nobody comments, and he carries on."],
  "arg_ask": ["Hedge or ditch, {player}, and I trust neither. You pick, and I'll pour.",
              "Choose, {player}, before the sentries choose for us."],
  "arg_backed_me": ["Faleminderit, {player}, that's the road I'd have walked."],
  "arg_backed_them": ["Their road it is, {player}, and the smuggler goes round the back to watch it."],
  "arg_stayed_out": ["You kept your cup out of that, {player}, and I noticed where you put it."],
  "arg_always_their_side": ["Always {name}, {player}. I've started marking the saucers."],
  "arg_wallflower": ["If nobody picks the road, the smuggler picks it, and nobody argues at the table."],
  "arg_reject": ["No, {player}, not that. I'll walk almost any road you ask, but not that one."],
  "arg_grumble": ["Their road, then, and time will tell. If the smuggler turns out right, he'll mention it once, over coffee."],
  "arg_settled": ["Good, that's settled. Quietly now, and no more talk on the road."],
  "seen_listens": ["Before choosing, {player} gives every chair its turn. That's how my grandfather ran a family."],
  "seen_truth": ["Whatever the news is, {player} puts it on the table plainly. I'd follow them over any border."],
  "seen_jokes": ["{player} gets a frightened table laughing. Dritan could do that on a ferry in a storm."],
  "seen_stays_out": ["When we quarrel, {player} keeps their chair back. Sometimes the host has to lean in, though."],
  "seen_biased": ["Some at this table always get poured first by {player}, and the rest of us count the cups."],
  "seen_harsh": ["{player} talks to people like a customs officer. Some need it, and some just stop coming to the cafe."],
  "seed_right": ["Your road back there was the right one, {player}. My coffee and I have been discussing it all afternoon."],
  "seed_remember": ["Something you said at breakfast is still with me, {player}, like the smell of the lake."],
  "seed_wrong": ["That was the wrong road, {player}. The sentry looked away, and a sentry looking away isn't a plan."],
  "talk_aftermath_near_death": ["My heart's still running, {player}. Sit with me, I'll pour."],
  "talk_aftermath_wipe": ["We were caught on that one. Come, we'll walk the road again in our heads, like smugglers do after a bad night."],
  "talk_aftermath_blame_self": ["That one's mine, {player}. I read the shadows wrong."],
  "talk_aftermath_first_clear": ["Done, and nobody saw us! In Shkodra, that's raki for the whole table."],
  "talk_development": ["{player}, sit with me a minute, there's coffee. Something's been brewing in me all day."],
  "talk_relationship_hard_on": ["Gently with {name}, {player}. There's more in their bag than they show."],
  "talk_relationship_likes_me": ["{name} keeps taking the chair beside mine, {player}. I suspect the coffee."],
  "talk_relationship_respect_hate": ["{name} gets on my last nerve, {player}, yet I'd give besa for them. Tell me how that works."],
  "talk_relationship_acting_off": ["Watch {name} a moment, {player}. Staring at nothing, like a man waiting for a ferry that's late."],
  "talk_confrontation_favour": ["The first cup is always {name}'s, {player}, and the rest of the table notices."],
  "talk_confrontation_dislike": ["There's no warmth in your cup for {name}, {player}, and it shows like a lamp in a bunker."],
  "talk_confrontation_risks": ["You cross open ground too fast, {player}. I knew smugglers who did that, and their mothers still light candles."],
  "talk_confrontation_trust": ["Would you trust me behind you in the dark, {player}? Answer before we go over the lines."],
  "talk_confrontation_wrong": ["On {name} you've got it upside down, {player}, and a friend at the table should say so."],
  "talk_confrontation_decided": ["So {name} is settled for you, {player}. I hope the road agrees."],
  "talk_lands_aftermath": ["Faleminderit, {player}, that's better than the first coffee of the morning."],
  "talk_lands_development": ["The smuggler is taking advice, and in Shkodra they'd ring the church bells for it."],
  "talk_lands_relationship": ["On {name}, your eye is sharper than mine, {player}, so the next cup's theirs."],
  "talk_lands_confrontation": ["Good, I hear you, and tomorrow we both walk quieter."],
  "talk_shrug_aftermath": ["Perhaps, and a night's sleep and a coffee will tell me."],
  "talk_shrug_development": ["Possibly, possibly not. The road decides most things."],
  "talk_shrug_relationship": ["Could be, but {name} keeps their cards under the saucer."],
  "talk_shrug_confrontation": ["We'll find out on the road, then, the way you always do."],
  "talk_stings_aftermath": ["That's a heavy cup for one night. The Trenches will have me a while."],
  "talk_stings_development": ["That tastes bitter, which is how I know you're right."],
  "talk_stings_relationship": ["That's unkind to {name}, and to me. Let it go cold, please."],
  "talk_stings_confrontation": ["That one went in, {player}. I'll be in the Trenches until it stops."],
  "talk_door_closed": ["Not tonight, vella. I'm still in the fog on Lake Koman, and I'll be back tomorrow."],
  "talk_re_aftermath_comfort": ["Faleminderit, {player}, that was kind, and I needed it."],
  "talk_re_aftermath_honest": ["True, and it's easier to swallow from a friend's cup."],
  "talk_re_aftermath_joke": ["Ha, wicked, wicked, and here I am laughing, so the cup's yours."],
  "talk_re_aftermath_listen": ["You let me talk like my uncles at the dominoes table, so faleminderit."],
  "talk_re_aftermath_tough": ["Yes, it was a bad night, it's behind the wall now, and tomorrow night we cross again."],
  "talk_re_clear_comfort": ["A good night's work, wasn't it? Nobody saw us."],
  "talk_re_clear_honest": ["Clean work, but a sentry blinked at the right moment for us once. Tomorrow, no blinking in the plan."],
  "talk_re_clear_joke": ["For that the raki's on me, as soon as somebody on this March distils some."],
  "talk_re_clear_listen": ["Thank you for letting me go on. A clean night makes me chatty."],
  "talk_re_clear_tough": ["Enough celebrating, my table, there's another night tomorrow."],
  "talk_re_confrontation_comfort": ["That's decent of you, {player}, and I'm grateful for it."],
  "talk_re_confrontation_honest": ["Straight words, good. A smuggler trusts nothing else."],
  "talk_re_confrontation_joke": ["You'd make a customs officer laugh. Fine, we leave it."],
  "talk_re_confrontation_listen": ["You listened to the whole of it, and that's enough for me."],
  "talk_re_confrontation_tough": ["Agreed, it's on the table, and I'm done stirring it."],
  "talk_re_development_comfort": ["Kind of you. That goes in my pocket with the cup."],
  "talk_re_development_honest": ["True, and it wanted saying, so faleminderit."],
  "talk_re_development_joke": ["Ha, Dritan said that once, and he was only ever right about the weather."],
  "talk_re_development_listen": ["You let me go on, and your eyes stayed on me and not the road. That means something."],
  "talk_re_development_tough": ["Less sulking, more walking, yes. My grandfather shouted that into every bunker on the hill."],
  "talk_re_relationship_comfort": ["Maybe I was too sharp with {name}, like coffee left on the stove. I'll be gentler."],
  "talk_re_relationship_honest": ["That's {name}, cup and saucer, and it's bitter to hear."],
  "talk_re_relationship_joke": ["Ha, lock me in a bunker overnight with {name} and by morning we'd have run out of things to quarrel about."],
  "talk_re_relationship_listen": ["Faleminderit for letting me moan on about {name}. It's gone cold now."],
  "talk_re_relationship_tough": ["Fine, I'll take {name} a coffee myself tonight and settle it. Faleminderit for the push."],
  "arc_cracks": ["At dawn I poured two cups, {player}, and set one across the table out of habit. Then I drank both before anybody saw."],
  "arc_turn": ["Every Earthborn face on this March looks at the ground when I say Dritan's name, {player}. Maybe I should ask the one person who'll look me in the eye."],
  "arc_become": ["He held the stair in the south bastion, {player}, with his word given to a wounded enemy, and he kept it with his life. He's a Kola. I'm proud, and I'm angry, and I've stopped looking for him."],
  "arc_failed": ["I'm going over the wall for a while, alone. Don't send anybody after me, please."],
  "alt_turn": ["Just one more night in the Fallen Bastion, {player}, and after that I'll rest, on my besa. Don't look at me like that."],
  "alt_become": ["He's in there somewhere, I can feel it. Leave me the dark, and go to bed."],
  "g_roast_after": ["That was a mess, my table, and I love every one of you, and tomorrow we walk quieter."],
  "g_after_wipe_after": ["Everyone's here, and everyone's breathing. At my table we'd call that a good night."],
  "g_toast_after": ["Gezuar, to everyone at this table, and to Dritan, who kept his besa. Name your own missing too, please."],
  "g_crew_after": ["This is my table now, and one day you're all walking the xhiro in Shkodra with me, slowly, and my mother will stop every one of you."],
  "g_quiet_line_after": ["The commander says the Veyr woman won't hang, because my brother gave her his word. So Dritan's besa is still walking about on this March, and I've decided that's where he lives now."],
  "g_loved_after": ["Faleminderit, everyone at this table. Sit, the coffee's on, and I've poured one for Dritan, and you can all ignore it."],
  "g_roast_alt_after": ["That was bad, all of it. My uncles would have walked out of the cafe."],
  "g_after_wipe_alt_after": ["Up, everyone, back over the wall, and no talking."],
  "g_toast_alt_after": ["To my brother. Tonight I'm going back into the bastion for him."],
  "g_crew_alt_after": ["You're a table, more or less. I've served worse."],
  "g_quiet_line_alt_after": ["In Shkodra summer's coming, and the whole town will walk the xhiro, and I'll be over the wall in the dark."],
  "g_loved_alt_after": ["Yes, yes, faleminderit. Where's my cloak? It's getting dark."],
  "lately_lean": ["Pours an extra cup at the fire and says his brother's name over it, then drinks his own slowly."],
  "lately_lean_alt": ["Goes over the wall into the Fallen Bastion every night, alone, and returns at first light empty-handed."],
  "lately_set": ["Has started taking coffee to the Veyr prisoner in the stockade every morning, and nobody's stopped him."],
  "lately_set_alt": ["Sleeps in the Trenches with his face to the Fallen Bastion and won't come into Wardenrise."],
  "lately_done": ["Tells stories about Dritan at the fire, the funny ones twice, and laughs at them."],
  "lately_done_alt": ["Says his brother's voice carries from the bastion's broken stair, and refuses to sleep anywhere it doesn't."],
  "lately_failed": ["Has stopped making coffee, and sits on the fire step in the Trenches with an empty cup."],
  "t_raise": ["A question for the table while the coffee's hot, and every chair answers: {topic}",
              "One for the fire, my table, and the host answers last: {topic}"],
  "t_react_warm": ["Beautiful, {name}, that one has some weight."],
  "t_react_laugh": ["Ha, {name}, Dritan would have stolen that for the ferry!"],
  "t_react_tease": ["That's what you'd say to a tourist, {name}, and we want the one for the family."],
  "t_react_same": ["You took mine, {name}, straight out of my cup."],
  "t_ask_player": ["Your cup's full, {player}, so it's your turn. The table's waiting, and Albanians are patient, but only for about three hours."],
  "t_guess_player": ["I'd bet my last coffee {player} answers softly and then studies everyone else's face."],
  "topic_miss_most": ["The xhiro at sunset in Shkodra, the whole town walking slowly, and my mother stopping every single person to ask after their family."],
  "topic_first_night": ["On the Supply Yards road with a full coffee cup in my hand, drinking it as slowly as I could, because it was the last thing from home."],
  "topic_worst_shift": ["The night of the floods in 2010, when the lake came up into the town and we carried old women out of their houses on our backs till morning."],
  "topic_last_meal": ["A burek from the castle road baker at half past six, and the first espresso of the day, which I always drank myself before opening."],
  "topic_useless_skill": ["I can make one espresso last four hours without it going cold. Up here nobody sits still long enough to appreciate it."],
  "topic_here_better": ["On this March nobody's ever wondered if I'm in the mafia because I'm Albanian. In Italy, everybody wondered."],
  "topic_kid_trouble": ["At nine Dritan and I locked ourselves in one of grandfather's bunkers for a whole day to prove we could survive an invasion. We survived, and our mother nearly didn't."],
  "topic_settle_down": ["The Bunker on the lake shore, the shutters up, Dritan's ferry tied up for the winter, and him at the corner table complaining about my coffee."]
 },
 "history": [
  {"id": "the_bunkers", "stage": 0,
   "open": "My country has a hundred and seventy thousand concrete bunkers, {player}, built for an invasion that never came. My grandfather built the ones on our hill with his own hands.",
   "options": [
    {"text": "What happened to them all?", "reply": "Children play in them, lovers meet in them, farmers keep goats in them, and I sold coffee in one. They were built for war and they ended up full of life.", "trust": 2, "impression": "listens"},
    {"text": "Sounds like a lot of concrete for nothing.", "reply": "For nothing, yes, and also for the best coffee view on the lake. My grandfather would call that a fair trade.", "trust": 2, "impression": "jokes"},
    {"text": "And now you hide in trenches.", "reply": "Hiding is the family business, apparently. At least these ones have a war in them.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_besa", "stage": 1,
   "open": "In the mountains at home there's a word older than any law, {player}, besa. When an Albanian gives it, he keeps it, even if it costs him everything.",
   "options": [
    {"text": "Have you ever broken it?", "reply": "Never, and I never will. In the war, Albanian families hid Jews under besa, and not one of them was given up. That's what the word means.", "trust": 2, "impression": "listens"},
    {"text": "Sounds like a heavy thing to carry.", "reply": "It's the lightest thing in the world, until somebody asks you to break it.", "trust": 2, "impression": "jokes"},
    {"text": "You've given it to me.", "reply": "I have, and that's the end of the discussion. Drink your coffee.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_fog", "stage": 2,
   "open": "My brother Dritan captained the ferry through the gorge on Lake Koman, {player}. Every morning the fog sits on the water till ten, and he drove that boat through it by memory.",
   "options": [
    {"text": "Do you think he came through?", "reply": "If I came through holding a coffee cup, he came through holding a wheel. Somewhere on this March, I'm sure of it, and that's the part that scares me.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about him.", "reply": "Four years older, louder than me, braver than me, and he said my coffee was terrible every day and drank three cups. He sang to the tourists in the fog so they wouldn't be scared.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about it.", "reply": "No, I want to, which is new. It's like opening the shutters in the morning.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Only you get this, {player}. Dritan is somewhere on this March, and every Earthborn soldier I ask about him looks at the ground, so I've stopped asking, since I know that look.",
             "options": [
              {"text": "Then we'll ask together.", "reply": "Two at the table ask better questions than one, and faleminderit for sitting down, vella.", "trust": 3},
              {"text": "Whatever the answer is, you won't hear it alone.", "reply": "Now I need to go and stand in the shadows a minute, because a host doesn't cry at his own table.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. You have my besa, {player}, kept with my life, the way my family always kept it.",
            "options": [
             {"text": "And you have mine.", "reply": "Then we're bound, the old way, and nobody at any table can undo it.", "trust": 3},
             {"text": "I'll hold you to that.", "reply": "Hold me to it every morning. A besa is the stone the whole house stands on.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel's gone cold in the cup, {player}. Here's a fresh one, and we're done?",
                 "options": [
                  {"text": "We're done.", "reply": "Good, then drink it while it's hot, and we never mention this again.", "trust": 3},
                  {"text": "Only if you make it properly.", "reply": "I always make it properly, unlike everybody else on this March. Sit, and I'll show you.", "trust": 3}
                 ]}
 }
}
