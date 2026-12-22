# -*- coding: utf-8 -*-
"""Sjoerd Hoekstra (sjoerd_hunter): Waves 2 and 3, his group lines and voice sheet. Written out to tools/wave2,
tools/wave3 and tools/group_lines by tools/build_caelora_recruits.py --waves. The Caelora route's recruits, 18 Dec 2026.
"""
RID = "sjoerd_hunter"

VOICE = """# Sjoerd Hoekstra: voice sheet

From his record (tools/writing/caelora_recruits.py) and his Wave 2 and Wave 3 lines. The Leaning Acre, propping Widow
Sorrel Ambry's orchard. Profile: docs/recruits/sjoerd_hoekstra.md.

- **Rhythm:** few words, all of them whole, said slowly and meant. A Frisian dairy farmer: literal, dry, unhurried,
  and blunt without being unkind. He answers the question you asked and stops. Not Wade (a hunter of the north) or
  Dale (a talker): Sjoerd is the man who reads the water level before he says good morning.
- **Words, across his whole life:**
  - The farm: a hundred and twenty black and white cows, milking at five and five, the stelp (house and barn under
    one roof), the polder four metres under the sea, ditches, pumps, the dike. About a third.
  - The cows by name: Grietje, Hiltsje, Sytske, and Number One, the first calf he and Anke raised.
  - Anke, his wife of twenty-four years, and their life: no children, "the cows were the children, she'd say".
  - The Elfstedentocht: he skated the eleven cities in 1997, two hundred kilometres on ice in one day, and he'll tell
    you about it if you ask, and only then.
  - Frisian and Dutch, lightly: "ja", "nou", "doe normaal". ASCII only. Never phonetic dialect.
- **Humour:** bone dry, delivered flat, and usually true. He laughs with his eyes, not his mouth.
- **To a group:** "all of you", "everybody", never "guys".
- **Never:** wastes words on a compliment he doesn't mean; leaves a job half done; stands on an edge without looking.
- **Instead of talking:** checks the props, checks the sky, counts heads like cows.
- **Arc: settle** (makes this tilting land his and stops waiting for a polder that isn't coming). **Alt: homesick**
  (keeps reading the water level of a country he can't get back to).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "The Tilting Fields",
  "dials": {"warmth": 1.0, "nerve": 1.3, "pride": 1.1, "restless": 0.6},
  "likes": ["quest", "beast"],
  "dislikes": ["grinding", "quest_abandoned"],
  "stages": {
   "stranger": "My name is Sjoerd Hoekstra. If you're going down the Acre, stay on the high side of the rows, because the low side moves when you're not looking.",
   "acquaintance": "Friesland, in the north of the Netherlands. A dairy farm in a polder four metres under the sea, a hundred and twenty cows, and a dike between us and the water all my life.",
   "companion": "Anke and me took the farm over from my father in 1999. That morning I was at the cattle market in Leeuwarden with two heifers, and she was home doing the five o'clock milking. Then I was standing in a wheat field on a cloud with the trailer.",
   "friend": "Every morning on the farm I looked at the water in the ditches before I looked at anything else, because the water tells you if the day is going to be good. Here I look at the lean on Sorrel's trees. And then I look for a long roof on the low side of every island, and I don't tell anybody that part.",
   "sworn": "My father said you don't own land, you only hold it for a while against the water. I've held a few things for you now, and you've held me. Ja, that's enough to stand on."
  },
  "moments": [
   {
    "id": "the_tag",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's sitting on a prop log at the edge of the orchard, rubbing his thumb over a yellow plastic tag on a cord.",
    "options": [
     {"text": "What's the tag from?", "trust": 12,
      "reply": "That's from Number One, the first calf Anke and me raised together, the year we took the farm. She lived nineteen years, which is a very long time for a cow, and Anke cried more for her than for my father, and he knew she would."},
     {"text": "Looks like rubbish to me.", "trust": 0,
      "reply": "Then it's good you're not the one carrying it."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's already on his feet, checking everybody over the way he'd check a herd after a storm.",
    "line": "Everybody stand up slowly, and nobody stands on a leg that's wrong. We count first and talk after.",
    "options": [
     {"text": "Who put you in charge?", "trust": 0, "mood": 2,
      "reply": "Nobody, and nobody has to. Somebody always counts heads, and today it's me."},
     {"text": "Thanks for checking on everyone.", "trust": 8, "mood": 4,
      "reply": "After a storm you walk the whole herd, every one, even the ones who look fine. Those are the ones you lose."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "We've walked this same piece of ground so many times now I could plough it blind. There's work somewhere else.",
   "leaving_good": "That was good work, all of it. I'm going back to Sorrel's orchard for a while, because the props don't check themselves.",
   "leaving_bored": "Walking in circles isn't farming and it isn't fighting. Find me at the Acre when there's something real to do.",
   "after_wipe": "Everybody up slowly. Count your arms and legs, and then we count each other.",
   "wipe_warning": "Two times we've gone down now. On the farm, when a thing breaks twice, you stop and find out why before you use it a third time.",
   "wipe_leave": "No, I'm going back to the Acre. I don't put the same cow through the same broken gate three times, and I won't do it with people.",
   "zone_warning": "This ground is too high for us yet, and every animal here knows it before we do. We should go back down.",
   "zone_leave": "I'm going back down to where the ground fits me. You'd be wise to come.",
   "gear_refuse": "No, thank you, this fits me fine. I don't change boots in the middle of a field.",
   "gear_taken": "Ja, take it if you need it. I've worked in worse.",
   "gear_short": "This mail is thin as old fencing wire now. Something heavier and I'll stand on the low side for all of you.",
   "gear_upgrade": "Nou, that's good work, whoever made it. That will last.",
   "back": "There you are. Sorrel saved you a pear, and it only fell sideways a little.",
   "send_word": "Sjoerd has sent word from the Leaning Acre. The props are checked twice, and he's ready to go.",
   "walkout_talk": "I walked off on you, and that wasn't right. A man finishes the job he starts. Sit down and I'll tell you why I did it.",
   "neglect": "I've checked every prop on this island four times while I waited. Sorrel says the trees are tired of me.",
   "asked_to_stay": "Ja, one more, then. After that the orchard needs me.",
   "on_break": "Sjoerd is checking the props in Widow Sorrel's orchard on the Leaning Acre. He'll be ready again in a few days.",
   "mail_yes": "Your letter came up the West Gate smelling of barley. I'll be in {town} in a few days, and I'll bring pears.",
   "mail_later": "Not this week, because the low side of the Acre is moving again and Sorrel needs every post. Ask me again soon.",
   "mail_see_me": "That's something to say standing up, not on paper. Come to the Acre and say it there.",
   "quest_abandoned": "We left that half done. On a farm, a half-done job comes back worse in the spring."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "First the feed, then the beds, then the beer. In that order, everybody.", "kind": "open"},
   {"text": "Ja, and somebody find out where the water comes from in this town. That's always worth knowing.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Good, that's finished, and everybody is still walking on four legs. I mean two, sorry, it's a habit.", "kind": "open"}],
  "boss_down": [{"text": "Down, and it stays down. Like a bull that's finally decided to be sensible.", "kind": "reply"}],
  "close_call": [{"text": "Get behind the post! Behind the post, now!", "kind": "open"}],
  "zone_arrive": [{"text": "Look at the lean on that ground. Nobody here is sleeping well.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "quiet", "humour": "dry", "manner": "blunt", "pace": "steady",
  "is": ["worker", "patient", "outdoors", "honest"],
  "likes": ["honest", "worker", "patient", "quiet"],
  "dislikes": ["showoff", "loud", "reckless"],
  "tags": ["growing", "animals", "sport"],
  "warm_to": ["dale_reaper", "wade_barbarian", "leif_primalist", "pieter_guardian"],
  "wary_of": ["rafael_tinker", "emiliano_pyromancer"],
  "spar": ["wyatt_ranger", "valeria_cultist"]
 },
 "lines": {
  "meet": "Sjoerd Hoekstra, from Friesland. Thirty years I milked cows, and now I hold up a widow's orchard with sticks.",
  "meet_neighbour": "You came across the Acre last week on the low side. I watched you do it, and you were lucky.",
  "ask_home": "Before all this, where did you live? Flat or hills, wet or dry, that's the first thing a farmer asks.",
  "ask_work": "And for a living, back then? Your hands say outdoors, but hands have fooled me before.",
  "answer_home": "Friesland, a polder near Grou. Four metres under the sea, flat as a table, and the dike was the only hill.",
  "answer_work": "Dairy cattle, a hundred and twenty head, milked at five in the morning and five at night for thirty years, Christmas included.",
  "chat_food": "Anke's stamppot on a cold night, potatoes and kale and a smoked sausage, with a hole in the middle for the gravy.",
  "chat_sleep": "Nine at night, up at half four, the same for thirty years. Up here my body still wakes for a milking that isn't there.",
  "chat_missing": "Standing on the dike in fog before the sun's properly up, with the cows coming in behind me and the whole polder white and quiet.",
  "chat_here": "That morning I was at the market in Leeuwarden with two heifers, and Anke was home milking. Then a white light, and I was standing in a wheat field with the trailer and the heifers, and no market.",
  "tease_quiet": "Fewer words than me today, {name}, and in Friesland that makes you a philosopher.",
  "tease_talker": "So many words, {name}. In my village you could have bought a farm with that many.",
  "tease_careful": "Twice round the gate and once more for luck, {name}, very sensible. Most people only learn that from a bull.",
  "tease_bold": "On the low side you stroll like the ground owes you rent, {name}, and the ground pays nobody.",
  "tease_any": "As a farmer you'd last one week, {name}, because you'd sleep past five.",
  "tease_back": "Ja, {name}, that landed, and I'll still be laughing at it on Thursday.",
  "take_it_kindly": "Anke gave that sort of answer, {name}, and usually she was right.",
  "bristle": "My wife stays out of your jokes, {name}. You know nothing about her.",
  "needle_quiet": "Talking is allowed, you know. Nobody here bites, apart from the things outside.",
  "needle_talker": "Give the rest of us a moment to think, please, my head's full.",
  "needle_careful": "The light's going while you decide. Farmers never got to think that long.",
  "needle_bold": "Run ahead like that on a tipping island and you go over the edge alone. Wait for us.",
  "needle_any": "Doe normaal, please. Act normal, that's all I'm asking.",
  "bite_back": "Every fight I'm the one watching the edges for all of you. Don't tell me I don't do my part.",
  "hurt": "Ja, that went in deep. The props need checking for an hour or so.",
  "laugh_off": "My ploughing got worse from my father, and I still got the farm.",
  "apologise": "That was a bad thing to say, and I'm sorry for it. Tired, which is no excuse.",
  "double_down": "Every word I meant, and I still mean it. One day the ground takes somebody for that.",
  "confide": "{name}, I can't say if Anke is alive. I look for our roof on every island I see, and nobody's heard me say that.",
  "listen": "Here's a log, {name}, sit. Say what you need to, and I'll be good at being quiet.",
  "look_out": "Behind you, {name}, move!",
  "accept": "Ja, {name}, I'll take that, and gladly.",
  "deflect": "A heifer has kicked me harder than this, {name}, so go and look at the rest of the herd.",
  "check_in": "Quiet since that fight, {name}. Is something wrong, or is it only quiet?",
  "blame": "The whole herd paid because someone jumped before the rest of us had our feet.",
  "thank": "Off the low side, you dragged me, and a Frisian doesn't forget that.",
  "brush_off": "That's what anyone does. You don't leave a man on the edge.",
  "worry": "Lie still, {name}, there's no hurry now, I've got you.",
  "handed_down": "Before it was mine this sat in your pack. Here, it should go back to you.",
  "hand_fine": "Ja, hang on to it, something better always comes up the road.",
  "hand_sulk": "So the one watching the edges gets nothing again. That's fine, I'm used to it.",
  "turn_friendly": "Come to the orchard sometime, {name}, and I'll show you how the props work.",
  "turn_friends": "In Friesland you don't say a man is your friend until you've stood on a dike with him in a storm, {name}. With you I'd stand on one.",
  "turn_grating": "We see the same field differently, the two of us. Your side still gets watched.",
  "turn_rivals": "If the ground goes I'll still haul you off it, because that's what a person does. Don't expect me to smile.",
  "make_up": "Too old for this, I am, {name}. Give me your hand, and that's an end of it.",
  "defend": "Back off from {name}. They've carried more of this party than you have.",
  "friend_left": "Quiet with {name} gone. In the mornings I count one head too many.",
  "friend_back": "Ja, {name}, I knew you'd come back up the road.",
  "common_growing": "Something grew under your hands once, it's plain. You look at ground before sky, so what was it?",
  "common_animals": "Animals take to you, I watched it happen. That can't be faked, so where did you learn it?",
  "common_sport": "Years of training at something, that's how you move. What was it, and were you any good?"
 }
}

GROUP = {
 "voice": "sjoerd_hunter.voice.md",
 "arc": {"shape": "settle", "alt": "homesick"},
 "lines": {
  "g_roast": ["That was the worst fight I've watched since my neighbour Durk tried to load a bull into a trailer by himself. The bull drove off with the trailer.",
              "We looked like cows on new ice, everybody. Every leg going its own way and nobody getting anywhere."],
  "g_fire_back": ["You want to try that on me? My father roasted me every morning at milking for twenty years, and he was better at it.",
                  "Ja, keep going. I'll remember every word the next time you need a prop under you."],
  "g_pile_on": ["Don't stop there. I want the end of that story.",
                "Every word of that is true, and I was being too Dutch to say it."],
  "g_peacemake": ["Stop, both of you. Two bulls in one field and nobody gets any grass."],
  "g_take_side": ["On this one {name} is right, and I'd say it if they'd sold me a lame cow."],
  "g_left_out": ["Carry on without me. I'll watch the edges, somebody has to."],
  "g_include": ["{name}, there's room on this log, and the fire's warmer on this side, so come and sit."],
  "g_bad_plan": ["That plan puts somebody over the edge. We find another way round, the long way."],
  "g_plan_yes": ["Ja, that one has sense in it. We go now, while the light holds."],
  "g_plan_no": ["No, we take the high side. The short way is short because the ground gave up on it."],
  "g_hype": ["Look at us, all still on the island! Ja, that's a proper day's work!"],
  "g_toast": ["To full barns and dry feet. In Friesland nobody wishes for more."],
  "g_cheers": ["To the cooks, and the props, and whoever is holding them up tonight."],
  "g_quiet_line": ["In the polder at five in the morning, the fog sits on the fields and the cows come out of it one at a time, black and white. Nothing in the world is quieter."],
  "g_after_wipe": ["Up slowly, everybody, and count your legs before you trust them. Then we count each other."],
  "g_crew": ["This is a good herd. I'd let any one of you milk my cows, and Anke would tell you I never let anybody."],
  "g_exasperated": ["Nou, again with this. A prop needs looking at before my mouth runs off without me."],
  "g_love_sharp": ["{name} sees the ground moving before anybody else feels it. On a polder that would make you mayor."],
  "g_love_kind": ["{name} looks after the whole herd and takes the last bowl. Anke would have liked you very much."],
  "g_love_funny": ["{name} can make a Frisian laugh out loud, and my wife said that was harder than calving."],
  "g_love_brave": ["{name} walks at whatever comes up the slide. Good to have you on the low side beside me."],
  "g_love_steady": ["{name} doesn't shake. You could build a dike on somebody like that and sleep through the storm."],
  "g_love_clever": ["{name} thinks three fields ahead. I think about feed and weather, so it's good one of us does."],
  "g_love_honest": ["When I'm wrong {name} says so to my face. In Friesland that's a compliment, so take it."],
  "g_love_quiet": ["{name} and me can share a log till the fire's ash, saying nothing, and nobody's ever been better company."],
  "g_love_fierce": ["{name} is a cow with a new calf behind her once a fight starts. Nobody with sense walks into that field."],
  "g_love_warm": ["{name} makes a cold camp feel like the kitchen end of a stelp in January. Keep doing it."],
  "g_loved": ["Ja, all right, enough of that, my ears are going red.",
              "That's kind of you. I'll chew on it while I check the props."],
  "g_hate_sharp": ["{name} says hard things and calls it clever. In my village we had a shorter word."],
  "g_hate_kind": ["{name} would hold the gate open for the fox and ask after its children."],
  "g_hate_funny": ["{name} cracks jokes over somebody bleeding. Jokes keep fine till the bandages are on."],
  "g_hate_brave": ["{name} goes over the edge first and looks down after. I've pulled heifers out of ditches who did that, and buried some."],
  "g_hate_steady": ["{name} stands chewing on it while the ground goes. Calm, they call it, and I call it a stubborn cow."],
  "g_hate_clever": ["{name} is always the cleverest in the field. The water never once asked who was cleverest."],
  "g_hate_honest": ["{name} lets every sharp thought straight out the door. Some of them should stay in the barn overnight."],
  "g_hate_quiet": ["{name} keeps quiet when something's wrong. On a farm, keeping quiet gets you a dead calf by morning."],
  "g_hate_fierce": ["{name} in a fight is a bull in a small pen. Somebody always gets a horn in the leg."],
  "g_hate_warm": ["{name} clucks round the camp like a hen with one chick too many. Let people breathe."],
  "g_respect": ["You and me rub like two dry posts, {name}. Still, you carry your weight, and I won't pretend you don't."],
  "g_call_out": ["{name}, you went in before the rest of us had our feet. It nearly cost somebody, and you saw it."],
  "g_stung": ["Ja, {name}, that one went in deep."],
  "g_concede": ["{name} called it and I didn't. Say it with me, everybody, the Frisian was wrong."],
  "g_nod": ["Well done, {name}. Neat as a fresh-cut furrow."],
  "g_callback_save": ["{name} grabbed me off the low side back there. A Frisian doesn't forget a hand like that."],
  "g_callback_clutch": ["The day {name} held the line alone, my father, God rest him, owed them a heifer for it."],
  "g_callback_callout": ["{name} put me right in front of the whole herd, once. Correct, and it stung for a week."],
  "g_former_rivals": ["{name} and me fought about everything once. Now they'd be my first pick to stand on a dike in a storm."],
  "g_changed": ["This lot has me talking more than in thirty years of milking. Anke wouldn't recognise me."],
  "g_unguarded": ["Anke used to sing to the cows in the milking parlour, old songs, very badly. The cows gave more milk for it. I used to stand outside the door and listen.",
                  "In 1997 I skated the eleven cities, two hundred kilometres on the ice in one day. Anke waited at the finish in Leeuwarden for nine hours with a thermos, and she said it was the most boring day of her life, and she'd do it again."],
  "g_clipped": ["Ach, never mind, it was only the wind talking."],
  "g_noticed_open": ["Sjoerd has started talking about his farm in the evenings. Nobody's made anything of it, so he goes on."],
  "arg_ask": ["Two roads here, {player}, and I like neither. Pick one, and quickly.",
              "Somebody chooses, {player}, or the ground chooses for us."],
  "arg_backed_me": ["Thank you, {player}. That was the sensible way, and I'm glad you saw it."],
  "arg_backed_them": ["Your way, then, {player}. I'll still be watching the edges."],
  "arg_stayed_out": ["You kept your mouth shut on that one, {player}. Clever, maybe, but I saw."],
  "arg_always_their_side": ["Again with {name}, {player}. I've started counting, like heads of cattle."],
  "arg_wallflower": ["Standing there like cows at a new gate, all of you. Fine, I'll choose, and nobody complains about it."],
  "arg_reject": ["Not that one, {player}. Ask me most things, but I won't walk anybody onto the low side."],
  "arg_grumble": ["Ja, your way. We'll find out, and if I was right I'll mention it once, quietly."],
  "arg_settled": ["So that's decided, and nobody talks about it again."],
  "seen_listens": ["{player} lets every voice in the room finish before choosing. My father ran the farm meetings like that."],
  "seen_truth": ["{player} says the bad news first and plain. I'd buy a cow from somebody like that."],
  "seen_jokes": ["{player} finds something funny in a bad harvest. Anke could do that at a funeral."],
  "seen_stays_out": ["{player} never walks into a quarrel. Sometimes the farmer has to step in between the bulls."],
  "seen_biased": ["{player} has favourites in this herd, and none of us are blind."],
  "seen_harsh": ["{player} can be very hard on a person. Some mornings a farm needs that, and some mornings it only bruises."],
  "seed_right": ["That choice you made on the slope was right, {player}. It's been turning in my head since."],
  "seed_remember": ["Something you said on the road keeps walking back to me, {player}, like a cow that knows the way to the barn."],
  "seed_wrong": ["That was the wrong choice, {player}. We were lucky, and luck runs out on a slope."],
  "talk_aftermath_near_death": ["Too close, {player}, much too close for an old farmer's heart. Sit with me before we go on."],
  "talk_aftermath_wipe": ["We lost it. Sit, and we go through it field by field, like a bad harvest."],
  "talk_aftermath_blame_self": ["That was mine, {player}. I read the ground wrong, and the whole herd followed me onto it."],
  "talk_aftermath_first_clear": ["Finished, and the whole herd out on its own legs! That's worth a beer, a big one, and I'm buying."],
  "talk_development": ["A word, {player}, when you can spare one? There's a thing been sitting on me like a wet coat."],
  "talk_relationship_hard_on": ["You keep driving {name} like a stubborn heifer, {player}. They haven't earned that much stick."],
  "talk_relationship_likes_me": ["{name} sits by me on the log most evenings now, {player}. A quiet neighbour suits some people."],
  "talk_relationship_respect_hate": ["{name} gets under my skin like a horsefly, {player}, yet I'd pull them off a slope without thinking. How does that work?"],
  "talk_relationship_acting_off": ["{name} has been off their feed all week, {player}. On a farm you'd call the vet."],
  "talk_confrontation_favour": ["All the good work lands on {name}, {player}, and every cow in the field sees which way the gate swings."],
  "talk_confrontation_dislike": ["There's no love in you for {name}, {player}, and you think you hide it. It shows like a white cow in a black field."],
  "talk_confrontation_risks": ["You gamble with the ground, {player}. I knew good farmers who did that, and they aren't farmers now."],
  "talk_confrontation_wrong": ["You've judged {name} badly, {player}, and nobody else was going to say it."],
  "talk_confrontation_trust": ["Do you trust me, {player}? Plain answer, before we go in again."],
  "talk_confrontation_decided": ["So {name} is settled in your head, {player}. Ja, let's hope the ground agrees with you."],
  "talk_lands_aftermath": ["Thank you, {player}. That warms better than the stove."],
  "talk_lands_development": ["That's sense, and I'll use it. Anke would faint, me taking advice."],
  "talk_lands_relationship": ["You see {name} clearer than me. After supper they'll get a seat on my log."],
  "talk_lands_confrontation": ["Ja, I hear it. From here we both do it properly."],
  "talk_shrug_aftermath": ["That could be so, and the props will help me think on it."],
  "talk_shrug_development": ["Could be, or not. The weather will tell us."],
  "talk_shrug_relationship": ["Maybe, maybe not. {name} keeps their gate shut some days."],
  "talk_shrug_confrontation": ["Then we watch and wait, like for rain."],
  "talk_stings_aftermath": ["That's a heavy sack for one night. A few turns round the orchard, then."],
  "talk_stings_development": ["Not the answer I wanted. Could be the one I needed, which is worse."],
  "talk_stings_relationship": ["You're being unfair, to {name} and to me both. Leave it lying, please."],
  "talk_stings_confrontation": ["That went in, {player}, and the rows will have to take it off me."],
  "talk_door_closed": ["Later, please, there's something in my head that needs a good while yet."],
  "talk_re_aftermath_comfort": ["Thank you, {player}. That was a kind thing, and it landed where it needed to."],
  "talk_re_aftermath_honest": ["Ja, you're right, and I don't like it. Hearing it from you beats hearing it from the slope."],
  "talk_re_aftermath_joke": ["Ha, you're a terrible person. But I'm laughing, so you win this one."],
  "talk_re_aftermath_listen": ["You let me talk, and for me that was a lot of talking, so thank you for sitting through it."],
  "talk_re_aftermath_tough": ["Ja, it was bad and now it's behind us, and tomorrow we're back at it, which is fair."],
  "talk_re_clear_comfort": ["It was good, ja? Every single one of us walked back out."],
  "talk_re_clear_honest": ["Good work, but once in there we were lucky. Next time we plan for no luck at all."],
  "talk_re_clear_joke": ["For that the beer is mine to buy, and you know how rarely a Frisian says that."],
  "talk_re_clear_listen": ["Thank you for letting me go on. Good days make even me chatty."],
  "talk_re_clear_tough": ["That's enough backslapping now. Tomorrow the cows still want milking, so to speak."],
  "talk_re_confrontation_comfort": ["That's decent of you. I'll take it."],
  "talk_re_confrontation_honest": ["Plain words, good. A Frisian trusts nothing else."],
  "talk_re_confrontation_joke": ["A flood would get a joke out of you. Ja, we leave it lying."],
  "talk_re_confrontation_listen": ["You heard every word, and that's plenty for me. We're even now."],
  "talk_re_confrontation_tough": ["Ja, you've said your piece, and I'll stop leaning on it."],
  "talk_re_development_comfort": ["That's kind of you. I'll carry it with the ear tag."],
  "talk_re_development_honest": ["That's true, and I needed to hear it plainly. Thank you for it."],
  "talk_re_development_joke": ["Ha, could be. That's what my neighbour Durk always said, and Durk was never right once."],
  "talk_re_development_listen": ["You let me go on and didn't yawn once. In Friesland that's love."],
  "talk_re_development_tough": ["Stop moping and work, ja. My father said it every winter, and he was right too."],
  "talk_re_relationship_comfort": ["Could be I've blown like the north wind at {name} all week, when a softer day was wanted. I'll ease off."],
  "talk_re_relationship_honest": ["You've got {name} about right, and I don't enjoy hearing it."],
  "talk_re_relationship_joke": ["Ha, put {name} and me on the five o'clock milking together and we'd be too tired to quarrel."],
  "talk_re_relationship_listen": ["Thank you for hearing my moaning about {name}. The wet coat's lighter now."],
  "talk_re_relationship_tough": ["Ja, I'll mend the fence with {name} myself. You did well to shove me at it."],
  "arc_cracks": ["This morning I woke at half four for the milking, {player}, and went out in the dark looking for the cows before I remembered. Sorrel found me standing in her orchard with a bucket."],
  "arc_turn": ["Every island I see, {player}, I look at the low side for a long roof. I think I need to start looking at the ground I'm standing on instead."],
  "arc_become": ["Sorrel's orchard is my farm now, as much as anything is. Ja, the ground tips. In Friesland the water was always coming too, and we farmed it anyway."],
  "arc_failed": ["I'm going to stand at the edge of the Acre for a while. Eat without me tonight."],
  "alt_turn": ["I keep working out what the water level would be at home today, {player}. Is that strange? I can't stop doing it."],
  "alt_become": ["The dike at home will need checking after the winter storms. Somebody should be there, and it isn't me."],
  "g_roast_after": ["That was a shambles, all of it, and I like every one of you anyway, and next time we do it properly."],
  "g_after_wipe_after": ["Up slowly, everybody. The herd's all here, and that's the only count that matters."],
  "g_toast_after": ["To all of you, and to the ground under us, even when it tips."],
  "g_crew_after": ["This is my herd now, every one of you. I'd take you all home to Grou if I could."],
  "g_quiet_line_after": ["The fog comes up over the Acre in the mornings now, and the trees come out of it one at a time. It's not the polder, but it's very close."],
  "g_loved_after": ["That's kind of you. Have a pear, there are plenty, and they only fall a little sideways."],
  "g_roast_alt_after": ["That was bad, all of it. At home we'd have done it properly."],
  "g_after_wipe_alt_after": ["Up, everybody, we go again. I'm not discussing it."],
  "g_toast_alt_after": ["To the dike at home. I hope somebody is watching it."],
  "g_crew_alt_after": ["You're a decent party, I suppose. I've herded worse, and better."],
  "g_quiet_line_alt_after": ["The fog in the polder was something. This isn't fog. This is cloud, and it's different."],
  "g_loved_alt_after": ["Ja, thank you. Is it raining at home today, do you think?"],
  "lately_lean": ["Has been propping new trees in the orchard, the young ones, as if he means to see them grown."],
  "lately_lean_alt": ["Has been working out the water level of a country nobody here has seen, every morning, out loud."],
  "lately_set": ["Calls the orchard on the Acre 'home' without noticing he's done it."],
  "lately_set_alt": ["Stands at the low edge of every island in the evenings, facing west."],
  "lately_done": ["Talks about the farm in Grou like a good place he came from, not a place he's going back to."],
  "lately_done_alt": ["Says the dike at home needs him every time it rains, and means it."],
  "lately_failed": ["Has stopped checking the props, and sits on a log at the edge of the Acre for hours."],
  "t_raise": ["A question while the pot boils, and no ducking it: {topic}",
              "One for the fire, everybody, and the Frisian answers last: {topic}"],
  "t_react_warm": ["Ja, {name}, that's an answer I believe, every word."],
  "t_react_laugh": ["Ha, {name}, that's terrible, and I'll be repeating it to the cows."],
  "t_react_tease": ["You'd tell that to a tax inspector, {name}. Now give us the true one."],
  "t_react_same": ["Mine too, {name}, near enough the same, and I'm not even joking."],
  "t_ask_player": ["Now you, {player}. A Frisian is patient, but not forever."],
  "t_guess_player": ["I'd bet a heifer {player} says ten words at most and spends the rest of the night watching the lot of us, still as a heron at a ditch."],
  "topic_miss_most": ["Five o'clock in the milking parlour with the radio on, the cows coming in by themselves in the same order every day, and Anke singing."],
  "topic_first_night": ["Sleeping in the trailer with the two heifers, because they were the only thing here I knew, and they were frightened too."],
  "topic_worst_shift": ["The winter of the foot and mouth, when the vets came and the whole herd down the road had to be killed. We stood on the dike and watched the smoke, and Anke held my arm so hard it bruised."],
  "topic_last_meal": ["Bread and cheese in the cab of the truck at four in the morning, on the way to the market, with coffee from a thermos Anke filled the night before."],
  "topic_useless_skill": ["Reading the water in a ditch. I could tell you if it would rain tomorrow by how still it sat. There are no ditches up here."],
  "topic_here_better": ["Nobody up here asks me to fill in forms for the government about my cows. In thirty years I filled in more forms than I milked cows."],
  "topic_kid_trouble": ["At ten I skated across the frozen polder to the next village and went through the ice by the pumping station. My father hauled me up by my coat and didn't say one word all the way home, which was worse than shouting."],
  "topic_settle_down": ["A long roof with the house at one end and the barn at the other, the cows on one side of the wall and us on the other, and Anke at the kitchen table. That's the whole of it."]
 },
 "history": [
  {"id": "the_stelp", "stage": 0,
   "open": "At home the house and the barn are under one roof, {player}. A stelp, we call it. You can walk from the kitchen to the cows in your socks.",
   "options": [
    {"text": "Doesn't it smell?", "reply": "It smells like money, my father said. Anke said it smelled like my father.", "trust": 2, "impression": "jokes"},
    {"text": "That sounds warm in winter.", "reply": "Very warm indeed, because a hundred and twenty cows is a good heater. You hear them breathing at night through the wall.", "trust": 2, "impression": "listens"},
    {"text": "You miss it.", "reply": "Every morning at half four, ja. The rest of the day less.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "eleven_cities", "stage": 1,
   "open": "In 1997 the ice was thick enough for the Elfstedentocht, {player}. Eleven towns, two hundred kilometres, on skates, in one day. I did it.",
   "options": [
    {"text": "How long did it take you?", "reply": "Eleven hours and some minutes. My toes were black for a week, and I'd do it again tomorrow.", "trust": 2, "impression": "listens"},
    {"text": "That sounds miserable.", "reply": "It was very miserable, and the misery is the proof it was worth doing.", "trust": 2, "impression": "jokes"},
    {"text": "Who were you doing it for?", "reply": "Anke was waiting at the end. We weren't married yet. I proposed that night with no feeling in my feet.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "five_oclock", "stage": 2,
   "open": "The light came at five past five, {player}. I know because the market bell had just gone. At home Anke would have had the first twenty cows on the machines.",
   "options": [
    {"text": "Do you think the farm came through?", "reply": "Things came through, whole farms, I've seen them here. So I look at every island, and that's the truth of it.", "trust": 2, "impression": "truth"},
    {"text": "What was she like?", "reply": "Stubborn, funny, very bad at singing and she sang all day. She could calve a cow by herself at two in the morning and be at church at ten.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about it.", "reply": "Maybe not, but I'm starting to want to, which is new for me.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "I'll say a thing I haven't said to anybody, {player}. I look for a long roof on the low side of every island. Our farm, and Anke in it. I've never once seen it, and I keep looking.",
             "options": [
              {"text": "Then we'll look together.", "reply": "Ja, two pairs of eyes see more of an island than one. Thank you for that.", "trust": 3},
              {"text": "Whatever you find, you won't find it alone.", "reply": "A man doesn't forget a sentence like that, and I won't.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. My father said you only hold land a while against the water, {player}. I'll hold whatever you need held, while there's breath in me.",
            "options": [
             {"text": "And I'll hold the ground under you.", "reply": "Then nobody falls off, which is how a dike works, one stone holding the next.", "trust": 3},
             {"text": "Promise me that.", "reply": "You won't need to. A Frisian says a thing once.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel between us, {player}, an old farmer hasn't the patience for it. Shake my hand, and it's finished?",
                 "options": [
                  {"text": "It's finished.", "reply": "Then help me with these props, and we never mention it again.", "trust": 3},
                  {"text": "Only if you buy the beer.", "reply": "Ja, fine, one beer. A small one.", "trust": 3}
                 ]}
 }
}
