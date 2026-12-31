"""
Myrvann (60, step 2), the last country behind Stenhald's North Door (docs/thunvald_plan.md, docs/myrvann_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_myrvann.py and handbuilt_home_myrvann_deeps.py, the fights are combat/encounters/myrvann.py and the quests are tools/myrvann_quests.py.

THE STORY. It isn't on any map. Everybody you ask gives you the wrong directions, and they're very sorry about it, and there are lights out on the water all night long. It takes you a while to see what they've all got in common. They've got the same marks on their hands.
There's a girl come in this autumn, and there are people on the road who've been sent to fetch her back.
"""
from tools import handbuilt_home_myrvann as TW

KEY, PREFIX = "myrvann", "myr"
LAND = "Myrvann"
MUSTER, GROWS, BANK = TW.MUSTER, TW.GROWS, TW.BANK
PARENT, DEEPS = LAND, "handbuilt_home_myrvann_deeps"
OPEN = {LAND: "handbuilt_home_myrvann"}
ZONE_LEVELS = {LAND: [60, 60], MUSTER: [60, 60], GROWS: [60, 60], BANK: [60, 60]}
QUEST_MAPS = {"regndal": ("tools.handbuilt_home_regndal", "START", None)}
REWARD_START = 262
LIFT, QUEST_LIFT = 19, 16            # rares and bosses 79, quests 77 and 78


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Peat Hog": _m("beast_large", "th_peat_hog", "beast", "physical", ["Rust on Its Tusks", "Out of the Ditch", "Has Your Boots Off"]),
    "Long-Leg Heron": _m("beast_fast", "th_fen_heron", "beast", "physical", ["Stands Very Still First", "Beak Like a Boat-Hook", "Walks on You"]),
    "Lamp-Eyed Owl": _m("beast_fast", "th_fen_owl", "beast", "arcane", ["Turns Its Whole Head", "Didn't Make a Sound", "Asks Who"]),
    "Cloud of Midges": _m("beast_fast", "th_midges", "beast", "nature", ["In Your Ears", "Up Your Sleeves", "Every Bit That's Not Covered"]),
    "Mud That Sat Up": _m("elemental_bruiser", "th_mud_sitter", "warrior", "nature", ["Has Your Boot Already", "Slumps on You", "Glup"]),
    "Light That's Lying": _m("elemental_caster", "th_false_light", "caster", "fire", ["This Way, It's Quite Dry", "Just a Bit Farther", "Goes Out"]),
    "Recall-Man": _m("humanoid_warrior", "th_recaller", "warrior", "physical", ["Reads You the Notice", "It's Nothing Personal", "Holds You by the Arm"]),
    "The Cow That Went In in Autumn": _m("beast_large", "th_rare_autumncow", "rare", "nature", ["Moos Under the Water", "Still Chewing", "Comes Up Right Underneath You", "Wants to Be Milked"], mult=2.0),
    "The Owl Who Won't Say": _m("beast_fast", "th_rare_mumowl", "rare", "arcane", ["Shuts Its Beak Very Tight", "Looks at Something Behind You", "Saw What You Did", "Both Feet, From Nowhere"], mult=1.9),
    "The Eel That's Nearly a Road": _m("beast_large", "th_rare_roadeel", "rare", "frost", ["You Were Walking on It", "Turns a Corner", "Both Ends at Once", "Rolls Over, With You On"], mult=2.0),
    # ---------------------------------------------------------------- the Sunk Muster
    "Brown Soldier": _m("humanoid_warrior", "th_brown_soldier", "warrior", "physical", ["Leather Right Through", "Creaks", "Been Holding That for Three Hundred Years"], MUSTER),
    "Brown Drummer": _m("humanoid_caster", "th_brown_drummer", "caster", "shadow", ["One Beat", "Everybody Sits Up", "The Skin's Gone Slack"], MUSTER),
    "Silt That Got Up": _m("elemental_bruiser", "th_silt", "warrior", "nature", ["Fills Your Boots", "Up to the Second Button", "Settles on You"], MUSTER),
    "Muster Eel": _m("beast_fast", "th_muster_eel", "beast", "physical", ["Out of Somebody's Sleeve", "Round Your Leg", "Ate the Labels"], MUSTER),
    "The Signpost That Got In First": _m("elemental_bruiser", "th_boss_signpost", "boss", "nature", ["Left", "No, the Other Left", "You Can't Miss It"], MUSTER, 2.6),
    "The Butter That Nobody Came Back For": _m("beast_large", "th_boss_butter", "boss", "nature", ["Slides", "Three Hundred Years Old, and Still Good", "Gets on Everything"], MUSTER, 2.7),
    "Sergeant Hauk, Still Calling the Roll": _m("humanoid_warrior", "th_boss_rollcall", "boss", "shadow", ["Answers for Himself", "Calls Your Name", "Marks You Absent"], MUSTER, 2.7),
    "The Nail That Kept On Growing": _m("elemental_bruiser", "th_boss_nail", "boss", "fire", ["It Was Only a Small One", "Another Layer", "Point First"], MUSTER, 2.7),
    "The Recruiter, Very Well Preserved": _m("humanoid_warrior", "th_boss_recruiter", "boss", "shadow", ["You've Got the Hands for It", "It's an Honor", "Won't Hear No"], MUSTER, 2.9),
    "The Wrong Pool, From Underneath": _m("elemental_caster", "th_boss_otherside", "boss", "frost", ["That's the Sky, and That's You", "Pulls the Floor Off", "Lets You See How Far"], MUSTER, 2.8),
    # ---------------------------------------------------------------- the caves
    "Crust That Walked": _m("elemental_bruiser", "th_iron_crust", "warrior", "fire", ["Flakes", "Heavier Than Yesterday", "Tastes Like a Nosebleed"], GROWS),
    "What Comes Back by Morning": _m("elemental_bruiser", "th_boss_growing", "boss", "fire", ["You Did That One Already", "And the Arm's Back", "Creaks, and It's Bigger"], GROWS, 2.4),
    "Blind Newt": _m("beast_fast", "th_blind_newt", "beast", "nature", ["Smiles at Where You Were", "Cold Little Hands", "All Over Your Lamp"], BANK),
    "The Eel Who Knows Where Everybody Went": _m("beast_large", "th_boss_oldeel", "boss", "nature", ["Won't Tell You", "Goes Round You Twice", "Somebody's Buttons in Its Teeth"], BANK, 2.4),
}
HEAVY = {"The Signpost That Got In First": "Points Right at You", "The Butter That Nobody Came Back For": "Rolls Over You", "Sergeant Hauk, Still Calling the Roll": "Two Hundred and Four, All Present", "The Nail That Kept On Growing": "Hits the Hammer Back", "The Recruiter, Very Well Preserved": "Takes You by the Shoulder", "The Wrong Pool, From Underneath": "Straight Down",
         "What Comes Back by Morning": "All of It, Since Monday", "The Eel Who Knows Where Everybody Went": "Turns Over in Its Sleep"}
