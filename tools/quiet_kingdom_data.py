"""
The Quiet Kingdom (12-16), between Silverpine and Tirisfal: everybody who's dead in it, and the few who aren't. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_quiet_kingdom.py and _deeps.py, the fights are combat/encounters/quiet_kingdom.py, and the plan is docs/quiet_kingdom_brief.md.

THE STORY. King Osmund the Brief reigned for nine days, a very long time ago, and nobody remembers him. But the dead of his kingdom do. When the world was put
together wrong they woke up, and they did what they'd have done in life: they came to see the king, and they formed a queue. It's three hundred years of people and it
hasn't moved, because the funeral company that buried him never went home. They've put an actor on the throne, and they charge for the wait. The real king's in the
queue. He joined it to find out what it was for, and he didn't like to push in.
"""
from tools import handbuilt_home_quiet_kingdom as QK
from tools.build_durotar_quests import fetch, kill
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, explore as _explore

KEY, PREFIX = "quiet_kingdom", "qk"
LAND, FUNERAL, VAULT = "The Quiet Kingdom", "The King's Second Funeral", "The Paupers' Vault"
U, F_, V_ = "quiet_kingdom", "kings_second_funeral", "paupers_vault"
PARENT, DEEPS = LAND, "handbuilt_home_quiet_kingdom_deeps"
OPEN = {LAND: "handbuilt_home_quiet_kingdom"}
ZONE_LEVELS = {LAND: [12, 16], FUNERAL: [14, 17], VAULT: [13, 15]}
QUEST_MAPS = {}
REWARD_START = 23


def _m(template, lo, hi, sprite, shape, school, names, where=LAND, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    "Queue Jumper": _m("undead_warrior", 12, 14, "skeleton_warrior_2", "warrior", "physical", ["Elbow", "Coming Through", "Didn't See You There"]),
    "Loose Page of the Guest List": _m("undead_caster", 12, 14, "cs_ring_spectre", "caster", "arcane", ["Paper Cut", "You're Not on Here", "Struck Off"]),
    "Restless Pauper": _m("undead_warrior", 12, 14, "zombie_3", "warrior", "physical", ["Bony Fist", "Shove Over", "Never Had a Coffin"]),
    "Three to a Grave": _m("undead_warrior", 13, 15, "ghoul_2", "bruiser", "shadow", ["All Together", "Whose Arm Is That", "Tangled Up"]),
    "Weeping Statue": _m("elemental_bruiser", 13, 15, "scholo_boss_gargoyle", "bruiser", "physical", ["Stone Slap", "Falls on You", "Heavy Heart"]),
    "Salt-Tear Wisp": _m("elemental_caster", 12, 15, "cs_vapour_wraith", "caster", "frost", ["Damp Hand", "Big Cry", "Runny Nose"]),
    "Hearse Horse": _m("beast_large", 13, 15, "pl_skeletal_warhorse", "bruiser", "physical", ["Iron Shoe", "Bolts", "Kicked Flat"]),
    "Night Groom": _m("undead_warrior", 13, 16, "dw_spectral_stablehand", "warrior", "shadow", ["Pitchfork", "Mind the Back End", "Straw Down Your Neck"]),
    "Court Crow": _m("beast_fast", 13, 16, "dw_many_eyed_crow", "beast", "physical", ["Peck", "Straight for the Eyes", "Pecked Raw"]),
    "Mourning-Moth": _m("beast_fast", 13, 16, "cs_lantern_moth", "beast", "nature", ["Black Wings", "Ate Your Sleeve", "Itching Dust"]),
    "Funeral Tout": _m("humanoid_rogue", 14, 16, "scholo_boss_alchemist", "warrior", "physical", ["Hard Sell", "Sign Here", "Only the Best for Him"]),
    # ---------------------------------------------------------------- rares
    "Number One in the Queue": _m("undead_caster", 14, 14, "wraith_pale", "rare", "shadow", ["I Was Here First", "Stands on Your Foot", "Not Moving", "Three Hundred Years, and You Turn Up"], mult=1.7),
    "Old Never-Been-Ridden": _m("beast_large", 15, 15, "strat_deathcharger", "rare", "fire", ["Hot Hoof", "Over the Fence", "Thrown", "Nobody's Managed It Yet"], mult=1.7),
    "Archduke of Crows": _m("beast_fast", 16, 16, "dw_rare_crow_king", "rare", "physical", ["Royal Beak", "The Whole Court at Once", "Pinned by the Cloak", "He's Got a Crown on, but It's Not His"], mult=1.7),
    "Aunt Drusilla, Who Was Left Nothing": _m("undead_caster", 14, 14, "scholo_boss_noble_lady", "rare", "shadow", ["Handbag", "After All I Did for Him", "A Few Words", "She's Contesting It"], mult=1.7),
    # ---------------------------------------------------------------- the King's Second Funeral
    "Pallbearer, Fourth Class": _m("undead_warrior", 14, 17, "zombie_5", "bruiser", "physical", ["Dropped a Corner", "One, Two, Lift", "Under It"], FUNERAL),
    "Hired Mourner": _m("undead_caster", 14, 17, "banshee", "caster", "shadow", ["Wail", "Louder Wail", "Set You Off as Well"], FUNERAL),
    "Footman of the Late King": _m("undead_warrior", 14, 17, "skeleton_warrior_1", "warrior", "physical", ["Halberd", "No Hats in Here", "Stands to Attention"], FUNERAL),
    "Relative Nobody Invited": _m("undead_warrior", 14, 17, "zombie_1", "warrior", "physical", ["Big Hug", "How Did You Know Him", "Straight to the Buffet"], FUNERAL),
    "Cold Cut": _m("undead_warrior", 15, 15, "ghoul_gaunt", "beast", "physical", ["Greasy Hand", "Off the Bone", "Turned a Bit"], FUNERAL),
    "Gentleman in the Front Row": _m("undead_caster", 17, 17, "spectre_1", "caster", "shadow", ["Boo", "Rotten Fruit", "Get Off"], FUNERAL),
    "The Herald of Nobody in Particular": _m("undead_warrior", 14, 14, "dm_noble_host", "boss", "physical", ["Staff on the Floor", "Name and Business", "Raises His Voice"], FUNERAL, 2.4),
    "Mother Suet, Who Does the Ham": _m("undead_warrior", 15, 15, "strat_boss_flesh_golem", "boss", "physical", ["Carving Knife", "A Bit on the Turn", "Seconds"], FUNERAL, 2.4),
    "Old Bell-Rope": _m("undead_warrior", 15, 15, "strat_boss_ghoul_runt", "boss", "physical", ["Swings Round", "Ringing in Your Ears", "Can't Hear You"], FUNERAL, 2.4),
    "The Weeping Committee": _m("undead_caster", 16, 16, "scholo_boss_ghost_lady", "boss", "frost", ["Wet Handkerchief", "Chest Cold", "Paid by the Hour"], FUNERAL, 2.4),
    "The Stand-In": _m("undead_caster", 17, 17, "strat_boss_baron", "boss", "shadow", ["Stage Sword", "Real Sword", "Forgets Himself"], FUNERAL, 2.7),
    "The First Funeral": _m("undead_warrior", 17, 17, "pl_boss_bone_colossus", "boss", "shadow", ["Everybody Who Came", "Under the Flowers", "Gets Up Again"], FUNERAL, 2.5),
    # ---------------------------------------------------------------- the Paupers' Vault
    "Tenant in Arrears": _m("undead_warrior", 13, 15, "zombie_4", "warrior", "physical", ["Bed Slat", "Get Your Own Bunk", "No Sleep in Ninety Years"], VAULT),
    "Bed-Bug of Unusual Size": _m("beast_fast", 13, 15, "ob_bonegnasher", "beast", "nature", ["Nip", "In the Blankets", "Comes Up in a Lump"], VAULT),
    "The Landlord of the Cheap Seats": _m("humanoid_warrior", 15, 15, "sc_boss_crowbar_dunn", "boss", "physical", ["Crowbar", "Late Fee", "Puts the Rent Up"], VAULT, 2.4),
}
HEAVY = {"The Herald of Nobody in Particular": "Announces You", "Mother Suet, Who Does the Ham": "Whole Leg of It", "Old Bell-Rope": "Feet First", "The Weeping Committee": "All Together Now",
         "The Stand-In": "Big Finish", "The First Funeral": "Lid", "The Landlord of the Cheap Seats": "Eviction"}
