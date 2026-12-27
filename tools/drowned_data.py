"""
The Drowned Cathedral (56-59), with the town of Eaves, Evensong and two caves. Only for somebody who's prestiged five times. Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_drowned.py and
handbuilt_home_drowned_deeps.py, the fights are combat/encounters/drowned.py, the quests are tools/drowned_quests.py, and the plan is docs/drowned_cathedral_brief.md.

THE STORY. The water's up to the eaves, and people live on the roofs. Everybody underneath is still at home with the lamps lit, and they don't know that they've drowned. They look up, and they see feet, and they think it's angels. They send
their prayers up in a bucket, and the people on the roofs have been answering them for two hundred years. Now the Bishop's told them all to build a stair.

WHAT NOBODY KNOWS. Why the water's never gone up or down.
"""
from tools import handbuilt_home_drowned as TW

KEY, PREFIX = "drowned", "dnc"
CITY = "The Drowned Cathedral"
SONG, ATTIC, FONT = "Evensong", "The Attic", "The Font"
PARENT, DEEPS = CITY, "handbuilt_home_drowned_deeps"
OPEN = {CITY: "handbuilt_home_drowned"}
ZONE_LEVELS = {CITY: [56, 59], SONG: [58, 59], ATTIC: [56, 57], FONT: [57, 58]}
QUEST_MAPS = {"ratchet": ("tools.handbuilt_ratchet", "START", None)}
REWARD_START = 211


