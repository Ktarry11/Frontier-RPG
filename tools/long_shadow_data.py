"""
The Long Shadow (25-28) and the Old Herd (28-31), between the Barrens and Desolace, with the town of Brim, the Drover's Boot and two caves. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_long_shadow.py, handbuilt_home_old_herd.py and handbuilt_home_long_shadow_deeps.py, the fights are combat/encounters/long_shadow.py, the quests are
tools/long_shadow_quests.py, and the plan is docs/long_shadow_brief.md.

THE STORY. There's a shadow lying on the ground, and it's of a man, and there's no man. He was a drover, and he was as big as the weather, and he brought his herd through here once. He was a giant. He sat down to
get a stone out of his boot. He said to his shadow, "Wait here, I won't be a minute." That was a very long time ago. It's waited. It's kept the grass cool, and it's minded the cattle, and people
have moved in and built a town in its hat. And a month ago it lifted up its head to see if he was coming.
"""
from tools import handbuilt_home_long_shadow as TW

KEY, PREFIX = "long_shadow", "lsh"
SHADOW, HERD = "The Long Shadow", "The Old Herd"
BOOT, CROOK, BELL = "The Drover's Rest", "The Lambing Cave", "The Bell Cave"
PARENT, DEEPS = HERD, "handbuilt_home_long_shadow_deeps"
PARENTS = {CROOK: SHADOW}
OPEN = {SHADOW: "handbuilt_home_long_shadow", HERD: "handbuilt_home_old_herd"}
ZONE_LEVELS = {SHADOW: [25, 28], HERD: [28, 31], BOOT: [29, 31], CROOK: [25, 27], BELL: [28, 30]}
QUEST_MAPS = {}
REWARD_START = 111


