# -*- coding: utf-8 -*-
"""Sione Taufa (sione_tideweaver): Waves 2 and 3, his group lines and voice sheet. The Tideweaver recruits, 21 Dec 2026."""
RID = "sione_tideweaver"

VOICE = """# Sione Taufa: voice sheet

From his record (tools/writing/tideweaver_recruits.py) and his Wave 2 and Wave 3 lines. Southshore, on the quay beside
Netmender Rose Abernathy, carrying nets and leading a Sunday choir of six fishermen and a dwarf. Profile:
docs/recruits/sione_taufa.md.

- **Rhythm:** big, warm, booming, unhurried. He laughs in the middle of sentences, calls everybody "my friend", and
  goes soft and quiet only about Losana and his children. Not Karmenu (a Maltese fisherman, storyteller) or Hector (a
  Mexican luchador, showman): Sione is a gentle giant, a front-row forward who sings tenor in church.
- **Words, across his whole life:**
  - The whales and the water: humpbacks from July to October, the mother and calf in the lee of the island, the song
    you hear through your chest, Swallows Cave, the reef, the boat Mohe Fiefia, snorkels and fins. About a third.
  - Rugby: the front row, the scrum, binding on, the loosehead and tighthead, the haka-like sipi tau before a match,
    the village club, Saturday games and Sunday bruises.
  - Home: Neiafu, Sunday church in white with a ta'ovala round the waist, the choir in four parts, umu (an earth oven)
    on Sunday, lu pulu (corned beef in taro leaves), his mother, three children, Losana at the wheel.
  - Tongan, lightly: "Malo e lelei" (hello), "malo" (thanks), "'ofa atu" (love to you), "tau" (let's). ASCII only.
    Never phonetic dialect.
- **Humour:** big, physical, self-mocking about his size and his appetite, never cruel.
- **To a group:** "my friends", "family" once he loves you, never "guys".
- **Never:** eats before everybody else is served; misses a Sunday hymn; raises his hand to anyone who isn't attacking.
- **Instead of talking:** hums a hymn under his breath, or lifts something heavy that nobody asked him to lift.
- **Arc: belonging** (Losana and the six from the Mohe Fiefia found on the Western Strand, and Southshore's chapel gets
  a Tongan choir). **Alt: homesick** (the whales are calving at home, and he isn't there).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "Southshore",
  "dials": {"warmth": 1.6, "nerve": 1.5, "pride": 0.9, "restless": 0.8},
  "likes": ["full_party", "boss"],
  "dislikes": ["grinding", "quest_abandoned"],
  "stages": {
   "stranger": "Malo e lelei, my friend, come in out of the wind! Sione Taufa, from Tonga, and there's fish on the fire if you're hungry.",
   "acquaintance": "In Vava'u the humpbacks come every winter to have their babies in our warm water, and I take people out to swim beside them. You hear the male singing through your whole chest, like a church organ under the sea.",
   "companion": "I was in the water with a mother and her calf, six swimmers behind me, and Losana at the wheel of our boat. Then the sea went white, and I came up in this harbour holding a Dutch lady who was screaming in my ear.",
   "friend": "Losana is the best skipper in Vava'u, my friend, everybody says so, even the men. If she came through, she came through with the boat and all six of them, and she's keeping them alive somewhere. I sing at the water every night so she can find me.",
   "sworn": "In Tonga, when the whole village sings, you can't hear any one voice, only the village. You're in my village now, and your voice is in it, and I'm afraid that's for life."
  },
  "moments": [
   {
    "id": "the_pendant",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's sitting on the end of the quay with his feet in the water, holding a pendant carved like a whale's tail, humming something slow in four parts by himself.",
    "options": [
     {"text": "That's beautiful work.", "trust": 2,
      "reply": "Losana's uncle carved it from an old whale bone that washed up on our beach, and she gave it to me in the church the day we married. I've never taken it off, not even for rugby, and the referees have tried."},
     {"text": "What are you singing?", "trust": 12,
      "reply": "The hymn she always leads, the women's part. If I sing it loud enough over the water every night, maybe it reaches her. It's silly, I know, but I'm a big man and I can be silly if I want."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's on his feet before anyone else, lifting people up one at a time by their elbows and setting them on their feet like children after a fall.",
    "line": "Up, up, up, my friends, everybody up. In the front row you get knocked down fifty times a game and you get up fifty-one.",
    "options": [
     {"text": "You're bleeding, Sione.", "trust": 8, "mood": 4,
      "reply": "This little cut is nothing, my teammates gave me worse on Saturdays. You first, my friend, then me."},
     {"text": "Fifty-one?", "trust": 2, "mood": 2,
      "reply": "The last one's for the walk to the clubhouse after, and that's the hardest one. Come on, up you get."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "My friends, we've walked round this same field so many times the cows are bored of us. Somewhere new, please?",
   "leaving_good": "A good day, everybody fed and nobody broken. I'll go back to Rose's quay for a little while and carry some nets.",
   "leaving_bored": "Round and round like a training drill with no match at the end. I'll be on the quay at Southshore when there's a real game.",
   "after_wipe": "Everybody up, one at a time, and I'll lift the ones who can't.",
   "wipe_warning": "That's two times we've gone down the same way, my friends. A third time and I'm calling the match off.",
   "wipe_leave": "Three times, and even a prop knows when to walk off the pitch. I'm going back to Southshore to rest.",
   "zone_warning": "This place is too big for us yet, my friends, like the under-twelves playing the national side. Let's grow first.",
   "zone_leave": "I'm going back to the quay before this place flattens all of us. Come with me, Rose makes a good stew.",
   "gear_refuse": "Malo, but I can't even get my arm in that. Have you seen the size of me?",
   "gear_taken": "Take it, take it, my friend. I played a whole season in boots with no laces.",
   "gear_short": "This is like wearing a tea towel into a scrum. Something thicker, please, for the big man?",
   "gear_upgrade": "Oh, now this fits! Look at that, the big man has proper armour, take my picture.",
   "back": "There you are! Come here, my friend, I was getting worried and I'm a terrible worrier.",
   "send_word": "Sione has sent word from Southshore. The nets are carried, the choir's practised, and he's ready to go.",
   "walkout_talk": "I walked off on the crew, and I'm ashamed of it. Come and sit on the quay and I'll tell you the whole thing.",
   "neglect": "I waited so long the Sunday choir learned a second hymn. The dwarf still sings the first one over it.",
   "asked_to_stay": "One more day, for you, and then Rose needs her nets carried.",
   "on_break": "Sione is carrying nets on the Southshore quay for Netmender Rose Abernathy. He'll be ready again in a few days.",
   "mail_yes": "Your letter came and I read it out loud to the whole quay, sorry. I'll be in {town} in a few days, and I'll bring Rose's stew if it survives me.",
   "mail_later": "Not yet, my friend, the choir has a wedding on Sunday and I promised. Write me again next week.",
   "mail_see_me": "That one's for saying to my face, so come down to the quay and say it there.",
   "quest_abandoned": "We just walked off? You don't leave the pitch at half time, my friend, not when people are counting on you."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Food first, my friends, then we find the church, then I'll tell you if this town's any good.", "kind": "open"},
   {"text": "And if there's no church, I'll start one on the steps of the inn.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Full time, and everybody walked off the pitch on their own feet! That's a win, my friends.", "kind": "open"}],
  "boss_down": [{"text": "Down it goes, like a winger who forgot to look up!", "kind": "reply"}],
  "close_call": [{"text": "Everybody behind me, now, behind the big man!", "kind": "open"}],
  "zone_arrive": [{"text": "New ground, my friends. Stay close to me and let me go first, I'm the biggest door you've got.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "talker", "humour": "joker", "manner": "gentle", "pace": "steady",
  "is": ["host", "sporty", "pious", "musician"],
  "likes": ["funny", "young", "honest", "loud"],
  "dislikes": ["cynic", "posh"],
  "tags": ["faith", "sport", "music", "animals"],
  "warm_to": ["rhodri_knight", "oliver_suncleric", "yiannis_paladin", "beau_druid"],
  "wary_of": ["enzo_cultist"],
  "spar": ["iker_guardian"]
 },
 "lines": {
  "meet": "Sione Taufa, from Vava'u in the Kingdom of Tonga, whale guide, rugby prop, and tenor in the second row of the church choir.",
  "meet_neighbour": "Next door to the big man, and singing in the bath every night! Not well, my friend, but with feeling, and I respect that.",
  "ask_home": "Islands, or mountains, or one of those big cities with no sky, my friend? Where's your village?",
  "ask_work": "Tell me your trade, before all this. Were you a builder? You've got builder's shoulders.",
  "answer_home": "Vava'u, in the north of Tonga, sixty little islands in water so blue you think somebody's painted it, and whales every winter.",
  "answer_work": "I took tourists out to swim with the humpbacks, July to October, and played prop every Saturday, and fixed engines when nobody was looking.",
  "chat_food": "On Sunday my mother makes an umu, a big oven dug into the ground, pork and taro and lu pulu wrapped in leaves, and it cooks all through church. You come out of the service and the whole village smells like heaven.",
  "chat_sleep": "At home the roosters wake you at four and the church bell at six. Here it's only the gulls, and the gulls have no manners.",
  "chat_missing": "My three children on the church steps on Sunday in their white clothes, pretending to be good, and Losana pretending to believe them.",
  "chat_here": "The sea went white and I came up in Southshore harbour holding a Dutch lady over my head like a prize. She's very kind, but she's never forgiven me.",
  "tease_quiet": "Quiet as a sleeping whale, {name}. I could swim right up beside you and you'd never twitch.",
  "tease_talker": "{name}, you've got more words than my mother at a funeral, and she can do two hours.",
  "tease_careful": "{name}, you'd be a lovely hooker, my friend, you check every line-out twice.",
  "tease_bold": "Straight in every time, {name}! In the front row we'd call you a hero and then we'd call you a doctor.",
  "tease_any": "{name}, you run like a winger who's seen a prop coming. Fast, and screaming a little.",
  "tease_back": "Ha, {name}, I'm stealing that one for the clubhouse!",
  "take_it_kindly": "My mother says far worse with a smile on her face, {name}, and she's half my size.",
  "bristle": "Not about Losana, {name}, please. Say what you like about me, but not about her.",
  "needle_quiet": "Speak up, my friend, please. A quiet scrum is a scrum about to collapse.",
  "needle_talker": "A little less, please, the whales would swim away from all that noise.",
  "needle_careful": "It's checked, my friend, it's checked three times, and the referee is waiting.",
  "needle_bold": "Easy, easy, wait for the ball to come out before you go.",
  "needle_any": "Enough now, please, it's like a splinter in the big man's hand.",
  "bite_back": "I stand in front and take the hits all day long, and nobody ever says malo to the big man.",
  "hurt": "Oof, that one landed, my friend. I'll be out on the quay for a while.",
  "laugh_off": "I've been laughed at by a whole stadium for losing my shorts in a scrum, so go on, laugh.",
  "apologise": "I came in too hard there, and I'm sorry. Big man, big voice, small brain sometimes.",
  "double_down": "No, my friend, every word stays where I put it. On a team you say the hard thing out loud.",
  "confide": "{name}, the morning the sea went white, I was in the water and Losana was on the boat. I've been on the wrong side of her before, in arguments, but never this far, and I don't like it.",
  "listen": "Here, {name}, the quay has room for two, even if one of them is me. Talk, I'll be quiet, I promise.",
  "look_out": "{name}, behind you, get down!",
  "accept": "Malo 'aupito, {name}, thank you very much, from the bottom of my big heart.",
  "deflect": "This little cut, {name}? Training on a Tuesday is rougher. Go and see to somebody small.",
  "check_in": "{name}, you've been very quiet since the fight, quieter than a church at midnight. Come and tell the big man.",
  "blame": "Someone broke early before the ball was out of the scrum, and the whole team paid for it.",
  "thank": "That was coming straight for me and I never saw it. Malo, my friend, you saved the big man, and that's not easy.",
  "brush_off": "Anybody on the team would do it, and you'd do it for me tomorrow. Back to work.",
  "worry": "Shh, {name}, shh, breathe with me, slow and deep like a whale coming up. I've got you, you're safe.",
  "handed_down": "You found it first, my friend, so it's yours. That's fair in any village.",
  "hand_fine": "It's yours, my friend, there's always more at the next stop.",
  "hand_sulk": "Empty hands for the big man again. Fine, I'll go and find a second supper.",
  "turn_friendly": "You're good people, {name}. Come and sing with the choir on Sunday, even if you can't sing.",
  "turn_friends": "In Tonga we'd call you kainga, {name}, family. You'll get fed at every house in the village.",
  "turn_grating": "We bump like two props in the wrong scrum. I'll still bind on beside you.",
  "turn_rivals": "You go down, the big man still picks you up, because that's the rule of the team. Don't expect a hug.",
  "make_up": "This fighting's heavy and I'm tired of carrying it, and I carry everything. Tonight we share a plate and it's over.",
  "defend": "Enough about {name}, my friend. They took the hits today beside me, and I felt every one of them.",
  "friend_left": "The team's crooked these days. I keep looking for {name} in the line-out.",
  "friend_back": "Malo e lelei, {name}, home again! Come here, come here, let the big man squeeze you.",
  "common_faith": "You bow your head before you eat, I've seen it. Which church did you grow up in, my friend?",
  "common_sport": "You warm up like a player, I can always tell. What did you play, and which position?",
  "common_music": "You hum when you think nobody's listening, and you're in tune. Did you sing in a choir back home?",
  "common_animals": "Animals come right up to you, every time. What did you work with, my friend, horses, dogs, whales?"
 }
}

GROUP = {
 "voice": "sione_tideweaver.voice.md",
 "arc": {"shape": "belonging", "alt": "homesick"},
 "lines": {
  "g_roast": ["My friends, that was the worst performance since our club's second fifteen lost to a team of schoolteachers by sixty points.",
              "That was a scrum with everybody pushing in a different direction, family, and the ball rolled off into the sea."],
  "g_fire_back": ["Go on, my mother says worse to me after church, and she says it in front of the minister.",
                  "Is that it? The old men outside the clubhouse in Neiafu would eat you for breakfast with their tea."],
  "g_pile_on": ["Ha, that's true, my friend, I'm sorry, it's so true!",
                "And they missed the best part, please, tell everybody the ending."],
  "g_peacemake": ["Both of you, stop, please. A team that fights itself loses to anybody."],
  "g_take_side": ["Listen to {name}, my friends, that's the right play, and I'd tell the coach so."],
  "g_left_out": ["Carry on without me, I've a hymn to hum to myself."],
  "g_include": ["Come, {name}, squeeze in next to the big man, I make very good shade."],
  "g_bad_plan": ["That way's like kicking the ball straight to their fullback, my friends. We'll get run over."],
  "g_plan_yes": ["Yes, a good plan, with a try at the end of it, so tau, let's go!"],
  "g_plan_no": ["No, no, my friends, not that way. I'd not send the under-twelves out in that."],
  "g_hype": ["Full time and everybody's standing! Malo, family, malo!"],
  "g_toast": ["To all of us safe by the fire, and to every soul still out on the water, 'ofa atu."],
  "g_cheers": ["To the team, every one of you, the backs and the forwards both."],
  "g_quiet_line": ["When the mother humpback sleeps, she hangs in the water like a cathedral with her calf under her chin, and if you float very still she lets you stay."],
  "g_after_wipe": ["Everybody up, slowly, and the big man lifts anybody who can't."],
  "g_crew": ["This is a good team, my friends, better than my club, and my club won the islands cup three times. I'd scrum down with any of you."],
  "g_exasperated": ["Ai, not this again. Give the big man something heavy to carry so he keeps his mouth shut."],
  "g_love_sharp": ["{name} sees the gap before it opens. A good fly-half has that, and you can't teach it."],
  "g_love_kind": ["{name} feeds everybody before they eat themselves. My mother would take them home to Neiafu."],
  "g_love_funny": ["Even in the rain, {name} has the big man laughing. God gave them that, I'm sure of it."],
  "g_love_brave": ["{name} runs at the big ones without blinking. I'd put them in my front row any day."],
  "g_love_steady": ["{name} never wobbles, even when the scrum goes sideways. That's what you build a team on."],
  "g_love_clever": ["{name} reads the whole game like a coach on the sideline. I just push."],
  "g_love_honest": ["{name} tells me when I'm being a fool. Losana does that, and I miss it."],
  "g_love_quiet": ["{name} can be quiet beside the sea like a resting whale. I find that very peaceful."],
  "g_love_fierce": ["{name} tackles like a loosehead with something to prove. I wouldn't want to play against them."],
  "g_love_warm": ["When {name} sits with us, the evening turns into a Sunday after the umu. Please keep it up."],
  "g_loved": ["Stop, stop, you'll make the big man cry, and I cry very loudly.",
              "Malo, family, that goes right in my heart next to Losana."],
  "g_hate_sharp": ["{name} says the cutting thing and laughs. In my village the aunties would have words."],
  "g_hate_kind": ["{name} would give away the whole umu and leave the cooks with nothing."],
  "g_hate_funny": ["Somebody's down hurt and {name} is making jokes. On my team you laugh in the clubhouse after."],
  "g_hate_brave": ["{name} runs at trouble with their head down and their eyes shut. I've carried players like that off the pitch."],
  "g_hate_steady": ["{name} is still tying their boots when the final whistle goes."],
  "g_hate_clever": ["{name} explains everything, even the things I already know, like I'm a big dumb prop. I am, but still."],
  "g_hate_honest": ["{name} says the hard true thing right in the middle of the hymn. Wait for the amen, please."],
  "g_hate_quiet": ["{name} saw the danger and kept quiet. On the pitch we shout, so everybody knows."],
  "g_hate_fierce": ["In a fight {name} forgets there's a referee, and the whole team gets sent off for it."],
  "g_hate_warm": ["{name} fusses round everybody like a church aunty with a plate. Let the people breathe."],
  "g_respect": ["You and me, {name}, we don't bind well, everybody knows it. Still, you never leave the field early, and I'll say that in any clubhouse."],
  "g_call_out": ["{name}, you broke from the line with no support. Somebody nearly got hurt chasing after you."],
  "g_stung": ["Ah, {name}, that one got the big man."],
  "g_concede": ["The big man was wrong and {name} was right. Tell the minister, he'll want to know."],
  "g_nod": ["Beautiful, {name}, a clean tackle."],
  "g_callback_save": ["{name} pulled the big man out of that one, and I'm not easy to pull. I'll remember it till I'm old."],
  "g_callback_clutch": ["{name} held off the whole lot of them in there while we got up. They eat first at my umu, forever."],
  "g_callback_callout": ["{name} once called the big man stupid in front of the whole team, and I sulked, and I was, and they were right."],
  "g_former_rivals": ["{name} and I used to push against each other like two props who hate the referee. Today I'd bind on next to them in a final."],
  "g_changed": ["I sing at the fire with you now, not just at the water. That's new, and I like it."],
  "g_unguarded": ["The first time I took Losana out to see the whales, she was so scared she held my hand the whole swim. Now she drives the boat and shouts at me if I'm late back.",
                  "My son is eleven and he wants to play on the wing, not in the front row, and he thinks I'll be angry. I'm not angry, I'm proud, but I haven't told him yet, and now I can't."],
  "g_clipped": ["It's nothing, my friend. Pass me that net."],
  "g_noticed_open": ["Sione has stopped singing at the water at night and started singing with the crew instead. Nobody's asked why, and he sings louder every evening."],
  "arg_ask": ["Two ways to play this, {player}, and I can't decide, so you be captain.",
              "Captain's call, {player}. The big man will push wherever you point."],
  "arg_backed_me": ["Malo, {player}, that's the play I'd have called too."],
  "arg_backed_them": ["Their play, then, {player}. I'll push for it anyway, that's the job."],
  "arg_stayed_out": ["You stayed out of that ruck, {player}. Smart, and the big man noticed."],
  "arg_always_their_side": ["{name}'s play one more time, {player}? The big man keeps score, I'm a rugby man."],
  "arg_wallflower": ["If nobody's calling it, the big man calls it, and nobody argues with the big man."],
  "arg_reject": ["No, {player}, I'm sorry, not that way. I'll push almost anywhere, but not there."],
  "arg_grumble": ["We'll try their way, then. If I'm right you owe the big man a second plate."],
  "arg_settled": ["Good, it's called, now back to work, everybody."],
  "seen_listens": ["{player} listens to the whole team before calling the play. That's a good captain."],
  "seen_truth": ["{player} tells you the score even when you're losing. I like that in a captain."],
  "seen_jokes": ["{player} makes a frightened team laugh in the changing room. That's half the game."],
  "seen_stays_out": ["{player} never gets in the ruck when we argue. Sometimes the captain has to, though."],
  "seen_biased": ["On this team some get {player}'s best passes and some don't, and everybody can count."],
  "seen_harsh": ["{player} drives the team very hard. Some players grow, and some break."],
  "seed_right": ["That was a good call in there, {player}. The big man has thought of nothing else all afternoon."],
  "seed_remember": ["A thing you said this morning is still ringing in me, {player}, like a church bell."],
  "seed_wrong": ["Wrong call, {player}, I'm sorry. God was kind to us, and God's not a game plan."],
  "talk_aftermath_near_death": ["Feel this, {player}, my big heart is pounding like the lali drum before church. Sit with me, please, just for a minute."],
  "talk_aftermath_wipe": ["We got flattened, my friend. Help me look at the tape and see where we went wrong."],
  "talk_aftermath_blame_self": ["That one's on the big man, {player}. I didn't hold the line."],
  "talk_aftermath_first_clear": ["We did it, all of us standing! At home we'd dig an umu and eat till Tuesday."],
  "talk_development": ["Have you got a little time for the big man, {player}? I've a thing in my head going round like a hymn."],
  "talk_relationship_hard_on": ["Gentler with {name}, please, {player}. You've been tackling them high and late, and they've done nothing."],
  "talk_relationship_likes_me": ["Every night {name} sits beside the big man, {player}. Probably it's for the shade."],
  "talk_relationship_respect_hate": ["{name} gets on my nerves, {player}, and if they went down I'd still be the first one to pick them up. Explain that one to the big man, ah?"],
  "talk_relationship_acting_off": ["{name}'s not themselves today, {player}. Grey and quiet, like the sea before a cyclone."],
  "talk_confrontation_favour": ["Every good thing we find ends in {name}'s bag, {player}, and the whole team sees it."],
  "talk_confrontation_dislike": ["{name} gets under your skin, {player}, and it shows like a prop in a ballet."],
  "talk_confrontation_risks": ["You run into everything too fast, {player}, and I've carried men off the pitch who did that."],
  "talk_confrontation_wrong": ["{player}, I think you've read {name} wrong, and a friend tells you so, even a big clumsy one."],
  "talk_confrontation_trust": ["Do you trust the big man to hold the line, {player}? Tell me true before the match."],
  "talk_confrontation_decided": ["So that's how you see {name}, {player}. Let's pray you're right."],
  "talk_lands_aftermath": ["Malo, {player}, that warms me like my mother's umu on a Sunday."],
  "talk_lands_development": ["The big man is taking advice. Losana will want this written in the church book."],
  "talk_lands_relationship": ["You understand {name} better than the big man does, {player}. After supper the big man will listen to them properly."],
  "talk_lands_confrontation": ["Yes, I hear you, and tomorrow we both play better."],
  "talk_shrug_aftermath": ["Perhaps, perhaps not, and God will tell me in the morning."],
  "talk_shrug_development": ["Who knows, my friend. The tide decides a lot of things."],
  "talk_shrug_relationship": ["Maybe, but {name} hides their heart deep, like a whale under the boat."],
  "talk_shrug_confrontation": ["Then the pitch will tell us, it always does."],
  "talk_stings_aftermath": ["That's heavy even for the big man. I'll be out on the quay a while."],
  "talk_stings_development": ["Ah, that hurts to hear, which tells me you mean it."],
  "talk_stings_relationship": ["That's not fair to {name} and not fair to me, and I'd like it to go in the sea, please."],
  "talk_stings_confrontation": ["That went right through the big man, {player}. Give me till the morning."],
  "talk_door_closed": ["Not tonight, my friend, please. My head's out on the water."],
  "talk_re_aftermath_comfort": ["Malo, {player}, that was kind, and the big man needed kind today."],
  "talk_re_aftermath_honest": ["Yes, true, and it's easier to swallow from a friend."],
  "talk_re_aftermath_joke": ["Ha, that's awful, my friend, and I'm laughing like a fool!"],
  "talk_re_aftermath_listen": ["You let the big man go on and on, and you never once looked for the door. Malo for that."],
  "talk_re_aftermath_tough": ["Yes, a hard day, and tomorrow we play again."],
  "talk_re_clear_comfort": ["A beautiful day, and the whole team came home."],
  "talk_re_clear_honest": ["Good game, though back there God carried us once, and He doesn't play every Saturday."],
  "talk_re_clear_joke": ["For that the big man will cook, and you'll all regret it, there'll be so much."],
  "talk_re_clear_listen": ["Malo for letting me talk. A win makes the big man's mouth run."],
  "talk_re_clear_tough": ["Enough singing, family, there's training in the morning."],
  "talk_re_confrontation_comfort": ["That's good of you, {player}, it goes in the big man's heart."],
  "talk_re_confrontation_honest": ["That's straight talk, and on the pitch it's the only kind that works."],
  "talk_re_confrontation_joke": ["Only you would joke at the bottom of a collapsed scrum. Okay, we leave it."],
  "talk_re_confrontation_listen": ["You heard the whole thing, and for the big man that's the end of it."],
  "talk_re_confrontation_tough": ["Okay, it's out now, and it stays on the pitch."],
  "talk_re_development_comfort": ["Malo, I'll keep that with Losana's pendant."],
  "talk_re_development_honest": ["True, my friend, and somebody needed to tell the big man."],
  "talk_re_development_joke": ["Ha, my son says that, and he's eleven, so maybe you're both right!"],
  "talk_re_development_listen": ["You let the big man ramble and never looked away. That means a lot to me."],
  "talk_re_development_tough": ["Less worrying, more pushing, yes. My coach shouted that every Saturday."],
  "talk_re_relationship_comfort": ["Perhaps the big man landed on {name} like a prop on a little winger. I'll go softer."],
  "talk_re_relationship_honest": ["Yes, that's {name} all over, and I don't like it."],
  "talk_re_relationship_joke": ["Ha, put {name} and me in the front row for one training session and we'd both be too tired to argue."],
  "talk_re_relationship_listen": ["Malo for letting the big man grumble about {name}. My chest is lighter."],
  "talk_re_relationship_tough": ["Okay, okay, tonight {name} and I shake hands like players. Malo for the push."],
  "arc_cracks": ["A Southshore fisherman says he hears women singing at night from the Western Strand, {player}, in four parts, a hymn he's never heard. I didn't sleep at all after he told me."],
  "arc_turn": ["It's our hymn, {player}, the one Losana leads. I sang the men's part back across the water last night, and somebody out there stopped, and then started again louder."],
  "arc_become": ["She's here, {player}, she's really here, and all six of them with her, singing in Sister Agatha's chapel on a Sunday. I've got my whole village back, and my team as well, and the big man is too full of happiness to fit through the door."],
  "arc_failed": ["No more about the singing, my friend, I can't. Please, leave it."],
  "alt_turn": ["The whales are calving at home now, {player}, I counted the weeks. My children are watching from the cliffs without me."],
  "alt_become": ["I'll stay at the quay a while and sing at the water. Go on without me, family, I'll be here."],
  "g_roast_after": ["That was a mess, my friends, and I love every one of you, and Losana would have shouted at all of us."],
  "g_after_wipe_after": ["Everybody up and everybody here, and that's a win whatever the score."],
  "g_toast_after": ["To Losana, who found a church in a strange land and filled it, and to everybody you're missing. Say their names, family."],
  "g_crew_after": ["You're my village now, all of you, and Losana agrees, and Losana is never wrong."],
  "g_quiet_line_after": ["Losana has allowed me the team, on one condition, the chapel every Sunday in a clean shirt. So that's my life now, Saturdays with you and Sundays with God and my wife."],
  "g_loved_after": ["Malo, my family, malo. Sit, sit, there's food, Losana cooked, and she cooks better than me."],
  "g_roast_alt_after": ["Bad, all of it. My old coach would have made us run till morning."],
  "g_after_wipe_alt_after": ["Up, and back to it, and nobody talks about it."],
  "g_toast_alt_after": ["To Vava'u, and the whales, and the children on the cliffs."],
  "g_crew_alt_after": ["You'll do as a team, I suppose. My under-twelves were worse."],
  "g_quiet_line_alt_after": ["The whale season's nearly over at home by now, if I've counted right. My boy will be watching from the cliffs without me."],
  "g_loved_alt_after": ["Yes, yes, malo. Where did I leave Rose's nets?"],
  "lately_lean": ["Hums hymns with the crew instead of at the water, and laughs louder every night."],
  "lately_lean_alt": ["Sits on the quay at night singing the women's part of a hymn to nobody."],
  "lately_set": ["Goes to Sister Agatha's chapel every Sunday in a clean shirt and comes back grinning."],
  "lately_set_alt": ["Counts the weeks of the whale season out loud at every meal."],
  "lately_done": ["Has taught the whole crew one hymn in four parts, and conducts it with a spoon."],
  "lately_done_alt": ["Stays at the Southshore quay for days, singing at the water."],
  "lately_failed": ["Has stopped singing altogether, and nobody can get a hymn out of him."],
  "t_raise": ["Okay, family, a question for the fire, and the big man goes last: {topic}",
              "Here's one, and everybody answers, even the shy ones, the big man's watching: {topic}"],
  "t_react_warm": ["Oh, {name}, the big man will keep that answer in his heart."],
  "t_react_laugh": ["Ha, {name}, the clubhouse would love that one!"],
  "t_react_tease": ["Come off it, {name}, that's the one for the minister. Now the true one."],
  "t_react_same": ["{name}, you've taken the big man's answer right out of his mouth."],
  "t_ask_player": ["Your turn, {player}, and take your time, the fire's warm."],
  "t_guess_player": ["I bet my pendant {player} gives a gentle answer and then goes red."],
  "topic_miss_most": ["Sunday at home, the church full of white clothes, the choir in four parts so loud the windows hum, and the umu waiting when we come out."],
  "topic_first_night": ["I slept on Rose's quay under a fishing net, singing the women's part of our hymn at the water so Losana could hear it."],
  "topic_worst_shift": ["A swimmer panicked beside a forty-tonne whale, and I had to swim between them and hold her still while the mother decided whether I was a problem. She decided I wasn't, praise God."],
  "topic_last_meal": ["Two cold taro and a can of corned beef on the boat at six in the morning, shared with Losana, who stole the best bit."],
  "topic_useless_skill": ["I can hold my breath three minutes and hear a humpback singing from a mile away through the hull. Here there's no whales to listen to."],
  "topic_here_better": ["No mother in this whole world has asked the big man to hold her baby for a photo. At home it's every Sunday."],
  "topic_kid_trouble": ["At ten I swam out to the reef at night to see the glowing plankton and came back covered in it, shining, and my mother thought I was a ghost and hit me with a broom."],
  "topic_settle_down": ["A house with a big table for everybody, a boat at the bottom of the garden, my children running in and out, and Losana in charge of all of it."]
 },
 "history": [
  {"id": "the_whales", "stage": 0,
   "open": "Every July the humpbacks come up from Antarctica to Vava'u to have their babies in the warm water, {player}, and every July I take people out to float beside them.",
   "options": [
    {"text": "Aren't they dangerous?", "reply": "Forty tonnes, and gentler than my grandmother. The mothers are careful, they only get cross if you're rude to the baby.", "trust": 2, "impression": "listens"},
    {"text": "You float next to a whale?", "reply": "And it looks at you with an eye as big as your fist, and you feel very small and very lucky. Even me, and I'm not small.", "trust": 2, "impression": "jokes"},
    {"text": "You love it.", "reply": "More than rugby, my friend, and don't tell my club I said so.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "losana", "stage": 1,
   "open": "Losana runs our boat, the Mohe Fiefia, {player}, which means Happy Sleep, because it rocks the tourists to sleep on the way home. She's the boss, and I'm the muscle.",
   "options": [
    {"text": "How did you meet?", "reply": "In the church choir. She was in the front row with the women and I was at the back with the tenors, and I sang so loud trying to impress her that the minister asked me to sit down.", "trust": 2, "impression": "listens"},
    {"text": "She sounds like the boss of you.", "reply": "Of me, of the boat, of the children, of the choir, and on Sundays of the minister too.", "trust": 2, "impression": "jokes"},
    {"text": "She was on the boat that morning.", "reply": "At the wheel, keeping it steady while I was in the water. The last thing I saw before the white was her waving me back.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_children", "stage": 2,
   "open": "We've three children, {player}, eleven and eight and five, at home with my mother. They'll be on the cliffs watching for whales, and watching for the boat.",
   "options": [
    {"text": "They're safe with your mother.", "reply": "Safer than with me, she says, and she's right. She'll be feeding them till they can't move.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about them.", "reply": "The eldest wants to play wing, the middle one sings like an angel, and the little one bites. All three are perfect.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to say more.", "reply": "No, I want to, my friend. Saying their names out loud is like holding them for a second.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "This I don't tell anybody, {player}. Every night I sing the women's part of our hymn at the water, because Losana leads that part, and if she's anywhere near she'll answer.",
             "options": [
              {"text": "Then we'll listen for her together.", "reply": "Malo, my friend. Two pairs of big ears are better than one.", "trust": 3},
              {"text": "If she's out there, we'll find her.", "reply": "Ah, now the big man is crying on the quay. Give me a minute, please.", "trust": 3}
             ]},
  "sworn": {"open": "We're sworn now, you and me, {player}. In Tonga that means you're kainga, family, and you eat at my table and sit in my pew forever.",
            "options": [
             {"text": "I'll save you a seat too.", "reply": "Make it a big one, my friend, you know the size of me.", "trust": 3},
             {"text": "Forever's a long time.", "reply": "In my family forever is just the beginning. Ask my mother.", "trust": 3}
            ]},
  "reconciled": {"open": "We've been pushing against each other like a stuck scrum, {player}, and the big man is worn out. Shall we shake on it and be done?",
                 "options": [
                  {"text": "It's finished.", "reply": "Good, that's very good. Now come and eat, there's always food when the big man's happy.", "trust": 3},
                  {"text": "Only if you cook.", "reply": "Find me a pig and a hole in the ground and I'll make you an umu that feeds the whole crew for three days.", "trust": 3}
                 ]}
 }
}
