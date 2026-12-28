"""
Tordenvik (60, step 2), the fourth country behind Stenhald's North Door (docs/thunvald_plan.md, docs/tordenvik_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_tordenvik.py and handbuilt_home_tordenvik_deeps.py, the fights are combat/encounters/tordenvik.py and the quests are tools/tordenvik_quests.py.

THE STORY. They farm lightning. It comes down on the rods, and they put it in jars, and it goes on the shelf with the year on. You're not grown up until you've been struck, and you get a pin for it. There's a man of fifty-one who never has been. It goes round him.
This year it's coming up. It's coming up out of the cloud, and it isn't going for the rods, it's going for the Jar House.
"""
from tools import handbuilt_home_tordenvik as TW

KEY, PREFIX = "tordenvik", "trd"
LAND = "Tordenvik"
JARS, WENTIN, THUNDER = TW.JARS, TW.WENTIN, TW.THUNDER
PARENT, DEEPS = LAND, "handbuilt_home_tordenvik_deeps"
OPEN = {LAND: "handbuilt_home_tordenvik"}
ZONE_LEVELS = {LAND: [60, 60], JARS: [60, 60], WENTIN: [60, 60], THUNDER: [60, 60]}
QUEST_MAPS = {"barskog": ("tools.handbuilt_home_barskog", "START", None)}
REWARD_START = 205
LIFT, QUEST_LIFT = 19, 16            # rares and bosses 79, quests 77 and 78


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Stray Spark": _m("elemental_caster", "th_stray_spark", "caster", "fire", ["In Your Hair", "Jumps to the Next Thing", "Goes Off Under the Bed"]),
    "Lightning, Going Home": _m("elemental_caster", "th_going_home", "caster", "nature", ["Up Through Your Boots", "Doesn't Stop for You", "Takes the Short Way"]),
    "Storm Gull": _m("beast_fast", "th_storm_gull", "beast", "physical", ["Had Your Sandwich", "Shakes a Shock Off", "Straight Down"]),
    "Thunder Ram": _m("beast_large", "th_thunder_ram", "beast", "nature", ["Rubs Its Feet on the Grass", "Touches You With One Horn", "All of It, at a Run"]),
    "Glass Cat": _m("beast_fast", "th_glass_cat", "beast", "physical", ["You Can See the Tree Through It", "Rings When It Lands", "Splinters"]),
    "Copper-Back Lizard": _m("beast_large", "th_copper_lizard", "beast", "nature", ["Been Lying on the Wire", "Tail Like a Whip, and Then Some", "Won't Get Off the Path"]),
    "Small Squall": _m("elemental_caster", "th_small_squall", "caster", "frost", ["Umbrella Inside Out", "Hail, Just on You", "Goes Round to the Other Side"]),
    "The Ram That Was Struck Twelve Times": _m("beast_large", "th_rare_twelve", "rare", "nature", ["Doesn't Even Look Up", "Twelve Times, One After Another", "Smells of Burned Wool", "Gives You One of His"], mult=2.0),
    "The Bird That Brings the Weather": _m("beast_fast", "th_rare_weatherbird", "rare", "frost", ["It Goes Dark", "One Beat of Its Wings", "Rain, All Down One Side", "Takes the Sun With It"], mult=1.9),
    "The Weathercock That Got Down": _m("elemental_bruiser", "th_rare_weathercock", "rare", "physical", ["Swings Round to Point at You", "Green Right Through", "Been Up There for Two Hundred Years", "Wind's From the Fist"], mult=2.0),
    # ---------------------------------------------------------------- the Jar House
    "Jar With Legs": _m("elemental_bruiser", "th_jar_thing", "warrior", "nature", ["Rattles", "Bangs on the Inside", "Lets a Bit Out at You"], JARS),
    "Shelf-Spark": _m("elemental_caster", "th_shelf_spark", "caster", "nature", ["Hums at You", "Out Through the Keyhole", "Lights Up Your Bones"], JARS),
    "Labeler on the Night Shift": _m("humanoid_warrior", "th_labeler", "warrior", "physical", ["Sticks One on You", "Holds Up the Lamp", "Says You're on the Wrong Shelf"], JARS),
    "Wire Hound": _m("beast_fast", "th_wire_hound", "beast", "nature", ["Goes Round the Shelves", "Copper Collar", "Bites, and It Goes Right Through You"], JARS),
    "The Bottler": _m("humanoid_caster", "th_boss_bottler", "boss", "nature", ["Holds Out the Jar", "Gets the Lid On", "Shakes It to See"], JARS, 2.6),
    "Old Crackle, In Since the First Year": _m("elemental_bruiser", "th_boss_crackle", "boss", "fire", ["Six Hundred Years of It", "Tells You About the Old Days", "Pulls the Chain Tight"], JARS, 2.7),
    "Flash, and After": _m("elemental_caster", "th_boss_flash", "boss", "nature", ["You See Her", "And Then You Hear Him", "Count Them"], JARS, 2.7),
    "The Mast That's Had Enough": _m("elemental_bruiser", "th_boss_mast", "boss", "nature", ["Struck Every Day of Its Life", "Gives It Back", "Bolts Coming Out"], JARS, 2.7),
    "The Storm Queen, Come for Her Children": _m("humanoid_caster", "th_boss_storm_queen", "boss", "nature", ["Puts Her Ear to a Jar", "Both Spears", "Every One of Them Knows Her"], JARS, 2.9),
    "The Quiet Afterward": _m("elemental_caster", "th_boss_after_jars", "boss", "shadow", ["Nothing, for a Moment", "All the Lids Come Off", "Takes Your Breath to Fill One"], JARS, 2.8),
    # ---------------------------------------------------------------- the caves
    "Spark in the Root": _m("elemental_caster", "th_root_spark", "caster", "nature", ["Looking for the Way Out", "Round Again", "Shatters, and It's Two of Them"], WENTIN),
    "The Oak That's All Glass": _m("elemental_bruiser", "th_boss_glassoak", "boss", "nature", ["Drops a Leaf, Point First", "Lit From the Inside", "Won't Bend"], WENTIN, 2.4),
    "Mutter": _m("elemental_bruiser", "th_mutter", "warrior", "shadow", ["Says Something Behind You", "Rolls Over", "Loses Count"], THUNDER),
    "The One Who Comes After": _m("elemental_bruiser", "th_boss_comesafter", "boss", "nature", ["You'd Thought It Had Gone", "And Again, Farther Off", "Right Over Your Head"], THUNDER, 2.4),
}
HEAVY = {"The Bottler": "Puts You In One", "Old Crackle, In Since the First Year": "The First One That Ever Came Down", "Flash, and After": "Both at Once", "The Mast That's Had Enough": "Falls Down on Purpose", "The Storm Queen, Come for Her Children": "Asks You Where They Are", "The Quiet Afterward": "The Bang",
         "The Oak That's All Glass": "Comes Down in One Piece", "The One Who Comes After": "Catches Up"}
