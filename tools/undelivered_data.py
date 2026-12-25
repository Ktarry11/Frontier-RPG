"""
The Undelivered (24-27) and The Long Address (26-29), between Eastern Hillsbrad and Arathi, the back and the front of one envelope: where every letter ends up that never got there. Read by tools/levelling_zone.py; the maps are
tools/handbuilt_home_undelivered.py, handbuilt_home_long_address.py and handbuilt_home_undelivered_deeps.py, the fights are combat/encounters/undelivered.py, and the plan is docs/undelivered_brief.md.

THE STORY. Letters that go astray blow in here, and the posties of Postmark used to pick them up and take them on. Then the Postmaster General shut the doors, and nothing's
gone out for years. A long time ago he took a black-edged letter to a woman and sat up all night with her, and it was the wrong house. Nobody had died. After that he said
that no letter was ever going to hurt anybody again. The twist is that he isn't in there. He walked out years ago, and he's sitting in Return to Sender with no hat on. It's
only the uniform that's kept going to work. Her answer's been in his own pigeonhole the whole time. He wouldn't open it, because it was addressed to him.
"""
from tools import handbuilt_home_undelivered as UN
from tools.build_durotar_quests import fetch, kill
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import gather, boss, carry, deliver, explore as _explore

KEY, PREFIX = "undelivered", "un"
LAND, LONG, OFFICE, INKWELL = "The Undelivered", "The Long Address", "The Dead Letter Office", "The Inkwell"
U, L_, O_, I_ = "undelivered", "long_address", "dead_letter_office", "inkwell"
PARENT, DEEPS = LONG, "handbuilt_home_undelivered_deeps"
OPEN = {LAND: "handbuilt_home_undelivered", LONG: "handbuilt_home_long_address"}
ZONE_LEVELS = {LAND: [24, 27], LONG: [26, 29], OFFICE: [26, 30], INKWELL: [25, 28]}
QUEST_MAPS = {}
REWARD_START = 41


def _m(template, lo, hi, sprite, shape, school, names, where=LAND, mult=None):
    return (template, lo, hi, mult, sprite, shape, school, names, where)


ROSTER = {
    "Loose Leaf": _m("elemental_caster", 24, 26, "cs_bookswarm", "caster", "arcane", ["Flaps at You", "Edge On", "Page Two"]),
    "Postman's Dog": _m("beast_large", 24, 27, "fe_longtooth_wolf", "beast", "physical", ["Trouser Leg", "Behind the Gate", "Won't Let Go of It"]),
    "Gum-Stuck Spider": _m("beast_fast", 24, 26, "spider_2", "beast", "nature", ["Tacky Bite", "Glues Your Boots", "Stuck Fast"]),
    "Stamp-Moth": _m("beast_fast", 24, 26, "sk_sky_moth", "beast", "nature", ["Dusty Wing", "Licks You", "Perforated"]),
    "Small-Print Imp": _m("elemental_caster", 25, 27, "imp_1", "caster", "fire", ["Subject to Change", "Terms Apply", "Without Notice"]),
    "Something He Crossed Out": _m("elemental_caster", 26, 28, "cs_ink_thrall", "caster", "shadow", ["Scribble", "Struck Through", "Blots You"]),
    "Runny Blot": _m("elemental_bruiser", 26, 28, "cs_hollow_shade", "bruiser", "shadow", ["Spreads", "Gets on Everything", "Won't Come Out"]),
    "Junk Mailer": _m("humanoid_rogue", 27, 29, "goblin_overseer", "warrior", "physical", ["Once-Only Offer", "Foot in the Door", "Act Now"]),
    "Parcel That Bites": _m("beast_large", 25, 27, "cs_crated_specimen", "bruiser", "physical", ["This Way Up", "Handle With Care", "Contents Settled"]),
    "Wrong Address": _m("undead_caster", 26, 29, "scholo_ghost_servant", "caster", "frost", ["Try Next Door", "No Such Person", "Looks Right Through You"]),
    "Chalk Hare": _m("beast_fast", 26, 28, "cs_meadow_hare", "beast", "physical", ["Both Back Feet", "Zigzag", "Boxes Your Ears"]),
    "Ink-Fishing Heron": _m("beast_fast", 27, 29, "ps_reed_heron", "beast", "physical", ["Stands Very Still", "Got You", "Blue Beak"]),
    # ---------------------------------------------------------------- rares
    "Rex, Who's Had Nine Postmen": _m("beast_large", 27, 27, "sdb_kennel_hound", "rare", "physical", ["Hello, Ten", "Over the Gate", "Shaken About", "He's Got a Bag in There Already"], mult=1.7),
    "The Smudge": _m("elemental_bruiser", 28, 28, "cs_ruin_shade", "rare", "shadow", ["Thumbprint", "Rubs You Out a Bit", "Can't Read You", "Made It Worse"], mult=1.7),
    "First Edition": _m("elemental_caster", 26, 26, "hb_appendix", "rare", "arcane", ["Uncut Pages", "Do Not Touch", "Foxed", "Signed by the Author"], mult=1.7),
    "Aunt Lavinia, Who Only Writes for Money": _m("undead_caster", 29, 29, "scholo_boss_noble_lady", "rare", "shadow", ["Hoping This Finds You Well", "After All I've Done", "P.S.", "A Small Loan"], mult=1.7),
    # ---------------------------------------------------------------- the Dead Letter Office
    "Sorting Clerk, Night Shift": _m("undead_caster", 26, 29, "az_ghost_arcanist", "caster", "arcane", ["Wrong Pile", "Shush", "Filed"], OFFICE),
    "Second-Class Porter": _m("elemental_bruiser", 26, 29, "cs_hauling_golem", "bruiser", "physical", ["Drops It", "Drops It Again", "That Was Fragile"], OFFICE),
    "Paper Cut": _m("elemental_caster", 27, 29, "cs_starchart_spectre", "warrior", "physical", ["You Didn't Feel That", "You Did Feel That", "Stings"], OFFICE),
    "Red-Ink Man": _m("humanoid_caster", 27, 29, "cv_demon_clerk", "caster", "fire", ["Overdue", "Very Overdue", "Underlined"], OFFICE),
    "Flock of Final Reminders": _m("beast_fast", 27, 29, "dw_book_flock", "beast", "physical", ["Under the Door", "Through the Window", "Down the Chimney"], OFFICE),
    "Something for You to Sign For": _m("elemental_bruiser", 27, 27, "rl_gilded_golem", "boss", "physical", ["Corner of the Box", "Lift With Your Knees", "This Is Heavy"], OFFICE, 2.4),
    "The Franking Machine": _m("elemental_bruiser", 27, 27, "sc_saw_construct", "boss", "physical", ["Ker-Chunk", "Feeds You Through", "Goes Faster"], OFFICE, 2.4),
    "A Strongly Worded Letter": _m("elemental_caster", 28, 28, "cs_page_golem", "boss", "arcane", ["Dear Sir", "In No Uncertain Terms", "Writes in Capitals"], OFFICE, 2.4),
    "The Poison Pen": _m("elemental_caster", 29, 29, "cs_inkwyrm", "boss", "nature", ["Everybody Knows", "Unsigned", "Presses Harder"], OFFICE, 2.4),
    "The Postmaster General": _m("humanoid_warrior", 30, 30, "dm_noble_general", "boss", "physical", ["Brass Buttons", "Return to Sender", "Nobody in the Collar"], OFFICE, 2.7),
    "The Chain Letter": _m("elemental_bruiser", 30, 30, "rd_boss_linkjaw", "boss", "shadow", ["Send This to Seven Friends", "Or Else", "It Worked for Gladys"], OFFICE, 2.5),
    # ---------------------------------------------------------------- the Inkwell
    "Bottled Ink": _m("elemental_caster", 25, 27, "sun_spawn_of_shadow", "caster", "shadow", ["Drip", "All Over Your Hands", "Stained"], INKWELL),
    "Pen-Chewer": _m("beast_fast", 25, 27, "rat_plague_2", "beast", "nature", ["Chews the End", "Blue Teeth", "Nibbled"], INKWELL),
    "The Last Drop": _m("elemental_caster", 28, 28, "sun_shadow_of_tethys", "boss", "shadow", ["Runs Down Your Arm", "Same Word Again", "Nearly Dry"], INKWELL, 2.4),
}
HEAVY = {"Something for You to Sign For": "Lands on Your Foot", "The Franking Machine": "FIRST CLASS", "A Strongly Worded Letter": "Yours Faithfully", "The Poison Pen": "Your Husband Knows", "The Postmaster General": "Both Doors",
         "The Chain Letter": "Seven Years' Bad Luck", "The Last Drop": "Full Stop"}
