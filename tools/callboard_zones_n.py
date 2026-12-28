"""
Callboard dailies, batch N: Thunvald's three roads (tools/callboard_content.py has the rules; docs/thunvald_plan.md).
Skarhavn, Vidmark, Sunnavang, Kvernfoss, Barskog and Haugland. No board shows them until Thunvald's open (world/callboard.today).

They're pinned up by the people of each town, and most of those are three times your height, so the writing's large and the
paper's the size of a door. They only say what they'd say to your face. Nobody here gives away how a zone's story comes out.
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

_ODD = {"Bailer Who Got Up": "Bailers Who Got Up", "Rower Who Got Up": "Rowers Who Got Up", "Hookman of Skarde's": "Hookmen of Skarde's", "Gutter of Skarde's": "Gutters of Skarde's",
        "Vid Wolf": "Vid Wolves", "Long-Grass Ox": "Long-Grass Oxen", "Polisher of the Reeve": "Polishers of the Reeve", "Barley Mouse": "Barley Mice", "Birch Elk": "Birch Elk", "Snow Lynx": "Snow Lynxes",
        "Three O'Clock Wolf": "Three O'Clock Wolves", "Walking Birch": "Walking Birches", "Rider at the Back": "Riders at the Back", "Somebody Still Looking": "Somebodies Still Looking", "Heap of Flour": "Heaps of Flour",
        "Loose Water": "swells of Loose Water", "Thane Out of Bed": "Thanes Out of Bed", "Kerbstone That Moved": "Kerbstones That Moved"}


def many(name):
    return _ODD.get(name, name + "s")


def page(prefix, zone):
    """Short hands for one country's notices, all on its one map. A kill row is (what, how many, where)."""
    def kills(i, title, desc, rows, accept, done):
        return dict(id=f"{prefix}{i}", title=title, desc=desc, objectives=[K(t, n, zone, f"{many(t)[:1].upper()}{many(t)[1:]} {at}") for t, n, at in rows], accept=accept, done=done)

    def run(i, title, desc, rows, accept, done):
        return dict(id=f"{prefix}{i}", title=title, desc=desc, objectives=[X(zone, s, lab) for s, lab in rows], accept=accept, done=done)

    def gather(i, title, desc, n, name, label, what, who, accept, done):
        return dict(id=f"{prefix}{i}", title=title, desc=desc, objectives=[F(f"{prefix}{i}_it", n, label)], items={f"{prefix}{i}_it": (name, what, who)}, accept=accept, done=done)

    def wanted(i, title, desc, boss, at, accept, done):
        return dict(id=f"{prefix}{i}", title=title, group=True, desc=desc, objectives=[BOSS(boss, zone, f"Kill {boss} {at}")], accept=accept, done=done)
    return kills, run, gather, wanted


