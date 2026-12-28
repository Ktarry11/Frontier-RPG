"""
Nordglim (60, step 3), the second of the four far countries (docs/thunvald_plan.md, docs/nordglim_brief.md). Read by tools/levelling_zone.py; the maps are tools/handbuilt_home_nordglim.py and handbuilt_home_nordglim_deeps.py, the fights are combat/encounters/nordglim.py and the quests are tools/nordglim_quests.py.

THE STORY. The people follow the herd, and the herd follows the lights. It's been like that for six hundred years. And this winter the lights have gone out under one window, and the herd's stopped, and it's only standing there, and everybody's waiting for somebody to go first.
"""
from tools import handbuilt_home_nordglim as TW

KEY, PREFIX = "nordglim", "nor"
LAND = "Nordglim"
UNLIT, DRUM, SLEEP = TW.UNLIT, TW.DRUM, TW.SLEEP
PARENT, DEEPS = LAND, "handbuilt_home_nordglim_deeps"
OPEN = {LAND: "handbuilt_home_nordglim"}
ZONE_LEVELS = {LAND: [60, 60], UNLIT: [60, 60], DRUM: [60, 60], SLEEP: [60, 60]}
QUEST_MAPS = {"vidmark": ("tools.handbuilt_home_vidmark", "START", None)}
REWARD_START = 317
LIFT, QUEST_LIFT = 22, 19            # rares and bosses 82, quests 80 and 81


def _m(template, sprite, shape, school, names, where=LAND, mult=None):
    return (template, 60, 60, mult, sprite, shape, school, names, where)


