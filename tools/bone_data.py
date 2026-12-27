"""
The Bone Country (47-50), with the town of Brow, the Long Bone and two caves. Only for somebody who's prestiged five times. Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_bone.py and
handbuilt_home_bone_deeps.py, the fights are combat/encounters/bone_country.py, the quests are tools/bone_quests.py, and the plan is docs/bone_country_brief.md.

THE STORY. The whole country's one skeleton, and people have lived off him for three hundred years. There's always been a break in his leg. In the spring it knitted, and now his hand's closing. The Order of the Splint thinks that he's going to get up.
He isn't. He only wants something to hold.

WHAT NOBODY KNOWS. What he was, and whose hand he'd been holding.
"""
from tools import handbuilt_home_bone as TW

KEY, PREFIX = "bone", "bnc"
COUNTRY = "The Bone Country"
LONG, EAR, KNUCKLE = "The Long Bone", "The Ear", "The Knuckle"
PARENT, DEEPS = COUNTRY, "handbuilt_home_bone_deeps"
OPEN = {COUNTRY: "handbuilt_home_bone"}
ZONE_LEVELS = {COUNTRY: [47, 50], LONG: [49, 50], EAR: [47, 48], KNUCKLE: [48, 49]}
QUEST_MAPS = {"steamwheedle_port": ("tools.handbuilt_steamwheedle_port", "START", None)}
REWARD_START = 233


