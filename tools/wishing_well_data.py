"""
The Sunken Queen (20-23) and the Falling Star (22-25), at the bottom of every well in Kalimdor, with the town of Ha'penny, the Dandelion and two caves. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_the_penny.py, handbuilt_home_falling_star.py and handbuilt_home_wishing_well_deeps.py, the fights are combat/encounters/wishing_well.py, the quests are
tools/wishing_well_quests.py, and the plan is docs/wishing_well_brief.md.

THE STORY. There's a town at the bottom of the wishing well, and they're the ones who've got to grant them. It's about four hundred a day, and it's mostly ponies. They've got the one rule, which is
that they don't get one themselves. A month ago a wish came down with no penny, and it's so big that nothing can get past it. It turns out to have been all of them. They'd each of them lain awake on the
same night, and thought it: 'I wish it was my turn.'
"""
from tools import handbuilt_home_the_penny as TW

KEY, PREFIX = "wishing_well", "wsh"
PENNY, STAR = "The Sunken Queen", "The Falling Star"
DANDY, BUCKET, CAKE = "The Unanswered", "The Frog's Well", "The Birthday Table"
PARENT, DEEPS = STAR, "handbuilt_home_wishing_well_deeps"
PARENTS = {BUCKET: PENNY}
OPEN = {PENNY: "handbuilt_home_the_penny", STAR: "handbuilt_home_falling_star"}
ZONE_LEVELS = {PENNY: [20, 23], STAR: [22, 25], DANDY: [23, 25], BUCKET: [20, 22], CAKE: [22, 24]}
QUEST_MAPS = {}
REWARD_START = 197


