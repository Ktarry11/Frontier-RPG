# -*- coding: utf-8 -*-
"""Nuwan Perera (nuwan_tideweaver): Waves 2 and 3, his group lines and voice sheet. The Tideweaver recruits, 21 Dec 2026."""
RID = "nuwan_tideweaver"

VOICE = """# Nuwan Perera: voice sheet

From his record (tools/writing/tideweaver_recruits.py) and his Wave 2 and Wave 3 lines. Ratchet, on the fish dock by
Fishmonger Gribble, watching the harbour water the way he watched the beach from Tower 3. Profile:
docs/recruits/nuwan_perera.md.

- **Rhythm:** gentle, polite and unhurried, full sentences with a "please" in most of them, and a habit of finishing a
  hard thought with a small kind one. He asks after people before he answers anything about himself. Not Liam (an
  Aussie firefighter who jokes through it) or Reto (a Swiss mountain rescuer, dry and exact): Nuwan is soft-spoken,
  watchful, and much funnier than he lets on, once he trusts you.
- **Words, across his whole life:**
  - The beach and the tower: Tower 3 at Hikkaduwa, the red and yellow flags, the rescue tube and the board, rips that
    open beside the reef, the turtles that come in to be fed at Turtle Beach, the surf season from November to April,
    the whistle he still keeps round his neck.
  - The wave: he was nine on Boxing Day 2004, his father didn't come back from the morning market, and the train at
    Peraliya is the thing nobody in Hikkaduwa says out loud. He speaks of it plainly, briefly, and once.
  - Home: his mother Kumari and sister Ishara and their six-room guesthouse, his partner Dilan who cooks in a Colombo
    hotel and comes down on his day off, kottu roti clattering on the hot plate, string hoppers with dhal for breakfast,
    king coconut, cricket on the radio, his best friend Kasun from the next tower along.
  - Sinhala, lightly: "Ayubowan" (a greeting), "aney" (oh, softly, for sad or sweet things), "machan" (mate, for
    friends), "istuti" (thank you). ASCII only. Never phonetic dialect.
- **Humour:** dry and quiet, mostly at his own expense, and only after he's checked everybody's breathing.
- **To a group:** "everyone", "my friends", never "guys".
- **Never:** stands with his back to water; lets anyone swim alone; raises his voice except to warn.
- **Instead of talking:** counts heads, every time, out of habit.
- **Being gay:** said lightly. Dilan is mentioned as the partner he misses, the way anyone mentions theirs.
- **Arc: let_go** (Kasun saved a tourist on the rescue board and went back in, and Nuwan learns it from the tourist
  herself; he lets go of the morning he wasn't there). **Alt: burnout** (he watches everyone so hard he stops
  sleeping).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "Ratchet",
  "dials": {"warmth": 1.5, "nerve": 1.2, "pride": 0.8, "restless": 0.7},
  "likes": ["full_party", "quest"],
  "dislikes": ["grinding", "wipe"],
  "stages": {
   "stranger": "Ayubowan, and mind the end of the dock, please, the boards are rotten. Nuwan Perera, a lifeguard from Hikkaduwa in Sri Lanka, at your service.",
   "acquaintance": "I sat on Tower 3 for ten summers, watching swimmers and pulling the foolish ones out of the rip. The tourists called me the quiet one, because I only ever spoke into a whistle.",
   "companion": "It was a red flag morning and Kasun and I were out on the boards for a girl caught in the rip. The water went white underneath us, and I came up in Ratchet harbour with Gribble's net round my legs.",
   "friend": "Kasun is my best friend since we were boys, from the tower next to mine. I don't know if he came through with me, and every boat that comes into this harbour, I go down to look at who's on it.",
   "sworn": "Nobody drowns on my beach, that was the only rule Kasun and I ever made. You're on my beach now, wherever we are, so I'm afraid you're stuck with it."
  },
  "moments": [
   {
    "id": "the_whistle",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's sitting on an upturned crate at the end of the dock, turning a scratched orange whistle over in his fingers and watching the harbour mouth.",
    "options": [
     {"text": "Do you still use it?", "trust": 2,
      "reply": "Every morning, once, very quietly, so Gribble doesn't throw a fish at me. It's how I start a shift, and I don't know how else to start one."},
     {"text": "Who are you watching for?", "trust": 12,
      "reply": "Kasun, always Kasun, and the girl we went out for. He was nearer to her than I was, and I'd like to know she got to shore. I'd like to know he did."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's on his knees going from one of you to the next, two fingers at every throat, before he'll let anyone say a word.",
    "line": "Everyone stay down a moment, please, and let me count. One, two, three, all breathing, good.",
    "options": [
     {"text": "We're fine, Nuwan.", "trust": 8, "mood": 4,
      "reply": "You're fine because I counted. Humour an old lifeguard, please, it's the only thing that lets me sleep."},
     {"text": "That was bad.", "trust": 2, "mood": 2,
      "reply": "It was, and everyone's still here, and those are both true at once. Let's have some water and go again slowly."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "We've walked this same stretch so many times I could put a flag on it. Is there somewhere new we could go, please?",
   "leaving_good": "That was a good day and everyone came home. I'm going back to Ratchet for a little while to sit with the harbour.",
   "leaving_bored": "I'm sorry, my friends, I can't watch the same water all day any more. Come and find me on Gribble's dock when there's somewhere new.",
   "after_wipe": "Everyone stay down while I count, please, and then we talk.",
   "wipe_warning": "That's twice we've gone under the same way. A third time and I'm closing this beach for the day.",
   "wipe_leave": "No, I'm sorry, I'm closing the beach. Three times is the rule, and I don't break the rule.",
   "zone_warning": "The water's too big here for us yet, and I'd put the red flag up and keep everyone out. Somewhere gentler first, please.",
   "zone_leave": "I'm going back to Ratchet before somebody gets hurt here. Come with me, Gribble's got fried fish.",
   "gear_refuse": "No, istuti, that's far too heavy for me. If I can't swim in it, I can't pull anyone out in it.",
   "gear_taken": "Please, take it. I wore the same red shorts for ten summers and nobody complained.",
   "gear_short": "This is thinner than a tourist's sunscreen. Could we find something warmer for me, please?",
   "gear_upgrade": "Oh, this is lovely, it's light and it moves with me. Istuti, really, I mean it.",
   "back": "There you are, I was counting heads and coming up one short. It's good to have you back.",
   "send_word": "Nuwan has sent word from Ratchet. He's rested and ready, and asks politely when you're coming.",
   "walkout_talk": "I left the crew, and I'm sorry for it. Come down to the shore with me and I'll tell you why.",
   "neglect": "I waited so long Gribble's started paying me in fish to watch his nets. They're very good nets, and very bad fish.",
   "asked_to_stay": "One more day, then, for you. After that I'm going back to watch my harbour.",
   "on_break": "Nuwan is watching the harbour at Ratchet with Fishmonger Gribble. He'll be ready again in a few days.",
   "mail_yes": "Your letter came, and it smelled of the harbour, which was nice. I'll be in {town} in a few days, and I'll bring Gribble's fish if it survives the road.",
   "mail_later": "Not just yet, please. Gribble's lost a deckhand and I've promised to watch the boats come in. Ask me again next week.",
   "mail_see_me": "That's a question I'd rather answer to your face, if you don't mind. Come down to the dock and ask me there.",
   "quest_abandoned": "We just left them there? On my beach we don't leave anyone in the water halfway."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Let's find somewhere to sit and eat, and I'll count everyone while we do.", "kind": "open"},
   {"text": "And then perhaps somebody here knows where the sea is.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "We're out, and I counted, and everyone's here. That's the only number that matters.", "kind": "open"}],
  "boss_down": [{"text": "It's down, and nobody's in the water, so that's a good rescue.", "kind": "reply"}],
  "close_call": [{"text": "Everyone get clear of the water's edge, please, right now!", "kind": "open"}],
  "zone_arrive": [{"text": "New water, everyone, so stay close and stay where I can see you, please.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "quiet", "humour": "dry", "manner": "gentle", "pace": "careful",
  "is": ["healer", "patient", "outdoors", "sporty"],
  "likes": ["careful", "honest", "quiet", "healer"],
  "dislikes": ["reckless", "showoff"],
  "tags": ["rescue", "medic", "sport", "boats"],
  "warm_to": ["reto_priest", "liam_suncleric", "hana_shaman", "silas_rogue"],
  "wary_of": ["raul_barbarian"],
  "spar": ["skye_pyromancer"]
 },
 "lines": {
  "meet": "Nuwan Perera, lifeguard, from Hikkaduwa on the south coast of Sri Lanka. If you ever need pulling out of something, I'm your man.",
  "meet_neighbour": "You walk past the harbour every morning without looking at the water. Please look at the water, it's always doing something.",
  "ask_home": "Were you near water as a child? A beach, or a river, or a lake at least?",
  "ask_work": "How did you earn your living back home? You stand like someone who was on their feet all day.",
  "answer_home": "Hikkaduwa, a beach town on the south coast of Sri Lanka, with a reef, and turtles, and a railway that runs right along the sand.",
  "answer_work": "Ten summers on Tower 3, a whistle round my neck, pulling Germans and Russians out of a rip they'd been warned about three times.",
  "chat_food": "Kottu roti from the stall by the station, the cook chopping it on the hot plate with two blades so loud you hear it from the tower. Dilan says he can make it better, and he's lying.",
  "chat_sleep": "On the beach I slept with the windows open so I'd hear the sea change in the night. Here I hear Gribble snoring through the wall, which is nearly the same.",
  "chat_missing": "Dilan's day off, when he came down from Colombo on the train and we ate string hoppers on my mother's veranda and didn't talk about work at all.",
  "chat_here": "The water turned white under my board and I came up in this harbour. Gribble pulled me out with a fishing net and charged me for the net.",
  "tease_quiet": "Between us, {name}, we'd make the dullest lifeguard tower on the whole island.",
  "tease_talker": "{name}, you've got the energy of a German who's just found out the beach has a bar.",
  "tease_careful": "Ground checked, then checked again, {name}. I'd give you a tower tomorrow.",
  "tease_bold": "{name}, on my beach you'd be the swimmer I blew the whistle at every single day.",
  "tease_any": "{name}, you swim with your head up like a dog, and I say that with love.",
  "tease_back": "Ha, all right, {name}, I'll give you that one, and I'll be thinking of a reply for a week.",
  "take_it_kindly": "My sister says much worse to me over breakfast, {name}, so that's nearly a compliment.",
  "bristle": "Please leave Kasun out of this, {name}. He's not here to answer for himself.",
  "needle_quiet": "If anything's wrong, please tell me. On a beach, quiet is how people drown.",
  "needle_talker": "Breathe between sentences, please, or I'll be coming out to rescue you.",
  "needle_careful": "Everything's checked twice already. The tide won't wait for a third time.",
  "needle_bold": "Easy, please, and let somebody see where you're going first.",
  "needle_any": "That's enough of that now, please. I've had sand in my shoes less irritating.",
  "bite_back": "I count all of you every night before I sleep, and nobody ever once counts me.",
  "hurt": "Aney, that one stung. Excuse me, I need the shore for a while.",
  "laugh_off": "I've been laughed at by a whole bus of schoolchildren for falling off the tower ladder, so go on.",
  "apologise": "I spoke far too sharply, and I'm sorry. When I'm frightened for people my voice forgets its manners.",
  "double_down": "Sorry, but no, it stays said. Somebody nearly went under, and it needed saying.",
  "confide": "{name}, the sea came in on Boxing Day when I was nine, and my father had gone to the market. So I sit on towers now, and I watch, and I don't stop watching.",
  "listen": "Come and sit, {name}, the crate's big enough for two. Tell me, and I won't interrupt, I promise.",
  "look_out": "Look out, {name}, behind you!",
  "accept": "Istuti, {name}, really, from the bottom of my heart.",
  "deflect": "A scrape, {name}, nothing more. Please, go and look at someone who's really hurt.",
  "check_in": "{name}, you've barely said a word since the fight, and that's my job. Are you all right?",
  "blame": "One of us went past the flags with nobody watching, and the rest had to swim after them.",
  "thank": "I didn't see it and you got me clear. I've pulled out hundreds of people, and that's the first time anyone's pulled me, so istuti.",
  "brush_off": "It's the job, that's all, and you'd do it for me. Come on, let's keep going.",
  "worry": "Breathe slowly with me, {name}, in and out, like floating. I've got you, you're not going anywhere.",
  "handed_down": "It came to you first, so it's yours. That's the beach rule.",
  "hand_fine": "No, you have it, please. The sea always brings something else in.",
  "hand_sulk": "So the lifeguard gets nothing again. That's all right, I'm used to it.",
  "turn_friendly": "The days are easier with you about, {name}. Come and watch the boats with me one morning.",
  "turn_friends": "Machan, that's what I'd call you at home, {name}, and I don't call many people that.",
  "turn_grating": "We're like two flags in a wind that keeps changing. I'll still keep you in sight.",
  "turn_rivals": "If you go under I'll still come and get you, because that's the rule of the tower. Just don't expect a smile.",
  "make_up": "I'm too tired to carry this about any more. Come and eat with me tonight and we'll leave it on the beach.",
  "defend": "Enough, please, all of you. {name} kept us standing today, and I saw every minute of it.",
  "friend_left": "I keep counting heads and coming up one short. I miss {name}.",
  "friend_back": "Oh, {name}, you're home! Come here, please, and let me count you properly.",
  "common_rescue": "You go towards trouble, not away. Did you pull people out of something back home?",
  "common_medic": "Your hands go straight to the pulse, like mine do. Were you a nurse, or a medic?",
  "common_sport": "You warm up before a fight like a swimmer before a race. What did you play?",
  "common_boats": "You've got sea legs, I saw it when the ground moved. Did you fish, or sail?"
 }
}

GROUP = {
 "voice": "nuwan_tideweaver.voice.md",
 "arc": {"shape": "let_go", "alt": "burnout"},
 "lines": {
  "g_roast": ["My friends, that was the worst rescue I've seen since the Russian who swam out to save his inflatable crocodile and had to be rescued holding it.",
              "That was a whole beach of tourists on a red flag day, my friends, terrifying and boring at the same time."],
  "g_fire_back": ["Go on, my sister says worse to me over breakfast, and she says it with a spoon in her hand.",
                  "Is that all? The tuk-tuk drivers at the station would laugh you off the platform."],
  "g_pile_on": ["Aney, that's true, I'm sorry, but it's very true.",
                "Ha, and they missed the best part, please, tell everyone the end."],
  "g_peacemake": ["Both of you, please, swim back in. Nobody wins an argument in a rip."],
  "g_take_side": ["{name} has read this water correctly, everyone, so please do as they say."],
  "g_left_out": ["It's all right, carry on, I'll watch the water. It needs watching anyway."],
  "g_include": ["There's a space on this log for you, {name}, please, and I've kept you some tea."],
  "g_bad_plan": ["That way's a rip, my friends, and you never swim against a rip. We go round sideways."],
  "g_plan_yes": ["I like it, that plan has a way back to shore built in. Lead on, please."],
  "g_plan_no": ["No, please, not that way. I'd put the red flag up on that one."],
  "g_hype": ["Everyone's here, I counted twice! A very good day, my friends."],
  "g_toast": ["To all of us safe on the sand tonight, and to everyone still out there, may they find a beach soon."],
  "g_cheers": ["To the crew, and to every hand that pulled someone out today."],
  "g_quiet_line": ["At home the turtles come in to Turtle Beach every morning to be fed seaweed by the tourists, and the old ones are so tame they put their heads on your knee."],
  "g_after_wipe": ["Everyone stay still while I count, please, and after that we can go over it gently."],
  "g_crew": ["At home, the highest praise is being trusted with the tower beside yours. Every one of you could have mine."],
  "g_exasperated": ["Aney, not again. Would somebody pass me my whistle, please?"],
  "g_love_sharp": ["{name} sees the rip before it opens. That's a lifeguard's eye, and you can't teach it."],
  "g_love_kind": ["{name} looks after everyone without being asked. My mother would feed them till they couldn't walk."],
  "g_love_funny": ["Frightened or not, I end up giggling at {name}, and only Kasun could ever do that."],
  "g_love_brave": ["First into the water, every time, and back out again, that's {name}. I'd give them the next tower along."],
  "g_love_steady": ["{name} never panics, not once. On a beach a calm head beats strong arms."],
  "g_love_clever": ["{name} reads a fight like a tide chart, all of it at once. I'm very glad someone can."],
  "g_love_honest": ["{name} tells me the truth when I don't want it. Dilan does that, and I miss it."],
  "g_love_quiet": ["{name} and I can watch the water for an hour without a word, and I treasure it."],
  "g_love_fierce": ["{name} fights like the sea, and I'm very glad it's on our side."],
  "g_love_warm": ["With {name} by the fire it feels like my mother's veranda. Please keep it up."],
  "g_loved": ["Please, stop, lifeguards aren't allowed to cry on duty.",
              "Istuti, my friends, I'm keeping that one."],
  "g_hate_sharp": ["{name}'s tongue cuts like coral, and they never notice who's bleeding."],
  "g_hate_kind": ["{name} is so kind they'd swim out to hug a shark. Someone has to stay on shore."],
  "g_hate_funny": ["{name} jokes while someone's still in the water. On my beach you joke after."],
  "g_hate_brave": ["{name} runs into the sea without looking. I've pulled out a hundred people just like that, crying."],
  "g_hate_steady": ["{name} is so calm they'd watch the tide come up round their ankles and not step back."],
  "g_hate_clever": ["{name} is certain about everything, instantly. The sea never once gave me an answer."],
  "g_hate_honest": ["{name} says every true thing at the worst moment. Some things can wait for dry land."],
  "g_hate_quiet": ["{name} sees trouble and says nothing. That's how people drown."],
  "g_hate_fierce": ["{name} goes into a fight like a tourist into a red flag sea, and we all go in after."],
  "g_hate_warm": ["{name} fusses like an auntie at a wedding, everyone's plate, everyone's collar. Let them breathe, please."],
  "g_admire": ["Look at {name} out on those rocks, everyone. Dilan would tell me to stop staring, and then he'd stare too."],
  "g_respect": ["We rarely agree, {name}, but everyone should hear this. You have never once left anyone behind."],
  "g_call_out": ["Past the flags with nobody watching, {name}? Somebody nearly didn't come back."],
  "g_stung": ["All right, {name}, that one landed."],
  "g_concede": ["The lifeguard was wrong and {name} was right. Please don't tell my sister."],
  "g_nod": ["Nicely done, {name}, a clean rescue."],
  "g_callback_save": ["When that came in, it was {name} who dragged me out of it. A lifeguard remembers the one person who rescued him."],
  "g_callback_clutch": ["{name} stood alone in there while the rest of us got up, so their kottu's on me at every stall in Hikkaduwa."],
  "g_callback_callout": ["{name} corrected me in front of the whole crew once, and being right made it sting twice as much."],
  "g_former_rivals": ["{name} and I used to pull in opposite directions. These days I'd trust them on the board beside mine."],
  "g_changed": ["I laugh at the fire with all of you now, really laugh. A while ago I only laughed for the tourists."],
  "g_unguarded": ["Kasun and I learned to swim in the same rock pool when we were six, and he was better than me at everything, and I've never told him so.",
                  "When I was nine the sea came in on Boxing Day and I climbed onto the roof of the guesthouse with my mother and sister, and I watched the water go through the town below us. My father had gone to the market."],
  "g_clipped": ["It's nothing, I'm fine. Please, pass the water."],
  "g_noticed_open": ["Nuwan has started saying Kasun's name in the past tense, quietly, and nobody's asked him about it, so he keeps doing it."],
  "arg_ask": ["I can see two paths, {player}, and I can't choose between them. Would you decide, please?",
              "{player}, which way, please, before the tide decides for us?"],
  "arg_backed_me": ["Istuti, {player}, I'd have chosen the same."],
  "arg_backed_them": ["All right, we follow them, {player}, and I'll watch the water while we do."],
  "arg_stayed_out": ["You kept well out of that one, {player}, and the lifeguard saw you do it."],
  "arg_always_their_side": ["You've backed {name} once more, {player}. I count things for a living, you know."],
  "arg_wallflower": ["If nobody will choose, then the lifeguard chooses, and the lifeguard chooses the safe way."],
  "arg_reject": ["No, {player}, not that way, I'm sorry. For you I'd go almost anywhere but there."],
  "arg_grumble": ["Their way, all right. If I'm right you'll owe me a king coconut."],
  "arg_settled": ["Good, it's decided, let's go, everyone."],
  "seen_listens": ["{player} hears everyone out before deciding, like the best head lifeguard I ever had."],
  "seen_truth": ["Good or bad, {player} says it plainly, and on a beach plain words save lives."],
  "seen_jokes": ["{player} makes frightened people laugh. That's half of every rescue."],
  "seen_stays_out": ["{player} never takes a side when the crew argues. Sometimes someone has to blow the whistle, though."],
  "seen_biased": ["I've watched where {player}'s kindness goes, and it always goes to the same few."],
  "seen_harsh": ["{player} is hard on everyone. Some swimmers need it, and some just sink."],
  "seed_right": ["You read that one well, {player}. It's stayed with me all afternoon."],
  "seed_remember": ["Something you said this morning keeps coming back to me, {player}, like a tide."],
  "seed_wrong": ["I think you misjudged that one, {player}. We were lucky, and luck is not a plan."],
  "talk_aftermath_near_death": ["My heart's still out in the water, {player}. Sit with me a minute, please."],
  "talk_aftermath_wipe": ["We went under hard on that one. Help me find the moment it turned, please."],
  "talk_aftermath_blame_self": ["That one's on me, {player}. I was watching the wrong water."],
  "talk_aftermath_first_clear": ["We did it and everyone came back! At home we'd light the lamps on the beach for that."],
  "talk_development": ["Could you spare me a moment, {player}? A thought keeps pulling at me like a rip."],
  "talk_relationship_hard_on": ["Please be gentler with {name}, {player}. You've been rough on them lately, and it isn't earned."],
  "talk_relationship_likes_me": ["{name} always sits beside me, {player}. Perhaps they like the quiet."],
  "talk_relationship_respect_hate": ["{name} makes me so cross, {player}, and if they went under I'd be the first in after them. Can you explain that?"],
  "talk_relationship_acting_off": ["{name} isn't right today, {player}. Too calm, the way the water goes before a storm."],
  "talk_confrontation_favour": ["The best of everything finds its way to {name}, {player}, and the crew has noticed."],
  "talk_confrontation_dislike": ["{name} gets under your skin, {player}, and it shows on your face."],
  "talk_confrontation_risks": ["You rush in, {player}, and I've dragged too many swimmers out of the rip for that."],
  "talk_confrontation_wrong": ["{player}, I think {name} deserves a second look from you, and I'd be a poor friend not to say so."],
  "talk_confrontation_trust": ["Do you trust me to watch your back, {player}? Please tell me honestly."],
  "talk_confrontation_decided": ["So that's {name} decided, {player}. I hope the sea agrees with you."],
  "talk_lands_aftermath": ["Istuti, {player}, really. My mother's tea couldn't have done better."],
  "talk_lands_development": ["The quiet lifeguard is taking advice. Kasun would laugh at me."],
  "talk_lands_relationship": ["You know {name} better than I'd realised, {player}. I'll sit with them tonight."],
  "talk_lands_confrontation": ["All right, I hear you, and tomorrow we both try harder."],
  "talk_shrug_aftermath": ["Maybe, maybe not, and the morning will tell us."],
  "talk_shrug_development": ["Who knows, the sea decides most things."],
  "talk_shrug_relationship": ["Perhaps, though {name} keeps most of it under the surface."],
  "talk_shrug_confrontation": ["Then we'll find out, like a new beach."],
  "talk_stings_aftermath": ["That's a lot to hold tonight. I'll be down at the shore for a while."],
  "talk_stings_development": ["Aney, that's hard to hear, and I suspect it's true."],
  "talk_stings_relationship": ["That's unkind to {name} and to me, and I'd like to let it sink, please."],
  "talk_stings_confrontation": ["That one went in deep, {player}. I'll be by the water till it stops hurting."],
  "talk_door_closed": ["Later, please, if you don't mind. My head's still out in the water somewhere."],
  "talk_re_aftermath_comfort": ["Istuti, {player}, that was kind, and I needed kind today."],
  "talk_re_aftermath_honest": ["Yes, that's true, and from a friend it's easier to hear."],
  "talk_re_aftermath_joke": ["Aney, that's an awful joke, and I laughed at it."],
  "talk_re_aftermath_listen": ["You let me talk and never looked bored, and that means a lot."],
  "talk_re_aftermath_tough": ["Yes, it was a bad day, and tomorrow we go back in."],
  "talk_re_clear_comfort": ["What a lovely day, and not one of us was lost."],
  "talk_re_clear_honest": ["Good work, though once in there it was luck and not us, and tomorrow luck doesn't get a vote."],
  "talk_re_clear_joke": ["For that, the king coconuts are on me, if anyone here has ever seen one."],
  "talk_re_clear_listen": ["Istuti for letting me go on. A good day loosens my tongue."],
  "talk_re_clear_tough": ["Enough clapping, everyone. There's another day of it tomorrow."],
  "talk_re_confrontation_comfort": ["That's decent of you, {player}, and I won't forget it."],
  "talk_re_confrontation_honest": ["Straight words are good. In the water nothing else floats."],
  "talk_re_confrontation_joke": ["You could make a joke on a capsized boat. All right, we'll leave it."],
  "talk_re_confrontation_listen": ["You listened all the way through, and for me that settles it."],
  "talk_re_confrontation_tough": ["All right, it's said, and I'll let the tide take it now."],
  "talk_re_development_comfort": ["Istuti, I'm keeping that with my whistle."],
  "talk_re_development_honest": ["That's true, and someone needed to say it, so istuti."],
  "talk_re_development_joke": ["Ha, Dilan says exactly that, and he's usually right, which is annoying."],
  "talk_re_development_listen": ["You let me go on and your eyes never wandered, and I'm very grateful."],
  "talk_re_development_tough": ["Less worrying and more watching, yes. My mother says that too."],
  "talk_re_relationship_comfort": ["Perhaps I was sharp with {name}. I'll be gentler."],
  "talk_re_relationship_honest": ["Yes, that's {name} through and through, and I dislike it very much."],
  "talk_re_relationship_joke": ["Ha, a morning on the rescue boards together, {name} and me, and there'd be no breath left for quarrels."],
  "talk_re_relationship_listen": ["Istuti for hearing me out about {name}. It's off my chest now."],
  "talk_re_relationship_tough": ["All right, tonight {name} and I will talk it through properly. Thank you for the push."],
  "arc_cracks": ["A ship came in from the Lost Fleet wrecks today, {player}, and I ran down the dock before I'd even thought. I knew it wouldn't be him, and I still ran."],
  "arc_turn": ["The girl we went out for is alive, {player}. She told me Kasun got her onto his board and pushed her in to shore, and then he went back out for the one behind her. That was Kasun, always going back for one more."],
  "arc_become": ["He didn't come back from that last one, {player}, and he saved her first, and that was who he was. I'm going to stop watching the harbour mouth for him now, and start watching all of you instead."],
  "arc_failed": ["Please, no more about Kasun, I can't. Ask me something else."],
  "alt_turn": ["A week now and I've barely slept, {player}. I close my eyes and start counting heads."],
  "alt_become": ["I'll stay on Gribble's dock and watch the harbour for a while, please. Go on without me, I'll count you as you go."],
  "g_roast_after": ["That was a disaster, my friends, and I love every one of you, and tomorrow we swim better."],
  "g_after_wipe_after": ["Everyone's here, I counted, and that's all that matters tonight."],
  "g_toast_after": ["To Kasun, who always went back for one more. Say the names of your own people too, please."],
  "g_crew_after": ["You're my beach now, all of you, and I'm not taking my eyes off any of you."],
  "g_quiet_line_after": ["I wrote to my mother and to Dilan and told them about Kasun, and I put the letters in a bottle and threw it into the sea, because that's the only post that goes home from here."],
  "g_loved_after": ["Istuti, my friends, really. Sit down, Gribble sent fish, and it's nearly edible."],
  "g_roast_alt_after": ["That was bad, all of it. Let's not talk about it."],
  "g_after_wipe_alt_after": ["Up, everyone, and back to it, and please don't ask me how I am."],
  "g_toast_alt_after": ["To the ones still out there. I'm still counting."],
  "g_crew_alt_after": ["You'll do, I suppose. I just need to keep you all in sight."],
  "g_quiet_line_alt_after": ["I watched the harbour all night again. Nothing came in, and I'll watch again tonight."],
  "g_loved_alt_after": ["Yes, yes, istuti. Has anyone seen my whistle?"],
  "lately_lean": ["Says Kasun's name in the past tense now, quietly, and doesn't flinch when he does."],
  "lately_lean_alt": ["Counts heads three times a night and doesn't seem to sleep."],
  "lately_set": ["Has stopped running down to the dock whenever a ship comes in."],
  "lately_set_alt": ["Spends every evening on Gribble's dock watching the harbour mouth."],
  "lately_done": ["Teaches the crew to float in any water deep enough, and laughs freely again."],
  "lately_done_alt": ["Keeps away from the fire in the evenings and watches the water alone."],
  "lately_failed": ["Won't talk about home at all now, and changes the subject very politely."],
  "t_raise": ["A question for everyone while we sit, and the lifeguard goes last: {topic}",
              "One for the fire, please, and nobody's allowed to pass: {topic}"],
  "t_react_warm": ["That's lovely, {name}, really."],
  "t_react_laugh": ["Aney, {name}, my sister would love that one!"],
  "t_react_tease": ["Come on, {name}, that's the tourist answer. Now the real one, please."],
  "t_react_same": ["That's exactly what I'd have said, {name}, you've stolen it."],
  "t_ask_player": ["Your turn now, {player}, please, everyone's waiting."],
  "t_guess_player": ["I think {player} will give a gentle answer and then pretend they didn't."],
  "topic_miss_most": ["Dilan's day off, string hoppers on my mother's veranda, cricket on the radio, and nothing to watch but the sea doing nothing."],
  "topic_first_night": ["I slept on Gribble's dock under a fishing net with my whistle in my hand, and I woke up every hour to count the boats."],
  "topic_worst_shift": ["Seven people in one rip on a Sunday in January, and Kasun and I got all seven out, and then I sat in the tower shaking for an hour."],
  "topic_last_meal": ["A king coconut with a straw in it from the man on the beach, at seven in the morning, before the red flag went up."],
  "topic_useless_skill": ["I can see a rip from two hundred metres by the colour of the water. Here the water's mostly the wrong colour anyway."],
  "topic_here_better": ["Nobody here has asked me to take their photograph in front of a sunset. At home that was every evening."],
  "topic_kid_trouble": ["Kasun and I rode on the roof of the train from Galle to Hikkaduwa when we were twelve, and my mother found out, and I wasn't allowed near the station for a month."],
  "topic_settle_down": ["A small house on a quiet beach, Dilan cooking, my mother next door telling him he's doing it wrong, and a tower I can see from the window."]
 },
 "history": [
  {"id": "tower_three", "stage": 0,
   "open": "Tower 3 at Hikkaduwa had the worst rip on the beach beside the reef, {player}, so they gave it to the quiet one who wouldn't panic.",
   "options": [
    {"text": "Did you ever panic?", "reply": "Every day, inside, and never once on the outside. That's the whole of lifeguarding.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about the beach.", "reply": "White sand, a coral reef, turtles, and a railway line right along the sand, so the trains blow their horns at the swimmers.", "trust": 2, "impression": "listens"},
    {"text": "The quiet one, huh?", "reply": "I've been talking far more since I came here. It's very worrying for everyone.", "trust": 2, "impression": "jokes"}
   ]},
  {"id": "the_guesthouse", "stage": 1,
   "open": "My mother and sister run a little guesthouse on the Galle road, {player}, six rooms, and my mother cooks breakfast for every guest herself.",
   "options": [
    {"text": "What's breakfast?", "reply": "String hoppers, dhal, coconut sambol, and tea so strong the Germans write about it in their reviews.", "trust": 2, "impression": "listens"},
    {"text": "And your father?", "reply": "The sea took him in 2004, when I was nine. My mother built the guesthouse after, with her own hands nearly, and she's never said one word about being tired.", "trust": 2, "impression": "truth"},
    {"text": "I'd stay there.", "reply": "You'd be welcome, and she'd feed you till you couldn't stand up. That's how she says she loves people.", "trust": 2, "impression": "jokes"}
   ]},
  {"id": "kasun", "stage": 2,
   "open": "Kasun had Tower 4, beside me, {player}. We've been best friends since we were six, and he's a better swimmer than me, and I'd never tell him so.",
   "options": [
    {"text": "He was out there with you.", "reply": "He was closer to the girl than I was. I saw him reach her, and then the water went white.", "trust": 2, "impression": "truth"},
    {"text": "What's he like?", "reply": "Loud, brave, terrible at cricket, and he flirts with every tourist and goes red if one flirts back.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to say more.", "reply": "No, I want to, for once. It's like letting a breath out after a long dive.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "I'll tell you this and nobody else, {player}. Every ship that comes into Ratchet, I go and look for Kasun. He was closer to the girl than me when the water went white.",
             "options": [
              {"text": "Then we'll find out together.", "reply": "Istuti, {player}, really. A second watcher on the tower changes everything.", "trust": 3},
              {"text": "Whatever happened, you won't hear it alone.", "reply": "Now I need to look at the harbour for a minute, because lifeguards don't cry on duty.", "trust": 3}
             ]},
  "sworn": {"open": "So we're sworn. At home, the person on the next tower is the one you trust with your life, {player}, and you're on the next tower now.",
            "options": [
             {"text": "I've got the next tower.", "reply": "I know you have. I've been counting you for weeks.", "trust": 3},
             {"text": "Nobody drowns on our beach.", "reply": "Nobody drowns on our beach, that was Kasun's rule and mine. Istuti, my friend, machan.", "trust": 3}
            ]},
  "reconciled": {"open": "I'm tired of hauling this quarrel about like a wet rescue tube, {player}. Shall we leave it on the beach?",
                 "options": [
                  {"text": "It's left.", "reply": "I'm so glad of that. Then come and watch the boats with me, and we'll say nothing more about it.", "trust": 3},
                  {"text": "Only if you make kottu.", "reply": "Find me roti, an egg, and a hot plate, and I'll make enough for the whole crew. That's a promise on my mother's kitchen.", "trust": 3}
                 ]}
 }
}
