"""
Stenmel (60, step 2), the third country behind Stenhald's North Door (docs/thunvald_plan.md, docs/stenmel_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_stenmel.py and handbuilt_home_stenmel_deeps.py, the fights are combat/encounters/stenmel.py and the quests are tools/stenmel_quests.py.

THE STORY. You last as long as somebody'll say your name. There's an old man in the town who's carved everyone who mattered for sixty years, and he can't remember what his wife looked like. Every morning he starts her again. Every night, when he's asleep, somebody takes away what he's done, so that he won't know.
There are four hundred of them out there in the sand now, and they've none of them got a face, and they've started trying other people's.
"""
from tools import handbuilt_home_stenmel as TW

KEY, PREFIX = "stenmel", "stm"
LAND = "Stenmel"
FACE, DUNE, REJECT = TW.FACE, TW.DUNE, TW.SPOIL
PARENT, DEEPS = LAND, "handbuilt_home_stenmel_deeps"
OPEN = {LAND: "handbuilt_home_stenmel"}
ZONE_LEVELS = {LAND: [60, 60], FACE: [60, 60], DUNE: [60, 60], REJECT: [60, 60]}
QUEST_MAPS = {"vidmark": ("tools.handbuilt_home_vidmark", "START", None)}
REWARD_START = 139
LIFT, QUEST_LIFT = 19, 16            # rares and bosses 79, quests 77 and 78


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Marble Scorpion": _m("beast_large", "th_marble_scorpion", "beast", "nature", ["Out From Under a Foot", "Tail Like a Pickax", "Clicks at You"]),
    "Bleached Jackal": _m("beast_fast", "th_bleached_jackal", "beast", "physical", ["Runs Off With Your Glove", "Somebody's Elbow in Its Mouth", "Laughs From Behind a Dune"]),
    "Chalk Vulture": _m("beast_fast", "th_chalk_vulture", "beast", "physical", ["Been Waiting for You to Sit Down", "Goes for the Nose", "Shakes Dust in Your Eyes"]),
    "Whirl of Chips": _m("elemental_caster", "th_chip_whirl", "caster", "nature", ["Takes the Skin Off", "Somebody's Fingers in It", "Round, and Round Again"]),
    "Stray Camel": _m("beast_large", "th_stray_camel", "beast", "physical", ["Spits", "Kneels on You", "Won't Be Loaded"]),
    "Statue Without a Name": _m("elemental_bruiser", "th_nameless", "warrior", "arcane", ["Asks You If You Knew It", "Gets Down Off Its Block", "Points at You, as It Was Carved To"]),
    "One That He Didn't Finish": _m("elemental_caster", "th_unfinished", "caster", "frost", ["Won't Take Her Hands Away", "Leans Down to Look at You", "Tries Yours On"]),
    "The Stag That Nobody Carved": _m("beast_fast", "th_rare_whitestag", "rare", "arcane", ["You Thought It Was Stone", "Antlers Like a Tree in January", "Over the Dune Without a Mark", "Looks Back Once"], mult=1.9),
    "The Worm in the Plinth": _m("beast_large", "th_rare_plinthworm", "rare", "nature", ["The Ground Goes Soft", "Swallows the Shoes First", "Comes Up Under the Statue", "Grinds"], mult=2.0),
    "The Hound at Somebody's Feet": _m("beast_fast", "th_rare_feethound", "rare", "physical", ["Hasn't Been Told to Stop", "Guards the Shoes", "Stone Teeth", "Sits, and Then Doesn't"], mult=1.9),
    # ---------------------------------------------------------------- Behind the Face
    "Plaster Cast": _m("elemental_bruiser", "th_plaster_cast", "warrior", "physical", ["Hasn't Quite Set", "Hollow Fist", "Cracks, and Keeps On"], FACE),
    "Passing Thought of the King's": _m("elemental_caster", "th_kings_thought", "caster", "arcane", ["In One Ear", "Thinks Poorly of You", "Loses the Thread"], FACE),
    "Mason Who Never Came Out": _m("humanoid_warrior", "th_loose_mason", "warrior", "physical", ["Still on the Clock", "Swings Where the Mark Is", "White From Head to Foot"], FACE),
    "One of the Four Hundred": _m("elemental_caster", "th_unfinished", "caster", "frost", ["Asks If It's Right", "Holds One Up to the Light", "Puts It Back on the Shelf"], FACE),
    "The Hand on the Doorstep": _m("elemental_bruiser", "th_boss_doorhand", "boss", "physical", ["Drums Its Fingers", "Turns You Over to Look", "Flicks You Off"], FACE, 2.6),
    "The Wheel That Nobody's Stopped": _m("elemental_bruiser", "th_boss_wheel", "boss", "physical", ["Sparks", "Takes an Edge Off You", "Two Hundred Years of Going Round"], FACE, 2.7),
    "The Foreman, Set in Plaster": _m("elemental_bruiser", "th_boss_foreman", "boss", "nature", ["Told Them to Wait Till It Was Dry", "Muffled Shouting", "Both Fists, Set Hard"], FACE, 2.7),
    "The King's Own Opinion": _m("elemental_caster", "th_boss_opinion", "boss", "arcane", ["Thinks Very Highly of Himself", "And Another Thing I Did", "Looks at You Out of His Own Eye"], FACE, 2.7),
    "The First of Her": _m("elemental_caster", "th_boss_firsther", "boss", "frost", ["Is It This One?", "Or This One?", "Holds Your Chin, to Keep You Still"], FACE, 2.9),
    "The Chain-Master, As He'd Like to Be Remembered": _m("elemental_bruiser", "th_boss_flattered", "boss", "physical", ["A Good Deal Taller Than He Was", "The Anchor's Real", "Chin Up"], FACE, 2.8),
    # ---------------------------------------------------------------- the caves
    "Husk the Wind Made": _m("humanoid_warrior", "th_dune_husk", "warrior", "nature", ["Got the Arm Right", "Blows Through You", "Falls Down, Gets Up Somewhere Else"], DUNE),
    "What the Wind Was Making": _m("humanoid_warrior", "th_boss_wind", "boss", "nature", ["Nearly Somebody", "The Shoulders Are Very Good", "Starts Again on the Face"], DUNE, 2.4),
    "Chip With a Cross on It": _m("elemental_bruiser", "th_reject_chip", "beast", "physical", ["Drops on Your Foot", "Sharp Side Out", "Rolls Downhill at You"], REJECT),
    "The Block That Didn't Want to Be Anybody": _m("elemental_bruiser", "th_boss_block", "boss", "physical", ["Broke Eleven Chisels", "Sits Down on the Foreman's Foot", "Would Sooner Be a Block"], REJECT, 2.4),
}
HEAVY = {"The Hand on the Doorstep": "Makes a Fist", "The Wheel That Nobody's Stopped": "Down to the Bone", "The Foreman, Set in Plaster": "Drops the Bag on You", "The King's Own Opinion": "I Was a Hundred and Ten Feet Tall", "The First of Her": "Takes Yours", "The Chain-Master, As He'd Like to Be Remembered": "Throws the Anchor",
         "What the Wind Was Making": "All of It Lets Go", "The Block That Didn't Want to Be Anybody": "Falls On You, on Purpose"}
