"""
Vidmark (60), the second country of Thunvald (docs/thunvald_plan.md, docs/vidmark_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_vidmark.py and handbuilt_home_vidmark_deeps.py, the fights are combat/encounters/vidmark.py and the quests are tools/vidmark_quests.py.

THE STORY. If your grandfather was great enough then they built him in stone, a mile high, and you live in his shadow. It's the best address there is. If he wasn't, then you live in the sun, and it isn't only that it's hot. There's a statue here that they stopped at the knees. He was carved for holding a pass, and then somebody said that he'd run away from it.
His people have got two strips of shade as wide as a cart, and they put the babies there. He didn't run. It was the other one who ran, the one whose shadow the town's in, and it's written down inside him, where nobody's allowed to go. They're a proud people. You'd think that it would make them lie about it. It's what makes them stop.
"""
from tools import handbuilt_home_vidmark as TW

KEY, PREFIX = "vidmark", "vdm"
LAND = "Vidmark"
REEVE, APRON, SHORT = "The Hollow Reeve", "Under Her Apron", "The Short One's Quarry"
PARENT, DEEPS = LAND, "handbuilt_home_vidmark_deeps"
OPEN = {LAND: "handbuilt_home_vidmark"}
ZONE_LEVELS = {LAND: [60, 60], REEVE: [60, 60], APRON: [60, 60], SHORT: [60, 60]}
QUEST_MAPS = {"skarhavn": ("tools.handbuilt_home_skarhavn", "START", None)}
REWARD_START = 29
LIFT, QUEST_LIFT = 16, 13            # rares and bosses 76, quests 74 and 75


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Vid Wolf": _m("beast_fast", "th_steppe_wolf", "beast", "physical", ["Runs You Till You Drop", "Hamstring", "There's Another One Behind You"]),
    "Long-Grass Ox": _m("beast_large", "th_grass_ox", "beast", "physical", ["Hill With Horns", "Leans", "Didn't See You There"]),
    "Antler Hare": _m("beast_fast", "th_antler_hare", "beast", "physical", ["Eight-Point Rack", "Boxes Your Ears", "Straight Up in the Air"]),
    "Rut Boar": _m("beast_large", "th_stone_boar", "beast", "nature", ["Tusk Like a Plowshare", "Rock on Its Back", "Follows the Wheel Tracks"]),
    "Shadeless Vulture": _m("beast_fast", "th_dust_vulture", "beast", "physical", ["Long Bare Neck", "Waits for You to Sit Down", "Great Dusty Wings"]),
    "Shade-Warden": _m("humanoid_warrior", "th_gate_guard", "warrior", "physical", ["Shoves You Out of It", "Spear Butt", "Not One Foot Over the Line"]),
    "Polisher of the Reeve": _m("humanoid_caster", "th_carver", "caster", "holy", ["Dazzles You", "Rubs It Out", "We Don't Speak of That"]),
    "Noon-Struck Stone": _m("elemental_bruiser", "th_sand_statue", "warrior", "fire", ["Hot Slab", "Cracks in the Sun", "Falls Where You're Standing"]),
    "Old Halfacre": _m("beast_large", "th_rare_ox", "rare", "physical", ["Whole Field on His Back", "Turns Round Slowly", "Slow, and Then Not Slow", "Mud Up to the Eyes"], mult=1.9),
    "The King of the Hares": _m("beast_fast", "th_rare_hare", "rare", "physical", ["Forty Points at Once", "Both Feet, Your Majesty", "Kicks Dirt in Your Eyes", "Has You Surrounded"], mult=1.9),
    "The Weather Itself": _m("beast_large", "th_boss_ram", "rare", "nature", ["Puts Its Head Down", "Thunder in All Four Feet", "Rain on One Side of You", "Clears Up After"], mult=2.0),
    # ---------------------------------------------------------------- the Hollow Reeve
    "Boot-Warden": _m("humanoid_warrior", "th_gate_guard", "warrior", "physical", ["Bars the Stair", "Shield to the Face", "Nobody Goes Up"], REEVE),
    "Polisher on the Ladders": _m("humanoid_caster", "th_carver", "caster", "holy", ["Bucket of Lye", "Sands You Down", "Bright as a Button"], REEVE),
    "Draft on the Stair": _m("elemental_caster", "th_draft", "caster", "nature", ["Up Your Sleeves", "Whistles Through You", "Slams the Door"], REEVE),
    "Carved Deed": _m("elemental_bruiser", "th_sand_statue", "warrior", "physical", ["Steps Down Off the Wall", "Stone Fist", "It Didn't Happen Like That"], REEVE),
    "Grimulf, Who Minds the Boot": _m("humanoid_warrior", "th_chain_warden", "boss", "physical", ["Ring of Keys", "Hobnails", "Shuts You In the Heel"], REEVE, 2.6),
    "The Draft in His Knee": _m("elemental_caster", "th_boss_draft", "boss", "nature", ["Moans in the Joint", "Blows You Off the Ladder", "Colder Farther Up"], REEVE, 2.6),
    "Keeper Aldis of the Polish": _m("humanoid_caster", "th_high_keeper", "boss", "holy", ["You'd Have Done the Same", "Mirror-Bright", "Puts Her Hand Over the Words"], REEVE, 2.7),
    "The Heart They Gave Him": _m("elemental_bruiser", "th_boss_heart", "boss", "fire", ["Beats", "Red Granite", "Too Big for His Chest"], REEVE, 2.7),
    "What He'd Rather You Didn't Know": _m("elemental_caster", "th_boss_statue", "boss", "shadow", ["In His Own Voice", "Looks Away", "All That Stone"], REEVE, 2.9),
    "What's Nesting in His Eye": _m("beast_fast", "th_boss_eagle", "boss", "nature", ["Lightning Off the Lashes", "Drops You Down the Nose", "Best View in Thunvald"], REEVE, 2.8),
    # ---------------------------------------------------------------- the caves
    "Something in the Pockets": _m("vermin_sneaky", "th_potsherd_lizard", "beast", "physical", ["Old Buttons", "Bites Your Fingers", "Back Into the Lining"], APRON),
    "Cub That Isn't a Cub": _m("beast_large", "th_root_bear", "beast", "physical", ["Swats", "Wants Up", "Doesn't Know How Big It Is"], APRON),
    "The Bear That She Let In": _m("beast_large", "th_rare_bear", "boss", "nature", ["Paw as Big as a Door", "Hugs", "Hasn't Been Woken Before"], APRON, 2.4),
    "Chip Off the Shin": _m("elemental_bruiser", "th_sand_statue", "warrior", "physical", ["Sharp Edge", "Rolls Over Your Foot", "Half a Face"], SHORT),
    "Echo of a Mallet": _m("elemental_caster", "th_draft", "caster", "arcane", ["Tap", "Tap, Tap", "Won't Leave Off"], SHORT),
    "The Stroke He Didn't Strike": _m("elemental_bruiser", "th_boss_chisel", "boss", "physical", ["Held Over Your Head", "Ninety Years of It", "Finishes the Job"], SHORT, 2.4),
}
HEAVY = {"Grimulf, Who Minds the Boot": "Boot Comes Down", "The Draft in His Knee": "All the Doors at Once", "Keeper Aldis of the Polish": "Not Another Word", "The Heart They Gave Him": "Skips One", "What He'd Rather You Didn't Know": "It Was Me", "What's Nesting in His Eye": "Blinks",
         "The Bear That She Let In": "Rolls Over on You", "The Stroke He Didn't Strike": "Down It Comes"}
