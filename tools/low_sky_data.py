"""
The Low Sky (43-46) and the Dark Quarter (45-48), under the Badlands, with the town of Lampblack, the Cabinet of Stars and two caves. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_low_sky.py, handbuilt_home_dark_quarter.py and handbuilt_home_low_sky_deeps.py, the fights are combat/encounters/low_sky.py, the quests are tools/low_sky_quests.py,
and the plan is docs/low_sky_brief.md.

THE STORY. There's a roof down here with ten thousand years of small blue lights on it, and everybody calls them stars. They're going out. The people of Lampblack think that somebody's
stealing them. The Astronomer Royal thinks that he's losing them, and he's started to take them down and pin them in cases, so that at least he'll have those. He came down here when the
world broke, because the real ones had moved. Nobody's wrong about the dark. But they aren't stars, they're grubs, and they aren't dying. They go dark when they start to spin. They're
growing up, and there's a cork in the only way out.
"""
from tools import handbuilt_home_low_sky as TW

KEY, PREFIX = "low_sky", "lsk"
SKY, QUARTER = "The Low Sky", "The Dark Quarter"
CABINET, FLUE, SPIN = "The Cabinet of Stars", "The Flue", "The Spinning Room"
PARENT, DEEPS = QUARTER, "handbuilt_home_low_sky_deeps"
#: which map each cave hangs off, where it isn't PARENT
PARENTS = {FLUE: SKY}
OPEN = {SKY: "handbuilt_home_low_sky", QUARTER: "handbuilt_home_dark_quarter"}
ZONE_LEVELS = {SKY: [43, 46], QUARTER: [45, 48], CABINET: [47, 50], FLUE: [44, 46], SPIN: [46, 48]}
QUEST_MAPS = {}
REWARD_START = 71