# =====================================================================================================================
# SKARHAVN
# =====================================================================================================================
kills, run, gather, wanted = page("cb_skv_", "Skarhavn")
ZONES["skarhavn"] = dict(name="Skarhavn", sets=[
    [
        wanted("herring_thief", "Wanted: Grandfather Herring-Thief",
               "It smells of cod, and the letters are as long as your arm: he was old when my mother had these racks. He doesn't take the eyes, like the young ones do. He takes the whole fish, and he looks at me while he's doing it. I threw my stick, and he took that too. He's made a perch out of it. Signed, Halla Split-Cod, the Drying Racks.",
               "Grandfather Herring-Thief", "on the Drying Racks", "Bring some friends, and bring a hat. If you see my stick up there then I'd like that back.",
               "I did the whole of the top rack today, and I didn't have to look up. It's so quiet that I've been singing to the cod. There's a large pouch under the board."),
        kills("racks_clear", "Four Thousand Fish, and None to Spare",
              "There's a tally down one side of this, and somebody's pressed too hard on the last few strokes: that's the week's fish, and that's what the birds have had. It was one in fifty when I was a girl, and it's one in nine now. The otters have found out about it, and the rams come down and lick off the salt. I've only got the one broom. Signed, Halla Split-Cod, the Drying Racks.",
              [("Rack Raven", 5, "round the Drying Racks"), ("Skar Eagle", 3, "over the Racks and the High Grass"), ("Silver Otter", 3, "by the Oar"), ("Fell Ram", 3, "on the Low Fell")],
              "Start with the ravens, they're the ones who tell everybody else.",
              "One in forty! I've counted it twice, and then I had my brother count it. Marks are under the board, and help yourself to a tail."),
        kills("back_to_boats", "Put Them Back in Their Boats",
              "The writing's thin and old, and it leans to one side: we build them a boat out of stones, so that they'll stay by us. It's always worked. Now they're getting up, and they're bailing, and there's no water in there to bail. My mother went past me on Tuesday with a bucket. I'd like for somebody to lay them down again, and be gentle. Signed, Old Mother Runa, the Quiet Fleet.",
              [("Rower Who Got Up", 5, "in the Quiet Fleet"), ("Bailer Who Got Up", 5, "in the Quiet Fleet"), ("Rack Raven", 3, "on the Low Fell"), ("Skar Eagle", 2, "over the shore")],
              "Tell them that it's not leaking. It's what they're worried about, I think.",
              "They're all lying straight, and I've put a fresh stone by each of them. She's got her bucket beside her. Marks are under the board, dear."),
        gather("ram_wool", "Something for Olvir's Hands",
               "It's written on a flat bit of slate, in three colors of chalk: my brother knits, and it's the only thing that stops him from talking. He wants wool off the wild ones, from up in the high grass. It keeps the wet out better than tar does. I don't ask for myself. I've got a shawl, and I've got eleven more under that. Signed, Svanhild Many-Shawls, the quay.",
               6, "Hank of Fell Wool", "Hanks of Fell Wool from Fell Rams", "It's gray and it's greasy, and one hank of it would do you for a blanket.", ["Fell Ram"],
               "Mind the heads on them. Come at them from uphill if you can.", "He's cast on already, and there's been nothing out of him for an hour. You're a treasure. Marks are under the board."),
        run("lamps_out", "Is There Anybody Out There?",
            "The ink's run a little, as though it'd been written outdoors: I've got the one lamp, at the end of the pier, and I can't leave it. I can see two more places from here that ought to have somebody looking in on them. There's the Oar, where the children go, and there's the fleet, where the old woman's by herself. I only want to know that they're all right. Signed, Asta Pier-Light, the Pier's End.",
            [("The Oar", "Look in at the Oar"), ("The Quiet Fleet", "Look in at the Quiet Fleet"), ("The Pier's End", "Tell Asta's lamp that all's well")],
            "Go before it's dark. You're very small, and nobody'd see you go over.", "Three waves, and I saw every one of them. I'll sleep tonight, or I'd sleep if I weren't minding a lamp. Marks are under the board."),
    ],
    [
        wanted("told_them", "Wanted: The One He Told Them About",
               "This one's been folded up and unfolded a good many times: I said that I'd had one on the line that was as long as the pier, and they laughed at me. They've been laughing for fifteen years, and there's a verse about it. Well, she's come back, and she's right off the end there, and I want somebody else to have seen her. Signed, Bersi Down-Fisher, the Pier's End.",
               "The One He Told Them About", "at the Pier's End", "Bring as many as you can, and make sure that one of them's got a good memory for lengths.",
               "You saw her. Say it again, will you, and say it a bit louder, so that they can hear it in the hall. There's a large pouch under the board."),
        kills("skarde_lines", "Cut Skarde's Lines",
              "Small and square and very neat, like a label: I worked at that table for nine years, so I know how he does it. The hookmen bring them up, and the gutters sort them. If there's nobody to haul then there's nobody on the table. I should've put my knife down a long time before I did. Signed, Liv, Who Quit Skarde, Skarhavn.",
              [("Hookman of Skarde's", 5, "in the Catch Yard"), ("Gutter of Skarde's", 5, "in the Catch Yard"), ("Silver Otter", 3, "off the Oar"), ("Skar Eagle", 2, "over the yard")],
              "They wear thick gloves and they don't look down, so you'd do well to use that.", "There were nine hooks hanging up dry this morning, and nobody in the baskets. I went and looked, to be sure. Marks are under the board."),
        kills("prickle_in_air", "It's Making Them Silly",
              "Whoever wrote this had one arm in a sling, and it wanders about: there's a prickle in the air up on the fell. The rams run at walls. The eagles have started on people, and even the otters bit my nephew, and he feeds them. I love every one of those animals, and I can't walk up to my own hut. Signed, Solveig Ram-Caller, the High Grass.",
              [("Fell Ram", 5, "in the High Grass"), ("Skar Eagle", 4, "over the High Grass"), ("Silver Otter", 3, "by the Oar"), ("Rack Raven", 3, "on the Low Fell")],
              "It's only the ones that come at you. Leave me the ones who don't.", "I called, and six of them came down, and none of them knocked me over. I had a little cry. Marks are under the board."),
        gather("ray_skin", "I Can Make a Sail Out of That",
               "Tar all round the edges, and a thumbprint that you could sit in: I want ray, off the end of the pier. They're all sail, are rays, and there isn't a stitch in them. I've got a boat to finish, and the wife says that if I use one more of her good sheets then I can sleep in it. Signed, Yngvar Tarbrush, the slip.",
               6, "Sheet of Ray Skin", "Sheets of Ray Skin from Sky Rays", "It's as thin as a leaf, and it's always trying to go up.", ["Sky Ray"],
               "Weigh it down with something on the way back, or you'll be back sooner than you'd meant to be.", "She's caught the wind already, and she's still on the slip! I've had to tie her to a horse. Marks are under the board."),
        run("verse_four_hundred", "I Need to Get the Names Right",
            "The lines are set out like a song, though none of them rhyme: there's a verse that goes round the whole harbor, and I've not walked it since I was forty. I've been singing it from memory. Somebody told me last night that I've had the Shingle and the Low Fell the wrong way round for years. I'd sooner die than sing it wrong at a wedding. Signed, Eivor Long-Breath, the Upturned Keel.",
            [("The Shingle", "Walk down to the Shingle"), ("The Low Fell", "Walk up to the Low Fell"), ("The Drying Racks", "Come home by the Drying Racks")],
            "Say the names out loud as you get to each one, and tell me which came first.", "It's the Shingle first! I've been wrong at sixty-one weddings. I've put you in, for the correction. Marks are under the board."),
    ],
    [
        wanted("thunderhoof", "Wanted: Old Thunderhoof",
               "It's been trodden on, and there's a hoofprint through the middle of it that's as big as a table: that was him. I was writing this up, out on the fell, and I'd got as far as 'Wanted.' He's gone right through two walls and a sheep pen. He isn't even angry. He only likes the noise. Signed, Olvir Wet-Wool, the High Grass.",
               "Old Thunderhoof", "in the High Grass", "Keep moving, and don't stand with your back to a wall. He doesn't believe in walls.",
               "I've built it up again, and it's been standing for a whole afternoon. I keep on going out to look at it. There's a large pouch under the board."),
        kills("footprints_up", "They're Coming Up Out of the Tide",
              "The bottom half of this is still damp: I walk the line at low water, and I pick up what's been left. I've started finding wet prints, and they're coming up. They go along the Shingle and in among the boats. I followed one lot, and he turned round, and he hadn't any idea who I was, and he'd taught me to row. Signed, Arna Wet-Feet, the Shingle.",
              [("Rower Who Got Up", 6, "on the Shingle"), ("Bailer Who Got Up", 4, "on the Shingle"), ("Silver Otter", 3, "along the water"), ("Rack Raven", 2, "picking over the beach")],
              "Take them kindly, if there's a way to do it kindly. They were good men.", "There was only the one set of prints this morning, and they were mine. Marks are under the board, and they're dry."),
        kills("safe_to_haul", "I'd Like to Tar in Peace",
              "It's a big hand and it's in a hurry: I've had an otter in the bucket. I've had a raven in the bucket. One of Skarde's lot came by and put his *foot* in the bucket, and he said that it was an accident. I've got a boat to get wet by the big tide, and I'm spending half the day fishing things out of tar. Signed, Yngvar Tarbrush, the slip.",
              [("Silver Otter", 4, "by the Oar"), ("Rack Raven", 4, "round the Drying Racks"), ("Hookman of Skarde's", 3, "in the Catch Yard"), ("Gutter of Skarde's", 3, "in the Catch Yard")],
              "If anything comes at you with black feet, that's the one that I want.", "She's had two coats, and there isn't a hair in either of them. Come and stroke her if you like. Marks are under the board."),
        gather("sorted_metal", "From the 'Other' Basket",
               "It's on the back of a price list, and the prices are crossed out and put up: those two boys of Skarde's have got pockets. You wouldn't believe what's in them. They'll sell a whole anchor for scrap, and they'll keep back a brass button because it's shiny. I want the shiny. I can tell what a thing is when I see it. Signed, Rikkit Fizzwhistle, the Catch Yard.",
               7, "Pocketed Brass", "Pocketed Brass from Skarde's hookmen and gutters", "It's a brass fitting off a ship, and somebody's worn it smooth with his thumb.", ["Hookman of Skarde's", "Gutter of Skarde's"],
               "Turn the pockets right out. There's a second one inside the first.", "That's a sextant! That's *two thirds* of a sextant! I take back what I said about the pair of you. Marks are under the board."),
        run("tide_marks", "He'd Like Somebody to Check His Sums",
            "Every number's been rubbed out and written in again: it's been late. I've got a chalk mark at the Shingle, and I've another down on the pier, and I put them there myself when I was twenty. I can't be in both places when it turns. If you'd go and look at where the water's got to then I could stop thinking that it was me. Signed, Ketil Tide-Table, Skarhavn.",
            [("The Shingle", "See where the water's got to at the Shingle"), ("The Pier's End", "See where the water's got to at the Pier's End"), ("The Oar", "See where the water's got to at the Oar")],
            "You needn't write it down, I'll remember it. I remember all of them.", "So it isn't me. I'd hoped that I'd be more pleased. Marks are under the board, and I'm obliged to you."),
    ],
])

