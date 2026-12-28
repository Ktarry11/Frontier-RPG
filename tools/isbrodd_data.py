"""
Isbrodd (60, step 3), the third of the four far countries (docs/thunvald_plan.md, docs/isbrodd_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_isbrodd.py and handbuilt_home_isbrodd_deeps.py, the fights are combat/encounters/isbrodd.py and the quests are tools/isbrodd_quests.py.

THE STORY. It's the highest place that there is, and nobody goes up on their own. There's a hut at the end of it, and there's a book in the hut, and there've been eleven years of people coming down again and saying that there wasn't anything to see.
There were two people who went up together, and they came down on separate ropes, and they've not spoken since.
"""
from tools import handbuilt_home_isbrodd as TW

KEY, PREFIX = "isbrodd", "isb"
LAND = "Isbrodd"
HUT, CHIMNEY, NEST = TW.HUT, TW.CHIMNEY, TW.NEST
PARENT, DEEPS = LAND, "handbuilt_home_isbrodd_deeps"
OPEN = {LAND: "handbuilt_home_isbrodd"}
ZONE_LEVELS = {LAND: [60, 60], HUT: [60, 60], CHIMNEY: [60, 60], NEST: [60, 60]}
QUEST_MAPS = {"skarhavn": ("tools.handbuilt_home_skarhavn", "START", None)}
REWARD_START = 343
LIFT, QUEST_LIFT = 22, 19            # rares and bosses 82, quests 80 and 81


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Ledge Goat": _m("beast_large", "th_ledge_goat", "beast", "physical", ["Was Here First", "Comes Down on You Like a Sack", "Four Feet on a Penny"]),
    "Cornice Cat": _m("beast_fast", "th_cornice_cat", "beast", "physical", ["Off the Rock Above You", "Tail Like a Rope", "Didn't Leave a Print"]),
    "Alp Badger": _m("beast_large", "th_alp_badger", "beast", "physical", ["It's Been at the Honey", "Sticky Paws", "Won't Be Moved On"]),
    "Rope-Cutter Crow": _m("beast_fast", "th_rope_crow", "beast", "physical", ["Snip", "Looks at the Knot", "Off With Your Glove"]),
    "Alp Bee": _m("beast_fast", "th_alp_bee", "beast", "nature", ["As Big as a Loaf", "Bumps Into You", "Means It This Time"]),
    "Small Avalanche": _m("elemental_bruiser", "th_small_avalanche", "warrior", "frost", ["Picks You Up on the Way", "Down the Back of Your Coat", "Gets Bigger as It Goes"]),
    "View-Keeper": _m("humanoid_warrior", "th_view_keeper", "warrior", "physical", ["Nothing to See", "Turns You Round by the Shoulders", "Stands In Front of It"]),
    "The Goat on the Ledge That Isn't There": _m("beast_large", "th_rare_ledgegoat", "rare", "physical", ["Looks Down at You", "How Did It Get Up There", "Takes a Step Sideways", "Doesn't Look Before It Jumps"], mult=2.0),
    "The Snowman Nobody Built": _m("beast_large", "th_rare_snowman", "rare", "frost", ["Somebody's Hat", "Closer Than He Was", "Very Cold Hug", "Didn't Move, Did He"], mult=2.0),
    "The Eagle Who Lives Underneath You": _m("beast_fast", "th_rare_beloweagle", "rare", "physical", ["Comes Up at You", "Got the Sun Behind Her, and It's Below", "Both Feet, From Under", "Off the Edge and Back"], mult=1.9),
    # ---------------------------------------------------------------- the Last Hut
    "View-Keeper in Slippers": _m("humanoid_warrior", "th_hut_warden", "warrior", "physical", ["We're Shut", "Mind the Rug", "Wipe Your *Feet*"], HUT),
    "Guest Who Signed In Twice": _m("elemental_caster", "th_twice_guest", "caster", "frost", ["Been Waiting for Dinner", "Is This Your Bunk", "Cold Feet"], HUT),
    "Smoke From No Fire": _m("elemental_caster", "th_stove_smoke", "caster", "shadow", ["In Your Eyes", "Follows You to Whichever Side", "Smells of Socks"], HUT),
    "Rope That's Been Let Go": _m("elemental_bruiser", "th_loose_rope", "warrior", "nature", ["Round Your Ankle", "Holds On", "Won't, This Time"], HUT),
    "The Rope With Something on the Other End": _m("elemental_bruiser", "th_boss_otherend", "boss", "physical", ["Tug", "Pulls Back", "Takes Up the Slack"], HUT, 2.6),
    "The Stove That Won't Be Lit": _m("elemental_bruiser", "th_boss_stove", "boss", "fire", ["Sulks", "Clanks the Door at You", "Wet Wood"], HUT, 2.7),
    "The Guest Who Never Checked Out": _m("beast_large", "th_boss_lastguest", "boss", "physical", ["This Is His Bunk", "Had the Last of the Jam", "Snores"], HUT, 2.7),
    "The Avalanche, Held Up for Now": _m("elemental_bruiser", "th_boss_avalanche", "boss", "frost", ["Been Very Patient", "Comes Through a Bit More", "Don't Shout"], HUT, 2.7),
    "Warden Ulfar, Who Says There's Nothing to See": _m("humanoid_warrior", "th_boss_warden", "boss", "shadow", ["Draws the Curtain", "It's Only Cloud", "Tears That Page Out"], HUT, 2.9),
    "The View": _m("elemental_caster", "th_boss_view", "boss", "arcane", ["Takes Your Breath Away", "All of It at Once", "You're Very Small"], HUT, 2.8),
    # ---------------------------------------------------------------- the caves
    "Icicle With Ideas": _m("elemental_bruiser", "th_icicle", "warrior", "frost", ["Point Down", "Lets Go", "Been Thinking About You"], CHIMNEY),
    "The Echo That Said It First": _m("elemental_caster", "th_boss_echo", "boss", "frost", ["Before You'd Opened Your Mouth", "In Your Own Voice", "Has the Last Word"], CHIMNEY, 2.4),
    "Nestling, Still Hungry": _m("beast_fast", "th_nestling", "beast", "physical", ["Open Wide", "Thinks That You're Lunch", "Louder Than You'd Believe"], NEST),
    "The Hen Who Sat on a Hill": _m("beast_large", "th_boss_bighen", "boss", "nature", ["Ruffles Up", "Gets You Under a Wing", "That's Hers"], NEST, 2.4),
}
HEAVY = {"The Rope With Something on the Other End": "It Was Stronger Than You", "The Stove That Won't Be Lit": "Goes Up All at Once", "The Guest Who Never Checked Out": "Rolls Out of the Top Bunk", "The Avalanche, Held Up for Now": "Well, That's Done It", "Warden Ulfar, Who Says There's Nothing to See": "Shuts the Shutters on You", "The View": "Straight Down, and Straight Up",
         "The Echo That Said It First": "Louder", "The Hen Who Sat on a Hill": "Sits on You"}