def _m(template, lo, hi, sprite, shape, school, names, where=COUNTRY, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    "Vulture With a Favorite Rib": _m("beast_fast", 47, 48, "bn_vulture", "beast", "physical", ["Hooked Beak", "Drops a Bone on You", "Sits and Waits"]),
    "Rust-Coat Hyena": _m("beast_fast", 47, 48, "bn_hyena", "beast", "physical", ["Cracks It Open", "Laughs Behind You", "Hangs On"]),
    "Grub in the Meal": _m("vermin_sneaky", 47, 48, "bn_grub", "beast", "nature", ["Chews", "Comes Up Under You", "Blind and Hungry"]),
    "Bone-Boring Beetle": _m("vermin_sneaky", 48, 49, "bn_beetle", "beast", "physical", ["Drills", "Jaws Like Pliers", "Dust in Your Eyes"]),
    "Spinner in the Ribs": _m("vermin_sneaky", 48, 49, "bn_spider", "beast", "nature", ["Lets Itself Down", "Pale Thread", "Bites Twice"]),
    "Red-Leaf Hart": _m("beast_large", 48, 49, "bn_stag", "beast", "nature", ["Antlers", "Kicks Up the Leaves", "Stamps"]),
    "Leather-Wing Out of the Eaves": _m("beast_fast", 48, 49, "bn_bat", "beast", "shadow", ["Screams", "In Your Hair", "Swoops"]),
    "Hip-Socket Crab": _m("beast_large", 48, 49, "bn_crab", "beast", "frost", ["Salt Claw", "Sideways", "Digs In"]),
    "Eel on the Cord": _m("beast_fast", 48, 49, "bn_eel", "beast", "nature", ["Makes Your Arm Jump", "Goes Right Up Your Spine", "Thrashes"]),
    "Ridge-Back Goat": _m("beast_large", 48, 49, "bn_goat", "beast", "physical", ["Horns", "Off the Top of a Vertebra", "Won't Move"]),
    "Tail Rattler": _m("beast_fast", 49, 50, "bn_rattler", "beast", "nature", ["Rattles", "Strikes", "The Other Head"]),
    "Tooth-Puller in a Kerchief": _m("humanoid_rogue", 48, 49, "bandit_human_3", "warrior", "physical", ["Pry Bar", "Sack Over Your Head", "Won't Feel a Thing"]),
    "Orderly on the Long Shift": _m("humanoid_warrior", 49, 50, "scarlet_priest", "caster", "holy", ["Cold Compress", "Hold Still", "For Your Own Good"]),
    "Brace That Walks Its Rounds": _m("elemental_bruiser", 49, 50, "bn_golem", "bruiser", "physical", ["Clamps", "Buckle End", "Straightens You Out"]),
    "Old Patience": _m("beast_fast", 48, 48, "bn_rare_vulture", "rare", "shadow", ["Always Knew You'd Stop", "Blue Beak", "Picks", "Folds Its Wings"], mult=1.7),
    "The One That Got the Kneecap": _m("beast_fast", 49, 49, "bn_rare_hyena", "rare", "physical", ["Best Jaw in the Country", "Won't Give It Back", "Growls Through It", "Buries You"], mult=1.7),
    "Splinter": _m("elemental_bruiser", 50, 50, "bn_rare_splinter", "rare", "physical", ["Got Under Something", "Works Its Way In", "Sharp All Over", "Been in There for Years"], mult=1.8),
    # ---------------------------------------------------------------- the Long Bone
    "Orderly in a Red Apron": _m("humanoid_warrior", 49, 50, "scarlet_priest", "caster", "holy", ["Strap", "Bone Saw", "Visiting Hours"], LONG),
    "Splint That's Had Enough": _m("elemental_bruiser", 49, 50, "bn_golem", "bruiser", "physical", ["Buckles", "Snaps Shut", "Creaks"], LONG),
    "Red Coming Up Through the Floor": _m("elemental_caster", 49, 50, "bn_marrow_ooze", "caster", "nature", ["Warm", "Sticks", "Fills Up Your Boots"], LONG),
    "Knitter in the Struts": _m("vermin_sneaky", 49, 50, "bn_knitter", "beast", "physical", ["One Plain", "One Purl", "Drops a Stitch on You"], LONG),
    "Beetle That Got Into the Warm": _m("vermin_sneaky", 49, 49, "bn_beetle", "beast", "physical", ["Drills", "Jaws", "Well Fed"], LONG),
    "Splint Number Nine": _m("elemental_bruiser", 50, 50, "bn_boss_splint", "boss", "physical", ["Buckle", "Iron and Leather", "Set Straight"], LONG, 2.5),
    "The Red, Coming Back": _m("elemental_bruiser", 50, 50, "bn_boss_red", "boss", "nature", ["Slow and Warm", "Goes Over Your Head", "Pulse"], LONG, 2.5),
    "What Knits at Night": _m("vermin_sneaky", 50, 50, "bn_knitter", "boss", "physical", ["Knit", "Bone Needle", "Counts Under Its Breath"], LONG, 2.6),
    "Doctor Achterberg, Who Set the Leg": _m("humanoid_caster", 50, 50, "hin_fallen_doctor", "boss", "holy", ["Reflex Hammer", "Very Clean Hands", "Notes in the Margin"], LONG, 2.6),
    "What's Making Him Better": _m("elemental_bruiser", 50, 50, "bn_boss_better", "boss", "nature", ["New Bone", "Heals Over You", "Up He Gets"], LONG, 2.8),
    "The Ache": _m("elemental_caster", 50, 50, "bn_boss_ache", "boss", "frost", ["Damp", "Three in the Morning", "Right in the Joint"], LONG, 2.7),
    # ---------------------------------------------------------------- the caves
    "Wax Mite": _m("vermin_sneaky", 47, 48, "wt_sap_ooze", "beast", "nature", ["Sticky", "Crawls In", "Itches"], EAR),
    "Bat With Very Good Hearing": _m("beast_fast", 47, 48, "bn_bat", "beast", "shadow", ["Heard You Coming", "Echo", "Claws"], EAR),
    "The Earwig, Fully Grown": _m("vermin_sneaky", 48, 48, "bn_boss_ear", "boss", "physical", ["Pincers", "All Those Legs", "Curls Round"], EAR, 2.4),
    "Grit in the Joint": _m("elemental_bruiser", 48, 49, "st_pumice_golem", "bruiser", "physical", ["Grinds", "Gets Everywhere", "Scrapes"], KNUCKLE),
    "Beetle in the Socket": _m("vermin_sneaky", 48, 49, "bn_beetle", "beast", "physical", ["Drills", "Jaws", "Rolls Over"], KNUCKLE),
    "What Cracks the Knuckles": _m("elemental_bruiser", 49, 49, "bn_boss_knuckle", "boss", "physical", ["Finger", "Thumb", "Other Finger"], KNUCKLE, 2.4),
}
HEAVY = {"Splint Number Nine": "All the Way Tight", "The Red, Coming Back": "Nine Gallons of It", "What Knits at Night": "Casts Off", "Doctor Achterberg, Who Set the Leg": "Resets You", "What's Making Him Better": "Bears the Weight", "The Ache": "Every Winter He Ever Had",
         "The Earwig, Fully Grown": "Both Pincers", "What Cracks the Knuckles": "All Five at Once"}
