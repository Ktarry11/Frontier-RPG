"""
The Tallows (37-41), past the place in the Crystalline Underdark where the light stops: the Tallows, the Long Gutter, the Dipping House and the Cold Stubs. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_tallows.py, handbuilt_home_long_gutter.py and handbuilt_home_tallows_deeps.py, the fights are combat/encounters/tallows.py, the quests are tools/tallows_quests.py, and the plan is
docs/tallows_brief.md.

THE STORY. The kobolds have a country of their own down here, and it's made of three thousand years of candle wax. Everybody's given one candle when they're born, and it's lit once, and when it goes out
then that's you. That's what everybody's always been told. So when a draft started to come through, three years ago, and it put some of them out, they stood up and went out into the dark to be dead. Old
Nib's went out forty years ago, while he was frying an egg. He finished the egg. He's worn a bit of painted tin ever since, and he's never told a soul. And "you no take candle" is half of a promise.
"""
from tools import handbuilt_home_tallows as TW

KEY, PREFIX = "tallows", "tal"
WAX, GUTTER = "The Tallows", "The Long Gutter"
HOUSE, STUBS = "The Dipping House", "The Cold Stubs"
PARENT, DEEPS = GUTTER, "handbuilt_home_tallows_deeps"
PARENTS = {STUBS: WAX}
OPEN = {WAX: "handbuilt_home_tallows", GUTTER: "handbuilt_home_long_gutter"}
ZONE_LEVELS = {WAX: [37, 39], GUTTER: [39, 41], HOUSE: [39, 41], STUBS: [38, 40]}
QUEST_MAPS = {}
REWARD_START = 398


