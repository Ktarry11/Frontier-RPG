"""
Mulgore, Act 6: the West (17 quests; two choices of two). Level 60. Read by tools/build_mulgore_act6_quests.py, which
holds them to the earlier acts' rules before anything is written. The plan is docs/mulgore_act6_plan.md (approved 6 Dec
2026); the dialogue topics are in world/quest_dialogue_mulgore_act6.py.

Kyle, 6 Dec 2026: Neyani's mother out west ("Neyani's mother"), two choices this act ("2 and 3"), the Venture goblins
and the Earthborn miners in the mine, two bosses with new art ("1 and 2, but we can get some new art"), Gazzik's ledger
("that ledger is great"), "we can have a twisted miner demon", and "we need to be logical unless we build new systems".

THE STORY
  WEST OF THE LAKE (1-3). The west road opens. The kodo herds at Kodo Rock and the caravan on the road.
  SINAYA (4-6). Torvah won't go to his wife, so he sends you. Sinaya Gloomwalker kept the Wildmane camp alive down
    the well for three years; she walks it home, and asks about her daughter in a room Torvah won't come into. The
    secret stays shut (Kyle: quests never go past a quarter of Honored).
  THE MINE (7-12). Gazzik Sparkvein kept forty-five people alive for three years, and one person every new moon paid
    for it. Ines hands you the ledger. CHOICE ONE: spare Gazzik (his barter stall, dearer) or kill him (Ines's stall,
    fairer, and the miners' keepsake). Both pay an item level 68 pick of four. The miners come home either way: the
    crafters' row and the trainers.
  THE RIDGE (13). The Windfury Matriarch, Keiko's.
  BAEL'DUN (14-16). The dig, and what's at the bottom of it: Dr. Joost Vos, the last name in the ledger. CHOICE TWO:
    his heart to the Conclave for Velanthe's door (the Conclave's quartermaster in Eclipsed Taurajo; the door burns),
    or buried with the Liquidators (the seal crew in Bloodhoof; stakes round the pit). Both pay an item level 68 pick.
  A FULL TOWN (17). Bloodhoof's stage 4: the palisade patched, the bank, the market row in Eclipsed Taurajo full.
    Torvah looks north.

VOICE: the earlier acts' rules, and no narrator tics. The cave survivors' rule for the ledger: never on screen.
"""
from tools.mulgore_quests import (Q, k, explore, story, dialogue, fight, kill, fetch, carry, boss,  # noqa: F401
                                  TOWN)

BH = "bloodhoof_approach"
WE = "western_mulgore"
VM = "venture_co._mine"

GRENNA, TORVAH, KEIKO, CAELITH, MERRIT, SYLVORIN, THRALL, HALYNA = (
    "bt_grenna", "bt_torvah", "bt_keiko", "bt_caelith", "bt_merrit", "bt_sylvorin", "bt_thrall", "bt_halyna")
SINAYA_OUT, SINAYA = "wm_sinaya", "bt_sinaya"
GAZZIK, INES = "vm_gazzik", "vm_ines"

HUB_GIVERS = {GRENNA, TORVAH, KEIKO, CAELITH, MERRIT, SYLVORIN, THRALL, HALYNA, SINAYA}
FACTIONS = {
    GRENNA: "orgrimmar", THRALL: "orgrimmar", TORVAH: "unbroken_horn", KEIKO: "the_wakened",
    CAELITH: "sunreach_conclave", MERRIT: "the_forsaken", SYLVORIN: "emerald_reclamation",
    HALYNA: "the_liquidators", SINAYA_OUT: "thunder_bluff", SINAYA: "thunder_bluff",
    GAZZIK: "orgrimmar", INES: "the_wakened",
}
CAPSTONES = {}

AFTER_ACT5 = ["mq5_a_town_standing"]