HEROIC_ONLY = ("The View",)
TABLES = {
    LAND: {"open_zone": {"Ledge Goat": 4, "Cornice Cat": 2, "Alp Badger": 2, "Rope-Cutter Crow": 2}, "subzones": {
        "Taubo": None, "The Flower Alp": {"Alp Bee": 5, "Alp Badger": 4, "Ledge Goat": 2, "The Goat on the Ledge That Isn't There": 0}, "The Switchbacks": {"Ledge Goat": 4, "Rope-Cutter Crow": 5, "Small Avalanche": 1}, "The Halfway Stone": {"Rope-Cutter Crow": 4, "Cornice Cat": 3}, "The Pin": {"Rope-Cutter Crow": 5, "Ledge Goat": 3, "The Eagle Who Lives Underneath You": 0},
        "The Blue Fall": {"Small Avalanche": 6, "Cornice Cat": 3}, "The Cold Shoulder": {"Cornice Cat": 5, "Small Avalanche": 4, "The Snowman Nobody Built": 0}, "The Last Hut": {"View-Keeper": 7, "Small Avalanche": 1}, "The Knife": {"View-Keeper": 4, "Small Avalanche": 3}, "The Top": None}},
}
_N = {"herb_dreamfoil": 4, "herb_golden_sansam": 3, "herb_mountain_silversage": 6, "ore_thorium": 5}
NODES = {"isbrodd": {"slots": 34, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Goat on the Ledge That Isn't There": [("Hoof-Grip Boots", "feet", "of the Monkey", _a("leather"), A), ("Curl of the Impossible Goat", "off_hand", "of the Sorcerer", None, I), ("Sidestep Cinch", "waist", "of the Tiger", _a("leather"), A), ("Mantle From Halfway Up Nothing", "shoulder", "of the Hunt", _a("mail"), Y)],
    "The Snowman Nobody Built": [("Hat That Turned Up on Its Own", "head", "of the Prophet", _a("cloth"), H), ("Snowman's Left Arm", "two_hand", "of the Sorcerer", _w("staff"), I), ("Coal-Button Breastplate", "chest", "of the Defender", _a("plate"), S), ("Carrot, Frozen Solid", "main_hand", "of the Tiger", _w("dagger"), A)],
    "The Eagle Who Lives Underneath You": [("Updraft Cloak", "back", "of the Hunt", _a("cloth"), Y), ("Pinion Bow of the Under-Eagle", "ranged", "of the Tiger", _w("bow"), A), ("Talon-Marked Bracers", "wrist", "of the Champion", _a("plate"), S), ("Signet of Looking Down", "ring", "of the Hunt", None, Y)],
    "The Rope With Something on the Other End": [("Ninety Feet of Good Rope", "waist", "of the Champion", _a("mail"), Y), ("Belay Gloves", "hands", "of the Defender", _a("plate"), S), ("Knot That's Never Slipped", "neck", "of the Defender", None, S), ("Grapnel of the Porch", "main_hand", "of the Champion", _w("axe_1h"), S)],
    "The Stove That Won't Be Lit": [("Stove-Door Shield", "off_hand", "of the Defender", _w("shield"), S), ("Damp Kindling", "ranged", "of the Prophet", _w("wand"), H), ("Poker That Finally Did It", "main_hand", "of the Champion", _w("sword_1h"), S), ("Oven-Cloth Wraps", "wrist", "of the Sorcerer", _a("cloth"), I)],
    "The Guest Who Never Checked Out": [("Club He'd Hung on the Peg", "two_hand", "of the Champion", _w("mace_2h"), S), ("Room Key, Number Nine", "ring", "of the Restorer", None, H), ("Blanket Worn as a Vest", "chest", "of the Restorer", _a("leather"), H), ("Slippers That Belonged to the Hut", "feet", "of the Prophet", _a("cloth"), H)],
    "The Avalanche, Held Up for Now": [("Shoulder That Was Holding It Up", "shoulder", "of the Defender", _a("plate"), S), ("Snow-Shovel Glaive", "two_hand", "of the Tiger", _w("polearm"), A), ("Leggings Full of Snow", "legs", "of the Sorcerer", _a("cloth"), I), ("Charm Against Shouting", "neck", "of the Eagle", None, X)],
    "Warden Ulfar, Who Says There's Nothing to See": [("Crown of the Shut Shutters", "head", "of the Champion", _a("plate"), S), ("Ulfar's Page-Knife", "main_hand", "of the Tiger", _w("dagger"), A), ("Eleven Years of Torn-Out Pages", "off_hand", "of the Prophet", None, H), ("Curtain-Cord Leggings", "legs", "of the Hunt", _a("mail"), Y)],
    "The View": [("Helm With No Visor", "head", "of the Defender", _a("plate"), S), ("Spyglass, Pointed the Other Way", "ranged", "of the Tiger", _w("gun"), A), ("Vestment of the Whole Horizon", "chest", "of the Sorcerer", _a("cloth"), I), ("Band You Can See Through", "ring", "of the Prophet", None, H)],
    "The Echo That Said It First": [("Gorget of the Last Word", "neck", "of the Invoker", None, I), ("Hood That Finishes Your Sentences", "head", "of the Restorer", _a("leather"), H), ("Same Sword, Slightly Later", "main_hand", "of the Monkey", _w("sword_1h"), A), ("Blue-Ice Greaves", "legs", "of the Champion", _a("plate"), S)],
    "The Hen Who Sat on a Hill": [("Down-Stuffed Jerkin", "chest", "of the Hunt", _a("mail"), Y), ("Half an Eggshell", "off_hand", "of the Defender", _w("shield"), S), ("Broody Mantle", "shoulder", "of the Restorer", _a("cloth"), H), ("Whole Pine, Sharpened", "two_hand", "of the Champion", _w("polearm"), A)],
}
LORE = {
    HUT: "It was put up for whoever got that far, so that they'd have somewhere to sit down. There's a stove, and there are ten bunks, and there's a book. You'd sign your name, and you'd go out on the balcony, and then you'd come back in again and write down what you'd seen. That was the rule. And then there was a new warden. The balcony's shut for repairs. It's been shut for eleven years. If you look at the book then you can see where the pages have come out.",
    CHIMNEY: "It's a crack in the Blue Fall, and it goes straight up. Everybody shouts into it. You'd have to be made of stone not to. It'd give you back whatever you'd said, just as you'd said it, and it did that for a very long time, and it was always second. It thought about that. And it got quicker.",
    NEST: "You could fit a chapel in it. They say she's the last of the ones who used to carry the mail. She found the best ledge on the mountain, and she built it all out of pines, and she sat down on something round. It's been forty years. Anybody else would've had a look by now.",
    "The Rope With Something on the Other End": "You tie on in the porch. Everybody does, it's the rule, and there's somebody on the other end, and that's how you know that you'll be all right. One night they all came in, and they all untied, and there was one end left over. It was still tight. They gave it a pull. It gave them one *back*. They've been taking turns to hold it ever since.",
    "The Stove That Won't Be Lit": "It's been the same with everybody. You get in, and your fingers are blue, and there's a stove, and you could cry. And it won't go. It isn't the wood. It's been lit eleven thousand times, by people who were so glad to see it, and they'd got themselves warm, and they'd turned their backs on it, and there's not been one of them who ever said thank you.",
    "The Guest Who Never Checked Out": "He came in out of the snow, and he hung his club on the peg, and he put himself down in the book as 'One.' He was very quiet. He was only going to stay the night. But it was a good bunk, and there was jam. He's nine feet tall, and he's white all over, and none of the wardens has ever liked to bring it up. He owes for four thousand and eleven nights.",
    "The Avalanche, Held Up for Now": "The whole of the back wall's snow. It came down one spring, and it got as far as the pantry, and somebody shouted, 'Not *now*!' And it stopped. It's been very good about it. It's leaning on the other side of the boards with its hands in its pockets. It'd like to know when would be convenient.",
    "Warden Ulfar, Who Says There's Nothing to See": "He went out on the balcony, on his first night, and it was clear. He was out there until the morning. He came back in, and he read the book, right from the beginning, and he saw that they'd all of them seen it, and they'd all put it down, and nobody'd ever done anything about it. He was very frightened. He got a knife out of the drawer. He's only ever wanted everybody to be able to go home and not think about it.",
    "The View": "You go up a mountain to look at the view. You don't think that it might've been up there all that time, with nobody to look at it. It's been behind that shutter for eleven years. It's a good deal bigger than the balcony. It'd got so much to show somebody, and it can't do it a bit at a time.",
    "The Echo That Said It First": "It isn't easy, being an echo. You never get to start. You've got to wait until somebody else has had an idea, and you've got to be so careful with it, and give it back just the way it was, and they only laugh. So it started to guess. It got quite good. These days it knows what you're going to say before you do, and it'd like you to tell it that it was right.",
    "The Hen Who Sat on a Hill": "She's sat there through forty winters, with the snow up to her chin. All of the others hatched, and flew off, and had eggs of their own. She's never got up. She can feel it in there. It taps, and she taps back. She doesn't know that it's the mountain that's tapping, and she doesn't know that it isn't an egg. Nobody's had the heart. Though there *is* something in there, and it does get louder.",
}
TOWN = dict(
    map=TW, inn="isb_innkeeper", trainers={"isb_goblin": ["engineering"], "isb_her": ["leatherworking", "skinning"]},
    box=("mailbox_isb_innkeeper", (120, 229), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox, and it's tied to the wall, and the wall's tied to the bell tower. There's a tag on the rope, and it says, 'IF THIS IS LOOSE THEN TELL FRODE. IF FRODE'S LOOSE THEN *RUN*.'"),
    vendors={
        "isb_innkeeper": ("Hedda Feeds-Them-Up", "kharad", "female", 2, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Are you going up, or are you coming down? If you're going up then you'll want the big bowl. If you're coming down then you'll want the big bowl and a chair. It's always cheese. We've got eleven hundred cows, and it's too steep to take the milk anywhere."),
        "isb_shop": ("Leif Ends-of-Rope", "kharad", "male", 33, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "How long do you want it? They all say, 'As long as you've got.' I'm asking how long you want it *to be*. (He holds up two ends.) That one's for going up on. That one's for hanging your trousers on. You'd be surprised how few people check."),
        "isb_smith": ("Tyra Six-Points", "kharad", "female", 3, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "It's boot spikes. It's six to a foot, and you want to lose none of them. I count them out to you, and when you come down I count them in. I've got a jar for the ones that come back on their own. You'd not believe what a goat can pass."),
    },
    people={
        "isb_mayor": ("Frode All-the-Knots", "kharad", "male", 6, "down", "Welcome to Taubo. Hold still a moment. (He's got a rope round your middle, and he's tied it to himself, and he's tied himself to a wall.) There we are. You can go anywhere you like. We're all on the one rope, here. If I trip over a bucket then the baker sits down."),
        "isb_undead": ("Cuthbert Merriweather", "undead", "male", None, "left", "I'm on a walking holiday! I've done all the big ones. I fell off Blackrock, I fell off Hyjal, I fell off a very nice one in Dun Morogh. One just pops it all back in. They won't let me on *this* one until I've got a partner. It's rather put me on the spot."),
        "isb_goblin": ("Trixa Ledgewhistle", "goblin", "female", None, "left", "I've got two words for you, pal, and they're *chair lift*. You sit down at the bottom, you get up at the top, there's a gift shop. I pitched it to the mayor. He looked at me like I'd offered to sell him his own feet. He says to me, 'But then you'd be *up there*, and you'd not have gone up.'"),
        "isb_her": ("Ragnheid Never-Let-Go", "kharad", "female", 14, "down", "You'll want a guide, and that's me. I've been to the top forty-four times, and there's nobody who's been on my rope that didn't come home. (She's got a very big coil over one shoulder. There are two loops on it. One of them's empty, and it's been kept very clean.) There's another guide. We don't talk about him."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"isb_alp", "isb_halfway", "isb_pin", "isb_fall", "isb_shoulder", "isb_hut", "isb_bees"}
ELSEWHERE = {
    "isb_alp": ("isbrodd", TW.NPCS["alp"], ("Kari Cow-Bell", "kharad", "female", 13, "down", "That's Buttercup, that's Daisy, that's Death. She was the kids' turn. You hear that? They've each got their own bell, and I had them tuned. If they're all up at the top end of the meadow then it's a chord. If there's one missing then I've got an itch in my ear all night.")),
    "isb_halfway": ("isbrodd", TW.NPCS["halfway"], ("Sturla Says-He-Didn't", "kharad", "male", 42, "down", "This is the Halfway Stone. You're allowed to turn round here, and nobody'll say a word. I sit by it. I tell people that it's a good place to stop. I was a guide. (He's got a loop of rope round his waist, and it isn't tied to anything.) Did she send you? What did she say that I *did*?")),
    "isb_pin": ("isbrodd", TW.NPCS["pin"], ("Bjarte Hangs-the-Washing", "kharad", "male", 47, "right", "It's a grand spot for drying. You get the wind, and it's warm, it's always got a bit of a hum in it. It's a pin. It's what the first chain's fixed to. It goes right through the mountain, and there's a nut on the other side. My shirts have been hanging crooked since the autumn. I've checked the line. It isn't the *line*.")),
    "isb_fall": ("isbrodd", TW.NPCS["fall"], ("Signe Waits-for-the-Ice", "kharad", "female", 8, "left", "It's moving, you know. It goes about as fast as your fingernails. I put a stake in it when I was twenty, up there by the blue bit. I'm going to be here when it gets to the bottom. That's in four years. I'm going to pull it out, and I'm going to have my tea, and I'll put in another one.")),
    "isb_shoulder": ("isbrodd", TW.NPCS["shoulder"], ("Embrik Tent-Peg", "kharad", "male", 16, "down", "I'm only acclimatizing. You've got to stop here for a night, so that your blood gets used to it. I stopped here for a night. And I thought, 'I'd better have another one, to be on the safe side.' It was nineteen years in March. I've got a very nice tent. I can see the top from my bed.")),
    "isb_hut": ("isbrodd", TW.NPCS["hut"], ("Little Warden Osk", "kharad", "male", 25, "left", "The hut's shut. I mean, it's open, but there's nothing to see. That's what I'm to say. I say it to everybody who gets up here. Some of them have sat down and cried. (He looks behind him.) I've never been out on the balcony. I asked if I could, once. I've got to do the whole of the washing-up till spring.")),
    "isb_bees": ("isbrodd", TW.NPCS["bees"], ("Halla Hums-Back", "kharad", "female", 32, "down", "Mmmm. No, you've got to do it lower. They like it if you join in. They're a good size, these, they're from up here. You get about a barrel off each hive, and it tastes of whatever was out that week. I've got one that tastes of a *Tuesday*. I'm not making it up, I'll let you try it.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["It's a little lawn, tucked in under the rock, and it's full of blue flowers. Somebody's left a cup here, upside down on a stone. It says 'TAKE A DRINK, IT'S A LONG WAY' on the bottom.", "There's a row of walking sticks, stood up in the grass. There must be fifty. They've each got a tag with a name on, and a date, and the word 'DONE.'", "There's a picnic. There's a rug, and there's a basket, and there are two plates. They've been here for years. There are flowers coming up through the rug."],
    "behind": ["You've got to breathe in to get through. It's dry in here, and there's a bit of old rope tied to nothing, and a biscuit tin.", "There's a crack behind the big rock, and there's a draft coming up it that smells of clouds."],
    "island": ["It's a flat rock in the middle of the brook, and you've got to jump. There's a cowbell on it. You pick it up, and all the cows look round.", "You could sit here all day. Somebody has, and they've worn it to the shape of them."],
}
from tools.isbrodd_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
