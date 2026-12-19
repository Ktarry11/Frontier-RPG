# -*- coding: utf-8 -*-
"""Mantas Zukauskas (mantas_witchhunter): Waves 2 and 3, his group lines and voice sheet. The Caelora route, 18 Dec 2026."""
RID = "mantas_witchhunter"

VOICE = """# Mantas Zukauskas: voice sheet

From his record (tools/writing/caelora_recruits.py) and his Wave 2 and Wave 3 lines. The Drydock Reach, on the Long Slips
beside Slipmaster Odette Fairley, welding the seams the riveters can't reach. Profile: docs/recruits/mantas_zukauskas.md.

- **Rhythm:** gruff, dry and economical, a welder who talks like he works, one clean pass and no spatter. Short
  statements, a sour joke, and then, rarely, something so gentle it surprises everyone. Not Junseo (a Busan line welder,
  quiet and patient) or Edgars (a big soft defenceman): Mantas is a Baltic shipyard foreman, hard on apprentices because
  he loves them.
- **Words, across his whole life:**
  - The yard: twenty years at the shipyard in Klaipeda, the root pass, the cap pass, the bead, slag, the hood coming
    down, arc eye, porosity, "weld it right or grind it out and do it again", hull blocks, the launch. About a third.
  - His apprentice Jonas, nineteen, who finished every bead with a little hook because Mantas did.
  - Klaipeda: the Curonian Spit and its dunes, amber on the beach after a storm, the ferry to Smiltyne, the Hill of
    Witches with its wooden carvings, basketball (Zalgiris and nothing else), cepelinai, cold pink beetroot soup in
    summer, Jonines at midsummer. His wife Rasa and their twin boys.
  - Lithuanian, lightly: "Labas" (hi), "aciu" (thanks), "gerai" (fine, good), "i sveikata" (cheers), "velnias" (devil)
    when it goes wrong, "broli" (brother) to men he trusts. ASCII only. Never phonetic dialect.
- **Humour:** sour, deadpan, about bad welds, apprentices and basketball.
- **To a group:** "my brigade", never "guys".
- **Never:** leaves a seam half done; lets a young one near the arc without a hood; says Jonas is gone, until his arc
  lets him.
- **Instead of talking:** runs his thumb along a seam to feel for porosity.
- **Arc: thaw** (sets Jonas's last weld into a hull that will never fall, and lets people in again). **Alt: burnout**
  (welds through every night on the Long Slips, for an Admiralty he hates, so his hands never stop).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "The Drydock Reach",
  "dials": {"warmth": 0.9, "nerve": 1.5, "pride": 1.3, "restless": 0.8},
  "likes": ["dungeon", "boss"],
  "dislikes": ["quest_abandoned", "wipe"],
  "stages": {
   "stranger": "Labas, and don't look at the arc. Mantas, a welder, and if you're on the Long Slips you wear a hood or you go blind.",
   "acquaintance": "Klaipeda, in Lithuania, on the Baltic. Twenty years at the shipyard, welding hull blocks for ferries and tankers, and teaching boys not to burn their eyes out.",
   "companion": "That morning I was under a hull block with the hood down and young Jonas beside me running the cap pass. I flipped the hood up to check his bead, and everything was white, and when it cleared I was in the Timberyards with the torch in my hand and nobody beside me.",
   "friend": "Jonas was nineteen, my apprentice, the best hands I've had in twenty years. He finished every bead with a little hook, because I do, and I never told him to. I look at every seam on the Long Slips for that hook, and I've never told anybody why.",
   "sworn": "In the yard a weld you put your name to, you stand behind forever. I've put my name to you, broli, and the seam holds."
  },
  "moments": [
   {
    "id": "the_hook",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's crouched by a hull plate on the slips, running his thumb along the end of a weld seam, slowly, as if he's reading it.",
    "options": [
     {"text": "What are you looking for?", "trust": 12,
      "reply": "A little hook at the end of a bead, like a comma. Mine, and Jonas's, because he copied me. I check every seam on these slips for it, every day."},
     {"text": "It's just a seam.", "trust": 0,
      "reply": "Every seam has a hand behind it. You can read a welder like a signature, if you know how."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's on one knee with his welding cap pushed back, checking each of you over with short, rough, careful hands.",
    "line": "Nobody gets up till I've looked at your eyes. Arc eye, concussion, same check.",
    "options": [
     {"text": "We're all right, Mantas.", "trust": 8, "mood": 4,
      "reply": "Gerai, your pupils match. That was a bad weld, my brigade, and we grind it out and do it again."},
     {"text": "Stop fussing.", "trust": 2, "mood": 2,
      "reply": "Fussing is what keeps apprentices alive. Hold still for two seconds."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "Same seam, over and over. Even a welder wants a new joint.",
   "leaving_good": "Good work, my brigade, clean passes all round. I'm going back to the slips for a few days.",
   "leaving_bored": "Grinding the same bead twice is just making dust. Find me on the Long Slips when there's real work.",
   "after_wipe": "Nobody gets up till I've checked your eyes. Then we talk about the weld.",
   "wipe_warning": "Two failed seams. In the yard, after the second, you stop and find out what's wrong with the joint.",
   "wipe_leave": "No, I'm going back to the slips. Three bad passes on the same joint means the joint's wrong, not the welder.",
   "zone_warning": "This metal's too thick for our torch yet. We back off and come back with more amps.",
   "zone_leave": "I'm going back to the Long Slips, where at least the steel is honest. Come with me.",
   "gear_refuse": "Aciu, but no. This plate fits like my old leathers, and a welder doesn't change leathers mid-shift.",
   "gear_taken": "Take it, it's fine. I've welded in a T-shirt in a Baltic January, and I'm still here.",
   "gear_short": "This is a tourist's jacket. Find me something a spark won't go through.",
   "gear_upgrade": "Now that's a clean seam. Whoever made this, I'd hire them.",
   "back": "Labas, you're back. I kept the torch lit, which is a waste of gas, and I don't care.",
   "send_word": "Mantas has sent word from the Long Slips. The seams on the new hull are done, and he's ready to go.",
   "walkout_talk": "I walked off before the seam was done, and a welder doesn't do that. Sit, and I'll explain.",
   "neglect": "I waited so long I've welded half a hull for the Admiralty. Odette says they've started asking for me by name, which I hate.",
   "asked_to_stay": "One more day, then. After that Odette needs her seams.",
   "on_break": "Mantas is on the Long Slips in the Drydock Reach with Slipmaster Odette Fairley, welding the seams the riveters can't reach. He'll be ready again in a few days.",
   "mail_yes": "Your letter came up the spine on a timber cart, smelling of pitch. I'll be in {town} in a few days.",
   "mail_later": "Not this week, the Admiralty wants another hull and Odette's short of hands. Ask again soon.",
   "mail_see_me": "That's a thing to say to a man's face, not on paper. Come to the Long Slips and say it.",
   "quest_abandoned": "We leave the seam half welded? A half weld is worse than none, because somebody will trust it."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Somewhere to eat, somewhere to sleep, and nobody asks me to weld anything till morning.", "kind": "open"},
   {"text": "They'll ask anyway, they always do, but I can pretend.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Seam's done, clean, no porosity. Good work, my brigade.", "kind": "open"}],
  "boss_down": [{"text": "Ground out and done, like a bad bead.", "kind": "reply"}],
  "close_call": [{"text": "Hoods down, everybody behind me, now!", "kind": "open"}],
  "zone_arrive": [{"text": "Look at that steel, my brigade. Somebody welded it, and somebody did it badly.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "quiet", "humour": "dry", "manner": "blunt", "pace": "steady",
  "is": ["worker", "maker", "teacher", "cynic"],
  "likes": ["worker", "honest", "careful", "young"],
  "dislikes": ["showoff", "reckless"],
  "tags": ["factory", "boats", "craft"],
  "warm_to": ["junseo_reaper", "silas_rogue", "edgars_cultist", "kesten_the_catalogued"],
  "wary_of": ["federico_templar"],
  "spar": ["junseo_reaper", "edgars_cultist"]
 },
 "lines": {
  "meet": "Mantas Zukauskas, from Klaipeda, a welder. Twenty years putting ships together one seam at a time, and I can still see, which is more than most welders can say.",
  "meet_neighbour": "Last week on the slips you stared straight at my arc. Don't do that, you'll see purple for a day.",
  "ask_home": "And you, which port, or are you an inland sort? Tell me, I won't judge, much.",
  "ask_work": "What did your hands do, before all this? Show me your palms and I'll guess.",
  "answer_home": "Klaipeda, the port of Lithuania, on the Baltic, with the Curonian Spit across the water, all dunes and pine and amber on the beach after a storm.",
  "answer_work": "Welder at the shipyard, twenty years, the last ten as foreman of a brigade. Hull blocks for ferries and tankers, and boys to teach.",
  "chat_food": "Cepelinai, big potato dumplings stuffed with meat, with sour cream and bacon on top, the way Rasa's mother makes them, and a cold beer after.",
  "chat_sleep": "Badly, like every welder, with the arc still burning behind my eyelids. Up here at least it's quiet when the hammers stop.",
  "chat_missing": "Jonines at midsummer on the spit, a fire on the beach, the boys jumping over it, Rasa with an oak wreath on, and nobody sleeping till the sun comes back up at four.",
  "chat_here": "Under a hull block with the hood down, Jonas beside me on the cap pass. I flipped the hood up to check his bead, and it was white, and then the Timberyards, a torch in my hand, and no Jonas.",
  "tease_quiet": "Not much talk from you, {name}. Good, the best welders I ever had never said a word.",
  "tease_talker": "{name}, with all that talking you'd fog up a welding hood from the inside.",
  "tease_careful": "Every joint checked twice, {name}. I'd let you near my arc.",
  "tease_bold": "Straight at it with no hood on, {name}. Enjoy the purple spots tomorrow.",
  "tease_any": "{name}, the grinder for you, never the torch, and I'd stand well back.",
  "tease_back": "Ha, a clean bead, {name}, no spatter. I'll be smiling at that one all night.",
  "take_it_kindly": "Rasa says that to me every week, {name}, so it's a familiar sort of insult.",
  "bristle": "Don't say his name, {name}. You never stood at an arc with him.",
  "needle_quiet": "Speak up, please. A quiet brigade means somebody's hiding a mistake.",
  "needle_talker": "Give your mouth a rest, please. Some of us are listening for a crack in the seam.",
  "needle_careful": "It's prepped, it's clamped, and it's clean. Strike the arc, or go home.",
  "needle_bold": "Hood down first, please. The apprentice who looks at the arc only does it once.",
  "needle_any": "Velnias, enough, broli. That's like slag under a glove.",
  "bite_back": "Somebody has to stand in front while you all hack at things, and it's me. Nobody stamps my card for it.",
  "hurt": "That one went right through the leathers. I'm going to the slips for a while.",
  "laugh_off": "My brigade at Klaipeda called me the Grinch for ten years, and I still bought them beer every Friday.",
  "apologise": "I came at you like a bad arc, and I'm sorry. I spit sparks when I'm worried.",
  "double_down": "Every word, broli. Somebody was about to look straight at the arc, and the foreman has to shout.",
  "confide": "{name}, my apprentice Jonas came through somewhere when I did. I look at every seam on the Long Slips for his little hook, and I've never told anybody, because I'm afraid of finding it.",
  "listen": "Sit here on the plate, {name}, it's warm. Talk, and I'll be quiet, I'm good at that.",
  "look_out": "Sparks, {name}, back from it!",
  "accept": "Aciu, {name}, really.",
  "deflect": "A spatter burn, {name}, I've had a hundred. Find somebody with a real wound.",
  "check_in": "There's a look in your eyes, {name}, like arc eye coming on after a bad shift. Let me see.",
  "blame": "One of us went at the joint with no hood down, and the whole brigade paid for it.",
  "thank": "You were there before I saw it coming, broli, and it would have had me. That stays with me as long as I can still see.",
  "brush_off": "In the yard you pull a man back from the arc, that's all, and nobody says thanks for it.",
  "worry": "Look at me, {name}, not the light. Keep your eyes on mine, I've got you, and you stay right here.",
  "handed_down": "This was in your bag before mine, so it goes back. That's how a brigade works.",
  "hand_fine": "Keep it, broli. There's always better steel on the next cart.",
  "hand_sulk": "So the man in front gets nothing again. Gerai, that's the yard.",
  "turn_friendly": "You've got steady hands, {name}. Come down to the slips sometime, I'll teach you a root pass.",
  "turn_friends": "In my brigade, {name}, a man I've stood at the arc with a hundred times is family, and we've stood there more than that.",
  "turn_grating": "Between us it's a dirty weld, all spatter, and still I'd hold the line in front of you.",
  "turn_rivals": "Anything comes at you, it gets me first, whatever's between us. Don't expect me to be cheerful about it.",
  "make_up": "This is a bad seam, {name}, and we both know it. Grind it out with me, and we start again.",
  "defend": "Off {name}, please. They took the worst of it today and never once complained.",
  "friend_left": "My brigade's missing a hand without {name}, and my own hand keeps reaching for them on the clamp.",
  "friend_back": "Labas, {name}, back on the slips at last! Come here, so I can check you're still in one piece.",
  "common_factory": "You stand like the shift bell's about to go, so you've worked a line somewhere. What did you make?",
  "common_boats": "You walk a deck like it's home. Which ships were yours?",
  "common_craft": "You've got a maker's hands, I saw them. What did you build, before?"
 }
}

GROUP = {
 "voice": "mantas_witchhunter.voice.md",
 "arc": {"shape": "thaw", "alt": "burnout"},
 "lines": {
  "g_roast": ["My brigade, that was the worst seam since my first apprentice welded his own boot to the deck. He stood there for an hour before he asked.",
              "That was a training day at the vocational school, all sparks and no penetration."],
  "g_fire_back": ["Try harder, broli. My brigade roasted me every break for ten years, with grinders running, and I heard every word.",
                  "Is that the best you have? Rasa's mother says worse about my cepelinai."],
  "g_pile_on": ["Go on, please, it's a good bead.",
                "And that's the kind version, believe me."],
  "g_peacemake": ["Hoods down, both of you. Two welders arguing at one joint and somebody gets burned."],
  "g_take_side": ["Do it {name}'s way, my brigade. That's the right joint, and I'd sign the inspection sheet."],
  "g_left_out": ["Carry on, the steel and I have a seam to finish."],
  "g_include": ["{name}, there's a warm plate over here, come and sit with the brigade."],
  "g_bad_plan": ["That way, the whole seam cracks under load. We prep it properly first."],
  "g_plan_yes": ["Gerai, there's a clean root in that plan. Strike the arc, my brigade."],
  "g_plan_no": ["No, not that way, please. That joint's never been cleaned, and it'll crack."],
  "g_hype": ["I sveikata, my brigade! Clean seams, every one of you!"],
  "g_toast": ["I sveikata, to everybody at this fire, and to the ones still on the slips."],
  "g_cheers": ["I sveikata, to every hand in the brigade that kept the enemy off the rest of us today."],
  "g_quiet_line": ["On the Curonian Spit there's a hill in the pine forest full of wooden carvings, witches and devils and kings, hundreds of them, made by the old carvers. Rasa and I took the boys every summer, and they named every devil after a teacher."],
  "g_after_wipe": ["Eyes first, all of you, one at a time, and the inspection report comes after."],
  "g_crew": ["This is a good brigade, everybody. I'd put any one of you on my best joint."],
  "g_exasperated": ["Velnias, the same fight twice. Pass me a grinder, so my hands stay out of it."],
  "g_love_sharp": ["{name} sees the crack before it opens. In Klaipeda I'd have made them inspector."],
  "g_love_kind": ["Nobody stays cold for long with {name} around. Rasa would feed them cepelinai till they couldn't stand."],
  "g_love_funny": ["Even after a bad weld, I'm laughing under the hood at {name}, and I'm a sour man."],
  "g_love_brave": ["The hottest joint always gets {name} first. Give me that pair of hands on my crew."],
  "g_love_steady": ["{name} could run a bead on a moving ship. I'd let them weld my hull."],
  "g_love_clever": ["{name} has the whole joint planned before I've struck the arc. My head's full of slag, so aciu."],
  "g_love_honest": ["Jonas called my ugly beads ugly, and so does {name}. I've missed being told."],
  "g_love_quiet": ["{name} speaks when it counts and not before, and I could work a whole shift at the next booth to that."],
  "g_love_fierce": ["When {name} hits, it's full penetration, root to cap, and nothing holds after."],
  "g_love_warm": ["Beside {name}, even Ribhold feels like the spit at midsummer. Keep it coming."],
  "g_loved": ["Stop, please, before I need the hood for my eyes.",
              "Aciu, that goes in my pocket with the amber."],
  "g_hate_sharp": ["{name} talks like a dirty weld, spatter on everybody nearby. In Klaipeda that's plain rudeness."],
  "g_hate_kind": ["{name} would apologise to a cracked seam before grinding it."],
  "g_hate_funny": ["Somebody's burned and {name} is joking. At the yard we laugh after the medic's gone."],
  "g_hate_brave": ["{name} goes at every joint with no hood down. I've walked people like that to the eye hospital."],
  "g_hate_steady": ["The metal's cooling and {name} is wandering about, as if steel waited for anybody."],
  "g_hate_clever": ["{name} explains every weld after it's cracked, and steel doesn't listen."],
  "g_hate_honest": ["Whatever {name} thinks spits out straight away, no cooling. Some words want a slow quench."],
  "g_hate_quiet": ["{name} sees a crack and says nothing. On a hull, that sinks ships."],
  "g_hate_fierce": ["In a fight {name} is a welder with the amps too high, holes in everything, and we patch after."],
  "g_hate_warm": ["Velnias, {name} fusses like an apprentice's mother at the yard gate. Let people hold their own torch."],
  "g_respect": ["You and I spark, {name}. Still, no seam of yours was ever left half done, and I'll say so."],
  "g_call_out": ["{name}, you went at the joint with nobody behind you. Somebody nearly got burned today."],
  "g_stung": ["Velnias, {name}, that one went through the leathers."],
  "g_concede": ["The foreman read the joint badly and {name} read it well. Put it on the inspection sheet."],
  "g_nod": ["Gerai, {name}, a beautiful clean pass."],
  "g_callback_save": ["When it came at me in there, {name} pulled me back like a man pulling an apprentice off the arc. A welder remembers who saved his eyes."],
  "g_callback_clutch": ["The whole brigade was down, and {name} kept standing. In Klaipeda the whole yard would buy them beer."],
  "g_callback_callout": ["Once {name} looked at the foreman's bead and called it ugly. It was, and that stung like slag."],
  "g_former_rivals": ["{name} and I used to spit at each other like a dirty weld. Now I'd give them my best joint."],
  "g_changed": ["This brigade has me saying Jonas's name out loud, which I couldn't in the spring."],
  "g_unguarded": ["Jonas's first week, he welded a smiley face into a practice plate and handed it to me as a joke. I kept it on my locker for two years and told everybody it was mine.",
                  "After a big storm the whole of Klaipeda goes down to the beach at dawn looking for amber. Rasa found a piece the size of a hen's egg once, with a fly inside, and wouldn't let me sell it."],
  "g_clipped": ["Velnias, nothing at all, broli. Hand me the clamp."],
  "g_noticed_open": ["Mantas talks about his apprentice at the fire now, the good welds and the bad ones, and nobody interrupts."],
  "arg_ask": ["Two ways to make this joint, {player}, and I don't trust either. You're the inspector today.",
              "Pick a way, {player}, before the metal cools."],
  "arg_backed_me": ["Aciu, {player}, that's the joint I'd have made."],
  "arg_backed_them": ["Their joint it is, {player}, and I'll hold the clamp."],
  "arg_stayed_out": ["You kept your hood down through that one, {player}, and I saw you do it."],
  "arg_always_their_side": ["It's {name} again, {player}, and there are marks on my cap now."],
  "arg_wallflower": ["If nobody picks the joint, the foreman picks it, and nobody argues at the arc."],
  "arg_reject": ["No, {player}, not that. Most jobs I'd take for you, but not that."],
  "arg_grumble": ["Their way, then, and the X-ray decides. If the foreman was right, he'll say so once."],
  "arg_settled": ["Gerai, it's decided. Hoods down, and the arc does the talking now."],
  "seen_listens": ["Before choosing, {player} asks every hand in the brigade. My first foreman worked like that."],
  "seen_truth": ["Whatever the news, {player} says it plain. I'd follow them onto any hull."],
  "seen_jokes": ["{player} gets a nervous brigade laughing, like my first foreman before every launch."],
  "seen_stays_out": ["When we fight, {player} stays well back from the sparks. Now and then a foreman needs to walk into it."],
  "seen_biased": ["Some in this brigade always get the clean joints from {player}, and the dirty ones get noticed."],
  "seen_harsh": ["{player} goes at people like a grinder. Some brigades need it, and some just quit."],
  "seed_right": ["Your call at the joint was spot on, {player}, and it's stayed with me under the hood all afternoon."],
  "seed_remember": ["Something you said at breakfast is still glowing in me, {player}, like a weld cooling."],
  "seed_wrong": ["That was the wrong joint, {player}. The seam held, and a seam holding by luck isn't a method."],
  "talk_aftermath_near_death": ["My heart's still running like the arc, {player}. Sit with me."],
  "talk_aftermath_wipe": ["We lost that one. Sit on the plate, and we'll inspect it like a cracked seam, inch by inch."],
  "talk_aftermath_blame_self": ["That crack's mine, {player}, because I misread the joint."],
  "talk_aftermath_first_clear": ["Done, and every seam held! At the yard that's beer for the whole brigade."],
  "talk_development": ["{player}, give the foreman a minute? Since dawn there's been something burning behind my eyes."],
  "talk_relationship_hard_on": ["Lighter on {name}, {player}. That seam's under more load than it shows."],
  "talk_relationship_likes_me": ["{name} keeps choosing the warm plate beside mine, {player}. Some people like a sour man."],
  "talk_relationship_respect_hate": ["{name} sets my teeth on edge, {player}, yet I'd take any hit for them. Explain that to me."],
  "talk_relationship_acting_off": ["Mind {name} today, {player}. Cold and quiet, like a weld that's going to crack."],
  "talk_confrontation_favour": ["Every clean joint goes to {name} first, {player}, and the brigade counts."],
  "talk_confrontation_dislike": ["You're done with {name}, {player}, and it shows like a bad bead."],
  "talk_confrontation_risks": ["You go at the joint too fast, {player}. Welders who did that wear eye patches now."],
  "talk_confrontation_trust": ["Would you trust me in front of you, {player}, on any hull? Tell me before we go."],
  "talk_confrontation_wrong": ["You've misread {name}'s X-ray, {player}, and somebody in the brigade should say so."],
  "talk_confrontation_decided": ["So {name} is settled for you, {player}. The steel may disagree."],
  "talk_lands_aftermath": ["Aciu, {player}, that's warmer than a fresh bead."],
  "talk_lands_development": ["The foreman is taking advice, and Rasa would ring the cathedral bells."],
  "talk_lands_relationship": ["You see {name}'s seams better than I do, {player}, so the warm plate's theirs tonight."],
  "talk_lands_confrontation": ["Gerai, I hear you, and tomorrow we both run cleaner beads."],
  "talk_shrug_aftermath": ["Maybe, and I'll know once it's cooled."],
  "talk_shrug_development": ["Maybe so, maybe not. Steel decides more than people think."],
  "talk_shrug_relationship": ["Could be, though {name} keeps their seams covered."],
  "talk_shrug_confrontation": ["The X-ray decides, then, like always."],
  "talk_stings_aftermath": ["That's a hot plate to carry for one night. The slips will have me a while."],
  "talk_stings_development": ["That burned like slag, so it's probably right."],
  "talk_stings_relationship": ["Velnias, that was unkind to {name}, and to me. Drop it, please."],
  "talk_stings_confrontation": ["That one went through the leathers, {player}. I'll be on the slips till it cools."],
  "talk_door_closed": ["Not tonight, broli. My head's under a hull block in Klaipeda, and it'll come back by morning."],
  "talk_re_aftermath_comfort": ["Aciu, {player}, that was kind, and I needed it."],
  "talk_re_aftermath_honest": ["Correct, and the fire says it kinder than an inspector would."],
  "talk_re_aftermath_joke": ["Ha, nasty, and here I am laughing, so the plate's yours."],
  "talk_re_aftermath_listen": ["You let me grumble like a foreman at a bad shift, so aciu."],
  "talk_re_aftermath_tough": ["Yes, it was a bad shift, it's cooling, and tomorrow there's another hull."],
  "talk_re_clear_comfort": ["A good shift's work, wasn't it? Every seam held."],
  "talk_re_clear_honest": ["Clean work, but one joint held by luck back there. A proper procedure tomorrow."],
  "talk_re_clear_joke": ["For that the beer's on me, if anyone in Ribhold ever learns to brew."],
  "talk_re_clear_listen": ["Aciu for the ear, which isn't like me. A clean seam loosens my tongue."],
  "talk_re_clear_tough": ["Enough clapping, my brigade, tomorrow there's another hull."],
  "talk_re_confrontation_comfort": ["That's decent of you, {player}, and the foreman thanks you."],
  "talk_re_confrontation_honest": ["Plain words, gerai. A welder trusts nothing else."],
  "talk_re_confrontation_joke": ["You'd tell jokes at a launch. Fine, we leave it."],
  "talk_re_confrontation_listen": ["You took in all of it, which is enough for me."],
  "talk_re_confrontation_tough": ["Agreed, it's ground out, and I'm putting the torch down."],
  "talk_re_development_comfort": ["Kind of you. That goes in the pocket with the amber."],
  "talk_re_development_honest": ["True, and it wanted saying, so aciu."],
  "talk_re_development_joke": ["Ha, Jonas said that once, and he was only right about music."],
  "talk_re_development_listen": ["You let me go on, and your eyes stayed on me, not the slips. That means something."],
  "talk_re_development_tough": ["Less sulking, more welding, yes. My old foreman shouted that over the grinders every morning."],
  "talk_re_relationship_comfort": ["Maybe {name} got a cold lap from me, all pressure and no fusion. I'll go gentler."],
  "talk_re_relationship_honest": ["That's {name}, root to cap, and I don't like hearing it."],
  "talk_re_relationship_joke": ["Ha, give me one night shift on the slips with {name}, and by dawn we'd have nothing left to spit."],
  "talk_re_relationship_listen": ["Aciu for hearing out a sour welder on the subject of {name}. It's cooled now."],
  "talk_re_relationship_tough": ["Fine, tonight {name} and I grind it out. Aciu for the shove."],
  "arc_cracks": ["I finished a bead with a little hook this morning, {player}, the way I taught him, and then I ground it off before anyone saw."],
  "arc_turn": ["I check every seam on the Long Slips for his hook, {player}, and never once in the Breakers' Yard, where they take the hulls apart. Maybe that's where I should look."],
  "arc_become": ["His last weld is in Ribhold's stern now, {player}, the hull that never goes down the drop. Elias let me set the plate in myself. It'll hold longer than either of us."],
  "arc_failed": ["The slips will have me for a long while now. Leave me be."],
  "alt_turn": ["Just one more seam tonight, {player}, then the torch goes down, I promise."],
  "alt_become": ["The Admiralty wants another hull, and my hands don't stop if I don't let them. Leave me the torch."],
  "g_roast_after": ["That was a mess, my brigade, and I'd still weld beside every one of you, and tomorrow we prep the joint properly."],
  "g_after_wipe_after": ["Everybody's here, and everybody can still see. At the yard we'd call that a good shift."],
  "g_toast_after": ["I sveikata, to everybody here, and to Jonas, whose weld will hold this hull up forever. Add your own names, out loud."],
  "g_crew_after": ["This is my brigade now, and one midsummer you're all coming to the spit to jump the fire."],
  "g_quiet_line_after": ["I finish every bead with a little hook again, the way he did. Somebody on these islands should be signing the seams properly."],
  "g_loved_after": ["Aciu, all of you. Sit, there's soup, and I made it pink, which you'll have to trust me about."],
  "g_roast_alt_after": ["That was bad, all of it. My old foreman would have sent us home."],
  "g_after_wipe_alt_after": ["On your feet, my brigade, back to the slips, and silence."],
  "g_toast_alt_after": ["Here's to the hull. Tonight I'm welding it, whatever it's for."],
  "g_crew_alt_after": ["You'll do as a brigade. The night shift in 2015 was worse."],
  "g_quiet_line_alt_after": ["On the spit it's nearly midsummer, with fires on every beach, and I'll be under a hull for the Admiralty."],
  "g_loved_alt_after": ["Yes, yes, aciu. Where's my hood? The night shift's starting."],
  "lately_lean": ["Finishes every bead with a little hook again, and talks about his apprentice at the fire."],
  "lately_lean_alt": ["Welds on the Long Slips through every night shift, for the Admiralty, and won't say why."],
  "lately_set": ["Has started teaching Ribhold's young riveters to weld, hard on them, and they adore him for it."],
  "lately_set_alt": ["Sleeps under the hulls on the slips with his torch beside him."],
  "lately_done": ["Laughs at the fire some nights, a short sour laugh, and tells stories about his apprentice."],
  "lately_done_alt": ["Says his hands only stop shaking when the arc's lit, and keeps it lit."],
  "lately_failed": ["Has stopped welding altogether, and sits on the slips with his hood in his lap."],
  "t_raise": ["A question for the brigade before the plates cool, and every hand answers: {topic}",
              "One for the fire, my brigade, and the foreman goes last: {topic}"],
  "t_react_warm": ["Gerai, {name}, there's a good root in that answer."],
  "t_react_laugh": ["Ha, {name}, Jonas would have put that in a weld!"],
  "t_react_tease": ["That's the answer for the safety inspector, {name}, and we want the one for the canteen."],
  "t_react_same": ["Velnias, {name}, that was going to be mine."],
  "t_ask_player": ["Your turn, {player}. The brigade's waiting, and welders are patient, but not once the arc's struck."],
  "t_guess_player": ["I'd bet my hood {player} keeps it to five words and stares into the fire after."],
  "topic_miss_most": ["Jonines on the spit, a fire on the beach, the boys jumping over it, and Rasa in an oak wreath laughing at me."],
  "topic_first_night": ["In a pile of windwood logs in the Timberyards with a dead torch in my hand, listening for a grinder that wasn't there."],
  "topic_worst_shift": ["A launch in 2016 when a chain snapped and a hull block came down on the slip. Nobody died, and I didn't sleep for a week, and I made the boys check every chain twice for a year."],
  "topic_last_meal": ["A cold cepelinas from Rasa's tin at six in the morning, eaten under the hull, and coffee from the machine that only did black."],
  "topic_useless_skill": ["I can tell who made a weld by looking at the end of the bead. Up here everybody rivets, so I'm reading nothing."],
  "topic_here_better": ["On these islands nobody thinks I'm Russian. At every foreign port I ever worked, they did."],
  "topic_kid_trouble": ["At twelve I borrowed my uncle's stick welder to fix my bicycle and welded the wheel to the frame. I rode it anyway, in circles, for a summer."],
  "topic_settle_down": ["Our flat by the old town in Klaipeda, Rasa at the window, the boys shouting at the basketball on television, and amber on the windowsill."]
 },
 "history": [
  {"id": "the_root_pass", "stage": 0,
   "open": "Every weld starts with a root pass, {player}, the first bead down the middle of the joint. Get that wrong and everything on top of it is wrong too.",
   "options": [
    {"text": "How do you know it's right?", "reply": "You don't, not till the X-ray. So you do it right every time, and you sleep better.", "trust": 2, "impression": "listens"},
    {"text": "Sounds like a lot of fuss for a line of metal.", "reply": "A line of metal holding a ship together in a Baltic storm. Fuss is the job.", "trust": 2, "impression": "jokes"},
    {"text": "You teach it like it matters.", "reply": "Of everything I ever taught, that was what mattered. Every apprentice learns the root first.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_hook", "stage": 1,
   "open": "I finish every bead with a little hook at the end, {player}, a habit from my first foreman. Every apprentice I ever trained copied it without being asked.",
   "options": [
    {"text": "So you can tell your welds apart?", "reply": "From across a yard. A welder's hand is a signature, if you know how to read it.", "trust": 2, "impression": "listens"},
    {"text": "That's very sentimental for a welder.", "reply": "Don't tell anybody, broli. I have a reputation.", "trust": 2, "impression": "jokes"},
    {"text": "You're looking for someone's hook.", "reply": "Every day, on every hull. Jonas's, my apprentice. He made the hook smaller than mine, to annoy me.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_cap_pass", "stage": 2,
   "open": "Jonas was beside me on the cap pass that morning, {player}, the last bead, the pretty one. I flipped my hood up to check his work, and then it was white.",
   "options": [
    {"text": "Do you think he came through?", "reply": "He was a metre from me. Something that close doesn't stay behind, I'm sure of it. Where he landed, I don't know, and that's what keeps me up.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about him.", "reply": "Nineteen, skinny, played terrible music in the booth, and the best hands I'd had in twenty years. His mother made me promise to bring him home every night.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about him.", "reply": "No, I want to, which surprises me. It's like taking the hood off after a long shift.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Only you get this, {player}. I promised Jonas's mother I'd bring him home every night, and I check every seam on the Long Slips for his little hook, and I'm afraid of the day I find it.",
             "options": [
              {"text": "Then we'll look together.", "reply": "Four eyes on the seams, and only two of them arc-burned, so aciu for that, broli.", "trust": 3},
              {"text": "Whatever you find, you won't find it alone.", "reply": "Now I need to put the hood down for a minute, because a foreman doesn't cry at the slips.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. I've put my name to you, {player}, like a weld I stand behind forever, and I don't put my name on bad work.",
            "options": [
             {"text": "And I'll stand behind you.", "reply": "Then the seam's sound, root to cap. That's all a welder asks.", "trust": 3},
             {"text": "I'll hold you to that.", "reply": "Hold me to it every shift. A welder's word is the root pass everything else sits on.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel's a bad seam, {player}, and we both know it. Grind it out with me, and start again?",
                 "options": [
                  {"text": "Grind it out.", "reply": "Gerai, then help me with this plate, and we won't mention it.", "trust": 3},
                  {"text": "Only if you make cepelinai.", "reply": "Find me potatoes and I'll make you a dozen, and you'll be sorry you asked.", "trust": 3}
                 ]}
 }
}