HEROIC_ONLY = ("The Wrong Pool, From Underneath",)
TABLES = {
    LAND: {"open_zone": {"Peat Hog": 3, "Long-Leg Heron": 3, "Cloud of Midges": 3, "Lamp-Eyed Owl": 2}, "subzones": {
        "Vakaby": None, "The Brown Row": None, "The Plank Road": {"Recall-Man": 5, "Cloud of Midges": 3, "The Eel That's Nearly a Road": 0}, "The Night Water": {"Light That's Lying": 6, "Long-Leg Heron": 3}, "The Sunk Muster": {"Recall-Man": 4, "Mud That Sat Up": 4}, "The Iron Beds": {"Peat Hog": 6, "Mud That Sat Up": 2}, "The Cuttings": {"Mud That Sat Up": 6, "Peat Hog": 2, "The Cow That Went In in Autumn": 0},
        "The Sunk Longship": {"Light That's Lying": 5, "Long-Leg Heron": 3}, "The Wrong Pool": {"Lamp-Eyed Owl": 4, "Light That's Lying": 4}, "The Thousand Pools": {"Long-Leg Heron": 4, "Cloud of Midges": 3, "Lamp-Eyed Owl": 3, "The Owl Who Won't Say": 0}}},
}
_N = {"herb_dreamfoil": 4, "herb_golden_sansam": 4, "herb_starpetal_bloom": 2, "ore_thorium": 4}
NODES = {"myrvann": {"slots": 34, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Cow That Went In in Autumn": [("Bell Heard Under the Water", "neck", "of the Restorer", None, H), ("Hide Tanned by the Bog Itself", "chest", "of the Monkey", _a("leather"), A), ("Three-Hundred-Year Hoof", "main_hand", "of the Champion", _w("mace_1h"), S), ("Milking-Stool Shield", "off_hand", "of the Defender", _w("shield"), S)],
    "The Owl Who Won't Say": [("Mask of the Shut Beak", "head", "of the Tiger", _a("leather"), A), ("Feather That Makes No Sound", "back", "of the Hunt", _a("cloth"), Y), ("Secret, Set in Amber", "ring", "of the Sorcerer", None, I), ("Night-Eye Wand", "ranged", "of the Invoker", _w("wand"), I)],
    "The Eel That's Nearly a Road": [("Greaves for a Moving Road", "legs", "of the Champion", _a("plate"), S), ("Bend in the Road", "ranged", "of the Hunt", _w("bow"), A), ("Slick-Scale Cinch", "waist", "of the Hunt", _a("mail"), Y), ("Plank With Teeth in It", "two_hand", "of the Champion", _w("axe_2h"), S)],
    "The Signpost That Got In First": [("Arm of the Lying Signpost", "two_hand", "of the Prophet", _w("staff"), H), ("Gloves That Point", "hands", "of the Invoker", _a("cloth"), I), ("Boots That Went the Long Way", "feet", "of the Hunt", _a("mail"), Y), ("Ring for the Other Left", "ring", "of the Monkey", None, A)],
    "The Butter That Nobody Came Back For": [("Butter-Paddle of Good Oak", "main_hand", "of the Prophet", _w("mace_1h"), H), ("Smooth Leather Sleeves", "wrist", "of the Tiger", _a("leather"), A), ("Dairy-Cold Pendant", "neck", "of the Prophet", None, H), ("Larder-Door Breastplate", "chest", "of the Defender", _a("plate"), S)],
    "Sergeant Hauk, Still Calling the Roll": [("Hauk's Roll, Nobody Absent", "off_hand", "of the Restorer", None, H), ("Sergeant's Brown Pauldrons", "shoulder", "of the Champion", _a("plate"), S), ("Whistle-Cord of the Muster", "neck", "of the Champion", None, S), ("Drill-Hall Halberd", "two_hand", "of the Hunt", _w("polearm"), A)],
    "The Nail That Kept On Growing": [("It Was a Nail Once", "main_hand", "of the Tiger", _w("dagger"), A), ("Rust-Layered Helm", "head", "of the Defender", _a("plate"), S), ("Hammer That Was Hit Back", "main_hand", "of the Champion", _w("mace_1h"), S), ("Ring Raked Out of the Beds", "ring", "of the Eagle", None, X)],
    "The Recruiter, Very Well Preserved": [("Recruiter's Red Mantle, Gone Brown", "shoulder", "of the Sorcerer", _a("cloth"), I), ("Chain of Office of the Muster", "waist", "of the Defender", _a("plate"), S), ("Handshake That Doesn't Let Go", "hands", "of the Champion", _a("plate"), S), ("Quill That Signs You Up", "off_hand", "of the Invoker", None, I)],
    "The Wrong Pool, From Underneath": [("Robe With the Sky for a Lining", "chest", "of the Invoker", _a("cloth"), I), ("Scale of the Other Side", "off_hand", "of the Defender", _w("shield"), S), ("Leggings That Are Still Falling", "legs", "of the Tiger", _a("leather"), A), ("A Long Way Down", "main_hand", "of the Monkey", _w("sword_1h"), A)],
    "What Comes Back by Morning": [("Gauntlets, and More Gauntlets", "hands", "of the Defender", _a("plate"), S), ("Red-Crust Cleaver", "main_hand", "of the Champion", _w("axe_1h"), S), ("Bracelet One Size Bigger Than Yesterday", "wrist", "of the Hunt", _a("mail"), Y), ("Hot Pebble", "off_hand", "of the Sorcerer", None, I)],
    "The Eel Who Knows Where Everybody Went": [("Row of Somebody's Buttons", "neck", "of the Tiger", None, A), ("Cowl of the Hollow Bank", "head", "of the Restorer", _a("cloth"), H), ("Tray-Sized Scale", "back", "of the Defender", _a("cloth"), S), ("Eelskin Ankle-Boots", "feet", "of the Tiger", _a("leather"), A)],
}
LORE = {
    MUSTER: "There were two hundred and four of them, and they'd been sent to fetch somebody home. They stopped to ask the way. It was a very helpful old man, and he pointed, and he said, 'You'll want to keep left at the third pool.' The hall came down after them, a bit at a time. They've been at dinner ever since. Nothing goes bad in the fen.",
    GROWS: "You scrape it off, and you cart it away, and you go home for your tea. In the morning it's all there again. They've been digging iron out of this one hill for eight hundred years, and it's never got any smaller. The smith says that it's only the water. She doesn't go in there by herself.",
    BANK: "There's a tunnel under the willows, and it comes out at every pool in the fen. It's the eel who made it, just by going home. She's older than the town. Everybody who ever put a foot wrong in Myrvann went by her front door, and she's got a very good memory, and nobody's ever thought to ask.",
    "The Signpost That Got In First": "It was the best one that they ever made. It said 'STENHALD' on it, and it was pointing at a hole. It was so good at it that it went and stood in the hole itself. It's never told anybody the right way to anywhere. It isn't spite. It was only painted the once.",
    "The Butter That Nobody Came Back For": "You put your butter in the bog, to keep. You wrap it up in a cloth, and you cut your mark on it, and you leave a stick in. It was put down for the muster, half a ton of it, in the autumn. It's been waiting to be spread. It's kept beautifully. It's got a bit of a temper.",
    "Sergeant Hauk, Still Calling the Roll": "He calls it every night. He gets all the way through to the end, two hundred and four of them, and they all say 'Here.' And he shuts the book, and then he thinks, 'That can't be right,' since there was one that they'd come to fetch. So he starts again. He's got a very good voice. It's gone a bit leathery.",
    "The Nail That Kept On Growing": "Somebody dropped a nail in the armory. It was only a little one, off a boot. But the bog's got iron in it, and it goes to iron, and it put a coat on it, and it put on another. It's been three hundred years. It's got shoulders. It still thinks of itself as something that you'd hang a coat on.",
    "The Recruiter, Very Well Preserved": "He was so good at it. He'd sit down in your kitchen, and he'd eat your bread, and he'd tell your mother what an honor it was, and he'd look at your hands. He only ever had one who said no to him. She ran, and he got up a muster, and he went after her himself. He's still quite sure that she'll see it his way if he can only have a word.",
    "The Wrong Pool, From Underneath": "From on top it's just like the others. It's from down here that you can see what's the matter with it. There's a round hole, and there's blue in it, and there's something swimming round and round the edge that's never been wet in its life. It's what's on the other side of every bit of water, if you go down far enough. It'd like you to come and see.",
    "What Comes Back by Morning": "They scraped it down to the rock on Monday, and it had an arm. They scraped it again on Tuesday, and it'd got both of them. It isn't angry about it. It's just that it was here first, and it's got nowhere else to be, and it's always been a morning sort of a thing.",
    "The Eel Who Knows Where Everybody Went": "There are people who came looking, and there are people who came to hide, and they've all of them gone by under the bank. She knows which was which. She's got a drawer's worth of buttons. If you could get her to talk, then she'd tell you that the ones who were hiding always went by quicker, and that they cried more, and that they mostly slept after.",
}
TOWN = dict(
    map=TW, inn="myr_innkeeper", trainers={"myr_tauren": ["leatherworking", "herbalism", "cooking", "fishing"]},
    box=("mailbox_myr_innkeeper", (139, 142), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. There's a card on it, in very nice writing, and it says, 'THERE IS NO POST. THERE IS NOBODY HERE. PLEASE LEAVE IT WITH THE NOBODY AT THE BAR.'"),
    vendors={
        "myr_innkeeper": ("Alfhild Never-Shuts", "kharad", "female", 26, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "I'm afraid that we're closed. (There are forty people in, and it's three in the morning.) It's a private party. It's somebody's birthday. You can have a bowl of something, since you're here, and then I expect that you'll be wanting to get on. We don't do beds. Nobody's ever asked for one."),
        "myr_shop": ("Torvald Don't-Ask", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "I sell lamp oil. That's about all that I've got any call for. I've got a barrel of it on Monday, and it's gone by Tuesday. It's for the fishing. (He looks at you, and you look at him.) I know that there isn't any fishing. You needn't go on about it."),
        "myr_smith": ("Gerda Bog-Iron", "kharad", "female", 3, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "I'll do nails, and I'll do hinges, and I'll do you a very good spade. I don't do blades. There's a sign. I used to do blades, and I was good at them, I did hooks as well. (She stops for a bit. She's got a burn on her arm in the shape of a crown stamp.) It's *nails*, or it's nothing."),
    },
    people={
        "myr_reeve": ("Sverri Wrong-Way", "kharad", "male", 42, "down", "Can I help you? You'll be lost. Everybody's lost, that comes here, there's nothing to come *for*. You want to go back up the road, and it's left, and it's left again, and keep on till you can't see us. Mind the third pool. I'd come along with you, only I've got a bad knee, and I don't want to."),
        "myr_gran": ("Nanna Three-Lamps", "kharad", "female", 24, "right", "Come and sit in the light, and let me have a look at you. Give me your hands. No, turn them over. (She runs her thumb across your palm, and then she lets go of it.) That's all right, then. You've just got ordinary ones. Have a biscuit. What did you say that you were looking for?"),
        "myr_gnome": ("Winnifred Mapwick", "gnome", "female", None, "up", "Do you know where we are? I'm quite serious. I'm from the Royal Survey, I've done four continents, and I've been on this *raft* since March. I counted the pools. There's a thousand and one. I did it again, and there's a thousand and one, and they're all in different *places*. Somebody's been moving my pegs."),
        "myr_tauren": ("Ahanu Soft-Step", "tauren", "male", None, "left", "Walk where the grass is short. There, and there, that's the way. My people have a word for this kind of a place. It's what you call the ground where you bury your bow. I won't tell you what it's for, unless they do. It isn't mine to tell. But I've been here for two winters, and they've taught me to make a very good soup."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"myr_road", "myr_iron", "myr_cut", "myr_ship", "myr_pool", "myr_punt", "myr_brown"}
ELSEWHERE = {
    "myr_road": ("myrvann", TW.NPCS["road"], ("Ketil Sign-Painter", "kharad", "male", 47, "left", "Mind the wet paint! It's 'STENHALD,' and there's an arrow. It's that way. (It's pointing at a pond.) I do them twice a year. You'd be surprised how they fade. There's one up there that's started telling the *truth*, and I've got to get the ladder.")),
    "myr_iron": ("myrvann", TW.NPCS["iron"], ("Rannveig Rust-Apron", "kharad", "female", 17, "right", "It's not blood. I always say that first. It's only the iron, it gets in your skin, it's a week before it comes off. I came here for the work. I thought, 'I'm used to having my hands that color.' (She wipes them down her front.) It's nearly dinnertime. You'll want to get along home.")),
    "myr_cut": ("myrvann", TW.NPCS["cut"], ("Olver Peat-Cutter", "kharad", "male", 16, "down", "You cut it in the spring, and you stand it up, and you burn it in the winter. It's a thousand years to a yard. I'm down to about the time of my great-great-granddad, there. I found his hat. It *is* a good hat. It's a bit brown.")),
    "myr_ship": ("myrvann", TW.NPCS["ship"], ("Bodil Mast-Sitter", "kharad", "female", 43, "down", "She sailed in. I know, there isn't any sea. She was coming down with something wrong with her, and there was a light, and she made for it. It wasn't one of ours. There's some lights out here that are only lights. I sit up on the mast, and I watch for which ones move.")),
    "myr_pool": ("myrvann", TW.NPCS["pool"], ("Hreidar Pool-Counter", "kharad", "male", 33, "left", "Stop right there! That's far enough. You can put that foot down *behind* you. That's the way. It's not that one, as it happens, but it's as well to get into the habit. I'm just counting them. It's a thousand and one, and it's always the same one that I don't like the look of.")),
    "myr_punt": ("myrvann", TW.NPCS["punt"], ("Svanlaug Can't-Sleep", "kharad", "female", 20, "down", "Are you going out? You can share my lamp. It's better than lying there. I've only been here for six weeks, and I don't know all of the names, but nobody minds. You just take a punt, and you go round, and if you see another light then you put your hand up. I turned twenty in the summer.")),
    "myr_brown": ("myrvann", TW.NPCS["brown"], ("Gyda Sits-With-Them", "kharad", "female", 45, "up", "Come in, they don't mind company. This is Old Hrut, he was a cooper. That's his sister. They went in about four hundred years ago, and they came up when we were digging, and they were as good as new. You couldn't put them *back*. So they've got a chair each. I do their hair on a Sunday.")),
}
FACTIONS = {}
DEFAULT_FACTION = "the_catchers"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["It's a dry bit, about as big as a bed, with reeds all round it. Somebody's lain here. There's a lamp, and it's been left burning, and there's a card that says 'Take it if you're lost.'", "There's a row of little boats in here, made out of bark, with a candle stuck in each. There must be sixty of them.", "Somebody's planted a garden. It's all white flowers, so that you could see it at night."],
    "behind": ["It's in behind the reeds, where the water's black. You push them to one side, and there's a board across, and it's been scrubbed.", "There's a gap between the roots, and it's stuffed with sacking. Somebody hid something here, and then I think that they stopped needing to."],
    "island": ["You can see all of the lights from here. They go round, very slowly, and when two of them come near to one another they stop for a while.", "It's a hump of moss with a stool on it. There's a pool all the way round, and it's got the whole sky in."],
}
from tools.myrvann_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
