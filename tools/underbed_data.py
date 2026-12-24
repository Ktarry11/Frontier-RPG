"""
The Underbed (9-14), under Durotar and the Barrens: everything that lives in it. Read by tools/levelling_zone.py; the maps are tools/handbuilt_underbed.py and
tools/handbuilt_underbed_deeps.py, the fights are combat/encounters/underbed.py, and the plan is docs/underbed_brief.md.

THE STORY. The Southfury fell through its own bed when the world was put together wrong, and the bed landed down here with the ferry on it. The water stayed up. The
people off the ferry turned it over, or it had already turned over, and they've lived in it ever since. They fish by throwing the line up. Lately the river
overhead has been getting thinner, and it isn't the weather: the Venture Company's in the old oxbow with nine pumps, bottling it.
"""
from tools import handbuilt_underbed as UB
from tools.build_durotar_quests import fetch, kill
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import gather, boss, carry, deliver, explore as _explore

KEY, PREFIX = "underbed", "ub"
BED, PUMPS, DROP = "The Underbed", "The Pumphouse", "The Long Drop"
U, P_, L_ = "underbed", "pumphouse", "long_drop"
PARENT, DEEPS = BED, "handbuilt_underbed_deeps"
OPEN = {BED: "handbuilt_underbed"}
ZONE_LEVELS = {BED: [9, 14], PUMPS: [11, 14], DROP: [10, 12]}
QUEST_MAPS = {}


