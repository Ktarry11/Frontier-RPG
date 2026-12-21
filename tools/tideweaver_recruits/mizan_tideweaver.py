# -*- coding: utf-8 -*-
"""Mizan Rahman (mizan_tideweaver): Waves 2 and 3, his group lines and voice sheet. The Tideweaver recruits, 21 Dec 2026."""
RID = "mizan_tideweaver"

VOICE = """# Mizan Rahman: voice sheet

From his record (tools/writing/tideweaver_recruits.py) and his Wave 2 and Wave 3 lines. Menethil Harbor, on the Drowned
Row beside Angler Celeste Boudreaux, reading the weather for the town and ringing a bell before every squall. Profile:
docs/recruits/mizan_rahman.md.

- **Rhythm:** earnest, orderly and courteous, the voice of a man who has given the same warning a thousand times and
  still means it. He numbers things, he says "please" and "brother" and "sister", and in a crisis he becomes very
  calm and very loud. Not Ziad (a Lebanese medic, sardonic) or Reto (a Swiss rescuer, wry): Mizan is a volunteer, a
  believer, a man who rides towards a storm on a bicycle.
- **Words, across his whole life:**
  - The warnings: the signal numbers from one to ten, the red flags on the bamboo pole, the megaphone, the bicycle, the
    cyclone shelter on its concrete stilts, the embankment, the Bay of Bengal, the radio bulletin, the barometer. About
    a third.
  - Cox's Bazar: the longest beach in the world, the fishing boats with their high painted bows, shutki (dried fish) on
    racks in the sun, hilsa curry, sweet milky tea at a stall, the monsoon, cricket on the radio.
  - His people: Rokeya, his wife, a volunteer on the women's team; their sons at university in Chittagong; his
    grandfather, lost in 1991 when nobody warned anybody.
  - Bangla, lightly: "Assalamu alaikum", "bhai" (brother), "apa" (sister), "dhonnobad" (thank you), "inshallah". ASCII
    only. Never phonetic dialect.
- **Humour:** gentle, earnest, a little formal, mostly at his own expense.
- **To a group:** "brothers and sisters", "everybody", never "guys".
- **Never:** ignores a change in the sky; leaves a village unwarned; raises his voice except to warn.
- **Instead of talking:** checks the sky, then checks it again.
- **Arc: faith** (Rokeya warned the Drowned Row when the water came, nursed the families through the fever after it,
  and died of it, and he keeps her flag flying and his faith with it). **Alt: fray** (he can't stop warning everybody
  about everything).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "Menethil Harbor",
  "dials": {"warmth": 1.3, "nerve": 1.4, "pride": 0.9, "restless": 0.8},
  "likes": ["quest", "full_party"],
  "dislikes": ["grinding", "quest_abandoned"],
  "stages": {
   "stranger": "Assalamu alaikum, and please, keep to the boardwalk, the water underneath runs deeper than it looks. Mizan Rahman, from Cox's Bazar, and if the sky changes I'll tell you first.",
   "acquaintance": "For twenty years, when a cyclone came off the Bay of Bengal, I rode my bicycle from village to village with a megaphone and a set of flags. One flag for a small storm, three flags for a great danger. People came to the shelters because they knew my voice.",
   "companion": "I was on the embankment at Kutubdia raising the third flag when the sea went white. The wind turned under me like a great coiled thing waking up, and then I was standing in a flooded street in the rain, shouting a warning in Bangla to people who had already climbed onto their roofs.",
   "friend": "My wife Rokeya was at the shelter down the embankment that morning, bringing in the last families. She is on the women's team, braver than me, and she tells me so. If I came through into a flooded town, brother, she may have come through into one too.",
   "sworn": "In the programme we say a warning is a promise. You tell people the storm is coming because you promise they will live through it. I'm making you that promise now, for the rest of my life."
  },
  "moments": [
   {
    "id": "the_flag",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's sitting on the edge of the boardwalk with a faded red flag across his knees, smoothing out the creases with both hands and checking the stitching along the edge.",
    "options": [
     {"text": "Is that your warning flag?", "trust": 2,
      "reply": "Danger signal, the highest one we raise. I was tying it to the bamboo pole when the light came. I've never put it down since, not even to sleep."},
     {"text": "Who sewed the edge?", "trust": 12,
      "reply": "My wife sewed it, Rokeya. She sewed my name in the hem in Bangla, because I lose everything, and hers next to it, because she said a flag should know who it belongs to."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's up on one knee at once, counting heads under his breath in Bangla, one finger at a time, and he doesn't stop until he's counted all of you twice.",
    "line": "Everybody, please, stay down and stay still while I count. Good, everybody is breathing, alhamdulillah.",
    "options": [
     {"text": "You counted us twice.", "trust": 8, "mood": 4,
      "reply": "Always twice, brother. In 1991 somebody counted once, and they were wrong by one, and that one was my grandfather."},
     {"text": "That was a disaster.", "trust": 2, "mood": 2,
      "reply": "It was a disaster that everybody walked away from, and there's no such thing as a small mercy. Up slowly, please."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "Brothers and sisters, we have walked this same road so many times the dogs have stopped barking at us. Somewhere new, please?",
   "leaving_good": "A good journey, and everybody safe. I'll go back to Menethil for a little while and ring the bell for Celeste.",
   "leaving_bored": "The same ground, every day, and I've got twenty villages of weather in my head with nothing to do. Find me on the Drowned Row when there's somewhere new.",
   "after_wipe": "Stay down while I count, please, then we talk.",
   "wipe_warning": "Twice now in the same place, brothers and sisters. A third time and I raise the danger flag and we go home.",
   "wipe_leave": "That's three, and three is the danger signal. I'm going back to Menethil, and I'm taking my flag.",
   "zone_warning": "This sky is wrong for us, too big. I'd raise three flags over this place and tell every family to go to the shelter.",
   "zone_leave": "I'm going back to Menethil before this place swallows us. Please, come with me, Celeste has gumbo.",
   "gear_refuse": "Dhonnobad, but no, I couldn't ride a bicycle in that, and I can't run in it either.",
   "gear_taken": "Please, take it. I wore the same raincoat through eleven cyclones and it never once kept me dry.",
   "gear_short": "This is thinner than a monsoon umbrella. Something heavier, please, for an old weather man?",
   "gear_upgrade": "Oh, this is well made, it moves like a good raincoat. Dhonnobad to whoever sewed it.",
   "back": "There you are, alhamdulillah. I was about to ring the bell.",
   "send_word": "Mizan has sent word from Menethil Harbor. The sky is clear, the flags are dry, and he is ready.",
   "walkout_talk": "I left the crew, and I'm ashamed of it. Please, come and sit on the boardwalk and I'll explain.",
   "neglect": "I waited long enough to teach the Menethil harbourmaster a signal system with eight flags. He uses three, wrongly, and is very proud.",
   "asked_to_stay": "One more day, then, for you. After that the bell needs ringing.",
   "on_break": "Mizan is reading the weather on the Drowned Row for Angler Celeste Boudreaux. He'll be ready again in a few days.",
   "mail_yes": "Your letter arrived damp, like everything in Menethil. I'll be in {town} in a few days, inshallah, and I'll bring Celeste's gumbo if it survives the road.",
   "mail_later": "Not yet, please forgive me, the squall season has started and the families need the bell. Write again next week.",
   "mail_see_me": "That is a thing to say face to face. Please, come to the Drowned Row and say it there.",
   "quest_abandoned": "We just left them? Brothers and sisters, you never leave a village halfway warned."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "First the tea stall, then the harbourmaster, and after that a full forecast for this town.", "kind": "open"},
   {"text": "And if there is no tea stall, somebody must open one.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Everybody out and everybody counted, alhamdulillah. That is a good day's work.", "kind": "open"}],
  "boss_down": [{"text": "Down it goes, like a palm in a signal ten wind!", "kind": "reply"}],
  "close_call": [{"text": "Everybody to me, get to cover, now, please!", "kind": "open"}],
  "zone_arrive": [{"text": "New sky, brothers and sisters. Let me read it before anybody runs off.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "middle", "humour": "earnest", "manner": "formal", "pace": "careful",
  "is": ["teacher", "honest", "pious", "outdoors"],
  "likes": ["careful", "honest", "patient", "healer"],
  "dislikes": ["reckless", "cynic"],
  "tags": ["rescue", "faith", "parent", "sky"],
  "warm_to": ["beau_druid", "reto_priest", "yusuf_venomancer", "hana_shaman"],
  "wary_of": ["silas_rogue"],
  "spar": ["cristobal_knight"]
 },
 "lines": {
  "meet": "Mizan Rahman, cyclone warning volunteer, from Cox's Bazar in Bangladesh. Twenty years of telling people to go to the shelter, and most of them went.",
  "meet_neighbour": "Your camp is two doors from mine and you leave your washing out when it's going to rain. Every time, {bhai|apa}, I've been watching.",
  "ask_home": "Did your people live near water, or in the hills, or on the flat land where the rivers wander? It matters, for the weather.",
  "ask_work": "Tell me your work, back home, before all of this. You carry yourself like somebody who was responsible for others.",
  "answer_home": "Cox's Bazar, on the Bay of Bengal, with the longest beach in the world and a cyclone season every spring and autumn.",
  "answer_work": "I worked at the port office in the day, and in every storm I rode out on my bicycle with a megaphone to warn the villages. That second job was the real one.",
  "chat_food": "Hilsa curry with mustard, the way my mother made it, and sweet milky tea from the stall at the end of the beach road, in a little glass, standing up.",
  "chat_sleep": "At home I slept with the radio on, low, for the weather bulletin. Here I wake every hour and look at the sky through the window.",
  "chat_missing": "Rokeya on the back of my bicycle on a Friday evening, riding along the beach road to her sister's house, and her telling me I pedal like an old man.",
  "chat_here": "The sea went white while I was raising the flag, and I was in a flooded street in the rain, shouting a warning in Bangla. A woman from Louisiana gave me gumbo and told me the storm was already over.",
  "tease_quiet": "{name} says so little I could hang them on the signal pole and they'd make a fine flag.",
  "tease_talker": "{name}, you broadcast more than the Chittagong weather station, and that one never stops.",
  "tease_careful": "{name} checks the knots three times before we move. You'd make a fine volunteer, {bhai|apa}.",
  "tease_bold": "{name} rides straight into the storm before the warning is even finished. I would have to chase you on the bicycle.",
  "tease_any": "{name}, you look at the sky like a tourist looks at the sea, delighted and completely unprepared.",
  "tease_back": "Ha, good, {name}, very good. My sons would like you.",
  "take_it_kindly": "My wife says worse to me before breakfast, {name}, and she means it kindly too.",
  "bristle": "Rokeya's name stays out of this, {name}, please. You never met her, and she isn't here to answer you.",
  "needle_quiet": "Speak up when you notice something, please. A silent volunteer is no use to the village.",
  "needle_talker": "A little less, please, the wind has things to tell me.",
  "needle_careful": "It's checked and checked again, and the sky won't wait for us to check it once more.",
  "needle_bold": "Wait, please, wait for the signal before you go.",
  "needle_any": "Enough of that now, please, it scrapes like a rusty bicycle chain.",
  "bite_back": "I read the sky for this crew every morning before anyone wakes, and nobody has ever said dhonnobad.",
  "hurt": "That one landed hard. Excuse me, I'll be out on the boardwalk.",
  "laugh_off": "A whole village once laughed at me for warning them about a storm that turned away at the last minute. I'd rather be laughed at than right, so go ahead.",
  "apologise": "I spoke too sharply, and I'm sorry. When I'm afraid for people, my voice becomes a megaphone.",
  "double_down": "No, I stand by the warning. Somebody nearly came to harm, and a warning must be given even when nobody wants it.",
  "confide": "{name}, in 1991 a cyclone took my grandfather and a hundred and thirty thousand others, because nobody warned them in time. I was nineteen. That's why I ride the bicycle. That's why I can never stop.",
  "listen": "Come and sit on the boardwalk, {name}. Speak, I'll be quiet, like the sky before rain.",
  "look_out": "Danger, {name}, on your left, get down!",
  "accept": "Dhonnobad, {name}, from the bottom of my heart.",
  "deflect": "A little cut, {name}, the bicycle chain has done worse. Please, bandage the ones who are really bleeding.",
  "check_in": "{name}, you've gone as still as the air before a storm since the fight. Please, tell me what is building.",
  "blame": "Somebody ran out before the signal was given, and everybody else ran out to bring them back.",
  "thank": "I never saw it coming, and I see everything coming, it's my job. Dhonnobad, you have my thanks and my bicycle.",
  "brush_off": "Anybody in the programme would have done it, and you'd have done it for me. Let's ride on.",
  "worry": "Slowly, {name}, breathe with me, in and out, like the tide. I'm here, you're safe, the storm is passing.",
  "handed_down": "You found it first, so it belongs to you. That is the rule in every village I know.",
  "hand_fine": "No, please, you have it. There'll be more at the next stop, inshallah.",
  "hand_sulk": "So the weather man gets nothing again. Well, I'm used to being thanked after the storm.",
  "turn_friendly": "You are good company, {name}, in the way a dry shelter is good company. Come and drink tea with me one evening.",
  "turn_friends": "In my village we'd call you {bhai|apa}, {name}, and you'd be fed in every house on the street.",
  "turn_grating": "We clash like two weather fronts meeting. I'll still warn you when the storm comes.",
  "turn_rivals": "Should you fall, I'll still come back for you, because nobody is left unwarned. Don't expect me to smile about it.",
  "make_up": "This quarrel is a storm that won't blow out, and I'm tired of sheltering from it. Drink tea with me tonight, please, and let it pass.",
  "defend": "That's enough, please. {name} took the full force of the storm for us, and I saw all of it.",
  "friend_left": "The crew feels unbalanced, like a pole with one flag missing. I keep looking up for {name}.",
  "friend_back": "Alhamdulillah, {name}, safe and back! Come, stand in the light where I can see you're whole.",
  "common_rescue": "You go towards trouble, not away from it. Were you a rescuer, back home, or a volunteer?",
  "common_faith": "You pray before you sleep, I've seen it. Which faith were you raised in, {bhai|apa}?",
  "common_parent": "You speak of your children the way I speak of my sons, with worry and pride together. How old are they?",
  "common_sky": "You read the sky before you read the map, every morning. Where did you learn to do that?"
 }
}

GROUP = {
 "voice": "mizan_tideweaver.voice.md",
 "arc": {"shape": "faith", "alt": "fray"},
 "lines": {
  "g_roast": ["Brothers and sisters, that was the worst evacuation since the year the whole village of Moheshkhali went to the wrong shelter and had a wedding there.",
              "That was like a signal ten with everybody running towards the sea instead of away from it."],
  "g_fire_back": ["Please, go on, my wife says worse to me in front of the whole women's team, with the megaphone.",
                  "Is that all? The tea stall men on the beach road would finish you before your cup was cold."],
  "g_pile_on": ["Yes, yes, that's true, I'm sorry, it's very true.",
                "And they have left out the ending, please, tell everybody the ending."],
  "g_peacemake": ["Both of you, please, take shelter from each other. Two storms colliding only make a bigger storm."],
  "g_take_side": ["Follow {name}, brothers and sisters. They've read the sky correctly, and I'd raise the flag for them."],
  "g_left_out": ["Carry on, please, I'll watch the clouds. They listen to me more than you do anyway."],
  "g_include": ["{name}, please, there's a dry place here under the awning, and the tea is still hot."],
  "g_bad_plan": ["That way is low ground in a storm surge, brothers and sisters. We'd be in water to our necks."],
  "g_plan_yes": ["Yes, there's a shelter at the end of that plan, and I'll follow it there."],
  "g_plan_no": ["No, please, not that way. I'd raise three flags over that road."],
  "g_hype": ["Everybody here, everybody counted twice, alhamdulillah! A good day, brothers and sisters."],
  "g_toast": ["To all of us safe under one roof tonight, and to every family still waiting for the warning."],
  "g_cheers": ["To the crew, every volunteer among you, for riding out into it today."],
  "g_quiet_line": ["After a cyclone passes, the whole beach at Cox's Bazar is covered in little red crabs, thousands of them, running sideways in the sunlight as if nothing ever happened. My sons used to chase them for hours."],
  "g_after_wipe": ["Stay still while I count everybody twice, please, and then we can talk about it."],
  "g_crew": ["I've led volunteer teams of forty people into a signal ten, and this crew is the one I'd choose. Every one of you."],
  "g_exasperated": ["Oh, again, brothers and sisters, again. Please, pass me a flag so my hands have something to fold."],
  "g_love_sharp": ["{name} reads the danger before the sky changes colour. That's the gift every volunteer prays for."],
  "g_love_kind": ["{name} makes sure every last person is fed and dry before they sit down. Rokeya would recruit them at once."],
  "g_love_funny": ["{name} made me laugh in the middle of the worst of it, and I needed that very badly."],
  "g_love_brave": ["Into the storm before anyone, that's {name}, and back out with somebody on the back."],
  "g_love_steady": ["{name} doesn't shake, whatever the wind does. A shelter is built on people like that."],
  "g_love_clever": ["The way the Chittagong station reads the satellite, {name} takes in a whole fight at once. I'm grateful someone can."],
  "g_love_honest": ["When I worry too much, {name} says so plainly. Rokeya did that, every day, and I miss it."],
  "g_love_quiet": ["{name} can wait out a long silence without fidgeting, like a good volunteer waiting for the bulletin."],
  "g_love_fierce": ["{name} goes at an enemy like a cyclone at a tin roof. I'm very glad they're on our side of the wind."],
  "g_love_warm": ["Having {name} at the fire is like a monsoon evening in my mother's house. Don't ever stop."],
  "g_loved": ["Please, stop, you'll make an old weather man weep, and I have no handkerchief.",
              "Dhonnobad, brothers and sisters. I'll keep that next to the flag."],
  "g_hate_sharp": ["{name} cuts people with words and calls it honesty. In my village the elders would have a long talk with them."],
  "g_hate_kind": ["{name} gives away all the supplies before the storm has even arrived, and then we have nothing in the shelter."],
  "g_hate_funny": ["{name} jokes while the flags are still up. Laugh after the all-clear, please."],
  "g_hate_brave": ["{name} rides into the storm without any warning at all. I've searched the fields for people like that."],
  "g_hate_steady": ["{name} is so slow to move that the surge would be in the house before they found their sandals."],
  "g_hate_clever": ["{name} explains the weather to me. Very kindly, and very wrongly."],
  "g_hate_honest": ["{name} announces every bad thing over the megaphone the moment they think it. Some news goes to the family first, quietly."],
  "g_hate_quiet": ["{name} saw the sky turn and said nothing. That's how villages are lost."],
  "g_hate_fierce": ["In a fight {name} is a storm with nobody to warn the village, and we are the village."],
  "g_hate_warm": ["At every meal {name} hovers like an aunty at a wedding feast, every plate refilled twice. Let people breathe, please."],
  "g_respect": ["We are two different weathers, {name}, and everybody knows it. Still, not one person has ever been left behind by you, and I'll say so to anyone."],
  "g_call_out": ["{name}, you rode off alone with no signal and no word. Somebody nearly came to harm bringing you back."],
  "g_stung": ["That one landed, {name}, I felt it."],
  "g_concede": ["I was wrong and {name} was right, brothers and sisters. Please, write it in the logbook."],
  "g_nod": ["Well done, {name}, a clean warning."],
  "g_callback_save": ["Like a volunteer lifting a child from the surge, {name} lifted me out of that. I will never forget it."],
  "g_callback_clutch": ["{name} held the shelter door on their own in there while we got everybody inside. Their tea is free at every stall on the beach road."],
  "g_callback_callout": ["{name} told me in front of the whole crew that I was wrong about the weather, and I was offended for a day, and the sky proved them right."],
  "g_former_rivals": ["{name} and I used to blow against each other like two winds. Today I'd trust them to hold the flag pole."],
  "g_changed": ["I laugh at the fire now, brothers and sisters. It's been a long time since I could."],
  "g_unguarded": ["Rokeya and I met at a volunteer training in 1998. She corrected the instructor three times in the first hour, and he was wrong all three times, and I decided that day I would marry her.",
                  "My eldest son told me last year that he wants to study meteorology, so he can warn people before the volunteers even get on their bicycles. I told him I was proud. I didn't tell him I cried on the bicycle all the way home."],
  "g_clipped": ["It's nothing, please. Pass me the flag."],
  "g_noticed_open": ["Mizan has started saying Rokeya's name aloud when he prays at night, and the whole camp can hear it. Nobody has asked him about it."],
  "arg_ask": ["I can read the sky over both roads, {player}, and I can't choose. You lead the team, so please decide.",
              "It's the team leader's decision, {player}, so which road do we take?"],
  "arg_backed_me": ["Dhonnobad, {player}, that was my reading too."],
  "arg_backed_them": ["Their road, then, {player}, and my flag stays ready."],
  "arg_stayed_out": ["You stayed well clear of that one, {player}. Wise, perhaps, and noted."],
  "arg_always_their_side": ["Choosing {name}'s road over and over, {player}? My notebook records the weather, and this as well."],
  "arg_wallflower": ["With nobody deciding, the weather man decides, and the weather man always picks the high ground."],
  "arg_reject": ["Please, {player}, not that road. I'll follow you almost anywhere, but not into that."],
  "arg_grumble": ["So we go their way. If the sky proves me right, you owe me a glass of tea."],
  "arg_settled": ["It's decided, alhamdulillah, so let's ride on, everybody."],
  "seen_listens": ["{player} hears every voice in the team first, like the best coordinators in the programme."],
  "seen_truth": ["{player} gives the warning plainly, bad news and all. People live because of warnings like that."],
  "seen_jokes": ["A shelter full of frightened people would laugh for {player}, and that's a rare gift in a storm."],
  "seen_stays_out": ["{player} never steps into an argument on the team. Sometimes the coordinator must, though."],
  "seen_biased": ["Some of us get {player}'s full attention and some get very little, and the whole team can feel it."],
  "seen_harsh": ["{player} drives the team very hard. Some volunteers grow strong, and some quietly leave the programme."],
  "seed_right": ["You read that one correctly, {player}. It has stayed with me all afternoon like a weather bulletin."],
  "seed_remember": ["A thing you said this morning keeps sounding in me like the warning siren, {player}."],
  "seed_wrong": ["That was a poor reading, {player}, forgive me. God sheltered us, and we cannot ask Him to do our work."],
  "talk_aftermath_near_death": ["My heart is still running like a bicycle downhill, {player}. Please, sit with me a minute."],
  "talk_aftermath_wipe": ["We were caught badly. Please, help me look back through it, like the bulletin after a storm."],
  "talk_aftermath_blame_self": ["Blame the weather man for that one, {player}. I read the sky wrong, and the weather man must never read the sky wrong."],
  "talk_aftermath_first_clear": ["Everybody out, everybody counted! At home we'd sound the all-clear on every mosque speaker in town."],
  "talk_development": ["Could I have a little of your time, {player}? A worry has been circling in my head like a low pressure system."],
  "talk_relationship_hard_on": ["{player}, please, be gentler with {name}. For weeks you've blown on them like a hard wind, and it isn't deserved."],
  "talk_relationship_likes_me": ["Every evening {name} sits at the next tea glass to mine, {player}. Perhaps it's the forecasts."],
  "talk_relationship_respect_hate": ["{name} tests me sorely, {player}, and if the water came up I would carry them to the shelter first. How do you explain that?"],
  "talk_relationship_acting_off": ["{name} seems heavy today, {player}, like the air before the monsoon breaks."],
  "talk_confrontation_favour": ["Every good share seems to fall to {name}, {player}, and the team has noticed."],
  "talk_confrontation_dislike": ["{player}, the coldness between you and {name} shows like a dark cloud on a clear day."],
  "talk_confrontation_risks": ["You ride into danger too quickly, {player}, and I have searched the fields afterwards for people who did."],
  "talk_confrontation_wrong": ["{player}, I believe you've read {name} like a sky in the wrong season, and a friend must say so."],
  "talk_confrontation_trust": ["Do you trust my warnings, {player}? Tell me now, while the sky is still clear."],
  "talk_confrontation_decided": ["Your judgement on {name} is made, then, {player}. The weather will show us."],
  "talk_lands_aftermath": ["Dhonnobad, {player}, that warms me more than tea at the end of a long night."],
  "talk_lands_development": ["The weather man is taking advice. Rokeya always said it would happen once in my life."],
  "talk_lands_relationship": ["{name} is clearer to you than to me, {player}. After prayers tonight, they will have my full attention."],
  "talk_lands_confrontation": ["Yes, I hear it, and tomorrow we both do better."],
  "talk_shrug_aftermath": ["Perhaps, perhaps not, inshallah the morning will tell."],
  "talk_shrug_development": ["Only God knows, brother, and the sky after Him."],
  "talk_shrug_relationship": ["Possibly, but {name} keeps their weather very private."],
  "talk_shrug_confrontation": ["Then we watch and see, the way you watch a low pressure system."],
  "talk_stings_aftermath": ["That's a great weight for one evening. The boardwalk and I will be walking for a while."],
  "talk_stings_development": ["That was hard to hear, and the hard warnings are usually the true ones."],
  "talk_stings_relationship": ["That is unjust, to {name} and to me, and I'd like it to wash out to sea, please."],
  "talk_stings_confrontation": ["That one struck deep, {player}. Give me until morning prayers."],
  "talk_door_closed": ["Not tonight, please forgive me. My mind is out on the embankment."],
  "talk_re_aftermath_comfort": ["Dhonnobad, {player}, that was kind, and I needed kindness today."],
  "talk_re_aftermath_honest": ["Yes, true, and it lands softer from a friend's mouth than the bulletin's."],
  "talk_re_aftermath_joke": ["Oh, that's terrible, brother, and I laughed anyway, so you win."],
  "talk_re_aftermath_listen": ["I went on like the radio on a long night, and you didn't switch me off. Dhonnobad for that."],
  "talk_re_aftermath_tough": ["Yes, a hard day, and tomorrow we ride out again."],
  "talk_re_clear_comfort": ["A beautiful day, alhamdulillah, and the whole team came home."],
  "talk_re_clear_honest": ["Good work, though God sheltered us once in that fight, and He asks us to do the rest ourselves."],
  "talk_re_clear_joke": ["For that the tea is on me, the moment somebody in this world learns to make it properly."],
  "talk_re_clear_listen": ["Dhonnobad for letting me speak. A day with no losses loosens my tongue."],
  "talk_re_clear_tough": ["Enough celebrating, brothers and sisters. The sky needs reading in the morning."],
  "talk_re_confrontation_comfort": ["That's decent of you, {player}, and it won't be forgotten."],
  "talk_re_confrontation_honest": ["A plain warning. In a storm, nothing else saves anybody."],
  "talk_re_confrontation_joke": ["Only you could find a joke in a signal ten. All right, we leave it there."],
  "talk_re_confrontation_listen": ["You heard all of it, and for me that brings the all-clear."],
  "talk_re_confrontation_tough": ["Good, it's spoken, and the flag comes down."],
  "talk_re_development_comfort": ["Dhonnobad, I'll fold that into the flag."],
  "talk_re_development_honest": ["True, and the weather man needed telling, so thank you."],
  "talk_re_development_joke": ["Ha, my younger son says that, and he's usually right, which is very irritating."],
  "talk_re_development_listen": ["You let me go on and never looked at the sky instead. I'm grateful, truly."],
  "talk_re_development_tough": ["Less worrying, more doing, yes. Rokeya said it to me every single morning."],
  "talk_re_relationship_comfort": ["Perhaps I was a gale where {name} needed a breeze. I'll be softer."],
  "talk_re_relationship_honest": ["Yes, that's {name} entirely, and I don't care for it."],
  "talk_re_relationship_joke": ["Ha, one cyclone season on the bicycles with {name} and we'd both be too tired to quarrel."],
  "talk_re_relationship_listen": ["Dhonnobad for letting me unburden myself about {name}. The pressure has eased."],
  "talk_re_relationship_tough": ["All right, after prayers tonight {name} and I will settle it properly. Thank you for the push."],
  "arc_cracks": ["Bess Tolliver on the Drowned Row says that when the water came up, a foreign woman ran down the street waving a red flag and shouting in a language nobody knew, {player}. Everybody understood her anyway."],
  "arc_turn": ["It was Rokeya, {player}. She warned the whole Drowned Row and got every family onto the roofs, and afterwards she nursed them through the fever at the Families' Landing until it took her too."],
  "arc_become": ["Her flag flies on the pole at the Families' Landing now, {player}, beside my own, with both our names in the hem. She did her work as she always did it, to the very end. I'm proud of her, and I'll keep riding for both of us."],
  "arc_failed": ["Please, not about Rokeya, I cannot. Ask me about the weather instead."],
  "alt_turn": ["I rang the bell nine times yesterday, {player}, and there was no storm at all. I can't stop listening for the wind."],
  "alt_become": ["I'll stay in Menethil a while and ring the bell. Please, go on without me, and I'll warn you if the sky turns."],
  "g_roast_after": ["That was a disaster, brothers and sisters, and I love every one of you, and Rokeya would have shouted at us all."],
  "g_after_wipe_after": ["Everybody here, everybody counted twice, and the day is a blessing whatever happened."],
  "g_toast_after": ["To Rokeya, who carried the warning to the very end. Please say aloud the names of the ones you've lost as well, so they're heard."],
  "g_crew_after": ["This is my team now, brothers and sisters, and I'll ride out into any storm with you."],
  "g_quiet_line_after": ["I tied a little red ribbon from her flag to my handlebars, so she rides with me on every warning. My sons would say that's sentimental. They'd be right, and I don't mind."],
  "g_loved_after": ["Dhonnobad, everybody, truly. Sit, please, Celeste sent gumbo and there's tea."],
  "g_roast_alt_after": ["Bad, all of it. The programme director would have taken away our bicycles."],
  "g_after_wipe_alt_after": ["Up, back to it, and please, no questions about how I feel."],
  "g_toast_alt_after": ["To the shelter on the embankment, and the families inside it, and the flag I left on the pole."],
  "g_crew_alt_after": ["You'll do as a team, I suppose. I've trained worse in a single morning."],
  "g_quiet_line_alt_after": ["The autumn cyclone season will be starting at home about now, by my reckoning. Somebody else is riding my bicycle."],
  "g_loved_alt_after": ["Yes, yes, dhonnobad. Where did I put the bell rope?"],
  "lately_lean": ["Says Rokeya's name in his prayers aloud now, and smiles afterwards."],
  "lately_lean_alt": ["Rings the warning bell on the Drowned Row at the smallest cloud, and doesn't sleep."],
  "lately_set": ["Visits the Families' Landing every Friday and comes back quiet and calm."],
  "lately_set_alt": ["Reads the sky every hour of the day and night, and warns the crew about every breeze."],
  "lately_done": ["Teaches the crew his flag signals at the fire, and laughs when they get them backwards."],
  "lately_done_alt": ["Stays in Menethil ringing the bell for days, and sends word he's needed."],
  "lately_failed": ["Won't speak of home at all now, and looks only at the sky."],
  "t_raise": ["A question for the fire, brothers and sisters, and the weather man answers last: {topic}",
              "Please, everybody, one honest answer each: {topic}"],
  "t_react_warm": ["Ah, {name}, that warms me like a glass of tea."],
  "t_react_laugh": ["Ha, {name}, my sons would repeat that for a week!"],
  "t_react_tease": ["Please, {name}, that's the answer you'd give the programme director. Now the real one."],
  "t_react_same": ["{name}, you've said my answer before I could, nearly to the letter."],
  "t_ask_player": ["Your turn, {player}, please, and take your time, the sky is clear tonight."],
  "t_guess_player": ["I'd wager my flag {player} gives a soft answer and then studies their sandals."],
  "topic_miss_most": ["Friday evening on the beach road with Rokeya on the back of the bicycle, the fishing boats coming in with their painted bows, and a glass of sweet tea at her sister's house."],
  "topic_first_night": ["I stood on Menethil's boardwalk all night in the rain ringing a bell I'd found, warning a town that had already flooded. Celeste brought me gumbo at midnight and took the bell away very gently."],
  "topic_worst_shift": ["A signal ten in 2007, riding through the rain with the megaphone for nineteen hours, and one old fisherman who refused to leave his boat. I sat in the boat with him until he agreed. We both lived."],
  "topic_last_meal": ["Parata and a cup of tea from the stall on the embankment at dawn, standing up, with the flag under my arm."],
  "topic_useless_skill": ["I can tell a signal three wind from a signal four by the sound it makes in the palm trees. There are no palm trees in Menethil."],
  "topic_here_better": ["Here the storms are smaller, and nobody needs a bicycle to warn them. That's a blessing, and I'm grateful for it."],
  "topic_kid_trouble": ["At twelve I climbed the signal pole at the port office to see the sea, and got stuck, and the whole port came out to watch my father get me down."],
  "topic_settle_down": ["A small house above the beach, a bicycle by the door, my sons visiting at Eid, and the radio on low for the bulletin."]
 },
 "history": [
  {"id": "the_signals", "stage": 0,
   "open": "In the programme there are ten signal numbers, {player}. One is a distant storm, three means prepare, and seven and above mean everybody goes to the shelter now.",
   "options": [
    {"text": "And people listen?", "reply": "Now they do. In 1970 and 1991 they didn't, or nobody told them, and hundreds of thousands died. Now we lose dozens. That's what the bicycles did.", "trust": 2, "impression": "listens"},
    {"text": "That sounds terrifying.", "reply": "It is, every time. But a frightened volunteer still rides, and a brave one who stays home is no use to anybody.", "trust": 2, "impression": "truth"},
    {"text": "You rode a bicycle into a cyclone?", "reply": "Before it arrived, ideally. Sometimes the cyclone disagrees with the timetable.", "trust": 2, "impression": "jokes"}
   ]},
  {"id": "rokeya", "stage": 1,
   "open": "Rokeya is on the women's team, {player}. The men can't knock on every door in a conservative village, so the women go, and they go into the worst of it.",
   "options": [
    {"text": "What's she like?", "reply": "Small, fierce, and never wrong. She has a whistle she uses on me when I talk too long at meetings.", "trust": 2, "impression": "listens"},
    {"text": "She sounds braver than you.", "reply": "She is, and she'd tell you so, and so would I. I'm the one with the megaphone. She's the one who goes inside.", "trust": 2, "impression": "jokes"},
    {"text": "She was at the shelter that morning.", "reply": "Bringing in the last families, the ones who'd refused to leave. If anybody was going to get them inside, it was her.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "grandfather", "stage": 2,
   "open": "My grandfather was a fisherman, {player}. In April 1991 the cyclone came at night and nobody in our village heard a warning, because nobody gave one.",
   "options": [
    {"text": "I'm sorry.", "reply": "Dhonnobad, my brother, truly. I was nineteen. I helped bury people for a week, and on the eighth day I asked the government man how to become a volunteer.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about him.", "reply": "He sang to the fish, very badly, and said they swam into the net to make him stop. He gave me my first bicycle.", "trust": 2, "impression": "listens"},
    {"text": "You don't need to say more.", "reply": "No, please, I'd like to. A name spoken aloud is a name that's still being warned for.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Only you will hear this, {player}. Every evening when I ring the bell, I'm hoping a woman in a green sari will look up and know the sound.",
             "options": [
              {"text": "Then I'll listen for her too.", "reply": "Dhonnobad, my brother, truly. Two people listening hear twice as far.", "trust": 3},
              {"text": "If she's here, we'll find her.", "reply": "Inshallah, we will. Now please excuse me, I need to look at the sky for a moment.", "trust": 3}
             ]},
  "sworn": {"open": "We're sworn, then, you and I. In the programme, the volunteer who rides beside you is closer than a brother, {player}, because you trust them with every village.",
            "options": [
             {"text": "I'll ride beside you.", "reply": "I know you will, because I've watched how you ride.", "trust": 3},
             {"text": "Even into a signal ten?", "reply": "Then most of all, because that's when it matters who rides beside you.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel has been hanging in the sky for days, {player}, like a storm that won't break. Shall we let it rain and be done?",
                 "options": [
                  {"text": "Let it rain.", "reply": "Alhamdulillah, then the sky is clear, and we never speak of it again.", "trust": 3},
                  {"text": "Only if you make tea.", "reply": "Find me milk, sugar and strong leaves, and I'll make tea for the whole crew, sweet enough to make your teeth sing.", "trust": 3}
                 ]}
 }
}
