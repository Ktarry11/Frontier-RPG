"""
Glodmark (60, step 3), the first of the four far countries (docs/thunvald_plan.md, docs/glodmark_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_glodmark.py and handbuilt_home_glodmark_deeps.py, the fights are combat/encounters/glodmark.py and the quests are tools/glodmark_quests.py.

THE STORY. They make the links here. One takes nine years. What's left over goes off the edge, red-hot, at night, and nobody's ever thought about where it goes.
Then somebody told the woman who does the pouring what it looks like from underneath.
"""
from tools import handbuilt_home_glodmark as TW

KEY, PREFIX = "glodmark", "glo"
LAND = "Glodmark"
WORKS, FLUE, VAULT = TW.WORKS, TW.FLUE, TW.VAULT
PARENT, DEEPS = LAND, "handbuilt_home_glodmark_deeps"
OPEN = {LAND: "handbuilt_home_glodmark"}
ZONE_LEVELS = {LAND: [60, 60], WORKS: [60, 60], FLUE: [60, 60], VAULT: [60, 60]}
QUEST_MAPS = {"hinterlands_east": ("tools.handbuilt_home_hinterlands_east", "START", None)}
REWARD_START = 291
LIFT, QUEST_LIFT = 22, 19            # rares and bosses 82, quests 80 and 81


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Coal Goat": _m("beast_large", "th_coal_goat", "beast", "physical", ["Eats Your Sleeve", "Runs at You Down the Hill", "Coughs Up a Cinder"]),
    "Hearth Salamander": _m("beast_large", "th_hearth_newt", "beast", "fire", ["Sits on You", "Very Warm Tongue", "Won't Get Off"]),
    "Black-Glass Beetle": _m("beast_fast", "th_glass_beetle", "beast", "physical", ["Sharp All the Way Round", "Comes at You Edge First", "Rattles"]),
    "Slag That Got Away": _m("elemental_bruiser", "th_loose_slag", "warrior", "fire", ["Pinches, and It's Hot", "Goes Off Sideways", "Hisses at the Wet Bit"]),
    "Cider Wasp": _m("beast_fast", "th_cider_wasp", "beast", "nature", ["Doesn't Fly Straight", "Had a Few Already", "Takes It Personally"]),
    "Apple Fox": _m("beast_fast", "th_apple_fox", "beast", "fire", ["Off With Your Lunch", "Nips, and It's Gone", "Tail in Your Face"]),
    "Works-Gate Guard": _m("humanoid_warrior", "th_works_guard", "warrior", "physical", ["Not Without a Number", "Shows You the Gate", "Mind Your Fingers"]),
    "The Goat Who Ate the Coals": _m("beast_large", "th_rare_coalgoat", "rare", "fire", ["Lit All the Way Through", "Butts You, and You Smoke", "Eats the Handle", "Breathes Out"], mult=2.0),
    "The Fox With the Gold One": _m("beast_fast", "th_rare_goldfox", "rare", "arcane", ["It Was Never Going to Share", "Three of Them, and Two Aren't There", "Has Your Bootlace", "Looks Very Innocent"], mult=1.9),
    "The Star That Didn't Go Out": _m("elemental_caster", "th_rare_faststar", "rare", "fire", ["Comes Down Again", "Too Bright to Look At", "Goes Straight Through", "Leaves a Tail"], mult=1.9),
    # ---------------------------------------------------------------- the Linkworks
    "Third-Shift Smith": _m("humanoid_warrior", "th_shift_smith", "warrior", "physical", ["In Time With the Others", "Doesn't Look Up", "Mind Your Back"], WORKS),
    "Third-Shift Hauler": _m("humanoid_warrior", "th_shift_hauler", "warrior", "physical", ["You're in the Way", "Swings the Pick Round", "Puts You With the Scrap"], WORKS),
    "Rivet, Still Hot": _m("elemental_caster", "th_hot_rivet", "caster", "fire", ["Down Your Collar", "Pops", "Bounces Twice"], WORKS),
    "Chain-Walker": _m("elemental_bruiser", "th_chain_golem", "warrior", "physical", ["Carries You as Well", "One Foot, Then the Other", "Hasn't Been Told to Stop"], WORKS),
    "The Bellows That Never Breathed Out": _m("elemental_bruiser", "th_boss_bellows", "boss", "nature", ["In, and In", "Hot Air", "Creaks at the Seams"], WORKS, 2.6),
    "The Hammer, With Nobody on the End of It": _m("elemental_bruiser", "th_boss_hammer", "boss", "physical", ["One", "Two", "In Between the Two"], WORKS, 2.7),
    "Groa, on Her Third Shift": _m("humanoid_warrior", "th_boss_groa", "boss", "fire", ["Doesn't Stop to Look", "Left Hand, Right Hand", "Tea's Gone Cold"], WORKS, 2.7),
    "What's in the Crack": _m("beast_large", "th_boss_crack", "boss", "fire", ["Wriggles", "It Was Only a Hairline", "Gets In at the Join"], WORKS, 2.7),
    "Brynjulf, Master of the Works": _m("humanoid_warrior", "th_boss_works", "boss", "fire", ["True as a Die", "Nine Years' Work", "Doesn't Go Home"], WORKS, 2.9),
    "The Fire They Took From the Mountain": _m("elemental_caster", "th_boss_mountainfire", "boss", "fire", ["Hot Under Your Feet", "Older Than Hammers", "It Was All Right Where It Was"], WORKS, 2.8),
    # ---------------------------------------------------------------- the caves
    "Flue Soot": _m("elemental_bruiser", "th_flue_soot", "warrior", "shadow", ["Comes Down All at Once", "In Your Ears", "Leaves a Handprint"], FLUE),
    "The Smoke That Won't Go Up": _m("elemental_caster", "th_boss_chimney", "boss", "shadow", ["Gets Behind Your Eyes", "Lies Down on You", "Sulks"], FLUE, 2.4),
    "Cider Grub": _m("beast_large", "th_cider_grub", "beast", "nature", ["Rolls On You, Singing", "Burps", "Very Friendly"], VAULT),
    "The Barrel From the Good Year": _m("elemental_bruiser", "th_boss_barrel", "boss", "nature", ["Fizzes", "Goes to Your Knees First", "Gets Better With Age"], VAULT, 2.4),
}
HEAVY = {"The Bellows That Never Breathed Out": "And Out", "The Hammer, With Nobody on the End of It": "Three", "Groa, on Her Third Shift": "Brings It Down Flat", "What's in the Crack": "Goes Right Through", "Brynjulf, Master of the Works": "Puts His Back Into It", "The Fire They Took From the Mountain": "Wants It Back",
         "The Smoke That Won't Go Up": "All the Way Down Your Throat", "The Barrel From the Good Year": "Off Goes the Bung"}
