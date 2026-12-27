"""
The World Below the World (37-40), with the town of the Other Crossroads, the Well of Embers and two caves. Only for somebody who's prestiged five times. Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_under.py and
handbuilt_home_under_deeps.py, the fights are combat/encounters/world_below.py, the quests are tools/under_quests.py, and the plan is docs/world_below_brief.md.

THE STORY. It's the Barrens from underneath, and the stars are the fires of the people overhead. There's one of everybody down here, sole to sole with them, and when somebody dies it's let go. There's been too much dying. A khan who was let go has found out
that he can put his hand over a star and be warm, and up above the camp doesn't wake up. It's put a stop to, and then the Crossroads lights a fire for the rest of them, with nobody at it.

WHAT NOBODY KNOWS. What's further down.
"""
from tools import handbuilt_home_under as TW

KEY, PREFIX = "under", "wbw"
BELOW = "The World Below the World"
EMBERS, DEEP, HERD = "The Well of Embers", "The Deepest Well", "The Kodo Road"
PARENT, DEEPS = BELOW, "handbuilt_home_under_deeps"
OPEN = {BELOW: "handbuilt_home_under"}
ZONE_LEVELS = {BELOW: [37, 40], EMBERS: [39, 40], DEEP: [37, 38], HERD: [38, 39]}
QUEST_MAPS = {"crossroads": ("tools.handbuilt_crossroads", "START", None)}
REWARD_START = 256


def _m(template, lo, hi, sprite, shape, school, names, where=BELOW, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    "Hyena, Other Side": _m("beast_fast", 37, 38, "un_hyena", "beast", "physical", ["Bites Low", "Circles", "Doesn't Laugh"]),
    "Raptor, Other Side": _m("beast_fast", 37, 38, "un_raptor", "beast", "physical", ["Hooked Claw", "Jumps", "Two More Behind You"]),
    "Vulture, Walking": _m("beast_fast", 37, 38, "un_vulture", "beast", "shadow", ["Beak", "Follows You", "Spreads Its Wings"]),
    "Scorpion Under the Stone": _m("vermin_sneaky", 37, 38, "un_scorpion", "beast", "nature", ["Sting", "Pincers", "Scuttles In"]),
    "Kodo, Other Side": _m("beast_large", 38, 39, "un_kodo", "beast", "physical", ["Horn", "Leans", "Tramples"]),
    "Thunder Lizard, Other Side": _m("beast_large", 38, 39, "un_lizard", "beast", "nature", ["Spark", "Tail", "Crackles"]),
    "Crocolisk at the Window": _m("beast_large", 38, 39, "un_crocolisk", "beast", "frost", ["Jaws", "Drags You to the Edge", "Tail Swipe"]),
    "Bristleback, Let Go": _m("humanoid_warrior", 38, 39, "un_quilboar", "warrior", "physical", ["Tusks", "Club", "Doesn't Know You're There"]),
    "Thornweaver, Let Go": _m("humanoid_caster", 38, 39, "un_geomancer", "caster", "nature", ["Dark Thorns", "Roots", "Old Words"]),
    "Soldier, Let Go": _m("undead_warrior", 39, 40, "un_grunt", "warrior", "physical", ["Old Sword", "Shield", "Still Fighting It"]),
    "Kolkar, Let Go": _m("humanoid_warrior", 39, 40, "un_centaur", "warrior", "shadow", ["Skull on a Stick", "Hooves", "Runs You Down"]),
    "One Who Puts Them Out": _m("undead_basic", 39, 40, "un_snuffer", "caster", "shadow", ["Puts Its Hand Out", "Cold", "Takes the Warm Out of You"]),
    "The White Kodo": _m("beast_large", 38, 38, "un_rare_kodo", "rare", "frost", ["Slow Horn", "Leans on You", "White Dust", "Remembers the Road"], mult=1.7),
    "Second Shadow": _m("beast_fast", 39, 39, "un_rare_raptor", "rare", "shadow", ["Was Behind You", "Is Behind You", "Long Claw", "Goes When You Look"], mult=1.7),
    "The Roc That Flies Down": _m("beast_large", 40, 40, "un_rare_roc", "rare", "nature", ["Dives Up", "Green Lightning", "Both Talons", "Falls Away From You"], mult=1.8),
    # ---------------------------------------------------------------- the Well of Embers
    "Fire-Carrier": _m("humanoid_warrior", 39, 40, "un_centaur", "warrior", "fire", ["Coals", "Hooves", "Guards It"], EMBERS),
    "Hyena at the Embers": _m("beast_fast", 39, 40, "un_hyena", "beast", "physical", ["Bites Low", "Warm Coat", "Won't Leave It"], EMBERS),
    "The Hand Over the Fire": _m("elemental_bruiser", 40, 40, "un_boss_hand", "boss", "shadow", ["Fingers", "Feels Round for You", "Heavy"], EMBERS, 2.5),
    "Sergeant Ruk, Still at His Post": _m("undead_warrior", 40, 40, "un_boss_sergeant", "boss", "fire", ["Grapeshot", "Butt of the Gun", "Holds the Line"], EMBERS, 2.5),
    "The Two Who Fell Together": _m("vermin_sneaky", 40, 40, "un_boss_twins", "boss", "nature", ["This One", "The Other One", "All Eight at Once"], EMBERS, 2.6),
    "What Eats the Lamps": _m("elemental_caster", 40, 40, "un_boss_eater", "boss", "fire", ["Needle Teeth", "Hangs Out Its Light", "Gulp"], EMBERS, 2.6),
    "The Khan Underfoot": _m("humanoid_warrior", 40, 40, "un_boss_khan", "boss", "shadow", ["Long Axe", "Heel", "Knows Where You'll Step"], EMBERS, 2.8),
    "The First Dark": _m("elemental_caster", 40, 40, "un_boss_dark", "boss", "shadow", ["Looks", "Looks Again", "Folds Over You"], EMBERS, 2.7),
    # ---------------------------------------------------------------- the caves
    "Blind Crocolisk": _m("beast_large", 37, 38, "un_crocolisk", "beast", "frost", ["Jaws", "Waits", "Rolls"], DEEP),
    "Scorpion on the Steps": _m("vermin_sneaky", 37, 38, "un_scorpion", "beast", "nature", ["Sting", "Pincers", "Drops"], DEEP),
    "Old Slow Water": _m("beast_large", 38, 38, "un_boss_well", "boss", "frost", ["Teeth", "Weight", "Patience"], DEEP, 2.4),
    "Kodo on the Road": _m("beast_large", 38, 39, "un_kodo", "beast", "physical", ["Horn", "Keeps Walking", "Tramples"], HERD),
    "Follower of the Herd": _m("beast_fast", 38, 39, "un_hyena", "beast", "physical", ["Bites Low", "Waits for the Slow One", "Runs In"], HERD),
    "The One at the Back": _m("beast_large", 39, 39, "un_boss_herd", "boss", "physical", ["Horn", "Shoulder", "Turns Round"], HERD, 2.4),
}
HEAVY = {"The Hand Over the Fire": "Makes a Fist", "Sergeant Ruk, Still at His Post": "Last Round", "The Two Who Fell Together": "Both of Them Land", "What Eats the Lamps": "Every Lamp at Once", "The Khan Underfoot": "Brings Both Feet Down", "The First Dark": "Shuts",
         "Old Slow Water": "Goes Down With You", "The One at the Back": "Stops, and Turns"}