HEROIC_ONLY = ("The Chain-Master, As He'd Like to Be Remembered",)
TABLES = {
    LAND: {"open_zone": {"Marble Scorpion": 3, "Bleached Jackal": 3, "Chalk Vulture": 2, "Whirl of Chips": 1}, "subzones": {
        "Meitilby": None, "The Avenue of Names": {"Statue Without a Name": 4, "Chalk Vulture": 4, "The Hound at Somebody's Feet": 0}, "The Quarry Steps": {"Whirl of Chips": 6, "Marble Scorpion": 3}, "The Blank Field": {"One That He Didn't Finish": 6, "Statue Without a Name": 2}, "The King's Face": {"One That He Didn't Finish": 5, "Chalk Vulture": 2, "Bleached Jackal": 2, "The Stag That Nobody Carved": 0},
        "The Reading Wall": {"Statue Without a Name": 6, "Bleached Jackal": 2}, "The Cupped Hand": {"Stray Camel": 5, "Bleached Jackal": 3}, "The Grinding Dunes": {"Marble Scorpion": 4, "Whirl of Chips": 3, "Stray Camel": 2, "The Worm in the Plinth": 0}, "The Sand Fall": {"Whirl of Chips": 5, "Chalk Vulture": 3}}},
}
_N = {"herb_dreamfoil": 2, "herb_golden_sansam": 3, "herb_mountain_silversage": 3, "ore_thorium": 6}
NODES = {"stenmel": {"slots": 34, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Stag That Nobody Carved": [("Antler-Crown of the White Dune", "head", "of the Hunt", _a("mail"), Y), ("Stride Without a Print", "feet", "of the Monkey", _a("leather"), A), ("Staff Shed in January", "two_hand", "of the Prophet", _w("staff"), H), ("Look Back, in Silver", "neck", "of the Sorcerer", None, I)],
    "The Worm in the Plinth": [("Ring Out of a Ringed Thing", "ring", "of the Tiger", None, A), ("Gullet-Ground Greatsword", "two_hand", "of the Champion", _w("sword_2h"), S), ("Plinth-Dust Leggings", "legs", "of the Invoker", _a("cloth"), I), ("Girdle It Couldn't Swallow", "waist", "of the Defender", _a("plate"), S)],
    "The Hound at Somebody's Feet": [("Collar That Says Stay", "neck", "of the Champion", None, S), ("Stone-Tooth Knuckles", "main_hand", "of the Hunt", _w("fist_weapon"), A), ("Gauntlets That Patted It", "hands", "of the Defender", _a("plate"), S), ("Blanket From Under Its Chin", "back", "of the Restorer", _a("cloth"), H)],
    "The Hand on the Doorstep": [("Thumbnail Shield", "off_hand", "of the Defender", _w("shield"), S), ("Signet Off the Third Finger", "ring", "of the Champion", None, S), ("Life-Line Wraps", "wrist", "of the Prophet", _a("cloth"), H), ("Cuff-Link Hauberk", "chest", "of the Hunt", _a("mail"), Y)],
    "The Wheel That Nobody's Stopped": [("Edge That Took Two Hundred Years", "main_hand", "of the Champion", _w("sword_1h"), S), ("Spark-Burned Gloves", "hands", "of the Monkey", _a("leather"), A), ("Grit-Polished Band", "ring", "of the Eagle", None, X), ("The Thinnest Knife There Is", "main_hand", "of the Tiger", _w("dagger"), A)],
    "The Foreman, Set in Plaster": [("Cast of the Foreman's Chest", "chest", "of the Champion", _a("plate"), S), ("Trowel, Never Washed", "main_hand", "of the Tiger", _w("mace_1h"), A), ("Half-Set Helm", "head", "of the Defender", _a("plate"), S), ("Foreman's Last Instructions", "off_hand", "of the Restorer", None, H)],
    "The King's Own Opinion": [("Robe Fit for His Own Idea of Himself", "chest", "of the Sorcerer", _a("cloth"), I), ("Scepter of the Last Word", "ranged", "of the Invoker", _w("wand"), I), ("Mantle a Size Too Grand", "shoulder", "of the Restorer", _a("cloth"), H), ("Second Thoughts, on a Chain", "neck", "of the Restorer", None, H)],
    "The First of Her": [("Mask That Isn't Anybody", "head", "of the Monkey", _a("leather"), A), ("Hands She Won't Take Away", "hands", "of the Restorer", _a("cloth"), H), ("Eilif's First Chisel", "main_hand", "of the Hunt", _w("dagger"), Y), ("Shoulder He Got Right", "shoulder", "of the Champion", _a("plate"), S)],
    "The Chain-Master, As He'd Like to Be Remembered": [("Flattering Breastplate", "chest", "of the Defender", _a("plate"), S), ("Anchor He Never Lifted", "two_hand", "of the Champion", _w("mace_2h"), S), ("Jaw-Guard of a Braver Man", "head", "of the Hunt", _a("mail"), Y), ("Boots With Two Inches in Them", "feet", "of the Tiger", _a("leather"), A)],
    "What the Wind Was Making": [("Nearly a Cloak", "back", "of the Hunt", _a("cloth"), Y), ("Sword That's Mostly Breeze", "main_hand", "of the Monkey", _w("sword_1h"), A), ("Slippers Smoothed From the Inside", "feet", "of the Invoker", _a("cloth"), I), ("Hum in a Shell", "off_hand", "of the Prophet", None, H)],
    "The Block That Didn't Want to Be Anybody": [("Eleventh Chisel, Bent", "main_hand", "of the Champion", _w("axe_1h"), S), ("Square Pauldrons, No Pattern", "shoulder", "of the Defender", _a("plate"), S), ("Chalk-Crossed Bracers", "wrist", "of the Hunt", _a("mail"), Y), ("Very Small Block, on a Ring", "ring", "of the Prophet", None, H)],
}
LORE = {
    FACE: "King Bragi the Tall had himself carved lying down, so that he'd be able to look at the sky. It took sixty years, and he'd died in the second one. It's only the face that's left above the sand. It was hollow, to save on the carting, and the masons lived in it. There's somebody living in it now. She's been putting up shelves.",
    DUNE: "The wind's been wearing people away in Stenmel for four thousand years. You'd think that it'd get tired of it. About two hundred years ago it got in under the biggest dune, and it couldn't find its way out, and it had a think. It's been trying to put one back.",
    REJECT: "A good block rings when you hit it. If it doesn't ring, then it gets a chalk cross and it goes in the pile. They're not proud of the pile. There's one at the back that rang like a bell, and it was the best block that ever came out of the ground, and it's got eleven chisels broken off in it.",
    "The Hand on the Doorstep": "King Bragi was meant to have both of his hands folded on his chest. There was only the money for one. It lies where it dropped, just inside of his bottom lip, as if he were about to say something and he'd thought better of it. It's been drumming its fingers for a very long time. It'd like to know who you think you are.",
    "The Wheel That Nobody's Stopped": "It was there to keep the chisels sharp. The last mason put his chisel down one evening, and he went home, and he was going to come back in the morning and finish the ear. He left the wheel running. It's had nothing to sharpen for two hundred years, so it's been sharpening itself.",
    "The Foreman, Set in Plaster": "He'd told them, and he'd told them. You mix it, and you stand back, and you *wait*. Somebody asked him to hold the end of something. By the time that anybody had noticed that he wasn't shouting any longer, he'd gone off as hard as a rock. He's still got plenty to say. It's all coming out through the nose.",
    "The King's Own Opinion": "If you carve a man's head big enough, and you leave it hollow, then some of what he thought of himself will stay in there. It goes from one side to the other. It lives in the left eye mostly, since you get the better view. It's a hundred and ten feet tall, and it won all of its battles, and it's never been able to find out why nobody comes.",
    "The First of Her": "He made the first one the week after the funeral, and she was so nearly right. He'd got the shoulders. He'd got how she stood. He got to the face, and he picked up the chisel, and it wasn't there. She walked out into the sand by herself that night. She doesn't want to hurt anybody. She only wants to know what she looked like, so she's been trying them on.",
    "The Chain-Master, As He'd Like to Be Remembered": "This is Grim, who forged the chain and put it on. He was a short man with a bad chest, and he sent this one back eleven times. 'Taller,' he said. 'And do something about the face. I look as if I'm sorry.' So they did something about the face. The other one's still down there somewhere, the one that they did first.",
    "What the Wind Was Making": "It had only ever taken things off. It didn't know how you put them on. It's got a bit of a soldier from the north dune, and it's got an arm from somewhere, and the shoulders are really very good. It keeps on having to start the face again. It's worked out that it's the face that people mind about.",
    "The Block That Didn't Want to Be Anybody": "It was going to be a queen. She'd been drawn on it in chalk, and the band was booked. The first chisel broke, and the second one broke, and the third one went through somebody's hat. It isn't cracked. It isn't flawed. It just likes being a block. It thinks that there are a great many people already.",
}
TOWN = dict(
    map=TW, inn="stm_innkeeper", trainers={"stm_dwarf": ["mining", "jewelcrafting"]},
    box=("mailbox_stm_innkeeper", (116, 146), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. It's been carved out of one white block, and somebody's given it a very small, very kind face, just under the slot."),
    vendors={
        "stm_innkeeper": ("Gudfinna Shakes-the-Sheets", "kharad", "female", 2, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "You'll want to bang your boots on the step. That's probably somebody's uncle, but you can't be thinking about it, or you'd never sweep. It gets in the beds, and it gets in the bread. You get used to a bit of a crunch. I do a very good soup, and I strain it twice."),
        "stm_shop": ("Hemming Hat-and-Veil", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "It's hats, and it's something to put across your face, and it's a little brush to do your eyes with. And I've got a line in name-cards. You put your name on one, and you give it to somebody that you like, and they've got to say it once a day. I've got four hundred and six customers who're still *up* because of my cards."),
        "stm_smith": ("Jorgunn Tempers-the-Points", "kharad", "female", 3, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "I do chisels, about ninety a week. He gets through more than the rest of them put together, does Eilif, he'll have four before dinner. I've stopped charging him. You just put it down there, and I'll see to it. Mind that one, it's hot. That one as well."),
    },
    people={
        "stm_carver": ("Eilif Good-Likeness", "kharad", "male", 9, "down", "What a lovely morning! I'm starting a new one today. It's my wife. I don't know why I've never done her, I've done everybody else. I've got the block, and I've got the light. You've got a good forehead. Do you mind? Would you just turn to the left?"),
        "stm_apprentice": ("Dalla Sweeps-Up", "kharad", "female", 17, "right", "Keep your voice down, he's got ears like a cat. I'm his apprentice. I sharpen, and I carry, and I sweep up. I'm twenty-four next week. I don't know why I told you that. I've not had very much sleep."),
        "stm_dwarf": ("Orla Fairstone", "dwarf", "female", None, "left", "Would ye listen to that? *Ting.* That's a sound block. I came up here tae show them how it's done, and I've no' opened my mouth in a month. They can take a hair off an eyelash wi' a hammer as big as I am. I went and I sat on somebody's boot, and I had a wee cry."),
        "stm_undead": ("Cornelius Ash", "undead", "male", None, "right", "I'm having myself done. I've no nose, you see, and I thought that they might let me choose one. I've been looking at noses on the Avenue for a week. There used to be a very fine one on the fourth from the left. It was there on Tuesday."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"stm_avenue", "stm_read", "stm_blank", "stm_face", "stm_hand", "stm_dunes", "stm_fall"}
ELSEWHERE = {
    "stm_avenue": ("stenmel", TW.NPCS["avenue"], ("Torbrand Says-the-Names", "kharad", "male", 6, "up", "Good morning, Hallgrim Ox-Lifter! And a very good morning to Asta Who Held the Pass! (He takes his hat off to each of them.) I do this side in the morning, and that side after my dinner. It's two hundred and twelve. If I had a cold, then we'd lose somebody.")),
    "stm_read": ("stenmel", TW.NPCS["read"], ("Steinvor Reads-Aloud", "kharad", "female", 37, "up", "'Egil, who was good with bees, and another Egil, and Thorey, who laughed at the wrong time.' It's the wall for people who didn't do anything. I mean that they only *lived* here. You can't have a statue for that. So we put them on the wall, and one of us comes out and reads it.")),
    "stm_blank": ("stenmel", TW.NPCS["blank"], ("Gest Row-Keeper", "kharad", "male", 44, "right", "They're only spares. You rough out the body, and you wait until somebody's done something. I keep them in their rows. There were twenty-four last night. I count them when I put the lamp out, and I count them when I light it. I'd sooner that you didn't ask me what I got this morning.")),
    "stm_face": ("stenmel", TW.NPCS["face"], ("Sigvor Lip-Climber", "kharad", "female", 43, "right", "I look after his Majesty. I do his nostrils in the spring, and I keep the birds out of his eyes. There's a light on in there. He's *dead*, he's been dead for four hundred years, and he's a statue. So I'd like to know who it is that's humming.")),
    "stm_hand": ("stenmel", TW.NPCS["hand"], ("Bardi Water-Carrier", "kharad", "male", 25, "right", "There's only the one well, and it's in a hand. They say that she was asked what she'd like, and she said, 'I don't mind about the rest of me. I'd just like to be useful.' She's never been dry. She's the only one that the wind goes round.")),
    "stm_dunes": ("stenmel", TW.NPCS["dunes"], ("Hild Sand-Sifter", "kharad", "female", 28, "left", "I've got three ears, and most of a knee. You go through it with a sieve, and you see what you've got. I'm not selling it! I put them in a box, with cotton wool. If you've got enough of somebody then you can nearly tell who it was. I got a whole hand, once. It was holding another hand.")),
    "stm_fall": ("stenmel", TW.NPCS["fall"], ("Old Finnvard", "kharad", "male", 7, "right", "Come and stand here. It makes a hiss, can you hear it? It goes over there, and it just goes. It's been going since I was a lad, it's about a cartload in a day. My son says that it must be coming down on somebody. I said, 'Well, then they've got a bit of all of us.'")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["There's a very small statue in here, no higher than your knee. It's of a cat. Somebody's written 'GOOD' on it, and they've run out of room.", "It's a hollow between two dunes, and it's out of the wind. Somebody's drawn round their own two feet in the sand. They've not been blown away.", "There's a stool, and there's a half-done face on a block, and it isn't very good. There's a note. It says 'Don't tell Eilif that I'm having a go.'"],
    "behind": ["It's round on the shady side, where the sand's cold. There's something square in it.", "You go in behind the big stone foot, and there's just room for you, and for something that somebody didn't want found."],
    "island": ["It's the top of somebody's head. You can see it when you've brushed it off. It's a good place for a sit-down, and it looks as if a lot of people have thought so.", "From up here you can see the lines in the sand, all the way out, like the grain in a plank."],
}
from tools.stenmel_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