def _m(template, lo, hi, sprite, shape, school, names, where=CITY, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    "Gutter Rat, Bigger Than You'd Think": _m("beast_fast", 56, 57, "dn_gutter_rat", "beast", "physical", ["Bites Your Heel", "Up Your Sleeve", "Brings a Friend"]),
    "Gull Off the Weathervane": _m("beast_fast", 56, 57, "dn_gull", "beast", "physical", ["Beak", "Goes for the Bread", "Swings Round With the Wind"]),
    "Crow That Reads Over Your Shoulder": _m("beast_fast", 56, 57, "dn_crow", "beast", "shadow", ["Pecks at the Good Bits", "Tears a Page", "Tells the Others"]),
    "Slate That Slid": _m("elemental_bruiser", 56, 57, "dn_slate_golem", "bruiser", "physical", ["Comes Down Edge First", "Clatters", "Six Hundredweight of Roof"]),
    "Gargoyle Come Loose": _m("beast_large", 57, 58, "dn_gargoyle", "beast", "physical", ["Spits Rainwater", "Stone Claws", "Drops On You"]),
    "Eel Up the Downpipe": _m("beast_fast", 57, 58, "dn_eel", "beast", "nature", ["Out of the Pipe", "Whole Yard of Mouth", "Slides Back Down"]),
    "Lamplighter, Still on His Rounds": _m("undead_basic", 57, 58, "dn_lamp", "bruiser", "fire", ["Long Pole", "Lights You", "Good Evening, Sir"]),
    "Copper Dome, Walking": _m("elemental_bruiser", 57, 58, "dn_copper_golem", "bruiser", "nature", ["Rings When You Hit It", "Green Fist", "Rolls"]),
    "Climber From Below": _m("undead_basic", 58, 59, "dn_parishioner", "bruiser", "frost", ["Cold Hands", "Holds On to Your Ankle", "Is This Heaven?"]),
    "Stone-Thief in a Wet Coat": _m("humanoid_rogue", 58, 59, "dn_warden", "warrior", "physical", ["Crowbar", "Swings His Lantern", "It's for the Stair"]),
    "Jelly Like a Street Lamp": _m("elemental_caster", 57, 58, "dn_jelly", "caster", "arcane", ["Glows Brighter", "Trails", "Goes Out"]),
    "Pike in the Shallow End": _m("beast_large", 58, 59, "dn_pike", "beast", "physical", ["Sideways Bite", "Up Over the Gutter", "Thrashes"]),
    "The Cock Off the Steeple": _m("beast_large", 57, 57, "dn_rare_cock", "rare", "nature", ["Spurs of Green Copper", "Every Feather Out", "Points at You", "Crows at Midnight"], mult=1.7),
    "The Heron on the High Gutter": _m("beast_fast", 58, 58, "dn_rare_heron", "rare", "physical", ["Waits", "Goes On Waiting", "Beak Like a Railing", "Never Moved, That You Saw"], mult=1.7),
    "Eight Arms and an Umbrella": _m("beast_large", 59, 59, "dn_rare_kraken", "rare", "frost", ["One for Each of You", "Takes the Plank Away", "Opens the Umbrella", "Under the Bridge Again"], mult=1.8),
    # ---------------------------------------------------------------- Evensong
    "Parishioner, Mid-Hymn": _m("undead_basic", 58, 59, "dn_parishioner", "bruiser", "frost", ["Hymn Book", "Shushes You", "Second Verse"], SONG),
    "Chorister, Holding the Note": _m("undead_basic", 58, 59, "dn_chorister", "caster", "holy", ["High and Clear", "Breath", "Looks at You Over the Book"], SONG),
    "Verger With the Plate": _m("undead_warrior", 58, 59, "dg_drowned_chaplain", "warrior", "shadow", ["Rattles the Plate", "Long Stick", "No Buttons, Please"], SONG),
    "Mason on the Bishop's Stair": _m("elemental_bruiser", 59, 59, "dn_mason", "bruiser", "physical", ["Hod", "Mortar", "Somebody's Front Wall"], SONG),
    "Jelly in the Rafters": _m("elemental_caster", 58, 59, "dn_jelly", "caster", "arcane", ["Hangs There", "Lets Down a String", "Pale Light"], SONG),
    "The Ringer Who Can't Let Go": _m("undead_warrior", 59, 59, "dn_bell_boss", "boss", "physical", ["Clapper", "Deaf as a Post", "And Again"], SONG, 2.5),
    "The Choir, All Breathing In": _m("undead_basic", 59, 59, "dn_choir_boss", "boss", "holy", ["Four Parts", "Flat, but Only Slightly", "From the Top"], SONG, 2.5),
    "The Organ With the River in It": _m("elemental_bruiser", 59, 59, "dn_organ_boss", "boss", "frost", ["Wrong Note", "Pedal", "Wheezes"], SONG, 2.6),
    "The Sexton Who Dug Up": _m("undead_warrior", 59, 59, "dn_sexton_boss", "boss", "physical", ["Six Feet of Shovel", "Wet Clay", "There's a Place for You"], SONG, 2.6),
    "The Bishop Who's Building a Stair": _m("humanoid_caster", 59, 59, "dn_bishop_boss", "boss", "holy", ["Crook", "Lays a Hand on You", "They're Waiting for Us"], SONG, 2.8),
    "Whoever's Been Answering": _m("beast_large", 59, 59, "dn_answer_boss", "boss", "arcane", ["Good Handwriting", "Long Soft Arm", "It's Only Me"], SONG, 2.7),
    # ---------------------------------------------------------------- the caves
    "Moth in the Winter Coats": _m("vermin_sneaky", 56, 57, "wt_leafwing_moth", "beast", "nature", ["Eats Your Cuff", "Flutters", "Wool Dust"], ATTIC),
    "Dressmaker's Dummy": _m("elemental_bruiser", 56, 57, "dn_dummy", "bruiser", "physical", ["Pins Showing", "Turns When You're Not Looking", "Your Measurements"], ATTIC),
    "Somebody's Best Hat": _m("elemental_caster", 57, 57, "dn_hat_boss", "boss", "shadow", ["Hatpin", "Veil", "Sits Down on You"], ATTIC, 2.4),
    "Wishing Carp": _m("beast_fast", 57, 58, "coral_wall_grouper", "beast", "arcane", ["Nudges You", "Coin in Its Mouth", "Mouths Something"], FONT),
    "Font Eel": _m("beast_fast", 57, 58, "dn_eel", "beast", "nature", ["Round the Ladder", "Blessed, Technically", "Bites"], FONT),
    "The Pike Who's Had Every Wish": _m("beast_large", 58, 58, "dn_pike", "boss", "arcane", ["Two Hundred Years of Coins", "Knows What You'd Ask", "Snap"], FONT, 2.4),
}
HEAVY = {"The Ringer Who Can't Let Go": "The Tenor Bell", "The Choir, All Breathing In": "All Four Hundred", "The Organ With the River in It": "Sixty-Four-Foot Pipe", "The Sexton Who Dug Up": "Puts His Back Into It", "The Bishop Who's Building a Stair": "Cornerstone", "Whoever's Been Answering": "Love, Whoever",
         "Somebody's Best Hat": "Brim to Brim", "The Pike Who's Had Every Wish": "Granted"}