HEROIC_ONLY = ("The Quiet Afterward",)
TABLES = {
    LAND: {"open_zone": {"Storm Gull": 3, "Small Squall": 3, "Thunder Ram": 2, "Copper-Back Lizard": 1}, "subzones": {
        "Gnistby": None, "The Down": {"Thunder Ram": 7, "Storm Gull": 2, "The Ram That Was Struck Twelve Times": 0}, "The Long Rods": {"Lightning, Going Home": 5, "Copper-Back Lizard": 4}, "The Struck Field": {"Lightning, Going Home": 6, "Stray Spark": 3}, "The Jar House": {"Stray Spark": 5, "Copper-Back Lizard": 3}, "The Bell Cape": {"Small Squall": 4, "Storm Gull": 4, "The Bird That Brings the Weather": 0},
        "The Kettle Stacks": {"Storm Gull": 5, "Small Squall": 4}, "The Cloud Stairs": {"Small Squall": 5, "Lightning, Going Home": 3}, "The Glass Wood": {"Glass Cat": 7, "Stray Spark": 2}, "The Earthing House": {"Stray Spark": 4, "Storm Gull": 2, "The Weathercock That Got Down": 0}}},
}
_N = {"herb_dreamfoil": 2, "herb_golden_sansam": 3, "herb_mountain_silversage": 4, "ore_thorium": 5}
NODES = {"tordenvik": {"slots": 32, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Ram That Was Struck Twelve Times": [("Twelve-Pin Collar", "neck", "of the Champion", None, S), ("Singed Fleece Mantle", "shoulder", "of the Prophet", _a("cloth"), H), ("Horn That Still Stings", "main_hand", "of the Champion", _w("mace_1h"), S), ("Hooves of the Dry Hill", "feet", "of the Defender", _a("plate"), S)],
    "The Bird That Brings the Weather": [("Cloak With Its Own Weather", "back", "of the Hunt", _a("cloth"), Y), ("Overcast Hood", "head", "of the Tiger", _a("leather"), A), ("Quill Dipped in Rain", "ranged", "of the Invoker", _w("wand"), I), ("Low-Pressure Band", "ring", "of the Restorer", None, H)],
    "The Weathercock That Got Down": [("Verdigris Breastplate", "chest", "of the Defender", _a("plate"), S), ("Arrow Off the Vane", "two_hand", "of the Hunt", _w("polearm"), A), ("North-Pointing Ring", "ring", "of the Tiger", None, A), ("Gauntlets From the Steeple", "hands", "of the Hunt", _a("mail"), Y)],
    "The Bottler": [("Bottler's Thick Gloves", "hands", "of the Hunt", _a("mail"), Y), ("Lid With a Light Under It", "off_hand", "of the Sorcerer", None, I), ("Apron With a Hole Burned in It", "chest", "of the Prophet", _a("cloth"), H), ("Funnel-Spout Cudgel", "main_hand", "of the Tiger", _w("mace_1h"), A)],
    "Old Crackle, In Since the First Year": [("Link of the First Chain", "ring", "of the Champion", None, S), ("Sash the Color of an Old Storm", "waist", "of the Invoker", _a("cloth"), I), ("Six-Hundred-Year Spark", "off_hand", "of the Invoker", None, I), ("Shackle-Iron Bracers", "wrist", "of the Defender", _a("plate"), S)],
    "Flash, and After": [("Flash's Slippers", "feet", "of the Sorcerer", _a("cloth"), I), ("After's Boots", "feet", "of the Champion", _a("plate"), S), ("Short-Count Dagger", "main_hand", "of the Monkey", _w("dagger"), A), ("Earring of the Long Pause", "neck", "of the Restorer", None, H)],
    "The Mast That's Had Enough": [("Top Bolt of the Old Mast", "main_hand", "of the Champion", _w("sword_1h"), S), ("Copper-Bound Leggings", "legs", "of the Hunt", _a("mail"), Y), ("Belt of Good Earthing", "waist", "of the Defender", _a("plate"), S), ("Wire-Strung Longbow", "ranged", "of the Hunt", _w("bow"), A)],
    "The Storm Queen, Come for Her Children": [("The Left-Hand Spear", "two_hand", "of the Hunt", _w("polearm"), A), ("Mantle of Black Cloud", "shoulder", "of the Sorcerer", _a("cloth"), I), ("Storm Queen's Circlet", "head", "of the Prophet", _a("cloth"), H), ("Tunic That Stands on End", "chest", "of the Monkey", _a("leather"), A)],
    "The Quiet Afterward": [("Helm of the Held Breath", "head", "of the Champion", _a("plate"), S), ("Empty Jar", "off_hand", "of the Restorer", None, H), ("Leggings of the Long Second", "legs", "of the Tiger", _a("leather"), A), ("Staff That Doesn't Echo", "two_hand", "of the Invoker", _w("staff"), I)],
    "The Oak That's All Glass": [("Glass-Leaf Pauldrons", "shoulder", "of the Hunt", _a("mail"), Y), ("Splinter as Long as Your Arm", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Acorn With a Light in It", "neck", "of the Eagle", None, X), ("Shield With the Sun Behind It", "off_hand", "of the Defender", _w("shield"), S)],
    "The One Who Comes After": [("Rolling-Thunder Maul", "two_hand", "of the Champion", _w("mace_2h"), S), ("Ear-Wool, Silver Clasp", "neck", "of the Tiger", None, A), ("Wraps of the Second Echo", "wrist", "of the Restorer", _a("cloth"), H), ("Belt That Hums a Bit", "waist", "of the Monkey", _a("leather"), A)],
}
LORE = {
    JARS: "You put it by for the winter. It's what you do with a harvest. It started with one jar, on a windowsill, and there was a light in it, and nobody could bear to let it out. There are eleven thousand now. They're on oak shelves, in order, and every one's got a label. It keeps very well. If you go in by yourself then you'll notice that they hum, and that it's nearly a tune.",
    WENTIN: "There used to be a wood here, only an ordinary one. It was struck, all of it, in one night, and it went to glass from the leaves down. The lightning went on into the ground, looking for something, and it left the way that it had gone behind it. You can walk down it. It gets smaller and smaller. It never did find it.",
    THUNDER: "There's a cave at the bottom of the Stairs, where the pillars go in under the land. The thunder rolls in there when it's done. It's heavy, and it's tired, and it's been shouted at people all day. They say that if you've lost your temper then you ought to go and sit at the front, and you'll hear what it sounds like from the outside.",
    "The Bottler": "He's got the steadiest hands in Tordenvik. It comes down the wire, and you've got about as long as a blink to get the lid on, and he's not missed one for thirty years. He doesn't go home much. He says that they look at him, on the way in. He's told himself that it's only the light.",
    "Old Crackle, In Since the First Year": "It was the first one that they ever caught, and it was on a windowsill for a hundred years before there was a shelf. It's gone yellow. It's got a chain on, because it broke the jar. It's seen all of them come in after it, and it used to tell them that it wouldn't be for long.",
    "Flash, and After": "They came down together. You only ever see the one of them. She's the quick one, and she's gone before you've turned round, and he's always just behind her, shouting for her to wait. They put her in a jar. They didn't notice him. He got in by himself, so that he'd be next to her.",
    "The Mast That's Had Enough": "It's the oldest rod on the coast, and it was put up in the middle of the house so that they'd never have to go outside. It's been struck every day for four hundred years. It never complained about it. You wouldn't have known. It was just last week that it bent down, and it undid its own bolts.",
    "The Storm Queen, Come for Her Children": "She'd thought that they'd all come home by themselves. They always did. You let them out to play, and they go down, and they come up again by a different road. It took her six hundred years to notice that it had got so quiet. She went and she looked in all of the places. And then she put her ear down against the bottom of the land, and she heard humming.",
    "The Quiet Afterward": "There's a bit after the bang, when you've still got your shoulders up. Nobody's ever put a name to it. It's lived in the empties, at the back of the house, where the jars go when they've cracked. It's got no noise in it at all. It's been told that there's a house full of other people's voices next door.",
    "The Oak That's All Glass": "It's where it came down first. It was four hundred years old when it was struck, and it's stood there for a hundred since, with every leaf on. It's still got it, right in the middle. You can see it going round. The oak doesn't know that it's dead. It thinks that it's been a very long, bright day.",
    "The One Who Comes After": "You'll have counted for it when you were small. You see the flash, and you say, 'One, and two, and three.' You're counting for *him*. He's never been first to anything in his life. He lies there in the dark with all the rest of them muttering round him, and he's still trying to work out how she always knows when to go.",
}
TOWN = dict(
    map=TW, inn="trd_innkeeper", trainers={"trd_goblin": ["engineering"], "trd_tauren": ["alchemy", "herbalism"]},
    box=("mailbox_trd_innkeeper", (153, 189), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. It's made out of wood, and it's on a wooden post, and there's a sign on it that says 'WE TRIED THE OTHER KIND.'"),
    vendors={
        "trd_innkeeper": ("Thorgerd Hair-on-End", "kharad", "female", 26, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Touch the post before you touch me! It's only manners. (There's a crack, and a smell of burned toast.) Now you can come in. It's wooden spoons, and it's wooden plates, and if there's a noise in the night then keep your feet off the floor. How many times have you been done? You've not been done at *all*? Oh, bless you."),
        "trd_shop": ("Lodin Thick-Soles", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "It's all about boots, up here. There's four inches of cork on those, and there's a layer of wool, and there's another one of cork. I'm five foot shorter than you'd think. I do pins as well, for when you've been done, there's a plain one, and there's one with a little ray on it for if you were on a roof."),
        "trd_smith": ("Brandulf Copper-Thumb", "kharad", "male", 23, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "It's forty miles of wire that we've got up, and I drew every inch. You want to stand on the mat while I've got hold of this. It's not the hammer that you've got to look out for, it's when I put the hammer *down*. I've had it four times. That one was the third. I couldn't taste anything but pennies until the spring."),
    },
    people={
        "trd_reaper": ("Sigga Nine-Times", "kharad", "female", 13, "down", "Head down when you're in the rows, and if your teeth start to itch then *lie* down. I'm the Reaper. I say when we go out and when we come in. It's nine, since you're looking. You stop minding at about six. I've got a jug at home that rattles when I walk past it."),
        "trd_never": ("Audgeir Never-Yet", "kharad", "male", 42, "right", "I do the labels. It's an indoor sort of a job, and it's a good one, and somebody's got to have a neat hand. No, I haven't got a pin on. I must have left it on my other coat. (He's gone red right up to his hat.) I've got fifty-one. I mean that I'm fifty-one. I've not got any."),
        "trd_goblin": ("Jixi Ampwick", "goblin", "female", None, "left", "Don't write that down. Are you press? OK, listen, it's *light*, in a *jar*, and it doesn't go out, and they use it for finding their slippers! I've got a room full of drawings. I've got one of a boat with no sail on. I haven't slept since autumn, and I don't think it's the coffee."),
        "trd_tauren": ("Kuruk Hears-It-Coming", "tauren", "male", None, "right", "My people say that thunder is the sky's drum. I came a long way to hear it from up close. It's not a drum. I've listened to it for a year now, every night, with my hoof on the ground. I think that it's somebody calling people in for their dinner."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"trd_rods", "trd_bell", "trd_glass", "trd_stairs", "trd_stacks", "trd_ram", "trd_bath"}
ELSEWHERE = {
    "trd_rods": ("tordenvik", TW.NPCS["rods"], ("Eyvind Row-Walker", "kharad", "male", 15, "up", "Mind the furrow. It likes a furrow, it gives it something to follow. You put your rod in at the end of winter, and you keep the birds off, and you'll have a nice head of it by midsummer. This lot's all facing the wrong way. I didn't turn them, they've turned by themselves.")),
    "trd_bell": ("tordenvik", TW.NPCS["bell"], ("Hjordis Bell-Ringer", "kharad", "female", 28, "up", "Shush a minute. (She's got one hand flat on the bell.) No, that's only the kettle. It's one for coming, and it's two for here, and it's three for get under the table. I've done this since I was a girl. I did a *four* last night. I had to make it up.")),
    "trd_glass": ("tordenvik", TW.NPCS["glass"], ("Signe Leaf-Sweeper", "kharad", "female", 38, "left", "Walk on the sacking. If you walk on the leaves then you'll cut your boots to ribbons, and you'll make an awful noise. It's lovely in the autumn. It isn't autumn that does it, it's the frost. They come down one at a time, all night, and every one of them goes *ting*.")),
    "trd_stairs": ("tordenvik", TW.NPCS["stairs"], ("Vestein Stair-Sweeper", "kharad", "male", 7, "right", "They all ask me who built it. I say, 'Nobody. It just does it, if you let it cool down slowly.' My wife says that it's the same with me. I sweep it down as far as the forty-first step, and I don't go on past that. There's somebody muttering.")),
    "trd_stacks": ("tordenvik", TW.NPCS["stacks"], ("Gro Egg-Climber", "kharad", "female", 34, "down", "You didn't look down, did you? You've gone green. Hold on to that rope, and look at my hat. I come over here for the eggs. You've got to know which gulls have got a charge on them. If its feathers are lying flat then you can have the egg. If they aren't, then that's its egg.")),
    "trd_ram": ("tordenvik", TW.NPCS["ram"], ("Halldor Ram-Comber", "kharad", "male", 31, "left", "Don't stroke him! They build it up, you see, rubbing along on the grass, and then they look round for somebody to give it to. He's as good as gold if he's just been earthed. I've got a bit of chain that I tie to his foot. He looks as if he's walking a very small dog.")),
    "trd_bath": ("tordenvik", TW.NPCS["bath"], ("Mother Thorbjorg", "kharad", "female", 24, "up", "Boots off, and in up to the ankle. It's what you do when you've been struck, dear, you come here and you let the rest of it out. Some of them cry, and some of them can't stop laughing. I had one who could tell me what I'd be having for dinner. It'll pass, dear. There's a biscuit.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["The grass is all lying flat in here, in a ring, and it's all pointing out from the middle. It's warm. Something came down here and had a little rest.", "There's a glass thing in the grass, like a root, as long as your arm. It's got a bubble in it, and there's a bit of light in the bubble.", "Somebody's hung up a row of spoons on a string. They're pointing north, all of them, and so's your belt buckle."],
    "behind": ["It's in the lee of the rock, where it's dry. There's a wooden box, on four wooden legs, and somebody's burned 'SAFE' on it with a hot wire.", "You squeeze in behind the black pillars, and it's very still, and you can feel your hair settling down."],
    "island": ["There's nothing under this but cloud. It flickers. You can see your own feet lit up from below, and then it's dark, and you count.", "It's a black rock with grass on it, about as big as a room, and there's a nest, and there's a chair. It's got a rope round it. It's a good place to be by yourself."],
}
from tools.tordenvik_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