HEROIC_ONLY = ("The Fire They Took From the Mountain",)
TABLES = {
    LAND: {"open_zone": {"Coal Goat": 3, "Hearth Salamander": 3, "Slag That Got Away": 3, "Black-Glass Beetle": 2}, "subzones": {
        "Smidjeby": None, "The Clinker Road": {"Coal Goat": 5, "Hearth Salamander": 3}, "The Two Chimneys": {"Coal Goat": 5, "Hearth Salamander": 4, "The Goat Who Ate the Coals": 0}, "The Warm Steps": {"Hearth Salamander": 6, "Coal Goat": 2}, "The Ash Orchard": {"Cider Wasp": 5, "Apple Fox": 5, "The Fox With the Gold One": 0}, "The Linkyard": {"Works-Gate Guard": 6, "Slag That Got Away": 2},
        "The Black Glass": {"Black-Glass Beetle": 7, "Coal Goat": 1}, "The Long Pour": {"Works-Gate Guard": 5, "Slag That Got Away": 4}, "The Tip": {"Slag That Got Away": 7, "Hearth Salamander": 2, "The Star That Didn't Go Out": 0}, "The Red River": {"Slag That Got Away": 5, "Hearth Salamander": 4}}},
}
_N = {"herb_dreamfoil": 3, "herb_golden_sansam": 2, "herb_mountain_silversage": 3, "ore_thorium": 8}
NODES = {"glodmark": {"slots": 34, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Goat Who Ate the Coals": [("Horn That's Still Lit", "ranged", "of the Invoker", _w("wand"), I), ("Smoldering Goat-Hair Mantle", "shoulder", "of the Restorer", _a("cloth"), H), ("Handle It Hadn't Finished", "two_hand", "of the Champion", _w("mace_2h"), S), ("Sure-Foot Cinder Boots", "feet", "of the Tiger", _a("leather"), A)],
    "The Fox With the Gold One": [("Core of the Gold One", "neck", "of the Eagle", None, X), ("Gloves of the Light-Fingered", "hands", "of the Tiger", _a("leather"), A), ("Fox-Tail Muffler", "back", "of the Prophet", _a("cloth"), H), ("Tooth Kept in an Apple", "main_hand", "of the Monkey", _w("dagger"), A)],
    "The Star That Didn't Go Out": [("Ring of a Second Try", "ring", "of the Sorcerer", None, I), ("Helm With a Scorched Crest", "head", "of the Champion", _a("plate"), S), ("Belt of the Long Tail", "waist", "of the Hunt", _a("mail"), Y), ("Somebody's Wish, Undelivered", "off_hand", "of the Prophet", None, H)],
    "The Bellows That Never Breathed Out": [("Bellows-Leather Vest", "chest", "of the Tiger", _a("leather"), A), ("Nozzle of the Great Bellows", "ranged", "of the Hunt", _w("gun"), A), ("Cuffs of Held Breath", "wrist", "of the Restorer", _a("cloth"), H), ("Seam-Stitched Leggings", "legs", "of the Hunt", _a("mail"), Y)],
    "The Hammer, With Nobody on the End of It": [("Nobody's Hammer", "two_hand", "of the Champion", _w("mace_2h"), S), ("Gauntlets That Kept the Time", "hands", "of the Champion", _a("plate"), S), ("Ring Beaten in Three Strokes", "ring", "of the Champion", None, S), ("Counterweight Charm", "neck", "of the Defender", None, S)],
    "Groa, on Her Third Shift": [("Groa's Other Hammer", "main_hand", "of the Champion", _w("mace_1h"), S), ("Apron With Nine Years on It", "legs", "of the Defender", _a("plate"), S), ("Cold Tea in a Tin Cup", "off_hand", "of the Restorer", None, H), ("Third-Shift Clogs", "feet", "of the Champion", _a("plate"), S)],
    "What's in the Crack": [("Hairline Blade", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Hood of the Hot Seam", "head", "of the Invoker", _a("cloth"), I), ("Cinch That Found the Weak Spot", "waist", "of the Monkey", _a("leather"), A), ("Fault-Line Longbow", "ranged", "of the Tiger", _w("bow"), A)],
    "Brynjulf, Master of the Works": [("Master's Pattern-Plate", "chest", "of the Champion", _a("plate"), S), ("Dividers of the Master of Works", "off_hand", "of the Sorcerer", None, I), ("Mantle He Never Hung Up", "shoulder", "of the Hunt", _a("mail"), Y), ("Nine Years, Drawn Out Thin", "two_hand", "of the Champion", _w("sword_2h"), S)],
    "The Fire They Took From the Mountain": [("Staff With the Mountain in It", "two_hand", "of the Invoker", _w("staff"), I), ("Robe That's Warm in the Morning", "chest", "of the Prophet", _a("cloth"), H), ("Band From Before Hammers", "ring", "of the Prophet", None, H), ("Shield of the First Ember", "off_hand", "of the Defender", _w("shield"), S)],
    "The Smoke That Won't Go Up": [("Chimney-Sweep's Cowl", "head", "of the Tiger", _a("leather"), A), ("Cape of Lying Smoke", "back", "of the Sorcerer", _a("cloth"), I), ("Forty-Foot Brush, Cut Down", "two_hand", "of the Hunt", _w("polearm"), A), ("Mitts Black to the Wrist", "hands", "of the Sorcerer", _a("cloth"), I)],
    "The Barrel From the Good Year": [("Barrel-Hoop Girdle", "waist", "of the Champion", _a("plate"), S), ("Bung Mallet of the Vault", "main_hand", "of the Restorer", _w("mace_1h"), H), ("Stave Buckler, Six Hundred Years Old", "off_hand", "of the Defender", _w("shield"), S), ("Tasting-Cup on a Cord", "neck", "of the Restorer", None, H)],
}
LORE = {
    WORKS: "One link takes nine years. They pour it in the first, and they beat it for seven, and in the last one they let it cool, and it sings. There are three shifts, and it's never been quiet. There's a man who was born in there, between the second shift and the third. They're so good at it that nobody's asked what it's for in a very long time. It's only links.",
    FLUE: "You'd think that a mountain would look after its own chimney. It gets in there all the same, a hundred feet deep, and it settles. They used to send a lad up it with a brush. The lad's eighty now, and he still can't get his ears clean, and he says that it was singing.",
    VAULT: "You bury it in the ash, and it stays just as cool as you like, and you leave it for as long as you can stand to. There's a barrel in there for every year that there's been an orchard. The good year was three hundred and eleven years ago. It's never been opened. Nobody can agree on what for.",
    "The Bellows That Never Breathed Out": "It takes forty people on the rope to open it. They opened it on the first day, and it took in a breath, and it's still taking it in. They get by on what leaks. It's got the whole of that morning in there, and there was a bird singing. It's afraid that if it lets it go then that'll be all that there is.",
    "The Hammer, With Nobody on the End of It": "There was a smith who had such a good swing that the hammer learned it. He went home one night, and it carried on. It doesn't do it to be clever. It does one, and it does two, and it's waiting for somebody to come and do three. They work round it.",
    "Groa, on Her Third Shift": "She did the first shift, and there was nobody to do the second, so she stayed. That was in the spring. She'll tell you that she's nearly done. She's got a cup of tea on the anvil that somebody made for her, and she's looking forward to it. You can't talk to her about it. She'll only say, 'I'll just finish this.'",
    "What's in the Crack": "You won't find it with your eye. You tap it, and you listen, and it goes 'ting,' and it goes 'ting,' and then there's one that goes 'tunk.' They heard that on a Tuesday. It had been pulled. It hadn't been pulled in four hundred years. And something had got in at the place where it gave, and it liked it in there.",
    "Brynjulf, Master of the Works": "He's never made a bad one. He'd like you to know that. There've been four links in his time, and there's not a mark on them, and he hasn't been home since he poured the last one. He lives two hundred yards from the gate. When it cracked, they say that he didn't shout. He put his hand on it. He said, 'Tip it,' and he went back to work.",
    "The Fire They Took From the Mountain": "There was only the one mountain with a fire in it, to begin with. They wanted it nearer. They dug down underneath with a very long pair of tongs, and they got hold of the end of it, and they pulled. It's been in the furnace ever since. It's worked very hard. It's never asked for anything, but it always leans a little bit to the west.",
    "The Smoke That Won't Go Up": "It's supposed to go up. All of its friends went up. It got about halfway, and it had a look at how far it was, and it thought that it would just stop here for a bit. That's ninety years. The rest of it's all been piling in underneath, and it won't budge, and it's gone and got a temper.",
    "The Barrel From the Good Year": "It was a wet spring, and it was a long dry summer, and the first frost came on just the right night. They only got the one barrel. They've been saving it. They nearly had it for the Queen's wedding, and they nearly had it for the end of the war. It's been getting better in there the whole time, and it knows, and it's got so that it can't keep still.",
}
TOWN = dict(
    map=TW, inn="glo_innkeeper", trainers={"glo_dwarf": ["blacksmithing", "mining"]},
    box=("mailbox_glo_innkeeper", (118, 165), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox, and it's made out of quarter-inch plate. There's a label riveted on it. It says, 'LETTERS. MIND YOUR FINGERS. (IT ISN'T HOT. IT'S ONLY A HABIT.)'"),
    vendors={
        "glo_innkeeper": ("Thora Ash-on-Everything", "kharad", "female", 1, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "You'll want to shake that out before you drink from it. It's quite clean! It was clean when I put it down. (She blows on the bar, and there's a gray cloud, and it all comes down again.) It's cider, or it's cider. You can have the one that's all right, or you can have the one that you'll remember."),
        "glo_shop": ("Haki Fireproof", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "It's all been in the fire, everything I've got. It isn't damaged! I put it in there *myself*. If it comes out again then I sell it. You'd be surprised how much of what's in the world isn't up to it. I can't get hold of a decent hat."),
        "glo_smith": ("Gerd Left-Hammer", "kharad", "female", 3, "down", 60, True, ["whetstone", "flux_weak", "coal"],
                      "I do the small work. I do swords and that. (She holds one up to the light, and she looks along it. It's as long as a boat.) There's no money in it. If you want to be anybody in this town then you've got to be on the links. My mother was on the links. I wanted to make something that I'd see the *end* of."),
    },
    people={
        "glo_master": ("Gunnvor Nine-Years", "kharad", "female", 0, "down", "You've come through Stenmel, you've got white in your boots and black on your knees. I run the town. My husband runs the Works. I say 'husband.' I've got his plate in the oven. It's been a while since anybody's had to wash it."),
        "glo_apprentice": ("Stig Drops-Things", "kharad", "male", 44, "left", "I'm so sorry! Was that your foot? It's these tongs, they've got it in for me. I'm on my fourth week. They've had me on the bellows, and they've had me on the rivets, and yesterday Gerd looked at me for a long time, and she gave me a *broom*."),
        "glo_dwarf": ("Elspeth Cinderpint", "dwarf", "female", None, "right", "Have ye seen what we're standin' on? I came up here for a week's holiday, an' that was in the spring. It's an *anvil*. Somebody made that, an' somebody had a hammer tae go with it. I cannae sleep for thinkin' about the hammer."),
        "glo_troll": ("Old Jabu'kai", "troll", "male", None, "left", "You from down dere too? Dat be good. I be from Revantusk, mon, I got a boat. De boat be about six miles dat way, and straight down. Dem giants fish me up by mistake. Dey been very nice about it. I miss de sea, but I tell you, I never been so *warm*."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"glo_pour", "glo_steps", "glo_orchard", "glo_links", "glo_glass", "glo_tip", "glo_ridge"}
ELSEWHERE = {
    "glo_pour": ("glodmark", TW.NPCS["pour"], ("Liv Pours-It-Out", "kharad", "female", 17, "right", "Stand on the stone bit, please. I do the last job of the day. It all comes down here to me, whatever they've not used, and I open the gate, and it goes over. Then I sweep up. I've done it every night for thirty years, and nobody'd ever asked me about it, and then that old troll did.")),
    "glo_steps": ("glodmark", TW.NPCS["steps"], ("Sigvard Bad-Back", "kharad", "male", 16, "left", "Oof. Don't get up. (You weren't sitting down.) Forty years on the big hammer, and I'm this shape now for good. The top one's hot, and the second one's just right, and the bottom one's got my brother in it. He's been in there since Thursday. We take him his dinner.")),
    "glo_orchard": ("glodmark", TW.NPCS["orchard"], ("Yrsa Names-the-Trees", "kharad", "female", 13, "down", "That's Big Olaf, and that's Patience, and that's the Twins. You can touch them, they like it. It's all ash that we're standing on, you know, it's forty feet deep. It killed everything. And then you leave it alone for about two hundred years, and it says it's sorry.")),
    "glo_links": ("glodmark", TW.NPCS["links"], ("Thyra Tally-of-Links", "kharad", "female", 37, "up", "Please don't lean on that, it's got another year to cool. I keep the tally. Each one's got a number, and it's got who poured it, and who beat it, and what the weather was like. There's one of them here with a red ticket on. I'd sooner not talk about that one.")),
    "glo_glass": ("glodmark", TW.NPCS["glass"], ("Odd Barefoot", "kharad", "male", 42, "right", "It's all right if you go slowly. I've not had a cut since I was nineteen. You put your heel down, and you feel for the edge, and you say thank you to it. It was a lake. It was all red, from here to there, and it cooled in one night, so it never got the time to turn into anything else.")),
    "glo_tip": ("glodmark", TW.NPCS["tip"], ("Tora Striped-Boots", "kharad", "female", 28, "down", "That's this year, the brown. That's last year underneath, that's when we'd the bad coal. You can read the whole thing, if you know how, it goes down for eight hundred years. That purple one's the year I was born. My dad brought me up here to show me. I cried, he says, and I ate a bit of it.")),
    "glo_ridge": ("glodmark", TW.NPCS["ridge"], ("Orm Looks-at-It", "kharad", "male", 31, "down", "I'm on watch. It's a very important job. If it does anything, then I'm to run down and tell them. (You both look at the mountain. There's a big red glow, and a bang, and about a ton of rock goes by.) No, that's normal. It does that.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["Somebody's kept a bit of the ash clear, and there's one very small green shoot in the middle of it, with a jam jar over the top.", "There's a ring of stones, and they're warm, and there's a kettle on them. It's just coming up to the boil. There's nobody here.", "It's a heap of horseshoes, or it's something like a horseshoe. There must be four hundred of them. Every one's a little bit better than the one underneath."],
    "behind": ["You've got to go in sideways, between the rock and the back of the slag. It's a good deal cooler, and there's a draft, and somebody's been stashing things.", "It's in a crack that you'd have walked right past, if it hadn't been for the light in it."],
    "island": ["The red goes by on both sides, very slowly, and it's got a skin on it like warm milk. You wouldn't want to be here for long. Somebody was, though, and they've left a cushion.", "It's one of those rocks that the river's had to go round. There's a mark cut in the top, and it's a pair of tongs."],
}
from tools.glodmark_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
