"""
The Colorless Country (43-46), with the town of Motley, the Vat House and two caves. Only for somebody who's prestiged. Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_colorless.py and
handbuilt_home_colorless_deeps.py, the fights are combat/encounters/colorless.py, the quests are tools/colorless_quests.py, and the plan is docs/colorless_country_brief.md.

THE STORY. It's dyers' country, and the color's going out of it. It isn't dying. It's running downhill, in three thin streams, out of the last three rings of standing stones, and it all goes to the Vat House, where there's one bolt of cloth on
the loom, and it's drinking. Isaure Vell promised her daughter a dress with every color in it. She can't stop weaving, because she thinks that when she does it'll get up and go and look for more. She's right.

WHAT NOBODY KNOWS. Who put the stones up, or how they knew.
"""
from tools import handbuilt_home_colorless as TW

KEY, PREFIX = "colorless", "clr"
COUNTRY = "The Colorless Country"
VATS, WARREN, OCHRE = "The Vat House", "The Hare Warren", "The Ochre Pit"
PARENT, DEEPS = COUNTRY, "handbuilt_home_colorless_deeps"
OPEN = {COUNTRY: "handbuilt_home_colorless"}
ZONE_LEVELS = {COUNTRY: [43, 46], VATS: [45, 47], WARREN: [44, 45], OCHRE: [45, 46]}
QUEST_MAPS = {"forgotten_coast": ("tools.handbuilt_feralas_forgotten_coast", "START", ("The Forgotten Coast",))}
REWARD_START = 91


