"""
Holmgang (60, step 2), the second country behind Stenhald's North Door (docs/thunvald_plan.md, docs/holmgang_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_holmgang.py and handbuilt_home_holmgang_deeps.py, the fights are combat/encounters/holmgang.py and the quests are tools/holmgang_quests.py.

THE STORY. If two giants can't agree, they row out and fight, and whoever wins was right. It's the law. There's a champion who's never lost, and a woman who rows out every midsummer to fight him, because he beat her father, and so her father was a thief. She's lost nine times.
This year the lake's gone so clear that you can see what's on the bottom, and the champion hasn't turned up.
"""
from tools import handbuilt_home_holmgang as TW

KEY, PREFIX = "holmgang", "hlm"
LAND = "Holmgang"
HALL, SWORN, CELLAR = TW.HALL, TW.SWORN, TW.CELLAR
PARENT, DEEPS = LAND, "handbuilt_home_holmgang_deeps"
OPEN = {LAND: "handbuilt_home_holmgang"}
ZONE_LEVELS = {LAND: [60, 60], HALL: [60, 60], SWORN: [60, 60], CELLAR: [60, 60]}
QUEST_MAPS = {"skarhavn": ("tools.handbuilt_home_skarhavn", "START", None)}
REWARD_START = 73
LIFT, QUEST_LIFT = 19, 16            # rares and bosses 79, quests 77 and 78


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Ringside Crab": _m("beast_large", "th_ring_crab", "beast", "physical", ["Sideways at You", "Holds On to Your Boot", "Snaps the Stick"]),
    "Ring Goat": _m("beast_fast", "th_ring_goat", "beast", "physical", ["Head Down", "Backs Up for Another Go", "Over the Rope"]),
    "Silver Otter": _m("beast_fast", "th_silver_otter", "beast", "physical", ["Has a Stone in Its Hand", "Rolls Off With Your Glove", "All Teeth, for Something So Sweet"]),
    "Lake Eagle": _m("beast_fast", "th_storm_eagle", "beast", "nature", ["Off the Sun", "Takes Your Helmet", "Shakes the Weather Out of Its Wings"]),
    "Mist Off the Lake": _m("elemental_caster", "th_lake_mist", "caster", "frost", ["You Can't See Your Own Feet", "Goes Round Behind", "Cold, All Down One Side"]),
    "Somebody's Reflection": _m("elemental_caster", "th_reflection", "caster", "arcane", ["Does What You Did", "Does It Better", "Left-Handed"]),
    "Duel-Sworn": _m("humanoid_warrior", "th_duel_sworn", "warrior", "physical", ["Three Shields, That's the Rule", "Over the Top", "Doesn't Step Back"]),
    "Hired Second": _m("humanoid_warrior", "th_hired_second", "warrior", "physical", ["Stands in Front of Him", "Paid by the Bruise", "Holds the Line"]),
    "The Umpire": _m("beast_large", "th_rare_umpire", "rare", "arcane", ["Saw That", "And That", "Looks at You From Both Sides", "Sends You Off"], mult=2.0),
    "The Undefeated Goat": _m("beast_fast", "th_rare_goat", "rare", "physical", ["Four Hundred and None", "Looks at the Crowd First", "Both Horns", "Walks Off Before You've Landed"], mult=1.9),
    "The Shoal With the One Idea": _m("elemental_caster", "th_rare_shoal", "rare", "frost", ["All of Them, Left", "All of Them, Right", "Straight Through You", "Closes Up Again"], mult=1.9),
    # ---------------------------------------------------------------- the Losers' Hall
    "Loser With a Grudge": _m("humanoid_warrior", "th_loser", "warrior", "physical", ["The Sun Was in His Eyes", "Best of Three", "And Another Thing"], HALL),
    "Second Who Stayed": _m("elemental_bruiser", "th_old_second", "warrior", "nature", ["Still Holding It Up", "Took It for Him", "Puts Himself in the Way"], HALL),
    "Sword Without Anybody": _m("elemental_bruiser", "th_loose_sword", "beast", "physical", ["Falls the Same Way Twice", "Point First", "Rings on the Glass"], HALL),
    "Lakebed Crab": _m("beast_large", "th_lakebed_crab", "beast", "physical", ["Looks Like the Garden", "Gets You by the Lace", "Takes It Home"], HALL),
    "Brynja, Who Was Winning": _m("humanoid_warrior", "th_boss_brynja", "boss", "physical", ["I Had Him on the Ropes", "Slips on the Same Spot", "Says That Doesn't Count"], HALL, 2.6),
    "Every Sword That Was Ever Dropped": _m("elemental_bruiser", "th_boss_swords", "boss", "physical", ["Eleven of Them at Once", "They All Point the Same Way", "Rings Like a Bell"], HALL, 2.7),
    "Ivar and Ingvar, Who've Forgotten What It Was": _m("humanoid_warrior", "th_boss_ivar", "boss", "physical", ["Wasn't It About a Horse?", "You Started It", "Both of Them, at You"], HALL, 2.7),
    "The First Duelist": _m("humanoid_warrior", "th_boss_first_duelist", "boss", "frost", ["Shows You How It's Done", "Shows You Again, Slower", "From Before There Were Rules"], HALL, 2.8),
    "Hrolf, Who's Never Lost": _m("humanoid_warrior", "th_boss_hrolf", "boss", "physical", ["Forty Years at It", "Waits for You to Get Up", "Come On, Then"], HALL, 2.9),
    "The Lake, Coming Back In": _m("elemental_caster", "th_boss_lake", "boss", "frost", ["Up to Your Knees", "Wants Its Floor", "All the Way to the Ladder"], HALL, 2.8),
    # ---------------------------------------------------------------- the caves
    "Something That Somebody Said": _m("elemental_caster", "th_said_thing", "caster", "shadow", ["Didn't Mean It", "Did Mean It", "Says It Again, Louder"], SWORN),
    "The Oath That Nobody Kept": _m("elemental_bruiser", "th_boss_oath", "boss", "shadow", ["May I Drop Down Dead", "On My Mother's Life", "Crossed Fingers"], SWORN, 2.4),
    "Loose Buckler": _m("beast_large", "th_loose_buckler", "beast", "physical", ["Rolls at Your Shins", "Shuts Up Tight", "Off the Bottom Shelf"], CELLAR),
    "The Shield That Got Up and Left": _m("beast_large", "th_boss_shield", "boss", "physical", ["Done Standing in Front of People", "Boss First", "Won't Be Picked Up"], CELLAR, 2.4),
}
HEAVY = {"Brynja, Who Was Winning": "That One Counts", "Every Sword That Was Ever Dropped": "All of Them, Point Down", "Ivar and Ingvar, Who've Forgotten What It Was": "It Was About a Horse", "The First Duelist": "The First Stroke That Ever Settled Anything", "Hrolf, Who's Never Lost": "How He Beat Thorolf", "The Lake, Coming Back In": "Over Your Head",
         "The Oath That Nobody Kept": "Comes Due", "The Shield That Got Up and Left": "Edge On"}
