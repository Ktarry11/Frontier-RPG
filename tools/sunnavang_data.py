"""
Sunnavang (60), the first country of Thunvald's farm road (docs/thunvald_plan.md, docs/sunnavang_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_sunnavang.py and handbuilt_home_sunnavang_deeps.py, the fights are combat/encounters/sunnavang.py and the quests are tools/sunnavang_quests.py.

THE STORY. It's one farm, and it's harvest, and the zeppelin's come down in the barley. They're very nice about it. They give you a scythe. It's a lot of barley, and it feeds everybody that there is up here, and it's as tall as an oak because of what they put on it. It comes in jars, and it's red, and you use a spoon to the acre. They'll tell you where it's
from. There's one field where somebody was in a hurry, and tipped the whole jar. It leans to the north, all of it, and it keeps time. And there's one field that's never had any, because an old man's wife asked him not to. He gets a loaf a week off it. It's a very small loaf, and it's only bread.
"""
from tools import handbuilt_home_sunnavang as TW

KEY, PREFIX = "sunnavang", "snv"
LAND = "Sunnavang"
BARN, MOLE, CELLAR = "The Tithe Barn", "The Mole Run", "The Turnip Cellar"
PARENT, DEEPS = LAND, "handbuilt_home_sunnavang_deeps"
OPEN = {LAND: "handbuilt_home_sunnavang"}
ZONE_LEVELS = {LAND: [60, 60], BARN: [60, 60], MOLE: [60, 60], CELLAR: [60, 60]}
QUEST_MAPS = {}
REWARD_START = 41
LIFT, QUEST_LIFT = 16, 13            # rares and bosses 76, quests 74 and 75


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Barley Mouse": _m("beast_fast", "th_barley_mouse", "beast", "physical", ["Big Yellow Teeth", "Straight Up Your Leg", "Gone Down the Row"]),
    "Field Raven": _m("beast_fast", "th_ragged_raven", "beast", "physical", ["Goes for the Shiny Bits", "Comes Down Out of the Sun", "Beak Like a Billhook"]),
    "Harvest Beetle": _m("beast_large", "th_harvest_beetle", "beast", "physical", ["Shoulders You Off the Path", "Snips a Stalk Through", "Shut Up Like a Box"]),
    "Cabbage Grub": _m("beast_large", "th_cabbage_grub", "beast", "nature", ["Green All Down Your Front", "Eats Through the Leaf", "Rolls Over"]),
    "Mead-Drunk Wasp": _m("beast_fast", "cs_honeywing_wasp", "beast", "nature", ["Can't Fly Straight", "Stings the Wrong One", "Picks a Fight"]),
    "Hedge Boar": _m("beast_large", "th_bog_boar", "beast", "physical", ["Comes Through the Hedge", "Bramble in Its Bristles", "Roots You Up"]),
    "Walking Stook": _m("elemental_bruiser", "th_stook", "warrior", "physical", ["Armful of Straw", "Ears in Your Eyes", "Leans on You"]),
    "Red Stalk": _m("elemental_bruiser", "th_red_stalk", "warrior", "shadow", ["Bends to the North", "Keeps Time", "Drinks Your Boots Dry"]),
    "Old Long-Whiskers": _m("beast_fast", "th_rare_whiskers", "rare", "physical", ["Knows Every Trap", "Took the Cheese Anyway", "Whiskers in Your Face", "Thirty Winters Old"], mult=1.9),
    "The Raven Who Isn't Afraid of Tom": _m("beast_fast", "th_rare_raven", "rare", "shadow", ["Sat on His Hat", "Three Good Pecks", "Laughs Like a Gate", "Takes Your Lunch"], mult=1.9),
    "What's Had the Ducks": _m("beast_large", "th_rare_pond", "rare", "nature", ["One Eye Over the Water", "Pulls You Under the Lilies", "Feathers in Its Teeth", "Tail Like a Barn Door"], mult=2.0),
    # ---------------------------------------------------------------- the Tithe Barn
    "Barn Rat": _m("vermin_sneaky", "th_barley_mouse", "beast", "physical", ["Bites the Back of Your Knee", "Under the Boards", "Squeals for the Others"], BARN),
    "Sack-Weevil": _m("beast_large", "bn_beetle", "beast", "nature", ["Bores a Hole in You", "Flour Dust", "Hard Little Back"], BARN),
    "Handful of Chaff": _m("elemental_caster", "th_chaff", "caster", "nature", ["In Your Eyes", "Down Your Neck", "Goes Up in a Spin"], BARN),
    "Red Handful": _m("elemental_bruiser", "th_red_stalk", "warrior", "shadow", ["Hasn't Been Threshed", "In Time With the Rest", "Pulls Toward the Door"], BARN),
    "Long-Tail and Company": _m("vermin_sneaky", "th_boss_longtail", "boss", "physical", ["Eleven Heads Are Better", "Everybody Pull Left", "Plague of Opinions"], BARN, 2.6),
    "The Weevil in the Good Sack": _m("beast_large", "th_boss_weevil", "boss", "nature", ["Snout Through the Seam", "Turns You to Flour", "Hollows You Out"], BARN, 2.6),
    "The Hay Devil in the Loft": _m("elemental_caster", "th_boss_haydevil", "boss", "nature", ["Round and Round", "Straw Through a Plank", "Lifts the Lot"], BARN, 2.7),
    "The Flail That Nobody's Holding": _m("humanoid_warrior", "th_boss_flail", "boss", "physical", ["Up, and Over, and Down", "Beats the Husk Off You", "Never Learned to Stop"], BARN, 2.7),
    "The Old Woman of the Last Sheaf": _m("elemental_caster", "th_boss_lastsheaf", "boss", "shadow", ["Wants Her Supper", "Ribbon Round Your Throat", "Bows to the North"], BARN, 2.9),
    "Mistress Soot, Who Sleeps on the Sacks": _m("beast_fast", "th_boss_barncat", "boss", "physical", ["Pats You", "Pretends Not to Look", "Eyes Like Two Doors"], BARN, 2.8),
    # ---------------------------------------------------------------- the caves
    "Mole's Cousin": _m("beast_large", "th_moles_cousin", "beast", "physical", ["Throws Earth", "Hands Like Spades", "Doesn't Hold With Light"], MOLE),
    "Blind Worm": _m("beast_large", "th_blind_worm", "beast", "nature", ["Both Ends the Same", "Slides Over You", "Goes Round the Stone"], MOLE),
    "The Gentleman in the Velvet Coat": _m("beast_large", "th_boss_velvet", "boss", "physical", ["Excuse My Hands", "Ushers You Out", "Best Velvet"], MOLE, 2.4),
    "Pantry Slug": _m("beast_large", "th_cellar_slug", "beast", "shadow", ["Red All the Way Through", "Leaves a Trail", "Been in the Jars"], CELLAR),
    "Woodlouse in the Dark": _m("vermin_sneaky", "bn_beetle", "beast", "physical", ["Too Many Legs", "Rolls Up", "Drops Off the Shelf"], CELLAR),
    "The Turnip That Got Up": _m("elemental_bruiser", "th_boss_turnip", "boss", "nature", ["Knocks on the Lid", "Purple in the Face", "Roots Through the Floor"], CELLAR, 2.4),
}
HEAVY = {"Long-Tail and Company": "All of Them at Once", "The Weevil in the Good Sack": "Splits the Sack", "The Hay Devil in the Loft": "Takes the Roof Up", "The Flail That Nobody's Holding": "Down on the Floor", "The Old Woman of the Last Sheaf": "Cut Me Down, Then", "Mistress Soot, Who Sleeps on the Sacks": "Pounces",
         "The Gentleman in the Velvet Coat": "Brings the Ceiling In", "The Turnip That Got Up": "Falls Over on You"}
