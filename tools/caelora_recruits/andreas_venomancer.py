# -*- coding: utf-8 -*-
"""Andreas Christodoulou (andreas_venomancer): Waves 2 and 3, his group lines and voice sheet. The Caelora route, 18 Dec 2026."""
RID = "andreas_venomancer"

VOICE = """# Andreas Christodoulou: voice sheet

From his record (tools/writing/caelora_recruits.py) and his Wave 2 and Wave 3 lines. Ribhold, in the Midships beside
Herbalist Linnet Grey, compounding medicine for the yard crews out of a borrowed cupboard. Profile:
docs/recruits/andreas_christodoulou.md.

- **Rhythm:** warm, quick and fussy, a pharmacist behind a counter: the instruction first, very precisely, then a joke,
  then the instruction again in case you weren't listening. Flirts a little with anyone, men or women, out of habit and
  good humour. Not Pedro (a Recife remedy stall, unhurried patter) or Nadim (a Beirut burns nurse, bossy and fast):
  Andreas is a Cypriot pharmacist, and every sentence has a dose in it somewhere.
- **Words, across his whole life:**
  - The pharmacy: eighteen years at his family's pharmacy on Anexartisias Street in Limassol, the counter, compounding,
    the night-duty rota, "take with food", "three times a day", "dose by weight", the grandmothers in the queue who
    want to tell him about their knees. About a third.
  - His son Stavros, ten, who lives with his mother Eleni (his ex-wife, still his friend), and his ex, Nikos, a chef, who
    he mentions the way anyone mentions an ex.
  - Cyprus: Limassol's seafront, the Kourion ruins over the sea, his grandmother's village in the Troodos, halloumi on
    the grill, Sunday souvla, koupepia, a little zivania, frappe at the beach, the carnival.
  - Greek and Cypriot, lightly: "kopelli" (lad), "siga siga" (slowly, slowly), "ade" (come on), "efharisto" (thanks),
    "yia mas" (cheers), "Christe mou" when it goes wrong. ASCII only. Never phonetic dialect.
- **Humour:** warm, gossipy, about hypochondriacs, grandmothers and his own vanity.
- **To a group:** "my patients", never "guys".
- **Never:** guesses a dose; lets anyone leave without what they need; mocks somebody's remedy without offering a better one.
- **Instead of talking:** writes a little label in careful capitals and sticks it on something.
- **Arc: rise** (the Keel Guild's dispensary, his own counter again). **Alt: burnout** (compounding all night for crews
  the Admiralty won't pay to treat, until his own hands shake).
- **With the five:** an ordinary recruit, nothing special.
"""