def _m(template, lo, hi, sprite, shape, school, names, where=COUNTRY, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    # ---------------------------------------------------------------- the Colorless Country
    "Paled Stag": _m("beast_large", 43, 44, "cc_paled_stag", "beast", "physical", ["Lowers Its Head", "Grey Antlers", "Gone Before You Saw It"]),
    "Washed-Out Wolf": _m("beast_fast", 43, 44, "cc_washed_wolf", "beast", "physical", ["Grey Teeth", "Hamstring", "Calls the Others"]),
    "Owl Gone White": _m("beast_fast", 43, 44, "cc_grey_owl", "beast", "physical", ["Comes Down Without a Sound", "Rakes", "Turns Its Head Right Round"]),
    "Boxing Hare": _m("beast_fast", 44, 45, "cc_chalk_hare", "beast", "physical", ["Boxes Your Ears", "Kicks", "Sits Very Still"]),
    "Flint-Back": _m("elemental_bruiser", 44, 45, "cc_flint_back", "bruiser", "nature", ["Struck Spark", "Shoulder of Chalk", "Sheds an Edge"]),
    "Madder Root, Dug Up": _m("elemental_bruiser", 44, 45, "cc_madder_root", "bruiser", "nature", ["Red to the Elbow", "Pulls You In", "Three Years in the Ground"]),
    "Picker With Red Hands": _m("humanoid_rogue", 44, 45, "cc_red_picker", "warrior", "physical", ["Hooked Knife", "Bag Over Your Head", "Shares Nothing"]),
    "Weld Bee": _m("vermin_sneaky", 44, 45, "cc_weld_bee", "beast", "nature", ["Sting", "Yellow Dust", "In Your Sleeve"]),
    "Straw Man, Still Yellow": _m("elemental_bruiser", 44, 45, "cc_straw_man", "bruiser", "physical", ["Swings Its Sickle", "Chaff in Your Eyes", "Falls On You"]),
    "Woad-Painted Raider": _m("humanoid_caster", 45, 46, "cc_woad_raider", "caster", "frost", ["Blue to the Neck", "Cold Spell", "Paints Your Face"]),
    "Heron, Bluer Than It Was": _m("beast_fast", 45, 46, "cc_blue_heron", "beast", "frost", ["Spears a Frog", "Stands on One Leg", "Long Beak"]),
    "Runoff, Unmixed": _m("elemental_bruiser", 45, 46, "cc_runoff", "bruiser", "arcane", ["Gets On Everything", "Slops", "Three Colors and None of Them Mixed"]),
    "Drowned Dyer": _m("undead_basic", 45, 46, "cc_drowned_dyer", "bruiser", "shadow", ["Wrings Her Hands", "Wet Apron", "Asks for Her Basket Back"]),
    "Nobody in Particular": _m("undead_basic", 45, 46, "cc_nobody", "bruiser", "shadow", ["Forgets Your Name", "Goes Through You", "Isn't There"]),
    "The Hart With the Banners On": _m("beast_large", 44, 44, "cc_rare_stag", "rare", "arcane", ["Antlers Full of Ribbon", "Tosses You", "Shakes Its Colors Out", "Bolts"], mult=1.7),
    "Grandmother Dust": _m("vermin_sneaky", 45, 45, "cc_rare_moth", "rare", "nature", ["Wings Like a Shut Door", "Powder", "Eats Your Cuffs", "Goes For the Lamp"], mult=1.7),
    "The Rook Who Stole Purple": _m("beast_fast", 46, 46, "cc_rare_rook", "rare", "shadow", ["Beak Like a Pair of Shears", "It's Mine Now", "Struts", "Up on the Roof With It"], mult=1.7),
    # ---------------------------------------------------------------- the Vat House
    "Vat Hand, Bleached Through": _m("humanoid_warrior", 45, 46, "cc_vat_hand", "warrior", "physical", ["Long Paddle", "Lye", "Works Through It"], VATS),
    "Bleached Guard": _m("humanoid_warrior", 45, 46, "cc_bleached_guard", "warrior", "physical", ["Halberd", "Shuts the Door on You", "Nobody Goes In"], VATS),
    "Lint": _m("elemental_caster", 45, 46, "cc_lint", "caster", "shadow", ["In Your Mouth", "Drifts", "Clings"], VATS),
    "Loom Spider": _m("vermin_sneaky", 46, 47, "cc_loom_spider", "beast", "nature", ["Good Strong Thread", "Bites Through It", "Ties You Off"], VATS),
    "What Settled in the Red Vat": _m("elemental_bruiser", 46, 46, "cc_boss_red_vat", "boss", "fire", ["Ladleful", "Won't Wash Out", "Comes to the Boil"], VATS, 2.5),
    "The Mordant": _m("elemental_bruiser", 46, 46, "cc_boss_mordant", "boss", "nature", ["Eats Through Your Glove", "Burns", "Sharp Smell"], VATS, 2.5),
    "Blue-Handed Orrin": _m("humanoid_caster", 46, 46, "cc_boss_orrin", "boss", "frost", ["Pushes You Down With the Pole", "Cold to the Elbow", "Doesn't Hear You"], VATS, 2.5),
    "Isaure Vell, Master Dyer": _m("humanoid_caster", 47, 47, "cc_boss_vell", "boss", "shadow", ["Bodkin", "Loose End", "Won't Look Round"], VATS, 2.6),
    "The Cloth of Every Color": _m("elemental_caster", 47, 47, "cc_boss_cloth", "boss", "arcane", ["Yard After Yard", "Lies Down on You", "Every Color but Yours"], VATS, 2.8),
    "The Moth That Found It": _m("vermin_sneaky", 47, 47, "cc_boss_moth", "boss", "nature", ["Wing Like a Slammed Shutter", "Chews", "Flaps at the Lamp"], VATS, 2.7),
    # ---------------------------------------------------------------- the caves
    "Warren Hare": _m("beast_fast", 44, 45, "cc_warren_hare", "beast", "physical", ["Both Back Feet", "Round the Corner", "Nips"], WARREN),
    "Chalk Sentry": _m("elemental_bruiser", 44, 45, "cc_flint_back", "bruiser", "nature", ["Leans on You", "White Dust", "Doesn't Blink"], WARREN),
    "Old Jack, Who's Always Been White": _m("beast_large", 45, 45, "cc_boss_hare", "boss", "physical", ["Cuffs You", "Torn Ear", "Seen Your Sort Before"], WARREN, 2.4),
    "Digger, All Clay": _m("elemental_bruiser", 45, 46, "cc_ochre_digger", "bruiser", "nature", ["Handful of Yellow", "Slumps", "Keeps Digging"], OCHRE),
    "Picker Down the Pit": _m("humanoid_rogue", 45, 46, "cc_red_picker", "warrior", "physical", ["Pickaxe", "Kicks the Lamp Over", "Found It First"], OCHRE),
    "What They Dug Past": _m("elemental_bruiser", 46, 46, "cc_boss_ochre", "boss", "nature", ["Fist of the Hill", "Warm From Underneath", "Was Here First"], OCHRE, 2.4),
}
HEAVY = {"What Settled in the Red Vat": "All of It Comes Up", "The Mordant": "Down to the Bone", "Blue-Handed Orrin": "The Long Pole", "Isaure Vell, Master Dyer": "Shears", "The Cloth of Every Color": "Folds You Up", "The Moth That Found It": "Comes Down Like a Tent",
         "Old Jack, Who's Always Been White": "Runs Straight At You", "What They Dug Past": "Shuts the Tunnel"}
