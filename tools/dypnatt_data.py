"""
Dypnatt (60, step 3), the last of the four far countries (docs/thunvald_plan.md, docs/dypnatt_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_dypnatt.py and handbuilt_home_dypnatt_deeps.py, the fights are combat/encounters/dypnatt.py and the quests are tools/dypnatt_quests.py.

THE STORY. Everything that anybody's ever dropped in Thunvald goes by here, and they catch it. They catch people, too, and nobody asks how they came to fall.
The woman who does the catching has never missed. She missed a cup, in the spring. It was only a cup.
"""
from tools import handbuilt_home_dypnatt as TW

KEY, PREFIX = "dypnatt", "dyp"
LAND = "Dypnatt"
STITCH, LOFT, ROOT = TW.STITCH, TW.LOFT, TW.ROOT
PARENT, DEEPS = LAND, "handbuilt_home_dypnatt_deeps"
OPEN = {LAND: "handbuilt_home_dypnatt"}
ZONE_LEVELS = {LAND: [60, 60], STITCH: [60, 60], LOFT: [60, 60], ROOT: [60, 60]}
QUEST_MAPS = {"sunnavang": ("tools.handbuilt_home_sunnavang", "START", None)}
REWARD_START = 371
LIFT, QUEST_LIFT = 22, 19            # rares and bosses 82, quests 80 and 81


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Ceiling Bat": _m("beast_fast", "th_ceiling_bat", "beast", "physical", ["Lets Go", "In Your Hood", "Says Something Rude, Very High Up"]),
    "Root Spider": _m("beast_fast", "th_root_spider", "beast", "nature", ["Comes Down on a Thread", "Ties Your Laces Together", "Eight Cold Feet"]),
    "Net Moth": _m("beast_fast", "th_net_moth", "beast", "nature", ["Has a Chew of the Rope", "Dust in Your Nose", "Goes for the Knot"]),
    "Wind From Underneath": _m("elemental_caster", "th_updraft", "caster", "nature", ["Up Your Trouser Leg", "Has Your Hat", "Takes You Off Your Feet"]),
    "Slag on Its Way Down": _m("elemental_bruiser", "th_slag_drop", "warrior", "fire", ["Lands on You", "Spits", "Goes Through the Umbrella"]),
    "Sand That Missed": _m("elemental_caster", "th_sand_missed", "caster", "physical", ["Bit of Somebody's Nose", "Gets in the Soup", "Takes the Varnish Off"]),
    "Goat on the Ceiling": _m("beast_large", "th_upside_goat", "beast", "physical", ["Thinks That *You're* Upside Down", "Drops on You, Horns First", "Eats Your Hat From Above"]),
    "The Ornament That Nobody Owned Up To": _m("elemental_bruiser", "th_rare_ornament", "rare", "physical", ["It Was Like That When They Came In", "Chipped Elbow", "Glued Back On, and Not Very Well", "Somebody's Going to Have to Tell Her"], mult=2.0),
    "The Stone That You Dropped": _m("elemental_bruiser", "th_rare_yourstone", "rare", "physical", ["Remembers You", "Comes Back Up", "You Let *Go*", "Same Hand and Everything"], mult=2.0),
    "The Moth They Took for the Moon": _m("beast_large", "th_rare_moonmoth", "rare", "arcane", ["Rises", "Goes Behind a Cloud", "Moonlight, Rather a Lot of It", "Pulls the Tide Up Round Your Knees"], mult=1.9),
    # ---------------------------------------------------------------- Under the Dropped Stitch
    "Thread With an End to It": _m("elemental_bruiser", "th_loose_thread", "warrior", "nature", ["Winds You In", "Finds the Other End", "Pulls Tight"], STITCH),
    "One of the Unpicker's": _m("beast_fast", "th_unpicker_kin", "beast", "nature", ["Holds the Wool", "Snips", "Runs and Tells Her"], STITCH),
    "Thing That's Been Unclaimed": _m("elemental_bruiser", "th_unclaimed", "warrior", "physical", ["Falls on Your Foot", "Bangs Its Lid", "Wants to Go Home With You"], STITCH),
    "Draft From Below": _m("elemental_caster", "th_belowdraft", "caster", "frost", ["Smells of Somewhere Else", "Blows the Web About", "Lifts You Up to Look"], STITCH),
    "The Anchor That Let Go": _m("elemental_bruiser", "th_boss_letgo", "boss", "physical", ["Had One Job", "Drags You Along", "Looking for the Bottom"], STITCH, 2.6),
    "The Cow Who Rather Liked It": _m("beast_large", "th_boss_skycow", "boss", "nature", ["Kicks Up Her Heels", "Moos on the Way Past", "Going to Do It Again"], STITCH, 2.7),
    "The Bell That Hasn't Landed Yet": _m("elemental_bruiser", "th_boss_stillfalling", "boss", "physical", ["Still Ringing", "Any Minute Now", "Braces for It"], STITCH, 2.7),
    "The Cloud They Caught by Mistake": _m("elemental_caster", "th_boss_caughtcloud", "boss", "nature", ["Going Somewhere, Until You Lot", "Rains on You Out of Spite", "Squeezes Out Through the Gaps"], STITCH, 2.7),
    "The Unpicker": _m("beast_large", "th_boss_unpicker", "boss", "nature", ["Knit One", "Drop One", "Has a Look at the Back"], STITCH, 2.9),
    "How Far Down It Goes": _m("elemental_caster", "th_boss_longdown", "boss", "shadow", ["Don't Look", "Goes On, and On", "You Did Look"], STITCH, 2.8),
    # ---------------------------------------------------------------- the caves
    "Pallbearer Who Lost Count": _m("elemental_caster", "th_pallbearer", "caster", "shadow", ["One, Two, Heave", "Cold Hands", "Puts You in the Wrong Box"], LOFT),
    "The King Who Fell Out of Bed": _m("humanoid_warrior", "th_boss_kingbed", "boss", "shadow", ["That's *His* Side", "Looking for a Slipper", "Has the Blankets Off You"], LOFT, 2.4),
    "Root Grub": _m("beast_large", "th_root_grub", "beast", "nature", ["Chews on the Beam", "Falls on Its Back", "Rolls the Wrong Way"], ROOT),
    "The Bat Who Says That You're Upside Down": _m("beast_large", "th_boss_updownbat", "boss", "shadow", ["Makes a Very Good Point", "Turns You Over", "I Think You'll Find"], ROOT, 2.4),
}
HEAVY = {"The Anchor That Let Go": "All Eleven Tons", "The Cow Who Rather Liked It": "Wheeeee", "The Bell That Hasn't Landed Yet": "Lands", "The Cloud They Caught by Mistake": "Goes Dark, and Then Goes Off", "The Unpicker": "Pulls the Whole Row Out", "How Far Down It Goes": "Lets You Find Out",
         "The King Who Fell Out of Bed": "Both Feet, to the Floor", "The Bat Who Says That You're Upside Down": "And There's Gravity"}