HEROIC_ONLY = ("Whoever's Been Answering",)
TABLES = {
    CITY: {"open_zone": {"Gutter Rat, Bigger Than You'd Think": 4, "Gull Off the Weathervane": 3, "Slate That Slid": 2}, "subzones": {
        "Eaves": None, "The Long Nave": {"Gargoyle Come Loose": 5, "Crow That Reads Over Your Shoulder": 4}, "The Chimneys": {"Lamplighter, Still on His Rounds": 5, "Slate That Slid": 4}, "The Copper Quarter": {"Copper Dome, Walking": 5, "Gull Off the Weathervane": 3, "The Cock Off the Steeple": 0},
        "The Bishop's Leads": {"Stone-Thief in a Wet Coat": 5, "Climber From Below": 4}, "The Monasteries": {"Crow That Reads Over Your Shoulder": 4, "Jelly Like a Street Lamp": 4}, "The Gutters": {"Gutter Rat, Bigger Than You'd Think": 4, "Eel Up the Downpipe": 4, "The Heron on the High Gutter": 0},
        "The Steeples": {"Pike in the Shallow End": 4, "Jelly Like a Street Lamp": 3, "Eight Arms and an Umbrella": 0}}},
}
_N = {"herb_stranglekelp": 3, "herb_gromsblood": 2, "herb_plaguebloom": 2, "ore_thorium": 3, "ore_mithril": 2, "ore_truesilver": 1}
NODES = {"drowned_cathedral": {"slots": 22, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Cock Off the Steeple": [("Copper Spur", "main_hand", "of the Tiger", _w("dagger"), A), ("Greened Breastplate", "chest", "of the Defender", _a("plate"), S), ("Tail-Feather Cloak", "back", "of the Prophet", _a("cloth"), H), ("Which Way the Wind Is", "neck", "of the Sorcerer", None, I)],
    "The Heron on the High Gutter": [("Railing-Long Spear", "two_hand", "of the Champion", _w("polearm"), S), ("Grey-Feather Leggings", "legs", "of the Tiger", _a("leather"), A), ("Boots for Standing Still", "feet", "of the Prophet", _a("cloth"), H), ("Patient Ring", "ring", "of the Champion", None, S)],
    "Eight Arms and an Umbrella": [("Good Black Umbrella", "two_hand", "of the Sorcerer", _w("staff"), I), ("Gloves, One of Eight", "hands", "of the Monkey", _a("leather"), A), ("Ink-Dipped Hood", "head", "of the Invoker", _a("cloth"), I), ("Coil-Link Belt", "waist", "of the Eagle", _a("mail"), Y)],
    "The Ringer Who Can't Let Go": [("Two Turns of Bell-Rope", "waist", "of the Champion", _a("plate"), S), ("Little Bell's Clapper", "main_hand", "of the Restorer", _w("mace_1h"), H), ("Ear-Stopped Helm", "head", "of the Champion", _a("plate"), S), ("Hand-Worn Wraps", "wrist", "of the Tiger", _a("leather"), A)],
    "The Choir, All Breathing In": [("Surplice, Still White", "chest", "of the Prophet", _a("cloth"), H), ("Tuning Fork", "off_hand", "of the Restorer", None, H), ("Descant Hoop", "ring", "of the Invoker", None, I), ("Processional Sandals", "feet", "of the Eagle", _a("mail"), Y)],
    "The Organ With the River in It": [("Low Pipe", "ranged", "of the Hunt", _w("gun"), A), ("Stop Marked 'Tempest'", "neck", "of the Sorcerer", None, I), ("Pedal-Plate Greaves", "feet", "of the Defender", _a("plate"), S), ("Bellows-Leather Jerkin", "chest", "of the Tiger", _a("leather"), A)],
    "The Sexton Who Dug Up": [("Spade That Throws Upward", "two_hand", "of the Champion", _w("axe_2h"), S), ("Clay-Heavy Pauldrons", "shoulder", "of the Champion", _a("plate"), S), ("Key to the Lych Gate", "neck", "of the Tiger", None, A), ("Measuring Cord", "waist", "of the Invoker", _a("cloth"), I)],
    "The Bishop Who's Building a Stair": [("Crook of the Rising Way", "two_hand", "of the Prophet", _w("staff"), H), ("Cornerstone", "off_hand", "of the Defender", _w("shield"), S), ("Mitre, Water-Marked", "head", "of the Sorcerer", _a("cloth"), I), ("Gauntlets White With Lime", "hands", "of the Eagle", _a("plate"), X)],
    "Whoever's Been Answering": [("Quill That Knew Your Name", "ranged", "of the Invoker", _w("wand"), I), ("Mantle of Unsent Letters", "shoulder", "of the Prophet", _a("cloth"), H), ("Long Soft Gloves", "hands", "of the Tiger", _a("leather"), A), ("Seal Nobody Recognized", "ring", "of the Tiger", None, A)],
    "Somebody's Best Hat": [("The Hat Itself", "head", "of the Prophet", _a("cloth"), H), ("Hatpin, Nine Inches", "main_hand", "of the Tiger", _w("dagger"), A), ("Ribbon-Tied Bracers", "wrist", "of the Eagle", _a("mail"), Y), ("Sunday Brooch", "neck", "of the Invoker", None, I)],
    "The Pike Who's Had Every Wish": [("Coin on a Cord", "neck", "of the Champion", None, S), ("Pike-Jaw Crossbow", "ranged", "of the Hunt", _w("crossbow"), A), ("Wish-Bright Handguards", "hands", "of the Defender", _a("plate"), S), ("Scale-Sewn Leggings", "legs", "of the Eagle", _a("mail"), Y)],
}
LORE = {
    SONG: "There's a service every evening. There's been one every evening for two hundred years, and it's always the same evening. Everybody's in their own place, and they've got their good coats on. There's an old lady in the fourth row who saves a seat. The Bishop used to preach on patience. He's changed the text.",
    ATTIC: "The top floor of number eleven, Tallow Street, is the only dry room in the whole city. The family don't use it much. They come up, now and again, for the Christmas things, and they stand there dripping, and they look at how dry it all is, and it bothers them, and they go back down.",
    FONT: "It's for wishes now. You drop a coin in, and you don't hear it land. The brothers up on the roof have always said that there's a bottom to it. They've never said who told them.",
    "The Ringer Who Can't Let Go": "He was told to ring until somebody came. It was the night of the flood. He rang, and nobody came, and he rang, and the water got to the belfry, and he's a man who does what he's told. His hands have grown round the rope. You're the first person who's ever come.",
    "The Choir, All Breathing In": "They'd got as far as the breath before the last verse. If you've ever sung with other people, then you'll know what it's like, just for that moment, when everybody's ribs go out together. They've been in it for two hundred years. It's the happiest that any of them has ever been.",
    "The Organ With the River in It": "It was the biggest in the north. It took eleven men to pump it. It breathes by itself now, in and out, with the whole of the river going through the pipes, and it's still playing. It's only that there are some notes in it that nobody ever wrote.",
    "The Sexton Who Dug Up": "He'd put away everybody in this city, sooner or later, and he'd always dug down. Then the Bishop came to him with a drawing. It took him a week to turn the idea over in his head. He said, 'It's all just digging, sir, isn't it? It's only which way you throw it.'",
    "The Bishop Who's Building a Stair": "He's a good man. He's buried his own children, and he's sat up with other people's. He's told them for years that somebody's up there, and that they're listening, because the bread comes down. And then one evening he thought, 'If they can hear us, and they don't come, then we'd better go to them.' He's used every stone in Tallow Street.",
    "Whoever's Been Answering": "The bread came from the roofs. The candles did, and the blankets. But there were other letters, that nobody up there ever wrote, in very good handwriting. They said, 'Come down to the river stairs after dark, and don't tell anybody, and bring the little one.' It's lived in this lake since before there was a city in it. It learned to read from the prayers.",
    "Somebody's Best Hat": "It was for a wedding. It cost eleven weeks' wages. It was going to be worn the once, and be looked at by everybody, and then it was going to be talked about for years. It rained on the day. It's been in the box, and it's been getting ready.",
    "The Pike Who's Had Every Wish": "They think that they're throwing them to God. It's a fish. It's swallowed eleven thousand coins, and there was a wish on every one, and it's heard them all. It knows who wanted what about whom. It's never told anybody. It isn't that it's kind, it's that nobody ever asked it.",
}
TOWN = dict(
    map=TW, inn="dnc_innkeeper", trainers={"dnc_tiler": ["mining"], "dnc_baker": ["cooking"], "dnc_troll": ["fishing"], "dnc_tauren": ["leatherworking", "skinning"]},
    box=("mailbox_dnc_innkeeper", (112, 170), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's for letters that are going sideways. There's a sign on it that says that if yours is going down, then you want the bucket."),
    vendors={
        "dnc_innkeeper": ("Innkeeper Bernadette Quill", "human", "female", 34, "down", 57, False, ["meal_saltback_roast", "drink_deepwell_cordial", "hunters_brace_platter", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "You'll be on the top floor, dear, we're all on the top floor. If you hear somebody moving about underneath you in the night, then that's only the Hendersons. They go to bed at ten. I bang on the boards with a broom, and she bangs back. We've never met. I can bind your hearth here."),
        "dnc_shop": ("Tobias Ferreira, Planks and Lamps", "human", "male", 36, "left", 57, False, ["healing_potion_masterwork", "mana_potion_masterwork", "parchment", "vial_empty", "broadhead_arrows", "quarrel_bolts", "beast_lure"],
                     "The rule about planks is, you look after it, and it'll look after you. That one's forty years old. That one's from Tuesday, and I wouldn't. I sell a very good felt slipper, too. It's only good manners, they can hear our boots, down there, and they've got a hymn about it."),
        "dnc_smith": ("Ingrid Halfhammer, Leadworker", "dwarf", "female", 21, "left", 57, True, ["whetstone", "flux_weak", "coal"],
                      "I'm a roofer, really. I came up here to fix a drip. I took a slate off, and there was a ceiling, and I took a bit of that off, and there was a man looking up at me, with his spoon in his soup. He took his hat off. I put the slate back. I've been very careful ever since where I drop a nail."),
    },
    people={
        "dnc_mayor": ("Provost Samuel Okafor", "human", "male", 47, "down", "Welcome to Eaves. I'd ask you to keep your voice down after nine, and I'd ask you not to run. You can look over the edge, everybody does. If somebody looks back, you wave. You only wave, mind. You don't point, and you don't look sorry for them. We've had two hundred years of nobody looking sorry."),
        "dnc_bucket": ("Agatha Penrose, Who Minds the Bucket", "human", "female", 50, "right", "It comes up at six. There'll be nine or ten in it, folded very small. 'Please, if it isn't any trouble, could we have a dry day for the washing?' They always say please. My mother minded it, and hers did. We've never told them that we're angels. We only never wrote back and said that we weren't."),
        "dnc_troll": ("Zekoro the Diver", "troll", "male", 16, "up", "I been down as far as de second floor, mon. You hold your breath, an' you pull yourself along de drainpipe. I look in a window. Dey got a birthday. Dere's a cake, an' dey all got de paper hats, an' de little girl she see me, an' she pull on her papa's sleeve. She say somet'in'. I know what she say. She say, 'Look, dere's one now.'"),
        "dnc_orc": ("Drogath the Thatcher", "orc", "male", 58, "left", "I burned roofs. I was good at it, there's a way of throwing the torch. Now I'm sixty yards from the nearest land, and I'm lying on my belly with a bundle of reeds, making one tight for a family of dead bakers that I've never met. If you'd told me, I'd have hit you. It's very satisfying work."),
        "dnc_undead": ("Octavia Grimble, of Tallow Street", "forsaken", "female", 19, "left", "That's mine, there. It's the third window along, with the yellow blind. That's my kettle. I came up. I'm the only one who ever has. I was laying the table, and I looked at my hand, and I thought, 'That's odd.' I've often wished that I'd looked at something else."),
        "dnc_tauren": ("Kanoa Highroof", "tauren", "male", 14, "right", "I'm too heavy for the planks, so I stay on this one. They pass things across to me. I've had a good deal of time to watch the water. It's never gone up, and it's never gone down, not by a finger. I used to think that it was waiting for something. Now I think that it's being held very still, by somebody who's afraid of spilling it."),
        "dnc_baker": ("Luca Benedetti, Baker", "human", "male", 44, "down", "I do two hundred and ten loaves. It's forty for up here, and it's a hundred and seventy for the bucket. You've got to wrap them in oilcloth, and you've got to get the string right. There was a note once that said, 'The bread's a bit heavy this week, but we know that you've got a great deal on your minds.' I didn't sleep. I changed the flour."),
        "dnc_tiler": ("Miriam Castellan, Tiler", "human", "female", 39, "left", "I know every roof here by how it sounds. Slate's a tick, and clay's a tock, and lead doesn't say anything at all, you've got to watch lead. I've been hearing something that isn't any of them. It's a sort of a chip, chip, chip. It's coming from underneath, and it's a good deal nearer than it was."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"dnc_chimneys", "dnc_copper", "dnc_monks", "dnc_gutters", "dnc_nave"}
ELSEWHERE = {
    "dnc_chimneys": ("drowned_cathedral", TW.NPCS["chimneys"], ("Hob Sutter, Chimney Sweep", "human", "male", 28, "right", "They're all still going. You put your hand over that one, that's the Aldertons. They've got a leg of lamb on. I've swept that chimney for thirty years, from the top, and I've never seen the fireplace. I let my brush down, and somebody ties a sixpence to it, and I pull it up again.")),
    "dnc_copper": ("drowned_cathedral", TW.NPCS["copper"], ("Ren Ishikawa, Astronomer", "human", "male", 31, "down", "It was an observatory. It still is, I suppose. I came for the sky, it's very dark here, and there's nothing in the way. Then I pointed it down by mistake. I've got a chart of it now. That's the baker's, that's the school, and that bright one's a lady who can't sleep. I've named her. I probably shouldn't have.")),
    "dnc_monks": ("drowned_cathedral", TW.NPCS["monks"], ("Abbot Dunstan Vale", "human", "male", 63, "left", "We keep three roofs, and nine brothers, and some bees. We were an order of silence, before. Then we found out that they could hear us not talking. It worried them. There was a prayer about it. So now we sing for a quarter of an hour after supper, and I'm afraid that Brother Osric's very loud.")),
    "dnc_gutters": ("drowned_cathedral", TW.NPCS["gutters"], ("Pearl Whitlow, Rat-Catcher", "human", "female", 55, "right", "You want to walk in the middle, dear, and put your one foot in front of the other. I've been up and down these since I was nine. My granny had this gutter. You get rats, and you get eels in the downpipes, and you get a lovely view. I had an offer to go and live on the ground. I said, 'What, and just have it go on in all directions?'")),
    "dnc_nave": ("drowned_cathedral", TW.NPCS["nave"], ("Canon Lucian Marsh", "human", "male", 23, "down", "I'm the Canon of the cathedral, and I've never been inside it. I take the service from up here. I start when they start, I can feel it in my shoes, and I say all of the words. For two years I've been about a line ahead of the Bishop. And then last month I was saying the lesson, and I stopped, because he was saying a different one.")),
}
FACTIONS = {}
DEFAULT_FACTION = "argent_dawn"
CACHES = {CITY: (4, 58)}
FOUND = {
    "glade": ["There's a chair here, and a rug, and a small table with a cup on it, right in the middle of the slates. It's somebody's garden.", "Somebody's drawn a hopscotch in chalk. The last square's over the edge.", "There's a skylight. There's a man asleep in an armchair underneath it, a long way down, with a cat floating over him."],
    "behind": ["It's in behind the chimney, where it's warm, wrapped up in a bit of oilcloth.", "There's a loose slate, and there's a child's treasure under it. The child would be about two hundred."],
    "island": ["It's only the tip of a roof, and there's just about room to sit. From here you can see every light in the city.", "Somebody's rowed out here with a fishing rod and a cushion, and they've scratched a line for every fish. There's one scratch."],
}
from tools.drowned_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