HEROIC_ONLY = ("The Moth That Found It",)
TABLES = {
    COUNTRY: {"open_zone": {"Paled Stag": 4, "Washed-Out Wolf": 4, "Owl Gone White": 2}, "subzones": {
        "Motley": None, "The Pale Wood": {"Washed-Out Wolf": 5, "Owl Gone White": 4, "Paled Stag": 2, "The Hart With the Banners On": 0}, "The Madder Ring": {"Madder Root, Dug Up": 5, "Picker With Red Hands": 4}, "The Weld Ring": {"Weld Bee": 5, "Straw Man, Still Yellow": 4},
        "The Woad Ring": {"Woad-Painted Raider": 5, "Heron, Bluer Than It Was": 4}, "The Chalk Downs": {"Boxing Hare": 5, "Flint-Back": 4, "Grandmother Dust": 0}, "The Blank": {"Nobody in Particular": 6, "Owl Gone White": 1}, "The Run": {"Runoff, Unmixed": 5, "Drowned Dyer": 5, "The Rook Who Stole Purple": 0}}},
}
_N = {"herb_goldthorn": 3, "herb_khadgars_whisker": 2, "herb_wintersbite": 2, "ore_mithril": 3, "ore_iron": 2, "ore_gold": 2, "ore_coal": 1}
NODES = {"colorless_country": {"slots": 26, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Hart With the Banners On": [("Ribbon Off the Left Antler", "waist", "of the Prophet", _a("cloth"), H), ("Tine With a Banner On", "main_hand", "of the Tiger", _w("dagger"), A), ("Hart-Hide Leggings", "legs", "of the Monkey", _a("leather"), A), ("Bannered Shoulders", "shoulder", "of the Eagle", _a("plate"), X)],
    "Grandmother Dust": [("Coat With Four Holes in It", "chest", "of the Sorcerer", _a("cloth"), I), ("Powder-Grey Cloak", "back", "of the Defender", _a("cloth"), S), ("Lamp She Kept Coming To", "off_hand", "of the Restorer", None, H), ("Chewed Cuffs", "wrist", "of the Eagle", _a("mail"), Y)],
    "The Rook Who Stole Purple": [("The Last of the Purple", "ring", "of the Invoker", None, I), ("Shear-Beak", "main_hand", "of the Champion", _w("sword_1h"), S), ("Rook's Good Bow", "ranged", "of the Hunt", _w("bow"), A), ("Feathered Cowl", "head", "of the Prophet", _a("leather"), H)],
    "What Settled in the Red Vat": [("Ladle for the Red Vat", "main_hand", "of the Champion", _w("mace_1h"), S), ("Gloves, Red for Good", "hands", "of the Sorcerer", _a("cloth"), I), ("Madder-Dyed Jerkin", "chest", "of the Tiger", _a("leather"), A), ("Rim Off the Vat", "off_hand", "of the Defender", _w("shield"), S)],
    "The Mordant": [("Etched Breastplate", "chest", "of the Defender", _a("plate"), S), ("Alum Charm", "neck", "of the Prophet", None, H), ("Wand With a Bitten End", "ranged", "of the Invoker", _w("wand"), I), ("Boots With No Soles Left", "feet", "of the Monkey", _a("mail"), A)],
    "Blue-Handed Orrin": [("Orrin's Long Pole", "two_hand", "of the Restorer", _w("staff"), H), ("Blue to the Elbow", "hands", "of the Eagle", _a("mail"), Y), ("Belt He Hung His Keys On", "waist", "of the Eagle", _a("plate"), X), ("Hood for the Fumes", "head", "of the Tiger", _a("leather"), A)],
    "Isaure Vell, Master Dyer": [("Master Dyer's Shears", "main_hand", "of the Tiger", _w("dagger"), A), ("Thimble", "ring", "of the Sorcerer", None, I), ("Sleeves Rolled Up", "wrist", "of the Prophet", _a("cloth"), H), ("Measuring Tape, Knotted", "neck", "of the Champion", None, S)],
    "The Cloth of Every Color": [("Robe From the Last Row", "chest", "of the Prophet", _a("cloth"), H), ("One Yard of Every Color", "back", "of the Monkey", _a("cloth"), A), ("Loom Beam", "two_hand", "of the Champion", _w("mace_2h"), S), ("Selvage-Bound Wand", "ranged", "of the Sorcerer", _w("wand"), I)],
    "The Moth That Found It": [("Wing-Scale Mantle", "shoulder", "of the Sorcerer", _a("cloth"), I), ("Moth-Fur Boots", "feet", "of the Tiger", _a("leather"), A), ("Feeler Hoop", "neck", "of the Prophet", None, H), ("Pauldrons With the Green Eaten Out", "shoulder", "of the Defender", _a("plate"), S)],
    "Old Jack, Who's Always Been White": [("Jack's Torn Ear", "neck", "of the Tiger", None, A), ("Hare-Fur Hood", "head", "of the Prophet", _a("cloth"), H), ("Back-Foot Greaves", "feet", "of the Champion", _a("plate"), S), ("Warren-Dug Gloves", "hands", "of the Eagle", _a("mail"), Y)],
    "What They Dug Past": [("Pick That Went Through", "main_hand", "of the Champion", _w("axe_1h"), S), ("Clay-Baked Shield", "off_hand", "of the Defender", _w("shield"), S), ("Ochre-Handed Wraps", "wrist", "of the Monkey", _a("leather"), A), ("Oldest Red There Is", "ring", "of the Invoker", None, I)],
}
LORE = {
    VATS: "There were forty vats going in the good years, and you could tell what day it was by the color of the river. There's one loom left working. Everything that ever leaked out of the hills has gone in at the back door, and none of it's come out of the front.",
    WARREN: "The hares were always white, up on the chalk. It's everybody else who's had to get used to it. They've been watching the rest of the country come round to their way of looking, and they're not sure that they like the company.",
    OCHRE: "It's the oldest color there is, and you only have to dig. People were painting their dead with it before anybody'd planted a field. It's never faded down there. The diggers used to say that it was too stubborn to notice.",
    "What Settled in the Red Vat": "Madder wants three years in the ground and a week in the pot, and you mustn't ever let it boil. Nobody's skimmed this one for four years. It's boiled dry, and it's filled up again, and there's something in the bottom that's had time to think.",
    "The Mordant": "It's the stuff that makes a color stay. The name means that it bites. You're only supposed to use a spoonful, and you wear gloves, and you don't breathe in. They tipped the whole barrel in, at the end, because nothing would stay.",
    "Blue-Handed Orrin": "Woad comes out of the vat green, and it goes blue in the air while you're looking at it. Orrin loved that. He put his arms in every day for fifty years. He'd told Isaure that it was only cloth, and that she should leave it, and then he went down to his vat one last time, and he stayed under.",
    "Isaure Vell, Master Dyer": "Her daughter was sixteen, and there was going to be a dance. She said, 'I'll make you one with every color in it,' the way that you do. It was a good piece of cloth. It's just that it never seemed to be finished, and every morning there was a bit less red in the world.",
    "The Cloth of Every Color": "It was only ever made to be looked at. Nobody can look at it for long. It's got the hills in it, and the sky from before, and the spots off the ladybirds. It isn't wicked, any more than a sponge is. It wants to be finished, and there's one white corner.",
    "The Moth That Found It": "There's a moth for every cloth. It came in at the skylight one night because it had seen a light, and there it was: the best dinner in the world, forty yards of it, on a roller. It's been rationing itself. It does a color a year.",
    "Old Jack, Who's Always Been White": "He's got a torn ear, and he's got a bad temper, and he's older than the stones. The dyers used to leave a cabbage out for him. When the grey came up the hill as far as the chalk it stopped, and he was sitting there, and he hadn't moved.",
    "What They Dug Past": "They were following the red. It gets better the deeper you go. They came to a place where it was warm, and soft, and the shape of a hand, and the foreman said to go round it. They did go round it. It woke up anyway.",
}
TOWN = dict(
    map=TW, inn="clr_innkeeper", trainers={"clr_tailor": ["tailoring"], "clr_troll": ["herbalism", "alchemy"], "clr_bees": ["cooking"]},
    box=("mailbox_clr_innkeeper", (102, 170), "assets/tiles/market/props/mailbox_orc.png", "This is the mailbox. It's been painted eleven times, in eleven colors, and you can see every one of them where it's chipped."),
    vendors={
        "clr_innkeeper": ("Innkeeper Benoit Carlier", "human", "male", 34, "down", 44, False, ["meal_kodo_ribs", "drink_birch_wine", "hunters_brace_platter", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Come in, and mind the doorstep, it's wet. It's orange today. You pay with money, or else you can pay with something that's got a color in it, and I'd sooner have the second. There's a man upstairs who's had a week's board for a pair of green socks. I can bind your hearth here."),
        "clr_shop": ("Pilar Santacruz, Odds and Buttons", "human", "female", 36, "left", 44, False, ["healing_potion_mega", "mana_potion_mega", "parchment", "vial_empty", "broadhead_arrows", "quarrel_bolts", "beast_lure"],
                     "Everything on this side's grey, and it's half price. Everything on that side's got a bit of something in it. That's a red button, look. There's only the one. I've been offered a horse for it, and I said that I'd think about it, and I haven't thought about anything else since."),
        "clr_smith": ("Hrolf Coldiron, Smith", "dwarf", "male", 21, "left", 44, True, ["whetstone", "flux_weak", "coal"],
                      "I don't know what the fuss is about. Iron's always been grey, and it's a grand honest color. I'll tell you the one that I miss, though, and it's the fire. I've to guess if it's hot enough. I hold my hand over it, like an apprentice."),
    },
    people={
        "clr_mayor": ("Mayor Odalys Fontaine", "human", "female", 47, "down", "Welcome to Motley. You're looking at the wall, everybody does. When people heard that there was a town that still had some, they came, and they'd each brought a bit with them. There was somebody's front door, and a child's boat, and half of a flag. We put it all up. It was meant to be until they'd found somewhere to live."),
        "clr_daughter": ("Mireille, in Grey", "human", "female", 23, "right", "I'm twenty, and I've got four grey dresses, and I made them all myself. People tell me that I must miss it, and I say yes, because it's easier. There was a blue bowl that I used to have. I can remember that it was blue. I can't remember what that was *like*."),
        "clr_painter": ("Chidi Okonjo, Who Paints the Door", "human", "male", 44, "left", "I paint the inn's doorstep every morning, and by the next one it's gone. It goes down the hill, you know, in the night. I've sat up and watched it. It slides off the step and it goes away along the gutter, ever so quietly, like a cat. So I don't get upset. I know where it is. It's just not here."),
        "clr_troll": ("Zal'amari of the Dye Pots", "troll", "female", 16, "up", "You need red, you come to Zal'amari. I got it off a beetle, a hundred t'ousand beetles, back home on de cactus. Dey t'ink I'm crazy, bringin' dat jar across de sea. Now look at dem. Dey come by an' dey ask me, very quiet, if dey can jus' look at it for a minute."),
        "clr_undead": ("Alasdair Mould, Forsaken", "forsaken", "male", 19, "left", "I'll be frank with you, it's a relief. I look at myself in the glass here, and I look like everybody else. A lady took my arm last week, on the hill, because she'd mistaken me for her brother. We went on for quite a way before either of us said anything."),
        "clr_child": ("Nadia Haddad, Tavi's Mother", "human", "female", 58, "down", "He asks me about your hair. I don't mean what it's like, he wants to know what the color's *called*. He's only four. I told him that they're all just hair, and he wasn't having it. I told him that there used to be hundreds of them, and he thought about that all through his dinner, and he said, 'Where did you put them all?'"),
        "clr_bees": ("Sister Oda, Who Keeps the Bees", "tauren", "female", 14, "right", "The bees still go up to the yellow ring every morning. They can't see grey flowers, so they fly straight over all of them. I follow them with my hand up, like this, to keep the sun off. If you ever want to know where there's some color left, then you ask somebody who's hungry for it."),
        "clr_tailor": ("Bertil Sund, Journeyman Weaver", "human", "male", 39, "left", "I was at the Vat House for nine years. I had the loom next to hers. There were forty of us, and we'd sing. I came away the day that I went to change my thread, and I'd picked up the green, and it was grey before I'd got the end through the needle. I looked over, and she hadn't stopped."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"clr_madder", "clr_weld", "clr_woad", "clr_wood", "clr_downs"}
ELSEWHERE = {
    "clr_madder": ("colorless_country", TW.NPCS["madder"], ("Goodwife Tamsin, of the Red Field", "human", "female", 50, "down", "Mind the plants, they're three years old. You can't hurry madder. You put it in the ground, and you go away and have a couple of children, and then you come back and dig it up. I was planning to dig this lot in the autumn, and I'm frightened to. It's holding on to the red, down there. I can feel it.")),
    "clr_weld": ("colorless_country", TW.NPCS["weld"], ("Yusuf Demirci, of the Yellow Hill", "human", "male", 28, "right", "It's such a cheerful color, isn't it? I've been up here for four years with nothing to look at but yellow, and I'd like you to know that I'm *extremely* cheerful. I've started to dream in it. If you've got anything on you that's green, then I'd be glad to sit near it for a while.")),
    "clr_woad": ("colorless_country", TW.NPCS["woad"], ("Ishbel MacAra, of the Blue Hollow", "human", "female", 55, "left", "My people went to war painted with this. It stops a cut from going bad, and it frightens the Romans. Those lads down in the reeds have remembered the second part. They think that if they're blue enough then they'll be the last ones left. I'm on their side, really. I only wish that they'd stop hitting folk.")),
    "clr_wood": ("colorless_country", TW.NPCS["wood"], ("Eskil Bjornholt, Forester", "human", "male", 63, "right", "I used to know every tree in here by its green. You'd not think that there was a difference, and there were *dozens*. I go by the bark now, and I put my hand on them. They're not dead. People come in here and they lower their voices, and I tell them, 'They're only pale. You'd be pale.'")),
    "clr_downs": ("colorless_country", TW.NPCS["downs"], ("Annis Flint, Shepherd", "human", "female", 31, "down", "It's no different up here, and that's a fact. It was white grass and white sheep and white hares when I was a girl, and we used to be a bit ashamed of it. We'd look down at the red and the yellow and the blue. Now they all come up here for a walk, because it looks like it's meant to.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {COUNTRY: (4, 45)}
FOUND = {
    "glade": ["There's a child's top lying here, and it's still got one red stripe on it.", "Somebody's buried a paint tin, and they've put a stone on it, and they've come back since to check.", "There's one buttercup, right in the middle, and there are a great many footprints round it, and nobody's picked it."],
    "behind": ["There's a crack in behind the stone, and it's got a scrap of blue stuffed down it, out of the way.", "It's in among the roots, wrapped up in a grey blanket, and what's in the blanket isn't grey."],
    "island": ["You can see the whole bowl from here, and all three of the streams, and how they're all going the one way.", "Somebody's sat here with a box of chalks, and they've worn every one of them down to the end except for the white."],
}
from tools.colorless_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