ROSTER = {
    "Glim Elk": _m("beast_large", "th_glim_elk", "beast", "physical", ["Points All Round", "Puts Its Head Down", "Stamps for the Others"]),
    "White Mammoth": _m("beast_large", "th_white_mammoth", "beast", "physical", ["Leans on You", "Moves You With Its Nose", "Doesn't Look Down"]),
    "Line Wolf": _m("beast_fast", "th_line_wolf", "beast", "physical", ["Been Walking Beside You", "Goes for the Slow One", "Its Turn Next"]),
    "Ice-Window Newt": _m("beast_large", "th_window_seal", "beast", "frost", ["Up Through the Hole", "Slaps the Ice", "Slides Right Into You"]),
    "Glim Moth": _m("beast_fast", "th_glim_moth", "beast", "arcane", ["Gets In Front of Your Lamp", "Green Dust", "Too Many to Count"]),
    "Wind With Somewhere to Be": _m("elemental_caster", "th_wind_walker", "caster", "frost", ["Straight Through Your Coat", "Takes Your Tent", "Never Stops to Talk"]),
    "Dark That Got Out": _m("elemental_bruiser", "th_dark_got_out", "warrior", "shadow", ["Puts Its Hand Over Your Lamp", "Stands Behind You", "Colder Than It Was"]),
    "The Elk at the Very Front": _m("beast_large", "th_rare_lastelk", "rare", "arcane", ["Won't Go Any Farther", "Lights Up to the Tips", "Whole Herd Leans In", "Looks at You for a Long Time"], mult=2.0),
    "The Mammoth Who Forgot One Thing": _m("beast_large", "th_rare_mammoth", "rare", "physical", ["It'll Come to Her", "Goes Back to Check", "Trumpets, and Then Wonders Why", "Sits Down on the Idea"], mult=2.0),
    "The Owl That's Only There When It's Light": _m("beast_fast", "th_rare_greyowl", "rare", "arcane", ["Out of the Violet", "Isn't There", "Is There", "Both Eyes at Once"], mult=1.9),
    # ---------------------------------------------------------------- the Unlit
    "Lump of the Long Night": _m("elemental_bruiser", "th_unlit", "warrior", "shadow", ["Closes In", "Feels Along the Wall for You", "Heavier Than You'd Think"], UNLIT),
    "Hound Without a Light": _m("beast_fast", "th_unlit_hound", "beast", "shadow", ["You Only Hear the Feet", "Cold Nose", "Goes Round Behind"], UNLIT),
    "Draft in the Tunnel": _m("elemental_caster", "th_cold_draft", "caster", "frost", ["Finds the Gap", "Down the Back of Your Neck", "Slams Something"], UNLIT),
    "Lamp That's Out": _m("elemental_caster", "th_lost_lamp", "caster", "shadow", ["Tries to Catch", "Smokes", "Wants a Bit of Yours"], UNLIT),
    "The Footprints With Nobody in Them": _m("elemental_caster", "th_boss_footprints", "boss", "frost", ["One Comes Down on You", "They Were Here Before You", "Goes Round You Twice"], UNLIT, 2.6),
    "What Comes In Under the Door": _m("elemental_caster", "th_boss_underdoor", "boss", "frost", ["There's Always a Gap", "In Your Bones", "Blows the Match Out"], UNLIT, 2.7),
    "The Moth That Ate the Lamps": _m("beast_large", "th_boss_candlemoth", "boss", "shadow", ["Straight at the Light", "Soot Off Its Wings", "Still Hungry"], UNLIT, 2.7),
    "The Wolf at the Back of the Line": _m("beast_large", "th_boss_backwolf", "boss", "physical", ["Never Been in a Hurry", "All the Ones Who Fell Behind", "Nobody Looks Round"], UNLIT, 2.7),
    "The Long Night, Who's Only Sat Down": _m("elemental_bruiser", "th_boss_longnight", "boss", "shadow", ["Settles", "It's Only for a Minute", "Pulls It Up Round Its Ears"], UNLIT, 2.9),
    "What the Dark's Afraid Of": _m("beast_large", "th_boss_darkafraid", "boss", "arcane", ["Comes Up Over the Edge", "Right to the Corners", "Too Much of It at Once"], UNLIT, 2.8),
    # ---------------------------------------------------------------- the caves
    "Lacing Mole": _m("beast_large", "th_drum_mole", "beast", "physical", ["Chews the Cord", "In Time", "Comes Up Underneath You"], DRUM),
    "The Beat That Lost Its Place": _m("elemental_bruiser", "th_boss_beat", "boss", "physical", ["Too Soon", "Too Late", "Starts Again From the Top"], DRUM, 2.4),
    "Cub Who Can't Settle": _m("beast_large", "th_dream_cub", "beast", "physical", ["Wants a Story", "Sits on Your Head", "Has to Go"], SLEEP),
    "Old Hibbe, Who's Been Woken Up": _m("beast_large", "th_boss_longsleep", "boss", "physical", ["What Time Do You Call This", "One Eye Open", "Where's My Breakfast"], SLEEP, 2.4),
}
HEAVY = {"The Footprints With Nobody in Them": "And the Other One", "What Comes In Under the Door": "Has the Door Off", "The Moth That Ate the Lamps": "Yours, Too", "The Wolf at the Back of the Line": "Catches Up", "The Long Night, Who's Only Sat Down": "Gets Up", "What the Dark's Afraid Of": "Morning",
         "The Beat That Lost Its Place": "All of Them Together", "Old Hibbe, Who's Been Woken Up": "Rolls Over, and Takes the Blankets"}