# ------------------------------------------------------------------------------ places (walkable, checked)
EAST_ROAD = (184, 92)
PLAINS = (110, 92)
KODO_ROCK = (164, 140)
CARAVAN = (126, 122)
WELL = (46, 125)
MINE_YARD = (26, 78)
PIT_RIM = (68, 58)
PIT_FLOOR = (56, 46)
RIDGE = (146, 42)
HALL = (40, 46)
OFFICE = (63, 37)
GALLERY = (14, 22)
HOME_WEST = (64, 50)              # Bloodhoof: the west lodges, where Sinaya's camp moves in
CRAFTERS = (66, 60)               # Bloodhoof: the new crafters' row by the gate
DOOR_PAD = (72, 58)               # Bloodhoof: Velanthe's door

LEDGER = carry("mq6_gazziks_ledger", "Gazzik's Ledger",
               "A thick account book in Gazzik's tidy hand. Every page is a name, a date and a reason, and every page "
               "is signed at the bottom.")
LEDGER["on_accept"][0]["icon_id"] = "gazziks_ledger"

#: creature -> [(item_id, name, description[, chance])]
FETCH_DROPS = {}
STARTER_DROPS = {}
STARTER_IDS = {}

FIGHTS = {
    "mq6_kill_gazzik": {
        "zone": "The Venture Co. Mine", "at": list(OFFICE), "radius": 3, "level": 61,
        "waves": [["Venture Enforcer", "Venture Enforcer"],
                  ["Gazzik Sparkvein", "Venture Enforcer"]],
        "intro": "Gazzik sees the ledger in your hand and doesn't argue. He just nods to the two goblins by the door.",
        "between": ["The enforcers go down, and Gazzik comes round the desk himself, with the knife he keeps under it."],
        "won": "Gazzik's dead on the floor of his office, between the desk and the ledger, and the mine's very quiet.",
        "objective": "mq6_kill_gazzik", "where": "Gazzik's office",
    },
    "mq6_the_thing_under_baeldun": {
        "zone": "Western Mulgore", "at": list(PIT_FLOOR), "radius": 3, "level": 62,
        "waves": [["One of the Paid", "One of the Paid", "Pitborn Wretch"],
                  ["The Thing Under Bael'dun"]],
        "intro": "At the bottom of the dig, the things that crawl out of the dark are wearing what's left of work "
                 "boots and orange vests.",
        "between": ["The ground of the pit splits, and something huge climbs out of it with a miner's lamp still on "
                    "its head."],
        "won": "Joost Vos falls, and the lamp on his helmet goes out. In the rock where he stood, something's still "
               "beating.",
        "objective": "mq6_the_thing_under_baeldun", "where": "the bottom of Bael'dun",
    },
}


