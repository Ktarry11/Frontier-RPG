"""
The Petrified Sea (51-54), with the town of Dead Reckoning, Full Fathom Five and two caves. Only for somebody who's prestiged. Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_petrified.py and
handbuilt_home_petrified_deeps.py, the fights are combat/encounters/petrified.py, the quests are tools/petrified_quests.py, and the plan is docs/petrified_sea_brief.md.

THE STORY. The sea's stone, and the fish still swim in it. The people in the town have always lived off them, and this year there aren't any young ones. The Grand Counter & Slab Company's been cutting the sea up for kitchens, and its shaft's
nearly at the bottom, and it's got a pump down there. There's one fathom left that's wet, and every fish there is was spawned in it.

WHAT NOBODY KNOWS. What turned it. There are nine stories, and they tell a different one each night.
"""
from tools import handbuilt_home_petrified as TW

KEY, PREFIX = "petrified", "pts"
SEA = "The Petrified Sea"
FATHOM, POCKET, SWIM = "Full Fathom Five", "The Air Pocket", "The Swim-Through"
PARENT, DEEPS = SEA, "handbuilt_home_petrified_deeps"
OPEN = {SEA: "handbuilt_home_petrified"}
ZONE_LEVELS = {SEA: [51, 54], FATHOM: [53, 54], POCKET: [52, 53], SWIM: [52, 53]}
QUEST_MAPS = {"booty_bay": ("tools.handbuilt_booty_bay", "START", None)}
REWARD_START = 47