HEROIC_ONLY = ("What the Dark's Afraid Of",)
TABLES = {
    LAND: {"open_zone": {"Glim Elk": 4, "White Mammoth": 2, "Line Wolf": 3, "Glim Moth": 2, "Wind With Somewhere to Be": 1}, "subzones": {
        "Farandby": None, "The South Marker": {"Line Wolf": 5, "Glim Elk": 3}, "The Great Window": {"Ice-Window Newt": 5, "Glim Moth": 5, "The Owl That's Only There When It's Light": 0}, "The Dark Patch": {"Dark That Got Out": 7, "Line Wolf": 1}, "The Standing Herd": {"Glim Elk": 4, "Line Wolf": 3, "The Elk at the Very Front": 0},
        "The Shed Wood": {"Glim Elk": 5, "Glim Moth": 3}, "The Breathing Holes": {"Ice-Window Newt": 7, "Wind With Somewhere to Be": 1}, "The Drum Hills": {"White Mammoth": 5, "Wind With Somewhere to Be": 4, "The Mammoth Who Forgot One Thing": 0}, "The Last Fire": {"Wind With Somewhere to Be": 5, "Line Wolf": 3}, "The Long Track": {"Glim Elk": 4, "Line Wolf": 4, "Wind With Somewhere to Be": 2}}},
}
_N = {"herb_dreamfoil": 3, "herb_golden_sansam": 3, "herb_mountain_silversage": 5, "ore_thorium": 4}
NODES = {"nordglim": {"slots": 34, "active_percent": 0.42, "table": _N}}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "The Elk at the Very Front": [("Tine From the Front of the Herd", "two_hand", "of the Hunt", _w("polearm"), A), ("Elkhide Leggings, Lit at the Seams", "legs", "of the Restorer", _a("leather"), H), ("Lead-Elk's Bell", "neck", "of the Hunt", None, Y), ("Tracks Nobody's Trodden", "feet", "of the Eagle", _a("mail"), Y)],
    "The Mammoth Who Forgot One Thing": [("Knot in a Handkerchief", "ring", "of the Prophet", None, H), ("Mammoth-Wool Wrap", "chest", "of the Prophet", _a("cloth"), H), ("Ivory That Was Put Down Somewhere", "main_hand", "of the Champion", _w("mace_1h"), S), ("Thing She'd Forgotten", "off_hand", "of the Sorcerer", None, I)],
    "The Owl That's Only There When It's Light": [("Violet-Hour Hood", "head", "of the Sorcerer", _a("cloth"), I), ("Quill That Writes in the Dark", "ranged", "of the Sorcerer", _w("wand"), I), ("Hush-Feather Cape", "back", "of the Tiger", _a("cloth"), A), ("Talon of the Second Look", "main_hand", "of the Tiger", _w("dagger"), A)],
    "The Footprints With Nobody in Them": [("Somebody's Left Boot", "feet", "of the Defender", _a("plate"), S), ("Anklet of the Second Set of Prints", "ring", "of the Tiger", None, A), ("Cloak Nobody's Wearing", "back", "of the Invoker", _a("cloth"), I), ("Tracker's Snow-Staff", "two_hand", "of the Restorer", _w("staff"), H)],
    "What Comes In Under the Door": [("Draft-Stopper", "off_hand", "of the Defender", _w("shield"), S), ("Gloves You Can't Get Warm", "hands", "of the Sorcerer", _a("cloth"), I), ("Hinge-Pin", "main_hand", "of the Monkey", _w("dagger"), A), ("Scarf-Pin of the Cold Hall", "neck", "of the Sorcerer", None, I)],
    "The Moth That Ate the Lamps": [("Lampblack Shoulders", "shoulder", "of the Tiger", _a("leather"), A), ("Swallowed Flame", "off_hand", "of the Invoker", None, I), ("Dusty Wing-Case Belt", "waist", "of the Restorer", _a("cloth"), H), ("Wick-Trimming Sword", "main_hand", "of the Eagle", _w("sword_1h"), X)],
    "The Wolf at the Back of the Line": [("Pelt of the One Who Waits", "chest", "of the Tiger", _a("leather"), A), ("Three-Jawed Grips", "hands", "of the Champion", _a("plate"), S), ("Last-in-Line Longbow", "ranged", "of the Hunt", _w("bow"), A), ("Ring for the Ones Who Fell Behind", "ring", "of the Defender", None, S)],
    "The Long Night, Who's Only Sat Down": [("Blanket of the Long Night", "back", "of the Defender", _a("cloth"), S), ("Greatsword That Drinks the Light", "two_hand", "of the Champion", _w("sword_2h"), S), ("Circlet of the Longest Evening", "head", "of the Restorer", _a("cloth"), H), ("Greaves It Had to Get Up In", "legs", "of the Defender", _a("plate"), S)],
    "What the Dark's Afraid Of": [("Antler of First Light", "main_hand", "of the Restorer", _w("mace_1h"), H), ("Vest With a Sunrise in It", "chest", "of the Hunt", _a("mail"), Y), ("Pauldrons Bright Enough to Read By", "shoulder", "of the Champion", _a("plate"), S), ("Amulet of the Way Ahead", "neck", "of the Tiger", None, A)],
    "The Beat That Lost Its Place": [("Drumhead Buckler", "off_hand", "of the Defender", _w("shield"), S), ("Beater Wrapped in Red Wool", "main_hand", "of the Prophet", _w("mace_1h"), H), ("Bracers in Four-Four", "wrist", "of the Champion", _a("plate"), S), ("Lacing-Cord Sash", "waist", "of the Tiger", _a("leather"), A)],
    "Old Hibbe, Who's Been Woken Up": [("Bear-Warm Mittens", "hands", "of the Restorer", _a("leather"), H), ("Hibbe's Second-Best Blanket", "back", "of the Prophet", _a("cloth"), H), ("Claw He Wasn't Using", "main_hand", "of the Monkey", _w("dagger"), A), ("Blackberry-Stained Hood", "head", "of the Hunt", _a("mail"), Y)],
}
LORE = {
    UNLIT: "There are lights under every window in Nordglim, and there have been for as long as there've been people to look at them. They come up, and they go across, and they go down. Nobody makes them. The old ones say that it's only something very big, breathing out. And one night there was a window where they didn't come. It'd be easy to say that something had put them out. It's more that something had sat down in the way.",
    DRUM: "There are hills up in the northeast that go 'doom' when you walk on them. They were somebody's drums. They were left out, and it snowed. You can get in underneath the big one, where the skin's lifted, and it's the warmest place in the country, and it's keeping time. It's kept time for six hundred years. It's the herd's feet that it's listening to. And they've stopped.",
    SLEEP: "He's called Hibbe. He went in for a nap, in the autumn, before there was a town. There's a rule in Farandby that you don't slam a door. He's had some lovely long dreams, and they've got out, and they've had cubs. He's not a bad-tempered bear. But it's still dark out, and he'd only just got comfortable.",
    "The Footprints With Nobody in Them": "They go all the way down the tunnel, and they're very neat. It was the first one who went to see what was the matter with the lights. She had a lamp, and it went out, and she went on. She came home again! She had seven children. It's only the footprints that never found the way back. They've been going up and down in there, looking for the feet.",
    "What Comes In Under the Door": "You can hang a blanket. You can stuff the crack with moss. It doesn't push. It only waits until you've sat down, and you've got your boots off, and you've got a cup of something, and then there's this little cold finger, on the back of your ankle. It's never wanted to hurt anybody. It wants to come in. It's always been on the other side of the door, and it can hear that you're having a nice time.",
    "The Moth That Ate the Lamps": "They put out forty lamps, to light the way in. They were good ones. She'd never seen one before. She'd lived in there the whole of her life, in the green, and here were forty small gold things in a row, and she only wanted to see what they tasted of. She's sorry about it, now. She can feel them all in there. She's flying about in the pitch-dark with her stomach shining.",
    "The Wolf at the Back of the Line": "Every herd's got one. He isn't chasing you. He walks a little way behind the last of them, and he's never been in a hurry, and he picks up whatever gets dropped. When they went by, he was there, and when their grandmothers went by, he was there. There are three heads on him, for looking left, and for looking right, and one that's never taken its eyes off you.",
    "The Long Night, Who's Only Sat Down": "It comes in the autumn, and it goes round the world, and it goes home in the spring. It's done it since there was a world to go round. It's been on its feet the whole time. And it got to Nordglim, and there was a hollow in the ice, just the right shape. It thought that it'd have five minutes. It isn't wicked. It's never been sat down before. It hadn't known that you could.",
    "What the Dark's Afraid Of": "If you sit in the dark for long enough then you'll think that there's something in there. You'd be right. It's thinking the same about you. There's only the one thing that it won't look at, and it's down at the far end, round the corner, where there's just the least bit of green on the wall. It's been trying to tell itself that it's nothing.",
    "The Beat That Lost Its Place": "One, two, three, four. It had only the one job. It listened to eleven thousand feet going by, and it kept them all together, and it never dropped a beat for six hundred years. And they stopped. It did the next one anyway, and there was nobody there. It's been trying to find the place to come in ever since. It gets as far as three.",
    "Old Hibbe, Who's Been Woken Up": "It was the quiet that did it. He'd got so used to the feet going by overhead, and the drum. You'd sleep through that. And then it all stopped, and he lay there with his eyes shut, and he thought, 'What was that?' There's nothing worse than being woken up by nothing. Now he wants to know who's responsible, and he wants his breakfast.",
}
TOWN = dict(
    map=TW, inn="nor_innkeeper", trainers={"nor_troll": ["skinning", "leatherworking"]},
    box=("mailbox_nor_innkeeper", (202, 181), "assets/tiles/market/props/mailbox_orc.png", "It's a mailbox, and it's on a sledge of its own, and it's got a rope on the front. The label says, 'FARANDBY. (WHEREVER THAT IS TODAY.)' Somebody's crossed out 'today,' and they've written, 'this winter.'"),
    vendors={
        "nor_innkeeper": ("Sunna Pulls-Up-a-Chair", "kharad", "female", 26, "down", 60, False, ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_water", "salt"],
                          "Come in, come in, and pull the flap to! It's an inn when it's standing still. When it's moving it's a sledge with a lot of cups on it. I've never had it stand still for so long, I've even *unpacked*. I found a spoon that I'd not seen since I was married."),
        "nor_shop": ("Ravna Packs-Light", "kharad", "female", 35, "left", 60, False, ["healing_potion_sovereign", "mana_potion_sovereign", "parchment", "vial_empty", "starleaf_arrows", "starleaf_bolts", "beast_lure"],
                     "If it won't go on a sledge then I haven't got it. If you can't carry it a mile then you don't want it. (She picks up your pack with one finger, and she raises her eyebrows, and she puts it down.) Well, it's *your* back."),
        "nor_smith": ("Torgeir Runner-Smith", "kharad", "male", 47, "left", 60, True, ["whetstone", "flux_weak", "coal"],
                      "It's runners, mostly. You get about four hundred miles out of a pair. I look after ninety sledges, and there's always one of them that wants doing. And now they've all been done. I did them twice. I've started on the furniture."),
    },
    people={
        "nor_first": ("Aila Goes-First", "kharad", "female", 0, "down", "I walk at the front. It's from my mother, and it's from hers. You get up, and you have a look for the lights, and you say, 'Right, off we go.' That's the whole of it. I've not said it for nineteen days. They all come out in the morning, and they look at me."),
        "nor_last": ("Old Nils Goes-Last", "kharad", "male", 31, "right", "Somebody's got to. You look round for anybody that's been left behind, and you pick up the mittens. I've walked at the back for sixty-six years. I've never seen where we're going. I've got a very good idea of where we've *been*."),
        "nor_dwarf": ("Dovrin Plumbline", "dwarf", "male", None, "left", "Mapmaker, at yer service. I'm makin' a map o' the great northern road. It's a rare long yin. I've been on it a year an' a half. I've had tae order more paper. The funny thing is, I could swear that ma line keeps comin' round tae the left."),
        "nor_troll": ("Zuri'ka Two-Coats", "troll", "female", None, "right", "I got two coats on, mon. I got two coats on, and dere be another coat *under* dem. I come for de hides, just a week. Dey say, 'You can come along wit' us, we be goin' south.' Dat be last spring! I don't tink dey know what south *is*."),
    })