def _m(template, lo, hi, sprite, shape, school, names, where=WAX, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Tallows
    "Tallow Slug": _m("beast_large", 37, 38, "kw_tallow_slug", "beast", "fire", ["Leans", "Hot Drip", "Sits On Your Foot"]),
    "Singed Moth": _m("beast_fast", 37, 38, "kw_soot_moth", "beast", "physical", ["Flutters", "Goes for the Light", "Dust in Your Eyes"]),
    "Amber Drone": _m("beast_fast", 37, 39, "kw_wax_bee", "beast", "nature", ["Sting", "Hums Wrong", "Another Sting"]),
    "Crusted Digger": _m("beast_large", 37, 39, "kw_crust_badger", "beast", "physical", ["Claws", "Up Through the Floor", "Shuts Its Plates"]),
    "Soot Curl": _m("elemental_caster", 38, 39, "kw_soot_curl", "caster", "shadow", ["Curls Around You", "In Your Mouth", "More"]),
    "Runoff": _m("elemental_bruiser", 38, 39, "kw_wax_brute", "bruiser", "fire", ["Slops", "Scalds", "Walks Downhill"]),
    "Old Drizzle": _m("beast_large", 39, 39, "kw_old_drizzle", "rare", "fire", ["Leans on You", "Sixty Flames", "Older Than the Inn", "Goes Over"], mult=1.7),
    "The Bee Who's in Charge": _m("beast_fast", 39, 39, "kw_bee_in_charge", "rare", "nature", ["Very Calm Sting", "Tells You What to Do", "The Cold Note", "Everybody, Now"], mult=1.7),
    # ---------------------------------------------------------------- the Long Gutter
    "King's Snuffer": _m("humanoid_rogue", 39, 41, "kw_snuffer", "warrior", "physical", ["Long Pole", "Pinches You Out", "Hooks Your Hat"], GUTTER),
    "Draft-Soot": _m("elemental_caster", 39, 41, "kw_draft_soot", "caster", "frost", ["Blows Through You", "Cold in Your Mouth", "Still Wants More"], GUTTER),
    "Cold Runoff": _m("elemental_bruiser", 39, 41, "kw_cold_runoff", "bruiser", "frost", ["Slops", "Sets Hard", "Goes the Wrong Way Up"], GUTTER),
    "Gone-Out": _m("undead_warrior", 39, 41, "kw_gone_out", "warrior", "frost", ["Reaches", "Cold Paws", "Doesn't See You"], GUTTER),
    "Captain Pinch": _m("humanoid_rogue", 41, 41, "kw_captain_pinch", "rare", "physical", ["Two Fingers", "Measures You", "Writes It Down", "Not Collected"], GUTTER, 1.7),
    "Forty Winks": _m("beast_large", 41, 41, "kw_forty_winks", "rare", "physical", ["Rolls Over", "Bad Dream", "Doesn't Know He's Awake", "Whole Barn of Him"], GUTTER, 1.7),
    # ---------------------------------------------------------------- the Dipping House
    "Poured Guard": _m("elemental_bruiser", 39, 41, "kw_poured_guard", "warrior", "fire", ["Same Swing", "Same Swing Again", "Stands Where He's Put"], HOUSE),
    "Vat Hand": _m("humanoid_warrior", 39, 41, "kobold_1", "warrior", "fire", ["Ladle", "Hot Ladle", "Tips the Vat"], HOUSE),
    "Batch-Wax": _m("elemental_caster", 40, 41, "kw_batch_wax", "caster", "fire", ["Splashes", "Sets on You", "Finds Your Sleeve"], HOUSE),
    "Sir Sconce, Who Has the Door": _m("humanoid_warrior", 39, 39, "kw_wax_knight", "boss", "physical", ["Candelabrum", "Your Name, Please", "Holds the Door"], HOUSE, 2.3),
    "The Batch That Went Wrong": _m("elemental_bruiser", 40, 40, "kw_bad_batch", "boss", "fire", ["Forty at Once", "All in One Go", "Won't Come Off the Rack"], HOUSE, 2.3),
    "Her Dusty Majesty": _m("beast_large", 40, 40, "kw_moth_queen", "boss", "nature", ["Wing-Dust", "Comes for the Light", "Eats the Curtains"], HOUSE, 2.4),
    "Mother Dip, Who Makes Them All": _m("humanoid_caster", 41, 41, "kw_dipping_mother", "boss", "fire", ["Dips You", "Ten at a Time", "Twists the Wick"], HOUSE, 2.4),
    "King Guttering the Twentieth": _m("humanoid_caster", 41, 41, "kw_candle_king", "boss", "fire", ["Lights It Off Yours", "Somebody Else's Candle", "Leans Forward to See You"], HOUSE, 2.5),
    "The Last Inch": _m("elemental_caster", 41, 41, "kw_last_inch", "boss", "shadow", ["What's Left", "Won't Go Out", "Asks for One More"], HOUSE, 2.5),
    # ---------------------------------------------------------------- the Cold Stubs
    "Cold Stub": _m("undead_warrior", 38, 40, "kw_cold_stub", "warrior", "frost", ["Bumps Into You", "Cold Wax", "Looks for Its Saucer"], STUBS),
    "Smoulder": _m("elemental_caster", 38, 40, "kw_smoulder", "caster", "shadow", ["Smokes", "Catches Again", "Gets in Your Eyes"], STUBS),
    "The Smoke That Stayed": _m("elemental_caster", 40, 40, "kw_smoke_stayed", "boss", "shadow", ["Breathes You In", "Lies on the Shelf", "Settles"], STUBS, 2.3),
}
HEAVY = {"Sir Sconce, Who Has the Door": "Shown Out", "The Batch That Went Wrong": "The Whole Rack", "Her Dusty Majesty": "Lands on You", "Mother Dip, Who Makes Them All": "All Eight Hands", "King Guttering the Twentieth": "All Twenty", "The Last Inch": "One More Inch", "The Smoke That Stayed": "Every Breath"}
HEROIC_ONLY = ("The Last Inch",)
TABLES = {
    WAX: {"open_zone": {"Tallow Slug": 4, "Singed Moth": 3, "Runoff": 2}, "subzones": {
        "Wick End": None, "The Dark Door": {"Tallow Slug": 7}, "The Wickwood": {"Singed Moth": 5, "Soot Curl": 4}, "The First Flame": {"Runoff": 5, "Tallow Slug": 3}, "The Slow Fall": {"Runoff": 7}, "The Saucers": {"Crusted Digger": 6, "Tallow Slug": 2, "Old Drizzle": 0},
        "The Honey Hill": {"Amber Drone": 8, "The Bee Who's in Charge": 0}, "Saucer Lane": {"Crusted Digger": 4, "Singed Moth": 3}}},
    GUTTER: {"open_zone": {"King's Snuffer": 3, "Draft-Soot": 3, "Cold Runoff": 2}, "subzones": {
        "The Counting Gate": {"King's Snuffer": 8, "Captain Pinch": 0}, "The Unlit Rows": {"Gone-Out": 9}, "The Snuffed Flame": {"Gone-Out": 3, "Draft-Soot": 4}, "The Bend": {"King's Snuffer": 3, "Draft-Soot": 3, "Forty Winks": 0}, "The Dipping Yard": {"King's Snuffer": 5, "Cold Runoff": 3}, "The Draft": {"Draft-Soot": 8}}},
}
_N = {"herb_fadeleaf": 4, "herb_goldthorn": 3, "herb_khadgar": 2, "ore_mithril": 4, "ore_iron": 3, "ore_gold": 1}
_FISH = {"slots": 8, "active_percent": 0.6, "table": {"fish_smallfish": 1, "fish_bristle_whisker_catfish": 3}}
NODES = {"tallows": {"slots": 26, "active_percent": 0.45, "table": _N}, "long_gutter": {"slots": 26, "active_percent": 0.45, "table": {**_N, "ore_mithril": 6, "herb_purple_lotus": 4}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Old Drizzle": [("Drizzle's Sixtieth Wick", "ranged", "of the Sorcerer", _w("wand"), I), ("Slow-Going Sabatons", "feet", "of the Defender", _a("plate"), S), ("Trail-Slick Leggings", "legs", "of the Monkey", _a("leather"), A), ("Ring He Rolled Over", "ring", "of the Prophet", None, H)],
    "The Bee Who's in Charge": [("Sting of Authority", "main_hand", "of the Tiger", _w("dagger"), A), ("Sash of Somebody's Orders", "waist", "of the Restorer", _a("cloth"), H), ("Amber-Hinged Shoulders", "shoulder", "of the Eagle", _a("mail"), Y), ("The Cold Note, Bottled", "neck", "of the Invoker", None, I)],
    "Captain Pinch": [("Pinch's Two-Finger Gloves", "hands", "of the Tiger", _a("leather"), A), ("Pinch's Own Long Pole", "two_hand", "of the Hunt", _w("polearm"), A), ("Captain's Measuring Belt", "waist", "of the Champion", _a("plate"), S), ("Reading-Light Circlet", "head", "of the Sorcerer", _a("cloth"), I)],
    "Forty Winks": [("Blanket Somebody Put Over Him", "back", "of the Defender", _a("cloth"), S), ("Barn-Door Shield", "off_hand", "of the Champion", _w("shield"), S), ("Bad-Dream Grips", "hands", "of the Hunt", _a("mail"), A), ("Slippers for a Long Lie-Down", "feet", "of the Restorer", _a("cloth"), H)],
    "Sir Sconce, Who Has the Door": [("Sconce's Good Candelabrum", "main_hand", "of the Defender", _w("mace_1h"), S), ("Doorman's Poured Breastplate", "chest", "of the Champion", _a("plate"), S), ("Bow Kept Behind the Coats", "ranged", "of the Hunt", _w("bow"), A), ("White Gloves of the Front Step", "hands", "of the Restorer", _a("cloth"), H)],
    "The Batch That Went Wrong": [("Fortieth Candle on the Rack", "off_hand", "of the Sorcerer", None, I), ("Set-in-Place Greaves", "legs", "of the Defender", _a("plate"), S), ("Hauberk You've Got to Peel Off", "chest", "of the Eagle", _a("mail"), Y), ("Rack-Iron", "two_hand", "of the Champion", _w("axe_2h"), S)],
    "Her Dusty Majesty": [("Mantle of False Flames", "shoulder", "of the Invoker", _a("cloth"), I), ("Majesty's Moth-Silk Hood", "head", "of the Monkey", _a("leather"), A), ("Rafter-Dust Cloak", "back", "of the Prophet", _a("cloth"), H), ("Feeler-Blade", "main_hand", "of the Hunt", _w("sword_1h"), A)],
    "Mother Dip, Who Makes Them All": [("Dipper's Wire Bracers", "wrist", "of the Tiger", _a("leather"), A), ("Mother's Waxed Apron", "chest", "of the Restorer", _a("cloth"), H), ("Ladle of the Long Room", "main_hand", "of the Eagle", _w("mace_1h"), X), ("Ninth Hand's Ring", "ring", "of the Sorcerer", None, I)],
    "King Guttering the Twentieth": [("Crown With One Left", "head", "of the Prophet", _a("mail"), H), ("Staff of the King's Share", "two_hand", "of the Sorcerer", _w("staff"), I), ("Wax-Blind Helm", "head", "of the Champion", _a("plate"), S), ("Twentieth Breeches", "legs", "of the Hunt", _a("leather"), A)],
    "The Last Inch": [("What's Left of the Light", "neck", "of the Restorer", None, H), ("Inch-Long Dagger", "main_hand", "of the Invoker", _w("dagger"), I), ("Smoke-Edged Greatsword", "two_hand", "of the Champion", _w("sword_2h"), S), ("Bracers of One More Night", "wrist", "of the Hunt", _a("mail"), A)],
    "The Smoke That Stayed": [("Shroud Off the Oldest Shelf", "back", "of the Invoker", _a("cloth"), I), ("Saucer-Bottom Buckler", "off_hand", "of the Eagle", _w("shield"), X), ("Boots With No Smell to Them", "feet", "of the Monkey", _a("leather"), A), ("Breath-Held Band", "ring", "of the Defender", None, S)],
}
LORE = {
    HOUSE: "Every kobold in the Tallows was thought of in this house, once, by somebody with wax up to their elbows. You'd get word that there was a baby coming, and you'd dip a candle for it. Nobody's dipped one in two years. The vats are still hot, though.",
    STUBS: "When somebody's candle burns right down, they bring what's left of it here, and they put it in a saucer. There are three thousand years of saucers. Everybody used to come on a Sunday with a cloth.",
    "Sir Sconce, Who Has the Door": "He's had the door for sixty years. He used to hold your umbrella. When the King told him that nobody was to come in, he said, 'Very good, sir,' and he's been unhappy about it ever since.",
    "The Batch That Went Wrong": "You're supposed to think of something kind while you're dipping. The woman who dipped this one had just had some bad news.",
    "Her Dusty Majesty": "She came in at a window, when she was no bigger than your paw, because there was a light on. There's always a light on. She's never had a reason to leave.",
    "Mother Dip, Who Makes Them All": "She could dip ten at a time, and think of something different for every one. Her hands went, so she made some more. She's got eight of those now, and she doesn't have to think of anything.",
    "King Guttering the Twentieth": "He was nine when they crowned him. He found out what a king was for on the night that his own candle got low, and there was another one on the table, and nobody was looking.",
    "The Last Inch": "He put his own one away in a box, years ago, so that it'd last. It's been burning in there all by itself. It isn't his anymore.",
    "The Smoke That Stayed": "It's what's left when three thousand years of people have gone out. Most of it goes up. This went along the shelf.",
}
TOWN = dict(
    map=TW, inn="tal_innkeeper", trainers={"tal_cook": ["cooking", "fishing"], "tal_herbs": ["herbalism", "alchemy"], "tal_smith": ["blacksmithing", "mining"], "tal_hide": ["leatherworking", "skinning"]},
    box=("mailbox_tal_innkeeper", (152, 124), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. There's a very small candle stuck on the top of it, and it's lit, so that the letters won't be frightened."),
    vendors={
        "tal_innkeeper": ("Innkeeper Posy Drip", "kobold", "female", 0, "down", 36, False, ["meal_kodo_ribs", "drink_birch_wine", "hunters_brace_platter", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "Mind your hat on the beam! You've come from outside, haven't you, you've got that look, like you've lost a shilling. There's pie tonight. There's a bed, and the curtains have only been eaten the once. I can bind your hearth here, if you like, we've got a lovely big one."),
        "tal_shop": ("Tuck of the Forty Pockets", "kobold", "male", 4, "left", 37, False, ["healing_potion_major", "mana_potion_major", "parchment", "vial_empty", "whetstone", "flux_weak", "coal", "broadhead_arrows", "quarrel_bolts"],
                     "It's all on me. I had a shop, but it melted. You just say what you want, and I'll have a feel for it. That's a bit of string. That's some more of it. That's somebody's sandwich, I'll thank you not to mention it. Now, that's a healing potion, and it's still got the stopper in."),
        "tal_vendor_cora": ("Corazon Salonga, Candle-Seller", "human", "female", 58, "right", 38, False, ["mana_potion_major", "cook_honey", "parchment"],
                            "Kandila, very cheap! You think that it's a coincidence? Thirty-four years I sold candles in front of the church, and then I wake up in the one place where everybody already has one. I'm telling you, somebody up there has a very good sense of humor."),
    },
    people={
        "tal_smith": ("Brannock Bellows", "kobold", "male", 6, "right", "It's mostly spoons. I'll be honest with you, I've never made anything else. You can't get a proper heat on tallow. I've got this great big arm from hitting things that weren't hot enough. If you want your sword mended, then I can make it into a spoon."),
        "tal_dipper": ("Crimp, Who Used to Dip", "kobold", "female", 2, "down", "I've still got the wicks around my neck. I know that it's silly. Forty years I did it, and I could tell you every child in this street that was one of mine. That lad with the tall one, the crooked one, that was a Monday."),
        "tal_priest": ("Mother Snub", "kobold", "female", 12, "down", "Come in, dear, and stand where I can see you. You've got to let your eyes get used to it. Everybody that you've met in the street was held up in front of that flame, at about so big, and they were all of them furious about it."),
        "tal_nib": ("Old Nib", "kobold", "male", 1, "right", "Don't get up. I'm not dead yet, whatever you've heard. I'm on my last half an inch. I've had this chair since the old Queen, and I've had three of the cushions buried with full honors. Is that cake? You shouldn't have. You can put it there."),
        "tal_herbs": ("Mossy Underhat", "kobold", "female", 7, "right", "Shh, you'll wake up the little ones. They're just coming through, there, under the brim. It's warm and it's damp and nobody treads on them. I don't know why everybody doesn't keep a garden on their head."),
        "tal_cook": ("Dollop", "kobold", "male", 8, "left", "Hold on, it's dripping in the gravy. It's all right, it thickens it. You're not one of those who's fussy about wax, are you? You'll have had some by now, anyway. It was in the bread. It was mostly the bread."),
        "tal_hide": ("Stitch, Who's Nearly Finished", "kobold", "male", 17, "right", "It wants a bit more on the shoulder. You see that brown patch? That was the baker. That's my brother, and that's my brother's cat. I could sell you it when it's done. I couldn't tell you when it'll be done."),
        "tal_school": ("Miss Peg", "kobold", "female", 5, "left", "We were doing the kings and queens. There's been twenty Gutterings, and I've got to teach them that they were all good ones. Somebody put up their paw, and they asked me what a good one *does*. I said that it was nearly lunchtime."),
        "tal_fire": ("Derek Plumb, Fire Safety", "human", "male", 57, "down", "Don't lean on that. Don't lean on that, either! It's load-bearing, and it's melting. I've got a clipboard here, and I've got to page nineteen, and I haven't come in off the front step yet. Do *you* know where your nearest exit is?"),
        "tal_runner": ("Fenwick Fleetwick", "kobold", "male", 11, "left", "I can't stop! Well, I can, I've stopped. It's a thing I say. If you run at just the right speed, then the flame lies back flat, and you look ever so fast. If you run any faster than that then you're dead. It keeps you on your toes."),
        "tal_watch": ("Luma, on the Night Watch", "kobold", "female", 21, "right", "I used to like it up there on the roof, of an evening. You'd see them all going home, and they'd stop, and they'd bob at each other. It looked like the whole street was nodding. There's gaps in it now."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"tal_gate", "tal_widow"}
ELSEWHERE = {
    "tal_gate": ("tallows", (206, 124), ("Dibble, Who Does the Door", "kobold", "male", 3, "right", "Hello! You can come in, everybody can come in, it's that sort of a door. You've just got to wipe your feet, and mind the drips. I've been doing it for nineteen years, and you're the fourth one, and one of those was a goat.")),
    "tal_bees": ("tallows", (112, 158), ("Hum Waxwell", "kobold", "female", 15, "left", "Mmm. Mmm-mm. Oh! I'm sorry, I thought that you were one of them. You've got a very low sort of a walk. You stand there, next to me, and don't flap. They can't abide a flapper.")),
    "tal_widow": ("long_gutter", (124, 88), ("Marta, With the Other Candle", "kobold", "female", 14, "down", "That one's mine, and this one's his. No, it isn't lit. I'm just looking after it. He'll want to know that it's been kept somewhere dry. He was always very particular about his tools.")),
    "tal_codex": ("long_gutter", (84, 66), ("Sub-Cataloguer Aurelle Dawnfile", "blood_elf", "female", 6, "right", "Would you hold this end of the tape? Thank you. Three thousand and eleven years, if it's laid down at an even rate, and it can't have been, there'd have been birthdays. I've run out of ink. I've started to write in gravy.")),
    "tal_draft": ("long_gutter", (62, 194), ("Squeak, Who Sits by the Draft", "kobold", "female", 23, "left", "You'll have to sit down if you're staying, you'll get blown about. I've got a jar for my light, look, I caught it myself. You can hear the best from just here. It's better if you shut your eyes, and I don't know why, because it's dark.")),
    "tal_sergeant": ("orgrimmar", (57, 73), ("Old Sergeant Hroth", "orc", "male", 14, "down", "I sign the ore wagons in, and I sign them out again. It's a sitting-down job. They give it to you when your knees have gone and you've stopped sleeping. I did twenty-six years underground. Don't ask me about it. I'd only tell you.")),
}
FACTIONS = {"tal_codex": "crimson_codex"}
DEFAULT_FACTION = "the_kept_flame"
CACHES = {WAX: (4, 38), GUTTER: (4, 40)}
FOUND = {
    "glade": ["Somebody's made a very small town here, out of candle ends. It's got a high street, and there's a beetle on it.", "There's a ring of nineteen saucers, and they've all been washed up.", "It's nice and warm, and it's out of the draft. Somebody's left a cushion, and there's a paw print worn into the middle of it."],
    "behind": ["It's been pushed in behind the wax while it was soft, and you've got to work it out with your thumb.", "It's down in the crack, and there's a wick tied to it, so that somebody could find it again."],
    "island": ["You've got to wade out to it, and it's as warm as a bath. There's a flat stub with a bun on it.", "There's a raft here, for somebody about two feet tall. It's got a flag, and the flag says 'NO GROWN-UPS'."],
}
from tools.tallows_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
