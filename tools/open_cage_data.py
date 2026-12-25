"""
The Open Cage (14-18), off Caelora between the Gilded Canopy and the Lenswold: everybody who lives in what a very big bird dropped. Read by tools/levelling_zone.py; the maps
are tools/handbuilt_home_open_cage.py and _deeps.py, the fights are combat/encounters/open_cage.py, and the plan is docs/open_cage_brief.md.

THE STORY. It's a birdcage, and it's half a mile high. Nobody knows who hung it. There was a bird in it, and everybody calls her Her, and one day the door was open and she'd
gone. The people of Husk came for the spilled seed and they stayed. Then a chick turned up in the nest, with its mouth open, and they were so glad that they fed it. They've
been feeding it for years, and they're starving, and it isn't hers. It's a cuckoo. It put all of her eggs over the side but one, because there was one that it couldn't lift.
Nobody finds out who hung the cage. The nearest anybody gets is a thumbprint.
"""
from tools import handbuilt_home_open_cage as OC
from tools.build_durotar_quests import fetch, kill
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import gather, boss, carry, deliver, explore as _explore

KEY, PREFIX = "open_cage", "oc"
LAND, CLUTCH, BELL = "The Open Cage", "The Clutch", "Inside the Bell"
U, C_, B_ = "open_cage", "clutch", "inside_the_bell"
PARENT, DEEPS = LAND, "handbuilt_home_open_cage_deeps"
OPEN = {LAND: "handbuilt_home_open_cage"}
ZONE_LEVELS = {LAND: [14, 18], CLUTCH: [15, 19], BELL: [14, 17]}
QUEST_MAPS = {}
REWARD_START = 29


def _m(template, lo, hi, sprite, shape, school, names, where=LAND, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    "Husk Weevil": _m("beast_fast", 14, 16, "tf_grain_weevil", "beast", "physical", ["Bores In", "Rolls Over You", "Holed"]),
    "Sparrow the Size of a Pony": _m("beast_fast", 14, 16, "vulture_2", "beast", "physical", ["Hops", "Pecks at Your Buttons", "Dust Bath"]),
    "Moult-Wisp": _m("elemental_caster", 14, 16, "elemental_air_3", "caster", "arcane", ["Up Your Nose", "Tickles", "Sneezed On"]),
    "Red Mite, Full": _m("beast_fast", 14, 16, "mar_rot_beetle", "beast", "nature", ["Little Bite", "Goes Down Your Collar", "Itch"]),
    "Water-Dish Newt": _m("beast_large", 14, 16, "crocolisk_2", "bruiser", "physical", ["Snap", "Rolls You in the Shallow End", "Waterlogged"]),
    "Cat That Got In": _m("beast_large", 16, 18, "panther_4", "bruiser", "physical", ["Pat", "Plays With You", "Clawed"]),
    "Nest-Robber": _m("humanoid_rogue", 15, 17, "harpy_2", "warrior", "physical", ["Grab", "Finders", "Raked"]),
    "Bird in the Mirror": _m("elemental_caster", 15, 17, "st_windshear_witch", "caster", "shadow", ["Does What You Do", "Does It Harder", "Bad Luck"]),
    "Bell-Gull": _m("beast_fast", 15, 17, "sdb_wind_shrike", "beast", "nature", ["Shrieks", "Straight for Your Sandwich", "Ears Ringing"]),
    "Draught Under the Door": _m("elemental_bruiser", 14, 16, "wt_gust_elemental", "bruiser", "frost", ["Cold Ankles", "Slams Something", "Chilled"]),
    # ---------------------------------------------------------------- rares
    "Marmalade, Who's Been Watching": _m("beast_large", 18, 18, "ps_boss_cave_lion", "rare", "physical", ["Bats You About", "Lets You Go for a Bit", "Sat On", "She's Not Even Hungry"], mult=1.7),
    "Grandmother Mite": _m("beast_fast", 16, 16, "st_beetle_mother", "rare", "nature", ["Big Bite", "All of Her Children", "Bitten Everywhere", "She's Gone Purple"], mult=1.7),
    "The Budgie Who Stayed": _m("beast_fast", 17, 17, "wt_thunderhawk", "rare", "nature", ["Who's a Pretty Boy", "Rings His Own Bell", "Pecked", "He Was Here First"], mult=1.7),
    "The Other You": _m("undead_caster", 17, 17, "rd_hollow_echo", "rare", "shadow", ["Looks Better in That Than You", "Stands Where You're Standing", "Seven Years of It", "Won't Look Away"], mult=1.7),
    # ---------------------------------------------------------------- the Clutch
    "Fledgling With a Big Mouth": _m("beast_fast", 15, 18, "pl_carrion_vulture", "beast", "physical", ["Gape", "MORE", "Swallowed Your Hand"], CLUTCH),
    "Nest-Weaver": _m("beast_fast", 15, 18, "st_canopy_owl", "warrior", "physical", ["Twig", "Threads You In", "Splinters"], CLUTCH),
    "Egg-Tipper": _m("beast_fast", 15, 18, "vulture_3", "warrior", "physical", ["Shoulder", "Over You Go", "Tipped"], CLUTCH),
    "Dribble of Yolk": _m("elemental_caster", 16, 18, "ooze_acid_1", "caster", "nature", ["Sticky", "Warm and Horrible", "Set Hard"], CLUTCH),
    "Magpie on Commission": _m("beast_fast", 15, 18, "cs_wrack_roc", "warrior", "physical", ["Takes Your Buckle", "Takes the Other One", "Ten Per Cent"], CLUTCH),
    "The Weaver, Who Never Finishes": _m("beast_fast", 15, 15, "cv_owl_doctor", "boss", "physical", ["Pulls It Tight", "Unpicks That Bit", "Starts Again"], CLUTCH, 2.4),
    "Auntie Magpie": _m("beast_fast", 16, 16, "dw_many_eyed_crow", "boss", "physical", ["Pecks You Over", "What's That You've Got", "Knows What It's Worth"], CLUTCH, 2.4),
    "Somebody Else's Egg": _m("elemental_bruiser", 16, 16, "golem_stone_2", "boss", "physical", ["Rocks at You", "Comes Back Round", "Gathers Speed"], CLUTCH, 2.4),
    "What Was Going to Be a Bird": _m("elemental_caster", 17, 17, "st_sap_ooze", "boss", "nature", ["Yellow Hand", "Hasn't Set", "Remembers a Wing"], CLUTCH, 2.4),
    "The Cuckoo, Who's Been Fed": _m("beast_large", 18, 18, "az_cliff_hippogryph", "boss", "physical", ["Great Big Beak", "Shoves You to the Edge", "Wants Its Dinner"], CLUTCH, 2.7),
    "The One That Jumped": _m("beast_fast", 18, 18, "sk_thunderbird", "boss", "nature", ["Down It Comes", "Wind Under Both Wings", "Gone Again"], CLUTCH, 2.5),
    # ---------------------------------------------------------------- inside the Bell
    "Leftover Note": _m("elemental_caster", 14, 16, "wisp_1", "caster", "arcane", ["Hums at You", "A Bit Flat", "Stuck in Your Head"], BELL),
    "Bell-Moth": _m("beast_fast", 14, 16, "wt_leafwing_moth", "beast", "nature", ["Dusty Wings", "Ate the Rope", "Green Dust"], BELL),
    "The Clapper": _m("elemental_bruiser", 17, 17, "um_tolling_bell", "boss", "physical", ["Swings", "Swings Back", "Won't Let It Ring"], BELL, 2.4),
}
HEAVY = {"The Weaver, Who Never Finishes": "Needle the Size of You", "Auntie Magpie": "Sharp Word", "Somebody Else's Egg": "Right Over You", "What Was Going to Be a Bird": "Slaps Down", "The Cuckoo, Who's Been Fed": "Open Wide",
         "The One That Jumped": "Both Feet", "The Clapper": "Quarter To"}