COUNSEL = set(TOWN["vendors"]) | set(TOWN["people"])
HUB_GIVERS = COUNSEL | {"nor_stones", "nor_shed", "nor_window", "nor_holes", "nor_dark", "nor_drum", "nor_fire"}
ELSEWHERE = {
    "nor_stones": ("nordglim", TW.NPCS["stones"], ("Biret Sits-With-Stones", "kharad", "female", 24, "up", "They aren't ours. They were here when the first of us came by. Somebody's made them, and they've made them so carefully, and they've got them all looking the one way. I had it in my head that they were a signpost. And I came and sat behind one, to see what it was looking at. It's another *elk*.")),
    "nor_shed": ("nordglim", TW.NPCS["shed"], ("Ante Horn-Gatherer", "kharad", "male", 16, "left", "They drop them here. They've done it every year, right in this one spot, they'll hold on to them for weeks to get here. It's not a wood. It only looks like one if you're a long way off, or you're a bird. I've had a robin nest in one. I hadn't the heart to tell her.")),
    "nor_window": ("nordglim", TW.NPCS["window"], ("Marja Lies-on-the-Ice", "kharad", "female", 8, "up", "Come down here! You can't see it from up there. You've got to lie on your front, and put your hands round your face. There. That's the green. It comes up slowly, and it stops, and it goes away. It's about one to every nine of mine. I've been counting. It used to be one to every seven.")),
    "nor_holes": ("nordglim", TW.NPCS["holes"], ("Oddvar Nine-Holes", "kharad", "male", 7, "down", "Keep your voice down, they can hear you through the ice. (He's got nine lines, one on each finger, and there's one round his nose.) I've not had a bite since the feet stopped. It was the feet that kept them moving about. I'm very worried. I'm also very comfortable. I don't know what to do.")),
    "nor_dark": ("nordglim", TW.NPCS["dark"], ("Eira Lights-the-Lamps", "kharad", "female", 40, "up", "I've put out forty. I put them all in a line, so that you'd be able to find your way in and back again. And I came back in the morning, and they were cold. I did it again. I've got four left. I'm not going to be beaten by a *patch*. I only need to know what sort of a dark it is.")),
    "nor_drum": ("nordglim", TW.NPCS["drum"], ("Kauko Stands-on-Drums", "kharad", "male", 18, "down", "You don't hit it. You *stand* on it. (He bends his knees, and the hill goes 'doom,' and you can feel it in your back teeth.) That's the only way to do it with one this size. My dad taught me. You've got to be the right weight. It's why I'm always eating.")),
    "nor_fire": ("nordglim", TW.NPCS["fire"], ("Granny Vesla", "kharad", "female", 28, "right", "I keep the fire in. It's been going since before we started walking. One of us always stops behind with it, and there's one who runs ahead and lights the next, and that way it's only ever the one fire. I'm supposed to put this one out when the last of them's gone by. They've not gone *by*.")),
}
FACTIONS = {}
DEFAULT_FACTION = "orgrimmar"
CACHES = {LAND: (5, 60)}
FOUND = {
    "glade": ["There's a ring of small boots, all pointing in, and a black patch in the middle where there was a fire. There's a biscuit left on a stone. It's rock hard. It's got a bite out of it, and the teeth are very small.", "Somebody's built a wall of snow here, as high as your chest, and they've lain down on the soft side of it. You can see the shape. There's another shape, right up next to it, and it's a dog.", "It's a tent, about up to your knee. It's been made for a doll, and it's got a little sledge outside."],
    "behind": ["It's a drift, and it's hollow. You put your arm in up to the shoulder, and there's a box, and there's a label on it that says 'NEXT TIME ROUND.'", "There's a gap in behind the rock, and it's out of the wind, and it's so quiet that your ears ring. Somebody's scratched a line of marks. It's days, or it's elk."],
    "island": ["There's ice all the way round it, and it's all moving, green and violet. You feel as if you're on a boat.", "It's a hump of old snow, and the lights go right underneath it. You can see your own shadow. It's above you, on the mist."],
}
from tools.nordglim_quests import CALLED, FETCH_DROPS, FIGHTS, QUESTS, STARTER_DROPS, STARTER_IDS, TOPICS  # noqa: E402,F401