def _m(template, lo, hi, sprite, shape, school, names, where=SHADOW, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Long Shadow
    "Glare Lizard": _m("beast_large", 25, 27, "lizard_rock", "beast", "physical", ["Snaps", "Tail Like a Plank", "Lies on the Hot Bit"]),
    "Noon Vulture": _m("beast_fast", 25, 27, "vulture_2", "beast", "physical", ["Has a Go at Your Eyes", "Bald Head-Butt", "Circles"]),
    "Sunstruck Hyena": _m("beast_fast", 25, 27, "fe_hyena", "beast", "physical", ["Laughs at Nothing", "Bites", "Laughs at You"]),
    "Scorpion on the Line": _m("beast_large", 26, 28, "scorpion", "beast", "nature", ["Pinch", "Sting", "Other Pinch"]),
    "Shade-Cutter": _m("humanoid_rogue", 26, 28, "syndicate_rogue_2", "warrior", "physical", ["Long Scissors", "Snip", "Rolls You Up in It"]),
    "One of His Dogs": _m("beast_fast", 26, 28, "ls_shadow_dog", "beast", "shadow", ["Stay", "Cold Teeth", "Goes Round Behind You"]),
    "Big Noon": _m("beast_large", 28, 28, "ps_boss_cave_lion", "rare", "physical", ["One Lazy Paw", "Doesn't Get Up", "Gets Up", "No Shade Anywhere"], mult=1.7),
    "Snip, Who Moves the Line": _m("humanoid_rogue", 28, 28, "syndicate_rogue_3", "rare", "physical", ["Very Long Scissors", "Along the Dotted Line", "Bit Off the Hem", "Sold to the Gentleman in the Hat"], mult=1.7),
    # ---------------------------------------------------------------- the Old Herd
    "Cow That Isn't There": _m("beast_large", 28, 30, "ls_shadow_kodo", "beast", "shadow", ["Walks Through You", "Leans", "Swishes at a Fly"], HERD),
    "Bull That Isn't There": _m("beast_large", 29, 31, "ls_shadow_bull", "beast", "shadow", ["Paws the Ground", "Horns, Nearly", "All of the Weight and None of the Bull"], HERD),
    "Horn-Ridge Harpy": _m("humanoid_caster", 28, 30, "harpy_2", "caster", "nature", ["Screeches", "Drops a Rock", "Goes for Your Hat"], HERD),
    "Herd-Thief Outrider": _m("humanoid_warrior", 28, 30, "centaur_2", "warrior", "physical", ["Lasso", "Kicks Backwards", "That's My Cow"], HERD),
    "Walking Cairn": _m("elemental_bruiser", 29, 31, "elemental_earth_1", "bruiser", "nature", ["Puts a Stone on You", "Puts Another Stone on You", "Falls Over on Purpose"], HERD),
    "The Bull With No Brand": _m("beast_large", 31, 31, "hb_bone_kept_kodo", "rare", "shadow", ["Straight Through the Fence", "Never Was Branded", "Won't Be Turned", "Goes Home Without You"], HERD, 1.7),
    "Auntie Cutbank": _m("humanoid_caster", 31, 31, "harpy_matriarch", "rare", "nature", ["Get Off My Ledge", "Bigger Rock", "All Her Nieces at Once", "Clip Round the Ear"], HERD, 1.7),
    # ---------------------------------------------------------------- the Boot
    "Harness-Black Kobold": _m("humanoid_warrior", 29, 30, "kobold_1", "warrior", "physical", ["Hits You With the Brush", "Polish in Your Eye", "You No Take Rope"], BOOT),
    "Kobold With a Tack": _m("humanoid_rogue", 29, 31, "kobold_2", "warrior", "physical", ["Pokes You With It", "Tack on the Floor", "Pokes You Again"], BOOT),
    "Blanket Moth": _m("beast_fast", 29, 30, "cs_wither_moth", "beast", "nature", ["Dust", "Nibbles Your Sleeve", "Flaps in Your Face"], BOOT),
    "Rope Adder": _m("beast_fast", 29, 31, "serpent_2", "beast", "nature", ["Loops Round Your Ankle", "Pulls Tight", "Doesn't Let Go"], BOOT),
    "Bit of Grit": _m("elemental_bruiser", 29, 31, "golem_stone_2", "bruiser", "physical", ["Gets Underfoot", "Rolls", "Right on the Sore Place"], BOOT),
    "Scrap of Shadow": _m("elemental_caster", 30, 31, "voidwalker_1", "caster", "shadow", ["Tugs at Your Feet", "Goes Cold", "Wants to Go Home"], BOOT),
    "Cobb, Who's Mending the Harness": _m("humanoid_warrior", 30, 30, "goblin_overseer", "boss", "physical", ["Tap", "Tap Tap", "Holds the Nails in His Teeth"], BOOT, 2.4),
    "The Stone From His Boot": _m("elemental_bruiser", 30, 30, "golem_stone_1", "boss", "physical", ["Just There", "Every Other Step", "Works Its Way Round"], BOOT, 2.5),
    "The Echo, Which Won't Stop": _m("elemental_caster", 31, 31, "rd_hollow_echo", "boss", "physical", ["And I'll Tell You What", "Where Was I", "No, Listen"], BOOT, 2.5),
    "The Long Shadow, Getting Up": _m("undead_warrior", 31, 31, "ls_shadow_drover", "boss", "physical", ["Feels About for His Hat", "Leans on You", "Looks Down the Road"], BOOT, 2.7),
    "The Road, Which Goes On": _m("elemental_bruiser", 31, 31, "mountain_giant_sandstone", "boss", "physical", ["One More Mile", "Uphill", "And After That, Another One"], BOOT, 2.6),
    # ---------------------------------------------------------------- the caves
    "Runt of the Pack": _m("beast_fast", 25, 26, "fe_longtooth_wolf", "beast", "physical", ["Yaps", "Has Your Bootlace", "Runs In and Out"], CROOK),
    "Grey Follower": _m("beast_fast", 25, 27, "az_timber_wolf", "beast", "physical", ["Bites", "Waits for You to Look Away", "Bites Again"], CROOK),
    "The Wolf He Never Caught": _m("beast_large", 27, 27, "ps_dire_wolf", "boss", "physical", ["Quick One", "Was Never Where He Threw It", "Teeth, at Last"], CROOK, 2.3),
    "Bit of an Echo": _m("elemental_caster", 28, 29, "cs_cloudborn_shade", "caster", "nature", ["Dong", "Ong", "Ng"], BELL),
    "Straggler": _m("beast_large", 28, 30, "ram", "beast", "physical", ["Butts", "Stands There", "Butts Harder"], BELL),
    "The Bellwether": _m("beast_large", 30, 30, "tf_rime_ram", "boss", "physical", ["This Way", "Keep Up", "Head Down and Go"], BELL, 2.4),
}
HEAVY = {"Cobb, Who's Mending the Harness": "Down Comes the Big Hammer", "The Stone From His Boot": "Full Weight on It", "The Echo, Which Won't Stop": "And Another Thing", "The Long Shadow, Getting Up": "One Hand Comes Down", "The Road, Which Goes On": "Falls Away Under You",
         "The Wolf He Never Caught": "Goes for the Throat", "The Bellwether": "Over the Edge"}