HEROIC_ONLY = ("The One That Jumped",)
TABLES = {LAND: {"open_zone": {"Sparrow the Size of a Pony": 4, "Red Mite, Full": 3, "Moult-Wisp": 2}, "subzones": {
    "The Hook": {"Cat That Got In": 3, "Draught Under the Door": 3}, "The Swing": {"Nest-Robber": 5, "Moult-Wisp": 3}, "The Mirror": {"Bird in the Mirror": 5, "Moult-Wisp": 2, "The Other You": 0},
    "The Bell": {"Bell-Gull": 5, "Moult-Wisp": 2, "The Budgie Who Stayed": 0}, "The Seed Dish": {"Husk Weevil": 5, "Sparrow the Size of a Pony": 4}, "The Water Dish": {"Water-Dish Newt": 5, "Bell-Gull": 2},
    "The Perch": {"Cat That Got In": 4, "Sparrow the Size of a Pony": 3, "Marmalade, Who's Been Watching": 0}, "The Open Door": {"Draught Under the Door": 5}, "Husk": None,
    "The Feather": {"Red Mite, Full": 5, "Moult-Wisp": 4, "Grandmother Mite": 0}, "The Cuttlebone": {"Husk Weevil": 4, "Red Mite, Full": 4}}},
    BELL: {"open_zone": {"Leftover Note": 5, "Bell-Moth": 4}, "subzones": {}}}
