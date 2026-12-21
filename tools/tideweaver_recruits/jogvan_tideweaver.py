# -*- coding: utf-8 -*-
"""Jogvan Joensen (jogvan_tideweaver): Waves 2 and 3, his group lines and voice sheet. The Tideweaver recruits, 21 Dec 2026."""
RID = "jogvan_tideweaver"

VOICE = """# Jogvan Joensen: voice sheet

From his record (tools/writing/tideweaver_recruits.py) and his Wave 2 and Wave 3 lines. Silverpine South, on the
Lordamere shore at the Decrepit Ferry beside Ferryman Gael, mending nets and walking the shore every morning. Profile:
docs/recruits/jogvan_joensen.md.

- **Rhythm:** slow, low and dry. Short plain sentences with long pauses between them, then once in a while a whole
  sentence of startling tenderness. Understatement is his first language: a storm is "a bit of weather", a disaster is
  "not ideal". Not Sondre (a young Norwegian teacher, earnest) or Mantas (a Lithuanian welder, cynical): Jogvan is
  fifty-two, patient, and funny only if you're listening closely.
- **Words, across his whole life:**
  - The deep water: longlines a kilometre down, hooks and bait, halibut and ling, the winch, hauling at dawn, the
    swell off Fugloy, the fog, gulls following the boat, the bird cliffs, salt in everything. About a third.
  - Klaksvik and the islands: the tunnels under the sea, sheep on every slope, wind-dried mutton in the hjallur, the
    chain dance at Olavsoka on the twenty-ninth of July, the old ballads with a hundred verses, rain sideways.
  - His people: Kristian, who teaches history in Torshavn and drags him to the dance; Annika, his ex-wife, and her
    rhubarb jam; his grown daughters Turid and Sunneva; his sister Marjun; her boy Roi, his deckhand.
  - Faroese, lightly: "takk" (thanks), "ja" and "nei", "skal" for a toast, "godan dag". ASCII only. Never phonetic
    dialect.
- **Humour:** bone dry, deadpan, delivered without looking up from his knots.
- **To a group:** "lads and lasses", "all of you", never "guys".
- **Never:** hurries; wastes bait; says Roi's name lightly.
- **Instead of talking:** ties a knot, unties it, and ties it again.
- **Being bisexual:** said lightly. Annika is the wife he stayed friends with; Kristian is the man he goes home to.
- **Arc: let_go** (Roi drowned in Lordamere and Gael buried him under an oar; Jogvan sings the ballad over him and puts
  the hook in the ground). **Alt: homesick** (the islands, the fog, the dance he isn't at).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "Silverpine South",
  "dials": {"warmth": 0.9, "nerve": 1.3, "pride": 1.0, "restless": 0.6},
  "likes": ["quest", "dungeon"],
  "dislikes": ["grinding", "quest_abandoned"],
  "stages": {
   "stranger": "Mind the rope there, it's holding the boat and the boat's holding me. Jogvan, from the Faroes, and you're welcome to the fire if you sit quiet.",
   "acquaintance": "Thirty winters I set lines a kilometre down off the islands, for halibut mostly, and ling when the halibut were sulking. You learn to wait, out there, and you learn that the sea isn't interested in your plans.",
   "companion": "We were hauling at dawn, me and my sister's boy on the deck, when the water went white as milk. Something turned over far down below the boat, slow and pale. Then I was swimming in a black lake with no boat at all.",
   "friend": "Roi was right beside me on the deck, twenty years old, baiting hooks and singing badly. If I came through into this lake then so did he, and he swims well, when he isn't showing off. I walk the shore every morning for his yellow coat.",
   "sworn": "On the islands, when the dance gets going, everybody links arms and nobody lets go, the whole night, all hundred verses. That's you and me now, I'm afraid, and I'm not a man who lets go."
  },
  "moments": [
   {
    "id": "the_hook",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's sitting on an upturned crate with a rusty halibut hook in his palm, turning it to the firelight the way you'd turn a coin.",
    "options": [
     {"text": "That's a big hook.", "trust": 2,
      "reply": "Halibut get bigger than a man, some of them. My grandfather gave me this one when I was fourteen and said a hook's only as good as the patience on the other end of it."},
     {"text": "Who are you thinking about?", "trust": 12,
      "reply": "It's the boy I'm thinking of. Roi lost three hooks over the side his first week and I shouted at him like my father shouted at me. I'd give a great deal to shout at him once more."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he sits up slowly, checks that every finger still bends, and then looks round at each of you in turn without saying a word.",
    "line": "Now that wasn't ideal, as my brother-in-law says when the engine catches fire.",
    "options": [
     {"text": "Are you all right, Jogvan?", "trust": 8, "mood": 4,
      "reply": "I've been knocked flat by the sea more times than you've had dinners. Ja, I'm fine, and takk for asking."},
     {"text": "We'll do better.", "trust": 2, "mood": 2,
      "reply": "We will, or we won't, and either way we get up first. Give me your hand, I'm old."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "We've walked this same bit of ground so often the grass knows our names. Somewhere new would be good, if nobody minds.",
   "leaving_good": "A good stretch, that, and everybody's still got their fingers. I'll go back to the lake a while and mend Gael's nets.",
   "leaving_bored": "Same ground, same weather, same everything, and I've had thirty winters of that already. I'll be at the ferry when there's something new.",
   "after_wipe": "Up slowly, all of you, and count your fingers before you count anything else.",
   "wipe_warning": "Two times down the same hole now. A third and I'm going home to my nets, and I mean it.",
   "wipe_leave": "Nei, that's three, and three is when a sensible man ties up the boat. I'm going back to the lake.",
   "zone_warning": "This is weather we've no business being out in. I'd turn the boat round, if it were my boat.",
   "zone_leave": "I'm going back to the ferry before this place drowns us all. Come with me, Gael has soup, of a sort.",
   "gear_refuse": "Nei, takk, I'd sink like an anchor in that. Something I can row in, please.",
   "gear_taken": "Take it, take it. I fished in the same jumper for eleven years.",
   "gear_short": "This is thinner than a summer in Torshavn. Something with a bit more wool in it, if there's any going.",
   "gear_upgrade": "Now that's a good bit of work, warm and it moves with me. Takk, whoever made it.",
   "back": "There you are, then. I'd started to think the lake had you.",
   "send_word": "Jogvan has sent word from the Decrepit Ferry. The nets are mended and he's ready when you are.",
   "walkout_talk": "I left the crew, and that was poorly done of me. Come down to the lake and I'll explain it slowly.",
   "neglect": "I waited long enough to teach Dockhand Pim to bait a hook properly. He's still terrible, and now he's proud of it.",
   "asked_to_stay": "One more day, then, and after that the nets want me.",
   "on_break": "Jogvan is mending nets on the Lordamere shore for Ferryman Gael. He'll be ready again in a few days.",
   "mail_yes": "Your letter came over on Gael's boat, a bit damp. I'll be in {town} in a few days, and I'll bring dried fish whether you like it or not.",
   "mail_later": "Not yet, if you'll forgive me. Gael's caulking the ferry and he can't do the bow on his own. Write again next week.",
   "mail_see_me": "That's a thing to say face to face, not on paper. Come down to the ferry and say it there.",
   "quest_abandoned": "We just left it? You don't leave a line in the water, lads, something eats the bait and the hooks with it."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "Somewhere warm, first, and something hot to drink, and then I'll look at the town.", "kind": "open"},
   {"text": "And if it has a harbour, I'll be there by evening, so don't wait for me.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Everybody up from the deep and nobody left on the line. That'll do nicely.", "kind": "open"}],
  "boss_down": [{"text": "Hauled it up, the big one, hand over hand. My grandfather would have whistled.", "kind": "reply"}],
  "close_call": [{"text": "Hold fast, all of you, there's a big swell coming in!", "kind": "open"}],
  "zone_arrive": [{"text": "Fog coming down here, or close enough. Keep each other in sight, please.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "quiet", "humour": "dry", "manner": "gentle", "pace": "steady",
  "is": ["worker", "patient", "outdoors", "elder"],
  "likes": ["honest", "quiet", "patient", "worker"],
  "dislikes": ["loud", "showoff"],
  "tags": ["boats", "scandinavian", "parent", "snow"],
  "warm_to": ["sondre_stormbringer", "mathieu_primalist", "mantas_witchhunter", "luka_stormbringer"],
  "wary_of": ["raul_barbarian"],
  "spar": ["connor_shaman"]
 },
 "lines": {
  "meet": "Jogvan Joensen, fisherman, from Klaksvik on the Faroe Islands. Eighteen little islands in the North Atlantic, more sheep than people, more fog than sheep.",
  "meet_neighbour": "You camp a few doors from me and you snore like a winch. I've slept beside worse, mind.",
  "ask_home": "Mountains, flat ground, or somewhere with a bit of sea in it? Where did you grow, then?",
  "ask_work": "And what was your trade, before? Your hands have done something for a living.",
  "answer_home": "Klaksvik, on Bordoy, the second town in the Faroes, which means about five thousand people and a fish factory and one very good bakery.",
  "answer_work": "Longlining, out past Fugloy in the deep water, for halibut and ling. Thirty winters of it, and my father's forty before me.",
  "chat_food": "Wind-dried mutton, hung in the shed all winter till it's strong enough to make you weep. Kristian won't eat it, and my daughters pretend to.",
  "chat_sleep": "On the boat you sleep four hours and you're glad of them. Here I sleep eight and wake up feeling guilty.",
  "chat_missing": "The chain dance at Olavsoka, everybody linked arms in the old hall in Torshavn, singing a ballad that takes two hours, and Kristian elbowing me when I forget the words.",
  "chat_here": "The water went white and I was swimming in a black lake with no boat under me. Gael tried to hit me with an oar, which was fair enough.",
  "tease_quiet": "A fine pair we'd make on a boat, {name}, nobody saying a word all season.",
  "tease_talker": "Breathe now and then, {name}, or the fish will hear you coming from Fugloy.",
  "tease_careful": "Checking the knot a fourth time, {name}? Good, the sea likes a careful man.",
  "tease_bold": "{name}, you'd have been over the side of my boat in the first week, and I'd have hauled you back laughing.",
  "tease_any": "{name}, you hold that weapon the way my nephew held a gutting knife, blade first towards his own thumb.",
  "tease_back": "Ha, ja, fair enough, {name}. I'll let that one go past.",
  "take_it_kindly": "My daughters say much worse than that to me at Christmas, {name}, so that's almost kind.",
  "bristle": "Not the boy, {name}, please. You never met him and you never will.",
  "needle_quiet": "Say it, whatever it is. A man who sees bad weather and keeps quiet loses the boat.",
  "needle_talker": "A bit less, please, the lake talks quietly and you're drowning it out.",
  "needle_careful": "The knot's tied, it's tied well, and the tide's going out while you look at it.",
  "needle_bold": "Take it slower, please, the sea never rewarded a man for hurrying.",
  "needle_any": "Leave it now, please. It's grating on me like sand in a boot.",
  "bite_back": "I've hauled the whole crew up out of the water at one time or another, and I'd like that remembered.",
  "hurt": "That one went down deep, like a stone off the rail. I'll be at the water.",
  "laugh_off": "I've been laughed at by a whole fish factory for falling in the harbour at my own wedding, so carry on.",
  "apologise": "I was short with you, and you didn't earn it. I'm sorry, the cold gets into my tongue some days.",
  "double_down": "Nei, it was true when I said it and it's true now. Fifty-two years, and I've never yet said a thing I didn't mean.",
  "confide": "{name}, the boy was my sister's son, Roi, twenty years old, and he was on my deck because I asked her to let him come. Every morning I walk that shore, I'm walking it for her as well.",
  "listen": "Sit, {name}, the crate's big enough. Take your time, I've nowhere to be.",
  "look_out": "Mind yourself, {name}, there's one at your back!",
  "accept": "Takk, {name}, that's a kind thing and I won't forget it.",
  "deflect": "Only a nick, {name}, the gutting knife did worse every winter. Save the bandage for the young ones.",
  "check_in": "{name}, you've hardly eaten since the fight, and you're never off your food. What's sitting on you?",
  "blame": "Somebody slipped their mooring without a word, and the rest of us had to go out after them.",
  "thank": "I'd not have seen that coming in a month of watching. Takk, and the next fish I catch is yours.",
  "brush_off": "Anybody would've hauled me out, and you'd have done it for anyone. Never mind it.",
  "worry": "Easy, {name}, easy, breathe slow with me. In through the nose, out through the mouth, like rowing. I've got you.",
  "handed_down": "You spotted it first, so it's yours, fair and square, like the first fish on the line.",
  "hand_fine": "You have it. Something else will come up on the next line.",
  "hand_sulk": "Ja, the old man gets the empty net again. Well, I'm used to it.",
  "turn_friendly": "A rare thing, {name}, a person who knows when not to talk. I like your company.",
  "turn_friends": "On the islands we'd say you've a good hand on the line, {name}. It means I'd trust you with the boat.",
  "turn_grating": "We rub like two boats tied up too close in a swell. I'll still throw you a line.",
  "turn_rivals": "Over the side you go, and I'll still haul you up, that's the law of the sea. Don't expect me to like it.",
  "make_up": "This quarrel's an old net full of holes, and I'm tired of mending it. Share my supper tonight and we'll cut it loose.",
  "defend": "That's enough, now. {name} carried more than their share today, and I watched them do it.",
  "friend_left": "The fire's too quiet these nights. I keep leaving a crate out for {name}.",
  "friend_back": "Ah, {name}, back from the deep. Come and warm your hands.",
  "common_boats": "You walk like a deck's moving under you. What did you fish, or sail, back home?",
  "common_scandinavian": "You say that word the way my grandmother did. Was it Norway, or Iceland, or somewhere near?",
  "common_parent": "You talk about your children the way I talk about mine, too often and not often enough. How old are they now?",
  "common_snow": "You don't flinch at the cold, I've seen it. Where did you learn to live with a proper winter?"
 }
}

GROUP = {
 "voice": "jogvan_tideweaver.voice.md",
 "arc": {"shape": "let_go", "alt": "homesick"},
 "lines": {
  "g_roast": ["That was the worst bit of work since my brother-in-law tried to land a halibut with a butterfly net, lads and lasses.",
              "That was like watching a boatful of tourists try to gut a fish, all elbows and screaming."],
  "g_fire_back": ["Carry on, the whole fish factory in Klaksvik said worse when I fell off the pier at my own wedding.",
                  "Is that it? My daughters do better than that before breakfast."],
  "g_pile_on": ["Ja, and they've left out the best bit, tell them the rest.",
                "That's true, all of it, and I've been waiting a week for someone to say it."],
  "g_peacemake": ["Enough, the pair of you. Two men fighting over the wheel is how the boat ends up on the rocks."],
  "g_take_side": ["Do what {name} says, lads and lasses. I'd back them in front of the Klaksvik harbourmaster."],
  "g_left_out": ["Never mind me, I'll sit here with the knots. They don't argue back."],
  "g_include": ["Pull a crate over, {name}, out of the wind. The tea's black as tar and it'll do you good."],
  "g_bad_plan": ["That way's a lee shore in a gale. We'd be on the rocks by supper."],
  "g_plan_yes": ["Ja, that plan has a harbour at the end of it, and I'll follow it there."],
  "g_plan_no": ["Nei, not that way, I'd not take a boat into that and I'd not take a crew either."],
  "g_hype": ["Every line hauled and every hook back, that's a good morning's work, lads and lasses."],
  "g_toast": ["Skal, to all of us dry tonight, and to every boat that hasn't come round the point yet."],
  "g_cheers": ["Skal to the crew, every one of you, for hauling your weight today."],
  "g_quiet_line": ["On the islands the puffins come back to the cliffs in April, thousands of them, and for a week the whole town goes up to watch, even the men who say they don't care about birds."],
  "g_after_wipe": ["Up slowly, all of you. Fingers first, then toes, then we can talk."],
  "g_crew": ["I've had worse crews in thirty winters, and not many better. I'd put to sea with you in a February gale."],
  "g_exasperated": ["Oh, ja, here it comes again. Somebody pass me a knot to tie."],
  "g_love_sharp": ["{name} sees the swell before it lifts the boat. My grandfather had that, and he never once lost a line."],
  "g_love_kind": ["{name} feeds everybody before themselves. Annika was the same, and I never deserved it either."],
  "g_love_funny": ["{name} made me laugh before noon, and Kristian will swear that's never once happened."],
  "g_love_brave": ["{name} goes over the rail first when someone's in the water. You don't teach that."],
  "g_love_steady": ["{name} is ballast. Everything shifts round them and they don't."],
  "g_love_clever": ["{name} reads a fight like a chart of the banks, every hole and shoal. I just set the hooks."],
  "g_love_honest": ["{name} tells it true and lets it land where it lands. You find that about as often as a halibut in a bucket."],
  "g_love_quiet": ["An hour by the lake with {name} and not a word spoiled. I'd take them out on the boat."],
  "g_love_fierce": ["{name} goes at an enemy like a gannet into the sea. Straight down, no doubts."],
  "g_love_warm": ["Having {name} at the fire is like the kitchen at home on a wet night. Keep it going."],
  "g_admire": ["Look at {name} working out there, lads and lasses. Kristian would elbow me for watching, and then he'd watch too."],
  "g_loved": ["Stop it now, you'll have an old man weeping into his tea.",
              "Takk, takk, I've not earned half of that, and I'm keeping it anyway."],
  "g_hate_sharp": ["{name} talks like a filleting knife, and always to somebody who can't cut back."],
  "g_hate_kind": ["{name} would give away the last of the bait and then wonder why the boat came home empty."],
  "g_hate_funny": ["Somebody's still in the water and {name} is telling jokes. On a boat we'd put you ashore."],
  "g_hate_brave": ["{name} goes over the rail without a line on. I've buried men like that."],
  "g_hate_steady": ["The tide's gone out while {name} decides which boot goes on first."],
  "g_hate_clever": ["{name} has a chart for everything and has never once been seasick. I don't trust it."],
  "g_hate_honest": ["Whatever crosses {name}'s mind goes straight out over the deck for all to hear. A wise man keeps some of the catch in the hold."],
  "g_hate_quiet": ["{name} saw the weather coming and said nothing at all. That's how boats go down."],
  "g_hate_fierce": ["{name} goes at a fight like a dog off its chain, and the rest of us run after with the rope."],
  "g_hate_warm": ["{name} fusses like a harbourmaster's wife, every coat buttoned, every bowl filled. Let people be."],
  "g_respect": ["You and I don't sit easy together, {name}, everybody knows. You've never once left a line slack, though, and I'll say it to anyone."],
  "g_call_out": ["{name}, you went over the rail with no rope and no word. We nearly lost somebody fishing you out."],
  "g_stung": ["Hm, that one hooked me, {name}."],
  "g_concede": ["I was wrong and {name} was right. Write that down, it doesn't happen every winter."],
  "g_nod": ["Well hauled, {name}, well hauled."],
  "g_callback_save": ["{name} hauled me out of that one by the collar like a cod. I've not forgotten it."],
  "g_callback_clutch": ["{name} held the deck by themselves in there till we were standing. They drink free in Klaksvik, if they ever get there."],
  "g_callback_callout": ["{name} put me right once, in front of everybody, and I sulked a day, and they were dead right."],
  "g_former_rivals": ["{name} and I were like two boats fouling each other's lines. These days I'd have them in the wheelhouse."],
  "g_changed": ["I've started talking at the fire. Kristian would fall off his chair."],
  "g_unguarded": ["When Roi was six he stood on the pier in Klaksvik every evening waiting for my boat to come round the point, and he waved with both arms till I waved back.",
                  "Annika and I were married nineteen years, and we did it well until we didn't, and we both knew, and we parted at the kitchen table with a pot of coffee, still friends. I'm prouder of that than of the marriage, maybe."],
  "g_clipped": ["It's nothing worth the breath. Pass the rope, please."],
  "g_noticed_open": ["Jogvan has started saying Roi's name out loud, slowly, the way you'd lower something heavy into the water. Nobody's asked about it, and he keeps on."],
  "arg_ask": ["Which way, {player}? Both courses look fair to me, and I'll leave the choosing to younger eyes.",
              "Your call, {player}, the chart's in your hands."],
  "arg_backed_me": ["Takk, {player}, I'd have steered the same."],
  "arg_backed_them": ["Their course, then, {player}. I'll keep a hand near the wheel in case."],
  "arg_stayed_out": ["You steered well clear of that one, {player}. Wise, maybe, and I noticed it."],
  "arg_always_their_side": ["{name}'s course again, {player}? That's a lot of times in a row, and I can count."],
  "arg_wallflower": ["If nobody's at the wheel, I'll take it, and the crew can grumble to the gulls."],
  "arg_reject": ["Nei, {player}, not there. I'll go most places with you, but I'll not take a crew into that."],
  "arg_grumble": ["Their way, then. If I'm right you can buy me a fish."],
  "arg_settled": ["Ja, that's settled, so back to work, all of you."],
  "seen_listens": ["{player} hears the whole crew out before setting a course. The best skippers I knew were like that."],
  "seen_truth": ["{player} says bad news plainly, like a weather report, and I'd sail with that."],
  "seen_jokes": ["{player} gets a frightened crew laughing. That's worth half a boat's worth of gear."],
  "seen_stays_out": ["{player} lets every quarrel blow itself out. Sometimes the skipper has to take the wheel, though."],
  "seen_biased": ["{player} favours some of us over the rest, and a crew notices that sort of thing in a day."],
  "seen_harsh": ["{player} drives the crew hard. Some men thrive on it, and some go over the side."],
  "seed_right": ["You read that one well, {player}. I've chewed on it like dried mutton since lunch."],
  "seed_remember": ["A thing you said this morning has stuck in me like a hook in a thumb, {player}."],
  "seed_wrong": ["That was a poor call, {player}. Luck carried us, and the sea doesn't stay lucky."],
  "talk_aftermath_near_death": ["Look at this, {player}, I'm shaking like a boy on his first trip. Sit with me a while."],
  "talk_aftermath_wipe": ["We went down hard. Help me untangle it, like a fouled line, one loop at a time."],
  "talk_aftermath_blame_self": ["Put that one on my account, {player}. I misread the weather, and I've no excuse for it."],
  "talk_aftermath_first_clear": ["Up from the deep and everybody with us. In Klaksvik we'd ring the church bell for less."],
  "talk_development": ["Can you spare an old man some time, {player}? I've a thing tangled in my head and I'd like a second pair of hands on it."],
  "talk_relationship_hard_on": ["Go easier on {name}, {player}. You've been hauling on them like a snagged line, and they've done nothing to earn it."],
  "talk_relationship_likes_me": ["Most nights {name} pulls a crate up next to me, {player}, and I can't think why, I'm terrible company."],
  "talk_relationship_respect_hate": ["{name} drives me to distraction, {player}, and if they went into the lake I'd be in after them before they surfaced. Make sense of that for me."],
  "talk_relationship_acting_off": ["{name} has gone grey and still, {player}, like the water before a blow."],
  "talk_confrontation_favour": ["Whatever comes up on the line, {player}, you give the best of it to {name}, and the crew isn't blind."],
  "talk_confrontation_dislike": ["You can't abide {name}, {player}, and it's written all over you like salt on a coat."],
  "talk_confrontation_risks": ["You take the boat out in weather, {player}, and I've rowed out to look for men who did."],
  "talk_confrontation_wrong": ["{player}, you're reading {name} like a chart held upside down, and I'd be no friend if I let it go."],
  "talk_confrontation_trust": ["Would you trust me at the wheel, {player}? I'd like an honest answer while it's still calm."],
  "talk_confrontation_decided": ["That's {name} settled in your mind, {player}. The sea will tell us if you're right."],
  "talk_lands_aftermath": ["Takk, {player}, truly. Coffee in a cold wheelhouse at four in the morning isn't half as warm."],
  "talk_lands_development": ["An old man taking advice. Annika always said there'd be a first time."],
  "talk_lands_relationship": ["You've taken {name}'s measure, {player}, and I hadn't. They can share my pot of tea tonight."],
  "talk_lands_confrontation": ["Ja, I hear it, and tomorrow we both do it properly."],
  "talk_shrug_aftermath": ["Maybe so, maybe not, and the morning tide will tell me."],
  "talk_shrug_development": ["The sea decides most things, and I expect it'll decide this one."],
  "talk_shrug_relationship": ["Perhaps, though most of what {name} feels stays below decks."],
  "talk_shrug_confrontation": ["Time will tell, the way you learn what's on a line, by hauling."],
  "talk_stings_aftermath": ["That's a heavy net to haul in one night. I'll be at the lake, if anybody wants me."],
  "talk_stings_development": ["Hm, that was hard to hear, and in my experience the hard ones are right."],
  "talk_stings_relationship": ["That's not fair on {name}, nor on me, and I'd sooner it went over the side."],
  "talk_stings_confrontation": ["That one hooked deep, {player}. Give me till morning."],
  "talk_door_closed": ["Not tonight, if you'll forgive me. My head's still out on the lake."],
  "talk_re_aftermath_comfort": ["Takk, {player}, that was kindly done."],
  "talk_re_aftermath_honest": ["Ja, true, and a February gale would have said it harder."],
  "talk_re_aftermath_joke": ["Ha, that's dreadful, and I laughed, so you've earned your supper."],
  "talk_re_aftermath_listen": ["You let me ramble on, and your eyes stayed on me the whole time. Takk for it."],
  "talk_re_aftermath_tough": ["Ja, a bad day, and tomorrow we set the lines again."],
  "talk_re_clear_comfort": ["A fine day, and nobody lost. Those are the days I mark in the log."],
  "talk_re_clear_honest": ["Good work, though the sea was kind to us one time back there, and she isn't always."],
  "talk_re_clear_joke": ["For that I'll find us something stronger than tea, if Gael's hidden any."],
  "talk_re_clear_listen": ["Takk for letting me run on. A good haul loosens my jaw."],
  "talk_re_clear_tough": ["Enough cheering, lads and lasses. The lines want setting tomorrow."],
  "talk_re_confrontation_comfort": ["Decent of you, {player}. I'll remember it."],
  "talk_re_confrontation_honest": ["Plain words, those, and out on the water they're the only kind that float."],
  "talk_re_confrontation_joke": ["You'd joke on a sinking trawler, you would. Fine, we leave it."],
  "talk_re_confrontation_listen": ["You let me say all of it, and for me that ends it."],
  "talk_re_confrontation_tough": ["Ja, out in the open now, and over the side it goes."],
  "talk_re_development_comfort": ["Takk, I'll keep that with the hook."],
  "talk_re_development_honest": ["True, and somebody needed to tell me, so takk."],
  "talk_re_development_joke": ["Ha, Kristian says the same, and he's insufferable when he's right."],
  "talk_re_development_listen": ["You let me go on without once checking the time. Takk, I mean it."],
  "talk_re_development_tough": ["Less brooding, more hauling, ja. My father shouted that across the deck every winter."],
  "talk_re_relationship_comfort": ["Perhaps I've skippered {name} too hard. I'll ease off."],
  "talk_re_relationship_honest": ["Ja, that's {name} down to the keel, and I don't care for it."],
  "talk_re_relationship_joke": ["Ha, give {name} and me one February week on a longliner and we'd be too seasick to argue."],
  "talk_re_relationship_listen": ["Takk for hearing me out on {name}. It's off the deck now."],
  "talk_re_relationship_tough": ["Fine, {name} and I will have it out tonight like grown men. Takk for the shove."],
  "arc_cracks": ["Gael's dockhand found a crate on the shore with a coil of orange line in it, {player}, Faroese line, the kind I used. I sat with it in my lap an hour and didn't open the crate."],
  "arc_turn": ["Gael pulled a young man out of the lake the week I came, {player}, in a yellow oilskin, and buried him on the point under an oar. He never told me because I never asked him."],
  "arc_become": ["I sang the whole ballad over him, {player}, all hundred verses, and Gael stood with me for every one. Roi's in the ground by the water, and I've stopped walking the shore. I'll walk with all of you instead."],
  "arc_failed": ["I'll not talk about the boy, if you'll forgive me. Leave it lie."],
  "alt_turn": ["The fog came down over the lake this morning, {player}, and for a whole minute I thought I was home. I'd trade a boat for that minute."],
  "alt_become": ["I'll stay at the ferry a while, I think. Go on without me, and I'll be here when you're passing."],
  "g_roast_after": ["That was a shambles, lads and lasses, and I wouldn't trade one of you for a new boat."],
  "g_after_wipe_after": ["Up slowly, every one of you, and nobody left on the line. That's what matters."],
  "g_toast_after": ["Skal, to Roi, who baited hooks badly and sang worse. Name your own lost ones too, if you've got them."],
  "g_crew_after": ["This is my crew now, the lot of you, and I'd put to sea with you in any weather God sends."],
  "g_quiet_line_after": ["I wrote to Kristian, and to my sister, and I put both letters in a bottle and gave it to the lake, because that's the only post that goes home from here. The lake seems to like letters."],
  "g_loved_after": ["Takk, all of you, I mean it. Sit down, I've dried fish, and it's terrible, and you'll eat it."],
  "g_roast_alt_after": ["Bad work, all of it. In Klaksvik they'd have thrown the lot of us overboard."],
  "g_after_wipe_alt_after": ["Up, and back to it, and no talk."],
  "g_toast_alt_after": ["Skal to the islands, and the fog, and the dance I'm not at."],
  "g_crew_alt_after": ["You'll do, I suppose, for a crew. I've had worse in February."],
  "g_quiet_line_alt_after": ["It's Olavsoka about now at home, if I've counted right, and Kristian's dancing without me."],
  "g_loved_alt_after": ["Ja, ja, takk. Where's my good knife got to?"],
  "lately_lean": ["Says Roi's name out loud now, slowly, and looks at the lake when he does."],
  "lately_lean_alt": ["Stands at the water every morning in the fog and doesn't answer when you call."],
  "lately_set": ["Has stopped walking the shore at dawn and sleeps the whole night through."],
  "lately_set_alt": ["Talks about the islands at every meal, the puffins and the fog and the dance."],
  "lately_done": ["Teaches the crew sea knots at the fire, and hums a verse of the old ballad under his breath."],
  "lately_done_alt": ["Stays at the ferry for days at a time and sends word he's mending nets."],
  "lately_failed": ["Won't speak of home at all now, and ties the same knot over and over."],
  "t_raise": ["One for the fire, then, and the shy ones answer too: {topic}",
              "Here's something to chew on round the fire, and the old fisherman answers after you: {topic}"],
  "t_react_warm": ["Well said, {name}, honest as a straight line."],
  "t_react_laugh": ["Ha, {name}, Kristian would steal that for his class!"],
  "t_react_tease": ["Come off it, {name}, that's the answer you'd give a tourist. Now the real one."],
  "t_react_same": ["Ja, {name}, you've said my answer for me, near enough word for word."],
  "t_ask_player": ["Your turn, {player}, and take your time, there's no tide on this."],
  "t_guess_player": ["I'd wager my good hook {player} answers it straight and then looks at their boots."],
  "topic_miss_most": ["Coming round the point into Klaksvik at dusk with the hold full, and the lights on in the houses, and Kristian's car parked on the quay."],
  "topic_first_night": ["I sat on Gael's dock in wet clothes all night with my back to a piling, watching the lake for a yellow coat. Gael brought me a blanket at three and left without speaking."],
  "topic_worst_shift": ["A February storm off Fugloy, the line snagged on the bottom and the winch smoking, eleven hours hauling by hand. We lost the line and kept the boat, and that was a good trade."],
  "topic_last_meal": ["Rye bread with Annika's rhubarb jam and black coffee from a flask, standing at the wheel at five in the morning."],
  "topic_useless_skill": ["I can bait two thousand hooks in a morning without looking at my hands. In this whole world, not one soul knows what a longline is."],
  "topic_here_better": ["The lake doesn't have a February. I'll say that for it."],
  "topic_kid_trouble": ["At twelve I climbed down the bird cliffs on a rope for puffin eggs with my cousin, and my grandfather pulled us both back up by the collar and didn't speak to either of us for a month."],
  "topic_settle_down": ["A small house above a harbour, a boat of my own tied at the bottom of the hill, Kristian marking homework at the kitchen table, and the girls coming at Christmas."]
 },
 "history": [
  {"id": "the_deep_water", "stage": 0,
   "open": "A longline's a kilometre of rope with two thousand hooks on it, {player}, laid on the bottom and left a few hours. Then you haul it up by hand when the winch gives out, and it always gives out.",
   "options": [
    {"text": "What comes up?", "reply": "Halibut, if you're lucky, and some of them bigger than you. Ling, cod, the odd shark, and once a boot with a foot still in it, which we don't talk about.", "trust": 2, "impression": "listens"},
    {"text": "Sounds miserable.", "reply": "It's miserable from October to March, ja. The rest of the year it's only cold.", "trust": 2, "impression": "jokes"},
    {"text": "You miss it.", "reply": "Every morning at four, when my body wakes up to go and there's nowhere to go.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "kristian", "stage": 1,
   "open": "Kristian teaches history at the school in Torshavn, {player}. Six years we've been together, and he still makes me go to the dance at Olavsoka every summer.",
   "options": [
    {"text": "What's he like?", "reply": "Tidy, clever, and far too patient with me. He labels his jam jars with the date. I've never once labelled anything.", "trust": 2, "impression": "listens"},
    {"text": "You don't like dancing?", "reply": "I like it fine once I've started. It's the starting I can't stand, and he knows it, and he drags me anyway.", "trust": 2, "impression": "jokes"},
    {"text": "He must be worried sick.", "reply": "He'll be marking homework and pretending he isn't. He's better at pretending than I am, which isn't saying much.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "roi", "stage": 2,
   "open": "Roi is my sister Marjun's boy, {player}. Twenty, loud, all legs, and the best line baiter I ever had on the deck, though I'd never tell him so.",
   "options": [
    {"text": "He was with you that morning.", "reply": "Right beside me at the rail, singing something awful off the radio. I asked Marjun to let him come out with me this season. She said yes because I asked.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about him.", "reply": "He wanted to be a footballer and he was terrible, so he came fishing instead and turned out to be good at it, and he hated that.", "trust": 2, "impression": "listens"},
    {"text": "You needn't say more.", "reply": "Nei, I'll say it, for once. Saying it eases something, like a line off a cleat that's been tight too long.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "I'll tell you a thing I've not told Gael, {player}. When I walk the shore at dawn, I'm looking for a yellow oilskin. Roi was on my deck, and I brought him there.",
             "options": [
              {"text": "Then I'll walk it with you.", "reply": "Takk, my friend. Two on the shore see twice as far, and I'd be glad of the company.", "trust": 3},
              {"text": "Whatever we find, you won't find it alone.", "reply": "Ja, takk for that. Now the lake needs looking at for a minute, if you'll excuse an old fisherman.", "trust": 3}
             ]},
  "sworn": {"open": "Well then, we're sworn, you and me. In the dance at home nobody lets go of the arm beside them till the last verse, {player}, and I'm holding yours.",
            "options": [
             {"text": "I'm not letting go either.", "reply": "Then we'll dance it through. It's a long ballad, mind, about a hundred verses.", "trust": 3},
             {"text": "Even to the last verse?", "reply": "Especially the last verse. That's the one where people start to drift.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel's been dragging behind us like a lost net, {player}, catching everything. Shall we cut it loose?",
                 "options": [
                  {"text": "Cut it loose.", "reply": "Ja, gone, over the side, and we'll speak no more of it.", "trust": 3},
                  {"text": "Only if you cook.", "reply": "Find me a halibut and some potatoes and I'll feed the whole crew. You'll regret asking, it's a lot of halibut.", "trust": 3}
                 ]}
 }
}