# =====================================================================================================================
# VIDMARK
# =====================================================================================================================
kills, run, gather, wanted = page("cb_vdm_", "Vidmark")
ZONES["vidmark"] = dict(name="Vidmark", sets=[
    [
        wanted("halfacre", "Wanted: Old Halfacre",
               "Whoever wrote this was sitting on something that breathes: there's an ox at the Wallow who's got so big that we'd been calling him a hill. We'd put a fence on him. He got up last week, and he took the fence with him, and he's not in a good mood about it. Hum, if you're near his ear. Signed, Halfdan Ox-Warm, the Wallow.",
               "Old Halfacre", "at the Wallow", "Bring plenty of people. You'll want somebody on each corner.",
               "I went and stood where he'd been, and there's a pond coming in already. He'd have liked that. There's a large pouch under the board."),
        kills("ahead_of_the_town", "Clear the Road by Six",
              "The board's on wheels, so this has a slant to it: the town moves at noon, and it moves at six, and somebody's got to go in front, and it's me. I had wolves on the road yesterday, and there was a boar that wouldn't get up. You can't tell forty houses to wait. They don't stop, they've got no *brakes*, whatever Vidar tells you. Signed, Svala Out-Ahead, Langskygge.",
              [("Vid Wolf", 5, "by the Counting Stones"), ("Rut Boar", 4, "on the open steppe"), ("Long-Grass Ox", 3, "in the way"), ("Antler Hare", 4, "out of the long grass")],
              "Work in the direction that the shade's going. You'll see the edge of it.", "We rolled right through, and nobody spilled their soup. That's the first time since the spring. Marks are under the board."),
        kills("gets_on_everything", "Four Kinds of Nuisance",
              "It's in good round letters, with a honey stain over the date: the bees won't come out if there's a vulture sitting on the thumb. The hares have been at the clover, and the wolves come after the hares, and then there's a boar come to see what all of the noise was. I only wanted to keep bees. Signed, Gerda Honey-Palm, the Fallen Arm.",
              [("Antler Hare", 5, "round the Fallen Arm"), ("Shadeless Vulture", 4, "over the Wallow and the Well"), ("Vid Wolf", 3, "after the hares"), ("Rut Boar", 3, "round the Fallen Arm")],
              "The hares hit a great deal harder than you'd expect. It's the antlers.", "They're all out and working, and you can hear it from the elbow. I've left a jar by your marks, under the board."),
        gather("vulture_quills", "He Goes Through a Lot of Pens",
               "The lines are ruled, and the writing stays exactly on them: I write down where the shadow falls. I do it at every hour, and I've done it for thirty-three years. It wants a stiff pen. A goose is no good, it goes soft in the heat. Those birds that sit out all day with no shade have got a feather like a nail. Signed, Runolf Twelve-Counts, the Counting Stones.",
               6, "Sun-Baked Quill", "Sun-Baked Quills from Shadeless Vultures", "It's gone as hard as horn, and it's still warm.", ["Shadeless Vulture"],
               "Take the long ones, from the wing. They don't blunt.", "It's a lovely black line, and it didn't blot. That's noon, and that's you, beside it. Marks are under the board."),
        run("round_the_feet", "Go and Say Hello to Them",
            "There's a smear of gravy on this, and a drawing of a pot: I do her feet every morning, and I tell her the news. It seems a shame that nobody does the others. They're only stone, I know that. But they've been standing there for a very long time, and nobody ever goes over unless it's to sit in the shade. Signed, Hild Apron-String, at the Mother.",
            [("The Mother", "Say hello to the Mother"), ("The Drummer", "Say hello to the Drummer"), ("The Reeve", "Say hello to the Reeve")],
            "You needn't stop for long. Tell them who's had a baby.", "I'm sure that he's standing up straighter. There's stew, if you've time, and your marks are under the board."),
    ],
    [
        wanted("king_hare", "Wanted: The King of the Hares",
               "Somebody's bitten a corner off it: he's got forty points on him. They all stop eating when he comes by. My sister's boy threw a turnip at him for a joke, and the King picked up that turnip, and he brought it *back*. It was in the night, and it came through the wall. Signed, Thrand Two-Lambs, the Bright Side.",
               "The King of the Hares", "at the Fallen Arm", "Take some friends. Don't throw anything at him that you wouldn't like to have thrown at you.",
               "There's a new one sitting where he used to sit, and she's only about so high. I nodded to her. There's a large pouch under the board."),
        kills("hands_off_him", "Leave Him His Face",
              "It's so faint that you've got to tilt it: they come out with rags, and they rub him, and they say that they're keeping him nice. I carved that beard with my own hands. There's three hundred years of beard gone. I'm not asking you to like him. I'm asking you to stop them rubbing. Signed, Brokki Chisel-Hand, at the Short One.",
              [("Polisher of the Reeve", 6, "at the Reeve"), ("Shade-Warden", 5, "round the Reeve and the Drummer"), ("Noon-Struck Stone", 3, "at the Short One"), ("Shadeless Vulture", 2, "sitting on the boots")],
              "Mind out for the ones with the long poles. They do the ears.", "I went over and I looked up, and he'd still got his eyebrows. I sat down for a while. Marks are under the board."),
        kills("bright_side_road", "It's a Long Way to the Well",
              "There's a ring on this from a wet bucket: it's two miles out to the well, and there isn't any shade, and it's two miles back. I don't mind that. I mind the wolves. I mind the birds that walk along behind me, because they've seen people on that road before. If you could go in front of me one morning then I'd get home with two whole buckets. Signed, Eskil Slops-a-Bit, the Bright Side.",
              [("Vid Wolf", 5, "round the Listening Well"), ("Shadeless Vulture", 5, "round the Listening Well"), ("Noon-Struck Stone", 3, "at the Short One"), ("Long-Grass Ox", 2, "across the road")],
              "Go early, and drink before you're thirsty.", "Two buckets, full to the top! I had to go back out and slop some, it didn't feel right. Marks are under the board."),
        gather("shed_antler", "Little Hooks, for Little Coats",
               "This has been pinned up very low down, so that you could reach it: we've got visitors your size, and they've nowhere to hang anything up. I've seen a good coat on the floor. A hare drops his antlers if you ask him firmly. There's just the right curve on them, and I've a wall all ready. Signed, Thorgunn Roll-Along, the inn.",
               6, "Pair of Small Antlers", "Pairs of Small Antlers from Antler Hares", "They're about as long as your hand, and they're very sharp.", ["Antler Hare"],
               "Ask him firmly. He'll ask you firmly back.", "Look at that! There's a row of them by the little door. The first coat's up already, and it's yours, you'd left it here. Marks are under the board."),
        run("where_it_falls", "Where Was the Shade Today?",
            "It's a map, nearly, with an arrow that somebody's gone over six times: I say where the town goes, and forty houses go there. If I'm wrong then there's bread baking on the roof. I'd like another pair of eyes on it. Go and stand at each of these, and see where the edge of the shadow's got to. Signed, Vidar, Who Moves the Town, Langskygge.",
            [("The Counting Stones", "See where the edge falls at the Counting Stones"), ("The Fallen Arm", "See where the edge falls at the Fallen Arm"), ("The Bright Side", "See where the edge stops at the Bright Side")],
            "If you can't see your feet for dark then you're in it. If you can't see for squinting then you aren't.", "I'd got it right to the yard. I've told the brewhouse, and they've stopped shouting. Marks are under the board."),
    ],
    [
        wanted("the_weather", "Wanted: The Weather Itself",
               "It's soaked through, and there's a scorch mark up one side: I know how this sounds. There's always been weather. But this one's got a face, and it's been sitting over her, right over the pot, for four days. It followed me home. It rained in my *kitchen*. Signed, Hild Apron-String, at the Mother.",
               "The Weather Itself", "at the Mother", "Take a group, and take your metal hats off. I've thought about that a good deal since Thursday.",
               "There's a bit of blue over her shoulder, and she's steaming. The washing's out. There's a large pouch under the board."),
        kills("stone_gets_up", "It Gets Up at Noon",
              "Each word's a different size, as if it'd been written with one eye on something: there's bits of him all round his boots, from where they stopped. They lie there. They've lain there for a hundred years. And then the sun gets right overhead, and they get up. I think that they're looking for the rest of him. Signed, Bergthora Chalk-Hair, at the Short One.",
              [("Noon-Struck Stone", 6, "at the Short One"), ("Shadeless Vulture", 4, "at the Short One"), ("Shade-Warden", 3, "at the Drummer"), ("Rut Boar", 3, "at the Drummer")],
              "Hit them where the chisel marks are. They come apart along the old lines.", "I've put them all back in a ring, with the flat side down. They looked more comfortable. Marks are under the board."),
        kills("market_day", "Before the Caravan Comes",
              "It's a tidy hand, and there's grass stuck to it: there's a caravan due up from the sea, with cheese. They've got to come right across the open. I closed my eyes, and I listened, and there were wolves in it, and heavy feet. Somebody ought to walk the road before the cheese does. Signed, Wenyeh, Who Knows Grass, Langskygge.",
              [("Vid Wolf", 4, "at the Mother"), ("Long-Grass Ox", 4, "at the Mother and the Wallow"), ("Rut Boar", 4, "on the open steppe"), ("Shadeless Vulture", 3, "over the road")],
              "You'll want to listen first. The grass bends away from whatever's in it.", "They came in at supper time, and they'd not lost a wheel of it, or a wheel. Marks are under the board, and so's a rind."),
        gather("wolf_fur", "For the Night Side of the Road",
               "There's a needle still stuck in it: people think that it's all sun here. You sleep on the wrong side of a mile of stone, and you'll find out. I line cradles, and there are two babies due on the Bright Side, and they'll be carried over into the shade at night. I want something warm. Signed, Lofn Clover-Skirts, at the Mother.",
               6, "Winter Undercoat", "Winter Undercoats from Vid Wolves", "It's soft right down at the roots, and it's the color of dry grass.", ["Vid Wolf"],
               "It's the belly that you want. The back's all burrs.", "I've done the two of them, and there's enough over for a third. You never know. Marks are under the board."),
        run("quiet_places", "Three Places to Listen",
            "The writing goes straight down the page, like something dropped: I've listened at the one well for forty years. I've been told that you can hear it at the Wallow too, if the ox is asleep, and that the palm of that hand hums. I can't get about as I did. Put your ear down, and hold your breath, and tell me what there is. Signed, Ulfhild, Who Listens Down, the Listening Well.",
            [("The Listening Well", "Listen at the Listening Well"), ("The Wallow", "Listen at the Wallow"), ("The Fallen Arm", "Listen at the palm of the Fallen Arm")],
            "Take your hat off. It's surprising how much a hat says.", "It's wind in all three, and it's the *same* wind. Well, there you are. I've got something to think about. Marks are under the board."),
    ],
])