WAVE2 = {
 "bond": {
  "home": "Ribhold",
  "dials": {"warmth": 1.5, "nerve": 1.0, "pride": 1.2, "restless": 0.8},
  "likes": ["town", "quest"],
  "dislikes": ["quest_abandoned", "wipe"],
  "stages": {
   "stranger": "Yia sou, and sit down, you look terrible. Andreas, a pharmacist, and I'll have something for that cough before you've finished it.",
   "acquaintance": "Limassol, in Cyprus, by the sea. Eighteen years behind my family's counter on Anexartisias Street, with the grandmothers queueing to tell me about their knees.",
   "companion": "That morning I was behind the counter weighing out a child's antibiotic, very carefully, to the milligram. The light came, and I came through in Ribhold's Midships with the scales in one hand and a little brown bottle in the other.",
   "friend": "My son Stavros is ten, and he lives with his mother in Limassol, which is on another world now. I compound medicine out of a cupboard for crews the Admiralty won't pay to treat, because if I stop working, I start counting the days since I saw him.",
   "sworn": "In my pharmacy nobody ever left without what they needed, even when they couldn't pay. You're on my list now, kopelli, at the top, and the list doesn't run out."
  },
  "moments": [
   {
    "id": "the_bottle",
    "stage": "friend",
    "when": "talk",
    "prompt": "He's turning a little brown glass medicine bottle in his fingers, the label in Greek, handwritten in careful capitals.",
    "options": [
     {"text": "What's in it?", "trust": 12,
      "reply": "It's empty now, kopelli. It was Stavros's antibiotic, a children's dose I was making up the morning the light came. I came through holding it, and I gave it to a riveter's boy here with a fever, and he lived. The bottle I kept."},
     {"text": "It's an empty bottle.", "trust": 0,
      "reply": "Empty bottles are how you know the medicine worked, kopelli."}
    ]
   },
   {
    "id": "first_wipe",
    "stage": "any",
    "when": "wipe",
    "prompt": "After the wipe he's already got his satchel open and is going from one of you to the next, uncorking little bottles and sniffing them first.",
    "line": "Nobody moves till I've had a look. Siga siga, my patients, one at a time.",
    "options": [
     {"text": "I'm fine, Andreas.", "trust": 8, "mood": 4,
      "reply": "Everybody says that at the counter, and half of them are lying. Drink this anyway, it tastes of aniseed and it'll stop the shaking."},
     {"text": "Save it for later.", "trust": 2, "mood": 2,
      "reply": "Later is how a small thing becomes a big thing. Open your mouth, please."}
    ]
   }
  ],
  "lines": {
   "bored_warning": "Same road, same scrapes, same bandages. Even a pharmacist wants a new symptom.",
   "leaving_good": "Good work, my patients, and nobody needs stitches. I'm going back to Ribhold to restock my cupboard.",
   "leaving_bored": "Walking round in circles is a prescription for blisters. Come and find me at the Midships when there's somewhere to go.",
   "after_wipe": "Nobody stands up till I've checked them. Then we talk about what went wrong.",
   "wipe_warning": "Twice down now. At the pharmacy, after the second reaction, you stop the medicine and ask why.",
   "wipe_leave": "No, I'm going back to Ribhold. Three bad reactions to the same treatment means it's the wrong treatment.",
   "zone_warning": "This place is beyond my cupboard's supplies. We turn back and stock up first.",
   "zone_leave": "I'm going back to the Midships, where I know where everything's kept. Come with me.",
   "gear_refuse": "Efharisto, but no. These robes have pockets in exactly the right places, and I'm attached to my pockets.",
   "gear_taken": "Take it, kopelli. I've done the night rota in a cardigan with holes in it.",
   "gear_short": "This is a dressing gown, not robes. Find me something a poison won't soak through.",
   "gear_upgrade": "Now that's beautiful work, and it has pockets. Whoever made this understands people.",
   "back": "Yia sou, you're back, and you look tired. Sit down, I'll make you something for it.",
   "send_word": "Andreas has sent word from Ribhold. The crews' burns are dressed and his cupboard's restocked, and he's ready to go.",
   "walkout_talk": "I walked away before the course was finished, and a pharmacist never does that. Sit, and I'll explain.",
   "neglect": "I waited so long I've treated every burn in Ribhold twice. Linnet says the herbs are running out because of me.",
   "asked_to_stay": "One more day, then. After that the crews need their dressings changed.",
   "on_break": "Andreas is in Ribhold's Midships with Herbalist Linnet Grey, compounding medicine for the yard crews. He'll be ready again in a few days.",
   "mail_yes": "Your letter came on the timber cart, and I read it over a frappe. I'll be in {town} in a few days, with my satchel.",
   "mail_later": "Not this week, the Foundry's sending me burns faster than I can dress them. Ask me again soon.",
   "mail_see_me": "That's a conversation for across a counter, kopelli, not for paper. Come to Ribhold and say it there.",
   "quest_abandoned": "We stop halfway through the course? Half a course of medicine is worse than none at all."
  }
 },
 "banter": {
  "town_arrive": [
   {"text": "First, somewhere that sells soap, then somewhere that sells coffee, then I'll diagnose the town.", "kind": "open"},
   {"text": "The diagnosis is always the same, kopelli: not enough sleep and too much bread.", "kind": "reply"}
  ],
  "dungeon_clear": [{"text": "Course complete, my patients, and nobody needs a second prescription. Yia mas!", "kind": "open"}],
  "boss_down": [{"text": "And that's the correct dose, administered once.", "kind": "reply"}],
  "close_call": [{"text": "Christe mou, everybody back, back from it!", "kind": "open"}],
  "zone_arrive": [{"text": "Smell that air, my patients, there's something in it I'd want to test before I breathed much more.", "kind": "open"}]
 }
}