HEROIC_ONLY = ("The First Funeral",)
TABLES = {LAND: {"open_zone": {"Queue Jumper": 4, "Loose Page of the Guest List": 3, "Salt-Tear Wisp": 2}, "subzones": {
    "The Back of the Queue": {"Queue Jumper": 5, "Loose Page of the Guest List": 3}, "The Front of the Queue": {"Funeral Tout": 5, "Queue Jumper": 3, "Number One in the Queue": 0}, "Kingswake": None,
    "The Long Wait": {"Queue Jumper": 4, "Loose Page of the Guest List": 4, "Aunt Drusilla, Who Was Left Nothing": 0}, "The Short Wait": {"Funeral Tout": 3, "Queue Jumper": 4},
    "The Cheap Seats": {"Restless Pauper": 5, "Three to a Grave": 3}, "The Weeping Garden": {"Weeping Statue": 4, "Salt-Tear Wisp": 4},
    "The King's Door": {"Funeral Tout": 5, "Loose Page of the Guest List": 3}, "The Last Stables": {"Hearse Horse": 4, "Night Groom": 4, "Old Never-Been-Ridden": 0},
    "The Crow Court": {"Court Crow": 5, "Mourning-Moth": 4, "Archduke of Crows": 0}}}}
NODES = {"quiet_kingdom": {"slots": 20, "active_percent": 0.45, "table": {"ore_tin": 4, "ore_copper": 2, "ore_weakstone": 1, "ore_rough_iron": 2, "herb_mageroyal": 3, "herb_bruiseweed": 3, "herb_earthroot": 2, "wood_ashwood": 2},
                           "fishing": {"slots": 4, "active_percent": 0.7, "table": {"fish_loch_frenzy": 3, "fish_sagefish": 3, "fish_bristle_whisker_catfish": 2}}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Number One in the Queue": [("Ticket Number One", "off_hand", "of the Invoker", None, I), ("Boots With the Best View", "feet", "of the Defender", _a("plate"), S),
                                ("Three-Hundred-Year Cloak", "back", "of the Owl", _a("cloth"), I), ("Patience Worn Thin", "ring", "of the Prophet", None, H)],
    "Old Never-Been-Ridden": [("Bridle She Bit Through", "waist", "of the Hunt", _a("mail"), A), ("Hoof-Struck Hammer", "main_hand", "of the Physician", _w("mace_1h"), H),
                              ("Thrown Rider's Leggings", "legs", "of the Tiger", _a("leather"), A), ("Horse-Brass Pendant", "neck", "of the Champion", None, S)],
    "Archduke of Crows": [("Crow-Feather Mantle", "shoulder", "of the Monkey", _a("leather"), A), ("Archducal Beak", "main_hand", "of the Tiger", _w("dagger"), A),
                          ("Shiny Thing He Was Fond Of", "ring", "of the Invoker", None, I), ("Hood of the Whole Court", "head", "of the Sorcerer", _a("cloth"), I)],
    "Aunt Drusilla, Who Was Left Nothing": [("Drusilla's Handbag", "off_hand", "of the Restorer", None, H), ("Hatpin Meant for Somebody", "main_hand", "of the Monkey", _w("dagger"), A),
                                            ("Mourning Gloves, Unpaid For", "hands", "of the Prophet", _a("cloth"), H), ("Brooch He Promised Her", "neck", "of the Eagle", None, X)],
    "The Herald of Nobody in Particular": [("Herald's Long Staff", "two_hand", "of the Owl", _w("staff"), I), ("Tabard-Lined Hauberk", "chest", "of the Hunt", _a("mail"), A),
                                           ("White Gloves of Announcing", "hands", "of the Restorer", _a("cloth"), H), ("Floor-Thumper's Greaves", "feet", "of the Champion", _a("plate"), S)],
    "Mother Suet, Who Does the Ham": [("Suet's Carving Knife", "main_hand", "of the Tiger", _w("dagger"), A), ("Ham-Bone Cudgel", "two_hand", "of the Champion", _w("mace_2h"), S),
                                      ("Apron That Stands Up by Itself", "chest", "of the Defender", _a("plate"), S), ("Napkin-Ring", "ring", "of the Restorer", None, H)],
    "Old Bell-Rope": [("Bell-Rope Belt", "waist", "of the Monkey", _a("leather"), A), ("Clapper of the Little Bell", "main_hand", "of the Owl", _w("mace_1h"), Y),
                      ("Earplugs, Too Late", "head", "of the Restorer", _a("leather"), H), ("Ringer's Wraps", "wrist", "of the Owl", _a("cloth"), I)],
    "The Weeping Committee": [("Handkerchief of the Committee", "back", "of the Prophet", _a("cloth"), H), ("Tear-Stained Wand", "ranged", "of the Invoker", _w("wand"), I),
                              ("Black-Edged Leggings", "legs", "of the Sorcerer", _a("cloth"), I), ("Shoulder to Cry On", "shoulder", "of the Eagle", _a("mail"), X)],
    "The Stand-In": [("Sword That Wasn't Wood", "two_hand", "of the Champion", _w("sword_2h"), S), ("Breastplate From the Dressing-Up Box", "chest", "of the Eagle", _a("plate"), X),
                       ("Prompter's Tome", "off_hand", "of the Prophet", _w("tome"), H), ("Bow for the Curtain Call", "ranged", "of the Hunt", _w("bow"), A)],
    "The First Funeral": [("Shield Made of the Lid", "off_hand", "of the Defender", _w("shield"), S), ("Spade That Did the Digging", "two_hand", "of the Tiger", _w("polearm"), A),
                          ("Lilies That Won't Wilt", "neck", "of the Restorer", None, H), ("First Mourner's Robe", "chest", "of the Sorcerer", _a("cloth"), I)],
    "The Landlord of the Cheap Seats": [("Landlord's Crowbar", "main_hand", "of the Champion", _w("mace_1h"), S), ("Rent-Book Bracers", "wrist", "of the Hunt", _a("mail"), A),
                                        ("Nightshirt of the Top Bunk", "chest", "of the Restorer", _a("cloth"), H), ("Ring of a Hundred Keys", "ring", "of the Tiger", None, A)],
}
LORE = {
    FUNERAL: "King Osmund the Brief reigned for nine days, and he had a lovely funeral. The people who ran it were hired by the day, so they never finished. They've got an actor on the throne now, and three hundred years of people waiting outside to see him.",
    VAULT: "It's where they put the people who couldn't pay. They still can't, and the Landlord's put the rent up.",
    "The Herald of Nobody in Particular": "He's announced everybody who's come through that door for three hundred years, and he's never got one of the names right. Once he's told you to sit down, you'll find that you're sitting down.",
    "Mother Suet, Who Does the Ham": "She does the ham for every funeral. It's the same ham. It's been out for three hundred years, and it's started to have opinions, and when it gets up off the plate it takes her side.",
    "Old Bell-Rope": "He was told to ring it until somebody said to stop. He's gone quite deaf, so somebody may have.",
    "The Weeping Committee": "There are four of them, or there might be five, and they've been crying in shifts for so long that they've run together. If one of them sets you off then you'll set off whoever's next to you.",
    "The Stand-In": "He was only meant to do the one evening. He's got the crown and he's got the voice, and he's learnt nearly all of the words. The sword that he waves about is made of wood, and the other one isn't.",
    "The First Funeral": "They had the first one in the rain, and nine people came. They've put everything from it in the west aisle under a sheet. It's still sorry that it went so badly, and it would like to have another go.",
    "The Landlord of the Cheap Seats": "He's not dead. He heard that there were people lying about for nothing, and he couldn't bear it. If you can't pay then he'll take it out of whoever's looking the most poorly.",
}
TOWN = dict(
    map=QK, inn="qk_innkeeper", trainers={"qk_verger": ["tailoring", "enchanting"], "qk_groom": ["leatherworking", "skinning"]},
    box=("mailbox_qk_innkeeper", (109, 127), "assets/tiles/market/props/mailbox_orc.png", "This is Kingswake's mailbox. It's got a black ribbon on it, and it's mostly full of people being sorry for somebody's loss."),
    vendors={
        "qk_innkeeper": ("Innkeeper Dorrity Vane", "human", "female", 47, "down", 14, False, ["meal_trailbread", "drink_barley_beer", "spiced_wine", "mushroom_broth", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                         "It's a wake. My great-great-grandmother opened a barrel for it, and she said that we'd stop when the first person went home. Nobody's liked to be the first. I can bind your hearth here if you're stopping, and you'll find that you are."),
        "qk_shop": ("Crispin Mothersole", "human", "male", 49, "down", 14, False, ["healing_potion_standard", "mana_potion_standard", "clasped_traveling_bag", "buckled_saddlebag", "beast_lure", "parchment", "vial_empty"],
                    "I sell to the queue. They can't eat it, and they can't drink it, and they can't pick it up, and they do like to be asked. I've had a lady looking at that cheese since I was a boy."),
        "qk_smith": ("Coffin-Smith Aldous Hinge", "dwarf", "male", 21, "left", 15, True, ["whetstone", "flux_weak", "coal"],
                     "I do handles, mostly. There's an art to a good handle. You only get the one go, and nobody ever writes to say that it was comfy."),
    },
    people={
        "qk_toast": ("Fergus the Last Toast", "human", "male", 51, "up", "To the king! I've been trying to finish this speech since I was nineteen. I get as far as what he was like, and then I've got to go and ask somebody."),
        "qk_warden": ("Queue-Warden Hesper Lisle", "forsaken", "female", 23, "right", "The back's here. It's always been here, it only gets further away from the front. If you're in it, stand behind him. If you're not in it, then keep to the road and don't let on that you're not."),
        "qk_king": ("A Man in the Queue", "human", "male", 53, "right", "Would you like to go in front of me? Please do, I'm in no hurry. I've been here for a while, and I've met some lovely people. Do you know what it's for? I thought I'd better join it and see."),
        "qk_place": ("Elspeth, Who Holds Your Place", "forsaken", "female", 24, "up", "I'll hold it for a copper. I'm holding four hundred and nine places at the moment, and I've never lost one. The trick's to breathe out."),
        "qk_pusher": ("Barnaby Crake", "human", "male", 55, "down", "I'm not pushing in. I'm only standing here, near it, and if it moved then I might move as well. I've got a bad leg."),
        "qk_front": ("Usher Pinnock", "forsaken", "male", 22, "left", "The front's here. There's a door up there, and there's a king behind it, and they let one in every ninety years or so. It's meant to be more. I've written to them about it."),
        "qk_mourner": ("Sister Amity Rook", "human", "female", 57, "up", "They were hired to cry, those ladies, and they were very good. They'd do you a tear for a copper, or a sob for three. They've been at it so long now that the stone ones have caught it."),
        "qk_groom": ("Head Groom Tobias Ley", "human", "male", 59, "down", "There were forty horses, all black, and they pulled him up that hill at a walk, and it was raining. I've got my grandfather's brush. They still like to be brushed. You've got to be a bit careful round the ribs."),
        "qk_crowman": ("Crowkeeper Wat", "human", "male", 61, "up", "They hold court on a Thursday. One of them stands in the middle and the rest go round and shout. If they find for you then you get a button."),
        "qk_digger": ("Gravedigger Nell Tamsin", "human", "female", 60, "left", "I dug for the paupers. There's no stone, and there's no name, but I always knew who I'd put where. That's Joan, and that's Joan's husband, and that's a fellow who was only visiting."),
        "qk_verger": ("Verger Silas Thorne", "human", "male", 63, "down", "You can't go in there, there's a funeral on, and it's still the same one. I was told to stand here and keep it quiet, and between you and me I think that something's gone wrong with the arrangements."),
        "qk_cook": ("Pieman Jem Ruddock", "human", "male", 64, "right", "I've done the baking for this wake for thirty years, and I took over from my dad. I've got one good black suit and it's all pastry down the front."),
        "qk_widow": ("Lady Maude Osgrave", "forsaken", "female", 25, "left", "I was to have married him, on the Saturday. He died on the Thursday. I've waited down here with everybody else since, and I haven't told a soul who I am. They'd only fuss, and they'd make me go to the front."),
        "qk_piper": ("Piper Lachlan Moss", "human", "male", 58, "down", "I know the one tune, and it's a sad one. If I play it fast then they dance to it, and I don't think that they've noticed."),
    })

INN, SHOP, SMITH, TOAST, WARDEN, KING, PLACE, PUSHER, USHER, AMITY, GROOM, CROW, NELL, VERGER, JEM, MAUDE, PIPER = (
    "qk_innkeeper", "qk_shop", "qk_smith", "qk_toast", "qk_warden", "qk_king", "qk_place", "qk_pusher", "qk_front", "qk_mourner", "qk_groom", "qk_crowman", "qk_digger", "qk_verger", "qk_cook", "qk_widow", "qk_piper")
HUB_GIVERS = {INN, SHOP, SMITH, TOAST, JEM, MAUDE, PIPER, "brill_gravedigger", "sepulcher_gravestone_reader"}
FACTIONS = {}
DEFAULT_FACTION = "the_forsaken"
STARTER_DROPS = {"Funeral Tout": [("qkq_invoice", "Unpaid Invoice", "It's for one funeral, second hand. It's made out to 'His Majesty', and it's got three hundred years of late fees on it.", 0.25)]}
STARTER_IDS = {"qkq_invoice": "qk_second_hand"}
FETCH_DROPS = {
    "Queue Jumper": [("qkq_ticket", "Somebody Else's Ticket", "A bit of card with a number on it. It's been snatched, and there's a thumb still holding on to the corner.")],
    "Loose Page of the Guest List": [("qkq_page", "Page of the Guest List", "It's all names, in a lovely hand, and there's a little tick by every one of them who came.")],
    "Restless Pauper": [("qkq_peg", "Wooden Grave Peg", "It's a peg with a notch in it. Nell cut a different notch for everybody.")],
    "Salt-Tear Wisp": [("qkq_tear", "Tear, Slightly Used", "It's round, and cold, and it was cried by a professional.")],
    "Hearse Horse": [("qkq_plume", "Black Plume", "It's a black ostrich feather off the top of a horse. It nods when you walk.")],
    "Court Crow": [("qkq_button", "Button Awarded by a Crow", "It's brass. It was given as evidence, and then it was stolen, and then it was given as evidence again.")],
    "Mourning-Moth": [("qkq_black_silk", "Moth-Black Silk", "It's the blackest thing that you've ever seen. It looks like a hole in your hand.")],
    "Pallbearer, Fourth Class": [("qkq_handle", "Coffin Handle", "It's been dropped so many times that it's gone flat on one side.")],
    "Tenant in Arrears": [("qkq_rent", "Rent Money", "It's two buttons, a tooth and a farthing, wrapped up in a bit of blanket.")],
}
CALLED = {}


def k(target, n, zone=U):
    return kill(target, n, zone=zone)


def ex(x, y, label, radius=5, zone=U):
    return _explore(x, y, label, zone=zone, radius=radius)


QUESTS = [
    # ================================================================ the ways in
    Q("qk_there_is_a_queue", "There's a Queue", "brill_gravedigger", "Gravedigger's", 12, 14,
      "I've buried most of the people round here, and some of them more than once, and I know when there's one missing. Last month there were eleven missing. I followed the footprints. They go down to the lake shore in the east, and there's a lychgate standing there with nothing on either side of it, and they go in at the gate and they don't come out. They weren't dragged. They were walking one "
      "behind the other, and somebody had stopped to wipe his feet. Would you go through and see what they're all after?",
      [deliver("qkq_hollis_list", "Take Hollis's list of missing dead through the lychgate in the north of Eastern Tirisfal, to Usher Pinnock")],
      "If you find Mister Tully, tell him that he's left his hat.",
      "Eleven from Brill? Let me see. Yes, they're here, they're in the four thousands. They've got a very nice spot by a wall.\n\nThey're not lost, you know. They're waiting to see the king. I'd ask you to join the end like everybody else, but I can see that you're breathing.",
      U, turn_in_npc_id=USHER, grant_items=carry("qkq_hollis_list", "Hollis's List", "It's eleven names in pencil. One of them says 'and his hat'."), nxt="qk_the_other_end"),
    Q("qk_a_king_we_missed", "A King We Missed", "sepulcher_gravestone_reader", "Stone-Reader's", 12, 14,
      "I read gravestones, and I've read every one between here and the sea. Two nights ago I turned over a doorstep. It'd been face down, and people had been wiping their boots on the back of it. It says, 'Osmund, King for Nine Days, Who Meant Well.' I've never heard of him, and I've heard of everybody. There's a lychgate up in the woods to the north that wasn't there in the summer, and there's candlelight on the other side of it. "
      "I think that there's a king we missed. I'm too old to go and say sorry to him, so would you take this rubbing?",
      [deliver("qkq_rubbing", "Take the rubbing through the lychgate in the north of Silverpine, to Queue-Warden Hesper Lisle")],
      "Don't fold it. It's the only proof we've got that he meant well.",
      "'Who Meant Well.' Would you look at that! That's him, that's Osmund the Brief.\n\nDo you see all of them? They came for him. Every soul who was ever alive in his nine days has come to see him, and he's behind that door, and the queue hasn't moved since I died.",
      U, turn_in_npc_id=WARDEN, grant_items=carry("qkq_rubbing", "Rubbing of a Gravestone", "It's charcoal on paper: 'Osmund, King for Nine Days, Who Meant Well.'"), nxt="qk_the_other_end"),
    # ================================================================ the king's chain
    Q("qk_the_other_end", "The Other End", WARDEN, "Queue-Warden's", 12, 14,
      "I keep this end, and Usher Pinnock keeps the other, and we've never met. We send notes. It takes about a week, because everybody has to pass it along and they all like to read it. His last one said, 'Something's wrong at the front.' That's all, and somebody had drawn a cat on it. You've got legs. Walk the length of it for me, would you, and keep the jumpers off as you go. A Queue Jumper won't listen to me. I've got a rope, and I've got a "
      "very firm voice, and I've been dead for a hundred and sixty years.",
      [ex(186, 113, "Walk the queue to the other end, and find Usher Pinnock", 6), k("Queue Jumper", 6)],
      "Say 'excuse me'. They're dead, they're not deaf.",
      "Hesper sent you? What's she like? No, don't tell me, I'd rather wonder.\n\nI'll tell you what's wrong. I've stood at this door for three hundred years, and I've seen the king, and he's got a different nose from the one on the coins.",
      U, turn_in_npc_id=USHER, nxt="qk_a_different_nose"),
    Q("qk_a_different_nose", "A Different Nose", USHER, "Usher's", 13, 15,
      "I'm not a clever man, but I know a nose. So I started to write down what else was wrong. The mourners get paid. The crown's paper. And there's a sort of person going up and down the queue now, a Funeral Tout, and he'll sell you a better place, and a wreath, and a go on the bell. Who pays for that? Who's it paid to? Go up the avenue to the King's Door and see who's about. "
      "If you can lay your hands on the guest list, that's the thing. The real one's got everybody on it who was ever invited, and it blew away in the wind.",
      [k("Funeral Tout", 6), fetch("qkq_page", 5)],
      "The pages have been loose for so long that they've got a bit wild. Hold on to them with both hands.",
      "These are the ones. Look at that lovely writing.\n\nAnd look here. It's the first name on the first page. 'His Majesty, Osmund.' There's no tick. He never came! We've had a funeral for three hundred years, and the king never turned up to it.",
      U, nxt="qk_after_you"),
    Q("qk_after_you", "After You", USHER, "Patient", 13, 15,
      "If he isn't in there, then he's out here. I've been thinking about it. What would you do, if you woke up dead, and there was a great long line of people, and nobody could tell you what it was for? You'd join it. If you were the sort of man who meant well, then you'd go right to the back and you'd let people in front of you. There's somebody in the Long Wait who's been in the same spot for as long as I've had the job. Go and have a look at his nose.",
      [ex(62, 125, "Find the man in the Long Wait who keeps on letting people go in front of him", 5)],
      "Here's a coin. Hold it up next to him, and don't make it obvious.",
      "Is that me? They've made it look very straight. It was always a bit to the left.\n\nOh, now I see. Is it all of these people? But I was only there for nine days. I signed two things, and one of them was about geese. What on earth do they want to see me for?",
      U, turn_in_npc_id=KING, nxt="qk_what_they_came_for", grant_items=carry("qkq_coin", "Coin With a Nose on It", "It's worn nearly smooth, except for the nose.")),
    Q("qk_what_they_came_for", "What They Came For", KING, "Osmund's", 13, 15,
      "Please don't tell anybody. They've waited so long, and I'm not much to look at. But I should like to know what they came to say, before it's time to go up there. Would you ask some of them for me? You needn't bother the ones who are resting. There's an old gravedigger in the Cheap Seats who'd know what the poor people wanted, because nobody else ever asked them. And there's a lady called Amity, who's good with sad people. "
      "I'd go myself, but I'd lose my place.",
      [ex(32, 70, "Ask Gravedigger Nell what the paupers came for", 5), ex(64, 56, "Ask Sister Amity what the sad ones came for", 5)],
      "If it's about the geese, then I'm very sorry about the geese.",
      "What did they say?\n\n'He let us off the hearth tax.' I did do that! It was the other thing I signed. I'd forgotten about that, and it was only for the one winter. They were warm for one winter, and they came all of this way to say so.\n\nThen I'd better go up. I can't have them thanking the wrong man.",
      U, nxt="qk_the_understudy"),
    Q("qk_the_understudy", "The Stand-In", KING, "Nine-Day", 14, 16,
      "I've got nothing to give you, I'm afraid. It all went to a cousin. But there's an actor sitting on my chair in there, and a committee crying over somebody they never met, and I think it's got to stop now, for everyone's sake and for his. I don't believe that he's a bad man. I think he was given a part, and nobody came to tell him that the play was over. Go through the King's Second Funeral, with some friends. Send the Weeping Committee home, and tell The Stand-In that he can take his bow.",
      [boss("The Weeping Committee", F_), boss("The Stand-In", F_)],
      "Be kind about it, if he'll let you. He's been doing me for three hundred years, and I only managed nine days.",
      "So it's quiet in there? It's properly quiet? Then I'll go up.\n\nNo, I'm not going in. I've thought about it, and I'm going to start here, with this gentleman, and I'm going to say hello, and then I'll do the lady behind him. I'll go down the whole line. It'll take me years. Isn't that wonderful?",
      U, elite=True, nxt="qk_on_the_saturday"),
    Q("qk_on_the_saturday", "On the Saturday", KING, "Betrothed", 14, 16,
      "There's one thing more, and I'm a bit shy about it. I was going to be married, on the Saturday. Her name was Maude. She had a laugh like a gate. I've looked for her all down this line, as far as I could see without leaving it, and she isn't here, so I expect that she had a long life with somebody else, and I hope that she did. But if you should ever hear of her, would you give her this? I'd been keeping it in my shoe.",
      [deliver("qkq_ring", "Give the king's ring to Lady Maude, who's in Kingswake")],
      "She'll have been an old lady when she died. She'll have had stories.",
      "You mean that he's here? He's been in the queue?\n\nI've been sitting thirty yards from him for three hundred years, because I didn't like to push in, and he's been standing there because he didn't like to push in. Oh, that's us! That's us all over. Help me up. No, I can run. You watch me.",
      U, turn_in_npc_id=MAUDE, grant_items=carry("qkq_ring", "Ring Out of a King's Shoe", "It's a thin gold ring, and it's bent to the shape of a foot.")),
    Q("qk_second_hand", "One Funeral, Second Hand", "item:qkq_invoice", "Invoiced", 14, 16,
      "It's an invoice for a funeral. It's got mourners on it by the hour, and a ham, and three hundred years of late fees, and it's addressed to the king. Nobody's paid it, and somebody's still adding to it. Verger Silas Thorne stands at the King's Door, and he said that something had gone wrong with the arrangements.",
      [deliver("qkq_invoice", "Show the invoice to Verger Silas Thorne, by the King's Door")],
      "The sum at the bottom's got a great many noughts on it, and it doesn't look as if anyone's checked it.",
      "It's all the one ham! They've charged him for the same ham every day for three hundred years!\n\nI've been standing here telling people to hush, and I was hushing them for this. I'm going to go and sit down. I've not sat down since I was a boy.",
      U, turn_in_npc_id=VERGER),
    # ================================================================ Kingswake
    Q("qk_the_first_to_leave", "The First to Leave", INN, "Wake-Keeper's", 13, 15,
      "I'd like to go to bed. I'd like it more than anything in the world. But the wake goes on until the first guest goes home, and nobody will, because then they'd be the one who went first. I've had an idea, though. If I ran out of mugs then they'd have to stop. The trouble's those crows. They steal the mugs, and then they feel bad, and they bring them back! I need the birds to stop being so honest. Go up to the Crow Court and thin out the Court Crows a bit.",
      [k("Court Crow", 7), fetch("qkq_button", 3)],
      "If one of them gives you a button then keep it. It means that you've won.",
      "You've got three buttons! You've done better than the last magistrate we had.\n\nI've got eleven mugs left, I've counted them, and there's forty of them out there, so it won't be long, and then I'm going to lie down, and I'm going to do it with my boots on.",
      U),
    Q("qk_what_was_he_like", "What Was He Like?", TOAST, "Toastmaster's", 12, 14,
      "I've got the start. 'Friends, we're here to remember a king.' It's strong, isn't it? And then I've got to say something about him, and I've had nothing for forty years. There must be somebody who knew him. They're all out there in the queue, but they've been robbed of their tickets by those Queue Jumpers, and they won't talk about anything else. Get them their tickets back. Then I'll go down the line and I'll ask them what he was like.",
      [fetch("qkq_ticket", 7)],
      "Give them back in the right order, or there'll be words.",
      "I've asked nineteen of them! Do you know what they said? He gave up his seat for a lady with a pig.\n\nThat's it, that's the speech. 'Friends, we're here to remember a king, and he gave up his seat for a lady with a pig.' I'm going to need a bigger mug.",
      U),
    Q("qk_a_bit_of_crust", "A Bit of Crust", JEM, "Pieman's", 12, 14,
      "It wants salt. I've baked for this wake every day for thirty years, and I'll tell you a trade secret. It isn't the filling, it's the salt. There's no sea for miles, but there's a garden up there where they've been crying since before my grandad was born, and you'll never taste anything like it. It's clean, you know. It's just sad. Fetch me some of those tears off the Salt-Tear Wisps, and I'll do you a pie that'll break your heart.",
      [fetch("qkq_tear", 6)],
      "Try not to think about it, and don't tell the lady by the window.",
      "There, look at the size of that one. She must have really liked him.\n\nA pinch, and no more than a pinch, or they all start telling you about their mothers. Here you are, and there's a hot one in the bag for the road.",
      U),
    Q("qk_a_good_handle", "A Good Handle", SMITH, "Coffin-Maker's", 14, 16,
      "Those are my handles that they're using in there, and they're dropping them! I can hear it from here. I made those for the first funeral, or my great-great-grandad did, and they were good for one trip up a hill with six men. They've been up and down it every day since. Those bearers are all Fourth Class, too. They only had to pass a test that they'd got two hands, and I've met one who hadn't. Go into the funeral and get my handles back off every Pallbearer, Fourth Class that you see.",
      [fetch("qkq_handle", 6)],
      "If there's anybody on the other end, then ask them to put it down gently.",
      "Would you look at that? It's gone flat all down the one side.\n\nI can beat that out. I'll put them by for somebody who'll only want them the once. That's all that I've ever asked of anybody.",
      F_),
    Q("qk_her_best_black", "Her Best Black", MAUDE, "Lady's", 13, 15,
      "I've worn the same black dress since that Thursday. It was a good one, and I don't complain, but I've sat in it for three hundred years and there's more air than dress. If I should ever have to stand up and be looked at, I'd like to be decent. There's a kind of moth up in the Crow Court that eats mourning clothes, and nothing else. A Mourning-Moth's silk is all that ever went into it. It's the blackest black there is, and I'd like enough for the sleeves.",
      [fetch("qkq_black_silk", 6)],
      "I'm not expecting anybody. It's only in case.",
      "Oh, that's black. You could lose a cat in that.\n\nIt's silly, at my age. But I was to wear white, on the Saturday, and I never got to wear anything for anybody after that. I'll do the sleeves tonight, and I'll sit where the light's good.",
      U),
    Q("qk_something_faster", "Something Faster", PIPER, "Piper's", 13, 15,
      "Have you ever heard a sad tune played by a man who's bored of it? I've got half a mind to write another. The horses used to dance, did you know that? They had black plumes on, and they'd all nod in time, going up the hill, and that's where the tune comes from. It's the plumes! If I had a few of them I could nail them to a stick, and set it going, and I'd have something to keep time with. There'd be some life in it then. Groom Ley won't let me near the Hearse Horses. He says that I upset them.",
      [fetch("qkq_plume", 6)],
      "Go round the front of them. The back's where all the opinions are.",
      "Look, it nods! One, two, three, one, two, three. It's a waltz! It was a waltz all along, and we've been playing it like a wet Tuesday.\n\nLachlan Moss, you daft old man, you've had them crying at a waltz.",
      U),
    Q("qk_things_they_would_buy", "Things They'd Buy", SHOP, "Shopkeeper's", 13, 15,
      "I've got four thousand customers, and not one of them can pick anything up. It's a challenge. So I thought to myself, what does a ghost want? They want to look at something nice. I'm going to do tours! I'll walk them round, nine at a time, and they'll be back before they've lost their place. I only need somebody to go and see if it's safe. Have a look at the ponds in the Weeping Garden, and then go and look at the big horses, and tell me what you'd pay.",
      [ex(64, 44, "Look over the ponds in the Weeping Garden", 5), ex(144, 52, "Look over the Last Stables", 5)],
      "Tell me if there's anywhere to sit. They can't sit, but they like to be offered.",
      "Three ponds, forty horses, and only a few of them bit you? That's a day out, that is.\n\nI'll charge them a memory each. I've got a shelf ready. I had one yesterday, from a lady who only stopped to look at the cheese. It was a beach. I've been in it twice.",
      U),
    # ================================================================ out in the points of the crown
    Q("qk_pegs", "Pegs", NELL, "Grave-Peg", 12, 14,
      "When I put somebody in the ground who couldn't pay for a stone, I'd cut them a peg, and I'd cut a notch in it that was only theirs. That's Joan's, with the two nicks. Then they all woke up, and the first thing they did was pull up their pegs and wave them about, and I can't blame them. But now the Restless Paupers are walking round with each other's, and nobody knows who they are any more, and it's making them ever so cross. Fetch the pegs back for me. I'll know them all. I'll put them right.",
      [fetch("qkq_peg", 7)],
      "They weren't bad people, any of them. They were only short.",
      "That's Joan, and that's old Pritchard, and those are the twins. This one was only visiting, bless him, I never did find out who.\n\nI'll go round tonight when they've settled, and I'll say all of the names out loud. It works better than you'd think. It works on most people.",
      U, nxt="qk_rents_due"),
    Q("qk_rents_due", "Rent's Due", NELL, "Rent-Strike", 13, 15,
      "I dug that vault, and I never charged a penny for it. Now there's a man in there with a crowbar and a ledger, and he isn't even dead! He's telling them that it's so much a night for the bottom bunk, and more for the top, and extra if you've got feet. They're handing over their buttons, because they think that it's still like that. They think it's always going to be like that. Go down the Paupers' Vault. Get back what he's taken off every Tenant in Arrears, and then go up to his office and have a word with The Landlord of the Cheap Seats.",
      [fetch("qkq_rent", 5), boss("The Landlord of the Cheap Seats", V_)],
      "Have as many words as you like. I'd use a shovel.",
      "Two buttons and a tooth. He took a tooth off somebody.\n\nI'll take it all back down there, and I'll tell them that the rent's paid up. They'll want to know how long for. I'm going to say 'for good', and I'm going to stop there until they believe me.",
      V_),
    Q("qk_caught_it", "The Stone Ones Have Caught It", AMITY, "Rook-Sister's", 13, 15,
      "I used to come here for the quiet. It's a lovely garden, and I'd sit by the little pond, and there'd be nine stone ladies looking sad, and I'd eat my sandwich. Then one of them started, and it set off the ponds, and there's a Salt-Tear Wisp behind every bush. I thought it was rain. Now they've all got it, and they've come down off their plinths, and they'll follow you about and lean on you. It's a Weeping Statue, dear, and it weighs two tons. They don't mean you any harm at all, and they've broken Mister Ley's foot. Would you put some of them back to rest?",
      [k("Weeping Statue", 6), k("Salt-Tear Wisp", 4)],
      "Don't say anything kind to them. I did that, and that's how it started.",
      "Thank you, dear. Listen, you can hear the water now.\n\nIt isn't grief, you know, with those hired ladies. I've sat with people who were grieving, and it's much quieter than that. Mostly they want to know if they've left the stove on.",
      U),
    Q("qk_brushing_down", "Brushing Down", GROOM, "Stablemaster's", 14, 16,
      "I've got the brush, I've got the oats, and I've got forty horses who'd give me their hooves as sweet as you like. What I haven't got is a way past the lads. They were my grandfather's grooms, and he told them that nobody was to touch those horses until he got back, and then he went and died in Brill. So a Night Groom sees me coming and out comes the pitchfork. I'm his grandson! I've got his ears! And now and then there's a Hearse Horse that's got a taste for it as well. Clear me a way in, and I'll do the rest.",
      [k("Night Groom", 6), k("Hearse Horse", 4)],
      "Leave the big red one in the end stall. That one's never been ridden, and there's a reason.",
      "That's the way in, then. There's my girl, and who's got burrs in her ribs?\n\nI told them, you know, the last two lads. I said, 'He's not coming back, but he sent me.' They gave me a proper salute, and then they went out like candles.",
      U),
    Q("qk_holding_a_place", "Holding a Place", PLACE, "Placeholder's", 12, 14,
      "I've got a gentleman who went off to stretch his legs in eleven-something, and he asked me to hold his place, and he hasn't come back. I don't like it. I've never lost one. He said that he was only going up to the Crow Court to see about a button, and he'd be twenty minutes. Would you go and look for him? He's tall, and he's see-through, and he's got a dog.",
      [ex(180, 60, "Look for a tall gentleman with a dog, in the Crow Court", 5)],
      "If he's not coming back then I need to know, because there's a lady behind him who's been very good about the gap.",
      "He's the what? They've made him the magistrate?\n\nWell, good for him. I'll let the gap close up, then. Do you hear that, my love? You can move up one! Oh, look at her face. Look at it going all the way down the line!",
      U),
    Q("qk_near_it", "Only Near It", PUSHER, "Queue-Dodger's", 12, 14,
      "Can I be honest with you? I'm not dead. I know that I ought to be, but I had nothing on, and I saw a queue. You don't leave a queue once you've put a year into it, do you? Only now there's these pages blowing about off the guest list, and they go down the line looking for anybody who isn't written on them, and they've got me twice. It's like being slapped by a bill. Get rid of a few for me, would you? Any Loose Page of the Guest List will do. I only want to see what's at the front.",
      [k("Loose Page of the Guest List", 7)],
      "If anybody asks, I'm with my aunt.",
      "That's a lot better. I haven't been able to stand up straight since Tuesday.\n\nI've been thinking about what I'll say to him, when I get in there. I was going to ask for some money. But everybody else in this line's got something nice to say, so I think I'll just tell him that I had a very good time waiting.",
      U),
]
CACHES = {LAND: (4, 15)}
FOUND = {
    "glade": ["Somebody was buried with their valuables, and then somebody else thought better of it.", "It's a quiet little plot that isn't on anybody's plan.", "There's a jar of fresh flowers here, and there's nobody about."],
    "behind": ["There's something behind the stone, and it's not a person.", "Somebody's left this where the queue can't see it."],
    "island": ["There's solid ground out here."],
}
