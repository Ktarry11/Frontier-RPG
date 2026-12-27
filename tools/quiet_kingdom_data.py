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
from tools.shattered_reaches_quests import gather, boss, carry, deliver, explore as _explore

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
                           "fishing": {"slots": 4, "active_percent": 0.7, "table": {"fish_loch_frenzy": 3, "fish_longjaw_mud_snapper": 3, "fish_bristle_whisker_catfish": 2}}}}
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
HUB_GIVERS = {WARDEN, USHER, INN, SHOP, SMITH, TOAST, JEM, MAUDE, PIPER, "brill_gravedigger", "sepulcher_gravestone_reader"}
FACTIONS = {}
DEFAULT_FACTION = "the_forsaken"
STARTER_DROPS = {"Funeral Tout": [("qkq_invoice", "Unpaid Invoice", "It's for one funeral, second hand. It's made out to 'His Majesty', and it's got three hundred years of late fees on it.", 0.25)]}
STARTER_IDS = {"qkq_invoice": "qk_second_hand"}
FETCH_DROPS = {
    "Restless Pauper": [("qkq_peg", "Wooden Grave Peg", "It's a peg with a notch in it. Nell cut a different notch for everybody.")],
    "Mourning-Moth": [("qkq_black_silk", "Moth-Black Silk", "It's the blackest thing that you've ever seen. It looks like a hole in your hand.")],
    "Pallbearer, Fourth Class": [("qkq_handle", "Coffin Handle", "It's been dropped so many times that it's gone flat on one side.")],
}
CALLED = {}


def k(target, n, zone=U):
    return kill(target, n, zone=zone)


def ex(x, y, label, radius=5, zone=U):
    return _explore(x, y, label, zone=zone, radius=radius)