# =====================================================================================================================
# SUNNAVANG
# =====================================================================================================================
kills, run, gather, wanted = page("cb_snv_", "Sunnavang")
ZONES["sunnavang"] = dict(name="Sunnavang", sets=[
    [
        wanted("long_whiskers", "Wanted: Old Long-Whiskers",
               "The cat's walked across this, and then it's thought better of it: he's had the bottom out of nine sacks. I sent the cat. She went in on the Monday with her tail up, and she came out on the Wednesday, and she won't discuss it. He's in the standing barley, and he's as big as the cart. Signed, Tormund Soft-Voice, Sunnavang.",
               "Old Long-Whiskers", "in the Standing Barley", "Go in a group, and go quietly. He hears a sack being opened from a mile off.",
               "She's been out there and had a look, and she's come back and sat on the good chair. There's a large pouch under the board."),
        kills("harvest_line", "Go in Ahead of the Scythes",
              "It's got a list of forty names on it, and nobody's crossed off yet: we start on the east side in the morning. I don't like cutting blind. There's always something at the bottom of it with teeth, and last year I had a lad jump clean out of his boots. If you'd walk through first then they'd have the sense to move. Signed, Torkel Long-Furrow, Sunnavang.",
              [("Barley Mouse", 5, "in the Standing Barley"), ("Harvest Beetle", 4, "in the Standing Barley"), ("Field Raven", 4, "over the Standing Barley"), ("Hedge Boar", 2, "out of the hedge")],
              "Make a noise, so that they'll know which way to run. Shout your name, if you can't think of anything.", "Forty went in, and forty came out, and they'd all got their boots on. Marks are under the board."),
        kills("hoy", "HOY",
              "The letters get bigger all the way down: I've lost my voice. I've been shouting at those birds since I was nine, and I've got nothing left, and they know it. One of them came and sat on my *shoulder*. If I can't shout then somebody's got to go and hit something. The wasps can have some too. Signed, Egil Crow-Shouter, Tall Tom.",
              [("Field Raven", 6, "round Tall Tom"), ("Mead-Drunk Wasp", 4, "round Tall Tom"), ("Barley Mouse", 3, "in the Stooks"), ("Harvest Beetle", 3, "in the Fallow")],
              "Shout, if you've got one to spare. I'd like to hear it done.", "(It just says 'hoy', in very small letters. There are marks under the board.)"),
        gather("beetle_wings", "I Need Something That Bends",
               "There's an oily fingerprint, and a sum that doesn't come out: right, so the left wing's gone. I had a wing, and now I've got a very nice scarecrow. Those beetles have got a case on them that's as light as paper, and you can jump up and down on it, because I've tried. Get me enough and I'll have her in the air by the end of the month. Signed, Nibs Fizzlewick, at the wreck.",
               7, "Beetle Wing-Case", "Beetle Wing-Cases from Harvest Beetles", "It's the size of a shield, and it's gold on the one side and green on the other.", ["Harvest Beetle"],
               "Don't fold them. If you fold them they'll unfold, and you'll want to be standing well back.", "That's the left side done! Now it's the right side that doesn't match. I'll think of something. Marks are under the board."),
        run("round_the_farm", "Tell Them It's Dinner",
            "It's on a floury bit of sacking: I ring the bell, and those that can hear it come in. There's always some who can't. Gaffer Hroar'll be at the pond, and Aslak'll be leaning on something in the fallow, and there's whoever's got the end of the furrows. They'll say that they're not hungry. Don't you listen to them. Signed, Aud Butter-Churn, Sunnavang.",
            [("The Duck Pond", "Call them in from the Duck Pond"), ("The Fallow", "Call them in from the Fallow"), ("The Furrows", "Call them in from the Furrows")],
            "Say that it's pie. It isn't, but they'll have got here by then.", "They were all in and sat down, with their hands washed. I made them a pie, in the end, I felt bad. Marks are under the board."),
    ],
    [
        wanted("not_afraid", "Wanted: The Raven Who Isn't Afraid of Tom",
               "There's a beak-hole where the name ought to be: Tom's stood in that field for a hundred and ten years, and he's never let a bird settle. This one sits on his hat. He brings his dinner up there, and he eats it, and he drops the bones down Tom's collar. I can't look Tom in the eye. Signed, Egil Crow-Shouter, Tall Tom.",
               "The Raven Who Isn't Afraid of Tom", "at Tall Tom", "Bring people who can hit something that's moving, and don't stand under the hat.",
               "I've been up the ladder, and I've cleaned out his collar, and I've brushed his hat. He looks ten years younger. There's a large pouch under the board."),
        kills("cabbage_knock", "If It Knocks Back",
              "There's a cabbage leaf glued to it, for a picture, with a hole through the middle: you knock on it, and you wait. If it knocks back then there's a grub in it, and it's as long as I am. They've had two rows. The wasps come for what's left, and it goes off in the sun, and it makes them quarrelsome. Signed, Hilda Green-Knees, the Cabbage Rows.",
              [("Cabbage Grub", 6, "in the Cabbage Rows"), ("Mead-Drunk Wasp", 5, "in the Cabbage Rows"), ("Hedge Boar", 3, "by the Duck Pond"), ("Field Raven", 2, "in the Furrows")],
              "Knock with a stick. I used to use my knuckles.", "I've been down both sides, knocking, and there wasn't one that answered. We're having it with butter. Marks are under the board."),
        kills("it_got_up", "The Stooks Are Walking Off",
              "Somebody's drawn a stook with legs, and somebody else has written 'it's not funny' next to it: we stand them up in sixes to dry. You go off and have your bread and cheese. You come back and there are five. I followed one. It walked right across the stubble with its hands in its pockets, as if it'd had enough of farming. Signed, Marit Kindling, the Stooks.",
              [("Walking Stook", 6, "in the Stooks"), ("Barley Mouse", 4, "in the Stooks"), ("Red Stalk", 3, "in the Red Acre"), ("Field Raven", 3, "over the stubble")],
              "Knock them over from behind, and get the string off. They're all right again once they've been untied.", "They're all in sixes. I had my cheese, and I came back, and I counted. Marks are under the board."),
        gather("mead_sacs", "Never Waste a Wasp",
               "It's a cheerful sort of a scrawl, and it goes downhill: they've been at the windfalls, and they're all as drunk as lords. Now it's a funny thing, but what goes into a wasp comes out a great deal better. You get a drop from each, right down at the end. My gran used to win prizes with it. She never told anybody what was in it. Signed, Signe Never-Stung, the hives.",
               6, "Drop of Wasp-Mead", "Drops of Wasp-Mead from Mead-Drunk Wasps", "It's gold, and it's thick, and it hums a bit if you hold it up to the light.", ["Mead-Drunk Wasp"],
               "It's in the last third, next to the sharp part. Take your time.", "I've had a taste, to be sure. I've had another taste, to be fair. Marks are under the board, and mind the step."),
        run("quiet_field", "See How Everybody's Getting On",
            "It's neat, and it's plain, and it's had a good deal rubbed out: I don't get asked to look at the crops any more, now that I've gone funny about the bread. But I was born here. I'd like to know that the cabbages have come, and that the stooks are dry, and that the old man's field has got something on it. Signed, Signy, Who Won't Eat Bread, Sunnavang.",
            [("The Cabbage Rows", "See how the cabbages are doing"), ("The Stooks", "See if the stooks are dry"), ("The Fallow", "Look at how the Fallow's resting")],
            "If anybody asks who sent you then you can say it was me. I don't mind.", "Thank you. That's all just as it ought to be, and I've had an egg on the strength of it. Marks are under the board."),
    ],
    [
        wanted("had_the_ducks", "Wanted: What's Had the Ducks",
               "There's a row of little marks at the top, and it gets shorter: eleven, on Monday. I've not seen it. I've seen the water go smooth, and then I've seen one duck less. The drake won't get off my foot. I'd like it dealt with before he's the last one, because I don't know how I'd tell him. Signed, Yrsa Reed-Cutter, the Duck Pond.",
               "What's Had the Ducks", "at the Duck Pond", "Bring everybody that you've got, and keep out of the deep end.",
               "He's got off my foot! He went right out to the middle, and he had a wash. There's a large pouch under the board."),
        kills("red_ones", "That Corner Wants Watching",
              "It's a shaky hand, and it's pressed right through in places: I'm the one with the spoon, so I'd like to be the one who asks. Something in the Red Acre has come up all wrong. It's following people. It's got no eyes, so I don't know how it does it. There's mice come out of there that bite like dogs. I'd be easier in my mind. Signed, Sigurd Red-Spoon, Sunnavang.",
              [("Red Stalk", 7, "in the Red Acre"), ("Barley Mouse", 4, "in the Standing Barley"), ("Harvest Beetle", 3, "in the Lying-Down"), ("Mead-Drunk Wasp", 2, "off the Cabbage Rows")],
              "Cut them low. They don't like it, and they'll tell you so.", "I walked by it this evening, and nothing turned round to look. I'm grateful to you, more than I can say. Marks are under the board."),
        kills("plow_team", "Behind the Plow",
              "There's half a wheel rut across this one: you turn the ground over, and everything comes out of it, and everything else comes down to eat that. It's ravens and it's beetles, and then there's a boar who thinks that the furrow's been dug for him. I've got to look at the far hedge. I can't be looking at my feet as well. Signed, Hogni Straight-Eye, the Furrows.",
              [("Field Raven", 5, "in the Furrows"), ("Hedge Boar", 5, "in the Furrows"), ("Harvest Beetle", 4, "in the Fallow"), ("Mead-Drunk Wasp", 2, "by the Duck Pond")],
              "Stop well short of the end of the last furrow. I mean that.", "It's as straight as a string, and I never had to look down once. Marks are under the board."),
        gather("stook_twine", "That's Good Twine, That Is",
               "It's written very small, to save on paper: I sell twine at a copper the yard. I sold them four hundred yards of it at the start of the week, and it's walked off across the field. They'll only come in and buy more, and I'd be glad of the business, but I was brought up not to waste. Signed, Ragna Seed-Purse, Sunnavang.",
               7, "Hank of Stook-Twine", "Hanks of Stook-Twine from Walking Stooks", "It's rough, and it's gold, and somebody's tied it with a very good knot.", ["Walking Stook"],
               "Undo it, don't cut it. It's always worth the extra minute.", "That's four hundred and six yards. I don't know how that's come about, and I'm not going to ask. Marks are under the board."),
        run("captains_rounds", "Looking for the Rest of My Ship",
            "It's a captain's hand, and it's got a crease in it like a uniform: we came down over about a mile and a half. I've got the front. I'm told that there's a propeller by that scarecrow, and that there's a bit of railing in the stooks. My galley was seen in the barley, and it was still on fire. I'd be glad of a report. Signed, Captain Vrakka Ropeburn, at the wreck.",
            [("Tall Tom", "Look for the propeller at Tall Tom"), ("The Stooks", "Look for the railing in the Stooks"), ("The Standing Barley", "Look for the galley in the Standing Barley")],
            "Don't try to carry anything. Only tell me where it is, and who's living in it.", "There's a mouse in my galley. Very well, I hope that it can cook. Marks are under the board."),
    ],
])