HEROIC_ONLY = ("The First Dark",)
TABLES = {
    BELOW: {"open_zone": {"Hyena, Other Side": 4, "Raptor, Other Side": 3, "Vulture, Walking": 2, "Scorpion Under the Stone": 2}, "subzones": {
        "The Other Crossroads": None, "The Five Windows": {"Crocolisk at the Window": 4, "Thunder Lizard, Other Side": 3, "Scorpion Under the Stone": 2}, "The Great Window": {"Crocolisk at the Window": 4, "Kodo, Other Side": 3, "Thunder Lizard, Other Side": 2},
        "The Broken Window": {"Crocolisk at the Window": 3, "Soldier, Let Go": 4, "Vulture, Walking": 2}, "The Low Herd": {"Kodo, Other Side": 6, "Hyena, Other Side": 2, "The White Kodo": 0}, "The Khan's Dark": {"Kolkar, Let Go": 4, "One Who Puts Them Out": 4},
        "The Thornfall": {"Bristleback, Let Go": 5, "Thornweaver, Let Go": 4}, "Dreadmist, Hanging": {"One Who Puts Them Out": 3, "Vulture, Walking": 3, "The Roc That Flies Down": 0}, "The Long Gulf": {"Soldier, Let Go": 4, "One Who Puts Them Out": 2, "Second Shadow": 0}}},
}
_N = {"herb_khadgars_whisker": 3, "herb_wintersbite": 2, "herb_goldthorn": 2, "ore_iron": 3, "ore_mithril": 2, "ore_gold": 1}
NODES = {"world_below_the_world": {"slots": 24, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The White Kodo": [("White Horn Maul", "two_hand", "of the Champion", _w("mace_2h"), S), ("Herd-Pale Leggings", "legs", "of the Tiger", _a("leather"), A), ("Cloak of the Long Road", "back", "of the Prophet", _a("cloth"), H), ("Hoof-Dust Vial", "neck", "of the Sorcerer", None, I)],
    "Second Shadow": [("Claw From Behind You", "main_hand", "of the Tiger", _w("dagger"), A), ("Striped Hood", "head", "of the Monkey", _a("leather"), A), ("Mail of the Quick Look", "chest", "of the Eagle", _a("mail"), Y), ("Ring You Keep Checking", "ring", "of the Invoker", None, I)],
    "The Roc That Flies Down": [("Downward Bow", "ranged", "of the Hunt", _w("bow"), A), ("Green-Lit Mantle", "shoulder", "of the Sorcerer", _a("cloth"), I), ("Talon-Ribbed Gauntlets", "hands", "of the Champion", _a("plate"), S), ("Storm Feather, Falling", "back", "of the Eagle", _a("cloth"), Y)],
    "The Hand Over the Fire": [("Singed Handguards", "hands", "of the Defender", _a("plate"), S), ("Five-Finger Cinch", "waist", "of the Tiger", _a("leather"), A), ("Palmful of Someone's Light", "off_hand", "of the Restorer", None, H), ("Cold-Handed Ring", "ring", "of the Sorcerer", None, I)],
    "Sergeant Ruk, Still at His Post": [("Ruk's Long Gun", "ranged", "of the Hunt", _w("gun"), A), ("Watch-Coat, Buttoned", "chest", "of the Eagle", _a("mail"), Y), ("Rammer", "two_hand", "of the Champion", _w("polearm"), S), ("Boots of the Third Watch", "feet", "of the Defender", _a("plate"), S)],
    "The Two Who Fell Together": [("This One's Fang", "main_hand", "of the Tiger", _w("dagger"), A), ("The Other One's", "off_hand", "of the Tiger", _w("dagger"), A), ("Eight-Knuckled Wraps", "wrist", "of the Prophet", _a("cloth"), H), ("Web-Hung Leggings", "legs", "of the Eagle", _a("mail"), Y)],
    "What Eats the Lamps": [("Lamp-Eater's Lure", "ranged", "of the Invoker", _w("wand"), I), ("Robe With a Light in It", "chest", "of the Sorcerer", _a("cloth"), I), ("Scale-Lit Girdle", "waist", "of the Prophet", _a("cloth"), H), ("Swallowed Star", "neck", "of the Restorer", None, H)],
    "The Khan Underfoot": [("Axe of the Khan Underfoot", "two_hand", "of the Champion", _w("axe_2h"), S), ("Heel-Plate Helm", "head", "of the Champion", _a("plate"), S), ("Shield From the Other Side", "off_hand", "of the Defender", _w("shield"), S), ("Rider's Unlit Spaulders", "shoulder", "of the Tiger", _a("leather"), A)],
    "The First Dark": [("Staff With No Shadow", "two_hand", "of the Invoker", _w("staff"), I), ("Hood You Can't See Into", "head", "of the Prophet", _a("cloth"), H), ("Lightless Mail", "chest", "of the Eagle", _a("mail"), X), ("Ring From Lower Down", "ring", "of the Tiger", None, A)],
    "Old Slow Water": [("Slow Water Bracers", "wrist", "of the Champion", _a("plate"), S), ("Drowned Lantern-Hook", "main_hand", "of the Tiger", _w("axe_1h"), A), ("Black-Pool Slippers", "feet", "of the Sorcerer", _a("cloth"), I), ("Tooth, Very Old", "neck", "of the Defender", None, S)],
    "The One at the Back": [("Herdsman's Long Staff", "two_hand", "of the Restorer", _w("staff"), H), ("Ghost-Hide Jerkin", "chest", "of the Tiger", _a("leather"), A), ("Dust-Road Greaves", "feet", "of the Eagle", _a("mail"), Y), ("Bell of the Last Calf", "off_hand", "of the Prophet", None, H)],
}
LORE = {
    EMBERS: "On the other side this is only a crack in the rock, under a waterfall, and there's a lot of sleeping going on in it. On this side he's dug it out. Every floor's got a camp on it. It isn't a picture of a camp. He put his hands down either side of the light, and he lifted, and it all came away.",
    DEEP: "Every well in the Barrens comes out somewhere down here. This one doesn't go up. It's the only one that anybody's found that goes the other way.",
    HERD: "The kodos have always known. When one of them's ready it'll leave the herd, and it'll walk to the graveyard by itself, and the rest stand and watch it go. Down here there's another one, that's walked underneath it for sixty years, and it doesn't stop when the first one does. It's got its own road.",
    "The Hand Over the Fire": "It's how it all started. It's one of the ones who were let go, and there's only the hand of it left, it's done it so often. It feels along the ground until it comes to something warm.",
    "Sergeant Ruk, Still at His Post": "He's got a post, and he was told to hold it. His other half died at it, on the first morning of the fighting. Ruk felt it go. He looked down, and there was nobody at the end of his boots. He thought about it, and he decided that nobody had relieved him.",
    "The Two Who Fell Together": "They're spiders, a pair of them, and they'd lived all their lives with a floor between them. One of them bit through.",
    "What Eats the Lamps": "It isn't one of anybody. It came up from lower down, when it saw that there were lights being carried about, and it was very hungry, and it's never had to leave.",
    "The Khan Underfoot": "Up above he'd been a great man. He'd had nine hundred riders, and he'd been killed by a farmer with a pitchfork. It was the second of them who thought that it was a waste. He'd walked every step of it. He'd never been asked, and he'd never been warm, and he'd been good at it.",
    "The First Dark": "Before there was anybody up there, there weren't any stars down here. It isn't angry about them. It had only thought that they were temporary.",
    "Old Slow Water": "The wells go dry, and the water's got to go somewhere. It's all come here. It's been drip, drip, drip, since the last rains, and there's been something lying in it with its mouth open.",
    "The One at the Back": "There's always one who goes last, so that nobody gets left. It counts them. It's counted them all the way down, and it's found that there are a good many more than there ought to be.",
}
TOWN = dict(
    map=TW, inn="wbw_innkeeper", trainers={"wbw_runner": ["skinning", "leatherworking"], "wbw_stars": ["inscription"], "wbw_tauren": ["herbalism"], "wbw_orc": ["mining"]},
    box=("mailbox_wbw_innkeeper", (112, 110), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox, and it's bolted to the ground at the wrong end. You drop your letter in, and you can hear it falling for a good while."),
    vendors={
        "wbw_innkeeper": ("Innkeeper Zainab Yusuf", "human", "female", 32, "down", 38, False, ["meal_kodo_ribs", "drink_birch_wine", "spiced_stew", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "You'll want a blanket. It never gets warm here, it only gets less cold when they've got a big fire going above. There's a wedding on tonight, up there. You can feel it through the soles of your feet. I can bind your hearth here, if you don't mind sleeping on somebody's ceiling."),
        "wbw_shop": ("Gideon Marlowe, Whatever Falls", "human", "male", 33, "left", 38, False, ["healing_potion_mega", "mana_potion_mega", "parchment", "vial_empty", "broadhead_arrows", "quarrel_bolts", "beast_lure"],
                     "It's what goes down the wells. People drop things. I've got eleven buckets, and a very good watch, and a wedding ring that I'm keeping in case she comes. If you've ever lost something, and you heard it go, then have a look on that shelf."),
        "wbw_smith": ("Hurgan the Blind Smith", "orc", "male", 23, "left", 38, True, ["whetstone", "flux_weak", "coal"],
                      "I don't need a light. I worked at a forge for forty years, and it took my eyes, and then I walked into a well. I thought that I'd died. I could hear hammering. It's the smith at the Crossroads, straight under my boots. He's good, but he rushes the tempering."),
    },
    people={
        "wbw_mayor": ("Watcher Ishaan Mehra", "human", "male", 49, "down", "Have a look at your feet. You're standing on the Crossroads. That bright one's the inn, and that's the forge, and the small one that's moving is a boy with a lantern who ought to be in bed. We've got eleven thousand of them on the chart. On the first of the month I counted four hundred short."),
        "wbw_stars": ("Imogen Vance, Chart-Keeper", "human", "female", 26, "right", "You have to learn to read them. A cooking fire's yellow, and it goes down at about nine. A watch fire's whiter, and it stays up. If it flickers, then it's raining on them. There's a red one, out to the west, that's been alight for as long as I've been here, and I've no idea who it is. I'd like to have met them."),
        "wbw_troll": ("Kesjin, Who Fell In", "troll", "male", 18, "up", "I was fetchin' water, mon. I lean over, an' dere's my own face lookin' up, an' den it *wave*. I lean a bit more. Now I'm here, an' he's here too, sittin' on de other side of dat floor wit' his feet against mine. He never say not'in'. You go on an' put your hand down flat. You'll feel him put up his."),
        "wbw_orc": ("Captain Droga Ironsole", "orc", "female", 42, "left", "I've got twenty spears, and I'm holding a town with no walls, in the dark, against people who are already dead. I'm not complaining. I held the Crossroads itself for two years, and I had less to look at. They come in along the gold road. They don't make any noise at all."),
        "wbw_undead": ("Cornelius Ashdown, Coroner", "forsaken", "male", 21, "left", "I'm of some professional interest here. I haven't got one. I looked, when I arrived. Everybody else puts their hand to the ground, and there's a hand there. I put mine down, and there's nothing under it but stone. He'll have been let go when I died. I'd like to know where he went. I'd like to know that he's all right."),
        "wbw_tauren": ("Sahkoda Lowhorn", "tauren", "male", 16, "right", "We've known about this place for longer than there've been roads. My people say that you should tread softly, and we've told everybody, and they've always thought that we meant for the sake of the grass."),
        "wbw_runner": ("Tamsin Reed, Runner", "human", "female", 40, "down", "I take the news round. I can do the whole of the gold road in a night, if it's lit. I follow it with my feet. It's not been lit past the second bend since Thursday. I was running, and I was looking down at it, and it went out in front of me, one, and one, and one, like somebody walking toward me with their hand out."),
        "wbw_widow": ("Mother Oyelaran", "human", "female", 56, "left", "My son keeps the west watch, up there. Fifth fire along, on the hill. I came down here so that I could see him. He doesn't know. He thinks that I'm in Ratchet with my sister. I sit here every night, and I watch him put a log on at two, and I say, 'Good boy.'"),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"wbw_windows", "wbw_herd", "wbw_broken", "wbw_thorn", "wbw_gulf"}
ELSEWHERE = {
    "wbw_windows": ("world_below_the_world", TW.NPCS["windows"], ("Rosalind Achebe, at the Windows", "human", "female", 29, "right", "It's noon, through there. It's always worth a look. You see the undersides of the ducks. There was a girl swimming last week, and she put her face in, with her eyes open, and she saw me. She didn't scream. She held up a fish.")),
    "wbw_herd": ("world_below_the_world", TW.NPCS["herd"], ("Nokoma Slowstep", "tauren", "female", 13, "left", "I walk with them. I don't lead. You don't lead a thing like that. They come down here with their heads low, one behind another, and I walk along next to the last one until it's found its place in the line. There were four last month. There were thirty last night.")),
    "wbw_broken": ("world_below_the_world", TW.NPCS["broken"], ("Corporal Wendell Pike", "human", "male", 38, "down", "There was a battle by that water. You'd never know it from the top, it's all grown over. But you look at the ground on this side. Every one of those marks is where somebody's stopped walking. They got up again, down here. They've been getting up for a year.")),
    "wbw_thorn": ("world_below_the_world", TW.NPCS["thorn"], ("Bristle-Speaker Ughra", "orc", "male", 43, "right", "I speak their tongue. I was their prisoner for a winter. The boar-men think that this is where they come from, and that they were pushed up through the ground with the thorns. They've got it the wrong way about, but it's a good story, and I've stopped telling them so. Lately they can't hear me.")),
    "wbw_gulf": ("world_below_the_world", TW.NPCS["gulf"], ("Pilot Annika Dahl", "human", "female", 27, "left", "That's the sea, there, or it's the bottom of it. You can see the ships' lamps going over, on a clear night, very small. I used to bring them in to Ratchet. I still stand here with a lantern. I know that they can't see it. I've never lost one while I was standing here.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {BELOW: (4, 38)}
FOUND = {
    "glade": ["There's a circle of small lights in the ground here, and they're all moving together. It takes you a while to see that they're dancing.", "It's very dark, and then there's one light. It's a candle, in a window. Somebody's sitting up.", "There's a chair, set down exactly on top of a star. The seat's warm."],
    "behind": ["It's in behind the rock, where it fell, and it's made quite a dent.", "Somebody's dropped this down a well, a long time ago. There's a bit of rope on it."],
    "island": ["You sit down, and you look at the lights for a while. One of them goes out. You wait, and it comes on again. It was only somebody walking past.", "There's a name scratched in the ground here, back to front, so that it can be read from the other side."],
}
from tools.under_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