HEROIC_ONLY = ("The Chain Letter",)
TABLES = {
    LAND: {"open_zone": {"Loose Leaf": 4, "Postman's Dog": 3}, "subzones": {
        "Postmark": None, "The Small Print": {"Small-Print Imp": 5, "Loose Leaf": 4, "First Edition": 0}, "The Flap": {"Gum-Stuck Spider": 5, "Stamp-Moth": 4},
        "The Birch Fold": {"Loose Leaf": 4, "Stamp-Moth": 3, "Postman's Dog": 3}, "Return to Sender": {"Parcel That Bites": 5, "Postman's Dog": 3, "Rex, Who's Had Nine Postmen": 0}}},
    LONG: {"open_zone": {"Chalk Hare": 4, "Wrong Address": 3}, "subzones": {
        "The Address": {"Something He Crossed Out": 4, "Wrong Address": 3, "Chalk Hare": 2}, "The Blot": {"Runny Blot": 4, "Something He Crossed Out": 3, "Ink-Fishing Heron": 3, "The Smudge": 0},
        "The Cancelled Ground": {"Wrong Address": 4, "Junk Mailer": 3}, "The Stamp": {"Junk Mailer": 5, "Ink-Fishing Heron": 2, "Aunt Lavinia, Who Only Writes for Money": 0},
        "The Sender's Corner": {"Chalk Hare": 5, "Wrong Address": 2}, "The Lower Edge": {"Chalk Hare": 4, "Wrong Address": 4}}},
    INKWELL: {"open_zone": {"Bottled Ink": 5, "Pen-Chewer": 4}, "subzones": {}}}
