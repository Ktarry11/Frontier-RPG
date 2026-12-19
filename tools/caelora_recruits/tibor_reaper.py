# -*- coding: utf-8 -*-
"""Tibor Hudak (tibor_reaper): Waves 2 and 3, his group lines and voice sheet. The Caelora route, 18 Dec 2026."""
RID = "tibor_reaper"

VOICE = """# Tibor Hudak: voice sheet

From his record (tools/writing/caelora_recruits.py) and his Wave 2 and Wave 3 lines. The Rootdark, at the mouth of the
Warrens by Scout Ferra Quill, propping the Hangfolk's tunnels. Profile: docs/recruits/tibor_hudak.md.

- **Rhythm:** slow, formal and grave, an old-fashioned courtesy, complete sentences with the weight of a timber in
  each. A miner's superstitions said as plain fact. Dry humour so quiet you could miss it. Not Mathieu (a Sudbury crew
  boss, blunt and modern) or Ramiro (a devout Andean miner): Tibor is a restorer of medieval silver shafts, and he
  speaks about the dead men who dug them as colleagues.
- **Words, across his whole life:**
  - The mines: Banska Stiavnica, silver and gold, shafts five hundred years old, timbering, the shift bell (the
    klopacka, a wooden board struck with a mallet), "Zdar Boh" (God give luck, the miners' greeting), the tajchy (the
    old mining lakes), the Permonik (the little mine spirit you leave bread for). About a third.
  - His crew: Rudo, thirty years his partner, and Peter, twenty-four, the apprentice who whistled underground.
  - Home: his wife Eva, the house on the slope above the town, bryndzove halusky, slivovica at Christmas, the
    Salamander festival in September when the whole town walks in miners' uniform.
  - Slovak, lightly: "Zdar Boh", "no" (well), "dobre" (good). ASCII only. Never phonetic dialect.
- **Humour:** bone dry and rare, usually about the young.
- **To a group:** "my friends", "the shift", never "guys".
- **Never:** whistles underground or lets anyone else; leaves a timber unchecked; says Rudo and Peter are dead, until his
  arc lets him.
- **Instead of talking:** taps a timber and listens, sets out bread for the Permonik.
- **Arc: let_go** (rings the shift bell for his crew at last). **Alt: slide** (goes back down the Warrens alone, every
  night, looking for two men who aren't there).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "The Rootdark",
  "dials": {"warmth": 1.1, "nerve": 1.4, "pride": 1.2, "restless": 0.5},
  "likes": ["dungeon", "quest"],
  "dislikes": ["quest_abandoned", "new_ground"],
  "stages": {
   "stranger": "Zdar Boh, traveller. I'm Tibor, and I prop the tunnels here so the Hangfolk can walk them. Please don't whistle near the Warrens, it's bad luck.",
   "acquaintance": "Banska Stiavnica, in Slovakia, a mining town in an old volcano. Silver and gold for eight hundred years, and I spent thirty of them restoring the shafts the old miners left.",
   "companion": "That morning I was eighty metres down in the Glanzenberg adit with Rudo and young Peter, checking the timbering for the tourists. I went up the ladder for a measuring tape. When I came back down the ladder, the shaft wasn't there, and neither were they.",
   "friend": "Thirty years Rudo and I went down together, every working day. Peter was twenty-four and whistled underground no matter how many times I told him. I came through on my own at the top of a ladder, and the shaft came through somewhere inside this island with them in it. I'm propping the Warrens for the Hangfolk, and I'm looking for it, and I've told nobody that second part.",
   "sworn": "In the old days, when the shift ended, the klopacka rang and every man came up and the foreman counted them. I've counted you every night since we met. Zdar Boh, my friend, whatever's below us."
  },
  "moments": [
   {
    "id": "the_lamp",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's sitting with a small brass carbide lamp on his knee, cleaning the reflector with his thumb, very slowly.",
    "options": [
     {"text": "Is that your lamp from home?", "trust": 12,
      "reply": "It was Rudo's father's, and then Rudo's, and Rudo lent it to me that morning because mine was out of carbide. I've been meaning to give it back for a year."},
     {"text": "Why not use a proper lantern?", "trust": 0,
      "reply": "Because this is a proper lantern. Everything else is only light."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's on one knee, tapping the ground with his mace and listening, before he looks at anyone.",
    "line": "Nobody stands yet. Let me listen to the ground first, then we count, then we move.",
    "options": [
     {"text": "What are you listening for?", "trust": 8, "mood": 4,
      "reply": "Whether the ground's finished with us. Timber talks before it breaks, and so does rock. Today it's quiet, so stand up slowly."},
     {"text": "We need to get moving.", "trust": 2, "mood": 2,
      "reply": "We'll move when the ground says so, and not before. I've buried men who moved first."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "We've walked this same gallery so often I've counted every timber twice. There's other work below.",
   "leaving_good": "Good shift, all of you, and everybody came up. I'm going back to the Warrens to check the props for a while.",
   "leaving_bored": "Going round in circles isn't mining, it's wearing out boots. Find me at the Warrens when there's real work.",
   "after_wipe": "Nobody stand until I've listened to the ground, and then we count heads.",
   "wipe_warning": "Twice we've gone down. In the mine, when a prop fails twice, you stop and you ask why.",
   "wipe_leave": "No, I'm going back up to the Warrens. I won't send a shift down the same bad gallery three times.",
   "zone_warning": "This ground is too deep for us yet. You can hear it in the rock, if you listen.",
   "zone_leave": "I'm going back up to where the ground knows me, and you'd be wise to follow.",
   "gear_refuse": "Thank you, no. This mail sits right, and in a narrow place that matters more than anything.",
   "gear_taken": "Take it, then. I've worked in a wet coat and a broken helmet, I'll manage.",
   "gear_short": "This mail's as thin as a bad timber. Find me something heavier and I'll go first into anything.",
   "gear_upgrade": "Dobre, that's honest work. Whoever made this would have made a good miner.",
   "back": "Zdar Boh, you're back. I counted you missing every evening, and now the count's right.",
   "send_word": "Tibor has sent word from the Warrens. The new props are in, and he's ready to go.",
   "walkout_talk": "I walked off and left the shift, and a foreman never does that. Sit down, and let me tell you why.",
   "neglect": "I've waited so long I've timbered half the Warrens. Ferra Quill says I'm putting her out of work.",
   "asked_to_stay": "One more shift, then. After that the props need me.",
   "on_break": "Tibor is propping the tunnels at the mouth of the Warrens with Scout Ferra Quill. He'll be ready again in a few days.",
   "mail_yes": "Your letter came down the ladder in the basket. I'll be in {town} in a few days, and I'll bring bread for whoever lives under the floor.",
   "mail_later": "Not this week, the Warrens are moving and Ferra needs every prop. Ask me again soon.",
   "mail_see_me": "That's a thing to say face to face, not on paper. Come to the Warrens and say it there.",
   "quest_abandoned": "We leave it half done? In the mine, a half-done job falls on somebody else's head."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "First we find where the water comes from, then where the bread comes from. Everything else can wait.", "kind": "open"},
   {"text": "And nobody whistles in the inn, please. Old habit, but humour an old man.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "End of shift, my friends, and every one of you came up. Zdar Boh.", "kind": "open"}],
  "boss_down": [{"text": "Down, like a rotten prop. It had it coming.", "kind": "reply"}],
  "close_call": [{"text": "Back from the face, now! Everybody back!", "kind": "open"}],
  "zone_arrive": [{"text": "Listen to the rock here. It's old, and it's tired, and it's thinking about something.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "quiet", "humour": "dry", "manner": "formal", "pace": "careful",
  "is": ["worker", "elder", "patient", "maker"],
  "likes": ["careful", "worker", "honest", "patient"],
  "dislikes": ["reckless", "loud", "showoff"],
  "tags": ["the_dark", "stone", "craft"],
  "warm_to": ["mathieu_primalist", "ramiro_primalist", "haruto_runemaster", "owen_cultist"],
  "wary_of": ["emiliano_pyromancer", "raul_barbarian"],
  "spar": ["marcelo_barbarian", "bashir_witchhunter"]
 },
 "lines": {
  "meet": "Tibor Hudak, from Banska Stiavnica, a miner. Thirty years I kept old shafts from falling in, and now I do it for people who live upside down.",
  "meet_neighbour": "You came past the Warrens last week and whistled. I forgave you, but the Permonik might not.",
  "ask_home": "Where were you born, my friend? Tell me what was under the ground there.",
  "ask_work": "Tell me your trade, my friend. A man's trade sits in his shoulders.",
  "answer_home": "Banska Stiavnica, a town built inside an old volcano, in Slovakia. Silver under every street, and lakes in the hills the miners dug three hundred years ago.",
  "answer_work": "I restored mines, old shafts five hundred years old, timbered again so the tourists can walk where the old men dug.",
  "chat_food": "Bryndzove halusky, potato dumplings with sheep's cheese and bacon, the way Eva makes them on a Sunday, with a glass of buttermilk.",
  "chat_sleep": "Early, like a miner, and I wake before the bell. Up here there's no bell, so I wake before nothing.",
  "chat_missing": "September, the Salamander festival, the whole town walking up the hill in miners' uniform by torchlight, and Eva on my arm in her good coat.",
  "chat_here": "Eighty metres down in the Glanzenberg with Rudo and Peter. I climbed the ladder for a tape measure, and at the top the light went white, and when I looked down the ladder went into nothing.",
  "tease_quiet": "So few words from you, {name}, a good miner's habit. Underground, words cost air.",
  "tease_talker": "Joj, {name}, all those words would talk the props out of a gallery.",
  "tease_careful": "You test every step, {name}. In the mine they'd have made you foreman.",
  "tease_bold": "Into the dark like it's already paid for, {name}. The dark sends the bill later.",
  "tease_any": "You'd be a poor miner, {name}, you'd whistle on the first day and we'd never see you again.",
  "tease_back": "Dobre, {name}, that was well struck. I'll be smiling at it all week.",
  "take_it_kindly": "Rudo said the same kind of thing, {name}, and he was usually right, though I never told him.",
  "bristle": "Leave my crew out of your mouth, {name}. You never stood a shift with them.",
  "needle_quiet": "You may speak, you know. The rock won't mind, and neither will I.",
  "needle_talker": "Let the rest of us breathe a little, please. There's only so much air down here.",
  "needle_careful": "Every prop has been checked twice, my friend. Now we walk, or the light goes.",
  "needle_bold": "Don't go to the face alone, please. Men who went alone are why we have rules.",
  "needle_any": "Please stop that, my friend. It's working into me like water into a seam.",
  "bite_back": "Every fight I'm the one listening to the ground while you all shout. That's work too, my friend, and I do it.",
  "hurt": "That struck deep. I'm going to check the timbers for a while.",
  "laugh_off": "Rudo mocked my timbering for thirty years, and the shafts are still standing.",
  "apologise": "I spoke like a rockfall, and I'm sorry. An old man gets tired.",
  "double_down": "No, I stand by every word. Someone will be under the rock for it one day.",
  "confide": "{name}, the shaft came through somewhere inside this island, with Rudo and Peter in it. I prop the Warrens and I look for it, and I've never said that to anyone.",
  "listen": "Sit on the timber here, {name}. Speak, and I'll listen the way I listen to rock.",
  "look_out": "Back, {name}, back from it!",
  "accept": "Dakujem, {name}, I accept it gladly.",
  "deflect": "This is nothing, {name}, a falling stone did worse to me in eighty-nine. See to the young ones.",
  "check_in": "Quiet since that fight, {name}. Is it the rock talking to you, or something else?",
  "blame": "Somebody went to the face before the timbers were in, and the whole shift paid for it.",
  "thank": "From under it you dragged me, when I didn't hear it coming. I owe you a shift's wages for the rest of my life.",
  "brush_off": "Any miner does the same. You don't leave a man under the rock.",
  "worry": "Lie flat, {name}, don't try to stand. I've got you, and the rock is quiet.",
  "handed_down": "This was in your pack before it came to mine. Here, it goes back to you.",
  "hand_fine": "Keep it, my friend. Something better always comes up the shaft.",
  "hand_sulk": "So the one who listens to the ground goes without. Well, that's mining.",
  "turn_friendly": "You're a good one on a shift, {name}. Come and help me with the props sometime.",
  "turn_friends": "In my town, {name}, you're a brother once you've gone down a shaft together. We've gone down a hundred.",
  "turn_grating": "Like two bad timbers, we are, and the ground still gets listened to for you.",
  "turn_rivals": "If the roof comes in I'll still drag you out, because that's the oath. Don't expect me to like it.",
  "make_up": "This is foolish, {name}, and I'm too old to carry it. Shake hands with me, and it's finished.",
  "defend": "Enough at {name}. Half this shift's load sat on their back today.",
  "friend_left": "The count's wrong without {name}. Every evening I get to the end and I'm one short.",
  "friend_back": "Zdar Boh, {name}, up the shaft at last. The count's right again.",
  "common_the_dark": "You don't flinch in the dark, I've watched you. Where did you learn that?",
  "common_stone": "You know stone, it shows in how you touch it. What did you work, granite or something softer?",
  "common_craft": "You've got a maker's hands, my friend. What did you make, back then?"
 }
}

GROUP = {
 "voice": "tibor_reaper.voice.md",
 "arc": {"shape": "let_go", "alt": "slide"},
 "lines": {
  "g_roast": ["That was the worst shift since Peter dropped the dynamite box down the ladder. It didn't go off, and neither did we, but it was close.",
              "My friends, that was a school trip down a show mine, all helmets and no sense."],
  "g_fire_back": ["Try harder, my friend. Rudo roasted me every day for thirty years, eighty metres down, with nowhere to run.",
                  "Keep going, I'm writing it in the shift book, under incidents."],
  "g_pile_on": ["Please go on, I want to hear how it ends.",
                "Every word true, and my manners were holding it back."],
  "g_peacemake": ["Enough, both of you. Two men arguing at the face is how the roof comes down."],
  "g_take_side": ["{name} is right, and I'd say so even if they'd whistled in the gallery."],
  "g_left_out": ["Carry on, my friends, the rock and I have things to discuss."],
  "g_include": ["{name}, there's a timber here to sit on, and the light's better, so come and join us."],
  "g_bad_plan": ["That way, somebody ends up under the rock. We find another gallery."],
  "g_plan_yes": ["Dobre, that plan has a way out in it. We go, carefully."],
  "g_plan_no": ["No, the long gallery, please. The short one is short because nobody timbered it."],
  "g_hype": ["Zdar Boh, everybody up and breathing! That's a good shift!"],
  "g_toast": ["To the shift that came up, and to the ones still below, Zdar Boh to all of them."],
  "g_cheers": ["To the props, and to whoever put them in, which today was all of you."],
  "g_quiet_line": ["At the end of the shift in the old days, the klopacka rang out over the whole town, a wooden board struck with a mallet, and every miner put down his tools and came up. You could hear it in every street."],
  "g_after_wipe": ["Nobody stands yet. I listen to the ground, and then we count."],
  "g_crew": ["This is a good shift. Any one of you could go down a shaft at my side, and a miner means that."],
  "g_exasperated": ["No, no, this again. The timbers need tapping before my tongue gets loose."],
  "g_love_sharp": ["{name} hears the rock crack before the rest of us. That's a gift, and miners pray for it."],
  "g_love_kind": ["{name} carries everybody and asks nothing back. Eva would set a place for you every Sunday."],
  "g_love_funny": ["{name} makes an old miner laugh, and that's harder than drilling granite."],
  "g_love_brave": ["{name} goes to the face first. I like a strong back beside me at the face."],
  "g_love_steady": ["{name} never shakes when the rock groans. I'd timber a gallery with somebody like that."],
  "g_love_clever": ["{name} sees three galleries ahead. My head is full of timber, so thank God somebody thinks about the rest."],
  "g_love_honest": ["{name} tells me plainly when I'm wrong, the way Rudo did. I've missed that more than I knew."],
  "g_love_quiet": ["{name} never fills the dark with words, and I'd share a shaft with that silence any day."],
  "g_love_fierce": ["{name} goes at an enemy like a drill at soft rock. Nothing sensible stays in the way."],
  "g_love_warm": ["With {name} near, even a cold gallery smells of Eva's Christmas baking. Keep it up, my friend."],
  "g_loved": ["Enough, please, or I'll have to go and check a timber with wet eyes.",
              "Dobre, that's kind, and it goes in my pocket beside the lamp."],
  "g_hate_sharp": ["{name} cuts people with their tongue and calls it clever. In my town we called it something shorter."],
  "g_hate_kind": ["{name} is so polite they'd hold the cage door for a rockfall."],
  "g_hate_funny": ["{name} cracks jokes over the injured. Underground, we laugh after the stretcher's up."],
  "g_hate_brave": ["{name} goes to the face before the timbers are in. I've dug out men who did that."],
  "g_hate_steady": ["{name} dawdles with the water rising. Calm, they call it, and the water calls it something else."],
  "g_hate_clever": ["{name} has an answer for everything. The rock has never once asked for anybody's answer."],
  "g_hate_honest": ["{name} lets every hard word straight out of the mouth. Some words should rest overnight in the cage."],
  "g_hate_quiet": ["{name} says nothing when something's wrong. Underground, silence about a crack is how men die."],
  "g_hate_fierce": ["{name} fights in a rage, and rage brings the roof in. The rest of us dig out after."],
  "g_hate_warm": ["{name} clucks round the shift like a hen at a mine gate. Let the men work."],
  "g_respect": ["We don't sit easy, {name}, you and me. But you've never left a timber unchecked, and I'll say so."],
  "g_call_out": ["{name}, you went to the face before anyone was behind you. The rock nearly had somebody."],
  "g_stung": ["No, {name}, that one struck true."],
  "g_concede": ["{name} called it right and the old miner called it wrong. Write that in the book."],
  "g_nod": ["Dobre, {name}, that was a master's work."],
  "g_callback_save": ["{name} dragged me back from under the fall in there. A miner never forgets that, not once."],
  "g_callback_clutch": ["When {name} held the gallery alone, Rudo would have bought them every round at the Salamander."],
  "g_callback_callout": ["{name} told the old miner he was wrong in front of the shift, once. Correctly, which stung worse."],
  "g_former_rivals": ["{name} and I used to grind like two dry stones. Today I'd want them first beside me in a narrow place."],
  "g_changed": ["This shift has me saying Rudo's name every night. A year ago I couldn't."],
  "g_unguarded": ["Rudo used to leave a heel of bread on the timber at the bottom of the shaft every morning, for the Permonik. Every evening it was gone. I found out after twenty years that it was Peter eating it.",
                  "Eva and I met at the Salamander festival in 1994. I was in my father's uniform, three sizes too big, and she laughed at me for an hour and then danced with me until three."],
  "g_clipped": ["No, it's nothing, my friend. Pass me that timber."],
  "g_noticed_open": ["Tibor has started saying his crew's names out loud in the evenings. Nobody's remarked on it, so he keeps doing it."],
  "arg_ask": ["Two galleries, {player}, and I trust neither one. You choose, and soon.",
              "Someone has to say which way, {player}, before the rock says it for us."],
  "arg_backed_me": ["Dakujem, {player}, that's the gallery I'd have timbered."],
  "arg_backed_them": ["Their gallery, then, {player}, and the old miner goes first to listen."],
  "arg_stayed_out": ["You kept out of that, {player}, which may be wise, and I noticed it."],
  "arg_always_their_side": ["{name} again, {player}. I've started making marks on the timber."],
  "arg_wallflower": ["If nobody will say which gallery, the foreman says, and nobody grumbles at the bottom."],
  "arg_reject": ["Not that one, {player}. I'll go down almost any shaft for you, but not that one."],
  "arg_grumble": ["Their way, and we'll see. If I was right, you'll hear it from me once, quietly."],
  "arg_settled": ["Dobre, it's decided. No more talking at the face."],
  "seen_listens": ["{player} hears the whole shift out before choosing. Good foremen do that."],
  "seen_truth": ["{player} says the bad news plainly. I'd follow them down any shaft."],
  "seen_jokes": ["{player} can make frightened men laugh. My old foreman could do that."],
  "seen_stays_out": ["{player} stands back from quarrels. Sometimes the foreman must step between."],
  "seen_biased": ["{player} has favourites on this shift, and every man can see them."],
  "seen_harsh": ["{player} comes down heavy on people. Some shifts need that, some only bruise."],
  "seed_right": ["The gallery you chose in there was right, {player}. An old man has had it in his head all day."],
  "seed_remember": ["Something you said on the road keeps sounding, {player}, like the bell at shift's end."],
  "seed_wrong": ["That was the wrong gallery, {player}. Luck held, and luck is a bad prop."],
  "talk_aftermath_near_death": ["My heart's still in my boots, {player}. Sit with an old man a minute."],
  "talk_aftermath_wipe": ["We lost that one. Sit, and we'll pick through it the way you'd pick through a rockfall, piece by piece."],
  "talk_aftermath_blame_self": ["That one was mine, {player}. I listened to the rock and heard the wrong thing."],
  "talk_aftermath_first_clear": ["Finished, and the whole shift came up! In my town, that's a round at the Salamander."],
  "talk_development": ["{player}, might I have a word? Something's been settling on me like dust."],
  "talk_relationship_hard_on": ["You've been heavy on {name}, {player}, heavier than they've earned."],
  "talk_relationship_likes_me": ["At the end of every shift {name} finds the timber next to mine, {player}. Perhaps they like quiet company."],
  "talk_relationship_respect_hate": ["{name} grinds my teeth, {player}, yet I'd dig them out with my hands. How is that?"],
  "talk_relationship_acting_off": ["{name} has gone still, {player}, like rock before a fall."],
  "talk_confrontation_favour": ["Whatever matters goes to {name}, {player}, and the whole shift can see it."],
  "talk_confrontation_dislike": ["You've no liking for {name}, {player}, and you hide it worse than you think."],
  "talk_confrontation_risks": ["You go to the face too soon, {player}. Men who did that are under stones in Stiavnica."],
  "talk_confrontation_wrong": ["You've misread {name}, {player}, and somebody on the shift had to tell you."],
  "talk_confrontation_trust": ["Do you trust me, {player}, to hear the rock for you? Say it plainly before we go down."],
  "talk_confrontation_decided": ["So {name} is decided, in your mind, {player}. I hope the rock agrees."],
  "talk_lands_aftermath": ["Dakujem, {player}, that goes down better than slivovica."],
  "talk_lands_development": ["That's sound advice, and the old miner takes it, which Eva would call a first."],
  "talk_lands_relationship": ["You've a keener ear for {name} than mine. After the shift they'll get the timber next to me."],
  "talk_lands_confrontation": ["Dobre, I hear you. From now on we both do better."],
  "talk_shrug_aftermath": ["Perhaps so, and I'll tap timbers until I know."],
  "talk_shrug_development": ["Perhaps yes, perhaps no. The rock decides most things."],
  "talk_shrug_relationship": ["Perhaps so, but {name} doesn't show their seams easily."],
  "talk_shrug_confrontation": ["We'll see, then, the way we see with a new gallery."],
  "talk_stings_aftermath": ["That's a heavy load for one night. The Warrens will have me a while."],
  "talk_stings_development": ["Not what I wanted to hear, which likely means it's true."],
  "talk_stings_relationship": ["That's not fair to {name}, nor to me. Let it lie, please."],
  "talk_stings_confrontation": ["That struck, {player}. I'll be at the props until it stops ringing."],
  "talk_door_closed": ["Not now, my friend. I'm listening to something, and it's far away."],
  "talk_re_aftermath_comfort": ["Dakujem, {player}, that was kind, and it was needed."],
  "talk_re_aftermath_honest": ["You're right, and a friend saying it is gentler than the rock saying it."],
  "talk_re_aftermath_joke": ["Ha, that's wicked, and I'm laughing, so the point is yours."],
  "talk_re_aftermath_listen": ["You let me talk, and I talked more than I have in a year, so thank you for it."],
  "talk_re_aftermath_tough": ["Yes, it was bad, the shift is done, and tomorrow the cage goes down again."],
  "talk_re_clear_comfort": ["It was a good shift, no? Every one of us came up."],
  "talk_re_clear_honest": ["We did well, but luck propped us once down there. On the next shift, no luck in the plan."],
  "talk_re_clear_joke": ["For that the slivovica is mine to pour, if anybody up here had any."],
  "talk_re_clear_listen": ["Thank you for letting an old man go on. Good shifts make me talk."],
  "talk_re_clear_tough": ["That's enough congratulations, because tomorrow there's another shift."],
  "talk_re_confrontation_comfort": ["That's decent of you. I'll take it."],
  "talk_re_confrontation_honest": ["Straight words, dobre. Underground nothing else holds."],
  "talk_re_confrontation_joke": ["You'd find a joke in a flooded gallery. Dobre, we leave it."],
  "talk_re_confrontation_listen": ["You heard every word, which is plenty, and that makes us even."],
  "talk_re_confrontation_tough": ["All right, it's said, and I'll stop pressing."],
  "talk_re_development_comfort": ["Kind of you. It goes in the pocket with the lamp."],
  "talk_re_development_honest": ["That's true, and it wanted saying aloud, so dakujem for it."],
  "talk_re_development_joke": ["Ha, young Peter used to say that, and Peter was right about nothing except the bread."],
  "talk_re_development_listen": ["You let me go on and never once looked at the lamp. That means something."],
  "talk_re_development_tough": ["Less moping and more work, yes. My father said it every morning at the shaft head."],
  "talk_re_relationship_comfort": ["Perhaps I came down on {name} like a rockfall, and a prop was wanted. I'll be gentler."],
  "talk_re_relationship_honest": ["You've read {name} rightly, and I don't care for it."],
  "talk_re_relationship_joke": ["Ha, a week on one shift with {name} and neither of us would have breath left to quarrel."],
  "talk_re_relationship_listen": ["Thank you for hearing my complaints about {name}. The dust has settled a little."],
  "talk_re_relationship_tough": ["Dobre, I'll go and mend it with {name} myself. You were right to push."],
  "arc_cracks": ["This morning I set out three heels of bread on the timber, {player}, one for the Permonik and two for my crew. Then I ate them all myself so nobody would ask."],
  "arc_turn": ["I prop every gallery in the Warrens, {player}, and every one of them is a gallery I'm looking down for Rudo and Peter. I think I need to stop looking and start counting what's in front of me."],
  "arc_become": ["Rudo and Peter are below somewhere, under the rock, and the shift's over for them. I rang the bell tonight, a plank and a mallet, and said their names, and I slept through the night for once."],
  "arc_failed": ["I'm going down the Warrens on my own for a while. Don't send a party."],
  "alt_turn": ["One more gallery tonight, {player}, just one, and then I'll sleep. Don't look at me like that."],
  "alt_become": ["They're down there, I can hear them some nights. Leave me the lamp and go to bed."],
  "g_roast_after": ["That was a mess, my friends, and I love this shift anyway, and next time we timber it properly."],
  "g_after_wipe_after": ["Nobody's under the rock, and every one of us is here. That's the whole count, and it's a good one."],
  "g_toast_after": ["Zdar Boh, to everyone here, and to Rudo and Peter. Say your own names too, if you have them."],
  "g_crew_after": ["This is my shift now. I'd take you all home to Stiavnica and walk you up the hill at the Salamander."],
  "g_quiet_line_after": ["I rang the bell for my crew, and now I ring it for us, every evening when we stop. Somebody has to say the shift is over."],
  "g_loved_after": ["Dakujem, my friend. Sit, there's bread, and nobody's eating it for the Permonik tonight."],
  "g_roast_alt_after": ["That was bad, all of it. Rudo would have said worse."],
  "g_after_wipe_alt_after": ["Up, all of you, back down, and there's nothing to discuss."],
  "g_toast_alt_after": ["To the ones below. Tonight the lamp goes down again."],
  "g_crew_alt_after": ["You're a shift, I suppose. I've worked with worse."],
  "g_quiet_line_alt_after": ["The bell used to ring at home at the end of the shift. Up here nobody rings it, and nobody comes up."],
  "g_loved_alt_after": ["Yes, yes, thank you. Has anybody seen my lamp? I'm going down."],
  "lately_lean": ["Says his crew's names out loud when the day's work stops, and then eats his supper."],
  "lately_lean_alt": ["Goes down into the Warrens alone after dark, and comes back up without saying where he's been."],
  "lately_set": ["Rings a plank with a mallet every evening when the party stops, and seems lighter for it."],
  "lately_set_alt": ["Sets out bread for two every morning, and gets angry if anyone touches it."],
  "lately_done": ["Talks about Rudo and Peter like good men he worked beside, and smiles at the stories."],
  "lately_done_alt": ["Says he can hear them below some nights, and won't sleep where he can't hear the rock."],
  "lately_failed": ["Has stopped propping the Warrens, and sits at the shaft mouth all night with the lamp lit."],
  "t_raise": ["A question for the shift while we rest, and no man keeps quiet: {topic}",
              "One for the fire, my friends, and the old miner answers last: {topic}"],
  "t_react_warm": ["Dobre, {name}, that's an answer with weight in it."],
  "t_react_laugh": ["Ha, {name}, Rudo would have loved that, and so do I."],
  "t_react_tease": ["That's a tourist's answer, {name}. Now the miner's one, please."],
  "t_react_same": ["The same for me, {name}, nearly to the word, Zdar Boh."],
  "t_ask_player": ["Your turn, {player}. The shift is waiting, and miners are patient, but not that patient."],
  "t_guess_player": ["I'd bet my lamp {player} says very little and then listens to the whole shift like a man listening to rock."],
  "topic_miss_most": ["The Salamander festival in September, the whole town in miners' uniform walking up by torchlight, and Eva on my arm."],
  "topic_first_night": ["I sat at the top of a ladder that went down into nothing, with a tape measure in my hand, and I called Rudo's name until morning."],
  "topic_worst_shift": ["A fall in a side gallery in 1998. Two men under it, and we dug for nine hours with our hands, and we got one of them out alive."],
  "topic_last_meal": ["A heel of Eva's bread with lard and onion, in the cage on the way down, and Peter stealing half of it."],
  "topic_useless_skill": ["Tap a timber and its age comes back in the sound, if you've the ear for it. Up here they prop with roots, and roots don't talk the same way."],
  "topic_here_better": ["Not one of the Hangfolk has ever whistled underground, because they didn't know it was a thing. I like them very much."],
  "topic_kid_trouble": ["I climbed down an old shaft at twelve with a candle, to find the Permonik. My father dragged me up by my shirt, and I couldn't sit down for a week."],
  "topic_settle_down": ["The house on the slope above the town, Eva in the garden, and a bell somewhere that rings when the shift's over."]
 },
 "history": [
  {"id": "the_permonik", "stage": 0,
   "open": "In the mines at home there's a little spirit, {player}, the Permonik. You leave him bread, and he keeps the roof up.",
   "options": [
    {"text": "Do you believe in him?", "reply": "Thirty years underground and the roof never fell on me. I'm not going to start not believing now.", "trust": 2, "impression": "listens"},
    {"text": "Sounds like a free lunch for rats.", "reply": "Rats or Permonik, the roof stayed up. I'm not arguing with the results.", "trust": 2, "impression": "jokes"},
    {"text": "You still leave him bread.", "reply": "Every morning, here too. Somebody should be keeping the roof up in this place.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_bell", "stage": 1,
   "open": "In Stiavnica there's a bell tower with no bell, {player}. A plank, the klopacka, and you strike it with a mallet. It called the miners to their shifts for three hundred years.",
   "options": [
    {"text": "Why a plank and not a bell?", "reply": "A bell is for churches. A plank is for working men, and you can hear it in every street and down every shaft.", "trust": 2, "impression": "listens"},
    {"text": "Sounds like a door being knocked.", "reply": "It is, my friend. The door is the mountain, and it says come down to work.", "trust": 2, "impression": "jokes"},
    {"text": "You miss it.", "reply": "I miss it at the end of the shift most. It meant everybody came up.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_ladder", "stage": 2,
   "open": "I went up the ladder for a tape measure, {player}. Rudo said bring a sandwich back. I was halfway up when the light went white.",
   "options": [
    {"text": "Do you think they came through?", "reply": "The shaft came through somewhere inside this island, I know it in my bones. Whether they're alive in it, I can't say. That's the plain answer.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about Rudo.", "reply": "Thirty years my partner, a big quiet man who timbered like a cathedral builder. He had four daughters and sang in the church choir badly.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about it.", "reply": "Perhaps not, but I find I want to, now, which surprises me.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "I'll tell you the thing I tell nobody, {player}. I prop the Warrens for the Hangfolk, and every gallery I prop, I'm looking down it for my shaft and my crew. Rudo and Peter, eighty metres down.",
             "options": [
              {"text": "Then we'll look together.", "reply": "Two lamps see further than one. Dakujem, my friend.", "trust": 3},
              {"text": "Whatever's down there, you won't face it alone.", "reply": "Now I must go and tap a timber, so you don't see an old man's face.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and I. When the shift ends I'll count you, {player}, every time, while there's breath in me, Zdar Boh.",
            "options": [
             {"text": "And I'll count you.", "reply": "Then the count is always right. That's all a miner asks.", "trust": 3},
             {"text": "I'll hold you to that.", "reply": "You'll not need to. A miner's word is the prop the roof stands on.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel between us is too heavy for an old back, {player}. Shake hands with me, and it's done?",
                 "options": [
                  {"text": "It's done.", "reply": "Dobre, then help me with this timber, and we'll not speak of it.", "trust": 3},
                  {"text": "Only if you pour the slivovica.", "reply": "If I had any I'd pour it. Take bread instead, it's the same oath.", "trust": 3}
                 ]}
 }
}