WAVE3 = {
 "traits": {
  "talk": "talker", "humour": "joker", "manner": "gentle", "pace": "careful",
  "is": ["healer", "host", "scholar", "sentimental"],
  "likes": ["honest", "funny", "careful", "patient"],
  "dislikes": ["reckless", "cynic"],
  "tags": ["medic", "venom", "parent", "greek"],
  "warm_to": ["nadim_pyromancer", "elie_bloodmage", "yiannis_paladin", "stelios_necromancer"],
  "wary_of": ["raul_barbarian"],
  "spar": ["pedro_witchdoctor", "omar_venomancer"]
 },
 "lines": {
  "meet": "Andreas Christodoulou, a pharmacist from Limassol. Eighteen years behind a counter, and I can tell what's wrong with you by how you're standing.",
  "meet_neighbour": "Last week you went by my cupboard in the Midships coughing. Come back, I've got something for it.",
  "ask_home": "And where's home for you, kopelli? Somewhere sunny, I hope, you look like you need it.",
  "ask_work": "Let me guess your old job from your hands, and then you tell me if I'm right.",
  "answer_home": "Limassol, on the south coast of Cyprus, with the sea on one side, the old castle in the middle, and the Troodos behind it all.",
  "answer_work": "Pharmacist, eighteen years, the family pharmacy. Prescriptions, compounding, the night rota, and a great deal of listening to people's grandmothers.",
  "chat_food": "Halloumi straight off the grill, still squeaking, with watermelon on a hot afternoon, and a Sunday souvla that takes four hours and my whole family to cook.",
  "chat_sleep": "Badly, kopelli, I worry, it's a professional condition. On the night rota you sleep with one ear open for the bell.",
  "chat_missing": "The Limassol carnival, the whole town in costume, the parade along the seafront, and Stavros on my shoulders dressed as a pirate, eating my hair.",
  "chat_here": "Behind the counter weighing a child's antibiotic to the milligram, and then white, and then Ribhold's Midships, with the scales in one hand and a little brown bottle in the other.",
  "tease_quiet": "So few words from you, {name}! At the pharmacy you'd be my favourite customer.",
  "tease_talker": "{name}, not even a grandmother explaining her knees goes on like that, and I've met hundreds.",
  "tease_careful": "Every label read twice, {name}. I'd let you work my counter.",
  "tease_bold": "Straight in with no gloves on, {name}. I'll have the antidote ready, as usual.",
  "tease_any": "{name}, the till for you, kopelli, never the dispensary.",
  "tease_back": "Ha, a precise dose, {name}, well measured. I'll be smiling about that all night.",
  "take_it_kindly": "Eleni says that to me every time we talk, {name}, so I'm used to hearing it from people who love me.",
  "bristle": "Not my son, {name}. Not thinking about him costs me more than you'd guess.",
  "needle_quiet": "Tell me how you feel, please, out loud. A quiet patient is hiding a symptom.",
  "needle_talker": "Siga siga with the talking, please. Some of us are trying to hear what's wrong.",
  "needle_careful": "It's measured, it's labelled, it's checked. Take it now, or it won't help.",
  "needle_bold": "Gloves on first, please. The ones who skipped them are why we have antidotes.",
  "needle_any": "Christe mou, stop, please. It's getting into me like a rash.",
  "bite_back": "From the back, I'm the one keeping you all alive, and nobody ever tips the pharmacist.",
  "hurt": "That one stung like iodine. I'm going to restock my cupboard for a while.",
  "laugh_off": "The grandmothers in my queue have been insulting me every morning for eighteen years, and I still give them free plasters.",
  "apologise": "I was sharp with you, like a bad tablet, forgive me. Fear for people makes me prickly.",
  "double_down": "Every word, kopelli. That was a toxic dose, and a pharmacist has to say so.",
  "confide": "{name}, my son is ten, and he's on another world now with his mother. I compound medicine all night so I don't count the days, and it doesn't work.",
  "listen": "Sit, {name}, here by the cupboard. Tell me everything, slowly, the way you'd tell a pharmacist.",
  "look_out": "Christe mou, {name}, get back!",
  "accept": "Efharisto, {name}, from my heart.",
  "deflect": "A graze, {name}, a scratch, nothing. Go and help whoever's really bleeding.",
  "check_in": "Since that fight you've had the look of somebody who's not sleeping, {name}. Let me prescribe something, even if it's just talking.",
  "blame": "One of us walked into that with no gloves on, and the whole party paid for it.",
  "thank": "I never even saw it, and you had me clear before it landed. You'll never pay for anything at my counter, kopelli.",
  "brush_off": "Any of us would pull another clear. There's no bill for that.",
  "worry": "Breathe, {name}, slowly, with me. I've got you, I've got everything we need, and you're not going anywhere.",
  "handed_down": "You found this first, so back in your bag it goes, with a label on.",
  "hand_fine": "Keep it, kopelli. There's always something better on the next shelf.",
  "hand_sulk": "Fine, the pharmacist goes without again, and that's the trade.",
  "turn_friendly": "The cupboard's nicer with you in it, {name}. Come and help sometime, I'll teach you to read a label.",
  "turn_friends": "In Cyprus, {name}, anyone who's sat at your Sunday table a hundred times is family, and we've eaten more than that together.",
  "turn_grating": "Between us it's two tablets in one glass, all fizz, and still I'd mix your antidote first.",
  "turn_rivals": "Whatever's between us, if you're poisoned I'll still be the one with the bottle. Don't expect sympathy with it.",
  "make_up": "It's bad for both our blood pressure, kopelli. Here's my hand, and the prescription's done.",
  "defend": "Leave {name} in peace, please. They took the worst of it today and never once asked for anything.",
  "friend_left": "There's a gap on my list where {name} belongs, and my pen keeps writing their name and crossing it out.",
  "friend_back": "Yia sou, {name}, you're back! Sit down so I can check your colour.",
  "common_medic": "You check a pulse like it's second nature. Where did you train, and was it awful?",
  "common_venom": "You handle poisons like somebody who respects them. What did you work with, before?",
  "common_parent": "You've got that face of somebody whose child is somewhere else. Tell me about them, if you can.",
  "common_greek": "You said that like somebody who grew up near the Aegean, kopelli. Am I right?"
 }
}

