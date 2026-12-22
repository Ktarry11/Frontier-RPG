# -*- coding: utf-8 -*-
"""Urska Kranjc (urska_chronomancer): Waves 2 and 3, her group lines and voice sheet. The Caelora route, 18 Dec 2026."""
RID = "urska_chronomancer"

VOICE = """# Urska Kranjc: voice sheet

From her record (tools/writing/caelora_recruits.py) and her Wave 2 and Wave 3 lines. Lanternhang, among the Hangfolk,
lighting lanterns with Tamsin Wick. Profile: docs/recruits/urska_kranjc.md.

- **Rhythm:** a tour guide's patter worn smooth by repetition, then a dry jab at the end of it. Quick, exact, sarcastic,
  and very careful underneath, because in a cave careless people die. She explains things whether you asked or not, and
  she enjoys being right a little too much. Not Zofia (a guarded card player) or Owen (a gentle night driver): Urska is
  a guide who's said the same joke to forty thousand tourists and still times it perfectly.
- **Words, across her whole life:**
  - The cave: Postojna, twenty-four kilometres of passages, the cave train, the Concert Hall, stalactites that grow a
    millimetre in ten years, the olm (the blind white salamander that lives a hundred years and can go ten without
    eating), switching the lights off for the tourists. About a third.
  - Cave rescue: the volunteer team, stretchers through squeezes, the phone line laid down a passage, waiting.
  - Jaka, her twin, a mechanic and a climber, who was up in the car park that morning; her mother's guesthouse; the
    Karst, the bora wind, prosciutto and terrano wine, potica at Christmas.
  - Slovene, lightly: "joj" (oh dear), "no" (well), "bravo". ASCII only. Never phonetic dialect.
- **Humour:** sarcastic, a guide's deadpan, aimed at tourists and the careless, never at somebody frightened.
- **To a group:** "dear tourists" when she's teasing, "everyone" when she isn't.
- **Never:** touches a formation, lets anyone wander off a path, says Jaka might be dead.
- **Instead of talking:** counts heads, checks a light, listens to the dark.
- **Arc: thaw** (stops guiding everybody and lets somebody guide her). **Alt: fray** (the patter gets sharper and the
  care underneath wears through).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "Lanternhang",
  "dials": {"warmth": 0.9, "nerve": 1.4, "pride": 1.3, "restless": 1.0},
  "likes": ["dungeon", "new_ground"],
  "dislikes": ["grinding", "quest_abandoned"],
  "stages": {
   "stranger": "Welcome to Lanternhang, dear tourist, please keep your hands inside the basket. My name's Urska, and if you touch anything that's growing out of the rock, I'll know.",
   "acquaintance": "Postojna, in Slovenia. Twenty-four kilometres of cave, and I guided tourists through five of them, nine times a day, in four languages, for eleven years.",
   "companion": "My twin brother Jaka drove me to work that morning, because my car was in his garage again. He was going to wait in the car park and climb at the crag on the way home. Then I was down in the Concert Hall with sixty tourists, and the lights went white.",
   "friend": "Everybody who came through with me that day was underground. The cave came through, a piece of it, and we walked out of it into this. Jaka was up top, in daylight. I've asked every Earthborn I've met if they saw a man with a climbing rope and a bad haircut, and nobody has, and I keep asking.",
   "sworn": "In the cave, when the lights go out, you stand still and you wait for the guide's voice. You've been that voice for me more times than I can count. Now I'll be yours, for as long as there's dark."
  },
  "moments": [
   {
    "id": "the_torch",
    "stage": "friend",
    "when": "talk",
    "prompt": "She's taken a small head torch off her forehead and is turning it over, thumbing the cracked lens.",
    "options": [
     {"text": "That's from home, isn't it?", "trust": 12,
      "reply": "Jaka gave it to me for my thirtieth birthday. He said it was so I'd stop borrowing his. I've still got his old one in the guesthouse somewhere, and he's still got none."},
     {"text": "Why not get a better light?", "trust": 0,
      "reply": "Because a better light wouldn't be this one, dear tourist. Some things you don't upgrade."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe she's already counting heads out loud, the way she would after a cave train stopped in the dark.",
    "line": "Nobody moves until I've counted. One, two, three, four, good, everybody's here, now you can be frightened.",
    "options": [
     {"text": "Are you all right?", "trust": 8, "mood": 4,
      "reply": "I'm the guide, and the guide is always all right. Ask me again in an hour and you might get a different answer."},
     {"text": "Do you count heads everywhere?", "trust": 4, "mood": 3,
      "reply": "Every room I walk into, every time. Eleven years, and I never lost a tourist, and I'm not starting with you."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "We've seen this passage so many times I could give the tour backwards. Let's find one I haven't memorised.",
   "leaving_good": "That was a good tour, everyone, nobody touched anything they shouldn't. I'm going back to Lanternhang to help Tamsin with the lanterns for a while.",
   "leaving_bored": "Walking in circles is how people get lost in caves. Find me in Lanternhang when there's somewhere new to go.",
   "after_wipe": "Stay where you are, all of you, until I've counted. Then we find the way out together.",
   "wipe_warning": "Twice down now. In a cave you'd turn round after the first time, and the guide would be very cross with you.",
   "wipe_leave": "No, I'm going back up the ladder. I don't lead groups into the same hole three times.",
   "zone_warning": "This passage is above our level, and the dark knows it before we do. We should turn back.",
   "zone_leave": "I'm going back to Lanternhang, and you'd be sensible to follow the guide for once.",
   "gear_refuse": "No thank you, I know where every seam of this robe is, and that matters in the dark.",
   "gear_taken": "Take it, then. I've guided in worse, and in a wet anorak.",
   "gear_short": "This robe's as thin as the cave guidebook. Find me something heavier and I'll stand where it's needed.",
   "gear_upgrade": "Oh, that's very good work. Somebody took their time on this.",
   "back": "There you are. I counted you missing every morning, which is a habit, not a compliment.",
   "send_word": "Urska has sent word from Lanternhang. Every lantern's lit, and she's ready to go.",
   "walkout_talk": "I walked off and left you, and a guide never does that. Sit down and I'll explain, and then you can be cross.",
   "neglect": "I've been waiting so long I learned the names of all three hundred and twelve lanterns. Tamsin is very impressed and slightly worried.",
   "asked_to_stay": "One more trip, then. After that the lanterns need me.",
   "on_break": "Urska is helping Tamsin Wick light the lanterns in Lanternhang. She'll be ready to go again in a few days.",
   "mail_yes": "Your letter came down the ladder in the basket. I'll be in {town} in a few days, keep a light on.",
   "mail_later": "Not this week, the Ladderwarden's got me rewiring rope lamps and I've promised. Ask me again soon.",
   "mail_see_me": "That's not a letter conversation. Come down the ladder to Lanternhang and say it to my face.",
   "quest_abandoned": "We just walk away from it? Somebody's still down there waiting for a guide."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Right, dear tourists, regroup by the inn in an hour, and anybody who's late gets left with the gift shop.", "kind": "open"},
   {"text": "And somebody find out where the exits are, please. Old habit, and a good one.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "End of the tour, everyone, and the whole group's accounted for. Bravo.", "kind": "open"}],
  "boss_down": [{"text": "And on your left, a very large thing that's no longer a problem!", "kind": "reply"}],
  "close_call": [{"text": "Everybody stand still and listen to my voice!", "kind": "open"}],
  "zone_arrive": [{"text": "Look at the ceiling in here. Nobody's knocked a single formation off it, which tells you nobody's been here.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "middle", "humour": "dry", "manner": "blunt", "pace": "careful",
  "is": ["teacher", "sarcastic", "outdoors", "honest"],
  "likes": ["careful", "honest", "funny", "scholar"],
  "dislikes": ["reckless", "showoff", "posh"],
  "tags": ["the_dark", "teacher", "rescue"],
  "warm_to": ["owen_cultist", "hana_shaman", "mathieu_primalist", "anjali_druid"],
  "wary_of": ["florian_runemaster", "renata_rogue"],
  "spar": ["zofia_cultist", "rafael_tinker"]
 },
 "lines": {
  "meet": "Urska Kranjc, from Slovenia, cave guide, eleven years. Please keep your hands to yourself, especially near anything with drips on it.",
  "meet_neighbour": "You came down the ladder last week and stood under the drop basket. Everybody does that once.",
  "ask_home": "Home, before all this, was it mountains, sea, or somewhere boring with motorways?",
  "ask_work": "What paid your rent before all this? You've got a job face, I just can't place it.",
  "answer_home": "Postojna, in the Karst, the bit of Slovenia that's mostly holes. The bora wind, the prosciutto, and the second biggest cave in Europe, depending on who's counting.",
  "answer_work": "Cave guide at Postojna. Nine tours a day, five kilometres each, the cave train in and walking out, and the same joke about the olm every forty minutes.",
  "chat_food": "My mother's potica at Christmas, walnut and honey rolled so thin you can see the swirl, and a glass of terrano that stains your teeth black.",
  "chat_sleep": "Badly, in daylight. Give me a cave or a room with no windows and I'll sleep like a stalagmite.",
  "chat_missing": "The bora coming down off the Karst in January so hard the cars on the motorway have to stop, and Jaka and me in the guesthouse kitchen with the shutters banging.",
  "chat_here": "Sixty tourists in the Concert Hall, me halfway through the bit about the stalactites. Then the light went white, and we walked out of the cave into a basket hanging under a cloud.",
  "tease_quiet": "The perfect tourist, {name}, quiet and attentive, and never touches anything.",
  "tease_talker": "Joj, {name}, the audio guide has eleven languages and still says less than you.",
  "tease_careful": "You test every step twice, {name}. In a cave I'd hire you on the spot.",
  "tease_bold": "You'd be the tourist who climbs over the rope to touch the stalactite, {name}. There's one every week.",
  "tease_any": "If you were a formation, {name}, you'd be the one shaped like a sausage that every child points at.",
  "tease_back": "Fine, {name}, that one landed, I'll give it to you. Write it down before you forget it.",
  "take_it_kindly": "Jaka would say exactly the same thing, {name}, and then steal my last biscuit.",
  "bristle": "No jokes about my brother, {name}. You don't get to make those.",
  "needle_quiet": "Say something, please. Silence in a group means somebody's lost.",
  "needle_talker": "Breathe, please, before you use up all the air down here.",
  "needle_careful": "The light won't last while you check the same rock a third time.",
  "needle_bold": "Stay on the path, please. I've carried people out of caves who didn't.",
  "needle_any": "Please stop that, it's driving me up the wall, and the wall is overhanging.",
  "bite_back": "I'm the one who knows where we are and how to get out, every time. Don't tell me I don't pull my weight.",
  "hurt": "Under the ribs, that one. The lanterns need lighting, and so do I.",
  "laugh_off": "Forty thousand tourists have been ruder, and some of them were French.",
  "apologise": "Joj, that came out sharp, and I'm sorry. I get like this when I'm tired.",
  "double_down": "No, every word stands. One day you'll walk off a ledge because nobody said it.",
  "confide": "{name}, my brother was in the car park when it happened. I've asked everyone I've met, and nobody's seen him, and I keep asking because stopping would mean something.",
  "listen": "Here, sit on the rope coil, {name}. Talk, and I'll do the thing guides never do, which is shut up.",
  "look_out": "Down, {name}, now, behind you!",
  "accept": "Bravo, {name}, and thanks. I'll take that.",
  "deflect": "A squeeze in Kacna jama scraped me worse than this, {name}. Check somebody else first.",
  "check_in": "You went quiet in there, {name}. Good quiet, or bad quiet?",
  "blame": "Somebody wandered off the path in there, and the whole group paid for it.",
  "thank": "Out of that hole you led me, when I couldn't see the way. A guide doesn't forget being guided.",
  "brush_off": "Anyone would have. You don't leave someone behind in the dark.",
  "worry": "Lie still, {name}, and listen to my voice, I'm right here.",
  "handed_down": "Wait, this came out of your pack, not mine. Here, have it back.",
  "hand_fine": "No, you have it. Guides travel light, always.",
  "hand_sulk": "Of course the guide gets nothing again. That's very traditional.",
  "turn_friendly": "You're a good group member, {name}. That's the highest thing a guide can say.",
  "turn_friends": "In eleven years I never let a tourist carry my torch, {name}. You can carry it whenever you like.",
  "turn_grating": "Sandpaper, the two of us, and I'd still find you in the dark if it came to it.",
  "turn_rivals": "If the lights go out I'll still come back for you, because a guide always does. Don't expect a smile with it.",
  "make_up": "Joj, this is stupid, {name}, and I'm bad at it. Can we stop now?",
  "defend": "Back off from {name}, please. This group leans on them more than on you.",
  "friend_left": "The count's wrong with {name} gone. Every morning I reach the end and start again.",
  "friend_back": "{name}, good, the count works again. Don't wander off like that.",
  "common_the_dark": "You're easy in the dark, I noticed. Most people get jumpy. Where did you learn not to?",
  "common_teacher": "You explain things like somebody who's done it for a living. Were you a teacher, or a guide?",
  "common_rescue": "You checked the exits when we came in. Only rescue people do that, so what team were you on?"
 }
}

GROUP = {
 "voice": "urska_chronomancer.voice.md",
 "arc": {"shape": "thaw", "alt": "fray"},
 "lines": {
  "g_roast": ["That was the worst group performance since the school trip from Graz that tried to lick a stalagmite.",
              "Dear tourists, that was very creative, and in a cave half of you would now be a rescue operation."],
  "g_fire_back": ["Try harder, please. I've had forty thousand tourists, and some of them were German pensioners with opinions.",
                  "Oh, keep going, I'm writing it in the guestbook under complaints."],
  "g_pile_on": ["No, please, finish, the group wants the ending.",
                "That's right, and I was being professional about it."],
  "g_peacemake": ["Enough, both of you, or I'll split the group and put you on different tours."],
  "g_take_side": ["{name} is correct, and I'd say so even if they'd touched a formation."],
  "g_left_out": ["Carry on, I'll stand at the back with the lamp like a good guide."],
  "g_include": ["{name}, the group's over here, and so is the warm bit. Come into the light."],
  "g_bad_plan": ["That plan has somebody falling into a hole. We choose a route with fewer holes."],
  "g_plan_yes": ["Good, that's a route with an exit in it. Off we go, single file."],
  "g_plan_no": ["No, the long way, please. Shortcuts are how tourists end up on the evening news."],
  "g_hype": ["Bravo, everyone, nobody lost, nobody stuck, and nothing touched! That's a perfect tour!"],
  "g_toast": ["To the group, the same headcount out as in, which is the only toast a guide trusts."],
  "g_cheers": ["To whoever's holding the lamp tonight, because it isn't me for once."],
  "g_quiet_line": ["At the end of every tour I'd switch the lights off for ten seconds, so the tourists could hear real dark. Sixty people, and nobody breathing, and one drop falling somewhere far back in the dark."],
  "g_after_wipe": ["Everyone stays exactly where they are until I've counted, and then we look for exits."],
  "g_crew": ["This is the best group I've ever guided, and I've guided a choir from Vienna who sang in the Concert Hall."],
  "g_exasperated": ["Joj, this again? I need to go and stand in a dark corner for a minute."],
  "g_love_sharp": ["{name} notices the loose rock before the rest of us look down. In a cave, that's worth a medal."],
  "g_love_kind": ["{name} carries everybody's worries and asks for nothing. My mother would put you in the best room."],
  "g_love_funny": ["{name} cracks me up, and I'm very hard to crack. Eleven years of tourists does that to a person."],
  "g_love_brave": ["{name} walks into the dark ahead of the lamp. I like a second light up at the front."],
  "g_love_steady": ["{name} never panics, ever. On cave rescue they'd put you on the stretcher end."],
  "g_love_clever": ["{name} reads a place three turns ahead. I'd have loved you as a trainee guide."],
  "g_love_honest": ["{name} says it plainly when I've got it wrong, and that's rarer than an olm."],
  "g_love_quiet": ["{name} is quiet the way a cave is quiet, the good kind. I could listen to it for hours."],
  "g_love_fierce": ["{name} fights like the bora comes off the Karst. You just get out of its way."],
  "g_love_warm": ["With {name} around, any rope coil down here is my mother's guesthouse at Christmas. Keep doing that."],
  "g_loved": ["Stop it, please, guides aren't allowed to blush, it's in the contract.",
              "Joj, that's kind. Officially I didn't hear it, and unofficially it's going in my diary."],
  "g_hate_sharp": ["{name} is clever in the way that makes tourists cry. I've seen better guides sacked for less."],
  "g_hate_kind": ["{name} would let the whole group off the path sooner than speak up. Keeping quiet gets people lost."],
  "g_hate_funny": ["{name} makes jokes when someone's hurt. Even I wait until they're on the stretcher."],
  "g_hate_brave": ["{name} climbs over the rope every time. There's one tourist like that a week, and I've carried most of them out."],
  "g_hate_steady": ["{name} won't move faster even with the water rising. In a cave, water doesn't wait for anybody."],
  "g_hate_clever": ["{name} knows best about everything. The dark has never once cared who knew best."],
  "g_hate_honest": ["{name} says every sharp thing out loud the second it arrives. Some of those belong in the guestbook."],
  "g_hate_quiet": ["{name} won't admit to being lost. In a cave, that's how you get a search party."],
  "g_hate_fierce": ["{name} gets furious in a fight, and furious people knock formations over. Somebody always pays."],
  "g_hate_warm": ["{name} mothers everyone. Some of us are thirty-four and know where the exits are."],
  "g_respect": ["We don't like each other much, {name}, you and me. Still, you've never once left the path when it mattered."],
  "g_call_out": ["{name}, you went in before anyone had a light on it. Somebody nearly paid for that."],
  "g_stung": ["Joj, {name}, that one hit the mark."],
  "g_concede": ["{name} was right, the guide was wrong, and the guide is saying so in front of the group."],
  "g_nod": ["Bravo, {name}, that was textbook, I'd put it in the training manual."],
  "g_callback_save": ["{name} hauled me out of that squeeze back there. I'm adding them to the rescue team, honorary."],
  "g_callback_clutch": ["If {name} had held a group together like that in Postojna, there'd be a passage named after them."],
  "g_callback_callout": ["{name} corrected the guide in front of the whole group, once. Correctly, which was the worst part."],
  "g_former_rivals": ["{name} and me used to grate like two dry stones. Today I'd pick them first for a rescue team."],
  "g_changed": ["This group has me talking about Jaka every night. A year ago I couldn't say his name without leaving the room."],
  "g_unguarded": ["Jaka used to hide in the side passages when we were little and make dripping noises until our father came looking. He's thirty-four and he still does it, in the guesthouse cellar, to the guests.",
                  "On my first ever tour I forgot to switch the lights back on after the dark bit, and sixty tourists stood there in silence for a full minute because they thought it was part of the show."],
  "g_clipped": ["Joj, forget it, it was nothing. Who needs a light?"],
  "g_noticed_open": ["Urska mentions her brother most evenings now. Nobody's made a fuss, so she keeps going."],
  "arg_ask": ["Two routes, {player}, and the guide hates both of them. You choose, quickly.",
              "Someone has to pick a passage, {player}, before the dark picks one for us."],
  "arg_backed_me": ["Bravo, {player}, that's the route I'd have drawn on the map."],
  "arg_backed_them": ["Fine, {player}, their way. I'll be at the back with the lamp, counting."],
  "arg_stayed_out": ["You kept your hands in your pockets for that one, {player}, and I noticed anyway."],
  "arg_always_their_side": ["It's {name} again, {player}. I'm keeping a tally on the cave wall."],
  "arg_wallflower": ["Fine, the guide decides, since nobody else will, and no complaints at the gift shop."],
  "arg_reject": ["No, {player}, not that route. I'll follow you down most holes, but not that one."],
  "arg_grumble": ["Fine, we do it that way and we find out. If I'm right, I'll be insufferable about it."],
  "arg_settled": ["Good, the route's decided, so everybody single file and stop arguing."],
  "seen_listens": ["{player} lets the whole group speak before choosing a passage. Good guides do that."],
  "seen_truth": ["{player} gives bad news plainly and first. I'd trust them with a group of sixty."],
  "seen_jokes": ["{player} can make a frightened group laugh. That's the hardest part of guiding."],
  "seen_stays_out": ["{player} keeps well back from squabbles. Sometimes the guide has to step in, though."],
  "seen_biased": ["This group has favourites, {player}, and the group can see exactly who."],
  "seen_harsh": ["{player} comes down hard on people. A group needs that now and then, and now and then it just scares them."],
  "seed_right": ["That was the right passage you chose in there, {player}. It's been rattling round my skull since."],
  "seed_remember": ["Something you said on the road won't leave me, {player}, like a drip in a long gallery."],
  "seed_wrong": ["That was the wrong passage, {player}. Luck got us through, and luck is a bad guide."],
  "talk_aftermath_near_death": ["That was much too close, {player}. Sit with me a minute while my hands stop shaking."],
  "talk_aftermath_wipe": ["We lost that one. Sit down, and we'll go back through it like a rescue debrief."],
  "talk_aftermath_blame_self": ["That one was on me, {player}. I read the passage wrong, and the group followed."],
  "talk_aftermath_first_clear": ["Finished, and the whole group's out! That calls for terrano, if anybody up here had any."],
  "talk_development": ["{player}, can I borrow you for a moment? Something's been dripping on me all week."],
  "talk_relationship_hard_on": ["You keep coming down on {name}, {player}. They don't deserve that much of it."],
  "talk_relationship_likes_me": ["{name} keeps walking next to me at the back of the group, {player}. It's me or the lamp, and I suspect the lamp."],
  "talk_relationship_respect_hate": ["{name} makes me want to scream into a sump, {player}, yet I'd still go back into the dark for them. Caves are simpler than people."],
  "talk_relationship_acting_off": ["{name} has the wrong kind of quiet about them, {player}. In a group, that's the one you watch."],
  "talk_confrontation_favour": ["{name} gets the front of every queue, {player}, and the rest of the group isn't blind."],
  "talk_confrontation_dislike": ["There's no warmth in you for {name}, {player}, and it shows more than you'd like."],
  "talk_confrontation_risks": ["You climb over the rope, {player}, every time. I've carried people out who did that."],
  "talk_confrontation_wrong": ["About {name} you're mistaken, {player}, and somebody in this group had to say so."],
  "talk_confrontation_trust": ["Do you trust me, {player}, to get you out? Tell me now, before the next passage."],
  "talk_confrontation_decided": ["So you've decided about {name}, {player}. Joj, I hope you've read them right."],
  "talk_lands_aftermath": ["Thank you, {player}. That helped more than a whole thermos of tea."],
  "talk_lands_development": ["That's good advice, and the guide is taking it, which shocks me more than you."],
  "talk_lands_relationship": ["You've got a better torch on {name} than I have. Tomorrow they walk next to me."],
  "talk_lands_confrontation": ["All right, I hear you. From now on we both do better."],
  "talk_shrug_aftermath": ["Perhaps so, and I'll know by the time the last lantern's lit."],
  "talk_shrug_development": ["Perhaps, perhaps not. The cave decides most things."],
  "talk_shrug_relationship": ["Perhaps so, but {name} doesn't hand out maps to themselves."],
  "talk_shrug_confrontation": ["We'll see, then, like we see with the weather."],
  "talk_stings_aftermath": ["That one's heavy for one evening. Some dark and some quiet, then."],
  "talk_stings_development": ["Not what I wanted to hear, which probably means it's true."],
  "talk_stings_relationship": ["That's unfair to {name}, and to me. Drop it, please."],
  "talk_stings_confrontation": ["That stung, {player}. The lanterns need counting, and so do I."],
  "talk_door_closed": ["Not now, please. I need ten seconds of dark, and then a few more."],
  "talk_re_aftermath_comfort": ["Thank you, {player}. That was kind, and kind is rare down here."],
  "talk_re_aftermath_honest": ["You're right, and I hate it. Better you telling me than the cave."],
  "talk_re_aftermath_joke": ["Ha, you're terrible, and I'm laughing, so I can't even be cross."],
  "talk_re_aftermath_listen": ["You let me ramble, and guides ramble professionally. Thank you for sitting through it."],
  "talk_re_aftermath_tough": ["Yes, it was bad, the tour's finished, and tomorrow we go back in, which is correct."],
  "talk_re_clear_comfort": ["It was a good tour, wasn't it? Everybody out the same number we went in."],
  "talk_re_clear_honest": ["We did well, but luck carried us once in there. On the next tour, no luck in the plan."],
  "talk_re_clear_joke": ["For that you get a free postcard from the gift shop. It's a picture of the olm."],
  "talk_re_clear_listen": ["Thank you for letting me go on about it. Good days make me chatty."],
  "talk_re_clear_tough": ["All right, enough applause, the next group's waiting."],
  "talk_re_confrontation_comfort": ["That's kind of you, and I'll take it."],
  "talk_re_confrontation_honest": ["Straight answer, excellent. Underground, nothing else works."],
  "talk_re_confrontation_joke": ["A flooded passage would get a joke out of you. Fine, we drop it."],
  "talk_re_confrontation_listen": ["You heard all of it, which is plenty. We're even now."],
  "talk_re_confrontation_tough": ["All right, you've said it, and I'll stop pushing."],
  "talk_re_development_comfort": ["That's sweet of you, and it goes with the torch."],
  "talk_re_development_honest": ["That's true, and it wanted saying out loud, so thank you."],
  "talk_re_development_joke": ["Ha, that's a Jaka sort of thing to say, and Jaka was right about one thing in thirty-four years."],
  "talk_re_development_listen": ["You let me go on without yawning once. Tourists never managed that."],
  "talk_re_development_tough": ["Stop moping and get on with it, yes. My mother says that, in three languages."],
  "talk_re_relationship_comfort": ["Perhaps I've been the bora at {name} when they wanted a still day. I'll ease off."],
  "talk_re_relationship_honest": ["You've read {name} right, even though I don't like it."],
  "talk_re_relationship_joke": ["Ha, one day on the cave train with {name} and we'd have to make peace or jump."],
  "talk_re_relationship_listen": ["Thanks for letting me moan about {name}. That's lighter now."],
  "talk_re_relationship_tough": ["Fine, {name} and I will settle it ourselves. You did well to push."],
  "arc_cracks": ["I counted the group three times before breakfast, {player}, and got six every time, and there are five of us. I was counting Jaka."],
  "arc_turn": ["I've guided everyone everywhere since the day I arrived, {player}, because if I stop guiding I'll have to stand still and think. I think I need someone else to lead for a while."],
  "arc_become": ["You led today, {player}, and I walked at the back and didn't count once. Jaka's somewhere, or he isn't, and I don't have to hold the lamp for the whole sky to find out."],
  "arc_failed": ["Some time alone in the dark, please. Don't send a search party."],
  "alt_turn": ["Just one more passage, {player}, one more group. Don't look at me like that, I'm the guide."],
  "alt_become": ["Keep up, everyone, and stop asking me if I'm all right. The guide is always all right."],
  "g_roast_after": ["That was a mess, everyone, and I adore this group anyway, and next tour we do it properly."],
  "g_after_wipe_after": ["Stay where you are, everyone. All here, all breathing, and that's the whole count."],
  "g_toast_after": ["To the group, and to the ones still out there somewhere. Names out loud, if you've got any."],
  "g_crew_after": ["This is my group now, the one I'd guide anywhere. I'd take you home to Postojna and get you in free."],
  "g_quiet_line_after": ["I used to switch the lights off for the tourists. Now I sit in the dark with you lot, and I don't count anybody."],
  "g_loved_after": ["That one goes in the guestbook under compliments, which is a very short list."],
  "g_roast_alt_after": ["That was sloppy, all of it, and I've no jokes left for it."],
  "g_after_wipe_alt_after": ["Up, everyone, single file, back in. This isn't a discussion."],
  "g_toast_alt_after": ["To the next passage, and the one after it. There's always another one."],
  "g_crew_alt_after": ["You're a group, I suppose. I've guided worse."],
  "g_quiet_line_alt_after": ["The dark used to be quiet. Now it's just dark."],
  "g_loved_alt_after": ["Yes, yes, thanks for that. Is everybody accounted for? Somebody count again."],
  "lately_lean": ["Has let somebody else walk at the front once or twice, and didn't count heads the whole way."],
  "lately_lean_alt": ["Counts the group four or five times on every walk, and snaps if anyone strays."],
  "lately_set": ["Talks about her brother as if he's simply somewhere else, and laughs about him."],
  "lately_set_alt": ["Hasn't switched her lamp off at night in a week."],
  "lately_done": ["Walks at the back of the group like a guest, and seems to enjoy it."],
  "lately_done_alt": ["Guides every step of every walk, and doesn't joke about any of it any more."],
  "lately_failed": ["Spends the evenings alone at the edge of a basket in Lanternhang, with her lamp off."],
  "t_raise": ["Question for the group while we rest, and silence isn't an answer: {topic}",
              "Here's one for the fire, everyone, and the guide goes last: {topic}"],
  "t_react_warm": ["Oh, {name}, that one I believe, every word."],
  "t_react_laugh": ["Ha, {name}, that's awful, and I'm stealing it for the tour."],
  "t_react_tease": ["That's an answer for the audio guide, {name}. Try again with feeling."],
  "t_react_same": ["Joj, {name}, same for me, nearly word for word."],
  "t_ask_player": ["Your turn, {player}, and the whole group's watching, but there's no pressure at all."],
  "t_guess_player": ["I'd bet a torch {player} says almost nothing and spends the evening watching us, still as an olm in a tank."],
  "topic_miss_most": ["The bora in January with the shutters banging, and Jaka and me in our mother's kitchen eating potica we weren't supposed to touch."],
  "topic_first_night": ["I counted sixty tourists out of the cave into a hanging basket under a cloud, and then I sat on a rope coil and shook until morning."],
  "topic_worst_shift": ["A cave rescue in Kacna jama, a caver with a broken leg four hundred metres down. Thirty-one hours getting him out through squeezes, and he lived, and my eyes didn't close till the Tuesday."],
  "topic_last_meal": ["A burek from the bakery by the cave entrance, eaten in Jaka's car while he moaned about crumbs on his seats."],
  "topic_useless_skill": ["I can tell you the age of a stalactite by looking at it, within a hundred years. Up here the rock's so old nobody's ever counted."],
  "topic_here_better": ["Nobody up here touches formations, because nobody up here knows what one is. I'm in heaven."],
  "topic_kid_trouble": ["Jaka and me sneaked into a side passage at Postojna when we were nine, without a light, and got lost for four hours. Our father found us by following the giggling."],
  "topic_settle_down": ["A house on the Karst with thick walls and a cellar, Jaka next door so he can borrow my things, and a cave at the bottom of the garden."]
 },
 "history": [
  {"id": "the_olm", "stage": 0,
   "open": "In the cave at home there's an animal called the olm, {player}. Blind, white, a hundred years old, and it can go ten years without eating.",
   "options": [
    {"text": "Ten years without eating?", "reply": "Ten whole years, really. They found one that sat in the same spot for seven years without moving. I've had tourists like that.", "trust": 2, "impression": "listens"},
    {"text": "Sounds like my uncle.", "reply": "Ha, every tour has somebody who says that, and it's always funny, and I'm still allowed to laugh.", "trust": 2, "impression": "jokes"},
    {"text": "You admire it.", "reply": "It knows how to wait, and nobody waits any more. I'm trying to learn how.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_rescue_team", "stage": 1,
   "open": "On weekends I was on the cave rescue team, {player}. Thirty-one hours, once, getting a man with a broken leg out from four hundred metres down.",
   "options": [
    {"text": "How do you even do that?", "reply": "Very slowly, with a stretcher, a lot of rope and a phone line laid down the whole cave. You talk to the patient the entire time, so he doesn't give up.", "trust": 2, "impression": "listens"},
    {"text": "Sounds like a terrible weekend.", "reply": "It was the best weekend of my life, and I haven't slept properly since.", "trust": 2, "impression": "jokes"},
    {"text": "That's why you count heads.", "reply": "That's exactly why. Once you've carried someone out, you count everyone, everywhere, forever.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_car_park", "stage": 2,
   "open": "Jaka was in the car park, {player}. He waved at me from the car, and then I went down with the group, and that's the last I saw of him.",
   "options": [
    {"text": "Do you think he came through?", "reply": "Everyone underground came through, that much I know. Whether daylight did, I don't. That's the true answer, and you're the first I've told.", "trust": 2, "impression": "truth"},
    {"text": "What's he like?", "reply": "Loud, untidy, very good with engines and terrible with money. He climbs like a lizard and can't cook an egg. He's the best person I know.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about it.", "reply": "I know that. But I've stopped wanting to keep it in the dark, which is a funny thing for me to say.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Here's what I keep in the dark, {player}. Jaka was in daylight, and I was underground, and I've asked every Earthborn I've met about a man with a rope. Nobody's seen him, and I can't stop asking.",
             "options": [
              {"text": "Then we'll keep asking together.", "reply": "Two guides, then, which has never happened on one of my tours. Thank you for it.", "trust": 3},
              {"text": "Whatever we find, you won't hear it alone.", "reply": "Joj, now I have to go and light a lantern so you don't see my face.", "trust": 3}
             ]},
  "sworn": {"open": "So we're sworn now. In the cave, when the lights go out, you stand still and wait for the guide's voice, {player}. From now on, in any dark you're in, that voice is mine.",
            "options": [
             {"text": "And in yours, it's mine.", "reply": "Two voices in the dark. That's how rescues work, every time.", "trust": 3},
             {"text": "I'll hold you to that.", "reply": "You won't have to, I'm a guide, I never leave anyone behind.", "trust": 3}
            ]},
  "reconciled": {"open": "This sniping between us has got boring, {player}. Shall we call a truce?",
                 "options": [
                  {"text": "Truce.", "reply": "Bravo, the group's whole again. Now let's go before I find something else to be cross about.", "trust": 3},
                  {"text": "Only if I get to hold the lamp.", "reply": "Joj, fine, you can hold it, and if you drop it I'm telling everyone.", "trust": 3}
                 ]}
 }
}