HEROIC_ONLY = ("What's Nesting in His Eye",)
TABLES = {
    LAND: {"open_zone": {"Vid Wolf": 4, "Long-Grass Ox": 2, "Antler Hare": 4, "Rut Boar": 3, "Shadeless Vulture": 1}, "subzones": {
        "Langskygge": None, "The Bright Side": None, "The Fallen Arm": {"Antler Hare": 6, "Rut Boar": 3, "The King of the Hares": 0}, "The Counting Stones": {"Vid Wolf": 6, "Antler Hare": 2}, "The Wallow": {"Long-Grass Ox": 7, "Shadeless Vulture": 2, "Old Halfacre": 0}, "The Listening Well": {"Vid Wolf": 4, "Shadeless Vulture": 4},
        "The Reeve": {"Polisher of the Reeve": 6, "Shade-Warden": 4}, "The Mother": {"Long-Grass Ox": 3, "Vid Wolf": 4, "The Weather Itself": 0}, "The Drummer": {"Shade-Warden": 6, "Rut Boar": 3}, "The Short One": {"Noon-Struck Stone": 6, "Shadeless Vulture": 3}}},
}
_N = {"herb_dreamfoil": 3, "herb_golden_sansam": 4, "herb_sungrass": 3, "ore_thorium": 4}
NODES = {"vidmark": {"slots": 32, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Old Halfacre": [("Yoke That He Wouldn't Wear", "shoulder", "of the Champion", _a("plate"), S), ("Ox-Tail Lash", "ranged", "of the Sorcerer", _w("wand"), I), ("Turf-Backed Bulwark", "off_hand", "of the Defender", _w("shield"), S), ("Halfacre's Bell", "neck", "of the Prophet", None, H)],
    "The King of the Hares": [("Crown of Forty Points", "head", "of the Monkey", _a("leather"), A), ("Lucky Back Foot", "ring", "of the Tiger", None, A), ("Leaping Greaves", "feet", "of the Eagle", _a("mail"), Y), ("Scepter Made of a Carrot", "main_hand", "of the Restorer", _w("mace_1h"), H)],
    "The Weather Itself": [("Rain on the One Side", "back", "of the Invoker", _a("cloth"), I), ("Thunder-Shod Maul", "two_hand", "of the Champion", _w("mace_2h"), S), ("Hail-Dented Hauberk", "chest", "of the Hunt", _a("mail"), A), ("Clear Spell After", "ring", "of the Eagle", None, X)],
    "Grimulf, Who Minds the Boot": [("Bootlace as Long as a Street", "waist", "of the Tiger", _a("leather"), A), ("Heel-Iron", "main_hand", "of the Champion", _w("mace_1h"), S), ("Keys to Every Stair", "neck", "of the Defender", None, S), ("Hobnailed Stompers", "feet", "of the Champion", _a("plate"), S)],
    "The Draft in His Knee": [("Door That Kept Slamming", "off_hand", "of the Defender", _w("shield"), S), ("Whistling Sleeves", "chest", "of the Sorcerer", _a("cloth"), I), ("Knee-Joint Oil", "off_hand", "of the Restorer", None, H), ("Bow Strung With the Wind", "ranged", "of the Hunt", _w("bow"), A)],
    "Keeper Aldis of the Polish": [("Rag She Did It With", "hands", "of the Prophet", _a("cloth"), H), ("Mirror-Bright Pauldrons", "shoulder", "of the Eagle", _a("mail"), Y), ("Staff of the Second Coat", "two_hand", "of the Restorer", _w("staff"), H), ("Ring Worn Smooth", "ring", "of the Invoker", None, I)],
    "The Heart They Gave Him": [("Chip of the Red Granite", "main_hand", "of the Tiger", _w("dagger"), A), ("Belt From Inside the Ribs", "waist", "of the Champion", _a("plate"), S), ("Heartbeat Drumhead", "legs", "of the Monkey", _a("leather"), A), ("Red Pebble, Still Warm", "neck", "of the Eagle", None, X)],
    "What He'd Rather You Didn't Know": [("Sword He Threw Away", "main_hand", "of the Champion", _w("sword_1h"), S), ("Helm That Looked Back", "head", "of the Defender", _a("plate"), S), ("Robe of the Plain Truth", "chest", "of the Restorer", _a("cloth"), H), ("Boots for Getting Home In", "feet", "of the Tiger", _a("leather"), A)],
    "What's Nesting in His Eye": [("Lash as Long as a Spear", "two_hand", "of the Champion", _w("polearm"), S), ("Tear-Duct Crystal", "off_hand", "of the Sorcerer", None, I), ("Bracers of the Best View", "wrist", "of the Hunt", _a("mail"), A), ("Nest-Down Leggings", "legs", "of the Prophet", _a("cloth"), H)],
    "The Bear That She Let In": [("Rug, Still Warm", "back", "of the Defender", _a("leather"), S), ("Claw That Knocked First", "main_hand", "of the Champion", _w("axe_1h"), S), ("Apron-String Sash", "waist", "of the Restorer", _a("cloth"), H), ("Honey-Paw Mitts", "hands", "of the Tiger", _a("leather"), A)],
    "The Stroke He Didn't Strike": [("Chisel, Held Ninety Years", "main_hand", "of the Tiger", _w("dagger"), A), ("Mallet of the Next Stroke", "two_hand", "of the Champion", _w("mace_2h"), S), ("Quarry-Dust Hood", "head", "of the Invoker", _a("cloth"), I), ("Shinplates of the Short One", "legs", "of the Defender", _a("plate"), S)],
}
LORE = {
    REEVE: "They always build them hollow. It's so that there's somewhere to put what he did. You start at the boot, and his boyhood's in there, and you go up by the knee and the belt, and by the time that you've got to his chest you're in among the battles. At the top there's a room behind the mouth, and when the wind's right it says his name. There's one floor that's been bricked up. It's the pass at Holmgang. They've put a very big painting in front of it.",
    APRON: "When the first winter came they'd nowhere to put the little ones, and the Mother said that they could all come under here. So when she was carved they left a room. It smells of bread. There's a hook at the door for every child that she took in, and there are four hundred and six, and one of them's a good deal higher up than the others, and it's got fur on it.",
    SHORT: "They cut him where he stands. It's all still here, there's the scaffold, and there's a sandwich. A man rode in and said, 'Stop,' and they stopped. The mason had his mallet up. He put it down again very slowly. You can hear that they'd got the rhythm of it, and you can hear exactly where it leaves off.",
    "Grimulf, Who Minds the Boot": "His father minded it, and his father before him. It's a good job, it's indoors. He's never been up the stair. He asked once, when he was eight, and he was told that there wasn't anything up there but dust and glory. He's had a chair at the bottom for fifty years, and he's listened to them going up with their buckets. He's not stupid. He's started to wonder what dust would want with that much soap.",
    "The Draft in His Knee": "There's a crack at the back of the joint, where the frost got in. They stuffed it with sheep. It comes up the stair like a herd, and it opens the doors that it isn't supposed to. If you let it alone it'd have the whole place aired out in a week.",
    "Keeper Aldis of the Polish": "She was nineteen when they showed her. They take you up, and they let you read it, and they put the rag into your hand. You could have run out and told them all. Nobody ever had. She thought about the four hundred families in the shade, and all of the babies asleep. She thought, 'He's been dead for so long. Who's it hurting?' She's got a sister who married a man from the Bright Side.",
    "The Heart They Gave Him": "He hadn't got one in the plans. The masons' guild sent a note up, 'We've left a gap,' and nobody'd answer it. So they put in the best bit of red granite that they'd got left over, from the Drummer. It's a dancer's heart, and it's in a man who never tapped his foot. It's always been a bit too much for him.",
    "What He'd Rather You Didn't Know": "It says it in his own hand. 'I ran, and Hakon stayed. He'd got the smaller sword.' He'd meant to tell them when he got home. But they'd got the drums out, and they had put flowers on his horse. They'd already started to cut the stone. He left it where it'd be found, and he lived for fifty more years, and he went up there every day to see if anybody'd found it.",
    "What's Nesting in His Eye": "She's got the left one. There's a branch of lightning laid across the lid like a shutter, and there are two chicks in there, and they've got the whole of Vidmark for a garden. When she comes home, people down in the grass look up, and they say, 'He winked.'",
    "The Bear That She Let In": "It was only little, and it was snowing. She said, 'Well, you'd better wipe your feet.' It's four hundred years ago. It went to sleep in between two of the boys, and it was still asleep when they'd got up, and grown up, and gone. It's going to ask you where everybody is. You'll want to think about what you say.",
    "The Stroke He Didn't Strike": "It was going to be a good one. It'd have taken off the last of the waste from over the knee, all in one piece. You can't just not do a thing like that. It's been up there, over the block, with the whole weight of a man's shoulders behind it, waiting for somebody to say that it's all right.",
}
TOWN = dict(
    map=TW, inn="vdm_innkeeper", trainers={"vdm_tauren": ["herbalism", "skinning"], "vdm_undead": ["tailoring"], "vdm_orc": ["mining"]},
    box=("mailbox_vdm_innkeeper", (114, 60), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox, and it's on a little cart of its own, with a brake."),
    vendors={
        "vdm_innkeeper": ("Thorgunn Roll-Along", "kharad", "female", 2, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "It's twelve steps from the bar to the bed, and we've moved four miles while you were doing it. Don't mind the soup, it's always at a slant. If you feel a jolt in the night then that's only Vidar taking the brake off. I can bind your hearth here, but I'll be honest with you, I couldn't tell you where 'here' is going to be."),
        "vdm_shop": ("Hjordis Cartwheel", "kharad", "female", 47, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "I've a drawer for small people. It came in last month, and I thought that it was a joke. It's got little tiny *corks*. My husband had one up his nose for two days. You go ahead and climb in, it's easier than me passing things down."),
        "vdm_smith": ("Kolbein Tire-Iron", "kharad", "male", 23, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "It's all wheels. There are three hundred and twelve wheels in this town, and there's always one of them that squeaks, and it stops when I come round the corner. I'll do your sword. I'll do it with my *fingernail*, if you'll hold on tight to the other end."),
    },
    people={
        "vdm_wheel": ("Vidar, Who Moves the Town", "kharad", "male", 42, "down", "It goes at noon, and it goes at six, and it's got to be all together. If the brewhouse gets left behind in the sun then I'd have a riot. Do you see the edge of it there, on the grass? That's his hatband. We'll be under his chin by supper. We've never been caught out in the light, not in ninety years, and it won't be me."),
        "vdm_shade": ("Askild Long-Shade", "kharad", "male", 12, "down", "Stand in under here, and be welcome. That's my grandfather that you're standing in. He held the pass at Holmgang by himself, from the sunrise until the sunset, with a broken sword. It's a great deal to live up to. You'll find that I sit very straight."),
        "vdm_skald": ("Tove Half-Verse", "kharad", "female", 37, "left", "I can do you the Reeve's lay. It's got sixty verses, and it's very stirring, and nobody's allowed to ask me about verse thirty-one. It says, 'And what befell at noontide none may tell.' I was nine years old when I learned that. I put my hand up. I said, 'Why not?' I had to stand in the sun."),
        "vdm_orc": ("Ezgar Whetsun, Off the Caravan", "orc", "female", 21, "right", "I came up from Skarhavn on a cheese. It's good soil. It's the *best* soil. I've had my hands in it, and it goes down forty feet, and they don't grow a thing. I asked why. They said that if you plant something then you've got to stay where it is."),
        "vdm_tauren": ("Wenyeh, Who Knows Grass", "tauren", "female", 12, "right", "I closed my eyes when I got here, and I was a girl in Mulgore. It's the same wind. It bends the grass over in the same way. I stood there for so long that a hare sat down on my foot. Then I opened them, and I looked up for the bluffs. There was a *boot*."),
        "vdm_undead": ("Osric Palefinger", "forsaken", "male", 9, "left", "I'm on the delicate side. I haven't got a great deal of skin, and I'd like to hang on to what there is. So you'll understand that I'm very much in favor of the shade. But I went out for a walk yesterday, and I met a small giant with a peeling nose. She was about four years old. She'd got her toes just up to the line, and she wasn't putting them over."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"vdm_camp", "vdm_arm", "vdm_wallow", "vdm_well", "vdm_stones", "vdm_short", "vdm_mother"}
ELSEWHERE = {
    "vdm_camp": ("vidmark", TW.NPCS["camp"], ("Asa Barefoot", "kharad", "female", 30, "down", "You've walked right out here in the sun, without being told to. That's kind of you. There's some water in the skin, it's hot, but it's wet. We don't have a statue. Well, we do, he's over there. You'll have seen his shins. There are two hundred of us, and it's two stripes of shade, so we take it in turns.")),
    "vdm_arm": ("vidmark", TW.NPCS["arm"], ("Gerda Honey-Palm", "kharad", "female", 32, "right", "Nobody knows whose hand it is. It isn't off any of the four, we've measured. It came down in my great-grandmother's time, out of a clear sky, and it lay there with the palm up. She said, 'Well, that's asking for something.' So she put a beehive in it.")),
    "vdm_wallow": ("vidmark", TW.NPCS["wallow"], ("Halfdan Ox-Warm", "kharad", "male", 31, "right", "Don't stand behind that one. Don't stand in front of him. If you stand by his ear, and you hum, then he'll let you live there. I had a cousin who built a hut on one. He was very comfortable, but you could never find him for a wedding.")),
    "vdm_well": ("vidmark", TW.NPCS["well"], ("Ulfhild, Who Listens Down", "kharad", "female", 8, "up", "I dropped a bucket down there when I was a girl. I'm still waiting for the splash. It's a very good well, for listening. There's wind, mostly. You'll get a bird. Last spring I got half of a tune. I hummed it to my daughter, and now everybody's humming it, and nobody knows the end.")),
    "vdm_stones": ("vidmark", TW.NPCS["stones"], ("Runolf Twelve-Counts", "kharad", "male", 9, "down", "When his nose gets to that stone, it's noon. When it's the end of his staff on this one, then you've missed your dinner. It's never been out by so much as a finger. The Reeve can't tell a lie, you see. He's a sundial. It's a pity that they never thought to ask him anything but the time.")),
    "vdm_short": ("vidmark", TW.NPCS["short"], ("Brokki Chisel-Hand", "kharad", "male", 16, "up", "I was the apprentice. I'm a hundred and nine. I was up there with the bucket when the rider came. He never even got down off his horse. My master put his mallet down, and he climbed down the ladder, and he went home, and he wouldn't ever talk about it. I stayed. Somebody ought to be here, in case they change their minds.")),
    "vdm_mother": ("vidmark", TW.NPCS["mother"], ("Hild Apron-String", "kharad", "female", 17, "left", "Are you hungry? You're hungry. She'd never forgive me. That's her, up there. She never fought anybody. There was a bad winter, and she had a big pot. They asked the masons for somebody with a sword, and all of the children stood in front of the quarry gate until they'd carved her instead.")),
}
FACTIONS = {}
DEFAULT_FACTION = "seaward_bench"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["The grass closes up behind you, and there's a ring that's been trodden flat. There are a great many hares sitting in it, and they all stop talking.", "It's the end of somebody's finger, and it's hollow, and it's been fitted out with a bed.", "There's a room under the turf, as cool as a dairy. Somebody from the Bright Side's been coming here to sleep, and they've swept it."],
    "behind": ["It's in the long grass where the shadow doesn't reach. Nobody from the town would ever have looked.", "It's under a wheel chock. The town moved on, and they've left the chock, and they've left this."],
    "island": ["You can see all four of the shadows from here. One of them's got its hand on its hip, and one's dancing, and one's got a child. And there's one that only gets as far as the knees.", "The wind drops. The whole country stands up straight, and it waits, and then it all lies down again."],
}
from tools.vidmark_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