def _m(template, lo, hi, sprite, shape, school, names, where=SEA, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    "Fin in the Road": _m("beast_fast", 51, 52, "pt_fin", "beast", "physical", ["Comes Up Under You", "Furrow", "Goes Back Down"]),
    "Malachite Ray": _m("beast_large", 51, 52, "pt_ray", "beast", "nature", ["Tail Like a Whip", "Slab-Winged", "Settles On You"]),
    "White Gull, Very Heavy": _m("beast_fast", 51, 52, "pt_gull", "beast", "physical", ["Lands", "Takes Your Lunch", "Screams About It"]),
    "Hermit in a Cannon": _m("beast_large", 51, 52, "pt_crab", "beast", "physical", ["Claw", "Pulls Its Head In", "Still Loaded"]),
    "Crewman, Set to the Waist": _m("undead_warrior", 51, 52, "pt_sailor", "warrior", "physical", ["Cutlass", "Holds On to Your Coat", "Asks What Year It Is"]),
    "Hammerhead, Living Up to It": _m("beast_large", 52, 53, "pt_hammer", "beast", "physical", ["Hits You With Its Face", "Shakes It Off", "Hits You Again"]),
    "Serpentine Eel": _m("beast_fast", 52, 53, "pt_eel", "beast", "nature", ["Out of the Weed", "Polished Coils", "Bites and Holds"]),
    "Kelp-Stand Snapper": _m("beast_large", 52, 53, "pt_turtle", "beast", "physical", ["Snap", "Boulder With a Neck", "Doesn't Let Go"]),
    "Carnelian Octopus": _m("beast_fast", 52, 53, "pt_octopus", "beast", "physical", ["Eight at Once", "Clings", "Goes the Color You Are"]),
    "Rose-Quartz Polyp": _m("elemental_caster", 52, 53, "pt_polyp", "caster", "nature", ["Sting", "Opens Up", "So Many Fingers"]),
    "Spined Gurnard": _m("beast_fast", 52, 53, "pt_gurnard", "beast", "nature", ["Fan of Spines", "Brushes Past", "Puffs Up"]),
    "Quartz Jelly": _m("elemental_caster", 53, 54, "pt_jelly", "caster", "arcane", ["Chimes", "Trails a Line", "You Can See Right Through It"]),
    "Slab-Cutter": _m("humanoid_warrior", 53, 54, "pirate_cutthroat_1", "warrior", "physical", ["Splitting Axe", "Wedge", "Paid by the Yard"]),
    "Company Ganger": _m("humanoid_caster", 53, 54, "pirate_bosun", "caster", "fire", ["Short Fuse", "Rope's End", "Reads You the Rules"]),
    "Breaker, Mid-Fall": _m("elemental_bruiser", 53, 54, "pt_breaker", "bruiser", "nature", ["Finishes Falling", "White on Top", "Gathers Itself"]),
    "Old Topaz": _m("beast_large", 52, 52, "pt_rare_ray", "rare", "nature", ["Wing Like a Tabletop", "Gold Dust", "Wheels Round", "Goes By Like a Cloud"], mult=1.7),
    "The Amethyst Widow": _m("beast_large", 53, 53, "pt_rare_crab", "rare", "arcane", ["Cut and Polished", "Both Claws", "Sidles", "Won't Be Set in a Ring"], mult=1.7),
    "The One They Don't Fish For": _m("beast_large", 54, 54, "pt_rare_shark", "rare", "frost", ["White All Over", "Nobody Heard It", "Takes the Line and the Man", "Comes Round Again"], mult=1.8),
    # ---------------------------------------------------------------- Full Fathom Five
    "Shaft Hand": _m("humanoid_warrior", 53, 54, "pirate_cutthroat_2", "warrior", "physical", ["Pick", "Pry Bar", "Two More Yards by Friday"], FATHOM),
    "Diver on the Company's Clock": _m("humanoid_warrior", 53, 54, "pt_diver", "warrior", "frost", ["Lead Boots", "Bad Air", "Knocks on Your Helmet"], FATHOM),
    "Jet-Banded Krait": _m("beast_fast", 53, 54, "pt_krait", "beast", "nature", ["Quick Bite", "Black and White and Gone", "Round Your Leg"], FATHOM),
    "Lantern With Teeth": _m("beast_large", 53, 54, "pt_lantern", "beast", "shadow", ["Come Closer", "Needle Teeth", "Lights Go Out"], FATHOM),
    "Trench Hag, Still Soft": _m("beast_fast", 54, 54, "pt_hagfish", "beast", "nature", ["Slime", "Ties Itself in a Knot", "Rasps"], FATHOM),
    "The Grouper in the Shaft": _m("beast_large", 54, 54, "pt_boss_grouper", "boss", "physical", ["Lip", "Wedges You", "Been Here Longer Than the Shaft"], FATHOM, 2.5),
    "Ganger Holt Slade": _m("humanoid_warrior", 54, 54, "st_venture_foreman", "boss", "fire", ["Ledger, Corner First", "Powder Burn", "Time Is Money"], FATHOM, 2.5),
    "Ninety-One Needles": _m("beast_large", 54, 54, "pt_boss_urchin", "boss", "nature", ["Number Thirty-Four", "Number Sixty", "Counting"], FATHOM, 2.5),
    "The Anchor Nobody Weighed": _m("elemental_bruiser", 54, 54, "pt_boss_anchor", "boss", "physical", ["Fluke", "Chain Round You", "Settles In"], FATHOM, 2.6),
    "The Last Wet Fathom": _m("elemental_caster", 54, 54, "db_the_standing_wave", "boss", "frost", ["Cold Slap", "In Your Mouth", "All There Is Left"], FATHOM, 2.8),
    "The Light at the Bottom": _m("beast_large", 54, 54, "pt_boss_lamp", "boss", "shadow", ["Closer Than It Looked", "Cold Teeth", "On and Off"], FATHOM, 2.7),
    # ---------------------------------------------------------------- the caves
    "Bumphead, Dripping": _m("beast_large", 52, 53, "coral_bumphead_brute", "beast", "physical", ["Bump", "Crunches", "Bump, Again"], POCKET),
    "Pocket Crab": _m("beast_fast", 52, 53, "cs_glasswater_crab", "beast", "physical", ["Nip", "Soft Shell", "Waves at You"], POCKET),
    "What's Been Breathing In Here": _m("beast_large", 53, 53, "sea_ironjaw", "boss", "frost", ["Long Jaw", "Wet Breath", "Uses Up the Air"], POCKET, 2.4),
    "Reef Feeler": _m("elemental_caster", 52, 53, "pt_polyp", "caster", "nature", ["Brushes Your Face", "Barb", "Opens One After Another"], SWIM),
    "Tunnel Gurnard": _m("beast_fast", 52, 53, "pt_gurnard", "beast", "nature", ["Spines First", "Won't Go Round You", "Backs Up"], SWIM),
    "The Moon That Swam In": _m("elemental_caster", 53, 53, "pt_boss_moon", "boss", "arcane", ["Pale Hem", "Pulls at You", "Up and Down, Up and Down"], SWIM, 2.4),
}
HEAVY = {"The Grouper in the Shaft": "Shuts Its Mouth", "Ganger Holt Slade": "Whole Crate of It", "Ninety-One Needles": "All Ninety-One", "The Anchor Nobody Weighed": "Goes Straight Down", "The Last Wet Fathom": "Fills the Room", "The Light at the Bottom": "What It Was Hanging In Front Of",
         "What's Been Breathing In Here": "Deep Breath", "The Moon That Swam In": "High Tide"}