HEROIC_ONLY = ("Mistress Soot, Who Sleeps on the Sacks",)
TABLES = {
    LAND: {"open_zone": {"Barley Mouse": 4, "Field Raven": 3, "Harvest Beetle": 3, "Hedge Boar": 2}, "subzones": {
        "Sunnavang": None, "The Lying-Down": {"Barley Mouse": 4, "Harvest Beetle": 3}, "The Standing Barley": {"Barley Mouse": 5, "Harvest Beetle": 4, "Field Raven": 1, "Old Long-Whiskers": 0}, "The Cabbage Rows": {"Cabbage Grub": 7, "Mead-Drunk Wasp": 2}, "Tall Tom": {"Field Raven": 5, "Mead-Drunk Wasp": 5, "The Raven Who Isn't Afraid of Tom": 0},
        "The Duck Pond": {"Mead-Drunk Wasp": 4, "Hedge Boar": 4, "What's Had the Ducks": 0}, "The Red Acre": {"Red Stalk": 8}, "The Stooks": {"Walking Stook": 6, "Barley Mouse": 3}, "The Furrows": {"Field Raven": 5, "Hedge Boar": 3}, "The Fallow": {"Field Raven": 2, "Harvest Beetle": 2}}},
}
_N = {"herb_dreamfoil": 3, "herb_golden_sansam": 3, "herb_sungrass": 5, "ore_thorium": 3}
NODES = {"sunnavang": {"slots": 32, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Old Long-Whiskers": [("Whisker, Used as a Rapier", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Cheese-Colored Cape", "back", "of the Monkey", _a("cloth"), A), ("Spring From the Big Trap", "ring", "of the Champion", None, S), ("Slippers Lined With a Sock", "feet", "of the Restorer", _a("cloth"), H)],
    "The Raven Who Isn't Afraid of Tom": [("Straw Out of His Hat", "head", "of the Invoker", _a("cloth"), I), ("Everything Shiny", "neck", "of the Eagle", None, X), ("Wingbeat Longbow", "ranged", "of the Hunt", _w("bow"), A), ("Tom's Other Glove", "hands", "of the Champion", _a("plate"), S)],
    "What's Had the Ducks": [("Pond-Bottom Greaves", "legs", "of the Hunt", _a("mail"), Y), ("Duck-Down Mantle", "shoulder", "of the Restorer", _a("cloth"), H), ("Tooth With a Feather on It", "main_hand", "of the Champion", _w("axe_1h"), S), ("Lily Pad With a Strap On", "off_hand", "of the Defender", _w("shield"), S)],
    "Long-Tail and Company": [("Eleven-Way Knot", "waist", "of the Monkey", _a("leather"), A), ("Whatever They Agreed On", "ring", "of the Eagle", None, X), ("Gnawed Greathelm", "head", "of the Defender", _a("plate"), S), ("Tail-End Whip", "ranged", "of the Sorcerer", _w("wand"), I)],
    "The Weevil in the Good Sack": [("Snout Drill", "main_hand", "of the Tiger", _w("dagger"), A), ("Good Sack, With a Hole in It", "chest", "of the Restorer", _a("cloth"), H), ("Weevil-Back Pauldrons", "shoulder", "of the Champion", _a("plate"), S), ("Flour-Dusted Wraps", "wrist", "of the Invoker", _a("cloth"), I)],
    "The Hay Devil in the Loft": [("Pitchfork From the Rafters", "two_hand", "of the Champion", _w("polearm"), S), ("Hood of Going Round", "head", "of the Eagle", _a("mail"), Y), ("Wisp in a Bottle", "off_hand", "of the Sorcerer", None, I), ("Loft-Ladder Boots", "feet", "of the Tiger", _a("leather"), A)],
    "The Flail That Nobody's Holding": [("Swipple", "main_hand", "of the Champion", _w("mace_1h"), S), ("Threshing-Floor Legplates", "legs", "of the Defender", _a("plate"), S), ("Leather Hinge", "wrist", "of the Monkey", _a("leather"), A), ("Handle, Worn by Four Hands", "two_hand", "of the Restorer", _w("staff"), H)],
    "The Old Woman of the Last Sheaf": [("Her Red Ribbon", "neck", "of the Prophet", None, H), ("Shawl of Plaited Straw", "back", "of the Invoker", _a("cloth"), I), ("Sickle That Cut Her", "main_hand", "of the Hunt", _w("axe_1h"), A), ("Harvest Home Hauberk", "chest", "of the Champion", _a("mail"), Y)],
    "Mistress Soot, Who Sleeps on the Sacks": [("Claw Left in the Door", "main_hand", "of the Tiger", _w("fist_weapon"), A), ("Black Fur Muffler", "shoulder", "of the Monkey", _a("leather"), A), ("Bell That She Won't Wear", "ring", "of the Prophet", None, H), ("Saucer the Size of a Shield", "off_hand", "of the Defender", _w("shield"), S)],
    "The Gentleman in the Velvet Coat": [("Second-Best Velvet Waistcoat", "chest", "of the Tiger", _a("leather"), A), ("His Good Spade", "two_hand", "of the Champion", _w("axe_2h"), S), ("Spectacles He Can't See Out Of", "head", "of the Restorer", _a("cloth"), H), ("Tunnel-Smooth Sabatons", "feet", "of the Defender", _a("plate"), S)],
    "The Turnip That Got Up": [("Taproot Cudgel", "main_hand", "of the Restorer", _w("mace_1h"), H), ("Leaf-Top Epaulets", "shoulder", "of the Hunt", _a("mail"), Y), ("Peel, All in One Piece", "waist", "of the Champion", _a("plate"), S), ("Lantern Cut Out of a Turnip", "off_hand", "of the Invoker", None, I)],
}
LORE = {
    BARN: "Everything that's grown on the farm comes in at the big door, and one part in ten of it stays here for whoever hasn't got any. It's a good rule. The barn's so big that there's weather in the rafters. When you go in you use the hole that they cut for the cat. It's then that you notice how you're looking at the place. You're keeping close to the wall, and you're listening.",
    MOLE: "It goes down in a spiral, very neat, and the walls have been patted smooth by hand. There are little shelves with stones on them, sorted by how they feel. There's a mat at the bottom. Somebody's lived down here for a long time by himself, and he's been careful about it.",
    CELLAR: "It's where they keep the turnips, and it's where they keep the jars. Somebody ought to have thought about that. One of the jars has got a crack in it, and it's been dripping for a year into the same barrel, one drop at a time. There was a turnip at the bottom of the barrel.",
    "Long-Tail and Company": "There are eleven of them, and they got their tails in a knot as babies, and they've never been able to agree on how to undo it. They put it to a vote. It takes them all night to cross a floor. What you've got to remember is that when there's food in it, or somebody's hurt one of them, it's always unanimous.",
    "The Weevil in the Good Sack": "They put by one sack from every harvest, the best of it, for seed. It's been sitting at the back for a year, and it's looked a bit fuller every time that anybody went by. Torkel's been telling people about it. He's said, 'That's a sack that's going to surprise us.'",
    "The Hay Devil in the Loft": "You'll have seen one on a hot day, going across a field with its skirts full of straw. This one came in by the loft door, and somebody shut it. It's been going round ever since. It isn't angry. It's only that it's got to keep moving, and it's run out of room.",
    "The Flail That Nobody's Holding": "Four generations have swung it, and it's got their hands worn into the handle, one inside of the other. The last of them died in the middle of a harvest, on the upstroke. He was a man who'd never left a job half done. They took him home. They forgot to tell the flail.",
    "The Old Woman of the Last Sheaf": "You don't leave the last sheaf on the field. You plait it into an old woman, and you give her a ribbon and a place by the fire, and she keeps the luck in till the spring. They've done it for longer than they've had the jars. This year the last sheaf that they cut was in the Red Acre. Nobody liked it. Nobody liked to say. They put the ribbon on her, and they sat her down, and she said, 'Is that all?'",
    "Mistress Soot, Who Sleeps on the Sacks": "She belongs to Aud, or else it's the other way about. She's never been fed, since she's never asked. She's asleep at the moment. You can tell, because her tail's not moving. You've been standing here for some time now, and you've just seen that her tail's not moving, and that her eyes are open.",
    "The Gentleman in the Velvet Coat": "He's got beautiful manners. He's never seen anybody, so he's always assumed that everybody's a gentleman. He had the whole of the Stooks to himself, underneath, and then the plow came through his library. He's put it down to a misunderstanding. He'd like it if you'd all go away, and he's prepared to help you do it.",
    "The Turnip That Got Up": "It's only a turnip. It's had a drop a day for a year, and it's got to thinking. It's thought, 'It's dark.' It's thought, 'There's a lid.' It took until last Tuesday for it to think of the next thing. It's sitting on the stairs now, and it's trying to work out what stairs are for.",
}
TOWN = dict(
    map=TW, inn="snv_innkeeper", trainers={"snv_cook": ["cooking", "fishing"], "snv_mate": ["engineering"], "snv_captain": ["skinning"]},
    box=("mailbox_snv_innkeeper", (112, 54), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox, and it's nailed to a gatepost, at about the height of a giant's bootlace."),
    vendors={
        "snv_innkeeper": ("Gudrun Barn-Warm", "kharad", "female", 26, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "You'll be the ones who fell on the barley. Never mind it! It'll come up again, it always does. I've put you in the spoon drawer. It's lovely and dry, and it's got a cloth in it, and I've taken out most of the spoons. I can bind your hearth here as well. You'd be surprised at how many people want to come back to a drawer."),
        "snv_shop": ("Ragna Seed-Purse", "kharad", "female", 30, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "I do seed, and twine, and I do things for people who've got hands like yours. I had a man in who wanted a needle. I sold him the needle, and he's been using it to hold his roof up. If you want arrows then they're in the toothpick jar. It isn't meant to be rude."),
        "snv_smith": ("Bodvar Scythe-Straight", "kharad", "male", 15, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "It's all scythes until the frost, and then it's all plows. I like harvest. You can hear if it's sharp from two fields off, it sort of breathes. I'll do that sword of yours. Is it a sword? I'd thought that it was for getting stones out of hooves. I don't mean any offense."),
    },
    people={
        "snv_farmer": ("Torkel Long-Furrow", "kharad", "male", 27, "down", "It's four thousand acres, and it's got to be in before the frost, and that's you, and me, and whoever else fell out of the sky. I'm only joking, we've got help. But I'll not say no to a hand, however small it is. Have you eaten? You can't talk to a man about barley if you haven't had any."),
        "snv_wife": ("Aud Butter-Churn", "kharad", "female", 2, "right", "Mind where you sit, that's the butter. Everybody on this farm's under my feet, and now you *are* under my feet, I nearly had one of your lot with the broom. I feed thirty at noon, and thirty at six. It's the bread that does it. You'll never have had bread like it, and you'll never want any other."),
        "snv_daughter": ("Signy, Who Won't Eat Bread", "kharad", "female", 28, "down", "I'm not ill. Everybody asks that. I'll have an egg, and I'll have cheese, and an apple. I've not had bread for six years. I'm not making a point. I used to dream, that's all, when I'd had it. It was always the same one. I'd be a long way up, and I'd want to go, and there'd be something round my neck."),
        "snv_captain": ("Captain Vrakka Ropeburn", "orc", "female", 21, "down", "Thirty years I've been flying out of Orgrimmar, and I've been hit by lightning, and I've been hit by a wyvern, and I've never until today been hit by a *field*. We were at nine thousand feet! I looked over the side, and there was grass coming. It's not even grass. Somebody tell me what I'm looking at."),
        "snv_mate": ("Nibs Fizzlewick", "goblin", "male", 9, "right", "Good news first. It wasn't my fault. The altimeter says that we're still at nine thousand feet, and I've hit it, and it's right. So we've landed, and we haven't come down. Do you see my problem? I've got a form to fill in here, and there's no box for that."),
        "snv_cook": ("Old Zenjo", "troll", "male", 9, "up", "I went for firewood, mon. I found one stick, just the one! It took six of us to carry him. I been cooking on him since last night, and he's not half gone. So I'm not complaining. But I heard something eating in the next row, all night long, and it wasn't stopping to breathe."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"snv_cabbage", "snv_tom", "snv_pond", "snv_red", "snv_fallow", "snv_furrow", "snv_stook"}
ELSEWHERE = {
    "snv_cabbage": ("sunnavang", TW.NPCS["cabbage"], ("Lettice Graves", "forsaken", "female", 9, "down", "Wipe your feet, please, that's my hall. I came up on a kite. It was forty years ago, and I'd meant to come straight down again. But I looked in at the bottom of this one, to get out of the rain, and it had such a nice curve to it. I've got three floors now. I do have to move every spring, when they pick it.")),
    "snv_tom": ("sunnavang", TW.NPCS["tom"], ("Egil Crow-Shouter", "kharad", "male", 25, "right", "HOY! Sorry. That wasn't for you, it was for him on the hat. I shout, that's my job. Tom does the standing, and I do the shouting. They've got wise to the pair of us. There's one up there who shouts it back.")),
    "snv_pond": ("sunnavang", TW.NPCS["pond"], ("Yrsa Reed-Cutter", "kharad", "female", 13, "up", "There were eleven ducks on Monday. I count them, I like to have something to count. There were nine on Tuesday. Now there's a drake, and he won't come off the bank, and he's sitting on my foot.")),
    "snv_red": ("sunnavang", TW.NPCS["red"], ("Sigurd Red-Spoon", "kharad", "male", 44, "left", "It's a spoon to the acre. That's what my father told me, and I've done it for thirty years, and I've never spilled a drop. But it was late, and it was raining, and there was all of the south side still to do. So I tipped it. You'd have tipped it. I thought, 'What harm can it do? It's only a bit more of the same.'")),
    "snv_fallow": ("sunnavang", TW.NPCS["fallow"], ("Ketil, Who Leaves It Be", "kharad", "male", 9, "right", "It does come up. People think that it doesn't. It comes up to about here, on me, that's my shin. I get a loaf a week, and some over for the birds. My wife worked up at the north end, when we were young, and she came home, and she asked me not to put any on ours. I never asked her why. You don't, do you? You could see it in how she stood.")),
    "snv_furrow": ("sunnavang", TW.NPCS["furrow"], ("Hogni Straight-Eye", "kharad", "male", 31, "up", "Don't go any nearer. I was plowing, and I was looking at the far hedge, that's how you keep it straight. And the plow went light. I looked down behind me, and it was a lovely furrow, and it'd got *sky* in it. I've sat down. I'm not going to get up again for a while.")),
    "snv_stook": ("sunnavang", TW.NPCS["stook"], ("Tahu Stubblefoot", "tauren", "male", 9, "right", "I was the tallest man on that zeppelin. I'd been the tallest man in every room that I've ever stood in. I've been here for a week, and I've been picked up twice, and one of them called me 'little fella.' I'll tell you something, though. It's a great rest.")),
}
FACTIONS = {}
DEFAULT_FACTION = "barley_bench"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["The barley closes up behind you, and there's a place where something's been lying down. It's still warm. It was about as big as a house.", "Somebody's cut a door in the bottom of a stalk, and hung a curtain over it. There's a chair in there, and a book.", "It's a bird's nest that's come down, and it's as big as a market square, and the grass has grown up through it."],
    "behind": ["It's in behind the hedge roots, where the billhook can't get. It's dry, and it's full of old leaves.", "It's under a dropped glove. You have to lift up the thumb."],
    "island": ["You can see over the hedge from here. It goes on. There's another field, and another one behind that, all the way out, and there's one very small light in the middle of them.", "The wind goes through the top of the barley, and the whole field leans over to look at you, and then it straightens up again."],
}
from tools.sunnavang_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