HEROIC_ONLY = ("The Ache",)
TABLES = {
    COUNTRY: {"open_zone": {"Vulture With a Favorite Rib": 3, "Rust-Coat Hyena": 3, "Ridge-Back Goat": 2}, "subzones": {
        "Brow": None, "The Teeth": {"Tooth-Puller in a Kerchief": 4, "Vulture With a Favorite Rib": 3}, "The Canal": {"Eel on the Cord": 4, "Ridge-Back Goat": 4}, "The Ribwoods": {"Spinner in the Ribs": 4, "Red-Leaf Hart": 4, "Leather-Wing Out of the Eaves": 3}, "The Basin": {"Hip-Socket Crab": 6, "Eel on the Cord": 2},
        "The Long Thigh": {"Orderly on the Long Shift": 4, "Brace That Walks Its Rounds": 4, "The One That Got the Kneecap": 0}, "The Open Hand": {"Bone-Boring Beetle": 4, "Leather-Wing Out of the Eaves": 2, "Splinter": 0}, "The Tail": {"Tail Rattler": 5, "Rust-Coat Hyena": 3},
        "The Meal": {"Grub in the Meal": 5, "Bone-Boring Beetle": 3, "Rust-Coat Hyena": 2, "Old Patience": 0}}},
}
_N = {"herb_sungrass": 3, "herb_gromsblood": 2, "herb_blindweed": 2, "ore_mithril": 3, "ore_thorium": 2, "ore_truesilver": 1}
NODES = {"bone_country": {"slots": 24, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Old Patience": [("Blue-Beak Pick", "main_hand", "of the Tiger", _w("fist_weapon"), A), ("Cowl of Long Waiting", "head", "of the Sorcerer", _a("cloth"), I), ("Quill-Edge Cloak", "back", "of the Tiger", _a("cloth"), A), ("Ring of the Last Course", "ring", "of the Prophet", None, H)],
    "The One That Got the Kneecap": [("Kneecap, Recovered", "off_hand", "of the Defender", _w("shield"), S), ("Gnawed Hauberk", "chest", "of the Eagle", _a("mail"), Y), ("Rust-Coat Spaulders", "shoulder", "of the Tiger", _a("leather"), A), ("Tooth on a Thong", "neck", "of the Champion", None, S)],
    "Splinter": [("Long White Splinter", "two_hand", "of the Champion", _w("polearm"), S), ("Tweezer-Thin Wand", "ranged", "of the Invoker", _w("wand"), I), ("Greaves of Close Grain", "feet", "of the Champion", _a("plate"), S), ("Sliver-Sewn Gloves", "hands", "of the Prophet", _a("cloth"), H)],
    "Splint Number Nine": [("Third Strap Down", "waist", "of the Defender", _a("plate"), S), ("Buckle-Heavy Maul", "two_hand", "of the Champion", _w("mace_2h"), S), ("Bracers That Keep You Straight", "wrist", "of the Eagle", _a("mail"), X), ("Brace-Iron Ring", "ring", "of the Defender", None, S)],
    "The Red, Coming Back": [("Marrow-Warm Robe", "chest", "of the Prophet", _a("cloth"), H), ("Ladle That Won't Come Clean", "main_hand", "of the Restorer", _w("mace_1h"), H), ("Red-Lined Boots", "feet", "of the Tiger", _a("leather"), A), ("Drop of Himself", "neck", "of the Sorcerer", None, I)],
    "What Knits at Night": [("Needle of the Growing Dark", "main_hand", "of the Tiger", _w("dagger"), A), ("The Other Needle", "off_hand", "of the Monkey", _w("dagger"), A), ("Cable-Stitch Leggings", "legs", "of the Eagle", _a("mail"), Y), ("Mitts, One Unfinished", "hands", "of the Invoker", _a("cloth"), I)],
    "Doctor Achterberg, Who Set the Leg": [("The Doctor's Good Glasses", "head", "of the Restorer", _a("cloth"), H), ("Reflex Hammer", "main_hand", "of the Eagle", _w("mace_1h"), X), ("Case Notes, Volume Nine", "off_hand", "of the Sorcerer", None, I), ("Apron With Nine Pockets", "waist", "of the Tiger", _a("leather"), A)],
    "What's Making Him Better": [("Staff of New Bone", "two_hand", "of the Prophet", _w("staff"), H), ("Knitted Breastplate", "chest", "of the Champion", _a("plate"), S), ("Bow of Green Bone", "ranged", "of the Hunt", _w("bow"), A), ("Mantle That Heals Over", "shoulder", "of the Eagle", _a("mail"), Y)],
    "The Ache": [("Barometer", "neck", "of the Invoker", None, I), ("Legplates for the Wet Season", "legs", "of the Defender", _a("plate"), S), ("Three-in-the-Morning Slippers", "feet", "of the Prophet", _a("cloth"), H), ("Stiff-Fingered Gloves", "hands", "of the Tiger", _a("leather"), A)],
    "The Earwig, Fully Grown": [("Pincer, Left", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Segmented Girdle", "waist", "of the Eagle", _a("mail"), Y), ("Whisper-Proof Hood", "head", "of the Monkey", _a("leather"), A), ("Drumskin Bracers", "wrist", "of the Sorcerer", _a("cloth"), I)],
    "What Cracks the Knuckles": [("Knuckle, Set in Iron", "main_hand", "of the Champion", _w("fist_weapon"), S), ("Ring Off a Very Large Finger", "ring", "of the Champion", None, S), ("Gauntlets of the Loud Joint", "hands", "of the Defender", _a("plate"), S), ("Socket-Smooth Pauldrons", "shoulder", "of the Prophet", _a("cloth"), H)],
}
LORE = {
    LONG: "The thigh's a mile and a half from one end to the other, and it's hollow. The old cutters used to go in at the Break with lamps, and bring out the dry struts for chimneys. It was gray in there. They all said so. There's a woman in Brow whose grandfather had carved his name by the door, and you can't read it now, since it's healed over.",
    EAR: "If you want to tell him something, then this is where you'd do it. They used to come in on feast days, and say thank you. It fell out of fashion. There's been somebody else in there talking to him since.",
    KNUCKLE: "It's where the finger bends. It hasn't bent in three hundred years, so there's a whole family of beetles that had made their arrangements.",
    "Splint Number Nine": "They'd put on eight, one after another, and he'd broken every one of them in his sleep. So they made the ninth out of ship's iron, and they told it that whatever happened, it wasn't to let go. Nobody's told it that the leg's better.",
    "The Red, Coming Back": "Bones make blood. That's what they're for. This one hadn't made a drop in longer than there's been anybody to ask. There was a damp patch, in the winter. By the spring you could hear it.",
    "What Knits at Night": "You've had it in yourself, if you've ever broken an arm. It's about as big as a speck of dust in yours. It comes out when you're asleep, and it goes over and under, and over and under, and it doesn't stop until the two ends meet. It's never had a job as big as this one.",
    "Doctor Achterberg, Who Set the Leg": "There've been eleven Doctors in the Order, and the first ten kept the dust off. He's the one who thought of asking what you'd do if it were a person. He's worked for thirty years on the one patient. He's never been thanked, and he's never had a wink of sleep, and he's right about nearly all of it.",
    "What's Making Him Better": "It isn't wicked. It's the most stubborn thing in the world, that's all, and you've got one too. It doesn't know about the town, and the washing, and the nine hundred people. It's only got the one idea.",
    "The Ache": "The Order writes everything down. On the last page of every book, in ten different hands, it says the same thing, 'He was restless when the weather changed.' The leg's mended. It isn't in the leg.",
    "The Earwig, Fully Grown": "Everybody's grandmother says that they crawl in while you're asleep. It's nonsense, they don't. There was only ever the one, and it's been in there since before the town, and it's been telling him things.",
    "What Cracks the Knuckles": "You'll hear it at night from Brow, five of them, one after another. People say, 'There goes Himself,' and they turn over. It's a small hand that lives inside of a very big one, and it's never been able to leave them alone.",
}
TOWN = dict(
    map=TW, inn="bnc_innkeeper", trainers={"bnc_carver": ["jewelcrafting"], "bnc_orc": ["mining"], "bnc_undead": ["first_aid"], "bnc_tauren": ["skinning", "leatherworking"]},
    box=("mailbox_bnc_innkeeper", (58, 45), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox made out of a small bone. You put your letter in at the end. The postman says good morning to the wall when he empties it, and so does everybody."),
    vendors={
        "bnc_innkeeper": ("Innkeeper Yolanda Brightwater", "human", "female", 35, "down", 48, False, ["meal_saltback_roast", "drink_deepwell_cordial", "hunters_brace_platter", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "You're where he did his thinking, love. That's what we tell people, and it cheers them up. It's a dry house, and there's never been a draft. You'll hear a tick in the wall about four in the morning. That's only him settling. I can bind your hearth here."),
        "bnc_shop": ("Chidi Okonjo, Buttons and Lime", "human", "male", 37, "left", 48, False, ["healing_potion_masterwork", "mana_potion_masterwork", "parchment", "vial_empty", "broadhead_arrows", "quarrel_bolts", "beast_lure"],
                     "That's a rib button, and that's a shoulder, you can tell by the grain. I do a very nice comb. You'll find that everybody here says sorry before they cut. You do it out loud, and you put your hand flat on him. I've known men who've cut for forty years, and they'll still take their hat off."),
        "bnc_smith": ("Sigrun Kettleborn, Saw-Setter", "dwarf", "female", 22, "left", 48, True, ["whetstone", "flux_weak", "coal"],
                      "I sharpened four saws a day here for nineteen years. I've done eleven this morning. He used to cut like chalk! They came back in to me in the spring with all their teeth gone, and I said, 'What've you been cutting?' and he said, 'Same as ever.' It isn't, though, it's gone *green*."),
    },
    people={
        "bnc_mayor": ("Headwoman Ruth Calloway", "human", "female", 48, "down", "We say 'Himself.' You don't say 'it.' It isn't a religion, it's only good manners. My family's been in this skull for three hundred years, and in all of that time he's never lifted a finger. I say that to visitors. It always used to get a laugh."),
        "bnc_setter": ("Sister Colette Arnaud, Late of the Splint", "human", "female", 25, "right", "I was eleven years in the Order. You swept, and you oiled the buckles, and at six o'clock you all stood round the Break, and you said, 'Better soon.' I must've said it four thousand times. I'd never thought what'd happen if he *was*."),
        "bnc_troll": ("Zekani Who Listens", "troll", "male", 17, "up", "You hear dat, mon? I don't hear it neither. Dat's what I don't like. I been sittin' by dis ear twenty year. You go in, an' you say a little t'ing to him, an' it's like talkin' down a well. It come back. Las' month, I say 'Good night,' an' it *don't* come back. He kept it."),
        "bnc_orc": ("Mokra Stonewrist, Cutter-Boss", "orc", "female", 41, "left", "Forty cutters, and I've never lost one. You learn where he's sound and where he'll split. I know that hip like my own kitchen. I took the measure of the thumb when I was a girl, for a bet. I took it again last week. Somebody's owed some money."),
        "bnc_undead": ("Aldous Grange, Anatomist", "forsaken", "male", 20, "left", "Two hundred and eleven. I've named every one of them, and I've drawn them, and I know which way round they go. I can tell you how he walked, and which hand he wrote with. I can tell you that he'd been in pain. What I can't tell you is what he *is*. There's nothing in the book. I've looked in all the books."),
        "bnc_tauren": ("Wenona Longmemory", "tauren", "female", 15, "right", "There's a song about the bridge over the Break. It's a counting song, for skipping. It's got a verse for every plank. My mother's had forty planks in it, and I learned it with thirty-one. My niece sings it with nine. I asked her why she'd left so many out. She said that she hadn't left any out."),
        "bnc_carver": ("Radek Wilk, Carver", "human", "male", 45, "down", "I do christening spoons, mostly. You use a bit from the hand for that, it's lucky. I had a spoon on the bench last week, half done. I'd gone home to my supper. In the morning it'd got a sort of a small knob on the end of it, that I hadn't carved. I've put it on the high shelf. I don't like to look."),
        "bnc_goblin": ("Nibs Quillspanner, Buyer", "goblin", "male", 9, "left", "Do you know what they pay for phosphor at Steamwheedle? Do you know what they'd pay for *red marrow*? It grows back! You take a bucket out, and it's full again by Tuesday! I put that to the Headwoman as a business matter. She hit me with her hat."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"bnc_teeth", "bnc_ribs", "bnc_basin", "bnc_hand", "bnc_break"}
ELSEWHERE = {
    "bnc_teeth": ("bone_country", TW.NPCS["teeth"], ("Old Ignacio Rivas, Who Does the Teeth", "human", "male", 64, "left", "There's fourteen that you can see. I do two a day, with a broom, and some sand, and on Sunday I do the tongue, or I do where it would've been. My wife says that he won't notice. I say that he's had his mouth open for three thousand years, and the least that we can do is keep it nice.")),
    "bnc_ribs": ("bone_country", TW.NPCS["ribs"], ("Aoife Kinnell, Rib-Warden", "human", "female", 30, "down", "There's six woods, and I've got all six. They only grow in between the ribs. It's the shelter, and the lime. You get red in the first three, and gold in the next two, and nobody's ever known why the last one drops its leaves in May. I count them all in the spring. This year I had to walk further. They've got *wider*.")),
    "bnc_basin": ("bone_country", TW.NPCS["basin"], ("Meenakshi Rao, Salt-Raker", "human", "female", 42, "right", "It's the best salt in the south, this. It comes down the spine, and it dries in the hip. You rake it before the sun's up, or it'll have your eyebrows. I've got a mark on that wall for the water, and it goes up and down by about a foot, as regular as you like. It never used to do that.")),
    "bnc_hand": ("bone_country", TW.NPCS["hand"], ("Uncle Torvald Lund, of the Palm", "human", "male", 60, "right", "We're four houses and a cabbage patch. My father built here since you couldn't ask for a better windbreak, you've got a finger on every side. I used to be able to see the sunset, just there, between those two. I can't now. I thought that it was my eyes.")),
    "bnc_break": ("bone_country", TW.NPCS["break"], ("Foreman Kwame Boateng", "human", "male", 34, "right", "I had the bridge. It was my whole job. You tarred the ropes in March, and you turned the planks. It was a hundred and ninety feet, when my dad had it. The last time that I went across it I did it in one step. I've still got the tar. I don't know what you're supposed to do with the tar.")),
}
FACTIONS = {}
DEFAULT_FACTION = "steamwheedle_cartel"
CACHES = {COUNTRY: (4, 48)}
FOUND = {
    "glade": ["There's a ring of small stones here, and a ladle, and somebody's drawn a very big foot in the dust and written, 'YOU ARE HERE?'", "It's a flat white place, and it's warm. There's a dog asleep on it. She opens one eye.", "Somebody's planted a row of beans up against him. They're doing very well."],
    "behind": ["It's in behind the bone, where the wind can't get at it, wrapped in a cutter's apron.", "There's a gap here, just wide enough for an arm. You put yours in, and it's like putting it into somebody's sleeve."],
    "island": ["From up here you can see a long white curve, and then another one, and another. You nearly get it. You nearly see what it is, and then you've lost it again.", "There's a chair. It's facing the wrong way for the view. It's facing Himself."],
}
from tools.bone_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