#EXTRA-START
FIGHTS = {
    "qk_a_shove": dict(zone=LAND, at=[52, 125], radius=5, level=13, waves=[["Queue Jumper", "Queue Jumper"], ["Queue Jumper", "Queue Jumper"]], where="the Long Wait, west of Kingswake",
                       intro="There's a knot of people in the road, and they're all elbows. \"I'm only asking a question!\" shouts one, and he comes straight at you.", between=["His brother was holding his place for him, and now he's not."],
                       won="Everybody shuffles up. A lady with a fan gives you a nod, and that's as good as a cheer, round here."),
    "qk_the_crow_court": dict(zone=LAND, at=[180, 60], radius=5, level=14, waves=[["Court Crow", "Court Crow"], ["Court Crow", "Mourning-Moth", "Court Crow"]], where="the Crow Court",
                              intro="You put the case. There's a dreadful silence, and then counsel for the other side goes for your eyes.", between=["Somebody objects, or it might only be 'caw'. They've called a witness."],
                              won="A tall gentleman with a dog bangs on a chest for order. \"One more song,\" he says, \"and then coats.\" The whole court rises, straight up into the trees."),
    "qk_the_stable_door": dict(zone=LAND, at=[144, 58], radius=5, level=15, waves=[["Night Groom", "Night Groom"], ["Hearse Horse", "Night Groom"]], where="the big stall in the Last Stables",
                               intro="You knock on the door. \"He said nobody!\" shouts a voice, and the top half of the door flies open.", between=["Somebody's left the bolt off, and one of the horses has decided to join in."],
                               won="It goes quiet, and then there's another sound. It's a brush, going down a very long neck."),
    "qk_not_on_the_list": dict(zone=LAND, at=[138, 128], radius=4, level=13, waves=[["Loose Page of the Guest List", "Loose Page of the Guest List"], ["Loose Page of the Guest List", "Loose Page of the Guest List"]], where="the Short Wait, next to Barnaby Crake",
                               intro="Two pages come flapping up the road, reading everybody's face. They stop at Barnaby. They look at you.", between=["Here come A to F. They'd like to know how you're spelling that."],
                               won="The last page blows off down the road and wraps itself round a lamp. Barnaby lets his breath out, and he remembers too late that he isn't supposed to have any."),
}
#: (label, answer). The ids an objective names are the right ones; the rest are there to be wrong
TOPICS = {
    "qk_a_different_nose": {
        "coin_gold": ("The big gold one, with the crown and the straight nose.", "It's lovely, isn't it? Look at the edge on that. It'd take you a year to cut that die, though, and he only had till the Friday."),
        "coin_paper": ("The shiny one. The gold's coming off, and there's lead underneath.", "I got that one off a tout. He gave it to me last week. It's still a bit sticky."),
        "coin_beard": ("The worn one, with a long beard and 'YEAR OF OUR REIGN 31' round it.", "Thirty-one years? He'd have liked that. He'd have liked to see thirty-one."),
        "the_right_coin": ("The rough one. It's crooked, it's only stamped on the one side, and the nose goes to the left.", "They never got round to the back of it! They'd have had nine days, start to finish, and somebody was in tears when they cut it.\n\nIt's him. That's my king. I had that one in my shoe, because I thought that it was a button."),
    },
    "qk_what_was_he_like": {
        "the_war": ("The one about how he won the war.", "'He rode out in the spring, and he came back in the autumn with a scar.' That's half a year, that is. That'll be his cousin. He never shut up about it."),
        "the_sea": ("The one about how he laughed at the sea.", "He never left the kingdom, and there's no sea in it. She said that he had wet feet, too. I think that she's got him mixed up with a fisherman."),
        "the_children": ("The one about how he taught all nine of his children to whistle.", "He wasn't even married! He was going to be, on the Saturday. No, that's somebody's dad. It's a nice one, though. I might keep it for him."),
        "the_pig": ("The one about how he gave up his seat for a lady with a pig.", "It was in the great hall, on his second day. She'd walked in from the hills to complain about something, and there wasn't a chair. So he got off the throne, and she sat down on it, and the pig sat on her, and he stood there and listened.\n\nIt'd fit, wouldn't it? You'd only need the one day for that."),
    },
    "qk_something_faster": {
        "a_march": ("\"It's a march. Left, right, left, right.\"", "That's what I've always said! But I run out of feet. There's always one beat left over, and it's stood there looking at me."),
        "a_jig": ("\"It's a jig.\"", "At a funeral? They'd have had his grandad's pipes off him. No, it's slower than that. It's sort of round."),
        "a_waltz": ("\"Count it. One, two, three. One, two, three. It's a waltz.\"", "One, two, three. One, two...\n\nHe's stopped humming, and his foot hasn't. \"Oh, you're joking,\" says Lachlan. \"He was getting married on the Saturday. It's not the funeral tune at all, is it? The horses were practising for the wedding.\""),
    },
    "qk_pegs": {
        "the_clues": ("\"What does the book say?\"", "It's all run, but I can read this much. 'Joan's got more nicks than her neighbour, on account of her being particular. The visitor's got none, because I didn't know him to nick him. Pritchard's next to Joan.' There's a peg with no nicks, there's a peg with one, and there's a peg with two."),
        "joan_none": ("\"Joan's is the one with no nicks.\"", "Joan? She'd have had something to say about that. No, that's the lad who was only visiting. It's sad, isn't it, a plain one."),
        "joan_one": ("\"Joan's is the one with one nick.\"", "Then who's got two? It'd have to be Pritchard, and it says she's got more than him. She'd have made sure of it."),
        "joan_two": ("\"Joan's is the one with two nicks. Pritchard's got one, and the visitor's is the plain one.\"", "That's Joan! Two nicks, and one of them's deeper, because she told me to do it again.\n\nI'm going to cut something on the plain one. I don't know his name, but he's been here for a good long time now. I think I'll put a little house."),
    },
    "qk_caught_it": {
        "tell_a_joke": ("Tell her a joke.", "You tell her the one about the ogre and the bucket. She looks at you, and a tear the size of an apple rolls down her nose and lands on your foot."),
        "its_not_so_bad": ("Tell her that it's not so bad.", "She thinks about it. You can see her thinking about it. Then she cries so hard that a bit of her elbow comes off."),
        "whats_wrong": ("Ask her what's the matter.", "She opens her mouth, and there's nothing in there but stone. She doesn't know. That's what's so awful about it. She's got both hands over her face now."),
        "sit_with_her": ("Sit down next to her, and look at the water.", "You sit. She's very heavy, and the bench creaks. After a while she leans on you, but only a little, as if she's being careful.\n\nThe water goes round. Somebody's sandwich is on the grass, and there's a sparrow having a look at it. At some point you notice that it's stopped dripping."),
    },
}


