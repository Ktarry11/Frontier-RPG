"""
Mulgore, Act 1: the Eclipse (22 quests, level 60). Read by tools/build_mulgore_quests.py, which holds them to every rule
before anything is written. The plan Kyle approved is docs/mulgore_act1_plan.md ("Plan looks good. Do them well....if
the quests have longer dialog and lore thats good", 1 Dec 2026); the brief is docs/mulgore_brief.md; the writing bar is
claude/quest_writing_standard.md. The dialogue quests' topics are in world/quest_dialogue_mulgore.py.

THE STORY
  CROSSING THE LINE (1-3). Camp Taurajo's drum-keeper sends you west through the gate into Eclipsed Taurajo, the war
    camp under the eclipse. The gate sergeant sends you to Longtread, and Longtread tells you who sits at the council
    fire and what each of them wants.
  THE LEADERS' JOBS (4-19). Each leader's work, given by the leader or the ally they send you to, paying that leader's
    own faction. Five allies are met here, and all five die in the capture of Bloodhoof (Act 4): Hakan Duskhorn,
    Ottavin Serrane, Oleksandr "Sasha" Moroz, Danny Whitlock and Brother Bertrand Ashford. Each gets a sit-down (a
    dialogue quest) with light flags and nothing more. The quiet thread: Velanthe needs the chasm's crystals, Halyna
    says touching them is the mistake, Sasha's readings say Halyna's right, and nobody settles it here.
  THE DEFENCE (20-22). Hakan's scouts find Gorefather Trask gathering a warband; killing him turns it on the camp. The
    scripted defence at the west gate (three waves, once only), then the council turns to the offensive and Act 2.

GUARDS (Kyle's): leaders say "your planet", never Earth; the Earthborn say Earth freely; natives call transplants
newcomers. Nothing hints at who caused the Integration. What's in the chasm is never named. No escort quests.
VOICE: whole sentences, contractions, no dashes, no sentence of one or two words, no more than three in ten sentences
opening with "I", no Yoda phrasing, ASCII only.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import explore as _explore, deliver, carry, boss  # noqa: F401

QG = "quillboar_ground"          # zone_key("The Quillboar Ground")
TOWN = "eclipsed_taurajo"
CAMP_T = "camp_taurajo"

# ---- Camp Taurajo
ROHAN = "taurajo_drum_keeper"
# ---- Eclipsed Taurajo
SERGEANT, LONGTREAD, THRALL, SYLVANAS, VELANTHE, HALYNA, INGRID, AELYRA = (
    "et_gate_sergeant", "et_longtread", "et_thrall", "et_sylvanas", "et_velanthe", "et_halyna", "et_ingrid",
    "et_aelyra")
HAKAN, OTTAVIN, BERTRAND, DANNY = "et_hakan", "et_ottavin", "et_bertrand", "et_danny"
# ---- out on the lip
SASHA = "qg_sasha"

HUB_GIVERS = {ROHAN, SERGEANT, LONGTREAD, THRALL, SYLVANAS, VELANTHE, HALYNA, INGRID, AELYRA, HAKAN, OTTAVIN, BERTRAND,
              DANNY}
#: Act 1 pays each leader's OWN faction (the Unbroken Horn starts in Act 2); an ally pays their leader's
FACTIONS = {
    ROHAN: "thunder_bluff", SERGEANT: "thunder_bluff", LONGTREAD: "thunder_bluff", HAKAN: "thunder_bluff",
    THRALL: "orgrimmar", SYLVANAS: "the_forsaken", OTTAVIN: "aetherians", VELANTHE: "sunreach_conclave",
    HALYNA: "the_liquidators", SASHA: "the_liquidators", DANNY: "pale_flame", INGRID: "the_wakened",
    BERTRAND: "argent_dawn", AELYRA: "emerald_reclamation",
}
#: the defence pays Thunder Bluff double (faction_manager's capstones)
CAPSTONES = {"mq_hold_the_wall": ("thunder_bluff", 250)}   # the quest cap (faction_manager.QUEST_REP_CAP)

# ------------------------------------------------------------------------------ places (walkable, checked)
WARRENS = [((96, 124), "the Sowpit warren"), ((154, 108), "the Gorehollow warren"),
           ((166, 134), "the Rootknot warren"), ((116, 140), "the Bramblemaw warren")]
TOTEM = (196, 105)               # beside the braves' war totem at the Line (the landmark stands at 194,102)
PYRE_STONE = (190, 57)           # the Torn Burial Ground's pyre stone at Red Rocks (190,54)

#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Unrested Brave": [("mq_unrested_ash", "Unrested Ash", "A pinch of the grey ash that sheds from the unrested as "
                        "they walk. It's cold, and it doesn't blow away.")],
    "Wrapped Seer": [("mq_seer_wrapping", "Seer's Wrapping", "A strip of burial linen painted with tauren funeral "
                      "marks, unwound from a seer who walked out of the ground in it.")],
    "Splithorn Kodo": [("mq_split_horn", "Split Kodo Horn", "A kodo horn grown split down the middle, each half as "
                        "hard as forged steel. Ottavin wants the long ones.")],
    "Riftlit Scavenger": [("mq_rift_crystal", "Riftlit Crystal", "A shard of violet crystal thrown up by the chasm, "
                           "chewed smooth by a scavenger. It hums, and it's warmer than it should be.")],
    "Palemane Husk": [("mq_waking_charm", "Palemane Waking Charm", "A tight braid of red grass knotted the same way "
                       "every time, cut and worn by the Palemane quillboar.")],
    "Palemane Howler": [("mq_waking_charm", "Palemane Waking Charm", "A tight braid of red grass knotted the same way "
                         "every time, cut and worn by the Palemane quillboar.")],
    "Bramblesow": [("mq_growth_cutting", "Living Growth Cutting", "A cutting of the crimson growth off a bramblesow's "
                    "back. It turns slowly in the jar toward whoever is holding it.")],
    "Fleshweaver Mystic": [("mq_fleshweaver_fetish", "Fleshweaver Fetish", "A fetish of woven thorn and crimson growth, "
                            "shaped by a mystic's hands into something like a small animal.")],
}
STARTER_DROPS = {}
STARTER_IDS = {}


def k(target, n, zone=QG):
    return kill(target, n, zone=zone)


def explore(xy, label, zone=QG, radius=4):
    return _explore(xy[0], xy[1], label, zone=zone, radius=radius)


def story(label):
    return {"type": "story", "label": label}


def dialogue(*topics):
    return {"type": "dialogue", "topics": list(topics)}


def fight(fid, label):
    return {"type": "fight", "target": fid, "count": 1, "label": label}


def Q(qid, title, giver, desc, objs, accept, done, nxt=None, zone=TOWN, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=60, level_max=60,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt)
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


COUNCIL = ["mq_the_war_council"]

#: scripted fights (world/quest_fights.py), written to data/quests/quest_fights.json by the builder
FIGHTS = {
    "mq_readings_at_the_lip": {
        "zone": "The Quillboar Ground", "at": [203, 52], "radius": 3, "level": 61,
        "waves": [["Riftlit Scavenger", "Hollowed Plainstrider"],             # a third body wipes an h66 party
                  ["Riftlit Scavenger", "Riftlit Scavenger"]],                # (tools/sim_endgame, 1 Dec 2026)
        "intro": "Sasha's needles start to jump, and Riftlit Scavengers come climbing over the lip toward his "
                 "instruments.",
        "between": ["Sasha shouts that the first reading's done. Two more are coming up over the lip, and "
                    "they're coming together."],
        "won": "The needles settle, and Sasha has both his readings.",
        "objective": "mq_readings_at_the_lip", "where": "Sasha's post on the chasm's lip",
    },
    "mq_hold_the_wall": {
        "zone": "Eclipsed Taurajo", "at": [7, 28], "radius": 2, "level": 61,
        "waves": [["Gorehide Brute", "Thornspitter", "Thornspitter"],         # h66: about 1.8 deaths over all three
                  ["Unrested Brave", "Unrested Brave", "Boneknit Kodo"],
                  ["Bramble Horror", "Fleshweaver Mystic", "Fleshweaver Mystic"]],
        "intro": "Gorehide Brutes come out of the dark at the west gate, and the thornspitters are already in the "
                 "grass behind them.",
        "between": ["The quillboar break, and behind them the dead of Red Rocks walk out of the dark in a line, slow "
                    "and quiet.",
                    "The Fleshweaver Mystics come last, singing, and the Bramble Horror they've grown lurches up to the "
                    "gate between them."],
        "won": "The last of them falls at the gate, and the whole wall roars. Elder Longtread is waiting for you.",
        "objective": "mq_hold_the_wall", "where": "the west gate of Eclipsed Taurajo",
    },
}


def build():
    out = []
    A = out.append

    # ============================================================================== CROSSING THE LINE
    A(Q("mq_the_line", "The Line", ROHAN,
        "The war drums hadn't sounded in a generation, and three nights ago I sounded them, because Elder Longtread asked "
        "me to. Every brave going west needed to hear them. Through the west gate the sky goes dark and stays dark, and "
        "out there under the eclipse is a second Taurajo, built in this camp's image by the people who mean to take "
        "Mulgore back. Every brave who walks out of my gate goes on this tally, so the sergeant at the other end knows "
        "who to expect, and who never arrived. Carry it west and put it in Sergeant Mato Ironhide's hand. The line takes "
        "nobody who isn't ready, and from the look of you, you're ready.",
        [deliver("mq_rohans_tally", "Take Rohan's tally to Sergeant Mato Ironhide in Eclipsed Taurajo")],
        "Everyone stops to stare at the sky the first time they cross. Do it on the far side of the gate, where there's a "
        "wall around you.",
        "Rohan's tally, and he's put your name at the bottom in his best hand.\n\nYou've seen the sky now, so you know the "
        "worst of it already. The rest of the camp is fires and tents and people who haven't slept, and every one of "
        "them answers to the war council. Elder Longtread will want to look at you before anybody gives you a job.",
        nxt="mq_under_the_eclipse", zone=CAMP_T, turn_in_npc_id=SERGEANT,
        grant_items=carry("mq_rohans_tally", "Rohan's Tally", "A strip of kodo hide with a column of names burned into "
                          "it, every brave who has walked west out of Camp Taurajo. Yours is the last.")))
    A(Q("mq_under_the_eclipse", "Under the Eclipse", SERGEANT,
        "Before you go anywhere, listen to me for as long as it takes to walk to the roundhouse. The eclipse came over "
        "Mulgore the day the bluffs fell, three years ago, and it hasn't moved since. Things that die under it don't stay "
        "dead, and the plains grow things that were never plants. We built this camp in Taurajo's image so the braves "
        "would know where they were when they woke, because nobody here sleeps well enough to remember. Ten banners fly "
        "over the council fire, and a few of those peoples were at each other's throats not long ago. Walk past all of it "
        "and report to Elder Longtread, and expect him to have you sit before he has you fight.",
        [story("Report to Elder Longtread at the roundhouse")],
        "Keep your weapon sheathed inside the wall. The braves are jumpy, and the last newcomer who drew in camp spent a "
        "night in the stocks, and he's still sore about it.",
        "Mato sent you, and Rohan before him. That's two good men who think you're worth my time.\n\nThey call me "
        "Longtread, and I'm eldest of the tribes in this camp. Until Cairne Bloodhoof can speak for himself again, I speak "
        "for him. Sit down by the fire a moment, and I do mean that. Before I give you to anyone, you should hear what "
        "each of them wants from you, and every one of them wants something.",
        nxt="mq_the_war_council", turn_in_npc_id=LONGTREAD))
    A(Q("mq_the_war_council", "The War Council", LONGTREAD,
        "Ten leaders sit around the fire in the council lodge, and every one of them came here with a plan. Thrall runs "
        "the council because somebody has to, and because the orcs brought the most spears. The rest brought what their "
        "people do best, and they all need the same ground to do it on. Most of them will ask for your help before the "
        "week's out. Ask me about them first, and you'll hear honestly what each of them wants and what I think it'll "
        "cost us. Months I've sat with them, and I'm still learning them.",
        [dialogue("the_seat", "the_army", "the_dead", "the_door", "the_wall", "the_dreams")],
        "Ask whatever you like about them. Better you hear it from me than from the gossip around Wahanka's fire.",
        "Now you know as much as I do, and more than most of the camp.\n\nGo where you're needed, because every one of "
        "them is short of hands. Hakan's waiting on his totem, and that's the one I'd see to first, if you asked me. When "
        "the plains are quieter, come back to this fire and tell me what you found out there."))

    # ============================================================================== LONGTREAD: HAKAN
    A(Q("mq_the_braves_totem", "The Braves' Totem", HAKAN,
        "Every brave who held the line at Taurajo for three years carved a notch into our war totem, and the first notch "
        "is mine. When we moved the line west, we raised the totem out past the gate, where the braves could see it from "
        "the wall. The quillboar came for it a week ago. They rode their Bramble War-Boar over the braves on watch and "
        "hung the totem with things I won't describe to you, and now it stands out on the Line with their red growth "
        "crawling up it. My braves look at it from the wall every morning, and then they look away. Kill the war-boars "
        "standing guard on it, then go up to the totem and burn the growth off it. It belongs to my braves, and I want "
        "them able to look at it again.",
        [k("Bramble War-Boar", 6), explore(TOTEM, "Burn the growth off the braves' war totem at the Line")],
        "They've stood the war-boars in a ring around it, nose to tail. Break the ring from the east, where the ground's "
        "firmer and they can't wheel.",
        "Every brave on the wall watched you do that, and so did I.\n\nThe totem's standing clean, and the notches are "
        "still there under the burn marks. Three of my youngest went out after you'd gone and carved new ones, and I let "
        "them, though they don't know yet what they've done to earn them. Come and sit with me when you have a moment. "
        "There's something I'd like you to know about the people you're fighting beside.",
        nxt="mq_sit_with_hakan", requires_quests=COUNCIL))
    A(Q("mq_sit_with_hakan", "Sit with Hakan", HAKAN,
        "My father carried a spear for Cairne, and so did his father, and I'd have carried mine up the bluff the day it "
        "fell if Longtread hadn't ordered me to hold Taurajo instead. Three years I spent angry at him for that order, "
        "and three years knowing he was right. Most of my braves are younger than my anger is. Sit with me a while, and "
        "ask me whatever you like. It isn't often I get to talk to somebody who isn't waiting for an order.",
        [dialogue("the_braves", "three_years", "the_friend_from_the_sky")],
        "Pull that log over, it's the dry one. Ottavin keeps stealing it for his engine, so sit on it before he comes "
        "back.",
        "You listen well for somebody who's only just walked in.\n\nThere's harder work coming, and I don't mean the "
        "totem. My scouts have been seeing things out past the Gorefields that I don't like the look of. Help the others "
        "first, and when you've done that, come and find me, and I'll tell you what they've seen."))

    # ============================================================================== THRALL
    A(Q("mq_know_the_enemy", "Know the Enemy", THRALL,
        "Every night the quillboar hit our line, and every night we drive them off, and nobody in this camp can tell me "
        "how many of them there are. An army doesn't march into the Gorefields on a guess, not while I lead it. Hakan's "
        "scouts say they've dug warrens out on the plains, deep ones, grown over with the red growth until you can't tell "
        "the earth from the flesh. Every one of those warrens needs eyes on it. Walk out to each of them, look in as far "
        "as you dare, and come back alive to tell me what you saw. A scout who doesn't come back has told me nothing at "
        "all.",
        [explore(xy, f"Look into {name}") for (xy, name) in WARRENS],
        "Don't go down into them. The quillboar close the ways in behind anyone who does, and I'd rather lose a report "
        "than lose you.",
        "Four warrens, and every one of them deeper than Hakan guessed.\n\nThat's more quillboar than this camp could "
        "fight on open ground, and they breed faster under the eclipse than anything has a right to. You've told me what "
        "I needed to hear, even if it isn't what I wanted. Now I need them to stop hitting my line long enough for me to "
        "think.",
        nxt="mq_break_the_raiders", requires_quests=COUNCIL))
    A(Q("mq_break_the_raiders", "Break the Raiders", THRALL,
        "The raids come at the line in the same order every night. The Gorehide Brutes charge the palisade first to draw "
        "our spears, and the Thornspitters wait in the grass behind them and shoot whoever leans out to throw. It's a good "
        "plan, and a quillboar plan, which means somebody taught it to them, or something did. Kill the brutes out on the "
        "plains and the spitters with them, and do it by daylight, if you can call this daylight. When they've lost "
        "enough of both, they'll stop coming, and then we'll find out whether they learn.",
        [k("Gorehide Brute", 8), k("Thornspitter", 6)],
        "The spitters stay low until the brutes go down. Kill the brutes quickly, and they'll stand up to see "
        "why.",
        "The raids didn't come last night, for the first time since I've been here.\n\nThey'll come back, because they "
        "always do, but they'll come back fewer and they'll come back careful. Careful is something I can plan around. "
        "Hakan's been asking for you, and I think he's found something worse than raiders."))

    # ============================================================================== SYLVANAS
    A(Q("mq_what_rises_at_red_rocks", "What Rises at Red Rocks", SYLVANAS,
        "My people rose once, so I know something about the dead getting up again, and this isn't how it was done to us. "
        "The tauren buried at Red Rocks were laid to rest with every rite their people know. They stand up anyway, and "
        "they walk the burial ground as though they're looking for something they put down. Whatever makes them stand, "
        "I'd like to know it before anyone else in this camp does, and I'd like it in a jar. Bring me the ash that sheds "
        "off the Unrested Braves and the wrappings off the Wrapped Seers. What my apothecaries do with them afterwards is "
        "our own affair.",
        [fetch("mq_unrested_ash", 6), fetch("mq_seer_wrapping", 4)],
        "Don't tell the elder where the ash came from. He'd want to know which of his people it was, and you won't be "
        "able to tell him.",
        "Ash and linen, and enough of both.\n\nMy apothecaries will be busy tonight. Something in this ground answers the "
        "eclipse the way my people once answered a lich's voice, and anything that answers can be asked. That's all "
        "you'll hear from me about it for now, and it's more than Thrall has heard.",
        requires_quests=COUNCIL))

    # ============================================================================== ALDREN: OTTAVIN
    A(Q("mq_bones_for_an_engine", "Bones for an Engine", OTTAVIN,
        "The houses of Aurelion have built siege engines for four thousand years, and not one of them was ever built on "
        "the ground. This one's been rebuilt three times since I came down, because nothing down here behaves the way "
        "the manuals say it should. Wood rots under the eclipse and iron rusts if you look at it wrong, but bone holds. "
        "The Splithorn Kodo out on the plains have grown horns like nothing I've seen, split down the middle and as hard "
        "as sky-forged steel. Bring me their horns, and I'll laminate them into a throwing arm that'll put a stone on "
        "Thunder Bluff from here. Hakan says I'm exaggerating, and he's right, though only a little.",
        [fetch("mq_split_horn", 6)],
        "Bring them back whole if you can. A cracked horn's still a decent brace, but the arm needs the long ones.",
        "Look at the grain on these, it runs straight through the split.\n\nThe arm will take a week to cure, and I'll "
        "sleep beside it, which is no great sacrifice when nobody sleeps here anyway. The apprentices keep asking what "
        "we're going to call her. As far as I'm concerned, an engine doesn't get a name until it's done something worth "
        "remembering.",
        nxt="mq_sit_with_ottavin", requires_quests=COUNCIL))
    A(Q("mq_sit_with_ottavin", "Sit with Ottavin", OTTAVIN,
        "People tell me I talk too much, mostly Hakan, who talks too little, so between the two of us we're about right. "
        "Nobody in Aurelion believed the ground could build anything worth an alliance, and half the houses still don't. "
        "The First Speaker sent me down to prove them wrong, and somehow I've ended up building war machines for orcs and "
        "tauren beside a chasm that shouldn't exist. Sit down while the glue sets. Ask me anything you like, except what "
        "the engine's called, because she isn't called anything yet.",
        [dialogue("coming_down", "the_engine", "hakan")],
        "Mind the pot on the coals, that's the glue. It smells like a tannery fire and tastes worse, as one of the "
        "apprentices found out.",
        "That's the longest anyone's listened to me since I left the sky.\n\nThe arm's set, and tomorrow we load it. If "
        "it throws true, I'll owe Hakan a drink, and if it doesn't, he'll owe me a new engine. Either way, one of us is "
        "going to be unbearable for a week."))

    # ============================================================================== VELANTHE
    A(Q("mq_anchors_for_the_portal", "Anchors for the Portal", VELANTHE,
        "The chasm cuts this camp off from Bloodhoof, and the long way round goes south through Narache, which is a nest "
        "of demons I wouldn't send a dog into. So I'm building a door across it instead, a portal from this camp to "
        "Bloodhoof itself, and it's nearly finished. A portal needs an anchor at either end, and the only stone that will "
        "hold a door over that chasm is the stone the chasm threw up. The Riftlit Scavengers along the Torn Edge chew "
        "those crystals and carry them in their hides. Bring me the crystals, and the door will be open before the "
        "council has finished arguing about it. Ignore anything Chief Liquidator Bondar tells you about touching them.",
        [fetch("mq_rift_crystal", 6)],
        "Wrap them before they go in your pack. They'll hum against each other, and after an hour the hum gets into your "
        "teeth.",
        "These will do, and better than I'd hoped.\n\nFeel how warm they are, even now. Halyna will tell you that's the "
        "chasm still inside them, and she's welcome to her opinion. The door needs a few more weeks, and when it opens, "
        "this camp stops being a camp and becomes a front.",
        requires_quests=COUNCIL))

    # ============================================================================== HALYNA: SASHA
    A(Q("mq_readings_at_the_lip", "Readings at the Lip", HALYNA,
        "On Earth I spent eleven years inside the zone at Chornobyl, measuring a wound that everybody else was trying to "
        "forget. That chasm is a rupture, and I've stood next to one before, so I know the rules. You measure it first, "
        "you contain it second, and you never take a piece of it home in your pocket. My crew chief, Sasha, has his "
        "instruments set up on the lip north of the Line, and the things that climb out of the Torn Edge keep trying to "
        "eat them. Go and stand with him while he takes his readings. When the needles settle, he'll have numbers, and "
        "the numbers will tell us whether Velanthe's door is a door or a fuse.",
        [fight("mq_readings_at_the_lip", "Guard Sasha's instruments on the chasm's lip")],
        "Sasha will tell you to stay behind the sandbags. Do what he says, because he's been right about that rip every "
        "day for three months.",
        "That's both readings, and you kept them off long enough for the needles to settle.\n\nThe numbers go to Halyna "
        "tonight, and she won't like them, and neither will Velanthe. The rip's still moving, slowly, the way a chest "
        "moves when somebody breathes. Stay a minute if you like. The kettle's on, and visitors who aren't trying to eat "
        "my instruments are rare out here.",
        nxt="mq_kharkiv_time", turn_in_npc_id=SASHA, requires_quests=COUNCIL))
    A(Q("mq_kharkiv_time", "Kharkiv Time", SASHA,
        "Everyone asks about the watch eventually, so you might as well ask now while the kettle boils. Kharkiv is home, "
        "and before all this I fixed lifts for a living, which is how I ended up on Halyna's crew. She needed somebody who "
        "wasn't afraid of tight spaces and bad machinery. There are four of us out here on the lip and six back in camp, "
        "and all ten of us came from somewhere on Earth we'll probably never see again. Sit on the crate, since it's the "
        "only seat out here that doesn't wobble.",
        [dialogue("the_watch", "the_crew", "the_rip")],
        "The tea's black, and there's no sugar. There hasn't been sugar since the second winter, so please don't ask.",
        "You're good company, for somebody who looks at my watch like it might bite.\n\nGo on back to camp, there's "
        "plenty there for you to do. Tell Halyna I'm fine. She'll ask, and then she'll pretend she didn't."))

    # ============================================================================== RORY: DANNY
    A(Q("mq_mindless", "Mindless", DANNY,
        "Rory sent me ahead to scout Red Rocks, and I've scouted it, and honestly I wish I hadn't. The Unrested Braves "
        "walk the burial ground in circles, and they don't fight back until you get close, and they don't seem to know "
        "they're dead. The Order only kills what can't think, so I watched them for two days to be sure. They can't "
        "think, not even a little. They just keep walking the same circle, like they're looking for the way home and "
        "can't find it. Put them down for me, please, and do it quickly. When you get back, I'll say a prayer for each "
        "of them, if that's alright with you.",
        [k("Unrested Brave", 8)],
        "Don't stand in their circle. They'll walk right through you if you let them, and it's the coldest thing you'll "
        "ever feel.",
        "Thank you. I mean that, and I've already said the prayers, every one.\n\nRory says you get used to this work, "
        "and I keep waiting for that to happen. The Crusade was burning living people and calling it mercy, so I came "
        "west to do something that actually was. This is close to that. It's just not easy.",
        nxt="mq_a_letter_home", requires_quests=COUNCIL))
    A(Q("mq_a_letter_home", "A Letter Home", DANNY,
        "Can I ask you something kind of weird? Since I got to this camp I've been writing a letter to my mom, and I "
        "don't know where to send it, because I don't know where she is. The last time I saw her, she was waving me off "
        "to church camp outside Tulsa, and then the world did whatever it did. Every night I add a little more to it. "
        "Most of it's about you guys now, the people out here, so she'll know I wasn't alone. Sit with me a minute and "
        "I'll read you some of it, if you don't mind.",
        [dialogue("tulsa", "the_crusade", "the_letter")],
        "It's not very good writing, so be nice. My English teacher said I used too many commas, and she was right, but "
        "it's a letter, not a test.",
        "Would you hold onto this for me? I mean it, keep it in your pack.\n\nIf I ever find out where she is, I'll ask "
        "you for it back and walk it there myself. Until then I'd rather it was with somebody who goes everywhere, and "
        "that's you. Don't read the last page, okay? It's the embarrassing part, and it's mostly about how much I miss "
        "her pancakes.",
        grant_items={"on_turn_in": [dict(
            item_id="mq_dannys_letter", name="Danny's Letter", count=1,
            description="Pages and pages in a careful, comma-heavy hand, folded thick and addressed to Danny's mom, "
                        "somewhere in Oklahoma. The last page is folded over twice.")]}))

    # ============================================================================== INGRID
    A(Q("mq_nobody_sleeps", "Nobody Sleeps", INGRID,
        "For twenty years I ran a sleep clinic in Bergen, and I've never seen a whole population go without real sleep "
        "the way this camp does. People here fall asleep, and they dream, and they wake before the dream ends, every "
        "single time. They all describe the same place, a field of red grass under a black sun, with something at the "
        "far end of it that they never reach. The quillboar on Palemane Rock, out west of Red Rocks, wear charms braided "
        "from that same red grass, and that's no coincidence. Bring me their charms, off the Palemane Husks and the "
        "Palemane Howlers both. If they've found a way to sleep through this, we need it, and if they've found a way not "
        "to, we need that even more.",
        [fetch("mq_waking_charm", 6)],
        "Keep the charms away from your pillow tonight. That's only half a joke, and the half that isn't is the half "
        "with the doctorate.",
        "Look at the braid on this one, it's the same knot on every charm.\n\nThese aren't charms for sleeping, they're "
        "charms for waking. The Palemane cut them to pull themselves out of the dream before the end, the same way "
        "everybody in this camp wakes up. Something at the end of that field doesn't want visitors, and the quillboar "
        "learned that before we did. Aelyra needs to see these tonight.",
        requires_quests=COUNCIL))

    # ============================================================================== ELIGOR: BERTRAND
    A(Q("mq_consecrate_the_pyres", "Consecrate the Pyres", BERTRAND,
        "Twice a night I bless the pyres, and twice a night something on them tries to sit up. The Light hasn't left this "
        "place, but it's stretched thin here, and I've come to think it can't do this work on its own. The tauren of Red "
        "Rocks burned their honoured dead on the great pyre stone at the Torn Burial Ground for longer than anyone "
        "remembers, and the elder tells me there's still ash in the stone. A handful of it in every pyre in this camp "
        "would let their rites and mine burn together. The Boneknit Kodo walk circles round the stone, stitched together "
        "out of whatever the eclipse could find. Lay them to rest first, then take the ash, and say something kind over "
        "the stone while you do it.",
        [k("Boneknit Kodo", 5), explore(PYRE_STONE, "Take ash from the pyre stone at the Torn Burial Ground")],
        "Longtread gave this his blessing, so you're robbing nobody. He asked that his name be said over the stone when "
        "the ash is taken, and I'd do it.",
        "That's the ash, and it's warm, though it can't have burned in three years.\n\nTonight every pyre in camp gets a "
        "pinch of it, and I'll pray over them in the Light's words and then in the tauren words Longtread taught me. If "
        "the dead lie still, we'll know it worked. If they don't, at least they'll have been honoured properly, and that "
        "matters too.",
        nxt="mq_sit_with_bertrand", requires_quests=COUNCIL))
    A(Q("mq_sit_with_bertrand", "Sit with Bertrand", BERTRAND,
        "Everyone who sits by my fire asks me the same question sooner or later, and they all look a little guilty asking "
        "it. They want to know how anyone can still believe, here, under a sun that's gone black, burning people who keep "
        "trying to get up off the wood. It's a fair question. Nineteen years I've been a chaplain to the Dawn, so I've had "
        "time to think about the answer. Pull up a stool and ask me, because I'd much rather you asked than wondered.",
        [dialogue("faith_here", "the_tauren_rites", "danny")],
        "There's tea in the pot, and it's Eligor's, so drink it before he notices. He hides it from me because he says "
        "I give it to everyone.",
        "You ask good questions, and you ask them gently, which is rarer than it ought to be.\n\nGo carefully out there. "
        "The Light goes with you whether you believe in it or not, and so do my prayers, which are a good deal more "
        "stubborn than the Light is."))

    # ============================================================================== AELYRA
    A(Q("mq_the_crimson_growth", "The Crimson Growth", AELYRA,
        "For three years I fought the fel in Felwood, and I know its smell the way a farmer knows rot in a barn. The red "
        "growth on the Gorefields doesn't smell of fel. It smells of nothing at all, and it grows toward warmth, and it's "
        "coming up through these plains faster than any corruption I've ever cut back. The Bramblesows carry it on their "
        "backs like a crop, and the Fleshweaver Mystics shape it with their hands into things that walk. Bring me living "
        "cuttings off the sows and the fetishes the mystics carry. Once I understand what feeds it, I can learn what "
        "starves it, and that's the only way I've ever beaten anything.",
        [fetch("mq_growth_cutting", 6), fetch("mq_fleshweaver_fetish", 4)],
        "Cut the growth with a blade, never your hands. It warms to skin, and then it won't let go of you without leaving "
        "something behind.",
        "It's still moving in the jar, look, turning toward my hand.\n\nThis isn't anything Azeroth grew, and it isn't "
        "anything the Legion grew either. It answers the eclipse the way a flower answers the sun, so under a black sun "
        "it grows black too. Ingrid thinks the dreams and the growth are the same thing seen from two sides. More and "
        "more, that seems right to me, and I don't like where it leads.",
        requires_quests=COUNCIL))

    # ============================================================================== THE DEFENCE
    A(Q("mq_something_is_massing", "Something Is Massing", HAKAN,
        "My scouts came back from the Gorefields last night, the two who came back, and they'd seen the same thing from "
        "opposite sides. The warrens are emptying toward one place, wherever Gorefather Trask has dragged his throne this "
        "week. He's the biggest of the quillboar, grown so heavy with thorns he can barely walk, and every raider on the "
        "plains is gathering under him. He doesn't raid. He breeds, and he waits, and he sends the young ones at our wall "
        "to learn where it's weak. Find him out on the Gorefields and kill him before he's done learning. He moves every "
        "few nights, but every quillboar on the plains is walking toward him, so follow them and you'll find him.",
        [boss("Gorefather Trask", QG)],
        "He'll swing that bone axe through everyone standing in front of him. Spread your people out, and finish him "
        "before his rage takes hold.",
        "Trask is dead, and the braves are singing about it on the wall, badly.\n\nIt won't be enough. My scouts say the "
        "warband he gathered didn't scatter when he fell; it turned and started walking east, toward us. They'll be at "
        "the wall in a night or two, and the dead from Red Rocks are walking with them. Go to Longtread, and tell him "
        "the war is coming to his fire.",
        nxt="mq_hold_the_wall", requires_quests=["mq_sit_with_hakan", "mq_break_the_raiders"]))
    A(Q("mq_hold_the_wall", "Hold the Wall", LONGTREAD,
        "Hakan's scouts were right, and they were early. The warband comes across the Line tonight, the quillboar in "
        "front and the dead of Red Rocks walking behind them, and at the back a Bramble Horror the Fleshweaver Mystics "
        "grew out of the Gorefields. Every leader in this camp has a post on the wall tonight, and every brave has a "
        "spear. Yours is the west gate beside Sergeant Ironhide, where the first of them will come. They'll come in "
        "waves, one after another, and there won't be time to breathe between them. Hold that gate until the last of "
        "them is down. This camp was built in Taurajo's image, and Taurajo held for three years, so it can be done.",
        [fight("mq_hold_the_wall", "Hold the west gate of Eclipsed Taurajo")],
        "Eligor has the north stretch and Thrall has the south. If the west gate holds, so does everything else, and if "
        "it doesn't, nothing will.",
        "The gate held, and you held it, and the whole camp watched you do it.\n\nFor three years we've sat behind walls "
        "waiting for the eclipse to come to us. Tonight it came, and it broke on the wall like a wave on a rock. Thrall "
        "has called every leader to the lodge, before the sun would have risen if it still did. My guess is that I know "
        "what they're going to say, and that it's time.",
        nxt="mq_the_turn"))
    A(Q("mq_the_turn", "The Turn", THRALL,
        "The council sat until there was nothing left to argue about, and for once that didn't take long. Last night "
        "proved that the eclipse won't wait for us to be ready, and that walls only buy time. Every leader at that fire "
        "agreed to go on the offensive, even Sylvanas, who has never agreed with me about anything before breakfast. "
        "You'll be asked to carry that decision out, so you should hear it explained first. Sit down, and ask me what "
        "you need to. When you stand up, this camp stops defending and starts marching.",
        [dialogue("what_the_wall_proved", "the_offensive", "the_road_south")],
        "Ask me plainly and you'll be answered plainly. Longtread says you've earned that, and his judgement of people "
        "has never failed me yet.",
        "Then you know what comes next, and so does everyone else in this camp.\n\nThe road to Bloodhoof runs south "
        "through Narache, and we'll take it one hill at a time. Velanthe's door will open when it's ready and not before, "
        "whatever she tells the council. Rest tonight if you can, because tomorrow the camp's leaders will have new work "
        "for you, and none of it will be on this side of the wall."))
    return out