HEROIC_ONLY = ("The Lake, Coming Back In",)
TABLES = {
    LAND: {"open_zone": {"Ringside Crab": 3, "Silver Otter": 3, "Lake Eagle": 2, "Duel-Sworn": 1}, "subzones": {
        "Skjoldby": None, "The Near Shore": {"Ring Goat": 4, "Ringside Crab": 3, "Silver Otter": 3}, "The Hazel Ring": {"Duel-Sworn": 6, "Hired Second": 3, "The Umpire": 0}, "The Oath Stone": {"Mist Off the Lake": 5, "Duel-Sworn": 3}, "Second Thoughts": None, "The Seconds' Camp": {"Hired Second": 6, "Duel-Sworn": 3, "The Undefeated Goat": 0},
        "The Clear Water": {"Somebody's Reflection": 7, "Lake Eagle": 2}, "The Pairs": {"Duel-Sworn": 3, "Hired Second": 3, "Ringside Crab": 3, "Mist Off the Lake": 2}, "The Reed Isles": {"Silver Otter": 5, "Mist Off the Lake": 3, "The Shoal With the One Idea": 0}, "Nobody's Island": {"Lake Eagle": 3, "Ring Goat": 3, "Somebody's Reflection": 2}}},
}
_N = {"herb_dreamfoil": 3, "herb_golden_sansam": 3, "herb_mountain_silversage": 4, "ore_thorium": 4}
NODES = {"holmgang": {"slots": 32, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Umpire": [("Whistle That Stops a War", "neck", "of the Eagle", None, X), ("Fourteen-Eyed Hood", "head", "of the Sorcerer", _a("cloth"), I), ("Long-Neck Glaive", "two_hand", "of the Hunt", _w("polearm"), A), ("Gray-Feather Mantle", "shoulder", "of the Restorer", _a("cloth"), H)],
    "The Undefeated Goat": [("Champion's Goat-Bell", "neck", "of the Tiger", None, A), ("Four-Hundred-Win Greaves", "legs", "of the Champion", _a("plate"), S), ("Curled Horn of No Defeats", "main_hand", "of the Hunt", _w("fist_weapon"), A), ("Belt He Ate Half Of", "waist", "of the Hunt", _a("mail"), Y)],
    "The Shoal With the One Idea": [("Ten Thousand Small Scales", "chest", "of the Hunt", _a("mail"), Y), ("Ring That Turns With the Others", "ring", "of the Invoker", None, I), ("Glassfin Wand", "ranged", "of the Sorcerer", _w("wand"), I), ("Slippers That All Go Left", "feet", "of the Prophet", _a("cloth"), H)],
    "Brynja, Who Was Winning": [("Shield That Nearly Had Him", "off_hand", "of the Defender", _w("shield"), S), ("Brynja's Best Ax, She'll Tell You", "main_hand", "of the Champion", _w("axe_1h"), S), ("Boots She Slipped In", "feet", "of the Monkey", _a("leather"), A), ("Rematch Bracers", "wrist", "of the Champion", _a("plate"), S)],
    "Every Sword That Was Ever Dropped": [("The Straightest of Them", "main_hand", "of the Champion", _w("sword_1h"), S), ("The Longest of Them", "two_hand", "of the Champion", _w("sword_2h"), S), ("The Smallest of Them", "main_hand", "of the Tiger", _w("dagger"), A), ("Band Made of the Bits", "ring", "of the Eagle", None, X)],
    "Ivar and Ingvar, Who've Forgotten What It Was": [("Ivar's Half of the Truce", "hands", "of the Defender", _a("plate"), S), ("Ingvar's Half of the Truce", "hands", "of the Tiger", _a("leather"), A), ("Bridle From Whatever It Was", "waist", "of the Hunt", _a("mail"), Y), ("Cloak They Take Turns With", "back", "of the Restorer", _a("cloth"), H)],
    "The First Duelist": [("Coat From Before the Rules", "chest", "of the Tiger", _a("leather"), A), ("Hazel Rod of the First Ring", "two_hand", "of the Prophet", _w("staff"), H), ("Helm Without a Mark on It", "head", "of the Defender", _a("plate"), S), ("First Blood in a Small Glass Bead", "neck", "of the Sorcerer", None, I)],
    "Hrolf, Who's Never Lost": [("Hrolf's Everyday Hammer", "main_hand", "of the Champion", _w("mace_1h"), S), ("Mantle of Forty Midsummers", "shoulder", "of the Champion", _a("plate"), S), ("Robe He Never Got to Wear Out", "chest", "of the Invoker", _a("cloth"), I), ("Peace-Strings, Untied", "off_hand", "of the Restorer", None, H)],
    "The Lake, Coming Back In": [("Hauberk Up to the Neck", "chest", "of the Hunt", _a("mail"), Y), ("Wading Leggings", "legs", "of the Monkey", _a("leather"), A), ("Bottle of the Clearest Water There Is", "off_hand", "of the Prophet", None, H), ("Undertow Greathammer", "two_hand", "of the Champion", _w("mace_2h"), S)],
    "The Oath That Nobody Kept": [("Crossed-Finger Ring", "ring", "of the Tiger", None, A), ("Gloves of the Straight Face", "hands", "of the Sorcerer", _a("cloth"), I), ("Swearing Hand", "main_hand", "of the Hunt", _w("mace_1h"), A), ("Hood That Mutters", "head", "of the Hunt", _a("leather"), A)],
    "The Shield That Got Up and Left": [("Deserter's Bulwark", "off_hand", "of the Defender", _w("shield"), S), ("Pauldrons With Legs", "shoulder", "of the Defender", _a("plate"), S), ("Rivet Off the Bottom Row", "ring", "of the Champion", None, S), ("Strap Wrapped Round a Fist", "wrist", "of the Tiger", _a("leather"), A)],
}
LORE = {
    HALL: "If you lost, then you'd got to leave the islands. Nobody ever wrote down how far. The first of them only got as far as the bottom of the lake, and he put up a coat peg, and other people came. It's very friendly down there. There's a table that seats two hundred. They're all of them still cross, and every one of them was robbed.",
    SWORN: "You put your hand on the stone, and you say what you're fighting for. You've got to say it out loud. It goes down through the stone, like water, and it collects. There are nine hundred years of it down there in the dark. Most of it's about sheep. A good deal of it wasn't true, and you can hear which bits, because they're the ones that won't lie still.",
    CELLAR: "A shield that's split has done its job, and you don't put it on the fire. They go up to the cellar at the back of the camp, and there's an old man who oils the straps. There are four thousand and eleven. He counted them at midwinter, and there were four thousand and twelve.",
    "Brynja, Who Was Winning": "It was the third shield, and she had him going backward. Anybody'll tell you. She'll tell you. He was on one knee, and she'd got her arm up, and there was a patch of wet. It was about as big as a plate. She's shown everybody where it was. She's drawn a chalk line round it.",
    "Every Sword That Was Ever Dropped": "When you've lost you let go of your sword, and it goes over the side, and nobody goes in after it. They've been lying down there on the glass for nine hundred years. A sword's a simple sort of thing. It's only ever been told to go for the other fellow. There isn't another fellow, so it's anybody.",
    "Ivar and Ingvar, Who've Forgotten What It Was": "They fought for three days, and they both fell over at once, and nobody could say who'd won. So they both of them lost. They've had the two ends of the same table for a hundred and ten years. Ivar thinks that it was about a horse. Ingvar says that he's never owned a horse. They'd be lost without each other.",
    "The First Duelist": "There was a time before all this, and people would just go on shouting. Then there were two of them who'd shouted all winter, and she picked up a sword, and she said, 'If I beat you, will you stop?' It was only meant to be the once. She won, and she was wrong, and he stopped. She came down here all by herself. Nobody'd told her to go.",
    "Hrolf, Who's Never Lost": "Forty years he's been champion, and nobody's ever put him on his back. He doesn't boast about it. He's got a kind face, and he'll wait for you to get up. He beat his best friend, once, in about a minute, and his best friend was called a thief from that day on. Hrolf's never told a soul how he did it. He's gone to sit where he thinks he ought to be.",
    "The Lake, Coming Back In": "There's a great deal of water standing up on every side of the hall, and it's been told to wait there. It's got no idea who told it, or how long for. It's a patient sort of lake. But it did use to go all the way across, and there's a place on the east side where it's started to come in and have a look.",
    "The Oath That Nobody Kept": "'If I'm lying, then may I drop down dead.' People will say it, and nobody ever does. They've all gone the same way, down through the stone, and they've been waiting to be taken up on it. Put nine hundred years of them together, and it's got shoulders. It'd like to see somebody about what it's owed.",
    "The Shield That Got Up and Left": "It stood in front of eleven people, and nine of them were in the wrong. It's a good shield, it was never asked. When it was split they put it on the bottom shelf, and they said that it could have a rest. It had a think. It's got its own legs now. It isn't ever going to stand in front of anybody again, and it'll go through you to not do it.",
}
TOWN = dict(
    map=TW, inn="hlm_innkeeper", trainers={"hlm_orc": ["blacksmithing"], "hlm_human": ["enchanting", "tailoring"]},
    box=("mailbox_hlm_innkeeper", (149, 151), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox. It's been painted half in red and half in blue, with a very straight line down the middle. It looks as if there was some discussion."),
    vendors={
        "hlm_innkeeper": ("Thorhalla Long-Bench", "kharad", "female", 2, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Sit anywhere that you like, only not between those two. They're due out on the water at nine. I give them the same breakfast. I've got to weigh it, or there'd be another one. You're not here about a quarrel, are you? You've not got the face for it. You look like somebody who says sorry to furniture."),
        "hlm_shop": ("Kjartan Three-Shields", "kharad", "male", 36, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "You get three shields each. That's the law, and when they've gone, they've gone. I sell them in threes. I'll do you a fourth, for hanging on the wall after, and I'll put the name of the fellow on it. I do bandages as well. I don't do those in threes, I do them by the yard."),
        "hlm_smith": ("Ingvild Even-Edge", "kharad", "female", 3, "right", 60, True, ["whetstone", "flux_weak", "coal"],
                      "I do both of them. It's got to be the same stone, and it's got to be the same number of strokes. If I gave one of them a better edge then I'd have settled it myself, wouldn't I? I've thought about that. I've thought about it a good deal, some nights. What have you got there?"),
    },
    people={
        "hlm_caller": ("Gellir Ring-Caller", "kharad", "male", 6, "down", "On the blue side, from Vidmark, in the matter of a *gate*! It's all right, there's nobody, I'm only keeping my voice warm. I call the rings. I say who they are, and what it's for, and then I say who was right. I've done four thousand. I could tell you every one of them. I'd sooner that you didn't ask me."),
        "hlm_daughter": ("Ynga, Thorolf's Daughter", "kharad", "female", 11, "right", "You're standing on my mark. It's all right. I do two hundred of those before breakfast, off the left foot, and I'm still slow. I've got one fight. I've had it nine times. It's always the same one, and it's always the same fellow, and he always helps me up. I could *kill* him."),
        "hlm_orc": ("Drokka Red-Hand", "orc", "female", None, "left", "You've seen it, then? You've seen what they have here? I wept when I saw it, and I'm not ashamed. Two of them, up to the knee in cold water, and they're beating each other flat, and it's about a *fence*. My grandfather would've sold his tusks to see this. I came for a week, and it's been a year."),
        "hlm_human": ("Barnaby Thripp", "human", "male", None, "right", "I'm a lawyer. Please don't tell anybody. I came up to write a paper on it, and I sat in the front row, and I explained to the gentleman beside me how we do it at home, with the two sides, and everybody saying their piece. He thought for a bit. He said, 'And that's *shorter*, is it?'"),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"hlm_ring", "hlm_stone", "hlm_think", "hlm_camp", "hlm_pairs", "hlm_reeds", "hlm_nobody"}
ELSEWHERE = {
    "hlm_ring": ("holmgang", TW.NPCS["ring"], ("Steinar Sand-Raker", "kharad", "male", 44, "left", "Mind the lines, I've just done them. I rake it flat, and they come and jump up and down on it, and I rake it flat again. You learn a lot about people from how they leave the sand. That one there was frightened. That one was only tired.")),
    "hlm_stone": ("holmgang", TW.NPCS["oath"], ("Sibbe Stone-Keeper", "kharad", "female", 45, "up", "Put your hand flat, there. No, the other one. Now you say what it is that you want, and you say it so that I can hear. That's all I do. I'm only here so that there's somebody who heard. You'd be surprised how many of them get as far as opening their mouth.")),
    "hlm_think": ("holmgang", TW.NPCS["think"], ("Hervor Sit-Down", "kharad", "female", 30, "down", "There's room. I've got a flask. You don't have to say anything, it isn't that sort of a bench. They stop here on their way out to the ring, and I say, 'You've got ten minutes, the tide's wrong.' There isn't a tide. It's a lake. Nobody's ever pointed it out.")),
    "hlm_camp": ("holmgang", TW.NPCS["camp"], ("Ottar Coat-Holder", "kharad", "male", 21, "down", "I hold his coat. That's what a second's for. You hold his coat, and you hold up the shield, and if it goes badly then you hold his head. I've been Hrolf's second for forty years. It's this one, it's the gray one. It's still warm. I don't know why I should think that it's still warm.")),
    "hlm_pairs": ("holmgang", TW.NPCS["pairs"], ("Geirlaug Two-Fields", "kharad", "female", 13, "right", "It's a matter of principle. It's *my* sheep. It was my mother's sheep, and it was in his field, and he said that it was *his* sheep, and I'm not having that. We've been out here every spring for forty years. He's over there. Don't wave! He'll think that I've given in.")),
    "hlm_reeds": ("holmgang", TW.NPCS["reeds"], ("Hafgrim Reed-Cutter", "kharad", "male", 7, "right", "Shh. You'll have them all off. I don't go in for it myself, all the hitting. I cut reeds. If somebody says that they're his reeds, I say, 'Are they? I'm sorry,' and I go and cut some different ones. I've never been in a fight. They all think that there's something wrong with me.")),
    "hlm_nobody": ("holmgang", TW.NPCS["nobody"], ("Old Mord", "kharad", "male", 9, "down", "Nobody's ever fought over this one. I like it for that. It's got a tree, and it's got a log, and I've got the log. I lost, you see. It's a long time ago. You're supposed to go away. But I thought, if it isn't anybody's island, then there's nobody to tell me to get off it.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["It's a ring, a very small one, about as big as a tea tray. The rods are twigs. Somebody's two wooden soldiers are standing in it, and one of them's lying down.", "There's a patch of flat grass in here, out of sight of the water. There's two cups, and there's two different sets of initials, and there's a line drawn between them that's been rubbed out.", "Somebody's written 'SORRY' in white stones. It's facing the wrong way. You'd only be able to read it from the other side."],
    "behind": ["It's down behind the rocks, where nobody'd see you. There's a towel, and there's a half-eaten pie. It looks as if somebody was sick, and then he felt better.", "There's a gap here, about wide enough for somebody who didn't want to be found until it was all over."],
    "island": ["There's nothing on it, only a bit of grass, and a boat that's been pulled right up with its oars laid side by side. Whoever it was, he never went any farther.", "The water's so clear, off this side, that you put your hand out to see if it's there."],
}
from tools.holmgang_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