def _m(template, lo, hi, sprite, shape, school, names, where=BED, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


#: trash wears pictures that live a continent away (Kyle, 24 Dec 2026: reuse or recolour them, only keep them apart)
ROSTER = {
    "Dry-Dock Crab": _m("beast_large", 9, 11, "az_shore_crab", "bruiser", "physical", ["Pinch", "Sideways Shove", "Nipped"]),
    "Bedwater Snapper": _m("beast_large", 9, 12, "swamp_snapping_turtle", "bruiser", "physical", ["Snap", "Full Weight", "Clamped"]),
    "Stranded Eel": _m("beast_fast", 9, 11, "ps_bog_eel", "beast", "nature", ["Slippery Bite", "Thrash About", "Fishhook Teeth"]),
    "Mud-Lark Leech": _m("beast_fast", 10, 12, "dw_cave_leech", "beast", "nature", ["Latch On", "Pull", "Won't Stop Bleeding"]),
    "Runaway Puddle": _m("elemental_bruiser", 10, 12, "cs_water_wisp", "caster", "frost", ["Splash", "Cold Slap", "Soaked Through"]),
    "Reed Lurker": _m("beast_fast", 10, 12, "ps_bog_lurker", "beast", "physical", ["Out of the Reeds", "Drag Under", "Torn Up"]),
    "Razormane Dowser": _m("humanoid_caster", 12, 14, "quilboar_geomancer", "caster", "nature", ["Crooked Stick", "Found Some", "Mud in the Lungs"]),
    "Razormane Bed-Runner": _m("humanoid_warrior", 12, 14, "quilboar_4", "warrior", "physical", ["Hooked Blade", "Shoulder Charge", "Dug In"]),
    "Bedminer": _m("humanoid_warrior", 11, 14, "st_venture_logger", "warrior", "physical", ["Pick", "Overtime", "Hard Hat"]),
    "Works Guard": _m("humanoid_warrior", 12, 14, "goblin_overseer", "warrior", "physical", ["Shoot First", "Private Property", "Stand Behind the Line"]),
    # ---------------------------------------------------------------- rares
    "The One That Got Away": _m("beast_large", 11, 11, "kelp_silt_eel", "rare", "nature", ["Bites Back", "Off the Hook", "Tail Across the Head", "It Was This Big"], mult=1.7),
    "Old Flat-Bottom": _m("beast_large", 11, 11, "turtle_snapping", "rare", "physical", ["Slow Snap", "Sits Down", "Under the Shell", "There's Moss on Him"], mult=1.7),
    "Purser Glint, Still Collecting": _m("undead_caster", 12, 12, "pl_darrowshire_ghost", "rare", "shadow", ["Exact Change", "Fares, Please", "No Return Tickets", "He Went Back for the Cash Box"], mult=1.7),
    "Overseer Tinny Vox": _m("humanoid_warrior", 14, 14, "st_venture_foreman", "rare", "physical", ["Clipboard", "Docked a Day's Pay", "Written Up", "She's Behind on Her Quota"], mult=1.7),
    # ---------------------------------------------------------------- the Pumphouse
    "Pump Hand": _m("humanoid_warrior", 11, 14, "st_venture_rigger", "warrior", "physical", ["Spanner", "Long-Handled Spanner", "Grease Up"], PUMPS),
    "Bottler's Bot": _m("elemental_bruiser", 12, 14, "cs_hauling_golem", "bruiser", "physical", ["Crate Drop", "Stack and Turn", "Boxed In"], PUMPS),
    "Tank Drip": _m("elemental_bruiser", 11, 14, "md_moonwater", "caster", "frost", ["Drip", "Drip, Drip", "Chilled"], PUMPS),
    "Loose Bolt": _m("elemental_bruiser", 13, 13, "cv_rust_walker", "bruiser", "physical", ["Pinged Off", "Rolled Underfoot", "Rattled"], PUMPS),
    "Shift-Boss Nettie Clamp": _m("humanoid_warrior", 11, 11, "st_venture_sawyer", "boss", "physical", ["Clipped Round the Ear", "Sawn Short", "Triple Shift"], PUMPS, 2.4),
    "Number Four": _m("elemental_bruiser", 12, 12, "sb_pump_construct", "boss", "nature", ["Piston Arm", "Leaking Seal", "Redlining"], PUMPS, 2.4),
    "The Blockage": _m("elemental_bruiser", 12, 12, "dw_mud_horror", "boss", "nature", ["Armful of Sludge", "Something Sharp in It", "Backed Right Up"], PUMPS, 2.4),
    "Fizwick Drams, Who Tastes It": _m("humanoid_caster", 13, 13, "goblin_sapper_2", "boss", "fire", ["Broken Bottle", "Hint of Lamp Oil", "The Good Stuff"], PUMPS, 2.4),
    "Chief Engineer Grix Fullbore": _m("humanoid_warrior", 14, 14, "st_venture_shredder", "boss", "physical", ["Spinning Saw", "Hot Rivets", "Full Bore"], PUMPS, 2.7),
    "What's in the Tank": _m("elemental_bruiser", 14, 14, "ug_tar_lurker", "boss", "shadow", ["Long Black Arm", "Pulled In", "Lid's Come Off"], PUMPS, 2.5),
    # ---------------------------------------------------------------- the Long Drop
    "Hoarding Crayfish": _m("beast_large", 10, 12, "md_pale_crayfish", "bruiser", "physical", ["Claw", "That's Mine", "Pinned"], DROP),
    "Blind Drop-Eel": _m("beast_fast", 10, 12, "md_blind_eel", "beast", "nature", ["Feels You Out", "Quick Bite", "Slimed"], DROP),
    "Grandfather Whisker": _m("beast_large", 12, 12, "md_boss_fish", "boss", "nature", ["Gulp", "Stirs Up the Mud", "He Was Asleep"], DROP, 2.3),
}
HEAVY = {"Shift-Boss Nettie Clamp": "Back to Work", "Number Four": "Downstroke", "The Blockage": "Fell Out All at Once", "Fizwick Drams, Who Tastes It": "Bottle Over the Head",
         "Chief Engineer Grix Fullbore": "Measure Once", "What's in the Tank": "Everything It's Swallowed", "Grandfather Whisker": "Tail Like a Barn Door"}
HEROIC_ONLY = ("What's in the Tank",)
TABLES = {BED: {"open_zone": {"Dry-Dock Crab": 4, "Bedwater Snapper": 3, "Stranded Eel": 3}, "subzones": {
    "The Near Bank": {"Dry-Dock Crab": 5, "Stranded Eel": 3}, "The Sandbars": {"Dry-Dock Crab": 4, "Bedwater Snapper": 4, "Stranded Eel": 3, "Old Flat-Bottom": 0},
    "The Narrows": {"Mud-Lark Leech": 4, "Bedwater Snapper": 3, "Purser Glint, Still Collecting": 0}, "Keel-Up": None,
    "The Hanging Reeds": {"Reed Lurker": 5, "Mud-Lark Leech": 3}, "The Drip": {"Runaway Puddle": 5, "Reed Lurker": 3, "The One That Got Away": 0},
    "The Far Bank": {"Razormane Dowser": 4, "Razormane Bed-Runner": 4}, "The Pumps": {"Bedminer": 5, "Works Guard": 4, "Overseer Tinny Vox": 0},
    "The Oxbow": {"Bedminer": 4, "Runaway Puddle": 3}}}}
NODES = {"underbed": {"slots": 20, "active_percent": 0.45, "table": {"ore_copper": 4, "ore_tin": 2, "ore_weakstone": 2, "ore_rough_iron": 2, "herb_earthroot": 3, "herb_mageroyal": 2, "herb_bruiseweed": 1, "wood_ashwood": 2},
                      "fishing": {"slots": 9, "active_percent": 0.7, "table": {"fish_longjaw_mud_snapper": 3, "fish_loch_frenzy": 3, "fish_bristle_whisker_catfish": 4, "fish_slitherskin_mackerel": 2}}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The One That Got Away": [("Bent Fishhook", "main_hand", "of the Tiger", _w("dagger"), A), ("Eelskin Leggings", "legs", "of the Monkey", _a("leather"), A),
                              ("Waders of the Patient Angler", "feet", "of the Restorer", _a("cloth"), H), ("Ring Out of an Eel", "ring", "of the Owl", None, I)],
    "Old Flat-Bottom": [("Moss-Backed Shield", "off_hand", "of the Defender", _w("shield"), S), ("Snapper-Beak Cudgel", "main_hand", "of the Champion", _w("mace_1h"), S),
                        ("Barnacled Girdle", "waist", "of the Eagle", _a("mail"), X), ("Slow and Steady", "neck", "of the Restorer", None, H)],
    "Purser Glint, Still Collecting": [("Glint's Ticket Punch", "main_hand", "of the Monkey", _w("dagger"), A), ("Drowned Purser's Coat", "chest", "of the Sorcerer", _a("cloth"), I),
                                       ("Cash-Box Key", "neck", "of the Owl", None, I), ("Ferryman's Cuffs", "wrist", "of the Prophet", _a("cloth"), H)],
    "Overseer Tinny Vox": [("Tinny's Megaphone", "off_hand", "of the Invoker", None, I), ("Quota-Beater", "two_hand", "of the Champion", _w("mace_2h"), S),
                           ("Steel-Capped Boots", "feet", "of the Defender", _a("plate"), S), ("Overseer's Good Gloves", "hands", "of the Hunt", _a("mail"), A)],
    "Shift-Boss Nettie Clamp": [("Nettie's Short Saw", "main_hand", "of the Champion", _w("sword_1h"), S), ("Clocking-In Gloves", "hands", "of the Owl", _a("cloth"), I),
                                ("Triple-Shift Jerkin", "chest", "of the Monkey", _a("leather"), A), ("Whistle on a String", "neck", "of the Defender", None, S)],
    "Number Four": [("Number Four's Crank", "two_hand", "of the Champion", _w("mace_2h"), S), ("Pressure-Plate Leggings", "legs", "of the Defender", _a("plate"), S),
                    ("Gasket Bracers", "wrist", "of the Eagle", _a("mail"), X), ("Valve-Wheel Band", "ring", "of the Restorer", None, H)],
    "The Blockage": [("Plunger of Last Resort", "two_hand", "of the Restorer", _w("staff"), H), ("Boots That Were in There", "feet", "of the Tiger", _a("leather"), A),
                     ("Unidentified Cowl", "head", "of the Sorcerer", _a("cloth"), I), ("Somebody's Good Buckle", "waist", "of the Champion", _a("plate"), S)],
    "Fizwick Drams, Who Tastes It": [("Corkscrew Wand", "ranged", "of the Invoker", _w("wand"), I), ("Taster's Apron", "chest", "of the Prophet", _a("cloth"), H),
                                     ("Bottle-Glass Shoulders", "shoulder", "of the Hunt", _a("mail"), A), ("Fizwick's Second-Best Flask", "off_hand", "of the Restorer", None, H)],
    "Chief Engineer Grix Fullbore": [("Fullbore Rifle", "ranged", "of the Hunt", _w("gun"), A), ("Grix's Riveting Hammer", "main_hand", "of the Physician", _w("mace_1h"), H),
                                     ("Shredder-Plate Breastplate", "chest", "of the Defender", _a("plate"), S), ("Chief Engineer's Goggles", "head", "of the Owl", _a("leather"), Y)],
    "What's in the Tank": [("Arm Out of the Tank", "two_hand", "of the Invoker", _w("staff"), I), ("Tank-Black Cloak", "back", "of the Tiger", _a("cloth"), A),
                           ("Drowned Rigger's Hauberk", "chest", "of the Hunt", _a("mail"), A), ("Lid-Iron Pauldrons", "shoulder", "of the Champion", _a("plate"), S)],
    "Grandfather Whisker": [("Whisker as Long as You Are", "two_hand", "of the Tiger", _w("polearm"), A), ("Swallowed Wedding Ring", "ring", "of the Prophet", None, H),
                            ("Pond-King's Mantle", "shoulder", "of the Sorcerer", _a("cloth"), I), ("Hundred-Hook Hauberk", "chest", "of the Eagle", _a("mail"), X)],
}
LORE = {
    PUMPS: "The Venture Company found a whole river going past over their heads, and it wasn't nailed down. They've put nine pumps in the old oxbow, and they're sucking the Southfury out of the roof and selling it by the bottle.",
    DROP: "It's the deepest hole in the river. Everything that anybody ever dropped in the Southfury rolled down into it in the end, and something down there has been sorting through it.",
    "Shift-Boss Nettie Clamp": "Nettie hasn't been above ground since the job started, and neither has anybody who works for her. When she blows her whistle everyone comes running, and they come running at you.",
    "Number Four": "There are nine pumps. Number Four's the one that kept breaking down, so they gave it arms and told it to fix itself. It lets off steam when it's upset, and it's always upset.",
    "The Blockage": "It's mud, and weed, and boots, and most of a cart. It got stuck in the main intake last month, and by the time they'd fetched a long pole it had learnt to hold on.",
    "Fizwick Drams, Who Tastes It": "Fizwick checks every batch himself. The trouble is that he checks it for everything they put in the river as well, and he hasn't been able to feel his face since the summer.",
    "Chief Engineer Grix Fullbore": "Grix worked out how to drain a river, and nobody asked him what happens to the people who drink from it, so he never brought it up. He built the machine that he's sitting in, and he built it for tunnels.",
    "What's in the Tank": "Tank Nine was full before they'd finished connecting it. Nobody's got a plan of the works with anything in Tank Nine, and nobody's been sent to look since the last person who was.",
    "Grandfather Whisker": "He was a small fish when the Southfury was a small river. He came down with the bed and landed in the deepest part of it, and he's got everything that you ever lost.",
}
TOWN = dict(
    map=UB, inn="ub_innkeeper", trainers={"ub_fisher": ["fishing", "cooking"]},
    box=("mailbox_ub_innkeeper", (108, 41), "assets/tiles/market/props/mailbox_orc.png", "This is Keel-Up's mailbox. It's screwed on the right way up, and it's the only thing here that is."),
    vendors={
        "ub_innkeeper": ("Innkeeper Bosun Marl", "tauren", "male", 27, "down", 12, False, ["meal_trailbread", "drink_barley_beer", "mushroom_broth", "cook_flour", "cook_spice", "cook_mushroom", "cook_roots", "cook_water", "salt"],
                         "The beds are on the ceiling, because that's where they were bolted. You get used to it. You climb in, you strap in, and nobody's ever fallen out of the same one twice. I can bind your hearth here if you'd like."),
        "ub_shop": ("Quill Stackpole", "goblin", "female", 14, "down", 12, False, ["healing_potion_standard", "mana_potion_standard", "clasped_traveling_bag", "buckled_saddlebag", "beast_lure_lesser", "parchment", "vial_empty"],
                    "Everything I've got came out of the river. It falls down here, I give it a wipe, and I put a price on it. If you see something that's yours then I'm very sorry, and it's still that price."),
        "ub_smith": ("Boilermaker Hurna", "tauren", "female", 21, "left", 13, True, ["whetstone", "flux_weak", "coal"],
                     "I was mending the ferry's boiler when she went over. I've still got the spanner in my hand, look. I've put it down since, but I didn't feel right about it."),
    },
    people={
        "ub_ferryman": ("Ferryhand Osk'ari", "troll", "male", 22, "right", "You come down de steps all right, den? I meet everybody who come down. It used to be I ask dem where dey goin'. Now I tell dem where dey are, and it take a lot longer."),
        "ub_captain": ("Captain Mogra Halfkeel", "orc", "female", 34, "down", "She's the Second Wind, and I'm still her captain. She's got a hull, she's got a crew, and she's got forty passengers who haven't arrived yet. All that's happened is that she's the other way up."),
        "ub_fisher": ("Old Tazjin", "troll", "male", 35, "up", "You t'row it up, mon, and I mean up. Den you wait. When you get a bite, step to de side, 'cause de fish is comin' down and he's comin' down fast. I'll teach you, if you got a hat."),
        "ub_cook": ("Galley-Cook Wenna", "human", "female", 33, "right", "It's fish again, and it was fish yesterday as well. On Sundays I cut it into a different shape."),
        "ub_teller": ("Passenger Dunstan Pike", "human", "male", 41, "left", "I've got a ticket for the far side. It cost me four coppers, and I'm not getting off until we're there. My wife says that we've stopped. I've told her that it's a slow bit."),
        "ub_mudlark": ("Ezzie the Mudlark", "goblin", "female", 19, "down", "Do you know how much people drop in a river? It's all down here! I've got nine hundred spoons. I've got a cannon. I've got a leg, and it's a very nice leg, and it's oak."),
        "ub_listener": ("Rain-Listener Ahote", "tauren", "male", 31, "left", "This is the only place where the river still comes through. I count the drops. Last winter I couldn't, because it was a waterfall. Today I'm up to six thousand, and I started at breakfast."),
        "ub_deserter": ("Rigger Sprock Two-Lunches", "goblin", "male", 17, "down", "I don't work there any more. I walked out. Well, I walked over here, and then I sat down, and nobody's come to fetch me yet. I had a good job. I was on Number Four."),
        "ub_scout": ("Plainswalker Teyra", "tauren", "female", 16, "right", "That way's up to the Barrens. The Razormane have been coming down it with forked sticks, looking for water. They're not wrong, you know. They're only looking in the wrong direction."),
        "ub_guard": ("Bilge-Guard Rokta", "orc", "male", 38, "right", "I guard the bilge. It's on top now, so I've got a very good view."),
        "ub_bell": ("Bellwoman Ida Frome", "human", "female", 44, "down", "I ring it when there's something big going over. You look up, and it all goes dark, and there's this great slow belly with weed on it. Then it's past, and everybody lets their breath out."),
        "ub_smuggler": ("Jasper Coyle, Who Isn't Here", "human", "male", 45, "left", "You haven't seen me, and I haven't got any boxes. If I did have some boxes, then they'd be the ones that I dropped off the bridge last spring with somebody chasing me. Have you seen any boxes?"),
        "ub_naturalist": ("Naturalist Pim Wetherby", "gnome", "male", 11, "down", "It's the turtles that I came for! They've walked along the bottom of rivers for a million years, and they looked up, and there wasn't one. They don't seem to mind. I've been asking them about it."),
    })

CAPTAIN, FERRY, INN, SHOP, SMITH, FISH, COOK, PIKE, EZZIE, AHOTE, SPROCK, TEYRA, ROKTA, IDA, COYLE, PIM = (
    "ub_captain", "ub_ferryman", "ub_innkeeper", "ub_shop", "ub_smith", "ub_fisher", "ub_cook", "ub_teller", "ub_mudlark", "ub_listener", "ub_deserter", "ub_scout", "ub_guard", "ub_bell", "ub_smuggler", "ub_naturalist")
HUB_GIVERS = {CAPTAIN, INN, SHOP, SMITH, FISH, COOK, PIKE, EZZIE, ROKTA, IDA, "razorhill_elder_orc", "crossroads_runner"}
FACTIONS = {FISH: "darkspear_tribe", FERRY: "darkspear_tribe", AHOTE: "thunder_bluff", TEYRA: "thunder_bluff", INN: "thunder_bluff", SMITH: "thunder_bluff", EZZIE: "steamwheedle_cartel", SHOP: "steamwheedle_cartel", SPROCK: "steamwheedle_cartel"}
DEFAULT_FACTION = "orgrimmar"
STARTER_DROPS = {"Works Guard": [("ubq_bottle", "Bottle With a Label On", "It's got a picture of a waterfall on it. The label says, 'Genuine Southfury River. Still Wet. Four Silver.' There's a small fish in the bottom, looking at you.", 0.25)]}
STARTER_IDS = {"ubq_bottle": "ub_still_wet"}
FETCH_DROPS = {
    "Stranded Eel": [("ubq_eel", "Good Length of Eel", "It's as long as your arm and it hasn't stopped wriggling, which the cook says is how you know.")],
    "Dry-Dock Crab": [("ubq_rivet", "Ferry Rivet", "A big iron rivet with SW stamped on the head. The crabs have been eating the ferry, a rivet at a time.")],
    "Mud-Lark Leech": [("ubq_spoon", "Somebody's Spoon", "It's silver, and it's got a rose on the handle. You found it inside a leech, so you'll want to give it a wash.")],
    "Razormane Dowser": [("ubq_stick", "Forked Stick", "A hazel stick with a fork in it. It's pointing straight up, and it's quivering.")],
    "Bedminer": [("ubq_shift_card", "Clocking-In Card", "It's got a name on it, and a hundred and six shifts in a row, and no gaps.")],
    "Hoarding Crayfish": [("ubq_lost", "Lost Property", "A thimble, or a boot, or a good knife. Somebody leaned over the side of a boat once, and said a bad word, and this was why.")],
}
CALLED = {}


def k(target, n, zone=U):
    return kill(target, n, zone=zone)


def ex(x, y, label, radius=5, zone=U):
    return _explore(x, y, label, zone=zone, radius=radius)


#EXTRA-START
FINCH, WILF, PERPETUA = "ub_birdcage", "ub_asker", "ub_green_lady"
#: three passengers who got where they were going: they stand in other maps (tools/levelling_zone.py elsewhere)
ELSEWHERE = {
    FINCH: ("crossroads", (50, 58), ("Halloran Finch, With a Birdcage", "human", "male", 48, "left", "Her name's Philippa. She'll say good morning to you, and then tomorrow she'll say it to somebody else in your voice. You get used to it. I've had conversations with myself that I wasn't in.")),
    WILF: ("orgrimmar", (108, 87), ("Wilf Tansley, Who's Got a Question", "human", "male", 60, "right", "Why's it all red? Is it always this hot? What's that wolf called? They told me that I ask too many questions, and I said, 'How many's too many?'")),
    PERPETUA: ("quiet_kingdom", (152, 119), ("Perpetua Vale", "human", "female", 62, "right", "I'm behind the gentleman with the dog. I'm not dead, no. I did explain, and they were very nice about it. One of them's holding my hat.")),
}
HUB_GIVERS |= {FINCH, WILF}
FIGHTS = {
    "ub_the_stern": dict(zone=BED, at=[146, 122], radius=5, level=10, waves=[["Dry-Dock Crab", "Dry-Dock Crab"], ["Dry-Dock Crab", "Bedwater Snapper"]], where="the ferry's stern on the Sandbars",
                         intro="You put your head inside the stern. Two crabs stop chewing, and they look at you with a rivet each.", between=["The rest of the luggage gets up. It was sitting on a snapper."],
                         won="It's quiet in the stern. There are three suitcases here with the names scratched off, and all three of them are empty."),
    "ub_first_shift": dict(zone=BED, at=[42, 36], radius=5, level=12, waves=[["Bedminer", "Bedminer"], ["Works Guard", "Bedminer"]], where="the old oxbow, north-west of Keel-Up",
                           intro="There are nine pumps, and pipes going up into the river. Somebody shouts, \"You're not on the rota!\" and blows a whistle.", between=["The second shift's come early. They don't look pleased about it."],
                           won="The whistle rolls away down the bank. Behind you the pumps go on, thump, and thump, and thump."),
    "ub_top_bunk": dict(zone=BED, at=[104, 43], radius=4, level=11, waves=[["Runaway Puddle", "Runaway Puddle"], ["Runaway Puddle", "Runaway Puddle"]], where="the hull of the Second Wind, in Keel-Up",
                        intro="You thump on the hull. There's a slosh, and a porthole opens, and somebody throws themselves out of it.", between=["Two more come out of the window after them. One of them's got a pillow."],
                        won="They run off down the shingle, and they're giggling. It's all gone quiet upstairs, apart from the lady in number six."),
    "ub_leech_in_a_hat": dict(zone=BED, at=[128, 74], radius=5, level=11, waves=[["Mud-Lark Leech", "Mud-Lark Leech"], ["Mud-Lark Leech", "Reed Lurker"]], where="the Narrows, between Keel-Up and the Sandbars",
                              intro="There's a box lid, and there's another one. Then the hat turns round, and it's got a leech in it.", between=["Something bigger comes out of the reeds. It isn't wearing anything, and it looks as if it minds."],
                              won="The one with the veil goes off down the river bed, very slowly, with its nose in the air. You haven't got the heart."),
}
#: (label, answer). The ids an objective names are the right ones; the rest are there to be wrong
TOPICS = {
    "ub_low_water": {
        "the_mess": ("\"How much have we lost?\"", "Six thousand and... oh. Oh, no. I had it, and now I haven't.\n\nIt's all right, it's in the pebbles. I put a black one in the basket for every thousand, and a red one for every hundred, and I keep the rest in my hand. There are six black ones, and one red one, and I'm holding nine. What does that make it? I can't do it when I'm being looked at."),
        "the_6190": ("\"It's six thousand, one hundred and ninety.\"", "That doesn't sound right. I'd have run out of hands. Try the last ones again, the ones that I'm holding."),
        "the_count": ("\"It's six thousand, one hundred and nine.\"", "Six thousand, one hundred and nine. That's it! That's where I was.\n\nLast year, by this time of day, I'd have been past nine thousand. Do you see? I've been hoping that I'd counted wrong."),
        "the_619": ("\"It's six hundred and nineteen.\"", "If it was only that then I'd have the afternoon off. The black ones are thousands. It's the red one that's the hundred."),
    },
    "ub_two_lunches": {
        "ask_pumps": ("Ask him about the pumps.", "What pumps? I don't know anything about any pumps. Who's asking? Are you from head office?\n\nHe pulls his hat down, and he looks at his soup."),
        "ask_ok": ("Ask him if he's all right.", "I'm fine! I'm having my lunch. I'm having both of my lunches. Can't a fella sit on a rock?\n\nHe goes back to the soup. He was nearly going to say something."),
        "offer_money": ("Offer him some money.", "Oh, that's how it is. That's how they got me the first time.\n\nHe turns round, so that you've got his back."),
        "say_nothing": ("Sit down next to him, and don't say anything.", "You sit. He eats his soup. The river goes by overhead, and it goes thump, and thump, and thump.\n\nAfter a long while he says, \"It's a third, isn't it? I did the sums before they switched it on. I told them it'd be a third. They said, 'That's great, Sprock.'\""),
    },
    "ub_forty_three": {
        "the_birdcage": ("\"Who was the first one?\"", "It was a man, on his own, with a birdcage. He was limping, and he was talking to the bird, and the bird was talking back. I heard him say, 'Mind the step, Halloran,' and it wasn't him who said it."),
        "the_question": ("\"And who was with him?\"", "A young fellow, all elbows. He asked me how far it was, and I told him. He asked me how I knew. He asked me what the grass was called. I'd got as far as the third kind of grass before I noticed that he'd gone. Somebody up ahead was shouting, 'Wilf!'"),
        "the_green_lady": ("\"What about the third?\"", "She came by herself, a good while after. She was a tall lady in green, very straight, and she'd carried her own case all that way and hadn't got a mark on her. She thanked me. She asked if I knew where a person could get a boat to the north. I said that she'd want the tower ship. 'Thank you,' she said. 'I'm expected.'"),
    },
    "ub_the_bird_heard": {
        "listen": ("Listen to the bird.", "\"Is it far? Is it far?\" says Philippa. \"Which way to the big gate? Mind the wolf! Mind the wolf! Why's it all red? What's the drag? What's an auction? Zug zug! Is it far?\"\n\nThen she puts her head under her wing, and she says 'Wilf, will you give it a rest', in Halloran's voice."),
        "undercity": ("\"He's gone to Undercity.\"", "\"Wrong!\" says Philippa. She says it with a great deal of pleasure.\n\n\"There's not a lot of red in Undercity,\" says Halloran. \"It's mostly green. I shouldn't think that there's a wolf, either.\""),
        "ratchet": ("\"He's gone to Ratchet.\"", "\"Wrong! Wrong!\"\n\n\"There's no gate at Ratchet,\" says Halloran. \"You just sort of notice that you're in it.\""),
        "the_bird_city": ("\"He's gone to Orgrimmar.\"", "\"Clever!\" says Philippa. \"Who's a clever one, then?\"\n\n\"Orgrimmar! Of course he has,\" says Halloran. \"He'll be stood in the Drag asking an orc how his axe works. He'll be all right. They like to be asked. Look, here's a feather, she's let you have one. She doesn't do that.\""),
    },
    "ub_when_will_we_get_there": {
        "was_it_me": ("\"No. It wasn't you. The whole world fell down that morning.\"", "The whole world? Not only our bit?\n\nHe's quiet for longer than you'd think he could be. Then he says, \"I'm sorry about the world. But I'm ever so glad.\""),
        "are_we_there": ("\"You're here. This is where the boat was going.\"", "Is it? Is this it? I thought there'd be a sign.\n\nHe has a proper look round, at the red walls, and at the wolf, and at a peon who's carrying a very big fish. \"It's good, isn't it?\" he says."),
        "what_now": ("\"I don't know what happens next. Nobody does.\"", "You don't know?\n\nHe thinks about it. \"Everybody else always says 'you'll see', as if they did. So nobody knows, and they're all just walking about?\" He's starting to smile. \"That's much better,\" he says."),
    },
    "ub_the_big_slow_one": {
        "look": ("Look up.", "It's dark, and it's long, and it's flat at both ends. It's going very slowly, and it's going dead straight. There's weed on its belly. There's one yellow light at the back of it, and somebody's put a kettle next to the light."),
        "a_croc": ("\"It's the crocolisk with one eye.\"", "I did wonder. But he wriggles, that one, he never goes straight. And he's not flat at the front, he's all teeth at the front. And what would he want with a kettle?"),
        "a_shoal": ("\"It's the silver shoal.\"", "It's not silver, dear. And did it turn left? They always turn left."),
        "the_shadow": ("\"It's the barge.\"", "It can't be, it's only Thursday... Is there a kettle? There is! Oh, then it's the barge. He's got the kettle on. Well, that's two days late, that is, or it's five days early.\n\nNow I've got to ring, and I ring once for a fish, twice for a croc, three times for the barge, and four if it's stopped."),
        "ring_one": ("\"Ring it once.\"", "That's for a fish! They'd all come out with frying pans."),
        "ring_four": ("\"Ring it four times.\"", "It hasn't stopped, has it? No, there it goes. If I rang four then the captain would have her boots on."),
        "how_many_rings": ("\"Ring it three times.\"", "She rings it three times. All over Keel-Up the doors open, upside down, and people come out and look up. It all goes dark. Nobody says anything. Then it's past, and somebody claps."),
    },
}


def stand(fight_id, label):
    return {"type": "fight", "target": fight_id, "count": 1, "label": label}


def ask(*topics):
    return {"type": "dialogue", "topics": list(topics)}


def steps(rows, label, zone=U, wrong=None, r=3):
    return {"type": "steps", "zone": zone, "label": label, "spots": [dict(x=x, y=y, text=t, r=r) for x, y, t in rows], **({"wrong": wrong} if wrong else {})}


def gather(item, n):
    return {"type": "gather", "target": item, "count": n}


def explore_in(x, y, label, radius, zone):
    return _explore(x, y, label, zone=zone, radius=radius)
#EXTRA-END
QUESTS = [
    # ================================================================ the ways in
    Q("ub_mind_the_step", "Mind the Step", "razorhill_elder_orc", "Riverside", 9, 11,
      "There used to be a ferry on the Southfury, and I've got a cousin on it. It went out one morning, the morning that everything came apart, and it never got to the other side. Well, last week I had a letter from her. She says that she's very well, and that "
      "she's under the river. She doesn't mean that she's drowned. She means that there's an under. There's a stair down to it now, over by the west cliffs, and I'm ninety and I've got bad knees. Would you take her these socks?",
      [deliver("ubq_socks", "Take Ulaka's socks down the stair in the west of Durotar, to Captain Mogra in the Underbed")],
      "Tell her that I've done the heels double, because she's hard on a heel.",
      "Oh, she's sent the socks! Look, she's done the heels double. You tell her that I'm wearing them, and I'm not, I'm saving them.\n\nSo you're aboard now, and you're welcome. Don't mind the furniture. Everything that was on the floor's on the ceiling, and we've agreed not to talk about the soup.",
      U, turn_in_npc_id=CAPTAIN, grant_items=carry("ubq_socks", "Ulaka's Socks", "Thick grey wool socks. The heels have been done double."), nxt="ub_the_ferry_is_late"),
    Q("ub_message_for_the_bottom", "A Message for the Bottom", "crossroads_runner", "Runner's", 10, 12,
      "I've run letters to some odd places, but this one's got me beat. It says, 'Captain Halfkeel, the Second Wind, Bottom of the Southfury.' I thought it was a joke, and then a tauren called Teyra walked in with mud up to her knees and told me how to get there. There's a hole in the east of the Barrens, "
      "short of the bridge, and it goes a long way down. I'm not paid enough for down. I'll give you what I'd have got for it.",
      [deliver("ubq_fare_letter", "Take the letter down the hole in the east of the Barrens, to Captain Mogra in the Underbed")],
      "If there's really a boat down there then I want to hear about it, and if there isn't, I don't.",
      "It's from the ferry company. They'd like to know why we're late.\n\nI'll write back. I'll say that we've had some weather.",
      U, turn_in_npc_id=CAPTAIN, grant_items=carry("ubq_fare_letter", "Letter to the Second Wind", "The envelope says 'Bottom of the Southfury'. Somebody's crossed that out, and somebody else has written it back in."), nxt="ub_the_ferry_is_late"),
    # ================================================================ the captain's chain
    Q("ub_the_ferry_is_late", "The Ferry's Late", CAPTAIN, "Second Wind", 9, 11,
      "I've got forty passengers and I had forty-three. When she went over, the stern came off, and it's lying out on the sandbars to the south with three people's luggage in it. I'd go myself, but a captain doesn't leave her ship, and I'm not starting now because it's dry. Go and have a look at it for me. I ought to say that there's something eating it. "
      "You can hear it from here at night, and it sounds like somebody having toast.",
      [stand("ub_the_stern", "Look inside the ferry's stern on the Sandbars, and see off whatever's eating it")],
      "Follow the river. I know, but you'll see what I mean. It's all still there, it's only the wet that's gone.",
      "There was nobody in it? Then they got out, and if they got out then they walked, and that's good news.\n\nI'll put them down as late. I'm not putting them down as anything else.",
      U, nxt="ub_low_water"),
    Q("ub_low_water", "Low Water", CAPTAIN, "Tidewatcher's", 10, 12,
      "Look up for me, and do it properly. When we first came down here you couldn't see the sun through that. Now I can tell you what time it is. The river's getting thinner, and it isn't the season, because I've had thirty of its seasons. There's an old tauren down at the Drip called Ahote, and all that he does is count. Go and ask him how much we've lost. If you make him lose his "
      "place, then you'll have to help him find it again. He does it with pebbles.",
      [ask("the_count")],
      "He's a bit slow to answer. He'll be in the middle of a number.",
      "Then it's down by a third. A third of the whole river, since the spring.\n\nIt isn't drying up. Rivers get slower when they dry up. This is going faster, it's in a hurry to get somewhere, and it's going that way.",
      U, turn_in_npc_id=AHOTE, nxt="ub_the_wrong_way"),
    Q("ub_the_wrong_way", "The Wrong Way", AHOTE, "Rain-Listener's", 11, 13,
      "Water's a simple thing. It wants to go down, and it'll take any road that does. So when I see the river overhead bending to the north, uphill, I know that somebody's asked it to. There's an old oxbow up there past the ferry. The river gave it up a hundred years ago. "
      "I can hear it from here when the wind drops, and it goes thump, and thump, and thump. Walk up there and see what's making that noise. If somebody blows a whistle at you, then you've found it.",
      [stand("ub_first_shift", "Find what's thumping in the old oxbow, north-west of Keel-Up")],
      "I'd come with you, but then I'd lose my place.",
      "So it's pumps, and there are nine of them. Of course there are. There's a river going by, and it's free, and somebody couldn't stand it.\n\nThis is the Venture Company. I've met them on the plains. They don't hate anybody, and that's what makes it so hard to talk to them.",
      U, nxt="ub_two_lunches"),
    Q("ub_two_lunches", "Two Lunches", AHOTE, "Oxbow", 11, 13,
      "There's a goblin sitting on a rock, up on the way to those pumps, and he's been there since yesterday. I took him some soup. He told me that he doesn't work there any more, and then he put his hard hat back on. I think that there's something he'd like to say. You've got a kinder face than I have, so take him a second bowl. Give him the soup first. Then don't ask him anything. "
      "That's how I get everything I know.",
      [deliver("ubq_soup", "Take a second bowl of soup to Rigger Sprock, on the path to the Pumps"), ask("say_nothing")],
      "It'll feel like a long time. It's never as long as you think.",
      "All right, listen. I put those pumps in. I thought it was for a town. I thought somebody was thirsty! They're putting it in bottles, and they've got a fella who does the labels.\n\nIs there any more of that? It's always the fish one. It's good, though.",
      U, turn_in_npc_id=SPROCK, grant_items=carry("ubq_soup", "Second Bowl of Soup", "It's fish. There's a lid on it, and the lid's a hat."), nxt="ub_righty_tighty"),
    Q("ub_righty_tighty", "Righty Tighty", SPROCK, "Valve-Turner's", 12, 14,
      "You can't just smash a pump. I mean, you can, and then it takes your head off. There are four big valves out there in the works, and you've got to shut them in the right order, or the pressure's got nowhere to go and it comes out of the first one again. I had a rhyme for it. 'Start at the crane, and it won't cause you pain. The pipes come next, where the four of them meet. Then the well with the hat on, by the old goblin's seat. "
      "And last is the still, where the hooch used to be, and if you've done it right you'll be home for your tea.' There's no goblin's seat now. I was sitting on it.",
      [steps([(44, 37, "The wheel by the crane turns, and it stops with a clunk."), (40, 27, "All four pipes shudder, and then they go quiet."), (22, 33, "The well coughs up its steam and dies away. There's one to go."),
              (22, 54, "The still gives one long sigh. Number four's shut, and nothing's blown up.")], "Shut the four valves at the Pumps, in the order of Sprock's rhyme",
             wrong="That wasn't the one. There's a bang, and every wheel you've shut spins back open. You'll have to start again at the crane.")],
      "If anybody asks, you're from head office. They're all scared of head office.",
      "You did it! I heard them go, one, two, three, four, and nobody's head came off.\n\nThat rhyme was meant as a joke. I used to sing it on nights. Nobody down there ever laughed at it, and I should have left that day.",
      U, nxt="ub_turn_it_off"),
    Q("ub_turn_it_off", "Turn It Off", CAPTAIN, "Southfury", 12, 14,
      "I've been a ferrywoman since I was twelve years old, and I never owned one cup of that river, because you can't. You go across it, and you say thank you, and you leave it for the next one. Sprock's got the valves. What's left is Number Four, which won't stop because nobody's ever told it how, and then Chief Engineer Grix Fullbore, who could stop it tomorrow "
      "and won't. Take some friends. Go through the Pumphouse from one end to the other, and turn it off.",
      [boss("Number Four", P_), boss("Chief Engineer Grix Fullbore", P_)],
      "He'll tell you that it's only water. When he does, I want you to think about whoever lives downstream.",
      "Do you hear that? I don't either. There's no thump.\n\nIda's going to ring the bell tonight, and everybody's going to come out and look up. It won't come back all at once. But it's got so little to do, a river, and it's got such a long time to do it in. This was the company's, and I think that they owe you a fare.",
      U, elite=True, nxt="ub_forty_three", requires_quests=["ub_righty_tighty"]),
    Q("ub_forty_three", "Forty-Three", CAPTAIN, "Passenger's", 12, 14,
      "I've had a word from Plainswalker Teyra, out on the Far Bank. Three people walked past her on the day that we came down. They had suitcases. She pointed them up the hole to the Barrens, and she never thought to mention it, because she says that nobody asked. So that's forty, and that's three. Would you go over there and get it out of her? I've got a log to fill in, and I'd like their names in it.",
      [ask("the_birdcage", "the_green_lady", "the_question")],
      "I want their names, if she's got them. If she hasn't, then I'll have what they were wearing.",
      "A man with a birdcage, a tall lady in green, and a young fellow who wouldn't stop asking when we'd get there. That's all three. They all went up, and they didn't go together.\n\nIf your captain wants more than that then somebody'll have to go after them. I'd start with the birdcage. You don't forget a birdcage.",
      U, turn_in_npc_id=TEYRA, nxt="ub_the_man_with_the_birdcage"),
    # ================================================================ the long way across: the Barrens, Orgrimmar, and over the sea to the Quiet Kingdom
    Q("ub_still_wet", "Still Wet", "item:ubq_bottle", "Bottled", 12, 14,
      "It's a bottle of the Southfury with a label on it, and there's a small fish in the bottom that's looking at you. The fish would like to go home. The Rain-Listener at the Drip would know how you put a piece of river back.",
      [deliver("ubq_bottle", "Take the bottle to Rain-Listener Ahote, at the Drip")],
      "The fish is still looking at you, and it's stopped blinking, if it ever did.",
      "Give it here, and mind the fish. Now, you take the cork out, you hold it up as high as you can, and you wait for it to remember which way it goes.\n\nDid you see that? It fell up! Four silver, they wanted. I'd have paid forty to see that again.",
      U, turn_in_npc_id=AHOTE),
    # ================================================================ Keel-Up
    Q("ub_different_shape", "A Different Shape", COOK, "Galley", 9, 11,
      "I had a menu. I had nine things on it, and there was a pudding. Now it's whatever falls out of the roof. But I was talking to old Tazjin, and he says that there are eels stuck out on the bars that came down with us and never got back up. I could do them in vinegar! I could do them in a pie, and it wouldn't taste of anything we've had since the spring.",
      [fetch("ubq_eel", 6)],
      "Hold them behind the head, and don't let them talk you out of it.",
      "Look at them! They're practically a different animal.\n\nPie on Sunday, then. Don't tell the passengers, I'd like to see their faces. Mister Pike's going to think that we've arrived.",
      U),
    Q("ub_eating_the_ferry", "They're Eating the Ferry", SMITH, "Rivet-Holder's", 9, 11,
      "I count the rivets every night. It's how I get to sleep. There were four thousand and twelve in this hull when I signed on, and last night there were three thousand, nine hundred and sixty. It's the crabs. I put a dab of red paint on every rivet on the port side, and this morning there was a trail of it going out of town. I want to know where they're taking them! Start at the lamp where the path goes down, "
      "and follow the red until it stops.",
      [steps([(126, 58, "There's a dab of red paint on a stone, and another one further on."), (131, 82, "There's more red here. Something's been dragged through here, sideways."), (138, 108, "The paint goes round a rowboat, twice. They were lost."),
              (168, 114, "You've found it. It's a heap of rivets as high as your knee, and they've been sorted by size.")], "Follow the red paint from the east side of Keel-Up"),
       fetch("ubq_rivet", 2)],
      "I need two of the big ones back tonight, whatever you find, because she's started to groan.",
      "They'd sorted them by size? Well, that's better than my last apprentice.\n\nI'll tell you what I think. I think that they're building something. I'm not going to stop them. I'll leave a bucket of the bent ones out by the lamp, and we'll see what we get.",
      U),
    Q("ub_nine_hundred_spoons", "Nine Hundred Spoons", EZZIE, "Mudlark's", 10, 12,
      "All right, so people drop spoons, and I pick up spoons, and that's been fine for everybody. Then the leeches got into it. I don't know why. I think they like the shine! You find one that rattles, and you've found a leech with a canteen of cutlery in it. I'm so close to a full set of the ones with the rose on. I've got eleven. There's one missing, and it's going to be in the very last leech that you look in, because it always is.",
      [fetch("ubq_spoon", 1)],
      "Give them a shake first. If it rattles, that's a good one.",
      "It's the rose! That's all twelve! Hang on, there's a name on the back of this one. It says, 'Marta and Edwin, Farthing Farm.'\n\nThey belonged to somebody. I mean, I knew that they did. But she had a name, and she had a farm, and she had a husband who said, 'You sit down, I'll do the washing up.' Oh, I can't keep these.",
      U, nxt="ub_marta_and_edwin"),
    Q("ub_things_you_dropped", "Things You Dropped", EZZIE, "Lost and Found", 10, 12,
      "There's a hole past the sandbars. It's called the Long Drop, and everything that's too good to stop on the way ends up at the bottom of it. There's rocking chairs down there! There's a globe! And there's a book, and that's what I want. It's the purser's book. He wrote down everything that anybody ever lost off that ferry, and who lost it, and if I had that then I could do it properly. I could give it all back. It'll be down in the bend, with the good stuff. "
      "Have a look round while you're there, and tell me what else they've got.",
      [explore_in(52, 104, "Find the heap of lost things in the Long Drop", 7, L_), fetch("ubq_lost", 1)],
      "Something down there's got its claws round that book. They like the pictures.",
      "This is it! Look, it goes back forty years. 'One umbrella, Mister Osk. One tooth, Missus Osk.'\n\nI'm going to put a table out by the steps, with all the names facing up. You'd be surprised who walks past.",
      L_, nxt="ub_the_ring"),
    Q("ub_the_ring", "The Ring", PIKE, "Honeymooner's", 11, 13,
      "Can I ask you something, and would you keep your voice down? I dropped my wedding ring. It wasn't when the ferry went over. It was before, on the first day out, and I was showing somebody how loose it was. I haven't told her. I've had my hand in my pocket since the spring. Ezzie says that it'll have gone down the Long Drop, and that there's a great old fish at the bottom called Grandfather Whisker, and that he eats the shiny ones first.",
      [boss("Grandfather Whisker", L_)],
      "If you can't find it, then you never heard about it, and I've got a very cold hand.",
      "You've got it, that's the one! It says 'To Dunstan from Marjorie' on the inside. It smells dreadful, doesn't it?\n\nIt turns out that she's known the whole time. She just told me. She said, 'Dunstan, you've been eating your soup with your left hand since April.' Then she laughed until she had to sit down. I think we might get off this boat after all.",
      L_, requires_quests=["ub_nine_hundred_spoons"]),
    Q("ub_fishing_up", "Fishing Up", FISH, "Angler's", 10, 12,
      "Everybody tell you dat you fish down. What's down dere, eh? It's rocks, dat's what! You come and stand by me, and I show you. You find a bit of water in dis place where de light come through, and you t'row your line, and you wait, and you don't look up, because dey don't like it if you look up. You catch me t'ree mud snapper like dat, and den you know somet'ing dat nobody up dere knows. "
      "If you never held a rod before den I teach you. It cost you not'ing but your pride.",
      [gather("fish_longjaw_mud_snapper", 3)],
      "When you feel de tug, step to de left. De fish is comin' down, and he bring de weather wit' him.",
      "You got scales in your hair! Now you a proper fisherman.\n\nSit down, mon. Throw one up wit' me. De trick is you don't look at de water. You look at de fella next to you, and you tell him a story, and de fish get curious.",
      U),
    Q("ub_the_big_slow_one", "The Big Slow One", IDA, "Bell-Ringer's", 10, 12,
      "I know everything that goes over. There's the barge on Tuesdays, and the crocolisk with one eye, and a shoal of something silver that always turns left. I keep them in a book, and I ring the bell for the big ones. But my eyes aren't what they were, and there's something going over right now, and I don't like to ring for the wrong thing. Everybody comes out and looks up, you see, and then they look at me. "
      "You've got young eyes. Come and stand here, and tell me what it is.",
      [ask("the_shadow", "how_many_rings")],
      "Take your time. It's in no hurry, whatever it is.",
      "The barge, on a Thursday! Well, I never. He'll have been held up at the locks.\n\nThere she goes. You can see the man on the back of her, look, and he's having his tea, and he's got no idea. I'll put you in the book. 'Spotted by a friend.' It's got a nice ring to it, that has, and so have I.",
      U),
    Q("ub_the_top_bunk", "The Top Bunk", INN, "Hammock", 10, 12,
      "I've got a guest who won't pay, and it's a puddle. It came in under the door last night, and it got into the top bunk, and it's asked its friends. I went to turn down the covers and one of them slapped me. They're bits of the river that fell off, that's all, and they've got nowhere to be, so I do feel sorry for them. But I've had to put out nine buckets, and one of the buckets was a guest. Go and stand by the hull there and give the side a good thump. "
      "They'll come out. They won't be happy about it.",
      [stand("ub_top_bunk", "Thump on the hull of the Second Wind, and deal with whoever comes out of the top bunk")],
      "Mind the lady in number six. She's a heavy sleeper, and she's also a Runaway Puddle's idea of a pillow.",
      "They've gone, and they've left the bed drier than I've ever had it. How have they done that?\n\nThere's one that stayed. It's in a jug on the windowsill, and it's as good as gold. When you walk past it all leans over to look at you. I've called it Neville.",
      U),
    Q("ub_private_property", "Private Property", ROKTA, "Bilge-Guard's", 12, 14,
      "I can see their works from up on the keel. They've got a fence now, and there's a Works Guard every ten feet along it, and they shoot at anybody who comes for water. They shot at Tazjin! He's sixty, and he had a bucket. I've been told to guard the bilge, and I'm going to go on guarding the bilge, because I gave my word. But I'd like to know who I'm angry with. They've all got a clocking-in card with a name on it. Bring me a few of those off the Bedminers.",
      [fetch("ubq_shift_card", 4)],
      "I'm going to read every one of them out loud, and I'm going to shout.",
      "This one's called Grettle Pock, and she's done a hundred and six shifts in a row. Dinnis Shale's done two hundred. There isn't a day off on any of these.\n\nI don't think that I'm angry with who I thought I was. I don't know what to do with them now. The captain would want them for her log, as evidence. But Sprock says that if you stamp a card twice then it's a day's holiday. I'll leave it up to you, and I'll go back to the bilge.",
      U),
    Q("ub_finders", "Finders", SHOP, "Salvager's", 10, 12,
      "Here's how it works. I sell what falls, and business is slow, because what's falling is mostly puddle. But there's a wreck on the bars that I've never been round the back of, and there's a pool under the falls that nobody's put a net through, and I can't leave the shop, because Ezzie's my only customer and she's also my only thief. Go and look at them for me. You don't have to carry anything. I just want to know if it's worth getting my boots dirty.",
      [ex(150, 124, "Look round the back of the wreck on the Sandbars", 5), ex(62, 114, "Look at the pool under the Drip", 5)],
      "Count anything that's got a handle. If it's got a handle then I can sell it.",
      "Two boats, an anchor, a ship's wheel, and a very big stone with nothing the matter with it. I can work with that!\n\nI'll put the anchor in the window. Somebody's going to want an anchor. They'll walk by, and they'll say, 'You know what I've never had?'",
      U),
    # ================================================================ out on the bed
    Q("ub_do_they_mind", "Do They Mind?", PIM, "Naturalist's", 9, 11,
      "I've been following one snapper since the Tuesday before last. His name's Gerald. He's walked from that bank to this bank eleven times, and he looks up every time that he gets to the middle. I think he's checking! It's the most beautiful thing that I've ever seen. But I've got to stop and write it down, and by the time I've blown on the ink he's gone, and I've never found out where he finishes. Would you follow him for me? He's just setting off. He goes round the "
      "south side of the big rock, he has a rest by the wreck, and after that I don't know.",
      [steps([(156, 114, "Gerald sets off. He's got all day, and so have you."), (150, 126, "He stops by the wreck, and he gets his breath back."), (140, 116, "He's in the middle. He looks up, for a long time, and so do you. There's a fish."),
              (131, 98, "He walks into a little hollow in the bank, and he turns round three times. There are eggs in it.")], "Follow Gerald the turtle across the Sandbars, starting south of Pim")],
      "Don't get ahead of him. He's very sensitive about it.",
      "He's got eggs? Then he's not a he at all! Gerald's a girl!\n\nShe wasn't checking for herself, all those times. She's been going out to see if there's still a river for them to grow up in. I'm going to have to sit down. I've got to change the name on every page.",
      U),
    Q("ub_no_boxes", "No Boxes", COYLE, "Contraband", 10, 12,
      "I dropped four boxes off the Southfury bridge last spring, and I had a very good reason, and he had a crossbow. I've worked out where they'd have come down. It's the Narrows, on the way up to that ferry. I went to look for them, and I came straight back, because something was wearing one. It's all leeches down there, and I'm no good with a leech. I'm good with doors. You go and see if there's anything left, and you and me have never met.",
      [stand("ub_leech_in_a_hat", "Look for four boxes in the Narrows, and mind who's wearing what's in them")],
      "If anybody asks what was in them, then it's hats, and you didn't hear it from me.",
      "Nothing left but the lids, and the one with the veil's got a leech in it? It was hats, though. It really was! Ladies' hats, from Theramore. There's a tax.\n\nDid it suit her? I bet that it did. That was the best one. Well, I'm not going to ask for it back, not if she's happy.",
      U),
    Q("ub_forked_sticks", "Forked Sticks", TEYRA, "Dowser's", 12, 14,
      "The Razormane's wells have gone dry, and you know why, even if they don't. So they've sent their dowsers down here with forked sticks, and the sticks all point straight up, and they think that the sticks are broken, and it's making them angry. I'd talk to them if they'd let me. I've thought of another way to tell them. Get me three of the sticks. Then push them into the ground, one after another, from the pool at the Drip back to the bottom of that ladder, and leave them "
      "all pointing. Somebody over there's got to be clever enough to follow them.",
      [fetch("ubq_stick", 3), steps([(44, 112, "You push the first stick into the mud by the pool. It swings round, and it points up at the river."), (28, 106, "The second one goes in, and it points the same way."), (11, 98, "The third one's at the foot of the ladder, where nobody could miss it. It's pointing up so hard that it hums.")],
                                    "Plant the sticks from the Drip back to the ladder on the Far Bank")],
      "Go round the dowsers if they'll let you by. They won't, but I'd like you to have thought about it.",
      "There's an old one out there now, standing next to the first stick. She's looked at it, and she's looked up, and she's sat down.\n\nI think that she's laughing! I've never heard a quilboar laugh. She's calling the others over. Come away, and don't stare. It's theirs now.",
      U),
    Q("ub_the_man_with_the_birdcage", "The Man With the Birdcage", TEYRA, "Trailworn", 12, 14,
      "The one with the birdcage was limping, so he won't have got far. There's only one place in the Barrens where you can sit down and have your foot looked at, and that's the Crossroads. Take him this. It's his ticket stub. It fell out of his pocket on the way up, and I've been using it to keep my page. If he wants to know who's asking, you can tell him that there's a captain who can't close her book until he's in it.",
      [deliver("ubq_stub", "Take the ticket stub to a man with a birdcage, at the Crossroads in the Barrens")],
      "It's up the hole and west across the grass. You'll see the watchtowers before you see anything else.",
      "That's my ticket! It says 'single', look. I'd always meant to come back, but it was fourpence dearer.\n\nShe wants to know if I got there? Nobody's ever wanted to know that. You tell her that I did, and that it's very dry.",
      "crossroads", turn_in_npc_id=FINCH, grant_items=carry("ubq_stub", "Ticket Stub", "It's for the Second Wind, one way. Somebody's used it as a bookmark."), nxt="ub_the_bird_heard"),
    Q("ub_the_bird_heard", "What the Bird Heard", FINCH, "Birdcage", 12, 14,
      "I don't know where the young fellow went, but she does. This is Philippa. She came up out of that hole on my shoulder, with him walking next to us and talking the whole way, and she remembers every word that she's ever heard. The trouble is that she only says it when she likes, and she never tells you who said it. She's been doing him all morning. Have a listen, and see if you can work out where he was off to. Then take "
      "him one of her feathers, and tell him she misses him. She doesn't, but he'd like to hear it.",
      [ask("the_bird_city")],
      "Don't put your finger in there. That's how I got the limp.",
      "Philippa sent me a feather? Did she say anything? Does she say anything about me? Is he still limping? Did it hurt? How did you get here? Is it far?\n\nI'm sorry, I ask a lot of questions. Do you mind that I ask a lot of questions?",
      "orgrimmar", turn_in_npc_id=WILF, grant_items=carry("ubq_feather", "One of Philippa's Feathers", "It's bright yellow. She watched you take it, and she'll remember."), nxt="ub_when_will_we_get_there"),
    Q("ub_when_will_we_get_there", "When Will We Get There?", WILF, "Question-Asker's", 13, 15,
      "Can I ask you something? It's only that nobody ever answers me, not properly. They say 'soon', or they say 'ask your mother', and I'm twenty-six. I asked the captain when we'd get there and then the whole river fell down, and I've been wondering ever since whether that was me. So if you'd answer me three things, only three, and tell me the truth, then I'll tell you where the lady in green went. "
      "I know, because I asked her.",
      [ask("was_it_me", "are_we_there", "what_now")],
      "You can think about it first. I don't mind waiting, if I know what I'm waiting for.",
      "That's the first time that anybody's answered all of them.\n\nShe took the tower ship north, over the sea. She said that she was off to see a king, and she'd need to join the queue. She gave me this glove to hold while she found her purse, and then it was time to go, and she went. She'll have one cold hand. Would you take it to her?",
      "orgrimmar", nxt="ub_one_cold_hand"),
    Q("ub_one_cold_hand", "One Cold Hand", WILF, "Green-Gloved", 13, 16,
      "It's a long way, isn't it? You go out of the city to the zeppelin tower, and you get the ship over the sea to Undercity. Then you want a gate in the north of Tirisfal with nothing on either side of it. That's what she told me, and I asked her to say it twice. She said that on the other side there's a road with a queue on it, and that nobody'd let her in front, because fair's fair. Her name's Perpetua. "
      "She had a very straight back, and she didn't once look at the sea.",
      [deliver("ubq_glove", "Take the green glove over the sea to Perpetua Vale, by the queue in the Quiet Kingdom")],
      "Ask her if the king's nice. I'd like to know if the king's nice.",
      "You've got my glove! I've had this hand in my sleeve since the spring.\n\nI came on that ferry to say thank you to somebody. My grandmother's grandmother was warm for one winter, and it was his doing, and we've passed it down ever since: 'If you're ever over that way, go and thank the king.' I've been standing here for a fortnight. I don't mind at all. I've never been in such good company.",
      "quiet_kingdom", turn_in_npc_id=PERPETUA, grant_items=carry("ubq_glove", "Green Glove", "It's for the left hand. It smells of lavender and river."), nxt="ub_the_fare"),
    Q("ub_the_fare", "The Fare", PERPETUA, "Paid-Up", 13, 16,
      "There's one thing that's been on my conscience. I never paid. There was such a crush at the gangplank, and I thought that I'd do it on the other side, and then there wasn't another side. It's four coppers. I've carried it over a sea, and I've been afraid that I'd spend it by mistake. Would you take it back to her? Tell her that all three of us got where we were going. Tell her that it was a very good crossing, up until the end.",
      [deliver("ubq_fare", "Take Perpetua's four coppers back to Captain Mogra, in the Underbed")],
      "She'll say that it doesn't matter. You're to make her take it.",
      "Forty-one, forty-two, forty-three.\n\nThat's the log closed. Do you know, I've not shut this book since the morning that it happened? I thought it'd feel like the end of something. It only feels like we've docked. I'm going to have these four coppers framed. You've earned the crew's share, and I'll hear no argument.",
      U, turn_in_npc_id=CAPTAIN, grant_items=carry("ubq_fare", "Four Coppers", "They're wrapped up in a clean handkerchief, with a note that says 'fare'.")),
    # ================================================================ Keel-Up
    Q("ub_marta_and_edwin", "Marta and Edwin", EZZIE, "Farthing Farm", 11, 14,
      "I asked round, and I found out where it is. Farthing Farm's over the sea, in Silverpine, up in the north of it. They must have come out here on their honeymoon. You'd bring your best spoons, wouldn't you? And then you'd lean over to see a fish. I've wrapped them up, all twelve, and I've given them a polish. I've never given anything back before. I feel a bit sick. Will you take them, before I change my mind?",
      [deliver("ubq_rose_spoons", "Take the twelve rose spoons over the sea to Widow Marta, at Farthing Farm in the north of Silverpine")],
      "Go to Undercity on the tower ship, and it's south from there. If she's died, then try her anyway. It doesn't seem to stop people, over there.",
      "He dropped them. He was showing off, he'd put one on the end of his nose, and the whole case went over the side. I didn't speak to him until supper.\n\nHe walks past my window every night, you know. He never knocks. I always thought that he'd forgotten why he was coming. I'll put these on the sill, in a row, where he can see them. He'll know what they are. I think he might knock.",
      "silverpine_north", turn_in_npc_id="sp_farthing_widow", grant_items=carry("ubq_rose_spoons", "Twelve Rose Spoons", "They're silver, with a rose on every handle. They've been polished by somebody who doesn't usually."), requires_quests=["ub_nine_hundred_spoons"]),
    Q("ub_for_the_captains_log", "For the Captain's Log", ROKTA, "Evidence", 12, 14,
      "So it's the captain, then. I think that's right. She's going to write to the company, and she's going to put in every name and every shift, and she's going to ask them what they think they're doing. She writes a good letter. She once wrote to a bridge, and they moved it. If you take her the cards then she can copy them out. The Bedminers won't get them back, though, and they don't get paid for a day if they've lost their card.",
      [deliver("ubq_cards_log", "Give the clocking-in cards to Captain Mogra, as evidence")],
      "You can still change your mind, up until you've handed them over.",
      "Two hundred shifts. I had a mate who did two hundred, and he walked off the end of a pier in his sleep.\n\nI'll write it tonight. I always start with 'Dear Sirs', and after that I let them have it. This'll go all the way to the top, and somebody up there's going to have to read out these names.",
      U, turn_in_npc_id=CAPTAIN, grant_items=carry("ubq_cards_log", "Clocking-In Cards", "Four cards, four names, and not one day off between them."), requires_quests=["ub_private_property"], excludes_quests=["ub_a_days_holiday"]),
    Q("ub_a_days_holiday", "A Day's Holiday", ROKTA, "Double-Stamped", 12, 14,
      "So it's Sprock, then. I hoped that you'd say that. He's still got his stamp. He says that if a card's been stamped twice on the same day then the machine gives you the next day off, because it was built by the lowest bidder. Nobody's ever dared to try it. Take him the cards, and he'll do them all. The captain won't have anything to put in her letter, but there'll be four people down there tomorrow who wake up and don't have to get up.",
      [deliver("ubq_cards_day", "Give the clocking-in cards to Rigger Sprock, and have them stamped twice")],
      "You can still change your mind, up until you've handed them over.",
      "Oh, that's a lovely sound, that stamp! It goes 'thunk'. This one's for Grettle. She's got a sister in Ratchet, and she's not seen her in a year.\n\nI'll slip them back in the rack tonight. Do you know what they'll think? They'll think that it's a mistake, and they'll run! They won't stop running until they can see the sky.",
      U, turn_in_npc_id=SPROCK, grant_items=carry("ubq_cards_day", "Clocking-In Cards", "Four cards, four names, and not one day off between them, yet."), requires_quests=["ub_private_property"], excludes_quests=["ub_for_the_captains_log"]),
    # ================================================================ out on the bed
]
def also(qid, objs, words):
    """The other half of a quest that somebody's already written: something to kill or pick on the way."""
    q = next(q for q in QUESTS if q["quest_id"] == qid)
    q["description"] += " " + words
    q["objectives"] = q["objectives"] + objs


# ================================================================ half of the quests are kill or gather, and half of them aren't (Kyle, 24 Dec 2026)
also("ub_no_boxes", [kill("Mud-Lark Leech", 5, zone=U)], "And if you see to a few of the Mud-Lark Leeches while you're in there, then I might be able to go back for my hat.")
also("ub_finders", [kill("Bedwater Snapper", 4, zone=U)], "There's always a Bedwater Snapper or two sat on anything that's any good, so you'd better clear those off before you look.")
also("ub_the_wrong_way", [kill("Runaway Puddle", 4, zone=U)], "You'll meet Runaway Puddles on the way, and they'll be upset. They've come from up there. Let a few of them go, the only way that they can.")
also("ub_two_lunches", [gather("herb_earthroot", 3)], "I'll need some Earthroot for the pot first, because the last of it went into yesterday's.")
also("ub_forty_three", [kill("Reed Lurker", 4, zone=U)], "The path goes through the Hanging Reeds, and there are Reed Lurkers in there. Thin them out while you're passing, because I've got people who want to walk that way too.")
also("ub_righty_tighty", [kill("Works Guard", 4, zone=U)], "You'll want to knock a few Works Guards on the head before you start. They don't like it when things go quiet.")
QUESTS += [
    Q("ub_wet_feet", "Wet Feet", FERRY, "Ferryhand's", 9, 11,
      "I see dem all come down dat stair, and de first t'ing dey do is take off dere boots to get de sand out. Den dey put a foot down, and dere's a crab on it. It happen every time! I tell dem to keep dere boots on, and nobody ever listen to a troll wit' no shoes. So I t'ink we do somet'ing about de crabs. You go round de bank by de stair, and you see off some of dem Dry-Dock Crabs. De big ones, if you got a choice.",
      [kill("Dry-Dock Crab", 6, zone=U)],
      "Keep your boots on, mon. I'm tellin' you now, so you can't say I didn't.",
      "Now I can hear myself t'ink. I walked all de way down to de lamp just now, and I still got ten toes.\n\nA lady come down while you were gone. She took her boots off, and she stood dere, and she said, 'Oh, isn't it lovely?' I nearly cried.",
      U),
    Q("ub_no_vacancies", "No Vacancies", INN, "Bucket-Bearer's", 10, 12,
      "We got them out of the top bunk, and now they're queuing. I've got puddles all the way down to the Drip, and every one of them wants a room. I put up a sign. They can't read, and one of them soaked it off. I don't like to do it, but there's no room at all, and they'll have the hull down if they keep on leaning on it. Would you go and move on some of the Runaway Puddles? They don't feel it. "
      "They just stop being a crowd, and go back to being a floor.",
      [kill("Runaway Puddle", 6, zone=U)],
      "I'd leave your good cloak here. I'll hang it by the stove.",
      "That's a dry doorstep. I haven't seen that step since the summer.\n\nI put a saucer out for the last little one. I know I shouldn't. It's no trouble, and it doesn't snore.",
      U, requires_quests=["ub_the_top_bunk"]),
    Q("ub_a_good_view", "A Very Good View", ROKTA, "Lookout's", 12, 14,
      "I can see the whole works from up here. I've been watching them through a bit of pipe. There's a shift goes in, and there's a shift comes out, and it's bigger every day. They've started to walk this way with a tape measure! They got as far as the washing line yesterday, and they wrote something down. I'm one orc, with one axe, and I'm not allowed to leave the bilge. "
      "You go and make that shift a bit smaller. Any Bedminer that you find up there will do.",
      [kill("Bedminer", 8, zone=U)],
      "I'll be counting them from up here. I've got a stick of chalk.",
      "I counted eight. I'd have cheered, but it echoes in here.\n\nThey've put the tape measure away. There's one lad up there who's just sat on a barrel, looking at his hands. I hope that he goes home.",
      U),
    Q("ub_patch_and_mend", "Patch and Mend", SMITH, "Patched", 9, 12,
      "She's got eleven holes in her, and I've been stopping them up with whatever's about. There's one that's a hat. It's a very good hat, but it isn't a repair. What I want's copper. I can beat it out thin and lay it over, and it'll go green and look like it was always there. There's Copper Ore in the banks, all along the bed, where the river washed it out for us and then went off without it. "
      "Six good lumps would see to the worst of them.",
      [gather("ore_copper", 6)],
      "If you can't get it out yourself, I don't mind if you buy it. She isn't proud.",
      "Look at the colour of that! She'll be the only ferry on the Southfury with a copper bottom. She'll be the only one with it on top, as well.\n\nYou can give the hat back to Mister Pike. Don't tell him where it's been.",
      U),
    Q("ub_bed_runners", "Uphill, Downhill", TEYRA, "Trail-Holder's", 12, 14,
      "The ones with the sticks only want water, and I can talk to them. It's the ones who come down behind them that I don't like. They've got no sticks, and they've got hooks on their blades, and they run. They've found out that there's a town down here with one guard. I've been moving the marker stones about at night so that they go round in circles, but they've started to notice. "
      "Turn some of those Razormane Bed-Runners back, before they work out which way's which.",
      [kill("Razormane Bed-Runner", 7, zone=U)],
      "Stay off the soft ground on the left, because that's one of the stones that I moved.",
      "They've gone back up. I heard them shouting at each other about whose fault it was.\n\nI'll put the stones back where they were. Well, I'll put most of them back. There's one that I've always thought looked better by the pool.",
      U),
]

CACHES = {BED: (4, 13)}
FOUND = {
    "glade": ["The river's put this here and forgotten about it.", "It's a dry little backwater, and somebody's been keeping things in it.", "You can hear the water going over, and nobody can see you."],
    "behind": ["There's a bit of bank back here that nobody's walked on.", "Somebody's stuffed something in behind this."],
    "island": ["There's solid ground out here."],
}