HEROIC_ONLY = ("The Road, Which Goes On",)
TABLES = {
    SHADOW: {"open_zone": {"Glare Lizard": 4, "Noon Vulture": 3, "Sunstruck Hyena": 3}, "subzones": {
        "Brim": None, "The Hatband": {"Scorpion on the Line": 5, "Shade-Cutter": 3}, "The Buttons": {"One of His Dogs": 5, "Shade-Cutter": 3}, "The Long Arm": {"Shade-Cutter": 6, "Noon Vulture": 3, "Snip, Who Moves the Line": 0},
        "The Pockets": {"One of His Dogs": 4, "Scorpion on the Line": 4}, "The Glare": {"Glare Lizard": 6, "Noon Vulture": 4, "Big Noon": 0}, "The Knees": {"Sunstruck Hyena": 6, "Scorpion on the Line": 3}, "The Heel": {"One of His Dogs": 6, "Sunstruck Hyena": 2}}},
    HERD: {"open_zone": {"Cow That Isn't There": 5, "Horn-Ridge Harpy": 3, "Walking Cairn": 2}, "subzones": {
        "The East Canyon": {"Cow That Isn't There": 6, "Horn-Ridge Harpy": 3}, "The West Canyon": {"Horn-Ridge Harpy": 6, "Walking Cairn": 3, "Auntie Cutbank": 0}, "The Table": {"Walking Cairn": 5, "Bull That Isn't There": 4}, "The East Box": {"Herd-Thief Outrider": 8},
        "The West Box": {"Cow That Isn't There": 4, "Walking Cairn": 5}, "The Draw": {"Bull That Isn't There": 6, "Cow That Isn't There": 3, "The Bull With No Brand": 0}, "Spur": None}},
}
_N = {"ore_iron": 4, "ore_silver": 1, "ore_gold": 1, "herb_kingsblood": 3, "herb_wild_steelbloom": 3, "herb_liferoot": 2, "herb_bruiseweed": 2, "wood_ashwood": 1}
NODES = {"long_shadow": {"slots": 22, "active_percent": 0.45, "table": _N}, "old_herd": {"slots": 24, "active_percent": 0.45, "table": {**_N, "ore_iron": 5}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Big Noon": [("Sun-Bleached Mantle", "shoulder", "of the Tiger", _a("leather"), A), ("Noonhide Belt", "waist", "of the Hunt", _a("mail"), A), ("Claw With the Heat Still in It", "main_hand", "of the Champion", _w("fist_weapon"), A), ("Mane-Trimmed Cowl", "head", "of the Prophet", _a("cloth"), H)],
    "Snip, Who Moves the Line": [("Half of a Very Large Pair of Scissors", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Offcut Cloak", "back", "of the Monkey", _a("cloth"), A), ("Tailor's Chalk Ring", "ring", "of the Invoker", None, I), ("Measuring-Tape Sash", "waist", "of the Restorer", _a("cloth"), H)],
    "The Bull With No Brand": [("Unbranded Hide Chestguard", "chest", "of the Monkey", _a("leather"), A), ("Broken Gate Bar", "two_hand", "of the Champion", _w("mace_2h"), S), ("Rib-Bone Bracers", "wrist", "of the Eagle", _a("mail"), Y), ("Loose Nose-Ring", "ring", "of the Defender", None, S)],
    "Auntie Cutbank": [("Shawl of Many Nieces", "back", "of the Sorcerer", _a("cloth"), I), ("Auntie's Second-Best Rock", "off_hand", "of the Prophet", None, H), ("Ledge-Dweller's Talons", "hands", "of the Hunt", _a("mail"), A), ("Cutbank Feather", "neck", "of the Invoker", None, I)],
    "Cobb, Who's Mending the Harness": [("Cobb's Hobnail Hammer", "main_hand", "of the Champion", _w("mace_1h"), S), ("Apron With Eleven Pockets", "chest", "of the Hunt", _a("mail"), A), ("Shoes He Made Out of a Bridle", "feet", "of the Sorcerer", _a("cloth"), I), ("Thimble-Knuckled Gauntlets", "hands", "of the Defender", _a("plate"), S)],
    "The Stone From His Boot": [("Chip of the Stone He Found", "neck", "of the Defender", None, S), ("Limping Greaves", "legs", "of the Champion", _a("plate"), S), ("Rubbed-Smooth Buckler", "off_hand", "of the Eagle", _w("shield"), X), ("Blister-Guard Wraps", "wrist", "of the Tiger", _a("leather"), A)],
    "The Echo, Which Won't Stop": [("Staff of the Long Story", "two_hand", "of the Prophet", _w("staff"), H), ("Ear-Bent Hood", "head", "of the Monkey", _a("leather"), A), ("Last Word", "main_hand", "of the Invoker", _w("dagger"), I), ("Canyon-Red Spaulders", "shoulder", "of the Eagle", _a("mail"), Y)],
    "The Long Shadow, Getting Up": [("Drover's Long Crook", "two_hand", "of the Tiger", _w("polearm"), A), ("Hat Brim, Cut Down to Fit", "head", "of the Defender", _a("plate"), S), ("Robe of the Cool Side", "chest", "of the Restorer", _a("cloth"), H), ("Ring of 'I Won't Be a Minute'", "ring", "of the Sorcerer", None, I)],
    "The Road, Which Goes On": [("Milestone", "two_hand", "of the Champion", _w("mace_2h"), S), ("Mile-Eater Boots", "feet", "of the Hunt", _a("mail"), A), ("Dust-Colored Mantle", "shoulder", "of the Invoker", _a("cloth"), I), ("Signpost That Says 'Home'", "neck", "of the Prophet", None, H)],
    "The Wolf He Never Caught": [("Crook-Dented Shield", "off_hand", "of the Defender", _w("shield"), S), ("Grey Ruff", "back", "of the Tiger", _a("cloth"), A), ("Paws That Never Left a Print", "feet", "of the Monkey", _a("leather"), A), ("Tooth He'd Have Liked to See", "neck", "of the Eagle", None, Y)],
    "The Bellwether": [("Collar With a Bell On", "neck", "of the Champion", None, S), ("Fleece-Lined Leggings", "legs", "of the Prophet", _a("cloth"), H), ("Ram's Horn Bow", "ranged", "of the Hunt", _w("bow"), A), ("Follow-Me Bracers", "wrist", "of the Defender", _a("plate"), S)],
}
LORE = {
    BOOT: "A giant came through here with his cattle, a very long time ago, and this is where he camped. His rope's still on the wall, and his blankets are still on the ground. He took off his boot to get a stone out of it. He put it back on again in a great hurry, and he left everything else where it was.",
    CROOK: "He had two crooks, a good one and an old one. He threw the old one at a wolf, and he missed. She waited until he'd gone, and then she moved into his lambing cave. It's got straw in it, and it's out of the wind, and she thinks that it's very funny.",
    BELL: "You put a bell on the one that the rest of them follow, and then you don't have to go looking. It fell off. It rolled into a canyon, and it's still ringing, and there's something in there that's still waiting for the others to catch up.",
    "Cobb, Who's Mending the Harness": "He found the biggest harness in the world, and he thought that it was the biggest job in the world. He's been mending it for eleven years. He's nearly finished one strap. He won't have it that nobody's coming back for it, and he doesn't let his men say so either.",
    "The Stone From His Boot": "It isn't much of a stone, for a giant. It's about as big as a house. It was always there, on the same place, for nine hundred miles. He threw it at the wall when he'd got it out. It's the reason that he stopped here, and it's had a long time to think about that.",
    "The Echo, Which Won't Stop": "The gallery's got an echo in it, and it was listening on the night that he left. It's been saying it over to itself ever since, so as not to lose any. It's still got his voice. It'll tell you what happened, but it doesn't know which part of it matters, so it's kept the lot.",
    "The Long Shadow, Getting Up": "He said, 'Wait here, I won't be a minute.' It's a shadow, so it did what he did, and he'd sat down, so it sat down too. It's held on to this place for all this time, because it's the last ground that he ever stood on. It's been letting go of it, a finger at a time.",
    "The Road, Which Goes On": "It's what he'd been walking on when he picked up the stone. It goes past the edge of every map that he ever had, and he always said that he'd get to the end of it. It's come in through the side of the hill to see where he'd got to.",
    "The Wolf He Never Caught": "She's very old, and she never had a lamb off him in her life. She only liked being chased. He'd shout, and he'd throw something, and she'd be over the hill with her tongue out. It hasn't been the same.",
    "The Bellwether": "He goes at the front, and all of the others come after him, and that's how it works. He went in here, and he turned round, and there was nobody behind him. He's an honest sheep, and he can't think what he did wrong.",
}
TOWN = dict(
    map=TW, inn="lsh_innkeeper", trainers={"lsh_cook": ["cooking"], "lsh_tanner": ["skinning", "leatherworking"], "lsh_hatter": ["tailoring"]},
    box=("mailbox_lsh_innkeeper", (182, 65), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's nice and cool. Somebody's keeping butter in it."),
    vendors={
        "lsh_innkeeper": ("Innkeeper Mahala Coldwater", "tauren", "female", 3, "down", 27, False, ["meal_river_fish", "drink_spring_flask", "spiced_stew", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "You're in his hat. People like to be told. It's the coolest place between here and the sea, and I've got beds, and I can bind your hearth. I'd take one on the west side, if I were you. The east side's been getting a bit of sun."),
        "lsh_shop": ("Pax Dobbin, Parasols", "goblin", "male", 7, "down", 27, False, ["healing_potion_greater", "mana_potion_greater", "clasped_traveling_bag", "buckled_saddlebag", "beast_lure", "parchment", "vial_empty"],
                     "I'll be honest with you, I sold one parasol in six years. You're standing in the biggest bit of shade in the world, and I'd opened a parasol shop. My mother cried. Then last month he moved! He moved, and there was a queue."),
        "lsh_smith": ("Farrier Oska Redhoof", "tauren", "male", 11, "left", 27, True, ["whetstone", "flux_weak", "coal"],
                      "I shod kodos at Taurajo, and then I came out here, because it's forty degrees cooler and a forge is still a forge. I've got an offer. If you ever find out what shoe size he takes, I'll do him a pair at cost."),
    },
    people={
        "lsh_hatter": ("Ines Calloway, Milliner", "human", "female", 23, "right", "I made hats in Buenos Aires. People ask if that's why I live here. I'd been walking for nine days with a towel on my head, and I came over the hill, and there was the best brim that I'd ever seen in my life. I sat down in it and I laughed until I was sick."),
        "lsh_shadeseller": ("Zizzle Quickshade", "goblin", "female", 12, "down", "I've got shade by the yard, and I've got it by the roll. It'll do you for a tent, a blind, a lovely tablecloth. Where do I get it? I've got a supplier. No, I've never asked him, and I'm not about to, and it's none of my business what he's got the scissors for."),
        "lsh_keeper": ("Line-Keeper Tohanu", "tauren", "male", 14, "left", "I put a post in at the edge of him every morning. My father did it, and his mother did it, so there's a hundred and twelve years of posts. They were all in the same holes. I've had to dig new holes this month. My hands don't like it."),
        "lsh_cook": ("Cook Bertil Strand", "human", "male", 50, "up", "I don't have a stove. I go out past the line, and I put a pan down on the ground. It'll do you an egg in a minute and a half. I run back in with it. I've had people say that it's the freshest thing they ever ate, and I tell them it's the most frightened."),
        "lsh_tanner": ("Tanner Rukha", "orc", "female", 9, "down", "You want the sun for drying a hide, and you want the shade for cutting it. There's one place in the world where I can do the both of them without getting up. I've got my stool on the line. I've got one brown arm."),
        "lsh_painter": ("Odile Marchand", "human", "female", 35, "left", "They say that it's black. Everybody says so! It isn't black. You go and you sit with it. There's blue in it, and there's a green, and just at the edge there's a sort of violet that I've been trying to mix for a year. I think that it's what missing somebody looks like."),
        "lsh_doctor": ("Dr. Emeka Nwosu", "human", "male", 34, "right", "It's sunstroke, all of it. I had six patients a year. I put up a hammock, and I took up the flute. I've had forty this month, and they all say the same thing to me. They say, 'But I was sitting in the shade.'"),
        "lsh_noon": ("Grandmother Ayasha Longhorn", "tauren", "female", 17, "down", "Have a look at the ground. No, by my feet. You can see yours, and you can see the dog's. I haven't got one. It went off in the spring. I was asleep in my chair, and when I woke up it was already halfway over the hill, and it looked as if it knew where it was going."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"lsh_nodin", "lsh_chenoa"}
ELSEWHERE = {
    "lsh_gate": ("long_shadow", (204, 80), ("Gate-Scout Wenona Dusk", "tauren", "female", 8, "right", "Stop just there. Now take one step back, and one step forward. Do you feel that? That's the edge of him. Everybody does it. I do it myself, when there's nobody coming.")),
    "lsh_surveyor": ("long_shadow", (112, 124), ("Priya Nandakumar, Surveyor", "human", "female", 48, "up", "I've got the sun's angle, and I've got the length of the shadow. So I can tell you exactly how tall he is, and I can tell you exactly where he's standing. I've been to look. I've stood there with my arms out. There's nothing there, and it's very well built.")),
    "lsh_lookout": ("long_shadow", (96, 32), ("Lookout Sarn Highledge", "tauren", "male", 17, "down", "I'm in the palm of his hand. I like it here. It's a good place to look out from. Last week I was having my lunch, and the fingers closed a bit. It was very gentle. I think that he'd forgotten I was there.")),
    "lsh_pocket": ("long_shadow", (84, 112), ("Pocket Lew Tansy", "human", "male", 43, "left", "I'm a pickpocket by trade. I thought, 'Lew, there's one pocket that you've never done.' I've lived in it for four years now. You wouldn't believe what was in the bottom.")),
    "lsh_button": ("long_shadow", (106, 80), ("Lido Banks, Button-Diver", "goblin", "male", 14, "up", "Four ponds, all in a row, and they're all as round as a plate. They're his buttons! I've been to the bottom of every one of them. There's a thread. I gave it a pull, and I felt him breathe in.")),
    "lsh_heel": ("long_shadow", (24, 78), ("Guard Bokka Thickhide", "orc", "male", 12, "right", "I've got one order. If he gets up, then I'm to blow this horn. I asked them what I was to do after that. They said that they'd have to get back to me.")),
    "lsh_nodin": ("old_herd", (112, 122), ("Herder Nodin Greathoof", "tauren", "male", 19, "right", "There's two hundred and eleven of them. I count them at night. You've got to do it with a lamp, and you've got to hold it low down, and they don't half complain. My grandfather's got the same number written down on the wall.")),
    "lsh_chenoa": ("old_herd", (124, 124), ("Chenoa Whitebell", "tauren", "female", 15, "left", "Shh. There. No, it's gone. There's a bell. I've been able to hear it since I was a girl. It's always just over the next bit of hill, and when you get there, it's over the next one. My mother heard it as well. We never told anybody else.")),
    "lsh_vesh": ("old_herd", (180, 96), ("Vesh Two-Rope, Retired", "orc", "female", 13, "left", "I was a cattle thief for thirty years, and a good one. I came here to rob this place. I roped a big one on the first night. I pulled, and there was nothing on the end of the rope, and it pulled back. I've been thinking about it ever since. I've given it up.")),
    "lsh_kuruk": ("old_herd", (28, 34), ("Elder Kuruk Palebrow", "tauren", "male", 5, "right", "It's Desolace on that side, and the dead walk there as well. They've got somewhere to go. These ones haven't been told. I've sat here for a good long time, trying to think who ought to tell them.")),
    "lsh_night": ("crossroads", (36, 50), ("Night-Drover Sani Dusthorn", "tauren", "female", 10, "right", "I do the night road, from here down to Taurajo. I set off with nine kodos, and I count them by lamplight, and there's always more shadows than there are kodos. They keep up very well. I've stopped mentioning it.")),
    "lsh_fitch": ("old_herd", (106, 56), ("Fitch Merriwether", "human", "male", 36, "left", "I collect moths. I've got the biggest one in Kalimdor in a box here, and it's got a hole in it, where it's eaten its way out. There's a cave behind me with a giant's blankets in it. I'd heard that you get a good class of moth in a blanket.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {SHADOW: (4, 27), HERD: (4, 30)}
FOUND = {
    "glade": ["It's cool here, and there's nothing on the ground to say why.", "Somebody's put a chair out in the sun, and there's the shadow of somebody in it.", "There's a ring of little stones, and all of their shadows point inwards."],
    "behind": ["It's round the back of the rock, where the sun's never been.", "It's in a crack, and there's a post driven in next to it, with a date on it that's a hundred years old."],
    "island": ["You're a long way from anybody. There's a bell, and then there isn't.", "The grass is flat here, as if something very big had been asleep on it."],
}
from tools.long_shadow_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