GROUP = {
 "voice": "andreas_venomancer.voice.md",
 "arc": {"shape": "rise", "alt": "burnout"},
 "lines": {
  "g_roast": ["My patients, that was the worst dosing error since my cousin gave the dog his own blood pressure pills. The dog was very calm for a week.",
              "That was a pharmacy on the first day of the sales, everybody grabbing and nobody reading the label."],
  "g_fire_back": ["Keep going, kopelli. The grandmothers in my queue have been roasting me since I was twenty-one.",
                  "Is that your best? Eleni said worse about my cooking every Sunday for nine years."],
  "g_pile_on": ["Continue, please, I'm taking notes.",
                "And that's the gentle formulation, believe me."],
  "g_peacemake": ["Siga siga, both of you. Two people arguing over one patient, and the patient dies."],
  "g_take_side": ["Follow {name}'s prescription, my patients. That's the correct dose, and I'd countersign it."],
  "g_left_out": ["Carry on, I'll go and label some bottles."],
  "g_include": ["{name}, there's a stool by my cupboard, come and sit with the pharmacist."],
  "g_bad_plan": ["That way, everybody gets a lethal dose. We find a gentler route."],
  "g_plan_yes": ["Beautiful, that plan has an antidote in it. Ade, my patients, we go."],
  "g_plan_no": ["Not that way, please. That's like taking the whole bottle at once."],
  "g_hype": ["Yia mas, my patients! Course complete, and everybody recovered!"],
  "g_toast": ["Yia mas, to everybody at this fire, and to everybody still waiting for their medicine."],
  "g_cheers": ["Yia mas, to everybody who patched somebody up today, which by my records is all of you."],
  "g_quiet_line": ["On Sundays in my grandmother's village in the Troodos, the whole family cooks souvla in the yard, four hours of it, everybody arguing about the fire, and my grandmother sits in the shade correcting all of us and eating the first piece."],
  "g_after_wipe": ["Pulses before plans, my patients, every one of you, and then the post-mortem."],
  "g_crew": ["These are my patients now, everybody, and I don't let my patients go without."],
  "g_exasperated": ["Christe mou, the same quarrel twice. Pass me a bottle to label, so my hands stay busy."],
  "g_admire": ["Christe mou, look at {name} out there, my patients. I'm a pharmacist, and even I'd prescribe a second look at that."],
  "g_love_sharp": ["{name} spots the symptom before the patient feels it. I'd hire them for my counter tomorrow."],
  "g_love_kind": ["Everyone gets fed when {name} is around. My grandmother would adopt them by the second souvla."],
  "g_love_funny": ["Even after the worst day, I'm laughing into my mortar because of {name}, and I'm usually the funny one."],
  "g_love_brave": ["The poison never stops {name} going in first. I want that one in front of my satchel."],
  "g_love_steady": ["{name}'s hands could measure a dose in an earthquake. I'd let them work my scales."],
  "g_love_clever": ["{name} has the whole treatment worked out before I've opened my bag. My head's full of dosages, so efharisto."],
  "g_love_honest": ["Eleni never let me get away with anything, and neither does {name}. I'd forgotten how much I liked it."],
  "g_love_quiet": ["{name} spends words like expensive medicine, and I could sit a whole night rota beside that kind of calm."],
  "g_love_fierce": ["{name} hits with the full dose, all at once, and nothing gets up after."],
  "g_love_warm": ["Next to {name}, Ribhold feels like the seafront on a summer evening. Keep it coming."],
  "g_loved": ["Stop, please, before I need a tissue.",
              "Efharisto, that goes in my pocket with the little brown bottle."],
  "g_hate_sharp": ["Every word from {name} stings like iodine on a cut. In Limassol we'd call it bad manners."],
  "g_hate_kind": ["{name} is so polite they'd thank a scorpion for the sting."],
  "g_hate_funny": ["Somebody's poisoned and {name} is joking. At my counter we laugh once the patient's home."],
  "g_hate_brave": ["{name} grabs at everything with no gloves on. I've treated people like that for weeks."],
  "g_hate_steady": ["The venom's spreading and {name} is ambling, as if poison stopped for a chat."],
  "g_hate_clever": ["{name} explains every symptom after the patient's collapsed, and venom doesn't attend lectures."],
  "g_hate_honest": ["Whatever {name} thinks comes out undiluted. Some words want a little water first."],
  "g_hate_quiet": ["{name} sees somebody going pale and says nothing. In a pharmacy, that kind of quiet kills."],
  "g_hate_fierce": ["In a fight {name} is a double dose, too much of everything, and I mop up the side effects."],
  "g_hate_warm": ["{name} is a grandmother in my queue, clucking at everybody. Let people swallow their own tablets."],
  "g_respect": ["You and I fizz at each other, {name}. Still, you've never once let anyone go without help, and I'll say so."],
  "g_call_out": ["{name}, you went in with nobody covering you. Somebody nearly needed my whole bag today."],
  "g_stung": ["Christe mou, {name}, that one stung."],
  "g_concede": ["The pharmacist misjudged the dose and {name} judged it well. Write it on the prescription pad."],
  "g_nod": ["Beautiful, {name}, precisely measured."],
  "g_callback_save": ["When it came at me in there, {name} pulled me clear before the poison landed. A pharmacist remembers who saved him."],
  "g_callback_clutch": ["We were all down and {name} wouldn't fall. In Limassol they'd never pay for a prescription again."],
  "g_callback_callout": ["Once {name} checked the pharmacist's dose and found it wrong. It was, and that hurt my professional pride."],
  "g_former_rivals": ["{name} and I used to fizz like two tablets in a glass. Now they're first on my list."],
  "g_changed": ["This party has me saying Stavros's name without stopping work. In the spring I couldn't."],
  "g_unguarded": ["When Stavros was four he got into my sample cupboard and lined up every box of plasters on the floor by colour. Eleni and I left them there for a week because it was the tidiest he'd ever been.",
                  "My grandmother still thinks I'm a doctor, no matter how many times I explain. At her funeral, I always say, somebody will call me Doctor Andreas, and I'll let them."],
  "g_clipped": ["Christe mou, nothing, nothing. Pass me the mortar."],
  "g_noticed_open": ["Andreas tells funny stories about his son at the fire now, and everybody lets him."],
  "arg_ask": ["Two treatments, {player}, and I can't choose. You're the doctor today, so prescribe.",
              "Prescribe something, {player}, before the patient decides for us."],
  "arg_backed_me": ["Efharisto, {player}, that's the dose I'd have chosen."],
  "arg_backed_them": ["Their treatment it is, {player}, and I'll stand by with the antidote."],
  "arg_stayed_out": ["You kept your hands off that prescription, {player}, and I noticed."],
  "arg_always_their_side": ["It's {name} yet again, {player}, and it's going in my ledger."],
  "arg_wallflower": ["If nobody prescribes, the pharmacist prescribes, and nobody argues at the counter."],
  "arg_reject": ["No, {player}, not that one. Plenty I'd dispense for you, but not that."],
  "arg_grumble": ["Their treatment, then, and we watch the patient. If the pharmacist was right, he'll say so once, kindly."],
  "arg_settled": ["Good, it's decided. Take as directed, and no more arguing."],
  "seen_listens": ["Before choosing, {player} hears every patient out. That's what good doctors do."],
  "seen_truth": ["Whatever the diagnosis, {player} gives it plainly. I'd hand them my own prescription pad."],
  "seen_jokes": ["{player} gets frightened people laughing. My father could do that at the counter."],
  "seen_stays_out": ["When we quarrel, {player} stays behind the counter. Sometimes the doctor has to step in, though."],
  "seen_biased": ["Some patients always get seen first by {player}, and the rest of the queue counts."],
  "seen_harsh": ["{player} prescribes bitter pills to everyone. Some need it, and some just stop taking it."],
  "seed_right": ["You chose the right dose, {player}, and I've weighed it on my scales all afternoon."],
  "seed_remember": ["Something you said at breakfast is still working on me, {player}, like a slow-release tablet."],
  "seed_wrong": ["You chose the wrong treatment, {player}. The patient recovered by luck, and luck isn't a treatment."],
  "talk_aftermath_near_death": ["My pulse is racing, {player}, and I'm the one who'd know. Sit with me."],
  "talk_aftermath_wipe": ["We lost that one. Sit by the cupboard, and we'll chart it like a bad reaction, symptom by symptom."],
  "talk_aftermath_blame_self": ["That reaction's on me, {player}. I misjudged the dose."],
  "talk_aftermath_first_clear": ["Done, and everybody recovered! In Limassol that's souvla for the whole family."],
  "talk_development": ["{player}, could I borrow you? Something's on my mind that won't dissolve."],
  "talk_relationship_hard_on": ["Softly with {name}, {player}. The chart doesn't show half of it."],
  "talk_relationship_likes_me": ["Every evening {name} is on the stool by my cupboard, {player}. I suspect the aniseed sweets."],
  "talk_relationship_respect_hate": ["{name} gives me a rash, {player}, yet I'd mix their antidote first. Explain that to me."],
  "talk_relationship_acting_off": ["Look at {name}'s colour, {player}. Pale and quiet, like a patient who's stopped taking their medicine."],
  "talk_confrontation_favour": ["Whatever's best on the shelf goes to {name}, {player}, and the rest of the queue notices."],
  "talk_confrontation_dislike": ["You've lost all patience with {name}, {player}, and it shows like a rash."],
  "talk_confrontation_risks": ["You rush in, {player}, and people who rushed are case studies now."],
  "talk_confrontation_trust": ["Would you take a dose from my hand, {player}, without reading the label? Tell me honestly."],
  "talk_confrontation_wrong": ["You've misdiagnosed {name}, {player}, and a pharmacist should say so."],
  "talk_confrontation_decided": ["So {name} has a diagnosis in your head, {player}. Let's pray it's the right one."],
  "talk_lands_aftermath": ["Efharisto, {player}, that's better medicine than anything in my bag."],
  "talk_lands_development": ["The pharmacist is taking advice, and my grandmother would call the priest."],
  "talk_lands_relationship": ["On {name}, your diagnosis beat mine, {player}, so the stool by the cupboard is theirs tonight."],
  "talk_lands_confrontation": ["Good, I hear you, and tomorrow we both measure more carefully."],
  "talk_shrug_aftermath": ["Perhaps, and I'll know once it's had time to work."],
  "talk_shrug_development": ["Perhaps, perhaps not, kopelli. Bodies keep their own counsel."],
  "talk_shrug_relationship": ["Could be, though {name} keeps their symptoms private."],
  "talk_shrug_confrontation": ["We'll see how the patient responds, then."],
  "talk_stings_aftermath": ["That's a bitter pill for one night. The cupboard will have me a while."],
  "talk_stings_development": ["That stung like iodine, so it's probably right."],
  "talk_stings_relationship": ["Christe mou, {name} didn't deserve that, and neither did I. Leave it, please."],
  "talk_stings_confrontation": ["That one burned like iodine, {player}. I'll be in the cupboard till it stops."],
  "talk_door_closed": ["Not tonight, kopelli. My head's behind a counter in Limassol, and it'll come back by morning."],
  "talk_re_aftermath_comfort": ["Efharisto, {player}, that was kind, and I needed it."],
  "talk_re_aftermath_honest": ["Correct, kopelli, and it goes down easier at the fire than at a coroner's inquest."],
  "talk_re_aftermath_joke": ["Ha, dreadful, and I'm laughing, so the mortar's yours."],
  "talk_re_aftermath_listen": ["You let me talk like a grandmother in my queue, so efharisto."],
  "talk_re_aftermath_tough": ["Yes, it was a bad day, the course is finished, and tomorrow there's another."],
  "talk_re_clear_comfort": ["A good day's treatment, wasn't it? Every patient recovered."],
  "talk_re_clear_honest": ["Clean work, but one patient pulled through on luck back there. Tomorrow I measure twice."],
  "talk_re_clear_joke": ["For that the zivania's on me, once Ribhold learns to distil it."],
  "talk_re_clear_listen": ["Efharisto for letting me chatter. After a good shift I'm worse than usual."],
  "talk_re_clear_tough": ["Enough applause, my patients, tomorrow there's another queue."],
  "talk_re_confrontation_comfort": ["That's decent of you, {player}, and the pharmacist is touched."],
  "talk_re_confrontation_honest": ["Honest words, kalo. A pharmacist trusts nothing else."],
  "talk_re_confrontation_joke": ["You'd have the operating theatre laughing. Fine, we leave it."],
  "talk_re_confrontation_listen": ["You took in all of it, and that's enough for me."],
  "talk_re_confrontation_tough": ["Agreed, it's dispensed, and I'm closing the cupboard."],
  "talk_re_development_comfort": ["Kind of you. That goes in the pocket with the brown bottle."],
  "talk_re_development_honest": ["True, and it wanted saying, so efharisto."],
  "talk_re_development_joke": ["Ha, Stavros says that, and he's only right about dinosaurs."],
  "talk_re_development_listen": ["You let me go on, and your eyes stayed on me, not the door. That means something."],
  "talk_re_development_tough": ["Less moaning, more compounding, yes. My father shouted that from the back room every morning."],
  "talk_re_relationship_comfort": ["Maybe I gave {name} too strong a dose. I'll be gentler."],
  "talk_re_relationship_honest": ["That's {name}, to the milligram, and it's bitter to hear."],
  "talk_re_relationship_joke": ["Ha, give me one night rota with {name}, and by three in the morning the bickering would be over."],
  "talk_re_relationship_listen": ["Efharisto for listening to a fussy pharmacist go on about {name}. The fizz has gone out of it."],
  "talk_re_relationship_tough": ["Fine, aniseed sweets for {name} tonight, and it's settled. Efharisto for the push."],
  "arc_cracks": ["At dawn I made up a child's dose, {player}, for a ten year old, by weight, and nobody had asked for it. Then I poured it away before anybody saw."],
  "arc_turn": ["I compound medicine in a borrowed cupboard for crews the Admiralty won't treat, {player}. Maybe it's time I asked for a proper counter."],
  "arc_become": ["The Keel Guild gave me a dispensary, {player}, in the stern, with a counter and shelves and a green cross Ione stitched for the door. Nobody in Ribhold leaves without their medicine now, and I sleep at night."],
  "arc_failed": ["The cupboard will have me for a long while. Let me be."],
  "alt_turn": ["Just one more batch tonight, {player}, then bed, on my grandmother's life."],
  "alt_become": ["There's always another burn, another fever, another crew. Leave me the mortar, and go to bed."],
  "g_roast_after": ["That was a mess, my patients, and I adore every one of you, and tomorrow we read the label first."],
  "g_after_wipe_after": ["All present, and every pulse is strong. At the pharmacy we'd shut early to celebrate."],
  "g_toast_after": ["Yia mas, to everybody here, and to Stavros, wherever he's eating his dinner. And to whoever you're missing."],
  "g_crew_after": ["These are my patients now, and one summer you're all coming to Limassol for halloumi and the carnival."],
  "g_quiet_line_after": ["The Guild's dispensary has a little brass bell on the counter now, the way my father's did. Every time it rings, I'm home for a second."],
  "g_loved_after": ["Efharisto, my patients, every one. Sit, there's halloumi, or the closest thing Ribhold has, and it squeaks."],
  "g_roast_alt_after": ["That was bad, all of it. Papa would have pulled the shutters down and sent us home."],
  "g_after_wipe_alt_after": ["On your feet, my patients, back to work, and no post-mortem."],
  "g_toast_alt_after": ["Here's to the next batch. Tonight I'm compounding till dawn."],
  "g_crew_alt_after": ["You'll do as patients. I've had worse at three in the afternoon."],
  "g_quiet_line_alt_after": ["In Limassol carnival's coming, and Stavros will be a pirate again, and I'll be in a cupboard grinding powders."],
  "g_loved_alt_after": ["Yes, yes, efharisto. Where's my mortar? The Foundry's sent more burns."],
  "lately_lean": ["Talks about his son at the fire now, the funny stories, and writes little labels for everybody's bags."],
  "lately_lean_alt": ["Compounds medicine all night in a borrowed cupboard, and his hands have started to shake."],
  "lately_set": ["Runs the Keel Guild's dispensary in Ribhold's stern, and the whole yard queues at his counter."],
  "lately_set_alt": ["Sleeps in the cupboard on a pile of sacks, with a pestle still in his hand."],
  "lately_done": ["Laughs easily in the evenings now, and ties a label on everybody's bag before they go."],
  "lately_done_alt": ["Says there's always another fever, and won't put the mortar down."],
  "lately_failed": ["Has stopped compounding, and sits in the cupboard with the door shut."],
  "t_raise": ["A question for my patients before bed, and every chart gets filled in: {topic}",
              "One for the fire, kopelli, and the pharmacist answers last: {topic}"],
  "t_react_warm": ["Beautiful, {name}, that's a well-measured answer."],
  "t_react_laugh": ["Ha, {name}, my grandmother would love that one!"],
  "t_react_tease": ["That's the answer for the health inspector, {name}, and we want the one for the queue."],
  "t_react_same": ["Christe mou, {name}, you've written my prescription for me."],
  "t_ask_player": ["Your turn, {player}. My patients are waiting, and pharmacists are patient, but the queue is not."],
  "t_guess_player": ["I'd bet my scales {player} gives a careful little answer and then checks everybody's face."],
  "topic_miss_most": ["The Limassol carnival on the seafront, Stavros on my shoulders dressed as a pirate, eating my hair."],
  "topic_first_night": ["In a cupboard in Ribhold's Midships, labelling everything I could find by candlelight, because labels were all I understood that night."],
  "topic_worst_shift": ["A night rota in 2019 when a whole wedding came in with food poisoning, a hundred and forty guests, and I dispensed until dawn in my pyjamas."],
  "topic_last_meal": ["A koulouri from the cart outside the pharmacy at half past seven, sesame everywhere, and a frappe I never finished."],
  "topic_useless_skill": ["I can read any doctor's handwriting in the world. Up here nobody writes prescriptions, so it's wasted."],
  "topic_here_better": ["In Ribhold nobody wants something stronger under the counter. In Limassol, every tourist did."],
  "topic_kid_trouble": ["At eight I mixed every bottle in my father's back room into one jar to make a magic potion. The smell cleared the shop for a day, and my father made me label shelves for a month."],
  "topic_settle_down": ["A little pharmacy by the sea, Stavros doing his homework behind the counter, and the grandmothers queueing to tell me about their knees."]
 },
 "history": [
  {"id": "dose_by_weight", "stage": 0,
   "open": "Every dose I've ever made up, {player}, I made by weight, to the milligram. A child isn't a small adult, whatever people think.",
   "options": [
    {"text": "Doesn't that take forever?", "reply": "It takes the time it takes, kopelli. The ones who rush it are the ones I end up apologising for.", "trust": 2, "impression": "listens"},
    {"text": "So you weigh people now?", "reply": "Only with my eyes, which is less rude. You're about seventy-five kilos and you need more sleep.", "trust": 2, "impression": "jokes"},
    {"text": "You were making a child's dose that morning.", "reply": "An antibiotic, for a little girl with an ear infection. I hope somebody finished it for her.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "the_night_rota", "stage": 1,
   "open": "In Cyprus the pharmacies take turns staying open all night, {player}, the night rota. You sleep in the back with one ear on the bell.",
   "options": [
    {"text": "Who comes in at three in the morning?", "reply": "Frightened parents, mostly, and tourists who've eaten something they shouldn't, and once a man who wanted to know if his goat could take aspirin.", "trust": 2, "impression": "listens"},
    {"text": "And could it?", "reply": "In a very small dose, kopelli, by weight. Everything is by weight.", "trust": 2, "impression": "jokes"},
    {"text": "You're still on the night rota.", "reply": "Every night, in my head. I still wake up listening for the bell.", "trust": 2, "impression": "truth"}
   ]},
  {"id": "stavros", "stage": 2,
   "open": "My son Stavros is ten, {player}. He lives with his mother, Eleni, and I had him every other weekend and every Wednesday for dinner.",
   "options": [
    {"text": "Do you think they came through?", "reply": "I don't, kopelli. They were in Limassol, and so was I, and only I came. I've done that sum every day, and it comes out the same.", "trust": 2, "impression": "truth"},
    {"text": "Tell me about him.", "reply": "Clever, stubborn, obsessed with dinosaurs, and he has Eleni's laugh and my nose, poor boy.", "trust": 2, "impression": "listens"},
    {"text": "You don't have to talk about him.", "reply": "I want to, actually, which is new. It's like opening the shutters on the shop in the morning.", "trust": 2, "impression": "stays_out"}
   ]}
 ],
 "milestones": {
  "friend": {"open": "Only you get this, {player}. I compound medicine all night in a borrowed cupboard because if I stop, I count the days since I saw my son, and the number frightens me.",
             "options": [
              {"text": "Then don't count alone.", "reply": "Two people counting carry half the weight each, so efharisto, kopelli.", "trust": 3},
              {"text": "Let us help with the cupboard.", "reply": "Now I need to go and label something, because a pharmacist doesn't cry behind the counter.", "trust": 3}
             ]},
  "sworn": {"open": "Sworn, then, you and me. You're at the top of my list, {player}, and nobody on my list ever leaves without what they need.",
            "options": [
             {"text": "And you're on mine.", "reply": "Then we're both well looked after. That's all a pharmacist wants.", "trust": 3},
             {"text": "I'll hold you to that.", "reply": "Hold me to it every day. A pharmacist's word is the label everything else is measured by.", "trust": 3}
            ]},
  "reconciled": {"open": "This quarrel's been fizzing too long, {player}. Shall we call the course complete?",
                 "options": [
                  {"text": "Course complete.", "reply": "Kalo, then grab the other end of this crate, and we never speak of it again.", "trust": 3},
                  {"text": "Only if there's halloumi.", "reply": "There's always halloumi, kopelli, or the nearest thing. Sit, and I'll grill it.", "trust": 3}
                 ]}
 }
}
