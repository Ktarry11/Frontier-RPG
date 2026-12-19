# -*- coding: utf-8 -*-
"""Edgars Kalnins (edgars_cultist): Waves 2 and 3, his group lines and voice sheet. The Caelora route, 18 Dec 2026."""
RID = "edgars_cultist"

VOICE = """# Edgars Kalnins: voice sheet

From his record (tools/writing/caelora_recruits.py) and his Wave 2 and Wave 3 lines. The Stonefallen, on the span with
Fuel Runner Matt Delgado, guarding the fuel sledges from the coal thieves. Profile: docs/recruits/edgars_kalnins.md.

- **Rhythm:** big, gentle and deadpan. Short plain sentences, said slowly, then a small grin that arrives late. He
  apologises to people after he's knocked them over, every time. Not Hugo (a Swedish goalkeeper, loud and happy) or
  Mathieu (a Sudbury crew boss, blunt): Edgars is a defenceman, and he talks like one, the quiet man who stands in
  front of the net and takes the hit.
- **Words, across his whole life:**
  - The ice: twelve seasons as a semi-pro defenceman in the Latvian league, the blue line, the boards, blocking shots,
    a clean check, the penalty box, the bench, the dressing room, the bus to away games. About a third.
  - His team: Martins the captain, Karlis in goal, Janis the rookie who was nineteen, Coach Ivars and his whiteboard,
    and the old team bus with the broken heater.
  - Riga: the Old Town, the Central Market in the old zeppelin hangars, grey peas with bacon, rye bread, a little black
    balsam in coffee, Jani at midsummer with oak wreaths and caraway cheese and jumping the fire, the pirts (the
    Latvian sauna with birch whisks), his day job driving a forklift at the port, his mother in Valmiera, his sister
    Ilze.
  - Latvian, lightly: "Labi" (fine, good), "Paldies" (thanks), "Nu" (well), "Prieka" (cheers), "ak Dievs" (oh God),
    "cau" (hi and bye). ASCII only. Never phonetic dialect.
- **Humour:** dry, slow, about hockey injuries and his own size.
- **To a group:** "the line", "everybody on the ice", never "guys".
- **Never:** lets anyone stand alone in front of something dangerous; leaves the ice before the last man; talks about
  the bus, until his arc lets him.
- **Instead of talking:** stands in front of whoever looks most frightened, arms folded, saying nothing.
- **Arc: rise** (captains Kindlewatch's fuel runners, and carries his team's names). **Alt: slide** (goes out onto the
  ice every night, alone, looking for a bus with its lights on).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "The Stonefallen",
  "dials": {"warmth": 1.2, "nerve": 1.6, "pride": 1.0, "restless": 0.8},
  "likes": ["dungeon", "boss"],
  "dislikes": ["quest_abandoned", "wipe"],
  "stages": {
   "stranger": "Cau, and stand behind me on the span, please, because the coal thieves throw things. My name's Edgars.",
   "acquaintance": "Riga, in Latvia. Twelve seasons I played defence in the Latvian league, and in the daytime I drove a forklift at the port, because the hockey didn't pay.",
   "companion": "That night the team bus stopped at a petrol station outside Jelgava, on the way home from an away game, and I got off to buy coffee for everybody. I was holding twelve coffees in a cardboard tray when the light came. I came through on the Hollow Stair with the tray, and no bus.",
   "friend": "The bus came through somewhere, with the whole team on it, I know it in my stomach. Martins, Karlis, little Janis who was nineteen. I look at every road on these islands for headlights, and there are no roads.",
   "sworn": "A defenceman's job is simple. Nobody gets to the net, and you're the last man back when everybody else goes forward. I'm your last man back now, always."
  },
  "moments": [
   {
    "id": "the_tray",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's turning a battered cardboard coffee tray over in his big hands, the kind with twelve holes, soft and grey with damp.",
    "options": [
     {"text": "Is that from the petrol station?", "trust": 12,
      "reply": "Twelve coffees, for the line and Coach Ivars. I drank three of them on the Hollow Stair that first night, because I was cold, and I've felt bad about it ever since. The other nine froze."},
     {"text": "Why keep a cardboard tray?", "trust": 0,
      "reply": "Because I promised them coffee, and I still owe it. You keep what you owe."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's already on his feet, standing in front of the rest of you, arms out, as if something might still come.",
    "line": "Stay down behind me for a moment. I'm the wall, it's what I'm for.",
    "options": [
     {"text": "It's over, Edgars.", "trust": 8, "mood": 4,
      "reply": "Labi, then I'll sit down, slowly, and somebody can tell me which part of me is bleeding."},
     {"text": "You can't block everything.", "trust": 2, "mood": 2,
      "reply": "No, but I can block most things, and the rest I apologise for after."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "Same rink, same drills, every day. My legs want a real game.",
   "leaving_good": "Good game, everybody, and nobody went to hospital. I'm going back to the span to watch the sledges.",
   "leaving_bored": "Skating circles isn't hockey, it's practice. Come and get me on the span when there's a match.",
   "after_wipe": "Behind me, everybody, and nobody moves until we know it's finished.",
   "wipe_warning": "Two goals against already. When Coach Ivars saw that, he changed the lines, and he was right.",
   "wipe_leave": "No, that's enough, I'm going back to the span. Three goals against in the same period is a beating, not bad luck.",
   "zone_warning": "This team is out of our league. We go home and train first.",
   "zone_leave": "I'm going back to the span, where the cold is only cold. Come with me.",
   "gear_refuse": "Paldies, but no. This armour fits like my old pads, and you don't change pads in the middle of a season.",
   "gear_taken": "Go on, take it. I played a whole final with a broken finger and no glove on that hand.",
   "gear_short": "This is a fan's jersey, not armour. Find me something a puck would bounce off.",
   "gear_upgrade": "Now that's good kit. A slapshot would bounce right off this.",
   "back": "Cau, you're back. I stood in the gate until the cold got into my boots, looking for you.",
   "send_word": "Edgars has sent word from the Stonefallen. The fuel sledges got through all week, and he's ready to go.",
   "walkout_talk": "I left the ice before the last whistle, and a defenceman doesn't do that. Sit, and I'll explain.",
   "neglect": "I waited so long I've guarded every sledge across the span twice. Matt Delgado says he'll marry me if I stay.",
   "asked_to_stay": "One more day, then. After that the sledges need me on the span.",
   "on_break": "Edgars is out on the span in the Stonefallen, guarding Fuel Runner Matt Delgado's sledges from the coal thieves. He'll be ready again in a few days.",
   "mail_yes": "Your letter came on the sled-skiff, frozen stiff, and I thawed it on the furnace to read it. I'll be in {town} in a few days.",
   "mail_later": "Not this week, the coal thieves are bold and Matt's sledges need me. Ask again soon, please.",
   "mail_see_me": "That's a thing to say across a table, not on paper. Come to the span, and I'll listen.",
   "quest_abandoned": "We leave the ice in the second period? Nobody wins a game from the dressing room."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "A warm room, a big plate, and a long bench. That's all a defenceman needs.", "kind": "open"},
   {"text": "And a sauna, if they have one, but they never do.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Final whistle, everybody, and nobody's in the hospital, so prieka to all of you.", "kind": "open"}],
  "boss_down": [{"text": "Into the boards and down, and I'm only a little bit sorry.", "kind": "reply"}],
  "close_call": [{"text": "Get behind me, now, everybody behind me!", "kind": "open"}],
  "zone_arrive": [{"text": "Feel the cold here, it bites through boots. This is real winter, like the old days at home.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "quiet", "humour": "dry", "manner": "gentle", "pace": "steady",
  "is": ["sporty", "worker", "patient", "young"],
  "likes": ["honest", "worker", "funny", "sporty"],
  "dislikes": ["showoff", "cynic"],
  "tags": ["sport", "snow", "road"],
  "warm_to": ["hugo_guardian", "mathieu_primalist", "eino_barbarian", "imelda_primalist"],
  "wary_of": ["silas_rogue"],
  "spar": ["hugo_guardian", "gunnar_barbarian"]
 },
 "lines": {
  "meet": "Edgars Kalnins, from Riga, a defenceman. Twelve seasons in front of the net, two front teeth that aren't mine, and I'm sorry in advance if I knock you over.",
  "meet_neighbour": "You crossed the span last week without waiting for the sledge guard. Next time, wait for me, please.",
  "ask_home": "Real snow where you're from, or the wet kind? Tell me about your winters.",
  "ask_work": "So what paid your rent, back home? In Latvia, hockey players all had a day job.",
  "answer_home": "Riga, in Latvia, on the Baltic. An old town with church spires, a market in the zeppelin hangars, and winters dark by four o'clock.",
  "answer_work": "Defence, twelve seasons in the Latvian league, semi-pro. In the daytime I drove a forklift at the port, because hockey pays in bruises.",
  "chat_food": "Grey peas with bacon and onion, the way my mother makes them in Valmiera, with rye bread and a glass of kefir.",
  "chat_sleep": "Like a log after a game, eleven hours. Up here the cold wakes me every two hours to check my toes are still there.",
  "chat_missing": "Jani, midsummer, the whole country in the countryside all night, oak wreaths on the men, flowers on the women, caraway cheese, beer, and jumping over the fire when the sun's barely gone.",
  "chat_here": "A petrol station outside Jelgava at night, with twelve coffees in a cardboard tray for the team. Then white, and then the Hollow Stair, still holding the tray, and no bus.",
  "tease_quiet": "Not many words from you, {name}. Good, a quiet bench wins games.",
  "tease_talker": "{name}, you'd talk through a whole penalty kill, and the referee would give you two minutes for it.",
  "tease_careful": "Every strap, every lace, every time, {name}. In the dressing room they'd call you the equipment manager.",
  "tease_bold": "Straight at the net with your head down, {name}. I've seen where that ends, against the boards.",
  "tease_any": "{name}, I'd put you on the fourth line, and you'd thank me, because the fourth line gets the best seats on the bus.",
  "tease_back": "Ha, a clean hit, {name}. I'll be grinning about that one all night.",
  "take_it_kindly": "Coach Ivars said that to me too, {name}, after every game, so I'm used to hearing it from people who are right.",
  "bristle": "Don't talk about my team, {name}. You never sat on that bus.",
  "needle_quiet": "Say something, please. A quiet dressing room before a game means everybody's scared.",
  "needle_talker": "Let the rest of us hear the play, please. Talking on the ice costs goals.",
  "needle_careful": "Laces are tied, pads are on, and the puck's already dropped. We skate now.",
  "needle_bold": "Easy, please, easy. The player who rushes the net alone ends up in the hospital, and I've visited them.",
  "needle_any": "Enough of that, please. It's getting into me like cold into wet socks.",
  "bite_back": "All game I'm the one standing in front of the net while you all chase the puck. That's a job too, and nobody puts it on the scoreboard.",
  "hurt": "Ak Dievs, that one went straight through the pads. I'm going to the span for a while.",
  "laugh_off": "The boys in the dressing room called me the wardrobe for twelve seasons, and I still bought their beers.",
  "apologise": "I hit you harder than I meant to, and I'm sorry, really. I always apologise after a check.",
  "double_down": "I stand by it. Somebody was about to skate into a hit they didn't see, and the bench has to shout.",
  "confide": "{name}, the team bus came through somewhere with everybody on it. I've looked at every road on these islands for headlights, and there aren't any roads.",
  "listen": "Sit down on the bench here, {name}. Talk, and I'll be quiet, which I'm good at.",
  "look_out": "Heads up, {name}, it's coming!",
  "accept": "Paldies, {name}, really, paldies.",
  "deflect": "This is nothing, {name}, I've blocked slapshots with my shins. Patch up whoever's really bleeding first.",
  "check_in": "Something's rattling you, {name}, like a player after a hit to the head. Talk to me, please.",
  "blame": "One player went in alone with no support, and the whole line paid for it.",
  "thank": "That one would have flattened me, and you got me out of the way before I saw it. I owe you a coffee for the rest of my life, and I keep my coffee promises.",
  "brush_off": "On the ice you cover for your partner, that's all. No thanks needed.",
  "worry": "Don't get up yet, {name}, wait, wait. I'm standing over you, and nothing gets past me.",
  "handed_down": "You found this first, so it goes back in your bag. Fair is fair on the ice.",
  "hand_fine": "Keep it, because better gear always comes off the next bus.",
  "hand_sulk": "Nu, the man blocking the shots gets nothing again. That's defence for you.",
  "turn_friendly": "You're good on the ice, {name}. Come out on the span with me sometime, I'll show you how to guard a sledge.",
  "turn_friends": "In hockey, {name}, the man you've played a hundred games beside is your brother, and we've played a hundred together.",
  "turn_grating": "We bang into each other like two defencemen on the same side of the ice, and still I cover your man.",
  "turn_rivals": "Whatever's between us, anything coming at you meets me first. I won't be smiling while it does.",
  "make_up": "This is stupid, {name}, and I'm too tired to carry it. Fist bump, like after a game, and it's over.",
  "defend": "Give {name} some room, please. They took every hit for this line today and didn't complain once.",
  "friend_left": "The line's lopsided without {name}. Every time I look to my left for them there's only ice.",
  "friend_back": "Cau, {name}, back on the ice at last! Come here, I've been holding your place on the bench.",
  "common_sport": "You move like somebody who's played on a team. What was it, and what position?",
  "common_snow": "You stand in the cold like it's an old neighbour. Where did you get your winters?",
  "common_road": "You've spent a lot of nights on a bus or in a truck, I think. Where were you always driving to?"
 }
}

GROUP = {
 "voice": "edgars_cultist.voice.md",
 "arc": {"shape": "rise", "alt": "slide"},
 "lines": {
  "g_roast": ["That was the worst game since the night our goalie scored on himself twice and asked the referee if it counted.",
              "Everybody on the ice, that was a beer league on a Sunday morning, all falling over and nobody marking."],
  "g_fire_back": ["Keep trying, please. The boys in the dressing room roasted me for twelve seasons, naked, with no escape.",
                  "Is that all you have? Coach Ivars said worse to me at the first intermission of every game."],
  "g_pile_on": ["Continue, please, I'm enjoying the replay.",
                "And that's the gentle version of it, believe me."],
  "g_peacemake": ["Stop, both of you. Two players fighting on the same team is how the other side scores."],
  "g_take_side": ["Listen to {name}, everybody on the ice. That's the right play, and I'd say it in the dressing room too."],
  "g_left_out": ["Carry on, I'll sit on the bench and tape my stick."],
  "g_include": ["Shove up, everybody, so {name} gets a spot on the bench out of the wind."],
  "g_bad_plan": ["That way, somebody gets crushed against the boards. We dump it in and go round."],
  "g_plan_yes": ["Labi, that plan has a defence in it. We go, everybody, line change."],
  "g_plan_no": ["No, not up the middle, please. The middle is where the big ones wait for you."],
  "g_hype": ["Final whistle, everybody, and we won! Prieka, every single one of you!"],
  "g_toast": ["Prieka, to everybody on the bench, and to everybody still on the bus somewhere."],
  "g_cheers": ["To whoever blocked a shot today, which was every one of you, so prieka."],
  "g_quiet_line": ["On the bus home after a game Martins always sang, badly, the same old song about the sea, and the whole bus sang the chorus, even Coach Ivars, even after a loss."],
  "g_after_wipe": ["Behind me, everybody, and nobody moves until we know it's finished."],
  "g_crew": ["This is a good line, everybody. Any shot at any of you, I'm putting my body in its way."],
  "g_exasperated": ["Ak Dievs, this again. Somebody give me something to block before I say a bad word."],
  "g_love_sharp": ["{name} sees the pass coming two seconds early. In Riga we'd have made them captain."],
  "g_love_kind": ["Nobody on this line goes hungry while {name} is near. My mother would send them home with a whole loaf of rye."],
  "g_love_funny": ["Even after a loss {name} has the bench laughing, which takes more talent than scoring."],
  "g_love_brave": ["Into the corner after the puck, every time, without looking, that's {name}. I'd want them as my partner."],
  "g_love_steady": ["Nothing rattles {name}, even with the crowd screaming. I'd play on a pair with them any night."],
  "g_love_clever": ["{name} sees the whole ice like a coach with a whiteboard. My head is full of pucks, so paldies."],
  "g_love_honest": ["Coach Ivars never sugared anything, and {name} doesn't either. It feels like being coached again."],
  "g_love_quiet": ["{name} saves every word for when it matters, and I could sit out a long bus ride beside that."],
  "g_love_fierce": ["Open ice, head up, and {name} arrives like a train. Nobody gets up quickly after that."],
  "g_love_warm": ["Sitting by {name}, even the Stonefallen feels like the dressing room after a win. Keep it coming."],
  "g_loved": ["Stop, please, or the span gets a very large man with wet eyes.",
              "Paldies, that goes in my pocket, next to the coffee tray."],
  "g_hate_sharp": ["{name} chirps everybody from the bench and thinks it's funny. In Riga that's how you get your teeth loosened."],
  "g_hate_kind": ["{name} is so polite they'd say sorry to a slapshot for being in its way."],
  "g_hate_funny": ["{name} jokes while somebody's down on the ice. We laugh in the dressing room after the doctor's gone."],
  "g_hate_brave": ["{name} goes up the middle alone every time. I've visited players like that in the hospital."],
  "g_hate_steady": ["{name} glides around while the clock runs down, and the scoreboard doesn't wait for anybody."],
  "g_hate_clever": ["{name} explains every play after it's over, and the puck has never cared for explanations."],
  "g_hate_honest": ["Whatever {name} thinks, they say it straight away, hard as a puck. Some words should wait for the bus home."],
  "g_hate_quiet": ["{name} sees a man coming free and says nothing. On the ice, that's how goals happen."],
  "g_hate_fierce": ["{name} plays angry, and angry players take penalties. The rest of us kill them off."],
  "g_hate_warm": ["Ak Dievs, {name} is a hockey mother banging on the glass. Let people play."],
  "g_respect": ["You and me, {name}, we bump. Still, I've never once seen you leave a teammate alone in the corner, and I'll say so."],
  "g_call_out": ["{name}, you went in with nobody behind you. Somebody nearly got carried off today."],
  "g_stung": ["Nu, {name}, that one got through the pads."],
  "g_concede": ["The defenceman misread it and {name} read it right. Write it on the whiteboard."],
  "g_nod": ["Labi, {name}, that was a beautiful play."],
  "g_callback_save": ["When it came at me in there, {name} knocked me clear before I saw it. A defenceman remembers who covered him."],
  "g_callback_clutch": ["Alone in our end with the rest of us down, {name} held. In Riga the whole arena would have stood up."],
  "g_callback_callout": ["Once, at the bench, {name} told the big defenceman he'd played it wrong. He had, and that was worse."],
  "g_former_rivals": ["{name} and I used to bang like two players in a scrum at the net. Now they're my first choice for a pair."],
  "g_changed": ["This line has me saying my team's names out loud. Last winter I couldn't get past Martins."],
  "g_unguarded": ["Little Janis was so nervous at his first game that he put his skates on the wrong feet, and nobody told him until the warm-up. He scored that night anyway.",
                  "In 2023, when Latvia won the bronze, the whole country got a day off, and I drove my forklift round the port with a flag on it and nobody stopped me."],
  "g_clipped": ["No, it's nothing. Pass me the tape."],
  "g_noticed_open": ["At the fire Edgars reads his teammates' names out like a line-up now, one by one. Nobody comments, and he carries on."],
  "arg_ask": ["Two ways to play it, {player}, and I can't pick. You're the coach, so you decide.",
              "Call the play, {player}, before the clock runs out."],
  "arg_backed_me": ["Paldies, {player}, that's how I'd have played it."],
  "arg_backed_them": ["Their play it is, {player}, and the big defenceman stays back."],
  "arg_stayed_out": ["You sat that shift out, {player}. Smart, maybe, and I noticed."],
  "arg_always_their_side": ["Once more you side with {name}, {player}, and my stick tape is filling with marks."],
  "arg_wallflower": ["If nobody calls the play, the old defenceman calls it, and nobody argues on the bench."],
  "arg_reject": ["No, {player}, not that one. I'll play almost any way you ask, but not that."],
  "arg_grumble": ["Their play, then, and we'll see. If the defenceman turns out right, I'll say so once, quietly."],
  "arg_settled": ["Labi, it's decided. Line change, and no more talking."],
  "seen_listens": ["Before deciding, {player} lets the whole bench speak. The good coaches did that."],
  "seen_truth": ["Win or lose, {player} tells you the score plainly. I'd play for them any night."],
  "seen_jokes": ["{player} gets a scared bench laughing. Coach Ivars could do that down two goals."],
  "seen_stays_out": ["When we argue, {player} keeps off the ice. Sometimes the coach has to step in, though."],
  "seen_biased": ["Some on this line get more ice time from {player} than others, and the whole bench can count."],
  "seen_harsh": ["{player} skates the bench like an angry coach. Some teams need that, and some just quit."],
  "seed_right": ["Your call in there was the right one, {player}, and I've been replaying it all afternoon."],
  "seed_remember": ["A thing you said this morning stays with me, {player}, like a chant from the stands."],
  "seed_wrong": ["That was the wrong call, {player}. The bounce went our way, and a bounce isn't a system."],
  "talk_aftermath_near_death": ["My heart's still going like the third period, {player}. Sit with me a minute."],
  "talk_aftermath_wipe": ["We lost that one. Come to the bench, and we'll watch the tape in our heads, shift by shift."],
  "talk_aftermath_blame_self": ["That goal's on me, {player}. My man got loose and buried it."],
  "talk_aftermath_first_clear": ["Won, and nobody went to the hospital! At home that's a sauna and beers for the whole team."],
  "talk_development": ["{player}, could you give me a minute? There's something rattling around in my helmet."],
  "talk_relationship_hard_on": ["Ease off {name}, {player}. They're playing hurt, and you can't see it."],
  "talk_relationship_likes_me": ["{name} keeps sitting next to me on the bench, {player}. Perhaps a big quiet wall is restful."],
  "talk_relationship_respect_hate": ["Everything {name} does annoys me, {player}, yet I'd block any shot for them. Explain that to me."],
  "talk_relationship_acting_off": ["Have you seen {name} today, {player}? Slow on every shift, like a player hiding an injury."],
  "talk_confrontation_favour": ["The good minutes always go to {name}, {player}, and the bench notices."],
  "talk_confrontation_dislike": ["You've got no patience for {name}, {player}, and it shows like a red jersey on white ice."],
  "talk_confrontation_risks": ["You rush in too fast, {player}. Players who did that ended their careers on a stretcher."],
  "talk_confrontation_trust": ["Do you trust me as your last man back, {player}? Tell me now, before the puck drops."],
  "talk_confrontation_wrong": ["On {name} you've made a bad read, {player}, and better the bench tells you than the scoreboard."],
  "talk_confrontation_decided": ["So {name} is decided in your head, {player}. We'll see if the game agrees."],
  "talk_lands_aftermath": ["Paldies, {player}, that beats black balsam in coffee."],
  "talk_lands_development": ["The big defenceman is taking advice for once. My sister Ilze would call that a miracle."],
  "talk_lands_relationship": ["On {name}, your eyes beat mine, {player}. They get the seat beside me on the bus tonight."],
  "talk_lands_confrontation": ["Labi, I hear you, and tomorrow we both skate cleaner."],
  "talk_shrug_aftermath": ["Possibly, and I'll know after a night's sleep."],
  "talk_shrug_development": ["Possibly, possibly not. The puck bounces how it likes."],
  "talk_shrug_relationship": ["Could be, but {name} plays their cards close to the chest."],
  "talk_shrug_confrontation": ["We find out in the next game, then, like always."],
  "talk_stings_aftermath": ["That's a heavy bag to carry for one night. The span will have me a while."],
  "talk_stings_development": ["Not the score I wanted, and the scoreboard's usually right."],
  "talk_stings_relationship": ["That's a cheap shot at {name}, and at me. Let it go, please."],
  "talk_stings_confrontation": ["That one went through the pads, {player}. I'll be on the span until it stops ringing."],
  "talk_door_closed": ["Not tonight, please. I'm still on a bus somewhere outside Jelgava, and I'll be back tomorrow."],
  "talk_re_aftermath_comfort": ["Paldies, {player}, that was kind, and I needed it."],
  "talk_re_aftermath_honest": ["Correct, and a friend's voice hits softer than a puck."],
  "talk_re_aftermath_joke": ["Ha, that's a cheap shot, and I'm laughing, so you win."],
  "talk_re_aftermath_listen": ["You let me ramble like a commentator in overtime, so paldies."],
  "talk_re_aftermath_tough": ["Yes, it was a bad game, the buzzer's gone, and tomorrow we play again."],
  "talk_re_clear_comfort": ["Good game, no? Everybody skated off."],
  "talk_re_clear_honest": ["Solid work, but we hit the post once and got lucky. Tomorrow, no posts in the plan."],
  "talk_re_clear_joke": ["For that the black balsam's on me, if any bottle of it ever floats up here."],
  "talk_re_clear_listen": ["Thanks for letting me talk. A win makes me chatty, which is rare."],
  "talk_re_clear_tough": ["Sticks down, everybody, tomorrow there's another game."],
  "talk_re_confrontation_comfort": ["That's decent of you, {player}, and I accept it."],
  "talk_re_confrontation_honest": ["Straight talk, good. On the ice nothing else works."],
  "talk_re_confrontation_joke": ["You'd tell jokes in a penalty shootout. Fine, we leave it."],
  "talk_re_confrontation_listen": ["You took in all of it, and that's enough for me."],
  "talk_re_confrontation_tough": ["Agreed, it's said, and the stick goes back in the rack."],
  "talk_re_development_comfort": ["Kind of you. That goes in the pocket with the coffee tray."],
  "talk_re_development_honest": ["That's true, and it wanted saying, so paldies."],
  "talk_re_development_joke": ["Ha, little Janis said that once, and he only ever knew about goals."],
  "talk_re_development_listen": ["You let me go on, and your eyes stayed on me, not the door. That means something."],
  "talk_re_development_tough": ["Less sulking, more skating, yes. Coach Ivars shouted that at every practice."],
  "talk_re_relationship_comfort": ["Maybe that was a late check on {name}. I'll go gentler."],
  "talk_re_relationship_honest": ["That's {name} exactly, and I don't like hearing it."],
  "talk_re_relationship_joke": ["Ha, one away trip on the bus with {name} and we'd both be asleep by the second hour."],
  "talk_re_relationship_listen": ["Paldies for sitting through my grumbling about {name}. My shoulders are lighter."],
  "talk_re_relationship_tough": ["Fine, I'll find {name} and fist bump it out tonight. Paldies for the push."],
  "arc_cracks": ["I bought nine coffees at Rosa's cookhouse this morning, {player}, without thinking, and stood there with the tray. Then I drank them all, slowly, before anybody asked who they were for."],
  "arc_turn": ["Every sledge I guard across the span, {player}, I'm guarding the bus in my head. Maybe I should look for the real one."],
  "arc_become": ["They're in the Rimefields, {player}, in the barley, in their seats, with their kit bags on their knees, asleep in the cold. Young Torgun cut their names on the kneeling statue, and I'm captain of the fuel runners now, because the coffee doesn't fetch itself."],
  "arc_failed": ["I'm going out on the span for a while, alone. Don't send anybody, please."],
  "alt_turn": ["Just one more night on the ice, {player}, looking for headlights. Then sleep, on my mother's life."],
  "alt_become": ["Some nights out there I see lights in the barley, like a bus with the engine running. Leave me the lantern and go to bed."],
  "g_roast_after": ["That was a mess, everybody, and I love every one of you, and tomorrow we play our system."],
  "g_after_wipe_after": ["Everybody's here, and everybody's breathing. In hockey that's still a point."],
  "g_toast_after": ["Prieka, to everybody here, and to Martins, Karlis, Janis and Coach Ivars, on the bus. Your missing people too, out loud."],
  "g_crew_after": ["This is my line now, and at Jani you're all coming to Riga for an oak wreath each."],
  "g_quiet_line_after": ["I captain the fuel runners now, and every morning I sing Martins's old song about the sea on the span, badly, and the runners sing the chorus. The bus kept singing, so we do too."],
  "g_loved_after": ["Paldies, all of you, really. Sit, there's coffee, and this time I bought enough for all of you."],
  "g_roast_alt_after": ["That was bad, all of it. Coach Ivars would have benched us."],
  "g_after_wipe_alt_after": ["Up, everybody, back out there, and no talking about it."],
  "g_toast_alt_after": ["To the bus. Tonight I'm going out to look again."],
  "g_crew_alt_after": ["You're a line, more or less. The fourth line in 2019 was worse."],
  "g_quiet_line_alt_after": ["At home it's Jani soon, and everyone will jump the fire, and I'll be out on the ice looking for headlights."],
  "g_loved_alt_after": ["Yes, yes, paldies. Where did my lantern go? It's nearly dark."],
  "lately_lean": ["Says his teammates' names at the fire like a man reading out a line-up, and smiles at the stories."],
  "lately_lean_alt": ["Goes out onto the Rimefields at night with a lantern, alone, and comes back at dawn with nothing."],
  "lately_set": ["Runs the fuel sledges across the span himself now, and the runners call him captain."],
  "lately_set_alt": ["Keeps a lantern lit in the gate all night, facing the Rimefields, and won't let anyone put it out."],
  "lately_done": ["Sings an old Latvian song about the sea every morning on the span, and the fuel runners sing the chorus."],
  "lately_done_alt": ["Says he can see the bus's lights out in the barley some nights, and won't sleep until they go out."],
  "lately_failed": ["Has stopped guarding the sledges, and sits on the span with the coffee tray on his knees."],
  "t_raise": ["A question for the bench while we rest, everybody answers: {topic}",
              "One for the fire, everybody, and the defenceman answers last: {topic}"],
  "t_react_warm": ["Labi, {name}, there's real weight in that one."],
  "t_react_laugh": ["Ha, {name}, Martins would have stolen that for the bus!"],
  "t_react_tease": ["That's a post-game interview, {name}, and we want the dressing room version."],
  "t_react_same": ["Ak Dievs, {name}, that was going to be mine, word for word."],
  "t_ask_player": ["Over to you, {player}. The bench is waiting, and defencemen are patient, but only for one period."],
  "t_guess_player": ["I'd bet my stick {player} answers in one short line and then stares at the fire."],
  "topic_miss_most": ["Jani, midsummer, the whole team at Martins's grandmother's farm, oak wreaths on, jumping the fire at two in the morning."],
  "topic_first_night": ["On the Hollow Stair with twelve coffees in a tray, drinking them one by one to stay warm, and counting the ones left for the team."],
  "topic_worst_shift": ["A playoff game in 2018 when I blocked eleven shots and lost three teeth, and we lost in overtime anyway."],
  "topic_last_meal": ["A petrol station hot dog outside Jelgava at midnight, and the first sip of the coffee before everything went white."],
  "topic_useless_skill": ["I can stop a puck at a hundred and fifty kilometres an hour with my shin. Up here nobody's invented the puck."],
  "topic_here_better": ["Nobody in Kindlewatch has ever asked me why I don't play in the NHL. In Riga, every taxi driver asked."],
  "topic_kid_trouble": ["At eight I flooded my mother's whole yard in Valmiera with the garden hose in January, to make a rink. It worked, and she didn't speak to me until spring."],
  "topic_settle_down": ["A flat in Riga near the arena, Sunday lunch at my mother's, and the whole team round on Saturdays for the game on television."]
 },
 "history": [
  {"id": "the_blue_line", "stage": 0,
   "open": "A defenceman lives on the blue line, {player}. You stay back when everybody else goes forward, and if the play breaks down you're the last one between them and the net.",
   "options": [
    {"text": "Doesn't that get lonely?", "reply": "Sometimes, a little. But the goalie talks to you all game, so you're never really alone back there.", "trust": 2, "impression": "listens"},
    {"text": "So you just stand there and get hit.", "reply": "Mostly, yes, and I'm excellent at it, ask my teeth.", "trust": 2, "impression": "jokes"},
    {"text": "That's what you do for us.", "reply": "That's my job, for anybody, everywhere. It's easier than thinking.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_bus", "stage": 1,
   "open": "Twelve seasons on the same old team bus, {player}, with a heater that only worked on the left side, so the veterans sat on the left.",
   "options": [
    {"text": "Where did you sit?", "reply": "On the right, by the window, with my knees against the seat in front. I gave the left side to little Janis because he was always cold.", "trust": 2, "impression": "listens"},
    {"text": "Sounds miserable.", "reply": "It was the best place in the world. You lose, you sing, you win, you sing louder.", "trust": 2, "impression": "jokes"},
    {"text": "You're still looking for it.", "reply": "Every night, yes, for headlights. There are no roads here, and still I look.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_coffee", "stage": 2,
   "open": "I got off the bus at a petrol station outside Jelgava to buy coffee for everybody, {player}. Coach Ivars said hurry up. The light came while I was paying.",
   "options": [
    {"text": "Do you think the bus came through?", "reply": "Something that size doesn't disappear. It came through somewhere on these islands, with the engine running, I feel it in my stomach.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about your team.", "reply": "Martins, the captain, who sang. Karlis in goal, who talked to his posts. Janis, nineteen, who put his skates on the wrong feet. Good people, all of them.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about it.", "reply": "No, I think I want to, now. It's strange, it's like taking off wet gloves.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Here's what nobody else knows, {player}. Every sledge I guard across the span, I'm guarding the bus in my head, and I keep a coffee tray in my pack because I still owe them.",
             "options": [
              {"text": "Then we'll find the bus together.", "reply": "Two men looking for headlights see twice as far, so paldies for that.", "trust": 3},
              {"text": "Whatever's out there, you won't face it alone.", "reply": "Now I need to go and stand on the span for a minute, because a defenceman doesn't cry on the bench.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. I'm your last man back, {player}, always, and nothing gets to you without going through me first.",
            "options": [
             {"text": "And I'll cover you.", "reply": "Then we're a pair, the best kind. That's all a defenceman wants.", "trust": 3},
             {"text": "I'll hold you to that.", "reply": "Hold me to it every shift. A defenceman's word is the boards everything else bounces off.", "trust": 3}
            ]},
  "reconciled": {"open": "This fight weighs more than my whole kit bag, {player}. Fist bump, like after a game, and it's over?",
                 "options": [
                  {"text": "It's over.", "reply": "Labi, then help me carry this sledge, and we won't mention it.", "trust": 3},
                  {"text": "Only if you buy the coffee.", "reply": "I always buy the coffee, that's the whole problem. Deal, and I'll bring the tray.", "trust": 3}
                 ]}
 }
}
