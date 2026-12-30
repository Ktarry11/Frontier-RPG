"""
Hjarteslag (60, step 4), the second of the last three countries (docs/thunvald_plan.md, docs/hjarteslag_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_hjarteslag.py and handbuilt_home_hjarteslag_deeps.py, the fights are combat/encounters/hjarteslag.py and the quests are tools/hjarteslag_quests.py.

THE STORY. There's a fortress on a rock, and there are chains, and there's a white country at the other end of them, and it's the loveliest place you've ever seen.
You're a good way across it before you find out what you're walking on.
"""
from tools import handbuilt_home_hjarteslag as TW

KEY, PREFIX = "hjarteslag", "hja"
LAND = "Hjarteslag"
DRUM, GILLS, HOOK = TW.DRUM, TW.GILLS, TW.HOOK
PARENT, DEEPS = LAND, "handbuilt_home_hjarteslag_deeps"
OPEN = {LAND: "handbuilt_home_hjarteslag"}
ZONE_LEVELS = {LAND: [60, 60], DRUM: [60, 60], GILLS: [60, 60], HOOK: [60, 60]}
QUEST_MAPS = {"stenhald": ("tools.handbuilt_home_stenhald", "START", None), "himmelhval:_the_heart": (None, None, ("Hjarteslag", "Himmelhval: The Heart")),
              "long_lodge": ("tools.handbuilt_caverns_lodge", "START", None), "the_three_nights": (None, None, ("The Long Lodge", "The Three Nights")), "the_three_nights:_no_lamps_lit": (None, None, ("The Long Lodge", "The Three Nights: No Lamps Lit")),
              "the_three_nights:_the_last_of_the_ground": (None, None, ("The Long Lodge", "The Three Nights: The Last of the Ground"))}
REWARD_START = 423
LIFT, QUEST_LIFT = 25, 22            # rares and bosses 85, quests 83 and 84


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