HEROIC_ONLY = ("How Far Down It Goes",)
TABLES = {
    LAND: {"open_zone": {"Ceiling Bat": 4, "Root Spider": 3, "Wind From Underneath": 2, "Goat on the Ceiling": 2}, "subzones": {
        "Fangnett": None, "The Bottom of the Pool": {"Ceiling Bat": 4, "Net Moth": 4}, "The Found Shelf": {"Net Moth": 5, "Root Spider": 2, "The Stone That You Dropped": 0}, "The Coffin Loft": {"Ceiling Bat": 6, "Net Moth": 2}, "The Umbrella Yard": {"Slag on Its Way Down": 8}, "The White Curtain": {"Sand That Missed": 8},
        "The Down-Growing Wood": {"Root Spider": 5, "Goat on the Ceiling": 5, "The Moth They Took for the Moon": 0}, "Where the Rain Starts": {"Wind From Underneath": 6, "Goat on the Ceiling": 2, "The Ornament That Nobody Owned Up To": 0}, "The Dropped Stitch": {"Net Moth": 5, "Root Spider": 5}, "The Hollow Root": {"Root Spider": 5, "Ceiling Bat": 3}}},
}
_N = {"herb_dreamfoil": 6, "herb_golden_sansam": 4, "herb_mountain_silversage": 3, "ore_thorium": 3}
NODES = {"dypnatt": {"slots": 28, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Ornament That Nobody Owned Up To": [("China Shepherd's Crook", "two_hand", "of the Restorer", _w("staff"), H), ("Glazed Pauldrons", "shoulder", "of the Champion", _a("plate"), S), ("Chip From the Good Vase", "ring", "of the Prophet", None, H), ("Dust-Sheet Wrap", "back", "of the Restorer", _a("cloth"), H)],
    "The Stone That You Dropped": [("It's Come Back to You", "main_hand", "of the Champion", _w("mace_1h"), S), ("Skipping-Stone Bracers", "wrist", "of the Hunt", _a("mail"), Y), ("Worry-Stone of a Long Fall", "neck", "of the Champion", None, S), ("Pebble-Lined Boots", "feet", "of the Defender", _a("plate"), S)],
    "The Moth They Took for the Moon": [("Mask of the Other Moon", "head", "of the Invoker", _a("cloth"), I), ("Moon-Dust Wand", "ranged", "of the Sorcerer", _w("wand"), I), ("Wing-Silk Trousers", "legs", "of the Restorer", _a("cloth"), H), ("Tide-Pull Dirk", "main_hand", "of the Eagle", _w("dagger"), X)],
    "The Anchor That Let Go": [("Fluke of the Lost Anchor", "two_hand", "of the Champion", _w("axe_2h"), S), ("Girdle With Barnacles On", "waist", "of the Defender", _a("plate"), S), ("Last Link Before It Went", "ring", "of the Champion", None, S), ("Bilge-Black Gloves", "hands", "of the Tiger", _a("leather"), A)],
    "The Cow Who Rather Liked It": [("Bell From a Flying Cow", "neck", "of the Prophet", None, H), ("Cowhide That's Been Places", "chest", "of the Tiger", _a("leather"), A), ("Milking Gauntlets", "hands", "of the Restorer", _a("cloth"), H), ("Kicked Bucket", "off_hand", "of the Defender", _w("shield"), S)],
    "The Bell That Hasn't Landed Yet": [("Clapper of the Falling Bell", "main_hand", "of the Defender", _w("mace_1h"), S), ("Helm That Won't Stop Ringing", "head", "of the Defender", _a("plate"), S), ("Bell-Ringer's Hauberk", "chest", "of the Hunt", _a("mail"), Y), ("Rope Off the Belfry", "waist", "of the Prophet", _a("cloth"), H)],
    "The Cloud They Caught by Mistake": [("Damp Mantle", "shoulder", "of the Prophet", _a("cloth"), H), ("Sky in a String Bag", "off_hand", "of the Invoker", None, I), ("Drizzle-Proof Boots", "feet", "of the Hunt", _a("mail"), Y), ("Short Sharp Shower", "ranged", "of the Tiger", _w("bow"), A)],
    "The Unpicker": [("One of a Pair of Needles", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Unfinished Cardigan", "chest", "of the Sorcerer", _a("cloth"), I), ("Grips That Never Drop a Stitch", "hands", "of the Hunt", _a("mail"), Y), ("Eight-Legged Leggings", "legs", "of the Tiger", _a("leather"), A)],
    "How Far Down It Goes": [("Drop, on a Chain", "neck", "of the Tiger", None, A), ("Cape You Can Hear the Wind In", "back", "of the Hunt", _a("cloth"), Y), ("Greatblade of the Longest Fall", "two_hand", "of the Champion", _w("sword_2h"), S), ("Circlet That Doesn't Look", "head", "of the Prophet", _a("cloth"), H)],
    "The King Who Fell Out of Bed": [("Nightcap With a Crown On", "head", "of the Restorer", _a("leather"), H), ("Royal Bed-Warmer", "off_hand", "of the Champion", _w("shield"), S), ("His Left Slipper", "feet", "of the Sorcerer", _a("cloth"), I), ("Sceptre Used for Scratching", "main_hand", "of the Restorer", _w("mace_1h"), H)],
    "The Bat Who Says That You're Upside Down": [("Boots for the Ceiling", "feet", "of the Tiger", _a("leather"), A), ("Belt That Holds Your Trousers Up, or Down", "waist", "of the Champion", _a("plate"), S), ("Pendant That Hangs the Other Way", "neck", "of the Sorcerer", None, I), ("Contrary Dagger", "main_hand", "of the Tiger", _w("dagger"), A)],
}
LORE = {
    STITCH: "They tied the big net in the year that somebody dropped a horse. It's been patched so often that there's none of the first one left. And this spring there was a hole in it. It wasn't torn. It had been undone, one knot at a time, by somebody with a great deal of patience, and all of the string had been wound up, and taken away. If you climb down through it then you'll find out where it went.",
    LOFT: "Up in Haugland they dug the oldest kings in so deep that they came out at the bottom. They're quite all right, they're on chains. There's a king and a queen who had a bed made for the two of them, out of oak. She's still in hers. There's been a noise from up there at night, like somebody going round in the dark with his hands out.",
    ROOT: "It's the end of the biggest root that there is, and it died at the tip about a thousand years back, and it's hollow. The bats have it. They've got a school of thought in there. They hold that the rock's the ground, and that the sky's underneath, and that everybody in Fangnett's been standing on their heads. They've written a paper.",
    "The Anchor That Let Go": "It's a ship's anchor, and it had the one job. It held on for sixty years, off the end of a pier in Skarhavn, with nothing under it, and it never complained. One night it thought, 'What if I didn't?' It only opened its hand for a moment. It's been looking for something to hold ever since, and it isn't particular.",
    "The Cow Who Rather Liked It": "Most of them come down with their eyes shut. She came down with hers open, and her ears back, and she was *singing*. They got her in the net, and they rubbed her down, and they sent her home on the hoist. And the next morning she was back. She's jumped off eleven times. She's found that if you go off the other side then there's a bit more of it.",
    "The Bell That Hasn't Landed Yet": "It came off a tower in a high wind. It was in the middle of ringing at the time. It thought that there'd be a bang, and then that'd be that, and it's been waiting for it. They caught it so gently that it never noticed. It's lying there wrapped up in silk with its eyes screwed shut, and it's still going, 'Any second now.'",
    "The Cloud They Caught by Mistake": "It wasn't falling. It was only going by. It was on its way to a perfectly good hill in Feralas, with a perfectly good shower, and it's been stuck in here since March with its elbows in its ears. It doesn't see what it did wrong. It's getting darker, and darker, and nobody's thought to say sorry.",
    "The Unpicker": "She isn't mending it, and she isn't breaking it. She found an end. That's all that it was, there was one little end sticking out, and she gave it a pull to be tidy. And it came, and it kept on coming, and she thought, 'Well, I can't just leave it lying about.' She's very good with her hands. She's got eight of them. She's making something, and it's *enormous*, and she'd be ever so upset if you asked her what it was for.",
    "How Far Down It Goes": "You can get used to it. They'll tell you that. You hang your washing out, and you have your dinner, and it's only down. But there's one last thread, right at the bottom, that isn't tied to anything. If you go out to the end of that one, and you look, then there it all is. It's got no malice in it whatever. It's just that there's such a lot of it, and it's so very *open*.",
    "The King Who Fell Out of Bed": "He rolled over. He'd been on that side for six hundred years, and he only wanted to get comfortable. And there wasn't any more bed. He's been trying to get back in ever since. He can't find the edge, in the dark, and he's trodden on something, and he can hear her up there, breathing. She's got all the blankets. He'd say something, but he doesn't like to wake her.",
    "The Bat Who Says That You're Upside Down": "He was asleep, and somebody woke him up to tell him that he was hanging upside down. He thought about it. He looked at the fellow's hat. It was only being held on by *luck*. He's never let it go. He's worked it all out, and he's got diagrams. The awful thing is that you can't find the hole in it.",
}
TOWN = dict(
    map=TW, inn="dyp_innkeeper", trainers={"dyp_gnome": ["engineering"], "dyp_orc": ["fishing", "cooking"]},
    box=("mailbox_dyp_innkeeper", (149, 137), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. There isn't any slot in it. It's got a funnel on the top, about as wide as a cartwheel, and it's pointing at the ceiling. There's a note on it that says, 'WE GET EVERYTHING.'"),
    vendors={
        "dyp_innkeeper": ("Audny Hands-You-a-Blanket", "kharad", "female", 2, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Sit down before you fall down. You've already fallen down? Well, sit down again. That's your blanket, and that's your soup. It's got a bit of everything in it. I couldn't tell you what's in it. I put the pot outside, and I take it in when it's full."),
        "dyp_shop": ("Ivar Finders-Keepers", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "It's all stock. It comes in every morning, and I've never paid for any of it. If you see something of yours then you've only to say, and you can have it for half. I had a woman in here who bought her own wedding dress. She said that it'd come up *lovely*."),
        "dyp_smith": ("Kettil Eye-Splice", "kharad", "male", 47, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "I do hooks, and rings, and shackles. I test every one myself. (He's hanging off the edge of the boards by one hand, on a hook, with a sandwich in the other.) That's a good one. That can go in the box."),
    },
    people={
        "dyp_tora": ("Tora Both-Hands", "kharad", "female", 14, "down", "Up on the net, and mind the edges. I'm the catcher. It's thirty-eight years. There's been cows, and there's been carts, there was a whole chapel once with a wedding in it. I've never dropped a person. (She's got a cup in front of her. She's got both of her hands round it, and it's rattling on the saucer.)"),
        "dyp_pip": ("Ulrikke Wants-a-Go", "kharad", "female", 43, "right", "She won't let me on the rope, and I'm *eighteen*! I've been practicing with eggs. I can do three eggs, and a kettle. I said, 'What if you get a cold?' and she said, 'I don't get colds.' She did it with her face all shut. She never used to have a shut face."),
        "dyp_gnome": ("Milda Sprocketdrop", "gnome", "female", None, "left", "Three, two, one, *drop*. You'll have to excuse me, I'm timing it. I fell off a zeppelin, and I was so interested in how long it was taking that I forgot to scream. I've been here for a year. It's the best laboratory in the *world*. You just hold something out, and let go!"),
        "dyp_orc": ("Vasha Dropped-In", "orc", "female", None, "right", "I fell off an airship. I had been shouting at somebody. It was a long way, and I had time to think of all the people who I had not said sorry to. Then there was a net. The big one gave me a blanket. She has never asked. It has been a year, and every night I think, 'Tonight, I'll tell them.'"),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"dyp_shelf", "dyp_loft", "dyp_yard", "dyp_curtain", "dyp_wood", "dyp_rain", "dyp_stitch"}
ELSEWHERE = {
    "dyp_shelf": ("dypnatt", TW.NPCS["shelf"], ("Gjurd Keeps-It-in-Case", "kharad", "male", 33, "left", "The spoons are there, and the hats are there. That's left boots, and that's right boots. It's all got a ticket on it, with the day that it came. You never know. Somebody'll come down that rope one day and say, 'I don't suppose that you've seen a...' and I'll say, 'Third shelf.' I'll have it out before they've finished.")),
    "dyp_loft": ("dypnatt", TW.NPCS["loft"], ("Mother Gunnborg", "kharad", "female", 45, "up", "They're off Haugland. They were dug in a bit deep. I come and sit with them on a Sunday, and I give the chains a drop of oil. They'd be up there thinking that they'd been buried in the *ground*, poor loves. I've never told them. I say, 'It's a bit drafty today,' and I leave it at that.")),
    "dyp_yard": ("dypnatt", TW.NPCS["yard"], ("Snorre Under-the-Lid", "kharad", "male", 44, "left", "Get under this, there's one coming! (There's a clang, and a hiss.) There we go. It's every night at dusk. It's lovely, really. You can put a potato on it. It's gone a funny *color*, these last few nights. It was green. I took my hat off to have a look, and I've not got any eyebrows.")),
    "dyp_curtain": ("dypnatt", TW.NPCS["curtain"], ("Fredrik Sweeps-the-Beach", "kharad", "male", 9, "right", "It comes over the edge up in Stenmel, and it goes by just there, and it's never stopped. It's like living next to a waterfall that somebody's turned the sound down on. It was all statues, once. I go through it with a sieve. I've got a jar for the noses.")),
    "dyp_wood": ("dypnatt", TW.NPCS["wood"], ("Ingeborg Climbs-Down", "kharad", "female", 28, "right", "You want to look for a branch below you. That's how you go *up*. I mean that's how you get to the top. It's the bottom. Don't think about it, you'll only get a nosebleed. They've had their roots in the ceiling for so long that they think it's the floor, and I've stopped trying to tell them.")),
    "dyp_rain": ("dypnatt", TW.NPCS["rain"], ("Old Vetle Holds-the-Bowl", "kharad", "male", 7, "down", "You see it? It gets together in the bottom there, and it has a sort of a shiver, and then it goes *up*. That's Regndal, that is, up there. There's somebody asked for it. I don't know who she is, but she must've asked very nicely. I come and wish it luck.")),
    "dyp_stitch": ("dypnatt", TW.NPCS["stitch"], ("Runolf Ties-the-Knots", "kharad", "male", 35, "left", "It's come undone. Look at it! It's not been cut, I'd understand it if it'd been cut. Somebody's sat here, and they've taken out four thousand of my knots. They've done it *properly*. They've not even left a kink. I'm not angry. I'd like to shake them by the hand, and then I'd like to throttle them.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["It's a hammock, slung in the crook of a root, and there's a book in it, face down, to keep the place. It's been rained on, from underneath.", "Somebody's hung up a row of little bells here, all different. If you breathe on them they go.", "It's a bird's nest, and it's the wrong way up. The eggs don't seem to mind."],
    "behind": ["You've got to go round the outside of the root, with your face against it, and not think. There's a hole on the other side. There's a cushion in it.", "It's a knot hole, and it goes a long way in. There's a ticket on it that says, 'NOT LOST. PUT HERE.'"],
    "island": ["You swing across. It's a clod of somebody's field, about as big as a table, with three stalks of barley on it. It's hanging from one root, and it's going round, very slowly.", "There's a mat here, and two cups, and nothing on any side of you. It'd be a good place to say something that you'd been putting off."],
}
from tools.dypnatt_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
