"""
Kongsfall (60, step 4), the last of the island's countries (docs/thunvald_plan.md, docs/kongsfall_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_kongsfall.py and handbuilt_home_kongsfall_deeps.py, the fights are combat/encounters/kongsfall.py and the quests are tools/kongsfall_quests.py.

THE STORY. There's a gold crown as wide as a country, and it's got nothing over it but the stars. Forty-four thousand people are standing in a line on it. They've all come to ask the old kings something,
and nobody's been let in for eight hundred years, and the first of them has forgotten what the question was.
"""
from tools import handbuilt_home_kongsfall as TW

KEY, PREFIX = "kongsfall", "kon"
LAND = "Kongsfall"
AUD, GOLD, SKY = TW.AUDIENCE, TW.GOLD, TW.NOROCK
PARENT, DEEPS = LAND, "handbuilt_home_kongsfall_deeps"
OPEN = {LAND: "handbuilt_home_kongsfall"}
ZONE_LEVELS = {LAND: [60, 60], AUD: [60, 60], GOLD: [60, 60], SKY: [60, 60]}
QUEST_MAPS = {"sotviken": ("tools.handbuilt_home_sotviken", "START", None), "the_eighteen_thrones": (None, None, ("Kongsfall", "The Eighteen Thrones")),
              "the_eighteen_thrones:_the_lit_thrones": (None, None, ("Kongsfall", "The Eighteen Thrones: The Lit Thrones")), "the_eighteen_thrones:_the_last_throne": (None, None, ("Kongsfall", "The Eighteen Thrones: The Last Throne"))}
REWARD_START = 460
LIFT, QUEST_LIFT = 25, 22            # rares and bosses 85, quests 83 and 84


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