VOLT, TWINS, TEMPEST, ISGERD, TORALF, SILENCE, GNAW, THRYM = "Voltgrim, Warden of the Coils", "The Twin Strokes", "The Tempest in Irons", "Isgerd Red-Hand", "Toralf, Master of the Drum", "The Silence Between Beats", "Gnawmother", "Thrymgar, the First Hook"
ROSTER = {
    "Sky Lamprey": _m("beast_large", "th_sky_lamprey", "beast", "nature", ["Ringed Bite", "Latches On", "Slithers Through the Air"]),
    "Lantern Mite": _m("beast_fast", "th_lantern_mite", "beast", "arcane", ["Crystal Mandibles", "Blinding Carapace", "Scuttles Under Your Guard"]),
    "Cloudveil Jelly": _m("elemental_caster", "th_veil_jelly", "caster", "nature", ["Stinging Veil", "Drifting Shock", "Pulses Blue"]),
    "Pearl Ray": _m("beast_fast", "th_pearl_ray", "beast", "arcane", ["Wingtip Slash", "Dives Out of the Sun", "Barbed Tail"]),
    "Chainguard": _m("humanoid_warrior", "th_chainguard", "warrior", "physical", ["Chain-Wrapped Fist", "Holds the Link", "None Shall Cross"]),
    "Red Cutter": _m("humanoid_warrior", "th_red_cutter", "warrior", "physical", ["Flensing Sweep", "Hooked Blade", "Knows Where to Cut"]),
    "Loose Thunder": _m("elemental_bruiser", "th_loose_thunder", "warrior", "nature", ["Thunderclap Fists", "Rolls Over You", "Leaps to the Nearest Iron"]),
    "Old Barnacleback": _m("beast_large", "th_rare_barnacleback", "rare", "physical", ["Reefbreaker Claw", "Shell Like a Hillside", "Crushes the Coral", "Buries Itself and Waits"], mult=2.0),
    "Aurelisk, the Golden Ray": _m("beast_fast", "th_rare_goldray", "rare", "arcane", ["Sunlit Wing", "Turns to Light", "Golden Wake", "Stormstruck Frenzy"], mult=1.9),
    "Skarvind": _m("beast_fast", "th_rare_skarvind", "rare", "nature", ["Talons of the Gale", "Rides the Bolt Down", "Hurricane Wingbeat", "Scream of the High Wind"], mult=1.9),
    # ---------------------------------------------------------------- the Drumhold
    "Drumhold Striker": _m("humanoid_warrior", "th_drumhold_striker", "warrior", "nature", ["Storm-Hammer Swing", "On the Beat", "Lightning Down the Haft"], DRUM),
    "Monk of the Long Count": _m("humanoid_caster", "th_drum_monk", "caster", "nature", ["Six Hundred and Nine", "Low Rolling Thunder", "Doesn't Lose His Place"], DRUM),
    "Iron Thunderer": _m("elemental_bruiser", "th_iron_thunderer", "warrior", "nature", ["Piston Gauntlet", "Discharge", "Marches Straight Through"], DRUM),
    "Arcling": _m("elemental_caster", "th_arcling", "caster", "nature", ["Snapping Arc", "Jumps to Your Buckle", "Cackles"], DRUM),
    VOLT: _m("elemental_bruiser", "th_boss_voltgrim", "boss", "physical", ["Coil Lash", "Grounded Stance", "Storm in His Beard"], DRUM, 2.6),
    TWINS: _m("humanoid_warrior", "th_boss_twinstrokes", "boss", "nature", ["Half a Beat Behind", "Half a Beat Ahead", "Sparks Off the Anvil"], DRUM, 2.7),
    TEMPEST: _m("elemental_caster", "th_boss_tempest", "boss", "nature", ["Shackled Gale", "Lightning Through the Bars", "Remembers the Open Sky"], DRUM, 2.7),
    ISGERD: _m("humanoid_warrior", "th_boss_isgerd", "boss", "physical", ["Red Shield Rush", "Flensing Arc", "Wipes the Blade"], DRUM, 2.7),
    TORALF: _m("humanoid_warrior", "th_boss_toralf", "boss", "nature", ["Anchor Swing", "Forty Years on the Hammer", "Chain and Thunder"], DRUM, 2.9),
    SILENCE: _m("elemental_caster", "th_boss_silence", "boss", "shadow", ["Cold Gap", "Takes the Sound Out", "Waits"], DRUM, 2.8),
    # ---------------------------------------------------------------- the caves
    "Gill Lamprey": _m("beast_large", "th_gill_lamprey", "beast", "nature", ["Bloated Bite", "Writhes Against the Wind", "Drinks and Drinks"], GILLS),
    GNAW: _m("beast_large", "th_boss_gnawmother", "boss", "nature", ["Ruby Mandibles", "Broods Over the Fold", "Swollen Glow"], GILLS, 2.4),
    "Rust Barb": _m("elemental_bruiser", "th_rust_barb", "warrior", "physical", ["Flakes of Red Iron", "Catches and Tears", "Creaks Round to Face You"], HOOK),
    THRYM: _m("elemental_bruiser", "th_boss_firsthook", "boss", "physical", ["Barb of the First Day", "Groaning Chain", "Won't Come Out"], HOOK, 2.4),
}
HEAVY = {VOLT: "Voltaic Slam", TWINS: "Both Hammers Down", TEMPEST: "Breaks a Bar", ISGERD: "Clean to the Bone", TORALF: "Wake Up", SILENCE: "One That Doesn't Come", GNAW: "Devours the Light", THRYM: "Eight Hundred Years Deep"}
HEROIC_ONLY = (SILENCE,)
TABLES = {
    LAND: {"open_zone": {"Lantern Mite": 3, "Sky Lamprey": 3, "Pearl Ray": 3, "Cloudveil Jelly": 2}, "subzones": {
        "Ankerfast": None, "The Quiet Camp": None, "The Great Links": {"Chainguard": 5, "Sky Lamprey": 4}, "The Pale Downs": {"Sky Lamprey": 5, "Pearl Ray": 4}, "The Gold Meres": {"Pearl Ray": 5, "Lantern Mite": 3}, "The Breathing Hill": {"Pearl Ray": 5, "Cloudveil Jelly": 4}, "The Lantern Reef": {"Lantern Mite": 6, "Cloudveil Jelly": 5, "Old Barnacleback": 0},
        "The Rib Road": {"Sky Lamprey": 5, "Pearl Ray": 3, "Skarvind": 0}, "The Red Cut": {"Red Cutter": 7, "Chainguard": 2}, "The Sleeping Fin": {"Cloudveil Jelly": 5, "Pearl Ray": 4, "Aurelisk, the Golden Ray": 0}, "The Drumfield": {"Loose Thunder": 7, "Chainguard": 2}}},
}
_N = {"herb_dreamfoil": 3, "herb_golden_sansam": 3, "herb_starpetal_bloom": 4, "ore_thorium": 6}
NODES = {"hjarteslag": {"slots": 34, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Old Barnacleback": [("Reefback Bulwark", "off_hand", "of the Defender", _w("shield"), S), ("Barnacle-Crusted Gauntlets", "hands", "of the Champion", _a("plate"), S), ("Coral-Splitter", "main_hand", "of the Champion", _w("axe_1h"), S), ("Lurker's Pearl", "neck", "of the Restorer", None, H)],
    "Aurelisk, the Golden Ray": [("Cloak of the Golden Wake", "back", "of the Prophet", _a("cloth"), H), ("Aurelisk's Barb", "main_hand", "of the Tiger", _w("dagger"), A), ("Sunlit Wing Circlet", "head", "of the Hunt", _a("mail"), Y), ("Ring of Turned Light", "ring", "of the Sorcerer", None, I)],
    "Skarvind": [("Galewing Longbow", "ranged", "of the Tiger", _w("bow"), A), ("Skarvind's Crest", "head", "of the Tiger", _a("leather"), A), ("Bolt-Rider's Boots", "feet", "of the Hunt", _a("mail"), Y), ("Pinion of the High Wind", "off_hand", "of the Prophet", None, H)],
    VOLT: [("Voltgrim's Coil", "ring", "of the Invoker", None, I), ("Grounded Sabatons", "feet", "of the Defender", _a("plate"), S), ("Stormwarden's Vest", "chest", "of the Tiger", _a("leather"), A), ("Rod of the Forked Current", "ranged", "of the Invoker", _w("wand"), I)],
    TWINS: [("Hammer of the Left Stroke", "main_hand", "of the Champion", _w("mace_1h"), S), ("Hammer of the Right Stroke", "main_hand", "of the Restorer", _w("mace_1h"), H), ("Anvil-Spark Legguards", "legs", "of the Champion", _a("plate"), S), ("Bracers Worn Half a Beat Apart", "wrist", "of the Hunt", _a("mail"), Y)],
    TEMPEST: [("Robe of the Shackled Gale", "chest", "of the Invoker", _a("cloth"), I), ("Bar From the Storm Cage", "two_hand", "of the Hunt", _w("polearm"), A), ("Sash of the Open Sky", "waist", "of the Prophet", _a("cloth"), H), ("Manacle of the Tempest", "wrist", "of the Champion", _a("plate"), S)],
    ISGERD: [("Isgerd's Flensing Blade", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Red-Hand Grips", "hands", "of the Tiger", _a("leather"), A), ("Shoulderguards of the Red Work", "shoulder", "of the Champion", _a("plate"), S), ("Whetstone She Wore Down", "neck", "of the Tiger", None, A)],
    TORALF: [("Toralf's Drumhead Maul", "two_hand", "of the Berserker", _w("mace_2h"), S), ("Drummaster's Chestguard", "chest", "of the Hunt", _a("mail"), Y), ("Hood of the Long Count", "head", "of the Prophet", _a("cloth"), H), ("Toralf's Counting-Beads", "off_hand", "of the Sorcerer", None, I)],
    SILENCE: [("Staff of the Unstruck Hour", "two_hand", "of the Sorcerer", _w("staff"), I), ("Mantle of the Hush", "shoulder", "of the Restorer", _a("leather"), H), ("Band of the Gap Between", "ring", "of the Eagle", None, X), ("Soundless Blade", "main_hand", "of the Monkey", _w("dagger"), A)],
    GNAW: [("Gnawmother's Ruby Mandible", "main_hand", "of the Monkey", _w("fist_weapon"), A), ("Belt of the Swollen Glow", "waist", "of the Restorer", _a("leather"), H), ("Gillsilk Trousers", "legs", "of the Restorer", _a("cloth"), H), ("Fold-Walker's Slippers", "feet", "of the Sorcerer", _a("cloth"), I)],
    THRYM: [("Thrymgar's Barb", "two_hand", "of the Champion", _w("axe_2h"), S), ("Rust-Eaten Chain Coif", "head", "of the Hunt", _a("mail"), Y), ("Eight-Hundred-Year Link", "waist", "of the Defender", _a("plate"), S), ("Thumbprint in Iron", "ring", "of the Champion", None, S)],
}
LORE = {
    DRUM: "When her heart stops, they hit it. That's all that the Drumhold's for. They gather a whole winter's storms down there in cages, and there's a ring of monks who count, day and night, and when there's a gap that's longer than it ought to be, then a man brings down a hammer on a drumhead as wide as a field, and it goes down the chain like a thunderbolt. She's always woken up. They've done it for eight hundred years. It used to be once in a lifetime.",
    GILLS: "It's quite a big place, if you're small. It goes in and out like a tide, and it's full of soft light, and she keeps it as clean as she can. She can't reach. There's a thing that got in there, about the time that she stopped being able to dive, and it found that there was plenty to eat, and it's had young.",
    HOOK: "Nine hooks have gone in and held, and this was the first. They're all so proud of it that there's a feast day. It's supposed to come out again when it's done its work. This one never did. She's healed over it four times. It's been down there in the dark so long, with nothing but her to listen to, that it's learned how to want things.",
    VOLT: "The giants found him standing in a field at Tordenvik, with nine storms' worth of lightning in him, and he'd been standing there so long that there were birds. They asked him if he'd mind doing it indoors. He took it for a great honor. He minds the coils, and nothing goes to the Drum without going through him. He's never asked where it goes to after that.",
    TWINS: "Hrungar and Hrimgar were born nine minutes apart, and they've been nine minutes apart about everything since. It takes two to work the great hammer. One's got to lift, and one's got to let go. They haven't spoken to each other for thirty years, and they've never been out of time by more than half a beat.",
    TEMPEST: "It was the biggest storm that there ever was, and it used to come down from the roof of the world every spring, and the leviathans would come down with it, playing in the front of it like dolphins. It came looking for them. The giants had a cage ready. It can hear her from in there. It's why it never stops throwing itself at the bars.",
    ISGERD: "She's the best there's ever been. She'll tell you that it's a kindness, to have it done by somebody who knows how. She's got steady hands, and she's never made a cut that was longer than it needed to be, and she says a few words first. She doesn't look up toward the head. She's asked for a screen to be put there, and she'll cut down anybody who moves it.",
    TORALF: "He's brought her back four hundred and eleven times. He was a boy the first time, and he cried, because it had worked. He thinks that he's the only thing in the world that's keeping her alive. He hasn't had a night's sleep since his wedding. If he puts the hammer down, and she doesn't wake up, then it'll have been him. He's not a cruel man. He's the most frightened man that you'll ever meet.",
    SILENCE: "There's a gap between one beat and the next. It used to be so short that there wasn't room for anything to live in it. It's been getting longer. Something has moved in.",
    GNAW: "It was only a mite, once, and they do no harm, they keep the reef tidy. This one got in at the gills when she was too weak to shake it out, and it drank what it liked. It's the size of a barn now, and it glows like a coal, and it's got ten thousand children. It doesn't know that it's killing her. It only thinks that it's lucky.",
    THRYM: "It was forged at Glodmark in the first year, and it was given a name, like a sword. Everybody who's anybody can tell you who threw it. Nobody's been down to see how it's doing. It's got the whole weight of the chain on it, and it's the only thing that's been closer to her heart than anyone alive, and it won't be parted from it.",
}
TOWN = dict(
    map=TW, inn="hja_innkeeper", trainers={"hja_orc": ["alchemy", "herbalism"]},
    box=("mailbox_hja_innkeeper", (138, 230), "assets/tiles/market/props/mailbox_orc.png", "It's an iron mailbox, and it's chained to the wall. The chain's as thick as your leg. There's a plate on it that says, 'WE'VE NEVER LOST ANYTHING YET.'"),
    vendors={
        "hja_innkeeper": ("Gyda Thunder-in-the-Cellar", "kharad", "female", 1, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Sit anywhere that isn't sparking! We keep the ale next to the storm cellar, it gives it a bit of a kick. You'll have come to see her. Everybody ought to, once. There've been kings who've stood on that wall and wept. Have you eaten? You'll want something inside you, for when the Drum goes."),
        "hja_shop": ("Kolbein Grease-and-Rope", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "There are two hundred and forty links to a chain, and it takes a barrel of grease to every one, and they've got to be done before the frost. That's my whole living. I do ropes, potions and arrows as well. Don't go out on the Links without a rope. It isn't that you'd fall. It's that you'd be such a long time about it."),
        "hja_smith": ("Hervor Never-Broke", "kharad", "female", 3, "down", 60, True, ["whetstone", "flux_weak", "coal"],
                      "Put it on the anvil, and stand well back. I use the lightning. (She pulls a lever, and there's a crack, and your sword's glowing from one end to the other.) That's how we close a link, you can't do it with a fire. There's never been one of mine that's opened. There've been two, lately, that've *stretched*."),
    },
    people={
        "hja_captain": ("Ansgar Lord-of-the-Chain", "kharad", "male", 16, "down", "Stand up straight, stranger, and look north. Do you see that? It's the greatest deed that was ever done by any people under any sky, and it's still holding. My fathers hauled on that chain for nineteen years. When you go home, you tell them that you stood on the wall at Ankerfast, and Ansgar let you touch it."),
        "hja_striker": ("Torgils Heard-the-Gap", "kharad", "male", 42, "right", "I'm not on shift. I'm not on any shift, they've sent me home for a rest. I was the third hammer. (He hasn't shaved, and he's looking at his hands.) You've got to listen for when it stops, do you see? That's the job. Nobody ever told me how you stop *listening*."),
        "hja_child": ("Little Vigga Hums-to-It", "kharad", "female", 44, "left", "I know a secret! If you put your ear on the chain, right here on the cold bit, then you can hear somebody singing. I told my dad. He's a Chainguard. He went all red, and he said that I'd got to stop doing that, and he said it in a *whisper*."),
        "hja_orc": ("Drokga Ash-Speaker", "orc", "female", None, "up", "I'm a shaman, and I came to speak with the storms. They won't talk to me here. They've been in cages too long, and they only shout. But there's something under them, very old and very tired, and when I greet it, it says my *name*."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"hja_mender", "hja_listener", "hja_reefer", "hja_cutter", "hja_drummer", "hja_links", "hja_fin", "hja_rib"}
ELSEWHERE = {
    "hja_mender": ("hjarteslag", TW.NPCS["mender"], ("Saelith Dawnmender", "night_elf", "female", None, "down", "Please walk softly here. We're healers. There are nineteen of us, from every people that you could name, and we came up from the ground one at a time, and none of us had planned it. We'd each had the same dream. There was somebody hurt, and she was too big to see.")),
    "hja_listener": ("hjarteslag", TW.NPCS["listener"], ("Old Honu Cloudhoof", "tauren", "male", None, "left", "Sit down by me, little one. I've been by these three ponds since the spring. They're warm, and there isn't a fish in them, and they never freeze. I come here to keep somebody company. You'll see. She's only having her sleep.")),
    "hja_reefer": ("hjarteslag", TW.NPCS["reefer"], ("Ylfa Barefoot-on-the-Reef", "kharad", "female", 28, "right", "They're not plants, and they're not stones. They're somewhere in the middle. They only grow here, there's nowhere else in the whole sky that's got them, and they light up when it's getting dark, one after another. You've got to see it. My grandmother said that it's for company.")),
    "hja_cutter": ("hjarteslag", TW.NPCS["cutter"], ("Hjalmar Red-to-the-Elbow", "kharad", "male", 31, "left", "This is the Cut. Keep behind the rope. We go in along the old line, and we take it off clean, and it closes up again behind us. That's how it's supposed to go. (He's got his back to it.) It hasn't closed since the autumn. I said so. They sent us more buckets.")),
    "hja_drummer": ("hjarteslag", TW.NPCS["drummer"], ("Sister Eirun of the Count", "kharad", "female", 37, "down", "Four hundred and six, four hundred and seven. You may talk to me, I can do both. I've been counting since I was nine. It's how long there's been since the last one. It ought to be sixty. Four hundred and twelve. Would you mind very much standing somewhere else? You're on the drum.")),
    "hja_links": ("hjarteslag", TW.NPCS["links"], ("Grim Two-Hundred-and-Forty", "kharad", "male", 0, "right", "I walk it every day, there and back, and I hit each one with a hammer to hear if it's sound. That's two hundred and forty links. You get to know them. This is a good one. That's a good one. This one, here, used to be round.")),
    "hja_fin": ("hjarteslag", TW.NPCS["fin"], ("Pip Fizzlewind", "gnome", "female", None, "down", "Have you ever hang-glided off a leviathan? You *haven't*? I've done it forty-one times! There's a lift that comes up under the edge about once a minute, whoosh, and it's as regular as clockwork. I've got it on a chart. It's almost as if somebody's doing it on purpose.")),
    "hja_rib": ("hjarteslag", TW.NPCS["rib"], ("Durgan Scutestone", "dwarf", "male", None, "right", "I'm a geologist. I came up here tae date the rock. (He's sitting on the ground, with a wee hammer in his lap, and he isn't using it.) I took a core. I took it doon tae the tent, and I put it under the glass, and it had a *pulse* in it. I've no' written that up yet.")),
}
FACTIONS = {}
DEFAULT_FACTION = "the_quiet_camp"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["There's a dip in the ground here, out of the wind, and it's just the shape of somebody lying down. It's warm. The grass has been stroked all the one way.", "It's a small heap of white stones. Somebody's written on every one of them, very neatly. They all say, 'Sorry.'", "The reef's grown up in a ring, and it's all lit, blue and green, and there's nothing in the middle but one old boot, a giant's, with flowers in it."],
    "behind": ["You squeeze through between two tall pale folds, and there's room to stand up. It's quiet. There's a very slow wind, and it goes in, and it goes out.", "There's a gap in back of the coral. Somebody's hung a curtain over it, and there's a lamp in there, and it's still warm."],
    "island": ["It's one link, on its own, and it isn't joined on to anything. It's hanging there in the sky as if it had forgotten to fall. There's a nest in it.", "You've got sky on all four sides of you. Somebody's sat here before. There's a pipe, and there's a pair of spectacles, and they're pointed at her."],
}
from tools.hjarteslag_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