def stand(fight_id, label):
    return {"type": "fight", "target": fight_id, "count": 1, "label": label}


def ask(*topics):
    return {"type": "dialogue", "topics": list(topics)}


def steps(rows, label, zone=U, wrong=None, r=3):
    return {"type": "steps", "zone": zone, "label": label, "spots": [dict(x=x, y=y, text=t, r=r) for x, y, t in rows], **({"wrong": wrong} if wrong else {})}
#EXTRA-END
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
      "I keep this end, and Usher Pinnock keeps the other, and we've never met. We send notes. It takes about a week, because everybody has to pass it along and they all like to read it. His last one said, 'Something's wrong at the front.' That's all, and somebody had drawn a cat on it. You've got legs. Walk the length of it for me, would you? There's been some shoving, about halfway to the village. I've got a rope, and I've got a very firm voice, "
      "and a Queue Jumper doesn't listen to either of them.",
      [stand("qk_a_shove", "See to the shoving in the Long Wait, between the Back of the Queue and Kingswake"), ex(186, 113, "Walk on to the other end, and find Usher Pinnock", 6)],
      "Say 'excuse me'. They're dead, they're not deaf.",
      "Hesper sent you? What's she like? No, don't tell me, I'd rather wonder.\n\nI'll tell you what's wrong. I've stood at this door for three hundred years, and I've seen the king, and he's got a different nose from the one on the coins.",
      U, turn_in_npc_id=USHER, nxt="qk_a_different_nose"),
    Q("qk_a_different_nose", "A Different Nose", USHER, "Usher's", 13, 15,
      "I'm not a clever man, but I know a nose. I've been collecting coins off the ground here for years, and I've got four with a king on them, and they've all got different noses. One of them's him. One's his cousin, who had the throne after him, and one's the actor, because the funeral company's been minting its own. I don't know who the fourth fellow is. Osmund only had the nine days. They'd have had to make his in a hurry. "
      "Have a look at them for me, and tell me which one's the real king.",
      [ask("the_right_coin")],
      "Mind the edges, one of them's sharp.",
      "So that's what he looked like. It goes a bit to the left, doesn't it? He's got a kind sort of face.\n\nThen the man on that throne's nobody at all. We've had a funeral for three hundred years, and the king's never turned up to it. So where is he?",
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
      "I'd like to go to bed. I'd like it more than anything in the world. But the wake goes on until the first guest goes home, and nobody will, because then they'd be the one who went first. It needs somebody to say that it's over, somebody with authority. The crows have got a magistrate, up in the Crow Court. If he ruled on it then they'd all have to go! Go up there and put it to him. I should warn you that they always hear the other side as well, "
      "and that the other side's got beaks.",
      [stand("qk_the_crow_court", "Put Dorrity's case to the Crow Court, and argue it")],
      "Speak up, and don't wear anything shiny.",
      "He ruled for us? What did he say? 'One more song, and then coats.' Oh, that's fair. That's very fair.\n\nI'll give Lachlan the nod. Do you know, now that I can, I think that I'll stop up for it? Just the one song. I'd like to see who goes first.",
      U),
    Q("qk_what_was_he_like", "What Was He Like?", TOAST, "Toastmaster's", 12, 14,
      "I've got the start. 'Friends, we're here to remember a king.' It's strong, isn't it? And then I've got to say something about him, and I've had nothing for forty years. So I went down the queue yesterday, and I asked them, and I wrote it all down on the backs of my hands. Now I've got four stories, and they can't all be about the same man. He only had nine days, and he never left the kingdom. "
      "Somebody's thinking of a different king. Will you listen to them, and tell me which one I can use?",
      [ask("the_pig")],
      "I'd wash my hands, but then I'd be back where I started.",
      "That's it, that's the speech. 'Friends, we're here to remember a king, and he gave up his seat for a lady with a pig.'\n\nI'm going to need a bigger mug. Be quiet, everybody! I've got it! I've finally got it!",
      U),
    Q("qk_a_bit_of_crust", "A Bit of Crust", JEM, "Pieman's", 12, 14,
      "It wants salt. I've baked for this wake every day for thirty years, and I'll tell you a trade secret. It isn't the filling, it's the salt. There's no sea for miles, but there's a garden up there where they've been crying since before my grandad was born. There are three ponds, and they're not the same. One's sorry for somebody, one's sorry for itself, and one's only got something in its eye. Dip your finger in, and go round them. You start with the one that's at the top, "
      "then the one on the left, and you'll know when you've got the right one.",
      [steps([(64, 40, "It's very salty, and it tastes of lilies. You think of somebody that you haven't written to."), (58, 51, "This one's bitter. It wants you to ask it what's the matter."), (71, 51, "It's clean and it's sharp, and it isn't sad at all. That's the one. You fill the jar.")],
             "Taste the three ponds in the Weeping Garden, the top one first, then the left, then the right")],
      "Try not to think about it, and don't tell the lady by the window.",
      "It's the one that had something in its eye! It always is. You can't season a pie with grief, it goes right through the pastry.\n\nA pinch, and no more than a pinch. Here you are, and there's a hot one in the bag for the road.",
      U),
    Q("qk_a_good_handle", "A Good Handle", SMITH, "Coffin-Maker's", 14, 16,
      "Those are my handles that they're using in there, and they're dropping them! I can hear it from here. My great-great-grandad made those for the first funeral, and they were good for one trip up a hill with six men. They've been up and down it every day since. Those bearers are all Fourth Class, too. They only had to pass a test that they'd got two hands, and I've met one who hadn't. There were four on the king's own coffin. Go in and get them off whichever Pallbearer, Fourth Class has got them.",
      [fetch("qkq_handle", 4)],
      "If there's anybody on the other end, then ask them to put it down gently.",
      "Would you look at that? It's gone flat all down the one side.\n\nI can beat that out. I'll put them by for somebody who'll only want them the once. That's all that I've ever asked of anybody.",
      F_),
    Q("qk_her_best_black", "Her Best Black", MAUDE, "Lady's", 13, 15,
      "I've worn the same black dress since that Thursday. It was a good one, and I don't complain, but I've sat in it for three hundred years and there's more air than dress. If I should ever have to stand up and be looked at, I'd like to be decent. There's a kind of moth up in the Crow Court that eats mourning clothes, and nothing else. A Mourning-Moth's silk is all that ever went into it. It's the blackest black there is, and I'd like enough for the sleeves.",
      [fetch("qkq_black_silk", 4)],
      "I'm not expecting anybody. It's only in case.",
      "Oh, that's black. You could lose a cat in that.\n\nIt's silly, at my age. But I was to wear white, on the Saturday, and I never got to wear anything for anybody after that. I'll do the sleeves tonight, and I'll sit where the light's good.",
      U),
    Q("qk_something_faster", "Something Faster", PIPER, "Piper's", 13, 15,
      "Have you ever heard a sad tune played by a man who's bored of it? I only know the one. My grandad taught it to me, and he'd got it off the grooms, and they'd got it off the horses, because the horses used to nod to it, going up the hill with the king. I'm sure that I've got it wrong. It's meant to be a slow march, and it won't march! I play it, and my foot goes and does something else. Will you listen to it, if I hum it? "
      "You tell me what my foot knows that I don't.",
      [ask("a_waltz")],
      "It goes, 'dum, da-da, dum, da-da.' You can join in if you like.",
      "It's a waltz! It was a waltz all along, and we've been playing it like a wet Tuesday.\n\nLachlan Moss, you daft old man, you've had them crying at a waltz. Get up, all of you! Get up, and take hold of somebody!",
      U),
    Q("qk_things_they_would_buy", "Things They'd Buy", SHOP, "Shopkeeper's", 13, 15,
      "I've got four thousand customers, and not one of them can pick anything up. It's a challenge. So I thought to myself, what does a ghost want? They want to look at something nice. I'm going to do tours! I'll walk them round, nine at a time, and they'll be back before they've lost their place. I only need somebody to go and see if it's safe. Have a look at the ponds in the Weeping Garden, and then go and look at the big horses, and tell me what you'd pay.",
      [ex(64, 44, "Look over the ponds in the Weeping Garden", 5), ex(144, 52, "Look over the Last Stables", 5)],
      "Tell me if there's anywhere to sit. They can't sit, but they like to be offered.",
      "Three ponds, forty horses, and only a few of them bit you? That's a day out, that is.\n\nI'll charge them a memory each. I've got a shelf ready. I had one yesterday, from a lady who only stopped to look at the cheese. It was a beach. I've been in it twice.",
      U),
    # ================================================================ out in the points of the crown
    Q("qk_pegs", "Pegs", NELL, "Grave-Peg", 12, 14,
      "When I put somebody in the ground who couldn't pay for a stone, I'd cut them a peg, and I'd cut a notch in it that was only theirs. Then they all woke up, and the first thing they did was pull up their pegs and wave them about, and I can't blame them. But now they've all got each other's, and nobody knows who they are any more, and it's making them ever so cross. Get me three off the Restless Paupers. Then you'll have to help me sort out whose is whose, because the damp's got at my book.",
      [fetch("qkq_peg", 3), ask("joan_two")],
      "They weren't bad people, any of them. They were only short.",
      "That's right, that's all of them. That's Joan, and that's Pritchard, and that's the fellow who was only visiting.\n\nI'll go round tonight when they've settled, and I'll say all of the names out loud. It works better than you'd think. It works on most people.",
      U, nxt="qk_rents_due"),
    Q("qk_rents_due", "Rent's Due", NELL, "Rent-Strike", 13, 15,
      "I dug that vault, and I never charged a penny for it. Now there's a man in there with a crowbar and a ledger, and he isn't even dead! He's telling them that it's so much a night for the bottom bunk, and more for the top, and extra if you've got feet. They're handing over their buttons, because they think that it's still like that. They think it's always going to be like that. Go down the Paupers' Vault, all the way up to his office, and have a word with The Landlord of the Cheap Seats.",
      [boss("The Landlord of the Cheap Seats", V_)],
      "Have as many words as you like. I'd use a shovel.",
      "He'd got a jar of teeth? He took their teeth off them?\n\nI'll take it all back down there, and I'll tell them that the rent's paid up. They'll want to know how long for. I'm going to say 'for good', and I'm going to stop there until they believe me.",
      V_),
    Q("qk_caught_it", "The Stone Ones Have Caught It", AMITY, "Rook-Sister's", 13, 15,
      "I used to come here for the quiet. It's a lovely garden, and I'd sit by the little pond, and there'd be nine stone ladies looking sad, and I'd eat my sandwich. Then one of them started. Now they've all got it, and they'll follow you about and lean on you, and each of them weighs two tons. People keep trying to cheer them up. It makes them worse! There's one just behind you now, dear, don't look round. "
      "I think that there's a right thing to do, and I don't think that it's a clever one. What would you do?",
      [ask("sit_with_her")],
      "She won't bite, she hasn't got the teeth.",
      "There, she's stopped. You can hear the water now.\n\nIt's not a thing that you fix, is it? I've sat with a great many people, and I don't think that I've ever said anything worth hearing. Mostly they want to know if they've left the stove on. I'm going to go and tell the others that they needn't be funny any more.",
      U),
    Q("qk_brushing_down", "Brushing Down", GROOM, "Stablemaster's", 14, 16,
      "I've got the brush, I've got the oats, and I've got forty horses who'd give me their hooves as sweet as you like. What I haven't got is a way past the lads. They were my grandfather's grooms, and he told them that nobody was to touch those horses until he got back, and then he went and died in Brill. So a Night Groom sees me coming and out comes the pitchfork. I'm his grandson! I've got his ears! Go up to the big stall and knock, and keep them busy. "
      "I'll slip in behind you with the brush.",
      [stand("qk_the_stable_door", "Knock at the big stall in the Last Stables, and keep the grooms busy")],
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
      "Can I be honest with you? I'm not dead. I know that I ought to be, but I had nothing on, and I saw a queue. You don't leave a queue once you've put a year into it, do you? Only now there's these pages blowing about off the guest list, and they go down the line looking for anybody who isn't written on them, and there's a lot of them coming this way. Just stand here with me, would you? If there's two of us who aren't on the list, then it might get confused.",
      [stand("qk_not_on_the_list", "Stand with Barnaby in the Short Wait until the guest list's been round")],
      "If anybody asks, I'm with my aunt.",
      "That's better out than in. I've had a page round my neck since Tuesday.\n\nThey'll be back, though. It's no good, is it? Either I tell them all that I'm alive, or I've got to look a good bit deader than this. I don't know which. What do you think? You've got an honest face, and I've never known what to do with one.",
      U),
    Q("qk_tell_them", "Tell Them", PUSHER, "Living", 12, 15,
      "You think that I should own up. I was afraid of that. There's a lady three behind me who's told me all about her sister, and I made up a sister so that I'd have something to say back. I've grown very fond of my sister. But you're right, and I'd sooner that you did it. Go and tell the Warden, back at the other end. She'll have to pass it up the line. By the time it's got to here I'll have thought of what to do with my face.",
      [deliver("qkq_confession", "Take Barnaby's confession to Queue-Warden Hesper Lisle, at the Back of the Queue")],
      "Tell her that I'm sorry about the sister.",
      "'I'm alive, and I'm sorry, and her name was going to be Winifred.' Well, there it is. I'll pass it along.\n\nDo you know what they'll say? They'll say, 'We know, dear.' He eats sandwiches. He's got a cough. They've been keeping his place for him all this time, and nobody liked to mention it.",
      U, turn_in_npc_id=WARDEN, grant_items=carry("qkq_confession", "Barnaby's Confession", "It's on the back of a pie wrapper. He's crossed out 'dead' four times."), requires_quests=["qk_near_it"], excludes_quests=["qk_a_bit_deader"]),
    Q("qk_a_bit_deader", "A Bit Deader", PUSHER, "Powdered", 12, 15,
      "You think that I should keep it up! Oh, I like you. All right, then I've got to do it properly. I want to look as if I've been in a cupboard since the old king's day. There's a fellow in the village who works with the dead all day long, the coffin-smith, and he'll have the powder. They put it on so the family don't get a shock. Ask him for a pot of it. And see if he's got anything for the cough, because it does give the game away.",
      [deliver("qkq_note_for_powder", "Take Barnaby's note to Coffin-Smith Aldous Hinge, in Kingswake")],
      "Don't tell him who it's for. Tell him that it's for my aunt.",
      "It's for Barnaby, is it? He told you that it's for his aunt. Aye, he's got a lot of aunts.\n\nHere's the powder, and I've put a twist of humbugs in for the cough. You can tell him that I've had his measurements on the shelf since last winter, and there's no hurry. There's no hurry at all. He's having the time of his life in there.",
      U, turn_in_npc_id=SMITH, grant_items=carry("qkq_note_for_powder", "Note for the Coffin-Smith", "It says, 'One pot of the pale stuff, please, for my aunt, who is tall.'"), requires_quests=["qk_near_it"], excludes_quests=["qk_tell_them"]),
    Q("qk_about_the_geese", "About the Geese", KING, "Goose-Pardon", 13, 16,
      "I told you that I signed two things. One was the hearth tax, and that was a good one. The other one was about geese, and I've had it on my mind for three hundred years. Somebody put it in front of me on the Tuesday, and I didn't read it properly, and I banished them. I banished all of the geese! There was a farm at Brill that had nothing else. I've written them a pardon. It's got my seal on it, or it's got my thumb. "
      "Would you take it to whoever's got that farm now?",
      [deliver("qkq_goose_pardon", "Take the royal pardon for geese out to Old Farmer Nettles, in Brill")],
      "If there's a goose there, would you read it out to them? I'd like them to hear it.",
      "'By order of the King, all geese may come home.' My old dad told me about this. He'd had it off his dad. We were a goose farm, he used to say, and then one Tuesday we weren't.\n\nI've kept the pond clear. I never knew why. You don't, do you? You just keep it clear. I'm going to go and stand by it with the gate open, and I'll read it out a bit louder.",
      "brill", turn_in_npc_id="brill_farmer", grant_items=carry("qkq_goose_pardon", "Royal Pardon for Geese", "'All geese may come home.' It's signed Osmund R., and there's a thumbprint."), requires_quests=["qk_what_they_came_for"]),
]
def also(qid, objs, words):
    """The other half of a quest that somebody's already written: something to kill or pick on the way."""
    q = next(q for q in QUESTS if q["quest_id"] == qid)
    q["description"] += " " + words
    q["objectives"] = q["objectives"] + objs