def build():
    out = []
    A = out.append

    # ============================================================================== WEST OF THE LAKE
    A(Q("mq6_west_of_the_lake", "West of the Lake", GRENNA,
        "The south's done, and Torvah's braves have opened the west road at last. Keiko counted more fires out west "
        "than anywhere else, and nobody's been past the lake in three years. I'm not sending a column out there "
        "blind. Walk the road to the plains and tell me what's waiting. If you see a fire, mark it, and if you see a "
        "demon, you know what to do.",
        [explore(EAST_ROAD, "Take the west road out of Bloodhoof", zone=WE),
         explore(PLAINS, "Reach the middle of the Golden Plains", zone=WE)],
        "The plains are open ground, so you'll see them coming before they see you.",
        "Red grass as far as the mountains, fires at the well and the mine, and something circling the ridge.\n\n"
        "That's more than I hoped for and more than I wanted. Everyone in the square's already got a job for you. "
        "Start with Torvah, because he's been pacing since you left.",
        requires_quests=AFTER_ACT5))
    A(Q("mq6_kodo_rock", "Kodo Rock", SYLVORIN,
        "The tauren used to drive their herds past Kodo Rock every spring, and carve the year's hunt into its face. "
        "The herds still go there, what's left of them, Boneknit Kodo sewn together and walking the old route. Nobody's "
        "told them the spring's over. I'd like them to rest before Sinaya's people walk home past them. Put them "
        "down, and read me what's carved on the rock.",
        [k("Boneknit Kodo", 6, zone=WE), explore(KODO_ROCK, "Read the carvings on Kodo Rock", zone=WE)],
        "They'll walk the route in a line, so take them from the back.",
        "Forty years of hunts, carved one above the other, and the last one's three years old.\n\nSomeone cut a "
        "crack through the middle of it, and the crack is red. I'll mend what I can. The carvings I'll leave alone, "
        "because they're not mine to change.",
        requires_quests=["mq6_west_of_the_lake"]))
    A(Q("mq6_the_ravaged_caravan", "The Ravaged Caravan", MERRIT,
        "There's a supply caravan on its side out on the plains, three years old, and Keiko says something still "
        "moves in the wagons. The Seam Hounds have nested in it, so whatever's alive in there's very small or very "
        "clever. My curiosity's professional, I assure you. Clear the hounds away, and look inside the wagon for me. "
        "Whatever it is, bring me a description.",
        [k("Seam Hound", 5, zone=WE), explore(CARAVAN, "Look inside the overturned wagon", zone=WE)],
        "Mind the axle when you climb in. It's sharper than it looks.",
        "A litter of plainstrider chicks, and a goblin's lucky boot.\n\nThat's very disappointing and very sweet. "
        "Somebody's been feeding the chicks, though, and that boot's goblin-sized. Someone out there knows how to "
        "keep things alive, and I'd very much like to know who.",
        requires_quests=["mq6_west_of_the_lake"]))

    # ============================================================================== SINAYA
    A(Q("mq6_wildmane_well", "Wildmane Well", TORVAH,
        "There's a camp at the Wildmane well, and my wife's in it. Her name's Sinaya, and she thinks our daughter "
        "died a hero on the fourth attempt, because that's what my letter said. I can't go to her, not yet. The Penitent "
        "Braves have the well surrounded, so clear them away, and then tell her I'm alive. Don't tell her anything else, "
        "because you don't know anything else.",
        [explore(WELL, "Reach the camp at Wildmane Water Well", zone=WE), k("Penitent Brave", 6, zone=WE)],
        "She'll ask you a lot of questions, and you'll want to answer them, but you mustn't.",
        "You're the one they said was coming. Torvah's alive, then, and he sent you instead of walking out here "
        "himself.\n\nThat's very like him. Sit down, you look tired, and tell me how he looks. Don't lie to me "
        "about it.",
        turn_in_npc_id=SINAYA_OUT, requires_quests=["mq6_west_of_the_lake"]))
    A(Q("mq6_sinaya", "Sinaya", SINAYA_OUT,
        "Thirty-one of us came out of that well, and we've been sitting by it since, deciding whether we believe "
        "you. Now we've made up our minds. Walk us home to Bloodhoof, the long way, past the rock, so the young ones see the herds "
        "lying down at last. When we get there, I'll find my own way to the hall. My husband's been hiding from me "
        "for three years, and he's run out of road.",
        [explore(HOME_WEST, "Walk the Wildmane camp home to Bloodhoof", zone=BH)],
        "Keep the dead off the little ones, and walk slowly. Some of us haven't walked far in a long time.",
        "We're home, all of us, and Kauth's already feeding the children.\n\nTorvah's in the hall, and he's sent "
        "word that he's very busy. I've waited three years, so I can wait until he's finished being busy. Come and "
        "find me, when you've time. There's something I'd like to show you.",
        turn_in_npc_id=SINAYA, requires_quests=["mq6_wildmane_well"]))
    A(Q("mq6_neyanis_room", "Neyani's Room", SINAYA,
        "This was our lodge, before, and that's Neyani's room at the back. Nobody touched it in three years, the "
        "demons least of all, which I don't understand. Her druid's things are still on the shelf, and her bed's "
        "still made. Torvah won't come in here, and I've stopped asking him to. Sit with me a while, and let me "
        "talk about her to someone who'll listen.",
        [dialogue("her_room", "the_letter", "torvah")],
        "Sit on the bed, if you like. She wouldn't mind, and she was always the first to share.",
        "Thank you, I needed that more than I'd have said.\n\nWhatever Torvah's carrying, he'll put it down when "
        "he's ready. He always does, in the end. Until then I'll keep her room the way it is.",
        requires_quests=["mq6_sinaya"]))

    # ============================================================================== THE MINE
    A(Q("mq6_the_venture_mine", "The Venture Mine", GRENNA,
        "The goblins in the Venture mine have had their barricade up for three years, and every scout I send gets "
        "turned away at the yard. Their foreman's called Gazzik, and he says everyone inside's alive. If that's "
        "true, it's the only pocket out west that is, and I'd like to know how. Walk in through the yard and see for "
        "yourself, all the way down to the Earthborn at the far end. Take your hat off, because they've been there longer "
        "than we have.",
        [explore(MINE_YARD, "Get past the lookouts in the mine yard", zone=WE),
         explore(HALL, "Reach the goblins' hall inside the mine", zone=VM),
         explore(GALLERY, "Follow the side drift down to the Earthborn miners", zone=VM)],
        "His lookouts like coin and hate questions, so you'll want plenty of the first.",
        "Fourteen bunks, and fourteen of us, so he's counted right again.\n\nHe always counts right. Sit down a "
        "minute. You came here from Bloodhoof, which means you can leave again, and that makes you the first person "
        "I've been able to talk to in three years.",
        turn_in_npc_id=INES, requires_quests=["mq6_west_of_the_lake"]))
    A(Q("mq6_the_ledger", "The Ledger", INES,
        "Twenty-seven of us came in here, and there are fourteen now. One of us goes through the iron door every new "
        "moon, and the demons leave the mine alone for another month. Gazzik picks who goes, and he writes it down, "
        "the name and the date and why. Every name in his book is one of us, and not one of them is a goblin. I took "
        "it off his desk while he slept. Show it to him, please, because I can't look at him.",
        [explore(OFFICE, "Take Gazzik's ledger to his office", zone=VM)],
        "Read the last page before you go, because Joost's the last name, and he was the best of us.",
        "So you've read it, all of it. Most people stop after the first few.\n\nI'm not going to tell you it's not true. "
        "Every word's true, and every one of those names bought forty-four people another month. Ines wants me "
        "dead, and she's got every right. Before you decide, hear me out.",
        turn_in_npc_id=GAZZIK, grant_items=LEDGER, requires_quests=["mq6_the_venture_mine"]))

    # ---- CHOICE ONE (docs/mulgore_act6_plan.md): both sides say what they bring, and both pay a pick of four
    A(Q("mq6_spare_gazzik", "Spare Gazzik", GAZZIK,
        "Every other pocket out west died, and mine didn't, and that's the whole of my defence. I'm not asking you to "
        "like it. Let me walk my crew to Bloodhoof, and I'll open a stall in the market that takes the scrap out "
        "here for the best gear you'll find west of the lake. It's not cheap, because nothing I sell is cheap. Talk "
        "it through with me first, though, because I'd like you to understand what you're buying.",
        [dialogue("the_deal", "the_names", "walking_out")],
        "The miners will come home either way, and they'll hate it. That's the price, and I'll pay it.",
        "Then I walk out of here on my own feet, which is more than I'd have given me.\n\nMy stall's in "
        "Bloodhoof's market, and it takes scrap, at Gazzik's prices. The miners are packing. Ines won't look at "
        "you, and she's right not to.",
        requires_quests=["mq6_the_ledger"], excludes_quests=["mq6_kill_gazzik"]))
    A(Q("mq6_kill_gazzik", "Kill Gazzik", INES,
        "He'll tell you everyone else died, and he's right, and he'll tell you it was arithmetic. Twenty-seven of us "
        "came in, and his arithmetic only ever came out one way. If you end him, the goblins scatter and we walk "
        "out free. I'll open a stall in Bloodhoof and make the scrap into something worth wearing, at what it "
        "costs, and the others will give you something of Joost's. Go and see him, please.",
        [fight("mq6_kill_gazzik", "Settle the ledger with Gazzik in his office")],
        "He keeps a knife under the desk, and everyone in the mine knows it's there, because he wanted us to.",
        "It's done, and the ledger's closed.\n\nWe're packing, all fourteen of us. Pavel wants you to have Joost's "
        "lamp, because he'd have liked you. My stall's in Bloodhoof's market as soon as we're home.",
        requires_quests=["mq6_the_ledger"], excludes_quests=["mq6_spare_gazzik"]))
    A(Q("mq6_the_miners_come_home", "The Miners Come Home", GRENNA,
        "The miners are coming home, fourteen of them, to a town they've never seen, whatever happened to Gazzik. "
        "Bloodhoof needs smiths and engineers and people who can build, and they've done nothing else for three "
        "years. Walk them out of the mine and across the plains, and keep them well away from the dig. When you get "
        "here, show them the ground by the gate, because that's where the crafters' row is going. I've already told "
        "Kauth to expect fourteen more for supper.",
        [explore(CRAFTERS, "Walk the miners to Bloodhoof's crafters' row", zone=BH)],
        "Walk them quickly past Bael'dun. Nobody's going to say why, and you shouldn't ask.",
        "A forge by the gate, an engineer's bench, and the tanner's already arguing with Kauth about leather.\n\n"
        "Bloodhoof's got a crafters' row, and they've opened their doors to anyone who wants to learn. Theo's "
        "already patching the palisade. I've never heard this town so loud.",
        requires_quests=["mq6_the_ledger"], requires_any_quests=["mq6_spare_gazzik", "mq6_kill_gazzik"]))

    # ============================================================================== THE RIDGE
    A(Q("mq6_the_matriarch", "The Matriarch", KEIKO,
        "The harpies on Windfury Ridge have been taking my scouts, two so far, snatched off the plains and carried up "
        "to the aeries. Last night I dreamt about their queen, half feathers and half bones, wearing a crown of "
        "little skulls. When I woke up, the scouts at the ridge told me they'd seen her. Clear the Windfury Carrion "
        "off the ridge, and then bring The Windfury Matriarch down. My scouts deserve that much.",
        [k("Windfury Carrion", 6, zone=WE), boss("The Windfury Matriarch", WE)],
        "When she screams, everyone who casts stops casting, so hit her before she's got the chance.",
        "She's down, and the flock's scattered.\n\nOne of my scouts was still alive in the biggest aerie, and she's "
        "on her way home. The other one wasn't. I'm going to sit on the lookout for a while, if that's all right.",
        requires_quests=["mq6_west_of_the_lake"]))

    # ============================================================================== BAEL'DUN
    A(Q("mq6_baeldun", "Bael'dun", CAELITH,
        "The dwarves were digging at Bael'dun when the eclipse came, and something at the bottom of their dig is "
        "drinking power the way Velanthe's door does. The Conclave would very much like to know what it is. Halyna "
        "would very much like it sealed, which is an argument for later. Clear the Pitborn Wretches off the rim, and "
        "go down the ramp to the bottom. Tell me what you find, and don't touch it.",
        [k("Pitborn Wretch", 5, zone=WE), explore(PIT_RIM, "Reach the ramp down into Bael'dun", zone=WE)],
        "The ramp's the only way down, and the walls aren't climbable. Mind the edge.",
        "Something's beating at the bottom of that dig, slow, like a heart.\n\nThe Conclave's never seen anything "
        "like it, and neither has Halyna, which is the only thing we agree on. She'd like a word with you, about the "
        "rest of what's down there.",
        requires_quests=["mq6_west_of_the_lake"]))
    A(Q("mq6_the_thing_under_baeldun", "The Thing Under Bael'dun", HALYNA,
        "The things the demons took from the mine didn't die, and Ines's ledger tells us where they went. They went "
        "down into Bael'dun, all thirteen of them, and something's been making them into something else. The last "
        "one was Joost Vos, a geologist, who'd know exactly what that heart is if he could still talk. Whatever he is "
        "now, he can't. Go down to the bottom of the pit and end it.",
        [fight("mq6_the_thing_under_baeldun", "Go down to the bottom of Bael'dun")],
        "They'll come at you wearing what they wore in the mine. Don't let that slow you down.",
        "It's done, and Joost's lamp is out.\n\nThe heart's still beating in the rock where he stood, though. "
        "Caelith wants it, and I want it buried, and neither of us is going to give way. It's your call, because you "
        "went down there and we didn't.",
        requires_quests=["mq6_baeldun", "mq6_the_ledger"]))

    # ---- CHOICE TWO: the heart to the Conclave, or under the Liquidators' seal
    A(Q("mq6_hand_over_the_heart", "Hand Over the Heart", CAELITH,
        "That heart would hold Velanthe's door open for a century, and the door is how Bloodhoof eats. Give it to the "
        "Conclave, and the Grand Magister sends a quartermaster to Eclipsed Taurajo, with formulae nobody else on "
        "your planet sells. The door will burn brighter than you've ever seen it. Halyna says it'll draw more of "
        "what came out of Bael'dun, and she isn't wrong. Bring the heart to the door, and let's find out together.",
        [explore(PIT_FLOOR, "Cut the heart out of the rock at the bottom of Bael'dun", zone=WE),
         explore(DOOR_PAD, "Set the heart in Velanthe's door", zone=BH)],
        "Carry it in both hands. It's warmer than you'd think, and it doesn't like being held.",
        "Look at the door. I don't think it's ever burned like that.\n\nThe Conclave's quartermaster is in "
        "Eclipsed Taurajo already, by the Grand Magister's camp. Whatever comes through that door now, we'll be "
        "ready for it, and I'm grateful.",
        requires_quests=["mq6_the_thing_under_baeldun"], excludes_quests=["mq6_bury_the_heart"]))
    A(Q("mq6_bury_the_heart", "Bury the Heart", HALYNA,
        "That heart's a rupture with a pulse, and I've buried ruptures before. Help me seal it where it lies, the way "
        "Sasha would have, with stakes round the rim and the pit closed over. Mykola Hrytsenko's crew will set up in Bloodhoof "
        "with wards and potions and Sasha's enchanting notes, for anyone who stands near a rift. Caelith will sulk. "
        "Let him, because the dead out there will have one less thing to rise for.",
        [explore(PIT_FLOOR, "Drive the first seal stake at the bottom of Bael'dun", zone=WE),
         explore(PIT_RIM, "Help the crew ring the rim with stakes", zone=WE)],
        "Mykola drives the stakes, and you hold them straight. That's the whole job.",
        "It's sealed, and the stakes are holding.\n\nMykola's crew is setting up by the totem in Bloodhoof, and "
        "they'll sell to anyone who's going near a rift. Sasha would have been proud of you.",
        requires_quests=["mq6_the_thing_under_baeldun"], excludes_quests=["mq6_hand_over_the_heart"]))

    # ============================================================================== A FULL TOWN
    A(Q("mq6_a_full_town", "A Full Town", TORVAH,
        "Walk the palisade with me. The miners have patched every post of it, and there's a bank in the hall now, "
        "and the market's selling things I haven't seen since before. Sinaya's in Neyani's room most evenings, and I "
        "walk the long way round so I don't pass it. Every pocket we could reach is home. Sit on the wall with me, "
        "and tell me what you saw out west.",
        [dialogue("the_wall", "sinaya", "north")],
        "Sit on the north side, where you can see the bluffs. I've been looking at them for a week.",
        "That's the west done, and Bloodhoof's full.\n\nThere's nowhere left in Mulgore to bring anyone home from, "
        "except the bluffs. The road north is the only one left, and I'll walk it with you when you're ready.",
        requires_quests=["mq6_neyanis_room", "mq6_the_matriarch", "mq6_kodo_rock", "mq6_the_ravaged_caravan",
                         "mq6_the_miners_come_home"],
        requires_any_quests=["mq6_hand_over_the_heart", "mq6_bury_the_heart"]))
    return out