NODES = {"open_cage": {"slots": 18, "active_percent": 0.45, "table": {"ore_tin": 4, "ore_rough_iron": 2, "ore_silver": 1, "herb_mageroyal": 3, "herb_briarthorn": 3, "herb_bruiseweed": 2, "wood_ashwood": 2},
                       "fishing": {"slots": 2, "active_percent": 0.7, "table": {"fish_loch_frenzy": 3, "fish_sagefish": 3}}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Marmalade, Who's Been Watching": [("Collar With No Name on It", "neck", "of the Tiger", None, A), ("Whisker, Sharpened", "main_hand", "of the Monkey", _w("dagger"), A), ("Marmalade's Second-Best Fur", "back", "of the Champion", _a("cloth"), S),
                                       ("Greaves She Sharpened Her Claws On", "legs", "of the Defender", _a("plate"), S)],
    "Grandmother Mite": [("Shell of a Purple Mite", "off_hand", "of the Defender", _w("shield"), S), ("Itching Mitts", "hands", "of the Hunt", _a("mail"), A), ("Mite-Silk Slippers", "feet", "of the Invoker", _a("cloth"), I), ("Swollen Garnet", "ring", "of the Restorer", None, H)],
    "The Budgie Who Stayed": [("Budgie's Own Bell", "off_hand", "of the Prophet", None, H), ("Little Mirror on a Chain", "neck", "of the Sorcerer", None, I), ("Bright Blue Hood", "head", "of the Owl", _a("leather"), Y), ("Bow of the Pretty Boy", "ranged", "of the Hunt", _w("bow"), A)],
    "The Other You": [("Your Other Gloves", "hands", "of the Sorcerer", _a("cloth"), I), ("Back-to-Front Breastplate", "chest", "of the Eagle", _a("plate"), X), ("Wand of the Wrong Hand", "ranged", "of the Invoker", _w("wand"), I), ("Ring You Thought You'd Lost", "ring", "of the Champion", None, S)],
    "The Weaver, Who Never Finishes": [("Unfinished Waistcoat", "chest", "of the Monkey", _a("leather"), A), ("Weaver's Long Needle", "main_hand", "of the Owl", _w("dagger"), I), ("Sash With One End", "waist", "of the Prophet", _a("cloth"), H), ("Twig-Bound Spaulders", "shoulder", "of the Hunt", _a("mail"), A)],
    "Auntie Magpie": [("Auntie's Everyday Pearls", "neck", "of the Restorer", None, H), ("Somebody's Signet", "ring", "of the Tiger", None, A), ("Silver Fish-Slice", "main_hand", "of the Champion", _w("sword_1h"), S), ("Buckle Collection", "waist", "of the Defender", _a("plate"), S)],
    "Somebody Else's Egg": [("Half a Shell", "off_hand", "of the Defender", _w("shield"), S), ("Rolling-Pin of Unusual Weight", "two_hand", "of the Champion", _w("mace_2h"), S), ("Eggshell Epaulets", "shoulder", "of the Invoker", _a("cloth"), I), ("Tumbled Boots", "feet", "of the Monkey", _a("leather"), A)],
    "What Was Going to Be a Bird": [("Wrap That Hasn't Set", "wrist", "of the Restorer", _a("cloth"), H), ("Golden Ladle", "main_hand", "of the Physician", _w("mace_1h"), H), ("Yolk-Stained Leggings", "legs", "of the Eagle", _a("mail"), X), ("Robe That Was Nearly Wings", "chest", "of the Sorcerer", _a("cloth"), I)],
    "The Cuckoo, Who's Been Fed": [("Beak-Hafted Greataxe", "two_hand", "of the Champion", _w("axe_2h"), S), ("Staff for Knocking on Eggs", "two_hand", "of the Owl", _w("staff"), I), ("Cuckoo-Down Mantle", "shoulder", "of the Restorer", _a("leather"), H), ("Hauberk Fed on Everybody's Dinner", "chest", "of the Hunt", _a("mail"), A)],
    "The One That Jumped": [("First Feather It Ever Grew", "off_hand", "of the Invoker", None, I), ("Talons for Landing On", "feet", "of the Tiger", _a("leather"), A), ("Glaive of the Long Way Down", "two_hand", "of the Hunt", _w("polearm"), A), ("Helm for Going Headfirst", "head", "of the Defender", _a("plate"), S)],
    "The Clapper": [("Jonas's Other Hammer", "two_hand", "of the Champion", _w("mace_2h"), S), ("Mitts That Slid All the Way Down", "hands", "of the Monkey", _a("leather"), A), ("Little Handbell", "off_hand", "of the Restorer", None, H), ("Bronze-Green Bracers", "wrist", "of the Eagle", _a("mail"), X)],
}
LORE = {
    CLUTCH: "She laid six, and there's one left that's warm. The nest was only as big as a cart when she went. They've kept on building it, because the thing in the middle of it keeps on growing, and it never stops being hungry, and everybody in Husk thinks that it's hers.",
    BELL: "It's only a little bell, for a bird to play with. It'd hold a church. It's meant to ring when she comes home, and somebody ought to go up and find out why it hasn't.",
    "The Weaver, Who Never Finishes": "He's been building that nest since the day that she left, and he's got it nearly right a hundred times. If you're standing in a line then he'll take it for a loose thread.",
    "Auntie Magpie": "She minds the eggs, and she minds your watch as well, and your spoons. She'll have the next thing that you were going to do, too, if you leave it lying about.",
    "Somebody Else's Egg": "It isn't hers, and it isn't the cuckoo's. Nobody's come for it, and it's very round, and the floor slopes.",
    "What Was Going to Be a Bird": "It got as far as a wing, and then the shell cracked and let the cold in. It doesn't mean you any harm. It only wants to hold on to something.",
    "The Cuckoo, Who's Been Fed": "It opens its mouth, and you want to put something in it. You can't help it. That's all that a cuckoo is, when you get down to it. It's had a town's dinner every day for eleven years, and it's got its eye on the town.",
    "The One That Jumped": "It pushed five eggs over the side, and one of them hatched on the way down. It's been back every winter since to have a look at the nest, and this time there's somebody in the way.",
    "The Clapper": "It's hung there for so long that it's forgotten what it's for. It's got hold of the bell from the inside, and it's sworn that nobody's ever going to make it do that again.",
}
TOWN = dict(
    map=OC, inn="oc_innkeeper", trainers={"oc_tailor": ["tailoring", "leatherworking"], "oc_kid": ["cooking"]},
    box=("mailbox_oc_innkeeper", (109, 171), "assets/tiles/market/props/mailbox_orc.png", "This is Husk's mailbox. It's half a sunflower seed on a post, and there's a nest in the back of it."),
    vendors={
        "oc_innkeeper": ("Innkeeper Bettony Chaff", "human", "female", 41, "down", 16, False, ["meal_trailbread", "drink_barley_beer", "spiced_wine", "mushroom_broth", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                         "There's seed porridge, or there's seed loaf, or there's soup, and I won't lie to you about the soup. I can bind your hearth here. The beds are down, and it's all off the one feather."),
        "oc_shop": ("Tolliver Groat", "goblin", "male", 17, "down", 16, False, ["healing_potion_standard", "mana_potion_standard", "clasped_traveling_bag", "buckled_saddlebag", "beast_lure", "parchment", "vial_empty"],
                    "I came for a day to sell them a net. I looked up, and I saw what I was in, and I thought, 'Tolliver, whoever comes back for it will need a bigger net.' So I'm waiting to see."),
        "oc_smith": ("Hinge-Smith Orla Fenn", "dwarf", "female", 11, "left", 17, True, ["whetstone", "flux_weak", "coal"],
                     "It's not gold, the bars. I've had a wee chisel to it. It's something that wants to be gold, and it's trying awfully hard."),
    },
    people={
        "oc_mayor": ("Mayor Ondry Petch", "aetherian", "male", 23, "up", "You'll find us a bit thin, I'm afraid. It's all for the chick! She left us her chick, and it's the greatest honour that a village ever had, and it eats four hundred loaves a day."),
        "oc_feeder": ("Feeder Lettice Marl", "aetherian", "female", 21, "up", "Mind its beak. It doesn't mean to, it's only a baby. It's been a baby for eleven years. I had two good coats when I started this job."),
        "oc_door": ("Doorkeeper Hob Tansy", "human", "male", 40, "right", "It was open when I got here. I didn't open it, and I'd like that written down. I've never liked to shut it, either. She might be stood outside."),
        "oc_bather": ("Dame Philomel Ruck", "aetherian", "female", 24, "up", "I come up here every morning for a dip. It's very good for the knees. I do wish that whatever's in the deep end would take its turn like everybody else."),
        "oc_seed": ("Seed-Warden Garrick Loam", "human", "male", 38, "left", "There was a hill of it here when I was young. You could ski on it! Now I'm sweeping up the bits with a brush, and there's four hundred loaves to find by dinnertime."),
        "oc_mirror": ("Glazier Isolde Wren", "aetherian", "female", 25, "up", "She used to sit and look at herself, they say. She'd think that it was another bird, and she'd sing to it. Don't you think that's the saddest thing? I clean it twice a week."),
        "oc_ringer": ("Bellman Jonas Clew", "human", "male", 35, "right", "It's supposed to ring when she comes home. That's what it says in the job. So I've been here for nineteen years, and I've been ready the whole time, and I've had two hot dinners."),
        "oc_quill": ("Scrivener Matthias Oad", "aetherian", "male", 26, "left", "That's one of hers. It's a small one, off the underneath. I've been sharpening the end of it since the spring, and I've very nearly got a nib."),
        "oc_hill": ("Surveyor Prudence Tidewell", "human", "female", 54, "left", "I'm mapping the tray for the council. I've done the seed, and I've done the feather, and I've been stuck on this bit for a fortnight. It's a long white hill, it's soft as chalk, and there isn't another one like it in the sky."),
        "oc_hook": ("Steeplejack Corin Vey", "aetherian", "male", 27, "down", "I've been up as far as the hook, and I've had a look at what it's hung on. I'd rather not say. I'm only saying that you shouldn't jump about."),
        "oc_nurse": ("Mother Hesper Down", "aetherian", "female", 17, "up", "I've hatched ducks, and I've hatched geese, and I once hatched something that we had to give to the army. You keep them warm and you talk to them. It doesn't matter what about."),
        "oc_tailor": ("Quilter Bram Eiderley", "human", "male", 36, "right", "Everything in this village is stuffed with her. I've made four hundred quilts out of what came off in one moult, and I've got a bit over for a hat."),
        "oc_perch": ("Watchman Rufus Pell", "human", "male", 34, "up", "It's a hundred and seventy paces, end to end. I walk it every night with a lamp. She'd have gone along it in two hops. You can still see where she held on."),
        "oc_kid": ("Old Nan Thimble", "human", "female", 55, "left", "I'm the only one left who saw her. I was small, and I was hiding in a seed. She'd got one eye as big as a pond, and she looked at me, and then she very carefully ate the one next to it."),
    })

INN, SHOP, SMITH, MAYOR, LETTICE, HOB, RUCK, LOAM, WREN, JONAS, OAD, PRU, CORIN, HESPER, BRAM, RUFUS, NAN = (
    "oc_innkeeper", "oc_shop", "oc_smith", "oc_mayor", "oc_feeder", "oc_door", "oc_bather", "oc_seed", "oc_mirror", "oc_ringer", "oc_quill", "oc_hill", "oc_hook", "oc_nurse", "oc_tailor", "oc_perch", "oc_kid")
ZIZZI = "oc_far_plume_dealer"
#: on other people's maps
ELSEWHERE = {ZIZZI: ("orgrimmar", (102, 98), ("Zizzi Quill, Hats and Feathers", "goblin", "female", 19, "left", "If it's got a feather in it, then I sold it. That big orc with the crest? That's one of mine. He thinks that it's off an eagle."))}
HUB_GIVERS = {MAYOR, INN, SHOP, SMITH, HESPER, BRAM, NAN, "lw_tf_skiff_watcher", "lz_platform_reader", ZIZZI, "tj_tf_grandmother"}
FACTIONS = {}
DEFAULT_FACTION = "aetherians"
STARTER_DROPS = {"Nest-Robber": [("ocq_ring_tag", "Tag Off Somebody's Leg", "It's a brass ring, and it's big enough to wear as a belt. There's writing round the inside of it.", 0.25)]}
STARTER_IDS = {"ocq_ring_tag": "oc_if_found"}
FETCH_DROPS = {
    "Husk Weevil": [("ocq_whole_kernel", "Kernel With No Hole in It", "The weevil hadn't got round to it yet.")],
    "Moult-Wisp": [("ocq_down", "Handful of Her Down", "You can't feel it. You have to look to see if you're still holding it.")],
    "Magpie on Commission": [("ocq_spoon", "Husk Christening Spoon", "It's got a little sunflower on the end, and somebody's initials.")],
}
CALLED = {}


def ex(x, y, label, radius=5, zone=U):
    return _explore(x, y, label, zone=zone, radius=radius)


FIGHTS = {
    "oc_the_deep_end": dict(zone=LAND, at=[172, 124], radius=5, level=15, waves=[["Water-Dish Newt", "Water-Dish Newt"], ["Water-Dish Newt", "Bell-Gull", "Water-Dish Newt"]], where="the edge of the Water Dish",
                            intro="You ring the little handbell and you shout, \"That's your time up, so everybody out!\" Two long green heads come up, and they look very put out.", between=["The rest of the swimming club would like a word about the timetable."],
                            won="It goes quiet. There's a duck on the far side, and it looks at you, and it gets out as well."),
    "oc_dinner_guard": dict(zone=LAND, at=[60, 118], radius=5, level=15, waves=[["Sparrow the Size of a Pony", "Sparrow the Size of a Pony"], ["Sparrow the Size of a Pony", "Husk Weevil", "Sparrow the Size of a Pony"]], where="the west half of the Perch",
                            intro="You put the basket down for a moment. That's all it takes. There's a thump behind you, and another thump, and something says 'Cheep' in a very deep voice.", between=["You've got a loaf in each hand. Here come the ones who heard about it from the others."],
                            won="There's a lot of fluff about. You've still got three hundred and ninety-one loaves, and that'll have to do."),
    "oc_something_on_the_perch": dict(zone=LAND, at=[134, 118], radius=5, level=17, waves=[["Cat That Got In"], ["Cat That Got In", "Cat That Got In"]], where="the east half of the Perch",
                                      intro="Rufus holds up the lamp. There are two green lights at the end of the perch, and they're a yard apart, and then they blink.", between=["That was the quiet one."],
                                      won="The last one washes a paw, as if it was going anyway. Rufus hasn't breathed for some time."),
    "oc_warm_side": dict(zone=LAND, at=[118, 186], radius=5, level=17, waves=[["Draught Under the Door", "Draught Under the Door"], ["Nest-Robber", "Nest-Robber"], ["Draught Under the Door", "Nest-Robber", "Draught Under the Door"]], where="Mother Hesper's yard, in the south of Husk",
                         intro="The lamps all lean over at once. Something cold has got in under the door, and it goes straight for the egg.", between=["You can hear wings. Word's got round that there's an egg out, and nobody sitting on it.", "They've stopped taking turns."],
                         won="The lamps stand up straight again. You put both hands on the shell. It's warm, and there's a knock from the inside, and then a long think, and then another one."),
}
#: (label, answer). The ids an objective names are the right ones; the rest are there to be wrong
TOPICS = {
    "oc_from_the_inside": {
        "all_hatched": ("\"They've all hatched. That's five chicks.\"", "Then where did the other four go? I've only ever fed the one. And I'd have known, wouldn't I? I've got one good ear left, and I'd have known."),
        "fell_out": ("\"They rolled out in the wind.\"", "They're as big as houses! It'd have to be some wind. And she built up the edge on that side, on purpose, you can see where."),
        "from_outside": ("\"When a chick hatches, it breaks the shell from the inside. The bits fall out, and the shell stays put. These are all smashed on the ground below, and the nest's clean.\"",
                         "Clean. It is. It's lovely and clean. I thought that was me, I thought that I was a good sweeper.\n\nSomebody's put them over the side. There were five of them, and they went over, one at a time, and it's had its mouth open ever since so that nobody'd look down."),
    },
    "oc_the_other_bird": {
        "sing": ("Sing to it.", "You sing. It opens its mouth at the same time as you do, and what comes out of it is a good deal better. You feel rather small."),
        "shout": ("Shout at it to go away.", "It shouts at you to go away. You've both got a point."),
        "smash": ("Pick up a rock.", "It picks up a rock. \"Please don't,\" says Isolde, very quietly. \"It's four hundred years old. And I'm fairly sure that it'd get its throw in first.\""),
        "turn_round": ("Turn your back on it.", "You turn round, and you stand there, and nothing happens. You can feel it looking at the back of your neck.\n\nThen you hear it turn round as well. It's got to, you see. It hasn't got any choice. There are feet going away, very slowly, on glass."),
    },
    "oc_what_do_you_call_it": {
        "snow": ("\"It's snow. It's fallen in and it's packed down.\"", "I thought so too, so I put a bit in my mouth. It doesn't melt. It's a little bit salty, and I couldn't talk for an hour."),
        "chalk": ("\"It's chalk. It's come up through the floor.\"", "There's nothing under us for it to come up out of! I leaned over and had a look. I shan't be doing that again."),
        "bone": ("\"It's what's left of something that she ate.\"", "It's awfully clean, if it is. And look at it, there's only the one of it, and it's flat underneath. I don't think it was ever inside anybody that she met."),
        "cuttlebone": ("\"Look at the scratches. They all go the same way, and they're as wide as a road. She sharpened her beak on it.\"", "So she did! They go from here, right along to here, and then she's turned round and done the other side.\n\nMy aunt had a canary. There was a little white thing stuck in the bars, and I never knew what it was for. It's a cuttlebone! It's a cuttlebone the size of a church."),
    },
    "oc_the_last_word": {
        "sorry": ("\"I'm sorry that we ate your seed.\"", "It's honest. But she'd left it. You don't say sorry for eating what's been left, you say thank you. It wants something else."),
        "come_back": ("\"Please come back.\"", "I wrote that one out last year, on paper. I couldn't send it. We'd only be asking her to get back in a cage, wouldn't we?"),
        "whose": ("\"To whoever owns this cage.\"", "I don't want to write to him. I've seen the size of the hook."),
        "door_open": ("\"The door's still open.\"", "'The door's still open.' That's all of it. It doesn't ask her for anything. It'd be true if she was coming in, and it'd be true if she was only wondering.\n\nThat's five words, and it's going to take me until Christmas. Stand back, and mind the ink."),
    },
}


def stand(fight_id, label):
    return {"type": "fight", "target": fight_id, "count": 1, "label": label}


def ask(*topics):
    return {"type": "dialogue", "topics": list(topics)}


def steps(rows, label, zone=U, wrong=None, r=3):
    return {"type": "steps", "zone": zone, "label": label, "spots": [dict(x=x, y=y, text=t, r=r) for x, y, t in rows], **({"wrong": wrong} if wrong else {})}


QUESTS = [
    # ================================================================ the ways in
    Q("oc_a_gold_line", "A Gold Line in the Sky", "lw_tf_skiff_watcher", "Sky-Watcher's", 14, 16,
      "Look along my arm. There, under that cloud, do you see it? It's a gold line. I've been watching the sky from this landing for thirty years, and I had it down as a trick of the light. Then last week the cloud went behind it. There's another line next to it, and they bend, and they meet at the top. I've drawn it, and I've turned the drawing round, and I still think that it's what I think it is. "
      "Somebody's thrown a rope bridge across to it, from the old sanctuary in the west of the Canopy. Take my drawing over, would you? Ask whoever's there if I ought to stop drinking the mead.",
      [deliver("ocq_drawing", "Take Elowen's drawing over the rope bridge in the west of the Gilded Canopy, to Mayor Ondry Petch in Husk")],
      "Don't lean on anything until you know what it is.",
      "Oh, that's very good! She's got the swing in, and everything. Yes, it's a birdcage. We don't mention it much, it upsets the visitors.\n\nWelcome to Husk! You've come at a wonderful time. It's nearly dinner. It isn't ours, I'm afraid.",
      U, turn_in_npc_id=MAYOR, nxt="oc_dinner_time", grant_items=carry("ocq_drawing", "Elowen's Drawing", "It's four gold lines that meet at a hook. She's written 'NO' in the corner, and underlined it.")),
    Q("oc_overdue_window", "What's Outside Window Nine", "lz_platform_reader", "Reader's", 14, 16,
      "They've moved my desk away from window nine. I didn't ask them to. I'd only said that I could see an eye in it. Not now, it was years ago, when I was a junior. I looked up from my book and there was an eye, and it filled the whole window, and it looked at my sandwich. I've never got over it. There's a marble gate on the landing terrace that goes across to something, and they keep the key in the lost property. "
      "Would you go and ask if anybody's missing a bird?",
      [deliver("ocq_window_report", "Take Selka's report through the gate on the Lenswold's landing terrace, down to Mayor Ondry Petch in Husk")],
      "I gave it the sandwich, by the way. I didn't see what else I could do.",
      "'An eye the size of a window, brown, and very kind.' But that's Her, that's her to the life! Somebody's seen her since she left!\n\nI'm going to have this framed. Sit down, sit down. I'd offer you something to eat, but you've come at dinnertime.",
      U, turn_in_npc_id=MAYOR, grant_items=carry("ocq_window_report", "Report on Window Nine", "It's stamped 'NOT A LIBRARY MATTER' in red, twice.")),
    # ================================================================ whose chick is it
    Q("oc_dinner_time", "Dinner Time", MAYOR, "Loaf-Bearer's", 14, 16,
      "She had a nest up on the swing. Eleven years ago we heard something crying, and we climbed up, and there was a chick in it, all on its own, with its mouth open! She'd left us her baby to look after. I've never been so proud. It has four hundred loaves a day, and it's a bit more every week, and we all go without here and there. Would you take today's up to Lettice? "
      "It's along the Perch, and up the chain in the middle. The sparrows always have a go, so you'd better keep an eye on the basket.",
      [stand("oc_dinner_guard", "Carry the loaves along the Perch, and don't let the sparrows have them"), deliver("ocq_loaves", "Take the chick's dinner up to Feeder Lettice Marl, on the Swing")],
      "If it looks at you, look down. It can tell if you're hungry.",
      "Three hundred and ninety-one? Oh dear, it's going to know. It always does.\n\nStand behind me, then. Here it comes. Oh, look at that, all gone. It didn't even shut its beak. It's grown again, hasn't it? I'm sure that it couldn't reach that rope last week.",
      U, turn_in_npc_id=LETTICE, nxt="oc_from_the_inside", grant_items=carry("ocq_loaves", "The Chick's Dinner", "It's four hundred loaves of seed bread. Your back hurts.")),
    Q("oc_from_the_inside", "From the Inside", LETTICE, "Feeder's", 14, 16,
      "Can I ask you something? I've got nobody to ask. She laid six eggs. Old Nan saw them. There's the big one behind me that the chick's made its house in, and that never hatched, so that's one. The other five are all in bits. I've swept up here every day for eleven years, and it's always bothered me, and I never could say why. You've been about. You've seen a hen's nest, I expect. "
      "Go and look at the shells for me, down on the west side of the tray, and up here, and then tell me what's wrong with it.",
      [ex(70, 188, "Look at the broken shells down on the tray, south of the Feather", 5), ask("from_outside")],
      "I'm not clever. I only sweep.",
      "I've carried that thing its dinner every day for eleven years. I gave it my coats. I sang to it.\n\nDon't tell Ondry, not yet. It'd break his heart, and he'd want proof. We'd have to know what it is. It drops feathers. I've got one here that I was keeping, because I thought that it was sweet.",
      U, nxt="oc_not_the_same_bird"),
    Q("oc_not_the_same_bird", "Not the Same Bird", LETTICE, "Feather-Matcher's", 14, 17,
      "Matthias has got one of hers, down on the tray. It's forty paces long. You could take him this one and lay it next to it. A chick's feathers aren't the same as its mother's, I know that much, so he might not be able to say for certain. But he's a scholar, and he's looked at nothing else for six months. If there's anything of her in it then he'll see it.",
      [deliver("ocq_brown_feather", "Take the chick's feather to Scrivener Matthias Oad, by the Feather on the tray")],
      "I'll go on feeding it. It'd only get suspicious.",
      "Hold it up to the light. No, the other way. Hers go gold, do you see? It goes right down into the quill. This one only goes brown.\n\nI don't know what it's off. It isn't in any of my books. But I'm a scrivener, I only know what they write like. You want somebody who knows feathers for money.",
      U, turn_in_npc_id=OAD, nxt="oc_feathers_for_money", grant_items=carry("ocq_brown_feather", "Speckled Brown Feather", "It's as long as you are, and it smells of bread.")),
    Q("oc_feathers_for_money", "Feathers for Money", OAD, "Milliner's", 15, 17,
      "There's a hat shop. I've had a letter from her, trying to buy this one by the yard. She's a goblin, she's called Zizzi Quill, and she's in Orgrimmar, down on the ground, by the Valley of Strength. She says that she's never been wrong about a feather, and that she's been wrong about four husbands. Take her the brown one. Take her a bit of gold down as well, off the edge, so that she's got the two of them side by side.",
      [deliver("ocq_two_feathers", "Take both of the feathers to Zizzi Quill, who sells hats in Orgrimmar")],
      "Don't let her have the gold one for nothing. She'll cry, but don't you mind it, it isn't real.",
      "Oh, that's nice. That's very nice. That's gold all the way through, and it's only a bit of fluff off her tummy? How big is this lady? No, don't tell me, I'll want to put a price on it.\n\nAnd that's a cuckoo. The brown one? It's a cuckoo, honey. I've never seen it that size, but I'd know it anywhere. Somebody's been had.",
      "orgrimmar", turn_in_npc_id=ZIZZI, nxt="oc_somebody_elses_nest", grant_items=carry("ocq_two_feathers", "Two Feathers in Brown Paper", "One's gold, and the other one's brown. The paper keeps on trying to float away.")),
    Q("oc_somebody_elses_nest", "Somebody Else's Nest", ZIZZI, "Hat-Seller's", 15, 17,
      "You don't know about cuckoos? It's the best racket in the world. They lay one egg in somebody else's nest, and it hatches first, and it shoves all of the others over the side. Then it opens its mouth. That's all it does! And you'd feed it, too, because you can't look at a mouth like that and not put something in it. I was married to one. If you want it out, then you want the real mother. "
      "There's an old tauren lady in Camp Taurajo who bought a hat off me, and she told me about a bird so big that it rained when she went over. I gave her ten per cent off. I thought that she was just old.",
      [deliver("ocq_ribbon", "Take the ribbon to Grandmother Weshi, in Camp Taurajo in the Barrens")],
      "The ribbon's for nothing. Tell her that I'm sorry, and don't tell anybody else.",
      "I told that goblin, and she patted my hand.\n\nI was very small. It hadn't rained for two years. A shadow came over the grass, and it took as long to go by as it takes to eat an apple. Then the wind came down off her, and after the wind there was the rain. My mother said, 'That one's got no home, and she's looking for the door.'",
      "camp_taurajo", turn_in_npc_id="tj_tf_grandmother", nxt="oc_the_right_note", grant_items=carry("ocq_ribbon", "Yellow Hat Ribbon", "It's silk, and it hasn't got a price on it. That's how you can tell it's an apology.")),
    Q("oc_the_right_note", "The Right Note", "tj_tf_grandmother", "Rain-Caller's", 15, 17,
      "She comes over every few years, and she always goes around twice. My mother's brother used to beat on a big old bronze pot, to say thank you for the rain, and once she turned her head. So he did it again. He said that it wasn't how loud it was, it was the note. She knew it from somewhere. I've got the pot. I've kept beans in it for sixty years. "
      "If you've got a bell where you come from, then I think I know what she thought that it was. Take it up there to your bell-ringer, and mind the beans.",
      [deliver("ocq_bean_pot", "Take Weshi's bronze pot up to Bellman Jonas Clew, by the Bell in the Open Cage")],
      "When she comes, look up. I didn't, the first time. I was looking at the shadow.",
      "It's a pot of beans? Give it a tap for me.\n\nThat's it, that's my bell! That's the exact note! She's been going round and round down there because somebody hit a pot, and I've been stood next to the real one for nineteen years, and I never rang it. I was waiting for her to come first!",
      U, turn_in_npc_id=JONAS, nxt="oc_the_clapper", grant_items=carry("ocq_bean_pot", "Bronze Pot, Full of Beans", "It hums for quite a long time if you knock it.")),
    Q("oc_the_clapper", "Won't Let It Ring", JONAS, "Bellman's", 15, 17,
      "I've just given it a good pull. Did you hear that? No, and nor did I. It went 'thup'. I put my ear on the side, and there's something up there that's holding on to it from the inside, and it's breathing. It's got to be the clapper. It's hung there in the dark all these years with nobody to ring it, and it's gone peculiar. Go up inside the Bell, right to the top of the rope, and make The Clapper let go.",
      [boss("The Clapper", B_)],
      "Put something in your ears. I've got wax. It's only been used the once.",
      "Listen to that. It's still going round. You can feel it in your feet.\n\nWe can't ring it yet, though, can we? If she comes home now then she'll find that great thing sat in her nest with five of her eggs on its conscience. I'd not want to be stood near it. I'd not want her to see. You'd better go and tell Ondry, and then you'd better do something about it.",
      B_, nxt="oc_the_cuckoo"),
    Q("oc_the_cuckoo", "The Cuckoo", MAYOR, "Husk-Defender's", 16, 18,
      "You needn't say it, Lettice came down and told me. I didn't believe her, and then I went up there without a basket, for the first time in eleven years, and I saw how it looked at me. My wife's name was Annis. She gave up her dinners for it, the winter before last. She said that it was only a baby. I'd like you to go into The Clutch, with as many friends as you can find, and I'd like you to put The Cuckoo, Who's Been Fed out of that nest. "
      "There's something else in there, by the yolk, and we've always called it What Was Going to Be a Bird. Be quick with that one, and don't be rough.",
      [boss("What Was Going to Be a Bird", C_), boss("The Cuckoo, Who's Been Fed", C_)],
      "It'll open its mouth at you. You've got to remember that you don't owe it anything.",
      "You mean that it's gone, and it isn't coming back?\n\nThere's four hundred loaves on that table, and it's dinnertime. I don't know what to do with my hands. Bettony, get the benches out, get all of them out! We're having our dinner!",
      U, elite=True, nxt="oc_one_it_couldnt_lift"),
    Q("oc_one_it_couldnt_lift", "The One That It Couldn't Lift", LETTICE, "Egg-Bearer's", 16, 18,
      "I went up to sweep, out of habit. I moved the straw at the back, where the cuckoo used to sit, and it was sitting on something. Nan was wrong! She laid seven! There's one more, and it's little, it's only as big as a cart. I think it was the last one, and it was so far down in the straw that the brute never knew that it was there. It's been keeping it warm for eleven years by accident. "
      "I've got it as far as the ropes. Hesper knows about eggs. Go with it, and don't let anything near it until she's got it settled.",
      [stand("oc_warm_side", "Guard the last egg in Mother Hesper's yard, in Husk")],
      "Talk to it, if you think of anything to say. I've told it about my coats.",
      "Did you feel that? That's a foot, that is. That's a good strong foot.\n\nI've got four hundred quilts coming, and I've got half of the village asking if they can sit with it, and I've had to make a list. It'll come when it's ready. They always do. I think that it's only waiting for somebody that it knows.",
      U, turn_in_npc_id=HESPER, nxt="oc_ring_it"),
    Q("oc_ring_it", "Ring It", HESPER, "Homecoming", 16, 18,
      "Go and tell Jonas that it's time. No, better than that, you do it. He'll only cry. There's a way to do it, and it's in the job. You ring the little ship's bell first, on the right, and that's to say that there's somebody at home. You ring the temple bell on the left, and that's to say that they're well. Then you stand in the middle, under the big one, and you ring that, and you ring it as if you meant it.",
      [steps([(162, 87, "It goes 'ting'. It's only a small sound, and it goes a long way. Somewhere underneath you a cloud moves over a bit."), (143, 87, "It goes 'bong', and there's some honey in it. All along the Perch, the sparrows have stopped what they were doing."),
              (152, 80, "You put your whole back into it. The note goes out through the bars, and it goes down past the clouds, and it doesn't come back.\n\nThen all the lamps go out, one after another, from the east. It isn't dark. It's a shadow.")],
             "Ring the ship's bell on the right of the Bell, then the temple bell on the left, and then the big one in the middle", wrong="That's not the order. Jonas winces, and he waits for it to stop, and he nods at you to start again.")],
      "I'll have the door of the yard open. Off you go.",
      "We all saw it. She went round twice, and then she put one eye to the bars, and she looked at us, and she looked at the egg. Nobody said a word. Then it knocked, and she knocked back.\n\nShe didn't come in. She's still up there, if you look, right up in the sun. I think that she'll wait as long as it takes. I'd leave that door just how it is, if it was up to me. It isn't, though, and there's going to be an argument.",
      U),
    Q("oc_leave_it_open", "Leave It Open", HOB, "Doorkeeper's", 16, 18,
      "Ondry's sent up a bolt. It's a lovely bolt. He says that if she comes in to sit on that egg, then we could shut it after her, and she'd never have to go off looking for a home again, and it'd rain on the seed twice a week. I can see it. I can see that he means it kindly. But I've stood next to this door for a long time, and I don't think that she was ever lost. I think she got out. "
      "You've done more for her than any of us have. If you think I'm right, then throw it off the edge for me, and go and tell him why.",
      [deliver("ocq_bolt", "Go down to Mayor Ondry Petch, and tell him that the door stays open")],
      "I'd do it myself, but I've got to live with him.",
      "You threw it off? All the way down?\n\nHe's right, isn't he? I wanted it so much that I'd have done the very same thing as whoever hung this up. I'd have loved her, and I'd have shut the door. No, leave it. Leave it wide, and tell Hob to oil it, so it doesn't bang.",
      U, turn_in_npc_id=MAYOR, requires_quests=["oc_ring_it"], excludes_quests=["oc_a_bolt_on_the_inside"], grant_items=carry("ocq_bolt", "Handle Off a Bolt", "It's all that you kept. The rest of it's still falling.")),
    Q("oc_a_bolt_on_the_inside", "A Bolt on the Inside", HOB, "Bolt-Fitter's", 16, 18,
      "Or there's this. Orla had a look at the bolt, and she had a look at me, and she said, 'Which side does it go on?' I'd never thought. He's only sent the one bolt. If we put it on the outside, then it's a cage. If it's on the inside, down low where a chick could reach it, then it's a front door. There's cats about, and there's worse than cats. She might like to be able to lock up at night. "
      "If you think that's right, then take it to Orla and tell her to turn it round.",
      [deliver("ocq_bolt_turned", "Take the bolt to Hinge-Smith Orla Fenn, in Husk, and have it made for the inside")],
      "Tell her that it'll want a big handle. Beaks aren't good with small ones.",
      "On the inside. Aye, I thought you'd say so.\n\nI'll put the handle low, and I'll make it so it can't stick. I've done a good few locks in my time, and they were all to keep somebody in, or to keep somebody out. I've not made one before that only did as it was told.",
      U, turn_in_npc_id=SMITH, requires_quests=["oc_ring_it"], excludes_quests=["oc_leave_it_open"], grant_items=carry("ocq_bolt_turned", "Mayor Petch's Bolt", "It's as long as a boat, and it's been polished.")),
    Q("oc_if_found", "If Found", "item:ocq_ring_tag", "Leg-Ring", 15, 17,
      "It's a brass ring, for a bird's leg, and there's writing round the inside. Most of it's been worn away. What's left says, 'IF FOUND, PLEASE RET', and after that there's only scratches. Steeplejack Corin Vey works up at the Hook. He's been closer than anybody to whoever hung this up.",
      [deliver("ocq_ring_tag", "Show the ring to Steeplejack Corin Vey, up at the Hook")],
      "It's got a bit of straw stuck in it.",
      "It says 'please return', so somebody'd want her back.\n\nI'll tell you what I saw, then, and you can keep it to yourself. The hook's got a thumbprint on it. It's in the metal, where somebody pressed it shut while it was still soft. I lay down in it, to see. My feet didn't reach the other end. And it's clean. There's no dust in it at all.",
      U, turn_in_npc_id=CORIN),
    # ================================================================ Husk
    Q("oc_no_holes", "No Holes in It", INN, "Porridge", 14, 16,
      "I make porridge for sixty out of what's left when the chick's been seen to. I'm not complaining. But the weevils have been in the seed, and they go in one side of a kernel and out the other, and then all you've got is a very small bowl. I can't make a loaf out of holes! There'll be some good ones left. The weevils pick out the best and they keep them for last, and I'd do the same. "
      "See if you can get me four that they hadn't started, off the Husk Weevils up by the Seed Dish.",
      [fetch("ocq_whole_kernel", 4)],
      "Knock on it first, and if it knocks back then it isn't for the pot.",
      "Four whole ones! Do you know what that is? It's a cake.\n\nI'm not going to tell anybody. I'm going to make it, and I'm going to put it on the table, and I'm going to stand there and watch their faces. You'll stop for that, won't you?",
      U),
    Q("oc_time_please", "Time, Please", RUCK, "Swimmer's", 14, 16,
      "There are rules. It's ladies from six until eight, and then it's families, and then anybody who likes. I drew it up myself, and I hung it on a post. I've got nothing at all against newts. I know several. But there's a whole gang of them in the deep end, and they stay in all day, and last Tuesday one of them ate the post. Somebody's got to ring the bell and tell them that their time's up, and I've only got the one good leg to be going on with.",
      [stand("oc_the_deep_end", "Ring the handbell at the Water Dish, and tell the newts that their time's up")],
      "You'll have to be firm. They can tell if you're not a member.",
      "Is it empty? Is all of that for me?\n\nThen I shall have the deep end. Turn round, please. I'm eighty-one, and I've been waiting to do a proper dive since I was sixty.",
      U),
    Q("oc_the_squeak", "The Squeak", SMITH, "Hinge-Oiler's", 14, 16,
      "D'you hear that? It's that door. It swings a bit in the wind, and there's three hinges on it, and they've not had a drop of oil since it was hung. I can't sleep. Nobody can sleep, they've just stopped saying so. Now, there's an order to it, and folk always get it wrong. You start at the bottom one, because that's got the weight on it. Then it's the top, and then the middle. If you start at the top then it'll all drop an inch, and you'll be wearing it.",
      [steps([(186, 149, "That's the bottom one. The oil goes in, and the whole door gives a sort of sigh."), (192, 143, "That's the top one. Something that's been tight for a very long time isn't tight any more."), (195, 148, "That's the middle. You give the door a push, with one finger, and half a mile of gold swings round without a sound.")],
             "Oil the door's hinges at the Open Door, starting with the bottom one by the bar, then the top one, then the middle", wrong="There's a groan from over your head, and the whole door drops by an inch. You'd better start again.", r=2)],
      "It's a big can. It's got to be.",
      "Do you hear that? There's nothing to hear!\n\nI'm away to my bed. If anybody wants a horse shod then they can sing to it until morning. That's the loveliest nothing that I ever heard.",
      U),
    Q("oc_her_down", "Four Hundred and One", BRAM, "Quilted", 14, 16,
      "I've made four hundred quilts, and there's four hundred of us, so I thought that I'd finished. Then I counted again. I've never done one for myself. It's always the way, isn't it? The trouble is that I've used up the down, and what's left has got up and it's blowing about. The Moult-Wisps are made of it, and there's a lot of them round that big feather. If you got me three good handfuls then I'd have enough for a small man who sleeps curled up.",
      [fetch("ocq_down", 3)],
      "Hold your breath when you put it in the bag, or you'll be there all night.",
      "Oh, that's lovely. That's her winter coat, that is.\n\nIt's funny, I've been cold since I was a boy, and I never thought to mention it. I'll put a bit of blue on the edge. There, you see? I've already changed my mind. It's going to be for the egg, isn't it?",
      U),
    Q("oc_how_big", "How Big Was She?", NAN, "Claw-Mark", 14, 16,
      "Nobody believes me. They've made her smaller, over the years. She was as big as the inn, and then she was as big as a barn, and I heard the Mayor say 'as big as a good-sized cow'! You can measure her. She always sat in the same place, and she held on, and there's marks in the wood. There's one foot on the left of the middle, where that crow's perch is, and there's one on the right. "
      "Stand in the one, then walk to the other, and then go back and stand in between them and look up. Then come and tell me about cows.",
      [steps([(88, 118, "You're standing in a scratch. It's as deep as your knee, and there are three more next to it. That's one foot."), (120, 118, "It took you thirty-two paces to get here, and here's the other foot."), (104, 117, "You stand in the middle, and you look up, and you think about how high she'd go. You keep on thinking. After a while you have to sit down.")],
             "Find the marks of her left foot on the Perch, west of the middle, then her right foot, east of it, and then stand between them")],
      "Count out loud, because I'd like to hear it.",
      "Thirty-two paces between her feet! I told them. I told them, and I was seven, and I was in a seed.\n\nShe wasn't frightening, you know. That's what I always want to say, and I never get that far. She'd got up very quietly so as not to wake us.",
      U),
    Q("oc_tolliver_net", "A Bigger Net", SHOP, "Speculator's", 15, 17,
      "Let me run something by you, as a businessman. There's a cage. There's a cage that big, and it's got a mirror, and a bell, and there's a dish with fresh water in it. Who's filling it? I've been here for two years, and I've never seen it go down, and I've never seen it filled. Somebody's still looking after the place! I want to know when they come, because I want to be out. "
      "Go and have a look at the water, and then go up and have a look at the hook, and tell me if there's anything that wasn't there yesterday.",
      [ex(181, 124, "Look at the Water Dish", 5), ex(104, 20, "Look at the Hook", 6)],
      "If there's a hand, don't shake it.",
      "It's full up to the same line, and the hook's been wiped? It's been wiped?\n\nI'm not panicking. I'm having a sale. I'm having a very quick sale, and then I'm going to live in a nice hole somewhere. You can have first look at the nets.",
      U),
    # ================================================================ round the cage
    Q("oc_the_other_bird", "The Other Bird", WREN, "Glazier's", 15, 17,
      "I only wanted to clean it. I had my bucket, and I went to do the left-hand corner, and there was a bird in it looking at me. There's always a bird in it, it's a mirror. But I'm not a bird. It's been in there since she left, I think, and it's got nobody to be. It won't let me near the glass, and it copies everything I do, only it does it a bit harder, and I've got a black eye from waving. "
      "How do you win an argument with that? I've tried most things. You think about it, and then tell me what you'd do.",
      [ask("turn_round")],
      "Don't lunge at it. You'll have to trust me on that.",
      "There's only me in it!\n\nIt just wanted somebody to stop first. I ought to have known that, I've got a sister. I'll do the corners now. Oh dear, is that what I look like? I've got porridge on my chin. You might've said.",
      U),
    Q("oc_what_do_you_call_it", "What Do You Call It?", PRU, "Surveyor's", 14, 16,
      "I've got a legend to fill in. That's the little box with the names in. I've got 'Tray', and 'Dish, Seed', and 'Dish, Water', and then I've got this. It's white, and it's as long as a street, and you can put your thumb in it. Nobody in Husk knows what it is. They've been cutting blocks out of it to whitewash the houses with, and it's never crossed their minds to ask. "
      "It's got marks all down the one side, and I keep on thinking that they ought to tell me something. You look like a person who'd notice things. What is it?",
      [ask("cuttlebone")],
      "Take your time. I've got until Friday.",
      "'Cuttlebone, one, extensive.' There, that's gone in.\n\nWhoever hung this place up didn't only want to look at her, did they? They'd thought about her beak. I don't know if that makes it better. I'll put it in a note at the bottom.",
      U),
    Q("oc_the_last_word", "The Last Word", OAD, "Scrivener's", 15, 18,
      "I've got the nib. I've got forty paces of pen, and I've got a barrel of ink, and I've got the whole floor to write on. She'd be able to read it from up there! And I've been standing here for a week, because I don't know what to say. It wants to be short. I've only got the ink for a line. What would you put, if you'd lived in somebody's house for all this time, and you'd never met them, and you thought that they might look down?",
      [ask("door_open")],
      "Take your time, I've certainly taken mine.",
      "That's got it down. It's a bit wobbly on the 'S', because I had to run.\n\nI don't know if she can read. I don't suppose that it matters. Somebody ought to write it down, so that it's been said, and I had the pen.",
      U),
    Q("oc_something_on_the_perch", "Something on the Perch", RUFUS, "Lamp-Carrier's", 16, 18,
      "It's a birdcage, and it's been left open. So what's the first thing that you'd expect to get in? I said so at the meeting. I said, 'It'll be a cat,' and they all laughed. Well, it's cats. They come along here at night, one paw in front of the other, and they don't make a sound. There's a ginger one that just sits and watches. I've got a lamp, and I've got a bell round my neck, and I put that on myself. "
      "Will you walk down to the east end with me tonight? I'd like to be the one who laughs.",
      [stand("oc_something_on_the_perch", "Walk the east half of the Perch with Rufus's lamp")],
      "If you see two lights, don't wave.",
      "Three of them, and we saw them off! I shouted 'Shoo'. Did you hear me? I shouted it twice.\n\nThe ginger one didn't move, did she? She only yawned. I think I'll do the west end for a bit.",
      U),
    Q("oc_christening_spoons", "Christening Spoons", INN, "Christening", 15, 18,
      "When there's a baby born in Husk we have a spoon made for it, with a sunflower on. It's the one nice thing that anybody owns. They started going missing about when the chick came, and we all thought that it was each other. There were two families who stopped speaking! Then I was up there last week with the bread, and I saw something shine, right in the wall of the nest. It's magpies that have got them. There's a whole firm in there with an old auntie running it. "
      "Three of those spoons are the Pells' and the Loams'. Get them off any Magpie on Commission, and I might get them all to sit at one table.",
      [fetch("ocq_spoon", 3)],
      "You'd better count your buttons on the way out.",
      "That one's got a G and an L on it, so it's Garrick's! He's fifty-eight, and he's not had a spoon since he was forty-seven.\n\nI'm going to lay the big table. I'm going to put these out, and I'm not going to say anything at all. They can look at them until somebody says sorry.",
      C_),
    Q("oc_nobodys_egg", "Nobody's Egg", HESPER, "Hen-Wife's", 16, 18,
      "I get asked about eggs, and I had a good look at the ones in that nest, back when it was new. There's one that I couldn't place. It isn't hers, and I don't think it's the cuckoo's. It's as round as a ball, and it's grey, and it rocks. I put my ear on it, and it was saying a word. I'm not going to tell you what the word was. It's been rolling round that side room for eleven years now, and it's flattened two of my nieces' husbands. "
      "I don't want it hatched, dear. Go in and see to Somebody Else's Egg before it does it by itself.",
      [boss("Somebody Else's Egg", C_)],
      "If it starts to crack, sing. I don't know why it helps.",
      "It was solid? All the way through?\n\nThen I don't know what laid it, and I don't know what it thought it was. I'll put a bit of it on my windowsill. If it ever says that word again then I'm moving.",
      C_),
    Q("oc_sweepings", "Sweepings", LOAM, "Seed-Warden's", 14, 16,
      "I'm down to the sweepings. I used to have a system. There was the big seed on the north side, and the small on the south, and the stripy ones in the middle for best. Now it's all one heap, and Bettony wants stripy for the wedding on Saturday. They roll, see, they're a different shape. They always end up in the same three places. It'll be the haystack, and then it'll be under the big pods, and then down by the crates. "
      "You go round them in that order, because if you do the crates first then you'll kick it all back up to the haystack.",
      [steps([(24, 114, "There's a drift of stripy ones against the side of the haystack. You fill one pocket."), (38, 121, "They've rolled in under the pod. You have to lie on your front to get them."), (28, 128, "There's a good double handful down by the crates, and a sparrow the size of a pony, and it's asleep. You go round it.")],
             "Sweep up the stripy seed in the Seed Dish, by the haystack first, then by the east pod, then by the crates", wrong="You've kicked the whole lot back up to the haystack. Garrick puts his hand over his eyes.")],
      "Take the soft brush, because the hard one's a devil for making them jump.",
      "That's a wedding's worth! There, that's the last of the good ones, and I can't think of a better use.\n\nIt's Bettony's wedding. Did she not say? It's to me. I thought that I'd better see to the seed myself.",
      U),
]
def also(qid, objs, words):
    """The other half of a quest that somebody's already written: something to kill or pick on the way."""
    q = next(q for q in QUESTS if q["quest_id"] == qid)
    q["description"] += " " + words
    q["objectives"] = q["objectives"] + objs


# ================================================================ half of the quests are kill or gather, and half of them aren't (Kyle, 24 Dec 2026)
also("oc_from_the_inside", [kill("Nest-Robber", 4, zone=U)], "You'd better shift a few of the Nest-Robbers first, because you'll not get a proper look with them pulling at your sleeves.")
also("oc_the_clapper", [kill("Bell-Moth", 5, zone=B_)], "And see to some Bell-Moths on the way up. They've been at the rope, and I'd like there to be some left for you to come down on.")
also("oc_how_big", [kill("Sparrow the Size of a Pony", 4, zone=U)], "You'll have to shoo off a few of the sparrows, mind. There's always a Sparrow the Size of a Pony sat right where you want to stand.")
also("oc_tolliver_net", [kill("Bell-Gull", 5, zone=U)], "And do something about the Bell-Gulls while you're up there. One of them had my lunch, and then it came back for the bag.")
also("oc_the_last_word", [gather("herb_bruiseweed", 4)], "I'm a bit short of ink, too, now that I think of it. You can boil it up from Bruiseweed, and there's some that grows in the straw.")
also("oc_nobodys_egg", [kill("Egg-Tipper", 5, zone=C_)], "There are Egg-Tippers in there as well, who learned it off the cuckoo. They've got nothing left to push, so they push each other. I'd see to a few of those.")
also("oc_the_squeak", [kill("Draught Under the Door", 4, zone=U)], "And you'll want to clear out a Draught Under the Door or two, or they'll blow the oil straight back at you.")
QUESTS += [
    Q("oc_weevil_season", "Weevil Season", LOAM, "Sweeper's", 14, 16,
      "I leave a line of chalk round the seed at night. In the morning there's chalk on their feet, and it goes in one side of the heap, and it comes out of the other. They're having a party in there. They don't even eat most of it! They bore a hole in it, and they sit in the hole, and then they get bored and go and make another one. I've counted, and at this rate we'll be out of seed by the spring and very well off for weevils. "
      "Get in there and see to the Husk Weevils for me.",
      [kill("Husk Weevil", 8, zone=U)],
      "Bang on the heap first. They like to know that somebody's coming, and they come out to look.",
      "I put my ear on it just now, and there wasn't a sound. It's just seed! It's sitting there, being seed!\n\nI'm going to put the chalk down again tonight. I'll sleep better if I've got something to look at in the morning, even if it's nothing.",
      U),
    Q("oc_shoo", "Shoo", RUFUS, "Cat-Chaser's", 16, 18,
      "The Mayor had another meeting. I said 'cats', and this time they wrote it down. They've given me a budget. It's a ball of wool. I've thought about it, and what I think is that cats don't mind being shouted at, but they do mind being looked at by somebody who's bigger than they are, and I'm not. You've got a sword, or whatever that is, and you've got a way of standing. "
      "Would you go along the Perch, and up round the Hook, and see off every Cat That Got In that you come across?",
      [kill("Cat That Got In", 5, zone=U)],
      "Take the wool. I don't know what you'd do with it, but I had to sign for it.",
      "That's five fewer. I've put it in the book, under 'Cats, gone'.\n\nThe ginger one came and sat next to me while I was writing it. She put one paw on the page. I didn't write anything else until she'd left.",
      U, requires_quests=["oc_something_on_the_perch"]),
    Q("oc_something_for_the_duck", "Something for the Duck", RUCK, "Bather's", 14, 16,
      "There's a duck. I don't know how it got here, and I don't believe that it does. It's very well brought up, and it waits its turn, and it gets out when I ring the bell. But it's thin, poor thing, and it won't take bread. I think it wants a fish. There are some Loch Frenzies down at the deep end that came in with the water, and they're quick, and it's a slow duck. "
      "Do you fish at all? Three would set it up nicely.",
      [gather("fish_loch_frenzy", 3)],
      "I'll hold your boots. Sit on the marble, and mind the moss.",
      "It's had all three, and it's gone to sleep with its head on the wrong way round.\n\nI've called it Admiral. It looked at me when I said it. I've had four husbands who never did that.",
      U),
    Q("oc_bitten", "Bitten", BRAM, "Bitten", 14, 16,
      "Don't sit on that one. I've had to take back nine quilts this week, and it's the same every time. They get into bed, and it's lovely, and then they start to itch, and it's mites. They came in with her feathers, and they've been living on what's left, and they're big enough to have opinions. A hungry one's no trouble. It's when you meet a Red Mite, Full, that you want to worry. They go round, and they go shiny, and they lie in wait. "
      "Have a go at the ones by the big feather, before I run out of people who'll speak to me.",
      [kill("Red Mite, Full", 7, zone=U)],
      "Tuck your trousers into your socks. It looks daft, and I don't care.",
      "I slept right through! I didn't scratch once, and I dreamt about a field.\n\nI've beaten all of the quilts, and I've put lavender in, and I've been round to everybody and said that I'm sorry. Old Nan said that she'd liked the company.",
      U),
    Q("oc_seven_years", "Seven Years Each", WREN, "Mirror-Cleaner's", 15, 17,
      "When a bit of glass falls out of a mirror, it takes whatever was in it at the time. I never knew that! It wasn't in the training. So there's some very old bits lying about up here, and there's a bird in every one of them, and they've stood up. They're only reflections. They haven't got anybody to be a reflection of, and it's made them spiteful. I've tried talking, and they say it back to me in a horrid voice. "
      "Will you put a stop to a Bird in the Mirror wherever you see one? They go out like a lamp.",
      [kill("Bird in the Mirror", 5, zone=U)],
      "I'm told that it's seven years' bad luck for each. I'll split it with you.",
      "I've swept up, and it's all just glass. I looked in every piece, and there was only me, and I looked tired.\n\nI don't feel a bit unlucky. I found a silver button this morning. I think that it was theirs, all the bad luck, and they didn't know who to give it to.",
      U),
    Q("oc_something_to_hold", "Something to Hold On To", CORIN, "Steeplejack's", 15, 17,
      "It's the last forty feet that does it. You come up over the curve, and there's nothing to get hold of, and you've got to walk along the top of a gold bar in the wind with your arms out like a fool. I've been putting in rungs. I've done nineteen, and they're good ones, and I've run out of tin. You can't knock a nail into this stuff, it only sings at you. But you can solder to it, if you ask nicely. "
      "There's Tin Ore to be had out of the grit in the tray, and I'd need six pieces to get to the top.",
      [gather("ore_tin", 6)],
      "I'd get it myself, but it's a long way down, and then I'd be down there.",
      "That'll do it. That's a rung for each hand and one for my nerves.\n\nGo on up, when I've finished, and have a look. You needn't look at the hook. You can turn round, and look at the whole of it, all lit up, with people walking about in it the size of seeds. I think that's what it was for.",
      U),
    Q("oc_hands_off", "Hands Off", HESPER, "Hen-Wife's", 15, 17,
      "They came round to the back door. There were two of them, and they'd got shawls on, and they asked me if I'd any eggs that I wasn't using. I know a harpy when I see one, dear, it's the feet. They've been up on that swing for years, going through the nest for anything that's left. They take the shells and they make them into cups. I won't have it! There's somebody's mother who sat on those. "
      "Go up to the Swing, and teach some of those Nest-Robbers to keep their hands in their pockets.",
      [kill("Nest-Robber", 6, zone=U)],
      "If you see any cups, bring them back. They're not to drink out of them.",
      "Did you give them what for? I heard some squawking, and I had to have a sit-down, I was laughing so much.\n\nI've put a bolt on the back door. I've put a broom by it as well. The bolt's for them, and the broom's for me, in case I'm in the mood.",
      U),
    Q("oc_leftover_notes", "Leftover Notes", JONAS, "Tuner's", 14, 16,
      "When you ring a bell, it's got to go somewhere. Mostly it goes out. But there's always a bit that doesn't, and it goes round and round on the inside, looking for the way. It's been a good few hundred years, and there's a lot of them in there now, and they've gone flat. That's why my teeth hurt. If you ever want it to sound right again, then somebody's got to go up there and let them out, and there's only one way I know to do that. "
      "Go in, and burst every Leftover Note that you can find.",
      [kill("Leftover Note", 6, zone=B_)],
      "They'll get stuck in your head. Think about a different song, and hold on to it.",
      "Would you say something? Say anything you like! Do you hear that? There's no hum on it!\n\nI've had that note in my head for nineteen years, and I'd thought it was me. It's so quiet. I'm not sure that I like it. No, I do. I like it.",
      B_),
]

CACHES = {LAND: (4, 17)}
FOUND = {
    "glade": ["Somebody had a camp here, and they left in a hurry.", "It's a quiet corner that the brush doesn't reach.", "There's a dip in the straw, and something's been put in it to keep warm."],
    "behind": ["There's something behind here, and it isn't a bird.", "Somebody's tucked this in where the sparrows wouldn't see it."],
    "island": ["There's solid ground out here."],
}