_NODES = {"slots": 20, "active_percent": 0.45, "table": {"ore_iron": 4, "ore_silver": 1, "ore_tin": 2, "herb_wild_steelbloom": 3, "herb_kingsblood": 3, "herb_liferoot": 2, "wood_oakheart_stump": 2}}
NODES = {"undelivered": _NODES, "long_address": _NODES}
S, A, I, H, X, Y = "str_physical", "agi_physical", "int_caster", "spi_healer", "str_int_hybrid", "agi_int_hybrid"


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "Rex, Who's Had Nine Postmen": [("Postman's Trousers, Most of Them", "legs", "of the Monkey", _a("leather"), A), ("Rex's Good Collar", "neck", "of the Champion", None, S), ("Ninth Postman's Whistle", "off_hand", "of the Restorer", None, H), ("Gate That He Came Through", "off_hand", "of the Defender", _w("shield"), S)],
    "The Smudge": [("Hood With No Edges", "head", "of the Sorcerer", _a("cloth"), I), ("Thumb-Sized Buckler", "off_hand", "of the Defender", _w("shield"), S), ("Blurred Blade", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Ring You Can't Quite Make Out", "ring", "of the Owl", None, Y)],
    "First Edition": [("Dust Jacket", "back", "of the Invoker", _a("cloth"), I), ("Slipcase Girdle", "waist", "of the Prophet", _a("cloth"), H), ("Paperknife, Unused", "main_hand", "of the Owl", _w("dagger"), I), ("Author's Own Copy", "off_hand", "of the Restorer", _w("tome"), H)],
    "Aunt Lavinia, Who Only Writes for Money": [("Lavinia's Paste Diamonds", "neck", "of the Invoker", None, I), ("Cane That She Doesn't Need", "two_hand", "of the Physician", _w("staff"), H), ("Bed-Jacket of Slight Illness", "chest", "of the Prophet", _a("cloth"), H), ("Ring She Said Was Yours", "ring", "of the Champion", None, S)],
    "Something for You to Sign For": [("Porter's Lifting Belt", "waist", "of the Champion", _a("plate"), S), ("Crowbar for the Lid", "main_hand", "of the Champion", _w("mace_1h"), S), ("Bubble-Lined Mitts", "hands", "of the Defender", _a("plate"), S), ("Boots You Dropped It On", "feet", "of the Hunt", _a("mail"), A)],
    "The Franking Machine": [("Hand-Stamp of the Second Class", "two_hand", "of the Champion", _w("mace_2h"), S), ("Ink-Pad Pauldrons", "shoulder", "of the Eagle", _a("mail"), X), ("Clerk's Eyeshade", "head", "of the Monkey", _a("leather"), A), ("Franked Bracers", "wrist", "of the Defender", _a("plate"), S)],
    "A Strongly Worded Letter": [("Capital Letter", "two_hand", "of the Tiger", _w("sword_2h"), S), ("Robe of the Third Paragraph", "chest", "of the Sorcerer", _a("cloth"), I), ("Cuffs of the Undersigned", "wrist", "of the Invoker", _a("cloth"), I), ("Exclamation Mark", "ranged", "of the Hunt", _w("bow"), A)],
    "The Poison Pen": [("Unsigned Nib", "main_hand", "of the Monkey", _w("dagger"), A), ("Gloves for Writing It In", "hands", "of the Tiger", _a("leather"), A), ("Green Ink Wand", "ranged", "of the Sorcerer", _w("wand"), I), ("Lace Curtain Cloak", "back", "of the Prophet", _a("cloth"), H)],
    "The Postmaster General": [("Postmaster's Brass-Buttoned Coat", "chest", "of the Eagle", _a("plate"), X), ("Satchel Strap of the Long Round", "waist", "of the Hunt", _a("mail"), A), ("Staff for Difficult Gates", "two_hand", "of the Owl", _w("staff"), I), ("Trousers With a Crease In", "legs", "of the Restorer", _a("leather"), H)],
    "The Chain Letter": [("Seventh Link", "ring", "of the Defender", None, S), ("Gladys's Lucky Cudgel", "main_hand", "of the Physician", _w("mace_1h"), H), ("Greaves of Passing It On", "feet", "of the Champion", _a("plate"), S), ("Hauberk of Forwarded Messages", "chest", "of the Hunt", _a("mail"), A)],
    "The Last Drop": [("Stopper From the Inkwell", "off_hand", "of the Sorcerer", None, I), ("Blue-Black Slippers", "feet", "of the Prophet", _a("cloth"), H), ("Polearm With a Nib On", "two_hand", "of the Tiger", _w("polearm"), A), ("Ink-Dipped Shoulderpads", "shoulder", "of the Monkey", _a("leather"), A)],
}
LORE = {
    OFFICE: "Every letter that never arrived ended up in here, and they've all been sorted, by what they say. There's a hole for bills, and there's one for love. There's one for bad news, and he keeps that one very clean. Nothing's gone out for years.",
    INKWELL: "It's where the red pen gets its ink, and the black one. Somebody knocked it over a long time ago, and nobody ever liked to be the one to pick it up.",
    "Something for You to Sign For": "It's been brought to the door eleven hundred times, and there's never been anybody in. It isn't going back on the cart. It's going to land on somebody, and it'll be everybody who's standing there.",
    "The Franking Machine": "It stamps whatever's put in front of it. It used to be letters. If you're the one who's holding its attention, then keep your hands away from the middle.",
    "A Strongly Worded Letter": "It started out as four lines about a hedge. Then he had another think about it, and he had another drink, and he wrote it all again from the beginning, in capitals.",
    "The Poison Pen": "It never signs its name, and what it says about you is nearly true, and that's why it works. Somebody ought to go and wash it off whoever it's written to.",
    "The Postmaster General": "He's never late, he's never ill, and he's never been seen to eat. He's got a very good coat with nine brass buttons. If you got close enough to look down the collar, you'd wish that you hadn't.",
    "The Chain Letter": "Send it on to seven people, and you'll have good luck. It got as far as here, and there wasn't anybody left to send it to, so it's been getting longer.",
    "The Last Drop": "It's what's left in the bottom. It wants to write one word, and it's never got enough of itself to finish it.",
}
TOWN = dict(
    map=UN, inn="un_innkeeper", trainers={"un_reader": ["enchanting", "alchemy"], "un_love": ["herbalism"]},
    box=("mailbox_un_innkeeper", (108, 85), "assets/tiles/market/props/mailbox_orc.png", "This is Postmark's mailbox. It works, and nobody's more surprised about that than Postmark."),
    vendors={
        "un_innkeeper": ("Innkeeper Rosalind Tuck", "human", "female", 37, "down", 26, False, ["meal_river_fish", "drink_spring_flask", "spiced_wine", "mushroom_broth", "cook_flour", "cook_cheese", "cook_honey", "cook_water", "salt"],
                         "It's all posties in here, and there's not a one of them delivered anything since I bought the place. They get up at four, though. They stand in the yard with their bags on, and then they come in for breakfast. I can bind your hearth, if you'd like."),
        "un_shop": ("Stationer Udo Clasp", "gnome", "male", 23, "down", 26, False, ["healing_potion_greater", "mana_potion_greater", "clasped_traveling_bag", "buckled_saddlebag", "beast_lure", "parchment", "vial_empty"],
                    "I came to where the letters were, and I opened a paper shop. I thought that I was being clever. It's like selling sand on a beach."),
        "un_smith": ("Seal-Cutter Dagna Holt", "dwarf", "female", 12, "left", 27, True, ["whetstone", "flux_weak", "coal"],
                     "Aye, it's wax. The whole town's on it. In a hot summer we all go down about an inch, and the inn leans, and you want to keep hold of your soup."),
    },
    people={
        "un_mistress": ("Postmistress Winifred Haul", "human", "female", 54, "down", "Forty-one posties, and four hundred thousand letters, and a closed door. I've walked this round since I was twelve. I could do it in the dark, and I'd give anything to do it in the wet."),
        "un_chess": ("Grandmaster Ivor Lunt", "human", "male", 60, "right", "I've been playing the same game for nineteen years. We do it by post. He's a tauren, and he's very good, and he's got me in a dreadful muddle with his bishop, and it's his move."),
        "un_reader": ("Esme Tolley, Who Reads With Her Fingers", "human", "female", 39, "up", "Everybody presses, when they write. I can't see the ink, and I don't need to. I can tell you what it says, and I can tell you what he nearly said."),
        "un_waiting": ("Arthur Penhallow, on the Bench", "human", "male", 20, "up", "I'm only waiting for the post. It'll be a small one, I should think, and it'll be blue. She said that she'd write as soon as she'd made up her mind."),
        "un_gate_w": ("Toll-Keeper Jessamy Grubb", "human", "female", 32, "left", "It's a penny for a letter, and it's tuppence for a parcel, and people are free. I've got no idea why. Somebody must have thought that you don't weigh much."),
        "un_gate_e": ("Postie Nan Quickly", "human", "female", 20, "right", "I got as far as this. I had my bag on, and I'd done my boots up, and I got right up to the gate, and I heard him say 'No'. He was three miles away. He didn't even shout."),
        "un_flap": ("Gum-Tapper Rolf Stickle", "troll", "male", 20, "right", "Don't stop walking, mon, or you'll be here for good. You keep on lifting your feet and it lets you go. I sat down for my dinner in the spring, and I'm in different trousers now."),
        "un_printer": ("Solicitor Cornelius Vetch", "gnome", "male", 16, "right", "I'm reading it. All of it! Nobody ever has. There's eleven lines out here, and each one's as long as a street, and I'm on the third. It's absolutely thrilling. It's mostly about hats."),
        "un_returns": ("Returns Officer Hilda Crane", "human", "female", 29, "left", "It's 'not known at this address', or it's 'gone away', or it's 'house fell down'. That's what they put on them, and then they send them back to me. I'm the only one in the whole post office who's still getting any mail."),
        "un_runner": ("Runner Kit Swift", "human", "male", 59, "right", "I can do a mile in four minutes with a full bag. I've never had one. I've got the job, and I've got the hat, and I've been here two years, and I've never been given a letter."),
        "un_love": ("Valentine Moss, Who Writes Them", "human", "male", 51, "down", "I write them for people who can't. It's a silver for a sonnet, and it's four for an apology. It's all been piling up in there, you know. There must be a hundred people who think that nobody answered."),
        "un_oldman": ("An Old Man With No Hat", "human", "male", 32, "up", "I sent myself back. It seemed like the thing to do. I used to walk a round, a long time ago, and I wasn't any good at it. Would you like to sit down? I haven't got another chair, but you could have mine."),
    })

INN, SHOP, SMITH, WIN, IVOR, ESME, ARTHUR, JESS, NAN, ROLF, VETCH, MABEL, NED, HILDA, STOUT, KIT, MOSS, OLDMAN = (
    "un_innkeeper", "un_shop", "un_smith", "un_mistress", "un_chess", "un_reader", "un_waiting", "un_gate_w", "un_gate_e", "un_flap", "un_printer", "un_hand", "un_blotter", "un_returns", "un_doorman", "un_runner", "un_love", "un_oldman")
CLARA, ASHE, CHASKA, AGATHA, GIZZLE = "tm_tf_chapel_widow", "ucf_tf_poet", "fwp_tf_yurt_elder", "tm_tf_burnt_cottage", "rt_tf_house_mother"
ELSEWHERE = {"un_far_waiter": ("tarren_mill", (42, 30), ("Goodman Peter Aldous", "human", "male", 44, "down", "I come out at noon, for the post. There hasn't been any since the autumn before last, but it's a nice walk, and you never know. My son's in Kargath. He'd have written.")),
             "un_hand": ("long_address", (100, 108), ("Mabel Strang, Who Knows Handwriting", "human", "female", 15, "up", "This is a good, kind hand. You can see it in the loops. They were in a hurry, and they were a bit upset, and they'd got a nice pen. I've been up and down it all year, and I still can't make out the name.")),
             "un_blotter": ("long_address", (54, 128), ("Blotter Ned Soames", "forsaken", "male", 16, "left", "I soak it up, and I wring it out, and there's always more. I was a big fellow when I came here, and I was pink. Now look at me. I'm blue all the way through.")),
             "un_doorman": ("long_address", (182, 42), ("Commissionaire Albert Stout", "human", "male", 45, "right", "You can't go in, because he's reading. He started at the beginning, and he's got as far as last Wednesday, and he doesn't like to lose his place.")),}
HUB_GIVERS = {WIN, INN, SHOP, SMITH, IVOR, ESME, ARTHUR, KIT, MOSS, "hbe_mill_caravan_master", "hmf_tf_hall_scribe", CLARA, ASHE, CHASKA, AGATHA, GIZZLE}
FACTIONS = {}
DEFAULT_FACTION = "the_forsaken"
STARTER_DROPS = {"Wrong Address": [("unq_chain", "Letter That Says to Send It On", "It says that a man called Desmond threw this away, and his cow fell over. It's been copied out seven times in seven different hands.", 0.25)]}
STARTER_IDS = {"unq_chain": "un_break_the_chain"}
FETCH_DROPS = {
    "Loose Leaf": [("unq_blank", "Blank Sheet", "There's nothing on it. It's been waiting for somebody to think of something.")],
    "Sorting Clerk, Night Shift": [("unq_blue_letter", "Small Blue Envelope", "It's addressed to 'Arthur, on the Bench'. It's been opened, and it's been stuck back down again very carefully.")],
    "Stamp-Moth": [("unq_penny_red", "Penny Red, Unlicked", "It's got a very small king on it, and he looks surprised.")],
}
CALLED = {}


def ex(x, y, label, radius=5, zone=U):
    return _explore(x, y, label, zone=zone, radius=radius)


FIGHTS = {
    "un_always_a_dog": dict(zone=LAND, at=[176, 106], radius=5, level=26, waves=[["Postman's Dog", "Postman's Dog"], ["Postman's Dog", "Postman's Dog", "Postman's Dog"]], where="the crates in Return to Sender",
                            intro="Kit puts one foot over the line. There's a growl, and it comes from behind the crates, and then there's another one, and it comes from behind you.", between=["\"There's always one more,\" says Kit. \"It's in the training.\""],
                            won="The last one rolls over. Kit looks at it for a while, and then he bends down and scratches its stomach. \"Oh,\" he says. \"Is that all it was?\""),
    "un_final_reminder": dict(zone=LAND, at=[22, 88], radius=5, level=26, waves=[["Small-Print Imp", "Small-Print Imp"], ["Junk Mailer", "Small-Print Imp", "Junk Mailer"]], where="the west toll-gate",
                              intro="\"We've come about the toll,\" says a small red person with a very long piece of paper. \"It seems that you've been undercharging. Since the beginning.\"", between=["\"There's also the matter of interest,\" says somebody taller, and he puts his foot in the gate."],
                              won="The long piece of paper's still going, all by itself, off down the road. Jessamy treads on the end of it."),
    "un_he_is_reading": dict(zone=LONG, at=[190, 48], radius=5, level=27, waves=[["Junk Mailer", "Junk Mailer"], ["Junk Mailer", "Ink-Fishing Heron", "Junk Mailer"], ["Junk Mailer", "Junk Mailer", "Junk Mailer"]], where="the bottom of the Stamp",
                             intro="They come up the steps with their arms full. \"Is the householder in?\" says the one at the front, and he's already got a foot past you.", between=["\"Perhaps we could interest you in a carpet,\" says the next lot.", "\"This is a courtesy call,\" say the last three, and there's nothing courteous about it."],
                             won="There are leaflets all the way down the steps. Albert's still standing in front of the door, and nobody's ever helped him with it before."),
}
#: (label, answer). The ids an objective names are the right ones; the rest are there to be wrong
TOPICS = {
    "un_whose_hand": {
        "same_dog": ("\"It's somebody who doesn't like dogs. He's gone round the paw-print.\"", "He's a postman. They're all like that. It doesn't narrow it down much."),
        "angry": ("\"He's angry. He's crossed it out so hard that it's gone through.\"", "It's hard, yes. But feel the edges. There's no tear in it. An angry man tears the paper. This one's pressed down slowly, and he's gone over it, and over it. You do that when you want to be sure that nobody'll ever have to read what's under it."),
        "sad": ("\"He's only crossed out the bad news. He's left the rest of it alone.\"", "Say that again. Only the bad news? Pass me the others.\n\n'We had a lovely time', and that's clear. 'I'm afraid that your father', and it's gone. 'The baby's walking', that's clear. He isn't hiding them, is he? He thinks that he's looking after people."),
        "bored": ("\"He's bored. He's been at it for years.\"", "Bored people skip a line, now and then. He's never missed one. I've been through eighty of these with both hands."),
    },
    "un_the_true_line": {
        "moon": ("\"Your eyes are like the moon.\"", "I've used that one four hundred times. One of them had brown eyes. She wrote back to ask me which moon."),
        "die": ("\"I'd die without you.\"", "He wouldn't, though, would he? He's got a farm. He'd have a bad winter and then he'd marry the girl from the dairy."),
        "worthy": ("\"I'm not worthy to tie your shoe.\"", "She's a cobbler. She'd take it as a remark."),
        "biscuit": ("\"I've been leaving you the good biscuit.\"", "He said that? He said it by accident, while you were talking to him about something else? How long's he been doing it?\n\nThree years. Oh, my word. I'm going to put down my pen. I'm not going to touch it. I'll just copy it out, and I'll put it in the middle of the page with nothing else on."),
    },
    "un_whose_name": {
        "king": ("\"It's for a king. It's got a long tail on it.\"", "You'd put a capital on a king. Whoever this is, they've only got a little letter."),
        "nobody": ("\"It isn't for anybody. It's only a squiggle.\"", "It's not a squiggle! It goes along, and it stops, and it thinks, and it goes on. That's somebody trying to get it right."),
        "sender": ("\"It's for the person who wrote it.\"", "Then they'd not have needed to look the street up, and they did. You can see it, there's a gap."),
        "you": ("\"When you walk along it, the last line comes out by your own feet. It says, 'To whoever's got this far.'\"", "'To whoever's got this far.' It does. It says that! I've been trying to read it from the side, like a book, and you've got to walk it.\n\nThen it's for me. It's for you as well. We've been standing on our own letter for a year. How are we going to open it, do you think?"),
    },
}


def stand(fight_id, label):
    return {"type": "fight", "target": fight_id, "count": 1, "label": label}


def ask(*topics):
    return {"type": "dialogue", "topics": list(topics)}


def steps(rows, label, zone=U, wrong=None, r=3):
    return {"type": "steps", "zone": zone, "label": label, "spots": [dict(x=x, y=y, text=t, r=r) for x, y, t in rows], **({"wrong": wrong} if wrong else {})}


QUESTS = [
    # ================================================================ the ways in
    Q("un_lost_cart", "Lost in the Post", "hbe_mill_caravan_master", "Carter's", 24, 26,
      "I had a cart, and it had the post on it. I'd stopped by the big field east of the Mill, and I got down to see to the wheel, and there was a gust of wind, and I looked up and there wasn't a letter left in it. They'd all gone the same way, in a line, like geese. I followed them, and there's a toll-gate standing there in the hill that I'd swear wasn't there on Tuesday. I'm not going through it. "
      "I've got the way-bill here, with what I was carrying. Somebody on the other side'll want to sign for it.",
      [deliver("unq_waybill", "Take the way-bill through the toll-gate in Eastern Hillsbrad, to Postmistress Winifred Haul in Postmark")],
      "If there's one in there from my brother, I don't want it. He'll only be asking for the cart back.",
      "Two hundred and six letters, and a cheese. Yes, they came in on Tuesday, they're in the drift behind the inn. It's all right, pet, it isn't your carter's fault. This is where they go.\n\nI'm Winifred, and I run the post round here. I'd shake your hand, but it's been so long since I had a new face that I might not let go of it.",
      U, turn_in_npc_id=WIN, nxt="un_out_of_my_hat", grant_items=carry("unq_waybill", "Caravan Master's Way-Bill", "It says two hundred and six letters and one cheese.")),
    Q("un_no_reply", "No Reply", "hmf_tf_hall_scribe", "Scribe's", 24, 27,
      "I write the Overlord's letters. I've written to Kargath, and I've written to the Undercity, and I've written to his sister. It's been more than a year, and there hasn't been a single reply. He thinks that they're ignoring him. He's started to sulk, and it's a frightening thing to be in a room with. A scout says that there's a gate in the hills on the west side of Arathi, and that the wind blows in there and it doesn't come out. "
      "Take this and find out who's in charge.",
      [deliver("unq_complaint", "Take Grisha's complaint through the toll-gate in the west of Arathi, to Postmistress Winifred Haul in Postmark")],
      "It goes on a bit, and I'd skip to the last one if I were you.",
      "'The Overlord would like it known that he isn't upset.' Oh, bless him.\n\nThey're all here. I can tell you which drift. And his sister did write back, and hers are here too, and I can't send them on. I'm not allowed. I'm the postmistress, and I'm not allowed to post a letter.",
      U, turn_in_npc_id=WIN, grant_items=carry("unq_complaint", "Complaint, in Six Pages", "The ink's gone through the paper on page four.")),
    # ================================================================ nothing goes out
    Q("un_out_of_my_hat", "Out of My Hat", WIN, "Postie's", 24, 26,
      "Nothing goes out. That's the rule, and it's the Postmaster General who made it, and he's up in the Dead Letter Office with the door shut. They come in, and he reads them, and he keeps them. It's been years. I used to argue, and then I used to cry, and then I got clever. I walked past the drift last night, and I bent down to do my boot up, and I've got a letter in my hat. "
      "It's for Clara Finch, at the chapel in Tarren Mill. It's from her husband. I know what they call her now, pet. That's why I took that one.",
      [deliver("unq_gate_letter", "Take the letter out of Winifred's hat to Widow Clara Finch, at Tarren Mill")],
      "You just put it in her hand and stand there. You'll know when to go. That's the whole job, that is.",
      "That's his writing. He's been dead for six years. Where did you get this?\n\n'Dear Clara, I've fixed the gate, so you needn't lift it any more. I'll be home Friday. Keep me a potato.' That's all of it. He wasn't one for letters.\n\nI've been lifting that gate for six years. I never thought to try it. Would you wait here a minute? I only want to go and see if it swings.",
      "tarren_mill", turn_in_npc_id=CLARA, nxt="un_whose_hand", grant_items=carry("unq_gate_letter", "Letter From Behind a Hatband", "It's a bit curved. It's addressed to 'Clara, by the chapel'.")),
    Q("un_whose_hand", "Whose Hand", CLARA, "Finch-Gate", 25, 27,
      "It does swing. You can do it with one finger. I sat on the step and I swung it for about an hour. Now I'd like you to look at something. There's a bit at the bottom here that's been crossed out, and it isn't Tom who did it, it's a different ink. Why would anybody do that? There's a lady in Postmark, you said, who reads with her fingers. Will you take it back to her, and ask her what sort of person crosses out a line in somebody else's letter? "
      "You can have a good look at it yourself, on the way.",
      [deliver("unq_crossed_line", "Take Clara's letter back to Esme Tolley, in Postmark"), ask("sad")],
      "I'd like to have it back after, if it's no trouble. I've got a place for it.",
      "I can feel what's under it, you know. He pressed hard, but Tom pressed first. It says, 'My chest's bad again, but don't you fret.'\n\nThat's the line that he took out. So there's a man up there with a red pen who's reading every letter in the world, and he's taking out the bits that hurt. I don't think that he's wicked. I think that something happened to him.",
      U, turn_in_npc_id=ESME, nxt="un_red_ink", grant_items=carry("unq_crossed_line", "Tom Finch's Letter", "There's one line crossed out at the bottom, in red. The rest of it's about a gate.")),
    Q("un_red_ink", "The Red and the Black", ESME, "Fingertip", 25, 27,
      "If he's got no ink, then he can't cross anything out. It all comes up from the same place, the red and the black. It's in the corner where the big blot is. Ned Soames is supposed to be mopping it up, poor man, and he's losing. He says that there's something at the bottom of the Inkwell that writes. It writes the same word, over and over again, and it can't ever get to the end of it. Go down there and find The Last Drop, and let it rest. "
      "If you can see what the word is, then I'd dearly like to know.",
      [boss("The Last Drop", I_)],
      "Don't wear anything white. I'm told that it matters.",
      "Was it all up the walls? What did it say?\n\nIt only says 'sor'? It says 'sor' all the way round, a thousand times?\n\nIt's 'sorry', isn't it? He's been trying to write to somebody. He's had all the ink in the world, and he's never been able to finish the word.",
      U, nxt="un_he_is_reading"),
    Q("un_he_is_reading", "He's Reading", WIN, "Doorstep", 26, 28,
      "Then we'd better go and talk to him. You'll not get in, mind you. There's a commissionaire on the door, Albert Stout, and he's never let anybody past. He's not nasty about it. He's just the size of the door. You might find that he's glad of some help, though. It's the Junk Mailers. They want to put leaflets in with everything, and they come up those steps every single day, and there's only the one of him. "
      "Nobody's ever stood next to him. You could try that.",
      [stand("un_he_is_reading", "Stand with Albert at the bottom of the Stamp, and keep the Junk Mailers off the steps")],
      "Ask him how his feet are, because I don't think that anybody has.",
      "Thank you. I've not had a sit-down since the doors were shut.\n\nI'll tell you something. I bring him his tea. I put it on the desk at four, and I take it away at five, and it's always full. I've done it for years. I've never seen his face. I've only ever seen the hat, and the coat, and the page going over. You'd better go in, I think. I should have gone in myself.",
      U, turn_in_npc_id=STOUT, nxt="un_nobody_in_the_collar"),
    Q("un_nobody_in_the_collar", "Nobody in the Collar", STOUT, "Commissionaire's", 27, 29,
      "It's a big place, and it's all pigeonholes. There's a letter that's got loose in the Complaints, and it's as tall as a house and it shouts. You'll want to deal with A Strongly Worded Letter first, or you won't be able to hear yourself. Then you go right up to the top, to the desk with the seal on the floor. That's where The Postmaster General sits. Take some friends. Take off his hat, if you can. "
      "I've a horrible feeling about it, and I'd like to be wrong.",
      [boss("A Strongly Worded Letter", O_), boss("The Postmaster General", O_)],
      "I'll be here. I'm always here, I'm very good at it.",
      "There was nobody in it? It was only the coat?\n\nSo he's been gone all of this time. He got up and he walked out, and he left his uniform on the chair, and it went on working. Well, he'd done forty years in it, so it knew what to do.\n\nBut then where is he? He'll have gone past me. He'd have been just some old man with no hat on, and I'd have held the door for him.",
      U, elite=True, nxt="un_an_old_man"),
    Q("un_an_old_man", "An Old Man", STOUT, "Doorman's", 27, 29,
      "I did hold it for him! It was raining, and I said, 'Mind how you go, sir.' He went off east. That's where they put the things that got sent back. I found this on the desk, just now, when I went in for the cup. It's got his name on. It's in the hole marked 'Yours', and it's the only one in the whole building that hasn't been opened. He's read everybody's post but his own. "
      "Would you take it to him? I don't think that I could look at him.",
      [deliver("unq_his_letter", "Take the unopened letter to the old man with no hat, in Return to Sender")],
      "Tell him that his tea's always been on time.",
      "I know who that's from. I've known for a long time that it was there. I didn't like to open it, in case it was what I deserved.\n\nThere was a black-edged letter, and I took it to a woman on her own. Her son was dead. I sat with her all night, because you can't just leave a person. And in the morning I looked at the envelope, and it was the wrong house. It was the next street. I'd done that to her, for nothing. You read it. I've got the wrong glasses.",
      U, turn_in_npc_id=OLDMAN, nxt="un_the_wrong_house", grant_items=carry("unq_his_letter", "The One He Didn't Open", "It's addressed to 'The Postman Who Sat With Me'. It's got a potato-print of a chicken on the back.")),
    Q("un_the_wrong_house", "The Wrong House", OLDMAN, "Night-Sitter's", 27, 29,
      "'Dear Postman, my lad came home in the spring. He'd only broken his leg. I wanted you to know, because I think that you'll have worried. You held my hand all night, and you told me about your mother, and you didn't once look at the clock. I've had a good many people come to that door since, and I don't remember any of them. Yours sincerely, Agatha.'\n\nShe thanked me? I shut the whole post office. I shut it for the whole world, so that nobody would ever have to go through that again, and she'd written to say thank you. "
      "She's at Tarren Mill, or she was. Would you tell her that it came? It's only twenty years late.",
      [deliver("unq_postmans_cap", "Take the old postman's cap badge to Old Agatha, at Tarren Mill")],
      "I'd go, but I don't know what I'd do with my hands.",
      "The one with the cold hands? Is he still going?\n\nI've told my boy about that night more times than he'd like. He's forty now. I always say, 'That was the night that you were dead, and it was the best company I ever had.'\n\nYou tell him that I still make the same bad tea. You tell him that he knows where the house is. And you can tell him that this time he's got the right one.",
      "tarren_mill", turn_in_npc_id=AGATHA, grant_items=carry("unq_postmans_cap", "Cap Badge, Worn Smooth", "It's a little brass horn. It's warm, because he'd been holding on to it.")),
    Q("un_send_them", "Send Them On", OLDMAN, "Black-Edged", 27, 29,
      "There's a hole up there for bad news. I kept it very clean. There's nine hundred and twelve of them, and every one's got a black edge, and I've thought about what to do. I kept them back to be kind. But she'd have sooner known, wouldn't she? They all would. There's somebody laying a place at the table every night, and it's because of me. If you think that they should go, then take them to young Kit. He's a quick lad, "
      "but tell him to take his time at the door.",
      [deliver("unq_black_edged_send", "Take the black-edged letters to Runner Kit Swift, in Postmark, and tell him how it's done")],
      "He's not to just push them under. You've got to tell him that.",
      "All of these? These are my first ones, and they're these?\n\nNo, I'll do it. You knock, and you take your hat off, and you put it in their hand. And you don't look at the clock. I'll be a while, then. I always thought that the job was about being fast.",
      U, turn_in_npc_id=KIT, requires_quests=["un_the_wrong_house"], excludes_quests=["un_read_them_out"], grant_items=carry("unq_black_edged_send", "Nine Hundred and Twelve Letters", "They're tied up with string, in tens. He's put a clean cloth round them.")),
    Q("un_read_them_out", "Read Them Out", OLDMAN, "Last-Collection", 27, 29,
      "Or there's another way to look at it. Some of these are eighty years old. There's no door left to knock on. There's nobody laying a place for them, because the person who'd have laid it's gone as well. It'd only be a boy standing in a field with a letter in his hand. But I don't like to think of them never being said. Miss Tolley can read what's in them without breaking the seal. "
      "If you think it's right, then take them to her, and ask her to read them out loud, so that somebody's heard.",
      [deliver("unq_black_edged_read", "Take the black-edged letters to Esme Tolley, in Postmark, and ask her to read them out")],
      "I'd like to be there. I'd like to stand at the back, if nobody minds.",
      "Nine hundred and twelve. We'll do ten a night, then, after supper. Rosalind can put the lamps down.\n\n'Dear Mrs Aldiss.' Do you feel that? He's stopped there. He's stopped for a long time, and the pen's made a dot. That's a kind man, not knowing how to start. Tell the old gentleman that there's a chair for him, and it's not at the back.",
      U, turn_in_npc_id=ESME, requires_quests=["un_the_wrong_house"], excludes_quests=["un_send_them"], grant_items=carry("unq_black_edged_read", "Nine Hundred and Twelve Old Letters", "They're tied up with string, in tens. You find that you're carrying them in both arms.")),
    # ================================================================ letters that got out
    Q("un_dear_mr_ashe", "Dear Mr Ashe", KIT, "First-Round", 25, 27,
      "You took one out! Winnie told me. You took it all the way to somebody and you put it in their hand! What was it like? No, don't tell me. I've got one as well. I found it stuck to the bottom of my boot, so I never really took it, did I? It's for a Mr Nathaniel Ashe, in the Undercity. It's got a printer's name on the back. I'd go, only I'm not allowed past the gate, and I think that if I went I wouldn't stop. "
      "Will you do it, and then tell me what his face does?",
      [deliver("unq_publishers_letter", "Take the letter off Kit's boot to Nathaniel Ashe, in the Undercity")],
      "It's got a footprint on it. Tell him I'm ever so sorry.",
      "'Dear Mr Ashe, we've read your poems, and we'd be delighted to publish them. We only ask that you'd consider a happier ending.' It's from forty years ago.\n\nI thought that they'd hated it. I gave it up, you know. I went into the grain business, and I caught my death there. They'd be delighted!\n\nA happier ending. Well, I'm dead now, I've got a good deal more to say on the subject. Have you got a pen?",
      "undercity", turn_in_npc_id=ASHE, grant_items=carry("unq_publishers_letter", "Letter Off the Bottom of a Boot", "The name's still just about readable, under the heel.")),
    Q("un_knight_to_kings_four", "It's His Move", IVOR, "Correspondent's", 25, 27,
      "I sent my move off two years ago, and I haven't heard. I thought at first that he was thinking. Then I thought that he might be dead, and I was very cut up about it, and then I looked in the drift behind the inn, and there it was, with my own stamp on it. It hadn't gone anywhere! He's been sitting there all of this time and he thinks that I'm the one who's gone. He's called Chaska, and he lives up on the Freewind Post, in the Needles. "
      "Take it to him, please. It's a rather nasty move, and I'd like him to have it.",
      [deliver("unq_chess_move", "Take Ivor's move to Old Chaska, on Freewind Post in the Thousand Needles")],
      "Don't let him tell you that he saw it coming.",
      "It's been two years! I put the board away. I put a cloth over it, and I used to go and look under the cloth.\n\n'Knight takes bishop.' Oh, you horrible little man! That's very good. I didn't see that at all. Don't you tell him I said so.",
      "freewind_post", turn_in_npc_id=CHASKA, nxt="un_he_saw_it_coming", grant_items=carry("unq_chess_move", "One Move, by Post", "It says, 'N x B. Your move, you old goat.' It's signed with a little drawing of a crown.")),
    Q("un_he_saw_it_coming", "He Saw It Coming", CHASKA, "Needle-Top", 25, 28,
      "Now he'll be sitting there rubbing his hands. I know him. I've never met him, I've no idea what he looks like, but I know when he's rubbing his hands. I was nineteen years learning how he thinks. My wife used to say that there were three of us in the tent. Give him this. And tell him that I saw it coming, and that I've been waiting for him to do it since the spring before last. "
      "It isn't true, but you've got to keep a grandmaster down or he gets above himself.",
      [deliver("unq_chess_reply", "Take Chaska's answer back to Ivor Lunt, in Postmark")],
      "Watch his ears. I'll bet you that they go red.",
      "He says that he saw it coming? He never did!\n\n'Queen to the back row, and that's check. Are you eating properly?' Oh, that's, no, hold on. Oh, the devil! Where did she come from?\n\nIt's good, isn't it? It's awfully good. I'm going to have to think about this until at least Easter. I'm so pleased, I could cry.",
      U, turn_in_npc_id=IVOR, grant_items=carry("unq_chess_reply", "Another Move, by Post", "It's on hide, and it smells of woodsmoke. The writing's very big.")),
    Q("un_its_ticking", "Not Known at This Address", HILDA, "Return-Desk", 26, 28,
      "I do like a puzzle. This one's been out and back fourteen times. It's got 'gone away' on it, and 'try the docks', and 'she's moved in with her sister', and I've finally got her! It's for a Granny Gizzle, in Ratchet. It's a parcel, it's about so big, and I should probably tell you that it's ticking. It's always ticked. I've got quite used to it. It does it a bit louder when it's near the stove. "
      "Would you run it over there? I'd do it soon.",
      [deliver("unq_ticking_parcel", "Take the ticking parcel to Granny Gizzle, in Ratchet, and don't shake it")],
      "Keep it upright. I don't know if that helps, but it can't hurt.",
      "Is that my clock? That's my wedding clock! I sent off for that before I'd even picked a husband!\n\nDid you think that it was a bomb? Honey, if it was a bomb I'd have paid extra, and it'd have got here.\n\nListen to that. It's kept perfect time. It's kept perfect time for sixty years in a box. That's more than I can say for him.",
      "ratchet", turn_in_npc_id=GIZZLE, grant_items=carry("unq_ticking_parcel", "Parcel, Ticking", "It's covered in labels. The top one says, 'THIS IS THE LAST TIME I'M BRINGING THIS'.")),
    # ================================================================ Postmark
    Q("un_nothing_today", "Nothing Today", ARTHUR, "Bench-Warmer's", 26, 28,
      "I asked her on a Sunday, and she said that she'd have to think, and that she'd write, and that's fair. You wouldn't want somebody who didn't think. That was thirty-one years ago. I come out here in the morning, and Winnie shakes her head at me, and I say, 'Tomorrow, then.' I expect that it's a 'no'. I'd only like to have it. It'd be small, and it'd be blue, she only ever had the one sort of paper. "
      "If it came in, then a Sorting Clerk'll have filed it, up in that office. Would you see if one of them's got it?",
      [fetch("unq_blue_letter", 1)],
      "You needn't rush. I've got nowhere to be.",
      "It's that blue. I'd know it anywhere.\n\nNo, I'm all right. Give me a moment. I'm going to open it properly, along the top.\n\n'Dear Arthur, yes, you silly man. I didn't have to think at all. I only wanted to write it down, so that you'd have it to keep.'\n\nWinnie, Winnie, what time does the coach go?",
      O_),
    Q("un_blank_pages", "Selling Sand", SHOP, "Stationer's", 24, 26,
      "What's the one thing that you can't get, in a place that's four feet deep in paper? A clean sheet. They've all got something on them already! People come in here and they want to write back, and I've got to sell them the other side of somebody's shopping list. But there are some out there that never got written on. Somebody sat down with the best of intentions, and nothing came, and it blew away. You'll find that it's the Loose Leaves that have got them. "
      "Four would keep me going until the summer.",
      [fetch("unq_blank", 4)],
      "They're very flighty. It's all that empty space.",
      "Have a feel of that. That's good paper, that is. That was going to be a poem, or it was going to be a will.\n\nI'll put them in the window with a sign, 'Nothing On It Yet'. I think that'll sell. I might keep one back for me. I've got a mother.",
      U),
    Q("un_penny_reds", "Penny Reds", SMITH, "Seal-Cutter's", 24, 26,
      "If that door ever opens, there's four hundred thousand letters to go out, and d'you know what every one of them'll need? It'll need a stamp. I've cut the seals, and I've cleaned the press, and I've got nobody's face to put on them. We used to use a wee king. I don't know which king, and I don't suppose he did. The moths have had them all. They lick the backs off. If you could find me three Penny Reds that a Stamp-Moth hasn't got round to, I could make a new plate from them.",
      [fetch("unq_penny_red", 3)],
      "Don't lick them yourself. I don't care how thirsty you are.",
      "There's the wee man. He's a bit chewed, but you can see that he meant well.\n\nI'm going to change him, though. It's my press. I'll do Winnie, in her hat. She's never been on anything, and she's walked further than any king that I ever heard of.",
      U),
    Q("un_always_a_dog", "There's Always a Dog", KIT, "Dog-Walker's", 25, 27,
      "I've read all of the training. You check your bag, and you check your boots, and you shut the gate after you. And then there's a page that's only got a picture of a dog on it, and no words. I asked the others, and they just rolled up their trousers and showed me. I'm frightened of dogs. I've never told anybody that. You can't be a postman who's frightened of dogs! There's a pack of them in Return to Sender, by the crates. "
      "Come over there with me, and stand next to me while I do it, and don't tell Winnie.",
      [stand("un_always_a_dog", "Go with Kit to the crates in Return to Sender, and meet the dogs")],
      "If I say 'nice boy', then I'm lying.",
      "I did it. I'm still shaking, look! But I've got both legs, and I've got my trousers.\n\nThe little one followed me home. He's under the table. I think that I might've got a dog.",
      U),
    Q("un_break_the_chain", "Break the Chain", "item:unq_chain", "Seventh-Copy", 25, 28,
      "It says that you've got to copy this out seven times, and send it to seven friends, and you'll have good luck by Thursday. If you break the chain, then there's a list of what'll happen to you. There's a man on it called Desmond, and there's something about a cow. Innkeeper Rosalind Tuck's seen every kind of letter that there is. She'd know what to do with it.",
      [deliver("unq_chain", "Show the letter to Innkeeper Rosalind Tuck, in Postmark")],
      "You've had an itch on your nose ever since you picked it up.",
      "Oh, one of those. Give it here.\n\nThere we are, that's lit the stove. Now you've got no friends who've been made to worry about a cow. That's what I call good luck. There's a bigger one up in the office, they say, that nobody ever broke. It got so long that it started to walk about.",
      U, turn_in_npc_id=INN),
    Q("un_the_true_line", "The True Line", MOSS, "Ghost-Writer's", 25, 27,
      "I've got a farmer. He's a big shy man, and he's in love with the cobbler, and he's paid me for a letter. I've written it nine times, and it's beautiful! There isn't a woman alive who'd believe a word of it. The trouble is that I've put in all of my own best lines, and none of them are his. I sat him down and I had him talk, and I've written out everything he said, and I think that there's one true thing in it somewhere. "
      "Read them for me. I can't tell any more. I've been doing this for too long.",
      [ask("biscuit")],
      "I'm fond of the one about the moon, I'll warn you now.",
      "It's one line, and it's about a biscuit. I'm going to give him his money back.\n\nDo you know, I've written four thousand love letters, and I've never sent one? I always thought that I'd do it when I'd got it right. There's a girl who does the lamps. I don't know the first thing about her. I know that she hums.",
      U),
    # ================================================================ out on the paper
    Q("un_clause_nine", "The Small Print", VETCH, "Solicitor's", 25, 27,
      "I'm on the third line, and I've found it. It's a loophole! 'No letter shall be sent out from this place, save as provided in Clause Nine.' So where's Clause Nine? I'm not a young man, and it'll take me until Friday to walk there. You'll have to go. You want the third line down, to start off with, and see that it says what I say it does. It'll send you on to the seventh. Then it's the last but one, and that's only a little one. "
      "You mustn't skip ahead, or it's not binding.",
      [steps([(56, 66, "'No letter shall be sent out from this place, save as provided in Clause Nine. For Clause Nine, see line seven.'"), (62, 86, "'Clause Nine: see line twelve. The reader is thanked for his patience. There is a hat.'"),
              (32, 111, "It's very small, and you have to get down on your knees. 'Clause Nine: a letter may be sent out by anybody who's prepared to carry it.'")],
             "Read the third line of the Small Print at its east end, then the seventh, and then the last line but one", wrong="'The reader is reminded to begin at the beginning,' says the line under your feet. You'd better go back to the third.")],
      "Take a sandwich. I didn't, and I regret it.",
      "'By anybody who's prepared to carry it.' So that's the whole of the law on it?\n\nThen it's never been forbidden at all! It's only that nobody had read that far down. I'm going to go and tell Winifred, and I'm going to enjoy it more than anything I've done since I qualified.",
      U),
    Q("un_whose_name", "Who's It To?", MABEL, "Graphologist's", 25, 27,
      "It's the loveliest hand that I ever saw. It's three lines of address, and it's forty feet high, and I can't read a word of it. I can tell you that they're left-handed. I can tell you that they'd been crying, but not for long. I can't tell you who it's to! I've looked at it from the bank, and I've looked at it from a ladder. You've got younger eyes than I have. "
      "Get right up close to it. Have a walk along the last line, from the one end to the other, and see if it says anything to you.",
      [ex(68, 121, "Stand at the west end of the last line of the Address", 4, L_), ex(158, 121, "Walk along it, to the east end", 4, L_), ask("you")],
      "Mind the full stops. They're deeper than they look.",
      "You do know what this means, don't you? It means that they knew that somebody'd come. They didn't know who, and they wrote to us anyway.\n\nI shan't open it. I've thought about it. I'm going to leave it on the mantelpiece, so to speak, and look forward to it.",
      L_),
    Q("un_unstuck", "Unstuck", ROLF, "Gum-Tapper's", 24, 26,
      "The gum be good money. You scrape it off, you boil it up, and it'll hold a boat together. But it's all full of things, mon. Everything that come over that flap and stopped to think about it. There's a trunk stuck out there that's been singing, and I want to know who's in it. You can't just pull. You got to do it in the right order, because it's all one big string. You go to the wagon first, up in the corner, and cut that. Then it's the crates. Then it's the trunk, over on the far side.",
      [steps([(64, 33, "You cut the gum off the wagon's wheel. It goes 'twang', a long way off to the east."), (90, 38, "That's loosened the crates. Something in the gum lets go, and it runs off down the string like a mouse."), (134, 38, "The trunk comes free, and the lid falls open. There's a very small music box in it, and it's halfway through a song, and it stops because it's embarrassed.")],
             "Cut the gum on the Flap, starting with the wagon in the west, then the crates in the middle, then the trunk in the east", wrong="It all goes tight again. You're going to have to start from the wagon.")],
      "Keep walking the whole time. I'm serious about that.",
      "A music box? That's all it was? I been talking to that trunk since the winter. I told it things!\n\nWell, it's a good listener. I'll put it on the shelf. You got something on your boot, there. No, the other one. No, don't stop!",
      U),
    Q("un_final_reminder", "Final Reminder", JESS, "Toll-Keeper's", 25, 27,
      "I've had a letter. I never get a letter, so I was thrilled, and I opened it, and it says that I've been charging the wrong toll since the beginning of the world and they're coming to collect. It's got a lot of red on it. I asked the solicitor, and he said, 'Don't sign anything,' and then he ran off to look at a hedge. They're coming today. I've got eleven pence and a broom. "
      "Will you stand here with me? You needn't say anything. You've got the sort of face that looks like it's read the terms.",
      [stand("un_final_reminder", "Wait at the west toll-gate with Jessamy until they come to collect")],
      "If they offer you a pen, don't take it.",
      "They've gone, and they've left their paperwork! I'm going to keep that. It's lovely and thick, it'll do for the draught.\n\nD'you know, I've stood at this gate for nine years, and I've never said 'no' to anybody? I might do it again. It's a marvellous feeling.",
      U),
    Q("un_blue_all_through", "Blue All the Way Through", NED, "Blotter's", 25, 27,
      "I'd like to know how far it's got. You can't see it from in here. I mop, and I look up, and I'm in the middle of it again. Would you have a walk round the edge for me, and tell me if I'm winning? There's a chair on the north side where I used to have my dinner, and that was dry, in the spring. And there's a big old heap of bones over on the east side, by the bank, and that was dry too. "
      "I left my sandwiches there.",
      [ex(46, 129, "See if Ned's chair's still dry, on the north side of the Blot", 4, L_), ex(60, 150, "See if the bones are still dry, on the east side of the Blot", 4, L_)],
      "If you go blue, it's only the first week that it stings.",
      "They're both dry? The chair as well?\n\nThen I'm winning! It isn't by much. But it's not got any bigger, and I'm the only one who's here, so that must've been me.\n\nI'm going to go and sit on that chair. I'm going to have a dry sit-down, and I'm going to look at it.",
      L_),
    Q("un_the_franking_machine", "Ker-Chunk", WIN, "Overtime", 26, 28,
      "You can hear it from here, on a still night. It goes 'ker-chunk'. There's a machine in there that used to stamp the date on, and nobody ever turned it off. There aren't any letters going through it. So I lie there, and I think, well, then what's it stamping? One of my lads went up to have a look. He came back, and he's got 'SECOND CLASS' right across his forehead, and it won't come off. "
      "While you're up there, would you stop The Franking Machine? I've got forty-one posties who'd like a night's sleep.",
      [boss("The Franking Machine", O_)],
      "Go at it from the side. It can only do what's flat.",
      "Has it really stopped? I keep on waiting for the next one.\n\nWe'll do it by hand, when it opens, and I'd sooner. You get to look at each of them, that way. You see where it's going, and you think, 'Oh, that's a long way. Somebody'll be pleased.'",
      O_),
    Q("un_the_poison_pen", "Unsigned", MOSS, "Clean-Hands", 26, 28,
      "I'm not the only one round here who writes other people's letters. There's something in that office that got into the Love, of all places. It goes along the rows and it adds a bit to the bottom. 'You should ask him where he was on Thursday.' It never signs its name. There's a couple in Southshore who haven't spoken for nine years, and it was all over a 'P.S.' that neither of them wrote. "
      "I take that personally! Find The Poison Pen, and break its nib.",
      [boss("The Poison Pen", O_)],
      "Don't read what it says about you. It's very good at it.",
      "You read it, didn't you? I can see that you did, and so does everybody.\n\nWhatever it was, it's only nearly true, and that's a different thing. I'm going to go through that whole pigeonhole and cut the bottoms off. Then I'll write to Southshore, and I'll sign it.",
      O_),
]
def also(qid, objs, words):
    """The other half of a quest that somebody's already written: something to kill or pick on the way."""
    q = next(q for q in QUESTS if q["quest_id"] == qid)
    q["description"] += " " + words
    q["objectives"] = q["objectives"] + objs


# ================================================================ half of the quests are kill or gather, and half of them aren't (Kyle, 24 Dec 2026)
also("un_whose_name", [kill("Something He Crossed Out", 4, zone=L_)], "You'll have to get past Something He Crossed Out, I'm afraid. There's always a few of them sitting on the line, and they'll tell you that there's nothing to see.")
also("un_blue_all_through", [kill("Runny Blot", 5, zone=L_)], "And if a Runny Blot comes at you, then hit it. That's what I'd do, if I'd still got the arms for it.")
also("un_clause_nine", [kill("Small-Print Imp", 5, zone=U)], "There'll be a Small-Print Imp on every comma. They'll try to get you to agree to something. Don't agree to it, and be as rude as you like.")
also("un_unstuck", [kill("Gum-Stuck Spider", 5, zone=U)], "And bash a few of them Gum-Stuck Spiders for me while you're at it. They stick to the string, and they come along with it, and then they're in the house.")
also("un_the_franking_machine", [kill("Second-Class Porter", 5, zone=O_)], "And there's the porters, who keep on feeding it. A Second-Class Porter'll pick up anything that's standing still and put it on the belt, so see to some of those on the way in.")
also("un_the_poison_pen", [kill("Paper Cut", 5, zone=O_)], "You'll know when you're close, because there'll be a Paper Cut round every corner. They're what's left over when somebody's been hurt in writing. I'd be glad if there were fewer of them.")
also("un_red_ink", [kill("Bottled Ink", 5, zone=I_)], "There's Bottled Ink all the way down, and it'll come up off the floor at you, so you'd better mop up some of that too.")
QUESTS += [
    Q("un_damaged_in_transit", "Damaged in Transit", HILDA, "Parcel-Handler's", 26, 28,
      "I've got a form for that. If it's come back with a corner off, then it's a yellow one, and if it's come back wet then it's a green. I haven't got a form for when it's come back with teeth. Somebody sent them out, years ago, with holes in the lid, and nobody was in, and nobody was in again. You can see how it'd turn you. They're all over my yard now, and they've eaten the yellow forms. "
      "I'm putting it down as 'returned to sender'. Would you see to every Parcel That Bites that you can get a boot to?",
      [kill("Parcel That Bites", 6, zone=U)],
      "The ones marked 'this way up' go for your knees.",
      "You've opened six, then. I'll need you to sign here, and here, and that one's for the teeth.\n\nThere was a label on the inside of one of the lids. It said, 'His name's Buttons, he likes ham.' I've put it up on the wall. I do wish that somebody had been in.",
      U),
    Q("un_walk_to_the_gate", "As Far as the Gate", NAN, "Long-Walk", 24, 27,
      "It isn't only him saying 'no', if I'm honest. I could get past that. It's that I got to the gate, and I turned round to see if anybody was watching, and there were eight dogs sat in the road behind me, all in a row. They weren't doing anything! They were just seeing me off. I've not been able to turn my back on that road since. If somebody could clear it, only the once, then I think I'd go. "
      "I think I'd go and I wouldn't stop until I got to somebody's door. They're every Postman's Dog there ever was, and they've been waiting for us to come out.",
      [kill("Postman's Dog", 8, zone=U)],
      "Whatever you do, don't run. They've got a whole theory about people who run.",
      "The road's empty. I can see right the way back to the village.\n\nI've got my boots on, and I've got one letter. It's for a Mr Hobb, and he's got a blue door. I'm going to count to three. No, I'm not, I'm just going to go.",
      U),
    Q("un_a_better_gate", "A Better Gate", JESS, "Gate-Wright's", 24, 26,
      "This gate's a stick. It's a stick with stripes on, and it goes up and down, and there's nothing on either side of it, so if you didn't want to pay you could walk round. I've seen people think of it. I've seen them look, and then I've had to look at my shoes. I'd like a real one, with a proper hinge, that goes 'clang'. Dagna says that she'll make it for me if I find the iron. "
      "There's Iron Ore in the banks, where the folds are. Would you get me an armful? I'll let you do the first clang.",
      [gather("ore_iron", 5)],
      "Not the brown sort. That's gravy, there was an accident with a hamper.",
      "Now that's what I call iron! Feel the weight of it. That's a gate, that is, it only doesn't know it yet.\n\nI'm going to charge exactly the same. It's still a penny. I only want them to feel that they've been somewhere.",
      U),
    Q("un_the_back_of_a_stamp", "The Back of a Stamp", ROLF, "Gummed", 24, 26,
      "I sell the gum to the stamp lady. She put it on the back, and she lay them out to dry, and that's a week's work for the both of us. Then it get dark, and there's this noise. It goes 'thlip'. It goes 'thlip' all night long, mon, from one end of the table to the other, and in the morning there's a hundred wet stamps with nothing on the back, and a lot of fat moths that can't shut their mouths. "
      "I had enough of it. You go up on the Flap and swat me some Stamp-Moths, before they lick me out of a job.",
      [kill("Stamp-Moth", 7, zone=U)],
      "If one of them get you with the tongue, then you walk it off, mon, and it's dry before you know.",
      "I listened last night. I didn't hear one 'thlip'.\n\nThe lady give me my money, and she give me a stamp to keep. It's got a little king on. I stuck it on the door. That door's not going anywhere now.",
      U),
    Q("un_no_circulars", "No Circulars", STOUT, "Letterbox", 26, 28,
      "We saw them off the steps, and they went all of fifty yards. I can see them from here. They're having a meeting, and one of them's got a chart. It'll be a new leaflet. There was one last month that told me I might already have won, and I'll be honest with you, I sat up. I sat up all night with it. I don't want anybody else to have that. "
      "I can't leave the door. Go down there and break it up. There's not a Junk Mailer born who'll stop because you've asked him, so I wouldn't ask.",
      [kill("Junk Mailer", 8, zone=L_)],
      "If you might already have won, then you haven't. Hold on to that.",
      "They've dropped the chart. It's a drawing of me. They've put arrows on it, where the gaps are.\n\nIt's quite a good likeness. I've never had my picture done. I'll put it up inside, I think, next to the coat.",
      L_, requires_quests=["un_he_is_reading"]),
    Q("un_four_in_the_morning", "Four in the Morning", INN, "Early-Riser's", 24, 26,
      "They're up at four, all forty-one of them. They stand out there in the dark with their bags on, and nobody says anything, and then they come back in. I've been giving them toast. It's not enough, is it? I'd like to give them something that says that I've noticed. My mother used to do a broth with Liferoot, and it'd get you up a hill in the snow. She'd do it when there'd been bad news. "
      "There's some that grows along the bottom of the folds, out of the wind. Would you pull me four good ones?",
      [gather("herb_liferoot", 4)],
      "Get the whole root. It's the hairy end that's got the good in it.",
      "Have a smell of that. That's my mum's kitchen, that is.\n\nI put it out at ten to four, and I didn't say anything either. They had it standing up. And then Winnie washed all the bowls, and she put them back on the shelf in the right order, and I had to go and look for something in the cellar.",
      U),
    Q("un_loose_ends", "Loose Ends", MOSS, "Page-Turner's", 24, 26,
      "It's page two that breaks your heart. I've got a hundred page ones, and I've got them all in a box, and every one of them stops in the middle. 'And so I went up to her, and I said'! What did he say? It's out there somewhere, flapping about, and it won't let you near it. They've gone wild. They'll have your eye out sooner than be read. There's a trick to it, though, and I'm too old to do it. You give a Loose Leaf a good hard smack, and it lies down flat, and then you can see what's on it. "
      "Do as many as you can find.",
      [kill("Loose Leaf", 6, zone=U)],
      "Don't read them to yourself. I want to be there.",
      "Hold that one up to this one. No, the other way up. They fit together! 'And I said, that's my chair.'\n\nI'd hoped for more than that. But it's finished now, and I needn't lie there wondering. Pass me the next, I've a feeling about this one with the tea on it.",
      U),
    Q("un_nobody_there", "Nobody There", ESME, "Next-Door", 26, 28,
      "I hear them at night. They go along the road, and they knock on things. There's no doors out there, so they knock on the crates. They were each on their way to somebody, you see, and there was a number wrong, or a street that had been pulled down. They got to where it said and there was nobody there, and they've been trying next door ever since. You can't tell them. They look right through you. "
      "But I think that they'd stop, if somebody stopped them. I'd call it a kindness, to put a Wrong Address out of the cold.",
      [kill("Wrong Address", 6, zone=L_)],
      "They'll ask you if you're Mrs Pettifer. Say that you're sorry, and say that you're not.",
      "It was quiet last night. I lay there, and I listened for them, and there was only the paper.\n\nThere was one knock, quite late on. It was on my door. I got up, and I said, 'Come in, love, it's the right house.' I don't know if that was true, but it was a lovely thing to say to somebody. I'd wanted to for years.",
      U),
]

CACHES = {LAND: (2, 26), LONG: (2, 28)}
FOUND = {
    "glade": ["Somebody had a camp behind the bank here. The fire's out, and the letters round it are all to the same person.", "There's a dip in the paper that you'd only see from on top of it.", "Somebody's been keeping something back here, and they've drawn a little map of it, and they've got it upside down."],
    "behind": ["It's tucked in behind the fold, where the wind doesn't get.", "There's something here that somebody didn't want the clerks to see."],
    "island": ["There's solid ground out here."],
}