HEROIC_ONLY = ("The Light at the Bottom",)
TABLES = {
    SEA: {"open_zone": {"Fin in the Road": 5, "Malachite Ray": 3, "White Gull, Very Heavy": 2}, "subzones": {
        "Dead Reckoning": None, "The Long Swell": {"Fin in the Road": 5, "Malachite Ray": 4, "White Gull, Very Heavy": 2, "Old Topaz": 0}, "The Wreck Field": {"Hermit in a Cannon": 5, "Crewman, Set to the Waist": 5}, "The Flat Calm": {"Fin in the Road": 3, "Malachite Ray": 1, "The One They Don't Fish For": 0},
        "The Kelp Stand": {"Serpentine Eel": 5, "Kelp-Stand Snapper": 4}, "The High Reef": {"Carnelian Octopus": 4, "Rose-Quartz Polyp": 4, "Spined Gurnard": 4, "The Amethyst Widow": 0}, "The Pod": {"Hammerhead, Living Up to It": 5, "Quartz Jelly": 4}, "The Eye": {"Slab-Cutter": 5, "Company Ganger": 3, "Breaker, Mid-Fall": 3}}},
}
_N = {"herb_sungrass": 2, "herb_stranglekelp": 4, "ore_mithril": 3, "ore_thorium": 3, "ore_gold": 2, "ore_truesilver": 1}
NODES = {"petrified_sea": {"slots": 26, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Old Topaz": [("Topaz Wingtip", "main_hand", "of the Champion", _w("sword_1h"), S), ("Gold-Dusted Mantle", "shoulder", "of the Prophet", _a("cloth"), H), ("Ray-Leather Bindings", "wrist", "of the Tiger", _a("leather"), A), ("Whip-Tail Girdle", "waist", "of the Eagle", _a("mail"), Y)],
    "The Amethyst Widow": [("Claw, Cut and Polished", "main_hand", "of the Tiger", _w("fist_weapon"), A), ("Violet Carapace", "chest", "of the Defender", _a("plate"), S), ("Ring She Wouldn't Be Set In", "ring", "of the Sorcerer", None, I), ("Hood of a Hundred Facets", "head", "of the Invoker", _a("cloth"), I)],
    "The One They Don't Fish For": [("White Fin", "back", "of the Monkey", _a("cloth"), A), ("Jaw With the Line Still in It", "two_hand", "of the Champion", _w("axe_2h"), S), ("Tooth Like a Window", "neck", "of the Restorer", None, H), ("Boots Nobody Heard", "feet", "of the Tiger", _a("leather"), A)],
    "The Grouper in the Shaft": [("Scale the Size of a Dinner Plate", "off_hand", "of the Defender", _w("shield"), S), ("Thick-Lipped Helm", "head", "of the Eagle", _a("plate"), X), ("Cord It Bit Through", "waist", "of the Prophet", _a("cloth"), H), ("Wedge-Tail Waders", "legs", "of the Tiger", _a("leather"), A)],
    "Ganger Holt Slade": [("Slade's Good Coat", "chest", "of the Monkey", _a("leather"), A), ("Slab Hook", "main_hand", "of the Champion", _w("mace_1h"), S), ("Paymaster's Spectacles", "head", "of the Sorcerer", _a("cloth"), I), ("Powder-Black Gauntlets", "hands", "of the Champion", _a("plate"), S)],
    "Ninety-One Needles": [("Needle Thirty-Four", "main_hand", "of the Tiger", _w("dagger"), A), ("Lapis Spine Wand", "ranged", "of the Invoker", _w("wand"), I), ("Pincushion Pauldrons", "shoulder", "of the Eagle", _a("mail"), Y), ("Ring With One Left in It", "ring", "of the Prophet", None, H)],
    "The Anchor Nobody Weighed": [("Anchor Ring", "ring", "of the Champion", None, S), ("One Fluke of It", "two_hand", "of the Champion", _w("mace_2h"), S), ("Chain-Link Leggings", "legs", "of the Monkey", _a("mail"), A), ("Lead That Came Up Wet", "neck", "of the Invoker", None, I)],
    "The Last Wet Fathom": [("Robe That Won't Dry", "chest", "of the Prophet", _a("cloth"), H), ("Bottle of the Last of It", "off_hand", "of the Restorer", None, H), ("Soft-Shell Gloves", "hands", "of the Tiger", _a("leather"), A), ("Tidemark Sabatons", "feet", "of the Eagle", _a("mail"), Y)],
    "The Light at the Bottom": [("Light on a Stalk", "two_hand", "of the Sorcerer", _w("staff"), I), ("Mantle of the Last Thing You See", "shoulder", "of the Monkey", _a("leather"), A), ("Cold Lantern", "off_hand", "of the Invoker", None, I), ("Helm Full of Teeth", "head", "of the Champion", _a("plate"), S)],
    "What's Been Breathing In Here": [("Bubble You Can Wear", "head", "of the Prophet", _a("cloth"), H), ("Long-Jaw Blade", "two_hand", "of the Champion", _w("sword_2h"), S), ("Wet Leather Wraps", "wrist", "of the Monkey", _a("leather"), A), ("Last of His Air", "neck", "of the Tiger", None, A)],
    "The Moon That Swam In": [("Hem of the Moon", "back", "of the Prophet", _a("cloth"), H), ("Pale Bow", "ranged", "of the Hunt", _w("bow"), A), ("Tide-Pulled Belt", "waist", "of the Sorcerer", _a("cloth"), I), ("Bell-Shaped Shield", "off_hand", "of the Defender", _w("shield"), S)],
}
LORE = {
    FATHOM: "It goes green, and then it goes blue, and then it goes black. The Company's surveyor measured it, and he said that there were five fathoms of good stone. He'd dropped his lead down the hole to be sure, and it came back up wet. He didn't put that in the report. He did show it to Slade.",
    POCKET: "When the sea stopped, there was somebody on the bottom, breathing out. It had only got halfway. It's a very old breath, and it smells of kelp. Whatever lives in it's been living on it ever since, and it's careful, and it'd rather that you didn't take any big sighs.",
    SWIM: "Every fish on the reef knows this way through. The young ones do it for a dare. It's rose quartz to start with, and it's carnelian, and it's amber, and right in the middle there's a window, where the wall's so thin that you can see the shadows going past on the outside.",
    "The Grouper in the Shaft": "They dug straight through his house. He'd had it for two hundred years. He came out to see what all the noise was, and he got in the shaft, and he found that he fitted it exactly. They've sent eleven men down to ask him to move.",
    "Ganger Holt Slade": "He's not a cruel man, he'd tell you. He's got a contract. It's four hundred yards of green, two hundred of blue, and all of the black that he can get, because black's what they want this year. He's worked out that if you pump the bottom dry then you'd get one more yard.",
    "Ninety-One Needles": "She had ninety-two. One of the shaft hands has got the other one, and he'll be all right, but he won't be sitting down until the spring. She walks round and round in the blue, very slowly, and wherever she's been there are ninety-one small neat holes.",
    "The Anchor Nobody Weighed": "It was let go in the middle of the storm. The chain ran out, and it went on running, and it never touched the bottom, because the bottom had only just stopped being there. It's been falling for longer than the ship was afloat. It's very nearly landed.",
    "The Last Wet Fathom": "There used to be a whole sea of it. It's kept the last bit safe, down where nobody'd look, with all of the eggs in it. It's never hurt a living thing. Then there was a pipe in the ceiling, and it started to go up the pipe.",
    "The Light at the Bottom": "It's so dark down there that you'd be glad to see anything. There's a small light, and it bobs up and down, like somebody walking home with a lamp. The divers all said the same thing, on the rope. They said, 'It's all right, there's somebody here.'",
    "What's Been Breathing In Here": "It swam in for a minute, to have a look, and then there was a wall behind it. It's soft, and it's wet, and it's the only thing its age that is. It's worked out that if it breathes in for a week, and then out for a week, there's just enough to go round.",
    "The Moon That Swam In": "There isn't any tide here now, so you'd think that the moon would've lost interest. The fishermen say that it came down to see what was the matter. It swam in at the one end of the reef, and it's never found the other. It goes up, and it goes down, and the shadows on the wall go with it.",
}
TOWN = dict(
    map=TW, inn="pts_innkeeper", trainers={"pts_tauren": ["mining"], "pts_troll": ["leatherworking", "skinning"], "pts_ines": ["fishing", "cooking"]},
    box=("mailbox_pts_innkeeper", (114, 168), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's been bolted to the mast. Somebody's written the high tide times on the side of it, and then crossed them all out, and written 'NO'."),
    vendors={
        "pts_innkeeper": ("Innkeeper Fergal Tulloch", "human", "male", 34, "down", 52, False, ["meal_saltback_roast", "drink_deepwell_cordial", "hunters_brace_platter", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Mind your drink, it'll go to the end of the table. She was heeled over eleven degrees when she set, and she's never come up. We've nailed down everything that we could. You get used to it. I went ashore last spring, for my sister's wedding, and I fell flat on my face in the aisle. I can bind your hearth here."),
        "pts_shop": ("Xochitl Barrera, Ship's Stores", "human", "female", 36, "left", 52, False, ["healing_potion_masterwork", "mana_potion_masterwork", "parchment", "vial_empty", "broadhead_arrows", "quarrel_bolts", "beast_lure"],
                     "It's all salvage. There's a new ship every month or two, they come out of Azshara in the dark with everything set, doing nine knots, and then they're doing none. We go out with blankets. Everybody always says the same thing. They say, 'But it's on the *chart*.'"),
        "pts_smith": ("Brunna Deepdelver, Chisel-Wright", "dwarf", "female", 21, "left", 52, True, ["whetstone", "flux_weak", "coal"],
                      "You'll want a number four for the green, and a number six for the blue. Don't touch the black, it'll take the edge off anything. I was a miner's daughter, and I'd never seen the sea. I got off the boat, and they said, 'There it is, lass,' and I gave it a wee knock, and I thought, 'Oh, well, I can work with *that*.'"),
    },
    people={
        "pts_mayor": ("Perpetua Adeyemi, Harbormistress", "human", "female", 47, "down", "I'm in charge of the harbor. I've had thirty-one arrivals and no departures. I've still got to keep the log, so I write it all down every evening. 'No wind, and the sea's rough.' It's been rough since before my grandmother, and nobody's ever been sick."),
        "pts_fisher": ("Tomasz Zielny, Stone-Fisherman", "human", "male", 44, "right", "You find where they go by, and you cut a hole. You let your line down, and you sit. They take about a week to make their minds up. My father sat for nineteen days once, for a grouper, and he had it, and it looked at him, and he let it go. He never could say why. He was a better man at dinner after that."),
        "pts_troll": ("Rokwezi, Who Rides the Rays", "troll", "male", 16, "up", "You wait by de furrow, mon. She come up for a look, an' you step on, easy, like you steppin' on a boat. Don' hold on! You hold on, she take you *down*. You jus' got to stand dere wit' your knees soft, an' de whole green sea go by, an' de gravel sayin' shhhh."),
        "pts_tauren": ("Tahoma Stillhoof", "tauren", "male", 14, "right", "Put your ear down here, on the green. You'll have to wait a little. People tell me that it's dead, because it doesn't move. My people sat with a mountain for eleven years before it said good morning. I think that you've all been talking much too fast."),
        "pts_undead": ("Philippa Crane, Stowaway", "forsaken", "female", 19, "left", "I was in the third barrel from the left. I'd paid nobody, and I'd told nobody, and I was going to be a new person when we landed. I've been waiting to land for two years. I could just step off, I know that I could. It's only that I'd got a whole speech ready for the *dock*."),
        "pts_orc": ("Gharzul, Raider, Aground", "orc", "male", 58, "left", "I was the terror of this coast. I came over that wave with sixty warriors and a drum, and the ship stopped, and all of us kept going. We were laid out on the green like fish. A small woman walked up with a pot of soup and asked me if I took salt. I've not raided anybody since. I didn't know what to say to her."),
        "pts_goblin": ("Trixi Halfpenny, Company Sales", "goblin", "female", 23, "left", "Hi there, have you thought about your counters? This is genuine sea. It's cool, it's hard-wearing, it wipes clean, and there's a *fish* in that one, there's no extra charge for the fish. I've sold to two banks and a duchess. We've got plenty. Look at it! It goes on *forever*!"),
        "pts_ines": ("Inês Pacheco, Net-Mender", "human", "female", 50, "up", "They're not for catching anything. You can't put a net through stone. I mend them because my hands know how, and because there's a boat of mine out in the Wreck Field with my name on it, and one day somebody's going to need a net in a hurry. My husband painted the name. He got the little hat on the 'e' the wrong way round."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"pts_wrecks", "pts_reef", "pts_kelp", "pts_pod", "pts_calm"}
ELSEWHERE = {
    "pts_wrecks": ("petrified_sea", TW.NPCS["wrecks"], ("Ned Garrow, Ship's Lookout", "human", "male", 28, "right", "I'd got the watch. I'd got the *best* eyes on the ship. I saw it, and I sang out, 'Breakers ahead!' and the captain said, 'They aren't breaking, Mr. Garrow,' and I looked, and he was right. They weren't. That was the whole trouble. I ought to have said something else, and I've been trying to think what.")),
    "pts_reef": ("petrified_sea", TW.NPCS["reef"], ("Dr. Anneliese Vogt, Reef Surveyor", "human", "female", 44, "right", "It's *growing*. I've got a pin in it, there, that I put in on my first day, and it's moved by the width of a hair. A stone reef, and it's growing! I wrote to the Academy, and they wrote back that I must have knocked the pin. I'm on my fourth year. I'm up to three hairs.")),
    "pts_kelp": ("petrified_sea", TW.NPCS["kelp"], ("Bolo Mbeki, Kelp-Cutter", "human", "male", 63, "left", "It rings when the wind gets in it. You'd call it a wood, I suppose. I cut the dead stems for roof beams, and I leave the ones that have still got a bend in them. You put your palm on it, like that. If it's warm then it's only resting. It's quiet work, and nobody's trying to sell me anything.")),
    "pts_pod": ("petrified_sea", TW.NPCS["pod"], ("Sesi Akana, Who Counts the Whales", "human", "female", 55, "right", "There are seven. There are the four big ones, and the two half-grown, and then there's the little one, on the inside, where you'd put a little one. They'd all turned to go round her. You can see it from up on the wave. It was a very bad storm, and they'd every one of them turned their backs to it.")),
    "pts_calm": ("petrified_sea", TW.NPCS["calm"], ("Brother Aurelio, of No Particular Order", "human", "male", 39, "up", "You can see right down, here. It's black, but it's clear, it's like looking into a cup of coffee. They go by underneath. I came out for an afternoon. I'd had an argument with an abbot. I sat down to think of what I ought to have said, and something the size of a church went past under my feet, and I couldn't remember what it had been about.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {SEA: (4, 53)}
FOUND = {
    "glade": ["There's a ring of old holes here, all filled up with chippings, and somebody's lunch tin in the middle.", "A small green fish has come halfway up out of the stone to have a look at the sun, and it's set like that, and it seems pleased.", "Somebody's laid out a picnic blanket, and it's been here so long that one corner's gone to stone."],
    "behind": ["There's a crack in the back of the wave, and it's been stuffed with sailcloth to keep the draft out.", "It's in under the lip of the foam, where the drip would've come down."],
    "island": ["It's the very top of the wave. You can see the whole storm from up here, and every ship in it, and not a sound.", "Somebody's cut a seat in the crest, facing east, and worn it smooth."],
}
from tools.petrified_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