OSTIAR, PETITION, REGENT, NIMBARA, AUDRIC, DRAGON, SHELL, NOCT = "Ostiar of the Hundred Keys", "Every Petition Ever Sent", "The Regent on Her Strings", "Nimbara, Keeper of the Coats", "Prince Audric, Next in Line", "Astravane, Who Came to the Light", "Hollowshell, Who Wears a Crown", "Noctiluca, the Night That Swims"
ROSTER = {
    "Hollow Sentry": _m("humanoid_warrior", "th_hollow_sentry", "warrior", "physical", ["Long Gold Halberd", "About-Face", "Nobody Behind the Visor"]),
    "Court Herald": _m("humanoid_caster", "th_court_herald", "caster", "arcane", ["Brazen Fanfare", "Reads It Out at You", "Points to the Rules"]),
    "Moonlit Hound": _m("beast_fast", "th_moon_hound", "beast", "arcane", ["Silver Bite", "Passes Through You Cold", "Bays at the Doors"]),
    "Drifting Nightbell": _m("elemental_caster", "th_nightbell", "caster", "arcane", ["Trailing Sting", "Gropes for You", "Cold Starlight"]),
    "Gilt Crab": _m("beast_large", "th_gilt_crab", "beast", "physical", ["Peeling Claw", "Gold-Plated Shove", "Sidles Up"]),
    "Crown Beetle": _m("beast_large", "th_crown_beetle", "beast", "physical", ["Horned Toss", "Rolls It Over Your Foot", "Clacks Its Wings"]),
    "Black-Glass Raven": _m("beast_fast", "th_glass_raven", "beast", "physical", ["Splintered Beak", "Shower of Glass", "Looks at You Sideways"]),
    "Perihel, the Comet Hound": _m("beast_fast", "th_rare_comethound", "rare", "fire", ["Burning Lunge", "Once Round the World", "Tail of Sparks", "Never Learned to Stop"], mult=1.9),
    "Vitrine, Queen of Black Glass": _m("beast_fast", "th_rare_glassqueen", "rare", "arcane", ["Mirror-Bright Talons", "Breaks What She Sees", "White-Edged Wing", "Walks Up and Down"], mult=1.9),
    "The Sentry Nobody Relieved": _m("humanoid_warrior", "th_rare_lastsentry", "rare", "physical", ["Eight Hundred Years on Watch", "Light Through the Crack", "Holds Up One Hand", "You Aren't on the List"], mult=2.0),
    # ---------------------------------------------------------------- the Long Audience
    "Under-Usher": _m("humanoid_caster", "th_under_usher", "caster", "shadow", ["Takes You by the Elbow", "Cold Little Cough", "Hasn't Got You Down Here"], AUD),
    "Gilded Halberd": _m("humanoid_warrior", "th_gilded_halberd", "warrior", "physical", ["Stately Chop", "Crosses Halberds", "Heavy With Gold"], AUD),
    "Loose Petition": _m("elemental_caster", "th_loose_petition", "caster", "arcane", ["Thousand Paper Cuts", "Flaps About Your Ears", "Reads Itself Aloud"], AUD),
    "Candle on the Stairs": _m("elemental_caster", "th_stair_candle", "caster", "fire", ["Spat Wax", "Gutters and Flares", "Drips Down Your Collar"], AUD),
    "Hung-Up Hailstorm": _m("elemental_bruiser", "th_hung_hail", "warrior", "frost", ["Hailstone Fists", "Swings on Its Hook", "Homesick Howl"], AUD),
    OSTIAR: _m("humanoid_warrior", "th_boss_usher", "boss", "physical", ["Key-Ring Sweep", "Kindly Step Back", "Turns the Lock"], AUD, 2.6),
    PETITION: _m("elemental_bruiser", "th_boss_petitions", "boss", "physical", ["Sealed Fist", "Buried in Paper", "Nobody Ever Read This"], AUD, 2.7),
    REGENT: _m("humanoid_warrior", "th_boss_regent", "boss", "physical", ["Bladed Sleeve", "Jerks to Her Feet", "Painted Smile"], AUD, 2.7),
    NIMBARA: _m("elemental_caster", "th_boss_coats", "boss", "physical", ["Damp Woolen Cuff", "Shakes Out the Snow", "Have You Got Your Stub"], AUD, 2.7),
    AUDRIC: _m("humanoid_warrior", "th_boss_nextinline", "boss", "physical", ["Scepter of the Heir", "Outgrown Velvet", "Eight Hundred Years of Practice"], AUD, 2.9),
    DRAGON: _m("elemental_caster", "th_boss_stardragon", "boss", "arcane", ["Gold-Clawed Rake", "Coils Round the Light", "Mane of White Fire"], AUD, 2.8),
    # ---------------------------------------------------------------- the caves
    "Gold Grub": _m("beast_large", "th_gold_grub", "beast", "physical", ["Soft Gold Slam", "Chews Through the Wall", "Rolls On Top of You"], GOLD),
    SHELL: _m("beast_large", "th_boss_hollowshell", "boss", "physical", ["Claw as Wide as Your Chest", "Pulls In Its Eyes", "Scrapes Its Crown Along the Roof"], GOLD, 2.4),
    "Starfry": _m("elemental_caster", "th_starfry", "caster", "arcane", ["Bright Little Nip", "Darts Through You", "Glitters"], SKY),
    NOCT: _m("elemental_caster", "th_boss_noctiluca", "boss", "arcane", ["Ten Thousand Threads", "Puts Out the Stars", "Slow Dark Pulse"], SKY, 2.4),
}
HEAVY = {OSTIAR: "Slams the Great Door", PETITION: "The Whole of the Pile", REGENT: "Every String at Once", NIMBARA: "Out Into the Weather", AUDRIC: "After Me", DRAGON: "Eats the Lamplight", SHELL: "Coronation", NOCT: "Goes Quite Dark"}
HEROIC_ONLY = (DRAGON,)
TABLES = {
    LAND: {"open_zone": {"Moonlit Hound": 3, "Crown Beetle": 3, "Black-Glass Raven": 3, "Drifting Nightbell": 2}, "subzones": {
        "The Waiting": None, "The Fourth Chain": {"Drifting Nightbell": 4, "Black-Glass Raven": 4}, "The High Steps": {"Moonlit Hound": 6, "Court Herald": 3}, "The Barley Point": {"Black-Glass Raven": 7, "Crown Beetle": 2}, "The Fjord Point": {"Drifting Nightbell": 6, "Gilt Crab": 3}, "The Snow Point": {"Moonlit Hound": 7, "Drifting Nightbell": 1, "Perihel, the Comet Hound": 0},
        "The Wood Point": {"Crown Beetle": 7, "Black-Glass Raven": 2}, "The Fire Point": {"Court Herald": 6, "Hollow Sentry": 2}, "The Bare Point": {"Hollow Sentry": 6, "Drifting Nightbell": 2}, "The Long Band": {"Gilt Crab": 5, "Court Herald": 4, "Crown Beetle": 3, "Vitrine, Queen of Black Glass": 0}, "The Broken Side": {"Hollow Sentry": 7, "Black-Glass Raven": 2, "The Sentry Nobody Relieved": 0}}},
}
_N = {"herb_dreamfoil": 3, "herb_golden_sansam": 3, "herb_mountain_silversage": 4, "ore_thorium": 6}
NODES = {"kongsfall": {"slots": 34, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Perihel, the Comet Hound": [("Perihel's Collar", "neck", "of the Tiger", None, A), ("Comet-Tail Cloak", "back", "of the Sorcerer", _a("cloth"), I), ("Boots of the Long Way Round", "feet", "of the Tiger", _a("leather"), A), ("Hound-Tooth Falchion", "main_hand", "of the Champion", _w("sword_1h"), S)],
    "Vitrine, Queen of Black Glass": [("Vitrine's Talon", "main_hand", "of the Monkey", _w("dagger"), A), ("Mantle of Black Glass", "shoulder", "of the Hunt", _a("mail"), Y), ("Looking-Glass That Shows Nobody", "off_hand", "of the Sorcerer", None, I), ("White-Edged Pinion", "ranged", "of the Tiger", _w("bow"), A)],
    "The Sentry Nobody Relieved": [("Halberd of the Missing Wall", "two_hand", "of the Berserker", _w("polearm"), S), ("Breastplate With the Light Let In", "chest", "of the Defender", _a("plate"), S), ("Gauntlet Still Held Up", "hands", "of the Champion", _a("plate"), S), ("Last Name on the List", "ring", "of the Eagle", None, X)],
    OSTIAR: [("Ring of the Hundredth Key", "ring", "of the Tiger", None, A), ("Ostiar's White Gloves", "hands", "of the Invoker", _a("cloth"), I), ("Door-Warden's Tailcoat", "chest", "of the Tiger", _a("leather"), A), ("Latch-Lifter", "main_hand", "of the Tiger", _w("dagger"), A)],
    PETITION: [("Staff of the Unread Letter", "two_hand", "of the Invoker", _w("staff"), I), ("Red-Ribbon Girdle", "waist", "of the Prophet", _a("cloth"), H), ("Greaves of Sealing Wax", "legs", "of the Defender", _a("plate"), S), ("Parchment Pauldrons", "shoulder", "of the Restorer", _a("leather"), H)],
    REGENT: [("Marionette's Edge", "main_hand", "of the Champion", _w("sword_1h"), S), ("Painted Porcelain Mask", "head", "of the Invoker", _a("cloth"), I), ("Cuffs With the Strings Cut", "wrist", "of the Tiger", _a("leather"), A), ("Brocade of the Empty Chair", "chest", "of the Hunt", _a("mail"), Y)],
    NIMBARA: [("Thunderhead With a Velvet Collar", "back", "of the Hunt", _a("cloth"), Y), ("Fog, Folded Twice", "shoulder", "of the Prophet", _a("cloth"), H), ("Snow-Lined Treads", "feet", "of the Champion", _a("plate"), S), ("Cudgel Off the Eighteenth Hook", "main_hand", "of the Restorer", _w("mace_1h"), H)],
    AUDRIC: [("Audric's Practice Scepter", "main_hand", "of the Invoker", _w("mace_1h"), I), ("Greatsword He Was Promised", "two_hand", "of the Berserker", _w("sword_2h"), S), ("Crown Three Sizes Too Small", "head", "of the Champion", _a("plate"), S), ("Breeches of the Eldest Son", "legs", "of the Tiger", _a("leather"), A)],
    DRAGON: [("Astravane's Star-Claw", "main_hand", "of the Tiger", _w("fist_weapon"), A), ("Coil of Midnight Scale", "chest", "of the Hunt", _a("mail"), Y), ("Pearl She Was Chasing", "neck", "of the Sorcerer", None, I), ("Wand of the Swallowed Lamp", "ranged", "of the Prophet", _w("wand"), H)],
    SHELL: [("Hollowshell's Spare Crown", "head", "of the Defender", _a("plate"), S), ("Bulwark of the Gilded Tenant", "off_hand", "of the Defender", _w("shield"), S), ("Filing-Dusted Belt", "waist", "of the Hunt", _a("mail"), Y), ("Pincer-Hafted Axe", "main_hand", "of the Champion", _w("axe_1h"), S)],
    NOCT: [("Gown of Ten Thousand Threads", "chest", "of the Restorer", _a("cloth"), H), ("Noctiluca's Veil", "head", "of the Sorcerer", _a("cloth"), I), ("Slippers That Leave Light", "feet", "of the Prophet", _a("cloth"), H), ("Band of the Dark Between Stars", "ring", "of the Invoker", None, I)],
}
LORE = {
    AUD: "It was built so that anybody could walk in. There's a carpet a quarter of a mile long, and there are nine thousand chairs, and they put a door on it that a child could push. The kings went through to the back and took hold of the chain, and they said that they'd be hearing people in the afternoons. It's been locked since the first evening. All of the staff are still there, and the floor's done twice a day, and they're ready for you, as soon as somebody says that you may come in.",
    GOLD: "The crown isn't solid. It never could've been, there isn't that much gold in the world. It's a skin, with a good deal of nothing behind it. It's warm in there, and it's soft, and it's exactly the sort of place that you'd look for if you'd just grown out of your shell.",
    SKY: "There's a doorway in a gold wall, and on the other side of it there's the sky. Seluna says that it's older than the crown, and that somebody only happened to build round it. If you stand at the very end and look back then you can see that the bright bits make a picture. Nobody's agreed about what it's of.",
    OSTIAR: "He's got a hundred keys, and he knows every one of them by its weight. He was told to see that nobody disturbed Their Majesties. Nobody told him for how long. He's a very good usher. He's shown out dukes, and he's shown out a dragon, and he'll show you out as well, and he'll do it so beautifully that you'll be halfway down the steps before you know that you're bleeding.",
    PETITION: "They went in at the slot, one at a time, for eight hundred years, and they went into a room with no door in it. Every one of them was the most important thing that somebody had ever written. You can't put that much asking in one place and not have it stand up in the end. It doesn't want to hurt you. It wants you to *read* it, all of it, right now.",
    REGENT: "There's nobody in there. She's porcelain down to the shoulders, and after that she's a coat stand. He made her in the first hundred years, so that the staff would have someone to bow to. He did all of the voices. After a time he stopped having to pull the strings, and he didn't ask her why.",
    NIMBARA: "She took eighteen coats from eighteen kings, and she gave each of them a stub, and she's looked after those coats as if they were her own children. She's got the snow on, to keep it aired. She's got the thunder on over that. She knows quite well that nobody's coming back for them. But she'll need to see the stub, dear. If she lets one go without the stub then where would it end?",
    AUDRIC: "His father turned round at the door, and he said, 'Wait there. I shan't be long.' He was nineteen, and he'd got a new jacket on for the occasion. He's still got it on. He's practiced what he'll say when he's king, and he's practiced the walk. It's his turn next. It's been his turn for longer than there've been people in the line. If you'd like to see them, then you can get behind him.",
    DRAGON: "She lives a good way off, between two stars that haven't got names. There was a light in a window, and she'd never seen one before, and she came to look at it, and it took her four hundred years. She only wants to hold it. She's as long as a street, and she's very gentle with it, and she hasn't noticed that there's anybody standing there.",
    SHELL: "It was no bigger than a thumbnail when it backed into the thing. It must have rattled about in there like a pea. It's been growing to fit for eight hundred years, and it's had nothing but gold to eat, and it's quite a tight squeeze now. It's the only king on Kongsfall who's ever answered the door.",
    NOCT: "You won't see her. You'll see the stars go out, one after another, from the left to the right, and then you'll see them come back on. There are ten thousand threads hanging down from her, and every one of them can feel you breathe. She's only counting her children. She does it every night, and she's never got the same number twice.",
}
TOWN = dict(
    map=TW, inn="kon_innkeeper", trainers={"kon_tailor": ["tailoring", "enchanting"]},
    box=("mailbox_kon_innkeeper", (130, 230), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox, and there's a line for it. It isn't a long one. Somebody's painted a gold strip on the ground, about a yard of it, and there's a man standing on the end who says that he isn't posting anything, he just likes it."),
    vendors={
        "kon_innkeeper": ("Hortensia Second-Helping", "human", "female", None, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "You'll be hungry. Don't tell me you aren't, I've been doing this for forty years, and I've never met anybody who'd come all the way up here and *eaten*. There's a bowl. There's a bench. You needn't talk, if you don't feel like it. They mostly do, by about the second helping."),
        "kon_shop": ("Razza Goodplace", "goblin", "female", None, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "Welcome, welcome, get a load of this! I got potions, I got arrows, I got stuff to do with your *hands*. You're looking at forty-four thousand people who got nothing to do till Tuesday, pal. It's a gold mine. I mean it's an actual gold mine, you're standing on it, but don't touch that, the dwarf gets sore."),
        "kon_smith": ("Thaddea Goldbeater", "dwarf", "female", None, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "Shift yer feet, that's a bit I've just done. Aye, I'll mend it for you, put it there. It's a treat tae work on a bit o' steel. It *argues* wi' you. Gold just lies doon and takes it."),
    },
    people={
        "kon_usher": ("Basil Inkwell", "undead", "male", None, "down", "May I see your number? Thank you. And would you just confirm that it's yours? Thank you. I'm sorry about all this. I'm sorry about the wait, too. I always say it. I've worked it out, and I must have said it a little over a million times, and I'd like you to know that I meant it."),
        "kon_first": ("Gwendolen Number-Four", "human", "female", None, "up", "I'm the front. It's a funny thing to be. Everybody behind me's got somebody's back to look at. I've only got the steps, and I know them very well. There's one with a chip in it that looks like a duck."),
        "kon_last": ("Karguk Behind-the-Dwarf", "orc", "male", None, "up", "It's good to see a face! You don't get a lot of faces, back here. I've got the dwarf's hat, and I've got the stars. I know it's a long way to the front. But I'll tell you something. I've never been in a line before where they *asked* how I was."),
        "kon_tailor": ("Seluna Night-Needle", "night_elf", "female", None, "right", "Come into the lamp, so that I can see what you've got on. That was a good coat once. I teach the needle, and I teach the other thing that you can do with a needle, if you know which words to say while you're pulling it through. I've got all night. It's generally night."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"kon_barley", "kon_fjord", "kon_snow", "kon_wood", "kon_fire", "kon_bare", "kon_band", "kon_broken"}
ELSEWHERE = {
    "kon_barley": ("kongsfall", TW.NPCS["barley"], ("Marjoram Warm-Crust", "human", "female", None, "down", "Can you smell that? It's the end of August. It's always the end of August, just here. You take three steps to your left and it's nothing at all, it's only cold and gold. And you come back, and there's bees.")),
    "kon_fjord": ("kongsfall", TW.NPCS["fjord"], ("Augustin One-Fish", "undead", "male", None, "left", "Ssh! It's right on the turn of the tide. Yes, I know that it's forty yards across. It's still got a tide. It comes in, and it goes out, and I believe that it's looking for the rest of itself.")),
    "kon_snow": ("kongsfall", TW.NPCS["snow"], ("Zanjo Cold-Toes", "troll", "male", None, "down", "You wanna see somethin', mon? You stand right dere, and you don't be movin'. (He falls over backward into the snow with his arms out. He gets up, and he's beaming.) Look at dat! It got *wings* on!")),
    "kon_wood": ("kongsfall", TW.NPCS["wood"], ("Tawa Slow-Root", "tauren", "female", None, "right", "Welcome to the wood. There used to be more of it. If you sit very quietly then you can hear the leaves coming down. You've got to be quite patient, they do it about once every seventy years.")),
    "kon_fire": ("kongsfall", TW.NPCS["fire"], ("Yevka Holds-the-Poker", "orc", "female", None, "left", "Are you cold? Then come in by me. It's a real one. You can tell, can't you? There's nothing up here that's warm, except this and the soup. There's people who come over just to look at it. It reminds them that they've got a front and a back.")),
    "kon_bare": ("kongsfall", TW.NPCS["bare"], ("Signe From-Nowhere", "kharad", "female", 31, "down", "There's not a thing to see. You can go right to the end, and there still won't be. I sweep it on Mondays and on Thursdays. People ask me what I'm sweeping, if there's nothing on it, and I say, 'Well, exactly.'")),
    "kon_band": ("kongsfall", TW.NPCS["band"], ("Pomfrey Half-Way-Round", "human", "male", None, "right", "Good afternoon! I won't shake hands, I'm all over polish. It's coming up very nicely, just here. If you bend down, and you look along it with one eye shut, then you can see yourself coming the other way.")),
    "kon_broken": ("kongsfall", TW.NPCS["broken"], ("Nibsy Sprocketwell", "gnome", "female", None, "right", "Stop! You're fine. You're *just* fine. I've put chalk marks where it's safe, and I've put chalk marks where it isn't, and then I dropped the box and I can't remember which was which. It's a very exciting job!")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["It's a round hollow in the gold, where a jewel's come out. Somebody's put a cushion in it, and a book, and they've turned down the corner of page nine.", "It's a ring of folded stools, all facing in. There's a chalk mark in the middle, and there are the scores of a game that you don't know, and it's been going for sixty years.", "Somebody's had a birthday here. The paper hats are still in a pile, and there's one that would've fitted a giant."],
    "behind": ["There's a gap behind the pillar, and it's just wide enough. It's out of sight of the line. There are two sets of initials, and a heart, and it's been gone over again every year.", "It's dark in here, after all that shine, and you can feel your shoulders come down. There's a blanket. You aren't the only one who's thought of it."],
    "island": ["It's a bit of the crown that's come off, and it hasn't gone anywhere. There's a pearl set in it as big as your head, and there's a bird's nest on the pearl.", "There's nothing over you, and there's nothing under you. There's a deck chair. It's been put so that it faces the sunrise, and there's a hat on it, to keep the place."],
}
from tools.kongsfall_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