# ================================================================ half of the quests are kill or gather, and half of them aren't (Kyle, 24 Dec 2026)
also("qk_the_other_end", [kill("Queue Jumper", 6, zone=U)], "If you see a Queue Jumper on your way, then put him out of the line. He won't mind, once it's done. It's the not knowing that makes them shove.")
also("qk_what_they_came_for", [kill("Three to a Grave", 3, zone=U)], "I should warn you that some of the poor souls up in the Cheap Seats have got tangled together. If you meet Three to a Grave, then I'd be so grateful if you'd help them come apart.")
also("qk_things_they_would_buy", [kill("Salt-Tear Wisp", 4, zone=U)], "And you might move on a few of the Salt-Tear Wisps, because nobody's going to pay to be cried on.")
also("qk_holding_a_place", [kill("Court Crow", 5, zone=U)], "The Court Crows will have a go at you for walking in without a button. You'd better show some of them the way out first.")
also("qk_rents_due", [kill("Tenant in Arrears", 5, zone=V_)], "He's got the worst of them working for him, too, for a better bunk. There's a Tenant in Arrears behind every curtain, and they'll have a slat in their hand. Let some of them rest, on your way up.")
also("qk_a_bit_deader", [gather("herb_bruiseweed", 3)], "And bring me some Bruiseweed, would you? You rub it on, and it gives you lovely grey rings round the eyes.")
QUESTS += [
    Q("qk_off_the_list", "Off the List", WARDEN, "Warden's", 12, 14,
      "I had a proper list, once. It was one long sheet, and it had everybody on it, and I'd walk down the line with it in the evening and read it out. Then we had that wind. It came to bits, and the bits have gone round the bend. They fly at people and tell them that they're not on here, and it's a dreadful thing to say to somebody who's waited for three hundred years. I can't have it. "
      "If you see a Loose Page of the Guest List, then catch it, and put a stop to it. I'll write it all out again.",
      [kill("Loose Page of the Guest List", 6, zone=U)],
      "Watch your fingers. They've got a very good edge on them.",
      "Give those here, and I'll flatten them out. That's all the Tullys, and that's the whole of the 'H's.\n\nI'm going to do it in pencil this time, and I'm going to leave a gap at the bottom. You never know who else might turn up.",
      U),
    Q("qk_no_touting", "No Touting", USHER, "Doorman's", 14, 16,
      "They're selling places! There's a fellow up by the door in a very shiny hat, and he'll do you an 'express mourner' for a gold ring. He'll do you a 'platinum'. I followed it up. You give him your ring, and he walks you round the hill, and he puts you back in at the end. They're all alive, too, every one of them, and they work for the company. "
      "I've blown my whistle at them, and they bought it off me. Clear the Funeral Touts off this road, please, and I don't mind how.",
      [kill("Funeral Tout", 8, zone=U)],
      "Don't let them get as far as 'have you considered'. It's all over after that.",
      "Nobody's trying to sell me anything! You can hear the wind.\n\nI found my whistle. It had a price on it. I've given back all of the rings that I could, and there's a lady up there who's got hers on and won't stop showing it to people. She'd forgotten that she was married.",
      U),
    Q("qk_something_for_the_horses", "Something for the Horses", GROOM, "Nosebag", 13, 15,
      "They can't eat. I know that they can't eat, there's nothing for it to go into. It drops straight out of the bottom. But they still like to be given it. You hold your hand out flat, and there's this cold nose, and they lift it up ever so gently. My grandfather used to bring them Earthroot, with the dirt still on. I'd like to do it properly, the once, for all of them. "
      "There's some that grows along the banks here. Five good roots would do it, if I cut them small.",
      [gather("herb_earthroot", 5)],
      "Leave the dirt on. They'll think that you're fussing, otherwise.",
      "There you are, my lovely girl. She's got it, look. She's going round and round with it.\n\nIt's gone on the floor, and she's looking at me as if I've got another one. Well, I have. I cut them small.",
      U),
    Q("qk_moths_in_evidence", "Moths in Evidence", CROW, "Clerk of the Court", 13, 15,
      "They can't hold court. It's the robes. They've each got a little black robe, for when they sit, and they hang them up in the big tree at night, and the moths have been in. The magistrate got up to speak on Thursday, and the whole of the back fell off it, and nobody could look at anybody. They've asked me to see to it, and I'm not good with moths, because I flap. "
      "Would you see off some Mourning-Moths? They come out from under the dead trees when it's getting dark, and it's always getting dark.",
      [kill("Mourning-Moth", 6, zone=U)],
      "If a crow asks you who sent you, say 'the clerk', and bow.",
      "They've been told. There was a vote about it. I think that you've been made an officer of something, and here's your button.\n\nIt's off your own coat. I'd not mention that. They do feel that it's the thought that counts.",
      U),
    Q("qk_back_to_bed", "Back to Bed", NELL, "Sexton's", 12, 14,
      "I tucked them all in myself, you know, one at a time. I'd say, 'There you are, that's you done.' And they were good as gold, for years. It's the noise that's got them up. There's the bagpipes, and there's the touts, and then somebody up at the top shouted that there was a free buffet. They've been wandering about in their sheets ever since, and they've got themselves into such a state. "
      "They want somebody firm. You put a Restless Pauper down gently, and he'll stay down, and he'll thank you for it.",
      [kill("Restless Pauper", 7, zone=U)],
      "Say, 'There you are, that's you done.' You've got to say it, or it doesn't take.",
      "It's gone nice and quiet up there. I went round after you, and I did the corners.\n\nThere was one still sat up. He said that he wasn't tired. So I sat with him, and I told him what the weather was doing, and he was off before I'd got to Wednesday.",
      U),
    Q("qk_flowers_for_everybody", "Flowers for Everybody", AMITY, "Posy-Tied", 13, 15,
      "They had flowers for the king. They had a cartload! There were lilies as big as your head. And there's not been one flower for anybody else in that whole long line, and some of them came with their best hats on. I thought I'd do a few posies. It needn't be much. There's Mageroyal that comes up purple on the banks here, and it doesn't mind the shade, and it keeps. "
      "Would you pick me five, with nice long stems? I'll tie them up with a bit of my veil. I've got plenty of veil.",
      [gather("herb_mageroyal", 5)],
      "Pick the ones that are nearly open. It's nice for them to have something to watch.",
      "Oh, they're lovely. You've got an eye.\n\nI gave the first one to a big man in a butcher's apron, and he held it as if it'd go off. He asked me what it was for. I said, 'It's for you.' He's still standing there, looking at it. I don't think that he's noticed the queue's moved.",
      U),
    Q("qk_tin_will_do", "Tin Will Do", SMITH, "Handle-Fitter's", 12, 14,
      "It's brass for a lord, and it's silver for a king, and it's rope if you've no money. I never liked that. You're all the same weight. I'd like to do a tin one. It's cheap and it's bright, and you could put a wee pattern on it, and I'd give them away to the folk who come in and ask me how much, and then look at the floor. I've got the mould cut already. There's Tin Ore in the hills all round the crown. "
      "A good armful of it would start me off.",
      [gather("ore_tin", 5)],
      "Try the bank behind the stables. It's all been kicked loose.",
      "That's grand stuff. See, it takes a shine as well as anything.\n\nI've done a leaf on it. I've put it in the window with no price on, and there's a woman been past three times. I think that I'll go out there and ask her in.",
      U),
]

CACHES = {LAND: (4, 15)}
FOUND = {
    "glade": ["Somebody was buried with their valuables, and then somebody else thought better of it.", "It's a quiet little plot that isn't on anybody's plan.", "There's a jar of fresh flowers here, and there's nobody about."],
    "behind": ["There's something behind the stone, and it's not a person.", "Somebody's left this where the queue can't see it."],
    "island": ["There's solid ground out here."],
}