def _m(template, lo, hi, sprite, shape, school, names, where=SKY, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Low Sky
    "Lamp Eel": _m("beast_fast", 43, 45, "eel_electric_2", "beast", "nature", ["Bright Bite", "Hums", "Round Your Wrist"]),
    "Blackwater Clinger": _m("beast_large", 43, 45, "kelp_holdfast_crawler", "beast", "physical", ["Nip", "Hangs On", "Under the Planks"]),
    "Causeway Owl": _m("beast_fast", 43, 45, "ps_fen_owl", "beast", "physical", ["Talons", "You Didn't Hear It", "Looks Right Round"]),
    "Wick-Snatcher": _m("humanoid_rogue", 44, 46, "bandit_human_4", "warrior", "physical", ["Hooked Pole", "Hand Over the Light", "Out Goes Yours"]),
    "Dripstone Walker": _m("elemental_bruiser", 44, 46, "golem_stone_2", "bruiser", "physical", ["Slow Fist", "Ten Thousand Years of Drips", "Points Down"]),
    "Roof-Dropper": _m("beast_large", 44, 46, "cs_underhang_crawler", "beast", "nature", ["Lets Go", "On Your Head", "Climbs Back Up You"]),
    "The Bird They Named It After": _m("beast_large", 45, 45, "bog_heron_stalker", "rare", "physical", ["One Quick Stab", "Stands on One Leg", "Swallows It Whole", "Never Blinks"], mult=1.7),
    "Old Light-in-the-Mouth": _m("beast_large", 46, 46, "cs_boss_lanternjaw", "rare", "nature", ["Come and See", "Shuts", "Swallows the Lamp", "Sits on the Causeway"], mult=1.7),
    # ---------------------------------------------------------------- the Dark Quarter
    "Bailiff of the Count": _m("humanoid_warrior", 45, 47, "sc_judicator", "warrior", "physical", ["Long Net", "By Order", "One Under Each Arm"], QUARTER),
    "Star-Taker": _m("humanoid_caster", 45, 47, "cs_starchart_spectre", "caster", "arcane", ["Pin", "Hold Still", "Labels You"], QUARTER),
    "Dust Moth": _m("beast_fast", 45, 47, "cs_wither_moth", "beast", "nature", ["Wing in Your Eyes", "Goes for the Lamp", "Soft Thump"], QUARTER),
    "Silk-Mite": _m("beast_fast", 45, 47, "cs_cloud_crawler", "beast", "nature", ["Nibble", "Unpicks You", "Between Your Fingers"], QUARTER),
    "Dry-Lake Digger": _m("beast_large", 46, 48, "dw_cave_burrower", "bruiser", "physical", ["Up Through the Mud", "Shovel Claws", "Down Again"], QUARTER),
    "Patch of Dark": _m("elemental_caster", 46, 48, "cs_hollow_shade", "caster", "shadow", ["Cold Hand", "Puts It Out", "Wasn't There Before"], QUARTER),
    "The Last Fish": _m("beast_large", 47, 47, "md_blind_eel", "rare", "nature", ["Thrashes", "Gasps", "Drags You Into What's Left", "It Remembers the Lake"], QUARTER, 1.7),
    "Bailiff Morrow, With the Big Net": _m("humanoid_warrior", 48, 48, "sc_tp_champion", "rare", "physical", ["The Big Net", "Knee in the Back", "Come Quietly", "It's for Your Own Good"], QUARTER, 1.7),
    # ---------------------------------------------------------------- the Cabinet of Stars
    "Under-Porter": _m("humanoid_warrior", 47, 48, "cv_steward", "warrior", "physical", ["Coat Hook", "Shows You Out", "Feet Off the Case"], CABINET),
    "Case Moth": _m("beast_fast", 47, 48, "cs_wither_moth", "beast", "arcane", ["Bumps the Glass", "Dust Off Its Wings", "In a Circle"], CABINET),
    "Assistant Counter": _m("humanoid_caster", 47, 49, "cs_lens_blind", "caster", "arcane", ["One", "Carry the Two", "Starts Again"], CABINET),
    "Night Ledger": _m("elemental_caster", 47, 48, "cs_animated_ledger", "caster", "arcane", ["Paper Cut to the Bone", "Balances", "Turns Its Page"], CABINET),
    "Pinned Thing": _m("beast_large", 48, 49, "cs_sealed_specimen", "bruiser", "nature", ["Pulls at the Pin", "Got One Leg Loose", "Shakes the Case"], CABINET),
    "Glass-Case Guard": _m("elemental_bruiser", 48, 49, "cs_loose_lens", "bruiser", "holy", ["Glare", "Bright Side", "Looks Straight at You"], CABINET),
    "The Night Porter": _m("humanoid_warrior", 48, 48, "dm_lamplighter", "boss", "physical", ["Lamp on a Pole", "Boot", "We're Shut"], CABINET, 2.4),
    "Miss Pinn, Who Does the Labels": _m("humanoid_caster", 48, 48, "cv_schoolmistress", "boss", "arcane", ["Long Pin", "Beautiful Handwriting", "In Alphabetical Order"], CABINET, 2.4),
    "The Jar That Was Left Open": _m("elemental_caster", 49, 49, "fw_toxic_ooze", "boss", "nature", ["Fumes", "Something Sweet", "Lid"], CABINET, 2.5),
    "The One That Wouldn't Keep Still": _m("beast_large", 49, 49, "cs_lantern_moth", "boss", "physical", ["Wing Edge", "Batters", "Pulls the Pin Out"], CABINET, 2.6),
    "The Astronomer Royal, Still Counting": _m("humanoid_caster", 50, 50, "dm_boss_ilthalas", "boss", "arcane", ["Brass Dividers", "Forty Thousand and Eleven", "Don't Talk to Him"], CABINET, 2.7),
    "The First Star": _m("elemental_bruiser", 50, 50, "cs_star_wisp", "boss", "arcane", ["Very Old Light", "Swings Low", "It Was Here Before the Roof"], CABINET, 2.6),
    # ---------------------------------------------------------------- the caves
    "Soot Bat": _m("beast_fast", 44, 45, "rd_link_bat", "beast", "physical", ["Flaps in Your Face", "Coughs", "Gets in Your Hood"], FLUE),
    "Chimney Crawler": _m("beast_large", 44, 46, "crawler_shell_3", "beast", "nature", ["Scrapes Down", "Hard Shell", "Fills the Gap"], FLUE),
    "Whoever Put the Cork In": _m("humanoid_warrior", 46, 46, "dark_iron_warlord", "boss", "physical", ["Bung Hammer", "Mallet for the Bung", "It's Drafty"], FLUE, 2.4),
    "Nursery Grub": _m("beast_fast", 46, 47, "maggot", "beast", "nature", ["Mumbles On You", "Rolls Over", "Spits Silk"], SPIN),
    "Something Half Done": _m("beast_large", 46, 48, "cs_glass_skinned_specimen", "bruiser", "nature", ["Too Many Elbows", "Hasn't Got the Hang of It", "Leans on You"], SPIN),
    "Auntie, Who's Nearly Done": _m("beast_large", 48, 48, "cs_blight_grub", "boss", "nature", ["Big Soft Shove", "Round You Twice", "Busy, Dear"], SPIN, 2.5),
}
HEAVY = {"The Night Porter": "Out", "Miss Pinn, Who Does the Labels": "Mounts You", "The Jar That Was Left Open": "Deep Breath", "The One That Wouldn't Keep Still": "Up Against the Glass", "The Astronomer Royal, Still Counting": "And Begins Again", "The First Star": "All of It at Once",
         "Whoever Put the Cork In": "Hammers It Home", "Auntie, Who's Nearly Done": "Tucks You In Tight"}
