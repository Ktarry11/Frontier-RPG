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
from tools.shattered_reaches_quests import boss, carry, deliver, explore as _explore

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
    "Reed Lurker": [("ubq_reed", "Upside-Down Reed", "It grows down out of the roof with its roots in the river. If you turn it over then the water runs back up it.")],
    "Runaway Puddle": [("ubq_river_drop", "Drop That Won't Dry", "A single fat drop of the Southfury. It rolls round your palm, and it always ends up on the side that's nearest the roof.")],
    "Razormane Dowser": [("ubq_stick", "Forked Stick", "A hazel stick with a fork in it. It's pointing straight up, and it's quivering.")],
    "Bedminer": [("ubq_shift_card", "Clocking-In Card", "It's got a name on it, and a hundred and six shifts in a row, and no gaps.")],
    "Pump Hand": [("ubq_valve_key", "Valve Key", "A brass key with a square end. There's a number stamped on it, and somebody's scratched 'righty tighty' on the other side.")],
    "Hoarding Crayfish": [("ubq_lost", "Lost Property", "A thimble, or a boot, or a good knife. Somebody leaned over the side of a boat once, and said a bad word, and this was why.")],
}
CALLED = {}


def k(target, n, zone=U):
    return kill(target, n, zone=zone)


def ex(x, y, label, radius=5, zone=U):
    return _explore(x, y, label, zone=zone, radius=radius)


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
      "I've got forty passengers and I had forty-three. When she went over, the stern came off, and it's lying out on the sandbars to the south with three people's luggage in it. I'd go myself, but a captain doesn't leave her ship, and I'm not starting now because it's dry. Go and have a look at it for me. And while you're there, "
      "thin out those Dry-Dock Crabs, because they've started on the woodwork.",
      [ex(146, 122, "Find the ferry's stern on the Sandbars", 7), k("Dry-Dock Crab", 6)],
      "Follow the river. I know, but you'll see what I mean. It's all still there, it's only the wet that's gone.",
      "There was nobody in it? Then they got out, and if they got out then they walked, and that's good news.\n\nI'll put them down as late. I'm not putting them down as anything else.",
      U, nxt="ub_low_water", requires_quests=[]),
    Q("ub_low_water", "Low Water", CAPTAIN, "Tidewatcher's", 10, 12,
      "Look up for me, and do it properly. When we first came down here you couldn't see the sun through that. Now I can tell you what time it is. The river's getting thinner, and it isn't the season, because I've had thirty of its seasons. There's an old tauren down at the Drip called Ahote, and all that he does is count. "
      "Go and ask him how much we've lost.",
      [ex(58, 108, "Go down to the Drip and speak to Rain-Listener Ahote", 6)],
      "He's a bit slow to answer. He'll be in the middle of a number.",
      "Six thousand, one hundred and nine. Oh, did the captain send you? Tell her a third. A third of the whole river since the spring.\n\nIt isn't drying up. Rivers get slower when they dry up. This is going faster, it's in a hurry to get somewhere, and it's going that way.",
      U, turn_in_npc_id=AHOTE, nxt="ub_the_wrong_way"),
    Q("ub_the_wrong_way", "The Wrong Way", AHOTE, "Rain-Listener's", 11, 13,
      "Water's a simple thing. It wants to go down, and it'll take any road that does. So when I see the river overhead bending to the north, uphill, I know that somebody's asked it to. There's an old oxbow up there past the ferry. The river gave it up a hundred years ago. "
      "I can hear it from here when the wind drops, and it goes thump, and thump, and thump. Walk up there and see what's making that noise. If there's a Bedminer or two about, then see what they do when they see you, and don't stand still for it.",
      [ex(42, 36, "Find what's thumping in the old oxbow, north-west of Keel-Up", 6), k("Bedminer", 5)],
      "I'd come with you, but then I'd lose my place.",
      "So it's pumps, and there are nine of them. Of course there are. There's a river going by, and it's free, and somebody couldn't stand it.\n\nThis is the Venture Company. I've met them on the plains. They don't hate anybody, and that's what makes it so hard to talk to them.",
      U, nxt="ub_two_lunches"),
    Q("ub_two_lunches", "Two Lunches", AHOTE, "Oxbow", 11, 13,
      "There's a goblin sitting on a rock, up on the way to those pumps, and he's been there since yesterday. I took him some soup. He told me that he doesn't work there any more, and then he put his hard hat back on. I think that he wants somebody to ask him a question. You've got a kinder face than I have.",
      [deliver("ubq_soup", "Take a second bowl of soup to Rigger Sprock, on the path to the Pumps")],
      "Give him the soup first. Then say nothing, and wait. That's how I get everything I know.",
      "Is that the fish one? It's always the fish one. Thanks.\n\nAll right, listen. I put those pumps in. I thought it was for a town. I thought somebody was thirsty! They're putting it in bottles, and they've got a fella who does the labels.",
      U, turn_in_npc_id=SPROCK, grant_items=carry("ubq_soup", "Second Bowl of Soup", "It's fish. There's a lid on it, and the lid's a hat."), nxt="ub_righty_tighty"),
    Q("ub_righty_tighty", "Righty Tighty", SPROCK, "Valve-Turner's", 12, 14,
      "You can't just smash a pump. I mean, you can, and then it takes your head off. You've got to shut the valves first, and every hand on that crew's got a key for his own valve and nobody else's, and there's a Works Guard on every door, because old Grix doesn't trust any of us. So go into the Pumphouse and get the keys off the Pump Hands. Once we've got a pocketful, there's nothing "
      "to stop anybody going in and having a word with him.",
      [fetch("ubq_valve_key", 6), k("Works Guard", 5)],
      "It's the big door with the picks over it. If anybody asks, you're from head office. They're all scared of head office.",
      "That's one, two, three... and that's mine! I'd know it anywhere, I scratched that on it.\n\nIt was meant as a joke. Nobody down there ever laughed at it, and I should have left that day.",
      U, nxt="ub_turn_it_off"),
    Q("ub_turn_it_off", "Turn It Off", CAPTAIN, "Southfury", 12, 14,
      "I've been a ferrywoman since I was twelve years old, and I never owned one cup of that river, because you can't. You go across it, and you say thank you, and you leave it for the next one. Sprock's got the valves. What's left is Number Four, which won't stop because nobody's ever told it how, and then Chief Engineer Grix Fullbore, who could stop it tomorrow "
      "and won't. Take some friends. Go through the Pumphouse from one end to the other, and turn it off.",
      [boss("Number Four", P_), boss("Chief Engineer Grix Fullbore", P_)],
      "He'll tell you that it's only water. When he does, I want you to think about whoever lives downstream.",
      "Do you hear that? I don't either. There's no thump.\n\nIda's going to ring the bell tonight, and everybody's going to come out and look up. It won't come back all at once. But it's got so little to do, a river, and it's got such a long time to do it in. This was the company's, and I think that they owe you a fare.",
      U, elite=True, nxt="ub_forty_three", requires_quests=["ub_righty_tighty"]),
    Q("ub_forty_three", "Forty-Three", CAPTAIN, "Passenger's", 12, 14,
      "I've had a word from Plainswalker Teyra, out on the Far Bank. Three people walked past her on the day that we came down. They had suitcases. She pointed them up the hole to the Barrens, and she never thought to mention it, because she says that nobody asked. So that's forty, and that's three. Would you go over there and get it out of her in writing? I've got a log to fill in.",
      [ex(18, 98, "Ask Plainswalker Teyra about the three passengers, on the Far Bank", 6)],
      "I want their names, if she's got them. If she hasn't, then I'll have what they were wearing.",
      "A man with a birdcage, a tall lady in green, and a boy who wouldn't stop asking when we'd get there. That's what I told them. I said, 'It's up there,' and they went up.\n\nHere, I've written it down. You can tell your captain that everybody she was carrying got to the other side. It's only that some of them are taking the long way.",
      U, turn_in_npc_id=TEYRA),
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
      "I count the rivets every night. It's how I get to sleep. There were four thousand and twelve in this hull when I signed on, and last night there were three thousand, nine hundred and sixty. It's those crabs. They come in when it's dark and they twist them out, and I think that they do it for the taste. She's stood up to being dropped off a river. I'm not going to have her eaten.",
      [fetch("ubq_rivet", 6)],
      "They're big ones, and they've got her initials on. You'll know them.",
      "That's half of a side! Good, I'll have these back in by supper.\n\nI've been thinking that I should paint the rest with something that crabs don't like. I tried mustard. Now I've got crabs that like mustard.",
      U),
    Q("ub_nine_hundred_spoons", "Nine Hundred Spoons", EZZIE, "Mudlark's", 10, 12,
      "All right, so people drop spoons, and I pick up spoons, and that's been fine for everybody. Then the leeches got into it. I don't know why. I think they like the shine! You find one that rattles, and you've found a leech with a canteen of cutlery in it. I'm so close to a full set of the ones with the rose on. I need the little ones, for eggs.",
      [fetch("ubq_spoon", 6)],
      "Give them a shake first. If it rattles, that's a good one.",
      "It's the rose! That's the rose, that's another rose, and that one's a fork, but I'll have it.\n\nThey belonged to somebody, you know. I think about her. She had a boat, and a picnic, and a husband who said, 'I'll do it, sit down, I've got it.'",
      U, nxt="ub_things_you_dropped"),
    Q("ub_things_you_dropped", "Things You Dropped", EZZIE, "Lost and Found", 10, 12,
      "There's a hole past the sandbars. It's called the Long Drop, and everything that's too good to stop on the way ends up at the bottom of it. I've been down there once. There's rocking chairs! There's a globe! But the crayfish have got their claws round all of it, and they've sorted it into piles, and they don't like it one bit if you mix up the piles. Get me what you can.",
      [fetch("ubq_lost", 7, )],
      "If you see a wooden leg, it's the left one that I'm after.",
      "Oh, that's lovely. That's somebody's best thimble. That's a real knife, that is, and there's a name on it.\n\nI'm going to put a table out by the steps, with all the names facing up. You'd be surprised who walks past.",
      L_, nxt="ub_the_ring"),
    Q("ub_the_ring", "The Ring", PIKE, "Honeymooner's", 11, 13,
      "Can I ask you something, and would you keep your voice down? I dropped my wedding ring. It wasn't when the ferry went over. It was before, on the first day out, and I was showing somebody how loose it was. I haven't told her. I've had my hand in my pocket since the spring. Ezzie says that it'll have gone down the Long Drop, and that there's a great old fish at the bottom called Grandfather Whisker, and that he eats the shiny ones first.",
      [boss("Grandfather Whisker", L_)],
      "If you can't find it, then you never heard about it, and I've got a very cold hand.",
      "You've got it, that's the one! It says 'To Dunstan from Marjorie' on the inside. It smells dreadful, doesn't it?\n\nIt turns out that she's known the whole time. She just told me. She said, 'Dunstan, you've been eating your soup with your left hand since April.' Then she laughed until she had to sit down. I think we might get off this boat after all.",
      L_, requires_quests=["ub_nine_hundred_spoons"]),
    Q("ub_fishing_up", "Fishing Up", FISH, "Angler's", 10, 12,
      "I got a problem wit' me line. It go up fine. But when it come down it come down on de reeds, and dey grab it, and I spend all day up a ladder pickin' knots. Now, dem reeds is hollow, and dey grow down from de river like straws. You bring me some good ones and I can run de line right t'rough de middle! De lurkers sleep in dere, so you be quick, or you be loud.",
      [fetch("ubq_reed", 6)],
      "Don't you put one in your mouth and suck. I did dat. I had a fish in me nose for a week.",
      "Now you see? De line goes in here, and it comes out up dere, and it don't touch nothin'.\n\nSit down, mon. Throw one up wit' me. De trick is you don't look at de water. You look at de fella next to you, and you tell him a story, and de fish get curious.",
      U),
    Q("ub_the_big_slow_one", "The Big Slow One", IDA, "Bell-Ringer's", 10, 12,
      "I know everything that goes over. There's the barge on Tuesdays, and the crocolisk with one eye, and a shoal of something silver that always turns left. I keep them in a book. The trouble is the snappers. They've taken to sitting under my bell, all in a heap, because it's warm there from the lamps, and I can't get to the rope. I've asked them nicely. "
      "They're Bedwater Snappers, and they don't do anything quickly except the one thing.",
      [k("Bedwater Snapper", 7)],
      "Mind your toes. That's the one thing.",
      "I heard you from up here, and I've written it down. 'A quarter past four, something large and cross, going east.'\n\nCome and stand by me for a minute, it's nearly time for the barge. Oh, there she goes! You can see the man on the back of her, look, and he's having his tea, and he's got no idea.",
      U),
    Q("ub_the_top_bunk", "The Top Bunk", INN, "Hammock", 10, 12,
      "I've got a guest who won't pay, and it's a Runaway Puddle. It came in under the door last night, and it got into bed. I went to turn down the covers and it slapped me. They're bits of the river that fell off, that's all, and they've got nowhere to be, so I do feel sorry for them. But I've had to put out nine buckets, and one of the buckets was a guest. They come up from the Drip. Would you go and thin them out, before it's a flood?",
      [k("Runaway Puddle", 6), fetch("ubq_river_drop", 3)],
      "Bring me a few of the drops, if they'll keep. I'd like to see if they'll go back up.",
      "Let me see... I'm going to put them on the windowsill. There, do you see how they all roll to the top of the glass? They know where home is.\n\nI'll take them out to the Drip on my day off, and I'll hold them up.",
      U),
    Q("ub_private_property", "Private Property", ROKTA, "Bilge-Guard's", 12, 14,
      "I can see their works from up on the keel. They've got a fence now, and there's a Works Guard every ten feet along it, and they shoot at anybody who comes for water. They shot at Tazjin! He's sixty, and he had a bucket. I've been told to guard the bilge, and I'm going to go on guarding the bilge, because I gave my word. But nobody's told you to guard anything.",
      [k("Works Guard", 7), fetch("ubq_shift_card", 5)],
      "Bring back their cards as well. I want to know who I'm angry with.",
      "A hundred and six shifts in a row. This one's got two hundred. There isn't a day off on any of these.\n\nI don't think that I'm angry with who I thought I was. Put those by the lamp, would you? I'll read them properly.",
      U),
    Q("ub_finders", "Finders", SHOP, "Salvager's", 10, 12,
      "Here's how it works. I sell what falls, and business is slow, because what's falling is mostly puddle. But there's a wreck on the bars that I've never been round the back of, and there's a pool under the falls that nobody's put a net through, and I can't leave the shop, because Ezzie's my only customer and she's also my only thief. Go and look at them for me. You don't have to carry anything. I just want to know if it's worth getting my boots dirty.",
      [ex(150, 124, "Look round the back of the wreck on the Sandbars", 5), ex(62, 114, "Look at the pool under the Drip", 5)],
      "Count anything that's got a handle. If it's got a handle then I can sell it.",
      "Two boats, an anchor, a ship's wheel, and a very big stone with nothing the matter with it. I can work with that!\n\nI'll put the anchor in the window. Somebody's going to want an anchor. They'll walk by, and they'll say, 'You know what I've never had?'",
      U),
    # ================================================================ out on the bed
    Q("ub_do_they_mind", "Do They Mind?", PIM, "Naturalist's", 9, 11,
      "I've been following one snapper since the Tuesday before last. He's walked from that bank to this bank eleven times, and he looks up every time that he gets to the middle. I think he's checking! It's the most beautiful thing that I've ever seen, and it keeps getting interrupted by crabs. They hang on to his back legs. I've got nothing against crabs, but it's ruining my notes. Would you clear me some room? Dry-Dock Crabs and Stranded Eels, please, and leave my turtle alone. He's the one that isn't in a hurry.",
      [k("Dry-Dock Crab", 5), k("Stranded Eel", 5)],
      "His name's Gerald. I know that you're not supposed to, but I did.",
      "He's stopped walking! He's in the middle, he's looking up, and nobody's holding on to him.\n\nI'm going to write, 'He doesn't mind. He only likes to know that it's still there.' I think I might come down here on purpose from now on.",
      U),
    Q("ub_no_boxes", "No Boxes", COYLE, "Contraband", 10, 12,
      "I dropped four boxes off the Southfury bridge last spring, and I had a very good reason, and he had a crossbow. I've worked out where they'd have come down. It's the Narrows, on the way up to that ferry. It's all Mud-Lark Leeches down there, and I'm no good with a leech. I'm good with doors. You go and see if there's anything left, and get those things off it, and you and me have never met.",
      [ex(128, 74, "Look for four boxes in the Narrows", 6), k("Mud-Lark Leech", 6)],
      "If anybody asks what was in them, then it's hats, and you didn't hear it from me.",
      "Nothing left but the lids? That's a pity. It was hats, though. It really was! Ladies' hats, from Theramore, with a little veil. There's a tax.\n\nSo somewhere down here there's a leech in a hat. That's cheered me up, that has. Here, for your trouble.",
      U),
    Q("ub_forked_sticks", "Forked Sticks", TEYRA, "Dowser's", 12, 14,
      "The Razormane's wells have gone dry, and you know why, even if they don't. So they've sent their dowsers down here with forked sticks, and the sticks all point straight up, and they think that the sticks are broken, and it's making them angry. I'd talk to them if they'd let me. There's a Razormane Bed-Runner with every one of them, though, and those don't talk. I need them back up that hole before they get as far as the ferry. Bring me some of the sticks, too.",
      [fetch("ubq_stick", 5), k("Razormane Bed-Runner", 6)],
      "Don't lay into the dowsers if they'll let you by. They won't, but I'd like you to have thought about it.",
      "Look at that. Every one of them's pointing at the river. There's nothing wrong with these at all.\n\nI'm going to leave them at the top, stuck in the ground, all in a row. Somebody over there's got to be clever enough to look up.",
      U),
]
CACHES = {BED: (4, 13)}
FOUND = {
    "glade": ["The river's put this here and forgotten about it.", "It's a dry little backwater, and somebody's been keeping things in it.", "You can hear the water going over, and nobody can see you."],
    "behind": ["There's a bit of bank back here that nobody's walked on.", "Somebody's stuffed something in behind this."],
    "island": ["There's solid ground out here."],
}