def _m(template, lo, hi, sprite, shape, school, names, where=PENNY, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Penny
    "Nearly a Pony": _m("beast_fast", 20, 22, "cs_meadow_strider", "beast", "physical", ["Neighs, Sort Of", "Pecks You", "Tries to Canter"]),
    "Wish That It'd Stop Raining": _m("elemental_caster", 20, 22, "sk_cloud_jelly", "caster", "frost", ["Rains on You", "Follows You About", "Rains on You Harder"]),
    "Wish to Be a Bit Taller": _m("humanoid_warrior", 20, 22, "tf_bolted_scarecrow", "warrior", "physical", ["Pats You on the Head", "Can't Hear You Down There", "Gets Something Off a High Shelf"]),
    "Wants His Penny Back": _m("humanoid_rogue", 21, 23, "cs_salvage_bandit", "warrior", "physical", ["It's His by Rights", "Hook on a Stick", "Turns You Upside Down"]),
    "Green on the Copper": _m("elemental_bruiser", 20, 23, "st_sap_ooze", "bruiser", "nature", ["Rubs Off on You", "Creeps", "Gets in the Cracks"]),
    "The Wish for a Million Gold": _m("elemental_bruiser", 23, 23, "rl_gilded_golem", "rare", "physical", ["One, Two, Three", "Slams Its Own Front Door", "Loses Count", "Starts Again"], mult=1.7),
    "Longshanks Grubb": _m("humanoid_rogue", 23, 23, "mar_gizlock_digger", "rare", "physical", ["Swings the Ladder Round", "Two Rungs at a Time", "Never Give Up Hope, He'll Have It", "Kicks It Away"], mult=1.7),
    # ---------------------------------------------------------------- the Falling Star
    "Said It in Anger": _m("elemental_caster", 22, 24, "cs_spark_imp", "caster", "fire", ["And Another Thing", "Slams a Door", "Didn't Mean It"], STAR),
    "Wish That Nobody Heard": _m("elemental_caster", 22, 24, "cs_cloudborn_shade", "caster", "shadow", ["Never Mind", "It Doesn't Matter", "Takes Your Warm"], STAR),
    "Spark Off the Tail": _m("elemental_bruiser", 22, 24, "sk_falling_star", "bruiser", "fire", ["Whoosh", "Lands on You", "Bounces"], STAR),
    "Moth, Following a Star": _m("beast_fast", 22, 24, "cs_lantern_moth", "beast", "nature", ["Flutters", "Round and Round Your Head", "Bumps Into Your Lamp"], STAR),
    "Hired to Fetch It Back": _m("humanoid_warrior", 23, 25, "bandit_human_3", "warrior", "physical", ["Sign Here", "In the Sack", "Terms and Conditions"], STAR),
    "The Wish That Everybody'd Be Quiet": _m("humanoid_warrior", 25, 25, "ob_silence_keeper", "rare", "shadow", ["Shush", "Not Another Word", "Iron Glove Over Your Mouth", "Ten Minutes"], STAR, 1.7),
    "The First Star Tonight": _m("elemental_caster", 25, 25, "um_sun_that_came_through", "rare", "fire", ["I See It", "I Wish I May", "I Wish I Might", "Only the One Tonight"], STAR, 1.7),
    # ---------------------------------------------------------------- the Dandelion
    "Lamp-Moth": _m("beast_fast", 23, 24, "cs_wither_moth", "beast", "nature", ["Flaps in Your Face", "Burning Wings", "There's Always More"], DANDY),
    "Dust of an Old Wish": _m("beast_large", 23, 24, "cs_fallen_starlight", "beast", "physical", ["Gets in Your Eyes", "Settles on You", "Remembers What It Was"], DANDY),
    "Half a Wish": _m("elemental_caster", 23, 25, "sk_fading_wisp", "caster", "arcane", ["I Wish That", "If Only", "Oh, Never Mind"], DANDY),
    "Second Thought": _m("elemental_caster", 24, 25, "cs_hollow_shade", "caster", "shadow", ["Are You Sure", "What If It Works", "Pulls You Back"], DANDY),
    "Wish That Wants to Go": _m("elemental_bruiser", 24, 25, "cs_star_wisp", "bruiser", "nature", ["Tugs", "Pulls Harder", "Lets Go of You"], DANDY),
    "The Pony That Got Too Big": _m("beast_large", 23, 23, "ps_woolly_mammoth", "boss", "physical", ["Wants His Oats", "Sits in the Flower Bed", "Nuzzles"], DANDY, 2.4),
    "The Small Print": _m("humanoid_caster", 24, 24, "cv_demon_clerk", "boss", "shadow", ["Subject to Availability", "See Overleaf", "You Did Sign It"], DANDY, 2.4),
    "The Wish to Be Left Alone": _m("elemental_bruiser", 24, 24, "um_hollow_chest", "boss", "physical", ["Pulls the Covers Up", "Go Away", "And Shut the Door"], DANDY, 2.4),
    "The Wish With No Penny": _m("elemental_caster", 25, 25, "md_boss_moondream", "boss", "arcane", ["Whose Are You", "Holds Its Breath", "Everybody's Voice at Once"], DANDY, 2.6),
    "The Last Breath Somebody Wished On": _m("elemental_caster", 25, 25, "cv_last_wind", "boss", "nature", ["Cold on Your Neck", "Draws In", "Goes Out Slowly"], DANDY, 2.6),
    # ---------------------------------------------------------------- the caves
    "Tadpole With Prospects": _m("beast_fast", 20, 21, "mar_mire_toad", "beast", "physical", ["Is Going to Be a Duke", "Has Nearly Got Legs", "Demands a Bow"], BUCKET),
    "Rust on the Hoop": _m("elemental_bruiser", 20, 22, "ooze_acid_1", "bruiser", "nature", ["Flakes on You", "Bites a Bit Off", "Orange All Over Your Boots"], BUCKET),
    "The Frog, Not a Prince": _m("beast_large", 22, 22, "toad_giant", "boss", "physical", ["Puckers Up", "On One Knee", "Bows Very Low"], BUCKET, 2.3),
    "Crumb, Getting Ideas": _m("elemental_bruiser", 22, 23, "st_pumice_golem", "bruiser", "physical", ["Gets Everywhere", "Down Your Collar", "Rolls Off the Table"], CAKE),
    "Candle, Sulking": _m("elemental_caster", 22, 24, "er_ward_lamp", "caster", "fire", ["Smokes at You", "Drips", "Wasn't Ready"], CAKE),
    "The Candle That Won't Go Out": _m("humanoid_caster", 24, 24, "di_flamekeeper", "boss", "fire", ["Goes Right Down", "Comes Back Up", "Missed One"], CAKE, 2.3),
}
HEAVY = {"The Pony That Got Too Big": "Thinks He's a Lap Dog", "The Small Print": "Clause Nineteen", "The Wish to Be Left Alone": "Slams the Lid", "The Wish With No Penny": "Comes Down on You", "The Last Breath Somebody Wished On": "Lets It All Go", "The Frog, Not a Prince": "Leaps to His Conclusion", "The Candle That Won't Go Out": "Happy Birthday to Him"}
HEROIC_ONLY = ("The Last Breath Somebody Wished On",)
TABLES = {
    PENNY: {"open_zone": {"Nearly a Pony": 4, "Wish That It'd Stop Raining": 3, "Green on the Copper": 2}, "subzones": {
        "Ha'penny": None, "Under the Rope": {"Nearly a Pony": 6, "Wish That It'd Stop Raining": 3}, "Her Crown": {"Green on the Copper": 5, "Nearly a Pony": 3, "The Wish for a Million Gold": 0}, "The Penny Shore": {"Green on the Copper": 6, "Wish That It'd Stop Raining": 2},
        "Her Nose": {"Nearly a Pony": 6, "Green on the Copper": 3}, "The Date": {"Wants His Penny Back": 8, "Green on the Copper": 2, "Longshanks Grubb": 0}, "Her Good Name": {"Wish to Be a Bit Taller": 6, "Wish That It'd Stop Raining": 5}}},
    STAR: {"open_zone": {"Moth, Following a Star": 4, "Wish That Nobody Heard": 3}, "subzones": {
        "Last Resort": None, "The Near Point": {"Moth, Following a Star": 6, "Wish That Nobody Heard": 3}, "The Star": {"Moth, Following a Star": 5, "Wish That Nobody Heard": 4}, "The High Tail": {"Spark Off the Tail": 6, "Said It in Anger": 5, "The First Star Tonight": 0},
        "The Middle Tail": {"Wish That Nobody Heard": 6, "Said It in Anger": 4, "The Wish That Everybody'd Be Quiet": 0}, "The Low Tail": {"Hired to Fetch It Back": 7, "Spark Off the Tail": 2}, "The Far End": {"Spark Off the Tail": 4, "Moth, Following a Star": 4}}},
}
_N = {"ore_tin": 3, "ore_silver": 4, "ore_iron": 2, "herb_liferoot": 5, "herb_bruiseweed": 3, "herb_wild_steelbloom": 2, "wood_goldenleaf_tree": 3}
NODES = {"sunken_queen": {"slots": 24, "active_percent": 0.45, "table": _N}, "falling_star": {"slots": 20, "active_percent": 0.45, "table": {**_N, "ore_iron": 4, "ore_gold": 1}}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Wish for a Million Gold": [("Front Door of the Big House", "chest", "of the Defender", _a("plate"), S), ("Brick With Money In It", "main_hand", "of the Champion", _w("mace_1h"), S), ("Money Belt, Bulging", "waist", "of the Monkey", _a("leather"), A), ("Gold Piece in the Middle", "ring", "of the Invoker", None, I)],
    "Longshanks Grubb": [("Bottom Rung", "two_hand", "of the Hunt", _w("polearm"), A), ("Boots for Going Up Things", "feet", "of the Tiger", _a("leather"), A), ("Grubb's Wide Hat", "head", "of the Eagle", _a("mail"), Y), ("Hope in a Bottle, Stoppered", "neck", "of the Restorer", None, H)],
    "The Wish That Everybody'd Be Quiet": [("Iron Gloves of the Wet Weekend", "hands", "of the Champion", _a("plate"), S), ("Hood That Shuts It Out", "head", "of the Sorcerer", _a("cloth"), I), ("Shush, Two-Handed", "two_hand", "of the Defender", _w("mace_2h"), S), ("Ten Minutes to Yourself", "ring", "of the Prophet", None, H)],
    "The First Star Tonight": [("First One Out Tonight", "ranged", "of the Sorcerer", _w("wand"), I), ("Evening Shawl of the First One Out", "back", "of the Restorer", _a("cloth"), H), ("Star-Lit Hauberk", "chest", "of the Hunt", _a("mail"), A), ("Seen It First", "neck", "of the Champion", None, S)],
    "The Pony That Got Too Big": [("Very Big Pink Ribbon", "waist", "of the Prophet", _a("cloth"), H), ("Tusk, Never Asked For", "main_hand", "of the Champion", _w("sword_1h"), S), ("Woolly Shoulders", "shoulder", "of the Tiger", _a("leather"), A), ("Garden Gate Greaves", "legs", "of the Champion", _a("plate"), S)],
    "The Small Print": [("Clause Nineteen, Rolled Up Tight", "main_hand", "of the Invoker", _w("dagger"), I), ("Robe of Subject to Change", "chest", "of the Sorcerer", _a("cloth"), I), ("Clerk's Sharp Cuffs", "wrist", "of the Monkey", _a("mail"), A), ("Ink-Black Leggings", "legs", "of the Tiger", _a("leather"), A)],
    "The Wish to Be Left Alone": [("Lid, From the Inside", "off_hand", "of the Defender", _w("shield"), S), ("Covers, Pulled Up", "back", "of the Prophet", _a("cloth"), H), ("Do Not Disturb", "head", "of the Champion", _a("plate"), S), ("Bolt Off the Bedroom Door", "main_hand", "of the Hunt", _w("mace_1h"), A)],
    "The Wish With No Penny": [("Whose Turn It Is", "two_hand", "of the Restorer", _w("staff"), H), ("Four Hundred People's Breastplate", "chest", "of the Champion", _a("plate"), S), ("Mantle of Nobody in Particular", "shoulder", "of the Eagle", _a("mail"), Y), ("Bow That Never Let Go", "ranged", "of the Hunt", _w("bow"), A)],
    "The Last Breath Somebody Wished On": [("One Long Puff", "two_hand", "of the Sorcerer", _w("staff"), I), ("Cheeks, Filled", "head", "of the Tiger", _a("leather"), A), ("Slippers of Seven O'Clock", "feet", "of the Prophet", _a("cloth"), H), ("Stalk-Green Greaves", "legs", "of the Defender", _a("plate"), S)],
    "The Frog, Not a Prince": [("Coronet of the Bucket", "head", "of the Restorer", _a("cloth"), H), ("Webbed Gauntlets", "hands", "of the Hunt", _a("mail"), A), ("Royal Lily Pad", "off_hand", "of the Eagle", _w("shield"), X), ("Ring for Whoever Kisses Him", "ring", "of the Monkey", None, A)],
    "The Candle That Won't Go Out": [("Hundred-Year Wick", "ranged", "of the Invoker", _w("wand"), I), ("Icing-Stiff Boots", "feet", "of the Champion", _a("plate"), S), ("Cake Knife, Used Once", "main_hand", "of the Tiger", _w("dagger"), A), ("Sash That Says It's Your Birthday", "waist", "of the Prophet", _a("cloth"), H)],
}
LORE = {
    DANDY: "There are some wishes that can't be granted, and it isn't anybody's fault. They won't throw them away. They built a hall up here, at the top of the star, and they light a lamp for each one, and somebody comes round and reads them out, once a year. It's been empty of people for years. It isn't empty now.",
    BUCKET: "Everything that gets granted goes back up in this. It's been coming up crooked since Tuesday, and a man in Taurajo leaned over and looked down the well, and something looked up at him and asked if he was a princess.",
    CAKE: "He took a great big breath, and he got four of them. If you leave one then it doesn't count. It's been waiting on the end of a star for a hundred years for somebody to come and finish it off.",
    "The Pony That Got Too Big": "She'd asked for a pony, and she was four, and they couldn't find one. They sent what they'd got. He was very small when he set out. They had to fetch him back in the end, through the roof, and they built him a stable here, and he's never understood what he did.",
    "The Small Print": "It got into a wish for a long life. It was only one line, and nobody read it out, and the man's still alive, if you can call it that. They took it out of the world and locked it up here. It's got hold of a pen.",
    "The Wish to Be Left Alone": "Everybody's made this one. They've mostly changed their minds by supper. This is the one that didn't. It got exactly what it asked for, and it's got the lid down, and it's been listening for somebody's feet on the stairs ever since.",
    "The Wish With No Penny": "Four hundred people lay awake on the one night, and they thought the same thing, and not one of them would have dreamed of saying so. It doesn't know whose it is. It's been round and asked, and they all looked at their shoes.",
    "The Last Breath Somebody Wished On": "He'd saved it up. He wished with the very last of it, and it was for somebody else, and it came up here too late to be any good to her. It's gone round and round this room ever since. It's trying to get back in.",
    "The Frog, Not a Prince": "He wished that he was a prince, and they wrote back and said no. He's had some cards printed. He's got a very good speaking voice, and he'll tell you all about the palace, if you'll just come a little bit closer.",
    "The Candle That Won't Go Out": "There were five of them, and he's the one in the middle. He saw the others go, and he ducked. He's been burning in there for a hundred years, and he thinks that he's won, and he can't think why nobody's cheering.",
}
TOWN = dict(
    map=TW, inn="wsh_innkeeper", trainers={"wsh_cook": ["cooking"], "wsh_clerk": ["inscription"], "wsh_sorter": ["mining", "jewelcrafting"]},
    box=("mailbox_wsh_innkeeper", (109, 98), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. There's a sign on it that says 'LETTERS ONLY, NO WISHES'. Somebody's put a wish in it. You can hear it knocking."),
    vendors={
        "wsh_innkeeper": ("Innkeeper Silas Crown", "human", "male", 5, "down", 22, False, ["meal_river_fish", "drink_spring_flask", "spiced_wine", "mushroom_broth", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                          "It's the Heads and Tails, and you can have a room on either. The one side's got the view. I can bind your hearth here, if you'd like. It's a long way down, but you'll find that you always know the way."),
        "wsh_shop": ("Haggle Tenpence", "goblin", "male", 10, "down", 22, False, ["healing_potion_greater", "mana_potion_greater", "clasped_traveling_bag", "buckled_saddlebag", "beast_lure", "parchment", "vial_empty"],
                     "Is that real money? You don't know what it's like. I've got a town with nine thousand years of small change in it, and every one of them says that it's *spoken for*. You could buy something. You could buy a hat."),
        "wsh_smith": ("Minter Gruff Stampwell", "dwarf", "male", 2, "left", 22, True, ["whetstone", "flux_weak", "coal"],
                      "Copper's an honest metal. It goes green when it's wet, and it goes brown when it's loved. I can fix that strap for you. I can put a queen on it, too, if you'd like one. I've had a good deal of practice at the queen."),
    },
    people={
        "wsh_warden": ("Wishwarden Philippa Groat", "human", "female", 39, "down", "Mind the ponies. You're not a wish, are you? You've got too much mud on you. I've had four hundred and six this morning, and I've nowhere to put them, and somebody's wished for snow, and it's in my office."),
        "wsh_clerk": ("Bertram Tuppen, Small Wishes", "human", "male", 24, "right", "I had one yesterday from a man who wished that his toast would land the right way up. You don't get many like that. I've done him the whole week. I like to think of his face on about the Wednesday."),
        "wsh_sorter": ("Wilmot Groatsby, Sorter", "gnome", "male", 1, "left", "Is it about money, or love, or weather, or hair? If it's hair then it goes in the big bin. You'd be amazed. There's kings in there."),
        "wsh_young": ("Posy Threepenny", "human", "female", 46, "up", "It's only my first year! I did one all by myself last week. It was a lady who wished that she could find her glasses. They were on her head. I just made her sneeze. I was so happy that I cried on the form."),
        "wsh_cook": ("Flora Florin, Cakes", "human", "female", 48, "left", "It's for a boy who's four, and it's for a lady who's a hundred, and this one's for a dog. I don't ask. You can lick that spoon, if nobody's looking. I'm always looking, but you go on."),
        "wsh_small": ("Mr. Crumb, Ponies", "human", "male", 30, "right", "They want a white one, or they want a black one, or they want one that can fly. I had a lad once who wanted one that'd listen. I kept that one back for a week, so as to get him right."),
        "wsh_bell": ("Dot Shilling, Listener", "goblin", "female", 4, "down", "Hush, did you hear that? It's a farthing. It's somebody in Desolace. He's holding on to it. He's still holding on to it. Go on, love, let go. There, I've got one!"),
        "wsh_no": ("Auntie No", "human", "female", 55, "left", "Yes, I know what they call me. I've got it on a mug. Somebody's got to write back and say so, and it might as well be somebody who can spell. Have you wiped your feet? That's a no as well."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"wsh_keeper", "wsh_nurse"}
ELSEWHERE = {
    "wsh_rope": ("sunken_queen", (115, 187), ("Jem Tackle on the Rope", "human", "male", 25, "left", "You came down lovely. They mostly scream. That blue bit up there's the sky, and it's about as big as a sixpence. When it goes dark, that's not the night. It's only somebody leaning over.")),
    "wsh_nose": ("sunken_queen", (74, 100), ("Ada Buff, Noses", "human", "female", 52, "left", "It's for luck. They all give it a rub on the way past, and it's gone a different color from the rest of her. I've got a special cloth. She's ticklish. You'd not think it, but you do it right there, and the whole ground goes.")),
    "wsh_date": ("sunken_queen", (60, 162), ("Professor Numis Tolland", "human", "male", 20, "down", "Do you see that? That's either a nought, or it's a six that's had a very hard life. I've written two papers on it. The second one was to say that I was sorry about the first.")),
    "wsh_crown": ("sunken_queen", (118, 66), ("Linus Broom, Crown-Sweeper", "human", "male", 34, "right", "I do the five points, and by the time I've done the last one, the first one's all over gold again. My wife asks me what I've done all day. I say, 'I've been sweeping up money.' It's stopped being funny.")),
    "wsh_letters": ("sunken_queen", (172, 104), ("Mabel Serif, Letters", "human", "female", 23, "right", "I've done from that 'M' to that 'G', and it's taken me nine years. You mustn't hurry an 'S'. You've got to breathe out all of the way round it. Mind where you're standing. You're on the comma.")),
    "wsh_keeper": ("falling_star", (73, 148), ("Keeper Josiah Lull", "human", "male", 44, "down", "You've come in at a good bit. The bear's just got home. Sit down there, and don't mind if one of them gets in your lap. They're only what didn't happen. They're no trouble at all.")),
    "wsh_nurse": ("falling_star", (82, 150), ("Nurse Harriet Balm", "human", "female", 21, "left", "There, now. 'I wish I'd said goodbye.' That's what it is, isn't it? There, you've got some color in you already. Oh, hello. I didn't see you there. You're not one of mine, are you? You've got a bit of a look.")),
    "wsh_sorry": ("falling_star", (150, 121), ("Dominic Sorrel", "human", "male", 31, "right", "I'm not one of them. I've put the sack down, look. I just need a minute. It's a long way to come for a penny.")),
    "wsh_astro": ("falling_star", (112, 74), ("Dr. Kwabena Asante", "human", "male", 26, "left", "It's a chondrite. It's nickel, and it's iron, and it's got a light in it, and it hums when you're sad. I'm writing that down exactly as I see it. I've been doing this for twenty years, and I've got no box to put that in.")),
    "wsh_cake": ("falling_star", (196, 112), ("Enid Plum, Cake-Watcher", "human", "female", 56, "right", "I'm only stopping until it's finished. I said that to my husband. It's a sponge, and it's got jam in it, and I've known it for forty years. You feel that you'd like to see a thing through.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {PENNY: (4, 22), STAR: (4, 24)}
FOUND = {
    "glade": ["The moss has grown over something flat and round. It's a penny. It's just an ordinary one, and somebody's put it down very carefully, heads up.", "There's a ring of small footprints here, and they go round, and round, and then there's a mark where somebody fell over laughing.", "Somebody's laid a picnic out for two, and there's a card that says 'In case'."],
    "behind": ["It's been tucked in behind, where you'd put a present until the day.", "It's got a label on it, and it says 'Do Not Open Until'. The rest of it's got wet."],
    "island": ["You can hear every plink from here. It's like standing under a very slow rain.", "Nobody comes out this far. There's a chair, and there's a blanket on it, and there's a good view of nothing at all."],
}
from tools.wishing_well_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