HEROIC_ONLY = ("The First Star",)
TABLES = {
    SKY: {"open_zone": {"Lamp Eel": 4, "Causeway Owl": 3, "Blackwater Clinger": 3}, "subzones": {
        "Lampblack": None, "The Landing": {"Causeway Owl": 5, "Blackwater Clinger": 3}, "The Good Spoon": {"Blackwater Clinger": 5, "Lamp Eel": 3}, "The Kettle": {"Roof-Dropper": 5, "Causeway Owl": 3}, "Old Nan": {"Causeway Owl": 5, "Lamp Eel": 3},
        "The Plough": {"Dripstone Walker": 5, "Lamp Eel": 3, "The Bird They Named It After": 0}, "The Hook": {"Wick-Snatcher": 6, "Dripstone Walker": 2}, "The Far Light": {"Wick-Snatcher": 5, "Roof-Dropper": 3}, "The Two Boots": {"Lamp Eel": 5, "Blackwater Clinger": 3, "Old Light-in-the-Mouth": 0}}},
    QUARTER: {"open_zone": {"Dust Moth": 4, "Dry-Lake Digger": 3, "Silk-Mite": 3}, "subzones": {
        "Counting House Yard": {"Bailiff of the Count": 5, "Star-Taker": 4}, "The Nursery": {"Silk-Mite": 5, "Star-Taker": 3, "Bailiff of the Count": 2}, "The Last Water": {"Dry-Lake Digger": 5, "Patch of Dark": 3, "The Last Fish": 0}, "The Drifts": {"Silk-Mite": 5, "Dust Moth": 4},
        "The First Shore": {"Dust Moth": 5, "Dry-Lake Digger": 3}, "The Far Rim": {"Patch of Dark": 5, "Dust Moth": 3}, "The Low Shelf": {"Bailiff of the Count": 4, "Patch of Dark": 3, "Bailiff Morrow, With the Big Net": 0}}},
}
_N = {"herb_khadgar": 3, "herb_purple_lotus": 3, "herb_fadeleaf": 3, "ore_mithril": 4, "ore_truesilver": 2, "ore_gold": 1, "ore_coal": 2}
_FISH = {"slots": 8, "active_percent": 0.6, "table": {"fish_stonescale_eel": 4, "fish_mithril_head_trout": 3, "fish_nightfin_snapper": 2}}
NODES = {"low_sky": {"slots": 24, "active_percent": 0.42, "table": _N, "fishing": _FISH}, "dark_quarter": {"slots": 26, "active_percent": 0.42, "table": {**_N, "ore_mithril": 5, "ore_truesilver": 3}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Bird They Named It After": [("Beak-Tipped Spear", "two_hand", "of the Tiger", _w("polearm"), A), ("One-Legged Stance", "feet", "of the Monkey", _a("leather"), A), ("Grey Plume", "head", "of the Prophet", _a("cloth"), H), ("Fish It Dropped", "neck", "of the Champion", None, S)],
    "Old Light-in-the-Mouth": [("Lure on a Stalk", "off_hand", "of the Sorcerer", None, I), ("Wide-Jawed Pauldrons", "shoulder", "of the Defender", _a("plate"), S), ("Toadback Hauberk", "chest", "of the Hunt", _a("mail"), A), ("Lamp It Swallowed", "neck", "of the Restorer", None, H)],
    "The Last Fish": [("Dry-Scale Gauntlets", "hands", "of the Eagle", _a("mail"), Y), ("Belt of the Receding Shore", "waist", "of the Prophet", _a("leather"), H), ("Spine Like a Saw", "main_hand", "of the Champion", _w("sword_1h"), S), ("Ring Found in a Fish", "ring", "of the Owl", None, I)],
    "Bailiff Morrow, With the Big Net": [("Morrow's Big Net", "back", "of the Hunt", _a("cloth"), A), ("Bailiff's Tall Boots", "feet", "of the Champion", _a("plate"), S), ("Writ of Removal", "off_hand", "of the Invoker", _w("tome"), I), ("Knee-Worn Leggings", "legs", "of the Monkey", _a("leather"), A)],
    "The Night Porter": [("Porter's Pole-Lamp", "two_hand", "of the Physician", _w("staff"), H), ("Coat With Every Key", "chest", "of the Tiger", _a("leather"), A), ("Doorstep Sabatons", "feet", "of the Defender", _a("plate"), S), ("'We're Shut' Sign", "off_hand", "of the Defender", _w("shield"), S)],
    "Miss Pinn, Who Does the Labels": [("Miss Pinn's Longest Pin", "main_hand", "of the Sorcerer", _w("dagger"), I), ("Cuffs With No Ink on Them", "wrist", "of the Invoker", _a("cloth"), I), ("Reading Chain", "neck", "of the Prophet", None, H), ("Gloves for Handling Wings", "hands", "of the Restorer", _a("cloth"), H)],
    "The Jar That Was Left Open": [("Stopper", "ring", "of the Defender", None, S), ("Fume-Eaten Mantle", "shoulder", "of the Sorcerer", _a("cloth"), I), ("Glass-Lidded Buckler", "off_hand", "of the Eagle", _w("shield"), X), ("Mask Tied Behind", "head", "of the Monkey", _a("leather"), A)],
    "The One That Wouldn't Keep Still": [("Pin It Pulled Out Itself", "two_hand", "of the Champion", _w("sword_2h"), S), ("Wing-Dust Drape", "back", "of the Restorer", _a("cloth"), H), ("Battered Eyespot Helm", "head", "of the Eagle", _a("mail"), Y), ("Flutter Bow", "ranged", "of the Hunt", _w("bow"), A)],
    "The Astronomer Royal, Still Counting": [("Robe With the Old Sky on It", "chest", "of the Invoker", _a("cloth"), I), ("Dividers of the Royal Count", "main_hand", "of the Champion", _w("sword_1h"), S), ("The Count So Far", "ring", "of the Prophet", None, H), ("Star-Counter's Greaves", "legs", "of the Eagle", _a("plate"), X)],
    "The First Star": [("Oldest Light There Is", "ranged", "of the Invoker", _w("wand"), I), ("Crown of the First Night", "head", "of the Defender", _a("plate"), S), ("Star-Hung Leggings", "legs", "of the Hunt", _a("mail"), A), ("Cinder in a Cage", "neck", "of the Restorer", None, H)],
    "Whoever Put the Cork In": [("Bung Hammer of the Flue", "two_hand", "of the Champion", _w("mace_2h"), S), ("Draft-Proof Jerkin", "chest", "of the Tiger", _a("leather"), A), ("Muffler, Eleven Feet", "neck", "of the Prophet", None, H), ("Corker's Gauntlets", "hands", "of the Defender", _a("plate"), S)],
    "Auntie, Who's Nearly Done": [("Auntie's Best Skein", "waist", "of the Prophet", _a("cloth"), H), ("Silk So Fine You Can't See It", "legs", "of the Sorcerer", _a("cloth"), I), ("Spinneret Hook", "main_hand", "of the Monkey", _w("dagger"), A), ("Twice-Round Bracers", "wrist", "of the Hunt", _a("mail"), A)],
}
LORE = {
    CABINET: "The Astronomer Royal used to count them from down here with a glass. When they started to go he had a dome built, so that he'd have somewhere to keep the ones he could reach. Every case has a number and a name and a date, and the date's always the same day that he saved it.",
    FLUE: "It's the only hole between the Low Sky and the high one. It used to have a wind in it. Somebody put a cork in it about a hundred years ago, for the draft, and nobody's had a breath of fresh air in Lampblack since.",
    SPIN: "It hangs off the roof by one thread. The bailiffs know that it's here, and they've drawn up a list of who's to go in. Nobody's put their name on it.",
    "The Night Porter": "He's let nobody in after hours for three hundred years. It's always after hours. He's got a lamp and a very loud pair of boots, and he polishes both.",
    "Miss Pinn, Who Does the Labels": "She's got lovely writing. She does the name first, and then the number, and then the pin. She'll tell you that they don't feel it. She's never asked one.",
    "The Jar That Was Left Open": "You put them in the jar, and there's something at the bottom of it that smells of almonds, and they go to sleep. Then somebody forgot to put the lid back. It's been getting out and about.",
    "The One That Wouldn't Keep Still": "They took it for a big one. It was dark, and it was warm, and they got it into the case, and then it hatched. It's got a pin through it as long as a spear, and it's still trying to fly.",
    "The Astronomer Royal, Still Counting": "He counted the real ones, once, for a queen. Then the world broke in half, and when he looked up they'd moved. He couldn't forgive them. He walked down into the ground until he found some that stayed where they were put, and he's counted them every night since. He gets one less each time, and he starts again.",
    "The First Star": "It was the first one on the roof, and the rest of them came from it. It ought to have spun ten thousand years ago. It thought that somebody should stay and keep a light on for the little ones. He put it in the top drawer.",
    "Whoever Put the Cork In": "He doesn't say what he's called. He was cold, and there was a draft, and he had a hammer. He's sat under it ever since to see that nobody lets it out again.",
    "Auntie, Who's Nearly Done": "She's looked after all of the small ones, and she's shown them how to do the first stitch. Now it's her turn. She's got about a day to go, and she'll thank you not to joggle her.",
}
TOWN = dict(
    map=TW, inn="lsk_innkeeper", trainers={"lsk_cook": ["cooking", "fishing"], "lsk_moss": ["herbalism", "alchemy"], "lsk_glass": ["enchanting", "jewelcrafting"], "lsk_bones": ["mining"]},
    box=("mailbox_lsk_innkeeper", (106, 92), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's been painted black, and there's a lid on the slot, so that the light doesn't get out."),
    vendors={
        "lsk_innkeeper": ("Innkeeper Berta Lowbeam", "dwarf", "female", 3, "down", 44, False, ["meal_kodo_ribs", "drink_birch_wine", "hunters_brace_platter", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "Shut the door, you're letting the light out. We've eleven beds and no windows, and nobody's ever asked for one with a view. I'll bind your hearth. You'll have to feel for the bell."),
        "lsk_shop": ("Wick-Seller Fizzgrin Taper", "goblin", "male", 7, "down", 44, False, ["healing_potion_mega", "mana_potion_mega", "broadhead_arrows", "quarrel_bolts", "parchment", "vial_empty", "beast_lure"],
                     "I came down here to sell lamps to people who live in the dark. Can you imagine? Best idea I ever had! It turns out that they like it. So now I sell lids for lamps, and I'm rich, and I can't see any of it."),
        "lsk_smith": ("Tinsmith Orla Dunnock", "dwarf", "female", 8, "left", 45, True, ["whetstone", "flux_weak", "coal"],
                      "It's all by feel. You get so that you can hear if it's straight. I'll knock your dents out, and I'll not charge you for the ones that I put in."),
    },
    people={
        "lsk_chart": ("Star-Reader Anselm Ruud", "human", "male", 22, "up", "That's the Heron, and you're standing on her. That's the Kettle, on the wingtip. That one there was the Lost Button, and it's gone. It went on Thursday. I'd steered by it since I was a lad."),
        "lsk_ferry": ("Pilot Hesper Quill", "forsaken", "female", 4, "left", "You don't look at the water, and you don't look at the roof. They're the same. You pick one, and you go towards it, and if you get wet then you picked the wrong one. I like it here. Nobody can see my face."),
        "lsk_lamps": ("Lamp-Warden Osk Grimjaw", "orc", "male", 11, "up", "Lids on after supper! If you've got a lamp in your eyes then you can't see the stars, and if you can't see the stars then you're only sitting in a hole. I tell them that every night. We've all got to be looking."),
        "lsk_caver": ("Maja Kovac", "human", "female", 12, "right", "I was in the caving club at Postojna. There were nine of us, and we'd gone in on the Saturday, and we were going to be out for lunch. We've gone down four kilometres since then, looking for the way up. Do you know who won the football?"),
        "lsk_cook": ("Cook Brannoch Eelhand", "dwarf", "male", 4, "down", "It's always eel. There's eel pie, and there's eel on toast, and on a Sunday it's eel with another eel. They light up when they're cross, so you'll want to cook them while they're cross, and then you can see what you're doing."),
        "lsk_moss": ("Moss-Keeper Thessaly Wane", "night_elf", "female", 5, "left", "I came down to look at the moss. I thought that I'd stay for an afternoon. It grows best under the brightest ones, have you noticed? It's as if something up there was dripping on it."),
        "lsk_count": ("Emmet Slate, Resigned", "human", "male", 34, "right", "I was an Assistant Counter for the Company. I counted the south-west for nineteen years. I handed in my notice the night that they gave me a net. Don't tell anybody that you've seen me, or do. I don't suppose that they've counted me yet."),
        "lsk_owl": ("Owl-Keeper Vesna Horvat", "human", "female", 25, "down", "They've got no eyes, look. They've never needed them. This one's called Professor. He found the rest of my club for me, one at a time, by listening. He's still listening. There's one of us that he hasn't found."),
        "lsk_glass": ("Glass-Grinder Pell Ogden", "gnome", "male", 6, "left", "It's lenses that I do. The Company used to have all of mine, and then they wanted cases instead, with a hinge and a lock. I asked them what the lock was for. If it's a star, I said, then where's it going to go?"),
        "lsk_bones": ("Old Digby Marl", "human", "male", 60, "up", "I found the lake. I fell in it. That's sixty years ago, and I was looking for silver. You could've read a book by that roof then. I can't read, but I always thought that it'd be nice to have the choice."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"kg_dr_ayer", "tp_sigrun"}
ELSEWHERE = {
    "lsk_shaft": ("low_sky", (24, 124), ("Shaft-Warden Kragh Ironstep", "orc", "male", 7, "left", "That's four thousand feet of ladder, and I carried it down here in bits. If you're going back up, then don't stop to look. If you look down it's the same as looking up, and people let go.")),
    "lsk_luka": ("low_sky", (36, 38), ("Luka Zupan", "human", "male", 27, "left", "There's air in it. Put your hand there. It isn't much, it's like somebody breathing in their sleep. We've got a rule in the club: if there's a draft, then there's a door.")),
    "lsk_nan": ("low_sky", (130, 24), ("Widow Ashling Crewe", "human", "female", 27, "up", "That one's my husband. You can say what you like, I know what they say in town. He went over the side on the ferry, and I looked up, and there was one that I'd never seen before. I come and tell him about my day.")),
    "lsk_nix": ("low_sky", (94, 164), ("Salvager Nix Cogspill", "goblin", "female", 6, "right", "Everything ends up on the Boots! It's the current. I've had two ferries and a piano. The lake's going down, too. I put a stick in. I'm not going to say anything to anybody, because the lower it goes the more of it's mine.")),
    "lsk_tilda": ("dark_quarter", (124, 30), ("Surveyor Tilda Frost", "dwarf", "female", 10, "down", "You're standing on the bottom of the lake. It was up to here, and then it was up to there, and I've put a peg in for every year. It started going down on the same night that the first star went out. I don't care for that.")),
    "lsk_silk": ("dark_quarter", (164, 58), ("Silk-Gatherer Ionna Vale", "forsaken", "female", 9, "right", "It comes down in the night. You can hear it, if you hold your breath, and I'm very good at that. I used to sell it. I stopped. I had a piece of it on my lap, and it moved.")),
    "lsk_perrin": ("dark_quarter", (62, 152), ("Assistant Perrin Cole, Off Duty", "human", "male", 42, "left", "I'm on my break. I've been on my break since Tuesday. They told me that I'd be saving them, and there was a uniform. Then she handed me a pin, and it looked at me. They're not supposed to look at you, are they?")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {SKY: (3, 45), QUARTER: (4, 47)}
FOUND = {
    "glade": ["Somebody's been sleeping here, with their boots off, and they've drawn a chart on the rock in chalk.", "There's a ring of stones here with a candle in the middle, and it's never been lit.", "There's a cup here, set out under a drip, and it's nearly full."],
    "behind": ["It's in behind the rock, where you'd only find it by leaning on it in the dark.", "It's been put up on a ledge, and there's a black cloth over it."],
    "island": ["There's nobody's footprints here but yours.", "You can only just see the lamps of the town from this side."],
}
from tools.low_sky_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
